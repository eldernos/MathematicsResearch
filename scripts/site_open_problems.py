"""The /open-problems/ page: the external open-problems registry rendered for the public site.

The single source is docs/benchmarks/open-problems.toml (format in docs/benchmarks/OP-SCHEMA.md, checks in
scripts/open_problems.py). This module renders

* ``open-problems/index.html``: a status key, an overview table and one card per problem, each card keeping the
  published or tracker status apart from what this repository has proved, and linking the related constants,
  families, registered results, barriers, manuscripts and notes, and
* ``open-problems.js``: the small progressive-enhancement script that adds status, domain and text filters.

Without JavaScript the page is complete and unfiltered; the script only hides and shows cards. The page names no
private path, host, database or log: ``open_problems.validate`` rejects those in the source, and
``scripts/test_site.py`` scans the built page again.
"""

from __future__ import annotations

import open_problems
import portal
import site_families
import site_occurrence
from site_theme import REPO, SITE_TITLE, ev, ev_key, esc, link, page, repo_link, result_link, SOURCE_REF

EVIDENCE_KEY = {
    "Kernel-verified": "lean",
    "Lean-supported paper proof": "lean+paper",
    "Paper proof": "paper",
    "Finite certificate": "computation",
    "External input": "external",
    "Conditional": "conditional",
    "Open": "open",
}
FORMAL_CONJECTURES_REPO = "https://github.com/google-deepmind/formal-conjectures"
PAGE_TITLE = "External open problems registry"


def status_pill(status: str) -> str:
    slug = open_problems.STATUS_SLUG[status]
    return f'<span class="opst opst-{slug}">{esc(status)}</span>'


def anchor(eid: str) -> str:
    return eid.lower()


def linkify(text: str) -> str:
    """Escape ``text`` and turn every benchmark, barrier, result and problem identifier into a link."""
    def one(m):
        tok = m.group(0)
        if tok.startswith("BC-"):
            return f'<a href="../constants/{tok.lower()}/index.html">{tok}</a>'
        if tok.startswith("BF-"):
            return f'<a href="../families/{tok.lower()}/index.html">{tok}</a>'
        if tok.startswith("BA-"):
            return f'<a href="../{site_families.barrier_path(tok)}">{tok}</a>'
        if tok.startswith("EOP-"):
            return f'<a href="#{anchor(tok)}">{tok}</a>'
        return result_link(tok)
    return open_problems.INLINE_ID_RE.sub(one, esc(text))


def manuscript_link(name: str, current_slugs: set) -> str:
    if name in current_slugs:
        return f'<a href="../papers/{esc(name)}/index.html">{esc(name)}</a>'
    return link(f"{REPO}/tree/{SOURCE_REF.get()}/papers/{name}", name)


def id_links(ids, fmt) -> str:
    return ", ".join(fmt(x) for x in ids)


def note_label(path: str) -> str:
    return path.rsplit("/", 1)[-1]


def search_text(e) -> str:
    """The one search record of a problem. The overview row and the card carry the same text, so a filter shows the same
    problems in both views (the tracker identifiers are searchable, e.g. #68)."""
    return " ".join([e["id"], e["title"], e["statement"], " ".join(e["tracker_ids"])]).lower()


