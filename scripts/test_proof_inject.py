"""Run with python3 -I -B -S scripts/test_proof_inject.py, also with -O."""

import ast
import copy
import hashlib
from itertools import combinations, product
import json
from math import factorial, gcd
from pathlib import Path
import sys
import unittest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from arithmetic_engine import proof_inject as search, proof_inject_check as check
from arithmetic_engine import proof_search as engine
from arithmetic_engine.verifier import digest, encode

SPECS = HERE.parent / "docs" / "engine" / "proof"
FROZEN = "77de252e50c0f0744d11c0d8518db8ac4f98cd938b7ba4a4549dd60a27df513e"
WIRED = "inject" in getattr(engine, "ADAPTERS", ())


def read(name="inject"):
    return json.loads((SPECS / (name+".json")).read_bytes())


def menu(**kw):
    return {**dict(kind="menu", colouring=[0, 1, 2, 3, 0, 1, 2, 3], target=[0, 1, 2, 3]), **kw}


def sub(**kw):
    return {**dict(kind="subpool", B=8, j=3, i=2, subpool=[5]), **kw}


def pre(**kw):
    return {**dict(kind="prefix", q=3, length=6, base=0), **kw}


def uni(**kw):
    return {**dict(kind="union", menus=[[0, 1, 0, 1], [0, 1, 0, 1, 2], [0, 0, 1, 1, 2, 2]]), **kw}


def mult(**kw):
    return {**dict(kind="multiplicity", r=6, colors=4), **kw}


def bundle(t):
    """Local analogue of the engine candidate: the task, witness and replay under one hash."""
    item = search.evaluate(t)
    if item["status"] != "certified":
        raise ValueError(item["reason"])
    w = json.loads(encode(item["witness"]))
    packed = dict(format="local", adapter="inject", task=t, witness=w,
                  replay=check.verify(t, w))
    return {**packed, "id": digest(packed)}


