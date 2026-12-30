#!/usr/bin/env python3
"""Tests of scripts/reader_schema.py: the `blurb` rules, the coverage ledger, keyed import and unchanged records.

Every fixture is built in a temporary directory; nothing here reads a network or writes outside it."""
from __future__ import annotations

import contextlib
import hashlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import reader_schema as rs  # noqa: E402

REPO = HERE.parent
SCHEMA_DIR = REPO / "notes" / "phase86" / "Reader" / "Schema"
PILOT = SCHEMA_DIR / "pilot.json"
CONTROLS = SCHEMA_DIR / "controls.json"
BASELINE = SCHEMA_DIR / "baseline-17e08383.tsv"

GOOD = {
    "LS-01": "For every base, the sum of the reciprocals of the Fibonacci-like numbers built here is normal when no listed prime divides the base.",
    "LS-02": "Two explicit series have a binary discrepancy tending to exactly 2/3, so a nonnormal number need not reach the largest possible discrepancy of 1.",
    "LS-03": "A finite computation certifies 23 binary places of the constant at four terms; nothing is claimed beyond these depths.",
    "LS-04": "The classification of the five sums depends on an unrefereed preprint, and the conclusion holds only if that source is correct.",
    "LS-05": "This result about the circle constant was withdrawn after a gap was found in the proof of the main estimate.",
    "LS-06": "A formal proof of the base-3 estimate for the circle constant is pending; the written argument has not yet been checked in Lean.",
}


def fixture_text(eol: str = "\n", blurbs: dict[str, str] | None = None) -> str:
    """A small registry file with six records of different status; `blurbs` are inserted after the titles."""
    records = [
        ("LS-01", "Normality of the circle sums", "lean", "Let *b* = 3 and consider the circle constant. Then the sum is normal.", ""),
        ("LS-02", "Discrepancy two thirds", "paper", "Two series have discrepancy 2/3 and the largest possible value is 1.", ""),
        ("LS-03", "Certified places of the constant", "computation", "At four terms 23 binary places are certified.", ""),
        ("LS-04", "Five sums and a preprint", "paper", "The five sums are classified using an outside preprint.", 'input_sources = ["pre"]\n'),
        ("LS-05", "Withdrawn circle result", "withdrawn", "A statement about the circle constant, base 3.", ""),
        ("LS-06", "Pending formal estimate", "pending", "An estimate in base 3 for the circle constant.", ""),
    ]
    out = ["# fixture registry\n"]
    for rid, title, status, statement, extra in records:
        out.append("[[result]]\n")
        out.append(f'id = "{rid}"\n')
        out.append(f'title = "{title}"\n')
        if blurbs and rid in blurbs:
            out.append(rs.canonical_line(blurbs[rid]) + "\n")
        out.append('topic = "localized"\ngroup = "g"\nquantifiers = []\n')
        out.append(f'status = "{status}"\n')
        out.append(f"statement = '''\n{statement}\n'''\n")
        out.append('scope = "Scope of the result."\nproof = ["notes/x.md"]\n')
        out.append(extra)
        out.append("\n")
    return "".join(out).replace("\n", eol)


EXTERNAL = '[[source]]\nkey = "pre"\nauthors = "A"\ntitle = "T"\nidentifier = "arXiv:1"\nkind = "arxiv"\nreview_status = "preprint"\nchecked = "2026-12-01"\n'


class Root:
    """A temporary repository root holding a fixture registry."""

    def __init__(self, eol="\n", blurbs=None, ledger=None):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name)
        (self.path / "docs" / "registry").mkdir(parents=True)
        (self.path / "docs" / "data").mkdir(parents=True)
        self.file = self.path / "docs" / "registry" / "LS.toml"
        self.file.write_bytes(fixture_text(eol, blurbs).encode("utf-8"))
        (self.path / "docs" / "data" / "external-inputs.toml").write_text(EXTERNAL, encoding="utf-8")
        if ledger is not None:
            (self.path / "docs" / "data" / "blurb-coverage.toml").write_text(ledger, encoding="utf-8")

    def bytes(self) -> bytes:
        return self.file.read_bytes()

    def close(self):
        self.tmp.cleanup()


def codes(problems):
    return {code for code, _ in problems}


