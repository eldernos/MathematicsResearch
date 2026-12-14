import Ramification
import Mathlib.NumberTheory.Real.GoldenRatio
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Tactic

/-!
# Phase 68 C: a sixth-power bound for the balanced ternary corrections of the golden ratio

Let `φ = (1 + √5)/2`, `M j = ⌊3^j φ + 1/2⌋` (the nearest integer to `3^j φ`) and
`w j = M j - 3 M (j - 1)` (`j ≥ 1`) the balanced ternary corrections. With
`W = #{1 ≤ j ≤ N : w j ≠ 0}` we prove, fully in the kernel,

  `N ≤ 78 (W + 1)^6`                                       (`golden_ratio_corrections`).

The proof is the finite truncation argument of `Golden.md`: put `Y = 2X - 1` for the
polynomial `X = M 0 + Σ_{1 ≤ j ≤ N} w j z^j`, so that `3^N Y(1/3) = 2 M N - 3^N`, and
`U = (Y² - 5)/(1 - 3z) ∈ ℤ⟦z⟧` (exact division in power series). The carry recurrence
`U_{n+1} = 3 U_n + [z^{n+1}] Y²` gives

* backward from `2N` (where `U_{2N} = (2 M N - 3^N)² - 5·9^N`, of size `≤ 7·3^N`):
  `|U_N| ≤ 7 + Σ_{N < j ≤ 2N} |[z^j] Y²|`;
* forward: `2 Σ_{j<N} |U_j| ≤ |U_N| + Σ_{1 ≤ j ≤ N} |[z^j] Y²|`;
* `Σ_{j ≤ 2N} |[z^j] Y²| ≤ (Σ_j |Y_j|)² ≤ 16 (W+1)²`.

Hence `2 #{j ≤ N : U_j ≠ 0} ≤ 25 (W+1)²`, and `Ramification.finite_support_bound_int` at `p = 5`,
`b = 3`, `D = 5` closes the bound.

The integer core `golden_finite` takes as hypotheses only `|2 M 0 - 1| ≤ 4`,
`|M j - 3 M (j-1)| ≤ 2` for `1 ≤ j ≤ N` and the nearest-prefix bound
`|(2 M N - 3^N)² - 5·9^N| ≤ 7·3^N`. `golden_ratio_corrections` discharges them for the genuine
nearest integers of `3^j φ`.
-/

open PowerSeries Finset Ramification

namespace Golden

/-! ## Generic finite lemmas -/

/-- The geometric series `1/(1 - 3z) = Σ 3^k z^k` over `ℤ`. -/
noncomputable def G3 : ℤ⟦X⟧ := PowerSeries.mk fun k => (3 : ℤ) ^ k

theorem coeff_succ_one_sub_C_mul_X_mul (c : ℤ) (W : ℤ⟦X⟧) (n : ℕ) :
    coeff (n + 1) ((1 - C c * X) * W) = coeff (n + 1) W - c * coeff n W := by
  rw [sub_mul, one_mul, map_sub, mul_assoc, coeff_C_mul, coeff_succ_X_mul]

theorem coeff_zero_one_sub_C_mul_X_mul (c : ℤ) (W : ℤ⟦X⟧) :
    coeff 0 ((1 - C c * X) * W) = coeff 0 W := by
  rw [sub_mul, one_mul, map_sub, mul_assoc, coeff_C_mul, coeff_zero_X_mul, mul_zero, sub_zero]

theorem one_sub_three_mul_G3 : (1 - C (3 : ℤ) * X) * G3 = 1 := by
  ext n
  cases n with
  | zero =>
    rw [coeff_zero_one_sub_C_mul_X_mul, G3, coeff_mk, coeff_one, if_pos rfl, pow_zero]
  | succ n =>
    rw [coeff_succ_one_sub_C_mul_X_mul, G3, coeff_mk, coeff_mk, coeff_one,
      if_neg (Nat.succ_ne_zero n), pow_succ]
    ring

