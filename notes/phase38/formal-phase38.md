# Phase 38 · Wave II · Representation synthesis in Lean

**Evidence: Kernel-verified.** [`NormalityChecker.RepresentationSynthesis`](../../NormalityChecker/RepresentationSynthesis.lean)
contains 29 named theorems and five definitions. Lean exposes four additional public equation
theorems for those definitions, bringing the module's public theorem count to 33 in the audit.
The main library imports the module, and [`Audit.lean`](../../Audit.lean) explicitly prints the
axioms for all 33 theorems and checks the repository-wide allowlist.

Cross-model review is not independent human peer review.

## Finite discrepancy budgets

Write *D*ₙ(*x*) for the extreme interval discrepancy of the first *N* radix-*b* shifts of *x*.
The translation deficit is τₙ(*z*) = 1 − *D*ₙ(*z*). The first three bounds compose before
the finite head is estimated term by term. The orbit bound allows the first *m* shifts to
project across the circle seam.
[Wave I E4](w1-discrepancy-remainder-sol.md#1-e4--exact-finite-and-moving-discrepancy-budgets)

- [`translation_deficit_add_le`, line 23](../../NormalityChecker/RepresentationSynthesis.lean#L23) proves subadditivity of τₙ at positive cutoffs.
- [`sum_translation_deficit_le`, line 30](../../NormalityChecker/RepresentationSynthesis.lean#L30) bounds the deficit of any finite sum by the sum of its deficits.
- [`grouped_remainder_budget`, line 42](../../NormalityChecker/RepresentationSynthesis.lean#L42) bounds the absolute discrepancy change from adding a head and remainder by their two deficits.
- [`finite_remainder_budget`, line 49](../../NormalityChecker/RepresentationSynthesis.lean#L49) replaces the grouped head deficit with the sum of the individual head deficits.
- [`radixDiscrepancy_add_sum_remainder_le`, line 57](../../NormalityChecker/RepresentationSynthesis.lean#L57) gives the one-sided upper bound for the discrepancy of the final sum.
- [`translation_deficit_le_of_segment`, line 66](../../NormalityChecker/RepresentationSynthesis.lean#L66) bounds τₙ by the length of any real segment containing the first *m* unwrapped points plus (*N* − *m*)/*N*.
- [`translation_deficit_le_first_orbit`, line 100](../../NormalityChecker/RepresentationSynthesis.lean#L100) supplies the segment of length (*b*<sup>*m*−1</sup> − 1)|*r*| for *b* ≥ 1 and 1 ≤ *m* ≤ *N*, and caps the bound at one.
- [`radixDiscrepancy_change_le_first_orbit`, line 126](../../NormalityChecker/RepresentationSynthesis.lean#L126) applies the same first-orbit bound to the absolute discrepancy change from adding *r* at any origin.

## Abstract information geometry and packing

These statements work in an additive commutative group with a real-valued functional Δ.
Symmetry and subadditivity give the distance identities. The zero-distance equivalence
also uses Δ(0) = 0. The lower-dimension conclusion assumes the mixed comparison inequality
for the decompositions at hand.
[Wave I E6–E7](w1-discrepancy-remainder-sol.md#3-e6--information-and-discrepancy-geometry) ·
[Independent Wave I E5–E7](w1-collective-remainder-sonnet.md)

- [`information_dist_comm`, line 140](../../NormalityChecker/RepresentationSynthesis.lean#L140) proves symmetry of Δ(*x* − *y*).
- [`information_dist_triangle`, line 144](../../NormalityChecker/RepresentationSynthesis.lean#L144) proves the triangle inequality.
- [`information_cost_nonneg`, line 149](../../NormalityChecker/RepresentationSynthesis.lean#L149) derives nonnegativity from the normalized symmetric subadditive hypotheses.
- [`information_kernel_equivalence`, line 157](../../NormalityChecker/RepresentationSynthesis.lean#L157) proves that zero distance is an equivalence relation.
- [`information_approximation_lower`, line 168](../../NormalityChecker/RepresentationSynthesis.lean#L168) proves Δ(*y*) − Δ(*z*) ≤ Δ(*x*) when *x* = *y* + *z*.
- [`full_dimension_of_iInf_cost_zero`, line 178](../../NormalityChecker/RepresentationSynthesis.lean#L178) forces lower dimension one under the mixed comparison, the head dimensions one, the bound dim(*x*) ≤ 1, and an infimum of zero for the tail costs.
- [`separated_heads_tail_cost`, line 194](../../NormalityChecker/RepresentationSynthesis.lean#L194) proves that separation at least γ forces a combined tail cost of at least γ for every distinct pair.
- [`small_tail_indices_subsingleton`, line 210](../../NormalityChecker/RepresentationSynthesis.lean#L210) proves that at most one tail cost is strictly below γ/2.

## Signed regroupings and factorial obstruction

Cutoffs count terms from zero in the open-state lemmas. With the paper's positive indices,
coordinate *m* in Lean corresponds to coordinate *m* + 1 in the paper. The prime delay
and factorial theorems use the positive series indices directly. A rational is dyadic
when its reduced denominator divides a power of two.
[Wave I A1, D1 and F1](w1-shell-regrouping-sonnet.md) ·
[Wave I partition and delay analysis](w1-partitions-sol.md)

- [`open_state_conservation`, line 231](../../NormalityChecker/RepresentationSynthesis.lean#L231) telescopes finite signed releases in any additive commutative group. It applies to coefficient vectors and rational values.
- [`open_state_coordinate_conservation`, line 243](../../NormalityChecker/RepresentationSynthesis.lean#L243) gives the exact released weight at coordinate *m* as its initial contribution minus its open weight.
- [`open_state_release_isDyadic`, line 252](../../NormalityChecker/RepresentationSynthesis.lean#L252) proves each release dyadic when all completed values are dyadic.
- [`prime_completion_delay`, line 270](../../NormalityChecker/RepresentationSynthesis.lean#L270) shows that a dyadic signed block with prime-index coefficient nonzero modulo an odd prime *p* contains a multiple of *p* at least 2*p*. Its maximum is therefore at least 2*p*.
- [`oddPart_dvd_last_factorial_coeff`, line 320](../../NormalityChecker/RepresentationSynthesis.lean#L320) proves that the odd part of the maximal index divides its coefficient after clearing the factorial denominators.
- [`last_factorial_index_eq_pow_two`, line 386](../../NormalityChecker/RepresentationSynthesis.lean#L386) specializes to last coefficient +1, forcing the maximal index to be a power of two (the remaining power-of-two cases $M = 4, 8, \dots$ of `SY-15` remain **Paper proof**).

## CR-07 power-of-two cutoffs

For *i* < *j*, the difference of the ordered heads through 2<sup>*i*</sup> and 2<sup>*j*</sup>
uses indices in (2<sup>*i*</sup>, 2<sup>*j*</sup>] excluding multiples of 3. The highest
index is the only multiple of 2<sup>*j*</sup> there. Scaling a phase coefficient by
2<sup>*j*</sup> leaves its top contribution odd modulo two, while all earlier contributions
are even. Applying the existing finite nonresonance criterion gives a binary-normal
difference.
[Wave I CR-07 deduction](w1-discrepancy-remainder-sol.md#4-e7--nested-decompositions-and-packing)

- [`valuation_of_unique_maximal_index`, line 404](../../NormalityChecker/RepresentationSynthesis.lean#L404) proves nonvanishing and the exact valuation for any finite index set with a unique maximal 2-adic exponent, an odd numerator at that index, and odd additional denominator factors. After scaling, the reduced numerator and denominator are both odd.
- [`cutoff_resonance_valuation`, line 508](../../NormalityChecker/RepresentationSynthesis.lean#L508) gives valuation −*j* and the odd numerator and denominator of the scaled rational in every CR-07 phase.
- [`cutoff_difference_binary_normal`, line 555](../../NormalityChecker/RepresentationSynthesis.lean#L555) proves binary normality of the larger ordered head minus the smaller one.
- [`cutoff_heads_asymDist`, line 589](../../NormalityChecker/RepresentationSynthesis.lean#L589) shows that distinct heads have maximal asymptotic discrepancy distance one.
- [`cutoff_tails_asymDist_subsingleton`, line 615](../../NormalityChecker/RepresentationSynthesis.lean#L615) applies the packing bound in asymptotic discrepancy distance to the complementary tails of any common sum *x* (for example ln 2 via the CR-07 series identity, which lies outside this module).

## Base-b Vacca–Addison identity

Lean writes *m* = *M* − 1 in the Wave I identity. The base-*b* adjustment at index *n*
equals (−1 + *b*·[*b* divides *n*])/*n*. The resulting series includes the zero contribution
at *n* = 1. The harmonic extrapolant is (*m* + 1)*H* at *b*<sup>*m*</sup> minus *mH*
at *b*<sup>*m*+1</sup>.
[Wave I G2](w1-classical-scan-sonnet.md) ·
[Exact rational comparison in the Wave I checker](../../scripts/phase38_classical_scan_sonnet.py#L671)

- [`vaccaAddison_harmonic_sub_one`, line 717](../../NormalityChecker/RepresentationSynthesis.lean#L717) proves the Abel summation identity at *b*<sup>*m*+1</sup> − 1 in terms of the harmonic numbers with the two endpoints omitted.
- [`vaccaAddison_harmonic_identity`, line 735](../../NormalityChecker/RepresentationSynthesis.lean#L735) restores the endpoints and proves the exact correction (*m* − *b*(*m* + 1))/*b*<sup>*m*+1</sup> for all integer bases *b* ≥ 2.

## Generated equation theorems

The declarations below are the defining equations generated by Lean. The links point to the
corresponding definitions.

- [`cutoffHead.eq_1`, line 551](../../NormalityChecker/RepresentationSynthesis.lean#L551) unfolds the CR-07 head as the sum of components through 2<sup>*j*</sup> excluding multiples of 3.
- [`vaccaAdjustment.eq_1`, line 640](../../NormalityChecker/RepresentationSynthesis.lean#L640) unfolds the unweighted Vacca–Addison summand.
- [`vaccaAddison.eq_1`, line 644](../../NormalityChecker/RepresentationSynthesis.lean#L644) unfolds the Vacca–Addison partial sum with the base-*b* floor logarithm.
- [`harmonicExtrapolant.eq_1`, line 648](../../NormalityChecker/RepresentationSynthesis.lean#L648) unfolds the two-harmonic-number extrapolant.

## Not formalized (remains paper proof)

- The finite budgets are available pointwise at any cutoff. The countable limit transfer, moving-cutoff rates, sharpness examples, and dictionary/entropy estimates remain in the Wave I proofs. Binary normality of log 2 via moving CR-07 cutoffs is **Conditional** on the necessary discrepancy estimates. Binary normality of log 2 itself remains **Open**. [Discrepancy and countable remainders](w1-discrepancy-remainder-sol.md)
- The finite-state dimension and entropy instantiations of the abstract geometry remain **Paper proof**, with the external inputs identified in their sources. These include the digit carry entropy inequalities and finite-state dimension bounds for the CR-07 tails. The concrete Lean packing statement uses asymptotic discrepancy distance. [Collective remainder theory](w1-collective-remainder-sonnet.md)
- The full classification of infinite signed regroupings, the existence step from Theorem A1(2) ensuring some block carries $c_p \not\equiv 0 \pmod p$ for `prime_completion_delay`, the sharp completion schedule using the ray transducer, the sparse unfinished-state bounds, and the power-of-two maximal-index cases $M = 4, 8, \dots$ of `SY-15` remain **Paper proof**. The finite block-delay and maximal-index odd-part divisibility obstructions are the results verified here. [Shell regrouping](w1-shell-regrouping-sonnet.md)
- The analytic Euler–Mascheroni bracket and the wider top-shell obstructions remain in Wave I. The formal Vacca–Addison theorem concerns finite rational sums. The classical scans, rewrite grammar, and finite checker results retain their original evidence labels. [Classical scan](w1-classical-scan-sonnet.md) · [Rewrite grammar](w1-rewrite-log2-sonnet.md)

## Hail verification

The checks ran over SSH on Hail using Lean 4.36.0 from `lean-toolchain`.

- `lake build` exited 0 with zero errors and zero warnings. Its final line was `Build completed successfully (8862 jobs).`
- `lake env lean Audit.lean` exited 0. The output below is the exact section printed for the new module, followed by the repository-wide count. The full allowlist check accepted all 3320 public theorem declarations.
- `lake env leanchecker NormalityChecker.RepresentationSynthesis` exited 0 and produced no output.

```text
'NormalityChecker.RepresentationSynthesis.translation_deficit_add_le' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.RepresentationSynthesis.sum_translation_deficit_le' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.RepresentationSynthesis.grouped_remainder_budget' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.RepresentationSynthesis.finite_remainder_budget' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.RepresentationSynthesis.radixDiscrepancy_add_sum_remainder_le' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.RepresentationSynthesis.translation_deficit_le_of_segment' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.RepresentationSynthesis.translation_deficit_le_first_orbit' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.RepresentationSynthesis.radixDiscrepancy_change_le_first_orbit' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.RepresentationSynthesis.information_dist_comm' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.RepresentationSynthesis.information_dist_triangle' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.RepresentationSynthesis.information_cost_nonneg' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.RepresentationSynthesis.information_kernel_equivalence' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.RepresentationSynthesis.information_approximation_lower' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.RepresentationSynthesis.full_dimension_of_iInf_cost_zero' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.RepresentationSynthesis.separated_heads_tail_cost' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.RepresentationSynthesis.small_tail_indices_subsingleton' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.RepresentationSynthesis.open_state_conservation' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.RepresentationSynthesis.open_state_coordinate_conservation' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.RepresentationSynthesis.open_state_release_isDyadic' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.RepresentationSynthesis.prime_completion_delay' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.RepresentationSynthesis.oddPart_dvd_last_factorial_coeff' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.RepresentationSynthesis.last_factorial_index_eq_pow_two' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.RepresentationSynthesis.valuation_of_unique_maximal_index' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.RepresentationSynthesis.cutoff_resonance_valuation' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.RepresentationSynthesis.cutoff_difference_binary_normal' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.RepresentationSynthesis.cutoff_heads_asymDist' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.RepresentationSynthesis.cutoff_tails_asymDist_subsingleton' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.RepresentationSynthesis.vaccaAddison_harmonic_sub_one' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.RepresentationSynthesis.vaccaAddison_harmonic_identity' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.RepresentationSynthesis.cutoffHead.eq_1' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.RepresentationSynthesis.vaccaAdjustment.eq_1' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.RepresentationSynthesis.vaccaAddison.eq_1' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.RepresentationSynthesis.harmonicExtrapolant.eq_1' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
Auditing 3320 public theorem declarations.
```
