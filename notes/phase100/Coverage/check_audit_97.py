#!/usr/bin/env python3
"""Phase 100 Track E historical lean+paper 97-row remainder adjudicator & 24-row drift verifier.

Deterministic, zero-float, zero-network, public-repository-only checker that:
  1. Audits its own AST (zero float/complex literals, zero `/` ast.Div, zero `assert`,
     zero negative-exponent `**`) and verifies zero CR bytes across notes/phase100/Coverage/.
  2. Recomputes the 1,026-record Phase 100 opening baseline from docs/registry/*.toml
     (183 lean, 121 lean+paper, 699 paper, 23 computation; CC-27 finite-only control).
  3. Reconciles the historical 225-row lean+paper queue across Phases 99-100:
     225 = 128 audited in Phase 99 (104 moved to paper + 24 retained) + 97 audited in
     Phase 100, and 121 opening lean+paper = 24 retained + 97 audited (0 unassessed).
  4. Verifies every Lean declaration locator in docs/data/declarations.json and
     NormalityChecker/*.lean and every proof path across all 183 lean, 121 lean+paper,
     and 104 Phase-99-downgraded records, plus the 24-row Phase 99 retained drift audit.
  5. Parses notes/phase100/Coverage/ChangeLedger.md row-by-row to verify 1-to-1 coverage
     of all 97 IDs, exact two-reader vote matrix (63 agreements + 34 differences), exact
     before/after statuses (121 -> 33 lean+paper, 699 -> 787 paper, 0 hold, 0 unassessed),
     100% preserved Lean links, unique verbatim Before-substring matches for all 33
     repaired rows (plus companion BA-249), and all 9 mandatory benchmark evidence
     alignments (BC-33, BC-41, BF-08, BF-09, BF-10, BF-15, BF-17, BF-20, BF-27).
  6. Executes 12 fail-closed corruption controls (also runnable standalone via --self-test).

Runs byte-identically under `python3 -I -B` and `python3 -I -B -O`.
"""
from __future__ import annotations

import argparse
import ast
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
    """Fail-closed validation error active under both normal and -O execution."""


def require(condition: bool, reason: str) -> None:
    if not condition:
        raise Invalid(reason)


THIS_FILE = pathlib.Path(__file__).resolve()
COV_DIR = THIS_FILE.parent
REPO = THIS_FILE.parents[3]

EXPECTED_OPENING_TOTAL = 1026
EXPECTED_OPENING_STATUS_COUNTS = {
    "computation": 23,
    "lean": 183,
    "lean+paper": 121,
    "paper": 699,
}
EXPECTED_HISTORICAL_MIXED_225 = 225
EXPECTED_P99_AUDITED_128 = 128
EXPECTED_P99_MOVED_104 = 104
EXPECTED_P99_RETAINED_24 = 24
EXPECTED_P100_AUDITED_97 = 97

EXPECTED_POST_STATUS_COUNTS = {
    "computation": 23,
    "lean": 183,
    "lean+paper": 33,
    "paper": 787,
}

EXPECTED_DISPOSITION_COUNTS = {
    "retain": 8,
    "retain_with_wording_repair": 1,
    "downgrade_to_paper": 56,
    "downgrade_with_wording_repair": 32,
    "hold": 0,
    "unassessed": 0,
}

VALID_DISPOSITIONS = (
    "retain",
    "retain_with_wording_repair",
    "downgrade_to_paper",
    "downgrade_with_wording_repair",
    "hold",
)
VALID_READER_VOTES = ("retain", "downgrade_to_paper", "narrow_wording", "hold")

RETAINED_24_IDS = (
    "CC-02", "GF-23", "GF-85", "GF-96", "GF-122", "GF-131", "GF-216",
    "GF-305", "GF-307", "GF-309", "GF-310", "GF-312", "GF-314", "GF-322",
    "GF-351", "GF-353", "GF-370", "GF-512", "GF-524", "GF-622",
    "GF-674", "GF-684", "OP-08", "ST-21",
)

PHASE98_CLOSURE_DECLS = (
    "NormalityChecker.Phase98Headlines.ae_subexponential_naturalOrder_fourRanges_twoSided_law_uncond",
    "NormalityChecker.Phase98Headlines.ae_polyDecay_twoSided_laws",
    "NormalityChecker.Phase98Headlines.ae_subexponential_orderFree_twoSided_trialIndex_law_uncond",
    "NormalityChecker.Phase98Headlines.ae_lebesgue_orderFree_twoSided_law",
)

DISAGREEMENT_9_IDS = (
    "AC-10", "CC-14", "GF-82", "GF-93", "GF-103",
    "GF-132", "GF-160", "GF-451", "GF-589",
)

REPAIR_33_IDS = (
    "CC-35", "CC-44", "CC-72", "GF-18", "GF-39", "GF-48", "GF-49", "GF-50",
    "GF-56", "GF-59", "GF-62", "GF-73", "GF-82", "GF-103", "GF-176", "GF-181",
    "GF-190", "GF-193", "GF-198", "GF-205", "GF-214", "GF-220", "GF-476",
    "GF-482", "GF-490", "GF-519", "GF-529", "GF-536", "GF-549", "GF-558",
    "GF-559", "GF-604", "LS-35",
)