def card(e, current_slugs) -> str:
    slug_status = open_problems.STATUS_SLUG[e["project_status"]]
    rows = [("Statement", f"<p>{linkify(e['statement'])}</p>")]
    src = "".join(f"<li>{esc(s)}</li>" for s in e["sources"])
    links = "".join(f"<li>{link(lk['url'], lk['label'])}</li>" for lk in e["links"])
    rows.append(("Primary sources", f'<ul class="plain">{src}{links}</ul>'))
    tracker = linkify(e["tracker_status"])
    if e["tracker_ids"]:
        tracker += f' <span class="small">Tracker identifier: {esc("; ".join(e["tracker_ids"]))}.</span>'
    if e["formal_conjectures"]:
        fc = link(f"{FORMAL_CONJECTURES_REPO}/blob/main/{e['formal_conjectures']}", e["formal_conjectures"])
        tracker += f' <span class="small">Formal Conjectures compatibility: {fc}.</span>'
    rows.append(("Tracker or source status", f"<p>{tracker}</p>"))
    rows.append(("Project status", f"<p>{status_pill(e['project_status'])}</p><p>{linkify(e['status_basis'])}</p>"))
    if e["resolved_part"]:
        rows.append(("Decided part", f"<p>{linkify(e['resolved_part'])}</p>"))
    if e["open_part"]:
        rows.append(("Remaining open", f'<p class="limits">{linkify(e["open_part"])}</p>'))
    rows.append(("This repository",
                 f"<p>{ev(EVIDENCE_KEY[e['internal_evidence']])}</p><p>{linkify(e['internal_progress'])}</p>"))
    related = []
    if e["bc_ids"]:
        related.append(("Constants", id_links(e["bc_ids"], lambda x: f'<a href="../constants/{x.lower()}/index.html">{x}</a>')))
    if e["bf_ids"]:
        related.append(("Families", id_links(e["bf_ids"], lambda x: f'<a href="../families/{x.lower()}/index.html">{x}</a>')))
    if e["registry_ids"]:
        related.append(("Results", id_links(e["registry_ids"], result_link)))
    if e["barrier_ids"]:
        related.append(("Barriers", id_links(e["barrier_ids"], lambda x: f'<a href="../{site_families.barrier_path(x)}">{x}</a>')))
    if e["manuscripts"]:
        related.append(("Manuscripts", ", ".join(manuscript_link(n, current_slugs) for n in e["manuscripts"])))
    if e["notes"]:
        related.append(("Proof notes", ", ".join(repo_link(n, note_label(n)) for n in e["notes"])))
    if related:
        rows.append(("Related records", "".join(f'<p class="small"><strong>{k}:</strong> {v}</p>' for k, v in related)))
    rows.append(("Checked", f'<p class="small">{esc(e["status_checked"])}</p>'))
    dl = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in rows)
    search = search_text(e)
    return (f'<article class="tool op" id="{anchor(e["id"])}" aria-labelledby="{anchor(e["id"])}-t" '
            f'data-status="{slug_status}" data-domain="{esc(e["domain"])}" data-search="{esc(search)}">'
            f'<h3 id="{anchor(e["id"])}-t">{esc(e["id"])} · {esc(e["title"])}</h3>'
            f'<p class="op-tags">{status_pill(e["project_status"])}'
            f'<span class="pill">{esc(open_problems.DOMAINS[e["domain"]])}</span></p>'
            f"<dl>{dl}</dl></article>")


def overview_table(problems) -> str:
    head = ('<tr><th scope="col">ID</th><th scope="col">Problem</th><th scope="col">Project status</th>'
            '<th scope="col">Domain</th><th scope="col">Repository evidence</th></tr>')
    rows = []
    for e in problems:
        rows.append(
            f'<tr class="op-row" data-for="{anchor(e["id"])}" data-status="{open_problems.STATUS_SLUG[e["project_status"]]}" '
            f'data-domain="{esc(e["domain"])}" data-search="{esc(search_text(e))}">'
            f'<th scope="row">{esc(e["id"])}</th>'
            f'<td class="name" data-label=""><a href="#{anchor(e["id"])}">{esc(e["title"])}</a></td>'
            f'<td data-label="Project status">{status_pill(e["project_status"])}</td>'
            f'<td class="dim" data-label="Domain">{esc(open_problems.DOMAINS[e["domain"]])}</td>'
            f'<td data-label="Repository evidence">{ev(EVIDENCE_KEY[e["internal_evidence"]])}</td></tr>')
    return ('<div class="scroll" role="region" aria-label="Open problems overview" tabindex="0">'
            f'<table class="records"><thead>{head}</thead><tbody>{"".join(rows)}</tbody></table></div>')


def status_key(counts) -> str:
    items = "".join(
        f'<dt>{status_pill(s)} <span class="small">{counts[s]} of {sum(counts.values())}</span></dt>'
        f"<dd>{esc(open_problems.STATUS_HELP[s])}</dd>" for s in open_problems.STATUS)
    return f'<dl class="terms">{items}</dl>'


