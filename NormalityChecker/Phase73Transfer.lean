module

public import NormalityChecker.Phase70Odd
public import Mathlib.Order.LiminfLimsup
public import Mathlib.Data.EReal.Basic

/-!
# The fivefold transfer on ordinary ternary prefixes

All digit indices are one-based. The cut before digit `j+1` is numbered `j`.
The floor argument works even for negative numbers and terminating expansions.
-/

@[expose] public section

open Finset Real Filter NormalityChecker.Phase70Odd
open scoped Classical

namespace NormalityChecker.Phase73Transfer

/-- Exactly 002, 022, 220, 200 and 111. -/
def Good (d e f : ℤ) : Prop :=
  (d = 0 ∧ e = 0 ∧ f = 2) ∨ (d = 0 ∧ e = 2 ∧ f = 2) ∨
  (d = 2 ∧ e = 2 ∧ f = 0) ∨ (d = 2 ∧ e = 0 ∧ f = 0) ∨
  (d = 1 ∧ e = 1 ∧ f = 1)

/-- Bad triples wholly inside the first N fractional trits. -/
noncomputable def Dcount (x : ℝ) (N : ℕ) : ℕ :=
  ((range (N - 2)).filter fun j =>
    ¬ Good (trit x (j + 1)) (trit x (j + 2)) (trit x (j + 3))).card

noncomputable def cut (x : ℝ) (j : ℕ) : ℤ := ⌊(3 : ℝ) ^ j * x⌋

theorem digit_at (x : ℝ) (j : ℕ) : trit x (j + 1) = cut x (j + 1) - 3 * cut x j := by
  rw [trit, Nat.add_sub_cancel]
  rfl

/-- An even sum of floors gives the exact floor at the mean. -/
theorem mean_floor (u v : ℝ) (h : 2 ∣ ⌊u⌋ + ⌊v⌋) :
    2 * ⌊(u + v) / 2⌋ = ⌊u⌋ + ⌊v⌋ := by
  obtain ⟨k, hk⟩ := h
  have hk' : (⌊u⌋ : ℝ) + ⌊v⌋ = 2 * k := by exact_mod_cast hk
  have hfloor : ⌊(u + v) / 2⌋ = k := by
    apply Int.floor_eq_iff.mpr
    constructor
    · linarith [Int.floor_le u, Int.floor_le v]
    · linarith [Int.lt_floor_add_one u, Int.lt_floor_add_one v]
  rw [hfloor, hk]

/-- The even pair sum includes both the even-even and odd-odd cases. -/
theorem pair_lift (x : ℝ) (j : ℕ) (h : 2 ∣ trit x (j + 1) + trit x (j + 2)) :
    2 * cut (5 * x) j = cut x j + cut x (j + 2) := by
  rw [digit_at, digit_at x (j + 1)] at h
  obtain ⟨k, hk⟩ := h
  have he : 2 ∣ cut x j + cut x (j + 2) := by
    exact ⟨k + 2 * cut x j + cut x (j + 1), by linarith⟩
  unfold cut at *
  rw [show (3 : ℝ) ^ j * (5 * x) = (3 ^ j * x + 3 ^ (j + 2) * x) / 2 by
    rw [pow_add]; ring]
  exact mean_floor _ _ he

theorem good_middle (x : ℝ) (j : ℕ)
    (h : Good (trit x (j + 1)) (trit x (j + 2)) (trit x (j + 3))) :
    trit (5 * x) (j + 1) = 1 := by
  unfold Good at h
  have hp : 2 ∣ trit x (j + 1) + trit x (j + 2) := by
    rcases h with h|h|h|h|h <;> simp [h.1, h.2.1]
  have hq : 2 ∣ trit x (j + 2) + trit x (j + 3) := by
    rcases h with h|h|h|h|h <;> simp [h.2.1, h.2.2]
  have h₀ := pair_lift x j hp
  have h₁ := pair_lift x (j + 1) hq
  have h₂ : trit x (j + 1) + trit x (j + 3) = 2 := by omega
  rw [digit_at, digit_at x (j + 2)] at h₂
  rw [digit_at]
  linarith only [h₀, h₁, h₂]

/-- Multiplication by five, including the empty and short prefixes. -/
theorem transfer (x : ℝ) (N : ℕ) : Tcount (5 * x) (N - 2) ≤ Dcount x N := by
  have hi : Icc 1 (N - 2) = (range (N - 2)).map (addRightEmbedding 1) := by
    ext i
    simp only [mem_Icc, Finset.mem_map, mem_range, addRightEmbedding_apply]
    constructor
    · intro h
      exact ⟨i - 1, by omega, by omega⟩
    · rintro ⟨k, hk, rfl⟩
      omega
  rw [Tcount, hi, filter_map, card_map, Dcount]
  apply card_le_card
  intro j hj
  obtain ⟨hj, hm⟩ := mem_filter.mp hj
  exact mem_filter.mpr ⟨hj, fun hg => hm (good_middle x j hg)⟩

