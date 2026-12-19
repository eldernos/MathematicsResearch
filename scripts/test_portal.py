"""Unit tests for the documentation portal helpers (scripts/portal.py)."""

import copy
import pathlib
import re
import tempfile
import unittest

import portal


class SlugTests(unittest.TestCase):
    """GitHub heading anchors, checked against headings that occur in this repository."""

    def test_plain(self):
        self.assertEqual(portal.slug("Reproduce and review"), "reproduce-and-review")

    def test_punctuation_and_case(self):
        self.assertEqual(portal.slug("I. Polynomial images of Stoneham numbers"),
                         "i-polynomial-images-of-stoneham-numbers")
        self.assertEqual(portal.slug("Higher orders and the lower-order residues (paper proof)"),
                         "higher-orders-and-the-lower-order-residues-paper-proof")

    def test_unicode_letters_kept(self):
        self.assertEqual(portal.slug("Hexadecimal observations for π"), "hexadecimal-observations-for-π")

    def test_markup_removed(self):
        self.assertEqual(portal.slug("A product on *different* prime axes"), "a-product-on-different-prime-axes")
        self.assertEqual(portal.slug("ST-01 · Polynomial images"), "st-01--polynomial-images")


class BlockTests(unittest.TestCase):
    def test_replace_empty_and_filled_blocks(self):
        text = "a\n<!-- BEGIN X -->\n<!-- END X -->\nb\n"
        once = portal.replace_block(text, "X", "body")
        self.assertEqual(once, "a\n<!-- BEGIN X -->\nbody\n<!-- END X -->\nb\n")
        self.assertEqual(portal.replace_block(once, "X", "body"), once)
        self.assertEqual(portal.replace_block(once, "Y", "other"), once)


class RegistryTests(unittest.TestCase):
    def test_identifiers_well_formed_and_unique(self):
        results, papers = portal.load_registry()
        ids = [r["id"] for r in results]
        self.assertEqual(len(ids), len(set(ids)))
        for rid in ids:
            self.assertRegex(rid, portal.ID_RE)
        for p in papers:
            self.assertIn(p["status"], portal.PAPER_STATUS)

    def test_first_sentence(self):
        self.assertEqual(portal.first_sentence("One. Two."), "One.")
        self.assertEqual(portal.first_sentence("a | b"), "a \\| b")

    def test_three_digit_registry_references_and_order(self):
        self.assertEqual(portal.ID_RE.findall("GF-99, GF-100 and GF-108"),
                         [("GF", "99"), ("GF", "100"), ("GF", "108")])
        self.assertIsNone(portal.ID_RE.fullmatch("GF-010"))
        records, _ = portal.load_registry()
        numbers = [int(r["id"][3:]) for r in records if r["id"].startswith("GF-")]
        self.assertIn(100, numbers)
        self.assertEqual(numbers, sorted(numbers))


class ExternalSourceTests(unittest.TestCase):
    SOURCES = {
        "pre": {"key": "pre", "authors": "A. Author", "identifier": "arXiv:2501.00001v1", "review_status": "preprint"},
        "pub": {"key": "pub", "authors": "B. Author", "identifier": "arXiv:2501.00002", "review_status": "published"},
        "claim": {"key": "claim", "authors": "C. Author", "identifier": "commit abc", "review_status": "unrefereed-claim"},
    }

    def test_provisional_only_for_unpublished_sources(self):
        self.assertEqual(portal.provisional_text({"input_sources": ["pub"]}, self.SOURCES), "")
        self.assertEqual(portal.provisional_text({}, self.SOURCES), "")
        text = portal.provisional_text({"input_sources": ["pub", "pre", "claim"]}, self.SOURCES)
        self.assertIn("sources not yet published", text)
        self.assertIn("A. Author, arXiv:2501.00001v1 (preprint)", text)
        self.assertIn("unrefereed public claim", text)
        self.assertNotIn("B. Author", text)

    def test_register_validates_and_every_preprint_mention_is_mapped(self):
        sources = portal.external.load_register()
        self.assertEqual(portal.external.validate(sources), [])
        keys = {s["key"] for s in sources}
        results, _ = portal.load_registry()
        for r in results:
            for k in r.get("input_sources", []):
                self.assertIn(k, keys, r["id"])
            text = " ".join(r["inputs"] if isinstance(r.get("inputs"), list) else [r.get("inputs", "")])
            if portal.PREPRINT_RE.search(text):
                self.assertIn("input_sources", r, r["id"])

    def test_validate_rejects_published_without_reference(self):
        bad = [{"key": "x", "authors": "A", "title": "T", "identifier": "arXiv:1", "kind": "arxiv",
                "review_status": "published", "checked": "2026-12-17"}]
        self.assertTrue(any("published_ref or doi" in e for e in portal.external.validate(bad)))
        bad[0]["review_status"] = "refereed"
        self.assertTrue(any("review_status" in e for e in portal.external.validate(bad)))


