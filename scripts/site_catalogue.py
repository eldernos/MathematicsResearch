"""Static result, declaration, constant and search pages for the research site."""

from collections import defaultdict
import json
import tomllib
from pathlib import Path
import re

from catalogue_math import inline_math, plain_math, render_formula
import portal
import site_glossary
import site_reader
import site_theme as theme
from site_theme import esc, ev, link, md_inline, repo_link


OBJECTIVES = {
    "normality": "Establish normality",
    "nonnormality": "Establish nonnormality",
    "distribution": "Quantify digit distributions",
    "limitations": "Establish rigorous mathematical limitations",
}
KINDS = {
    "result": "Registered result", "declaration": "Lean declaration", "paper": "Paper edition",
    "constant": "Constant", "concept": "Concept", "method": "Proof mechanism",
    "utility": "Utility", "problem": "Problem", "lesson": "Worked example", "objective": "Objective",
}
CONSTANTS = {
    "pi": ("BC-08", "π", ["pi", "circle constant"], ("GF-524", "GF-530")),
    "log-2": ("BC-09", "log 2", ["ln 2", "log(2)", "log2", "natural logarithm of 2"],
              ("GF-524", "GF-530", "GF-477", "LS-01")),
    "sqrt-2": ("BC-01", "√2", ["sqrt 2", "sqrt(2)", "square root of 2"], ("GF-512", "GF-513")),
    "phi": ("BC-04", "φ", ["phi", "golden ratio"], ("GF-512", "GF-513")),
    "e": ("BC-16", "e", ["exp(1)", "Euler's number", "normality of e"], ("GF-482",)),
}
CONSTANT_PATTERNS = {
    "pi": r"(?<!\w)(?:π|circle constant)(?!\w)",
    "log-2": r"\b(?:log|ln)\s*\(?\s*2\b",
    "sqrt-2": r"(?:√\s*2|\bsqrt\s*\(?\s*2)(?!\d)",
    "phi": r"(?<!\w)(?:φ|golden ratio)(?!\w)",
    "e": r"\b(?:exp\(1\)|euler.s (?:number|constant e)|euler.s e)\b|\bexp\(1\)",
}
EVIDENCE = dict(theme.EVIDENCE, pending="Formalization in progress", withdrawn="Withdrawn")
MARKDOWN_LINK = re.compile(r"\[([^\[\]\n]+)\]\(([^\s()]+)\)")


def result_path(rid):
    return f"results/{rid.lower()}/index.html"


def declaration_anchor(name):
    return f"decl-{name}"


_DECL_MODULE = {}  # declaration name -> module, filled by catalogue_pages


def module_slug(module):
    """The directory of a module's declaration page, relative to declarations/."""
    return module.removeprefix("NormalityChecker.").lower()


def module_path(module):
    return f"declarations/{module_slug(module)}/index.html"


def declaration_path(name):
    module = _DECL_MODULE.get(name)
    page_ = module_path(module) if module else "declarations/index.html"
    return f"{page_}#{declaration_anchor(name)}"


def source_declaration(entry):
    return repo_link(f'{entry["file"]}#L{entry["line"]}', entry["name"])


def public_text(value):
    """Use public wording for incidental infrastructure in registry prose."""
    value = str(value)
    if not site_glossary.public_leaks(value):
        return value
    value = re.sub(r"\bhail\b(?![- ]verification[- ]gate| execution receipts)",
                   "Linux verification", value, flags=re.I)
    return re.sub(r"[\w./-]+\.sqlite3?\b", "verification database", value, flags=re.I)


def plain(value):
    value = MARKDOWN_LINK.sub(r"\1", public_text(value))
    value = re.sub(r"</?(?:sub|sup)>|```math|`|\*\*", "", value)
    return " ".join(value.split())


_SOURCES = None


def _sources():
    """The external-source register, read once per build."""
    global _SOURCES
    if _SOURCES is None:
        _SOURCES = portal.load_sources()
    return _SOURCES


_GROUPS = None


def _groups():
    """Subject groups keyed by key, read once per build."""
    global _GROUPS
    if _GROUPS is None:
        _GROUPS = {g["key"]: g for g in portal.load_groups()}
    return _GROUPS


