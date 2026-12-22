"""Acceptance checks for the built research site.

    python3 scripts/site_acceptance.py SITE_DIR [--ref REVISION]

Run after ``site.py build``; the Pages workflow runs it on every build. Each check reads the generated HTML, not
the generator, so it fails on what a reader would see:

coverage   every benchmark constant, arithmetic family, subject group, registry result and Lean module has a page,
           every cited proof note has a card, and every barrier has an anchor on the atlas index and an entry on
           its category page;
reach      every page is reachable from the home page by following links, every result page lies within three
           links of it and every constant page within two;
constants  on each constant's page every per-radix record names its base and links the registry results it cites,
           with their proof cards and Lean declarations, so a reader reaches the strongest result, a readable
           proof and the formal endpoint in two links from home; a record citing no registry result is outside
           work and names its source;
tex        no page shows TeX source (backslash commands, $…$ or \\(…\\)) outside code, pre and MathML;
weight     no HTML page is larger than WEIGHT_LIMIT;
sources    every link into this repository at a revision names a file or directory that exists at that revision,
           and every proof card links its note;
counts     the counts and dates the home, About and Start pages state equal the registry, the declaration
           manifest, the roster, the phase list and the benchmark date, and the generated page families have one
           page per record.
"""

from __future__ import annotations

import argparse
import collections
import html
import pathlib
import posixpath
import re
import subprocess
import sys
import tomllib
from urllib.parse import unquote, urlsplit

from catalogue_math import tex_source, visible_text
import portal
import site_catalogue as cat
import site_families
import site_reader

WEIGHT_LIMIT = 512 * 1024
RESULT_DEPTH = 3
CONSTANT_DEPTH = 2
REPO_LINK = re.compile(r"https://github\.com/eldernos/MathematicsResearch/(?:blob|tree)/([^/\"#?]+)/([^\"#?]+)")
HREF = re.compile(r'<a\b[^>]*?\bhref="([^"]+)"')
IDS = re.compile(r'\sid="([^"]+)"')


def load_pages(out: pathlib.Path) -> dict:
    return {p.relative_to(out).as_posix(): p.read_text(encoding="utf-8") for p in sorted(out.rglob("*.html"))}


def internal_links(out, rel, text, pages):
    """The site pages a page links to, as site-relative paths."""
    base = (out / rel).parent
    for url in HREF.findall(text):
        url = html.unescape(url)
        if re.match(r"^[a-z]+:", url) or url.startswith(("#", "//")):
            continue
        target = (base / unquote(urlsplit(url).path)).resolve()
        if target.is_dir():
            target = target / "index.html"
        try:
            key = target.relative_to(out.resolve()).as_posix()
        except ValueError:
            continue
        if key in pages:
            yield key


def depths(out, pages) -> dict:
    graph = {rel: set(internal_links(out, rel, text, pages)) for rel, text in pages.items()}
    seen = {"index.html": 0}
    queue = collections.deque(["index.html"])
    while queue:
        page = queue.popleft()
        for nxt in graph[page]:
            if nxt not in seen:
                seen[nxt] = seen[page] + 1
                queue.append(nxt)
    return seen


# ---------------------------------------------------------------------------

def check_coverage(pages, results) -> list:
    problems = []
    constants, families = portal.load_benchmarks()
    expected = [site_families.bc_path(c["id"]) for c in constants["constant"]]
    expected += [site_families.bf_path(f["id"]) for f in families["family"]]
    expected += [f"groups/{g['key']}/index.html" for g in portal.load_groups()]
    expected += [f"results/{r['id'].lower()}/index.html" for r in results]
    _, entries = portal.load_manifest()
    expected += sorted({cat.module_path(e["module"]) for e in entries})
    expected += sorted({cat.proof_card_path(p.partition("#")[0]) for r in results for p in r.get("proof", [])} - {None})
    problems += [f"no page {rel}" for rel in expected if rel not in pages]
    _, barriers = site_families.load_barriers()
    index_ids = set(IDS.findall(pages.get("barriers/index.html", "")))
    for b in barriers:
        anchor = b["id"].lower()
        if anchor not in index_ids:
            problems.append(f"barrier {b['id']} has no anchor on barriers/index.html")
        page_, _, frag = site_families.barrier_path(b["id"]).partition("#")
        if frag not in set(IDS.findall(pages.get(page_, ""))):
            problems.append(f"barrier {b['id']} has no entry on {page_}")
    return problems


