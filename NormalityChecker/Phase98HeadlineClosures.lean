module

public import NormalityChecker.Phase98UpperTest
public import NormalityChecker.Phase96DescriptionCost

/-!
# Phase 98 Track B: two-sided laws without the upper-test hypothesis

`Phase98UpperTest` proves the hypothesis `htaper` of the Phase 95 trial-index law and of the
Phase 96 description-cost law. This module applies it.

1. The two laws under subexponential Fourier decay for every `A > 0`, with `htaper` removed.
2. The natural order `b_j = j + 1`: each first failing index equals the matching contiguous base
   range in `ℕ∞`, which gives the two-sided law for all four ranges.
3. Polynomial Fourier decay implies the subexponential hypothesis.
4. Lebesgue measure on `[0, 1)` has no nonzero integer Fourier coefficient, so its laws have
   neither a decay hypothesis nor a taper hypothesis.
5. Controls for the premises on the list and on the tolerance.

In every law the list or the machine is fixed before the full-measure set. The tolerance is then
arbitrary in `(0, 1)` but does not vary with `N`. The order law concerns prefixes of one fixed list
and does not assert a failing base in every late shell. No statement concerns a named constant.
-/

@[expose] public section
set_option autoImplicit false

open Filter Finset MeasureTheory
open scoped Topology
open NormalityChecker NormalityChecker.Phase93Range NormalityChecker.Phase94Fourier
open NormalityChecker.Phase95Order NormalityChecker.Phase96Cost NormalityChecker.Phase98Upper

namespace NormalityChecker.Phase98Headlines

/-! ## 1. The order-free and description-cost laws -/

/-- **Two-sided order-free trial-index law.** The probability measure `μ` has Fourier decay beating
`exp (-A √(log |h|))` for every `A > 0`. The list `L` is injective on `j ≥ 1`, has entries at least
`2` there, and is fixed before the set `Ω`. On `Ω`, all four first failing indices along `L` grow at
rate `I(ε)`, simultaneously for all `ε ∈ (0, 1)`. -/
theorem ae_subexponential_orderFree_twoSided_trialIndex_law_uncond (μ : Measure ℝ)
    [IsProbabilityMeasure μ]
    (hsubexp : ∀ A : ℝ, 0 < A → ∃ H_A : ℝ, 1 ≤ H_A ∧
      ∀ h : ℤ, H_A ≤ |(h : ℝ)| →
        ‖Phase94Fourier.fourierCoeff μ h‖ ≤ Real.exp (-A * Real.sqrt (Real.log |(h : ℝ)|)))
    (L : ℕ → ℕ)
    (hinj : ∀ i j : ℕ, 1 ≤ i → 1 ≤ j → L i = L j → i = j)
    (hL2 : ∀ j : ℕ, 1 ≤ j → 2 ≤ L j) :
    ∃ Ω : Set ℝ, MeasurableSet Ω ∧ μ Ω = 1 ∧
      ∀ x ∈ Ω,
        AbsoluteNormal x ∧
        ∀ ε ∈ Set.Ioo (0 : ℝ) 1,
          Tendsto (scaledLogRange (fun N => persistentExtremeTrialIndex L x N ε))
            atTop (𝓝 (bernoulliRateI ε : EReal)) ∧
          Tendsto (scaledLogRange (fun N => extremeTrialIndex L x N ε))
            atTop (𝓝 (bernoulliRateI ε : EReal)) ∧
          Tendsto (scaledLogRange (fun N => persistentStarTrialIndex L x N ε))
            atTop (𝓝 (bernoulliRateI ε : EReal)) ∧
          Tendsto (scaledLogRange (fun N => starTrialIndex L x N ε))
            atTop (𝓝 (bernoulliRateI ε : EReal)) :=
  ae_subexponential_orderFree_twoSided_trialIndex_law μ hsubexp upperTaperTestHypothesis_rat
    L hinj hL2

