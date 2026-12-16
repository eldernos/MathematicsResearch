"""Regression and boundary tests for the graph producer, separate from replay."""

import ast
import hashlib
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from arithmetic_engine import proof_graph as graph


# Phase 73 appendix, source SHA-256 bb1aaff8fb6d7c3389cd73618f5c63fbb1be78988fdeec273832be502fb89b7f.
PILOT = {
    (3, 1, 0): 802270,
    (4, 3, 18): 1802270,
    (5, 3, 18): 6958401,
    (6, 1, 0): 6628206,
    (6, 2, 18): None,
    (6, 3, 17): 6991588,
    (6, 3, 18): 7000000,
    (6, 3, 19): 6975228,
    (6, 4, 18): 6900354,
}


class GraphInputTests(unittest.TestCase):
    def test_canonical_domain(self):
        rows = [[6, 3, "auto"], [3, 1, 0], [6, 3, 18], [6, 5, 24]]
        expected = [dict(depth=3, prefix=1, slope=0), dict(depth=6, prefix=3, slope=18),
                    dict(depth=6, prefix=5, slope=24)]
        self.assertEqual(graph.domain({"profiles": rows}), expected)
        self.assertEqual(graph.domain({"profiles": rows[::-1]}), expected)
        self.assertEqual(len(graph.domain({"profiles": rows * 16})), 3)
        with patch.object(graph, "_match", side_effect=AssertionError("enumerated oversized spec")):
            with self.assertRaises(ValueError):
                graph.domain({"profiles": rows * 16 + rows[:1]})

    def test_bad_shapes_and_types(self):
        for spec in (None, {}, [], dict(profiles=[], other=True), dict(profiles=None),
                     dict(profiles=[]), dict(profiles=[(3, 1, 0)]), dict(profiles=[[3, 1]])):
            with self.subTest(spec=spec), self.assertRaises(ValueError):
                graph.domain(spec)
        with patch.object(graph, "_graph", side_effect=AssertionError("enumerated bad task")):
            for d, k, s in ((2, 1, 0), (7, 3, 18), (3, 0, 0), (3, 3, 0), (3, 1, -1),
                            (3, 1, 25), (3, True, 0), (3, 1, False), ("6", 3, 18),
                            (3, 1, None), (3, 1, "18"), (3, 1, [0]), (10**100, 1, 0)):
                with self.subTest(row=(d, k, s)):
                    with self.assertRaises(ValueError):
                        graph.domain({"profiles": [[d, k, s]]})
                    self.assertEqual(graph.evaluate(dict(depth=d, prefix=k, slope=s))["status"],
                                     "rejected")
            for task in ([], {}, dict(depth=6, prefix=3, slope="auto"),
                         dict(depth=6, prefix=3, slope=18, price=70)):
                self.assertEqual(graph.evaluate(task)["status"], "rejected")

    def test_all_automatic_profiles(self):
        rows = [[d, k, "auto"] for d in range(3, 7) for k in range(1, d)]
        tasks = graph.domain({"profiles": rows})
        self.assertEqual(len(tasks), 14)
        for task in tasks:
            self.assertEqual(task["slope"], 18)
            orbit = graph._match(task["depth"], task["prefix"])
            self.assertEqual((orbit["period"], orbit["price_tenths"]), ("02", 70))
            self.assertEqual(orbit["derivative"] + orbit["derivative_per_slope"] * task["slope"], 0)

    def test_exact_source(self):
        tree = ast.parse(Path(graph.__file__).read_bytes())
        for node in ast.walk(tree):
            self.assertNotIsInstance(node, (ast.Assert, ast.Div))
            if isinstance(node, ast.Constant):
                self.assertIn(type(node.value), (int, str, bool, type(None)))
            if isinstance(node, ast.Name):
                self.assertNotIn(node.id, ("float", "complex", "eval", "exec"))


class GraphSearchTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.results = {(d, k, s): graph.evaluate(dict(depth=d, prefix=k, slope=s))
                       for d, k, s in PILOT}

    def test_nine_original_frontiers(self):
        for key, expected in PILOT.items():
            with self.subTest(profile=key):
                result = self.results[key]
                self.assertEqual(result, json.loads(json.dumps(result, allow_nan=False)))
                self.assertEqual(set(result), {"status", "reason", "witness", "metrics", "missing"})
                self.assertTrue(result["missing"])
                self.assertEqual(result["metrics"]["certified_millionths"], expected)
                if expected != 7000000:
                    self.assertIsNone(result["witness"])
                    ambiguous = key[2] == 18 and key[1] >= 3
                    self.assertEqual(result["status"], "inconclusive" if ambiguous else "rejected")

    def test_zero_orbit_feedback(self):
        for k, shift, derivative in ((1, [-18, 72], [18, -108]), (2, [-18, 36], [0, -108]),
                                     (3, [0, 0], [0, 0])):
            orbit = graph._zero_orbit(6, k, 18)
            self.assertEqual(orbit["twice_value"], shift)
            self.assertEqual(orbit["derivative"], derivative)
            self.assertEqual(orbit["first_inactive_prefix"], 3)
        self.assertIn("irrational", self.results[6, 2, 18]["reason"])

    def test_portable_witness(self):
        result = self.results[6, 3, 18]
        self.assertEqual(result["status"], "certified")
        witness = result["witness"]
        self.assertEqual(set(witness), {"price_tenths", "potential_tenths", "edges", "range_tenths"})
        h = witness["potential_tenths"]
        self.assertTrue(all(type(x) is int for x in h))
        self.assertEqual((len(h), min(h), max(h)), (243, -182, 0))
        self.assertEqual((witness["price_tenths"], witness["edges"], witness["range_tenths"]),
                         (70, 729, 182))
        digest = hashlib.sha256(",".join(map(str, h)).encode("ascii")).hexdigest()
        self.assertEqual(digest, "d169759dc864741001fccf5e3d65a015d359be8f9c8b94ba622d3a86f96e184c")
        self.assertNotIn("refinement", result["metrics"])
        self.assertEqual(result["metrics"]["extremizer"]["edges"], [182, 546])

    def test_actual_negative_cycles(self):
        for key, result in self.results.items():
            if result["witness"] is not None:
                continue
            metrics = result["metrics"]
            refinement = metrics["refinement"]
            split = [v for group in refinement["splits"] for v in group]
            self.assertTrue(0 < len(split) <= 24)
            self.assertEqual(len(split), len(set(split)))
            for details, vertices in ((metrics, []), (refinement, split)):
                if "negative_cycle" not in details:
                    continue
                n, edges = graph._graph(*key, split=vertices)
                self.assertEqual((n, len(edges)), (details["vertices"], details["edges"]))
                cycle = details["negative_cycle"]
                walk = [edges[i] for i in cycle["edges"]]
                self.assertTrue(0 < len(walk) <= n)
                self.assertEqual([e[1] for e in walk], [e[0] for e in walk[1:] + walk[:1]])
                weight = sum(cost // 100000 - 70 * bad for _, _, cost, bad in walk)
                self.assertLess(weight, 0)
                self.assertEqual(weight, cycle["weight_tenths"])
        self.assertEqual(self.results[6, 2, 18]["metrics"]["negative_cycle"]["bad"], 0)

    def test_lazy_refinement_cannot_leak_into_export(self):
        result = self.results[5, 3, 18]
        self.assertEqual(result["metrics"]["refinement"],
                         dict(splits=[[6, 18, 20, 24, 56, 60, 62, 74]], vertices=97,
                              edges=291, outcome="feasible", range_tenths=190))
        self.assertIsNone(result["witness"])
        self.assertEqual(result["status"], "inconclusive")
        self.assertEqual(result, graph.evaluate(dict(depth=5, prefix=3, slope=18)))

    def test_rounding_and_range(self):
        # A single negative millionth must round down to a negative tenth.
        self.assertEqual(graph._tenths(1, [(0, 0, -1, 0)])[1]["weight_tenths"], -1)
        h, cycle = graph._solve(3, [(1, 2, -4, 0), (0, 1, -3, 0)], 0)
        self.assertIsNone(cycle)
        self.assertEqual(h, [0, -3, -7])
        with patch.object(graph, "_tenths", return_value=([0] * 8 + [-191], None)):
            result = graph.evaluate(dict(depth=3, prefix=1, slope=18))
            self.assertEqual(result["status"], "rejected")
            self.assertIsNone(result["witness"])

    def test_closed_thirds_and_zeroes(self):
        den = 10**10
        for size in (27, 81, 243, 729, 2187):
            for boundary in (size // 3, 2 * size // 3):
                for j in (boundary - 1, boundary):
                    self.assertIn(-(den // 2), graph._cell(j, size))
            self.assertEqual(graph._cell(size // 2, size)[0], -den)
        _, edges = graph._graph(6, 3, 18)
        for word in ("002200", "022002", "220022", "200220", "111111"):
            self.assertEqual(edges[int(word, 3)][2:], (0, 0))
        for word in ("020202", "202020"):
            self.assertEqual(edges[int(word, 3)][2:], (7000000, 1))


if __name__ == "__main__":
    unittest.main()
