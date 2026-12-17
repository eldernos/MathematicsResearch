"""Tests and mutation controls for arithmetic_engine/proof_graph_check.py (independent verifier)."""

import copy
import json
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from arithmetic_engine import proof_graph_check as pg  # noqa: E402

CHECKER = os.path.join(HERE, "arithmetic_engine", "proof_graph_check.py")
# The sealed (task, witness) pair, copied verbatim from sealed/witness.json.
SEALED = {"task": {"depth": 6, "prefix": 3, "slope": 18}, "witness": {"price_tenths": 70, "potential_tenths": [-45, -30, -18, -8, 0, 0, 0, 0, 0, 0, 0, -2, -9, -15, -21, -28, -34, -40, -40, -45, -49, -52, -54, -54, -54, -59, -62, -121, -117, -113, -108, -102, -95, -87, -79, -71, -61, -53, -45, -43, -38, -33, -34, -30, -27, -31, -29, -27, -33, -34, -35, -43, -46, -49, -22, -20, -19, -19, -19, -18, -18, -18, -18, -35, -39, -42, -47, -49, -51, -53, -54, -54, -54, -54, -54, -59, -58, -57, -58, -56, -55, -182, -180, -177, -171, -169, -167, -161, -159, -157, -150, -148, -146, -138, -136, -134, -125, -123, -121, -111, -109, -106, -96, -94, -91, -87, -89, -91, -62, -60, -57, -46, -44, -42, -32, -30, -28, -25, -24, -24, -20, -19, -20, -24, -24, -25, -28, -30, -32, -42, -44, -46, -57, -60, -62, -91, -89, -87, -91, -94, -96, -106, -109, -111, -121, -123, -125, -134, -136, -138, -146, -148, -150, -157, -159, -161, -167, -169, -171, -177, -180, -182, -55, -56, -58, -57, -58, -59, -54, -54, -54, -54, -54, -53, -51, -49, -47, -42, -39, -35, -18, -18, -18, -18, -19, -19, -19, -20, -22, -49, -46, -43, -35, -34, -33, -27, -29, -31, -27, -30, -34, -33, -38, -43, -45, -53, -61, -71, -79, -87, -95, -102, -108, -113, -117, -121, -62, -59, -54, -54, -54, -52, -49, -45, -40, -40, -34, -28, -21, -15, -9, -2, 0, 0, 0, 0, 0, 0, 0, -8, -18, -30, -45], "edges": 729, "range_tenths": 182}}
DIGEST = "d169759dc864741001fccf5e3d65a015d359be8f9c8b94ba622d3a86f96e184c"


def mutated(task=None, **witness_changes):
    doc = copy.deepcopy(SEALED)
    if task:
        doc["task"].update(task)
    doc["witness"].update(witness_changes)
    return doc["task"], doc["witness"]


def word_index(text):
    v = 0
    for ch in text:
        v = 3 * v + int(ch)
    return v


