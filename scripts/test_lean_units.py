#!/usr/bin/env python3
"""Tests for scripts/lean_units.py on small synthetic graphs and on the repository itself."""
import unittest

import lean_units as lu


def units(*specs):
    return [{"name": n, "title": n, "description": n, "imports": list(i), "modules": list(m)} for n, i, m in specs]


class UnitCheckTests(unittest.TestCase):
    GRAPH = {"Basic": [], "Weyl": ["Basic"], "Stone": ["Weyl"], "Extra": ["Stone", "Basic"]}

    def run_check(self, us, graph=None):
        graph = self.GRAPH if graph is None else graph
        return lu.check(us, graph, lu.replace_block("", lu.lakefile_block(us)))

    def test_valid_layering(self):
        us = units(("Core", (), ("Basic", "Weyl")), ("Stoneham", ("Core",), ("Stone",)),
                   ("Supplement", ("Stoneham",), ("Extra",)))
        self.assertEqual(self.run_check(us), [])  # Supplement reaches Core transitively

    def test_crossing_import_is_reported(self):
        us = units(("Core", (), ("Basic", "Weyl")), ("Stoneham", (), ("Stone",)), ("Supplement", ("Stoneham",), ("Extra",)))
        errors = self.run_check(us)
        self.assertTrue(any("Stone.lean (Stoneham) imports Weyl (Core)" in e for e in errors), errors)

    def test_cycle_missing_and_duplicate_modules(self):
        us = units(("A", ("B",), ("Basic", "Weyl")), ("B", ("A",), ("Stone", "Weyl")))
        errors = self.run_check(us)
        self.assertTrue(any("cycle" in e for e in errors))
        self.assertTrue(any("Weyl is in both A and B" in e for e in errors))
        self.assertTrue(any("module Extra belongs to no unit" in e for e in errors))

    def test_stale_lakefile(self):
        us = units(("Core", (), ("Basic", "Weyl", "Stone", "Extra")))
        errors = lu.check(us, self.GRAPH, "[[lean_lib]]\nname = \"NormalityChecker\"\n")
        self.assertTrue(any("stale" in e for e in errors))

    def test_block_replacement_is_idempotent(self):
        block = lu.lakefile_block(units(("Core", (), ("Basic",))))
        once = lu.replace_block("name = \"x\"\n", block)
        self.assertEqual(lu.replace_block(once, block), once)
        self.assertIn('"NormalityChecker.Basic",', once)


class RepositoryTests(unittest.TestCase):
    def test_repository_units(self):
        self.assertEqual(lu.check(), [])

    def test_module_system_imports_are_parsed(self):
        graph = lu.module_imports()
        self.assertIn("Basic", graph)
        self.assertTrue(any(graph.values()), "no local imports parsed")


if __name__ == "__main__":
    unittest.main()
