module

public import NormalityChecker.Phase93RangeCore
public import NormalityChecker.Phase93RangeTransfer
public import NormalityChecker.FourierTest
public import Mathlib.Analysis.Calculus.MeanValue
public import Mathlib.Analysis.SpecialFunctions.Log.Deriv
public import Mathlib.MeasureTheory.Function.Floor
public import Mathlib.MeasureTheory.Integral.Bochner.Basic
public import Mathlib.MeasureTheory.Integral.Bochner.Set

/-!
# Phase 94 Package H — Fourier Lower-Bound Algebraic & Analytic Core (`Phase94FourierLower`)

Kernel-verified reusable formalization of the algebraic, trigonometric-polynomial, majorant,
and measure-theoretic core of Phase 94 Package A1 (`notes/phase94/Fourier/Lower/README.md`):

1. **Lowest-nonzero-digit congruence, zero-frequency uniqueness, prefix-cut divisibility,
   and sharp small-base controls (A1 §4 Lemma 4 & §8)**:
   - Shifted block radix frequency `shiftedRadixFreq r m b h = ∑_{i < m} h_i b^(r + i)`.
   - Exact lowest-nonzero-digit decomposition (`lowest_nonzero_digit_decomposition`) and
     quotient congruence mod `b` (`lowest_nonzero_digit_modEq`), yielding single-row
     zero-frequency uniqueness for `K < b` (`zero_row_of_shiftedRadixFreq_eq_zero`,
     `zero_row_of_bounded_radix_sum`), prefix-cut divisibility `(b : ℤ)^s ∣ ξ`, and the
     sharp minimum nonzero frequency lower bound `(b : ℤ)^s ≤ |ξ|`
     (`shiftedRadixFreq_nonzero_multiple_and_abs_ge`).
   - Sharp controls: explicit counterexample at `b = K` (`h_0 = K, h_1 = -1`,
     `sharp_threshold_zero_freq_failure`) and explicit nonzero-frequency collisions for every
     `K < b ≤ 2K` (`exists_nonzero_collision_of_lt_le_two_mul`, instantiated at `K = 2, b = 3`
     with `(2, -1)` and `(-1, 0)` in `collision_without_zero_freq_K2_b3`).

2. **Finite trigonometric polynomials, shifted block-product expansion, and `ℓ¹`
   coefficient-norm submultiplicativity (A1 §§3–4 & §8)**:
   - Symmetric degree-`≤ K` trigonometric polynomials `trigPoly K c x`, `ℓ¹` coefficient norm
     `trigL1Norm K c`, 1-periodicity / `shift b x` invariance (`trigPoly_shift_eq`),
     conjugate symmetrization (`symmetrizeCoeffs`), and degree padding (`padCoeffs`).
   - Exact `m`-fold shifted product expansion over rows (`trigBlockProd_eq_sum_rows`) and
     grouped integer frequencies (`trigBlockProd_eq_sum_grouped`), proving that when `K < b`,
     the constant Fourier coefficient equals `(c 0)^m` (`groupedBlockCoeff_zero_eq_pow`),
     every nonzero frequency has `|ξ| ≥ b^s`, and the `ℓ¹` sum of nonzero grouped Fourier
     coefficients satisfies `≤ ‖Q‖_{ℓ¹}^m - ‖c 0‖^m ≤ ‖Q‖_{ℓ¹}^m`
     (`sum_norm_nonzero_groupedBlockCoeff_le`).
   - Concrete A1 §8 degree-2 certificate polynomial (`a1CertCoeffs`, `c_0 = 26/27`,
     `c_{±1} = 224/405`, `c_{±2} = 112/405`, `‖Q‖_{ℓ¹} = 118/45`): exact two-copy Lebesgue
     integral inflation `(26/27)^2 + 2(224/405)(112/405) > (26/27)^2` at `b = 2` versus exact
     factorization `(26/27)^2` for every `b ≥ 3`.

3. **Bochner block-integral inequality and Markov arc-excess probability bound (A1 §4 Lemma 4)**:
   - Measure Fourier coefficient `fourierCoeff μ h = ∫ e(-h x) dμ(x)` on Borel probability
     measures `(μ : Measure ℝ) [IsProbabilityMeasure μ]`.
   - Complex and real-valued block-product integral inequalities
     (`norm_integral_trigBlockProd_sub_const_le`, `norm_integral_trigBlockProd_le`,
     `integral_real_trigBlockProd_le`):
     `∫ ∏_{i < m} Re(Q(b^(r+i) x)) dμ(x) ≤ (Re c(0))^m + ‖Q‖_{ℓ¹}^m * T`.
   - Borel measurability of `blockExcessEvent`, positive exponential slack when `c_0 < e^(-ρ)`
     (`const_pow_lt_exp_neg_mul`), and Markov majorant transfer (`measure_blockExcessEvent_le`):
     `μ(excess) ≤ e^(-ρ m) + C^m * T`.

4. **Prefix-cut discrepancy shift, outward grid rounding (Lemma 2), Bernoulli KL rate `I(ε)`
   convexity/continuity/Pinsker bound, trigonometric majorant existence (Lemma 3), and
   dyadic small-base clustering control (A1 §§1–3)**:
   - Exact prefix-removal count and sharp discrepancy shift `|D_N(x; b) - D_{N-s}(b^s x; b)| ≤ s/N`
     (and star version, with factor `1`), plus A1 Lemma 2 (`exists_retained_gridArc_of_radixDiscrepancy_gt`).
   - Bernoulli relative entropy `bernoulliKL`, rate `bernoulliRateI`, Pinsker lower bound
     `2 * r^2 ≤ bernoulliRateI r`, convexity (`convexOn_bernoulliRateI`), continuity on `(0, 1)`
     (`continuousOn_bernoulliRateI`), Lemma 3 tilt identity (`bernoulli_tilt_mean_eq_exp_neg_kl`),
     and kernel-verified existence of uniform real nonnegative trigonometric majorants across all
     active grid arcs (`exists_trig_majorant_for_arc`, `exists_uniform_grid_trig_majorants`).
   - Dyadic small-base clustering lower bound (`dyadic_cluster_starDiscrepancy_gt`, A1 §2).
-/

@[expose] public section
set_option autoImplicit false

open Filter Finset MeasureTheory intervalIntegral
open scoped Topology
open NormalityChecker NormalityChecker.Phase93Range

namespace NormalityChecker.Phase94Fourier

/-! ## 1. Shifted Radix Frequencies, Lowest Nonzero Digit, Zero-Frequency Uniqueness & Controls -/

/-- Shifted block radix frequency `∑_{i < m} h_i b^(r + i)` for a length-`m` block starting at `r`. -/
def shiftedRadixFreq (r m b : ℕ) (h : Fin m → ℤ) : ℤ :=
  ∑ i : Fin m, h i * (b : ℤ) ^ (r + i.val)

@[simp] theorem shiftedRadixFreq_zero (r m b : ℕ) :
    shiftedRadixFreq r m b 0 = 0 := by
  simp [shiftedRadixFreq]

theorem shiftedRadixFreq_eq_pow_mul (r m b : ℕ) (h : Fin m → ℤ) :
    shiftedRadixFreq r m b h = (b : ℤ) ^ r * ∑ i : Fin m, h i * (b : ℤ) ^ i.val := by
  unfold shiftedRadixFreq
  rw [mul_sum]
  refine sum_congr rfl fun i _ => ?_
  rw [pow_add]
  ring

/-- Prefix-cut divisibility: for every block start `r ≥ s`, `(b : ℤ)^s` divides `shiftedRadixFreq r m b h`. -/
theorem pow_dvd_shiftedRadixFreq {s r : ℕ} (hsr : s ≤ r) (m b : ℕ) (h : Fin m → ℤ) :
    (b : ℤ) ^ s ∣ shiftedRadixFreq r m b h := by
  rw [shiftedRadixFreq_eq_pow_mul]
  exact dvd_mul_of_dvd_left (pow_dvd_pow (b : ℤ) hsr) _

