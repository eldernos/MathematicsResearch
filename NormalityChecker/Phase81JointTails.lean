module

public import NormalityChecker.DigitRecurrenceConsolidation
public import Mathlib.Analysis.Real.Pi.Bounds
public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
public import Mathlib.Topology.Instances.AddCircle.Defs

/-!
# Phase 81 · Package D · Finite joint-tail estimates

The finite-torsion projection handles a constant scaled coordinate. The ternary
estimates compare the two signed real parts of mode one with their respective
pair defect rates, counting every start in the prefix.
-/

@[expose] public section
set_option autoImplicit false

open Finset

namespace NormalityChecker.Phase81JointTails

open DigitRecurrenceConsolidation SimpleNormalityKernel

/-- A projection whose nonzero natural multiple is constant has finite image. -/
theorem finite_projection_of_scaled_constant
    {ι : Type*} (p : ι → AddCircle (1 : ℝ)) (s : Set ι)
    (q : ℕ) (hq : 0 < q) (c : AddCircle (1 : ℝ))
    (hc : ∀ x ∈ s, q • p x = c) :
    (p '' s).Finite := by
  classical
  rcases s.eq_empty_or_nonempty with rfl | ⟨x₀, hx₀⟩
  · simp
  refine ((AddCircle.finite_torsion (1 : ℝ) hq).image (fun y => y + p x₀)).subset ?_
  rintro _ ⟨x, hx, rfl⟩
  exact ⟨p x - p x₀, by simp [nsmul_sub, hc x hx, hc x₀ hx₀], sub_add_cancel _ _⟩

/-- Exact telescope for the tripling loss, with arbitrary endpoint values. -/
theorem ternary_loss_telescope (V : ℕ → ℝ) (N : ℕ) :
    5 * (∑ i ∈ range N, V i) + V 0 - V N =
      ∑ i ∈ range N, (6 * V i - V (i + 1)) := by
  induction N with
  | zero => simp
  | succ N ih =>
    rw [sum_range_succ, sum_range_succ, ← ih]
    ring

private noncomputable def phase (x : ℝ) (i : ℕ) : ℝ := 2 * Real.pi * (3 : ℝ) ^ i * x

private theorem cos_phase_eq_shift (x : ℝ) (i : ℕ) :
    Real.cos (phase x i) = Real.cos (2 * Real.pi * shift 3 x i) := by
  unfold phase shift Int.fract
  push_cast
  rw [show 2 * Real.pi * ((3 : ℝ) ^ i * x - ↑⌊(3 : ℝ) ^ i * x⌋) =
    2 * Real.pi * (3 : ℝ) ^ i * x - ↑⌊(3 : ℝ) ^ i * x⌋ * (2 * Real.pi) by ring]
  exact (Real.cos_sub_int_mul_two_pi _ _).symm

private theorem cos_phase_succ (x : ℝ) (i : ℕ) :
    Real.cos (phase x (i + 1)) = 4 * Real.cos (phase x i) ^ 3 - 3 * Real.cos (phase x i) := by
  rw [show phase x (i + 1) = 3 * phase x i by unfold phase; rw [pow_succ]; ring,
    Real.cos_three_mul]

private theorem word_bounds (x : ℝ) (i v : ℕ) (h : wordAt 3 2 x i = v) :
    (v : ℝ) ≤ 9 * shift 3 x i ∧ 9 * shift 3 x i < (v : ℝ) + 1 := by
  have hz : 0 ≤ shift 3 x i := Int.fract_nonneg _
  have hfloor : ⌊(9 : ℝ) * shift 3 x i⌋₊ = v := by norm_num [wordAt] at h ⊢; exact h
  exact (Nat.floor_eq_iff (by positivity [hz])).mp hfloor

