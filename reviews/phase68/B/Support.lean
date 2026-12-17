import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.NumberTheory.Real.Irrational
import Mathlib.Tactic

/-!
# Phase 68 · S2 lower bounds from balanced ternary support

Brief §5 S2. For real `y` put `R_j = ⌊3^j y + 1/2⌋`, `r_j = ‖3^j y‖`,
`w_{j+1} = R_{j+1} - 3 R_j ∈ {-1, 0, 1}` and `W(N) = ∑_{j<N} |w_{j+1}|`. Then for every `N`
(and on every band `[a, m)`)

* `V_{0,N} = ∑_{j<N} |sin(π 3^j y)| ≥ W(N)/√2 - (1/√2 - 1/2)`,
* `B_{0,N} = ∑_{j<N} sin²(π 3^j y) ≥ W(N)/2 - 1/4`.

Irrationality is not needed for these two bounds. The proof peels indices from the left:
a non-low index (`w = 0` or `r ≥ 1/4`) pays for itself, a low index (`w ≠ 0`, `r < 1/4`) is
paired with its successor (`r_{j+1} = 1 - 3 r_j > 1/4`), and the additive constant is spent at
most once, on a low index whose partner falls outside the band.

Consequence (irrational `y`): if `W(N)/√2 - |S_{0,N}|` is unbounded above, ordinary ternary
digit `1` occurs infinitely often.

Sharpness witnesses, finite normalisation counterexamples and the `0/2`-switch identity of the
original draft were removed from this file (see `Support.md`).
-/

namespace Phase68.Support

open scoped BigOperators
open Finset

noncomputable section

/-! ## 1. Core observables and balanced ternary normalizations -/

/-- Signed lacunary sine observable `u_j(y) = sin(π 3^j y)`. -/
def u (y : ℝ) (j : ℕ) : ℝ :=
  Real.sin (Real.pi * (3 : ℝ) ^ j * y)

/-- Signed trigonometric sum `S_{a,m}(y) = ∑_{a ≤ j < m} u_j(y)`. -/
def SBand (y : ℝ) (a m : ℕ) : ℝ :=
  ∑ j ∈ Ico a m, u y j

/-- Unsigned trigonometric mass `V_{a,m}(y) = ∑_{a ≤ j < m} |u_j(y)|`. -/
def VBand (y : ℝ) (a m : ℕ) : ℝ :=
  ∑ j ∈ Ico a m, |u y j|

/-- Squared trigonometric mass `B_{a,m}(y) = ∑_{a ≤ j < m} u_j(y)^2`. -/
def BBand (y : ℝ) (a m : ℕ) : ℝ :=
  ∑ j ∈ Ico a m, (u y j) ^ 2

/-- Prefix signed sum `S_{0,N}(y)`. -/
def S0 (y : ℝ) (N : ℕ) : ℝ :=
  ∑ j ∈ range N, u y j

/-- Prefix unsigned sum `V_{0,N}(y)`. -/
def V0 (y : ℝ) (N : ℕ) : ℝ :=
  ∑ j ∈ range N, |u y j|

/-- Prefix squared sum `B_{0,N}(y)`. -/
def B0 (y : ℝ) (N : ℕ) : ℝ :=
  ∑ j ∈ range N, (u y j) ^ 2

theorem S0_eq_SBand (y : ℝ) (N : ℕ) : S0 y N = SBand y 0 N := by
  simp [S0, SBand]

theorem V0_eq_VBand (y : ℝ) (N : ℕ) : V0 y N = VBand y 0 N := by
  simp [V0, VBand]

theorem B0_eq_BBand (y : ℝ) (N : ℕ) : B0 y N = BBand y 0 N := by
  simp [B0, BBand]

/-- Nearest-integer rounded scaled prefix `R_j(y) = ⌊3^j y + 1/2⌋`. -/
def R (y : ℝ) (j : ℕ) : ℤ :=
  ⌊(3 : ℝ) ^ j * y + 1 / 2⌋

/-- Signed rounding error `3^j y - R_j(y) ∈ [-1/2, 1/2)`. -/
def signedErr (y : ℝ) (j : ℕ) : ℝ :=
  (3 : ℝ) ^ j * y - (R y j : ℝ)

/-- Distance to the nearest integer `r_j(y) = |3^j y - R_j(y)| = ‖3^j y‖`. -/
def r (y : ℝ) (j : ℕ) : ℝ :=
  |(3 : ℝ) ^ j * y - (R y j : ℝ)|

/-- Balanced ternary digit sequence:
`w y 0 = R_0(y)` is the integer-part rounding at index `0`, and
`w y (j + 1) = R_{j+1}(y) - 3 R_j(y)` for `j ≥ 0` are the fractional corrections. -/
def w (y : ℝ) : ℕ → ℤ
  | 0 => R y 0
  | j + 1 => R y (j + 1) - 3 * R y j

theorem w_zero (y : ℝ) : w y 0 = R y 0 := rfl

theorem w_succ (y : ℝ) (j : ℕ) : w y (j + 1) = R y (j + 1) - 3 * R y j := rfl

/-- Balanced ternary support weight on `[a, m)`: `W_{a,m}(y) = ∑_{a ≤ j < m} |w_{j+1}(y)|`. -/
def WBand (y : ℝ) (a m : ℕ) : ℝ :=
  ∑ j ∈ Ico a m, |(w y (j + 1) : ℝ)|

/-- S2 fractional prefix support `W(N) = ∑_{j < N} |w_{j+1}(y)|`. -/
def W (y : ℝ) (N : ℕ) : ℝ :=
  ∑ j ∈ range N, |(w y (j + 1) : ℝ)|

/-- One-based fractional support `W_*(N) = ∑_{1 ≤ k ≤ N} |w_k(y)|` used in Phases 65–67. -/
def WStar (y : ℝ) (N : ℕ) : ℝ :=
  ∑ k ∈ Icc 1 N, |(w y k : ℝ)|

/-- Initialized support `W_init(N) = ∑_{0 ≤ k ≤ N} |w_k(y)| = |R_0(y)| + W_*(N)` used in
Phase 65 and Phase 67 carry walls. -/
def WInit (y : ℝ) (N : ℕ) : ℝ :=
  ∑ k ∈ range (N + 1), |(w y k : ℝ)|

/-- Ordinary base-3 fractional digit at one-based place `j + 1`:
`d_{j+1}(y; 3) = ⌊3^{j+1} y⌋ - 3 ⌊3^j y⌋`. -/
def trit (y : ℝ) (j : ℕ) : ℤ :=
  ⌊(3 : ℝ) ^ (j + 1) * y⌋ - 3 * ⌊(3 : ℝ) ^ j * y⌋

/-- Nearest-integer carry bit `c_j(y) = R_j(y) - ⌊3^j y⌋ ∈ {0, 1}`. -/
def roundCarry (y : ℝ) (j : ℕ) : ℤ :=
  R y j - ⌊(3 : ℝ) ^ j * y⌋

theorem W_eq_WBand (y : ℝ) (N : ℕ) : W y N = WBand y 0 N := by
  simp [W, WBand]