/-- **Two-sided plain and timed description-cost law.** `U` is any abstract `DescriptionMachine` with
a `LiteralBranch`; no Turing machine or running-time theorem is asserted. One set `Ω` serves every
`ε ∈ (0, 1)` and every clock `t` that eventually pays for the literal copy of the first failing
base in natural order. -/
theorem ae_subexponential_plain_and_timed_descCost_twoSided_law_uncond (μ : Measure ℝ)
    [IsProbabilityMeasure μ]
    (hsubexp : ∀ A : ℝ, 0 < A → ∃ H_A : ℝ, 1 ≤ H_A ∧
      ∀ h : ℤ, H_A ≤ |(h : ℝ)| →
        ‖Phase94Fourier.fourierCoeff μ h‖ ≤ Real.exp (-A * Real.sqrt (Real.log |(h : ℝ)|)))
    {U : DescriptionMachine} (lit : LiteralBranch U) :
    ∃ Ω : Set ℝ, MeasurableSet Ω ∧ μ Ω = 1 ∧
      ∀ x ∈ Ω,
        AbsoluteNormal x ∧
        ∀ ε ∈ Set.Ioo (0 : ℝ) 1,
          Tendsto (scaledDescCost (fun N => plainPersistentExtremeCost U x N ε))
            atTop (𝓝 (binaryRateA ε : EReal)) ∧
          Tendsto (scaledDescCost (fun N => plainExtremeCost U x N ε))
            atTop (𝓝 (binaryRateA ε : EReal)) ∧
          Tendsto (scaledDescCost (fun N => plainPersistentStarCost U x N ε))
            atTop (𝓝 (binaryRateA ε : EReal)) ∧
          Tendsto (scaledDescCost (fun N => plainStarCost U x N ε))
            atTop (𝓝 (binaryRateA ε : EReal)) ∧
          ∀ t : ℕ → ℕ,
            (∀ᶠ N : ℕ in atTop, ∀ F : ℕ,
              firstBadBase (fun M b => starDiscrepancy b x M) N ε = (F : ℕ∞) →
              lit.stepBound N F ≤ t N) →
            Tendsto (scaledDescCost (fun N => timedPersistentExtremeCost U t x N ε))
              atTop (𝓝 (binaryRateA ε : EReal)) ∧
            Tendsto (scaledDescCost (fun N => timedExtremeCost U t x N ε))
              atTop (𝓝 (binaryRateA ε : EReal)) ∧
            Tendsto (scaledDescCost (fun N => timedPersistentStarCost U t x N ε))
              atTop (𝓝 (binaryRateA ε : EReal)) ∧
            Tendsto (scaledDescCost (fun N => timedStarCost U t x N ε))
              atTop (𝓝 (binaryRateA ε : EReal)) :=
  ae_subexponential_plain_and_timed_descCost_twoSided_law μ hsubexp upperTaperTestHypothesis_rat lit

/-! ## 2. Natural order and the four contiguous base ranges -/

private lemma enat_add_one_sub_one (n : ℕ∞) : n + 1 - 1 = n := by
  cases n with
  | top => rfl
  | coe n => exact_mod_cast Nat.add_sub_cancel n 1

/-- The first failing index in the order `2, 3, 4, …` is the largest passing base, or `1` when base
`2` fails, or `⊤` when no base fails. -/
theorem baseRange_eq_trialIndex_naturalBaseList (D : ℕ → ℕ → ℝ) (N : ℕ) (ε : ℝ) :
    baseRange D N ε = trialIndex D naturalBaseList N ε := by
  rw [baseRange_eq_firstBadBase_sub_one, ← trialIndex_naturalBaseList_add_one, enat_add_one_sub_one]

/-- The persistent form, with failure at some length `M ≥ N`. -/
theorem persistentBaseRange_eq_persistentTrialIndex_naturalBaseList (D : ℕ → ℕ → ℝ) (N : ℕ)
    (ε : ℝ) : persistentBaseRange D N ε = persistentTrialIndex D naturalBaseList N ε := by
  rw [persistentBaseRange_eq_persistentFirstBadBase_sub_one,
    ← persistentTrialIndex_naturalBaseList_add_one, enat_add_one_sub_one]

/-- All four conversions, exact for every `x`, `N` and `ε`. -/
theorem four_baseRanges_eq_naturalOrder_trialIndices (x : ℝ) (N : ℕ) (ε : ℝ) :
    persistentExtremeBaseRange x N ε = persistentExtremeTrialIndex naturalBaseList x N ε ∧
    extremeBaseRange x N ε = extremeTrialIndex naturalBaseList x N ε ∧
    persistentStarBaseRange x N ε = persistentStarTrialIndex naturalBaseList x N ε ∧
    starBaseRange x N ε = starTrialIndex naturalBaseList x N ε :=
  ⟨persistentBaseRange_eq_persistentTrialIndex_naturalBaseList _ N ε,
    baseRange_eq_trialIndex_naturalBaseList _ N ε,
    persistentBaseRange_eq_persistentTrialIndex_naturalBaseList _ N ε,
    baseRange_eq_trialIndex_naturalBaseList _ N ε⟩