class Inject(unittest.TestCase):
    def replay(self, t):
        b = bundle(t)
        self.assertLess(len(encode(b)), 2**20)
        self.assertEqual(b["replay"]["evidence"], "Finite certificate")
        if WIRED:
            item = engine.evaluate("inject", t)
            self.assertEqual(item["status"], "certified", item["reason"])
            self.assertEqual(engine.verify(json.loads(encode(item["bundle"])))["conclusion"]["evidence"],
                             "Finite certificate")
        return b["witness"]["result"]

    def rehash_and_reject(self, bad):
        old = bad.pop("id")
        bad["id"] = digest({k: v for k, v in bad.items()})
        self.assertNotEqual(old, bad["id"])
        with self.assertRaises(ValueError):
            check.verify(bad["task"], bad["witness"])

    def reject(self, t, reason=""):
        item = search.evaluate(t)
        self.assertEqual(item["status"], "rejected")
        self.assertIsNone(item["witness"])
        self.assertIn(reason, item["reason"])
        with self.assertRaises(ValueError):
            check.verify(t, {"task": t})

    def test_schema_and_bounds(self):
        bad_tasks = (
            None, {}, dict(kind="nothing"), mult(r=True), mult(r=2), mult(r=15), mult(colors=1),
            mult(colors=6), mult(r=14, colors=5), mult(extra=1), mult(r=6.0),
            menu(colouring=[0, 1, 2]), menu(colouring=[0, 1, 2, 4]), menu(colouring=[0, 1, 2, True]),
            menu(target=[0, 1]), menu(target=[0, 1, 2, 3, 0, 1, 2]), menu(colouring=[1, 1, 1, 1], target=[0, 1, 1]),
            menu(colouring=[0]*9, target=[0]*7), menu(colouring="0123"),
            sub(B=3), sub(B=10), sub(j=1), sub(j=5), sub(i=0), sub(i=4), sub(subpool=[]),
            sub(subpool=[0, 0]), sub(subpool=list(range(8))), sub(subpool=[8]), sub(subpool=[True]),
            sub(B=4, j=4, i=4, subpool=[0, 1, 2]), pre(q=1), pre(q=5), pre(length=1), pre(length=8),
            pre(base=3), pre(base=-1), pre(q=True), uni(menus=[[0, 1]]), uni(menus=[[0], [0, 1, 4]]),
            uni(menus=[[0, 1, 2, 3]]*5), uni(menus=[[0], [0]]), uni(menus=[[0]*9, [0]*9]),
            uni(menus=[[0, 1], [0, 1, 4]]),
        )
        for bad in bad_tasks:
            with self.assertRaises(ValueError, msg=repr(bad)):
                search.domain({"tasks": [bad]})
            with self.assertRaises(ValueError):
                check.verify(bad, {})
            self.assertEqual(search.evaluate(bad)["status"], "rejected")
        for spec in (None, {}, {"tasks": []}, {"tasks": [mult()]*2}, {"tasks": [mult(r=3+i % 12, colors=2+i//12)
                                                                                 for i in range(33)]},
                     {"tasks": [mult()], "extra": True}):
            with self.assertRaises(ValueError):
                search.domain(spec)
        w = bundle(menu())["witness"]
        w["result"]["total"] = 1680.0
        with self.assertRaises(ValueError):
            check.verify(menu(), w)

    def test_development(self):
        spec = read()
        self.assertEqual(len(search.domain(spec)), 14)
        self.assertEqual(search.domain(spec), search.domain({"tasks": spec["tasks"][::-1]}))
        for t in search.domain(spec):
            self.replay(t)

    def test_coordinator_multiplicity_count(self):
        # Four colours, r = 4..14: 2,849 bounded vectors, all with r! >= C(r,2) prod n_i!.
        bounded = passed = 0
        for r in range(4, 15):
            w = self.replay(mult(r=r, colors=4))
            bounded += w["bounded"]
            passed += w["bounded_pass"]
            # Direct recount with a third method: weak compositions by stars and bars.
            cells = [m for m in product(range(r+1), repeat=4) if sum(m) == r and max(m) <= r-2]
            self.assertEqual(len(cells), w["bounded"])
            self.assertTrue(all(2*factorial(r) >= r*(r-1)*factorial(m[0])*factorial(m[1])
                                *factorial(m[2])*factorial(m[3]) for m in cells))
            # Tightness: two pairs give equality. Multiplicity r-1 and r both violate it.
            self.assertEqual(w["worst_ratio"], [1, 1])
            self.assertEqual(w["near_ratio"][0]*(r-1), 2*w["near_ratio"][1])
            self.assertEqual(w["const_ratio"][0]*r*(r-1), 2*w["const_ratio"][1])
            self.assertTrue(w["near_fails"] and w["const_fails"])
            self.assertEqual((w["near_count"], w["const_count"]), (12, 4))
        self.assertEqual((bounded, passed), (2849, 2849))

    def test_exhaustive_small_colourings(self):
        count = 0
        for col in product(range(3), repeat=4):
            for tg in product(range(3), repeat=3):
                if tg[0] not in col:
                    continue
                t = menu(colouring=list(col), target=list(tg))
                w = bundle(t)["witness"]["result"]
                count += 1
                B, r = 4, 3
                self.assertEqual(sum(row[1] for row in w["by_multiset"]), w["total"])
                for m, injections, seqs, per, cond in w["by_multiset"]:
                    prod = 1
                    for x in m:
                        prod *= factorial(x)
                    self.assertEqual(seqs, factorial(r)//prod)
                    self.assertEqual(injections, seqs*per)
                    self.assertEqual(cond, [prod//gcd(prod, 6), 6//gcd(prod, 6)])
                if w["hypothesis"]:
                    self.assertTrue(w["bound_holds"])
                    self.assertNotIn("common", w["transfer_failures"])
                    self.assertNotIn("with_replacement", w["transfer_failures"])
                else:
                    # Multiplicity 2 = r-1 for r = 3 meets the bound; multiplicity 3 violates it.
                    self.assertEqual(w["bound_holds"], max(w["target_multiset"]) < 3)
        self.assertGreater(count, 1000)

    def test_exhaustive_menu_with_four_labels(self):
        for col in ([0, 1, 2, 3, 0], [0, 0, 1, 1, 2], [0, 1, 0, 1, 0, 1], [3, 3, 3, 0, 0, 1]):
            for tg in product(range(4), repeat=4):
                if tg[0] not in col:
                    continue
                w = self.replay(menu(colouring=col, target=list(tg)))
                # Hypothesis max <= r-2 = 2 makes the ordering bound hold exactly.
                self.assertEqual(w["hypothesis"], max(w["target_multiset"]) <= 2)
                if w["hypothesis"]:
                    self.assertTrue(w["bound_holds"])
                else:
                    self.assertEqual(w["bound_holds"], False)

    def test_dropping_the_multiplicity_hypothesis_fails(self):
        w = self.replay(menu(colouring=[0, 0, 0, 1, 1, 2, 3, 0], target=[0, 0, 0, 1]))
        self.assertFalse(w["hypothesis"])
        self.assertFalse(w["bound_holds"])
        self.assertEqual(w["target_conditional"], [1, 4])
        self.assertEqual(w["bound"], [1, 6])
        self.assertIn("common", w["transfer_failures"])
        # With replacement has the same ordering law, so it fails the same way.
        self.assertIn("with_replacement", w["transfer_failures"])

    def test_wrong_pools_defeat_the_bound(self):
        cyc = self.replay(menu())
        self.assertEqual(cyc["target_probability"], [1, 105])
        self.assertEqual(cyc["models"]["cyclic"]["match"], [1, 4])
        self.assertEqual(cyc["models"]["cyclic"]["conditional"], [1, 4])
        self.assertEqual(cyc["models"]["common"]["conditional"], [1, 24])
        self.assertEqual(cyc["transfer_failures"], ["cyclic"])
        dis = self.replay(menu(colouring=[0, 0, 1, 1, 2, 2, 3, 3]))
        self.assertEqual(dis["models"]["disjoint"]["match"], [1, 1])
        self.assertEqual(dis["models"]["disjoint"]["conditional"], [1, 1])
        self.assertEqual(dis["transfer_failures"], ["disjoint"])
        self.assertGreater(dis["models"]["disjoint"]["match"][0] * dis["target_probability"][1],
                           dis["target_probability"][0] * dis["models"]["disjoint"]["match"][1])
        self.assertTrue(dis["hypothesis"] and dis["bound_holds"])

    def test_dependence(self):
        w = self.replay(menu())
        self.assertEqual(w["dependence"], dict(unconditional=[1, 4], conditional=[2, 7], dependent=True))
        w = self.replay(menu(colouring=[0, 0, 1, 1], target=[0, 0, 1]))
        self.assertEqual(w["dependence"]["conditional"], [1, 3])
        self.assertEqual(w["dependence"]["unconditional"], [1, 2])

    def test_subpool_conditioning(self):
        w = self.replay(sub())
        self.assertEqual(w["in_subpool"], [1, 8])
        self.assertEqual(w["per_index"], [1, 8])
        self.assertEqual(w["wrong"], [1, 1])
        self.assertEqual(w["right_bound"], [1, 6])
        self.assertEqual(w["inflation"], [8, 1])
        self.assertTrue(w["wrong_exceeds"] and w["diagonal_ok"])
        self.assertEqual((w["frozen_min"], w["frozen_max"]), ([0, 1], [1, 6]))
        # Conditioning on the draw being the first mismatch changes the mass.
        self.assertEqual(w["first_conditional"], [1, 7])
        self.assertEqual(w["first_conditioning_ratio"], [8, 7])
        # The correct normalization never exceeds the full pool for any subpool.
        for B, j in ((6, 3), (7, 4), (5, 2)):
            for i in range(1, j+1):
                for size in range(1, B-i+2):
                    if size >= B:
                        continue
                    for S in combinations(range(B), size):
                        t = sub(B=B, j=j, i=i, subpool=list(S))
                        r = bundle(t)["witness"]["result"]
                        self.assertTrue(r["diagonal_ok"])
                        self.assertEqual(r["wrong_exceeds"], size < B-j+1)
                        self.assertEqual(r["inflation"][0]*size, r["inflation"][1]*B)

    def test_prefixes_and_late_mismatches(self):
        w = self.replay(pre())
        self.assertEqual(w["nonconstant"], 726)
        self.assertEqual(w["second_times"], [2, 3, 4, 5, 6])
        self.assertEqual(w["late_first"], 2)
        self.assertEqual(w["witness_free"], [[j, 3**(6-j)-1] for j in range(1, 6)])
        self.assertEqual(sum(n for _, _, n in w["rows"]), 726)
        # No uniform rate: for every T there is a nonconstant pattern with second mismatch after T.
        for L in range(2, 8):
            r = self.replay(pre(q=2, length=L, base=0))
            # For q = 2 and L = 2 the only pair (1, 2) is the constant pattern, excluded.
            self.assertEqual(r["second_times"], list(range(2, L+1)) if L > 2 else [])
            self.assertEqual(r["late_first"], 1)
            for q in (2, 3, 4):
                r = bundle(pre(q=q, length=L, base=q-1))["witness"]["result"]
                self.assertEqual(sum(n for _, _, n in r["rows"]), q**L-q)

    def test_post_selected_union(self):
        w = self.replay(uni())
        self.assertTrue(w["fixed_bound_fails"])
        self.assertEqual(w["gain"], [7, 1])
        self.assertGreater(w["consistent"], 1)
        # A pattern fixed in advance is bounded by best_fixed, the adaptive union is not.
        self.assertLess(w["best_fixed"][0]*w["post_selected"][1], w["post_selected"][0]*w["best_fixed"][1])
        self.assertLessEqual(w["gain"][0], w["patterns"] * w["gain"][1])
        w = self.replay(uni(menus=[[1, 1], [1, 1, 1], [1, 1, 1, 1]]))
        self.assertEqual((w["post_selected"], w["post_selected_nonconstant"], w["best_fixed"]),
                         ([1, 1], [0, 1], [1, 1]))
        self.assertFalse(w["fixed_bound_fails"])
        self.assertEqual(w["nonconstant_consistent"], 0)
        # All-equal prefix menus: a nonconstant pattern needs a later witness stage.
        w = self.replay(uni(menus=[[0, 0], [0, 0, 0], [0, 0, 1, 1]]))
        self.assertEqual(w["nonconstant_consistent"], 1)
        self.assertEqual(w["best_pattern"], [0, 0, 1])

    def test_rehashed_false_claims(self):
        base = {k: bundle(t) for k, t in dict(
            multiplicity=mult(), menu=menu(), subpool=sub(), prefix=pre(), union=uni()).items()}
        changes = {
            "multiplicity": [(("result", "bounded"), 0), (("result", "near_fails"), False),
                             (("result", "worst_ratio"), [0, 1]), (("result", "bounded_pass"), 1),
                             (("result", "const_count"), 3)],
            "menu": [(("result", "models", "cyclic", "exceeds"), False),
                     (("result", "bound_holds"), False), (("result", "by_multiset", 0, 3), 0),
                     (("result", "transfer_failures"), []), (("result", "dependence", "dependent"), False),
                     (("result", "hypothesis"), False), (("result", "target_count"), 0),
                     (("result", "models", "disjoint", "match"), [1, 1]),
                     (("result", "target_multiset"), [4, 0, 0, 0])],
            "subpool": [(("result", "wrong_exceeds"), False), (("result", "inflation"), [1, 1]),
                        (("result", "diagonal_ok"), False), (("result", "first_conditional"), [1, 8]),
                        (("result", "rank"), 5), (("result", "wrong"), [1, 6])],
            "prefix": [(("result", "second_times"), [2, 3]), (("result", "witness_free"), []),
                       (("result", "nonconstant"), 729), (("result", "late_first"), 0)],
            "union": [(("result", "fixed_bound_fails"), False), (("result", "gain"), [1, 1]),
                      (("result", "post_selected"), [1, 1]), (("result", "patterns"), 3),
                      (("result", "best_pattern"), [0, 0, 0])],
        }
        for kind, rows in changes.items():
            for path, value in rows:
                with self.subTest(kind=kind, path=path):
                    bad = copy.deepcopy(base[kind])
                    target = bad["witness"]
                    for key in path[:-1]:
                        target = target[key]
                    self.assertNotEqual(target[path[-1]], value)
                    target[path[-1]] = value
                    self.rehash_and_reject(bad)
            for field, value in (("version", "proof_inject/0"), ("scope", "proved for every union"),
                                 ("kind", "other")):
                bad = copy.deepcopy(base[kind])
                bad["witness"][field] = value
                self.rehash_and_reject(bad)
            bad = copy.deepcopy(base[kind])
            bad["witness"]["conclusion"] = "normal for every bounded extension"
            self.rehash_and_reject(bad)
            bad = copy.deepcopy(base[kind])
            del bad["witness"]["result"]
            self.rehash_and_reject(bad)

    def test_task_mutation_and_endpoints(self):
        # A witness never survives a changed target, colour, base, normalization or endpoint.
        pairs = (
            (menu(), menu(target=[1, 0, 2, 3])), (menu(), menu(colouring=[0, 1, 2, 3, 0, 1, 2, 2])),
            (sub(), sub(subpool=[4])), (sub(), sub(i=3)), (sub(), sub(j=2)), (sub(), sub(B=9)),
            (pre(), pre(base=1)), (pre(), pre(length=5)), (pre(), pre(q=4)),
            (uni(), uni(menus=[[0, 1, 0, 1], [0, 1, 0, 1, 2], [0, 0, 1, 1, 2, 3]])),
            (uni(), uni(menus=[[0, 1, 0, 1], [0, 1, 0, 1, 2], [0, 0, 1, 1, 2, 2, 2]])),
            (mult(), mult(r=7)), (mult(), mult(colors=3)))
        for a, b in pairs:
            w = bundle(a)["witness"]
            with self.assertRaises(ValueError):
                check.verify(b, w)
            w2 = bundle(b)["witness"]
            with self.assertRaises(ValueError):
                check.verify(a, w2)
            bad = copy.deepcopy(w)
            bad["task"] = b
            if w["result"] == w2["result"]:
                # Symmetric menus (equal counts) share a result. Only the task field then differs.
                self.assertEqual(check.verify(b, bad)["status"], "verified")
            else:
                with self.assertRaises(ValueError):
                    check.verify(b, bad)

    def test_checker_independence(self):
        for node in ast.walk(ast.parse(Path(check.__file__).read_bytes())):
            self.assertNotIsInstance(node, (ast.Assert, ast.Div, ast.Import))
            if isinstance(node, ast.ImportFrom):
                self.assertIn(node.module, ("itertools", "math"))
        for node in ast.walk(ast.parse(Path(search.__file__).read_bytes())):
            self.assertNotIsInstance(node, ast.Assert)

    def test_reserved(self):
        data = (SPECS / "inject_holdout.json").read_bytes()
        self.assertEqual(hashlib.sha256(data).hexdigest(), FROZEN)
        tasks = search.domain(json.loads(data))
        self.assertEqual(len(tasks), 9)
        by = {}
        for t in tasks:
            by.setdefault(t["kind"], []).append((t, self.replay(t)))
        self.assertEqual(len(by["multiplicity"]), 2)
        for t, w in by["multiplicity"]:
            if t["r"] == 3:
                # Edge: for r = 3 multiplicity r-1 meets the bound with equality.
                self.assertFalse(w["near_fails"])
                self.assertEqual(w["near_ratio"], [1, 1])
                self.assertTrue(w["const_fails"])
            else:
                self.assertEqual(w["bounded_pass"], w["bounded"])
                self.assertTrue(w["near_fails"])
        for t, w in by["menu"]:
            self.assertTrue(w["hypothesis"] and w["bound_holds"])
            self.assertNotIn("common", w["transfer_failures"])
            self.assertEqual(sum(row[1] for row in w["by_multiset"]), w["total"])
        for t, w in by["subpool"]:
            self.assertTrue(w["diagonal_ok"])
            self.assertEqual(w["inflation"][0]*w["size"], w["inflation"][1]*t["B"])
        (t, w), = by["prefix"]
        self.assertEqual(w["nonconstant"], 4**5-4)
        self.assertEqual(w["second_times"], [2, 3, 4, 5])
        self.assertEqual(w["late_first"], 3)
        gains = sorted(w["fixed_bound_fails"] for t, w in by["union"])
        self.assertEqual(gains, [False, True])

    @unittest.skipUnless(WIRED, "inject adapter not wired into proof_search yet")
    def test_engine_checkpoint(self):
        import tempfile
        from arithmetic_engine import proof_index
        tasks = read()["tasks"]
        spec = {"tasks": [tasks[i] for i in (0, 3, 7, 10)]}
        with tempfile.TemporaryDirectory() as tmp:
            db1, db2 = [Path(tmp)/name for name in ("one.db", "two.db")]
            for path in (db1, db2):
                with proof_index.connection(path, create=True) as db:
                    db.execute("INSERT INTO meta VALUES ('sealed','false')")
            serial = engine.run(db1, "inject", spec)
            cut = engine.run(db2, "inject", spec, workers=2, max_tasks=1)
            self.assertEqual((cut["state"], cut["completed"]), ("budget cutoff", 1))
            resumed = engine.run(db2, "inject", spec, workers=2)
            self.assertEqual(resumed.pop("execution")["before"], 1)
            serial.pop("execution")
            self.assertEqual(serial, resumed)


if __name__ == "__main__":
    unittest.main()
