"""Operational regressions in private temporary databases."""

import json
import os
from pathlib import Path
import shlex
from socket import gethostname
import subprocess
import sys
import tempfile
from time import time_ns
import unittest
from urllib.request import urlopen

from arithmetic_engine.cli import LEGACY_EXECUTION_HASHES
from arithmetic_engine.migration import SCHEMA_VERSION, rollback, schema_version
from arithmetic_engine.runtime import Registry, SECOND, assess, process_identity
from arithmetic_engine.search import Domain
from arithmetic_engine.store import Store
from arithmetic_engine.verifier import certify, encode, read, replay, source_record

CLI = Path(__file__).with_name("arithmetic_research_engine.py").resolve()
LOG = dict(mode="log", bounds=dict(
    alphabet=dict(nodes=["-15/16", "-7/8", "-3/4", "-1/2"]),
    targets=[{}], support=[3, 3], coefficients=list(range(-4, 5)),
    evaluation=dict(N=1, max_cutoff=4)))
EXAMPLES = CLI.parents[1] / "docs/engine/examples"
GAUSSIAN_LIMIT = dict(adapter="gaussian-arctangent", input=dict(target="pi/4", nodes=["1/2"], coefficients=[4097]))
SMALL = dict(adapter="rational-log", input=dict(target="ln 3/2", nodes=["1/2"], coefficients=[1], slopes=[1], N=1))


class ResourceRecoveryTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.directory = Path(directory.name)
        self.registry = Registry(self.directory / "private state")
        self.env = dict(os.environ, ARITHMETIC_ENGINE_STATE_DIR=str(self.registry.directory), PYTHONIOENCODING="utf-8")
        self.config = self.directory / "log.json"
        self.config.write_text(encode(LOG), encoding="utf-8")

    def command(self, *args):
        return [sys.executable, "-B", str(CLI), *map(str, args)]

    def invoke(self, *args, code=0):
        completed = subprocess.run(self.command(*args), capture_output=True, text=True, encoding="utf-8", timeout=45,
                                   env=self.env)
        self.assertEqual(completed.returncode, code, completed.stderr)
        return json.loads(completed.stdout)

    def certificate_budget(self):
        source = source_record()
        rows = [Domain(LOG).evaluate(i, source, 200_000, 16 << 20)[1] for i in range(4)]
        budget = max(len(encode(cert).encode("utf-8")) for unit in rows for cert, _ in unit) + 1
        self.assertTrue(any(sum(len(encode(cert).encode("utf-8")) for cert, _ in unit) >= budget
                            for unit in rows))
        return budget

    def submit(self, name, spec=None):
        db = self.directory / (name + ".sqlite")
        config = self.config
        if spec is not None:
            config = self.directory / (name + ".json")
            config.write_text(encode(spec), encoding="utf-8")
        job = self.invoke("submit", db, config)["job"]
        return db, job, config

    def exact_receipt(self, path, job):
        with Store(path, read_only=True) as store:
            report = store.report(job, 0, include_frontier=True)
            certs = [tuple(row) for row in store.db.execute("""SELECT c.id,c.certificate,j.label
                FROM candidates c JOIN job_candidates j ON j.candidate=c.id
                WHERE j.job=? ORDER BY c.id""", (job,))]
            for candidate, certificate, _ in certs:
                self.assertEqual(replay(json.loads(certificate))["id"], candidate)
            return (report["cursor"], report["total"], report["sub_offset"], report["unique_results"],
                    report["stats"], report["pareto_frontier"], certs)

    def test_log_output_budget_recovers(self):
        budget = self.certificate_budget()
        reference, reference_job, _ = self.submit("reference")
        self.invoke("run", reference, "--quiet")
        db, job, _ = self.submit("recovery")
        result = self.invoke("run", db, "--quiet", "--batch", 4, "--workers", 2, "--certificate-bytes", budget)
        self.assertEqual((result["status"], result["cursor"], result["sub_offset"]), ("completed", 4, 0))
        resources = result["resources"]
        self.assertEqual((resources["configured_batch_size"], resources["effective_batch_size"]), (4, 1))
        self.assertEqual(resources["adaptive_recovery_count"], 2)
        self.assertGreater(resources["subdivision_count"], 0)
        self.assertEqual(self.exact_receipt(reference, reference_job), self.exact_receipt(db, job))

    def test_batch_only_downshift_keeps_whole_unit_checkpoints(self):
        spec = dict(mode="verify", bounds=[SMALL]*4)
        source = source_record()
        budget = len(encode(certify(SMALL["adapter"], SMALL["input"], source)).encode("utf-8")) + 1
        db, job, _ = self.submit("batch-only", spec)
        result = self.invoke("run", db, "--quiet", "--batch", 4, "--certificate-bytes", budget)
        resources = result["resources"]
        self.assertEqual((resources["effective_batch_size"], resources["adaptive_recovery_count"],
                          resources["subdivision_count"]), (1, 2, 0))
        self.assertEqual((result["status"], result["cursor"], result["unique_results"]), ("completed", 4, 1))
        self.assertEqual(result["stats"]["generated"], 4)
        self.exact_receipt(db, job)

    def test_single_work_unit_subdivision_interrupt_and_resume(self):
        budget = self.certificate_budget()
        reference, reference_job, _ = self.submit("single-reference")
        self.invoke("run", reference, "--quiet")
        db, job, _ = self.submit("checkpoint")
        # Read the first committed partial rank, then issue the same token-bound
        # cooperative request used on Windows. The separate ops test sends Linux SIGTERM.
        token = "a" * 32
        with subprocess.Popen(self.command("run", db, "--job", job, "--run-id", token, "--batch", 1,
                                           "--certificate-bytes", budget), stdout=subprocess.PIPE,
                              stderr=subprocess.PIPE, text=True, encoding="utf-8", env=self.env) as process:
            try:
                self.assertIn("rank ", process.stderr.readline())
                self.registry.path(token, ".stop").touch()
                _, stderr = process.communicate(timeout=30)
                self.assertEqual(process.returncode, 130, stderr)
            finally:
                if process.poll() is None:
                    process.kill()
        stopped = self.invoke("status", db, job)
        self.assertEqual((stopped["status"], stopped["cursor"], stopped["stop_reason"]),
                         ("interrupted", 0, "operator_stop"))
        self.assertGreater(stopped["sub_offset"], 0)
        self.assertGreater(stopped["unique_results"], 0)
        with Store(db) as store, self.assertRaisesRegex(ValueError, "whole work-unit checkpoints"):
            rollback(store.db, 2)
        self.invoke("ops", "resume", db, "--job", job, "--quiet")
        self.assertEqual(self.exact_receipt(reference, reference_job), self.exact_receipt(db, job))

    def test_indivisible_certificate_has_specific_resume_command(self):
        db, job, _ = self.submit("irreducible")
        stopped = self.invoke("run", db, "--quiet", "--batch", 1, "--certificate-bytes", 100, code=3)
        self.assertEqual((stopped["status"], stopped["cursor"], stopped["unique_results"]),
                         ("resource_limited", 0, 0))
        self.assertEqual(stopped["stop_reason"], "certificate_output_budget")
        self.assertEqual(stopped["detail"]["byte_budget"], 100)
        args = shlex.split(stopped["suggested_resume_command"])
        self.assertIn(str(db), args)
        self.assertIn(job, args)
        self.assertEqual(int(args[args.index("--certificate-bytes") + 1]), stopped["detail"]["certificate_bytes"] + 1)
        reported = self.invoke("resources", db, job)
        settings = reported["resources"]
        self.assertEqual(settings["per_process_memory_bytes"] * 2, settings["total_memory_bytes"])
        self.assertEqual(settings["database_bytes"], sum(settings["database_files_bytes"].values()))
        self.assertEqual(settings["disk_headroom_bytes"], settings["disk_budget_bytes"] - settings["database_bytes"])
        self.assertEqual(settings["candidate_evaluation_limits"]["domain"]["max_cutoff"], 4)
        self.assertEqual(self.invoke("ops", "resume", db, "--job", job, "--quiet",
                                     "--certificate-bytes", self.certificate_budget())["status"], "completed")

    def test_domain_enumerated_with_real_checker_limit_and_retry(self):
        db, job, _ = self.submit("evaluation", dict(mode="verify", bounds=[GAUSSIAN_LIMIT]))
        self.assertEqual(self.invoke("status", db, job)["status"], "queued")
        for args in (("run", db), ("ops", "resume", db, "--job", job, "--retry-unevaluated")):
            result = self.invoke(*args, "--quiet", code=3)
            self.assertEqual((result["status"], result["cursor"], result["total"]),
                             ("domain_enumerated_unevaluated", 1, 1))
            self.assertTrue(result["domain_enumerated"])
            self.assertFalse(result["evaluation_completed"])
            self.assertEqual(result["stop_reason"], "candidate_evaluation_limit")
            self.assertIn("Gaussian cleared exponent budget exceeded", result["detail"]["evaluation_limits_reached"])
            self.assertIn("--retry-unevaluated", result["suggested_resume_command"])
            self.assertEqual(result["stats"]["generated"], 1)
        with Store(db) as store:
            self.assertEqual(len(list(store.deferred(job))), 1)

    def test_legacy_readonly_and_execution_compatible_resume(self):
        db, _, _ = self.submit("legacy")
        with Store(db) as store:
            job = store.add_job(Domain(LOG), source_record(), LEGACY_EXECUTION_HASHES[0])
            store.publish(job, 0, [Domain(LOG).evaluate(0, source_record(), 200_000, 16 << 20)])
            rollback(store.db, 2)
        for version in (2, 1):
            before = db.read_bytes()
            result = self.invoke("report", db, job)
            self.assertEqual((result["status"], result["cursor"]), ("interrupted", 1))
            self.assertTrue(result["detail"]["message"])
            self.assertEqual(db.read_bytes(), before)
            if version == 2:
                self.assertEqual(self.invoke("migrate-db", db, "--rollback", "--to", 1)["schema_version"], 1)
        self.assertEqual(self.invoke("ops", "resume", db, "--job", job, "--quiet")["status"], "completed")
        with Store(db, read_only=True) as store:
            self.assertEqual(schema_version(store.db), SCHEMA_VERSION)
            self.assertEqual(store.db.execute("PRAGMA foreign_key_check").fetchall(), [])

    def test_stale_dead_pid_can_be_cleaned_and_resumed(self):
        db, job, _ = self.submit("stale")
        process = subprocess.Popen([sys.executable, "-B", "-c", "pass"], env=self.env)
        process.wait(timeout=10)
        record = dict(pid=process.pid, start="expired", command=[], cwd=str(self.directory), kind="search",
                      db=str(db), job=job, run_id="c"*32, host=gethostname(), managed=True)
        with Store(db) as store:
            store.claim(job, record, {})
        self.registry.save(record)
        self.assertEqual(assess(record), "gone")
        listed = self.invoke("ops", "ps", "--clean")
        self.assertEqual((listed[0]["status"], listed[0]["stop_reason"]), ("stale", "stale_execution"))
        self.assertEqual(self.invoke("ops", "ps"), [])
        with Store(db, read_only=True) as store:
            self.assertEqual(store.job(job, inspect=False)["status"], "stale")
        self.assertEqual(self.invoke("ops", "resume", db, "--all-incomplete", "--quiet")["status"], "completed")

    def test_replacement_lease_fences_old_checkpoints_and_heartbeats(self):
        db, job, _ = self.submit("fenced")
        expired = dict(pid=2**30, start="expired", command=[], cwd=str(self.directory), kind="search",
                       db=str(db), job=job, run_id="d"*32, host=gethostname(), managed=True)
        replacement = dict(expired, run_id="e"*32)
        with Store(db) as store:
            store.claim(job, expired, {})
            store.claim(job, replacement, {})
            counts, results = Domain(LOG).evaluate(0, source_record(), 200_000, 16 << 20)
            self.assertFalse(store.publish(job, 0, [(counts, results)], run_id=expired["run_id"]))
            with self.assertRaisesRegex(ValueError, "no longer owns"):
                store.heartbeat(job, expired["run_id"], {})
            self.assertTrue(store.publish(job, 0, [(counts, results)], run_id=replacement["run_id"]))
            self.assertEqual(store.job(job, inspect=False)["cursor"], 1)

    def test_too_small_disk_reports_resume_budget(self):
        db, job, _ = self.submit("disk", dict(mode="verify", bounds=[SMALL]))
        with Store(db) as store, store.db:
            store.db.execute("CREATE TABLE reserve_fixture (value BLOB)")
            store.db.execute("INSERT INTO reserve_fixture VALUES(zeroblob(350000))")
        result = self.invoke("run", db, "--quiet", "--disk-mib", 1, code=3)
        self.assertEqual((result["status"], result["stop_reason"], result["cursor"]),
                         ("resource_limited", "disk_budget", 0))
        self.assertIn("--disk-mib 2", result["suggested_resume_command"])
        self.assertEqual(self.invoke("ops", "resume", db, "--job", job, "--quiet", "--disk-mib", 2)["status"],
                         "completed")

    def test_ops_stop_refuses_unrelated_python_even_with_real_start_token(self):
        db, job, _ = self.submit("unrelated")
        with subprocess.Popen([sys.executable, "-B", "-c", "from time import sleep; sleep(60)"], env=self.env) as other:
            try:
                start, command, cwd = process_identity(other.pid)
                record = dict(pid=other.pid, start=start, command=command, cwd=str(cwd or Path.cwd()),
                              kind="search", db=str(db), job=job, run_id="b"*32,
                              host=gethostname(), managed=True)
                with Store(db) as store:
                    store.claim(job, record, {})
                self.registry.save(record)
                refusal = self.invoke("ops", "stop", "--pid", other.pid, code=3)
                self.assertIn("refused to signal", refusal["jobs"][0]["error"])
                self.assertIsNone(other.poll())
            finally:
                other.terminate()

    def test_ops_start_ps_stop_resume_and_export(self):
        fixture = read(EXAMPLES / "regressions.json")["bounds"][4]
        db, job, config = self.submit("background", dict(mode="verify", bounds=[fixture]*4096))
        log = self.directory / "coordinator.log"
        started = self.invoke("ops", "start", db, config, "--batch", 1, "--log", log)
        try:
            self.assertEqual((started["job"], started["log"]), (job, str(log)))
            self.assertIn("ops ps", started["monitor"])
            listing = self.invoke("ops", "--state-dir", self.registry.directory, "ps")
            active, = listing
            self.assertEqual((active["pid"], active["identity"], active["status"]),
                             (started["pid"], "verified", "running"))
            self.assertIsInstance(active["heartbeat_age_seconds"], int)
            status = self.invoke("status", db, job)
            self.assertTrue(status["coordinator_started_at"])
            self.assertIsNotNone(status["last_heartbeat_at"])
            self.assertIsNotNone(status["last_committed_at"])
            self.assertEqual(set(status["processing_rate"]), {"committed_units_per_second", "rolling_units_per_second"})
            record, = self.registry.records("search")
            self.assertEqual(assess(dict(record, start="wrong-start-token")), "mismatch")
            # Simulate heartbeat expiry while the PID and start token still match.
            with Store(db) as store, store.db:
                store.db.execute("UPDATE job_runtime SET last_heartbeat_at=? WHERE job=?",
                                 (time_ns() - 60*SECOND, job))
                self.assertEqual(store.job(job)["status"], "stale")
            stopped = self.invoke("ops", "stop", "--job", job)["jobs"][0]
            self.assertEqual(stopped["status"], "interrupted")
            self.assertEqual(stopped["stop_reason"], "sigterm" if sys.platform.startswith("linux") else "operator_stop")
            self.assertGreater(stopped["cursor"], 0)
        finally:
            if self.registry.path(started["run_id"], ".json").exists():
                self.invoke("ops", "stop", "--all")
        resumed = self.invoke("ops", "resume", db, "--job", job, "--max-tasks", 1, "--quiet", code=3)
        self.assertEqual((resumed["status"], resumed["cursor"]), ("paused", stopped["cursor"] + 1))
        second, second_job, _ = self.submit("secondary")
        destination = self.directory / "consolidated"
        exported = self.invoke("ops", "export-report", db, second, "--out", destination)
        report = json.loads(Path(exported["json"]).read_text(encoding="utf-8"))["databases"]
        self.assertEqual([source["jobs"][0]["id"] for source in report], [job, second_job])
        self.assertTrue(report[0]["jobs"][0]["pareto_frontier"])
        markdown = Path(exported["markdown"]).read_text(encoding="utf-8")
        for value in (job, second_job, "paused", "queued", "ops resume", "Pareto frontier"):
            self.assertIn(value, markdown)

    def test_dashboard_registry_and_http_resources(self):
        db, job, _ = self.submit("dashboard")
        with subprocess.Popen(self.command("dashboard", db, job, "--port", 0), stdout=subprocess.PIPE,
                              stderr=subprocess.PIPE, text=True, encoding="utf-8", env=self.env) as server:
            try:
                url = server.stdout.readline().strip().removeprefix("Dashboard listening on ")
                self.assertTrue(url.startswith("http://127.0.0.1:"), url)
                listed, = self.invoke("ops", "dashboards")
                self.assertEqual((listed["pid"], listed["port"], listed["identity"]),
                                 (server.pid, int(url.rsplit(":", 1)[1]), "verified"))
                with urlopen(url + "/api/frontier", timeout=5) as reply:
                    status = json.load(reply)["progress"]
                self.assertEqual((status["status"], status["resources"]["settings_source"]), ("queued", "defaults"))
            finally:
                server.terminate()
        stale, = self.invoke("ops", "dashboards", "--clean")
        self.assertEqual(stale["status"], "stale")
        self.assertEqual(self.invoke("ops", "dashboards"), [])