/-- The two extreme values of the conversion: `1` exactly when base `2` fails, and `⊤` exactly when
every base passes. -/
theorem naturalOrder_endpoints (D : ℕ → ℕ → ℝ) (N : ℕ) (ε : ℝ) :
    (baseRange D N ε = 1 ↔ ε < D N 2) ∧
    (trialIndex D naturalBaseList N ε = 1 ↔ ε < D N 2) ∧
    (baseRange D N ε = ⊤ ↔ ∀ b : ℕ, 2 ≤ b → D N b ≤ ε) ∧
    (trialIndex D naturalBaseList N ε = ⊤ ↔ ∀ b : ℕ, 2 ≤ b → D N b ≤ ε) := by
  have hone : baseRange D N ε = 1 ↔ ε < D N 2 := by
    have h := natCast_le_baseRange_iff (D := D) (N := N) (ε := ε) (show 1 ≤ 2 by norm_num)
    constructor
    · intro heq
      by_contra! hle
      have h2 : ((2 : ℕ) : ℕ∞) ≤ 1 := heq ▸ h.mpr fun b hb hb2 => by
        rwa [show b = 2 by omega]
      exact absurd (Nat.cast_le.mp (h2.trans_eq Nat.cast_one.symm) : 2 ≤ 1) (by norm_num)
    · intro hfail
      refine le_antisymm ?_ (one_le_baseRange D N ε)
      by_contra! hlt
      have h2 : ((2 : ℕ) : ℕ∞) ≤ baseRange D N ε := by
        have := Order.add_one_le_of_lt hlt
        rwa [one_add_one_eq_two] at this
      exact hfail.not_ge (h.mp h2 2 le_rfl le_rfl)
  have htop : baseRange D N ε = ⊤ ↔ ∀ b : ℕ, 2 ≤ b → D N b ≤ ε := by
    rw [← top_le_iff, le_baseRange_iff le_top]
    exact ⟨fun h b hb => h b hb le_top, fun h b hb _ => h b hb⟩
  exact ⟨hone, baseRange_eq_trialIndex_naturalBaseList D N ε ▸ hone, htop,
    baseRange_eq_trialIndex_naturalBaseList D N ε ▸ htop⟩

/-- **Two-sided law for the four contiguous base ranges.** Under the same decay hypothesis,
`N⁻¹ log R_x(N, ε) → I(ε)` on one set of full measure for each of the four ranges. -/
theorem ae_subexponential_naturalOrder_fourRanges_twoSided_law_uncond (μ : Measure ℝ)
    [IsProbabilityMeasure μ]
    (hsubexp : ∀ A : ℝ, 0 < A → ∃ H_A : ℝ, 1 ≤ H_A ∧
      ∀ h : ℤ, H_A ≤ |(h : ℝ)| →
        ‖Phase94Fourier.fourierCoeff μ h‖ ≤ Real.exp (-A * Real.sqrt (Real.log |(h : ℝ)|))) :
    ∃ Ω : Set ℝ, MeasurableSet Ω ∧ μ Ω = 1 ∧
      ∀ x ∈ Ω,
        AbsoluteNormal x ∧
        ∀ ε ∈ Set.Ioo (0 : ℝ) 1,
          Tendsto (scaledLogRange (fun N => persistentExtremeBaseRange x N ε))
            atTop (𝓝 (bernoulliRateI ε : EReal)) ∧
          Tendsto (scaledLogRange (fun N => extremeBaseRange x N ε))
            atTop (𝓝 (bernoulliRateI ε : EReal)) ∧
          Tendsto (scaledLogRange (fun N => persistentStarBaseRange x N ε))
            atTop (𝓝 (bernoulliRateI ε : EReal)) ∧
          Tendsto (scaledLogRange (fun N => starBaseRange x N ε))
            atTop (𝓝 (bernoulliRateI ε : EReal)) := by
  simp only [persistentBaseRange_eq_persistentTrialIndex_naturalBaseList,
    baseRange_eq_trialIndex_naturalBaseList]
  exact ae_subexponential_orderFree_twoSided_trialIndex_law_uncond μ hsubexp naturalBaseList
    (fun i j _ _ h => Nat.succ_injective h) (fun j hj => Nat.succ_le_succ hj)

/-! ## 3. Polynomial Fourier decay -/

