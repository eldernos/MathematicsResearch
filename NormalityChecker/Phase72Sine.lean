module

public import NormalityChecker.Phase70Cosine

/-! # Phase 72 · B: a signed sine estimate on finite ternary blocks

For a real `x` put `s_j = sin(2π 3^j x)`, `t_j = {3^j x}` and let `trit x j = ⌊3 t_j⌋`
be the actual ternary digit in position `j+1` (the conventions of `Phase70Cosine`).
For a block `I = [u, v)` put

* `S_I = Σ_{j ∈ I} s_j`,
* `E_I = Σ_{j ∈ I} (1 - cos(4π 3^j x)) = 2 Σ_{j ∈ I} s_j^2`,
* `C_d(I)` = number of `j ∈ [u, v)` with `trit x j = d`, i.e. digit `d` in positions
  `u+1, …, v`.

With `σ = +1` for `d = 2`, `σ = -1` for `d = 0` (uniformly `σ = d - 1`) and
`K = π (1 + 1/√2)^2` we prove the finite inequality (B) of Dispatch §5:

  `E_I/√2 - σ S_I - σ (s_u - s_v)/4 ≤ K (C_d(I) + 1/2)`,

for every real `x` (no irrationality is needed) and every `u ≤ v`, together with the
sharper endpoint-loss form in which `1/2` is replaced by `P(v) - P(u)` for an explicit
potential `0 ≤ P ≤ 1/2`.  No infinite sums occur: the future-digit charge is replaced by
the finite potential `P_j = max(t_j - 1/2, 0)` (resp. `max(1/2 - t_j, 0)`), which obeys
`3 P_j ≤ [trit x j = d] + P_{j+1}` and telescopes.

Consequences proved here: if `E_N/√2 - σ S_N` is unbounded then `d` recurs; under the
hypothesis `E_N → ∞` a relative margin `σ S_N ≤ (1/√2 - ε) E_N` infinitely often also
forces recurrence.  The periodic point `x = 1/8` shows the coefficient `1/√2` cannot be
increased with any bounded endpoint cost.
-/

@[expose] public section

set_option autoImplicit false
open Finset Real
open scoped Classical

namespace NormalityChecker.Phase72Sine

open NormalityChecker.Phase70Cosine (frac trit frac_nonneg frac_lt_one frac_succ trit_cases)

/-! ## Constants -/

/-- `r = 1/√2 = √2/2`. -/
noncomputable def r : ℝ := Real.sqrt 2 / 2

lemma r_sq : r ^ 2 = 1 / 2 := by
  unfold r; rw [div_pow, Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)]; norm_num

lemma r_pos : 0 < r := by unfold r; positivity

lemma r_eq_inv : r = 1 / Real.sqrt 2 := by
  unfold r
  have h : Real.sqrt 2 ≠ 0 := by positivity
  field_simp
  rw [Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)]

/-- `K = π (1 + 1/√2)^2`. -/
noncomputable def K : ℝ := π * (1 + r) ^ 2

lemma K_pos : 0 < K := by unfold K; have := r_pos; have := Real.pi_pos; positivity

/-! ## Abstract core: an algebraic identity and a telescoping potential -/

/-- Triple-angle summation identity: for `w_{j+1} = 3 w_j - 4 w_j^3`,
`Σ w_j (w_j - 1/√2)^2 = Σ w_j + (w_u - w_v)/4 - √2 Σ w_j^2`. -/
lemma cubic_identity (w : ℕ → ℝ) (hw : ∀ j, w (j + 1) = 3 * w j - 4 * w j ^ 3)
    (u v : ℕ) (huv : u ≤ v) :
    ∑ j ∈ Ico u v, w j * (w j - r) ^ 2
      = ∑ j ∈ Ico u v, w j + (w u - w v) / 4 - Real.sqrt 2 * ∑ j ∈ Ico u v, w j ^ 2 := by
  induction v, huv using Nat.le_induction with
  | base => simp
  | succ n hn ih =>
    rw [Finset.sum_Ico_succ_top hn, Finset.sum_Ico_succ_top hn, Finset.sum_Ico_succ_top hn,
      ih, hw n]
    have h2 : Real.sqrt 2 = 2 * r := by unfold r; ring
    rw [h2]
    linear_combination (w n) * r_sq

/-- Telescoping of a potential with `3 P_j ≤ c_j + P_{j+1}`. -/
lemma potential_telescope (P c : ℕ → ℝ) (hP : ∀ j, 3 * P j ≤ c j + P (j + 1))
    (u v : ℕ) (huv : u ≤ v) :
    2 * ∑ j ∈ Ico u v, P j ≤ ∑ j ∈ Ico u v, c j + P v - P u := by
  induction v, huv using Nat.le_induction with
  | base => simp
  | succ n hn ih =>
    rw [Finset.sum_Ico_succ_top hn, Finset.sum_Ico_succ_top hn]
    have := hP n
    linarith

