# Phase 46 formal consolidation

The two new Lean modules assign 47 authored public declarations to five canonical result IDs. [CrossRadixStoneham](../../NormalityChecker/CrossRadixStoneham.lean) contributes 16 theorems and three definitions. [DigitRecurrenceConsolidation](../../NormalityChecker/DigitRecurrenceConsolidation.lean) contributes 19 theorems and nine definitions. The [root import](../../NormalityChecker.lean#L191) and [axiom sweep](../../Audit.lean#L1803) include both modules. Generated equations are included in the audit census. The theorem directory and registry theorem arrays include the 35 authored theorems. The coverage map also lists the 12 authored definitions. [Wave IV partition](w4-synthesis-registry-blueprint-sol.md#4-lean-declaration-partition-and-formalization-coverage)

## What the kernel establishes

- **GF-365 · Lean-supported paper proof.** For the classical Stoneham value α(b,c), take B = bᵖr with b,c ≥ 2, p,r ≥ 1 and r < b^(p(c−1)). If c has a divisor u > 1 coprime to B, the kernel bounds upper discrepancy by D = c log_B(r)/(c−1) < 1 and each length-L greedy word liminf by (1−D)/Bᴸ from below. This gives α(2,3) in B = 5·2ᵖ for p ≥ 2 and α(3,5) in base 6 with D < 1/2. The general qualitative cleared-window theorem uses supplied eventual clearance and gives lower and upper interval frequencies. The time-Fourier results verify the energy, unit and reduced-cycle estimates and the incomplete exponential-sum bound. The qualitative proof uses a separate fixed-support orbit estimate. The all-prefix power saving, quantitative interval completion and cycle-grid bias, matched endpoint perturbation, general valuation threshold and quantitative upper word-frequency coefficient are written deductions. [L1 proof map](w1-l1-lean-stoneham-sol.md) · [Candidate N](../../papers/candidate-n-cross-radix-stoneham-v1/paper.tex)
- **GF-322 · Lean-supported paper proof.** The transition-cylinder equivalence for actual binary digits is kernel-verified, now in both orientations. The lower mean distance and guarded rational-window criteria remain written. The target-specific odd-residue density for ln 2 remains open. [L2 proof map](w1-l2-lean-consolidation-sol.md)
- **GF-364 · Lean-supported paper proof.** Lean proves the exact ternary split, the two-pair lower-frequency criterion and its discrepancy bound, and the Hamming limits for greedy reals and ternary streams under the stated hypotheses. For α(2,3) the density-zero mismatch still comes from the written exact-carry and ST-10 separation argument. ST-10 uses the Schmidt–Schlickewei Subspace Theorem as External input. The two positive lower defect densities on the actual orbit remain open. [L2 proof map](w1-l2-lean-consolidation-sol.md) · [Ternary extensions](w3-escalation-sol.md)
- **GF-384 · Kernel-verified.** For every radix b ≥ 2 and strictly increasing divisible periods with a₀ ≥ 2, the actual reciprocal Lambert sum is simply nonnormal. In the binary case a₀ = 2 its ones frequency through a_(4+4m) is at least 1/2 + 37/(225a₄). Lean indexes from zero, so the manuscript writes a₁ and a₅. [L2 proof map](w1-l2-lean-consolidation-sol.md) · [Written proof](../../papers/candidate-l-divisibility-chain-v2/paper.tex)
- **GF-385 · Lean-supported paper proof.** The existing greedy-prefix and digit-recursion theorems support the written atomless limit, arbitrary-prefix counts, exact word laws and ordinary and polynomial-weight discrepancy convergence. Computing the frequencies uses an oracle for the chain and becomes ordinary computation for computable chains (BA-204). The new GF-384 theorem is linked from GF-385 and canonically assigned to GF-384. GF-385 retains the earlier DiscoveryIntegration digit recursion, greedy prefix and nonnormality of radix or initial period at least three in its coverage array. [S0 reconstruction](s0-audit-phase45-sol.md) · [Written proof](../../papers/candidate-l-divisibility-chain-v2/paper.tex)
- **GF-404 · Kernel-verified.** Disjoint windows with contained starts add to a global word-count bound. Under the actual-window hypotheses, one hit per window gives infinite occurrence and local lower frequency p with lower coverage ρ and negligible boundary gives global liminf at least ρp. [L2 proof map](w1-l2-lean-consolidation-sol.md)
- **GF-405 · Kernel-verified.** Rational pointwise dual certificates establish stationary digit mass under the feasible-row assumptions and a greedy-orbit liminf under corresponding asymptotic row hypotheses. The separate missing-digit cardinality is exactly (b−1)ᵏ. The rows for open classical cases remain mathematical obligations. [L2 proof map](w1-l2-lean-consolidation-sol.md)

## Hail receipt at R5

R5 used Lean 4.36.0 on Hail over SSH with the two modules, root import and audit source at the integrated Track L snapshot in `14c0f50`. The receipt records the exact LF blob hashes and replays from a throwaway baseline checkout.

- Targeted `lake build NormalityChecker.CrossRadixStoneham NormalityChecker.DigitRecurrenceConsolidation NormalityChecker` exited zero after 8,880 jobs, with no warnings.
- `lake env lean Audit.lean` exited zero. The audit counted 3,950 public declarations overall. The two modules contributed 21 public and 80 private or internal names, and 30 public and 158 private or internal names, respectively. Each public count includes two generated equations. L2's 35 public receipts additionally include five imported-definition equations that receive no new assignment.
- All 51 audited public names from the two modules use only `propext`, `Classical.choice` and `Quot.sound` or a subset. The audit output had no `sorryAx`, `Lean.ofReduceBool` or `Lean.trustCompiler` and the `brecOn` guard passed. The full-output validator accepted 4,540 census lines and rejected injected forbidden axioms and truncation.
- Both `lake env leanchecker NormalityChecker.CrossRadixStoneham` and `lake env leanchecker NormalityChecker.DigitRecurrenceConsolidation` exited zero with empty output. The audit and those receipts apply to these modules. The final integrated release receipt follows the combined Hail and GitHub Actions gate.

[R5 command and hash receipt](r5-review-lean-sonnet.md#1-hail-replay-lean-4360-over-ssh--o-batchmodeyes-hail-no-wsl) · [R5 findings](r5-review-lean-sonnet.md#3-findings)

## Coverage checkpoint

The [coverage data](../../docs/atlas/formalization-coverage.toml) after Wave IV integration is specified to contain 104 rows: 11 complete, 20 partial and 73 unformalized. GF-384 changes scope at complete coverage. GF-404 and GF-405 enter as complete. GF-322, GF-364, GF-365 and GF-385 retain partial status with revised gaps. The other 38 Wave IV entries enter unformalized, with the finite certificates distinguished from the infinite headline obligations. The generated theorem directory will pick up the named theorems in the combined run. Cross-provider AI review is not independent human peer review. [Exact coverage fields](w4-synthesis-registry-blueprint-sol.md#coverage-records)

## Canonical declaration partition

### GF-365 · `CrossRadixStoneham`

[Lean source](../../NormalityChecker/CrossRadixStoneham.lean#L897)

- `NormalityChecker.CrossRadixStoneham.classical_of_coprime_divisor`
- `NormalityChecker.CrossRadixStoneham.classical`
- `NormalityChecker.CrossRadixStoneham.stoneham_23`
- `NormalityChecker.CrossRadixStoneham.stoneham_35_radix6`
- `NormalityChecker.CrossRadixStoneham.discrepancy_and_interval_frequencies`
- `NormalityChecker.CrossRadixStoneham.geometric_uniform_component`
- `NormalityChecker.CrossRadixStoneham.window_interval_estimate`
- `NormalityChecker.CrossRadixStoneham.reduced_prefix`
- `NormalityChecker.CrossRadixStoneham.tail_bound`
- `NormalityChecker.CrossRadixStoneham.shifted_prefix_den`
- `NormalityChecker.CrossRadixStoneham.residual_factor`
- `NormalityChecker.CrossRadixStoneham.series_classical`
- `NormalityChecker.CrossRadixStoneham.twisted_cycle_energy_bound`
- `NormalityChecker.CrossRadixStoneham.twisted_cycle_unit_bound`
- `NormalityChecker.CrossRadixStoneham.twisted_cycle_reduced_bound`
- `NormalityChecker.CrossRadixStoneham.incomplete_exponential_sum_bound`
- `NormalityChecker.CrossRadixStoneham.series` (definition)
- `NormalityChecker.CrossRadixStoneham.rationalPrefix` (definition)
- `NormalityChecker.CrossRadixStoneham.classicalDefect` (definition)

### GF-322 · `DigitRecurrenceConsolidation`

[Lean source](../../NormalityChecker/DigitRecurrenceConsolidation.lean#L172)

- `NormalityChecker.DigitRecurrenceConsolidation.binary_positive_lower_transition_iff_strict_upper_discrepancy`

The coverage record also retains these earlier theorem declarations.

- `NormalityChecker.discrepancy_lt_one_iff_transitions`

### GF-364 · `DigitRecurrenceConsolidation`

[Lean source](../../NormalityChecker/DigitRecurrenceConsolidation.lean#L1062)

- `NormalityChecker.DigitRecurrenceConsolidation.ternary_strict_upper_discrepancy_iff_pairs`
- `NormalityChecker.DigitRecurrenceConsolidation.ternary_discrepancy_le_pair_rates`
- `NormalityChecker.DigitRecurrenceConsolidation.ternary_upper_discrepancy_le_pair_liminfs`
- `NormalityChecker.DigitRecurrenceConsolidation.ternary_strict_upper_discrepancy_of_pairs`
- `NormalityChecker.DigitRecurrenceConsolidation.wordFreq_sub_tendsto_zero_of_hamming`
- `NormalityChecker.DigitRecurrenceConsolidation.discrepancy_sub_tendsto_zero_of_hamming`
- `NormalityChecker.DigitRecurrenceConsolidation.hamming_preserves_limits`
- `NormalityChecker.DigitRecurrenceConsolidation.ternary_stream_hamming_preserves_limits`
- `NormalityChecker.DigitRecurrenceConsolidation.ternary_stream_strict_upper_discrepancy_of_pairs`
- `NormalityChecker.DigitRecurrenceConsolidation.hammingRate` (definition)
- `NormalityChecker.DigitRecurrenceConsolidation.ternaryOuterPairRate` (definition)
- `NormalityChecker.DigitRecurrenceConsolidation.ternaryMiddlePairRate` (definition)
- `NormalityChecker.DigitRecurrenceConsolidation.ternaryStreamValue` (definition)
- `NormalityChecker.DigitRecurrenceConsolidation.ternaryStreamHammingRate` (definition)
- `NormalityChecker.DigitRecurrenceConsolidation.ternaryStreamWordRate` (definition)
- `NormalityChecker.DigitRecurrenceConsolidation.ternaryStreamPairRate` (definition)

The coverage record also retains these earlier theorem declarations.

- `NormalityChecker.DiscoveryIntegration.stoneham_23_actual_ternary_split`

### GF-384 · `DigitRecurrenceConsolidation`

[Lean source](../../NormalityChecker/DigitRecurrenceConsolidation.lean#L581)

- `NormalityChecker.DigitRecurrenceConsolidation.lambert_chain_simply_nonnormal`
- `NormalityChecker.DigitRecurrenceConsolidation.binary_lambert_initial_two_prefix_bias`

The coverage record also retains these earlier theorem declarations.

- `NormalityChecker.DiscoveryIntegration.lambert_chain_simply_nonnormal_of_radix_or_initial_period`
- `NormalityChecker.DiscoveryIntegration.lambert_chain_greedy_prefix`
- `NormalityChecker.DiscoveryIntegration.lambert_chain_zero_carry_reflection`
- `NormalityChecker.DiscoveryIntegration.lambert_chain_digit_recursion`
- `NormalityChecker.DiscoveryIntegration.lambert_chain_low_counter`

### GF-404 · `DigitRecurrenceConsolidation`

[Lean source](../../NormalityChecker/DigitRecurrenceConsolidation.lean#L145)

- `NormalityChecker.DigitRecurrenceConsolidation.wordFreq_liminf_ge_of_partial_coverage`
- `NormalityChecker.DigitRecurrenceConsolidation.wordFreq_ge_coverage_sub_boundary`
- `NormalityChecker.DigitRecurrenceConsolidation.wordCount_tendsto_atTop_of_windows`
- `NormalityChecker.DigitRecurrenceConsolidation.wordCount_ge_sum_windows`
- `NormalityChecker.DigitRecurrenceConsolidation.startsInside` (definition)

### GF-405 · `DigitRecurrenceConsolidation`

[Lean source](../../NormalityChecker/DigitRecurrenceConsolidation.lean#L236)

- `NormalityChecker.DigitRecurrenceConsolidation.digitFreq_liminf_of_certificate`
- `NormalityChecker.DigitRecurrenceConsolidation.stationary_digit_lower_of_certificate`
- `NormalityChecker.DigitRecurrenceConsolidation.card_words_avoiding_digit`
- `NormalityChecker.DigitRecurrenceConsolidation.checkDigitLowerCertificate` (definition)
