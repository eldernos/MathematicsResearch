# Phase 98 Wave 1 Track A3 — Binomial Mode Lower Bound, KL Likelihood Transfer & Base-Independent Tensor Expansion

**Evidence scope:** `Kernel-verified` for all **41** public declarations (**91** total audited constants) in [`NormalityChecker/Phase98BinomialTensor.lean`](../../../NormalityChecker/Phase98BinomialTensor.lean), replayed with `leanchecker` under Lean `v4.36.0` (`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`) from `[propext, Classical.choice, Quot.sound]` only, with zero `sorry`, zero `admit`, zero new axioms, and zero compiler warnings (`--wfail` and `-DwarningAsError=true`). Cross-model review and kernel replay are not independent human peer review.

---

## 1. Purpose and Boundary with Wave 1 A1–A2 and Wave 2 A4

Track A3 supplies the combinatorial binomial-mode lower bound, exact Bernoulli relative-entropy likelihood transfer, and base-independent Fourier-tensor expansion in namespace `NormalityChecker.Phase98Upper` needed by Wave 2 A4 to construct `NormalityChecker.Phase95Order.UpperTaperTestHypothesis`:

1. **A3a (`binomTail` and mode-to-KL transfer):**
   - Defines `binomTail r k p` directly over subsets `S ⊆ Fin r` with `k ≤ S.card` so it matches the `0`-vector evaluation of `tailTensorCoeffs r k c` term-for-term.
   - Proves `0 ≤ binomTail r k p ≤ 1` (`binomTail_nonneg`, `binomTail_le_one`) and the single-slice lower bound `binomTail_ge_single_term` for `0 ≤ p ≤ 1`.
   - Proves by cleared adjacent binomial ratios (`r.choose (j + 1) * (j + 1) = r.choose j * (r - j)`) that for `1 ≤ r`, `1 ≤ k < r`, and `v = (k : ℝ) / (r : ℝ) ∈ (0, 1)`, the `k`-th binomial atom at parameter `v` dominates every `0 ≤ j ≤ r` (`binomAtom_le_mode`) and therefore has mass at least `1 / (r + 1)` (`inv_succ_le_binomAtom_mode`).
   - Proves the exact KL likelihood-ratio identity `binom_kl_likelihood_ratio` (`binom_kl_likelihood_ratio_div`) and the combined master bound `binomTail_ge_inv_succ_mul_exp_neg_kl`:
     `(1 / ((r : ℝ) + 1)) * Real.exp (-(r : ℝ) * Phase94Fourier.bernoulliKL ((k : ℝ) / (r : ℝ)) p₀) ≤ binomTail r k p₀`.
   - Supplies the explicit onset helper `ceil_mul_interior_of_gt` (ruling out both `k = 0` and the `k = r` boundary once `1 / (1 - τ) < r`) and `eventually_exp_neg_mul_le_binomTail` (absorbing `log (r + 1)` and ceiling rounding `v = ⌈τ r⌉₊ / r → τ` whenever `(1 - δ) * bernoulliKL τ p₀ < lam'`).

2. **A3b (`complementCoeff`, `tailTensorCoeffs`, `freqBox` expansion, `0`-vector & `(6 K)^N` `ℓ¹` bound):**
   - Defines `complementCoeff c k = (if k = 0 then 1 else 0) - c k` and proves `trigPoly_complementCoeff : trigPoly K (complementCoeff c) y = 1 - trigPoly K c y`.
   - Defines the single base-independent coefficient map `tailTensorCoeffs r k c : (Fin r → ℤ) → ℂ` and proves `retainedUpperPoly_tailTensorCoeffs_eq` for **every** integer base `b : ℕ` (with no requirement `K < b` or `2 K < b`), plus the orbit-shift form `retainedUpperPoly_tailTensorCoeffs_eq_shift` and real `[0, 1]` evaluation transfer `retainedUpperPoly_tailTensorCoeffs_im_zero_and_mem_Icc`.
   - Proves `tailTensorCoeffs_zero`, `tailTensorCoeffs_zero_im`, `tailTensorCoeffs_zero_re`, and `tailTensorCoeffs_zero_im_and_re` identifying `tailTensorCoeffs r k c 0` with `binomTail r k (c 0).re` whenever `(c 0).im = 0`.
   - Proves `retainedUpperL1_tailTensorCoeffs_le`: for `1 ≤ K`, `r ≤ N`, and unit-bounded harmonics `∀ j : ℤ, |j| ≤ K → ‖c j‖ ≤ 1 ∧ ‖complementCoeff c j‖ ≤ 1`,
     `retainedUpperL1 r K (tailTensorCoeffs r k c) ≤ (2 * (2 * K + 1))^r ≤ (6 * K)^N`.
   - Also proves `norm_coeff_and_complementCoeff_le_one_of_unit_bound` via Fourier orthogonality (`coeff_eq_integral_trigPoly_mul_phase`), automatically discharging the unit-harmonic premise whenever `trigPoly K c` is real and `[0, 1]`-valued.

