module

public import Mathlib.Tactic
public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
public import Mathlib.Algebra.Order.Floor.Ring
public import Mathlib.Algebra.BigOperators.Intervals

/-! # Cosine charging and the effect of doubling on ordinary fractional trits -/

@[expose] public section

set_option autoImplicit false
open Finset Real
open scoped Classical

namespace NormalityChecker.Phase70Cosine

/-! ## Definitions: actual digits, cosines, counts -/

/-- `t_j = {3^j x}`. -/
noncomputable def frac (x : ℝ) (j : ℕ) : ℝ := Int.fract ((3:ℝ) ^ j * x)

/-- The actual fractional trit `d_{j+1} = ⌊3 t_j⌋` of `x` (so `j = 0` is the first trit). -/
noncomputable def trit (x : ℝ) (j : ℕ) : ℤ := ⌊3 * frac x j⌋

/-- `c_j = cos(2π 3^j x)`. -/
noncomputable def cs (x : ℝ) (j : ℕ) : ℝ := Real.cos (2 * π * ((3:ℝ) ^ j * x))

/-- `A_N = Σ_{j<N} |c_j|`. -/
noncomputable def A (x : ℝ) (N : ℕ) : ℝ := ∑ j ∈ range N, |cs x j|
/-- `R_N = Σ_{j<N} c_j`  (real part of `W_N`). -/
noncomputable def R (x : ℝ) (N : ℕ) : ℝ := ∑ j ∈ range N, cs x j
/-- `C_d(x;N)`: number of trits equal to `d` among the first `N`. -/
noncomputable def C (x : ℝ) (d : ℤ) (N : ℕ) : ℕ := ((range N).filter (fun j => trit x j = d)).card
/-- `G(x;N)`: adjacent pairs `00` or `22` wholly inside the first `N` trits. -/
noncomputable def G (x : ℝ) (N : ℕ) : ℕ :=
  ((range (N - 1)).filter (fun j => trit x j = trit x (j + 1) ∧ trit x j ≠ 1)).card

/-- Triple-angle map. -/
def T (c : ℝ) : ℝ := 4 * c ^ 3 - 3 * c

/-! ## Digit recurrence -/

lemma frac_nonneg (x : ℝ) (j : ℕ) : 0 ≤ frac x j := Int.fract_nonneg _
lemma frac_lt_one (x : ℝ) (j : ℕ) : frac x j < 1 := Int.fract_lt_one _

lemma frac_succ (x : ℝ) (j : ℕ) : frac x (j + 1) = 3 * frac x j - trit x j := by
  have h1 : (3:ℝ) ^ (j + 1) * x
      = 3 * Int.fract ((3:ℝ) ^ j * x) + ((3 * ⌊(3:ℝ) ^ j * x⌋ : ℤ) : ℝ) := by
    have := Int.floor_add_fract ((3:ℝ) ^ j * x)
    push_cast
    rw [pow_succ]
    linarith
  unfold frac trit
  rw [h1, Int.fract_add_intCast]
  unfold frac
  exact (Int.self_sub_floor _).symm

/-- The actual digit equals the floor-difference `⌊3^{j+1}x⌋ − 3⌊3^j x⌋`. -/
lemma trit_eq_floor_sub (x : ℝ) (j : ℕ) :
    trit x j = ⌊(3:ℝ) ^ (j + 1) * x⌋ - 3 * ⌊(3:ℝ) ^ j * x⌋ := by
  have h1 : (3:ℝ) ^ (j + 1) * x
      = 3 * Int.fract ((3:ℝ) ^ j * x) + ((3 * ⌊(3:ℝ) ^ j * x⌋ : ℤ) : ℝ) := by
    have := Int.floor_add_fract ((3:ℝ) ^ j * x)
    push_cast
    rw [pow_succ]
    linarith
  rw [h1, Int.floor_add_intCast]
  unfold trit frac
  ring

lemma trit_zero_iff (x : ℝ) (j : ℕ) : trit x j = 0 ↔ frac x j < 1 / 3 := by
  unfold trit
  rw [Int.floor_eq_iff]; push_cast
  have := frac_nonneg x j
  constructor
  · intro h; linarith [h.2]
  · intro h; constructor <;> linarith

lemma trit_one_iff (x : ℝ) (j : ℕ) : trit x j = 1 ↔ 1 / 3 ≤ frac x j ∧ frac x j < 2 / 3 := by
  unfold trit
  rw [Int.floor_eq_iff]; push_cast
  constructor
  · intro h; constructor <;> linarith [h.1, h.2]
  · intro h; constructor <;> linarith [h.1, h.2]

lemma trit_two_iff (x : ℝ) (j : ℕ) : trit x j = 2 ↔ 2 / 3 ≤ frac x j := by
  unfold trit
  rw [Int.floor_eq_iff]; push_cast
  have := frac_lt_one x j
  constructor
  · intro h; linarith [h.1]
  · intro h; constructor <;> linarith

lemma trit_cases (x : ℝ) (j : ℕ) : trit x j = 0 ∨ trit x j = 1 ∨ trit x j = 2 := by
  have h0 : 0 ≤ trit x j := Int.floor_nonneg.mpr (by linarith [frac_nonneg x j])
  have h3 : trit x j < 3 := by
    unfold trit
    rw [Int.floor_lt]; push_cast; linarith [frac_lt_one x j]
  omega