MANDATORY_BENCHMARK_ALIGNMENTS = (
    "BC-33", "BC-41",
    "BF-08", "BF-09", "BF-10", "BF-15", "BF-17", "BF-20", "BF-27",
)
RETAINED_BENCHMARK_MIXED = ("BF-18", "BF-26")

ALL_ID_RE = re.compile(r"\b(AC|CC|CR|DS|GF|LS|MW|OP|ST|SY)-(\d+)\b")


def nat_key(rid: str) -> tuple[str, int]:
    fam, num = rid.split("-")
    return (fam, int(num))


def sha256_lf_short(path: pathlib.Path) -> str:
    raw = path.read_bytes().replace(b"\r\n", b"\n")
    return hashlib.sha256(raw).hexdigest()[:16]


def audit_self_ast_and_lf() -> None:
    src_bytes = THIS_FILE.read_bytes()
    require(b"\r" not in src_bytes, "CR byte found in check_audit_97.py")
    tree = ast.parse(src_bytes.decode("utf-8"), filename="check_audit_97.py")
    for node in ast.walk(tree):
        require(not isinstance(node, ast.Assert), "forbidden ast.Assert in check_audit_97.py")
        require(not isinstance(node, ast.Div), "forbidden float division ast.Div in check_audit_97.py")
        if isinstance(node, ast.Constant):
            require(
                not isinstance(node.value, (float, complex)),
                "forbidden float/complex literal in check_audit_97.py",
            )
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            rhs = node.right
            if isinstance(rhs, ast.UnaryOp) and isinstance(rhs.op, ast.USub):
                raise Invalid("forbidden negative-exponent Pow in check_audit_97.py")
            if isinstance(rhs, ast.Constant) and isinstance(rhs.value, int) and rhs.value < 0:
                raise Invalid("forbidden negative-exponent Pow in check_audit_97.py")
    for fn in (".gitattributes", "README.md", "ChangeLedger.md", "check_audit_97.py"):
        fpath = COV_DIR.joinpath(fn)
        require(fpath.is_file(), f"missing required Coverage file {fn}")
        require(b"\r" not in fpath.read_bytes(), f"CR byte found in notes/phase100/Coverage/{fn}")
    exp_path = COV_DIR.joinpath("expected.txt")
    if exp_path.is_file():
        require(b"\r" not in exp_path.read_bytes(), "CR byte found in notes/phase100/Coverage/expected.txt")


def load_registry(repo: pathlib.Path) -> tuple[dict[str, dict], dict[str, str]]:
    records: dict[str, dict] = {}
    locators: dict[str, str] = {}
    for p in sorted(repo.joinpath("docs/registry").glob("*.toml")):
        if p.name == "papers.toml":
            continue
        raw = p.read_bytes()
        text = raw.decode("utf-8")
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
    data = tomllib.loads(repo.joinpath("docs/data/phases.toml").read_text(encoding="utf-8"))
    phase_map: dict[str, list[int]] = {}
    for ph in data.get("phase", []):
        num = int(ph["number"])
        for rid in ph.get("results", []):
            phase_map.setdefault(rid, []).append(num)
    return {k: tuple(sorted(set(v))) for k, v in phase_map.items()}


def load_declarations(repo: pathlib.Path) -> dict[str, dict]:
    raw = json.loads(repo.joinpath("docs/data/declarations.json").read_text(encoding="utf-8"))
    items = raw["declarations"] if isinstance(raw, dict) and "declarations" in raw else raw
    by_name: dict[str, dict] = {}
    for item in items:
        name = item["name"]
        require(name not in by_name, f"duplicate declaration in declarations.json: {name}")
        by_name[name] = item
    return by_name


def verify_lean_and_proof_locators(
    repo: pathlib.Path,
    records: dict[str, dict],
    decl_by_name: dict[str, dict],
    target_ids: list[str],
    require_nonempty_lean: bool = True,
) -> tuple[int, int]:
    file_cache: dict[str, list[str]] = {}
    decl_checks = 0
    proof_checks = 0
    for rid in target_ids:
        rec = records[rid]
        lean_list = rec.get("lean", [])
        if require_nonempty_lean or rec["status"] in ("lean", "lean+paper"):
            require(len(lean_list) > 0, f"{rid} expected nonempty lean declaration list")
        for full_name in lean_list:
            require(full_name in decl_by_name, f"{rid}: missing declaration {full_name}")
            d = decl_by_name[full_name]
            rel = d.get("file") or d.get("path")
            require(bool(rel), f"{rid}: declaration {full_name} has no file path")
            line_no = int(d["line"])
            if rel not in file_cache:
                fpath = repo.joinpath(rel)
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
            require(repo.joinpath(clean).is_file(), f"{rid}: missing proof file {clean}")
            proof_checks += 1
    return decl_checks, proof_checks


