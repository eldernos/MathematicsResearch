"""Run with python3 -I -B -S scripts/test_proof_pairs.py, also with -O."""

import ast
import copy
from fractions import Fraction
import hashlib
import json
from math import gcd, lcm
from pathlib import Path
import sys
import unittest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from arithmetic_engine import proof_pairs as search, proof_pairs_check as check

SPECS = HERE.parent / "docs" / "engine" / "proof"
FROZEN = "886c66c8cc0e33bb8ce32efbf24f48f858592e2c0528d5d8cd3d88020423247f"


def pair(**updates):
    return {**dict(R=32, p=5, b=3, h=1, k=16384, u=1, v=121, period="pair"), **updates}


def paths(value, prefix=()):
    if type(value) is dict:
        for key, item in value.items():
            yield from paths(item, prefix + (key,))
    elif type(value) is list:
        for index, item in enumerate(value):
            yield from paths(item, prefix + (index,))
    else:
        yield prefix


class Pairs(unittest.TestCase):
    def replay(self, t):
        result = search.evaluate(t)
        self.assertEqual(result["status"], "certified", result["reason"])
        w = json.loads(json.dumps(result["witness"]))
        summary = check.verify(t, w)
        self.assertEqual(summary["status"], "verified")
        self.assertEqual(summary["stage"], w["stage"])
        self.assertEqual(summary["evidence"], "Finite certificate")
        self.assertLess(len(json.dumps([w, summary])), 2**20)
        return w

    def reject(self, t, reason=""):
        result = search.evaluate(t)
        self.assertEqual(result["status"], "rejected")
        self.assertIsNone(result["witness"])
        self.assertTrue(result["missing"])
        self.assertIn(reason, result["reason"])
        with self.assertRaises(ValueError):
            check.verify(t, {"task": t})

    def test_frozen(self):
        raw = (SPECS / "pairs_holdout.json").read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), FROZEN)
        tasks = json.loads(raw)["tasks"]
        self.assertEqual(len(search.domain({"tasks": tasks})), 7)
        first, second, third = [self.replay(t) for t in tasks[:3]]
        self.assertEqual(first["frequency_vp"], 1)
        self.assertEqual((second["difference_vp"], second["frequency_vp"], second["a"]),
                         (2, 1, 253))
        self.assertEqual(third["w"], 2689)
        self.assertEqual(third["terms"][1] // 61**512, 7**2 * 2689)
        for t, reason in zip(tasks[3:], ("shares", "interval", "common", "cofactor")):
            self.reject(t, reason)

    def test_development(self):
        spec = json.loads((SPECS / "pairs.json").read_bytes())
        tasks = search.domain(spec)
        self.assertEqual(tasks, search.domain({"tasks": tasks[::-1]}))
        self.assertEqual(len(tasks), 17)
        for t in spec["tasks"][:10]:
            self.replay(t)
        for t in spec["tasks"][10:]:
            self.reject(t)

    def test_small_head_and_period(self):
        # b=3 permits a third, direct calculation at M, with no huge 3^M.
        # u and v share a factor of 11, so they cannot be assumed coprime.
        t = pair(u=121, v=13321, h=25)
        w = self.replay(t)
        M = 1 << t["k"]
        terms = w["terms"]
        reduced = [Fraction(2*t["h"]*pow(3, M-m, m), m) for m in terms]
        z = reduced[0] - reduced[1]
        e = w["exact"]
        self.assertEqual(z.denominator, w["q"])
        self.assertEqual(e["numerator_mod_q"], z.numerator % z.denominator)
        self.assertEqual(w["a"], 256-2-2)
        P = lcm(w["order_pa"], e["order_w"])
        self.assertEqual(e["period"], P)
        self.assertEqual(e["shift"] * 5, P)
        self.assertEqual(e["unfinished"], M % P)
        self.assertGreater(e["unfinished"], 0)
        self.assertLessEqual(e["unfinished"], w["unfinished_max"])
        mul = pow(3, P // 5, z.denominator)
        roots = {z.numerator * pow(mul, r, z.denominator) % z.denominator for r in range(5)}
        self.assertEqual(len(roots), 5)
        self.assertEqual(len({r % (z.denominator // 5) for r in roots}), 1)

    def test_cofactor_and_exceptional_lift(self):
        w = self.replay(pair(p=17, b=15, h=17, v=3265))
        self.assertEqual(w["w"], 653)
        self.assertEqual(gcd(w["q"], 15), 1)
        self.assertEqual(self.replay(pair(h=11))["w"], 11)
        w = self.replay(pair(p=11, b=3, h=22, v=7261))
        self.assertEqual((w["order_p"], w["lift"]), (5, 2))
        self.assertEqual(w["order_pa"], 5 * 11**(w["a"]-2))

    def test_trivial_cofactor_and_shared_order_prime(self):
        w = self.replay(pair(p=17, b=15, v=5**16))
        self.assertEqual((w["w"], w["exact"]["order_w"]), (1, 1))
        self.assertEqual(w["exact"]["period"], w["order_pa"])
        w = self.replay(pair())
        self.assertEqual(w["exact"]["order_w"], 5)
        self.assertEqual(w["exact"]["shift"] % 5, 0)
        self.assertEqual(w["exact"]["multiplier"] % 121, 1)

    def test_stage_arithmetic(self):
        s = self.replay(pair(p=31, v=5581))["stage"]
        count = (16*4**32 - 16384) * 10 * 32**3
        self.assertEqual(s["events"], count)
        B = (31**64-1) // 5580 + 1
        gram = Fraction(1, B) + Fraction(B-1, B*31**128)
        self.assertEqual(s["menu_size"], B)
        self.assertEqual(Fraction(*s["gram"]), gram)
        self.assertEqual(Fraction(*s["union"]), gram * count * 32**2)
        self.assertLess(Fraction(*s["union"]), Fraction(*s["coarse"]))
        self.assertLess(Fraction(*s["coarse"]), Fraction(1, 16))

    def test_large_endpoints(self):
        p, R = 89, 96
        step = 6*p*(p-1)
        last = 1 + step * ((p**(2*R)-1) // step)
        t = pair(p=p, R=R, b=87, h=p, k=16*4**R-1, u=last-step, v=last)
        w = self.replay(t)
        self.assertIsNone(w["exact"])
        self.assertEqual(w["stage"]["menu_size"], (last-1) // step + 1)
        self.assertLessEqual(w["period_max"], p**(12*R))
        self.assertEqual(w["shift_max"] * p, w["period_max"])
        self.assertEqual(w["unfinished_max"], w["period_max"]-1)
        for field, value in (("exact", {}), ("w", w["w"]*3), ("shift_max", 1)):
            with self.assertRaises(ValueError):
                check.verify(t, {**w, field: value})
        self.reject({**t, "v":last+step})
        self.reject({**t, "k":16*4**R})

    def test_second_stage(self):
        R, p = 2**32, 4294967291
        t = pair(R=R, p=p, b=6, h=p, k=16*R**2, v=1+58*6*p*(p-1))
        w = self.replay(t)
        self.assertEqual(w["a"], 8*R-2)
        self.assertEqual(w["w"], t["v"])
        self.assertEqual(w["unit_primes"], [601,2089,7841,8117,80337637])
        self.assertEqual(w["q"], [t["v"], p, 8*R-2])
        self.assertEqual(w["stage"]["events"][0], 16*((p-1)//3)*R**3)
        self.assertLess(len(json.dumps(w)), 4096)
        for bad in ({**w, "unit_primes":[]}, {**w, "unit_primes":[t["v"]]},
                    {**w, "unit_primes":[False]}, {**w, "a":8*R-1},
                    {**w, "lift":True}, {**w, "shift_max":w["period_max"]},
                    {**w, "stage":{**w["stage"], "events":[1, "4^R-R^2"]}}):
            with self.assertRaises(ValueError):
                check.verify(t, bad)
        self.reject({**t, "k":16*R**2-1})
        self.reject({**t, "k":2**257})
        self.reject({**t, "v":1+6*p*(p-1)}, "trial division")
        self.assertEqual(self.replay(pair(R=R,k=16*R**2,p=17,b=15,v=5**16))["w"], 1)

    def test_tamper_every_leaf(self):
        t = pair(h=25)
        w = self.replay(t)
        for path in paths(w):
            bad = copy.deepcopy(w)
            obj = bad
            for key in path[:-1]:
                obj = obj[key]
            key = path[-1]
            obj[key] = obj[key]+1 if type(obj[key]) is int else "fake"
            with self.subTest(path=path), self.assertRaises(ValueError):
                check.verify(t, bad)
        for bad in ({**w, "status":"certified"}, {**w, "difference_vp":True},
                    {**w, "frequency_vp":2.0}, {**w, "task":pair(h=25, u=True)},
                    {**w, "exact":None}, {**w, "order_p":2**10000},
                    {**w, "exact":{**w["exact"], "order_w":2**10000}},
                    {**w, "stage":{**w["stage"], "scope":"all next choices simultaneously"}}):
            with self.assertRaises(ValueError):
                check.verify(t, bad)
        self.assertEqual(w["difference_vp"], 1)
        del w["frequency_vp"]
        with self.assertRaises(ValueError):
            check.verify(t, w)

    def test_false_rules(self):
        t = pair(h=25)
        w = self.replay(t)
        e = w["exact"]
        # Ignoring h, using P instead of P/p, claiming a complete shell,
        # and trusting a nonminimal multiple of the cofactor order.
        for bad in ({**w, "frequency_vp":0, "a":w["a"]+2, "q":25*w["q"]},
                    {**w, "exact":{**e, "shift":e["period"]}},
                    {**w, "exact":{**e, "unfinished":0}},
                    {**w, "exact":{**e, "order_w":2*e["order_w"]}},
                    {**w, "w":3*w["w"], "q":3*w["q"]}):
            with self.assertRaises(ValueError):
                check.verify(t, bad)

    def test_bad_parameters(self):
        for changes in (dict(p=15), dict(p=37), dict(b=15), dict(b=4), dict(h=33),
                        dict(h=0), dict(v=5), dict(v=123), dict(u=121), dict(u=241),
                        dict(k=16383), dict(k=16*4**32), dict(R=31), dict(R=97),
                        dict(period="common"), dict(period=[]), dict(R=True), dict(v=1.0),
                        dict(h=2**10000), dict(scope="all"), dict(status="certified")):
            self.reject(pair(**changes))
        for spec in (None, {}, {"tasks":[]}, {"tasks":[pair()]*2}, {"tasks":[pair()]*33},
                     {"tasks":[pair(u=True)]}, {"tasks":[pair()], "extra":1}):
            with self.assertRaises(ValueError):
                search.domain(spec)
        self.assertEqual(len(search.domain({"tasks":[pair(h=h) for h in range(1,33)]})), 32)

    def test_independence(self):
        tree = ast.parse(Path(check.__file__).read_bytes())
        for node in ast.walk(tree):
            self.assertNotIsInstance(node, (ast.Assert, ast.Div, ast.Import))
            if isinstance(node, ast.ImportFrom):
                self.assertEqual(node.module, "math")


if __name__ == "__main__":
    unittest.main()
