module

public import Mathlib.MeasureTheory.Integral.Bochner.Set
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Finite comparison for the restricted weights in GF-745, §6. Indices can
include blocks from both rows. All factors are evaluated on the same sample.
The Fourier estimates for the integrals on the right remain separate inputs.
-/

@[expose] public section
open Finset MeasureTheory

namespace NormalityChecker.Phase105

variable {ι : Type*} [DecidableEq ι]

/-- Telescope using only nonnegative weights and upper brackets.
The implied lower bracket `U i - Δ i` may be negative. -/
theorem signed_bracket_prod (s : Finset ι) (W U Δ : ι → ℝ)
    (h : ∀ i ∈ s, 0 ≤ W i ∧ W i ≤ U i ∧ U i - W i ≤ Δ i) :
    0 ≤ (∏ i ∈ s, U i) - ∏ i ∈ s, W i ∧
    (∏ i ∈ s, U i) - ∏ i ∈ s, W i ≤
      ∑ i ∈ s, Δ i * ∏ j ∈ s.erase i, U j := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    have hs := fun i hi => h i (mem_insert_of_mem (s := s) hi)
    obtain ⟨hW, hWU, hΔ⟩ := h a (mem_insert_self _ _)
    obtain ⟨h₀, h₁⟩ := ih hs
    have hU : 0 ≤ ∏ i ∈ s, U i := prod_nonneg fun i hi => (hs i hi).1.trans (hs i hi).2.1
    rw [prod_insert ha, prod_insert ha, sum_insert ha, erase_insert ha]
    rw [show U a * (∏ i ∈ s, U i) - W a * (∏ i ∈ s, W i) =
        (U a - W a) * (∏ i ∈ s, U i) +
          W a * ((∏ i ∈ s, U i) - ∏ i ∈ s, W i) by ring]
    refine ⟨add_nonneg (mul_nonneg (sub_nonneg.mpr hWU) hU) (mul_nonneg hW h₀),
      add_le_add (mul_le_mul_of_nonneg_right hΔ hU) ?_⟩
    refine (mul_le_mul hWU h₁ h₀ (hW.trans hWU)).trans_eq ?_
    rw [Finset.mul_sum]
    refine sum_congr rfl fun i hi => ?_
    rw [erase_insert_of_ne (ne_of_mem_of_not_mem hi ha).symm,
      prod_insert (notMem_mono (erase_subset _ _) ha), mul_left_comm]

/-- Only the late blocks need marks. Any one violated block suffices, even
when some upper factors vanish. -/
theorem prod_le_marked_sum (s late : Finset ι) (hlate : late ⊆ s)
    (W U Q M : ι → ℝ) (h : ∀ i ∈ s, 0 ≤ W i ∧ W i ≤ U i)
    (hm : ∀ i ∈ late, 0 ≤ Q i ∧ W i * Q i ≤ M i)
    (hbad : ∃ i ∈ late, 1 ≤ Q i) :
    (∏ i ∈ s, W i) ≤ ∑ i ∈ late, M i * ∏ j ∈ s.erase i, U j := by
  obtain ⟨i, hi, hQ⟩ := hbad
  have hw := (h i (hlate hi)).1
  have hM : W i ≤ M i := (le_mul_of_one_le_right hw hQ).trans (hm i hi).2
  calc
    _ = W i * ∏ j ∈ s.erase i, W j := (mul_prod_erase s W (hlate hi)).symm
    _ ≤ M i * ∏ j ∈ s.erase i, U j :=
      mul_le_mul hM (prod_le_prod₀ (fun j hj => (h j (mem_of_mem_erase hj)).1)
        (fun j hj => (h j (mem_of_mem_erase hj)).2))
        (prod_nonneg fun j hj => (h j (mem_of_mem_erase hj)).1) (hw.trans hM)
    _ ≤ ∑ k ∈ late, M k * ∏ j ∈ s.erase k, U j := by
      refine single_le_sum (f := fun k => M k * ∏ j ∈ s.erase k, U j) ?_ hi
      intro k hk
      exact mul_nonneg ((mul_nonneg (h k (hlate hk)).1 (hm k hk).1).trans (hm k hk).2)
        (prod_nonneg fun j hj => (h j (mem_of_mem_erase hj)).1.trans
          (h j (mem_of_mem_erase hj)).2)

variable {Ω : Type*} [MeasurableSpace Ω]

