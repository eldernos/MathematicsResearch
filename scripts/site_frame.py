"""The frame of the research site: the Start and About pages, the constants index, and the home page's status
strip, entry paths and recent-results panel. Every count comes from the registry, the declaration manifest, the
benchmark suite and docs/data/phases.toml, so nothing here is edited when the research advances."""

from __future__ import annotations

import portal
from site_theme import (AI_STATEMENT, REPO, REVIEW_STATEMENT, SITE_TITLE, BUILD, esc, link, page, repo_link)

FEATURED_CONSTANTS = {"BC-08": "pi", "BC-09": "log-2", "BC-01": "sqrt-2", "BC-04": "phi", "BC-16": "e"}


def facts(results):
    return portal.status_facts(results, portal.load_manifest()[1], portal.load_phases())


def status_strip(results, up="") -> str:
    f = facts(results)
    items = [f'<li><a href="{up}catalogue/index.html"><strong>{f["results"]:,}</strong> registered results</a></li>',
             f'<li><a href="{up}declarations/index.html"><strong>{f["declarations"]:,}</strong> Lean theorems and lemmas</a></li>',
             f'<li><a href="{up}papers/index.html"><strong>{f["preprints"]}</strong> public preprints</a></li>',
             f'<li>Research through <a href="{up}history/index.html"><strong>{esc(f["latest"]["title"])}</strong></a></li>']
    if f["as_of"]:
        items.append(f'<li>Benchmark statuses as of <a href="{up}constants/index.html"><strong>{esc(f["as_of"])}</strong></a></li>')
    build = BUILD.get()
    if build:
        items.append(f'<li>Build <a href="{REPO}/commit/{esc(build)}"><code>{esc(build[:10])}</code></a></li>')
    return '<ul class="status-strip" aria-label="Status">' + "".join(items) + "</ul>"


def entry_paths(up="", heading="h2") -> str:
    return f"""<div class="start-paths wide">
<section><{heading}><a href="{up}learn/index.html">New to the subject</a></{heading}>
<p>Start from eight binary digits and reach a theorem on limiting discrepancy.</p>
<ul><li><a href="{up}learn/index.html">What can eight digits tell us?</a></li>
<li><a href="{up}glossary/index.html">Glossary of terms and evidence labels</a></li>
<li>{repo_link("docs/guide-newcomers.md", "A guided tour without prerequisites")}</li></ul></section>
<section><{heading}><a href="{up}results/index.html">Checking a theorem</a></{heading}>
<p>Find a statement with its hypotheses, scope, written proof and literature.</p>
<ul><li><a href="{up}results/index.html">Results by objective and family</a></li>
<li><a href="{up}constants/index.html">The 50 benchmark constants</a></li>
<li>{repo_link("docs/guide-mathematicians.md", "Guide for mathematicians")}</li></ul></section>
<section><{heading}><a href="{up}verification/index.html">Auditing the Lean</a></{heading}>
<p>Read the formal statements, the axiom audit and how to reproduce the build.</p>
<ul><li><a href="{up}verification/index.html">Formal verification and reproducibility</a></li>
<li><a href="{up}declarations/index.html">Every Lean declaration</a></li>
<li>{repo_link("docs/guide-formal-review.md", "Guide for Lean reviewers")}</li></ul></section>
</div>"""


def recent_results(results, up="", count=3) -> str:
    """The latest phases that registered results, newest first, with their headlines."""
    by_id = {r["id"]: r for r in results}
    phases = [p for p in portal.load_phases() if p.get("kind") == "phase" and p.get("results")]
    cards = []
    for p in reversed(phases[-count:]):
        ids = [i for i in p["results"] if i in by_id]
        shown = ", ".join(f'<a href="{up}results/{i.lower()}/index.html" title="{esc(by_id[i]["title"])}">{i}</a>'
                          for i in ids[:6])
        more = f" and {len(ids) - 6} more" if len(ids) > 6 else ""
        when = p["end"].isoformat() if p.get("end") else ""
        cards.append(f'<li><h3>{esc(p["title"])}</h3><p>{esc(p.get("headline", ""))}</p>'
                     f'<p class="small">{esc(when)} · {shown}{more}</p></li>')
    return '<ol class="recent">' + "".join(cards) + "</ol>"