def prose(value, depth=2, known_ids=()):
    """Render the registry's Markdown subset with escaped text and trusted links."""
    def inline(text):
        def literal(part):
            # A star or double star can be a mathematical index. Protect it
            # from the emphasis pass even when it occurs twice in one sentence.
            part = re.sub(r"(<su[bp]>)(\*{1,2})(</su[bp]>)",
                          lambda m: m[1] + "∗" * len(m[2]) + m[3], part)
            out = md_inline(part, ids=False)
            out = re.sub(r"\*\*([^*\n]+)\*\*", r"<strong>\1</strong>", out)
            return re.sub(portal.ID_RE, lambda m: link("../" * depth + result_path(m[0]), m[0])
                          if m[0] in known_ids else m[0], out)

        items = []
        cursor = 0
        for match in re.finditer(r"`[^`\n]+`|\$[^$\n]+\$|" + MARKDOWN_LINK.pattern, text):
            items.append(literal(text[cursor:match.start()]))
            value = match[0]
            if value.startswith("`"):
                items.append(f"<code>{esc(value[1:-1])}</code>")
            elif value.startswith("$"):
                items.append(render_formula(value[1:-1], display=False))
            elif match[2].startswith("https://") and not site_glossary.public_leaks(match[2]):
                items.append(link(match[2], match[1]))
            else:
                items.append(literal(match[1]))
            cursor = match.end()
        items.append(literal(text[cursor:]))
        return "".join(items)

    parts = re.split(r"(?m)^```math\s*\n(.*?)^```[ \t]*$", public_text(value), flags=re.S)
    out = []
    for i, part in enumerate(parts):
        if i % 2:
            out.append(render_formula(part.strip()))
            continue
        for para in re.split(r"\n\s*\n", part.strip()):
            lines = para.splitlines()
            if lines and all(row.startswith("- ") for row in lines):
                out.append("<ul>" + "".join(f"<li>{inline(row[2:])}</li>" for row in lines) + "</ul>")
            elif para:
                out.append(f'<p>{inline(" ".join(lines))}</p>')
    return "\n".join(out)


def as_list(value):
    return [value] if isinstance(value, str) else (value or [])


def proof_card_path(local):
    """The site page of a cited Markdown proof note, or None when the note has no card."""
    if (not local.endswith(".md") or site_glossary.public_leaks(local) or local.startswith("/")
            or ".." in Path(local).parts or not (portal.ROOT / local).is_file()):
        return None
    return "proofs/" + local.removesuffix(".md").lower() + "/index.html"


_TITLES = {}


def note_title(local):
    """The first level-one heading of a Markdown note, without Markdown, or its file name."""
    if local not in _TITLES:
        text = (portal.ROOT / local).read_text(encoding="utf-8")
        fence, title = False, None
        for line in text.splitlines():
            if line.lstrip().startswith("```"):
                fence = not fence
            elif not fence and line.startswith("# "):
                title = re.sub(r"(?<![A-Za-z*_])[*_]([^*_\n]+)[*_](?![A-Za-z*_])", r"\1", plain(line[2:].strip().strip("#").strip()))
                break
        _TITLES[local] = title or portal.nice_name(local)
    return _TITLES[local]


def source_items(paths, depth=2):
    items = []
    for path in paths:
        if site_glossary.public_leaks(path):
            continue
        local = path.partition("#")[0]
        if not local or local.startswith("/") or ".." in Path(local).parts:
            continue
        card = proof_card_path(local)
        if card:
            items.append(f'<a href="{esc("../" * depth + card)}">{inline_math(note_title(local))}</a> · '
                         + repo_link(path, "on GitHub" + (" (section)" if "#" in path else "")))
        elif (portal.ROOT / local).is_file():
            items.append(repo_link(path, portal.nice_name(path)))
        elif path.startswith("https://"):
            items.append(link(path, path))
        else:
            items.append(md_inline(public_text(path), ids=False))
    return items


def html_list(items):
    items = list(items)
    return "<ul>" + "".join(f"<li>{item}</li>" for item in items) + "</ul>" if items else ""


def section(title, items):
    return f"<h2>{title}</h2>{html_list(items)}" if items else ""


def publish_page(base, path, title, body, current=None):
    return theme.page(f"{title} · {theme.SITE_TITLE}", body, depth=path.count("/"), description=title,
                      canonical=base + path.removesuffix("index.html"), current=current)


def cross_references(results, glossary, tools, problems):
    links = defaultdict(list)
    for result in results:
        rid = result["id"]
        pairs = [("related", ("Related result", "Related result")), ("supersedes", ("Earlier result", "Later result"))]
        for key, (label, reverse) in pairs:
            for other in result.get(key, []):
                if portal.ID_RE.fullmatch(other):
                    links[rid].append((result_path(other), f"{label} {other}"))
                    links[other].append((result_path(rid), f"{reverse} {rid}"))
    for term in glossary.get("term", []):
        for rid in term.get("results", []):
            links[rid].append((f'glossary/index.html#term-{term["slug"]}', plain(term["term"])))
    for tool in tools.get("utility", []):
        for rid in tool.get("related", []):
            links[rid].append((f'tools/index.html#tool-{tool["id"]}', tool["name"]))
    for method in tools.get("mechanism", []):
        for rid in method.get("results", []) + method.get("barriers", []):
            links[rid].append((f'tools/index.html#{method["id"]}', method["name"]))
    for problem in problems.get("problem", []):
        for rid in problem.get("registry_ids", []):
            links[rid].append((f'open-problems/index.html#{problem["id"].lower()}', problem["title"]))
    for slug, (_, name, _, ids) in CONSTANTS.items():
        for rid in ids:
            links[rid].append((f"constants/{slug}/index.html", name))
    return links


_CONTEXT = {}  # inverse relations, neighbours and phases, filled by catalogue_pages