/-- Compare the true weight `E` on `G` with the ordinary upper product.
The losses are single replacements by gaps and by late marks. The constants
`lo` and `hi` allow relative approximation on `G` alone. One can normalize
`E` by the product of ordinary means and each of `W,U,Δ,M` by the corresponding
ordinary mean, leaving `Q` unchanged. No marked mean occurs in a denominator. -/
theorem restricted_integral_comparison (μ : Measure Ω) (G : Set Ω) (hG : MeasurableSet G)
    (s late : Finset ι) (hlate : late ⊆ s) (W U Δ Q M : Ω → ι → ℝ)
    (E : Ω → ℝ) (lo hi : ℝ)
    (h : ∀ᵐ x ∂μ, ∀ i ∈ s, 0 ≤ W x i ∧ W x i ≤ U x i ∧ U x i - W x i ≤ Δ x i)
    (hm : ∀ᵐ x ∂μ, ∀ i ∈ late, 0 ≤ Q x i ∧ W x i * Q x i ≤ M x i)
    (hbad : ∀ᵐ x ∂μ, x ∉ G → ∃ i ∈ late, 1 ≤ Q x i)
    (hgood : ∀ᵐ x ∂μ, x ∈ G →
      lo * E x ≤ ∏ i ∈ s, W x i ∧ (∏ i ∈ s, W x i) ≤ hi * E x)
    (hE : IntegrableOn E G μ) (hU : Integrable (fun x => ∏ i ∈ s, U x i) μ)
    (hΔ : ∀ i ∈ s, Integrable (fun x => Δ x i * ∏ j ∈ s.erase i, U x j) μ)
    (hM : ∀ i ∈ late, Integrable (fun x => M x i * ∏ j ∈ s.erase i, U x j) μ) :
    lo * (∫ x in G, E x ∂μ) ≤ (∫ x, ∏ i ∈ s, U x i ∂μ) ∧
    (∫ x, ∏ i ∈ s, U x i ∂μ) ≤ hi * (∫ x in G, E x ∂μ) +
      (∑ i ∈ s, ∫ x, Δ x i * ∏ j ∈ s.erase i, U x j ∂μ) +
      (∑ i ∈ late, ∫ x, M x i * ∏ j ∈ s.erase i, U x j ∂μ) := by
  have hI := (integrable_indicator_iff hG).2 hE
  have hD := integrable_finsetSum s hΔ
  have hB := integrable_finsetSum late hM
  rw [← integral_indicator hG, ← integral_const_mul, ← integral_const_mul,
    ← integral_finsetSum s hΔ, ← integral_finsetSum late hM,
    ← integral_add (hI.const_mul hi) hD]
  erw [← integral_add ((hI.const_mul hi).add hD) hB]
  constructor
  · apply integral_mono_ae (hI.const_mul lo) hU
    filter_upwards [h, hgood] with x hx hg
    by_cases hxG : x ∈ G
    · rw [Set.indicator_of_mem hxG]
      exact (hg hxG).1.trans (sub_nonneg.mp (signed_bracket_prod s _ _ _ hx).1)
    · rw [Set.indicator_of_notMem hxG, mul_zero]
      exact prod_nonneg fun i hi => (hx i hi).1.trans (hx i hi).2.1
  · apply integral_mono_ae hU (((hI.const_mul hi).add hD).add hB)
    filter_upwards [h, hm, hgood, hbad] with x hx hmx hg hb
    have hgap := (signed_bracket_prod s _ _ _ hx).2
    dsimp only [Pi.add_apply]
    by_cases hxG : x ∈ G
    · rw [Set.indicator_of_mem hxG]
      have hmark : 0 ≤ ∑ i ∈ late, M x i * ∏ j ∈ s.erase i, U x j :=
        sum_nonneg fun i hi => mul_nonneg
          ((mul_nonneg (hx i (hlate hi)).1 (hmx i hi).1).trans (hmx i hi).2)
          (prod_nonneg fun j hj => (hx j (mem_of_mem_erase hj)).1.trans
            (hx j (mem_of_mem_erase hj)).2.1)
      linarith only [hgap, (hg hxG).2, hmark]
    · rw [Set.indicator_of_notMem hxG, mul_zero]
      have hmark := prod_le_marked_sum s late hlate (W x) (U x) (Q x) (M x)
        (fun i hi => ⟨(hx i hi).1, (hx i hi).2.1⟩) hmx (hb hxG)
      linarith only [hgap, hmark]