class BlurbRules(unittest.TestCase):
    ok = "A finite computation certifies binary places of a constant at four terms; nothing is claimed beyond these depths."

    def test_accepts_plain_sentences(self):
        self.assertEqual(rs.blurb_problems(self.ok), [])
        for text in GOOD.values():
            self.assertEqual(rs.blurb_problems(text), [], text)

    def test_length_counts_unicode_characters_not_bytes(self):
        base = "A sum with π in it is normal in every base. "
        text = (base + "x" * 280)[:279] + "."
        self.assertEqual(len(text), 280)
        self.assertEqual(rs.blurb_problems(text), [])  # 280 characters, more than 280 bytes
        self.assertGreater(len(text.encode("utf-8")), 280)
        self.assertIn("length", codes(rs.blurb_problems(text + "x")))  # 281
        wide = ("π" * 279) + "."
        self.assertEqual(len(wide), 280)
        self.assertNotIn("length", codes(rs.blurb_problems(wide)))

    def test_too_short(self):
        self.assertIn("short", codes(rs.blurb_problems("Normal in base 3.")))

    def test_unicode_hygiene(self):
        self.assertIn("unicode-normalization", codes(rs.blurb_problems(self.ok.replace("computation", "compute\u0301"))))
        self.assertEqual(rs.blurb_problems(self.ok.replace("computation", "comput\u00e9")), [])
        for bad in ("\u00a0", "\u200b", "\u202e", "\t", "\u2028", "\ufffd", "\u0000", "\U0001d7d8", "\U0001f600"):
            self.assertIn("character", codes(rs.blurb_problems(self.ok.replace("four", "four" + bad))), repr(bad))
        self.assertIn("character", codes(rs.blurb_problems("\u0301" + self.ok)))
        self.assertIn("whitespace", codes(rs.blurb_problems(" " + self.ok)))
        self.assertIn("whitespace", codes(rs.blurb_problems(self.ok.replace("four terms", "four  terms"))))
        self.assertIn("character", codes(rs.blurb_problems(self.ok.replace(";", ";\n"))))

    def test_not_a_string(self):
        for bad in (None, 5, ["x"], {"a": 1}, b"bytes"):
            self.assertEqual(codes(rs.blurb_problems(bad)), {"type"})
        self.assertEqual(codes(rs.blurb_problems("   ")), {"empty"})

    def test_markup_is_rejected(self):
        for mark in ("*variable*", "`code`", "$x$", "x^2", "a_b", "[link](u)", "<b>x</b>", "{x}", "a | b", "&amp;", "# head", "\\alpha", "~x~"):
            self.assertIn("markup", codes(rs.blurb_problems(self.ok.replace("four terms", mark))), mark)

    def test_project_codes_and_urls(self):
        for code in ("LS-44", "BA-337", "BC-09", "GF-545", "CC-71", "Phase 85", "Phase85", "Q79", "Phase83FieldReduction", "§6"):
            self.assertIn("project-code", codes(rs.blurb_problems(self.ok.replace("four terms", f"four terms ({code})"))), code)
        for url in ("https://example.org", "www.example.org", "doi:10.1/x", "arXiv:2612.01141"):
            self.assertIn("url", codes(rs.blurb_problems(self.ok + " " + url)), url)

    def test_inflation_model_claims_and_peer_review(self):
        for word in ("A breakthrough", "This solves the problem", "It resolves the question", "A novel result", "the first proof"):
            self.assertIn("inflation", codes(rs.blurb_problems(f"{word} shows a finite computation certifies places.")), word)
        for word in ("An AI system", "Claude", "a language model", "GPT-5", "Opus"):
            self.assertIn("model-claim", codes(rs.blurb_problems(self.ok.replace("computation", f"computation by {word}"))), word)
        self.assertIn("peer-review", codes(rs.blurb_problems(self.ok.replace("computation", "peer-reviewed computation"))))
        self.assertEqual(rs.blurb_problems(self.ok.replace("computation", "airy computation")), [])  # "ai" inside words is fine

    def test_truncation_and_sentences(self):
        self.assertIn("truncated", codes(rs.blurb_problems(self.ok[:-1] + "...")))
        self.assertIn("truncated", codes(rs.blurb_problems(self.ok[:-1])))
        self.assertIn("truncated", codes(rs.blurb_problems(self.ok[:-1] + "\u2026")))
        self.assertIn("truncated", codes(rs.blurb_problems(self.ok[0].lower() + self.ok[1:])))
        self.assertIn("truncated", codes(rs.blurb_problems("π is normal in base two for these sums here as proved.")))
        three = "A sum is normal in every base here. It has a finite proof in print. It needs a long check as well."
        self.assertIn("sentences", codes(rs.blurb_problems(three)))
        two = "A sum is normal in every base here. It has a finite proof in print and a check."
        self.assertEqual(rs.blurb_problems(two), [])
        self.assertEqual(rs.blurb_problems("The decimal 0.5 and the ratio 3/4 are normal in a certain finite sense here."), [])
        self.assertIn("tone", codes(rs.blurb_problems(self.ok[:-1] + "!")))

    def test_filler_and_copies(self):
        self.assertIn("filler", codes(rs.blurb_problems("This theorem shows that a finite computation certifies places of a constant.")))
        title = "Discrepancy two thirds of rational weights tending in the limit"
        self.assertIn("copy", codes(rs.blurb_problems(title + ".", title=title)))
        statement = "Two explicit series have a binary discrepancy tending to exactly two thirds in every base considered here and more."
        self.assertIn("copy", codes(rs.blurb_problems(statement[:100] + ".", statement=statement)))
        self.assertEqual(rs.blurb_problems(GOOD["LS-02"], title="t", statement="Two series with 2/3 and 1.", scope=""), [])

    def test_numbers_must_come_from_the_record(self):
        self.assertEqual(rs.blurb_problems(GOOD["LS-03"], statement="At 4 terms, 23 binary places.", title="t", scope=""), [])
        bad = rs.blurb_problems(GOOD["LS-03"], statement="At four terms 19 binary places.", title="t", scope="")
        self.assertEqual(codes(bad), {"number"})
        self.assertIn("23", bad[0][1])
        self.assertNotIn("number", codes(rs.blurb_problems(
            "The sum has frequency 1/3 in base 3² and is thus normal there, a finite check.", title="t",
            statement="frequency 1/3 in base 3²", scope="")))

    def test_status_rules(self):
        plain = "A formal estimate is proved here for the base-3 sums of the circle constant in the stated range."
        self.assertIn("status", codes(rs.blurb_problems(plain, status="withdrawn")))
        self.assertEqual(rs.blurb_problems(GOOD["LS-05"], status="withdrawn"), [])
        self.assertIn("status", codes(rs.blurb_problems(plain, status="pending")))
        self.assertEqual(rs.blurb_problems(GOOD["LS-06"], status="pending"), [])
        self.assertIn("status", codes(rs.blurb_problems(plain, status="computation")))
        self.assertEqual(rs.blurb_problems(GOOD["LS-03"], status="computation"), [])
        kernel = "The sum is normal in base 3, and the proof is kernel-verified in Lean for every base considered here."
        self.assertIn("status", codes(rs.blurb_problems(kernel, status="paper")))
        self.assertEqual(rs.blurb_problems(kernel, status="lean"), [])
        self.assertEqual(rs.blurb_problems(kernel, status="lean+paper"), [])
        self.assertIn("status", codes(rs.blurb_problems(kernel, status="computation")))

    def test_provisional_results_state_their_dependence(self):
        plain = "The five sums are normal in base B exactly when B is not a power of two, and have positive word frequencies."
        self.assertIn("provisional", codes(rs.blurb_problems(plain, provisional=True)))
        self.assertEqual(rs.blurb_problems(plain, provisional=False), [])
        self.assertEqual(rs.blurb_problems(GOOD["LS-04"], provisional=True), [])
        unconditional = "An unconditional classification of the five sums relies on an unrefereed preprint and holds in every base."
        self.assertIn("provisional", codes(rs.blurb_problems(unconditional, provisional=True)))