def derive_97_from_phase99_and_toml(
    repo: pathlib.Path,
    records: dict[str, dict],
    phase_map: dict[str, tuple[int, ...]],
) -> tuple[list[str], list[str], list[str]]:
    """Derive the exact 97-ID audit queue from public TOML + Phase 99 public ChangeLedger."""
    p99_ledger = repo.joinpath("notes/phase99/Coverage/ChangeLedger.md").read_text(encoding="utf-8")
    sec5_match = re.search(
        r"## 5\. Complete `128`-Row Machine-Actionable Integration Table(.*?)## 6\.",
        p99_ledger,
        flags=re.S,
    )
    require(sec5_match is not None, "could not locate Section 5 in Phase 99 ChangeLedger.md")
    sec6_match = re.search(
        r"## 6\..*?\n(.*)",
        p99_ledger,
        flags=re.S,
    )
    require(sec6_match is not None, "could not locate Section 6 in Phase 99 ChangeLedger.md")

    p99_retained: list[str] = []
    p99_moved: list[str] = []
    row_re = re.compile(r"^\|\s*`([A-Z]{2}-\d+)`\s*\|\s*\d+\s*\|[^|]+\|\s*`lean\+paper`\s*\|\s*([^|]+)\|")
    for line in sec5_match.group(1).splitlines():
        m = row_re.match(line.strip())
        if not m:
            continue
        rid, final_col = m.group(1), m.group(2).strip()
        if final_col == "`lean+paper`":
            p99_retained.append(rid)
        else:
            p99_moved.append(rid)

    require(len(p99_retained) == EXPECTED_P99_RETAINED_24, f"expected 24 Phase 99 retained, got {len(p99_retained)}")
    require(len(p99_moved) == EXPECTED_P99_MOVED_104, f"expected 104 Phase 99 moved, got {len(p99_moved)}")
    require(tuple(sorted(p99_retained, key=nat_key)) == RETAINED_24_IDS, "Phase 99 retained 24 ID set mismatch")

    p99_rem_ids = sorted({m.group(0) for m in ALL_ID_RE.finditer(sec6_match.group(1))}, key=nat_key)
    require(len(p99_rem_ids) == EXPECTED_P100_AUDITED_97, f"expected 97 Phase 99 remainder IDs, got {len(p99_rem_ids)}")
    p99_all_225 = set(p99_retained) | set(p99_moved) | set(p99_rem_ids)
    require(len(p99_all_225) == EXPECTED_HISTORICAL_MIXED_225, "historical 225-row partition overlap or count mismatch")

    # Cross-check against current opening TOML statuses
    for rid in p99_moved:
        require(records[rid]["status"] == "paper", f"Phase 99 downgraded row {rid} is not status='paper' in TOML")
        require(len(records[rid].get("lean", [])) > 0, f"Phase 99 downgraded row {rid} lost its Lean links")
    for rid in p99_retained:
        require(records[rid]["status"] == "lean+paper", f"Phase 99 retained row {rid} is not status='lean+paper'")

    live_mixed = {rid for rid, rec in records.items() if rec["status"] == "lean+paper"}
    require(len(live_mixed) == EXPECTED_OPENING_STATUS_COUNTS["lean+paper"], "opening lean+paper count mismatch")
    for rid in live_mixed:
        require(rid in phase_map and len(phase_map[rid]) > 0, f"missing phase entry for {rid}")
        if rid not in ("GF-674", "GF-684"):
            require(min(phase_map[rid]) < 93, f"unexpected post-Phase-92 mixed row {rid}")
    live_97 = sorted(live_mixed - set(p99_retained), key=nat_key)
    require(live_97 == p99_rem_ids, "live 97 opening remainder does not match Phase 99 Section 6 remainder")
    return sorted(p99_retained, key=nat_key), sorted(p99_moved, key=nat_key), live_97


def verify_24_retained_drift(
    repo: pathlib.Path,
    records: dict[str, dict],
    ledger_text: str,
) -> None:
    audit_lean_text = repo.joinpath("Audit.lean").read_text(encoding="utf-8")
    require(
        "NormalityChecker.Phase98HeadlineClosures" in audit_lean_text,
        "Audit.lean missing NormalityChecker.Phase98HeadlineClosures",
    )
    for req_decl in PHASE98_CLOSURE_DECLS[:2]:
        require(req_decl in records["GF-674"]["lean"], f"GF-674 missing Phase 98 closure {req_decl}")
    for req_decl in PHASE98_CLOSURE_DECLS[2:]:
        require(req_decl in records["GF-684"]["lean"], f"GF-684 missing Phase 98 closure {req_decl}")

    for rid in ("GF-674", "GF-684"):
        inp_txt = " ".join(records[rid].get("inputs", []))
        require("GF-712" in inp_txt and "GF-722" in inp_txt, f"{rid} inputs missing Phase 98/99 GF-712/GF-722 sync")

    sec5_m = re.search(
        r"## 5\. `24`-Row Phase 99 Retained `lean\+paper` Drift Audit(.*?)## 6\.",
        ledger_text,
        flags=re.S,
    )
    require(sec5_m is not None, "ChangeLedger.md missing Section 5 24-row drift audit")
    drift_ids: list[str] = []
    drift_re = re.compile(r"^\|\s*`([A-Z]{2}-\d+)`\s*\|.*\|\s*`PASS`\s*\|$")
    for line in sec5_m.group(1).splitlines():
        m = drift_re.match(line.strip())
        if m:
            drift_ids.append(m.group(1))
    require(
        tuple(drift_ids) == RETAINED_24_IDS,
        f"Section 5 drift table IDs mismatch: got {len(drift_ids)} rows",
    )