/-- Blockwise relative errors and explicit integral budgets give a two-sided
bound about a target `Z` (one for normalized factors). Early exact factors
can take `δ i = 0`. The costs of gaps and late marks enter only the lower bound.
The estimates `hordinary`, `hgap` and `hmark` are hypotheses of this finite step. -/
theorem restricted_prod_integral_bounds (μ : Measure Ω) (G : Set Ω) (hG : MeasurableSet G)
    (s late : Finset ι) (hlate : late ⊆ s) (W U Δ Q M E : Ω → ι → ℝ)
    (δ gap mark : ι → ℝ) (Z η : ℝ)
    (h : ∀ᵐ x ∂μ, ∀ i ∈ s, 0 ≤ W x i ∧ W x i ≤ U x i ∧ U x i - W x i ≤ Δ x i)
    (hm : ∀ᵐ x ∂μ, ∀ i ∈ late, 0 ≤ Q x i ∧ W x i * Q x i ≤ M x i)
    (hbad : ∀ᵐ x ∂μ, x ∉ G → ∃ i ∈ late, 1 ≤ Q x i)
    (hδ : ∀ i ∈ s, 0 ≤ δ i ∧ δ i < 1)
    (hgood : ∀ᵐ x ∂μ, x ∈ G → ∀ i ∈ s,
      0 ≤ E x i ∧ |W x i - E x i| ≤ δ i * E x i)
    (hE : IntegrableOn (fun x => ∏ i ∈ s, E x i) G μ)
    (hU : Integrable (fun x => ∏ i ∈ s, U x i) μ)
    (hΔ : ∀ i ∈ s, Integrable (fun x => Δ x i * ∏ j ∈ s.erase i, U x j) μ)
    (hM : ∀ i ∈ late, Integrable (fun x => M x i * ∏ j ∈ s.erase i, U x j) μ)
    (hordinary : |(∫ x, ∏ i ∈ s, U x i ∂μ) - Z| ≤ η)
    (hgap : ∀ i ∈ s, (∫ x, Δ x i * ∏ j ∈ s.erase i, U x j ∂μ) ≤ gap i)
    (hmark : ∀ i ∈ late, (∫ x, M x i * ∏ j ∈ s.erase i, U x j ∂μ) ≤ mark i) :
    (Z - η - (∑ i ∈ s, gap i) - ∑ i ∈ late, mark i) / (∏ i ∈ s, (1 + δ i)) ≤
      (∫ x in G, ∏ i ∈ s, E x i ∂μ) ∧
    (∫ x in G, ∏ i ∈ s, E x i ∂μ) ≤ (Z + η) / ∏ i ∈ s, (1 - δ i) := by
  have hminus : ∀ i ∈ s, 0 < 1 - δ i := fun i hi => sub_pos.mpr (hδ i hi).2
  have hplus : ∀ i ∈ s, 0 < 1 + δ i := fun i hi => add_pos_of_pos_of_nonneg one_pos (hδ i hi).1
  have hc := restricted_integral_comparison μ G hG s late hlate W U Δ Q M
    (fun x => ∏ i ∈ s, E x i) (∏ i ∈ s, (1 - δ i)) (∏ i ∈ s, (1 + δ i))
    h hm hbad (by
      filter_upwards [h, hgood] with x hx hg
      intro hxG
      rw [← prod_mul_distrib, ← prod_mul_distrib]
      constructor
      · refine prod_le_prod₀ (fun i hi => mul_nonneg (hminus i hi).le (hg hxG i hi).1)
          (fun i hi => ?_)
        linarith only [(abs_le.mp (hg hxG i hi).2).1]
      · refine prod_le_prod₀ (fun i hi => (hx i hi).1) (fun i hi => ?_)
        linarith only [(abs_le.mp (hg hxG i hi).2).2]) hE hU hΔ hM
  obtain ⟨hl, hu⟩ := abs_le.mp hordinary
  constructor
  · apply (div_le_iff₀' (prod_pos hplus)).2
    linarith only [hl, hc.2, sum_le_sum hgap, sum_le_sum hmark]
  · apply (le_div_iff₀' (prod_pos hminus)).2
    linarith only [hu, hc.1]

omit [DecidableEq ι] in
/-- The unweighted bad event uses standalone upper bounds `V` for the marks,
so its estimate can have a different error scale from the product comparison. -/
theorem measureReal_compl_le_mark_sum (μ : Measure Ω) [IsFiniteMeasure μ]
    (G : Set Ω) (hG : MeasurableSet G) (late : Finset ι) (Q V : Ω → ι → ℝ)
    (h : ∀ᵐ x ∂μ, ∀ i ∈ late, 0 ≤ Q x i ∧ Q x i ≤ V x i)
    (hbad : ∀ᵐ x ∂μ, x ∉ G → ∃ i ∈ late, 1 ≤ Q x i)
    (hV : ∀ i ∈ late, Integrable (fun x => V x i) μ) :
    μ.real Gᶜ ≤ ∑ i ∈ late, ∫ x, V x i ∂μ := by
  rw [← integral_indicator_one hG.compl, ← integral_finsetSum late hV]
  apply integral_mono_ae ((integrable_const _).indicator hG.compl) (integrable_finsetSum late hV)
  filter_upwards [h, hbad] with x hx hb
  have hv : ∀ i ∈ late, 0 ≤ V x i := fun i hi => (hx i hi).1.trans (hx i hi).2
  by_cases hxG : x ∈ Gᶜ
  · rw [Set.indicator_of_mem hxG]
    obtain ⟨i, hi, hiQ⟩ := hb hxG
    exact (hiQ.trans (hx i hi).2).trans (single_le_sum hv hi)
  · rw [Set.indicator_of_notMem hxG]
    exact sum_nonneg hv

end NormalityChecker.Phase105