/-- The carry step `3|u_n| ≤ |u_{n+1}| + |q_{n+1}|`. -/
theorem three_abs_le (u q : ℕ → ℤ) (h : ∀ n, u (n + 1) = 3 * u n + q (n + 1)) (n : ℕ) :
    3 * |u n| ≤ |u (n + 1)| + |q (n + 1)| := by
  have h1 := le_abs_self (u (n + 1))
  have h2 := neg_abs_le (u (n + 1))
  have h3 := le_abs_self (q (n + 1))
  have h4 := neg_abs_le (q (n + 1))
  have h5 := h n
  rcases abs_cases (u n) with ⟨h6, _⟩ | ⟨h6, _⟩ <;> linarith

/-- Forward telescoping: `2 Σ_{j<n} |u_j| ≤ |u_n| + Σ_{j<n} |q_{j+1}|`. -/
theorem fwd_sum (u q : ℕ → ℤ) (h : ∀ n, u (n + 1) = 3 * u n + q (n + 1)) (n : ℕ) :
    2 * ∑ j ∈ range n, |u j| ≤ |u n| + ∑ j ∈ range n, |q (j + 1)| := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, sum_range_succ]
    have := three_abs_le u q h n
    linarith

/-- Backward telescoping: `3^k |u_n| ≤ |u_{n+k}| + 3^k Σ_{i<k} |q_{n+i+1}|`. -/
theorem bwd_bound (u q : ℕ → ℤ) (h : ∀ n, u (n + 1) = 3 * u n + q (n + 1)) (n k : ℕ) :
    3 ^ k * |u n| ≤ |u (n + k)| + 3 ^ k * ∑ i ∈ range k, |q (n + i + 1)| := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [sum_range_succ, pow_succ, show n + (k + 1) = n + k + 1 by omega]
    have h1 := three_abs_le u q h (n + k)
    have h3 : (1 : ℤ) ≤ 3 ^ k := one_le_pow₀ (by norm_num)
    have h4 : |q (n + k + 1)| ≤ 3 ^ k * 3 * |q (n + k + 1)| := by
      nlinarith [abs_nonneg (q (n + k + 1))]
    nlinarith

/-- `Σ_{j ≤ K} |[z^j](F H)| ≤ (Σ_{i ≤ K} |F_i|)(Σ_{i ≤ K} |H_i|)`. -/
theorem sum_abs_coeff_mul_le (F H : ℤ⟦X⟧) (K : ℕ) :
    ∑ j ∈ range (K + 1), |coeff j (F * H)| ≤
      (∑ i ∈ range (K + 1), |coeff i F|) * ∑ i ∈ range (K + 1), |coeff i H| := by
  calc ∑ j ∈ range (K + 1), |coeff j (F * H)|
      ≤ ∑ j ∈ range (K + 1), ∑ i ∈ range (j + 1), |coeff i F| * |coeff (j - i) H| := by
        apply sum_le_sum
        intro j _
        rw [coeff_mul,
          Finset.Nat.sum_antidiagonal_eq_sum_range_succ (fun a b => coeff a F * coeff b H)]
        refine (abs_sum_le_sum_abs _ _).trans (le_of_eq ?_)
        simp only [abs_mul]
    _ = ∑ i ∈ Ico 0 (K + 1), ∑ j ∈ Ico i (K + 1), |coeff i F| * |coeff (j - i) H| := by
        rw [sum_Ico_Ico_comm]
        simp_rw [range_eq_Ico]
    _ ≤ ∑ i ∈ Ico 0 (K + 1), |coeff i F| * ∑ k ∈ range (K + 1), |coeff k H| := by
        apply sum_le_sum
        intro i hi
        rw [← Finset.mul_sum]
        apply mul_le_mul_of_nonneg_left _ (abs_nonneg _)
        rw [sum_Ico_eq_sum_range]
        simp only [Nat.add_sub_cancel_left]
        apply sum_le_sum_of_subset_of_nonneg
        · exact range_subset_range.mpr (by omega)
        · intros
          exact abs_nonneg _
    _ = _ := by rw [← range_eq_Ico, Finset.sum_mul]