def connections(result):
    """The typed relations of a result in both directions, each with the other result's title."""
    by_id, inverse = _CONTEXT["by_id"], _CONTEXT["inverse"]
    blocks = []
    for field, (label, reverse) in portal.RELATIONS.items():
        for heading, ids in ((label, result.get(field, [])), (reverse, inverse.get(result["id"], {}).get(field, []))):
            ids = [x for x in ids if x in by_id]
            if ids:
                blocks.append(f'<dt>{esc(heading)}</dt>' + "".join(
                    f'<dd>{link("../../" + result_path(x), x)} {esc(plain(by_id[x]["title"]))}</dd>' for x in ids))
    return f'<dl class="relations">{"".join(blocks)}</dl>' if blocks else ""


def neighbours(rid):
    prev_, next_ = _CONTEXT["neighbours"].get(rid, (None, None))
    by_id = _CONTEXT["by_id"]
    items = []
    if prev_:
        items.append(f'<a rel="prev" href="../{prev_.lower()}/index.html">← {esc(prev_)} '
                     f'<span>{esc(plain(by_id[prev_]["title"]))}</span></a>')
    if next_:
        items.append(f'<a rel="next" href="../{next_.lower()}/index.html">{esc(next_)} '
                     f'<span>{esc(plain(by_id[next_]["title"]))}</span> →</a>')
    return f'<nav class="pager" aria-label="Neighbouring results">{"".join(items)}</nav>' if items else ""


def result_detail(result, base, manifest, papers, related, feature, known_ids):
    rid = result["id"]
    title = f'{rid} · {public_text(result["title"])}'
    family = rid.split("-")[0].lower()
    path = result_path(rid)
    status = result["status"]
    label = ev(status) if status in theme.EVIDENCE else esc(EVIDENCE[status])
    body = f'<p><a href="../../catalogue/index.html#{family}">Browse this result family</a></p>'
    heading = title if len(title) < 125 else title[:120].rsplit(" ", 1)[0] + "…"
    if feature:
        heading = rid + " · " + {
            "OP-01":"Addition spectrum", "LS-01":"Finite prime supports",
            "GF-524":"The gap for π and log 2", "GF-530":"How slowly can the gap grow?",
            "GF-512":"Eventual digit counts", "GF-513":"Infinitely frequent excess",
            "GF-482":"Restricted approximations to e", "GF-04":"Euler’s product and word occurrence",
            "GF-442":"Binary word coverage", "GF-450":"Jacobi’s identity and its consequences",
            "GF-376":"Discrepancy of E(4)", "GF-87":"Two calibrated frontiers",
        }.get(rid, result["title"])
    original = f'<p class="sub">{esc(title)}</p>' if heading != title else ""
    group = _groups().get(result.get("group"))
    subject = (f' · Subject · <a href="../../groups/{group["key"]}/index.html">{esc(group["title"])}</a>'
               if group else "")
    phase = _CONTEXT.get("phases", {}).get(rid)
    registered = (f' · Registered in <a href="../../history/index.html#{esc(phase["key"])}">'
                  f'{esc(phase["title"].split(" · ")[0])}</a>' if phase else "")
    body += f'<h1>{esc(heading)}</h1>{feature}{original}<p>Registry evidence · {label}{subject}{registered}</p>'
    body += site_reader.summary(result)
    body += f'<h2 id="statement">Registry statement</h2>{prose(result["statement"], known_ids=known_ids)}'
    body += f'<h2 id="scope">Scope</h2>{prose(result["scope"], known_ids=known_ids)}'

    declarations = []
    for name in result.get("lean", []):
        entry = manifest[name]
        declarations.append(f'{source_declaration(entry)} · {link("../../" + declaration_path(name), "Directory entry")}')
    proofs = source_items(result.get("proof", []))
    inputs = [prose(value) for value in as_list(result.get("inputs"))]
    for key in result.get("reconstructs", []):
        src = _sources().get(key, {})
        inputs.insert(0, f'<strong>Reconstruction.</strong> This result independently reconstructs the main theorem of '
                         f'{esc(src.get("authors", key))}, {esc(src.get("title", ""))}; the theorem is theirs. Benchmark '
                         "statuses resting on it are marked as outside work.")
    provisional = portal.provisional_text(result, _sources())
    if provisional:
        inputs.append(f'<strong>Provisional.</strong> {esc(provisional)} '
                      f'{repo_link("docs/external-inputs.md", "Source register")}')
    computations = source_items(as_list(result.get("computation")))
    body += section("Human-readable proofs", proofs)
    body += section("Lean declarations", declarations)
    body += section("External input", inputs)
    body += section("Finite certificate or computation", computations)

    editions = [link(f'../../papers/{portal.dir_name(p["dir"])}/index.html', f'{p["title"]} · {p["version"]}')
                for p in papers if p["current"] and rid in p.get("results", []) + p.get("principal", [])]
    body += section("Manuscript" if len(editions) == 1 else "Manuscripts", editions)
    connected = connections(result)
    if connected:
        body += f'<h2 id="connections">How it connects</h2>{connected}'
    def related_item(target, text):
        other = re.fullmatch(r"results/([a-z]+-[0-9]+)/index\.html", target)
        title = _CONTEXT["by_id"].get(other[1].upper()) if other else None
        return link("../../" + target, public_text(text)) + (f" {esc(plain(title['title']))}" if title else "")

    related_items = [related_item(target, text) for target, text in sorted(set(related))]
    body += section("Related results, definitions, methods and questions", related_items)
    citation = f"{title}. Arithmetic Digit Distributions. {base}{path}"
    body += (f'<h2 id="cite">Cite this result</h2><p>{repo_link(f"docs/results.md#{rid.lower()}", "Source registry entry")}</p>'
             f'<pre><code>{esc(citation)}</code></pre>')
    body += neighbours(rid)
    toc = [("statement", "Statement"), ("scope", "Scope")]
    for key, label_, present in (("proof", "Human-readable proofs", proofs), ("lean", "Lean declarations", declarations),
                                 ("inputs", "External input", inputs), ("certificate", "Finite certificate or computation", computations)):
        if present:
            body = body.replace(f"<h2>{label_}</h2>", f'<h2 id="{key}">{label_}</h2>')
            toc.append((key, label_.split(" or ")[0]))
    if connected:
        toc.append(("connections", "How it connects"))
    toc.append(("cite", "Citation"))
    return theme.page(f"{title} · {theme.SITE_TITLE}", body, depth=2, description=title, toc=toc,
                      canonical=base + path.removesuffix("index.html"), current="results",
                      crumbs=[("Results", "../index.html"), ("Catalogue", f"../../catalogue/index.html#{family}"),
                              (rid, None)])


