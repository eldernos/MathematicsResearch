#!/usr/bin/env python3
"""Build the running project review (review/Review.html) from its sources.

Sources, all under review/:
  template/style.css   page style
  sections/*.html      narrative sections, assembled in file-name order
  phases/*.html        chronological review, one file per phase (01.html, 02.html, ...)
  commits.tsv          commit-by-commit review table (append-only)

The searchable evidence index is regenerated from the repository's registries
(docs/registry, docs/benchmarks, docs/atlas) and from commits.tsv, so it is always
in step with the snapshot being reviewed. Sections may use placeholders such as
{{n_results}}; see placeholders() for the list.

Usage:
  python3 review/build.py            # writes review/Review.html
  python3 review/build.py --check    # fails if commits.tsv misses a commit or Review.html is stale
  python3 review/build.py --pdf      # also prints review/Review.pdf with headless Chrome or Edge
"""
from __future__ import annotations

import argparse
import csv
import html
import json
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
REPO_URL = "https://github.com/eldernos/MathematicsResearch"
TITLE = "Arithmetic digit distributions | Running review"

STATUS_LABEL = {
    "lean": "Kernel-verified",
    "lean+paper": "Lean-supported paper proof",
    "paper": "Paper proof",
    "computation": "Finite certificate",
    "pending": "Pending formal proof",
    "withdrawn": "Withdrawn",
}

NAV = [
    ("#top", "Review"),
    ("#papers", "Preprints"),
    ("#missed", "Gaps"),
    ("#organization", "Organization"),
    ("#roadmap", "Roadmap"),
    ("#chron", "Phases"),
    ("#index", "Evidence index"),
]


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(ROOT), *args], check=True, capture_output=True,
                          text=True, encoding="utf-8").stdout


def load_toml(rel: str) -> dict:
    with open(ROOT / rel, "rb") as fh:
        return tomllib.load(fh)


def esc(value) -> str:
    return html.escape(str(value), quote=True)


def humanize(key: str) -> str:
    return key.replace("_", " ").capitalize()


def blob(sha: str, path: str) -> str:
    return f"{REPO_URL}/blob/{sha}/{path}"


def render_value(value) -> str:
    if isinstance(value, list):
        return " · ".join(render_value(v) for v in value)
    if isinstance(value, dict):
        if "url" in value:
            return f'<a href="{esc(value["url"])}">{esc(value.get("label", value["url"]))}</a>'
        return " · ".join(f"{esc(humanize(k))}: {render_value(v)}" for k, v in value.items())
    return esc(value)


def generic_rows(category: str, records: list[dict], summary_key: str, skip=("id",)) -> list[list[str]]:
    rows = []
    for rec in records:
        parts = []
        for key, value in rec.items():
            if key in skip or value in ("", [], {}, None):
                continue
            parts.append(f"<p><b>{esc(humanize(key))}</b> &nbsp; {render_value(value)}</p>")
        rows.append([category, rec["id"], str(rec.get(summary_key, "")), "".join(parts)])
    return rows


