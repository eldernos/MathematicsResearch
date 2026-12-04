"""Public rendering of the occurrence benchmark registry (docs/benchmarks/occurrence-benchmarks.toml).

The registry is validated by scripts/occurrence_benchmarks.py. This module renders

* a short summary with the counts and the reading rules, used on the open-problems page, and
* the full table of rows, used on the progress page.

Everything rendered is public material from the registry. ``occurrence_benchmarks.validate`` rejects private paths,
hosts, databases and addresses in the source, and scripts/site.py scans the rendered HTML again. Nothing here is a
claim about the mathematics: a status is what a registered result or a named published theorem establishes, and
cross-provider AI review is not independent human peer review.
"""

from __future__ import annotations

import occurrence_benchmarks as ob
from site_theme import ev, esc, repo_link, result_link

EVIDENCE_KEY = {
    "Kernel-verified": "lean",
    "Lean-supported paper proof": "lean+paper",
    "Paper proof": "paper",
    "Finite certificate": "computation",
    "External input": "external",
    "Conditional": "conditional",
    "Open": "open",
}
BC_FILE = "docs/benchmarks/classical-constants.toml"
BF_FILE = "docs/benchmarks/arithmetic-families.toml"
SCHEMA = "docs/benchmarks/OCCURRENCE-SCHEMA.md"
DATA_FILE = ob.FILE
TARGET_KIND_LABEL = {"digit": "digit", "word": "word", "every_digit": "every digit", "every_word": "every finite word"}


def status_cell(value: str, label: str) -> str:
    """A status as text, so that no color is needed to read it. Open cells are dimmed."""
    cls = "dim" if value == "Open" else ""
    cls_attr = f' class="{cls}"' if cls else ""
    return f'<td{cls_attr} data-label="{esc(label)}">{esc(value)}</td>'


def target_text(e: dict) -> str:
    if e["target_kind"] in ("digit", "word"):
        return f'{TARGET_KIND_LABEL[e["target_kind"]]} {e["target"]}'
    return TARGET_KIND_LABEL[e["target_kind"]]


def links_cell(e: dict) -> str:
    parts = [repo_link(BC_FILE, i) for i in e["bc_ids"]] + [repo_link(BF_FILE, i) for i in e["bf_ids"]]
    parts += [f'<a href="../open-problems/index.html#{esc(i.lower())}">{esc(i)}</a>' for i in e["eop_ids"]]
    parts += [result_link(i) for i in e["registry_ids"]]
    return " · ".join(parts)


def summary_html(data: dict) -> str:
    """The counts, as a paragraph. Rows are triples of a constant, a radix and a target."""
    s = ob.summary(data)
    decided = s["total"] - s["open_rows"]
    return (f'<p>The occurrence benchmark records {s["total"]} rows over {s["constants"]} constants. Each row is a '
            f'constant, a radix and a target digit or word, with five questions kept apart: infinite occurrence, the '
            f'strongest proved lower count, positive lower frequency, an exact limiting frequency and gap bounds. '
            f'{decided} rows prove something and {s["open_rows"]} are open. '
            f'{s["occurrence_proved"]} rows prove infinite occurrence, {s["positive_lower_proved"]} prove a positive '
            f'lower frequency and {s["exact_frequency_proved"]} prove an exact limiting frequency.</p>')


def table_html(data: dict) -> str:
    head = ("<tr>"
            '<th scope="col">Row</th><th scope="col">Constant</th><th scope="col" class="num">Base</th>'
            '<th scope="col">Target</th><th scope="col">Occurs infinitely often</th>'
            '<th scope="col">Strongest lower count</th><th scope="col">Positive lower frequency</th>'
            '<th scope="col">Exact frequency</th><th scope="col">Gap bounds</th><th scope="col">Scope</th>'
            '<th scope="col">Evidence</th><th scope="col">Links</th></tr>')
    rows = []
    for e in data["occurrence"]:
        rows.append(
            f'<tr id="{esc(e["id"].lower())}">'
            f'<th scope="row">{esc(e["id"])}</th>'
            f'<td class="name" data-label="Constant">{esc(e["constant"])}</td>'
            f'<td class="num" data-label="Base">{e["radix"]}</td>'
            f'<td data-label="Target">{esc(target_text(e))}</td>'
            + status_cell(e["known_infinite_occurrence"], "Occurs infinitely often")
            + f'<td data-label="Strongest lower count">{esc(e["strongest_lower_count"])}</td>'
            + status_cell(e["positive_lower_frequency"], "Positive lower frequency")
            + status_cell(e["exact_limiting_frequency"], "Exact frequency")
            + f'<td data-label="Gap bounds">{esc(e["gap_bounds"])}</td>'
            f'<td data-label="Scope">{esc(e["alignment_scope"])}</td>'
            f'<td data-label="Evidence">{ev(EVIDENCE_KEY[e["evidence"]])}</td>'
            f'<td data-label="Links">{links_cell(e)}</td></tr>')
    return ('<div class="scroll" role="region" aria-label="Occurrence benchmark rows" tabindex="0">'
            f'<table class="records"><caption class="small">Occurrence benchmark rows. Open cells are dimmed; every '
            f'status is also written as text.</caption><thead>{head}</thead><tbody>{"".join(rows)}</tbody></table></div>')


def notes_html(data: dict) -> str:
    """One definition list of the notes of each row, so that the exact scope of every row is readable."""
    items = "".join(
        f'<dt id="{esc(e["id"].lower())}-notes">{esc(e["id"])} · {esc(e["constant"])}, base {e["radix"]}, '
        f'{esc(target_text(e))}</dt><dd>{esc(e["notes"])} <span class="small">Source: {esc(e["source"])}</span></dd>'
        for e in data["occurrence"])
    return f'<dl class="terms">{items}</dl>'


def section_html(data: dict) -> str:
    """The full section for the progress page, without a heading."""
    return f"""{summary_html(data)}
<p class="notice warn">The fixed roster is not changed by this registry. A row never overwrites a stronger normality or discrepancy classification of the roster, and a trivial binary consequence of irrationality is recorded as elementary and never as a result about a constant. Finite digit statistics are finite measurements, and cross-provider AI review is not independent human peer review.</p>
{table_html(data)}
<p class="small">Format and mechanical checks: {repo_link(SCHEMA, "OCCURRENCE-SCHEMA.md")}. Data: {repo_link(DATA_FILE, "occurrence-benchmarks.toml")}.</p>
<details><summary>Exact scope and source of each row</summary>
{notes_html(data)}
</details>"""


def pointer_html(data: dict) -> str:
    """The short block for the open-problems page: counts and a link to the full table."""
    return f"""{summary_html(data)}
<p>The weak Borel occurrence problem EOP-14, Mahler's question EOP-13 and the sets of exponents of EOP-15 are the open questions that these rows feed. The full table is on the <a href="../progress/index.html#occurrence">Progress page</a>. Format: {repo_link(SCHEMA, "OCCURRENCE-SCHEMA.md")}.</p>"""