def controls(problems) -> str:
    status_opts = "".join(f'<option value="{open_problems.STATUS_SLUG[s]}">{esc(s)}</option>' for s in open_problems.STATUS)
    domain_opts = "".join(f'<option value="{k}">{esc(v)}</option>' for k, v in open_problems.DOMAINS.items())
    n = len(problems)
    return f"""<form id="op-controls" class="gloss-controls" role="search" aria-label="Filter the open problems" hidden>
<div class="gloss-row">
<div class="gloss-grow"><label for="op-q">Search titles, statements and tracker numbers</label>
<input id="op-q" type="search" autocomplete="off" spellcheck="false" placeholder="Stoneham, Erdős, #68, normal"></div>
</div>
<div class="gloss-row">
<div><label for="op-status">Project status</label><select id="op-status"><option value="">All statuses</option>{status_opts}</select></div>
<div><label for="op-domain">Domain</label><select id="op-domain"><option value="">All domains</option>{domain_opts}</select></div>
<div><button type="button" id="op-clear">Clear filters</button></div>
</div>
<p id="op-count" class="small" role="status" aria-live="polite" data-total="{n}">{n} problems.</p>
</form>
<noscript><p class="small">Filters need JavaScript. The overview table and every problem card below work without it.</p></noscript>"""


def open_problems_page(base: str, problems_data: dict, papers=(), occurrence=None) -> str:
    problems = problems_data["problem"]
    meta = problems_data["meta"]
    counts = open_problems.summary(problems_data)["by_status"]
    current_slugs = {portal.dir_name(p["dir"]) for p in papers if p.get("current")}
    n_open = counts["Open"]
    cards = "".join(card(e, current_slugs) for e in problems)
    toc = [("how", "How to read the registry"), ("problems", "The problems"),
           *([("occurrence", "Occurrence benchmarks")] if occurrence else []), ("rules", "Status rules and sources")]
    occurrence_html = (f'''<h2 id="occurrence">Occurrence benchmarks</h2>
{site_occurrence.pointer_html(occurrence)}''' if occurrence else "")
    body = f"""
<h1>{esc(PAGE_TITLE)}</h1>
<p class="lede">Named problems that are documented outside this repository, with the status of each one kept apart from what this repository has proved.</p>
<p>The registry lists {len(problems)} problems about normality, digit expansions, irrationality and related questions, taken from the literature and from problem trackers such as the Erdős Problems site. {n_open} are open, and the other statuses are defined below. For each problem the page states the exact question, the primary sources, the tracker's own wording, the project status, and then separately the results and evidence of this repository. Status as of {esc(meta["status_as_of"])}.</p>
<p class="notice warn">An internal analogue is never a resolution. A project status changes only when a named published theorem or a registered result establishes it. Finite digit statistics are finite measurements, and cross-provider AI review is not independent human peer review. The tracker pages were checked through secondary mirrors where the card says so.</p>
<p>The related <a href="../open/index.html">Open problems page</a> lists what this project has not proved about its own targets. The fixed benchmark of 50 constants and 27 arithmetic families is on the <a href="../progress/index.html">Progress page</a> and is not changed by this registry.</p>

<h2 id="how">How to read the registry</h2>
<p>Each problem has one of six project statuses. The status describes the problem as stated, not any partial result about it.</p>
{status_key(counts)}
<p>The repository evidence column and each card use the same evidence labels as the rest of the site.</p>
{ev_key(("lean", "lean+paper", "paper", "computation", "external", "conditional", "open"))}

<h2 id="problems">The problems</h2>
{controls(problems)}
{overview_table(problems)}
{cards}

{occurrence_html}

<h2 id="rules">Status rules and sources</h2>
<p>The source hierarchy is fixed. A card first names primary published sources, each with a year, then the external tracker identifier and its status in the tracker's own terms, then the exact statement, and only then this repository's results. A formal-statement reference points into the <a href="{FORMAL_CONJECTURES_REPO}">Formal Conjectures</a> library when an entry there exists. Where the tracker page itself was not read, the card says so.</p>
<p>The registry never changes an entry of the fixed benchmark. It links to constants, families, registered results, barriers and manuscripts read-only. The format and every mechanical check are in {repo_link("docs/benchmarks/OP-SCHEMA.md", "OP-SCHEMA.md")}, and the data are in {repo_link("docs/benchmarks/open-problems.toml", "open-problems.toml")}. Corrections, earlier statements of any problem and updates to a tracker status are welcome as <a href="{REPO}/issues">GitHub issues</a>.</p>
"""
    head = ['<script src="../open-problems.js" defer></script>']
    return page(f"{PAGE_TITLE} · {SITE_TITLE}", body, depth=1,
                description="External open problems about normal numbers, digit expansions and irrationality, with "
                            "published and tracker status kept apart from this project's results.",
                canonical=f"{base}open-problems/", current="open-problems", toc=toc, head_extra=head)