def result_rows(sha: str) -> tuple[list[list[str]], Counter]:
    rows, labels = [], Counter()
    digest_links = {}
    for path in sorted((ROOT / "docs/digest/id").glob("*.md")):
        for anchor in re.findall(r'<a id="([a-z]{2}-\d+)"></a>', path.read_text(encoding="utf-8")):
            rid = anchor.upper()
            if rid in digest_links:
                raise ValueError(f"Duplicate digest anchor for {rid}")
            digest_links[rid] = path.relative_to(ROOT).as_posix() + "#" + anchor
    for path in sorted((ROOT / "docs" / "registry").glob("[A-Z][A-Z].toml")):
        for rec in load_toml(f"docs/registry/{path.name}")["result"]:
            label = STATUS_LABEL.get(rec["status"], rec["status"])
            labels[label] += 1
            out = [f"<strong>{esc(label)} · {esc(rec.get('topic', ''))}</strong>",
                   f"<p>{esc(rec['blurb'])}</p>",
                   f"<p><b>Statement</b> &nbsp; {esc(rec.get('statement', ''))}</p>",
                   f"<p><b>Scope</b> &nbsp; {esc(rec.get('scope', ''))}</p>"]
            proofs = rec.get("proof", [])
            if proofs:
                out.append("<p>" + " ".join(
                    f'<a href="{esc(blob(sha, p))}">{esc(p)}</a> ' for p in proofs) + "</p>")
            for key, title in (("lean", "Lean"), ("inputs", "Inputs"), ("computation", "Computation"),
                               ("supersedes", "Supersedes"), ("improves", "Improves"),
                               ("specializes", "Special case of"), ("formalizes", "Formalizes"),
                               ("depends_on", "Uses"), ("related", "Related")):
                if rec.get(key):
                    out.append(f"<p><b>{title}</b> &nbsp; {render_value(rec[key])}</p>")
            anchor = rec["id"].lower()
            # Use the generated index, including split parts, rather than assuming
            # a record lies on the first page of its identifier range.
            href = digest_links[rec["id"]]
            out.append(f'<a href="{esc(blob(sha, href))}">Short proof route ↗</a> · '
                       f'<a href="{esc(blob(sha, "docs/results.md"))}#{anchor}">Full index ↗</a>')
            rows.append(["Results", rec["id"], rec["title"], "".join(out)])
    if set(digest_links) != {row[1] for row in rows}:
        raise ValueError("Digest and review result IDs differ")
    return rows, labels


def commit_paths() -> dict[str, list[str]]:
    """Paths changed by every commit against its first parent, in one git call."""
    out = git("log", "--diff-merges=first-parent", "--name-only", "--format=@@%H", "HEAD")
    paths, current = {}, None
    for line in out.splitlines():
        if line.startswith("@@"):
            current = line[2:]
            paths[current] = []
        elif line.strip() and current:
            paths[current].append(line.strip())
    return paths