theorem card_filter_le_sum_abs (S : Finset ℕ) (f : ℕ → ℤ) :
    ((S.filter (fun j => f j ≠ 0)).card : ℤ) ≤ ∑ j ∈ S, |f j| := by
  rw [card_eq_sum_ones, Nat.cast_sum, Nat.cast_one]
  calc ∑ j ∈ S.filter (fun j => f j ≠ 0), (1 : ℤ)
      ≤ ∑ j ∈ S.filter (fun j => f j ≠ 0), |f j| := by
        apply sum_le_sum
        intro j hj
        rw [mem_filter] at hj
        exact Int.one_le_abs hj.2
    _ ≤ ∑ j ∈ S, |f j| :=
        sum_le_sum_of_subset_of_nonneg (filter_subset _ _) (fun _ _ _ => abs_nonneg _)

theorem sum_abs_le_mul_card (S : Finset ℕ) (f : ℕ → ℤ) (B : ℤ) (hB : ∀ j, |f j| ≤ B) :
    ∑ j ∈ S, |f j| ≤ B * (S.filter (fun j => f j ≠ 0)).card := by
  rw [← sum_filter_of_ne (p := fun j => f j ≠ 0)
    (fun j _ hj => fun h0 => hj (by rw [h0, abs_zero]))]
  calc ∑ j ∈ S.filter (fun j => f j ≠ 0), |f j|
      ≤ ∑ j ∈ S.filter (fun j => f j ≠ 0), B := sum_le_sum (fun j _ => hB j)
    _ = _ := by rw [sum_const, nsmul_eq_mul, mul_comm]

theorem cnt_mono {R : Type*} [CommRing R] [DecidableEq R] (F : R⟦X⟧) {m N : ℕ} (h : m ≤ N) :
    cnt F m ≤ cnt F N := by
  unfold cnt
  exact card_le_card (filter_subset_filter _ (range_subset_range.mpr (by omega)))

/-! ## The truncated golden series -/

section Series

variable (M : ℕ → ℤ) (N : ℕ)

/-- `Y = 2X - 1`, where `X = M 0 + Σ_{1 ≤ j ≤ N} (M j - 3 M (j-1)) z^j`. -/
noncomputable def Yser : ℤ⟦X⟧ :=
  PowerSeries.mk fun j =>
    if j ≤ N then (if j = 0 then 2 * M 0 - 1 else 2 * (M j - 3 * M (j - 1))) else 0

/-- `T = Y/(1 - 3z)`, the scaled prefix values. -/
noncomputable def Tser : ℤ⟦X⟧ := Yser M N * G3

/-- `U = (Y² - 5)/(1 - 3z)`. -/
noncomputable def User : ℤ⟦X⟧ := Yser M N * Tser M N - C 5 * G3

/-- The set of nonzero corrections `1 ≤ j ≤ N`. -/
def Wset : Finset ℕ := (Icc 1 N).filter (fun j => M j ≠ 3 * M (j - 1))

theorem coeff_Yser_of_lt {j : ℕ} (hj : N < j) : coeff j (Yser M N) = 0 := by
  rw [Yser, coeff_mk, if_neg (by omega)]

theorem coeff_Yser_zero : coeff 0 (Yser M N) = 2 * M 0 - 1 := by
  rw [Yser, coeff_mk, if_pos (Nat.zero_le _), if_pos rfl]

theorem coeff_Yser_succ {n : ℕ} (hn : n + 1 ≤ N) :
    coeff (n + 1) (Yser M N) = 2 * (M (n + 1) - 3 * M n) := by
  rw [Yser, coeff_mk, if_pos hn, if_neg (Nat.succ_ne_zero n), Nat.add_sub_cancel]

theorem abs_coeff_Yser_le (h0 : |2 * M 0 - 1| ≤ 4)
    (hw : ∀ j, 1 ≤ j → j ≤ N → |M j - 3 * M (j - 1)| ≤ 2) (j : ℕ) :
    |coeff j (Yser M N)| ≤ 4 := by
  rw [Yser, coeff_mk]
  split_ifs with h1 h2
  · exact h0
  · rw [abs_mul, abs_two]
    have := hw j (by omega) h1
    linarith
  · simp

