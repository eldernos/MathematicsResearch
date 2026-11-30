"""Regressions for observable references, boundary digits and exact checks."""

import unittest
import tomllib
from fractions import Fraction
from pathlib import Path

import phase31_entropy_transfer as info
from phase31_guarded_translations import word

ROOT = Path(__file__).resolve().parents[1]


class InnovationInformationTests(unittest.TestCase):
    def test_observable_links_and_required_scope(self):
        atlas = ROOT / "docs" / "atlas"
        series = tomllib.loads((atlas / "convergence-frontiers.toml").read_text(encoding="utf8"))
        barriers = tomllib.loads((atlas / "barriers.toml").read_text(encoding="utf8"))
        result_ids = set()
        for file in (ROOT / "docs" / "registry").glob("*.toml"):
            results = tomllib.loads(file.read_text(encoding="utf8")).get("result", [])
            result_ids.update(r["id"] for r in results)
        frontier_ids = {r["id"] for r in series["frontier"]}
        barrier_ids = {r["id"] for r in barriers["barrier"]}
        records = series["observable"]
        self.assertEqual(len({r["id"] for r in records}), len(records))
        for record in records:
            with self.subTest(record=record["id"]):
                self.assertRegex(record["id"], r"^CO-[0-9]{2}$")
                for field in ("name", "definition", "calibration", "dependence", "transfer",
                              "count_required", "controls", "countermodels", "evidence", "limits"):
                    self.assertTrue(record[field].strip(), field)
                for field, valid in (("frontier_ids", frontier_ids), ("registry_ids", result_ids),
                                     ("barrier_ids", barrier_ids)):
                    self.assertTrue(record[field])
                    self.assertLessEqual(set(record[field]), valid)
                self.assertTrue((ROOT / record["reference"]).is_file())

    def test_first_and_last_walsh_coordinate_can_coincide(self):
        # At length one the first and last bit designate one coordinate.
        info.measure([1, 0, 0, 0], [1, 0, 0, 0], 2, 1, 1)

    def test_addition_and_subtraction_need_different_guards(self):
        y, z = Fraction(7, 32), Fraction(1, 32)
        self.assertEqual(word(2, z, 0, 4), 0)
        self.assertEqual(word(2, y, 2, 2), 3)
        self.assertNotEqual(word(2, y + z, 0, 2), word(2, y, 0, 2))
        self.assertEqual(word(2, y - z, 0, 2), word(2, y, 0, 2))
