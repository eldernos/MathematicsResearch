"""Tests for the generated page families of the research site (scripts/site_families.py)."""

import re
import unittest

import portal
import site_families
import site_frame
import site_glossary

BASE = "https://example.org/Repo/"


class FamilyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.results, _ = portal.load_registry()
        cls.pages = site_families.family_pages(cls.results, BASE)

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

    def test_every_barrier_has_an_anchor(self):
        text = self.pages["barriers/index.html"]
        _, barriers = site_families.load_barriers()
        for b in barriers:
            self.assertIn(f'id="{b["id"].lower()}"', text)

    def test_history_lists_every_phase_without_private_names(self):
        text = self.pages["history/index.html"]
        for p in portal.load_phases():
            self.assertIn(f'id="{p["key"]}"', text)
        self.assertEqual(site_glossary.public_leaks(text), [])


if __name__ == "__main__":
    unittest.main()