def start_page(results, base) -> str:
    body = f"""<h1>Start</h1>
<p class="page-sub">Where to begin, depending on what you want to do.</p>
<p class="lede">The project studies the digits of explicit real numbers: when arithmetic structure forces a number to
be normal, when it prevents normality, how far the digits can be from uniform, and which methods cannot settle these
questions. Every claim carries an evidence label.</p>
{status_strip(results, "../")}
{entry_paths("../")}
<h2>Reading the evidence</h2>
<p>A <em>kernel-verified</em> statement is checked by the Lean proof assistant; a <em>paper proof</em> is a complete
written argument; a <em>finite certificate</em> is an exact check on a stated range and proves nothing beyond it.
The <a href="../verification/index.html#evidence">verification page</a> defines all seven labels.</p>
<h2>About the project</h2>
<p>How the work was done, how to cite it and the limits of its review are on the <a href="../about/index.html">About page</a>.</p>
"""
    return page("Start", body, depth=1, description="Where to begin with the research: concepts, theorems and the Lean audit.",
                canonical=base + "start/", current="start")


def about_page(results, base) -> str:
    f = facts(results)
    body = f"""<h1>About</h1>
<p class="page-sub">Purpose, scale, how the work was done, how to cite it and its licence.</p>
<h2 id="purpose">Purpose</h2>
<p>The project began with an attempt to understand the binary digits of ln 2 through the arithmetic of its rational
approximations. It grew into a study of when arithmetic structure forces or prevents normality, pursued through four
objectives: prove normality, prove nonnormality, describe digit distributions exactly, and prove that given methods
cannot succeed. {repo_link("docs/research-objectives.md", "The objectives")} define what counts as progress on each,
and a fixed roster of <a href="../constants/index.html">50 benchmark constants</a> measures it.</p>
<h2 id="scale">Scale</h2>
{status_strip(results, "../")}
<p>The Lean library is checked by the Lean 4 kernel with Mathlib; the {repo_link("docs/verification.md", "verification guide")}
gives the toolchain, the axiom audit and the commands that reproduce the build.</p>
<h2 id="how">How the work was done</h2>
<p>{esc(AI_STATEMENT)}</p>
<p class="notice warn">{esc(REVIEW_STATEMENT)}</p>
<h2 id="cite">How to cite</h2>
<p>Cite a manuscript by its alphaXiv record or its release tag, listed on the <a href="../papers/index.html">papers page</a>
with BibTeX. Cite the repository through {repo_link("CITATION.cff", "CITATION.cff")}. Cite a result by its permanent
identifier, such as OP-01, which never changes or is reused.</p>
<h2 id="licence">Licence</h2>
<p>Code is under the {repo_link("LICENSE", "MIT licence")}; the manuscripts and their designated accompanying files are
under {repo_link("LICENSE-MANUSCRIPTS.md", "CC BY 4.0")}.</p>
<h2 id="contact">Corrections and questions</h2>
<p>Mathematical review is the most useful contribution. Report an error, a gap between a formal statement and its prose,
or an earlier source as a <a href="{REPO}/issues">GitHub issue</a>, quoting the result identifier
({repo_link("CONTRIBUTING.md", "how to report")}).</p>
<p class="small">{f["results"]:,} results · {f["declarations"]:,} declarations · {esc(SITE_TITLE)}</p>
"""
    return page("About", body, depth=1, description="Purpose, scale, method, citation and licence of the research.",
                canonical=base + "about/", current="about")


STATUS_LABELS = {"zero_normal": "D<sub>N</sub> → 0", "strict_upper_bound": "D⁺ &lt; 1",
                 "maximal_K_b": "D<sub>N</sub> → 1 (in K<sub>b</sub>)", "exact_positive": "exact positive limit",
                 "proved_non_disjunctive": "proved not disjunctive"}


def status_label(value) -> str:
    """A benchmark status as text, with the discrepancy statuses written as the statements they record."""
    value = str(value)
    return STATUS_LABELS.get(value) or esc(value.replace("_", " "))


ORIGIN_TEXT = {"project": "established by a result of this project",
               "external": "established since the program began, by outside work"}


def status_cell(c, field, label, by_id, sources) -> str:
    origin, provisional = portal.status_origin(c, field, by_id, sources)
    mark = ""
    if origin in ORIGIN_TEXT:
        note = ORIGIN_TEXT[origin] + ("; rests on a source not yet published after refereeing" if provisional else "")
        mark = (f' <span class="orig orig-{origin}" title="{esc(note)}" aria-hidden="true">'
                f'{portal.ORIGIN_MARK[origin]}{"†" if provisional else ""}</span>'
                f'<span class="vh"> ({esc(note)})</span>')
    cls = f' class="orig-{origin}"' if origin in ORIGIN_TEXT else ""
    return f'<td data-label="{esc(label)}"{cls}>{status_label(c.get(field, ""))}{mark}</td>'


