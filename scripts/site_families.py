"""Generated page families of the research site: one page per benchmark constant, one per subject group, the
barrier atlas and the research history. Every page is built from the registry, docs/data/groups.toml,
docs/data/phases.toml, the benchmark suite and the barrier atlas; none is edited by hand."""

from __future__ import annotations

import tomllib
from collections import defaultdict

import portal
import site_catalogue as cat
import site_frame
import site_glossary
from site_theme import REPO, esc, ev, link, page, repo_link

LEADING = portal.LEADING


def _known(results):
    return {r["id"] for r in results}


def result_row(r, up, sources) -> str:
    mark = (" ★" if r.get("principal") else "") + (" †" if portal.provisional_sources(r, sources) else "")
    return (f'<li><a href="{up}results/{r["id"].lower()}/index.html">{esc(r["id"])}</a> '
            f'{esc(cat.plain(r["title"]))}{mark} {ev(r["status"])}</li>')


def bc_path(bid) -> str:
    return f"constants/{bid.lower()}/index.html"


def load_barriers():
    data = tomllib.loads((portal.ROOT / "docs/atlas/barriers.toml").read_text(encoding="utf-8"))
    return data.get("meta", {}), data.get("barrier", [])


def load_problems():
    return tomllib.loads((portal.ROOT / "docs/benchmarks/open-problems.toml").read_text(encoding="utf-8")).get("problem", [])


# ---------------------------------------------------------------------------
# One page per benchmark constant

def constant_pages(results, base) -> dict:
    c_data, _ = portal.load_benchmarks()
    as_of = c_data.get("meta", {}).get("status_as_of", "")
    by_id = {r["id"]: r for r in results}
    known = set(by_id)
    sources = portal.load_sources()
    _, barriers = load_barriers()
    problems = load_problems()
    pages = {}
    for c in c_data["constant"]:
        bid = c["id"]
        up = "../../"
        rows = "".join(f'<tr><th scope="row">{esc(label)}</th>'
                       + (site_frame.status_cell(c, k, label, by_id, sources) if k in portal.STATUS_FIELDS
                          else f"<td>{site_frame.status_label(c.get(k, ''))}</td>") + "</tr>"
                       for k, label in portal.CONSTANT_FIELDS)
        reading = site_frame.FEATURED_CONSTANTS.get(bid)
        parts = [f"<h1>{esc(bid)} · {esc(c['name'])}</h1>",
                 f'<p class="page-sub">{esc(c["formula"])}. {esc(c["arithmetic_nature"][:1].upper() + c["arithmetic_nature"][1:])}. '
                 f'Radices: {esc(c["radices_scope"])}.</p>']
        if reading:
            parts.append(f'<p class="notice"><a href="../{reading}/index.html">Read the reading page for {esc(c["name"])}</a>: '
                         "what is proved, what each bound needs and what remains open, in prose.</p>")
        parts.append(f'<h2 id="status">Status as of {esc(as_of)}</h2>')
        parts.append(f'<div class="scroll"><table class="status"><tbody>{rows}'
                     f'<tr><th scope="row">Evidence label</th><td>{esc(str(c.get("evidence", "")))}</td></tr></tbody></table></div>')
        parts.append('<p class="small">In the first four rows, ◆ marks a status established by a result of this project · ◇ by outside work since the program '
                     'began · † rests on a source not yet published after refereeing · unmarked: known before the '
                     'program. The marks record where the evidence comes from, not priority '
                     '(<a href="../index.html">all constants</a>).</p>')
        for key, label in (("discrepancy_summary", "Discrepancy"), ("notes", "Notes")):
            if c.get(key):
                parts.append(f"<h2>{label}</h2>" + cat.prose(c[key], depth=2, known_ids=known))
        radix = [r for r in c.get("radix_results", []) if isinstance(r, dict)]
        if radix:
            parts.append("<h2>Per-radix records</h2><ul>" + "".join(
                f'<li><strong>{esc(r.get("radix", ""))}</strong>, {esc(str(r.get("property", "")).replace("_", " "))}: '
                f'{esc(str(r.get("status", "")).replace("_", " "))} ({esc(r.get("evidence", ""))}). '
                f'{cat.prose(r.get("source", ""), depth=2, known_ids=known).removeprefix("<p>").removesuffix("</p>")}</li>'
                for r in radix) + "</ul>")
        ids = [x for x in c.get("registry_ids", []) if x in by_id]
        if ids:
            parts.append(f'<h2 id="results">Registered results ({len(ids)})</h2><ul class="plain">'
                         + "".join(result_row(by_id[x], up, sources) for x in ids) + "</ul>")
        aimed = [b for b in barriers if bid in b.get("benchmarks", [])]
        if aimed:
            parts.append(f'<h2 id="barriers">Barriers ({len(aimed)})</h2><ul>' + "".join(
                f'<li><a href="{up}barriers/index.html#{b["id"].lower()}">{esc(b["id"])}</a> {esc(cat.plain(b["name"]))}: '
                f'blocks {esc(cat.plain(b["blocked_mechanism"]))}</li>' for b in aimed) + "</ul>")
        open_ = [p for p in problems if bid in p.get("bc_ids", [])]
        if open_:
            parts.append(f'<h2 id="open">Open problems ({len(open_)})</h2><ul>' + "".join(
                f'<li><a href="{up}open-problems/index.html#{p["id"].lower()}">{esc(p["id"])}</a> {esc(cat.plain(p["title"]))}</li>'
                for p in open_) + "</ul>")
        if c.get("external_sources"):
            parts.append("<h2>External sources</h2><ul>" + "".join(
                f"<li>{esc(cat.plain(s))}</li>" for s in c["external_sources"]) + "</ul>")
        parts.append(f'<p class="small">Data: {repo_link("docs/benchmarks/classical-constants.toml", "classical-constants.toml")} · '
                     f'{repo_link(f"docs/constants/{bid.lower()}.md", "repository page")}</p>')
        pages[bc_path(bid)] = page(f"{bid} · {c['name']}", "\n".join(parts), depth=2, current="constants",
                                   description=f"Benchmark {bid}, {c['name']}: statuses, results, barriers and open problems.",
                                   canonical=base + bc_path(bid).removesuffix("index.html"),
                                   crumbs=[("Constants", "../index.html"), (bid, None)])
    return pages