/-! ## Cosine recurrence and basic facts -/

lemma cs_succ (x : ℝ) (j : ℕ) : cs x (j + 1) = T (cs x j) := by
  unfold cs T
  rw [show 2 * π * ((3:ℝ) ^ (j + 1) * x) = 3 * (2 * π * ((3:ℝ) ^ j * x)) by ring,
    Real.cos_three_mul]

lemma cs_eq_frac (x : ℝ) (j : ℕ) : cs x j = Real.cos (2 * π * frac x j) := by
  unfold cs frac
  have := Int.floor_add_fract ((3:ℝ) ^ j * x)
  conv_lhs => rw [← this]
  rw [show 2 * π * ((⌊(3:ℝ) ^ j * x⌋ : ℝ) + Int.fract ((3:ℝ) ^ j * x))
      = 2 * π * Int.fract ((3:ℝ) ^ j * x) + (⌊(3:ℝ) ^ j * x⌋ : ℤ) * (2 * π) by ring,
    Real.cos_add_int_mul_two_pi]

lemma cs_le_one (x : ℝ) (j : ℕ) : |cs x j| ≤ 1 := Real.abs_cos_le_one _

/-- Monotonicity of cosine near the integers. -/
lemma cos_ge_of_near {s t : ℝ} (hs : s ≤ 1 / 2) (h0 : 0 ≤ t) (h1 : t < 1)
    (h : t ≤ s ∨ 1 - s ≤ t) : Real.cos (2 * π * s) ≤ Real.cos (2 * π * t) := by
  have hp := Real.pi_pos
  rcases h with h | h
  · apply Real.cos_le_cos_of_nonneg_of_le_pi
    · exact mul_nonneg (mul_nonneg (by norm_num) hp.le) h0
    · nlinarith
    · nlinarith
  · have e : Real.cos (2 * π * t) = Real.cos (2 * π * (1 - t)) := by
      rw [show 2 * π * (1 - t) = 2 * π - 2 * π * t by ring, Real.cos_two_pi_sub]
    rw [e]
    apply Real.cos_le_cos_of_nonneg_of_le_pi
    · nlinarith
    · nlinarith
    · nlinarith

lemma cos_two_pi_third : Real.cos (2 * π * (1 / 3)) = -(1 / 2) := by
  rw [show 2 * π * (1 / 3) = π - π / 3 by ring, Real.cos_pi_sub, Real.cos_pi_div_three]

/-- If the trit is not 1, then the cosine is `≥ -1/2`. -/
lemma cs_ge_neg_half_of_trit_ne_one (x : ℝ) (j : ℕ) (h : trit x j ≠ 1) :
    -(1 / 2) ≤ cs x j := by
  have h' : frac x j < 1 / 3 ∨ 2 / 3 ≤ frac x j := by
    by_contra hc
    push Not at hc
    exact h ((trit_one_iff x j).2 ⟨hc.1, hc.2⟩)
  rw [cs_eq_frac, ← cos_two_pi_third]
  apply cos_ge_of_near (by norm_num) (frac_nonneg x j) (frac_lt_one x j)
  rcases h' with h' | h'
  · exact Or.inl h'.le
  · exact Or.inr (by linarith)

/-! ## The charging lemma on the triple-angle orbit -/

/-- Exact polynomial core: a negative cosine `c ∈ [-1/2,0)` is followed by a positive cosine
`T c`, which either alone pays `5/2·|c|`, or together with the next one does. -/
lemma charge_five_half (c : ℝ) (h0 : c < 0) (h1 : -(1 / 2) ≤ c) :
    0 < T c ∧ (5 / 2 * (-c) ≤ T c ∨ (0 < T (T c) ∧ 5 / 2 * (-c) ≤ T c + T (T c))) := by
  obtain ⟨a, rfl⟩ : ∃ a, c = -a := ⟨-c, by ring⟩
  have ha : 0 < a := by linarith
  have ha2 : a ≤ 1 / 2 := by linarith
  obtain ⟨r, hr⟩ : ∃ r, r = 3 - 4 * a ^ 2 := ⟨_, rfl⟩
  have hp : T (-a) = a * r := by rw [hr]; unfold T; ring
  have hr2 : 2 ≤ r := by rw [hr]; nlinarith
  have hr3 : r < 3 := by rw [hr]; nlinarith
  have hpos : 0 < a * r := mul_pos ha (by linarith)
  rw [hp]
  refine ⟨hpos, ?_⟩
  by_cases hcase : a ^ 2 ≤ 1 / 8
  · left
    have : 5 / 2 ≤ r := by rw [hr]; nlinarith
    nlinarith
  · right
    push Not at hcase
    have hr25 : r ≤ 5 / 2 := by rw [hr]; nlinarith
    have ha2' : 4 * a ^ 2 = 3 - r := by rw [hr]; ring
    have e2 : T (a * r) = a * r * ((3 - r) * r ^ 2 - 3) := by
      unfold T; linear_combination (a * r ^ 3) * ha2'
    have e3 : a * r + T (a * r) = a * ((3 - r) * r ^ 3 - 2 * r) := by rw [e2]; ring
    have h2r : 0 ≤ r - 2 := by linarith
    have h25r : 0 ≤ 5 / 2 - r := by linarith
    have hq1 : 0 ≤ r ^ 2 - r / 2 - 5 / 4 := by nlinarith
    have hq2 : 0 ≤ r ^ 2 + 3 / 2 * r + 7 / 4 := by nlinarith
    have hA : 25 / 8 ≤ (3 - r) * r ^ 2 := by nlinarith [mul_nonneg h25r hq1]
    have hB : 45 / 16 ≤ (3 - r) * r ^ 3 - 2 * r := by
      nlinarith [mul_nonneg (mul_nonneg h2r h25r) hq2]
    refine ⟨?_, ?_⟩
    · rw [e2]
      exact mul_pos hpos (by linarith)
    · rw [e3]
      nlinarith

