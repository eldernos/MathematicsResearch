"""Tests for the frame of the research site (scripts/site_frame.py and the page shell in site_theme.py)."""

import re
import unittest

import portal
import site_frame
import site_theme

BASE = "https://example.org/Repo/"


class FrameTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.results, _ = portal.load_registry()

    def test_status_strip_counts_come_from_the_data(self):
        strip = site_frame.status_strip(self.results)
        facts = portal.status_facts(self.results, portal.load_manifest()[1], portal.load_phases())
        self.assertIn(f"<strong>{facts['results']:,}</strong> registered results", strip)
        self.assertIn(f"<strong>{facts['declarations']:,}</strong> Lean theorems", strip)
        self.assertIn(f"<strong>{facts['latest']['title']}</strong>", strip)

    def test_constants_page_lists_the_fixed_roster(self):
        text = site_frame.constants_page(self.results, BASE)
        rows = re.findall(r'<tr><th scope="row">(BC-[0-9]{2})</th>', text)
        self.assertEqual(rows, [f"BC-{i:02d}" for i in range(1, 51)])
        for bid, slug in site_frame.FEATURED_CONSTANTS.items():
            self.assertIn(f'href="{slug}/index.html">reading page</a>', text)
        self.assertNotIn("maximal K b", text)

    def test_status_origins(self):
        c_data, _ = portal.load_benchmarks()
        by_c = {c["id"]: c for c in c_data["constant"]}
        by_id = {r["id"]: r for r in self.results}
        sources = portal.load_sources()

        def origin(cid, field):
            return portal.status_origin(by_c[cid], field, by_id, sources)
        # Known before the program: a control classification and what it implies.
        self.assertEqual(origin("BC-49", "simple_normality"), ("known", False))
        self.assertEqual(origin("BC-33", "full_normality"), ("known", False))
        # Established in the project, where the classification said nothing.
        self.assertEqual(origin("BC-33", "discrepancy_status")[0], "project")
        self.assertEqual(origin("BC-27", "simple_normality")[0], "project")
        # Outside work, resting on an unrefereed preprint.
        self.assertEqual(origin("BC-37", "full_normality"), ("external", True))
        self.assertEqual(origin("BC-31", "full_normality"), (None, False))
        text = site_frame.constants_page(self.results, BASE)
        self.assertIn('<td data-label="Normality" class="orig-external">', text)
        self.assertIn("not priority", text)

    def test_recent_results_link_registered_results(self):
        text = site_frame.recent_results(self.results)
        ids = {r["id"] for r in self.results}
        linked = re.findall(r'results/([a-z]{2}-[0-9]+)/index.html', text)
        self.assertTrue(linked)
        self.assertTrue(all(x.upper() in ids for x in linked))
        self.assertNotRegex(text, r"_\{|\\\\[a-z]")

    def test_breadcrumbs(self):
        self.assertEqual(site_theme.breadcrumbs("Home", 0, "home"), "")
        landing = site_theme.breadcrumbs("Constants", 1, "constants", canonical=BASE + "constants/")
        self.assertIn("<li><span>Constants</span></li>", landing)
        deep = site_theme.breadcrumbs("OP-01 · Addition · " + site_theme.SITE_TITLE, 2, "results")
        self.assertIn('<a href="../../results/index.html">Results</a>', deep)
        self.assertIn("<li><span>OP-01</span></li>", deep)
        under = site_theme.breadcrumbs("Lean declaration directory", 1, "declarations",
                                       canonical=BASE + "declarations/")
        self.assertIn('<a href="../verification/index.html">Verify</a>', under)

    def test_every_page_key_has_a_section(self):
        keys = {key for _, _, key in site_theme.NAV}
        self.assertEqual(set(site_theme.SECTION.values()) - keys, set())
        self.assertEqual(set(site_theme.LANDING) , keys)


if __name__ == "__main__":
    unittest.main()
