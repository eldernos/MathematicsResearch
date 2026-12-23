#!/usr/bin/env python3
"""Machine-checked Phase 84 dispatch inventory against origin/main."""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import sys
import tomllib

BASE = "0038506b2c787044850f7ccb90923564ae89d94f"
BASE_TREE = "f7b291441b341fbaf90616f9e069ced1497ca727"
MAIN = "origin/main"
MAIN_SHA = "7823139193cb44a1836ba78dd343b43c3e3334b5"
FAMILIES = ("AC", "CC", "CR", "DS", "GF", "LS", "MW", "OP", "ST", "SY")
PHASES = tuple(range(78, 84))
EXPECTED_PHASE_COUNTS = {78: 6, 79: 6, 80: 9, 81: 8, 82: 9, 83: 11}
EXPECTED_PENDING = (
    "c9804fad001386beb1bd73b16a42b1e9e1fe95ab",
    "6d1d85f02e88f32e8e1422d5f54800f5b393bc3b",
    BASE,
)
BENCHMARKS = (
    (
        "docs/benchmarks/classical-constants.toml",
        "constant",
        "BC",
        50,
        (
            "cohort",
            "full_normality",
            "simple_normality",
            "disjunctivity",
            "discrepancy_status",
            "digit_frequency_status",
            "barrier_status",
            "evidence",
        ),
    ),
    (
        "docs/benchmarks/arithmetic-families.toml",
        "family",
        "BF",
        27,
        (
            "full_normality",
            "simple_normality",
            "disjunctivity",
            "discrepancy_status",
            "digit_frequency_status",
            "barrier_status",
            "evidence",
        ),
    ),
    (
        "docs/benchmarks/open-problems.toml",
        "problem",
        "EOP",
        15,
        ("project_status", "internal_evidence"),
    ),
    (
        "docs/benchmarks/occurrence-benchmarks.toml",
        "occurrence",
        "OB",
        28,
        (
            "known_infinite_occurrence",
            "positive_lower_frequency",
            "exact_limiting_frequency",
            "strength_class",
            "evidence",
        ),
    ),
)