/-- **Lowest-nonzero-digit decomposition** (A1 §4 Lemma 4):
For any nonzero integer row `h : Fin m → ℤ`, its minimum nonzero index `j : Fin m` satisfies
`h j ≠ 0`, `∀ i < j, h i = 0`, and `shiftedRadixFreq r m b h = b^(r + j) * (h j + b * q)` for an
integer `q`. -/
theorem lowest_nonzero_digit_decomposition (r m b : ℕ) {h : Fin m → ℤ} (hne : h ≠ 0) :
    ∃ (j : Fin m) (q : ℤ),
      h j ≠ 0 ∧
      (∀ i : Fin m, i < j → h i = 0) ∧
      shiftedRadixFreq r m b h = (b : ℤ) ^ (r + j.val) * (h j + (b : ℤ) * q) := by
  obtain ⟨i₀, hi₀⟩ := Function.ne_iff.mp hne
  change h i₀ ≠ 0 at hi₀
  let S : Finset (Fin m) := univ.filter (fun i : Fin m => h i ≠ 0)
  have hS : S.Nonempty := ⟨i₀, mem_filter.mpr ⟨mem_univ i₀, hi₀⟩⟩
  let j : Fin m := S.min' hS
  have hj_mem : j ∈ S := min'_mem S hS
  have hj_ne : h j ≠ 0 := (mem_filter.mp hj_mem).2
  have hj_min : ∀ i : Fin m, i < j → h i = 0 := by
    intro i hij
    by_contra hnz
    have hi_mem : i ∈ S := mem_filter.mpr ⟨mem_univ i, hnz⟩
    exact (not_le_of_gt hij) (min'_le S i hi_mem)
  let T : Finset (Fin m) := univ.filter (fun i : Fin m => j < i)
  let q : ℤ := ∑ i ∈ T, h i * (b : ℤ) ^ (i.val - j.val - 1)
  refine ⟨j, q, hj_ne, hj_min, ?_⟩
  unfold shiftedRadixFreq
  have hsplit : ∑ i : Fin m, h i * (b : ℤ) ^ (r + i.val) =
      h j * (b : ℤ) ^ (r + j.val) + ∑ i ∈ T, h i * (b : ℤ) ^ (r + i.val) := by
    rw [← add_sum_erase univ _ (mem_univ j)]
    congr 1
    rw [← sum_subset (s₁ := T) (s₂ := univ.erase j)]
    · intro i hi
      have hjlt : j < i := (mem_filter.mp hi).2
      exact mem_erase.mpr ⟨hjlt.ne', mem_univ i⟩
    · intro i hi hnot
      have hne_ij : i ≠ j := (mem_erase.mp hi).1
      have hnot_gt : ¬ j < i := fun hgt => hnot (mem_filter.mpr ⟨mem_univ i, hgt⟩)
      have hilt : i < j := lt_of_le_of_ne (le_of_not_gt hnot_gt) hne_ij
      simp [hj_min i hilt]
  rw [hsplit]
  have htail : ∑ i ∈ T, h i * (b : ℤ) ^ (r + i.val) =
      (b : ℤ) ^ (r + j.val) * ((b : ℤ) * q) := by
    dsimp [q]
    rw [mul_sum, mul_sum]
    refine sum_congr rfl fun i hi => ?_
    have hjlt : j.val < i.val := (mem_filter.mp hi).2
    have hexp : r + i.val = ((r + j.val) + 1) + (i.val - j.val - 1) := by omega
    rw [hexp, pow_add, pow_add, pow_one]
    ring
  rw [htail]
  ring

/-- Lowest-nonzero-digit congruence modulo `b`: when `1 ≤ b` and `h ≠ 0`, at the lowest nonzero
index `j`, `b^(r + j)` divides `ξ = shiftedRadixFreq r m b h` and `ξ / b^(r + j) ≡ h j [ZMOD b]`. -/
theorem lowest_nonzero_digit_modEq {r m b : ℕ} (hb : 1 ≤ b) {h : Fin m → ℤ} (hne : h ≠ 0) :
    ∃ j : Fin m,
      h j ≠ 0 ∧
      (∀ i : Fin m, i < j → h i = 0) ∧
      (b : ℤ) ^ (r + j.val) ∣ shiftedRadixFreq r m b h ∧
      (shiftedRadixFreq r m b h / (b : ℤ) ^ (r + j.val)) ≡ h j [ZMOD (b : ℤ)] := by
  obtain ⟨j, q, hj_ne, hj_min, hdecomp⟩ := lowest_nonzero_digit_decomposition r m b hne
  have hb_pos : (0 : ℤ) < (b : ℤ) := by exact_mod_cast (show 0 < b by omega)
  have hpow_ne : (b : ℤ) ^ (r + j.val) ≠ 0 := (pow_pos hb_pos _).ne'
  refine ⟨j, hj_ne, hj_min, ⟨h j + (b : ℤ) * q, hdecomp⟩, ?_⟩
  rw [hdecomp, Int.mul_ediv_cancel_left _ hpow_ne, Int.modEq_iff_dvd]
  exact ⟨-q, by ring⟩

/-- **Zero-frequency uniqueness for shifted bounded integer rows** (A1 §4 Lemma 4):
For integer base `b > K`, any `h : Fin m → ℤ` with `∀ i, |h i| ≤ K` and
`∑_{i < m} h_i b^(r + i) = 0` must be identically zero. -/
theorem zero_row_of_shiftedRadixFreq_eq_zero {r m K b : ℕ} (hb : K < b)
    {h : Fin m → ℤ} (hK : ∀ i : Fin m, |h i| ≤ (K : ℤ))
    (hzero : shiftedRadixFreq r m b h = 0) :
    h = 0 := by
  by_contra hne
  obtain ⟨j, q, hj_ne, _, hdecomp⟩ := lowest_nonzero_digit_decomposition r m b hne
  rw [hzero] at hdecomp
  have hb_pos : (0 : ℤ) < (b : ℤ) := by exact_mod_cast (show 0 < b by omega)
  have hpow_ne : (b : ℤ) ^ (r + j.val) ≠ 0 := (pow_pos hb_pos _).ne'
  have hinner : h j + (b : ℤ) * q = 0 :=
    (mul_eq_zero.mp hdecomp.symm).resolve_left hpow_ne
  have hdvd : (b : ℤ) ∣ h j := ⟨-q, by linarith⟩
  have hnat_lt : (h j).natAbs < ((b : ℤ)).natAbs := by
    have hbounds := abs_le.mp (hK j)
    have hle_nat : (h j).natAbs ≤ K := by
      rcases Int.natAbs_eq (h j) with heq | heq <;> omega
    simpa using Nat.lt_of_le_of_lt hle_nat hb
  exact hj_ne (Int.eq_zero_of_dvd_of_natAbs_lt_natAbs hdvd hnat_lt)

/-- Unshifted `r = 0` form of zero-frequency uniqueness: `b > K` and `∑_{i < m} h_i b^i = 0`
with `|h_i| ≤ K` imply `h = 0`. -/
theorem zero_row_of_bounded_radix_sum {m K b : ℕ} (hb : K < b)
    {h : Fin m → ℤ} (hK : ∀ i : Fin m, |h i| ≤ (K : ℤ))
    (hzero : ∑ i : Fin m, h i * (b : ℤ) ^ i.val = 0) :
    h = 0 := by
  apply zero_row_of_shiftedRadixFreq_eq_zero (r := 0) hb hK
  simpa [shiftedRadixFreq] using hzero

/-- **Prefix-cut nonzero multiple and sharp minimum nonzero frequency** (A1 §4 Lemma 4):
For `K < b`, `s ≤ r`, and any nonzero `h : Fin m → ℤ` with `∀ i, |h i| ≤ K`, the shifted frequency
`ξ = ∑_{i < m} h_i b^(r + i)` is a **nonzero multiple of `b^s`** (and of `b^r`), and satisfies
`b^s ≤ b^r ≤ |ξ|`. -/
theorem shiftedRadixFreq_nonzero_multiple_and_abs_ge {s r m K b : ℕ}
    (hb : K < b) (hsr : s ≤ r)
    {h : Fin m → ℤ} (hK : ∀ i : Fin m, |h i| ≤ (K : ℤ)) (hne : h ≠ 0) :
    shiftedRadixFreq r m b h ≠ 0 ∧
    (∃ u : ℤ, u ≠ 0 ∧ shiftedRadixFreq r m b h = u * (b : ℤ) ^ s) ∧
    (b : ℤ) ^ r ≤ |shiftedRadixFreq r m b h| ∧
    (b : ℤ) ^ s ≤ |shiftedRadixFreq r m b h| := by
  have hfreq_ne : shiftedRadixFreq r m b h ≠ 0 := fun hz =>
    hne (zero_row_of_shiftedRadixFreq_eq_zero hb hK hz)
  have hb1 : (1 : ℤ) ≤ (b : ℤ) := by exact_mod_cast (show 1 ≤ b by omega)
  have hb_pos : (0 : ℤ) < (b : ℤ) := by exact_mod_cast (show 0 < b by omega)
  obtain ⟨u_r, hu_r_eq⟩ := pow_dvd_shiftedRadixFreq (le_rfl : r ≤ r) m b h
  have hu_r_ne : u_r ≠ 0 := by
    intro hz
    apply hfreq_ne
    rw [hu_r_eq, hz, mul_zero]
  obtain ⟨u_s, hu_s_eq⟩ := pow_dvd_shiftedRadixFreq hsr m b h
  have hu_s_ne : u_s ≠ 0 := by
    intro hz
    apply hfreq_ne
    rw [hu_s_eq, hz, mul_zero]
  have habs_ur : (1 : ℤ) ≤ |u_r| := Int.one_le_abs hu_r_ne
  have hge_r : (b : ℤ) ^ r ≤ |shiftedRadixFreq r m b h| := by
    rw [hu_r_eq, abs_mul, abs_of_pos (pow_pos hb_pos r)]
    exact le_mul_of_one_le_right (pow_nonneg hb_pos.le r) habs_ur
  have hge_s : (b : ℤ) ^ s ≤ |shiftedRadixFreq r m b h| :=
    (pow_le_pow_right₀ hb1 hsr).trans hge_r
  exact ⟨hfreq_ne, ⟨u_s, hu_s_ne, by linarith [hu_s_eq]⟩, hge_r, hge_s⟩

/-- Full frequency injectivity on `freqBox m K` holds when `2 * K < b`. -/
theorem shiftedRadixFreq_injective_of_two_mul_lt {r m K b : ℕ} (hb : 2 * K < b)
    {h₁ h₂ : Fin m → ℤ} (hK₁ : ∀ i : Fin m, |h₁ i| ≤ (K : ℤ))
    (hK₂ : ∀ i : Fin m, |h₂ i| ≤ (K : ℤ))
    (heq : shiftedRadixFreq r m b h₁ = shiftedRadixFreq r m b h₂) :
    h₁ = h₂ := by
  have hdiff_bdd : ∀ i : Fin m, |(h₁ - h₂) i| ≤ ((2 * K : ℕ) : ℤ) := by
    intro i
    change |h₁ i - h₂ i| ≤ _
    push_cast
    exact (abs_sub _ _).trans (by linarith [hK₁ i, hK₂ i])
  have hdiff_zero : shiftedRadixFreq r m b (h₁ - h₂) = 0 := by
    unfold shiftedRadixFreq at heq ⊢
    have hrew : (∑ i : Fin m, (h₁ - h₂) i * (b : ℤ) ^ (r + i.val)) =
        (∑ i : Fin m, h₁ i * (b : ℤ) ^ (r + i.val)) -
        (∑ i : Fin m, h₂ i * (b : ℤ) ^ (r + i.val)) := by
      rw [← sum_sub_distrib]
      refine sum_congr rfl fun i _ => by change (h₁ i - h₂ i) * _ = _; ring
    rw [hrew, heq, sub_self]
  have hz := zero_row_of_shiftedRadixFreq_eq_zero hb hdiff_bdd hdiff_zero
  funext i
  have hi : h₁ i - h₂ i = 0 := congrFun hz i
  linarith

/-- **Control (a1) — Sharp threshold failure at `b = K`**:
For every `K ≥ 1`, `m ≥ 2`, and shift `s`, the nonzero bounded row
`h = (K, -1, 0, ..., 0) ∈ freqBox m K` has `shiftedRadixFreq s m K h = 0` at base `b = K`. -/
theorem sharp_threshold_zero_freq_failure {K m : ℕ} (hK : 1 ≤ K) (hm : 2 ≤ m) (s : ℕ) :
    ∃ h ∈ freqBox m K, h ≠ 0 ∧
      h ⟨0, by omega⟩ = (K : ℤ) ∧
      h ⟨1, by omega⟩ = -1 ∧
      shiftedRadixFreq s m K h = 0 := by
  let h : Fin m → ℤ := fun i =>
    if i.val = 0 then (K : ℤ) else if i.val = 1 then -1 else 0
  have hmem : h ∈ freqBox m K := by
    rw [mem_freqBox_iff]
    intro i
    dsimp [h]
    split_ifs
    · simp
    · rw [abs_neg, abs_one]
      exact_mod_cast hK
    · simp
  have h0 : h ⟨0, by omega⟩ = (K : ℤ) := by simp [h]
  have h1 : h ⟨1, by omega⟩ = -1 := by simp [h]
  have hne : h ≠ 0 := by
    intro hz
    have h1z : h ⟨1, by omega⟩ = 0 := congrFun hz ⟨1, by omega⟩
    rw [h1] at h1z
    norm_num at h1z
  have hfreq : shiftedRadixFreq s m K h = 0 := by
    unfold shiftedRadixFreq
    let i0 : Fin m := ⟨0, by omega⟩
    let i1 : Fin m := ⟨1, by omega⟩
    have hi01 : i0 ≠ i1 := by
      intro heq
      have := congrArg Fin.val heq
      dsimp [i0, i1] at this
      omega
    rw [← add_sum_erase univ _ (mem_univ i0),
        ← add_sum_erase (univ.erase i0) _ (mem_erase.mpr ⟨hi01.symm, mem_univ i1⟩)]
    have hrest : ∑ i ∈ (univ.erase i0).erase i1, h i * (K : ℤ) ^ (s + i.val) = 0 := by
      refine sum_eq_zero fun i hi => ?_
      have hne1 : i ≠ i1 := (mem_erase.mp hi).1
      have hne0 : i ≠ i0 := (mem_erase.mp (mem_erase.mp hi).2).1
      have hv0 : i.val ≠ 0 := fun hv => hne0 (Fin.ext hv)
      have hv1 : i.val ≠ 1 := fun hv => hne1 (Fin.ext hv)
      simp [h, hv0, hv1]
    rw [hrest, add_zero]
    have hi0_eq : h i0 = (K : ℤ) := h0
    have hi1_eq : h i1 = -1 := h1
    have hv1_eq : i1.val = 1 := rfl
    rw [hi0_eq, hi1_eq, hv1_eq, pow_add, pow_one]
    ring
  exact ⟨h, hmem, hne, h0, h1, hfreq⟩

/-- **Control (a2) — Nonzero frequency collisions in the intermediate regime `K < b ≤ 2K`**
(A1 §4): whenever `K < b ≤ 2K`, zero-frequency uniqueness holds, yet injectivity fails via the
explicit colliding pair `h₁ = (K, -1)` and `h₂ = (K - b, 0)` at nonzero frequency `(K - b) b^s`. -/
theorem exists_nonzero_collision_of_lt_le_two_mul {K b : ℕ}
    (hKb : K < b) (hb2K : b ≤ 2 * K) (s : ℕ) :
    ∃ h₁ ∈ freqBox 2 K, ∃ h₂ ∈ freqBox 2 K,
      h₁ ≠ h₂ ∧
      shiftedRadixFreq s 2 b h₁ = shiftedRadixFreq s 2 b h₂ ∧
      shiftedRadixFreq s 2 b h₁ ≠ 0 := by
  have hK1 : 1 ≤ K := by omega
  let h₁ : Fin 2 → ℤ := ![(K : ℤ), -1]
  let h₂ : Fin 2 → ℤ := ![(K : ℤ) - (b : ℤ), 0]
  have hh₁ : h₁ ∈ freqBox 2 K := by
    rw [mem_freqBox_iff]
    intro i
    fin_cases i
    · change |(K : ℤ)| ≤ (K : ℤ)
      simp
    · change |(-1 : ℤ)| ≤ (K : ℤ)
      rw [abs_neg, abs_one]
      exact_mod_cast hK1
  have hh₂ : h₂ ∈ freqBox 2 K := by
    rw [mem_freqBox_iff]
    intro i
    fin_cases i
    · change |(K : ℤ) - (b : ℤ)| ≤ (K : ℤ)
      rw [abs_le]
      omega
    · change |(0 : ℤ)| ≤ (K : ℤ)
      simp
  have hne : h₁ ≠ h₂ := by
    intro heq
    have := congrFun heq 1
    simp [h₁, h₂] at this
  have hval₁ : shiftedRadixFreq s 2 b h₁ = ((K : ℤ) - (b : ℤ)) * (b : ℤ) ^ s := by
    simp [shiftedRadixFreq, Fin.sum_univ_two, h₁, pow_add, pow_one]
    ring
  have hval₂ : shiftedRadixFreq s 2 b h₂ = ((K : ℤ) - (b : ℤ)) * (b : ℤ) ^ s := by
    simp [shiftedRadixFreq, Fin.sum_univ_two, h₂]
  have hnz : shiftedRadixFreq s 2 b h₁ ≠ 0 := by
    rw [hval₁]
    refine mul_ne_zero (by omega) ?_
    exact (pow_pos (by exact_mod_cast (show 0 < b by omega)) s).ne'
  exact ⟨h₁, hh₁, h₂, hh₂, hne, hval₁.trans hval₂.symm, hnz⟩

/-- Exact A1 §4 collision witness at `K = 2, b = 3`: rows `(2, -1)` and `(-1, 0)` collide at
nonzero frequency `-3^s`, while no nonzero row in `freqBox m 2` has frequency `0`. -/
theorem collision_without_zero_freq_K2_b3 (s : ℕ) :
    ![(2 : ℤ), -1] ∈ freqBox 2 2 ∧
    ![(-1 : ℤ), 0] ∈ freqBox 2 2 ∧
    shiftedRadixFreq s 2 3 ![(2 : ℤ), -1] = -(3 : ℤ) ^ s ∧
    shiftedRadixFreq s 2 3 ![(-1 : ℤ), 0] = -(3 : ℤ) ^ s ∧
    (∀ (m : ℕ) (h : Fin m → ℤ), h ∈ freqBox m 2 → shiftedRadixFreq s m 3 h = 0 → h = 0) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · rw [mem_freqBox_iff]; intro i; fin_cases i <;> simp
  · rw [mem_freqBox_iff]; intro i; fin_cases i <;> simp
  · simp [shiftedRadixFreq, Fin.sum_univ_two, pow_add, pow_one]; ring
  · simp [shiftedRadixFreq, Fin.sum_univ_two]
  · intro m h hh hz
    exact zero_row_of_shiftedRadixFreq_eq_zero (by decide : 2 < 3) (mem_freqBox_iff.mp hh) hz

/-! ## 2. Finite Trigonometric Polynomials, Block Product Expansion & `ℓ¹` Submultiplicativity -/

private lemma continuous_finsetSum_C {ι : Type*} [DecidableEq ι] (s : Finset ι)
    (f : ι → ℝ → ℂ) (hf : ∀ i ∈ s, Continuous (f i)) :
    Continuous (fun x : ℝ => ∑ i ∈ s, f i x) := by
  induction s using Finset.induction_on with
  | empty => simpa using (continuous_const : Continuous (fun _ : ℝ => (0 : ℂ)))
  | @insert a s ha ih =>
    have hrew : (fun x : ℝ => ∑ i ∈ insert a s, f i x) =
        (fun x : ℝ => f a x + ∑ i ∈ s, f i x) := funext fun _ => sum_insert ha
    rw [hrew]
    exact (hf a (mem_insert_self a s)).add (ih fun i hi => hf i (mem_insert_of_mem hi))

private lemma continuous_finsetProd_C {ι : Type*} [DecidableEq ι] (s : Finset ι)
    (f : ι → ℝ → ℂ) (hf : ∀ i ∈ s, Continuous (f i)) :
    Continuous (fun x : ℝ => ∏ i ∈ s, f i x) := by
  induction s using Finset.induction_on with
  | empty => simpa using (continuous_const : Continuous (fun _ : ℝ => (1 : ℂ)))
  | @insert a s ha ih =>
    have hrew : (fun x : ℝ => ∏ i ∈ insert a s, f i x) =
        (fun x : ℝ => f a x * ∏ i ∈ s, f i x) := funext fun _ => prod_insert ha
    rw [hrew]
    exact (hf a (mem_insert_self a s)).mul (ih fun i hi => hf i (mem_insert_of_mem hi))

private lemma continuous_finsetProd_R {ι : Type*} [DecidableEq ι] (s : Finset ι)
    (f : ι → ℝ → ℝ) (hf : ∀ i ∈ s, Continuous (f i)) :
    Continuous (fun x : ℝ => ∏ i ∈ s, f i x) := by
  induction s using Finset.induction_on with
  | empty => simpa using (continuous_const : Continuous (fun _ : ℝ => (1 : ℝ)))
  | @insert a s ha ih =>
    have hrew : (fun x : ℝ => ∏ i ∈ insert a s, f i x) =
        (fun x : ℝ => f a x * ∏ i ∈ s, f i x) := funext fun _ => prod_insert ha
    rw [hrew]
    exact (hf a (mem_insert_self a s)).mul (ih fun i hi => hf i (mem_insert_of_mem hi))

private lemma intervalIntegral_finsetSum_C {ι : Type*} [DecidableEq ι] (s : Finset ι)
    (f : ι → ℝ → ℂ) (hf : ∀ i ∈ s, Continuous (f i)) :
    (∫ x in (0 : ℝ)..1, ∑ i ∈ s, f i x) = ∑ i ∈ s, ∫ x in (0 : ℝ)..1, f i x := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    have ha_int : IntervalIntegrable (f a) volume 0 1 :=
      (hf a (mem_insert_self a s)).intervalIntegrable 0 1
    have hs_int : IntervalIntegrable (fun x : ℝ => ∑ i ∈ s, f i x) volume 0 1 :=
      (continuous_finsetSum_C s f (fun i hi => hf i (mem_insert_of_mem hi))).intervalIntegrable 0 1
    have hrew : (fun x : ℝ => ∑ i ∈ insert a s, f i x) =
        (fun x : ℝ => f a x + ∑ i ∈ s, f i x) := funext fun _ => sum_insert ha
    rw [hrew, intervalIntegral.integral_add ha_int hs_int,
        sum_insert ha, ih (fun i hi => hf i (mem_insert_of_mem hi))]

private lemma integrable_finsetSum_C {ι : Type*} [DecidableEq ι] (μ : Measure ℝ)
    (s : Finset ι) (f : ι → ℝ → ℂ) (hf : ∀ i ∈ s, Integrable (f i) μ) :
    Integrable (fun x : ℝ => ∑ i ∈ s, f i x) μ := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    have hrew : (fun x : ℝ => ∑ i ∈ insert a s, f i x) =
        (fun x : ℝ => f a x + ∑ i ∈ s, f i x) := funext fun _ => sum_insert ha
    rw [hrew]
    exact (hf a (mem_insert_self a s)).add (ih fun i hi => hf i (mem_insert_of_mem hi))

private lemma bochnerIntegral_finsetSum_C {ι : Type*} [DecidableEq ι] (μ : Measure ℝ)
    (s : Finset ι) (f : ι → ℝ → ℂ) (hf : ∀ i ∈ s, Integrable (f i) μ) :
    (∫ x, ∑ i ∈ s, f i x ∂μ) = ∑ i ∈ s, ∫ x, f i x ∂μ := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    have hs_int : Integrable (fun x : ℝ => ∑ i ∈ s, f i x) μ :=
      integrable_finsetSum_C μ s f (fun i hi => hf i (mem_insert_of_mem hi))
    have hrew : (fun x : ℝ => ∑ i ∈ insert a s, f i x) =
        (fun x : ℝ => f a x + ∑ i ∈ s, f i x) := funext fun _ => sum_insert ha
    rw [hrew, integral_add (hf a (mem_insert_self a s)) hs_int,
        sum_insert ha, ih (fun i hi => hf i (mem_insert_of_mem hi))]

private lemma norm_prod_fin_C {m : ℕ} (v : Fin m → ℂ) :
    ‖∏ i : Fin m, v i‖ = ∏ i : Fin m, ‖v i‖ := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [Fin.prod_univ_succ, norm_mul, ih, Fin.prod_univ_succ]

/-- Symmetric integer frequency window `{-K, ..., K}`. -/
def symFreqs (K : ℕ) : Finset ℤ :=
  Icc (-(K : ℤ)) (K : ℤ)

theorem mem_symFreqs_iff {K : ℕ} {h : ℤ} :
    h ∈ symFreqs K ↔ |h| ≤ (K : ℤ) := by
  rw [symFreqs, mem_Icc, abs_le]

theorem zero_mem_symFreqs (K : ℕ) : (0 : ℤ) ∈ symFreqs K := by
  rw [mem_symFreqs_iff]; simp

theorem symFreqs_mono {K₁ K₂ : ℕ} (hK : K₁ ≤ K₂) :
    symFreqs K₁ ⊆ symFreqs K₂ := by
  intro h hh
  rw [mem_symFreqs_iff] at hh ⊢
  exact hh.trans (by exact_mod_cast hK)

/-- Finite trigonometric polynomial `Q(x) = ∑_{h = -K}^K c(h) e(h x)` of degree at most `K`. -/
noncomputable def trigPoly (K : ℕ) (c : ℤ → ℂ) (x : ℝ) : ℂ :=
  ∑ h ∈ symFreqs K, c h * phase ((h : ℝ) * x)

/-- `ℓ¹` Fourier coefficient norm `‖Q‖_{ℓ¹} = ∑_{h = -K}^K ‖c(h)‖`. -/
noncomputable def trigL1Norm (K : ℕ) (c : ℤ → ℂ) : ℝ :=
  ∑ h ∈ symFreqs K, ‖c h‖

theorem trigL1Norm_nonneg (K : ℕ) (c : ℤ → ℂ) :
    0 ≤ trigL1Norm K c :=
  sum_nonneg fun _ _ => norm_nonneg _

theorem norm_const_le_trigL1Norm (K : ℕ) (c : ℤ → ℂ) :
    ‖c 0‖ ≤ trigL1Norm K c :=
  single_le_sum (fun _ _ => norm_nonneg _) (zero_mem_symFreqs K)

theorem norm_trigPoly_le (K : ℕ) (c : ℤ → ℂ) (x : ℝ) :
    ‖trigPoly K c x‖ ≤ trigL1Norm K c := by
  unfold trigPoly trigL1Norm
  refine (norm_sum_le _ _).trans (sum_le_sum fun h _ => ?_)
  rw [norm_mul, norm_phase, mul_one]

private lemma phase_int_add_int (h z : ℤ) (x : ℝ) :
    phase ((h : ℝ) * (x + (z : ℝ))) = phase ((h : ℝ) * x) := by
  have hmul : (h : ℝ) * (x + (z : ℝ)) = (h : ℝ) * x + ((h * z : ℤ) : ℝ) := by
    push_cast; ring
  rw [hmul, phase_add]
  have hone : phase ((h * z : ℤ) : ℝ) = 1 := by
    unfold phase
    have hrew : 2 * (Real.pi : ℂ) * Complex.I * (((h * z : ℤ) : ℝ) : ℂ) =
        ((h * z : ℤ) : ℂ) * (2 * (Real.pi : ℂ) * Complex.I) := by push_cast; ring
    rw [hrew]
    exact Complex.exp_int_mul_two_pi_mul_I (h * z)
  rw [hone, mul_one]

theorem trigPoly_add_int (K : ℕ) (c : ℤ → ℂ) (x : ℝ) (z : ℤ) :
    trigPoly K c (x + (z : ℝ)) = trigPoly K c x := by
  unfold trigPoly
  refine sum_congr rfl fun h _ => ?_
  rw [phase_int_add_int]

theorem trigPoly_fract_eq (K : ℕ) (c : ℤ → ℂ) (x : ℝ) :
    trigPoly K c (Int.fract x) = trigPoly K c x := by
  conv_rhs => rw [← Int.fract_add_floor x]
  exact (trigPoly_add_int K c (Int.fract x) ⌊x⌋).symm

/-- `Q({b^n x}) = Q(b^n x)` for every integer-frequency trigonometric polynomial `Q`. -/
theorem trigPoly_shift_eq (K : ℕ) (c : ℤ → ℂ) (b n : ℕ) (x : ℝ) :
    trigPoly K c (shift b x n) = trigPoly K c ((b : ℝ) ^ n * x) :=
  trigPoly_fract_eq K c ((b : ℝ) ^ n * x)

private lemma continuous_phase_int (m : ℤ) :
    Continuous (fun x : ℝ => phase ((m : ℝ) * x)) := by
  unfold phase
  fun_prop

theorem continuous_trigPoly (K : ℕ) (c : ℤ → ℂ) :
    Continuous (trigPoly K c) := by
  unfold trigPoly
  exact continuous_finsetSum_C (symFreqs K) _ fun h _ =>
    continuous_const.mul (continuous_phase_int h)

/-- The integral of `trigPoly K c` over `[0, 1]` wrt Lebesgue measure equals `c 0`. -/
theorem integral_trigPoly_unit (K : ℕ) (c : ℤ → ℂ) :
    (∫ x in (0 : ℝ)..1, trigPoly K c x) = c 0 := by
  unfold trigPoly
  rw [intervalIntegral_finsetSum_C (symFreqs K)
      (fun h x => c h * phase ((h : ℝ) * x))
      (fun h _ => continuous_const.mul (continuous_phase_int h))]
  simp_rw [intervalIntegral.integral_const_mul, integral_phase_int]
  rw [Finset.sum_eq_single (0 : ℤ)]
  · simp
  · intro h _ hne; simp [hne]
  · intro hnot; exact (hnot (zero_mem_symFreqs K)).elim

/-- If `trigPoly K c` is everywhere real-valued (`im = 0`), then `c 0` equals the coerced real
integral `∫ x in 0..1, (trigPoly K c x).re`. -/
theorem const_eq_ofReal_integral_re {K : ℕ} {c : ℤ → ℂ}
    (hreal : ∀ x : ℝ, (trigPoly K c x).im = 0) :
    c 0 = (((∫ x in (0 : ℝ)..1, (trigPoly K c x).re) : ℝ) : ℂ) := by
  rw [← integral_trigPoly_unit K c]
  have hfn : trigPoly K c = fun x : ℝ => (((trigPoly K c x).re : ℝ) : ℂ) := by
    funext x
    exact Complex.ext rfl (by simp [hreal x])
  conv_lhs => rw [hfn]
  exact intervalIntegral.integral_ofReal

theorem const_im_eq_zero_of_trigPoly_im_zero {K : ℕ} {c : ℤ → ℂ}
    (hreal : ∀ x : ℝ, (trigPoly K c x).im = 0) :
    (c 0).im = 0 := by
  rw [const_eq_ofReal_integral_re hreal, Complex.ofReal_im]

theorem const_re_eq_integral_re {K : ℕ} {c : ℤ → ℂ}
    (hreal : ∀ x : ℝ, (trigPoly K c x).im = 0) :
    (c 0).re = ∫ x in (0 : ℝ)..1, (trigPoly K c x).re := by
  have h := congrArg Complex.re (const_eq_ofReal_integral_re hreal)
  simpa using h

/-- Zero-padded coefficients lifting a degree-`≤ K₁` polynomial to any `K₂ ≥ K₁`. -/
def padCoeffs (K₁ : ℕ) (c : ℤ → ℂ) (h : ℤ) : ℂ :=
  if h ∈ symFreqs K₁ then c h else 0

@[simp] theorem padCoeffs_zero (K₁ : ℕ) (c : ℤ → ℂ) :
    padCoeffs K₁ c 0 = c 0 := by
  simp [padCoeffs, zero_mem_symFreqs]

theorem trigPoly_padCoeffs_eq {K₁ K₂ : ℕ} (hK : K₁ ≤ K₂) (c : ℤ → ℂ) (x : ℝ) :
    trigPoly K₂ (padCoeffs K₁ c) x = trigPoly K₁ c x := by
  unfold trigPoly padCoeffs
  rw [← sum_subset (symFreqs_mono hK)]
  · refine sum_congr rfl fun h hh => by simp [hh]
  · intro h _ hnot; simp [hnot]

/-- Conjugate-symmetrized coefficients `(c(h) + conj(c(-h))) / 2`, producing the real part of `Q`. -/
noncomputable def symmetrizeCoeffs (c : ℤ → ℂ) (h : ℤ) : ℂ :=
  (c h + starRingEnd ℂ (c (-h))) / 2

theorem trigPoly_symmetrizeCoeffs_eq_re (K : ℕ) (c : ℤ → ℂ) (x : ℝ) :
    trigPoly K (symmetrizeCoeffs c) x = (((trigPoly K c x).re : ℝ) : ℂ) := by
  have hconj_phase : ∀ h : ℤ, starRingEnd ℂ (phase ((h : ℝ) * x)) = phase (((-h : ℤ) : ℝ) * x) := by
    intro h
    unfold phase
    rw [← Complex.exp_conj]
    congr 1
    simp only [map_mul, Complex.conj_ofReal, Complex.conj_I, map_ofNat]
    push_cast
    ring
  have hsum_conj : ∑ h ∈ symFreqs K, starRingEnd ℂ (c (-h)) * phase ((h : ℝ) * x) =
      starRingEnd ℂ (trigPoly K c x) := by
    unfold trigPoly
    rw [map_sum]
    refine sum_bij (fun h _ => -h) ?_ ?_ ?_ ?_
    · intro h hh
      rw [mem_symFreqs_iff] at hh ⊢
      simpa using hh
    · intro h₁ _ h₂ _ heq; linarith
    · intro h hh
      refine ⟨-h, ?_, by ring⟩
      rw [mem_symFreqs_iff] at hh ⊢
      simpa using hh
    · intro h _
      rw [map_mul, hconj_phase, neg_neg]
  unfold trigPoly symmetrizeCoeffs
  have hsplit : ∑ h ∈ symFreqs K, ((c h + starRingEnd ℂ (c (-h))) / 2) * phase ((h : ℝ) * x) =
      ((∑ h ∈ symFreqs K, c h * phase ((h : ℝ) * x)) +
       (∑ h ∈ symFreqs K, starRingEnd ℂ (c (-h)) * phase ((h : ℝ) * x))) / 2 := by
    rw [← sum_add_distrib, sum_div]
    refine sum_congr rfl fun h _ => by ring
  rw [hsplit, hsum_conj]
  change (trigPoly K c x + starRingEnd ℂ (trigPoly K c x)) / 2 = (((trigPoly K c x).re : ℝ) : ℂ)
  rw [Complex.add_conj]
  push_cast
  ring

/-- Shifted `m`-fold trigonometric block product `∏_{i < m} Q(b^(r + i) x)`. -/
noncomputable def trigBlockProd (K : ℕ) (c : ℤ → ℂ) (r m b : ℕ) (x : ℝ) : ℂ :=
  ∏ i : Fin m, trigPoly K c ((b : ℝ) ^ (r + i.val) * x)

theorem trigBlockProd_eq_prod_shift (K : ℕ) (c : ℤ → ℂ) (r m b : ℕ) (x : ℝ) :
    trigBlockProd K c r m b x = ∏ i : Fin m, trigPoly K c (shift b x (r + i.val)) := by
  unfold trigBlockProd
  refine prod_congr rfl fun i _ => (trigPoly_shift_eq K c b (r + i.val) x).symm

/-- Row coefficient `∏_{i < m} c(h_i)` in the `m`-fold tensor expansion of `trigBlockProd`. -/
def blockRowCoeff (c : ℤ → ℂ) {m : ℕ} (h : Fin m → ℤ) : ℂ :=
  ∏ i : Fin m, c (h i)

@[simp] theorem blockRowCoeff_zero (c : ℤ → ℂ) (m : ℕ) :
    blockRowCoeff c (0 : Fin m → ℤ) = (c 0) ^ m := by
  simp [blockRowCoeff]

/-- Finite integer frequency support `{shiftedRadixFreq r m b h | h ∈ freqBox m K}`. -/
def blockFreqSupport (r m K b : ℕ) : Finset ℤ :=
  (freqBox m K).image (shiftedRadixFreq r m b)

theorem zero_mem_blockFreqSupport (r m K b : ℕ) :
    (0 : ℤ) ∈ blockFreqSupport r m K b :=
  mem_image.mpr ⟨0, zero_mem_freqBox m K, shiftedRadixFreq_zero r m b⟩

/-- Grouped integer Fourier coefficient collecting all rows in `freqBox m K` with frequency `ξ`. -/
def groupedBlockCoeff (K : ℕ) (c : ℤ → ℂ) (r m b : ℕ) (ξ : ℤ) : ℂ :=
  ∑ h ∈ (freqBox m K).filter (fun h => shiftedRadixFreq r m b h = ξ), blockRowCoeff c h

private lemma phase_sum_fin {m : ℕ} (v : Fin m → ℝ) :
    (∏ i : Fin m, phase (v i)) = phase (∑ i : Fin m, v i) := by
  unfold phase
  rw [← Complex.exp_sum, Complex.ofReal_sum, mul_sum]

/-- **Exact row-wise Fourier expansion of `trigBlockProd`** over `freqBox m K = [-K, K]^m`. -/
theorem trigBlockProd_eq_sum_rows (K : ℕ) (c : ℤ → ℂ) (r m b : ℕ) (x : ℝ) :
    trigBlockProd K c r m b x =
      ∑ h ∈ freqBox m K, blockRowCoeff c h * phase ((shiftedRadixFreq r m b h : ℝ) * x) := by
  unfold trigBlockProd trigPoly freqBox symFreqs
  rw [Finset.prod_univ_sum]
  refine sum_congr rfl fun h _ => ?_
  rw [Finset.prod_mul_distrib, phase_sum_fin]
  unfold blockRowCoeff shiftedRadixFreq
  congr 2
  push_cast
  rw [sum_mul]
  refine sum_congr rfl fun i _ => by ring

/-- **Exact grouped integer-frequency Fourier series of `trigBlockProd`**. -/
theorem trigBlockProd_eq_sum_grouped (K : ℕ) (c : ℤ → ℂ) (r m b : ℕ) (x : ℝ) :
    trigBlockProd K c r m b x =
      ∑ ξ ∈ blockFreqSupport r m K b, groupedBlockCoeff K c r m b ξ * phase ((ξ : ℝ) * x) := by
  rw [trigBlockProd_eq_sum_rows]
  unfold blockFreqSupport groupedBlockCoeff
  rw [← Finset.sum_fiberwise_of_maps_to (fun h hh => mem_image_of_mem (shiftedRadixFreq r m b) hh)]
  refine sum_congr rfl fun ξ _ => ?_
  rw [sum_mul]
  refine sum_congr rfl fun h hh => ?_
  rw [(mem_filter.mp hh).2]

/-- **Constant Fourier term of `trigBlockProd`** (A1 §4 Lemma 4):
Whenever `K < b`, zero-frequency uniqueness forces `groupedBlockCoeff K c r m b 0 = (c 0)^m`. -/
theorem groupedBlockCoeff_zero_eq_pow {r m K b : ℕ} (hb : K < b) (c : ℤ → ℂ) :
    groupedBlockCoeff K c r m b 0 = (c 0) ^ m := by
  unfold groupedBlockCoeff
  have hsing : (freqBox m K).filter (fun h => shiftedRadixFreq r m b h = 0) = {0} := by
    ext h
    simp only [mem_filter, mem_singleton]
    constructor
    · rintro ⟨hh, hz⟩
      exact zero_row_of_shiftedRadixFreq_eq_zero hb (mem_freqBox_iff.mp hh) hz
    · rintro rfl
      exact ⟨zero_mem_freqBox m K, shiftedRadixFreq_zero r m b⟩
  rw [hsing, sum_singleton, blockRowCoeff_zero]

/-- For `K < b` and `s ≤ r`, every nonzero integer frequency in `blockFreqSupport r m K b` is a
multiple of `b^s` of absolute value at least `b^s` (and at least `b^r`). -/
theorem mem_erase_zero_blockFreqSupport {s r m K b : ℕ} (hb : K < b) (hsr : s ≤ r)
    {ξ : ℤ} (hξ : ξ ∈ (blockFreqSupport r m K b).erase 0) :
    ξ ≠ 0 ∧ (b : ℤ) ^ s ∣ ξ ∧ (b : ℤ) ^ r ≤ |ξ| ∧ (b : ℤ) ^ s ≤ |ξ| := by
  obtain ⟨hne0, himg⟩ := mem_erase.mp hξ
  obtain ⟨h, hh_mem, rfl⟩ := mem_image.mp himg
  have hh_ne : h ≠ 0 := by
    rintro rfl
    exact hne0 (shiftedRadixFreq_zero r m b)
  obtain ⟨_, _, hge_r, hge_s⟩ :=
    shiftedRadixFreq_nonzero_multiple_and_abs_ge hb hsr (mem_freqBox_iff.mp hh_mem) hh_ne
  exact ⟨hne0, pow_dvd_shiftedRadixFreq hsr m b h, hge_r, hge_s⟩

/-- Exact row-level `ℓ¹` multiplicativity: `∑_{h ∈ [-K, K]^m} ‖∏_i c(h_i)‖ = ‖Q‖_{ℓ¹}^m`. -/
theorem sum_norm_blockRowCoeff_eq_pow (K : ℕ) (c : ℤ → ℂ) (m : ℕ) :
    (∑ h ∈ freqBox m K, ‖blockRowCoeff c h‖) = (trigL1Norm K c) ^ m := by
  unfold blockRowCoeff trigL1Norm freqBox symFreqs
  simp_rw [norm_prod_fin_C]
  have hpow : (∑ h ∈ Icc (-(K : ℤ)) (K : ℤ), ‖c h‖) ^ m =
      ∏ _i : Fin m, ∑ h ∈ Icc (-(K : ℤ)) (K : ℤ), ‖c h‖ := by
    simp
  rw [hpow, Finset.prod_univ_sum]

theorem sum_norm_erase_zero_blockRowCoeff_eq (K : ℕ) (c : ℤ → ℂ) (m : ℕ) :
    (∑ h ∈ (freqBox m K).erase 0, ‖blockRowCoeff c h‖) = (trigL1Norm K c) ^ m - ‖c 0‖ ^ m := by
  have htot := sum_norm_blockRowCoeff_eq_pow K c m
  rw [← add_sum_erase _ _ (zero_mem_freqBox m K), blockRowCoeff_zero, norm_pow] at htot
  linarith

/-- Grouped `ℓ¹` Fourier norm submultiplicativity:
`∑_{ξ ∈ support} ‖A(ξ)‖ ≤ ‖Q‖_{ℓ¹}^m`. -/
theorem sum_norm_groupedBlockCoeff_le_pow (K : ℕ) (c : ℤ → ℂ) (r m b : ℕ) :
    (∑ ξ ∈ blockFreqSupport r m K b, ‖groupedBlockCoeff K c r m b ξ‖) ≤ (trigL1Norm K c) ^ m := by
  calc
    (∑ ξ ∈ blockFreqSupport r m K b, ‖groupedBlockCoeff K c r m b ξ‖)
        ≤ ∑ ξ ∈ blockFreqSupport r m K b,
            ∑ h ∈ (freqBox m K).filter (fun h => shiftedRadixFreq r m b h = ξ),
              ‖blockRowCoeff c h‖ :=
      sum_le_sum fun ξ _ => norm_sum_le _ _
    _ = ∑ h ∈ freqBox m K, ‖blockRowCoeff c h‖ :=
      Finset.sum_fiberwise_of_maps_to (fun h hh => mem_image_of_mem (shiftedRadixFreq r m b) hh) _
    _ = (trigL1Norm K c) ^ m := sum_norm_blockRowCoeff_eq_pow K c m

/-- **Sharp nonzero Fourier coefficient `ℓ¹` bound**:
When `K < b`, the sum of norms of all nonzero grouped Fourier coefficients of `trigBlockProd` is
at most `‖Q‖_{ℓ¹}^m - ‖c 0‖^m` (and hence at most `‖Q‖_{ℓ¹}^m`). -/
theorem sum_norm_nonzero_groupedBlockCoeff_le {r m K b : ℕ} (hb : K < b) (c : ℤ → ℂ) :
    (∑ ξ ∈ (blockFreqSupport r m K b).erase 0, ‖groupedBlockCoeff K c r m b ξ‖) ≤
      (trigL1Norm K c) ^ m - ‖c 0‖ ^ m := by
  have htot := sum_norm_groupedBlockCoeff_le_pow K c r m b
  rw [← add_sum_erase _ _ (zero_mem_blockFreqSupport r m K b),
      groupedBlockCoeff_zero_eq_pow hb c, norm_pow] at htot
  linarith

theorem sum_norm_nonzero_groupedBlockCoeff_le_pow {r m K b : ℕ} (hb : K < b) (c : ℤ → ℂ) :
    (∑ ξ ∈ (blockFreqSupport r m K b).erase 0, ‖groupedBlockCoeff K c r m b ξ‖) ≤
      (trigL1Norm K c) ^ m :=
  (sum_norm_nonzero_groupedBlockCoeff_le hb c).trans
    (sub_le_self _ (pow_nonneg (norm_nonneg _) m))

/-- Lebesgue integral over `[0, 1]` of `trigBlockProd` equals `(c 0)^m` whenever `K < b`. -/
theorem integral_trigBlockProd_unit {r m K b : ℕ} (hb : K < b) (c : ℤ → ℂ) :
    (∫ x in (0 : ℝ)..1, trigBlockProd K c r m b x) = (c 0) ^ m := by
  simp_rw [trigBlockProd_eq_sum_grouped]
  rw [intervalIntegral_finsetSum_C (blockFreqSupport r m K b)
      (fun ξ x => groupedBlockCoeff K c r m b ξ * phase ((ξ : ℝ) * x))
      (fun ξ _ => continuous_const.mul (continuous_phase_int ξ))]
  simp_rw [intervalIntegral.integral_const_mul, integral_phase_int]
  rw [Finset.sum_eq_single (0 : ℤ)]
  · simp [groupedBlockCoeff_zero_eq_pow hb c]
  · intro ξ _ hne; simp [hne]
  · intro hnot; exact (hnot (zero_mem_blockFreqSupport r m K b)).elim

/-- Concrete degree-2 polynomial coefficients from A1 §8 (`c_0 = 26/27`, `c_{±1} = 224/405`,
`c_{±2} = 112/405`). -/
noncomputable def a1CertCoeffs (h : ℤ) : ℂ :=
  if h = 0 then (26 / 27 : ℂ)
  else if h = 1 ∨ h = -1 then (224 / 405 : ℂ)
  else if h = 2 ∨ h = -2 then (112 / 405 : ℂ)
  else 0

/-- Exact `ℓ¹` norm `118 / 45` of the A1 §8 degree-2 certificate polynomial. -/
theorem trigL1Norm_a1CertCoeffs :
    trigL1Norm 2 a1CertCoeffs = (118 / 45 : ℝ) := by
  have hset : symFreqs 2 = insert (-2 : ℤ) (insert (-1) (insert 0 (insert 1 {2}))) := by decide
  unfold trigL1Norm
  rw [hset,
      sum_insert (by simp),
      sum_insert (by simp),
      sum_insert (by simp),
      sum_insert (by simp),
      sum_singleton]
  have hn2 : ‖a1CertCoeffs (-2)‖ = (112 / 405 : ℝ) := by dsimp [a1CertCoeffs]; norm_num
  have hn1 : ‖a1CertCoeffs (-1)‖ = (224 / 405 : ℝ) := by dsimp [a1CertCoeffs]; norm_num
  have h0 : ‖a1CertCoeffs 0‖ = (26 / 27 : ℝ) := by dsimp [a1CertCoeffs]; norm_num
  have hp1 : ‖a1CertCoeffs 1‖ = (224 / 405 : ℝ) := by dsimp [a1CertCoeffs]; norm_num
  have hp2 : ‖a1CertCoeffs 2‖ = (112 / 405 : ℝ) := by dsimp [a1CertCoeffs]; norm_num
  rw [hn2, hn1, h0, hp1, hp2]
  norm_num

/-- **A1 §8 small-base integral inflation control**:
At `b = 2 = K`, two consecutive copies of `Q_1` have unit integral
`(26/27)^2 + 2 * (224/405) * (112/405) > (26/27)^2` because rows `(2, -1)` and `(-2, 1)` hit
frequency `0`, whereas for every `b ≥ 3` the unit integral equals `(26/27)^2` identically. -/
theorem a1CertCoeffs_two_copy_integral_contrast :
    (∫ x in (0 : ℝ)..1, trigBlockProd 2 a1CertCoeffs 0 2 2 x) =
      ((26 / 27 : ℝ) ^ 2 + 2 * (224 / 405) * (112 / 405) : ℝ) ∧
    (26 / 27 : ℝ) ^ 2 < ((∫ x in (0 : ℝ)..1, trigBlockProd 2 a1CertCoeffs 0 2 2 x)).re ∧
    (∀ b : ℕ, 3 ≤ b →
      (∫ x in (0 : ℝ)..1, trigBlockProd 2 a1CertCoeffs 0 2 b x) = ((26 / 27 : ℝ) ^ 2 : ℝ)) := by
  have hint2 : (∫ x in (0 : ℝ)..1, trigBlockProd 2 a1CertCoeffs 0 2 2 x) =
      groupedBlockCoeff 2 a1CertCoeffs 0 2 2 0 := by
    simp_rw [trigBlockProd_eq_sum_grouped]
    rw [intervalIntegral_finsetSum_C (blockFreqSupport 0 2 2 2)
        (fun ξ x => groupedBlockCoeff 2 a1CertCoeffs 0 2 2 ξ * phase ((ξ : ℝ) * x))
        (fun ξ _ => continuous_const.mul (continuous_phase_int ξ))]
    simp_rw [intervalIntegral.integral_const_mul, integral_phase_int]
    rw [Finset.sum_eq_single (0 : ℤ)]
    · simp
    · intro ξ _ hne; simp [hne]
    · intro hnot; exact (hnot (zero_mem_blockFreqSupport 0 2 2 2)).elim
  have hzeros : (freqBox 2 2).filter (fun h => shiftedRadixFreq 0 2 2 h = 0) =
      ({![0, 0], ![2, -1], ![-2, 1]} : Finset (Fin 2 → ℤ)) := by
    ext h
    simp only [mem_filter, mem_freqBox_iff, mem_insert, mem_singleton]
    constructor
    · rintro ⟨hbdd, hsum⟩
      simp only [shiftedRadixFreq, Fin.sum_univ_two, Fin.val_zero, add_zero, pow_zero, mul_one,
        Fin.val_one] at hsum
      have h0 := abs_le.mp (hbdd 0)
      have h1 := abs_le.mp (hbdd 1)
      have hcases : (h 0 = 0 ∧ h 1 = 0) ∨ (h 0 = 2 ∧ h 1 = -1) ∨ (h 0 = -2 ∧ h 1 = 1) := by
        omega
      rcases hcases with ⟨e0, e1⟩ | ⟨e0, e1⟩ | ⟨e0, e1⟩
      · left; funext i; fin_cases i <;> simp [e0, e1]
      · right; left; funext i; fin_cases i <;> simp [e0, e1]
      · right; right; funext i; fin_cases i <;> simp [e0, e1]
    · rintro (rfl | rfl | rfl)
      · refine ⟨fun i => by fin_cases i <;> simp, by simp [shiftedRadixFreq, Fin.sum_univ_two]⟩
      · refine ⟨fun i => by fin_cases i <;> simp, by simp [shiftedRadixFreq, Fin.sum_univ_two]⟩
      · refine ⟨fun i => by fin_cases i <;> simp, by simp [shiftedRadixFreq, Fin.sum_univ_two]⟩
  have hval0 : groupedBlockCoeff 2 a1CertCoeffs 0 2 2 0 =
      ((26 / 27 : ℝ) ^ 2 + 2 * (224 / 405) * (112 / 405) : ℝ) := by
    unfold groupedBlockCoeff
    rw [hzeros]
    have hne01 : (![0, 0] : Fin 2 → ℤ) ≠ ![2, -1] := by
      intro e; have := congrFun e 0; norm_num at this
    have hne02 : (![0, 0] : Fin 2 → ℤ) ≠ ![-2, 1] := by
      intro e; have := congrFun e 0; norm_num at this
    have hne12 : (![2, -1] : Fin 2 → ℤ) ≠ ![-2, 1] := by
      intro e; have := congrFun e 0; norm_num at this
    rw [sum_insert (by simp [hne01, hne02]), sum_insert (by simp [hne12]), sum_singleton]
    simp only [blockRowCoeff, Fin.prod_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one,
      Matrix.cons_val_fin_one, a1CertCoeffs]
    push_cast
    norm_num
  rw [hint2, hval0]
  refine ⟨rfl, ?_, ?_⟩
  · rw [Complex.ofReal_re]; norm_num
  · intro b hb
    rw [integral_trigBlockProd_unit (show 2 < b by omega)]
    dsimp [a1CertCoeffs]
    push_cast
    norm_num

/-! ## 3. Measure Fourier Coefficients, Exact Block Integral Bound & Markov Arc-Excess Bound -/

/-- Integer Fourier coefficient `μ̂(h) = ∫ e(-h x) dμ(x)` of a Borel measure `μ` on `ℝ`. -/
noncomputable def fourierCoeff (μ : Measure ℝ) (h : ℤ) : ℂ :=
  ∫ x, phase (-(h : ℝ) * x) ∂μ

private lemma integrable_phase_int_measure (μ : Measure ℝ) [IsFiniteMeasure μ] (ξ : ℤ) :
    Integrable (fun x : ℝ => phase ((ξ : ℝ) * x)) μ :=
  Integrable.of_bound (continuous_phase_int ξ).aestronglyMeasurable 1
    (Eventually.of_forall fun x => (norm_phase ((ξ : ℝ) * x)).le)

theorem integrable_trigBlockProd (μ : Measure ℝ) [IsFiniteMeasure μ]
    (K : ℕ) (c : ℤ → ℂ) (r m b : ℕ) :
    Integrable (trigBlockProd K c r m b) μ := by
  have hcont : Continuous (trigBlockProd K c r m b) := by
    unfold trigBlockProd
    exact continuous_finsetProd_C univ _ fun i _ =>
      (continuous_trigPoly K c).comp (continuous_const.mul continuous_id)
  refine Integrable.of_bound hcont.aestronglyMeasurable ((trigL1Norm K c) ^ m)
    (Eventually.of_forall fun x => ?_)
  rw [trigBlockProd_eq_sum_rows]
  refine (norm_sum_le _ _).trans_eq ?_
  calc
    ∑ h ∈ freqBox m K, ‖blockRowCoeff c h * phase ((shiftedRadixFreq r m b h : ℝ) * x)‖
        = ∑ h ∈ freqBox m K, ‖blockRowCoeff c h‖ := by
      refine sum_congr rfl fun h _ => by rw [norm_mul, norm_phase, mul_one]
    _ = (trigL1Norm K c) ^ m := sum_norm_blockRowCoeff_eq_pow K c m

@[simp] theorem fourierCoeff_zero (μ : Measure ℝ) [IsProbabilityMeasure μ] :
    fourierCoeff μ 0 = 1 := by
  simp [fourierCoeff, phase]

theorem integral_phase_eq_fourierCoeff_neg (μ : Measure ℝ) (ξ : ℤ) :
    (∫ x, phase ((ξ : ℝ) * x) ∂μ) = fourierCoeff μ (-ξ) := by
  unfold fourierCoeff
  congr 1
  funext x
  push_cast
  ring_nf

/-- Exact expansion of `∫ trigBlockProd dμ` against the grouped Fourier coefficients of `Q` and `μ̂`. -/
theorem integral_trigBlockProd_eq (μ : Measure ℝ) [IsFiniteMeasure μ]
    (K : ℕ) (c : ℤ → ℂ) (r m b : ℕ) :
    (∫ x, trigBlockProd K c r m b x ∂μ) =
      ∑ ξ ∈ blockFreqSupport r m K b, groupedBlockCoeff K c r m b ξ * fourierCoeff μ (-ξ) := by
  simp_rw [trigBlockProd_eq_sum_grouped]
  rw [bochnerIntegral_finsetSum_C μ (blockFreqSupport r m K b)
      (fun ξ x => groupedBlockCoeff K c r m b ξ * phase ((ξ : ℝ) * x))
      (fun ξ _ => (integrable_phase_int_measure μ ξ).const_mul _)]
  refine sum_congr rfl fun ξ _ => ?_
  rw [MeasureTheory.integral_const_mul, integral_phase_eq_fourierCoeff_neg]

/-- **Complex block-integral deviation bound** (A1 §4 Lemma 4):
For any Borel probability measure `μ`, `K < b`, `s ≤ r`, and Fourier tail bound `T ≥ 0` on
`|h| ≥ b^s`, `‖∫ ∏_{i < m} Q(b^(r+i) x) dμ(x) - (c 0)^m‖ ≤ (‖Q‖_{ℓ¹}^m - ‖c 0‖^m) * T`. -/
theorem norm_integral_trigBlockProd_sub_const_le (μ : Measure ℝ) [IsProbabilityMeasure μ]
    {s r m K b : ℕ} (hb : K < b) (hsr : s ≤ r) (c : ℤ → ℂ) {T : ℝ} (hT : 0 ≤ T)
    (htail : ∀ h : ℤ, h ≠ 0 → (b : ℤ) ^ s ≤ |h| → ‖fourierCoeff μ h‖ ≤ T) :
    ‖(∫ x, trigBlockProd K c r m b x ∂μ) - (c 0) ^ m‖ ≤
      ((trigL1Norm K c) ^ m - ‖c 0‖ ^ m) * T := by
  rw [integral_trigBlockProd_eq μ K c r m b,
      ← add_sum_erase _ _ (zero_mem_blockFreqSupport r m K b),
      groupedBlockCoeff_zero_eq_pow hb c, neg_zero, fourierCoeff_zero μ, mul_one,
      add_sub_cancel_left]
  calc
    ‖∑ ξ ∈ (blockFreqSupport r m K b).erase 0,
        groupedBlockCoeff K c r m b ξ * fourierCoeff μ (-ξ)‖
        ≤ ∑ ξ ∈ (blockFreqSupport r m K b).erase 0,
            ‖groupedBlockCoeff K c r m b ξ‖ * ‖fourierCoeff μ (-ξ)‖ := by
      refine (norm_sum_le _ _).trans (sum_le_sum fun ξ _ => ?_)
      rw [norm_mul]
    _ ≤ ∑ ξ ∈ (blockFreqSupport r m K b).erase 0,
            ‖groupedBlockCoeff K c r m b ξ‖ * T := by
      refine sum_le_sum fun ξ hξ => ?_
      obtain ⟨hne0, _, _, hge_s⟩ := mem_erase_zero_blockFreqSupport hb hsr hξ
      have hneg_ne : -ξ ≠ 0 := neg_ne_zero.mpr hne0
      have hneg_ge : (b : ℤ) ^ s ≤ |-ξ| := by simpa only [abs_neg] using hge_s
      exact mul_le_mul_of_nonneg_left (htail (-ξ) hneg_ne hneg_ge) (norm_nonneg _)
    _ = (∑ ξ ∈ (blockFreqSupport r m K b).erase 0, ‖groupedBlockCoeff K c r m b ξ‖) * T := by
      rw [← sum_mul]
    _ ≤ ((trigL1Norm K c) ^ m - ‖c 0‖ ^ m) * T :=
      mul_le_mul_of_nonneg_right (sum_norm_nonzero_groupedBlockCoeff_le hb c) hT

/-- Complex norm upper bound `‖∫ ∏_{i < m} Q(b^(r+i) x) dμ‖ ≤ ‖c 0‖^m + ‖Q‖_{ℓ¹}^m * T`. -/
theorem norm_integral_trigBlockProd_le (μ : Measure ℝ) [IsProbabilityMeasure μ]
    {s r m K b : ℕ} (hb : K < b) (hsr : s ≤ r) (c : ℤ → ℂ) {T : ℝ} (hT : 0 ≤ T)
    (htail : ∀ h : ℤ, h ≠ 0 → (b : ℤ) ^ s ≤ |h| → ‖fourierCoeff μ h‖ ≤ T) :
    ‖∫ x, trigBlockProd K c r m b x ∂μ‖ ≤ ‖c 0‖ ^ m + (trigL1Norm K c) ^ m * T := by
  have hdev := norm_integral_trigBlockProd_sub_const_le (m := m) μ hb hsr c hT htail
  have htri : ‖∫ x, trigBlockProd K c r m b x ∂μ‖ ≤
      ‖(c 0) ^ m‖ + ‖(∫ x, trigBlockProd K c r m b x ∂μ) - (c 0) ^ m‖ := by
    have := norm_add_le ((c 0) ^ m) ((∫ x, trigBlockProd K c r m b x ∂μ) - (c 0) ^ m)
    simpa using this
  rw [norm_pow] at htri
  have hsub : ((trigL1Norm K c) ^ m - ‖c 0‖ ^ m) * T ≤ (trigL1Norm K c) ^ m * T :=
    mul_le_mul_of_nonneg_right (sub_le_self _ (pow_nonneg (norm_nonneg _) m)) hT
  linarith

/-- **Real-valued trigonometric polynomial block integral inequality** (A1 §4 Lemma 4):
For any real-valued degree-`≤ K` trigonometric polynomial `Q` (`∀ y, (Q y).im = 0`), `K < b`,
`s ≤ r`, and Fourier tail bound `T ≥ 0` on `|h| ≥ b^s`,
`∫ ∏_{i < m} Re(Q(b^(r+i) x)) dμ(x) ≤ (Re c(0))^m + ‖Q‖_{ℓ¹}^m * T`. -/
theorem integral_real_trigBlockProd_le (μ : Measure ℝ) [IsProbabilityMeasure μ]
    {s r m K b : ℕ} (hb : K < b) (hsr : s ≤ r) {c : ℤ → ℂ}
    (hreal : ∀ y : ℝ, (trigPoly K c y).im = 0)
    {T : ℝ} (hT : 0 ≤ T)
    (htail : ∀ h : ℤ, h ≠ 0 → (b : ℤ) ^ s ≤ |h| → ‖fourierCoeff μ h‖ ≤ T) :
    (∫ x, (∏ i : Fin m, (trigPoly K c ((b : ℝ) ^ (r + i.val) * x)).re) ∂μ) ≤
      ((c 0).re) ^ m + (trigL1Norm K c) ^ m * T := by
  have hprod_eq : ∀ x : ℝ,
      (∏ i : Fin m, (trigPoly K c ((b : ℝ) ^ (r + i.val) * x)).re) =
      (trigBlockProd K c r m b x).re := by
    intro x
    have hcast : (((∏ i : Fin m, (trigPoly K c ((b : ℝ) ^ (r + i.val) * x)).re) : ℝ) : ℂ) =
        trigBlockProd K c r m b x := by
      unfold trigBlockProd
      rw [Complex.ofReal_prod]
      refine prod_congr rfl fun i _ => Complex.ext rfl (by simp [hreal _])
    rw [← hcast, Complex.ofReal_re]
  simp_rw [hprod_eq]
  have hint_re : (∫ x, (trigBlockProd K c r m b x).re ∂μ) =
      (∫ x, trigBlockProd K c r m b x ∂μ).re := by
    simpa using integral_re (integrable_trigBlockProd μ K c r m b)
  rw [hint_re]
  have hc0_im : (c 0).im = 0 := const_im_eq_zero_of_trigPoly_im_zero hreal
  have hc0_pow_re : ((c 0) ^ m).re = ((c 0).re) ^ m := by
    have hc0_eq : c 0 = (((c 0).re : ℝ) : ℂ) := Complex.ext rfl (by simp [hc0_im])
    conv_lhs => rw [hc0_eq, ← Complex.ofReal_pow, Complex.ofReal_re]
  have hdev := norm_integral_trigBlockProd_sub_const_le (m := m) μ hb hsr c hT htail
  have hre_sub : (∫ x, trigBlockProd K c r m b x ∂μ).re - ((c 0).re) ^ m ≤
      ‖(∫ x, trigBlockProd K c r m b x ∂μ) - (c 0) ^ m‖ := by
    rw [← hc0_pow_re, ← Complex.sub_re]
    exact Complex.re_le_norm _
  have hsub : ((trigL1Norm K c) ^ m - ‖c 0‖ ^ m) * T ≤ (trigL1Norm K c) ^ m * T :=
    mul_le_mul_of_nonneg_right (sub_le_self _ (pow_nonneg (norm_nonneg _) m)) hT
  linarith

/-- Number of base-`b` shifts `{b^(r + i) x}` (`0 ≤ i < m`) visiting the circular arc `(s_arc, ℓ_arc)`. -/
noncomputable def blockArcCount (b : ℕ) (x : ℝ) (s_arc ℓ_arc : ℝ) (r m : ℕ) : ℕ :=
  ((range m).filter (fun i => inCircularArc s_arc ℓ_arc (shift b x (r + i)))).card

/-- Block arc-excess event `{x : ℝ | m * q < blockArcCount b x s_arc ℓ_arc r m}` (A1 §4 Lemma 4). -/
def blockExcessEvent (b : ℕ) (s_arc ℓ_arc : ℝ) (r m : ℕ) (q : ℝ) : Set ℝ :=
  {x : ℝ | (m : ℝ) * q < (blockArcCount b x s_arc ℓ_arc r m : ℝ)}

theorem measurableSet_inCircularArc (s_arc ℓ_arc : ℝ) :
    MeasurableSet {y : ℝ | inCircularArc s_arc ℓ_arc y} := by
  unfold inCircularArc
  by_cases h : s_arc + ℓ_arc ≤ 1
  · simp only [ite_eq_left h]
    exact measurableSet_Ico
  · simp only [ite_eq_right h]
    exact measurableSet_Iio.union measurableSet_Ici

theorem measurable_blockArcCount (b : ℕ) (s_arc ℓ_arc : ℝ) (r m : ℕ) :
    Measurable (fun x : ℝ => (blockArcCount b x s_arc ℓ_arc r m : ℝ)) := by
  have hrew : (fun x : ℝ => (blockArcCount b x s_arc ℓ_arc r m : ℝ)) =
      fun x : ℝ => ∑ i ∈ range m,
        Set.indicator {y : ℝ | inCircularArc s_arc ℓ_arc y} (fun _ => (1 : ℝ))
          (shift b x (r + i)) := by
    funext x
    unfold blockArcCount
    rw [Finset.card_filter, Nat.cast_sum]
    refine sum_congr rfl fun i _ => ?_
    by_cases h : inCircularArc s_arc ℓ_arc (shift b x (r + i))
    · simp [Set.indicator_of_mem, h]
    · simp [Set.indicator_of_notMem, h]
  rw [hrew]
  refine Finset.measurable_sum (range m) fun i _ => ?_
  have hshift : Measurable (fun x : ℝ => shift b x (r + i)) := by
    unfold shift
    exact measurable_fract.comp (measurable_const.mul measurable_id)
  exact (measurable_const.indicator (measurableSet_inCircularArc s_arc ℓ_arc)).comp hshift

theorem measurableSet_blockExcessEvent (b : ℕ) (s_arc ℓ_arc : ℝ) (r m : ℕ) (q : ℝ) :
    MeasurableSet (blockExcessEvent b s_arc ℓ_arc r m q) :=
  measurableSet_lt measurable_const (measurable_blockArcCount b s_arc ℓ_arc r m)

/-- **Control (b) — Exponential mean bound and strict positive slack**:
When `0 ≤ c₀ ≤ e^(-ρ)`, `c₀^m ≤ e^(-ρ m)`; when `0 ≤ c₀ < e^(-ρ)` and `1 ≤ m`,
`c₀^m < e^(-ρ m)` with strictly positive slack `e^(-ρ m) - c₀^m > 0`. -/
theorem const_pow_le_exp_neg_mul {c₀ ρ : ℝ} (hc0 : 0 ≤ c₀) (hle : c₀ ≤ Real.exp (-ρ)) (m : ℕ) :
    c₀ ^ m ≤ Real.exp (-ρ * (m : ℝ)) := by
  calc
    c₀ ^ m ≤ (Real.exp (-ρ)) ^ m := pow_le_pow_left₀ hc0 hle m
    _ = Real.exp ((m : ℝ) * (-ρ)) := (Real.exp_nat_mul (-ρ) m).symm
    _ = Real.exp (-ρ * (m : ℝ)) := by ring_nf

theorem const_pow_lt_exp_neg_mul {c₀ ρ : ℝ} (hc0 : 0 ≤ c₀) (hlt : c₀ < Real.exp (-ρ))
    {m : ℕ} (hm : 1 ≤ m) :
    c₀ ^ m < Real.exp (-ρ * (m : ℝ)) ∧ 0 < Real.exp (-ρ * (m : ℝ)) - c₀ ^ m := by
  have hpow : c₀ ^ m < (Real.exp (-ρ)) ^ m :=
    pow_lt_pow_left₀ hlt hc0 (by omega : m ≠ 0)
  have hexp : (Real.exp (-ρ)) ^ m = Real.exp (-ρ * (m : ℝ)) := by
    rw [← Real.exp_nat_mul]; ring_nf
  rw [hexp] at hpow
  exact ⟨hpow, sub_pos.mpr hpow⟩

/-- General Markov probability bound from a continuous nonnegative majorant `g ≥ 1` on `E`. -/
theorem measure_le_integral_of_continuous_majorant (μ : Measure ℝ) [IsFiniteMeasure μ]
    {E : Set ℝ} {g : ℝ → ℝ} (hcont : Continuous g) (hnn : ∀ x : ℝ, 0 ≤ g x)
    (hE : ∀ x ∈ E, 1 ≤ g x) (hg_int : Integrable g μ) :
    (μ E).toReal ≤ ∫ x, g x ∂μ ∧ μ E ≤ ENNReal.ofReal (∫ x, g x ∂μ) := by
  let S : Set ℝ := {x : ℝ | 1 ≤ g x}
  have hS_meas : MeasurableSet S := (isClosed_le continuous_const hcont).measurableSet
  have hES : E ⊆ S := fun x hx => hE x hx
  have hind_int : Integrable (S.indicator fun _ => (1 : ℝ)) μ :=
    (integrable_const (1 : ℝ)).indicator hS_meas
  have hind_le : ∀ x : ℝ, S.indicator (fun _ => (1 : ℝ)) x ≤ g x := by
    intro x
    by_cases hx : x ∈ S
    · rw [Set.indicator_of_mem hx]; exact hx
    · rw [Set.indicator_of_notMem hx]; exact hnn x
  have hint_le : (μ S).toReal ≤ ∫ x, g x ∂μ := by
    have h1 := integral_mono hind_int hg_int hind_le
    rw [integral_indicator_const (1 : ℝ) hS_meas, smul_eq_mul, mul_one] at h1
    simpa [Measure.real] using h1
  have htoReal : (μ E).toReal ≤ ∫ x, g x ∂μ :=
    (ENNReal.toReal_mono (measure_ne_top μ S) (measure_mono hES)).trans hint_le
  refine ⟨htoReal, ?_⟩
  rw [← ENNReal.ofReal_toReal (measure_ne_top μ E)]
  exact ENNReal.ofReal_le_ofReal htoReal

/-- **A1 Lemma 4 — Single-Block Arc-Excess Measure Bound**:
If `K < b`, `s ≤ r`, `μ` has Fourier tail `≤ T` (`T ≥ 0`) on `|h| ≥ b^s`, and `Q = trigPoly K c`
is a real-valued nonnegative trigonometric majorant satisfying
`Q(y) ≥ exp(t * (1_J(y) - q))` (`t ≥ 0`) on `[0, 1)` with `Re(c 0) ≤ e^(-ρ)` and
`‖Q‖_{ℓ¹} ≤ C`, then `μ(blockExcessEvent b s_arc ℓ_arc r m q) ≤ e^(-ρ m) + C^m * T`. -/
theorem measure_blockExcessEvent_le (μ : Measure ℝ) [IsProbabilityMeasure μ]
    {s r m K b : ℕ} (hb : K < b) (hsr : s ≤ r)
    {c : ℤ → ℂ} {s_arc ℓ_arc q t ρ C T : ℝ}
    (hreal : ∀ y : ℝ, (trigPoly K c y).im = 0)
    (hnn : ∀ y : ℝ, 0 ≤ (trigPoly K c y).re)
    (ht : 0 ≤ t)
    (hmaj : ∀ y ∈ Set.Ico (0 : ℝ) 1,
      Real.exp (t * ((if inCircularArc s_arc ℓ_arc y then (1 : ℝ) else 0) - q)) ≤
        (trigPoly K c y).re)
    (hc0 : (c 0).re ≤ Real.exp (-ρ))
    (hC : trigL1Norm K c ≤ C)
    (hT : 0 ≤ T)
    (htail : ∀ h : ℤ, h ≠ 0 → (b : ℤ) ^ s ≤ |h| → ‖fourierCoeff μ h‖ ≤ T) :
    (μ (blockExcessEvent b s_arc ℓ_arc r m q)).toReal ≤ Real.exp (-ρ * (m : ℝ)) + C ^ m * T ∧
    μ (blockExcessEvent b s_arc ℓ_arc r m q) ≤
      ENNReal.ofReal (Real.exp (-ρ * (m : ℝ)) + C ^ m * T) := by
  let g : ℝ → ℝ := fun x => ∏ i : Fin m, (trigPoly K c ((b : ℝ) ^ (r + i.val) * x)).re
  have hg_cont : Continuous g :=
    continuous_finsetProd_R univ _ fun i _ =>
      Complex.continuous_re.comp
        ((continuous_trigPoly K c).comp (continuous_const.mul continuous_id))
  have hg_nn : ∀ x : ℝ, 0 ≤ g x := fun x =>
    Finset.prod_nonneg fun i _ => hnn _
  have hg_int : Integrable g μ := by
    have hprod_eq : g = fun x => (trigBlockProd K c r m b x).re := by
      funext x
      have hcast : ((g x : ℝ) : ℂ) = trigBlockProd K c r m b x := by
        dsimp [g]; unfold trigBlockProd
        rw [Complex.ofReal_prod]
        exact prod_congr rfl fun i _ => Complex.ext rfl (by simp [hreal _])
      rw [← hcast, Complex.ofReal_re]
    rw [hprod_eq]
    exact (integrable_trigBlockProd μ K c r m b).re
  have hg_on_E : ∀ x ∈ blockExcessEvent b s_arc ℓ_arc r m q, 1 ≤ g x := by
    intro x hx
    change (m : ℝ) * q < (blockArcCount b x s_arc ℓ_arc r m : ℝ) at hx
    have hshift_eq : g x = ∏ i ∈ range m, (trigPoly K c (shift b x (r + i))).re := by
      dsimp [g]
      rw [← Fin.prod_univ_eq_prod_range (fun i => (trigPoly K c (shift b x (r + i))).re) m]
      refine prod_congr rfl fun i _ => ?_
      rw [trigPoly_shift_eq]
    rw [hshift_eq]
    have hprod_ge :
        (∏ i ∈ range m,
          Real.exp (t * ((if inCircularArc s_arc ℓ_arc (shift b x (r + i))
            then (1 : ℝ) else 0) - q))) ≤
        ∏ i ∈ range m, (trigPoly K c (shift b x (r + i))).re := by
      gcongr with i _
      exact hmaj (shift b x (r + i)) ⟨Int.fract_nonneg _, Int.fract_lt_one _⟩
    rw [← Real.exp_sum] at hprod_ge
    have hsum_ind :
        (∑ i ∈ range m,
          t * ((if inCircularArc s_arc ℓ_arc (shift b x (r + i)) then (1 : ℝ) else 0) - q)) =
        t * ((blockArcCount b x s_arc ℓ_arc r m : ℝ) - (m : ℝ) * q) := by
      rw [← mul_sum, sum_sub_distrib, sum_const, card_range, nsmul_eq_mul]
      congr 2
      unfold blockArcCount
      rw [Finset.card_filter, Nat.cast_sum]
      refine sum_congr rfl fun i _ => by split_ifs <;> simp
    rw [hsum_ind] at hprod_ge
    have hexp_ge1 : (1 : ℝ) ≤
        Real.exp (t * ((blockArcCount b x s_arc ℓ_arc r m : ℝ) - (m : ℝ) * q)) := by
      rw [Real.one_le_exp_iff]
      exact mul_nonneg ht (sub_nonneg.mpr hx.le)
    exact hexp_ge1.trans hprod_ge
  obtain ⟨htoReal, hENN⟩ :=
    measure_le_integral_of_continuous_majorant μ hg_cont hg_nn hg_on_E hg_int
  have hc0_nn : 0 ≤ (c 0).re := by
    rw [const_re_eq_integral_re hreal]
    exact intervalIntegral.integral_nonneg zero_le_one fun y _ => hnn y
  have hint_ub := integral_real_trigBlockProd_le (m := m) μ hb hsr hreal hT htail
  have hpow_c0 : ((c 0).re) ^ m ≤ Real.exp (-ρ * (m : ℝ)) :=
    const_pow_le_exp_neg_mul hc0_nn hc0 m
  have hpow_C : (trigL1Norm K c) ^ m * T ≤ C ^ m * T :=
    mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (trigL1Norm_nonneg K c) hC m) hT
  have hfinal : (∫ x, g x ∂μ) ≤ Real.exp (-ρ * (m : ℝ)) + C ^ m * T := by
    dsimp [g]
    linarith
  exact ⟨htoReal.trans hfinal, hENN.trans (ENNReal.ofReal_le_ofReal hfinal)⟩