OPEN_PROBLEMS_JS = """\
/* Status, domain and text filters for the open-problems registry. Progressive enhancement: the page works without this script. */
(function () {
  'use strict';
  var form = document.getElementById('op-controls');
  if (!form) { return; }
  form.addEventListener("submit", event => event.preventDefault());
  var q = document.getElementById('op-q');
  var status = document.getElementById('op-status');
  var domain = document.getElementById('op-domain');
  var clear = document.getElementById('op-clear');
  var count = document.getElementById('op-count');
  var cards = Array.prototype.slice.call(document.querySelectorAll('article.op'));
  var rows = Array.prototype.slice.call(document.querySelectorAll('tr.op-row'));
  function fold(s) {
    s = String(s).toLowerCase();
    if (s.normalize) { s = s.normalize('NFD').replace(/[\\u0300-\\u036f]/g, ''); }
    return s;
  }
  function matches(el, tokens) {
    var hay = fold(el.getAttribute('data-search') || '');
    return (!status.value || el.getAttribute('data-status') === status.value) &&
           (!domain.value || el.getAttribute('data-domain') === domain.value) &&
           tokens.every(function (t) { return hay.indexOf(t) !== -1; });
  }
  function apply() {
    var tokens = fold(q.value).split(/\\s+/).filter(Boolean);
    var shown = 0;
    cards.forEach(function (el) {
      var ok = matches(el, tokens);
      el.hidden = !ok;
      if (ok) { shown += 1; }
    });
    rows.forEach(function (el) { el.hidden = !matches(el, tokens); });
    var total = cards.length;
    count.textContent = shown === 0 ? 'No problems match.' :
      (shown === total ? total + ' problems.' : 'Showing ' + shown + ' of ' + total + ' problems.');
    try {
      var params = [];
      if (q.value) { params.push('q=' + encodeURIComponent(q.value)); }
      if (status.value) { params.push('status=' + encodeURIComponent(status.value)); }
      if (domain.value) { params.push('domain=' + encodeURIComponent(domain.value)); }
      history.replaceState(null, '', location.pathname + (params.length ? '?' + params.join('&') : '') + location.hash);
    } catch (e) { /* history may be unavailable */ }
  }
  function safeDecode(s) {
    try { return decodeURIComponent(s); } catch (e) { return s; }
  }
  function fromQuery() {
    var m = /[?&]q=([^&]*)/.exec(location.search);
    if (m) { q.value = safeDecode(m[1].replace(/\\+/g, ' ')); }
    m = /[?&]status=([^&]*)/.exec(location.search);
    if (m) { status.value = safeDecode(m[1]); }
    m = /[?&]domain=([^&]*)/.exec(location.search);
    if (m) { domain.value = safeDecode(m[1]); }
  }
  function openHash() {
    var id = safeDecode(location.hash.replace(/^#/, ''));
    var el = id ? document.getElementById(id) : null;
    var card = el && el.closest ? el.closest('article.op') : null;
    if (card && card.hidden) { q.value = ''; status.value = ''; domain.value = ''; apply(); }
  }
  form.hidden = false;
  fromQuery();
  apply();
  [q, status, domain].forEach(function (el) {
    el.addEventListener('input', apply);
    el.addEventListener('change', apply);
  });
  clear.addEventListener('click', function () { q.value = ''; status.value = ''; domain.value = ''; apply(); q.focus(); });
  window.addEventListener('hashchange', openHash);
  openHash();
})();
"""
