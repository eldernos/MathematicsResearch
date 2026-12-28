# Hail Replay and Kernel Audit of Phase 94 Package H

**Kernel-verified.** Both Lean 4.36 modules below were compiled cleanly from scratch with fatal warnings (`-DwarningAsError=true`), replayed verbatim with `lake env leanchecker -v`, and audited exhaustively across every declaration (**334** total declarations, including **131** user-visible public declarations plus all private and compiler-generated helpers) on **Hail** under `systemd-run --user --scope --quiet -p MemoryMax=10G -p MemorySwapMax=0` with `-j2` (never WSL, leaving all existing repository files, `Audit.lean`, `lakefile.toml`, `NormalityChecker.lean`, `NormalityChecker/Phase93*`, and `docs/data/lean-units.toml` untouched, and removing the temporary staging directory `~/p94-pkg-h` and temporary audit files `~/p94-h-*` immediately after verification).

- **Toolchain:** `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`
- **Worktree base commit:** `8e04d5734838845746a342e96baba3b90b217b6e`
- **Warnings / `sorry` / `native_decide` / non-standard axioms:** `0` / `0` / `0` / `0`

| Module | Git blob (`--no-filters`) | SHA-256 | Clean compile (`-j2`) | Declarations checked (public) | `-DwarningAsError=true` | `leanchecker -v` | Allowed axioms only |
| --- | --- | --- | ---: | ---: | --- | --- | --- |
| [`NormalityChecker.Phase94FourierLower`](../../../NormalityChecker/Phase94FourierLower.lean) | `44401290ad0b5d3609d3b7af742fec8c2f7d8a8f` | `dc31e226c5d86a181591a81448e787591bcf22707ec2326e02c3c4c7db5fc136` | 16.42 s | 190 (94) | pass | pass | pass |
| [`NormalityChecker.Phase94FourierRange`](../../../NormalityChecker/Phase94FourierRange.lean) | `c2991d80e15e7513ddfef098c734aef4fbe1bbd0` | `bcd12560877de21bdbe6497d5e43e6ac485a0b570509788f8e12d173d027b965` | 18.00 s | 144 (37) | pass | pass | pass |

All **334** declarations (**131** user-visible public declarations: **94** in `Phase94FourierLower` and **37** in `Phase94FourierRange`) passed `Lean.collectAxioms` against `[propext, Classical.choice, Quot.sound]` (zero occurrences of `Lean.ofReduceBool` or `sorryAx`).

---

## Reproduction Commands (Hail)

From an isolated staging checkout on Hail at commit `8e04d5734838845746a342e96baba3b90b217b6e` with the repository's `.lake` dependencies built and the two `NormalityChecker/Phase94Fourier*.lean` files present, save the Lean audit block below as `../p94-h-audit.lean` with LF line endings and run inside a physical-RAM-capped user scope (`MemoryMax=10G`, `MemorySwapMax=0`, `-j2`):

```bash
set -euo pipefail
export PATH="$HOME/.elan/bin:$PATH" LEAN_NUM_THREADS=2
rm -f .lake/build/lib/lean/NormalityChecker/Phase94Fourier*.olean \
      .lake/build/lib/lean/NormalityChecker/Phase94Fourier*.ilean
lake env lean --version
for m in Lower Range
do
  f=NormalityChecker/Phase94Fourier$m
  o=.lake/build/lib/lean/$f
  git hash-object --no-filters "$f.lean"
  sha256sum "$f.lean"
  systemd-run --user --scope --quiet -p MemoryMax=10G -p MemorySwapMax=0 \
    --setenv=LEAN_NUM_THREADS=2 --setenv=PATH="$PATH" \
    lake env lean -j2 -DwarningAsError=true -o "$o.olean" -i "$o.ilean" "$f.lean"
done
for m in Lower Range
do
  lake env leanchecker -v NormalityChecker.Phase94Fourier$m
done
systemd-run --user --scope --quiet -p MemoryMax=10G -p MemorySwapMax=0 \
  --setenv=LEAN_NUM_THREADS=2 --setenv=PATH="$PATH" \
  lake env lean -j2 -DwarningAsError=true ../p94-h-audit.lean > ../p94-h-audit.log 2>&1
sha256sum ../p94-h-audit.lean ../p94-h-audit.log
```

The executed Hail verification exited with status `0`, producing:
- `p94-h-audit.lean` SHA-256: `19651e0c37f2aebee7db5abef348c844b692310423cc7dd1024f2247955ed4a6`
- Raw `p94-h-audit.log` SHA-256 (reproducible Hail stdout/stderr of `lake env lean -j2 -DwarningAsError=true ../p94-h-audit.lean > ../p94-h-audit.log 2>&1` under `--quiet`): `d2b180fba84ec1acbbc7e553f822f9984e748d37f855e711d0f646f989dc3b29`
- Whitespace-normalized token-stream SHA-256 (`" ".join(s.split()) + "\n"` in UTF-8 LF): `a498878437c0fc3a4d0aa71007047110d6a10c28b50fa7892c891b953fdb3486` for `p94-h-audit.log` alone (`5,617` tokens: 3 count messages, 95 `#check` types, and 38 `#print axioms` dependency lines), and `d9aa7fa5ff8ab0e939994b4634883415f0088ff0978b36d6b01b562c1b92c806` when prepended with the two `lake env leanchecker -v` stdout lines (`5,621` tokens, matching the combined block displayed below).

Temporary staging directory `~/p94-pkg-h` and `~/p94-h-*` were removed immediately after verification (`ls -ld ~/p94*` verified empty).

### Audit Script (`p94-h-audit.lean`)

