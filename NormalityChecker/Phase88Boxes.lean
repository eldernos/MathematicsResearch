module

public import NormalityChecker.JointWeyl

/-! # Weyl's criterion for boxes, for arbitrary real sequences

`JointWeyl.rectangle_of_scalar_normal` treats radix orbits and assumes scalar
normality of every integer combination. Here the sequences are arbitrary and the
hypothesis is convergence of the Fourier means themselves. No arithmetic is used. -/
@[expose] public section
set_option autoImplicit false
noncomputable section
open Finset Filter MeasureTheory
open scoped Topology
namespace NormalityChecker.Phase88Boxes

variable {d : ℕ}
private abbrev Torus (d : ℕ) := UnitAddTorus (Fin d)
private local instance : IsProbabilityMeasure (volume : Measure UnitAddCircle) :=
  ⟨UnitAddCircle.measure_univ⟩

private def Good (u : ℕ → Torus d) (f : C(Torus d, ℂ)) : Prop :=
  Tendsto (mean (fun n => f (u n))) atTop (𝓝 (∫ x, f x))

private lemma integrable (f : C(Torus d, ℂ)) : Integrable f :=
  f.continuous.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace f)

private lemma good_span (u : ℕ → Torus d) (h : ∀ t, Good u (UnitAddTorus.mFourier t))
    (g : C(Torus d, ℂ))
    (hg : g ∈ Submodule.span ℂ (Set.range (UnitAddTorus.mFourier (d := Fin d)))) :
    Good u g := by
  induction hg using Submodule.span_induction with
  | mem x hx => obtain ⟨t, rfl⟩ := hx; exact h t
  | zero => simp [Good, show mean (fun _ => 0) = (fun _ => 0) by funext N; simp [mean]]
  | add x y _ _ hx hy =>
    have e : mean (fun n => (x + y) (u n)) =
        fun N => mean (fun n => x (u n)) N + mean (fun n => y (u n)) N := by
      funext N; simp [mean, sum_add_distrib, add_div]
    rw [Good, e]
    simpa only [ContinuousMap.add_apply, integral_add (integrable x) (integrable y)] using
      Tendsto.add hx hy
  | smul z x _ hx =>
    have e : mean (fun n => (z • x) (u n)) = fun N => z * mean (fun n => x (u n)) N := by
      funext N; simp [mean, ← mul_sum, mul_div_assoc]
    rw [Good, e]
    simpa only [ContinuousMap.smul_apply, smul_eq_mul, integral_const_mul] using
      Tendsto.const_mul z hx

private lemma good_continuous (u : ℕ → Torus d) (h : ∀ t, Good u (UnitAddTorus.mFourier t))
    (f : C(Torus d, ℂ)) : Good u f := by
  have dense : f ∈ closure
      (Submodule.span ℂ (Set.range (UnitAddTorus.mFourier (d := Fin d))) : Set _) := by
    rw [← Submodule.topologicalClosure_coe, UnitAddTorus.span_mFourier_closure_eq_top]
    trivial
  rw [Good, Metric.tendsto_atTop]
  intro ε he
  obtain ⟨g, hg, hfg⟩ := Metric.mem_closure_iff.mp dense (ε/3) (by positivity)
  obtain ⟨M, hM⟩ := Metric.tendsto_atTop.mp (good_span u h g hg) (ε/3) (by positivity)
  have bound (z : Torus d) : ‖f z - g z‖ ≤ ‖f - g‖ := (f - g).norm_coe_le_norm z
  have intBound : ‖(∫ x, f x) - ∫ x, g x‖ ≤ ‖f - g‖ := by
    rw [← integral_sub (integrable f) (integrable g)]
    simpa using norm_integral_le_of_norm_le_const (μ := volume) (Eventually.of_forall bound)
  refine ⟨max M 1, fun N hN => ?_⟩
  have pos : (0:ℝ) < N := Nat.cast_pos.mpr (by omega)
  have avgBound : ‖mean (fun n => f (u n)) N - mean (fun n => g (u n)) N‖ ≤ ‖f - g‖ := by
    rw [mean, mean, ← sub_div, ← sum_sub_distrib, norm_div, Complex.norm_natCast,
      div_le_iff₀ pos]
    exact (norm_sum_le _ _).trans
      ((sum_le_sum (fun i _ => bound (u i))).trans_eq (by simp [mul_comm]))
  have tri := dist_triangle4 (mean (fun n => f (u n)) N) (mean (fun n => g (u n)) N)
    (∫ x, g x) (∫ x, f x)
  rw [dist_comm (∫ x, g x)] at tri
  have close := hM N (by omega)
  simp only [dist_eq_norm] at tri hfg close ⊢
  linarith