class RegistryChecks(unittest.TestCase):
    def setUp(self):
        self.roots = []

    def tearDown(self):
        for r in self.roots:
            r.close()

    def root(self, **kw):
        r = Root(**kw)
        self.roots.append(r)
        return r

    def test_fixture_without_blurbs_passes_non_strict_and_fails_strict(self):
        r = self.root()
        errors, warnings, stats = rs.check_root(r.path)
        self.assertEqual((errors, warnings, stats["blurbs"]), ([], [], 0))
        errors, _w, stats = rs.check_root(r.path, strict=True)
        self.assertEqual(stats["missing_required"], 6)
        self.assertTrue(any("missing for 6 required results: LS 1-6" in e for e in errors), errors)

    def test_fixture_with_all_blurbs_passes_strict_in_both_line_endings(self):
        for eol in ("\n", "\r\n"):
            r = self.root(eol=eol, blurbs=GOOD)
            errors, _w, stats = rs.check_root(r.path, strict=True)
            self.assertEqual(errors, [], (eol, errors))
            self.assertEqual(stats["blurbs"], 6)

    def test_ledger_requires_only_its_ranges(self):
        ledger = '[[range]]\nfamily = "LS"\nfirst = 2\nlast = 3\n'
        r = self.root(blurbs={"LS-02": GOOD["LS-02"]}, ledger=ledger)
        errors, _w, stats = rs.check_root(r.path)
        self.assertEqual(stats["required"], 2)
        self.assertEqual([e for e in errors if "missing" in e], ["blurb missing for 1 required results: LS 3"])

    def test_ledger_problems_fail_closed(self):
        for ledger in ('[[range]]\nfamily = "LS"\nfirst = 5\nlast = 9\n',          # unregistered identifiers
                       '[[range]]\nfamily = "LS"\nfirst = 3\nlast = 2\n',           # inverted
                       '[[range]]\nfamily = "XX"\nfirst = 1\nlast = 2\n',           # unknown family
                       '[[range]]\nfamily = "LS"\nfirst = 1\nlast = 3\n[[range]]\nfamily = "LS"\nfirst = 3\nlast = 4\n',  # overlap
                       '[[range]]\nfamily = "LS"\nfirst = 1\nlast = 2\nnote = "x"\n',                                      # unknown key
                       "[[range]\n"):                                                                                       # not TOML
            r = self.root(ledger=ledger)
            errors, _w, _s = rs.check_root(r.path)
            self.assertTrue(errors, ledger)

    def test_complete_ledger_requires_every_result_in_every_mode(self):
        r = self.root(blurbs={"LS-01": GOOD["LS-01"]}, ledger="complete = true\n")
        errors, _w, stats = rs.check_root(r.path)
        self.assertEqual(stats["required"], 6)
        self.assertEqual(errors, ["blurb missing for 5 required results: LS 2-6"])
        r2 = self.root(blurbs=GOOD, ledger="complete = true\n")
        self.assertEqual(rs.check_root(r2.path)[0], [])
        r3 = self.root(blurbs=GOOD, ledger='complete = "yes"\n')
        self.assertTrue(any("`complete` must be true or false" in e for e in rs.check_root(r3.path)[0]))

    def test_check_validates_blurbs_with_the_status_and_provisional_state_of_each_record(self):
        bad = dict(GOOD)
        bad["LS-04"] = "The five sums are all normal in base B exactly when B is not a power of two, as shown here."
        bad["LS-05"] = "A statement about the circle constant that is proved in base 3 for the stated range of the argument."
        r = self.root(blurbs=bad)
        errors, _w, _s = rs.check_root(r.path)
        self.assertTrue(any(e.startswith("LS-04: blurb [provisional]") for e in errors), errors)
        self.assertTrue(any(e.startswith("LS-05: blurb [status]") for e in errors), errors)
        self.assertEqual(len(errors), 2, errors)

    def test_duplicate_blurbs_across_records(self):
        bad = dict(GOOD)
        bad["LS-06"] = GOOD["LS-05"].replace("withdrawn", "withdrawn ").replace("  ", " ").upper().lower().capitalize()
        r = self.root(blurbs=bad)
        errors, _w, _s = rs.check_root(r.path)
        self.assertTrue(any("[duplicate]" in e for e in errors), errors)

    def test_duplicate_identifiers_in_registry(self):
        r = self.root(blurbs=GOOD)
        r.file.write_bytes(r.bytes() + r.bytes())
        errors, _w, _s = rs.check_root(r.path)
        self.assertTrue(any("duplicate identifier" in e for e in errors), errors)

    def test_blurb_must_follow_the_title_on_one_canonical_line(self):
        r = self.root(blurbs=GOOD)
        text = r.bytes().decode("utf-8")
        line = rs.canonical_line(GOOD["LS-01"])
        # moved below the topic line
        moved = text.replace(line + "\n", "", 1).replace('topic = "localized"\n', 'topic = "localized"\n' + line + "\n", 1)
        r.file.write_bytes(moved.encode("utf-8"))
        self.assertTrue(any("directly after `title`" in e for e in rs.check_root(r.path)[0]))
        # a unicode escape or single quotes instead of the canonical spelling
        for alt in ('blurb = \'' + GOOD["LS-01"] + '\'', 'blurb = "' + GOOD["LS-01"].replace("every", "\\u0065very") + '"'):
            r.file.write_bytes(text.replace(line, alt, 1).encode("utf-8"))
            self.assertTrue(any("canonical" in e or "[" in e for e in rs.check_root(r.path)[0]), alt)
        # two blurb lines
        r.file.write_bytes(text.replace(line, line + "\n" + line, 1).encode("utf-8"))
        self.assertTrue(rs.check_root(r.path)[0])
        # a multi-line blurb
        multi = "blurb = '''\n" + GOOD["LS-01"] + "\n'''"
        r.file.write_bytes(text.replace(line, multi, 1).encode("utf-8"))
        self.assertTrue(rs.check_root(r.path)[0])

    def test_a_statement_line_that_looks_like_a_blurb_is_not_trusted(self):
        r = self.root()
        text = r.bytes().decode("utf-8").replace("Two series have", 'blurb = "x"\nTwo series have', 1)
        r.file.write_bytes(text.encode("utf-8"))
        self.assertTrue(any("starts with `blurb`" in e for e in rs.check_root(r.path)[0]))

    def test_file_level_problems(self):
        r = self.root()
        data = r.bytes()
        r.file.write_bytes(b"\xef\xbb\xbf" + data)
        self.assertTrue(rs.check_root(r.path)[0])
        r.file.write_bytes(data + b"\r\n[[result]]\r\n")  # mixed line endings
        self.assertTrue(rs.check_root(r.path)[0])
        r.file.write_bytes(data[:-5] + b"\xff\xfe")
        self.assertTrue(rs.check_root(r.path)[0])