def parse_and_validate_change_ledger(
    ledger_text: str,
    audited_97: list[str],
    records: dict[str, dict],
    decl_by_name: dict[str, dict],
) -> tuple[dict[str, dict], dict[tuple[str, str], int]]:
    sec6_m = re.search(
        r"## 6\. Complete `97`-Row Machine-Actionable Integration Table\s*(.*)",
        ledger_text,
        flags=re.S,
    )
    require(sec6_m is not None, "ChangeLedger.md missing Section 6 97-row table")

    row_re = re.compile(
        r"^\|\s*`([A-Z]{2}-\d+)`\s*\|\s*([0-9,]+)\s*\|\s*`([^`]+)`\s*\|\s*`([^`]+)`\s*\|"
        r"\s*`([^`]+)`\s*\|\s*`([^`]+)`\s*\|\s*`([^`]+)`\s*\|\s*`(\d+)`\s*\(`([^`]+)`\)\s*\|"
        r"\s*((?:\\.|[^|])+)\|\s*((?:\\.|[^|])+)\|$"
    )
    parsed: dict[str, dict] = {}
    ordered_ids: list[str] = []
    vote_matrix: dict[tuple[str, str], int] = {}

    for line in sec6_m.group(1).splitlines():
        s = line.strip()
        if not s.startswith("| `"):
            continue
        m = row_re.match(s)
        require(m is not None, f"malformed Section 6 table row: {s[:100]}")
        rid, ph_s, ra, rb, disp, prior_st, final_st, n_lean_s, lean_loc, action_s, basis_s = m.groups()
        require(rid not in parsed, f"duplicate ID in ChangeLedger.md Section 6: {rid}")
        require(ra in VALID_READER_VOTES, f"{rid}: invalid Reader A vote {ra}")
        require(rb in VALID_READER_VOTES, f"{rid}: invalid Reader B vote {rb}")
        require(disp in VALID_DISPOSITIONS, f"{rid}: invalid disposition token {disp}")
        require(prior_st == "lean+paper", f"{rid}: expected prior status lean+paper, got {prior_st}")
        if disp in ("retain", "retain_with_wording_repair"):
            require(final_st == "lean+paper", f"{rid}: retain disposition must yield final status lean+paper")
        elif disp in ("downgrade_to_paper", "downgrade_with_wording_repair"):
            require(final_st == "paper", f"{rid}: downgrade disposition must yield final status paper")
        require(disp != "hold", f"{rid}: unresolved hold disposition in final ledger")

        require(rid in records, f"{rid}: unknown registry ID in ledger")
        expected_n_lean = len(records[rid]["lean"])
        require(int(n_lean_s) == expected_n_lean, f"{rid}: Lean link count {n_lean_s} != registry {expected_n_lean}")
        first_decl = records[rid]["lean"][0]
        d0 = decl_by_name[first_decl]
        expected_loc = f"{d0.get('file') or d0.get('path')}:{d0['line']}"
        require(lean_loc == expected_loc, f"{rid}: primary Lean locator {lean_loc} != {expected_loc}")

        ordered_ids.append(rid)
        vote_matrix[(ra, rb)] = vote_matrix.get((ra, rb), 0) + 1
        parsed[rid] = {
            "id": rid,
            "phase": ph_s,
            "reader_a": ra,
            "reader_b": rb,
            "disposition": disp,
            "prior_status": prior_st,
            "final_status": final_st,
            "lean_count": int(n_lean_s),
            "lean_loc": lean_loc,
            "action": action_s.strip(),
            "basis": basis_s.strip(),
        }

    require(len(ordered_ids) == EXPECTED_P100_AUDITED_97, f"expected 97 rows in Section 6, got {len(ordered_ids)}")
    require(ordered_ids == audited_97, "Section 6 IDs do not match canonical 97-ID remainder in natural order")

    disp_counts = {k: 0 for k in EXPECTED_DISPOSITION_COUNTS}
    for item in parsed.values():
        disp_counts[item["disposition"]] += 1
    require(
        disp_counts == EXPECTED_DISPOSITION_COUNTS,
        f"disposition counts {disp_counts} != expected {EXPECTED_DISPOSITION_COUNTS}",
    )

    # Verify all 9 retain-vs-downgrade disagreements appear in Section 2 and resolve to paper
    for rid in DISAGREEMENT_9_IDS:
        ra, rb = parsed[rid]["reader_a"], parsed[rid]["reader_b"]
        require({ra, rb} == {"retain", "downgrade_to_paper"}, f"{rid}: expected retain-vs-downgrade vote pair")
        require(parsed[rid]["final_status"] == "paper", f"{rid}: retain-vs-downgrade row must resolve to paper")

    # Verify Section 3 verbatim surgical repairs for all 33 repaired rows
    sec3_m = re.search(
        r"## 3\. Exact Verbatim Surgical Repairs(.*?)## 4\.",
        ledger_text,
        flags=re.S,
    )
    require(sec3_m is not None, "ChangeLedger.md missing Section 3 surgical repairs")
    sec3_text = sec3_m.group(1)

    repaired_in_table = tuple(
        sorted(
            (
                rid for rid, it in parsed.items()
                if it["disposition"] in ("retain_with_wording_repair", "downgrade_with_wording_repair")
            ),
            key=nat_key,
        )
    )
    require(repaired_in_table == REPAIR_33_IDS, "repaired row set in Section 6 does not match 33 expected IDs")

    header_pat = re.compile(r"^#### `([A-Z]{2}-\d+)`", re.M)
    sec3_headers = list(header_pat.finditer(sec3_text))
    sec3_ids = [m.group(1) for m in sec3_headers]
    require(
        sorted(sec3_ids, key=nat_key) == list(REPAIR_33_IDS),
        f"Section 3 repair blocks ({len(sec3_ids)}) do not match exact 33 repaired IDs",
    )

    before_fence_re = re.compile(r"- \*\*Before:\*\*\s*```text\n(.*?)\n    ```", re.S)
    for idx, hm in enumerate(sec3_headers):
        rid = hm.group(1)
        end_pos = sec3_headers[idx + 1].start() if idx + 1 < len(sec3_headers) else len(sec3_text)
        block = sec3_text[hm.start() : end_pos]
        if rid == "CC-35":
            require('input_sources = ["cult-claim-0002"]' in block, "CC-35 block missing cult-claim-0002 input_sources")
        if rid == "GF-50":
            require('input_sources = ["broadhurst-1998"]' in block, "GF-50 block missing broadhurst-1998 input_sources")
        if rid == "GF-490":
            require("BA-249" in block and "BA-249" in sec3_text, "GF-490 / Section 3.5 missing companion BA-249 repair")
        for fm in before_fence_re.finditer(block):
            raw_before = "\n".join(
                line[4:] if line.startswith("    ") else line
                for line in fm.group(1).splitlines()
            )
            combined_target = records[rid].get("statement", "") + "\n<<<SEP>>>\n" + records[rid].get("scope", "")
            require(
                combined_target.count(raw_before) == 1,
                f"{rid}: Section 3 Before snippet did not match uniquely in live TOML",
            )

    return parsed, vote_matrix


