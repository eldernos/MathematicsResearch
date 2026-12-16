module

public import NormalityChecker.Phase73Graph

/-! # The universal coefficient cannot exceed seven, independently of any table. -/

@[expose] public section

open Finset Real NormalityChecker.Phase70Cosine
open scoped Classical

namespace NormalityChecker.Phase73Transfer

theorem quarter_frac (j : ℕ) :
    frac (1/4) j = 1/4 ∨ frac (1/4) j = 3/4 := by
  induction j with
  | zero =>
    left
    rw [frac, pow_zero, one_mul, Int.fract_eq_self]
    norm_num
  | succ j ih =>
    rw [frac_succ]
    rcases ih with h|h
    · right
      rw [h, (trit_zero_iff _ _).mpr (by rw [h]; norm_num)]
      norm_num
    · left
      rw [h, (trit_two_iff _ _).mpr (by rw [h]; norm_num)]
      norm_num

theorem quarter_pair (j : ℕ) :
    (trit (1/4) j = 0 ∧ trit (1/4) (j+1) = 2) ∨
    (trit (1/4) j = 2 ∧ trit (1/4) (j+1) = 0) := by
  rcases quarter_frac j with h|h
  · have hd := (trit_zero_iff (1/4) j).mpr (by rw [h]; norm_num)
    exact Or.inl ⟨hd, (trit_two_iff _ _).mpr (by rw [frac_succ, h, hd]; norm_num)⟩
  · have hd := (trit_two_iff (1/4) j).mpr (by rw [h]; norm_num)
    exact Or.inr ⟨hd, (trit_zero_iff _ _).mpr (by rw [frac_succ, h, hd]; norm_num)⟩

theorem quarter_cos (j : ℕ) : cs (1/4) j = 0 := by
  induction j with
  | zero =>
    rw [cs, pow_zero, one_mul, show 2 * π * (1/4) = π / 2 by ring, cos_pi_div_two]
  | succ j ih => rw [cs_succ, ih, T]; norm_num

theorem quarter_counts (N : ℕ) :
    C (1/4) 1 N = 0 ∧ Dcount (1/4) N = N - 2 ∧ Phi (1/4) N = 7 * N := by
  refine ⟨?_, ?_, ?_⟩
  · rw [C, card_eq_zero, filter_eq_empty_iff]
    intro j _
    have := quarter_pair j
    omega
  · rw [Dcount_eq, filter_true_of_mem, card_range]
    intro j _
    unfold BadAt Good
    rcases quarter_pair j with ⟨ha,hb⟩ | ⟨ha,hb⟩ <;>
      rcases quarter_pair (j+1) with ⟨hc,hd⟩ | ⟨hc,hd⟩ <;>
      simp only [ha, hb, hd] <;> omega
  · have ht (j : ℕ) : pay (cs (1/4) j) = 7 := by rw [quarter_cos, pay, T₂]; norm_num
    simp only [Phi, ht, sum_const, card_range, nsmul_eq_mul]
    ring

/-- For any fixed real endpoint allowance and the given weights, a bound at
every real x and every length forces the coefficient to be at most seven. -/
theorem sharp (k B : ℝ)
    (hb : ∀ (x : ℝ) (N : ℕ), k * Dcount x N - B ≤ Phi x N + 225 * C x 1 N) :
    k ≤ 7 := by
  by_contra! hk
  obtain ⟨n, hn⟩ := exists_nat_gt ((B + 14) / (k - 7))
  have ht := hb (1/4) (n+2)
  obtain ⟨hC, hD, hP⟩ := quarter_counts (n+2)
  rw [hC, hD, hP, Nat.add_sub_cancel] at ht
  push_cast at ht
  linarith [(div_lt_iff₀ (by linarith : 0 < k - 7)).mp hn]

end NormalityChecker.Phase73Transfer
