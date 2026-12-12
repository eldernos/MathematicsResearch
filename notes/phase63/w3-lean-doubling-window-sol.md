# Phase 63 Wave III Lean verification for doubling windows

**Kernel-verified.** The [Lean module](../../NormalityChecker/Phase63DoublingWindowDiscrepancy.lean) formalizes the finite arc identity, the forward tail bound with its exact span factor, and the inverse finite profile. The inverse uses the first and last temporal hits and keeps the finite span correction before optimizing to the sharp coefficient. The proportional results cover integer windows and the ceiling schedule. The three doubling-window liminf regimes use eventual floors and recurring ceilings.

The affine Euler theorems use the existing smooth-23 five-halves theorem and give the finite profile and the eventual centered bound. The module instantiates the centered bound for bare Euler in bases 2, 3, 4, 6, 8, 9 and 12, and for `(-2e + 3)/5` in base 6. The finite non-vacuity theorem constructs a strictly positive admissible profile after the denominator cutoff using `K = 1` and `N = b + 2`. The binary prefix corollary obtains the coefficient `1/4` by summing disjoint doubling windows. The terminating binary example has zero deficit in every window starting at index 1.

## Hail verification

- Final gate started `2026-12-12T19:18:46+00:00` on `Hail` over SSH in `~/phase38-full-gate`.
- Hail checkout revision `063adf6c1a58aeb3a56ecfaf7587659876b9ebe2`. Local phase branch revision `03e83e6d96c58511c3ecadd76b2fac546b3adad3`. The Hail tracked worktree reported clean before and after verification.
- Lean toolchain `leanprover/lean4:v4.36.0`. `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`.
- Local and Hail Lean source each measured 75,890 bytes and zero CR bytes. Both had SHA-256 `4e4e0200f9293450ff88abfa7fa6b812a2169531bf3b76fa2e3ce2058a3bbae3`. The direct project imports, toolchain file and Lake manifest also matched after normalizing existing checkout line endings.
- The whole-word Lean source scan for `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by` and `partial` returned zero matches.

| Hail command | Exit | Warnings | Errors | Stderr bytes | Elapsed ns |
| --- | ---: | ---: | ---: | ---: | ---: |
| `lake build NormalityChecker.Phase63DoublingWindowDiscrepancy` | 0 | 0 | 0 | 0 | 1785091945 |
| `lake env leanchecker NormalityChecker.Phase63DoublingWindowDiscrepancy` | 0 | 0 | 0 | 0 | 5938617430 |
| `lake env lean --stdin` with the axiom audit | 0 | 0 | 0 | 0 | 2589984172 |
| `lake env lean --stdin` with the declaration inventory | 0 | 0 | 0 | 0 | 3306710624 |

Lake compiled the final source in 6.3 seconds as reported for the module job. The timed build above repeated the successful target using Lake's cached artifacts and replayed informational messages from an existing dependency. Kernel replay exited successfully with empty stdout and stderr.

## Public declarations and exact axiom output

The inventory enumerated constants in namespace `NormalityChecker.Phase63DoublingWindowDiscrepancy` from the imported environment and matched all 66 names to the audit. The first 54 are source declarations in source order. The final 12 are generated public declarations. The audit input imported the module and issued a fully qualified `#print axioms` for each name. It set `linter.auxLemma` to false only for the generated declarations in the temporary audit input, which allowed direct inspection of the two generated proof names. All printed dependencies belong to `propext`, `Classical.choice` and `Quot.sound`.

~~~text
'NormalityChecker.Phase63DoublingWindowDiscrepancy.windowDisc' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.windowDeficit' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.scaledDist' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.doublingCenter' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.sharpCoeff' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.missCost' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.eulerAffine' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.windowDisc_eq_sampleDisc' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.windowDisc_zero_start' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.windowDeficit_zero_start' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.windowDeficit_nonneg' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.windowDeficit_le_length' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.hits' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.misses' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.windowDeficit_le_closedArcCost' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.exists_minimizingClosedArc' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.scaledDist_nonneg' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.windowDeficit_le_tailSpan' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.windowDeficit_le_offset_bound_sharp' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.windowDeficit_le_offset_bound' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.closedArc_span' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.windowDeficit_ge_missCost_of_le' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.eulerAffine_scaledDist_smooth23' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.eulerAffine_windowDeficit_smooth23' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.windowDeficit_prefix_ge_sum_disjoint' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.proportionalScaledDist' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.proportionalCenter' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.proportionalCoeff' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.closedArc_proportional_bound' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.closedArc_doubling_bound' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.floor_to_proportional_eventually' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.floor_to_proportional_ceil_eventually' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.floor_to_doubling_eventually' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.floor_to_doubling_log' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.doublingCenter_frequently_le_of_scaledDist_frequently_le' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.scaledDist_liminf_zero_iff_doublingCenter_liminf_negInf' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.scaledDist_liminf_posInf_iff_doublingCenter_liminf_posInf' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.scaledDist_liminf_finite_pos_iff_doublingCenter_liminf_finite' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.eulerCenter' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.eulerAffine_doublingCenter_eventually_smooth23' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.euler_doublingCenter_eventually_smooth23' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.euler_doublingCenter_base_two' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.euler_doublingCenter_base_three' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.euler_doublingCenter_base_four' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.euler_doublingCenter_base_six' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.euler_doublingCenter_base_eight' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.euler_doublingCenter_base_nine' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.euler_doublingCenter_base_twelve' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.eulerAffine_finite_profile_nonvacuous' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.eulerAffine_neg_two_add_three_over_five_base_six' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.windowDeficit_binary_prefix_of_doubling_floor' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.euler_binary_prefix_quarter' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.windowDeficit_eq_zero_of_scaledDist_eq_zero' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.binary_half_windowDeficit' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.eulerCenter._proof_1' depends on axioms: [propext]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.eulerCenter.eq_1' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.eulerAffine.eq_1' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.scaledDist.eq_1' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.windowDeficit.eq_1' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.misses.eq_1' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.windowDisc.eq_1' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.hits.eq_1' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.sharpCoeff.eq_1' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.proportionalCoeff.eq_1' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.doublingCenter._proof_1' depends on axioms: [propext]
'NormalityChecker.Phase63DoublingWindowDiscrepancy.missCost.eq_1' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
~~~
