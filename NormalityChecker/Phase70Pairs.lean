module

public import Mathlib.RingTheory.PowerSeries.Basic
public import Mathlib.Data.ZMod.Basic
public import Mathlib.NumberTheory.Real.GoldenRatio
public import Mathlib.Algebra.BigOperators.Intervals
public import Mathlib.Order.LiminfLimsup
public import Mathlib.Data.EReal.Basic
public import Mathlib.Tactic

/-!
# Phase 70 A: the adjacent-pair bound for ternary digits of quadratic irrationals

Let `y` be a real root of `z² = a z + b` with `a b : ℤ`. Put `f j = ⌊3^j y⌋` (genuine real floors),
let `d j = f (j+1) - 3 f j ∈ {0,1,2}` be the `(j+1)`-th fractional ternary digit of `y`, and for
`N` digits let

* `C = #{j < N : d j = 1}` (ones among the first `N` fractional trits),
* `G = #{j < N - 1 : d j = d (j+1) ≠ 1}` (adjacent pairs `00`, `22` inside the first `N` trits).

**Theorem** (`pair_bound`). With `B₀ = ⌊y⌋ + ⌊3y⌋ + 1`, `X = |B₀| + 2(G + C)` and any integer
`K ≥ 1 + 4|2y - a|`, for every `N`:

  `2N ≤ 4 + 4C + K + X² + 4|a| X`.

For `y ∈ {√2, φ, 2√2, 2φ}` this gives `2N ≤ (2(G+C) + c)²` with `c = 8, 9, 13, 18`, and hence the
actual lower limit `liminf_N (G + C)/√N ≥ 1/√2` (in `EReal`, so no boundedness side condition).

Proof (finite, after Phase 68 `Golden.lean`). Set `B j = f j + f (j+1) + 1`, `Y₀ = B₀`,
`Y_i = B_i - 3B_{i-1} = d_{i-1} + d_i - 2` (truncated at degree `n = N - 1`), `T = Y/(1-3z)`
(so `T_j = B_j` for `j ≤ n`) and `U = (Y² - 4aY - 16b)/(1 - 3z)` (exact division in `ℤ⟦z⟧`).

* Backwards from degree `2n`: `U_{2n} = B_n² - 4a 3ⁿ B_n - 16b 9ⁿ = δ(δ + 4(2y-a)3ⁿ)` with
  `δ = B_n - 4·3ⁿy ∈ (-1,1]`, so `|U_{2n}| ≤ K 3ⁿ`; finite backward telescoping gives
  `|U_n| ≤ K + Σ_{n<k≤2n} |q_k|`, `q = Y² - 4aY - 16b`.
* Forward: `2 Σ_{j<n} |U_j| ≤ |U_n| + Σ_{1≤k≤n} |q_k|`, so
  `2 Σ_{j<n} |U_j| ≤ K + L² + 4|a| L` with `L = Σ_{i≤n} |Y_i| ≤ X`.
* Frobenius modulo 2: `U_{2j} ≡ U_{2j+1} ≡ T_j = B_j ≡ d_j + 1 (mod 2)`, so both coefficients are
  odd, hence nonzero, whenever `d_j ≠ 1`: `2 Σ_{j<n} |U_j| ≥ 4⌊n/2⌋ - 4C`.

Everything is kernel-checked: no hypotheses remain in the named-constant theorems.
-/

@[expose] public section

open PowerSeries Finset

namespace NormalityChecker.Phase70Pairs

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
    rw [coeff_zero_one_sub_C_mul_X_mul, G3, coeff_mk, coeff_one, ite_eq_left rfl, pow_zero]
  | succ n =>
    rw [coeff_succ_one_sub_C_mul_X_mul, G3, coeff_mk, coeff_mk, coeff_one,
      ite_eq_right (Nat.succ_ne_zero n), pow_succ]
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

/-- `Σ_{k < 2M} h_k = Σ_{j < M} (h_{2j} + h_{2j+1})`. -/
theorem sum_range_two_mul (h : ℕ → ℤ) (M : ℕ) :
    ∑ k ∈ range (2 * M), h k = ∑ j ∈ range M, (h (2 * j) + h (2 * j + 1)) := by
  induction M with
  | zero => simp
  | succ M ih =>
    rw [show 2 * (M + 1) = 2 * M + 1 + 1 by ring, sum_range_succ, sum_range_succ, ih,
      sum_range_succ]
    ring

/-! ## Frobenius modulo 2 for integer power series -/

/-- `[z^(2m+1)] F² ≡ 0 (mod 2)`. -/
theorem zmod_coeff_sq_odd (F : ℤ⟦X⟧) (m : ℕ) :
    ((coeff (2 * m + 1) (F * F) : ℤ) : ZMod 2) = 0 := by
  rw [coeff_mul, Int.cast_sum]
  apply Finset.sum_involution (fun p _ => p.swap)
  · intro p _
    simp only [Int.cast_mul, Prod.fst_swap, Prod.snd_swap]
    rw [mul_comm ((coeff p.2 F : ℤ) : ZMod 2)]
    exact CharTwo.add_self_eq_zero _
  · intro p hp _ heq
    rw [mem_antidiagonal] at hp
    have h1 : p.2 = p.1 := congrArg Prod.fst heq
    omega
  · intro p _
    exact Prod.swap_swap p
  · intro p hp
    rw [mem_antidiagonal] at hp ⊢
    simp only [Prod.fst_swap, Prod.snd_swap]
    omega

/-- `[z^(2m)] F² ≡ F_m (mod 2)`. -/
theorem zmod_coeff_sq_even (F : ℤ⟦X⟧) (m : ℕ) :
    ((coeff (2 * m) (F * F) : ℤ) : ZMod 2) = ((coeff m F : ℤ) : ZMod 2) := by
  have hmem : (m, m) ∈ antidiagonal (2 * m) := by rw [mem_antidiagonal]; ring
  rw [coeff_mul, Int.cast_sum, ← Finset.add_sum_erase _ _ hmem]
  have hz : ∑ p ∈ (antidiagonal (2 * m)).erase (m, m),
      ((coeff p.1 F * coeff p.2 F : ℤ) : ZMod 2) = 0 := by
    apply Finset.sum_involution (fun p _ => p.swap)
    · intro p _
      simp only [Int.cast_mul, Prod.fst_swap, Prod.snd_swap]
      rw [mul_comm ((coeff p.2 F : ℤ) : ZMod 2)]
      exact CharTwo.add_self_eq_zero _
    · intro p hp _ heq
      rw [mem_erase, mem_antidiagonal] at hp
      apply hp.1
      have h1 : p.2 = p.1 := congrArg Prod.fst heq
      exact Prod.ext (show p.1 = m by omega) (show p.2 = m by omega)
    · intro p _
      exact Prod.swap_swap p
    · intro p hp
      rw [mem_erase, mem_antidiagonal] at hp ⊢
      refine ⟨fun h => hp.1 ?_, by simp only [Prod.fst_swap, Prod.snd_swap]; omega⟩
      have h1 : p.2 = m := congrArg Prod.fst h
      have h2 : p.1 = m := congrArg Prod.snd h
      exact Prod.ext h2 h1
  rw [hz, add_zero, Int.cast_mul, ← sq, ZMod.pow_card]

