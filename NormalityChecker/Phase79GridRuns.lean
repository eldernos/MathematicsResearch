module

public import NormalityChecker.ArithmeticCertificate
public import NormalityChecker.Phase65JointDigits

/-!
# Phase 79 · Package B · Ternary grid runs and sparse perturbations

Finite steps of §§3.1, 3.5 and 4.2 of `notes/phase79/Selection/README.md`.
The digit at index `A + i` reads place `A + i + 1` of the fractional part.
The estimates take the grid approximation and coefficient envelopes as hypotheses.
-/

@[expose] public section

set_option autoImplicit false

open Finset

namespace NormalityChecker.Phase79GridRuns

open Phase65JointDigits SimpleNormalityKernel

/-! ## Lemma 3.3 · Reading a run on either side of a grid point -/

private theorem shift_residual (z : ℝ) (r : ℤ) (A i : ℕ) :
    shift 3 z (A + i) = Int.fract (3 ^ i * (3 ^ A * z - r)) := by
  have he : (3 : ℝ) ^ i * (3 ^ A * z - r) =
      3 ^ (A + i) * z - (((3 : ℤ) ^ i * r : ℤ) : ℝ) := by
    push_cast
    rw [pow_add]
    ring
  rw [he, Int.fract_sub_intCast]
  simp [shift]

private theorem scaled_lt {η : ℝ} {i M : ℕ} (h : η < 1 / 3 ^ M) (hi : i < M) :
    3 ^ i * η < 1 / 3 := by
  have hp : (3 : ℝ) ^ (i + 1) ≤ 3 ^ M := pow_le_pow_right₀ (by norm_num) hi
  have h' := h.trans_le (one_div_le_one_div_of_le (by positivity) hp)
  rw [lt_div_iff₀ (by positivity), pow_succ] at h'
  linarith

/-- Lemma 3.3, including a terminating expansion at the grid point. -/
theorem digit_zero_of_grid {z : ℝ} {r : ℤ} {A M i : ℕ}
    (h₀ : 0 ≤ 3 ^ A * z - r) (h : 3 ^ A * z - r < 1 / 3 ^ M) (hi : i < M) :
    digit 3 z (A + i) = 0 := by
  have hl : 0 ≤ 3 ^ i * (3 ^ A * z - r) := mul_nonneg (by positivity) h₀
  have hu := scaled_lt h hi
  unfold digit wordAt
  rw [shift_residual z r, Int.fract_eq_self.mpr ⟨hl, by linarith⟩]
  norm_num only [Nat.cast_ofNat, pow_one]
  rw [Nat.floor_eq_iff (by positivity), Nat.cast_zero]
  constructor <;> linarith

/-- Lemma 3.3, borrowing one unit when the signed residual is negative. -/
theorem digit_two_of_grid {z : ℝ} {r : ℤ} {A M i : ℕ}
    (h : -(1 / 3 ^ M) < 3 ^ A * z - r) (h₀ : 3 ^ A * z - r < 0) (hi : i < M) :
    digit 3 z (A + i) = 2 := by
  have hl := scaled_lt (neg_lt.mpr h) hi
  rw [mul_neg] at hl
  have hu := mul_neg_of_pos_of_neg (by positivity : (0 : ℝ) < 3 ^ i) h₀
  unfold digit wordAt
  rw [shift_residual z r, ← Int.fract_add_one, Int.fract_eq_self.mpr ⟨by linarith, by linarith⟩]
  norm_num only [Nat.cast_ofNat, pow_one]
  rw [Nat.floor_eq_iff (by linarith)]
  norm_num
  constructor <;> linarith

/-- Neither sign allows a one in the run. -/
theorem digit_ne_one_of_grid {z : ℝ} {r : ℤ} {A M i : ℕ}
    (h : |3 ^ A * z - r| < 1 / 3 ^ M) (hi : i < M) :
    digit 3 z (A + i) ≠ 1 := by
  rcases le_or_gt 0 (3 ^ A * z - r) with h₀ | h₀
  · rw [digit_zero_of_grid h₀ (abs_lt.mp h).2 hi]
    decide
  · rw [digit_two_of_grid (abs_lt.mp h).1 h₀ hi]
    decide

/-- All occurrences of digit one in the prefix must start before the cut. -/
theorem count_one_of_grid {z : ℝ} {r : ℤ} {A M : ℕ}
    (h : |3 ^ A * z - r| < 1 / 3 ^ M) :
    wordCount 3 1 z 1 (A + M) ≤ A := by
  change ((range (A + M)).filter fun n => digit 3 z n = 1).card ≤ A
  refine le_trans (card_le_card (t := range A) ?_) (card_range A).le
  intro n hn
  obtain ⟨hn, hd⟩ := mem_filter.mp hn
  rw [mem_range] at hn ⊢
  by_contra! hA
  exact digit_ne_one_of_grid h (i := n - A) (by omega) (by rwa [Nat.add_sub_of_le hA])

