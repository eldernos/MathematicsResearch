module

public import NormalityChecker.Phase104BracketReference
public import NormalityChecker.Phase104BracketRates

/-! A single optimizer with a lower tail estimate and the actual flag cost. -/
@[expose] public section
noncomputable section
open Real NormalityChecker.Phase103 NormalityChecker.Phase94Fourier
namespace NormalityChecker.Phase104

theorem optimizer_with_tail :
    ∃ p : ℝ, 5/16 ≤ p ∧ p ≤ 1/3 ∧
      bernoulliKL (p+1/2) p = bernoulliRateI (1/2) ∧
      ∀ n : ℕ, 100 ≤ n →
        exp (-(((n:ℝ)+2)*bernoulliRateI (1/2)) - 10) ≤
          ((n:ℝ)+2)^6 * binMass n (forcing n p) p ∧
        ∃ θ : ℝ, represents (n+2) p θ ∧
          weightedFlags n 5 (forcing n p) 25 p θ * ((n:ℝ)+2)^18 ≤
            10 * binMass n (forcing n p) p := by
  obtain ⟨p,t,hl,hu,ht,ht',_,hs,hq,hi,_⟩ := optimal_tilt
  have hp : 0 < p := by linarith
  have hp' : p < 1 := by linarith
  let z := 1+p*(exp t-1)
  have hz : 1 ≤ z := le_add_of_nonneg_right (mul_nonneg hp.le (sub_nonneg.mpr (one_le_exp ht)))
  have hz' : 0 < z := zero_lt_one.trans_le hz
  have h₁ : (p+1/2)/p = exp t/z := by
    rw [div_eq_div_iff hp.ne' hz'.ne']
    exact hq.symm.trans (mul_comm _ _)
  have h₂ : (1-(p+1/2))/(1-p) = 1/z := by
    rw [div_eq_div_iff (by linarith : 1-p ≠ 0) hz'.ne']
    unfold z
    linarith
  refine ⟨p,hl,hu,?_,?_⟩
  · rw [bernoulliKL, h₁, h₂, log_div (exp_pos _).ne' hz'.ne', log_exp,
      log_div one_ne_zero hz'.ne', log_one, hi]
    unfold z
    ring
  intro n hn
  constructor
  · have hh : (forcing n p : ℝ) ≤ ((n:ℝ)+2)*(p+1/2)+1 := by
      unfold forcing
      push_cast
      gcongr
      exact Nat.floor_le (by positivity)
    apply le_of_mul_le_mul_left _ (exp_pos (t * forcing n p))
    rw [← exp_add, mul_left_comm]
    refine le_trans (b := z ^ n) ?_ ?_
    · rw [← Real.exp_log (pow_pos hz' n), Real.log_pow, Real.exp_le_exp, hi]
      change t * _ + (-(_ * (t * (p+1/2) - log z)) - 10) ≤ _
      have hzt : log z ≤ t := by
        rw [Real.log_le_iff_le_exp hz']
        unfold z
        nlinarith [mul_le_of_le_one_left (sub_nonneg.mpr (one_le_exp ht)) hp'.le]
      linarith only [mul_le_mul_of_nonneg_left hh ht, ht', hzt]
    · rw [← mul_assoc]
      exact forcing_lower n p t hn hl hu ht ht' hq
  obtain ⟨θ,hθ⟩ := exists_grid_translation (N := n+2) (by omega) hp hp'
  have htθ : 0 ≤ θ := le_trans (by positivity) hθ.1.le
  refine ⟨θ,hθ,?_⟩
  rw [weightedFlags, leafProducts_eq_flagMass _ _ _ _ _ (by decide) hp'.le htθ]
  exact relative_flag n p θ t hn hl hu htθ ht ht' hs hq

end NormalityChecker.Phase104
end
