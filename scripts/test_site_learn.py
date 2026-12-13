"""Section 5 examples and static navigation. No site build or network access."""

from pathlib import Path
import os
import re
import shlex
import subprocess
import sys
import tempfile
import unittest

import portal
import site_glossary
import site_learn
import site_pages


class TestLearningRoutes(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.results, _ = portal.load_registry()
        cls.tools = site_pages.load_tools()
        cls.glossary = site_glossary.load_glossary()

    def test_documented_commands_and_stdout(self):
        scripts = {"scripts/research_tools.py", "scripts/phase35_affine_transfer.py",
                   "scripts/arithmetic_research_engine.py"}
        for u in self.tools["utility"]:
            with self.subTest(tool=u["id"]), tempfile.TemporaryDirectory() as tmp:
                output = ""
                for command in u["command"].splitlines():
                    python, script, *args = shlex.split(command)
                    self.assertEqual(python, "python3")
                    self.assertIn(script, scripts)
                    if "machin-search" in args:
                        args[args.index("machin-search")] = str(Path(tmp) / "machin-search")
                    result = subprocess.run([sys.executable, "-B", script, *args], cwd=portal.ROOT,
                                            text=True, capture_output=True, timeout=90,
                                            env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
                    self.assertEqual(result.returncode, 0, result.stderr)
                    output += result.stdout
                for excerpt in u["stdout"].split("\n…\n"):
                    before, found, output = output.partition(excerpt)
                    self.assertTrue(found, f"Missing stdout excerpt {excerpt!r} in {before[:500]}")

    def test_static_pages(self):
        base = "https://example.org/MathematicsResearch/"
        tools = site_pages.tools_page(self.results, base)
        learn = site_learn.learn_page(base)
        glossary = site_glossary.glossary_page(self.glossary, base)
        questions = site_pages.open_page(self.results, base)
        ids = {r["id"].lower() for r in self.results}
        terms = {t["slug"] for t in self.glossary["term"]}
        for page in (learn, tools, questions, glossary):
            anchors = re.findall(r'\sid="([^"]+)"', page)
            self.assertEqual(len(anchors), len(set(anchors)))
            self.assertFalse(set(re.findall(r'href="#([^"]+)"', page)) - set(anchors))
            self.assertFalse(set(re.findall(r'glossary/index.html#term-([\w-]+)', page)) - terms)
            self.assertFalse(set(re.findall(r'results/([\w-]+)/index.html', page)) - ids)
            self.assertEqual(site_glossary.rendered_page_leaks(page), [])
        for page in (tools, glossary):
            self.assertNotRegex(page, r"\*[A-Za-zρ]\*")
        self.assertIn('href="../results/op-01/index.html"', learn)
        self.assertIn("notes/phase19/addition.md", learn)
        self.assertIn('id="notation"', glossary)
        self.assertEqual(glossary.count("<dt>Example</dt>"), len(terms))
        for key, prefix in (("utility", "tool-"), ("mechanism", "")):
            for record in self.tools[key]:
                self.assertIn(f'id="{prefix}{record["id"]}"', tools)
                self.assertIn(f'href="#{prefix}{record["id"]}"', tools)
        self.assertNotIn("INPUT.json", tools)
        for utility in self.tools["utility"]:
            if "fixture" in utility:
                data = (portal.ROOT / utility["fixture"]).read_text(encoding="utf-8")
                self.assertIn("<pre><code>" + site_pages.esc(data) + "</code></pre>", tools)
        self.assertIn('src="../assets/copy.js"', tools)
        self.assertIn('href="../open-problems/index.html#eop-01"', questions)

    def test_sources_fail_closed(self):
        self.assertEqual(site_pages.validate_tools(self.tools, self.results), [])
        self.assertEqual(site_glossary.validate_glossary(self.glossary, self.results), [])
        for key in ("route", "mechanism", "utility"):
            self.assertTrue(site_pages.validate_tools(dict(self.tools, **{key: []}), self.results))
        for key, bad in (("command", "INPUT.json"), ("stdout", ""), ("fixture", "missing-file"),
                         ("guarantee", "GF-99999")):
            utility = [dict(self.tools["utility"][0], **{key: bad}), *self.tools["utility"][1:]]
            self.assertTrue(site_pages.validate_tools(dict(self.tools, utility=utility), self.results))
        term = [dict(self.glossary["term"][0], example=""), *self.glossary["term"][1:]]
        self.assertTrue(site_glossary.validate_glossary(dict(self.glossary, term=term), self.results))


if __name__ == "__main__":
    unittest.main()
