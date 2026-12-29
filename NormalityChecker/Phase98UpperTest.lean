module

public import NormalityChecker.Phase98UpperTaper
public import NormalityChecker.Phase98BinomialTensor

/-!
# Phase 98 Track A4: the single-base upper test

This module proves the structure `Phase95Order.UpperTaperTestHypothesis ε lam lam'`, with its
Phase 95 definition unchanged, from `0 < ε < 1` and `I(ε) < lam' < lam`.

The parameters and the leakage level come from `exists_upper_taper_params`, the one-coordinate
polynomial from `exists_real_trig_taper`, and the coefficients are the tensor coefficients
`tailTensorCoeffs r k c`. The cut fraction, the degree and the onset are fixed before the horizon.
The coefficients depend on the horizon, but not on the base or the point.

The last section shows that `ε < 1` cannot be dropped. For `1 ≤ ε` the real infimum
`bernoulliRateI ε` is `0` by convention, and the hypothesis is false whenever `lam' < 2 * lam`.
-/

@[expose] public section
set_option autoImplicit false

open Filter Finset MeasureTheory
open scoped Topology
open NormalityChecker NormalityChecker.Phase93Range NormalityChecker.Phase94Fourier
open NormalityChecker.Phase95Order

namespace NormalityChecker.Phase98Upper

/-! ## 1. Assembly -/

/-- The retained polynomial of the tensor coefficients is the Bernoulli success tail of the
one-coordinate polynomial, at every base. -/
theorem retainedUpperPoly_eq_bernoulliTailEval (s r K k b : ℕ) (c : ℤ → ℂ) (x : ℝ) :
    retainedUpperPoly s r K b (tailTensorCoeffs r k c) x =
      bernoulliTailEval (trigPoly K c) s r k b x :=
  retainedUpperPoly_tailTensorCoeffs_eq s r K k b c x