def check_reach(depth, pages) -> list:
    problems = [f"{rel} is not reachable from the home page" for rel in pages
                if rel not in depth and rel != "404.html"]
    for rel, d in depth.items():
        if rel.startswith("results/") and rel.count("/") == 2 and d > RESULT_DEPTH:
            problems.append(f"{rel} is {d} links from home (limit {RESULT_DEPTH})")
        if rel.startswith("constants/bc-") and d > CONSTANT_DEPTH:
            problems.append(f"{rel} is {d} links from home (limit {CONSTANT_DEPTH})")
    return problems


def check_constants(out, pages, results) -> list:
    problems = []
    by_id = {r["id"]: r for r in results}
    modules = {e["name"]: e["module"] for e in portal.load_manifest()[1]}
    constants, _ = portal.load_benchmarks()
    for c in constants["constant"]:
        rel = site_families.bc_path(c["id"])
        text = pages.get(rel)
        if text is None:
            continue  # reported by the coverage check
        links = set(internal_links(out, rel, text, pages))
        hrefs = set(html.unescape(h) for h in HREF.findall(text))
        shown = visible_text(text)
        for record in c.get("radix_results", []):
            if not isinstance(record, dict):
                continue
            label = f"{c['id']} {record.get('radix')} {record.get('property')}"
            if str(record.get("radix", "")) not in shown:
                problems.append(f"{label}: the base is not shown on {rel}")
            cited = [m[0] for m in portal.ID_RE.finditer(record.get("source", "")) if m[0] in by_id]
            if not cited:
                if record.get("evidence") != "external" or not record.get("source", "").strip():
                    problems.append(f"{label}: cites no registry result and names no outside source")
                continue
            for rid in cited:
                r = by_id[rid]
                if f"results/{rid.lower()}/index.html" not in links:
                    problems.append(f"{label}: {rel} does not link {rid}")
                cards = [cat.proof_card_path(p.partition("#")[0]) for p in r.get("proof", [])]
                cards = [x for x in cards if x]
                if cards and not any(card in links for card in cards):
                    problems.append(f"{label}: {rel} does not link a proof card of {rid}")
                lean = [n for n in r.get("lean", []) if n in modules]
                if lean and not any(h.endswith(f"{cat.module_path(modules[n])}#{cat.declaration_anchor(n)}")
                                    for n in lean for h in hrefs):
                    problems.append(f"{label}: {rel} does not link a Lean declaration of {rid}")
    return problems


def check_tex(pages) -> list:
    problems = []
    for rel, text in pages.items():
        found = tex_source(text)
        if found:
            problems.append(f"{rel}: TeX source shown ({len(found)}×, first {found[0][:60]!r})")
    return problems


def check_weight(out, pages) -> list:
    return [f"{rel} is {size // 1024} KiB (limit {WEIGHT_LIMIT // 1024} KiB)"
            for rel in pages for size in [(out / rel).stat().st_size] if size > WEIGHT_LIMIT]