class Git:
    def __init__(self, repo: Path):
        self.repo = repo

    def run(self, *args: str, check: bool = True) -> subprocess.CompletedProcess:
        result = subprocess.run(
            ["git", "--no-pager", *args],
            cwd=self.repo,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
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

    def toml(self, ref: str, path: str) -> dict:
        return tomllib.loads(self.raw(ref, path).decode("utf-8-sig"))


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def comma(items) -> str:
    return ",".join(items) if items else "none"


def registry(git: Git, ref: str) -> tuple[dict[str, list[dict]], dict[str, dict]]:
    by_family = {
        family: git.toml(ref, f"docs/registry/{family}.toml")["result"]
        for family in FAMILIES
    }
    flat = [record for family in FAMILIES for record in by_family[family]]
    ids = [record["id"] for record in flat]
    require(len(ids) == len(set(ids)), f"duplicated registry IDs at {ref}")
    return by_family, {record["id"]: record for record in flat}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path)
    args = parser.parse_args()
    repo = args.repo if args.repo is not None else Path(__file__).resolve().parents[3]
    git = Git(repo.resolve())
    out: list[str] = []
    emit = out.append

    base = git.text("rev-parse", BASE + "^{commit}")
    tree = git.text("rev-parse", BASE + "^{tree}")
    main_sha = git.text("rev-parse", MAIN + "^{commit}")
    require(base == BASE, "dispatch commit is unavailable or changed")
    require(tree == BASE_TREE, "dispatch tree mismatch")
    require(main_sha == MAIN_SHA, "origin/main is not the dispatch comparison point")
    emit("Phase 84 Package H baseline audit")
    emit("schema=1")
    emit(f"audit_commit={base}")
    emit(f"audit_tree={tree}")
    emit(f"main_ref={MAIN}")
    emit(f"main_commit={main_sha}")
    emit("base_identity=PASS")

    main_by_family, main_records = registry(git, main_sha)
    base_by_family, base_records = registry(git, base)
    phases = git.toml(base, "docs/data/phases.toml")["phase"]
    by_number = {phase.get("number"): phase for phase in phases}
    new_phase_ids = {
        number: list(by_number[number]["results"])
        for number in PHASES
    }
    all_phase_ids = [rid for phase in phases for rid in phase["results"]]
    new_ids = [rid for number in PHASES for rid in new_phase_ids[number]]
    prior_phase_ids = set(all_phase_ids) - set(new_ids)
    require(set(main_records) <= set(base_records), "main registry IDs are missing")
    require(set(base_records) - set(main_records) == set(new_ids), "new IDs differ from Phases 78-83")
    require(prior_phase_ids == set(main_records), "pre-Phase-78 phase membership changed")
    require(len(all_phase_ids) == len(set(all_phase_ids)), "duplicated phase result membership")
    require(set(all_phase_ids) == set(base_records), "phase membership does not equal registry")
    for number in PHASES:
        require(
            len(new_phase_ids[number]) == EXPECTED_PHASE_COUNTS[number],
            f"Phase {number} result count mismatch",
        )

    result_index = git.raw(base, "docs/results.md").decode("utf-8")
    summary = result_index.split("## Summary", 1)[1].split("\n## ", 1)[0]
    index_ids = re.findall(r"^\| \[([A-Z]+-[0-9]+)\]\(#", summary, re.MULTILINE)
    require(len(index_ids) == len(set(index_ids)), "duplicated IDs in results summary")
    require(set(index_ids) == set(base_records), "results summary differs from registry")

    emit("\n[registry]")
    emit(f"main_results={len(main_records)}")
    emit(f"audit_results={len(base_records)}")
    emit(f"new_results={len(new_ids)}")
    emit("missing_main_ids=0")
    emit("unexpected_new_ids=0")
    emit("duplicated_registry_ids=0")
    emit(f"phase_membership_entries={len(all_phase_ids)}")
    emit(f"phase_membership_unique={len(set(all_phase_ids))}")
    emit("phase_membership_missing=0")
    emit("phase_membership_extra=0")
    emit(f"result_index_rows={len(index_ids)}")
    emit(f"result_index_unique={len(set(index_ids))}")
    emit("result_index_set_match=True")
    for family in FAMILIES:
        old_count = len(main_by_family[family])
        new_count = len(base_by_family[family])
        emit(
            f"family={family} main={old_count} audit={new_count} delta={new_count - old_count}"
        )
    for number in PHASES:
        ids = new_phase_ids[number]
        emit(f"phase={number} count={len(ids)} ids={comma(ids)}")

    barriers = git.toml(base, "docs/atlas/barriers.toml")
    barrier_rows = barriers["barrier"]
    barrier_ids = [row["id"] for row in barrier_rows]
    require(len(barrier_rows) == 333, "barrier count mismatch")
    require(len(set(barrier_ids)) == 333, "duplicated barrier IDs")
    require(barriers["meta"]["record_count"] == 333, "barrier metadata mismatch")

    units = git.toml(base, "docs/data/lean-units.toml")["unit"]
    modules = [module for unit in units for module in unit["modules"]]
    require(len(modules) == 397, "Lean module count mismatch")
    require(len(set(modules)) == 397, "duplicated Lean module assignment")

    declarations = json.loads(git.raw(base, "docs/data/declarations.json"))
    declaration_names = [row["name"] for row in declarations]
    require(len(declarations) == 5607, "declaration count mismatch")
    require(len(set(declaration_names)) == 5607, "duplicated declaration names")

    emit("\n[inventory]")
    emit("barriers=333 expected=333 unique=333 metadata=333")
    emit(f"lean_modules={len(modules)} expected=397 unique={len(set(modules))}")
    emit(f"manifest_declarations={len(declarations)} expected=5607 unique={len(set(declaration_names))}")

    chronology = git.raw(base, "docs/chronology.md").decode("utf-8")
    emit("\n[chronology_and_snapshot]")
    for number in PHASES:
        link = f"../reviews/phase{number}/Verification.md"
        linked = link in chronology
        target = git.run("cat-file", "-e", f"{base}:reviews/phase{number}/Verification.md", check=False)
        require(linked and target.returncode == 0, f"Phase {number} receipt link/target missing")
        emit(f"phase={number} receipt_link={link} linked=True target_exists=True")
    principal = git.raw(base, "docs/principal-results.md")
    principal_main = git.raw(main_sha, "docs/principal-results.md")
    snapshot_marker = b"> **Snapshot at Phase 46.**" in principal
    require(snapshot_marker and principal == principal_main, "Phase 46 snapshot changed")
    emit("principal_results_phase46_marker=True")
    emit("principal_results_unchanged_from_main=True")
    emit(f"principal_results_sha256={hashlib.sha256(principal).hexdigest()}")

    emit("\n[benchmarks]")
    total_added = 0
    total_removed = 0
    total_label_changes = 0
    for path, key, prefix, expected_count, label_fields in BENCHMARKS:
        old_doc = git.toml(main_sha, path)
        new_doc = git.toml(base, path)
        old_rows = {row["id"]: row for row in old_doc[key]}
        new_rows = {row["id"]: row for row in new_doc[key]}
        expected_ids = [f"{prefix}-{number:02d}" for number in range(1, expected_count + 1)]
        require(list(new_rows) == expected_ids, f"unexpected {prefix} roster")
        require(set(old_rows) == set(new_rows), f"{prefix} roster changed")
        metadata_date = new_doc["meta"]["status_as_of"]
        require(metadata_date == "17 December 2026 (Phase 77)", f"stale-date assumption changed for {path}")
        label_changes = []
        additions = []
        removals = []
        prose_changes = []
        for rid in expected_ids:
            old = old_rows[rid]
            new = new_rows[rid]
            for field in label_fields:
                if old.get(field) != new.get(field):
                    label_changes.append((rid, field))
            old_links = set(old.get("registry_ids", []))
            new_links = set(new.get("registry_ids", []))
            added = sorted(new_links - old_links)
            removed = sorted(old_links - new_links)
            if added:
                additions.append((rid, added))
            if removed:
                removals.append((rid, removed))
            ignored = set(label_fields) | {"registry_ids"}
            if (
                {k: v for k, v in old.items() if k not in ignored}
                != {k: v for k, v in new.items() if k not in ignored}
            ):
                prose_changes.append(rid)
        require(not label_changes, f"benchmark evidence labels changed in {path}")
        require(not removals, f"benchmark registry links removed in {path}")
        total_added += sum(len(ids) for _, ids in additions)
        total_removed += sum(len(ids) for _, ids in removals)
        total_label_changes += len(label_changes)
        emit(
            f"file={path} records={expected_count} metadata_date={metadata_date} "
            f"last_genuine_evidence_review=Phase77 phases_since_review=6"
        )
        emit(
            f"file={path} label_changes={len(label_changes)} "
            f"registry_links_added={sum(len(ids) for _, ids in additions)} "
            f"registry_links_removed={sum(len(ids) for _, ids in removals)} "
            f"nonlabel_record_changes={len(prose_changes)} ids={comma(prose_changes)}"
        )
        for rid, ids in additions:
            emit(f"registry_link_additions={rid}:{comma(ids)}")
        for rid, ids in removals:
            emit(f"registry_link_removals={rid}:{comma(ids)}")
    emit(f"benchmark_label_changes_total={total_label_changes}")
    emit(f"benchmark_registry_links_added_total={total_added}")
    emit(f"benchmark_registry_links_removed_total={total_removed}")

    ledger_text = git.raw(base, "review/commits.tsv").decode("utf-8-sig")
    ledger_rows = list(csv.DictReader(io.StringIO(ledger_text), delimiter="\t"))
    ledger_ids = [row["Commit"] for row in ledger_rows]
    require(len(ledger_ids) == len(set(ledger_ids)), "duplicated review ledger commits")
    require(
        [int(row["Ordinal"]) for row in ledger_rows] == list(range(1, len(ledger_rows) + 1)),
        "review ledger ordinals are not contiguous",
    )
    history_lines = git.text("log", "--format=%H%x09%s", "--reverse", f"{MAIN}..{BASE}").splitlines()
    history = [line.split("\t", 1) for line in history_lines]
    missing = [(sha, subject) for sha, subject in history if sha not in set(ledger_ids)]
    review_only = []
    pending = []
    for sha, subject in missing:
        paths = git.text("diff-tree", "--no-commit-id", "--name-only", "-r", sha).splitlines()
        if paths and all(path.startswith("review/") for path in paths):
            review_only.append((sha, subject, len(paths)))
        else:
            pending.append((sha, subject, len(paths)))
    require(tuple(sha for sha, _, _ in pending) == EXPECTED_PENDING, "unexpected pending review commits")

    emit("\n[running_review]")
    emit(f"ledger_rows={len(ledger_rows)} unique={len(set(ledger_ids))}")
    emit(f"ledger_last={ledger_ids[-1]}")
    emit(f"missing_from_ledger_total={len(missing)}")
    emit(f"review_only_exempt={len(review_only)}")
    for sha, subject, count in review_only:
        emit(f"review_only={sha} changed_paths={count} subject={subject}")
    emit(f"required_pending={len(pending)}")
    for sha, subject, count in pending:
        emit(f"pending={sha} changed_paths={count} subject={subject}")

    verification = git.raw(base, "reviews/phase83/Verification.md").decode("utf-8")
    lock_c = "c9804fad001386beb1bd73b16a42b1e9e1fe95ab"
    snapshot_s = "d96ba2f39aa8354d05529cef57077e4227454fd9"
    lock_tree = "5d8b01b3ad167c8a9a866f855e3cc18d35b48b85"
    require(lock_c in verification and snapshot_s in verification and lock_tree in verification, "Phase 83 lock pin missing")
    emit("\n[phase83_source_lock]")
    emit(f"snapshot_S={snapshot_s}")
    emit(f"verified_lock_C={lock_c}")
    emit(f"verified_lock_tree={lock_tree}")

    merge_base = git.text("merge-base", MAIN, BASE)
    range_count = int(git.text("rev-list", "--count", f"{MAIN}..{BASE}"))
    reverse_count = int(git.text("rev-list", "--count", f"{BASE}..{MAIN}"))
    require(merge_base == MAIN_SHA, "unexpected merge base")
    require(range_count == 245, "unexpected commit count")
    head_before = git.text("rev-parse", "HEAD")
    main_before = git.text("rev-parse", MAIN)
    merged = git.run("merge-tree", "--write-tree", MAIN, BASE, check=False)
    merge_lines = merged.stdout.decode("utf-8").splitlines()
    merge_tree = merge_lines[0] if merge_lines else ""
    head_after = git.text("rev-parse", "HEAD")
    main_after = git.text("rev-parse", MAIN)
    require(merged.returncode == 0, "read-only merge-tree reports conflicts")
    require(merge_tree == BASE_TREE, "unexpected merge-tree result")
    require(head_before == head_after and main_before == main_after, "merge-tree changed a ref")
    emit("\n[merge]")
    emit(f"merge_base={merge_base}")
    emit(f"origin_main_to_audit_commits={range_count}")
    emit(f"audit_to_origin_main_commits={reverse_count}")
    emit(f"merge_tree_exit={merged.returncode}")
    emit(f"merge_tree={merge_tree}")
    emit("merge_tree_matches_audit_tree=True")
    emit("head_unchanged=True")
    emit("origin_main_unchanged=True")
    emit("status=PASS")

    sys.stdout.buffer.write(("\n".join(out) + "\n").encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