class Import(unittest.TestCase):
    def setUp(self):
        self.roots = []

    def tearDown(self):
        for r in self.roots:
            r.close()

    def root(self, **kw):
        r = Root(**kw)
        self.roots.append(r)
        return r

    def test_insert_touches_only_blurb_lines_in_either_line_ending(self):
        for eol in ("\n", "\r\n"):
            r = self.root(eol=eol)
            before = r.bytes()
            plan = rs.plan_import(r.path, GOOD)
            self.assertEqual(plan.counts(), {"inserted": 6})
            rs.write_plan(plan)
            after = r.bytes()
            self.assertEqual(after, fixture_text(eol, GOOD).encode("utf-8"))
            # removing exactly the six inserted lines restores the original bytes
            lines = after.decode("utf-8").split(eol)
            kept = [x for x in lines if not x.startswith("blurb = ")]
            self.assertEqual(eol.join(kept).encode("utf-8"), before)
            self.assertEqual(after.count(b"\r\n") - before.count(b"\r\n"), 6 if eol == "\r\n" else 0)
            self.assertEqual(rs.check_root(r.path, strict=True)[0], [])

    def test_blurb_line_directly_follows_title(self):
        r = self.root()
        rs.write_plan(rs.plan_import(r.path, {"LS-03": GOOD["LS-03"]}))
        lines = r.bytes().decode("utf-8").split("\n")
        k = lines.index('title = "Certified places of the constant"')
        self.assertEqual(lines[k + 1], rs.canonical_line(GOOD["LS-03"]))

    def test_second_import_is_a_no_op(self):
        r = self.root()
        rs.write_plan(rs.plan_import(r.path, GOOD))
        stamp = (r.bytes(), r.file.stat().st_mtime_ns)
        plan = rs.plan_import(r.path, GOOD)
        self.assertEqual(plan.counts(), {"unchanged": 6})
        self.assertEqual(plan.new_bytes, {})
        rs.write_plan(plan)
        self.assertEqual((r.bytes(), r.file.stat().st_mtime_ns), stamp)

    def test_replace_requires_the_flag_and_rewrites_one_line(self):
        r = self.root(blurbs=GOOD)
        new = {"LS-02": "Two explicit series have binary discrepancy tending to exactly 2/3, and others tend to 1, the largest value."}
        with self.assertRaisesRegex(rs.SchemaError, "--replace"):
            rs.plan_import(r.path, new)
        before = r.bytes()
        plan = rs.plan_import(r.path, new, replace=True)
        self.assertEqual(plan.counts(), {"replaced": 1})
        rs.write_plan(plan)
        after = r.bytes()
        self.assertEqual(len(after.splitlines()), len(before.splitlines()))
        self.assertEqual(sum(a != b for a, b in zip(after.splitlines(), before.splitlines())), 1)

    def test_rejected_patch_writes_nothing(self):
        r = self.root()
        before = r.bytes()
        bad = dict(GOOD)
        bad["LS-03"] = "Too short."
        with self.assertRaises(rs.SchemaError):
            rs.plan_import(r.path, bad)
        self.assertEqual(r.bytes(), before)
        self.assertEqual([p.name for p in r.file.parent.iterdir()], ["LS.toml"])

    def test_unknown_identifier_and_status_mismatch(self):
        r = self.root()
        with self.assertRaisesRegex(rs.SchemaError, "unknown identifiers: LS-99"):
            rs.plan_import(r.path, {"LS-99": GOOD["LS-01"]})
        with self.assertRaisesRegex(rs.SchemaError, r"LS-05: \[status\]"):
            rs.plan_import(r.path, {"LS-05": GOOD["LS-02"]})  # a live-sounding blurb for a withdrawn result
        with self.assertRaisesRegex(rs.SchemaError, r"LS-04: \[provisional\]"):
            rs.plan_import(r.path, {"LS-04": "The five sums are all normal in base B exactly when B is not a power of two, as shown here."})

    def test_duplicate_blurb_text_between_patch_entries_and_existing(self):
        r = self.root(blurbs={"LS-01": GOOD["LS-01"]})
        with self.assertRaisesRegex(rs.SchemaError, r"\[duplicate\]"):
            rs.plan_import(r.path, {"LS-02": GOOD["LS-01"]})
        r2 = self.root()
        both = {"LS-01": GOOD["LS-01"], "LS-02": GOOD["LS-01"]}
        with self.assertRaisesRegex(rs.SchemaError, r"\[duplicate\]"):
            rs.plan_import(r2.path, both)

    def test_records_and_identifiers_are_unchanged_by_import(self):
        r = self.root()
        before = rs.fingerprint_rows(r.path)
        baseline = rs.fingerprint_text(before)
        rs.write_plan(rs.plan_import(r.path, GOOD))
        self.assertEqual(rs.fingerprint_rows(r.path), before)
        self.assertEqual(rs.fingerprint_check(r.path, baseline), [])

    def test_atomic_write_leaves_no_temporary_files(self):
        r = self.root()
        rs.write_plan(rs.plan_import(r.path, GOOD))
        self.assertEqual([p.name for p in r.file.parent.iterdir()], ["LS.toml"])

    def test_cli_dry_run_and_write_and_report(self):
        r = self.root(eol="\r\n")
        patch = r.path / "patch.json"
        patch.write_text(rs.dump_patch(GOOD), encoding="utf-8", newline="\n")
        before = r.bytes()
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(rs.main(["--root", str(r.path), "import", str(patch)]), 0)
        self.assertEqual(r.bytes(), before)
        self.assertEqual(json.loads(out.getvalue())["mode"], "dry run")
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(rs.main(["--root", str(r.path), "import", str(patch), "--write", "--report", str(r.path / "rep.json")]), 0)
        self.assertNotEqual(r.bytes(), before)
        report = json.loads((r.path / "rep.json").read_text(encoding="utf-8"))
        self.assertEqual(report["actions"], {"inserted": 6})
        self.assertEqual(report["files"]["LS.toml"]["sha256_after"], hashlib.sha256(r.bytes()).hexdigest())
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(rs.main(["--root", str(r.path), "check", "--strict"]), 0)

    def batch_fixture(self):
        r = self.root(blurbs={"LS-01": GOOD["LS-01"].replace("every base", "each base")})
        second = r.file.with_name("ST.toml")
        head, tail = r.bytes().split(b"[[result]]", 2)[1:]
        r.file.write_bytes(b"[[result]]" + head)
        second.write_bytes(b"[[result]]" + tail)
        patch = r.path / "patch.json"
        patch.write_text(rs.dump_patch(GOOD), encoding="utf-8")
        return r, second, patch

    def snapshot(self, r):
        return ({p: p.read_bytes() for p in r.path.rglob("*") if p.is_file()},
                rs.export_blurbs(r.path), rs.fingerprint_rows(r.path))

    def rejected(self, r, *args):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(rs.main(["--root", str(r.path), *map(str, args)]), 1)
        return out.getvalue()

    def test_outputs_never_overwrite_inputs_or_existing_files(self):
        r, second, patch = self.batch_fixture()
        alias = r.path / "alias"
        os.link(second, alias)
        existing = r.path / "existing"
        existing.write_bytes(b"keep")
        before = self.snapshot(r)
        for dest in (second, patch, alias, existing, second.with_name("new.toml"),
                     r.path / rs.LEDGER_PATH, r.path / "missing" / "out", r.path):
            for flags in ([], ["--write"]):
                self.rejected(r, "import", patch, "--replace", "--report", dest, *flags)
            self.rejected(r, "merge", patch, "--out", dest)
            self.rejected(r, "export", "--out", dest)
            self.rejected(r, "fingerprint", "--write", dest)
            self.assertEqual(self.snapshot(r), before)

    def test_report_created_during_validation_survives_and_batch_rolls_back(self):
        r, second, patch = self.batch_fixture()
        before = self.snapshot(r)
        report = r.path / "report"

        def competing_writer(root):
            report.write_bytes(b"another writer")
            return [], [], {}

        with mock.patch.object(rs, "check_root", side_effect=competing_writer):
            self.rejected(r, "import", patch, "--replace", "--write", "--report", report)
        self.assertEqual(report.read_bytes(), b"another writer")
        report.unlink()
        self.assertEqual(self.snapshot(r), before)

    def test_stale_later_target_aborts_before_any_replacement(self):
        r, second, _ = self.batch_fixture()
        plan = rs.plan_import(r.path, GOOD, replace=True)
        second.write_bytes(second.read_bytes() + b"# later edit")
        before = self.snapshot(r)
        with mock.patch.object(os, "replace") as replace, self.assertRaisesRegex(rs.SchemaError, "stale"):
            rs.write_plan(plan)
        replace.assert_not_called()
        self.assertEqual(self.snapshot(r), before)

    def test_mixed_batch_recovers_bytes_map_and_fingerprint(self):
        r, second, patch = self.batch_fixture()
        before = self.snapshot(r)
        report = r.path / "report"
        replace = os.replace

        def fail_second(src, dst):
            if dst == second:
                raise OSError("second replacement")
            replace(src, dst)

        for fault, message in (
            (mock.patch.object(os, "fsync", side_effect=[None, None, OSError("staging")]), "staging"),
            (mock.patch.object(os, "replace", side_effect=fail_second), "second replacement"),
            (mock.patch.object(rs, "check_root", return_value=(["invalid batch"], [], {})), "invalid batch"),
            (mock.patch.object(os, "link", side_effect=OSError("publication")), "publication"),
        ):
            with fault:
                self.assertIn(message, self.rejected(r, "import", patch, "--replace", "--write", "--report", report))
            self.assertEqual(self.snapshot(r), before)

    def test_interrupt_after_rename_restores_original(self):
        r, second, _ = self.batch_fixture()
        plan = rs.plan_import(r.path, GOOD, replace=True)
        before = self.snapshot(r)
        replace = os.replace
        triggered = False

        def interrupt(src, dst):
            nonlocal triggered
            replace(src, dst)
            if not triggered:
                triggered = True
                raise KeyboardInterrupt

        with mock.patch.object(os, "replace", side_effect=interrupt), self.assertRaises(KeyboardInterrupt):
            rs.write_plan(plan)
        self.assertEqual(self.snapshot(r), before)

    def test_private_host_rejected_before_export(self):
        for name in ("Hail", "H%61il"):
            errors = rs.blurb_problems(f"All 112 arithmetic tests passed on {name}.")
            self.assertIn("private", {code for code, _ in errors})

    def test_interrupted_rollback_keeps_originals(self):
        r, second, _ = self.batch_fixture()
        plan = rs.plan_import(r.path, GOOD, replace=True)
        originals = {r.bytes(), second.read_bytes()}
        replace = os.replace
        calls = 0

        def interrupt(src, dst):
            nonlocal calls
            calls += 1
            if calls == 3:
                raise KeyboardInterrupt  # During recovery, before restoring the file.
            replace(src, dst)
            if calls == 2:
                raise KeyboardInterrupt  # After installing the second file.

        with mock.patch.object(os, "replace", side_effect=interrupt), self.assertRaises(KeyboardInterrupt):
            rs.write_plan(plan)
        self.assertEqual(calls, 3)
        self.assertEqual(originals, {p.read_bytes() for p in second.parent.glob(".reader-*")})

    def test_rollback_preserves_intervening_edit_and_restores_other_file(self):
        r, second, patch = self.batch_fixture()
        original = r.bytes()
        backup = second.read_bytes()

        def intervene(root):
            second.write_bytes(b"# concurrent edit")
            return ["invalid"], [], {}

        with mock.patch.object(rs, "check_root", side_effect=intervene):
            self.assertIn("rollback incomplete", self.rejected(r, "import", patch, "--replace", "--write"))
        self.assertEqual(r.bytes(), original)
        self.assertEqual(second.read_bytes(), b"# concurrent edit")
        self.assertIn(backup, [p.read_bytes() for p in second.parent.glob(".reader-*")])

    def test_cli_missing_merge_export(self):
        r = self.root(blurbs={"LS-02": GOOD["LS-02"]})
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(rs.main(["--root", str(r.path), "missing"]), 0)
        self.assertEqual(out.getvalue().splitlines(), ["5 of 6 results have no blurb", "LS 1 3-6"])
        a, b, c = (r.path / n for n in ("a.json", "b.json", "c.json"))
        a.write_text(rs.dump_patch({"LS-01": GOOD["LS-01"]}), encoding="utf-8")
        b.write_text(rs.dump_patch({"LS-03": GOOD["LS-03"]}), encoding="utf-8")
        with contextlib.redirect_stdout(io.StringIO()) as merged:
            self.assertEqual(rs.main(["merge", str(a), str(b), "--out", str(c)]), 0)
        self.assertIn("LS 1 3", merged.getvalue())
        self.assertEqual(json.loads(c.read_text(encoding="utf-8")), {"LS-01": GOOD["LS-01"], "LS-03": GOOD["LS-03"]})
        with contextlib.redirect_stdout(io.StringIO()) as clash:
            self.assertEqual(rs.main(["merge", str(a), str(a), "--out", str(c)]), 1)
        self.assertIn("disjoint", clash.getvalue())
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(rs.main(["--root", str(r.path), "import", str(c), "--write"]), 0)
        e = r.path / "e.json"
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(rs.main(["--root", str(r.path), "export", "--out", str(e)]), 0)
        self.assertEqual(json.loads(e.read_text(encoding="utf-8")),
                         {k: GOOD[k] for k in ("LS-01", "LS-02", "LS-03")})

    def test_cli_rejects_a_bad_patch_with_exit_code_one(self):
        r = self.root()
        patch = r.path / "patch.json"
        patch.write_text('{"LS-01": "short."}', encoding="utf-8")
        with contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(rs.main(["--root", str(r.path), "import", str(patch), "--write"]), 1)
        self.assertIn("[short]", out.getvalue())

    def test_export_round_trips_through_import(self):
        r = self.root(blurbs=GOOD)
        exported = rs.export_blurbs(r.path)
        self.assertEqual(exported, GOOD)
        r2 = self.root()
        rs.write_plan(rs.plan_import(r2.path, rs.parse_patch(rs.dump_patch(exported))))
        self.assertEqual(r2.bytes(), r.bytes())


