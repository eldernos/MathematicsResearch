module

public import NormalityChecker.Phase103FlagHat
public import NormalityChecker.Phase94FourierLower
public import Mathlib.MeasureTheory.Integral.IntervalIntegral.IntegrationByParts

/-!
# Fourier mass of a periodic triangular hat

Integrating by parts on both slopes identifies the triangle with the normalized
autocorrelation of an interval. Finite Bessel then bounds the sum of coefficient
norms on any finite set of integer frequencies.
-/

@[expose] public section
noncomputable section
open Finset MeasureTheory intervalIntegral
open scoped ComplexConjugate

namespace NormalityChecker.Phase104
open Phase103 Phase94Fourier Phase93Range

private lemma integral_conjugate {f : ℝ → ℂ} (hf : Continuous f) (a b : ℝ) :
    (∫ x in a..b, conj (f x)) = conj (∫ x in a..b, f x) :=
  Complex.conjCLE.toContinuousLinearMap.intervalIntegral_comp_comm (hf.intervalIntegrable _ _)

/-- Integrate the two linear slopes against an arbitrary continuous function.
The primitive at the centre vanishes, leaving a difference of translated integrals. -/
private lemma triangle_integral {r : ℝ} (hr : 0 < r) {f : ℝ → ℂ} (hf : Continuous f) :
    (r : ℂ) * (∫ t in -r..r, (lineHat r t : ℂ) * f t) =
      ∫ x in (0 : ℝ)..r, ∫ t in x-r..x, f t := by
  let F (t : ℝ) := ∫ u in (0 : ℝ)..t, f u
  have hF (t : ℝ) : HasDerivAt F (f t) t :=
    integral_hasDerivAt_right (hf.intervalIntegrable _ _)
      (hf.stronglyMeasurableAtFilter _ _) hf.continuousAt
  have hc : Continuous F := continuous_iff_continuousAt.mpr fun t => (hF t).continuousAt
  have h0 : F 0 = 0 := by simp [F]
  have left : (∫ t in -r..(0 : ℝ), ((r + t : ℝ) : ℂ) * f t) =
      -(∫ t in -r..(0 : ℝ), F t) := by
    rw [intervalIntegral.integral_mul_deriv_eq_deriv_mul
      (u' := fun _ => ((1 : ℝ) : ℂ)) (v := F)
      (fun t _ => ((hasDerivAt_id' t).const_add r).ofReal_comp)
      (fun t _ => hF t) intervalIntegrable_const (hf.intervalIntegrable _ _)]
    simp [h0]
  have right : (∫ t in (0 : ℝ)..r, ((r - t : ℝ) : ℂ) * f t) =
      ∫ t in (0 : ℝ)..r, F t := by
    rw [intervalIntegral.integral_mul_deriv_eq_deriv_mul
      (u' := fun _ => ((-1 : ℝ) : ℂ)) (v := F)
      (fun t _ => ((hasDerivAt_id' t).const_sub r).ofReal_comp)
      (fun t _ => hF t) intervalIntegrable_const (hf.intervalIntegrable _ _)]
    simp [h0, intervalIntegral.integral_neg]
  have hi : Continuous fun t => (lineHat r t : ℂ) * f t :=
    (Complex.continuous_ofReal.comp (continuous_lineHat r)).mul hf
  have hmul (t : ℝ) (ht : |t| ≤ r) :
      (r : ℂ) * ((lineHat r t : ℂ) * f t) = ((r - |t| : ℝ) : ℂ) * f t := by
    rw [← mul_assoc, ← Complex.ofReal_mul, lineHat_of_abs_le hr ht,
      show r * (1 - |t| / r) = r - |t| by field_simp]
  have hdiff (x : ℝ) : (∫ t in x-r..x, f t) = F x - F (x-r) :=
    (integral_interval_sub_left (hf.intervalIntegrable _ _) (hf.intervalIntegrable _ _)).symm
  simp_rw [hdiff]
  rw [intervalIntegral.integral_sub (hc.intervalIntegrable _ _)
      ((show Continuous (fun x => F (x - r)) from
        hc.comp (continuous_id.sub continuous_const)).intervalIntegrable _ _),
    integral_comp_sub_right F, zero_sub, sub_self,
    ← integral_add_adjacent_intervals (hi.intervalIntegrable (-r) 0) (hi.intervalIntegrable _ r),
    mul_add, ← intervalIntegral.integral_const_mul, ← intervalIntegral.integral_const_mul,
    sub_eq_neg_add, ← left, ← right]
  congr 1
  · refine intervalIntegral.integral_congr fun t ht => ?_
    rw [Set.uIcc_of_le (by linarith)] at ht
    rw [hmul t (abs_le.mpr ⟨ht.1, ht.2.trans hr.le⟩), abs_of_nonpos ht.2, sub_neg_eq_add]
  · refine intervalIntegral.integral_congr fun t ht => ?_
    rw [Set.uIcc_of_le hr.le] at ht
    rw [hmul t (abs_le.mpr ⟨by linarith [ht.1], ht.2⟩), abs_of_nonneg ht.1]

private def wave (k : ℤ) (x : ℝ) : ℂ := phase (-(k : ℝ) * x)

private lemma continuous_wave (k : ℤ) : Continuous (wave k) := by
  unfold wave phase
  fun_prop

private lemma wave_periodic (k : ℤ) : Function.Periodic (wave k) 1 := by
  intro x
  unfold wave
  rw [← Int.cast_neg, ← phase_fract (-k) (x+1), Int.fract_add_one, phase_fract]

private lemma wave_sub (k : ℤ) (x t : ℝ) :
    wave k (x-t) = wave k x * conj (wave k t) := by
  unfold wave
  rw [phase_conj, ← phase_add, mul_sub, sub_eq_add_neg]

private def box (r : ℝ) (k : ℤ) := ∫ x in (0 : ℝ)..r, wave k x

private lemma triangle_wave {r : ℝ} (hr : 0 < r) (k : ℤ) :
    (r : ℂ) * (∫ t in -r..r, (lineHat r t : ℂ) * wave k t) =
      (↑(‖box r k‖ ^ 2) : ℂ) := by
  have inner (x : ℝ) : (∫ t in x-r..x, wave k t) = wave k x * conj (box r k) := by
    have h := integral_comp_sub_left (a := 0) (b := r) (wave k) x
    rw [sub_zero] at h
    rw [← h]
    simp_rw [wave_sub, intervalIntegral.integral_const_mul,
      integral_conjugate (continuous_wave k), box]
  rw [triangle_integral hr (continuous_wave k)]
  simp_rw [inner, intervalIntegral.integral_mul_const, box, Complex.mul_conj,
    Complex.normSq_eq_norm_sq]

private lemma hat_wave {r : ℝ} (hr : 0 < r) (hr2 : r ≤ 1/2) (z : ℝ) (k : ℤ) :
    ‖∫ t in (0 : ℝ)..1, (hat r (t-z) : ℂ) * wave k t‖ = ‖box r k‖ ^ 2 / r := by
  let g (t : ℝ) := (hat r t : ℂ) * wave k t
  have hp : Function.Periodic g 1 := by
    intro t
    simp only [g, hat_periodic r t, wave_periodic k t]
  have hs (t : ℝ) : (hat r (t-z) : ℂ) * wave k t = g (t-z) * wave k z := by
    have h : wave k (t-z) * wave k z = wave k t := by
      unfold wave
      rw [← phase_add]
      congr 1
      ring
    unfold g
    rw [mul_assoc, h]
  have shift := hp.intervalIntegral_add_eq (0-z) (-r)
  rw [show (0:ℝ)-z+1 = 1-z by ring, show -r+1 = 1-r by ring] at shift
  let f (t : ℝ) := (lineHat r t : ℂ) * wave k t
  have hf : Continuous f :=
    (Complex.continuous_ofReal.comp (continuous_lineHat r)).mul (continuous_wave k)
  have he : (∫ t in -r..1-r, g t) = ∫ t in -r..1-r, f t := by
    refine intervalIntegral.integral_congr fun t ht => ?_
    rw [Set.uIcc_of_le (by linarith)] at ht
    unfold g f
    rw [hat_eq_lineHat hr hr2 (abs_le.mpr ⟨by linarith [ht.1], ht.2⟩)]
  have hz : (∫ t in r..1-r, f t) = 0 := by
    rw [intervalIntegral.integral_congr (g := fun _ => (0 : ℂ))]
    · simp
    · intro t ht
      rw [Set.uIcc_of_le (by linarith)] at ht
      have ht' : r ≤ |t| := ht.1.trans (le_abs_self t)
      simp [f, lineHat_of_le hr ht']
  have hw : ‖wave k z‖ = 1 := norm_phase _
  simp_rw [hs]
  rw [intervalIntegral.integral_mul_const, integral_comp_sub_right g, shift, he,
    ← integral_add_adjacent_intervals (hf.intervalIntegrable (-r) r)
      (hf.intervalIntegrable r (1-r)), hz, add_zero, norm_mul, hw, mul_one, eq_div_iff hr.ne',
    mul_comm]
  have h := congrArg norm (triangle_wave hr k)
  rw [norm_mul, Complex.norm_real, Real.norm_eq_abs, abs_of_pos hr,
    Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (sq_nonneg _)] at h
  exact h

/-- For the Fourier projection `P` of the interval indicator, both the integral of
`P` on the interval and its squared norm over a period equal the coefficient energy.
Integrating `2 Re P - 1 ≤ ‖P‖²` on the interval gives the bound. -/
private lemma box_bessel {r : ℝ} (hr : 0 < r) (hr1 : r ≤ 1) (s : Finset ℤ) :
    ∑ k ∈ s, ‖box r k‖ ^ 2 ≤ r := by
  let P (x : ℝ) := ∑ k ∈ s, box r k * conj (wave k x)
  have hP : Continuous P := by
    unfold P
    exact continuous_finsetSum _ fun k _ =>
      continuous_const.mul (continuous_wave k).star
  have ortho (k : ℤ) (hk : k ∈ s) :
      (∫ x in (0 : ℝ)..1, P x * wave k x) = box r k := by
    have term (j : ℤ) (x : ℝ) :
        box r j * conj (wave j x) * wave k x =
          box r j * phase (((j - k : ℤ) : ℝ) * x) := by
      unfold wave
      rw [phase_conj, mul_assoc, ← phase_add, Int.cast_sub]
      congr 2
      ring
    simp_rw [P, sum_mul, term]
    rw [intervalIntegral.integral_finsetSum (fun j _ => Continuous.intervalIntegrable
      (by unfold phase; fun_prop) _ _)]
    simp_rw [intervalIntegral.integral_const_mul, integral_phase_int, sub_eq_zero]
    rw [sum_eq_single_of_mem k hk (fun j _ hj => by simp [hj])]
    simp
  let S := ∑ k ∈ s, ‖box r k‖ ^ 2
  have hmean : (∫ x in (0 : ℝ)..r, P x) = (S : ℂ) := by
    unfold P S
    rw [intervalIntegral.integral_finsetSum (fun k _ =>
      (show Continuous (fun x => box r k * conj (wave k x)) from
        continuous_const.mul (continuous_wave k).star).intervalIntegrable _ _),
      Complex.ofReal_sum]
    refine sum_congr rfl fun k _ => ?_
    rw [intervalIntegral.integral_const_mul, integral_conjugate (continuous_wave k),
      box, Complex.mul_conj, Complex.normSq_eq_norm_sq]
  have energy : (∫ x in (0 : ℝ)..1, ‖P x‖ ^ 2) = S := by
    have expand (x : ℝ) : (↑(‖P x‖ ^ 2) : ℂ) =
        ∑ k ∈ s, conj (box r k) * (P x * wave k x) := by
      rw [← Complex.normSq_eq_norm_sq, ← Complex.mul_conj]
      have he : conj (P x) = ∑ k ∈ s, conj (box r k) * wave k x := by
        simp [P, map_sum]
      rw [he, mul_sum]
      exact sum_congr rfl fun k _ => by ring
    apply Complex.ofReal_injective
    rw [← intervalIntegral.integral_ofReal]
    simp_rw [expand]
    rw [intervalIntegral.integral_finsetSum (fun k _ =>
      (show Continuous (fun x => conj (box r k) * (P x * wave k x)) from
        continuous_const.mul (hP.mul (continuous_wave k))).intervalIntegrable _ _)]
    unfold S
    rw [Complex.ofReal_sum]
    refine sum_congr rfl fun k hk => ?_
    rw [intervalIntegral.integral_const_mul, ortho k hk, mul_comm,
      Complex.mul_conj, Complex.normSq_eq_norm_sq]
  have hreal : (∫ x in (0 : ℝ)..r, (P x).re) = S := by
    have he : (∫ x in (0 : ℝ)..r, (P x).re) = (∫ x in (0 : ℝ)..r, P x).re :=
      Complex.reCLM.intervalIntegral_comp_comm (hP.intervalIntegrable _ _)
    rw [he, hmean, Complex.ofReal_re]
  have hn : Continuous (fun x => ‖P x‖ ^ 2) := hP.norm.pow 2
  have hu : (∫ x in (0 : ℝ)..r, ‖P x‖ ^ 2) ≤ S := by
    rw [← energy]
    exact integral_mono_interval le_rfl hr.le hr1
      (Filter.Eventually.of_forall fun x => sq_nonneg _) (hn.intervalIntegrable _ _)
  have hlin : Continuous (fun x => 2 * (P x).re) :=
    continuous_const.mul (Complex.continuous_re.comp hP)
  have hl : (∫ x in (0 : ℝ)..r, 2 * (P x).re - 1) ≤
      ∫ x in (0 : ℝ)..r, ‖P x‖ ^ 2 := by
    refine integral_mono_on hr.le ((hlin.sub continuous_const).intervalIntegrable _ _)
      (hn.intervalIntegrable _ _) fun x _ => ?_
    rw [Complex.sq_norm, Complex.normSq_apply]
    nlinarith [sq_nonneg ((P x).re - 1), sq_nonneg (P x).im]
  rw [intervalIntegral.integral_sub (hlin.intervalIntegrable _ _)
      intervalIntegrable_const, intervalIntegral.integral_const_mul, hreal,
    intervalIntegral.integral_const, sub_zero, smul_eq_mul, mul_one] at hl
  change S ≤ r
  linarith

/-- The Fourier mass bound holds for any positive radius up to half a period
and any finite set of integer frequencies. -/
theorem sum_norm_hat_fourier_le_one {r : ℝ} (hr : 0 < r) (hr2 : r ≤ 1/2)
    (z : ℝ) (s : Finset ℤ) :
    (∑ k ∈ s, ‖∫ t in (0 : ℝ)..1, (hat r (t-z) : ℂ) * phase (-(k : ℝ) * t)‖) ≤ 1 := by
  change (∑ k ∈ s, ‖∫ t in (0 : ℝ)..1, (hat r (t-z) : ℂ) * wave k t‖) ≤ 1
  simp_rw [hat_wave hr hr2 z, ← sum_div]
  exact (div_le_one hr).mpr (box_bessel hr (by linarith) s)

/-- Uniform bound for the symmetric Fourier cutoffs of every translated dyadic hat. -/
theorem hat_fourier_norm_le_one {l : ℕ} (hl : 5 ≤ l) (z : ℝ) (K : ℕ) :
    (∑ k ∈ symFreqs K, ‖∫ t in (0 : ℝ)..1,
      (hat (radius l) (t-z) : ℂ) * phase (-(k : ℝ) * t)‖) ≤ 1 :=
  sum_norm_hat_fourier_le_one (radius_pos l) (radius_le_half (by omega)) z (symFreqs K)

end NormalityChecker.Phase104
end