/-- Polynomial decay beyond some frequency `H₀` beats `exp (-A √(log |h|))` for every `A > 0`. -/
theorem subexponential_fourier_of_eventual_poly_decay {μ : Measure ℝ} {H₀ C σ : ℝ} (hσ : 0 < σ)
    (hpoly : ∀ h : ℤ, H₀ ≤ |(h : ℝ)| → ‖Phase94Fourier.fourierCoeff μ h‖ ≤ C * |(h : ℝ)| ^ (-σ)) :
    ∀ A : ℝ, 0 < A → ∃ H_A : ℝ, 1 ≤ H_A ∧
      ∀ h : ℤ, H_A ≤ |(h : ℝ)| →
        ‖Phase94Fourier.fourierCoeff μ h‖ ≤ Real.exp (-A * Real.sqrt (Real.log |(h : ℝ)|)) := by
  intro A hA
  let M := max C 1
  have hM : 1 ≤ M := le_max_right _ _
  have hM0 : 0 < M := one_pos.trans_le hM
  have hlogM : 0 ≤ Real.log M := Real.log_nonneg hM
  let T := (A + Real.log M) / σ + 1
  have hT : 1 ≤ T := le_add_of_nonneg_left (by positivity)
  refine ⟨max H₀ (Real.exp (T ^ 2)), (Real.one_le_exp (sq_nonneg T)).trans (le_max_right _ _),
    fun h hh => ?_⟩
  have habs : Real.exp (T ^ 2) ≤ |(h : ℝ)| := (le_max_right _ _).trans hh
  have habs0 : 0 < |(h : ℝ)| := (Real.exp_pos _).trans_le habs
  have hlog : T ^ 2 ≤ Real.log |(h : ℝ)| := (Real.le_log_iff_exp_le habs0).mpr habs
  have hroot : T ≤ Real.sqrt (Real.log |(h : ℝ)|) := Real.le_sqrt_of_sq_le hlog
  have hsq := Real.sq_sqrt ((sq_nonneg T).trans hlog)
  set y := Real.sqrt (Real.log |(h : ℝ)|)
  have hy : 1 ≤ y := hT.trans hroot
  have hσT : σ * T = A + Real.log M + σ := by
    simp only [T]; field_simp
  have hkey : Real.log M + A * y ≤ σ * y ^ 2 := by
    have h1 : σ * T * y ≤ σ * y ^ 2 := by
      rw [sq, ← mul_assoc]
      exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hroot hσ.le) (by linarith)
    rw [hσT] at h1
    linarith [mul_le_mul_of_nonneg_left hy hlogM, mul_pos hσ (one_pos.trans_le hy)]
  calc
    ‖Phase94Fourier.fourierCoeff μ h‖ ≤ C * |(h : ℝ)| ^ (-σ) := hpoly h ((le_max_left _ _).trans hh)
    _ ≤ M * |(h : ℝ)| ^ (-σ) :=
      mul_le_mul_of_nonneg_right (le_max_left _ _) (Real.rpow_nonneg habs0.le _)
    _ = Real.exp (Real.log M + y ^ 2 * (-σ)) := by
      rw [Real.exp_add, Real.exp_log hM0, hsq, Real.rpow_def_of_pos habs0]
    _ ≤ Real.exp (-A * y) := Real.exp_le_exp.mpr (by linarith)

/-- Polynomial decay at every nonzero integer frequency implies the subexponential hypothesis. -/
theorem subexponential_fourier_of_poly_decay {μ : Measure ℝ}
    (hpoly : ∃ C σ : ℝ, 0 < σ ∧
      ∀ h : ℤ, h ≠ 0 → ‖Phase94Fourier.fourierCoeff μ h‖ ≤ C * |(h : ℝ)| ^ (-σ)) :
    ∀ A : ℝ, 0 < A → ∃ H_A : ℝ, 1 ≤ H_A ∧
      ∀ h : ℤ, H_A ≤ |(h : ℝ)| →
        ‖Phase94Fourier.fourierCoeff μ h‖ ≤ Real.exp (-A * Real.sqrt (Real.log |(h : ℝ)|)) := by
  obtain ⟨C, σ, hσ, hdecay⟩ := hpoly
  refine subexponential_fourier_of_eventual_poly_decay (H₀ := 1) (C := C) hσ fun h hh => ?_
  refine hdecay h ?_
  rintro rfl
  norm_num at hh

