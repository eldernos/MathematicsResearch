# Phase 60 W3 Lean verification receipt

**Kernel-verified.** `NormalityChecker.Phase60Bridges` formalizes the wide-band golden-ratio parity theorem, the nine-shift covering and sharpness, the finite discrepancy bounds, and the closed Cantor doubling identities. The proofs use zero external arithmetic inputs. Cross-model review is not independent human peer review.

The one-based `baseDigit` reads the repository’s `wordAt` at cut `p - 1`. The four-branch classification uses the audited wide band. The module also certifies `companionBranch 47 = 5` outside that band. The missing-digit sets allow every valid series expansion, so the witnesses `1/2` and `1` belong to the missing-zero ternary set.

## Source and Hail replay

- Source file `NormalityChecker/Phase60Bridges.lean`, 57,629 bytes and 1,155 lines.
- Local SHA-256 `f0d93363df77e1ca927232f76be407439841b0c5be0cf5f708c99198244cd571`.
- Hail SHA-256 `f0d93363df77e1ca927232f76be407439841b0c5be0cf5f708c99198244cd571`.
- Hail directory `/home/eldernos/phase38-full-gate`. Lean `4.36.0`, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`.
- `lake build NormalityChecker.Phase60Bridges` exited `0`. POSIX `time -p` reported `real 20.05`, `user 37.33`, `sys 4.31` seconds. The build completed 7,641 jobs and reported zero warnings and zero errors.
- `lake env leanchecker NormalityChecker.Phase60Bridges` exited `0`. POSIX `time -p` reported `real 11.11`, `user 2.80`, `sys 4.31` seconds. The checker reported zero warnings and zero errors.
- The local and Hail whole-word scan for `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, and `implemented_by` returned `FORBIDDEN_HITS=0` on both copies.

## Public declarations and `#print axioms`

The compiled module exposes 31 source declarations and five generated equations, including an equation for the imported `sqrtFiveSquareResidue`. The public probe exited `0`. A second probe using `import all` inspected all 148 module declarations, including private and generated declarations, and found only the three standard axioms.

```text
'NormalityChecker.Phase57TernaryCarry.sqrtFiveSquareResidue.eq_1' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase60Bridges.base3_cantor_doubling_identity' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase60Bridges.base3_cantor_doubling_witness' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase60Bridges.baseDigit' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60Bridges.companionBranch' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60Bridges.companionBranch.eq_1' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60Bridges.companionNorm' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60Bridges.companionNorm.eq_1' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60Bridges.companionRemainder' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60Bridges.companionRemainder.eq_1' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60Bridges.companion_branch_at_forty_seven' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase60Bridges.companion_branch_parity' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60Bridges.companion_floor_carry' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60Bridges.companion_norm_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60Bridges.companion_remainder_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60Bridges.companion_remainder_normalized' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase60Bridges.d4' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60Bridges.fixedPoint_separation_finiteN_floor' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase60Bridges.fixedPoint_separation_witness' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase60Bridges.goldenRatio_wide_band_at_five' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase60Bridges.goldenRatio_wide_band_at_four' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase60Bridges.goldenRatio_wide_band_odd' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60Bridges.goldenRatio_wide_band_parity' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase60Bridges.goldenRatio_wide_band_words' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60Bridges.missingDigitSet' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60Bridges.missingZero_ternary_endpoints' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase60Bridges.multiplier_contraction_witness' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase60Bridges.multiplier_log_contraction_below_threshold' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase60Bridges.nine_shift_covering' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60Bridges.nine_shift_covering_max' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60Bridges.nine_shift_covering_sharp' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60Bridges.nine_shift_covering_sharp_card' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase60Bridges.nine_shift_covering_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60Bridges.nine_shift_covering_sum_fixed' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase60Bridges.shiftMatch' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60Bridges.shiftMatch.eq_1' depends on axioms: [propext, Classical.choice, Quot.sound]
```