/-- Sharper polynomial core: the charging constant `253/100` (the sharp value for this charging
is `κ* = 3 − 4 sin²(π/9) = √3/(2 sin(π/9)) ≈ 2.53209`, attained at `a = sin(π/9)`, where
`T c = √3/2` and `T (T c) = 0`). -/
lemma charge_253 (c : ℝ) (h0 : c < 0) (h1 : -(1 / 2) ≤ c) :
    0 < T c ∧ (253 / 100 * (-c) ≤ T c ∨ (0 < T (T c) ∧ 253 / 100 * (-c) ≤ T c + T (T c))) := by
  obtain ⟨a, rfl⟩ : ∃ a, c = -a := ⟨-c, by ring⟩
  have ha : 0 < a := by linarith
  have ha2 : a ≤ 1 / 2 := by linarith
  obtain ⟨r, hr⟩ : ∃ r, r = 3 - 4 * a ^ 2 := ⟨_, rfl⟩
  have hp : T (-a) = a * r := by rw [hr]; unfold T; ring
  have hr2 : 2 ≤ r := by rw [hr]; nlinarith
  have hr3 : r < 3 := by rw [hr]; nlinarith
  have hpos : 0 < a * r := mul_pos ha (by linarith)
  rw [hp]
  refine ⟨hpos, ?_⟩
  by_cases hcase : a ^ 2 ≤ 47 / 400
  · left
    have : 253 / 100 ≤ r := by rw [hr]; nlinarith
    nlinarith
  · right
    push Not at hcase
    have hr25 : r ≤ 253 / 100 := by rw [hr]; nlinarith
    have ha2' : 4 * a ^ 2 = 3 - r := by rw [hr]; ring
    have e2 : T (a * r) = a * r * ((3 - r) * r ^ 2 - 3) := by
      unfold T; linear_combination (a * r ^ 3) * ha2'
    have e3 : a * r + T (a * r) = a * ((3 - r) * r ^ 3 - 2 * r) := by rw [e2]; ring
    have h2r : 0 ≤ r - 2 := by linarith
    have hcr : 0 ≤ 253 / 100 - r := by linarith
    have hq1 : 0 ≤ r ^ 2 - 47 / 100 * r - 11891 / 10000 := by nlinarith
    have hq2 : 0 ≤ r ^ 2 + 153 / 100 * r + 18709 / 10000 := by nlinarith
    have hA : 3 < (3 - r) * r ^ 2 := by nlinarith [mul_nonneg hcr hq1]
    have hB : 253 / 100 ≤ (3 - r) * r ^ 3 - 2 * r := by
      nlinarith [mul_nonneg (mul_nonneg h2r hcr) hq2]
    refine ⟨?_, ?_⟩
    · rw [e2]
      exact mul_pos hpos (by linarith)
    · rw [e3]
      nlinarith

/-! ## Abstract summation lemma -/

lemma comb_bound (u v cp : ℕ → ℝ) (K : ℝ) (hK : 0 ≤ K)
    (hv : ∀ j, 0 ≤ v j) (hcp : ∀ j, 0 ≤ cp j)
    (h1 : ∀ j, u j ≤ cp (j + 1)) (h3 : ∀ j, u (j + 1) + v j ≤ cp (j + 2))
    (h4 : ∀ j, u j + v j ≤ K) (h5 : ∀ j, u (j + 1) + v (j + 1) + v j ≤ K) (N : ℕ) :
    ∑ j ∈ range N, (u j + v j) ≤ ∑ i ∈ range N, cp i + K := by
  have key : ∀ n : ℕ, ∑ j ∈ range (n + 2), (u j + v j)
      ≤ ∑ i ∈ range (n + 2), cp i + (u (n + 1) + v (n + 1) + v n) := by
    intro n
    induction n with
    | zero =>
      simp only [Finset.sum_range_succ, Finset.sum_range_zero]
      linarith [h1 0, hcp 0, hcp 1, hv 0, hv 1]
    | succ n ih =>
      have e : n + 1 + 2 = (n + 2) + 1 := by ring
      rw [e, Finset.sum_range_succ, Finset.sum_range_succ (fun i => cp i) (n + 2)]
      have := h3 n
      have e1 : n + 1 + 1 = n + 2 := rfl
      have e2 : n + 2 + 1 = n + 3 := rfl
      simp only [e1, e2] at *
      linarith [hv (n + 2), hv (n + 1), hcp (n + 2), hv n]
  match N with
  | 0 => simpa using hK
  | 1 =>
    simp only [Finset.sum_range_succ, Finset.sum_range_zero]
    linarith [h4 0, hcp 0]
  | n + 2 =>
    have := key n
    have := h5 n
    linarith