/-! ## The truncated pair series of an integer sequence -/

section Series

variable (f : ℕ → ℤ) (a b : ℤ) (n : ℕ)

/-- `B j = f j + f (j+1) + 1`. -/
def Bv (j : ℕ) : ℤ := f j + f (j + 1) + 1

/-- The `(j+1)`-th digit `f (j+1) - 3 f j`. -/
def dig (j : ℕ) : ℤ := f (j + 1) - 3 * f j

/-- Number of `j < M` with `dig j = 1` (ones among digits `1, …, M`). -/
def Ccnt (M : ℕ) : ℕ := ((range M).filter (fun j => dig f j = 1)).card

/-- Number of `j < M` with `dig j = dig (j+1) ≠ 1` (pairs `00`, `22` at digits `j+1, j+2`). -/
def Gcnt (M : ℕ) : ℕ := ((range M).filter (fun j => dig f j = dig f (j + 1) ∧ dig f j ≠ 1)).card

/-- `Y = B₀ + Σ_{1 ≤ i ≤ n} (B_i - 3B_{i-1}) z^i`. -/
noncomputable def Yser : ℤ⟦X⟧ :=
  PowerSeries.mk fun j => if j ≤ n then (if j = 0 then Bv f 0 else Bv f j - 3 * Bv f (j - 1)) else 0

/-- `T = Y/(1 - 3z)`. -/
noncomputable def Tser : ℤ⟦X⟧ := Yser f n * G3

/-- `U = (Y² - 4aY - 16b)/(1 - 3z)`. -/
noncomputable def User : ℤ⟦X⟧ := Yser f n * Tser f n - C (4 * a) * Tser f n - C (16 * b) * G3

theorem coeff_Yser_of_lt {j : ℕ} (hj : n < j) : coeff j (Yser f n) = 0 := by
  rw [Yser, coeff_mk, ite_eq_right (by omega)]

theorem coeff_Yser_zero : coeff 0 (Yser f n) = Bv f 0 := by
  rw [Yser, coeff_mk, ite_eq_left (Nat.zero_le _), ite_eq_left rfl]

theorem coeff_Yser_succ {k : ℕ} (hk : k + 1 ≤ n) :
    coeff (k + 1) (Yser f n) = Bv f (k + 1) - 3 * Bv f k := by
  rw [Yser, coeff_mk, ite_eq_left hk, ite_eq_right (Nat.succ_ne_zero k), Nat.add_sub_cancel]

theorem one_sub_mul_Tser : (1 - C (3 : ℤ) * X) * Tser f n = Yser f n := by
  rw [Tser, mul_left_comm, one_sub_three_mul_G3, mul_one]

theorem coeff_Tser_zero : coeff 0 (Tser f n) = coeff 0 (Yser f n) := by
  have := congrArg (coeff 0) (one_sub_mul_Tser f n)
  rwa [coeff_zero_one_sub_C_mul_X_mul] at this

theorem coeff_Tser_succ (k : ℕ) :
    coeff (k + 1) (Tser f n) = 3 * coeff k (Tser f n) + coeff (k + 1) (Yser f n) := by
  have := congrArg (coeff (k + 1)) (one_sub_mul_Tser f n)
  rw [coeff_succ_one_sub_C_mul_X_mul] at this
  linarith

theorem coeff_Tser_eq {k : ℕ} (hk : k ≤ n) : coeff k (Tser f n) = Bv f k := by
  induction k with
  | zero => rw [coeff_Tser_zero, coeff_Yser_zero]
  | succ k ih =>
    rw [coeff_Tser_succ, ih (by omega), coeff_Yser_succ f n hk]
    ring

theorem coeff_Tser_tail (k : ℕ) : coeff (n + k) (Tser f n) = 3 ^ k * coeff n (Tser f n) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [← Nat.add_assoc, coeff_Tser_succ, ih, coeff_Yser_of_lt f n (by omega), pow_succ]
    ring

theorem coeff_Tser_N_eq_sum :
    coeff n (Tser f n) = ∑ i ∈ range (n + 1), coeff i (Yser f n) * 3 ^ (n - i) := by
  rw [Tser, coeff_mul,
    Finset.Nat.sum_antidiagonal_eq_sum_range_succ (fun a b => coeff a (Yser f n) * coeff b G3)]
  simp only [G3, coeff_mk]

theorem coeff_two_N_YT :
    coeff (2 * n) (Yser f n * Tser f n) = coeff n (Tser f n) ^ 2 := by
  rw [coeff_mul,
    Finset.Nat.sum_antidiagonal_eq_sum_range_succ
      (fun a b => coeff a (Yser f n) * coeff b (Tser f n))]
  rw [show (2 * n).succ = (n + 1) + n by omega, sum_range_add]
  have h2 : ∑ x ∈ range n, coeff (n + 1 + x) (Yser f n) * coeff (2 * n - (n + 1 + x)) (Tser f n)
      = 0 := sum_eq_zero (fun x _ => by rw [coeff_Yser_of_lt f n (by omega), zero_mul])
  rw [h2, add_zero]
  calc ∑ i ∈ range (n + 1), coeff i (Yser f n) * coeff (2 * n - i) (Tser f n)
      = coeff n (Tser f n) * ∑ i ∈ range (n + 1), coeff i (Yser f n) * 3 ^ (n - i) := by
        rw [Finset.mul_sum]
        apply sum_congr rfl
        intro i hi
        rw [mem_range] at hi
        rw [show 2 * n - i = n + (n - i) by omega, coeff_Tser_tail]
        ring
    _ = coeff n (Tser f n) * coeff n (Tser f n) := by rw [← coeff_Tser_N_eq_sum]
    _ = _ := (sq _).symm