def origin_counts(c_data, by_id, sources):
    """Statuses and constants by origin, over the four status columns."""
    counts = {"project": [0, set()], "external": [0, set()], "provisional": [0, set()]}
    for c in c_data["constant"]:
        for k in portal.STATUS_FIELDS:
            origin, provisional = portal.status_origin(c, k, by_id, sources)
            for key in ([origin] if origin in counts else []) + (["provisional"] if provisional else []):
                counts[key][0] += 1
                counts[key][1].add(c["id"])
    return {k: (n, len(ids)) for k, (n, ids) in counts.items()}


def constants_page(results, base) -> str:
    c_data, _ = portal.load_benchmarks()
    as_of = c_data.get("meta", {}).get("status_as_of", "")
    by_id = {r["id"]: r for r in results}
    sources = portal.load_sources()
    n = origin_counts(c_data, by_id, sources)
    groups = {}
    for c in c_data["constant"]:
        groups.setdefault(c["category"], []).append(c)
    fields = portal.CONSTANT_FIELDS[:4]
    rows = []
    for cat, items in groups.items():
        rows.append(f'<tr><th colspan="{len(fields) + 3}" scope="colgroup" class="cat">'
                    f'{esc(portal.BENCH_CAT_MAP.get(cat, cat.replace("_", " ")))}</th></tr>')
        for c in items:
            slug = FEATURED_CONSTANTS.get(c["id"])
            name = f'<a href="{c["id"].lower()}/index.html">{esc(c["name"])}</a>' + (
                f' · <a class="small" href="{slug}/index.html">reading page</a>' if slug else "")
            cells = "".join(status_cell(c, k, label, by_id, sources) for k, label in fields)
            rows.append(f'<tr><th scope="row">{esc(c["id"])}</th><td class="name">{name}</td>{cells}'
                        f'<td class="num" data-label="Results">{len(c.get("registry_ids", []))}</td></tr>')
    head = "".join(f'<th scope="col">{esc(label)}</th>' for _, label in fields)
    body = f"""<h1>Constants</h1>
<p class="page-sub">The fixed roster of 50 benchmark constants and what is proved about each.</p>
<p>Statuses as of {esc(as_of)}. A status changes only when a registered result or a named published theorem
establishes it; finite digit statistics never change one. Each constant has a page listing its statuses, the
registered results that name it, the barriers aimed at it and its open problems; five also have a reading page, which
explains in prose what is proved and what each bound needs. Whole classes of numbers, such as the Stoneham numbers
α(b, c) and their polynomial images, are tracked as {link("../families/index.html", "arithmetic families")}. In the discrepancy column, D<sub>N</sub> is the discrepancy of the first N shifts and
D⁺ its upper limit. {link("../progress/index.html", "Progress by objective")} ·
{repo_link("docs/benchmarks/classical-constants.toml", "the benchmark data")}</p>
<p class="origin-key"><span class="orig orig-project" aria-hidden="true">◆</span> <strong>Established by this
project</strong>: the recorded evidence for the status is a registered result of this project, and the status was not
recorded as known before the program began ({n["project"][0]} statuses of {n["project"][1]} constants).
<span class="orig orig-external" aria-hidden="true">◇</span> <strong>Outside work</strong>: established since then by
work outside the project, including statuses whose only evidence here is our independent reconstruction of an
outside theorem ({n["external"][0]} statuses). <strong>†</strong>: the evidence rests on a source not yet
published after refereeing ({n["provisional"][0]} statuses; {link("../verification/index.html#evidence", "evidence labels")}).
Unmarked statuses were known before the program. The marks record where the evidence comes from, not priority: some
statuses marked ◆ follow quickly from classical facts, and none has had independent human review.</p>
<div class="scroll wide"><table class="records constants">
<caption>The 50 benchmark constants, by category</caption>
<thead><tr><th scope="col">ID</th><th scope="col">Constant</th>{head}<th scope="col" class="num">Results</th></tr></thead>
<tbody>{"".join(rows)}</tbody></table></div>
"""
    return page("Constants", body, depth=1, description="The 50 benchmark constants: normality, simple normality, "
                "disjunctivity and discrepancy status, with the results that name each.",
                canonical=base + "constants/", current="constants")