def check_sources(pages, ref, results) -> list:
    """Every repository link at a revision names an object that exists there. ``main`` is read as the built
    revision, which is what the deployed site describes."""
    wanted = collections.defaultdict(set)
    for rel, text in pages.items():
        for rev, path in REPO_LINK.findall(text):
            wanted[(rev, unquote(html.unescape(path)).rstrip("/"))].add(rel)
    keys = sorted(wanted)
    query = "".join(f"{ref if rev == 'main' else rev}:{path}\n" for rev, path in keys)
    proc = subprocess.run(["git", "cat-file", "--batch-check"], input=query, capture_output=True, text=True,
                          cwd=portal.ROOT, encoding="utf-8")
    if proc.returncode:
        return [f"git cat-file failed: {proc.stderr.strip()}"]
    problems = []
    for (rev, path), line in zip(keys, proc.stdout.splitlines()):
        if line.endswith(" missing") or "ambiguous" in line:
            where = sorted(wanted[(rev, path)])
            problems.append(f"{rev}:{path} does not exist (linked from {where[0]}"
                            + (f" and {len(where) - 1} more" if len(where) > 1 else "") + ")")
    for local in sorted({p.partition("#")[0] for r in results for p in r.get("proof", [])}):
        card = cat.proof_card_path(local)
        if card and card in pages and not re.search(rf'/blob/[^/"]+/{re.escape(local)}"', pages[card]):
            problems.append(f"{card} does not link its note {local}")
    return problems


def check_counts(pages, results) -> list:
    problems = []
    manifest, _ = portal.load_manifest()
    constants, families = portal.load_benchmarks()
    phases = portal.load_phases()
    numbers = [int(m[1]) for p in phases if p.get("kind") == "phase" for m in [re.search(r"(\d+)", p["key"])] if m]
    latest = f"Phase {max(numbers)}" if numbers else ""
    posted = tomllib.loads((portal.ROOT / "papers/alphaxiv-records.toml").read_text(encoding="utf-8")).get("record", [])
    facts = {"registered results": len(results), "Lean theorems and lemmas": len(manifest),
             "benchmark constants": len(constants["constant"]), "public preprints": len(posted)}
    for rel in ("index.html", "about/index.html", "start/index.html"):
        shown = " ".join(visible_text(pages.get(rel, "")).split())
        for label, value in facts.items():
            for m in re.finditer(rf"(\d[\d,]*) {label}", shown):
                if int(m[1].replace(",", "")) != value:
                    problems.append(f"{rel} states {m[1]} {label}; the data has {value:,}")
        if rel == "index.html":
            if latest and not re.search(rf"Research through {latest}\b", shown):
                problems.append(f"index.html does not state the latest phase ({latest})")
            as_of = constants.get("meta", {}).get("status_as_of", "")
            if as_of and f"as of {as_of}" not in shown:
                problems.append(f"index.html does not state the benchmark date ({as_of})")
    families_ = {"results/": len(results), "constants/bc-": len(constants["constant"]),
                 "families/bf-": len(families["family"]), "groups/": len(portal.load_groups())}
    for prefix, value in families_.items():
        n = sum(1 for rel in pages if rel.startswith(prefix) and rel.count("/") == prefix.count("/") + 1
                and rel != f"{prefix}index.html")
        if prefix in ("constants/bc-", "families/bf-"):
            n = sum(1 for rel in pages if rel.startswith(prefix) and rel.count("/") == 2)
        if n != value:
            problems.append(f"{n} pages under {prefix}; the data has {value}")
    _, barriers = site_families.load_barriers()
    entries = sum(len(re.findall(r'<section class="barrier" id="ba-', t)) for rel, t in pages.items()
                  if rel.startswith("barriers/") and rel != "barriers/index.html")
    if entries != len(barriers):
        problems.append(f"{entries} barrier entries on the category pages; the atlas has {len(barriers)}")
    return problems


