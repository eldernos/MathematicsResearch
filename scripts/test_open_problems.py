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
        self.assertGreaterEqual(len(problems), 15)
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
        self.assertRejects(lambda e, d: e.update(notes=["../README.md"]), "is not a public path")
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


def entry(data, eid):
    return next(e for e in data["problem"] if e["id"] == eid)


class PrivacyHardeningTests(unittest.TestCase):
    """The scanner catches the forms the R4 review found passing, and the metadata is scanned too."""

    LEAKS = ("listening on port 8764", "see http://[::1]/x and [::1]", "/home/", "under /home/someone/x",
             '{"run_id": "r-17", "engine": "x"}', '{ "engine": "prod" }', '"job_id": "j"',
             "&quot;certificate_id&quot;: 5", "engine dump", "C:/Users/x", "127.0.0.1", "localhost", "Hail")
    CLEAN = ("Bailey and Crandall 2002 prove normality", "ones frequency 0.8764 here", "x/home/y is a repository path",
             "year 18764", "the engine of the proof", "the run of zeros", "arXiv:2406.17593")

    def test_scanner_catches_each_reported_form(self):
        for text in self.LEAKS:
            self.assertTrue(op.private_leaks(text), text)
        for text in self.CLEAN:  # a segment named home after another segment is not the bare /home/ prefix
            self.assertEqual(op.private_leaks(text), [], text)

    def test_every_reported_form_is_rejected_in_registry_text(self):
        for text in self.LEAKS:
            errs = errors_for(lambda e, d, text=text: e.update(internal_progress=f"see {text} here"))
            self.assertTrue(any("private path, host or address" in x for x in errs), (text, errs))

    def test_metadata_status_as_of_is_scanned(self):
        for text in ("Phase 45 on port 8764", "see /home/x", "Phase 45 [::1]", 'Phase 45 {"run_id": "r"}', "Phase `45`"):
            def f(_, d, text=text):
                d["meta"]["status_as_of"] = text
            errs = errors_for(f)
            self.assertTrue(any("meta.status_as_of" in x for x in errs), (text, errs))


class StatusGateTests(unittest.TestCase):
    """Unsupported status upgrades are rejected with a descriptive error (R4 review, schema gate)."""

    def check(self, eid, mutate, fragment):
        data = copy.deepcopy(DATA)
        mutate(entry(data, eid))
        errs = op.validate(data, CTX)
        self.assertTrue(any(fragment in x for x in errs), (eid, fragment, errs))

    def test_analogue_cannot_become_a_written_resolution_with_the_same_label(self):
        # EOP-07 keeps its Paper proof label, its registered GF results and an empty open_part.
        self.check("EOP-07", lambda e: e.update(project_status="Resolved in written proof", open_part=""),
                   "requires a nonempty resolved_part")
        self.check("EOP-07", lambda e: e.update(project_status="Resolved in written proof", open_part="",
                                                resolved_part="Every irrational algebraic number is normal."),
                   "must cite a linked registry result")

    def test_finite_certificate_alone_is_not_a_partial_resolution(self):
        self.check("EOP-09", lambda e: e.update(project_status="Partially resolved",
                                                resolved_part="Three finite BBP-Machin crossings (GF-130)."),
                   "must cite a linked registry result")

    def test_a_bare_year_does_not_stand_in_for_a_registered_result(self):
        self.check("EOP-05", lambda e: e.update(project_status="Partially resolved", resolved_part="Decided in 2022.",
                                                status_basis="Settled in 2022."),
                   "a bare year")
        self.check("EOP-05", lambda e: e.update(project_status="Resolved in written proof", open_part="",
                                                resolved_part="Decided in 2022.", status_basis="Settled in 2022."),
                   "a bare year")

    def test_external_input_alone_does_not_give_a_formal_resolution(self):
        self.check("EOP-05", lambda e: e.update(project_status="Resolved with formal proof", open_part="",
                                                internal_evidence="External input",
                                                resolved_part="Lagarias 2009 proves it."),
                   "External input alone does not establish it")
        self.check("EOP-05", lambda e: e.update(project_status="Resolved with formal proof", open_part="",
                                                internal_evidence="External input"),
                   "requires internal_evidence in Kernel-verified")

    def test_a_conditional_entry_decides_nothing(self):
        self.check("EOP-08", lambda e: e.update(project_status="Conditional", internal_evidence="Conditional",
                                                status_basis="If Hypothesis A holds, ln 2 is normal.",
                                                resolved_part="Bailey and Crandall 2001 prove it."),
                   "Conditional has an empty resolved_part")

    def test_a_partial_resolution_may_cite_a_named_source_or_a_registered_result(self):
        data = copy.deepcopy(DATA)
        self.assertEqual(op.validate(data, CTX), [])
        # EOP-04 names Kovač and Tao 2025; EOP-12 cites GF-298 and GF-342, whose labels are proof level.
        self.assertTrue(op.attributes_source(entry(data, "EOP-04")["resolved_part"], entry(data, "EOP-04")["sources"]))
        self.assertFalse(op.attributes_source("Decided in 2025.", entry(data, "EOP-04")["sources"]))
        self.assertFalse(op.attributes_source("Kovač decided it.", entry(data, "EOP-04")["sources"]))
        self.check("EOP-12", lambda e: e.update(internal_evidence="Finite certificate",
                                                resolved_part="GF-343 encloses the discrepancy."),
                   "must cite a linked registry result")