/-- **The upper test exists.** For `0 < ε < 1` and `I(ε) < lam' < lam` the Phase 95 structure
holds as originally defined. -/
theorem upperTaperTestHypothesis_of_lt {ε lam lam' : ℝ} (hε0 : 0 < ε) (hε1 : ε < 1)
    (hI : Phase94Fourier.bernoulliRateI ε < lam') (hll : lam' < lam) :
    Phase95Order.UpperTaperTestHypothesis ε lam lam' := by
  obtain ⟨p, τ, σ, δ, p_lo, p_hi, η, N₀, hp, hpε, _, hτ1, _, _, hδ, hδ1, hlo, hlop, hphi, hhiτ,
    hη, hη1, hparam⟩ := exists_upper_taper_params hε0 hε1 hI hll
  let d := min (p - p_lo) (p_hi - p)
  have hd : 0 < d := lt_min (sub_pos.mpr hlop) (sub_pos.mpr hphi)
  have hd1 : d ≤ p - p_lo := min_le_left _ _
  have hd2 : d ≤ p_hi - p := min_le_right _ _
  have hp1 : p < 1 := by linarith
  obtain ⟨K, c, hK, hreal, hleak, ⟨him, hmean1, hmean2⟩, hcoeff⟩ :=
    exists_real_trig_taper hp hp1 hη hd (by linarith) (by linarith)
  have hm0 : 0 < (c 0).re := by linarith
  have hm1 : (c 0).re < 1 := by linarith
  refine ⟨⟨δ, K, N₀, hδ, hδ1, hK, fun N hN => ?_⟩⟩
  obtain ⟨hs, hr, hsr, hk, hkr, hgap, hpay, hmode⟩ := hparam N hN
  refine ⟨hs, hr, tailTensorCoeffs (N - ⌊δ * (N : ℝ)⌋₊)
    ⌈τ * ((N - ⌊δ * (N : ℝ)⌋₊ : ℕ) : ℝ)⌉₊ c, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro b _ x
    rw [retainedUpperPoly_eq_bernoulliTailEval]
    exact (bernoulliTail_real_bounds hreal _ _ _ b x).1
  · intro b _ x
    rw [retainedUpperPoly_eq_bernoulliTailEval]
    exact (bernoulliTail_real_bounds hreal _ _ _ b x).2
  · exact (retainedUpperL1_tailTensorCoeffs_le hK (Nat.sub_le _ _) hcoeff).2
  · intro b _ x hpass
    rw [retainedUpperPoly_eq_bernoulliTailEval]
    exact (bernoulliTail_real_bounds_and_passing_leakage hreal hleak hp.le hp1.le hη.le hη1
      hsr hr hpass hgap).2.2.2.trans hpay
  · exact tailTensorCoeffs_zero_im him
  · rw [tailTensorCoeffs_zero_re him]
    exact binomTail_le_one hm0.le hm1.le
  · rw [tailTensorCoeffs_zero_re him]
    exact (hmode _ ⟨by linarith, by linarith⟩).trans
      (binomTail_ge_inv_succ_mul_exp_neg_kl hr hk hkr hm0 hm1)

/-- The form requested by the Phase 95 and Phase 96 two-sided laws. -/
theorem upperTaperTestHypothesis_rat (r q q' : ℚ) (hr0 : 0 < (r : ℝ)) (hr1 : (r : ℝ) < 1)
    (hIq' : Phase94Fourier.bernoulliRateI (r : ℝ) < (q' : ℝ)) (hq'q : (q' : ℝ) < (q : ℝ)) :
    Phase95Order.UpperTaperTestHypothesis (r : ℝ) (q : ℝ) (q' : ℝ) :=
  upperTaperTestHypothesis_of_lt hr0 hr1 hIq' hq'q

/-! ## 2. The condition `ε < 1` is necessary -/

/-- Lebesgue measure on `[0, 1)` has total mass one. -/
theorem isProbabilityMeasure_volume_Ico :
    IsProbabilityMeasure (volume.restrict (Set.Ico (0 : ℝ) 1)) :=
  ⟨by simp⟩

/-- Every nonzero integer frequency integrates to zero over `[0, 1)`. -/
theorem fourierCoeff_volume_Ico_eq_zero {h : ℤ} (hh : h ≠ 0) :
    Phase94Fourier.fourierCoeff (volume.restrict (Set.Ico (0 : ℝ) 1)) h = 0 := by
  have hint := integral_phase_int (-h)
  rw [ite_eq_right (neg_ne_zero.mpr hh), intervalIntegral.integral_of_le zero_le_one,
    ← integral_Ico_eq_integral_Ioc] at hint
  simpa [Phase94Fourier.fourierCoeff] using hint

/-- The index set of the infimum is empty once `1 ≤ ε`, and the real infimum of the empty set
is `0`. -/
theorem bernoulliRateI_eq_zero_of_one_le {ε : ℝ} (hε : 1 ≤ ε) : bernoulliRateI ε = 0 := by
  have hempty : {v : ℝ | ∃ p : ℝ, 0 < p ∧ p < 1 - ε ∧ v = bernoulliKL (p + ε) p} = ∅ :=
    Set.eq_empty_of_forall_notMem fun _ ⟨_, hp, hp1, _⟩ => by linarith
  rw [bernoulliRateI, hempty, Real.sInf_empty]

/-- **Negative control.** For `1 ≤ ε` every point passes, so the test would have to be uniformly
small, whereas its mean is the constant coefficient. The structure is then false for all
`lam' < 2 * lam`, including triples with `I(ε) = 0 < lam' < lam`. -/
theorem not_upperTaperTestHypothesis_of_one_le {ε lam lam' : ℝ} (hε : 1 ≤ ε)
    (hlam : lam' < 2 * lam) : ¬ Phase95Order.UpperTaperTestHypothesis ε lam lam' := by
  rintro ⟨δ, K, N₀, _, _, _, htest⟩
  obtain ⟨hs, _, α, _, _, _, hleak, _, _, hlow⟩ := htest (max N₀ 1) (le_max_left _ _)
  have hN : (0 : ℝ) < ((max N₀ 1 : ℕ) : ℝ) := by
    exact_mod_cast lt_of_lt_of_le one_pos (le_max_right N₀ 1)
  have := isProbabilityMeasure_volume_Ico
  have hmean := (norm_integral_retainedUpperPoly_sub_const_le
    (volume.restrict (Set.Ico (0 : ℝ) 1)) (Nat.lt_succ_self K) hs le_rfl α le_rfl
    (fun ξ _ hξ => by rw [fourierCoeff_volume_Ico_eq_zero hξ, norm_zero])).2
  rw [mul_zero] at hmean
  have heq := sub_eq_zero.mp (abs_nonpos_iff.mp hmean)
  have hupper := integral_mono (integrable_retainedUpperPoly
      (volume.restrict (Set.Ico (0 : ℝ) 1)) _ _ K (K + 1) α).re (integrable_const _)
    (fun x => hleak (K + 1) (Nat.lt_succ_self K) x ((starDiscrepancy_bounds _ _ _).2.trans hε))
  rw [integral_const, probReal_univ, one_smul] at hupper
  have hexp := Real.exp_le_exp.mp (hlow.trans (heq.symm.le.trans hupper))
  nlinarith

/-- The strict inequalities `I(ε) < lam' < lam` alone do not imply the upper test. -/
theorem rate_inequalities_alone_insufficient :
    bernoulliRateI 1 < 1 ∧ (1 : ℝ) < 3 / 2 ∧
      ¬ Phase95Order.UpperTaperTestHypothesis 1 (3 / 2) 1 := by
  refine ⟨?_, by norm_num, not_upperTaperTestHypothesis_of_one_le le_rfl (by norm_num)⟩
  rw [bernoulliRateI_eq_zero_of_one_le le_rfl]
  exact one_pos

end NormalityChecker.Phase98Upper
