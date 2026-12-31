module

public import Mathlib.Analysis.Complex.ExponentialBounds
public import NormalityChecker.Phase94FourierLower

/-! Resolution accounting and relative error on a finite Fourier layer. -/

@[expose] public section
set_option autoImplicit false
open Finset MeasureTheory
open NormalityChecker.Phase94Fourier
namespace NormalityChecker.Phase102

/-- After ten initial levels, the increment at depth j is bounded by the
prefix size and by N/2^j plus the logarithmic allowance. A flag incurs no
increment. The proof charges the allowance for all remaining levels. -/
theorem resolution_budget (N d L : ℕ) (a : ℕ → ℝ) (B : ℝ)
    (hd : d ≤ N) (hB : 0 ≤ B) (hL : L * B ≤ Real.sqrt N)
    (hd1 : 1 ≤ d)
    (ha : ∀ j ∈ range L, a j ≤ d ∧ a j ≤ N * (1/2 : ℝ)^j + B) :
    10 * (d:ℝ) + ∑ j ∈ range L, a j ≤ 15 * Real.sqrt ((N:ℝ) * d) := by
  let R := Real.sqrt ((N:ℝ)*d)
  have hr : 0 ≤ R := Real.sqrt_nonneg _
  have hr2 : R ^ 2 = (N:ℝ)*d := Real.sq_sqrt (by positivity)
  have hd' : (d:ℝ) ≤ R := by
    have : (d:ℝ) ≤ N := by exact_mod_cast hd
    nlinarith [mul_le_mul_of_nonneg_right this (Nat.cast_nonneg d : (0:ℝ) ≤ d)]
  have hb : (L:ℝ) * B ≤ R := hL.trans (Real.sqrt_le_sqrt (by
    have : (1:ℝ) ≤ d := by exact_mod_cast hd1
    exact le_mul_of_one_le_right (by positivity) this))
  have hsum : ∑ j ∈ range L, a j ≤ ∑ j ∈ range L, (R * (3/4:ℝ)^j + B) := by
    apply sum_le_sum
    intro j hj
    obtain ⟨h1,h2⟩ := ha j hj
    by_cases h : a j ≤ B
    · exact h.trans (le_add_of_nonneg_left (by positivity))
    have hz : 0 < a j - B := by linarith
    have hs : (a j - B)^2 ≤ (R * (3/4:ℝ)^j)^2 := by
      calc
        _ ≤ ((N:ℝ) * (1/2:ℝ)^j) * d := by
          rw [sq]
          exact mul_le_mul (by linarith) (by linarith) hz.le (by positivity)
        _ = R^2 * (1/2:ℝ)^j := by rw [hr2]; ring
        _ ≤ R^2 * ((3/4:ℝ)^2)^j := by gcongr; norm_num
        _ = _ := by rw [mul_pow, pow_right_comm]
    have hp : 0 ≤ R * (3/4:ℝ)^j := by positivity
    nlinarith
  have geom : ∑ j ∈ range L, (3/4:ℝ)^j ≤ 4 := by
    rw [geom_sum_eq (by norm_num : (3/4:ℝ) ≠ 1)]
    rw [div_le_iff_of_neg (by norm_num : (3/4:ℝ) - 1 < 0)]
    linarith [show 0 ≤ (3/4:ℝ)^L by positivity]
  rw [sum_add_distrib, ← mul_sum, sum_const, card_range, nsmul_eq_mul] at hsum
  change _ ≤ 15 * R
  linarith [mul_le_mul_of_nonneg_left geom hr]

/-- The comparison is relative to the entire zero product. Coordinates
after d are forced to zero and do not pay a resolution factor. -/
theorem relative_layer {ι : Type} [Fintype ι] [DecidableEq ι]
    (μ : Measure ℝ) (K d : ℕ) (time level : ι → ℕ)
    (a : ι → ℤ → ℂ) (freq : (ι → ℤ) → ℤ) (S : Finset (ι → ℤ))
    (T : ℝ) (hT : 0 ≤ T)
    (hs : ∀ h ∈ S, ∀ i, |h i| ≤ (K:ℤ) ∧ (d < time i → h i = 0))
    (ht : ∀ h ∈ S, ‖fourierCoeff μ (freq h)‖ ≤ T)
    (ha : ∀ i, ∑ k ∈ symFreqs K, ‖a i k‖ ≤ (2:ℝ)^(level i) * ‖a i 0‖) :
    ‖∑ h ∈ S, fourierCoeff μ (freq h) * ∏ i, a i (h i)‖ ≤
      T * (2:ℝ)^(∑ i, if time i ≤ d then level i else 0) * ∏ i, ‖a i 0‖ := by
  classical
  let box (i : ι) : Finset ℤ := if time i ≤ d then symFreqs K else {0}
  have sub : S ⊆ Fintype.piFinset box := by
    intro h hh
    apply Fintype.mem_piFinset.mpr
    intro i
    dsimp [box]
    split
    · exact mem_symFreqs_iff.mpr (hs h hh i).1
    · exact mem_singleton.mpr ((hs h hh i).2 (by omega))
  have bound (i : ι) : (∑ k ∈ box i, ‖a i k‖) ≤
      (2:ℝ)^(if time i ≤ d then level i else 0) * ‖a i 0‖ := by
    by_cases e : time i ≤ d
    · simpa [box,e] using ha i
    · simp [box,e]
  calc
    _ ≤ ∑ h ∈ S, ‖fourierCoeff μ (freq h) * ∏ i, a i (h i)‖ := norm_sum_le _ _
    _ ≤ ∑ h ∈ S, T * ∏ i, ‖a i (h i)‖ := by
      apply sum_le_sum
      intro h hh
      rw [norm_mul, norm_prod]
      exact mul_le_mul_of_nonneg_right (ht h hh) (by positivity)
    _ ≤ T * ∑ h ∈ Fintype.piFinset box, ∏ i, ‖a i (h i)‖ := by
      rw [← mul_sum]
      exact mul_le_mul_of_nonneg_left (sum_le_sum_of_subset_of_nonneg sub
        (fun _ _ _ => by positivity)) hT
    _ = T * ∏ i, ∑ k ∈ box i, ‖a i k‖ := by rw [prod_univ_sum]
    _ ≤ T * ∏ i, ((2:ℝ)^(if time i ≤ d then level i else 0) * ‖a i 0‖) :=
      mul_le_mul_of_nonneg_left (prod_le_prod₀ (fun _ _ => by positivity)
        (fun i _ => bound i)) hT
    _ = _ := by rw [prod_mul_distrib, ← prod_pow_eq_pow_sum, mul_assoc]

