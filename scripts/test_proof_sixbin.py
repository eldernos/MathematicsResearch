"""Run with python3 -I -B -S scripts/test_proof_sixbin.py, also with -O."""

import ast
import copy
from fractions import Fraction
import hashlib
from itertools import product
import json
from pathlib import Path
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from arithmetic_engine import proof_sixbin as gen, proof_sixbin_check as check
from arithmetic_engine import proof_index, proof_search as engine
from arithmetic_engine.verifier import digest, encode

SPECS = HERE.parent / "docs" / "engine" / "proof"
FROZEN = "6ffd647cf1f4b2818087de31b923660aab538b0ff36b02bd94e124a3ec87ee14"


def read(name="sixbin"):
    return json.loads((SPECS / (name + ".json")).read_bytes())


def series(**kw):
    return {**dict(kind="series", k=3, scale="x", mode="deleted", d=7, pool="nine", shift=0), **kw}


def fail(test, callable_, *args):
    with test.assertRaises(ValueError):
        callable_(*args)


class SixBin(unittest.TestCase):
    cache = {}

    def run_task(self, t):
        key = json.dumps(t, sort_keys=True)
        if key not in self.cache:
            item = engine.evaluate("sixbin", t)
            self.assertEqual(item["status"], "certified", item["reason"])
            self.cache[key] = item
        return self.cache[key]

    def replay(self, t):
        item = self.run_task(t)
        bundle = json.loads(encode(item["bundle"]))
        self.assertLess(len(encode(bundle)), 2**20)
        verified = engine.verify(bundle)
        self.assertEqual(verified["conclusion"]["evidence"], "Finite certificate")
        self.assertTrue(verified["conclusion"]["missing"])
        return bundle["witness"]

    def rehash_and_reject(self, bad):
        bad.pop("id")
        bad["id"] = digest(bad)
        with self.assertRaises(ValueError):
            engine.verify(bad)

    def reject(self, t, reason=""):
        item = gen.evaluate(t)
        self.assertEqual(item["status"], "rejected")
        self.assertIsNone(item["witness"])
        self.assertIn(reason, item["reason"])
        with self.assertRaises(ValueError):
            check.verify(t, {"kind": t.get("kind") if type(t) is dict else None})

    # ---- domain and development tasks --------------------------------------
    def test_domain(self):
        tasks = read()["tasks"]
        rows = gen.domain({"tasks": tasks})
        self.assertEqual(len(rows), 16)
        self.assertEqual(rows, gen.domain({"tasks": tasks[::-1]}))
        for bad in (None, {}, {"tasks": []}, {"tasks": [series()]*2}, {"tasks": [series()]*17},
                    {"tasks": [series()], "extra": 1}, {"tasks": [series(k=True)]},
                    {"tasks": [series(d=7.0)]}, {"tasks": [series(extra=1)]},
                    {"tasks": [dict(kind="histogram", b=[1]*5)]},
                    {"tasks": [dict(kind="histogram", b=[1, 1, 1, 1, 1, True])]},
                    {"tasks": [dict(kind="mystery")]},
                    {"tasks": [series(d=7+i) for i in range(5) if False] + [series(k=4, d=7+i) for i in (0, 4, 6, 10, 12)]}):
            fail(self, gen.domain, bad)

    def test_development(self):
        for t in gen.domain(read()):
            self.replay(t)
        w = self.replay(series())
        self.assertEqual(w["unresolved"], 0)
        self.assertEqual(w["bridge_violations"], 0)
        self.assertEqual(w["starts"]["count"], 72)
        self.assertEqual(sum(w["deleted_coordinate"]["b"]), 72)
        self.assertEqual(sum(w["genuine_coordinate"]["b"]), 72)
        cs = w["comparison"]["cauchy_schwarz"]
        self.assertTrue(cs["holds"])
        lhs, rhs, lost = (Fraction(*cs[k]) for k in ("lhs", "rhs", "within_diagonal_variance"))
        self.assertEqual(rhs - lhs, lost)
        self.assertGreaterEqual(lost, 0)

    def test_tags_and_pools(self):
        w = self.replay(series(mode="genuine", d=0))
        s = w["strings"]
        for u, v, wd, F, G in zip(s["u"], s["v"], s["w"], s["F"], s["G"]):
            self.assertEqual(int(wd), (int(u) + int(v)) % 6)
            if int(wd) in (0, 1):
                self.assertEqual(F, "0")
            if int(wd) in (3, 4):
                self.assertEqual(F, "1")
            if int(wd) % 2 == 0:
                self.assertEqual(int(G), int(wd)//2)
        fl = w["flips"]
        self.assertEqual((fl["up"], fl["down"]), (fl["up_old_lower"], fl["down_old_upper"]))
        starts = w["starts"]
        self.assertEqual((starts["count"], starts["A"]), (72, 8))
        c = w["coordinate"]
        self.assertEqual(c["tags"]["two_sided"], c["tags"]["lower"] > 0 and c["tags"]["upper"] > 0)
        for pool, first in (("nine", 125), ("adjacent", 125), ("outside", 185)):
            self.assertEqual(self.replay(series(mode="genuine", d=0, pool=pool))["starts"]["first"], first)

    def test_half_scale_and_swapped_identity(self):
        half = self.replay(series(scale="half", mode="genuine", d=0))
        full = self.replay(series(mode="genuine", d=0))
        self.assertNotEqual(half["strings"]["u"], full["strings"]["u"])
        self.assertEqual(half["bridge_violations"], 0)
        w = self.replay(series(mode="swapped", d=11, scale="half"))
        ident = w["prediction"]["identity"]
        self.assertEqual(ident["other"], 0)
        self.assertEqual(ident["equal"] + ident["minus_one"], 72)
        p = w["prediction"]
        for lo, hi in zip(p["lower"], p["upper"]):
            self.assertLessEqual(hi - lo, 4)
        self.assertAlmostEqual(sum(p["lower"])/p["unit"], 72, delta=1e-6)

    def test_adversaries(self):
        shifted = self.replay(series(shift=1))
        self.assertEqual(shifted["task"]["shift"], 1)
        self.assertGreater(shifted["bridge_violations"], 0)  # a moved clock breaks the tag-digit bridge
        base = self.replay(series())
        self.assertNotEqual(base["strings"]["v"], shifted["strings"]["v"])
        self.assertEqual(base["strings"]["u"], shifted["strings"]["u"])
        self.assertEqual(base["restore_coordinate"]["changed"],
                         72 - sum(base["restore_coordinate"]["transitions"][i][i] for i in range(6)))

    # ---- finite histogram controls -----------------------------------------
    def test_atomic_controls(self):
        for b, D, key in (([32, 32, 0, 32, 32, 32], Fraction(1, 5), "all_trits"),
                          ([96, 96, 96, 0, 0, 96], Fraction(1, 2), "outer")):
            w = self.replay(dict(kind="histogram", b=b))
            self.assertEqual(Fraction(*w["stats"]["D"]), D)
            self.assertFalse(w["stats"]["integer"][key])  # the strict test fails exactly at equality
            self.assertEqual(w["stats"]["support"], 5 if D == Fraction(1, 5) else 4)
        w = self.replay(dict(kind="histogram", b=[2, 2, 2, 2, 2, 2]))
        self.assertEqual(Fraction(*w["stats"]["D"]), 0)
        self.assertTrue(w["stats"]["integer"]["all_trits"])

    def test_exhaustive_small_histograms(self):
        total = 0
        counter = {"even_not_two": 0, "two_not_even": 0, "outer_not_two": 0, "two_not_outer": 0}
        for b in product(range(14), repeat=6):
            B = sum(b)
            if B > 13:
                continue
            total += 1
            if not B:
                continue
            sq = sum(x*x for x in b)
            support = sum(1 for x in b if x)
            D = Fraction(6*sq, B*B) - 1
            low, up, slack = b[0] + b[1], b[3] + b[4], B - b[2] - b[5]
            if 5*sq < B*B:
                self.assertEqual(support, 6)
            if 4*sq < B*B:
                self.assertTrue(support >= 5 and low > 0 and up > 0)
            self.assertEqual(abs(low - up) < slack, low > 0 and up > 0)
            self.assertGreaterEqual(D, Fraction(6, support) - 1)
            even = b[0] > 0 and b[2] > 0 and b[4] > 0
            two = low > 0 and up > 0
            counter["even_not_two"] += even and not two
            counter["two_not_even"] += two and not even
            outer = b[0] > 0 and b[4] > 0
            counter["outer_not_two"] += outer and not two
            counter["two_not_outer"] += two and not outer
        self.assertEqual(total, 27132)
        # Visiting the even or the outer bins implies the two-sided test; the converse fails,
        # so U>0 and V>0 is the smaller observable.
        self.assertEqual(counter["even_not_two"], 0)
        self.assertEqual(counter["outer_not_two"], 0)
        self.assertGreater(counter["two_not_even"], 0)
        self.assertGreater(counter["two_not_outer"], 0)
        for b in list(product(range(5), repeat=6))[::97]:
            if 1 <= sum(b) <= 13:
                t = dict(kind="histogram", b=list(b))
                self.assertEqual(check.verify(t, gen.evaluate(t)["witness"])["status"], "verified")

    def test_tables(self):
        w = self.replay(read()["tasks"][14])
        cs = w["comparison"]["cauchy_schwarz"]
        self.assertTrue(cs["holds"])
        self.assertEqual(Fraction(*w["stats"]["D_q"]), 0)
        self.assertEqual(Fraction(*w["deleted_stats"]["D_q"]), 1)
        self.assertGreater(Fraction(*cs["rhs"]), Fraction(*cs["lhs"]))
        lone = self.replay(read()["tasks"][15])
        self.assertFalse(lone["stats"]["columns_full"])
        self.assertIsNone(lone["stats"]["q"])
        self.assertEqual(lone["stats"]["b"], [6]*6)

    # ---- guards ---------------------------------------------------------------
    def test_schema_and_semantics(self):
        self.reject(series(mode="genuine"), "no cofactor")
        self.reject(series(d=5), "coprime")
        self.reject(series(d=1), "cofactor")
        self.reject(series(shift=3), "bounded")
        self.reject(series(k=5), "bounded")
        self.reject(series(mode="swapped", shift=1), "clock")
        self.reject(series(pool="cyclic"), "bounded")
        self.reject(dict(kind="histogram", b=[0]*6), "empty")
        self.reject(dict(kind="table", table=[[1]*6]*6, deleted=[[2]*6]*6), "different starts")
        for bad in (series(k=True), series(d=True), series(shift=1.0), dict(kind="histogram", b=[1]*5),
                    dict(kind="histogram", b=[-1, 2, 2, 2, 2, 2]), dict(kind="table", table=[[1]*6]*5, deleted=None),
                    None, {"kind": 1}):
            self.assertEqual(gen.evaluate(bad)["status"], "rejected")
            fail(self, check.verify, bad, {})

    def test_witness_mutations(self):
        base = engine.evaluate("sixbin", series())["bundle"]
        for path, value in (
                (("task", "scale"), "half"), (("task", "d"), 11), (("task", "pool"), "adjacent"),
                (("task", "shift"), 1), (("version",), "sixbin/0"),
                (("starts", "first"), 126), (("starts", "A"), 9),
                (("unresolved",), 1), (("bridge_violations",), 1),
                (("flips", "up"), 0), (("within_budget",), True),
                (("conventions", "ties"), "ties are rounded"),
                (("deleted_coordinate", "b", 0), 99), (("deleted_coordinate", "B"), 73),
                (("deleted_coordinate", "D"), [0, 1]), (("deleted_coordinate", "support"), 7),
                (("deleted_coordinate", "A", 0, 0), [0, 1]),
                (("deleted_coordinate", "table", 0, 0), 99),
                (("deleted_coordinate", "tags", "two_sided"), False),
                (("genuine_coordinate", "q", 0), [1, 1]),
                (("restore_coordinate", "changed"), 0),
                (("restore_coordinate", "transitions", 0, 0), 99),
                (("comparison", "cauchy_schwarz", "lhs"), [9, 1]),
                (("comparison", "cauchy_schwarz", "within_diagonal_variance"), [0, 1]),
                (("comparison", "restore_character", 0, "norm"), [0, 1]),
                (("conclusion",), "normal"), (("tail",), 64)):
            with self.subTest(path=path):
                bad = copy.deepcopy(base)
                target = bad["witness"]
                for key in path[:-1]:
                    target = target[key]
                target[path[-1]] = value
                self.rehash_and_reject(bad)
        for i in (0, 20, 71):
            for name in ("u", "v", "w", "F", "G"):
                bad = copy.deepcopy(base)
                s = bad["witness"]["strings"][name]
                bad["witness"]["strings"][name] = s[:i] + str((int(s[i]) + 1) % 2) + s[i+1:]
                self.rehash_and_reject(bad)
        bad = copy.deepcopy(base)
        bad["witness"]["strings"]["w"] = bad["witness"]["strings"]["w"][:-1]
        self.rehash_and_reject(bad)
        bad = copy.deepcopy(base)
        bad["task"] = bad["witness"]["task"] = series(d=11)
        self.rehash_and_reject(bad)
        bad = copy.deepcopy(base)
        bad["replay"]["scope"] = "all late packets"
        self.rehash_and_reject(bad)
        swapped = engine.evaluate("sixbin", series(mode="swapped", d=11))["bundle"]
        for path, value in ((("prediction", "lower", 0), 0), (("prediction", "upper", 3), 0),
                            (("prediction", "unit"), 10**6), (("prediction", "identity", "other"), 1),
                            (("prediction", "deviation_lower", 0), 0), (("strings", "j"), "0"*72),
                            (("prediction", "lower", 1), 10**13)):
            with self.subTest(path=path):
                bad = copy.deepcopy(swapped)
                target = bad["witness"]
                for key in path[:-1]:
                    target = target[key]
                target[path[-1]] = value
                self.rehash_and_reject(bad)

    def test_histogram_mutations(self):
        base = engine.evaluate("sixbin", dict(kind="histogram", b=[3, 3, 0, 3, 3, 3]))["bundle"]
        for path, value in ((("stats", "D"), [0, 1]), (("stats", "support"), 6), (("stats", "support_floor"), 6),
                            (("stats", "integer", "all_trits"), True), (("stats", "tags", "two_sided"), False),
                            (("stats", "A", 2, 0), [1, 1]), (("stats", "occurrence_floor", 2), False),
                            (("stats", "digits_visited", 1), True), (("stats", "ladder", 0, 1), True),
                            (("task", "b", 2), 1)):
            with self.subTest(path=path):
                bad = copy.deepcopy(base)
                target = bad["witness"]
                for key in path[:-1]:
                    target = target[key]
                target[path[-1]] = value
                self.rehash_and_reject(bad)

    # ---- independence and cross-checks ----------------------------------------
    def test_checker_independence(self):
        tree = ast.parse(Path(check.__file__).read_bytes())
        for node in ast.walk(tree):
            self.assertNotIsInstance(node, (ast.Assert, ast.Div, ast.Import))
            if isinstance(node, ast.ImportFrom):
                self.assertIn(node.module, ("fractions", "math"))
            if isinstance(node, ast.Constant):
                self.assertNotIsInstance(node.value, float)

    def test_third_independent_series(self):
        """Direct rational sum with a different cut for twelve starts of the genuine packet."""
        w = self.replay(series(mode="genuine", d=0))
        starts = sorted(125 + a + j*20 for j in (0, 1, 2, 5, 6, 7, 10, 11, 12) for a in range(8))
        for i in range(0, 72, 6):
            n = starts[i]
            total = Fraction(0)
            for m in range(1, n + 90, 2):
                total += Fraction(2*3**(n - m), m) if m <= n else Fraction(2, m*3**(m - n))
            parts = {}
            for name, pick in (("u", lambda m: _is_s(m)), ("v", lambda m: not _is_s(m))):
                value = Fraction(0)
                for m in range(1, n + 90, 2):
                    if pick(m):
                        value += Fraction(2*3**(n - m), m) if m <= n else Fraction(2, m*3**(m - n))
                parts[name] = (value*6).__floor__() % 6
            self.assertEqual(str(parts["u"]), w["strings"]["u"][i])
            self.assertEqual(str(parts["v"]), w["strings"]["v"][i])
            self.assertEqual(str((total*3).__floor__() % 3), w["strings"]["G"][i])

    def test_frozen_holdout(self):
        data = (SPECS / "sixbin_holdout.json").read_bytes()
        self.assertEqual(hashlib.sha256(data).hexdigest(), FROZEN)
        tasks = json.loads(data)["tasks"]
        self.assertEqual(len(gen.domain({"tasks": tasks})), 12)
        for t in tasks[:8]:
            w = self.replay(t)
            self.assertEqual(w["kind"], t["kind"])
        w = self.replay(tasks[0])
        self.assertEqual(w["task"]["d"], 7)
        self.assertEqual(w["bridge_violations"], 0)
        self.assertEqual(Fraction(*self.replay(tasks[6])["stats"]["D"]), Fraction(1, 5))
        for t, why in zip(tasks[8:], ("different starts", "no cofactor", "coprime", "bounded")):
            self.reject(t, why)

    def test_engine_checkpoint(self):
        tasks = read()["tasks"]
        spec = {"tasks": [tasks[i] for i in (0, 11, 12, 14)]}
        with tempfile.TemporaryDirectory() as tmp:
            db1, db2 = [Path(tmp)/name for name in ("one.db", "two.db")]
            for path in (db1, db2):
                with proof_index.connection(path, create=True) as db:
                    db.execute("INSERT INTO meta VALUES ('sealed','false')")
            serial = engine.run(db1, "sixbin", spec)
            cut = engine.run(db2, "sixbin", spec, workers=2, max_tasks=1)
            self.assertEqual((cut["state"], cut["completed"]), ("budget cutoff", 1))
            resumed = engine.run(db2, "sixbin", spec, workers=2)
            self.assertEqual(resumed.pop("execution")["before"], 1)
            serial.pop("execution")
            self.assertEqual(serial, resumed)
            self.assertEqual((serial["state"], len(serial["frontier"])), ("matched", 4))
            with proof_index.connection(db2) as db:
                out = Path(tmp)/"proof.json"
                receipt = engine.export(db, serial["frontier"][0], out)
                self.assertEqual(receipt["sha256"], hashlib.sha256(out.read_bytes()).hexdigest())
                self.assertEqual(engine.verify(json.loads(out.read_bytes()))["id"], receipt["id"])


def _is_s(m):
    while m % 3 == 0:
        m //= 3
    while m % 5 == 0:
        m //= 5
    return m == 1


if __name__ == "__main__":
    unittest.main()