/-! ## Middle-trit charging for the actual digits -/

/-- start of a charge: negative cosine at a non-middle trit -/
def S (x : ℝ) (j : ℕ) : Prop := cs x j < 0 ∧ trit x j ≠ 1

noncomputable def uu (κ : ℝ) (x : ℝ) (j : ℕ) : ℝ :=
  if S x j then min (κ * -cs x j) (cs x (j + 1)) else 0
noncomputable def vv (κ : ℝ) (x : ℝ) (j : ℕ) : ℝ :=
  if S x j then κ * -cs x j - min (κ * -cs x j) (cs x (j + 1)) else 0

lemma S_bounds (x : ℝ) (j : ℕ) (h : S x j) : cs x j < 0 ∧ -cs x j ≤ 1 / 2 :=
  ⟨h.1, by linarith [cs_ge_neg_half_of_trit_ne_one x j h.2]⟩

/-- General charging theorem, parametrised by a charging constant `κ` for which the polynomial
core holds. -/
theorem charging_of (κ : ℝ) (hκ : 0 ≤ κ)
    (core : ∀ c : ℝ, c < 0 → -(1 / 2) ≤ c →
      0 < T c ∧ (κ * (-c) ≤ T c ∨ (0 < T (T c) ∧ κ * (-c) ≤ T c + T (T c))))
    (x : ℝ) (N : ℕ) :
    2 * κ * (C x 1 N : ℝ) ≥ (κ - 1) * A x N - (κ + 1) * R x N - κ := by
  -- charge data
  have hch : ∀ j, S x j → 0 < cs x (j + 1) ∧
      (κ * -cs x j ≤ cs x (j + 1) ∨
        (0 < cs x (j + 2) ∧ κ * -cs x j ≤ cs x (j + 1) + cs x (j + 2))) := by
    intro j hj
    obtain ⟨hn, hb⟩ := S_bounds x j hj
    have := core (cs x j) hn (by linarith)
    have e1 : cs x (j + 1) = T (cs x j) := cs_succ x j
    have e2 : cs x (j + 2) = T (T (cs x j)) := by rw [← e1]; exact cs_succ x (j + 1)
    rw [e1, e2]; exact this
  have hSneg : ∀ j, S x j → cs x j < 0 := fun j hj => hj.1
  have hSabs : ∀ j, S x j → κ * -cs x j ≤ κ / 2 := by
    intro j hj
    have := (S_bounds x j hj).2
    nlinarith
  have hv0 : ∀ j, 0 ≤ vv κ x j := by
    intro j; unfold vv; split_ifs <;> [linarith [min_le_left (κ * -cs x j) (cs x (j + 1))]; exact le_refl _]
  have hu1 : ∀ j, uu κ x j ≤ max (cs x (j + 1)) 0 := by
    intro j; unfold uu; split_ifs
    · exact le_trans (min_le_right _ _) (le_max_left _ _)
    · exact le_max_right _ _
  have hv2 : ∀ j, vv κ x j ≤ max (cs x (j + 2)) 0 := by
    intro j; unfold vv; split_ifs with hj
    · obtain ⟨_, h2⟩ := hch j hj
      rcases h2 with h2 | ⟨h2a, h2b⟩
      · have : min (κ * -cs x j) (cs x (j + 1)) = κ * -cs x j := min_eq_left h2
        rw [this]; simp
      · have : κ * -cs x j - min (κ * -cs x j) (cs x (j + 1)) ≤ cs x (j + 2) := by
          have := min_le_right (κ * -cs x j) (cs x (j + 1))
          by_cases hm : κ * -cs x j ≤ cs x (j + 1)
          · rw [min_eq_left hm]; linarith
          · rw [min_eq_right (not_le.mp hm).le]; linarith
        exact le_trans this (le_max_left _ _)
    · exact le_max_right _ _
  have huv : ∀ j, uu κ x j + vv κ x j = if S x j then κ * -cs x j else 0 := by
    intro j; unfold uu vv; split_ifs <;> ring
  have hu_succ0 : ∀ j, S x j → uu κ x (j + 1) = 0 ∧ vv κ x (j + 1) = 0 := by
    intro j hj
    have h1 := (hch j hj).1
    have : ¬ S x (j + 1) := fun h => by linarith [h.1]
    unfold uu vv; simp [this]
  have h3 : ∀ j, uu κ x (j + 1) + vv κ x j ≤ max (cs x (j + 2)) 0 := by
    intro j
    by_cases hj : S x j
    · rw [(hu_succ0 j hj).1]; linarith [hv2 j]
    · have : vv κ x j = 0 := by unfold vv; simp [hj]
      rw [this]; linarith [hu1 (j + 1)]
  have h5 : ∀ j, uu κ x (j + 1) + vv κ x (j + 1) + vv κ x j ≤ κ / 2 := by
    intro j
    by_cases hj : S x j
    · rw [(hu_succ0 j hj).1, (hu_succ0 j hj).2]
      have := hv2 j  -- not needed
      unfold vv
      simp only [hj, ite_true]
      have hm : 0 ≤ min (κ * -cs x j) (cs x (j + 1)) :=
        le_min (mul_nonneg hκ (by linarith [hSneg j hj])) (hch j hj).1.le
      linarith [hSabs j hj]
    · have : vv κ x j = 0 := by unfold vv; simp [hj]
      rw [this, add_zero, huv (j + 1)]
      split_ifs with h
      · exact hSabs _ h
      · linarith
  have h4 : ∀ j, uu κ x j + vv κ x j ≤ κ / 2 := by
    intro j; rw [huv]; split_ifs with h
    · exact hSabs _ h
    · linarith
  have main := comb_bound (uu κ x) (vv κ x) (fun i => max (cs x i) 0) (κ / 2) (by linarith) hv0
    (fun j => le_max_right _ _) hu1 h3 h4 h5 N
  simp only [huv] at main
  -- pointwise decomposition
  have hdec : ∀ j, |cs x j| = max (cs x j) 0 + max (-cs x j) 0 := by
    intro j; rcases le_total 0 (cs x j) with h | h
    · rw [abs_of_nonneg h, max_eq_left h, max_eq_right (by linarith)]; ring
    · rw [abs_of_nonpos h, max_eq_right h, max_eq_left (by linarith)]; ring
  have hdec2 : ∀ j, cs x j = max (cs x j) 0 - max (-cs x j) 0 := by
    intro j; rcases le_total 0 (cs x j) with h | h
    · rw [max_eq_left h, max_eq_right (by linarith)]; ring
    · rw [max_eq_right h, max_eq_left (by linarith)]; ring
  have hneg : ∀ j, max (-cs x j) 0 ≤ (if S x j then -cs x j else 0) + (if trit x j = 1 then 1 else 0) := by
    intro j
    by_cases h1 : trit x j = 1
    · have := cs_le_one x j
      have h2 : -cs x j ≤ 1 := by linarith [abs_le.mp this]
      have : (if S x j then -cs x j else 0) ≥ 0 ∨ True := Or.inr trivial
      rw [ite_eq_left h1]
      split_ifs with hS
      · exact absurd h1 hS.2
      · rcases le_total 0 (-cs x j) with h | h
        · rw [max_eq_left h]; linarith
        · rw [max_eq_right h]; linarith
    · rw [ite_eq_right h1]
      by_cases h0 : cs x j < 0
      · have hS : S x j := ⟨h0, h1⟩
        rw [ite_eq_left hS, max_eq_left (by linarith)]; linarith
      · rw [max_eq_right (by linarith)]
        split_ifs with hS
        · exact absurd hS.1 h0
        · linarith
  have hMsum : ∑ j ∈ range N, max (-cs x j) 0 ≤
      ∑ j ∈ range N, (if S x j then -cs x j else 0) + (C x 1 N : ℝ) := by
    calc ∑ j ∈ range N, max (-cs x j) 0
        ≤ ∑ j ∈ range N, ((if S x j then -cs x j else 0) + (if trit x j = 1 then (1:ℝ) else 0)) :=
          Finset.sum_le_sum fun j _ => hneg j
      _ = ∑ j ∈ range N, (if S x j then -cs x j else 0) + (C x 1 N : ℝ) := by
          rw [Finset.sum_add_distrib, Finset.sum_boole]; rfl
  have hmain2 : κ * ∑ j ∈ range N, (if S x j then -cs x j else 0)
      ≤ ∑ i ∈ range N, max (cs x i) 0 + κ / 2 := by
    have e : ∑ j ∈ range N, (if S x j then κ * -cs x j else 0)
        = κ * ∑ j ∈ range N, (if S x j then -cs x j else 0) := by
      rw [Finset.mul_sum]; refine Finset.sum_congr rfl fun j _ => ?_
      split_ifs <;> ring
    rw [← e]; exact main
  have hP : A x N = ∑ j ∈ range N, max (cs x j) 0 + ∑ j ∈ range N, max (-cs x j) 0 := by
    unfold A; rw [← Finset.sum_add_distrib]; exact Finset.sum_congr rfl fun j _ => hdec j
  have hQ : R x N = ∑ j ∈ range N, max (cs x j) 0 - ∑ j ∈ range N, max (-cs x j) 0 := by
    unfold R; rw [← Finset.sum_sub_distrib]; exact Finset.sum_congr rfl fun j _ => hdec2 j
  have := mul_le_mul_of_nonneg_left hMsum hκ
  rw [hP, hQ]
  nlinarith

