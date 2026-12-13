"""Glossary of the research project: data, validation, the /glossary/ page and docs/glossary.md.

The single authoritative source is docs/data/glossary.toml (see its header for the format and scope). This module

* loads and validates it (unique slugs, known groups and classes, required fields, resolvable cross-references,
  registry, atlas and benchmark identifiers, and repository links with Markdown anchors),
* renders the standalone ``glossary/index.html`` page (alphabetical A-Z jump bar, topic index, per-term anchors
  ``#term-<slug>``, expandable details) and the small progressive-enhancement script ``glossary.js`` that adds
  instant search and topic/class filters, and
* renders the repository view docs/glossary.md.

Without JavaScript the page is a complete alphabetical glossary; the script only adds filtering. Nothing here is a
claim about the mathematics: every entry points to the registry results and notes that state and prove it.
"""

from __future__ import annotations

import html
import json
import pathlib
import re
import tomllib
import urllib.parse

import open_problems
import portal
from site_theme import REPO, SITE_TITLE, esc, md_inline, page, repo_link

ROOT = portal.ROOT
GLOSSARY_TOML = "docs/data/glossary.toml"
GLOSSARY_MD = "docs/glossary.md"
SITE_GLOSSARY_URL = "https://eldernos.github.io/MathematicsResearch/glossary/"

REQUIRED = ("slug", "term", "group", "class", "short", "definition", "why", "distinction", "links", "example")
OPTIONAL = ("notation", "related", "results", "aliases")
SLUG_RE = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
ANY_ID_RE = re.compile(r"\b(?:(?:ST|LS|MW|CR|DS|AC|CC|SY|OP|GF|BA|BC|BF|EA)-[0-9]{2,3}|TPL-[A-Z0-9]+(?:-[A-Z0-9]+)*)\b")
STRAY_TAG_RE = re.compile(r"<(?!/?(?:sub|sup)>)[A-Za-z/!]")
TEXT_FIELDS = ("term", "notation", "short", "definition", "why", "example", "distinction")

ID_FILES = {
    "BA": ("docs/atlas/barriers.toml", "barrier"),
    "BC": ("docs/benchmarks/classical-constants.toml", "constant"),
    "BF": ("docs/benchmarks/arithmetic-families.toml", "family"),
    "EA": ("docs/atlas/expansions.toml", "expansion"),
}
TPL_FILE = "notes/phase38/representation-graph.json"


# ---------------------------------------------------------------------------
# private-marker scan (path, host, port, database, loopback, engine record)
#
# The patterns are those of the open-problems registry (``open_problems.PRIVATE_PATTERNS``). The glossary defines the
# public term "Hail verification gate", so one narrow exception applies: the entry whose slug is HOST_ENTRY may name
# the build host, and every other place may use the public name of that term (and its slug) only. Everything else
# that matches a pattern is rejected, in the source, in the rendered page and in docs/glossary.md. The scan is a safety
# net for a fixed set of patterns, not a general guarantee about arbitrary private hostnames, ports or paths.

HOST_ENTRY = "hail-verification-gate"
HOST_PATTERN = r"\bhail\b"
# Public phrases that contain the host name: the term itself and the registered title of GF-346.
PUBLIC_TERM_RE = re.compile(r"hail[- ]verification[- ]gate|hail execution receipts", re.I)
_HOST_ARTICLE_RE = re.compile(r'<article class="gloss" id="term-%s".*?</article>' % HOST_ENTRY, re.S)
_HOST_SECTION_RE = re.compile(r'### <a id="term-%s"></a>.*?(?=\n### |\n## |\Z)' % HOST_ENTRY, re.S)


def _decoded_variants(text) -> list:
    """The text and its HTML-unescaped and URL-decoded forms (a marker must not hide behind an entity or a percent code)."""
    out, cur = [str(text)], str(text)
    for _ in range(3):
        nxt = urllib.parse.unquote(html.unescape(cur))
        if nxt == cur:
            break
        out.append(nxt)
        cur = nxt
    return out