/-- A torus character along a real sequence is one phase, also after reduction modulo one. -/
private lemma character_fract (t : Fin d → ℤ) (x : Fin d → ℝ) :
    UnitAddTorus.mFourier t (fun i => ((Int.fract (x i) : ℝ) : UnitAddCircle)) =
      phase (∑ i, (t i : ℝ) * x i) := by
  change (∏ i, fourier (t i) ((Int.fract (x i) : ℝ) : UnitAddCircle)) = _
  rw [phase, Complex.ofReal_sum, mul_sum, Complex.exp_sum]
  refine prod_congr rfl fun i _ => ?_
  trans phase ((t i : ℝ) * Int.fract (x i))
  · rw [fourier_coe_apply, phase]; push_cast; ring_nf
  · rw [phase_fract, phase]

private lemma good_character (u : ℕ → Fin d → ℝ)
    (H : ∀ t : Fin d → ℤ, t ≠ 0 →
      Tendsto (mean (fun n => phase (∑ i, (t i : ℝ) * u n i))) atTop (𝓝 0))
    (t : Fin d → ℤ) :
    Good (fun n i => ((Int.fract (u n i) : ℝ) : UnitAddCircle)) (UnitAddTorus.mFourier t) := by
  by_cases zero : t = 0
  · subst t
    simp only [UnitAddTorus.mFourier_zero, Good, ContinuousMap.one_apply, integral_const,
      probReal_univ, one_smul]
    apply tendsto_const_nhds.congr'
    filter_upwards [eventually_gt_atTop 0] with n hn
    simp [mean, hn.ne']
  obtain ⟨j, hj⟩ := Function.ne_iff.mp zero
  change t j ≠ 0 at hj
  have integralZero : (∫ z : Torus d, UnitAddTorus.mFourier t z) = 0 := by
    rw [show (fun z => UnitAddTorus.mFourier t z) =
        (fun z : Torus d => ∏ i, fourier (t i) (z i)) from rfl,
      integral_fintype_prod_volume_eq_prod]
    apply prod_eq_zero (mem_univ j)
    simpa [Weyl.cInt, ← UnitAddCircle.intervalIntegral_preimage 0] using
      Weyl.cInt_fourier_ne (t j) hj
  rw [Good, integralZero]
  simpa only [character_fract] using H t zero

private def productAverage (u : ℕ → Fin d → ℝ) (g : Fin d → C(UnitAddCircle, ℝ)) (N : ℕ) : ℝ :=
  (∑ n ∈ range N, ∏ i, g i (u n i : UnitAddCircle)) / N

private lemma product_limit {u : ℕ → Fin d → ℝ}
    (h : ∀ f, Good (fun n i => (u n i : UnitAddCircle)) f) (g : Fin d → C(UnitAddCircle, ℝ)) :
    Tendsto (productAverage u g) atTop (𝓝 (∏ i, ∫ z, g i z)) := by
  let f : C(Torus d, ℂ) := ⟨fun z => ((∏ i, g i (z i) : ℝ) : ℂ), by fun_prop⟩
  have H := Complex.continuous_re.continuousAt.tendsto.comp (h f)
  change Tendsto (fun n => (mean (fun j => f (fun i => (u j i : UnitAddCircle))) n).re)
    atTop (𝓝 (∫ z, f z).re) at H
  have re_mean (n : ℕ) : (mean (fun j => f (fun i => (u j i : UnitAddCircle))) n).re =
      productAverage u g n := by
    change ((∑ j ∈ range n, ((∏ i, g i (u j i : UnitAddCircle) : ℝ) : ℂ)) / (n : ℂ)).re = _
    rw [← Complex.ofReal_sum, ← Complex.ofReal_natCast, ← Complex.ofReal_div]
    rfl
  simp_rw [re_mean] at H
  simpa only [f, ContinuousMap.coe_mk, integral_complex_ofReal, Complex.ofReal_re,
    integral_fintype_prod_volume_eq_prod] using H

private lemma rectangle_limit (u : ℕ → Fin d → ℝ) (unit : ∀ n i, u n i ∈ Set.Ico (0 : ℝ) 1)
    (h : ∀ f, Good (fun n i => (u n i : UnitAddCircle)) f)
    (a c : Fin d → ℝ) (ha : ∀ i, 0 ≤ a i) (hac : ∀ i, a i ≤ c i) (hc : ∀ i, c i ≤ 1) :
    Tendsto (rectangleFrequency u a c) atTop (𝓝 (∏ i, (c i - a i))) := by
  classical
  let δ (k : ℕ) := 1 / ((k : ℝ)+1)
  have pos (k) : 0 < δ k := by dsimp [δ]; positivity
  have small : Tendsto δ atTop (𝓝 0) := tendsto_one_div_add_atTop_nhds_zero_nat
  let lower (k : ℕ) (i : Fin d) := Weyl.trapLo (a i) (c i) (δ k)
  let upper (k : ℕ) (i : Fin d) := Weyl.trapUp (a i) (c i) (δ k)
  have sandwich k N : productAverage u (lower k) N ≤ rectangleFrequency u a c N ∧
      rectangleFrequency u a c N ≤ productAverage u (upper k) N := by
    simp only [productAverage, rectangleFrequency, card_filter, Nat.cast_sum, Nat.cast_ite,
      Nat.cast_one, Nat.cast_zero]
    constructor <;> apply div_le_div_of_nonneg_right _ (by positivity) <;>
      apply sum_le_sum <;> intro n _
    · split_ifs with hit
      · exact prod_le_one₀ (fun i _ => Weyl.trapLo_nonneg ..) (fun i _ => Weyl.trapLo_le_one ..)
      · obtain ⟨i, out⟩ := not_forall.mp hit
        exact le_of_eq (prod_eq_zero (mem_univ i) (Weyl.trapLo_eq_zero_outside _ _ _ _ (ha i)
          (hac i) (hc i) (unit n i).1 (unit n i).2 out (pos k)))
    · split_ifs with hit
      · exact one_le_prod₀ (fun i _ => Weyl.trapUp_ge_indicator _ _ _ _ (pos k) (hit i))
      · exact prod_nonneg (fun i _ => Weyl.trapUp_nonneg _ _ _ (pos k) _)
  have lowerBound k : (∏ i, max 0 (c i - a i - 2*δ k)) ≤ ∏ i, ∫ z, lower k i z := by
    refine prod_le_prod₀ (fun _ _ => le_max_left ..) fun i _ => max_le ?_ ?_
    · exact integral_nonneg (fun z => Weyl.trapLo_nonneg ..)
    · simpa [lower, ← UnitAddCircle.intervalIntegral_preimage 0] using
        Weyl.le_integral_trapLo _ _ _ (ha i) (hac i) (hc i) (pos k)
  have upperBound k : (∏ i, ∫ z, upper k i z) ≤ ∏ i, (c i - a i + 2*δ k) := by
    refine prod_le_prod₀
      (fun i _ => integral_nonneg (fun z => Weyl.trapUp_nonneg _ _ _ (pos k) _)) fun i _ => ?_
    simpa [upper, ← UnitAddCircle.intervalIntegral_preimage 0] using
      Weyl.integral_trapUp_le _ _ _ (ha i) (hac i) (hc i) (pos k)
  have lowerLimit : Tendsto (fun k => ∏ i, max 0 (c i - a i - 2*δ k)) atTop
      (𝓝 (∏ i, (c i - a i))) := by
    refine tendsto_finsetProd _ fun i _ => ?_
    simpa [max_eq_right (sub_nonneg.mpr (hac i))] using (tendsto_const_nhds (x := (0:ℝ))).max
      (tendsto_const_nhds (x := c i - a i) |>.sub (small.const_mul 2))
  have upperLimit : Tendsto (fun k => ∏ i, (c i - a i + 2*δ k)) atTop
      (𝓝 (∏ i, (c i - a i))) := by
    refine tendsto_finsetProd _ fun i _ => ?_
    simpa using (tendsto_const_nhds (x := c i - a i)).add (small.const_mul 2)
  apply tendsto_order.mpr
  constructor
  · intro y hy
    obtain ⟨k, hk⟩ := (lowerLimit.eventually_const_lt hy).exists
    filter_upwards [(product_limit h (lower k)).eventually_const_lt
      (hk.trans_le (lowerBound k))] with N hN
    exact hN.trans_le (sandwich k N).1
  · intro y hy
    obtain ⟨k, hk⟩ := (upperLimit.eventually_lt_const hy).exists
    filter_upwards [(product_limit h (upper k)).eventually_lt_const
      ((upperBound k).trans_lt hk)] with N hN
    exact (sandwich k N).2.trans_lt hN

/-- **Weyl's criterion in every finite dimension.** If each nonzero integer frequency
has vanishing Fourier mean along an arbitrary real sequence of vectors, then the
fractional parts visit each half-open box with its volume as limiting frequency. -/
theorem rectangle_of_weyl (u : ℕ → Fin d → ℝ)
    (H : ∀ t : Fin d → ℤ, t ≠ 0 →
      Tendsto (mean (fun n => phase (∑ i, (t i : ℝ) * u n i))) atTop (𝓝 0))
    (a c : Fin d → ℝ) (ha : ∀ i, 0 ≤ a i) (hac : ∀ i, a i ≤ c i) (hc : ∀ i, c i ≤ 1) :
    Tendsto (rectangleFrequency (fun n i => Int.fract (u n i)) a c) atTop
      (𝓝 (∏ i, (c i - a i))) :=
  rectangle_limit _ (fun _ _ => ⟨Int.fract_nonneg _, Int.fract_lt_one _⟩)
    (good_continuous _ (good_character u H)) a c ha hac hc

/-- Fraction of the times `n < N` with `u n ∈ [a,c)` and `v n ∈ [a',c')` simultaneously. -/
def boxFrequency (u v : ℕ → ℝ) (a c a' c' : ℝ) (N : ℕ) : ℝ :=
  ((range N).filter (fun n => (a ≤ u n ∧ u n < c) ∧ a' ≤ v n ∧ v n < c')).card / (N : ℝ)

theorem boxFrequency_eq_rectangle (u v : ℕ → ℝ) (a c a' c' : ℝ) :
    boxFrequency u v a c a' c' =
      rectangleFrequency (fun n => ![u n, v n]) ![a, a'] ![c, c'] := by
  funext N
  simp [boxFrequency, rectangleFrequency, Fin.forall_fin_two]

/-- **Weyl's criterion on two circles.** Vanishing Fourier means at every nonzero
integer pair give the product frequency in every half-open box. -/
theorem box_of_weyl (u v : ℕ → ℝ)
    (H : ∀ h k : ℤ, h ≠ 0 ∨ k ≠ 0 →
      Tendsto (mean (fun n => phase (h * u n + k * v n))) atTop (𝓝 0))
    {a c a' c' : ℝ} (ha : 0 ≤ a) (hac : a ≤ c) (hc : c ≤ 1)
    (ha' : 0 ≤ a') (hac' : a' ≤ c') (hc' : c' ≤ 1) :
    Tendsto (boxFrequency (fun n => Int.fract (u n)) (fun n => Int.fract (v n)) a c a' c')
      atTop (𝓝 ((c - a) * (c' - a'))) := by
  have R := rectangle_of_weyl (fun n => ![u n, v n]) (fun t ht => by
      simpa [Fin.sum_univ_two] using H (t 0) (t 1) (by
        by_contra! e
        exact ht (funext (Fin.forall_fin_two.mpr e))))
    ![a, a'] ![c, c'] (by simp [Fin.forall_fin_two, ha, ha'])
    (by simp [Fin.forall_fin_two, hac, hac']) (by simp [Fin.forall_fin_two, hc, hc'])
  rw [boxFrequency_eq_rectangle]
  have e : (fun n => ![Int.fract (u n), Int.fract (v n)]) =
      fun n i => Int.fract (![u n, v n] i) := by
    funext n i
    fin_cases i <;> rfl
  rw [e]
  simpa [Fin.prod_univ_two] using R

end NormalityChecker.Phase88Boxes