class Patches(unittest.TestCase):
    def test_duplicate_keys_are_rejected(self):
        with self.assertRaisesRegex(rs.SchemaError, "twice"):
            rs.parse_patch('{"LS-01": "' + GOOD["LS-01"] + '", "LS-01": "' + GOOD["LS-01"] + '"}')

    def test_malformed_patches(self):
        for raw in ("", "[]", "{}", '{"LS-01": 5}', '{"ls-01": "x"}', '{"LS-001": "x"}', '{"LS-01": NaN}',
                    '{"LS-01": "x",}', '"LS-01"', '{"GF-7": "x"}', "\ufeff" + '{"LS-01": "x"}', b"{\xff}"):
            with self.assertRaises(rs.SchemaError, msg=repr(raw)):
                rs.parse_patch(raw)

    def test_patch_accepts_registered_family_prefixes_and_unicode(self):
        patch = rs.parse_patch(json.dumps({"GF-545": "π", "LS-44": "ζ(3)"}, ensure_ascii=False).encode("utf-8"))
        self.assertEqual(patch, {"GF-545": "π", "LS-44": "ζ(3)"})

    def test_merge_requires_disjoint_ranges(self):
        a, b = {"LS-01": "x", "LS-02": "y"}, {"LS-03": "z"}
        self.assertEqual(rs.merge_patches([a, b]), {"LS-01": "x", "LS-02": "y", "LS-03": "z"})
        with self.assertRaisesRegex(rs.SchemaError, "disjoint"):
            rs.merge_patches([a, {"LS-02": "y"}])

    def test_dump_is_canonical_and_ordered_by_registry_order(self):
        text = rs.dump_patch({"GF-09": "a", "LS-50": "b π", "ST-02": "c", "LS-07": "d"})
        self.assertEqual(list(json.loads(text)), ["ST-02", "LS-07", "LS-50", "GF-09"])
        self.assertIn("b π", text)
        self.assertTrue(text.endswith("}\n"))
        self.assertEqual(rs.dump_patch(rs.parse_patch(text)), text)

    def test_id_ranges(self):
        self.assertEqual(rs.id_ranges(["LS-03", "LS-01", "LS-02", "GF-100", "GF-102", "ST-01"]), "ST 1, LS 1-3, GF 100 102")