class IndexFieldTests(unittest.TestCase):
    @staticmethod
    def result(rid, **kw):
        base = {"id": rid, "_file": f"docs/registry/{rid[:2]}.toml", "group": "addition", "quantifiers": []}
        base.update(kw)
        return base

    def errors(self, results):
        errors = []
        portal.check_index_fields(results, errors)
        return [e for e in errors if "has no results" not in e]

    def test_registry_is_clean(self):
        results, _ = portal.load_registry()
        errors = []
        portal.check_index_fields(results, errors)
        self.assertEqual(errors, [])
        ids = {r["id"] for r in results}
        errors = []
        portal.check_phases(ids, errors)
        self.assertEqual(errors, [])

    def test_rejects_bad_group_and_tags(self):
        self.assertTrue(any("not a key" in e for e in self.errors([self.result("GF-01", group="nowhere")])))
        self.assertTrue(any("distinct tags" in e for e in self.errors([self.result("GF-01", quantifiers=["soon"])])))
        self.assertTrue(any("in the order" in e for e in
                            self.errors([self.result("GF-01", quantifiers=["limit-law", "eventually"])])))
        r = self.result("GF-01")
        del r["quantifiers"]
        self.assertTrue(any("missing quantifiers" in e for e in self.errors([r])))

    def test_one_relation_per_pair_and_no_cycles(self):
        a = self.result("GF-01", improves=["GF-02"])
        b = self.result("GF-02", depends_on=["GF-01"])
        self.assertTrue(any("typed twice" in e for e in self.errors([a, b])))
        b = self.result("GF-02", related=["GF-01"])
        self.assertTrue(any("also has a typed relation" in e for e in self.errors([a, b])))
        c = self.result("GF-03", improves=["GF-01"])
        b = self.result("GF-02", improves=["GF-03"])
        self.assertTrue(any("cycle" in e for e in self.errors([a, b, c])))
        self.assertEqual(self.errors([a, self.result("GF-02"), self.result("GF-03", improves=["GF-02"])]), [])

    def test_inverse_labels_in_result_index(self):
        inv = portal.inverse_relations([self.result("GF-02", improves=["GF-01"]),
                                        self.result("GF-03", formalizes=["GF-01"])])
        self.assertEqual(inv["GF-01"]["improves"], ["GF-02"])
        self.assertEqual(inv["GF-01"]["formalizes"], ["GF-03"])
        text = (portal.ROOT / "docs/results.md").read_text(encoding="utf-8")
        self.assertIn("- **Improved by:** [GF-542](#gf-542) · [GF-548](#gf-548)", text)

    def test_every_result_has_one_phase(self):
        phases = portal.load_phases()
        listed = [rid for p in phases for rid in p["results"]]
        results, _ = portal.load_registry()
        self.assertEqual(sorted(listed), sorted(r["id"] for r in results))


