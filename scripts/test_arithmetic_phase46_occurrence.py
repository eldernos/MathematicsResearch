"""Exact occurrence adapters, proof frontiers, and controlled scratch runs."""

import ast
from contextlib import closing
from fractions import Fraction
from itertools import product
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
from tempfile import TemporaryDirectory
from threading import Thread
import unittest
from unittest.mock import patch
from urllib.parse import urlencode
from urllib.request import urlopen

from arithmetic_engine.api import create_server
from arithmetic_engine.catalogue import Catalogue
from arithmetic_engine.config import Config
from arithmetic_engine.discovery import PHASE46_ADAPTERS
from arithmetic_engine.math_adapters import CAPABILITIES, CHECKERS
from arithmetic_engine.migration import migrate
from arithmetic_engine.requests_queue import ALLOWED_ADAPTERS
from arithmetic_engine.scratch import MAX_RUNS_PER_STATE, OUTPUT_FORMAT, exclusive_slot, scratch_run
from arithmetic_engine.verifier import PHASE45_CHECKER, ROOT, certify, decode, encode, fingerprint, replay


CLI = ROOT / "scripts/arithmetic_research_engine.py"
HIT = "phase46-digit-word-hit"
LP = "phase46-stationary-lp"
TRANSFER = "phase46-coverage-transfer"
LIFT = "phase46-order-lift"
MODEL = "phase46-missing-digit-model"

EXAMPLES = {
    HIT: dict(base=2, word=[0, 0], box=dict(lo="1/5", hi="1/4", upper_closed=False), start=0, stop=4,
              open_problem="EOP-15"),
    LP: dict(base=2, word=[0], width=2, equalities=[[[1, 0, 0, -1], 0]],
             inequalities=[[[0, -1, -1, 0], "-3/4"]], alpha=["1/2", "1/2", 0, "1/2"], beta=["1/2"],
             primal=["1/8", "3/8", "3/8", "1/8"], justification="balance and upper transition mass"),
    TRANSFER: dict(base=3, word=[0, 1, 2], prefix=5,
                   windows=[dict(start=0, digits=[0]), dict(start=1, digits=[1]), dict(start=2, digits=[2, 0]),
                            dict(start=4, digits=[1, 2], uncertain=[1])], open_problem="EOP-09"),
    LIFT: dict(base=2, multiplier=53, length=32, numerator=2698748123, source_order=2, destination_order=4),
    MODEL: dict(base=3, word=[1], period=[0, 2], alphabet=[0, 2], block_length=4, open_problem="EOP-13"),
}


def no_floats(value):
    if type(value) is float:
        raise AssertionError("found an inexact runtime result")
    if isinstance(value, (dict, list, tuple)):
        for item in value.values() if isinstance(value, dict) else value:
            no_floats(item)


