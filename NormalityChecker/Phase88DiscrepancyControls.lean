module

public import NormalityChecker.Phase88DiscrepancyTransfer

/-! # Exact boundary and parity controls for Phase 88 -/

@[expose] public section

namespace NormalityChecker.Phase88Discrepancy

open Finset SharpTranslation
open SimpleNormalityKernel (distInt)

/-- A wrapped arc of length one half starts at three quarters. It contains zero
and excludes one quarter. The complementary arc has the opposite convention. -/
theorem wrapped_dyadic_control :
    Int.fract ((0 : ℝ) - 3/4) < 1/2 ∧
      ¬ Int.fract ((1/4 : ℝ) - 3/4) < 1/2 ∧
      ¬ Int.fract ((0 : ℝ) - (3/4 + 1/2)) < 1 - 1/2 ∧
      Int.fract ((1/4 : ℝ) - (3/4 + 1/2)) < 1 - 1/2 := by
  have h₀ : Int.fract ((0 : ℝ) - 3/4) = 1/4 := by
    rw [show (0 : ℝ) - 3/4 = 1/4 + ((-1 : ℤ) : ℝ) by norm_num, Int.fract_add_intCast]
    exact Int.fract_eq_self.mpr (by norm_num)
  have h₁ : Int.fract ((1/4 : ℝ) - 3/4) = 1/2 := by
    rw [show (1/4 : ℝ) - 3/4 = 1/2 + ((-1 : ℤ) : ℝ) by norm_num, Int.fract_add_intCast]
    exact Int.fract_eq_self.mpr (by norm_num)
  rw [mem_complementArc_iff (by norm_num : (0 : ℝ) ≤ 1/2) (by norm_num),
    mem_complementArc_iff (by norm_num : (0 : ℝ) ≤ 1/2) (by norm_num), h₀, h₁]
  norm_num

theorem degenerate_arc_control (u : ℕ → ℝ) (a : ℝ) (N : ℕ) :
    arcCount u a 0 N = 0 ∧ arcCount u a 1 N = N := by
  classical
  have h : ∀ z : ℝ, ¬ Int.fract z < 0 := fun z => not_lt.mpr (Int.fract_nonneg z)
  simp [arcCount, h, Int.fract_lt_one]

/-- A heavily occupied short arc can be centered away from zero. The ternary
orbit of one half stays at one half, inside this arc and outside its complement. -/
theorem ternary_short_arc_away_from_zero (N : ℕ) :
    arcCount (shift 3 (1/2)) (1/2) (1/16) N = N ∧
      ¬ Int.fract ((0 : ℝ) - 1/2) < 1/16 := by
  have hlift (i : ℕ) : ∃ k : ℤ, (3 : ℝ) ^ i * (1/2) = 1/2 + (k : ℝ) := by
    induction i with
    | zero => exact ⟨0, by norm_num⟩
    | succ i ih =>
      obtain ⟨k, hk⟩ := ih
      refine ⟨1 + 3 * k, ?_⟩
      rw [pow_succ, mul_right_comm, hk]
      push_cast
      ring
  have hin (i : ℕ) : Int.fract (shift 3 (1/2) i - (1/2)) < 1/16 := by
    obtain ⟨k, hk⟩ := hlift i
    change Int.fract (Int.fract ((3 : ℝ) ^ i * (1/2)) - (1/2)) < 1/16
    rw [hk, Int.fract_add_intCast,
      Int.fract_eq_self.mpr (by norm_num : (0 : ℝ) ≤ 1/2 ∧ (1/2 : ℝ) < 1),
      sub_self, Int.fract_zero]
    norm_num
  have hz : Int.fract ((0 : ℝ) - 1/2) = 1/2 := by
    rw [show (0 : ℝ) - 1/2 = 1/2 + ((-1 : ℤ) : ℝ) by norm_num, Int.fract_add_intCast]
    exact Int.fract_eq_self.mpr (by norm_num)
  refine ⟨?_, by rw [hz]; norm_num⟩
  classical
  have he : ((range N).filter fun i => Int.fract (shift 3 (1/2) i - (1/2)) < 1/16) = range N :=
    filter_true_of_mem fun i _ => hin i
  rw [arcCount, he, card_range]