def static_catalogue(results, base, records):
    family = defaultdict(list)
    topic = defaultdict(list)
    alpha = defaultdict(list)
    for r in results:
        family[r["id"].split("-")[0]].append(r)
        topic[r["topic"]].append(r)
        letter = r["title"][0].upper()
        alpha[letter if letter.isascii() and letter.isalpha() else "0–9 and symbols"].append(r)

    def rows(group, prefix="../"):
        return html_list(link(prefix + result_path(r["id"]), f'{r["id"]} · {public_text(r["title"])}')
                         for r in group)

    body = '<h1>Result catalogue</h1><p><a href="../reader/index.html">Search summaries and statements</a> or browse by family, topic or title.</p>'
    body += ('<p><a href="#families">Families</a> · <a href="topics/index.html">Topics</a> · <a href="titles/index.html">A–Z</a> · '
             '<a href="#papers">Paper editions</a> · <a href="../declarations/index.html">Lean declarations</a></p>')
    body += '<h2 id="families">Families</h2>' + html_list(
        link(f"#{key.lower()}", f"{key} · {label} ({len(family[key])})")
        for key, (label, _) in portal.FAMILIES.items() if family[key])
    for key, items in family.items():
        body += f'<h3 id="{key.lower()}">{key} · {esc(portal.FAMILIES[key][0])}</h3>{rows(items)}'

    body += '<h2 id="papers">Paper editions</h2>' + html_list(
        link(record_url(record, "../"), f'{record["id"]} · {record["title"]}')
        for record in records if record["type"] == "paper")

    topics_body = (
        '<h1>Result catalogue by topic</h1>'
        '<p><a href="../index.html">Families and paper editions</a> · <a href="../titles/index.html">A–Z by title</a> · '
        '<a href="../../reader/index.html">Search summaries</a></p>'
        '<h2 id="topics">Topics</h2>'
        + html_list(link(f"#topic-{key}", portal.TOPICS[key]) for key in portal.TOPICS if topic[key])
    )
    for key, items in topic.items():
        topics_body += f'<h3 id="topic-{key}">{esc(portal.TOPICS[key])}</h3>{rows(items, "../../")}'

    titles_body = (
        '<h1>Result catalogue A–Z by title</h1>'
        '<p><a href="../index.html">Families and paper editions</a> · <a href="../topics/index.html">Topics</a> · '
        '<a href="../../reader/index.html">Search summaries</a></p>'
        '<h2 id="titles">A–Z by result title</h2>'
        + html_list(link("#title-" + (letter.lower() if len(letter) == 1 else "symbols"), letter) for letter in sorted(alpha))
    )
    for letter, items in sorted(alpha.items()):
        anchor = letter.lower() if len(letter) == 1 else "symbols"
        titles_body += f'<h3 id="title-{anchor}">{esc(letter)}</h3>{rows(sorted(items, key=lambda r: r["title"].casefold()), "../../")}'

    return {
        "catalogue/index.html": publish_page(base, "catalogue/index.html", "Result catalogue", body, "results"),
        "catalogue/topics/index.html": publish_page(base, "catalogue/topics/index.html", "Result catalogue by topic", topics_body, "results"),
        "catalogue/titles/index.html": publish_page(base, "catalogue/titles/index.html", "Result catalogue A–Z by title", titles_body, "results"),
    }