# ---------------------------------------------------------------------------
# One page per arithmetic family

FAMILY_FIELDS = portal.CONSTANT_FIELDS[:5]
NO_MARKS = ("Family statuses carry no origin marks. The benchmark data records what was known before the program only "
            "for the 50 constants, and a family status such as <em>partial</em> or <em>classified</em> often joins "
            "members settled in the literature with members first settled here. The summary and the registered results "
            "show which is which.")


def bf_path(fid) -> str:
    return f"families/{fid.lower()}/index.html"


def family_pages(results, base) -> dict:
    _, f_data = portal.load_benchmarks()
    as_of = f_data.get("meta", {}).get("status_as_of", "")
    by_id = {r["id"]: r for r in results}
    known = set(by_id)
    sources = portal.load_sources()
    _, barriers = load_barriers()
    problems = load_problems()
    pages, rows = {}, []
    for f in f_data["family"]:
        fid, up = f["id"], "../../"
        cells = "".join(f'<td data-label="{esc(label)}">{site_frame.status_label(f.get(k, "open"))}</td>'
                        for k, label in FAMILY_FIELDS)
        rows.append(f'<tr><th scope="row">{esc(fid)}</th><td class="name"><a href="{fid.lower()}/index.html">'
                    f'{esc(f["name"])}</a></td>{cells}<td class="num" data-label="Results">'
                    f'{len(f.get("registry_ids", []))}</td></tr>')
        table = "".join(f'<tr><th scope="row">{esc(label)}</th><td>{site_frame.status_label(f.get(k, "open"))}</td></tr>'
                        for k, label in portal.CONSTANT_FIELDS)
        parts = [f"<h1>{esc(fid)} · {esc(f['name'])}</h1>",
                 f'<p class="page-sub">Radices: {esc(f.get("radices_scope", ""))}</p>',
                 "<h2>Definition</h2>" + cat.prose(f["definition"], depth=2, known_ids=known),
                 f'<h2 id="status">Status as of {esc(as_of)}</h2>',
                 f'<div class="scroll"><table class="status"><tbody>{table}<tr><th scope="row">Evidence label</th>'
                 f'<td>{esc(str(f.get("evidence", "")))}</td></tr></tbody></table></div>',
                 '<p class="small">A value without a qualifier holds for every member. <em>Classified</em>: every member '
                 "is decided by an explicit criterion; <em>partial</em>: an explicit subfamily is decided and the "
                 f"other members are open. {NO_MARKS}</p>",
                 '<h2 id="summary">What is proved</h2>' + cat.prose(f["summary"], depth=2, known_ids=known),
                 '<h2 id="open">What remains open</h2>' + cat.prose(f.get("open_frontier", ""), depth=2, known_ids=known)]
        ids = [x for x in f.get("registry_ids", []) if x in by_id]
        if ids:
            parts.append(f'<h2 id="results">Registered results ({len(ids)})</h2><ul class="plain">'
                         + "".join(result_row(by_id[x], up, sources) for x in ids) + "</ul>")
        aimed = [b for b in barriers if fid in b.get("benchmarks", [])]
        if aimed:
            parts.append(f'<h2 id="barriers">Barriers ({len(aimed)})</h2><ul>' + "".join(
                f'<li><a href="{up}barriers/index.html#{b["id"].lower()}">{esc(b["id"])}</a> {esc(cat.plain(b["name"]))}</li>'
                for b in aimed) + "</ul>")
        open_ = [p for p in problems if fid in p.get("bf_ids", [])]
        if open_:
            parts.append(f'<h2 id="problems">Open problems ({len(open_)})</h2><ul>' + "".join(
                f'<li><a href="{up}open-problems/index.html#{p["id"].lower()}">{esc(p["id"])}</a> {esc(cat.plain(p["title"]))}</li>'
                for p in open_) + "</ul>")
        if f.get("external_sources"):
            parts.append("<h2>External sources</h2><ul>" + "".join(
                f"<li>{esc(cat.plain(s))}</li>" for s in f["external_sources"]) + "</ul>")
        parts.append(f'<p class="small">Data: {repo_link("docs/benchmarks/arithmetic-families.toml", "arithmetic-families.toml")}</p>')
        pages[bf_path(fid)] = page(f"{fid} · {f['name']}", "\n".join(parts), depth=2, current="families",
                                   description=f"Arithmetic family {fid}, {f['name']}: statuses, results and open parts.",
                                   canonical=base + bf_path(fid).removesuffix("index.html"),
                                   crumbs=[("Results", "../../results/index.html"), ("Families", "../index.html"),
                                           (fid, None)])
    head = "".join(f'<th scope="col">{esc(label)}</th>' for _, label in FAMILY_FIELDS)
    body = (f"<h1>Arithmetic families</h1>\n<p class=\"page-sub\">The {len(rows)} benchmark families: whole classes of "
            "numbers, such as Stoneham numbers and their images, with what is proved for every member.</p>\n"
            f"<p>Statuses as of {esc(as_of)}. Unlike the fixed roster of {link('../constants/index.html', '50 constants')}, "
            f"new families take the next free number. {NO_MARKS}</p>\n"
            '<div class="scroll wide"><table class="records constants"><caption>The benchmark families</caption>'
            f'<thead><tr><th scope="col">ID</th><th scope="col">Family</th>{head}<th scope="col" class="num">Results</th>'
            f'</tr></thead><tbody>{"".join(rows)}</tbody></table></div>')
    pages["families/index.html"] = page("Arithmetic families", body, depth=1, current="families",
                                        description="The benchmark families of numbers and what is proved for every member.",
                                        canonical=f"{base}families/",
                                        crumbs=[("Results", "../results/index.html"), ("Families", None)])
    return pages