/-- **Polynomial-decay corollary.** Every probability measure with polynomial Fourier decay satisfies
the order-free law for each admissible list, the natural-order law, and the description-cost law for
each machine with a literal branch. -/
theorem ae_polyDecay_twoSided_laws (μ : Measure ℝ) [IsProbabilityMeasure μ]
    (hpoly : ∃ C σ : ℝ, 0 < σ ∧
      ∀ h : ℤ, h ≠ 0 → ‖Phase94Fourier.fourierCoeff μ h‖ ≤ C * |(h : ℝ)| ^ (-σ)) :
    (∀ L : ℕ → ℕ, (∀ i j : ℕ, 1 ≤ i → 1 ≤ j → L i = L j → i = j) →
      (∀ j : ℕ, 1 ≤ j → 2 ≤ L j) →
      ∃ Ω : Set ℝ, MeasurableSet Ω ∧ μ Ω = 1 ∧
        ∀ x ∈ Ω,
          AbsoluteNormal x ∧
          ∀ ε ∈ Set.Ioo (0 : ℝ) 1,
            Tendsto (scaledLogRange (fun N => persistentExtremeTrialIndex L x N ε))
              atTop (𝓝 (bernoulliRateI ε : EReal)) ∧
            Tendsto (scaledLogRange (fun N => extremeTrialIndex L x N ε))
              atTop (𝓝 (bernoulliRateI ε : EReal)) ∧
            Tendsto (scaledLogRange (fun N => persistentStarTrialIndex L x N ε))
              atTop (𝓝 (bernoulliRateI ε : EReal)) ∧
            Tendsto (scaledLogRange (fun N => starTrialIndex L x N ε))
              atTop (𝓝 (bernoulliRateI ε : EReal))) ∧
    (∃ Ω : Set ℝ, MeasurableSet Ω ∧ μ Ω = 1 ∧
        ∀ x ∈ Ω,
          AbsoluteNormal x ∧
          ∀ ε ∈ Set.Ioo (0 : ℝ) 1,
            Tendsto (scaledLogRange (fun N => persistentExtremeBaseRange x N ε))
              atTop (𝓝 (bernoulliRateI ε : EReal)) ∧
            Tendsto (scaledLogRange (fun N => extremeBaseRange x N ε))
              atTop (𝓝 (bernoulliRateI ε : EReal)) ∧
            Tendsto (scaledLogRange (fun N => persistentStarBaseRange x N ε))
              atTop (𝓝 (bernoulliRateI ε : EReal)) ∧
            Tendsto (scaledLogRange (fun N => starBaseRange x N ε))
              atTop (𝓝 (bernoulliRateI ε : EReal))) ∧
    (∀ {U : DescriptionMachine} (lit : LiteralBranch U),
      ∃ Ω : Set ℝ, MeasurableSet Ω ∧ μ Ω = 1 ∧
        ∀ x ∈ Ω,
          AbsoluteNormal x ∧
          ∀ ε ∈ Set.Ioo (0 : ℝ) 1,
            Tendsto (scaledDescCost (fun N => plainPersistentExtremeCost U x N ε))
              atTop (𝓝 (binaryRateA ε : EReal)) ∧
            Tendsto (scaledDescCost (fun N => plainExtremeCost U x N ε))
              atTop (𝓝 (binaryRateA ε : EReal)) ∧
            Tendsto (scaledDescCost (fun N => plainPersistentStarCost U x N ε))
              atTop (𝓝 (binaryRateA ε : EReal)) ∧
            Tendsto (scaledDescCost (fun N => plainStarCost U x N ε))
              atTop (𝓝 (binaryRateA ε : EReal)) ∧
            ∀ t : ℕ → ℕ,
              (∀ᶠ N : ℕ in atTop, ∀ F : ℕ,
                firstBadBase (fun M b => starDiscrepancy b x M) N ε = (F : ℕ∞) →
                lit.stepBound N F ≤ t N) →
              Tendsto (scaledDescCost (fun N => timedPersistentExtremeCost U t x N ε))
                atTop (𝓝 (binaryRateA ε : EReal)) ∧
              Tendsto (scaledDescCost (fun N => timedExtremeCost U t x N ε))
                atTop (𝓝 (binaryRateA ε : EReal)) ∧
              Tendsto (scaledDescCost (fun N => timedPersistentStarCost U t x N ε))
                atTop (𝓝 (binaryRateA ε : EReal)) ∧
              Tendsto (scaledDescCost (fun N => timedStarCost U t x N ε))
                atTop (𝓝 (binaryRateA ε : EReal))) := by
  have hsubexp := subexponential_fourier_of_poly_decay hpoly
  exact ⟨fun L hinj hL2 =>
      ae_subexponential_orderFree_twoSided_trialIndex_law_uncond μ hsubexp L hinj hL2,
    ae_subexponential_naturalOrder_fourRanges_twoSided_law_uncond μ hsubexp,
    fun lit => ae_subexponential_plain_and_timed_descCost_twoSided_law_uncond μ hsubexp lit⟩

/-! ## 4. Lebesgue measure on `[0, 1)` -/

/-- Lebesgue measure restricted to `[0, 1)` is a probability measure whose nonzero integer Fourier
coefficients vanish. -/
theorem lebesgue_unitInterval_fourier_zero :
    IsProbabilityMeasure (volume.restrict (Set.Ico (0 : ℝ) 1)) ∧
      ∀ h : ℤ, h ≠ 0 → Phase94Fourier.fourierCoeff (volume.restrict (Set.Ico (0 : ℝ) 1)) h = 0 :=
  ⟨isProbabilityMeasure_volume_Ico, fun _ hh => fourierCoeff_volume_Ico_eq_zero hh⟩

private lemma lebesgue_poly_decay : ∃ C σ : ℝ, 0 < σ ∧ ∀ h : ℤ, h ≠ 0 →
    ‖Phase94Fourier.fourierCoeff (volume.restrict (Set.Ico (0 : ℝ) 1)) h‖ ≤ C * |(h : ℝ)| ^ (-σ) :=
  ⟨0, 1, one_pos, fun h hh => by
    rw [lebesgue_unitInterval_fourier_zero.2 h hh, norm_zero, zero_mul]⟩

/-- **Lebesgue order-free law.** For each fixed injective list of bases at least `2`, almost every
`x ∈ [0, 1)` satisfies the two-sided law for all four trial indices. -/
theorem ae_lebesgue_orderFree_twoSided_law (L : ℕ → ℕ)
    (hinj : ∀ i j : ℕ, 1 ≤ i → 1 ≤ j → L i = L j → i = j)
    (hL2 : ∀ j : ℕ, 1 ≤ j → 2 ≤ L j) :
    ∃ Ω : Set ℝ, MeasurableSet Ω ∧ (volume.restrict (Set.Ico (0 : ℝ) 1)) Ω = 1 ∧
      ∀ x ∈ Ω,
        AbsoluteNormal x ∧
        ∀ ε ∈ Set.Ioo (0 : ℝ) 1,
          Tendsto (scaledLogRange (fun N => persistentExtremeTrialIndex L x N ε))
            atTop (𝓝 (bernoulliRateI ε : EReal)) ∧
          Tendsto (scaledLogRange (fun N => extremeTrialIndex L x N ε))
            atTop (𝓝 (bernoulliRateI ε : EReal)) ∧
          Tendsto (scaledLogRange (fun N => persistentStarTrialIndex L x N ε))
            atTop (𝓝 (bernoulliRateI ε : EReal)) ∧
          Tendsto (scaledLogRange (fun N => starTrialIndex L x N ε))
            atTop (𝓝 (bernoulliRateI ε : EReal)) :=
  have := isProbabilityMeasure_volume_Ico
  (ae_polyDecay_twoSided_laws _ lebesgue_poly_decay).1 L hinj hL2