# Old links point at declarations/index.html#decl-<name> or #module-<module>; the index sends them to the module page.
REDIRECT_JS = """(function () {
  'use strict';
  var hash = location.hash.slice(1);
  if (!hash) { return; }
  var id = hash;
  try { id = decodeURIComponent(hash); } catch (e) { return; }
  if (document.getElementById(id)) { return; }
  if (id.indexOf('module-') === 0) {
    var m = id.slice(7).replace(/^NormalityChecker\\./, '').toLowerCase();
    location.replace(m + '/index.html');
  } else if (id.indexOf('decl-') === 0 && window.fetch) {
    fetch('where-v1.json').then(function (r) { return r.json(); }).then(function (w) {
      var i = w.names[id.slice(5)];
      if (i !== undefined) { location.replace(w.modules[i] + '/index.html' + location.hash); }
    }).catch(function () {});
  }
}());
"""


def load_units():
    data = tomllib.loads((portal.ROOT / "docs/data/lean-units.toml").read_text(encoding="utf-8"))
    return {"NormalityChecker." + m: u for u in data.get("unit", []) for m in u.get("modules", [])}


def first_paragraph(doc):
    return " ".join((doc or "").strip().split("\n\n")[0].split())


def doc_html(doc):
    """A Lean docstring paragraph: `code` spans, **bold** and $…$ or \\(…\\) formulas, with nothing left as source."""
    out, cursor = [], 0
    for match in re.finditer(r"`([^`]+)`", doc):
        out.append(inline_math(doc[cursor:match.start()]))
        out.append(f"<code>{esc(match[1])}</code>")
        cursor = match.end()
    out.append(inline_math(doc[cursor:]))
    return re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", "".join(out))


def declaration_directory(entries, results, base):
    """The declaration index (topics, units and modules) and one page per module."""
    modules = defaultdict(list)
    for entry in entries:
        modules[entry["module"]].append(entry)
    registered = defaultdict(list)
    for result in results:
        for name in result.get("lean", []):
            registered[name].append(result["id"])
    topics = portal.load_topics()
    units = load_units()
    pages = {}

    def module_page(module):
        items = sorted(modules[module], key=lambda e: (e["line"], e["name"]))
        rows = []
        for entry in items:
            name = entry["name"]
            ids = " · ".join(link("../../" + result_path(rid), rid) for rid in registered[name])
            doc = first_paragraph(entry.get("doc"))
            rows.append(f'<li id="{esc(declaration_anchor(name))}"><span class="small">{esc(entry.get("kind", ""))}</span> '
                        f'<code>{source_declaration(entry)}</code>' + (f" · {ids}" if ids else "")
                        + (f'<br><span class="decl-doc">{doc_html(doc)}</span>' if doc else "") + "</li>")
        unit = units.get(module)
        source = items[0]["file"] if items else ""
        body = (f"<h1>{esc(module)}</h1><p class=\"page-sub\">{len(items)} declarations"
                + (f' · build unit {esc(unit["name"])} ({esc(unit["title"])})' if unit else "")
                + f' · {repo_link(source, "source file")}</p>'
                + f'<ul class="decls">{"".join(rows)}</ul>')
        return theme.page(f"{module} · Lean declarations", body, depth=2, current="declarations",
                          description=f"The {len(items)} Lean declarations of {module}.",
                          canonical=base + module_path(module).removesuffix("index.html"),
                          crumbs=[("Verify", "../../verification/index.html"),
                                  ("Lean declarations", "../index.html"), (module.removeprefix("NormalityChecker."), None)])

    def module_item(module):
        n = len(modules[module])
        cited = sum(1 for e in modules[module] if registered[e["name"]])
        return (f'<li id="module-{esc(module)}"><a href="{module_slug(module)}/index.html">{esc(module.removeprefix("NormalityChecker."))}</a> '
                f'<span class="small">{n} declarations' + (f", {cited} cited by results" if cited else "") + "</span></li>")

    used = set()
    body = (f'<h1>Lean declarations</h1><p class="page-sub">{len(entries):,} declarations in {len(modules)} modules, '
            "by topic. Each module has a page listing its declarations with their source lines and the results that "
            f'cite them.</p><p>{repo_link("docs/data/lean-units.toml", "Build units")} · '
            f'{repo_link("docs/theorems-by-module.md", "Repository directory by module")}</p>')
    body += html_list(link(f"#topic-{key}", topic["title"]) for key, topic in topics.items())
    for key, topic in topics.items():
        topic_modules = sorted(set(topic["modules"]) & modules.keys(), key=str.casefold)
        if not topic_modules:
            # Older topic maps use module paths relative to NormalityChecker/.
            topic_modules = sorted({"NormalityChecker." + m.replace("/", ".") for m in topic["modules"]}
                                   & modules.keys(), key=str.casefold)
        fresh = [m for m in topic_modules if m not in used]
        used.update(fresh)
        body += f'<h2 id="topic-{esc(key)}">{esc(topic["title"])}</h2>'
        if fresh:
            body += '<ul class="modules">' + "".join(module_item(m) for m in fresh) + "</ul>"
        shared = [m for m in topic_modules if m not in fresh]
        if shared:
            body += "<p class=\"small\">Also: " + " · ".join(
                f'<a href="{module_slug(m)}/index.html">{esc(m.removeprefix("NormalityChecker."))}</a>' for m in shared) + "</p>"
    other = sorted(modules.keys() - used, key=str.casefold)
    if other:
        body += '<h2 id="other-modules">Other modules</h2><ul class="modules">' + "".join(module_item(m) for m in other) + "</ul>"
    pages["declarations/index.html"] = theme.page(
        f"Lean declarations · {theme.SITE_TITLE}", body, depth=1, current="declarations",
        description="Lean declarations by topic and module.", canonical=base + "declarations/",
        head_extra=('<script src="redirect.js" defer></script>',))
    for module in modules:
        pages[module_path(module)] = module_page(module)
    order = sorted(modules, key=str.casefold)
    index = {m: i for i, m in enumerate(order)}
    pages["declarations/where-v1.json"] = json.dumps(
        {"schema": 1, "modules": [module_slug(m) for m in order],
         "names": {e["name"]: index[e["module"]] for e in entries}},
        ensure_ascii=False, separators=(",", ":")) + "\n"
    pages["declarations/redirect.js"] = REDIRECT_JS
    return pages


