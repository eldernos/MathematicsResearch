module

public import NormalityChecker.Phase102Transfer

/-!
# Summing the one-base bounds at tolerance one half

The exponential term pays for the entire floor prefix. The second term is
summed over the distinct bases in that prefix, uniformly in its length.
-/

@[expose] public section
set_option autoImplicit false

open Filter MeasureTheory
open NormalityChecker.Phase94Fourier NormalityChecker.Phase102Transfer

namespace NormalityChecker.Phase104

/-- A uniform eventual one-base estimate implies the subcritical summability input
for every fixed list of distinct bases indexed from one. -/
theorem lowerInput_of_perBase (μ : Measure ℝ) [IsProbabilityMeasure μ] (L : ℕ → ℕ)
    (hinj : ∀ i j : ℕ, 1 ≤ i → 1 ≤ j → L i = L j → i = j)
    (hL2 : ∀ j : ℕ, 1 ≤ j → 2 ≤ L j)
    (A : ℝ) (hA : 0 ≤ A)
    (hbound : ∀ᶠ N : ℕ in atTop, ∀ b : ℕ, 2 ≤ b →
      μ {x | 1 / 2 < radixDiscrepancy b x N} ≤
        ENNReal.ofReal (A * ((N : ℝ) ^ 2 * Real.exp (-((N : ℝ) * bernoulliRateI (1 / 2))) +
          1 / ((N : ℝ) ^ 6 * (b : ℝ) ^ (101 / 100 : ℝ))))) :
    LowerInput μ L := by
  intro q _ hq
  let r := Real.exp ((q : ℝ) - bernoulliRateI (1 / 2))
  have hr : ‖r‖ < 1 := by
    rw [Real.norm_eq_abs, abs_of_pos (Real.exp_pos _)]
    exact Real.exp_lt_one_iff.mpr (sub_neg.mpr hq)
  let w := fun b : ℕ => 1 / (b : ℝ) ^ (101 / 100 : ℝ)
  have hw : Summable w := Real.summable_one_div_nat_rpow.mpr (by norm_num)
  have hw0 (b : ℕ) : 0 ≤ w b := by unfold w; positivity
  let W := fun N : ℕ => A * ((N : ℝ) ^ 2 * r ^ N + 1 / (N : ℝ) ^ 6 * ∑' b, w b)
  have hW : Summable W :=
    ((summable_pow_mul_geometric_of_norm_lt_one 2 hr).add
      ((Real.summable_one_div_nat_pow (p := 6)).mpr (by decide) |>.mul_right (∑' b, w b))).mul_left A
  -- Use the actual failure probabilities so the finitely many initial times need no estimate.
  let P := fun N => (μ (extremeFailure L q N)).toReal
  have hP : Summable P := by
    apply Summable.of_norm_bounded_eventually hW
    rw [Nat.cofinite_eq_atTop]
    filter_upwards [hbound] with N hN
    let J := Finset.Icc 1 ⌊Real.exp ((q : ℝ) * N)⌋₊
    let S := J.image L
    have hcard : (S.card : ℝ) ≤ Real.exp ((q : ℝ) * N) := by
      have hJ : Set.InjOn L ↑J := fun i hi j hj =>
        hinj i j (Finset.mem_Icc.mp hi).1 (Finset.mem_Icc.mp hj).1
      rw [show S.card = J.card from Finset.card_image_of_injOn hJ]
      simp only [J, Nat.card_Icc, Nat.add_sub_cancel]
      exact Nat.floor_le (Real.exp_pos _).le
    let E := fun b => {x | 1 / 2 < radixDiscrepancy b x N}
    have hsub : extremeFailure L q N ⊆ ⋃ b ∈ S, E b := by
      rintro x ⟨j, hj, hjN, hx⟩
      exact Set.mem_iUnion₂.mpr ⟨L j, Finset.mem_image_of_mem L
        (Finset.mem_Icc.mpr ⟨hj, hjN⟩), hx⟩
    let T := (N : ℝ) ^ 2 * Real.exp (-((N : ℝ) * bernoulliRateI (1 / 2)))
    let B := fun b => A * (T + 1 / (N : ℝ) ^ 6 * w b)
    have hB (b : ℕ) (_ : b ∈ S) : 0 ≤ B b := by
      dsimp [B, T, w]
      positivity
    have hμ : μ (extremeFailure L q N) ≤ ENNReal.ofReal (∑ b ∈ S, B b) := by
      rw [ENNReal.ofReal_sum_of_nonneg hB]
      refine (measure_mono hsub).trans ((measure_biUnion_finset_le S E).trans
        (Finset.sum_le_sum ?_))
      intro b hb
      obtain ⟨j, hj, rfl⟩ := Finset.mem_image.mp hb
      dsimp [B, w]
      rw [one_div_mul_one_div]
      exact hN (L j) (hL2 j (Finset.mem_Icc.mp hj).1)
    rw [Real.norm_eq_abs, abs_of_nonneg ENNReal.toReal_nonneg]
    refine (ENNReal.toReal_le_of_le_ofReal (Finset.sum_nonneg hB) hμ).trans ?_
    simp only [B, ← Finset.mul_sum, Finset.sum_add_distrib, Finset.sum_const, nsmul_eq_mul]
    refine mul_le_mul_of_nonneg_left (add_le_add ?_ ?_) hA
    · calc
        (S.card : ℝ) * T ≤ Real.exp ((q : ℝ) * N) * T :=
          mul_le_mul_of_nonneg_right hcard (by unfold T; positivity)
        _ = (N : ℝ) ^ 2 * r ^ N := by
          unfold T r
          rw [mul_left_comm, ← Real.exp_add, ← Real.exp_nat_mul]
          congr 2
          ring
    · exact mul_le_mul_of_nonneg_left (hw.sum_le_tsum S fun b _ => hw0 b) (by positivity)
  refine ⟨fun N => ENNReal.ofReal (P N), ?_, fun N => ?_⟩
  · rw [← ENNReal.ofReal_tsum_of_nonneg (fun _ => ENNReal.toReal_nonneg) hP]
    exact ENNReal.ofReal_ne_top
  · exact (ENNReal.ofReal_toReal (measure_ne_top μ _)).symm.le

end NormalityChecker.Phase104