class DefensiveTypeTests(unittest.TestCase):
    """Malformed values give validation errors, never TypeError, ValueError or AttributeError."""

    def run_mutation(self, mutate):
        data = copy.deepcopy(DATA)
        mutate(data)
        return op.validate(data, CTX)

    def test_list_valued_identifier(self):
        errs = self.run_mutation(lambda d: d["problem"][0].update(id=["EOP-01"]))
        self.assertTrue(any("id must be a string" in x for x in errs), errs)

    def test_malformed_url_port_and_nonstring_urls(self):
        for bad in ("https://arxiv.org:99999999/abs/1", "https://arxiv.org:abc/abs/1", "https://[arxiv.org/abs/1"):
            errs = self.run_mutation(lambda d, bad=bad: entry(d, "EOP-03").update(links=[{"label": "x", "url": bad}]))
            self.assertTrue(any("link" in x for x in errs), (bad, errs))
        for bad in (5, None, ["https://arxiv.org"], {"a": 1}):
            errs = self.run_mutation(lambda d, bad=bad: entry(d, "EOP-03").update(links=[{"label": "x", "url": bad}]))
            self.assertTrue(any("label and url" in x for x in errs), (bad, errs))
        errs = self.run_mutation(lambda d: entry(d, "EOP-03").update(
            tracker_ids=[5], links=[{"label": "x", "url": 7}]))
        self.assertTrue(any("tracker_ids must be a list of strings" in x for x in errs), errs)

    def test_top_level_and_entry_shapes(self):
        self.assertTrue(op.validate([], CTX))
        self.assertTrue(op.validate({"meta": DATA["meta"], "problem": "x"}, CTX))
        self.assertTrue(op.validate({"meta": 5, "problem": [5]}, CTX))
        errs = self.run_mutation(lambda d: d["problem"].__setitem__(0, 5))
        self.assertTrue(any("is not a table" in x for x in errs), errs)

    def test_portal_check_requires_the_registry_file_and_well_formed_toml(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            errors = []
            op.check_into(errors, {}, root)
            self.assertTrue(any("missing" in x and "required" in x for x in errors), errors)
            (root / op.FILE).parent.mkdir(parents=True)
            (root / op.FILE).write_text("[meta\nbroken", encoding="utf-8")
            errors = []
            op.check_into(errors, {}, root)
            self.assertTrue(any("cannot be read as TOML" in x for x in errors), errors)
            (root / op.FILE).write_bytes(b"\xff\xfe\x00bad")
            errors = []
            op.check_into(errors, {}, root)
            self.assertTrue(any("cannot be read as TOML" in x for x in errors), errors)


class ProvenanceLinkTests(unittest.TestCase):
    """Links are parsed, not matched as strings; the Sude pins are an explicit allowlist."""

    def rejects(self, eid, url, fragment="link"):
        data = copy.deepcopy(DATA)
        entry(data, eid)["links"] = [{"label": "x", "url": url}]
        errs = op.validate(data, CTX)
        self.assertTrue(any(fragment in x for x in errs), (url, errs))

    def test_tracker_link_must_be_the_tracker_page(self):
        for url in ("https://github.com/eldernos/MathematicsResearch/blob/main/erdosproblems.com/68",
                    "https://doi.org/erdosproblems.com/68", "https://www.erdosproblems.com/68/extra",
                    "https://www.erdosproblems.com/latex/68", "https://www.erdosproblems.com/69",
                    "https://www.erdosproblems.com/68?x=1", "https://www.erdosproblems.com:8443/68"):
            self.rejects("EOP-03", url)
        data = copy.deepcopy(DATA)
        entry(data, "EOP-03")["links"] = [{"label": "x", "url": "https://github.com/eldernos/MathematicsResearch/68"}]
        errs = op.validate(data, CTX)
        self.assertTrue(any("needs a matching erdosproblems.com link" in x for x in errs), errs)
        entry(data, "EOP-03")["links"] = [{"label": "x", "url": "https://erdosproblems.com/68/"}]
        self.assertEqual(op.validate(data, CTX), [])

    def test_formal_conjectures_number_must_match_the_tracker_id(self):
        data = copy.deepcopy(DATA)
        entry(data, "EOP-03")["formal_conjectures"] = "FormalConjectures/ErdosProblems/264.lean"
        self.assertTrue(any("does not match tracker_ids" in x for x in op.validate(data, CTX)))
        for url in ("https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/264.lean",
                    "https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/680.lean"):
            self.rejects("EOP-03", url, "does not match the entry's tracker identifiers")
        data = copy.deepcopy(DATA)
        entry(data, "EOP-03")["links"].append({"label": "x", "url": "https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/68.lean"})
        self.assertEqual(op.validate(data, CTX), [])

    def test_github_repository_segments_are_exact(self):
        for url in ("https://github.com/eldernos/MathematicsResearchEvil/blob/main/x",
                    "https://github.com/google-deepmind/formal-conjectures-fork/blob/main/x",
                    "https://github.com/eldernos", "https://github.com/someone/else",
                    "https://github.com/eldernos/mathematicsresearch/blob/main/x",
                    "https://github.com/eldernos/MathematicsResearch/../../x"):
            self.rejects("EOP-03", url)
        for url in ("https://github.com/eldernos/MathematicsResearch/blob/main/README.md",
                    "https://github.com/google-deepmind/formal-conjectures"):
            data = copy.deepcopy(DATA)
            entry(data, "EOP-03")["links"].append({"label": "x", "url": url})
            self.assertEqual(op.validate(data, CTX), [], url)

    def test_pinned_sude_allowlist_is_exact(self):
        pins = sorted(op.GITHUB_PINNED_PATHS)
        self.assertEqual(len(pins), 2)
        self.assertTrue(all(p.startswith("/CaptainSude/reciprocal-Fermat-constant-Nonnormal/") for p in pins))
        for p in pins:
            data = copy.deepcopy(DATA)
            entry(data, "EOP-12")["links"].append({"label": "x", "url": "https://github.com" + p + "/"})
            self.assertEqual(op.validate(data, CTX), [], p)
        for url in ("https://github.com/CaptainSude/reciprocal-Fermat-constant-Nonnormal",
                    "https://github.com/CaptainSude/reciprocal-Fermat-constant-Nonnormal/tree/main",
                    "https://github.com/CaptainSude/reciprocal-Fermat-constant-Nonnormal/releases/tag/v1.0.1",
                    "https://github.com/CaptainSude/reciprocal-Fermat-constant-Nonnormal-evil/releases/tag/v1.0.0",
                    "https://github.com/CaptainSude/other/releases/tag/v1.0.0"):
            self.rejects("EOP-12", url, "outside the permitted repositories")
        self.assertTrue(any("CaptainSude" in lk["url"] for lk in entry(DATA, "EOP-12")["links"]))

    def test_doi_and_arxiv_paths(self):
        self.rejects("EOP-03", "https://doi.org/", "path")
        self.rejects("EOP-03", "https://doi.org/not-a-doi/x", "not a DOI path")
        self.rejects("EOP-03", "https://arxiv.org/list/math/new", "not an arXiv")

    def test_notes_are_tracked_public_proof_material(self):
        for path in ("scripts/open_problems.py", ".github/workflows/pages.yml", "README.md", "notes/../README.md",
                     "notes/.hidden.md", "notes\\x.md", "/notes/x.md", "notes/phase45/", "notes/none.md"):
            errs = errors_for(lambda e, d, path=path: e.update(notes=[path]))
            self.assertTrue(any(f"note {path}" in x or "note " in x for x in errs), (path, errs))
        # an existing, public-looking file that git does not track is refused when git is available
        ctx = dict(CTX, tracked={"notes/other.md"})
        data = copy.deepcopy(DATA)
        errs = op.validate(data, ctx)
        self.assertTrue(any("is not tracked by git" in x for x in errs), errs)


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


class Phase46ExpansionTests(unittest.TestCase):
    """EOP-13 to EOP-15 (Phase 46): Mahler's Cantor-set question, the weak Borel occurrence problem, Erdős #257."""

    def by_id(self, eid):
        return next(e for e in DATA["problem"] if e["id"] == eid)

    def test_original_twelve_entries_are_retained_and_three_added(self):
        ids = [e["id"] for e in DATA["problem"]]
        self.assertEqual(ids, [f"EOP-{i:02d}" for i in range(1, 16)])
        self.assertEqual(len(DATA["problem"]), 15)

    def test_mahler_cantor_set_entry(self):
        e = self.by_id("EOP-13")
        self.assertIn("Cantor", e["title"])
        self.assertEqual(e["project_status"], "Open")
        self.assertTrue(any("Mahler" in s and "1984" in s and "Bulletin of the Australian Mathematical Society 29" in s
                            for s in e["sources"]))
        self.assertIn("irrational algebraic", e["statement"])
        self.assertEqual(e["domain"], "digit_occurrence")
        # Kept distinct from transcendental constants: no roster constant other than the algebraic candidate is linked.
        self.assertEqual(e["bc_ids"], ["BC-01"])
        self.assertEqual(e["resolved_part"], "")

    def test_weak_borel_entry_is_distinct_from_full_normality(self):
        e = self.by_id("EOP-14")
        self.assertEqual(e["project_status"], "Open")
        self.assertIn("b ≥ 3", e["statement"])
        self.assertIn("EOP-07", e["tracker_status"])
        self.assertIn("asks for no frequency", e["internal_progress"])
        self.assertTrue(any("Borel" in s and "1950" in s for s in e["sources"]))
        self.assertTrue(any("Adamczewski" in s and "2007" in s for s in e["sources"]))
        self.assertEqual(e["resolved_part"], "")

    def test_erdos_257_entry(self):
        e = self.by_id("EOP-15")
        self.assertEqual(e["tracker_ids"], ["Erdős Problems #257"])
        self.assertIn("https://www.erdosproblems.com/257", [lk["url"] for lk in e["links"]])
        self.assertEqual(e["formal_conjectures"], "FormalConjectures/ErdosProblems/257.lean")
        self.assertEqual(e["project_status"], "Partially resolved")
        for rid in ("GF-342", "GF-384", "GF-385"):
            self.assertIn(rid, e["registry_ids"])
        self.assertTrue(any("Erdős" in s and "1948" in s for s in e["sources"]))
        self.assertTrue(any("Borwein" in s and "1991" in s for s in e["sources"]))
        self.assertTrue(any("Borwein" in s and "1992" in s for s in e["sources"]))
        self.assertTrue(any("Erdős and R. L. Graham" in s and "1980" in s for s in e["sources"]))
        self.assertIn("not credited to the repository", e["resolved_part"])

    def test_general_question_is_not_claimed_resolved(self):
        e = self.by_id("EOP-15")
        self.assertTrue(e["open_part"].startswith("Irrationality for an arbitrary infinite set"))
        self.assertNotIn("Resolved", e["project_status"])

    def test_r2_repairs_of_the_three_entries(self):
        e13, e14, e15 = self.by_id("EOP-13"), self.by_id("EOP-14"), self.by_id("EOP-15")
        # EOP-13: both directions of the reduction, the rational endpoints and the opposite polarity with EOP-14
        self.assertIn("Conversely", e13["internal_progress"])
        self.assertIn("1/3 = 0.1", e13["internal_progress"])
        self.assertIn("opposite polarity", e13["internal_progress"])
        self.assertIn("pages 102–103", e13["tracker_status"])
        # EOP-14: a weak consequence, and the 1950 note is historical context
        self.assertIn("weak consequence", e14["tracker_status"])
        self.assertNotIn("weakest nontrivial", e14["tracker_status"])
        self.assertIn("historical context", e14["status_basis"])
        # EOP-15: proper-support cases at their own levels, and the corrected Borwein 1991 title
        self.assertTrue(any("On the irrationality of Σ(1/(q^n + r))" in s for s in e15["sources"]))
        self.assertFalse(any("r_n" in s for s in e15["sources"]))
        self.assertIn("version 2", e15["resolved_part"])
        self.assertIn("prime-power modification is left to the reader", e15["resolved_part"])
        self.assertIn("pairwise coprime", e15["resolved_part"])
        self.assertIn("arXiv:2512.01739v2", " ".join(lk["url"].replace("https://arxiv.org/abs/2512.01739v2", "arXiv:2512.01739v2") for lk in e15["links"]))
        self.assertIn("not credited to the repository", e15["resolved_part"])

    def test_new_entries_are_public(self):
        for eid in ("EOP-13", "EOP-14", "EOP-15"):
            e = self.by_id(eid)
            for k in ("statement", "tracker_status", "status_basis", "internal_progress", "status_checked"):
                self.assertEqual(op.private_leaks(e[k]), [], (eid, k))
                self.assertIsNone(op.BAD_CHAR_RE.search(e[k]), (eid, k))

    def test_new_domain_is_listed(self):
        self.assertIn("digit_occurrence", op.DOMAINS)
        self.assertEqual(op.summary(DATA)["by_domain"]["digit_occurrence"], 2)


if __name__ == "__main__":
    unittest.main()
