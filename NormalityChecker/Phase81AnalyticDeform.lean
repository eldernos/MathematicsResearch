module

public import Mathlib.Algebra.BigOperators.Field
public import Mathlib.Algebra.Order.BigOperators.Ring.Finset
public import Mathlib.Algebra.Order.Field.Rat
public import Mathlib.Data.Nat.Choose.Basic

/-!
# Phase 81 · Package F · Finite Wallis coefficient expansions

Pascal's identity gives both the recurrence for multiplication by `z - 2`
and the inverse change of basis. All coefficients are rational. The finite
support bound keeps every index in range and no analytic remainder is used.
-/

@[expose] public section

set_option autoImplicit false

open Finset

namespace NormalityChecker.Phase81AnalyticDeform

/-- The product `(2j - 1)!!`, with empty product one. -/
def oddDoubleFactorial (j : ℕ) : ℚ := ∏ i ∈ range j, (2 * (i : ℚ) + 1)

/-- The falling factorial of length `j` starting at `n`. -/
def fall (n j : ℕ) : ℚ := ∏ i ∈ range j, ((n : ℚ) - (i : ℚ))

/-- The coefficient of `z^n` in the Wallis series `F`. -/
def wallis (n : ℕ) : ℚ := (n.factorial : ℚ) / oddDoubleFactorial (n + 1)

/-- The coefficient of `z^n` in `(z - 2)^j F` when `j ≤ n`. -/
def centeredCoeff (n j : ℕ) : ℚ :=
  ∑ k ∈ range (j + 1), (j.choose k : ℚ) * (-2 : ℚ) ^ (j - k) * wallis (n - k)

/-- The coefficient of `z^n` in `B F` for a multiplier with coefficients `b`. -/
def triangularCoeff (b : ℕ → ℚ) (n : ℕ) : ℚ :=
  ∑ k ∈ range (n + 1), b k * wallis (n - k)

/-- Taylor coefficient of order `j` at 2 after truncation at degree `K`. -/
def truncatedJet (b : ℕ → ℚ) (K j : ℕ) : ℚ :=
  ∑ k ∈ range (K + 1), b k * (k.choose j : ℚ) * 2 ^ (k - j)

private theorem odd_factor_pos (i : ℕ) : 0 < 2 * (i : ℚ) + 1 :=
  add_pos_of_nonneg_of_pos (mul_nonneg zero_le_two (Nat.cast_nonneg i)) zero_lt_one

theorem oddDoubleFactorial_pos (j : ℕ) : 0 < oddDoubleFactorial j :=
  prod_pos fun i _ => odd_factor_pos i

theorem wallis_pos (n : ℕ) : 0 < wallis n :=
  div_pos (Nat.cast_pos.mpr (Nat.factorial_pos n)) (oddDoubleFactorial_pos _)

theorem fall_pos (n j : ℕ) (h : j ≤ n) : 0 < fall n j := by
  apply prod_pos
  intro i hi
  exact sub_pos.mpr (Nat.cast_lt.mpr ((mem_range.mp hi).trans_le h))

