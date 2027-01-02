module

public import NormalityChecker.Phase103FlagHat
public import NormalityChecker.Phase94FourierLower

/-! Convolution of a periodic triangular hat with a reflected trigonometric polynomial. -/

@[expose] public section
open NormalityChecker.Phase103 NormalityChecker.Phase94Fourier
namespace NormalityChecker.Phase104

private lemma continuous_hat (r : ℝ) : Continuous (hat r) := by
  have hd : Continuous (fun t : ℝ => |t - round t|) := by
    simp_rw [← UnitAddCircle.norm_eq]
    exact (AddCircle.continuous_mk' (1 : ℝ)).norm
  exact continuous_const.max (continuous_const.sub (hd.div_const r))

/-- Reflection gives the negative sign in the Fourier coefficient of the translated hat. -/
theorem hat_convolution_eq_trigPoly {K : ℕ} {c : ℤ → ℂ} {ψ : ℝ → ℝ}
    (hψ : ∀ u : ℝ, (ψ (-u) : ℂ) = trigPoly K c u) (l : ℕ) (y z : ℝ) :
    (∫ u in (-1/2 : ℝ)..1/2, (hat (radius l) (y + u - z) : ℂ) * ψ u) =
      trigPoly K (fun k => c k * ∫ t in (0 : ℝ)..1,
        (hat (radius l) (t - z) : ℂ) * phase (-(k : ℝ) * t)) y := by
  let F (t : ℝ) := (hat (radius l) (t - z) : ℂ) * trigPoly K c (y - t)
  have hF : Function.Periodic F 1 := by
    intro t
    have hp := trigPoly_add_int K c (y - t) (-1)
    simp only [Int.cast_neg, Int.cast_one] at hp
    unfold F
    rw [show t + 1 - z = t - z + 1 by ring, hat_periodic,
      show y - (t + 1) = y - t + -1 by ring, hp]
  calc
    _ = ∫ u in (-1/2 : ℝ)..1/2, F (y + u) := by
      refine intervalIntegral.integral_congr fun u _ => ?_
      simp only [F, ← hψ, sub_add_cancel_left, neg_neg]
    _ = ∫ t in (0 : ℝ)..1, F t := by
      rw [intervalIntegral.integral_comp_add_left]
      simpa only [show y + -1/2 + 1 = y + 1/2 by ring, zero_add] using
        hF.intervalIntegral_add_eq (y + -1/2) 0
    _ = _ := by
      simp only [F, trigPoly, Finset.mul_sum]
      rw [intervalIntegral.integral_finsetSum]
      · refine Finset.sum_congr rfl fun k _ => ?_
        rw [← intervalIntegral.integral_const_mul, ← intervalIntegral.integral_mul_const]
        refine intervalIntegral.integral_congr fun t _ => ?_
        rw [show (k : ℝ) * (y - t) = -(k : ℝ) * t + k * y by ring, phase_add]
        ring
      · intro k _
        apply Continuous.intervalIntegrable
        have hh := continuous_hat (radius l)
        unfold phase
        fun_prop

/-- A normalized polynomial preserves the mass of the hat, independently of its centre. -/
theorem hat_convolution_coeff_zero {c : ℤ → ℂ} (hc : c 0 = 1)
    {l : ℕ} (hl : 5 ≤ l) (z : ℝ) :
    (fun k : ℤ => c k * ∫ t in (0 : ℝ)..1,
      (hat (radius l) (t - z) : ℂ) * phase (-(k : ℝ) * t)) 0 = (radius l : ℂ) := by
  simp only [hc, Int.cast_zero, neg_zero, zero_mul, show phase 0 = 1 by simp [phase],
    mul_one, one_mul, intervalIntegral.integral_ofReal]
  rw [integral_hat (radius_pos l) (radius_le_half (by omega))]

end NormalityChecker.Phase104
