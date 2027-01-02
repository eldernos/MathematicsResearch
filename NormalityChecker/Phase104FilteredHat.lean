module

public import NormalityChecker.Phase104NoiseSpectrum
public import NormalityChecker.Phase104Noise
public import NormalityChecker.Phase104Convolution
public import NormalityChecker.Phase104HatNorm
public import NormalityChecker.Phase104BracketBudget

/-! Exact Fourier data for the noise-averaged factors of a stopped box. -/
@[expose] public section
noncomputable section
open Finset MeasureTheory NormalityChecker.Phase103 NormalityChecker.Phase94Fourier
namespace NormalityChecker.Phase104

def bandwidth (N : ℕ) := N * (noiseM N - 1)
def kernelCoeff (N : ℕ) := noiseCoeff (noiseM N) N (noiseZ N)

theorem kernelCoeff_bounds {N : ℕ} (hN : 102 ≤ N) :
    kernelCoeff N 0 = 1 ∧ ∀ k, ‖kernelCoeff N k‖ ≤ 1 := by
  apply noiseCoeff_unit _ _ (noiseZ_pos hN)
  rw [intervalIntegral.integral_of_le (by norm_num), neg_div]
  exact integral_noiseDensity hN

theorem reflected_noise (N : ℕ) (u : ℝ) :
    (noiseDensity N (-u) : ℂ) = trigPoly (bandwidth N) (kernelCoeff N) u := by
  have h : noiseMean (noiseM N) (-u) = star (noiseMean (noiseM N) u) := by
    unfold noiseMean
    simp only [star_div₀, star_sum, Complex.star_def, Complex.conj_natCast]
    congr 1
    refine sum_congr rfl fun j _ => ?_
    rw [← Complex.exp_conj]
    simp [map_ofNat]
  unfold noiseDensity noiseG
  rw [h, norm_star]
  exact noise_eq_trigPoly _ _ _ _

def filteredCoeff (N : ℕ) (θ : ℝ) (w : Site) (k : ℤ) : ℂ :=
  kernelCoeff N k * ∫ t in (0 : ℝ)..1,
    (hat (radius w.1) (t - gridCenter θ w.2) : ℂ) * phase (-(k : ℝ)*t)

theorem filteredCoeff_spec {N : ℕ} (hN : 102 ≤ N) (θ : ℝ) (w : Site) (hw : 5 ≤ w.1) :
    filteredCoeff N θ w 0 = (hatIntegral θ w.2 : ℂ) ∧
    ∑ k ∈ symFreqs (bandwidth N), ‖filteredCoeff N θ w k‖ ≤
      2 ^ w.1 * ‖filteredCoeff N θ w 0‖ := by
  obtain ⟨h0, hn⟩ := kernelCoeff_bounds hN
  have eq : filteredCoeff N θ w 0 = (radius w.1 : ℂ) :=
    hat_convolution_coeff_zero h0 hw _
  rw [eq, hatIntegral_eq (by omega), Complex.norm_real, Real.norm_eq_abs,
    abs_of_pos (radius_pos _), radius, mul_one_div_cancel (by positivity)]
  refine ⟨rfl, le_trans (sum_le_sum ?_) (hat_fourier_norm_le_one hw (gridCenter θ w.2) _)⟩
  intro k _
  rw [filteredCoeff, norm_mul]
  exact mul_le_of_le_one_left (norm_nonneg _) (hn k)

theorem filteredCoeff_value (N : ℕ) (θ y : ℝ) (w : Site) :
    ((∫ u, gridHat w.1 w.2 (y+u-θ) * noiseDensity N u ∂noiseLength : ℝ) : ℂ) =
      trigPoly (bandwidth N) (filteredCoeff N θ w) y := by
  have h := hat_convolution_eq_trigPoly (reflected_noise N) w.1 y (gridCenter θ w.2)
  rw [intervalIntegral.integral_of_le (by norm_num), neg_div] at h
  simp only [← Complex.ofReal_mul, integral_complex_ofReal] at h
  simp only [gridHat_translate]
  exact h

end NormalityChecker.Phase104
end
