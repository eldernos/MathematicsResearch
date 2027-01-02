module

public import NormalityChecker.Phase104Noise
public import NormalityChecker.Phase104BracketLinear
public import NormalityChecker.Phase104BracketPointwise
import Mathlib.MeasureTheory.Integral.Pi
import Mathlib.MeasureTheory.Integral.Bochner.ContinuousLinearMap

/-! Average the stopped tree over independent shifts. Only the event that some
coordinate leaves the allowed window contributes an error. -/

@[expose] public section
noncomputable section
open Finset MeasureTheory NormalityChecker.Phase103
open scoped Classical
namespace NormalityChecker.Phase104

variable {n N : ℕ}

/-- The product of the individual noise averages of the shifted hats. -/
def filtered (N : ℕ) (θ : ℝ) (z : Fin n → ℝ) (s : Box n) : ℝ :=
  ∏ i, ∫ u, gridHat (s i).1 (s i).2 (z i + u - θ) * noiseDensity N u ∂noiseLength

/-- A single allowance for all coordinates, with two spare when `N = n + 2`. -/
def leak (N : ℕ) : ℝ := N * (3 * (noiseM N : ℝ) * (1 / (N:ℝ)^(4*N)))

private def law (N : ℕ) : Measure ℝ :=
  noiseLength.withDensity (fun u => ENNReal.ofReal (noiseDensity N u))

private lemma law_prob (hN : 102 ≤ N) : IsProbabilityMeasure (law N) where
  measure_univ := by
    rw [law, withDensity_apply _ MeasurableSet.univ, Measure.restrict_univ,
      ← ofReal_integral_eq_lintegral_ofReal (integrable_noiseDensity N)
        (Filter.Eventually.of_forall (noiseDensity_nonneg N)), integral_noiseDensity hN,
      ENNReal.ofReal_one]

private lemma integral_law (N : ℕ) (f : ℝ → ℝ) :
    (∫ u, f u ∂law N) = ∫ u, f u * noiseDensity N u ∂noiseLength := by
  rw [law, integral_withDensity_eq_integral_toReal_smul
    (continuous_noiseDensity N).measurable.ennreal_ofReal
    (Filter.Eventually.of_forall fun _ => ENNReal.ofReal_lt_top)]
  simp only [ENNReal.toReal_ofReal (noiseDensity_nonneg N _), smul_eq_mul, mul_comm]

private abbrev shifts (n N : ℕ) : Measure (Fin n → ℝ) :=
  Measure.pi (fun _ : Fin n => law N)

private lemma integrable_shift [IsProbabilityMeasure (law N)] (s : Site) (z θ : ℝ) :
    Integrable (fun u => gridHat s.1 s.2 (z + u - θ)) (law N) := by
  refine (integrable_const (1 : ℝ)).mono' ?_ (Filter.Eventually.of_forall fun u => ?_)
  · unfold gridHat hat lineHat
    simp_rw [round_eq]
    exact Measurable.aestronglyMeasurable (by fun_prop)
  · unfold gridHat hat lineHat
    rw [Real.norm_eq_abs, abs_of_nonneg (le_max_left _ _)]
    exact max_le zero_le_one (sub_le_self _ (div_nonneg (abs_nonneg _) (radius_pos _).le))

private lemma average_tree [IsProbabilityMeasure (law N)] (a h D : ℕ) (v θ : ℝ)
    (r : Label) (z : Fin n → ℝ) :
    Integrable (fun u => tree n a h D v θ r (value θ (z+u))) (shifts n N) ∧
    (∫ u, tree n a h D v θ r (value θ (z+u)) ∂shifts n N) =
      tree n a h D v θ r (filtered N θ z) := by
  have hi (s : Box n) : Integrable (fun u => value θ (z+u) s) (shifts n N) :=
    Integrable.fintype_prod (μ := fun _ : Fin n => law N)
      (f := fun i u => gridHat (s i).1 (s i).2 (z i + u - θ))
      (fun i => integrable_shift (s i) (z i) θ)
  have he : (fun s => ∫ u, value θ (z+u) s ∂shifts n N) = filtered N θ z := by
    funext s
    refine (integral_fintype_prod_eq_prod (μ := fun _ : Fin n => law N)
      (E := fun _ => ℝ) (fun i u => gridHat (s i).1 (s i).2 (z i + u - θ))).trans ?_
    exact prod_congr rfl fun i _ => integral_law N _
  exact (tree_integral a h D v θ r (fun u => value θ (z+u)) hi).imp_right
    (fun e => e.trans (congrArg (tree n a h D v θ r) he))

private def tailSet (N : ℕ) : Set ℝ := {u | 1 / (N:ℝ)^12 < |u|}

private lemma measurable_tailSet (N : ℕ) : MeasurableSet (tailSet N) :=
  measurableSet_lt measurable_const continuous_abs.measurable

private def bad (n N : ℕ) : Set (Fin n → ℝ) :=
  ⋃ i : Fin n, Function.eval i ⁻¹' tailSet N

private lemma measurable_bad (n N : ℕ) : MeasurableSet (bad n N) :=
  MeasurableSet.iUnion fun i => (measurable_tailSet N).preimage (measurable_pi_apply i)

