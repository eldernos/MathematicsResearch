module

public import NormalityChecker.Correlations
public import Mathlib.NumberTheory.Real.Irrational

/-! Linear sums for quadratic frequencies. The chord estimate follows IntervalFourier. -/
@[expose] public section
open Finset
namespace NormalityChecker.Phase101

private lemma chord {x δ : ℝ} (hδ : 0<δ) (lo : δ ≤ |x|) (hi : |x| ≤ 1-δ) :
    4*δ ≤ ‖phase x - 1‖ := by
  have bound {y : ℝ} (yl : δ ≤ y) (yh : y ≤ 1-δ) : 2*δ ≤ Real.sin (Real.pi*y) := by
    by_cases mid : y ≤ 1/2
    · have H := Real.mul_le_sin (mul_nonneg Real.pi_pos.le (hδ.le.trans yl))
        (show Real.pi*y≤Real.pi/2 by linarith [mul_le_mul_of_nonneg_left mid Real.pi_pos.le])
      field_simp [Real.pi_ne_zero] at H; nlinarith [mul_le_mul_of_nonneg_left yl Real.pi_pos.le,Real.pi_pos]
    · rw [← Real.sin_pi_sub]; have H := Real.mul_le_sin (x:=Real.pi-Real.pi*y)
            (by nlinarith [mul_le_mul_of_nonneg_left yh Real.pi_pos.le,mul_pos Real.pi_pos hδ])
            (by nlinarith [mul_lt_mul_of_pos_left (lt_of_not_ge mid) Real.pi_pos])
      field_simp [Real.pi_ne_zero] at H
      rw [show Real.pi-Real.pi*y=Real.pi*(1-y) by ring]; linarith
  have eqn : phase x = Complex.exp (Complex.I*((2*Real.pi*x:ℝ):ℂ)) := by unfold phase; push_cast; congr 1; ring
  rw [eqn,Complex.norm_exp_I_mul_ofReal_sub_one,Real.norm_eq_abs,show 2*Real.pi*x/2=Real.pi*x by ring]
  rw [abs_mul,abs_of_pos (by norm_num : (0:ℝ)<2)]
  have H := bound lo hi
  rcases le_or_gt 0 x with pos|neg
  · rw [abs_of_nonneg pos] at H; linarith [le_abs_self (Real.sin (Real.pi*x))]
  · rw [abs_of_neg neg,mul_neg,Real.sin_neg] at H; linarith [neg_le_abs (Real.sin (Real.pi*x))]


theorem separation {α β : ℝ} {s p : ℤ} (ha : Irrational α) (hb : Irrational β)
    (hs : α + β = s) (hp : α * β = p) {C m : ℕ}
    (hc : |β - α| + 1 < C) (hm : 1 ≤ m) (z : ℤ) :
    1 / ((C : ℝ) * m) < |α * m - z| := by
  have hm' : (1:ℝ) ≤ m := by exact_mod_cast hm
  have hc' : (1:ℝ) < C := by linarith [abs_nonneg (β - α)]
  have hcm : (1:ℝ) < C * (m:ℝ) := by nlinarith
  rw [div_lt_iff₀ (by linarith : 0 < (C:ℝ) * m)]
  by_cases h : 1 ≤ |α * m - z|
  · nlinarith
  have nz {x : ℝ} (hx : Irrational x) : x * m - z ≠ 0 := by
    intro he
    apply hx.ne_rational z (m:ℤ)
    push_cast
    exact (eq_div_iff (by linarith : (m:ℝ) ≠ 0)).mpr (sub_eq_zero.mp he)
  let k : ℤ := p * m ^ 2 - s * m * z + z ^ 2
  have hk : (k:ℝ) = (α * m - z) * (β * m - z) := by
    unfold k
    push_cast
    rw [← hs, ← hp]
    ring
  have hn : k ≠ 0 := by
    intro e
    exact mul_ne_zero (nz ha) (nz hb) (by rw [← hk, e]; simp)
  have hl : (1:ℝ) ≤ |(k:ℝ)| := by exact_mod_cast Int.one_le_abs hn
  rw [hk, abs_mul] at hl
  refine hl.trans_lt (mul_lt_mul_of_pos_left ?_ (abs_pos.mpr (nz ha)))
  calc
    _ = |(β - α) * m + (α * m - z)| := by ring_nf
    _ ≤ |(β - α) * m| + |α * m - z| := abs_add_le _ _
    _ < _ := by rw [abs_mul, abs_of_nonneg (by positivity : (0:ℝ) ≤ m)]; nlinarith

theorem linear_sums {α : ℝ} {C : ℕ} (hc : 1 ≤ C)
    (hsep : ∀ m : ℕ, 1 ≤ m → ∀ z : ℤ, 1 / ((C:ℝ) * m) < |α * m - z|)
    (m L : ℕ) (hm : 1 ≤ m) :
    ‖∑ n ∈ range L, phase (α * m * n)‖ ≤ (C:ℝ) * m := by
  let x := α * m
  let δ := 1 / ((C:ℝ) * m)
  have hd : 0 < δ := by unfold δ; positivity
  have h₁ : δ < Int.fract x := by
    rw [← abs_of_nonneg (Int.fract_nonneg x)]
    exact
      (show δ < |x - ⌊x⌋| from hsep m hm ⌊x⌋)
  have h₂ : Int.fract x ≤ 1 - δ := by
    have e := hsep m hm (⌊x⌋ + 1)
    rw [Int.cast_add, Int.cast_one, ← sub_sub, ← Int.fract,
      abs_of_neg (sub_neg.mpr (Int.fract_lt_one _))] at e
    change δ < -(Int.fract x - 1) at e
    linarith
  have hf : phase (Int.fract x) = phase x := by simpa using phase_fract 1 x
  have hb := chord hd (by rw [abs_of_nonneg (Int.fract_nonneg x)]; exact h₁.le : δ ≤ |Int.fract x|)
    (by rwa [abs_of_nonneg (Int.fract_nonneg x)])
  rw [hf] at hb
  have he (n : ℕ) : phase (α * m * n) = phase x ^ n := by
    induction n with
    | zero => simp [phase]
    | succ n ih => rw [Nat.cast_succ, mul_add, mul_one, phase_add, ih, pow_succ]
  simp_rw [he]
  have hbound : ‖∑ n ∈ range L, phase x ^ n‖ * (4 * δ) ≤ 2 := by
    apply (mul_le_mul_of_nonneg_left hb (norm_nonneg _)).trans
    rw [← norm_mul, geom_sum_mul]
    simpa [norm_pow, norm_phase, one_add_one_eq_two] using norm_sub_le (phase x ^ L) 1
  apply le_of_mul_le_mul_right _ hd
  rw [show (C:ℝ) * m * δ = 1 by unfold δ; field_simp]
  linarith

end NormalityChecker.Phase101