### First Unsupported Implication Left for A1, A2, and A4

`Phase98BinomialTensor.lean` does **not** construct the single-coordinate tapered trigonometric polynomial `c : ℤ → ℂ` (Track A1) and does **not** prove the passing-orbit leakage inequality `(H-U2)` `starDiscrepancy b x N ≤ ε → (retainedUpperPoly s r K b (tailTensorCoeffs r k c) x).re ≤ exp(-2 * lam * N)` (Track A2). Wave 2 A4 combines A1+A2 (`Phase98UpperTaper.lean`) with `Phase98BinomialTensor.lean` to instantiate `UpperTaperTestHypothesis`.

---

## 2. Wave 2 A4 Glue Map into `Phase95Order.UpperTaperTestHypothesis`

Given A1's fixed degree-`K` (`1 ≤ K`) real `[0, 1]`-valued taper `c : ℤ → ℂ` with mean `p₀ = (c 0).re ∈ (0, 1)` and parameters `0 < δ < 1`, `0 < τ < 1` satisfying `(1 - δ) * bernoulliKL τ p₀ < lam'`, set `s := ⌊δ * N⌋₊`, `r := N - s`, `k := ⌈τ * r⌉₊`, and `α := tailTensorCoeffs r k c`:

| `UpperTaperTestHypothesis` Obligation | Discharge via `Phase98BinomialTensor` |
| --- | --- |
| `1 ≤ s ∧ 1 ≤ r` (and `1 ≤ k < r`) | `eventually_exp_neg_mul_le_binomTail` |
| `(H-U1)` `(retainedUpperPoly s r K b α x).im = 0` and `0 ≤ .re ≤ 1` | `retainedUpperPoly_tailTensorCoeffs_im_zero_and_mem_Icc` |
| `(H-U1)` `retainedUpperL1 r K α ≤ ((6 * K : ℕ) : ℝ) ^ N` | `(retainedUpperL1_tailTensorCoeffs_le hK (Nat.sub_le N s) (norm_coeff_and_complementCoeff_le_one_of_unit_bound hreal h01)).2` |
| `(H-U2)` algebraic bridge to shifted subset-tail sum | `retainedUpperPoly_tailTensorCoeffs_eq` / `retainedUpperPoly_tailTensorCoeffs_eq_shift` + `retainedUpperPoly_tailTensorCoeffs_im_zero_and_mem_Icc` |
| `(H-U3)` `(α 0).im = 0` | `tailTensorCoeffs_zero_im` (with `Phase94Fourier.const_im_eq_zero_of_trigPoly_im_zero hreal`) |
| `(H-U3)` `(α 0).re ≤ 1` | `tailTensorCoeffs_zero_re` + `binomTail_le_one` |
| `(H-U3)` `exp(-lam' * N) ≤ (α 0).re` | `tailTensorCoeffs_zero_re` + `binomTail_ge_inv_succ_mul_exp_neg_kl` (packaged end-to-end in `eventually_exp_neg_mul_le_binomTail`) |

---

## 3. Controls and Failing Alternatives Verified in Lean

1. **Boundary `k = r` (`binomTail_self`):** `binomTail r r p = p ^ r`, isolating why the interior mode-ratio and KL transfer require `k < r` (`v = k / r < 1`), handled asymptotically for `k = ⌈τ r⌉₊` by `ceil_mul_interior_of_gt` once `1 / (1 - τ) < r`.
2. **Row-collision non-inflation (`grouped_freq_l1_le_retainedUpperL1_and_const_eq`):** Grouping `retainedUpperPoly s r K b α` by integer frequencies `ξ ∈ blockFreqSupport s r K b` satisfies `∑_ξ ‖A_b(ξ)‖ ≤ retainedUpperL1 r K α` for **all** `b` (so collisions in `K < b ≤ 2 K` never invalidate the `(6 K)^N` bound), while `K < b` still forces the grouped `ξ = 0` coefficient to equal `α 0` identically.
3. **Sharpness of `1 ≤ K` (`retainedUpperL1_K_zero_control`):** At `K = 0, r = 1, N = 1, k = 0` with `c 0 = 1/2`, all harmonics in `|j| ≤ 0` have norm `≤ 1`, yet `retainedUpperL1 1 0 (tailTensorCoeffs 1 0 c) = 1 > 0 = (6 * 0)^1`.
4. **Pre-onset failure at `N = 5` (`pre_onset_N5_binomTail_control`, matching GF-674 §8):** At `N = 5, δ = 1/4, s = 1, r = 4, τ = 2/3, k = 3, p₀ = 1/3`, `binomTail 4 3 (1/3) = 1/9 < (2/3)^5 = 32/243`, confirming that an eventual threshold `N ≥ N₀` is necessary for `(H-U3)`.

---

## 4. Public Declarations in `NormalityChecker.Phase98Upper` (41 Declarations)

### Definitions (3)
- `binomTail`
- `complementCoeff`
- `tailTensorCoeffs`

### Theorems (38)
- `sum_powerset_filter_card_eq`
- `sum_powerset_binom_eq_one`
- `binomTail_zero`
- `binomTail_self`
- `binomTail_eq_sum_Ico`
- `binomTail_nonneg`
- `binomTail_le_one`
- `binomTail_ge_single_term`
- `binomModeParam_mem_Ioo`
- `binomAtom_adjacent_cmp`
- `binomAtom_le_mode`
- `inv_succ_le_binomAtom_mode`
- `binom_kl_likelihood_ratio`
- `binom_kl_likelihood_ratio_div`
- `binomTail_ge_inv_succ_mul_exp_neg_kl`
- `ceil_mul_interior_of_gt`
- `eventually_exp_neg_mul_le_binomTail`
- `complementCoeff_zero`
- `complementCoeff_of_ne_zero`
- `norm_complementCoeff_of_ne_zero`
- `trigPoly_complementCoeff`
- `phase_shiftedRadixFreq_mul`
- `retainedUpperPoly_tailTensorCoeffs_eq`
- `retainedUpperPoly_tailTensorCoeffs_eq_shift`
- `retainedUpperPoly_tailTensorCoeffs_im_zero_and_mem_Icc`
- `tailTensorCoeffs_zero`
- `tailTensorCoeffs_zero_eq_ofReal_binomTail`
- `tailTensorCoeffs_zero_im`
- `tailTensorCoeffs_zero_re`
- `tailTensorCoeffs_zero_im_and_re`
- `retainedUpperL1_tailTensorCoeffs_le_two_mul_pow`
- `retainedUpperL1_tailTensorCoeffs_le`
- `coeff_eq_integral_trigPoly_mul_phase`
- `norm_coeff_le_one_of_norm_trigPoly_le_one`
- `norm_coeff_and_complementCoeff_le_one_of_unit_bound`
- `grouped_freq_l1_le_retainedUpperL1_and_const_eq`
- `retainedUpperL1_K_zero_control`
- `pre_onset_N5_binomTail_control`

---

## 5. Standalone Verification Commands

From a clean checkout with Lake packages available and `NormalityChecker.Phase95OrderIndex` built:

```sh
lake build --wfail NormalityChecker.Phase98BinomialTensor
lake env lean -DwarningAsError=true NormalityChecker/Phase98BinomialTensor.lean
lake env leanchecker -v NormalityChecker.Phase98BinomialTensor
```
