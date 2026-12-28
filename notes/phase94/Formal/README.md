# Reusable Lean 4 Formalization of Fourier Lower-Bound Machinery and Range Transfer

**Phase 94 Package H · Kernel-verified.** The two Lean 4.36 modules [`NormalityChecker/Phase94FourierLower.lean`](../../../NormalityChecker/Phase94FourierLower.lean) and [`NormalityChecker/Phase94FourierRange.lean`](../../../NormalityChecker/Phase94FourierRange.lean) provide a reusable, self-contained formalization of the algebraic, trigonometric-polynomial, analytic, block-splitting, and measure-theoretic lower-bound machinery of [Phase 94 Package A1 (`notes/phase94/Fourier/Lower/README.md`)](../Fourier/Lower/README.md), together with the elementary two-place signed-digit carry/borrow combinatorics of [Phase 94 Package E3 (`notes/phase94/Periods/README.md` §E3)](../Periods/README.md#e3-disagreement-for-a-rational-logarithmic-shift).

- **Replay and kernel audit receipt:** [`Replay.md`](Replay.md) (**334** total declarations audited across both modules, including **131** user-visible public declarations: **94** in `Phase94FourierLower` and **37** in `Phase94FourierRange`).
- **Base commit:** `8e04d5734838845746a342e96baba3b90b217b6e`
- **Axioms / warnings / `sorry` / `native_decide`:** Only standard Lean 4 axioms `[propext, Classical.choice, Quot.sound]`; `0` compiler warnings under `-DwarningAsError=true`, `0` `sorry`, `0` `axiom`, `0` `native_decide`, and `0` `Lean.ofReduceBool`, verified on **Hail** via `lake env leanchecker -v` and `Lean.collectAxioms`.

---

## 1. Evidence Scope and Boundaries

| Artifact / Result Layer | Evidence Label | Scope and Explicit Non-Claims |
| --- | --- | --- |
| [`Phase94FourierLower.lean`](../../../NormalityChecker/Phase94FourierLower.lean), [`Phase94FourierRange.lean`](../../../NormalityChecker/Phase94FourierRange.lean), [`Replay.md`](Replay.md) | **Kernel-verified** | Machine-checked in Lean 4.36 (`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`) on Hail from `[propext, Classical.choice, Quot.sound]` only. Upgrade A1's core algebraic, majorant, block-product, range-transfer, and measure-theoretic lower laws (Lemmas 1–4, Theorems 1–2, Corollary 2.1) and E3's two-matching-digits edge inequality from paper proofs to kernel-verified theorems. |
| [Package A1 (`Fourier/Lower/README.md`)](../Fourier/Lower/README.md) | **Paper proof** (now **Lean-supported** / **Kernel-verified** on all main theorems) | Metric full-`μ`-measure lower base-range laws on `ℝ` (`ℝ/ℤ`). Implies zero conclusions about any unchanged individual classical benchmark constant (`BC-01`–`BC-50`), zero effective or computable onset `N_*(x, ε, λ)`, and zero endpoint passage at `λ = I(ε)`. |
| [Package E3 (`Periods/README.md` §E3)](../Periods/README.md#e3-disagreement-for-a-rational-logarithmic-shift) | **Lean-supported paper proof** (unconditional for `y + log q` via registered `CC-90`; **Conditional** for BSD leading coefficients) | `Phase94FourierRange` §4 kernel-verifies the signed floor-digit two-place carry/borrow dichotomy (`two_matching_digits_diff_equal`) and edge-to-mismatch inequality `C_N(x - y; b) + e_1 + e_N ≤ 2 H_N(x, y; b)` (`adjDigitChanges_diff_le_two_mul_hamming_sub_endpoints`), plus `N = 3` sharpness and `q_E = 1` controls. Combining this inequality with `CC-90` (`C_N(log q; b) ≫_q (log N)^(3/2) / log log N`) remains a paper deduction; application to elliptic leading terms under strong BSD remains **Conditional** and uses **External input** as documented in `Periods/Sources.md`. |
| [`Fourier/Lower/verify.py`](../Fourier/Lower/verify.py), [`Periods/verify.py`](../Periods/verify.py) | **Finite certificate** | Finite rational/integer checks only; finite measurements and finite certificates never establish infinite discrepancy limits, measure tail bounds, or benchmark status changes. |

Cross-model review and automated checking are not independent human peer review.

---

## 2. Acyclic Build-Unit Placement and Package Isolation

To preserve clean Wave 2 worktree isolation for Package I integration, no existing repository files (`lakefile.toml`, `Audit.lean`, `docs/data/lean-units.toml`, `NormalityChecker.lean`, `NormalityLogSeries.lean`, `NormalityChecker/Phase93*`) were modified in Package H.

Both new modules follow Lean 4.36's `module` / `public import` / `@[expose] public section` / `set_option autoImplicit false` convention and live in namespace `NormalityChecker.Phase94Fourier`:

1. `NormalityChecker.Phase94FourierLower` imports only:
   - `NormalityChecker.Phase93RangeCore` (unit `NormalityLogSeries`)
   - `NormalityChecker.Phase93RangeTransfer` (unit `NormalityLogSeries`)
   - `NormalityChecker.FourierTest` (unit `NormalityCore`)
   - `Mathlib.Analysis.Calculus.MeanValue`, `Mathlib.Analysis.SpecialFunctions.Log.Deriv`, `Mathlib.MeasureTheory.Function.Floor`, `Mathlib.MeasureTheory.Integral.Bochner.Basic`, `Mathlib.MeasureTheory.Integral.Bochner.Set`
2. `NormalityChecker.Phase94FourierRange` imports only:
   - `NormalityChecker.Phase94FourierLower`
   - `Mathlib.MeasureTheory.OuterMeasure.BorelCantelli`, `Mathlib.Analysis.PSeries`

Because `NormalityLogSeries` already has `imports = ["NormalityCore"]` in `docs/data/lean-units.toml`, both `NormalityChecker.Phase94FourierLower` and `NormalityChecker.Phase94FourierRange` drop directly into `NormalityLogSeries` with zero new cross-unit edges and zero dependency cycles.

---

## 3. Mathematical Interfaces, Modularity, and Discharged Hypotheses

Package H is structured in **two layers** so downstream phases can reuse individual algebraic, analytic, or Borel–Cantelli transfer lemmas under custom hypotheses while also providing **unconditional end-to-end kernel proofs** of A1's theorems with zero unproved analytic axioms.

### 3.1 Core Definitions (`NormalityChecker.Phase94Fourier`)

- **Shifted block radix frequency (`Phase94FourierLower` §1):**
  `shiftedRadixFreq r m b h = ∑ i : Fin m, h i * (b : ℤ) ^ (r + i.val)` on bounded integer rows `h ∈ freqBox m K` (`∀ i, |h i| ≤ K`, reusing `Phase93RangeTransfer.freqBox`).
- **Symmetric degree-`≤ K` trigonometric polynomials and `ℓ¹` norm (`Phase94FourierLower` §2):**
  - `symFreqs K = Finset.Icc (-(K : ℤ)) (K : ℤ)`
  - `trigPoly K c x = ∑ h ∈ symFreqs K, c h * phase ((h : ℝ) * x)` where `phase t = exp(2π i t)` from `NormalityCore`
  - `trigL1Norm K c = ∑ h ∈ symFreqs K, ‖c h‖`
  - `trigBlockProd K c r m b x = ∏ i : Fin m, trigPoly K c ((b : ℝ) ^ (r + i.val) * x)`
  - `groupedBlockCoeff K c r m b ξ = ∑ h ∈ (freqBox m K).filter (fun h => shiftedRadixFreq r m b h = ξ), ∏ i : Fin m, c (h i)`
- **Measure Fourier coefficients and block arc-excess events (`Phase94FourierLower` §3):**
  - `fourierCoeff μ h = ∫ x, phase (-(h : ℝ) * x) ∂μ` for any Borel measure `μ : Measure ℝ` (since `x ↦ phase (-(h : ℝ) * x)` is `1`-periodic, a Borel probability measure on `ℝ` or `[0, 1)` carries the exact circle Fourier transform `μ̂(h)` without quotient-lifting boilerplate).
  - `blockArcCount b s_arc ℓ_arc r m x` and `blockExcessEvent b s_arc ℓ_arc r m q = {x : ℝ | (m : ℝ) * q < (blockArcCount b s_arc ℓ_arc r m x : ℝ)}`.
- **Bernoulli KL divergence and Cramér rate (`Phase94FourierLower` §4):**
  - `bernoulliKL q p = q * log (q / p) + (1 - q) * log ((1 - q) / (1 - p))`
  - `bernoulliRateI r = sInf {v : ℝ | ∃ p : ℝ, 0 < p ∧ p < 1 - r ∧ v = bernoulliKL (p + r) p}`
- **A1 §6 block partition and `⊤`-safe scaled log-ranges (`Phase94FourierRange` §§1–2):**
  - `a1Blocks s M m₀`: returns `[(s, M)]` when `M ≤ m₀` (including `M = m₀`), and `(l - 1)` blocks of length `m₀` followed by one merged final block of length `m₀ + (M % m₀) ∈ [m₀, 2m₀)` when `M > m₀` (`l = M / m₀ ≥ 1`), eliminating short remainder blocks.
  - `erealLogENat : ℕ∞ → EReal` and `scaledLogRange (R : ℕ → ℕ∞) (N : ℕ) : EReal`: maps `⊤ ↦ ⊤` and `(n : ℕ) ↦ ((Real.log n / N : ℝ) : EReal)`, avoiding the `ENat.toNat ⊤ = 0` collapse and supporting `Filter.liminf (scaledLogRange R) atTop` in `CompleteLinearOrder EReal` across all four Phase 93 base-range functionals (`persistentExtremeBaseRange`, `extremeBaseRange`, `persistentStarBaseRange`, `starBaseRange`).
- **E3 signed floor digits, Hamming mismatch count, and adjacent change count (`Phase94FourierRange` §4):**
  - `fracDigit b x k = ⌊(b : ℝ) ^ k * x⌋ - (b : ℤ) * ⌊(b : ℝ) ^ (k - 1) * x⌋` (`k ≥ 1`, valid for arbitrary negative or positive `x ∈ ℝ`)
  - `hammingDigits b x y N = #{k ∈ Icc 1 N : fracDigit b x k ≠ fracDigit b y k}`
  - `adjDigitChanges b z N = #{k ∈ Icc 1 (N - 1) : fracDigit b z k ≠ fracDigit b z (k + 1)}`

### 3.2 Modular Reusable Interfaces vs. Discharged Analytic Premises

1. **Modular interfaces (accepting arbitrary user-supplied bounds/functions):**
   - `measure_blockExcessEvent_le` accepts any real-valued nonnegative degree-`≤ K` trigonometric majorant `Q ≥ exp(t(1_J - q))` with `Re(c 0) ≤ e^(-ρ)`, `‖Q‖_{ℓ¹} ≤ C`, and any Fourier tail bound `∀ h ≠ 0, b^s ≤ |h| → ‖fourierCoeff μ h‖ ≤ T`, returning both `.toReal` and `ℝ≥0∞` Markov bounds `μ(excess) ≤ e^(-ρ m) + C^m * T`.
   - `measure_radixDiscrepancy_gt_single_block` and `measure_radixDiscrepancy_gt_a1Blocks` convert any grid-majorant family into a single-base discrepancy failure bound at `b > K`.
   - `ae_four_ranges_of_summable_large_bases` and `ae_four_ranges_of_summable_all_bases` convert any summable large-base failure envelope `Summable W` plus fixed-base convergence on `2 ≤ b < b₀` into eventual `(⌊e^(λ N)⌋₊ : ℕ∞) ≤ R_x(N, ε)` and `λ ≤ liminf N⁻¹ log R_x(N, ε)` `μ`-a.e. for all four ranges.
   - `ae_single_set_four_ranges_of_rat_squeezing` accepts any rate function `I : ℝ → ℝ` with explicit hypothesis `ContinuousOn I (Set.Ioo 0 1)` and rational-pair `(r, q) ∈ ℚ × ℚ` persistent passage, producing **one Borel set `Ω` of full `μ`-measure** simultaneously valid for all real `ε ∈ (0, 1)`, all `0 < λ < I(ε)`, and all four ranges.
2. **Discharged analytic premises (proved unconditionally in the kernel):**
   - `continuousOn_bernoulliRateI` discharges `ContinuousOn bernoulliRateI (Set.Ioo 0 1)` via joint convexity of `bernoulliKL` (`bernoulliKL_joint_convex`), infimal projection convexity (`convexOn_bernoulliRateI`), and two-sided secant slope bounds on compact subintervals.
   - `exists_trig_majorant_for_arc` and `exists_uniform_grid_trig_majorants` unconditionally construct A1 Lemma 3's positive real trigonometric majorants `Q_J ≥ exp(t(1_J - q))` with `c_0 < e^(-ρ)` and uniform degree/`ℓ¹` bound `(K, C)` by combining `Weyl.trapUp`, `span_fourier_closure_eq_top` (Stone–Weierstrass trigonometric density on `AddCircle 1` from `NormalityCore`), conjugate symmetrization (`symmetrizeCoeffs`), and degree padding (`padCoeffs`).
   - `ae_absoluteNormal_of_summable_dyadic_fourierTail` unconditionally proves A1 Lemma 1 (`AbsoluteNormal x` and `D_N(x; b) → 0` `μ`-a.e. for every fixed `b ≥ 2`) via the `O(N)` second-moment bound `integral_norm_sq_expSum_le`, square-length Chebyshev + Borel–Cantelli, `Nat.sqrt N` interpolation, and `normalIn_iff_prefix_fourier`.
   - `ae_polynomial_fourier_decay_lower_law`, `ae_subexponential_fourier_decay_lower_law`, and `ae_fixed_const_subexp_positive_lower_rate` assemble these ingredients into completely unconditional kernel theorems matching A1 Theorem 1, Theorem 2, and Corollary 2.1.

### 3.3 Computability and Precision Boundary

- The full-measure Borel witness set `Ω` is constructed via `MeasureTheory.ae_limsup_eq_zero` (first Borel–Cantelli lemma) and `MeasureTheory.toMeasurable` over countable intersections of rational parameter pairs `(r, q) ∈ ℚ × ℚ`. Consequently, the onset `N_*(x, ε, λ)` is non-constructive and non-uniform across `x ∈ Ω`.
- Evaluating `{b^(N-1) x}` directly at exponential bases `b ≤ ⌊e^(λ N)⌋` requires input precision of order `N log b = Θ(N^2)` bits, with additional discontinuity sensitivity at half-open arc endpoints. Nothing in these modules extracts computable normal numbers or effective discrepancy moduli for named constants.

---

## 4. Complete Public Declaration Inventory (131 Public Declarations)

### 4.1 [`NormalityChecker/Phase94FourierLower.lean`](../../../NormalityChecker/Phase94FourierLower.lean) (94 Public Declarations)

#### §1. Shifted Radix Frequencies, Lowest-Nonzero-Digit Congruence & Small-Base Controls (13 declarations)

| Lean Declaration | Kind | A1 Reference & Mathematical Role |
| --- | --- | --- |
| `shiftedRadixFreq` | `def` | Shifted block radix frequency `ξ = ∑_{i < m} h_i b^(r + i)` (A1 §4 Lemma 4). |
| `shiftedRadixFreq_zero` | `theorem` | Zero integer row maps to frequency `0`. |
| `shiftedRadixFreq_eq_pow_mul` | `theorem` | Factoring `shiftedRadixFreq r m b h = b^r * shiftedRadixFreq 0 m b h`. |
| `pow_dvd_shiftedRadixFreq` | `theorem` | Prefix-cut divisibility `(b : ℤ)^s ∣ shiftedRadixFreq r m b h` whenever `s ≤ r`. |
| `lowest_nonzero_digit_decomposition` | `theorem` | For `h ≠ 0`, extracts lowest nonzero index `j` (`h_j ≠ 0`, `∀ i < j, h_i = 0`) and `q : ℤ` with `ξ = b^(r + j) * (h_j + b * q)` (A1 §4 Lemma 4). |
| `lowest_nonzero_digit_modEq` | `theorem` | Quotient congruence `(ξ / b^(r + j)) ≡ h_j [ZMOD b]` at lowest nonzero digit `j` (A1 §4 Lemma 4). |
| `zero_row_of_shiftedRadixFreq_eq_zero` | `theorem` | **Zero-frequency uniqueness (shifted):** `K < b`, `∀ i, |h_i| ≤ K`, and `shiftedRadixFreq r m b h = 0` imply `h = 0` (A1 §4 Lemma 4). |
| `zero_row_of_bounded_radix_sum` | `theorem` | **Zero-frequency uniqueness (unshifted):** `K < b`, `∀ i, |h_i| ≤ K`, and `∑_{i < m} h_i b^i = 0` imply `h = 0`. |
| `shiftedRadixFreq_nonzero_multiple_and_abs_ge` | `theorem` | **Prefix-cut nonzero multiple & minimum frequency:** for `K < b`, `s ≤ r`, `h ≠ 0` with `|h_i| ≤ K`, `ξ = u * b^s` with `u ≠ 0` and `b^s ≤ b^r ≤ |ξ|` (A1 §4 Lemma 4). |
| `shiftedRadixFreq_injective_of_two_mul_lt` | `theorem` | Full frequency-map injectivity on `[-K, K]^m` when `2K < b` (contrasted with `K < b ≤ 2K`). |
| `sharp_threshold_zero_freq_failure` | `theorem` | **Sharp `b = K` failure control:** witness row `h_0 = K, h_1 = -1` lies in `freqBox m K \ {0}` with `shiftedRadixFreq s m K h = 0` (A1 §§4, 8). |
| `exists_nonzero_collision_of_lt_le_two_mul` | `theorem` | **Nonzero collision regime `K < b ≤ 2K`:** distinct rows `(K, -1)` and `(K - b, 0)` collide at a nonzero frequency while `0` remains uniquely realized. |
| `collision_without_zero_freq_K2_b3` | `theorem` | **Concrete `K = 2, b = 3` control:** `(2, -1)` and `(-1, 0)` both hit `-3^s ≠ 0`, yet `shiftedRadixFreq s m 3 h = 0 → h = 0` (A1 §4). |

#### §2. Finite Trigonometric Polynomials, Shifted Block Products & `ℓ¹` Submultiplicativity (42 declarations)

| Lean Declaration | Kind | A1 Reference & Mathematical Role |
| --- | --- | --- |
| `symFreqs` | `def` | Symmetric frequency support `Icc (-K) K ⊂ ℤ`. |
| `mem_symFreqs_iff` | `theorem` | Membership `h ∈ symFreqs K ↔ |h| ≤ K`. |
| `zero_mem_symFreqs` | `theorem` | `0 ∈ symFreqs K`. |
| `symFreqs_mono` | `theorem` | Monotonicity `K₁ ≤ K₂ → symFreqs K₁ ⊆ symFreqs K₂`. |
| `trigPoly` | `def` | Finite trigonometric polynomial `Q(x) = ∑_{h ∈ [-K, K]} c_h e(h x)`. |
| `trigL1Norm` | `def` | Coefficient `ℓ¹` norm `‖Q‖_{ℓ¹} = ∑_{h ∈ [-K, K]} ‖c_h‖`. |
| `trigL1Norm_nonneg` | `theorem` | Nonnegativity `0 ≤ trigL1Norm K c`. |
| `norm_const_le_trigL1Norm` | `theorem` | Constant-coefficient bound `‖c 0‖ ≤ trigL1Norm K c`. |
| `norm_trigPoly_le` | `theorem` | Uniform pointwise bound `‖trigPoly K c x‖ ≤ trigL1Norm K c`. |
| `trigPoly_add_int` | `theorem` | Integer-translation periodicity `Q(x + z) = Q(x)` for `z : ℤ`. |
| `trigPoly_fract_eq` | `theorem` | Fractional-part invariance `Q({x}) = Q(x)`. |
| `trigPoly_shift_eq` | `theorem` | Orbit invariance `Q(shift b x n) = Q(b^n * x)`. |
| `continuous_trigPoly` | `theorem` | Continuity of `trigPoly K c` on `ℝ`. |
| `integral_trigPoly_unit` | `theorem` | Unit-interval Lebesgue integral `∫_{0..1} Q(x) dx = c 0`. |
| `const_eq_ofReal_integral_re` | `theorem` | Real-valued `Q` (`Im Q = 0`) has `c 0 = ↑(∫_{0..1} Re Q(x) dx)`. |
| `const_im_eq_zero_of_trigPoly_im_zero` | `theorem` | Real-valued `Q` has `(c 0).im = 0`. |
| `const_re_eq_integral_re` | `theorem` | `(c 0).re = ∫_{0..1} (Q x).re dx` when `Im Q = 0`. |
| `padCoeffs` | `def` | Zero-extension of coefficients beyond `[-K, K]` for common grid degree padding. |
| `padCoeffs_zero` | `theorem` | `padCoeffs K c 0 = c 0`. |
| `trigPoly_padCoeffs_eq` | `theorem` | Evaluation invariance `trigPoly K' (padCoeffs K c) x = trigPoly K c x` for `K ≤ K'`. |
| `symmetrizeCoeffs` | `def` | Conjugate symmetrization `h ↦ (c_h + conj(c_{-h})) / 2`. |
| `trigPoly_symmetrizeCoeffs_eq_re` | `theorem` | Exact real-part identity `trigPoly K (symmetrizeCoeffs c) x = ↑(trigPoly K c x).re`. |
| `trigBlockProd` | `def` | Shifted `m`-fold block product `∏_{i < m} Q(b^(r + i) x)` (A1 §4 Lemma 4). |
| `trigBlockProd_eq_prod_shift` | `theorem` | Equivalence with product over `shift b x (r + i)` on `[0, 1)`. |
| `blockRowCoeff` | `def` | Row product coefficient `∏_{i < m} c(h_i)`. |
| `blockRowCoeff_zero` | `theorem` | Zero row coefficient equals `(c 0)^m`. |
| `blockFreqSupport` | `def` | Finite image `(freqBox m K).image (shiftedRadixFreq r m b)` of realized integer frequencies. |
| `zero_mem_blockFreqSupport` | `theorem` | `0 ∈ blockFreqSupport r m K b`. |
| `groupedBlockCoeff` | `def` | Grouped Fourier coefficient `A(ξ) = ∑_{shiftedRadixFreq h = ξ} ∏_i c(h_i)` of `trigBlockProd`. |
| `trigBlockProd_eq_sum_rows` | `theorem` | Exact expansion of `trigBlockProd` over all `(2K + 1)^m` integer rows in `freqBox m K`. |
| `trigBlockProd_eq_sum_grouped` | `theorem` | Exact grouped trigonometric expansion `∑_{ξ ∈ blockFreqSupport} A(ξ) e(ξ x)`. |
| `groupedBlockCoeff_zero_eq_pow` | `theorem` | **Constant-term factorization:** when `K < b`, `groupedBlockCoeff K c r m b 0 = (c 0)^m` (A1 §4 Lemma 4). |
| `mem_erase_zero_blockFreqSupport` | `theorem` | Every nonzero `ξ ∈ (blockFreqSupport r m K b).erase 0` satisfies `b^s ∣ ξ` and `b^s ≤ b^r ≤ |ξ|` when `K < b` and `s ≤ r`. |
| `sum_norm_blockRowCoeff_eq_pow` | `theorem` | Exact row-coefficient distributivity `∑_{h ∈ freqBox m K} ‖∏_i c(h_i)‖ = ‖Q‖_{ℓ¹}^m`. |
| `sum_norm_erase_zero_blockRowCoeff_eq` | `theorem` | Nonzero-row `ℓ¹` sum equals `‖Q‖_{ℓ¹}^m - ‖c 0‖^m`. |
| `sum_norm_groupedBlockCoeff_le_pow` | `theorem` | Grouped Fourier `ℓ¹` submultiplicativity `∑_ξ ‖A(ξ)‖ ≤ ‖Q‖_{ℓ¹}^m`. |
| `sum_norm_nonzero_groupedBlockCoeff_le` | `theorem` | **Sharp nonzero Fourier `ℓ¹` bound:** `∑_{ξ ≠ 0} ‖A(ξ)‖ ≤ ‖Q‖_{ℓ¹}^m - ‖c 0‖^m` when `K < b`. |
| `sum_norm_nonzero_groupedBlockCoeff_le_pow` | `theorem` | Corollary `∑_{ξ ≠ 0} ‖A(ξ)‖ ≤ ‖Q‖_{ℓ¹}^m` when `K < b` (A1 §4 Lemma 4). |
| `integral_trigBlockProd_unit` | `theorem` | Lebesgue orthogonality `∫_{0..1} trigBlockProd K c r m b x dx = (c 0)^m` when `K < b`. |
| `a1CertCoeffs` | `def` | Concrete A1 §8 degree-2 polynomial coefficients (`c_0 = 26/27, c_{±1} = 224/405, c_{±2} = 112/405`). |
| `trigL1Norm_a1CertCoeffs` | `theorem` | Exact certificate `ℓ¹` norm `trigL1Norm 2 a1CertCoeffs = 118 / 45` (A1 §8). |
| `a1CertCoeffs_two_copy_integral_contrast` | `theorem` | **A1 §8 small-base inflation control:** two-copy unit integral equals `(26/27)^2 + 2(224/405)(112/405) > (26/27)^2` at `b = 2` vs. `(26/27)^2` for all `b ≥ 3`. |

#### §3. Bochner Block-Integral Inequality & Markov Arc-Excess Probability Bound (17 declarations)

| Lean Declaration | Kind | A1 Reference & Mathematical Role |
| --- | --- | --- |
| `fourierCoeff` | `def` | Measure Fourier coefficient `μ̂(h) = ∫ e(-h x) dμ(x)` (A1 §1). |
| `integrable_trigBlockProd` | `theorem` | Bochner integrability of `trigBlockProd` under any finite Borel measure `μ`. |
| `fourierCoeff_zero` | `theorem` | `fourierCoeff μ 0 = 1` for `[IsProbabilityMeasure μ]`. |
| `integral_phase_eq_fourierCoeff_neg` | `theorem` | `∫ e(ξ x) dμ(x) = fourierCoeff μ (-ξ)`. |
| `integral_trigBlockProd_eq` | `theorem` | Exact Fourier expansion `∫ trigBlockProd dμ = (c 0)^m + ∑_{ξ ≠ 0} A(ξ) μ̂(-ξ)` when `K < b`. |
| `norm_integral_trigBlockProd_sub_const_le` | `theorem` | Deviation bound `‖∫ trigBlockProd dμ - (c 0)^m‖ ≤ (‖Q‖_{ℓ¹}^m - ‖c 0‖^m) * T` under tail bound `T` at `|h| ≥ b^s`. |
| `norm_integral_trigBlockProd_le` | `theorem` | Complex modulus bound `‖∫ trigBlockProd dμ‖ ≤ ‖c 0‖^m + (‖Q‖_{ℓ¹}^m - ‖c 0‖^m) * T ≤ ‖c 0‖^m + ‖Q‖_{ℓ¹}^m * T`. |
| `integral_real_trigBlockProd_le` | `theorem` | **Real block-product integral inequality:** `∫ ∏_{i < m} Re(Q(b^(r+i) x)) dμ ≤ (Re c_0)^m + (‖Q‖_{ℓ¹}^m - |(Re c_0)|^m) * T ≤ (Re c_0)^m + ‖Q‖_{ℓ¹}^m * T` when `Im Q = 0` and `Re c_0 ≥ 0`. |
| `blockArcCount` | `def` | Retained block hit count `#{i < m : shift b x (r + i) ∈ J}`. |
| `blockExcessEvent` | `def` | Block arc-excess event `{x : blockArcCount > m * q}` (A1 §4 Lemma 4). |
| `measurableSet_inCircularArc` | `theorem` | Borel measurability of `inCircularArc s_arc ℓ_arc`. |
| `measurable_blockArcCount` | `theorem` | Borel measurability of `blockArcCount`. |
| `measurableSet_blockExcessEvent` | `theorem` | Borel measurability of `blockExcessEvent`. |
| `const_pow_le_exp_neg_mul` | `theorem` | Weak exponential bound `c_0 ≤ e^(-ρ) → c_0^m ≤ e^(-ρ m)`. |
| `const_pow_lt_exp_neg_mul` | `theorem` | **Strict positive exponential slack:** `0 ≤ c_0 < e^(-ρ)` and `m ≥ 1` imply `c_0^m < e^(-ρ m)` (`e^(-ρ m) - c_0^m > 0`, A1 §3 Lemma 3 & §4 Lemma 4). |
| `measure_le_integral_of_continuous_majorant` | `theorem` | Measure-theoretic Markov inequality `(μ E).toReal ≤ ∫ g dμ` for continuous `g ≥ 0` with `g ≥ 1` on `E`. |
| `measure_blockExcessEvent_le` | `theorem` | **A1 §4 Lemma 4 (one-block Markov bound):** `μ(blockExcessEvent) ≤ e^(-ρ m) + C^m * T` (both `.toReal` and `ENNReal.ofReal` forms). |

#### §4. Prefix-Cut Discrepancy Shift, Outward Grid Rounding (Lemma 2), Rate `I(ε)`, Majorants (Lemma 3) & Dyadic Control (22 declarations)

| Lean Declaration | Kind | A1 Reference & Mathematical Role |
| --- | --- | --- |
| `card_filter_range_split_prefix` | `theorem` | Exact counting split over `[0, s)` and `[s, s + (N - s))`. |
| `abs_frequency_sub_shifted_le` | `theorem` | Sharp factor-`1` interval frequency shift `|freq_N(u) - freq_{N-s}(u ∘ (+s))| ≤ s / N` (uses `(N - s) * f + s * 1` vs. `(N - s) * f + s * 0` convexity without factor-`2` loss). |
| `abs_seqDiscrepancy_sub_shifted_le` | `theorem` | Sequence discrepancy prefix-removal shift `|seqDiscrepancy u N - seqDiscrepancy (u ∘ (+s)) (N - s)| ≤ s / N`. |
| `shift_add_eq_shift_pow_mul` | `theorem` | Orbit shift composition `shift b x (s + j) = shift b (b^s * x) j`. |
| `abs_radixDiscrepancy_sub_shifted_le` | `theorem` | **Exact prefix-cut extreme discrepancy shift:** `|D_N(x; b) - D_{N-s}(b^s x; b)| ≤ s / N`. |
| `abs_starDiscrepancy_sub_shifted_le` | `theorem` | **Exact prefix-cut star discrepancy shift:** `|D_N^⋆(x; b) - D_{N-s}^⋆(b^s x; b)| ≤ s / N`. |
| `exists_retained_gridArc_of_radixDiscrepancy_gt` | `theorem` | **A1 §3 Lemma 2 (outward grid rounding):** `D_N(x; b) > ε` with `s ≤ δ N` and `2/g < ε - δ - d` yields one of `≤ g^2` grid arcs `(i/g, k/g)` with `0 < k/g < 1 - d` exceeding `k/g + d` on both `[0, N)` and `[s, N)`. |
| `bernoulliKL` | `def` | Bernoulli relative entropy `D_KL(q ‖ p)` (A1 §1). |
| `bernoulliRateI` | `def` | Cramér rate `I(r) = inf_{0 < p < 1 - r} D_KL(p + r ‖ p)` (A1 §1). |
| `bernoulli_tilt_mean_eq_exp_neg_kl` | `theorem` | Exact exponential-tilt identity `a + w p = exp(-D_KL(q ‖ p))` at `t = log(q(1-p)/(p(1-q))) > 0` (A1 §3 Lemma 3). |
| `two_mul_sq_le_bernoulliKL` | `theorem` | Pinsker's inequality `2 (q - p)^2 ≤ D_KL(q ‖ p)` via `f''(x) = 1/(x(1-x)) - 4 = (1-2x)^2/(x(1-x)) ≥ 0` (A1 §1). |
| `two_mul_sq_le_bernoulliRateI` | `theorem` | Pinsker rate lower bound `2 r^2 ≤ I(r)` for `r ∈ (0, 1)` (A1 §1). |
| `bernoulliRateI_pos` | `theorem` | Strict positivity `0 < I(r)` on `(0, 1)`. |
| `bernoulliRateI_le_bernoulliKL` | `theorem` | Feasibility bound `I(r) ≤ D_KL(p + r ‖ p)` for `0 < p < 1 - r`. |
| `bernoulliKL_mono_first` | `theorem` | Monotonicity of `q ↦ D_KL(q ‖ p)` on `[p, 1)` (A1 §1). |
| `bernoulliRateI_mono` | `theorem` | Nondecreasing monotonicity `I(r₁) ≤ I(r₂)` for `0 < r₁ ≤ r₂ < 1` (A1 §1). |
| `bernoulliKL_joint_convex` | `theorem` | Joint convexity of `(q, p) ↦ D_KL(q ‖ p)` on `(0, 1)^2` via the log-sum inequality (A1 §1). |
| `convexOn_bernoulliRateI` | `theorem` | Convexity `ConvexOn ℝ (Set.Ioo 0 1) bernoulliRateI` (A1 §1). |
| `continuousOn_bernoulliRateI` | `theorem` | Continuity `ContinuousOn bernoulliRateI (Set.Ioo 0 1)` via convex secant slope bounds (A1 §1). |
| `exists_trig_majorant_for_arc` | `theorem` | **A1 §3 Lemma 3 (single arc):** constructs a real positive trigonometric polynomial `Q ≥ exp(t(1_J - (p + d)))` with `c_0 < e^(-ρ)` when `ρ < I(d)`. |
| `exists_uniform_grid_trig_majorants` | `theorem` | **A1 §3 Lemma 3 (uniform finite grid):** supplies common degree `K ≥ 1` and `ℓ¹` bound `C ≥ 1` across all retained `g`-grid arcs `(i/g, k/g)` with `0 < k/g < 1 - d`. |
| `dyadic_cluster_starDiscrepancy_gt` | `theorem` | **A1 §2 small-base dyadic clustering control:** for every `x ∈ [0, 2^(-(N + k)))` with `2^(-k) < 1 - ε`, `D_N^⋆(x; 2) > ε` and `B(N, ε) = B_star(N, ε) = 1` (reproducing Phase 93 Prop. 5.4(2)). |

---

### 4.2 [`NormalityChecker/Phase94FourierRange.lean`](../../../NormalityChecker/Phase94FourierRange.lean) (37 Public Declarations)

#### §1. Single-Block vs. Multi-Block Splitting Arithmetic & Single-Base Failure Bounds (14 declarations)

| Lean Declaration | Kind | A1 Reference & Mathematical Role |
| --- | --- | --- |
| `contiguousPrefixBlocks` | `def` | Contiguous equal-length prefix blocks `[(s + j * m₀, m₀)]_{j < k}`. |
| `a1Blocks` | `def` | A1 §6 block decomposition of `[s, s + M)` at target block scale `m₀` (merges final remainder into last block when `M > m₀`). |
| `a1Blocks_of_le` | `theorem` | Single-block regime `M ≤ m₀ → a1Blocks s M m₀ = [(s, M)]`. |
| `a1Blocks_eq_boundary` | `theorem` | Exact boundary case `M = m₀ → a1Blocks s m₀ m₀ = [(s, m₀)]` (A1 §§6, 8). |
| `a1Blocks_nonempty` | `theorem` | `a1Blocks s M m₀ ≠ []`. |
| `a1Blocks_length_le` | `theorem` | Block count bound `(a1Blocks s M m₀).length ≤ M` when `1 ≤ M, m₀`. |
| `a1Blocks_mem_bounds` | `theorem` | Every `(r, m) ∈ a1Blocks s M m₀` satisfies `s ≤ r`, `1 ≤ m ≤ 2 m₀`, and `m₀ ≤ m < 2 m₀` whenever `m₀ < M` (no short final block, A1 §6). |
| `sum_a1Blocks_eq_range_sum` | `theorem` | Exact index-partition sum identity `∑_{(r, m) ∈ a1Blocks s M m₀} ∑_{j < m} f(r + j) = ∑_{j < M} f(s + j)`. |
| `sum_a1Blocks_len_eq` | `theorem` | Total length conservation `(a1Blocks s M m₀).map Prod.snd \|>.sum = M`. |
| `exists_a1Block_sum_gt` | `theorem` | **Weighted-average pigeonhole inheritance:** `M * q < ∑_{j < M} f(s + j)` forces `(r, m) ∈ a1Blocks s M m₀` with `m * q < ∑_{j < m} f(r + j)` (A1 §6). |
| `blockExcessEvent_subset_biUnion_a1Blocks` | `theorem` | Inclusion `blockExcessEvent b s_arc ℓ_arc s M q ⊆ ⋃ (r, m) ∈ a1Blocks s M m₀, blockExcessEvent b s_arc ℓ_arc r m q`. |
| `a1_split_controls_1754_1755_1756_4096` | `theorem` | **A1 §8 boundary split controls:** `M ∈ {1754, 1755, 1756}` at `m₀ = 1755` (`M - m₀ ∈ {-1, 0, 1}`) and `N = 4096, s = 128, M = 3968, m₀ = 1864` splitting as `[(128, 1864), (1992, 2104)]`. |
| `measure_radixDiscrepancy_gt_single_block` | `theorem` | Single-block large-base (`K < b`) discrepancy failure bound `μ{D_N(x; b) > ε} ≤ g^2 * (e^(-ρ(N - s)) + C^(N - s) * T)` (A1 §5 Theorem 1). |
| `measure_radixDiscrepancy_gt_a1Blocks` | `theorem` | Multi-block large-base (`K < b`) discrepancy failure bound `g^2 * (e^(-ρ(N - s)) + C^(N - s) * T)` if `N - s ≤ m₀` and `g^2 * N * (e^(-ρ m₀) + C^(2 m₀) * T)` if `m₀ < N - s` (A1 §6 Theorem 2). |

#### §2. Borel–Cantelli Persistence Transfer, Four-Range Dominance & Countable Rational Squeezing (9 declarations)

| Lean Declaration | Kind | A1 Reference & Mathematical Role |
| --- | --- | --- |
| `four_ranges_chain` | `theorem` | Dominance chain `P ≤ B ≤ B_star` and `P ≤ P_star ≤ B_star` across all `(x, N, ε)` (A1 §1). |
| `erealLogENat` | `def` | `⊤`-safe extended-real logarithm on `ℕ∞`. |
| `scaledLogRange` | `def` | `⊤`-safe scaled log-range `N⁻¹ log R(N) ∈ EReal`. |
| `erealLogENat_mono` | `theorem` | Monotonicity of `erealLogENat` on `1 ≤ B₁ ≤ B₂`. |
| `scaledLogRange_mono` | `theorem` | Pointwise monotonicity of `scaledLogRange` for `1 ≤ R₁(N) ≤ R₂(N)`. |
| `liminf_scaledLogRange_ge_of_eventually_exp_floor` | `theorem` | Eventual `(⌊e^(λ N)⌋₊ : ℕ∞) ≤ R(N)` (`λ > 0`) implies `(λ : EReal) ≤ liminf_{N → ∞} N⁻¹ log R(N)` (`log 2 / N` floor loss vanishes, A1 §4). |
| `ae_four_ranges_of_summable_large_bases` | `theorem` | **Borel–Cantelli + monotone-floor persistence transfer:** summable large-base failure tails (`b₀ ≤ b ≤ ⌊e^(λ N)⌋₊`) + fixed small-base convergence (`2 ≤ b < b₀`) imply eventual `(⌊e^(λ N)⌋₊ : ℕ∞) ≤ R_x(N, ε)` and `λ ≤ liminf` `μ`-a.e. for all four ranges `R ∈ {P, B, P_star, B_star}` (A1 §4). |
| `ae_four_ranges_of_summable_all_bases` | `theorem` | Special case `b₀ = 2` (summable failure tails across all `2 ≤ b ≤ ⌊e^(λ N)⌋₊`). |
| `ae_single_set_four_ranges_of_rat_squeezing` | `theorem` | **Countable rational squeezing to one full-measure Borel set `Ω`:** under `ContinuousOn I (Set.Ioo 0 1)` and rational-pair `(r, q) ∈ ℚ × ℚ` passage, one Borel set `Ω` with `μ Ωᶜ = 0` satisfies eventual `⌊e^(λ N)⌋₊ ≤ R_x(N, ε)` and `(I(ε) : EReal) ≤ liminf N⁻¹ log R_x(N, ε)` simultaneously for all `ε ∈ (0, 1)`, `0 < λ < I(ε)`, and all four ranges (A1 §4). |

#### §3. Unconditional End-to-End A1 Measure-Theoretic Lower Laws (6 declarations)

| Lean Declaration | Kind | A1 Reference & Mathematical Role |
| --- | --- | --- |
| `expSum` | `def` | Exponential orbit sum `S_N(b, h)(x) = ∑_{i < N} e(h b^i x)` (A1 §2 Lemma 1). |
| `integral_norm_sq_expSum_le` | `theorem` | **A1 §2 Lemma 1 (second moment):** `∫ ‖S_N(b, h)‖^2 dμ ≤ N + 2 ∑_{j < N} j W_j ≤ (1 + 2 ∑'_{j} j W_j) N` uniformly in `b ≥ 2` and `h ≠ 0`. |
| `ae_absoluteNormal_of_summable_dyadic_fourierTail` | `theorem` | **A1 §2 Lemma 1 (all fixed bases):** summable `∑ j W_j` on dyadic shells `\|ξ\| ≥ 2^(j - 1)` implies `AbsoluteNormal x` and `∀ b ≥ 2, D_N(x; b) → 0` `μ`-a.e. |
| `ae_polynomial_fourier_decay_lower_law` | `theorem` | **A1 §5 Theorem 1 (polynomial Fourier decay):** `‖μ̂(h)‖ ≤ L \|h\|^(-σ)` (`σ > 0`) implies a single Borel set `Ω` (`μ Ω = 1`) on which `AbsoluteNormal x`, eventual `⌊e^(λ N)⌋₊ ≤ R_x(N, ε)` (`0 < λ < I(ε)`), and `I(ε) ≤ liminf N⁻¹ log R_x(N, ε)` hold for all `ε ∈ (0, 1)` and all four ranges. |
| `ae_subexponential_fourier_decay_lower_law` | `theorem` | **A1 §6 Theorem 2 (subexponential decay for every `A > 0`):** `∀ A > 0, ∃ H_A ≥ 1, ∀ \|h\| ≥ H_A, ‖μ̂(h)‖ ≤ exp(-A √(log \|h\|))` implies the same simultaneous four-range lower law `≥ I(ε)` on one Borel set `Ω` (`μ Ω = 1`). |
| `ae_fixed_const_subexp_positive_lower_rate` | `theorem` | **A1 §6 Corollary 2.1 (one fixed `c > 0`):** `‖μ̂(h)‖ ≤ exp(-c √(log \|h\|))` for `\|h\| ≥ H₀` (`c > 0`) implies one Borel set `Ω` (`μ Ω = 1`) on which `AbsoluteNormal x` and `(0 : EReal) < liminf N⁻¹ log R_x(N, ε)` hold simultaneously for all `ε ∈ (0, 1)` and all four ranges. |

#### §4. Package E3 Bonus — Signed Two-Matching-Digits Carry/Borrow Dichotomy & Edge Inequality (8 declarations)

| Lean Declaration | Kind | E3 Reference & Mathematical Role |
| --- | --- | --- |
| `fracDigit` | `def` | 1-indexed floor-based fractional base-`b` digit `d_k(x) = ⌊b^k x⌋ - b ⌊b^(k-1) x⌋` for arbitrary signed `x ∈ ℝ` (`Periods/README.md` §§E1, E3). |
| `fracDigit_eq_floor_shift` | `theorem` | Identity `d_k(x) = ⌊b * shift b x (k - 1)⌋` for `k ≥ 1`, valid for negative and positive `x`. |
| `fracDigit_bounds` | `theorem` | Range `0 ≤ d_k(x) < b` for all `x ∈ ℝ`, `b ≥ 1`, `k ≥ 1`. |
| `two_matching_digits_diff_equal` | `theorem` | **E3 two-matching-digits carry/borrow dichotomy:** for any `b ≥ 2`, `k ≥ 1`, and `x, y ∈ ℝ`, `d_k(x) = d_k(y)` and `d_{k+1}(x) = d_{k+1}(y)` imply `(d_k(x-y), d_{k+1}(x-y)) = (0, 0)` (no borrow) or `(b - 1, b - 1)` (borrow `1`), hence `d_k(x - y) = d_{k+1}(x - y)`. |
| `hammingDigits` | `def` | Prefix Hamming digit-mismatch count `H_N(x, y; b)` on places `1 ≤ k ≤ N`. |
| `adjDigitChanges` | `def` | Prefix adjacent digit-change count `C_N(z; b)` on edges `(k, k + 1)` for `1 ≤ k ≤ N - 1`. |
| `adjDigitChanges_diff_le_two_mul_hamming_sub_endpoints` | `theorem` | **E3 edge-to-mismatch inequality:** `C_N(x - y; b) + e_1 + e_N ≤ 2 H_N(x, y; b)` for all `b ≥ 2`, `N ≥ 2`, and `x, y ∈ ℝ` (`C_N(x - y; b) ≤ 2 H_N(x, y; b)`). |
| `e3_sharpness_and_unit_ratio_controls` | `theorem` | **E3 sharpness & unit-ratio controls:** (1) `x = b^(-2), y = 0, N = 3` achieves equality `C_3(x - y; b) = 2 = 2 H_3(x, y; b)` with `e_1 = e_3 = 0`; (2) at unit ratio `q_E = 1` (`x = y + log 1`), `H_N(y + log 1, y; b) = 0` for all `N`. |
