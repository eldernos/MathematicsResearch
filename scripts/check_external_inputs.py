#!/usr/bin/env python3
"""Report on the external preprint sources that registered results rely on.

    python3 scripts/check_external_inputs.py            # offline summary of the register
    python3 scripts/check_external_inputs.py --online   # also ask arXiv about unpublished arXiv sources
    python3 scripts/check_external_inputs.py --online --json report.json

The register is docs/data/external-inputs.toml. A source whose review_status is not "published" makes
every result that lists it in `input_sources` provisional (see docs/registry/SCHEMA.md). This script never
edits the register. With --online it sends only public arXiv identifiers to the arXiv API and reports
new versions, journal references, DOIs and withdrawals. When a refereed publication is identified, update
`review_status`, `published_ref` or `doi`, `checked` and, if the published numbering has not been compared
with the cited version, `notes`. The next `portal.py build` removes the provisional marks.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
import tomllib
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTER = ROOT / "docs" / "data" / "external-inputs.toml"
KINDS = ("arxiv", "hexagon", "alphaxiv", "repository", "institutional", "journal")
STATUSES = ("preprint", "published", "withdrawn", "unrefereed-claim")
UNSETTLED = ("preprint", "unrefereed-claim", "withdrawn")
API = "https://export.arxiv.org/api/query?max_results=100&id_list="
NS = {"a": "http://www.w3.org/2005/Atom", "x": "http://arxiv.org/schemas/atom"}


def load_register(path: Path = REGISTER) -> list[dict]:
    if not path.exists():
        return []
    return tomllib.loads(path.read_text(encoding="utf-8")).get("source", [])


def validate(sources: list[dict]) -> list[str]:
    errors, seen = [], set()
    for s in sources:
        key = s.get("key", "")
        where = f"external-inputs.toml: {key or '(no key)'}"
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", key):
            errors.append(f"{where}: key must be lowercase letters, digits and hyphens")
        if key in seen:
            errors.append(f"{where}: duplicate key")
        seen.add(key)
        for field in ("authors", "title", "identifier", "kind", "review_status", "checked"):
            if not s.get(field):
                errors.append(f"{where}: missing {field}")
        if s.get("kind") not in KINDS:
            errors.append(f"{where}: kind must be one of {KINDS}")
        if s.get("review_status") not in STATUSES:
            errors.append(f"{where}: review_status must be one of {STATUSES}")
        if s.get("review_status") == "published" and not (s.get("published_ref") or s.get("doi")):
            errors.append(f"{where}: a published source needs published_ref or doi")
    return errors


def provisional_keys(sources: list[dict]) -> set[str]:
    """Keys of sources that have not been published after refereeing."""
    return {s["key"] for s in sources if s.get("review_status") in UNSETTLED}


def citing_results() -> dict[str, list[str]]:
    users = defaultdict(list)
    for path in sorted((ROOT / "docs" / "registry").glob("*.toml")):
        for r in tomllib.loads(path.read_text(encoding="utf-8")).get("result", []):
            for key in r.get("input_sources", []):
                users[key].append(r["id"])
    return users


def query_arxiv(ids: list[str]) -> dict[str, dict]:
    if not ids:
        return {}
    request = urllib.request.Request(API + ",".join(ids), headers={"User-Agent": "registry-source-check/1.0"})
    for attempt in range(4):  # arXiv asks clients to wait between requests and answers 429 when busy
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                feed = ET.fromstring(response.read())
            break
        except urllib.error.HTTPError as error:
            if error.code not in (429, 503) or attempt == 3:
                raise
            time.sleep(min(int(error.headers.get("Retry-After") or 0) or 10 * 2 ** attempt, 120))
    found = {}
    for entry in feed.findall("a:entry", NS):
        ident = (entry.findtext("a:id", "", NS) or "").rsplit("/abs/", 1)[-1]
        bare, _, version = ident.rpartition("v")
        found[bare] = {
            "latest_version": "v" + version if version.isdigit() else ident,
            "title": " ".join((entry.findtext("a:title", "", NS) or "").split()),
            "journal_ref": " ".join((entry.findtext("x:journal_ref", "", NS) or "").split()),
            "doi": (entry.findtext("x:doi", "", NS) or "").strip(),
            "withdrawn": "withdrawn" in (entry.findtext("a:summary", "", NS) or "").lower()[:200],
        }
    return found


def report(sources: list[dict], online: bool) -> dict:
    users = citing_results()
    pending = [s for s in sources if s["review_status"] in UNSETTLED]
    arxiv = query_arxiv(sorted({s["arxiv"] for s in pending if s.get("arxiv")})) if online else {}
    rows = []
    for s in pending:
        row = {"key": s["key"], "identifier": s["identifier"], "status": s["review_status"],
               "results": users.get(s["key"], []), "action": ""}
        info = arxiv.get(s.get("arxiv", ""))
        if info:
            cited = re.search(r"v(\d+)$", s["identifier"])
            row.update(info)
            if info["journal_ref"] or info["doi"]:
                row["action"] = ("arXiv records a publication: record it, set review_status = \"published\" "
                                 "and note whether the numbering was compared")
            elif info["withdrawn"]:
                row["action"] = "arXiv entry may be withdrawn: check, and review every citing result"
            elif cited and info["latest_version"] != f"v{cited.group(1)}":
                row["action"] = f"new version {info['latest_version']}: check whether the cited theorems changed"
        elif online and s.get("kind") != "arxiv":
            row["action"] = "not on arXiv: check the source by hand"
        rows.append(row)
    unused = sorted(s["key"] for s in sources if s["key"] not in users)
    return {"sources": len(sources), "unsettled": len(pending), "rows": rows, "unused": unused}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--online", action="store_true", help="query the arXiv API for unpublished arXiv sources")
    parser.add_argument("--json", type=Path, help="write the report as JSON")
    args = parser.parse_args(argv)
    sources = load_register()
    errors = validate(sources)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    try:
        data = report(sources, args.online)
    except (urllib.error.URLError, TimeoutError, ET.ParseError) as error:
        print(f"arXiv query failed ({error}); try again later or run without --online.", file=sys.stderr)
        return 2
    if args.json:
        args.json.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{data['sources']} registered sources; {data['unsettled']} not yet published after refereeing.")
    for row in data["rows"]:
        line = f"- {row['key']} ({row['identifier']}, {row['status']}): {len(row['results'])} result{'' if len(row['results']) == 1 else 's'}"
        if row["action"]:
            line += f" -- ACTION: {row['action']}"
        print(line)
    if data["unused"]:
        print("Registered but cited by no result: " + ", ".join(data["unused"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