/-! ## 4. Prefix-Cut Discrepancy Shift, Outward Rounding (Lemma 2), KL Rate `I` & Majorants (Lemma 3) -/

/-- Exact prefix-removal count identity: splitting `0, ..., N - 1` at `s ≤ N` decomposes visits
into prefix visits (`< s`, at most `s`) plus shifted retained visits (`s + i`, `0 ≤ i < N - s`). -/
theorem card_filter_range_split_prefix (P : ℕ → Prop) [DecidablePred P] {s N : ℕ} (hs : s ≤ N) :
    ((range N).filter P).card =
      ((range s).filter P).card + ((range (N - s)).filter (fun i => P (s + i))).card ∧
    ((range (N - s)).filter (fun i => P (s + i))).card ≤ ((range N).filter P).card ∧
    ((range N).filter P).card ≤ ((range (N - s)).filter (fun i => P (s + i))).card + s := by
  have hsplit : ((range N).filter P).card =
      ((range s).filter P).card + ((range (N - s)).filter (fun i => P (s + i))).card := by
    have hsum := Finset.sum_range_add (fun n => if P n then (1 : ℕ) else 0) s (N - s)
    rw [show s + (N - s) = N by omega] at hsum
    simpa only [Finset.card_filter] using hsum
  have hpref : ((range s).filter P).card ≤ s :=
    (Finset.card_filter_le _ _).trans_eq (Finset.card_range s)
  exact ⟨hsplit, by omega, by omega⟩