theorem card_support_Yser_le (K : ℕ) :
    ((range K).filter (fun j => coeff j (Yser M N) ≠ 0)).card ≤ (Wset M N).card + 1 := by
  calc ((range K).filter (fun j => coeff j (Yser M N) ≠ 0)).card
      ≤ (insert 0 (Wset M N)).card := by
        apply card_le_card
        intro j hj
        rw [mem_filter] at hj
        rw [mem_insert, Wset, mem_filter, mem_Icc]
        by_cases hj0 : j = 0
        · left; exact hj0
        · right
          have hjN : j ≤ N := by
            by_contra hc
            exact hj.2 (coeff_Yser_of_lt M N (by omega))
          refine ⟨⟨by omega, hjN⟩, fun he => hj.2 ?_⟩
          rw [Yser, coeff_mk, if_pos hjN, if_neg hj0, he, sub_self, mul_zero]
    _ ≤ (Wset M N).card + 1 := card_insert_le _ _

theorem cnt_Yser_le (n : ℕ) : cnt (Yser M N) n ≤ (Wset M N).card + 1 :=
  card_support_Yser_le M N (n + 1)

theorem sum_abs_Yser_le (h0 : |2 * M 0 - 1| ≤ 4)
    (hw : ∀ j, 1 ≤ j → j ≤ N → |M j - 3 * M (j - 1)| ≤ 2) (K : ℕ) :
    ∑ j ∈ range K, |coeff j (Yser M N)| ≤ 4 * ((Wset M N).card + 1 : ℕ) := by
  refine (sum_abs_le_mul_card _ _ 4 (abs_coeff_Yser_le M N h0 hw)).trans ?_
  have := card_support_Yser_le M N K
  have h' : (((range K).filter (fun j => coeff j (Yser M N) ≠ 0)).card : ℤ) ≤
      ((Wset M N).card + 1 : ℕ) := by exact_mod_cast this
  linarith

theorem one_sub_mul_Tser : (1 - C (3 : ℤ) * X) * Tser M N = Yser M N := by
  rw [Tser, mul_left_comm, one_sub_three_mul_G3, mul_one]

theorem one_sub_mul_User : (1 - C (3 : ℤ) * X) * User M N = Yser M N * Yser M N - C 5 := by
  rw [User, Tser]
  linear_combination (Yser M N * Yser M N - C 5) * one_sub_three_mul_G3

theorem coeff_Tser_succ (n : ℕ) :
    coeff (n + 1) (Tser M N) = 3 * coeff n (Tser M N) + coeff (n + 1) (Yser M N) := by
  have := congrArg (coeff (n + 1)) (one_sub_mul_Tser M N)
  rw [coeff_succ_one_sub_C_mul_X_mul] at this
  linarith

theorem coeff_Tser_eq {n : ℕ} (hn : n ≤ N) : coeff n (Tser M N) = 2 * M n - 3 ^ n := by
  induction n with
  | zero =>
    have := congrArg (coeff 0) (one_sub_mul_Tser M N)
    rw [coeff_zero_one_sub_C_mul_X_mul, coeff_Yser_zero] at this
    rw [this, pow_zero]
  | succ n ih =>
    rw [coeff_Tser_succ, ih (by omega), coeff_Yser_succ M N hn, pow_succ]
    ring

theorem coeff_Tser_tail (k : ℕ) : coeff (N + k) (Tser M N) = 3 ^ k * coeff N (Tser M N) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [← Nat.add_assoc, coeff_Tser_succ, ih, coeff_Yser_of_lt M N (by omega), pow_succ]
    ring

theorem coeff_Tser_N_eq_sum :
    coeff N (Tser M N) = ∑ i ∈ range (N + 1), coeff i (Yser M N) * 3 ^ (N - i) := by
  rw [Tser, coeff_mul,
    Finset.Nat.sum_antidiagonal_eq_sum_range_succ (fun a b => coeff a (Yser M N) * coeff b G3)]
  simp only [G3, coeff_mk]