/-- The abstract signed estimate with exact endpoint losses. -/
theorem core_bound (w P c : ℕ → ℝ)
    (hw : ∀ j, w (j + 1) = 3 * w j - 4 * w j ^ 3)
    (hw1 : ∀ j, -1 ≤ w j)
    (hneg : ∀ j, -w j ≤ 2 * π * P j)
    (hP0 : ∀ j, 0 ≤ P j)
    (hP : ∀ j, 3 * P j ≤ c j + P (j + 1))
    (u v : ℕ) (huv : u ≤ v) :
    Real.sqrt 2 * ∑ j ∈ Ico u v, w j ^ 2 - ∑ j ∈ Ico u v, w j - (w u - w v) / 4
      ≤ K * (∑ j ∈ Ico u v, c j + P v - P u) := by
  have hid := cubic_identity w hw u v huv
  have htel := potential_telescope P c hP u v huv
  have hr := r_pos
  have hpi := Real.pi_pos
  have hterm : ∀ j, -(2 * π * (1 + r) ^ 2 * P j) ≤ w j * (w j - r) ^ 2 := by
    intro j
    rcases le_or_gt 0 (w j) with h | h
    · have h1 : 0 ≤ w j * (w j - r) ^ 2 := mul_nonneg h (sq_nonneg _)
      have h2 : 0 ≤ 2 * π * (1 + r) ^ 2 * P j := by have := hP0 j; positivity
      linarith
    · have hsq : (w j - r) ^ 2 ≤ (1 + r) ^ 2 := by
        have := hw1 j
        nlinarith [mul_nonneg (show (0:ℝ) ≤ 1 + w j by linarith)
          (show (0:ℝ) ≤ 1 + 2 * r - w j by linarith)]
      have h1 : (-w j) * (w j - r) ^ 2 ≤ (2 * π * P j) * (1 + r) ^ 2 :=
        mul_le_mul (hneg j) hsq (sq_nonneg _) (by have := hP0 j; positivity)
      have e1 : w j * (w j - r) ^ 2 = -((-w j) * (w j - r) ^ 2) := by ring
      have e2 : 2 * π * (1 + r) ^ 2 * P j = (2 * π * P j) * (1 + r) ^ 2 := by ring
      rw [e1, e2]
      exact neg_le_neg h1
  have hsum : -(2 * π * (1 + r) ^ 2 * ∑ j ∈ Ico u v, P j)
      ≤ ∑ j ∈ Ico u v, w j * (w j - r) ^ 2 := by
    rw [Finset.mul_sum, ← Finset.sum_neg_distrib]
    exact Finset.sum_le_sum (fun j _ => hterm j)
  have hK : 0 ≤ π * (1 + r) ^ 2 := by positivity
  have hm := mul_le_mul_of_nonneg_left htel hK
  unfold K
  have e3 : 2 * π * (1 + r) ^ 2 * ∑ j ∈ Ico u v, P j
      = π * (1 + r) ^ 2 * (2 * ∑ j ∈ Ico u v, P j) := by ring
  linarith

/-! ## The actual digits: definitions -/

/-- `s_j = sin(2π 3^j x)`. -/
noncomputable def sn (x : ℝ) (j : ℕ) : ℝ := Real.sin (2 * π * ((3:ℝ) ^ j * x))

/-- `S_I = Σ_{u ≤ j < v} s_j`. -/
noncomputable def S (x : ℝ) (u v : ℕ) : ℝ := ∑ j ∈ Ico u v, sn x j

/-- `E_I = Σ_{u ≤ j < v} (1 - cos(4π 3^j x))`. -/
noncomputable def E (x : ℝ) (u v : ℕ) : ℝ :=
  ∑ j ∈ Ico u v, (1 - Real.cos (4 * π * ((3:ℝ) ^ j * x)))

/-- `C_d(I)`: number of `u ≤ j < v` with `trit x j = d` (digit `d` in positions `u+1..v`). -/
noncomputable def Cnt (x : ℝ) (d : ℤ) (u v : ℕ) : ℕ :=
  ((Ico u v).filter (fun j => trit x j = d)).card

/-- Potential for `d = 2`: `max(t_j - 1/2, 0)`. -/
noncomputable def P2 (x : ℝ) (j : ℕ) : ℝ := max (frac x j - 1 / 2) 0

/-- Potential for `d = 0`: `max(1/2 - t_j, 0)`. -/
noncomputable def P0 (x : ℝ) (j : ℕ) : ℝ := max (1 / 2 - frac x j) 0

/-! ## Basic facts -/

lemma Cnt_range (x : ℝ) (d : ℤ) (N : ℕ) :
    Cnt x d 0 N = NormalityChecker.Phase70Cosine.C x d N := by
  unfold Cnt NormalityChecker.Phase70Cosine.C
  rw [Finset.range_eq_Ico]

lemma Cnt_cast (x : ℝ) (d : ℤ) (u v : ℕ) :
    (Cnt x d u v : ℝ) = ∑ j ∈ Ico u v, (if trit x j = d then (1:ℝ) else 0) := by
  unfold Cnt
  rw [Finset.sum_boole]

lemma sn_eq_frac (x : ℝ) (j : ℕ) : sn x j = Real.sin (2 * π * frac x j) := by
  unfold sn frac
  have := Int.floor_add_fract ((3:ℝ) ^ j * x)
  conv_lhs => rw [← this]
  rw [show 2 * π * ((⌊(3:ℝ) ^ j * x⌋ : ℝ) + Int.fract ((3:ℝ) ^ j * x))
      = 2 * π * Int.fract ((3:ℝ) ^ j * x) + (⌊(3:ℝ) ^ j * x⌋ : ℤ) * (2 * π) by ring,
    Real.sin_add_int_mul_two_pi]