def public_leaks(text, *, host_entry_allowed=False) -> list:
    """Private markers in ``text``. The public name of the verification gate is not a marker; with
    ``host_entry_allowed`` the host pattern is skipped as well (only for the text of the HOST_ENTRY term itself)."""
    found = []
    for variant in _decoded_variants(text):
        variant = PUBLIC_TERM_RE.sub("", variant)
        for pat in open_problems.PRIVATE_PATTERNS:
            if host_entry_allowed and pat.pattern == HOST_PATTERN:
                continue
            found += [m.group(0) for m in pat.finditer(variant)]
    return sorted(set(found))


def rendered_page_leaks(page_html) -> list:
    """Private markers in the rendered glossary page; the host entry is the only place that may name the host."""
    hosts = _HOST_ARTICLE_RE.findall(page_html)
    return public_leaks(_HOST_ARTICLE_RE.sub("", page_html)) + public_leaks("\n".join(hosts), host_entry_allowed=True)


def markdown_leaks(md_text) -> list:
    """Private markers in the generated docs/glossary.md, with the same exception."""
    hosts = _HOST_SECTION_RE.findall(md_text)
    return public_leaks(_HOST_SECTION_RE.sub("", md_text)) + public_leaks("\n".join(hosts), host_entry_allowed=True)


def _term_strings(t):
    for k, v in t.items():
        if isinstance(v, str):
            yield k, v
        elif isinstance(v, list):
            for x in v:
                if isinstance(x, str):
                    yield k, x
                elif isinstance(x, list):
                    for y in x:
                        if isinstance(y, str):
                            yield k, y


# ---------------------------------------------------------------------------
# loading and validation

def load_glossary(root=None):
    root = pathlib.Path(root) if root else ROOT
    return tomllib.loads((root / GLOSSARY_TOML).read_text(encoding="utf-8"))


def known_ids(results, root=None) -> dict:
    """Identifier sets by prefix: registry families from ``results`` and BA, BC, BF, EA, TPL from their files."""
    root = pathlib.Path(root) if root else ROOT
    known = {"registry": {r["id"] for r in results}}
    for prefix, (rel, table) in ID_FILES.items():
        path = root / rel
        known[prefix] = ({x["id"] for x in tomllib.loads(path.read_text(encoding="utf-8")).get(table, [])}
                         if path.is_file() else set())
    graph = root / TPL_FILE
    known["TPL"] = ({n["id"] for n in json.loads(graph.read_text(encoding="utf-8")).get("nodes", [])
                     if str(n.get("id", "")).startswith("TPL-")} if graph.is_file() else set())
    return known


def id_exists(rid, known) -> bool:
    prefix = rid.split("-", 1)[0]
    return rid in (known.get(prefix) if prefix in known else known["registry"])


def plain(text) -> str:
    """Text without markup: tags, emphasis and code marks removed, entities decoded."""
    out = re.sub(r"<[^>]+>", "", str(text))
    out = out.replace("`", "").replace("*", "")
    return html.unescape(out).strip()


def letter_of(term) -> str:
    for ch in plain(term):
        if ch.isalnum():
            return ch.upper() if "A" <= ch.upper() <= "Z" else "#"
    return "#"


def sort_key(t):
    return re.sub(r"[^a-z0-9]+", " ", plain(t["term"]).lower()).strip()


def sorted_terms(data):
    return sorted(data["term"], key=sort_key)


