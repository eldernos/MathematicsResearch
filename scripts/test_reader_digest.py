"""Tests of the reader digest generator (scripts/reader_digest.py).

Synthetic records exercise every status, special characters, Unicode, TeX blocks, splitting and broken
destinations; live tests build the digest from the checkout's registry in memory, with blurbs supplied by
test overlays, and confirm that nothing in the registry or docs/ is changed."""

from __future__ import annotations

import copy
import hashlib
import html
import pathlib
import random
import re
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import reader_digest as rd  # noqa: E402

try:
    from markdown_it import MarkdownIt
except ImportError:  # optional: rendering tests are skipped without markdown-it-py
    MarkdownIt = None

ROOT = rd.ROOT


def md_renderer():
    return MarkdownIt("commonmark").enable("table")


GOOD = "Under the random permutation law, every proper union of classes of the series for log 2 is normal in every base. This says nothing about log 2 itself."

STATEMENT_TEX = """For every integer base *b* ≥ 2 and every *N* ≥ 1,

```math
\\left| \\sum_{n \\le N} e(h 2^n x) \\right| \\le C N^{1/2} (\\log N)^{3}
```

with π-dependent constant 10¹⁰⁰⁰⁰ < *C* and a long quantity 123456789012345678901234567890."""


def records():
    """Nine synthetic records covering every status, a missing blurb, Unicode, TeX and relations."""
    base = dict(topic="localized", quantifiers=[], inputs=[], input_sources=[], computation=[])
    rs = [
        dict(base, id="LS-01", title="A kernel-checked *bound*", status="lean", group="alpha",
             statement=STATEMENT_TEX, scope="Only base 2.", lean=["NC.Mod.thm_one"],
             proof=["notes/p1/README.md", "notes/p1/Proof.md#main-step"], blurb=GOOD),
        dict(base, id="LS-02", title="Paper proof with π and x²", status="paper", group="alpha",
             statement="The sum Σ 1/n² = π²/6 is used.", scope="Classical.", proof=["notes/p1/README.md"],
             blurb="The number π²/6 & friends appear; brackets [x] a < b > c | z_n * stay literal here, in base 10.",
             improves=["LS-01"]),
        dict(base, id="LS-26", title="A finite certificate", status="computation", group="beta",
             statement="For all n ≤ 10⁶ the count is 7.", scope="Finite range only.", proof=["notes/p2/README.md"],
             computation=["notes/p2/check.py", "lake env lean notes/p2/Check.lean"],
             blurb="An exact computation shows the count is 7 for every n up to one million, and nothing beyond."),
        dict(base, id="GF-101", title="Pending formalization", status="pending", group="beta",
             statement="Intended statement.", scope="In progress.", lean=["NC.Missing.decl"],
             proof=["notes/p2/README.md"], depends_on=["LS-26"]),  # no blurb: pending marker
        dict(base, id="GF-01", title="Withdrawn claim", status="withdrawn", group="alpha",
             statement="Withdrawn; asserted nothing.", scope="Withdrawn in phase two.", proof=["notes/p2/README.md"],
             blurb="This identifier is kept only so that it is never reused; the claim it once named was withdrawn."),
        dict(base, id="GF-02", title="Lean plus deduction", status="lean+paper", group="gamma",
             statement="A deduction.", scope="Uses a published theorem.", lean=["NC.Mod.thm_two"],
             proof=["notes/p1/README.md"], inputs=["A. Author (2020), Theorem 3."], input_sources=["src-a"],
             blurb="A kernel-checked core and a short written deduction give the frequency of each digit in base 3.",
             related=["LS-02"]),
        dict(base, id="ST-01", title="Stoneham base case", status="lean", group="gamma",
             statement="Stoneham.", scope="Construction radix.", lean=["NC.Mod.thm_one"],
             proof=["notes/p1/README.md"], specializes=["GF-02"],
             blurb="In its construction base, the Stoneham number with coprime parameter above two is normal."),
        dict(base, id="CC-75", title="Ünïcödé title — “quoted”", status="paper", group="gamma",
             statement="Statement with an inline `code [x](no.md)` span and a [link](../notes/p1/README.md#main-step).",
             scope="See [results](results.md#ls-01) and [web](https://example.org).", proof=["notes/p1/README.md"],
             blurb="A result whose title uses accents and typographic quotes, checked for safe anchors in base 7."),
        dict(base, id="SY-03", title="Synthetic", status="paper", group="alpha", statement="S.", scope="S.",
             proof=["notes/p1/README.md"], formalizes=["CC-75"],
             blurb="A synthetic expansion is shown to be normal in base 2 under the stated translation hypothesis."),
    ]
    return rs


