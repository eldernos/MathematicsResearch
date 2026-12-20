"""Checks that keep hand-written pages, benchmark lists and paper records from drifting behind the data.

Run by ``portal.py check``. Each check returns a list of error messages.

stale_counts        a hand-written page states a project total (registered results, Lean declarations, library
                    modules, barriers, posted preprints, benchmark constants or families) that differs from the
                    data, in a sentence that carries no time label. A sentence is labelled when it names a phase
                    or a date or says "as of", "at the time" and the like; a section is labelled by a heading that
                    names a phase or a date; a page is labelled by a banner near its top ("Snapshot at Phase 46",
                    "Written at Phase 77", "preserves verbatim"). Generated pages, generated blocks and the
                    archive are skipped: the build keeps them current or they are records.
benchmark_mentions  a registry result names a benchmark constant or family in its title or statement, other than
                    as the end of a range such as BC-01–BC-50, and is missing from that benchmark's
                    ``registry_ids``. Withdrawn results and finite computations are exempt: the benchmark schema
                    does not allow them in ``registry_ids``, because they never establish a benchmark status.
posted_preprints    a version recorded in papers/alphaxiv-records.toml has no entry with the same id, version
                    and directory in papers/manifest.toml, or the directory does not exist.
"""

from __future__ import annotations

import re
import tomllib
from pathlib import Path

N = r"(\d[\d,]*)"
TOTALS = (
    ("registered results", rf"{N}\s+(?:registered\s+results|results\s+in\s+the\s+registry)\b"),
    ("Lean declarations", rf"{N}\s+(?:named\s+)?(?:public\s+)?(?:Lean\s+)?(?:theorems\s+and\s+lemmas|declarations\s+in\s+the\s+manifest)\b"
                          rf"|{N}\s+Lean\s+declarations\b"),
    ("library modules", rf"{N}\s+(?:library\s+modules|modules\s+under\s+NormalityChecker)\b|library\s+(?:has|of)\s+{N}\s+modules\b"),
    ("barriers", rf"{N}\s+(?:rigorous\s+)?barriers\s+(?:in|of)\s+the\s+(?:barrier\s+)?atlas\b|atlas\s+of\s+{N}\s+barriers\b"
                 rf"|{N}-entry\s+(?:barrier\s+)?atlas\b"),
    ("posted preprints", rf"{N}\s+(?:public|posted)\s+preprints\b|{N}\s+preprints\s+posted\b"),
    ("benchmark constants", rf"{N}\s+benchmark\s+constants\b"),
    ("arithmetic families", rf"{N}\s+(?:benchmark\s+)?arithmetic\s+families\b"),
)
LABEL = re.compile(r"\bPhases?\s+\d+|\bas\s+of\b|\bat\s+the\s+time\b|\bat\s+(?:that|this)\s+(?:point|checkpoint|snapshot)\b"
                   r"|\bsnapshot\b|\bhistorical\b|\bthen\b|\bfirst\s+edition\b|\b\d{1,2}\s+(?:January|February|March|April"
                   r"|May|June|July|August|September|October|November|December)\s+20\d\d\b|\b20\d\d-\d\d-\d\d\b"
                   r"|\b(?:was|were|had)\b", re.I)
BANNER = re.compile(r"Snapshot at Phase|Written at Phase|preserves verbatim|As of Phase \d+", re.I)
GENERATED_BLOCK = re.compile(r"<!-- BEGIN ([A-Z_]+) -->.*?<!-- END \1 -->", re.S)
HEADING = re.compile(r"^#{1,6}\s+(.*)$", re.M)
NOT_LISTED = ("withdrawn", "computation")  # statuses the benchmark schema keeps out of registry_ids
RANGE = re.compile(r"\b(B[CF])-\d+\s*(?:–|—|-|…|\.\.\.|to)\s*\1-\d+\b")


