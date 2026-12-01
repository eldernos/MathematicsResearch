#!/usr/bin/env python3
"""Check Phase 35 constraint references and coverage of the fixed roster."""

from pathlib import Path
import re
import tomllib


ROOT = Path(__file__).resolve().parent.parent
PHASE = ROOT / "notes" / "phase35"
EVIDENCE = {
    "Kernel-verified", "Lean-supported paper proof", "Paper proof", "Finite certificate",
    "Conditional", "External input", "Open",
}
EDGES = {"combine", "compatible", "conditional", "equivalence", "obstruction"}
FIELDS = {
    "id", "object", "radix", "clock", "observable", "quantifiers", "statement", "evidence", "registry", "proof",
}


def load(path):
    return tomllib.loads(path.read_text(encoding="utf-8"))


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def main():
    inventory = load(PHASE / "constraint-inventory.toml")
    require(inventory["schema_version"] == 1, "Unknown constraint inventory schema")
    require(re.fullmatch(r"[0-9a-f]{40}", inventory["baseline"]), "Invalid baseline commit")
    registry_ids = {
        row["id"]
        for path in (ROOT / "docs" / "registry").glob("*.toml")
        for row in load(path).get("result", [])
    }
    record_ids = set()
    for record in inventory["constraint"]:
        identifier = record["id"]
        require(identifier not in record_ids, f"Duplicate constraint {identifier}")
        record_ids.add(identifier)
        require(set(record) == FIELDS, f"Incorrect constraint fields for {identifier}")
        require(all(isinstance(record[field], str) and record[field].strip() for field in FIELDS - {"registry"}),
                f"Missing constraint context for {identifier}")
        require(record["evidence"] in EVIDENCE, f"Unknown evidence label for {identifier}")
        require(record["registry"] and set(record["registry"]) <= registry_ids,
                f"Invalid registry reference for {identifier}")
        require((ROOT / record["proof"].split("#", 1)[0]).is_file(), f"Missing proof for {identifier}")
    for edge in inventory["edge"]:
        require(set(edge) == {"kind", "from", "to", "condition"}, "Incorrect edge fields")
        require(edge["kind"] in EDGES, "Unknown edge kind")
        require(edge["from"] and set(edge["from"]) <= record_ids and edge["to"] in record_ids,
                f"Unknown endpoints for edge to {edge['to']}")
        require(edge["condition"].strip(), "Missing compatibility condition")
    roster = load(ROOT / "docs" / "benchmarks" / "classical-constants.toml")["constant"]
    scan = (PHASE / "classical-compatibility.md").read_text(encoding="utf-8")
    covered = re.findall(r"^- (BC-\d\d), ", scan, re.MULTILINE)
    require(sorted(covered) == sorted(row["id"] for row in roster), "Classical scan does not match the fixed roster")
    print(f"Validated {len(record_ids)} constraints, {len(inventory['edge'])} compatibility edges, and {len(covered)} benchmarks.")


if __name__ == "__main__":
    main()