theorem coeff_two_N_YT :
    coeff (2 * N) (Yser M N * Tser M N) = coeff N (Tser M N) ^ 2 := by
  rw [coeff_mul,
    Finset.Nat.sum_antidiagonal_eq_sum_range_succ
      (fun a b => coeff a (Yser M N) * coeff b (Tser M N))]
  rw [show (2 * N).succ = (N + 1) + N by omega, sum_range_add]
  have h2 : ∑ x ∈ range N, coeff (N + 1 + x) (Yser M N) * coeff (2 * N - (N + 1 + x)) (Tser M N)
      = 0 := sum_eq_zero (fun x _ => by rw [coeff_Yser_of_lt M N (by omega), zero_mul])
  rw [h2, add_zero]
  calc ∑ i ∈ range (N + 1), coeff i (Yser M N) * coeff (2 * N - i) (Tser M N)
      = coeff N (Tser M N) * ∑ i ∈ range (N + 1), coeff i (Yser M N) * 3 ^ (N - i) := by
        rw [Finset.mul_sum]
        apply sum_congr rfl
        intro i hi
        rw [mem_range] at hi
        rw [show 2 * N - i = N + (N - i) by omega, coeff_Tser_tail]
        ring
    _ = coeff N (Tser M N) * coeff N (Tser M N) := by rw [← coeff_Tser_N_eq_sum]
    _ = _ := (sq _).symm

theorem coeff_User_two_N :
    coeff (2 * N) (User M N) = (2 * M N - 3 ^ N) ^ 2 - 5 * 9 ^ N := by
  rw [User, map_sub, coeff_two_N_YT, coeff_Tser_eq M N le_rfl, coeff_C_mul, G3, coeff_mk,
    pow_mul]
  norm_num

theorem coeff_User_succ (n : ℕ) :
    coeff (n + 1) (User M N) =
      3 * coeff n (User M N) + coeff (n + 1) (Yser M N * Yser M N) := by
  have := congrArg (coeff (n + 1)) (one_sub_mul_User M N)
  rw [coeff_succ_one_sub_C_mul_X_mul, map_sub, coeff_C, if_neg (Nat.succ_ne_zero n),
    sub_zero] at this
  linarith