class ReferencePageTests(unittest.TestCase):
    def test_phase_cards_only_where_no_entry_file(self):
        phases = portal.load_phases()
        cards = portal.card_folders(phases)
        self.assertTrue(cards)
        for folder in cards:
            self.assertFalse((portal.ROOT / folder / "Results.md").exists(), folder)
        # A hand-written README is never replaced.
        self.assertNotIn("notes/phase70", cards)
        self.assertNotIn("notes/phase77", cards)

    def test_constant_and_barrier_pages(self):
        results, _ = portal.load_registry()
        files = portal.build_constants(results)
        self.assertEqual(len([f for f in files if f.startswith("docs/constants/")]), 50)
        text = portal.build_barriers(results)
        ids = re.findall(r'<a id="(ba-[0-9]+)"></a>', text)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertGreaterEqual(len(ids), 309)
        self.assertIn("does not settle the property", text)

    def test_state_page_lists_each_result_once_leading_first(self):
        results, _ = portal.load_registry()
        groups, phases = portal.load_groups(), portal.load_phases()
        text = portal.build_state(results, groups, phases)
        listed = re.findall(r"^(?:### |\s*- (?:improves: )?\[)([A-Z]{2}-[0-9]+)", text, re.M)
        self.assertEqual(sorted(listed), sorted(r["id"] for r in results))
        for g in groups:
            items = [r for r in results if r["group"] == g["key"]]
            order = [r["id"] for r, depth in portal.lineage_order(items, results, g.get("leading", []))
                     if depth == 0]
            roots = [x for x in g.get("leading", []) if x in order]
            self.assertEqual(order[:len(roots)], roots, g["key"])

    def test_leading_results_belong_to_their_group(self):
        results, _ = portal.load_registry()
        groups = copy.deepcopy(portal.load_groups())
        other = next(r["id"] for r in results if r["group"] != groups[0]["key"])
        groups[0]["leading"] = list(groups[0].get("leading", [])) + [other, "ZZ-999"]
        errors = []
        portal.check_group_leading(results, errors, groups)
        self.assertTrue(any(other in e and "in group" in e for e in errors), errors)
        self.assertTrue(any("ZZ-999" in e and "not a registered result" in e for e in errors), errors)
        clean = []
        portal.check_group_leading(results, clean)
        self.assertEqual(clean, [])

    def test_manuscript_directories_chain_versions(self):
        dirs = portal.manuscript_dirs()
        self.assertEqual(dirs["candidate-l-divisibility-chain-v2"]["supersedes"], "candidate-l-reciprocal-fermat-v1")
        self.assertEqual(dirs["candidate-q-additive-bases-v2"]["supersedes"], "candidate-q-additive-bases-v1")
        self.assertEqual(dirs["01-stoneham-polynomials-v2"]["supersedes"], "01-stoneham-polynomials")
        self.assertEqual(dirs["candidate-h-positive-partitions-v2"]["supersedes"], "candidate-h-positive-partitions-v1")
        self.assertEqual(dirs["01-stoneham-polynomials"]["version"], "1.1")
        self.assertTrue(all(m["title"] for m in dirs.values()))
        text = portal.build_manuscript_directories()
        for name in dirs:  # every directory appears exactly once
            self.assertEqual(text.count(f"[{name}]({name})"), 1, name)

    def test_superseded_directories_point_to_newest(self):
        dirs = portal.manuscript_dirs()
        newest = portal.newest_versions(dirs)
        self.assertEqual(newest["candidate-p-quadratic-binary-digits-v1"], "candidate-p-quadratic-binary-digits-v7")
        self.assertEqual(newest["01-stoneham-polynomials"], "01-stoneham-polynomials-v3")
        files = portal.build_superseded_notices()
        self.assertEqual(set(files), {f"papers/{d}/README.md" for d in newest})
        for d, top in newest.items():
            self.assertIn(f"[{top}](../{top})", files[f"papers/{d}/README.md"])
        # A hand-written README keeps its text below the notice.
        own = files["papers/candidate-p-quadratic-binary-digits-v6/README.md"]
        self.assertTrue(own.startswith("<!-- BEGIN SUPERSEDED -->"))
        self.assertIn("# Binary and all-radix digit counts of quadratic irrationals, version 6", own)

    def test_scripts_index_lists_every_script(self):
        text = portal.build_scripts_index()
        for p in (portal.ROOT / "scripts").iterdir():
            if p.name in ("__pycache__", "README.md") or p.name.startswith("."):
                continue
            name = p.name + ("/" if p.is_dir() else "")
            self.assertEqual(text.count(f"[{name}]({name})"), 1, name)

    def test_open_problems_block_in_research_directions(self):
        text = (portal.ROOT / "docs/research-directions.md").read_text(encoding="utf-8")
        self.assertIn("<!-- BEGIN OPEN PROBLEMS -->", text)
        block = portal.build_open_problems_block()
        self.assertIn(block.strip()[:200], text)


def paper(**kw):
    base = {"number": "I", "dir": "papers/01-x", "title": "T", "families": ["ST"], "principal": ["ST-01"],
            "status": "internally reviewed", "abstract": "A"}
    base.update(kw)
    return base


