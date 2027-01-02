module

public import NormalityChecker.Phase104Forcing

/-! A finite cover for half-discrepancy failure by shifted suffix counts. -/

@[expose] public section
noncomputable section
set_option autoImplicit false
open Finset MeasureTheory NormalityChecker.Phase103
open NormalityChecker.Phase93Range NormalityChecker.Phase94Fourier
open scoped Classical
namespace NormalityChecker.Phase104

private lemma arcHit_of_circular {o v z : ℝ} (ho : o ∈ Set.Ico (0 : ℝ) 1)
    (h : inCircularArc o v (Int.fract z)) : arcHit v (z - o) := by
  refine ⟨Int.fract_nonneg _, ?_⟩
  rw [← Int.fract_fract_sub_fract, Int.fract_eq_self.mpr ho]
  obtain ⟨ho₀, ho₁⟩ := ho
  have hz₀ := Int.fract_nonneg z
  have hz₁ := Int.fract_lt_one z
  unfold inCircularArc at h
  by_cases hzo : o ≤ Int.fract z
  · rw [Int.fract_eq_self.mpr ⟨by linarith, by linarith⟩]
    split at h <;> grind
  · rw [← Int.fract_add_intCast (Int.fract z - o) 1, Int.cast_one,
      Int.fract_eq_self.mpr ⟨by linarith, by linarith⟩]
    split at h <;> grind

private lemma full_count_le {o : ℝ} (ho : o ∈ Set.Ico (0 : ℝ) 1)
    (v y : ℝ) (n b : ℕ) :
    blockArcCount b y o v 0 (n + 2) ≤
      countHits v (fun i : Fin n => (b : ℝ) ^ (i.val + 2) * y - o) + 2 := by
  have hs := (card_filter_range_split_prefix (fun j => inCircularArc o v (shift b y j))
    (show 2 ≤ n + 2 by omega)).2.2
  simp only [Nat.add_sub_cancel] at hs
  simp only [blockArcCount, zero_add]
  refine hs.trans (Nat.add_le_add_right ?_ 2)
  rw [card_filter, ← Fin.sum_univ_eq_sum_range, countHits, card_filter]
  refine sum_le_sum fun i _ => ?_
  split
  · rename_i h
    rw [Nat.add_comm 2] at h
    exact le_of_eq (ite_eq_left (arcHit_of_circular ho h)).symm
  · exact Nat.zero_le _

/-- Round the full orbit to a grid of mesh 1/(2N). The excess loses at most
two hits on rounding and two more on dropping the initial shifts. -/
theorem measure_radixDiscrepancy_gt_half_of_covering (μ : Measure ℝ) [IsProbabilityMeasure μ]
    {n b L : ℕ} {A : ℝ} (hn : 100 ≤ n) (hA : 0 ≤ A)
    (hcover : ∀ o v : ℝ, 0 < v → v < 1 →
      μ {x : ℝ | covering n v ≤
        countHits v (fun i : Fin n => (b : ℝ) ^ (i.val + 2) * ((L : ℝ) * x) - o)} ≤
          ENNReal.ofReal A) :
    μ {x : ℝ | 1 / 2 < radixDiscrepancy b ((L : ℝ) * x) (n + 2)} ≤
      ENNReal.ofReal ((2 * ((n : ℝ) + 2)) ^ 2 * A) := by
  let g := 2 * (n + 2)
  let d : ℝ := 1 / 2 - 2 / ((n : ℝ) + 2)
  have hg : 1 ≤ g := by unfold g; omega
  have hg₀ : 0 < (g : ℝ) := by exact_mod_cast (show 0 < g from hg)
  have hN : 0 < (n : ℝ) + 2 := by positivity
  have hd : 0 < d := by
    unfold d
    rw [sub_pos, div_lt_iff₀ hN]
    linarith [show (100 : ℝ) ≤ n by exact_mod_cast hn]
  have hgap : 2 / (g : ℝ) < 1 / 2 - 0 - d := by
    unfold g d
    push_cast
    field_simp
    linarith
  let S := (range g ×ˢ range g).filter fun p => 1 ≤ p.2
  let E (p : ℕ × ℕ) := {x : ℝ | covering n (p.2 / (g : ℝ)) ≤
    countHits (p.2 / (g : ℝ)) (fun i : Fin n =>
      (b : ℝ) ^ (i.val + 2) * ((L : ℝ) * x) - p.1 / (g : ℝ))}
  have hsub : {x : ℝ | 1 / 2 < radixDiscrepancy b ((L : ℝ) * x) (n + 2)} ⊆
      ⋃ p ∈ S, E p := by
    intro x hx
    obtain ⟨i, hi, k, hk, hk₁, _, hfull, _⟩ :=
      exists_retained_gridArc_of_radixDiscrepancy_gt hg (show 0 < n + 2 by omega)
        hd (le_refl 0) (by simp) hgap hx
    refine Set.mem_iUnion₂.mpr ⟨(i, k), mem_filter.mpr
      ⟨mem_product.mpr ⟨mem_range.mpr hi, mem_range.mpr hk⟩, hk₁⟩, ?_⟩
    have ho : (i : ℝ) / g ∈ Set.Ico (0 : ℝ) 1 :=
      ⟨by positivity, (div_lt_one hg₀).mpr (by exact_mod_cast hi)⟩
    have hc := (Nat.cast_le (α := ℝ)).mpr
      (full_count_le ho ((k : ℝ) / g) ((L : ℝ) * x) n b)
    change covering n ((k : ℝ) / g) ≤ countHits ((k : ℝ) / g)
      (fun j : Fin n => (b : ℝ) ^ (j.val + 2) * ((L : ℝ) * x) - (i : ℝ) / g)
    rw [covering, Nat.ceil_le]
    unfold d at hfull
    push_cast at hc hfull
    rw [← add_sub_assoc, mul_sub, mul_div_cancel₀ _ hN.ne'] at hfull
    linarith only [hc, hfull]
  calc
    _ ≤ μ (⋃ p ∈ S, E p) := measure_mono hsub
    _ ≤ ∑ p ∈ S, μ (E p) := measure_biUnion_finset_le S E
    _ ≤ ∑ _p ∈ S, ENNReal.ofReal A := by
      refine sum_le_sum fun p hp => ?_
      obtain ⟨hp', hk⟩ := mem_filter.mp hp
      have hk₀ : 0 < (p.2 : ℝ) := by exact_mod_cast (show 0 < p.2 from hk)
      have hk₁ := mem_range.mp (mem_product.mp hp').2
      exact hcover _ _ (div_pos hk₀ hg₀) ((div_lt_one hg₀).mpr (by exact_mod_cast hk₁))
    _ = ENNReal.ofReal ((S.card : ℝ) * A) := by
      rw [ENNReal.ofReal_mul (Nat.cast_nonneg _), ENNReal.ofReal_natCast, sum_const,
        nsmul_eq_mul]
    _ ≤ _ := by
      apply ENNReal.ofReal_le_ofReal
      refine mul_le_mul_of_nonneg_right ?_ hA
      have hs : S.card ≤ g ^ 2 := (card_filter_le _ _).trans_eq (by simp [sq])
      unfold g at hs
      exact_mod_cast hs

end NormalityChecker.Phase104
end