```lean
import NormalityChecker.Phase94FourierRange
import Lean.Util.CollectAxioms

open Lean in
run_cmd do
  let env ← getEnv
  let allowed := [``propext, ``Classical.choice, ``Quot.sound]
  let mut totalAll : Nat := 0
  let mut totalPub : Nat := 0
  for m in [`NormalityChecker.Phase94FourierLower, `NormalityChecker.Phase94FourierRange] do
    let some i := env.getModuleIdx? m | throwError "Missing module {m}"
    let names := env.header.moduleData[i.toNat]!.constNames
    if names.isEmpty then throwError "Empty module {m}"
    let mut pubCount : Nat := 0
    for n in names do
      unless env.contains n do throwError "Missing declaration {n}"
      if !n.isInternalDetail && !isPrivateName n then
        pubCount := pubCount + 1
      let axs ← collectAxioms n
      if axs.any (fun a => !allowed.contains a) then
        throwError "Unexpected dependency for {n}: {axs}"
    totalAll := totalAll + names.size
    totalPub := totalPub + pubCount
    logInfo m!"Checked {names.size} declarations ({pubCount} user-visible public) in {m}."
  logInfo m!"Total declarations checked across both modules: {totalAll} ({totalPub} user-visible public)."

open NormalityChecker NormalityChecker.Phase93Range NormalityChecker.Phase94Fourier Finset Filter MeasureTheory

#check @shiftedRadixFreq
#check @pow_dvd_shiftedRadixFreq
#check @lowest_nonzero_digit_decomposition
#check @lowest_nonzero_digit_modEq
#check @zero_row_of_shiftedRadixFreq_eq_zero
#check @zero_row_of_bounded_radix_sum
#check @shiftedRadixFreq_nonzero_multiple_and_abs_ge
#check @shiftedRadixFreq_injective_of_two_mul_lt
#check @sharp_threshold_zero_freq_failure
#check @exists_nonzero_collision_of_lt_le_two_mul
#check @collision_without_zero_freq_K2_b3
#check @symFreqs
#check @trigPoly
#check @trigL1Norm
#check @trigPoly_shift_eq
#check @integral_trigPoly_unit
#check @symmetrizeCoeffs
#check @trigPoly_symmetrizeCoeffs_eq_re
#check @trigBlockProd
#check @blockRowCoeff
#check @blockFreqSupport
#check @groupedBlockCoeff
#check @trigBlockProd_eq_sum_rows
#check @trigBlockProd_eq_sum_grouped
#check @groupedBlockCoeff_zero_eq_pow
#check @mem_erase_zero_blockFreqSupport
#check @sum_norm_blockRowCoeff_eq_pow
#check @sum_norm_groupedBlockCoeff_le_pow
#check @sum_norm_nonzero_groupedBlockCoeff_le
#check @integral_trigBlockProd_unit
#check @a1CertCoeffs
#check @trigL1Norm_a1CertCoeffs
#check @a1CertCoeffs_two_copy_integral_contrast
#check @NormalityChecker.Phase94Fourier.fourierCoeff
#check @integrable_trigBlockProd
#check @integral_trigBlockProd_eq
#check @norm_integral_trigBlockProd_sub_const_le
#check @norm_integral_trigBlockProd_le
#check @integral_real_trigBlockProd_le
#check @blockArcCount
#check @blockExcessEvent
#check @measurableSet_blockExcessEvent
#check @const_pow_lt_exp_neg_mul
#check @measure_le_integral_of_continuous_majorant
#check @measure_blockExcessEvent_le
#check @abs_frequency_sub_shifted_le
#check @abs_seqDiscrepancy_sub_shifted_le
#check @abs_radixDiscrepancy_sub_shifted_le
#check @abs_starDiscrepancy_sub_shifted_le
#check @exists_retained_gridArc_of_radixDiscrepancy_gt
#check @bernoulliKL
#check @bernoulliRateI
#check @bernoulli_tilt_mean_eq_exp_neg_kl
#check @two_mul_sq_le_bernoulliKL
#check @two_mul_sq_le_bernoulliRateI
#check @bernoulliRateI_mono
#check @bernoulliKL_joint_convex
#check @convexOn_bernoulliRateI
#check @continuousOn_bernoulliRateI
#check @exists_trig_majorant_for_arc
#check @exists_uniform_grid_trig_majorants
#check @dyadic_cluster_starDiscrepancy_gt

#check @contiguousPrefixBlocks
#check @a1Blocks
#check @a1Blocks_of_le
#check @a1Blocks_eq_boundary
#check @a1Blocks_mem_bounds
#check @sum_a1Blocks_eq_range_sum
#check @sum_a1Blocks_len_eq
#check @exists_a1Block_sum_gt
#check @blockExcessEvent_subset_biUnion_a1Blocks
#check @a1_split_controls_1754_1755_1756_4096
#check @measure_radixDiscrepancy_gt_single_block
#check @measure_radixDiscrepancy_gt_a1Blocks
#check @four_ranges_chain
#check @erealLogENat
#check @scaledLogRange
#check @scaledLogRange_mono
#check @liminf_scaledLogRange_ge_of_eventually_exp_floor
#check @ae_four_ranges_of_summable_large_bases
#check @ae_four_ranges_of_summable_all_bases
#check @ae_single_set_four_ranges_of_rat_squeezing
#check @expSum
#check @integral_norm_sq_expSum_le
#check @ae_absoluteNormal_of_summable_dyadic_fourierTail
#check @ae_polynomial_fourier_decay_lower_law
#check @ae_subexponential_fourier_decay_lower_law
#check @ae_fixed_const_subexp_positive_lower_rate
#check @fracDigit
#check @fracDigit_bounds
#check @two_matching_digits_diff_equal
#check @hammingDigits
#check @adjDigitChanges
#check @adjDigitChanges_diff_le_two_mul_hamming_sub_endpoints
#check @e3_sharpness_and_unit_ratio_controls

#print axioms lowest_nonzero_digit_modEq
#print axioms zero_row_of_bounded_radix_sum
#print axioms shiftedRadixFreq_nonzero_multiple_and_abs_ge
#print axioms sharp_threshold_zero_freq_failure
#print axioms exists_nonzero_collision_of_lt_le_two_mul
#print axioms collision_without_zero_freq_K2_b3
#print axioms trigBlockProd_eq_sum_grouped
#print axioms groupedBlockCoeff_zero_eq_pow
#print axioms sum_norm_nonzero_groupedBlockCoeff_le
#print axioms trigL1Norm_a1CertCoeffs
#print axioms a1CertCoeffs_two_copy_integral_contrast
#print axioms norm_integral_trigBlockProd_le
#print axioms integral_real_trigBlockProd_le
#print axioms measure_blockExcessEvent_le
#print axioms abs_radixDiscrepancy_sub_shifted_le
#print axioms exists_retained_gridArc_of_radixDiscrepancy_gt
#print axioms two_mul_sq_le_bernoulliRateI
#print axioms convexOn_bernoulliRateI
#print axioms continuousOn_bernoulliRateI
#print axioms exists_trig_majorant_for_arc
#print axioms exists_uniform_grid_trig_majorants
#print axioms dyadic_cluster_starDiscrepancy_gt
#print axioms a1Blocks_mem_bounds
#print axioms exists_a1Block_sum_gt
#print axioms a1_split_controls_1754_1755_1756_4096
#print axioms measure_radixDiscrepancy_gt_single_block
#print axioms measure_radixDiscrepancy_gt_a1Blocks
#print axioms liminf_scaledLogRange_ge_of_eventually_exp_floor
#print axioms ae_four_ranges_of_summable_large_bases
#print axioms ae_single_set_four_ranges_of_rat_squeezing
#print axioms integral_norm_sq_expSum_le
#print axioms ae_absoluteNormal_of_summable_dyadic_fourierTail
#print axioms ae_polynomial_fourier_decay_lower_law
#print axioms ae_subexponential_fourier_decay_lower_law
#print axioms ae_fixed_const_subexp_positive_lower_rate
#print axioms two_matching_digits_diff_equal
#print axioms adjDigitChanges_diff_le_two_mul_hamming_sub_endpoints
#print axioms e3_sharpness_and_unit_ratio_controls
```

---

## Hail `leanchecker -v`, `#check` Types, and `#print axioms` Transcript

The combined transcript below prepends the two `lake env leanchecker -v` stdout lines to the output of `p94-h-audit.lean`, compacting blank lines and wrapping each `#print axioms` dependency list onto a single line. It preserves the exact whitespace-normalized token stream (`" ".join(s.split()) + "\n"`, `5,621` tokens, SHA-256 `d9aa7fa5ff8ab0e939994b4634883415f0088ff0978b36d6b01b562c1b92c806`; without the two `leanchecker -v` lines, `5,617` tokens, SHA-256 `a498878437c0fc3a4d0aa71007047110d6a10c28b50fa7892c891b953fdb3486`, matching raw Hail `p94-h-audit.log` SHA-256 `d2b180fba84ec1acbbc7e553f822f9984e748d37f855e711d0f646f989dc3b29`).