def validate_glossary(data, results, root=None) -> list:
    """All problems of the glossary source, as readable strings (empty when valid)."""
    root = pathlib.Path(root) if root else ROOT
    errors = []
    where = GLOSSARY_TOML
    meta = data.get("meta", {})
    if meta.get("schema_version") != 1:
        errors.append(f"{where}: meta.schema_version must be 1")
    if not meta.get("status_as_of"):
        errors.append(f"{where}: meta.status_as_of is missing")
    for k, v in meta.items():
        if isinstance(v, str):
            errors += [f"{where}: private path, host or address {leak!r} in meta.{k}" for leak in public_leaks(v)]
    groups = {g.get("key"): g for g in data.get("group", [])}
    classes = {c.get("key"): c for c in data.get("class", [])}
    for kind, table, items in (("group", groups, data.get("group", [])), ("class", classes, data.get("class", []))):
        if len(table) != len(items):
            errors.append(f"{where}: duplicate or missing {kind} key")
        for x in items:
            for k in ("key", "label", "blurb"):
                if not str(x.get(k, "")).strip():
                    errors.append(f"{where}: {kind} {x.get('key', '?')} has an empty {k}")
                for leak in public_leaks(str(x.get(k, ""))):
                    errors.append(f"{where}: private path, host or address {leak!r} in {kind} {x.get('key', '?')} {k}")
    terms = data.get("term", [])
    if not terms:
        errors.append(f"{where}: no [[term]] entries")
    slugs = [t.get("slug") for t in terms]
    known_slugs = set(slugs)
    known = known_ids(results, root)
    seen_slug, seen_name = set(), set()
    used_groups = set()
    for t in terms:
        s = t.get("slug", "?")
        at = f"{where}: term {s}"
        for k in REQUIRED:
            v = t.get(k)
            if not v or (isinstance(v, str) and not v.strip()):
                errors.append(f"{at}: missing or empty field {k}")
        for k in t:
            if k not in REQUIRED + OPTIONAL:
                errors.append(f"{at}: unknown field {k}")
        for k, text in _term_strings(t):
            for leak in public_leaks(text, host_entry_allowed=(s == HOST_ENTRY)):
                errors.append(f"{at}: private path, host or address {leak!r} in field {k}")
        if s in seen_slug:
            errors.append(f"{at}: duplicate slug")
        seen_slug.add(s)
        if not (isinstance(s, str) and SLUG_RE.fullmatch(s)):
            errors.append(f"{at}: slug must be lowercase words joined by hyphens")
        name = plain(t.get("term", "")).lower()
        if name in seen_name:
            errors.append(f"{at}: duplicate term name {name!r}")
        seen_name.add(name)
        if t.get("group") not in groups:
            errors.append(f"{at}: unknown group {t.get('group')!r}")
        else:
            used_groups.add(t["group"])
        if t.get("class") not in classes:
            errors.append(f"{at}: unknown class {t.get('class')!r}")
        for r in t.get("related", []):
            if r not in known_slugs:
                errors.append(f"{at}: related term {r!r} does not exist")
            elif r == s:
                errors.append(f"{at}: related list names the term itself")
        for rid in t.get("results", []):
            if not ANY_ID_RE.fullmatch(rid) or not id_exists(rid, known):
                errors.append(f"{at}: unknown identifier {rid!r}")
        for field in TEXT_FIELDS:
            text = t.get(field, "")
            if not isinstance(text, str):
                errors.append(f"{at}: field {field} must be a string")
                continue
            for rid in ANY_ID_RE.findall(text):
                if not id_exists(rid, known):
                    errors.append(f"{at}: field {field} mentions unknown identifier {rid}")
            if STRAY_TAG_RE.search(text):
                errors.append(f"{at}: field {field} contains an HTML tag other than sub and sup")
            for tag in ("sub", "sup"):
                if text.count(f"<{tag}>") != text.count(f"</{tag}>"):
                    errors.append(f"{at}: field {field} has unbalanced <{tag}>")
            if text.count("`") % 2:
                errors.append(f"{at}: field {field} has an unmatched code mark")
        if not isinstance(t.get("aliases", []), list) or not all(isinstance(a, str) for a in t.get("aliases", [])):
            errors.append(f"{at}: aliases must be a list of strings")
        links = t.get("links", [])
        if not isinstance(links, list) or not links:
            errors.append(f"{at}: links must be a nonempty list of [label, path] pairs")
            links = []
        for pair in links:
            if not (isinstance(pair, list) and len(pair) == 2 and all(isinstance(x, str) and x.strip() for x in pair)):
                errors.append(f"{at}: link {pair!r} must be [label, path]")
                continue
            errors += _check_link(at, pair[1], root)
    for key in groups:
        if key not in used_groups:
            errors.append(f"{where}: group {key} has no terms")
    return errors