# ---------------------------------------------------------------------------
# Subject groups

def group_pages(results, base) -> dict:
    groups = portal.load_groups()
    phases = portal.load_phases()
    phase_by_id = portal.phase_of(phases)
    sources = portal.load_sources()
    known = _known(results)
    by_group = defaultdict(list)
    for r in results:
        by_group[r.get("group")].append(r)
    pages = {}
    rows = []
    for g in groups:
        order = portal.lineage_order(by_group.get(g["key"], []), results, g.get("leading", []))
        lead = order[0][0] if order else None
        rows.append(f'<li><div class="name"><a href="{g["key"]}/index.html">{g["number"]:02d} · {esc(g["title"])}</a></div>'
                    f'<div class="what">{len(order)} results'
                    + (f' · leading: <a href="../results/{lead["id"].lower()}/index.html">{esc(lead["id"])}</a> '
                       f'{esc(cat.plain(lead["title"]))}' if lead else "") + "</div></li>")
        parts = [f"<h1>{esc(g['title'])}</h1>",
                 f'<p class="page-sub">Subject {g["number"]} of {len(groups)} · {len(order)} registered results</p>',
                 cat.prose(g["summary"], depth=2, known_ids=known)]
        quoted, history = 0, []
        for r, depth in order:
            ph = phase_by_id.get(r["id"])
            meta = f'{ev(r["status"])}' + (f' · {esc(ph["title"])}' if ph else "")
            if depth == 0 and quoted < LEADING:
                quoted += 1
                if history:
                    parts.append('<ul class="lineage">' + "".join(history) + "</ul>")
                    history = []
                parts.append(f'<section class="lead"><h2 id="{r["id"].lower()}"><a href="../../results/{r["id"].lower()}/index.html">'
                             f'{esc(r["id"])}</a> · {esc(cat.plain(r["title"]))}{" ★" if r.get("principal") else ""}</h2>'
                             f'<p class="small">{meta}</p>{cat.prose(r["statement"], depth=2, known_ids=known)}</section>')
                continue
            mark = (" ★" if r.get("principal") else "") + (" †" if portal.provisional_sources(r, sources) else "")
            history.append(f'<li class="d{min(depth, 4)}">{"improves " if depth else ""}'
                           f'<a href="../../results/{r["id"].lower()}/index.html">{esc(r["id"])}</a> '
                           f'{esc(cat.plain(r["title"]))}{mark} <span class="small">{meta}</span></li>')
        if history:
            parts.append(("<h2>Further results and their history</h2>" if quoted else "")
                         + '<ul class="lineage">' + "".join(history) + "</ul>")
        parts.append('<p class="small">Results that no later result improves come first, those the running review '
                     'cites for this subject leading; beneath each are the results it improves, newest first. ★ principal '
                     'result · † rests on a source not yet published after refereeing.</p>')
        pages[f"groups/{g['key']}/index.html"] = page(
            f"{g['title']} · Subjects", "\n".join(parts), depth=2, current="groups",
            description=f"{g['title']}: what is proved, strongest first, with the history beneath it.",
            canonical=f"{base}groups/{g['key']}/", crumbs=[("Results", "../../results/index.html"),
                                                          ("Subjects", "../index.html"), (g["title"], None)])
    body = (f"<h1>Subjects</h1>\n<p class=\"page-sub\">The {len(known)} registered results in {len(groups)} subjects, "
            "each with its strongest statements first.</p>\n"
            f'<ul class="rows two">{"".join(rows)}</ul>')
    pages["groups/index.html"] = page("Subjects", body, depth=1, current="groups",
                                      description="Every registered result, by subject.", canonical=f"{base}groups/",
                                      crumbs=[("Results", "../results/index.html"), ("Subjects", None)])
    return pages


