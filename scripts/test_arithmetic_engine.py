"""Regression and adversarial checks for the persistent arithmetic engine."""

from fractions import Fraction as F
from itertools import combinations, product
import json
import os
from pathlib import Path
import signal
import sqlite3
import subprocess
import sys
import tempfile
import unittest

import representation_synthesis as toolbox
from arithmetic_engine import math_adapters as math
from arithmetic_engine.cli import execution_hash
from arithmetic_engine.search import Domain, combination_at
from arithmetic_engine.store import Store, dominates
from arithmetic_engine.verifier import certify, encode, fingerprint, read, replay

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "scripts/arithmetic_research_engine.py"
EXAMPLES = ROOT / "docs/engine/examples"


def log(**params):
    return math.log_check(dict({"target": "ln 2", "nodes": ["-1/2"], "coefficients": [-1], "slopes": [1]},
                               **params))


def source():
    return dict(revision="1"*40, dirty_scripts=False, checker_sha256=fingerprint())


class VerificationTests(unittest.TestCase):
    def test_generalized_targets_and_sign(self):
        cases = [
            ("ln 2", "-1/2", -1), ("ln 3", "-2/3", -1), ("ln 5", "-4/5", -1),
            ("ln 7", "-6/7", -1), ("ln 10", "-9/10", -1), ("ln 3/2", "1/2", 1),
            ("ln 2/3", "1/2", -1), ([["9/4", "1/2"], [2, -1]], "-1/4", 1),
        ]
        for target, node, weight in cases:
            with self.subTest(target=target):
                legacy = toolbox.run("frontier", dict(target=target, N=8, representations=[
                    dict(name="custom", nodes=[node], coefficients=[weight])]))
                self.assertEqual(legacy["status"], "verified")
                cert = log(target=target, nodes=[node], coefficients=[weight])
                self.assertEqual(cert["target_prime_exponents"], toolbox.exponent_vector(target))
                self.assertIsNotNone(cert["rho"])
        with self.assertRaisesRegex(ValueError, "positive"):
            toolbox.exponent_vector("ln 0")

    def test_tail_proves_terminal_band_against_small_negative_target(self):
        spec = dict(target="ln 1000/1001", nodes=["1/2", "1003/2000"], coefficients=[1, -1], slopes=[1, 2])
        result = log(**spec)
        rows = list(zip(map(F, spec["nodes"]), map(F, spec["coefficients"])))
        lo, hi = toolbox.separated_target(toolbox.exponent_vector(spec["target"]))
        self.assertLess(lo, hi)
        self.assertLess(hi, 0)
        terminal = result["terminal_nonzero_through"]
        self.assertLess(toolbox.log_tail(rows, [1//terminal, 2//terminal]), -hi)
        with self.assertRaisesRegex(math.Rejected, "target"):
            log(coefficients=[1])
        with self.assertRaisesRegex(math.Rejected, "moment"):
            log(moment=1)

    def test_duplicate_nodes_and_staggered_zero(self):
        a = log(nodes=["-1/2", "-1/2"], coefficients=[3, -4], slopes=[1, 1])
        b = log()
        self.assertEqual(a, b)
        result = log(target={}, nodes=["-1/2", "-1/2"], coefficients=[1, -1], slopes=[1, 1])
        self.assertEqual((result["rho"], result["prefix"], result["precision_bits"]), (0, 0, [None, None]))
        legacy = toolbox.run("frontier", dict(target={}, N=5, representations=[
            dict(name="cancelled", nodes=["-1/2", "-1/2"], coefficients=[1, -1])]))
        self.assertEqual(legacy["status"], "verified")
        staggered = log(target={}, nodes=["-1/2", "-1/2"], coefficients=[1, -1], slopes=[1, 2])
        self.assertEqual(staggered["prefix"], F(1, 8))
        self.assertIsNone(staggered["rho"])
        self.assertEqual(staggered["asymptotic_status"], "unsupported_operation")

    def test_exceptional_primes_and_precision_scope(self):
        result = log(target="ln 8/9", nodes=["-1/3", "1/3"], coefficients=[1, 1], slopes=[1, 1])
        self.assertEqual(result["exceptional_node_primes"], [3])
        self.assertFalse(result["actual_precision_slope_established"])
        self.assertIsNone(result["precision_shifted_depth_per_bit_limsup"])
        denominator = next(p for p in result["profiles"] if "/precision/" in p["profile"])
        self.assertIn("/good-primes/", denominator["profile"])
        self.assertIn("upper bound", denominator["objectives"]["denominator_rate"]["unit"])
        self.assertEqual({r["status"] for r in result["template_checks"].values()}, {"unsupported"})
        ternary = log(b=3, N=2, shift=1)
        self.assertEqual(ternary["exceptional_node_primes"], [2])
        self.assertEqual(ternary["orbit_period"], 2)
        self.assertEqual(ternary["retained_off_radix_primes"], {2: 3})

    def test_gaussian_wrong_branch_and_exact_product(self):
        spec = dict(target="pi/4", nodes=["1/5", "1/239"], coefficients=[4, -1])
        self.assertEqual(math.gaussian_check(spec)["gaussian_unit_product"], (1, 0))
        finite = math.gaussian_check(dict(spec, cutoff=3))["finite_arithmetic"]
        self.assertEqual(finite["prefix"], sum(
            a * sum((-1)**j * F(x)**(2*j+1)/(2*j+1) for j in range(3))
            for x, a in zip(spec["nodes"], spec["coefficients"])))
        with self.assertRaisesRegex(math.Rejected, "unit product"):
            math.gaussian_check(dict(spec, coefficients=[4, 1]))
        with self.assertRaisesRegex(math.Rejected, "branch"):
            math.gaussian_check(dict(target="pi/4", nodes=[1], coefficients=[5]))
        with self.assertRaisesRegex(math.Rejected, "branch"):
            math.gaussian_check(dict(target="pi/4", nodes=[1], coefficients=[-3]))
        self.assertEqual(math.gaussian_check(dict(target="1/2", nodes=["1/3", "-1/7"],
                                                  coefficients=[1, -1]))["gaussian_unit_product"], (1, 0))

    def test_exact_replay_rejects_normalization_and_evidence_changes(self):
        spec = dict(target="ln 2", nodes=["-1/2"], coefficients=[-1], slopes=[1])
        certificate = certify(math.LOG, spec, source())
        loaded = json.loads(encode(certificate))
        self.assertEqual(replay(loaded)["status"], "verified")
        for key, value in {"precision_bits": [1000, 1000], "rho": "1/3",
                           "precision_shifted_depth_per_bit_limsup": "2/3",
                           "asymptotic_status": "normal"}.items():
            with self.subTest(key=key):
                forged = json.loads(encode(certificate))
                forged["result"][key] = value
                with self.assertRaisesRegex(ValueError, "exact replay"):
                    replay(forged)
        loaded["result"]["profiles"][0]["normalization"] = "bits per native cutoff"
        with self.assertRaisesRegex(ValueError, "exact replay"):
            replay(loaded)

    def test_phase_benchmarks(self):
        rows = read(EXAMPLES / "regressions.json")["bounds"]
        results = {r["label"]: certify(r["adapter"], r["input"], source())["result"] for r in rows}
        self.assertEqual(results["Taylor"]["rho"], 1)
        self.assertEqual(results["CC-01"]["rho"], F(1, 2))
        four = results["Phase 40 four nodes"]
        self.assertEqual((four["rho"], four["precision_bits"], four["odd_denominator"]), (15, [102, 102], 9009))
        six = results["Phase 41 six nodes"]
        self.assertEqual(six["rho"], 18)
        self.assertEqual(six["radix_prime_depth_slopes_upper"][2], 195)
        self.assertLess(six["precision_shifted_depth_per_bit_limsup_enclosure"][1], F(5, 8))
        self.assertLess(four["precision_shifted_depth_per_bit_limsup_enclosure"][1], F(3, 4))
        wide = results["Phase 41 twelve nodes"]
        self.assertEqual((wide["rho"], wide["precision_slope_bits"], wide["precision_shifted_depth_per_bit_limsup"]),
                         (12, [120, 120], F(3, 5)))
        for name in ("BC-24 bands", "BC-25 bands"):
            self.assertEqual(results[name]["finite_congruences_replayed"], 253)
            self.assertEqual(results[name]["off_exceptional_rate_nats_per_native_index"], F(1, 3))
            self.assertEqual(results[name]["exceptional_primes"], [2, 3, 7])
        self.assertIsNone(results["BC-26 native"]["off_exceptional_rate_nats_per_native_index"])
        self.assertEqual(results["Euler derivative"]["marginals"][0]["order"], 2)
        self.assertEqual(results["Jacobi phi"]["limiting_discrepancy"], F(2, 5))
        self.assertEqual(results["Euler and theta joint"]["limiting_discrepancy"], F(9, 16))

    def test_digit_scope_and_normalization(self):
        law = math.digit_check(dict(series=[dict(family="phi", q_sign=-1, d=10, multiplier=2, dilation=4)], widths=[3]))
        self.assertTrue(law["marginals"][0]["simple_normality"])
        self.assertEqual(law["marginals"][0]["d"], 5)
        self.assertEqual(law["marginals"][0]["finite_state_strong_dimension"], 0)
        self.assertEqual(dict(law["word_law"]), dict.fromkeys(((1,), (3,), (4,), (6,)), F(1, 4)))
        with self.assertRaisesRegex(math.Unsupported, "at most two"):
            math.digit_check(dict(series=[dict(family="psi")] * 3))
        aligned = math.digit_check(dict(series=[dict(family="phi", q_sign=-1, d=5, dilation=4)], stride=2))
        self.assertIsNone(aligned["marginals"][0]["simple_normality"])
        self.assertEqual(aligned["clock_scope"], "specified start-position progression")
        with self.assertRaisesRegex(math.Unsupported, "coprime"):
            math.digit_check(dict(series=[dict(family="psi", d=8)]))


class SearchTests(unittest.TestCase):
    def test_combination_unranking_matches_exhaustive_order(self):
        for size in range(7):
            expected = list(combinations(range(6), size))
            self.assertEqual([combination_at(6, size, i) for i in range(len(expected))], expected)

    def test_sparse_search_exact_coverage_against_brute_force(self):
        domain = Domain(dict(mode="log", bounds=dict(
            alphabet=dict(nodes=["-1/2", "-3/4", "1/2", "1/8"]), targets=["ln 2", "ln 3", {}],
            support=[0, 3], orders=[0, 1], coefficients=[-2, -1, "1/2", 1, 2])))
        observed = set()
        src = source()
        for index in range(domain.count):
            _, results = domain.evaluate(index, src, 10_000, 5_000_000)
            for certificate, _ in results:
                spec = certificate["input"]
                observed.add((encode(spec["target"]), tuple(spec["nodes"]), tuple(spec["coefficients"]), spec["moment"]))
        expected = set()
        for size in range(4):
            for nodes in combinations(domain.nodes, size):
                for weights in product(domain.grid, repeat=size):
                    d = 2
                    argument = F(1)
                    for x, a in zip(nodes, weights):
                        argument *= (1 + x)**int(d*a)
                    target = {F(4): '{"2":"1"}', F(9): '{"3":"1"}', F(1): "{}"}.get(argument)
                    if target is None:
                        continue
                    for order in (0, 1):
                        if order == 0 or sum(x*a for x, a in zip(nodes, weights)) == 0:
                            expected.add((target, tuple(map(str, nodes)) or ("-1/2",),
                                          tuple(map(str, weights)) or ("0",), order))
        self.assertEqual(observed, expected)

    def test_zero_band_is_a_linear_constraint(self):
        domain = Domain(dict(mode="log", bounds=dict(
            alphabet=dict(nodes=["-1/4", "1/8"]), targets=["ln 2"],
            support=[2, 2], coefficients=[-2, 1], slopes=[], schedules={"2": [["1/2", "1/3"]]},
            zero_bands=["1/3"])))
        # CC-01 is not zero exactly at this test point.
        _, rows = domain.evaluate(0, source(), 100, 5_000_000)
        self.assertEqual(rows, [])
        satisfiable = Domain(dict(mode="log", bounds=dict(
            alphabet=dict(nodes=["-3/4", "-1/2"]), targets=["ln 2"], support=[2, 2],
            coefficients=[-2, 3], zero_bands=[1])))
        _, rows = satisfiable.evaluate(0, source(), 100, 5_000_000)
        self.assertEqual(rows[0][0]["result"]["zero_band_tests"], [[F(1), F(0)]])

    def test_small_digit_grid_discovers_known_order_two_laws(self):
        domain = Domain(dict(mode="digit", bounds=dict(radices=[2],
            left=dict(family=["euler", "phi"], d=[5, 17], dilation=[4, 8], derivative=[0, 10], q_sign=[-1, 1]),
            evaluation=dict(widths=[3], requested_order=2))))
        discoveries = {}
        src = source()
        for i in range(domain.count):
            _, rows = domain.evaluate(i, src, 100, 5_000_000)
            for cert, _ in rows:
                row = cert["input"]["series"][0]
                result = cert["result"]
                if result["marginals"][0]["order"] == 2:
                    discoveries[(row["family"], row["d"], row["derivative"], row["dilation"], row["q_sign"])] = result
        euler = discoveries["euler", 17, 10, 8, 1]
        self.assertEqual([204*w for _, w in euler["word_law"]], [28, 23, 28, 23, 23, 28, 23, 28])
        theta = discoveries["phi", 5, 0, 4, -1]
        self.assertEqual(theta["limiting_discrepancy"], F(2, 5))

    def test_pareto_needs_clear_interval_and_correct_direction(self):
        def objectives(error, precision):
            return dict(error={"direction": "min", "unit": "error", "bounds": error},
                        precision={"direction": "max", "unit": "bit", "bounds": precision})
        a = objectives([1, 3], [4, 4])
        self.assertFalse(dominates(a, objectives([2, 5], [3, 3])))
        self.assertTrue(dominates(a, objectives([3, 5], [2, 3])))
        self.assertFalse(dominates(a, a))
        self.assertFalse(dominates(a, objectives([3, 5], [4, 5])))


class PersistenceTests(unittest.TestCase):
    def setUp(self):
        from unittest.mock import patch

        state = tempfile.TemporaryDirectory()
        self.addCleanup(state.cleanup)
        self.enterContext(patch.dict(os.environ, ARITHMETIC_ENGINE_STATE_DIR=state.name))

    def invoke(self, *args, code=0):
        result = subprocess.run([sys.executable, "-B", str(CLI), *map(str, args)],
                                text=True, capture_output=True, timeout=45)
        self.assertEqual(result.returncode, code, result.stderr)
        return json.loads(result.stdout)

    def test_parallel_checkpoints_duplicates_and_export(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = Path(tmp) / "run.sqlite"
            config = Path(tmp) / "config.json"
            fixture = read(EXAMPLES / "regressions.json")["bounds"][0]
            config.write_text(encode(dict(mode="verify", bounds=[fixture, fixture])), encoding="utf-8")
            job = self.invoke("submit", db, config)["job"]
            partial = self.invoke("run", db, "--max-tasks", 1, "--workers", 2, "--quiet", code=3)
            self.assertEqual((partial["status"], partial["cursor"]), ("paused", 1))
            done = self.invoke("run", db, "--workers", 2, "--quiet")
            self.assertEqual((done["cursor"], done["unique_results"]), (2, 1))
            self.assertEqual((done["stats"]["generated"], done["stats"]["verified"]), (2, 2))
            path = Path(tmp) / "selected.json"
            subprocess.run(
                [sys.executable, str(CLI), "export", str(db), done["highlights"][0]["id"], str(path)],
                check=True, capture_output=True, timeout=45)
            self.assertEqual(self.invoke("verify", path)["status"], "verified")
            with Store(db) as store:
                self.assertFalse(store.publish(job, 0, []))
                self.assertEqual(store.job(job)["stats"], done["stats"])

    def test_visit_budget_preserves_unpublished_work(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = Path(tmp) / "run.sqlite"
            config = Path(tmp) / "config.json"
            config.write_text(encode(dict(mode="log", bounds=dict(
                alphabet=dict(nodes=["-1/2", "-3/4"]), support=[2, 2], coefficients=[-2, -1, 1, 2],
                targets=[{}]))), encoding="utf-8")
            self.invoke("submit", db, config)
            partial = self.invoke("run", db, "--visit-limit", 1, "--quiet", code=3)
            self.assertEqual(partial["cursor"], 0)
            self.assertIn("visit budget", partial["detail"]["message"])
            self.assertEqual(self.invoke("run", db, "--quiet")["cursor"], 1)

    def test_disk_full_rolls_back_publication(self):
        with tempfile.TemporaryDirectory() as tmp, Store(Path(tmp) / "run.sqlite", 1) as store:
            domain = Domain(dict(mode="verify", bounds=[dict(adapter=math.LOG, input={})]))
            job = store.add_job(domain, source(), execution_hash())
            cert = dict(id="c", adapter=math.LOG, result={"padding": "x" * (1 << 20)})
            with self.assertRaises(sqlite3.OperationalError):
                store.publish(job, 0, [({"generated": 1}, [(cert, "too large")])])
            self.assertEqual(store.report(job, 1)["unique_results"], 0)
            self.assertEqual(store.job(job)["cursor"], 0)

    @unittest.skipUnless(sys.platform.startswith("linux"), "POSIX signal delivery")
    def test_sigint_after_checkpoint(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = Path(tmp) / "run.sqlite"
            config = Path(tmp) / "config.json"
            fixture = read(EXAMPLES / "regressions.json")["bounds"][4]
            config.write_text(encode(dict(mode="verify", bounds=[fixture]*24)), encoding="utf-8")
            job = self.invoke("submit", db, config)["job"]
            with subprocess.Popen([sys.executable, "-B", str(CLI), "run", str(db), "--batch", "1"],
                                  text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE) as worker:
                self.assertIn("work units committed", worker.stderr.readline())
                worker.send_signal(signal.SIGINT)
                worker.communicate(timeout=30)
                self.assertEqual(worker.returncode, 130)
            partial = self.invoke("report", db, job)
            self.assertGreaterEqual(partial["cursor"], 1)
            self.assertLess(partial["cursor"], 24)
            self.assertEqual(self.invoke("run", db, "--quiet")["cursor"], 24)


    @unittest.skipUnless(sys.platform.startswith("linux"), "Linux procfs")
    def test_recovers_after_worker_process_loss(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = Path(tmp) / "run.sqlite"
            config = Path(tmp) / "config.json"
            fixture = read(EXAMPLES / "regressions.json")["bounds"][4]
            total = 32
            config.write_text(encode(dict(mode="verify", bounds=[fixture]*total)), encoding="utf-8")
            self.invoke("submit", db, config)
            with subprocess.Popen([sys.executable, "-B", str(CLI), "run", str(db), "--batch", "1"],
                                  text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE) as worker:
                self.assertIn("work units committed", worker.stderr.readline())
                children = Path(f"/proc/{worker.pid}/task/{worker.pid}/children").read_text().split()
                workers = [int(pid) for pid in children if b"spawn_main" in Path(f"/proc/{pid}/cmdline").read_bytes()]
                self.assertEqual(len(workers), 1)
                os.kill(workers[0], signal.SIGKILL)
                stdout, stderr = worker.communicate(timeout=30)
                self.assertEqual(worker.returncode, 0, stderr)
            result = json.loads(stdout)
            self.assertEqual((result["cursor"], result["stats"]["verified"], result["unique_results"]), (total, total, 1))


if __name__ == "__main__":
    unittest.main()
