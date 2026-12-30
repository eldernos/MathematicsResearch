"""Unit tests for the research landing site generator (scripts/site.py)."""

import hashlib
import html
import importlib.util
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
import unittest
import urllib.parse
import xml.dom.minidom
from html.parser import HTMLParser
from unittest import mock

import open_problems
import portal
from urllib.parse import urlsplit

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
        self.void = {"meta", "link", "br", "img", "hr", "input", "source", "wbr"}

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

    def test_local_scripts_only_no_external_fonts_or_trackers(self):
        for text in (self.html(), research_site.index_page(self.papers, BASE)):
            c = parse(text)
            expected = ["assets/spectrum.js"] if 'id="headline-results"' in text else []
            self.assertEqual([s.get("src") for s in c.scripts if s.get("type") != "application/ld+json"], expected)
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
                     "open/index.html", "papers/index.html", "glossary/index.html", "glossary.js"):
            self.assertIn(name, written)
        results = (out / "results/index.html").read_text(encoding="utf-8")
        for target in ("notes/phase33/e-star.md", "notes/phase33/cap-two.md"):
            self.assertIn(target, results)
        self.assertIn('id="objectives"', results)
        self.assertIn('id="families"', results)
        self.assertIn('id="evidence"', results)
        self.assertIn('id="gf"', results)
        self.assertIn("gf-128/index.html", results)