/-- **Lebesgue natural-order law.** For almost every `x ∈ [0, 1)` and all `ε ∈ (0, 1)`, each of the
four contiguous base ranges satisfies `N⁻¹ log R_x(N, ε) → I(ε)`. There are no hypotheses. -/
theorem ae_lebesgue_naturalOrder_twoSided_law :
    ∃ Ω : Set ℝ, MeasurableSet Ω ∧ (volume.restrict (Set.Ico (0 : ℝ) 1)) Ω = 1 ∧
      ∀ x ∈ Ω,
        AbsoluteNormal x ∧
        ∀ ε ∈ Set.Ioo (0 : ℝ) 1,
          Tendsto (scaledLogRange (fun N => persistentExtremeBaseRange x N ε))
            atTop (𝓝 (bernoulliRateI ε : EReal)) ∧
          Tendsto (scaledLogRange (fun N => extremeBaseRange x N ε))
            atTop (𝓝 (bernoulliRateI ε : EReal)) ∧
          Tendsto (scaledLogRange (fun N => persistentStarBaseRange x N ε))
            atTop (𝓝 (bernoulliRateI ε : EReal)) ∧
          Tendsto (scaledLogRange (fun N => starBaseRange x N ε))
            atTop (𝓝 (bernoulliRateI ε : EReal)) :=
  have := isProbabilityMeasure_volume_Ico
  (ae_polyDecay_twoSided_laws _ lebesgue_poly_decay).2.1

/-- **Lebesgue description-cost law**, for each abstract machine with a literal branch. -/
theorem ae_lebesgue_descCost_twoSided_law {U : DescriptionMachine} (lit : LiteralBranch U) :
    ∃ Ω : Set ℝ, MeasurableSet Ω ∧ (volume.restrict (Set.Ico (0 : ℝ) 1)) Ω = 1 ∧
      ∀ x ∈ Ω,
        AbsoluteNormal x ∧
        ∀ ε ∈ Set.Ioo (0 : ℝ) 1,
          Tendsto (scaledDescCost (fun N => plainPersistentExtremeCost U x N ε))
            atTop (𝓝 (binaryRateA ε : EReal)) ∧
          Tendsto (scaledDescCost (fun N => plainExtremeCost U x N ε))
            atTop (𝓝 (binaryRateA ε : EReal)) ∧
          Tendsto (scaledDescCost (fun N => plainPersistentStarCost U x N ε))
            atTop (𝓝 (binaryRateA ε : EReal)) ∧
          Tendsto (scaledDescCost (fun N => plainStarCost U x N ε))
            atTop (𝓝 (binaryRateA ε : EReal)) ∧
          ∀ t : ℕ → ℕ,
            (∀ᶠ N : ℕ in atTop, ∀ F : ℕ,
              firstBadBase (fun M b => starDiscrepancy b x M) N ε = (F : ℕ∞) →
              lit.stepBound N F ≤ t N) →
            Tendsto (scaledDescCost (fun N => timedPersistentExtremeCost U t x N ε))
              atTop (𝓝 (binaryRateA ε : EReal)) ∧
            Tendsto (scaledDescCost (fun N => timedExtremeCost U t x N ε))
              atTop (𝓝 (binaryRateA ε : EReal)) ∧
            Tendsto (scaledDescCost (fun N => timedPersistentStarCost U t x N ε))
              atTop (𝓝 (binaryRateA ε : EReal)) ∧
            Tendsto (scaledDescCost (fun N => timedStarCost U t x N ε))
              atTop (𝓝 (binaryRateA ε : EReal)) :=
  have := isProbabilityMeasure_volume_Ico
  (ae_polyDecay_twoSided_laws _ lebesgue_poly_decay).2.2 lit

