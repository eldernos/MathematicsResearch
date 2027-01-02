module

public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
public import Mathlib.Analysis.SpecialFunctions.Integrals.Basic

/-! Normalization and leakage of the polynomial noise on one period.

The real part controls the mean near zero. Away from zero the geometric sum
is controlled by the length of the chord subtending one step.
-/

@[expose] public section
noncomputable section
open Finset MeasureTheory
namespace NormalityChecker.Phase104

/-- Length on a centred period. -/
def noiseLength : Measure ℝ := volume.restrict (Set.Ioc (-(1/2)) (1/2))

instance : IsProbabilityMeasure noiseLength where
  measure_univ := by
    rw [noiseLength, Measure.restrict_apply_univ, Real.volume_Ioc]
    norm_num

def noiseM (N : ℕ) : ℕ := N ^ 14

def noiseMean (M : ℕ) (u : ℝ) : ℂ :=
  (∑ j ∈ range M, Complex.exp (2 * Real.pi * Complex.I * j * u)) / M

def noiseG (N : ℕ) (u : ℝ) : ℝ := ‖noiseMean (noiseM N) u‖ ^ (2*N)

def noiseZ (N : ℕ) : ℝ := ∫ u, noiseG N u ∂noiseLength

def noiseDensity (N : ℕ) (u : ℝ) : ℝ := noiseG N u / noiseZ N

variable {M N : ℕ} {u : ℝ}

theorem noiseM_pos (hN : 102 ≤ N) : 0 < noiseM N :=
  pow_pos (by omega : 0 < N) _

theorem continuous_noiseMean (M : ℕ) : Continuous (noiseMean M) := by
  unfold noiseMean
  fun_prop

theorem continuous_noiseG (N : ℕ) : Continuous (noiseG N) :=
  (continuous_noiseMean _).norm.pow _

theorem integrable_noiseG (N : ℕ) : Integrable (noiseG N) noiseLength :=
  (continuous_noiseG N).integrableOn_Icc.mono_set Set.Ioc_subset_Icc_self

theorem noiseG_nonneg (N : ℕ) (u : ℝ) : 0 ≤ noiseG N u :=
  pow_nonneg (norm_nonneg _) _

/-- On the central interval every summand has real part at least one half. -/
theorem noiseMean_lower (hM : 0 < M) (hu : |u| ≤ 1 / (6 * (M:ℝ))) :
    1 / 2 ≤ ‖noiseMean M u‖ := by
  have hm : 0 < (M:ℝ) := by exact_mod_cast hM
  have term (j : ℕ) (hj : j ∈ range M) :
      1 / 2 ≤ (Complex.exp (2 * Real.pi * Complex.I * j * u)).re := by
    have hj' : (j:ℝ) ≤ M := by exact_mod_cast (mem_range.mp hj).le
    have ha : |2 * Real.pi * j * u| ≤ Real.pi / 3 := by
      rw [abs_mul, abs_of_nonneg (by positivity : 0 ≤ 2 * Real.pi * j)]
      calc
        _ ≤ 2 * Real.pi * M * (1 / (6 * (M:ℝ))) := by gcongr
        _ = _ := by field_simp; ring
    rw [show 2 * Real.pi * Complex.I * j * u = ↑(2 * Real.pi * j * u) * Complex.I by
          push_cast; ring, Complex.exp_ofReal_mul_I_re]
    simpa only [Real.cos_abs, Real.cos_pi_div_three] using
      Real.cos_le_cos_of_nonneg_of_le_pi (abs_nonneg _) (by linarith [Real.pi_pos]) ha
  rw [noiseMean, norm_div, Complex.norm_natCast, le_div_iff₀ hm]
  refine le_trans ?_ (Complex.re_le_norm _)
  rw [Complex.re_sum]
  refine le_trans ?_ (sum_le_sum term)
  rw [sum_const, card_range, nsmul_eq_mul, mul_comm]

theorem noiseG_lower (hN : 102 ≤ N) (hu : |u| ≤ 1 / (6 * (noiseM N : ℝ))) :
    ((1:ℝ)/2)^(2*N) ≤ noiseG N u :=
  pow_le_pow_left₀ (by norm_num) (noiseMean_lower (noiseM_pos hN) hu) _

