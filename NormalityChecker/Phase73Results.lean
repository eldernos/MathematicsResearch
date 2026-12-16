module

public import NormalityChecker.Phase73Finite
public import NormalityChecker.Phase73Recurrence
public import NormalityChecker.Phase73Sharp

/-! # Consequences with only the finite certificate and stated arithmetic tests as inputs -/

@[expose] public section

open NormalityChecker.Phase70Cosine Real

namespace NormalityChecker.Phase73Transfer

/-- The same fixed endpoint loss works for every coefficient up to seven.
The upper bound on the coefficient does not require a certificate. -/
theorem coefficient_iff (h : ℤ → ℚ) (hf : FiniteChecks h) (k : ℝ) :
    (∃ B : ℝ, ∀ (x : ℝ) (N : ℕ), k * Dcount x N - B ≤ Phi x N + 225 * C x 1 N)
      ↔ k ≤ 7 := by
  constructor
  · rintro ⟨B,hB⟩
    exact sharp k B hB
  · intro hk
    refine ⟨175, fun x N => ?_⟩
    refine le_trans ?_ (rational_graph_bound h hf x N)
    gcongr

theorem rational_finite_radius (h : ℤ → ℚ) (hf : FiniteChecks h)
    (x : ℝ) (a b : ℤ) (hx : x ^ 2 = a * x + b) (N : ℕ) :
    7 * √(N : ℝ) - 180 * N * (radius x N - 1/4) - (175 + 7 * loss x a)
      ≤ 225 * C x 1 N := by
  obtain ⟨he, hs⟩ := finite_implies_graph h hf
  exact finite_radius _ he hs x a b hx N

theorem rational_radius (h : ℤ → ℚ) (hf : FiniteChecks h)
    (x : ℝ) (a b : ℤ) (hx : x ^ 2 = a * x + b) (ht : RadiusTest x) :
    Recurs x 0 ∧ Recurs x 1 ∧ Recurs x 2 := by
  obtain ⟨he, hs⟩ := finite_implies_graph h hf
  exact all_of_radius _ he hs x a b hx ht

/-- No common subsequence is required in these two independent tests. -/
theorem rational_scalar (h : ℤ → ℚ) (hf : FiniteChecks h)
    (x : ℝ) (a b : ℤ) (hx : x ^ 2 = a * x + b) (h₁ : PhiTest x) (h₂ : PhiTest (2*x)) :
    Recurs x 0 ∧ Recurs x 1 ∧ Recurs x 2 := by
  obtain ⟨he, hs⟩ := finite_implies_graph h hf
  obtain ⟨h₀, ht⟩ := outer_of_phi_double _ he hs x a b hx h₂
  exact ⟨h₀, middle_of_phi _ he hs x a b hx h₁, ht⟩

end NormalityChecker.Phase73Transfer
