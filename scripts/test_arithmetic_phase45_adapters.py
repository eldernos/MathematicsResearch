"""Exact replay and scratch-only suite checks for Phase 45 Track S."""

import ast
from contextlib import closing
from copy import deepcopy
from fractions import Fraction as F
from math import factorial, floor, isqrt
from pathlib import Path
import sqlite3
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from arithmetic_engine.catalogue import Catalogue
from arithmetic_engine.config import Config
from arithmetic_engine.phase45_adapters import PHASE45_ADAPTERS
from arithmetic_engine.phase45_suites import manifest, run_suite
from arithmetic_engine.verifier import PHASE44_BASE_CHECKER, ROOT, certify, decode, encode, fingerprint, replay


CASES = {
    "phase45-polynomial-order": dict(base=2, coefficients=[0, 0, 0], irrational=[2, 3, 24]),
    "phase45-lambert-chain": dict(base=2, chain=[2, 4, 8, 16, 32, 64], width=4),
    "phase45-arithmetic-balance": dict(length=64, moment=3, width=4),
    "phase45-stoneham": dict(b=2, c=3, B=3, level=2, width=2),
    "phase45-factorial": dict(terms=[[1, -1]], count=8),
    "phase45-log-nullspace": next(row["input"] for row in reversed(manifest()["baseline"]["bounds"])
                                 if row["adapter"] == "phase45-log-nullspace"),
}


