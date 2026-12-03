"""End-to-end and adversarial checks for Phase 44 Track T."""

import ast
from contextlib import closing
from copy import deepcopy
from fractions import Fraction as F
from http.client import HTTPConnection
from http.server import HTTPServer
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
from tempfile import TemporaryDirectory
from threading import Thread
import unittest
from unittest.mock import patch

from arithmetic_engine.dashboard import MultiDashboard, dashboard_options, make_handler, serve_dashboard
from arithmetic_engine.discovery import PHASE44_ADAPTERS
from arithmetic_engine.log_nullspace import chamber_schedules
from arithmetic_engine.phase44 import polynomial_phase
from arithmetic_engine.proof_accessibility import ProofFrontier, profiles
from arithmetic_engine.runtime import Registry
from arithmetic_engine.search import Domain
from arithmetic_engine.verifier import certify, decode, encode, fingerprint, read, replay


SCRIPTS = Path(__file__).resolve().parent
EXAMPLES = SCRIPTS.parent / "docs/engine/examples"
ENGINE = SCRIPTS / "arithmetic_research_engine.py"
ORDER = "order-extension-synthesis"
POLY = "polynomial-phase-order"
BALANCE = "arithmetic-balance-certificate"
SIEVE = "finite-family-sieve"
EXCLUSION = "log-system-exclusion"


