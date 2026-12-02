"""Unit tests for the research landing site generator (scripts/site.py)."""

import hashlib
import importlib.util
import json
import pathlib
import re
import sys
import tempfile
import unittest
import xml.dom.minidom
from html.parser import HTMLParser

import portal

# scripts/site.py shares its name with the standard-library module `site`, so load it by path.
_spec = importlib.util.spec_from_file_location("research_site", pathlib.Path(__file__).with_name("site.py"))
research_site = importlib.util.module_from_spec(_spec)
sys.modules["research_site"] = research_site
_spec.loader.exec_module(research_site)

BASE = "https://example.org/Repo/"
NOWHERE = pathlib.Path(tempfile.gettempdir()) / "no-such-manuscript-root"


class Collector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack, self.tags, self.links, self.scripts, self.errors = [], [], [], [], []
        self.void = {"meta", "link", "br", "img", "hr", "input", "source"}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.tags.append((tag, a))
        if tag not in self.void:
            self.stack.append(tag)
        for key in ("href", "src"):
            if key in a:
                self.links.append(a[key])
        if tag == "script":
            self.scripts.append(a)

    def handle_endtag(self, tag):
        if tag in self.void:
            return
        if not self.stack or self.stack[-1] != tag:
            self.errors.append(f"unbalanced </{tag}> with stack {self.stack[-3:]}")
            if tag in self.stack:
                while self.stack and self.stack.pop() != tag:
                    pass
        else:
            self.stack.pop()


def parse(text):
    c = Collector()
    c.feed(text)
    c.close()
    return c


def wave2(**kw):
    p = {"number": "VI", "dir": "papers/06-x", "title": "A <Title> & More", "families": [], "principal": ["CC-48"],
         "status": "draft", "version": "1.0", "release": portal.CANDIDATE_TAG, "tags": [portal.CANDIDATE_TAG],
         "supersedes": "", "summary": "Summary with *emphasis* and $x^2$."}
    p.update(kw)
    return p


def released(**kw):
    p = wave2(dir="papers/01-x", number="I", version="1.1", release=portal.RELEASED_TAG, abstract="Old.",
              tags=["manuscripts-v1.0.0", portal.RELEASED_TAG])
    p.update(kw)
    return p


class HelperTests(unittest.TestCase):
    def test_inline(self):
        self.assertEqual(research_site.inline("a < b *c* $x$"), 'a &lt; b <em>c</em> <span class="math">x</span>')
        self.assertEqual(research_site.inline("2*3*4"), "2*3*4")

    def test_paragraphs(self):
        self.assertEqual(research_site.paragraphs("a\nb\n\n\nc"), ["a b", "c"])

    def test_bibtex_uses_named_author_only(self):
        (p,) = portal.enrich_papers([wave2(dir="papers/06-lambert")], root=NOWHERE)
        bib = research_site.bibtex(p, year="2026", url="https://x")
        self.assertTrue(bib.startswith("@unpublished{anderson-lambert,"))
        self.assertIn("author = {Anderson, Christopher}", bib)
        self.assertNotRegex(bib.lower(), r"orcid|e-?mail|@[a-z0-9-]+\.")

    def test_version_history(self):
        new = wave2(dir="papers/01-x-v2", number="I", version="2.0", supersedes="papers/01-x")
        papers = portal.enrich_papers([released(), new], root=NOWHERE)
        by_dir = {p["dir"]: p for p in papers}
        rows = research_site.history(papers[1], by_dir)
        self.assertEqual([(v, t) for v, t, _ in rows],
                         [("2.0", portal.CANDIDATE_TAG), ("1.1", portal.RELEASED_TAG), ("1.0", "manuscripts-v1.0.0")])
        self.assertEqual(rows[-1][2], "papers/01-x")

    def test_retained_paper_history(self):
        old = released(dir="papers/03-x", number="III",
                       tags=["manuscripts-v1.0.0", portal.RELEASED_TAG, portal.CANDIDATE_TAG])
        (p,) = portal.enrich_papers([old], root=NOWHERE)
        rows = research_site.history(p, {p["dir"]: p})
        self.assertEqual(rows[0][0], "1.1 (retained)")
        self.assertFalse(research_site.named_author(p))
        self.assertIn(portal.RELEASED_TAG, research_site.pdf_urls(p)[0])


class PageTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self.tmp.name)
        d = self.root / "papers/06-x"
        d.mkdir(parents=True)
        (d / "metadata.toml").write_text(
            'id = "06-x"\ntitle = "Disjunctive but Nonnormal"\nauthors = ["Christopher Anderson"]\n'
            'affiliation = "Independent Researcher"\nshort_title = "Lambert"\nversion = "1.0"\n'
            'status = "preprint draft"\n'
            "abstract = '''We show $D_N \\to 1$ for *every* series.\n\nSecond paragraph.'''\n"
            'keywords = ["normal numbers", "Lambert series"]\nmsc_primary = "11K16"\nmsc_secondary = ["11A63"]\n'
            f'supersedes = ""\nlean_commit = "{portal.WAVE2_LEAN_COMMIT}"\nregistry_ids = ["CC-48"]\n',
            encoding="utf-8")
        self.papers = portal.enrich_papers([released(), wave2()], root=self.root)
        self.by_dir = {p["dir"]: p for p in self.papers}

    def tearDown(self):
        self.tmp.cleanup()

    def html(self):
        return research_site.manuscript_page(self.papers[1], self.by_dir, BASE, strict=False)

    def test_wellformed_and_accessible(self):
        text = self.html()
        c = parse(text)
        self.assertEqual(c.errors, [])
        self.assertEqual(c.stack, [])
        self.assertIn('<html lang="en">', text)
        self.assertIn('name="viewport"', text)
        self.assertEqual(len(re.findall(r"<h1>", text)), 1)
        self.assertIn('class="skip"', text)
        self.assertEqual(len([t for t, _ in c.tags if t == "main"]), 1)

    def test_no_scripts_fonts_or_trackers(self):
        for text in (self.html(), research_site.index_page(self.papers, BASE)):
            c = parse(text)
            self.assertEqual([s for s in c.scripts if s.get("type") != "application/ld+json"], [])
            for url in c.links:
                if url.startswith("http"):
                    self.assertRegex(url, r"^https://(github\.com/eldernos|raw\.githubusercontent\.com/eldernos|"
                                          r"zbmath\.org/classification|www\.alphaxiv\.org/(@christopher-anderson|abs/2611\.)|"
                                          r"example\.org)")
            self.assertNotIn("fonts.googleapis", text)
        self.assertNotIn("@import", research_site.STYLE)
        self.assertNotIn("url(", research_site.STYLE)

    def test_highwire_and_jsonld(self):
        text = self.html()
        c = parse(text)
        meta = {a["name"]: a["content"] for t, a in c.tags if t == "meta" and "name" in a}
        self.assertEqual(meta["citation_title"], "Disjunctive but Nonnormal")
        self.assertEqual(meta["citation_author"], "Anderson, Christopher")
        self.assertEqual(meta["citation_author_institution"], "Independent Researcher")
        self.assertRegex(meta["citation_publication_date"], r"^\d{4}/\d{2}/\d{2}$")
        self.assertEqual(meta["citation_pdf_url"],
                         f"{research_site.RAW}/{portal.CANDIDATE_TAG}/papers/06-x/paper.pdf")
        self.assertEqual(meta["citation_keywords"], "normal numbers; Lambert series")
        raw = re.search(r'<script type="application/ld\+json">\n(.*?)\n</script>', text, re.S).group(1)
        data = json.loads(raw)
        self.assertEqual(data["@type"], "ScholarlyArticle")
        self.assertEqual(data["author"]["@type"], "Person")
        self.assertEqual(data["author"]["name"], "Christopher Anderson")
        self.assertNotIn("email", raw.lower())
        self.assertNotIn("orcid", raw.lower())

    def test_content_sections(self):
        text = self.html()
        for needle in ("Abstract", "MSC2020", "Version history", "How to cite", "Formal verification",
                       "11K16", "(primary)", "VERIFICATION.md", "cross-model review is not", "@unpublished",
                       "fallback", "Christopher Anderson"):
            self.assertIn(needle, text)
        self.assertIn("<em>every</em>", text)
        self.assertIn("<p>We show", text)
        self.assertIn("Second paragraph.", text)
        self.assertIn('aria-current="page">Papers</a>', text)

    def test_escaping_of_titles(self):
        (p,) = portal.enrich_papers([wave2()], root=self.root / "none")
        text = research_site.manuscript_page(p, {p["dir"]: p}, BASE, strict=False)
        self.assertNotIn("A <Title>", text)
        self.assertIn("A &lt;Title&gt; &amp; More", text)

    def test_pending_page_without_metadata(self):
        p = portal.enrich_papers([wave2(dir="papers/07-y")], root=self.root)[0]
        text = research_site.manuscript_page(p, {p["dir"]: p}, BASE, strict=False)
        self.assertIn("provisional registry summary", text)
        with self.assertRaises(SystemExit):
            research_site.manuscript_page(p, {p["dir"]: p}, BASE, strict=True)

    def test_archived_version_has_no_author_meta(self):
        text = research_site.manuscript_page(self.papers[0], self.by_dir, BASE, strict=False)
        self.assertNotIn("citation_author", text)
        self.assertNotIn('"author"', text)
        self.assertIn("carries no author line", text)

    def test_build_site_writes_expected_files(self):
        out = self.root / "out"
        written = research_site.build_site(self.papers, out, BASE)
        for name in ("index.html", "results/index.html", "style.css", ".nojekyll", "404.html", "papers/06-x/index.html",
                     "sitemap.xml", "robots.txt"):
            self.assertIn(name, written)
        index = (out / "index.html").read_text(encoding="utf-8")
        self.assertIn("Independent Researcher", index)
        self.assertIn("not\nindependent human peer review".replace("\n", " "), " ".join(index.split()))
        self.assertNotRegex(index, r"(?i)google scholar")
        for target in ("papers/CANDIDATES.md", '<math display="block">', 'id="headline-results"', "results/index.html",
                       "tools/index.html", "progress/index.html"):
            self.assertIn(target, index)
        for name in ("progress/index.html", "tools/index.html", "framework/index.html", "verification/index.html",
                     "open/index.html", "papers/index.html"):
            self.assertIn(name, written)
        results = (out / "results/index.html").read_text(encoding="utf-8")
        for target in ("notes/phase33/e-star.md", "notes/phase33/cap-two.md"):
            self.assertIn(target, results)
        self.assertIn('id="objectives"', results)
        self.assertIn('id="families"', results)
        self.assertIn('id="evidence"', results)
        self.assertIn('id="gf"', results)
        self.assertIn("docs/results.md#gf-128", results)


