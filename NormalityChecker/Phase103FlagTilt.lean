module

public import NormalityChecker.Phase94FourierLower
import Mathlib.Analysis.Complex.ExponentialBounds

/-! The supporting Bernoulli tilt at tolerance one half (GF-729, Lower).
The two saddle point equations give a global certificate by the logarithm
tangent inequality, so we need no differentiability of the rate function. -/

noncomputable section
namespace NormalityChecker.Phase103
open Phase94Fourier

private lemma log_tangent {x y : ℝ} (hx : 0 < x) (hy : 0 < y) :
    y * (Real.log x - Real.log y) ≤ x - y := by
  rw [← Real.log_div hx.ne' hy.ne']
  refine (mul_le_mul_of_nonneg_left (Real.log_le_sub_one_of_pos (div_pos hx hy)) hy.le).trans ?_
  rw [mul_sub, mul_div_cancel₀ _ hy.ne', mul_one]

private def odds (p : ℝ) : ℝ :=
  (p + 1/2) * (1 - p) / (p * (1 - (p + 1/2)))

private lemma odds_bounds {p : ℝ} (hl : 5/16 ≤ p) (hr : p ≤ 1/3) :
    1 < odds p ∧ odds p ≤ 10 := by
  have hd : 0 < p * (1 - (p + 1/2)) := mul_pos (by linarith) (by linarith)
  rw [odds, lt_div_iff₀ hd, div_le_iff₀ hd]
  constructor
  · nlinarith
  · nlinarith [mul_nonneg (sub_nonneg.mpr hr) (show 0 ≤ p - 1/6 by linarith)]

private lemma log_eight : Real.log 8 = 3 * Real.log 2 := by
  rw [show (8 : ℝ) = 2 ^ 3 by norm_num, Real.log_pow]
  norm_num

private lemma stationary :
    ∃ p ∈ Set.Icc (5/16 : ℝ) (1/3),
      odds p - 1 = Real.log (odds p) * (1 + p * (odds p - 1)) := by
  let f := fun p => Real.log (odds p) * (1 + p * (odds p - 1)) - (odds p - 1)
  have hc : ContinuousOn odds (Set.Icc (5/16 : ℝ) (1/3)) := by
    unfold odds
    refine ContinuousOn.div (by fun_prop) (by fun_prop) ?_
    rintro p ⟨hl, hr⟩
    exact (mul_pos (by linarith : 0 < p) (by linarith : 0 < 1 - (p + 1/2))).ne'
  have hlog := hc.log (fun p hp => (zero_lt_one.trans (odds_bounds hp.1 hp.2).1).ne')
  have hf : ContinuousOn f (Set.Icc (5/16 : ℝ) (1/3)) := by
    unfold f
    fun_prop
  have hl : f (5/16) ≤ 0 := by
    have h := log_tangent (by norm_num : (0 : ℝ) < 143/15) (by norm_num : (0 : ℝ) < 8)
    rw [log_eight] at h
    norm_num [f, odds]
    linarith [Real.log_two_lt_d9]
  have hr : 0 ≤ f (1/3) := by
    have h := log_tangent (by norm_num : (0 : ℝ) < 8) (by norm_num : (0 : ℝ) < 10)
    rw [log_eight] at h
    norm_num [f, odds]
    linarith [Real.log_two_gt_d9]
  obtain ⟨p, hp, he⟩ := intermediate_value_Icc (by norm_num : (5/16 : ℝ) ≤ 1/3) hf
    (show (0 : ℝ) ∈ Set.Icc _ _ from ⟨hl, hr⟩)
  exact ⟨p, hp, (sub_eq_zero.mp he).symm⟩

/-- Apply the tangent bound to both atoms of the tilted Bernoulli law. -/
private lemma gibbs {v q : ℝ} (hv : 0 < v) (hv' : v < 1) (hq : 0 < q) (hq' : q < 1)
    (t : ℝ) :
    t * q - Real.log (1 + v * (Real.exp t - 1)) ≤ bernoulliKL q v := by
  let z := 1 + v * (Real.exp t - 1)
  have hvc := sub_pos.mpr hv'
  have hqc := sub_pos.mpr hq'
  have hz : 0 < z := by
    unfold z
    linarith [mul_pos hv (Real.exp_pos t)]
  have hsum := add_le_add
    (log_tangent (div_pos (mul_pos hv (Real.exp_pos t)) hz) hq)
    (log_tangent (div_pos hvc hz) hqc)
  have hnorm : v * Real.exp t / z - q + ((1 - v) / z - (1 - q)) = 0 := by
    field_simp
    unfold z
    ring
  rw [hnorm, Real.log_div (mul_pos hv (Real.exp_pos t)).ne' hz.ne',
    Real.log_mul hv.ne' (Real.exp_pos t).ne', Real.log_exp,
    Real.log_div hvc.ne' hz.ne'] at hsum
  change t * q - Real.log z ≤ _
  rw [bernoulliKL, Real.log_div hq.ne' hv.ne', Real.log_div hqc.ne' hvc.ne']
  linarith

private lemma support {p t : ℝ} (hp : 0 ≤ p) (ht : 0 ≤ t)
    (he : Real.exp t - 1 = t * (1 + p * (Real.exp t - 1))) {v : ℝ} (hv : 0 ≤ v) :
    t * (p + 1/2) - Real.log (1 + p * (Real.exp t - 1)) ≤
      t * (v + 1/2) - Real.log (1 + v * (Real.exp t - 1)) := by
  have hd := sub_nonneg.mpr (Real.one_le_exp_iff.mpr ht)
  have hz : 0 < 1 + p * (Real.exp t - 1) := by positivity
  have h := log_tangent (by positivity : 0 < 1 + v * (Real.exp t - 1)) hz
  apply (mul_le_mul_iff_right₀ hz).mp
  linear_combination h + (v - p) * he

private lemma rate_at_tilt {p t : ℝ} (hp : 0 < p) (hp' : p < 1 - 1/2)
    (ht : 0 ≤ t) (ht' : t = Real.log (odds p))
    (he : Real.exp t - 1 = t * (1 + p * (Real.exp t - 1))) :
    bernoulliRateI (1/2) = t * (p + 1/2) - Real.log (1 + p * (Real.exp t - 1)) := by
  apply le_antisymm
  · refine (bernoulliRateI_le_bernoulliKL (by norm_num) (by norm_num) hp hp').trans ?_
    subst t
    have hm := (bernoulli_tilt_mean_eq_exp_neg_kl hp
      (by linarith : p < p + 1/2) (by linarith)).2.2.2.2
    let t := Real.log (odds p)
    have hfactor : Real.exp (-t * (p + 1/2)) * (1 + p * (Real.exp t - 1)) =
        Real.exp (-bernoulliKL (p + 1/2) p) := by
      rw [← hm]
      change _ = Real.exp (-t * (p + 1/2)) + Real.exp (-t * (p + 1/2)) * (Real.exp t - 1) * p
      ring
    have hd : 0 ≤ Real.exp t - 1 := sub_nonneg.mpr (Real.one_le_exp_iff.mpr ht)
    have hz : 0 < 1 + p * (Real.exp t - 1) := by positivity
    have hlog := congrArg Real.log hfactor
    rw [Real.log_mul (Real.exp_pos _).ne' hz.ne', Real.log_exp, Real.log_exp] at hlog
    unfold t at hlog
    linarith
  · unfold bernoulliRateI
    refine le_csInf ⟨_, p, hp, hp', rfl⟩ ?_
    rintro _ ⟨v, hv, hv', rfl⟩
    exact (support hp.le ht he hv.le).trans (gibbs hv (by linarith) (by linarith) (by linarith) t)

/-- A single tilt attains the half-deviation rate and supports every Bernoulli
parameter in the closed unit interval. -/
public theorem optimal_tilt :
    ∃ p t : ℝ, 5/16 ≤ p ∧ p ≤ 1/3 ∧ 0 ≤ t ∧ t ≤ 7/3 ∧ Real.exp t ≤ 10 ∧
      Real.exp t - 1 = t * (1 + p * (Real.exp t - 1)) ∧
      p * Real.exp t = (p + 1/2) * (1 + p * (Real.exp t - 1)) ∧
      bernoulliRateI (1/2) = t * (p + 1/2) - Real.log (1 + p * (Real.exp t - 1)) ∧
      ∀ v : ℝ, 0 ≤ v → v ≤ 1 →
        bernoulliRateI (1/2) ≤ t * (v + 1/2) - Real.log (1 + v * (Real.exp t - 1)) := by
  obtain ⟨p, ⟨hl, hr⟩, hs⟩ := stationary
  obtain ⟨ho, ho'⟩ := odds_bounds hl hr
  have hp : 0 < p := by linarith
  let t := Real.log (odds p)
  have ht : 0 ≤ t := Real.log_nonneg ho.le
  have ht' : t ≤ 7/3 := by
    have h := log_tangent (zero_lt_one.trans ho) (by norm_num : (0 : ℝ) < 8)
    rw [log_eight] at h
    unfold t
    linarith [Real.log_two_lt_d9]
  have hexp : Real.exp t = odds p := Real.exp_log (zero_lt_one.trans ho)
  have he : Real.exp t - 1 = t * (1 + p * (Real.exp t - 1)) := by
    rw [hexp]
    exact hs
  have hi := rate_at_tilt hp (by linarith) ht rfl he
  refine ⟨p, t, hl, hr, ht, ht', hexp.le.trans ho', he, ?_, hi, ?_⟩
  · have hd : 0 < p * (1 - (p + 1/2)) := mul_pos hp (by linarith)
    have hb := (eq_div_iff hd.ne').mp hexp
    linarith
  · intro v hv _
    exact hi.le.trans (support hp.le ht he hv)

end NormalityChecker.Phase103
end