GROUPS = [
    {"key": "alpha", "number": 1, "title": "Alpha subject", "summary": "First subject.", "leading": ["LS-02"]},
    {"key": "beta", "number": 2, "title": "Beta | subject", "summary": "Second subject with a | bar."},
    {"key": "gamma", "number": 3, "title": "Gamma subject", "summary": "Third."},
]
PHASES = [
    {"key": "phase-1", "title": "Phase 1", "headline": "First *phase* headline.",
     "results": ["LS-01", "LS-02", "GF-01", "ST-01"]},
    {"key": "phase-2", "title": "Phase 2", "headline": "Second.", "results": ["LS-26", "GF-101", "GF-02"]},
    {"key": "phase-3", "title": "Phase 3", "headline": "Nothing registered.", "results": []},
    {"key": "phase-4", "title": "Phase 4", "headline": "Last.", "results": ["CC-75", "SY-03"]},
]
MANIFEST = {"NC.Mod.thm_one": {"label": "thm_one", "file": "NormalityChecker/Mod.lean", "line": 3},
            "NC.Mod.thm_two": {"label": "thm_two", "file": "NormalityChecker/Mod.lean", "line": 5}}
BENCH = [{"id": "BC-09", "name": "ln 2", "registry_ids": ["LS-01", "LS-26"], "path": "docs/constants/bc-09.md"},
         {"id": "BF-06", "name": "Localized logarithms", "registry_ids": ["LS-01"],
          "path": "docs/benchmarks/progress.md#arithmetic-families-bf-01-"}]


def kwargs():
    return dict(resolve=MANIFEST.get,
                provisional=lambda r: "This result rests on a preprint." if "src-a" in r.get("input_sources", []) else "",
                paper_of=lambda rid: {"number": "II", "title": "Paper two", "dir": "papers/02", "status": "draft"}
                if rid.startswith("LS") else None,
                benchmarks=BENCH)


class FakeRoot:
    """A temporary checkout holding the files the synthetic records link to."""

    def __init__(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self.tmp.name)
        files = {
            "notes/p1/README.md": "# P1\n\n## Main step\n",
            "notes/p1/Proof.md": "# Proof\n\n## Main step\n\nText.\n",
            "notes/p2/README.md": "# P2\n",
            "notes/p2/check.py": "print(7)\n",
            "NormalityChecker/Mod.lean": "a\nb\ntheorem thm_one\nc\ntheorem thm_two\n",
            "docs/results.md": "# R\n\n" + "".join(f'<a id="{r["id"].lower()}"></a>\n' for r in records()),
            "docs/external-inputs.md": "# E\n",
            "docs/constants/bc-09.md": "# ln 2\n",
            "docs/benchmarks/progress.md": "# P\n\n## Arithmetic families (`BF-01` …)\n",
        }
        for rel, text in files.items():
            p = self.root / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8")
        (self.root / "papers/02").mkdir(parents=True)

    def close(self):
        self.tmp.cleanup()