lemma sn_succ (x : ℝ) (j : ℕ) : sn x (j + 1) = 3 * sn x j - 4 * sn x j ^ 3 := by
  unfold sn
  rw [show 2 * π * ((3:ℝ) ^ (j + 1) * x) = 3 * (2 * π * ((3:ℝ) ^ j * x)) by ring,
    Real.sin_three_mul]

lemma sn_ge (x : ℝ) (j : ℕ) : -1 ≤ sn x j := Real.neg_one_le_sin _
lemma sn_le (x : ℝ) (j : ℕ) : sn x j ≤ 1 := Real.sin_le_one _

lemma E_eq (x : ℝ) (u v : ℕ) : E x u v = 2 * ∑ j ∈ Ico u v, sn x j ^ 2 := by
  unfold E sn
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  rw [show 4 * π * ((3:ℝ) ^ j * x) = 2 * (2 * π * ((3:ℝ) ^ j * x)) by ring, Real.cos_two_mul]
  have := Real.sin_sq_add_cos_sq (2 * π * ((3:ℝ) ^ j * x))
  linarith

lemma E_div_sqrt (x : ℝ) (u v : ℕ) :
    E x u v / Real.sqrt 2 = Real.sqrt 2 * ∑ j ∈ Ico u v, sn x j ^ 2 := by
  rw [E_eq, mul_div_right_comm, Real.div_sqrt]

lemma E_nonneg (x : ℝ) (u v : ℕ) : 0 ≤ E x u v := by
  rw [E_eq]; positivity

lemma P2_nonneg (x : ℝ) (j : ℕ) : 0 ≤ P2 x j := le_max_right _ _
lemma P0_nonneg (x : ℝ) (j : ℕ) : 0 ≤ P0 x j := le_max_right _ _

lemma P2_le_half (x : ℝ) (j : ℕ) : P2 x j ≤ 1 / 2 := by
  unfold P2
  have := frac_lt_one x j
  exact max_le (by linarith) (by norm_num)

lemma P0_le_half (x : ℝ) (j : ℕ) : P0 x j ≤ 1 / 2 := by
  unfold P0
  have := frac_nonneg x j
  exact max_le (by linarith) (by norm_num)

/-- Lipschitz charge for `d = 2`: `-s_j ≤ 2π max(t_j - 1/2, 0)`. -/
lemma neg_sn_le (x : ℝ) (j : ℕ) : -sn x j ≤ 2 * π * P2 x j := by
  rw [sn_eq_frac]; unfold P2
  have hf0 := frac_nonneg x j
  have hf1 := frac_lt_one x j
  have hpi := Real.pi_pos
  have hmx : 0 ≤ 2 * π * max (frac x j - 1 / 2) 0 :=
    mul_nonneg (by positivity) (le_max_right _ _)
  rcases le_or_gt (1 / 2) (frac x j) with h | h
  · have hs : -Real.sin (2 * π * frac x j) = Real.sin (2 * π * (frac x j - 1 / 2)) := by
      rw [show 2 * π * (frac x j - 1 / 2) = 2 * π * frac x j - π by ring, Real.sin_sub_pi]
    rw [hs]
    have h1 := Real.sin_le (show 0 ≤ 2 * π * (frac x j - 1 / 2) by nlinarith)
    have h2 : 2 * π * (frac x j - 1 / 2) ≤ 2 * π * max (frac x j - 1 / 2) 0 :=
      mul_le_mul_of_nonneg_left (le_max_left _ _) (by positivity)
    linarith
  · have : 0 ≤ Real.sin (2 * π * frac x j) :=
      Real.sin_nonneg_of_nonneg_of_le_pi (by positivity) (by nlinarith)
    linarith

/-- Lipschitz charge for `d = 0`: `s_j ≤ 2π max(1/2 - t_j, 0)`. -/
lemma sn_le_P0 (x : ℝ) (j : ℕ) : sn x j ≤ 2 * π * P0 x j := by
  rw [sn_eq_frac]; unfold P0
  have hf0 := frac_nonneg x j
  have hf1 := frac_lt_one x j
  have hpi := Real.pi_pos
  have hmx : 0 ≤ 2 * π * max (1 / 2 - frac x j) 0 :=
    mul_nonneg (by positivity) (le_max_right _ _)
  rcases le_or_gt (frac x j) (1 / 2) with h | h
  · have hs : Real.sin (2 * π * frac x j) = Real.sin (2 * π * (1 / 2 - frac x j)) := by
      rw [show 2 * π * (1 / 2 - frac x j) = π - 2 * π * frac x j by ring, Real.sin_pi_sub]
    rw [hs]
    have h1 := Real.sin_le (show 0 ≤ 2 * π * (1 / 2 - frac x j) by nlinarith)
    have h2 : 2 * π * (1 / 2 - frac x j) ≤ 2 * π * max (1 / 2 - frac x j) 0 :=
      mul_le_mul_of_nonneg_left (le_max_left _ _) (by positivity)
    linarith
  · have hs : Real.sin (2 * π * frac x j) = -Real.sin (2 * π * frac x j - π) := by
      rw [Real.sin_sub_pi]; ring
    have : 0 ≤ Real.sin (2 * π * frac x j - π) :=
      Real.sin_nonneg_of_nonneg_of_le_pi (by nlinarith) (by nlinarith)
    linarith

