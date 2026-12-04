"""Unit tests for the external open-problems registry (scripts/open_problems.py, docs/benchmarks/open-problems.toml)."""

import copy
import pathlib
import re
import unittest

import open_problems as op
import portal

ROOT = portal.ROOT
CTX = op.load_context(ROOT)
DATA = op.load(ROOT)


def errors_for(mutate):
    data = copy.deepcopy(DATA)
    mutate(data["problem"][0], data)
    return op.validate(data, CTX)


class RegistryTests(unittest.TestCase):
    def test_registry_is_valid(self):
        self.assertEqual(op.validate(DATA, CTX), [])

    def test_initial_portfolio_is_complete_and_consecutive(self):
        problems = DATA["problem"]
        self.assertGreaterEqual(len(problems), 12)
        self.assertEqual([e["id"] for e in problems], [f"EOP-{i:02d}" for i in range(1, len(problems) + 1)])
        text = " ".join(e["title"] + " " + e["statement"] + " " + " ".join(e["tracker_ids"]) for e in problems)
        for needle in ("Stoneham", "Erdős Problems #68", "Erdős Problems #264", "Erdős Problems #406", "Erdős–Borwein",
                       "Borel", "ln 2", "π", "partial quotients", "Fermat"):
            self.assertIn(needle, text)

    def test_identifier_prefix_does_not_collide_with_the_result_family_op(self):
        self.assertFalse(any(portal.ID_RE.search(e["id"]) for e in DATA["problem"]))
        results, _ = portal.load_registry()
        self.assertTrue(any(r["id"] == "OP-01" for r in results))

    def test_baseline_statuses_are_honest(self):
        counts = op.summary(DATA)["by_status"]
        self.assertEqual(counts["Resolved with formal proof"], 0)
        self.assertEqual(counts["Resolved in written proof"], 0)
        self.assertEqual(counts["Conditional"], 0)
        self.assertEqual(sum(counts.values()), len(DATA["problem"]))
        by_id = {e["id"]: e for e in DATA["problem"]}
        self.assertEqual(by_id["EOP-03"]["project_status"], "Open")
        self.assertEqual(by_id["EOP-04"]["project_status"], "Partially resolved")
        self.assertIn("n!", by_id["EOP-04"]["open_part"])
        self.assertIn("2^n", by_id["EOP-04"]["resolved_part"])
        self.assertEqual(by_id["EOP-07"]["project_status"], "Internal analogue only")

    def test_status_vocabulary_is_exactly_the_six_values(self):
        self.assertEqual(op.STATUS, ("Open", "Partially resolved", "Conditional", "Internal analogue only",
                                     "Resolved with formal proof", "Resolved in written proof"))
        self.assertEqual(set(op.STATUS_HELP), set(op.STATUS))
        self.assertEqual(len(set(op.STATUS_SLUG.values())), 6)

    def test_classical_constant_links_name_the_correct_roster_entries(self):
        c_data, _ = portal.load_benchmarks()
        name = {e["id"]: e["name"] for e in c_data["constant"]}
        by_id = {e["id"]: e for e in DATA["problem"]}
        expect = {"EOP-08": ("BC-09", "ln 2"), "EOP-09": ("BC-08", "π"), "EOP-10": ("BC-16", "e")}
        for eid, (bc, label) in expect.items():
            self.assertIn(bc, by_id[eid]["bc_ids"])
            self.assertEqual(name[bc], label)

    def test_rosters_are_not_touched(self):
        c_data, f_data = portal.load_benchmarks()
        self.assertEqual([e["id"] for e in c_data["constant"]], [f"BC-{i:02d}" for i in range(1, 51)])
        self.assertEqual([e["id"] for e in f_data["family"]], [f"BF-{i:02d}" for i in range(1, 28)])

    def test_summary_and_markdown_helpers(self):
        s = op.summary(DATA)
        self.assertEqual(s["total"], len(DATA["problem"]))
        self.assertEqual(sum(s["by_domain"].values()), s["total"])
        md = op.markdown(DATA)
        self.assertIn("| EOP-01 |", md)
        self.assertIn("not independent human peer review", md)
        for e in DATA["problem"]:
            self.assertIn(f"## {e['id']} {e['title']}", md)

    def test_portal_check_runs_the_registry_validator(self):
        errors = []
        reg = {r["id"]: r["status"] for r in portal.load_registry()[0]}
        portal.check_open_problems({k: {"status": v} for k, v in reg.items()}, errors)
        self.assertEqual(errors, [])
        bad = copy.deepcopy(DATA)
        bad["problem"][0]["project_status"] = "Solved"
        errors = []
        op.check_into(errors, reg, ROOT, data=bad)
        self.assertTrue(any("invalid project_status" in e for e in errors))