/-- **Control (c) — Sharp prefix-removal empirical frequency shift** (factor `1`, no factor of `2`):
For `s < N`, discarding the first `s` terms changes any `[a, c)` visit frequency by at most `s / N`. -/
theorem abs_frequency_sub_shifted_le (u : ℕ → ℝ) (a c : ℝ) {s N : ℕ} (hs : s < N) :
    |frequency u a c N - frequency (fun i => u (s + i)) a c (N - s)| ≤ (s : ℝ) / (N : ℝ) := by
  classical
  let P : ℕ → Prop := fun n => a ≤ u n ∧ u n < c
  obtain ⟨hsplit, _, _⟩ := card_filter_range_split_prefix P hs.le
  let A₀ : ℝ := (((range s).filter P).card : ℝ)
  let B : ℝ := (((range (N - s)).filter (fun i => P (s + i))).card : ℝ)
  have hA₀_nn : 0 ≤ A₀ := Nat.cast_nonneg _
  have hA₀_le : A₀ ≤ (s : ℝ) := by
    have hc : ((range s).filter P).card ≤ s :=
      (Finset.card_filter_le (range s) P).trans_eq (Finset.card_range s)
    exact Nat.cast_le.mpr hc
  have hB_nn : 0 ≤ B := Nat.cast_nonneg _
  have hB_le : B ≤ (N : ℝ) - (s : ℝ) := by
    have hc : ((range (N - s)).filter (fun i => P (s + i))).card ≤ N - s :=
      (Finset.card_filter_le (range (N - s)) _).trans_eq (Finset.card_range (N - s))
    have hcR : B ≤ ((N - s : ℕ) : ℝ) := Nat.cast_le.mpr hc
    rwa [Nat.cast_sub hs.le] at hcR
  have hN_pos : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
  have hM_pos : (0 : ℝ) < (N : ℝ) - (s : ℝ) := by
    rw [← Nat.cast_sub hs.le]
    exact_mod_cast (show 0 < N - s by omega)
  have hfreq_N : frequency u a c N = (A₀ + B) / (N : ℝ) := by
    unfold frequency
    change (((range N).filter P).card : ℝ) / (N : ℝ) = _
    rw [hsplit, Nat.cast_add]
  have hfreq_M : frequency (fun i => u (s + i)) a c (N - s) = B / ((N : ℝ) - (s : ℝ)) := by
    unfold frequency
    rw [Nat.cast_sub hs.le]
  rw [hfreq_N, hfreq_M]
  have hdiff : (A₀ + B) / (N : ℝ) - B / ((N : ℝ) - (s : ℝ)) =
      (((N : ℝ) - (s : ℝ)) * A₀ - (s : ℝ) * B) / ((N : ℝ) * ((N : ℝ) - (s : ℝ))) := by
    field_simp [hN_pos.ne', hM_pos.ne']
    ring
  have habs_num : |((N : ℝ) - (s : ℝ)) * A₀ - (s : ℝ) * B| ≤ (s : ℝ) * ((N : ℝ) - (s : ℝ)) :=
    abs_le.mpr ⟨by nlinarith, by nlinarith⟩
  rw [hdiff, abs_div, abs_of_pos (mul_pos hN_pos hM_pos)]
  calc
    |((N : ℝ) - (s : ℝ)) * A₀ - (s : ℝ) * B| / ((N : ℝ) * ((N : ℝ) - (s : ℝ)))
        ≤ ((s : ℝ) * ((N : ℝ) - (s : ℝ))) / ((N : ℝ) * ((N : ℝ) - (s : ℝ))) :=
      div_le_div_of_nonneg_right habs_num (mul_pos hN_pos hM_pos).le
    _ = (s : ℝ) / (N : ℝ) := by field_simp [hN_pos.ne', hM_pos.ne']