lemma max_step (a b c : ℝ) (h : a ≤ (c + b) / 3) (hc : 0 ≤ c) :
    3 * max a 0 ≤ c + max b 0 := by
  have h1 := le_max_left b 0
  have h2 := le_max_right b 0
  rcases max_cases a 0 with ⟨h3, _⟩ | ⟨h3, _⟩ <;> rw [h3] <;> linarith

/-- One-step potential inequality for `d = 2`: `3 P2_j ≤ [d_{j+1} = 2] + P2_{j+1}`. -/
lemma P2_step (x : ℝ) (j : ℕ) :
    3 * P2 x j ≤ (if trit x j = 2 then (1:ℝ) else 0) + P2 x (j + 1) := by
  unfold P2
  have hs := frac_succ x j
  rcases trit_cases x j with h | h | h
  · rw [show (if trit x j = 2 then (1:ℝ) else 0) = 0 by simp [h]]; rw [h] at hs; push_cast at hs
    exact max_step _ _ _ (by linarith) le_rfl
  · rw [show (if trit x j = 2 then (1:ℝ) else 0) = 0 by simp [h]]; rw [h] at hs; push_cast at hs
    exact max_step _ _ _ (by linarith) le_rfl
  · rw [show (if trit x j = 2 then (1:ℝ) else 0) = 1 by simp [h]]; rw [h] at hs; push_cast at hs
    exact max_step _ _ _ (by linarith) zero_le_one

/-- One-step potential inequality for `d = 0`: `3 P0_j ≤ [d_{j+1} = 0] + P0_{j+1}`. -/
lemma P0_step (x : ℝ) (j : ℕ) :
    3 * P0 x j ≤ (if trit x j = 0 then (1:ℝ) else 0) + P0 x (j + 1) := by
  unfold P0
  have hs := frac_succ x j
  rcases trit_cases x j with h | h | h
  · rw [show (if trit x j = 0 then (1:ℝ) else 0) = 1 by simp [h]]; rw [h] at hs; push_cast at hs
    exact max_step _ _ _ (by linarith) zero_le_one
  · rw [show (if trit x j = 0 then (1:ℝ) else 0) = 0 by simp [h]]; rw [h] at hs; push_cast at hs
    exact max_step _ _ _ (by linarith) le_rfl
  · rw [show (if trit x j = 0 then (1:ℝ) else 0) = 0 by simp [h]]; rw [h] at hs; push_cast at hs
    exact max_step _ _ _ (by linarith) le_rfl

/-! ## The estimate (B) on finite blocks, both signs -/

/-- (B) for `d = 2` (`σ = +1`) with exact endpoint loss `P2 v - P2 u`. -/
theorem sine_block_two_endpoint (x : ℝ) (u v : ℕ) (huv : u ≤ v) :
    E x u v / Real.sqrt 2 - S x u v - (sn x u - sn x v) / 4
      ≤ K * ((Cnt x 2 u v : ℝ) + P2 x v - P2 x u) := by
  have h := core_bound (sn x) (P2 x) (fun j => if trit x j = 2 then (1:ℝ) else 0)
    (sn_succ x) (sn_ge x) (neg_sn_le x) (P2_nonneg x) (P2_step x) u v huv
  rw [E_div_sqrt, Cnt_cast]
  exact h

/-- (B) for `d = 0` (`σ = -1`) with exact endpoint loss `P0 v - P0 u`. -/
theorem sine_block_zero_endpoint (x : ℝ) (u v : ℕ) (huv : u ≤ v) :
    E x u v / Real.sqrt 2 + S x u v + (sn x u - sn x v) / 4
      ≤ K * ((Cnt x 0 u v : ℝ) + P0 x v - P0 x u) := by
  have h := core_bound (fun j => -sn x j) (P0 x) (fun j => if trit x j = 0 then (1:ℝ) else 0)
    (fun j => by simp only [sn_succ]; ring)
    (fun j => by have := sn_le x j; linarith)
    (fun j => by simpa using sn_le_P0 x j) (P0_nonneg x) (P0_step x) u v huv
  rw [E_div_sqrt, Cnt_cast]
  simp only [neg_sq, Finset.sum_neg_distrib] at h
  unfold S
  linarith

theorem sine_block_two (x : ℝ) (u v : ℕ) (huv : u ≤ v) :
    E x u v / Real.sqrt 2 - S x u v - (sn x u - sn x v) / 4
      ≤ K * ((Cnt x 2 u v : ℝ) + 1 / 2) := by
  have h := sine_block_two_endpoint x u v huv
  have h1 := mul_le_mul_of_nonneg_left
    (show (Cnt x 2 u v : ℝ) + P2 x v - P2 x u ≤ (Cnt x 2 u v : ℝ) + 1 / 2 by
      linarith [P2_le_half x v, P2_nonneg x u]) K_pos.le
  linarith

