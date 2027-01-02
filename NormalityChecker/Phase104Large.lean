module

public import NormalityChecker.Phase104CoverGrid
public import NormalityChecker.Phase104CoverOrbit
public import NormalityChecker.Phase104CoverMass

/-! A uniform large-base estimate including arbitrary positive initial
multipliers. Arc origins move the hats, never the sampling measure. -/
@[expose] public section
noncomputable section
open Finset MeasureTheory Filter Real NormalityChecker.Phase103
open NormalityChecker.Phase94Fourier NormalityChecker.Phase93Range
open scoped Classical
namespace NormalityChecker.Phase104

theorem large_base (μ : Measure ℝ) [IsProbabilityMeasure μ] (C H : ℝ)
    (hd : Decay13 μ C H) :
    ∃ A : ℝ, 0 < A ∧ ∀ᶠ m : ℕ in atTop, ∀ b R : ℕ,
      exp (6/25 * (m:ℝ)) ≤ b → 0 < R →
      μ {x : ℝ | 1/2 < radixDiscrepancy b ((R:ℝ)*x) m} ≤
        ENNReal.ofReal (A * (m:ℝ)^2 * exp (-((m:ℝ)*bernoulliRateI (1/2)))) := by
  obtain ⟨A,hA,hm⟩ := covering_mass
  refine ⟨4*A, by positivity, ?_⟩
  obtain ⟨m₀,horb⟩ := eventually_atTop.1 (cover_orbit μ C H hd)
  filter_upwards [eventually_ge_atTop (m₀ + 102)] with m hm'
  obtain ⟨n,rfl⟩ : ∃ n, m = n+2 := ⟨m-2, by omega⟩
  have hn : 100 ≤ n := by omega
  intro b R hb hR
  push_cast at hb ⊢
  let Y := A * exp (-(((n:ℝ)+2)*bernoulliRateI (1/2)))
  have hY : 0 ≤ Y := by unfold Y; positivity
  refine le_trans (measure_radixDiscrepancy_gt_half_of_covering μ hn hY ?_) ?_
  · intro o v hv hv'
    obtain ⟨θ,hθ,hmass⟩ := hm n hn v hv hv'
    obtain ⟨hi,hu⟩ := horb n (by omega) b hb (covering n v) v θ o R hR
    let z (x : ℝ) (i : Fin n) := (b:ℝ)^(i.val+2)*((R:ℝ)*x)-o
    let E := {x : ℝ | covering n v ≤ countHits v (z x)}
    have hme : MeasurableSet E := by
      unfold E countHits
      simp only [card_filter]
      refine measurableSet_le measurable_const (Finset.measurable_sum univ fun i _ => ?_)
      refine Measurable.ite ((measurable_fract.comp (show Measurable (fun x => z x i) from ?_))
        measurableSet_Ico) measurable_const measurable_const
      unfold z
      fun_prop
    have hdepth : 7 ≤ terminal (n+2) := by
      have hpow : (n+2)^10 ≤ 2^terminal (n+2) := Nat.le_pow_clog (by decide) _
      exact (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp
        ((le_trans (by decide : 2^7 ≤ 102^10) (Nat.pow_le_pow_left (by omega) _)).trans hpow)
    have heq (x : ℝ) : filtered (n+2) θ (z x) = boxValue (θ+o) b (R*x) := by
      funext s
      unfold filtered boxValue z
      refine prod_congr rfl fun i _ => ?_
      exact integral_congr_ae (Filter.Eventually.of_forall fun u => by
        dsimp only
        rw [show (b:ℝ)^(i.val+2)*(R*x)-o+u-θ = (b:ℝ)^(i.val+2)*(R*x)+u-(θ+o) by ring])
    have e := (integrable_const (μ := μ) (1:ℝ)).indicator hme
    have bound := integral_mono e (hi.add (integrable_const (leak (n+2)))) (by
      intro x
      have hx := (tree_filtered_sandwich n 7 (covering n v) 100 (z := z x)
        hn (by decide) hdepth hv'.le hθ).2
      rw [heq] at hx
      by_cases h : x ∈ E
      · rw [Set.indicator_of_mem h]
        rw [ite_eq_left (show covering n v ≤ countHits v (z x) from h)] at hx
        exact hx
      · rw [Set.indicator_of_notMem h]
        rw [ite_eq_right (show ¬ covering n v ≤ countHits v (z x) from h)] at hx
        exact hx)
    simp only [Pi.add_apply, integral_add hi (integrable_const _), integral_const,
      probReal_univ, one_smul] at bound
    rw [show (∫ x, E.indicator (fun _ => (1:ℝ)) x ∂μ) = μ.real E from integral_indicator_one hme] at bound
    have hr : μ.real E ≤ Y := bound.trans ((add_le_add_left hu _).trans hmass)
    exact (ENNReal.ofReal_toReal (measure_ne_top μ E)).symm.trans_le (ENNReal.ofReal_le_ofReal hr)
  · unfold Y
    exact le_of_eq (congrArg ENNReal.ofReal (by ring))

end NormalityChecker.Phase104
end
