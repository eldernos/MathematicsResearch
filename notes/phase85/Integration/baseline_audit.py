#!/usr/bin/env python3
"""Machine-checked Phase 85 dispatch inventory (Package H, Wave 1).

Reads Git objects only (never the working tree), so the output is identical
before and after this package is committed.  It recomputes the figures that
`notes/phase85/Results.md` and `docs/phase85-dispatch.md` quote, and compares
them with those quotations instead of copying them.  Standard library only;
no network, floating point, third-party package or `assert`.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
import posixpath
import re
import subprocess
import sys
import tomllib

BASE = "dcde1c9b03b48c7392775475128fd01a527c7ad1"
DISPATCH = "3d467564d4fb0f0c97474da0f6aac20b8861fbaa"
DISPATCH_TREE = "9bc3fb37f42dc7d8dd09a9cdca339ccb58b43a5f"
RECEIPT84 = "3bec1c922f526f21020ea46b145328014f00f31d"
SNAPSHOT_S = "e9b3fd23fda810330dd07282118c4b751794adde"
LOCK_C = "9465e689ce3ba629991562862eeb2da7a86baa45"
MAIN = "origin/main"
MAIN_SHA = "7823139193cb44a1836ba78dd343b43c3e3334b5"
FAMILIES = ("AC", "CC", "CR", "DS", "GF", "LS", "MW", "OP", "ST", "SY")
PHASES = tuple(range(78, 85))
BRIEFS = (
    "docs/phase85-dispatch.md",
    "docs/phase85-potentials.md",
    "docs/phase85-common-series.md",
    "docs/phase85-release.md",
    "notes/phase85/Results.md",
)
BENCHMARKS = (
    ("docs/benchmarks/classical-constants.toml", "constant", "BC", 50,
     ("cohort", "full_normality", "simple_normality", "disjunctivity",
      "discrepancy_status", "digit_frequency_status", "barrier_status", "evidence")),
    ("docs/benchmarks/arithmetic-families.toml", "family", "BF", 27,
     ("full_normality", "simple_normality", "disjunctivity",
      "discrepancy_status", "digit_frequency_status", "barrier_status", "evidence")),
    ("docs/benchmarks/open-problems.toml", "problem", "EOP", 15,
     ("project_status", "internal_evidence")),
    ("docs/benchmarks/occurrence-benchmarks.toml", "occurrence", "OB", 28,
     ("known_infinite_occurrence", "positive_lower_frequency",
      "exact_limiting_frequency", "strength_class", "evidence")),
)


class Git:
    def __init__(self, repo: Path):
        self.repo = repo

    def run(self, *args: str, check: bool = True) -> subprocess.CompletedProcess:
        result = subprocess.run(
            ["git", "--no-pager", *args], cwd=self.repo,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
        )
        if check and result.returncode:
            raise RuntimeError(
                f"git {' '.join(args)} failed ({result.returncode}): "
                + result.stderr.decode("utf-8", "replace").strip()
            )
        return result

    def text(self, *args: str) -> str:
        return self.run(*args).stdout.decode("utf-8").rstrip("\r\n")

    def raw(self, ref: str, path: str) -> bytes:
        return self.run("show", f"{ref}:{path}").stdout

    def maybe(self, ref: str, path: str):
        r = self.run("show", f"{ref}:{path}", check=False)
        return r.stdout if r.returncode == 0 else None

    def toml(self, ref: str, path: str) -> dict:
        return tomllib.loads(self.raw(ref, path).decode("utf-8-sig"))

    def has(self, ref: str, path: str) -> bool:
        return self.run("cat-file", "-e", f"{ref}:{path}", check=False).returncode == 0

    def is_ancestor(self, a: str, b: str) -> bool:
        return self.run("merge-base", "--is-ancestor", a, b, check=False).returncode == 0


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def comma(items) -> str:
    items = list(items)
    return ",".join(str(x) for x in items) if items else "none"


def registry(git: Git, ref: str):
    by_family = {f: git.toml(ref, f"docs/registry/{f}.toml")["result"] for f in FAMILIES}
    flat = [r for f in FAMILIES for r in by_family[f]]
    ids = [r["id"] for r in flat]
    require(len(ids) == len(set(ids)), f"duplicated registry IDs at {ref}")
    return by_family, {r["id"]: r for r in flat}


def slug(heading: str) -> str:
    h = heading.replace("`", "").strip().lower()
    h = re.sub(r"[^\w\- ]", "", h, flags=re.UNICODE)
    return h.replace(" ", "-")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path)
    args = parser.parse_args()
    repo = args.repo if args.repo is not None else Path(__file__).resolve().parents[3]
    git = Git(repo.resolve())
    out: list[str] = []
    emit = out.append
    problems: list[str] = []

    def note(flag: str) -> None:
        problems.append(flag)

    # ---- identity -----------------------------------------------------
    base = git.text("rev-parse", BASE + "^{commit}")
    tree = git.text("rev-parse", BASE + "^{tree}")
    main_sha = git.text("rev-parse", MAIN + "^{commit}")
    disp_tree = git.text("rev-parse", DISPATCH + "^{tree}")
    require(base == BASE, "base commit unavailable or changed")
    require(main_sha == MAIN_SHA, "origin/main is not the comparison point")
    require(disp_tree == DISPATCH_TREE, "dispatch tree differs from Results.md")
    parent = git.text("rev-parse", BASE + "^")
    require(parent == DISPATCH, "base is not the child of the dispatch commit")
    emit("Phase 85 Package H baseline audit (Wave 1)")
    emit("schema=1")
    emit(f"audit_commit={base}")
    emit(f"audit_tree={tree}")
    emit(f"audit_parent={parent}")
    emit(f"dispatch_commit={DISPATCH}")
    emit(f"dispatch_tree={disp_tree}")
    emit(f"main_commit={main_sha}")
    emit("base_identity=PASS")
    emit("\n[ancestry]")
    chain = (("phase84_receipt", RECEIPT84), ("phase84_lock_C", LOCK_C),
             ("phase84_snapshot_S", SNAPSHOT_S), ("dispatch", DISPATCH))
    for name, sha in chain:
        ok = git.is_ancestor(sha, base)
        require(ok, f"{name} is not an ancestor of the base")
        emit(f"{name}={sha} ancestor_of_base=True")
    emit(f"snapshot_S_ancestor_of_lock_C={git.is_ancestor(SNAPSHOT_S, LOCK_C)}")
    emit(f"lock_C_ancestor_of_receipt={git.is_ancestor(LOCK_C, RECEIPT84)}")
    chain_list = git.text("rev-list", "--reverse", f"{SNAPSHOT_S}..{BASE}").splitlines()
    emit(f"commits_after_snapshot_S={len(chain_list)}")
    for sha in chain_list:
        subject = git.text("log", "-1", "--format=%s", sha)
        paths = git.text("diff-tree", "--no-commit-id", "--name-only", "-r", sha).splitlines()
        emit(f"after_S={sha} changed_paths={len(paths)} subject={subject}")
    receipt_paths = git.text("diff-tree", "--no-commit-id", "--name-only", "-r", RECEIPT84).splitlines()
    emit(f"phase84_receipt_changed_paths={comma(receipt_paths)}")
    require(receipt_paths == ["reviews/phase84/Verification.md"], "receipt commit touches more than the receipt")
    emit("phase84_receipt_diff_receipt_only=True")
    lock_paths = git.text("diff-tree", "--no-commit-id", "--name-only", "-r", LOCK_C).splitlines()
    emit(f"phase84_lock_changed_paths={comma(lock_paths)}")
    dispatch_paths = git.text("diff-tree", "--no-commit-id", "--name-only", "-r", DISPATCH).splitlines()
    emit(f"dispatch_changed_paths={len(dispatch_paths)} {comma(dispatch_paths)}")
    base_paths = git.text("diff-tree", "--no-commit-id", "--name-only", "-r", BASE).splitlines()
    emit(f"base_changed_paths={comma(base_paths)}")

    # ---- registry -----------------------------------------------------
    main_by_family, main_records = registry(git, main_sha)
    base_by_family, base_records = registry(git, base)
    phases = git.toml(base, "docs/data/phases.toml")["phase"]
    by_number = {p.get("number"): p for p in phases}
    new_phase_ids = {n: list(by_number[n]["results"]) for n in PHASES}
    all_phase_ids = [rid for p in phases for rid in p["results"]]
    new_ids = [rid for n in PHASES for rid in new_phase_ids[n]]
    require(len(all_phase_ids) == len(set(all_phase_ids)), "duplicated phase result membership")
    require(set(all_phase_ids) == set(base_records), "phase membership differs from registry")
    require(set(main_records) <= set(base_records), "main registry IDs are missing at base")
    require(set(base_records) - set(main_records) == set(new_ids), "new IDs differ from Phases 78-84")
    require(set(all_phase_ids) - set(new_ids) == set(main_records), "pre-Phase-78 membership changed")
    require(85 not in by_number, "Phase 85 is already registered in phases.toml")
    result_index = git.raw(base, "docs/results.md").decode("utf-8")
    summary = result_index.split("## Summary", 1)[1].split("\n## ", 1)[0]
    index_ids = re.findall(r"^\| \[([A-Z]+-[0-9]+)\]\(#", summary, re.MULTILINE)
    require(len(index_ids) == len(set(index_ids)), "duplicated IDs in results summary")
    require(set(index_ids) == set(base_records), "results summary differs from registry")
    emit("\n[registry]")
    emit(f"main_results={len(main_records)}")
    emit(f"base_results={len(base_records)}")
    emit(f"new_results={len(new_ids)}")
    emit("missing_main_ids=0")
    emit("duplicated_registry_ids=0")
    emit(f"phase_membership_entries={len(all_phase_ids)} unique={len(set(all_phase_ids))}")
    emit(f"result_index_rows={len(index_ids)} set_match_registry=True")
    emit("phase_85_registered_in_phases_toml=False")
    for f in FAMILIES:
        a, b = len(main_by_family[f]), len(base_by_family[f])
        emit(f"family={f} main={a} base={b} delta={b - a}")
    for n in PHASES:
        emit(f"phase={n} count={len(new_phase_ids[n])} ids={comma(new_phase_ids[n])}")
    top = by_number[84]
    emit(
        f"phase84_record review={top['review']} folders={comma(top['folders'])} "
        f"receipts={comma(top['receipts'])} lean_modules={len(top['lean_modules'])}"
    )

    # ---- inventory ----------------------------------------------------
    barriers_main = git.toml(main_sha, "docs/atlas/barriers.toml")
    barriers = git.toml(base, "docs/atlas/barriers.toml")
    bids = [r["id"] for r in barriers["barrier"]]
    bids_main = [r["id"] for r in barriers_main["barrier"]]
    require(len(bids) == len(set(bids)), "duplicated barrier IDs")
    require(set(bids_main) <= set(bids), "main barrier IDs missing at base")
    units = git.toml(base, "docs/data/lean-units.toml")["unit"]
    units_main = git.toml(main_sha, "docs/data/lean-units.toml")["unit"]
    modules = [m for u in units for m in u["modules"]]
    modules_main = [m for u in units_main for m in u["modules"]]
    require(len(modules) == len(set(modules)), "duplicated Lean module assignment")
    require(set(modules_main) <= set(modules), "main Lean modules missing at base")
    decl = json.loads(git.raw(base, "docs/data/declarations.json").decode("utf-8"))
    decl_main = json.loads(git.raw(main_sha, "docs/data/declarations.json").decode("utf-8"))
    names = [r["name"] for r in decl]
    require(len(names) == len(set(names)), "duplicated declaration names")
    emit("\n[inventory]")
    emit(f"barriers main={len(bids_main)} base={len(bids)} unique={len(set(bids))} metadata={barriers['meta']['record_count']} delta={len(bids) - len(bids_main)}")
    emit(f"barrier_metadata_status_as_of={barriers['meta']['status_as_of']}")
    emit(f"lean_modules main={len(modules_main)} base={len(modules)} unique={len(set(modules))} units={len(units)} delta={len(modules) - len(modules_main)}")
    emit(f"manifest_declarations main={len(decl_main)} base={len(decl)} unique={len(set(names))} delta={len(decl) - len(decl_main)}")
    emit(f"lean_toolchain={git.text('show', base + ':lean-toolchain')}")
    unit_of = {m: u["name"] if "name" in u else u.get("id", "?") for u in units for m in u["modules"]}
    for module in ("Phase84ConcreteMean",):
        emit(f"module={module} in_units={module in unit_of} unit={unit_of.get(module, 'none')} source_present={git.has(base, 'NormalityChecker/' + module + '.lean')}")

    # ---- Results.md and dispatch claims against live ------------------
    results_md = git.raw(base, "notes/phase85/Results.md").decode("utf-8")
    claims = {
        "registered results (main)": ("797", len(main_records)),
        "registered results (phase 84)": ("853", len(base_records)),
        "barriers (main)": ("309", len(bids_main)),
        "barriers (phase 84)": ("336", len(bids)),
        "Lean modules (main)": ("379", len(modules_main)),
        "Lean modules (phase 84)": ("398", len(modules)),
        "declarations (main)": ("5,336", len(decl_main)),
        "declarations (phase 84)": ("5,685", len(decl)),
    }
    emit("\n[results_md_claims]")
    row_pat = {
        "registered results": r"\| Registered results \| ([\d,]+) \| ([\d,]+) \| ([\d,]+) \|",
        "barriers": r"\| Barriers \| ([\d,]+) \| ([\d,]+) \| ([\d,]+) \|",
        "lean modules": r"\| Lean modules \| ([\d,]+) \| ([\d,]+) \| ([\d,]+) \|",
        "declarations": r"\| Manifest theorems and lemmas \| ([\d,]+) \| ([\d,]+) \| ([\d,]+) \|",
    }
    live = {
        "registered results": (len(main_records), len(base_records)),
        "barriers": (len(bids_main), len(bids)),
        "lean modules": (len(modules_main), len(modules)),
        "declarations": (len(decl_main), len(decl)),
    }
    for key, pat in row_pat.items():
        m = re.search(pat, results_md)
        require(m is not None, f"Results.md row missing: {key}")
        quoted = tuple(int(x.replace(",", "")) for x in m.groups())
        ok = quoted[0] == live[key][0] and quoted[1] == live[key][1] and quoted[2] == live[key][1]
        emit(f"row={key} quoted_main={quoted[0]} quoted_p84={quoted[1]} quoted_now={quoted[2]} live_main={live[key][0]} live_base={live[key][1]} agree={ok}")
        if not ok:
            note(f"Results.md inventory row differs from live: {key}")
    sha_in_results = (DISPATCH in results_md, "e9b3fd23" in results_md, "9465e689" in results_md,
                      MAIN_SHA in results_md, RECEIPT84 in results_md)
    emit(f"results_md_cites dispatch={sha_in_results[0]} S={sha_in_results[1]} C={sha_in_results[2]} main={sha_in_results[3]} receipt84={sha_in_results[4]}")
    emit(f"results_md_dispatch_tree_cited={DISPATCH_TREE in results_md}")
    package_rows = re.findall(r"^\| [A-H] \u00b7 ", results_md, re.MULTILINE)
    emit(f"results_md_package_rows={len(package_rows)}")
    toolchain_claim = re.search(r"Lean (\d+\.\d+\.\d+)", results_md)
    toolchain_live = git.text("show", base + ":lean-toolchain")
    emit(f"results_md_toolchain_claim={toolchain_claim.group(1) if toolchain_claim else 'none'} live={toolchain_live}")
    # dispatch narrative: '853 IDs, including all 797 on main plus 56 new IDs from Phases 78-84'
    dispatch_text = git.raw(base, "docs/phase85-dispatch.md").decode("utf-8")
    emit(f"dispatch_states_853_797_56={'853 IDs' in dispatch_text and '797 on main' in dispatch_text and '56 new IDs' in dispatch_text}")
    emit(f"dispatch_states_seven_chronology_receipts={'seven phase receipts' in dispatch_text}")
    emit(f"live_new_ids_equals_56={len(new_ids) == 56}")

    # ---- chronology, snapshots ---------------------------------------
    chronology = git.raw(base, "docs/chronology.md").decode("utf-8")
    emit("\n[chronology_and_snapshot]")
    linked_all = True
    for n in PHASES:
        link = f"../reviews/phase{n}/Verification.md"
        linked = link in chronology
        target = git.has(base, f"reviews/phase{n}/Verification.md")
        in_toml = f"reviews/phase{n}/Verification.md" in by_number[n]["receipts"]
        linked_all = linked_all and linked and target and in_toml
        emit(f"phase={n} receipt_link={link} linked={linked} target_exists={target} in_phases_toml={in_toml}")
    require(linked_all, "a phase receipt is not linked, registered and present")
    principal = git.raw(base, "docs/principal-results.md")
    principal_main = git.raw(main_sha, "docs/principal-results.md")
    require(b"> **Snapshot at Phase 46.**" in principal and principal == principal_main, "Phase 46 snapshot changed")
    emit("principal_results_phase46_marker=True")
    emit("principal_results_unchanged_from_main=True")
    emit(f"principal_results_sha256={hashlib.sha256(principal).hexdigest()}")
    cr = git.text("log", "--format=%H", "-1", BASE, "--", "docs/chronology.md")
    emit(f"chronology_last_commit={cr}")
    emit(f"chronology_mentions_phase85={'Phase 85' in chronology or 'phase85' in chronology}")

    # ---- benchmarks ---------------------------------------------------
    emit("\n[benchmarks]")
    tot_add = tot_rem = tot_label = 0
    for path, key, prefix, expected_count, label_fields in BENCHMARKS:
        old_doc = git.toml(main_sha, path)
        new_doc = git.toml(base, path)
        old_rows = {r["id"]: r for r in old_doc[key]}
        new_rows = {r["id"]: r for r in new_doc[key]}
        expected_ids = [f"{prefix}-{i:02d}" for i in range(1, expected_count + 1)]
        require(list(new_rows) == expected_ids, f"unexpected {prefix} roster")
        require(set(old_rows) == set(new_rows), f"{prefix} roster changed")
        labels, adds, rems, prose, prose_fields = [], [], [], [], []
        for rid in expected_ids:
            o, n = old_rows[rid], new_rows[rid]
            for field in label_fields:
                if o.get(field) != n.get(field):
                    labels.append((rid, field))
            ol, nl = set(o.get("registry_ids", [])), set(n.get("registry_ids", []))
            if nl - ol:
                adds.append((rid, sorted(nl - ol)))
            if ol - nl:
                rems.append((rid, sorted(ol - nl)))
            ign = set(label_fields) | {"registry_ids"}
            changed = sorted(k for k in set(o) | set(n) if k not in ign and o.get(k) != n.get(k))
            if changed:
                prose.append(rid)
                prose_fields.append(f"{rid}:{comma(changed)}")
        require(not labels, f"benchmark evidence labels changed in {path}")
        require(not rems, f"benchmark registry links removed in {path}")
        # every linked registry ID must exist
        linked_ids = {i for r in new_rows.values() for i in r.get("registry_ids", [])}
        dangling = sorted(linked_ids - set(base_records))
        require(not dangling, f"dangling benchmark links in {path}")
        tot_add += sum(len(i) for _, i in adds)
        tot_rem += sum(len(i) for _, i in rems)
        tot_label += len(labels)
        emit(
            f"file={path} records={expected_count} main_status_as_of={old_doc['meta']['status_as_of']} "
            f"base_status_as_of={new_doc['meta']['status_as_of']}"
        )
        emit(
            f"file={path} label_changes={len(labels)} links_added={sum(len(i) for _, i in adds)} "
            f"links_removed={sum(len(i) for _, i in rems)} nonlabel_changes={len(prose)} ids={comma(prose)}"
        )
        emit(f"nonlabel_fields_changed={comma(prose_fields)}")
        for rid, ids in adds:
            emit(f"registry_link_additions={rid}:{comma(ids)}")
    emit(f"benchmark_label_changes_total={tot_label}")
    emit(f"benchmark_registry_links_added_total={tot_add}")
    emit(f"benchmark_registry_links_removed_total={tot_rem}")

    # ---- running review ----------------------------------------------
    ledger_text = git.raw(base, "review/commits.tsv").decode("utf-8-sig")
    rows = list(csv.DictReader(io.StringIO(ledger_text), delimiter="\t"))
    ids = [r["Commit"] for r in rows]
    require(len(ids) == len(set(ids)), "duplicated ledger commits")
    require([int(r["Ordinal"]) for r in rows] == list(range(1, len(rows) + 1)), "ledger ordinals not contiguous")
    in_ledger = set(ids)
    history = [l.split("\t", 1) for l in git.text("log", "--format=%H%x09%s", "--reverse", f"{MAIN}..{BASE}").splitlines()]
    missing = [(s, subj) for s, subj in history if s not in in_ledger]
    review_only, pending = [], []
    for s, subj in missing:
        paths = git.text("diff-tree", "--no-commit-id", "--name-only", "-r", s).splitlines()
        (review_only if paths and all(p.startswith("review/") for p in paths) else pending).append((s, subj, len(paths)))
    batch = subprocess.run(
        ["git", "--no-pager", "cat-file", "--batch-check"], cwd=git.repo, check=False,
        input=("\n".join(i + "^{commit}" for i in ids) + "\n").encode("ascii"),
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    stale = [line for line in batch.stdout.decode("utf-8").splitlines() if line.endswith(" missing")]
    require(not stale, "ledger names unknown commits")
    emit("\n[running_review]")
    emit(f"ledger_rows={len(rows)} unique={len(set(ids))} last={ids[-1]}")
    emit(f"main_to_base_commits={len(history)}")
    emit(f"missing_from_ledger_total={len(missing)}")
    emit(f"review_only_exempt={len(review_only)}")
    for s, subj, c in review_only:
        emit(f"review_only={s} changed_paths={c} subject={subj}")
    emit(f"required_pending={len(pending)}")
    for s, subj, c in pending:
        emit(f"pending={s} changed_paths={c} subject={subj}")
    emit(f"phase_85_html_present={git.has(base, 'review/phases/85.html')}")
    emit(f"phase_84_html_present={git.has(base, 'review/phases/84.html')}")

    # ---- Phase 84 lock and receipt pins ------------------------------
    verification = git.raw(base, "reviews/phase84/Verification.md").decode("utf-8")
    pins = {
        "snapshot_S": SNAPSHOT_S, "lock_C": LOCK_C,
        "lock_C_tree": "f19dcd1de77b16194c4389de39151d6e829eb281",
        "snapshot_S_tree": "bc1cb29a3d436648b550a44b38c9f212d5658805",
        "dispatch84": "0038506b2c787044850f7ccb90923564ae89d94f",
    }
    emit("\n[phase84_receipt_pins]")
    for name, value in pins.items():
        present = value in verification
        require(present, f"Phase 84 receipt does not cite {name}")
        emit(f"{name}={value} in_receipt=True")
    actual_c_tree = git.text("rev-parse", LOCK_C + "^{tree}")
    actual_s_tree = git.text("rev-parse", SNAPSHOT_S + "^{tree}")
    emit(f"lock_C_tree_actual={actual_c_tree} matches_receipt={actual_c_tree == pins['lock_C_tree']}")
    emit(f"snapshot_S_tree_actual={actual_s_tree} matches_receipt={actual_s_tree == pins['snapshot_S_tree']}")
    require(actual_c_tree == pins["lock_C_tree"] and actual_s_tree == pins["snapshot_S_tree"], "receipt tree pins differ")

    # ---- Phase 85 brief links ----------------------------------------
    emit("\n[phase85_brief_links]")
    total = 0
    anchors = 0
    lean_lines = 0
    bad: list[str] = []
    for f in BRIEFS:
        text = git.raw(base, f).decode("utf-8")
        n_links = 0
        for m in re.finditer(r"\[([^\]]*)\]\(([^)\s]+)\)", text):
            tgt = m.group(2)
            if re.match(r"[a-z]+:", tgt):
                continue
            n_links += 1
            path, _, frag = tgt.partition("#")
            full = posixpath.normpath(posixpath.join(posixpath.dirname(f), path)) if path else f
            if not (git.has(base, full) or git.has(base, full.rstrip("/") + "/")):
                bad.append(f"{f} -> {tgt} (missing path)")
                continue
            if not frag:
                continue
            content = git.maybe(base, full)
            if content is None:
                continue
            body = content.decode("utf-8", "replace")
            if re.fullmatch(r"L\d+", frag):
                lean_lines += 1
                if int(frag[1:]) > len(body.splitlines()):
                    bad.append(f"{f} -> {tgt} (line past end)")
            elif full.endswith(".md"):
                anchors += 1
                heads = {slug(h) for h in re.findall(r"^#+\s+(.*?)\s*$", body, re.MULTILINE)}
                explicit = set(re.findall(r'id="([^"]+)"', body)) | set(re.findall(r'name="([^"]+)"', body))
                if frag not in heads and frag not in explicit:
                    bad.append(f"{f} -> {tgt} (anchor)")
        total += n_links
        emit(f"file={f} relative_links={n_links}")
    emit(f"relative_links_total={total} markdown_anchors_checked={anchors} source_line_anchors_checked={lean_lines}")
    emit(f"unresolved_links={len(bad)}")
    for b in bad:
        emit(f"unresolved={b}")
        note(f"unresolved link {b}")
    # Lean line anchors named in the dispatch must land on the quoted declaration
    landmarks = (
        ("NormalityChecker/Phase84ConcreteMean.lean", 1167, "theorem concrete_real_prefix_average"),
        ("NormalityChecker/Phase83ShellAssembly.lean", 743, "theorem ae_tendsto_prefix_avg_of_azuma"),
        ("NormalityChecker/Correlations.lean", 113, "theorem normal_of_fourier"),
    )
    for path, line, needle in landmarks:
        lines = git.raw(base, path).decode("utf-8").splitlines()
        hit = needle in lines[line - 1]
        emit(f"lean_anchor={path}#L{line} declaration_at_line={hit}")
        if not hit:
            note(f"Lean anchor {path}#L{line} does not land on {needle}")
    for ident in ("GF-592", "GF-614", "GF-615", "LS-39", "LS-40", "LS-41", "LS-42", "LS-43"):
        emit(f"cited_id={ident} registered={ident in base_records}")
    for ident in ("BA-330", "BA-335"):
        emit(f"cited_barrier={ident} present={ident in bids}")
    emit(f"briefs_present={sum(1 for f in BRIEFS if git.has(base, f))}/{len(BRIEFS)}")

    # ---- merge --------------------------------------------------------
    merge_base = git.text("merge-base", MAIN, BASE)
    ahead = int(git.text("rev-list", "--count", f"{MAIN}..{BASE}"))
    behind = int(git.text("rev-list", "--count", f"{BASE}..{MAIN}"))
    head_before, main_before = git.text("rev-parse", "HEAD"), git.text("rev-parse", MAIN)
    merged = git.run("merge-tree", "--write-tree", MAIN, BASE, check=False)
    lines = merged.stdout.decode("utf-8").splitlines()
    merge_tree = lines[0] if lines else ""
    require(git.text("rev-parse", "HEAD") == head_before and git.text("rev-parse", MAIN) == main_before,
            "merge-tree changed a ref")
    emit("\n[merge]")
    emit(f"merge_base={merge_base}")
    emit(f"origin_main_to_base_commits={ahead}")
    emit(f"base_to_origin_main_commits={behind}")
    emit(f"merge_tree_exit={merged.returncode}")
    emit(f"merge_tree={merge_tree}")
    emit(f"merge_tree_equals_base_tree={merge_tree == tree}")
    emit("head_unchanged=True")
    emit("origin_main_unchanged=True")
    emit(f"discrepancies={len(problems)}")
    for p in problems:
        emit(f"discrepancy={p}")
    passed = not problems and merged.returncode == 0 and merge_tree == tree
    emit("status=" + ("PASS" if passed else "REVIEW"))

    sys.stdout.buffer.write(("\n".join(out) + "\n").encode("utf-8"))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