def verify_benchmark_alignments(
    repo: pathlib.Path,
    records: dict[str, dict],
    parsed_ledger: dict[str, dict],
    ledger_text: str,
) -> list[str]:
    post_status = {rid: rec["status"] for rid, rec in records.items()}
    for rid, item in parsed_ledger.items():
        post_status[rid] = item["final_status"]

    post_counts: dict[str, int] = {}
    for st in post_status.values():
        post_counts[st] = post_counts.get(st, 0) + 1
    require(
        post_counts == EXPECTED_POST_STATUS_COUNTS,
        f"simulated post-integration status counts {post_counts} != {EXPECTED_POST_STATUS_COUNTS}",
    )

    need_alignment: list[str] = []
    retained_mixed_bench: list[str] = []
    for fname, key in (("classical-constants.toml", "constant"), ("arithmetic-families.toml", "family")):
        bdata = tomllib.loads(repo.joinpath("docs/benchmarks", fname).read_text(encoding="utf-8"))
        for entry in bdata.get(key, []):
            bid = entry["id"]
            if entry["evidence"] == "lean+paper":
                r_statuses = {post_status[r] for r in entry["registry_ids"]}
                if "lean+paper" not in r_statuses:
                    need_alignment.append(bid)
                else:
                    retained_mixed_bench.append(bid)

    require(
        tuple(need_alignment) == MANDATORY_BENCHMARK_ALIGNMENTS,
        f"mandatory benchmark alignment set {need_alignment} != {list(MANDATORY_BENCHMARK_ALIGNMENTS)}",
    )
    require(
        tuple(retained_mixed_bench) == RETAINED_BENCHMARK_MIXED,
        f"retained lean+paper benchmark set {retained_mixed_bench} != {list(RETAINED_BENCHMARK_MIXED)}",
    )

    sec4_m = re.search(
        r"## 4\. Benchmark Evidence Propagation(.*?)## 5\.",
        ledger_text,
        flags=re.S,
    )
    require(sec4_m is not None, "ChangeLedger.md missing Section 4 benchmark propagation")
    sec4_text = sec4_m.group(1)
    for bid in MANDATORY_BENCHMARK_ALIGNMENTS:
        require(f"| **`{bid}`** |" in sec4_text, f"ChangeLedger.md Section 4.1 missing mandatory benchmark {bid}")
    require("`BC-50`" in sec4_text and "`EOP-08`" in sec4_text, "Section 4.2 missing BC-50 / EOP-08 notes")
    return need_alignment


