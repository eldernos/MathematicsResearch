module

public import NormalityChecker.Phase103FlagCost
public import NormalityChecker.Phase103FlagPaths
public import NormalityChecker.Phase103FlagBinomial

/-! Flag costs include the exponential scale. The second inequality is
relative to the original integer-threshold binomial probability. -/

@[expose] public section
noncomputable section
open Finset Real
namespace NormalityChecker.Phase103

def forcing (n : ℕ) (p : ℝ) : ℕ := ⌊((n:ℝ)+2)*(p+1/2)⌋₊+1

def covering (n : ℕ) (v : ℝ) : ℕ := ⌈((n:ℝ)+2)*(v+1/2)-4⌉₊

lemma levels_cap (N a : ℕ) : terminal N - a ≤ 10*N := by
  apply le_trans (Nat.sub_le _ _)
  unfold terminal
  apply (Nat.clog_le_iff_le_pow (by decide : 1 < 2)).mpr
  rw [mul_comm 10, pow_mul]
  exact Nat.pow_le_pow_left Nat.lt_two_pow_self.le 10

theorem mass_cost (n a h D : ℕ) (p θ t : ℝ) (hp : 0 ≤ p) (hp1 : p ≤ 1)
    (hθ : 0 ≤ θ) (ht : 0 ≤ t)
    (hc : 3 * (exp t-1) + 4 * (exp 1-1) * exp t ≤
      D * (1 + p * (exp t-1))) :
    flagMass n a (terminal (n+2) - a) (cut p θ) h D * ((n:ℝ)+2)^D * exp (t*h) ≤
      10 * ((n:ℝ)+2) * (1+p*(exp t-1))^n := by
  let k := terminal (n+2) - a
  let Z := 1+p*(exp t-1)
  have hz : 0 ≤ Z := add_nonneg zero_le_one (mul_nonneg hp (sub_nonneg.mpr (one_le_exp ht)))
  have hf := flag_le_levels n a k h D (cut p θ) (cut_consistent hp1 hθ)
  refine (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right hf
    (by positivity : (0:ℝ) ≤ ((n:ℝ)+2)^D)) (exp_pos (t*h)).le).trans ?_
  rw [sum_mul]
  simp_rw [sum_mul]
  refine (sum_le_sum (s := range k) (fun j _ =>
    level_cost n (a+j) h D p θ t hp hθ ht hc)).trans ?_
  rw [sum_const, card_range, nsmul_eq_mul]
  exact mul_le_mul_of_nonneg_right (by exact_mod_cast levels_cap (n+2) a) (pow_nonneg hz n)

theorem relative_flag (n : ℕ) (p θ t : ℝ) (hn : 100 ≤ n)
    (hp : 5/16 ≤ p) (hp' : p ≤ 1/3) (hθ : 0 ≤ θ)
    (ht : 0 ≤ t) (ht' : t ≤ 7/3)
    (hs : exp t-1 = t * (1 + p * (exp t-1)))
    (hq : p * exp t = (p+1/2)*(1+p*(exp t-1))) :
    flagMass n 5 (terminal (n+2) - 5) (cut p θ) (forcing n p) 25 * ((n:ℝ)+2)^18 ≤
      10 * binMass n (forcing n p) p := by
  have hp0 : 0 ≤ p := by linarith
  have h := mass_cost n 5 (forcing n p) 25 p θ t hp0 (by linarith) hθ ht
    (schedule_25 hp0 ht ht' hs hq hp)
  have hh := h.trans (mul_le_mul_of_nonneg_left (forcing_lower n p t hn hp hp' ht ht' hq)
    (by positivity))
  apply le_of_mul_le_mul_right _ (show 0 < ((n:ℝ)+2)^7 * exp (t * forcing n p) by positivity)
  unfold forcing at *
  convert hh using 1 <;> ring

theorem exponential_flag (n a h D : ℕ) (v θ t I : ℝ)
    (hv : 0 ≤ v) (hv' : v ≤ 1) (hθ : 0 ≤ θ) (ht : 0 ≤ t)
    (hc : 3 * (exp t-1) + 4 * (exp 1-1) * exp t ≤ D * (1 + v * (exp t-1)))
    (hi : I ≤ t*(v+1/2) - log (1+v*(exp t-1)))
    (hh : ((n:ℝ)+2)*(v+1/2)-4 ≤ h) :
    flagMass n a (terminal (n+2) - a) (cut v θ) h D * ((n:ℝ)+2)^D ≤
      10 * ((n:ℝ)+2) * exp (4*t - ((n:ℝ)+2)*I) := by
  apply le_of_mul_le_mul_right _ (exp_pos (t*h))
  refine (mass_cost n a h D v θ t hv hv' hθ ht hc).trans ?_
  rw [mul_assoc (10*((n:ℝ)+2)), ← exp_add]
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  have hz : 1 ≤ 1+v*(exp t-1) := by
    linarith [mul_nonneg hv (sub_nonneg.mpr (one_le_exp ht))]
  rw [← exp_log (lt_of_lt_of_le zero_lt_one hz), ← Real.exp_nat_mul, exp_le_exp]
  linarith [Real.log_nonneg hz, mul_le_mul_of_nonneg_left hi (by positivity : 0 ≤ (n:ℝ)+2),
    mul_le_mul_of_nonneg_left hh ht]

end NormalityChecker.Phase103
end
