"""Phase 43 regression tests for exact math, migrations and isolated snapshots."""

import ast
from contextlib import closing
from fractions import Fraction as F
import json
from math import gcd
from pathlib import Path
from random import Random
import sqlite3
import subprocess
import sys
import tempfile
import unittest

from arithmetic_engine.cli import execution_hash
from arithmetic_engine.ingest import BASELINE_CHECKER, export_snapshot, ingest_snapshot
from arithmetic_engine.migration import SCHEMA_VERSION, migrate, rollback, schema_version
from arithmetic_engine.search import Domain
from arithmetic_engine.store import Store, dominates
from arithmetic_engine.verifier import certify, encode, read, replay, source_record
from phase43_automata_discrepancy_gemini import mixed_degree_word_law

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "docs/engine/examples"
LOG = dict(target="ln 3/2", nodes=["1/2"], coefficients=[1], slopes=[1], N=7)


class Phase43AdapterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = source_record()

    def check(self, adapter, spec):
        certificate = certify(adapter, spec, self.source)
        self.assertEqual(replay(json.loads(encode(certificate)))["status"], "verified")
        return certificate["result"]

    def test_checker_sources_have_no_float_or_complex_syntax(self):
        inexact_names = {"float", "complex"}
        for module in ("arithmetic_engine/math_adapters", "arithmetic_engine/discovery",
                       "arithmetic_engine/verifier", "arithmetic_engine/search",
                       "arithmetic_engine/workers", "arithmetic_engine/store", "phase43_automata_discrepancy_gemini",
                       "phase43_intrinsic_transfer_sol", "phase43_wildcard_sonnet",
                       "arithmetic_engine/analysis", "phase44_theta_extension_sol"):
            path = ROOT / "scripts" / f"{module}.py"
            with self.subTest(module=module):
                for node in ast.walk(ast.parse(path.read_bytes(), filename=str(path))):
                    if isinstance(node, ast.Constant):
                        self.assertNotIsInstance(node.value, (float, complex), f"{path}:{node.lineno}")
                    elif isinstance(node, ast.Name):
                        self.assertNotIn(node.id, inexact_names, f"{path}:{node.lineno}")
                    elif isinstance(node, ast.Attribute):
                        self.assertNotIn(node.attr, inexact_names, f"{path}:{node.lineno}")
                    elif isinstance(node, ast.alias):
                        self.assertFalse({node.name, node.asname} & inexact_names, f"{path}:{node.lineno}")

    def test_phase42_frontier_rates_chamber_and_masking(self):
        inputs = read(EXAMPLES / "phase42-frontier.json")["bounds"]
        results = {row["label"]: self.check(row["adapter"], row["input"]) for row in inputs}
        flagship = results["24-node flagship"]
        crossing = results["13-node crossing"]
        for result, rho, delta, depth in [(flagship, F(1, 14), F(4, 7), 195),
                                          (crossing, F(1, 12), F(3, 5), 194)]:
            self.assertEqual(result["witness"]["rho"], (rho, rho))
            self.assertEqual(result["witness"]["delta"], (delta, delta))
            self.assertLess(result["witness"]["shifted_log_denominator_rate"][1], F(1, 2))
            self.assertTrue(all(result["witness"]["parity_constants"]))
            self.assertEqual(result["pre_clearing"]["unshifted_radix_depth"], depth)
            self.assertTrue(result["pre_clearing"]["masking_certified"])
            self.assertEqual(result["usable_post_clearing_window"], 0)
            cancellations = result["retained_prime_cancellations"]
            self.assertTrue(cancellations["cancelled_prime_depths"])
            self.assertEqual(cancellations["dyadic_depth"]["clock_parity"], 1)
            self.assertEqual(cancellations["dyadic_depth"]["attained_depth"], depth)
            profile = next(p for p in result["profiles"] if p["profile"].startswith("combined/"))
            self.assertTrue({"off_radix_rate", "radix_depth_rate", "total_denominator_rate",
                             "absolute_approximation_error", "usable_post_clearing_window",
                             "pre_clearing_overhang", "coefficient_height", "retained_prime_powers",
                             "template_compatibility"} <= profile["objectives"].keys())
        even = self.check("log-identity", dict(inputs[0]["input"], shift=112))
        depth = even["retained_prime_cancellations"]["dyadic_depth"]
        self.assertEqual((depth["clock_parity"], depth["attained_depth"]), (0, 178))
        for label, height in [("10-node height 342", 342), ("13-node height 264", 264)]:
            self.assertEqual(results[label]["witness"]["profile"]["coefficient_height"], (height, height))
        schedule = results["24-node two-group chamber 1"]
        self.assertEqual((schedule["short_cutoff"], schedule["long_cutoff"], schedule["clearing_depth_upper"]),
                         (F(1, 14), F(1, 7), F(11, 7)))
        dual = results["D = 191 full-alphabet exclusion"]["witness"]
        self.assertEqual((dual["columns"], dual["dual"][-2:]), (264, [0, F(-640, 441)]))

    def test_phase42_finite_adapters_and_nonidentity(self):
        taylor = dict(rows=[["-1/2", 1, -1]], target=2, shift=0)
        extended = dict(taylor, rows=taylor["rows"] + [["-1/4", 1, 2], ["-7/16", 1, -1]])
        self.assertTrue(self.check("log-pareto", dict(left=taylor, right=extended))["witness"]["left_dominates"])
        packet = self.check("dyadic-packet", dict(indices=[15, 30]))
        self.assertEqual(packet["witness"]["value"], sum(F(1, n << n) for n in (15, 30)))
        self.assertFalse(packet["witness"]["dyadic"])
        prices = self.check("coupled-recoding", dict(positive=[1, 2], negative=[2, 1]))
        self.assertTrue(prices["witness"]["carry_inequalities"])
        rejected = self.check("log-identity", dict(rows=[["1/2", 1, 1]], target=2))
        self.assertEqual(rejected["status"], "mathematical_rejection")

    def test_log_identity_replays_at_the_cutoff_limit(self):
        result = self.check("log-identity", dict(rows=[["-1/2", 4096, -1]], target=2, shift=0))
        self.assertEqual(result["status"], "exact_identity_verified")
        self.assertEqual(result["pre_clearing"]["unshifted_radix_depth"], 4096 + 12)

        # Three terms per step at shift 1366 exceed the supplemental cutoff by two.
        result = self.check("log-identity", dict(rows=[["-1/2", 3, -1]], target=2, shift=1366, budget=1))
        self.assertEqual(result["status"], "exact_identity_verified")
        self.assertEqual(result["witness"]["sample"]["iterations"], 1366)
        self.assertTrue(any("max_cutoff=4096" in reason for reason in result["missing_hypotheses"]))

    def test_log_chamber_near_unit_contractions(self):
        x1, x2 = F(1, 2**60) - 1, F(1, 2**59) - 1
        a1, a2 = x2, -x1  # The first long-group moment vanishes.
        a_short = (1 + 60*a1 + 59*a2) / -60  # The combined identity is ln 2.
        short = [[str(x1), str(a_short)]]
        long = [[str(x1), str(a1)], [str(x2), str(a2)]]
        result = self.check("log-chamber", dict(target="ln 2", short=short, long=long, chamber=1))
        self.assertEqual(result["status"], "exact_identity_verified")
        self.assertEqual(result["long_group_moments"], [0])
        self.assertGreater(result["short_cutoff"], 2**59)
        self.assertGreaterEqual(result["long_cutoff"], result["short_cutoff"])
        self.assertEqual(result["clearing_depth_upper"], 60 * result["long_cutoff"])

        extra = str(F(1, 2**61) - 1)
        with_duplicates = self.check("log-chamber", dict(target="ln 2", short=short,
                                     long=long + [[extra, 1], [extra, -1]], chamber=1))
        for key in ("short_cutoff", "long_cutoff", "clearing_depth_upper"):
            self.assertEqual(with_duplicates[key], result[key])

    def test_log_chamber_rejects_empty_collapsed_groups_and_zero_target(self):
        active = [["-1/2", 3], ["-3/4", -2]]
        cancelled = [["-1/2", 1], ["-1/2", -1]]
        for short, long in ((cancelled, active), (active, cancelled)):
            with self.subTest(short=short), self.assertRaisesRegex(ValueError, "both chamber groups"):
                self.check("log-chamber", dict(target="ln 2", short=short, long=long, chamber=1))
        with self.assertRaisesRegex(ValueError, "target logarithm must be nonzero"):
            self.check("log-chamber", dict(target={}, short=[["-1/2", -3], ["-3/4", 2]],
                                            long=active, chamber=1))

    def test_phase42_distribution_laws_and_candidate(self):
        streams = [dict(exponents=[a, 0, 0], coefficients=[[v]], exceptions=[[0, 0]])
                   for a, v in ((1, -1), (2, 3), (3, 3))]
        law = self.check("quadratic-word-law", dict(base=2, d=3, width=3, streams=streams))
        self.assertEqual(law["witness"]["frequencies"][7], {1: F(1, 2), 2: F(-1, 8), 3: F(-1, 12), 6: F(1, 36)})
        self.assertEqual(law["clock_scope"], "all starts")
        stern = self.check("stern-residues", dict(modulus=4))
        self.assertEqual(stern["witness"]["frequencies"], [F(1, 3)]*3 + [0])
        mahler = self.check("kempner-mahler", dict(base=2, c=2, d=3, width=2))
        self.assertEqual(mahler["witness"]["discrepancy_maximum"], F(4, 7))
        stern = self.check("stern-clock", dict(base=2, d=3, clocks=[[2, 1], [3, 1]], width=1))
        self.assertEqual((stern["frequencies"][0], stern["discrepancy"]), (F(43, 64), F(11, 32)))
        pending = self.check("stern-clock", dict(base=2, d=3, dilation=1, clocks=[[2, 1]]))
        self.assertEqual(pending["status"], "candidate_missing_hypothesis")
        self.assertIn("twisted", pending["missing_hypotheses"][0])
        self.assertFalse(pending["theorem_ids"])

    def test_multi_target_verifiers_and_grid_partition(self):
        gaussian = self.check("gaussian-log", dict(nodes=[[1, "1/3"], [1, "1/7"]],
                                                  coefficients=[1, 1], target=["20/21", "10/21"]))
        self.assertEqual(gaussian["angle"]["gaussian_unit_product"], (1, 0))
        for radicand in (2, 3, 5):
            result = self.check("quadratic-log", dict(radicand=radicand, target=[str(1 + F(radicand, 16)), "1/2"],
                                                     nodes=["1/4"], coefficients=[2], cutoff=2))
            self.assertEqual(result["prefix"], [-F(radicand, 16), F(1, 2)])
        domain = Domain(dict(mode="grid", bounds=dict(adapter="bbp-polylog", fixed=dict(family="polylog"),
                                                      axes=dict(argument=["1/2", "2/3"], order=[2, 3],
                                                                form=["native", "duplication"]))))
        self.assertEqual(domain.count, 8)
        outcomes = []
        for index in range(domain.count):
            _, [(certificate, _)] = domain.evaluate(index, self.source, 100, 1 << 20)
            outcomes.append(certificate["result"]["target_enclosure"])
        for left, right in ((outcomes[i], outcomes[i+2]) for i in (0, 1, 4, 5)):
            self.assertLessEqual(max(left[0], right[0]), min(left[1], right[1]))
        pi = [4, 0, 0, -2, -1, -1, 0, 0]
        slot = [a+b for a, b in zip(pi, [-8, 8, 4, 8, 2, 2, -1, 0])]
        result = self.check("bbp-polylog", dict(family="hexadecimal", target="pi", left=slot, right=pi))
        self.assertEqual(result["status"], "exact_identity_verified")
        self.assertTrue(result["witness"]["special_value_equality"])

    def test_set_dominance_preserves_tradeoffs(self):
        def profile(cost, primes):
            return {"combined": {"direction": "min", "unit": "nats", "bounds": [cost, cost]},
                    "primes": {"direction": "max", "unit": "powers", "members": primes}}
        self.assertFalse(dominates(profile(1, [3]), profile(2, [3, 9])))
        self.assertFalse(dominates(profile(2, [3, 9]), profile(1, [3])))
        self.assertTrue(dominates(profile(1, [3, 9]), profile(2, [3])))


    def test_mixed_clock_pre_cutoff_head_survives_cancellation(self):
        cubic = dict(poly=[0, 0, 0, 1], coeff=[1])
        opposite = dict(cubic, coeff=[-1], n0=2)
        square = dict(poly=[0, 0, 1], coeff=[1])
        spec = dict(base=2, d=3, width=2, streams=[cubic, opposite, square])
        result = self.check("mixed-degree-word-law", spec)
        law = {1: {1: F(1, 2)}, 2: {1: F(1, 2)}}
        self.assertEqual((result["r_min"], result["cancelled_head_mod_d"], result["frequencies"]), (2, 2, law))
        fallback = self.check("mixed-degree-word-law", dict(spec, streams=[cubic, opposite]))
        self.assertTrue(fallback["rational_periodic"])
        self.assertIsNone(fallback["r_min"])
        self.assertEqual(fallback["frequencies"], law)
        sampled = self.check("mixed-degree-word-law", dict(spec, streams=[cubic, opposite], stride=2, offset=1))
        self.assertEqual(sampled["frequencies"], {1: {1: F(1)}})
        zero = self.check("mixed-degree-word-law", dict(spec, streams=[cubic, dict(opposite, n0=1)]))
        self.assertEqual(zero["frequencies"], {0: {1: F(1)}})

    def test_mixed_clock_radical_degree_is_chosen_after_cancellation(self):
        square = dict(poly=[0, 0, 1], coeff=[1])
        first = dict(poly=[0, 0, 0, 1], coeff=[-1])
        second = dict(poly=[0, 0, 0, 2], coeff=[1])
        result = self.check("mixed-degree-word-law", dict(base=2, d=1, width=1,
                            streams=[square, dict(square, coeff=[-1]), first, second]))
        self.assertEqual(result["r_min"], 3)
        self.assertEqual(result["frequencies"], {0: {4: F(1, 4)}, 1: {1: F(1), 4: -F(1, 4)}})

    def test_mixed_clock_subleading_split_and_rational_head_convolution(self):
        first = dict(poly=[0, 0, 0, 1], coeff=[1])
        second = dict(poly=[0, 1, 0, 1], coeff=[-1])
        spec = dict(base=2, d=3, width=2, streams=[first, second])
        split = self.check("mixed-degree-word-law", spec)
        self.assertEqual(split["frequencies"], {w: {1: F(1, 3)} for w in (0, 1, 2)})
        rows = [dict(poly=[0, 0, 1], coeff=[-1]), dict(poly=[0, 0, 2], coeff=[3]),
                dict(poly=[0, 0, 0, 2], coeff=[1])]
        mixed = self.check("mixed-degree-word-law", dict(spec, streams=rows))
        self.assertEqual(mixed["r_min"], 2)
        self.assertEqual(mixed["frequencies"][1], {1: F(1, 3)})
        self.assertEqual(mixed["frequencies"][3], {1: F(1, 3), 2: -F(1, 12)})

    def test_mixed_clock_alignment_and_periodic_cancellation(self):
        first = dict(poly=[0, 0, 1], coeff=[1, 0], n0=0)
        shifted = dict(poly=[1, 2, 1], coeff=[0, -1], n0=0)
        spec = dict(base=2, d=3, width=2, streams=[first, shifted])
        result = self.check("mixed-degree-word-law", spec)
        self.assertIsNone(result["r_min"])
        self.assertEqual(result["finite_head_mod_d"], 1)
        with self.assertRaisesRegex(ValueError, "integer-valued"):
            self.check("mixed-degree-word-law", dict(spec, streams=[dict(first, poly=[0, 0, "1/2"])]))

    def test_mixed_degree_word_law_matches_wave_one_reference(self):
        rng = Random(43)
        for base in (2, 3, 5):
            denominators = [d for d in range(1, 10, 2) if gcd(base, d) == 1]
            for case in range(25):
                d = rng.choice(denominators)
                width = rng.randint(1, 3)
                finite_head = rng.randint(-d, d)
                streams = []
                for _ in range(rng.randint(1, 3)):
                    degree = rng.randint(2, 3)
                    poly = [rng.randint(0, 3) for _ in range(degree)] + [rng.randint(1, 3)]
                    coeff = [rng.randint(-2, 2) for _ in range(rng.randint(1, 3))]
                    streams.append(dict(poly=poly, coeff=coeff, n0=rng.randint(0, 3)))
                with self.subTest(base=base, d=d, case=case):
                    r_min, probabilities = mixed_degree_word_law(streams, base, d, width, finite_head)
                    if r_min is None:
                        expected = {word: {1: p} for word, p in enumerate(probabilities) if p}
                    else:
                        expected = {word: p.terms for word, p in enumerate(probabilities) if p.terms}
                    spec = dict(base=base, d=d, width=width, streams=streams, finite_head=finite_head)
                    result = self.check("mixed-degree-word-law", spec)
                    self.assertEqual((result["r_min"], result["frequencies"]), (r_min, expected))

    def test_theta_half_period_counts_and_cap(self):
        exact = self.check("phi-undilated-order", dict(d=164365))
        self.assertEqual((exact["radix_order"], exact["half_period"], exact["table_size"]), (4620, 2310, 10672200))
        self.assertEqual(exact["half_period_drift"], 0)
        self.assertEqual(exact["word_counts"][2], [2668050] * 4)
        self.assertEqual(exact["word_counts"][3],
                         [1334385, 1333665, 1334385, 1333665, 1333665, 1334385, 1333665, 1334385])
        self.assertEqual(exact["exact_normality_order"], 2)
        capped = self.check("phi-undilated-order", dict(d=164365, max_k=2))
        self.assertEqual((capped["normality_order_lower"], capped["order_ceiling"]), (2, 3))
        self.assertIsNone(capped["exact_normality_order"])
        self.assertNotIn(3, capped["word_counts"])

    def test_theta_exponent_cap_and_binary_shift(self):
        lifted = self.check("phi-undilated-order", dict(d=4 * 25 * 164365))
        self.assertEqual((lifted["binary_shift"], lifted["odd_core"], lifted["exact_normality_order"]), (2, 164365, 2))
        self.assertEqual([step["prime"] for step in lifted["peeling"]], [5, 5])
        blocked = self.check("phi-undilated-order", dict(d=71 * 463))
        self.assertEqual(blocked["exact_normality_order"], 1)
        drift = self.check("phi-undilated-order", dict(d=465))
        self.assertEqual(drift["odd_core"], 155)
        self.assertEqual(drift["peeling"], [dict(rule="half-period drift", before=465, after=155, drift=155)])

    def test_euler_zero_rows_and_analytic_exclusion(self):
        for kind in ("E", "E3"):
            with self.subTest(kind=kind):
                spec = dict(d=5, kind=kind)
                exclusion = self.check("euler-poly-operator", spec)
                self.assertEqual((exclusion["method"], exclusion["target_order_hits"]), ("analytic", 0))
                self.assertLess(exclusion["frequency_01_upper"], F(1, 4))
                result = self.check("euler-poly-operator", dict(spec, polynomial=[3, -7, 1, 0]))
                self.assertGreaterEqual(result["zero_row_mass"], result["zero_row_mass_lower"])
                self.assertLess(F(result["word_counts"][2][1], result["table_size"]), F(1, 4))
                self.assertFalse(result["meets_target_order"])
        even = self.check("euler-poly-operator", dict(base=3, d=4, kind="E3", polynomial=[1, -1]))
        self.assertGreaterEqual(even["zero_row_mass"], even["zero_row_mass_lower"])

    def test_euler_odd_order_and_falling_factorial_classification(self):
        odd = self.check("euler-poly-operator", dict(d=7, kind="E3"))
        self.assertEqual((odd["method"], odd["target_order_hits"]), ("analytic", 0))
        self.assertIn("odd radix order", odd["order_two_obstruction"])
        for kind, vector_count, law_count, order_one in (("E", 27, 15, 18), ("E3", 9, 3, 6)):
            with self.subTest(kind=kind):
                result = self.check("euler-poly-operator", dict(d=3, kind=kind))
                self.assertEqual(result["mathematical_evidence"], "Finite certificate")
                self.assertEqual((result["active_residue_vectors"], result["distinct_two_bit_laws"],
                                  result["order_one_hits"], result["order_two_hits"]),
                                 (vector_count, law_count, order_one, 0))

    def test_increment_doubling_carry_counter_and_fermat_complement(self):
        spec = dict(base=2, c=2, k=4, frequency_terms=64)
        result = self.check("increment-doubling", spec)
        self.assertEqual((result["w_k"], result["prefix"], result["final_digit"]), (26472, 26472, 0))
        self.assertEqual(result["counter_residue"] % 256, 100)
        balance = result["carry_balance"]
        self.assertEqual((balance["sum_carries"], balance["affected_blocks"]), (1, 2))
        lo, hi = result["p1_interval"]
        self.assertTrue(F("0.53701074643456627") < lo <= hi < F("0.53701074643456628"))
        self.assertTrue(result["simple_nonnormality_certified"])
        fermat = self.check("increment-doubling", dict(spec, family="fermat"))
        self.assertEqual((fermat["prefix"], fermat["p1_interval"]), (65535 - 26472, (1 - hi, 1 - lo)))
        self.assertEqual(fermat["final_digit"], 1)

    def test_increment_doubling_other_radices(self):
        result = self.check("increment-doubling", dict(base=3, c=3, k=2, frequency_terms=48))
        lo, hi = result["p1_interval"]
        self.assertTrue(F("0.26648714045267113") < lo <= hi < F("0.26648714045267115"))
        fermat = self.check("increment-doubling", dict(base=3, c=2, k=3, family="fermat"))
        self.assertEqual(fermat["status"], "exact_finite_arithmetic_result")
        self.assertIsNone(fermat["p1_interval"])
        self.assertIsInstance(fermat["prefix"], int)

    def test_legendre_positive_windows_and_distinct_words(self):
        cases = (("ln 2", 2, 91, 3, 61, 28), ("BC-24", 2, 136, 4, 100, 33),
                 ("ln 2", 3, 57, 0, 40, 18), ("BC-24", 3, 86, 0, 66, 21),
                 ("ln 2", 10, 27, 3, 18, 7), ("BC-24", 10, 41, 4, 29, 9))
        for target, base, precision, clearing, width, count in cases:
            with self.subTest(target=target, base=base):
                result = self.check("legendre-window", dict(target=target, n=18, base=base))
                self.assertTrue(result["positive_post_clearing_window_certified"])
                self.assertEqual((result["precision_floor"], result["clearing_shift"],
                                  result["word_width"], result["distinct_word_count"]),
                                 (precision, clearing, width, count))
                self.assertNotIn(None, result["words_from_clearing"])
                self.assertEqual(len(set(result["words_from_clearing"])), count)
                self.assertEqual(result["mathematical_evidence"], "Finite certificate")

    def test_ln2_transition_menu_and_repaired_endpoint_threshold(self):
        transitions = self.check("ln2-transition-menu", {})
        self.assertEqual(transitions["menu_hit_counts"], [56, 94, 94, 94, 94, 94, 97])
        self.assertEqual((transitions["mixed_sign_transitions"], transitions["all_families_active_shifts"]), (8, 0))
        self.assertEqual(len(transitions["transitions"]), 97)
        endpoint = self.check("ln2-twelve-node-endpoint", {})
        self.assertEqual((endpoint["threshold_offset"], endpoint["contender_index"]), (3, 1 << 68))
        self.assertEqual((endpoint["contender_valuation_threshold"], endpoint["contender_valuation"]), (67, 68))
        self.assertTrue(endpoint["unique_deepest_contender"])
        self.assertEqual(endpoint["reduced_depth"], endpoint["endpoint_depth"] + 1)

    def test_phase43_discovery_config_and_replay_rejects_tampering(self):
        domain = Domain(read(EXAMPLES / "phase43-discovery.json"))
        self.assertEqual(domain.count, 10)
        for index in range(domain.count):
            with self.subTest(index=index):
                stats, [(certificate, label)] = domain.evaluate(index, self.source, 200_000, 1 << 20)
                self.assertEqual(stats["verified"], 1)
                self.assertIsInstance(label, str)
                saved = json.loads(encode(certificate))
                self.assertEqual(replay(saved)["status"], "verified")
                saved["result"]["mathematical_evidence"] = "Kernel-verified"
                with self.assertRaisesRegex(ValueError, "differs from exact replay"):
                    replay(saved)


