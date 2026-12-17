"""Version labels are not implication rules. Candidate scope is immutable."""
from copy import deepcopy
import tempfile
from pathlib import Path
import unittest

from arithmetic_engine import proof_index as ix, proof_search as search
from arithmetic_engine.proof_lineage import lineage


class LineageTests(unittest.TestCase):
    def test_chronology(self):
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / "catalogue.db"
            ix.build(f)
            with ix.connection(f) as db:
                result = lineage(db, "GF-506")
                self.assertEqual(result["strongest"], "GF-548")
                self.assertIsNone(result["deployment"])
                self.assertEqual({edge["relation"] for v in result["versions"]
                                  for edge in v["links"]},
                                 {"formalizes", "related", "improves", "depends on"})
                with self.assertRaises(ValueError):
                    lineage(db, "GF-564")

    def test_scope_guard(self):
        task = dict(identity="odd", base=3, prime=5, multiplier=2,
                    menu=[0,1,2,3], frequency=1, quantifier="each_fixed_background")
        bundle = search.evaluate("primepower", task)["bundle"]
        for field, value in [("version", "bad"), ("lift", True), ("window_offset", 10**20),
                             ("residues", [True, 3, 4, 2])]:
            tampered = deepcopy(bundle["witness"])
            tampered[field] = value
            with self.assertRaises(ValueError):
                search.certify("primepower", task, tampered)
        for q in ("specific_path", "every_background_one_mask", "every_path"):
            with self.assertRaises(ValueError):
                search.certify("primepower", dict(task, quantifier=q), bundle["witness"])

    def test_replay_by_id(self):
        for adapter in ("pell", "primepower"):
            spec = ix.exact_file(ix.DOCS / (adapter + "_holdout.json"))
            tasks = search.generator(adapter).domain(spec)
            positive = next(b["bundle"] for b in (search.evaluate(adapter,t) for t in tasks)
                            if b["status"]=="certified")
            self.assertEqual(search.verify(positive)["id"],positive["id"])

    def test_tail_and_collapse(self):
        from arithmetic_engine import proof_primepower_check as check
        task = dict(identity="odd", base=3, prime=5, multiplier=2,
                    menu=[0], frequency=1, quantifier="each_fixed_background")
        msg = search.evaluate("primepower",task)["bundle"]["replay"]["statement"]
        self.assertIn("only for replay k=4",msg)
        self.assertIn("2/(12*5^k)",msg)
        task["menu"]=[0,4]
        obstruction=search.evaluate("primepower",task)["metrics"]["obstruction"]
        self.assertEqual(check.check_obstruction(task,obstruction)["status"],"verified obstruction")
        with self.assertRaises(ValueError):
            check.check_obstruction(dict(task,base=5),obstruction)
        for key in obstruction:
            with self.assertRaises(ValueError):
                check.check_obstruction(task,dict(obstruction,**{key:None}))

    def test_trivial_orbit(self):
        from arithmetic_engine import proof_primepower_check as check
        task = dict(identity="odd", base=5, prime=3, multiplier=2,
                    menu=[0,6], frequency=1, quantifier="each_fixed_background")
        ob = search.evaluate("primepower",task)["metrics"]["obstruction"]
        result = check.check_obstruction(task,ob)
        self.assertEqual(result["reduced_exponent"],0)
        self.assertIn("Inner product 1",result["statement"])
        extra = dict(task, identity="free", prime=7, multiplier=49, frequency=-343)
        self.assertEqual(search.evaluate("primepower",extra)["metrics"]["selection"],"development")