/-- The finite frequency estimate following Lemma 3.3. -/
theorem freq_one_of_grid {z : ℝ} {r : ℤ} {A M : ℕ}
    (h : |3 ^ A * z - r| < 1 / 3 ^ M) :
    digitFreq 3 z 1 (A + M) ≤ (A : ℝ) / ↑(A + M) := by
  unfold digitFreq wordFreq
  exact div_le_div_of_nonneg_right (by exact_mod_cast count_one_of_grid h) (by positivity)

/-! ## §3.1 · Slot separation and adjacent decay -/

/-- The next block starts beyond this block, and the leading squares precede both cuts. -/
theorem scale_bounds {N : ℕ} (hN : 16 ≤ N) :
    2 * N - 1 < N ^ 3 ∧ (2 * N - 1) ^ 2 < 4 * N ^ 2 ∧
      4 * N ^ 2 < 5 * N ^ 2 ∧ 5 * N ^ 2 < N ^ 3 := by
  have hs : (2 * N - 1) ^ 2 < (2 * N) ^ 2 := Nat.pow_lt_pow_left (by omega) (by decide)
  have hb : 5 * N ^ 2 < N * N ^ 2 :=
    Nat.mul_lt_mul_of_pos_right (by omega) (by positivity)
  refine ⟨?_, ?_, ?_, ?_⟩ <;> nlinarith

/-- Every slot up to the block's last possible index leaves more than a quarter
of its squared index between its leading place and the first cut. -/
theorem slot_gap {N k : ℕ} (hN : 16 ≤ N) (hk : k ≤ 2 * N - 1) :
    k ^ 2 + N ^ 2 < 5 * N ^ 2 ∧ k ^ 2 / 4 < 5 * N ^ 2 - k ^ 2 := by
  have hs := (Nat.pow_le_pow_left hk 2).trans_lt (scale_bounds hN).2.1
  omega

/-- Only the lower envelope at the current index and the upper envelope at
the next index are needed, including when crossing a block boundary. -/
theorem adjacent_ratio {k : ℕ} {γ : ℕ → ℝ}
    (hl : 1 / 3 ^ (k ^ 2) ≤ γ k) (hu : γ (k + 1) ≤ 2 / 3 ^ ((k + 1) ^ 2)) :
    γ (k + 1) < 1 / 3 ^ (2 * k) * γ k := by
  refine hu.trans_lt (lt_of_lt_of_le ?_ (mul_le_mul_of_nonneg_left hl (by positivity)))
  rw [show (k + 1) ^ 2 = 2 * k + k ^ 2 + 1 by ring, pow_succ, pow_add]
  field_simp
  norm_num

/-! ## §4.2 · Finite sparse perturbations -/

/-- Lemma 4.2, before reducing the perturbation modulo one. -/
theorem phase_add_bound (H : ℤ) (x y : ℝ) :
    ‖phase (H * (x + y)) - phase (H * x)‖ ≤ 2 * Real.pi * |(H : ℝ)| * |y| := by
  apply (phase_sub_le _ _).trans_eq
  rw [mul_add, add_sub_cancel_left, abs_mul, ← mul_assoc]

/-- Integer frequencies permit removing the nearest integer, even across a carry. -/
theorem phase_add_turn_bound (H : ℤ) (x y : ℝ) :
    ‖phase (H * (x + y)) - phase (H * x)‖ ≤
      2 * Real.pi * |(H : ℝ)| * turnDistance y := by
  have he : phase (H * (x + (y - round y))) = phase (H * (x + y)) := by
    rw [← add_sub_assoc, ← phase_fract, Int.fract_sub_intCast, phase_fract]
  rw [← he]
  exact phase_add_bound H x (y - round y)

/-- The finite Cesàro estimate of Lemma 4.2 for the two complex Weyl means. -/
theorem weyl_mean_add_bound (H : ℤ) (x y : ℝ) (N : ℕ) :
    ‖mean (fun n => phase (H * (3 ^ n * (x + y)))) N -
      mean (fun n => phase (H * (3 ^ n * x))) N‖ ≤
      2 * Real.pi * |(H : ℝ)| * ((∑ n ∈ range N, turnDistance (3 ^ n * y)) / N) := by
  unfold mean
  rw [← sub_div, norm_div, Complex.norm_natCast, ← sum_sub_distrib, ← mul_div_assoc,
    mul_sum]
  refine div_le_div_of_nonneg_right ((norm_sum_le _ _).trans ?_) (by positivity)
  refine sum_le_sum fun n _ => ?_
  rw [mul_add]
  exact phase_add_turn_bound H (3 ^ n * x) (3 ^ n * y)

