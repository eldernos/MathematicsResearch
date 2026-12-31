module

public import NormalityChecker.Phase102Budget

@[expose] public section
open Finset MeasureTheory NormalityChecker.Phase94Fourier
namespace NormalityChecker.Phase102

private lemma increment {N d R t w a : ℝ} (hd : 0 < d) (hr : d ≤ R)
    (hs : R^2 = N*d) (ht : 0 ≤ t) (hw : Real.sqrt t ≤ w)
    (ha : a ≤ d) (hb : a ≤ t*N) :
    a ≤ t*d + 2*w*(R-d) := by
  let r := Real.sqrt t
  have he : r^2 = t := Real.sq_sqrt ht
  have hp : 0 ≤ r := Real.sqrt_nonneg _
  refine le_trans (b := t*d + 2*r*(R-d)) ?_ (by gcongr)
  by_cases h : d ≤ r*R
  · apply ha.trans
    rw [← he]
    nlinarith [mul_nonneg hd.le (sq_nonneg (1-r))]
  apply hb.trans
  apply le_of_mul_le_mul_right _ hd
  have hi : t*(R+d) ≤ 2*r*d := by
    rw [← he]
    nlinarith [mul_le_mul_of_nonneg_left (le_of_not_ge h) hp,
      mul_le_mul_of_nonneg_left hr (sq_nonneg r)]
  nlinarith only [mul_le_mul_of_nonneg_right hi (sub_nonneg.mpr hr),
    congrArg (fun y => t*y) hs]