class Fingerprints(unittest.TestCase):
    def setUp(self):
        self.root = Root(blurbs=GOOD)
        self.rows = rs.fingerprint_rows(self.root.path)
        self.baseline = rs.fingerprint_text(self.rows)

    def tearDown(self):
        self.root.close()

    def edit(self, old, new):
        text = self.root.bytes().decode("utf-8")
        self.assertIn(old, text)
        self.root.file.write_bytes(text.replace(old, new, 1).encode("utf-8"))

    def test_blurb_changes_do_not_change_the_fingerprint(self):
        self.edit(GOOD["LS-02"], GOOD["LS-02"].replace("Two explicit", "Two specific"))
        self.assertEqual(rs.fingerprint_check(self.root.path, self.baseline), [])

    def test_status_statement_and_group_changes_are_detected(self):
        original = self.root.bytes()
        self.edit('status = "paper"', 'status = "lean"')  # the first paper record is LS-02
        self.assertEqual(rs.fingerprint_check(self.root.path, self.baseline),
                         ["LS-02: status changed from 'paper' to 'lean'"])
        self.root.file.write_bytes(original)
        self.edit("The five sums are classified", "The five sums are mostly classified")
        self.assertEqual(rs.fingerprint_check(self.root.path, self.baseline), ["LS-04: record changed outside its blurb"])
        self.assertEqual(rs.fingerprint_check(self.root.path, self.baseline, {"LS-04"}), [])
        self.edit('group = "g"', 'group = "h"')  # LS-01
        self.assertEqual(rs.fingerprint_check(self.root.path, self.baseline, {"LS-04"}), ["LS-01: record changed outside its blurb"])

    def test_missing_identifier_and_reordering_are_detected(self):
        text = self.root.bytes().decode("utf-8")
        blocks = text.split("[[result]]\n")
        self.root.file.write_bytes("[[result]]\n".join([blocks[0], blocks[1], blocks[3], blocks[2]] + blocks[4:]).encode("utf-8"))
        errors = rs.fingerprint_check(self.root.path, self.baseline)
        self.assertEqual(errors, ["LS-03: moved before an earlier baseline identifier"])
        self.root.file.write_bytes("[[result]]\n".join(blocks[:3] + blocks[4:]).encode("utf-8"))
        self.assertEqual(rs.fingerprint_check(self.root.path, self.baseline), ["LS-03: identifier is missing"])

    def test_new_identifiers_are_allowed(self):
        self.root.file.write_bytes(self.root.bytes() + fixture_text().replace("LS-0", "LS-1").encode("utf-8").replace(b"# fixture registry\n", b""))
        self.assertEqual(rs.fingerprint_check(self.root.path, self.baseline), [])

    def test_empty_baseline(self):
        self.assertEqual(rs.fingerprint_check(self.root.path, "# nothing\n"), ["baseline is empty or malformed"])