private theorem Ico_zero_eq_range' (N : ℕ) : Ico 0 N = range N := by
  simp

theorem W_eq_WStar (y : ℝ) (N : ℕ) : W y N = WStar y N := by
  induction N with
  | zero =>
    simp [W, WStar]
  | succ n ih =>
    have hIcc : Icc 1 (n + 1) = insert (n + 1) (Icc 1 n) := by
      ext k
      simp only [mem_Icc, mem_insert]
      omega
    have hnotmem : n + 1 ∉ Icc 1 n := by
      simp only [mem_Icc]
      omega
    rw [W, sum_range_succ, ← W, ih]
    conv_rhs => rw [WStar, hIcc, sum_insert hnotmem]
    unfold WStar
    ring

theorem WInit_eq_abs_R_zero_add_W (y : ℝ) (N : ℕ) :
    WInit y N = |(R y 0 : ℝ)| + W y N := by
  unfold WInit W
  rw [sum_range_succ']
  simp [add_comm, w_zero]

/-! ## 2. Rounding error, nearest-integer distance, and sine reduction -/

theorem signedErr_bounds (y : ℝ) (j : ℕ) :
    -(1 / 2 : ℝ) ≤ signedErr y j ∧ signedErr y j < 1 / 2 := by
  unfold signedErr R
  have hle : ((⌊(3 : ℝ) ^ j * y + 1 / 2⌋ : ℤ) : ℝ) ≤ (3 : ℝ) ^ j * y + 1 / 2 :=
    Int.floor_le _
  have hlt : (3 : ℝ) ^ j * y + 1 / 2 < ((⌊(3 : ℝ) ^ j * y + 1 / 2⌋ : ℤ) : ℝ) + 1 :=
    Int.lt_floor_add_one _
  constructor <;> linarith

theorem r_eq_abs_signedErr (y : ℝ) (j : ℕ) : r y j = |signedErr y j| := rfl

theorem r_nonneg (y : ℝ) (j : ℕ) : 0 ≤ r y j :=
  abs_nonneg _

theorem r_le_half (y : ℝ) (j : ℕ) : r y j ≤ 1 / 2 := by
  rw [r_eq_abs_signedErr, abs_le]
  have hb := signedErr_bounds y j
  constructor <;> linarith

theorem scaled_irrational {y : ℝ} (hy : Irrational y) (j : ℕ) :
    Irrational ((3 : ℝ) ^ j * y) := by
  have h := hy.natCast_mul (m := 3 ^ j) (by positivity)
  push_cast at h
  exact h

theorem r_lt_half_of_irrational {y : ℝ} (hy : Irrational y) (j : ℕ) :
    r y j < 1 / 2 := by
  have hle := r_le_half y j
  refine lt_of_le_of_ne hle ?_
  intro heq
  have hb := signedErr_bounds y j
  rw [r_eq_abs_signedErr] at heq
  have herr : signedErr y j = -(1 / 2 : ℝ) := by
    rcases abs_cases (signedErr y j) with ⟨h1, _⟩ | ⟨h1, _⟩ <;> linarith
  unfold signedErr at herr
  have hrat : (3 : ℝ) ^ j * y = (((2 * R y j - 1 : ℤ) : ℚ) / 2 : ℚ) := by
    push_cast
    linarith
  exact scaled_irrational hy j ⟨((2 * R y j - 1 : ℤ) : ℚ) / 2, hrat.symm⟩

theorem r_le_abs_sub_int (y : ℝ) (j : ℕ) (k : ℤ) :
    r y j ≤ |(3 : ℝ) ^ j * y - (k : ℝ)| := by
  by_cases hk : k = R y j
  · subst hk; exact le_rfl
  · have hdiff : (1 : ℝ) ≤ |(R y j : ℝ) - (k : ℝ)| := by
      have hne : R y j - k ≠ 0 := sub_ne_zero.mpr (Ne.symm hk)
      have habs : (1 : ℤ) ≤ |R y j - k| := Int.one_le_abs hne
      have hcast : ((1 : ℤ) : ℝ) ≤ ((|R y j - k| : ℤ) : ℝ) := by exact_mod_cast habs
      simpa [Int.cast_abs, Int.cast_sub] using hcast
    have hrh : r y j ≤ 1 / 2 := r_le_half y j
    have htri : |(R y j : ℝ) - (k : ℝ)| ≤
        |(3 : ℝ) ^ j * y - (k : ℝ)| + |(3 : ℝ) ^ j * y - (R y j : ℝ)| := by
      have h1 : (R y j : ℝ) - (k : ℝ) =
          ((3 : ℝ) ^ j * y - (k : ℝ)) - ((3 : ℝ) ^ j * y - (R y j : ℝ)) := by ring
      rw [h1]
      exact abs_sub _ _
    unfold r at hrh ⊢
    linarith

theorem r_eq_ciInf (y : ℝ) (j : ℕ) :
    r y j = ⨅ k : ℤ, |(3 : ℝ) ^ j * y - (k : ℝ)| := by
  apply le_antisymm
  · exact le_ciInf (r_le_abs_sub_int y j)
  · exact ciInf_le ⟨0, Set.forall_mem_range.mpr fun _ => abs_nonneg _⟩ (R y j)

theorem abs_u_eq_sin_pi_r (y : ℝ) (j : ℕ) :
    |u y j| = Real.sin (Real.pi * r y j) := by
  have hsplit : Real.pi * (3 : ℝ) ^ j * y =
      Real.pi * signedErr y j + (R y j : ℝ) * Real.pi := by
    unfold signedErr
    ring
  unfold u
  rw [hsplit, Real.sin_add_int_mul_pi, abs_mul, abs_zpow, abs_neg, abs_one, one_zpow, one_mul]
  have hr0 : 0 ≤ Real.pi * r y j := mul_nonneg Real.pi_pos.le (r_nonneg y j)
  have hr1 : Real.pi * r y j ≤ Real.pi := by
    have := r_le_half y j
    nlinarith [Real.pi_pos]
  have hsin_nonneg : 0 ≤ Real.sin (Real.pi * r y j) :=
    Real.sin_nonneg_of_nonneg_of_le_pi hr0 hr1
  rcases le_total 0 (signedErr y j) with hpos | hneg
  · have hr : r y j = signedErr y j := abs_of_nonneg hpos
    rw [hr] at hsin_nonneg ⊢
    exact abs_of_nonneg hsin_nonneg
  · have hr : r y j = -signedErr y j := abs_of_nonpos hneg
    have hneg_arg : Real.pi * signedErr y j = -(Real.pi * r y j) := by rw [hr]; ring
    rw [hneg_arg, Real.sin_neg, abs_neg]
    exact abs_of_nonneg hsin_nonneg

theorem sq_u_eq_sin_sq_pi_r (y : ℝ) (j : ℕ) :
    (u y j) ^ 2 = (Real.sin (Real.pi * r y j)) ^ 2 := by
  rw [← sq_abs (u y j), abs_u_eq_sin_pi_r]

theorem sq_u_eq_one_sub_cos_div_two (y : ℝ) (j : ℕ) :
    (u y j) ^ 2 = (1 - Real.cos (2 * Real.pi * (3 : ℝ) ^ j * y)) / 2 := by
  unfold u
  have harg : 2 * Real.pi * (3 : ℝ) ^ j * y = 2 * (Real.pi * (3 : ℝ) ^ j * y) := by ring
  rw [harg, Real.cos_two_mul]
  have hsc := Real.sin_sq_add_cos_sq (Real.pi * (3 : ℝ) ^ j * y)
  linarith

theorem BBand_eq_cos_sum (y : ℝ) (a m : ℕ) :
    BBand y a m =
      ∑ j ∈ Ico a m, (1 - Real.cos (2 * Real.pi * (3 : ℝ) ^ j * y)) / 2 := by
  unfold BBand
  exact sum_congr rfl fun j _ => sq_u_eq_one_sub_cos_div_two y j

/-! ## 3. Classification of balanced corrections and non-overlapping low pairs -/

theorem w_succ_eq_floor (y : ℝ) (j : ℕ) :
    w y (j + 1) = ⌊3 * signedErr y j + 1 / 2⌋ := by
  rw [w_succ]
  unfold signedErr
  nth_rw 1 [R]
  have hrew : (3 : ℝ) ^ (j + 1) * y + 1 / 2 =
      (3 * ((3 : ℝ) ^ j * y - (R y j : ℝ)) + 1 / 2) + ((3 * R y j : ℤ) : ℝ) := by
    push_cast
    ring
  rw [hrew, Int.floor_add_intCast]
  omega

theorem w_succ_eq_neg_one_iff (y : ℝ) (j : ℕ) :
    w y (j + 1) = -1 ↔ signedErr y j < -(1 / 6 : ℝ) := by
  rw [w_succ_eq_floor, Int.floor_eq_iff]
  have hb := signedErr_bounds y j
  norm_num
  constructor
  · intro h; linarith
  · intro h; constructor <;> linarith

theorem w_succ_eq_zero_iff (y : ℝ) (j : ℕ) :
    w y (j + 1) = 0 ↔ -(1 / 6 : ℝ) ≤ signedErr y j ∧ signedErr y j < 1 / 6 := by
  rw [w_succ_eq_floor, Int.floor_eq_iff]
  norm_num
  constructor
  · intro h; constructor <;> linarith
  · intro h; constructor <;> linarith

theorem w_succ_eq_one_iff (y : ℝ) (j : ℕ) :
    w y (j + 1) = 1 ↔ (1 / 6 : ℝ) ≤ signedErr y j := by
  rw [w_succ_eq_floor, Int.floor_eq_iff]
  have hb := signedErr_bounds y j
  norm_num
  constructor
  · intro h; linarith
  · intro h; constructor <;> linarith

theorem w_succ_mem (y : ℝ) (j : ℕ) :
    w y (j + 1) = -1 ∨ w y (j + 1) = 0 ∨ w y (j + 1) = 1 := by
  by_cases h1 : signedErr y j < -(1 / 6 : ℝ)
  · exact Or.inl ((w_succ_eq_neg_one_iff y j).mpr h1)
  · by_cases h2 : signedErr y j < 1 / 6
    · exact Or.inr (Or.inl ((w_succ_eq_zero_iff y j).mpr ⟨not_lt.mp h1, h2⟩))
    · exact Or.inr (Or.inr ((w_succ_eq_one_iff y j).mpr (not_lt.mp h2)))

theorem abs_w_succ_eq_one_of_ne_zero {y : ℝ} {j : ℕ} (hw : w y (j + 1) ≠ 0) :
    |(w y (j + 1) : ℝ)| = 1 := by
  rcases w_succ_mem y j with h | h | h
  · rw [h]; norm_num
  · exact absurd h hw
  · rw [h]; norm_num

theorem abs_w_succ_le_one (y : ℝ) (j : ℕ) :
    |(w y (j + 1) : ℝ)| ≤ 1 := by
  rcases w_succ_mem y j with h | h | h <;> (rw [h]; norm_num)

theorem WBand_eq_card_support (y : ℝ) (a m : ℕ) :
    WBand y a m = (((Ico a m).filter fun j => w y (j + 1) ≠ 0).card : ℝ) := by
  unfold WBand
  rw [card_filter]
  push_cast
  refine sum_congr rfl fun j _ => ?_
  by_cases hw : w y (j + 1) = 0
  · simp [hw]
  · rw [if_pos hw, abs_w_succ_eq_one_of_ne_zero hw]

theorem W_eq_card_support (y : ℝ) (N : ℕ) :
    W y N = (((range N).filter fun j => w y (j + 1) ≠ 0).card : ℝ) := by
  rw [W_eq_WBand, WBand_eq_card_support, Ico_zero_eq_range']

theorem r_ge_one_sixth_of_w_ne_zero {y : ℝ} {j : ℕ} (hw : w y (j + 1) ≠ 0) :
    (1 / 6 : ℝ) ≤ r y j := by
  rw [r_eq_abs_signedErr]
  rcases w_succ_mem y j with h | h | h
  · have hlt := (w_succ_eq_neg_one_iff y j).mp h
    rw [abs_of_neg (by linarith)]
    linarith
  · exact absurd h hw
  · have hge := (w_succ_eq_one_iff y j).mp h
    rw [abs_of_nonneg (by linarith)]
    exact hge

theorem w_ne_zero_of_one_sixth_lt_r {y : ℝ} {j : ℕ} (hr : (1 / 6 : ℝ) < r y j) :
    w y (j + 1) ≠ 0 := by
  intro hw
  have hz := (w_succ_eq_zero_iff y j).mp hw
  rw [r_eq_abs_signedErr] at hr
  rcases abs_cases (signedErr y j) with ⟨_, _⟩ | ⟨_, _⟩ <;> linarith

theorem irrational_r_ne_one_sixth {y : ℝ} (hy : Irrational y) (j : ℕ) :
    r y j ≠ 1 / 6 := by
  intro heq
  rw [r_eq_abs_signedErr] at heq
  rcases eq_or_eq_neg_of_abs_eq heq with herr | herr
  · unfold signedErr at herr
    have hrat : (3 : ℝ) ^ j * y = (((6 * R y j + 1 : ℤ) : ℚ) / 6 : ℚ) := by
      push_cast; linarith
    exact scaled_irrational hy j ⟨((6 * R y j + 1 : ℤ) : ℚ) / 6, hrat.symm⟩
  · unfold signedErr at herr
    have hrat : (3 : ℝ) ^ j * y = (((6 * R y j - 1 : ℤ) : ℚ) / 6 : ℚ) := by
      push_cast; linarith
    exact scaled_irrational hy j ⟨((6 * R y j - 1 : ℤ) : ℚ) / 6, hrat.symm⟩

theorem w_ne_zero_iff_one_sixth_lt_r_of_irrational {y : ℝ} (hy : Irrational y) (j : ℕ) :
    w y (j + 1) ≠ 0 ↔ (1 / 6 : ℝ) < r y j := by
  constructor
  · intro hw
    exact lt_of_le_of_ne (r_ge_one_sixth_of_w_ne_zero hw) (irrational_r_ne_one_sixth hy j).symm
  · exact w_ne_zero_of_one_sixth_lt_r

/-- Rational boundary asymmetry at `r_0 = 1/6`: `+1/6` triggers `w_1 = 1`, whereas `-1/6` gives `w_1 = 0`. -/
theorem rational_boundary_one_sixth :
    (r (1 / 6 : ℝ) 0 = 1 / 6 ∧ w (1 / 6 : ℝ) 1 = 1) ∧
    (r (-(1 / 6 : ℝ)) 0 = 1 / 6 ∧ w (-(1 / 6 : ℝ)) 1 = 0) := by
  have hRpos0 : R (1 / 6 : ℝ) 0 = 0 := by
    unfold R; rw [Int.floor_eq_iff]; norm_num
  have hRpos1 : R (1 / 6 : ℝ) 1 = 1 := by
    unfold R; rw [Int.floor_eq_iff]; norm_num
  have hRneg0 : R (-(1 / 6 : ℝ)) 0 = 0 := by
    unfold R; rw [Int.floor_eq_iff]; norm_num
  have hRneg1 : R (-(1 / 6 : ℝ)) 1 = 0 := by
    unfold R; rw [Int.floor_eq_iff]; norm_num
  refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩⟩
  · unfold r; rw [hRpos0]; norm_num
  · rw [w_succ, hRpos0, hRpos1]; norm_num
  · unfold r; rw [hRneg0]; norm_num
  · rw [w_succ, hRneg0, hRneg1]; norm_num

/-- Predicate for an index `j` whose nonzero balanced correction falls in the low interval `r_j < 1/4`
and therefore pairs with `j + 1`. -/
def lowPair (y : ℝ) (j : ℕ) : Prop :=
  w y (j + 1) ≠ 0 ∧ r y j < 1 / 4

theorem lowPair_iff_of_irrational {y : ℝ} (hy : Irrational y) (j : ℕ) :
    lowPair y j ↔ (1 / 6 : ℝ) < r y j ∧ r y j < 1 / 4 := by
  unfold lowPair
  rw [w_ne_zero_iff_one_sixth_lt_r_of_irrational hy]

theorem r_succ_of_lowPair {y : ℝ} {j : ℕ} (hp : lowPair y j) :
    r y (j + 1) = 1 - 3 * r y j ∧ (1 / 4 : ℝ) < r y (j + 1) := by
  rcases hp with ⟨hw, hrlt⟩
  have hrge : (1 / 6 : ℝ) ≤ r y j := r_ge_one_sixth_of_w_ne_zero hw
  have herr_step : signedErr y (j + 1) = 3 * signedErr y j - (w y (j + 1) : ℝ) := by
    unfold signedErr
    rw [w_succ]
    push_cast
    ring
  rcases w_succ_mem y j with h | h | h
  · have hneg : signedErr y j < -(1 / 6 : ℝ) := (w_succ_eq_neg_one_iff y j).mp h
    have hr_val : r y j = -signedErr y j := by
      rw [r_eq_abs_signedErr, abs_of_neg (by linarith)]
    have hnext : signedErr y (j + 1) = 1 - 3 * r y j := by
      rw [herr_step, h, hr_val]; push_cast; ring
    have hpos : 0 < 1 - 3 * r y j := by linarith
    have hr_next : r y (j + 1) = 1 - 3 * r y j := by
      rw [r_eq_abs_signedErr, hnext, abs_of_pos hpos]
    exact ⟨hr_next, by linarith⟩
  · exact absurd h hw
  · have hge : (1 / 6 : ℝ) ≤ signedErr y j := (w_succ_eq_one_iff y j).mp h
    have hr_val : r y j = signedErr y j := by
      rw [r_eq_abs_signedErr, abs_of_nonneg (by linarith)]
    have hnext : signedErr y (j + 1) = -(1 - 3 * r y j) := by
      rw [herr_step, h, hr_val]; push_cast; ring
    have hpos : 0 < 1 - 3 * r y j := by linarith
    have hr_next : r y (j + 1) = 1 - 3 * r y j := by
      rw [r_eq_abs_signedErr, hnext, abs_neg, abs_of_pos hpos]
    exact ⟨hr_next, by linarith⟩

theorem abs_w_succ_succ_of_lowPair {y : ℝ} {j : ℕ} (hp : lowPair y j) :
    |(w y (j + 2) : ℝ)| = 1 := by
  have hgt : (1 / 6 : ℝ) < r y (j + 1) := by
    have := (r_succ_of_lowPair hp).2
    linarith
  exact abs_w_succ_eq_one_of_ne_zero (w_ne_zero_of_one_sixth_lt_r hgt)

/-- Consecutive low-interval pairs never overlap. -/
theorem not_lowPair_succ {y : ℝ} {j : ℕ} (hp : lowPair y j) :
    ¬ lowPair y (j + 1) := by
  intro hp2
  have h1 := (r_succ_of_lowPair hp).2
  have h2 := hp2.2
  linarith

/-! ## 4. Elementary single-term and paired trigonometric inequalities -/

theorem inv_sqrt_two_eq : (1 : ℝ) / Real.sqrt 2 = Real.sqrt 2 / 2 := by
  rw [div_eq_iff (Real.sqrt_ne_zero'.mpr (by norm_num))]
  have hsq : Real.sqrt 2 * Real.sqrt 2 = 2 := Real.mul_self_sqrt (by norm_num)
  linarith

theorem inv_sqrt_two_sub_half_pos : 0 < (1 : ℝ) / Real.sqrt 2 - 1 / 2 := by
  rw [inv_sqrt_two_eq]
  have h1 : (1 : ℝ) < Real.sqrt 2 := by
    rw [← Real.sqrt_one]
    exact Real.sqrt_lt_sqrt (by norm_num) (by norm_num)
  linarith

theorem sin_pi_mono {a b : ℝ} (ha : 0 ≤ a) (hab : a ≤ b) (hb : b ≤ 1 / 2) :
    Real.sin (Real.pi * a) ≤ Real.sin (Real.pi * b) := by
  apply Real.monotoneOn_sin
  · simp only [Set.mem_Icc]
    constructor <;> nlinarith [Real.pi_pos]
  · simp only [Set.mem_Icc]
    constructor <;> nlinarith [Real.pi_pos]
  · nlinarith [Real.pi_pos]

theorem sin_pi_ge_half_of_ge_one_sixth {t : ℝ} (h1 : (1 / 6 : ℝ) ≤ t) (h2 : t ≤ 1 / 2) :
    (1 / 2 : ℝ) ≤ Real.sin (Real.pi * t) := by
  have h := sin_pi_mono (by norm_num) h1 h2
  have heq : Real.pi * (1 / 6 : ℝ) = Real.pi / 6 := by ring
  rw [heq, Real.sin_pi_div_six] at h
  exact h

theorem sin_pi_ge_inv_sqrt_two_of_ge_one_fourth {t : ℝ}
    (h1 : (1 / 4 : ℝ) ≤ t) (h2 : t ≤ 1 / 2) :
    1 / Real.sqrt 2 ≤ Real.sin (Real.pi * t) := by
  have h := sin_pi_mono (by norm_num) h1 h2
  have heq : Real.pi * (1 / 4 : ℝ) = Real.pi / 4 := by ring
  rw [heq, Real.sin_pi_div_four, ← inv_sqrt_two_eq] at h
  exact h

theorem sin_sq_pi_ge_one_fourth_of_ge_one_sixth {t : ℝ}
    (h1 : (1 / 6 : ℝ) ≤ t) (h2 : t ≤ 1 / 2) :
    (1 / 4 : ℝ) ≤ (Real.sin (Real.pi * t)) ^ 2 := by
  have hs := sin_pi_ge_half_of_ge_one_sixth h1 h2
  nlinarith

theorem sin_sq_pi_ge_half_of_ge_one_fourth {t : ℝ}
    (h1 : (1 / 4 : ℝ) ≤ t) (h2 : t ≤ 1 / 2) :
    (1 / 2 : ℝ) ≤ (Real.sin (Real.pi * t)) ^ 2 := by
  have hs := sin_pi_ge_inv_sqrt_two_of_ge_one_fourth h1 h2
  rw [inv_sqrt_two_eq] at hs
  have hsq : (Real.sqrt 2) ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hpos : 0 ≤ Real.sqrt 2 := Real.sqrt_nonneg 2
  nlinarith

/-- Paired sine lower bound on the closed low interval `[1/6, 1/4]`. -/
theorem pair_sin_ge_sqrt_two {t : ℝ} (h1 : (1 / 6 : ℝ) ≤ t) (h2 : t ≤ 1 / 4) :
    Real.sqrt 2 ≤ Real.sin (Real.pi * t) + Real.sin (Real.pi * (1 - 3 * t)) := by
  have hsub : Real.pi * (1 - 3 * t) = Real.pi - 3 * (Real.pi * t) := by ring
  rw [hsub, Real.sin_pi_sub, Real.sin_three_mul]
  set s := Real.sin (Real.pi * t)
  have hs_lo : (1 / 2 : ℝ) ≤ s := sin_pi_ge_half_of_ge_one_sixth h1 (by linarith)
  have hs_hi : s ≤ Real.sqrt 2 / 2 := by
    have hm := sin_pi_mono (by linarith) h2 (by norm_num)
    have heq : Real.pi * (1 / 4 : ℝ) = Real.pi / 4 := by ring
    rw [heq, Real.sin_pi_div_four] at hm
    exact hm
  have hsq : Real.sqrt 2 * Real.sqrt 2 = 2 := Real.mul_self_sqrt (by norm_num)
  have hsqrt_ge : (1 : ℝ) ≤ Real.sqrt 2 := by
    have : (1 : ℝ) < Real.sqrt 2 := by
      rw [← Real.sqrt_one]; exact Real.sqrt_lt_sqrt (by norm_num) (by norm_num)
    linarith
  have hfac1 : 0 ≤ Real.sqrt 2 - 2 * s := by linarith
  have hfac2 : 0 ≤ 2 * s ^ 2 + Real.sqrt 2 * s - 1 := by nlinarith
  have hprod : 0 ≤ (Real.sqrt 2 - 2 * s) * (2 * s ^ 2 + Real.sqrt 2 * s - 1) :=
    mul_nonneg hfac1 hfac2
  have hid : (Real.sqrt 2 - 2 * s) * (2 * s ^ 2 + Real.sqrt 2 * s - 1) =
      s + (3 * s - 4 * s ^ 3) - Real.sqrt 2 := by
    nlinarith [hsq]
  linarith

/-- Cosine factorization from S2: `cos(2πr) + cos(6πr) = 2 cos(4πr) cos(2πr)`. -/
theorem cos_two_pi_add_cos_six_pi (t : ℝ) :
    Real.cos (2 * Real.pi * t) + Real.cos (6 * Real.pi * t) =
      2 * Real.cos (4 * Real.pi * t) * Real.cos (2 * Real.pi * t) := by
  have h2 : 2 * Real.pi * t = 4 * Real.pi * t - 2 * Real.pi * t := by ring
  have h6 : 6 * Real.pi * t = 4 * Real.pi * t + 2 * Real.pi * t := by ring
  conv_lhs => rw [h2, h6]
  rw [Real.cos_sub, Real.cos_add]
  ring

theorem cos_two_pi_add_cos_six_pi_nonpos {t : ℝ} (h1 : (1 / 6 : ℝ) ≤ t) (h2 : t ≤ 1 / 4) :
    Real.cos (2 * Real.pi * t) + Real.cos (6 * Real.pi * t) ≤ 0 := by
  rw [cos_two_pi_add_cos_six_pi]
  have hc2 : 0 ≤ Real.cos (2 * Real.pi * t) := by
    apply Real.cos_nonneg_of_mem_Icc
    simp only [Set.mem_Icc]
    constructor <;> nlinarith [Real.pi_pos]
  have hc4 : Real.cos (4 * Real.pi * t) ≤ 0 := by
    have hrew : 4 * Real.pi * t = Real.pi - (Real.pi - 4 * Real.pi * t) := by ring
    rw [hrew, Real.cos_pi_sub]
    have hnonneg : 0 ≤ Real.cos (Real.pi - 4 * Real.pi * t) := by
      apply Real.cos_nonneg_of_mem_Icc
      simp only [Set.mem_Icc]
      constructor <;> nlinarith [Real.pi_pos]
    linarith
  nlinarith

/-- Paired squared-sine lower bound on `[1/6, 1/4]` via the cosine factorization. -/
theorem pair_sin_sq_ge_one {t : ℝ} (h1 : (1 / 6 : ℝ) ≤ t) (h2 : t ≤ 1 / 4) :
    (1 : ℝ) ≤ (Real.sin (Real.pi * t)) ^ 2 + (Real.sin (Real.pi * (1 - 3 * t))) ^ 2 := by
  have hsub : Real.pi * (1 - 3 * t) = Real.pi - 3 * Real.pi * t := by ring
  rw [hsub, Real.sin_pi_sub]
  have hs1 : (Real.sin (Real.pi * t)) ^ 2 = (1 - Real.cos (2 * Real.pi * t)) / 2 := by
    have harg : 2 * Real.pi * t = 2 * (Real.pi * t) := by ring
    rw [harg, Real.cos_two_mul]
    have := Real.sin_sq_add_cos_sq (Real.pi * t)
    linarith
  have hs3 : (Real.sin (3 * Real.pi * t)) ^ 2 = (1 - Real.cos (6 * Real.pi * t)) / 2 := by
    have harg : 6 * Real.pi * t = 2 * (3 * Real.pi * t) := by ring
    rw [harg, Real.cos_two_mul]
    have := Real.sin_sq_add_cos_sq (3 * Real.pi * t)
    linarith
  have hc := cos_two_pi_add_cos_six_pi_nonpos h1 h2
  linarith

/-! ## 5. Main S2 lower bounds on arbitrary bands and prefixes -/

private theorem Ico_peel (f : ℕ → ℝ) (a n : ℕ) :
    ∑ j ∈ Ico a (a + (n + 1)), f j = f a + ∑ j ∈ Ico (a + 1) ((a + 1) + n), f j := by
  rw [show a + (n + 1) = (a + 1) + n by omega, sum_eq_sum_Ico_succ_bot (by omega)]

/-- The additive slack `1/√2 - 1/2` of the unsigned bound. -/
private theorem inv_sqrt_two_le_half_add_slack :
    (1 : ℝ) / Real.sqrt 2 ≤ 1 / 2 + (1 / Real.sqrt 2 - 1 / 2) := by
  linarith

private theorem two_div_sqrt_two : (2 : ℝ) / Real.sqrt 2 = Real.sqrt 2 := by
  rw [div_eq_iff (Real.sqrt_ne_zero'.mpr (by norm_num))]
  exact (Real.mul_self_sqrt (by norm_num)).symm

/-- Single index which is not a low pair: zero-loss contribution. -/
private theorem single_bound_of_not_lowPair {y : ℝ} {a : ℕ} (hp : ¬ lowPair y a) :
    |(w y (a + 1) : ℝ)| / Real.sqrt 2 ≤ |u y a| ∧
    |(w y (a + 1) : ℝ)| / 2 ≤ (u y a) ^ 2 := by
  by_cases hw : w y (a + 1) = 0
  · simp only [hw, Int.cast_zero, abs_zero, zero_div]
    exact ⟨abs_nonneg _, sq_nonneg _⟩
  · have hrge : (1 / 4 : ℝ) ≤ r y a := by
      by_contra hlt
      exact hp ⟨hw, lt_of_not_ge hlt⟩
    rw [abs_w_succ_eq_one_of_ne_zero hw, abs_u_eq_sin_pi_r, sq_u_eq_sin_sq_pi_r]
    exact ⟨sin_pi_ge_inv_sqrt_two_of_ge_one_fourth hrge (r_le_half y a),
           sin_sq_pi_ge_half_of_ge_one_fourth hrge (r_le_half y a)⟩

/-- Single index which is a low pair (used only when its partner lies outside the band):
loss at most `1/√2 - 1/2` resp. `1/4`. -/
private theorem single_bound_of_lowPair {y : ℝ} {a : ℕ} (hp : lowPair y a) :
    |(w y (a + 1) : ℝ)| / Real.sqrt 2 ≤ |u y a| + (1 / Real.sqrt 2 - 1 / 2) ∧
    |(w y (a + 1) : ℝ)| / 2 ≤ (u y a) ^ 2 + 1 / 4 := by
  have hr := r_ge_one_sixth_of_w_ne_zero hp.1
  rw [abs_w_succ_eq_one_of_ne_zero hp.1, abs_u_eq_sin_pi_r, sq_u_eq_sin_sq_pi_r]
  have h1 := sin_pi_ge_half_of_ge_one_sixth hr (r_le_half y a)
  have h2 := sin_sq_pi_ge_one_fourth_of_ge_one_sixth hr (r_le_half y a)
  constructor <;> linarith

/-- A low pair `(a, a + 1)` inside the band: zero-loss contribution of both indices. -/
private theorem pair_bound_of_lowPair {y : ℝ} {a : ℕ} (hp : lowPair y a) :
    (|(w y (a + 1) : ℝ)| + |(w y (a + 1 + 1) : ℝ)|) / Real.sqrt 2 ≤ |u y a| + |u y (a + 1)| ∧
    (|(w y (a + 1) : ℝ)| + |(w y (a + 1 + 1) : ℝ)|) / 2 ≤ (u y a) ^ 2 + (u y (a + 1)) ^ 2 := by
  have hr16 : (1 / 6 : ℝ) ≤ r y a := r_ge_one_sixth_of_w_ne_zero hp.1
  have hr14 : r y a ≤ 1 / 4 := hp.2.le
  have hrsucc : r y (a + 1) = 1 - 3 * r y a := (r_succ_of_lowPair hp).1
  have hwsum : |(w y (a + 1) : ℝ)| + |(w y (a + 1 + 1) : ℝ)| ≤ 2 := by
    linarith [abs_w_succ_le_one y a, abs_w_succ_le_one y (a + 1)]
  have hpV : Real.sqrt 2 ≤ |u y a| + |u y (a + 1)| := by
    rw [abs_u_eq_sin_pi_r, abs_u_eq_sin_pi_r, hrsucc]
    exact pair_sin_ge_sqrt_two hr16 hr14
  have hpB : (1 : ℝ) ≤ (u y a) ^ 2 + (u y (a + 1)) ^ 2 := by
    rw [sq_u_eq_sin_sq_pi_r, sq_u_eq_sin_sq_pi_r, hrsucc]
    exact pair_sin_sq_ge_one hr16 hr14
  have hstepW : (|(w y (a + 1) : ℝ)| + |(w y (a + 1 + 1) : ℝ)|) / Real.sqrt 2 ≤ Real.sqrt 2 := by
    calc (|(w y (a + 1) : ℝ)| + |(w y (a + 1 + 1) : ℝ)|) / Real.sqrt 2
        ≤ 2 / Real.sqrt 2 := div_le_div_of_nonneg_right hwsum (Real.sqrt_nonneg 2)
      _ = Real.sqrt 2 := two_div_sqrt_two
  constructor <;> linarith

/-- Band form of S2: for every real `y`, every start `a` and every length `n`,
`W_{a,a+n}/√2 - (1/√2 - 1/2) ≤ V_{a,a+n}` and `W_{a,a+n}/2 - 1/4 ≤ B_{a,a+n}`. -/
theorem band_bounds (y : ℝ) (n : ℕ) : ∀ a : ℕ,
    WBand y a (a + n) / Real.sqrt 2 ≤ VBand y a (a + n) + (1 / Real.sqrt 2 - 1 / 2) ∧
    WBand y a (a + n) / 2 ≤ BBand y a (a + n) + 1 / 4 := by
  have hslack := inv_sqrt_two_sub_half_pos
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro a
    rcases n with _ | n
    · simp only [add_zero, WBand, VBand, BBand, Ico_self, sum_empty, zero_div]
      constructor <;> linarith
    · simp only [WBand, VBand, BBand] at ih ⊢
      rw [Ico_peel, Ico_peel, Ico_peel]
      by_cases hp : lowPair y a
      · rcases n with _ | n
        · simp only [add_zero, Ico_self, sum_empty]
          have h := single_bound_of_lowPair hp
          constructor <;> linarith [h.1, h.2]
        · rw [Ico_peel, Ico_peel, Ico_peel]
          have hpair := pair_bound_of_lowPair hp
          have hrec := ih n (by omega) (a + 1 + 1)
          rw [add_div, add_div] at hpair
          constructor
          · rw [add_div, add_div]; linarith [hpair.1, hrec.1]
          · rw [add_div, add_div]; linarith [hpair.2, hrec.2]
      · have hs := single_bound_of_not_lowPair hp
        have hrec := ih n (by omega) (a + 1)
        constructor
        · rw [add_div]; linarith [hs.1, hrec.1]
        · rw [add_div]; linarith [hs.2, hrec.2]

/-- Unconditional S2 lower bound for `V_{a,m}(y)` on every band `[a, m)` and every real `y`. -/
theorem VBand_ge_support (y : ℝ) (a m : ℕ) :
    WBand y a m / Real.sqrt 2 - (1 / Real.sqrt 2 - 1 / 2) ≤ VBand y a m := by
  have hslack := inv_sqrt_two_sub_half_pos
  by_cases ham : a ≤ m
  · obtain ⟨n, rfl⟩ := Nat.exists_eq_add_of_le ham
    linarith [(band_bounds y n a).1]
  · have hemp : Ico a m = ∅ := Ico_eq_empty (by omega)
    simp only [WBand, VBand, hemp, sum_empty, zero_div]
    linarith

/-- Unconditional S2 lower bound for `B_{a,m}(y)` on every band `[a, m)` and every real `y`. -/
theorem BBand_ge_support (y : ℝ) (a m : ℕ) :
    WBand y a m / 2 - 1 / 4 ≤ BBand y a m := by
  by_cases ham : a ≤ m
  · obtain ⟨n, rfl⟩ := Nat.exists_eq_add_of_le ham
    linarith [(band_bounds y n a).2]
  · have hemp : Ico a m = ∅ := Ico_eq_empty (by omega)
    simp only [WBand, BBand, hemp, sum_empty, zero_div]
    norm_num

/-- Prefix S2 lower bound for `V_{0,N}(y)`. -/
theorem V0_ge_support (y : ℝ) (N : ℕ) :
    W y N / Real.sqrt 2 - (1 / Real.sqrt 2 - 1 / 2) ≤ V0 y N := by
  rw [W_eq_WBand, V0_eq_VBand]
  exact VBand_ge_support y 0 N

/-- Prefix S2 lower bound for `B_{0,N}(y)`. -/
theorem B0_ge_support (y : ℝ) (N : ℕ) :
    W y N / 2 - 1 / 4 ≤ B0 y N := by
  rw [W_eq_WBand, B0_eq_BBand]
  exact BBand_ge_support y 0 N

/-- Brief §5 S2, both inequalities, stated for irrational `y` as in the brief
(the proof does not use irrationality). -/
theorem s2_support_bounds {y : ℝ} (_hy : Irrational y) (N : ℕ) :
    W y N / Real.sqrt 2 - (1 / Real.sqrt 2 - 1 / 2) ≤ V0 y N ∧
    W y N / 2 - 1 / 4 ≤ B0 y N :=
  ⟨V0_ge_support y N, B0_ge_support y N⟩

/-! ## 6. Ordinary ternary digits -/

theorem trit_eq_floor_three_fract (y : ℝ) (j : ℕ) :
    trit y j = ⌊3 * Int.fract ((3 : ℝ) ^ j * y)⌋ := by
  unfold trit Int.fract
  have hrew : (3 : ℝ) ^ (j + 1) * y =
      3 * ((3 : ℝ) ^ j * y - (⌊(3 : ℝ) ^ j * y⌋ : ℝ)) +
        ((3 * ⌊(3 : ℝ) ^ j * y⌋ : ℤ) : ℝ) := by
    push_cast; ring
  rw [hrew, Int.floor_add_intCast]
  omega

theorem trit_mem (y : ℝ) (j : ℕ) :
    trit y j = 0 ∨ trit y j = 1 ∨ trit y j = 2 := by
  rw [trit_eq_floor_three_fract]
  set f := Int.fract ((3 : ℝ) ^ j * y)
  have hf0 : 0 ≤ f := Int.fract_nonneg _
  have hf1 : f < 1 := Int.fract_lt_one _
  have hlo : (0 : ℤ) ≤ ⌊3 * f⌋ := Int.floor_nonneg.mpr (by linarith)
  have hhi : ⌊3 * f⌋ < 3 := Int.floor_lt.mpr (by push_cast; linarith)
  omega

/-! ## 7. Bridge to signed trigonometric sums and recurrence of ternary digit `1` -/

theorem u_sign_of_irrational {y : ℝ} (hy : Irrational y) (j : ℕ) :
    (-1 : ℝ) ^ (⌊(3 : ℝ) ^ j * y⌋) * u y j = |u y j| ∧ 0 < |u y j| := by
  set P := ⌊(3 : ℝ) ^ j * y⌋
  set f := Int.fract ((3 : ℝ) ^ j * y)
  have hf0 : 0 < f := by
    refine lt_of_le_of_ne (Int.fract_nonneg _) ?_
    intro h0
    have heq : (3 : ℝ) ^ j * y = ((P : ℚ) : ℝ) := by
      unfold f Int.fract at h0
      push_cast; linarith
    exact scaled_irrational hy j ⟨(P : ℚ), heq.symm⟩
  have hf1 : f < 1 := Int.fract_lt_one _
  have hsplit : Real.pi * (3 : ℝ) ^ j * y = Real.pi * f + (P : ℝ) * Real.pi := by
    unfold f Int.fract
    ring
  have hsin_pos : 0 < Real.sin (Real.pi * f) :=
    Real.sin_pos_of_pos_of_lt_pi (mul_pos Real.pi_pos hf0) (by nlinarith [Real.pi_pos])
  have hu : u y j = (-1 : ℝ) ^ P * Real.sin (Real.pi * f) := by
    unfold u
    rw [hsplit, Real.sin_add_int_mul_pi]
  have habs : |u y j| = Real.sin (Real.pi * f) := by
    rw [hu, abs_mul, abs_zpow, abs_neg, abs_one, one_zpow, one_mul, abs_of_pos hsin_pos]
  have hsq : (-1 : ℝ) ^ P * (-1 : ℝ) ^ P = 1 := by
    rw [← zpow_add₀ (by norm_num), ← two_mul, zpow_mul]
    norm_num
  refine ⟨?_, by linarith⟩
  rw [habs, hu, ← mul_assoc, hsq, one_mul]

private theorem neg_one_zpow_eq_of_trit_ne_one {y : ℝ} {j : ℕ} (hd : trit y j ≠ 1) :
    (-1 : ℝ) ^ (⌊(3 : ℝ) ^ (j + 1) * y⌋) = (-1 : ℝ) ^ (⌊(3 : ℝ) ^ j * y⌋) := by
  have hrel : ⌊(3 : ℝ) ^ (j + 1) * y⌋ = 3 * ⌊(3 : ℝ) ^ j * y⌋ + trit y j := by
    unfold trit; omega
  have heven : ∃ k : ℤ, ⌊(3 : ℝ) ^ (j + 1) * y⌋ = ⌊(3 : ℝ) ^ j * y⌋ + 2 * k := by
    rcases trit_mem y j with h0 | h1 | h2
    · exact ⟨⌊(3 : ℝ) ^ j * y⌋, by omega⟩
    · exact absurd h1 hd
    · exact ⟨⌊(3 : ℝ) ^ j * y⌋ + 1, by omega⟩
  rcases heven with ⟨k, hk⟩
  rw [hk, zpow_add₀ (by norm_num), zpow_mul]
  norm_num

theorem abs_SBand_eq_VBand_of_no_trit_one {y : ℝ} (hy : Irrational y) {a m : ℕ}
    (hno : ∀ j ∈ Ico a (m - 1), trit y j ≠ 1) :
    |SBand y a m| = VBand y a m := by
  by_cases ham : a < m
  · have hconst : ∀ j ∈ Ico a m,
        (-1 : ℝ) ^ (⌊(3 : ℝ) ^ j * y⌋) = (-1 : ℝ) ^ (⌊(3 : ℝ) ^ a * y⌋) := by
      intro j hj
      obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le (mem_Ico.mp hj).1
      have hdm : a + d < m := (mem_Ico.mp hj).2
      induction d with
      | zero => simp
      | succ d ih =>
        have hd_no : trit y (a + d) ≠ 1 := hno (a + d) (mem_Ico.mpr ⟨by omega, by omega⟩)
        rw [show a + (d + 1) = (a + d) + 1 by omega, neg_one_zpow_eq_of_trit_ne_one hd_no]
        exact ih (mem_Ico.mpr ⟨by omega, by omega⟩) (by omega)
    have hmul : (-1 : ℝ) ^ (⌊(3 : ℝ) ^ a * y⌋) * SBand y a m = VBand y a m := by
      unfold SBand VBand
      rw [mul_sum]
      refine sum_congr rfl fun j hj => ?_
      rw [← hconst j hj]
      exact (u_sign_of_irrational hy j).1
    have hVnonneg : 0 ≤ VBand y a m := sum_nonneg fun j _ => abs_nonneg _
    have habs_mul : |(-1 : ℝ) ^ (⌊(3 : ℝ) ^ a * y⌋) * SBand y a m| = |SBand y a m| := by
      rw [abs_mul, abs_zpow, abs_neg, abs_one, one_zpow, one_mul]
    rw [← habs_mul, hmul, abs_of_nonneg hVnonneg]
  · have hemp : Ico a m = ∅ := Ico_eq_empty (by omega)
    simp [SBand, VBand, hemp]

/-- Band criterion: if `W_{a,m}(y)/√2 - |S_{a,m}(y)| > 1/√2 - 1/2`, then ternary digit `1`
occurs at a one-based fractional place `j + 1 ∈ {a + 1, ..., m - 1}`. -/
theorem exists_trit_one_of_band_support_excess {y : ℝ} (hy : Irrational y) {a m : ℕ}
    (hex : 1 / Real.sqrt 2 - 1 / 2 < WBand y a m / Real.sqrt 2 - |SBand y a m|) :
    ∃ j ∈ Ico a (m - 1), trit y j = 1 := by
  by_contra hnone
  push Not at hnone
  have heq := abs_SBand_eq_VBand_of_no_trit_one hy hnone
  have hV := VBand_ge_support y a m
  linarith

/-- Eventual omission of ternary digit `1` after cut `A` bounds `W(N)/√2 - |S_{0,N}|`
uniformly for all `N ∈ ℕ`. -/
theorem support_excess_bounded_of_no_trit_one_after {y : ℝ} (hy : Irrational y) {A : ℕ}
    (hno : ∀ j ≥ A, trit y j ≠ 1) (N : ℕ) :
    W y N / Real.sqrt 2 - |S0 y N| ≤ 2 * V0 y A + (1 / Real.sqrt 2 - 1 / 2) := by
  have hV0 := V0_ge_support y N
  have hVA_nonneg : 0 ≤ V0 y A := sum_nonneg fun _ _ => abs_nonneg _
  have hSA_le : |S0 y A| ≤ V0 y A := by
    unfold S0 V0; exact abs_sum_le_sum_abs _ _
  by_cases hAN : A ≤ N
  · have hVsplit : V0 y N = V0 y A + VBand y A N := by
      unfold V0 VBand
      rw [range_eq_Ico, range_eq_Ico,
          sum_Ico_consecutive (fun j => |u y j|) (Nat.zero_le A) hAN]
    have hSsplit : S0 y N = S0 y A + SBand y A N := by
      unfold S0 SBand
      rw [range_eq_Ico, range_eq_Ico,
          sum_Ico_consecutive (fun j => u y j) (Nat.zero_le A) hAN]
    have htail : |SBand y A N| = VBand y A N :=
      abs_SBand_eq_VBand_of_no_trit_one hy fun j hj => hno j (mem_Ico.mp hj).1
    have htri : |SBand y A N| - |S0 y A| ≤ |S0 y N| := by
      have h1 : SBand y A N = S0 y N - S0 y A := by linarith
      have h2 := abs_sub (S0 y N) (S0 y A)
      rw [← h1] at h2
      linarith
    linarith
  · have hle : N ≤ A := by omega
    have hVN_le : V0 y N ≤ V0 y A := by
      unfold V0
      exact sum_le_sum_of_subset_of_nonneg (range_mono hle) fun _ _ _ => abs_nonneg _
    have hSN_nonneg : 0 ≤ |S0 y N| := abs_nonneg _
    linarith

/-- Brief §5 S2 recurrence corollary: if `W(N)/√2 - |S_{0,N}(y)|` is unbounded above for
irrational `y`, then ternary digit `1` occurs infinitely often in `y`. -/
theorem recurrence_of_unbounded_support_excess {y : ℝ} (hy : Irrational y)
    (hunb : ∀ M : ℝ, ∃ N : ℕ, M < W y N / Real.sqrt 2 - |S0 y N|) :
    ∀ A : ℕ, ∃ j ≥ A, trit y j = 1 := by
  intro A
  by_contra hnone
  push Not at hnone
  obtain ⟨N, hN⟩ := hunb (2 * V0 y A + (1 / Real.sqrt 2 - 1 / 2))
  have hbd := support_excess_bounded_of_no_trit_one_after hy hnone N
  linarith


/-! ## 8. Axiom audit -/

#print axioms W_eq_WStar
#print axioms WInit_eq_abs_R_zero_add_W
#print axioms W_eq_card_support
#print axioms w_ne_zero_iff_one_sixth_lt_r_of_irrational
#print axioms r_succ_of_lowPair
#print axioms not_lowPair_succ
#print axioms pair_sin_ge_sqrt_two
#print axioms pair_sin_sq_ge_one
#print axioms band_bounds
#print axioms VBand_ge_support
#print axioms BBand_ge_support
#print axioms V0_ge_support
#print axioms B0_ge_support
#print axioms s2_support_bounds
#print axioms exists_trit_one_of_band_support_excess
#print axioms support_excess_bounded_of_no_trit_one_after
#print axioms recurrence_of_unbounded_support_excess

end
end Phase68.Support
