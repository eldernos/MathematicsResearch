"""Offline replay and counterexamples. Run python3 -I -B -S scripts/test_proof_readers.py."""
from copy import deepcopy
from fractions import Fraction
from itertools import product
import json
from pathlib import Path
import sys
import unittest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from arithmetic_engine import proof_readers as gen
from arithmetic_engine import proof_readers_check as check


def spec(name):
    path = HERE.parent / "docs" / "engine" / "proof" / (name+".json")
    return json.loads(path.read_text(encoding="utf-8"))


PELL = dict(kind="pell", n=659)
EULER = dict(kind="euler", k=3281, n=25335)


class ReaderTests(unittest.TestCase):
    def test_domain(self):
        tasks = gen.domain(dict(pell=[659, 659], euler=[[3281, 25335]]))
        self.assertEqual(tasks, [EULER, PELL])
        self.assertEqual(len(gen.domain({"pell": list(range(1, 33))})), 32)
        for bad in ({}, {"pell": []}, {"pell": [1]*33}, {"pell": [False]},
                    {"pell": [11001]}, {"pell": [1.0]}, {"pell": [0]}, {"unknown": []},
                    {"euler": [[127, 1]]}, {"euler": [[13501, 1]]}, {"euler": [[128, 0]]},
                    {"euler": [[128, 130001]]}, {"euler": [[128, True]]}, {"euler": [[1]]}):
            with self.assertRaises(ValueError):
                gen.domain(bad)
        for task in (None, dict(PELL, n=True), dict(EULER, P=1), dict(EULER, n=10**10),
                     dict(EULER, k=3281.0), dict(PELL, kind="unknown")):
            self.assertIsNone(gen.evaluate(task)["witness"])
            with self.assertRaises(ValueError):
                check.verify(task, {})

    def _replay(self, name):
        accepted, missed, readings = [], [], []
        for t in gen.domain(spec(name)):
            result = gen.evaluate(t)
            w = result["witness"]
            if w is None:
                self.assertEqual(result["status"], "rejected")
                if result["metrics"].get("eligible"):
                    missed.append(t["k"])
                continue
            self.assertEqual(result["status"], "certified")
            raw = json.dumps(w, sort_keys=True)
            self.assertLess(len(raw), 2**20-4096)
            replay = check.verify(t, json.loads(raw))
            self.assertEqual(replay["evidence"], "Finite certificate")
            self.assertTrue(replay["open"])
            if t["kind"] == "pell":
                self.assertEqual(replay["sign"], result["metrics"]["sign"])
                self.assertEqual(replay["sign"] == -1, replay["trit_2sqrt2"] == 1)
                readings.append(w)
            accepted.append(t["n"])
        return accepted, missed, readings

    def test_development(self):
        accepted, missed, rows = self._replay("readers")
        self.assertEqual(accepted, [25335, 659, 707, 1367, 2075, 2783, 3491, 4199, 4907, 5615, 6323])
        self.assertEqual(missed, [172, 219])
        self.assertEqual({tuple(w["edge"]["signs"]) for w in rows}, set(product((-1, 1), repeat=2)))
        self.assertEqual({w["edge"]["trit_2sqrt2"] for w in rows}, {0, 1, 2})
        for side in ("left", "right"):
            self.assertEqual({tuple(w[side]["parity"]) for w in rows}, set(product((0, 1), repeat=2)))
            self.assertEqual({int(w[side]["V"], 16) % 4 for w in rows}, set(range(4)))

    def test_holdout(self):
        accepted, missed, rows = self._replay("readers_holdout")
        self.assertEqual(accepted, [7031, 8447, 9107, 9815])
        self.assertEqual(missed, [6560])
        self.assertEqual([w["edge"]["sign"] for w in rows], [1, -1, 1, 1])

    def test_crt_is_canonical_on_both_rows(self):
        w = gen.evaluate(PELL)["witness"]
        for side in ("left", "right"):
            v = w[side]
            M, H, V, s = [int(v[key], 16) for key in ("M", "H", "V", "s")]
            # V+D passes both congruences, but is outside the canonical range.
            shifted = V+M*(H//3)
            self.assertEqual(shifted % M, 9*s*s % M)
            self.assertEqual(shifted % (H//3), -9*s*s % (H//3))
            for key, value in (("V", hex(shifted)), ("Q", hex(int(v["Q"], 16)+1)),
                               ("K", hex(int(v["K"], 16)+1)), ("t", v["a"]+"0"),
                               ("kappa", 1-v["kappa"]), ("remainder", "0x0"),
                               ("parity", [1-v["parity"][0], v["parity"][1]])):
                with self.subTest(side=side, field=key), self.assertRaises(ValueError):
                    check.verify(PELL, dict(w, **{side: dict(v, **{key: value})}))
            # A fully recomputed odd replacement is internally consistent at the wrong power.
            wrong = gen._lift(M, H, v["j"], s+2)
            with self.assertRaises(ValueError):
                check.verify(PELL, dict(w, **{side: wrong}))
        for bad in (dict(w, right=w["left"]), dict(w, edge=dict(w["edge"], sign=1)),
                    dict(w, edge=dict(w["edge"], trit_2sqrt2=True)), dict(w, extra=1),
                    dict(w, right=None)):
            with self.assertRaises(ValueError):
                check.verify(PELL, bad)
        with self.assertRaises(ValueError):
            check.verify(dict(PELL, n=47), w)

    def test_euler_all_parities(self):
        # Synthetic endpoint check of the prediction only. The intervals are
        # open, so the greatest possible floor is ceil(upper)-1.
        for k, J in product((128, 129), (2, 3)):
            a, b = sorted(Fraction(J, 2)+(-1)**k*r for r in (Fraction(7, 54), Fraction(4, 27)))
            for h, word in enumerate(gen._words(k, J), start=1):
                low = (27*h*a)//1
                high = -((-27*h*b)//1)-1
                self.assertEqual(low, high)
                self.assertEqual(int(word, 3), low % 27)

    def test_euler_initialization_and_first_digits(self):
        w = gen.evaluate(EULER)["witness"]
        self.assertEqual(w["readings"], dict(e="212", twice_e="201", first_e=50672, first_twice_e=50673))
        self.assertEqual(int(w["J"], 16) % 2, 0)
        # Adding twice the denominator preserves the determinant, the centered
        # residue and both words. The Padé seed fixes the absolute numerator.
        forged = deepcopy(w)
        forged["seed"] = [[3, 1], [5, 1]]
        forged["P"] = hex(int(w["P"], 16)+2*int(w["D"], 16))
        forged["previous"][0] = hex(int(w["previous"][0], 16)+2*int(w["previous"][1], 16))
        forged["J"] = hex(int(w["J"], 16)+4*9**w["n"])
        for bad in (forged, dict(w, J=hex(int(w["J"], 16)+1)), dict(w, centered="0x0"),
                    dict(w, residual="0x0"), dict(w, P=w["P"].upper()), dict(w, seed=None),
                    dict(w, readings=dict(w["readings"], first_e=50671)),
                    dict(w, readings=dict(w["readings"], twice_e="021"))):
            with self.assertRaises(ValueError):
                check.verify(EULER, bad)
        for k, n in ((3281, 25334), (3281, 25336), (172, 868)):
            with self.assertRaises(ValueError):
                check.verify(dict(kind="euler", k=k, n=n), w)


if __name__ == "__main__":
    unittest.main()