def record_url(record, prefix):
    url = record["url"]
    return url if url.startswith("https://") else prefix + url


def objective_tags(text, topic):
    checks = {
        "normality": r"\b(?:normality|normal|uniformity|equidistribution)\b",
        "nonnormality": r"\b(?:nonnormal\w*|non-normal\w*|frequency bias|translation kernel)\b",
        "distribution": r"\b(?:discrepanc\w*|frequenc\w*|digit counts?|word coverage)\b",
        "limitations": r"\b(?:barriers?|limitations?|obstructions?|counterexamples?|impossibility|undecidab\w*)\b",
    }
    selected = [key for key, pattern in checks.items() if re.search(pattern, text, re.I)]
    implied = {"discrepancy": "distribution", "coverage": "distribution", "counterexamples": "limitations"}.get(topic)
    if implied and implied not in selected:
        selected.append(implied)
    return selected


def radix_tags(title):
    tags = set(re.findall(r"\b(?:base|radix)[ -](\d+)\b", title, re.I))
    for word, radix in (("binary", "2"), ("ternary", "3"), ("decimal", "10"), ("hexadecimal", "16")):
        if re.search(rf"\b{word}\b", title, re.I):
            tags.add(radix)
    if re.search(r"\b(?:every|each|all)[ -](?:fixed |integer )?(?:bases?|radices|radix)\b", title, re.I):
        tags.add("all")
    return sorted(tags)


