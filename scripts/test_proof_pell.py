"""Run on the disposable copy with python3 -I -B -S scripts/test_proof_pell.py."""

import ast
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
import json
from math import isqrt
from pathlib import Path
import sys
import unittest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from arithmetic_engine import proof_pell_check as check
from arithmetic_engine import proof_pell as pell

SPECS = HERE.parent / "docs" / "engine" / "proof"


def read(name):
    return json.loads((SPECS / (name+".json")).read_text(encoding="utf-8"))


def example(a=2):
    task = dict(residue=7, multiple=a, offset=0, eighths=[6, 7], claim="coupled")
    return task, pell.evaluate(task)["witness"]


class PellTests(unittest.TestCase):
    def test_domains(self):
        spec = read("pell")
        left = pell.domain(spec)
        self.assertEqual(len(left), 24)
        self.assertEqual(left, pell.domain({k: v[::-1] for k, v in spec.items()}))
        for key, values in [("classes", [True]), ("classes", [12]), ("offsets", [-1]),
                            ("offsets", [0, 1]), ("claims", ["unknown"]), ("extra", [1]),
                            ("multiples", [4]), ("multiples", []), ("eighths", [[2, 2]]),
                            ("eighths", [[0, 9]]), ("eighths", [[0, 1.0]])]:
            with self.assertRaises(ValueError):
                pell.domain({**spec, key: values})
        self.assertEqual(pell.evaluate({})["status"], "rejected")

    def _replay(self, name):
        tasks = pell.domain(read(name))
        serial = [pell.evaluate(task) for task in tasks]
        with ThreadPoolExecutor(max_workers=4) as pool:
            self.assertEqual(serial, list(pool.map(pell.evaluate, tasks)))
        self.assertEqual(serial, serial[:5]+[pell.evaluate(t) for t in tasks[5:]])
        certified = 0
        for task, result in zip(tasks, serial):
            w = json.loads(json.dumps(result["witness"]))
            if w is None:
                self.assertEqual(result["status"], "rejected")
                self.assertIn("endpoint", result["reason"])
                continue
            certified += 1
            self.assertEqual(result["status"], "certified")
            replay = check.verify(task, w)
            self.assertEqual(replay["sign"], result["metrics"]["sign"])
            self.assertEqual(replay["evidence"], "Finite certificate")
            self.assertIn("arbitrarily late", replay["open"])
            self.assertLess(len(json.dumps(w)), 2**20)
        self.assertEqual(certified, 14)

    def test_development(self):
        self._replay("pell")

    def test_held_out(self):
        self._replay("pell_holdout")

    def test_controls(self):
        tasks = pell.domain(dict(classes=[7], multiples=[2], offsets=[0], eighths=[[6, 7]],
                                 claims=["independent", "shifted", "order-transfer", "split-grid"]))
        _, w = example()
        for task in tasks:
            result = pell.evaluate(task)
            self.assertIsNone(result["witness"])
            self.assertEqual(result["status"], "rejected")
            with self.assertRaises(ValueError):
                check.verify(task, w)
        for r in (0, 3, 4, 6, 9):
            self.assertIn("cycle", pell.evaluate({**tasks[0], "claim": "coupled",
                                                  "residue": r})["reason"])

    def test_prime_control(self):
        self.assertTrue(all(577 % d for d in range(2, isqrt(577)+1)))
        x, y = 1, 0
        for i in range(1, 17):
            x, y = (3*x+4*y) % 577, (2*x+3*y) % 577
            if i == 4:
                self.assertEqual(x, 0)
            self.assertEqual((x, y) == (1, 0), i == 16)
        self.assertEqual(next(i for i in range(1, 577) if pow(3, i, 577) == 1), 48)
        self.assertNotEqual(48 % 32, 0)

    def test_perturbation_control(self):
        # At n=11 the unscaled displacement violates the half-bin bound.
        p, q = 1, 0
        for _ in range(11):
            p, q = p+2*q, p+q
        M, s, Q = p*q, 3**16, 3
        self.assertLessEqual(s, M)
        self.assertLess(M, 3*s)
        word = isqrt(2*(Q*s)**2) % Q
        self.assertEqual(word, 1)
        for b in (1, 3):
            z = 2*b*Q*s*p*p+(b*Q+2)*s
            minus = (z-b*M)//(2*b*M) % Q
            self.assertEqual((word-minus) % Q in (0, 1), b == 3)

    def test_shared_clock(self):
        task, w = example()
        triple, v = example(3)
        self.assertEqual(w["n"], 343)
        self.assertEqual(w["n"], v["n"])
        self.assertEqual(w["grids"], v["grids"])
        self.assertEqual([w["factor"], v["factor"]], [27, 243])
        self.assertEqual(check.verify(triple, v)["sign"], -1)
        replay = check.verify(task, w)
        self.assertEqual([(h["digit"], h["length"], h["actual_word"]) for h in
                          replay["conflicts"]], [(0, 1, 0), (1, 2, 1), (2, 4, 11)])
        R, V = w["lifts"]["R"], w["lifts"]["V"]
        self.assertEqual(replay["sign"], (-1)**((R+V*(V+1)//2) % 2))
        other = pell.evaluate({**task, "residue": 11})["witness"]
        for grids in ([other["grids"][0]], w["grids"][:1]*2, [], w["grids"][::-1]):
            with self.assertRaises(ValueError):
                check.verify(task, {**w, "grids": grids})

    def test_reject_corruption(self):
        for a in (2, 3):
            task, w = example(a)
            M = w["p"]*w["q"]
            for key, delta in (("n", 12), ("p", M), ("s", M), ("factor", 1), ("k", 1),
                               ("next_power", 2*w["next_power"])):
                with self.assertRaises(ValueError):
                    check.verify(task, {**w, key: w[key]+delta})
            for key in w["lifts"]:
                v = deepcopy(w)
                v["lifts"][key] += M*w["lifts"]["D"] if key == "V" else 1
                with self.assertRaises(ValueError):
                    check.verify(task, v)
            for key in w["grids"][0]:
                v = deepcopy(w)
                v["grids"][0][key] = True
                with self.assertRaises(ValueError):
                    check.verify(task, v)
            for key in ("cycle", "bounds"):
                v = deepcopy(w)
                v[key][-1] = 0
                with self.assertRaises(ValueError):
                    check.verify(task, v)
            for bad in ({"offset": False}, {"multiple": 2.0}, {"eighths": [0, 8]},
                        {"seed": "H+M"}, {"residue": 1}):
                with self.assertRaises(ValueError):
                    check.verify({**task, **bad}, w)

    def test_no_search_imports(self):
        tree = ast.parse(Path(check.__file__).read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            self.assertNotIsInstance(node, (ast.Assert, ast.Div, ast.Import))
            if isinstance(node, ast.ImportFrom):
                self.assertEqual(node.module, "math")
                self.assertEqual(node.level, 0)


if __name__ == "__main__":
    unittest.main()
