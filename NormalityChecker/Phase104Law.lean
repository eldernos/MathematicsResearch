module

public import NormalityChecker.Phase104Large
public import NormalityChecker.Phase104AllBases
public import NormalityChecker.Phase104Upper

/-! Both summability inputs at one fixed decay coefficient. -/
@[expose] public section
open MeasureTheory Filter Real
open NormalityChecker.Phase93Range NormalityChecker.Phase94Fourier
open NormalityChecker.Phase95Order NormalityChecker.Phase102Transfer
open scoped Topology
namespace NormalityChecker.Phase104

theorem lower_input (μ : Measure ℝ) [IsProbabilityMeasure μ] (C H : ℝ)
    (hd : Decay13 μ C H) (L : ℕ → ℕ)
    (hinj : ∀ i j : ℕ, 1 ≤ i → 1 ≤ j → L i = L j → i = j)
    (hL2 : ∀ j : ℕ, 1 ≤ j → 2 ≤ L j) : LowerInput μ L := by
  obtain ⟨A,hA,h⟩ := large_base μ C H hd
  exact lower_of_large μ L hinj hL2 A hA h

/-- One list chosen before the sample. Both analytic inputs are discharged. -/
theorem four_limits (μ : Measure ℝ) [IsProbabilityMeasure μ] (C H : ℝ)
    (hd : Decay13 μ C H) (L : ℕ → ℕ)
    (hinj : ∀ i j : ℕ, 1 ≤ i → 1 ≤ j → L i = L j → i = j)
    (hL2 : ∀ j : ℕ, 1 ≤ j → 2 ≤ L j) :
    ∀ᵐ x ∂μ,
      Tendsto (scaledLogRange (fun N => persistentExtremeTrialIndex L x N (1 / 2)))
        atTop (𝓝 (bernoulliRateI (1 / 2) : EReal)) ∧
      Tendsto (scaledLogRange (fun N => extremeTrialIndex L x N (1 / 2)))
        atTop (𝓝 (bernoulliRateI (1 / 2) : EReal)) ∧
      Tendsto (scaledLogRange (fun N => persistentStarTrialIndex L x N (1 / 2)))
        atTop (𝓝 (bernoulliRateI (1 / 2) : EReal)) ∧
      Tendsto (scaledLogRange (fun N => starTrialIndex L x N (1 / 2)))
        atTop (𝓝 (bernoulliRateI (1 / 2) : EReal)) :=
  ae_four_limits μ L hinj hL2 (lower_input μ C H hd L hinj hL2) (upper_input μ C H hd L hinj)

/-- The full-measure event can be shared by any predetermined countable family. -/
theorem countable_four_limits {ι : Type*} [Countable ι] (μ : Measure ℝ)
    [IsProbabilityMeasure μ] (C H : ℝ)
    (hc : 0 ≤ C)
    (decay : ∀ k : ℤ, H ≤ |(k : ℝ)| →
      ‖fourierCoeff μ k‖ ≤ C * exp (-13 * Real.sqrt (Real.log |(k : ℝ)|)))
    (L : ι → ℕ → ℕ)
    (hinj : ∀ a i j, 1 ≤ i → 1 ≤ j → L a i = L a j → i = j)
    (hL2 : ∀ a j, 1 ≤ j → 2 ≤ L a j) :
    ∀ᵐ x ∂μ, ∀ a,
      Tendsto (scaledLogRange (fun N => persistentExtremeTrialIndex (L a) x N (1 / 2)))
        atTop (𝓝 (bernoulliRateI (1 / 2) : EReal)) ∧
      Tendsto (scaledLogRange (fun N => extremeTrialIndex (L a) x N (1 / 2)))
        atTop (𝓝 (bernoulliRateI (1 / 2) : EReal)) ∧
      Tendsto (scaledLogRange (fun N => persistentStarTrialIndex (L a) x N (1 / 2)))
        atTop (𝓝 (bernoulliRateI (1 / 2) : EReal)) ∧
      Tendsto (scaledLogRange (fun N => starTrialIndex (L a) x N (1 / 2)))
        atTop (𝓝 (bernoulliRateI (1 / 2) : EReal)) := by
  rw [ae_all_iff]
  exact fun a => four_limits μ C H ⟨hc,decay⟩ (L a) (hinj a) (hL2 a)

/-- Consecutive bases starting at two. -/
theorem natural_four_limits (μ : Measure ℝ) [IsProbabilityMeasure μ] (C H : ℝ)
    (hd : Decay13 μ C H) :
    ∀ᵐ x ∂μ,
      Tendsto (scaledLogRange (fun N => persistentExtremeBaseRange x N (1 / 2)))
        atTop (𝓝 (bernoulliRateI (1 / 2) : EReal)) ∧
      Tendsto (scaledLogRange (fun N => extremeBaseRange x N (1 / 2)))
        atTop (𝓝 (bernoulliRateI (1 / 2) : EReal)) ∧
      Tendsto (scaledLogRange (fun N => persistentStarBaseRange x N (1 / 2)))
        atTop (𝓝 (bernoulliRateI (1 / 2) : EReal)) ∧
      Tendsto (scaledLogRange (fun N => starBaseRange x N (1 / 2)))
        atTop (𝓝 (bernoulliRateI (1 / 2) : EReal)) := by
  have inj : ∀ i j : ℕ, 1 ≤ i → 1 ≤ j → naturalBaseList i = naturalBaseList j → i = j :=
    fun _ _ _ _ h => Nat.succ_injective h
  exact ae_natural_four_limits μ (lower_input μ C H hd naturalBaseList inj
    (fun _ hj => Nat.succ_le_succ hj)) (upper_input μ C H hd naturalBaseList inj)

end NormalityChecker.Phase104