theorem sine_block_zero (x : ℝ) (u v : ℕ) (huv : u ≤ v) :
    E x u v / Real.sqrt 2 + S x u v + (sn x u - sn x v) / 4
      ≤ K * ((Cnt x 0 u v : ℝ) + 1 / 2) := by
  have h := sine_block_zero_endpoint x u v huv
  have h1 := mul_le_mul_of_nonneg_left
    (show (Cnt x 0 u v : ℝ) + P0 x v - P0 x u ≤ (Cnt x 0 u v : ℝ) + 1 / 2 by
      linarith [P0_le_half x v, P0_nonneg x u]) K_pos.le
  linarith

/-- **(B)**, uniform in the sign: for `d ∈ {0, 2}` and `σ = d - 1`,
`E_I/√2 - σ S_I - σ (s_u - s_v)/4 ≤ π (1 + 1/√2)^2 (C_d(I) + 1/2)`. -/
theorem sine_block (x : ℝ) (d : ℤ) (hd : d = 0 ∨ d = 2) (u v : ℕ) (huv : u ≤ v) :
    E x u v / Real.sqrt 2 - ((d:ℝ) - 1) * S x u v - ((d:ℝ) - 1) * (sn x u - sn x v) / 4
      ≤ π * (1 + 1 / Real.sqrt 2) ^ 2 * ((Cnt x d u v : ℝ) + 1 / 2) := by
  rw [← r_eq_inv, ← K]
  rcases hd with rfl | rfl
  · have := sine_block_zero x u v huv
    norm_num
    linarith
  · have := sine_block_two x u v huv
    norm_num
    linarith

/-! ## Recurrence criteria -/

lemma Cnt_le_of_absent (x : ℝ) (d : ℤ) (n : ℕ) (hn : ∀ j, n ≤ j → trit x j ≠ d) (N : ℕ) :
    Cnt x d 0 N ≤ n := by
  unfold Cnt
  calc ((Ico 0 N).filter (fun j => trit x j = d)).card ≤ (range n).card := by
        apply Finset.card_le_card
        intro j hj
        simp only [mem_filter] at hj
        simp only [mem_range]
        by_contra hc
        exact hn j (by omega) hj.2
    _ = n := Finset.card_range n

/-- If the signed deficit `E_N/√2 - σ S_N` on `[0, N)` is unbounded above, the digit `d`
occurs in infinitely many positions. -/
theorem recurs_of_unbounded (x : ℝ) (d : ℤ) (hd : d = 0 ∨ d = 2)
    (h : ∀ M : ℝ, ∃ N, M < E x 0 N / Real.sqrt 2 - ((d:ℝ) - 1) * S x 0 N) :
    ∀ n : ℕ, ∃ j, n ≤ j ∧ trit x j = d := by
  by_contra hne
  push Not at hne
  obtain ⟨n, hn⟩ := hne
  obtain ⟨N, hN⟩ := h (K * ((n:ℝ) + 1 / 2) + 1 / 2)
  have hC : (Cnt x d 0 N : ℝ) ≤ n := by exact_mod_cast Cnt_le_of_absent x d n hn N
  have hKC := mul_le_mul_of_nonneg_left
    (show (Cnt x d 0 N : ℝ) + 1 / 2 ≤ (n:ℝ) + 1 / 2 by linarith) K_pos.le
  have h0 := sn_ge x 0
  have h0' := sn_le x 0
  have hN0 := sn_ge x N
  have hN0' := sn_le x N
  rcases hd with rfl | rfl
  · have := sine_block_zero x 0 N (Nat.zero_le _)
    norm_num at hN
    linarith
  · have := sine_block_two x 0 N (Nat.zero_le _)
    norm_num at hN
    linarith