class RuleTests(unittest.TestCase):
    def assertRejects(self, mutate, fragment):
        errs = errors_for(mutate)
        self.assertTrue(any(fragment in e for e in errs), f"{fragment!r} not in {errs}")

    def test_meta(self):
        def f(_, d):
            d["meta"]["schema_version"] = 2
        self.assertRejects(f, "invalid [meta]")

    def test_status_enum(self):
        self.assertRejects(lambda e, d: e.update(project_status="Solved"), "invalid project_status")
        self.assertRejects(lambda e, d: e.update(internal_evidence="Proved"), "invalid internal_evidence")
        self.assertRejects(lambda e, d: e.update(domain="topology"), "unknown domain")

    def test_identifiers_are_consecutive_and_titles_unique(self):
        self.assertRejects(lambda e, d: e.update(id="EOP-05"), "expected id EOP-01")
        self.assertRejects(lambda e, d: d["problem"][1].update(title=e["title"]), "duplicate title")

    def test_field_set_is_fixed(self):
        self.assertRejects(lambda e, d: e.update(extra="x"), "field mismatch")
        self.assertRejects(lambda e, d: e.pop("open_part"), "field mismatch")

    def test_text_hygiene(self):
        for ch in ("\\", "$", "*", "`", "|"):
            self.assertRejects(lambda e, d, ch=ch: e.update(statement=f"a {ch} b"), "forbidden character")

    def test_private_references_are_rejected(self):
        for leak in ("/home/someone/NormalitySearch/x", "results.sqlite", "hail", "http://127.0.0.1:8080/",
                     "localhost", "C:/Users/someone/x", "ssh user@host"):
            self.assertRejects(lambda e, d, leak=leak: e.update(internal_progress=f"see {leak} here"),
                               "private path, host or address")

    def test_private_pattern_scanner(self):
        self.assertEqual(op.private_leaks("Bailey and Crandall 2002 prove normality; Hailey wrote"), [])
        self.assertTrue(op.private_leaks("run on Hail"))
        self.assertTrue(op.private_leaks("/home/eldernos/NormalitySearch/db.sqlite"))

    def test_cross_links_must_resolve(self):
        self.assertRejects(lambda e, d: e.update(bc_ids=["BC-99"]), "unknown constant BC-99")
        self.assertRejects(lambda e, d: e.update(bf_ids=["BF-99"]), "unknown family BF-99")
        self.assertRejects(lambda e, d: e.update(registry_ids=["GF-9999"]), "unknown registry id GF-9999")
        self.assertRejects(lambda e, d: e.update(barrier_ids=["BA-999"]), "unknown barrier BA-999")
        self.assertRejects(lambda e, d: e.update(manuscripts=["99-nothing"]), "does not exist")
        self.assertRejects(lambda e, d: e.update(notes=["notes/none.md"]), "does not exist")
        self.assertRejects(lambda e, d: e.update(notes=["../README.md"]), "does not exist")
        self.assertRejects(lambda e, d: e.update(open_part="see BC-99 and GF-9999"), "unknown inline")

    def test_manuscript_must_be_in_the_manifest_or_candidates(self):
        stray = next(p.name for p in (ROOT / "papers").iterdir()
                     if p.is_dir() and p.name not in CTX["manifest_dirs"] and f"{p.name}/" not in CTX["candidates_text"])
        self.assertRejects(lambda e, d: e.update(manuscripts=[stray]), "neither")

    def test_source_hierarchy(self):
        self.assertRejects(lambda e, d: e.update(sources=[]), "at least one primary published source")
        self.assertRejects(lambda e, d: e.update(sources=["An undated source"]), "four-digit year")

    def test_links_are_public_https_only(self):
        for url in ("http://arxiv.org/abs/2406.17593", "https://example.com/x", "https://github.com/someone/else",
                    "https://localhost/x", "https://user@arxiv.org/abs/1"):
            self.assertRejects(lambda e, d, url=url: e.update(links=[{"label": "x", "url": url}]), "link")
        self.assertRejects(lambda e, d: e.update(links=[{"label": "x"}]), "label and url")

    def test_tracker_identifier_needs_a_matching_link(self):
        def f(e, d):
            e["tracker_ids"] = ["Erdős Problems #68"]
            e["links"] = []
        self.assertRejects(f, "matching erdosproblems.com link")
        self.assertRejects(lambda e, d: e.update(formal_conjectures="FormalConjectures/ErdosProblems/68.lean"),
                           "tracker_ids lists none")
        self.assertRejects(lambda e, d: e.update(formal_conjectures="x/68.lean"), "formal_conjectures must be")

    def test_evidence_cannot_exceed_linked_registry_results(self):
        self.assertRejects(lambda e, d: e.update(internal_evidence="Kernel-verified", registry_ids=["GF-247"]),
                           "stronger than every linked registry entry")
        self.assertRejects(lambda e, d: e.update(internal_evidence="Paper proof", registry_ids=[]),
                           "stronger than every linked registry entry")

    def test_an_analogue_is_never_promoted_to_a_resolution(self):
        by_id = {e["id"]: i for i, e in enumerate(DATA["problem"])}

        def promote(status):
            def f(_, d):
                e = d["problem"][by_id["EOP-07"]]
                e["project_status"] = status
                e["open_part"] = ""
            return f
        for status, evidence in (("Resolved in written proof", "Open"), ("Resolved with formal proof", "Paper proof")):
            data = copy.deepcopy(DATA)
            e = data["problem"][by_id["EOP-07"]]
            e.update(project_status=status, internal_evidence=evidence, open_part="")
            errs = op.validate(data, CTX)
            self.assertTrue(any("requires internal_evidence" in x for x in errs), (status, errs))
        data = copy.deepcopy(DATA)
        data["problem"][by_id["EOP-07"]]["open_part"] = ""
        self.assertTrue(any("requires a nonempty open_part" in x for x in op.validate(data, CTX)))
        data = copy.deepcopy(DATA)
        data["problem"][by_id["EOP-07"]]["resolved_part"] = "Everything."
        self.assertTrue(any("empty resolved_part" in x for x in op.validate(data, CTX)))

    def test_internal_analogue_needs_registered_results(self):
        by_id = {e["id"]: i for i, e in enumerate(DATA["problem"])}
        data = copy.deepcopy(DATA)
        data["problem"][by_id["EOP-07"]]["registry_ids"] = []
        self.assertTrue(any("Internal analogue only requires registry_ids" in x for x in op.validate(data, CTX)))

    def test_partially_resolved_needs_both_parts(self):
        by_id = {e["id"]: i for i, e in enumerate(DATA["problem"])}
        data = copy.deepcopy(DATA)
        data["problem"][by_id["EOP-04"]]["resolved_part"] = ""
        self.assertTrue(any("nonempty resolved_part" in x for x in op.validate(data, CTX)))
        data = copy.deepcopy(DATA)
        data["problem"][by_id["EOP-04"]]["open_part"] = ""
        self.assertTrue(any("nonempty open_part" in x for x in op.validate(data, CTX)))

    def test_open_has_no_resolved_part(self):
        self.assertRejects(lambda e, d: e.update(resolved_part="x"), "empty resolved_part")

    def test_required_text_is_nonempty(self):
        for k in op.REQUIRED_NONEMPTY:
            self.assertRejects(lambda e, d, k=k: e.update({k: " "}), f"empty {k}")