# ---------------------------------------------------------------------------
# Barrier atlas

def barrier_page(results, base) -> dict:
    meta, barriers = load_barriers()
    by_id = {r["id"]: r for r in results}
    known = set(by_id)
    counts = {k: sum(1 for b in barriers if b["category"] == k) for k in portal.BARRIER_CATEGORIES}
    toc = [(k.replace("_", "-"), t) for k, t in portal.BARRIER_CATEGORIES.items() if counts[k]]
    parts = ["<h1>Barriers</h1>",
             f'<p class="page-sub">The {len(barriers)} rigorous limitations in the atlas: which method each blocks, for '
             "which property, and what a proof would need to get past it.</p>",
             f"<p>Status as of {esc(meta.get('status_as_of', ''))}. A barrier blocks a method; it does not settle the "
             "property, and the atlas changes no benchmark status. "
             f"{repo_link('docs/atlas/barriers.toml', 'Atlas data')} · {repo_link('docs/barriers.md', 'repository page')}</p>"]
    for key, title in portal.BARRIER_CATEGORIES.items():
        items = [b for b in barriers if b["category"] == key]
        if not items:
            continue
        parts.append(f'<h2 id="{key.replace("_", "-")}">{esc(title)} ({len(items)})</h2>')
        for b in items:
            refs = [f'<a href="../results/{x.lower()}/index.html">{esc(x)}</a>' for x in b.get("registry_ids", []) if x in known]
            bench = [f'<a href="../{bc_path(x)}">{esc(x)}</a>' if x.startswith("BC-") else
                     f'<a href="../{bf_path(x)}">{esc(x)}</a>' if x.startswith("BF-") else esc(x)
                     for x in b.get("benchmarks", [])]
            parts.append(
                f'<section class="barrier" id="{b["id"].lower()}"><h3>{esc(b["id"])} · {esc(cat.plain(b["name"]))}</h3>'
                f'<dl><dt>Target</dt><dd>{esc(cat.plain(b["target_property"]))}</dd>'
                f'<dt>Blocks</dt><dd>{esc(cat.plain(b["blocked_mechanism"]))}</dd>'
                f'<dt>Statement</dt><dd>{cat.prose(b["statement"], depth=1, known_ids=known)}</dd>'
                f'<dt>Witness or bound</dt><dd>{cat.prose(b["witness_or_bound"], depth=1, known_ids=known)}</dd>'
                f'<dt>To bypass</dt><dd>{cat.prose(b["bypass_conditions"], depth=1, known_ids=known)}</dd>'
                f'<dt>Evidence</dt><dd>{esc(b.get("evidence_level", ""))}'
                + (f' · Lean: {esc(cat.plain(b["lean_scope"]))}' if b.get("lean_scope") else "") + "</dd>"
                + (f'<dt>Results</dt><dd>{" · ".join(refs)}</dd>' if refs else "")
                + (f'<dt>Benchmarks</dt><dd>{" · ".join(bench)}</dd>' if bench else "")
                + "</dl></section>")
    return {"barriers/index.html": page("Barriers", "\n".join(parts), depth=1, current="barriers", toc=toc,
                                        description="The barrier atlas: rigorous limitations of methods, with what "
                                                    "would bypass each.", canonical=f"{base}barriers/")}


