module

public import NormalityChecker.Phase102Budget

/-! Last occupied layers with the decay coefficient and both loss parameters exposed. -/
@[expose] public section
open Finset MeasureTheory NormalityChecker.Phase94Fourier

namespace NormalityChecker.Phase103

theorem parameter_layer {ι : Type} [Fintype ι] [DecidableEq ι]
    (μ : Measure ℝ) (N K d : ℕ) (time level : ι → ℕ)
    (a : ι → ℤ → ℂ) (freq : (ι → ℤ) → ℤ) (S : Finset (ι → ℤ))
    (C H γ c B δ : ℝ) (hc : 0 ≤ C) (hg : 0 ≤ γ) (hpos : 0 ≤ c)
    (margin : B * Real.log 2 + δ ≤ c * Real.sqrt γ)
    (decay : ∀ h : ℤ, H ≤ |(h:ℝ)| →
      ‖fourierCoeff μ h‖ ≤ C * Real.exp (-c * Real.sqrt (Real.log |(h:ℝ)|)))
    (onset : H ≤ Real.exp (γ * ((N:ℝ)*d)))
    (sep : ∀ h ∈ S, Real.exp (γ * ((N:ℝ)*d)) ≤ |(freq h:ℝ)|)
    (hs : ∀ h ∈ S, ∀ i, |h i| ≤ (K:ℤ) ∧ (d < time i → h i = 0))
    (ha : ∀ i, ∑ k ∈ symFreqs K, ‖a i k‖ ≤ (2:ℝ)^(level i) * ‖a i 0‖)
    (budget : ((∑ i, if time i ≤ d then level i else 0 : ℕ) : ℝ) ≤
      B * Real.sqrt ((N:ℝ)*d)) :
    ‖∑ h ∈ S, fourierCoeff μ (freq h) * ∏ i, a i (h i)‖ ≤
      C * Real.exp (-δ * Real.sqrt ((N:ℝ)*d)) * ∏ i, ‖a i 0‖ := by
  let R := Real.sqrt ((N:ℝ)*d)
  let k := ∑ i, if time i ≤ d then level i else 0
  have hr : 0 ≤ R := Real.sqrt_nonneg _
  have ht (h) (hh : h ∈ S) :
      ‖fourierCoeff μ (freq h)‖ ≤ C * Real.exp (-c * (Real.sqrt γ * R)) := by
    refine (decay _ (onset.trans (sep h hh))).trans ?_
    apply mul_le_mul_of_nonneg_left _ hc
    apply Real.exp_le_exp.mpr
    have hl := Real.log_le_log (Real.exp_pos _) (sep h hh)
    rw [Real.log_exp] at hl
    have hq := Real.sqrt_le_sqrt hl
    rw [Real.sqrt_mul hg] at hq
    exact mul_le_mul_of_nonpos_left hq (neg_nonpos.mpr hpos)
  refine (Phase102.relative_layer μ K d time level a freq S _ (by positivity) hs ht ha).trans ?_
  apply mul_le_mul_of_nonneg_right _ (by positivity)
  change C * Real.exp (-c * (Real.sqrt γ * R)) * 2 ^ k ≤ C * Real.exp (-δ * R)
  rw [mul_assoc]
  apply mul_le_mul_of_nonneg_left _ hc
  rw [← Real.exp_log (by positivity : (0:ℝ) < 2 ^ k), Real.log_pow, ← Real.exp_add]
  apply Real.exp_le_exp.mpr
  have hcost : (k:ℝ) * Real.log 2 ≤ B * R * Real.log 2 :=
    mul_le_mul_of_nonneg_right budget (Real.log_nonneg (by norm_num))
  linarith only [hcost, mul_le_mul_of_nonneg_right margin hr]

end NormalityChecker.Phase103