/-- Alternation attains the pair count at either parity. Counting only one
outside point in the even case would miss a factor of two here. -/
theorem parity_control :
    ((range 4).filter fun j => j % 2 = 1).card = 2 ∧
      ((range 5).filter fun j => j % 2 = 1).card = 2 := by decide

/-- The window `[2,4)` contains no term of `1,5,9,…`. Extraction still
charges the terminal wait against the first crossing gap. -/
theorem empty_extraction_control :
    Real.log (4 : ℝ) - Real.log (2 : ℝ) ≤ Real.log 5 := by
  let n (j : ℕ) := 1 + 4 * j
  have hn : StrictMono n := by intro i j hij; dsimp [n]; omega
  have hE (j : ℕ) : gapExcess n (Real.log 5) j ≤ 0 := by
    unfold gapExcess
    apply sum_nonpos
    intro i _
    have hni : (0 : ℝ) < n i := by exact_mod_cast (show 0 < n i by dsimp [n]; omega)
    have hnext : (n (i + 1) : ℝ) ≤ 5 * n i := by
      push_cast [n]
      linarith [Nat.cast_nonneg (α := ℝ) i]
    have hlog := Real.log_le_log
      (show (0 : ℝ) < n (i + 1) by exact_mod_cast (show 0 < n (i + 1) by dsimp [n]; omega))
      hnext
    rw [Real.log_mul (by norm_num) hni.ne'] at hlog
    exact max_le le_rfl (by linarith only [hlog])
  obtain ⟨J, t, ht, hPt, _, hfit, hcost⟩ := exists_spaced_of_gapExcess
    (P := 2) (N := 4) (K := 1) hn (by decide) (by decide) (by decide) (by decide)
    (Real.log_nonneg (by norm_num)) hE
  have hJ : J = 0 := by
    by_contra! hj
    obtain ⟨i, hi⟩ := ht 0
    have hlo := hPt 0
    have hhi := hfit 0 (by omega)
    dsimp [n] at hi
    omega
  simpa [hJ] using hcost

/-- Three binary positions precede a hit at 3 for `x = 1/16`. The following
position has zero displacement. The odd window contributes one counted pair. -/
theorem binary_single_spike_control :
    displacement 2 (1/16) 3 = 1/2 ∧ displacement 2 (1/16) 4 = 0 ∧
      ¬ Int.fract (shift 2 (1/16) 0 - 1/16) ≥ 1/32 ∧
      (1/4 : ℝ) ≤ (8 : ℝ) * (1 - radixDiscrepancy 2 (1/16) 8) := by
  have h₃ : displacement 2 (1/16) 3 = 1/2 := by
    unfold displacement distInt
    rw [show ((2 : ℕ) : ℝ) ^ 3 * ((((2 : ℕ) : ℝ) - 1) * (1/16)) = 1/2 by norm_num,
      Int.fract_eq_self.mpr (by norm_num : (0 : ℝ) ≤ 1/2 ∧ (1/2 : ℝ) < 1)]
    norm_num
  have h₄ : displacement 2 (1/16) 4 = 0 := by
    unfold displacement distInt
    rw [show ((2 : ℕ) : ℝ) ^ 4 * ((((2 : ℕ) : ℝ) - 1) * (1/16)) = ((1 : ℤ) : ℝ) by norm_num,
      Int.fract_intCast]
    norm_num
  refine ⟨h₃, h₄, ?_, ?_⟩
  · unfold shift
    rw [pow_zero, one_mul, Int.fract_eq_self.mpr (by norm_num : (0 : ℝ) ≤ 1/16 ∧ (1/16 : ℝ) < 1),
      sub_self, Int.fract_zero]
    norm_num
  · have h := radix_deficit_of_spaced_hits (b := 2) (N := 8) (K := 3) (J := 1)
      (x := 1/16) (c := 1/2) (s := fun i => 3 * i) (by decide) (by decide) (by norm_num)
      (by intro i; omega) (by intro i hi; omega)
      (by
        intro i hi
        have hi₀ : i = 0 := by omega
        simpa [hi₀] using h₃.ge)
    norm_num at h
    exact h

end NormalityChecker.Phase88Discrepancy