def search_data(results, papers, entries, glossary, tools, problems, benchmarks):
    records, full_text = [], {}

    def add(kind, key, title, url, *, aliases=(), summary="", heavy="", **fields):
        uid = f"{kind}:{key}"
        safe_aliases = list(dict.fromkeys(plain(s) for s in aliases if s and not site_glossary.public_leaks(s)))
        records.append(dict(key=uid, id=key, type=kind, title=plain(title), url=url, aliases=safe_aliases,
                            summary=summary if kind == "result" else plain(summary)[:200], **fields))
        if heavy:
            full_text[uid] = plain(heavy)

    related = defaultdict(list)
    by_constant = defaultdict(list)
    for slug, (bench, _, _, ids) in CONSTANTS.items():
        for rid in list(ids) + benchmarks[bench]["registry_ids"]:
            by_constant[rid].append(slug)

    for r in results:
        rid, title, topic = r["id"], r["title"], r["topic"]
        names = r.get("lean", [])
        for name in names:
            related[name].append(rid)
        aliases = [item for name in names for item in (name, name.rsplit(".", 1)[-1])]
        if rid == "GF-87":
            aliases.extend(["frontier", "convergence frontier"])
        tags = set(by_constant[rid]) | {key for key, pattern in CONSTANT_PATTERNS.items() if re.search(pattern, title, re.I)}
        add("result", rid, title, result_path(rid), aliases=aliases, summary=r["blurb"],
            heavy=f'{r["statement"]} {r["scope"]}', family=rid.split("-")[0], topic=topic, constants=sorted(tags),
            objective=objective_tags(title, topic), evidence=r["status"], radix=radix_tags(title),
            group=r.get("group", ""), quantifiers=r.get("quantifiers", []))

    for e in entries:
        name = e["name"]
        add("declaration", name, name, declaration_path(name),
            aliases=[e["label"], name.removeprefix("NormalityChecker.")], heavy=public_text(e.get("doc", "")),
            related=related[name])

    for p in sorted(papers, key=lambda p: (p["number"], p.get("version", ""))):
        title = p["title"]
        number = p["number"]
        edition = p.get("version", "")
        if number == "S":
            add("paper", "S", title, "papers/s/index.html", aliases=["Paper S", "pi discrepancy", "log 2 discrepancy"],
                summary="Public preprint on the discrepancy gap for π and log 2 in each fixed radix.",
                constants=["pi", "log-2"], objective=["distribution"], radix=["all"])
            continue
        if number == "P":
            add("paper", "P", title, "papers/p/index.html", aliases=["Paper P", "quadratic binary ones", "sqrt 2 ones", "golden ratio ones"],
                summary="Public preprint on lower bounds for binary ones of irreducible monic quadratic irrationals.",
                constants=["sqrt-2", "phi"], objective=["distribution"], radix=["2"])
            continue
        if p["current"]:
            url = f'papers/{portal.dir_name(p["dir"])}/index.html'
        else:
            url = f'{theme.REPO}/blob/{p["release"]}/{p["dir"]}/paper.pdf'
        label = f"Paper {number}"
        add("paper", f"{label} · {edition}", title, url, aliases=[label, *p.get("keywords", [])],
            summary="Current manuscript edition" if p["current"] else "Superseded manuscript edition · tagged PDF",
            heavy=p.get("abstract", ""), objective=objective_tags(title, ""))

    for slug, (bid, name, aliases, _) in CONSTANTS.items():
        add("constant", bid, name, f"constants/{slug}/index.html", aliases=aliases,
            summary=f'Full normality: {benchmarks[bid]["full_normality"]}.', constants=[slug],
            objective=list(OBJECTIVES), evidence="open")
    focused_ids = {spec[0] for spec in CONSTANTS.values()}
    for bid, bench in benchmarks.items():
        if bid not in focused_ids:
            add("constant", bid, bench["name"], f"constants/{bid.lower()}/index.html", aliases=[bench["formula"]],
                summary=f'Full normality: {bench["full_normality"]}.')

    for term in glossary.get("term", []):
        slug = term["slug"]
        aliases = term.get("aliases", []) + as_list(term.get("notation"))
        if slug == "discrepancy":
            aliases += ["D⁺", "D^+", "D⁻", "D^-", "D_N"]
        heavy = " ".join(term.get(k, "") for k in ("definition", "example", "distinction"))
        add("concept", slug, term["term"], f"glossary/index.html#term-{slug}", aliases=aliases,
            summary=term["short"], heavy=heavy)
    for collection, kind, field, prefix in (("utility", "utility", "question", "tool-"),
                                            ("mechanism", "method", "problem", "")):
        for item in tools.get(collection, []):
            add(kind, item["id"], item["name"], f'tools/index.html#{prefix}{item["id"]}',
                aliases=[item.get("command", "")], summary=item[field],
                heavy=" ".join(item.get(k, "") for k in ("guarantee", "example", "example_result")))
    for problem in problems.get("problem", []):
        pid = problem["id"]
        add("problem", pid, problem["title"], f"open-problems/index.html#{pid.lower()}",
            aliases=problem.get("tracker_ids", []), summary=problem["project_status"],
            heavy=" ".join(problem.get(k, "") for k in ("statement", "open_part")))
    for key, title in OBJECTIVES.items():
        add("objective", key, title, f"learn/index.html#{key}", objective=[key])
    add("lesson", "binary-word-example", "Disjunctivity, word frequencies and the eight-digit example",
        "learn/index.html#words", aliases=["disjunctive", "00101101", "overlapping words"],
        summary="The binary prefix has four zeros and four ones. The word 101 occurs twice among six triples.",
        objective=["normality", "distribution"], radix=["2"])
    return records, full_text


def search_page(base):
    def select(name, label, options):
        choices = ''.join(f'<option value="{esc(key)}">{esc(value)}</option>' for key, value in options.items())
        return (f'<div><label for="search-{name}">{label}</label><select name="{name}" id="search-{name}">'
                f'<option value="">Any</option>{choices}</select></div>')

    filters = [select("type", "Type", KINDS), select("objective", "Related objective", OBJECTIVES),
               select("constant", "Constant", {key: spec[1] for key, spec in CONSTANTS.items()}),
               select("family", "Result family", {key: key for key in portal.FAMILIES}),
               select("radix", "Radix", {"2": "2", "3": "3", "4": "4", "5": "5", "8": "8", "10": "10",
                                         "16": "16", "all": "All integer radices"}),
               select("evidence", "Evidence", EVIDENCE),
               select("subject", "Subject", {g["key"]: f'{g["number"]:02d} · {g["title"]}' for g in portal.load_groups()}),
               select("asserts", "Asserts", portal.QUANTIFIERS)]
    body = f'''<h1>Search the research site</h1>
<p>Search by permanent ID, theorem name, mathematical term or paper title.</p>
<form action="index.html" method="get" id="site-search" class="gloss-controls" role="search" hidden>
<div><label for="search-q">Search terms</label><input id="search-q" name="q" type="search" maxlength="240"></div>
<details id="narrow"><summary>Filter by type, objective, constant, family, radix, evidence, subject or what a result asserts</summary><div class="filter-grid">{"".join(filters)}</div></details>
<div><button type="submit">Search</button> <a href="index.html" id="search-reset">Clear search</a></div>
</form>
<p id="search-status" role="status" aria-live="polite"></p>
<ol id="search-results" aria-label="Search results"></ol>
<button id="search-more" type="button" hidden>Show more results</button>
<noscript><p>The search box uses JavaScript. These directories contain the complete source listings.</p></noscript>
<h2>Browse without search</h2>
<ul><li><a href="../reader/index.html">Search summaries by phase, subject and evidence</a></li>
<li><a href="../catalogue/index.html">Registered results by family, topic and title</a></li>
<li><a href="../declarations/index.html">Lean declarations by module</a></li>
<li><a href="../catalogue/index.html#papers">Paper editions</a></li>
<li><a href="../constants/index.html">The 50 benchmark constants</a></li>
<li><a href="../groups/index.html">Results by subject</a></li>
<li><a href="../barriers/index.html">Barrier atlas</a></li>
<li><a href="../history/index.html">Research history</a></li>
<li><a href="../learn/index.html">Concepts and worked examples</a></li>
<li><a href="../glossary/index.html">Glossary</a></li>
<li><a href="../tools/index.html#find">Proof mechanisms and utilities</a></li>
<li><a href="../open-problems/index.html#problems">Open-problem registry</a></li></ul>
'''
    return theme.page(f"Search · {theme.SITE_TITLE}", body, depth=1, description="Search results and Lean declarations",
                      canonical=f"{base}search/", current="search",
                      head_extra=('<script src="../assets/search.js" defer></script>',))