/-- The central interval has length `1/(3M)`. -/
theorem noiseZ_lower (hN : 102 ≤ N) :
    1 / (3 * (noiseM N : ℝ)) * ((1:ℝ)/2)^(2*N) ≤ noiseZ N := by
  let r : ℝ := 1 / (6 * (noiseM N : ℝ))
  have hm : (1:ℝ) ≤ noiseM N := by exact_mod_cast noiseM_pos hN
  have hr : 0 ≤ r := by unfold r; positivity
  have hr' : r ≤ 1/2 := by
    unfold r
    exact one_div_le_one_div_of_le (by norm_num) (by linarith)
  have sub : Set.Ioc (-r) r ⊆ Set.Ioc (-(1/2)) (1/2) :=
    Set.Ioc_subset_Ioc (neg_le_neg hr') hr'
  have hi : IntegrableOn (noiseG N) (Set.Ioc (-(1/2)) (1/2)) volume := integrable_noiseG N
  calc
    _ = ∫ _ in Set.Ioc (-r) r, ((1:ℝ)/2)^(2*N) := by
      rw [setIntegral_const, Real.volume_real_Ioc_of_le (by linarith), smul_eq_mul]
      unfold r
      ring
    _ ≤ ∫ u in Set.Ioc (-r) r, noiseG N u := by
      apply setIntegral_mono_on (continuous_const.integrableOn_Icc.mono_set Set.Ioc_subset_Icc_self)
        (hi.mono_set sub) measurableSet_Ioc
      exact fun u hu => noiseG_lower hN (abs_le.mpr ⟨hu.1.le, hu.2⟩)
    _ ≤ noiseZ N := setIntegral_mono_set hi (Filter.Eventually.of_forall (noiseG_nonneg N))
      (Filter.Eventually.of_forall fun _ h => sub h)

theorem noiseZ_pos (hN : 102 ≤ N) : 0 < noiseZ N := by
  have hm := noiseM_pos hN
  exact lt_of_lt_of_le (by positivity) (noiseZ_lower hN)

theorem continuous_noiseDensity (N : ℕ) : Continuous (noiseDensity N) :=
  (continuous_noiseG N).div_const _

theorem integrable_noiseDensity (N : ℕ) : Integrable (noiseDensity N) noiseLength :=
  (integrable_noiseG N).div_const _

theorem noiseDensity_nonneg (N : ℕ) (u : ℝ) : 0 ≤ noiseDensity N u :=
  div_nonneg (noiseG_nonneg N u) (integral_nonneg (noiseG_nonneg N))

theorem integral_noiseDensity (hN : 102 ≤ N) :
    ∫ u, noiseDensity N u ∂noiseLength = 1 := by
  unfold noiseDensity
  rw [integral_div]
  exact div_self (noiseZ_pos hN).ne'

private lemma noise_chord (hu : |u| ≤ 1/2) :
    4 * |u| ≤ ‖Complex.exp (Complex.I * ↑(2 * Real.pi * u)) - 1‖ := by
  have h : |Real.pi * u| ≤ Real.pi / 2 := by
    rw [abs_mul, abs_of_pos Real.pi_pos]
    linarith [mul_le_mul_of_nonneg_left hu Real.pi_pos.le]
  have hs := Real.mul_abs_le_abs_sin h
  rw [abs_mul, abs_of_pos Real.pi_pos, ← mul_assoc, div_mul_cancel₀ _ Real.pi_ne_zero] at hs
  rw [Complex.norm_exp_I_mul_ofReal_sub_one, Real.norm_eq_abs,
    show 2 * Real.pi * u / 2 = Real.pi * u by ring, abs_mul, abs_of_pos (by norm_num : (0:ℝ) < 2)]
  linarith

/-- Geometric cancellation before taking the power. -/
theorem noiseMean_upper {δ : ℝ} (hM : 0 < M) (hδ : 0 < δ)
    (lo : δ ≤ |u|) (hi : |u| ≤ 1/2) :
    ‖noiseMean M u‖ ≤ 1 / (2 * (M:ℝ) * δ) := by
  have hm : 0 < (M:ℝ) := by exact_mod_cast hM
  let z := Complex.exp (Complex.I * ↑(2 * Real.pi * u))
  have hz : ‖z‖ = 1 := Complex.norm_exp_I_mul_ofReal _
  have he (j : ℕ) : Complex.exp (2 * Real.pi * Complex.I * j * u) = z ^ j := by
    unfold z
    rw [← Complex.exp_nat_mul]
    push_cast
    congr 1
    ring
  have hb : 4 * δ ≤ ‖z - 1‖ :=
    (mul_le_mul_of_nonneg_left lo (by norm_num : (0:ℝ) ≤ 4)).trans (noise_chord hi)
  have hs : ‖∑ j ∈ range M, z ^ j‖ * (4 * δ) ≤ 2 := by
    refine (mul_le_mul_of_nonneg_left hb (norm_nonneg _)).trans ?_
    rw [← norm_mul, geom_sum_mul]
    simpa [norm_pow, hz, one_add_one_eq_two] using norm_sub_le (z ^ M) 1
  rw [noiseMean, norm_div, Complex.norm_natCast]
  simp_rw [he]
  field_simp
  linarith

/-- At the leakage threshold, the mean gains a factor `N⁻²` over its
central lower bound. -/
theorem noiseG_tail (hN : 102 ≤ N) (lo : 1 / (N:ℝ)^12 ≤ |u|) (hi : |u| ≤ 1/2) :
    noiseG N u ≤ ((1:ℝ)/2)^(2*N) * (1 / (N:ℝ)^(4*N)) := by
  have hn : 0 < (N:ℝ) := by exact_mod_cast (show 0 < N by omega)
  have h := noiseMean_upper (noiseM_pos hN) (by positivity) lo hi
  rw [show 1 / (2 * (noiseM N : ℝ) * (1 / (N:ℝ)^12)) = 1/2 * (1 / (N:ℝ)^2) by
    unfold noiseM; push_cast; field_simp] at h
  refine (pow_le_pow_left₀ (norm_nonneg _) h (2*N)).trans_eq ?_
  rw [mul_pow, one_div ((N:ℝ)^2), inv_pow, ← pow_mul, show 2 * (2*N) = 4*N by omega,
    one_div ((N:ℝ)^(4*N))]

theorem noiseDensity_tail (hN : 102 ≤ N) (lo : 1 / (N:ℝ)^12 ≤ |u|) (hi : |u| ≤ 1/2) :
    noiseDensity N u ≤ 3 * (noiseM N : ℝ) * (1 / (N:ℝ)^(4*N)) := by
  have hm := noiseM_pos hN
  rw [noiseDensity, div_le_iff₀ (noiseZ_pos hN)]
  refine (noiseG_tail hN lo hi).trans ?_
  calc
    _ = 3 * (noiseM N : ℝ) * (1 / (N:ℝ)^(4*N)) *
        (1 / (3 * (noiseM N : ℝ)) * ((1:ℝ)/2)^(2*N)) := by field_simp
    _ ≤ _ := mul_le_mul_of_nonneg_left (noiseZ_lower hN) (by positivity)

/-- Any measurable leakage event outside the central window. -/
theorem noise_leakage_of_subset (hN : 102 ≤ N) {s : Set ℝ} (hs : MeasurableSet s)
    (hout : ∀ u ∈ s, 1 / (N:ℝ)^12 ≤ |u|) :
    ∫ u in s, noiseDensity N u ∂noiseLength ≤ 3 * (noiseM N : ℝ) * (1 / (N:ℝ)^(4*N)) := by
  let C := 3 * (noiseM N : ℝ) * (1 / (N:ℝ)^(4*N))
  let I := Set.Ioc (-(1/2:ℝ)) (1/2)
  have hc : IntegrableOn (fun _ => C) I volume :=
    continuous_const.integrableOn_Icc.mono_set Set.Ioc_subset_Icc_self
  have hd : IntegrableOn (noiseDensity N) I volume := integrable_noiseDensity N
  rw [noiseLength, Measure.restrict_restrict hs]
  calc
    _ ≤ ∫ _ in s ∩ I, C := by
      apply setIntegral_mono_on (hd.mono_set Set.inter_subset_right)
        (hc.mono_set Set.inter_subset_right) (hs.inter measurableSet_Ioc)
      exact fun u hu => noiseDensity_tail hN (hout u hu.1) (abs_le.mpr ⟨hu.2.1.le, hu.2.2⟩)
    _ ≤ ∫ _ in I, C := setIntegral_mono_set hc
      (Filter.Eventually.of_forall fun _ => show 0 ≤ C by unfold C; positivity)
      (Filter.Eventually.of_forall fun _ h => h.2)
    _ = C := by
      unfold I
      rw [setIntegral_const, Real.volume_real_Ioc_of_le (by norm_num), smul_eq_mul]
      norm_num

/-- Leakage for one shift, including both endpoints of the tail. -/
theorem noise_leakage (hN : 102 ≤ N) :
    ∫ u in {u : ℝ | 1 / (N:ℝ)^12 ≤ |u|}, noiseDensity N u ∂noiseLength ≤
      3 * (noiseM N : ℝ) * (1 / (N:ℝ)^(4*N)) :=
  noise_leakage_of_subset hN (measurableSet_le measurable_const continuous_abs.measurable)
    (fun _ hu => hu)

/-- The strict event complementary to the allowed shift bound. -/
theorem noise_leakage_strict (hN : 102 ≤ N) :
    ∫ u in {u : ℝ | 1 / (N:ℝ)^12 < |u|}, noiseDensity N u ∂noiseLength ≤
      3 * (noiseM N : ℝ) * (1 / (N:ℝ)^(4*N)) :=
  noise_leakage_of_subset hN (measurableSet_lt measurable_const continuous_abs.measurable)
    (fun _ hu => le_of_lt hu)

end NormalityChecker.Phase104