/-- The genuine carry support bound: `2 #{j ≤ N : U_j ≠ 0} ≤ 25 (W+1)²`. -/
theorem two_cnt_User_le (h0 : |2 * M 0 - 1| ≤ 4)
    (hw : ∀ j, 1 ≤ j → j ≤ N → |M j - 3 * M (j - 1)| ≤ 2)
    (hnear : |(2 * M N - 3 ^ N) ^ 2 - 5 * 9 ^ N| ≤ 7 * 3 ^ N) :
    2 * cnt (User M N) N ≤ 25 * ((Wset M N).card + 1) ^ 2 := by
  set u : ℕ → ℤ := fun n => coeff n (User M N) with hu
  set q : ℕ → ℤ := fun n => coeff n (Yser M N * Yser M N) with hq
  have hrec : ∀ n, u (n + 1) = 3 * u n + q (n + 1) := fun n => coeff_User_succ M N n
  set t : ℕ := (Wset M N).card + 1 with ht
  -- Σ_{j ≤ 2N} |q_j| ≤ 16 t²
  have hL : ∑ j ∈ range (2 * N + 1), |q j| ≤ 16 * (t : ℤ) ^ 2 := by
    have h1 := sum_abs_coeff_mul_le (Yser M N) (Yser M N) (2 * N)
    have h2 := sum_abs_Yser_le M N h0 hw (2 * N + 1)
    have h3 : (0 : ℤ) ≤ ∑ j ∈ range (2 * N + 1), |coeff j (Yser M N)| :=
      sum_nonneg (fun _ _ => abs_nonneg _)
    calc ∑ j ∈ range (2 * N + 1), |q j| ≤ _ := h1
    _ ≤ (4 * (t : ℤ)) * (4 * t) := mul_le_mul h2 h2 h3 (by positivity)
    _ = 16 * (t : ℤ) ^ 2 := by ring
  -- backward bound at N
  have hb := bwd_bound u q hrec N N
  have h2N : |u (N + N)| ≤ 7 * 3 ^ N := by
    rw [hu]
    simp only
    rw [show N + N = 2 * N by ring, coeff_User_two_N M N]
    exact hnear
  have hUN : |u N| ≤ 7 + ∑ i ∈ range N, |q (N + i + 1)| := by
    have hpos : (0 : ℤ) < 3 ^ N := by positivity
    have : 3 ^ N * |u N| ≤ 3 ^ N * (7 + ∑ i ∈ range N, |q (N + i + 1)|) := by nlinarith
    exact le_of_mul_le_mul_left this hpos
  have hf := fwd_sum u q hrec N
  have hsplit : ∑ j ∈ range N, |q (j + 1)| + ∑ i ∈ range N, |q (N + i + 1)| =
      ∑ j ∈ range (N + N), |q (j + 1)| := by
    rw [sum_range_add]
  have htail : ∑ j ∈ range (N + N), |q (j + 1)| ≤ ∑ j ∈ range (2 * N + 1), |q j| := by
    rw [sum_range_succ', show N + N = 2 * N by ring]
    linarith [abs_nonneg (q 0)]
  have hsum : 2 * ∑ j ∈ range N, |u j| ≤ 7 + 16 * (t : ℤ) ^ 2 := by linarith
  -- count
  have hcard : cnt (User M N) N ≤ ((range N).filter (fun j => u j ≠ 0)).card + 1 := by
    unfold cnt
    rw [range_add_one, filter_insert]
    split_ifs
    · exact card_insert_le _ _
    · exact Nat.le_succ _
  have hc0 := card_filter_le_sum_abs (range N) u
  have hc1 : (cnt (User M N) N : ℤ) ≤ (((range N).filter (fun j => u j ≠ 0)).card : ℤ) + 1 := by
    exact_mod_cast hcard
  have ht1 : (1 : ℤ) ≤ t := by rw [ht]; push_cast; linarith [Nat.cast_nonneg (α := ℤ) (Wset M N).card]
  have hfin : (2 * cnt (User M N) N : ℤ) ≤ 25 * (t : ℤ) ^ 2 := by nlinarith
  exact_mod_cast hfin

/-- **Integer core.** Let `M : ℕ → ℤ` satisfy `|2 M 0 - 1| ≤ 4`, `|M j - 3 M (j-1)| ≤ 2` for
`1 ≤ j ≤ N`, and the nearest-prefix bound `|(2 M N - 3^N)² - 5·9^N| ≤ 7·3^N`. Then
`N ≤ 78 (W + 1)^6`, where `W = #{1 ≤ j ≤ N : M j ≠ 3 M (j-1)}`. -/
theorem golden_finite (h0 : |2 * M 0 - 1| ≤ 4)
    (hw : ∀ j, 1 ≤ j → j ≤ N → |M j - 3 * M (j - 1)| ≤ 2)
    (hnear : |(2 * M N - 3 ^ N) ^ 2 - 5 * 9 ^ N| ≤ 7 * 3 ^ N) :
    N ≤ 78 * ((Wset M N).card + 1) ^ 6 := by
  have h2u := two_cnt_User_le M N h0 hw hnear
  have hsm := cnt_Yser_le M N ((N + 1) / 5 - 1)
  have hsN := cnt_Yser_le M N N
  set t := (Wset M N).card + 1 with ht
  have ht1 : 1 ≤ t := by omega
  have ht6 : 1 ≤ t ^ 6 := Nat.one_le_pow _ _ ht1
  have ht26 : t ^ 2 ≤ t ^ 6 := Nat.pow_le_pow_right ht1 (by norm_num)
  by_cases hN : N + 1 < 5
  · have : N ≤ 3 := by omega
    calc N ≤ 3 := this
    _ ≤ 78 * 1 := by norm_num
    _ ≤ 78 * t ^ 6 := Nat.mul_le_mul_left _ ht6
  · have : Fact (Nat.Prime 5) := ⟨by norm_num⟩
    set m := (N + 1) / 5 - 1 with hm
    have hmN : 5 * (m + 1) ≤ N + 1 := by omega
    have hm2 : N + 1 ≤ 5 * (m + 1) + 4 := by omega
    have hYU : Yser M N ^ 2 - C (5 : ℤ) = (1 - C ((3 : ℕ) : ℤ) * X) * User M N := by
      rw [sq, ← one_sub_mul_User]
      norm_num
    have key := finite_support_bound_int 5 (Yser M N) (User M N) 5 3 (by norm_num)
      (by norm_num) (by norm_num) hYU hmN
    set e := cnt (User M N) N with he
    have huN : cnt (map (Int.castRingHom (ZMod (5 ^ 2))) (User M N)) N ≤ e := cnt_map_le _ _ _
    have hum : cnt (map (Int.castRingHom (ZMod (5 ^ 2))) (User M N)) m ≤ e :=
      (cnt_mono _ (by omega)).trans huN
    have k1 : cnt (Yser M N) m * (cnt (Yser M N) N ^ (5 - 2) *
        cnt (map (Int.castRingHom (ZMod (5 ^ 2))) (User M N)) N) ≤ t * (t ^ 3 * e) :=
      Nat.mul_le_mul hsm (Nat.mul_le_mul (Nat.pow_le_pow_left hsN _) huN)
    have k4 : t * (t ^ 3 * (2 * e)) ≤ t * (t ^ 3 * (25 * t ^ 2)) :=
      Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ h2u)
    have k5 : 5 * (2 * e) ≤ 5 * (25 * t ^ 2) := Nat.mul_le_mul_left _ h2u
    nlinarith

