"""Integrity and proof-direction regressions on fresh companion databases."""
from contextlib import closing
from copy import deepcopy
from pathlib import Path
import json
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from arithmetic_engine import proof_index as ix, proof_search as search
from arithmetic_engine import proof_multiplier as mul, proof_multiplier_check as mc


class IndexTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.index = Path(cls.temp.name) / "test.db"
        cls.inventory = ix.build(cls.index)

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def test_inventory(self):
        for kind, count in (("result",1064),("barrier",393),("declaration",7807),
                            ("constant",50),("family",27),("problem",15),("occurrence",28)):
            self.assertEqual(self.inventory["counts"][kind],count)
        self.assertEqual(self.inventory["broken"],[])

    def test_lock_agreement(self):
        lock=json.loads((ix.DOCS/"sources.json").read_text("utf-8"))
        rules=json.loads((ix.DOCS/"rules.json").read_text("utf-8"))
        self.assertEqual((lock["pin"],rules["pin"],self.inventory["pin"]),(ix.PIN,ix.PIN,ix.PIN))
        self.assertEqual(ix.sha(ix.DOCS/"rules.json"),lock["public_manifest"])
        for kind, count in (("constant",50),("family",27),("problem",15),("occurrence",28)):
            self.assertEqual(lock["counts"][kind],count)
        self.assertEqual(self.inventory["counts"]["note"],lock["counts"]["note"])

    def test_linked_evidence_is_checked_by_build(self):
        actual = ix.sha
        seen = []

        def changed(path):
            if path.name == "Phase77Tag.lean":
                seen.append(path)
                return "0" * 64
            return actual(path)

        candidate = Path(self.temp.name) / "modified.db"
        with patch.object(ix, "sha", changed):
            with self.assertRaisesRegex(ValueError, "linked source set differs"):
                ix.build(candidate)
        self.assertTrue(seen)
        self.assertFalse(candidate.exists())

    def test_read_only(self):
        with ix.connection(self.index) as db:
            with self.assertRaises(sqlite3.OperationalError):
                ix.log(db,"test","test","readonly")
            self.assertEqual(ix.lookup(db,"unknown_zz999")["state"],"unindexed topic")
            self.assertEqual(ix.lookup(db,"Pell",limit=1)["state"],"budget cutoff")
            self.assertEqual(ix.lookup(db,"BC-01",filters={"sign":"imaginary"})["state"],"empty match")
            self.assertEqual(ix.chain(db,"rule:crossings",1)["state"],"budget cutoff")
            with self.assertRaisesRegex(ValueError,"prose-only"):
                ix.chain(db,"GF-568")
            self.assertIn("rule:crossings",ix.impact(db,"rule:ringer"))
            self.assertNotIn("rule:boxes",ix.impact(db,"rule:ringer"))

    def test_clock_quantifier_cycle_and_private_inputs(self):
        with ix.connection(self.index) as db:
            original=ix.typed(db)
        for field in ("clock","quantifier","sign","multiplier","relation","endpoint","base"):
            changed=deepcopy(original)
            changed["rule:odd"]["scope"][field]="mutated"
            with self.assertRaisesRegex(ValueError,"incompatible "+field):
                ix.validate_graph(changed)
        bad=deepcopy(original)
        bad["rule:odd"]["requires"]["rule:five"]=bad["rule:five"]["scope"]
        with self.assertRaisesRegex(ValueError,"cycle"):
            ix.validate_graph(bad)
        bad=deepcopy(original)
        bad["rule:odd"]["private"]=True
        with self.assertRaisesRegex(ValueError,"private dependency"):
            ix.validate_graph(bad)
        bad=deepcopy(original)
        del bad["rule:odd"]
        with self.assertRaisesRegex(ValueError,"missing dependency"):
            ix.validate_graph(bad)
        bad=deepcopy(original)
        bad["rule:five"]["requires"]["rule:sample"]=bad["rule:sample"]["scope"]
        with self.assertRaisesRegex(ValueError,"finite prefix"):
            ix.validate_graph(bad)

    def test_refuse_legacy(self):
        with tempfile.TemporaryDirectory() as t:
            dbfile=Path(t)/"old.sqlite"
            with closing(sqlite3.connect(dbfile)) as db:
                db.execute("CREATE TABLE unrelated(x)")
            before=dbfile.read_bytes()
            with self.assertRaisesRegex(ValueError,"not a proof index"), ix.connection(dbfile,write=True):
                pass
            self.assertEqual(before,dbfile.read_bytes())

    def test_seal_and_withdraw(self):
        with tempfile.TemporaryDirectory() as t:
            seal=Path(t)/"snapshot.db"
            dest=Path(t)/"new.db"
            ix.snapshot(self.index,seal)
            with self.assertRaisesRegex(ValueError,"sealed"), ix.connection(seal,write=True):
                pass
            ix.snapshot(seal,dest,True)
            with ix.connection(dest,write=True) as db:
                ix.log(db,"withdraw","rule:ringer","test only")
                self.assertEqual(ix.chain(db,"rule:crossings")["state"],"requires review")
                self.assertEqual(ix.chain(db,"rule:boxes")["state"],"documented")
            with ix.connection(seal) as db:
                self.assertEqual(ix.chain(db,"rule:crossings")["state"],"conditional on external input")

    def test_export_and_rehash(self):
        task={"lag":2,"multiplier":5}
        witness=mul.evaluate(task)["witness"]
        bundle=search.certify("multiplier",task,witness)
        self.assertEqual(search.verify(bundle)["status"],"verified")
        wrong=deepcopy(bundle)
        wrong["task"]["lag"]=1
        with self.assertRaisesRegex(ValueError,"hash"):
            search.verify(wrong)
        for key in ("statement","quantifiers","boundary_loss","scope"):
            wrong=deepcopy(bundle)
            wrong["witness"][key]="different"
            wrong["id"]=ix.digest({k:v for k,v in wrong.items() if k!="id"})
            with self.assertRaises(ValueError):
                search.verify(wrong)
        forged=deepcopy(witness)
        forged["language"][0]["carries"][0]+=1
        with self.assertRaisesRegex(ValueError,"carry"):
            mc.verify(task,forged)
        with self.assertRaises(ValueError):
            mc.verify(dict(task,clock=19),witness)
        with self.assertRaises(ValueError):
            mul.domain({"multipliers":[5],"lag":2,"seeds":["١"]})
        negative={"multiplier":1,"lag":1,"target":1,"seeds":["0"]}
        reply=mul.evaluate(negative)
        self.assertIn("requested digit 1",reply["reason"])
        for key,val in [("digit",False),("where","endpoint"),("window",[])]:
            changed=deepcopy(reply["witness"])
            changed["points"][0][key]=val
            with self.assertRaises(ValueError):
                mc.verify(negative,changed)

    def test_empty_domain_and_exclusion(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/"copy.db"
            ix.snapshot(self.index,p)
            dest=Path(t)/"run.db"
            ix.snapshot(p,dest,True)
            with self.assertRaises(ValueError):
                search.run(dest,"multiplier",{"lag":2,"multipliers":[0]})
            spec={"lag":2,"multipliers":[1,2,3]}
            self.assertEqual(search.run(dest,"multiplier",spec,max_tasks=0)["state"],"budget cutoff")
            self.assertEqual(search.run(dest,"multiplier",spec)["state"],"verified exclusion")

    def test_failure_does_not_create_partial_data(self):
        with tempfile.TemporaryDirectory() as t:
            with self.assertRaises(FileExistsError):
                ix.build(self.index)
            fail=Path(t)/"malformed"
            for payload in ('{"x":0.125}','{"x":1,"x":2}', '{"v":NaN}'):
                fail.write_text(payload,encoding="utf8")
                with self.assertRaises(ValueError):
                    ix.exact_file(fail)


if __name__=="__main__":
    unittest.main()