/-- Theorem 4.3, the exact contribution of one unit of mass at place `p`. -/
theorem digit_mass_weight (X p : ℕ) :
    (∑ n ∈ range X, if n < p then (3 : ℝ) ^ n / 3 ^ p else 0) =
      (3 ^ min p X - 1) / (2 * 3 ^ p) := by
  have hr : (range X).filter (fun n => n < p) = range (min p X) := by
    ext n
    simp [lt_min_iff, and_comm]
  rw [← sum_filter, hr, ← Finset.sum_div, ← geom_sum_mul, show (3 : ℝ) - 1 = 2 by norm_num]
  ring

/-- Mass at or before the cutoff costs at most one half per unit. -/
theorem digit_mass_weight_le_half {X p : ℕ} (hp : p ≤ X) :
    (∑ n ∈ range X, if n < p then (3 : ℝ) ^ n / 3 ^ p else 0) ≤ 1 / 2 := by
  rw [digit_mass_weight, min_eq_left hp]
  field_simp
  linarith

/-- Mass beyond the cutoff is discounted geometrically. -/
theorem digit_mass_weight_le_tail {X p : ℕ} (hp : X < p) :
    (∑ n ∈ range X, if n < p then (3 : ℝ) ^ n / 3 ^ p else 0) ≤
      3 ^ X / (2 * 3 ^ p) := by
  rw [digit_mass_weight, min_eq_right hp.le]
  exact div_le_div_of_nonneg_right (by linarith) (by positivity)

/-- Theorem 4.3 for a finite set of places. Multiplicities need no digit bound. -/
theorem digit_mass_sum_le (X : ℕ) (s : Finset ℕ) (μ : ℕ → ℕ) :
    (∑ n ∈ range X, ∑ p ∈ s, (μ p : ℝ) * (if n < p then 3 ^ n / 3 ^ p else 0)) ≤
      (∑ p ∈ s with p ≤ X, (μ p : ℝ)) / 2 +
      (∑ p ∈ s with X < p, (μ p : ℝ) * (3 ^ X / 3 ^ p)) / 2 := by
  rw [sum_comm, Finset.sum_div, Finset.sum_div, sum_filter, sum_filter, ← sum_add_distrib]
  refine sum_le_sum fun p _ => ?_
  rw [← mul_sum]
  rcases le_or_gt p X with hp | hp
  · rw [ite_eq_left hp, ite_eq_right (not_lt.mpr hp), add_zero]
    refine (mul_le_mul_of_nonneg_left (digit_mass_weight_le_half hp)
      (Nat.cast_nonneg (μ p))).trans_eq ?_
    ring
  · rw [ite_eq_right (not_le.mpr hp), ite_eq_left hp, zero_add]
    refine (mul_le_mul_of_nonneg_left (digit_mass_weight_le_tail hp)
      (Nat.cast_nonneg (μ p))).trans_eq ?_
    ring

/-- Theorem 4.3, finite-support version of the circle-distance estimate.
At shift `n`, every term from a place `p ≤ n` contributes an integer. -/
theorem turn_sum_le_digit_mass (X : ℕ) (s : Finset ℕ) (ν μ : ℕ → ℕ)
    (hν : ∀ p ∈ s, ν p ≤ μ p) :
    (∑ n ∈ range X, turnDistance (3 ^ n * ∑ p ∈ s, (ν p : ℝ) / 3 ^ p)) ≤
      (∑ p ∈ s with p ≤ X, (μ p : ℝ)) / 2 +
      (∑ p ∈ s with X < p, (μ p : ℝ) * (3 ^ X / 3 ^ p)) / 2 := by
  refine le_trans (sum_le_sum fun n _ => ?_) (digit_mass_sum_le X s μ)
  let q (p : ℕ) : ℤ := if n < p then 0 else (ν p : ℤ) * 3 ^ (n - p)
  refine (round_le _ (∑ p ∈ s, q p)).trans ?_
  rw [mul_sum, Int.cast_sum, ← sum_sub_distrib]
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun p hp => ?_)
  unfold q
  by_cases h : n < p
  · simp only [ite_eq_left h, Int.cast_zero, sub_zero, abs_of_nonneg (by positivity :
      0 ≤ (3 : ℝ) ^ n * (ν p / 3 ^ p))]
    rw [mul_div_left_comm]
    exact mul_le_mul_of_nonneg_right (by exact_mod_cast hν p hp) (by positivity)
  · simp only [ite_eq_right h, Int.cast_mul, Int.cast_pow, Int.cast_natCast, Int.cast_ofNat,
      mul_zero]
    rw [show (3 : ℝ) ^ n * (ν p / 3 ^ p) = ν p * 3 ^ (n - p) by
      rw [pow_sub₀ _ (by norm_num) (le_of_not_gt h)]
      ring, sub_self, abs_zero]

end NormalityChecker.Phase79GridRuns
