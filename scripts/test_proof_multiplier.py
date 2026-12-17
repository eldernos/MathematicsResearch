"""Tests for arithmetic_engine.proof_multiplier and its separate checker.

Run: python3 -I -B -m unittest test_proof_multiplier  (also with -O) from work/scripts.
"""

import ast
import copy
import json
import sys
import unittest
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from arithmetic_engine import proof_multiplier as P            # noqa: E402
from arithmetic_engine import proof_multiplier_check as C      # noqa: E402

STANDARD = {"lag": 2, "multipliers": [-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6]}
HELDOUT = {"lag": 1, "multipliers": [m for m in range(-32, 33) if m], "seeds": ["02"]}
GOOD = ["002", "022", "111", "200", "220"]


def digit(y, i, base=3):
    """d_i(y) = floor(B^i y) - B floor(B^(i-1) y), exact."""
    a = y * base ** i
    b = y * base ** (i - 1)
    return a.numerator // a.denominator - base * (b.numerator // b.denominator)


def run(task):
    result = P.evaluate(task)
    json.dumps(result)          # JSON-safe
    return result


class DomainTests(unittest.TestCase):
    def test_standard_spec(self):
        tasks = P.domain(STANDARD)
        self.assertEqual(len(tasks), 12)
        self.assertEqual([t["multiplier"] for t in tasks], STANDARD["multipliers"])
        self.assertTrue(all(t == {"lag": 2, "multiplier": t["multiplier"]} for t in tasks))
        self.assertEqual(P.domain(STANDARD), tasks)

    def test_zero_dropped_and_sorted(self):
        tasks = P.domain({"lags": [3, 1], "multipliers": [5, 0, -5, 5]})
        self.assertEqual([(t["lag"], t["multiplier"]) for t in tasks],
                         [(1, -5), (1, 5), (3, -5), (3, 5)])

    def test_oversized_rejected_before_enumeration(self):
        bad = [
            {"lags": [1, 2], "multipliers": list(range(1, 34))},      # 66 tasks
            {"lag": 9, "multipliers": [5]},
            {"lag": 2, "multipliers": [730]},
            {"lag": 2, "multipliers": [5], "base": 10, "seeds": ["1"]},  # fine
            {"lag": 5, "multipliers": [5], "base": 10, "seeds": ["1"]},  # 10^6 windows
            {"lag": 2, "multipliers": [5], "extra": 1},
            {"lag": 2, "lags": [2], "multipliers": [5]},
            {"lag": True, "multipliers": [5]},
            {"lag": 2, "multipliers": [5], "seeds": ["0032"]},
        ]
        for spec in bad:
            if spec.get("base") == 10 and spec["lag"] == 2:
                self.assertEqual(len(P.domain(spec)), 1)
                continue
            with self.assertRaises(ValueError, msg=spec):
                P.domain(spec)

    def test_invalid_task_is_rejected_result(self):
        r = run({"lag": 2, "multiplier": 0})
        self.assertEqual(r["status"], "rejected")
        self.assertIsNone(r["witness"])


