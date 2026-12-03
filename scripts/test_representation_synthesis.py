"""Controlled Phase 38–39 corpus. Exact values alone cannot certify a proof route."""

import ast
from fractions import Fraction
from itertools import combinations, product
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from types import ModuleType
import unittest
from unittest.mock import patch

import phase40_signed_lambert_astra
from phase41_log_frontiers_rays_astra import WIDE
import representation_synthesis as synthesis
from research_tools import (
    audit_zero_float, boundary_flux, integer_kernel, integer_power, minimum_cost_flow,
    prefix_rate_extrema, residue_subset,
)


def match(family, radix=2, **parameters):
    return synthesis.run("match", {"family": family, "radix": radix, **parameters})


def request(action, **spec):
    return synthesis.run(action, spec)


def verdicts(result):
    return {theorem["conclusion"] for theorem in result["applicable_theorems"]}


class ControlledMathematicalCorpus(unittest.TestCase):
    # 1. Known normal templates, with theorem-specific hypotheses.
    def test_stoneham_polynomial_and_product(self):
        alpha = match("stoneham", b=2, c=3)
        self.assertEqual(alpha["matched_templates"], ["T-N-STONEHAM-POLY"])
        self.assertEqual(alpha["applicable_theorems"][0]["id"], "ST-01")
        self.assertEqual(alpha["witness"]["off_radix_primes"], {3: 1})
        self.assertIn("normality", verdicts(match("stoneham", b=2, c=15, polynomial=[1, 0, "1/3"])))
        self.assertIn("normality", verdicts(match("stoneham_product", b=2, p=3, factors=[[1, 1], [2, 3]])))
        self.assertEqual(match("stoneham", radix=3, b=3, c=2,
                               polynomial=[0, 1, 1])["status"], "rejected")
        self.assertEqual(match("stoneham", b=2, c=3, polynomial=[5])["status"], "rejected")
        self.assertEqual(match("stoneham_component", b=2, c=4, m=1)["status"], "rejected")
        self.assertIn("normality", verdicts(match("stoneham_component", b=2, c=3, m=1)))

    def test_finite_nonresonant_cyclotomic_cells(self):
        result = match("cyclotomic", b=2, p=3, components=[[1, 1], [2, 1]])
        self.assertEqual(result["matched_templates"], ["T-N-CYCLOTOMIC-FINITE"])
        self.assertEqual(result["witness"]["cyclotomic_polynomial"], (1, 1))
        self.assertEqual(result["witness"]["resonant_cells"], [])
        self.assertEqual(result["witness"]["cells"][0]["remainder"], [Fraction(-1, 2)])
        other = match("cyclotomic", b=2, p=5, components=[[1, 1]])
        self.assertEqual(other["witness"]["cyclotomic_polynomial"], (1, 0, 1))
        self.assertIn("normality", verdicts(other))
        nonprim = match("cyclotomic", b=2, p=7, components=[[1, 1], [2, 2], [3, 3]])
        self.assertEqual(nonprim["witness"]["order"], 3)
        self.assertEqual(nonprim["witness"]["cyclotomic_polynomial"], (1, 1, 1))
        self.assertIn("nonnormality", verdicts(nonprim))

    def test_other_constructive_templates(self):
        self.assertIn("normality", verdicts(match("fixed_width_log", primes=[2, 3], width=10)))
        self.assertEqual(match("fixed_width_log", primes=[2, 5], width=10)["status"], "rejected")
        self.assertIn("normality", verdicts(match("power_interval", b=2, c=3, order=2,
                                                  polynomial=[0, 1])))
        self.assertEqual(match("power_interval", b=2, c=3, order=1,
                               polynomial=[0, 1])["status"], "rejected")

    # 2. Known nonnormal instances with different strengths.
    def test_ordinary_lambert_and_scope(self):
        self.assertEqual(verdicts(match("lambert", kind="ordinary", k=3)), {
            "simple_nonnormality", "disjunctivity", "strict_upper_discrepancy",
        })
        self.assertNotIn("simple_nonnormality", verdicts(match("lambert", kind="ordinary", k=2)))
        self.assertEqual(match("lambert", radix=3, kind="ordinary", k=3)["status"], "rejected")

    def test_signed_lambert_thresholds_and_evidence(self):
        result = match("lambert", kind="signed", k=20)
        self.assertIn("simple_nonnormality", verdicts(result))
        theorem = next(row for row in result["applicable_theorems"] if row["id"] == "GF-188")
        self.assertEqual(theorem["evidence"], "Lean-supported paper proof")
        self.assertNotIn("simple_nonnormality", verdicts(match("lambert", kind="signed", k=19)))
        self.assertIn("simple_nonnormality", verdicts(match("lambert", kind="signed_squarefree", k=19)))
        self.assertNotIn("simple_nonnormality", verdicts(match("lambert", kind="signed_squarefree", k=18)))
        self.assertNotIn("simple_nonnormality", verdicts(match("lambert", target="K-EP8",
                                                               kind="signed", k=3)))
        self.assertIn("simple_nonnormality", verdicts(match("lambert", radix=256, kind="signed", k=3)))

    def test_resonant_u_over_13(self):
        result = match("cyclotomic", b=2, p=3, components=[[1, "6/13"], [2, "4/13"]])
        self.assertEqual(result["matched_templates"], ["T-X-CYCLOTOMIC-RES"])
        self.assertEqual(result["witness"]["resonant_cells"], [3, 4, 5])
        self.assertIn("Phi_d divides", result["rejected_templates"]["T-N-CYCLOTOMIC-FINITE"]["hypothesis"])
        self.assertEqual(match("cyclotomic", b=2, p=9, components=[[1, 1]])["status"], "rejected")

    def test_mahler_reciprocal_y23(self):
        self.assertIn("K_b membership and nonnormality", verdicts(match("mahler_reciprocal", b=2, m=3)))
        self.assertEqual(match("mahler_reciprocal", b=2, m=2)["status"], "rejected")

    # 3. Exact rational values from infinite sums, with distinct equality notions.
    def test_mobius_polylog_and_telescoping_same_value(self):
        mobius = request("rewrite", rule="mobius_polylog", at="1/2", order=1, degree=48)
        telescope = request("rewrite", rule="telescoping", start=2)
        self.assertEqual(mobius["value"], telescope["value"])
        self.assertEqual(mobius["value"], Fraction(1, 2))
        self.assertEqual([row["coefficient"] for row in mobius["witness"]["coefficients"]], [1] + [0] * 47)
        self.assertTrue(mobius["chronological_prefixes_invariant"])
        proof = request("rewrite", rule="telescoping", start=2, require_formal=True)
        self.assertEqual(proof["status"], "rejected")
        self.assertTrue(proof["special_value_equality"])
        self.assertFalse(proof["chronological_prefixes_invariant"])

    def test_product_log_and_mobius_log_preserve_chronological_prefixes(self):
        binary = request("rewrite", rule="product_log", r=2)
        ternary = request("rewrite", rule="product_log", r=3)
        inverted = request("rewrite", rule="mobius_log", degree=8)
        coefficients = [Fraction(1, n) for n in range(1, 9)]
        self.assertEqual(binary["witness"]["chronological_coefficients"], coefficients)
        self.assertEqual(ternary["witness"]["chronological_coefficients"], coefficients)
        self.assertEqual([row["coefficient"] for row in inverted["witness"]["coefficients"]], coefficients)
        self.assertEqual(binary["barriers"], ["BA-10", "BA-37", "BA-52"])
        outside = request("rewrite", rule="product_log", r=3, at=1)
        self.assertTrue(outside["formal_series_equality"])
        self.assertEqual(outside["status"], "rejected")

    def test_rank_two_relation_and_exact_multiplicative_witness(self):
        relation = request("cancel", method="rank_two", coefficients={"6": 1, "3": -1, "2": -2})
        self.assertEqual(relation["witness"]["log2_multiple"], 1)
        self.assertEqual(relation["evidence"], "Finite certificate")
        same = request("rewrite", rule="log_relation", logs=[["63/64", 1], ["7/8", -1],
                                                            ["3/4", -2]], target=2)
        self.assertTrue(same["special_value_equality"])
        self.assertEqual(same["evidence"], "Finite certificate")
        self.assertEqual(same["witness"]["left_product"], 2)
        self.assertFalse(same["chronological_prefixes_invariant"])
        bad_rewrite = request("rewrite", rule="log_relation", logs=[["63/64", 1], ["3/4", -2]], target=2)
        self.assertEqual(bad_rewrite["status"], "rejected")
        self.assertEqual(bad_rewrite["evidence"], "Finite certificate")
        bad_cancel = request("cancel", method="log_relation", logs=[["63/64", 1], ["3/4", -2]], target=2)
        self.assertEqual(bad_cancel["status"], "rejected")
        bad_rank = request("cancel", method="rank_two", coefficients={"6": 1, "2": -2})
        self.assertEqual(bad_rank["status"], "rejected")
        self.assertEqual(bad_rank["evidence"], "Paper proof; External input (Zsigmondy–Bang)")
        self.assertEqual(request("cancel", method="mobius", order=3, degree=17)
                         ["witness"]["coefficients"][-1]["coefficient"], 0)

    def test_bbp_values_agree_and_formal_series_do_not(self):
        zero, kernel = [0] * 8, list(synthesis.BBP_ZERO)
        valid = request("rewrite", rule="bbp_slots", left=kernel, right=zero)
        invalid = request("rewrite", rule="bbp_slots", left=kernel, right=zero, require_formal=True)
        outside = request("rewrite", rule="bbp_slots", left=[1, 0, 0, 0, 0, 0, 0, 0], right=zero)
        self.assertEqual(valid["status"], "certified")
        self.assertTrue(invalid["special_value_equality"])
        self.assertFalse(invalid["formal_series_equality"])
        self.assertEqual(invalid["status"], "rejected")
        self.assertEqual(outside["status"], "rejected")
        self.assertEqual(outside["evidence"], "Paper proof; External input (Baker)")
        self.assertEqual(request("rewrite", rule="bbp_slots", order=2, left=kernel, right=zero)
                         ["status"], "rejected")

    def test_signed_lambert_disjoint_coefficients(self):
        for starred in (False, True):
            with self.subTest(squarefree=starred):
                result = request("rewrite", rule="disjoint_lambert", q=8, degree=20, squarefree=starred)
                combined = request("rewrite", rule="signed_lambert", q=2**20, degree=20, squarefree=starred)
                self.assertTrue(result["formal_series_equality"])
                self.assertTrue(result["special_value_equality"])
                self.assertEqual(combined["witness"], result["witness"])
                for row in result["witness"]["coefficients"]:
                    self.assertEqual(row["positive"] * row["negative"], 0)
                    self.assertEqual(row["positive"] - row["negative"], row["ordinary"] - row["twice_even"])
                    n = row["exponent"]
                    independently_signed = sum((-1)**(n // d - 1) for d in range(1, n + 1)
                                               if n % d == 0 and (not starred or
                                               all(d % (p*p) for p in range(2, d + 1))))
                    self.assertEqual(row["signed"], independently_signed)

    # 4. Determinism can follow from proved structure at either support density.
    def test_deterministic_arithmetic_families(self):
        for family, arguments in [("squarefree_indicator", {}), ("sparse_radix", {"coefficient": 7}),
                                  ("dense_gauge", {})]:
            with self.subTest(family=family):
                result = match(family, b=2, **arguments)
                self.assertIn("strong finite-state dimension zero", verdicts(result))
                self.assertNotIn("normality", verdicts(result))
        expanded = match("dense_gauge", b=2)
        self.assertEqual(expanded["witness"]["integer_offset"], 1)
        sparse_prefix = sum(Fraction(1, 2**n) for n in [2, 4, 8])
        dense_prefix = sum(Fraction(1 + (n in {2, 4, 8}), 2**n) for n in range(1, 9))
        self.assertEqual(dense_prefix, 1 + sparse_prefix - Fraction(1, 2**8))

    # 5. Finite and countable normality or determinism transfers differ.
    def test_cr07_nested_heads_have_separated_tails(self):
        for indices in (range(1, 3), range(1, 5), range(3, 5)):
            # 3-ray head indices are the ordered 3-free indices.
            pieces = [[m, 1] for m in indices if m % 3]
            self.assertIn("normality", verdicts(match("cyclotomic", b=2, p=3, components=pieces)))
        blocked = request("residual", method="packing", gamma=1, tails={"R2": "2/5", "R4": "2/5"})
        self.assertEqual(blocked["status"], "rejected")
        self.assertEqual(blocked["violating_pairs"], [["R2", "R4"]])
        compatible = request("residual", method="packing", gamma=1, tails={"R2": "1/2", "R4": "1/2"})
        self.assertEqual(compatible["status"], "necessary_condition_passed")
        strict = request("residual", method="packing", gamma=1, tails={"R2": "1/2", "R4": "1/2"},
                         strict=["R2", "R4"])
        self.assertEqual(strict["status"], "rejected")

    def test_countable_rational_terms_policy_refusal_and_entropy_bounds(self):
        claim = match("countable_sum")
        self.assertEqual(claim["status"], "unsupported")
        self.assertEqual(claim["rejected_templates"]["T-N-NORMAL-PLUS-KB"]["reason_kind"], "policy_refusal")
        self.assertIn("uniform tail",
                      claim["rejected_templates"]["T-N-NORMAL-PLUS-KB"]["hypothesis"])
        floor = request("residual", method="entropy", dim_y_lower=1, Dim_z_upper="1/100", width=3)
        self.assertEqual(floor["dimension_floor"], Fraction(99, 100))
        self.assertGreater(floor["word_frequency_floor"], 0)
        self.assertGreaterEqual(floor["limiting_word_law_tv_upper_bound"]**2, floor["pinsker_squared_bound"])
        self.assertEqual(floor["limsup_discrepancy_upper_bound"],
                         floor["limiting_word_law_tv_upper_bound"] + Fraction(2, 8))
        self.assertEqual(floor["status"], "conditional")
        ternary = request("residual", method="entropy", radix=3, dim_y_lower=1, Dim_z_upper="1/100", width=2)
        self.assertGreater(ternary["pinsker_squared_bound"], Fraction(1, 100) * Fraction(7, 10) / 2)
        self.assertEqual(ternary["limsup_discrepancy_upper_bound"],
                         ternary["limiting_word_law_tv_upper_bound"] + Fraction(2, 9))

    # 6. False matches are rejected and unsupported/policy-refused inputs are distinguished.
    def test_non_coprime_stoneham(self):
        bad = match("stoneham", b=2, c=4)
        self.assertEqual(bad["status"], "rejected")
        self.assertEqual(bad["rejected_templates"]["T-N-STONEHAM-POLY"]["reason_kind"], "hypothesis_failed")
        self.assertIn("gcd(2, 4) = 2", bad["rejected_templates"]["T-N-STONEHAM-POLY"]["hypothesis"])

    def test_same_stoneham_value_with_noncanonical_encoding_is_policy_refused(self):
        canonical = match("stoneham", b=2, c=3)
        for encoding in ("digit_oracle", "non_isolated"):
            bad = match("stoneham", b=2, c=3, encoding=encoding)
            self.assertIn("normality", verdicts(canonical))
            self.assertEqual(bad["status"], "unsupported")
            self.assertEqual(bad["applicable_theorems"], [])
            self.assertEqual(bad["rejected_templates"]["T-N-STONEHAM-POLY"]["reason_kind"], "policy_refusal")
            self.assertIn("independent of the target digits",
                          bad["rejected_templates"]["T-N-STONEHAM-POLY"]["hypothesis"])
        arbitrary = match("stoneham", b=2, c=3, hidden_digit_source="self")
        self.assertEqual(arbitrary["status"], "rejected")

    def test_selected_field_and_unbound_targets_are_distinguished(self):
        for target in ("K-LN2", "K-SQRT2"):
            result = match("cap_two", target=target)
            self.assertEqual(result["status"], "unsupported")
            self.assertEqual(result["rejected_templates"]["T-N-CAP-TWO"]["reason_kind"], "policy_refusal")
            self.assertIn("selection", result["rejected_templates"]["T-N-CAP-TWO"]["hypothesis"])
        fixed = match("stoneham", b=2, c=3, target="K-SQRT2")
        self.assertEqual(fixed["status"], "rejected")
        self.assertEqual(fixed["rejected_templates"]["T-N-STONEHAM-POLY"]["reason_kind"], "hypothesis_failed")
        self.assertIn("algebraic sqrt 2", fixed["rejected_templates"]["T-N-STONEHAM-POLY"]["hypothesis"])
        unbound = match("stoneham", b=2, c=3, target="K-LN2")
        self.assertEqual(unbound["status"], "unsupported")
        self.assertEqual(unbound["rejected_templates"]["T-N-STONEHAM-POLY"]["reason_kind"], "no_checker")

    # 7. Exact rationalizations and simultaneous, rather than coordinatewise, CRT.
    def test_taylor_dyadic_subset(self):
        result = request("group", family="ln2", indices=[3, 6, 12], select=[3, 12])
        row = result["groups"][0]
        self.assertEqual(row["value"], Fraction(683, 2**14))
        self.assertEqual((row["completion_delay"], row["bit_width"]), (9, 10))
        self.assertTrue(row["odd_denominator_preserved"])
        self.assertEqual(row["unfinished"]["value"], Fraction(1, 384))

    def test_selective_crt_retains_the_requested_depth(self):
        result = request("cancel", method="crt", terms=[[1, "1/45"], [2, "1/15"]],
                         retain={"5": 1}, select=[1, 2])
        self.assertEqual(result["status"], "rejected")  # 3^2 cannot cancel in 4/45
        valid = request("cancel", method="crt", terms=[[1, "1/45"], [2, "8/45"]],
                        retain={"5": 1}, required=[1])
        row = valid["witness"]["first_eligible_subset"]
        self.assertEqual(row["value"], Fraction(1, 5))
        self.assertEqual({c["prime"]: c["retained_depth"] for c in row["crt_coordinates"]}, {3: 0, 5: 1})
        wrong_depth = request("cancel", method="crt", terms=[[1, "1/45"], [2, "8/45"]],
                              retain={"5": 2}, select=[1, 2])
        self.assertEqual(wrong_depth["status"], "rejected")
        invalid = request("cancel", method="modular", moduli=[3, 5],
                          vectors=[[2, 1], [0, 4]], target=[2, 4])
        self.assertEqual(invalid["status"], "rejected")
        valid_mod = request("cancel", method="modular", moduli=[3, 5],
                            vectors=[[2, 1], [0, 3]], target=[2, 4])
        self.assertEqual(valid_mod["status"], "certified")

    def test_signed_ray_and_global_partition(self):
        ray = request("group", method="ray", odd=5, cutoff=80)
        self.assertTrue(ray["balance"])
        self.assertTrue(ray["odd_denominator_preserved"])
        self.assertTrue(all(not row["odd_primes"] for row in ray["groups"]))
        self.assertTrue(any(a < 0 for row in ray["groups"] for a in row["weights"]))
        result = request("partition", family="ln2", indices=[3, 6, 12, 14, 21, 24, 28])
        self.assertEqual(result["global"]["max_delay"], 21)
        self.assertEqual(result["greedy"]["max_delay"], 22)
        constrained = request("partition", family="ln2", indices=[3, 6, 12, 14, 21, 24, 28],
                              objective="cover", max_delay=20)
        self.assertEqual(constrained["status"], "rejected")

    def test_mass_partition_and_negative_weight(self):
        result = request("partition", family="ln2", indices=list(range(1, 25)), objective="mass")
        difference = result["greedy"]["unfinished_absolute_mass"] - result["global"]["unfinished_absolute_mass"]
        self.assertEqual(difference, Fraction(346795, 134217728))
        with self.assertRaisesRegex(ValueError, "strictly positive"):
            request("partition", terms=[[1, "1/3"], [2, "-1/3"]], mode="positive")
        signed = request("partition", terms=[[1, "1/3"], [2, "-1/3"]], mode="signed")
        self.assertEqual(signed["global"]["groups"][0]["value"], 0)

    # 8. Unfinished mass, prime poles, and factorial obstruction.
    def test_no_positive_factorial_group_with_late_index(self):
        for last in range(3, 8):
            for count in range(last + 1):
                for earlier in combinations(range(last), count):
                    proof = request("group", method="factorial",
                                    coefficients=[[i, 1] for i in (*earlier, last)])
                    self.assertEqual(proof["status"], "rejected")
                    self.assertTrue(proof["SY-15_applies"])
        with self.assertRaisesRegex(ValueError, r"all \+1 in positive mode"):
            request("group", method="factorial", mode="positive", coefficients=[[3, 2]])

    def test_signed_factorial_necessary_divisibility_is_not_sufficient(self):
        obstructed = request("group", method="factorial", mode="signed",
                             coefficients=[[5, -1], [6, 1]])
        self.assertEqual(obstructed["required_leading_divisor"], 3)
        self.assertFalse(obstructed["leading_divisibility"])
        self.assertEqual(obstructed["status"], "rejected")
        integral = request("group", method="factorial", mode="signed", coefficients=[[3, -3]])
        self.assertEqual(integral["group"]["value"], Fraction(-1, 2))
        self.assertEqual(integral["status"], "certified")
        insufficient = request("group", method="factorial", mode="signed", coefficients=[[4, 1]])
        self.assertTrue(insufficient["leading_divisibility"])
        self.assertEqual(insufficient["status"], "rejected")

    def test_literal_taylor_prefix_cannot_be_completed_inside_itself(self):
        for n in range(3, 15):
            result = request("partition", family="ln2", indices=list(range(1, n + 1)))
            self.assertEqual(result["status"], "rejected")
        prime = request("cancel", method="prime_local", family="ln2", indices=[1, 2, 3],
                        select=[1, 2, 3])
        pole = next(c for c in prime["witness"]["tested_subset"]["crt_coordinates"] if c["prime"] == 3)
        self.assertEqual(pole["deepest_indices_on_scale"], [3])
        self.assertEqual(pole["retained_depth"], 1)

    # 9. Moving cutoffs and windows.
    def test_finite_and_moving_discrepancy_budgets(self):
        # A cyclic binary de Bruijn word of order 4 gives near-uniform finite windows.
        y = Fraction(int("0000100110101111", 2), 2**16 - 1)
        rows = []
        for n in (128, 256, 512):
            j = n // 4
            head = y - Fraction((y * 2**j).__floor__(), 2**j)
            rows.append({"n": n, "y": head, "remainder": -head, "tail_bound": Fraction(1, 2**j),
                         "near_shifts": j - 6})
        samples = request("residual", method="discrepancy", samples=rows)["samples"]
        for sample in samples:
            self.assertEqual(sample["D_sum"], 1)
            self.assertEqual(sample["grouped_head_budget"], 1)
            self.assertLess(abs(sample["tail_cost"] - Fraction(3, 4)), Fraction(1, 8))
            self.assertGreater(sample["tail_cost"], Fraction(1, 2))
            self.assertLessEqual(sample["tail_cost"], sample["real_tail_cost_bound"])
        finite = request("residual", method="discrepancy", samples=[
            {"n": 13, "y": "2/7", "components": ["1/9", "1/3"], "cutoff": 1, "remainder": "-1/3"},
            {"n": 19, "y": "2/7", "components": ["1/9", "1/3"], "cutoff": 2, "remainder": "-1/3"},
        ])["samples"]
        self.assertEqual([row["cutoff"] for row in finite], [1, 2])
        self.assertEqual(finite[0]["tail_cost"], 0)
        for row in finite:
            self.assertLessEqual(row["D_sum"], row["termwise_budget"])
        shifted = request("residual", method="discrepancy", samples=[
            {"start": 4, "n": 16, "y": "1/7", "remainder": "1/64",
             "tail_bound": "1/64", "near_shifts": 2},
        ])["samples"][0]
        self.assertLessEqual(shifted["tail_cost"], shifted["real_tail_cost_bound"])
        self.assertGreater(shifted["real_tail_cost_bound"], Fraction(1, 32))

    def test_global_sparsity_does_not_bound_local_dictionary_cost(self):
        cluster = "0000100110101111" * 4
        remainder = Fraction(int(cluster, 2), 2**(4096 + len(cluster)))
        prefix = request("residual", method="window", remainder=remainder, n=4160, width=4, dictionary=[0])
        local = request("residual", method="window", remainder=remainder, start=4096, n=64,
                        width=4, dictionary=[0])
        self.assertLess(prefix["outside_dictionary_mass"], Fraction(1, 50))
        self.assertGreater(local["outside_dictionary_mass"], Fraction(9, 10))
        self.assertLess(local["uniform_tv"], Fraction(1, 16))
        sparse_win = request("residual", method="window", remainder=0, start=0, n=8, width=2, dictionary=[0])
        self.assertEqual(sparse_win["uniform_tv"], Fraction(3, 4))

    # 10. Removing off-radix poles changes the theorem and the value.
    def test_pole_removal_destroys_the_normal_template(self):
        self.assertIn("normality", verdicts(match("stoneham", b=2, c=3)))
        collapsed = match("stoneham_poles_removed", b=2, c=3)
        self.assertIn("K_b membership and nonnormality", verdicts(collapsed))
        self.assertNotIn("normality", verdicts(collapsed))
        self.assertIn("the factor c^j in each denominator was removed",
                      collapsed["rejected_templates"]["T-N-STONEHAM-POLY"]["hypothesis"])
        retained = match("localized", b=2, order=2, primes=[2, 3])
        no_pole = match("localized", b=2, order=2, primes=[2])
        self.assertIn("normality", verdicts(retained))
        self.assertIn("K_b membership and nonnormality", verdicts(no_pole))
        protected = match("protected_poles", b=2, target="K-LN2")
        self.assertEqual(protected["status"], "unsupported")
        self.assertEqual(protected["rejected_templates"]["T-N-LOCALIZED-LOG"]["reason_kind"], "policy_refusal")


class SynthesisInterfaceTests(unittest.TestCase):
    def test_graph_catalogue_and_shortest_open_route(self):
        catalogue = request("templates")["templates"]
        self.assertEqual(len(catalogue), 32)
        by_id = {row["id"]: row for row in catalogue}
        self.assertTrue(by_id["T-N-CAP-TWO"]["selection_only"])
        self.assertFalse(by_id["T-N-CAP-TWO"]["universal"])
        self.assertEqual(by_id["T-N-FIXED-WIDTH"]["required_radix"], "2")
        self.assertEqual(by_id["T-N-CYCLOTOMIC-FINITE"]["hypotheses"][0]["id"], "CR-01")
        route = request("explain", target="K-LN2", to="T-N-CYCLOTOMIC-FINITE")
        shortest = min(route["routes"], key=lambda row: len(row["edges"]))
        self.assertEqual(shortest["nodes"], ["K-LN2", "EA-01", "X-RAYS", "T-N-CYCLOTOMIC-FINITE"])
        self.assertEqual([row["id"] for row in shortest["missing_proof_obligations"]], ["H-OPEN-RAY-TAIL"])
        self.assertIn("BA-10", {row["barrier"]["id"] for row in route["blocking_barriers"]})
        narrower = request("explain", target="EA-01", to="T-N-LOCALIZED-LOG")
        self.assertEqual(narrower["routes"][0]["missing_proof_obligations"][0]["id"], "H-OPEN-LN2-COMPLEMENT")

    def test_cli_exact_json_and_malformed_inputs(self):
        script = Path(synthesis.__file__).with_name("research_tools.py")
        with TemporaryDirectory() as directory:
            path = Path(directory) / "input.json"
            command = [sys.executable, "-B", str(script), "synthesis", "rewrite", str(path)]
            path.write_text('{"rule":"mobius_polylog","at":"1/2"}', encoding="utf-8")
            output = subprocess.run(command, text=True, encoding="utf-8", capture_output=True, check=True)
            self.assertEqual(json.loads(output.stdout)["value"], "1/2")
            path.write_text('{"rule":"mobius_polylog","at":0.5}', encoding="utf-8")
            output = subprocess.run(command, text=True, encoding="utf-8", capture_output=True)
            self.assertEqual(output.returncode, 2)
            self.assertIn("non-integer JSON number", output.stderr)
            path.write_text('{"rule":"mobius_polylog","at":"1/2","at":"1/3"}', encoding="utf-8")
            output = subprocess.run(command, text=True, encoding="utf-8", capture_output=True)
            self.assertEqual(output.returncode, 2)
            self.assertIn("distinct keys", output.stderr)

    def test_proof_module_uses_no_float_literals_and_returns_exact_rationals(self):
        self.assertEqual(synthesis.audit_exact_sources()["status"], "verified")
        self.assertIsInstance(request("group", family="ln2", indices=[1, 2])
                              ["groups"][0]["value"], Fraction)


class Phase39MomentsTests(unittest.TestCase):
    def test_exact_minimum_support_with_extra_nodes(self):
        result = request("moments", nodes=["-1/2", "-3/4", "-7/8"], order=1, exact_order=True)
        self.assertEqual(result["status"], "verified")
        self.assertEqual(result["coefficients"], [3, -2, 0])
        self.assertEqual((result["minimum_support"], result["vanishing_order"]), (2, 1))
        self.assertEqual((result["prime_rank"], result["vandermonde_rank"], result["system_rank"]), (1, 1, 2))
        self.assertEqual(result["bands"]["prefixes"][:2], [0, Fraction(3, 16)])
        self.assertEqual(result["bands"]["alpha"], Fraction(1, 2))
        self.assertLess(result["bands"]["band_tail_bound"], Fraction(1, 32))

    def test_general_negative_target_and_odd_denominator_axes(self):
        negative = request("moments", nodes=["1/2"], coefficients=[-1], target={"2": 1, "3": -1})
        self.assertEqual(negative["status"], "verified")
        self.assertLess(negative["bands"]["target_log_enclosure"][1], 0)
        self.assertEqual(negative["bands"]["alpha"], 1)
        odd = request("moments", nodes=["1/7", "-1/7", "5/7", "-5/7"],
                      coefficients=[1, 1, -1, -1], order=1)
        self.assertEqual(odd["vanishing_order"], 1)
        self.assertEqual(odd["bands"]["alpha"], Fraction(1, 2))
        self.assertEqual(odd["bands"]["excluded_odd_node_primes"], [7])

    def test_zero_target_nontrivial_and_empty_series(self):
        result = request("moments", nodes=["1/4", "-1/2", "-3/8"],
                         coefficients=[1, 1, -1], target={})
        self.assertEqual(result["status"], "verified")
        self.assertIsNotNone(result["bands"]["nonzero_from"])
        self.assertEqual(result["bands"]["alpha"], 1)
        empty = request("moments", nodes=["1/4", "1/4"], coefficients=[1, -1], target={})
        self.assertTrue(empty["identically_zero_series"])
        self.assertEqual(empty["bands"]["alpha"], 0)

    def test_exact_order_requires_nonzero_next_moment(self):
        result = request("moments", nodes=["-1/2", "-3/4"], order=0, exact_order=True)
        self.assertEqual(result["minimum_support"], 1)
        self.assertEqual(result["vanishing_order"], 0)
        failure = request("moments", nodes=["-1/2", "-3/4"], coefficients=[3, -2],
                          order=0, exact_order=True)
        self.assertEqual(failure["status"], "rejected")
        self.assertTrue(failure["identity_verified"])
        self.assertFalse(failure["order_verified"])
        self.assertNotIn("bands", failure)

    def test_inconsistent_and_unchecked_systems(self):
        result = request("moments", nodes=["-1/2"], order=1)
        self.assertEqual(result["status"], "rejected")
        self.assertEqual((result["system_rank"], result["augmented_rank"]), (1, 2))
        wrong = request("moments", nodes=["-1/2"], coefficients=[1])
        self.assertFalse(wrong["identity_verified"])
        hard = request("moments", nodes=["-1/2"], coefficients=[-1], max_prefix=1)
        self.assertEqual(hard["status"], "unsupported")
        self.assertTrue(hard["identity_verified"])
        self.assertEqual(hard["bands"]["status"], "verified")
        self.assertFalse(hard["bands"]["tolerance_met"])
        slow = request("moments", nodes=["-15/16"], coefficients=["-1/4"], max_prefix=1)
        self.assertIsNone(slow["bands"]["alpha"])
        self.assertEqual(slow["bands"]["alpha_enclosure"], [Fraction(1, 2), Fraction(1)])
        with self.assertRaisesRegex(ValueError, "is not prime"):
            request("moments", nodes=["-1/2"], target={"4": 1})

    def test_wave_one_band_rates(self):
        for name, order in (("W1-E-Sol", 1), ("W1-EF-Sonnet-K1", 1),
                            ("W1-EF-Sonnet-K2", 2), ("W1-EF-Sonnet-K3", 3)):
            with self.subTest(name=name):
                nodes, coefficients = synthesis.LOG_PRESETS[name]
                row = request("moments", nodes=nodes, coefficients=coefficients, order=order, exact_order=True)
                self.assertEqual(row["status"], "verified")
                self.assertEqual(row["bands"]["zero_bands"], list(range(1, order + 1)))
                self.assertEqual(row["bands"]["alpha"], Fraction(1, order + 1))


class Phase39FrontierTests(unittest.TestCase):
    def test_native_cc01_clock_and_exact_pareto_dominance(self):
        result = request("frontier", representations=["Taylor", "CC-01"], N=4, odd_metric="ln_q")
        taylor, cc = result["rows"]
        self.assertEqual((taylor["prefix"], cc["prefix"]), (Fraction(131, 192), Fraction(11, 16)))
        self.assertEqual(taylor["quadruple"], [2, 2, 6, 2])
        self.assertEqual(cc["quadruple"], [1, 0, 7, 1])
        self.assertEqual(cc["cutoffs"], [2, 1])
        self.assertEqual(result["non_dominated"], ["CC-01"])
        self.assertEqual(taylor["dominated_by"], ["CC-01"])
        lo, hi = taylor["ln_q_enclosure"]
        self.assertTrue(Fraction(109, 100) < lo < hi < Fraction(11, 10))

    def test_presets_fit_budget_and_report_nonunit_obstruction(self):
        result = request("frontier", representations=list(synthesis.LOG_PRESETS),
                         N=32, mode="bit_budget", orbit_metric="support")
        self.assertEqual(result["status"], "verified")
        for row in result["rows"]:
            self.assertGreaterEqual(row["guaranteed_precision_bits"], 32)
            self.assertLessEqual(row["error_bound"], Fraction(1, 2**32))
            self.assertEqual(set(row["template_compatibility"]), {"LS-01", "ST-01", "CC-37", "CR-01"})
            if row["name"] not in {"Taylor", "CC-01"}:
                for verdict in row["template_compatibility"].values():
                    self.assertEqual(verdict["status"], "rejected")
                    self.assertTrue(all(abs(x.numerator) != 1 for x in verdict["obstructing_nodes"]))

    def test_ties_and_false_ln2_identities(self):
        equal = {"name": "Same", "nodes": ["-1/2", "3/4"], "coefficients": [-1, 0]}
        wrong = {"name": "Wrong", "nodes": ["-1/2"], "coefficients": [1]}
        result = request("frontier", representations=["Taylor", equal, wrong], N=8)
        self.assertEqual(result["status"], "rejected")
        self.assertEqual(result["non_dominated"], ["Taylor", "Same"])
        self.assertEqual(result["dominated"], [])
        self.assertNotIn("quadruple", result["rows"][2])
        self.assertEqual(result["rows"][1]["template_compatibility"]["CR-01"]["reason_kind"], "no_checker")

    def test_order_period_minimal_and_shift_does_not_change_it(self):
        result = request("frontier", representations=["Taylor"], N=17, shift=0)["rows"][0]
        q, order = result["odd_denominator"], result["period_or_support"]
        self.assertGreater(q, 1)
        self.assertEqual(pow(2, order, q), 1)
        self.assertTrue(all(pow(2, k, q) != 1 for k in range(1, order)))
        shifted = request("frontier", representations=["Taylor"], N=17, shift=17)["rows"][0]
        self.assertEqual(shifted["period_or_support"], order)
        self.assertEqual(shifted["shifted_2adic_depth"], 3)

    def test_budget_exhaustion_does_not_create_frontier_row(self):
        slow = {"name": "Slow", "nodes": ["-255/256"], "coefficients": ["-1/8"]}
        result = request("frontier", representations=[slow], N=256, mode="bit_budget")
        self.assertEqual(result["status"], "unsupported")
        self.assertEqual(result["non_dominated"], [])


class Phase39ProtectTests(unittest.TestCase):
    def test_q_valuations_can_be_positive_and_use_numerator_primes(self):
        result = request("protect", p=3, b=2, components=[[1, 5], [2, 50]])
        self.assertEqual(result["unique_minimum"]["witness"], [5, 1, 1])
        self.assertEqual(result["unique_minimum"]["candidate_primes"], [5])
        self.assertEqual(result["status"], "established")
        self.assertTrue(result["cyclotomic"]["nonresonant"])

    def test_head_block_and_q_dividing_radix(self):
        result = request("protect", p=3, b=2, block=[0, 8])
        self.assertEqual(result["unique_minimum"]["witness"], [2, 8, -3])
        self.assertEqual([m for m, _ in result["components"]], [1, 2, 4, 5, 7, 8])
        self.assertEqual(result["classification"], "normal")

    def test_excluded_p_and_resonance(self):
        rows = [[1, 1], [2, "2/3"]]
        unchecked = request("protect", p=3, b=2, components=rows, cyclotomic=False)
        self.assertEqual(unchecked["unique_minimum"]["status"], "rejected")
        self.assertEqual(unchecked["status"], "unsupported")
        self.assertIsNone(unchecked["classification"])
        checked = request("protect", p=3, b=2, components=rows)
        self.assertEqual(checked["classification"], "nonnormal")
        self.assertEqual(checked["cyclotomic"]["resonant_cells"], [3, 4, 5])
        fallback = request("protect", p=3, b=10, components=[[1, 1], [2, 2]])
        self.assertEqual(fallback["classification"], "normal")
        self.assertEqual(fallback["unique_minimum"]["status"], "rejected")

    def test_invalid_or_unbound_targets(self):
        self.assertEqual(request("protect", p=3, b=6, block=[0, 2])["status"], "rejected")
        self.assertEqual(request("protect", p=2, b=3, block=[0, 2])["status"], "rejected")
        fixed = request("protect", p=3, b=2, block=[0, 12], target="K-LN2")
        self.assertEqual(fixed["status"], "unsupported")
        self.assertEqual(fixed["reason_kind"], "policy_refusal")
        self.assertNotIn("classification", fixed)
        with self.assertRaisesRegex(ValueError, "distinct"):
            request("protect", p=3, b=2, components=[[1, 1], [1, -1]])

    def test_selective_crt_anchors_original_terms_and_retains_depth(self):
        result = request("protect", p=3, b=2, ray={"seed": 5})
        self.assertEqual(result["levels"], (0, 2))
        self.assertEqual(result["indices"], [5, 45])
        self.assertEqual(result["value"], Fraction(1, 5 * 2**5) + Fraction(1, 45 * 2**45))
        self.assertEqual(result["retained_depth"], 2)
        self.assertEqual(result["value"].denominator, 9 * 2**45)
        multi = request("protect", p=3, b=2, ray={"seed": 5, "weight": "1/7", "residues": {"7": 6}})
        self.assertEqual((multi["modulus"], multi["target_residue"]), (35, 20))
        self.assertEqual(multi["value"].denominator, 7 * 9 * 2**45)
        singleton = request("protect", p=3, b=2, ray={"seed": 1})
        self.assertEqual(singleton["levels"], (0,))
        self.assertEqual(singleton["value"], Fraction(1, 2))


class Phase39CarryTests(unittest.TestCase):
    def test_cylinder_dual_certifies_primal_optimum(self):
        result = request("carry_dual", width=2, cylinders=[[[3, 0], "1/3"], [[5, 1], "1/4"]])
        dual = result["dual"]
        self.assertEqual(dual["lower_carry_mean"], Fraction(5, 6))
        self.assertEqual(dual["primal_objective"], dual["dual_objective"])
        self.assertEqual(dual["normalization_multiplier"], 0)
        self.assertEqual(dual["cylinders"][0]["primal_mass"], Fraction(5, 12))
        self.assertTrue(all(row["dual_y"] == row["cost"] for row in dual["cylinders"]))

    def test_iid_pmf_and_infeasible_cylinders(self):
        result = request("carry_dual", width=2, pmf=[[0, "1/2"], [3, "1/2"]])
        self.assertEqual(result["dual"]["lower_carry_mean"], Fraction(3, 4))
        bad = request("carry_dual", width=1, cylinders=[[[2], "2/3"], [[3], "2/3"]])
        self.assertEqual(bad["status"], "rejected")
        self.assertNotIn("lower_carry_mean", bad["dual"])
        with self.assertRaisesRegex(ValueError, "distinct"):
            request("carry_dual", width=1, cylinders=[[[2], "1/4"], [[2], "1/4"]])

    def test_carry_recovery_including_threshold_and_multiunit_carry(self):
        for window in product(range(3), repeat=3):
            raw = sum(a * b for a, b in zip(window, (4, 2, 1)))
            for incoming in (0, 1, 7, 8, 23):
                recovery = request("carry_dual", recovery={"arrivals": window, "incoming": incoming})["recovery"]
                carry, digits = divmod(raw + incoming, 8)
                self.assertEqual((recovery["carry"], recovery["D_W"]), (carry, digits))
                self.assertEqual(recovery["recovery"], carry - raw // 8)

    def test_weighted_floors_and_cyclic_inequality(self):
        for width, expected in ((5, Fraction(19, 64)), (6, Fraction(49, 160)), (7, Fraction(119, 384))):
            result = request("carry_dual", weights=[1, 1] + [2] * (width - 2))
            self.assertEqual(result["naf"]["kappa"], expected)
        scaled = request("carry_dual", weights=["1/3", "1/3", "2/3", "2/3", "2/3"])
        self.assertEqual(scaled["naf"]["kappa"], Fraction(19, 64))
        self.assertEqual(request("carry_dual", weights=[3, 1])["naf"]["status"], "rejected")


class Phase39EntropyTests(unittest.TestCase):
    def test_hall_detects_local_deficit_despite_full_total(self):
        matrix = [[1, -1, 0, 0], [0, 0, 1, -1], [2, -2, 0, 0]]
        result = request("entropy_rank", matrix=matrix, dimensions=[1, 1, 0, 0])
        self.assertEqual(result["rank"], 2)
        self.assertEqual(result["carry_budget"], 16)
        self.assertEqual(result["independent_row_carry_budget"], 4)
        self.assertEqual(result["status"], "rejected")
        self.assertEqual(result["violation"]["V"], (2, 3))
        self.assertEqual(result["violation"]["slack"], -1)

    def test_greedy_exact_weight_and_all_hall_subsets(self):
        result = request("entropy_rank", matrix=[[1, -1, 0, 0], [0, 0, 1, -1]],
                         dimensions=["1/2"] * 4, weights=["2/3", "2/3", 1, "7/8"])
        self.assertEqual(result["status"], "verified")
        self.assertEqual(len(result["hall"]), 16)
        self.assertEqual(result["greedy"]["basis"], [0, 3])
        self.assertEqual(result["greedy"]["minimum_weight"], Fraction(37, 24))
        self.assertEqual(result["greedy"]["weighted_dimensions"], Fraction(77, 48))

    def test_zero_rows_and_bad_matrix_hypotheses(self):
        zero = request("entropy_rank", matrix=[[0, 0]], dimensions=[0, 0], weights=[0, 0])
        self.assertEqual(zero["rank"], 0)
        self.assertEqual(zero["carry_budget"], 0)
        self.assertEqual(zero["independent_row_carry_budget"], 1)
        self.assertEqual(zero["greedy"]["basis"], [])
        self.assertEqual(request("entropy_rank", matrix=[[1, 1]])["status"], "rejected")
        with self.assertRaisesRegex(ValueError, "nonnegative"):
            request("entropy_rank", matrix=[[1, -1]], weights=[-1, 0])


class Phase39InterfaceTests(unittest.TestCase):
    def test_cli_dispatches_all_five_actions_with_exact_json(self):
        cases = {
            "moments": ({"nodes": ["-1/2"], "coefficients": [-1]}, "verified"),
            "frontier": ({"N": 4, "representations": ["CC-01"]}, "verified"),
            "protect": ({"b": 2, "p": 3, "block": [0, 2]}, "established"),
            "carry_dual": ({"width": 1, "cylinders": [[[2], "1/3"]]}, "verified"),
            "entropy_rank": ({"matrix": [[1, -1]], "dimensions": [0, 0]}, "rejected"),
        }
        script = Path(synthesis.__file__).with_name("research_tools.py")
        with TemporaryDirectory() as directory:
            path = Path(directory) / "case.json"
            for action, (spec, status) in cases.items():
                with self.subTest(action=action):
                    command = [sys.executable, "-B", str(script), "synthesis", action, str(path)]
                    path.write_text(json.dumps(spec), encoding="utf-8")
                    output = subprocess.run(command, text=True, encoding="utf-8", capture_output=True, check=True)
                    result = json.loads(output.stdout)
                    self.assertEqual((result["operation"], result["status"]), (action, status))
                    if action == "carry_dual":
                        self.assertEqual(result["dual"]["lower_carry_mean"], "1/3")
                    path.write_text('{"nested":[0.5]}', encoding="utf-8")
                    bad = subprocess.run(command, text=True, encoding="utf-8", capture_output=True)
                    self.assertEqual(bad.returncode, 2)
                    self.assertIn("non-integer JSON number", bad.stderr)

    def test_moments_flags_exceptional_node_primes_and_interior_zero_bands(self):
        # R4-Sonnet U-M1: atanh(1/3) in base 2 has non-radix prime 3 -> full odd rate not established
        atanh_third = request("moments", nodes=["1/3", "-1/3"], coefficients=[1, -1])
        self.assertEqual(atanh_third["status"], "verified")
        bands = atanh_third["bands"]
        self.assertEqual(bands["excluded_odd_node_primes"], [3])
        self.assertEqual(bands["good_prime_rate"], Fraction(1))
        self.assertFalse(bands["full_odd_rate_established"])
        self.assertIsNone(bands["full_odd_rate"])
        self.assertEqual(bands["full_odd_rate_reason"], "exceptional_primes")

        # Dyadic identity establishes full odd rate
        dyadic = request("moments", nodes=["-1/2"], coefficients=[-1])
        self.assertTrue(dyadic["bands"]["full_odd_rate_established"])
        self.assertEqual(dyadic["bands"]["full_odd_rate"], Fraction(1))
        self.assertIsNone(dyadic["bands"]["full_odd_rate_reason"])

        # R4-Sonnet U-m4: interior zero band strictly between vanishing order and K0
        interior = request("moments", nodes=["-2/5", "-1/10", "1/2"], coefficients=[1, -1, 1], target={})
        self.assertEqual(interior["status"], "verified")
        self.assertEqual(interior["bands"]["zero_bands"], [2])
        self.assertEqual(interior["bands"]["good_prime_rate"], Fraction(5, 6))


class Phase40MulticutoffTests(unittest.TestCase):
    def test_four_node_precision_and_full_odd_rate(self):
        row = request("multicutoff", preset="Astra", N=1, shift=96)
        self.assertEqual(row["status"], "proven_exact_identity")
        self.assertEqual(row["rho"], 15)
        self.assertTrue(row["full_odd_rate_established"])
        self.assertEqual(row["precision_bits"], [102, 102])
        self.assertTrue(row["actual_precision_slope_established"])
        self.assertGreater(row["precision_slope_bits"][0], 96)
        self.assertLess(row["full_odd_rate_nats_per_bit"][1], Fraction(5, 32))
        self.assertLess(row["precision_shifted_depth_per_bit_upper"], Fraction(3, 4))
        self.assertEqual((row["coefficient_height"], row["radix_prime_depth_slopes_upper"]), (41, {2: 168}))
        self.assertEqual((row["odd_denominator"], row["shifted_radix_depth"], row["shifted_numerator_bits"]),
                         (9009, 72, 181))

    def test_zero_depth_frontier_and_breakpoint_ties(self):
        row = request("multicutoff", preset="CC-01", N=12, shift=12)
        self.assertEqual(row["full_odd_rate_nats_per_bit"], [Fraction(1, 2)] * 2)
        self.assertEqual(row["precision_slope_bits"], [1, 1])
        self.assertTrue(row["actual_precision_slope_established"])
        self.assertEqual(row["precision_shifted_depth_slope_upper"], 0)
        self.assertEqual(row["cells"][0]["hi"], Fraction(1, 2))
        row = request("multicutoff", nodes=["-1/4", "1/8", "-3/4", "-3/4"],
                      coefficients=[-2, 1, 1, -1], slopes=["1/2", "1/3", "1/2", "1/3"])
        self.assertIn(Fraction(1, 6), [cell["hi"] for cell in row["cells"]])
        for cell in row["cells"]:
            counts = [s // cell["hi"] for _, _, s in row["rows"]]
            self.assertEqual(cell["cutoffs"], counts)
            direct = sum(a * sum(Fraction((-1)**(j - 1) * x**j, j) for j in range(1, m + 1))
                         for (x, a, _), m in zip(row["rows"], counts))
            self.assertEqual(cell["value"], direct)
        self.assertEqual(row["rho"], row["terminal_nonzero_through"] + sum(
            row["hi"] - row["lo"] for row in row["cells"] if row["value"]))

    def test_prime_band_values_match_the_actual_prefix_modulo_good_primes(self):
        n = 24
        row = request("multicutoff", preset="Astra", N=n)
        for p in (241, 251, 257, 277, 311, 337, 347, 359):
            t = Fraction(p, n)
            cell = next(cell for cell in row["cells"] if cell["lo"] < t <= cell["hi"])
            self.assertEqual(synthesis.fraction_mod(p * row["prefix"], p),
                             synthesis.fraction_mod(cell["value"], p))

    def test_exceptional_primes_depend_on_support_and_radix(self):
        params = dict(nodes=["1/2", "1/3"], coefficients=[1, 1], slopes=[1, 1], N=8)
        odd = request("multicutoff", **params)
        self.assertIn(3, odd["exceptional_node_primes"])
        self.assertFalse(odd["full_odd_rate_established"])
        self.assertIsNone(odd["full_odd_rate"])
        ternary = request("multicutoff", **params, b=3)
        self.assertEqual(ternary["exceptional_node_primes"], [2])
        self.assertTrue(ternary["full_odd_rate_established"])
        self.assertFalse(ternary["full_off_radix_rate_established"])
        coeff = request("multicutoff", nodes=["-1/2", "1/2", "-1/4"],
                        coefficients=["-2/3", "1/3", "-1/3"], slopes=[1, 1, "1/2"])
        self.assertEqual(coeff["exceptional_coefficient_primes"], [3])
        self.assertTrue(coeff["full_odd_rate_established"])

    def test_wrong_identity_budget_and_different_schedules(self):
        wrong = request("multicutoff", nodes=["-1/2"], coefficients=[1], slopes=[1])
        self.assertEqual(wrong["status"], "proven_mathematical_rejection")
        self.assertNotIn("rho", wrong)
        capped = request("multicutoff", preset="Astra", max_cutoff=1)
        self.assertEqual(capped["status"], "incomplete_search")
        self.assertNotIn("rho", capped)
        row = request("multicutoff", nodes=["-1/2", "-1/2"], coefficients=[1, -2], slopes=[1, 2])
        self.assertEqual(row["cutoffs"], [1, 2])
        self.assertEqual(row["prefix"], Fraction(3, 4))
        with self.assertRaises(ValueError):
            request("multicutoff", preset="CC-01", slopes=[True, 1])


class Phase40WeightConeTests(unittest.TestCase):
    def test_astra_signed_floor_and_lambert_margin(self):
        row = request("weight_cone", mode="astra_eplus8")
        self.assertEqual(row["profile"], [0, 2, 1, 3, 2, 4, 3, 2, 1, 3, 2, 4, 3, 2, 1, 0])
        self.assertEqual(row["uniform_floor"], Fraction(33, 16))
        self.assertEqual(row["total_variation_lower"], Fraction(18053127520463640709457, 2000000000000000000000000))

    def test_symmetric_base16_obstruction_and_optimizer(self):
        row = request("weight_cone", mode="symmetric_eplus8")
        self.assertEqual(row["status"], "proven_mathematical_rejection")
        self.assertEqual((row["chambers"], row["rays"]), (11, 24))
        self.assertEqual(row["possible_maximizers"], [(1, 1, 2, 2)])
        lo, hi = row["optimum_enclosure"]
        self.assertLessEqual(Fraction("-0.004126328"), lo)
        self.assertLessEqual(lo, hi)
        self.assertLessEqual(hi, Fraction("-0.003926225"))

    def test_two_state_dp_against_exhaustive_carry_paths(self):
        plus = [Fraction(3, 2), Fraction(3, 4), 1]
        minus = [1, Fraction(3, 2), 2]
        h = Fraction(-2, 3)
        result = request("weight_cone", p_plus=plus, p_minus=minus, potential=h)
        for word, cost in enumerate(result["profile"]):
            paths = []
            for state in product((0, 1), repeat=4):
                digits = [((word >> i) & 1) + state[i] - 2 * state[i + 1] for i in range(3)]
                if max(map(abs, digits)) <= 1:
                    paths.append(sum(plus[i] if d == 1 else minus[i] if d == -1 else 0 for i, d in enumerate(digits))
                                 + h * (state[-1] - state[0]))
            self.assertEqual(cost, min(paths))

    def test_asymmetric_padding_can_improve_the_source_minimum(self):
        args = {"p_plus": [2, 4, 8, 16], "p_minus": ["1/8"] * 4, "marks": [[7, 1]]}
        short = request("weight_cone", **args, padding=1)
        exact = request("weight_cone", **args)
        self.assertEqual(exact["source_cost"][0], exact["source_cost"][1])
        self.assertLess(exact["source_cost"][1], short["source_cost"][1])
        self.assertEqual(exact["source_cost"][0], short["source_cost"][0])

    def test_bounded_symmetric_and_asymmetric_search_exhausts_grid(self):
        args = dict(grid=[1, 2], width=2, potentials=[-1, 0, 1], marks=[[1, "1/2"], [-3, "1/4"]])
        for symmetric, count in ((True, 12), (False, 48)):
            row = request("weight_cone", mode="bounded", symmetric=symmetric, **args)
            self.assertEqual(row["evaluated"], count)
            self.assertEqual(row["true_optimum_enclosure"], [row["optimum"]] * 2)
            candidates = [request("weight_cone", p_plus=p, p_minus=m, potential=h, marks=args["marks"])
                          for p, m, h in product(product(args["grid"], repeat=2),
                                                product(args["grid"], repeat=2), args["potentials"])
                          if not symmetric or p == m]
            self.assertEqual(row["optimum"], max(r["margin"][0] for r in candidates))

    def test_invalid_prices_masses_and_budget(self):
        self.assertEqual(request("weight_cone", p_plus=[1, 3])["status"], "proven_mathematical_rejection")
        self.assertEqual(request("weight_cone", mode="bounded", width=10, grid=[1, 2, 3])["status"],
                         "incomplete_search")
        with self.assertRaises(ValueError):
            request("weight_cone", p_plus=[1], marks=[[1, 1], [-1, 1]])


class Phase40ResetTests(unittest.TestCase):
    def test_defect_phase_propagation_and_composite_radix(self):
        row = request("reset_check", b=12, packets=[{"length": 1, "sum": "1/90"},
                                                    {"length": 1, "sum": 0, "expected_phase": "2/15"},
                                                    {"length": 1, "sum": "2/5", "expected_phase": 0}])
        first, second, third = row["packets"]
        self.assertEqual(first["defect"], {"kind": "mixed", "radix_delay": 2, "coprime_denominator": 5})
        self.assertFalse(second["inherited_radix_part_forgotten"])
        self.assertTrue(third["inherited_radix_part_forgotten"])
        self.assertTrue(third["inherited_coprime_part_persists"])
        self.assertEqual(third["inherited_phase"], Fraction(3, 5))
        self.assertEqual(third["phase"], 0)
        self.assertTrue(third["expected_phase_matches"])

    def test_negative_packet_floor_and_dyadic_forgetting(self):
        row = request("reset_check", packets=[{"length": 2, "terms": [[1, "-1/4"], [2, "1/3"]]},
                                             {"length": 1, "sum": "1/8"}, {"length": 3, "sum": 0}])
        first = row["packets"][0]
        self.assertEqual((first["sum"], first["N"], first["delta"]),
                         (Fraction(-1, 6), -1, Fraction(5, 6)))
        pure = request("reset_check", packets=[{"length": 1, "sum": "1/8"}, {"length": 3, "sum": 0}])
        self.assertEqual(pure["packets"][1]["phase"], 0)
        self.assertTrue(pure["packets"][1]["inherited_radix_part_forgotten"])
        self.assertEqual(request("reset_check", packets=[{"length": 1, "sum": "1/3"}], require_exact=True)
                         ["status"], "proven_mathematical_rejection")

    def test_cyclotomic_dimension_and_exact_packet_replay(self):
        row = request("reset_check", mode="cyclotomic", b=2, p=3, components=[[1, 1], [2, 2]], u=2, levels=4)
        self.assertEqual(row["status"], "valid_finite_certificate")
        self.assertTrue(row["cyclotomic_divides"])
        self.assertEqual(row["dimension_upper_bounds"], {"Dim_FS": Fraction(3, 4), "dim_FS": Fraction(1, 2)})
        self.assertEqual(row["denominator_bound_divisor"], 1)
        for k, packet in enumerate(row["packets"], 1):
            power = 3**k
            self.assertEqual(packet["sum"], Fraction(2**power + 1, power))
            self.assertEqual(packet["delta"], 0)

    def test_nonresonant_signed_and_invalid_hypotheses(self):
        args = {"mode": "cyclotomic", "p": 3}
        failed = request("reset_check", **args, components=[[1, 1], [2, 1]])
        self.assertEqual(failed["status"], "proven_mathematical_rejection")
        self.assertNotIn("dimension_upper_bounds", failed)
        signed = request("reset_check", **args, components=[[1, -1], [2, -2]])
        self.assertTrue(signed["cyclotomic_divides"])
        self.assertEqual(signed["status"], "missing_theorem_hypothesis")
        self.assertNotIn("dimension_upper_bounds", signed)
        self.assertEqual(request("reset_check", **args, b=6, components=[[1, 1]])["status"],
                         "missing_theorem_hypothesis")
        with self.assertRaises(ValueError):
            request("reset_check", packets=[{"length": 1, "terms": [[1, 2], [1, -2]]}])

    def test_cyclotomic_bounded_defect_need_not_be_integral(self):
        row = request("reset_check", mode="cyclotomic", p=3, components=[[20, 1], [28, 1], [35, 1]],
                      u=84, levels=2)
        self.assertEqual(row["denominator_bound_divisor"], 140)
        self.assertEqual(row["dimension_upper_bounds"], {"Dim_FS": Fraction(7, 8), "dim_FS": Fraction(7, 10)})
        self.assertTrue(any(p["delta"] for p in row["packets"]))
        self.assertTrue(all(140 % p["sum"].denominator == 0 for p in row["packets"]))


class Phase40PartitionTests(unittest.TestCase):
    def check_group(self, group):
        scale = group["X"]
        value = sum(Fraction(1, n * 2**n) for n in group["indices"])
        self.assertEqual(value, group["sum"])
        self.assertEqual(value.denominator.bit_count(), 1)
        self.assertTrue(all(scale**2 < m <= 4 * scale**2 for m in group["helpers"]))
        offered = [m for step in group["descent"] for m in step["offered"]]
        self.assertEqual(len(offered), len(set(offered)))
        for step in group["descent"]:
            p, q = step["p"], step["power"]
            self.assertTrue(all(m % q == 0 and m % (p * q) for m in step["offered"]))
            residue = sum(pow((m // q) * pow(2, m, p), -1, p) for m in step["chosen"]) % p
            self.assertEqual(residue, step["target"])
            self.assertLess(step["after_depth"], synthesis.depth(q, p))

    def test_dyadic_completion_arbitrary_subsets_and_deadline(self):
        for indices in ([], [1], [9, 11, 12], list(range(1, 13))):
            row = request("partition_plan", X=12, indices=indices)
            self.assertEqual(row["group"]["anchors"], indices)
            self.check_group(row["group"])
        result = request("partition_plan", N=17)
        seen = set()
        for group in result["groups"]:
            self.check_group(group)
            self.assertFalse(seen.intersection(group["indices"]))
            seen.update(group["indices"])
        self.assertTrue(set(range(1, 18)) <= seen)
        self.assertLessEqual(result["M_N"], 16 * 17**2)
        with self.assertRaises(ValueError):
            request("partition_plan", X=12, indices=[9, 9])

    def test_window_defect_and_weighted_witness(self):
        row = request("partition_plan", mode="window", p=3, block=[4, 7])
        self.assertFalse(row["two_is_witness"])
        self.assertEqual(row["retained"], [5, 7])
        self.assertEqual(row["witnesses"], [[5, 5, 1], [7, 7, 1]])
        self.assertTrue(request("partition_plan", mode="window", p=3, block=[4, 6])["two_is_witness"])
        empty = request("partition_plan", mode="window", block=[2, 3], p=3)
        self.assertEqual(empty["status"], "missing_theorem_hypothesis")
        self.assertEqual(empty["reason"], "block empty after deletion")
        self.assertEqual(request("partition_plan", mode="window", block=[1, 9], filter="coprime10")
                         ["retained"], [3, 7, 9])
        head = request("partition_plan", mode="weighted_head", b=3, p=5, K=15)
        self.assertEqual(head["unique_minimum"]["witness"], [3, 9, -2])
        self.assertEqual(request("partition_plan", mode="weighted_head", p=5, K=4)["status"],
                         "missing_theorem_hypothesis")

    def test_singleton_windows_require_positive_exponents_for_denominator_witnesses(self):
        row = request("partition_plan", mode="window", block=[0, 1], p=3)
        self.assertTrue(row["two_is_witness"])
        self.assertEqual(row["witnesses"], [])
        self.assertEqual(row["status"], "missing_theorem_hypothesis")
        self.assertIn("unique positive maximal exponent", row["reason"])
        row = request("partition_plan", mode="window", block=[6, 7], filter="coprime10")
        self.assertEqual(row["witnesses"], [[7, 7, 1]])
        self.assertEqual(row["status"], "valid_finite_certificate")

    def test_selective_gf215_protected_prime_group(self):
        report = request("partition_plan", mode="protected_rows", anchors=[14])
        group, = report["groups"]
        self.assertIn(14, group["indices"])
        self.assertIn(group["marker"], group["indices"])
        self.assertEqual(len(set(group["indices"])), len(group["indices"]))
        self.assertEqual(synthesis.coprime_part(group["sum"].denominator, 2), 15**group["depth_3_and_5"])
        capped = request("partition_plan", mode="protected_rows", anchors=[14], max_index=20)
        self.assertEqual(capped["status"], "incomplete_search")
        self.assertEqual(capped["source"], report["source"])
        self.assertNotIn("groups", capped)


class Phase40MultiPrimeTests(unittest.TestCase):
    def test_actual_log_flow_relations_keep_unknowns_open(self):
        result = request("multi_prime", primes=[3, 5, 7], log_terms=1,
                         relations=[[0, 0, 0], [1, -1, 0], [1, 1, 1], [1, 1, -3]])
        exact, prime_fact, separated, unresolved = result["relations"]
        self.assertTrue(exact["annihilates"])
        self.assertFalse(prime_fact["annihilates"])
        self.assertFalse(separated["annihilates"])
        self.assertIsNone(unresolved["annihilates"])
        self.assertEqual(unresolved["status"], "missing_theorem_hypothesis")
        self.assertIsNone(result["declared_phase_torus_dimension"])
        self.assertEqual(request("multi_prime", primes=[3, 5])["declared_phase_torus_dimension"], 2)

    def test_sparse_cells_and_exact_simultaneous_cut_phases(self):
        report = request("multi_prime", resonance=[{"p": 3, "seeds": [[10, 1], [14, -1]]},
                                                   {"p": 5, "seeds": [[28, 1], [32, -1]]}], cuts=[9, 10, 14])
        p3, p5 = report["resonance"]
        self.assertEqual(p3["cells"][1], {"lo": Fraction(10, 9), "hi": Fraction(14, 9),
                                          "value": -18, "resonant": False})
        self.assertTrue(p5["has_resonant_cell"])
        self.assertEqual([row["simultaneous_resonance"] for row in report["cut_samples"]], [True, False, True])
        singleton = request("multi_prime", resonance=[{"p": 3, "seeds": [[2, 1]]}])
        self.assertTrue(singleton["simultaneous_resonance_excluded"])
        with self.assertRaises(ValueError):
            request("multi_prime", resonance=[{"p": 3, "seeds": [[6, 1]]}])

    def test_rank_and_dense_thresholds(self):
        report = request("multi_prime", ray_families=[{"p": 3, "sums": [[[1, 1]], [[2, 2]]]},
                                                     {"p": 5, "sums": [[[1, 1]], [[2, 1]]]}],
                         dense=[{"p": 3, "K": 12}, {"p": 5, "K": 241}])
        bad, good = report["ray_ranks"]
        self.assertEqual((bad["phi_d"], bad["minimum_rank"]), (1, 1))
        self.assertEqual(bad["dependency"], {"u": 2, "integer_coefficients": [1, 1]})
        self.assertTrue(good["full_rank"])
        self.assertEqual(good["minimum_rank"], 2)
        self.assertEqual([r["threshold"] for r in report["dense_thresholds"]], [13, 241])
        self.assertEqual([r["fills_convex_hull"] for r in report["dense_thresholds"]], [False, True])
        self.assertEqual(request("multi_prime", b=3, dense=[{"p": 2, "K": 10}])
                         ["dense_thresholds"][0]["threshold"], 10)

    def test_batch_status_covers_each_dense_and_resonance_condition(self):
        rejected = "proven_mathematical_rejection"
        dense = request("multi_prime", dense=[{"p": 3, "K": 12}])
        self.assertEqual(dense["status"], rejected)
        self.assertEqual(dense["dense_thresholds"][0]["status"], rejected)
        axis = request("multi_prime", resonance=[{"p": 3, "seeds": [[2, 1]]}])
        self.assertEqual(axis["status"], rejected)
        self.assertEqual(axis["resonance"][0]["status"], rejected)
        cut = request("multi_prime", resonance=[{"p": 3, "seeds": [[10, 1], [14, -1]]}], cuts=[10])
        self.assertEqual(cut["status"], rejected)
        self.assertEqual(cut["cut_samples"][0]["status"], rejected)
        self.assertTrue(cut["resonance"][0]["has_resonant_cell"])

    def test_hall_prunes_local_deficit_and_refuses_named_binding(self):
        matrix = [[1, -1, 0, 0], [0, 0, 1, -1]]
        rows = request("multi_prime", hall=[{"name": "local", "matrix": matrix, "dimensions": [1, 1, 0, 0]},
                                             {"name": "pass", "matrix": matrix, "dimensions": ["1/2"] * 4,
                                              "weights": ["2/3", "2/3", 1, "7/8"]},
                                             {"name": "open", "matrix": matrix}])["hall"]
        self.assertTrue(rows[0]["pruned"])
        self.assertEqual(rows[0]["violation"]["V"], (2, 3))
        self.assertEqual(rows[1]["greedy"]["minimum_weight"], Fraction(37, 24))
        self.assertFalse(rows[1]["pruned"])
        self.assertEqual(rows[2]["status"], "missing_theorem_hypothesis")
        with patch.object(synthesis, "ray_rank_profile", side_effect=AssertionError("unexpected rank search")):
            blocked = request("multi_prime", target="K-LN2", ray_families=[{"p": 5, "sums": [[[1, 1]]]}])
        self.assertEqual(blocked["status"], "missing_checker")
        self.assertNotIn("ray_ranks", blocked)


class Phase40InterfaceTests(unittest.TestCase):
    def test_malformed_inputs_have_field_specific_value_errors(self):
        cases = [
            ("multicutoff", {"nodes": ["-1/2"], "coefficients": [-1]}, "slopes"),
            ("weight_cone", {"p_plus": [1], "source": "finite"}, "finite source requires marks"),
            ("reset_check", {"packets": [1]}, "packet must be an object"),
            ("reset_check", {"packets": [{"length": 1, "terms": [[1]]}]}, "packet term must be an array"),
            ("partition_plan", {}, "required fields: N"),
            ("partition_plan", {"mode": "window", "block": [4], "p": 3}, "block endpoints must be an array"),
            ("multi_prime", {"target": "K-LN2", "primes": [2]}, "off-radix primes"),
            ("multi_prime", {"target": "K-LN2", "hall": [{"name": "candidate"}]}, "required fields: matrix"),
            ("multi_prime", {"target": "K-LN2", "dense": [{"p": 3, "K": 0}]}, "coefficient cap"),
        ]
        for action, spec, message in cases:
            with self.subTest(action=action, spec=spec), self.assertRaisesRegex(ValueError, message):
                request(action, **spec)

    def test_cyclotomic_replay_denominator_failure_leaves_premise_unmet(self):
        with patch.object(synthesis, "packet_phases", return_value=[{"sum": Fraction(1, 7)}]):
            result = request("reset_check", mode="cyclotomic", b=2, p=3, components=[[1, 1], [2, 2]], u=2,
                             levels=1)
        self.assertEqual(result["status"], "missing_theorem_hypothesis")
        self.assertIn("does not divide Q0", result["reason"])
        self.assertNotIn("denominator_bound_divisor", result)
        self.assertNotIn("dimension_upper_bounds", result)

    def test_phase40_runtime_arithmetic_and_outputs_stay_exact(self):
        def exact(value):
            self.assertNotIsInstance(value, (float, complex))
            return value

        class GuardArithmetic(ast.NodeTransformer):
            def guard(self, node):
                return ast.copy_location(ast.Call(ast.Name("_assert_exact", ast.Load()), [node], []), node)

            def visit_BinOp(self, node):
                self.generic_visit(node)
                return self.guard(node) if isinstance(node.op, (ast.Div, ast.Pow)) else node

            def visit_Call(self, node):
                self.generic_visit(node)
                if isinstance(node.func, ast.Attribute) or (isinstance(node.func, ast.Name) and node.func.id == "pow"):
                    return self.guard(node)
                return node

        def instrument(module):
            path = Path(module.__file__)
            tree = GuardArithmetic().visit(ast.parse(path.read_text(encoding="utf-8")))
            guarded = ModuleType(module.__name__)
            guarded.__file__ = module.__file__
            guarded._assert_exact = exact
            exec(compile(ast.fix_missing_locations(tree), str(path), "exec"), vars(guarded))
            return guarded

        def check_tree(value):
            exact(value)
            if isinstance(value, dict):
                for key, item in value.items():
                    check_tree(key)
                    check_tree(item)
            elif isinstance(value, (list, tuple)):
                for item in value:
                    check_tree(item)

        guarded_dependency = instrument(phase40_signed_lambert_astra)
        with patch.dict(sys.modules, {guarded_dependency.__name__: guarded_dependency}):
            guarded = instrument(synthesis)
        cases = [
            ("multicutoff", {"preset": "Astra", "N": 2, "shift": 96}),
            ("multicutoff", {"preset": "CC-01", "N": 2}),
            ("weight_cone", {"mode": "symmetric_eplus8"}),
            ("weight_cone", {"mode": "astra_eplus8"}),
            ("weight_cone", {"p_plus": [1], "marks": [[-3, "1/3"]]}),
            ("reset_check", {"packets": [{"length": 2, "terms": [[1, "-1/3"]]}]}),
            ("reset_check", {"mode": "cyclotomic", "p": 3, "components": [[1, 1], [2, 2]], "levels": 2}),
            ("partition_plan", {"N": 17}),
            ("partition_plan", {"mode": "window", "p": 3, "block": [4, 7]}),
            ("partition_plan", {"mode": "protected_rows", "anchors": [14]}),
            ("multi_prime", {"primes": [3, 5, 7], "relations": [[1, 1, -3]],
                             "resonance": [{"p": 3, "seeds": [[10, 1], [14, -1]]}], "cuts": [9, 10, 14],
                             "ray_families": [{"p": 5, "sums": [[[1, 1]], [[2, 1]]]}],
                             "dense": [{"p": 3, "K": 13}],
                             "hall": [{"name": "candidate", "matrix": [[1, -1]], "dimensions": [1, 1]}]}),
        ]
        for action, spec in cases:
            with self.subTest(action=action, spec=spec):
                result = guarded.run(action, spec)
                check_tree(result)
                self.assertEqual(result, request(action, **spec))

    def test_all_new_cli_actions_and_inexact_json(self):
        cases = {
            "multicutoff": ({"preset": "CC-01"}, "proven_exact_identity", "rho", "1/2"),
            "weight_cone": ({"p_plus": [1, 1]}, "valid_finite_certificate", "uniform_floor", "1/2"),
            "reset_check": ({"packets": [{"length": 1, "sum": "1/3"}]}, "valid_finite_certificate",
                            "finite_defect_denominator_lcm", 3),
            "partition_plan": ({"N": 1}, "valid_finite_certificate", "M_N", 1),
            "multi_prime": ({"primes": [3, 5]}, "valid_finite_certificate", "declared_phase_torus_dimension", 2),
        }
        script = Path(synthesis.__file__).with_name("research_tools.py")
        with TemporaryDirectory() as directory:
            case = Path(directory) / "input.json"
            for action, (spec, status, key, value) in cases.items():
                with self.subTest(action=action):
                    command = [sys.executable, "-B", str(script), "synthesis", action, str(case)]
                    case.write_text(json.dumps(spec), encoding="utf-8")
                    output = subprocess.run(command, text=True, encoding="utf-8", capture_output=True, check=True)
                    result = json.loads(output.stdout)
                    self.assertEqual((result["operation"], result["status"], result[key]), (action, status, value))
                    case.write_text('{"nested":[1e0]}', encoding="utf-8")
                    bad = subprocess.run(command, text=True, encoding="utf-8", capture_output=True)
                    self.assertEqual(bad.returncode, 2)
                    self.assertIn(f"{action}: non-integer JSON number", bad.stderr)

    def test_cli_serializes_large_exact_fractions(self):
        script = Path(synthesis.__file__).with_name("research_tools.py")
        with TemporaryDirectory() as directory:
            case = Path(directory) / "input.json"
            case.write_text('{"preset":"Astra","shift":18000}', encoding="utf-8")
            command = [sys.executable, "-B", str(script), "synthesis", "multicutoff", str(case)]
            output = subprocess.run(command, text=True, encoding="utf-8", capture_output=True, check=True)
            encoded = json.loads(output.stdout)["shifted_prefix"]
        numerator, odd = encoded.split("/")
        self.assertGreater(len(numerator), 4300)
        self.assertEqual(odd, "9009")

    def test_weight_dependency_and_cli_dispatch_are_exact(self):
        phase40_signed_lambert_astra.audit()
        path = Path(synthesis.__file__).with_name("research_tools.py")
        main = next(n for n in ast.parse(path.read_text(encoding="utf-8")).body
                    if isinstance(n, ast.FunctionDef) and n.name == "main")
        self.assertFalse(any(isinstance(n, ast.Div) or (isinstance(n, ast.Constant) and type(n.value) is float)
                             or (isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float")
                             for n in ast.walk(main)))
        later = synthesis.PHASE41_OPERATIONS.keys() | synthesis.PHASE42_OPERATIONS.keys()
        self.assertEqual(len(synthesis.OPERATIONS.keys() - later), 18)
        with self.assertRaises(ValueError):
            request("reset_check", packets=[{"length": 1, "sum": 0.5}])


class Phase41ReservoirTests(unittest.TestCase):
    def test_uniform_subpower_bank_and_witnesses(self):
        result = request("structured-reservoir", mode="bank", p=17, H=7, target=11)
        self.assertEqual(result["status"], "verified")
        self.assertEqual(result["coverage"], dict.fromkeys(range(1, 17), 17))
        for b, witness in result["witness"].items():
            self.assertEqual(len(set(witness)), len(witness))
            self.assertTrue(all(7 <= m < 14 for m in witness))
            self.assertEqual(sum(pow(b, m, 17) * pow(m, -1, 17) for m in witness) % 17, 11)
        incomplete = request("structured-reservoir", mode="bank", p=17, H=1, multiplier=2, target=11)
        self.assertEqual(incomplete["witness"], {2: None})

    def test_positive_partition_and_independent_deadline_check(self):
        result = request("structured-reservoir", N=17, stages=[1, 4, 17])
        self.assertEqual(result["status"], "valid_finite_certificate")
        self.assertTrue(any(bank["prime"] == 17 and bank["height"] == 7
                            for stage in result["stages"] for bank in stage["banks"]))
        groups = [row["indices"] for row in result["groups"]]
        self.assertEqual(len(set().union(*map(set, groups))), sum(map(len, groups)))
        for row in result["groups"]:
            self.assertEqual(row["sum"], sum(Fraction(1, n * 2**n) for n in row["indices"]))
            self.assertEqual(row["sum"].denominator.bit_count(), 1)
        closing = result["M_N"]
        for deadline, status in ((closing, "valid_finite_certificate"), (closing - 1, "rejected")):
            replay = request("structured-reservoir", mode="verify", N=17, groups=groups, deadline=deadline)
            self.assertEqual(replay["status"], status)
            self.assertEqual(replay["completed"] + replay["unfinished"], replay["prefix"])

    def test_general_radix_and_numerator(self):
        for base, u in ((3, 2), (6, 4), (7, 3), (10, 3)):
            with self.subTest(base=base, u=u):
                result = request("structured-reservoir", b=base, u=u, N=8)
                self.assertTrue(result["unfinished_denominator_invariant"])
                self.assertEqual(result["prefix"], sum(Fraction(u**n, n * base**n) for n in range(1, 9)))
                self.assertEqual(result["off_radix_denominator"],
                                 synthesis.coprime_part(result["unfinished"].denominator, base))
                self.assertTrue(all(bank["prime"] not in synthesis.factor(base * u)
                                    for stage in result["stages"] for bank in stage["banks"]))
        base = 10**100 + 39
        result = request("structured-reservoir", b=base, u=3, N=1)
        self.assertEqual(result["groups"][0]["sum"], Fraction(3, base))

    def test_prime_power_radix_with_odd_numerator(self):
        single = request("structured-reservoir", b=8, u=3, N=1)
        self.assertEqual(single["status"], "valid_finite_certificate")
        self.assertEqual(single["prefix"], Fraction(3, 8))
        # The cutoff excludes the smallest prime divisor, so the lift is 8.
        self.assertEqual(single["stages"][0]["window"], [2, 64])

        result = request("structured-reservoir", b=8, u=3, N=5, stages=[1, 5])
        self.assertEqual(result["status"], "valid_finite_certificate")
        self.assertEqual(result["prefix"], sum(Fraction(3**n, n * 8**n) for n in range(1, 6)))
        self.assertEqual([bank["prime"] for bank in result["stages"][1]["banks"]], [5])
        for group in result["groups"]:
            total = sum(Fraction(3**n, n * 8**n) for n in group["indices"])
            self.assertEqual(total, group["sum"])
            self.assertEqual(total.denominator.bit_count(), 1)

    def test_false_partition_certificates(self):
        self.assertEqual(request("structured-reservoir", mode="verify", N=3, groups=[[1, 2]])["missing"], [3])
        self.assertEqual(request("structured-reservoir", mode="verify", N=1, groups=[[1, 3]])["status"], "rejected")
        with self.assertRaisesRegex(ValueError, "source-disjoint"):
            request("structured-reservoir", mode="verify", N=2, groups=[[1, 2], [2]])

    def test_factorial_impossibility(self):
        result = request("structured-reservoir", mode="factorial", b=2, N=10, end=60)
        self.assertEqual(result["status"], "impossible")
        self.assertEqual(result["smooth_top_candidates"], [])
        self.assertEqual(request("structured-reservoir", mode="factorial", b=5, N=80, end=82)
                         ["smooth_top_candidates"], [])
        small = request("structured-reservoir", mode="factorial", b=2, N=2, end=60)
        self.assertEqual(small["status"], "impossible")
        self.assertEqual(small["smooth_top_candidates"], [2, 4])
        self.assertIn("necessary condition", small["scope"])


class Phase41SignedTests(unittest.TestCase):
    def test_good_unit_pair_edges(self):
        saving = {(i, d) for i in range(3) for d in range(-2, 3)
                  if request("signed-matching", sources=[[i, 1], [i + d, -1]])["saving"] == 7}
        self.assertEqual(saving, {(0, 0), (1, -1), (1, 0), (2, -2), (2, -1), (2, 0), (2, 1)})

    def test_duplicate_positions_are_distinct_sources(self):
        result = request("signed-matching", sources=[[0, 1], [0, 1], [0, -1], [0, -1], [1, -1]])
        self.assertEqual(result["saving"], 14)
        ids = sum((r["sources"] for r in result["groups"]), [])
        self.assertEqual(len(set(ids)), 4)

    def test_matching_with_custom_prices_against_brute_force(self):
        sources = [(0, 3), (1, 1), (2, 3), (0, -1), (2, -3), (3, -1)]
        plus, minus = (Fraction(3, 2), 2), (3, 2)
        span = 2

        def brute_cost(value, bit):
            width = 8
            prices = [{-1: minus[(bit + j) % 2], 0: 0, 1: plus[(bit + j) % 2]} for j in range(width)]
            return min(sum(price[digit] for price, digit in zip(prices, digits))
                       for digits in product((-1, 0, 1), repeat=width)
                       if sum(digit << j for j, digit in enumerate(digits)) == value)

        costs = [brute_cost(mark, bit) for bit, mark in sources]
        credits = {}
        for i, j in product(range(3), range(3, 6)):
            bit, mark = sources[i]
            other_bit, other_mark = sources[j]
            if abs(bit - other_bit) <= span:
                start = min(bit, other_bit)
                amount = (mark << (bit - start)) + (other_mark << (other_bit - start))
                credits[i, j] = costs[i] + costs[j] - brute_cost(amount, start)
        optimum = max(sum(credits[edge] for edge in matching)
                      for size in range(4) for matching in combinations(credits, size)
                      if len({i for edge in matching for i in edge}) == 2 * size)
        self.assertGreater(optimum, 0)

        result = request("signed-matching", sources=sources, span=span, p_plus=plus, p_minus=minus)
        self.assertTrue(result["optimized"])
        self.assertEqual(result["separate_cost"], sum(costs))
        self.assertEqual(result["saving"], optimum)
        self.assertTrue(all(row["saving"] == credits[tuple(row["sources"])] for row in result["groups"]))

    def test_verify_common_negative_pack(self):
        rows = [[0, -1]] * 2 + [[1, -1]] * 2
        result = request("signed-matching", sources=rows, groups=[[0, 1, 2, 3]])
        self.assertGreater(result["saving"], 0)
        self.assertFalse(result["optimized"])
        with self.assertRaisesRegex(ValueError, "source-disjoint"):
            request("signed-matching", sources=rows, groups=[[0, 1], [1, 2]])

    def test_price_floors_over_two_and_three_block_phases(self):
        prices = [{"p_plus": [x + 1 + j % 2 for j in range(blocks) for x in (1, 2, 4)],
                   "p_minus": [x + 2 - j % 2 for j in range(blocks) for x in (6, 12, 3)], "potential": 1}
                  for blocks in (2, 3)]
        result = request("signed-matching", mode="prices", prices=prices)
        for count, row in enumerate(result["price_floors"], 2):
            self.assertEqual(row["block_period"], count)
            self.assertEqual(row["floor"], Fraction(7, 2))
            self.assertEqual(list(map(sum, row["allocation"])), [8] * count)
            self.assertEqual(list(map(sum, zip(*row["allocation"]))), [count] * 8)

    def test_all_periods_separate_source_obstruction(self):
        for base, digits, states in ((4, 1_000_000, 16), (8, 2_000_000, 38)):
            proof = request("signed-matching", mode="flow", base=base)
            self.assertEqual((proof["digits"], proof["states"]), (digits, states))
            self.assertTrue(proof["all_periods_obstructed"])
            self.assertEqual(proof["capacity_fraction"], Fraction(49, 50))
            failed = request("signed-matching", mode="flow", base=base, capacity_fraction="1/2")
            self.assertFalse(failed["all_periods_obstructed"])

    def test_disconnected_flow_with_uniform_marginal_is_rejected(self):
        result = request("signed-matching", mode="flow", base=2, injections=[], emissions=[[0, 1], [-1, 1]],
                         capacities=[])
        self.assertTrue(result["uniform_digits"])
        self.assertFalse(result["circulation"])
        self.assertEqual(result["status"], "rejected")


class Phase41PackedTests(unittest.TestCase):
    def test_carry_dual_and_character_vanishing(self):
        rows = [{"arrivals": [i, j], "incoming": 3} for i, j in product(range(2), repeat=2)]
        case = request("packed-residue-audit", width=2, windows=rows, character_orders=[1, 2],
                       cylinders=[[[2, 0], "3/4"]])
        self.assertEqual(case["residue_law"], dict.fromkeys(range(4), Fraction(1, 4)))
        self.assertFalse(any(r["nonzero"] for r in case["characters"]))
        self.assertEqual(case["carry_dual"]["dual"]["lower_carry_mean"], Fraction(3, 4))
        self.assertEqual([r["recovery"] for r in case["windows"]], [0, 1, 1, 1])
        case = request("packed-residue-audit", width=2, windows=[{"arrivals": [2, 1], "incoming": 3}])
        self.assertTrue(case["characters"][0]["nonzero"])
        self.assertEqual(case["windows"][0]["residue"], 1)

    def test_transport_checks_boundary_sign_and_modulus(self):
        case = request("packed-residue-audit", width=3, motions=[[0, 1, 3], [3, 4, 2], [2, 1, -1]],
                       character_orders=[1, 2, 3])["transport"]
        self.assertEqual(case["change"], 8)
        self.assertEqual(case["residue_change"], 0)
        self.assertEqual(case["nominal_residue"], case["physical_residue"])
        self.assertEqual(case["character_phase_exponents"], {1: 0, 2: 0, 3: 0})

    def test_ba107_named_witness_exclusions(self):
        for stretch in (2, 3, 4):
            case = request("packed-residue-audit", mode="ba107", stretch=stretch)
            self.assertEqual(case["status"], "excluded_named_witnesses")
            self.assertEqual(case["evidence"], "Finite certificate")
            self.assertEqual(case["theorem_evidence"], "Paper proof")
            self.assertTrue(all(case["high_discrepancy"].values()))
            self.assertEqual(case["occupancy_charge_lower_bound"]["binary_exponent"], 2 - 2**27)
            if stretch == 2:
                self.assertTrue(all(case["low_carry"].values()))

    def test_hexadecimal_nonunit_ray_countermodel(self):
        case = request("packed-residue-audit", mode="ray", b=16, C=3, D=16, p=3, eta_lower="3/5")
        self.assertTrue(case["integral_ray"])
        self.assertEqual(case["strict_zero_frequency_lower_bound"], Fraction(2, 5))
        for j, row in enumerate(case["windows"], 1):
            m = 3**j
            self.assertEqual(row["residue"], 0)
            self.assertEqual(row["packed"], 3**(m - j) % (16**(m - m // 3)))
        with self.assertRaisesRegex(ValueError, "strict rational bound"):
            request("packed-residue-audit", mode="ray", b=16, C=3, D=16, p=3, eta_lower="2/3")


class Phase41CellTests(unittest.TestCase):
    def test_binary_tuple_annihilator_lattices(self):
        result = request("cellwise-annihilator", p=3, coordinates=[[[1, 1]], [[2, 1]]])
        self.assertEqual([row["annihilator_basis"] for row in result["cells"]],
                         [[[1, 2]], [[3, 2]], [[3, 2]], [[3, 2]]])
        self.assertEqual((result["dim_J"], result["Dim_J"]), (1, 1))
        self.assertEqual(result["mutual_information_rate"], [1, 1])

    def test_three_scalar_resonant_runs(self):
        for rays, pair, cells in (
            ([[1, 1], [2, 2]], ("1/2", "3/4"), [2]),
            ([[1, 3], [2, 2]], ("1/4", "1/2"), [3, 4, 5]),
            ([[20, 1], [28, 1], [35, 1]], ("7/10", "7/8"), list(range(84, 105))),
        ):
            with self.subTest(rays=rays):
                row = request("cellwise-annihilator", p=3, coordinates=[rays])["marginals"][0]
                self.assertEqual([row["dim"], row["Dim"]], list(map(Fraction, pair)))
                self.assertEqual(row["resonant_cells"], cells)
                self.assertEqual(row["theta"][1], 3 * row["theta"][0])

    def test_joint_reset_dimensions_and_independent_pole_orders(self):
        case = request("cellwise-annihilator", p=3, coordinates=[[[1, 1], [2, 2]], [[1, 3], [2, 2]]])
        self.assertEqual((case["dim_J"], case["Dim_J"], case["mutual_information_rate"]), (1, 1, [0, 0]))
        case = request("cellwise-annihilator", p=3, coordinates=[[[1, 1, 2]], [[1, 1, 1]]])
        self.assertTrue(all(row["rank"] == 2 for row in case["cells"]))
        p2 = request("cellwise-annihilator", b=3, p=2, coordinates=[[[1, 1]], [[3, 1]]])
        self.assertEqual((p2["dim_J"], p2["Dim_J"]), (1, 1))

    def test_zero_footprint_packet_countermodel(self):
        packets = [{"length": 2 * 3**(i - 1), "sum": Fraction(1, 3**(i + 1))} for i in range(1, 7)]
        case = request("reset_check", packets=packets)
        self.assertEqual([p["N"] for p in case["packets"]], [0] * 6)
        self.assertEqual([p["phase"].denominator for p in case["packets"]], [3**i for i in range(2, 8)])
        case = request("cellwise-annihilator", p=3, coordinates=[[[1, "2/3"]]])
        self.assertEqual((case["dim_J"], case["Dim_J"]), (1, 1))


class Phase41QSeriesTests(unittest.TestCase):
    def test_phi_order_two_and_exact_discrepancy(self):
        result = request("qseries-automaton", series=[{"family": "phi", "q_sign": -1, "d": 5, "dilation": 4}],
                         widths=[3], requested_order=3)
        self.assertEqual(result["word_law"], [[(i,), Fraction(1, 4)] for i in (1, 3, 4, 6)])
        self.assertEqual(result["marginals"][0]["order"], 2)
        self.assertFalse(result["marginals"][0]["denominator_bound_holds"])
        self.assertEqual(result["limiting_discrepancy"], Fraction(2, 5))

    def test_euler_derivatives_and_aligned_clock(self):
        for j, k in ((10, 8), (26, 16)):
            series = [{"family": "euler", "derivative": j, "d": 17, "dilation": k}]
            result = request("qseries-automaton", series=series, widths=[3])
            self.assertEqual(result["marginals"][0]["order"], 2)
            self.assertEqual([204 * w for _, w in result["word_law"]], [28, 23, 28, 23, 23, 28, 23, 28])
            aligned = request("qseries-automaton", series=series, widths=[2], stride=2)
            self.assertEqual([102 * w for _, w in aligned["word_law"]], [29, 22, 22, 29])

    def test_same_q_false_theta_clock_dependence(self):
        result = request("qseries-automaton", series=[
            {"family": "false-triangular", "d": 3}, {"family": "false-pentagonal-u", "d": 3}])
        self.assertEqual(result["coupling"], "conditional_product")
        self.assertEqual([8 * w for _, w in result["word_law"]], [2, 3, 1, 2])
        self.assertEqual(result["limiting_discrepancy"], Fraction(9, 16))
        self.assertEqual(len(result["mutual_information_bits_log2_terms"]), 3)

    def test_commensurate_shared_phase(self):
        result = request("qseries-automaton", series=[{"family": "false-triangular"}, {"family": "euler-cube"}])
        self.assertEqual(result["coupling"], "common_phase")
        self.assertEqual(result["word_law"], [[(0, 0), Fraction(1, 2)], [(1, 1), Fraction(1, 2)]])
        self.assertEqual(result["mutual_information_bits_log2_terms"], [[1, 2]])
        result = request("qseries-automaton", series=[{"family": "false-triangular"},
                                                    {"family": "euler-cube", "dilation": 4}], widths=[2, 1])
        self.assertEqual(dict(result["word_law"]), dict.fromkeys(((0, 0), (0, 1), (3, 0), (3, 1)), Fraction(1, 4)))

    def test_sharp_denominator_quadratic_family(self):
        for radix, d, k, period in ((2, 7, 3, 3), (3, 8, 2, 2)):
            q = {"family": "quadratic", "d": d, "curvature": 2 * period,
                 "branches": [{"linear": 0, "constant": 0, "weights": [-d] + [1] * d}]}
            result = request("qseries-automaton", b=radix, series=[q], widths=[k], requested_order=k)
            self.assertEqual(result["marginals"][0]["order"], k)
            self.assertTrue(result["marginals"][0]["denominator_bound_holds"])
            self.assertEqual([w for _, w in result["word_law"]], [Fraction(1, d + 1)] * (d + 1))
        case = request("qseries-automaton", series=[{"family": "psi", "d": 5}], requested_order=3)
        self.assertFalse(case["marginals"][0]["denominator_bound_holds"])

    def test_unsupported_series_rejected(self):
        with self.assertRaisesRegex(ValueError, "coprime"):
            request("qseries-automaton", series=[{"family": "psi", "d": 8}])
        with self.assertRaisesRegex(ValueError, "positive gap"):
            request("qseries-automaton", series=[{"family": "quadratic", "curvature": 2, "branches": [
                {"linear": 0, "constant": 0, "weights": [1]},
                {"linear": 0, "constant": 2, "weights": [1]}]}])


class Phase41UtilityTests(unittest.TestCase):
    def test_wide_logarithm_frontier(self):
        nodes, slopes, coefficients = zip(*[(Fraction(j, 2**k), h, a) for k, j, h, a in WIDE])
        row = request("multicutoff", nodes=nodes, slopes=slopes, coefficients=coefficients, shift=120)
        self.assertEqual(row["precision_slope_bits"], [120, 120])
        self.assertTrue(row["actual_precision_slope_established"])
        self.assertEqual(row["full_odd_rate_nats_per_bit"], [Fraction(1, 10)] * 2)
        self.assertEqual(row["precision_shifted_depth_per_bit_limsup"], Fraction(3, 5))
        self.assertEqual(row["radix_depth_endpoint_sums"][2], Fraction(-17, 2))
        self.assertEqual((row["odd_denominator"], row["shifted_radix_depth"], row["shifted_numerator_bits"]),
                         (1155, 73, 203))

    def test_full_benchmark_sweep_and_structural_gates(self):
        result = request("cross-app-sweep")
        self.assertEqual(result["evidence"], "Open")
        self.assertEqual(sum(row["kind"] == "constant" for row in result["benchmarks"]), 50)
        self.assertEqual(sum(row["kind"] == "family" for row in result["benchmarks"]), 27)
        self.assertEqual(sum(result["counts"].values()), 77 * len(result["mechanisms"]))
        subset = request("cross-app-sweep", ids=["BC-09", "BC-29", "BF-07"],
                         mechanisms=["structured-reservoir", "qseries-automaton", "multi_prime"])
        self.assertEqual([row["checks"][i]["status"] for i, row in enumerate(subset["benchmarks"])],
                         ["applicable", "blocked", "needs_prerequisite"])
        powers = request("cross-app-sweep", ids=["BF-08", "BF-09", "BC-29", "BC-31"],
                         mechanisms=["qseries-automaton"])
        self.assertEqual([row["checks"][0]["status"] for row in powers["benchmarks"]],
                         ["restricted", "restricted", "blocked", "blocked"])
        with self.assertRaises(ValueError):
            request("cross-app-sweep", ids=["BC-51"])

    def test_sweep_hook_ids_exist_in_benchmark_rosters(self):
        known_ids = {row["id"] for row in request("cross-app-sweep")["benchmarks"]}
        for mechanism, targets, *_ in synthesis.SWEEP_HOOKS:
            with self.subTest(mechanism=mechanism, targets=targets):
                self.assertEqual(set(targets.split()) - known_ids, set())

    def test_residue_subsets_use_entries_once(self):
        self.assertEqual(residue_subset(7, [2, 2], 4), (3, [0, 1]))
        self.assertEqual(residue_subset(7, [2], 4), (2, None))
        self.assertEqual(residue_subset(1, [], -3), (1, []))

    def test_integral_kernel_saturation(self):
        from math import gcd
        rows = integer_kernel([[Fraction(2, 7), Fraction(3, 7), Fraction(5, 7)]], 3)
        self.assertEqual(len(rows), 2)
        self.assertTrue(all(sum(x * y for x, y in zip(row, [2, 3, 5])) == 0 for row in rows))
        minors = [abs(rows[0][i] * rows[1][j] - rows[0][j] * rows[1][i]) for i, j in combinations(range(3), 2)]
        self.assertEqual(gcd(*minors), 1)

    def test_min_cost_flow_reroutes_to_find_global_optimum(self):
        edges = [(0, 1, 1, 0), (0, 2, 1, 0), (1, 3, 1, -3), (1, 4, 1, -2), (2, 3, 1, -2),
                 (3, 5, 1, 0), (4, 5, 1, 0)]
        self.assertEqual(minimum_cost_flow(6, iter(edges), 0, 5, 2), (2, -4, [1, 1, 0, 1, 1, 1, 1]))
        self.assertEqual(minimum_cost_flow(6, edges, 0, 5, 3)[0], 2)
        with self.assertRaises(ValueError):
            minimum_cost_flow(2, [(0, 1, 1, 0.5)], 0, 1, 1)

    def test_prefix_rate_and_flux_helpers(self):
        self.assertEqual(prefix_rate_extrema(3, 2, [0, 1, 1, 1]), [Fraction(1, 2), Fraction(3, 4)])
        with self.assertRaises(ValueError):
            prefix_rate_extrema(3, 2, [1, 2])
        flux = boundary_flux([(0, 3, Fraction(2))], {1: 3, 3: 2})
        self.assertEqual(flux["change"], 4)
        self.assertEqual(flux["positive_bound"] - flux["negative_bound"], 4)
        self.assertEqual(integer_power(-2, 3), -8)
        for value in (-1, Fraction(1, 2), True):
            with self.assertRaises(ValueError):
                integer_power(2, value)

    def test_ast_rejects_float_division_import_and_getattr_bypasses(self):
        self.assertIsInstance(audit_zero_float("x = pow(3, -1, 7)"), ast.Module)
        self.assertIsInstance(audit_zero_float("from math import isqrt", imports={"math": {"isqrt"}}), ast.Module)
        for bad in ("x = 1.0", "x = 1j", "x = 1 / 2", "x /= 2", "x = 2**-1", "x = 2**(0-1)",
                    "x = pow(2, -1)", "x = pow(2, -1, None)", "x = pow(*(2, -1, 7))",
                    "f = getattr", 'b.getattr(c, "float")', 'obj.__getattribute__("float")',
                    "from math import sqrt as isqrt", "import operator as op",
                    "from math import *", "from .math import isqrt", "x = v.from_float(0)", "int.__pow__(2, -1)"):
            with self.subTest(source=bad), self.assertRaisesRegex(ValueError, "zero-float audit"):
                audit_zero_float(bad, imports={"math": {"isqrt"}})

    def test_ast_fraction_powers_require_literal_integer_exponents(self):
        imports = {"fractions": {"Fraction"}}
        prefix = "from fractions import Fraction\n"
        for checked in (False, True):
            for exponent in ("Fraction(1, 2)", "e", "-e", "True", "2 - 1", "0.5"):
                with self.subTest(exponent=exponent, checked_powers=checked):
                    with self.assertRaisesRegex(ValueError, "unchecked exponentiation"):
                        audit_zero_float(prefix + f"x = Fraction(2) ** ({exponent})",
                                         imports=imports, checked_powers=checked)
        for exponent in ("0", "3", "+3", "-3"):
            with self.subTest(exponent=exponent):
                self.assertIsInstance(audit_zero_float(prefix + f"x = Fraction(2) ** {exponent}",
                                                       imports=imports), ast.Module)

    def test_phase41_cli_actions_and_audit(self):
        cases = {
            "structured-reservoir": ({"N": 3}, "valid_finite_certificate"),
            "signed-matching": ({"sources": [[0, 1], [0, -1]]}, "valid_finite_certificate"),
            "packed-residue-audit": ({"width": 2, "windows": [{"arrivals": [1, 0], "incoming": 1}]},
                                     "valid_finite_certificate"),
            "cellwise-annihilator": ({"p": 3, "coordinates": [[[1, 1]], [[2, 1]]]}, "exact_cellwise_dimensions"),
            "qseries-automaton": ({"series": [{"family": "phi", "d": 5, "q_sign": -1, "dilation": 4}]},
                                  "exact_limiting_law"),
            "cross-app-sweep": ({"ids": ["BC-09"]}, "compatibility_inventory"),
        }
        self.assertEqual(set(cases), set(synthesis.PHASE41_OPERATIONS))
        script = Path(synthesis.__file__)
        with TemporaryDirectory() as directory:
            path = Path(directory) / "input.json"
            command = [sys.executable, "-B", str(script)]
            routed = [sys.executable, "-B", str(script.with_name("research_tools.py")), "synthesis"]
            for action, (spec, status) in cases.items():
                with self.subTest(action=action):
                    path.write_text(json.dumps(spec), encoding="utf-8")
                    proc = subprocess.run(command + [action, str(path)], capture_output=True, text=True,
                                          encoding="utf-8", check=True)
                    forwarded = subprocess.run(routed + [action, str(path)], capture_output=True, text=True,
                                               encoding="utf-8", check=True)
                    self.assertEqual(forwarded.stdout, proc.stdout)
                    result = json.loads(proc.stdout)
                    self.assertEqual((result["operation"], result["status"]), (action, status))
            path.write_text('{"N":1.0}', encoding="utf-8")
            proc = subprocess.run(command + ["structured-reservoir", str(path)], capture_output=True,
                                  text=True, encoding="utf-8")
            self.assertEqual(proc.returncode, 2)
            self.assertIn("non-integer JSON number", proc.stderr)
            proc = subprocess.run(command + ["--audit"], capture_output=True, text=True, encoding="utf-8", check=True)
            self.assertEqual(json.loads(proc.stdout)["action_count"], len(synthesis.OPERATIONS))


class Phase42UtilityTests(unittest.TestCase):
    LOG_WITNESS = [
        (11, -15, 2, -2798), (10, -7, 2, -2927), (11, -11, 2, 765), (8, -1, 2, 693),
        (11, -1, 2, -1335), (10, 1, 2, -2100), (9, 1, 2, 2798), (11, 7, 2, -1335),
        (11, 9, 2, 724), (10, 5, 2, -2093), (11, 11, 2, -2927), (7, 1, 2, -1335),
        (16, -3, 1, 1448), (21, -59, 1, -683), (22, -37, 1, -1448), (19, -3, 1, -765),
        (18, 1, 1, -1448), (22, 21, 1, -1417), (19, 11, 1, 1335), (17, 3, 1, 3481),
        (17, 5, 1, 2100), (20, 41, 1, 1448), (21, 117, 1, 1448), (14, 1, 1, 2927),
    ]
    CC01 = {"rows": [["-1/4", 3, -2], ["1/8", 2, 1]], "target": 2}

    def test_log_identity_24_node_rate_enclosure(self):
        rows = [[Fraction(j, 1 << k), h, a] for k, j, h, a in self.LOG_WITNESS]
        result = request("log-identity", rows=rows, target=2, budget=14)
        self.assertTrue(result["identity"])
        self.assertEqual(result["rate_status"], "verified")
        self.assertEqual(result["precision_slope"], (14, 14))
        self.assertEqual(result["rho"], (Fraction(1, 14),) * 2)
        self.assertEqual(result["delta"], (Fraction(4, 7),) * 2)
        low, high = result["shifted_log_denominator_rate"]
        self.assertLess(Fraction(467512, 10**6), low)
        self.assertLess(high, Fraction(467513, 10**6))
        self.assertEqual(result["depth_endpoint"], -6318)
        self.assertEqual(result["profile"]["node_count"], (24, 24))
        self.assertEqual(result["sample"]["protected_prime_powers"], [3, 5, 7, 9])
        self.assertEqual(result["sample"]["orbit_period"], 12)
        self.assertEqual(result["sample"]["binary_depth"], 75)

    def test_log_identity_rational_weights_and_negative_controls(self):
        valid = request("log-identity", rows=[["1/2", 1, "1/2"], ["1/2", 1, "1/2"]], target="3/2")
        self.assertTrue(valid["identity"])
        invalid = request("log-identity", rows=[["1/2", 1, "1/2"]], target="3/2")
        self.assertFalse(invalid["identity"])
        self.assertEqual(invalid["status"], "rejected")
        self.assertIn(3, invalid["valuation_mismatch"])
        mixed = request("log-identity", rows=[["1/6", 1, 1], ["1/7", 1, 1], ["1/2", 1, 1]], target=2)
        self.assertTrue(mixed["identity"])
        self.assertEqual(mixed["rate_status"], "unsupported")
        with self.assertRaisesRegex(ValueError, "nominal budget"):
            synthesis.run("log-identity", dict(self.CC01, budget=7))
        with self.assertRaisesRegex(ValueError, "positive"):
            request("log-identity", rows=[[1, 1, 1]], target=0)
        with self.assertRaises(ValueError):
            request("log-identity", rows=[[-1, 1, 1]], target=2)

    def test_log_pareto_uses_all_metrics_and_requires_strict_gain(self):
        taylor = {"rows": [["-1/2", 1, -1]], "target": 2, "shift": 0}
        # The additional nodes contribute zero to log(2) because (3/4)^2 = 9/16.
        extended = dict(taylor, rows=taylor["rows"] + [["-1/4", 1, 2], ["-7/16", 1, -1]])
        result = request("log-pareto", left=taylor, right=extended)
        self.assertEqual(result["status"], "verified")
        self.assertEqual(result["left"]["nominal_budget"], result["right"]["nominal_budget"])
        self.assertEqual(result["left"]["profile"]["node_count"], (1, 1))
        self.assertEqual(result["right"]["profile"]["node_count"], (3, 3))
        self.assertTrue(result["left_dominates"])
        self.assertFalse(result["right_dominates"])
        left = result["left"]["profile"]
        self.assertEqual(len(left), 15)
        self.assertFalse(synthesis.log_profile_dominates(left, left))
        self.assertFalse(synthesis.log_profile_dominates(dict(left, weyl_bound=(1, 2)), left))
        self.assertFalse(synthesis.log_profile_dominates(dict(left, templates=[]), left))
        self.assertTrue(synthesis.log_profile_dominates(dict(left, protected_prime_powers=[*left["protected_prime_powers"], 97]), left))
        with self.assertRaisesRegex(ValueError, "15-coordinate"):
            synthesis.log_profile_dominates({"odd_rate": (0, 0)}, left)
        with self.assertRaisesRegex(ValueError, "same shift"):
            request("log-pareto", left=taylor, right=self.CC01)

    def test_log_dual_excludes_the_full_191_alphabet(self):
        alphabet = {"slopes": [24, 10], "band_floor": 10, "precision": 120, "depth": 191}
        result = request("log-dual", alphabet=alphabet)
        self.assertEqual(result["status"], "verified")
        self.assertEqual(result["columns"], 264)
        self.assertEqual(result["cells"], [(10, 12), (12, 24)])
        self.assertEqual(result["dual"][-2:], [0, Fraction(-640, 441)])
        self.assertEqual(result["transpose_product"], [0] * 264)
        self.assertEqual(result["rhs_product"], 1)
        self.assertEqual(request("log-dual", alphabet=dict(alphabet, depth=192))["status"], "no_exclusion")
        forged = result["dual"].copy()
        forged[-1] += 1
        self.assertEqual(request("log-dual", alphabet=alphabet, dual=forged)["status"], "rejected")

    def test_explicit_log_dual_checks_both_equalities_and_shape(self):
        system = {"matrix": [[1, 2], [1, 2]], "rhs": [1, 0]}
        self.assertEqual(request("log-dual", **system, dual=[1, -1])["status"], "verified")
        self.assertEqual(request("log-dual", **system, dual=[2, -2])["status"], "rejected")
        self.assertEqual(request("log-dual", **system, dual=[1, 0])["status"], "rejected")
        with self.assertRaisesRegex(ValueError, "rectangular"):
            request("log-dual", matrix=[[1], [1, 2]], rhs=[1, 0], dual=[1, -1])

    def test_dyadic_deep_tail_refutations(self):
        witnesses = {
            91: ([3, 6, 7, 9, 10, 52, 78, 90, 91], 88),
            171: ([3, 6, 9, 15, 17, 18, 38, 51, 114, 170, 171], 163),
            715: ([7, 11, 14, 17, 22, 26, 33, 39, 55, 71, 213, 284, 355, 426, 710, 714, 715], 702),
        }
        for M, (indices, R) in witnesses.items():
            with self.subTest(M=M):
                result = request("dyadic-packet", indices=indices)
                self.assertEqual((result["M"], result["E"], result["R"], result["drop"]), (M, M, R, M - R))
                self.assertEqual(result["value"], sum(Fraction(1, n << n) for n in indices))
                self.assertLessEqual(result["depth_drop"], result["deep_tail_bound"])
        tie = request("dyadic-packet", indices=[5, 8, 10])
        self.assertEqual((tie["drop"], tie["depth_drop"]), (0, 1))

    def test_two_term_dyadic_criterion(self):
        for pair in ([3, 12], [1, 4]):
            result = request("dyadic-packet", indices=pair)
            self.assertTrue(result["two_term"]["criterion"])
            self.assertTrue(result["dyadic"])
        self.assertEqual(request("dyadic-packet", indices=[3, 12])["two_term"]["exponent_gap"], 11)
        for pair in ([15, 30], [7, 14], [3, 10]):
            result = request("dyadic-packet", indices=pair)
            self.assertFalse(result["two_term"]["criterion"])
            self.assertEqual(result["status"], "rejected")
        self.assertEqual(request("dyadic-packet", indices=[4, 5])["two_term"],
                         {"shared_odd_part": None, "exponent_gap": None, "criterion": False})
        with self.assertRaisesRegex(ValueError, "distinct positive"):
            request("dyadic-packet", indices=[3, 3])

    @staticmethod
    def stream(A, B, C, coefficient, *, exceptions=()):
        return {"exponents": [A, B, C], "coefficients": [[coefficient]], "exceptions": exceptions}

    def test_polygonal_clocks_square_and_nonsquare(self):
        triangular = self.stream("1/2", "1/2", 0, 1, exceptions=[[0, 0]])
        for s, coefficient in ((3, 0), (6, 0), (11, Fraction(1, 9)), (18, Fraction(3, 16)),
                               (27, Fraction(1, 25)), (38, Fraction(1, 9)), (5, Fraction(1, 6))):
            with self.subTest(s=s):
                polygon = self.stream(Fraction(s - 2, 2), Fraction(4 - s, 2), 0, -1, exceptions=[[0, 0]])
                result = request("quadratic-word-law", base=2, d=1, width=3, streams=[triangular, polygon])
                if s == 5:
                    self.assertEqual(result["frequencies"], {0: {1: 1, 3: -coefficient}, 7: {3: coefficient}})
                    self.assertEqual(result["square_classes"], 2)
                elif coefficient:
                    self.assertEqual(result["frequencies"], {0: {1: 1 - coefficient}, 7: {1: coefficient}})
                    self.assertEqual(result["square_classes"], 1)
                else:
                    self.assertEqual(result["frequencies"], {0: {1: 1}})

    def test_quadratic_clocks_three_way_radicals_and_cancellations(self):
        streams = [self.stream(a, 0, 0, v, exceptions=[[0, 0]]) for a, v in ((1, -1), (2, 3), (3, 3))]
        result = request("quadratic-word-law", base=2, d=3, width=3, streams=streams)
        self.assertEqual(result["square_classes"], 3)
        self.assertEqual(result["frequencies"][7], {1: Fraction(1, 2), 2: Fraction(-1, 8),
                                                    3: Fraction(-1, 12), 6: Fraction(1, 36)})
        self.assertEqual(result["frequencies"][2], {1: Fraction(1, 4)})
        cancelled = [self.stream(1, 0, 0, 1), self.stream(1, 0, 1, -2)]
        reduced = request("quadratic-word-law", base=2, d=3, width=2, streams=cancelled, constant=1)
        self.assertEqual(reduced["frequencies"], {1: {1: Fraction(1, 2)}, 2: {1: Fraction(1, 2)}})
        self.assertEqual(reduced["square_classes"], 0)
        with self.assertRaisesRegex(ValueError, "integer-valued"):
            request("quadratic-word-law", base=2, d=1, width=1, streams=[self.stream("1/2", 0, 0, 1)])

    def test_quadratic_smooth_denominator_and_transient_signs(self):
        kwargs = {"base": 2, "width": 3, "stride": 2, "offset": 1}
        left = {"exponents": [1, -6, 2], "coefficients": [[-12, 1], [0]], "exceptions": [[3, "7/2"]]}
        right = dict(left, coefficients=[[-24, 2], [0]], exceptions=[[3, 7]])
        self.assertEqual(request("quadratic-word-law", **kwargs, d=6, streams=[left])["frequencies"],
                         request("quadratic-word-law", **kwargs, d=3, streams=[right])["frequencies"])
        flipped = dict(left, coefficients=[[-12, -1], [0]], exceptions=[])
        actual = request("quadratic-word-law", base=2, d=1, width=2, streams=[flipped])
        self.assertEqual(actual["frequencies"], {3: {1: 1}})
        with self.assertRaisesRegex(ValueError, "distinct"):
            request("quadratic-word-law", **kwargs, d=6, streams=[dict(left, exceptions=[[3, 1], [3, 2]])])

    def test_recoding_checks_cyclic_prices_and_source_overlap(self):
        invalid = request("coupled-recoding", positive=[1, 2], negative=[3, 1])
        self.assertEqual(invalid["status"], "rejected")
        self.assertEqual(invalid["carry_slacks"]["negative"], [5, -1])
        valid = request("coupled-recoding", positive=["1/3", "2/3"], negative=["2/3", "1/3"])
        self.assertTrue(valid["carry_inequalities"])
        finite = {"mode": "finite", "positive": [1, 2, 4], "negative": [6, 5, 3], "positions": [0] * 4}
        result = request("coupled-recoding", **finite, packets=[[0, 1], [0, 2], [2, 3]])
        self.assertEqual(result["ordered_intersections"], 4)
        self.assertEqual(result["disjoint_count_lower_bound"], Fraction(9, 7))
        self.assertEqual(result["saving_lower_bound"], 9)
        self.assertEqual(result["selected_saving"], 14)
        self.assertEqual([row["sources"] for row in result["selected"]], [[0, 1], [2, 3]])
        with self.assertRaisesRegex(ValueError, "distinct"):
            request("coupled-recoding", **finite, packets=[[0, 1], [1, 0]])

    def test_recoding_tagged_octal_and_base_four_savings(self):
        for plus, minus, count, u, distance, bound in (
                ([1, 2, 4], [6, 5, 3], 14, 277, 100, Fraction(91243, 10**30)),
                ([1, 2], [2, 1], 19, 361, 138, Fraction(2622, 10**40))):
            with self.subTest(plus=plus):
                spec = {"mode": "tagged", "positive": plus, "negative": minus, "count": count,
                        "width": 3, "u": u, "stretch": 3}
                result = request("coupled-recoding", **spec)
                self.assertEqual(result["distance"], distance)
                self.assertGreater(result["saving_lower_bound"], bound)
                with self.assertRaisesRegex(ValueError, "sieve"):
                    synthesis.run("coupled-recoding", dict(spec, u=2))

    def test_stern_residue_laws_and_literal_mod_four_prohibition(self):
        expected = {1: [1], 3: [Fraction(1, 4), Fraction(3, 8), Fraction(3, 8)],
                    4: [Fraction(1, 3)] * 3 + [0], 5: [Fraction(1, 5)] * 5, 7: [Fraction(1, 7)] * 7}
        for d, law in expected.items():
            with self.subTest(d=d):
                result = request("stern-residues", modulus=d)
                self.assertEqual(result["frequencies"], law)
                self.assertEqual(result["uniform"], d not in (3, 4))
        self.assertEqual(request("stern-residues", modulus=12, residue=7)["frequency"], 0)
        self.assertEqual(request("stern-residues", modulus=12, residue=0)["frequency"], Fraction(1, 12))
        large_modulus = 10**40 + 1
        point = request("stern-residues", modulus=large_modulus, residue=1)
        self.assertTrue(point["uniform"])
        self.assertEqual(point["frequency"], Fraction(1, large_modulus))
        with self.assertRaisesRegex(ValueError, "positive integer"):
            request("stern-residues", modulus=0)

    def test_kempner_mahler_zero_free_orders_and_reciprocity(self):
        for base, c, d, order in ((2, 2, 37, 2), (3, 2, 163, 4), (3, 4, 1459, 6)):
            with self.subTest(d=d):
                result = request("kempner-mahler", base=base, c=c, d=d, width=order)
                self.assertTrue(result["prime_primitive_root"])
                self.assertEqual(result["branch"], "zero_free_reptend")
                self.assertEqual(result["exact_normality_order"], order)
                self.assertEqual(result["reciprocity"]["base_divisibility_order"], order)
                self.assertEqual(result["discrepancy_minimum"], Fraction(2, d))
                self.assertEqual(result["discrepancy_maximum"], Fraction(2, d))
                self.assertEqual(len(result["word_extrema"]), base**order)
                self.assertEqual(set(result["word_extrema"].values()), {(Fraction(1, base**order),) * 2})
                control = request("kempner-mahler", base=base, c=c, d=d, width=order + 1)
                self.assertNotEqual(control["word_extrema"], result["word_extrema"])
                if base == 3:
                    self.assertEqual(len(control["word_extrema"]), d - 1)
                else:
                    self.assertEqual([control["word_extrema"][i][0] * 36 for i in range(8)],
                                     [4, 5, 4, 5, 5, 4, 5, 4])
        even_prime = request("kempner-mahler", base=3, c=2, d=2)
        self.assertFalse(even_prime["prime_primitive_root"])
        self.assertNotIn("reciprocity", even_prime)
        self.assertEqual(even_prime["branch"], "polygon")
        self.assertEqual((even_prime["discrepancy_minimum"], even_prime["discrepancy_maximum"]),
                         (Fraction(1, 2), Fraction(2, 3)))

    def test_kempner_mahler_oscillating_polygon_and_zero_head(self):
        result = request("kempner-mahler", base=2, c=2, d=3, m=1, width=1)
        self.assertEqual(result["branch"], "polygon")
        self.assertEqual((result["discrepancy_minimum"], result["discrepancy_maximum"]),
                         (Fraction(1, 3), Fraction(4, 7)))
        self.assertNotEqual(result["discrepancy_maximum"], Fraction(2, 3))
        self.assertEqual(result["word_extrema"][0], (Fraction(4, 7), Fraction(11, 14)))
        witness = request("kempner-mahler", base=2, c=2, d=57, width=2)
        self.assertEqual(witness["exact_normality_order"], 1)
        self.assertEqual(witness["word_extrema"][0], (Fraction(68, 567), Fraction(166, 567)))
        self.assertEqual(witness["word_extrema"][1], (Fraction(235, 1134), Fraction(431, 1134)))
        self.assertEqual(witness["discrepancy_maximum"], Fraction(202, 567))
        zero = request("kempner-mahler", base=2, c=2, d=3, m=3)
        self.assertEqual(zero["head_cycle"], [0])
        self.assertEqual(zero["discrepancy_minimum"], 1)
        with self.assertRaisesRegex(ValueError, "coprime"):
            request("kempner-mahler", base=2, c=2, d=4)

    def test_phase42_resource_limits(self):
        cases = (
            ("dyadic-packet", {"indices": list(range(1, 4098))}, "4096 terms"),
            ("dyadic-packet", {"indices": [100_001]}, "maximum index"),
            ("stern-residues", {"modulus": 100_001}, "specific residue"),
            # The head cycle has 243 rows, giving 243 * 243 * 17 bits in the budget estimate.
            ("kempner-mahler", {"base": 242, "c": 100_000, "d": 243}, "vertex bit size"),
        )
        for action, spec, reason in cases:
            with self.subTest(action=action, reason=reason):
                with self.assertRaisesRegex(synthesis.SearchLimit, reason):
                    synthesis.PHASE42_OPERATIONS[action](spec)
                result = request(action, **spec)
                self.assertEqual(result["status"], "incomplete_search")
                self.assertIn(reason, result["reason"])

    def test_phase42_cli_smoke_and_zero_float_audit(self):
        cases = {
            "log-identity": self.CC01,
            "log-pareto": {"left": self.CC01, "right": self.CC01},
            "log-dual": {"matrix": [[1], [1]], "rhs": [1, 0], "dual": [1, -1]},
            "dyadic-packet": {"indices": [3, 12]},
            "quadratic-word-law": {"base": 2, "d": 1, "width": 2, "streams": [self.stream(1, 0, 0, 1)]},
            "coupled-recoding": {"positive": [1, 2], "negative": [2, 1]},
            "stern-residues": {"modulus": 4},
            "kempner-mahler": {"base": 2, "c": 2, "d": 37, "width": 2},
        }
        self.assertEqual(set(cases), set(synthesis.PHASE42_OPERATIONS))
        self.assertEqual(synthesis.audit_exact_sources()["action_count"], 32)
        script = Path(synthesis.__file__)
        direct = [sys.executable, "-B", str(script)]
        routed = [sys.executable, "-B", str(script.with_name("research_tools.py")), "synthesis"]
        with TemporaryDirectory() as directory:
            path = Path(directory) / "input.json"
            for name, spec in cases.items():
                with self.subTest(name=name):
                    path.write_text(json.dumps(spec), encoding="utf-8")
                    actual = subprocess.check_output(routed + [name, str(path)], text=True, encoding="utf-8")
                    self.assertEqual(actual, subprocess.check_output(direct + [name, str(path)],
                                                                     text=True, encoding="utf-8"))
                    self.assertEqual(json.loads(actual)["status"], "verified")
            path.write_text('{"modulus": 4.0}', encoding="utf-8")
            proc = subprocess.run(routed + ["stern-residues", str(path)], capture_output=True, text=True)
            self.assertEqual(proc.returncode, 2)
            self.assertIn("non-integer JSON number", proc.stderr)


if __name__ == "__main__":
    unittest.main()