class DocumentationTests(unittest.TestCase):
    def test_schema_document_lists_every_field_and_status(self):
        text = (ROOT / op.SCHEMA_FILE).read_text(encoding="utf-8")
        for field in op.FIELDS:
            self.assertIn(f"`{field}`", text, field)
        for status in op.STATUS:
            self.assertIn(f"| {status} |", text)
        for domain in op.DOMAINS:
            self.assertIn(domain, text)

    def test_schema_and_registry_headers_forbid_roster_changes(self):
        head = (ROOT / op.FILE).read_text(encoding="utf-8").splitlines()[:8]
        self.assertTrue(any("never edited here" in line for line in head))

    def test_roster_files_do_not_mention_the_registry(self):
        # The registry links to the rosters read-only; their sizes are fixed by portal.check_benchmarks.
        for rel in (op.BC_FILE, op.BF_FILE):
            self.assertNotIn(b"EOP-", (ROOT / rel).read_bytes())

    def test_no_markdown_in_this_schema_mentions_unknown_results(self):
        text = (ROOT / op.SCHEMA_FILE).read_text(encoding="utf-8")
        reg = {r["id"] for r in portal.load_registry()[0]}
        for m in portal.ID_RE.finditer(text):
            self.assertIn(m.group(0), reg)
        self.assertIsNone(re.search(r"(?<![A-Z])OP-\d", text.replace("`OP`", "")))


if __name__ == "__main__":
    unittest.main()
