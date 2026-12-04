"""End-to-end and adversarial checks for Phase 44 Track T."""

import ast
from collections import Counter
from contextlib import closing
from copy import deepcopy
from fractions import Fraction as F
from http.client import HTTPConnection
from http.server import HTTPServer
from importlib.abc import MetaPathFinder
from importlib.machinery import PathFinder, SourceFileLoader
import json
from math import gcd
from operator import pow as binary_power, truediv
import os
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
from tempfile import TemporaryDirectory
from threading import Thread
import unittest
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parent
PROBE_FLAG = "--exact-arithmetic-probe"


def checked_operation(operation, *operands):
    if any(isinstance(x, (float, complex)) for x in operands):
        raise AssertionError("inexact arithmetic operand")
    if operation == "division" and all(isinstance(x, int) for x in operands):
        raise AssertionError("integer true division")
    if (operation in {"power", "pow"} and len(operands) == 2
            and isinstance(operands[0], int) and operands[1] < 0):
        raise AssertionError("negative integer power")
    answer = {"division": truediv, "power": binary_power, "pow": pow}[operation](*operands)
    if isinstance(answer, (float, complex)):
        raise AssertionError("inexact arithmetic result")
    return answer


class ProbeOperations(ast.NodeTransformer):
    operations = {ast.Div: "division", ast.Pow: "power"}

    def guard(self, node, name, *args):
        call = ast.Call(ast.Name("_probe_checked_operation", ast.Load()), [ast.Constant(name), *args], [])
        return ast.copy_location(call, node)

    def visit_BinOp(self, node):
        self.generic_visit(node)
        name = self.operations.get(type(node.op))
        return self.guard(node, name, node.left, node.right) if name else node

    def visit_AugAssign(self, node):
        self.generic_visit(node)
        name = self.operations.get(type(node.op))
        if name is None:
            return node
        if not isinstance(node.target, ast.Name):
            raise AssertionError("the arithmetic probe requires a named augmented assignment target")
        return ast.copy_location(ast.Assign([node.target], self.guard(
            node, name, ast.Name(node.target.id, ast.Load()), node.value)), node)

    def visit_Call(self, node):
        self.generic_visit(node)
        if isinstance(node.func, ast.Name) and node.func.id in {"pow", "builtin_power"} and not node.keywords:
            return self.guard(node, "pow", *node.args)
        return node


class ProbeLoader(SourceFileLoader):
    def get_code(self, fullname):
        tree = ast.parse(self.get_data(self.path), self.path)
        return compile(ast.fix_missing_locations(ProbeOperations().visit(tree)), self.path, "exec")

    def exec_module(self, module):
        module._probe_checked_operation = checked_operation
        super().exec_module(module)


class ProbeFinder(MetaPathFinder):
    def __init__(self, modules):
        self.modules = modules
        self.loaded = set()

    def find_spec(self, fullname, path=None, target=None):
        if fullname in self.modules:
            spec = PathFinder.find_spec(fullname, path, target)
            spec.loader = ProbeLoader(fullname, spec.origin)
            self.loaded.add(fullname)
            return spec


def probe_modules():
    tree = ast.parse((SCRIPTS / "arithmetic_engine/verifier.py").read_bytes())
    files = next(ast.literal_eval(node.value) for node in tree.body if isinstance(node, ast.Assign)
                 and isinstance(node.targets[0], ast.Name) and node.targets[0].id == "CHECKER_FILES")
    return {name.removesuffix(".py").replace("/", ".") for name in files} | {"arithmetic_engine.search"}


if PROBE_FLAG in sys.argv:
    probe = ProbeFinder(probe_modules())
    sys.meta_path.insert(0, probe)

import phase44_general_discovery_sol as general
import phase44_wildcard_sonnet as reflection
from research_tools import audit_zero_float
from arithmetic_engine.cli import execution_hash
from arithmetic_engine.dashboard import MultiDashboard, dashboard_options, make_handler, serve_dashboard
from arithmetic_engine.discovery import PHASE44_ADAPTERS, PHASE45_ADAPTERS, PHASE46_ADAPTERS
from arithmetic_engine.log_nullspace import chamber_schedules
from arithmetic_engine.math_adapters import CAPABILITIES, CHECKERS
from arithmetic_engine.phase44 import polynomial_phase
from arithmetic_engine.proof_accessibility import CARRY, IDENTITY, LAW, ProofFrontier, profiles
from arithmetic_engine.runtime import Registry
from arithmetic_engine.search import Domain
from arithmetic_engine.store import Store
from arithmetic_engine.verifier import PHASE44_BASE_CHECKER, certify, decode, encode, fingerprint, read, replay