end Series

/-! ## The genuine nearest integers of `3^j φ` -/

open Real

/-- The nearest integer `⌊3^j φ + 1/2⌋` to `3^j φ`. -/
noncomputable def nearest (j : ℕ) : ℤ := ⌊(3 : ℝ) ^ j * goldenRatio + 1 / 2⌋

theorem nearest_spec (j : ℕ) : |(nearest j : ℝ) - 3 ^ j * goldenRatio| ≤ 1 / 2 := by
  have h1 := Int.floor_le ((3 : ℝ) ^ j * goldenRatio + 1 / 2)
  have h2 := Int.lt_floor_add_one ((3 : ℝ) ^ j * goldenRatio + 1 / 2)
  rw [abs_le]
  unfold nearest
  constructor <;> linarith

theorem nearest_zero : |2 * nearest 0 - 1| ≤ 4 := by
  have h := nearest_spec 0
  have h1 := one_lt_goldenRatio
  have h2 := goldenRatio_lt_two
  rw [pow_zero, one_mul, abs_le] at h
  have : |((2 * nearest 0 - 1 : ℤ) : ℝ)| ≤ ((4 : ℤ) : ℝ) := by
    push_cast
    rw [abs_le]
    constructor <;> linarith
  exact_mod_cast this

theorem nearest_step (i : ℕ) : |nearest (i + 1) - 3 * nearest i| ≤ 2 := by
  have h1 := nearest_spec (i + 1)
  have h2 := nearest_spec i
  rw [pow_succ, abs_le] at h1
  rw [abs_le] at h2
  have : |((nearest (i + 1) - 3 * nearest i : ℤ) : ℝ)| ≤ ((2 : ℤ) : ℝ) := by
    push_cast
    rw [abs_le]
    constructor <;> linarith
  exact_mod_cast this