class SnapshotTests(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        root = Path(self.folder.name)
        self.working, self.snapshot, self.destination = (root / name for name in ("run", "snapshot", "handoff"))
        self.source = source_record()

    def fixture(self, *, legacy=False, forge=False, wal=False):
        original = self.source if not legacy else dict(
            revision="40df7d5b62bc0e35ad3baac6015496947431386f", dirty_scripts=False,
            checker_sha256=BASELINE_CHECKER)
        domain = Domain(dict(mode="verify", bounds=[dict(adapter="rational-log", input=LOG)]))
        certificate = certify("rational-log", LOG, original)
        with Store(self.working) as store:
            job = store.add_job(domain, original, execution_hash())
            if forge:
                certificate["result"]["theorem_ids"] += ["GF-278"]
                certificate["result"]["profiles"][0]["objectives"]["radix_depth"]["bounds"] = [0, 0]
            store.publish(job, 0, [({}, [(certificate, "fixture")])])
            rollback(store.db)
        if wal:
            with closing(sqlite3.connect(self.working)) as db:
                db.execute("PRAGMA journal_mode=WAL")
                # Commit an update while the writer remains connected, then leave an uncommitted change.
                with db:
                    db.execute("UPDATE jobs SET detail='committed'")
                db.execute("UPDATE jobs SET detail='uncommitted'")
                export_snapshot(self.working, self.snapshot)
                db.rollback()
            with closing(sqlite3.connect(self.snapshot)) as db:
                self.assertEqual(db.execute("SELECT detail FROM jobs").fetchone()[0], "committed")
        else:
            export_snapshot(self.working, self.snapshot)
        return job, certificate

    def test_snapshot_cli_backup_dedup_and_provenance(self):
        job, cert = self.fixture(wal=True)
        before = self.snapshot.read_bytes()
        run = subprocess.run([sys.executable, "-B", str(ROOT / "scripts/arithmetic_research_engine.py"),
                              "ingest-snapshot", str(self.snapshot), str(self.destination), "--job", job],
                             check=True, capture_output=True, text=True)
        report = json.loads(run.stdout)
        self.assertEqual((report["counts"]["new_candidates"], report["counts"]["same_checker_replays"]), (1, 1))
        self.assertEqual(self.snapshot.read_bytes(), before)
        with Store(self.destination) as store:
            repeated = ingest_snapshot(self.snapshot, store)
            self.assertEqual(repeated["counts"]["duplicate_candidates"], 1)
            self.assertEqual(store.db.execute("SELECT count(*) FROM ingested_candidates").fetchone()[0], 1)
            saved = store.export(cert["id"])
            self.assertEqual(replay(saved)["status"], "verified")
            self.assertEqual(self.source["revision"], report["jobs"][0]["source"]["revision"])
            self.assertEqual(store.db.execute("SELECT count(*) FROM jobs").fetchone()[0], 0)
            with self.assertRaisesRegex(ValueError, "discard provenance"):
                rollback(store.db)
            self.assertEqual(schema_version(store.db), SCHEMA_VERSION)
        with self.assertRaises(FileExistsError):
            export_snapshot(self.working, self.snapshot)

    def test_same_checker_rejects_forged_assertions(self):
        self.fixture(forge=True)
        with Store(self.destination) as store:
            report = ingest_snapshot(self.snapshot, store)
            self.assertEqual(report["counts"], {"rejected": 1})
            self.assertIn("differs from exact replay", report["highlights"][0]["reason"])
            self.assertEqual(store.db.execute("SELECT count(*) FROM candidates").fetchone()[0], 0)

    def test_legacy_reissues_from_arithmetic_and_ignores_claims(self):
        _, old = self.fixture(legacy=True, forge=True)
        with Store(self.destination) as store:
            report = ingest_snapshot(self.snapshot, store)
            self.assertEqual(report["counts"]["rebuilt_from_baseline"], 1)
            current = report["highlights"][0]["candidate"]
            self.assertNotEqual(current, old["id"])
            fresh = store.export(current)
            self.assertEqual(fresh["result"], json.loads(encode(certify("rational-log", LOG, self.source)))["result"])
            self.assertNotIn("GF-278", fresh["result"]["theorem_ids"])
            original = store.db.execute("SELECT original_id, original_source FROM ingested_candidates").fetchone()
            self.assertEqual((original[0], json.loads(original[1])["checker_sha256"]), (old["id"], BASELINE_CHECKER))

    def test_schema_round_trip_preserves_checkpoints_and_frontier(self):
        job, cert = self.fixture()
        with closing(sqlite3.connect(self.working)) as db:
            self.assertEqual(schema_version(db), 1)
        with Store(self.working) as store:
            self.assertEqual(schema_version(store.db), SCHEMA_VERSION)
            self.assertEqual(store.job(job)["cursor"], 1)
            self.assertEqual(store.export(cert["id"]), json.loads(encode(cert)))
            before = store.db.execute("SELECT count(*) FROM frontier").fetchone()[0]
            rollback(store.db)
            self.assertEqual(schema_version(store.db), 1)
            migrate(store.db)
            self.assertEqual(store.db.execute("SELECT count(*) FROM frontier").fetchone()[0], before)

    def test_rollback_preserves_orphaned_ingestion_provenance(self):
        with closing(sqlite3.connect(":memory:")) as db:
            db.execute("PRAGMA foreign_keys = OFF")
            migrate(db)
            row = ("missing-source", "original-id", "original-digest", "{}", "missing-candidate")
            with db:
                db.execute("INSERT INTO ingested_candidates VALUES (?, ?, ?, ?, ?)", row)
            with self.assertRaisesRegex(ValueError, "discard provenance"):
                rollback(db)
            self.assertEqual(schema_version(db), SCHEMA_VERSION)
            self.assertEqual(db.execute("SELECT * FROM ingested_candidates").fetchone(), row)

    def test_stale_or_corrupt_sources_do_not_publish(self):
        self.fixture()
        Path(str(self.snapshot) + "-wal").write_bytes(b"uncheckpointed WAL")
        with Store(self.destination) as store:
            with self.assertRaisesRegex(ValueError, "sealed snapshot"):
                ingest_snapshot(self.snapshot, store)
            Path(str(self.snapshot) + "-wal").unlink()
            with closing(sqlite3.connect(self.snapshot)) as db, db:
                extra = db.execute("SELECT * FROM jobs").fetchone()
                db.execute("INSERT INTO jobs VALUES(?,?,?,?,?,?,?,?,?)", ("z", *extra[1:4], 2, *extra[5:]))
            with self.assertRaisesRegex(ValueError, "total"):
                ingest_snapshot(self.snapshot, store)
            self.assertEqual(store.db.execute("SELECT count(*) FROM candidates").fetchone()[0], 0)
            self.assertEqual(store.db.execute("SELECT count(*) FROM ingestion_sources").fetchone()[0], 0)

    def test_failed_migration_leaves_schema_one(self):
        self.fixture()
        with closing(sqlite3.connect(self.working)) as db:
            db.execute("CREATE TABLE ingested_candidates(conflict INTEGER)")
            with self.assertRaises(sqlite3.OperationalError):
                migrate(db)
            self.assertEqual(schema_version(db), 1)
            self.assertIsNone(db.execute("SELECT name FROM sqlite_schema WHERE name='ingestion_sources'").fetchone())
            self.assertEqual(db.execute("SELECT count(*) FROM candidates").fetchone()[0], 1)