def current_pilot():
    # Phase 100 moved the final mixed entries in the historical pilot to paper.
    # Exercise a retained mixed result as well, keeping the original fixture intact.
    patch = rs.parse_patch(PILOT.read_bytes())
    patch["GF-199"] = rs.export_blurbs(REPO)["GF-199"]
    return patch


class Contract(unittest.TestCase):
    """The module agrees with portal.py and with the real registry of this checkout."""

    def test_constants_match_portal_and_external_inputs(self):
        import check_external_inputs as external
        import portal
        self.assertEqual(rs.FAMILIES, tuple(portal.FAMILIES))
        self.assertEqual(rs.ID_RE.pattern, portal.ID_RE.pattern.replace(r"\b", ""))
        self.assertEqual(rs.UNSETTLED, tuple(external.UNSETTLED))
        self.assertEqual(rs.MAX_CHARS, 280)

    def test_portal_check_runs_the_blurb_check(self):
        text = (HERE / "portal.py").read_text(encoding="utf-8")
        self.assertIn("reader_schema.check_root", text)

    def test_real_registry_blurbs_are_valid(self):
        errors, _warnings, stats = rs.check_root(REPO)
        self.assertEqual(errors, [])
        self.assertGreaterEqual(stats["results"], 860)

    def test_real_registry_record_layout_is_uniform(self):
        for f in rs.read_registry(REPO):
            self.assertEqual(f.problems, [], f.path.name)
            for k in range(len(f.records)):
                self.assertEqual(f.layout_problems(k), [], f.path.name)

    def test_pilot_is_a_valid_patch_for_the_real_registry(self):
        patch = rs.parse_patch(PILOT.read_bytes())
        self.assertGreaterEqual(len(patch), 20)
        for rid in ("LS-44", "LS-45", "LS-46", "LS-47", "LS-48", "LS-49", "LS-50"):
            self.assertIn(rid, patch)
        rs.plan_import(REPO, patch, replace=True)  # raises on any rule violation or unknown identifier
        self.assertEqual(rs.dump_patch(patch), PILOT.read_text(encoding="utf-8"), "pilot.json is not in canonical form")
        self.assertTrue(all(len(v) <= 280 for v in patch.values()))

    def test_pilot_covers_the_evidence_types_of_the_registry(self):
        patch = current_pilot()
        files = rs.read_registry(REPO)
        records = {rec["id"]: rec for _f, _k, rec in rs.all_records(files)}
        prov = rs.provisional_ids(REPO, rs.all_records(files))
        statuses = {records[i]["status"] for i in patch}
        self.assertEqual(statuses, {"lean", "lean+paper", "paper", "computation"})
        self.assertTrue(set(patch) & prov, "no provisional result in the pilot")
        self.assertIn("counterexamples", {records[i]["topic"] for i in patch})
        self.assertGreaterEqual(len({i[:2] for i in patch}), 5)

    def test_cli_is_identical_with_and_without_assertions(self):
        r = Root(blurbs=GOOD)
        try:
            outs = []
            for flags in ([], ["-O"]):
                p = subprocess.run([sys.executable, "-I", "-B", *flags, str(HERE / "reader_schema.py"), "--root", str(r.path),
                                    "check", "--strict"], capture_output=True, cwd=r.path, env={**os.environ, "PYTHONHASHSEED": "0"})
                outs.append((p.returncode, p.stdout, p.stderr))
            self.assertEqual(outs[0], outs[1])
            self.assertEqual(outs[0][0], 0)
            bad = r.bytes().replace(GOOD["LS-01"].encode(), b"Too short.")
            r.file.write_bytes(bad)
            outs = [subprocess.run([sys.executable, "-I", "-B", *flags, str(HERE / "reader_schema.py"), "--root", str(r.path),
                                    "check"], capture_output=True, cwd=r.path).returncode for flags in ([], ["-O"])]
            self.assertEqual(outs, [1, 1])
        finally:
            r.close()


