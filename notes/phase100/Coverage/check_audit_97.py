#!/usr/bin/env python3
"""Phase 100 Track E historical lean+paper 97-row remainder adjudicator.

Opening mode authenticates the e974bf7a registry against ChangeLedger.md and
validates the in-memory projection. Integrated mode compares committed files
against that same opening baseline plus the approved edits, separating the
1,026 historical IDs from later Phase 100 registrations.
"""
from __future__ import annotations

import argparse
import ast
import copy
import hashlib
import json
import pathlib
import re
import subprocess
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

OPENING_REV = "e974bf7a27416ba63e4e3ad98462f9352af0c045"
# The ledger fixes both the edits and their explanations. Pin the whole UTF-8
# file so a changed After value cannot authorize its own matching TOML change.
LEDGER_SHA256 = "88d4c12aa25e9d2ba93dbe43a27bfaa8d32a4991e36aad3217691f9e76897045"

EXPECTED_OPENING_TOTAL = 1026
EXPECTED_OPENING_STATUS_COUNTS = {
    "computation": 23,
    "lean": 183,
    "lean+paper": 121,
    "paper": 699,
}
EXPECTED_POST_STATUS_COUNTS = {
    "computation": 23,
    "lean": 183,
    "lean+paper": 33,
    "paper": 787,
}
EXPECTED_DISPOSITION_COUNTS = {
    "retain": 7,
    "retain_with_wording_repair": 2,
    "downgrade_to_paper": 55,
    "downgrade_with_wording_repair": 33,
    "hold": 0,
    "unassessed": 0,
}
EXPECTED_SCOPE_LABEL_ALIGNMENTS = 20
EXPECTED_ATLAS_ALIGN_TO_PAPER = 27
EXPECTED_ATLAS_STAY_MIXED = 2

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
WORDING_REPAIR_IDS = (
    "CC-35", "CC-44", "CC-72", "GF-18", "GF-39", "GF-48", "GF-49", "GF-50",
    "GF-56", "GF-59", "GF-62", "GF-73", "GF-82", "GF-103", "GF-176", "GF-181",
    "GF-190", "GF-193", "GF-198", "GF-199", "GF-205", "GF-214", "GF-220",
    "GF-476", "GF-482", "GF-490", "GF-519", "GF-529", "GF-536", "GF-549",
    "GF-558", "GF-559", "GF-589", "GF-604", "LS-35",
)
SCOPE_LABEL_IDS = (
    "GF-451", "GF-452", "GF-457", "GF-458", "GF-461", "GF-462", "GF-466",
    "GF-469", "GF-470", "GF-474", "GF-477", "GF-478", "GF-483", "GF-488",
    "GF-489", "GF-494", "GF-502", "GF-507", "GF-511", "GF-518",
)
MANDATORY_BENCHMARK_ALIGNMENTS = (
    "BC-33", "BC-41",
    "BF-08", "BF-09", "BF-10", "BF-15", "BF-17", "BF-20", "BF-27",
)
RETAINED_BENCHMARK_MIXED = ("BF-18", "BF-26")
ATLAS_ALIGN_TO_PAPER = (
    "BA-01", "BA-05", "BA-14", "BA-24", "BA-27", "BA-28", "BA-29",
    "BA-36", "BA-37", "BA-38", "BA-76", "BA-81", "BA-82", "BA-85",
    "BA-87", "BA-90", "BA-95", "BA-96", "BA-108", "BA-225", "BA-292",
    "BA-301", "BA-316", "BA-319", "BA-322", "BA-324", "BA-330",
)
ATLAS_GUARDS = (
    ('BA-28', 'lean_scope', 'for every irrational x and r ≤ N', 'for irrational x, base b ≥ 2, frequency h ≠ 0, N > 0 and r ≤ N'),
    ('BA-83', 'statement', 'For any family of decompositions x = y_i + z_i whose heads are γ-separated', 'For a sign-symmetric, subadditive cost Δ and decompositions x = y_i + z_i with Δ(y_i − y_j) ≥ γ for i ≠ j'),
    ('BA-83', 'statement', 'satisfies Dim_FS(z_j) < 1/2 (or ρ₂(z_j, 0) < 1/2) and liminf Dim_FS(z_j) ≥ 1/2.', 'satisfies Dim_FS(z_j) < 1/2 and liminf Dim_FS(z_j) ≥ 1/2. Separately, at most one j satisfies ρ₂(z_j, 0) < 1/2.'),
)
ATLAS_STAY_MIXED = ("BA-226", "BA-286")
OPENING_HASHES = {
    "docs/data/declarations.json": "309b85ca97f7635a",
    "docs/data/phases.toml": "1de1ff798b0b6b29",
    "docs/benchmarks/classical-constants.toml": "7ee3f31724100c57",
    "docs/benchmarks/arithmetic-families.toml": "05ab43d53a216d84",
    "docs/benchmarks/open-problems.toml": "fd767e6b6629d16a",
    "docs/benchmarks/occurrence-benchmarks.toml": "4f2aa0a7b32d669d",
    "docs/atlas/barriers.toml": "9a75844bd041ac55",
    "notes/phase99/Coverage/ChangeLedger.md": "4308afcf4e61aec5",
}
EXPECTED_VOTES = (
    ("AC-10", "retain", "downgrade_to_paper", "downgrade_to_paper"),
    ("CC-14", "downgrade_to_paper", "retain", "downgrade_to_paper"),
    ("CC-16", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("CC-17", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("CC-24", "retain", "retain", "retain"),
    ("CC-25", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("CC-29", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("CC-30", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("CC-35", "narrow_wording", "hold", "retain_with_wording_repair"),
    ("CC-44", "narrow_wording", "downgrade_to_paper", "downgrade_with_wording_repair"),
    ("CC-45", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("CC-72", "narrow_wording", "downgrade_to_paper", "downgrade_with_wording_repair"),
    ("CC-73", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("DS-07", "retain", "retain", "retain"),
    ("GF-07", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-18", "narrow_wording", "narrow_wording", "downgrade_with_wording_repair"),
    ("GF-37", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-39", "narrow_wording", "downgrade_to_paper", "downgrade_with_wording_repair"),
    ("GF-44", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-48", "downgrade_to_paper", "downgrade_to_paper", "downgrade_with_wording_repair"),
    ("GF-49", "narrow_wording", "downgrade_to_paper", "downgrade_with_wording_repair"),
    ("GF-50", "downgrade_to_paper", "downgrade_to_paper", "downgrade_with_wording_repair"),
    ("GF-56", "narrow_wording", "downgrade_to_paper", "downgrade_with_wording_repair"),
    ("GF-59", "narrow_wording", "downgrade_to_paper", "downgrade_with_wording_repair"),
    ("GF-61", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-62", "narrow_wording", "downgrade_to_paper", "downgrade_with_wording_repair"),
    ("GF-71", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-73", "narrow_wording", "downgrade_to_paper", "downgrade_with_wording_repair"),
    ("GF-82", "downgrade_to_paper", "retain", "downgrade_with_wording_repair"),
    ("GF-93", "retain", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-103", "retain", "downgrade_to_paper", "downgrade_with_wording_repair"),
    ("GF-112", "retain", "retain", "retain"),
    ("GF-132", "retain", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-140", "retain", "retain", "retain"),
    ("GF-157", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-160", "downgrade_to_paper", "retain", "downgrade_to_paper"),
    ("GF-176", "narrow_wording", "downgrade_to_paper", "downgrade_with_wording_repair"),
    ("GF-181", "narrow_wording", "downgrade_to_paper", "downgrade_with_wording_repair"),
    ("GF-188", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-190", "narrow_wording", "downgrade_to_paper", "downgrade_with_wording_repair"),
    ("GF-192", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-193", "narrow_wording", "downgrade_to_paper", "downgrade_with_wording_repair"),
    ("GF-198", "narrow_wording", "downgrade_to_paper", "downgrade_with_wording_repair"),
    ("GF-199", "retain", "retain", "retain_with_wording_repair"),
    ("GF-203", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-205", "narrow_wording", "downgrade_to_paper", "downgrade_with_wording_repair"),
    ("GF-208", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-209", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-214", "narrow_wording", "downgrade_to_paper", "downgrade_with_wording_repair"),
    ("GF-220", "narrow_wording", "downgrade_to_paper", "downgrade_with_wording_repair"),
    ("GF-442", "retain", "retain", "retain"),
    ("GF-448", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-449", "retain", "retain", "retain"),
    ("GF-451", "downgrade_to_paper", "retain", "downgrade_to_paper"),
    ("GF-452", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-457", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-458", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-461", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-462", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-466", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-469", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-470", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-474", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-476", "narrow_wording", "downgrade_to_paper", "downgrade_with_wording_repair"),
    ("GF-477", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-478", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-482", "narrow_wording", "downgrade_to_paper", "downgrade_with_wording_repair"),
    ("GF-483", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-488", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-489", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-490", "hold", "downgrade_to_paper", "downgrade_with_wording_repair"),
    ("GF-494", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-502", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-507", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-511", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-518", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-519", "narrow_wording", "narrow_wording", "downgrade_with_wording_repair"),
    ("GF-525", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-526", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-529", "narrow_wording", "downgrade_to_paper", "downgrade_with_wording_repair"),
    ("GF-536", "downgrade_to_paper", "downgrade_to_paper", "downgrade_with_wording_repair"),
    ("GF-543", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-549", "narrow_wording", "downgrade_to_paper", "downgrade_with_wording_repair"),
    ("GF-557", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-558", "narrow_wording", "narrow_wording", "downgrade_with_wording_repair"),
    ("GF-559", "narrow_wording", "downgrade_to_paper", "downgrade_with_wording_repair"),
    ("GF-581", "retain", "retain", "retain"),
    ("GF-589", "downgrade_to_paper", "retain", "downgrade_with_wording_repair"),
    ("GF-593", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-596", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-601", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-602", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("GF-604", "narrow_wording", "downgrade_to_paper", "downgrade_with_wording_repair"),
    ("LS-34", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("LS-35", "narrow_wording", "downgrade_to_paper", "downgrade_with_wording_repair"),
    ("ST-27", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
    ("ST-29", "downgrade_to_paper", "downgrade_to_paper", "downgrade_to_paper"),
)

ALL_ID_RE = re.compile(r"\b(AC|CC|CR|DS|GF|LS|MW|OP|ST|SY)-(\d+)\b")
ID_NUM_RE = re.compile(r"^([A-Z]{2})-(\d+)$")
BA_NUM_RE = re.compile(r"^BA-(\d+)$")


def nat_key(rid: str) -> tuple[str, int]:
    fam, num = rid.split("-")
    return (fam, int(num))


def sha256_lf_short_bytes(raw: bytes) -> str:
    return hashlib.sha256(raw.replace(b"\r\n", b"\n")).hexdigest()[:16]


def sha256_lf_short(path: pathlib.Path) -> str:
    return sha256_lf_short_bytes(path.read_bytes())


def git_show(rel: str) -> bytes:
    proc = subprocess.run(
        ["git", "show", OPENING_REV + ":" + rel],
        cwd=str(REPO),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    require(proc.returncode == 0, "git show failed for opening path " + rel)
    return proc.stdout.replace(b"\r\n", b"\n")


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
        require(fpath.is_file(), "missing required Coverage file " + fn)
        require(b"\r" not in fpath.read_bytes(), "CR byte found in notes/phase100/Coverage/" + fn)
    exp_path = COV_DIR.joinpath("expected.txt")
    if exp_path.is_file():
        require(b"\r" not in exp_path.read_bytes(), "CR byte found in notes/phase100/Coverage/expected.txt")


def parse_registry_text(text: str, source_name: str) -> tuple[dict[str, dict], dict[str, str]]:
    records: dict[str, dict] = {}
    locators: dict[str, str] = {}
    id_lines: dict[str, int] = {}
    for idx, line in enumerate(text.splitlines(), 1):
        m = re.match(r'^id\s*=\s*"([^"]+)"', line.strip())
        if m:
            id_lines[m.group(1)] = idx
    data = tomllib.loads(text)
    for rec in data.get("result", []):
        rid = rec["id"]
        require(rid not in records, "duplicate registry id: " + rid)
        require(rid in id_lines, "missing line locator for " + rid + " in " + source_name)
        records[rid] = rec
        locators[rid] = source_name + ":" + str(id_lines[rid])
    return records, locators


def load_registry_from_mapping(files: dict[str, str]) -> tuple[dict[str, dict], dict[str, str]]:
    records: dict[str, dict] = {}
    locators: dict[str, str] = {}
    for name in sorted(files):
        if name == "papers.toml":
            continue
        part, part_loc = parse_registry_text(files[name], "docs/registry/" + name)
        for rid, rec in part.items():
            require(rid not in records, "duplicate registry id: " + rid)
            records[rid] = rec
            locators[rid] = part_loc[rid]
    return records, locators


def load_opening_registry() -> tuple[dict[str, dict], dict[str, str]]:
    listing = subprocess.run(
        ["git", "ls-tree", "-r", "--name-only", OPENING_REV, "docs/registry"],
        cwd=str(REPO),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    require(listing.returncode == 0, "git ls-tree failed for opening registry")
    files: dict[str, str] = {}
    for rel in listing.stdout.decode("utf-8").splitlines():
        if rel.endswith(".toml"):
            files[pathlib.Path(rel).name] = git_show(rel).decode("utf-8")
    return load_registry_from_mapping(files)


def load_live_registry() -> tuple[dict[str, dict], dict[str, str]]:
    files: dict[str, str] = {}
    for p in sorted(REPO.joinpath("docs/registry").glob("*.toml")):
        files[p.name] = p.read_text(encoding="utf-8")
    return load_registry_from_mapping(files)


def load_toml_bytes(raw: bytes) -> dict:
    return tomllib.loads(raw.decode("utf-8"))


def load_opening_bundle() -> dict:
    records, locators = load_opening_registry()
    bundle = {
        "registry": records,
        "locators": locators,
        "classical": load_toml_bytes(git_show("docs/benchmarks/classical-constants.toml")),
        "families": load_toml_bytes(git_show("docs/benchmarks/arithmetic-families.toml")),
        "barriers": load_toml_bytes(git_show("docs/atlas/barriers.toml")),
    }
    return bundle


def compare_fixed_roster(path: str, actual: dict) -> None:
    require(actual == load_toml_bytes(git_show(path)), path + " differs from the opening roster")


def load_live_bundle() -> dict:
    for path in ("docs/benchmarks/open-problems.toml", "docs/benchmarks/occurrence-benchmarks.toml"):
        compare_fixed_roster(path, tomllib.loads(REPO.joinpath(path).read_text(encoding="utf-8")))
    records, locators = load_live_registry()
    return {
        "registry": records,
        "locators": locators,
        "classical": tomllib.loads(REPO.joinpath("docs/benchmarks/classical-constants.toml").read_text(encoding="utf-8")),
        "families": tomllib.loads(REPO.joinpath("docs/benchmarks/arithmetic-families.toml").read_text(encoding="utf-8")),
        "barriers": tomllib.loads(REPO.joinpath("docs/atlas/barriers.toml").read_text(encoding="utf-8")),
    }


def load_phases() -> dict[str, tuple[int, ...]]:
    data = tomllib.loads(REPO.joinpath("docs/data/phases.toml").read_text(encoding="utf-8"))
    phase_map: dict[str, list[int]] = {}
    for ph in data.get("phase", []):
        num = int(ph["number"])
        for rid in ph.get("results", []):
            phase_map.setdefault(rid, []).append(num)
    return {k: tuple(sorted(set(v))) for k, v in phase_map.items()}


def load_declarations() -> dict[str, dict]:
    raw = json.loads(REPO.joinpath("docs/data/declarations.json").read_text(encoding="utf-8"))
    items = raw["declarations"] if isinstance(raw, dict) and "declarations" in raw else raw
    by_name: dict[str, dict] = {}
    for item in items:
        name = item["name"]
        require(name not in by_name, "duplicate declaration in declarations.json: " + name)
        by_name[name] = item
    return by_name


def status_counts(records: dict[str, dict], ids: list[str] | None = None) -> dict[str, int]:
    counts: dict[str, int] = {}
    target = ids if ids is not None else list(records)
    for rid in target:
        st = records[rid]["status"]
        counts[st] = counts.get(st, 0) + 1
    return counts


def verify_opening_baseline(records: dict[str, dict]) -> None:
    require(len(records) == EXPECTED_OPENING_TOTAL, "expected 1026 opening records, got " + str(len(records)))
    require(records["CC-27"]["status"] == "computation", "CC-27 must remain computation")
    counts = status_counts(records)
    require(counts == EXPECTED_OPENING_STATUS_COUNTS, "opening status counts " + str(counts) + " != expected")


def verify_lean_and_proof_locators(
    records: dict[str, dict],
    decl_by_name: dict[str, dict],
    target_ids: list[str],
    require_nonempty_lean: bool = True,
    require_nonempty_proof: bool = False,
) -> tuple[int, int]:
    file_cache: dict[str, list[str]] = {}
    decl_checks = 0
    proof_checks = 0
    for rid in target_ids:
        rec = records[rid]
        lean_list = rec.get("lean", [])
        if require_nonempty_lean or rec["status"] in ("lean", "lean+paper"):
            require(len(lean_list) > 0, rid + " expected nonempty lean declaration list")
        require(len(lean_list) == len(set(lean_list)), rid + " has duplicated Lean links")
        for full_name in lean_list:
            require(full_name in decl_by_name, rid + ": missing declaration " + full_name)
            d = decl_by_name[full_name]
            rel = d.get("file") or d.get("path")
            require(bool(rel), rid + ": declaration " + full_name + " has no file path")
            line_no = int(d["line"])
            if rel not in file_cache:
                fpath = REPO.joinpath(rel)
                require(fpath.is_file(), rid + ": missing Lean source file " + rel)
                file_cache[rel] = fpath.read_text(encoding="utf-8").splitlines()
            lines = file_cache[rel]
            require(1 <= line_no <= len(lines), rid + ": out-of-range line " + str(line_no) + " in " + rel)
            short_name = full_name.split(".")[-1]
            window = "\n".join(lines[line_no - 1 : min(len(lines), line_no + 3)])
            require(short_name in window, rid + ": declaration " + short_name + " not found at " + rel + ":" + str(line_no))
            decl_checks += 1
        proofs = rec.get("proof", [])
        if isinstance(proofs, str):
            proofs = [proofs] if proofs else []
        if require_nonempty_proof:
            require(len(proofs) > 0, rid + " expected nonempty proof list")
        for pf in proofs:
            clean = pf.split("#")[0]
            require(REPO.joinpath(clean).is_file(), rid + ": missing proof file " + clean)
            proof_checks += 1
    return decl_checks, proof_checks


def derive_97_from_phase99_and_toml(
    records: dict[str, dict],
    phase_map: dict[str, tuple[int, ...]],
) -> tuple[list[str], list[str], list[str]]:
    prior = "notes/phase99/Coverage/ChangeLedger.md"
    require(sha256_lf_short(REPO.joinpath(prior)) == OPENING_HASHES[prior], "Phase 99 ledger drift")
    p99_ledger = REPO.joinpath(prior).read_text(encoding="utf-8")
    sec5_match = re.search(
        r"## 5\. Complete `128`-Row Machine-Actionable Integration Table(.*?)## 6\.",
        p99_ledger,
        flags=re.S,
    )
    require(sec5_match is not None, "could not locate Section 5 in Phase 99 ChangeLedger.md")
    sec6_match = re.search(r"## 6\..*?\n(.*)", p99_ledger, flags=re.S)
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

    require(len(p99_retained) == 24, "expected 24 Phase 99 retained, got " + str(len(p99_retained)))
    require(len(p99_moved) == 104, "expected 104 Phase 99 moved, got " + str(len(p99_moved)))
    require(tuple(sorted(p99_retained, key=nat_key)) == RETAINED_24_IDS, "Phase 99 retained 24 ID set mismatch")

    p99_rem_ids = sorted({m.group(0) for m in ALL_ID_RE.finditer(sec6_match.group(1))}, key=nat_key)
    require(len(p99_rem_ids) == 97, "expected 97 Phase 99 remainder IDs, got " + str(len(p99_rem_ids)))
    p99_all_225 = set(p99_retained) | set(p99_moved) | set(p99_rem_ids)
    require(len(p99_all_225) == 225, "historical 225-row partition overlap or count mismatch")

    for rid in p99_moved:
        require(records[rid]["status"] == "paper", "Phase 99 downgraded row " + rid + " is not status='paper'")
        require(len(records[rid].get("lean", [])) > 0, "Phase 99 downgraded row " + rid + " lost its Lean links")
    for rid in p99_retained:
        require(records[rid]["status"] == "lean+paper", "Phase 99 retained row " + rid + " is not status='lean+paper'")

    live_mixed = {rid for rid, rec in records.items() if rec["status"] == "lean+paper"}
    require(len(live_mixed) == 121, "opening lean+paper count mismatch")
    for rid in live_mixed:
        require(rid in phase_map and len(phase_map[rid]) > 0, "missing phase entry for " + rid)
        if rid not in ("GF-674", "GF-684"):
            require(min(phase_map[rid]) < 93, "unexpected post-Phase-92 mixed row " + rid)
    live_97 = sorted(live_mixed - set(p99_retained), key=nat_key)
    require(live_97 == p99_rem_ids, "live 97 opening remainder does not match Phase 99 Section 6 remainder")
    return sorted(p99_retained, key=nat_key), sorted(p99_moved, key=nat_key), live_97


def verify_24_retained_drift(records: dict[str, dict], ledger_text: str) -> None:
    audit_lean_text = REPO.joinpath("Audit.lean").read_text(encoding="utf-8")
    require(
        "NormalityChecker.Phase98HeadlineClosures" in audit_lean_text,
        "Audit.lean missing NormalityChecker.Phase98HeadlineClosures",
    )
    for req_decl in PHASE98_CLOSURE_DECLS[:2]:
        require(req_decl in records["GF-674"]["lean"], "GF-674 missing Phase 98 closure " + req_decl)
    for req_decl in PHASE98_CLOSURE_DECLS[2:]:
        require(req_decl in records["GF-684"]["lean"], "GF-684 missing Phase 98 closure " + req_decl)
    for rid in ("GF-674", "GF-684"):
        inp_txt = " ".join(records[rid].get("inputs", []))
        require("GF-712" in inp_txt and "GF-722" in inp_txt, rid + " inputs missing Phase 98/99 GF-712/GF-722 sync")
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
    require(tuple(drift_ids) == RETAINED_24_IDS, "Section 5 drift table IDs mismatch")


def unindent_fence(raw: str) -> str:
    lines = []
    for line in raw.splitlines():
        lines.append(line[4:] if line.startswith("    ") else line)
    return "\n".join(lines)


def parse_section6(ledger_text: str, audited_97: list[str], records: dict[str, dict], decl_by_name: dict[str, dict]) -> tuple[dict[str, dict], dict[tuple[str, str], int]]:
    sec6_m = re.search(r"## 6\. Complete `97`-Row Machine-Actionable Integration Table\s*(.*)", ledger_text, flags=re.S)
    require(sec6_m is not None, "ChangeLedger.md missing Section 6 97-row table")
    row_re = re.compile(
        r"^\|\s*`([A-Z]{2}-\d+)`\s*\|\s*([0-9,]+)\s*\|\s*`([^`]+)`\s*\|\s*`([^`]+)`\s*\|"
        r"\s*`([^`]+)`\s*\|\s*`([^`]+)`\s*\|\s*`([^`]+)`\s*\|\s*`(\d+)`\s*\(`([^`]+)`\)\s*\|"
        r"\s*((?:\\.|[^|])+)\|\s*((?:\\.|[^|])+)\|$"
    )
    parsed: dict[str, dict] = {}
    ordered_ids: list[str] = []
    vote_matrix: dict[tuple[str, str], int] = {}
    expected_by_id = {rid: (ra, rb, disp) for rid, ra, rb, disp in EXPECTED_VOTES}
    for line in sec6_m.group(1).splitlines():
        s = line.strip()
        if not s.startswith("| `"):
            continue
        m = row_re.match(s)
        require(m is not None, "malformed Section 6 table row: " + s[:100])
        rid, ph_s, ra, rb, disp, prior_st, final_st, n_lean_s, lean_loc, action_s, basis_s = m.groups()
        require(rid not in parsed, "duplicate ID in ChangeLedger.md Section 6: " + rid)
        require(ra in VALID_READER_VOTES, rid + ": invalid Reader A vote " + ra)
        require(rb in VALID_READER_VOTES, rid + ": invalid Reader B vote " + rb)
        require(disp in VALID_DISPOSITIONS, rid + ": invalid disposition token " + disp)
        require(prior_st == "lean+paper", rid + ": expected prior status lean+paper")
        require(rid in expected_by_id, rid + ": unexpected Section 6 ID")
        exp_ra, exp_rb, exp_disp = expected_by_id[rid]
        require(ra == exp_ra and rb == exp_rb, rid + ": vote cells do not match authenticated tally")
        require(disp == exp_disp, rid + ": disposition does not match authenticated tally")
        if disp in ("retain", "retain_with_wording_repair"):
            require(final_st == "lean+paper", rid + ": retain disposition must yield final status lean+paper")
        elif disp in ("downgrade_to_paper", "downgrade_with_wording_repair"):
            require(final_st == "paper", rid + ": downgrade disposition must yield final status paper")
        require(disp != "hold", rid + ": unresolved hold disposition in final ledger")
        require(basis_s.strip().endswith("."), rid + ": Section 6 basis is truncated")
        require(rid in records, rid + ": unknown registry ID in ledger")
        expected_n_lean = len(records[rid]["lean"])
        require(int(n_lean_s) == expected_n_lean, rid + ": Lean link count mismatch")
        first_decl = records[rid]["lean"][0]
        d0 = decl_by_name[first_decl]
        expected_loc = (d0.get("file") or d0.get("path")) + ":" + str(d0["line"])
        require(lean_loc == expected_loc, rid + ": primary Lean locator mismatch")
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
    require(len(ordered_ids) == 97, "expected 97 rows in Section 6, got " + str(len(ordered_ids)))
    require(ordered_ids == audited_97, "Section 6 IDs do not match canonical 97-ID remainder")
    disp_counts = {k: 0 for k in EXPECTED_DISPOSITION_COUNTS}
    for item in parsed.values():
        disp_counts[item["disposition"]] += 1
    require(disp_counts == EXPECTED_DISPOSITION_COUNTS, "disposition counts mismatch")
    for rid in DISAGREEMENT_9_IDS:
        ra, rb = parsed[rid]["reader_a"], parsed[rid]["reader_b"]
        require({ra, rb} == {"retain", "downgrade_to_paper"}, rid + ": expected retain-vs-downgrade vote pair")
        require(parsed[rid]["final_status"] == "paper", rid + ": retain-vs-downgrade row must resolve to paper")
    return parsed, vote_matrix


def parse_repairs(ledger_text: str, opening: dict[str, dict]) -> dict:
    sec3_m = re.search(r"## 3\. Exact Verbatim Surgical Repairs(.*?)## 4\.", ledger_text, flags=re.S)
    require(sec3_m is not None, "ChangeLedger.md missing Section 3 surgical repairs")
    sec3_text = sec3_m.group(1)
    require("### 3.5" in sec3_text, "ChangeLedger.md missing Section 3.5 atlas companions")
    require("### 3.6" in sec3_text, "ChangeLedger.md missing Section 3.6 scope-label alignments")
    header_pat = re.compile(r"^#### `([A-Z]{2}-\d+)`", re.M)
    headers = list(header_pat.finditer(sec3_text))
    found_ids = [m.group(1) for m in headers]
    expected_headers = tuple(sorted(set(WORDING_REPAIR_IDS) | set(SCOPE_LABEL_IDS), key=nat_key))
    require(tuple(sorted(found_ids, key=nat_key)) == expected_headers, "Section 3 repair blocks do not match expected IDs")

    fence_re = re.compile(
        r"- \*\*Before:\*\*\s*```text\n(.*?)\n    ```\s*- \*\*After:\*\*\s*```text\n(.*?)\n    ```",
        re.S,
    )
    inline_re = re.compile(r"- \*\*Before:\*\* `([^`]*)`\s*- \*\*After:\*\* `([^`]*)`")
    repairs: dict[str, dict] = {}
    for idx, hm in enumerate(headers):
        rid = hm.group(1)
        end_pos = headers[idx + 1].start() if idx + 1 < len(headers) else len(sec3_text)
        next_sec = re.search(r"^### ", sec3_text[hm.end() :], flags=re.M)
        if next_sec is not None:
            end_pos = min(end_pos, hm.end() + next_sec.start())
        block = sec3_text[hm.start() : end_pos]
        edits: list[tuple[str, str]] = []
        for fm in fence_re.finditer(block):
            edits.append((unindent_fence(fm.group(1)), unindent_fence(fm.group(2))))
        for im in inline_re.finditer(block):
            edits.append((im.group(1), im.group(2)))
        require(len(edits) > 0, rid + ": repair heading has no Before/After body")
        meta = None
        if rid == "CC-35":
            require('input_sources = ["cult-claim-0002"]' in block, "CC-35 block missing cult-claim-0002 input_sources")
            meta = ["cult-claim-0002"]
        if rid == "GF-50":
            require('input_sources = ["broadhurst-1998"]' in block, "GF-50 block missing broadhurst-1998 input_sources")
            meta = ["broadhurst-1998"]
        if rid in ("GF-18", "GF-48", "GF-103"):
            require("input_sources = []" in block, rid + " block missing empty input_sources")
            meta = []
        rec = opening[rid]
        working = {
            "statement": rec.get("statement", ""),
            "scope": rec.get("scope", ""),
            "blurb": rec.get("blurb", ""),
        }
        for before, after in edits:
            hits = []
            for field in ("statement", "scope", "blurb"):
                if working[field].count(before) == 1:
                    hits.append(field)
                elif working[field].count(before) > 1:
                    raise Invalid(rid + ": Before snippet matched more than once in " + field)
            require(len(hits) == 1, rid + ": Before snippet did not match uniquely in opening record")
            field = hits[0]
            working[field] = working[field].replace(before, after, 1)
            require(after in working[field], rid + ": After snippet missing after replacement")
            if field == "blurb":
                require(len(after) <= 280, rid + ": proposed blurb exceeds 280 Unicode characters")
        repairs[rid] = {"edits": edits, "projected": working, "input_sources": meta}

    require("BA-249" in sec3_text, "Section 3.5 missing companion BA-249 repair")
    ba_before = "In the projected linked-BBP row test, a three-survivor residue pattern persists for cofactor q if and only if q is prime (blocking four-digit forcing at prime cofactors such as q = 11 where only 3 base-4 digits are forced in 4 rows, whereas composite/higher cofactors like q = 23 force all 4 in 14 rows)."
    ba_after = "In the projected linked-BBP square-enclosure test among odd cofactors q > 1, a positive uniform width excludes a third square-test survivor (leaving at most two passing labels, i.e., at most one nonzero survivor) if and only if q is prime, whereas three square-test survivors persist down to arbitrarily small positive width if and only if odd q > 1 is composite; separately, in the uniform digit-forcing test, prime q = 11 forces only 3 base-4 digits in 4 linked hex rows (1/22 omits a fourth digit, blocking four-digit forcing below prime q = 23, which requires 14 rows), and every odd q < 11 fails even three-digit forcing (e.g. 1/21 at q = 7)."
    require(ba_before in sec3_text and ba_after in sec3_text, "Section 3.5 missing BA-249 Before/After sentences")
    for bid in ATLAS_ALIGN_TO_PAPER:
        require("| `" + bid + "` | align to `Paper proof`" in sec3_text, "Section 3.5 missing paper alignment for " + bid)
    for bid in ATLAS_STAY_MIXED:
        require("| `" + bid + "` | stay `Lean-supported paper proof`" in sec3_text, "Section 3.5 missing mixed retention for " + bid)
    return {
        "repairs": repairs,
        "ba249_before": ba_before,
        "ba249_after": ba_after,
        "ba249_name": "Sharp composite-cofactor three-survivor BBP persistence barrier, prime-cofactor single-nonzero-survivor bound, and single-constant (x, 9x) disjunction gap for π",
        "ba249_witness": "Exact if-and-only-if prime-cofactor two-survivor width bound (composite odd q > 1 allows three square survivors at arbitrarily small width; 1/21 avoids a third digit at q = 7 and 1/22 avoids a fourth at q = 11); minimal base-4 multiplier m = 9 with explicit two-digit irrational counterexamples for all m < 9 and single-coordinate two-digit witnesses for (x, 9x).",
    }


def parse_benchmark_instructions(ledger_text: str) -> None:
    sec4_m = re.search(r"## 4\. Benchmark Evidence Propagation(.*?)## 5\.", ledger_text, flags=re.S)
    require(sec4_m is not None, "ChangeLedger.md missing Section 4 benchmark propagation")
    sec4_text = sec4_m.group(1)
    for bid in MANDATORY_BENCHMARK_ALIGNMENTS:
        row = None
        for line in sec4_text.splitlines():
            if line.startswith("| **`" + bid + "`** |"):
                row = line
                break
        require(row is not None, "Section 4.1 missing mandatory benchmark " + bid)
        require('Change `evidence = "lean+paper"` → `"paper"`' in row, bid + ": benchmark change instruction missing or replaced")
        require("leave unchanged" not in row, bid + ": benchmark instruction was replaced with leave unchanged")
    require("`BC-50`" in sec4_text and "`EOP-08`" in sec4_text, "Section 4.2 missing BC-50 / EOP-08 notes")
    require("inside a written proof record with a Lean discrepancy core" in sec4_text, "BC-50 prose After phrase missing")
    require("within the written-proof entry ST-29" in sec4_text, "BC-50 notes After phrase missing")


def clone_records(records: dict[str, dict]) -> dict[str, dict]:
    return {rid: copy.deepcopy(rec) for rid, rec in records.items()}


def apply_projection(opening: dict, parsed: dict[str, dict], repair_pack: dict) -> dict:
    projected_records = clone_records(opening["registry"])
    for rid, item in parsed.items():
        projected_records[rid]["status"] = item["final_status"]
        if rid in repair_pack["repairs"]:
            proj = repair_pack["repairs"][rid]["projected"]
            projected_records[rid]["statement"] = proj["statement"]
            projected_records[rid]["scope"] = proj["scope"]
            projected_records[rid]["blurb"] = proj["blurb"]
            if repair_pack["repairs"][rid]["input_sources"] is not None:
                projected_records[rid]["input_sources"] = list(repair_pack["repairs"][rid]["input_sources"])
        require(
            projected_records[rid].get("lean", []) == opening["registry"][rid].get("lean", []),
            rid + ": Lean links changed during projection",
        )
        require(
            projected_records[rid].get("proof", []) == opening["registry"][rid].get("proof", []),
            rid + ": proof links changed during projection",
        )
        if item["disposition"] in ("retain", "downgrade_to_paper") and rid not in SCOPE_LABEL_IDS:
            for field in ("statement", "scope", "blurb"):
                require(
                    projected_records[rid].get(field) == opening["registry"][rid].get(field),
                    rid + ": unedited field changed: " + field,
                )

    # Follow-up corrections from the independent integrated review.
    for rid, field, before, after in (
        ('LS-35', 'title', 'Real-closed and countable (exp, ln)-closed extensions', 'Real-closed and countable-stage (exp, ln)-closed extensions'),
        ('GF-684', 'scope', 'in part (3) and countable-collection intersection remain on paper.', 'in part (3) remain on paper. Phase99PrintClosure proves the countable intersection for predetermined lists (GF-722).'),
    ):
        text = projected_records[rid][field]
        require(text.count(before) == 1, rid + " follow-up phrase mismatch")
        projected_records[rid][field] = text.replace(before, after)

    classical = copy.deepcopy(opening["classical"])
    families = copy.deepcopy(opening["families"])
    for entry in classical.get("constant", []):
        if entry["id"] in MANDATORY_BENCHMARK_ALIGNMENTS:
            entry["evidence"] = "paper"
        if entry["id"] == "BC-50":
            for rad in entry.get("radix_results", []):
                if isinstance(rad, dict) and "source" in rad:
                    rad["source"] = rad["source"].replace(
                        "inside a Lean-supported paper proof",
                        "inside a written proof record with a Lean discrepancy core",
                    )
            if "notes" in entry:
                entry["notes"] = entry["notes"].replace(
                    "within a Lean-supported paper proof",
                    "within the written-proof entry ST-29",
                )
    for entry in families.get("family", []):
        if entry["id"] in MANDATORY_BENCHMARK_ALIGNMENTS:
            entry["evidence"] = "paper"

    barriers = copy.deepcopy(opening["barriers"])
    found_ba249 = False
    for barrier in barriers.get("barrier", []):
        # The integration review identified two further scope corrections.
        for bid, field, before, after in ATLAS_GUARDS:
            if barrier["id"] == bid:
                require(barrier[field].count(before) == 1, bid + " opening guard text mismatch")
                barrier[field] = barrier[field].replace(before, after)
        if barrier["id"] == "BA-249":
            require(repair_pack["ba249_before"] in barrier["statement"], "BA-249 opening statement missing Before sentence")
            barrier["statement"] = barrier["statement"].replace(repair_pack["ba249_before"], repair_pack["ba249_after"], 1)
            barrier["name"] = repair_pack["ba249_name"]
            barrier["witness_or_bound"] = repair_pack["ba249_witness"]
            found_ba249 = True
        if barrier["id"] in ATLAS_ALIGN_TO_PAPER:
            require(barrier["evidence_level"] == "Lean-supported paper proof", barrier["id"] + " opening evidence_level mismatch")
            barrier["evidence_level"] = "Paper proof"
        if barrier["id"] in ATLAS_STAY_MIXED:
            require(barrier["evidence_level"] == "Lean-supported paper proof", barrier["id"] + " should stay mixed")
    require(found_ba249, "opening atlas missing BA-249")
    return {
        "registry": projected_records,
        "classical": classical,
        "families": families,
        "barriers": barriers,
    }


def records_as_portal_list(records: dict[str, dict], locators: dict[str, str]) -> list[dict]:
    out = []
    for rid, rec in records.items():
        item = copy.deepcopy(rec)
        loc = locators.get(rid, "docs/registry/" + rid[:2] + ".toml:1")
        item["_file"] = loc.split(":")[0]
        out.append(item)
    return out


def run_portal_checks(projected: dict, locators: dict[str, str]) -> None:
    scripts_dir = str(REPO.joinpath("scripts"))
    if scripts_dir not in sys.path:
        sys.path.insert(0, scripts_dir)
    import portal
    import reader_schema

    portal_list = records_as_portal_list(projected["registry"], locators)
    orig_load = portal.load_registry

    def fake_load():
        _results, papers = orig_load()
        return portal_list, papers

    portal.load_registry = fake_load
    try:
        errors: list[str] = []
        warnings: list[str] = []
        portal.check_registry(errors, warnings)
        require(len(errors) == 0, "portal.check_registry errors: " + "; ".join(errors[:5]))
        ids = {r["id"]: r for r in portal_list}
        berr: list[str] = []
        portal.check_benchmarks(ids, berr, projected["classical"], projected["families"])
        require(len(berr) == 0, "portal.check_benchmarks errors: " + "; ".join(berr[:5]))
        oerr: list[str] = []
        portal.check_open_problems(ids, oerr)
        require(len(oerr) == 0, "portal.check_open_problems errors: " + "; ".join(oerr[:5]))
        cerr: list[str] = []
        portal.check_occurrence_benchmarks(ids, cerr)
        require(len(cerr) == 0, "portal.check_occurrence_benchmarks errors: " + "; ".join(cerr[:5]))
    finally:
        portal.load_registry = orig_load

    portal_records = records_as_portal_list(projected["registry"], locators)
    triples = [(None, None, rec) for rec in portal_records]
    prov = reader_schema.provisional_ids(REPO, triples)
    for rec in portal_records:
        rid = rec["id"]
        problems = reader_schema.blurb_problems(
            rec.get("blurb", ""),
            status=rec.get("status"),
            provisional=rid in prov,
            title=rec.get("title"),
            statement=rec.get("statement"),
            scope=rec.get("scope"),
        )
        require(len(problems) == 0, rid + " blurb_problems: " + str(problems[:2]))


def compare_historical(live_records: dict[str, dict], projected_records: dict[str, dict], opening_ids: list[str]) -> None:
    for rid in opening_ids:
        require(rid in live_records, "integrated registry missing historical ID " + rid)
        live, expected = live_records[rid], projected_records[rid]
        for field in sorted(live.keys() | expected.keys()):
            require(
                field in live and field in expected and type(live[field]) is type(expected[field])
                and live[field] == expected[field],
                "integrated field mismatch on " + rid + "." + field,
            )


def compare_benchmarks(live: dict, projected: dict, extra_ids: set[str]) -> None:
    for dataset, key in (("classical", "constant"), ("families", "family")):
        actual = live[dataset][key]
        expected = projected[dataset][key]
        require([r["id"] for r in actual] == [r["id"] for r in expected], "benchmark roster or order changed")
        for row, target in zip(actual, expected):
            bid = row["id"]
            if bid in ("BC-01", "BC-02", "BC-04"):
                # The coordinator can attach new results to these constants.
                # Every historical link must still occur in its original order.
                links = row.get("registry_ids", [])
                require(len(set(links)) == len(links), bid + " duplicate registry link")
                row = dict(row, registry_ids=[rid for rid in links if rid not in extra_ids])
            require(row == target, bid + " benchmark record mismatch")


def compare_barriers(live_b: dict, proj_b: dict) -> None:
    rows = live_b["barrier"]
    live_i = {e["id"]: e for e in rows}
    proj_i = {e["id"]: e for e in proj_b["barrier"]}
    require(len(live_i) == len(rows), "duplicate atlas barrier")
    for bid, target in proj_i.items():
        require(live_i.get(bid) == target, bid + " atlas record mismatch")
    for bid in live_i.keys() - proj_i.keys():
        m = BA_NUM_RE.fullmatch(bid)
        require(m is not None and int(m.group(1)) >= 385, "unexpected new barrier id " + bid)


def detect_mode(live: dict, opening: dict) -> str:
    # A stale scope, vote-dependent blurb, proof link or companion field must
    # never select opening replay just because the status counts still match.
    keys = ("registry", "classical", "families", "barriers")
    return "opening" if all(live[k] == opening[k] for k in keys) else "integrated"


def verify_new_ids(live_records: dict[str, dict], opening_ids: set[str]) -> list[str]:
    extra = sorted((rid for rid in live_records if rid not in opening_ids), key=nat_key)
    for rid in extra:
        m = ID_NUM_RE.fullmatch(rid)
        require(m is not None, "malformed new registry id " + rid)
        require(m.group(1) == "GF" and int(m.group(2)) >= 723, "unexpected new registry id " + rid)
    return extra


def verify_ledger(text: str) -> None:
    require(hashlib.sha256(text.encode("utf-8")).hexdigest() == LEDGER_SHA256, "unapproved ledger change")


def run_opening_mode(ctx: dict) -> None:
    opening = ctx["opening"]
    verify_opening_baseline(opening["registry"])
    verify_ledger(ctx["ledger_text"])
    retained_24, moved_104, audited_97 = derive_97_from_phase99_and_toml(opening["registry"], ctx["phase_map"])
    ctx["retained_24"] = retained_24
    ctx["moved_104"] = moved_104
    ctx["audited_97"] = audited_97
    parsed, vote_matrix = parse_section6(ctx["ledger_text"], audited_97, opening["registry"], ctx["decls"])
    for rid, item in parsed.items():
        require(item["phase"] == ",".join(map(str, ctx["phase_map"][rid])), rid + " ledger phase mismatch")
    for rid in WORDING_REPAIR_IDS:
        heading = "#### `" + rid + "` (`" + opening["locators"][rid] + "`,"
        require(heading in ctx["ledger_text"], rid + " opening repair locator mismatch")
    ctx["parsed"] = parsed
    ctx["vote_matrix"] = vote_matrix
    repair_pack = parse_repairs(ctx["ledger_text"], opening["registry"])
    parse_benchmark_instructions(ctx["ledger_text"])
    projected = apply_projection(opening, parsed, repair_pack)
    counts = status_counts(projected["registry"], list(opening["registry"]))
    require(counts == EXPECTED_POST_STATUS_COUNTS, "projected status counts mismatch")
    verify_24_retained_drift(opening["registry"], ctx["ledger_text"])
    formal_and_mixed = sorted((rid for rid, rec in opening["registry"].items() if rec["status"] in ("lean", "lean+paper")), key=nat_key)
    d304, p304 = verify_lean_and_proof_locators(opening["registry"], ctx["decls"], formal_and_mixed, True, False)
    d104, p104 = verify_lean_and_proof_locators(opening["registry"], ctx["decls"], moved_104, True, False)
    verify_lean_and_proof_locators(projected["registry"], ctx["decls"], audited_97, True, True)
    run_portal_checks(projected, opening["locators"])
    ctx["projected"] = projected
    ctx["repair_pack"] = repair_pack
    ctx["decl_checks"] = d304 + d104
    ctx["proof_checks"] = p304 + p104
    ctx["decl_checks_304"] = d304
    ctx["decl_checks_104"] = d104


def run_integrated_mode(ctx: dict, live: dict | None = None) -> None:
    if ctx.get("projected") is None:
        run_opening_mode(ctx)
    live_bundle = live if live is not None else load_live_bundle()
    opening_ids = sorted(ctx["opening"]["registry"], key=nat_key)
    extra = verify_new_ids(live_bundle["registry"], set(opening_ids))
    compare_historical(live_bundle["registry"], ctx["projected"]["registry"], opening_ids)
    compare_benchmarks(live_bundle, ctx["projected"], set(extra))
    compare_barriers(live_bundle["barriers"], ctx["projected"]["barriers"])
    hist_counts = status_counts(live_bundle["registry"], opening_ids)
    require(hist_counts == EXPECTED_POST_STATUS_COUNTS, "integrated historical status counts mismatch")
    run_portal_checks(
        {
            "registry": live_bundle["registry"],
            "classical": live_bundle["classical"],
            "families": live_bundle["families"],
        },
        live_bundle["locators"],
    )


def expect_fail(results: list[str], label: str, fn, needle: str) -> None:
    try:
        fn()
    except Invalid as exc:
        msg = str(exc)
        require(needle in msg, label + " failed with unexpected reason: " + msg)
        results.append("PASS " + label)
        return
    raise Invalid("self-test unexpectedly succeeded: " + label)


def run_self_tests(ctx: dict) -> list[str]:
    results: list[str] = []
    opening = ctx["opening"]
    ledger_text = ctx["ledger_text"]
    audited_97 = ctx["audited_97"]
    parsed = ctx["parsed"]
    decls = ctx["decls"]

    def mut_01() -> None:
        dropped = re.sub(r"^\|\s*`CC-16`[^\n]*\n", "", ledger_text, count=1, flags=re.M)
        parse_section6(dropped, audited_97, opening["registry"], decls)

    expect_fail(results, "control_01_lost_id_in_ledger", mut_01, "expected 97 rows")

    def mut_02() -> None:
        m = re.search(r"^\|\s*`CC-16`[^\n]*\n", ledger_text, flags=re.M)
        require(m is not None, "CC-16 row missing")
        duped = ledger_text[: m.end()] + m.group(0) + ledger_text[m.end() :]
        parse_section6(duped, audited_97, opening["registry"], decls)

    expect_fail(results, "control_02_duplicate_id_in_ledger", mut_02, "duplicate ID")

    def mut_03() -> None:
        parse_section6(ledger_text, audited_97[:-1], opening["registry"], decls)

    expect_fail(results, "control_03_skipped_unassessed_row", mut_03, "canonical 97-ID remainder")

    def mut_04() -> None:
        bad = clone_records(opening["registry"])
        bad["CC-16"]["status"] = "paper"
        verify_opening_baseline(bad)

    expect_fail(results, "control_04_stale_opening_status_count", mut_04, "opening status counts")

    def mut_05() -> None:
        bad_decls = dict(decls)
        first_decl = opening["registry"]["CC-24"]["lean"][0]
        del bad_decls[first_decl]
        verify_lean_and_proof_locators(opening["registry"], bad_decls, ["CC-24"])

    expect_fail(results, "control_05_missing_lean_declaration", mut_05, "missing declaration")

    def mut_06() -> None:
        bad_decls = dict(decls)
        first_decl = opening["registry"]["CC-24"]["lean"][0]
        bad_item = dict(bad_decls[first_decl])
        bad_item["line"] = 1
        bad_decls[first_decl] = bad_item
        verify_lean_and_proof_locators(opening["registry"], bad_decls, ["CC-24"])

    expect_fail(results, "control_06_broken_lean_line_locator", mut_06, "not found at")

    def mut_07() -> None:
        corrupted = re.sub(
            r"(\|\s*`CC-14`\s*\|\s*13\s*\|[^\n]*?\|\s*`paper`\s*\|\s*)`4`",
            r"\1`3`",
            ledger_text,
            count=1,
        )
        require(corrupted != ledger_text, "mut_07 regex failed to mutate Section 6 row")
        parse_section6(corrupted, audited_97, opening["registry"], decls)

    expect_fail(results, "control_07_dropped_lean_link_on_downgrade", mut_07, "Lean link count mismatch")

    def mut_08() -> None:
        corrupted = re.sub(
            r"(\|\s*`GF-490`\s*\|\s*54\s*\|\s*`hold`\s*\|\s*`downgrade_to_paper`\s*\|\s*)`downgrade_with_wording_repair`",
            r"\1`hold`",
            ledger_text,
            count=1,
        )
        parse_section6(corrupted, audited_97, opening["registry"], decls)

    expect_fail(results, "control_08_invalid_disposition_token", mut_08, "disposition does not match authenticated tally")

    def mut_09() -> None:
        corrupted = ledger_text.replace('input_sources = ["cult-claim-0002"]', 'input_sources = []')
        parse_repairs(corrupted, opening["registry"])

    expect_fail(results, "control_09_missing_surgical_repair_or_mismatch", mut_09, "CC-35 block missing cult-claim-0002")

    def mut_10() -> None:
        corrupted = ledger_text.replace("| **`BC-33`** |", "| **`BC-00`** |", 1)
        parse_benchmark_instructions(corrupted)

    expect_fail(results, "control_10_stale_benchmark_evidence_label", mut_10, "missing mandatory benchmark BC-33")

    def mut_11() -> None:
        bad_records = clone_records(opening["registry"])
        bad_records["GF-674"]["inputs"] = ["matching A2 upper law proved on paper."]
        verify_24_retained_drift(bad_records, ledger_text)

    expect_fail(results, "control_11_retained_24_drift_regression", mut_11, "GF-674 inputs missing")

    def mut_12() -> None:
        bad = clone_records(opening["registry"])
        bad["CC-27"]["status"] = "lean+paper"
        verify_opening_baseline(bad)

    expect_fail(results, "control_12_cc27_finite_only_overclaim", mut_12, "CC-27 must remain computation")

    def mut_13() -> None:
        corrupted = re.sub(
            r"(#### `GF-558`.*?)(- \*\*`statement` edit 1:\*\*.*?)(#### `GF-559`)",
            r"\1\3",
            ledger_text,
            count=1,
            flags=re.S,
        )
        require(corrupted != ledger_text, "mut_13 failed to delete GF-558 repair body")
        parse_repairs(corrupted, opening["registry"])

    expect_fail(results, "control_13_deleted_repair_body", mut_13, "GF-558: repair heading has no Before/After body")

    def mut_14() -> None:
        corrupted = re.sub(r"### 3\.5 .*?(?=### 3\.6)", "", ledger_text, count=1, flags=re.S)
        require("### 3.5" not in corrupted, "mut_14 failed to remove Section 3.5")
        parse_repairs(corrupted, opening["registry"])

    expect_fail(results, "control_14_removed_section_35", mut_14, "missing Section 3.5")

    def mut_15() -> None:
        long_blurb = "X" * 281
        corrupted = ledger_text.replace(
            "For prime p and 1 ≤ r ≤ p, an r-by-r Hankel matrix of scaled binary Taylor prefixes of ln 2 from p−r+1 minus any matrix with denominators coprime to p has determinant of p-adic valuation −r. The accompanying ζ(3) extension relies on Broadhurst’s preprint.",
            long_blurb,
            1,
        )
        require(corrupted != ledger_text, "mut_15 failed to replace GF-50 blurb")
        parse_repairs(corrupted, opening["registry"])

    expect_fail(results, "control_15_overlong_blurb", mut_15, "proposed blurb exceeds 280")

    def mut_16() -> None:
        corrupted = ledger_text.replace(
            "| `CC-16` | 13 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` |",
            "| `CC-16` | 13 | `retain` | `retain` | `downgrade_to_paper` |",
            1,
        )
        parse_section6(corrupted, audited_97, opening["registry"], decls)

    expect_fail(results, "control_16_altered_vote_cell", mut_16, "vote cells do not match authenticated tally")

    def mut_17() -> None:
        bad = clone_records(ctx["projected"]["registry"])
        bad["GF-112"]["proof"] = []
        verify_lean_and_proof_locators(bad, decls, ["GF-112"], True, True)

    expect_fail(results, "control_17_emptied_proof_list", mut_17, "expected nonempty proof list")

    def mut_18() -> None:
        bad = clone_records(ctx["projected"]["registry"])
        links = list(bad["GF-112"]["lean"])
        require(len(links) >= 2, "GF-112 needs two Lean links")
        links[1] = links[0]
        bad["GF-112"]["lean"] = links
        verify_lean_and_proof_locators(bad, decls, ["GF-112"], True, True)

    expect_fail(results, "control_18_duplicated_lean_link", mut_18, "duplicated Lean links")

    def mut_19() -> None:
        live = {
            "registry": clone_records(ctx["projected"]["registry"]),
            "locators": opening["locators"],
            "classical": copy.deepcopy(ctx["projected"]["classical"]),
            "families": copy.deepcopy(ctx["projected"]["families"]),
            "barriers": copy.deepcopy(ctx["projected"]["barriers"]),
        }
        live["registry"]["GF-23"]["statement"] = "false"
        compare_historical(live["registry"], ctx["projected"]["registry"], sorted(opening["registry"], key=nat_key))

    expect_fail(results, "control_19_altered_unedited_statement", mut_19, "integrated field mismatch on GF-23.statement")

    def mut_20() -> None:
        corrupted = ledger_text.replace(
            '| **`BC-33`** | `docs/benchmarks/classical-constants.toml` | `GF-469`, `GF-483` | `1` `lean` (`GF-01`), `9` `paper` (`0` `lean+paper`; `notes` explicitly states digit positions/non-disjunctivity are read off in writing) | Change `evidence = "lean+paper"` → `"paper"` |',
            '| **`BC-33`** | `docs/benchmarks/classical-constants.toml` | `GF-469`, `GF-483` | `1` `lean` (`GF-01`), `9` `paper` (`0` `lean+paper`; `notes` explicitly states digit positions/non-disjunctivity are read off in writing) | leave unchanged |',
            1,
        )
        require(corrupted != ledger_text, "mut_20 failed to replace BC-33 instruction")
        parse_benchmark_instructions(corrupted)

    expect_fail(results, "control_20_replaced_benchmark_instruction", mut_20, "BC-33: benchmark change instruction missing or replaced")

    live_proj = {
        "registry": clone_records(ctx["projected"]["registry"]),
        "locators": dict(opening["locators"]),
        "classical": copy.deepcopy(ctx["projected"]["classical"]),
        "families": copy.deepcopy(ctx["projected"]["families"]),
        "barriers": copy.deepcopy(ctx["projected"]["barriers"]),
    }
    synth = copy.deepcopy(live_proj["registry"]["GF-23"])
    synth["id"] = "GF-723"
    live_proj["registry"]["GF-723"] = synth
    live_proj["locators"]["GF-723"] = "docs/registry/GF.toml:1"
    for entry in live_proj["classical"]["constant"]:
        if entry["id"] in ("BC-01", "BC-02", "BC-04"):
            entry["registry_ids"].append("GF-723")
    run_integrated_mode(ctx, live_proj)
    results.append("PASS control_21_integrated_projection_with_new_id")

    def mut_22() -> None:
        bad = copy.deepcopy(live_proj)
        bad["registry"]["GF-112"]["proof"] = []
        compare_historical(bad["registry"], ctx["projected"]["registry"], sorted(opening["registry"], key=nat_key))

    expect_fail(results, "control_22_integrated_empty_proof", mut_22, "integrated field mismatch on GF-112.proof")
    # Set up mutations outside expect_fail. Only the production validator
    # may supply the matching rejection.
    changed = ledger_text.replace("and subadditive (Δ(x + y) ≤ Δ(x) + Δ(y))", "", 1)
    require(changed != ledger_text, "GF-199 premise mutation failed")
    expect_fail(results, "control_23_missing_premise", lambda: verify_ledger(changed), "unapproved ledger change")

    bad = copy.deepcopy(live_proj)
    bad["registry"]["GF-23"]["improves"] = []
    expect_fail(results, "control_24_changed_dependency", lambda: run_integrated_mode(ctx, bad),
                "integrated field mismatch on GF-23.improves")

    for label, bid, field in (
        ("25_stale_evidence", "BC-33", "evidence"),
        ("26_changed_status", "BC-41", "full_normality"),
        ("27_lost_prose", "BC-50", "notes"),
        ("28_lost_link", "BC-01", "registry_ids"),
    ):
        bad = copy.deepcopy(live_proj)
        row = next(r for r in bad["classical"]["constant"] if r["id"] == bid)
        if field == "registry_ids":
            row[field].pop(0)
        else:
            row[field] = "lean+paper" if field == "evidence" else "changed"
        expect_fail(results, "control_" + label, lambda: run_integrated_mode(ctx, bad),
                    bid + " benchmark record mismatch")

    bad = copy.deepcopy(live_proj)
    next(r for r in bad["barriers"]["barrier"] if r["id"] == "BA-249")["statement"] = "reversed"
    expect_fail(results, "control_29_changed_companion", lambda: run_integrated_mode(ctx, bad),
                "BA-249 atlas record mismatch")

    bad = copy.deepcopy(opening)
    bad["registry"]["GF-112"]["lean"].reverse()
    require(detect_mode(bad, opening) == "integrated", "automatic mode ignored changed links")
    results.append("PASS control_30_opening_link_drift")
    for key, field in (
        ("LS-35", "title"),
        ("GF-684", "scope"),
    ):
        bad = copy.deepcopy(live_proj)
        bad["registry"][key][field] = opening["registry"][key][field]
        expect_fail(results, "control_reverted_" + key, lambda: run_integrated_mode(ctx, bad),
                    "integrated field mismatch on " + key + "." + field)
    for path, kind in (("docs/benchmarks/open-problems.toml", "problem"),
                       ("docs/benchmarks/occurrence-benchmarks.toml", "occurrence")):
        mutated = load_toml_bytes(git_show(path))
        mutated[kind][0]["status"] = "changed"
        expect_fail(results, "control_changed_" + kind, lambda: compare_fixed_roster(path, mutated),
                    path + " differs from the opening roster")
    return results


def print_receipt(ctx: dict, mode: str, self_test_lines: list[str]) -> None:
    opening = ctx["opening"]
    opening_counts = status_counts(opening["registry"])
    agree_total = sum(v for (a, b), v in ctx["vote_matrix"].items() if a == b)
    differ_total = sum(v for (a, b), v in ctx["vote_matrix"].items() if a != b)
    require(agree_total == 63 and differ_total == 34, "unexpected vote split")
    preserved_97_decls = sum(ctx["parsed"][rid]["lean_count"] for rid in ctx["audited_97"])
    retained_24_decls = sum(len(opening["registry"][rid]["lean"]) for rid in ctx["retained_24"])

    print("PHASE 100 TRACK E TWO-READER HISTORICAL LEAN+PAPER REMAINDER ADJUDICATION")
    print("APPROVED_LEDGER_SHA256=" + LEDGER_SHA256)
    print("OPENING_BASELINE=" + OPENING_REV)
    print("MODE=" + mode)
    print("OPENING_REGISTRY_TOTAL=" + str(len(opening["registry"])))
    print("OPENING_STATUS_LEAN=" + str(opening_counts["lean"]))
    print("OPENING_STATUS_LEAN_PLUS_PAPER=" + str(opening_counts["lean+paper"]))
    print("OPENING_STATUS_PAPER=" + str(opening_counts["paper"]))
    print("OPENING_STATUS_COMPUTATION=" + str(opening_counts["computation"]))
    print(
        "HISTORICAL_QUEUE_RECONCILIATION=225 "
        "(phase99_audited=" + str(len(ctx["retained_24"]) + len(ctx["moved_104"])) + ", "
        "phase99_moved_to_paper=" + str(len(ctx["moved_104"])) + ", "
        "phase99_retained=" + str(len(ctx["retained_24"])) + ", "
        "phase100_audited=" + str(len(ctx["audited_97"])) + ", "
        "unassessed=0)"
    )
    print(
        "LEAN_DECLARATION_LOCATORS_VERIFIED=" + str(ctx["decl_checks"]) + " "
        "(active_lean_and_mixed=" + str(ctx["decl_checks_304"]) + ", phase99_downgraded_preserved=" + str(ctx["decl_checks_104"]) + ", "
        "phase100_97_preserved=" + str(preserved_97_decls) + ")"
    )
    print("PROOF_FILES_VERIFIED=" + str(ctx["proof_checks"]))
    print("RETAINED_24_DRIFT_AUDIT=PASS (rows=" + str(len(ctx["retained_24"])) + ", lean_decls=" + str(retained_24_decls) + ")")
    print("OPENING_SOURCE_FINGERPRINTS_LF_SHA256:")
    for rel, expected in OPENING_HASHES.items():
        actual = sha256_lf_short_bytes(git_show(rel))
        require(actual == expected, "opening fingerprint mismatch for " + rel)
        print("  " + rel + "=" + actual)
    print("LIVE_DECLARATIONS_JSON=" + sha256_lf_short(REPO.joinpath("docs/data/declarations.json")))
    print("COVERAGE_FINGERPRINTS_LF_SHA256:")
    for rel in (
        "notes/phase100/Coverage/README.md",
        "notes/phase100/Coverage/ChangeLedger.md",
    ):
        print("  " + rel + "=" + sha256_lf_short(REPO.joinpath(rel)))

    print("TWO_READER_VOTE_MATRIX_97:")
    print("  AGREEMENTS_TOTAL=" + str(agree_total))
    print("  DIFFERENCES_TOTAL=" + str(differ_total))
    for ra in VALID_READER_VOTES:
        for rb in VALID_READER_VOTES:
            cnt = ctx["vote_matrix"].get((ra, rb), 0)
            if cnt > 0:
                print("  A_" + ra + "__B_" + rb + "=" + str(cnt))

    print("FINAL_ADJUDICATED_DISPOSITION_COUNTS_97:")
    for key in (
        "retain",
        "retain_with_wording_repair",
        "downgrade_to_paper",
        "downgrade_with_wording_repair",
        "hold",
        "unassessed",
    ):
        print("  " + key + "=" + str(EXPECTED_DISPOSITION_COUNTS[key]))
    print("SCOPE_LABEL_ALIGNMENTS_20=" + str(EXPECTED_SCOPE_LABEL_ALIGNMENTS))
    print("ATLAS_ALIGN_TO_PAPER_27=" + ",".join(ATLAS_ALIGN_TO_PAPER))
    print("ATLAS_STAY_LEAN_SUPPORTED_2=" + ",".join(ATLAS_STAY_MIXED))

    print("HISTORICAL_STATUS_COUNTS_" + ("VERIFIED" if mode == "integrated" else "PROJECTED") + ":")
    print("  STATUS_LEAN=" + str(EXPECTED_POST_STATUS_COUNTS["lean"]))
    print(
        "  STATUS_LEAN_PLUS_PAPER=" + str(EXPECTED_POST_STATUS_COUNTS["lean+paper"]) + " "
        "(phase99_retained=24, phase100_retained=9)"
    )
    print("  STATUS_PAPER=" + str(EXPECTED_POST_STATUS_COUNTS["paper"]) + " (delta=+88)")
    print("  STATUS_COMPUTATION=" + str(EXPECTED_POST_STATUS_COUNTS["computation"]))

    print("MANDATORY_BENCHMARK_EVIDENCE_ALIGNMENTS_9=" + ",".join(MANDATORY_BENCHMARK_ALIGNMENTS))
    print("RETAINED_BENCHMARK_LEAN_PLUS_PAPER=" + ",".join(RETAINED_BENCHMARK_MIXED) + ",EOP-08")
    print("VERBATIM_SURGICAL_REPAIR_ROWS_35=" + ",".join(WORDING_REPAIR_IDS))
    print("RETAINED_PHASE99_24_IDS=" + ",".join(ctx["retained_24"]))

    print("AUDITED_97_LEDGER:")
    for rid in ctx["audited_97"]:
        it = ctx["parsed"][rid]
        print(
            "  " + rid + "\tphase=" + it["phase"] + "\tA=" + it["reader_a"] + "\tB=" + it["reader_b"] + "\t"
            "decision=" + it["disposition"] + "\tstatus=" + it["prior_status"] + "->" + it["final_status"] + "\t"
            "reg=" + opening["locators"][rid] + "\tlean=" + it["lean_loc"] + "(n=" + str(it["lean_count"]) + ")"
        )

    print("MUTATION_SELF_TESTS:")
    for line in self_test_lines:
        print("  " + line)
    print("SELF_TESTS_PASSED=" + str(len(self_test_lines)))
    print("STATUS=OK")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Phase 100 Track E 97-row historical lean+paper adjudicator.")
    parser.add_argument("--self-test", action="store_true", help="Run fail-closed mutation self-tests.")
    parser.add_argument("--mode", choices=("auto", "opening", "integrated"), default="integrated")
    args = parser.parse_args(argv)

    audit_self_ast_and_lf()
    opening = load_opening_bundle()
    live = None if args.mode == "opening" else load_live_bundle()
    mode = detect_mode(live, opening) if args.mode == "auto" else args.mode

    ctx = {
        "opening": opening,
        "phase_map": load_phases(),
        "decls": load_declarations(),
        "ledger_text": COV_DIR.joinpath("ChangeLedger.md").read_text(encoding="utf-8"),
        "projected": None,
    }
    run_opening_mode(ctx)
    if mode == "integrated":
        run_integrated_mode(ctx, live)

    self_test_lines = run_self_tests(ctx)
    require(len(self_test_lines) == 34, "expected 34 self-tests, got " + str(len(self_test_lines)))

    if args.self_test:
        print("PHASE 100 TRACK E COVERAGE SELF-TESTS")
        for line in self_test_lines:
            print(line)
        print("SELF_TESTS_PASSED=" + str(len(self_test_lines)))
        return 0

    print_receipt(ctx, mode, self_test_lines)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