class ReproductionTests(unittest.TestCase):
    def test_multiplier_five_lag_two(self):
        task = {"lag": 2, "multiplier": 5}
        r = run(task)
        self.assertEqual(r["status"], "certified")
        w = r["witness"]
        self.assertEqual(w["target"], 1)
        self.assertEqual([e["window"] for e in w["language"]], GOOD)
        self.assertFalse(w["closed_cell_forced"])          # 022 at u = 1/3 has digit 2
        self.assertTrue(w["half_open_cell_forced"])
        self.assertEqual(w["scope"], "every real x")
        right = {e["window"]: e["right_endpoint"] for e in w["language"]}
        self.assertEqual(right["022"][0], 2)
        summary = C.verify(task, w)
        self.assertEqual(summary["verified"], "forcing")
        self.assertIn("GF-568", " ".join(r["missing"]))

    def test_standard_spec_results(self):
        certified = []
        for task in P.domain(STANDARD):
            r = run(task)
            self.assertIn(r["status"], ("certified", "rejected"))
            self.assertIsNotNone(r["witness"])
            s = C.verify(task, r["witness"])
            if r["status"] == "certified":
                certified.append(task["multiplier"])
            else:
                self.assertEqual(s["verified"], "refutation")
                self.assertTrue(s["interior_points"])
        self.assertEqual(certified, [-5, 5])

    def test_heldout_discovers_doubling(self):
        found = [t["multiplier"] for t in P.domain(HELDOUT) if run(t)["status"] == "certified"]
        self.assertEqual(found, [-2, 2])

    def test_negative_multiplier_scope(self):
        """-5 at lag 2 holds for irrational x only: terminating x break it at a left endpoint."""
        task = {"lag": 2, "multiplier": -5}
        r = run(task)
        self.assertEqual(r["status"], "certified")
        self.assertEqual(r["witness"]["scope"], "every irrational x")
        C.verify(task, r["witness"])
        x = Fraction(2, 3)                      # digits 2000..., window 200 at i = 1
        self.assertNotEqual(digit(-5 * x, 1), 1)

    def test_brute_force_on_rationals(self):
        """Every language window of x forces the target digit of m x (exact, many x)."""
        cases = [({"lag": 2, "multiplier": 5}, None), ({"lag": 1, "multiplier": 2, "seeds": ["02"]}, None),
                 ({"lag": 2, "multiplier": -4, "seeds": ["01"]}, None),
                 ({"lag": 3, "multiplier": 14, "seeds": ["000222"]}, None),
                 ({"lag": 3, "multiplier": -5}, None)]
        for task, _ in cases:
            r = run(task)
            self.assertEqual(r["status"], "certified", task)
            w = r["witness"]
            lang = {e["window"] for e in w["language"]}
            m, lag, t = task["multiplier"], task["lag"], w["target"]
            hits = 0
            for q in (7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 80, 82, 251, 1001, 6553):
                for p in range(1, q, max(1, q // 40)):
                    x = Fraction(p, q) + Fraction(q % 5)
                    if w["scope"] != "every real x" and (3 ** 40 * x).denominator == 1:
                        continue
                    for i in range(1, 25):
                        word = "".join(str(digit(x, i + k)) for k in range(lag + 1))
                        if word in lang:
                            hits += 1
                            self.assertEqual(digit(m * x, i), t, (task, x, i))
            self.assertGreater(hits, 50, task)

    def test_seed_images_exact(self):
        for seed in ("0022", "1", "000222", "01"):
            for m in (-7, 2, 5, 14):
                x = Fraction(int(seed, 3), 3 ** len(seed) - 1)
                want = "".join(str(digit(m * x, i)) for i in range(1, len(seed) + 1))
                self.assertEqual(P.seed_image(seed, 3, m), want)


class CheckerMutationTests(unittest.TestCase):
    def setUp(self):
        self.task = {"lag": 2, "multiplier": 5}
        self.w = run(self.task)["witness"]

    def bad(self, task, witness):
        with self.assertRaises(ValueError):
            C.verify(task, witness)

    def test_carry_mutation(self):
        w = copy.deepcopy(self.w)
        w["language"][2]["carries"][1] += 1
        self.bad(self.task, w)
        w = copy.deepcopy(self.w)
        w["language"][0]["carries"] = [w["language"][0]["carries"][1], w["language"][0]["carries"][0]]
        self.bad(self.task, w)

    def test_endpoint_and_flag_mutations(self):
        w = copy.deepcopy(self.w)
        w["language"][1]["right_endpoint"][0] = 1
        self.bad(self.task, w)
        w = copy.deepcopy(self.w)
        w["closed_cell_forced"] = True
        self.bad(self.task, w)
        w = copy.deepcopy(self.w)
        w["scope"] = "every irrational x"
        self.bad(self.task, w)
        w = copy.deepcopy(self.w)
        w["language"][3]["left_endpoint"][1] += 1
        self.bad(self.task, w)

    def test_window_target_and_task_mutations(self):
        w = copy.deepcopy(self.w)
        del w["language"][0]
        self.bad(self.task, w)
        w = copy.deepcopy(self.w)
        w["language"][0]["window"] = "020"
        self.bad(self.task, w)
        w = copy.deepcopy(self.w)
        w["target"] = 0
        for e in w["language"]:
            e["digit"] = 0
        self.bad(self.task, w)
        self.bad({"lag": 2, "multiplier": -5}, self.w)          # sign
        self.bad({"lag": 3, "multiplier": 5}, self.w)           # clock / lag
        self.bad({"lag": 2, "multiplier": 5, "target": 2}, self.w)
        self.bad({"lag": 2, "multiplier": 5, "seeds": ["0022"]}, self.w)
        w = copy.deepcopy(self.w)
        w["boundary_loss"] = 1
        self.bad(self.task, w)

    def test_types(self):
        w = copy.deepcopy(self.w)
        w["language"][0]["digit"] = 1.0
        self.bad(self.task, w)
        w = copy.deepcopy(self.w)
        w["multiplier"] = 5.0
        self.bad(self.task, w)
        w = copy.deepcopy(self.w)
        w["language"][0]["carries"][0] = False
        self.bad(self.task, w)
        w = copy.deepcopy(self.w)
        w["version"] = "proof_multiplier/0"
        self.bad(self.task, w)
        self.bad(self.task, {"kind": "other"})

    def test_refutation_mutations(self):
        task = {"lag": 1, "multiplier": 5}
        r = run(task)
        self.assertEqual(r["status"], "rejected")
        w = r["witness"]
        C.verify(task, w)
        m = copy.deepcopy(w)
        m["points"][0]["digit"] = (m["points"][0]["digit"] + 1) % 3
        self.bad(task, m)
        m = copy.deepcopy(w)
        p, q = m["points"][0]["u"]
        m["points"][0]["u"] = [p + q, q]                       # outside the cell
        self.bad(task, m)
        m = copy.deepcopy(w)
        m["points"] = m["points"][:1]
        self.bad(task, m)
        # the open right endpoint is not a valid refutation point
        m = copy.deepcopy(w)
        win = m["points"][0]["window"]
        m["points"][0]["u"] = [int(win, 3) + 1, 9]
        self.bad(task, m)


class SourcePolicyTests(unittest.TestCase):
    def test_no_float_div_assert_complex(self):
        for name in ("proof_multiplier.py", "proof_multiplier_check.py"):
            tree = ast.parse((HERE / "arithmetic_engine" / name).read_text("utf8"))
            for node in ast.walk(tree):
                self.assertNotIsInstance(node, ast.Assert, name)
                if isinstance(node, (ast.BinOp, ast.AugAssign)):
                    self.assertNotIsInstance(node.op, ast.Div, name)
                if isinstance(node, ast.Constant):
                    self.assertNotIsInstance(node.value, (float, complex), name)
                if isinstance(node, ast.Name):
                    self.assertNotIn(node.id, ("float", "complex", "eval", "exec"), name)

    def test_checker_independent_of_producer(self):
        tree = ast.parse((HERE / "arithmetic_engine" / "proof_multiplier_check.py").read_text("utf8"))
        imported = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imported.update(a.name for a in node.names)
            elif isinstance(node, ast.ImportFrom):
                imported.add(node.module or "")
        self.assertEqual(imported, {"ast", "pathlib"})  # source audit only


if __name__ == "__main__":
    unittest.main()