theorem one_sub_mul_User :
    (1 - C (3 : ℤ) * X) * User f a b n =
      Yser f n * Yser f n - C (4 * a) * Yser f n - C (16 * b) := by
  rw [User]
  linear_combination (Yser f n - C (4 * a)) * one_sub_mul_Tser f n -
    C (16 * b) * one_sub_three_mul_G3

/-- The top coefficient: `U_{2n} = B_n² - 4a 3ⁿ B_n - 16b 9ⁿ`. -/
theorem coeff_User_two_N :
    coeff (2 * n) (User f a b n) = Bv f n ^ 2 - 4 * a * 3 ^ n * Bv f n - 16 * b * 9 ^ n := by
  have ht : coeff (2 * n) (Tser f n) = 3 ^ n * Bv f n := by
    rw [two_mul, coeff_Tser_tail, coeff_Tser_eq f n le_rfl]
  rw [User, map_sub, map_sub, coeff_two_N_YT, coeff_C_mul, coeff_C_mul, ht,
    coeff_Tser_eq f n le_rfl, G3, coeff_mk, pow_mul]
  norm_num
  ring

theorem coeff_qser_succ (k : ℕ) :
    coeff (k + 1) (Yser f n * Yser f n - C (4 * a) * Yser f n - C (16 * b)) =
      coeff (k + 1) (Yser f n * Yser f n) - 4 * a * coeff (k + 1) (Yser f n) := by
  rw [map_sub, map_sub, coeff_C_mul, coeff_C, ite_eq_right (Nat.succ_ne_zero k), sub_zero]

theorem coeff_User_succ (k : ℕ) :
    coeff (k + 1) (User f a b n) = 3 * coeff k (User f a b n) +
      coeff (k + 1) (Yser f n * Yser f n - C (4 * a) * Yser f n - C (16 * b)) := by
  have := congrArg (coeff (k + 1)) (one_sub_mul_User f a b n)
  rw [coeff_succ_one_sub_C_mul_X_mul] at this
  linarith

theorem coeff_User_zero :
    coeff 0 (User f a b n) =
      coeff 0 (Yser f n * Yser f n) - 4 * a * coeff 0 (Yser f n) - 16 * b := by
  have := congrArg (coeff 0) (one_sub_mul_User f a b n)
  rw [coeff_zero_one_sub_C_mul_X_mul, map_sub, map_sub, coeff_C_mul, coeff_C, ite_eq_left rfl] at this
  exact this

/-- **Frobenius parity.** `U_{2j} ≡ U_{2j+1} ≡ T_j (mod 2)` for every `j`. -/
theorem parity_User (j : ℕ) :
    ((coeff (2 * j) (User f a b n) : ℤ) : ZMod 2) = ((coeff j (Tser f n) : ℤ) : ZMod 2) ∧
    ((coeff (2 * j + 1) (User f a b n) : ℤ) : ZMod 2) = ((coeff j (Tser f n) : ℤ) : ZMod 2) := by
  have h3 : (3 : ZMod 2) = 1 := by decide
  have h4 : (4 : ZMod 2) = 0 := by decide
  have h16 : (16 : ZMod 2) = 0 := by decide
  have hstep : ∀ k, ((coeff (k + 1) (User f a b n) : ℤ) : ZMod 2) =
      ((coeff k (User f a b n) : ℤ) : ZMod 2) +
        ((coeff (k + 1) (Yser f n * Yser f n) : ℤ) : ZMod 2) := by
    intro k
    rw [coeff_User_succ, coeff_qser_succ]
    push_cast
    rw [h3, h4]
    ring
  induction j with
  | zero =>
    have hU0 : ((coeff 0 (User f a b n) : ℤ) : ZMod 2) = ((coeff 0 (Tser f n) : ℤ) : ZMod 2) := by
      rw [coeff_User_zero, coeff_Tser_zero]
      push_cast
      rw [h4, h16]
      have := zmod_coeff_sq_even (Yser f n) 0
      rw [Nat.mul_zero] at this
      rw [this]
      ring
    refine ⟨by simpa using hU0, ?_⟩
    have := hstep 0
    have hodd := zmod_coeff_sq_odd (Yser f n) 0
    simp only [Nat.mul_zero, Nat.zero_add] at hodd ⊢
    rw [this, hU0, hodd, add_zero]
  | succ j ih =>
    have e1 : 2 * (j + 1) = 2 * j + 1 + 1 := by ring
    have hA : ((coeff (2 * (j + 1)) (User f a b n) : ℤ) : ZMod 2) =
        ((coeff (j + 1) (Tser f n) : ℤ) : ZMod 2) := by
      have hs := hstep (2 * j + 1)
      rw [← e1, zmod_coeff_sq_even] at hs
      rw [hs, ih.2, coeff_Tser_succ]
      push_cast
      rw [h3]
      ring
    refine ⟨hA, ?_⟩
    rw [hstep, hA, zmod_coeff_sq_odd, add_zero]

/-- The coefficient sum `L = Σ_{i ≤ n} |Y_i|`. -/
noncomputable def Lsum : ℤ := ∑ j ∈ range (n + 1), |coeff j (Yser f n)|

theorem sum_abs_Yser_two_N :
    ∑ j ∈ range (2 * n + 1), |coeff j (Yser f n)| = Lsum f n := by
  rw [show 2 * n + 1 = (n + 1) + n by ring, sum_range_add, Lsum]
  have : ∑ x ∈ range n, |coeff (n + 1 + x) (Yser f n)| = 0 :=
    sum_eq_zero (fun x _ => by rw [coeff_Yser_of_lt f n (by omega), abs_zero])
  rw [this, add_zero]