def read_commits() -> list[dict]:
    with open(HERE / "commits.tsv", encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t", quoting=csv.QUOTE_NONE))


def commit_rows(commits: list[dict]) -> list[list[str]]:
    paths = commit_paths()
    rows = []
    for c in commits:
        sha = c["Commit"]
        listed = paths.get(sha, [])
        body = (f"<p><b>Review</b> &nbsp; {esc(c['Contribution'])}</p>"
                f"<p><b>Kind</b> &nbsp; {esc(c['Review category'])}</p>"
                f'<p><a href="{REPO_URL}/commit/{sha}">Commit and diff ↗</a> · '
                f"{esc(c['Changed paths'])} paths against first parent</p>")
        if listed:
            body += f"<p><b>Paths</b> &nbsp; {esc(' · '.join(listed[:400]))}" + (
                f" · … ({len(listed) - 400} more)" if len(listed) > 400 else "") + "</p>"
        rows.append(["Commits", f"{c['Ordinal']} · {sha[:8]}",
                     f"{c['Phase or era']} · {c['Git subject']}", body])
    return rows


def evidence_rows(sha: str, commits: list[dict]) -> tuple[list[list[str]], Counter]:
    rows, labels = result_rows(sha)
    bench = "docs/benchmarks"
    atlas = "docs/atlas"
    rows += generic_rows("Constants", load_toml(f"{bench}/classical-constants.toml")["constant"], "name")
    rows += generic_rows("Families", load_toml(f"{bench}/arithmetic-families.toml")["family"], "name")
    rows += generic_rows("Occurrence", load_toml(f"{bench}/occurrence-benchmarks.toml")["occurrence"], "constant")
    rows += generic_rows("Problems", load_toml(f"{bench}/open-problems.toml")["problem"], "title")
    rows += generic_rows("Barriers", load_toml(f"{atlas}/barriers.toml")["barrier"], "name")
    rows += generic_rows("Expansions", load_toml(f"{atlas}/expansions.toml")["expansion"], "name")
    rows += generic_rows("Frontiers", load_toml(f"{atlas}/convergence-frontiers.toml")["frontier"], "name")
    rows += generic_rows("Formal coverage", load_toml(f"{atlas}/formalization-coverage.toml")["result"],
                         "coverage_status")
    rows += commit_rows(commits)
    return rows, labels


def phase_files() -> list[Path]:
    def key(p: Path):
        m = re.match(r"(\d+)(.*)", p.stem)
        return (int(m.group(1)), m.group(2)) if m else (10 ** 6, p.stem)
    return sorted((HERE / "phases").glob("*.html"), key=key)


def jump_label(stem: str) -> str:
    m = re.match(r"0*(\d+)(.*)", stem)
    return m.group(1) + ("+" if m.group(2) else "") if m else stem


def placeholders(sha: str, commits: list[dict], labels: Counter, rows: list[list[str]]) -> dict[str, str]:
    cats = Counter(r[0] for r in rows)
    bench = load_toml("docs/benchmarks/classical-constants.toml")["constant"]
    full = Counter(c.get("full_normality", "") for c in bench)
    last_phase = max(int(re.match(r"\d+", p.stem).group(0)) for p in phase_files())
    return {
        **{"blurb_" + rec["id"].replace("-", "_"): esc(rec["blurb"])
           for path in (ROOT / "docs/registry").glob("[A-Z][A-Z].toml")
           for rec in load_toml(f"docs/registry/{path.name}")["result"]},
        "snapshot": sha,
        "snapshot_short": sha[:8],
        "last_phase": str(last_phase),
        "n_commits": str(len(commits)),
        "n_results": str(cats["Results"]),
        "n_lean": str(labels["Kernel-verified"]),
        "n_lean_paper": str(labels["Lean-supported paper proof"]),
        "n_paper": str(labels["Paper proof"]),
        "n_computation": str(labels["Finite certificate"]),
        "n_constants": str(cats["Constants"]),
        "n_families": str(cats["Families"]),
        "n_occurrence": str(cats["Occurrence"]),
        "n_problems": str(cats["Problems"]),
        "n_barriers": str(cats["Barriers"]),
        "n_expansions": str(cats["Expansions"]),
        "n_frontiers": str(cats["Frontiers"]),
        "n_formal": str(cats["Formal coverage"]),
        "bench_full_normality": ", ".join(f"{k or 'unset'} {v}" for k, v in sorted(full.items())),
    }


def fill(text: str, values: dict[str, str]) -> str:
    def sub(m):
        if m.group(1) not in values:
            raise KeyError(f"unknown placeholder {{{{{m.group(1)}}}}}")
        return values[m.group(1)]
    return re.sub(r"\{\{(\w+)\}\}", sub, text)


SCRIPT = """const el=id=>document.getElementById(id);let limit=40;
function refresh(reset=true){if(reset)limit=40;let q=el('query').value.toLowerCase().trim(),a=rows.filter(r=>r[0]==el('category').value&&r.join(' ').toLowerCase().includes(q));el('count').textContent=a.length+' matches · showing '+Math.min(limit,a.length);el('hits').replaceChildren();for(let r of a.slice(0,limit)){let d=document.createElement('details'),s=document.createElement('summary');s.textContent=r[1]+'   '+r[2];d.append(s);d.insertAdjacentHTML('beforeend',r[3]);el('hits').append(d)}el('more').hidden=a.length<=limit}
el('query').oninput=()=>refresh();el('category').onchange=()=>{el('query').value='';refresh()};el('more').onclick=()=>{limit+=40;refresh(false)};refresh()"""


def build(sha: str) -> str:
    commits = read_commits()
    rows, labels = evidence_rows(sha, commits)
    values = placeholders(sha, commits, labels, rows)
    style = (HERE / "template" / "style.css").read_text(encoding="utf-8")
    sections = [fill(p.read_text(encoding="utf-8"), values) for p in sorted((HERE / "sections").glob("*.html"))]
    phases = phase_files()
    jump = " ".join(f'<a href="#phase{p.stem}">{jump_label(p.stem)}</a>' for p in phases)
    chron = (
        '<h2 id="chron">The chronological review</h2><p>These are historical snapshots. Later statements take '
        "precedence for current status. In the early entries D⁺ denotes the upper limit. The publication interval "
        f'occupies slot 12 for navigation only.</p><div class="jump">{jump} </div>'
        + "".join(f'<section id="phase{p.stem}">{fill(p.read_text(encoding="utf-8"), values).strip()}</section>'
                  for p in phases)
    )
    cats = list(dict.fromkeys(r[0] for r in rows))
    counts = Counter(r[0] for r in rows)
    options = "".join(f'<option value="{esc(c)}">{esc(c)} ({counts[c]})</option>' for c in cats)
    nav = "".join(f'<a href="{href}">{label}</a>' for href, label in NAV)
    data = json.dumps(rows, ensure_ascii=False).replace("</", "<\\/")
    return (
        '<!doctype html><html lang="en"><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        f"<title>{TITLE} through Phase {values['last_phase']}</title><style>{style}</style>"
        f'<body id="top"><nav>{nav}</nav><main>' + "\n".join(sections) + chron + "</main>"
        '<aside id="index"><h2>Evidence index</h2><p>Search in the selected collection. Expand an entry for its '
        "source text. Registry formulas retain their original Markdown and TeX notation. Follow the source link "
        "for the formatted record. Commit paths use first-parent differences. Records are regenerated from the "
        f"registries at snapshot <code>{sha[:8]}</code>.</p>"
        f'<select aria-label="Collection" id="category">{options}</select> '
        '<input id="query" type="search" placeholder="ID, phrase or hash" aria-label="Search">'
        '<p id="count"></p><div id="hits"></div><button id="more">Show more</button></aside>'
        f"<script>const rows={data};{SCRIPT}</script></body></html>\n"
    )


def missing_commits() -> list[str]:
    """Commits reachable from HEAD that have no row, ignoring commits that only touch review/."""
    reviewed = {c["Commit"] for c in read_commits()}
    paths = commit_paths()
    return [s for s in git("rev-list", "HEAD").split()
            if s not in reviewed and not all(p.startswith("review/") for p in paths.get(s, []) or ["x"])]


def print_pdf(html_path: Path, pdf_path: Path, sha: str) -> None:
    candidates = ["chrome", "google-chrome", "chromium", "msedge",
                  r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                  r"C:\Program Files\Google\Chrome\Application\chrome.exe"]
    exe = next((c for c in candidates if shutil.which(c) or Path(c).exists()), None)
    if not exe:
        sys.exit("no Chrome or Edge found for --pdf")
    # Keep offline HTML navigation. Chromium would resolve these same links to
    # file: annotations in the PDF, exposing a local path to other readers.
    def public_link(match):
        relative = match[1]
        target = (HERE / relative.split("#", 1)[0]).resolve()
        if not target.is_relative_to(HERE) or not target.is_file():
            raise ValueError(f"Invalid review link: {relative}")
        return f'href="{REPO_URL}/blob/{sha}/review/{relative}"'

    source = html_path.read_text(encoding="utf-8")
    printable = re.sub(r'href="(?!https?://|#)([^"]+)"', public_link, source)
    with tempfile.TemporaryDirectory() as directory:
        page = Path(directory) / "review.html"
        target = page.with_suffix(".pdf")
        page.write_text(printable, encoding="utf-8")
        subprocess.run([exe, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                        f"--print-to-pdf={target}", page.as_uri()], check=True)
        data = target.read_bytes()
        if not data.startswith(b"%PDF-") or b"file:" in data.lower():
            raise ValueError("Invalid PDF or local link in printed review")
        pdf_path.write_bytes(data)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--snapshot", help="commit to pin evidence links to (default: the last reviewed commit in commits.tsv)")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--pdf", action="store_true")
    args = ap.parse_args()
    sha = args.snapshot or read_commits()[-1]["Commit"]
    missing = missing_commits()
    out = HERE / "Review.html"
    page = build(sha)
    if args.check:
        problems = []
        if missing:
            problems.append(f"{len(missing)} commits reachable from HEAD are not in commits.tsv, e.g. {missing[:3]}")
        if not out.exists() or out.read_text(encoding="utf-8") != page:
            problems.append("review/Review.html is stale; run python3 review/build.py")
        if problems:
            sys.exit("\n".join(problems))
        print("review is current")
        return
    if missing:
        print(f"warning: {len(missing)} commits not yet reviewed in commits.tsv", file=sys.stderr)
    out.write_text(page, encoding="utf-8", newline="\n")
    print(f"wrote {out.relative_to(ROOT)} ({len(page):,} bytes)")
    if args.pdf:
        print_pdf(out, HERE / "Review.pdf", sha)
        print("wrote review/Review.pdf")


if __name__ == "__main__":
    main()