private theorem cos_close_to_zero {z : ℝ} (hlo : -(1 / 9) ≤ z) (hhi : z ≤ 1 / 9) :
    3 / 4 ≤ Real.cos (2 * Real.pi * z) := by
  have hp := Real.pi_lt_d2
  have ha : -(7 / 10) ≤ 2 * Real.pi * z := by
    nlinarith [mul_nonneg Real.pi_pos.le (show 0 ≤ z + 1 / 9 by linarith)]
  have hb : 2 * Real.pi * z ≤ 7 / 10 := by
    nlinarith [mul_nonneg Real.pi_pos.le (sub_nonneg.mpr hhi)]
  have hs := mul_nonneg (sub_nonneg.mpr hb) (show 0 ≤ 7 / 10 + 2 * Real.pi * z by linarith)
  nlinarith [Real.one_sub_sq_div_two_le_cos (x := 2 * Real.pi * z)]

private theorem outer_cos_lower (x : ℝ) (i : ℕ)
    (h : wordAt 3 2 x i = 0 ∨ wordAt 3 2 x i = 8) :
    3 / 4 ≤ Real.cos (phase x i) := by
  have hz₀ : 0 ≤ shift 3 x i := Int.fract_nonneg _
  have hz₁ : shift 3 x i < 1 := Int.fract_lt_one _
  rw [cos_phase_eq_shift]
  rcases h with h | h
  · have hcell := (word_bounds x i 0 h).2
    exact cos_close_to_zero (by linarith) (by push_cast at hcell; linarith)
  · have hcell := (word_bounds x i 8 h).1
    have hcos := cos_close_to_zero (z := 1 - shift 3 x i) (by linarith)
      (by push_cast at hcell; linarith)
    rwa [mul_sub, mul_one, Real.cos_two_pi_sub] at hcos

private theorem middle_cos_lower (x : ℝ) (i : ℕ) (h : wordAt 3 2 x i = 4) :
    3 / 4 ≤ -Real.cos (phase x i) := by
  have hcell := word_bounds x i 4 h
  push_cast at hcell
  have hcos := cos_close_to_zero (z := 1 / 2 - shift 3 x i)
    (by linarith [hcell.2]) (by linarith [hcell.1])
  rw [cos_phase_eq_shift]
  rwa [mul_sub, show 2 * Real.pi * (1 / 2) = Real.pi by ring, Real.cos_pi_sub] at hcos

private theorem loss_le (c : ℝ) (hc : c ≤ 1) :
    5 - 9 * c + 4 * c ^ 3 ≤ 5 + 3 * Real.sqrt 3 := by
  have hs : Real.sqrt 3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  have hs₁ : 1 ≤ Real.sqrt 3 := by nlinarith [Real.sqrt_nonneg 3]
  have h := mul_nonneg (sq_nonneg (c + Real.sqrt 3 / 2))
    (show 0 ≤ 4 * (Real.sqrt 3 - c) by linarith)
  nlinarith [congrArg (fun t : ℝ => t * c) hs, congrArg (fun t : ℝ => t * Real.sqrt 3) hs]

private theorem loss_nonpos (c : ℝ) (hc : c ≤ 1) (hgood : 3 / 4 ≤ c) :
    5 - 9 * c + 4 * c ^ 3 ≤ 0 := by
  have hsq : 6 ≤ (1 + 2 * c) ^ 2 := by
    nlinarith [sq_nonneg (c - 3 / 4)]
  have h := mul_nonneg (sub_nonneg.mpr hc) (sub_nonneg.mpr hsq)
  nlinarith