/-- **Upper bound.** If `|U_{2n}| ≤ K 3ⁿ` then `2 Σ_{j<n} |U_j| ≤ K + L² + 4|a| L`. -/
theorem two_sum_User_le (K : ℤ)
    (hK : |Bv f n ^ 2 - 4 * a * 3 ^ n * Bv f n - 16 * b * 9 ^ n| ≤ K * 3 ^ n) :
    2 * ∑ j ∈ range n, |coeff j (User f a b n)| ≤ K + Lsum f n ^ 2 + 4 * |a| * Lsum f n := by
  set u : ℕ → ℤ := fun k => coeff k (User f a b n) with hu
  set q : ℕ → ℤ := fun k =>
    coeff k (Yser f n * Yser f n - C (4 * a) * Yser f n - C (16 * b)) with hq
  set s : ℕ → ℤ := fun k => coeff k (Yser f n * Yser f n) with hs
  set y : ℕ → ℤ := fun k => coeff k (Yser f n) with hy
  have hrec : ∀ k, u (k + 1) = 3 * u k + q (k + 1) := fun k => coeff_User_succ f a b n k
  have hqk : ∀ k, |q (k + 1)| ≤ |s (k + 1)| + 4 * |a| * |y (k + 1)| := by
    intro k
    have : q (k + 1) = s (k + 1) - 4 * a * y (k + 1) := coeff_qser_succ f a b n k
    rw [this]
    calc |s (k + 1) - 4 * a * y (k + 1)| ≤ |s (k + 1)| + |4 * a * y (k + 1)| := abs_sub _ _
    _ = |s (k + 1)| + 4 * |a| * |y (k + 1)| := by rw [abs_mul, abs_mul]; norm_num
  -- backward from 2n
  have hb := bwd_bound u q hrec n n
  have h2N : |u (n + n)| ≤ K * 3 ^ n := by
    simp only [hu]
    rw [show n + n = 2 * n by ring, coeff_User_two_N f a b n]
    exact hK
  have hUN : |u n| ≤ K + ∑ i ∈ range n, |q (n + i + 1)| := by
    have hpos : (0 : ℤ) < 3 ^ n := by positivity
    have : 3 ^ n * |u n| ≤ 3 ^ n * (K + ∑ i ∈ range n, |q (n + i + 1)|) := by nlinarith
    exact le_of_mul_le_mul_left this hpos
  have hf := fwd_sum u q hrec n
  have hsplit : ∑ j ∈ range n, |q (j + 1)| + ∑ i ∈ range n, |q (n + i + 1)| =
      ∑ j ∈ range (n + n), |q (j + 1)| := by
    rw [sum_range_add]
  -- the numerator coefficients
  have hL0 : 0 ≤ Lsum f n := sum_nonneg (fun _ _ => abs_nonneg _)
  have hq2 : ∑ j ∈ range (n + n), |q (j + 1)| ≤ Lsum f n ^ 2 + 4 * |a| * Lsum f n := by
    have h1 : ∑ j ∈ range (n + n), |q (j + 1)| ≤
        ∑ j ∈ range (n + n), |s (j + 1)| + 4 * |a| * ∑ j ∈ range (n + n), |y (j + 1)| := by
      rw [Finset.mul_sum, ← sum_add_distrib]
      exact sum_le_sum (fun k _ => hqk k)
    have hS : ∑ j ∈ range (n + n), |s (j + 1)| ≤ Lsum f n ^ 2 := by
      have e := sum_abs_coeff_mul_le (Yser f n) (Yser f n) (2 * n)
      rw [sum_abs_Yser_two_N] at e
      have : ∑ j ∈ range (n + n), |s (j + 1)| ≤ ∑ j ∈ range (2 * n + 1), |s j| := by
        rw [sum_range_succ', show n + n = 2 * n by ring]
        linarith [abs_nonneg (s 0)]
      simp only [hs] at this ⊢
      nlinarith
    have hY : ∑ j ∈ range (n + n), |y (j + 1)| ≤ Lsum f n := by
      rw [← sum_abs_Yser_two_N, sum_range_succ', show n + n = 2 * n by ring]
      simp only [hy]
      linarith [abs_nonneg (coeff 0 (Yser f n))]
    have ha : 0 ≤ 4 * |a| := by positivity
    nlinarith
  linarith

/-! ### Digit bookkeeping -/

theorem Ccnt_eq (M : ℕ) :
    (Ccnt f M : ℤ) = ∑ j ∈ range M, (if dig f j = 1 then (1 : ℤ) else 0) := by
  rw [Ccnt, card_filter]
  push_cast
  rfl

theorem Gcnt_eq (M : ℕ) :
    (Gcnt f M : ℤ) =
      ∑ j ∈ range M, (if dig f j = dig f (j + 1) ∧ dig f j ≠ 1 then (1 : ℤ) else 0) := by
  rw [Gcnt, card_filter]
  push_cast
  rfl

theorem ind_sum_mono (p : ℕ → Prop) [DecidablePred p] {M M' : ℕ} (h : M ≤ M') :
    ∑ j ∈ range M, (if p j then (1 : ℤ) else 0) ≤ ∑ j ∈ range M', (if p j then (1 : ℤ) else 0) :=
  sum_le_sum_of_subset_of_nonneg (range_subset_range.mpr h)
    (fun _ _ _ => by split_ifs <;> norm_num)

/-- The pair cost: `|p + r - 2| ≤ 2[p = r ≠ 1] + [p = 1] + [r = 1]` for digits `p, r ∈ {0,1,2}`. -/
theorem pair_cost (p r : ℤ) (hp : 0 ≤ p ∧ p ≤ 2) (hr : 0 ≤ r ∧ r ≤ 2) :
    |p + r - 2| ≤ 2 * (if p = r ∧ p ≠ 1 then (1 : ℤ) else 0) +
      (if p = 1 then (1 : ℤ) else 0) + (if r = 1 then (1 : ℤ) else 0) := by
  obtain ⟨hp0, hp2⟩ := hp
  obtain ⟨hr0, hr2⟩ := hr
  interval_cases p <;> interval_cases r <;> norm_num

/-- `L ≤ |B₀| + 2(G + C)`. -/
theorem Lsum_le (hd : ∀ k, 0 ≤ dig f k ∧ dig f k ≤ 2) :
    Lsum f n ≤ |Bv f 0| + 2 * ((Gcnt f n : ℤ) + Ccnt f (n + 1)) := by
  rw [Lsum, sum_range_succ', coeff_Yser_zero, Gcnt_eq, Ccnt_eq]
  have hterm : ∀ i ∈ range n, |coeff (i + 1) (Yser f n)| ≤
      2 * (if dig f i = dig f (i + 1) ∧ dig f i ≠ 1 then (1 : ℤ) else 0) +
        (if dig f i = 1 then (1 : ℤ) else 0) + (if dig f (i + 1) = 1 then (1 : ℤ) else 0) := by
    intro i hi
    rw [mem_range] at hi
    rw [coeff_Yser_succ f n (by omega)]
    have e : Bv f (i + 1) - 3 * Bv f i = dig f i + dig f (i + 1) - 2 := by
      simp only [Bv, dig]
      ring
    rw [e]
    exact pair_cost _ _ (hd i) (hd (i + 1))
  have h1 := sum_le_sum hterm
  rw [sum_add_distrib, sum_add_distrib, ← Finset.mul_sum] at h1
  have hc1 := ind_sum_mono (fun j => dig f j = 1) (show n ≤ n + 1 by omega)
  have hc2 : ∑ i ∈ range n, (if dig f (i + 1) = 1 then (1 : ℤ) else 0) ≤
      ∑ j ∈ range (n + 1), (if dig f j = 1 then (1 : ℤ) else 0) := by
    rw [sum_range_succ' (fun j => if dig f j = 1 then (1 : ℤ) else 0)]
    have : (0 : ℤ) ≤ if dig f 0 = 1 then (1 : ℤ) else 0 := by split_ifs <;> norm_num
    linarith
  linarith

/-- **Lower bound (parity).** `2⌊n/2⌋ ≤ Σ_{j<n} |U_j| + 2C`. -/
theorem lower (hd : ∀ k, 0 ≤ dig f k ∧ dig f k ≤ 2) :
    2 * ((n / 2 : ℕ) : ℤ) ≤ ∑ j ∈ range n, |coeff j (User f a b n)| + 2 * Ccnt f (n + 1) := by
  have hne : ∀ x : ℤ, ((x : ℤ) : ZMod 2) = 1 → 1 ≤ |x| := by
    intro x hx
    apply Int.one_le_abs
    intro h0
    rw [h0, Int.cast_zero] at hx
    exact absurd hx (by decide)
  have hpair : ∀ j ∈ range (n / 2), (2 : ℤ) ≤
      |coeff (2 * j) (User f a b n)| + |coeff (2 * j + 1) (User f a b n)| +
        2 * (if dig f j = 1 then (1 : ℤ) else 0) := by
    intro j hj
    rw [mem_range] at hj
    by_cases h1 : dig f j = 1
    · rw [ite_eq_left h1]
      linarith [abs_nonneg (coeff (2 * j) (User f a b n)),
        abs_nonneg (coeff (2 * j + 1) (User f a b n))]
    · rw [ite_eq_right h1]
      have hT : coeff j (Tser f n) = Bv f j := coeff_Tser_eq f n (by omega)
      have hodd : (2 : ℤ) ∣ Bv f j - 1 := by
        have := hd j
        simp only [dig] at this h1
        simp only [Bv]
        omega
      have hB : ((Bv f j : ℤ) : ZMod 2) = 1 := by
        have := (ZMod.intCast_zmod_eq_zero_iff_dvd (Bv f j - 1) 2).mpr (by exact_mod_cast hodd)
        push_cast at this
        exact sub_eq_zero.mp this
      obtain ⟨p0, p1⟩ := parity_User f a b n j
      rw [hT, hB] at p0 p1
      linarith [hne _ p0, hne _ p1]
  have hs := sum_le_sum hpair
  rw [sum_add_distrib, ← Finset.mul_sum, ← sum_range_two_mul (fun k => |coeff k (User f a b n)|)]
    at hs
  simp only [sum_const, card_range, nsmul_eq_mul] at hs
  have hsub : ∑ k ∈ range (2 * (n / 2)), |coeff k (User f a b n)| ≤
      ∑ k ∈ range n, |coeff k (User f a b n)| :=
    sum_le_sum_of_subset_of_nonneg (range_subset_range.mpr (by omega))
      (fun _ _ _ => abs_nonneg _)
  have hc := ind_sum_mono (fun j => dig f j = 1) (show n / 2 ≤ n + 1 by omega)
  rw [Ccnt_eq]
  linarith

/-- **Integer core.** For an integer sequence with digits `dig k ∈ {0,1,2}` and
`|B_n² - 4a 3ⁿ B_n - 16b 9ⁿ| ≤ K 3ⁿ`:
`2(n+1) ≤ 4 + 4C + K + X² + 4|a|X`, `X = |B₀| + 2(G + C)`, `G = Gcnt n`, `C = Ccnt (n+1)`. -/
theorem core (hd : ∀ k, 0 ≤ dig f k ∧ dig f k ≤ 2) (K : ℤ)
    (hK : |Bv f n ^ 2 - 4 * a * 3 ^ n * Bv f n - 16 * b * 9 ^ n| ≤ K * 3 ^ n) :
    2 * ((n : ℤ) + 1) ≤ 4 + 4 * (Ccnt f (n + 1) : ℤ) + K +
      (|Bv f 0| + 2 * ((Gcnt f n : ℤ) + Ccnt f (n + 1))) ^ 2 +
      4 * |a| * (|Bv f 0| + 2 * ((Gcnt f n : ℤ) + Ccnt f (n + 1))) := by
  have hup := two_sum_User_le f a b n K hK
  have hlo := lower f a b n hd
  have hL := Lsum_le f n hd
  have hL0 : 0 ≤ Lsum f n := sum_nonneg (fun _ _ => abs_nonneg _)
  have hdiv : (n : ℤ) ≤ 2 * ((n / 2 : ℕ) : ℤ) + 1 := by omega
  have ha : 0 ≤ |a| := abs_nonneg a
  set Xv := |Bv f 0| + 2 * ((Gcnt f n : ℤ) + Ccnt f (n + 1))
  have hsq : Lsum f n ^ 2 ≤ Xv ^ 2 := pow_le_pow_left₀ hL0 hL 2
  have hlin : 4 * |a| * Lsum f n ≤ 4 * |a| * Xv := mul_le_mul_of_nonneg_left hL (by positivity)
  linarith

end Series

/-! ## Genuine real floors -/

/-- `fl y j = ⌊3^j y⌋`. -/
noncomputable def fl (y : ℝ) (j : ℕ) : ℤ := ⌊(3 : ℝ) ^ j * y⌋

/-- The `(j+1)`-th fractional ternary digit of `y`: `⌊3^(j+1) y⌋ - 3⌊3^j y⌋`. -/
noncomputable def trit (y : ℝ) (j : ℕ) : ℤ := dig (fl y) j

/-- `C₁(y; N) = #{j < N : trit y j = 1}`: ones among the first `N` fractional trits. -/
noncomputable def ones (y : ℝ) (N : ℕ) : ℕ := Ccnt (fl y) N

/-- `G(y; N) = #{j < N - 1 : trit y j = trit y (j+1) ≠ 1}`: adjacent `00`/`22` pairs wholly
inside the first `N` fractional trits. -/
noncomputable def pairs (y : ℝ) (N : ℕ) : ℕ := Gcnt (fl y) (N - 1)

theorem ones_def (y : ℝ) (N : ℕ) :
    ones y N = ((range N).filter (fun j => trit y j = 1)).card := rfl

theorem pairs_def (y : ℝ) (N : ℕ) :
    pairs y N =
      ((range (N - 1)).filter (fun j => trit y j = trit y (j + 1) ∧ trit y j ≠ 1)).card := rfl

/-- The trits are genuine ternary digits. -/
theorem trit_mem (y : ℝ) (j : ℕ) : 0 ≤ trit y j ∧ trit y j ≤ 2 := by
  unfold trit dig fl
  have e : (3 : ℝ) ^ (j + 1) * y = 3 * ((3 : ℝ) ^ j * y) := by ring
  rw [e]
  set x := (3 : ℝ) ^ j * y
  have h1 := Int.floor_le x
  have h2 := Int.lt_floor_add_one x
  have h3 := Int.floor_le (3 * x)
  have h4 := Int.lt_floor_add_one (3 * x)
  have lo : ((3 * ⌊x⌋ : ℤ) : ℝ) ≤ 3 * x := by push_cast; linarith
  have hi : (3 * x : ℝ) < ((3 * ⌊x⌋ + 3 : ℤ) : ℝ) := by push_cast; linarith
  have lo' : 3 * ⌊x⌋ ≤ ⌊3 * x⌋ := Int.le_floor.mpr lo
  have hi' : ⌊3 * x⌋ < 3 * ⌊x⌋ + 3 := by
    rw [Int.floor_lt]
    exact hi
  constructor <;> omega

/-- The nearness bound `|B_n² - 4a 3ⁿ B_n - 16b 9ⁿ| ≤ K 3ⁿ` for the genuine floors. -/
theorem near (y : ℝ) (a b : ℤ) (hy : y ^ 2 = a * y + b) (K : ℤ) (hK : 1 + 4 * |2 * y - a| ≤ K)
    (n : ℕ) :
    |Bv (fl y) n ^ 2 - 4 * a * 3 ^ n * Bv (fl y) n - 16 * b * 9 ^ n| ≤ K * 3 ^ n := by
  set A : ℝ := (3 : ℝ) ^ n with hA
  have hA1 : (1 : ℝ) ≤ A := one_le_pow₀ (by norm_num)
  have e1 : (3 : ℝ) ^ (n + 1) * y = 3 * (A * y) := by rw [hA]; ring
  have h1 := Int.floor_le (A * y)
  have h2 := Int.lt_floor_add_one (A * y)
  have h3 := Int.floor_le (3 * (A * y))
  have h4 := Int.lt_floor_add_one (3 * (A * y))
  set δ : ℝ := (Bv (fl y) n : ℝ) - 4 * y * A with hδ
  have hBv : (Bv (fl y) n : ℝ) = (⌊A * y⌋ : ℝ) + (⌊3 * (A * y)⌋ : ℝ) + 1 := by
    simp only [Bv, fl]
    rw [e1]
    push_cast
    rfl
  have hδ1 : |δ| ≤ 1 := by
    rw [abs_le, hδ, hBv]
    constructor <;> linarith
  have key : ((Bv (fl y) n : ℝ)) ^ 2 - 4 * a * A * Bv (fl y) n - 16 * b * A ^ 2 =
      δ * (δ + 4 * (2 * y - a) * A) := by
    rw [hδ]
    linear_combination (16 * A ^ 2) * hy
  have hbound : |δ * (δ + 4 * (2 * y - a) * A)| ≤ K * A := by
    rw [abs_mul]
    have h5 : |δ + 4 * (2 * y - a) * A| ≤ 1 + 4 * |2 * y - a| * A := by
      calc |δ + 4 * (2 * y - a) * A| ≤ |δ| + |4 * (2 * y - a) * A| := abs_add_le _ _
      _ = |δ| + 4 * |2 * y - a| * A := by
        rw [abs_mul, abs_mul, abs_of_pos (show (0 : ℝ) < A by linarith)]
        norm_num
      _ ≤ 1 + 4 * |2 * y - a| * A := by linarith
    have h6 : 1 + 4 * |2 * y - a| * A ≤ K * A := by
      have : 0 ≤ |2 * y - a| := abs_nonneg _
      nlinarith
    calc |δ| * |δ + 4 * (2 * y - a) * A| ≤ 1 * (1 + 4 * |2 * y - a| * A) :=
          mul_le_mul hδ1 h5 (abs_nonneg _) (by norm_num)
    _ ≤ K * A := by linarith
  have h9 : (9 : ℝ) ^ n = A ^ 2 := by rw [hA, ← pow_mul, mul_comm, pow_mul]; norm_num
  have : |((Bv (fl y) n ^ 2 - 4 * a * 3 ^ n * Bv (fl y) n - 16 * b * 9 ^ n : ℤ) : ℝ)| ≤
      ((K * 3 ^ n : ℤ) : ℝ) := by
    push_cast
    rw [h9, ← hA, ← key] at *
    rw [← key] at hbound
    exact hbound
  exact_mod_cast this

/-- **Main theorem (any real root of a monic integer quadratic).** If `y² = a y + b` with
`a b : ℤ` and `K : ℤ` satisfies `1 + 4|2y - a| ≤ K`, then for every `N`, with
`X = |⌊y⌋ + ⌊3y⌋ + 1| + 2(G + C)`, `G = pairs y N`, `C = ones y N`:

  `2N ≤ 4 + 4C + K + X² + 4|a| X`. -/
theorem pair_bound (y : ℝ) (a b : ℤ) (hy : y ^ 2 = a * y + b) (K : ℤ)
    (hK : 1 + 4 * |2 * y - a| ≤ K) (N : ℕ) :
    2 * (N : ℤ) ≤ 4 + 4 * (ones y N : ℤ) + K +
      (|⌊y⌋ + ⌊3 * y⌋ + 1| + 2 * ((pairs y N : ℤ) + ones y N)) ^ 2 +
      4 * |a| * (|⌊y⌋ + ⌊3 * y⌋ + 1| + 2 * ((pairs y N : ℤ) + ones y N)) := by
  have hB0 : Bv (fl y) 0 = ⌊y⌋ + ⌊3 * y⌋ + 1 := by simp [Bv, fl]
  have hK1 : (1 : ℤ) ≤ K := by
    have : (1 : ℝ) ≤ K := by linarith [abs_nonneg (2 * y - a)]
    exact_mod_cast this
  rcases N with _ | n
  · simp only [CharP.cast_eq_zero, mul_zero]
    have h0 : (0 : ℤ) ≤ ones y 0 := Nat.cast_nonneg _
    have hX : (0 : ℤ) ≤ |⌊y⌋ + ⌊3 * y⌋ + 1| + 2 * ((pairs y 0 : ℤ) + ones y 0) := by positivity
    have : (0 : ℤ) ≤ 4 * |a| * (|⌊y⌋ + ⌊3 * y⌋ + 1| + 2 * ((pairs y 0 : ℤ) + ones y 0)) := by
      positivity
    nlinarith
  · have := core (fl y) a b n (trit_mem y) K (near y a b hy K hK n)
    rw [hB0] at this
    simp only [ones, pairs, Nat.add_sub_cancel]
    push_cast
    linarith

/-! ## The four named constants -/

open Real

theorem sqrt2_bounds : (1.4 : ℝ) < √2 ∧ √2 < 1.42 := by
  have h := Real.sq_sqrt (show (0 : ℝ) ≤ 2 by norm_num)
  have h0 := Real.sqrt_nonneg 2
  constructor <;> nlinarith

theorem golden_bounds : (1.6 : ℝ) < goldenRatio ∧ goldenRatio < 1.62 := by
  have h := goldenRatio_sq
  have h0 := one_lt_goldenRatio
  constructor <;> nlinarith

/-- Turning the quadratic bound into `2N ≤ (2E + c)²`. -/
theorem sq_form {N C G A K B0 c : ℤ} (hC0 : 0 ≤ C) (hG0 : 0 ≤ G)
    (h : 2 * N ≤ 4 + 4 * C + K + (B0 + 2 * (G + C)) ^ 2 + 4 * A * (B0 + 2 * (G + C)))
    (hc : 4 + K + B0 ^ 2 + 4 * A * B0 ≤ c ^ 2) (hc' : 2 + 2 * B0 + 4 * A ≤ 2 * c) :
    2 * N ≤ (2 * (G + C) + c) ^ 2 := by
  nlinarith

/-- **√2.** `2N ≤ (2(G + C) + 8)²` for the genuine ternary digits of `√2`. -/
theorem sqrt2_bound (N : ℕ) : 2 * (N : ℤ) ≤ (2 * ((pairs √2 N : ℤ) + ones √2 N) + 8) ^ 2 := by
  obtain ⟨l, u⟩ := sqrt2_bounds
  have hy : (√2) ^ 2 = ((0 : ℤ) : ℝ) * √2 + ((2 : ℤ) : ℝ) := by
    push_cast; rw [Real.sq_sqrt (by norm_num)]; ring
  have hK : 1 + 4 * |2 * √2 - ((0 : ℤ) : ℝ)| ≤ ((13 : ℤ) : ℝ) := by
    push_cast; rw [sub_zero, abs_of_pos (by linarith)]; linarith
  have h := pair_bound √2 0 2 hy 13 hK N
  have f0 : ⌊√2⌋ = 1 := by rw [Int.floor_eq_iff]; push_cast; constructor <;> linarith
  have f1 : ⌊3 * √2⌋ = 4 := by rw [Int.floor_eq_iff]; push_cast; constructor <;> linarith
  rw [f0, f1] at h
  norm_num at h
  exact sq_form (A := 0) (K := 13) (B0 := 6) (Nat.cast_nonneg _) (Nat.cast_nonneg _)
    (by simpa using h) (by norm_num) (by norm_num)

/-- **φ.** `2N ≤ (2(G + C) + 9)²` for the genuine ternary digits of the golden ratio. -/
theorem golden_bound (N : ℕ) :
    2 * (N : ℤ) ≤ (2 * ((pairs goldenRatio N : ℤ) + ones goldenRatio N) + 9) ^ 2 := by
  obtain ⟨l, u⟩ := golden_bounds
  have hy : goldenRatio ^ 2 = ((1 : ℤ) : ℝ) * goldenRatio + ((1 : ℤ) : ℝ) := by
    push_cast; rw [goldenRatio_sq]; ring
  have hK : 1 + 4 * |2 * goldenRatio - ((1 : ℤ) : ℝ)| ≤ ((10 : ℤ) : ℝ) := by
    push_cast; rw [abs_of_pos (by linarith)]; linarith
  have h := pair_bound goldenRatio 1 1 hy 10 hK N
  have f0 : ⌊goldenRatio⌋ = 1 := by rw [Int.floor_eq_iff]; push_cast; constructor <;> linarith
  have f1 : ⌊3 * goldenRatio⌋ = 4 := by rw [Int.floor_eq_iff]; push_cast; constructor <;> linarith
  rw [f0, f1] at h
  norm_num at h
  exact sq_form (A := 1) (K := 10) (B0 := 6) (Nat.cast_nonneg _) (Nat.cast_nonneg _)
    (by simpa using h) (by norm_num) (by norm_num)

/-- **2√2.** `2N ≤ (2(G + C) + 13)²` for the genuine ternary digits of `2√2`. -/
theorem two_sqrt2_bound (N : ℕ) :
    2 * (N : ℤ) ≤ (2 * ((pairs (2 * √2) N : ℤ) + ones (2 * √2) N) + 13) ^ 2 := by
  obtain ⟨l, u⟩ := sqrt2_bounds
  have hy : (2 * √2) ^ 2 = ((0 : ℤ) : ℝ) * (2 * √2) + ((8 : ℤ) : ℝ) := by
    push_cast; rw [mul_pow, Real.sq_sqrt (by norm_num)]; ring
  have hK : 1 + 4 * |2 * (2 * √2) - ((0 : ℤ) : ℝ)| ≤ ((24 : ℤ) : ℝ) := by
    push_cast; rw [sub_zero, abs_of_pos (by linarith)]; linarith
  have h := pair_bound (2 * √2) 0 8 hy 24 hK N
  have f0 : ⌊2 * √2⌋ = 2 := by rw [Int.floor_eq_iff]; push_cast; constructor <;> linarith
  have f1 : ⌊3 * (2 * √2)⌋ = 8 := by rw [Int.floor_eq_iff]; push_cast; constructor <;> linarith
  rw [f0, f1] at h
  norm_num at h
  exact sq_form (A := 0) (K := 24) (B0 := 11) (Nat.cast_nonneg _) (Nat.cast_nonneg _)
    (by simpa using h) (by norm_num) (by norm_num)

/-- **2φ.** `2N ≤ (2(G + C) + 18)²` for the genuine ternary digits of `2φ`. -/
theorem two_golden_bound (N : ℕ) :
    2 * (N : ℤ) ≤ (2 * ((pairs (2 * goldenRatio) N : ℤ) + ones (2 * goldenRatio) N) + 18) ^ 2 := by
  obtain ⟨l, u⟩ := golden_bounds
  have hy : (2 * goldenRatio) ^ 2 = ((2 : ℤ) : ℝ) * (2 * goldenRatio) + ((4 : ℤ) : ℝ) := by
    push_cast; rw [mul_pow, goldenRatio_sq]; ring
  have hK : 1 + 4 * |2 * (2 * goldenRatio) - ((2 : ℤ) : ℝ)| ≤ ((19 : ℤ) : ℝ) := by
    push_cast; rw [abs_of_pos (by linarith)]; linarith
  have h := pair_bound (2 * goldenRatio) 2 4 hy 19 hK N
  have f0 : ⌊2 * goldenRatio⌋ = 3 := by
    rw [Int.floor_eq_iff]; push_cast; constructor <;> linarith
  have f1 : ⌊3 * (2 * goldenRatio)⌋ = 9 := by
    rw [Int.floor_eq_iff]; push_cast; constructor <;> linarith
  rw [f0, f1] at h
  norm_num at h
  exact sq_form (A := 2) (K := 19) (B0 := 13) (Nat.cast_nonneg _) (Nat.cast_nonneg _)
    (by simpa using h) (by norm_num) (by norm_num)

/-! ## The actual lower limit -/

open Filter

/-- If `2N ≤ (2 E_N + c)²` for every `N`, then `liminf_N E_N/√N ≥ 1/√2` in `EReal`. -/
theorem liminf_of_sq_bound (E : ℕ → ℕ) (c : ℕ) (h : ∀ N : ℕ, 2 * (N : ℤ) ≤ (2 * (E N : ℤ) + c) ^ 2) :
    ((1 / √2 : ℝ) : EReal) ≤ liminf (fun N : ℕ => (((E N : ℝ) / √(N : ℝ) : ℝ) : EReal)) atTop := by
  have ht2 : √2 * √2 = 2 := Real.mul_self_sqrt (by norm_num)
  have ht0 : 0 < √2 := by positivity
  apply le_of_forall_lt_imp_le_of_dense
  intro r hr
  induction r using EReal.rec with
  | bot => exact bot_le
  | top => exact absurd hr (not_lt.mpr le_top)
  | coe r =>
    rw [EReal.coe_lt_coe_iff] at hr
    refine le_liminf_of_le (by isBoundedDefault) ?_
    set ε := 1 / √2 - r with hε
    have hεpos : 0 < ε := by linarith
    rw [eventually_atTop]
    refine ⟨⌈((c : ℝ) / (2 * ε)) ^ 2⌉₊ + 1, fun N hN => ?_⟩
    rw [EReal.coe_le_coe_iff]
    have hNpos : (0 : ℝ) < N := by
      have : 1 ≤ N := by omega
      exact_mod_cast this
    have hs : 0 < √(N : ℝ) := Real.sqrt_pos.mpr hNpos
    have hss : √(N : ℝ) * √(N : ℝ) = N := Real.mul_self_sqrt hNpos.le
    -- √2 √N ≤ 2 E + c
    have hE : √2 * √(N : ℝ) ≤ 2 * (E N : ℝ) + c := by
      have h1 : (2 * (N : ℝ)) ≤ (2 * (E N : ℝ) + c) ^ 2 := by exact_mod_cast h N
      have h2 : 0 ≤ 2 * (E N : ℝ) + c := by positivity
      have h3 : (√2 * √(N : ℝ)) ^ 2 = 2 * N := by rw [mul_pow, sq, sq, ht2, hss]
      nlinarith [mul_pos ht0 hs]
    -- ε √N ≥ c/2
    have hc : (c : ℝ) / (2 * ε) ≤ √(N : ℝ) := by
      have hN' : ((c : ℝ) / (2 * ε)) ^ 2 ≤ N := by
        have := Nat.le_ceil (((c : ℝ) / (2 * ε)) ^ 2)
        have h' : (⌈((c : ℝ) / (2 * ε)) ^ 2⌉₊ : ℝ) ≤ N := by exact_mod_cast (by omega : _ ≤ N)
        linarith
      calc (c : ℝ) / (2 * ε) = √(((c : ℝ) / (2 * ε)) ^ 2) :=
            (Real.sqrt_sq (by positivity)).symm
      _ ≤ √(N : ℝ) := Real.sqrt_le_sqrt hN'
    have hεc : (c : ℝ) ≤ 2 * ε * √(N : ℝ) := by
      rw [div_le_iff₀ (by positivity)] at hc
      linarith
    rw [le_div_iff₀ hs]
    have hinv : 1 / √2 = √2 / 2 := by field_simp; linarith
    have hr' : r = √2 / 2 - ε := by rw [hε, hinv]; ring
    rw [hr']
    nlinarith

theorem sqrt2_liminf :
    ((1 / √2 : ℝ) : EReal) ≤ liminf (fun N : ℕ =>
      ((((pairs √2 N + ones √2 N : ℕ) : ℝ) / √(N : ℝ) : ℝ) : EReal)) atTop :=
  liminf_of_sq_bound (fun N => pairs √2 N + ones √2 N) 8 (fun N => by
    have := sqrt2_bound N; push_cast; exact this)

theorem golden_liminf :
    ((1 / √2 : ℝ) : EReal) ≤ liminf (fun N : ℕ =>
      ((((pairs goldenRatio N + ones goldenRatio N : ℕ) : ℝ) / √(N : ℝ) : ℝ) : EReal)) atTop :=
  liminf_of_sq_bound (fun N => pairs goldenRatio N + ones goldenRatio N) 9 (fun N => by
    have := golden_bound N; push_cast; exact this)

theorem two_sqrt2_liminf :
    ((1 / √2 : ℝ) : EReal) ≤ liminf (fun N : ℕ =>
      ((((pairs (2 * √2) N + ones (2 * √2) N : ℕ) : ℝ) / √(N : ℝ) : ℝ) : EReal)) atTop :=
  liminf_of_sq_bound (fun N => pairs (2 * √2) N + ones (2 * √2) N) 13 (fun N => by
    have := two_sqrt2_bound N; push_cast; exact this)

theorem two_golden_liminf :
    ((1 / √2 : ℝ) : EReal) ≤ liminf (fun N : ℕ =>
      ((((pairs (2 * goldenRatio) N + ones (2 * goldenRatio) N : ℕ) : ℝ) / √(N : ℝ) : ℝ) :
        EReal)) atTop :=
  liminf_of_sq_bound (fun N => pairs (2 * goldenRatio) N + ones (2 * goldenRatio) N) 18
    (fun N => by have := two_golden_bound N; push_cast; exact this)

end NormalityChecker.Phase70Pairs