private theorem pascal_sum (g : ℕ → ℚ) (j : ℕ) :
    ∑ k ∈ range (j + 2), ((j + 1).choose k : ℚ) * g k =
      ∑ k ∈ range (j + 1), (j.choose k : ℚ) * (g (k + 1) + g k) := by
  rw [sum_range_succ']
  simp only [Nat.choose_succ_succ', Nat.cast_add, add_mul, mul_add, sum_add_distrib,
    Nat.choose_zero_right, Nat.cast_one, one_mul, add_assoc]
  congr 1
  have h := sum_range_succ' (fun k => (j.choose k : ℚ) * g k) (j + 1)
  rw [sum_range_succ] at h
  simpa using h.symm

private def translate (c : ℚ) (f : ℕ → ℚ) (j : ℕ) : ℚ :=
  ∑ k ∈ range (j + 1), (j.choose k : ℚ) * c ^ (j - k) * f k

private theorem translate_succ (c : ℚ) (f : ℕ → ℚ) (j : ℕ) :
    translate c f (j + 1) =
      translate c (fun k => f (k + 1)) j + c * translate c f j := by
  unfold translate
  simp only [mul_assoc]
  rw [pascal_sum (fun k => c ^ (j + 1 - k) * f k) j, mul_sum, ← sum_add_distrib]
  refine sum_congr rfl fun k hk => ?_
  have h : k ≤ j := mem_range_succ_iff.mp hk
  rw [Nat.add_sub_add_right, Nat.succ_sub h, pow_succ]
  ring

private theorem centeredCoeff_succ (n j : ℕ) :
    centeredCoeff (n + 1) (j + 1) =
      centeredCoeff n j + (-2) * centeredCoeff (n + 1) j := by
  simpa only [Nat.add_sub_add_right, translate, centeredCoeff] using
    translate_succ (-2) (fun k => wallis (n + 1 - k)) j

private theorem odd_succ (j : ℕ) :
    oddDoubleFactorial (j + 1) = oddDoubleFactorial j * (2 * (j : ℚ) + 1) :=
  prod_range_succ _ _

private theorem wallis_step (n : ℕ) :
    wallis n * (n + 1 : ℚ) = wallis (n + 1) * (2 * (n + 1 : ℚ) + 1) := by
  unfold wallis
  rw [← Nat.cast_succ, Nat.factorial_succ, Nat.cast_mul,
    odd_succ (n + 1), ← div_div, div_mul_cancel₀ _ (odd_factor_pos (n + 1)).ne',
    div_mul_eq_mul_div, mul_comm _ ((n + 1 : ℕ) : ℚ)]

private theorem fall_head (n j : ℕ) : fall (n + 1) (j + 1) = fall n j * (n + 1 : ℚ) := by
  unfold fall
  rw [prod_range_succ']
  simp

private theorem centered_mul_fall (n j : ℕ) (h : j ≤ n) :
    centeredCoeff n j * fall n j = wallis n * oddDoubleFactorial j := by
  induction j generalizing n with
  | zero => simp [centeredCoeff, fall, oddDoubleFactorial]
  | succ j ih =>
    obtain _ | n := n
    · omega
    have tail : fall (n + 1) (j + 1) = fall (n + 1) j * ((n : ℚ) + 1 - j) := by
      simp only [fall, prod_range_succ, Nat.cast_add, Nat.cast_one]
    rw [centeredCoeff_succ, add_mul, fall_head, ← mul_assoc, ih n (by omega),
      ← fall_head, tail, mul_assoc (-2), ← mul_assoc (centeredCoeff (n + 1) j),
      ih (n + 1) (by omega), mul_right_comm (wallis n), wallis_step, odd_succ]
    ring

/-- Exact normalized coefficient of a centered power. -/
theorem centeredCoeff_fall (n j : ℕ) (h : j ≤ n) :
    centeredCoeff n j / wallis n = oddDoubleFactorial j / fall n j := by
  rw [div_eq_div_iff (wallis_pos n).ne' (fall_pos n j h).ne', centered_mul_fall n j h, mul_comm]

/-- At the first admissible index the falling factorial equals `j!`. -/
theorem centeredCoeff_diagonal (j : ℕ) :
    centeredCoeff j j / wallis j = oddDoubleFactorial j / (j.factorial : ℚ) := by
  have hf : fall j j = (j.factorial : ℚ) := by
    induction j with
    | zero => simp [fall]
    | succ j ih => simp [fall_head, ih, Nat.factorial_succ, mul_comm]
  rw [centeredCoeff_fall j j le_rfl, hf]

-- Expand z^k back in centered powers. The two terms with factor 2 cancel.
private theorem monomial (n k : ℕ) (h : k ≤ n) :
    translate 2 (centeredCoeff n) k = wallis (n - k) := by
  induction k generalizing n with
  | zero => simp [translate, centeredCoeff]
  | succ k ih =>
    obtain _ | n := n
    · omega
    rw [translate_succ, Nat.succ_sub_succ, ← ih n (by omega)]
    unfold translate
    rw [mul_sum, ← sum_add_distrib]
    refine sum_congr rfl fun j _ => ?_
    simp only [centeredCoeff_succ]
    ring

private theorem monomial_fall (n K k : ℕ) (hk : k ≤ K) (h : K ≤ n) :
    wallis (n - k) / wallis n =
      ∑ j ∈ range (K + 1), (k.choose j : ℚ) * 2 ^ (k - j) *
        (oddDoubleFactorial j / fall n j) := by
  rw [← monomial n k (hk.trans h), translate, sum_div]
  refine Eq.trans ?_ (sum_subset (range_mono (Nat.succ_le_succ hk)) ?_)
  · refine sum_congr rfl fun j hj => ?_
    rw [← centeredCoeff_fall n j ((mem_range_succ_iff.mp hj).trans (hk.trans h)),
      mul_div_assoc]
  · intro j _ hj
    rw [Nat.choose_eq_zero_of_lt (show k < j by simpa [Nat.succ_le_iff] using hj)]
    simp

/-- For a multiplier supported in degrees `0,…,K`, the entire convolution
is a finite linear combination of its Taylor coefficients at 2. -/
theorem triangularCoeff_fall (b : ℕ → ℚ) (n K : ℕ) (h : K ≤ n)
    (hb : ∀ k : ℕ, K < k → b k = 0) :
    triangularCoeff b n / wallis n =
      ∑ j ∈ range (K + 1), truncatedJet b K j * (oddDoubleFactorial j / fall n j) := by
  have cut : triangularCoeff b n = ∑ k ∈ range (K + 1), b k * wallis (n - k) := by
    symm
    apply sum_subset (range_mono (Nat.succ_le_succ h))
    intro k _ hk
    rw [hb k (by simpa [Nat.succ_le_iff] using hk), zero_mul]
  rw [cut, sum_div]
  simp only [truncatedJet, sum_mul]
  rw [sum_comm (s := range (K + 1)) (t := range (K + 1))]
  refine sum_congr rfl fun k hk => ?_
  rw [mul_div_assoc, monomial_fall n K k (mem_range_succ_iff.mp hk) h, mul_sum]
  exact sum_congr rfl fun j _ => by simp only [mul_assoc]

/-- In ordinary derivative coordinates the diagonal factor is
`(2j - 1)!! / j!`, since the derivative is `j!` times the Taylor coefficient. -/
theorem triangularCoeff_derivatives (b : ℕ → ℚ) (n r : ℕ) (h : r ≤ n)
    (hb : ∀ k : ℕ, r < k → b k = 0) :
    triangularCoeff b n / wallis n =
      ∑ j ∈ range (r + 1), (oddDoubleFactorial j / (j.factorial : ℚ)) *
        (j.factorial * truncatedJet b r j) / fall n j := by
  rw [triangularCoeff_fall b n r h hb]
  refine sum_congr rfl fun j _ => ?_
  have hf : (j.factorial : ℚ) ≠ 0 := (Nat.cast_pos.mpr (Nat.factorial_pos j)).ne'
  rw [← mul_assoc, div_mul_cancel₀ _ hf, mul_comm (oddDoubleFactorial j), mul_div_assoc]

/-- Order zero for a constant multiplier. -/
theorem triangularCoeff_zero (b : ℕ → ℚ) (n : ℕ) (hb : ∀ k : ℕ, 0 < k → b k = 0) :
    triangularCoeff b n / wallis n = b 0 := by
  rw [triangularCoeff_fall b n 0 (Nat.zero_le _) hb]
  simp [truncatedJet, oddDoubleFactorial, fall]

/-- Order one for an affine multiplier. -/
theorem triangularCoeff_one (b : ℕ → ℚ) (n : ℕ) (h : 1 ≤ n)
    (hb : ∀ k : ℕ, 1 < k → b k = 0) :
    triangularCoeff b n / wallis n = b 0 + 2 * b 1 + b 1 / n := by
  rw [triangularCoeff_fall b n 1 h hb]
  simp [sum_range_succ, truncatedJet, oddDoubleFactorial, fall, div_eq_mul_inv, mul_comm]

end NormalityChecker.Phase81AnalyticDeform