class Synthetic(unittest.TestCase):
    def setUp(self):
        self.fake = FakeRoot()
        self.addCleanup(self.fake.close)
        self.files = rd.build_digest(records(), GROUPS, PHASES, **kwargs())

    def check(self, files=None, results=None, **kw):
        return rd.check_digest(self.files if files is None else files, records() if results is None else results,
                               GROUPS, PHASES, root=self.fake.root, **kw)

    def test_clean_build_passes_every_check(self):
        self.assertEqual(self.check(), [])

    def test_paths_and_permanent_id_pages(self):
        self.assertIn("docs/digest/README.md", self.files)
        self.assertIn("docs/digest/phases.md", self.files)
        for key in ("alpha", "beta", "gamma"):
            self.assertIn(f"docs/digest/subjects/{key}.md", self.files)
        self.assertEqual(rd.id_page("LS-45"), "docs/digest/id/ls-26-50.md")
        self.assertEqual(rd.id_page("ST-01"), "docs/digest/id/st-01-25.md")
        self.assertEqual(rd.id_page("GF-101"), "docs/digest/id/gf-101-125.md")
        self.assertEqual(rd.id_page("GF-100"), "docs/digest/id/gf-76-100.md")
        self.assertEqual(rd.id_page("GF-1000"), "docs/digest/id/gf-976-1000.md")
        with self.assertRaises(ValueError):
            rd.id_page("XX-01")
        self.assertTrue(all(p.startswith("docs/digest/") for p in self.files))

    def test_stable_and_order_independent(self):
        again = rd.build_digest(records(), GROUPS, PHASES, **kwargs())
        self.assertEqual(again, self.files)
        shuffled = records()
        random.Random(5).shuffle(shuffled)
        groups = list(reversed(GROUPS))
        self.assertEqual(rd.build_digest(shuffled, groups, PHASES, **kwargs()), self.files)

    def test_does_not_mutate_inputs(self):
        rs, gs, ps = records(), copy.deepcopy(GROUPS), copy.deepcopy(PHASES)
        snapshot = copy.deepcopy((rs, gs, ps))
        rd.build_digest(rs, gs, ps, **kwargs())
        self.assertEqual((rs, gs, ps), snapshot)

    def test_each_identifier_once_per_view(self):
        cov = rd.coverage(self.files)
        ids = {r["id"] for r in records()}
        for view in ("id", "subject", "phase"):
            self.assertEqual(set(cov[view]), ids, view)
            self.assertTrue(all(len(v) == 1 for v in cov[view].values()), view)

    def test_full_entry_content(self):
        page = self.files["docs/digest/id/ls-01-25.md"]
        self.assertIn(STATEMENT_TEX.strip(), page)                      # statement verbatim, TeX fence intact
        self.assertIn("**Scope.** Only base 2.", page)
        self.assertIn("[`thm_one`](../../../NormalityChecker/Mod.lean#L3)", page)
        self.assertIn("`NC.Mod.thm_one`", page)
        self.assertIn("[p1/Proof.md § main step](../../../notes/p1/Proof.md#main-step)", page)
        self.assertIn("**Improved by:** [LS-02](ls-01-25.md#ls-02)", page)
        self.assertIn("**Benchmarks:** [BC-09 ln 2](../../constants/bc-09.md)", page)
        self.assertIn("[docs/results.md#ls-01](../../results.md#ls-01)", page)
        self.assertIn("**Paper:** [II. Paper two](../../../papers/02) (draft)", page)
        self.assertIn("**Phase:** [Phase 1](../phases.md#phase-1)", page)
        gf = self.files["docs/digest/id/gf-01-25.md"]
        self.assertIn("**Provisional:** This result rests on a preprint.", gf)
        self.assertIn("**Evidence:** Withdrawn", gf)
        self.assertIn("**Has special case:** [ST-01](../id/st-01-25.md#st-01)".replace("../id/", ""), gf)
        pend = self.files["docs/digest/id/gf-101-125.md"]
        self.assertIn(rd.PENDING_BLURB, pend)
        self.assertIn("**Fully qualified:** `NC.Missing.decl`", pend)   # unresolved declaration still named
        self.assertNotIn("**Lean:**", pend)
        comp = self.files["docs/digest/id/ls-26-50.md"]
        self.assertIn("[p2/check.py](../../../notes/p2/check.py)", comp)
        self.assertIn("lake env lean notes/p2/Check.lean", comp)
        self.assertIn("**Evidence:** Finite certificate", comp)

    def test_registry_links_rebased(self):
        page = self.files["docs/digest/id/cc-51-75.md"]
        self.assertIn("[link](../../../notes/p1/README.md#main-step)", page)
        self.assertIn("`code [x](no.md)`", page)                         # code span untouched
        self.assertIn("[results](../../results.md#ls-01)", page)
        self.assertIn("[web](https://example.org)", page)
        self.assertEqual(rd.rebase_links("```\n[a](b.md)\n```", "docs/digest/id/x.md"), "```\n[a](b.md)\n```")

    def test_subject_order_leading_first_and_unicode_headings(self):
        alpha = self.files["docs/digest/subjects/alpha.md"]
        order = re.findall(r'<a id="([a-z]{2}-\d+)"></a>', alpha)
        self.assertEqual(order, ["ls-02", "ls-01", "sy-03", "gf-01"])  # leading LS-02 first, then id order
        gamma = self.files["docs/digest/subjects/gamma.md"]
        self.assertIn("### CC-75 · Ünïcödé title — “quoted”", gamma)
        self.assertIn("Kernel-verified 1, Lean-supported paper proof 1, Paper proof 1", gamma)

    def test_blurb_escaped_and_rendered_literally(self):
        page = self.files["docs/digest/subjects/alpha.md"]
        self.assertIn(r"\[x\] a \< b \> c \| z\_n \*", page)
        self.assertIn("&amp; friends", page)
        if MarkdownIt is None:
            self.skipTest("markdown-it-py not installed")
        rendered = md_renderer().render(page)
        text = html.unescape(re.sub(r"<[^>]+>", "", rendered))
        self.assertIn(records()[1]["blurb"], text)

    def test_landing_table_renders(self):
        page = self.files["docs/digest/README.md"]
        self.assertIn("Beta &#124; subject", page)
        if MarkdownIt is None:
            self.skipTest("markdown-it-py not installed")
        rendered = md_renderer().render(page)
        self.assertEqual(rendered.count("<table>"), 1)
        self.assertEqual(rendered.count("<tr>"), 1 + len(GROUPS))
        self.assertIn("Beta | subject", html.unescape(rendered))

    def test_math_fence_survives_rendering(self):
        if MarkdownIt is None:
            self.skipTest("markdown-it-py not installed")
        rendered = md_renderer().render(self.files["docs/digest/id/ls-01-25.md"])
        self.assertIn('<code class="language-math">', rendered)
        self.assertIn("\\sum_{n \\le N}", html.unescape(rendered))

    def test_generated_note_and_no_carriage_returns(self):
        for path, text in self.files.items():
            self.assertTrue(text.startswith(rd.GENERATED), path)
            self.assertNotIn("\r", text)
            self.assertTrue(text.endswith("\n") and not text.endswith("\n\n"), path)

    def test_missing_duplicate_and_extra_identifiers_detected(self):
        files = dict(self.files)
        path = "docs/digest/subjects/alpha.md"
        files[path] = files[path].replace('<a id="sy-03"></a>', "")
        self.assertTrue(any("SY-03: appears 0 times in the subject view" in e for e in self.check(files)))
        files = dict(self.files)
        files[path] += '\n<a id="ls-01"></a>\n'
        errs = self.check(files)
        self.assertTrue(any("LS-01: appears 2 times in the subject view" in e for e in errs))
        self.assertTrue(any("duplicate anchors ['ls-01']" in e for e in errs))
        fewer = [r for r in records() if r["id"] != "SY-03"]
        errs = self.check(results=fewer)
        self.assertTrue(any("SY-03: in the id view but not registered" in e for e in errs))
        dup = records() + [copy.deepcopy(records()[0])]
        self.assertTrue(any("LS-01: duplicate identifier" in e for e in rd.validate_records(dup, GROUPS, PHASES)[0]))

    def test_mistaken_status_and_unknown_group(self):
        rs = records()
        rs[0]["status"] = "proved"
        rs[1]["group"] = "nowhere"
        files = rd.build_digest(rs, GROUPS, PHASES, **kwargs())
        self.assertIn("docs/digest/subjects/unassigned.md", files)
        errs = rd.check_digest(files, rs, GROUPS, PHASES, root=self.fake.root)
        self.assertTrue(any("LS-01: unknown status 'proved'" in e for e in errs))
        self.assertTrue(any("LS-02: unknown subject group 'nowhere'" in e for e in errs))
        self.assertEqual([e for e in errs if "unknown" not in e], [])

    def test_phase_membership_errors(self):
        phases = copy.deepcopy(PHASES)
        phases[2]["results"] = ["LS-01", "ZZ-01"]
        phases[3]["results"] = ["CC-75"]
        errs = rd.validate_records(records(), GROUPS, phases)[0]
        self.assertIn("LS-01: listed under several phases ['phase-1', 'phase-3']", errs)
        self.assertIn("SY-03: listed under no phase", errs)
        self.assertIn("phase phase-3: unknown identifier ZZ-01", errs)
        files = rd.build_digest(records(), GROUPS, phases, **kwargs())
        self.assertIn('<a id="unplaced"></a>', files["docs/digest/phases.md"])

    def test_missing_blurb_only_strict_error(self):
        self.assertEqual(rd.validate_records(records(), GROUPS, PHASES)[1], ["GF-101"])
        self.assertNotIn("GF-101: missing blurb", self.check())
        self.assertIn("GF-101: missing blurb", self.check(strict=True))
        self.assertIn("**Coverage.** 8 of 9 results", self.files["docs/digest/README.md"])

    def test_invalid_blurb_reported(self):
        rs = records()
        rs[0]["blurb"] = "x" * 281
        errs = rd.check_digest(rd.build_digest(rs, GROUPS, PHASES, **kwargs()), rs, GROUPS, PHASES,
                               root=self.fake.root)
        self.assertTrue(any(e.startswith("LS-01: blurb 281 characters") for e in errs))

    def test_broken_destinations_detected(self):
        files = dict(self.files)
        path = "docs/digest/subjects/beta.md"
        files[path] += ("\n[a](../id/ls-26-50.md#nope) [b](../../../notes/p9/README.md) "
                        "[c](../../../../outside.md) [d](../../../NormalityChecker/Mod.lean#L99) "
                        "[e](../../../notes/p1/Proof.md#no-such-heading) [f](../id/zz-01-25.md) "
                        "`[g](ignored-in-code.md)` [h](https://example.org/x) [i](#beta--subject)\n")
        errs = self.check(files)
        want = ["missing anchor #nope in docs/digest/id/ls-26-50.md", "missing target ../../../notes/p9/README.md",
                "link leaves the repository: ../../../../outside.md", "line anchor beyond end of file",
                "missing anchor #no-such-heading in notes/p1/Proof.md", "missing generated page ../id/zz-01-25.md"]
        for w in want:
            self.assertTrue(any(w in e for e in errs), w)
        self.assertFalse(any("ignored-in-code" in e or "example.org" in e or "#beta--subject" in e for e in errs))
        self.assertEqual(len([e for e in errs if e.startswith(path)]), len(want))

    def test_budget_and_generated_note_enforced(self):
        files = dict(self.files)
        files["docs/digest/README.md"] = files["docs/digest/README.md"].replace(rd.GENERATED, "")
        errs = self.check(files, budget=2000)
        self.assertTrue(any("missing generated-file note" in e for e in errs))
        self.assertTrue(any("above the budget of 2000" in e for e in errs))

    def test_small_budget_splits_every_view_into_linked_parts(self):
        rs = records()
        for i in range(2, 25):  # fill the LS-01..25 block
            rs.append(dict(rs[1], id=f"LS-{i + 1:02d}", improves=[], blurb=GOOD, statement="Long. " * 300))
        phases = copy.deepcopy(PHASES)
        phases[0]["results"] += [f"LS-{i + 1:02d}" for i in range(2, 25)]
        budget = 9000
        (self.fake.root / "docs/results.md").write_text(
            "# R\n\n" + "".join(f'<a id="{r["id"].lower()}"></a>\n' for r in rs), encoding="utf-8")
        files = rd.build_digest(rs, GROUPS, phases, budget=budget, **kwargs())
        errs = rd.check_digest(files, rs, GROUPS, phases, root=self.fake.root, budget=budget)
        self.assertEqual(errs, [])
        self.assertIn("docs/digest/id/ls-01-25-2.md", files)
        self.assertIn("docs/digest/subjects/alpha-2.md", files)
        self.assertIn("docs/digest/phases-2.md", files)
        self.assertTrue(all(rd.size(t) <= budget for t in files.values()))
        second = files["docs/digest/id/ls-01-25-2.md"]
        self.assertIn("[previous part](ls-01-25.md)", second)
        self.assertRegex(second, r"# LS 01–25 · .* \(part 2 of \d+\)")
        # subject cards link to the continuation part that holds the full entry
        cov = rd.coverage(files)
        for rid, pages in cov["id"].items():
            target = pages[0].rsplit("/", 1)[1] + "#" + rid.lower()
            subj = cov["subject"][rid][0]
            self.assertIn(f"(../id/{target})", files[subj], rid)
        self.assertEqual(rd.build_digest(rs, GROUPS, phases, budget=budget, **kwargs()), files)

    def test_oversized_single_entry_reported(self):
        rs = records()
        rs[0]["statement"] = "Huge. " * 3000
        files = rd.build_digest(rs, GROUPS, PHASES, budget=8000, **kwargs())
        errs = rd.check_digest(files, rs, GROUPS, PHASES, root=self.fake.root, budget=8000)
        self.assertTrue(any("docs/digest/id/ls-01-25" in e and "above the budget" in e for e in errs))

    def test_stale_pages_on_disk(self):
        root = self.fake.root
        for path, text in self.files.items():
            p = root / path
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8")
        self.assertEqual(self.check(on_disk=True), [])
        orphan = root / "docs/digest/subjects/alpha-2.md"
        orphan.write_text(rd.GENERATED + "# old\n", encoding="utf-8")
        hand = root / "docs/digest/notes.md"
        hand.write_text("# hand-written\n", encoding="utf-8")
        (root / "docs/digest/phases.md").write_text(rd.GENERATED + "# edited\n", encoding="utf-8")
        errs = self.check(on_disk=True)
        self.assertTrue(any("docs/digest/subjects/alpha-2.md: stale generated page" in e for e in errs))
        self.assertTrue(any("docs/digest/phases.md is stale" in e for e in errs))
        self.assertEqual(rd.remove_stale(self.files, root), ["docs/digest/subjects/alpha-2.md"])
        self.assertFalse(orphan.exists())
        self.assertTrue(hand.exists())  # never deletes a page without the generated note