PAGE_SCRIPTS = {"index.html": ["assets/spectrum.js"], "search/index.html": ["../assets/search.js"],
                "reader/index.html": ["../assets/reader-data.js", "../assets/reader.js"],
                "tools/index.html": ["../assets/copy.js"], "glossary/index.html": ["../glossary.js"], "open-problems/index.html": ["../open-problems.js"],
                "declarations/index.html": ["redirect.js"]}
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
        self.assertCountEqual(locs, [BASE + rel[:-10] for rel in written if rel.endswith("index.html")]
                              + [BASE + "papers/06-x/paper.pdf"])
        self.assertEqual(dom.documentElement.namespaceURI, "http://www.sitemaps.org/schemas/sitemap/0.9")
        robots = (out / "robots.txt").read_text(encoding="utf-8")
        self.assertIn("User-agent: *", robots)
        self.assertIn(f"Sitemap: {BASE}sitemap.xml", robots)
        self.assertIn('name="robots" content="noindex"', (out / "404.html").read_text(encoding="utf-8"))
        index = (out / "index.html").read_text(encoding="utf-8")
        papers_index = (out / "papers/index.html").read_text(encoding="utf-8")
        self.assertIn(RECORD, papers_index)
        self.assertNotRegex(index + papers_index + self.page(), r"(?i)google scholar|(?<!-)\bindexed\b")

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
                    "framework/index.html", "glossary/index.html", "papers/index.html", "verification/index.html", "open/index.html"):
            text = self.pages[rel]
            for label in nav:
                self.assertIn(f">{label}</a>", text, rel)
            self.assertEqual(text.count('aria-current="page"'), 1, rel)

    def test_pages_are_wellformed_with_one_h1_and_one_main(self):
        for rel, text in self.pages.items():
            c = parse(text)
            self.assertEqual(c.errors, [], rel)
            self.assertEqual(c.stack, [], rel)
            self.assertEqual(sum(t == "h1" for t, _ in c.tags), 1, rel)
            self.assertEqual(len([t for t, _ in c.tags if t == "main"]), 1, rel)
            self.assertIn('class="skip"', text, rel)
            scripts = [s for s in c.scripts if s.get("type") != "application/ld+json"]
            # Fail on inline scripts or a script on any other route.
            self.assertEqual([s.get("src") for s in scripts], PAGE_SCRIPTS.get(rel, []), rel)

    def test_links_inside_the_site_resolve(self):
        ids = {rel: set(re.findall(r'\sid="([^"]+)"', text)) for rel, text in self.pages.items()}
        for rel, text in self.pages.items():
            base = (self.out / rel).parent
            for url in parse(text).links:
                if re.match(r"^[a-z]+:", url) or url.startswith("#"):
                    continue
                parts = urlsplit(url)
                target = (base / parts.path).resolve()
                if target.is_dir():
                    target = target / "index.html"
                if parts.fragment:
                    key = target.relative_to(self.out).as_posix()
                    self.assertIn(parts.fragment, ids[key], f"{rel}: broken fragment {url}")
                self.assertTrue(target.exists(), f"{rel}: broken link {url}")

    def test_the_site_passes_every_acceptance_check(self):
        import site_acceptance
        found = site_acceptance.check(self.out)
        self.assertEqual({name: problems[:5] for name, problems in found.items() if problems}, {})

    def test_in_page_anchors_exist(self):
        for rel, text in self.pages.items():
            ids = set(re.findall(r'\sid="([^"]+)"', text))
            for frag in re.findall(r'href="#([^"]+)"', text):
                self.assertIn(frag, ids, f"{rel}: missing #{frag}")

    def test_retrospective_routes_serve_the_standalone_editions(self):
        directory = "retrospective/"
        editions = ("index.html", "retrospective-100.md", "retrospective-100.pdf")
        for name in editions:
            route = directory + name
            self.assertEqual((self.out / route).read_bytes(), (portal.ROOT / "docs" / route).read_bytes(), route)
            self.assertIn(f'href="../{route}"', self.pages["history/index.html"])
        retrospective = self.pages[directory + "index.html"]
        for name in editions[1:]:
            self.assertIn(f'href="{name}"', retrospective)
        self.assertRegex(retrospective, r'companion Lean module <a href="[^"]+/Phase89SparseDistance\.lean" '
                                       r'rel="noopener noreferrer">Phase89SparseDistance\.lean</a>')
        self.assertIn("<strong><code>BC-16</code> · <em>e</em></strong>", retrospective)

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
        main = text[text.index("<main"):text.index("</main>")]  # the header and footer site map are shared
        self.assertLess(main.count("<a "), 70)
        self.assertNotIn("Browse the research results", text)

    def test_tools_page_states_its_boundary_and_lists_the_commands(self):
        text = " ".join(self.pages["tools/index.html"].split())
        self.assertIn("No tool here decides whether a given constant is normal", text)
        for command in ("research_tools.py digits 00101101 --radix 2 --width 3 --orbit-precision 4",
                        "research_tools.py stationary docs/data/examples/stationary.json", "research_tools.py frontier --example ln2 --levels 8",
                        "research_tools.py arrivals --example ordinary --length 12 --stretch 2",
                        "notes/phase35/toolbox-cli.md", "scripts/research_tools.py",
                        "phase35_affine_transfer.py --certificate 2 1 3 0 3 1",
                        "research_tools.py closure --mode naf-floor --block-length 4 --signed-density 1/4",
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
        self.assertEqual(len(data["utility"]), 8)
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
        self.assertIn("0.873994035096", text)
        self.assertNotIn("0.94785", text)
        self.assertIn("0.133510888463", text)
        self.assertIn("CC-53", text)
        self.assertIn("is not simply normal in base 2", text)

    def test_featured_sources_and_static_fallbacks(self):
        from site_features import FEATURES
        results, _ = portal.load_registry()
        by_id = {r["id"]: r for r in results}
        self.assertTrue(FEATURES)
        for rid in FEATURES:
            html = self.pages[f"results/{rid.lower()}/index.html"]
            self.assertIn(research_site.EVIDENCE[by_id[rid]["status"]], html)
            self.assertIn('id="proof"', html)
            self.assertIn('id="cite"', html)
        data = research_site.site_pages.load_tools()
        tools = self.pages["tools/index.html"]
        self.assertIn(f'{len(data["utility"])} executable utilities', tools)
        self.assertIn(f'{len(data["mechanism"])} proof mechanisms', tools)
        self.assertEqual(tools.count("<samp>"), len(data["utility"]))
        for path, html in self.pages.items():
            self.assertNotIn('aria-label="Formula source"', html, path)
        posted = self.pages["papers/index.html"].split('id="preprints"')[1].split("<h2>")[0]
        s, ledger, _ = research_site.site_postings.records()
        for record in ledger + ([] if s.get("incorporated") else [s]):
            self.assertEqual(posted.count(f'href="{record["alphaxiv"]}"'), 1)

    def test_additional_public_records(self):
        page = self.pages["papers/index.html"]
        src = research_site.portal.ROOT / "docs/data/public-preprints.toml"
        records = research_site.tomllib.loads(src.read_text(encoding="utf-8"))["record"]
        for record in records:
            url = record["url"]
            self.assertEqual(page.count(f'href="{url}"'), 1)
            self.assertEqual(page.count(f'href="{url}{record["version"]}.pdf"'), 1)
            with self.assertRaises(ValueError):
                research_site.additional_preprints([url])

    def test_review_statement_on_every_page(self):
        for rel, text in self.pages.items():
            self.assertIn("cross-model review is not independent human peer review", " ".join(text.split()), rel)


class GlossaryTests(unittest.TestCase):
    """The glossary: one authoritative TOML source, its validation, the /glossary/ page and docs/glossary.md."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.out = pathlib.Path(cls.tmp.name)
        cls.results, cls.papers = portal.load_registry()
        cls.written = research_site.build_site(cls.papers, cls.out, BASE, results=cls.results)
        cls.g = research_site.site_glossary
        cls.data = cls.g.load_glossary()
        cls.page = (cls.out / "glossary/index.html").read_text(encoding="utf-8")

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def mutated(self, fn):
        data = json.loads(json.dumps(self.data))
        fn(data)
        return self.g.validate_glossary(data, self.results)

    def test_phase44_terms_separate_project_specific_from_established(self):
        """Each Phase 44 entry says which part is project-specific and which is established mathematics."""
        by_slug = {t["slug"]: t for t in self.data["term"]}
        slugs = ["arithmetic-balance", "normality-through-order-k", "exact-normality-order", "conditional-word-balance",
                 "order-extension-constraints", "proof-accessibility-frontier", "finite-family-arithmetic-decomposition",
                 "complement-involution", "collective-carry-balance", "verification-dependency-closure",
                 "increment-doubling-word"]
        for slug in slugs:
            self.assertIn(slug, by_slug)
            text = by_slug[slug]["definition"] + " " + by_slug[slug]["distinction"]
            self.assertIn("Project-specific", text, slug)
            self.assertIn("stablished", text, slug)
            self.assertIn(f'id="term-{slug}"', self.page, slug)

    def test_phase46_occurrence_terms_are_defined_and_cross_linked(self):
        """The nine Phase 46 P2 terms: eight new entries and the existing disjunctive entry, enriched and not duplicated."""
        by_slug = {t["slug"]: t for t in self.data["term"]}
        project_specific = {"uniform-component-coverage", "formal-proof-coverage"}
        new = ["full-alphabet-recurrence", "word-recurrence", "lower-and-upper-word-frequency", "quantitative-occurrence",
               "syndetic-occurrence", "missing-digit-and-forbidden-word-sets", "uniform-component-coverage",
               "formal-proof-coverage"]
        for slug in new:
            self.assertIn(slug, by_slug)
            self.assertIn(f'id="term-{slug}"', self.page, slug)
        for slug in project_specific:
            text = by_slug[slug]["definition"] + " " + by_slug[slug]["distinction"]
            self.assertIn("Project-specific", text, slug)
            self.assertIn("stablished", text, slug)
        self.assertEqual([t["slug"] for t in self.data["term"]].count("disjunctive"), 1)
        for slug in ("word-recurrence", "full-alphabet-recurrence", "syndetic-occurrence",
                     "missing-digit-and-forbidden-word-sets"):
            self.assertIn(slug, by_slug["disjunctive"]["related"])
        for slug, t in by_slug.items():
            for r in t.get("related", []):
                self.assertIn(r, by_slug, f"{slug} -> {r}")
        text = " ".join(t["definition"] + t["distinction"] for t in self.data["term"] if t["slug"] in new)
        self.assertIn("not independent human", by_slug["formal-proof-coverage"]["distinction"])
        self.assertNotIn("\\", text)

    # -- source and validation
    def test_source_parses_and_is_valid(self):
        self.assertEqual(self.g.validate_glossary(self.data, self.results), [])
        terms = self.data["term"]
        self.assertGreaterEqual(len(terms), 55)
        self.assertLessEqual(len(terms), 100)
        # Phase 44: 75 entries plus ten (nine new Campaign XII P5 terms and increment-doubling-word); Phase 46 adds eight
        # occurrence terms (the ninth, disjunctivity, was already present and is enriched, not duplicated).
        self.assertEqual(len(terms), 93)
        self.assertEqual(len({t["slug"] for t in terms}), len(terms))
        self.assertEqual([g["key"] for g in self.data["group"]],
                         ["representation", "grouping", "digits", "distribution", "verification"])
        for g in self.data["group"]:
            self.assertGreaterEqual(sum(1 for t in terms if t["group"] == g["key"]), 5, g["key"])
        self.assertEqual({c["key"] for c in self.data["class"]},
                         {"terminology", "notation", "convention", "standard", "workflow"})

    def test_every_entry_has_the_required_elements(self):
        for t in self.data["term"]:
            for field in self.g.REQUIRED:
                self.assertTrue(t.get(field), f"{t['slug']}: {field}")
            self.assertTrue(all(len(pair) == 2 for pair in t["links"]), t["slug"])

    def test_the_seven_evidence_labels_and_review_caveat_are_defined(self):
        slugs = {t["slug"] for t in self.data["term"]}
        for slug in ("kernel-verified", "lean-supported-paper-proof", "paper-proof", "finite-certificate",
                     "conditional", "external-input", "open-evidence", "cross-provider-adversarial-review",
                     "hail-verification-gate", "result-identifiers", "benchmark-constants", "benchmark-families",
                     "barrier-identifiers", "expansion-atlas", "tpl-identifiers", "discrepancy", "translation-kernel",
                     "normal-and-simply-normal", "disjunctive"):
            self.assertIn(slug, slugs)
        review = next(t for t in self.data["term"] if t["slug"] == "cross-provider-adversarial-review")
        self.assertIn("not independent human peer review", review["short"] + review["definition"] + review["distinction"])

    def test_validation_rejects_broken_sources(self):
        def dup(d):
            d["term"][1]["slug"] = d["term"][0]["slug"]

        def bad_related(d):
            d["term"][0]["related"] = ["no-such-term"]

        def bad_id(d):
            d["term"][0]["results"] = ["GF-9999"]

        def empty(d):
            d["term"][0]["why"] = " "

        def bad_link(d):
            d["term"][0]["links"] = [["x", "docs/no-such-file.md"]]

        def bad_anchor(d):
            d["term"][0]["links"] = [["x", "docs/results.md#no-such-anchor-xyz"]]

        def bad_group(d):
            d["term"][0]["group"] = "nowhere"

        def bad_class(d):
            d["term"][0]["class"] = "invented"

        def stray_html(d):
            d["term"][0]["short"] = "A <b>bold</b> claim"

        for fn, needle in ((dup, "duplicate slug"), (bad_related, "does not exist"), (bad_id, "unknown identifier"),
                           (empty, "missing or empty field why"), (bad_link, "does not exist"),
                           (bad_anchor, "no anchor"), (bad_group, "unknown group"), (bad_class, "unknown class"),
                           (stray_html, "HTML tag")):
            with self.subTest(fn.__name__):
                self.assertTrue(any(needle in e for e in self.mutated(fn)), fn.__name__)

    def test_cross_references_resolve(self):
        slugs = {t["slug"] for t in self.data["term"]}
        for t in self.data["term"]:
            self.assertTrue(set(t.get("related", [])) <= slugs, t["slug"])
            self.assertNotIn(t["slug"], t.get("related", []))

    # -- the page
    def test_page_is_built_listed_and_in_the_sitemap(self):
        self.assertIn("glossary/index.html", self.written)
        self.assertIn("glossary.js", self.written)
        self.assertIn("glossary/", research_site.SECTION_PAGES)
        dom = xml.dom.minidom.parse(str(self.out / "sitemap.xml"))
        locs = [n.firstChild.data for n in dom.getElementsByTagName("loc")]
        self.assertIn(BASE + "glossary/", locs)
        self.assertIn('<link rel="canonical" href="' + BASE + 'glossary/">', self.page)

    def test_glossary_under_start(self):
        self.assertIn(("Start", "start/index.html", "start"), research_site.site_theme.NAV)
        self.assertIn('href="../glossary/index.html">Glossary', (self.out / "learn/index.html").read_text(encoding="utf-8"))
        self.assertIn('href="../start/index.html" aria-current="page">Start', self.page)

    def test_term_anchors_are_unique_stable_and_complete(self):
        ids = re.findall(r'\sid="(term-[^"]+)"', self.page)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(set(ids), {f"term-{t['slug']}" for t in self.data["term"]})
        self.assertEqual(self.page.count('class="gloss"'), len(self.data["term"]))
        self.assertEqual(len(re.findall(r"<details><summary>Definition, example and sources</summary>", self.page)),
                         len(self.data["term"]))

    def test_alphabetical_jump_bar_and_sections(self):
        letters = re.findall(r'<li><a href="#letter-([a-z])" aria-label="Terms beginning with', self.page)
        self.assertGreaterEqual(len(letters), 10)
        self.assertEqual(letters, sorted(letters))
        for ch in letters:
            self.assertIn(f'id="letter-{ch}"', self.page)
        for ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            self.assertRegex(self.page, rf">{ch}</(?:a|span)>")
        order = [self.g.plain(t) for t in re.findall(r'<h3><a class="anchor"[^>]*>(.*?)</a></h3>', self.page)]
        self.assertEqual(order, [self.g.plain(t["term"]) for t in self.g.sorted_terms(self.data)])

    def test_search_and_filter_markup_and_script(self):
        for needle in ('id="gloss-q"', 'type="search"', 'id="gloss-group"', 'id="gloss-class"', 'id="gloss-clear"',
                       'role="search"', 'id="gloss-count"', 'role="status"', "<noscript>",
                       'src="../glossary.js" defer'):
            self.assertIn(needle, self.page)
        for control in ("gloss-q", "gloss-group", "gloss-class"):
            self.assertIn(f'<label for="{control}">', self.page)
        # the controls start hidden, so a reader without scripts never sees inert widgets
        self.assertRegex(self.page, r'<form id="gloss-controls"[^>]*\shidden>')
        for key in [g["key"] for g in self.data["group"]] + [c["key"] for c in self.data["class"]]:
            self.assertIn(f'<option value="{key}">', self.page)
        for t in self.data["term"]:
            self.assertIn(f'id="term-{t["slug"]}" data-group="{t["group"]}" data-class="{t["class"]}"', self.page)
        js = (self.out / "glossary.js").read_text(encoding="utf-8")
        for needle in ("gloss-q", "gloss-group", "gloss-class", "data-group", "data-class", "hashchange", "'use strict'"):
            self.assertIn(needle, js)
        self.assertNotRegex(js, r"https?://|eval\(|document\.write|innerHTML|fetch\(|XMLHttpRequest")

    def test_local_scripts_only_on_allowlisted_pages(self):
        for p in self.out.rglob("*.html"):
            rel = p.relative_to(self.out).as_posix()
            scripts = [s for s in parse(p.read_text(encoding="utf-8")).scripts if s.get("type") != "application/ld+json"]
            self.assertEqual([s.get("src") for s in scripts], PAGE_SCRIPTS.get(rel, []), rel)

    def test_page_is_wellformed_and_in_page_links_resolve(self):
        c = parse(self.page)
        self.assertEqual(c.errors, [])
        self.assertEqual(c.stack, [])
        ids = set(re.findall(r'\sid="([^"]+)"', self.page))
        for frag in re.findall(r'href="#([^"]+)"', self.page):
            self.assertIn(frag, ids)

    def test_every_entry_shows_its_classification_and_sources(self):
        labels = {c["label"] for c in self.data["class"]}
        for art in re.findall(r'<article class="gloss".*?</article>', self.page, re.S):
            self.assertTrue(any(f'<span class="pill">{lab}</span>' in art for lab in labels))
            self.assertIn("<dt>Definition</dt>", art)
            self.assertIn("<dt>Why it matters here</dt>", art)
            self.assertIn("<dt>Distinction</dt>", art)
            self.assertIn("<dt>Results and notes</dt>", art)
            self.assertIn("Notes: <a ", art)

    def test_first_use_links_from_other_pages_resolve(self):
        slugs = {t["slug"] for t in self.data["term"]}
        linking = 0
        for p in self.out.rglob("*.html"):
            rel = p.relative_to(self.out).as_posix()
            if rel == "glossary/index.html":
                continue
            found = re.findall(r'href="((?:\.\./)*)glossary/index\.html#term-([a-z0-9-]+)"', p.read_text(encoding="utf-8"))
            for prefix, slug in found:
                self.assertIn(slug, slugs, rel)
                self.assertEqual(prefix.count("../"), rel.count("/"), rel)
            linking += bool(found)
        self.assertGreaterEqual(linking, 6)

    def test_integrity_check_reports_missing_pieces(self):
        data = json.loads(json.dumps(self.data))
        data["term"].append({"slug": "ghost"})
        problems = research_site.check_glossary_output(self.out, self.written, BASE, data)
        self.assertTrue(any("term anchors differ" in x for x in problems))
        self.assertEqual(research_site.check_glossary_output(self.out, self.written, BASE, self.data), [])
        self.assertTrue(research_site.check_glossary_output(self.out, self.written, "https://elsewhere.org/", self.data))

    def test_build_fails_for_an_invalid_glossary(self):
        original = self.g.load_glossary

        def broken(root=None):
            data = original(root)
            data["term"][0]["related"] = ["no-such-term"]
            return data

        self.g.load_glossary = broken
        try:
            with tempfile.TemporaryDirectory() as tmp:
                with self.assertRaises(SystemExit) as ctx:
                    research_site.build_site(self.papers, pathlib.Path(tmp), BASE, strict=True, results=self.results)
            self.assertIn("invalid glossary", str(ctx.exception))
        finally:
            self.g.load_glossary = original

    # -- docs/glossary.md
    def test_markdown_view_is_current_and_anchored(self):
        md = self.g.glossary_markdown(self.data)
        self.assertEqual((research_site.ROOT / self.g.GLOSSARY_MD).read_text(encoding="utf-8"), md)
        self.assertEqual(len(re.findall(r'<a id="term-', md)), len(self.data["term"]))
        self.assertIn("Cross-model review is not independent human peer review", md)
        self.assertEqual(research_site.main(["glossary-doc", "--check"]), 0)

    # -- accessibility
    @staticmethod
    def luminance(hex_color):
        r, g, b = (int(hex_color[i:i + 2], 16) / 255 for i in (1, 3, 5))
        lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in (r, g, b)]
        return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]

    def contrast(self, a, b):
        la, lb = sorted((self.luminance(a), self.luminance(b)), reverse=True)
        return (la + 0.05) / (lb + 0.05)

    def test_glossary_colours_meet_contrast_in_light_and_dark(self):
        css = research_site.STYLE
        light = dict(re.findall(r"--([a-z]+):(#[0-9a-f]{6})", css.split("@media")[0]))
        dark_block = re.search(r"@media \(prefers-color-scheme:dark\)\{:root\{([^}]*)\}", css).group(1)
        dark = dict(re.findall(r"--([a-z]+):(#[0-9a-f]{6})", dark_block))
        for scheme, v in (("light", light), ("dark", dark)):
            for fg in ("fg", "muted", "link", "visited"):
                for bg in ("bg", "surface"):
                    self.assertGreaterEqual(self.contrast(v[fg], v[bg]), 4.5, f"{scheme} {fg} on {bg}")
        for needle in (".gloss:target", ".gloss-controls", ".gloss-az", "a.gl", ".gloss-dl", ".gloss[hidden]"):
            self.assertIn(needle, css)
        self.assertIn("min-height:2.5rem", css)  # controls are comfortable touch targets


class OpenProblemsPageTests(unittest.TestCase):
    """The /open-problems/ section: navigation, sitemap, structure, filters, cross-links and public/private separation."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.out = pathlib.Path(cls.tmp.name)
        results, cls.papers = portal.load_registry()
        research_site.build_site(cls.papers, cls.out, BASE, results=results)
        cls.page = (cls.out / "open-problems/index.html").read_text(encoding="utf-8")
        cls.js = (cls.out / "open-problems.js").read_text(encoding="utf-8")
        cls.data = open_problems.load()
        cls.texts = {p.relative_to(cls.out).as_posix(): p.read_text(encoding="utf-8")
                     for p in cls.out.rglob("*") if p.suffix in (".html", ".js", ".css", ".xml", ".txt")}

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_section_is_built_listed_in_navigation_and_sitemap(self):
        self.assertIn("open-problems/", research_site.SECTION_PAGES)
        self.assertIn(("Open problems", "open/index.html", "open"), research_site.site_theme.NAV)
        self.assertIn(f"<loc>{BASE}open-problems/</loc>", self.texts["sitemap.xml"])
        self.assertEqual(self.page.count('aria-current="page"'), 1)
        self.assertRegex(self.page, r'<a href="\.\./open/index\.html" aria-current="page">Open problems</a>')
        for rel in ("index.html", "results/index.html", "open/index.html"):
            self.assertIn("open-problems/index.html", self.texts[rel], rel)

    def test_homepage_card_and_reference(self):
        home = self.texts["index.html"]
        self.assertIn('<a href="open-problems/index.html">Named problems in the literature</a>', home)

    def test_page_is_wellformed_accessible_and_labelled(self):
        c = parse(self.page)
        self.assertEqual(c.errors, [])
        self.assertEqual(c.stack, [])
        self.assertEqual(len(re.findall(r"<h1>", self.page)), 1)
        self.assertEqual(len([t for t, _ in c.tags if t == "main"]), 1)
        self.assertIn('class="skip"', self.page)
        self.assertIn('<nav class="toc" aria-label="On this page">', self.page)
        self.assertIn('role="region" aria-label="Open problems overview" tabindex="0"', self.page)
        self.assertEqual(self.page.count("<article "), len(self.data["problem"]))
        ids = set(re.findall(r'\sid="([^"]+)"', self.page))
        for frag in re.findall(r'href="#([^"]+)"', self.page):
            self.assertIn(frag, ids, frag)
        for e in self.data["problem"]:
            self.assertIn(f'id="{e["id"].lower()}"', self.page)
            self.assertIn(f'aria-labelledby="{e["id"].lower()}-t"', self.page)

    def test_every_status_is_defined_and_every_card_shows_its_status_as_text(self):
        for status in open_problems.STATUS:
            self.assertIn(f'<span class="opst opst-{open_problems.STATUS_SLUG[status]}">{status}</span>', self.page)
            self.assertIn(f".opst-{open_problems.STATUS_SLUG[status]}::before", research_site.STYLE)
        for e in self.data["problem"]:
            self.assertEqual(self.page.count(f'data-status="{open_problems.STATUS_SLUG[e["project_status"]]}"') > 0, True)
        self.assertIn("An internal analogue is never a resolution.", self.page)
        self.assertIn("not independent human peer review", " ".join(self.page.split()))

    def test_external_status_and_repository_progress_are_separate_rows(self):
        for label in ("Tracker or source status", "Project status", "This repository", "Primary sources", "Statement"):
            self.assertEqual(self.page.count(f"<dt>{label}</dt>"), len(self.data["problem"]), label)

    def test_filters_are_progressive_enhancement(self):
        self.assertIn('<form id="op-controls"', self.page)
        self.assertRegex(self.page, r'<form id="op-controls"[^>]*\shidden>')
        self.assertIn("<noscript>", self.page)
        self.assertIn('<script src="../open-problems.js" defer></script>', self.page)
        for needle in ("form.hidden = false", "op-status", "op-domain", "op-q", "data-status", "data-domain",
                       "hashchange", "'use strict'"):
            self.assertIn(needle, self.js)
        self.assertNotRegex(self.js, r"https?://|eval\(|document\.write|innerHTML|fetch\(|XMLHttpRequest|localStorage")
        # every filter value on the page is a real status or domain
        for value in re.findall(r'<option value="([^"]+)"', self.page):
            self.assertTrue(value in open_problems.DOMAINS or value in open_problems.STATUS_SLUG.values(), value)
        self.assertIn('role="status" aria-live="polite"', self.page)
        self.assertIn(".op[hidden]", research_site.STYLE)

    def test_cross_links_resolve_on_site_and_to_the_repository(self):
        by_slug = {portal.dir_name(p["dir"]) for p in self.papers if p["current"]}
        for e in self.data["problem"]:
            for name in e["manuscripts"]:
                href = f'../papers/{name}/index.html' if name in by_slug else f"/tree/main/papers/{name}"
                self.assertIn(href, self.page, name)
            for rid in e["registry_ids"]:
                self.assertIn(f"docs/results.md#{rid.lower()}", self.page, rid)
            for path in e["notes"]:
                self.assertIn(f"blob/main/{path}", self.page, path)
        for url in parse(self.page).links:
            if re.match(r"^[a-z]+:", url) or url.startswith("#"):
                continue
            self.assertTrue(((self.out / "open-problems") / url.split("#")[0]).resolve().exists(), url)
        self.assertRegex(self.page, r'href="\.\./constants/bc-[0-9]{2}/index\.html"')
        self.assertRegex(self.page, r'href="\.\./barriers/[a-z-]+/index\.html#ba-[0-9]+"')
        self.assertRegex(self.page, r'href="\.\./families/bf-[0-9]{2}/index\.html"')
        self.assertIn('id="families"', self.texts["progress/index.html"])

    def test_external_links_go_only_to_permitted_public_hosts(self):
        for url in parse(self.page).links:
            if url.startswith("https://"):
                host = urllib.parse.urlparse(url).hostname
                self.assertIn(host, {"github.com", "arxiv.org", "doi.org", "www.erdosproblems.com", "erdosproblems.com", "example.org"}, url)  # example.org: the test base URL of the canonical link
        self.assertIn("https://www.erdosproblems.com/68", self.page)
        self.assertIn("https://arxiv.org/abs/2406.17593", self.page)

    # Prohibited forms, written out here on purpose: these literals do not import the production patterns, so an omission
    # in open_problems.PRIVATE_PATTERNS cannot repeat itself in this test.
    FORBIDDEN_LITERALS = ("/home/", "NormalitySearch", ".sqlite", "127.0.0.1", "0.0.0.0", "localhost", "[::1]",
                          "C:/", "C:\\Users", "c:\\users", "MathematicsResearch-arithmetic-engine", "engine dump",
                          "engine_dump", "engine-dump", "run_id", "job_id", "certificate_id", "worker_id")
    FORBIDDEN_REGEXES = (re.compile(r"(?<![0-9.])8764(?![0-9])"), re.compile(r"\bhail\b", re.I),
                         re.compile(r"\bssh\s+\S+@"), re.compile(r"\bscp\s+\S+@"),
                         re.compile(r'"engine"\s*:'), re.compile(r"&quot;engine&quot;\s*:"))

    def assertPublic(self, rel, text):
        low = text.lower()
        for lit in self.FORBIDDEN_LITERALS:
            self.assertNotIn(lit.lower(), low, f"{rel}: {lit!r}")
        for rx in self.FORBIDDEN_REGEXES:
            self.assertIsNone(rx.search(text), f"{rel}: {rx.pattern} matches {rx.search(text) and rx.search(text).group(0)!r}")

    def test_no_private_paths_hosts_databases_or_loopback_in_the_site(self):
        for rel, text in self.texts.items():
            if rel in ("open-problems/index.html", "open-problems.js"):
                self.assertPublic(rel, text)
            else:
                # Other pages may use the public terms "Hail verification gate" and plain words such as run_id in prose;
                # they must still carry no private path, loopback address, database file or build-host address.
                low = text.lower()
                for lit in ("/home/", "normalitysearch", ".sqlite", "127.0.0.1", "localhost", "[::1]", "c:/", "c:\\users"):
                    self.assertNotIn(lit, low, f"{rel}: {lit!r}")
        for rel, text in self.texts.items():
            for pat in open_problems.PRIVATE_PATTERNS:
                if pat.pattern == r"\bhail\b" and rel not in ("open-problems/index.html", "open-problems.js"):
                    continue  # the glossary defines the public term "Hail verification gate"; the registry never names the host
                self.assertIsNone(pat.search(text), f"{rel}: {pat.pattern} matches {pat.search(text) and pat.search(text).group(0)!r}")

    def test_occurrence_benchmark_section_is_public_and_accessible(self):
        import occurrence_benchmarks
        data = occurrence_benchmarks.load()
        progress = self.texts["progress/index.html"]
        self.assertIn('<h2 id="occurrence">Occurrence benchmarks</h2>', progress)
        self.assertIn('<h2 id="occurrence">Occurrence benchmarks</h2>', self.page)
        self.assertIn(f'The occurrence benchmark records {len(data["occurrence"])} rows', progress)
        self.assertIn('role="region" aria-label="Occurrence benchmark rows" tabindex="0"', progress)
        for e in data["occurrence"]:
            self.assertIn(f'id="{e["id"].lower()}"', progress)
            self.assertIn(f'<th scope="row">{e["id"]}</th>', progress)
        # every status is also written as text, and the evidence labels are the site's own
        for word in ("Proved", "Open"):
            self.assertIn(f">{word}</td>", progress)
        for label in ("Kernel-verified", "Paper proof", "External input"):
            self.assertIn(label, progress)
        self.assertIn("never overwrites a stronger normality or discrepancy classification", progress)
        self.assertIn("not independent human peer review", progress)
        self.assertIn('<a href="../progress/index.html#occurrence">', self.page)
        c = parse(progress)
        self.assertEqual(c.errors, [])
        self.assertEqual(c.stack, [])
        ids = set(re.findall(r'\sid="([^"]+)"', progress))
        for frag in re.findall(r'href="#([^"]+)"', progress):
            self.assertIn(frag, ids, frag)
        self.assertEqual(len(ids), len(re.findall(r'\sid="([^"]+)"', progress)))
        # strict public/private separation of the new surfaces and of their source
        self.assertPublic("progress/index.html", progress)
        raw = (research_site.ROOT / occurrence_benchmarks.FILE).read_text(encoding="utf-8")
        self.assertPublic(occurrence_benchmarks.FILE, raw)
        schema = (research_site.ROOT / occurrence_benchmarks.SCHEMA_FILE).read_text(encoding="utf-8")
        self.assertPublic(occurrence_benchmarks.SCHEMA_FILE, schema)

    def test_new_external_problems_are_rendered(self):
        for eid in ("EOP-13", "EOP-14", "EOP-15"):
            self.assertIn(f'id="{eid.lower()}"', self.page)
        self.assertIn("https://www.erdosproblems.com/257", self.page)
        self.assertIn("Digit occurrence and Cantor sets", self.page)
        self.assertIn('<option value="digit_occurrence">Digit occurrence and Cantor sets</option>', self.page)

    def test_the_registry_source_has_no_private_references(self):
        raw = (research_site.ROOT / open_problems.FILE).read_text(encoding="utf-8")
        self.assertEqual(open_problems.private_leaks(raw), [])
        self.assertPublic(open_problems.FILE, raw)  # includes [meta].status_as_of

    def test_the_scanner_and_the_literal_list_agree_on_the_reported_leaks(self):
        samples = ("port 8764", "http://[::1]:8080/", "/home/user", '{"run_id": "x"}', "engine dump", "127.0.0.1", "localhost")
        for sample in samples:
            self.assertTrue(open_problems.private_leaks(sample), sample)
            with self.assertRaises(AssertionError, msg=sample):
                self.assertPublic("sample", sample)

    def test_the_build_rejects_a_private_marker_in_the_metadata(self):
        for marker in ("Phase 45 on port 8764", "Phase 45 under /home/x", 'Phase 45 {"run_id": "r"}'):
            bad = open_problems.load()
            bad["meta"]["status_as_of"] = marker
            with tempfile.TemporaryDirectory() as d, mock.patch.object(open_problems, "load", return_value=bad):
                with self.assertRaises(SystemExit) as cm:
                    research_site.build_site(self.papers, pathlib.Path(d), BASE)
            self.assertIn("meta.status_as_of", str(cm.exception), marker)

    def attrs(self, tag_pattern):
        out = []
        for m in re.finditer(tag_pattern, self.page):
            out.append({k: html.unescape(v) for k, v in re.findall(r'([a-z-]+)="([^"]*)"', m.group(0))})
        return out

    @staticmethod
    def fold(s):
        s = unicodedata.normalize("NFD", s.lower())
        return "".join(c for c in s if not unicodedata.combining(c))

    def test_overview_rows_and_cards_share_one_search_index(self):
        cards = self.attrs(r"<article [^>]*>")
        rows = self.attrs(r"<tr class=\"op-row\"[^>]*>")
        self.assertEqual(len(cards), len(self.data["problem"]))
        self.assertEqual(len(rows), len(cards))
        for card, row in zip(cards, rows):
            self.assertEqual(card["id"], row["data-for"])
            self.assertEqual(card["data-search"], row["data-search"], card["id"])
            self.assertEqual(card["data-status"], row["data-status"])
            self.assertEqual(card["data-domain"], row["data-domain"])
        for e in self.data["problem"]:
            for t in e["tracker_ids"]:
                self.assertIn(t.lower(), next(c for c in cards if c["id"] == e["id"].lower())["data-search"])

    def test_tracker_number_search_matches_the_same_problems_in_rows_and_cards(self):
        cards = self.attrs(r"<article [^>]*>")
        rows = self.attrs(r"<tr class=\"op-row\"[^>]*>")
        for query, expected in (("#68", {"eop-03"}), ("#264", {"eop-04"}), ("#406", {"eop-05"})):
            tokens = self.fold(query).split()
            in_cards = {c["id"] for c in cards if all(t in self.fold(c["data-search"]) for t in tokens)}
            in_rows = {r["data-for"] for r in rows if all(t in self.fold(r["data-search"]) for t in tokens)}
            self.assertEqual(in_cards, in_rows, query)
            self.assertTrue(expected <= in_cards, (query, in_cards))

    @unittest.skipUnless(shutil.which("node"), "node is not installed")
    def test_generated_script_shows_the_same_count_in_rows_and_cards_for_a_tracker_search(self):
        cards = self.attrs(r"<article [^>]*>")
        rows = self.attrs(r"<tr class=\"op-row\"[^>]*>")
        harness = r"""
const fs = require('fs');
const input = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
function El(attrs) { this.attrs = attrs || {}; this.hidden = false; this.value = ''; this.textContent = ''; }
El.prototype.getAttribute = function (k) { return Object.prototype.hasOwnProperty.call(this.attrs, k) ? this.attrs[k] : null; };
El.prototype.addEventListener = function () {};
El.prototype.focus = function () {};
El.prototype.closest = function () { return null; };
const els = {};
['op-controls', 'op-q', 'op-status', 'op-domain', 'op-clear', 'op-count'].forEach(function (id) { els[id] = new El({}); });
els['op-controls'].hidden = true;
const cards = input.cards.map(function (a) { return new El(a); });
const rows = input.rows.map(function (a) { return new El(a); });
global.document = {
  getElementById: function (id) { return els[id] || null; },
  querySelectorAll: function (sel) { return sel === 'article.op' ? cards : (sel === 'tr.op-row' ? rows : []); }
};
global.location = { search: input.search, hash: '', pathname: '/open-problems/' };
global.history = { replaceState: function () {} };
global.window = { addEventListener: function () {} };
eval(fs.readFileSync(input.js, 'utf8'));
console.log(JSON.stringify({
  cards: cards.filter(function (c) { return !c.hidden; }).map(function (c) { return c.attrs.id; }),
  rows: rows.filter(function (r) { return !r.hidden; }).map(function (r) { return r.attrs['data-for']; }),
  count: els['op-count'].textContent, formShown: !els['op-controls'].hidden
}));
"""
        with tempfile.TemporaryDirectory() as d:
            d = pathlib.Path(d)
            (d / "h.js").write_text(harness, encoding="utf-8")
            (d / "op.js").write_text(self.js, encoding="utf-8")
            for query, expected in (("%2368", ["eop-03"]), ("%23264", ["eop-04"]), ("stoneham", None)):
                (d / "in.json").write_text(json.dumps({"cards": cards, "rows": rows, "search": "?q=" + query,
                                                       "js": str(d / "op.js")}), encoding="utf-8")
                out = subprocess.run(["node", str(d / "h.js"), str(d / "in.json")], capture_output=True, text=True,
                                     encoding="utf-8", timeout=60)
                self.assertEqual(out.returncode, 0, out.stderr)
                result = json.loads(out.stdout)
                self.assertTrue(result["formShown"])
                self.assertEqual(sorted(result["cards"]), sorted(result["rows"]), query)
                self.assertTrue(result["cards"], query)
                if expected:
                    self.assertEqual(result["cards"], expected, query)
                n = len(result["cards"])
                self.assertEqual(result["count"], f"Showing {n} of {len(cards)} problems." if n != len(cards) else f"{n} problems.")

    def test_benchmark_rosters_are_unchanged_in_size(self):
        c_data, f_data = portal.load_benchmarks()
        self.assertEqual(len(c_data["constant"]), 50)
        self.assertEqual(len(f_data["family"]), 27)

    def test_build_fails_for_an_invalid_registry(self):
        bad = open_problems.load()
        bad["problem"][0]["project_status"] = "Solved"
        with tempfile.TemporaryDirectory() as d, mock.patch.object(open_problems, "load", return_value=bad):
            with self.assertRaises(SystemExit) as cm:
                research_site.build_site(self.papers, pathlib.Path(d), BASE)
        self.assertIn("invalid open-problems registry", str(cm.exception))


class GlossaryPrivacyTests(unittest.TestCase):
    """R2 P2-4: a synthetic private marker in the glossary (or in any generated public surface) is rejected by the strict
    build, by the source validator and by the generated Markdown. The markers below are written out here on purpose: this
    test does not import the production patterns, so an omission there cannot repeat itself in the test."""

    MARKERS = ("/home/someone/NormalitySearch/run.sqlite", "results.db", "port 8764", "http://127.0.0.1:8080/",
               "http://localhost/x", "C:/Users/someone/data", "ssh me@host", '{"run_id": "r1"}', "engine dump",
               "MathematicsResearch-arithmetic-engine")

    @classmethod
    def setUpClass(cls):
        cls.results, cls.papers = portal.load_registry()
        cls.g = research_site.site_glossary

    def with_marker(self, field, marker, slug="word-recurrence"):
        data = cls_data = self.g.load_glossary()
        term = next(t for t in cls_data["term"] if t["slug"] == slug)
        term[field] = term[field] + " " + marker
        return data

    def build(self, data):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(self.g, "load_glossary", return_value=data):
            research_site.build_site(self.papers, pathlib.Path(d), BASE, strict=True, results=self.results)

    def test_the_strict_build_rejects_a_marker_in_every_glossary_text_field(self):
        for field in ("definition", "why", "distinction", "short"):
            for marker in self.MARKERS:
                with self.assertRaises(SystemExit, msg=(field, marker)) as cm:
                    self.build(self.with_marker(field, marker))
                self.assertIn("glossary", str(cm.exception).lower(), (field, marker))

    def test_a_marker_in_a_link_label_an_alias_or_the_metadata_is_rejected(self):
        data = self.g.load_glossary()
        data["term"][0]["aliases"] = list(data["term"][0].get("aliases", [])) + ["/home/x/NormalitySearch"]
        self.assertTrue(any("private path" in e for e in self.g.validate_glossary(data, self.results)))
        data = self.g.load_glossary()
        data["term"][0]["links"] = [["label /home/x/y", data["term"][0]["links"][0][1]]] + data["term"][0]["links"][1:]
        self.assertTrue(any("private path" in e for e in self.g.validate_glossary(data, self.results)))
        data = self.g.load_glossary()
        data["meta"]["status_as_of"] = "Phase 46 on port 8764"
        self.assertTrue(any("meta.status_as_of" in e for e in self.g.validate_glossary(data, self.results)))

    def test_encoded_markers_are_found_in_the_rendered_page_and_in_the_markdown(self):
        for sample in ("%2Fhome%2Fx%2FNormalitySearch", "&#47;home&#47;x", "&quot;run_id&quot;: 3", "run.sqlite"):
            self.assertTrue(self.g.public_leaks(sample), sample)
            self.assertTrue(self.g.rendered_page_leaks("<p>" + sample + "</p>"), sample)
            self.assertTrue(self.g.markdown_leaks("text " + sample), sample)

    def test_the_generated_markdown_command_rejects_a_marker(self):
        data = self.with_marker("definition", "see /home/someone/NormalitySearch/x.sqlite")
        with mock.patch.object(self.g, "load_glossary", return_value=data), mock.patch.object(
                self.g, "validate_glossary", return_value=[]):
            self.assertEqual(research_site.main(["glossary-doc", "--check"]), 1)
        # and the validator rejects the same source
        self.assertTrue(self.g.validate_glossary(data, self.results))

    def test_the_host_name_is_allowed_only_in_its_own_entry_and_as_the_public_term(self):
        # the public term and the entry of the verification gate are accepted
        data = self.g.load_glossary()
        self.assertEqual(self.g.validate_glossary(data, self.results), [])
        self.build(data)
        # a bare host reference in any other entry is rejected
        bare = self.with_marker("distinction", "Runs on the host Hail today.")
        self.assertTrue(any("'Hail'" in e or "'hail'" in e.lower() for e in self.g.validate_glossary(bare, self.results)))
        with self.assertRaises(SystemExit):
            self.build(bare)
        # the public name of the gate is not a marker anywhere
        ok = self.with_marker("distinction", "See the Hail verification gate.")
        self.assertEqual(self.g.validate_glossary(ok, self.results), [])

    def test_the_build_scans_every_generated_text_surface(self):
        # a marker injected into any other generated page, script or sitemap is caught by the whole-site scan
        with tempfile.TemporaryDirectory() as d:
            out = pathlib.Path(d)
            written = research_site.build_site(self.papers, out, BASE, strict=True, results=self.results)
            self.assertEqual(research_site.public_site_leaks(out, written), [])
            for rel in ("index.html", "progress/index.html", "style.css", "glossary.js", "sitemap.xml", "robots.txt"):
                path = out / rel
                original = path.read_text(encoding="utf-8")
                path.write_text(original + "\n/home/someone/NormalitySearch/x.sqlite\n", encoding="utf-8", newline="\n")
                self.assertTrue(research_site.public_site_leaks(out, written), rel)
                path.write_text(original, encoding="utf-8", newline="\n")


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
