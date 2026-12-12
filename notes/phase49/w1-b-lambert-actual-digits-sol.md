# Phase 49 Wave 1B — Actual digits of Lambert chains

**Kernel-verified.** For every valid multiplier chain, the canonical binary one-frequency of its real Lambert sum converges through all natural prefix lengths. Its limit is the series frequency from Phase 48. The corresponding equality of spectra transfers the irrational interval attainment, the two named rational inclusions (10/17 and 3/5), and all five rational exclusions. This module formalizes the prefix and limiting-frequency argument from [Phase 46, §G2, Theorem 9](../phase46/w1-fg-partitions-lambert-general-sol.md#g2-weighted-periodic-layers-and-the-initial-binary-period-two).

The chain and prefix words are one-based. The first exponent is 2. Binary digit starts are zero-based and use `SimpleNormalityKernel.wordAt 2 1`, equivalently the parity of the natural floor at the next binary scale. The sum of the first `i` Lambert terms is the prefix word divided by the corresponding Mersenne denominator. The remaining tail is positive and is bounded by 16/9 times two to the negative next exponent. Doubling ensures that the scaled remainder stays inside the prefix cylinder. The same error estimate proves irrationality by comparing the partial sums to any rational of fixed denominator.

At each step the next padded word consists of repeats of the preceding word with the last repeat incremented by one. The signed change in one full period is one minus the number of trailing ones. The affected digits lie in the terminal window of length at most `i + 1`, so an unfinished period contributes only if the prefix reaches that window. The normalized edit costs are summable. The proof sums those costs before sending the model level to infinity, which controls the actual digit counts uniformly in the prefix length. For `11`, each edit affects at most two starts. The bound includes a possible final lookahead digit and cyclic joins in the model. The estimate in `actualPairFreq_model_error` uses the denominator `2^k`. Lane A uses the sharper bound in terms of `a_k` in [LambertPairSeparation.lean](../../NormalityChecker/LambertPairSeparation.lean).

Cross-model review is not independent human peer review.

## Public definitions

- `ValidMultipliers` requires every input multiplier to be at least two. Index zero is ignored by the chain.
- `lambertReal` is the one-based real Lambert sum.
- `modelBit` reads a padded prefix word periodically at a zero-based bit position.
- `modelFreq` measures the proportion of ones in an arbitrary prefix of that periodic model.
- `modelPairFreq` measures the proportion of starts reading cyclic `11` in the model.
- `actualLambertSpectrum` collects the limits of the repository's canonical binary one-frequencies.

## Public theorems

- `lambertReal_summable` proves convergence of the defining series.
- `lambertReal_pos_lt_one` places the real sum strictly between zero and one.
- `lambertReal_floor_prefix` identifies the integer floor at every positive chain level with `prefixWord`.
- `irrational_lambertReal` proves irrationality of the real sum on every valid chain.
- `actual_eq_model` identifies the canonical digit at each location within the model's first period.
- `modelBit_period_edits_le` bounds the number of edited positions in one full period by `i + 1`.
- `modelFreq_step_bound` bounds the difference between successive model frequencies uniformly for every prefix length.
- `actualBit_model_edits_le` bounds the proportion of digit disagreements between the actual and model prefixes by the tail of the summable edit costs.
- `actualFreq_model_error` bounds the one-frequency error by the same tail.
- `actualPairFreq_model_error` bounds the canonical `11` frequency error by four times the edit-cost tail at every prefix length.
- `tendsto_lambertReal_digitFreq` gives the limit `lambertFreq m` through all natural prefix lengths.
- `actualLambertSpectrum_eq_lambertSpectrum` identifies the two spectra in both directions.
- `irrational_mem_actualLambertSpectrum` attains every irrational value in the open interval from 1/2 to 5/8.
- `ten_seventeenths_mem_actualLambertSpectrum` attains 10/17 by transporting the Phase 48 existential witness.
- `three_fifths_mem_actualLambertSpectrum` attains 3/5.
- `thirteen_twenty_fourths_not_mem_actualLambertSpectrum` excludes 13/24.
- `nine_sixteenths_not_mem_actualLambertSpectrum` excludes 9/16.
- `seven_twelfths_not_mem_actualLambertSpectrum` excludes 7/12.
- `nineteen_thirty_seconds_not_mem_actualLambertSpectrum` excludes 19/32.
- `twenty_nine_forty_eighths_not_mem_actualLambertSpectrum` excludes 29/48.

## Verification on Hail

The commands ran in `~/phase38-full-gate` with the Elan and Node paths prepended. The axiom replay file `/tmp/check_lambert_actual.lean` imported the module and printed axioms for every public declaration. All 20 public theorems depend only on `propext`, `Classical.choice`, and `Quot.sound`. The checker exited successfully with empty output. The transcript records the module-level build and the audit.

```text
$ lake build NormalityChecker.LambertActualDigits
✔ [8092/8093] Built NormalityChecker.LambertActualDigits (3.3s)
Build completed successfully (8093 jobs).
$ lake env leanchecker NormalityChecker.LambertActualDigits
$ lake env lean /tmp/check_lambert_actual.lean
'NormalityChecker.LambertActualDigits.ValidMultipliers' does not depend on any axioms
'NormalityChecker.LambertActualDigits.lambertReal' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.LambertActualDigits.lambertReal_summable' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.LambertActualDigits.lambertReal_pos_lt_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.LambertActualDigits.lambertReal_floor_prefix' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.LambertActualDigits.irrational_lambertReal' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.LambertActualDigits.modelBit' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.LambertActualDigits.actual_eq_model' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.LambertActualDigits.modelFreq' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.LambertActualDigits.modelBit_period_edits_le' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.LambertActualDigits.modelFreq_step_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.LambertActualDigits.actualBit_model_edits_le' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.LambertActualDigits.actualFreq_model_error' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.LambertActualDigits.modelPairFreq' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.LambertActualDigits.actualPairFreq_model_error' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.LambertActualDigits.tendsto_lambertReal_digitFreq' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.LambertActualDigits.actualLambertSpectrum' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.LambertActualDigits.actualLambertSpectrum_eq_lambertSpectrum' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.LambertActualDigits.irrational_mem_actualLambertSpectrum' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.LambertActualDigits.ten_seventeenths_mem_actualLambertSpectrum' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.LambertActualDigits.three_fifths_mem_actualLambertSpectrum' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.LambertActualDigits.thirteen_twenty_fourths_not_mem_actualLambertSpectrum' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.LambertActualDigits.nine_sixteenths_not_mem_actualLambertSpectrum' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.LambertActualDigits.seven_twelfths_not_mem_actualLambertSpectrum' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.LambertActualDigits.nineteen_thirty_seconds_not_mem_actualLambertSpectrum' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.LambertActualDigits.twenty_nine_forty_eighths_not_mem_actualLambertSpectrum' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
$ sha256sum NormalityChecker/LambertActualDigits.lean
5512405e5262bf9528c180056e34875b618163f0f547a6e61ff08b220500ed23  NormalityChecker/LambertActualDigits.lean
```

The local PowerShell check `(Get-FileHash -Algorithm SHA256 NormalityChecker/LambertActualDigits.lean).Hash.ToLowerInvariant()` returned the same SHA-256, `5512405e5262bf9528c180056e34875b618163f0f547a6e61ff08b220500ed23`. The local source scan found no forbidden declarations or proof placeholders.

The `11` result is an all-prefix perturbation bound for one fixed word. The 10/17 theorem exports attainment using the existing existential spectrum result, with the adaptive construction documented in the [Phase 48 series proof](../../NormalityChecker/LambertDivisibilitySpectrum.lean). The public statements and proofs are in [LambertActualDigits.lean](../../NormalityChecker/LambertActualDigits.lean).
