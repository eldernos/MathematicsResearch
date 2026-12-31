module

public import NormalityChecker.Phase101QuarticFejer
public import NormalityChecker.Phase101QuarticLinear
public import NormalityChecker.Phase101QuarticHeight

/-! Polynomial fourth-power returns and a single short base for each horizon. -/
@[expose] public section
set_option autoImplicit false
namespace NormalityChecker.Phase101
open Phase93Range Phase96Cost Phase98Quadratic Phase101QuarticHeight

theorem polynomial_return {α : ℝ} (ha : Irrational α) {s p : ℤ}
    (hp : α * (s - α) = p) :
    ∃ C d : ℕ, ∀ N : ℕ, 1 ≤ N → ∃ q : ℕ, 1 ≤ q ∧ q ≤ C * N ^ d ∧
      0 < Int.fract (α * (q : ℝ) ^ 4) ∧
      Int.fract (α * (q : ℝ) ^ 4) < 1 / (32 * (N : ℝ)) := by
  obtain ⟨C, hc⟩ := exists_nat_gt (|(s:ℝ) - α - α| + 1)
  have hc' : 1 ≤ C := by
    exact_mod_cast (show (1:ℝ) ≤ C by linarith [abs_nonneg ((s:ℝ) - α - α)])
  have sep := fun m hm => separation ha (ha.intCast_sub s) (by ring : α + (s - α) = s)
    hp hc (m := m) hm
  have hw (x : ℝ) : wave x = phase x := by unfold wave phase; congr 1; ring
  obtain ⟨A, d, h⟩ := quartic_sums (α := α) (C := C) (by
    intro m L hm
    simp_rw [hw]
    exact linear_sums hc' sep m L hm)
  refine ⟨A * 4096 ^ d, 2 * d, ?_⟩
  intro N hN
  obtain ⟨L, hL, hcap, hs⟩ := h (4096 * N ^ 2) (by have : 0 < N := hN; exact Nat.succ_le_of_lt (by positivity))
  obtain ⟨n, hn, hhit⟩ := fejer_hit hN rfl hL (fun i => α * ((i:ℝ)+1)^4) hs
  refine ⟨n+1, by omega, ?_, by simpa only [Nat.cast_add, Nat.cast_one] using hhit⟩
  rw [pow_mul, mul_assoc, ← mul_pow]
  exact (Nat.succ_le_of_lt hn).trans hcap

theorem sqrt_two_return :
    ∃ C d : ℕ, ∀ N : ℕ, 1 ≤ N → ∃ q : ℕ, 1 ≤ q ∧ q ≤ C * N ^ d ∧
      0 < Int.fract (-12 * (Real.sqrt 2) * (q : ℝ) ^ 4) ∧
      Int.fract (-12 * (Real.sqrt 2) * (q : ℝ) ^ 4) < 1 / (32 * (N : ℝ)) := by
  have hx := irrational_sqrt_two
  apply polynomial_return (s := 0) (p := -288)
  · simpa using hx.intCast_mul (by decide : (-12 : ℤ) ≠ 0)
  · norm_num
    nlinarith [Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)]

theorem sqrt_two_bounded :
    ∃ K : ℕ, ∀ N : ℕ, 5 ≤ N → ∃ b : ℕ, 2 ≤ b ∧
      bitLen b ≤ K * N ^ 2 * (1 + Nat.clog 2 (N + 1)) ∧
      3 / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy b (Real.sqrt 2) N :=
  sqrt_two_steered_height_of_polynomial_return sqrt_two_return

theorem phi_return :
    ∃ C d : ℕ, ∀ N : ℕ, 1 ≤ N → ∃ q : ℕ, 1 ≤ q ∧ q ≤ C * N ^ d ∧
      0 < Int.fract (-12 * phi * (q : ℝ) ^ 4) ∧
      Int.fract (-12 * phi * (q : ℝ) ^ 4) < 1 / (32 * (N : ℝ)) := by
  have hi : Irrational (Real.sqrt 5) := by
    simpa using (irrational_sqrt_natCast_iff (n := 5)).mpr (by
      rintro ⟨k, hk⟩
      rcases le_or_gt k 2 with h | h
      · nlinarith
      · nlinarith [show 3 ≤ k by omega])
  have hx : Irrational phi := by
    simpa [phi] using (hi.natCast_add 1).div_natCast (by decide : (2 : ℕ) ≠ 0)
  apply polynomial_return (s := -12) (p := -144)
  · simpa using hx.intCast_mul (by decide : (-12 : ℤ) ≠ 0)
  · norm_num [phi]
    nlinarith [Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 5)]

theorem phi_bounded :
    ∃ K : ℕ, ∀ N : ℕ, 5 ≤ N → ∃ b : ℕ, 2 ≤ b ∧
      bitLen b ≤ K * N ^ 2 * (1 + Nat.clog 2 (N + 1)) ∧
      3 / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy b phi N :=
  phi_steered_height_of_polynomial_return phi_return

end NormalityChecker.Phase101
