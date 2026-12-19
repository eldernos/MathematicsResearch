"""Tests for the site acceptance checks (scripts/site_acceptance.py). Each check is shown to fail on a small
site with the defect it guards against; the Pages workflow and test_site run every check on the full site."""

import pathlib
import tempfile
import unittest

import portal
import site_acceptance as sa


def page(body):
    return f"<!doctype html><html><head><title>t</title></head><body><main>{body}</main></body></html>"


class AcceptanceTests(unittest.TestCase):
    def site(self, files):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        out = pathlib.Path(tmp.name)
        for rel, text in files.items():
            (out / rel).parent.mkdir(parents=True, exist_ok=True)
            (out / rel).write_text(text, encoding="utf-8")
        return out, sa.load_pages(out)

    def test_tex_source_is_reported_but_code_and_mathml_are_not(self):
        _, pages = self.site({"a/index.html": page(r"<p>Let $x\ge 1$.</p>"),
                              "b/index.html": page(r"<p><code>\frac{a}{b}</code><math><mi>x</mi></math> \(y\)</p>"),
                              "c/index.html": page("<p>Costs $5 and nothing else.</p>")})
        problems = sa.check_tex(pages)
        self.assertEqual(len(problems), 2, problems)
        self.assertTrue(problems[0].startswith("a/index.html"))
        self.assertTrue(problems[1].startswith("b/index.html"))

    def test_a_page_over_the_weight_limit_is_reported(self):
        out, pages = self.site({"index.html": page("x" * (sa.WEIGHT_LIMIT + 1)), "small/index.html": page("x")})
        self.assertEqual([p.split(" ")[0] for p in sa.check_weight(out, pages)], ["index.html"])

    def test_depth_and_orphans(self):
        out, pages = self.site({
            "index.html": page('<a href="a/index.html">a</a> <a href="constants/bc-01/index.html#x">c</a>'),
            "a/index.html": page('<a href="../b/">b</a>'),
            "b/index.html": page('<a href="../c/index.html">c</a>'),
            "c/index.html": page('<a href="../results/gf-01/index.html">r</a>'),
            "results/gf-01/index.html": page("r"),
            "constants/bc-01/index.html": page("c"),
            "orphan/index.html": page("nobody links here"),
            "404.html": page("not found")})
        depth = sa.depths(out, pages)
        self.assertEqual(depth["results/gf-01/index.html"], 4)
        self.assertEqual(depth["constants/bc-01/index.html"], 1)
        problems = sa.check_reach(depth, pages)
        self.assertEqual(sorted(problems), ["orphan/index.html is not reachable from the home page",
                                            "results/gf-01/index.html is 4 links from home (limit 3)"])

    def test_a_repository_link_to_a_missing_file_is_reported(self):
        repo = "https://github.com/eldernos/MathematicsResearch"
        _, pages = self.site({"index.html": page(f'<a href="{repo}/blob/main/README.md">ok</a> '
                                                 f'<a href="{repo}/tree/main/docs">ok</a> '
                                                 f'<a href="{repo}/blob/main/docs/no-such-file.md#x">bad</a>')})
        problems = sa.check_sources(pages, "HEAD", [])
        self.assertEqual(len(problems), 1, problems)
        self.assertIn("docs/no-such-file.md does not exist", problems[0])

    def test_a_stale_count_on_the_home_page_is_reported(self):
        results, _ = portal.load_registry()
        _, pages = self.site({"index.html": page(f"<p><strong>{len(results) - 1}</strong> registered results</p>")})
        problems = sa.check_counts(pages, results)
        self.assertTrue(any(p.startswith(f"index.html states {len(results) - 1} registered results") for p in problems),
                        problems)
        self.assertTrue(any("latest phase" in p for p in problems), problems)


if __name__ == "__main__":
    unittest.main()