class Phase44Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = dict(checker_sha256=fingerprint(), revision="e"*40, dirty_scripts=False)

    def certificate(self, adapter, spec):
        return decode(encode(certify(adapter, spec, self.source)))

    def test_all_phase44_checker_sources_remain_exact(self):
        files = ["phase44_arithmetic_balance_sol", "phase44_order_extension_sol", "phase44_wildcard_sol",
                 "arithmetic_engine/phase44", "arithmetic_engine/phase44_balance",
                 "arithmetic_engine/log_nullspace", "arithmetic_engine/proof_accessibility"]
        for name in files:
            with self.subTest(module=name):
                root = ast.parse((SCRIPTS / f"{name}.py").read_bytes())
                for node in ast.walk(root):
                    if isinstance(node, ast.Constant):
                        self.assertNotIsInstance(node.value, (float, complex))
                    elif isinstance(node, ast.Name):
                        self.assertNotIn(node.id, {"float", "complex"})
                    elif isinstance(node, ast.Attribute):
                        self.assertNotIn(node.attr, {"float", "complex"})
                    elif isinstance(node, ast.alias):
                        self.assertFalse({node.name, node.asname} & {"float", "complex"})

    def test_frontier_preserves_incomparable_paths_and_ignores_user_claims(self):
        spec = dict(target="ln 2", b=2)
        base = dict(status="exact_identity_verified", missing_hypotheses=["all-scale law"])
        reports = []
        for condition, conclusion in (("valid_actual_precision", "finite approximation"),
                                      ("verified_first_order_carry_identity", "carry formula")):
            report = profiles("rational-log", spec, dict(base, proof_conditions=[condition],
                                                          supported_conclusions=[conclusion]))[1]
            reports.append(report)
        frontier = ProofFrontier()
        for i, profile in enumerate(reports, 1):
            frontier.add(str(i), BALANCE, profile, encode(profile["scope"]))
        self.assertEqual(len(frontier.rows()), 2)
        dominant = deepcopy(reports[0])
        dominant["hypothesis_vector"].update(reports[1]["hypothesis_vector"])
        dominant["hypothesis_vector"]["valid_actual_precision"] = "verified"
        dominant["supported_conclusions"] = sorted(set(reports[0]["supported_conclusions"] + reports[1]["supported_conclusions"]))
        frontier.add("3", BALANCE, dominant, encode(dominant["scope"]))
        frontier.add("4", BALANCE, dict(dominant, scope=dict(dominant["scope"], radix=3)), "different radix")
        self.assertEqual({r["candidate"] for r in frontier.rows()}, {"3", "4"})
        with self.assertRaises(ValueError):
            self.certificate(BALANCE, dict(kind="ln2-taylor", length=3, proof_conditions=["parameterized_uniformity_certificate"]))

    def test_order_extension_duals_countermodels_and_basis(self):
        for base, order, expected in ((2, 4, 4), (3, 2, 4), (3, 3, 12)):
            c = self.certificate(ORDER, dict(base=base, order=order))
            w = c["result"]["witness"]
            self.assertEqual(w["full_basis_dimension"], expected)
            self.assertEqual(w["remaining_basis_dimension"], expected)
            self.assertEqual(w["solver_receipt"]["status"], "countermodel")
            self.assertTrue(all(x is None for x in w["implied_frequencies"]))
            self.assertEqual(sum(map(F, w["model_frequencies"][str(order)])), 1)
            with patch("phase44_order_extension_sol.OrderExtension.solve", side_effect=AssertionError("LP rerun")):
                self.assertEqual(replay(c)["status"], "verified")
            forged = deepcopy(c)
            forged["result"]["witness"]["solver_receipt"]["point"] = {}
            with self.assertRaisesRegex(ValueError, "Farkas|countermodel"):
                replay(forged)

        for equations, status in (([(0, "1/4")], "uniform-forced"), ([(0, "1/8")], "uniform-excluded"),
                                  ([(0, "-1")], "infeasible")):
            c = self.certificate(ORDER, dict(base=2, order=2, equalities=[
                dict(coefficients={str(i): 1}, rhs=rhs) for i, rhs in equations]))
            r = c["result"]["witness"]["solver_receipt"]
            self.assertEqual(r["status"], status)
            self.assertEqual(replay(c)["status"], "verified")
            if r["dual"]:
                r["dual"] = {}
                with self.assertRaisesRegex(ValueError, "Farkas"):
                    replay(c)
        c = self.certificate(ORDER, dict(base=2, order=2, lower=["1/3", "2/3"]))
        self.assertEqual(c["result"]["witness"]["solver_receipt"]["status"], "uniform-excluded-by-lower")
        self.assertEqual(replay(c)["status"], "verified")

    def test_width_uniformity_is_a_lower_bound_and_bias_is_exact(self):
        uniform = self.certificate(ORDER, dict(base=2, order=2, period=[0, 0, 1, 1]))["result"]["witness"]
        exact = self.certificate(ORDER, dict(base=2, order=3, rational="1/5"))["result"]["witness"]
        biased = self.certificate(ORDER, dict(base=2, order=2, period=[0, 0, 1]))["result"]["witness"]
        self.assertEqual(uniform["normality_order_lower_bound"], 2)
        self.assertIsNone(uniform["exact_normality_order"])
        self.assertEqual(exact["exact_normality_order"], 2)
        self.assertEqual(exact["first_nonuniform_word"], [3, 0, "0"])
        self.assertEqual(biased["frequencies"]["1"], ["2/3", "1/3"])
        self.assertTrue(biased["first_order_bias"])
        self.assertEqual(biased["exact_normality_order"], 0)
        with self.assertRaisesRegex(ValueError, "stationary"):
            self.certificate(ORDER, dict(base=2, order=2, frequencies=[0, 1, 0, 0]))

    def test_periodic_affine_order_step_and_power_radix_transfer(self):
        spec = dict(base=2, order=3, rational="1/65", affine=dict(p=13, r=0, q=1))
        appearance = self.certificate(ORDER, spec)
        w = appearance["result"]["witness"]
        self.assertEqual([w["exact_normality_order"], w["affine"]["exact_normality_order"]], [1, 2])
        self.assertEqual(w["affine"]["value"], "1/5")
        negative = self.certificate(ORDER, dict(spec, affine=dict(p=-7, r=1, q=3)))
        self.assertTrue(any(any(row["endpoint_corrections"]) for row in
                            negative["result"]["witness"]["affine"]["carry_checks"]))
        from phase44_order_extension_sol import de_bruijn

        transfer = self.certificate(ORDER, dict(base=4, order=2, period=de_bruijn(4, 2),
                                                 power_transfer=dict(radix=2, block_width=2)))
        self.assertEqual(transfer["result"]["witness"]["power_transfer"]["overlapping_order_lower_bound"], 3)
        self.assertEqual(replay(transfer)["status"], "verified")

    def test_polynomial_phase_divisibility_geometry_and_root_validation(self):
        spec = dict(base=2, degree=2, minimal=[-1, 0, 2], isolator=["7/10", "3/4"], max_order=3)
        w = self.certificate(POLY, spec)["result"]["witness"]
        self.assertTrue(w["rank_one_uniform"])
        self.assertEqual(w["exact_normality_order"], 3)
        self.assertEqual(w["first_nonuniform_word"], [4, [0, 0, 0, 0], ["13/6", "-3"]])
        self.assertEqual(w["frequencies"]["3"], [["1/8", "0"]] * 8)
        linear = polynomial_phase(dict(spec, degree=1, max_order=2))["witness"]
        self.assertFalse(linear["rank_one_uniform"])
        self.assertEqual(linear["first_nonuniform_word"][2], (F(-1, 2), F(1)))
        for invalid in (dict(minimal=[1, -5, 6]), dict(minimal=[-1, 3, -2, 6]), dict(isolator=["1/10", "1/4"])):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                self.certificate(POLY, dict(spec, **invalid))

    def test_arithmetic_balance_obligations_and_rejected_witnesses(self):
        finite = self.certificate(BALANCE, dict(kind="ln2-taylor", length=32))["result"]
        self.assertEqual(finite["mathematical_evidence"], "Finite certificate")
        self.assertEqual(finite["witness"]["ones"], [19, 19])
        self.assertTrue(finite["missing_hypotheses"])
        full = self.certificate(BALANCE, dict(kind="ln2-taylor", length=512))["result"]["witness"]
        self.assertEqual(full["ones"], [262, 262])
        self.assertFalse(full["unresolved_times"])
        self.assertEqual((full["known_positive_wraps"], full["known_negative_wraps"]), (5, 0))
        paper = self.certificate(BALANCE, dict(kind="factorial-pair-family"))["result"]
        self.assertEqual(paper["mathematical_evidence"], "Paper proof")
        self.assertEqual(paper["witness"]["exact_normality_order"], 1)
        packets = dict(kind="packet-budget", value="1/3", length=3, packets=[1, 1], complement_packets=[4, 1])
        self.assertEqual(self.certificate(BALANCE, packets)["result"]["witness"]["ones"], 1)
        for invalid in (dict(kind="modular-reflection", numerator=1, modulus=15, offset=2),
                        dict(packets, complement_packets=[4]),
                        dict(kind="state-groups", value="1/3", length=3, groups=[[0, 1], [1, 2]])):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                self.certificate(BALANCE, invalid)

    def test_sieve_rejects_overlap_weight_and_reset_template_forgery(self):
        fixed = read(EXAMPLES / "phase44-finite-family-sieve.json")["bounds"]["fixed"]
        spec = dict(fixed, cutoff=135)
        c = self.certificate(SIEVE, spec)
        r = c["result"]
        self.assertEqual(r["witness"]["covered_atoms"], 135)
        self.assertEqual(sum(F(row["sum"]) for row in r["witness"]["families"]), F(r["witness"]["native_sum"]))
        self.assertEqual(r["witness"]["packet"]["protected_prime"], 3)
        self.assertEqual(r["witness"]["packet"]["reset_interval"], [126, 135])
        self.assertTrue(any("infinite aggregate" in condition for condition in r["missing_hypotheses"]))
        self.assertEqual(replay(c)["status"], "verified")
        weighted = [dict(id="first", test=dict(kind="else"), weight="3/2"),
                    dict(id="correction", test=dict(kind="else"), weight="-1/2")]
        self.assertEqual(self.certificate(SIEVE, dict(spec, families=weighted, split="weighted"))["result"]["status"],
                         "exact_identity_verified")
        for invalid in (dict(split="disjoint"), dict(families=[weighted[0]], split="weighted"),
                        dict(packet=dict(exponents=[15, 45])), dict(source="ternary-ln2")):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                self.certificate(SIEVE, dict(spec, **invalid))

    def test_tagged_native_lanes_and_aggregate_seam(self):
        lanes = self.certificate(SIEVE, dict(source="bbp-pi", cutoff=14, axis=3, families=[
            dict(id=str(r), test=dict(kind="tag", value=f"r{r}")) for r in (1, 4, 5, 6)]))["result"]
        self.assertEqual(lanes["witness"]["covered_atoms"], 8)
        self.assertEqual(lanes["witness"]["target_identity_evidence"], "External input")
        source = dict(source="lambert", argument="1/2", order=3, axis=3, cutoff=4, families=[
            dict(id=str(v), test=dict(kind="pair-order", value=v)) for v in (-1, 0, 1)],
            carry=dict(anchor="1/3", summands=["-1/3"], length=6))
        output = self.certificate(SIEVE, source)["result"]["witness"]
        self.assertEqual(output["covered_atoms"], 8)
        self.assertEqual(output["carry"]["reflected_states_unpaired"], 0)
        self.assertEqual(output["carry"]["zero_phase_hits"], [0, 6])
        self.assertEqual(output["carry"]["signed_output_seam_mean"], "-1/2")

    def test_nullspace_search_exact_chambers_and_duals(self):
        config = read(EXAMPLES / "phase44-broad-log-search.json")
        domain = Domain(config)
        self.assertEqual(domain.count, 3)
        self.assertEqual(chamber_schedules([[2, "1/3", "2/3"]], 2, 3, [F(1, 2)], 4),
                         {(F(1, 3),)*2, (F(1, 2),)*2, (F(2, 3),)*2})
        certificates = [decode(encode(c)) for index in range(domain.count)
                        for c, _ in domain.evaluate(index, self.source, 2000, 8 << 20)[1]]
        self.assertTrue(any(c["adapter"] == "rational-log" and len(c["input"]["nodes"]) == 8 for c in certificates))
        exclusions = [c for c in certificates if c["adapter"] == EXCLUSION]
        self.assertEqual(len(exclusions), 6)
        for c in certificates:
            self.assertEqual(replay(c)["status"], "verified")
        with self.assertRaisesRegex(ValueError, "0 = 1"):
            self.certificate(EXCLUSION, dict(exclusions[0]["input"], dual={"0": 0}))

    def engine(self, *args, codes=(0,)):
        process = subprocess.run([sys.executable, "-B", str(ENGINE), *map(str, args)], capture_output=True,
                                 text=True, encoding="utf-8", timeout=180)
        self.assertIn(process.returncode, codes, process.stderr + process.stdout)
        return json.loads(process.stdout) if process.stdout else None

    def test_all_five_examples_submit_run_export_and_verify(self):
        files = sorted(EXAMPLES.glob("phase44-*.json"))
        self.assertEqual(len(files), 5)
        seen = set()
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            for config in files:
                with self.subTest(config=config.name):
                    database = root / (config.stem + ".sqlite")
                    submission = self.engine("submit", database, config)
                    jobs = submission.get("jobs", [submission])
                    for job in jobs:
                        tasks = job["work_units"]
                        if config.stem.endswith("overnight-suite"):
                            tasks = 8 if tasks > 8 else 1
                        report = self.engine("run", database, "--job", job["job"], "--max-tasks", tasks,
                                             "--workers", 1, "--quiet", "--state-dir", root / "state", codes=(0, 3))
                        self.assertEqual(report["cursor"], tasks)
                        with closing(sqlite3.connect(database)) as db:
                            rows = db.execute("SELECT candidate FROM job_candidates WHERE job=?", (job["job"],)).fetchall()
                        self.assertTrue(rows)
                        for identity, in rows:
                            path = root / f"{config.stem}-{job['job'][:12]}-{identity}.json"
                            self.engine("export", database, identity, path)
                            verified = self.engine("verify", path)
                            self.assertEqual(verified["id"], identity)
                            seen.add(read(path)["adapter"])
                    query = self.engine("query", database)
                    self.assertTrue(query["proof_accessibility_frontier"])
                    report = self.engine("report", database, jobs[0]["job"])
                    self.assertTrue(report["proof_accessibility_frontier"])
            target = root / "consolidated"
            export = self.engine("ops", "export-report", *sorted(root.glob("*.sqlite")), "--out", target)
            self.assertIn("Proof-accessibility frontier", Path(export["markdown"]).read_text(encoding="utf-8"))
            self.assertEqual(len(read(Path(export["json"]))["databases"]), 5)
        self.assertEqual(seen, set(PHASE44_ADAPTERS) | {"rational-log"})

    def test_multi_dashboard_is_loopback_read_only_and_job_scoped(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            cfg = EXAMPLES / "phase44-first-order-balance.json"
            a, b = root / "a.sqlite", root / "b.db"
            job = self.engine("submit", a, cfg)["job"]
            self.engine("submit", b, EXAMPLES / "phase44-order-extension.json")
            self.engine("run", a, "--job", job, "--max-tasks", 1, "--workers", 1, "--quiet",
                        "--state-dir", root / "state", codes=(3,))
            malformed = root / "is-not-a-database.sqlite"
            malformed.write_bytes(b"plain text")
            before = {path: path.read_bytes() for path in (a, b, malformed)}
            directory = MultiDashboard(directory=root)
            with HTTPServer(("127.0.0.1", 0), make_handler(directory)) as http:
                thread = Thread(target=http.serve_forever)
                thread.start()
                try:
                    def get(path, host="127.0.0.1", method="GET"):
                        with_http = HTTPConnection("127.0.0.1", http.server_port, timeout=10)
                        try:
                            with_http.request(method, path, headers={"Host": host})
                            reply = with_http.getresponse()
                            return reply.status, reply.read()
                        finally:
                            with_http.close()

                    status, body = get("/api/databases")
                    self.assertEqual(status, 200)
                    rows = {row["name"]: row for row in json.loads(body)["databases"]}
                    self.assertEqual(set(rows), {a.name, b.name, malformed.name})
                    self.assertIn("error", rows[malformed.name])
                    record = rows[a.name]["jobs"][0]
                    self.assertEqual(record["cursor"], 1)
                    self.assertEqual(record["incomplete_count"], 0)
                    self.assertTrue(record["processing_rate"])
                    self.assertGreater(record["resources"]["disk_budget_bytes"], 0)
                    base = f"/api/db/{rows[a.name]['id']}/jobs/{job}"
                    status, body = get(base + "/frontier")
                    self.assertEqual(status, 200)
                    entries = json.loads(body)["proof_accessibility_frontier"]
                    self.assertTrue(entries)
                    candidate = entries[0]["candidate"]
                    self.assertEqual(get(base + "/certificate/" + candidate)[0], 200)
                    self.assertEqual(get(base + "/analysis")[0], 200)
                    self.assertEqual(get(base.replace(rows[a.name]["id"], rows[b.name]["id"]) + "/frontier")[0], 404)
                    self.assertEqual(get("/api/databases", host="example.org")[0], 400)
                    self.assertEqual(get("/api/databases", method="POST")[0], 501)
                    self.assertEqual(get(f"/?db={rows[a.name]['id']}&job={job}")[0], 200)
                finally:
                    http.shutdown()
                    thread.join()
            self.assertEqual({path: path.read_bytes() for path in before}, before)
            self.assertEqual([row["name"] for row in MultiDashboard(databases=[b]).listing()["databases"]], [b.name])

    def test_monitor_conflicts_with_write_recovery(self):
        import argparse

        parser = argparse.ArgumentParser()
        dashboard_options(parser)
        args = parser.parse_args(["--dir", ".", "--recover-journal"])
        with self.assertRaisesRegex(ValueError, "single-job options"):
            serve_dashboard(args, Registry(None))


if __name__ == "__main__":
    unittest.main()