/-- **A1 / §3.1(5), middle trit, real prefixes.**  `10 C_1 ≥ 3A_N − 7R_N − 5` for every real `x`
and every `N` (the proposal had `−10`, and assumed irrationality). -/
theorem middle_trit_charging (x : ℝ) (N : ℕ) :
    3 * A x N - 7 * R x N - 5 ≤ 10 * (C x 1 N : ℝ) := by
  have := charging_of (5 / 2) (by norm_num) charge_five_half x N
  linarith

/-- The dispatch's own form `10 C_1 ≥ 3A_N − 7R_N − 10` (a weakening). -/
theorem middle_trit_charging_dispatch (x : ℝ) (N : ℕ) :
    3 * A x N - 7 * R x N - 10 ≤ 10 * (C x 1 N : ℝ) := by
  have := middle_trit_charging x N; linarith

/-! ## Pair contribution and §3.1(5) -/

/-- `c₀ = cos(2π/9)`. -/
noncomputable def c0 : ℝ := Real.cos (2 * π / 9)

lemma c0_pos : 0 < c0 := by
  unfold c0
  apply Real.cos_pos_of_mem_Ioo
  constructor <;> nlinarith [Real.pi_pos]

lemma pair_cos_ge (x : ℝ) (j : ℕ) (h : trit x j = trit x (j + 1) ∧ trit x j ≠ 1) :
    c0 ≤ cs x j := by
  obtain ⟨he, hne⟩ := h
  have hf := frac_succ x j
  have hnn := frac_nonneg x j
  rw [cs_eq_frac]
  have key : frac x j < 1 / 9 ∨ 8 / 9 ≤ frac x j := by
    rcases trit_cases x j with h0 | h1 | h2
    · left
      have h0' : trit x (j + 1) = 0 := by rw [← he]; exact h0
      have := (trit_zero_iff x (j + 1)).1 h0'
      rw [hf, h0] at this; push_cast at this; linarith
    · exact absurd h1 hne
    · right
      have h2' : trit x (j + 1) = 2 := by rw [← he]; exact h2
      have := (trit_two_iff x (j + 1)).1 h2'
      rw [hf, h2] at this; push_cast at this; linarith
  have := cos_ge_of_near (s := 1 / 9) (by norm_num) hnn (frac_lt_one x j)
    (by rcases key with k | k
        · exact Or.inl k.le
        · exact Or.inr (by linarith))
  unfold c0
  rw [show 2 * π / 9 = 2 * π * (1 / 9) by ring]
  exact this

