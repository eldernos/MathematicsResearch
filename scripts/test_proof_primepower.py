"""Tests for arithmetic_engine.proof_primepower and its separate checker.

Run: python3 -I -B -S scripts/test_proof_primepower.py  (also with -O).
"""

import ast
import cmath
import copy
import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from arithmetic_engine import proof_primepower as P            # noqa: E402
from arithmetic_engine import proof_primepower_check as C      # noqa: E402

PROOF = HERE.parent / "docs" / "engine" / "proof"
HOLDOUT_SHA = "a6afb87d7160236aa501c88dca790b6e67c460b89ce40e7b7c320f4b72cb34f3"


def task(**kw):
    base = {"identity": "odd", "base": 3, "prime": 5, "menu": [0, 1, 2, 3]}
    base.update(kw)
    return P._normalize(base)


def run(t):
    out = P.evaluate(t)
    json.dumps(out)
    if out["status"] == "certified":
        assert out["witness"] is not None
    else:
        assert out["witness"] is None
    return out


class DomainTests(unittest.TestCase):
    def test_holdout_frozen_and_sorted(self):
        import hashlib
        raw = (PROOF / "primepower_holdout.json").read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), HOLDOUT_SHA)
        tasks = P.domain(json.loads(raw))
        self.assertEqual(len(tasks), 8)
        self.assertEqual(tasks, P.domain(json.loads(raw)))
        self.assertEqual(tasks, sorted(tasks, key=P._order_key))

    def test_development_spec(self):
        tasks = P.domain(json.loads((PROOF / "primepower.json").read_text()))
        self.assertTrue(1 <= len(tasks) <= 32)

    def test_limits(self):
        with self.assertRaises(ValueError):
            P.domain({"identity": "odd", "bases": list(range(3, 30, 2)), "primes": [5, 7, 11],
                      "menus": [[0]]})
        with self.assertRaises(ValueError):
            P.domain({"identity": "odd", "bases": [3], "primes": [5], "menus": [[0]], "x": 1})
        with self.assertRaises(ValueError):
            P.domain({"tasks": [{"identity": "odd", "base": 3, "prime": 5, "menu": [0, 0]}]})
        bad = run({"identity": "odd", "base": 3, "prime": 5, "menu": [9]})
        self.assertEqual(bad["status"], "rejected")


class CertificateTests(unittest.TestCase):
    def check(self, t):
        out = run(t)
        self.assertEqual(out["status"], "certified", out["reason"])
        replay = C.verify(t, out["witness"])
        self.assertEqual(replay["status"], "verified")
        return out, replay

    def test_b2_regression(self):
        out, replay = self.check(task())
        self.assertEqual(replay["residues"], [1, 3, 4, 2])
        self.assertEqual((replay["lowest_level"], replay["window_offset"]), (2, 3))
        self.assertIn("d >= m(k) - 4", replay["statement"])
        self.assertTrue(out["metrics"]["prediction"]["applies"])
        self.assertEqual(out["metrics"]["injective_prefix"], 4)

    def test_heldout_prediction(self):
        out, replay = self.check(task(base=5, prime=7, menu=[0, 1, 2, 3, 4, 5]))
        self.assertEqual(replay["order"], 6)
        self.assertEqual(replay["choices"], 7)
        self.assertEqual(replay["window_offset"], 5)
        self.assertEqual(out["metrics"]["selection"], "held-out, frozen before tuning")
        self.assertEqual(out["metrics"]["injective_prefix"], 6)

    def test_valuation_losses(self):
        _, r = self.check(task(frequency=5))
        self.assertEqual(r["lowest_level"], 3)
        _, r = self.check(task(identity="free", multiplier=10))
        self.assertEqual(r["lowest_level"], 3)
        _, r = self.check(task(identity="free", multiplier=25, frequency=-50))
        self.assertEqual(r["lowest_level"], 6)

    def test_deep_lift(self):
        _, r = self.check(task(base=7, prime=5, menu=[0, 1]))
        self.assertEqual(r["lift"], 2)
        self.assertEqual(r["lowest_level"], 3)

    def test_all_identity(self):
        _, r = self.check(task(identity="all", base=2, prime=3, menu=[0]))
        self.assertEqual(r["choices"], 2)


