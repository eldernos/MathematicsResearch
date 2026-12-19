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


class GeneratedFileTests(unittest.TestCase):
    def test_entry_module_imports_exactly_its_unit(self):
        text = lu.entry_text({"name": "NormalityCore", "title": "T", "description": "D", "imports": [],
                              "modules": ["Weyl", "Basic"]})
        self.assertEqual([l for l in text.splitlines() if l.startswith("import")],
                         ["import NormalityChecker.Basic", "import NormalityChecker.Weyl"])

    def test_names_are_placed_by_their_declaring_module(self):
        manifest = {"NormalityChecker.Basic.foo": "NormalityChecker.Basic"}
        modules = {"Basic", "Phase59AbcRadicals", "Analysis.Weyl"}
        namespaces = {"Phase59C1": {"Phase59AbcRadicals"}, "Shared": {"Basic", "Analysis.Weyl"}}
        place = lambda n: lu.declaring_module(n, manifest, modules, namespaces)
        self.assertEqual(place("NormalityChecker.Basic.foo"), "Basic")
        self.assertEqual(place("NormalityChecker.Basic.foo.eq_1"), "Basic")  # generated equation
        self.assertEqual(place("NormalityChecker.Analysis.Weyl.bar"), "Analysis.Weyl")  # by module prefix
        self.assertEqual(place("Phase59C1.rad"), "Phase59AbcRadicals")  # namespace opened by one module only
        self.assertIsNone(place("Shared.baz"))  # ambiguous namespace: never guessed

    def test_audit_lines_are_read_in_file_order(self):
        text = ("import NormalityChecker\n#print axioms A.x\n-- #print axioms skipped\n#print axioms B.y\n"
                "run_cmd do\n  let results := [\n    ``A.z,\n    ``B.w]\n")
        self.assertEqual(lu.audit_names(text), (["A.x", "B.y"], ["A.z", "B.w"]))


class RepositoryTests(unittest.TestCase):
    def test_repository_units(self):
        self.assertEqual(lu.check(), [])

    def test_entry_modules_and_unit_audits_are_current_and_divide_audit_lean(self):
        self.assertEqual(lu.check_generated(), [])

    def test_module_system_imports_are_parsed(self):
        graph = lu.module_imports()
        self.assertIn("Basic", graph)
        self.assertTrue(any(graph.values()), "no local imports parsed")


if __name__ == "__main__":
    unittest.main()