```text
replaying NormalityChecker.Phase94FourierLower
replaying NormalityChecker.Phase94FourierRange

Checked 190 declarations (94 user-visible public) in NormalityChecker.Phase94FourierLower.
Checked 144 declarations (37 user-visible public) in NormalityChecker.Phase94FourierRange.
Total declarations checked across both modules: 334 (131 user-visible public).

shiftedRadixFreq : ℕ → (m : ℕ) → ℕ → (Fin m → ℤ) → ℤ
@pow_dvd_shiftedRadixFreq : ∀ {s r : ℕ}, s ≤ r → ∀ (m b : ℕ) (h : Fin m → ℤ), ↑b ^ s ∣ shiftedRadixFreq r m b h
lowest_nonzero_digit_decomposition : ∀ (r m b : ℕ) {h : Fin m → ℤ},
  h ≠ 0 → ∃ j q, h j ≠ 0 ∧ (∀ i < j, h i = 0) ∧ shiftedRadixFreq r m b h = ↑b ^ (r + ↑j) * (h j + ↑b * q)
@lowest_nonzero_digit_modEq : ∀ {r m b : ℕ},
  1 ≤ b →
    ∀ {h : Fin m → ℤ},
      h ≠ 0 →
        ∃ j,
          h j ≠ 0 ∧
            (∀ i < j, h i = 0) ∧
              ↑b ^ (r + ↑j) ∣ shiftedRadixFreq r m b h ∧ shiftedRadixFreq r m b h / ↑b ^ (r + ↑j) ≡ h j [ZMOD ↑b]
@zero_row_of_shiftedRadixFreq_eq_zero : ∀ {r m K b : ℕ},
  K < b → ∀ {h : Fin m → ℤ}, (∀ (i : Fin m), |h i| ≤ ↑K) → shiftedRadixFreq r m b h = 0 → h = 0
@zero_row_of_bounded_radix_sum : ∀ {m K b : ℕ},
  K < b → ∀ {h : Fin m → ℤ}, (∀ (i : Fin m), |h i| ≤ ↑K) → ∑ i, h i * ↑b ^ ↑i = 0 → h = 0
@shiftedRadixFreq_nonzero_multiple_and_abs_ge : ∀ {s r m K b : ℕ},
  K < b →
    s ≤ r →
      ∀ {h : Fin m → ℤ},
        (∀ (i : Fin m), |h i| ≤ ↑K) →
          h ≠ 0 →
            shiftedRadixFreq r m b h ≠ 0 ∧
              (∃ u, u ≠ 0 ∧ shiftedRadixFreq r m b h = u * ↑b ^ s) ∧
                ↑b ^ r ≤ |shiftedRadixFreq r m b h| ∧ ↑b ^ s ≤ |shiftedRadixFreq r m b h|
@shiftedRadixFreq_injective_of_two_mul_lt : ∀ {r m K b : ℕ},
  2 * K < b →
    ∀ {h₁ h₂ : Fin m → ℤ},
      (∀ (i : Fin m), |h₁ i| ≤ ↑K) →
        (∀ (i : Fin m), |h₂ i| ≤ ↑K) → shiftedRadixFreq r m b h₁ = shiftedRadixFreq r m b h₂ → h₁ = h₂
@sharp_threshold_zero_freq_failure : ∀ {K m : ℕ},
  1 ≤ K →
    ∀ (hm : 2 ≤ m) (s : ℕ), ∃ h ∈ freqBox m K, h ≠ 0 ∧ h ⟨0, ⋯⟩ = ↑K ∧ h ⟨1, ⋯⟩ = -1 ∧ shiftedRadixFreq s m K h = 0
@exists_nonzero_collision_of_lt_le_two_mul : ∀ {K b : ℕ},
  K < b →
    b ≤ 2 * K →
      ∀ (s : ℕ),
        ∃ h₁ ∈ freqBox 2 K,
          ∃ h₂ ∈ freqBox 2 K,
            h₁ ≠ h₂ ∧ shiftedRadixFreq s 2 b h₁ = shiftedRadixFreq s 2 b h₂ ∧ shiftedRadixFreq s 2 b h₁ ≠ 0
collision_without_zero_freq_K2_b3 : ∀ (s : ℕ),
  ![2, -1] ∈ freqBox 2 2 ∧
    ![-1, 0] ∈ freqBox 2 2 ∧
      shiftedRadixFreq s 2 3 ![2, -1] = -3 ^ s ∧
        shiftedRadixFreq s 2 3 ![-1, 0] = -3 ^ s ∧ ∀ (m : ℕ), ∀ h ∈ freqBox m 2, shiftedRadixFreq s m 3 h = 0 → h = 0
symFreqs : ℕ → Finset ℤ
trigPoly : ℕ → (ℤ → ℂ) → ℝ → ℂ
trigL1Norm : ℕ → (ℤ → ℂ) → ℝ
trigPoly_shift_eq : ∀ (K : ℕ) (c : ℤ → ℂ) (b n : ℕ) (x : ℝ), trigPoly K c (shift b x n) = trigPoly K c (↑b ^ n * x)
integral_trigPoly_unit : ∀ (K : ℕ) (c : ℤ → ℂ), ∫ (x : ℝ) in 0..1, trigPoly K c x = c 0
symmetrizeCoeffs : (ℤ → ℂ) → ℤ → ℂ
trigPoly_symmetrizeCoeffs_eq_re : ∀ (K : ℕ) (c : ℤ → ℂ) (x : ℝ),
  trigPoly K (symmetrizeCoeffs c) x = ↑(trigPoly K c x).re
trigBlockProd : ℕ → (ℤ → ℂ) → ℕ → ℕ → ℕ → ℝ → ℂ
blockRowCoeff : (ℤ → ℂ) → {m : ℕ} → (Fin m → ℤ) → ℂ
blockFreqSupport : ℕ → ℕ → ℕ → ℕ → Finset ℤ
groupedBlockCoeff : ℕ → (ℤ → ℂ) → ℕ → ℕ → ℕ → ℤ → ℂ
trigBlockProd_eq_sum_rows : ∀ (K : ℕ) (c : ℤ → ℂ) (r m b : ℕ) (x : ℝ),
  trigBlockProd K c r m b x = ∑ h ∈ freqBox m K, blockRowCoeff c h * phase (↑(shiftedRadixFreq r m b h) * x)
trigBlockProd_eq_sum_grouped : ∀ (K : ℕ) (c : ℤ → ℂ) (r m b : ℕ) (x : ℝ),
  trigBlockProd K c r m b x = ∑ ξ ∈ blockFreqSupport r m K b, groupedBlockCoeff K c r m b ξ * phase (↑ξ * x)
@groupedBlockCoeff_zero_eq_pow : ∀ {r m K b : ℕ}, K < b → ∀ (c : ℤ → ℂ), groupedBlockCoeff K c r m b 0 = c 0 ^ m
@mem_erase_zero_blockFreqSupport : ∀ {s r m K b : ℕ},
  K < b → s ≤ r → ∀ {ξ : ℤ}, ξ ∈ (blockFreqSupport r m K b).erase 0 → ξ ≠ 0 ∧ ↑b ^ s ∣ ξ ∧ ↑b ^ r ≤ |ξ| ∧ ↑b ^ s ≤ |ξ|
sum_norm_blockRowCoeff_eq_pow : ∀ (K : ℕ) (c : ℤ → ℂ) (m : ℕ),
  ∑ h ∈ freqBox m K, ‖blockRowCoeff c h‖ = trigL1Norm K c ^ m
sum_norm_groupedBlockCoeff_le_pow : ∀ (K : ℕ) (c : ℤ → ℂ) (r m b : ℕ),
  ∑ ξ ∈ blockFreqSupport r m K b, ‖groupedBlockCoeff K c r m b ξ‖ ≤ trigL1Norm K c ^ m
@sum_norm_nonzero_groupedBlockCoeff_le : ∀ {r m K b : ℕ},
  K < b →
    ∀ (c : ℤ → ℂ),
      ∑ ξ ∈ (blockFreqSupport r m K b).erase 0, ‖groupedBlockCoeff K c r m b ξ‖ ≤ trigL1Norm K c ^ m - ‖c 0‖ ^ m
@integral_trigBlockProd_unit : ∀ {r m K b : ℕ},
  K < b → ∀ (c : ℤ → ℂ), ∫ (x : ℝ) in 0..1, trigBlockProd K c r m b x = c 0 ^ m
a1CertCoeffs : ℤ → ℂ
trigL1Norm_a1CertCoeffs : trigL1Norm 2 a1CertCoeffs = 118 / 45
a1CertCoeffs_two_copy_integral_contrast : ∫ (x : ℝ) in 0..1, trigBlockProd 2 a1CertCoeffs 0 2 2 x =
    ↑((26 / 27) ^ 2 + 2 * (224 / 405) * (112 / 405)) ∧
  (26 / 27) ^ 2 < (∫ (x : ℝ) in 0..1, trigBlockProd 2 a1CertCoeffs 0 2 2 x).re ∧
    ∀ (b : ℕ), 3 ≤ b → ∫ (x : ℝ) in 0..1, trigBlockProd 2 a1CertCoeffs 0 2 b x = ↑((26 / 27) ^ 2)
Phase94Fourier.fourierCoeff : Measure ℝ → ℤ → ℂ
integrable_trigBlockProd : ∀ (μ : Measure ℝ) [IsFiniteMeasure μ] (K : ℕ) (c : ℤ → ℂ) (r m b : ℕ),
  Integrable (trigBlockProd K c r m b) μ
integral_trigBlockProd_eq : ∀ (μ : Measure ℝ) [IsFiniteMeasure μ] (K : ℕ) (c : ℤ → ℂ) (r m b : ℕ),
  ∫ (x : ℝ), trigBlockProd K c r m b x ∂μ =
    ∑ ξ ∈ blockFreqSupport r m K b, groupedBlockCoeff K c r m b ξ * Phase94Fourier.fourierCoeff μ (-ξ)
norm_integral_trigBlockProd_sub_const_le : ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ] {s r m K b : ℕ},
  K < b →
    s ≤ r →
      ∀ (c : ℤ → ℂ) {T : ℝ},
        0 ≤ T →
          (∀ (h : ℤ), h ≠ 0 → ↑b ^ s ≤ |h| → ‖Phase94Fourier.fourierCoeff μ h‖ ≤ T) →
            ‖∫ (x : ℝ), trigBlockProd K c r m b x ∂μ - c 0 ^ m‖ ≤ (trigL1Norm K c ^ m - ‖c 0‖ ^ m) * T
norm_integral_trigBlockProd_le : ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ] {s r m K b : ℕ},
  K < b →
    s ≤ r →
      ∀ (c : ℤ → ℂ) {T : ℝ},
        0 ≤ T →
          (∀ (h : ℤ), h ≠ 0 → ↑b ^ s ≤ |h| → ‖Phase94Fourier.fourierCoeff μ h‖ ≤ T) →
            ‖∫ (x : ℝ), trigBlockProd K c r m b x ∂μ‖ ≤ ‖c 0‖ ^ m + trigL1Norm K c ^ m * T
integral_real_trigBlockProd_le : ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ] {s r m K b : ℕ},
  K < b →
    s ≤ r →
      ∀ {c : ℤ → ℂ},
        (∀ (y : ℝ), (trigPoly K c y).im = 0) →
          ∀ {T : ℝ},
            0 ≤ T →
              (∀ (h : ℤ), h ≠ 0 → ↑b ^ s ≤ |h| → ‖Phase94Fourier.fourierCoeff μ h‖ ≤ T) →
                ∫ (x : ℝ), ∏ i, (trigPoly K c (↑b ^ (r + ↑i) * x)).re ∂μ ≤ (c 0).re ^ m + trigL1Norm K c ^ m * T
blockArcCount : ℕ → ℝ → ℝ → ℝ → ℕ → ℕ → ℕ
blockExcessEvent : ℕ → ℝ → ℝ → ℕ → ℕ → ℝ → Set ℝ
measurableSet_blockExcessEvent : ∀ (b : ℕ) (s_arc ℓ_arc : ℝ) (r m : ℕ) (q : ℝ),
  MeasurableSet (blockExcessEvent b s_arc ℓ_arc r m q)
@const_pow_lt_exp_neg_mul : ∀ {c₀ ρ : ℝ},
  0 ≤ c₀ → c₀ < Real.exp (-ρ) → ∀ {m : ℕ}, 1 ≤ m → c₀ ^ m < Real.exp (-ρ * ↑m) ∧ 0 < Real.exp (-ρ * ↑m) - c₀ ^ m
measure_le_integral_of_continuous_majorant : ∀ (μ : Measure ℝ) [IsFiniteMeasure μ] {E : Set ℝ} {g : ℝ → ℝ},
  Continuous g →
    (∀ (x : ℝ), 0 ≤ g x) →
      (∀ x ∈ E, 1 ≤ g x) → Integrable g μ → (μ E).toReal ≤ ∫ (x : ℝ), g x ∂μ ∧ μ E ≤ ENNReal.ofReal (∫ (x : ℝ), g x ∂μ)
measure_blockExcessEvent_le : ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ] {s r m K b : ℕ},
  K < b →
    s ≤ r →
      ∀ {c : ℤ → ℂ} {s_arc ℓ_arc q t ρ C T : ℝ},
        (∀ (y : ℝ), (trigPoly K c y).im = 0) →
          (∀ (y : ℝ), 0 ≤ (trigPoly K c y).re) →
            0 ≤ t →
              (∀ y ∈ Set.Ico 0 1,
                  Real.exp (t * ((if inCircularArc s_arc ℓ_arc y then 1 else 0) - q)) ≤ (trigPoly K c y).re) →
                (c 0).re ≤ Real.exp (-ρ) →
                  trigL1Norm K c ≤ C →
                    0 ≤ T →
                      (∀ (h : ℤ), h ≠ 0 → ↑b ^ s ≤ |h| → ‖Phase94Fourier.fourierCoeff μ h‖ ≤ T) →
                        (μ (blockExcessEvent b s_arc ℓ_arc r m q)).toReal ≤ Real.exp (-ρ * ↑m) + C ^ m * T ∧
                          μ (blockExcessEvent b s_arc ℓ_arc r m q) ≤ ENNReal.ofReal (Real.exp (-ρ * ↑m) + C ^ m * T)
abs_frequency_sub_shifted_le : ∀ (u : ℕ → ℝ) (a c : ℝ) {s N : ℕ},
  s < N → |frequency u a c N - frequency (fun i => u (s + i)) a c (N - s)| ≤ ↑s / ↑N
abs_seqDiscrepancy_sub_shifted_le : ∀ (u : ℕ → ℝ) {s N : ℕ},
  s < N → |seqDiscrepancy u N - seqDiscrepancy (fun i => u (s + i)) (N - s)| ≤ ↑s / ↑N
abs_radixDiscrepancy_sub_shifted_le : ∀ (b : ℕ) (x : ℝ) {s N : ℕ},
  s < N → |radixDiscrepancy b x N - radixDiscrepancy b (↑b ^ s * x) (N - s)| ≤ ↑s / ↑N
abs_starDiscrepancy_sub_shifted_le : ∀ (b : ℕ) (x : ℝ) {s N : ℕ},
  s < N → |starDiscrepancy b x N - starDiscrepancy b (↑b ^ s * x) (N - s)| ≤ ↑s / ↑N
@exists_retained_gridArc_of_radixDiscrepancy_gt : ∀ {b g s N : ℕ} {x ε d δ : ℝ},
  1 ≤ g →
    s < N →
      0 < d →
        0 ≤ δ →
          ↑s ≤ δ * ↑N →
            2 / ↑g < ε - δ - d →
              ε < radixDiscrepancy b x N →
                ∃ i < g,
                  ∃ k < g,
                    1 ≤ k ∧
                      ↑k / ↑g + d < 1 ∧
                        ↑N * (↑k / ↑g + d) < ↑(blockArcCount b x (↑i / ↑g) (↑k / ↑g) 0 N) ∧
                          x ∈ blockExcessEvent b (↑i / ↑g) (↑k / ↑g) s (N - s) (↑k / ↑g + d)
bernoulliKL : ℝ → ℝ → ℝ
bernoulliRateI : ℝ → ℝ
@bernoulli_tilt_mean_eq_exp_neg_kl : ∀ {p q : ℝ},
  0 < p →
    p < q →
      q < 1 →
        have t := Real.log (q * (1 - p) / (p * (1 - q)));
        have a := Real.exp (-t * q);
        have w := a * (Real.exp t - 1);
        0 < t ∧
          0 < w ∧
            a + w * 0 = Real.exp (t * (0 - q)) ∧
              a + w * 1 = Real.exp (t * (1 - q)) ∧ a + w * p = Real.exp (-bernoulliKL q p)
@two_mul_sq_le_bernoulliKL : ∀ {q p : ℝ}, 0 < q → q < 1 → 0 < p → p < 1 → 2 * (q - p) ^ 2 ≤ bernoulliKL q p
@two_mul_sq_le_bernoulliRateI : ∀ {r : ℝ}, 0 < r → r < 1 → 2 * r ^ 2 ≤ bernoulliRateI r
bernoulliRateI_mono : MonotoneOn bernoulliRateI (Set.Ioo 0 1)
@bernoulliKL_joint_convex : ∀ {q₁ p₁ q₂ p₂ a b : ℝ},
  0 < q₁ →
    q₁ < 1 →
      0 < p₁ →
        p₁ < 1 →
          0 < q₂ →
            q₂ < 1 →
              0 < p₂ →
                p₂ < 1 →
                  0 ≤ a →
                    0 ≤ b →
                      a + b = 1 →
                        bernoulliKL (a * q₁ + b * q₂) (a * p₁ + b * p₂) ≤ a * bernoulliKL q₁ p₁ + b * bernoulliKL q₂ p₂
convexOn_bernoulliRateI : ConvexOn ℝ (Set.Ioo 0 1) bernoulliRateI
continuousOn_bernoulliRateI : ContinuousOn bernoulliRateI (Set.Ioo 0 1)
@exists_trig_majorant_for_arc : ∀ {s_arc p d ρ : ℝ},
  0 ≤ s_arc →
    s_arc < 1 →
      0 < d →
        d < 1 →
          0 < p →
            p + d < 1 →
              ρ < bernoulliRateI d →
                ∃ K c t,
                  1 ≤ K ∧
                    0 < t ∧
                      (∀ (y : ℝ), (trigPoly K c y).im = 0) ∧
                        (∀ (y : ℝ), 0 < (trigPoly K c y).re) ∧
                          (∀ y ∈ Set.Ico 0 1,
                              Real.exp (t * ((if inCircularArc s_arc p y then 1 else 0) - (p + d))) ≤
                                (trigPoly K c y).re) ∧
                            (c 0).re < Real.exp (-ρ)
@exists_uniform_grid_trig_majorants : ∀ {g : ℕ} {d ρ : ℝ},
  1 ≤ g →
    0 < d →
      d < 1 →
        ρ < bernoulliRateI d →
          ∃ K C c t,
            1 ≤ K ∧
              1 ≤ C ∧
                ∀ i < g,
                  ∀ k < g,
                    1 ≤ k →
                      ↑k / ↑g + d < 1 →
                        0 < t (i, k) ∧
                          (∀ (y : ℝ), (trigPoly K (c (i, k)) y).im = 0) ∧
                            (∀ (y : ℝ), 0 ≤ (trigPoly K (c (i, k)) y).re) ∧
                              (∀ y ∈ Set.Ico 0 1,
                                  Real.exp
                                      (t (i, k) *
                                        ((if inCircularArc (↑i / ↑g) (↑k / ↑g) y then 1 else 0) - (↑k / ↑g + d))) ≤
                                    (trigPoly K (c (i, k)) y).re) ∧
                                (c (i, k) 0).re < Real.exp (-ρ) ∧ trigL1Norm K (c (i, k)) ≤ C
@dyadic_cluster_starDiscrepancy_gt : ∀ {N k : ℕ} {x ε : ℝ},
  1 ≤ N →
    0 ≤ x →
      x < (1 / 2) ^ (N + k) →
        (1 / 2) ^ k < 1 - ε →
          ε < starDiscrepancy 2 x N ∧ ε < radixDiscrepancy 2 x N ∧ starBaseRange x N ε = 1 ∧ extremeBaseRange x N ε = 1
contiguousPrefixBlocks : ℕ → ℕ → ℕ → List (ℕ × ℕ)
a1Blocks : ℕ → ℕ → ℕ → List (ℕ × ℕ)
@a1Blocks_of_le : ∀ {s M m₀ : ℕ}, M ≤ m₀ → a1Blocks s M m₀ = [(s, M)]
a1Blocks_eq_boundary : ∀ (s m₀ : ℕ), a1Blocks s m₀ m₀ = [(s, m₀)]
@a1Blocks_mem_bounds : ∀ {s M m₀ : ℕ},
  1 ≤ M →
    1 ≤ m₀ →
      ∀ {blk : ℕ × ℕ},
        blk ∈ a1Blocks s M m₀ → s ≤ blk.1 ∧ 1 ≤ blk.2 ∧ blk.2 ≤ 2 * m₀ ∧ (m₀ < M → m₀ ≤ blk.2 ∧ blk.2 < 2 * m₀)
@sum_a1Blocks_eq_range_sum : ∀ {s M m₀ : ℕ},
  1 ≤ M →
    1 ≤ m₀ →
      ∀ (f : ℕ → ℝ),
        (List.map (fun blk => ∑ i ∈ range blk.2, f (blk.1 + i)) (a1Blocks s M m₀)).sum = ∑ i ∈ range M, f (s + i)
@sum_a1Blocks_len_eq : ∀ {s M m₀ : ℕ}, 1 ≤ M → 1 ≤ m₀ → (List.map Prod.snd (a1Blocks s M m₀)).sum = M
@exists_a1Block_sum_gt : ∀ {s M m₀ : ℕ},
  1 ≤ M →
    1 ≤ m₀ →
      ∀ {f : ℕ → ℝ} {q : ℝ},
        ↑M * q < ∑ i ∈ range M, f (s + i) → ∃ blk ∈ a1Blocks s M m₀, ↑blk.2 * q < ∑ i ∈ range blk.2, f (blk.1 + i)
blockExcessEvent_subset_biUnion_a1Blocks : ∀ (b : ℕ) (s_arc ℓ_arc : ℝ) {s M m₀ : ℕ},
  1 ≤ M →
    1 ≤ m₀ →
      ∀ (q : ℝ),
        blockExcessEvent b s_arc ℓ_arc s M q ⊆
          ⋃ blk ∈ (a1Blocks s M m₀).toFinset, blockExcessEvent b s_arc ℓ_arc blk.1 blk.2 q
a1_split_controls_1754_1755_1756_4096 : ∀ (s : ℕ),
  a1Blocks s 1754 1755 = [(s, 1754)] ∧
    a1Blocks s 1755 1755 = [(s, 1755)] ∧
      a1Blocks s 1756 1755 = [(s, 1756)] ∧ a1Blocks 128 3968 1864 = [(128, 1864), (1992, 2104)]
measure_radixDiscrepancy_gt_single_block : ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ] {b g s N K : ℕ} {ε d δ ρ C T : ℝ}
  {c : ℕ × ℕ → ℤ → ℂ} {t : ℕ × ℕ → ℝ},
  1 ≤ g →
    s < N →
      0 < d →
        0 ≤ δ →
          ↑s ≤ δ * ↑N →
            2 / ↑g < ε - δ - d →
              K < b →
                1 ≤ C →
                  0 ≤ T →
                    (∀ i < g,
                        ∀ k < g,
                          1 ≤ k →
                            ↑k / ↑g + d < 1 →
                              0 < t (i, k) ∧
                                (∀ (y : ℝ), (trigPoly K (c (i, k)) y).im = 0) ∧
                                  (∀ (y : ℝ), 0 ≤ (trigPoly K (c (i, k)) y).re) ∧
                                    (∀ y ∈ Set.Ico 0 1,
                                        Real.exp
                                            (t (i, k) *
                                              ((if inCircularArc (↑i / ↑g) (↑k / ↑g) y then 1 else 0) -
                                                (↑k / ↑g + d))) ≤
                                          (trigPoly K (c (i, k)) y).re) ∧
                                      (c (i, k) 0).re < Real.exp (-ρ) ∧ trigL1Norm K (c (i, k)) ≤ C) →
                      (∀ (h : ℤ), h ≠ 0 → ↑b ^ s ≤ |h| → ‖Phase94Fourier.fourierCoeff μ h‖ ≤ T) →
                        μ {x | ε < radixDiscrepancy b x N} ≤
                          ENNReal.ofReal (↑g ^ 2 * (Real.exp (-ρ * ↑(N - s)) + C ^ (N - s) * T))
measure_radixDiscrepancy_gt_a1Blocks : ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ] {b g s N K m₀ : ℕ} {ε d δ ρ C T : ℝ}
  {c : ℕ × ℕ → ℤ → ℂ} {t : ℕ × ℕ → ℝ},
  1 ≤ g →
    s < N →
      1 ≤ m₀ →
        0 < d →
          0 ≤ δ →
            0 ≤ ρ →
              ↑s ≤ δ * ↑N →
                2 / ↑g < ε - δ - d →
                  K < b →
                    1 ≤ C →
                      0 ≤ T →
                        (∀ i < g,
                            ∀ k < g,
                              1 ≤ k →
                                ↑k / ↑g + d < 1 →
                                  0 < t (i, k) ∧
                                    (∀ (y : ℝ), (trigPoly K (c (i, k)) y).im = 0) ∧
                                      (∀ (y : ℝ), 0 ≤ (trigPoly K (c (i, k)) y).re) ∧
                                        (∀ y ∈ Set.Ico 0 1,
                                            Real.exp
                                                (t (i, k) *
                                                  ((if inCircularArc (↑i / ↑g) (↑k / ↑g) y then 1 else 0) -
                                                    (↑k / ↑g + d))) ≤
                                              (trigPoly K (c (i, k)) y).re) ∧
                                          (c (i, k) 0).re < Real.exp (-ρ) ∧ trigL1Norm K (c (i, k)) ≤ C) →
                          (∀ (h : ℤ), h ≠ 0 → ↑b ^ s ≤ |h| → ‖Phase94Fourier.fourierCoeff μ h‖ ≤ T) →
                            μ {x | ε < radixDiscrepancy b x N} ≤
                              if N - s ≤ m₀ then ENNReal.ofReal (↑g ^ 2 * (Real.exp (-ρ * ↑(N - s)) + C ^ (N - s) * T))
                              else ENNReal.ofReal (↑g ^ 2 * ↑N * (Real.exp (-ρ * ↑m₀) + C ^ (2 * m₀) * T))
four_ranges_chain : ∀ (x : ℝ) (N : ℕ) (ε : ℝ),
  persistentExtremeBaseRange x N ε ≤ extremeBaseRange x N ε ∧
    persistentExtremeBaseRange x N ε ≤ persistentStarBaseRange x N ε ∧
      extremeBaseRange x N ε ≤ starBaseRange x N ε ∧ persistentStarBaseRange x N ε ≤ starBaseRange x N ε
erealLogENat : ℕ∞ → EReal
scaledLogRange : (ℕ → ℕ∞) → ℕ → EReal
@scaledLogRange_mono : ∀ {R₁ R₂ : ℕ → ℕ∞},
  (∀ (N : ℕ), 1 ≤ R₁ N) → (∀ (N : ℕ), R₁ N ≤ R₂ N) → ∀ (N : ℕ), scaledLogRange R₁ N ≤ scaledLogRange R₂ N
@liminf_scaledLogRange_ge_of_eventually_exp_floor : ∀ {R : ℕ → ℕ∞} {lam : ℝ},
  0 < lam → (∀ᶠ (N : ℕ) in atTop, ↑⌊Real.exp (lam * ↑N)⌋₊ ≤ R N) → ↑lam ≤ liminf (scaledLogRange R) atTop
ae_four_ranges_of_summable_large_bases : ∀ (μ : Measure ℝ) [IsFiniteMeasure μ] {b₀ : ℕ} {ε lam : ℝ},
  2 ≤ b₀ →
    0 < ε →
      0 < lam →
        (∀ b ∈ Ico 2 b₀, ∀ᵐ (x : ℝ) ∂μ, Tendsto (fun N => radixDiscrepancy b x N) atTop (nhds 0)) →
          ∀ {W : ℕ → ℝ},
            Summable W →
              (∀ᶠ (N : ℕ) in atTop,
                  μ {x | ∃ b ∈ Icc b₀ ⌊Real.exp (lam * ↑N)⌋₊, ε < radixDiscrepancy b x N} ≤ ENNReal.ofReal (W N)) →
                ∀ᵐ (x : ℝ) ∂μ,
                  (∀ᶠ (N : ℕ) in atTop, ↑⌊Real.exp (lam * ↑N)⌋₊ ≤ persistentExtremeBaseRange x N ε) ∧
                    (∀ᶠ (N : ℕ) in atTop, ↑⌊Real.exp (lam * ↑N)⌋₊ ≤ extremeBaseRange x N ε) ∧
                      (∀ᶠ (N : ℕ) in atTop, ↑⌊Real.exp (lam * ↑N)⌋₊ ≤ persistentStarBaseRange x N ε) ∧
                        (∀ᶠ (N : ℕ) in atTop, ↑⌊Real.exp (lam * ↑N)⌋₊ ≤ starBaseRange x N ε) ∧
                          ↑lam ≤ liminf (scaledLogRange fun N => persistentExtremeBaseRange x N ε) atTop ∧
                            ↑lam ≤ liminf (scaledLogRange fun N => extremeBaseRange x N ε) atTop ∧
                              ↑lam ≤ liminf (scaledLogRange fun N => persistentStarBaseRange x N ε) atTop ∧
                                ↑lam ≤ liminf (scaledLogRange fun N => starBaseRange x N ε) atTop
ae_four_ranges_of_summable_all_bases : ∀ (μ : Measure ℝ) [IsFiniteMeasure μ] {ε lam : ℝ},
  0 < ε →
    0 < lam →
      ∀ {W : ℕ → ℝ},
        Summable W →
          (∀ᶠ (N : ℕ) in atTop,
              μ {x | ∃ b ∈ Icc 2 ⌊Real.exp (lam * ↑N)⌋₊, ε < radixDiscrepancy b x N} ≤ ENNReal.ofReal (W N)) →
            ∀ᵐ (x : ℝ) ∂μ,
              (∀ᶠ (N : ℕ) in atTop, ↑⌊Real.exp (lam * ↑N)⌋₊ ≤ persistentExtremeBaseRange x N ε) ∧
                (∀ᶠ (N : ℕ) in atTop, ↑⌊Real.exp (lam * ↑N)⌋₊ ≤ extremeBaseRange x N ε) ∧
                  (∀ᶠ (N : ℕ) in atTop, ↑⌊Real.exp (lam * ↑N)⌋₊ ≤ persistentStarBaseRange x N ε) ∧
                    (∀ᶠ (N : ℕ) in atTop, ↑⌊Real.exp (lam * ↑N)⌋₊ ≤ starBaseRange x N ε) ∧
                      ↑lam ≤ liminf (scaledLogRange fun N => persistentExtremeBaseRange x N ε) atTop ∧
                        ↑lam ≤ liminf (scaledLogRange fun N => extremeBaseRange x N ε) atTop ∧
                          ↑lam ≤ liminf (scaledLogRange fun N => persistentStarBaseRange x N ε) atTop ∧
                            ↑lam ≤ liminf (scaledLogRange fun N => starBaseRange x N ε) atTop
ae_single_set_four_ranges_of_rat_squeezing : ∀ (μ : Measure ℝ) {I : ℝ → ℝ},
  ContinuousOn I (Set.Ioo 0 1) →
    (∀ (r : ℚ),
        0 < ↑r →
          ↑r < 1 →
            ∀ (q : ℚ),
              0 < ↑q →
                ↑q < I ↑r →
                  ∀ᵐ (x : ℝ) ∂μ, ∀ᶠ (N : ℕ) in atTop, ↑⌊Real.exp (↑q * ↑N)⌋₊ ≤ persistentExtremeBaseRange x N ↑r) →
      ∃ Ω,
        MeasurableSet Ω ∧
          μ Ωᶜ = 0 ∧
            ∀ x ∈ Ω,
              ∀ ε ∈ Set.Ioo 0 1,
                (∀ (lam : ℝ),
                    0 < lam →
                      lam < I ε →
                        (∀ᶠ (N : ℕ) in atTop, ↑⌊Real.exp (lam * ↑N)⌋₊ ≤ persistentExtremeBaseRange x N ε) ∧
                          (∀ᶠ (N : ℕ) in atTop, ↑⌊Real.exp (lam * ↑N)⌋₊ ≤ extremeBaseRange x N ε) ∧
                            (∀ᶠ (N : ℕ) in atTop, ↑⌊Real.exp (lam * ↑N)⌋₊ ≤ persistentStarBaseRange x N ε) ∧
                              ∀ᶠ (N : ℕ) in atTop, ↑⌊Real.exp (lam * ↑N)⌋₊ ≤ starBaseRange x N ε) ∧
                  ↑(I ε) ≤ liminf (scaledLogRange fun N => persistentExtremeBaseRange x N ε) atTop ∧
                    ↑(I ε) ≤ liminf (scaledLogRange fun N => extremeBaseRange x N ε) atTop ∧
                      ↑(I ε) ≤ liminf (scaledLogRange fun N => persistentStarBaseRange x N ε) atTop ∧
                        ↑(I ε) ≤ liminf (scaledLogRange fun N => starBaseRange x N ε) atTop
expSum : ℕ → ℤ → ℕ → ℝ → ℂ
integral_norm_sq_expSum_le : ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ] {W : ℕ → ℝ},
  (∀ (j : ℕ), 0 ≤ W j) →
    (Summable fun j => ↑j * W j) →
      (∀ (j : ℕ), 1 ≤ j → ∀ (ξ : ℤ), 2 ^ (j - 1) ≤ |ξ| → ‖Phase94Fourier.fourierCoeff μ ξ‖ ≤ W j) →
        ∀ {b : ℕ},
          2 ≤ b →
            ∀ {h : ℤ},
              h ≠ 0 →
                ∀ (N : ℕ),
                  ∫ (x : ℝ), ‖expSum b h N x‖ ^ 2 ∂μ ≤ ↑N + 2 * ∑ j ∈ range N, ↑j * W j ∧
                    ∫ (x : ℝ), ‖expSum b h N x‖ ^ 2 ∂μ ≤ (1 + 2 * ∑' (j : ℕ), ↑j * W j) * ↑N
ae_absoluteNormal_of_summable_dyadic_fourierTail : ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ] {W : ℕ → ℝ},
  (∀ (j : ℕ), 0 ≤ W j) →
    (Summable fun j => ↑j * W j) →
      (∀ (j : ℕ), 1 ≤ j → ∀ (ξ : ℤ), 2 ^ (j - 1) ≤ |ξ| → ‖Phase94Fourier.fourierCoeff μ ξ‖ ≤ W j) →
        ∀ᵐ (x : ℝ) ∂μ, AbsoluteNormal x ∧ ∀ (b : ℕ), 2 ≤ b → Tendsto (fun N => radixDiscrepancy b x N) atTop (nhds 0)
ae_polynomial_fourier_decay_lower_law : ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ] {L σ : ℝ},
  0 ≤ L →
    0 < σ →
      (∀ (h : ℤ), h ≠ 0 → ‖Phase94Fourier.fourierCoeff μ h‖ ≤ L * |↑h| ^ (-σ)) →
        ∃ Ω,
          MeasurableSet Ω ∧
            μ Ω = 1 ∧
              ∀ x ∈ Ω,
                AbsoluteNormal x ∧
                  ∀ ε ∈ Set.Ioo 0 1,
                    (∀ (lam : ℝ),
                        0 < lam →
                          lam < bernoulliRateI ε →
                            (∀ᶠ (N : ℕ) in atTop, ↑⌊Real.exp (lam * ↑N)⌋₊ ≤ persistentExtremeBaseRange x N ε) ∧
                              (∀ᶠ (N : ℕ) in atTop, ↑⌊Real.exp (lam * ↑N)⌋₊ ≤ extremeBaseRange x N ε) ∧
                                (∀ᶠ (N : ℕ) in atTop, ↑⌊Real.exp (lam * ↑N)⌋₊ ≤ persistentStarBaseRange x N ε) ∧
                                  ∀ᶠ (N : ℕ) in atTop, ↑⌊Real.exp (lam * ↑N)⌋₊ ≤ starBaseRange x N ε) ∧
                      ↑(bernoulliRateI ε) ≤ liminf (scaledLogRange fun N => persistentExtremeBaseRange x N ε) atTop ∧
                        ↑(bernoulliRateI ε) ≤ liminf (scaledLogRange fun N => extremeBaseRange x N ε) atTop ∧
                          ↑(bernoulliRateI ε) ≤ liminf (scaledLogRange fun N => persistentStarBaseRange x N ε) atTop ∧
                            ↑(bernoulliRateI ε) ≤ liminf (scaledLogRange fun N => starBaseRange x N ε) atTop
ae_subexponential_fourier_decay_lower_law : ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ],
  (∀ (A : ℝ),
      0 < A →
        ∃ H_A, 1 ≤ H_A ∧ ∀ (h : ℤ), H_A ≤ |↑h| → ‖Phase94Fourier.fourierCoeff μ h‖ ≤ Real.exp (-A * √(Real.log |↑h|))) →
    ∃ Ω,
      MeasurableSet Ω ∧
        μ Ω = 1 ∧
          ∀ x ∈ Ω,
            AbsoluteNormal x ∧
              ∀ ε ∈ Set.Ioo 0 1,
                (∀ (lam : ℝ),
                    0 < lam →
                      lam < bernoulliRateI ε →
                        (∀ᶠ (N : ℕ) in atTop, ↑⌊Real.exp (lam * ↑N)⌋₊ ≤ persistentExtremeBaseRange x N ε) ∧
                          (∀ᶠ (N : ℕ) in atTop, ↑⌊Real.exp (lam * ↑N)⌋₊ ≤ extremeBaseRange x N ε) ∧
                            (∀ᶠ (N : ℕ) in atTop, ↑⌊Real.exp (lam * ↑N)⌋₊ ≤ persistentStarBaseRange x N ε) ∧
                              ∀ᶠ (N : ℕ) in atTop, ↑⌊Real.exp (lam * ↑N)⌋₊ ≤ starBaseRange x N ε) ∧
                  ↑(bernoulliRateI ε) ≤ liminf (scaledLogRange fun N => persistentExtremeBaseRange x N ε) atTop ∧
                    ↑(bernoulliRateI ε) ≤ liminf (scaledLogRange fun N => extremeBaseRange x N ε) atTop ∧
                      ↑(bernoulliRateI ε) ≤ liminf (scaledLogRange fun N => persistentStarBaseRange x N ε) atTop ∧
                        ↑(bernoulliRateI ε) ≤ liminf (scaledLogRange fun N => starBaseRange x N ε) atTop
ae_fixed_const_subexp_positive_lower_rate : ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ] {c₀ H₀ : ℝ},
  0 < c₀ →
    1 ≤ H₀ →
      (∀ (h : ℤ), H₀ ≤ |↑h| → ‖Phase94Fourier.fourierCoeff μ h‖ ≤ Real.exp (-c₀ * √(Real.log |↑h|))) →
        ∃ Ω,
          MeasurableSet Ω ∧
            μ Ω = 1 ∧
              ∀ x ∈ Ω,
                AbsoluteNormal x ∧
                  ∀ ε ∈ Set.Ioo 0 1,
                    0 < liminf (scaledLogRange fun N => persistentExtremeBaseRange x N ε) atTop ∧
                      0 < liminf (scaledLogRange fun N => extremeBaseRange x N ε) atTop ∧
                        0 < liminf (scaledLogRange fun N => persistentStarBaseRange x N ε) atTop ∧
                          0 < liminf (scaledLogRange fun N => starBaseRange x N ε) atTop
fracDigit : ℕ → ℝ → ℕ → ℤ
@fracDigit_bounds : ∀ {b k : ℕ}, 1 ≤ b → 1 ≤ k → ∀ (x : ℝ), 0 ≤ fracDigit b x k ∧ fracDigit b x k < ↑b
@two_matching_digits_diff_equal : ∀ {b k : ℕ},
  2 ≤ b →
    1 ≤ k →
      ∀ {x y : ℝ},
        fracDigit b x k = fracDigit b y k →
          fracDigit b x (k + 1) = fracDigit b y (k + 1) →
            (fracDigit b (x - y) k = 0 ∧ fracDigit b (x - y) (k + 1) = 0 ∨
                fracDigit b (x - y) k = ↑b - 1 ∧ fracDigit b (x - y) (k + 1) = ↑b - 1) ∧
              fracDigit b (x - y) k = fracDigit b (x - y) (k + 1)
hammingDigits : ℕ → ℝ → ℝ → ℕ → ℕ
adjDigitChanges : ℕ → ℝ → ℕ → ℕ
@adjDigitChanges_diff_le_two_mul_hamming_sub_endpoints : ∀ {b N : ℕ},
  2 ≤ b →
    2 ≤ N →
      ∀ (x y : ℝ),
        ((adjDigitChanges b (x - y) N + if fracDigit b x 1 ≠ fracDigit b y 1 then 1 else 0) +
            if fracDigit b x N ≠ fracDigit b y N then 1 else 0) ≤
          2 * hammingDigits b x y N
@e3_sharpness_and_unit_ratio_controls : ∀ {b : ℕ},
  2 ≤ b →
    (hammingDigits b (1 / ↑b ^ 2) 0 3 = 1 ∧
        adjDigitChanges b (1 / ↑b ^ 2 - 0) 3 = 2 ∧
          fracDigit b (1 / ↑b ^ 2) 1 = fracDigit b 0 1 ∧ fracDigit b (1 / ↑b ^ 2) 3 = fracDigit b 0 3) ∧
      ∀ (y : ℝ) (N : ℕ), hammingDigits b (y + Real.log 1) y N = 0

'NormalityChecker.Phase94Fourier.lowest_nonzero_digit_modEq' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.zero_row_of_bounded_radix_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.shiftedRadixFreq_nonzero_multiple_and_abs_ge' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.sharp_threshold_zero_freq_failure' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.exists_nonzero_collision_of_lt_le_two_mul' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.collision_without_zero_freq_K2_b3' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.trigBlockProd_eq_sum_grouped' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.groupedBlockCoeff_zero_eq_pow' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.sum_norm_nonzero_groupedBlockCoeff_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.trigL1Norm_a1CertCoeffs' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.a1CertCoeffs_two_copy_integral_contrast' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.norm_integral_trigBlockProd_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.integral_real_trigBlockProd_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.measure_blockExcessEvent_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.abs_radixDiscrepancy_sub_shifted_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.exists_retained_gridArc_of_radixDiscrepancy_gt' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.two_mul_sq_le_bernoulliRateI' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.convexOn_bernoulliRateI' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.continuousOn_bernoulliRateI' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.exists_trig_majorant_for_arc' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.exists_uniform_grid_trig_majorants' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.dyadic_cluster_starDiscrepancy_gt' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.a1Blocks_mem_bounds' depends on axioms: [propext, Quot.sound]
'NormalityChecker.Phase94Fourier.exists_a1Block_sum_gt' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.a1_split_controls_1754_1755_1756_4096' depends on axioms: [propext]
'NormalityChecker.Phase94Fourier.measure_radixDiscrepancy_gt_single_block' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.measure_radixDiscrepancy_gt_a1Blocks' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.liminf_scaledLogRange_ge_of_eventually_exp_floor' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.ae_four_ranges_of_summable_large_bases' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.ae_single_set_four_ranges_of_rat_squeezing' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.integral_norm_sq_expSum_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.ae_absoluteNormal_of_summable_dyadic_fourierTail' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.ae_polynomial_fourier_decay_lower_law' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.ae_subexponential_fourier_decay_lower_law' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.ae_fixed_const_subexp_positive_lower_rate' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.two_matching_digits_diff_equal' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.adjDigitChanges_diff_le_two_mul_hamming_sub_endpoints' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase94Fourier.e3_sharpness_and_unit_ratio_controls' depends on axioms: [propext, Classical.choice, Quot.sound]
```
