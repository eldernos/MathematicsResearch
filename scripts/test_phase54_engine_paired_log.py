"""Regressions for the paired-log decision rule and portable receipts."""

import json
import os
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from arithmetic_engine import paired_log
from arithmetic_engine.phase54_checkpoints import encode

SCRIPT_DIR = Path(__file__).resolve().parent
ENGINE = Path(os.environ.get("P54_TEST_ENGINE", SCRIPT_DIR / "arithmetic_research_engine.py"))


def case(q, n, anchored, budget=100000):
    return {"kind": "pair", "q": q, "n": n, "anchored": anchored, "budget": budget}


class PairedLogTests(unittest.TestCase):
    def test_promote_and_positive_margins(self):
        result = paired_log.evaluate(case(81, 80, True))
        self.assertEqual(result["decision"], "PROMOTE")
        self.assertEqual(result["kappa"], 73)
        self.assertEqual(result["window"], [42, 82])
        self.assertTrue(result["heads_certified"])
        self.assertEqual(len(result["shift_margins"]), 41)
        self.assertTrue(result["complete"])
        self.assertEqual([row["count_lower"] for row in result["alphabets"]], [0] * 6)
        self.assertTrue(all(row["exhaustive"] for row in result["alphabets"]))
        self.assertTrue(all(row["realized"] is False and row["literal_below_S_n"]
                            for row in result["controls"].values()))
        self.assertTrue(result["anchors"])
        self.assertTrue(all(row["head"] == "L_q" for row in result["anchors"]))

    def test_reject_card_and_unanchored_pair(self):
        card = paired_log.evaluate({"kind": "card", "id": paired_log.CARD})
        self.assertEqual((card["decision"], card["stock_margin"]), ("REJECT", 88))
        self.assertEqual(card["original_distinct_word_count"], 28)
        self.assertEqual(card["translated_distinct_word_count"], 28)
        self.assertEqual(card["word_set_intersection_count"], 0)
        self.assertEqual(len(card["base4_proxy_digits_2_through_46"]), 45)
        row = paired_log.evaluate(case(27, 26, False))
        self.assertEqual(row["decision"], "REJECT")
        self.assertTrue(any(r["witness"] for r in row["alphabets"]))
        proxy = row["margin_counterexample"]
        self.assertEqual((proxy["before_word_count"], proxy["after_word_count"]), (11, 8))
        self.assertEqual(proxy["L_q_first_distance32"], [74702442, 45772075])

    def test_integrality_anchor_only_applies_to_L(self):
        result = paired_log.evaluate(case(27, 26, True))
        anchor = next(row for row in result["anchors"] if row["prime"] == 7)
        self.assertEqual((anchor["head"], anchor["S_n_denominator_valuation"]), ("L_q", 4))
        l_q, s_n = paired_log.heads_at(27, 26)
        self.assertEqual(anchor["residue"], paired_log.residue(7*l_q, 7))
        with self.assertRaisesRegex(ValueError, "integrality"):
            paired_log.residue(7*s_n, 7)
        self.assertEqual(paired_log.evaluate(case(27, 27, True))["decision"], "REJECT")

    def test_missing_anchor_and_budget_exhaustion(self):
        row = paired_log.evaluate(case(81, 80, True, 2))
        self.assertEqual(row["decision"], "UNDECIDED")
        self.assertTrue(row["budget_exhausted"])
        self.assertEqual(row["work"], 2)
        self.assertTrue(any(not row["exhaustive"] for row in row["alphabets"]))
        self.assertFalse(any(a["count_lower"] for a in row["alphabets"]))
        self.assertNotEqual(paired_log.evaluate(case(81, 80, False, 2))["decision"], "PROMOTE")

    def test_admissible_sieve(self):
        primes = (3, 5, 7, 11, 13, 17)
        all_nonzero = {p: set(range(1, p)) for p in primes}
        self.assertFalse(paired_log.sieve_bound(255255, 4, all_nonzero)["constructible"])
        row = paired_log.evaluate(case(243, 242, False, 100))
        self.assertEqual(row["decision"], "REJECT")
        self.assertTrue(row["steering"]["constructible"])
        self.assertEqual(row["steering"]["density_count_floor"], 181051928194749238899299)
        self.assertEqual(row["steering"]["crt_error_bound"], 64705475)

    def test_cli_resume_export_and_replay(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            manifest, job, receipt = root / "run.json", root / "job", root / "receipt.json"
            cases = [case(81, 80, True), case(27, 26, False), case(81, 80, True, 2)]
            manifest.write_text(encode({"job": paired_log.JOB, "evaluations": cases}), encoding="utf-8")

            def cli(*args, check=True):
                env = {**os.environ, "PYTHONPATH": os.pathsep.join(
                    [str(SCRIPT_DIR), str(ENGINE.parent), os.environ.get("PYTHONPATH", "")]
                )}
                return subprocess.run([sys.executable, "-P", "-B", str(ENGINE), "paired-log", *map(str, args)],
                                      env=env, check=check, capture_output=True, text=True)

            cli("run", manifest, job, "--batches", 1)
            first = json.loads(cli("status", job).stdout)
            self.assertEqual(first["cursor"], 1)
            cli("run", manifest, job, "--batches", 2)
            cli("run", manifest, job, "--batches", 2)
            final = json.loads(cli("status", job).stdout)
            self.assertEqual([row["cursor"] for row in final["stages"]], [1, 2, 3])
            self.assertEqual(first["stages"][0], final["stages"][0])
            snapshot = root / "sealed.sqlite"
            sealed = json.loads(cli("snapshot", job, snapshot).stdout)
            self.assertEqual((sealed["cursor"], sealed["integrity"]), (3, "ok"))
            with closing(sqlite3.connect(snapshot)) as db:
                self.assertEqual(db.execute("SELECT count(*) FROM stages").fetchone(), (3,))

            receipt.write_text(cli("export", job).stdout, encoding="utf-8")
            expected = {"verified": 3, "decisions": ["PROMOTE", "REJECT", "UNDECIDED"]}
            self.assertEqual(json.loads(cli("replay", manifest, receipt).stdout), expected)
            packet = json.loads(receipt.read_bytes())
            packet["stages"][0]["result"]["decision"] = "REJECT"
            receipt.write_text(encode(packet), encoding="utf-8")
            failed = cli("replay", manifest, receipt, check=False)
            self.assertEqual(failed.returncode, 2)
            self.assertIn("receipt does not replay", failed.stderr)


if __name__ == "__main__":
    unittest.main()
