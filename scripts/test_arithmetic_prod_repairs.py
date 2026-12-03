"""Phase 44 production regressions using private fixture databases."""

from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from fractions import Fraction
import json
from math import gcd
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
from tempfile import TemporaryDirectory
from threading import Barrier
import tomllib
import unittest
from unittest.mock import patch

import representation_synthesis as toolbox

from arithmetic_engine.analysis import OBJECTIVES
from arithmetic_engine.cli import execution_hash
from arithmetic_engine.dashboard import Dashboard
from arithmetic_engine.ingest import export_snapshot, ingest_snapshot, readonly
from arithmetic_engine.migration import rollback, schema_version
from arithmetic_engine.search import Domain
from arithmetic_engine.sqlite_access import snapshot
from arithmetic_engine.store import Store, incomplete_records
from arithmetic_engine.verifier import PHASE44_CHECKPOINT_CHECKER, certify, digest, encode, read, replay, source_record
from phase44_theta_extension_sol import RECEIPT, receipt


ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "docs/engine/examples"
CLI = ROOT / "scripts/arithmetic_research_engine.py"
THETA = "phi-undilated-order"
LOG = "rational-log"


def theta(d, **parameters):
    return dict(adapter=THETA, input=dict(d=d, **parameters))


class ProductionRepairs(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = source_record()
        cls.execution = execution_hash()

    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.directory = Path(folder.name)
        self.db = self.directory / "research.sqlite"

    def cli(self, *args, code=0):
        env = dict(os.environ, ARITHMETIC_ENGINE_STATE_DIR=str(self.directory / "state"), PYTHONIOENCODING="utf-8")
        process = subprocess.run([sys.executable, "-B", str(CLI), *map(str, args)], env=env, encoding="utf-8",
                                 capture_output=True, timeout=60)
        self.assertEqual(process.returncode, code, process.stderr)
        return json.loads(process.stdout)

    def submit(self, domain, *, path=None, mode=None):
        with Store(path or self.db, journal_mode=mode) as store:
            return store.add_job(domain, self.source, self.execution)

    def test_concurrent_readonly_status_reports_queries_and_dashboard(self):
        domain = Domain(dict(mode="verify", bounds=[theta(d) for d in range(1, 25)]))
        batches = [domain.evaluate(i, self.source, 200_000, 1 << 20) for i in range(domain.count)]
        for mode in ("delete", "wal"):
            with self.subTest(mode=mode):
                path = self.directory / f"{mode}.sqlite"
                job = self.submit(domain, mode=mode, path=path)
                start = Barrier(4)

                def writer():
                    with Store(path) as store:
                        start.wait(timeout=10)
                        for i, batch in enumerate(batches):
                            self.assertTrue(store.publish(job, i, [batch]))

                def reader():
                    dashboard = Dashboard(path, job)
                    start.wait(timeout=10)
                    for _ in range(35):
                        with Store(path, read_only=True) as store, snapshot(store.db):
                            cursor = store.job(job)["cursor"]
                            report = store.report(job, 2)
                            query = store.query(2, identity=job)
                            self.assertEqual(report["cursor"], cursor)
                            self.assertEqual(report["unique_results"], query["candidates_scanned"])
                            self.assertEqual(report["analysis"], query)
                            self.assertEqual(store.db.execute("PRAGMA query_only").fetchone()[0], 1)
                        self.assertLessEqual(cursor, dashboard.snapshot()["progress"]["cursor"])

                with ThreadPoolExecutor(max_workers=4) as pool:
                    futures = [pool.submit(writer)] + [pool.submit(reader) for _ in range(3)]
                    for future in futures:
                        future.result(timeout=45)
                self.assertEqual(self.cli("status", path, job)["cursor"], domain.count)

    def test_busy_retry_and_wal_snapshot_guard(self):
        domain = Domain(dict(mode="verify", bounds=[theta(5)]))
        job = self.submit(domain)
        with Store(self.db) as store:
            self.assertEqual(store.journal_mode, "delete")
        with patch.dict(os.environ, ARITHMETIC_SQLITE_BUSY_TIMEOUT_MS="0"):
            from arithmetic_engine.sqlite_access import retry

            attempts = []

            def initially_busy():
                attempts.append(1)
                if len(attempts) < 3:
                    raise sqlite3.OperationalError("database is locked")
                return 42

            self.assertEqual(retry(initially_busy), 42)
            self.assertEqual(len(attempts), 3)
        copied = self.directory / "sealed.sqlite"
        with Store(self.db, disk_mib=8, journal_mode="wal") as writer:
            self.assertTrue(writer.publish(job, 0, [domain.evaluate(0, self.source, 1, 1 << 20)]))
            resources = writer.job(job)["resources"]
            self.assertGreater(resources["database_files_bytes"]["wal"], 0)
            self.assertGreater(resources["database_files_bytes"]["shm"], 0)
            with self.assertRaisesRegex(ValueError, "capture the WAL"):
                readonly(self.db, sealed=True)
            export_snapshot(self.db, copied)
            with closing(readonly(copied, sealed=True)) as reader:
                self.assertEqual(reader.execute("PRAGMA journal_mode").fetchone()[0], "delete")
                self.assertEqual(reader.execute("SELECT cursor FROM jobs").fetchone()[0], 1)
            self.assertEqual(writer.checkpoint(), (0, 0, 0))
            self.assertEqual(Path(str(self.db) + "-wal").stat().st_size, 0)
        with Store(self.db) as store:
            self.assertEqual(store.journal_mode, "wal")
        self.cli("migrate-db", self.db, "--journal-mode", "delete")
        with Store(self.db) as store:
            self.assertEqual(store.journal_mode, "delete")

    def test_targeted_theta_retry_keeps_original_enumeration_and_evaluations(self):
        specimens = [theta(5), theta(1_001_155), theta(3), theta(1_001_755)]
        job = self.submit(Domain(dict(mode="verify", bounds=specimens)))
        before = self.cli("run", self.db, "--job", job, "--quiet", code=3)
        self.assertEqual((before["status"], before["cursor"], before["unique_results"]),
                         ("domain_enumerated_unevaluated", 4, 2))
        self.assertEqual(before["stats"]["generated"], 4)
        failures = before["incomplete_evaluations"]
        self.assertEqual(Dashboard(self.db, job).snapshot()["progress"]["incomplete_evaluations"][0]["input_exact"],
                         '{"d":1001155}')
        for failure, index, half in zip(failures, (1, 3), (200_230, 200_350), strict=True):
            self.assertEqual(failure["work_unit_index"], index)
            self.assertEqual(failure["input_json"], specimens[index]["input"])
            self.assertEqual(failure["candidate_key"], digest([THETA, specimens[index]["input"]]))
            self.assertEqual(failure["required_resource_json"], dict(d=specimens[index]["input"]["d"], half_period=half,
                                                                    configured_max_half_period=200_000))
            self.assertIn("half-period", failure["failure_reason"])
            self.assertEqual(failure["retry_status"], "pending")
        self.cli("ops", "export-report", self.db, "--out", self.directory / "handoff")
        exported = read(self.directory / "handoff.json")
        self.assertEqual(exported["databases"][0]["jobs"][0]["incomplete_evaluations"], failures)
        with Store(self.db, read_only=True) as store:
            original = {row[0] for row in store.db.execute("SELECT id FROM candidates")}
        after = self.cli("retry-incomplete", self.db, "--job", job, "--max-half-period", 250_000, "--memory-mb", 512)
        self.assertEqual((after["status"], after["cursor"], after["stats"]["generated"], after["stats"]["verified"]),
                         ("completed", 4, 4, 4))
        self.assertEqual(after["detail"]["evaluations_retried"], 2)
        self.assertEqual(after["incomplete_evaluations"], [])
        with Store(self.db, read_only=True) as store:
            self.assertEqual({row["retry_status"] for row in incomplete_records(store.db, job, unresolved=False)}, {"resolved"})
            new = [json.loads(row[1]) for row in store.db.execute("SELECT id,certificate FROM candidates") if row[0] not in original]
            self.assertEqual({cert["input"]["d"] for cert in new}, {1_001_155, 1_001_755})
            for certificate in new:
                self.assertEqual(replay(certificate)["status"], "verified")

    def test_byte_limit_persists_exact_identity_before_advancing_cursor(self):
        job = self.submit(Domain(dict(mode="verify", bounds=[theta(5)])))
        stopped = self.cli("run", self.db, "--job", job, "--quiet", "--certificate-bytes", 100, code=3)
        failure, = stopped["incomplete_evaluations"]
        self.assertEqual((stopped["cursor"], failure["input_json"], failure["error_type"]), (0, {"d": 5}, "CertificateLimit"))
        required = failure["required_resource_json"]["minimum_exclusive_certificate_budget_bytes"]
        after = self.cli("retry-incomplete", self.db, "--job", job, "--certificate-budget-bytes", required)
        self.assertEqual((after["cursor"], after["unique_results"], after["incomplete_evaluations"]), (0, 1, []))
        self.assertEqual(self.cli("run", self.db, "--job", job, "--quiet")["status"], "completed")

    def test_independent_theta_receipt_and_engine_replay(self):
        result = receipt()
        self.assertEqual(result, read(RECEIPT))
        for row in result["cases"]:
            with self.subTest(d=row["d"]):
                certificate = certify(THETA, dict(d=row["d"], max_half_period=250_000), self.source)
                self.assertEqual(replay(certificate)["status"], "verified")
                witness = json.loads(encode(certificate["result"]))
                for key in ("radix_order", "half_period", "half_period_drift", "exact_normality_order", "word_counts"):
                    self.assertEqual(witness[key], row[key])
                self.assertEqual(witness["theorem_ids"], ["GF-290"])

    def test_phase43_adapters_use_exact_registered_ids(self):
        expected = {
            "mixed-degree-word-law": ["GF-289"], THETA: ["GF-290"], "euler-poly-operator": ["GF-290"],
            "increment-doubling": ["GF-297", "GF-298"], "legendre-window": ["GF-284"],
            "ln2-transition-menu": ["GF-283"], "ln2-twelve-node-endpoint": ["GF-283"],
        }
        registry = tomllib.loads((ROOT / "docs/registry/GF.toml").read_text(encoding="utf-8"))
        registered = {entry["id"] for entry in registry["result"]}
        for row in read(EXAMPLES / "phase43-discovery.json")["bounds"]:
            result = certify(row["adapter"], row["input"], self.source)["result"]
            self.assertEqual(result["theorem_ids"], expected[row["adapter"]])
            self.assertTrue(set(result["theorem_ids"]) <= registered)
            self.assertTrue(result["verified_hypotheses"])
            self.assertIn("scope_kind", result)
            if row["adapter"] == "euler-poly-operator":
                self.assertEqual(result["barrier_ids"], ["BA-139"])

    def test_mixed_clocks_domain_and_exact_pruning(self):
        config = read(EXAMPLES / "mixed-clocks-v2.json")
        denoms = config["bounds"]["axes"]["d"]
        self.assertGreater(len(denoms), 4)
        self.assertTrue(all(d > 1 and gcd(d, 2) == 1 for d in denoms))
        domain = Domain(config)
        job = self.submit(domain)
        report = self.cli("run", self.db, "--job", job, "--quiet", "--workers", 2)
        self.assertEqual(report["cursor"], domain.count)
        self.assertEqual(report["pruned_by_theorem"], {"GF-289": len(denoms)})
        self.assertGreater(report["unique_results"], 0)
        with Store(self.db) as store:
            covered = store.query(1, identity=job)["coverage"][job]
            self.assertEqual(covered["by_support_size"]["2"]["completed"], domain.count)
        for d in denoms:
            fixed = config["bounds"]["fixed"]
            streams = config["bounds"]["axes"]["streams"][-1]
            result = certify("mixed-degree-word-law", dict(fixed, d=d, streams=streams), self.source)["result"]
            self.assertLess(result["exact_word_uniformity_order"], 2)

    def test_separated_cached_equivalence_including_schedule_constraints(self):
        for bands in ([], [3]):
            with self.subTest(zero_bands=bands):
                snapshots = []
                rref_calls = []
                for mode in ("exhaustive", "separated_cached"):
                    config = dict(mode="log", enumeration_mode=mode, bounds=dict(
                        alphabet=dict(nodes=["-15/16", "-7/8", "-3/4", "-1/2"]), targets=[{}, "ln 2"],
                        support=[3, 3], orders=[0, 1], coefficients=list(range(-4, 5)), slopes=[1, 2],
                        schedules={"3": [[1, 2, 1]]}, zero_bands=bands, evaluation=dict(N=2, max_cutoff=4)))
                    domain = Domain(config)
                    path = self.directory / f"{mode}-{len(bands)}.sqlite"
                    job = self.submit(domain, path=path)
                    with Store(path) as store, patch.object(toolbox, "reduced_rows", wraps=toolbox.reduced_rows) as reduce:
                        for i in range(domain.count):
                            store.publish(job, i, [domain.evaluate(i, self.source, 200_000, 16 << 20)])
                        rref_calls.append(reduce.call_count)
                        report = store.report(job, 0, include_frontier=True)
                        certificates = [tuple(row) for row in store.db.execute("SELECT id,certificate FROM candidates ORDER BY id")]
                        self.assertGreater(len(certificates), 0)
                        for identity, raw in certificates:
                            self.assertEqual(replay(json.loads(raw))["id"], identity)
                        snapshots.append((report["status"], report["cursor"], report["total"], report["stats"],
                                          report["unique_results"], report["pareto_frontier"], certificates,
                                          report["analysis"]["coverage"][job]))
                self.assertEqual(*snapshots)
                if not bands:
                    self.assertLess(rref_calls[1], rref_calls[0])

    def test_full_database_query_finds_non_frontier_window(self):
        presets = [dict(adapter=LOG, input=dict(nodes=["-1/2"], slopes=[1]))] * 103
        job = self.submit(Domain(dict(mode="verify", bounds=presets)))

        def metric(unit, direction, number):
            return dict(unit=unit, direction=direction, bounds=[number, number])

        def profile(name, **objectives):
            return dict(profile=name, evidence="Finite certificate" if name.startswith("finite/") else "Paper proof",
                        normalization=name, objectives=objectives)

        certificate = dict(adapter=LOG, source_revision=self.source,
                           input=dict(target={"2": "1"}, b=2, nodes=["-1/2"], coefficients=[-1], slopes=[1], window_cap=64),
                           result=dict(status="exact_identity_verified", mathematical_evidence="Finite certificate",
                                       theorem_ids=["GF-235"], missing_hypotheses=[], finite_window=12,
                                       pre_clearing=dict(unshifted_radix_depth=20), actual_precision_bits=[12, 12],
                                       usable_post_clearing_window=0, profiles=[]))
        with Store(self.db) as store:
            for i in range(101):
                candidate = dict(certificate, id=f"{i:064x}")
                candidate["result"]["profiles"] = [profile("finite/radix=2/shift=0/window-cap=64",
                    support=metric("scheduled nodes", "min", 1), shifted_denominator_log=metric("nats", "min", 20))]
                if i == 0:
                    candidate["result"]["profiles"].extend([
                        profile("asymptotic/full-off-radix/radix=2/excluded=[]/precision/actual",
                                denominator_rate=metric("nats per bit, actual precision, enclosed", "min", "1/15")),
                        profile("asymptotic/good-primes/radix=2/excluded=[3]/precision/actual",
                                denominator_rate=metric("nats per bit, actual precision, enclosed", "min", "1/16")),
                    ])
                store.publish(job, i, [({}, [(candidate, None)])])
            pos = "f" * 64
            candidate = dict(certificate, id=pos, input=dict(certificate["input"], window_cap=128), result=dict(
                certificate["result"], profiles=[], pre_clearing=dict(unshifted_radix_depth=10), actual_precision_bits=[12, 12],
                usable_post_clearing_window=2))
            store.publish(job, 101, [({}, [(candidate, None)])])
            store.publish(job, 102, [({}, [(certify(THETA, {"d": 5}, self.source), None)])])
            highlights = store.report(job, 100, include_analysis=False)["highlights"]
            self.assertNotIn(pos, {entry["id"] for entry in highlights})
        analysis = self.cli("query", self.db, "--limit", 2)
        self.assertEqual(analysis["candidates_scanned"], 103)
        self.assertEqual(analysis["positive_usable_post_clearing_window_count"], 1)
        self.assertEqual(analysis["positive_usable_post_clearing_window_leaders"][0]["leaders"][0]["id"], pos)
        negative, = [group for group in analysis["best_signed_precision_minus_clearing_margins"]
                     if group["definition"] == "radix=2/cap=64"]
        self.assertEqual(Fraction(negative["leaders"][0]["bounds"][0]), -8)
        self.assertEqual(set(analysis["objective_rankings"]), set(OBJECTIVES))
        for rankings in analysis["objective_rankings"].values():
            self.assertTrue(rankings)
            for group in rankings:
                self.assertTrue({"scope_kind", "unit", "evidence_class"} <= group.keys())
                self.assertTrue(all("input" in row for row in group["leaders"]))
        benchmark = analysis["benchmark_comparisons"]
        self.assertEqual({row["benchmark"] for row in benchmark}, {"BC-09", "BC-24", "BC-26", "BF-23"})
        self.assertTrue(any(entry["comparison"] == "below baseline" for row in benchmark for entry in row["observed_leaders"]))
        self.assertEqual(analysis["coverage"][job]["by_support_size"]["1"]["completed"], 103)
        self.assertEqual(analysis["coverage"][job]["by_schedule_family"]["common-cutoff"]["remaining"], 0)

    def test_schema_three_snapshot_replays_and_reissues_pinned_checker(self):
        domain = Domain(dict(mode="verify", bounds=[theta(5)]))
        original = dict(self.source, checker_sha256=PHASE44_CHECKPOINT_CHECKER)
        certificate = certify(THETA, {"d": 5}, original)
        certificate["result"]["theorem_ids"] = []
        del certificate["result"]["scope_kind"]
        with Store(self.db) as store:
            job = store.add_job(domain, original, self.execution)
            store.publish(job, 0, [({}, [(certificate, None)])])
            rollback(store.db, 3)
        self.assertEqual(replay(certificate)["status"], "verified")
        sealed = self.directory / "schema-three.sqlite"
        export_snapshot(self.db, sealed)
        with Store(sealed, read_only=True) as store:
            self.assertEqual(schema_version(store.db), 3)
            self.assertEqual(store.report(job, 1)["status"], "completed")
        with Store(self.directory / "reissued.sqlite") as destination:
            result = ingest_snapshot(sealed, destination)
            self.assertEqual(result["counts"]["compatible_checker_replays"], 1)
            self.assertEqual(result["highlights"][0]["theorem_ids"], ["GF-290"])
        certificate["result"]["exact_normality_order"] = 7
        with self.assertRaisesRegex(ValueError, "differs from exact replay"):
            replay(certificate)


if __name__ == "__main__":
    unittest.main()
