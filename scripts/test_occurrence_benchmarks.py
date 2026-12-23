"""Unit tests for the occurrence benchmark registry (scripts/occurrence_benchmarks.py,
docs/benchmarks/occurrence-benchmarks.toml)."""

import copy
import pathlib
import re
import unittest

import occurrence_benchmarks as ob
import open_problems as op
import portal

ROOT = portal.ROOT
CTX = ob.load_context(ROOT)
DATA = ob.load(ROOT)


def row(data, rid):
    return next(e for e in data["occurrence"] if e["id"] == rid)


def find(data, constant, radix, target=None):
    return next(e for e in data["occurrence"]
                if e["constant"] == constant and e["radix"] == radix and (target is None or e["target"] == target))


def errors_for(mutate, index=0):
    data = copy.deepcopy(DATA)
    mutate(data["occurrence"][index], data)
    return ob.validate(data, CTX)


class RegistryTests(unittest.TestCase):
    def test_registry_is_valid(self):
        self.assertEqual(ob.validate(DATA, CTX), [])

    def test_identifiers_are_consecutive_and_triples_unique(self):
        rows = DATA["occurrence"]
        self.assertEqual([e["id"] for e in rows], [f"OB-{i:02d}" for i in range(1, len(rows) + 1)])
        self.assertEqual(len({(e["constant"], e["radix"], e["target"]) for e in rows}), len(rows))

    def test_required_phase46_flagship_rows_are_present(self):
        expect = {"π": {2, 3, 4, 10}, "ln 2": {2, 3, 4, 10}, "e": {2, 3, 4, 10}, "α₂,₃": {2, 3, 6, 20, 40},
                  "α₃,₅": {6}, "Erdős–Borwein constant E(2)": {2}, "Reciprocal Fermat constant F": {2},
                  "√2": {2, 3, 10}}
        for constant, radices in expect.items():
            have = {e["radix"] for e in DATA["occurrence"] if e["constant"] == constant}
            self.assertTrue(radices <= have, f"{constant}: missing {sorted(radices - have)}")

    def test_roster_links_match_the_fixed_benchmark_names(self):
        c_data, _ = portal.load_benchmarks()
        name = {e["id"]: e["name"] for e in c_data["constant"]}
        expect = {"BC-01": "√2", "BC-08": "π", "BC-09": "ln 2", "BC-16": "e", "BC-37": "Erdős–Borwein constant E"}
        for e in DATA["occurrence"]:
            for bc in e["bc_ids"]:
                if bc in expect:
                    self.assertEqual(name[bc], expect[bc])
                    self.assertTrue(e["constant"] == expect[bc] or e["constant"].startswith(expect[bc].split(" ")[0]))

    def test_rosters_are_not_touched(self):
        c_data, f_data = portal.load_benchmarks()
        self.assertEqual([e["id"] for e in c_data["constant"]], [f"BC-{i:02d}" for i in range(1, 51)])
        self.assertEqual([e["id"] for e in f_data["family"]], [f"BF-{i:02d}" for i in range(1, 28)])
        for e in DATA["occurrence"]:
            self.assertTrue(all(b in CTX["bc"] for b in e["bc_ids"]) and all(b in CTX["bf"] for b in e["bf_ids"]))

    def test_registry_does_not_overwrite_roster_classifications(self):
        # The roster says normality of pi, ln 2, e and sqrt 2 is open in every base: no row here may claim an exact
        # limiting frequency for them, and even a superlogarithmic count need not imply positive frequency.
        for c in ("π", "ln 2", "e", "√2"):
            for e in DATA["occurrence"]:
                if e["constant"] == c:
                    self.assertEqual(e["exact_limiting_frequency"], "Open", e["id"])
                    self.assertEqual(e["positive_lower_frequency"], "Open", e["id"])
        c_data, _ = portal.load_benchmarks()
        by_id = {e["id"]: e for e in c_data["constant"]}
        self.assertEqual(by_id["BC-49"]["full_normality"], "proved_normal")
        self.assertEqual(find(DATA, "α₂,₃", 2)["exact_limiting_frequency"], "Proved")

    def test_trivial_binary_irrationality_facts_are_not_presented_as_breakthroughs(self):
        for c in ("π", "ln 2", "e", "√2"):
            e = find(DATA, c, 2, "every digit")
            self.assertIn("elementary", e["notes"])
            self.assertIn("irrationality", e["notes"])
            self.assertNotEqual(e["strength_class"], "repository" if e["evidence"] == "External input" else "open")
        for c in ("π", "ln 2", "e", "√2"):
            for b in (3, 10):
                e = find(DATA, c, b, "every digit") if any(
                    x["constant"] == c and x["radix"] == b for x in DATA["occurrence"]) else None
                if e is not None:
                    self.assertEqual(e["known_infinite_occurrence"], "Open")
                    self.assertEqual(e["evidence"], "Open")

    def test_evidence_of_selected_rows(self):
        for name in ("π", "ln 2"):
            row = find(DATA, name, 2, "every digit")
            self.assertEqual(row["evidence"], "Paper proof")
            self.assertIn("3/2", row["strongest_lower_count"])
            self.assertIn("CC-90", row["registry_ids"])
            self.assertEqual(row["positive_lower_frequency"], "Open")
        log2 = find(DATA, "ln 2", 2, "every digit")
        self.assertEqual(log2["evidence"], "Paper proof")
        # Preserve both the earlier kernel result and the stronger paper count.
        for rid in ("CC-05", "CC-79", "CC-80"):
            self.assertIn(rid, log2["registry_ids"])
            self.assertIn(rid, log2["strongest_lower_count"])
        self.assertIn("Kernel-verified", log2["gap_bounds"])
        self.assertIn("5/4", log2["strongest_lower_count"])
        self.assertIn("3/4", log2["strongest_lower_count"])
        self.assertIn("little-o", log2["gap_bounds"])
        self.assertEqual(find(DATA, "α₂,₃", 20)["evidence"], "Paper proof")
        self.assertEqual(find(DATA, "α₂,₃", 40)["registry_ids"], ["GF-365", "GF-414", "GF-415", "GF-418"])
        self.assertEqual(find(DATA, "α₃,₅", 6)["registry_ids"], ["GF-365", "GF-414", "GF-418"])
        self.assertEqual(find(DATA, "α₂,₃", 6, "0")["registry_ids"], ["GF-396"])
        self.assertEqual(find(DATA, "Erdős–Borwein constant E(2)", 2)["evidence"], "Paper proof")
        self.assertEqual(find(DATA, "α₂,₃", 3)["evidence"], "Open")

    def test_proved_gap_consequences_are_recorded(self):
        # P2-1: a positive lower frequency or an exponent bound already gives a waiting time, and a disjunctive expansion
        # has no bounded gaps. The gap column must not say plain Open for these rows.
        for rid in ("OB-01", "OB-05", "OB-10", "OB-15", "OB-20", "OB-22", "OB-24", "OB-25", "OB-26", "OB-27", "OB-28"):
            gap = row(DATA, rid)["gap_bounds"]
            self.assertNotEqual(gap.strip(), "Open", rid)
            self.assertTrue(any(w in gap for w in ("waiting", "windows", "Geometric")), rid)
        for rid in ("OB-20", "OB-24", "OB-25", "OB-26", "OB-27", "OB-28"):
            self.assertRegex(row(DATA, rid)["gap_bounds"], r"[Uu]nbounded gaps|has unbounded gaps", rid)
        # bounded gaps (syndetic occurrence) are never claimed for a positive waiting-time bound
        for e in DATA["occurrence"]:
            self.assertNotIn("bounded gaps are proved", e["gap_bounds"].lower(), e["id"])

    def test_summary_and_markdown_helpers(self):
        s = ob.summary(DATA)
        self.assertEqual(s["total"], len(DATA["occurrence"]))
        self.assertEqual(sum(s["by_evidence"].values()), s["total"])
        self.assertEqual(s["open_rows"], s["by_evidence"]["Open"])
        md = ob.markdown(DATA)
        self.assertIn("| OB-01 |", md)
        self.assertIn("not independent human peer review", md)

    def test_portal_check_runs_the_validator(self):
        errors = []
        reg = {r["id"]: r["status"] for r in portal.load_registry()[0]}
        portal.check_occurrence_benchmarks({k: {"status": v} for k, v in reg.items()}, errors)
        self.assertEqual(errors, [])
        bad = copy.deepcopy(DATA)
        bad["occurrence"][0]["evidence"] = "Proved"
        errors = []
        ob.check_into(errors, reg, ROOT, data=bad)
        self.assertTrue(any("invalid evidence" in e for e in errors))

    def test_missing_registry_file_is_an_error(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            errors = []
            ob.check_into(errors, {}, pathlib.Path(tmp))
            self.assertTrue(any("missing" in e for e in errors))


class RuleTests(unittest.TestCase):
    def assertRejects(self, mutate, fragment, index=0):
        errs = errors_for(mutate, index)
        self.assertTrue(any(fragment in e for e in errs), f"{fragment!r} not in {errs}")

    def idx(self, constant, radix, target=None):
        return next(i for i, e in enumerate(DATA["occurrence"])
                    if e["constant"] == constant and e["radix"] == radix and (target is None or e["target"] == target))

    def test_meta(self):
        def f(_, d):
            d["meta"]["schema_version"] = 2
        self.assertRejects(f, "invalid [meta]")

    def test_enums(self):
        self.assertRejects(lambda e, d: e.update(known_infinite_occurrence="Maybe"), "invalid known_infinite_occurrence")
        self.assertRejects(lambda e, d: e.update(positive_lower_frequency="Nonexistent"), "invalid positive_lower_frequency")
        self.assertRejects(lambda e, d: e.update(exact_limiting_frequency="Disproved"), "invalid exact_limiting_frequency")
        self.assertRejects(lambda e, d: e.update(alignment_scope="strided"), "invalid alignment_scope")
        self.assertRejects(lambda e, d: e.update(target_kind="prefix"), "invalid target_kind")
        self.assertRejects(lambda e, d: e.update(strength_class="folklore"), "invalid strength_class")
        for bad in ("Proved", "Theorem", "kernel-verified"):
            self.assertRejects(lambda e, d, b=bad: e.update(evidence=b), "invalid evidence")

    def test_seven_evidence_labels_exactly(self):
        self.assertEqual(ob.EVIDENCE, ("Kernel-verified", "Lean-supported paper proof", "Paper proof", "Finite certificate",
                                       "Conditional", "External input", "Open"))

    def test_identifiers_and_uniqueness(self):
        self.assertRejects(lambda e, d: e.update(id="OB-09"), "expected id OB-01")
        def dup(e, d):
            first = d["occurrence"][0]
            e.update(constant=first["constant"], radix=first["radix"], target=first["target"])
        self.assertRejects(dup, "duplicate (constant, radix, target)", 1)

    def test_fields_and_types(self):
        def drop(e, d):
            del e["gap_bounds"]
        self.assertRejects(drop, "field mismatch")
        self.assertRejects(lambda e, d: e.update(extra="x"), "field mismatch")
        self.assertRejects(lambda e, d: e.update(radix=1), "radix must be an integer")
        self.assertRejects(lambda e, d: e.update(radix=True), "radix must be an integer")
        self.assertRejects(lambda e, d: e.update(radix="2"), "radix must be an integer")
        self.assertRejects(lambda e, d: e.update(bc_ids="BC-01"), "must be a list of strings")
        self.assertRejects(lambda e, d: e.update(source=3), "source must be a string")
        self.assertRejects(lambda e, d: e.update(gap_bounds="  "), "empty gap_bounds")

    def test_digit_and_word_targets(self):
        i = self.idx("α₂,₃", 6, "0")
        self.assertRejects(lambda e, d: e.update(target="6"), "not below the radix", i)
        self.assertRejects(lambda e, d: e.update(target="00"), "single character", i)
        self.assertRejects(lambda e, d: e.update(alignment_scope="overlapping"), "individual-digit", i)
        j = self.idx("α₂,₃", 20)
        self.assertRejects(lambda e, d: e.update(alignment_scope="individual-digit"), "word target", j)

    def test_every_symbol_of_a_fixed_word_is_below_the_radix(self):
        # a binary word 29 is alphanumeric but not a word over {0, 1}; the check applies to every symbol
        k = self.idx("α₂,₃", 2)
        self.assertRejects(lambda e, d: e.update(target_kind="word", target="29"), "not below the radix 2", k)
        self.assertRejects(lambda e, d: e.update(target_kind="word", target="0102"), "symbol 2", k)
        self.assertEqual([x for x in errors_for(lambda e, d: e.update(target_kind="word", target="0110"), k)
                          if "not below the radix" in x], [])
        # base 16 words may use A to F, but not G
        self.assertRejects(lambda e, d: e.update(radix=16, target_kind="word", target="AG"), "symbol G", k)
        self.assertEqual([x for x in errors_for(lambda e, d: e.update(radix=16, target_kind="word", target="AF"), k)
                          if "not below the radix" in x], [])

    def test_radix_above_36_has_no_one_character_digit_target(self):
        k = self.idx("α₂,₃", 40)
        self.assertRejects(lambda e, d: e.update(target_kind="word", target="01"), "radix of at most 36", k)
        self.assertRejects(lambda e, d: e.update(target_kind="digit", target="1", alignment_scope="individual-digit"),
                           "radix of at most 36", k)

    def test_schema_hygiene_forbids_markup_in_every_string(self):
        for bad in ("\\alpha", "$x$", "a*b", "`code`", "a | b"):
            for field in ("constant", "target", "strongest_lower_count", "gap_bounds", "source", "notes"):
                self.assertRejects(lambda e, d, f=field, b=bad: e.update({f: e[f] + " " + b}),
                                   "forbidden character")
        self.assertRejects(lambda e, d: e["bc_ids"].append("BC-0|"), "forbidden character")

    def test_meta_strings_are_scanned(self):
        def f(_, d):
            d["meta"]["status_as_of"] = "Phase 46 $x$"
        self.assertRejects(f, "in meta.status_as_of")
        def g(_, d):
            d["meta"]["status_as_of"] = "Phase 46 /home/user"
        self.assertRejects(g, "private path, host or address")

    def test_private_material_is_rejected(self):
        samples = ("/home/someone/data", "NormalitySearch", "results.sqlite", "run.sqlite3", "the hail host",
                   "127.0.0.1", "localhost", "port 8764", "[::1]", "C:/Users/someone", "engine dump", "ssh me@host",
                   '"run_id": 3', '{"engine": "x"}', "MathematicsResearch-arithmetic-engine")
        for s in samples:
            self.assertRejects(lambda e, d, s=s: e.update(notes=e["notes"] + " " + s), "private path, host or address")

    def test_links_must_resolve(self):
        self.assertRejects(lambda e, d: e["bc_ids"].append("BC-99"), "unknown constant BC-99")
        self.assertRejects(lambda e, d: e["bf_ids"].append("BF-99"), "unknown family BF-99")
        self.assertRejects(lambda e, d: e["eop_ids"].append("EOP-99"), "unknown external open problem EOP-99")
        self.assertRejects(lambda e, d: e["registry_ids"].append("GF-9999"), "unknown registry id GF-9999")
        self.assertRejects(lambda e, d: e.update(notes=e["notes"] + " See BC-98."), "unknown inline constant id BC-98")
        self.assertRejects(lambda e, d: e.update(notes=e["notes"] + " See EOP-98."), "unknown inline problem id EOP-98")
        self.assertRejects(lambda e, d: e.update(notes=e["notes"] + " See OB-98."), "unknown inline occurrence id OB-98")
        self.assertRejects(lambda e, d: e.update(notes=e["notes"] + " See GF-9998."), "unknown inline registry id GF-9998")
        i = self.idx("α₂,₃", 20)
        self.assertRejects(lambda e, d: e["registry_ids"].append("GF-365"), "duplicate entry", i)

    def test_withdrawn_and_pending_results_are_not_linked(self):
        ctx = copy.deepcopy(CTX)
        ctx["registry"]["GF-365"] = "withdrawn"
        i = self.idx("α₂,₃", 20)
        errs = ob.validate(DATA, ctx)
        self.assertTrue(any("disallowed status withdrawn" in e for e in errs), errs)
        ctx["registry"]["GF-365"] = "pending"
        self.assertTrue(any("disallowed status pending" in e for e in ob.validate(DATA, ctx)))
        self.assertGreaterEqual(i, 0)

    def test_logical_consistency(self):
        i = self.idx("α₂,₃", 3)  # an Open row
        def lower(e, d):
            e.update(positive_lower_frequency="Proved", evidence="Paper proof", strength_class="repository")
        self.assertRejects(lower, "proves infinite occurrence", i)
        j = self.idx("α₂,₃", 20)
        self.assertRejects(lambda e, d: e.update(known_infinite_occurrence="Disproved"), "disproves a positive lower frequency", j)

    def test_open_exactly_when_nothing_is_decided(self):
        i = self.idx("α₂,₃", 3)
        self.assertRejects(lambda e, d: e.update(known_infinite_occurrence="Proved"), "evidence is Open exactly when", i)
        j = self.idx("α₂,₃", 20)
        self.assertRejects(lambda e, d: e.update(evidence="Open"), "evidence is Open exactly when", j)
        self.assertRejects(lambda e, d: e.update(strength_class="open"), "strength_class open requires", j)

    def test_evidence_is_no_stronger_than_its_source(self):
        j = self.idx("α₂,₃", 20)  # GF-365 is Lean-supported (lean+paper); GF-414, GF-415 and GF-418 are paper results
        self.assertRejects(lambda e, d: e.update(evidence="Kernel-verified"), "stronger than every linked", j)

        def paper_only(e, d, evidence):
            e.update(registry_ids=["GF-414", "GF-415", "GF-418"],
                     source="GF-414, a written proof of pre-clearing Stoneham residues and aggregate digit tests",
                     evidence=evidence)
        self.assertEqual(errors_for(lambda e, d: paper_only(e, d, "Paper proof"), j), [])
        self.assertRejects(lambda e, d: paper_only(e, d, "Lean-supported paper proof"), "stronger than every linked", j)
        self.assertRejects(lambda e, d: paper_only(e, d, "Kernel-verified"), "stronger than every linked", j)
        self.assertRejects(lambda e, d: e.update(evidence="External input"), "repository row carries", j)
        self.assertRejects(lambda e, d: e.update(registry_ids=[]), "links at least one registered result", j)
        self.assertRejects(lambda e, d: e.update(source="a paper"), "names a linked registered result", j)
        self.assertRejects(lambda e, d: e.update(evidence="Finite certificate"), "never decides a status field", j)
        k = self.idx("e", 2, "every digit")  # a literature row
        self.assertRejects(lambda e, d: e.update(evidence="Paper proof"), "External input", k)
        self.assertRejects(lambda e, d: e.update(source="a textbook"), "four-digit year", k)

    def test_finite_digit_statistics_never_set_a_status(self):
        j = self.idx("α₂,₃", 20)
        self.assertRejects(lambda e, d: e.update(evidence="Finite certificate"), "never decides a status field", j)
        for e in DATA["occurrence"]:
            self.assertNotEqual(e["evidence"], "Finite certificate")
            self.assertNotEqual(e["evidence"], "Conditional")

    def test_elementary_rows_carry_paper_proof(self):
        i = self.idx("α₂,₃", 20)
        self.assertRejects(lambda e, d: e.update(strength_class="elementary", evidence="External input"), "elementary row carries", i)

    def test_top_level_and_empty_registry(self):
        self.assertTrue(ob.validate([]))
        self.assertTrue(any("no [[occurrence]]" in e for e in ob.validate({"meta": DATA["meta"], "occurrence": []}, CTX)))
        self.assertTrue(any("not a table" in e for e in ob.validate({"meta": DATA["meta"], "occurrence": [3]}, CTX)))


class PrivacyTests(unittest.TestCase):
    def test_registry_and_schema_are_public(self):
        for rel in (ob.FILE, ob.SCHEMA_FILE):
            text = (ROOT / rel).read_text(encoding="utf-8")
            self.assertEqual(op.private_leaks(text), [], rel)
        raw = (ROOT / ob.FILE).read_text(encoding="utf-8")
        for token in ("/home/", "NormalitySearch", ".sqlite", "127.0.0.1", "8764", "hail", "localhost"):
            self.assertNotIn(token, raw.replace("Hail", "") if token == "hail" else raw)

    def test_no_string_contains_forbidden_markup(self):
        bad = re.compile(r"[\\$*`|]")
        for e in DATA["occurrence"]:
            for k, v in ob._strings(e):
                self.assertIsNone(bad.search(v), (e["id"], k))

    def test_rendered_markdown_and_summary_are_public(self):
        self.assertEqual(op.private_leaks(ob.markdown(DATA)), [])


if __name__ == "__main__":
    unittest.main()
