# Phase 45 formal theorem map

[DiscoveryIntegration.lean](../../NormalityChecker/DiscoveryIntegration.lean) has **61 authored public theorems**, **seven public definitions** and **four generated `.eq_1` equations**. The [72 public audit entries](../../Audit.lean#L5-L76) cover all three groups. There are **161 private or internal declarations**, comprising 25 private theorems, one private definition (`packedDigitSum`) and 135 auxiliary proof constants. Sections in the Lean file do not introduce namespaces. Every name below is relative to `NormalityChecker.DiscoveryIntegration`. Generated equations link to their defining lines.

## Hail audit receipts

R9 audited `86559eb` over SSH on Hail. The commands and counts below are recorded in the [R9 audit](r9-review-lean-sonnet.md).

- `lake build NormalityChecker.DiscoveryIntegration NormalityChecker` exited 0 after 8,876 jobs. The two modules rebuilt in 8.1 s and 1.4 s, with zero warnings or errors.
- `lake env lean Audit.lean` exited 0. It reported 3,899 public declarations project-wide, 191 private or internal declarations in `ArithmeticOptimization`, and 72 public plus 161 private or internal declarations in `DiscoveryIntegration`. The latter module had zero generated `brecOn` declarations. The audit found zero `sorryAx`, `Lean.ofReduceBool` or `Lean.trustCompiler` occurrences. The permitted axioms were `propext`, `Classical.choice` and `Quot.sound`.
- `lake env leanchecker NormalityChecker.DiscoveryIntegration` exited 0 with empty output. The repeat with `--fresh` also exited 0 with empty output.

The documentation repair `31b2dbb` changed source positions. All links below use `d008c23`, which contains the repaired Lean source. The [blueprint's separate Hail validation](w4-synthesis-registry-blueprint-sol.md#blueprint-validation) records a full 8,876-job build, a successful audit and kernel replay after the repair, and 3,112 named public theorems and lemmas after index regeneration. Cross-provider AI review is not independent human peer review.

## Scope of the formal results

- **GF-357, R9 M1.** Endpoint, limiting and Walsh lemmas work on supplied arrays. The written proof instantiates them on greedy sliding-word defects and gives the minimality claim. **GF-358** directly proves the multiplier-five example for actual greedy word frequencies. [Order-extension proof](w1-de-order-classical-sol.md)
- **GF-379, R9 M2.** Lean handles finite differences, relation visibility and the displayed algebraic expressions. Identification of those expressions with chamber volumes and the resulting order classifications uses the written argument. [Polynomial-phase proof](w1-hj-phases-chains-sol.md)
- **GF-384 and GF-385.** Lean verifies the greedy reflection and simple nonnormality for radix at least three or initial period at least three. GF-385 cites GF-384's reflection as an ingredient. The binary initial-period-two conclusion, limiting word laws and discrepancy convergence use the written proof. [Chain proof](w1-hj-phases-chains-sol.md) · [Candidate L v2](../../papers/candidate-l-divisibility-chain-v2/README.md)
- **GF-363 and GF-366.** The actual ternary Stoneham split and the factorial carry and tail inequalities give exact inputs to the written arguments. Ternary normality of the binary Stoneham number and irrationality in Erdős #68 remain open. [Named-problem proof](w1-o1-open-problems-sol.md) · [Wave III](w3-escalation-named-targets-sol.md)

## Declaration ownership

The [Wave IV blueprint](w4-synthesis-registry-blueprint-sol.md#lean-ownership-census) allocates each declaration to one registry record. Four auxiliary lemmas are marked below. Each supplies an interface for the indicated result and is outside its registry proof-level Lean list.

### GF-347 · Exit carries recover signed logarithm wrap durations

- [floor_with_tail](../../NormalityChecker/DiscoveryIntegration.lean#L26) (Theorem)
- [positive_wrap_duration_from_exit](../../NormalityChecker/DiscoveryIntegration.lean#L81) (Theorem)

### GF-348 · Squared-logarithmic unwrapped mass for the binary logarithm

- [wrap_run_lower_bound](../../NormalityChecker/DiscoveryIntegration.lean#L101) (Theorem)

### GF-349 · Exact digit sums for radix forcings

- [forced_digit_sum](../../NormalityChecker/DiscoveryIntegration.lean#L45) (Theorem)

### GF-351 · Odd-denominator Taylor recurrence and guarded digit words

- [guarded_word_interval](../../NormalityChecker/DiscoveryIntegration.lean#L127) (Theorem)
- [oddCutoff](../../NormalityChecker/DiscoveryIntegration.lean#L151) (Definition)
- [oddCutoff.eq_1](../../NormalityChecker/DiscoveryIntegration.lean#L151) (Generated equation)
- [odd_cutoff_step](../../NormalityChecker/DiscoveryIntegration.lean#L179) (Theorem)
- [odd_cutoff_surjective_positive](../../NormalityChecker/DiscoveryIntegration.lean#L220) (Theorem)
- [odd_cutoff_repeated_iff](../../NormalityChecker/DiscoveryIntegration.lean#L249) (Theorem)
- [odd_cutoff_fibre_at_most_two](../../NormalityChecker/DiscoveryIntegration.lean#L283) (Theorem)
- [odd_residue_update](../../NormalityChecker/DiscoveryIntegration.lean#L288) (Theorem)
- [guarded_word_weight_sum](../../NormalityChecker/DiscoveryIntegration.lean#L1421) (Theorem)

### GF-352 · Protected odd residues permit every short cylinder

- [protected_residue_exclusion](../../NormalityChecker/DiscoveryIntegration.lean#L556) (Auxiliary theorem)

### GF-353 · Finite and countable collective carry transfer

- [collective_threshold](../../NormalityChecker/DiscoveryIntegration.lean#L402) (Theorem)
- [collective_digit_transfer](../../NormalityChecker/DiscoveryIntegration.lean#L425) (Theorem)
- [finite_collective_carry](../../NormalityChecker/DiscoveryIntegration.lean#L435) (Theorem)
- [signedPhase](../../NormalityChecker/DiscoveryIntegration.lean#L450) (Definition)
- [signedPhase.eq_1](../../NormalityChecker/DiscoveryIntegration.lean#L450) (Generated equation)
- [countable_collective_carry](../../NormalityChecker/DiscoveryIntegration.lean#L472) (Theorem)
- [binary_collective_balance_iff](../../NormalityChecker/DiscoveryIntegration.lean#L511) (Theorem)

### GF-354 · Weighted finite-ray reset classification

- [weighted_reset_conservation](../../NormalityChecker/DiscoveryIntegration.lean#L529) (Auxiliary theorem)

### GF-357 · Minimal endpoint obligations for extending a digit law

- [endpoint_order_extension](../../NormalityChecker/DiscoveryIntegration.lean#L622) (Theorem)
- [walsh_order_extension](../../NormalityChecker/DiscoveryIntegration.lean#L641) (Theorem)
- [endpoint_order_extension_limit](../../NormalityChecker/DiscoveryIntegration.lean#L1575) (Theorem)

### GF-358 · Irrational binary order lift by multiplication by five

- [binary_multiplier_five_witness](../../NormalityChecker/DiscoveryIntegration.lean#L673) (Theorem)

### GF-360 · Narrow binary enclosures lose at most one transition

- [binaryTransitionIndex](../../NormalityChecker/DiscoveryIntegration.lean#L302) (Definition)
- [binary_transition_iff_odd_index](../../NormalityChecker/DiscoveryIntegration.lean#L307) (Theorem)
- [narrow_enclosure_unique_transition](../../NormalityChecker/DiscoveryIntegration.lean#L339) (Theorem)
- [narrow_enclosure_transition_count](../../NormalityChecker/DiscoveryIntegration.lean#L1442) (Theorem)

### GF-363 · Exact ternary carry formula for the binary Stoneham number

- [stonehamDen](../../NormalityChecker/DiscoveryIntegration.lean#L716) (Definition)
- [stonehamDen.eq_1](../../NormalityChecker/DiscoveryIntegration.lean#L716) (Generated equation)
- [reciprocal_prefix_step](../../NormalityChecker/DiscoveryIntegration.lean#L719) (Theorem)
- [stoneham_den_step](../../NormalityChecker/DiscoveryIntegration.lean#L730) (Theorem)
- [cross_radix_clearance](../../NormalityChecker/DiscoveryIntegration.lean#L740) (Theorem)
- [cross_radix_word_carry](../../NormalityChecker/DiscoveryIntegration.lean#L750) (Theorem)
- [stoneham_23_ternary_split](../../NormalityChecker/DiscoveryIntegration.lean#L773) (Theorem)
- [stoneham_23_prefix_numerator](../../NormalityChecker/DiscoveryIntegration.lean#L1539) (Theorem)
- [stoneham_23_actual_ternary_split](../../NormalityChecker/DiscoveryIntegration.lean#L1629) (Theorem)

### GF-365 · Power-saving discrepancy in cross-radix Stoneham windows

- [geometric_tail_window](../../NormalityChecker/DiscoveryIntegration.lean#L798) (Auxiliary theorem)

### GF-366 · One-sided factorial carry corridor for Erdős problem 68

- [factorial_reciprocal_correction](../../NormalityChecker/DiscoveryIntegration.lean#L823) (Theorem)
- [mixed_radix_carry](../../NormalityChecker/DiscoveryIntegration.lean#L834) (Theorem)
- [factorialHead](../../NormalityChecker/DiscoveryIntegration.lean#L849) (Definition)
- [factorial_head_step](../../NormalityChecker/DiscoveryIntegration.lean#L854) (Theorem)
- [factorial_digit_carry](../../NormalityChecker/DiscoveryIntegration.lean#L875) (Theorem)
- [factorial_carry_corridor](../../NormalityChecker/DiscoveryIntegration.lean#L894) (Theorem)
- [factorial_tail_budget](../../NormalityChecker/DiscoveryIntegration.lean#L1328) (Theorem)

### GF-370 · Ternary lifting and lag constraints for powers of two

- [ternary_lift_multiplier](../../NormalityChecker/DiscoveryIntegration.lean#L564) (Theorem)
- [ternary_lift_digit](../../NormalityChecker/DiscoveryIntegration.lean#L585) (Theorem)
- [ternary_three_lifts_excluded](../../NormalityChecker/DiscoveryIntegration.lean#L591) (Theorem)
- [erdos406_ternary_lag](../../NormalityChecker/DiscoveryIntegration.lean#L1493) (Theorem)

### GF-371 · Exhaustive ternary exclusion through exponent one hundred thousand

- [finite_certificate_excludes](../../NormalityChecker/DiscoveryIntegration.lean#L542) (Auxiliary theorem)

### GF-379 · Polynomial-phase orders in quadratic and ternary cubic cases

- [quadratic_phase_difference](../../NormalityChecker/DiscoveryIntegration.lean#L1103) (Theorem)
- [cubic_phase_difference](../../NormalityChecker/DiscoveryIntegration.lean#L1110) (Theorem)
- [quadratic_relation_visible_iff](../../NormalityChecker/DiscoveryIntegration.lean#L1117) (Theorem)
- [cubic_relation_visible_iff](../../NormalityChecker/DiscoveryIntegration.lean#L1131) (Theorem)
- [ternary_cubic_visible_relation](../../NormalityChecker/DiscoveryIntegration.lean#L1149) (Theorem)
- [quadraticFourExcess](../../NormalityChecker/DiscoveryIntegration.lean#L1164) (Definition)
- [binary_quadratic_exceptional_phases](../../NormalityChecker/DiscoveryIntegration.lean#L1170) (Theorem)
- [binary_quadratic_five_obstruction](../../NormalityChecker/DiscoveryIntegration.lean#L1212) (Theorem)
- [ternary_cubic_chamber_obstruction](../../NormalityChecker/DiscoveryIntegration.lean#L1222) (Theorem)

### GF-384 · Greedy Lambert reflection and kernel-verified simple nonnormality

- [chainLambert](../../NormalityChecker/DiscoveryIntegration.lean#L913) (Definition)
- [chainLambert.eq_1](../../NormalityChecker/DiscoveryIntegration.lean#L913) (Generated equation)
- [lambert_chain_greedy_prefix](../../NormalityChecker/DiscoveryIntegration.lean#L979) (Theorem)
- [lambert_chain_zero_carry_reflection](../../NormalityChecker/DiscoveryIntegration.lean#L1067) (Theorem)
- [lambert_chain_digit_recursion](../../NormalityChecker/DiscoveryIntegration.lean#L1075) (Theorem)
- [lambert_chain_low_counter](../../NormalityChecker/DiscoveryIntegration.lean#L1602) (Theorem)
- [lambert_chain_simply_nonnormal_of_radix_or_initial_period](../../NormalityChecker/DiscoveryIntegration.lean#L1871) (Theorem)

### GF-389 · Finite-cycle rational Markov discrepancy and exact-order disjunctivity

- [rational_cycle_value](../../NormalityChecker/DiscoveryIntegration.lean#L1233) (Theorem)
- [finite_markov_optimum_unique](../../NormalityChecker/DiscoveryIntegration.lean#L1275) (Theorem)
- [rational_discrepancy_from_extrema](../../NormalityChecker/DiscoveryIntegration.lean#L1299) (Theorem)
- [finite_markov_policy_rational](../../NormalityChecker/DiscoveryIntegration.lean#L1646) (Theorem)

## Records with no owned declaration

GF-350, GF-355, GF-356, GF-359, GF-361, GF-362, GF-364, GF-367, GF-368, GF-369, GF-372, GF-373, GF-374, GF-375, GF-376, GF-377, GF-378, GF-380, GF-381, GF-382, GF-383, GF-385, GF-386, GF-387, GF-388, GF-390, GF-391, GF-392, GF-393, GF-394, GF-395, GF-396, GF-397, GF-398, GF-399, GF-400, GF-401.
