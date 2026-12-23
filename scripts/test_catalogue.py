"""Coverage and search regression tests for the generated catalogue."""

from html.parser import HTMLParser
import json
from pathlib import Path
import posixpath
import shutil
import subprocess
import unittest
from unittest.mock import patch

import open_problems
import portal
import site_glossary
import site_pages
from site_catalogue import catalogue_pages, declaration_anchor, declaration_path, module_path, EVIDENCE, prose, result_path


class Markup(HTMLParser):
    def __init__(self, page):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.duplicate_ids = set()
        self.links = set()
        self.scripts = []
        self.feed(page)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            if attrs["id"] in self.ids:
                self.duplicate_ids.add(attrs["id"])
            self.ids.add(attrs["id"])
        if tag == "a" and "href" in attrs:
            self.links.add(attrs["href"])
        if tag == "script":
            self.scripts.append(attrs.get("src"))


class CatalogueTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.results, cls.papers = portal.load_registry()
        cls.manifest, cls.declarations = portal.load_manifest()
        cls.glossary = site_glossary.load_glossary()
        cls.tools = site_pages.load_tools()
        cls.problems = open_problems.load(portal.ROOT)
        cls.args = ("http://example.test/MathematicsResearch/", cls.glossary, cls.tools, cls.problems,
                    {"OP-01": '<aside id="featured-addition">Featured theorem</aside>'})
        cls.pages = catalogue_pages(cls.results, cls.papers, *cls.args)
        cls.index = json.loads(cls.pages["assets/search-v1.json"])
        cls.text = json.loads(cls.pages["assets/search-text-v1.json"])
        cls.records = cls.index["records"]
        cls.markup = {path: Markup(page) for path, page in cls.pages.items() if path.endswith(".html")}

    def test_source_coverage(self):
        by_kind = {}
        for record in self.records:
            by_kind.setdefault(record["type"], set()).add(record["id"])
        self.assertEqual(by_kind["result"], {r["id"] for r in self.results})
        self.assertEqual(by_kind["declaration"], set(self.manifest))
        self.assertEqual(by_kind["concept"], {t["slug"] for t in self.glossary["term"]})
        self.assertEqual(by_kind["utility"], {t["id"] for t in self.tools["utility"]})
        self.assertEqual(by_kind["method"], {m["id"] for m in self.tools["mechanism"]})
        self.assertEqual(by_kind["problem"], {p["id"] for p in self.problems["problem"]})
        self.assertEqual(len(by_kind["constant"]), 50)
        self.assertEqual({r["status"] for r in self.results}, {r["evidence"] for r in self.records if r["type"] == "result"})
        self.assertEqual(self.index["evidence"], EVIDENCE)
        self.assertEqual(len([r for r in self.records if r["url"] == "papers/s/index.html"]), 1)
        self.assertEqual(len([r for r in self.records if r["url"] == "papers/p/index.html"]), 1)

    def test_result_pages_show_typed_relations_both_ways_and_neighbours(self):
        for result in self.results:
            for field, (label, reverse) in portal.RELATIONS.items():
                for other in result.get(field, []):
                    page = self.pages[result_path(result["id"])]
                    self.assertIn(f"<dt>{label}</dt>", page)
                    self.assertIn(f'href="../../{result_path(other)}"', page)
                    self.assertIn(f"<dt>{reverse}</dt>", self.pages[result_path(other)])
        ids = [r["id"] for r in self.results]
        for before, after in zip(ids, ids[1:]):
            self.assertIn(f'rel="next" href="../{after.lower()}/index.html"', self.pages[result_path(before)])
            self.assertIn(f'rel="prev" href="../{before.lower()}/index.html"', self.pages[result_path(after)])

    def test_static_links_and_anchors(self):
        catalogue = self.markup["catalogue/index.html"]
        for result in self.results:
            path = result_path(result["id"])
            self.assertIn("../" + path, catalogue.links)
            self.assertIn("statement", self.markup[path].ids)
        where = json.loads(self.pages["declarations/where-v1.json"])
        for name, entry in self.manifest.items():
            path = module_path(entry["module"])
            self.assertIn(declaration_anchor(name), self.markup[path].ids)
            self.assertIn(path, declaration_path(name))
            self.assertEqual(where["modules"][where["names"][name]] + "/index.html",
                             path.removeprefix("declarations/"))
        index = self.markup["declarations/index.html"]
        for module in {e["module"] for e in self.manifest.values()}:
            self.assertIn(f"module-{module}", index.ids)
            self.assertIn(module_path(module).removeprefix("declarations/"), index.links)
        for path, markup in self.markup.items():
            self.assertFalse(markup.duplicate_ids, path)
            for href in markup.links:
                target, _, anchor = href.partition("#")
                local = posixpath.normpath(posixpath.join(posixpath.dirname(path), target)) if target else path
                if local in self.markup and anchor:
                    self.assertIn(anchor, self.markup[local].ids, (path, href))
        for path in self.pages:
            if path.endswith(".html"):
                self.assertNotIn('href="/MathematicsResearch/', self.pages[path])

    def test_pin_and_feature_position(self):
        addition = self.pages[result_path("OP-01")]
        self.assertLess(addition.index("</h1>"), addition.index('id="featured-addition"'))
        self.assertLess(addition.index('id="featured-addition"'), addition.index('id="statement"'))
        theorem = self.manifest["NormalityChecker.AdditionSpectrum.exact_addition_spectrum"]
        code = (portal.ROOT / theorem["file"]).read_text(encoding="utf-8").splitlines()
        self.assertIn(theorem["label"], code[theorem["line"] - 1])
        self.assertIn(f'{theorem["file"]}#L{theorem["line"]}', addition)

    def test_public_data_and_fallback(self):
        for path, page in self.pages.items():
            self.assertFalse(site_glossary.public_leaks(page), path)
        search = self.markup["search/index.html"]
        self.assertEqual(search.scripts, ["../assets/search.js"])
        self.assertIn("../catalogue/index.html", search.links)
        self.assertIn("../declarations/index.html", search.links)
        self.assertIn("<noscript>", self.pages["search/index.html"])
        # The declaration index carries one optional script: it sends old #decl- and #module- links to module pages.
        self.assertEqual(self.markup["declarations/index.html"].scripts, ["redirect.js"])
        self.assertEqual(self.markup["reader/index.html"].scripts, ["../assets/reader-data.js", "../assets/reader.js"])
        self.assertFalse(any(m.scripts for path, m in self.markup.items()
                             if path not in ("search/index.html", "declarations/index.html", "reader/index.html")))
        self.assertEqual({r["id"]: r["summary"] for r in self.records if r["type"] == "result"},
                         {r["id"]: r["blurb"] for r in self.results})
        self.assertNotIn("statement", self.records[0])
        self.assertIn("result:OP-01", self.text["text"])

    def test_bad_inputs(self):
        with self.assertRaisesRegex(ValueError, "requires results"):
            catalogue_pages([], self.papers, *self.args)
        deleted = next(name for r in self.results for name in r.get("lean", []))
        entries = [row for row in self.declarations if row["name"] != deleted]
        with patch.object(portal, "load_manifest", return_value=({row["name"]: row for row in entries}, entries)):
            with self.assertRaisesRegex(ValueError, "Missing catalogue declarations"):
                catalogue_pages(self.results, self.papers, *self.args)
        with self.assertRaisesRegex(ValueError, "Duplicate paper edition"):
            catalogue_pages(self.results, self.papers + self.papers[:1], *self.args)

    def test_safe_prose_and_math(self):
        output = prose('<img src=x onerror="alert(1)"> [go](javascript:bad)\n\n```math\n\\frac{x^2}{2}\n```')
        self.assertNotIn("<img", output)
        self.assertNotIn('href="javascript:', output)
        self.assertIn("<mfrac><mrow><msup>", output)

    @unittest.skipUnless(shutil.which("node"), "Node is needed to exercise the browser search ranking")
    def test_real_queries(self):
        js = r"""
const assert = require('node:assert/strict');
const [records, text] = JSON.parse(require('node:fs').readFileSync(0, 'utf8'));
const {normalize, prepare, rank, searchHref} = require(process.argv[1]);
const prepared = prepare(records);
const search = (query, filters = {}) => rank(prepared, query, filters, text).map(hit => hit.record);
const reached = (query, expected, limit = 20) => {
    const hits = search(query).slice(0, limit);
    assert.ok(hits.some(record => record.key === expected), `${query} missing ${expected}: ${hits.map(r => r.key)}`);
};
reached('exact_addition_spectrum', 'declaration:NormalityChecker.AdditionSpectrum.exact_addition_spectrum');
reached('NormalityChecker.AdditionSpectrum.exact_addition_spectrum', 'result:OP-01');
reached('gf513', 'result:GF-513', 1);
reached('pi discrepancy', 'paper:S', 4);
reached('quadratic binary ones', 'paper:P', 4);
reached('log 2 carry', 'result:GF-477');
reached('disjunctive', 'concept:disjunctive');
reached('disjunctive', 'lesson:binary-word-example');
reached('frontier', 'utility:frontier', 1);
reached('frontier', 'result:GF-87');
reached('normality of e', 'constant:BC-16', 1);
assert.match(search('normality of e')[0].summary, /open/);
for (const [left, right] of [['ln 2', 'log(2)'], ['log2', 'log 2'], ['π', 'pi'], ['√2', 'sqrt 2'],
    ['φ', 'golden ratio'], ['D⁺', 'D^+'], ['D⁻', 'D^-'], ['GF-513', 'gf513']]) {
    assert.equal(normalize(left), normalize(right));
}
assert.notEqual(normalize('E(4)'), normalize('E*(4)'));
assert.notEqual(normalize('e'), normalize('Euler product'));
assert.deepEqual(search('r', {type: 'constant'}), []);
assert.deepEqual(search('GF-535', {type: 'paper'}), []);
assert.equal(search('GF-513', {radix: '2', evidence: 'lean'})[0].id, 'GF-513');
assert.deepEqual(search('<img onerror="alert(1)">'), []);
assert.equal(searchHref('javascript:alert(1)'), null);
assert.equal(searchHref('https://example.invalid/index.html'), null);
assert.equal(searchHref('results/../index.html'), null);
"""
        script = Path(__file__).with_name("search.js").resolve()
        test = subprocess.run(["node", "-e", js, str(script)],
                              input=json.dumps([self.records, self.text["text"]]), text=True, capture_output=True)
        self.assertEqual(test.returncode, 0, test.stderr)


if __name__ == "__main__":
    unittest.main()
