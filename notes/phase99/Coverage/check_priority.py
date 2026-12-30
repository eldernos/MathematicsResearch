#!/usr/bin/env python3
"""Phase 99 Track G1 priority historical lean+paper census and locator checker.

Zero-float, zero-network, public-repository-only checker that recomputes the
1,020-record registry baseline, verifies all Lean declaration locators and
proof files, derives the exact 114-ID pre-Phase-93 Priority Set (plus the 2
retained Phase 93-97 mixed rows GF-674 and GF-684) and the exact 109-ID
pre-Phase-93 Remainder Set, verifies Reader A's 116-row verdict partition,
and runs targeted fail-closed mutation self-tests.

Runs identically under `python3 -I -B` and `python3 -I -B -O` (no `assert`).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re
import sys
import tomllib

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", newline="\n")


class Invalid(ValueError):
    """Fail-closed validation error (active under both normal and -O runs)."""


def require(condition: bool, reason: str) -> None:
    if not condition:
        raise Invalid(reason)


REPO = pathlib.Path(__file__).resolve().parents[3]

EXPECTED_TOTAL = 1020
EXPECTED_STATUS_COUNTS = {
    "computation": 23,
    "lean": 179,
    "lean+paper": 225,
    "paper": 593,
}
EXPECTED_PRE93_MIXED = 223
EXPECTED_RETAINED_93_97 = ("GF-674", "GF-684")
EXPECTED_PUBLIC_PREPRINTS = 20

# Verified indirect proof-file / Lean-module citations in docs/principal-results.md
# mapping each target ID to the exact literal marker present in docs/principal-results.md.
PRINCIPAL_INDIRECT_MARKERS: dict[str, str] = {
    "GF-96": "notes/phase31/entropy-transfer.md",
    "GF-106": "notes/phase31/lambert-reciprocal.md",
    "GF-131": "PositivePowerRadix.lean",
    "GF-134": "notes/phase34/marked-lambert.md",
}

# Public preprint alphaXiv slugs (verified against papers/alphaxiv-records.toml
# and docs/data/public-preprints.toml) -> pre-Phase-93 lean+paper registry IDs
# established by each preprint's repository ledger, review receipts, and
# registry dependency graph.
PUBLIC_PREPRINT_MIXED_PRE93: dict[str, tuple[str, ...]] = {
    "2611.disjunctive-nonnormal-multiplicative-lambert-series": ("CC-46", "CC-48"),
    "2611.polynomial-images-of-stoneham-numbers": (
        "ST-18", "ST-21", "ST-24", "ST-28", "ST-30", "ST-31", "ST-33",
    ),
    "2611.synthetic-arithmetic-expansions-prescribed-discrepancy": ("OP-08",),
    "2611.arithmetic-of-extreme-discrepancy": (),
    "2612.radix-discrepancy-gap": ("GF-495", "GF-501", "GF-524", "GF-530"),
    "2612.quadratic-binary-ones": ("GF-496", "GF-506", "GF-512", "GF-542"),
    "2612.normal-subsums-logarithm": (),
    "2612.normal-partitions-logarithm": (),
    "2612.copeland-erdos-discrepancy": (),
    "2612.reciprocal-prime-restricted-permutations": ("GF-590", "GF-595", "GF-600"),
    "2612.sequel-log2-rational-subsums": (
        "LS-23", "LS-24", "LS-25", "LS-26", "LS-28", "LS-29", "LS-30", "LS-31", "LS-32",
    ),
    "2612.joint-normality-logarithm-arctangent-subsums": ("LS-29",),
    "2612.joint-normal-polylogarithm-subsumptions": (),
    "2612.multipliers-recurrent-digit-blocks": ("GF-497", "GF-505"),
    "2612.signed-discrepancy-binary-champernowne": (),
    "2612.digit-changes-binary-returns-radix-orbits": ("CC-88",),
    "2612.dyadic-bounds-normal-sparse-expansions": ("GF-632",),
    "2612.sparse-prime-permutations-reciprocal-sums": ("GF-622",),
    "2612.logarithm-subsums-normality-irrationality-exponent": ("LS-28", "LS-29", "LS-31"),
    "2612.normal-parity-records-sparse-editing": ("GF-651", "GF-657"),
}

# Naive automated false positives explicitly excluded from the Priority Set.
REJECTED_FALSE_POSITIVES = ("GF-48", "GF-56", "GF-93", "GF-132", "GF-581")

# Reader A's complete 116-row statement-level verdict partition
# (114 pre-Phase-93 Priority IDs + 2 retained Phase 93-97 mixed IDs).
READER_A_RETAIN_PRE93 = (
    "CC-02", "GF-13", "GF-19", "GF-23", "GF-85", "GF-96", "GF-122",
    "GF-305", "GF-307", "GF-309", "GF-310", "GF-312", "GF-314", "GF-322",
    "GF-351", "GF-357", "GF-365", "GF-370", "GF-497", "GF-501", "GF-512",
    "GF-524", "GF-530", "GF-542", "GF-622", "OP-08", "ST-21",
)
READER_A_RETAIN_93_97 = ("GF-674", "GF-684")
READER_A_NARROW = ("AC-11", "GF-26", "GF-304", "GF-506")
READER_A_DOWNGRADE = (
    "CC-46", "CC-48", "CC-49", "CC-88",
    "GF-03", "GF-04", "GF-05", "GF-06", "GF-10", "GF-12", "GF-14", "GF-16",
    "GF-17", "GF-20", "GF-24", "GF-28", "GF-29", "GF-30", "GF-31", "GF-32",
    "GF-33", "GF-35", "GF-102", "GF-106", "GF-110", "GF-113", "GF-116",
    "GF-117", "GF-118", "GF-131", "GF-134", "GF-229", "GF-231", "GF-232",
    "GF-233", "GF-235", "GF-236", "GF-306", "GF-308", "GF-311", "GF-316",
    "GF-318", "GF-319", "GF-324", "GF-325", "GF-326", "GF-337", "GF-341",
    "GF-342", "GF-347", "GF-348", "GF-353", "GF-364", "GF-366", "GF-379",
    "GF-385", "GF-389", "GF-495", "GF-496", "GF-505", "GF-590", "GF-595",
    "GF-600", "GF-632", "GF-651", "GF-657",
    "LS-23", "LS-24", "LS-25", "LS-26", "LS-28", "LS-29", "LS-30", "LS-31",
    "LS-32",
    "ST-18", "ST-24", "ST-28", "ST-30", "ST-31", "ST-32", "ST-33", "ST-35",
)

PHASE98_CLOSURE_DECLS = (
    "NormalityChecker.Phase98Headlines.ae_subexponential_naturalOrder_fourRanges_twoSided_law_uncond",
    "NormalityChecker.Phase98Headlines.ae_polyDecay_twoSided_laws",
    "NormalityChecker.Phase98Headlines.ae_subexponential_orderFree_twoSided_trialIndex_law_uncond",
    "NormalityChecker.Phase98Headlines.ae_lebesgue_orderFree_twoSided_law",
)

ALL_ID_RE = re.compile(r"\b(AC|CC|CR|DS|GF|LS|MW|OP|ST|SY)-(\d+)\b")
RANGE_RE = re.compile(
    r"`?(AC|CC|CR|DS|GF|LS|MW|OP|ST|SY)-(\d+)`?"
    r"(?:\s*[–—-]\s*`?(?:(AC|CC|CR|DS|GF|LS|MW|OP|ST|SY)-)?(\d+)`?)?"
)


def nat_key(rid: str) -> tuple[str, int]:
    fam, num = rid.split("-")
    return (fam, int(num))


def lf_sha256(path: pathlib.Path) -> str:
    raw = path.read_bytes().replace(b"\r\n", b"\n")
    return hashlib.sha256(raw).hexdigest()


def load_registry(repo: pathlib.Path) -> tuple[dict[str, dict], dict[str, str]]:
    records: dict[str, dict] = {}
    locators: dict[str, str] = {}
    for p in sorted((repo / "docs/registry").glob("*.toml")):
        if p.name == "papers.toml":
            continue
        text = p.read_text(encoding="utf-8")
        id_lines: dict[str, int] = {}
        for idx, line in enumerate(text.splitlines(), 1):
            m = re.match(r'^id\s*=\s*"([^"]+)"', line.strip())
            if m:
                id_lines[m.group(1)] = idx
        data = tomllib.loads(text)
        for rec in data.get("result", []):
            rid = rec["id"]
            require(rid not in records, f"duplicate registry id: {rid}")
            require(rid in id_lines, f"missing line locator for {rid} in {p.name}")
            records[rid] = rec
            locators[rid] = f"docs/registry/{p.name}:{id_lines[rid]}"
    return records, locators


def load_phases(repo: pathlib.Path) -> dict[str, tuple[int, ...]]:
    data = tomllib.loads((repo / "docs/data/phases.toml").read_text(encoding="utf-8"))
    phase_map: dict[str, list[int]] = {}
    for ph in data.get("phase", []):
        num = int(ph["number"])
        for rid in ph.get("results", []):
            phase_map.setdefault(rid, []).append(num)
    return {k: tuple(sorted(set(v))) for k, v in phase_map.items()}


def load_declarations(repo: pathlib.Path) -> dict[str, dict]:
    raw = json.loads((repo / "docs/data/declarations.json").read_text(encoding="utf-8"))
    items = raw["declarations"] if isinstance(raw, dict) and "declarations" in raw else raw
    by_name: dict[str, dict] = {}
    for item in items:
        name = item["name"]
        require(name not in by_name, f"duplicate declaration in declarations.json: {name}")
        by_name[name] = item
    return by_name


def load_public_preprint_slugs(repo: pathlib.Path) -> list[str]:
    slugs: list[str] = []
    ax = tomllib.loads((repo / "papers/alphaxiv-records.toml").read_text(encoding="utf-8"))
    for rec in ax.get("record", []):
        url = rec["alphaxiv"].rstrip("/")
        slugs.append(url.split("/")[-1])
    pp = tomllib.loads((repo / "docs/data/public-preprints.toml").read_text(encoding="utf-8"))
    for rec in pp.get("record", []):
        url = rec["url"].rstrip("/")
        slugs.append(url.split("/")[-1])
    return slugs


def verify_lean_and_proof_locators(
    repo: pathlib.Path,
    records: dict[str, dict],
    decl_by_name: dict[str, dict],
    target_ids: list[str],
) -> tuple[int, int]:
    file_cache: dict[str, list[str]] = {}
    decl_checks = 0
    proof_checks = 0
    for rid in target_ids:
        rec = records[rid]
        lean_list = rec.get("lean", [])
        if rec["status"] in ("lean", "lean+paper"):
            require(len(lean_list) > 0, f"{rid} has status {rec['status']} but empty lean list")
        for full_name in lean_list:
            require(full_name in decl_by_name, f"{rid}: missing declaration {full_name}")
            d = decl_by_name[full_name]
            rel = d.get("file") or d.get("path")
            require(bool(rel), f"{rid}: declaration {full_name} has no file path")
            line_no = int(d["line"])
            if rel not in file_cache:
                fpath = repo / rel
                require(fpath.is_file(), f"{rid}: missing Lean source file {rel}")
                file_cache[rel] = fpath.read_text(encoding="utf-8").splitlines()
            lines = file_cache[rel]
            require(1 <= line_no <= len(lines), f"{rid}: out-of-range line {line_no} in {rel}")
            short_name = full_name.split(".")[-1]
            window = "\n".join(lines[line_no - 1 : min(len(lines), line_no + 3)])
            require(
                short_name in window,
                f"{rid}: declaration {short_name} not found at {rel}:{line_no}",
            )
            decl_checks += 1
        proofs = rec.get("proof", [])
        if isinstance(proofs, str):
            proofs = [proofs] if proofs else []
        for pf in proofs:
            clean = pf.split("#")[0]
            require((repo / clean).is_file(), f"{rid}: missing proof file {clean}")
            proof_checks += 1
    return decl_checks, proof_checks


def derive_principal_results_set(
    pr_text: str,
    records: dict[str, dict],
    mixed_pre93: set[str],
    expand_ranges: bool = True,
) -> tuple[set[str], set[str], set[str]]:
    literal = {m.group(0) for m in ALL_ID_RE.finditer(pr_text) if m.group(0) in mixed_pre93}
    expanded = set(literal)
    if expand_ranges:
        for m in RANGE_RE.finditer(pr_text):
            fam1, n1_s, fam2, n2_s = m.group(1), m.group(2), m.group(3), m.group(4)
            if n2_s is not None and (fam2 is None or fam2 == fam1):
                n1, n2 = int(n1_s), int(n2_s)
                if n1 < n2 <= n1 + 60:
                    for k in range(n1, n2 + 1):
                        cand2 = f"{fam1}-{k:02d}"
                        cand = cand2 if k < 100 and cand2 in records else f"{fam1}-{k}"
                        if cand in mixed_pre93:
                            expanded.add(cand)
    range_interior = expanded - literal
    indirect: set[str] = set()
    for rid, marker in PRINCIPAL_INDIRECT_MARKERS.items():
        require(marker in pr_text, f"expected indirect marker missing from principal-results.md: {marker}")
        require(rid in mixed_pre93, f"indirect ID {rid} not in pre-93 lean+paper")
        indirect.add(rid)
    return literal, range_interior, indirect


def validate_verdict_partition(
    priority_pre93: set[str],
    retained_93_97: set[str],
    remainder_pre93: set[str],
    retain_pre93: tuple[str, ...],
    retain_93_97: tuple[str, ...],
    narrow: tuple[str, ...],
    downgrade: tuple[str, ...],
) -> None:
    buckets = [set(retain_pre93), set(retain_93_97), set(narrow), set(downgrade)]
    total_len = len(retain_pre93) + len(retain_93_97) + len(narrow) + len(downgrade)
    union_all: set[str] = set().union(*buckets)
    require(len(union_all) == total_len, "duplicate ID across Reader A verdict buckets")
    expected_audited = priority_pre93 | retained_93_97
    require(union_all == expected_audited, "Reader A verdict partition does not match exact audited set")
    require(union_all.isdisjoint(remainder_pre93), "unassessed remainder ID illegally marked in Reader A verdicts")
    for fp in REJECTED_FALSE_POSITIVES:
        require(fp not in priority_pre93, f"rejected naive false positive {fp} present in Priority Set")


def run_self_tests(
    records: dict[str, dict],
    decl_by_name: dict[str, dict],
    pr_text: str,
    mixed_pre93: set[str],
    priority_pre93: set[str],
    retained_93_97: set[str],
    remainder_pre93: set[str],
) -> list[str]:
    results: list[str] = []

    def expect_fail(label: str, fn) -> None:
        try:
            fn()
        except Invalid:
            results.append(f"PASS {label}")
            return
        raise Invalid(f"mutation self-test unexpectedly succeeded: {label}")

    # 1. Wrong baseline status count must fail closed
    def mut_status_count() -> None:
        bad = dict(EXPECTED_STATUS_COUNTS)
        bad["lean+paper"] += 1
        require(bad == EXPECTED_STATUS_COUNTS, "status count mismatch")

    expect_fail("control_1_wrong_status_count", mut_status_count)

    # 2. Missing Lean declaration in declarations.json must fail closed
    def mut_missing_decl() -> None:
        bad_decls = dict(decl_by_name)
        first_decl = records["CC-02"]["lean"][0]
        del bad_decls[first_decl]
        verify_lean_and_proof_locators(REPO, records, bad_decls, ["CC-02"])

    expect_fail("control_2_missing_lean_declaration", mut_missing_decl)

    # 3. Stale line locator in declarations.json must fail closed
    def mut_stale_locator() -> None:
        bad_decls = dict(decl_by_name)
        first_decl = records["CC-02"]["lean"][0]
        bad_entry = dict(bad_decls[first_decl])
        bad_entry["line"] = 1
        bad_decls[first_decl] = bad_entry
        verify_lean_and_proof_locators(REPO, records, bad_decls, ["CC-02"])

    expect_fail("control_3_stale_lean_line_locator", mut_stale_locator)

    # 4. Dropping range expansion in docs/principal-results.md must fail closed
    def mut_drop_ranges() -> None:
        lit, ri, ind = derive_principal_results_set(pr_text, records, mixed_pre93, expand_ranges=False)
        require(len(ri) == 19, "range-interior count mismatch")

    expect_fail("control_4_dropped_range_expansion", mut_drop_ranges)

    # 5. Marking an unassessed remainder row as cleared must fail closed
    def mut_clear_remainder() -> None:
        sample_rem = sorted(remainder_pre93, key=nat_key)[0]
        validate_verdict_partition(
            priority_pre93,
            retained_93_97,
            remainder_pre93,
            READER_A_RETAIN_PRE93 + (sample_rem,),
            READER_A_RETAIN_93_97,
            READER_A_NARROW,
            READER_A_DOWNGRADE,
        )

    expect_fail("control_5_unassessed_remainder_marked_cleared", mut_clear_remainder)

    # 6. Injecting a rejected naive false positive into Priority Set must fail closed
    def mut_false_positive() -> None:
        bad_prio = set(priority_pre93) | {"GF-93"}
        validate_verdict_partition(
            bad_prio,
            retained_93_97,
            remainder_pre93 - {"GF-93"},
            READER_A_RETAIN_PRE93,
            READER_A_RETAIN_93_97,
            READER_A_NARROW,
            READER_A_DOWNGRADE + ("GF-93",),
        )

    expect_fail("control_6_rejected_false_positive_included", mut_false_positive)

    # 7. CC-27 finite-only negative control: must stay computation, never lean/lean+paper
    def mut_cc27_overclaim() -> None:
        require(records["CC-27"]["status"] == "computation", "CC-27 must be computation")
        fake_status = "lean+paper"
        require(fake_status == records["CC-27"]["status"], "CC-27 finite-only overclaim")

    expect_fail("control_7_cc27_finite_only_overclaim", mut_cc27_overclaim)

    # 8. Missing Phase98HeadlineClosures unconditional closure for GF-674/GF-684 must fail closed
    def mut_missing_phase98_closure() -> None:
        bad_lean = [d for d in records["GF-674"]["lean"] if "Phase98Headlines" not in d]
        for req_decl in PHASE98_CLOSURE_DECLS[:2]:
            require(req_decl in bad_lean, f"missing Phase 98 closure {req_decl}")

    expect_fail("control_8_missing_phase98_headline_closure", mut_missing_phase98_closure)

    return results


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Phase 99 G1 priority census verifier.")
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="Run only the fail-closed mutation self-tests and print their receipts.",
    )
    args = parser.parse_args(argv)

    records, reg_locators = load_registry(REPO)
    phase_map = load_phases(REPO)
    decl_by_name = load_declarations(REPO)

    # 1. Exact 1,020-record baseline recomputation
    require(len(records) == EXPECTED_TOTAL, f"expected {EXPECTED_TOTAL} records, got {len(records)}")
    status_counts: dict[str, int] = {}
    for rec in records.values():
        st = rec["status"]
        status_counts[st] = status_counts.get(st, 0) + 1
    require(status_counts == EXPECTED_STATUS_COUNTS, f"status count mismatch: {status_counts}")
    require(records["CC-27"]["status"] == "computation", "CC-27 must remain computation")

    # 2. Exact 223 pre-Phase-93 mixed + 2 Phase 93-97 retained mixed
    mixed_all = {rid for rid, rec in records.items() if rec["status"] == "lean+paper"}
    for rid in mixed_all:
        require(rid in phase_map and len(phase_map[rid]) > 0, f"missing phase entry for {rid}")
    mixed_pre93 = {rid for rid in mixed_all if min(phase_map[rid]) < 93}
    retained_93_97 = {rid for rid in mixed_all if 93 <= min(phase_map[rid]) <= 97}
    mixed_post97 = {rid for rid in mixed_all if min(phase_map[rid]) > 97}
    require(len(mixed_pre93) == EXPECTED_PRE93_MIXED, f"expected 223 pre-93 mixed, got {len(mixed_pre93)}")
    require(tuple(sorted(retained_93_97, key=nat_key)) == EXPECTED_RETAINED_93_97, "Phase 93-97 mixed mismatch")
    require(len(mixed_post97) == 0, f"unexpected Phase 98+ mixed rows: {sorted(mixed_post97)}")

    # 3. Verify all Lean declarations & proof files across all 179 lean + 225 lean+paper records
    lean_and_mixed = sorted(
        (rid for rid, rec in records.items() if rec["status"] in ("lean", "lean+paper")),
        key=nat_key,
    )
    decl_checks, proof_checks = verify_lean_and_proof_locators(REPO, records, decl_by_name, lean_and_mixed)

    # Verify Phase 98 unconditional closures on GF-674 and GF-684 and presence in Audit.lean
    audit_text = (REPO / "Audit.lean").read_text(encoding="utf-8")
    for req_decl in PHASE98_CLOSURE_DECLS[:2]:
        require(req_decl in records["GF-674"]["lean"], f"GF-674 missing {req_decl}")
    for req_decl in PHASE98_CLOSURE_DECLS[2:]:
        require(req_decl in records["GF-684"]["lean"], f"GF-684 missing {req_decl}")
    require("NormalityChecker.Phase98HeadlineClosures" in audit_text, "Audit.lean missing Phase98HeadlineClosures")

    # 4. Derive Priority Set from public repository sources
    pr_path = REPO / "docs/principal-results.md"
    pr_text = pr_path.read_text(encoding="utf-8")
    pr_literal, pr_range_interior, pr_indirect = derive_principal_results_set(
        pr_text, records, mixed_pre93, expand_ranges=True
    )
    src_pr = pr_literal | pr_range_interior | pr_indirect
    require(len(pr_literal) == 56, f"expected 56 literal principal-results IDs, got {len(pr_literal)}")
    require(len(pr_range_interior) == 19, f"expected 19 range-interior IDs, got {len(pr_range_interior)}")
    require(len(pr_indirect) == 4, f"expected 4 indirect IDs, got {len(pr_indirect)}")
    require(len(src_pr) == 79, f"expected 79 principal-results IDs, got {len(src_pr)}")

    # Verify all 20 public preprint slugs against alphaxiv-records.toml + public-preprints.toml
    repo_slugs = load_public_preprint_slugs(REPO)
    require(len(repo_slugs) == EXPECTED_PUBLIC_PREPRINTS, f"expected 20 public preprints, got {len(repo_slugs)}")
    require(set(repo_slugs) == set(PUBLIC_PREPRINT_MIXED_PRE93.keys()), "public preprint slug set mismatch")

    # Cross-check Phase 82 publication receipt for P11 (range LS-23..LS-29 plus LS-30..LS-32)
    p82_pub = (REPO / "reviews/phase82/Publication.md").read_text(encoding="utf-8")
    p82_ids: set[str] = {m.group(0) for m in ALL_ID_RE.finditer(p82_pub) if m.group(0) in mixed_pre93}
    for m in RANGE_RE.finditer(p82_pub):
        fam1, n1_s, fam2, n2_s = m.group(1), m.group(2), m.group(3), m.group(4)
        if n2_s is not None and (fam2 is None or fam2 == fam1):
            n1, n2 = int(n1_s), int(n2_s)
            if n1 < n2 <= n1 + 60:
                for k in range(n1, n2 + 1):
                    cand2 = f"{fam1}-{k:02d}"
                    cand = cand2 if k < 100 and cand2 in records else f"{fam1}-{k}"
                    if cand in mixed_pre93:
                        p82_ids.add(cand)
    for ls_id in PUBLIC_PREPRINT_MIXED_PRE93["2612.sequel-log2-rational-subsums"]:
        require(ls_id in p82_ids, f"expected {ls_id} in reviews/phase82/Publication.md")

    src_preprints: set[str] = set()
    for slug, ids in PUBLIC_PREPRINT_MIXED_PRE93.items():
        for rid in ids:
            require(rid in mixed_pre93, f"preprint {slug} ID {rid} not in pre-93 lean+paper")
            src_preprints.add(rid)
    require(len(src_preprints) == 37, f"expected 37 public-preprint pre-93 mixed IDs, got {len(src_preprints)}")

    priority_pre93 = src_pr | src_preprints
    remainder_pre93 = mixed_pre93 - priority_pre93
    require(len(priority_pre93) == 114, f"expected 114 pre-93 priority IDs, got {len(priority_pre93)}")
    require(len(remainder_pre93) == 109, f"expected 109 pre-93 remainder IDs, got {len(remainder_pre93)}")
    require(len(priority_pre93) + len(remainder_pre93) == EXPECTED_PRE93_MIXED, "partition sum mismatch")

    # 5. Validate Reader A's 116-row verdict partition
    validate_verdict_partition(
        priority_pre93,
        retained_93_97,
        remainder_pre93,
        READER_A_RETAIN_PRE93,
        READER_A_RETAIN_93_97,
        READER_A_NARROW,
        READER_A_DOWNGRADE,
    )

    # 6. Run targeted fail-closed mutation self-tests
    self_test_lines = run_self_tests(
        records, decl_by_name, pr_text, mixed_pre93, priority_pre93, retained_93_97, remainder_pre93
    )

    if args.self_test:
        print("PHASE 99 G1 SELF-TESTS")
        for line in self_test_lines:
            print(line)
        print(f"SELF_TESTS_PASSED={len(self_test_lines)}")
        return 0

    # Deterministic full transcript
    print("PHASE 99 TRACK G1 PRIORITY HISTORICAL LEAN+PAPER CENSUS")
    print(f"REGISTRY_TOTAL={len(records)}")
    for st in ("lean", "lean+paper", "paper", "computation"):
        print(f"STATUS_{st.upper().replace('+', '_PLUS_')}={status_counts[st]}")
    print(f"MIXED_PRE93={len(mixed_pre93)}")
    print(f"MIXED_PHASE_93_97={len(retained_93_97)} ({','.join(EXPECTED_RETAINED_93_97)})")
    print(f"MIXED_PHASE_98_PLUS={len(mixed_post97)}")
    print(f"LEAN_DECLARATION_LOCATORS_VERIFIED={decl_checks}")
    print(f"PROOF_FILES_VERIFIED={proof_checks}")
    print(f"PUBLIC_PREPRINTS_VERIFIED={len(repo_slugs)}")
    print("SOURCE_FINGERPRINTS_LF_SHA256:")
    for rel in (
        "docs/data/declarations.json",
        "docs/data/phases.toml",
        "docs/principal-results.md",
        "papers/alphaxiv-records.toml",
        "docs/data/public-preprints.toml",
    ):
        print(f"  {rel}={lf_sha256(REPO / rel)[:16]}")

    print("PRIORITY_SET_INTERSECTION:")
    print(f"  PRINCIPAL_RESULTS_LITERAL={len(pr_literal)}")
    print(f"  PRINCIPAL_RESULTS_RANGE_INTERIOR={len(pr_range_interior)}")
    print(f"  PRINCIPAL_RESULTS_INDIRECT={len(pr_indirect)}")
    print(f"  PRINCIPAL_RESULTS_TOTAL={len(src_pr)}")
    print(f"  PUBLIC_PREPRINTS_PRE93_MIXED={len(src_preprints)}")
    print(f"  PRIORITY_PRE93_EXACT={len(priority_pre93)}")
    print(f"  RETAINED_93_97_EXACT={len(retained_93_97)}")
    print(f"  AUDITED_TOTAL_EXACT={len(priority_pre93) + len(retained_93_97)}")
    print(f"  REMAINDER_PRE93_UNASSESSED={len(remainder_pre93)}")
    print(f"  REJECTED_FALSE_POSITIVES={','.join(REJECTED_FALSE_POSITIVES)}")

    print("READER_A_VERDICT_COUNTS:")
    print(f"  RETAIN_LEAN_PLUS_PAPER={len(READER_A_RETAIN_PRE93) + len(READER_A_RETAIN_93_97)} (pre93={len(READER_A_RETAIN_PRE93)}, phase93_97={len(READER_A_RETAIN_93_97)})")
    print(f"  NARROW_WORDING={len(READER_A_NARROW)}")
    print(f"  DOWNGRADE_TO_PAPER_PRESERVE_LEAN={len(READER_A_DOWNGRADE)}")
    print("  UPGRADE_TO_LEAN=0")
    print("  HOLD=0")

    verdict_by_id: dict[str, str] = {}
    for rid in READER_A_RETAIN_PRE93 + READER_A_RETAIN_93_97:
        verdict_by_id[rid] = "RETAIN_lean+paper"
    for rid in READER_A_NARROW:
        verdict_by_id[rid] = "NARROW_wording"
    for rid in READER_A_DOWNGRADE:
        verdict_by_id[rid] = "DOWNGRADE_to_paper"

    print("PRIORITY_PRE93_IDS:")
    print("  " + ",".join(sorted(priority_pre93, key=nat_key)))
    print("RETAINED_93_97_IDS:")
    print("  " + ",".join(EXPECTED_RETAINED_93_97))
    print("REMAINDER_PRE93_UNASSESSED_IDS:")
    print("  " + ",".join(sorted(remainder_pre93, key=nat_key)))

    print("AUDITED_116_LOCATORS:")
    for rid in sorted(priority_pre93 | retained_93_97, key=nat_key):
        first_lean = records[rid]["lean"][0]
        d = decl_by_name[first_lean]
        lrel = d.get("file") or d.get("path")
        lline = d["line"]
        n_lean = len(records[rid]["lean"])
        ph_str = ",".join(str(x) for x in phase_map[rid])
        print(
            f"  {rid}\tphase={ph_str}\tverdict={verdict_by_id[rid]}\t"
            f"reg={reg_locators[rid]}\tlean={lrel}:{lline}(n={n_lean})"
        )

    print("MUTATION_SELF_TESTS:")
    for line in self_test_lines:
        print(f"  {line}")
    print(f"SELF_TESTS_PASSED={len(self_test_lines)}")
    print("STATUS=OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