EXAMPLES = SCRIPTS.parent / "docs/engine/examples"
ENGINE = SCRIPTS / "arithmetic_research_engine.py"
ORDER = "order-extension-synthesis"
POLY = "polynomial-phase-order"
BALANCE = "arithmetic-balance-certificate"
SIEVE = "finite-family-sieve"
EXCLUSION = "log-system-exclusion"
WAVE2 = {
    "divisibility-chain-reflection": dict(base=2, a1=2, width=4, levels=8),
    "gould-discrepancy": dict(base=2, d=135),
    "kempner-multiradix-order": dict(base=3, clock=8, prime=487, cofactor=2, exponent=2, radix_powers=[1, 5]),
    "theta-prime-power-core": dict(d=164365),
    "taylor-transition-recurrence": dict(stop=129),
}


class Phase44Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = dict(checker_sha256=fingerprint(), revision="e"*40, dirty_scripts=False)

    def certificate(self, adapter, spec):
        return decode(encode(certify(adapter, spec, self.source)))

    def test_all_phase44_checker_sources_remain_exact(self):
        allowed = {
            "argparse": {"ArgumentParser", "BooleanOptionalAction"}, "ast": set(), "builtins": {"checked_power"},
            "collections": {"Counter", "defaultdict"}, "dataclasses": {"dataclass"}, "fractions": {"Fraction"},
            "functools": {"cache", "lru_cache"}, "hashlib": {"sha256"}, "itertools": {"combinations", "product"},
            "json": set(), "math": {"ceil", "comb", "factorial", "floor", "gcd", "isqrt", "lcm", "prod"},
            "pathlib": {"Path"}, "representation_synthesis": set(),
            "phase44_classical_intrinsic_sol": {"check_arithmetic_source", "power", "floor", "frac", "in_transition_box",
                                               "moments_through", "odd_part", "taylor_prefixes", "taylor_tail_box", "valuation"},
            "phase44_arithmetic_balance_sol": set(), "phase44_general_discovery_sol": set(),
            "phase44_order_extension_sol": set(), "phase44_wildcard_sol": set(), "phase44_wildcard_sonnet": set(),
            "phase44": {"number", "order_extension", "polynomial_phase", "receipt_rational", "result"},
            "phase44_balance": {"arithmetic_balance", "finite_family"}, "log_nullspace": {"linear_exclusion"},
            "phase44_wave2": {"divisibility_chain_reflection", "gould_discrepancy", "kempner_multiradix_order",
                              "taylor_transition_recurrence"},
            "phase45_adapters": {"PHASE45_ADAPTERS"},
            "phase46_occurrence": {"PHASE46_ADAPTERS", "OBJECTIVES"},
            "phase43_automata_discrepancy_gemini": {"PureRadicalElem", "classify_euler_poly_ops",
                                                  "rth_power_free_decomp", "v_p", "waiting_probabilities"},
            "phase43_intrinsic_transfer_sol": {"FAMILIES", "SLOPES", "TWELVE", "bc24", "depth", "floor",
                                               "kernel_enclosure", "linear_legendre", "log_sample", "nodes"},
            "phase43_wildcard_sonnet": {"R_partial", "carry_decomposition", "dc_digits", "nu", "tail_weight", "w_list"},
        }
        phase44_modules = {name for name in probe_modules() if name.split(".")[-1].startswith("phase44")}
        phase44_modules.update({"arithmetic_engine.discovery", "arithmetic_engine.log_nullspace",
                                "arithmetic_engine.proof_accessibility"})
        for name in sorted(phase44_modules):
            with self.subTest(module=name):
                root = ast.parse((SCRIPTS / (name.replace(".", "/") + ".py")).read_bytes())
                if name == "phase44_wildcard_sonnet":
                    # The upstream source audit looks up the module on an AST node.
                    audit = next(node for node in root.body if isinstance(node, ast.FunctionDef) and node.name == "audit")
                    for node in ast.walk(audit):
                        if isinstance(node, ast.Call) and ast.unparse(node) == "getattr(node, 'module', None)":
                            node.func.id = "inspect_ast_module"
                for node in root.body:
                    if isinstance(node, ast.ImportFrom):
                        node.level = 0
                        if name == "phase44_classical_intrinsic_sol" and node.module == "builtins":
                            for alias in node.names:
                                if (alias.name, alias.asname) == ("pow", "builtin_power"):
                                    alias.name = "checked_power"
                # Ordinary division and powers must pass the runtime guards.
                audit_zero_float(ProbeOperations().visit(root), imports=allowed)

    def test_dynamic_phase44_arithmetic_probe(self):
        proc = subprocess.run([sys.executable, "-B", __file__, PROBE_FLAG], capture_output=True,
                              text=True, encoding="utf-8", timeout=180)
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)

    def test_probe_rejects_inexact_operations_and_accepts_exact_controls(self):
        controls = {
            "x = 1 / 2": "integer true division",
            "x = 1; x /= 2": "integer true division",
            "x = 2 ** -1": "negative integer power",
            "x = 2; x **= -1": "negative integer power",
            "x = pow(2, -1)": "negative integer power",
            "x = 2.0 / 3": "inexact arithmetic operand",
            "x = 2 ** F(1, 2)": "inexact arithmetic result",
        }
        for statement, message in controls.items():
            code = compile(ast.fix_missing_locations(ProbeOperations().visit(ast.parse(statement))), "<probe>", "exec")
            with self.assertRaisesRegex(AssertionError, message):
                exec(code, dict(F=F, _probe_checked_operation=checked_operation))
        self.assertEqual(checked_operation("division", F(2), 3), F(2, 3))
        self.assertEqual(checked_operation("pow", 2, -1, 5), 3)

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
        limited = frontier.report(1)
        self.assertEqual(len(limited["proof_accessibility_frontier"]), 1)
        self.assertEqual(limited["proof_accessibility_frontier_counts"]["first_order_balance"], dict(shown=1, omitted=1))
        with self.assertRaises(ValueError):
            self.certificate(BALANCE, dict(kind="ln2-taylor", length=3, proof_conditions=["parameterized_uniformity_certificate"]))

    def test_sieve_target_and_unrelated_carry_have_separate_evidence(self):
        spec = dict(source="binary-ln2", axis=3, cutoff=20, families=[dict(id="all", test=dict(kind="else"))])
        plain = self.certificate(SIEVE, spec)
        with_carry = self.certificate(SIEVE, dict(spec, carry=dict(anchor="1/7", summands=["2/9"], length=20)))
        frontier = ProofFrontier()
        for cert in (plain, with_carry):
            result = cert["result"]
            expected = result["proof_accessibility"]
            # These flags occurred in old certificates. Recomputed report profiles discard them.
            legacy = dict(result, proof_conditions=[IDENTITY, CARRY],
                          supported_conclusions=result["supported_conclusions"] +
                          ["finite collective carry telescope for the submitted rational summands"])
            self.assertEqual(profiles(SIEVE, cert["input"], legacy), expected)
            for row in expected:
                frontier.add(cert["id"], SIEVE, row, encode(row["scope"]))
        rows = frontier.rows()
        bc09 = [row for row in rows if row["scope"]["target"] == "BC-09"]
        self.assertEqual({row["candidate"] for row in bc09}, {plain["id"], with_carry["id"]})
        for row in bc09:
            self.assertEqual(row["scope"]["target_identity_evidence"], "External input")
            self.assertNotEqual(row["hypothesis_vector"][IDENTITY], "verified")
            self.assertNotEqual(row["hypothesis_vector"][CARRY], "verified")
        carry, = [row for row in rows if row["hypothesis_vector"][CARRY] == "verified"]
        self.assertEqual(carry["scope"]["target"], "submitted rational carry model")
        self.assertEqual(carry["scope"]["subject"], carry["scope"]["submitted_carry_model"])
        self.assertEqual(carry["scope"]["finite_domain"], {"length": 20})
        pi = self.certificate(SIEVE, dict(spec, source="bbp-pi"))["result"]
        for row in pi["proof_accessibility"]:
            self.assertEqual(row["scope"]["target"], "pi")
            self.assertEqual(row["scope"]["target_identity_evidence"], "External input")
            self.assertEqual(row["scope"]["evidence"], "Finite certificate")
            self.assertNotEqual(row["hypothesis_vector"][IDENTITY], "verified")

    def test_finite_balance_checks_leave_the_limiting_digit_law_open(self):
        cases = [
            dict(kind="ln2-taylor", length=32),
            dict(kind="packet-budget", value="1/3", length=2, packets=[1], complement_packets=[2]),
            dict(kind="local-model", value="1/3", base=2, digit=1, length=4, windows=[[0, 4, "1/3"]], eta="1/8"),
            dict(kind="state-groups", value="1/3", length=4, groups=[[0, 1], [2, 3]]),
        ]
        for spec in cases:
            with self.subTest(kind=spec["kind"]):
                result = self.certificate(BALANCE, spec)["result"]
                self.assertEqual(result["mathematical_evidence"], "Finite certificate")
                self.assertNotIn(LAW, result["proof_conditions"])
                row = next(p for p in result["proof_accessibility"] if p["objective"] == "first_order_balance")
                self.assertEqual(row["hypothesis_vector"][LAW], "open")

    def test_recorded_checker_and_malformed_solver_receipt(self):
        with self.assertRaisesRegex(ValueError, "unavailable in the recorded checker"):
            certify(ORDER, dict(base=2, order=2), dict(self.source, checker_sha256=PHASE44_BASE_CHECKER))
        cert = self.certificate(ORDER, dict(base=2, order=2))
        for witness in (None, [], {}):
            forged = deepcopy(cert)
            forged["result"]["witness"] = witness
            with self.assertRaisesRegex(ValueError, "requires a solver receipt"):
                replay(forged)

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

    def test_chain_reflection_sparse_counts_and_directed_discrepancy(self):
        adapter = "divisibility-chain-reflection"
        for base, a1, multipliers, width, levels in (
            (2, 2, [2, 3, 2, 2], 4, 5), (3, 2, [5, 2, 3], 7, 4),
            (2, 2, [2, 2, 2], 10, 4), (4, 20, [3, 2], 3, 3),
        ):
            spec = dict(base=base, a1=a1, multipliers=multipliers, width=width, levels=levels)
            w = self.certificate(adapter, spec)["result"]["witness"]
            ch = reflection.Chain(base, a1, lambda j: multipliers[j - 1] if j <= len(multipliers) else 2)
            size = ch.a(levels)
            prefix = reflection.digits_be(ch.w_list(levels)[levels], base, size)
            observed = Counter()
            for i in range(size):
                word = 0
                for j in range(width):
                    word = base * word + prefix[(i + j) % size]
                observed[str(word)] += 1
            self.assertEqual(w["reflection"]["w_k"], ch.w_list(levels)[levels])
            self.assertEqual(w["cyclic_word_counts"], observed)
            last, first = w["count_bound"]["last_level"], w["seed_level"]
            self.assertEqual(w["count_bound"]["error"], ch.a(first) + width * sum(3*j + 7 for j in range(first, last + 1)))
        large = self.certificate(adapter, dict(base=2, a1=2, multipliers=[10**12], levels=8, width=5))
        receipt = large["result"]["witness"]
        self.assertIsNone(receipt["reflection"]["w_k"])
        self.assertEqual(sum(receipt["cyclic_word_counts"].values()), 128 * 10**12)
        self.assertEqual(receipt["universal_nonuniform_width"], 10)
        deep = self.certificate(adapter, dict(base=2, a1=2, width=120, levels=105))
        witness = deep["result"]["witness"]
        lower, upper = map(F, witness["discrepancy_exact_enclosure"])
        shown_lower, shown_upper = map(F, witness["discrepancy_decimal_enclosure"])
        self.assertTrue(shown_lower <= lower <= upper <= shown_upper)
        self.assertLessEqual(shown_upper - shown_lower, F(2, 10**27))
        with self.assertRaisesRegex(ValueError, "strict multiplier"):
            self.certificate(adapter, dict(base=2, a1=2, multipliers=[1]))

    def test_gould_exact_discrepancy_and_odd_denominator_controls(self):
        adapter = "gould-discrepancy"
        for d, discrepancy in ((1, F(1)), (5, F(1, 5)), (135, F(1, 40)), (567, F(1, 112))):
            result = self.certificate(adapter, dict(base=2, d=d))["result"]
            self.assertEqual(F(result["limiting_discrepancy"]), discrepancy)
            witness = result["witness"]
            self.assertEqual(F(witness["binary_zero_frequency"]), (1 + discrepancy) / 2)
            rows = witness["valuation_masses"]
            cum, deviations = F(0), []
            for site in range(d):
                t = general.valuation(gcd(site, 3**witness["three_exponent"]), 3)
                deviations.append(cum - F(site, d))
                cum += F(rows[t]["mass"])
                deviations.append(cum - F(site, d))
            self.assertEqual(cum, 1)
            self.assertEqual(max(deviations) - min(deviations), discrepancy)
        for base, d in ((2, 6), (3, 9)):
            with self.assertRaisesRegex(ValueError, "odd denominator"):
                self.certificate(adapter, dict(base=base, d=d))

    def test_kempner_prime_power_lift_and_multiradix_order(self):
        adapter = "kempner-multiradix-order"
        spec = WAVE2[adapter]
        result = self.certificate(adapter, spec)["result"]["witness"]
        self.assertEqual((result["distinct_states"], result["primitive_lift_residue"]), (55, 86687))
        self.assertEqual([(r["radix"], r["exact_normality_order"]) for r in result["radix_orders"]], [(3, 5), (243, 1)])
        for r in result["radix_orders"]:
            for parity in range(2):
                counts = general.unit_histogram(r["radix"], 487, 1, r["exact_normality_order"], 2, parity)
                self.assertEqual(set(counts.values()), {2})
        other = self.certificate(adapter, dict(spec, clock=2, prime=163, radix_powers=[1]))["result"]["witness"]
        self.assertEqual(other["radix_orders"][0]["exact_normality_order"], 4)
        with self.assertRaisesRegex(ValueError, "coprime to the prime-power totient"):
            self.certificate(adapter, dict(spec, radix_powers=[2]))
        with self.assertRaisesRegex(ValueError, "reaches zero"):
            self.certificate(adapter, dict(base=2, clock=2, prime=3))

    def test_theta_descending_core_and_structural_order(self):
        adapter = "theta-prime-power-core"
        d = 8 * 5**6 * 71 * 463 * 13**2 * 17
        r = self.certificate(adapter, dict(d=d))["result"]
        w = r["witness"]
        self.assertEqual((w["binary_shift"], w["odd_core"]), (3, 164365))
        self.assertEqual((r["normality_order_lower"], r["exact_normality_order"], r["order_ceiling"]), (2, 2, 3))
        self.assertEqual(w["order_three_test"], dict(eight_A=10672200, eight_B=10669320, required=10672200))
        structural = self.certificate(adapter, dict(d=d, max_half_period=1))["result"]
        self.assertIsNone(structural["exact_normality_order"])
        self.assertEqual(structural["order_ceiling"], 3)
        pure = self.certificate(adapter, dict(d=3**4 * 5**3 * 13**2))["result"]
        self.assertEqual(pure["witness"]["odd_core"], 81)
        self.assertEqual(pure["exact_normality_order"], 1)

    def test_taylor_odd_recurrence_and_open_density(self):
        adapter = "taylor-transition-recurrence"
        r = self.certificate(adapter, dict(stop=2049))["result"]
        w = r["witness"]
        self.assertEqual((len(w["certified_shifts"]), w["independently_enclosed_transitions"]), (1044, 1049))
        self.assertTrue(all(row["odd_denominator"] % 2 == 1 for row in w["rows"]))
        self.assertEqual(r["mathematical_evidence"], "Finite certificate")
        self.assertEqual((w["positive_lower_density"], w["strict_upper_discrepancy"]), ("Open", "Open"))
        with self.assertRaisesRegex(ValueError, "at or after"):
            self.certificate(adapter, dict(start=10, stop=9))

    def test_wave2_receipts_reject_changed_witnesses(self):
        later_adapters = PHASE45_ADAPTERS.keys() | PHASE46_ADAPTERS.keys()
        self.assertEqual((len(CAPABILITIES.keys() - later_adapters),
                          len(CHECKERS.keys() - later_adapters)), (35, 34))
        self.assertEqual(set(CAPABILITIES) - set(CHECKERS), {"approximation-family"})
        for adapter, spec in WAVE2.items():
            with self.subTest(adapter=adapter):
                certificate = self.certificate(adapter, spec)
                self.assertTrue((SCRIPTS.parent / certificate["result"]["proof_locator"]).is_file())
                self.assertEqual(replay(certificate)["status"], "verified")
                witness = certificate["result"]["witness"]
                witness.pop(next(iter(witness)))
                with self.assertRaisesRegex(ValueError, "differs from exact replay"):
                    replay(certificate)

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
        self.assertEqual(seen, (set(PHASE44_ADAPTERS) - WAVE2.keys()) | {"rational-log"})

    def test_wave2_adapters_through_the_job_and_replay_commands(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            config, database = root / "wave2.json", root / "wave2.sqlite"
            config.write_text(encode(dict(mode="verify", bounds=[dict(adapter=adapter, input=spec)
                                                                for adapter, spec in WAVE2.items()])), encoding="utf-8")
            job = self.engine("submit", database, config)["job"]
            report = self.engine("run", database, "--job", job, "--workers", 1, "--quiet", "--state-dir", root / "state")
            self.assertEqual(report["unique_results"], len(WAVE2))
            with closing(sqlite3.connect(database)) as db:
                rows = db.execute("SELECT id,adapter FROM candidates").fetchall()
            self.assertEqual({adapter for _, adapter in rows}, set(WAVE2))
            for identity, adapter in rows:
                path = root / f"{adapter}.json"
                self.engine("export", database, identity, path)
                self.assertEqual(self.engine("verify", path)["id"], identity)

    def test_launch_uses_submitted_job_ids_after_a_checker_update(self):
        shell = shutil.which("sh")
        if shell is None and os.name == "nt":
            shell = Path(shutil.which("git")).parents[1] / "bin/sh.exe"
        suite = [dict(mode="verify", bounds=[dict(adapter=adapter, input=spec)])
                 for adapter, spec in list(WAVE2.items())[:2]]
        with TemporaryDirectory() as directory:
            root = Path(directory)
            config, database = root / "suite.json", root / "suite.sqlite"
            config.write_text(encode(dict(mode="suite", jobs=suite)), encoding="utf-8")
            stale = dict(self.source, checker_sha256="1" * 64)
            with Store(database) as store:
                old = store.add_job(Domain(suite[0]), stale, execution_hash())
            self.assertEqual(self.engine("run", database, "--job", old, codes=(2,)), None)
            shim = root / "python3"
            shim.write_text('#!/bin/sh\nexec "$ARITHMETIC_TEST_PYTHON" "$@"\n', encoding="ascii", newline="\n")
            shim.chmod(0o755)
            env = dict(os.environ, ARITHMETIC_TEST_PYTHON=sys.executable, PATH=str(root) + os.pathsep + os.environ["PATH"])
            proc = subprocess.run([str(shell), str(EXAMPLES / "phase44-launch.sh"), str(database), str(config),
                                   "--workers", "1", "--quiet", "--state-dir", str(root / "state")],
                                  env=env, capture_output=True, text=True, encoding="utf-8", timeout=120)
            self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
            with Store(database, read_only=True) as store:
                self.assertEqual(store.job(old)["cursor"], 0)
                self.assertEqual([job["status"] for job in store.jobs() if job["id"] != old], ["completed"] * 2)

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
            for database in (a, b):
                with closing(sqlite3.connect(database)) as db:
                    self.assertEqual(db.execute("PRAGMA journal_mode").fetchone()[0], "delete")
            filenames = set(root.iterdir())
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
            self.assertEqual(set(root.iterdir()), filenames)

    def test_monitor_conflicts_with_write_recovery(self):
        import argparse

        parser = argparse.ArgumentParser()
        dashboard_options(parser)
        args = parser.parse_args(["--dir", ".", "--recover-journal"])
        with self.assertRaisesRegex(ValueError, "single-job options"):
            serve_dashboard(args, Registry(None))


if __name__ == "__main__":
    if PROBE_FLAG in sys.argv:
        isolated = {"test_dynamic_phase44_arithmetic_probe", "test_all_five_examples_submit_run_export_and_verify",
                    "test_wave2_adapters_through_the_job_and_replay_commands",
                    "test_launch_uses_submitted_job_ids_after_a_checker_update",
                    "test_multi_dashboard_is_loopback_read_only_and_job_scoped"}
        names = unittest.defaultTestLoader.getTestCaseNames(Phase44Tests)
        suite = unittest.TestSuite(Phase44Tests(name) for name in names if name not in isolated)
        status = unittest.TextTestRunner().run(suite)
        if probe.modules != probe.loaded:
            raise AssertionError(f"checker modules missed by the probe: {sorted(probe.modules - probe.loaded)}")
        sys.exit(0 if status.wasSuccessful() else 1)
    unittest.main()
