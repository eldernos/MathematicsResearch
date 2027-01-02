module

public import NormalityChecker.Phase94FourierLower

/-! The spectrum of the even power of a normalized geometric sum.
Each ordered pair of words contributes at the difference of its digit sums. -/

@[expose] public section
noncomputable section
set_option autoImplicit false

open Finset NormalityChecker.Phase94Fourier
open scoped ComplexConjugate

namespace NormalityChecker.Phase104

/-- Frequency contributed by a word of ordered digit pairs. -/
def noiseFreq {M N : ℕ} (w : Fin N → Fin M × Fin M) : ℤ :=
  ∑ i, (((w i).1.val : ℤ) - (w i).2.val)

theorem noiseFreq_mem {M N : ℕ} (w : Fin N → Fin M × Fin M) :
    noiseFreq w ∈ symFreqs (N * (M - 1)) := by
  rw [mem_symFreqs_iff]
  refine (abs_sum_le_sum_abs _ _).trans ?_
  calc
    _ ≤ ∑ _i : Fin N, ((M - 1 : ℕ) : ℤ) := by
      refine sum_le_sum fun i _ => ?_
      have ha := (w i).1.isLt
      have hb := (w i).2.isLt
      rw [abs_le]
      omega
    _ = _ := by simp

/-- Multiplicity of a frequency divided by the common normalizing factors. -/
def noiseCoeff (M N : ℕ) (Z : ℝ) (k : ℤ) : ℂ :=
  (((univ.filter fun w : Fin N → Fin M × Fin M => noiseFreq w = k).card /
    (M : ℝ) ^ (2 * N) / Z : ℝ) : ℂ)

theorem noiseCoeff_nonneg (M N : ℕ) {Z : ℝ} (hZ : 0 < Z) (k : ℤ) :
    0 ≤ (noiseCoeff M N Z k).re ∧ (noiseCoeff M N Z k).im = 0 := by
  rw [noiseCoeff, Complex.ofReal_re, Complex.ofReal_im]
  exact ⟨by positivity, rfl⟩

theorem noiseCoeff_eq_zero {M N : ℕ} (Z : ℝ) {k : ℤ} (hk : k ∉ symFreqs (N * (M - 1))) :
    noiseCoeff M N Z k = 0 := by
  have h : (univ.filter fun w : Fin N → Fin M × Fin M => noiseFreq w = k) = ∅ := by
    ext w
    simp only [mem_filter, mem_univ, true_and, notMem_empty, iff_false]
    exact fun hw => hk (hw ▸ noiseFreq_mem w)
  simp [noiseCoeff, h]

private lemma geometric_sq (M : ℕ) (u : ℝ) :
    ((‖∑ j ∈ range M, Complex.exp (2 * Real.pi * Complex.I * j * u)‖ ^ 2 : ℝ) : ℂ) =
      ∑ p : Fin M × Fin M, phase (((p.1.val : ℝ) - p.2.val) * u) := by
  rw [← Complex.normSq_eq_norm_sq, ← Complex.mul_conj,
    ← Fin.sum_univ_eq_sum_range (fun j => Complex.exp (2 * Real.pi * Complex.I * j * u)),
    map_sum, sum_mul, Fintype.sum_prod_type]
  refine sum_congr rfl fun a _ => ?_
  rw [mul_sum]
  refine sum_congr rfl fun b _ => ?_
  rw [← Complex.exp_conj, ← Complex.exp_add, phase]
  congr 1
  simp [map_ofNat]
  ring

private lemma geometric_even_pow (M N : ℕ) (u : ℝ) :
    ((‖∑ j ∈ range M, Complex.exp (2 * Real.pi * Complex.I * j * u)‖ ^ (2 * N) : ℝ) : ℂ) =
      ∑ w : Fin N → Fin M × Fin M, phase ((noiseFreq w : ℝ) * u) := by
  rw [pow_mul, Complex.ofReal_pow, geometric_sq, Fintype.sum_pow]
  refine sum_congr rfl fun w _ => ?_
  unfold noiseFreq phase
  rw [← Complex.exp_sum]
  push_cast
  rw [sum_mul, mul_sum]

/-- Exact spectrum, including the constant polynomial when the exponent is zero. -/
theorem noise_eq_trigPoly (M N : ℕ) (Z u : ℝ) :
    ((‖(∑ j ∈ range M, Complex.exp (2 * Real.pi * Complex.I * j * u)) / M‖ ^
      (2 * N) / Z : ℝ) : ℂ) =
      trigPoly (N * (M - 1)) (noiseCoeff M N Z) u := by
  rw [norm_div, Complex.norm_natCast, div_pow, Complex.ofReal_div, Complex.ofReal_div,
    geometric_even_pow, ← sum_fiberwise_of_maps_to (g := noiseFreq) (fun w _ => noiseFreq_mem w),
    sum_div, sum_div, trigPoly]
  refine sum_congr rfl fun k _ => ?_
  have he : ∀ w ∈ (univ.filter fun w : Fin N → Fin M × Fin M => noiseFreq w = k),
      phase ((noiseFreq w : ℝ) * u) = phase ((k : ℝ) * u) :=
    fun w hw => by rw [(mem_filter.mp hw).2]
  rw [sum_congr rfl he, sum_const, nsmul_eq_mul, noiseCoeff]
  push_cast
  ring