class Phase46OccurrenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.hash = fingerprint()
        cls.source = dict(revision="a" * 40, dirty_scripts=False, checker_sha256=cls.hash)

    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.data = self.root / "production"
        self.data.mkdir()
        self.state = self.root / "state"
        self.environment = dict(os.environ, ARITHMETIC_ENGINE_DATA_DIR=str(self.data),
                                ARITHMETIC_ENGINE_STATE_DIR=str(self.state))
        self.environment.pop("ARITHMETIC_ENGINE_CONFIG", None)
        self.environment.pop("ARITHMETIC_ENGINE_API_URL", None)

    def call(self, *args, optimize=False):
        return subprocess.run([sys.executable, *(["-O"] if optimize else []), str(CLI), *map(str, args)],
                              cwd=ROOT, env=self.environment, capture_output=True, text=True, timeout=45)

    def certificate(self, adapter, **changes):
        return certify(adapter, dict(EXAMPLES[adapter], **changes), self.source)

    def test_registry_replay_and_tamper_detection(self):
        self.assertEqual((len(CHECKERS), len(CAPABILITIES)), (45, 46))
        self.assertLessEqual(PHASE46_ADAPTERS.keys(), ALLOWED_ADAPTERS)
        for adapter in PHASE46_ADAPTERS:
            with self.subTest(adapter=adapter):
                certificate = self.certificate(adapter)
                self.assertEqual(replay(decode(encode(certificate)))["status"], "verified")
                locator = certificate["result"]["proof_locator"].split("#")[0]
                self.assertTrue((ROOT / locator).is_file())
                certificate["result"]["witness"]["forged"] = True
                with self.assertRaisesRegex(ValueError, "differs"):
                    replay(certificate)
        previous = dict(self.source, checker_sha256=PHASE45_CHECKER)
        old = certify("phase45-polynomial-order", dict(base=2, coefficients=[1, -2, 1, 1]), previous)
        self.assertIn("proof_accessibility", old["result"])
        self.assertEqual(replay(decode(encode(old)))["status"], "verified")
        with self.assertRaisesRegex(ValueError, "unavailable"):
            certify(HIT, EXAMPLES[HIT], previous)

    def test_zero_float_ast_and_runtime(self):
        scripts = ("arithmetic_engine/phase46_occurrence.py", "arithmetic_engine/scratch.py",
                   "arithmetic_engine/proof_accessibility.py")
        for script in scripts:
            tree = ast.parse((ROOT / "scripts" / script).read_bytes())
            self.assertFalse(any(isinstance(node, ast.Assert) or isinstance(node, ast.Constant) and type(node.value) is float
                                 or isinstance(node, ast.Name) and node.id == "float"
                                 for node in ast.walk(tree)), script)
        def trace(frame, event, arg):
            if event == "call":
                return trace if frame.f_globals.get("__name__") == "arithmetic_engine.phase46_occurrence" else None
            if event in {"line", "return"}:
                no_floats(tuple(frame.f_locals.values()))
                no_floats(arg)
            return trace

        previous = sys.gettrace()
        sys.settrace(trace)
        try:
            for adapter in PHASE46_ADAPTERS:
                value = self.certificate(adapter)
                no_floats(value)
                no_floats(decode(encode(value)))
        finally:
            sys.settrace(previous)
        for adapter in PHASE46_ADAPTERS:
            with self.assertRaises(ValueError):
                self.certificate(adapter, base=2.0)
        for adapter, changes in [(HIT, dict(box=dict(lo=0.2, hi="1/4", upper_closed=False))),
                                 (LP, dict(beta=[0.5])),
                                 (LIFT, dict(numerator=2698748123.0))]:
            with self.assertRaises(ValueError):
                self.certificate(adapter, **changes)
        self.assertIsInstance(self.certificate(LP)["result"]["margin"], Fraction)

    def test_floor_boundaries_and_euler_progression(self):
        finite = self.certificate(HIT, stop=1)["result"]
        self.assertEqual(finite["witness"]["count_lower"], 1)
        self.assertEqual(finite["mathematical_evidence"], "Finite certificate")
        self.assertEqual(finite["occurrence"]["objectives"], ["finite_occurrence", "finite_lower_count"])
        closed = self.certificate(HIT, stop=1, box=dict(lo="1/5", hi="1/4", upper_closed=True))["result"]
        self.assertEqual(closed["witness"]["count_lower"], 0)
        shared = self.certificate(HIT, word=[1], stop=2, box=dict(lo="1/4", hi="1/2", upper_closed=True))
        self.assertEqual(shared["result"]["witness"]["count_lower"], 1)
        spec = dict(base=3, word=[1, 2], cube_offset=5, stride=3, phase=2)
        scheduled = certify(HIT, spec, self.source)["result"]
        self.assertEqual(scheduled["mathematical_evidence"], "Paper proof")
        for i in range(8):
            w = scheduled["witness"]
            n = w["first_level"] + i * w["level_step"]
            coefficient = 2 * n if n % 2 == 0 else -(2 * n + 1)
            self.assertEqual(coefficient // 3**5 % 9, 5)
            self.assertEqual((n * (n + 1) // 2 - 7) % 3, 2)
            self.assertGreaterEqual(n, 7)
        impossible = certify(HIT, dict(base=2, word=[1, 0], cube_offset=0), self.source)
        self.assertEqual(impossible["result"]["mathematical_evidence"], "Conditional")

    def test_dual_transfer_order_and_entropy(self):
        dual = self.certificate(LP)["result"]
        self.assertEqual(dual["witness"]["lower_frequency"], Fraction(1, 8))
        self.assertEqual(dual["mathematical_evidence"], "Conditional")
        with self.assertRaisesRegex(ValueError, "coordinate"):
            self.certificate(LP, alpha=["3/4", "1/2", 0, "1/2"])
        with self.assertRaisesRegex(ValueError, "primal"):
            self.certificate(LP, primal=[0, 0, 0, 0])
        window = self.certificate(TRANSFER)["result"]["witness"]
        self.assertEqual((window["seam_starts"], window["stitched_seam_starts"], window["count_lower"]), (5, 3, 1))
        self.assertEqual(window["count_upper"], 2)
        self.assertEqual(window["finite_lower_frequency"], Fraction(1, 5))
        transfer = self.certificate(TRANSFER, coverage="2/3", justification="proposed all-prefix model law")["result"]
        self.assertEqual(transfer["witness"]["conditional_lower_frequency"], Fraction(2, 81))
        self.assertEqual(transfer["mathematical_evidence"], "Conditional")
        for numerator, multiplier, order in [(2698748123, 53, 2), (3778732346, 89, 3)]:
            lift = self.certificate(LIFT, numerator=numerator, multiplier=multiplier, source_order=order)["result"]
            self.assertEqual(lift["witness"]["image_numerator"], 1299729784)
            self.assertEqual(lift["exact_normality_order"], 4)
            profile = lift["proof_accessibility"][0]
            self.assertEqual(profile["scope"]["scope_kind"], "rational_period")
            self.assertIn("arithmetic_transfer_to_target_real", profile["missing_conditions"])
            self.assertIn("rational periods", profile["supported_conclusions"][0])
        concentration = certify(LIFT, dict(base=2, multiplier=1, width=3, phase_prices=[[1, 0, 0, 0, 0, 0, 0, 1]]),
                                self.source)["result"]
        self.assertEqual(concentration["witness"]["phases"][0]["concentration_upper"], Fraction(1, 4))
        self.assertEqual(concentration["witness"]["discrepancy_upper"], Fraction(63, 64))
        self.assertIn("strict_discrepancy", concentration["occurrence"]["objectives"])
        model = self.certificate(MODEL)["result"]
        profile = model["proof_accessibility"][0]
        self.assertEqual(profile["scope"]["scope_kind"], "subshift_model")
        self.assertIn("arithmetic_transfer_to_target_real", profile["missing_conditions"])
        self.assertIn("canonical expansion belongs", profile["arithmetic_obligations"][0])
        period = model["witness"]
        self.assertEqual((period["allowed_blocks"], period["model"]), (16, Fraction(1, 4)))
        self.assertEqual(period["irrational_model"]["marker"], 2)
        forbidden = (0, 0)
        overlap = self.certificate(MODEL, word=list(forbidden), period=[0, 1], alphabet=[0, 1],
                                   block_length=6)["result"]["witness"]["allowed_blocks"]
        self.assertEqual(overlap, sum(all(s[i:i + 2] != forbidden for i in range(5))
                                      for s in product(range(2), repeat=6)))
        with self.assertRaisesRegex(ValueError, "forbidden word"):
            self.certificate(MODEL, word=[2, 0])

    def test_frontier_filters_and_catalogue_cli(self):
        old_hit = self.certificate(HIT)
        old_hit["result"]["occurrence"]["objectives"] = ["infinite_occurrence", "lower_count"]
        zero = self.certificate(TRANSFER, coverage=1, justification="asserted all-prefix coverage",
                                windows=[dict(start=0, digits=[0])])
        with closing(sqlite3.connect(self.data / "cases.sqlite")) as db, db:
            migrate(db)
            certificates = [old_hit, self.certificate(TRANSFER), zero, self.certificate(MODEL)]
            for cert in certificates:
                db.execute("INSERT INTO candidates VALUES (?, ?, ?, ?)",
                           (cert["id"], cert["adapter"], encode(cert), 0))
        config = Config(self.data, self.state)
        options = dict(target_word="012", radix="3", open_problem="EOP-09")
        catalogue = Catalogue(config)
        exact_filters = dict(options, min_coverage="3/5", conclusion_scope="finite", coverage_scope="finite")
        self.assertEqual(catalogue.query(dict(options, min_coverage=1))["total"], 0)
        self.assertEqual(catalogue.frontiers(dict(options, min_coverage=1))["proof_accessibility_frontier"], [])
        self.assertEqual(catalogue.query(dict(options, min_coverage="3/5"))["total"], 1)
        self.assertEqual(catalogue.query(dict(exact_filters, min_coverage="3000000000000000001/5000000000000000000"))["total"], 0)
        self.assertEqual(catalogue.query(dict(objective="infinite_occurrence", radix=2))["total"], 0)
        self.assertEqual(catalogue.query(dict(objective="finite_occurrence", radix=2))["total"], 1)
        self.assertEqual(catalogue.frontiers(dict(objective="infinite_occurrence", radix=2))["proof_accessibility_frontier"], [])
        self.assertEqual(catalogue.query(dict(objective="positive_lower_frequency", conclusion_scope="finite"))["total"], 0)
        with create_server(config, port=0) as server:
            thread = Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                for route, row_key, scope_key in (("certificates", "certificates", "research_scope"),
                                                   ("frontiers", "proof_accessibility_frontier", "scope")):
                    for filters, objective, expected in (
                        (exact_filters, "finite_lower_frequency", ("3/5", "3/5", "finite", "finite_window")),
                        (dict(options, min_coverage=1, coverage_scope="conditional", conclusion_scope="conditional"),
                         "positive_lower_frequency", ("1", "0", "conditional", "real_number_family")),
                    ):
                        query = urlencode(dict(filters, objective=objective))
                        with urlopen(f"http://127.0.0.1:{server.server_port}/api/v1/{route}?{query}", timeout=8) as response:
                            rows = json.load(response)[row_key]
                        self.assertEqual(len(rows), 1)
                        scope = rows[0][scope_key]
                        self.assertEqual(tuple(scope[key] for key in ("coverage", "finite_coverage", "coverage_scope",
                                                                      "scope_kind")), expected)
            finally:
                server.shutdown()
                thread.join()
        self.assertEqual(catalogue.query(dict(target_digit=0))["total"], 0)
        self.assertEqual(catalogue.query(dict(target_digit=1, open_problem="EOP-13"))["total"], 1)
        self.assertEqual(catalogue.frontiers(dict(target_digit=1, open_problem="EOP-15"))["proof_accessibility_frontier"], [])
        with self.assertRaises(ValueError):
            catalogue.query(dict(min_coverage=0.5))
        for command in ("frontiers", "query"):
            output = self.call(command, "--local", "--objective", "finite_lower_frequency", "--target-word", "012",
                               "--radix", "3", "--open-problem", "EOP-09", "--conclusion-scope", "finite",
                               "--coverage-scope", "finite", "--min-coverage", "3/5")
            self.assertEqual(output.returncode, 0, output.stderr)
            payload = json.loads(output.stdout)
            self.assertEqual(len(payload["certificates" if command == "query" else "proof_accessibility_frontier"]), 1)

    def manifest(self):
        return dict(schema=1, objective="finite_lower_count", search_domain=dict(adapter=HIT, inputs=[EXAMPLES[HIT]]),
                    resource_budget=dict(max_candidates=1, max_wall_seconds=20, max_certificate_bytes=32_768),
                    checker_revision=self.hash, acceptance_criteria=dict(evidence="Finite certificate",
                                                                         minimum=dict(metric="count_lower", value=1)),
                    output_format=OUTPUT_FORMAT)

    def test_scratch_isolation_duplicates_and_optimized_checks(self):
        manifest = self.root / "manifest.json"
        manifest.write_text(encode(self.manifest()), encoding="utf-8")
        marker = self.data / "production.sqlite"
        marker.write_bytes(b"production marker")
        for root in (self.data, self.data / "subdir"):
            rejected = self.call("scratch-run", manifest, "--scratch-dir", root, optimize=True)
            self.assertEqual(rejected.returncode, 2, rejected.stderr)
            self.assertIn("permanent data directory", rejected.stderr)
        command = ("scratch-run", manifest, "--scratch-dir", self.root / "scratch")
        lock = self.state / "phase46-scratch-v1/run.lock"
        lock.parent.mkdir(parents=True)
        with exclusive_slot(lock):
            concurrent = self.call(*command, optimize=True)
        self.assertEqual(concurrent.returncode, 2, concurrent.stderr)
        self.assertIn("already running", concurrent.stderr)
        completed = self.call(*command, optimize=True)
        self.assertEqual(completed.returncode, 0, completed.stderr)
        receipt = decode(completed.stdout)
        self.assertEqual(receipt["status"], "completed")
        self.assertEqual(len(receipt["certificates"]), 1)
        database = Path(receipt["database"])
        self.assertTrue(database.is_relative_to(self.root / "scratch"))
        with closing(sqlite3.connect(database)) as db:
            stored = db.execute("SELECT certificate FROM certificates").fetchone()[0]
        self.assertEqual(replay(decode(stored))["status"], "verified")
        self.assertEqual(Path(receipt["certificates"][0]).read_text(encoding="utf-8"), stored)
        duplicate = self.call("scratch-run", manifest, "--scratch-dir", self.root / "another", optimize=True)
        self.assertEqual(duplicate.returncode, 2, duplicate.stderr)
        self.assertIn("duplicate", duplicate.stderr)
        self.assertEqual(list(self.data.iterdir()), [marker])
        self.assertEqual(marker.read_bytes(), b"production marker")
        tampered = decode(stored)
        tampered["result"]["witness"]["count_lower"] += 1
        forged = self.root / "forged.json"
        forged.write_text(encode(tampered), encoding="utf-8")
        optimized = self.call("verify", forged, optimize=True)
        self.assertEqual(optimized.returncode, 2)
        self.assertIn("differs from exact replay", optimized.stderr)

    def test_scratch_certificate_budget(self):
        manifest = self.root / "small-budget.json"
        value = self.manifest()
        value["resource_budget"]["max_certificate_bytes"] = 1024
        manifest.write_text(encode(value), encoding="utf-8")
        completed = self.call("scratch-run", manifest)
        self.assertEqual(completed.returncode, 3, completed.stderr)
        receipt = decode(completed.stdout)
        self.assertEqual(receipt["status"], "certificate_budget_exceeded")
        self.assertEqual(receipt["certificates"], [])
        with closing(sqlite3.connect(receipt["database"])) as db:
            self.assertEqual(db.execute("SELECT count(*) FROM certificates").fetchone()[0], 0)
        claims = self.call("scratch-claims", "list")
        self.assertEqual(decode(claims.stdout)["claims"], [dict(id=receipt["id"], status="unfinished")])
        value["resource_budget"]["max_certificate_bytes"] = 32_768
        manifest.write_text(encode(value), encoding="utf-8")
        retried = self.call("scratch-run", manifest)
        self.assertEqual(retried.returncode, 0, retried.stderr)
        result = decode(retried.stdout)
        self.assertEqual(result["id"], receipt["id"])
        self.assertEqual(len(result["certificates"]), 1)
        self.assertNotEqual(result["database"], receipt["database"])
        self.assertTrue(Path(receipt["database"]).is_file())

    def test_scratch_claim_maintenance_at_capacity(self):
        claim_root = self.state / "phase46-scratch-v1" / "claims"
        claim_root.mkdir(parents=True)
        production_marker = self.data / "untouched"
        production_marker.write_bytes(b"production")
        for index in range(MAX_RUNS_PER_STATE):
            (claim_root / f"{index:064x}").mkdir()
        (claim_root / f"{0:064x}" / "completed").touch()
        (claim_root / f"{1:064x}" / "location").write_text(str(production_marker), encoding="utf-8")
        unknown = claim_root / "leave-alone"
        unknown.touch()
        manifest = self.root / "manifest.json"
        manifest.write_text(encode(self.manifest()), encoding="utf-8")
        full = self.call("scratch-run", manifest, optimize=True)
        self.assertEqual(full.returncode, 2, full.stderr)
        self.assertIn("reached capacity", full.stderr)
        with exclusive_slot(claim_root.parent / "run.lock"):
            blocked = self.call("scratch-claims", "prune-failed")
        self.assertIn("already running", blocked.stderr)
        pruned = self.call("scratch-claims", "prune-failed")
        self.assertEqual(pruned.returncode, 0, pruned.stderr)
        report = decode(pruned.stdout)
        self.assertEqual(len(report["removed"]), MAX_RUNS_PER_STATE - 1)
        self.assertEqual(report["claims"], [dict(id=f"{0:064x}", status="completed")])
        self.assertEqual(report["skipped"], [unknown.name])
        resumed = self.call("scratch-run", manifest)
        self.assertEqual(resumed.returncode, 0, resumed.stderr)
        result = decode(resumed.stdout)
        cleared = self.call("scratch-claims", "clear-scratch-claims")
        self.assertEqual(cleared.returncode, 0, cleared.stderr)
        self.assertEqual(decode(cleared.stdout)["removed"], sorted([f"{0:064x}", result["id"]]))
        self.assertTrue(Path(result["database"]).is_file())
        self.assertTrue(Path(result["certificates"][0]).is_file())
        self.assertEqual(list(claim_root.iterdir()), [unknown])
        self.assertEqual(production_marker.read_bytes(), b"production")

    def test_scratch_rejects_asymptotic_objectives_with_finite_evidence(self):
        path = self.root / "manifest.json"
        for objective in ("infinite_occurrence", "lower_count", "positive_lower_frequency"):
            path.write_text(encode(dict(self.manifest(), objective=objective)), encoding="utf-8")
            rejected = self.call("scratch-run", path, optimize=True)
            self.assertEqual(rejected.returncode, 2, rejected.stderr)
            self.assertIn("requires a finite scratch objective", rejected.stderr)
        self.assertFalse(self.state.exists())

    def test_scratch_accepts_astral_manifests(self):
        cases = [dict(EXAMPLES[LP], justification="\U0001f680" * 1000 + str(index)) for index in range(14)]
        manifest = dict(self.manifest(), objective="positive_lower_frequency", search_domain=dict(adapter=LP, inputs=cases),
                        resource_budget=dict(max_candidates=len(cases), max_wall_seconds=20,
                                             max_certificate_bytes=2_097_152),
                        acceptance_criteria=dict(evidence="Conditional"))
        path = self.root / "astral.json"
        path.write_text(json.dumps(manifest, ensure_ascii=False), encoding="utf-8")
        self.assertLess(path.stat().st_size, 65_536)
        self.assertGreater(len(encode(manifest)), 131_072)
        completed = self.call("scratch-run", path, optimize=True)
        self.assertEqual(completed.returncode, 0, completed.stderr or completed.stdout[:2048])
        receipt = decode(completed.stdout)
        self.assertEqual(receipt["evaluated"], len(cases))
        self.assertEqual(len(receipt["certificates"]), len(cases))

    def test_scratch_parent_checks_worker_certificate_before_publication(self):
        manifest = self.manifest()
        good = self.certificate(HIT)
        manifest["search_domain"]["inputs"].append(dict(EXAMPLES[HIT], stop=1))
        manifest["resource_budget"]["max_candidates"] = 2
        for case, expected in (("bad_id", "invalid worker certificate id"), ("forged", "differs from exact replay")):
            invalid = self.certificate(HIT, stop=1)
            if case == "bad_id":
                invalid["id"] = "F" * 64
            else:
                invalid["result"]["witness"]["count_lower"] += 1
            worker = dict(status="completed", certificates=[good, invalid], rejected=[], evaluated=2)
            with patch.dict(os.environ, self.environment, clear=True), \
                    patch("arithmetic_engine.scratch.source_record", return_value=self.source), \
                    patch("arithmetic_engine.scratch.run_worker", return_value=worker):
                receipt = scratch_run(manifest)
            self.assertEqual(receipt["status"], "worker_failed")
            self.assertIn(expected, receipt["message"])
            self.assertEqual(receipt["certificates"], [])
            self.assertEqual(list(Path(receipt["database"]).parent.glob("*.json")), [])
            with closing(sqlite3.connect(receipt["database"])) as db:
                self.assertEqual(db.execute("SELECT count(*) FROM certificates").fetchone()[0], 0)


if __name__ == "__main__":
    unittest.main()