def _check_link(at, target, root) -> list:
    path, _, frag = target.partition("#")
    if not path or path.startswith("/") or ".." in pathlib.PurePosixPath(path).parts or re.match(r"^[a-z]+:", path):
        return [f"{at}: link {target!r} must be a repository-relative path"]
    dest = root / path
    if not dest.exists():
        return [f"{at}: link target {path} does not exist"]
    if frag and dest.suffix == ".md" and frag.lower() not in portal.anchors_of(dest):
        return [f"{at}: link target {path} has no anchor #{frag}"]
    return []


# ---------------------------------------------------------------------------
# inline rendering

def _outside_code(text, fn):
    parts = re.split(r"(<code>.*?</code>)", text)
    return "".join(p if p.startswith("<code>") else fn(p) for p in parts)


def html_id_link(rid) -> str:
    prefix = rid.split("-", 1)[0]
    if prefix in ID_FILES:
        return repo_link(ID_FILES[prefix][0], rid)
    if prefix == "TPL":
        return repo_link(TPL_FILE, rid)
    return f'<a href="../results/{esc(rid.lower())}/index.html">{esc(rid)}</a>'


def md_id_link(rid) -> str:
    prefix = rid.split("-", 1)[0]
    if prefix in ID_FILES:
        rel = ID_FILES[prefix][0]
        return f"[{rid}]({rel[len('docs/'):]})"
    if prefix == "TPL":
        return f"[{rid}](../{TPL_FILE})"
    return f"[{rid}](results.md#{portal.anchor(rid)})"


def html_text(text, ids=True) -> str:
    # Bold labels distinguish project conventions from established terminology.
    out = "".join("<strong>" + md_inline(p[2:-2], ids=False) + "</strong>"
                  if p.startswith("**") and p.endswith("**") else md_inline(p, ids=False)
                  for p in re.split(r"(\*\*[^*]+\*\*)", text))
    if ids:
        out = _outside_code(out, lambda p: ANY_ID_RE.sub(lambda m: html_id_link(m.group(0)), p))
    return out


def _md_text_ids(text) -> str:
    """Link identifiers in Markdown text, leaving `code` spans untouched."""
    parts = re.split(r"(`[^`]*`)", text)
    return "".join(p if p.startswith("`") else ANY_ID_RE.sub(lambda m: md_id_link(m.group(0)), p) for p in parts)


def repo_target_md(path) -> str:
    """A repository path as a link target relative to docs/glossary.md."""
    return path[len("docs/"):] if path.startswith("docs/") else f"../{path}"


# ---------------------------------------------------------------------------
# the page

def _by_letter(data):
    letters = {}
    for t in sorted_terms(data):
        letters.setdefault(letter_of(t["term"]), []).append(t)
    return letters


def _related_html(t, by_slug) -> str:
    return ", ".join(f'<a href="#term-{esc(r)}">{md_inline(by_slug[r]["term"], ids=False)}</a>' for r in t.get("related", []))


def _sources_html(t) -> str:
    parts = []
    ids = list(dict.fromkeys(t.get("results", [])))
    if ids:
        parts.append("Results and records: " + " · ".join(html_id_link(r) for r in ids))
    parts.append("Notes: " + " · ".join(_labelled(p, lab) for lab, p in t["links"]))
    return "<br>".join(parts)