/-- Each counted pair `00`/`22` contributes at least `c₀` to the absolute cosine sum. -/
theorem pair_cosine_bound (x : ℝ) (N : ℕ) : c0 * (G x N : ℝ) ≤ A x N := by
  unfold G A
  set F := (range (N - 1)).filter (fun j => trit x j = trit x (j + 1) ∧ trit x j ≠ 1) with hF
  have hsub : F ⊆ range N := by
    intro j hj
    have := (Finset.mem_filter.mp hj).1
    rw [Finset.mem_range] at this ⊢; omega
  calc c0 * (F.card : ℝ) = ∑ _j ∈ F, c0 := by simp [mul_comm]
    _ ≤ ∑ j ∈ F, |cs x j| := Finset.sum_le_sum fun j hj =>
        le_trans (pair_cos_ge x j (Finset.mem_filter.mp hj).2) (le_abs_self _)
    _ ≤ ∑ j ∈ range N, |cs x j| :=
        Finset.sum_le_sum_of_subset_of_nonneg hsub fun _ _ _ => abs_nonneg _

/-- **Dispatch §3.1(5), sharpened:** `7R_N + 10 C_1 + 5 ≥ 3 c₀ G`. -/
theorem dispatch_3_1_5_sharp (x : ℝ) (N : ℕ) :
    3 * c0 * (G x N : ℝ) ≤ 7 * R x N + 10 * (C x 1 N : ℝ) + 5 := by
  have h1 := middle_trit_charging x N
  have h2 := pair_cosine_bound x N
  nlinarith [c0_pos]

/-- **Dispatch §3.1(5) as stated:**
`7R_N + (10 + 3c₀) C + 10 ≥ 3c₀ (G + C)` with `C = C_1(x;N)`. -/
theorem dispatch_3_1_5 (x : ℝ) (N : ℕ) :
    3 * c0 * ((G x N : ℝ) + (C x 1 N : ℝ)) ≤
      7 * R x N + (10 + 3 * c0) * (C x 1 N : ℝ) + 10 := by
  have := dispatch_3_1_5_sharp x N
  nlinarith [c0_pos]

/-! ## §3.1(6): trit 1 of `2x` versus the outer trits of `x` -/

/-- `σ_j`: the fractional part `t_j` lies in the upper half. -/
def sig (x : ℝ) (j : ℕ) : Prop := 1 / 2 ≤ frac x j

lemma frac_double (x : ℝ) (j : ℕ) : frac (2 * x) j = Int.fract (2 * frac x j) := by
  unfold frac
  have h := Int.floor_add_fract ((3:ℝ) ^ j * x)
  have : (3:ℝ) ^ j * (2 * x)
      = 2 * Int.fract ((3:ℝ) ^ j * x) + ((2 * ⌊(3:ℝ) ^ j * x⌋ : ℤ) : ℝ) := by
    push_cast; linarith
  rw [this, Int.fract_add_intCast]

lemma fract_of_mem (v : ℝ) (k : ℤ) (h1 : (k : ℝ) ≤ v) (h2 : v < k + 1) :
    Int.fract v = v - k := by
  rw [Int.fract_eq_iff]; exact ⟨by linarith, by linarith, k, by ring⟩