/-- Sharp prefix-removal `seqDiscrepancy` shift: `|D_N(u) - D_{N-s}(u(s + ·))| ≤ s / N`. -/
theorem abs_seqDiscrepancy_sub_shifted_le (u : ℕ → ℝ) {s N : ℕ} (hs : s < N) :
    |seqDiscrepancy u N - seqDiscrepancy (fun i => u (s + i)) (N - s)| ≤ (s : ℝ) / (N : ℝ) := by
  have h1 : seqDiscrepancy u N ≤
      seqDiscrepancy (fun i => u (s + i)) (N - s) + (s : ℝ) / (N : ℝ) := by
    refine seqDiscrepancy_le_of_forall fun a c ha hac hc => ?_
    have hsh := abs_frequency_sub_shifted_le u a c hs
    have hint := interval_le_seqDiscrepancy (fun i => u (s + i)) (N - s) ha hac.le hc
    have htri := abs_add_le
      (frequency u a c N - frequency (fun i => u (s + i)) a c (N - s))
      (frequency (fun i => u (s + i)) a c (N - s) - (c - a))
    rw [sub_add_sub_cancel] at htri
    linarith
  have h2 : seqDiscrepancy (fun i => u (s + i)) (N - s) ≤
      seqDiscrepancy u N + (s : ℝ) / (N : ℝ) := by
    refine seqDiscrepancy_le_of_forall fun a c ha hac hc => ?_
    have hsh := abs_frequency_sub_shifted_le u a c hs
    rw [abs_sub_comm] at hsh
    have hint := interval_le_seqDiscrepancy u N ha hac.le hc
    have htri := abs_add_le
      (frequency (fun i => u (s + i)) a c (N - s) - frequency u a c N)
      (frequency u a c N - (c - a))
    rw [sub_add_sub_cancel] at htri
    linarith
  exact abs_le.mpr ⟨by linarith, by linarith⟩

theorem shift_add_eq_shift_pow_mul (b : ℕ) (x : ℝ) (s i : ℕ) :
    shift b x (s + i) = shift b ((b : ℝ) ^ s * x) i := by
  unfold shift
  rw [pow_add]
  ring_nf

/-- Sharp prefix-removal `radixDiscrepancy` shift: `|D_N(x; b) - D_{N-s}(b^s x; b)| ≤ s / N`. -/
theorem abs_radixDiscrepancy_sub_shifted_le (b : ℕ) (x : ℝ) {s N : ℕ} (hs : s < N) :
    |radixDiscrepancy b x N - radixDiscrepancy b ((b : ℝ) ^ s * x) (N - s)| ≤
      (s : ℝ) / (N : ℝ) := by
  rw [radixDiscrepancy_eq_seqDiscrepancy, radixDiscrepancy_eq_seqDiscrepancy]
  have hfun : (fun i => shift b x (s + i)) = shift b ((b : ℝ) ^ s * x) :=
    funext fun i => shift_add_eq_shift_pow_mul b x s i
  rw [← hfun]
  exact abs_seqDiscrepancy_sub_shifted_le (shift b x) hs

/-- Sharp prefix-removal `starDiscrepancy` shift: `|D_N^\star(x; b) - D_{N-s}^\star(b^s x; b)| ≤ s / N`. -/
theorem abs_starDiscrepancy_sub_shifted_le (b : ℕ) (x : ℝ) {s N : ℕ} (hs : s < N) :
    |starDiscrepancy b x N - starDiscrepancy b ((b : ℝ) ^ s * x) (N - s)| ≤
      (s : ℝ) / (N : ℝ) := by
  have hfun : (fun i => shift b x (s + i)) = shift b ((b : ℝ) ^ s * x) :=
    funext fun i => shift_add_eq_shift_pow_mul b x s i
  have h1 : starDiscrepancy b x N ≤
      starDiscrepancy b ((b : ℝ) ^ s * x) (N - s) + (s : ℝ) / (N : ℝ) := by
    refine starDiscrepancy_le_of_forall fun c hc0 hc1 => ?_
    have hsh := abs_frequency_sub_shifted_le (shift b x) 0 c hs
    rw [hfun] at hsh
    have hint := anchored_le_starDiscrepancy b ((b : ℝ) ^ s * x) (N - s) hc0 hc1
    have htri := abs_add_le
      (frequency (shift b x) 0 c N - frequency (shift b ((b : ℝ) ^ s * x)) 0 c (N - s))
      (frequency (shift b ((b : ℝ) ^ s * x)) 0 c (N - s) - c)
    rw [sub_add_sub_cancel] at htri
    linarith
  have h2 : starDiscrepancy b ((b : ℝ) ^ s * x) (N - s) ≤
      starDiscrepancy b x N + (s : ℝ) / (N : ℝ) := by
    refine starDiscrepancy_le_of_forall fun c hc0 hc1 => ?_
    have hsh := abs_frequency_sub_shifted_le (shift b x) 0 c hs
    rw [hfun, abs_sub_comm] at hsh
    have hint := anchored_le_starDiscrepancy b x N hc0 hc1
    have htri := abs_add_le
      (frequency (shift b ((b : ℝ) ^ s * x)) 0 c (N - s) - frequency (shift b x) 0 c N)
      (frequency (shift b x) 0 c N - c)
    rw [sub_add_sub_cancel] at htri
    linarith
  exact abs_le.mpr ⟨by linarith, by linarith⟩

/-- **A1 Lemma 2 — Outward `1/g`-grid rounding and prefix-cut retained excess**:
If `1 ≤ g`, `s < N`, `0 < d`, `0 ≤ δ`, `(s : ℝ) ≤ δ * N`, `2 / g < ε - δ - d`, and
`ε < radixDiscrepancy b x N`, then there exists an active grid arc `((i / g), (k / g))`
with `i < g`, `1 ≤ k < g`, and `0 < k / g < 1 - d` that has strict excess `> d` on **both** the
full `N`-sample orbit and the retained `(N - s)`-sample suffix (`x ∈ blockExcessEvent`). -/
theorem exists_retained_gridArc_of_radixDiscrepancy_gt {b g s N : ℕ} {x ε d δ : ℝ}
    (hg : 1 ≤ g) (hs : s < N) (hd : 0 < d) (hδ : 0 ≤ δ)
    (hs_le : (s : ℝ) ≤ δ * (N : ℝ)) (hgrid_gap : 2 / (g : ℝ) < ε - δ - d)
    (hfail : ε < radixDiscrepancy b x N) :
    ∃ i < g, ∃ k < g,
      1 ≤ k ∧
      ((k : ℝ) / (g : ℝ)) + d < 1 ∧
      (N : ℝ) * (((k : ℝ) / (g : ℝ)) + d) <
        (blockArcCount b x ((i : ℝ) / (g : ℝ)) ((k : ℝ) / (g : ℝ)) 0 N : ℝ) ∧
      x ∈ blockExcessEvent b ((i : ℝ) / (g : ℝ)) ((k : ℝ) / (g : ℝ)) s (N - s)
            (((k : ℝ) / (g : ℝ)) + d) := by
  have hN1 : 1 ≤ N := by omega
  have hN_pos : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
  have hg_pos : (0 : ℝ) < (g : ℝ) := by exact_mod_cast (show 0 < g by omega)
  have hgrid_le := seqDiscrepancy_le_gridArcMaxExcess_add (u := shift b x) hg hN1
    fun _ _ => ⟨Int.fract_nonneg _, Int.fract_lt_one _⟩
  rw [← radixDiscrepancy_eq_seqDiscrepancy] at hgrid_le
  have hmax_gt : d + δ < gridArcMaxExcess (shift b x) g N := by linarith
  have hnot_le : ¬ gridArcMaxExcess (shift b x) g N ≤ d + δ := not_le.mpr hmax_gt
  unfold gridArcMaxExcess at hnot_le
  rw [Finset.fold_max_le] at hnot_le
  push Not at hnot_le
  have h0_le : (0 : ℝ) ≤ d + δ := by linarith
  obtain ⟨⟨i, k⟩, hmem, hex_gt⟩ := hnot_le h0_le
  obtain ⟨hi_mem, hk_mem⟩ := mem_product.mp hmem
  have hi : i < g := mem_range.mp hi_mem
  have hk : k < g := mem_range.mp hk_mem
  let a : ℝ := (i : ℝ) / (g : ℝ)
  let p : ℝ := (k : ℝ) / (g : ℝ)
  change d + δ < arcExcess (shift b x) a p N at hex_gt
  have hk1 : 1 ≤ k := by
    by_contra hk0
    have hkeq : k = 0 := by omega
    have ha_lt1 : a < 1 := (div_lt_one hg_pos).mpr (by exact_mod_cast hi)
    have hp0 : p = 0 := by simp [p, hkeq]
    rw [hp0, arcExcess_zero_length (shift b x) ha_lt1 N] at hex_gt
    linarith
  have hcount_full_eq : arcFrequency (shift b x) a p N =
      (blockArcCount b x a p 0 N : ℝ) / (N : ℝ) := by
    unfold arcFrequency blockArcCount
    simp only [zero_add]
  have hfull_le_N : (blockArcCount b x a p 0 N : ℝ) ≤ (N : ℝ) := by
    unfold blockArcCount
    exact_mod_cast ((Finset.card_filter_le (range N) _).trans_eq (Finset.card_range N))
  have hfreq_le1 : arcFrequency (shift b x) a p N ≤ 1 := by
    rw [hcount_full_eq, div_le_one hN_pos]
    exact hfull_le_N
  have hpd_lt1 : p + d < 1 := by
    unfold arcExcess at hex_gt
    linarith
  have hfull_gt_δ : (N : ℝ) * (p + d + δ) < (blockArcCount b x a p 0 N : ℝ) := by
    unfold arcExcess at hex_gt
    rw [hcount_full_eq] at hex_gt
    have := (lt_div_iff₀ hN_pos).mp (show p + d + δ < (blockArcCount b x a p 0 N : ℝ) / (N : ℝ)
      by linarith)
    linarith
  have hfull_gt : (N : ℝ) * (p + d) < (blockArcCount b x a p 0 N : ℝ) := by
    nlinarith
  obtain ⟨_, _, hsplit_ub⟩ := card_filter_range_split_prefix
    (fun n => inCircularArc a p (shift b x n)) hs.le
  have hret_ge : (blockArcCount b x a p 0 N : ℝ) - (s : ℝ) ≤
      (blockArcCount b x a p s (N - s) : ℝ) := by
    unfold blockArcCount
    simp only [zero_add]
    have hcast : (((range N).filter (fun n => inCircularArc a p (shift b x n))).card : ℝ) ≤
        (((range (N - s)).filter (fun j => inCircularArc a p (shift b x (s + j)))).card : ℝ) +
          (s : ℝ) := by exact_mod_cast hsplit_ub
    linarith
  have hpd_pos : 0 < p + d := by
    have hp_nn : 0 ≤ p := by dsimp [p]; positivity
    linarith
  have hM_le_N : ((N - s : ℕ) : ℝ) ≤ (N : ℝ) := by exact_mod_cast Nat.sub_le N s
  have hret_gt : ((N - s : ℕ) : ℝ) * (p + d) < (blockArcCount b x a p s (N - s) : ℝ) := by
    have h1 : ((N - s : ℕ) : ℝ) * (p + d) ≤ (N : ℝ) * (p + d) :=
      mul_le_mul_of_nonneg_right hM_le_N hpd_pos.le
    linarith
  exact ⟨i, hi, k, hk, hk1, hpd_lt1, hfull_gt, hret_gt⟩

/-! ### Bernoulli Relative Entropy `D_KL(q ‖ p)`, Rate `I(r)`, Convexity, Continuity & Majorants -/

/-- Binary Bernoulli relative entropy `D_KL(q ‖ p) = q log(q/p) + (1 - q) log((1 - q)/(1 - p))`. -/
noncomputable def bernoulliKL (q p : ℝ) : ℝ :=
  q * Real.log (q / p) + (1 - q) * Real.log ((1 - q) / (1 - p))

/-- Bernoulli large-deviation rate `I(r) = inf_{0 < p < 1 - r} D_KL(p + r ‖ p)` for `0 < r < 1`. -/
noncomputable def bernoulliRateI (r : ℝ) : ℝ :=
  sInf {v : ℝ | ∃ p : ℝ, 0 < p ∧ p < 1 - r ∧ v = bernoulliKL (p + r) p}