class ManuscriptTests(unittest.TestCase):
    def test_current_and_superseded(self):
        old = paper(release=portal.RELEASED_TAG)
        new = paper(dir="papers/01-x-v2", version="2.0", release=portal.CANDIDATE_TAG, supersedes="papers/01-x",
                    status="draft", summary="s", abstract="")
        out = portal.enrich_papers([old, new], root=pathlib.Path(tempfile.gettempdir()) / "no-such-root")
        self.assertFalse(out[0]["current"])
        self.assertEqual(out[0]["superseded_by"], "papers/01-x-v2")
        self.assertTrue(out[1]["current"])
        self.assertEqual(out[0]["layout"], "released")
        self.assertEqual(out[1]["layout"], "wave2")
        self.assertEqual(out[1]["abstract"], "s")
        self.assertTrue(out[1]["provisional"])
        self.assertEqual(out[0]["version"], "1.1")

    def test_metadata_overrides_registry(self):
        with tempfile.TemporaryDirectory() as d:
            root = pathlib.Path(d)
            (root / "papers/01-x-v2").mkdir(parents=True)
            (root / "papers/01-x-v2/metadata.toml").write_text(
                'title = "Meta Title"\nabstract = "Meta abstract."\nregistry_ids = ["ST-11"]\n',
                encoding="utf-8")
            new = paper(dir="papers/01-x-v2", version="2.0", release=portal.CANDIDATE_TAG, results=["ST-01"])
            (out,) = portal.enrich_papers([new], root=root)
        self.assertEqual(out["title"], "Meta Title")
        self.assertEqual(out["abstract"], "Meta abstract.")
        self.assertEqual(out["results"], ["ST-11"])
        self.assertFalse(out["provisional"])

    def test_paper_of_prefers_current_and_explicit_results(self):
        old = paper(release=portal.RELEASED_TAG)
        new = paper(dir="papers/01-x-v2", number="I", version="2.0", release=portal.CANDIDATE_TAG,
                    supersedes="papers/01-x")
        other = paper(dir="papers/06-y", number="VI", families=[], results=["ST-07"], release=portal.CANDIDATE_TAG)
        papers = portal.enrich_papers([old, new, other], root=pathlib.Path(tempfile.gettempdir()) / "none")
        self.assertEqual(portal.paper_of("ST-01", papers)["dir"], "papers/01-x-v2")
        self.assertEqual(portal.paper_of("ST-07", papers)["dir"], "papers/06-y")
        self.assertIsNone(portal.paper_of("CC-01", papers))

    def test_roman_order(self):
        order = ["IV", "II", "IX", "VIII", "I", "VI"]
        self.assertEqual(sorted(order, key=portal.roman_value), ["I", "II", "IV", "VI", "VIII", "IX"])

    def test_papers_block_has_current_and_superseded_tables(self):
        old = paper(release=portal.RELEASED_TAG, version="1.1")
        new = paper(dir="papers/01-x-v2", version="2.0", release=portal.CANDIDATE_TAG, supersedes="papers/01-x",
                    status="draft")
        papers = portal.enrich_papers([old, new], root=pathlib.Path(tempfile.gettempdir()) / "none")
        block = portal.build_papers_block(papers)
        self.assertIn("| I | **T** | 2.0 |", block)
        self.assertIn("Superseded manuscript", block)
        self.assertIn("papers/01-x-v2/VERIFICATION.md", block)
        self.assertIn("papers/01-x/REVIEW.md", block)

    def test_registry_papers_are_consistent(self):
        _, papers = portal.load_registry()
        dirs = {p["dir"] for p in papers}
        for p in papers:
            if p["supersedes"]:
                self.assertIn(p["supersedes"], dirs)
        current = [p for p in papers if p["current"]]
        self.assertEqual(len({p["number"] for p in current}), len(current))


class MetadataTests(unittest.TestCase):
    META = {"id": "06-x", "title": "T", "authors": ["Christopher Anderson"], "affiliation": "Independent Researcher",
            "short_title": "T", "version": "1.0", "status": "preprint draft",
            "abstract": "An abstract.", "keywords": ["normal numbers"], "msc_primary": "11K16",
            "msc_secondary": ["11A63", "37A45"], "supersedes": "", "lean_commit": portal.WAVE2_LEAN_COMMIT,
            "registry_ids": ["CC-48"]}

    def check(self, **kw):
        meta = copy.deepcopy(self.META)
        meta.update(kw)
        p = {"version": "1.0", "supersedes": ""}
        return portal.validate_metadata(meta, p, {"CC-48", "ST-01"})

    def test_valid(self):
        self.assertEqual(self.check(), [])

    def test_missing_key(self):
        meta = dict(self.META)
        del meta["keywords"]
        self.assertEqual(portal.validate_metadata(meta, {"version": "1.0", "supersedes": ""}, set()),
                         ["missing key keywords"])

    def test_detects_problems(self):
        self.assertTrue(any("MSC" in e for e in self.check(msc_primary="11K")))
        self.assertTrue(any("status" in e for e in self.check(status="draft")))
        self.assertEqual(self.check(status="research note"), [])
        self.assertTrue(any("lean_commit" in e for e in self.check(lean_commit="abc")))
        self.assertTrue(any("unknown registry" in e for e in self.check(registry_ids=["ST-99"])))
        self.assertTrue(any("peer-reviewed" in e for e in self.check(abstract="This is peer-reviewed.")))
        self.assertTrue(any("version" in e for e in self.check(version="2.0")))
        self.assertTrue(any("authors" in e for e in self.check(authors=["Someone Else"])))
        self.assertTrue(any("affiliation" in e for e in self.check(affiliation="University")))
        self.assertTrue(any("orcid" in e for e in self.check(orcid="0000-0000-0000-0000")))

    def test_supersedes_accepts_directory_spellings(self):
        meta = copy.deepcopy(self.META)
        meta.update(version="2.0", supersedes="papers/01-x/")
        p = {"version": "2.0", "supersedes": "papers/01-x"}
        self.assertEqual(portal.validate_metadata(meta, p, {"CC-48"}), [])
        meta["supersedes"] = "01-x"
        self.assertEqual(portal.validate_metadata(meta, p, {"CC-48"}), [])


if __name__ == "__main__":
    unittest.main()