/-- Real-variable core of §3.1(6): for `f ∈ [0,1)`, the fractional part of `2f` lies in `[1/3,2/3)`
iff `f` and `{3f}` lie on opposite sides of `1/2`. -/
lemma double_core (f : ℝ) (h0 : 0 ≤ f) (h1 : f < 1) :
    (1 / 3 ≤ Int.fract (2 * f) ∧ Int.fract (2 * f) < 2 / 3) ↔
      (1 / 2 ≤ f ↔ ¬ 1 / 2 ≤ 3 * f - (⌊3 * f⌋ : ℝ)) := by
  have fl : ∀ k : ℤ, (k : ℝ) ≤ 3 * f → 3 * f < k + 1 → ⌊3 * f⌋ = k := fun k a b =>
    Int.floor_eq_iff.mpr ⟨a, b⟩
  by_cases a1 : f < 1 / 6
  · rw [fl 0 (by push_cast; linarith) (by push_cast; linarith),
      fract_of_mem (2 * f) 0 (by push_cast; linarith) (by push_cast; linarith)]
    simp only [Int.cast_zero, sub_zero]
    have p1 : ¬ (1 / 3 ≤ 2 * f) := by intro h; linarith
    have p2 : ¬ (1 / 2 ≤ f) := by intro h; linarith
    have p3 : ¬ (1 / 2 ≤ 3 * f) := by intro h; linarith
    simp only [eq_false p1, eq_false p2, eq_false p3]
    simp
  by_cases a2 : f < 1 / 3
  · rw [fl 0 (by push_cast; linarith) (by push_cast; linarith),
      fract_of_mem (2 * f) 0 (by push_cast; linarith) (by push_cast; linarith)]
    simp only [Int.cast_zero, sub_zero]
    have p1 : 1 / 3 ≤ 2 * f := by linarith
    have p1' : 2 * f < 2 / 3 := by linarith
    have p2 : ¬ (1 / 2 ≤ f) := by intro h; linarith
    have p3 : 1 / 2 ≤ 3 * f := by linarith
    simp only [eq_true p1, eq_true p1', eq_false p2, eq_true p3]
    simp
  by_cases a3 : f < 1 / 2
  · rw [fl 1 (by push_cast; linarith) (by push_cast; linarith),
      fract_of_mem (2 * f) 0 (by push_cast; linarith) (by push_cast; linarith)]
    simp only [Int.cast_zero, Int.cast_one, sub_zero]
    have p1 : ¬ (2 * f < 2 / 3) := by intro h; linarith
    have p2 : ¬ (1 / 2 ≤ f) := by intro h; linarith
    have p3 : ¬ (1 / 2 ≤ 3 * f - 1) := by intro h; linarith
    simp only [eq_false p1, eq_false p2, eq_false p3]
    simp
  by_cases a4 : f < 2 / 3
  · rw [fl 1 (by push_cast; linarith) (by push_cast; linarith),
      fract_of_mem (2 * f) 1 (by push_cast; linarith) (by push_cast; linarith)]
    simp only [Int.cast_one]
    have p1 : ¬ (1 / 3 ≤ 2 * f - 1) := by intro h; linarith
    have p2 : 1 / 2 ≤ f := by linarith
    have p3 : 1 / 2 ≤ 3 * f - 1 := by linarith
    simp only [eq_false p1, eq_true p2, eq_true p3]
    simp
  by_cases a5 : f < 5 / 6
  · rw [fl 2 (by push_cast; linarith) (by push_cast; linarith),
      fract_of_mem (2 * f) 1 (by push_cast; linarith) (by push_cast; linarith)]
    simp only [Int.cast_one, Int.cast_ofNat]
    have p1 : 1 / 3 ≤ 2 * f - 1 := by linarith
    have p1' : 2 * f - 1 < 2 / 3 := by linarith
    have p2 : 1 / 2 ≤ f := by linarith
    have p3 : ¬ (1 / 2 ≤ 3 * f - 2) := by intro h; linarith
    simp only [eq_true p1, eq_true p1', eq_true p2, eq_false p3]
    simp
  · rw [fl 2 (by push_cast; linarith) (by push_cast; linarith),
      fract_of_mem (2 * f) 1 (by push_cast; linarith) (by push_cast; linarith)]
    simp only [Int.cast_one, Int.cast_ofNat]
    have p1 : ¬ (2 * f - 1 < 2 / 3) := by intro h; linarith
    have p2 : 1 / 2 ≤ f := by linarith
    have p3 : 1 / 2 ≤ 3 * f - 2 := by linarith
    simp only [eq_false p1, eq_true p2, eq_true p3]
    simp

/-- Digit `1` of `2x` occurs exactly where the half-indicator `σ` changes: the identity behind
§3.1(6). -/
lemma trit_double_eq_one_iff (x : ℝ) (j : ℕ) :
    trit (2 * x) j = 1 ↔ (sig x j ↔ ¬ sig x (j + 1)) := by
  rw [trit_one_iff, frac_double]
  have := double_core (frac x j) (frac_nonneg x j) (frac_lt_one x j)
  unfold sig
  rw [frac_succ]
  exact this

/-- upward crossings of the half-line -/
noncomputable def U (x : ℝ) (N : ℕ) : ℕ :=
  ((range N).filter (fun j => ¬ sig x j ∧ sig x (j + 1))).card
/-- downward crossings of the half-line -/
noncomputable def D (x : ℝ) (N : ℕ) : ℕ :=
  ((range N).filter (fun j => sig x j ∧ ¬ sig x (j + 1))).card

lemma sig_succ_of_trit_one (x : ℝ) (j : ℕ) (h : trit x j = 1) : sig x (j + 1) ↔ sig x j := by
  have hf := frac_succ x j
  have := (trit_one_iff x j).1 h
  unfold sig; rw [hf, h]; push_cast
  constructor <;> intro k <;> linarith

lemma up_trit_zero (x : ℝ) (j : ℕ) (h : ¬ sig x j ∧ sig x (j + 1)) : trit x j = 0 := by
  rcases trit_cases x j with t | t | t
  · exact t
  · exact absurd ((sig_succ_of_trit_one x j t).1 h.2) h.1
  · exfalso; apply h.1; unfold sig; linarith [(trit_two_iff x j).1 t]

lemma down_trit_two (x : ℝ) (j : ℕ) (h : sig x j ∧ ¬ sig x (j + 1)) : trit x j = 2 := by
  rcases trit_cases x j with t | t | t
  · exfalso; have := (trit_zero_iff x j).1 t; unfold sig at h; linarith [h.1]
  · exact absurd ((sig_succ_of_trit_one x j t).2 h.1) h.2
  · exact t

lemma U_le_C0 (x : ℝ) (N : ℕ) : U x N ≤ C x 0 N := by
  unfold U C
  apply Finset.card_le_card
  intro j hj
  rw [Finset.mem_filter] at hj ⊢
  exact ⟨hj.1, up_trit_zero x j hj.2⟩

lemma D_le_C2 (x : ℝ) (N : ℕ) : D x N ≤ C x 2 N := by
  unfold D C
  apply Finset.card_le_card
  intro j hj
  rw [Finset.mem_filter] at hj ⊢
  exact ⟨hj.1, down_trit_two x j hj.2⟩

/-- `C_1(2x;N)` equals the number of crossings of the half-line by the orbit `t_0,…,t_N`. -/
lemma C_double_eq (x : ℝ) (N : ℕ) : C (2 * x) 1 N = U x N + D x N := by
  unfold C U D
  rw [Finset.card_filter, Finset.card_filter, Finset.card_filter, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun j _ => ?_
  have := trit_double_eq_one_iff x j
  by_cases h : trit (2 * x) j = 1
  · have h' := this.1 h
    by_cases hs : sig x j <;> by_cases hs' : sig x (j + 1) <;> simp_all
  · have h' : ¬ (sig x j ↔ ¬ sig x (j + 1)) := fun k => h (this.2 k)
    by_cases hs : sig x j <;> by_cases hs' : sig x (j + 1) <;> simp_all

/-- `U − D = σ_N − σ_0`. -/
lemma U_sub_D (x : ℝ) (N : ℕ) :
    (U x N : ℤ) - D x N = (if sig x N then 1 else 0) - (if sig x 0 then 1 else 0) := by
  have hU : (U x N : ℤ) = ∑ j ∈ range N, (if ¬ sig x j ∧ sig x (j + 1) then (1 : ℤ) else 0) := by
    unfold U; rw [Finset.card_filter]; push_cast; rfl
  have hD : (D x N : ℤ) = ∑ j ∈ range N, (if sig x j ∧ ¬ sig x (j + 1) then (1 : ℤ) else 0) := by
    unfold D; rw [Finset.card_filter]; push_cast; rfl
  rw [hU, hD, ← Finset.sum_sub_distrib]
  rw [← Finset.sum_range_sub (fun j => if sig x j then (1 : ℤ) else 0) N]
  refine Finset.sum_congr rfl fun j _ => ?_
  by_cases hs : sig x j <;> by_cases hs' : sig x (j + 1) <;> simp [hs, hs']

/-- **Dispatch §3.1(6), exact form.** For every real `x` and `N`:
`C_1(2x;N) = U + D` with `|U − D| ≤ 1`, `U ≤ C_0(x;N)`, `D ≤ C_2(x;N)`; hence
`C_1(2x;N) ≤ 2·min(C_0(x;N), C_2(x;N)) + 1`. -/
theorem trit_one_double_count (x : ℝ) (N : ℕ) :
    C (2 * x) 1 N ≤ 2 * min (C x 0 N) (C x 2 N) + 1 := by
  have h1 := C_double_eq x N
  have h2 := U_sub_D x N
  have h3 := U_le_C0 x N
  have h4 := D_le_C2 x N
  by_cases a : sig x N <;> by_cases b : sig x 0 <;> simp [a, b] at h2 <;> omega

/-- **Sharper constant.** With `κ = 253/100` (sharp value `κ* ≈ 2.53209`):
`2κ C_1 ≥ (κ−1)A_N − (κ+1)R_N − κ`, i.e. `5.06 C_1 ≥ 1.53 A_N − 3.53 R_N − 2.53`,
equivalently `C_1 ≥ 0.30237 A_N − 0.69763 R_N − 0.5`. -/
theorem middle_trit_charging_sharp (x : ℝ) (N : ℕ) :
    (253 / 100 - 1) * A x N - (253 / 100 + 1) * R x N - 253 / 100
      ≤ 2 * (253 / 100) * (C x 1 N : ℝ) :=
  charging_of (253 / 100) (by norm_num) charge_253 x N

end NormalityChecker.Phase70Cosine