/-- **A1 Lemma 3 — Exact Bernoulli exponential-tilt algebraic identity**:
For `0 < p < q < 1`, setting `t = log((q(1 - p)) / (p(1 - q))) > 0`, `a = e^(-t q)`, and
`w = a(e^t - 1) > 0` yields `a + w u = exp(t(u - q))` for `u ∈ {0, 1}` and
`a + w p = exp(-D_KL(q ‖ p))`. -/
theorem bernoulli_tilt_mean_eq_exp_neg_kl {p q : ℝ}
    (hp0 : 0 < p) (hpq : p < q) (hq1 : q < 1) :
    let t := Real.log ((q * (1 - p)) / (p * (1 - q)))
    let a := Real.exp (-t * q)
    let w := a * (Real.exp t - 1)
    0 < t ∧ 0 < w ∧
    a + w * 0 = Real.exp (t * (0 - q)) ∧
    a + w * 1 = Real.exp (t * (1 - q)) ∧
    a + w * p = Real.exp (-bernoulliKL q p) := by
  have hq0 : 0 < q := hp0.trans hpq
  have hp1 : p < 1 := hpq.trans hq1
  have h1p : 0 < 1 - p := sub_pos.mpr hp1
  have h1q : 0 < 1 - q := sub_pos.mpr hq1
  dsimp only
  set ratio : ℝ := (q * (1 - p)) / (p * (1 - q))
  have hratio_gt1 : 1 < ratio := by
    dsimp [ratio]
    rw [one_lt_div (mul_pos hp0 h1q)]
    nlinarith
  have hratio_pos : 0 < ratio := zero_lt_one.trans hratio_gt1
  set t : ℝ := Real.log ratio
  have ht_pos : 0 < t := Real.log_pos hratio_gt1
  have hexp_t : Real.exp t = ratio := Real.exp_log hratio_pos
  have hw_pos : 0 < Real.exp (-t * q) * (Real.exp t - 1) :=
    mul_pos (Real.exp_pos _) (sub_pos.mpr (by rw [hexp_t]; exact hratio_gt1))
  have hu0 : Real.exp (-t * q) + Real.exp (-t * q) * (Real.exp t - 1) * 0 =
      Real.exp (t * (0 - q)) := by
    ring_nf
  have hu1 : Real.exp (-t * q) + Real.exp (-t * q) * (Real.exp t - 1) * 1 =
      Real.exp (t * (1 - q)) := by
    have hmul : Real.exp (-t * q) * Real.exp t = Real.exp (t * (1 - q)) := by
      rw [← Real.exp_add]; congr 1; ring
    linarith
  have hmean : Real.exp (-t * q) + Real.exp (-t * q) * (Real.exp t - 1) * p =
      Real.exp (-bernoulliKL q p) := by
    have hfactor : Real.exp (-t * q) + Real.exp (-t * q) * (Real.exp t - 1) * p =
        Real.exp (-t * q) * (1 + (ratio - 1) * p) := by
      rw [hexp_t]; ring
    have hlin : 1 + (ratio - 1) * p = (1 - p) / (1 - q) := by
      dsimp [ratio]
      field_simp [hp0.ne', h1q.ne']
      ring
    rw [hfactor, hlin]
    have h1pq_pos : 0 < (1 - p) / (1 - q) := div_pos h1p h1q
    rw [← Real.exp_log h1pq_pos, ← Real.exp_add]
    congr 1
    unfold bernoulliKL
    dsimp [t, ratio]
    rw [Real.log_div (mul_pos hq0 h1p).ne' (mul_pos hp0 h1q).ne',
        Real.log_mul hq0.ne' h1p.ne', Real.log_mul hp0.ne' h1q.ne',
        Real.log_div hq0.ne' hp0.ne', Real.log_div h1q.ne' h1p.ne',
        Real.log_div h1p.ne' h1q.ne']
    ring
  exact ⟨ht_pos, hw_pos, hu0, hu1, hmean⟩