# ---------------------------------------------------------------------------
# Research history

def history_page(results, base) -> dict:
    phases = portal.load_phases()
    by_id = {r["id"]: r for r in results}
    items = []
    for p in reversed(phases):
        facts = []
        if p.get("start"):
            facts.append(p["start"].isoformat() if p["start"] == p.get("end") else
                         f'{p["start"].isoformat()} to {p["end"].isoformat()}')
        if p.get("first_commit"):
            facts.append(link(f'{REPO}/compare/{p["first_commit"]}~1...{p["last_commit"]}',
                              f'{p["commits"]} commit{"s" if p["commits"] != 1 else ""}'))
        if p.get("review"):
            facts.append(repo_link(p["review"], "running review"))
        for rec in (x for x in p.get("receipts", []) if not site_glossary.public_leaks(x)):
            facts.append(repo_link(rec, "receipt"))
        for folder in p.get("folders", [])[:1]:
            facts.append(repo_link(folder, "notes"))
        ids = [x for x in p.get("results", []) if x in by_id]
        res = ", ".join(f'<a href="../results/{x.lower()}/index.html" title="{esc(cat.plain(by_id[x]["title"]))}">{x}</a>'
                        for x in ids)
        items.append(f'<li id="{esc(p["key"])}"><h2>{esc(p["title"])}</h2>'
                     f'<p>{esc(cat.plain(p.get("headline", "")))}</p>'
                     f'<p class="small">{" · ".join(facts)}</p>'
                     + (f'<p class="small">{len(ids)} result{"s" if len(ids) != 1 else ""}: {res}</p>' if ids else "")
                     + "</li>")
    body = ("<h1>History</h1>\n<p class=\"page-sub\">Every checkpoint, phase and interval, newest first, with its "
            "headline, dates, commits, receipt and results.</p>\n"
            f'<p>{repo_link("docs/data/phases.toml", "Chronology data")} · '
            f'{repo_link("docs/chronology.md", "repository page")} · <a href="../about/index.html">About the project</a></p>'
            f'<ol class="timeline">{"".join(items)}</ol>')
    return {"history/index.html": page("History", body, depth=1, current="history",
                                       description="The research history: every checkpoint and phase with its results.",
                                       canonical=f"{base}history/")}


def all_pages(results, base) -> dict:
    pages = {}
    pages.update(constant_pages(results, base))
    pages.update(family_pages(results, base))
    pages.update(group_pages(results, base))
    pages.update(barrier_page(results, base))
    pages.update(history_page(results, base))
    return pages