/-- A common big-O coefficient at 100 pays for both rows at every depth.
The hypothesis on the band includes the onset for this measure. -/
theorem critical_layer {ι : Type} [Fintype ι] [DecidableEq ι]
    (μ : Measure ℝ) (N K d : ℕ) (time level : ι → ℕ)
    (a : ι → ℤ → ℂ) (freq : (ι → ℤ) → ℤ) (S : Finset (ι → ℤ))
    (C H : ℝ) (hc : 0 ≤ C)
    (decay : ∀ h : ℤ, H ≤ |(h:ℝ)| →
      ‖fourierCoeff μ h‖ ≤ C * Real.exp (-100 * Real.sqrt (Real.log |(h:ℝ)|)))
    (onset : H ≤ Real.exp ((N:ℝ)*d/16))
    (sep : ∀ h ∈ S, Real.exp ((N:ℝ)*d/16) ≤ |(freq h:ℝ)|)
    (hs : ∀ h ∈ S, ∀ i, |h i| ≤ (K:ℤ) ∧ (d < time i → h i = 0))
    (ha : ∀ i, ∑ k ∈ symFreqs K, ‖a i k‖ ≤ (2:ℝ)^(level i) * ‖a i 0‖)
    (budget : ((∑ i, if time i ≤ d then level i else 0 : ℕ) : ℝ) ≤
      30 * Real.sqrt ((N:ℝ)*d)) :
    ‖∑ h ∈ S, fourierCoeff μ (freq h) * ∏ i, a i (h i)‖ ≤
      C * Real.exp (-4 * Real.sqrt ((N:ℝ)*d)) * ∏ i, ‖a i 0‖ := by
  let R := Real.sqrt ((N:ℝ)*d)
  let k := ∑ i, if time i ≤ d then level i else 0
  have hr : 0 ≤ R := Real.sqrt_nonneg _
  have ht (h) (hh : h ∈ S) : ‖fourierCoeff μ (freq h)‖ ≤ C * Real.exp (-25 * R) := by
    refine (decay _ (onset.trans (sep h hh))).trans ?_
    apply mul_le_mul_of_nonneg_left _ hc
    apply Real.exp_le_exp.mpr
    have hl := Real.log_le_log (Real.exp_pos _) (sep h hh)
    rw [Real.log_exp] at hl
    have hq : R / 4 ≤ Real.sqrt (Real.log |(freq h:ℝ)|) := by
      have e : R / 4 = Real.sqrt ((N:ℝ)*d/16) := by
        unfold R
        rw [Real.sqrt_div (by positivity), show Real.sqrt 16 = 4 by norm_num]
      rw [e]
      exact Real.sqrt_le_sqrt hl
    linarith
  refine (relative_layer μ K d time level a freq S _ (by positivity) hs ht ha).trans ?_
  apply mul_le_mul_of_nonneg_right _ (by positivity)
  change C * Real.exp (-25 * R) * 2 ^ k ≤ C * Real.exp (-4 * R)
  rw [mul_assoc]
  apply mul_le_mul_of_nonneg_left _ hc
  rw [← Real.exp_log (by positivity : (0:ℝ) < 2 ^ k), Real.log_pow, ← Real.exp_add]
  apply Real.exp_le_exp.mpr
  have hb : (k:ℝ) ≤ 30 * R := budget
  have hl : Real.log 2 ≤ 7 / 10 := by linarith [Real.log_two_lt_d9]
  linarith [mul_le_mul_of_nonneg_left hl (Nat.cast_nonneg k)]

end NormalityChecker.Phase102