class Blurbs(unittest.TestCase):
    def problems(self, text, title=None):
        return rd.validate_blurb(text, title)

    def test_good(self):
        self.assertEqual(self.problems(GOOD), [])
        self.assertEqual(self.problems("The digits of e.g. this constant, i.e. its base-10 expansion, have frequency 0.1 each."), [])

    def test_length_counts_code_points(self):
        ok = "π" * 279 + "."
        self.assertEqual(rd.validate_blurb(ok), [])
        self.assertIn("281 characters, more than 280", self.problems("π" * 280 + "."))
        self.assertIn("6 characters, fewer than 40", self.problems("Short."))

    def test_contract_violations(self):
        cases = {
            "One. Two sentences here are fine in general. Three is too many for a blurb, though.": "3 sentences",
            "A result about the digits of the constant that stops in the middle of…": "ellipsis",
            "A result about the digits of the constant without an ending mark": "does not end",
            "The sum $\\sum 1/n^2$ converges to a constant whose digits are studied here.": "TeX",
            "A result about **bold** digits of the constant in base ten, stated loudly.": "markup",
            "See [here](x.md) for the digits of the constant in base ten, stated loudly.": "markup",
            "A result <b>about</b> the digits of the constant in base ten, stated loudly.": "markup",
            "This sharpens LS-40 for the digits of the constant in base ten as stated.": "project code",
            "This sharpens BA-337 for the digits of the constant in base ten as stated.": "project code",
            "An AI model solved the open problem of the normality of the constant in base ten.": "model or agent",
            " Leading space before a result about the digits of the constant in base ten.": "whitespace",
            "Two lines\nabout the digits of the constant in base ten, which is not allowed.": "line break",
            "Cafe\u0301 constants have digits with a frequency that is studied in base ten.": "NFC",
        }
        for text, want in cases.items():
            self.assertTrue(any(want in p for p in self.problems(text)), (text, self.problems(text)))
        self.assertIn("blurb must be a string, not int", self.problems(5))
        self.assertTrue(any("repeats the title" in p for p in
                            self.problems("A kernel-checked bound on the digits of the constant.",
                                          "A kernel-checked bound on the digits of the constant")))

    def test_sentence_count(self):
        self.assertEqual(rd.sentence_count("A is 3.14 in value. B follows."), 2)
        self.assertEqual(rd.sentence_count("Compare cf. the earlier bound, resp. the later one."), 1)
        self.assertEqual(rd.sentence_count("It is general. So is this."), 2)  # "al." only as a word
        self.assertEqual(rd.sentence_count("It holds (see the proof.) Then more."), 2)