class Phase45Adapters(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = dict(revision="1" * 40, checker_sha256=fingerprint(), dirty_scripts=False)

    def check(self, key, spec=None):
        adapter = f"phase45-{key}"
        return certify(adapter, CASES[adapter] if spec is None else spec, self.source)["result"]

    def test_exact_ast_and_runtime_replay(self):
        sources = [ROOT / "scripts/arithmetic_engine" / file for file in ("phase45_adapters.py", "phase45_suites.py")]
        for path in sources:
            for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
                if isinstance(node, ast.Constant):
                    self.assertNotIn(type(node.value), (float, complex))
                if isinstance(node, ast.Name):
                    self.assertNotIn(node.id, {"float", "complex", "round", "eval", "exec"})
                if path.name == "phase45_adapters.py":
                    self.assertNotIsInstance(node, ast.Div)
        traced = {path.name for path in sources} | {"phase45_ab_wrap_recurrence_sol.py", "phase44_wildcard_sol.py",
                                                    "log_nullspace.py", "verifier.py"}

        def trace(frame, event, value):
            if Path(frame.f_code.co_filename).name not in traced:
                return None
            if event == "line":
                for local in frame.f_locals.values():
                    self.assertNotIn(type(local), (float, complex))
            elif event == "return":
                self.assertNotIn(type(value), (float, complex))
            return trace

        self.assertEqual(CASES.keys(), PHASE45_ADAPTERS.keys())
        for adapter, spec in CASES.items():
            with self.subTest(adapter=adapter):
                previous = sys.gettrace()
                sys.settrace(trace)
                try:
                    certificate = decode(encode(certify(adapter, spec, self.source)))
                    self.assertEqual(replay(certificate)["status"], "verified")
                finally:
                    sys.settrace(previous)
                tampered = deepcopy(certificate)
                tampered["result"]["witness"]["unverified"] = True
                with self.assertRaisesRegex(ValueError, "differs from exact replay"):
                    replay(tampered)
                invalid = dict(spec)
                invalid[next(iter(spec))] = 1.0
                with self.assertRaises(ValueError):
                    certify(adapter, invalid, self.source)
                with self.assertRaisesRegex(ValueError, "unavailable"):
                    certify(adapter, spec, dict(self.source, checker_sha256=PHASE44_BASE_CHECKER))

    def test_polynomial_orders(self):
        for spec, order in (
            (dict(base=2, coefficients=[0, "1/4"]), 2),
            (dict(base=2, coefficients=[0, 0, "1/4"], irrational=[1, 2, 4]), 2),
            (dict(base=2, coefficients=[0, 0, 0], irrational=[2, 2, 4]), 3),
            (CASES["phase45-polynomial-order"], 4),
            (dict(base=3, coefficients=[0, 0, 0, 0], irrational=[3, 2, 4]), 4),
        ):
            with self.subTest(spec=spec):
                result = self.check("polynomial-order", spec)
                self.assertEqual(result["exact_normality_order"], order)
                self.assertEqual(result["witness"]["contrast"]["width"], order + 1)
        recoded = self.check("polynomial-order", dict(base=2, coefficients=["3/4"]))
        self.assertTrue(recoded["witness"]["greedy_recoding"])
        self.assertEqual(recoded["witness"]["contrast"]["frequency"], 1)

    def test_polynomial_mixed_leading_coefficient(self):
        spec = dict(base=2, coefficients=[0, 0, "1/3"], irrational=[2, 2, 4], max_order=4)
        certificate = certify("phase45-polynomial-order", spec, self.source)
        result = certificate["result"]
        self.assertEqual(result["exact_normality_order"], 3)
        self.assertEqual(result["witness"]["uniform_widths"], [1, 2, 3])
        contrast = result["witness"]["contrast"]
        self.assertEqual((contrast["width"], contrast["word"]), (4, 0))
        # Theorem 1.3, with even floor(4α) and τ = sqrt(2) - 2/3 in (2/3, 1).
        self.assertEqual(contrast["frequency_in_root_basis"], (F(-10, 9), F(10, 3)))
        self.assertEqual(replay(decode(encode(certificate)))["status"], "verified")

        scale = 2**64
        root = isqrt(2 * scale**2)
        denominator = 12 * scale
        sample, count, word = 100_000, 0, 0
        for n in range(sample + 3):
            lower = 2 * n**2 * (4 * scale + 3 * root)
            self.assertEqual(lower // denominator, (lower + 6 * n**2) // denominator)
            word = (2 * word + lower // denominator % 2) % 16
            count += n >= 3 and word == 0
        expected = F(-10, 9) + F(5 * root, 6 * scale)
        self.assertLess(abs(F(count, sample) - expected), F(1, 250))

    def test_chain_matches_literal_prefix_and_grid(self):
        spec = CASES["phase45-lambert-chain"]
        result = self.check("lambert-chain")["witness"]
        prefix = sum(F(1, 2**n - 1) for n in spec["chain"])
        period = result["period_length"]
        width = spec["width"]
        histogram = {}
        for i in range(period - width + 1):
            word = floor(prefix * 2**(width + i)) % 2**width
            histogram[word] = histogram.get(word, 0) + 1
        self.assertEqual(histogram, result["prefix_word_counts"])
        deviations = [sum(F(v, period) for k, v in result["cyclic_word_counts"].items() if k < j) - F(j, 2**width)
                      for j in range(2**width + 1)]
        self.assertEqual(max(deviations) - min(deviations), result["grid_discrepancy"])
        series = result["word_frequency_series"]
        for word, frequency in result["word_frequency_centers"].items():
            reconstructed = F(series["seed_counts"].get(word, 0), series["seed_period"])
            reconstructed += sum(F(row["changes"].get(word, 0), row["period"]) for row in series["edits"])
            self.assertEqual(reconstructed, frequency)
        enclosure = result["extreme_discrepancy"]
        self.assertEqual(enclosure["liminf"], enclosure["limsup"])
        self.assertLess(enclosure["limsup"][1], 1)

    def test_chain_discrepancy_requires_strict_enclosure(self):
        for spec, expected in (
            (dict(base=2, chain=[8], width=2), [F(0), F(1)]),
            (dict(base=2, chain=[2, 4, 8], width=2), [F(0), F(1)]),
            (dict(base=10, chain=[3, 6, 12], width=1, tail_multiplier=2), [F(13, 60), F(1)]),
        ):
            with self.subTest(spec=spec):
                result = self.check("lambert-chain", spec)
                limits = result["witness"]["extreme_discrepancy"]
                self.assertEqual(limits, dict(liminf=expected, limsup=expected, common_limit=True))
                self.assertEqual(result["mathematical_evidence"], "Conditional")
                self.assertEqual(result["supported_conclusions"], ["exact prefix and cyclic word counts"])
                self.assertEqual(result["conditional_conclusions"][-1], "equal extreme discrepancy limits")
                self.assertEqual(result["assumed_hypotheses"], ["each subsequent period is 2 times the preceding period"])
                self.assertFalse(any("continuation" in text for text in result["verified_hypotheses"]))
        result = self.check("lambert-chain", dict(CASES["phase45-lambert-chain"], tail_multiplier=4))
        lower, upper = result["witness"]["extreme_discrepancy"]["liminf"]
        self.assertTrue(0 < lower <= upper < 1)
        self.assertEqual(result["conditional_conclusions"][-1],
                         "equal extreme discrepancy limits strictly between zero and one")

    def test_balance_finite_counts_and_guards(self):
        witness = self.check("arithmetic-balance")["witness"]
        self.assertEqual(witness["ones"], witness["unmarked_ones"] + witness["negative_wraps"] + witness["positive_entries"])
        self.assertTrue(all(row["odd_state"][1] % 2 for row in witness["odd_guards"]))
        transitions = sum(row["actual_word"] >> 2 in (1, 2) for row in witness["odd_guards"])
        lower, upper = witness["transition_count_bounds"]
        self.assertLessEqual(lower, transitions)
        self.assertLessEqual(transitions, upper)
        self.assertTrue(witness["episodes"])
        for row in witness["episodes"]:
            self.assertEqual(row["exit_carry"], 2 if row["sign"] == 1 else 1)
        collective = self.check("arithmetic-balance", dict(kind="collective", core="1/7",
                                components=["2/5", "-2/5"], base=3))["witness"]
        self.assertEqual(collective["mean_phase_defect"], 0)
        self.assertEqual(collective["digit_mass_difference"], 0)

    def test_stoneham_finite_and_asymptotic_witnesses(self):
        result = self.check("stoneham")
        witness = result["witness"]
        self.assertEqual(result["mathematical_evidence"], "Finite certificate")
        self.assertEqual(result["open_problem_ids"], ["EOP-01", "EOP-02"])
        self.assertTrue(witness["entire_conventional_block_certified"])
        self.assertEqual(sum(witness["ternary_complete_cycle_counts"]), 128)
        prefix = sum(F(1, 3**k * 2**(3**k)) for k in range(1, 5))
        self.assertTrue(all(row["word"] == floor(prefix * 3**(row["shift"] + 2)) % 9 for row in witness["windows"]))
        shared = self.check("stoneham", dict(b=2, c=3, B=6))["witness"]["asymptotic_witness"]
        self.assertTrue(shared["simple_nonnormal"])
        self.assertGreater(shared["discrepancy_limsup_lower"], F(1, 6))
        partial = self.check("stoneham", dict(b=3, c=5, B=6))["witness"]["asymptotic_witness"]
        self.assertTrue(partial["strict_upper_discrepancy"])
        self.assertLess(partial["discrepancy_limsup_upper"], 1)
        self.assertFalse(partial["nonnormal"])

    def test_factorial_reduced_denominators_and_sparse_scope(self):
        result = self.check("factorial")
        self.assertEqual(result["mathematical_evidence"], "Finite certificate")
        self.assertEqual(result["open_problem_ids"], ["EOP-04", "EOP-03"])
        for n, denominator, value, _ in result["witness"]["prefixes"]:
            self.assertEqual(denominator, factorial(n) - 1)
            self.assertEqual(value, sum(F(1, factorial(j) - 1) for j in range(2, n + 1)))
        self.assertGreater(result["witness"]["excluded_denominators_through"], 0)
        supply = next(row for row in result["witness"]["finite_prime_supply"] if row["prime"] == 5)
        self.assertEqual((supply["active_indices"], supply["active_sum"]), ([3], F(1, 5)))
        self.assertLess(result["witness"]["perturbation_decoder"]["worst_rounding_error"], F(1, 2))
        sparse = self.check("factorial", dict(schedule="squared", count=3, terms=[[1, -1]]))
        self.assertEqual(sparse["mathematical_evidence"], "Paper proof")
        self.assertTrue(sparse["witness"]["sparse_liouville_criterion"])
        self.assertGreater(sparse["witness"]["approximation_power_lower"], 2)

    def test_log_solution_and_search_budget(self):
        spec = CASES["phase45-log-nullspace"]
        witness = self.check("log-nullspace", dict(spec, free_values=["1/2"]))["witness"]
        self.assertEqual(witness["coefficients"], [F(1, 2)] * 12)
        self.assertEqual(len(witness["nullspace"]) + witness["rank"], 12)
        self.assertGreater(witness["absolute_error_upper"], 0)
        cut = self.check("log-nullspace", dict(spec, visits=1))["witness"]
        self.assertEqual(cut["assignments_visited"], 1)
        self.assertFalse(cut["exhaustive"])

    def test_scratch_suite_resume_and_catalogue(self):
        with TemporaryDirectory(prefix="phase45-suite-") as work, TemporaryDirectory() as state:
            with patch("arithmetic_engine.phase45_suites.source_record", return_value=self.source):
                paused = run_suite(work, max_tasks=2)
                self.assertFalse(paused["complete"])
                self.assertEqual(paused["jobs"][0]["cursor"], 2)
                finished = run_suite(work)
                self.assertEqual(run_suite(work), finished)
            with patch("arithmetic_engine.phase45_suites.source_record", return_value=dict(self.source, revision="2" * 40)):
                with self.assertRaisesRegex(ValueError, "original committed source"):
                    run_suite(work)
            self.assertTrue(finished["complete"])
            self.assertEqual(len(finished["jobs"]), 2)
            self.assertTrue(all(job["status"] == "completed" for job in finished["jobs"]), finished["jobs"])
            path = Path(finished["database"])
            config = Config.load(data_dir=path.parent, state_dir=Path(state), environ={})
            catalogue = Catalogue(config)
            records = catalogue.query({"limit": 100})["certificates"]
            self.assertEqual({row["adapter"] for row in records}, CASES.keys())
            self.assertTrue(catalogue.query({"theorem_family": "GF-341", "normality_order": 4})["certificates"])
            records = catalogue.query({"open_problem": "EOP-01"})["certificates"]
            self.assertTrue(records)
            self.assertEqual(replay(catalogue.export(records[0]["id"]))["status"], "verified")

    def test_scratch_rejects_foreign_database(self):
        with TemporaryDirectory(prefix="phase45-foreign-") as work:
            path = Path(work) / "phase45.sqlite"
            with closing(sqlite3.connect(path)) as db:
                db.execute("CREATE TABLE foreign_data (id INTEGER)")
            contents = path.read_bytes()
            with patch("arithmetic_engine.phase45_suites.source_record", return_value=self.source):
                with self.assertRaisesRegex(ValueError, "suite checkpoint"):
                    run_suite(work)
            self.assertEqual(path.read_bytes(), contents)


if __name__ == "__main__":
    unittest.main()