/-- The machine premises are inhabited. For the Lean function `referenceLiteralMachine`, whose only
programs are literal copies, every superlinear clock is adequate. This is not a theorem about a
universal machine or about Turing-machine running time. -/
theorem ae_lebesgue_referenceLiteralMachine_starCost_law :
    ∃ Ω : Set ℝ, MeasurableSet Ω ∧ (volume.restrict (Set.Ico (0 : ℝ) 1)) Ω = 1 ∧
      ∀ x ∈ Ω, ∀ ε ∈ Set.Ioo (0 : ℝ) 1,
        Tendsto (scaledDescCost (fun N => plainStarCost referenceLiteralMachine x N ε))
          atTop (𝓝 (binaryRateA ε : EReal)) ∧
        ∀ t : ℕ → ℕ, Tendsto (fun N : ℕ => (t N : ℝ) / (N : ℝ)) atTop atTop →
          Tendsto (scaledDescCost (fun N => timedStarCost referenceLiteralMachine t x N ε))
            atTop (𝓝 (binaryRateA ε : EReal)) := by
  have := isProbabilityMeasure_volume_Ico
  obtain ⟨Ω₁, hm₁, hp₁, h₁⟩ := ae_lebesgue_descCost_twoSided_law referenceLiteralBranch
  obtain ⟨Ω₂, hm₂, hp₂, h₂⟩ := ae_lebesgue_naturalOrder_twoSided_law
  refine ⟨Ω₁ ∩ Ω₂, hm₁.inter hm₂, ?_, fun x hx ε hε => ?_⟩
  · rw [← prob_compl_eq_zero_iff (hm₁.inter hm₂), Set.compl_inter]
    exact measure_union_null ((prob_compl_eq_zero_iff hm₁).mpr hp₁)
      ((prob_compl_eq_zero_iff hm₂).mpr hp₂)
  obtain ⟨_, _, _, hplain, htimed⟩ := (h₁ x hx.1).2 ε hε
  refine ⟨hplain, fun t ht => (htimed t ?_).2.2.2⟩
  have hstar := ((h₂ x hx.2).2 ε hε).2.2.2
  simp only [baseRange_eq_trialIndex_naturalBaseList] at hstar
  exact adequate_clock_of_superlinear referenceLiteralBranch 2
    (fun N b _ _ => by change bitLen b + 2 ≤ _; omega) x ε (bernoulliRateI ε)
    (bernoulliRateI_pos hε.1 hε.2) hstar.limsup_eq.le ht

/-! ## 5. Controls -/

private lemma scaledLogRange_of_eq_top {R : ℕ → ℕ∞} {N : ℕ} (h : R N = ⊤) :
    scaledLogRange R N = ⊤ := by
  rw [scaledLogRange, h]; rfl

private lemma scaledLogRange_of_eq_coe {R : ℕ → ℕ∞} {N n : ℕ} (h : R N = (n : ℕ∞)) :
    scaledLogRange R N = ((Real.log (n : ℝ) / (N : ℝ) : ℝ) : EReal) := by
  rw [scaledLogRange, h]

private lemma scaledLogRange_not_tendsto_of_eventually_top {R : ℕ → ℕ∞} (a : ℝ)
    (h : ∀ᶠ N in atTop, R N = ⊤) :
    ¬ Tendsto (scaledLogRange R) atTop (𝓝 (a : EReal)) := by
  intro ha
  have htop : Tendsto (scaledLogRange R) atTop (𝓝 ⊤) :=
    tendsto_const_nhds.congr' (h.mono fun N hN => (scaledLogRange_of_eq_top hN).symm)
  exact EReal.coe_ne_top a (tendsto_nhds_unique ha htop)

/-- **Injectivity is needed.** Along a constant list the star index is eventually `⊤` at every
absolutely normal point, so the two-sided limit fails there for every tolerance `ε > 0`. -/
theorem constant_list_fails {c : ℕ} (hc : 2 ≤ c) {x : ℝ} (hx : AbsoluteNormal x) {ε : ℝ}
    (hε : 0 < ε) :
    (∀ᶠ N : ℕ in atTop, starTrialIndex (fun _ => c) x N ε = ⊤) ∧
      ¬ Tendsto (scaledLogRange (fun N => starTrialIndex (fun _ => c) x N ε))
        atTop (𝓝 (bernoulliRateI ε : EReal)) := by
  have hpass : ∀ᶠ N : ℕ in atTop, starTrialIndex (fun _ => c) x N ε = ⊤ := by
    filter_upwards [((normalIn_iff_starDiscrepancy_tendsto_zero hc x).mp (hx c hc)).eventually_lt_const
      hε] with N hN
    refine sInf_eq_top.mpr ?_
    rintro _ ⟨_, _, hfail, _⟩
    exact absurd hfail hN.not_gt
  exact ⟨hpass, scaledLogRange_not_tendsto_of_eventually_top _ hpass⟩