class Overlay(unittest.TestCase):
    def test_overlay_copies_and_rejects_unknown(self):
        rs = records()
        out = rd.apply_overlay(rs, {"GF-101": "A pending formalization of a statement about digits in base 3."})
        self.assertNotIn("blurb", rs[3])
        self.assertEqual(out[3]["blurb"], "A pending formalization of a statement about digits in base 3.")
        with self.assertRaises(rd.DigestError):
            rd.apply_overlay(rs, {"ZZ-01": "x"})

    def test_load_overlay(self):
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d) / "o.toml"
            p.write_text('[blurbs]\n"LS-01" = "Text with π."\n', encoding="utf-8")
            self.assertEqual(rd.load_overlay(p), {"LS-01": "Text with π."})
            p.write_text('[blurbs]\n"LS-01" = 3\n', encoding="utf-8")
            with self.assertRaises(rd.DigestError):
                rd.load_overlay(p)


class PortalConsistency(unittest.TestCase):
    """The digest keeps its own copies of a few portal constants so that portal can import it."""

    @classmethod
    def setUpClass(cls):
        import portal
        cls.portal = portal

    def test_families_and_identifiers(self):
        self.assertEqual(list(rd.FAMILIES), list(self.portal.FAMILIES))
        self.assertEqual(rd.FAMILIES, {k: v[0] for k, v in self.portal.FAMILIES.items()})
        for rid in ("ST-01", "GF-615", "LS-100", "XX-01", "LS-1", "LS-001"):
            self.assertEqual(bool(rd.ID_RE.fullmatch(rid)), bool(self.portal.ID_RE.fullmatch(rid)), rid)

    def test_evidence_labels_and_statuses(self):
        for k, v in self.portal.EVIDENCE_LABEL.items():
            self.assertEqual(rd.EVIDENCE[k], v)
        self.assertEqual(set(rd.EVIDENCE), set(self.portal.STATUS))
        self.assertEqual(rd.EVIDENCE["pending"], self.portal.STATUS["pending"])

    def test_slug_and_anchor_rules_match(self):
        for h in ("LS-45 · Simultaneous *absolute* normality", "Arithmetic families (`BF-01` …)",
                  "Euler’s product, its cube", "π, log 2 and [link](x.md)", "Ünïcödé — “quoted”"):
            self.assertEqual(rd.slug(h), self.portal.slug(h), h)
        text = "# A\n\n## A\n\n```\n# not a heading\n```\n<a id=\"LS-01\"></a>\n"
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d) / "x.md"
            p.write_text(text, encoding="utf-8")
            self.assertEqual(rd.anchors_in(text)[0], self.portal.anchors_of(p))