private lemma hasDerivAt_mul_log_pos {x : ℝ} (hx : 0 < x) :
    HasDerivAt (fun y : ℝ => y * Real.log y) (Real.log x + 1) x := by
  have h := (hasDerivAt_id x).mul (Real.hasDerivAt_log hx.ne')
  convert h using 1
  · funext y; rfl
  · simp only [id_eq]
    field_simp [hx.ne']

private lemma hasDerivAt_one_sub (x : ℝ) :
    HasDerivAt (fun y : ℝ => 1 - y) (-1) x := by
  simpa using (hasDerivAt_id x).const_sub (1 : ℝ)

/-- **Pinsker's inequality for Bernoulli relative entropy** (A1 §1):
`2 * (q - p)^2 ≤ bernoulliKL q p` for all `p, q ∈ (0, 1)`. -/
theorem two_mul_sq_le_bernoulliKL {q p : ℝ}
    (hq0 : 0 < q) (hq1 : q < 1) (hp0 : 0 < p) (hp1 : p < 1) :
    2 * (q - p) ^ 2 ≤ bernoulliKL q p := by
  have h1p : 0 < 1 - p := sub_pos.mpr hp1
  let f : ℝ → ℝ := fun x =>
    (x * Real.log x - x * Real.log p) +
    ((1 - x) * Real.log (1 - x) - (1 - x) * Real.log (1 - p)) -
    2 * (x - p) ^ 2
  let f' : ℝ → ℝ := fun x =>
    Real.log x - Real.log p - Real.log (1 - x) + Real.log (1 - p) - 4 * (x - p)
  have hf_eq_kl : ∀ x : ℝ, 0 < x → x < 1 → f x = bernoulliKL x p - 2 * (x - p) ^ 2 := by
    intro x hx0 hx1
    have h1x : 0 < 1 - x := sub_pos.mpr hx1
    dsimp [f]
    unfold bernoulliKL
    rw [Real.log_div hx0.ne' hp0.ne', Real.log_div h1x.ne' h1p.ne']
    ring
  have hfp : f p = 0 := by dsimp [f]; ring
  have hf'p : f' p = 0 := by dsimp [f']; ring
  have hderiv_f : ∀ x ∈ Set.Ioo (0 : ℝ) 1, HasDerivAt f (f' x) x := by
    intro x ⟨hx0, hx1⟩
    have h1x : 0 < 1 - x := sub_pos.mpr hx1
    have hd1 : HasDerivAt (fun y : ℝ => y * Real.log y - y * Real.log p)
        (Real.log x + 1 - Real.log p) x := by
      have ha := hasDerivAt_mul_log_pos hx0
      have hb : HasDerivAt (fun y : ℝ => y * Real.log p) (Real.log p) x := by
        simpa using (hasDerivAt_id x).mul_const (Real.log p)
      exact ha.sub hb
    have hsub := hasDerivAt_one_sub x
    have hd2a : HasDerivAt (fun y : ℝ => (1 - y) * Real.log (1 - y))
        ((Real.log (1 - x) + 1) * (-1)) x :=
      (hasDerivAt_mul_log_pos h1x).comp x hsub
    have hd2b : HasDerivAt (fun y : ℝ => (1 - y) * Real.log (1 - p))
        ((-1) * Real.log (1 - p)) x :=
      hsub.mul_const (Real.log (1 - p))
    have hd3 : HasDerivAt (fun y : ℝ => 2 * (y - p) ^ 2) (4 * (x - p)) x := by
      have hlin : HasDerivAt (fun y : ℝ => y - p) 1 x := (hasDerivAt_id x).sub_const p
      have hsq : HasDerivAt (fun y : ℝ => (y - p) * (y - p)) (1 * (x - p) + (x - p) * 1) x :=
        hlin.mul hlin
      have hmul := hsq.const_mul 2
      convert hmul using 1
      · funext y; ring
      · ring
    have htot := (hd1.add (hd2a.sub hd2b)).sub hd3
    convert htot using 1
    dsimp [f']
    ring
  have hderiv_f' : ∀ x ∈ Set.Ioo (0 : ℝ) 1,
      HasDerivAt f' (x⁻¹ + (1 - x)⁻¹ - 4) x ∧ 0 ≤ x⁻¹ + (1 - x)⁻¹ - 4 := by
    intro x ⟨hx0, hx1⟩
    have h1x : 0 < 1 - x := sub_pos.mpr hx1
    have hd_log1 : HasDerivAt Real.log x⁻¹ x := Real.hasDerivAt_log hx0.ne'
    have hsub := hasDerivAt_one_sub x
    have hd_log2 : HasDerivAt (fun y : ℝ => Real.log (1 - y)) ((1 - x)⁻¹ * (-1)) x :=
      (Real.hasDerivAt_log h1x.ne').comp x hsub
    have hd_lin : HasDerivAt (fun y : ℝ => 4 * (y - p)) 4 x := by
      have h1 : HasDerivAt (fun y : ℝ => y - p) 1 x := (hasDerivAt_id x).sub_const p
      simpa using h1.const_mul 4
    have htot := (((hd_log1.sub_const (Real.log p)).sub hd_log2).add_const (Real.log (1 - p))).sub hd_lin
    refine ⟨?_, ?_⟩
    · convert htot using 1; ring
    · have hident : x⁻¹ + (1 - x)⁻¹ - 4 = (1 - 2 * x) ^ 2 / (x * (1 - x)) := by
        field_simp [hx0.ne', h1x.ne']
        ring
      rw [hident]
      exact div_nonneg (sq_nonneg _) (mul_pos hx0 h1x).le
  have hf'_mono : MonotoneOn f' (Set.Ioo 0 1) := by
    refine monotoneOn_of_deriv_nonneg (convex_Ioo 0 1) ?_ ?_ ?_
    · exact fun x hx => (hderiv_f' x hx).1.continuousAt.continuousWithinAt
    · rw [interior_Ioo]
      exact fun x hx => (hderiv_f' x hx).1.differentiableAt.differentiableWithinAt
    · rw [interior_Ioo]
      intro x hx
      rw [(hderiv_f' x hx).1.deriv]
      exact (hderiv_f' x hx).2
  have hf_ge0 : 0 ≤ f q := by
    rcases le_or_gt p q with hpq | hqp
    · have hsub : Set.Icc p q ⊆ Set.Ioo (0 : ℝ) 1 :=
        fun x ⟨h1, h2⟩ => ⟨lt_of_lt_of_le hp0 h1, lt_of_le_of_lt h2 hq1⟩
      have hmono : MonotoneOn f (Set.Icc p q) := by
        refine monotoneOn_of_deriv_nonneg (convex_Icc p q) ?_ ?_ ?_
        · exact fun x hx => (hderiv_f x (hsub hx)).continuousAt.continuousWithinAt
        · exact fun x hx =>
            (hderiv_f x (hsub (interior_subset hx))).differentiableAt.differentiableWithinAt
        · intro x hx
          have hx_ioo := hsub (interior_subset hx)
          rw [(hderiv_f x hx_ioo).deriv, ← hf'p]
          exact hf'_mono ⟨hp0, hp1⟩ hx_ioo (interior_subset hx).1
      rw [← hfp]
      exact hmono ⟨le_rfl, hpq⟩ ⟨hpq, le_rfl⟩ hpq
    · have hsub : Set.Icc q p ⊆ Set.Ioo (0 : ℝ) 1 :=
        fun x ⟨h1, h2⟩ => ⟨lt_of_lt_of_le hq0 h1, lt_of_le_of_lt h2 hp1⟩
      have hanti : AntitoneOn f (Set.Icc q p) := by
        refine antitoneOn_of_deriv_nonpos (convex_Icc q p) ?_ ?_ ?_
        · exact fun x hx => (hderiv_f x (hsub hx)).continuousAt.continuousWithinAt
        · exact fun x hx =>
            (hderiv_f x (hsub (interior_subset hx))).differentiableAt.differentiableWithinAt
        · intro x hx
          have hx_ioo := hsub (interior_subset hx)
          rw [(hderiv_f x hx_ioo).deriv, ← hf'p]
          exact hf'_mono hx_ioo ⟨hp0, hp1⟩ (interior_subset hx).2
      rw [← hfp]
      exact hanti ⟨le_rfl, hqp.le⟩ ⟨hqp.le, le_rfl⟩ hqp.le
  rw [hf_eq_kl q hq0 hq1] at hf_ge0
  linarith

private lemma bernoulliRateI_set_nonempty {r : ℝ} (_hr0 : 0 < r) (hr1 : r < 1) :
    {v : ℝ | ∃ p : ℝ, 0 < p ∧ p < 1 - r ∧ v = bernoulliKL (p + r) p}.Nonempty :=
  ⟨bernoulliKL ((1 - r) / 2 + r) ((1 - r) / 2), (1 - r) / 2, by linarith, by linarith, rfl⟩

private lemma bernoulliRateI_set_bddBelow {r : ℝ} (_hr0 : 0 < r) (_hr1 : r < 1) :
    BddBelow {v : ℝ | ∃ p : ℝ, 0 < p ∧ p < 1 - r ∧ v = bernoulliKL (p + r) p} := by
  refine ⟨2 * r ^ 2, ?_⟩
  rintro _ ⟨p, hp0, hp1r, rfl⟩
  have h := two_mul_sq_le_bernoulliKL (q := p + r) (p := p)
    (by linarith) (by linarith) hp0 (by linarith)
  simpa using h

/-- **Pinsker lower bound on `I(r)`**: `2 * r^2 ≤ bernoulliRateI r` (hence `0 < bernoulliRateI r`)
for every `r ∈ (0, 1)`. -/
theorem two_mul_sq_le_bernoulliRateI {r : ℝ} (hr0 : 0 < r) (hr1 : r < 1) :
    2 * r ^ 2 ≤ bernoulliRateI r := by
  unfold bernoulliRateI
  refine le_csInf (bernoulliRateI_set_nonempty hr0 hr1) ?_
  rintro _ ⟨p, hp0, hp1r, rfl⟩
  have h := two_mul_sq_le_bernoulliKL (q := p + r) (p := p)
    (by linarith) (by linarith) hp0 (by linarith)
  simpa using h

theorem bernoulliRateI_pos {r : ℝ} (hr0 : 0 < r) (hr1 : r < 1) :
    0 < bernoulliRateI r :=
  lt_of_lt_of_le (by positivity : 0 < 2 * r ^ 2) (two_mul_sq_le_bernoulliRateI hr0 hr1)

theorem bernoulliRateI_le_bernoulliKL {r p : ℝ} (hr0 : 0 < r) (hr1 : r < 1)
    (hp0 : 0 < p) (hp1r : p < 1 - r) :
    bernoulliRateI r ≤ bernoulliKL (p + r) p :=
  csInf_le (bernoulliRateI_set_bddBelow hr0 hr1) ⟨p, hp0, hp1r, rfl⟩

/-- Monotonicity of `bernoulliKL · p` on `[p, 1)`. -/
theorem bernoulliKL_mono_first {p q₁ q₂ : ℝ}
    (hp0 : 0 < p) (hpq₁ : p ≤ q₁) (hq₁₂ : q₁ ≤ q₂) (hq₂1 : q₂ < 1) :
    bernoulliKL q₁ p ≤ bernoulliKL q₂ p := by
  rcases eq_or_lt_of_le hq₁₂ with rfl | hlt
  · exact le_rfl
  have hp1 : p < 1 := (hpq₁.trans_lt hlt).trans hq₂1
  have h1p : 0 < 1 - p := sub_pos.mpr hp1
  let g : ℝ → ℝ := fun x =>
    (x * Real.log x - x * Real.log p) +
    ((1 - x) * Real.log (1 - x) - (1 - x) * Real.log (1 - p))
  have hg_eq : ∀ x : ℝ, 0 < x → x < 1 → g x = bernoulliKL x p := by
    intro x hx0 hx1
    dsimp [g]; unfold bernoulliKL
    rw [Real.log_div hx0.ne' hp0.ne', Real.log_div (sub_pos.mpr hx1).ne' h1p.ne']
    ring
  have hderiv : ∀ x ∈ Set.Icc q₁ q₂,
      HasDerivAt g (Real.log (x / p) - Real.log ((1 - x) / (1 - p))) x := by
    intro x ⟨hx1, hx2⟩
    have hx0 : 0 < x := lt_of_lt_of_le hp0 (hpq₁.trans hx1)
    have hx_lt1 : x < 1 := lt_of_le_of_lt hx2 hq₂1
    have h1x : 0 < 1 - x := sub_pos.mpr hx_lt1
    have hd1 : HasDerivAt (fun y : ℝ => y * Real.log y - y * Real.log p)
        (Real.log x + 1 - Real.log p) x := by
      have ha := hasDerivAt_mul_log_pos hx0
      have hb : HasDerivAt (fun y : ℝ => y * Real.log p) (Real.log p) x := by
        simpa using (hasDerivAt_id x).mul_const (Real.log p)
      exact ha.sub hb
    have hsub := hasDerivAt_one_sub x
    have hd2 := ((hasDerivAt_mul_log_pos h1x).comp x hsub).sub
      (hsub.mul_const (Real.log (1 - p)))
    convert hd1.add hd2 using 1
    · funext y; dsimp [g]
    · rw [Real.log_div hx0.ne' hp0.ne', Real.log_div h1x.ne' h1p.ne']
      ring
  have hmono : MonotoneOn g (Set.Icc q₁ q₂) := by
    refine monotoneOn_of_deriv_nonneg (convex_Icc q₁ q₂) ?_ ?_ ?_
    · exact fun x hx => (hderiv x hx).continuousAt.continuousWithinAt
    · exact fun x hx => (hderiv x (interior_subset hx)).differentiableAt.differentiableWithinAt
    · intro x hx
      have hx_icc := interior_subset hx
      rw [(hderiv x hx_icc).deriv]
      have hxp : p ≤ x := hpq₁.trans hx_icc.1
      have hx1 : x < 1 := lt_of_le_of_lt hx_icc.2 hq₂1
      have hge1 : 1 ≤ x / p := (one_le_div hp0).mpr hxp
      have hle1 : (1 - x) / (1 - p) ≤ 1 := (div_le_one h1p).mpr (by linarith)
      have hlog1 : 0 ≤ Real.log (x / p) := Real.log_nonneg hge1
      have hlog2 : Real.log ((1 - x) / (1 - p)) ≤ 0 :=
        Real.log_nonpos (div_pos (sub_pos.mpr hx1) h1p).le hle1
      linarith
  rw [← hg_eq q₁ (lt_of_lt_of_le hp0 hpq₁) (hlt.trans hq₂1),
      ← hg_eq q₂ (lt_of_lt_of_le hp0 (hpq₁.trans hlt.le)) hq₂1]
  exact hmono ⟨le_rfl, hlt.le⟩ ⟨hlt.le, le_rfl⟩ hlt.le

/-- `bernoulliRateI` is monotone nondecreasing on `(0, 1)` (A1 §1). -/
theorem bernoulliRateI_mono : MonotoneOn bernoulliRateI (Set.Ioo 0 1) := by
  intro r₁ ⟨hr₁0, hr₁1⟩ r₂ ⟨hr₂0, hr₂1⟩ hr₁₂
  refine le_csInf (bernoulliRateI_set_nonempty hr₂0 hr₂1) ?_
  rintro _ ⟨p, hp0, hp1r₂, rfl⟩
  have hp1r₁ : p < 1 - r₁ := by linarith
  exact (bernoulliRateI_le_bernoulliKL hr₁0 hr₁1 hp0 hp1r₁).trans
    (bernoulliKL_mono_first hp0 (by linarith) (by linarith) (by linarith))

/-- Two-term log-sum inequality deduced algebraically from `log t ≤ t - 1` (A1 §1). -/
private lemma mul_log_div_convex {u₁ u₂ v₁ v₂ a b : ℝ}
    (hu₁ : 0 < u₁) (hu₂ : 0 < u₂) (hv₁ : 0 < v₁) (hv₂ : 0 < v₂)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hab : a + b = 1) :
    (a * u₁ + b * u₂) * Real.log ((a * u₁ + b * u₂) / (a * v₁ + b * v₂)) ≤
      a * (u₁ * Real.log (u₁ / v₁)) + b * (u₂ * Real.log (u₂ / v₂)) := by
  rcases eq_or_lt_of_le ha with rfl | ha_pos
  · have hb1 : b = 1 := by linarith
    subst hb1; simp
  rcases eq_or_lt_of_le hb with rfl | hb_pos
  · have ha1 : a = 1 := by linarith
    subst ha1; simp
  let u := a * u₁ + b * u₂
  let v := a * v₁ + b * v₂
  have hu_pos : 0 < u := by dsimp [u]; positivity
  have hv_pos : 0 < v := by dsimp [v]; positivity
  let z₁ := v₁ / u₁
  let z₂ := v₂ / u₂
  let z := v / u
  have hz₁ : 0 < z₁ := div_pos hv₁ hu₁
  have hz₂ : 0 < z₂ := div_pos hv₂ hu₂
  have hz : 0 < z := div_pos hv_pos hu_pos
  have hlog₁ : Real.log z₁ - Real.log z ≤ z₁ / z - 1 := by
    rw [← Real.log_div hz₁.ne' hz.ne']
    exact Real.log_le_sub_one_of_pos (div_pos hz₁ hz)
  have hlog₂ : Real.log z₂ - Real.log z ≤ z₂ / z - 1 := by
    rw [← Real.log_div hz₂.ne' hz.ne']
    exact Real.log_le_sub_one_of_pos (div_pos hz₂ hz)
  have hw₁ : 0 ≤ a * u₁ := by positivity
  have hw₂ : 0 ≤ b * u₂ := by positivity
  have hsum := add_le_add (mul_le_mul_of_nonneg_left hlog₁ hw₁)
    (mul_le_mul_of_nonneg_left hlog₂ hw₂)
  have hrhs_zero : a * u₁ * (z₁ / z - 1) + b * u₂ * (z₂ / z - 1) = 0 := by
    dsimp [z₁, z₂, z, u, v]
    field_simp [hu₁.ne', hu₂.ne', hu_pos.ne', hv_pos.ne']
    ring
  rw [hrhs_zero] at hsum
  have hlhs_rew : a * u₁ * (Real.log z₁ - Real.log z) + b * u₂ * (Real.log z₂ - Real.log z) =
      a * u₁ * Real.log z₁ + b * u₂ * Real.log z₂ - u * Real.log z := by
    dsimp [u]; ring
  rw [hlhs_rew] at hsum
  have hinv_uv : Real.log (u / v) = -Real.log z := by
    dsimp [z]; rw [← Real.log_inv, inv_div]
  have hinv1 : Real.log (u₁ / v₁) = -Real.log z₁ := by
    dsimp [z₁]; rw [← Real.log_inv, inv_div]
  have hinv2 : Real.log (u₂ / v₂) = -Real.log z₂ := by
    dsimp [z₂]; rw [← Real.log_inv, inv_div]
  change u * Real.log (u / v) ≤ _
  rw [hinv_uv, hinv1, hinv2]
  linarith

/-- Joint convexity of `bernoulliKL` on `(0, 1)^2` (A1 §1). -/
theorem bernoulliKL_joint_convex {q₁ p₁ q₂ p₂ a b : ℝ}
    (hq₁0 : 0 < q₁) (hq₁1 : q₁ < 1) (hp₁0 : 0 < p₁) (hp₁1 : p₁ < 1)
    (hq₂0 : 0 < q₂) (hq₂1 : q₂ < 1) (hp₂0 : 0 < p₂) (hp₂1 : p₂ < 1)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hab : a + b = 1) :
    bernoulliKL (a * q₁ + b * q₂) (a * p₁ + b * p₂) ≤
      a * bernoulliKL q₁ p₁ + b * bernoulliKL q₂ p₂ := by
  have h1 := mul_log_div_convex hq₁0 hq₂0 hp₁0 hp₂0 ha hb hab
  have h2 := mul_log_div_convex (sub_pos.mpr hq₁1) (sub_pos.mpr hq₂1)
    (sub_pos.mpr hp₁1) (sub_pos.mpr hp₂1) ha hb hab
  have hcomp_q : a * (1 - q₁) + b * (1 - q₂) = 1 - (a * q₁ + b * q₂) := by nlinarith
  have hcomp_p : a * (1 - p₁) + b * (1 - p₂) = 1 - (a * p₁ + b * p₂) := by nlinarith
  rw [hcomp_q, hcomp_p] at h2
  unfold bernoulliKL
  linarith

/-- **`bernoulliRateI` is convex on `(0, 1)`** (A1 §1). -/
theorem convexOn_bernoulliRateI : ConvexOn ℝ (Set.Ioo 0 1) bernoulliRateI := by
  refine ⟨convex_Ioo 0 1, ?_⟩
  intro r₁ ⟨hr₁0, hr₁1⟩ r₂ ⟨hr₂0, hr₂1⟩ a b ha hb hab
  simp only [smul_eq_mul]
  rcases eq_or_lt_of_le ha with rfl | ha_pos
  · have hb1 : b = 1 := by linarith
    subst hb1; simp
  rcases eq_or_lt_of_le hb with rfl | hb_pos
  · have ha1 : a = 1 := by linarith
    subst ha1; simp
  let r := a * r₁ + b * r₂
  have hr0 : 0 < r := by dsimp [r]; nlinarith
  have hr1 : r < 1 := by dsimp [r]; nlinarith
  by_contra! hgt
  let ε := bernoulliRateI r - (a * bernoulliRateI r₁ + b * bernoulliRateI r₂)
  have hε : 0 < ε := sub_pos.mpr hgt
  have hlt₁ : bernoulliRateI r₁ < bernoulliRateI r₁ + ε / (3 * a) :=
    lt_add_of_pos_right _ (div_pos hε (by positivity))
  have hlt₂ : bernoulliRateI r₂ < bernoulliRateI r₂ + ε / (3 * b) :=
    lt_add_of_pos_right _ (div_pos hε (by positivity))
  obtain ⟨_, ⟨p₁, hp₁0, hp₁1r, rfl⟩, hp₁_ub⟩ :=
    exists_lt_of_csInf_lt (bernoulliRateI_set_nonempty hr₁0 hr₁1) hlt₁
  obtain ⟨_, ⟨p₂, hp₂0, hp₂1r, rfl⟩, hp₂_ub⟩ :=
    exists_lt_of_csInf_lt (bernoulliRateI_set_nonempty hr₂0 hr₂1) hlt₂
  let p := a * p₁ + b * p₂
  have hp0 : 0 < p := by dsimp [p]; positivity
  have hp1r : p < 1 - r := by dsimp [p, r]; nlinarith
  have hpr_eq : p + r = a * (p₁ + r₁) + b * (p₂ + r₂) := by dsimp [p, r]; ring
  have hle_inf := bernoulliRateI_le_bernoulliKL hr0 hr1 hp0 hp1r
  rw [hpr_eq] at hle_inf
  have hconv := bernoulliKL_joint_convex
    (q₁ := p₁ + r₁) (p₁ := p₁) (q₂ := p₂ + r₂) (p₂ := p₂)
    (by linarith) (by linarith) hp₁0 (by linarith)
    (by linarith) (by linarith) hp₂0 (by linarith)
    ha hb hab
  have h1 : a * bernoulliKL (p₁ + r₁) p₁ < a * bernoulliRateI r₁ + ε / 3 := by
    have := mul_lt_mul_of_pos_left hp₁_ub ha_pos
    rw [mul_add, show a * (ε / (3 * a)) = ε / 3 by field_simp [ha_pos.ne']] at this
    exact this
  have h2 : b * bernoulliKL (p₂ + r₂) p₂ < b * bernoulliRateI r₂ + ε / 3 := by
    have := mul_lt_mul_of_pos_left hp₂_ub hb_pos
    rw [mul_add, show b * (ε / (3 * b)) = ε / 3 by field_simp [hb_pos.ne']] at this
    exact this
  dsimp [p] at hle_inf
  dsimp [ε, r] at h1 h2 hε hle_inf
  linarith

/-- **`bernoulliRateI` is continuous on `(0, 1)`** (A1 §1 secant-slope proof). -/
theorem continuousOn_bernoulliRateI : ContinuousOn bernoulliRateI (Set.Ioo 0 1) := by
  rw [Metric.continuousOn_iff]
  intro x ⟨hx0, hx1⟩ ε hε
  let b₀ : ℝ := (x + 2 * 1) / 3
  let m : ℝ := (2 * x + 1) / 3
  have hxm : x < m := by dsimp [m]; linarith
  have hmb₀ : m < b₀ := by dsimp [m, b₀]; linarith
  have hb₀1 : b₀ < 1 := by dsimp [b₀]; linarith
  have hb₀_mem : b₀ ∈ Set.Ioo (0 : ℝ) 1 := ⟨by linarith, hb₀1⟩
  let L : ℝ := bernoulliRateI b₀ / (b₀ - m) + 1
  have hI_b₀_pos : 0 < bernoulliRateI b₀ := bernoulliRateI_pos hb₀_mem.1 hb₀_mem.2
  have hL_pos : 0 < L := by
    dsimp [L]
    have : 0 < bernoulliRateI b₀ / (b₀ - m) := div_pos hI_b₀_pos (sub_pos.mpr hmb₀)
    linarith
  let δ : ℝ := min (min (x / 2) (m - x)) (ε / (2 * L))
  have hδ_pos : 0 < δ := lt_min (lt_min (by linarith) (by linarith)) (div_pos hε (by positivity))
  refine ⟨δ, hδ_pos, fun y ⟨hy0, _hy1⟩ hdist => ?_⟩
  rw [Real.dist_eq] at hdist ⊢
  have hδ2 : δ ≤ m - x := (min_le_left _ _).trans (min_le_right _ _)
  have hδ3 : δ ≤ ε / (2 * L) := min_le_right _ _
  have hy_hi : y < m := by linarith [(abs_lt.mp hdist).2]
  have hsecant : ∀ u v : ℝ, 0 < u → u < v → v ≤ m →
      0 ≤ bernoulliRateI v - bernoulliRateI u ∧
      bernoulliRateI v - bernoulliRateI u ≤ L * (v - u) := by
    intro u v hu hv hvm
    have hu_mem : u ∈ Set.Ioo (0 : ℝ) 1 := ⟨hu, by linarith⟩
    have hv_mem : v ∈ Set.Ioo (0 : ℝ) 1 := ⟨hu.trans hv, by linarith⟩
    have hnn : 0 ≤ bernoulliRateI v - bernoulliRateI u :=
      sub_nonneg.mpr (bernoulliRateI_mono hu_mem hv_mem hv.le)
    have hub₀_pos : 0 < b₀ - u := by linarith
    let θ : ℝ := (b₀ - v) / (b₀ - u)
    have hθ0 : 0 ≤ θ := div_nonneg (by linarith) hub₀_pos.le
    have h1θ0 : 0 ≤ 1 - θ := by
      have : 1 - θ = (v - u) / (b₀ - u) := by dsimp [θ]; field_simp [hub₀_pos.ne']; ring
      rw [this]; exact div_nonneg (by linarith) hub₀_pos.le
    have hv_comb : θ * u + (1 - θ) * b₀ = v := by
      dsimp [θ]; field_simp [hub₀_pos.ne']; ring
    have hconv := convexOn_bernoulliRateI.2 hu_mem hb₀_mem hθ0 h1θ0 (by ring)
    simp only [smul_eq_mul, hv_comb] at hconv
    have hdiff : bernoulliRateI v - bernoulliRateI u ≤
        (1 - θ) * (bernoulliRateI b₀ - bernoulliRateI u) := by linarith
    have h1θ_eq : 1 - θ = (v - u) / (b₀ - u) := by
      dsimp [θ]; field_simp [hub₀_pos.ne']; ring
    rw [h1θ_eq] at hdiff
    have hIu_pos : 0 < bernoulliRateI u := bernoulliRateI_pos hu_mem.1 hu_mem.2
    have hfrac_le : ((v - u) / (b₀ - u)) * (bernoulliRateI b₀ - bernoulliRateI u) ≤
        (bernoulliRateI b₀ / (b₀ - m)) * (v - u) := by
      calc
        ((v - u) / (b₀ - u)) * (bernoulliRateI b₀ - bernoulliRateI u)
            ≤ ((v - u) / (b₀ - u)) * bernoulliRateI b₀ :=
          mul_le_mul_of_nonneg_left (by linarith) (div_nonneg (by linarith) hub₀_pos.le)
        _ = (bernoulliRateI b₀ / (b₀ - u)) * (v - u) := by ring
        _ ≤ (bernoulliRateI b₀ / (b₀ - m)) * (v - u) :=
          mul_le_mul_of_nonneg_right
            (div_le_div_of_nonneg_left hI_b₀_pos.le (sub_pos.mpr hmb₀) (by linarith))
            (by linarith)
    refine ⟨hnn, hdiff.trans (hfrac_le.trans ?_)⟩
    dsimp [L]; nlinarith
  rcases lt_trichotomy y x with hyx | rfl | hxy
  · obtain ⟨hnn, hub⟩ := hsecant y x hy0 hyx hxm.le
    rw [abs_sub_comm, abs_of_nonneg hnn]
    have hxy_lt : x - y < δ := by linarith [(abs_lt.mp hdist).1]
    calc
      bernoulliRateI x - bernoulliRateI y ≤ L * (x - y) := hub
      _ < L * δ := mul_lt_mul_of_pos_left hxy_lt hL_pos
      _ ≤ L * (ε / (2 * L)) := mul_le_mul_of_nonneg_left hδ3 hL_pos.le
      _ = ε / 2 := by field_simp [hL_pos.ne']
      _ < ε := half_lt_self hε
  · simp [hε]
  · obtain ⟨hnn, hub⟩ := hsecant x y hx0 hxy hy_hi.le
    rw [abs_of_nonneg hnn]
    have hyx_lt : y - x < δ := by linarith [(abs_lt.mp hdist).2]
    calc
      bernoulliRateI y - bernoulliRateI x ≤ L * (y - x) := hub
      _ < L * δ := mul_lt_mul_of_pos_left hyx_lt hL_pos
      _ ≤ L * (ε / (2 * L)) := mul_le_mul_of_nonneg_left hδ3 hL_pos.le
      _ = ε / 2 := by field_simp [hL_pos.ne']
      _ < ε := half_lt_self hε

private lemma span_fourier_rep {P : C(AddCircle (1 : ℝ), ℂ)}
    (hP : P ∈ Submodule.span ℂ (Set.range (fourier (T := (1 : ℝ))))) :
    ∃ (K : ℕ) (c : ℤ → ℂ), 1 ≤ K ∧
      ∀ x : ℝ, P ((x : ℝ) : AddCircle (1 : ℝ)) = trigPoly K c x := by
  induction hP using Submodule.span_induction with
  | mem f hf =>
    obtain ⟨h, rfl⟩ := hf
    let K : ℕ := max 1 h.natAbs
    have hK1 : 1 ≤ K := le_max_left 1 h.natAbs
    have hh_mem : h ∈ symFreqs K := by
      rw [mem_symFreqs_iff, Int.abs_eq_natAbs]
      exact_mod_cast le_max_right 1 h.natAbs
    refine ⟨K, fun m => if m = h then 1 else 0, hK1, fun x => ?_⟩
    unfold trigPoly
    rw [Finset.sum_eq_single h]
    · simp only [↓reduceIte, one_mul, fourier_coe_apply, phase]
      congr 1; push_cast; ring
    · intro m _ hne; simp [hne]
    · intro hnot; exact (hnot hh_mem).elim
  | zero =>
    refine ⟨1, fun _ => 0, le_rfl, fun x => ?_⟩
    simp [trigPoly]
  | add f₁ f₂ _ _ ih₁ ih₂ =>
    obtain ⟨K₁, c₁, hK₁, hf₁⟩ := ih₁
    obtain ⟨K₂, c₂, hK₂, hf₂⟩ := ih₂
    let K := max K₁ K₂
    refine ⟨K, fun m => padCoeffs K₁ c₁ m + padCoeffs K₂ c₂ m,
      hK₁.trans (le_max_left K₁ K₂), fun x => ?_⟩
    simp only [ContinuousMap.add_apply, hf₁ x, hf₂ x]
    rw [← trigPoly_padCoeffs_eq (le_max_left K₁ K₂) c₁ x,
        ← trigPoly_padCoeffs_eq (le_max_right K₁ K₂) c₂ x]
    unfold trigPoly
    rw [← sum_add_distrib]
    refine sum_congr rfl fun m _ => by ring
  | smul a f₁ _ ih₁ =>
    obtain ⟨K₁, c₁, hK₁, hf₁⟩ := ih₁
    refine ⟨K₁, fun m => a * c₁ m, hK₁, fun x => ?_⟩
    simp only [ContinuousMap.smul_apply, smul_eq_mul, hf₁ x]
    unfold trigPoly
    rw [mul_sum]
    refine sum_congr rfl fun m _ => by ring

private lemma trapUp_eq_one_of_inCircularArc {s_arc p δ y : ℝ}
    (_hs0 : 0 ≤ s_arc) (hs1 : s_arc < 1) (_hp0 : 0 < p) (_hp1 : p < 1) (hδ : 0 < δ)
    (hy0 : 0 ≤ y) (hy1 : y < 1) (harc : inCircularArc s_arc p y) :
    Weyl.trapUp s_arc (s_arc + p) δ ((y : ℝ) : AddCircle (1 : ℝ)) = 1 := by
  have hd_le :
      ‖((y : ℝ) : AddCircle (1 : ℝ)) -
        (((s_arc + (s_arc + p)) / 2 : ℝ) : AddCircle (1 : ℝ))‖ ≤ p / 2 := by
    unfold inCircularArc at harc
    by_cases hwrap : s_arc + p ≤ 1
    · rw [ite_eq_left hwrap] at harc
      rw [← AddCircle.coe_sub]
      refine (Weyl.norm_coe_le _).trans ?_
      rw [abs_le]
      exact ⟨by linarith [harc.1], by linarith [harc.2]⟩
    · rw [ite_eq_right hwrap] at harc
      rcases harc with hleft | hright
      · have hper : ((y : ℝ) : AddCircle (1 : ℝ)) = (((y + 1 : ℝ)) : AddCircle (1 : ℝ)) := by
          simp
        rw [hper, ← AddCircle.coe_sub]
        refine (Weyl.norm_coe_le _).trans ?_
        rw [abs_le]
        exact ⟨by linarith, by linarith⟩
      · rw [← AddCircle.coe_sub]
        refine (Weyl.norm_coe_le _).trans ?_
        rw [abs_le]
        exact ⟨by linarith, by linarith⟩
  simp only [Weyl.trapUp, ContinuousMap.coe_mk]
  have hlen : ((s_arc + p) - s_arc) / 2 = p / 2 := by ring
  rw [hlen]
  have hge1 : 1 ≤ (p / 2 + δ -
      ‖((y : ℝ) : AddCircle (1 : ℝ)) -
        (((s_arc + (s_arc + p)) / 2 : ℝ) : AddCircle (1 : ℝ))‖) / δ := by
    rw [one_le_div hδ]
    linarith
  rw [max_eq_right (zero_le_one.trans hge1), min_eq_left hge1]

private lemma integral_trapUp_arc_le {s_arc p δ : ℝ}
    (hp0 : 0 < p) (hp1 : p < 1) (hδ : 0 < δ) :
    (∫ x in (0 : ℝ)..1, Weyl.trapUp s_arc (s_arc + p) δ ((x : ℝ) : AddCircle (1 : ℝ))) ≤
      p + 2 * δ := by
  have hshift_eq : ∀ x : ℝ,
      Weyl.trapUp s_arc (s_arc + p) δ ((x : ℝ) : AddCircle (1 : ℝ)) =
      Weyl.trapUp 0 p δ (((x - s_arc : ℝ)) : AddCircle (1 : ℝ)) := by
    intro x
    simp only [Weyl.trapUp, ContinuousMap.coe_mk]
    have h1 : (s_arc + p - s_arc) / 2 = (p - 0) / 2 := by ring
    have h2 : ((x : ℝ) : AddCircle (1 : ℝ)) - (((s_arc + (s_arc + p)) / 2 : ℝ) : AddCircle (1 : ℝ)) =
        (((x - s_arc : ℝ)) : AddCircle (1 : ℝ)) - (((0 + p) / 2 : ℝ) : AddCircle (1 : ℝ)) := by
      rw [← AddCircle.coe_sub, ← AddCircle.coe_sub]
      congr 1; ring
    rw [h1, h2]
  simp_rw [hshift_eq]
  have hcomp :
      (∫ x in (0 : ℝ)..1, Weyl.trapUp 0 p δ (((x - s_arc : ℝ)) : AddCircle (1 : ℝ))) =
      (∫ u in (-s_arc)..(-s_arc + 1), Weyl.trapUp 0 p δ ((u : ℝ) : AddCircle (1 : ℝ))) := by
    simpa [sub_eq_add_neg, add_comm] using
      intervalIntegral.integral_comp_sub_right
        (fun u : ℝ => Weyl.trapUp 0 p δ ((u : ℝ) : AddCircle (1 : ℝ))) s_arc (a := (0 : ℝ)) (b := 1)
  rw [hcomp, ← Weyl.intR_shift (Weyl.trapUp 0 p δ) (-s_arc)]
  simpa only [sub_zero] using Weyl.integral_trapUp_le 0 p δ le_rfl hp0.le hp1.le hδ

/-- **A1 Lemma 3 — Existence of a real trigonometric majorant for a circular arc `(s_arc, p)`**:
For `0 ≤ s_arc < 1`, `0 < d < 1`, `0 < p < 1 - d`, and `ρ < bernoulliRateI d`, there exist
`K ≥ 1`, `t > 0`, and `c : ℤ → ℂ` such that `Q = trigPoly K c` is real-valued, strictly positive
everywhere, dominates `exp(t * (1_J(y) - (p + d)))` on `[0, 1)`, and satisfies `(c 0).re < e^(-ρ)`. -/
theorem exists_trig_majorant_for_arc {s_arc p d ρ : ℝ}
    (hs0 : 0 ≤ s_arc) (hs1 : s_arc < 1) (hd0 : 0 < d) (hd1 : d < 1)
    (hp0 : 0 < p) (hpd1 : p + d < 1) (hρ : ρ < bernoulliRateI d) :
    ∃ (K : ℕ) (c : ℤ → ℂ) (t : ℝ),
      1 ≤ K ∧ 0 < t ∧
      (∀ y : ℝ, (trigPoly K c y).im = 0) ∧
      (∀ y : ℝ, 0 < (trigPoly K c y).re) ∧
      (∀ y ∈ Set.Ico (0 : ℝ) 1,
        Real.exp (t * ((if inCircularArc s_arc p y then (1 : ℝ) else 0) - (p + d))) ≤
          (trigPoly K c y).re) ∧
      (c 0).re < Real.exp (-ρ) := by
  let q := p + d
  have hpq : p < q := by dsimp [q]; linarith
  have hp1r : p < 1 - d := by linarith
  have hp1 : p < 1 := by linarith
  obtain ⟨ht_pos, hw_pos, hu0, hu1, hmean_eq⟩ :=
    bernoulli_tilt_mean_eq_exp_neg_kl hp0 hpq hpd1
  set t := Real.log ((q * (1 - p)) / (p * (1 - q)))
  set a := Real.exp (-t * q)
  set w := a * (Real.exp t - 1)
  have hkl_ge : bernoulliRateI d ≤ bernoulliKL q p :=
    bernoulliRateI_le_bernoulliKL hd0 hd1 hp0 hp1r
  have hmean_lt : a + w * p < Real.exp (-ρ) := by
    rw [hmean_eq]
    exact Real.exp_lt_exp.mpr (by linarith)
  let Δ := Real.exp (-ρ) - (a + w * p)
  have hΔ_pos : 0 < Δ := sub_pos.mpr hmean_lt
  let δ := Δ / (8 * w)
  have hδ_pos : 0 < δ := div_pos hΔ_pos (by positivity)
  let η := Δ / 4
  have hη_pos : 0 < η := div_pos hΔ_pos (by norm_num)
  let G : C(AddCircle (1 : ℝ), ℝ) :=
    ⟨fun z => a + w * Weyl.trapUp s_arc (s_arc + p) δ z + η,
      by fun_prop⟩
  let Gc : C(AddCircle (1 : ℝ), ℂ) :=
    ⟨fun z => ((G z : ℝ) : ℂ), Complex.continuous_ofReal.comp G.continuous⟩
  have hdense : Gc ∈ closure (Submodule.span ℂ (Set.range (fourier (T := (1 : ℝ)))) : Set _) := by
    have htop := span_fourier_closure_eq_top (T := (1 : ℝ))
    have hmem : Gc ∈ (Submodule.span ℂ (Set.range (fourier (T := (1 : ℝ))))).topologicalClosure := by
      rw [htop]; trivial
    rw [← Submodule.topologicalClosure_coe]
    exact hmem
  let ε₀ := Δ / 8
  have hε₀_pos : 0 < ε₀ := div_pos hΔ_pos (by norm_num)
  obtain ⟨P, hP_span, hP_dist⟩ := Metric.mem_closure_iff.mp hdense ε₀ hε₀_pos
  rw [dist_comm, dist_eq_norm] at hP_dist
  obtain ⟨K, c₀, hK1, hP_rep⟩ := span_fourier_rep hP_span
  let c := symmetrizeCoeffs c₀
  have hc_real : ∀ y : ℝ, (trigPoly K c y).im = 0 := by
    intro y
    dsimp [c]
    rw [trigPoly_symmetrizeCoeffs_eq_re, Complex.ofReal_im]
  have hc_err : ∀ y : ℝ, |(trigPoly K c y).re - G ((y : ℝ) : AddCircle (1 : ℝ))| ≤ ε₀ := by
    intro y
    dsimp [c]
    rw [trigPoly_symmetrizeCoeffs_eq_re, Complex.ofReal_re, ← hP_rep y]
    have hpt : ‖P ((y : ℝ) : AddCircle (1 : ℝ)) - Gc ((y : ℝ) : AddCircle (1 : ℝ))‖ ≤ ‖P - Gc‖ :=
      (P - Gc).norm_coe_le_norm _
    have hre : |(P ((y : ℝ) : AddCircle (1 : ℝ))).re - G ((y : ℝ) : AddCircle (1 : ℝ))| ≤
        ‖P ((y : ℝ) : AddCircle (1 : ℝ)) - Gc ((y : ℝ) : AddCircle (1 : ℝ))‖ := by
      simpa [Gc] using Complex.abs_re_le_norm
        (P ((y : ℝ) : AddCircle (1 : ℝ)) - Gc ((y : ℝ) : AddCircle (1 : ℝ)))
    exact hre.trans (hpt.trans hP_dist.le)
  have ha_pos : 0 < a := Real.exp_pos _
  have hc_pos : ∀ y : ℝ, 0 < (trigPoly K c y).re := by
    intro y
    have herr := (abs_le.mp (hc_err y)).1
    have htrap_nn := Weyl.trapUp_nonneg s_arc (s_arc + p) δ hδ_pos ((y : ℝ) : AddCircle (1 : ℝ))
    have hG_ge : a + η ≤ G ((y : ℝ) : AddCircle (1 : ℝ)) := by
      dsimp [G]; nlinarith
    dsimp [η, ε₀] at hG_ge herr
    linarith
  have hc_maj : ∀ y ∈ Set.Ico (0 : ℝ) 1,
      Real.exp (t * ((if inCircularArc s_arc p y then (1 : ℝ) else 0) - q)) ≤
        (trigPoly K c y).re := by
    intro y ⟨hy0, hy1⟩
    have herr := (abs_le.mp (hc_err y)).1
    by_cases harc : inCircularArc s_arc p y
    · rw [ite_eq_left harc, ← hu1]
      have htrap1 := trapUp_eq_one_of_inCircularArc hs0 hs1 hp0 hp1 hδ_pos hy0 hy1 harc
      have hG_val : G ((y : ℝ) : AddCircle (1 : ℝ)) = a + w * 1 + η := by
        dsimp [G]; rw [htrap1]
      rw [hG_val] at herr
      dsimp [η, ε₀] at herr
      linarith
    · rw [ite_eq_right harc, ← hu0]
      have htrap_nn := Weyl.trapUp_nonneg s_arc (s_arc + p) δ hδ_pos ((y : ℝ) : AddCircle (1 : ℝ))
      have hG_ge : a + w * 0 + η ≤ G ((y : ℝ) : AddCircle (1 : ℝ)) := by
        dsimp [G]; nlinarith
      dsimp [η, ε₀] at hG_ge herr
      linarith
  have hc0_lt : (c 0).re < Real.exp (-ρ) := by
    have hc0_eq : (c 0).re = ∫ y in (0 : ℝ)..1, (trigPoly K c y).re :=
      const_re_eq_integral_re hc_real
    have hG_int_le : (∫ y in (0 : ℝ)..1, G ((y : ℝ) : AddCircle (1 : ℝ))) ≤
        a + w * (p + 2 * δ) + η := by
      have hint_trap := Weyl.intIntegrableR (Weyl.trapUp s_arc (s_arc + p) δ) 0 1
      have hrew : (fun y : ℝ => G ((y : ℝ) : AddCircle (1 : ℝ))) =
          fun y : ℝ => (a + η) + w * Weyl.trapUp s_arc (s_arc + p) δ ((y : ℝ) : AddCircle (1 : ℝ)) := by
        funext y; dsimp [G]; ring
      rw [hrew, intervalIntegral.integral_add intervalIntegrable_const (hint_trap.const_mul w),
          intervalIntegral.integral_const, intervalIntegral.integral_const_mul]
      simp only [sub_zero, smul_eq_mul, one_mul]
      have htrap_ub := integral_trapUp_arc_le (s_arc := s_arc) hp0 hp1 hδ_pos
      nlinarith
    have hQ_le_G : (∫ y in (0 : ℝ)..1, (trigPoly K c y).re) ≤
        (∫ y in (0 : ℝ)..1, G ((y : ℝ) : AddCircle (1 : ℝ))) + ε₀ := by
      have hQ_int : IntervalIntegrable (fun y => (trigPoly K c y).re) volume 0 1 :=
        (Complex.continuous_re.comp (continuous_trigPoly K c)).intervalIntegrable 0 1
      have hG_int : IntervalIntegrable (fun y => G ((y : ℝ) : AddCircle (1 : ℝ))) volume 0 1 :=
        Weyl.intIntegrableR G 0 1
      have hmono := intervalIntegral.integral_mono_on (a := (0 : ℝ)) (b := 1)
        (g := fun y => G ((y : ℝ) : AddCircle (1 : ℝ)) + ε₀)
        zero_le_one hQ_int (hG_int.add (intervalIntegrable_const (c := ε₀))) fun y _ => by
          have herr2 := (abs_le.mp (hc_err y)).2
          linarith
      rw [intervalIntegral.integral_add hG_int (intervalIntegrable_const (c := ε₀)),
          intervalIntegral.integral_const] at hmono
      simpa using hmono
    rw [hc0_eq]
    have h2wδ : w * (2 * δ) = Δ / 4 := by
      dsimp [δ]; field_simp [hw_pos.ne']; ring
    have hexp_val : a + w * (p + 2 * δ) + η + ε₀ = Real.exp (-ρ) - 3 * Δ / 8 := by
      have : a + w * (p + 2 * δ) = a + w * p + w * (2 * δ) := by ring
      rw [this, h2wδ]
      dsimp [η, ε₀, Δ]
      ring
    linarith
  exact ⟨K, c, t, hK1, ht_pos, hc_real, hc_pos, hc_maj, hc0_lt⟩

/-- **A1 Lemma 3 — Uniform trigonometric majorants across the entire `g × g` grid**:
For `1 ≤ g`, `0 < d < 1`, and `ρ < bernoulliRateI d`, there exist uniform bounds `K ≥ 1` and
`C ≥ 1`, together with coefficient families `c : ℕ × ℕ → ℤ → ℂ` and tilt parameters
`t : ℕ × ℕ → ℝ`, simultaneously majorizing every active grid arc `(i/g, k/g)` (`1 ≤ k < g`,
`k/g + d < 1`). -/
theorem exists_uniform_grid_trig_majorants {g : ℕ} {d ρ : ℝ}
    (hg : 1 ≤ g) (hd0 : 0 < d) (hd1 : d < 1) (hρ : ρ < bernoulliRateI d) :
    ∃ (K : ℕ) (C : ℝ) (c : ℕ × ℕ → ℤ → ℂ) (t : ℕ × ℕ → ℝ),
      1 ≤ K ∧ 1 ≤ C ∧
      ∀ i < g, ∀ k < g, 1 ≤ k → ((k : ℝ) / (g : ℝ)) + d < 1 →
        0 < t (i, k) ∧
        (∀ y : ℝ, (trigPoly K (c (i, k)) y).im = 0) ∧
        (∀ y : ℝ, 0 ≤ (trigPoly K (c (i, k)) y).re) ∧
        (∀ y ∈ Set.Ico (0 : ℝ) 1,
          Real.exp (t (i, k) * ((if inCircularArc ((i : ℝ) / (g : ℝ)) ((k : ℝ) / (g : ℝ)) y
            then (1 : ℝ) else 0) - (((k : ℝ) / (g : ℝ)) + d))) ≤
            (trigPoly K (c (i, k)) y).re) ∧
        (c (i, k) 0).re < Real.exp (-ρ) ∧
        trigL1Norm K (c (i, k)) ≤ C := by
  classical
  have hg_pos : (0 : ℝ) < (g : ℝ) := by exact_mod_cast (show 0 < g by omega)
  let Active : ℕ × ℕ → Prop := fun p =>
    p.1 < g ∧ p.2 < g ∧ 1 ≤ p.2 ∧ ((p.2 : ℝ) / (g : ℝ)) + d < 1
  have hex : ∀ p : ℕ × ℕ, Active p →
      ∃ (Kp : ℕ) (cp : ℤ → ℂ) (tp : ℝ),
        1 ≤ Kp ∧ 0 < tp ∧
        (∀ y : ℝ, (trigPoly Kp cp y).im = 0) ∧
        (∀ y : ℝ, 0 < (trigPoly Kp cp y).re) ∧
        (∀ y ∈ Set.Ico (0 : ℝ) 1,
          Real.exp (tp * ((if inCircularArc ((p.1 : ℝ) / (g : ℝ)) ((p.2 : ℝ) / (g : ℝ)) y
            then (1 : ℝ) else 0) - (((p.2 : ℝ) / (g : ℝ)) + d))) ≤
            (trigPoly Kp cp y).re) ∧
        (cp 0).re < Real.exp (-ρ) := by
    intro ⟨i, k⟩ ⟨hi, _, hk1, hpd1⟩
    exact exists_trig_majorant_for_arc
      (by positivity)
      ((div_lt_one hg_pos).mpr (by exact_mod_cast hi))
      hd0 hd1
      (div_pos (by exact_mod_cast (show 0 < k by omega)) hg_pos)
      hpd1 hρ
  let Kfun : ℕ × ℕ → ℕ := fun p =>
    if h : Active p then Classical.choose (hex p h) else 1
  let cfun0 : ℕ × ℕ → ℤ → ℂ := fun p =>
    if h : Active p then Classical.choose (Classical.choose_spec (hex p h)) else fun _ => 0
  let tfun : ℕ × ℕ → ℝ := fun p =>
    if h : Active p then
      Classical.choose (Classical.choose_spec (Classical.choose_spec (hex p h)))
    else 1
  let S : Finset (ℕ × ℕ) := (range g ×ˢ range g).filter Active
  let K : ℕ := max 1 (S.sup Kfun)
  have hK1 : 1 ≤ K := le_max_left 1 _
  let cfun : ℕ × ℕ → ℤ → ℂ := fun p => padCoeffs (Kfun p) (cfun0 p)
  let C : ℝ := S.fold max 1 (fun p => trigL1Norm K (cfun p))
  have hC1 : 1 ≤ C := by
    dsimp [C]
    rw [Finset.le_fold_max]
    exact Or.inl le_rfl
  refine ⟨K, C, cfun, tfun, hK1, hC1, ?_⟩
  intro i hi k hk hk1 hpd1
  have hact : Active (i, k) := ⟨hi, hk, hk1, hpd1⟩
  have hmemS : (i, k) ∈ S :=
    mem_filter.mpr ⟨mem_product.mpr ⟨mem_range.mpr hi, mem_range.mpr hk⟩, hact⟩
  have hK_le : Kfun (i, k) ≤ K :=
    (Finset.le_sup (f := Kfun) hmemS).trans (le_max_right 1 _)
  have hspec := Classical.choose_spec (Classical.choose_spec (Classical.choose_spec (hex (i, k) hact)))
  have hKf_eq : Kfun (i, k) = Classical.choose (hex (i, k) hact) := dite_eq_left hact
  have hcf_eq : cfun0 (i, k) = Classical.choose (Classical.choose_spec (hex (i, k) hact)) :=
    dite_eq_left hact
  have htf_eq : tfun (i, k) =
      Classical.choose (Classical.choose_spec (Classical.choose_spec (hex (i, k) hact))) :=
    dite_eq_left hact
  have hpoly_eq : ∀ y : ℝ, trigPoly K (cfun (i, k)) y =
      trigPoly (Classical.choose (hex (i, k) hact))
        (Classical.choose (Classical.choose_spec (hex (i, k) hact))) y := by
    intro y
    dsimp [cfun]
    rw [trigPoly_padCoeffs_eq hK_le, hKf_eq, hcf_eq]
  have hc0_eq : cfun (i, k) 0 =
      Classical.choose (Classical.choose_spec (hex (i, k) hact)) 0 := by
    dsimp [cfun]
    rw [padCoeffs_zero, hcf_eq]
  have hC_le : trigL1Norm K (cfun (i, k)) ≤ C := by
    dsimp [C]
    rw [Finset.le_fold_max]
    exact Or.inr ⟨(i, k), hmemS, le_rfl⟩
  rw [htf_eq, hc0_eq]
  refine ⟨hspec.2.1, fun y => ?_, fun y => ?_, fun y hy => ?_, hspec.2.2.2.2.2, hC_le⟩
  · rw [hpoly_eq]; exact hspec.2.2.1 y
  · rw [hpoly_eq]; exact (hspec.2.2.2.1 y).le
  · rw [hpoly_eq]; exact hspec.2.2.2.2.1 y hy

/-- **A1 §2 Small-Base Dyadic Clustering Control** (reproducing Phase 93 Prop. 5.4(2)'s deterministic
mechanism): whenever `0 ≤ x < 2^(-(N + k))` and `2^(-k) < 1 - ε` (`N ≥ 1`), all `N` binary samples
cluster inside `[0, 2^(-k))`, forcing `ε < starDiscrepancy 2 x N ≤ radixDiscrepancy 2 x N` and
collapsing both instantaneous base ranges to `1`. -/
theorem dyadic_cluster_starDiscrepancy_gt {N k : ℕ} {x ε : ℝ}
    (hN : 1 ≤ N) (hx0 : 0 ≤ x) (hx_hi : x < (1 / 2 : ℝ) ^ (N + k))
    (hk_eps : (1 / 2 : ℝ) ^ k < 1 - ε) :
    ε < starDiscrepancy 2 x N ∧
    ε < radixDiscrepancy 2 x N ∧
    starBaseRange x N ε = 1 ∧
    extremeBaseRange x N ε = 1 := by
  have hN_pos : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
  let c : ℝ := (1 / 2 : ℝ) ^ k
  have hc0 : 0 ≤ c := by dsimp [c]; positivity
  have hc1 : c ≤ 1 := by dsimp [c]; exact pow_le_one₀ (by norm_num) (by norm_num)
  have hall : (range N).filter (fun i => 0 ≤ shift 2 x i ∧ shift 2 x i < c) = range N := by
    refine filter_eq_self.mpr fun i hi => ?_
    have hi_lt : i < N := mem_range.mp hi
    have hmul_nn : 0 ≤ (2 : ℝ) ^ i * x := mul_nonneg (by positivity) hx0
    have hmul_lt : (2 : ℝ) ^ i * x < c := by
      have h1 : (2 : ℝ) ^ i * x < (2 : ℝ) ^ i * (1 / 2 : ℝ) ^ (N + k) :=
        mul_lt_mul_of_pos_left hx_hi (by positivity)
      have h2 : (2 : ℝ) ^ i * (1 / 2 : ℝ) ^ (N + k) = (1 / 2 : ℝ) ^ ((N - i) + k) := by
        have hexp : N + k = i + ((N - i) + k) := by omega
        rw [hexp, pow_add]
        have hcancel : (2 : ℝ) ^ i * (1 / 2 : ℝ) ^ i = 1 := by
          rw [← mul_pow]; norm_num
        calc
          (2 : ℝ) ^ i * ((1 / 2 : ℝ) ^ i * (1 / 2 : ℝ) ^ ((N - i) + k))
              = ((2 : ℝ) ^ i * (1 / 2 : ℝ) ^ i) * (1 / 2 : ℝ) ^ ((N - i) + k) := by ring
          _ = (1 / 2 : ℝ) ^ ((N - i) + k) := by rw [hcancel, one_mul]
      have h3 : (1 / 2 : ℝ) ^ ((N - i) + k) ≤ c := by
        dsimp [c]
        exact pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega)
      exact (h1.trans_eq h2).trans_le h3
    have hfract : shift 2 x i = (2 : ℝ) ^ i * x := by
      unfold shift
      exact Int.fract_eq_self.mpr ⟨hmul_nn, hmul_lt.trans_le hc1⟩
    rw [hfract]
    exact ⟨hmul_nn, hmul_lt⟩
  have hfreq1 : frequency (shift 2 x) 0 c N = 1 := by
    unfold frequency
    rw [hall, card_range, div_self hN_pos.ne']
  have hstar_ge : 1 - c ≤ starDiscrepancy 2 x N := by
    have ha := anchored_le_starDiscrepancy 2 x N hc0 hc1
    rw [hfreq1] at ha
    exact (le_abs_self (1 - c)).trans ha
  have hstar_gt : ε < starDiscrepancy 2 x N := by
    dsimp [c] at hstar_ge
    linarith
  have hrad_gt : ε < radixDiscrepancy 2 x N :=
    hstar_gt.trans_le (starDiscrepancy_le_radixDiscrepancy 2 x N)
  have hsr1 : starBaseRange x N ε = 1 :=
    (baseRange_eq_one_iff (fun M b => starDiscrepancy b x M) N ε).mpr hstar_gt
  have her1 : extremeBaseRange x N ε = 1 :=
    (baseRange_eq_one_iff (fun M b => radixDiscrepancy b x M) N ε).mpr hrad_gt
  exact ⟨hstar_gt, hrad_gt, hsr1, her1⟩

end NormalityChecker.Phase94Fourier
