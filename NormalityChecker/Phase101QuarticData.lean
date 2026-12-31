module

public import NormalityChecker.Phase101QuarticClosure

/-! Quartic steering for irrational targets with norm minus one unit data. -/
@[expose] public section
set_option autoImplicit false
namespace NormalityChecker.Phase101
open Phase93Range Phase96Cost Phase101QuarticHeight

variable {x : ℝ}

-- The first two traces determine the norm after clearing the discriminant.
private theorem trace_norm (D : Phase99Mixed.NormNegOneUnitData x) :
    ((D.t₁ : ℝ) ^ 2 + 4) * (D.A * x) * (D.trAx 0 - D.A * x) =
      (D.trAx 0 : ℝ) ^ 2 + D.t₁ * (D.trAx 0 : ℝ) * D.trAx 1 - (D.trAx 1 : ℝ) ^ 2 := by
  rw [D.trAx_eq 0, D.trAx_eq 1, ← D.unit_trace]
  have hu := D.u_pos.ne'
  field_simp
  ring

theorem data_bounded (D : Phase99Mixed.NormNegOneUnitData x) (hx : Irrational x) :
    ∃ K : ℕ, ∀ N : ℕ, 5 ≤ N → ∃ b : ℕ, 2 ≤ b ∧
      bitLen b ≤ K * N ^ 2 * (1 + Nat.clog 2 (N + 1)) ∧
      3 / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy b x N := by
  apply steered_height_of_polynomial_return D
  let Δ := D.t₁.toNat ^ 2 + 4
  have hΔ : 0 < Δ := by unfold Δ; positivity
  have hcast : (Δ : ℝ) = (D.t₁ : ℝ) ^ 2 + 4 := by
    have ht := D.one_le_t₁
    have ht' : (D.t₁.toNat : ℝ) = D.t₁ := by exact_mod_cast Int.toNat_of_nonneg (by omega : 0 ≤ D.t₁)
    simp [Δ, ht']
  let V : ℝ := Δ * (D.A * x)
  let s : ℤ := Δ * D.trAx 0
  let p : ℤ := Δ * (D.trAx 0 ^ 2 + D.t₁ * D.trAx 0 * D.trAx 1 - D.trAx 1 ^ 2)
  have hp : V * (s - V) = p := by
    unfold V s p
    push_cast
    rw [← mul_sub, mul_left_comm, hcast, trace_norm D]
  let m : ℤ := -12 * (D.A : ℤ) ^ 3 * (Δ : ℤ) ^ 3
  have hA : 0 < D.A := D.one_le_A
  have hm : m ≠ 0 := by unfold m; positivity
  have hi : Irrational (m * V) :=
    ((hx.natCast_mul hA.ne').natCast_mul hΔ.ne').intCast_mul hm
  have he : (m : ℝ) * V * ((↑(m * s) : ℝ) - m * V) = ↑(m ^ 2 * p) := by
    push_cast
    rw [← hp]
    ring
  obtain ⟨C, d, h⟩ := polynomial_return hi he
  refine ⟨Δ * C, d, ?_⟩
  intro N hN
  obtain ⟨q, hq, hcap, hhit⟩ := h N hN
  refine ⟨Δ * q, Nat.mul_pos hΔ hq, ?_, ?_⟩
  · rw [mul_assoc]
    exact Nat.mul_le_mul_left Δ hcap
  · have eq : -12 * (D.A : ℝ) ^ 4 * x * (↑(Δ * q) : ℝ) ^ 4 =
        m * V * (q : ℝ) ^ 4 := by
      unfold m V
      push_cast
      ring
    rw [eq]
    exact hhit

end NormalityChecker.Phase101