def tree_digest(paths):
    h = hashlib.sha256()
    for p in paths:
        for f in sorted(p.rglob("*")) if p.is_dir() else [p]:
            if f.is_file():
                h.update(f.relative_to(ROOT).as_posix().encode() + b"\0" + f.read_bytes())
    return h.hexdigest()


class Live(unittest.TestCase):
    """The checkout's registry, built in memory. Blurbs come from test overlays; the registry is untouched."""

    @classmethod
    def setUpClass(cls):
        cls.watched = [ROOT / "docs/registry", ROOT / "docs/results.md", ROOT / "docs/data"]
        cls.before = tree_digest(cls.watched)
        cls.results, cls.groups, cls.phases, cls.kwargs = rd.live_inputs()
        cls.files = rd.build_digest(cls.results, cls.groups, cls.phases, **cls.kwargs)

    def test_cli_overlay_obeys_schema(self):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "bad.toml"
            path.write_text('[blurbs]\nLS-01 = "This  summary has a doubled space."\n', encoding="utf-8")
            run = subprocess.run([sys.executable, "-B", str(ROOT / "scripts/reader_digest.py"),
                                  "check", "--overlay", str(path)], capture_output=True, text=True)
            self.assertEqual(run.returncode, 1, run.stderr)
            self.assertIn("LS-01: [whitespace]", run.stderr)

    def test_live_digest_checks_clean(self):
        errs = rd.check_digest(self.files, self.results, self.groups, self.phases, root=ROOT)
        self.assertEqual(errs, [])
        s = rd.summary(self.files, self.results)
        self.assertLessEqual(s["max_bytes"], rd.PART_BUDGET)
        self.assertEqual(s["results"], len({r["id"] for r in self.results}))

    def test_live_coverage_matches_registry(self):
        ids = {r["id"] for r in self.results}
        cov = rd.coverage(self.files)
        for view in ("id", "subject", "phase"):
            self.assertEqual(set(cov[view]), ids, view)
        self.assertIn("docs/digest/id/ls-26-50.md", self.files)
        self.assertIn('<a id="ls-45"></a>', self.files["docs/digest/id/ls-26-50.md"])

    def test_live_with_maximal_blurbs(self):
        """Every record with a 280-character blurb full of characters that need escaping."""
        stem = ("For every base b ≥ 2 the sum of 2/(m·3ᵐ) over one class & its twin [x] | z_n * is normal "
                "almost surely, with constants near 10¹⁰⁰ and π²/6, and nothing is said about log 2 itself; ")
        text = (stem * 3)[:279].rstrip() + "."
        self.assertEqual(rd.validate_blurb(text), [])
        rs = rd.apply_overlay(self.results, {r["id"]: text for r in self.results})
        files = rd.build_digest(rs, self.groups, self.phases, **self.kwargs)
        errs = rd.check_digest(files, rs, self.groups, self.phases, root=ROOT, strict=True)
        self.assertEqual(errs, [])
        self.assertLessEqual(max(rd.size(t) for t in files.values()), rd.PART_BUDGET)
        self.assertEqual(rd.build_digest(rs, self.groups, self.phases, **self.kwargs), files)

    def test_live_second_generation_identical(self):
        again = rd.build_digest(*rd.live_inputs()[:3], **self.kwargs)
        self.assertEqual(again, self.files)

    def test_live_pages_render(self):
        if MarkdownIt is None:
            self.skipTest("markdown-it-py not installed")
        md = md_renderer()
        rendered = md.render(self.files["docs/digest/README.md"])
        self.assertEqual(rendered.count("<tr>"), 1 + len(self.groups))
        for path, text in self.files.items():
            out = md.render(text)
            self.assertNotIn("<p>&lt;a id=", out, path)  # explicit anchors stay HTML, not escaped text

    def test_live_mentions_only_registered_identifiers(self):
        """portal.check_id_mentions rejects any identifier-shaped text that is not registered."""
        import portal
        ids = {r["id"] for r in self.results}
        for path, text in self.files.items():
            unknown = {m.group(0) for m in portal.ID_RE.finditer(text)} - ids
            self.assertEqual(unknown, set(), path)

    def test_cli_refuses_output_inside_repository(self):
        r = subprocess.run([sys.executable, str(ROOT / "scripts/reader_digest.py"), "build", "--out",
                            str(ROOT / "docs/digest-preview")], capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(r.returncode, 2)
        self.assertFalse((ROOT / "docs/digest-preview").exists())

    @classmethod
    def tearDownClass(cls):
        assert tree_digest(cls.watched) == cls.before, "the registry or docs/data changed during the tests"


if __name__ == "__main__":
    unittest.main()