def check_reader(out, pages, results):
    """Compare the actual export with the registry and resolve relative reader links."""
    problems = []
    for rel, content in site_reader.reader_pages(results, "").items():
        if rel.startswith("assets/"):
            if not (out / rel).is_file() or (out / rel).read_text(encoding="utf-8") != content:
                problems.append(f"missing or stale {rel}")
        elif rel not in pages or content.partition("<h1>")[2].partition("</main>")[0] not in pages[rel]:
            problems.append(f"missing or stale {rel}")
    expected = {r["id"] for r in results}
    for prefix in ("groups/", "results/"):
        seen = collections.Counter(rid for path, text in pages.items() if path.startswith(prefix)
                                   for rid in re.findall(r'data-result="([^"]+)"', text))
        if seen != collections.Counter(expected):
            problems.append(f"missing, extra or duplicate summaries in {prefix}")
    catalogue = pages.get("catalogue/index.html", "")
    listed = re.findall(r'href="\.\./results/([a-z]+-\d+)/index.html"', catalogue)
    if {rid.upper() for rid in listed} != expected:
        problems.append("catalogue result IDs differ from the registry")
    if {path for path in pages if re.fullmatch(r"results/[^/]+/index.html", path)} != {
            cat.result_path(rid) for rid in expected}:
        problems.append("detail page IDs differ from the registry")
    for r in results:
        path = cat.result_path(r["id"])
        detail = pages.get(path, "")
        group = pages.get(f'groups/{r["group"]}/index.html', "")
        summary = site_reader.summary(r)
        if (summary not in detail or summary not in group or cat.ev(r["status"]) not in detail
                or f'href="../{path}"' not in catalogue or f'href="../../{path}"' not in group):
            problems.append(f'{r["id"]}: missing or stale entry')
    anchors = {rel: set(IDS.findall(text)) for rel, text in pages.items()}
    for rel, text in pages.items():
        if not rel.startswith(("reader/", "groups/", "catalogue/", "results/")):
            continue
        for url in re.findall(r"""(?:href|src)=["']([^"']+)["']""", text):
            parsed = urlsplit(html.unescape(url))
            if parsed.scheme or parsed.netloc:
                continue
            path = posixpath.normpath(posixpath.join(posixpath.dirname(rel), unquote(parsed.path))) if parsed.path else rel
            if (path.startswith(("/", "../")) or (path not in pages and not (out / path).is_file())
                    or (parsed.fragment and unquote(parsed.fragment) not in anchors.get(path, set()))):
                problems.append(f"{rel}: broken link {url}")
    return problems


CHECKS = ("coverage", "reach", "constants", "tex", "weight", "sources", "counts", "reader")


def check(out: pathlib.Path, ref: str = "HEAD", only=CHECKS) -> dict:
    """Problems found by each check, keyed by check name."""
    out = pathlib.Path(out)
    pages = load_pages(out)
    results, _ = portal.load_registry()
    found = {}
    if "reader" in only:
        found["reader"] = check_reader(out, pages, results)
    if "coverage" in only:
        found["coverage"] = check_coverage(pages, results)
    if "reach" in only:
        found["reach"] = check_reach(depths(out, pages), pages)
    if "constants" in only:
        found["constants"] = check_constants(out, pages, results)
    if "tex" in only:
        found["tex"] = check_tex(pages)
    if "weight" in only:
        found["weight"] = check_weight(out, pages)
    if "sources" in only:
        found["sources"] = check_sources(pages, ref, results)
    if "counts" in only:
        found["counts"] = check_counts(pages, results)
    return found


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("site", help="the built site directory")
    parser.add_argument("--ref", default="HEAD", help="the revision the site was built from (default HEAD)")
    parser.add_argument("--only", choices=CHECKS, action="append", help="run only this check (repeatable)")
    args = parser.parse_args(argv)
    found = check(pathlib.Path(args.site), args.ref, tuple(args.only or CHECKS))
    failed = 0
    for name, problems in found.items():
        print(f"{name}: {'ok' if not problems else f'{len(problems)} problem(s)'}")
        for p in problems[:40]:
            print(f"  {p}")
        if len(problems) > 40:
            print(f"  … and {len(problems) - 40} more")
        failed += bool(problems)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