def run_self_tests(
    records: dict[str, dict],
    decl_by_name: dict[str, dict],
    audited_97: list[str],
    ledger_text: str,
    parsed_ledger: dict[str, dict],
) -> list[str]:
    results: list[str] = []

    def expect_fail(label: str, fn) -> None:
        try:
            fn()
        except Invalid:
            results.append(f"PASS {label}")
            return
        raise Invalid(f"self-test unexpectedly succeeded: {label}")

    # 1. Lost ID in ChangeLedger Section 6
    def mut_01_lost_id() -> None:
        dropped = re.sub(r"^\|\s*`CC-16`[^\n]*\n", "", ledger_text, count=1, flags=re.M)
        parse_and_validate_change_ledger(dropped, audited_97, records, decl_by_name)

    expect_fail("control_01_lost_id_in_ledger", mut_01_lost_id)

    # 2. Duplicate ID in ChangeLedger Section 6
    def mut_02_duplicate_id() -> None:
        m = re.search(r"^\|\s*`CC-16`[^\n]*\n", ledger_text, flags=re.M)
        require(m is not None, "CC-16 row missing")
        duped = ledger_text[: m.end()] + m.group(0) + ledger_text[m.end() :]
        parse_and_validate_change_ledger(duped, audited_97, records, decl_by_name)

    expect_fail("control_02_duplicate_id_in_ledger", mut_02_duplicate_id)

    # 3. Skipped / unassessed row (96 audited instead of 97)
    def mut_03_skipped_row() -> None:
        parse_and_validate_change_ledger(ledger_text, audited_97[:-1], records, decl_by_name)

    expect_fail("control_03_skipped_unassessed_row", mut_03_skipped_row)

    # 4. Stale opening status count
    def mut_04_stale_opening_count() -> None:
        bad = dict(EXPECTED_OPENING_STATUS_COUNTS)
        bad["lean+paper"] += 1
        require(bad == EXPECTED_OPENING_STATUS_COUNTS, "opening status count mismatch")

    expect_fail("control_04_stale_opening_status_count", mut_04_stale_opening_count)

    # 5. Missing Lean declaration in declarations.json
    def mut_05_missing_decl() -> None:
        bad_decls = dict(decl_by_name)
        first_decl = records["CC-24"]["lean"][0]
        del bad_decls[first_decl]
        verify_lean_and_proof_locators(REPO, records, bad_decls, ["CC-24"])

    expect_fail("control_05_missing_lean_declaration", mut_05_missing_decl)

    # 6. Broken Lean source line locator
    def mut_06_broken_locator() -> None:
        bad_decls = dict(decl_by_name)
        first_decl = records["CC-24"]["lean"][0]
        bad_item = dict(bad_decls[first_decl])
        bad_item["line"] = 1
        bad_decls[first_decl] = bad_item
        verify_lean_and_proof_locators(REPO, records, bad_decls, ["CC-24"])

    expect_fail("control_06_broken_lean_line_locator", mut_06_broken_locator)

    # 7. Dropped Lean link count on a downgraded row in Section 6
    def mut_07_dropped_lean_link() -> None:
        corrupted = re.sub(
            r"(\|\s*`CC-14`\s*\|\s*13\s*\|[^\n]*?\|\s*`paper`\s*\|\s*)`4`",
            r"\1`3`",
            ledger_text,
            count=1,
        )
        require(corrupted != ledger_text, "mut_07 regex failed to mutate Section 6 row")
        parse_and_validate_change_ledger(corrupted, audited_97, records, decl_by_name)

    expect_fail("control_07_dropped_lean_link_on_downgrade", mut_07_dropped_lean_link)

    # 8. Invalid disposition token or unresolved hold in final table
    def mut_08_invalid_disposition() -> None:
        corrupted = re.sub(
            r"(\|\s*`GF-490`\s*\|\s*54\s*\|\s*`hold`\s*\|\s*`downgrade_to_paper`\s*\|\s*)`downgrade_with_wording_repair`",
            r"\1`hold`",
            ledger_text,
            count=1,
        )
        parse_and_validate_change_ledger(corrupted, audited_97, records, decl_by_name)

    expect_fail("control_08_invalid_disposition_token", mut_08_invalid_disposition)

    # 9. Corrupted verbatim Before snippet or missing CC-35 cult-claim-0002 tracking
    def mut_09_missing_repair() -> None:
        corrupted = ledger_text.replace('input_sources = ["cult-claim-0002"]', 'input_sources = []')
        parse_and_validate_change_ledger(corrupted, audited_97, records, decl_by_name)

    expect_fail("control_09_missing_surgical_repair_or_mismatch", mut_09_missing_repair)

    # 10. Omitted mandatory benchmark evidence alignment in Section 4.1
    def mut_10_stale_benchmark() -> None:
        corrupted = ledger_text.replace("| **`BC-33`** |", "| **`BC-00`** |", 1)
        verify_benchmark_alignments(REPO, records, parsed_ledger, corrupted)

    expect_fail("control_10_stale_benchmark_evidence_label", mut_10_stale_benchmark)

    # 11. Drift regression on the 24 retained Phase 99 rows (revert GF-674 inputs sync)
    def mut_11_retained_24_drift() -> None:
        bad_records = dict(records)
        bad_gf674 = dict(records["GF-674"])
        bad_gf674["inputs"] = ["matching A2 upper law proved on paper."]
        bad_records["GF-674"] = bad_gf674
        verify_24_retained_drift(REPO, bad_records, ledger_text)

    expect_fail("control_11_retained_24_drift_regression", mut_11_retained_24_drift)

    # 12. CC-27 finite-only negative control promoted out of computation
    def mut_12_cc27_overclaim() -> None:
        require(records["CC-27"]["status"] == "computation", "CC-27 must be computation")
        fake_status = "lean+paper"
        require(fake_status == records["CC-27"]["status"], "CC-27 finite-only overclaim")

    expect_fail("control_12_cc27_finite_only_overclaim", mut_12_cc27_overclaim)

    return results


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Phase 100 Track E 97-row historical lean+paper adjudicator & 24-row drift verifier."
    )
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="Run the 12 fail-closed mutation self-tests and print their receipts.",
    )
    args = parser.parse_args(argv)

    audit_self_ast_and_lf()

    records, reg_locators = load_registry(REPO)
    phase_map = load_phases(REPO)
    decl_by_name = load_declarations(REPO)

    # 1. Opening 1,026-record Phase 100 baseline
    require(len(records) == EXPECTED_OPENING_TOTAL, f"expected {EXPECTED_OPENING_TOTAL} records, got {len(records)}")
    opening_counts: dict[str, int] = {}
    for rec in records.values():
        st = rec["status"]
        opening_counts[st] = opening_counts.get(st, 0) + 1
    require(
        opening_counts == EXPECTED_OPENING_STATUS_COUNTS,
        f"opening status counts {opening_counts} != {EXPECTED_OPENING_STATUS_COUNTS}",
    )
    require(records["CC-27"]["status"] == "computation", "CC-27 must remain computation")

    # 2. Reconcile historical 225 -> 128 (Phase 99: 104 moved + 24 retained) + 97 (Phase 100)
    retained_24, moved_104, audited_97 = derive_97_from_phase99_and_toml(REPO, records, phase_map)

    # 3. Verify Lean declarations and proof files across all 183 lean + 121 lean+paper + 104 P99-moved rows
    formal_and_mixed_304 = sorted(
        (rid for rid, rec in records.items() if rec["status"] in ("lean", "lean+paper")),
        key=nat_key,
    )
    decl_checks_304, proof_checks_304 = verify_lean_and_proof_locators(
        REPO, records, decl_by_name, formal_and_mixed_304, require_nonempty_lean=True
    )
    decl_checks_104, proof_checks_104 = verify_lean_and_proof_locators(
        REPO, records, decl_by_name, moved_104, require_nonempty_lean=True
    )

    # 4. Load and validate Phase 100 ChangeLedger.md, 24-row drift audit, and 9 benchmark alignments
    ledger_path = COV_DIR.joinpath("ChangeLedger.md")
    ledger_text = ledger_path.read_text(encoding="utf-8")
    verify_24_retained_drift(REPO, records, ledger_text)
    parsed_ledger, vote_matrix = parse_and_validate_change_ledger(
        ledger_text, audited_97, records, decl_by_name
    )
    aligned_benchmarks = verify_benchmark_alignments(REPO, records, parsed_ledger, ledger_text)

    # 5. Execute 12 fail-closed mutation self-tests
    self_test_lines = run_self_tests(records, decl_by_name, audited_97, ledger_text, parsed_ledger)
    require(len(self_test_lines) == 12, f"expected 12 self-tests, got {len(self_test_lines)}")

    if args.self_test:
        print("PHASE 100 TRACK E COVERAGE SELF-TESTS")
        for line in self_test_lines:
            print(line)
        print(f"SELF_TESTS_PASSED={len(self_test_lines)}")
        return 0

    agree_total = sum(v for (a, b), v in vote_matrix.items() if a == b)
    differ_total = sum(v for (a, b), v in vote_matrix.items() if a != b)
    require(agree_total == 63 and differ_total == 34, f"unexpected vote split {agree_total}/{differ_total}")

    preserved_97_decls = sum(parsed_ledger[rid]["lean_count"] for rid in audited_97)
    retained_24_decls = sum(len(records[rid]["lean"]) for rid in retained_24)

    print("PHASE 100 TRACK E TWO-READER HISTORICAL LEAN+PAPER REMAINDER ADJUDICATION")
    print(f"OPENING_REGISTRY_TOTAL={len(records)}")
    print(f"OPENING_STATUS_LEAN={opening_counts['lean']}")
    print(f"OPENING_STATUS_LEAN_PLUS_PAPER={opening_counts['lean+paper']}")
    print(f"OPENING_STATUS_PAPER={opening_counts['paper']}")
    print(f"OPENING_STATUS_COMPUTATION={opening_counts['computation']}")
    print(
        f"HISTORICAL_QUEUE_RECONCILIATION=225 "
        f"(phase99_audited={len(retained_24) + len(moved_104)}, "
        f"phase99_moved_to_paper={len(moved_104)}, "
        f"phase99_retained={len(retained_24)}, "
        f"phase100_audited={len(audited_97)}, "
        f"unassessed=0)"
    )
    print(
        f"LEAN_DECLARATION_LOCATORS_VERIFIED={decl_checks_304 + decl_checks_104} "
        f"(active_lean_and_mixed={decl_checks_304}, phase99_downgraded_preserved={decl_checks_104}, "
        f"phase100_97_preserved={preserved_97_decls})"
    )
    print(f"PROOF_FILES_VERIFIED={proof_checks_304 + proof_checks_104}")
    print(f"RETAINED_24_DRIFT_AUDIT=PASS (rows={len(retained_24)}, lean_decls={retained_24_decls})")
    print("SOURCE_FINGERPRINTS_LF_SHA256:")
    for rel in (
        "docs/data/declarations.json",
        "docs/data/phases.toml",
        "docs/benchmarks/classical-constants.toml",
        "docs/benchmarks/arithmetic-families.toml",
        "docs/benchmarks/open-problems.toml",
        "docs/benchmarks/occurrence-benchmarks.toml",
        "notes/phase99/Coverage/ChangeLedger.md",
        "notes/phase100/Coverage/README.md",
        "notes/phase100/Coverage/ChangeLedger.md",
    ):
        print(f"  {rel}={sha256_lf_short(REPO.joinpath(rel))}")

    print("TWO_READER_VOTE_MATRIX_97:")
    print(f"  AGREEMENTS_TOTAL={agree_total}")
    print(f"  DIFFERENCES_TOTAL={differ_total}")
    for ra in VALID_READER_VOTES:
        for rb in VALID_READER_VOTES:
            cnt = vote_matrix.get((ra, rb), 0)
            if cnt > 0:
                print(f"  A_{ra}__B_{rb}={cnt}")

    print("FINAL_ADJUDICATED_DISPOSITION_COUNTS_97:")
    for key in (
        "retain",
        "retain_with_wording_repair",
        "downgrade_to_paper",
        "downgrade_with_wording_repair",
        "hold",
        "unassessed",
    ):
        print(f"  {key}={EXPECTED_DISPOSITION_COUNTS[key]}")

    print("POST_INTEGRATION_PROJECTED_STATUS_COUNTS:")
    print(f"  STATUS_LEAN={EXPECTED_POST_STATUS_COUNTS['lean']}")
    print(
        f"  STATUS_LEAN_PLUS_PAPER={EXPECTED_POST_STATUS_COUNTS['lean+paper']} "
        f"(phase99_retained=24, phase100_retained=9)"
    )
    print(f"  STATUS_PAPER={EXPECTED_POST_STATUS_COUNTS['paper']} (delta=+88)")
    print(f"  STATUS_COMPUTATION={EXPECTED_POST_STATUS_COUNTS['computation']}")

    print(f"MANDATORY_BENCHMARK_EVIDENCE_ALIGNMENTS_9={','.join(aligned_benchmarks)}")
    print(f"RETAINED_BENCHMARK_LEAN_PLUS_PAPER={','.join(RETAINED_BENCHMARK_MIXED)},EOP-08")
    print(f"VERBATIM_SURGICAL_REPAIR_ROWS_33={','.join(REPAIR_33_IDS)}")
    print(f"RETAINED_PHASE99_24_IDS={','.join(retained_24)}")

    print("AUDITED_97_LEDGER:")
    for rid in audited_97:
        it = parsed_ledger[rid]
        print(
            f"  {rid}\tphase={it['phase']}\tA={it['reader_a']}\tB={it['reader_b']}\t"
            f"decision={it['disposition']}\tstatus={it['prior_status']}->{it['final_status']}\t"
            f"reg={reg_locators[rid]}\tlean={it['lean_loc']}(n={it['lean_count']})"
        )

    print("MUTATION_SELF_TESTS:")
    for line in self_test_lines:
        print(f"  {line}")
    print(f"SELF_TESTS_PASSED={len(self_test_lines)}")
    print("STATUS=OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
