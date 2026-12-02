"""Controlled Phase 38–39 corpus. Exact values alone cannot certify a proof route."""

import ast
from fractions import Fraction
from itertools import combinations, product
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

import representation_synthesis as synthesis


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
        source = Path(synthesis.__file__).read_text(encoding="utf-8")
        tree = ast.parse(source)
        for node in ast.walk(tree):
            if isinstance(node, ast.Constant):
                self.assertNotIn(type(node.value), {float, complex}, getattr(node, "lineno", None))
            self.assertNotIsInstance(node, ast.Div)
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
                self.assertNotIn(node.func.id, {"float", "complex", "round", "eval", "exec", "__import__"})
            if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
                if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                    self.assertIsInstance(node.left, ast.Call)
                    self.assertEqual(node.left.func.id, "Fraction")
            if isinstance(node, ast.Import):
                self.assertLessEqual({a.name for a in node.names}, {"json", "re", "tomllib"})
            if isinstance(node, ast.ImportFrom) and node.module == "math":
                names = {alias.name for alias in node.names}
                self.assertLessEqual(names, {"factorial", "gcd", "isqrt", "lcm", "prod"})
            if isinstance(node, ast.ImportFrom):
                self.assertIn(node.module, {"collections", "fractions", "functools", "itertools", "math", "pathlib"})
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


if __name__ == "__main__":
    unittest.main()
