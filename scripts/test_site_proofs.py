"""Tests for the proof cards of the research site (scripts/site_proofs.py)."""

import unittest

import portal
import site_catalogue as cat
import site_glossary
import site_proofs
from catalogue_math import tex_source

BASE = "https://example.org/Repo/"


class ProofCardTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.results, _ = portal.load_registry()
        cls.pages = site_proofs.proof_pages(cls.results, BASE)

    def test_every_cited_note_has_a_card_listing_its_results(self):
        cites = site_proofs.cited_notes(self.results)
        self.assertGreater(len(cites), 900)
        index = self.pages["proofs/index.html"]
        for local, refs in cites.items():
            path = cat.proof_card_path(local)
            text = self.pages[path]
            self.assertIn(f"/{local}\"", text)  # the note on GitHub
            self.assertIn(path.removeprefix("proofs/"), index)
            for r, _ in refs:
                self.assertIn(f'results/{r["id"].lower()}/index.html', text)

    def test_cards_are_public(self):
        for path, text in self.pages.items():
            self.assertEqual(site_glossary.public_leaks(text), [], path)

    def test_github_anchors(self):
        seen = {}
        self.assertEqual(site_proofs.github_slug("Affine prime incidences in the physical window", seen),
                         "affine-prime-incidences-in-the-physical-window")
        self.assertEqual(site_proofs.github_slug("Step 2: the `bound` (sharp)", seen), "step-2-the-bound-sharp")
        self.assertEqual(site_proofs.github_slug("Step 2: the bound, sharp", seen), "step-2-the-bound-sharp-1")

    def test_outline_skips_code_fences(self):
        text = "# Title\n\n## One\n\n```\n## not a heading\n```\n\n### Two\n"
        self.assertEqual([h[1] for h in site_proofs.outline(text)], ["Title", "One", "Two"])

    def test_cards_show_no_tex_source(self):
        for path, text in self.pages.items():
            self.assertEqual(tex_source(text), [], path)

    def test_an_opening_stops_before_displayed_mathematics(self):
        text = ("# T\n\nLet $M$ be a finite set of positive integers, and write\n$$\nT=\\sum_m a_m\n$$\n"
                "Choose any positive integer $S$.\n")
        self.assertEqual(site_proofs.opening(text), "Let $M$ be a finite set of positive integers, and write …")
        self.assertEqual(site_proofs.opening("# T\n\nFor \\(z=2-\\sqrt2\\), the zero lies in the unit interval.\n"),
                         "For $z=2-\\sqrt2$, the zero lies in the unit interval.")

    def test_result_pages_link_their_cards(self):
        r = next(r for r in self.results if r["id"] == "GF-127")
        items = cat.source_items(r["proof"])
        self.assertIn("../../proofs/notes/phase33/mira-audit/index.html", items[0])
        self.assertIn("on GitHub", items[0])


if __name__ == "__main__":
    unittest.main()
