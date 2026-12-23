module

public import NormalityChecker.Phase89SparseDistance

@[expose] public section

namespace NormalityChecker.Phase89Sparse

/-- The smallest dyadic step has a central mismatch and no nonzero lattice
neighbors inside its open window. At displacement one both digits are zero. -/
theorem unit_step_control :
    gridBit 3 3 ≠ gridBit 3 6 ∧ gridBit 3 4 = gridBit 3 7 := by
  constructor
  · exact fun h => ((gridBit_eq_iff (q := 3) (t := 0) (by decide) 0 0 (by norm_num)).1
      (by norm_num at h ⊢; exact h)) rfl
  · have h := (gridBit_eq_iff (q := 3) (t := 1) (by decide) 0 0 (by norm_num)).2 (by decide)
    norm_num at h
    exact h

/-- At a negative lattice displacement the grid digits agree. At the right
endpoint of the open window there is another mismatch. -/
theorem signed_and_endpoint_control :
    gridBit 3 3 = gridBit 3 9 ∧ gridBit 3 6 ≠ gridBit 3 9 := by
  constructor
  · have h := (gridBit_eq_iff (q := 3) (t := -3) (by decide) 0 1 (by norm_num)).2 (by decide)
    norm_num at h
    exact h
  · have h2 : padicValInt 2 2 = 1 := (center_valuations 0 0).2
    have h3 := valuation_add_of_abs_lt (a := 2) (s := 1) (k := 1)
      (by decide) (by decide) (by norm_num)
    change padicValInt 2 3 = padicValInt 2 1 at h3
    norm_num [gridBit, h2]
    rw [h3]
    norm_num

/-- For `1/8`, the windows at shifts 1 and 4 read `0100` and `0000`.
They exclude the threshold `2⁻¹⁰` for multiplier 1 at shift 0. -/
theorem dyadic_mismatch_control (z : ℤ) :
    (2 : ℝ) ^ (-10 : ℝ) < |(1 / 8 : ℝ) - z| := by
  have h := not_near_of_sparse_window (x := 1 / 8) (T := 10)
    (D := 1) (v := 0) (a := 1) (q := 3) (k := 0) (w := 3)
    (origin := 0) (size := 8) (n := 0) (by decide) (by norm_num) (by norm_num)
    (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by
      intro p hp hsize
      have h2 : padicValInt 2 2 = 1 := (center_valuations 0 0).2
      interval_cases p <;>
        norm_num [binaryDigit, shift, Int.fract, -Int.self_sub_floor, gridBit, h2]) z
  simpa using h

/-- Keeping every grid point at spacing 3 gives the periodic binary word
`001001…` for `1/7`. Its paired windows agree everywhere, and multiplier 7
has exact integer approximations at every shift. -/
theorem defect_removed_control (v s i : ℕ) :
    binaryDigit (1 / 7) (s + i) = binaryDigit (1 / 7) (s + 3 + i) ∧
      (7 : ℝ) * (2 : ℝ) ^ v * (1 / 7 : ℝ) = ((2 : ℤ) ^ v : ℤ) := by
  have hperiod (j : ℕ) : shift 2 (1 / 7) (j + 3) = shift 2 (1 / 7) j := by
    change Int.fract ((2 : ℝ) ^ (j + 3) * (1 / 7)) = Int.fract ((2 : ℝ) ^ j * (1 / 7))
    rw [show (2 : ℝ) ^ (j + 3) * (1 / 7) =
        (2 : ℝ) ^ j * (1 / 7) + (((2 : ℤ) ^ j : ℤ) : ℝ) by
      push_cast
      rw [pow_add]
      ring]
    exact Int.fract_add_intCast _ _
  constructor
  · unfold binaryDigit
    rw [show s + 3 + i = s + i + 3 by omega, hperiod]
  · push_cast
    ring

end NormalityChecker.Phase89Sparse