def catalogue_pages(results, papers, base, glossary, tools, problems, features):
    """Return generated pages and versioned search assets keyed by site-relative paths."""

    base = base.rstrip("/") + "/"
    manifest, entries = portal.load_manifest()
    if not results or not entries or not papers:
        raise ValueError("The catalogue requires results, declarations and papers")
    source_lines = {}
    for entry in entries:
        name = entry["file"]
        if name not in source_lines:
            source_lines[name] = (portal.ROOT / name).read_text(encoding="utf-8").splitlines()
        line = entry["line"]
        if not 1 <= line <= len(source_lines[name]) or entry["label"] not in source_lines[name][line - 1]:
            raise ValueError(f"Stale declaration source {name}:{line} ({entry['name']})")
    if len(manifest) != len(entries):
        raise ValueError("Duplicate declaration names in the manifest")
    _DECL_MODULE.clear()
    _DECL_MODULE.update({e["name"]: e["module"] for e in entries})
    known_ids = {r["id"] for r in results}
    if len(known_ids) != len(results):
        raise ValueError("Duplicate IDs in the result registry")
    missing = {name for r in results for name in r.get("lean", []) if name not in manifest}
    if missing:
        raise ValueError(f"Missing catalogue declarations: {', '.join(sorted(missing))}")
    cited = set(features) | {rid for _, _, _, ids in CONSTANTS.values() for rid in ids}
    if cited - known_ids:
        raise ValueError(f"Unknown catalogue result IDs: {', '.join(sorted(cited - known_ids))}")

    papers = list(papers)
    from site_postings import records as postings
    posted, ledger, _ = postings()
    registered_ids = {str((p.get("metadata") or {}).get("id") or "") for p in papers if p["current"]}
    if posted["id"] not in registered_ids:
        papers.append(dict(number="S", title=posted["title"], families=[], results=["GF-524", "GF-530"],
                           version=posted["platform_version"], dir="papers/s", current=True))
    for rec in ledger:
        rid = rec["id"]
        if rid == "candidate-p-quadratic-binary-ones-short" and rid not in registered_ids:
            ver = rec["versions"][-1]
            meta = portal.read_metadata(portal.ROOT / "papers" / ver["dir"])
            if meta:
                papers.append(dict(number="P", title=meta["title"], families=[], results=meta.get("registry_ids", []),
                                   version=ver.get("platform_version", ver["version"]), dir="papers/p", current=True))
    if len({(p["number"], p.get("version", "")) for p in papers}) != len(papers):
        raise ValueError("Duplicate paper edition in the catalogue")
    benchmarks = {b["id"]: b for b in portal.load_benchmarks()[0]["constant"]}
    records, full_text = search_data(results, papers, entries, glossary, tools, problems, benchmarks)
    if len({record["key"] for record in records}) != len(records):
        raise ValueError("Duplicate key in the search index")
    order = [r["id"] for r in results]
    _CONTEXT.update(by_id={r["id"]: r for r in results}, inverse=portal.inverse_relations(results),
                    phases=portal.phase_of(portal.load_phases()),
                    neighbours={rid: (order[i - 1] if i else None, order[i + 1] if i + 1 < len(order) else None)
                                for i, rid in enumerate(order)})
    links = cross_references(results, glossary, tools, problems)
    pages = {result_path(r["id"]): result_detail(r, base, manifest, papers, links[r["id"]],
                                                features.get(r["id"], ""), known_ids) for r in results}
    pages.update(static_catalogue(results, base, records))
    pages.update({
        "search/index.html": search_page(base),
        "assets/search-v1.json": json.dumps({"schema": 1, "kinds": KINDS, "evidence": EVIDENCE, "records": records},
                                            ensure_ascii=False, separators=(",", ":")) + "\n",
        "assets/search-text-v1.json": json.dumps({"schema": 1, "text": full_text}, ensure_ascii=False,
                                                separators=(",", ":")) + "\n",
        "assets/search.js": Path(__file__).with_name("search.js").read_text(encoding="utf-8"),
    })
    pages.update(site_reader.reader_pages(results, base))
    pages.update(declaration_directory(entries, results, base))
    return pages
