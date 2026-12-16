"""Run with python3 -I -B -S scripts/test_proof_patterns.py, also with -O."""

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
from arithmetic_engine import proof_patterns as search, proof_patterns_check as check
from arithmetic_engine import proof_index, proof_search as engine
from arithmetic_engine.verifier import digest, encode

SPECS = HERE.parent / "docs" / "engine" / "proof"
FROZEN = "35d5ea4f8292ce46bc496ac8eabcc855553e9e29f6a7897c495bcfc21d21a6a5"


def read(name="patterns"):
    return json.loads((SPECS / (name+".json")).read_bytes())


def task(**kwargs):
    return {**dict(q=17, bound=1, numerators=[0,1,0,0], denominator=1,
                   later=0, claim="fixed-next"), **kwargs}


class Patterns(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base = engine.evaluate("patterns", task())["bundle"]

    def replay(self, t):
        item = engine.evaluate("patterns", t)
        self.assertEqual(item["status"], "certified", item["reason"])
        bundle = json.loads(encode(item["bundle"]))
        verified = engine.verify(bundle)
        self.assertEqual(verified["conclusion"]["evidence"], "Finite certificate")
        self.assertLess(len(encode(bundle)), 2**20)
        return bundle["witness"]

    def rehash_and_reject(self, bad):
        bad.pop("id")
        bad["id"] = digest(bad)
        self.assertEqual(bad["id"], digest({k:v for k,v in bad.items() if k != "id"}))
        with self.assertRaises(ValueError):
            engine.verify(bad)

    def reject(self, t, reason=""):
        item = search.evaluate(t)
        self.assertEqual(item["status"], "rejected")
        self.assertIsNone(item["witness"])
        self.assertIn(reason, item["reason"])
        with self.assertRaises(ValueError):
            check.verify(t, {"task":t})
        bad = copy.deepcopy(self.base)
        bad["task"] = bad["witness"]["task"] = t
        self.rehash_and_reject(bad)

    def test_development(self):
        spec = read()
        tasks = spec["tasks"]
        self.assertEqual(len(search.domain(spec)), 13)
        self.assertEqual(search.domain(spec), search.domain({"tasks":tasks[::-1]}))
        for t, diff in zip(tasks[:5], ([-1,-1,-1], [0,1,0], [1,1,1], [-1,0,0], [-2,0,-1])):
            w = self.replay(t)
            f = w["focus"]
            self.assertEqual(f["differences"], diff)
            self.assertEqual(f["earliest"], 1 if diff[0] else 2)
            for weights in product(range(2), repeat=4):
                left = sum(a*b for a,b in zip(t["numerators"], weights))
                right = f["background"]*sum(weights) + sum(a*b for a,b in zip(diff,weights[1:]))
                self.assertEqual(Fraction(left,t["denominator"]), Fraction(right,f["scale"]))
        self.assertEqual(w["toy"]["union_columns"], [[129,34],[289,34]])
        for t in tasks[5:]:
            self.reject(t)

    def test_product_and_both_orders(self):
        toy = self.base["witness"]["toy"]
        q = 17
        self.assertEqual((toy["current"], toy["frozen"], toy["tested"]), (289,68,24))
        self.assertEqual([row["diff"] for row in toy["patterns"]],
                         [list(d) for d in product(range(-1,2), repeat=3)])
        for row in toy["patterns"]:
            a,b,c = row["diff"]
            for name in ("x_first","y_first","rows","columns"):
                self.assertEqual(sum(h*f for h,f in row[name]), row["hits"])
            if a or b:
                self.assertEqual(row["active"], 1 if a else 2)
                self.assertEqual(row["columns"], [[q,68]])
                self.assertEqual(row["x_first" if a else "y_first"], [[1,68*q]])
                self.assertEqual(row["hits"], q*68)
            else:
                self.assertEqual(row["active"], 0)
                self.assertEqual(row["hits"], q*q*(34 if c else 68))
        self.assertEqual(toy["union_columns"], [[65,34],[169,34]])

    def test_counterexamples(self):
        toy = self.base["witness"]["toy"]
        self.assertEqual(toy["obstruction"], dict(diff=[1,0,0], worst_column=[1,17],
                                                   min_bad_next=4, safe_for_all=0))
        for x in range(17):
            bad = [u for u in range(17) if (u+x)%17 == 0]
            self.assertEqual(bad, [(-x)%17])
        x, _, u, _, w = toy["changed_label"]
        self.assertNotEqual((x+u)%17, 0)
        self.assertEqual((x+u-w)%17, 0)
        self.reject(task(later=-1), "changed")
        self.replay(task(numerators=[0,1,0,-1], later=-1))

    def test_symbolic_bounds(self):
        b = self.base["witness"]["budgets"]
        self.assertEqual(b["gram_factor"] * 16, b["delta_factor"])
        self.assertLess(b["delta_factor"], 5600)
        first = Fraction(*b["first_delta"])
        self.assertEqual(first, 5200*32**6*65**2*Fraction(4,25)**32)
        self.assertLess(first, Fraction(1,16))
        self.assertLess(b["log2_cap_at_32"], -4)
        self.assertLess(b["log2_step_at_32"], 0)
        self.assertEqual(b["tail"]["multiplicity"], 1)
        self.assertLess(len(encode(b)), 1024)

    def test_rehashed_false_claims(self):
        for path,value in (
                (("focus","earliest"),2), (("focus","scale"),True),
                (("toy","patterns",0,"x_first",0,0),0),
                (("toy","patterns",0,"y_first",0,1),0),
                (("toy","patterns",13,"active"),1),
                (("toy","patterns",14,"active"),3),
                (("toy","patterns",26,"hits"),0),
                (("toy","union_columns"),[[17,68]]),
                (("toy","obstruction","safe_for_all"),1),
                (("toy","changed_label"),[0]*5),
                (("budgets","tail","mass"),"0"),
                (("budgets","count"),["bounded overhead"]),
                (("budgets","first_delta"),[1,0]),
                (("budgets","pattern_cap"),"(2R+1)^j"),
                (("budgets","log2_cap_at_32"),0),
                (("budgets","delta_factor"),5199),
                (("version",),"proof_patterns/0"),
                (("conclusion",),"normal for every bounded sequence")):
            with self.subTest(path=path):
                bad = copy.deepcopy(self.base)
                target = bad["witness"]
                for key in path[:-1]:
                    target = target[key]
                target[path[-1]] = value
                self.rehash_and_reject(bad)
        bad = copy.deepcopy(self.base)
        bad["replay"]["scope"] = "simultaneously all continuations"
        self.rehash_and_reject(bad)
        bad = copy.deepcopy(self.base)
        del bad["witness"]["toy"]["patterns"][-1]
        self.rehash_and_reject(bad)

    def test_schema_and_bounds(self):
        for bad in (task(q=True), task(q=18), task(q=2**10000), task(bound=3),
                    task(denominator=False), task(later=True), task(numerators=[0,1,False,0]),
                    task(numerators=[0,1,0]), task(numerators=[0,1,0,65]),
                    task(numerators=[0,1.0,0,0]), task(claim=[]), task(status="verified")):
            with self.assertRaises(ValueError):
                search.domain({"tasks":[bad]})
            with self.assertRaises(ValueError):
                check.verify(bad, self.base["witness"])
            self.assertEqual(search.evaluate(bad)["status"], "rejected")
        for spec in (None, {}, {"tasks":[]}, {"tasks":[task()]*2}, {"tasks":[task()]*17},
                     {"tasks":[task()], "extra":True}):
            with self.assertRaises(ValueError):
                search.domain(spec)
        for d in (-1,0):
            self.reject(task(denominator=d))
        w = copy.deepcopy(self.base["witness"])
        w["focus"]["earliest"] = 1.0
        with self.assertRaises(ValueError):
            check.verify(task(), w)

    def test_engine_checkpoint(self):
        tasks = read()["tasks"]
        spec = {"tasks":[tasks[i] for i in (0,1,5,6)]}
        with tempfile.TemporaryDirectory() as tmp:
            db1, db2 = [Path(tmp)/name for name in ("one.db","two.db")]
            for path in (db1,db2):
                with proof_index.connection(path, create=True) as db:
                    db.execute("INSERT INTO meta VALUES ('sealed','false')")
            serial = engine.run(db1, "patterns", spec)
            cut = engine.run(db2, "patterns", spec, workers=2, max_tasks=1)
            self.assertEqual((cut["state"], cut["completed"]), ("budget cutoff",1))
            resumed = engine.run(db2, "patterns", spec, workers=2)
            self.assertEqual(resumed.pop("execution")["before"], 1)
            serial.pop("execution")
            self.assertEqual(serial, resumed)
            self.assertEqual((serial["state"],len(serial["frontier"])), ("matched",2))
            with proof_index.connection(db2) as db:
                out = Path(tmp)/"proof.json"
                receipt = engine.export(db, serial["frontier"][0], out)
                self.assertEqual(receipt["sha256"], hashlib.sha256(out.read_bytes()).hexdigest())
                self.assertEqual(engine.verify(json.loads(out.read_bytes()))["id"], receipt["id"])

    def test_checker_independence(self):
        for node in ast.walk(ast.parse(Path(check.__file__).read_bytes())):
            self.assertNotIsInstance(node, (ast.Assert, ast.Div, ast.Import))
            if isinstance(node, ast.ImportFrom):
                self.assertIn(node.module, ("itertools","math"))

    def test_reserved(self):
        data = (SPECS / "patterns_holdout.json").read_bytes()
        self.assertEqual(hashlib.sha256(data).hexdigest(), FROZEN)
        spec = json.loads(data)
        self.assertEqual(len(search.domain(spec)), 7)
        for t,label,total in zip(spec["tasks"][:2], (2,1), (120,24)):
            w = self.replay(t)
            self.assertEqual(w["focus"]["earliest"], label)
            self.assertEqual(w["toy"]["tested"], total)
            self.assertEqual(w["toy"]["obstruction"]["worst_column"], [1,19])
        for t,reason in zip(spec["tasks"][2:], ("all equal","first difference","changed",
                                                  "common denominator","freeze")):
            self.reject(t, reason)


if __name__ == "__main__":
    unittest.main()