def hand_written_pages(root: Path) -> list[Path]:
    pages = [root / "README.md", root / "CONTRIBUTING.md", root / "AGENTS.md", *sorted((root / "docs").rglob("*.md"))]
    out = []
    for p in pages:
        rel = p.relative_to(root).as_posix()
        if not p.is_file() or rel.startswith("docs/archive/"):
            continue
        if p.read_text(encoding="utf-8").startswith("<!-- Generated"):
            continue
        out.append(p)
    return out


def stale_counts(root: Path, facts: dict, pages=None) -> list[str]:
    """``facts`` maps each label of TOTALS to its current value."""
    errors = []
    for p in hand_written_pages(root) if pages is None else pages:
        text = p.read_text(encoding="utf-8").replace("\r\n", "\n")
        rel = p.relative_to(root).as_posix() if p.is_absolute() else str(p)
        if BANNER.search("\n".join(text.splitlines()[:8])):
            continue
        text = GENERATED_BLOCK.sub("", text)
        text = re.sub(r"(?ms)^```.*?^```", "", text)
        # Split into sections so that a dated or phase heading labels its section.
        cuts = [0] + [m.start() for m in HEADING.finditer(text)] + [len(text)]
        for start, end in zip(cuts, cuts[1:]):
            section = text[start:end]
            heading = HEADING.match(section)
            if heading and LABEL.search(heading[1]):
                continue
            for sentence in re.split(r"(?<=[.!?])\s+|\n\s*\n", section):
                if LABEL.search(sentence):
                    continue
                for label, pattern in TOTALS:
                    if label not in facts:
                        continue
                    for m in re.finditer(pattern, sentence, re.I):
                        stated = int(next(g for g in m.groups() if g).replace(",", ""))
                        if stated != facts[label]:
                            errors.append(f"{rel}: states {stated:,} {label}; the data has {facts[label]:,}. Update "
                                          "the count or label it with the phase or date it describes")
    return errors


def benchmark_mentions(results, c_data, f_data) -> list[str]:
    errors = []
    for bench in list(c_data.get("constant", [])) + list(f_data.get("family", [])):
        listed = set(bench.get("registry_ids", []))
        word = re.compile(rf"\b{re.escape(bench['id'])}\b")
        for r in results:
            if r.get("status") in NOT_LISTED:
                continue
            text = RANGE.sub(" ", f"{r.get('title', '')} {r.get('statement', '')}")
            if word.search(text) and r["id"] not in listed:
                errors.append(f"{r['id']} names {bench['id']} in its title or statement but is not in "
                              f"{bench['id']}'s registry_ids")
    return errors


def posted_preprints(root: Path) -> list[str]:
    records = tomllib.loads((root / "papers/alphaxiv-records.toml").read_text(encoding="utf-8")).get("record", [])
    papers = tomllib.loads((root / "papers/manifest.toml").read_text(encoding="utf-8")).get("paper", [])
    # A posted copy can differ from its internal draft (a byline, say): the record then names the draft as `dir`
    # and the copy as `posted_copy`, and the manifest names the copy as `dir` and the draft as `source`.
    known = {(p.get("id"), str(p.get("version")), d) for p in papers for d in (p.get("dir"), p.get("source")) if d}
    ids = {p.get("id") for p in papers}
    errors = []
    for rec in records:
        if rec.get("id") not in ids:
            errors.append(f"papers/alphaxiv-records.toml: posted manuscript {rec.get('id')} is not in papers/manifest.toml")
            continue
        for v in rec.get("versions", []):
            keys = {(rec["id"], str(v.get("version")), d) for d in (v.get("dir"), v.get("posted_copy")) if d}
            if not keys & known:
                errors.append(f"papers/alphaxiv-records.toml: {rec['id']} version {v.get('version')} in {v.get('dir')} "
                              "has no matching entry in papers/manifest.toml")
            if v.get("dir") and not (root / "papers" / v["dir"]).is_dir():
                errors.append(f"papers/alphaxiv-records.toml: {rec['id']} version {v.get('version')}: no directory "
                              f"papers/{v['dir']}")
    return errors
