module

public import NormalityChecker.Phase104Progression
public import NormalityChecker.Phase104Split
public import NormalityChecker.Phase104LowerSum

/-! Transfer the large-base discrepancy estimate to every base by splitting
the orbit into arithmetic progressions. -/

@[expose] public section
set_option autoImplicit false

open Filter Finset MeasureTheory NormalityChecker.Phase94Fourier

namespace NormalityChecker.Phase104

/-- Uniformity in the integer dilation lets the large-base estimate control
every progression block, hence the lower input for any list of distinct bases. -/
theorem lower_of_large (μ : Measure ℝ) [IsProbabilityMeasure μ] (L : ℕ → ℕ)
    (hinj : ∀ i j : ℕ, 1 ≤ i → 1 ≤ j → L i = L j → i = j)
    (hL2 : ∀ j : ℕ, 1 ≤ j → 2 ≤ L j)
    (A : ℝ) (hA : 0 < A)
    (hl : ∀ᶠ m : ℕ in atTop, ∀ b R : ℕ, Real.exp (6 / 25 * (m : ℝ)) ≤ b → 0 < R →
      μ {x : ℝ | 1 / 2 < radixDiscrepancy b ((R : ℝ) * x) m} ≤
        ENNReal.ofReal (A * (m : ℝ) ^ 2 * Real.exp (-((m : ℝ) * bernoulliRateI (1 / 2))))) :
    Phase102Transfer.LowerInput μ L := by
  apply lowerInput_of_perBase μ L hinj hL2 (4 * A) (by positivity)
  obtain ⟨M, hM⟩ := eventually_atTop.1 hl
  filter_upwards [split_parameters M, eventually_ge_atTop M, eventually_gt_atTop (0 : ℕ)]
    with N hsplit hMN hN
  intro b hb
  rcases le_or_gt (Real.exp (6 / 25 * (N : ℝ))) (b : ℝ) with hlarge | hsmall
  · have h := hM N hMN b 1 hlarge Nat.one_pos
    simp only [Nat.cast_one, one_mul] at h
    refine h.trans (ENNReal.ofReal_le_ofReal ?_)
    rw [mul_assoc A]
    exact mul_le_mul (by linarith : A ≤ 4 * A) (le_add_of_nonneg_right (by positivity))
      (by positivity) (by positivity)
  obtain ⟨d, k, hd, hk, hs, hMk, hblock⟩ := hsplit b hb hsmall
  let S := (range (N + 1) ×ˢ range (N + 1)).filter fun p => k ≤ p.2 ∧ p.2 ≤ 2 * k
  let E (p : ℕ × ℕ) := {x : ℝ |
    1 / 2 < radixDiscrepancy (b ^ d) (((b ^ p.1 : ℕ) : ℝ) * x) p.2}
  have hsub : {x : ℝ | 1 / 2 < radixDiscrepancy b x N} ⊆ ⋃ p ∈ S, E p := by
    intro x hx
    obtain ⟨r, hr, m, hm, hm₁, hm₂, hfail⟩ := progression_failure hd hk hs hx
    refine Set.mem_iUnion₂.mpr ⟨(r, m), mem_filter.mpr
      ⟨mem_product.mpr ⟨mem_range.mpr (Nat.lt_succ_of_le hr),
        mem_range.mpr (Nat.lt_succ_of_le hm)⟩, hm₁, hm₂⟩, ?_⟩
    simpa only [E, Set.mem_ofPred_eq, Nat.cast_pow] using hfail
  have hcard : (S.card : ℝ) ≤ 4 * (N : ℝ) ^ 2 := by
    have hc : S.card ≤ (N + 1) ^ 2 := (card_filter_le _ _).trans_eq (by simp [sq])
    have hn : (N + 1) ^ 2 ≤ 4 * N ^ 2 := by
      rw [show 4 * N ^ 2 = (2 * N) ^ 2 by ring]
      exact Nat.pow_le_pow_left (by omega) _
    exact_mod_cast hc.trans hn
  -- Each block costs at most N² times the decay supplied by the split.
  let C := A * (N : ℝ) ^ 2 * (1 / ((N : ℝ) ^ 10 * (b : ℝ) ^ (101 / 100 : ℝ)))
  calc
    _ ≤ μ (⋃ p ∈ S, E p) := measure_mono hsub
    _ ≤ ∑ p ∈ S, μ (E p) := measure_biUnion_finset_le S E
    _ ≤ ∑ _p ∈ S, ENNReal.ofReal C := by
      refine sum_le_sum fun p hp => ?_
      obtain ⟨hp', hm₁, hm₂⟩ := mem_filter.mp hp
      have hm : p.2 ≤ N := Nat.le_of_lt_succ (mem_range.mp (mem_product.mp hp').2)
      obtain ⟨hbase, hdecay⟩ := hblock p.2 hm₁ hm₂
      refine (hM p.2 (hMk.trans hm₁) (b ^ d) (b ^ p.1) hbase
        (pow_pos (by omega : 0 < b) _)).trans (ENNReal.ofReal_le_ofReal ?_)
      unfold C
      gcongr
    _ = ENNReal.ofReal ((S.card : ℝ) * C) := by
      rw [ENNReal.ofReal_mul (Nat.cast_nonneg _), ENNReal.ofReal_natCast, sum_const,
        nsmul_eq_mul]
    _ ≤ _ := by
      apply ENNReal.ofReal_le_ofReal
      calc
        _ ≤ 4 * (N : ℝ) ^ 2 * C := mul_le_mul_of_nonneg_right hcard (by unfold C; positivity)
        _ = 4 * A * (1 / ((N : ℝ) ^ 6 * (b : ℝ) ^ (101 / 100 : ℝ))) := by
          unfold C
          field_simp
        _ ≤ _ := mul_le_mul_of_nonneg_left (le_add_of_nonneg_left (by positivity)) (by positivity)

end NormalityChecker.Phase104