class RejectionTests(unittest.TestCase):
    def test_collapse_obstruction(self):
        for t in (task(base=5, prime=7, menu=[0, 1, 2, 3, 4, 5, 6]),
                  task(menu=[0, 4]), task(base=3, prime=7, menu=[0, 1, 2, 3, 4]),
                  task(identity="all", base=2, prime=3, menu=[0, 1])):
            out = run(t)
            self.assertEqual(out["status"], "rejected")
            ob = out["metrics"]["obstruction"]
            self.assertEqual(ob["kind"], "collapse")
            self.assertEqual(C.check_obstruction(t, ob)["status"], "verified obstruction")
            self.assertLessEqual(ob["reduced_exponent"], ob["lift"])

    def test_quantifiers(self):
        for q in ("every_background_one_mask", "specific_path", "every_path"):
            out = run(task(quantifier=q))
            self.assertEqual(out["status"], "rejected")
            self.assertIn("explanation", out["metrics"])
        self.assertEqual(run(task(quantifier="countable_list"))["status"], "certified")

    def test_preconditions(self):
        for t in (task(prime=9), task(base=5), task(base=4, prime=7, menu=[0, 1]),
                  task(multiplier=4)):
            self.assertEqual(run(t)["status"], "rejected")
        self.assertEqual(run(task(base=4, prime=7, menu=[0]))["status"], "certified")

    def test_tampering(self):
        t = task(base=5, prime=7, menu=[0, 1, 2, 3, 4, 5])
        w = run(t)["witness"]
        edits = [("residues", lambda x: x[::-1]), ("lift", lambda x: x + 1),
                 ("pairs", lambda x: x + 1), ("window_offset", lambda x: x + 1),
                 ("tail_bound", lambda x: [x[0], x[1] + 1]), ("order", lambda x: 3)]
        for key, f in edits:
            bad = copy.deepcopy(w)
            bad[key] = f(bad[key])
            with self.assertRaises(ValueError, msg=key):
                C.verify(t, bad)
        with self.assertRaises(ValueError):
            C.verify(dict(t, quantifier="specific_path"), dict(w, task=dict(t, quantifier="specific_path")))
        with self.assertRaises(ValueError):
            C.verify(dict(t, menu=[0, 1, 2, 3, 4, 5, 6]), w)


class IndependentTests(unittest.TestCase):
    def test_checker_never_imports_search(self):
        tree = ast.parse((HERE / "arithmetic_engine" / "proof_primepower_check.py").read_text())
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom):
                self.assertNotIn("proof", node.module or "")
                self.assertEqual(node.level, 0)
            if isinstance(node, ast.Import):
                for n in node.names:
                    self.assertNotIn("proof", n.name)

    def test_inner_products_numerically(self):
        """Float cross-check of the exact claims on the B2 replay shell (test only)."""
        g, p, h = 3, 5, 1
        for t, expect_zero in ((task(), True), (task(menu=[0, 4]), False)):
            out = P.evaluate(t)
            m = out["metrics"]
            k, T = m["replay_shell"], m["lowest_level"]
            table = P.heads(g, p, 2, t["menu"], k, [T, T + 1])
            u, v = ((1, 0), (2, 0)) if t["menu"] == [0, 4] else ((1, 2), (3, 2))
            D = h * (table[T][u[0]] + table[T + 1][u[1]] - table[T][v[0]] - table[T + 1][v[1]])
            L = (p - 1) * p ** k
            x, s = D.numerator % D.denominator, 0
            for _ in range(L):
                s += cmath.exp(2j * cmath.pi * x / D.denominator)
                x = x * g % D.denominator
            if expect_zero:
                self.assertLess(abs(s) / L, 1e-6)
            else:
                self.assertGreater(abs(s) / L, 1e-3)

    def test_serial_equals_repeat(self):
        spec = json.loads((PROOF / "primepower_holdout.json").read_text())
        a = [P.evaluate(t) for t in P.domain(spec)]
        b = [P.evaluate(t) for t in reversed(P.domain(spec))][::-1]
        self.assertEqual(json.dumps(a, sort_keys=True), json.dumps(b, sort_keys=True))

    def test_search_adapter_if_registered(self):
        try:
            from arithmetic_engine import proof_search as S
        except Exception as exc:          # pragma: no cover - environment dependent
            self.skipTest(f"proof_search unavailable: {exc}")
        try:
            S.generator("primepower")
        except ValueError:
            self.skipTest("primepower adapter not registered in proof_search")
        res = S.evaluate("primepower", task())
        self.assertEqual(res["status"], "certified")
        self.assertEqual(S.verify(res["bundle"])["status"], "verified")


if __name__ == "__main__":
    unittest.main()