class Controls(unittest.TestCase):
    """The recorded controls (notes/phase86/Reader/Schema/controls.json) and the pilot on a copy of the real registry."""

    def test_every_blurb_control_gives_exactly_the_recorded_codes(self):
        data = json.loads(CONTROLS.read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(data["blurb_controls"]), 40)
        accepted = rejected = 0
        for c in data["blurb_controls"]:
            got = sorted(codes(rs.blurb_problems(c["blurb"], status=c["status"], provisional=c["provisional"],
                                                 title=c["title"], statement=c["statement"], scope=c["scope"])))
            self.assertEqual(got, sorted(c["expect"]), c["name"])
            accepted += not c["expect"]
            rejected += bool(c["expect"])
        self.assertGreaterEqual((accepted, rejected), (8, 30))

    def test_every_blurb_rule_code_is_exercised_by_a_control(self):
        data = json.loads(CONTROLS.read_text(encoding="utf-8"))
        seen = {code for c in data["blurb_controls"] for code in c["expect"]}
        expected = {"length", "short", "markup", "character", "unicode-normalization", "whitespace", "url", "project-code",
                    "inflation", "model-claim", "peer-review", "filler", "truncated", "tone", "sentences", "status",
                    "provisional", "copy", "number"}
        self.assertEqual(expected - seen, set())

    def test_every_patch_control_is_rejected_with_its_message(self):
        for c in json.loads(CONTROLS.read_text(encoding="utf-8"))["patch_controls"]:
            with self.assertRaisesRegex(rs.SchemaError, c["error"], msg=c["name"]):
                rs.parse_patch(c["patch"])

    def copy_registry(self, root: Path, eol: str):
        (root / "docs" / "registry").mkdir(parents=True)
        (root / "docs" / "data").mkdir(parents=True)
        for p in (REPO / "docs" / "registry").glob("*.toml"):
            text = p.read_bytes().decode("utf-8").replace("\r\n", "\n").replace("\n", eol)
            # Reconstruct a pre-import fixture even after pilot wording changes or full coverage.
            source = rs.RegistryFile(p, text.encode("utf-8"))
            (root / "docs" / "registry" / p.name).write_bytes(source.stripped().encode("utf-8"))
        (root / "docs" / "data" / "external-inputs.toml").write_bytes((REPO / "docs" / "data" / "external-inputs.toml").read_bytes())

    def test_pilot_imports_into_a_copy_of_the_real_registry_in_both_line_endings(self):
        patch = current_pilot()
        for eol in ("\n", "\r\n"):
            with tempfile.TemporaryDirectory() as d:
                root = Path(d)
                self.copy_registry(root, eol)
                before = {p.name: p.read_bytes() for p in (root / "docs" / "registry").glob("*.toml")}
                baseline = rs.fingerprint_text(rs.fingerprint_rows(root))
                plan = rs.plan_import(root, patch)
                self.assertEqual(plan.counts(), {"inserted": len(patch)})
                rs.write_plan(plan)
                after = {p.name: p.read_bytes() for p in (root / "docs" / "registry").glob("*.toml")}
                touched = {n for n in before if before[n] != after[n]}
                self.assertEqual(touched, {Path(p).name for p in plan.new_bytes})
                for name in touched:  # only whole blurb lines were added, in the file's own line ending
                    old, new = before[name].decode("utf-8").split(eol), after[name].decode("utf-8").split(eol)
                    self.assertEqual([x for x in new if not x.startswith("blurb = ")], old)
                    self.assertTrue(all(x.startswith("blurb = ") for x in new if x not in set(old)))
                for name in set(before) - touched:
                    self.assertEqual(before[name], after[name])
                self.assertEqual(rs.check_root(root, strict=False)[0], [])
                self.assertEqual(rs.export_blurbs(root), patch)
                self.assertEqual(rs.fingerprint_check(root, baseline), [])
                self.assertEqual(rs.fingerprint_text(rs.fingerprint_rows(root)), baseline)
                again = rs.plan_import(root, patch)  # exact replay is a no-op
                self.assertEqual((again.counts(), again.new_bytes), ({"unchanged": len(patch)}, {}))

    def test_baseline_identifiers_are_never_lost_or_reordered(self):
        """Identifiers are permanent (SCHEMA.md): every baseline identifier remains, in file order. Edits to
        statements or status are legitimate over time and are reported by `fingerprint --check`, not here."""
        errors = rs.fingerprint_check(REPO, BASELINE.read_text(encoding="utf-8"))
        structural = [e for e in errors if "missing" in e or "moved" in e or "duplicate" in e or "malformed" in e]
        self.assertEqual(structural, [])
        rows = [r for r in BASELINE.read_text(encoding="utf-8").splitlines() if r and not r.startswith("#")]
        self.assertEqual(len(rows), 860)
        self.assertEqual(len({r.split("\t")[0] for r in rows}), 860)


if __name__ == "__main__":
    unittest.main()