/-- Refine at most one prefix worth of coordinates. The two schedules
(5,25) and (7,100) have the same geometric cost after their first level. -/
theorem sharp_budget (N d L : ℕ) (a : ℕ → ℝ) (B : ℝ)
    (hd : d ≤ N) (hd1 : 1 ≤ d)
    (hL : L * B ≤ 3 / 80 * Real.sqrt N)
    (ha : ∀ j ∈ range L, a j ≤ d ∧ a j ≤ 25 / 32 * (1/2 : ℝ)^j * N + B)
    (hb : 0 ≤ B) :
    5 * (d:ℝ) + ∑ j ∈ range L, a j ≤ 33 / 5 * Real.sqrt ((N:ℝ)*d) := by
  let R := Real.sqrt ((N:ℝ)*d)
  have hr : 0 ≤ R := Real.sqrt_nonneg _
  have hr2 : R ^ 2 = (N:ℝ)*d := Real.sq_sqrt (by positivity)
  have hd' : (d:ℝ) ≤ R := by
    have : (d:ℝ) ≤ N := by exact_mod_cast hd
    nlinarith [mul_le_mul_of_nonneg_right this (Nat.cast_nonneg d : (0:ℝ) ≤ d)]
  have hB : (L:ℝ) * B ≤ 3 / 80 * R := by
    refine hL.trans (mul_le_mul_of_nonneg_left (Real.sqrt_le_sqrt ?_) (by norm_num))
    exact le_mul_of_one_le_right (by positivity) (by exact_mod_cast hd1)
  have hsum : ∑ j ∈ range L, a j ≤ ∑ j ∈ range L,
      ((25/32 : ℝ)*d*(1/2 : ℝ)^j + 2*(9/10)*(R-d)*(5/7 : ℝ)^j + B) := by
    apply sum_le_sum
    intro j hj
    obtain ⟨h1, h2⟩ := ha j hj
    have w : Real.sqrt (25/32 * (1/2:ℝ)^j) ≤ 9/10*(5/7:ℝ)^j := by
      rw [Real.sqrt_le_iff]
      refine ⟨by positivity, ?_⟩
      rw [mul_pow, pow_right_comm]
      gcongr <;> norm_num
    have hi := increment (N := N) (d := d) (R := R) (a := a j-B)
      (by positivity) hd' hr2 (by positivity) w (by linarith) (by linarith)
    linarith
  have g1 : ∑ j ∈ range L, (1/2:ℝ)^j ≤ 2 := by
    rw [geom_sum_eq (by norm_num : (1/2:ℝ) ≠ 1), div_le_iff_of_neg (by norm_num)]
    linarith [show 0 ≤ (1/2:ℝ)^L by positivity]
  have g2 : ∑ j ∈ range L, (5/7:ℝ)^j ≤ 7/2 := by
    rw [geom_sum_eq (by norm_num : (5/7:ℝ) ≠ 1), div_le_iff_of_neg (by norm_num)]
    linarith [show 0 ≤ (5/7:ℝ)^L by positivity]
  rw [sum_add_distrib, sum_add_distrib, ← mul_sum, ← mul_sum, sum_const,
    card_range, nsmul_eq_mul] at hsum
  change _ ≤ 33 / 5 * R
  linarith [mul_le_mul_of_nonneg_left g1 (Nat.cast_nonneg d),
    mul_le_mul_of_nonneg_left g2 (sub_nonneg.mpr hd')]

/-- Time is reindexed by i ↦ i−1. The two alternatives are the covering row
and two forcing rows. The frequency separation and onset remain hypotheses. -/
theorem sharp_layer {ι : Type} [Fintype ι] [DecidableEq ι]
    (μ : Measure ℝ) (N K d : ℕ) (time level : ι → ℕ)
    (a : ι → ℤ → ℂ) (freq : (ι → ℤ) → ℤ) (S : Finset (ι → ℤ))
    (C H γ : ℝ) (hc : 0 ≤ C)
    (decay : ∀ h : ℤ, H ≤ |(h:ℝ)| →
      ‖fourierCoeff μ h‖ ≤ C * Real.exp (-13 * Real.sqrt (Real.log |(h:ℝ)|)))
    (onset : H ≤ Real.exp (γ * ((N:ℝ)*d)))
    (sep : ∀ h ∈ S, Real.exp (γ * ((N:ℝ)*d)) ≤ |(freq h:ℝ)|)
    (hs : ∀ h ∈ S, ∀ i, |h i| ≤ (K:ℤ) ∧ (d < time i → h i = 0))
    (ha : ∀ i, ∑ k ∈ symFreqs K, ‖a i k‖ ≤ (2:ℝ)^(level i) * ‖a i 0‖)
    (budget : (γ = 6/25 ∧ ((∑ i, if time i ≤ d then level i else 0 : ℕ) : ℝ) ≤
      43/5 * Real.sqrt ((N:ℝ)*d)) ∨
      (γ = 1/2 ∧ ((∑ i, if time i ≤ d then level i else 0 : ℕ) : ℝ) ≤
      66/5 * Real.sqrt ((N:ℝ)*d))) :
    ‖∑ h ∈ S, fourierCoeff μ (freq h) * ∏ i, a i (h i)‖ ≤
      C * Real.exp (-(1/40) * Real.sqrt ((N:ℝ)*d)) * ∏ i, ‖a i 0‖ := by
  let R := Real.sqrt ((N:ℝ)*d)
  let k := ∑ i, if time i ≤ d then level i else 0
  have hr : 0 ≤ R := Real.sqrt_nonneg _
  have hg : 0 ≤ γ := by rcases budget with h|h <;> rw [h.1] <;> norm_num
  have ht (h) (hh : h ∈ S) :
      ‖fourierCoeff μ (freq h)‖ ≤ C * Real.exp (-13 * (Real.sqrt γ * R)) := by
    refine (decay _ (onset.trans (sep h hh))).trans ?_
    apply mul_le_mul_of_nonneg_left _ hc
    apply Real.exp_le_exp.mpr
    have hl := Real.log_le_log (Real.exp_pos _) (sep h hh)
    rw [Real.log_exp] at hl
    have hq := Real.sqrt_le_sqrt hl
    rw [Real.sqrt_mul hg] at hq
    unfold R
    linarith
  refine (relative_layer μ K d time level a freq S _ (by positivity) hs ht ha).trans ?_
  apply mul_le_mul_of_nonneg_right _ (by positivity)
  change C * Real.exp (-13 * (Real.sqrt γ * R)) * 2 ^ k ≤ C * Real.exp (-(1/40) * R)
  rw [mul_assoc]
  apply mul_le_mul_of_nonneg_left _ hc
  rw [← Real.exp_log (by positivity : (0:ℝ) < 2 ^ k), Real.log_pow, ← Real.exp_add]
  apply Real.exp_le_exp.mpr
  have hl : Real.log 2 ≤ 694/1000 := by linarith [Real.log_two_lt_d9]
  have hx := mul_le_mul_of_nonneg_left hl (Nat.cast_nonneg k)
  rcases budget with ⟨rfl,hb⟩ | ⟨rfl,hb⟩
  · have h : 48/100 ≤ Real.sqrt (6/25) := by
      rw [Real.le_sqrt (by norm_num) (by norm_num)]; norm_num
    change (k:ℝ) ≤ 43/5 * R at hb
    linarith [mul_le_mul_of_nonneg_right h hr]
  · have h : 707/1000 ≤ Real.sqrt (1/2) := by
      rw [Real.le_sqrt (by norm_num) (by norm_num)]; norm_num
    change (k:ℝ) ≤ 66/5 * R at hb
    linarith [mul_le_mul_of_nonneg_right h hr]

end NormalityChecker.Phase102