private theorem mode_one_bound (c : ℕ → ℝ) (bad : ℕ → Prop) [DecidablePred bad] (N : ℕ)
    (hc : ∀ i, -1 ≤ c i ∧ c i ≤ 1)
    (step : ∀ i, c (i + 1) = 4 * c i ^ 3 - 3 * c i)
    (good : ∀ i, ¬ bad i → 3 / 4 ≤ c i) :
    5 * ((N : ℝ) - ∑ i ∈ range N, c i) ≤
      (5 + 3 * Real.sqrt 3) * ((range N).filter bad).card + 2 := by
  let V (i : ℕ) := 1 - c i
  have point (i : ℕ) : 6 * V i - V (i + 1) ≤
      (5 + 3 * Real.sqrt 3) * (if bad i then 1 else 0) := by
    have h : 6 * V i - V (i + 1) = 5 - 9 * c i + 4 * c i ^ 3 := by
      dsimp [V]
      rw [step]
      ring
    by_cases hi : bad i
    · simpa [h, hi] using loss_le (c i) (hc i).2
    · simpa [h, hi] using loss_nonpos (c i) (hc i).2 (good i hi)
  have hsum := sum_le_sum (s := range N) (fun i _ => point i)
  rw [← ternary_loss_telescope, ← mul_sum, sum_boole] at hsum
  dsimp [V] at hsum
  rw [sum_sub_distrib] at hsum
  simp only [sum_const, card_range, nsmul_eq_mul, mul_one] at hsum
  linarith [(hc N).1, (hc 0).2]

/-- The positive real mode-one loss is bounded by the outer pair defects and the endpoint cost. -/
theorem ternary_outer_mode_one (x : ℝ) (N : ℕ) :
    5 * ((N : ℝ) - ∑ i ∈ range N, Real.cos (2 * Real.pi * (3 : ℝ) ^ i * x)) ≤
      (5 + 3 * Real.sqrt 3) * N * ternaryOuterPairRate x N + 2 := by
  by_cases hN : N = 0
  · subst N
    simp
  have hcast : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hN
  have hcount : (N : ℝ) * ternaryOuterPairRate x N = otherWordCount 3 2 x N := by
    rw [ternaryOuterPairRate, otherWordFreq, mul_div_cancel₀ _ hcast]
  rw [mul_assoc, hcount]
  exact mode_one_bound (fun i => Real.cos (phase x i))
    (fun i => wordAt 3 2 x i ≠ 0 ∧ wordAt 3 2 x i ≠ 8) N
    (fun i => ⟨Real.neg_one_le_cos _, Real.cos_le_one _⟩) (cos_phase_succ x)
    (fun i hi => outer_cos_lower x i (by simpa only [not_and_or, not_not] using hi))

/-- The negative real mode-one loss is bounded by the middle pair defects and the endpoint cost. -/
theorem ternary_middle_mode_one (x : ℝ) (N : ℕ) :
    5 * ((N : ℝ) + ∑ i ∈ range N, Real.cos (2 * Real.pi * (3 : ℝ) ^ i * x)) ≤
      (5 + 3 * Real.sqrt 3) * N * ternaryMiddlePairRate x N + 2 := by
  by_cases hN : N = 0
  · subst N
    simp
  have hcast : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hN
  have hcount : (N : ℝ) * ternaryMiddlePairRate x N =
      ((range N).filter fun i => wordAt 3 2 x i ≠ 4).card := by
    rw [ternaryMiddlePairRate, wordFreq, mul_sub, mul_one, mul_div_cancel₀ _ hcast]
    have hp := card_filter_add_card_filter_not
      (s := range N) (p := fun i => wordAt 3 2 x i = 4)
    rw [card_range] at hp
    change ((range N).filter fun i => wordAt 3 2 x i = 4).card + _ = N at hp
    have hp' := congrArg (fun n : ℕ => (n : ℝ)) hp
    push_cast at hp'
    change (N : ℝ) - (((range N).filter fun i => wordAt 3 2 x i = 4).card : ℝ) = _
    linarith
  rw [mul_assoc, hcount]
  have h := mode_one_bound (fun i => -Real.cos (phase x i))
    (fun i => wordAt 3 2 x i ≠ 4) N
    (fun i => ⟨by linarith [Real.cos_le_one (phase x i)],
      by linarith [Real.neg_one_le_cos (phase x i)]⟩)
    (fun i => by simp only [cos_phase_succ]; ring)
    (fun i hi => middle_cos_lower x i (not_not.mp hi))
  simpa only [phase, sum_neg_distrib, sub_neg_eq_add] using h

end NormalityChecker.Phase81JointTails
