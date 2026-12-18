"""Release boundaries, exact arithmetic and the two front pages."""
from fractions import Fraction
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest

import portal
import site_home
import site_postings


class ReferenceTests(unittest.TestCase):
    def test_readme_contract(self):
        text = (portal.ROOT / "README.md").read_text(encoding="utf-8")
        for name in ("FAMILIES", "PAPERS", "STATUS"):
            for end in ("BEGIN", "END"):
                self.assertEqual(text.count(f"<!-- {end} {name} -->"), 1)
        self.assertNotIn("LEAN THEOREM INDEX", text)
        lead = text.split("<!-- BEGIN FAMILIES -->")[0]
        self.assertIn("AdditionSpectrum.lean#L", lead)
        self.assertNotRegex(lead, r"(?mi)^#+ .*phase [0-9]+")
        for title in ("Research papers", "Reproduce and review", "Theorems"):
            self.assertIn("## " + title, text)
        # The front page stays readable: the declaration list lives in docs/theorems*.md, and the old anchor resolves.
        self.assertLess(len(text.encode("utf-8")), 64_000)
        self.assertIn('<a id="complete-declaration-directory"></a>', text)
        for target in ("docs/theorems.md", "docs/theorems-by-module.md", "docs/groups.md"):
            self.assertIn(f"]({target})", text)

    def test_postings(self):
        s, ledger, platform = site_postings.records()
        self.assertEqual({r["id"] for r in ledger}, set(platform))
        self.assertEqual(set(platform), {"I", "VI", "VII", "X",
                                         "candidate-s-radix-discrepancy-gap",
                                         "candidate-p-quadratic-binary-ones-short",
                                         "public-normal-subsums", "public-normal-partitions",
                                         "public-prime-decimal"})
        self.assertTrue(s.get("incorporated"))
        self.assertNotIn("release", s)
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            for rel in ["docs/data/postings.toml", "papers/alphaxiv-records.toml", s["draft"] + "/metadata.toml"]:
                (root / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(portal.ROOT / rel, root / rel)
            path = root / "papers/alphaxiv-records.toml"
            original = path.read_text(encoding="utf-8")
            path.write_text(original + original, encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Duplicate"):
                site_postings.records(root)
            without_s = re.sub(r'\[\[record\]\]\s*\nid = "candidate-s-radix-discrepancy-gap"[\s\S]*?(?=\[\[record\]\]|\Z)', "", original)
            path.write_text(without_s, encoding="utf-8")
            self.assertFalse(site_postings.records(root)[0].get("incorporated"))
            path.write_text(without_s + f'\n[[record]]\nid = "{s["id"]}"\nalphaxiv = "{s["alphaxiv"]}"\n'
                            'versions = [{version = "2.0"}]\n', encoding="utf-8")
            self.assertTrue(site_postings.records(root)[0]["incorporated"])

    def test_illustration_and_rounding(self):
        results, papers = portal.load_registry()
        home = site_home.index_page(papers, "https://example.org/", results, None, "revision")
        for token in ('content="revision"', 'id="adjust" hidden', 'id="region"', 'id="limits"',
                      'a = 1/3, b = 1/2 → c ∈ [0, 5/6]', 'id="headline-results"', 'Kernel-verified'):
            self.assertIn(token, home)
        self.assertNotIn("Phase 35", home)
        self.assertNotIn("0.94785", home)
        exact = next(r["statement"] for r in results if r["id"] == "GF-376")
        ratio = Fraction(re.search(r"\d{15,}/\d{15,}", exact)[0])
        upper = Fraction("0.873994035096")
        self.assertTrue(upper - Fraction(1, 10**12) < ratio <= upper)
        self.assertIn(str(float(upper)), home)

    @unittest.skipUnless(shutil.which("node"), "Node is required to exercise the figure")
    def test_all_slider_pairs(self):
        js = Path(__file__).with_name("spectrum.js").read_text(encoding="utf-8")
        js += """
const rows=[];
for (let a=0;a<=60;a++) for (let b=0;b<=60;b++) {
  const {lo,hi,vertices}=section(a,b);
  rows.push([a,b,fraction(lo),fraction(hi),vertices]);
}
console.log(JSON.stringify(rows));
"""
        rows = json.loads(subprocess.check_output(["node", "-e", js]))
        self.assertEqual(len(rows), 61**2)
        for x, y, lo, hi, polygon in rows:
            a, b = Fraction(x, 60), Fraction(y, 60)
            self.assertEqual(Fraction(lo), max(0, a+b-1))
            self.assertEqual(Fraction(hi), 1-abs(a-b))
            self.assertEqual(len(polygon), len(set(polygon)))
            self.assertEqual(len(polygon), 3 if x == 0 else 2 if x == 60 else 5)


if __name__ == "__main__":
    unittest.main()