/-- No probability measure satisfies the order-free star law along a constant list. -/
theorem constant_list_law_false (μ : Measure ℝ) {c : ℕ} (hc : 2 ≤ c) :
    ¬ ∃ Ω : Set ℝ, MeasurableSet Ω ∧ μ Ω = 1 ∧ ∀ x ∈ Ω, AbsoluteNormal x ∧
      ∀ ε ∈ Set.Ioo (0 : ℝ) 1,
        Tendsto (scaledLogRange (fun N => starTrialIndex (fun _ => c) x N ε))
          atTop (𝓝 (bernoulliRateI ε : EReal)) := by
  rintro ⟨Ω, _, hΩ, h⟩
  obtain ⟨x, hx⟩ : Ω.Nonempty := by
    by_contra hne
    rw [Set.not_nonempty_iff_eq_empty.mp hne, measure_empty] at hΩ
    exact zero_ne_one hΩ
  exact (constant_list_fails hc (h x hx).1 one_half_pos).2 ((h x hx).2 _ ⟨by norm_num, by norm_num⟩)

/-- In base `1` all observations equal `{x}`, so the star discrepancy is at least `1 / 2`. -/
theorem half_le_starDiscrepancy_base_one (x : ℝ) {N : ℕ} (hN : 1 ≤ N) :
    1 / 2 ≤ starDiscrepancy 1 x N := by
  have hshift : ∀ i, shift 1 x i = Int.fract x := fun i => by simp [shift]
  have hN' : (N : ℝ) ≠ 0 := by exact_mod_cast (show N ≠ 0 by omega)
  rcases le_or_gt (1 / 2) (Int.fract x) with hx | hx
  · have h := anchored_le_starDiscrepancy 1 x N (Int.fract_nonneg x) (Int.fract_lt_one x).le
    have hf : frequency (shift 1 x) 0 (Int.fract x) N = 0 := by simp [frequency, hshift]
    rw [hf, zero_sub, abs_neg, abs_of_nonneg (Int.fract_nonneg x)] at h
    exact hx.trans h
  · have h := anchored_le_starDiscrepancy 1 x N (c := 1 / 2) (by norm_num) (by norm_num)
    have hf : frequency (shift 1 x) 0 (1 / 2) N = 1 := by
      have hx' : Int.fract x < 2⁻¹ := by rwa [one_div] at hx
      simp [frequency, hshift, Int.fract_nonneg, hx', hN']
    rw [hf] at h
    norm_num at h ⊢
    exact h

/-- **Entries at least `2` are needed.** The list `L j = j` is injective, but its first entry is base
`1`. Its star index is `1` at every point and every `N ≥ 1` when `ε < 1 / 2`, so the rate is `0`
and not `I(ε) > 0`. -/
theorem base_one_list_fails (x : ℝ) {ε : ℝ} (hε0 : 0 < ε) (hε : ε < 1 / 2) :
    (∀ N : ℕ, 1 ≤ N → starTrialIndex (fun j => j) x N ε = 1) ∧
      ¬ Tendsto (scaledLogRange (fun N => starTrialIndex (fun j => j) x N ε))
        atTop (𝓝 (bernoulliRateI ε : EReal)) := by
  have hone : ∀ N : ℕ, 1 ≤ N → starTrialIndex (fun j => j) x N ε = 1 := fun N hN =>
    le_antisymm (sInf_le ⟨1, le_rfl, hε.trans_le (half_le_starDiscrepancy_base_one x hN), by simp⟩)
      (one_le_trialIndex _ _ _ _)
  refine ⟨hone, fun h => ?_⟩
  have hzero : Tendsto (scaledLogRange (fun N => starTrialIndex (fun j => j) x N ε))
      atTop (𝓝 ((0 : ℝ) : EReal)) := by
    refine tendsto_const_nhds.congr' ?_
    filter_upwards [eventually_ge_atTop 1] with N hN
    have h1 : starTrialIndex (fun j => j) x N ε = ((1 : ℕ) : ℕ∞) := by rw [hone N hN]; rfl
    rw [scaledLogRange_of_eq_coe h1, Nat.cast_one, Real.log_one, zero_div]
  have := EReal.coe_injective (tendsto_nhds_unique h hzero)
  exact (bernoulliRateI_pos hε0 (by linarith)).ne' this

/-- **`ε < 1` is needed.** For `1 ≤ ε` every trial passes, so the star index is `⊤` for every list,
while the formal value of the rate is `0`. -/
theorem tolerance_one_fails (L : ℕ → ℕ) (x : ℝ) {ε : ℝ} (hε : 1 ≤ ε) :
    (∀ N : ℕ, starTrialIndex L x N ε = ⊤) ∧ bernoulliRateI ε = 0 ∧
      ¬ Tendsto (scaledLogRange (fun N => starTrialIndex L x N ε))
        atTop (𝓝 (bernoulliRateI ε : EReal)) := by
  have htop : ∀ N : ℕ, starTrialIndex L x N ε = ⊤ := by
    intro N
    refine sInf_eq_top.mpr ?_
    rintro _ ⟨_, _, hfail, _⟩
    exact absurd hfail ((starDiscrepancy_bounds _ _ _).2.trans hε).not_gt
  exact ⟨htop, bernoulliRateI_eq_zero_of_one_le hε,
    scaledLogRange_not_tendsto_of_eventually_top _ (Eventually.of_forall htop)⟩

end NormalityChecker.Phase98Headlines
