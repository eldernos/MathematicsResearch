# Phase 60 all-radix discrepancy verification

**Kernel-verified.** The parameterized bridge proves the discrepancy limit in every radix `b ≥ 2` from the stated approximation hypotheses, with fixed-cofactor and signed rational-affine adapters. It includes separate corollaries for `log 2` and `π` in bases 2, 3, 4, 10 and 16. The counting theorems use inclusive prefixes `[0,N]` and open-left real windows `(T,(1+η)T]`. They specialize to base-four lag hits at `1/5`, including `(q/2,⌊5q/8⌋]`. The optional `4/17` theorem composes the waiting bounds for cofactors 3 and 15. [Lean source](../../NormalityChecker/Phase60AllRadixDiscrepancy.lean) · [Track A derivation](w1-a-allradix-logpi-sol.md) · [Track A review](r1-a-allradix-review-neon.md)

## Hail build and kernel replay

Local Windows and Hail copies both have **35,845 bytes** and **722 lines**. Each SHA-256 is `798faad04b99cfd484c3c2879dc6820305857ff07e946efd6f7f396ecc90961c`. Hail checkout `~/phase38-full-gate` was at `3d2f23779f8f7aca95a7f16a57007949ee0d33fb`, using Lean 4.36.0 (`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`) and Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.

- `lake build NormalityChecker.Phase60AllRadixDiscrepancy` exited 0 in 5.13 s wall time, including 3.0 s to build the module. Lake reported 7,639 jobs.
- `lake env leanchecker NormalityChecker.Phase60AllRadixDiscrepancy` exited 0 in 6.14 s wall time.
- Both final commands emitted zero warnings and zero errors. The source scan found 0 forbidden tokens, including `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by` and `ofReduceBool`.
- `lake env lean --stdin` exited 0 for the declaration audit. The compiled environment and source agreed on all 41 public declarations (34 theorems and 7 definitions). The following `#print axioms` output has line wrapping normalized.

```text
'NormalityChecker.Phase60AllRadixDiscrepancy.RadixApprox' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.SmoothBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.LogSmoothBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.exists_radix_approx_of_nonhits' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.radixHitWait_of_radixApprox' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.tendsto_radix_gap_of_radixApprox' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.radixApprox_of_smoothBound_mul_nat' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.radixApprox_of_smoothBound_affine' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.radixApprox_lag_of_smoothBound_affine' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.tendsto_radix_gap_of_smoothBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.tendsto_radix_gap_affine_of_smoothBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.smoothBound_affine_log_of_logSmoothBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.tendsto_radix_gap_of_logSmoothBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.tendsto_radix_gap_log2_of_smoothBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.tendsto_radix_gap_log2_of_logSmoothBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.tendsto_radix_gap_pi_of_smoothBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.tendsto_radix_gap_pi_affine_of_smoothBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.EveryStartHitWait' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.hitCount' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.tendsto_hitCount_div_log' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.tendsto_proportional_window_hits' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.Base4LagHits' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.base4LagHitWait_of_smoothBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.tendsto_base4LagHitCount_div_log_of_smoothBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.tendsto_base4LagHitCount_div_log_log2_of_logSmoothBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.tendsto_base4Lag_proportional_window_hits_of_smoothBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.tendsto_base4Lag_proportional_window_hits_log2_of_logSmoothBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.tendsto_base4Lag_Wq_hits_of_smoothBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.tendsto_base4Lag_Wq_hits_log2_of_logSmoothBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.Base4FoldedLagHits' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.base4FoldedLagHitWait_of_smoothBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.tendsto_radix_gap_log2_base2_of_logSmoothBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.tendsto_radix_gap_pi_base2_of_smoothBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.tendsto_radix_gap_log2_base3_of_logSmoothBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.tendsto_radix_gap_pi_base3_of_smoothBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.tendsto_radix_gap_log2_base4_of_logSmoothBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.tendsto_radix_gap_pi_base4_of_smoothBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.tendsto_radix_gap_log2_base10_of_logSmoothBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.tendsto_radix_gap_pi_base10_of_smoothBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.tendsto_radix_gap_log2_base16_of_logSmoothBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase60AllRadixDiscrepancy.tendsto_radix_gap_pi_base16_of_smoothBound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## External input and composition

- **Yu, Lean 4.36.0.** In `~/p60-ext-replay/yu` at `96ae451c6e9d88c68289832334c981ebd6b1bf74`, the same Lean and Mathlib pins accepted `PiPower.prime_support_bound` directly as a term of the compiled module’s `SmoothBound Real.pi`. The scratch file also checked the resulting all-radix limits for `π` and for every nonconstant rational-affine image of `π`. Exit 0 in 29.00 s. The leaf, the type witness and both composed theorems each reported `[propext, Classical.choice, Quot.sound]`. The log records the bridge and script hashes. `~/p60-ext-replay/yu/phase60-pi-composition.log` SHA-256 `3e7d956184bdd1b3e50a3654b5ab2dca28780ed79249415fd776a5225c79282b`.
- **Krisman, Lean 4.34.1.** In `~/p60-ext-replay/krisman` at `7c531763a45e8d40ad13b902afd3579614e035c6` with Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612`, a stdin check accepted `MuBLog.theoremB` directly against the verbatim `LogSmoothBound` definition and reported `[propext, Classical.choice, Quot.sound]`. This type check used the Krisman environment. The earlier upstream kernel replay is recorded in `~/p60-ext-replay/krisman-leanchecker.log`, SHA-256 `848f7826d990ae1d107276223fe40f820e202685de1e328838406aae18946485`.

The repository’s Lean 4.36.0 module keeps the upstream leaves as hypotheses and imports only the existing Phase 56 module. The unconditional π composition was checked in the external Yu environment. The logarithm application combines the repository’s parameterized theorem with the separately checked Krisman input. All upstream tracked files were clean. Cross-model review is not independent human peer review.
