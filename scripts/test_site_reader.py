"""Reader invariants, including explicit adversarial data independent of editorial backfill."""
import json
from pathlib import Path
import tempfile
import unittest

import portal
import reader_bundle
import site_acceptance
import site_reader
import site_theme


class ReaderTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.row = dict(portal.load_registry()[0][0], scope="Only for base 2.",
                       blurb='π² < 10 & "digits" </script> ' + '9' * 240)
        cls.pages = site_reader.reader_pages([cls.row], "")

    def test_plain_text_and_stability(self):
        self.assertEqual(self.pages, site_reader.reader_pages([self.row], ""))
        self.assertIn("π² &lt; 10 &amp; &quot;digits&quot; &lt;/script&gt;", site_reader.summary(self.row))
        script = self.pages["assets/reader-data.js"]
        self.assertNotIn("</script>", script)
        data, = json.loads(script.removeprefix("window.readerRows=").removesuffix(";\n"))
        self.assertEqual(data["blurb"], self.row["blurb"])
        self.assertIn(self.row["scope"], data["text"])

    def test_invalid_records(self):
        for blurb in (None, " ", 42, "π" * 281):
            with self.assertRaises(ValueError):
                site_reader.summary(dict(self.row, blurb=blurb))
        self.assertIn("π" * 280, site_reader.summary(dict(self.row, blurb="π" * 280)))
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            site_reader.reader_pages([self.row] * 2, "")

    def test_missing_duplicate_stale_status_and_destination(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            for path, content in self.pages.items():
                (out / path).parent.mkdir(exist_ok=True)
                (out / path).write_text(content, encoding="utf-8")
            row = self.row
            summary = site_reader.summary(row)
            rid = row["id"].lower()
            path = f"results/{rid}/index.html"
            pages = {"reader/index.html": self.pages["reader/index.html"],
                     "catalogue/index.html": f'<a href="../{path}">result</a>',
                     f'groups/{row["group"]}/index.html': f'<a href="../../{path}">row</a>' + summary,
                     path: summary + site_theme.ev(row["status"])}
            def failures():
                return " ".join(site_acceptance.check_reader(out, pages, [row]))
            # The miniature site omits the shared header and footer destinations.
            self.assertNotIn("stale", failures())
            pages[path] = summary * 2 + '<a href="#missing">missing</a>'
            errors = failures()
            self.assertIn("duplicate", errors)
            self.assertIn("missing or stale entry", errors)
            self.assertIn("broken link #missing", errors)
            del pages[path]
            self.assertIn("detail page IDs differ", failures())
            (out / "assets/reader-data.js").write_text("stale", encoding="utf-8")
            self.assertIn("stale assets/reader-data.js", failures())

    def test_candidate_links_include_barrier_anchors(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            edition = root / "papers/candidate-test"
            edition.mkdir(parents=True)
            (edition / "metadata.toml").write_text('registry_ids = ["BA-108"]', encoding="utf-8")
            target = reader_bundle.site_families.barrier_path("BA-108")
            path = root / target.partition("#")[0]
            path.parent.mkdir(parents=True)
            path.write_text("missing", encoding="utf-8")
            with self.assertRaises(ValueError):
                reader_bundle.landing(root, root, "a" * 40)
            path.write_text('<h2 id="ba-108">Barrier</h2>', encoding="utf-8")
            self.assertIn(target, reader_bundle.landing(root, root, "a" * 40))

    def test_bundle_refuses_worktree(self):
        with self.assertRaises(ValueError):
            reader_bundle.export(portal.ROOT / "site")