class SealedWitness(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.summary = pg.verify(SEALED["task"], SEALED["witness"])

    def test_verified(self):
        s = self.summary
        self.assertEqual(s["status"], "verified")
        self.assertEqual(s["edges_checked"], 729)
        self.assertEqual(s["potential_sha256"], DIGEST)
        self.assertEqual((s["endpoint_tenths"], s["range_tenths"], s["constant_tenths"]), (1560, 182, 1742))
        self.assertLessEqual(s["constant_tenths"], 1750)

    def test_touching_edges_include_extremal_cycle(self):
        for w in ("020202", "202020"):
            self.assertIn(w, self.summary["touching_edges"])

    def test_summary_is_json_integer_only(self):
        text = json.dumps(self.summary)
        json.loads(text, parse_float=lambda x: self.fail("float in summary"))


class Mutations(unittest.TestCase):
    def assertRejected(self, task, witness, fragment=""):
        with self.assertRaises(ValueError) as ctx:
            pg.verify(task, witness)
        self.assertIn(fragment, str(ctx.exception))

    def test_slope(self):
        for s in (17, 16, 0):
            self.assertRejected(*mutated(task={"slope": s}), fragment="fails")
        self.assertRejected(*mutated(task={"slope": 19}), fragment="budget")

    def test_prefix(self):
        self.assertRejected(*mutated(task={"prefix": 2}), fragment="fails")

    def test_sign(self):
        pot = [-x for x in SEALED["witness"]["potential_tenths"]]
        self.assertRejected(*mutated(potential_tenths=pot), fragment="fails")

    def test_one_edge(self):
        pot = list(SEALED["witness"]["potential_tenths"])
        pot[word_index("20202")] += 1   # target of the tight edge 020202
        self.assertRejected(*mutated(potential_tenths=pot), fragment="edge 020202 fails")

    def test_one_edge_other_tight(self):
        pot = list(SEALED["witness"]["potential_tenths"])
        pot[word_index("02020")] += 1   # target of the tight edge 202020
        self.assertRejected(*mutated(potential_tenths=pot), fragment="fails")

    def test_range(self):
        self.assertRejected(*mutated(range_tenths=181), fragment="range_tenths")
        self.assertRejected(*mutated(potential_tenths=SEALED["witness"]["potential_tenths"][:-1]),
                            fragment="3^(depth-1)")
        pot = list(SEALED["witness"]["potential_tenths"])
        pot[0] = -200
        self.assertRejected(*mutated(potential_tenths=pot, range_tenths=200), fragment="budget")
        pot = list(SEALED["witness"]["potential_tenths"])
        pot[0] = -2 * 10 ** 6
        self.assertRejected(*mutated(potential_tenths=pot, range_tenths=2 * 10 ** 6), fragment="size")

    def test_domain(self):
        for task in ({"depth": 2}, {"depth": 7}, {"prefix": 0}, {"prefix": 6}, {"slope": -1}, {"slope": 25}):
            self.assertRejected(*mutated(task=task), fragment="out of range")
        self.assertRejected(*mutated(price_tenths=69), fragment="price_tenths")
        self.assertRejected(*mutated(price_tenths=71), fragment="price_tenths")
        self.assertRejected(*mutated(edges=728), fragment="edges")
        self.assertRejected(*mutated(edges=True), fragment="non-integer")
        pot = list(SEALED["witness"]["potential_tenths"])
        pot[5] = True
        self.assertRejected(*mutated(potential_tenths=pot), fragment="non-integer")
        task, wit = mutated()
        wit["extra"] = 1
        self.assertRejected(task, wit, fragment="exactly the keys")
        task, wit = mutated()
        task["slope"] = "18"
        self.assertRejected(task, wit, fragment="non-integer")

    def test_small_depth_cannot_reach_price_seven(self):
        # depth 3, no correction: the handoff table reports best price 0.80, so price 7 must fail.
        self.assertRejected({"depth": 3, "prefix": 1, "slope": 0},
                            {"price_tenths": 70, "potential_tenths": [0] * 9, "edges": 27, "range_tenths": 0},
                            fragment="fails")


class Boundary(unittest.TestCase):
    def test_closed_endpoint_is_checked(self):
        # -(2c+1) is zero at c=-1/2 and negative to its right.
        self.assertFalse(pg.nonnegative_on([-1, -2], (-1, 2), (0, 1))[0])
        self.assertTrue(pg.nonnegative_on([-1, -2], (-1, 1), (-1, 2))[0])
        self.assertFalse(pg.nonnegative_on([-1, -2], (-1, 1), (-499, 1000))[0])

    def test_double_and_simple_roots(self):
        sq = [0, 0, 1]                       # c^2
        self.assertEqual(pg.nonnegative_on(sq, (-1, 1), (1, 1)), (True, True))
        self.assertFalse(pg.nonnegative_on([0, 0, 0, 1], (-1, 1), (1, 1))[0])       # c^3
        tight = pg._mul(pg._mul([-1, 3], [-1, 3]), [1, 0, 1])   # (3c-1)^2 (c^2+1)
        self.assertEqual(pg.nonnegative_on(tight, (0, 1), (1, 1)), (True, True))
        self.assertFalse(pg.nonnegative_on(pg._add(tight, [-1]), (0, 1), (1, 1))[0])

    def test_exact_thirds_and_cos_two_pi_over_nine(self):
        table = pg._CosTable(pg.BITS)
        half = table.one >> 1
        self.assertEqual(table.get(1, 1), (-half, -half))
        self.assertEqual(table.get(2, 1), (-half, -half))
        self.assertEqual(table.get(0, 6), (table.one, table.one))
        self.assertEqual(table.get(729, 6), (table.one, table.one))
        lo, hi = table.get(1, 2)
        minimal = [1, -6, 0, 8]              # 8c^3 - 6c + 1 has root cos(2 pi/9)
        s_lo = pg._sign_at(minimal, (lo, table.one))
        s_hi = pg._sign_at(minimal, (hi, table.one))
        self.assertTrue(s_lo * s_hi <= 0 and hi - lo <= 4)
        self.assertTrue(0 < lo and 4 * lo > 3 * table.one)       # cos(40 deg) in (3/4, 1)

    def test_cells_cover_both_sides(self):
        table = pg._CosTable(pg.BITS)
        lo, hi = table.cell(243, 6)          # theta in [1/3, 1/3 + 1/729]; c decreasing from -1/2
        self.assertEqual(hi, (-(table.one >> 1), table.one))
        lo, hi = table.cell(242, 6)          # theta in [1/3 - 1/729, 1/3]
        self.assertEqual(lo, (-(table.one >> 1), table.one))
        lo, hi = table.cell(364, 6)          # contains theta = 1/2
        self.assertEqual(lo, (-table.one, table.one))


class Audit(unittest.TestCase):
    def test_checker_source_clean(self):
        with open(CHECKER, encoding="utf-8") as fh:
            self.assertEqual(pg.audit_source(fh.read()), [])

    def test_audit_catches(self):
        for snippet in ("x = 1 / 2", "assert x", "y = 0.5", "z = 2j", "w = float(3)", "import math",
                        "from fractions import Fraction", "x /= 2"):
            self.assertTrue(pg.audit_source(snippet), snippet)
        self.assertEqual(pg.audit_source("x = 7 // 2"), [])


class Standalone(unittest.TestCase):
    def run_cli(self, arg, *flags):
        cmd = [sys.executable, "-I", "-B"] + list(flags) + [CHECKER, arg]
        return subprocess.run(cmd, capture_output=True, text=True, timeout=600)

    def test_replay_plain_and_optimized(self):
        arg = json.dumps(SEALED)
        outs = []
        for flags in ((), ("-O",)):
            res = self.run_cli(arg, *flags)
            self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
            outs.append(json.loads(res.stdout))
        self.assertEqual(outs[0], outs[1])
        self.assertEqual(outs[0]["status"], "verified")

    def test_cli_rejects_float(self):
        doc = json.dumps(SEALED).replace('"price_tenths": 70', '"price_tenths": 70.0')
        res = self.run_cli(doc, "-O")
        self.assertEqual(res.returncode, 1)
        self.assertEqual(json.loads(res.stdout)["status"], "rejected")


if __name__ == "__main__":
    unittest.main()