PDF_BYTES = b"%PDF-1.7\n% fixture\n"
RECORD = "https://www.alphaxiv.org/abs/2611.disjunctive-nonnormal"


class DeployTests(unittest.TestCase):
    """Same-origin PDF, UTC dates, alphaXiv sameAs, sitemap.xml and robots.txt (module ROOT redirected to a fixture)."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self.tmp.name)
        d = self.root / "papers/06-x"
        d.mkdir(parents=True)
        (d / "paper.pdf").write_bytes(PDF_BYTES)
        self.digest = hashlib.sha256(PDF_BYTES).hexdigest()
        (self.root / "papers/SHA256SUMS").write_text(f"{self.digest}  papers/06-x/paper.pdf\n", encoding="utf-8")
        (self.root / "papers/alphaxiv-records.toml").write_text(
            f'[[record]]\nid = "06-x"\nalphaxiv = "{RECORD}"\nversions = []\n', encoding="utf-8")
        (d / "metadata.toml").write_text(
            'id = "06-x"\ntitle = "Disjunctive but Nonnormal"\nauthors = ["Christopher Anderson"]\n'
            'affiliation = "Independent Researcher"\nshort_title = "Lambert"\nversion = "1.0"\n'
            'status = "preprint draft"\nlicense = "CC-BY-4.0"\nabstract = "We show it."\n'
            'keywords = ["normal numbers"]\nmsc_primary = "11K16"\nmsc_secondary = []\nsupersedes = ""\n'
            f'lean_commit = "{portal.WAVE2_LEAN_COMMIT}"\nregistry_ids = ["CC-48"]\n', encoding="utf-8")
        self.papers = portal.enrich_papers([wave2()], root=self.root)
        self.saved_root = research_site.ROOT
        research_site.ROOT = self.root

    def tearDown(self):
        research_site.ROOT = self.saved_root
        self.tmp.cleanup()

    def page(self):
        p = self.papers[0]
        return research_site.manuscript_page(p, {p["dir"]: p}, BASE, strict=False)

    def test_citation_pdf_url_is_same_directory_copy(self):
        text = self.page()
        meta = {a["name"]: a["content"] for t, a in parse(text).tags if t == "meta" and "name" in a}
        self.assertEqual(meta["citation_pdf_url"], BASE + "papers/06-x/paper.pdf")
        self.assertEqual(meta["citation_abstract_html_url"], BASE + "papers/06-x/")
        self.assertEqual(meta["citation_pdf_url"].rsplit("/", 1)[0], meta["citation_abstract_html_url"].rstrip("/"))
        self.assertIn(self.digest, text)
        self.assertIn(f"{research_site.RAW}/{portal.CANDIDATE_TAG}/papers/06-x/paper.pdf", text)  # immutable link kept

    def test_jsonld_same_as_licence_and_review_caveat(self):
        raw = re.search(r'<script type="application/ld\+json">\n(.*?)\n</script>', self.page(), re.S).group(1)
        data = json.loads(raw)
        self.assertEqual(data["sameAs"], [RECORD])
        self.assertEqual(data["license"], "https://creativecommons.org/licenses/by/4.0/")
        self.assertEqual(data["creativeWorkStatus"], "Preprint draft, not peer reviewed")
        self.assertEqual([e["contentUrl"] for e in data["encoding"]][0], BASE + "papers/06-x/paper.pdf")
        self.assertEqual(len(data["encoding"]), 2)

    def test_pdf_missing_falls_back_to_release_tag(self):
        (self.root / "papers/06-x/paper.pdf").unlink()
        meta = {a["name"]: a["content"] for t, a in parse(self.page()).tags if t == "meta" and "name" in a}
        self.assertEqual(meta["citation_pdf_url"], f"{research_site.RAW}/{portal.CANDIDATE_TAG}/papers/06-x/paper.pdf")

    def test_commit_dates_are_utc(self):
        original = research_site.git
        try:
            research_site.git = lambda *a: "2026-11-25T19:08:04-06:00"
            self.assertEqual(research_site.commit_date_utc("--", "x"), "2026-11-26")
            research_site.git = lambda *a: "2026-11-26T01:08:04Z"
            self.assertEqual(research_site.commit_date_utc("--", "x"), "2026-11-26")
            research_site.git = lambda *a: ""
            self.assertEqual(research_site.commit_date_utc("--", "x"), "")
        finally:
            research_site.git = original

    def test_build_copies_pdf_and_writes_sitemap_and_robots(self):
        out = self.root / "out"
        written = research_site.build_site(self.papers, out, BASE, strict=True)
        self.assertIn("papers/06-x/paper.pdf", written)
        self.assertEqual((out / "papers/06-x/paper.pdf").read_bytes(), PDF_BYTES)
        dom = xml.dom.minidom.parse(str(out / "sitemap.xml"))
        locs = [n.firstChild.data for n in dom.getElementsByTagName("loc")]
        self.assertEqual(locs, [BASE] + [BASE + s for s in research_site.SECTION_PAGES]
                         + [BASE + "papers/06-x/", BASE + "papers/06-x/paper.pdf"])
        self.assertEqual(dom.documentElement.namespaceURI, "http://www.sitemaps.org/schemas/sitemap/0.9")
        robots = (out / "robots.txt").read_text(encoding="utf-8")
        self.assertIn("User-agent: *", robots)
        self.assertIn(f"Sitemap: {BASE}sitemap.xml", robots)
        self.assertIn('name="robots" content="noindex"', (out / "404.html").read_text(encoding="utf-8"))
        index = (out / "index.html").read_text(encoding="utf-8")
        papers_index = (out / "papers/index.html").read_text(encoding="utf-8")
        self.assertIn(RECORD, papers_index)
        self.assertNotRegex(index + papers_index + self.page(), r"(?i)google scholar|\bindexed\b")

    def test_strict_build_rejects_pdf_that_differs_from_sha256sums(self):
        (self.root / "papers/06-x/paper.pdf").write_bytes(PDF_BYTES + b"x")
        with self.assertRaises(SystemExit) as ctx:
            research_site.build_site(self.papers, self.root / "out", BASE, strict=True)
        self.assertIn("SHA256SUMS", str(ctx.exception))
        research_site.build_site(self.papers, self.root / "out2", BASE, strict=False)  # non-strict still builds


class DesignSystemTests(unittest.TestCase):
    """The redesigned pages: structure, navigation, accessibility, no scripts, and the tools source."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.out = pathlib.Path(cls.tmp.name)
        results, cls.papers = portal.load_registry()
        research_site.build_site(cls.papers, cls.out, BASE, results=results)
        cls.pages = {p.relative_to(cls.out).as_posix(): p.read_text(encoding="utf-8")
                     for p in cls.out.rglob("index.html")}

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_every_destination_exists_and_is_in_the_navigation(self):
        for section in research_site.SECTION_PAGES:
            self.assertIn(section + "index.html", self.pages)
        nav = [label for label, _, _ in research_site.site_theme.NAV]
        for rel in ("index.html", "results/index.html", "progress/index.html", "tools/index.html",
                    "framework/index.html", "papers/index.html", "verification/index.html", "open/index.html"):
            text = self.pages[rel]
            for label in nav:
                self.assertIn(f">{label}</a>", text, rel)
            self.assertEqual(text.count('aria-current="page"'), 1, rel)

    def test_pages_are_wellformed_with_one_h1_and_one_main(self):
        for rel, text in self.pages.items():
            c = parse(text)
            self.assertEqual(c.errors, [], rel)
            self.assertEqual(c.stack, [], rel)
            self.assertEqual(len(re.findall(r"<h1>", text)), 1, rel)
            self.assertEqual(len([t for t, _ in c.tags if t == "main"]), 1, rel)
            self.assertIn('class="skip"', text, rel)
            self.assertEqual([s for s in c.scripts if s.get("type") != "application/ld+json"], [], rel)

    def test_links_inside_the_site_resolve(self):
        for rel, text in self.pages.items():
            base = (self.out / rel).parent
            for url in parse(text).links:
                if re.match(r"^[a-z]+:", url) or url.startswith("#"):
                    continue
                target = (base / url.split("#")[0]).resolve()
                self.assertTrue(target.exists(), f"{rel}: broken link {url}")

    def test_in_page_anchors_exist(self):
        for rel, text in self.pages.items():
            ids = set(re.findall(r'\sid="([^"]+)"', text))
            for frag in re.findall(r'href="#([^"]+)"', text):
                self.assertIn(frag, ids, f"{rel}: missing #{frag}")

    def test_stylesheet_is_privacy_conscious_and_accessible(self):
        css = research_site.STYLE
        for needle in ("prefers-color-scheme:dark", ":focus-visible", "@media print", "max-width:40em", "overflow-x:auto"):
            self.assertIn(needle, css)
        self.assertNotIn("http", css)
        self.assertNotIn("@font-face", css)

    def test_tables_scroll_and_label_their_regions(self):
        for rel in ("progress/index.html", "tools/index.html"):
            text = self.pages[rel]
            self.assertIn('class="scroll" role="region"', text)
            self.assertEqual(text.count("<table"), text.count('<th scope="col"') and text.count("<table"))
            self.assertNotIn("<table><tr>", text)

    def test_mobile_tables_keep_the_detail_labels(self):
        for rel, region, label in (
            ("tools/index.html", "Methods by starting point", "It stops at"),
            ("progress/index.html", "Progress by objective", "By repository result"),
            ("papers/index.html", "Manuscript table", "Version"),
        ):
            with self.subTest(page=rel):
                _, marker, rest = self.pages[rel].partition(f'aria-label="{region}"')
                self.assertTrue(marker, f"Missing the {region} region")
                table = rest.partition("</table>")[0]
                self.assertRegex(table, r'<table class="records(?: stack)?">')
                self.assertIn(f'data-label="{label}"', table)

    def test_progress_separates_controls_from_unresolved_targets(self):
        text = " ".join(self.pages["progress/index.html"].split())
        for needle in ("Controls", "Initially unresolved targets", "New intrinsic classifications",
                       "Quantitative improvements", "Arithmetic-family progress", "The 50 fixed constants",
                       "BC-01", "BC-50", "BF-27"):
            self.assertIn(needle, text)

    def test_overview_is_short_and_does_not_duplicate_the_registry(self):
        text = self.pages["index.html"]
        words = len(re.sub(r"<[^>]+>", " ", text).split())
        self.assertLess(words, 1400)
        self.assertLess(text.count("<a "), 70)
        self.assertNotIn("Browse the research results", text)

    def test_tools_page_states_its_boundary_and_lists_the_commands(self):
        text = " ".join(self.pages["tools/index.html"].split())
        self.assertIn("No tool here decides whether a given constant is normal", text)
        for command in ("research_tools.py digits 00101101 --radix 2 --width 3 --orbit-precision 4",
                        "research_tools.py stationary INPUT.json", "research_tools.py frontier --example ln2 --levels 8",
                        "research_tools.py arrivals --example ordinary --length 12 --stretch 2",
                        "notes/phase35/toolbox-cli.md", "scripts/research_tools.py",
                        "phase35_affine_transfer.py --certificate 2 1 3 0 3 1",
                        "research_tools.py closure --mode carry --radix 2 --raw-cap 4 --carry-cap 2 --input INPUT.json",
                        "research_tools.py synthesis templates",
                        "notes/phase35/constraint-synthesis.md"):
            self.assertIn(command, text)
        for needle in ("Rational-orbit normality certificates", "Many-source collision certificates",
                       "Effective constructive-normality selection", "Known limits", "Worked example"):
            self.assertIn(needle, text)

    def test_tools_source_is_valid_and_markdown_is_current(self):
        results, _ = portal.load_registry()
        data = research_site.site_pages.load_tools()
        self.assertEqual(research_site.site_pages.validate_tools(data, results), [])
        self.assertEqual(len(data["utility"]), 7)
        self.assertEqual(len(data["mechanism"]), 13)
        md = research_site.site_pages.tools_markdown(results)
        self.assertEqual((research_site.ROOT / research_site.site_pages.TOOLS_MD).read_text(encoding="utf-8"), md)

    def test_flagships_cite_registered_results_with_their_registry_labels(self):
        results, _ = portal.load_registry()
        reg = {r["id"]: r for r in results}
        for f in research_site.site_pages.FLAGSHIPS:
            for rid in f["ids"] + f["lead"]:
                self.assertIn(rid, reg)
            self.assertTrue(set(f["lead"]) <= set(f["ids"]))
        text = self.pages["results/index.html"]
        self.assertIn("9705969", text)
        self.assertIn("Binary simple normality and full normality of", text.replace("\n", " "))

    def test_review_statement_on_every_page(self):
        for rel, text in self.pages.items():
            self.assertIn("cross-model review is not independent human peer review", " ".join(text.split()), rel)


class BibliographyTests(unittest.TestCase):
    def test_bibliography_complete(self):
        _, papers = portal.load_registry()
        text = research_site.build_bibliography(papers)
        keys = re.findall(r"^@\w+\{([^,]+),", text, re.M)
        self.assertEqual(len(keys), len(set(keys)))
        self.assertEqual(sum(1 for p in papers if p["current"]) + 2, len(keys))
        for a in re.findall(r"^\s*author\s*=\s*\{([^}]*)\}", text, re.M):
            self.assertEqual(a, "Anderson, Christopher")


if __name__ == "__main__":
    unittest.main()
