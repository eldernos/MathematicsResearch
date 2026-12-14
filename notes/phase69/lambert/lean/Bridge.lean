import Rearrangement
import LambertDigits.FullSupportAndGalois
import LambertDigits.BinaryMainComplete
import LambertDigits.Applications
import LambertDigits.Applications.Natural.LambertCoefficients
import LambertDigits.Applications.Natural.DivisorCoefficients

/-! The targets here are the fully expanded names behind the release's
Paper.lean aliases. Neither its umbrella import nor its other results are
assumed. The raw local data have been constructed in Five.lean. -/
open LambertDigits Filter MeasureTheory
open scoped Topology BigOperators
namespace Five
noncomputable section

def value (s : Case) (B : ℕ) := integerSeries B (pureCoefficients (raw s))

theorem period (k : ℕ) : phasePeriod k 1 = 1 := by
  simp [phasePeriod, Binary.phasePeriod]

theorem scale (s : Case) {k : ℕ} (hk : 1 ≤ k) :
    Tendsto (uniformPhaseEmpirical (2^k) 1 0 (value s (2^k))) atTop
      (𝓝 (pureModelProbability (r:=k) (pureFactorization (raw s)) 0)) := by
  have h := pure_resonance_digit_laws.1 (raw s) hk 0 (by rw [period]; decide)
  rw [period] at h
  exact h

theorem atomless (s : Case) {k : ℕ} (hk : 1 ≤ k) :
    NullSingletonClass (pureCircleMeasure (r:=k) (pureFactorization (raw s)) 0) :=
  ((pure_resonance_digit_laws.2.1 (raw s) hk).1 0 (by rw [period]; decide)).2.1

theorem notNormal (s : Case) {k : ℕ} (hk : 1 ≤ k) :
    ¬ isNormal (2^k) (value s (2^k)) :=
  (pure_resonance_digit_laws.2.1 (raw s) hk).2

theorem positiveLaw (s : Case) {k : ℕ} (hk : 1 ≤ k)
    (L v : ℕ) (hv : v < (2^k)^L) :
    0 < pureWordMass (r:=k) (raw s) 0 L v ∧
    Tendsto (wordNaturalFrequency (2^k) (value s (2^k)) L v) atTop
      (𝓝 (pureWordMass (r:=k) (raw s) 0 L v)) := by
  have h := (poisson_circle_full_support.{0}.2 (raw s) hk).2 L v hv
  rw [period] at h
  simpa only [value, Fin.sum_univ_one, Fin.val_zero, Nat.cast_one, div_one] using h

theorem phaseDiagram (s : Case) {B : ℕ} (hB : 2 ≤ B) :
    isNormal B (value s B) ↔ ¬ ∃ k : ℕ, 1 ≤ k ∧ B = 2^k := by
  apply fully_active_base_classification.2.1 (c:=2) (t:=1) (by decide) (by decide)
    Applications.Classical.two_isPrimitiveBase hB (g:=pureCoefficients (raw s))
  apply Applications.Classical.generalData_isMAllActive_of_nonneg (raw s).toGeneralLocalData
  intro p v
  change 0 ≤ G s v
  cases s <;> simp only [G] <;> (try split_ifs) <;> omega

theorem named_eq (s : Case) {B : ℕ} (hB : 2 ≤ B) :
    named s B = value s B := (series_identity s hB).symm

theorem named_positiveLaw (s : Case) {k : ℕ} (hk : 1 ≤ k)
    (L v : ℕ) (hv : v < (2^k)^L) :
    0 < pureWordMass (r:=k) (raw s) 0 L v ∧
    Tendsto (wordNaturalFrequency (2^k) (named s (2^k)) L v) atTop
      (𝓝 (pureWordMass (r:=k) (raw s) 0 L v)) := by
  have hB : 2 ≤ 2^k := Nat.le_self_pow (by omega) _
  rw [named_eq s hB]
  exact positiveLaw s hk L v hv

theorem named_phaseDiagram (s : Case) {B : ℕ} (hB : 2 ≤ B) :
    isNormal B (named s B) ↔ ¬ ∃ k : ℕ, 1 ≤ k ∧ B = 2^k := by
  rw [named_eq s hB]
  exact phaseDiagram s hB

#print axioms named_eq
#print axioms named_positiveLaw
#print axioms named_phaseDiagram

theorem plus_named : Binary.plusLambertValue = value .plus 2 := by
  rw [Binary.plusLambertValue_eq_coeff_series]
  rfl

theorem plus_named_law (L v : ℕ) (hv : v < 2^L) :
    0 < pureWordMass (r:=1) (raw .plus) 0 L v ∧
    Tendsto (wordNaturalFrequency 2 Binary.plusLambertValue L v) atTop
      (𝓝 (pureWordMass (r:=1) (raw .plus) 0 L v)) := by
  rw [plus_named]
  exact positiveLaw .plus (k:=1) le_rfl L v hv

#print axioms scale
#print axioms atomless
#print axioms notNormal
#print axioms positiveLaw
#print axioms phaseDiagram
#print axioms plus_named
#print axioms plus_named_law
end
end Five

#check @LambertDigits.binary_word_frequencies_pos_not_simply_normal
#print axioms LambertDigits.binary_word_frequencies_pos_not_simply_normal
#check @LambertDigits.pure_resonance_digit_laws
#print axioms LambertDigits.pure_resonance_digit_laws
#check @LambertDigits.poisson_circle_full_support
#print axioms LambertDigits.poisson_circle_full_support
#check @LambertDigits.prime_factor_power_digit_laws
#print axioms LambertDigits.prime_factor_power_digit_laws
#check @LambertDigits.plus_lambert_positive_digit_laws
#print axioms LambertDigits.plus_lambert_positive_digit_laws
#check @LambertDigits.pisot_lambert_normal_iff
#print axioms LambertDigits.pisot_lambert_normal_iff
#check @LambertDigits.fully_active_base_classification
#print axioms LambertDigits.fully_active_base_classification
#check @LambertDigits.ordinary_lambert_normal_iff
#print axioms LambertDigits.ordinary_lambert_normal_iff
#check @LambertDigits.signed_q_log_normal_iff
#print axioms LambertDigits.signed_q_log_normal_iff
#check @LambertDigits.thin_lambert_approximation_and_irrationality
#print axioms LambertDigits.thin_lambert_approximation_and_irrationality
#check @LambertDigits.thin_lambert_complements_irrational
#print axioms LambertDigits.thin_lambert_complements_irrational