/-- The corrections are genuinely balanced ternary digits: `|w (i+1)| ≤ 1`. -/
theorem nearest_balanced (i : ℕ) : |nearest (i + 1) - 3 * nearest i| ≤ 1 := by
  have h1 := Int.floor_le ((3 : ℝ) ^ (i + 1) * goldenRatio + 1 / 2)
  have h2 := Int.lt_floor_add_one ((3 : ℝ) ^ (i + 1) * goldenRatio + 1 / 2)
  have h3 := Int.floor_le ((3 : ℝ) ^ i * goldenRatio + 1 / 2)
  have h4 := Int.lt_floor_add_one ((3 : ℝ) ^ i * goldenRatio + 1 / 2)
  have hx : (3 : ℝ) ^ (i + 1) * goldenRatio = 3 * ((3 : ℝ) ^ i * goldenRatio) := by ring
  have hlo : ((-2 : ℤ) : ℝ) < ((nearest (i + 1) - 3 * nearest i : ℤ) : ℝ) := by
    unfold nearest
    push_cast
    linarith
  have hhi : ((nearest (i + 1) - 3 * nearest i : ℤ) : ℝ) < ((2 : ℤ) : ℝ) := by
    unfold nearest
    push_cast
    linarith
  have hlo' := Int.cast_lt.mp hlo
  have hhi' := Int.cast_lt.mp hhi
  rw [abs_le]
  constructor <;> omega

theorem nearest_near (N : ℕ) :
    |(2 * nearest N - 3 ^ N) ^ 2 - 5 * 9 ^ N| ≤ 7 * 3 ^ N := by
  have h := nearest_spec N
  rw [abs_le] at h
  have hsq := goldenRatio_sq
  have h1 := one_lt_goldenRatio
  have h2 := goldenRatio_lt_two
  have ha : (1 : ℝ) ≤ 3 ^ N := one_le_pow₀ (by norm_num)
  have h9 : (9 : ℝ) ^ N = ((3 : ℝ) ^ N) ^ 2 := by
    rw [← pow_mul, mul_comm, pow_mul]
    norm_num
  have hreal : |(2 * (nearest N : ℝ) - 3 ^ N) ^ 2 - 5 * 9 ^ N| ≤ 7 * 3 ^ N := by
    rw [h9]
    generalize (3 : ℝ) ^ N = a at h ha ⊢
    set δ : ℝ := nearest N - a * goldenRatio with hδ
    have hn : (nearest N : ℝ) = a * goldenRatio + δ := by rw [hδ]; ring
    have key : (2 * (nearest N : ℝ) - a) ^ 2 - 5 * a ^ 2 =
        4 * δ * (a * (2 * goldenRatio - 1)) + 4 * δ ^ 2 := by
      rw [hn]
      linear_combination (4 * a ^ 2) * hsq
    have he : 0 ≤ a * (2 * goldenRatio - 1) := by nlinarith
    have he3 : a * (2 * goldenRatio - 1) ≤ 3 * a := by nlinarith
    have p1 := mul_nonneg (show 0 ≤ δ + 1 / 2 by linarith) he
    have p2 := mul_nonneg (show 0 ≤ 1 / 2 - δ by linarith) he
    have p3 : δ ^ 2 ≤ 1 / 4 := by nlinarith
    rw [key, abs_le]
    constructor <;> nlinarith
  have : |((((2 * nearest N - 3 ^ N) ^ 2 - 5 * 9 ^ N : ℤ)) : ℝ)| ≤ ((7 * 3 ^ N : ℤ) : ℝ) := by
    push_cast
    exact hreal
  exact_mod_cast this

/-- **Main theorem.** For the balanced ternary corrections `w j = M j - 3 M (j-1)` of the golden
ratio, `M j = ⌊3^j φ + 1/2⌋`, the number `W` of nonzero corrections with `1 ≤ j ≤ N` satisfies
`N ≤ 78 (W + 1)^6`. -/
theorem golden_ratio_corrections (N : ℕ) :
    N ≤ 78 * (((Icc 1 N).filter (fun j => nearest j ≠ 3 * nearest (j - 1))).card + 1) ^ 6 :=
  golden_finite nearest N nearest_zero
    (fun j hj _ => by
      have := nearest_step (j - 1)
      rwa [Nat.sub_add_cancel hj] at this)
    (nearest_near N)

end Golden

#print axioms Golden.nearest_balanced
#print axioms Golden.golden_finite
#print axioms Golden.golden_ratio_corrections