def _labelled(path, label) -> str:
    """repo_link with a label that may carry the small inline markup of the glossary source."""
    match = re.fullmatch(r"docs/results\.md#([a-z]+-[0-9]+)", path)
    if match:
        return f'<a href="../results/{match[1]}/index.html">{md_inline(label, ids=False)}</a>'
    return repo_link(path, "\u0000").replace("\u0000", md_inline(label, ids=False))


def term_article(t, groups, classes, by_slug) -> str:
    slug = t["slug"]
    aliases = "|".join(plain(a).lower() for a in [plain(t["term"])] + list(t.get("aliases", [])))
    rows = []
    if t.get("notation"):
        rows.append(("Notation", html_text(t["notation"], ids=False)))
    rows.append(("Definition", html_text(t["definition"])))
    rows.append(("Convention", esc(classes[t["class"]]["blurb"])))
    if t.get("aliases"):
        rows.append(("Also indexed as", " · ".join(html_text(a, ids=False) for a in t["aliases"])))
    rows.append(("Why it matters here", html_text(t["why"])))
    rows.append(("Example", html_text(t["example"])))
    rows.append(("Distinction", html_text(t["distinction"])))
    if t.get("related"):
        rows.append(("Related terms", _related_html(t, by_slug)))
    rows.append(("Results and notes", _sources_html(t)))
    if slug in ("disjunctive", "normal-and-simply-normal", "discrepancy", "word-recurrence"):
        rows.append(("Walkthrough", '<a href="../learn/index.html#words">From eight bits to a frequency law</a>'))
    dl = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in rows)
    return (
        f'<article class="gloss" id="term-{esc(slug)}" data-group="{esc(t["group"])}" data-class="{esc(t["class"])}" '
        f'data-aliases="{esc(aliases)}">'
        f'<h3><a class="anchor" href="#term-{esc(slug)}">{md_inline(t["term"], ids=False)}</a></h3>'
        f'<p class="gloss-tags"><span class="pill">{esc(groups[t["group"]]["label"])}</span>'
        f'<span class="pill">{esc(classes[t["class"]]["label"])}</span></p>'
        f'<p class="gloss-short">{html_text(t["short"])}</p>'
        f'<details><summary>Definition, example and sources</summary><dl class="gloss-dl">{dl}</dl></details>'
        f"</article>")


