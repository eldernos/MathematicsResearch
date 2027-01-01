module

public import NormalityChecker.Phase103FlagMGF

/-! Uniform center grids for a translated arc and the exact exponential cost of a flag. -/
@[expose] public section
noncomputable section
open Finset Real
open scoped Classical
namespace NormalityChecker.Phase103

theorem cut_consistent {p θ : ℝ} (hp : p ≤ 1) (hθ : 0 ≤ θ) (l : ℕ) :
    cut p θ l ≤ 2^l ∧ cut p θ (l+1) ≤ 2 * cut p θ l ∧
    2 * cut p θ l ≤ cut p θ (l+1) + 1 := by
  let z := (p-θ)*(2:ℝ)^l
  have eq : (p-θ)*(2:ℝ)^(l+1) = 2*z := by unfold z; ring
  unfold cut
  rw [eq]
  refine ⟨Nat.ceil_le.mpr ?_, Nat.ceil_le.mpr ?_, ?_⟩
  · push_cast
    exact mul_le_of_le_one_left (by positivity) (by linarith)
  · push_cast
    exact mul_le_mul_of_nonneg_left (Nat.le_ceil z) (by norm_num)
  · change 2*⌈z⌉₊ ≤ ⌈2*z⌉₊+1
    rcases le_or_gt z 0 with hz|hz
    · rw [Nat.ceil_eq_zero.mpr hz]; omega
    have hx : ((2*⌈z⌉₊ : ℕ) : ℝ) < ↑⌈2*z⌉₊ + 2 := by
      push_cast
      linarith [Nat.ceil_lt_add_one hz.le, Nat.le_ceil (2*z)]
    have : 2*⌈z⌉₊ < ⌈2*z⌉₊+2 := by exact_mod_cast hx
    omega

theorem cut_upper {p θ : ℝ} (hp : 0 ≤ p) (hθ : 0 ≤ θ) (l : ℕ) :
    (cut p θ l : ℝ) ≤ p * 2^l + 1 := by
  have h : cut p θ l ≤ ⌈p * (2:ℝ)^l⌉₊ := Nat.ceil_mono (by
    gcongr; linarith)
  exact (Nat.cast_le.mpr h).trans (Nat.ceil_lt_add_one (by positivity)).le

theorem level_cost (n l h D : ℕ) (p θ t : ℝ) (hp : 0 ≤ p) (hθ : 0 ≤ θ)
    (ht : 0 ≤ t)
    (hc : 3 * (exp t-1) + 4 * (exp 1-1) * exp t ≤
      D * (1 + p * (exp t-1))) :
    levelMass n l (cut p θ l) h D * ((n:ℝ)+2)^D * exp (t*h) ≤
      (1+p*(exp t-1))^n := by
  let Z := 1+p*(exp t-1)
  have hz : 0 ≤ Z := add_nonneg zero_le_one (mul_nonneg hp (sub_nonneg.mpr (one_le_exp ht)))
  have hr : 0 ≤ radius l := by unfold radius; positivity
  have hc' := center_mgf l (cut p θ l) D p t ht (cut_upper hp hθ l) hc
  have hmgf := level_mgf n l (cut p θ l) h D t ht
  have hm : 0 ≤ radius l * ∑ i, score l (cut p θ l) t i :=
    mul_nonneg hr (sum_nonneg fun _ _ => (exp_pos _).le)
  have h := hmgf.trans (pow_le_pow_left₀ hm hc' n)
  let X := (D:ℝ) * (((n:ℝ)+2) * radius l)
  have hpow : (1 + D * radius l)^n ≤ exp X := by
    refine (pow_le_pow_left₀ (by positivity) (show 1 + (D:ℝ) * radius l ≤ exp (D * radius l)
      by linarith [Real.add_one_le_exp ((D:ℝ)*radius l)]) n).trans ?_
    rw [← Real.exp_nat_mul, Real.exp_le_exp]
    unfold X
    nlinarith [mul_nonneg (Nat.cast_nonneg D : (0:ℝ) ≤ D) hr]
  rw [mul_pow] at h
  have hh := h.trans (mul_le_mul_of_nonneg_left hpow (pow_nonneg hz n))
  have e : threshold (n+2) D l = X + D * log ((n:ℝ)+2) := by
    unfold threshold X
    push_cast
    ring
  rw [e, Real.exp_add, Real.exp_add, Real.exp_nat_mul (log ((n:ℝ)+2)) D, Real.exp_log (by positivity)] at hh
  apply le_of_mul_le_mul_right _ (exp_pos X)
  convert hh using 1
  ring

theorem schedule_25 {t p : ℝ} (hp : 0 ≤ p) (ht : 0 ≤ t) (ht' : t ≤ 7/3)
    (hs : exp t-1 = t * (1 + p * (exp t-1)))
    (hq : p * exp t = (p+1/2)*(1+p*(exp t-1))) (hlo : 5/16 ≤ p) :
    3 * (exp t-1) + 4 * (exp 1-1) * exp t ≤
      ((25:ℕ):ℝ) * (1 + p * (exp t-1)) := by
  let Z := 1+p*(exp t-1)
  have hz : 0 ≤ Z := add_nonneg zero_le_one (mul_nonneg hp (sub_nonneg.mpr (one_le_exp ht)))
  have hx : exp t ≤ 13/5 * Z := by
    apply le_of_mul_le_mul_left _ (show 0 < p by linarith)
    rw [hq]
    change (p + 1/2) * Z ≤ _
    nlinarith [mul_le_mul_of_nonneg_right hlo hz]
  have he : exp 1 < 68/25 := by linarith [Real.exp_one_lt_d9]
  have hs' : exp t - 1 ≤ 7/3 * Z := hs.le.trans (mul_le_mul_of_nonneg_right ht' hz)
  norm_num
  change _ ≤ 25 * Z
  linarith [mul_lt_mul_of_pos_right he (exp_pos t)]

theorem schedule_100 {t v : ℝ} (hv : 0 ≤ v) (ht : 0 ≤ t) (ht' : exp t ≤ 10) :
    3 * (exp t-1) + 4 * (exp 1-1) * exp t ≤
      ((100:ℕ):ℝ) * (1 + v * (exp t-1)) := by
  have he : exp 1 < 68/25 := by linarith [Real.exp_one_lt_d9]
  norm_num
  linarith [mul_lt_mul_of_pos_right he (exp_pos t),
    mul_nonneg hv (sub_nonneg.mpr (one_le_exp ht))]

end NormalityChecker.Phase103
end