/-- Function form of the spectrum identity, with no sign assumption on the scale. -/
theorem exists_noise_trigPoly (M N : ℕ) (Z : ℝ) :
    ∃ c : ℤ → ℂ, (fun u : ℝ =>
      ((‖(∑ j ∈ range M, Complex.exp (2 * Real.pi * Complex.I * j * u)) / M‖ ^
        (2 * N) / Z : ℝ) : ℂ)) = trigPoly (N * (M - 1)) c :=
  ⟨noiseCoeff M N Z, funext (noise_eq_trigPoly M N Z)⟩

private lemma integral_phase_centered (m : ℤ) :
    (∫ x in (-1 / 2 : ℝ)..1 / 2, phase ((m : ℝ) * x)) =
      if m = 0 then 1 else 0 := by
  have ht := intervalIntegral.integral_comp_add_right (a := (0 : ℝ)) (b := 1)
    (fun x => phase ((m : ℝ) * x)) (-1 / 2)
  rw [zero_add, show (1 : ℝ) + -1 / 2 = 1 / 2 by norm_num] at ht
  rw [← ht]
  simp_rw [mul_add, phase_add]
  rw [intervalIntegral.integral_mul_const, Phase93Range.integral_phase_int]
  by_cases hm : m = 0 <;> simp [hm, phase]

/-- Recover a Fourier coefficient by integration over the centered period. -/
theorem coeff_eq_integral_centered {K : ℕ} (c : ℤ → ℂ) {k : ℤ} (hk : k ∈ symFreqs K) :
    c k = ∫ u in (-1 / 2 : ℝ)..1 / 2, trigPoly K c u * phase (-(k : ℝ) * u) := by
  have hprod (u : ℝ) : trigPoly K c u * phase (-(k : ℝ) * u) =
      ∑ j ∈ symFreqs K, c j * phase (((j - k : ℤ) : ℝ) * u) := by
    rw [trigPoly, sum_mul]
    refine sum_congr rfl fun j _ => ?_
    rw [mul_assoc, ← phase_add, Int.cast_sub, sub_mul, neg_mul, sub_eq_add_neg]
  simp_rw [hprod]
  rw [intervalIntegral.integral_finsetSum
    (f := fun j u => c j * phase (((j - k : ℤ) : ℝ) * u))
    (fun j _ => Continuous.intervalIntegrable (by unfold phase; fun_prop) _ _)]
  simp_rw [intervalIntegral.integral_const_mul, integral_phase_centered, sub_eq_zero]
  simp [hk]

/-- Unit mass and nonnegativity control every Fourier coefficient. -/
theorem noiseCoeff_unit (M N : ℕ) {Z : ℝ} (hZ : 0 < Z)
    (hunit : (∫ u in (-1 / 2 : ℝ)..1 / 2,
      ‖(∑ j ∈ range M, Complex.exp (2 * Real.pi * Complex.I * j * u)) / M‖ ^
        (2 * N) / Z) = 1) :
    noiseCoeff M N Z 0 = 1 ∧ ∀ k : ℤ, ‖noiseCoeff M N Z k‖ ≤ 1 := by
  constructor
  · rw [coeff_eq_integral_centered (noiseCoeff M N Z) (zero_mem_symFreqs (N * (M - 1)))]
    simp only [← noise_eq_trigPoly, Int.cast_zero, neg_zero, zero_mul,
      show phase 0 = 1 by simp [phase], mul_one]
    rw [intervalIntegral.integral_ofReal, hunit, Complex.ofReal_one]
  intro k
  by_cases hk : k ∈ symFreqs (N * (M - 1))
  · rw [coeff_eq_integral_centered (noiseCoeff M N Z) hk]
    refine (intervalIntegral.norm_integral_le_integral_norm (by norm_num)).trans ?_
    simp only [norm_mul, norm_phase, mul_one, ← noise_eq_trigPoly, Complex.norm_real,
      Real.norm_eq_abs, abs_of_nonneg (div_nonneg (pow_nonneg (norm_nonneg _) _) hZ.le)]
    exact hunit.le
  · rw [noiseCoeff_eq_zero Z hk, norm_zero]
    exact zero_le_one

end NormalityChecker.Phase104
