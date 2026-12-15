"""Regression checks for the four public benchmark views of the Lambert laws."""
import copy
from pathlib import Path
import tomllib
import unittest

import portal

ROOT = Path(__file__).resolve().parents[1]


def records(path, section):
    data = tomllib.loads((ROOT / "docs" / path).read_text(encoding="utf-8"))
    return {r["id"]: r for r in data[section]}


def validate(constants, families, occurrences, problems, results):
    def require(condition, label):
        if not condition:
            raise ValueError(label)

    for i in range(51, 59):
        result = results[f"CC-{i}"]
        require(result["status"] == "paper" and any("Ringer" in s for s in result["inputs"]), "credit")
        require(all((ROOT / f).is_file() for f in result["proof"]), "proof path")
    for cid in ("BC-37", "BC-38", "BC-39"):
        row = constants[cid]
        require(row["cohort"] == "unresolved" and row["radices_scope"] == "base 2", "cohort")
        for prop, value in (
            ("full_normality", "proved_nonnormal"),
            ("simple_normality", "proved_not_simply_normal"),
            ("disjunctivity", "proved_disjunctive"),
            ("digit_frequency_status", "exact_law"),
            ("discrepancy_status", "strict_upper_bound"),
        ):
            require(row[prop] == value and any(
                r["property"] == prop and r["status"] == value and r["radix"] == "base 2"
                for r in row["radix_results"]
            ), prop)
        require({"CC-51", "CC-52", "GF-134"} <= set(row["registry_ids"]), "scope")
    for fid in ("BF-18", "BF-26"):
        row = families[fid]
        require(row["full_normality"] == "partial" and "CC-54" in row["registry_ids"], fid)
    ob = occurrences["OB-27"]
    require(ob["exact_limiting_frequency"] == "Proved" and "CC-51" in ob["registry_ids"]
            and ob["alignment_scope"] == "overlapping" and "GF-134" in ob["gap_bounds"], "OB-27")
    card = problems["EOP-06"]
    require(card["project_status"] == "Resolved in written proof" and not card["open_part"]
            and "CC-52" in card["registry_ids"] and "BC-37" in card["bc_ids"], "EOP-06")
    partial = problems["EOP-15"]
    require(partial["project_status"] == "Partially resolved" and partial["open_part"]
            and "CC-55" in partial["registry_ids"], "EOP-15")


class LambertStatus(unittest.TestCase):
    def test_result_sources_and_scope(self):
        results, papers = portal.load_registry()
        self.assertEqual(portal.paper_of("CC-01", papers)["number"], "V")
        self.assertEqual(portal.paper_of("CC-49", papers)["number"], "IX")
        for r in results:
            if r["id"] in {f"CC-{i}" for i in range(51, 59)}:
                self.assertIsNone(portal.paper_of(r["id"], papers))
                names = [portal.nice_name(path) for path in r["proof"]]
                self.assertEqual(len(names), len(set(names)))
                self.assertNotIn("README.md", names)

    def test_property_credit(self):
        constants, _ = portal.load_benchmarks()
        by_id = {r["id"]: r for r in constants["constant"]}
        for key in ("BC-37", "BC-39"):
            self.assertEqual(portal.bench_property_evidence(by_id[key], "full_normality"), "external")
            self.assertEqual(portal.bench_property_evidence(by_id[key], "digit_frequency_status"), "external")
        self.assertEqual(portal.bench_property_evidence(by_id["BC-38"], "full_normality"), "paper")
        self.assertEqual(portal.bench_property_evidence(by_id["BC-39"], "simple_normality"), "paper")
        counts = portal.bench_cohort_counts(constants["constant"])
        _, _, _, local, external = next(r for r in counts if r[0].startswith("Objective 2"))
        self.assertIn(by_id["BC-39"], local)
        self.assertIn(by_id["BC-37"], external)
        self.assertEqual(records("benchmarks/occurrence-benchmarks.toml", "occurrence")["OB-27"]["evidence"],
                         "Paper proof")

    def test_partial_families_and_method_only_barrier(self):
        constants = records("benchmarks/classical-constants.toml", "constant")
        for key in ("BC-42", "BC-43"):
            self.assertEqual(constants[key]["full_normality"], "open")
            self.assertEqual(constants[key]["digit_frequency_status"], "open")
        self.assertIn("GF-74", constants["BC-43"]["registry_ids"])
        self.assertEqual(constants["BC-43"]["barrier_status"], "barrier_proved")
        families = records("benchmarks/arithmetic-families.toml", "family")
        for key in ("BF-18", "BF-26"):
            self.assertIn("CC-57", families[key]["registry_ids"])
            self.assertEqual(families[key]["full_normality"], "partial")
        self.assertIn("CC-58", families["BF-26"]["registry_ids"])
        self.assertNotIn("CC-58", families["BF-18"]["registry_ids"])
        card = records("benchmarks/open-problems.toml", "problem")["EOP-15"]
        self.assertIn("nonzero integer s", card["resolved_part"])
        self.assertTrue(card["open_part"])

    def test_links_and_false_upgrades(self):
        data = [
            records("benchmarks/classical-constants.toml", "constant"),
            records("benchmarks/arithmetic-families.toml", "family"),
            records("benchmarks/occurrence-benchmarks.toml", "occurrence"),
            records("benchmarks/open-problems.toml", "problem"),
            records("registry/CC.toml", "result"),
        ]
        validate(*data)
        for i, key, attr, wrong in (
            (0, "BC-37", "full_normality", "open"),
            (0, "BC-38", "simple_normality", "open"),
            (0, "BC-39", "digit_frequency_status", "nontrivial_bound"),
            (0, "BC-37", "discrepancy_status", "exact_positive"),
            (1, "BF-18", "full_normality", "proved_normal"),
            (1, "BF-26", "registry_ids", []),
            (2, "OB-27", "exact_limiting_frequency", "Open"),
            (3, "EOP-06", "project_status", "Resolved with formal proof"),
            (3, "EOP-15", "open_part", ""),
            (4, "CC-51", "inputs", []),
            (4, "CC-52", "proof", ["notes/phase69/absent.md"]),
        ):
            with self.subTest(key=key, attr=attr):
                broken = copy.deepcopy(data)
                broken[i][key][attr] = wrong
                with self.assertRaises(ValueError):
                    validate(*broken)


if __name__ == "__main__":
    unittest.main()
