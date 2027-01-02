module

public import NormalityChecker.BinaryDiscrepancy

/-! Binary changes wholly inside a prefix and the distance of its shifts to zero. -/
@[expose] public section
open Finset
namespace NormalityChecker.Phase105

noncomputable def radius (x : ℝ) (n : ℕ) : ℝ :=
  min (shift 2 x n) (1 - shift 2 x n)

/-- T starts inspect T+1 fractional digits for T positive. -/
noncomputable def changes (x : ℝ) (T : ℕ) : ℕ :=
  ((range T).filter (fun n => binaryBit x n ≠ binaryBit x (n+1))).card

private theorem radius_bounds (x : ℝ) (n : ℕ) :
    0 ≤ radius x n ∧ radius x n ≤ 1/2 := by
  have h : 0 ≤ shift 2 x n := Int.fract_nonneg _
  have u : shift 2 x n < 1 := Int.fract_lt_one _
  unfold radius
  refine ⟨le_min h (by linarith), min_le_iff.mpr ?_⟩
  by_cases t : shift 2 x n ≤ 1/2
  · exact Or.inl t
  · exact Or.inr (by linarith)

private theorem step (x : ℝ) (n : ℕ) :
    let c : ℝ := if binaryBit x n ≠ binaryBit x (n+1) then 1 else 0
    c/4 ≤ radius x n ∧ 2 * radius x n ≤ radius x (n+1) + c := by
  dsimp only
  split_ifs with h
  · obtain ⟨h₁,h₂⟩ := (transition_iff_bits x n).mpr h
    refine ⟨le_min h₁ (by linarith), ?_⟩
    linarith [(radius_bounds x n).2, (radius_bounds x (n+1)).1]
  · refine ⟨by simpa using (radius_bounds x n).1, ?_⟩
    rw [← transition_iff_bits] at h
    unfold radius
    rw [binary_shift_step, add_zero]
    split_ifs with s
    · have t : shift 2 x n < 1/4 := by
        by_contra! w
        exact h ⟨w,by linarith⟩
      have m := min_le_left (shift 2 x n) (1 - shift 2 x n)
      exact le_min (by linarith) (by linarith)
    · have t : 3/4 ≤ shift 2 x n := by
        by_contra! w
        exact h ⟨by linarith,w⟩
      have m := min_le_right (shift 2 x n) (1 - shift 2 x n)
      exact le_min (by linarith) (by linarith)

/-- One unit of boundary cost for the last, possibly unfinished, run. -/
theorem run_charge (x : ℝ) (N : ℕ) :
    (changes x (N-1) : ℝ) / 4 ≤ ∑ n ∈ range N, radius x n ∧
    ∑ n ∈ range N, radius x n ≤ (changes x (N-1) : ℝ) + 1 := by
  cases N with
  | zero => simp [changes]
  | succ m =>
    have aux : (changes x m : ℝ) / 4 ≤ ∑ n ∈ range m, radius x n ∧
        ∑ n ∈ range m, radius x n ≤ (changes x m : ℝ) + radius x m - radius x 0 := by
      induction m with
      | zero => simp [changes]
      | succ k ih =>
        have e : (changes x (k+1) : ℝ) = (changes x k : ℝ) +
            (if binaryBit x k ≠ binaryBit x (k+1) then 1 else 0) := by
          unfold changes
          rw [range_add_one, filter_insert]
          split_ifs <;> simp
        obtain ⟨hl,hu⟩ := step x k
        rw [sum_range_succ, e]
        constructor <;> linarith [ih.1, ih.2]
    rw [Nat.succ_sub_one, sum_range_succ]
    constructor <;> linarith [aux.1, aux.2, (radius_bounds x m).1, (radius_bounds x m).2,
      (radius_bounds x 0).1]

end NormalityChecker.Phase105
