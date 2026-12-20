"""Tests for scripts/drift_checks.py: each check fails on the drift it guards against and passes on the repository."""

import pathlib
import tempfile
import unittest

import drift_checks as dc
import portal

FACTS = {"registered results": 797, "Lean declarations": 5336, "library modules": 379, "barriers": 309,
         "posted preprints": 9, "benchmark constants": 50, "arithmetic families": 27}


class StaleCountTests(unittest.TestCase):
    def stale(self, text):
        with tempfile.TemporaryDirectory() as tmp:
            page = pathlib.Path(tmp) / "page.md"
            page.write_text(text, encoding="utf-8")
            return dc.stale_counts(pathlib.Path(tmp), FACTS, pages=[page])

    def test_an_unlabelled_stale_total_fails(self):
        errors = self.stale("# Overview\n\nThe registry holds 761 registered results and 5,336 Lean theorems and lemmas.\n")
        self.assertEqual(len(errors), 1, errors)
        self.assertIn("states 761 registered results; the data has 797", errors[0])

    def test_current_totals_pass(self):
        self.assertEqual(self.stale("There are 797 registered results, 309 barriers in the atlas, 9 public preprints, "
                                    "50 benchmark constants and 27 arithmetic families.\n"), [])

    def test_a_label_in_the_sentence_heading_or_banner_passes(self):
        self.assertEqual(self.stale("At Phase 72 the survey covered 461 registered results.\n"), [])
        self.assertEqual(self.stale("As of 17 December 2026 there were 761 registered results.\n"), [])
        self.assertEqual(self.stale("# Notes\n\n## Phase 43 Wave I\n\nThe check passed with 461 registered results.\n"), [])
        self.assertEqual(self.stale("# Survey\n\n> **Snapshot at Phase 46.** Not updated since.\n\n461 registered results.\n"), [])

    def test_generated_blocks_code_and_partial_counts_are_ignored(self):
        self.assertEqual(self.stale("<!-- BEGIN STATUS -->\n12 registered results\n<!-- END STATUS -->\n"), [])
        self.assertEqual(self.stale("```\n12 registered results\n```\n"), [])
        self.assertEqual(self.stale("Four new Lean 4 modules and 67 public Lean theorems in the module.\n"), [])

    def test_every_total_is_checked(self):
        text = ("10 library modules. 3 barriers in the atlas. 2 posted preprints. 49 benchmark constants. "
                "26 arithmetic families. 100 Lean declarations.\n")
        self.assertEqual(len(self.stale(text)), 6)


class BenchmarkMentionTests(unittest.TestCase):
    BENCH = {"constant": [{"id": "BC-24", "registry_ids": ["GF-1"]}]}

    def test_a_result_naming_a_benchmark_must_be_listed(self):
        results = [{"id": "GF-1", "title": "On BC-24", "statement": "", "status": "paper"},
                   {"id": "GF-2", "title": "", "statement": "A bound for BC-24.", "status": "lean"},
                   {"id": "GF-3", "title": "", "statement": "Across BC-01–BC-24 nothing changes.", "status": "paper"},
                   {"id": "GF-4", "title": "", "statement": "Certifies words of BC-24.", "status": "computation"}]
        errors = dc.benchmark_mentions(results, self.BENCH, {})
        self.assertEqual(errors, ["GF-2 names BC-24 in its title or statement but is not in BC-24's registry_ids"])


class PostedPreprintTests(unittest.TestCase):
    def check(self, manifest, records, dirs=("a-v1", "public/a")):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            for d in dirs:
                (root / "papers" / d).mkdir(parents=True)
            (root / "papers/manifest.toml").write_text(manifest, encoding="utf-8")
            (root / "papers/alphaxiv-records.toml").write_text(records, encoding="utf-8")
            return dc.posted_preprints(root)

    def test_a_posted_version_needs_its_manifest_entry_and_directory(self):
        manifest = '[[paper]]\nid = "A"\ndir = "a-v1"\nversion = "1.0"\n'
        self.assertEqual(self.check(manifest, '[[record]]\nid = "A"\nversions = [{ version = "1.0", dir = "a-v1" }]\n'), [])
        errors = self.check(manifest, '[[record]]\nid = "A"\nversions = [{ version = "2.0", dir = "a-v2" }]\n')
        self.assertEqual(len(errors), 2, errors)
        errors = self.check(manifest, '[[record]]\nid = "B"\nversions = [{ version = "1.0", dir = "a-v1" }]\n')
        self.assertIn("posted manuscript B is not in papers/manifest.toml", errors[0])

    def test_a_posted_copy_pairs_with_its_draft(self):
        manifest = '[[paper]]\nid = "S"\ndir = "public/a"\nsource = "a-v1"\nversion = "1.0"\n'
        records = '[[record]]\nid = "S"\nversions = [{ version = "1.0", dir = "a-v1", posted_copy = "public/a" }]\n'
        self.assertEqual(self.check(manifest, records), [])


class RepositoryTests(unittest.TestCase):
    def test_the_repository_has_no_drift(self):
        errors = []
        portal.check_drift(portal.load_registry()[0], errors)
        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
