# Phase 55 Wave III Lean formalization

The local phase branch is `research/phase-55-classical-recurrence-and-discrepancy` at base `9407400e45ae9e3b33778b608d69cd4a0f5775ef`. The build checkout on Hail is `~/phase38-full-gate` at `963f0f3592bd89d76ec3077549c71da071d96572`. The implementation uses canonical greedy words coded as natural numbers and zero-based shift indices. [Lean module](../../NormalityChecker/Phase55ClassicalRecurrence.lean)

## Theorem scope

- **Kernel-verified · Displacement.** For an ordered sample in `[0,1)`, the sum of circular displacements for the `N-h` pairs, divided by `N`, plus the extreme interval discrepancy is at most one. The proof bounds the two missed-arc indicator sums by the same whole-sample count. There is no endpoint correction. The ternary orbit of `1/4` attains equality at `N = 3` and `h = 1`. The integer-multiplier theorem transfers a displacement lower bound `δ` at `c*x` to the discrepancy upper bound `1-δ/c` at `x`. [Wave I displacement proof](w1-pi-discrepancy-astra.md#1-finite-displacement)
- **Kernel-verified · Ternary runs.** The real frequency inequality holds for every real `p` and every `r ≥ 0`. Equality at `r = 1` occurs at `p = 1/9`. Eventual runs along a cofinal sequence, with length divided by start tending to one, give a limsup frequency deviation of at least `2/9` and exclude ternary simple normality for a fixed ternary digit. The Euler-specific theorem uses the Phase 54 signed upper-integer floor to bound the three-digit successor code by 16 after a run of twos of length `n-2`, eventually in `n`. The exact depth-nine third-digit theorem for arbitrary distinct boundary symbols remains **Open formalization**. The Euler result also leaves the existence of infinitely many boundary runs open. [Wave II Euler specification](w2-ex-e-exchange-astra.md#4-wave-iii-lean-specification)
- **Kernel-verified · Farey recurrence.** For irrational `x`, every code below `Q = b^L` has a recurring witness in one positive integer multiple. The cap is `b*Q-1` in bases at least three and `ceil(16*Q/7)-1` in base two. An induction on the order constructs the adjacent rational bounds. The proof gets a cylinder hit by taking the largest orbit point at or below the left endpoint and applying a positive step from the adjacent denominators. Consecutive avoidance would multiply a nonzero signed rational approximation error by `b` indefinitely while keeping its absolute value bounded. The code for `012…(b-1)` yields recurrence of every digit in one multiple, with bound 9 in base two and `b*b^b-1` otherwise. Both theorems have zero external arithmetic inputs. [Wave I Farey proof](w1-q-allbase-priority-astra.md#4-smaller-multiplier-families-and-quantitative-gaps)
- **Kernel-verified · Compact quadratic mesh.** All 24 rows of the `23/20` target have the stated integer difference and residual sample bounds and negative signed slack. The real cosine connection independently verifies the packed first-quadrant samples against a Taylor seed and eight cosine doublings, then uses reflection and periodicity at every mesh angle. The real wave bounds include interpolation and the rounded-residual coefficient reserve. The approximate domination contradiction is proved when supplied with an admissible real Fourier row. The full row selection, the proof of the Fourier carrier and its coefficient reserve for the actual atomic measure, and the exact midpoint exclusion remain **Open formalization**. The finite additive-basis and binary digit-count transfers therefore take the corresponding exclusion as a hypothesis. The binary results for each digit of `√2` and `φ` also take `RidoutDyadic` as external input. The comparisons `10/23 < 435/1000` and `1516575/1000000 < √(23/10)` are kernel-verified arithmetic comparisons. [Wave II compact target](w2-ex-q-conv-exchange-astra.md#5-compact-atomic-targets-for-lean) · [Input manifest](manifests/w2-q-lean-target.json)

## Public source declarations

**Definitions and structures**

- `laggedDisplacementAvg`
- `AtomicApproxExclusion23_20`, `AtomicMidpointExclusion23_20`
- `CompactMeshWave`, `CompactMeshRow`
- `compactMeshRow`, `compactCosPacked`, `compactCosInt`, `compactMeshValue`
- `compactRealWave`, `compactRealWaveSum`

**Theorems**

- `sampleDisc_add_laggedDisplacementAvg_le`
- `radixDiscrepancy_le_one_sub_displacement`
- `radixDiscrepancy_le_one_sub_natMul_displacement`
- `radixDiscrepancy_displacement_sharp`
- `ternary_run_frequency_deviation_ge`
- `ternary_run_frequency_deviation_eq_at_one`
- `ternary_run_frequency_deviation_limsup`
- `not_simplyNormalIn_of_ternary_runs`
- `euler_ternary_two_run_successor_le_sixteen`
- `exists_mul_word_recurrent_farey`
- `exists_mul_all_digits_recurrent`
- `binaryOnes_eventually_strict_23_20_of_interval_of_atomic`
- `finite_additive_two_basis_23_20_of_midpoint`
- `finite_additive_two_basis_23_20_coefficient`
- `sqrt_two_binary_digits_strict_23_20_of_dyadic_of_atomic`
- `golden_ratio_binary_digits_strict_23_20_of_dyadic_of_atomic`
- `sqrt_twenty_three_tenths_gt_decimal`
- `compact_mesh_certificate_23_20`
- `compactCosInt_first_quadrant`
- `compactCosInt_spec`
- `compact_real_mesh_bounds_23_20`
- `atomic_approx_dominating_23_20_of_row`

## Hypothesis audit

- The discrepancy theorems apply at `b = 3`, `N = 3`, `h = 1`, with sample `1/4, 3/4, 1/4`. The sharpness theorem evaluates the displacement and uses arbitrarily short intervals about `1/4` to obtain the discrepancy lower bound. For the multiplier theorem, `c = 2`, `x = 1/8` and `δ = 1/3` give the same sample at the multiple.
- The finite ternary inequality has a positive-ratio equality witness `p = 1/9`, `r = 1`. The eventual-run hypotheses are jointly attained by `x = 0`, `d = 0`, `n(k) = H(k) = k+1`. The limsup theorem and the simple-normality corollary apply to that orbit. In the Euler successor implication, choosing the boundary length `n-2` requires arbitrarily large actual boundary runs to produce arbitrarily late successor conclusions. Their occurrence is unresolved.
- For the Farey hypotheses, take `x = √2`, `L = 1`, and code zero in bases two and three. For simultaneous recurrence take the same irrational input in each base. This exercises both multiplier bounds and requires no digit hypothesis on `x`. The proof also permits the first and last cylinder codes.
- The compact finite checks quantify over 24 actual rows, with grids of sizes 32, 64, 128, 256 and 512. The first-quadrant bound includes both endpoints 0 and 4096. The full real bounds include both endpoints of `[0,1]` and `[0,2]` and cover the closed cells between them.
- The arithmetic interval hypotheses have a witness `a(0) = 0`, `a(i) = 1` for `i > 0`, `κ = 1`, `D = 1`, and `P = 0`. Its pair count is nondecreasing and its one count through `N` equals `N`. For the finite basis coverage hypotheses take `A = {0,…,6}` and `n = 6`. The Phase 54 midpoint witness uses `N = 7` and no extra error atoms. The Phase 54 approximate-domination witness uses `N = 10^15` and midpoint atoms together with one atom at zero. The Lipschitz budget `10^9` gives error at most `10^9/N = 10^-6`. These witnesses verify the underlying coverage, interval, and domination hypotheses. The proposed `23/20` exclusions themselves remain hypotheses of the transfers.
- For joint consistency of the supplied-row hypotheses, use row zero, take the residual carrier constant at `U = 69081269/32768`, and increase the weight at zero in the approximate-domination witness by `T ≥ 0`. Approximate domination persists by nonnegativity and the clamped test is zero. The difference between the right and left sides in the carrier inequality is a polynomial in `T` with leading coefficient `U + 38371328/32768 > 0`. The second term is the normalized difference wave at zero, obtained by summing the row weights at cosine argument zero. Thus sufficiently large `T` satisfies the carrier inequality. This is a paper check of joint consistency. Availability of an admissible row for every atomic input remains open in Lean.

The audit is implementation self-review with kernel checks. Cross-model review is not independent human peer review.

## Hail verification receipt

Lean source SHA-256 on Windows and Hail is `c00b12cccb4699d5e794bd2ca383acc86d367eb7d0a69201c6fa5900c3dc4259`. The forbidden-token scan of the Lean source found zero matches.

`lake build NormalityChecker.Phase55ClassicalRecurrence` exited 0 in 161.89 seconds with zero warnings and errors. The final two build lines were

```text
✔ [7634/7635] Built NormalityChecker.Phase55ClassicalRecurrence (160s)
Build completed successfully (7635 jobs).
```

Lake also replayed three informational `ring_nf` suggestions from the imported `ClassicalDigitObstructions` module. Hail's only untracked repository path after the build was the tested `NormalityChecker/Phase55ClassicalRecurrence.lean`. The generated objects are in the ignored Lake build tree.

The Lean toolchain file, Lake configuration and manifest, and all compared direct repository imports have identical Git blob hashes on Windows and Hail.

Standalone `lake env leanchecker NormalityChecker.Phase55ClassicalRecurrence` exited 0 with empty checker output. `/usr/bin/time -p` reported

```text
real 135.36
user 130.69
sys 4.67
```

The `#print axioms` pass inspected all 88 declarations under `NormalityChecker.Phase55ClassicalRecurrence`, including generated equations, projections and recursors. It exited 0. The same run checked the concrete discrepancy, ternary, Farey, interval, midpoint and approximate-domination witnesses in the hypothesis audit.

```text
'NormalityChecker.Phase55ClassicalRecurrence.AtomicApproxExclusion23_20' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase55ClassicalRecurrence.AtomicApproxExclusion23_20._proof_1' depends on axioms: [propext]
'NormalityChecker.Phase55ClassicalRecurrence.AtomicApproxExclusion23_20._proof_2' depends on axioms: [propext]
'NormalityChecker.Phase55ClassicalRecurrence.AtomicApproxExclusion23_20._proof_3' depends on axioms: [propext]
'NormalityChecker.Phase55ClassicalRecurrence.AtomicApproxExclusion23_20._proof_4' depends on axioms: [propext]
'NormalityChecker.Phase55ClassicalRecurrence.AtomicMidpointExclusion23_20' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase55ClassicalRecurrence.AtomicMidpointExclusion23_20._proof_1' depends on axioms: [propext]
'NormalityChecker.Phase55ClassicalRecurrence.AtomicMidpointExclusion23_20._proof_2' depends on axioms: [propext]
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshRow' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshRow._sizeOf_1' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshRow._sizeOf_inst' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshRow.casesOn' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshRow.coefficientError' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshRow.constant' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshRow.ctorIdx' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshRow.difference' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshRow.differenceError' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshRow.differenceSampleUpper' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshRow.differenceUpper' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshRow.mesh' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshRow.mk' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshRow.mk._flat_ctor' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshRow.mk.inj' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshRow.mk.injEq' depends on axioms: [propext]
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshRow.mk.noConfusion' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshRow.mk.sizeOf_spec' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshRow.noConfusion' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshRow.noConfusionType' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshRow.rec' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshRow.recOn' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshRow.residual' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshRow.residualError' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshRow.residualSampleUpper' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshRow.residualUpper' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshWave' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshWave._sizeOf_1' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshWave._sizeOf_inst' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshWave.casesOn' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshWave.ctorIdx' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshWave.frequency' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshWave.mk' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshWave.mk._flat_ctor' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshWave.mk.inj' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshWave.mk.injEq' depends on axioms: [propext]
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshWave.mk.noConfusion' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshWave.mk.sizeOf_spec' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshWave.noConfusion' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshWave.noConfusionType' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshWave.phase' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshWave.rec' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshWave.recOn' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.CompactMeshWave.weight' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.atomic_approx_dominating_23_20_of_row' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase55ClassicalRecurrence.binaryOnes_eventually_strict_23_20_of_interval_of_atomic' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase55ClassicalRecurrence.compactCosInt' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.compactCosInt.eq_1' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.compactCosInt_first_quadrant' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase55ClassicalRecurrence.compactCosInt_spec' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase55ClassicalRecurrence.compactCosPacked' does not depend on any axioms
'NormalityChecker.Phase55ClassicalRecurrence.compactMeshRow' depends on axioms: [propext]
'NormalityChecker.Phase55ClassicalRecurrence.compactMeshRow.match_1' depends on axioms: [propext]
'NormalityChecker.Phase55ClassicalRecurrence.compactMeshValue' depends on axioms: [propext]
'NormalityChecker.Phase55ClassicalRecurrence.compactMeshValue.eq_1' depends on axioms: [propext]
'NormalityChecker.Phase55ClassicalRecurrence.compactRealWave' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase55ClassicalRecurrence.compactRealWave._proof_1' depends on axioms: [propext]
'NormalityChecker.Phase55ClassicalRecurrence.compactRealWave._proof_2' depends on axioms: [propext]
'NormalityChecker.Phase55ClassicalRecurrence.compactRealWaveSum' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase55ClassicalRecurrence.compactRealWaveSum.eq_1' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase55ClassicalRecurrence.compact_mesh_certificate_23_20' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase55ClassicalRecurrence.compact_real_mesh_bounds_23_20' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase55ClassicalRecurrence.euler_ternary_two_run_successor_le_sixteen' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase55ClassicalRecurrence.exists_mul_all_digits_recurrent' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase55ClassicalRecurrence.exists_mul_word_recurrent_farey' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase55ClassicalRecurrence.finite_additive_two_basis_23_20_coefficient' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase55ClassicalRecurrence.finite_additive_two_basis_23_20_of_midpoint' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase55ClassicalRecurrence.golden_ratio_binary_digits_strict_23_20_of_dyadic_of_atomic' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase55ClassicalRecurrence.laggedDisplacementAvg' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase55ClassicalRecurrence.laggedDisplacementAvg.eq_1' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase55ClassicalRecurrence.not_simplyNormalIn_of_ternary_runs' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase55ClassicalRecurrence.radixDiscrepancy_displacement_sharp' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase55ClassicalRecurrence.radixDiscrepancy_le_one_sub_displacement' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase55ClassicalRecurrence.radixDiscrepancy_le_one_sub_natMul_displacement' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase55ClassicalRecurrence.sampleDisc_add_laggedDisplacementAvg_le' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase55ClassicalRecurrence.sqrt_twenty_three_tenths_gt_decimal' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase55ClassicalRecurrence.sqrt_two_binary_digits_strict_23_20_of_dyadic_of_atomic' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase55ClassicalRecurrence.ternary_run_frequency_deviation_eq_at_one' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase55ClassicalRecurrence.ternary_run_frequency_deviation_ge' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase55ClassicalRecurrence.ternary_run_frequency_deviation_limsup' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
Non-vacuity witness checks passed
```