theorem scaled_eq (x : ℝ) (a b : ℤ) (hx : x ^ 2 = a * x + b) :
    (5 * x) ^ 2 = ((5 * a : ℤ) : ℝ) * (5 * x) + ((25 * b : ℤ) : ℝ) := by
  push_cast
  linear_combination 25 * hx

/-- The exact Phase 70 bound, with the nonmiddle count replaced by D. -/
theorem finite_bound (x : ℝ) (a b : ℤ) (hx : x ^ 2 = a * x + b) (N : ℕ) :
    4 * ((N - 2 : ℕ) : ℝ) ≤ 4 * (Dcount x N : ℝ) ^ 2 +
      4 * (1 + |2 * (⌊5 * x⌋ : ℝ) + 1| + |5 * (a : ℝ)|) * Dcount x N +
      5 + |4 * (5 * x) - 2 * (5 * a)| := by
  have h := odd_bound (5 * x) (5 * a) (25 * b) (scaled_eq x a b hx) (N - 2)
  push_cast at h
  refine h.trans ?_
  have ht := transfer x N
  gcongr

/-- A convenient uniform endpoint allowance for the square-root form. -/
noncomputable def loss (x : ℝ) (a : ℤ) : ℝ :=
  1 + |2 * (⌊5 * x⌋ : ℝ) + 1| + |5 * (a : ℝ)| +
    √(13 + |4 * (5 * x) - 2 * (5 * a)|)

theorem sqrt_bound (x : ℝ) (a b : ℤ) (hx : x ^ 2 = a * x + b) (N : ℕ) :
    √(N : ℝ) ≤ (Dcount x N : ℝ) + loss x a := by
  let A : ℝ := 1 + |2 * (⌊5 * x⌋ : ℝ) + 1| + |5 * (a : ℝ)|
  let B : ℝ := 13 + |4 * (5 * x) - 2 * (5 * a)|
  have hA : 0 ≤ A := by unfold A; positivity
  have hB : 0 ≤ B := by unfold B; positivity
  have hN : (N : ℝ) ≤ ((N - 2 : ℕ) : ℝ) + 2 := by exact_mod_cast (by omega : N ≤ N - 2 + 2)
  have hf : (N : ℝ) ≤ (Dcount x N : ℝ) ^ 2 + A * Dcount x N + B / 4 := by
    unfold A B
    linarith [finite_bound x a b hx N]
  change √(N : ℝ) ≤ (Dcount x N : ℝ) + (A + √B)
  apply Real.sqrt_le_iff.mpr
  refine ⟨by positivity, ?_⟩
  nlinarith [Real.sq_sqrt hB, Real.sqrt_nonneg B,
    mul_nonneg hA (Nat.cast_nonneg (α := ℝ) (Dcount x N))]

/-- The extended real formulation also covers divergence to positive infinity. -/
theorem liminf_of_sqrt (u : ℕ → ℝ) (q C : ℝ)
    (h : ∀ N : ℕ, q * √(N : ℝ) ≤ u N + C) :
    (q : EReal) ≤ liminf (fun N : ℕ => ((u N / √(N : ℝ) : ℝ) : EReal)) atTop := by
  apply le_of_forall_lt_imp_le_of_dense
  intro r hr
  induction r using EReal.rec with
  | bot => exact bot_le
  | top => exact absurd hr (not_lt.mpr le_top)
  | coe r =>
    rw [EReal.coe_lt_coe_iff] at hr
    have hε : 0 < q - r := sub_pos.mpr hr
    refine le_liminf_of_le (by isBoundedDefault) ?_
    rw [eventually_atTop]
    refine ⟨⌈(C / (q - r)) ^ 2⌉₊ + 1, fun N hN => ?_⟩
    have hpos : 0 < (N : ℝ) := by exact_mod_cast (by omega : 0 < N)
    have hsq : (C / (q - r)) ^ 2 ≤ (N : ℝ) :=
      (Nat.le_ceil _).trans (Nat.cast_le.mpr (by omega))
    have hC : C / (q - r) ≤ √(N : ℝ) := by
      have ht := Real.sqrt_le_sqrt hsq
      rw [Real.sqrt_sq_eq_abs] at ht
      exact (le_abs_self _).trans ht
    rw [EReal.coe_le_coe_iff, le_div_iff₀ (Real.sqrt_pos.mpr hpos)]
    linarith [(div_le_iff₀ hε).mp hC, h N]

theorem liminf_D (x : ℝ) (a b : ℤ) (hx : x ^ 2 = a * x + b) :
    (1 : EReal) ≤ liminf
      (fun N : ℕ => (((Dcount x N : ℝ) / √(N : ℝ) : ℝ) : EReal)) atTop := by
  simpa using liminf_of_sqrt (fun N => (Dcount x N : ℝ)) 1 (loss x a)
    (fun N => by simpa using sqrt_bound x a b hx N)

end NormalityChecker.Phase73Transfer
