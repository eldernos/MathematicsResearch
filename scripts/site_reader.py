"""Result reader. Classic script data keeps file:// browsing independent of fetch."""
import json
from pathlib import Path

import portal
import site_theme as theme
from site_theme import esc


def summary(result):
    value = result.get("blurb")
    if not isinstance(value, str) or not value.strip() or len(value) > 280:
        raise ValueError(f'{result["id"]}: missing or invalid blurb')
    return f'<p class="result-blurb" data-result="{esc(result["id"])}">{esc(value)}</p>'


def reader_pages(results, base):
    import site_catalogue as cat

    groups = {g["key"]: g["title"] for g in portal.load_groups()}
    phases = portal.load_phases()
    by_id = portal.phase_of(phases)
    labels = {p["key"]: p["title"].split(" · ")[0] for p in reversed(phases) if p.get("results")}
    constants, families = portal.load_benchmarks()
    benchmarks = {r["id"]: [] for r in results}
    for item in constants["constant"] + families["family"]:
        for rid in item.get("registry_ids", []):
            if rid in benchmarks:
                benchmarks[rid].append(item["id"])
    rows = []
    for r in results:
        summary(r)
        rid = r["id"]
        phase = by_id[rid]["key"]
        rows.append(dict(id=rid, title=cat.plain(r["title"]), blurb=r["blurb"],
                         evidence=r["status"], status=theme.EVIDENCE[r["status"]],
                         phase=phase, period=labels[phase], group=r["group"], subject=groups[r["group"]],
                         benchmarks=benchmarks[rid], url="../" + cat.result_path(rid),
                         text=cat.plain(r["statement"] + " " + r["scope"]),
                         lean=" ".join(r.get("lean", []))))
    if len(benchmarks) != len(rows):
        raise ValueError("Duplicate reader IDs")

    def select(key, title, options):
        used = {row[key] for row in rows}
        choices = "".join(f'<option value="{esc(k)}">{esc(v)}</option>'
                          for k, v in options.items() if k in used)
        return (f'<label>{title}<select name="{key}"><option value="">All</option>'
                f'{choices}</select></label>')

    body = f"""<h1>Result reader</h1>
<p>Explore {len(rows):,} results. Open a title for the complete statement, scope and supporting evidence.</p>
<p class="jump">Browse by <a href="../groups/index.html">subject</a> ·
<a href="../history/index.html">phase</a> · <a href="../catalogue/index.html">family or title</a> ·
<a href="../verification/index.html#evidence">Evidence guide</a></p>
<p>Summaries and statements work offline in the downloaded site. GitHub sources and external references require a connection.</p>
<noscript><p>Choose a subject above for summaries without JavaScript. Use your browser’s Find command on that page.</p></noscript>
<div id="reader" hidden>
<form role="search" aria-label="Registered results">
<label>Search titles, summaries, statements and scope
<input name="q" type="search" placeholder="Try π, LS-45 or binary digits"></label>
<div class="reader-filters">{select("group", "Subject", groups)}
{select("phase", "Phase", labels)}{select("evidence", "Evidence", theme.EVIDENCE)}</div>
<button type="reset">Clear filters</button>
</form>
<p role="status" id="reader-count"></p>
<ol id="reader-list"></ol><button type="button" id="reader-more">Show more results</button>
</div>"""
    head = ('<link rel="stylesheet" href="../assets/reader.css">',
            '<script defer src="../assets/reader-data.js"></script>',
            '<script defer src="../assets/reader.js"></script>')
    pages = {"reader/index.html": theme.page("Result reader · " + theme.SITE_TITLE, body, depth=1,
             description="Search results by subject, phase and evidence.", current="results",
             canonical=base + "reader/", head_extra=head)}
    data = json.dumps(rows, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    pages["assets/reader-data.js"] = "window.readerRows=" + data + ";\n"
    for name in ("reader.js", "reader.css"):
        pages["assets/" + name] = Path(__file__).with_name(name).read_text(encoding="utf-8")
    return pages