private lemma bad_leak (hN : 102 ≤ N) (hn : n ≤ N) :
    (shifts n N).real (bad n N) ≤ leak N := by
  have := law_prob hN
  have ht : (law N).real (tailSet N) ≤ 3 * (noiseM N : ℝ) * (1 / (N:ℝ)^(4*N)) := by
    rw [measureReal_def, law, withDensity_apply _ (measurable_tailSet N),
      ← integral_eq_lintegral_of_nonneg_ae (Filter.Eventually.of_forall (noiseDensity_nonneg N))
        (continuous_noiseDensity N).aestronglyMeasurable]
    exact noise_leakage_strict hN
  calc
    _ ≤ ∑ i : Fin n, (shifts n N).real (Function.eval i ⁻¹' tailSet N) :=
      measureReal_iUnion_fintype_le _
    _ = ∑ _ : Fin n, (law N).real (tailSet N) := by
      exact sum_congr rfl fun i _ =>
        (measurePreserving_eval (fun _ : Fin n => law N) i).measureReal_preimage
          (measurable_tailSet N).nullMeasurableSet
    _ ≤ leak N := by
      rw [sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul, leak]
      exact mul_le_mul (by exact_mod_cast hn) ht measureReal_nonneg (by positivity)

/-- Every filtered stopped sum, including the flags, lies in the unit interval. -/
theorem tree_filtered_bounds (n a h D : ℕ) (v θ : ℝ) (r : Label) (z : Fin n → ℝ)
    (hn : 100 ≤ n) (ha : 1 ≤ a) (hv : v ≤ 1) (hθ : 0 ≤ θ) :
    0 ≤ tree n a h D v θ r (filtered (n+2) θ z) ∧
    tree n a h D v θ r (filtered (n+2) θ z) ≤ 1 := by
  have := law_prob (N := n+2) (by omega)
  obtain ⟨hi, he⟩ := average_tree (N := n+2) a h D v θ r z
  rw [← he]
  have hb (u : Fin n → ℝ) := tree_bounds n a h D v θ r (z+u) ha hv hθ
  refine ⟨integral_nonneg fun u => (hb u).1, ?_⟩
  simpa using integral_mono hi (integrable_const (1 : ℝ)) (fun u => (hb u).2)

/-- Independent smoothing preserves the bracket up to the probability of a
single exceptional event, regardless of the number of leaves in the tree. -/
theorem tree_filtered_sandwich (n a h D : ℕ) {v θ : ℝ} {z : Fin n → ℝ}
    (hn : 100 ≤ n) (ha : 1 ≤ a) (ha' : a ≤ terminal (n+2)) (hv : v ≤ 1)
    (hθ : represents (n+2) v θ) :
    tree n a h D v θ .lower (filtered (n+2) θ z) - leak (n+2) ≤
      (if h ≤ countHits v z then 1 else 0 : ℝ) ∧
    (if h ≤ countHits v z then 1 else 0 : ℝ) ≤
      tree n a h D v θ .upper (filtered (n+2) θ z) + leak (n+2) := by
  have hN : 102 ≤ n+2 := by omega
  have := law_prob hN
  have ht : 0 ≤ θ := le_trans (by positivity) hθ.1.le
  let c : ℝ := if h ≤ countHits v z then 1 else 0
  let err := (bad n (n+2)).indicator (1 : (Fin n → ℝ) → ℝ)
  have he : Integrable err (shifts n (n+2)) :=
    (integrable_const (1 : ℝ)).indicator (measurable_bad n (n+2))
  have herr : (∫ u, err u ∂shifts n (n+2)) ≤ leak (n+2) :=
    (integral_indicator_one (measurable_bad n (n+2))).trans_le (bad_leak hN (by omega))
  have point (u : Fin n → ℝ) :
      tree n a h D v θ .lower (value θ (z+u)) - err u ≤ c ∧
      c ≤ tree n a h D v θ .upper (value θ (z+u)) + err u := by
    by_cases hu : u ∈ bad n (n+2)
    · have hlo := (tree_bounds n a h D v θ .lower (z+u) ha hv ht).2
      have hup := (tree_bounds n a h D v θ .upper (z+u) ha hv ht).1
      have hc : 0 ≤ c ∧ c ≤ 1 := by unfold c; split <;> simp
      rw [show err u = 1 from Set.indicator_of_mem hu _]
      exact ⟨(sub_nonpos.mpr hlo).trans hc.1, hc.2.trans (le_add_of_nonneg_left hup)⟩
    · rw [show err u = 0 from Set.indicator_of_notMem hu _, sub_zero, add_zero]
      apply tree_sandwich n a h D ha ha' hv hθ
      exact fun i => le_of_not_gt fun hi => hu (Set.mem_iUnion.mpr ⟨i, hi⟩)
  obtain ⟨il, el⟩ := average_tree (N := n+2) a h D v θ .lower z
  obtain ⟨iu, eu⟩ := average_tree (N := n+2) a h D v θ .upper z
  have ic : Integrable (fun _ => c) (shifts n (n+2)) := integrable_const _
  have lower := integral_mono (il.sub he) ic fun u => (point u).1
  have upper := integral_mono ic (iu.add he) fun u => (point u).2
  simp only [Pi.sub_apply, integral_sub il he, el, integral_const, probReal_univ, one_smul] at lower
  simp only [Pi.add_apply, integral_add iu he, eu, integral_const, probReal_univ, one_smul] at upper
  exact ⟨(sub_le_sub_left herr _).trans lower, upper.trans (add_le_add_right herr _)⟩

end NormalityChecker.Phase104
end