def glossary_page(data, base, results=None) -> str:
    groups = {g["key"]: g for g in data["group"]}
    classes = {c["key"]: c for c in data["class"]}
    by_slug = {t["slug"]: t for t in data["term"]}
    letters = _by_letter(data)
    n = len(data["term"])
    az = "".join(
        (f'<li><a href="#letter-{c.lower()}" aria-label="Terms beginning with {c}">{c}</a></li>' if c in letters
         else f'<li><span aria-label="No terms beginning with {c}">{c}</span></li>')
        for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    topics = "".join(
        f'<h3 class="gloss-topic" id="topic-{esc(g["key"])}">{esc(g["label"])}</h3><p class="small">{esc(g["blurb"])}</p>'
        '<ul class="cols">' + "".join(
            f'<li><a href="#term-{esc(t["slug"])}">{md_inline(t["term"], ids=False)}</a></li>'
            for t in sorted_terms(data) if t["group"] == g["key"]) + "</ul>"
        for g in data["group"])
    symbols = sorted((t for t in data["term"] if t.get("notation")),
                     key=lambda t: plain(t["notation"]).casefold())
    notation = "".join(
        f'<dt><a href="#term-{esc(t["slug"])}">{html_text(t["notation"], ids=False)}</a></dt>'
        f'<dd>{md_inline(t["term"], ids=False)}</dd>' for t in symbols)
    sections = "".join(
        f'<section class="gloss-letter" id="letter-{c.lower()}" aria-labelledby="letter-{c.lower()}-h">'
        f'<h2 id="letter-{c.lower()}-h">{c}</h2>'
        + "".join(term_article(t, groups, classes, by_slug) for t in items) + "</section>"
        for c, items in sorted(letters.items()))
    group_opts = "".join(f'<option value="{esc(g["key"])}">{esc(g["label"])}</option>' for g in data["group"])
    class_opts = "".join(f'<option value="{esc(c["key"])}">{esc(c["label"])}</option>' for c in data["class"])
    class_key = "".join(f'<dt>{esc(c["label"])}</dt><dd>{esc(c["blurb"])}</dd>' for c in data["class"])
    body = f"""
<h1>Glossary</h1>
<p class="lede">Browse {n} entries by letter, topic or symbol. Each entry gives the convention used here, an example and sources.</p>
<p>Start with <a href="#term-discrepancy">discrepancy and its limits</a>,
<a href="#term-translation-kernel">the project’s notation <i>K</i><sub><i>b</i></sub></a>
or <a href="#term-normal-and-simply-normal">normality</a>.
The <a href="../learn/index.html">worked example</a> starts with eight binary digits.</p>
<p class="small">For proof status see <a href="../verification/index.html#evidence">evidence labels</a>.
Cross-model review is not independent human peer review.</p>

<form id="gloss-controls" class="gloss-controls" role="search" aria-label="Search and filter the glossary" hidden>
<div class="gloss-row">
<div class="gloss-grow"><label for="gloss-q">Search terms and definitions</label>
<input id="gloss-q" type="search" autocomplete="off" spellcheck="false" placeholder="carry, deadline, K_b, verification gate"></div>
</div>
<div class="gloss-row">
<div><label for="gloss-group">Topic</label><select id="gloss-group"><option value="">All topics</option>{group_opts}</select></div>
<div><label for="gloss-class">Terminology class</label><select id="gloss-class"><option value="">All classes</option>{class_opts}</select></div>
<div><button type="button" id="gloss-clear">Clear filters</button></div>
</div>
<p id="gloss-count" class="small" role="status" aria-live="polite" data-total="{n}">{n} terms.</p>
</form>
<noscript><p class="small">Search and filters need JavaScript. The A to Z index, the topic lists and every entry below work without it.</p></noscript>

<nav class="gloss-az" aria-label="Jump to a letter"><ul>{az}</ul></nav>
<details class="gloss-topics" id="notation"><summary>Notation index</summary><dl class="terms">{notation}</dl></details>
<details class="gloss-topics"><summary>Browse by topic</summary>{topics}</details>
<details class="gloss-topics"><summary>The five terminology classes</summary><dl class="terms">{class_key}</dl></details>

{sections}

<p class="small">{n} entries. Source: {repo_link(GLOSSARY_TOML, "docs/data/glossary.toml")} · {repo_link(GLOSSARY_MD, "docs/glossary.md")} (repository view, generated). Corrections and missing terms are welcome as <a href="{REPO}/issues">GitHub issues</a>.</p>
"""
    head = ['<script src="../glossary.js" defer></script>']
    return page(f"Glossary · {SITE_TITLE}", body, depth=1,
                description="Definitions, notation and evidence labels that this research project introduces or "
                            "specializes, with plain explanations and links to the results that use them.",
                canonical=f"{base}glossary/", current="glossary", head_extra=head)


GLOSSARY_JS = """\
/* Instant search and filters for the glossary page. Progressive enhancement: the page works without this script. */
(function () {
  'use strict';
  var form = document.getElementById('gloss-controls');
  if (!form) { return; }
  var q = document.getElementById('gloss-q');
  var group = document.getElementById('gloss-group');
  var cls = document.getElementById('gloss-class');
  var clear = document.getElementById('gloss-clear');
  var count = document.getElementById('gloss-count');
  var items = Array.prototype.slice.call(document.querySelectorAll('.gloss'));
  var sections = Array.prototype.slice.call(document.querySelectorAll('.gloss-letter'));
  function fold(s) {
    s = String(s).toLowerCase();
    if (s.normalize) { s = s.normalize('NFD').replace(/[\\u0300-\\u036f]/g, ''); }
    return s;
  }
  var index = items.map(function (el) {
    return fold(el.textContent + ' ' + (el.getAttribute('data-aliases') || '').split('|').join(' '));
  });
  function apply() {
    var tokens = fold(q.value).split(/\\s+/).filter(Boolean);
    var shown = 0;
    items.forEach(function (el, i) {
      var ok = (!group.value || el.getAttribute('data-group') === group.value) &&
               (!cls.value || el.getAttribute('data-class') === cls.value) &&
               tokens.every(function (t) { return index[i].indexOf(t) !== -1; });
      el.hidden = !ok;
      if (ok) { shown += 1; }
    });
    sections.forEach(function (s) { s.hidden = !s.querySelector('.gloss:not([hidden])'); });
    var total = items.length;
    count.textContent = shown === 0 ? 'No terms match.' :
      (shown === total ? total + ' terms.' : 'Showing ' + shown + ' of ' + total + ' terms.');
    try {
      var params = [];
      if (q.value) { params.push('q=' + encodeURIComponent(q.value)); }
      if (group.value) { params.push('topic=' + encodeURIComponent(group.value)); }
      if (cls.value) { params.push('class=' + encodeURIComponent(cls.value)); }
      history.replaceState(null, '', location.pathname + (params.length ? '?' + params.join('&') : '') + location.hash);
    } catch (e) { /* history may be unavailable */ }
  }
  function safeDecode(s) {
    try { return decodeURIComponent(s); } catch (e) { return s; }
  }
  function fromQuery() {
    var m = /[?&]q=([^&]*)/.exec(location.search);
    if (m) { q.value = safeDecode(m[1].replace(/\\+/g, ' ')); }
    m = /[?&]topic=([^&]*)/.exec(location.search);
    if (m) { group.value = safeDecode(m[1]); }
    m = /[?&]class=([^&]*)/.exec(location.search);
    if (m) { cls.value = safeDecode(m[1]); }
  }
  function openHash() {
    var id = safeDecode(location.hash.replace(/^#/, ''));
    if (!id) { return; }
    var el = document.getElementById(id);
    if (!el) { return; }
    var art = el.closest ? el.closest('.gloss') : null;
    var letter = el.closest ? el.closest('.gloss-letter') : null;
    if ((art && art.hidden) || (letter && letter.hidden)) { q.value = ''; group.value = ''; cls.value = ''; apply(); }
    if (el.tagName === 'DETAILS') { el.open = true; }
    if (art) {
      var d = art.querySelector('details');
      if (d) { d.open = true; }
    }
    if (el.scrollIntoView) { el.scrollIntoView(); }
    if (art) { art.querySelector('summary').focus({preventScroll: true}); }
  }
  form.addEventListener('submit', function (event) { event.preventDefault(); apply(); });
  form.hidden = false;
  fromQuery();
  q.addEventListener('input', apply);
  group.addEventListener('change', apply);
  cls.addEventListener('change', apply);
  clear.addEventListener('click', function () { q.value = ''; group.value = ''; cls.value = ''; apply(); q.focus(); });
  window.addEventListener('hashchange', openHash);
  document.addEventListener('click', function (event) {
    var a = event.target.closest('a[href^="#"]');
    if (a && a.hash === location.hash) { openHash(); }
  });
  apply();
  openHash();
}());
"""


# ---------------------------------------------------------------------------
# docs/glossary.md

def glossary_markdown(data) -> str:
    groups = {g["key"]: g for g in data["group"]}
    classes = {c["key"]: c for c in data["class"]}
    by_slug = {t["slug"]: t for t in data["term"]}
    n = len(data["term"])
    out = [portal.GENERATED_NOTE.format(src=GLOSSARY_TOML).replace("scripts/portal.py", "scripts/site.py"),
           "# Glossary\n",
           "The terms, notation and labels that this project introduces, specializes or uses in a project-specific way, "
           "with the exact definition behind each and where it is proved. It is not a dictionary of elementary "
           "mathematics. The linked statement of each result is authoritative; an entry classed as standard "
           "terminology is used with its standard meaning and is listed only for the precise convention the project "
           "relies on.\n",
           f"[Site page with search and filters]({SITE_GLOSSARY_URL}) · [Source data](data/glossary.toml) · "
           "[Evidence labels](research-objectives.md#evidence-labels) · [Framework](framework.md) · "
           "[Verification](verification.md)\n",
           "> Cross-model review is not independent human peer review. This page defines terms; it proves nothing, "
           "and it changes no evidence label or benchmark status.\n",
           f"{n} entries in {len(groups)} topics. Terminology classes: "
           + "; ".join(f"**{c['label']}** ({c['blurb'].rstrip('.').lower()})" for c in data["class"]) + ".\n",
           "## Notation index\n"]
    for t in sorted((t for t in data["term"] if t.get("notation")), key=lambda t: plain(t["notation"]).casefold()):
        out.append(f"- {t['notation']} · [{plain(t['term'])}](#term-{t['slug']})")
    out.append("\n## Contents\n")
    for g in data["group"]:
        links = " · ".join(f"[{plain(t['term'])}](#term-{t['slug']})" for t in sorted_terms(data) if t["group"] == g["key"])
        out.append(f"- **{g['label']}.** {links}")
    out.append("")
    out.append("## A to Z\n")
    for c, items in sorted(_by_letter(data).items()):
        out.append(f"- **{c}** " + " · ".join(f"[{plain(t['term'])}](#term-{t['slug']})" for t in items))
    out.append("")
    for g in data["group"]:
        out.append(f"## {g['label']}\n")
        out.append(f"{g['blurb']}\n")
        for t in sorted_terms(data):
            if t["group"] != g["key"]:
                continue
            out.append(f'### <a id="term-{t["slug"]}"></a>{t["term"]}\n')
            out.append(f"*{classes[t['class']]['label']}.* {_md_text_ids(t['short'])}\n")
            if t.get("notation"):
                out.append(f"- **Notation.** {t['notation']}")
            out.append(f"- **Definition.** {_md_text_ids(t['definition'])}")
            out.append(f"- **Why it matters here.** {_md_text_ids(t['why'])}")
            out.append(f"- **Example.** {_md_text_ids(t['example'])}")
            out.append(f"- **Distinction.** {_md_text_ids(t['distinction'])}")
            if t.get("related"):
                out.append("- **Related terms.** " + " · ".join(
                    f"[{plain(by_slug[r]['term'])}](#term-{r})" for r in t["related"]))
            ids = list(dict.fromkeys(t.get("results", [])))
            if ids:
                out.append("- **Results and records.** " + " · ".join(md_id_link(r) for r in ids))
            out.append("- **Notes.** " + " · ".join(f"[{lab}]({repo_target_md(p)})" for lab, p in t["links"]))
            out.append("")
    out.append("## Maintaining the glossary\n")
    out.append("Edit [data/glossary.toml](data/glossary.toml), then run `python3 scripts/site.py glossary-doc` to "
               "regenerate this page. `python3 scripts/site.py glossary-doc --check` and every strict site build "
               "validate the slugs, cross-references, identifiers and links. A term is added only when the project "
               "introduces it, gives it a specific meaning or relies on a precise convention for it; classes and "
               "evidence labels are never altered here. The audit receipt for the first edition is "
               "[notes/phase43/w1-glossary-audit-sonnet.md](../notes/phase43/w1-glossary-audit-sonnet.md).\n")
    return "\n".join(out).rstrip() + "\n"
