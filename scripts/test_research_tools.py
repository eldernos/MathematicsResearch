import json
import subprocess
import sys
import tempfile
import unittest
from fractions import Fraction
from itertools import product
from pathlib import Path

from research_tools import (
    analyze_arrivals, analyze_carry_closure, analyze_digits, analyze_frontier,
    analyze_naf_block_floor, analyze_signed_borrow_closure, arrival_example,
    extreme_discrepancy, frontier_example, verify_stationary,
)


class ResearchToolsTests(unittest.TestCase):
    def test_finite_counts_and_precision_bounds(self):
        result = analyze_digits("00101101", 2, 3, 4)
        self.assertEqual(result["words"][2]["counts"], {"00": 1, "01": 3, "10": 2, "11": 1})
        self.assertEqual(result["words"][2]["frequencies"]["01"], Fraction(3, 7))
        self.assertEqual(result["words"][2]["collision_probability"], Fraction(15, 49))
        low, high = result["orbit"]["true_extreme_discrepancy_bounds"]
        for tail in range(17):
            number = Fraction(45, 256) + Fraction(tail, 17 * 256)
            points = [(number * 2**shift) % 1 for shift in range(5)]
            self.assertLessEqual(low, extreme_discrepancy(points))
            self.assertLessEqual(extreme_discrepancy(points), high)
        self.assertEqual(analyze_digits("0", 2, None, None)["words"][1]["counts"], {"0": 1})
        with self.assertRaises(ValueError):
            analyze_digits("012", 2, 2, None)

    def test_extreme_discrepancy_all_equal_and_equal_grid(self):
        self.assertEqual(extreme_discrepancy([Fraction(1, 2)] * 4), 1)
        self.assertEqual(extreme_discrepancy([Fraction(index, 4) for index in range(4)]), Fraction(1, 4))

    def test_stationary_primal_and_dual(self):
        record = {"radix": 2, "width": 2, "bounds": [{"word": "01", "lower": "1/4"}],
                  "law": {"00": "1/2", "01": "1/4", "10": "1/4"},
                  "claim": {"type": "minimum", "word": "10", "value": "1/4",
                            "equalities": [0, 1], "inequalities": [1]}}
        self.assertEqual(verify_stationary(record)["minimum"], Fraction(1, 4))
        record["claim"]["equalities"][1] = 0
        with self.assertRaises(AssertionError):
            verify_stationary(record)
        record["claim"] = {"type": "feasible"}
        record["law"] = {"00": "1/2", "01": "1/2"}
        with self.assertRaises(AssertionError):
            verify_stationary(record)

    def test_stationary_infeasible(self):
        record = {"radix": 2, "width": 1, "bounds": [{"word": "0", "lower": "3/4"},
                                                      {"word": "1", "lower": "3/4"}],
                  "claim": {"type": "infeasible", "equalities": [-1], "inequalities": [1, 1]}}
        self.assertEqual(verify_stationary(record)["contradiction"], Fraction(1, 2))
        record["claim"]["inequalities"][1] = -1
        with self.assertRaises(AssertionError):
            verify_stationary(record)

    def test_frontier_forced_and_ambiguous_words(self):
        result = analyze_frontier([Fraction(0), Fraction(1, 4)], 2, 1)
        self.assertEqual(result["levels"][1]["allowed_words"], ["0", "1"])
        self.assertIsNone(result["levels"][1]["forced_word"])
        self.assertEqual(result["levels"][1]["prefix_corrections"], [0, 1])
        for example in ("cycle", "champernowne", "ln2"):
            result = analyze_frontier(frontier_example(example, 8), 2, 2)
            self.assertIsNotNone(result["levels"][3]["forced_word"])
            for row in result["levels"]:
                self.assertLessEqual(row["scaled_residual_bounds"][1], Fraction(1, 2))
        with self.assertRaises(ValueError):
            analyze_frontier([Fraction(0), Fraction(1)], 2, 1)

    def test_carries_and_exact_conservation_across_radices(self):
        result = analyze_arrivals([1, 2], 2, 1)
        self.assertEqual(result["coincident_columns"], [1])
        self.assertEqual(result["columns"][0]["arrivals"], [[1, 1], [2, 1]])
        self.assertEqual(result["integer_part_decimal"], "1")
        self.assertEqual(result["fraction_digits"], "00")
        for radix, stretch, coefficients in product((2, 3, 36), (1, 3), ((0, 0), (489, 9, 203), (3, 5))):
            result = analyze_arrivals(coefficients, radix, stretch)
            expected = sum(Fraction(value, radix**(stretch * i)) for i, value in enumerate(coefficients, 1))
            self.assertEqual(result["exact_sum"], expected)
        self.assertEqual(arrival_example("squarefree", 8), [1, 2, 2, 2, 2, 4, 2, 2])

    def test_carry_and_signed_borrow_closure(self):
        res_open = analyze_carry_closure(3, "1339103/2000000", "1339116/2000000", test_simple_normal=True)
        self.assertTrue(res_open["feasible"])
        self.assertEqual(res_open["f1_bounds"][1], Fraction(334779, 500000))
        self.assertTrue(res_open["simple_normality"]["feasible"])

        res_sep = analyze_carry_closure(
            3, "1339103/2000000", "1339116/2000000", p_ge2="17/100", test_simple_normal=True
        )
        self.assertFalse(res_sep["simple_normality"]["feasible"])
        self.assertGreater(res_sep["simple_normality"]["contradiction"], 0)

        res_sb = analyze_signed_borrow_closure("1339116/1000000", 3, "908184/3000000", test_simple_normal=True)
        self.assertTrue(res_sb["simple_normality"]["feasible"])
        self.assertEqual(res_sb["simple_normality"]["min_borrow"], Fraction(13407, 250000))

        res_sb_sep = analyze_signed_borrow_closure(
            "1339116/1000000", 3, "908184/3000000", borrow_hi="53/1000", test_simple_normal=True
        )
        self.assertFalse(res_sb_sep["simple_normality"]["feasible"])

    def test_naf_block_floor(self):
        for length, expected in ((2, Fraction(1, 4)), (3, Fraction(1, 4)), (4, Fraction(9, 32)), (12, Fraction(2579, 8192))):
            res = analyze_naf_block_floor(length)
            self.assertEqual(res["floor_per_bit"], expected)
        res_excl = analyze_naf_block_floor(4, signed_density="1/4")
        self.assertTrue(res_excl["base_power_simple_normality_excluded"])
        self.assertEqual(res_excl["margin"], Fraction(1, 32))
        res_edge = analyze_naf_block_floor(2, signed_density="1/4")
        self.assertFalse(res_edge["base_power_simple_normality_excluded"])

    def test_cli_outputs_and_malformed_certificate(self):
        script = Path(__file__).with_name("research_tools.py")
        command = [sys.executable, "-B", str(script)]
        result = subprocess.run([*command, "digits", "01"], check=True, capture_output=True, text=True)
        self.assertEqual(json.loads(result.stdout)["words"]["1"]["collision_probability"], "1/2")
        cl = subprocess.run(
            [*command, "closure", "--mode", "carry", "--p-ge2", "17/100", "--test-simple-normal"],
            check=True, capture_output=True, text=True,
        )
        self.assertFalse(json.loads(cl.stdout)["simple_normality"]["feasible"])
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "invalid.json"
            path.write_text("[]", encoding="utf-8")
            result = subprocess.run([*command, "stationary", str(path)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 2)
        self.assertIn("JSON object", result.stderr)


if __name__ == "__main__":
    unittest.main()