/-- Relative form: if `E_N → ∞` and `σ S_N ≤ (1/√2 - ε) E_N` for infinitely many `N`,
then `d` recurs.  (The hypothesis `E_N → ∞` is discharged separately for irrational `x`.) -/
theorem recurs_of_ratio (x : ℝ) (d : ℤ) (hd : d = 0 ∨ d = 2)
    (hE : ∀ M : ℝ, ∃ N₀, ∀ N, N₀ ≤ N → M ≤ E x 0 N)
    (hS : ∃ ε > 0, ∀ N₀ : ℕ, ∃ N, N₀ ≤ N ∧
      ((d:ℝ) - 1) * S x 0 N ≤ (1 / Real.sqrt 2 - ε) * E x 0 N) :
    ∀ n : ℕ, ∃ j, n ≤ j ∧ trit x j = d := by
  obtain ⟨ε, hε, hS⟩ := hS
  apply recurs_of_unbounded x d hd
  intro M
  obtain ⟨N₀, hN₀⟩ := hE (M / ε + 1)
  obtain ⟨N, hN, hSN⟩ := hS N₀
  refine ⟨N, ?_⟩
  have hEN := hN₀ N hN
  have h1 : M < ε * E x 0 N := by
    have : ε * (M / ε + 1) ≤ ε * E x 0 N := mul_le_mul_of_nonneg_left hEN hε.le
    rw [mul_add, mul_div_cancel₀ _ hε.ne'] at this
    linarith
  have h2 : E x 0 N / Real.sqrt 2 = 1 / Real.sqrt 2 * E x 0 N := by ring
  rw [h2]
  nlinarith

/-- Both outer trits recur when `|S_N| ≤ (1/√2 - ε) E_N` along a cofinal set and `E_N → ∞`. -/
theorem both_recur_of_ratio (x : ℝ)
    (hE : ∀ M : ℝ, ∃ N₀, ∀ N, N₀ ≤ N → M ≤ E x 0 N)
    (hS : ∃ ε > 0, ∀ N₀ : ℕ, ∃ N, N₀ ≤ N ∧ |S x 0 N| ≤ (1 / Real.sqrt 2 - ε) * E x 0 N) :
    (∀ n : ℕ, ∃ j, n ≤ j ∧ trit x j = 0) ∧ (∀ n : ℕ, ∃ j, n ≤ j ∧ trit x j = 2) := by
  obtain ⟨ε, hε, hS⟩ := hS
  constructor
  · refine recurs_of_ratio x 0 (Or.inl rfl) hE ⟨ε, hε, fun N₀ => ?_⟩
    obtain ⟨N, hN, h⟩ := hS N₀
    refine ⟨N, hN, ?_⟩
    have := neg_abs_le (S x 0 N)
    simp only [Int.cast_zero]
    linarith
  · refine recurs_of_ratio x 2 (Or.inr rfl) hE ⟨ε, hε, fun N₀ => ?_⟩
    obtain ⟨N, hN, h⟩ := hS N₀
    refine ⟨N, hN, ?_⟩
    have := le_abs_self (S x 0 N)
    simp only [Int.cast_ofNat]
    linarith

/-! ## Unconditional growth of `E_N` for irrational `x` -/

/-- Signed distance from `2·3^j x` to the nearest integer. -/
noncomputable def ed (x : ℝ) (j : ℕ) : ℝ := 2 * (3:ℝ) ^ j * x - round (2 * (3:ℝ) ^ j * x)

lemma abs_ed_le (x : ℝ) (j : ℕ) : |ed x j| ≤ 1 / 2 := abs_sub_round _

lemma one_sub_cos_ge (e : ℝ) (he : |e| ≤ 1 / 2) : 8 * e ^ 2 ≤ 1 - Real.cos (2 * π * e) := by
  have hpi := Real.pi_pos
  have ht0 : 0 ≤ π * |e| := by positivity
  have ht1 : π * |e| ≤ π / 2 := by nlinarith
  have hs := Real.mul_le_sin ht0 ht1
  have h2 : 2 / π * (π * |e|) = 2 * |e| := by field_simp
  rw [h2] at hs
  have hc : Real.cos (2 * π * e) = 1 - 2 * Real.sin (π * |e|) ^ 2 := by
    rw [← Real.cos_abs, show |2 * π * e| = 2 * (π * |e|) by
      rw [abs_mul, abs_mul, abs_of_pos hpi, abs_two]; ring, Real.cos_two_mul]
    have := Real.sin_sq_add_cos_sq (π * |e|)
    linarith
  have habs : 0 ≤ 2 * |e| := by positivity
  have hsq : (2 * |e|) ^ 2 ≤ Real.sin (π * |e|) ^ 2 := by
    nlinarith [mul_nonneg (sub_nonneg.2 hs) (show 0 ≤ Real.sin (π * |e|) + 2 * |e| by linarith)]
  have h4 : (2 * |e|) ^ 2 = 4 * e ^ 2 := by rw [mul_pow, sq_abs]; norm_num
  rw [hc]
  linarith

lemma E_term_eq (x : ℝ) (j : ℕ) :
    1 - Real.cos (4 * π * ((3:ℝ) ^ j * x)) = 1 - Real.cos (2 * π * ed x j) := by
  unfold ed
  rw [show 4 * π * ((3:ℝ) ^ j * x)
      = 2 * π * (2 * (3:ℝ) ^ j * x - round (2 * (3:ℝ) ^ j * x))
        + (round (2 * (3:ℝ) ^ j * x) : ℤ) * (2 * π) by ring, Real.cos_add_int_mul_two_pi]

lemma E_term_ge (x : ℝ) (j : ℕ) : 8 * ed x j ^ 2 ≤ 1 - Real.cos (4 * π * ((3:ℝ) ^ j * x)) := by
  rw [E_term_eq]; exact one_sub_cos_ge _ (abs_ed_le x j)

lemma ed_succ (x : ℝ) (j : ℕ) (h : |ed x j| < 1 / 6) : ed x (j + 1) = 3 * ed x j := by
  unfold ed at *
  set y := 2 * (3:ℝ) ^ j * x with hy
  have h1 : 2 * (3:ℝ) ^ (j + 1) * x = 3 * (y - round y) + ((3 * round y : ℤ) : ℝ) := by
    rw [hy, pow_succ]; push_cast; ring
  rw [h1, round_add_intCast]
  have h0 : round (3 * (y - round y)) = 0 := by
    rw [round_eq, Int.floor_eq_iff]
    rw [abs_lt] at h
    constructor <;> push_cast <;> linarith [h.1, h.2]
  rw [h0]; push_cast; ring

lemma ed_eq_zero_of_small (x : ℝ) (n : ℕ) (h : ∀ j, n ≤ j → |ed x j| < 1 / 6) :
    ed x n = 0 := by
  have hk : ∀ k : ℕ, ed x (n + k) = 3 ^ k * ed x n := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      rw [← add_assoc, ed_succ x (n + k) (h _ (by omega)), ih]; ring
  by_contra hne
  have hpos : 0 < |ed x n| := abs_pos.mpr hne
  obtain ⟨k, hk'⟩ := pow_unbounded_of_one_lt (1 / (6 * |ed x n|)) (by norm_num : (1:ℝ) < 3)
  have h1 := h (n + k) (by omega)
  rw [hk, abs_mul, abs_of_pos (by positivity : (0:ℝ) < 3 ^ k)] at h1
  rw [div_lt_iff₀ (by positivity)] at hk'
  nlinarith

lemma E_mono (x : ℝ) (M N : ℕ) (h : M ≤ N) : E x 0 M ≤ E x 0 N := by
  unfold E
  apply Finset.sum_le_sum_of_subset_of_nonneg (Finset.Ico_subset_Ico_right h)
  intro j _ _
  have := Real.cos_le_one (4 * π * ((3:ℝ) ^ j * x))
  linarith

lemma E_split (x : ℝ) (N j : ℕ) (h : N ≤ j) :
    E x 0 N + (1 - Real.cos (4 * π * ((3:ℝ) ^ j * x))) ≤ E x 0 (j + 1) := by
  unfold E
  rw [← Finset.sum_Ico_consecutive _ (Nat.zero_le N) (by omega : N ≤ j + 1)]
  have : (1 - Real.cos (4 * π * ((3:ℝ) ^ j * x)))
      ≤ ∑ i ∈ Ico N (j + 1), (1 - Real.cos (4 * π * ((3:ℝ) ^ i * x))) :=
    Finset.single_le_sum (f := fun i => 1 - Real.cos (4 * π * ((3:ℝ) ^ i * x)))
      (fun i _ => by have := Real.cos_le_one (4 * π * ((3:ℝ) ^ i * x)); linarith)
      (Finset.mem_Ico.2 ⟨h, Nat.lt_succ_self j⟩)
  linarith

lemma eventually_small_of_bounded (x : ℝ) (B : ℝ) (hB : ∀ N, E x 0 N ≤ B) :
    ∃ n, ∀ j, n ≤ j → |ed x j| < 1 / 6 := by
  by_contra hne
  push Not at hne
  have key : ∀ m : ℕ, ∃ N, (2 / 9 : ℝ) * m ≤ E x 0 N := by
    intro m
    induction m with
    | zero => exact ⟨0, by simp [E]⟩
    | succ m ih =>
      obtain ⟨N, hN⟩ := ih
      obtain ⟨j, hj, hej⟩ := hne N
      refine ⟨j + 1, ?_⟩
      have h1 := E_split x N j hj
      have h2 := E_term_ge x j
      have h3 : (1 / 6 : ℝ) ^ 2 ≤ ed x j ^ 2 := by
        have := sq_abs (ed x j); nlinarith [hej]
      push_cast
      nlinarith
  obtain ⟨m, hm⟩ := exists_nat_gt (9 / 2 * B)
  obtain ⟨N, hN⟩ := key m
  have := hB N
  linarith

/-- For irrational `x`, `E_N = Σ_{j<N} (1 - cos(4π 3^j x)) → ∞`. -/
theorem E_tendsto_of_irrational (x : ℝ) (hx : Irrational x) :
    ∀ M : ℝ, ∃ N₀, ∀ N, N₀ ≤ N → M ≤ E x 0 N := by
  by_contra hne
  push Not at hne
  obtain ⟨M, hM⟩ := hne
  have hB : ∀ N, E x 0 N ≤ M := by
    intro N
    obtain ⟨N', hN', h'⟩ := hM N
    linarith [E_mono x N N' hN']
  obtain ⟨n, hn⟩ := eventually_small_of_bounded x M hB
  have h0 := ed_eq_zero_of_small x n hn
  unfold ed at h0
  have hirr : Irrational (((2 * 3 ^ n : ℕ) : ℝ) * x) := hx.natCast_mul (by positivity)
  apply hirr.ne_int (round (2 * (3:ℝ) ^ n * x))
  push_cast
  linarith

/-- Relative criterion for irrational `x`, with no growth hypothesis. -/
theorem recurs_of_ratio_irrational (x : ℝ) (hx : Irrational x) (d : ℤ) (hd : d = 0 ∨ d = 2)
    (hS : ∃ ε > 0, ∀ N₀ : ℕ, ∃ N, N₀ ≤ N ∧
      ((d:ℝ) - 1) * S x 0 N ≤ (1 / Real.sqrt 2 - ε) * E x 0 N) :
    ∀ n : ℕ, ∃ j, n ≤ j ∧ trit x j = d :=
  recurs_of_ratio x d hd (E_tendsto_of_irrational x hx) hS

/-- Both outer trits of an irrational `x` recur if `|S_N| ≤ (1/√2 - ε) E_N` cofinally. -/
theorem both_recur_of_ratio_irrational (x : ℝ) (hx : Irrational x)
    (hS : ∃ ε > 0, ∀ N₀ : ℕ, ∃ N, N₀ ≤ N ∧ |S x 0 N| ≤ (1 / Real.sqrt 2 - ε) * E x 0 N) :
    (∀ n : ℕ, ∃ j, n ≤ j ∧ trit x j = 0) ∧ (∀ n : ℕ, ∃ j, n ≤ j ∧ trit x j = 2) :=
  both_recur_of_ratio x (E_tendsto_of_irrational x hx) hS

/-! ## Sharpness of the coefficient `1/√2`: the periodic point `x = 1/8 = 0.0101…₃` -/

lemma pow3_mod8 (j : ℕ) : 3 ^ j % 8 = 1 ∨ 3 ^ j % 8 = 3 := by
  induction j with
  | zero => left; norm_num
  | succ j ih => rw [pow_succ, Nat.mul_mod]; rcases ih with h | h <;> rw [h] <;> norm_num

lemma eighth_frac (j : ℕ) :
    ∃ m : ℕ, (m = 1 ∨ m = 3) ∧ ∃ q : ℕ, (3:ℝ) ^ j * (1 / 8) = (m:ℝ) / 8 + q := by
  refine ⟨3 ^ j % 8, pow3_mod8 j, 3 ^ j / 8, ?_⟩
  have h : ((3 ^ j % 8 + 8 * (3 ^ j / 8) : ℕ) : ℝ) = ((3 ^ j : ℕ) : ℝ) := by
    rw [Nat.mod_add_div]
  push_cast at h
  linarith

lemma sn_eighth (j : ℕ) : sn (1 / 8) j = r := by
  obtain ⟨m, hm, q, hq⟩ := eighth_frac j
  unfold sn
  rw [hq, show 2 * π * ((m:ℝ) / 8 + q) = 2 * π * ((m:ℝ) / 8) + ((q:ℤ):ℝ) * (2 * π) by
    push_cast; ring, Real.sin_add_int_mul_two_pi]
  unfold r
  rcases hm with rfl | rfl
  · rw [show 2 * π * (((1:ℕ):ℝ) / 8) = π / 4 by push_cast; ring, Real.sin_pi_div_four]
  · rw [show 2 * π * (((3:ℕ):ℝ) / 8) = π - π / 4 by push_cast; ring, Real.sin_pi_sub,
      Real.sin_pi_div_four]

lemma trit_eighth (j : ℕ) : trit (1 / 8) j ≠ 2 := by
  obtain ⟨m, hm, q, hq⟩ := eighth_frac j
  have hf : frac (1 / 8) j = (m:ℝ) / 8 := by
    unfold frac
    rw [hq, Int.fract_add_natCast, Int.fract_eq_self]
    rcases hm with rfl | rfl <;> norm_num
  rw [Ne, NormalityChecker.Phase70Cosine.trit_two_iff, hf]
  rcases hm with rfl | rfl <;> norm_num

/-- At `x = 1/8` the signed sine is constantly `1/√2`, no digit `2` occurs, and the left side
of (B) for `d = 2` vanishes identically on every block. -/
theorem eighth_exact (u v : ℕ) :
    E (1 / 8) u v / Real.sqrt 2 - S (1 / 8) u v - (sn (1 / 8) u - sn (1 / 8) v) / 4 = 0
    ∧ Cnt (1 / 8) 2 u v = 0 := by
  constructor
  · rw [E_div_sqrt]; unfold S
    simp only [sn_eighth, Finset.sum_const, nsmul_eq_mul]
    have h2 : Real.sqrt 2 = 2 * r := by unfold r; ring
    rw [h2]
    linear_combination (2 * ((Ico u v).card : ℝ) * r) * r_sq
  · unfold Cnt
    rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
    intro j _
    exact trit_eighth j

/-- The coefficient `1/√2` of `E` in (B) cannot be enlarged, even allowing any constant
in place of `K` and any bounded endpoint cost. -/
theorem coefficient_sharp (c : ℝ) (hc : 1 / Real.sqrt 2 < c) :
    ¬ ∃ L : ℝ, ∀ v : ℕ,
      c * E (1 / 8) 0 v - S (1 / 8) 0 v - (sn (1 / 8) 0 - sn (1 / 8) v) / 4
        ≤ L * ((Cnt (1 / 8) 2 0 v : ℝ) + 1) := by
  rintro ⟨L, hL⟩
  have hc' : r < c := by rw [r_eq_inv]; exact hc
  obtain ⟨v, hv⟩ := exists_nat_gt (L / (c - r))
  have h := hL v
  have hE : E (1 / 8) 0 v = v := by
    rw [E_eq]
    simp only [sn_eighth, Finset.sum_const, nsmul_eq_mul, Nat.card_Ico, Nat.sub_zero, r_sq]
    ring
  have hS : S (1 / 8) 0 v = v * r := by
    unfold S
    simp only [sn_eighth, Finset.sum_const, nsmul_eq_mul, Nat.card_Ico, Nat.sub_zero]
  rw [hE, hS, (eighth_exact 0 v).2] at h
  simp only [sn_eighth] at h
  rw [div_lt_iff₀ (by linarith)] at hv
  push_cast at h
  nlinarith

end NormalityChecker.Phase72Sine
