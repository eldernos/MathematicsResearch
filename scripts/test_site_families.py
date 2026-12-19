"""Tests for the generated page families of the research site (scripts/site_families.py)."""

import re
import unittest
from unittest import mock

import portal
import site_families
import site_frame
import site_glossary

BASE = "https://example.org/Repo/"


class FamilyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.results, _ = portal.load_registry()
        cls.pages = site_families.all_pages(cls.results, BASE)

    def test_every_benchmark_constant_has_a_page(self):
        c_data, _ = portal.load_benchmarks()
        for c in c_data["constant"]:
            text = self.pages[f"constants/{c['id'].lower()}/index.html"]
            self.assertIn(f"<h1>{c['id']} · ", text)
            for rid in c.get("registry_ids", []):
                self.assertIn(f'href="../../results/{rid.lower()}/index.html"', text)
        self.assertEqual(sum(1 for p in self.pages if re.fullmatch(r"constants/bc-\d\d/index\.html", p)), 50)

    def test_origin_marks_only_on_the_counted_status_rows(self):
        text = self.pages["constants/bc-08/index.html"]
        for row in re.findall(r'<tr><th scope="row">([^<]+)</th>(<td.*?</td>)</tr>', text):
            label, cell = row
            if label in ("Digit frequencies", "Barriers", "Evidence label"):
                self.assertNotIn("orig-", cell, label)

    def test_constants_index_links_every_constant_page(self):
        text = site_frame.constants_page(self.results, BASE)
        for i in range(1, 51):
            self.assertIn(f'href="bc-{i:02d}/index.html"', text)

    def test_every_subject_has_a_page_with_all_its_results(self):
        groups = portal.load_groups()
        index = self.pages["groups/index.html"]
        for g in groups:
            self.assertIn(f'href="{g["key"]}/index.html"', index)
            text = self.pages[f"groups/{g['key']}/index.html"]
            for r in (r for r in self.results if r.get("group") == g["key"]):
                self.assertIn(f'href="../../results/{r["id"].lower()}/index.html"', text)

    def test_every_barrier_has_an_anchor_on_the_index_and_an_entry_on_its_category_page(self):
        text = self.pages["barriers/index.html"]
        _, barriers = site_families.load_barriers()
        for b in barriers:
            self.assertIn(f'id="{b["id"].lower()}"', text)  # links made before the split still land
            page, _, frag = site_families.barrier_path(b["id"]).partition("#")
            self.assertEqual(page, f'barriers/{b["category"].replace("_", "-")}/index.html')
            self.assertIn(f'<section class="barrier" id="{frag}">', self.pages[page])
            self.assertIn(f'href="{page.removeprefix("barriers/")}#{frag}"', text)
        self.assertEqual(sum(self.pages[p].count('<section class="barrier"') for p in self.pages
                             if p.startswith("barriers/") and p != "barriers/index.html"), len(barriers))

    def test_constant_pages_link_the_proof_and_lean_behind_each_radix_record(self):
        text = self.pages["constants/bc-37/index.html"]
        self.assertIn('href="../../proofs/notes/phase33/mira-audit/index.html"', text)  # GF-127
        self.assertRegex(text, r'href="\.\./\.\./declarations/lambertdisjunctivity/index\.html#decl-NormalityChecker\.'
                               r'LambertDisjunctivity\.[A-Za-z0-9_.]+"')  # GF-57

    def test_history_lists_every_phase_without_private_names(self):
        text = self.pages["history/index.html"]
        for p in portal.load_phases():
            self.assertIn(f'id="{p["key"]}"', text)
        self.assertEqual(site_glossary.public_leaks(text), [])

    def test_every_family_has_a_page_without_origin_marks(self):
        _, f_data = portal.load_benchmarks()
        index = self.pages["families/index.html"]
        for f in f_data["family"]:
            self.assertIn(f'href="{f["id"].lower()}/index.html"', index)
            text = self.pages[f"families/{f['id'].lower()}/index.html"]
            self.assertNotIn("orig-project", text)
            for rid in f.get("registry_ids", []):
                self.assertIn(f'href="../../results/{rid.lower()}/index.html"', text)

    def test_a_reconstruction_of_outside_work_is_marked_as_outside_work(self):
        c_data, _ = portal.load_benchmarks()
        bc37 = next(c for c in c_data["constant"] if c["id"] == "BC-37")
        by_id = {r["id"]: r for r in self.results}
        self.assertEqual(portal.status_origin(bc37, "discrepancy_status", by_id, portal.load_sources()),
                         ("external", True))
        self.assertEqual(portal.status_origin(bc37, "disjunctivity", by_id, portal.load_sources())[0], "project")

    def test_reconstructs_must_name_an_input_source(self):
        results, papers = portal.load_registry()
        bad = [dict(r, reconstructs=["not-an-input"]) if r["id"] == "GF-127" else r for r in results]
        errors, warnings = [], []
        with mock.patch.object(portal, "load_registry", return_value=(bad, papers)):
            portal.check_registry(errors, warnings)
        self.assertTrue(any("GF-127: reconstructs" in e for e in errors), errors[:5])


if __name__ == "__main__":
    unittest.main()
