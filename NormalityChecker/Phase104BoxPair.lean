module

public import NormalityChecker.Phase104FilteredHat
public import NormalityChecker.Phase103FlagOrbit

/-! Two noise-averaged boxes evaluated at the same real point. The two rows
share a prefix clock, and each orbit exponent is one ahead of that clock. -/
@[expose] public section
noncomputable section
open Finset MeasureTheory NormalityChecker.Phase103 NormalityChecker.Phase94Fourier
namespace NormalityChecker.Phase104

variable {n : ℕ}

def boxValue (θ : ℝ) (b : ℕ) (x : ℝ) (s : Box n) : ℝ :=
  ∏ i, ∫ u, gridHat (s i).1 (s i).2 ((b : ℝ) ^ (i.val + 2) * x + u - θ) *
    noiseDensity (n + 2) u ∂noiseLength

def pairTime : Fin n ⊕ Fin n → ℕ :=
  Sum.elim (fun i => i.val + 1) (fun i => i.val + 1)

def pairBase (b c : ℕ) : Fin n ⊕ Fin n → ℕ :=
  Sum.elim (fun _ => b) (fun _ => c)

/-- Separation for every nonzero pattern in the full noise bandwidth. -/
def PairSep (n b c : ℕ) : Prop :=
  ∀ h : Fin n ⊕ Fin n → ℤ, h ≠ 0 → (∀ i, |h i| ≤ (bandwidth (n + 2) : ℤ)) →
    Real.exp (1/2 * (((n : ℝ) + 2) * lastTime pairTime h)) ≤
      |(orbitFreq (pairBase b c) (fun i => pairTime i + 1) h : ℝ)|

private theorem pairTime_bounds (i : Fin n ⊕ Fin n) :
    1 ≤ pairTime i ∧ pairTime i ≤ n := by
  cases i <;> simp only [pairTime, Sum.elim_inl, Sum.elim_inr] <;> omega

private theorem pair_budget {s t : Box n} (hs : BoxBudget s) (ht : BoxBudget t)
    (d : ℕ) (hd : d ∈ univ.image (pairTime (n := n))) :
    ((∑ i, if pairTime i ≤ d then (Sum.elim s t i).1 else 0 : ℕ) : ℝ) ≤
      66 / 5 * Real.sqrt (((n : ℝ) + 2) * d) := by
  obtain ⟨i, _, rfl⟩ := mem_image.mp hd
  obtain ⟨h₁, h₂⟩ := pairTime_bounds i
  rw [Fintype.sum_sum_type, Nat.cast_add]
  refine (add_le_add (hs _ h₁ h₂) (ht _ h₁ h₂)).trans ?_
  linarith

private theorem boxValue_pair_eq (θ : ℝ) (b c : ℕ) (s t : Box n) (x : ℝ) :
    ((boxValue θ b x s * boxValue θ c x t : ℝ) : ℂ) =
      ∏ i, trigPoly (bandwidth (n + 2)) (filteredCoeff (n + 2) θ (Sum.elim s t i))
        ((pairBase b c i : ℝ) ^ (pairTime i + 1) * x) := by
  rw [Fintype.prod_sum_type]
  simp only [boxValue, Complex.ofReal_mul, Complex.ofReal_prod, filteredCoeff_value]
  rfl

/-- Integrability uses only finiteness of the measure, for arbitrary boxes. -/
theorem integrable_boxValue_mul (μ : Measure ℝ) [IsFiniteMeasure μ]
    (θ : ℝ) (b c : ℕ) (s t : Box n) :
    Integrable (fun x => boxValue θ b x s * boxValue θ c x t) μ := by
  have h := integrable_orbit_prod μ (bandwidth (n + 2)) (pairBase b c)
    (fun i => pairTime i + 1) (fun i => filteredCoeff (n + 2) θ (Sum.elim s t i))
  simp_rw [← boxValue_pair_eq] at h
  exact h.re

private theorem mass_nonneg_of_levels (θ : ℝ) {s : Box n} (hs : ∀ i, 5 ≤ (s i).1) :
    0 ≤ mass θ s := by
  apply prod_nonneg
  intro i _
  rw [hatIntegral_eq (le_trans (by decide : 1 ≤ 5) (hs i))]
  exact (radius_pos _).le

/-- Relative error for the joint integral at one shared point. -/
theorem abs_integral_boxValue_mul_sub_le (μ : Measure ℝ) [IsProbabilityMeasure μ]
    (θ : ℝ) (b c : ℕ) (s t : Box n) (C H : ℝ) (hc : 0 ≤ C)
    (decay : ∀ h : ℤ, H ≤ |(h : ℝ)| →
      ‖fourierCoeff μ h‖ ≤ C * Real.exp (-13 * Real.sqrt (Real.log |(h : ℝ)|)))
    (onset : H ≤ Real.exp (((n : ℝ) + 2) / 2))
    (hN : 25600 ≤ n + 2) (sep : PairSep n b c)
    (hs : BoxBudget s) (ht : BoxBudget t)
    (ls : ∀ i, 5 ≤ (s i).1) (lt : ∀ i, 5 ≤ (t i).1) :
    |(∫ x, boxValue θ b x s * boxValue θ c x t ∂μ) - mass θ s * mass θ t| ≤
      2 * C * Real.exp (-Real.sqrt ((n : ℝ) + 2) / 40) * (mass θ s * mass θ t) := by
  have levels : ∀ i, 5 ≤ (Sum.elim s t i).1 := by
    rintro (i | i)
    · exact ls i
    · exact lt i
  have spec := fun i => filteredCoeff_spec (N := n + 2) (by omega) θ _ (levels i)
  have hzero :
      (∏ i, filteredCoeff (n + 2) θ (Sum.elim s t i) 0) =
        ((mass θ s * mass θ t : ℝ) : ℂ) := by
    simp_rw [fun i => (spec i).1]
    rw [Fintype.prod_sum_type, Complex.ofReal_mul, mass, mass,
      Complex.ofReal_prod, Complex.ofReal_prod]
    rfl
  have h := norm_integral_orbit_powers_sub_const_le_uniform μ (n + 2) (bandwidth (n + 2))
    (pairBase b c) pairTime (fun i => (Sum.elim s t i).1)
    (fun i => filteredCoeff (n + 2) θ (Sum.elim s t i)) C H (1/2) hc decay
    (by
      intro d hd
      obtain ⟨i, _, rfl⟩ := mem_image.mp hd
      apply onset.trans
      rw [Real.exp_le_exp, Nat.cast_add, Nat.cast_ofNat]
      have hi : (1 : ℝ) ≤ pairTime i := by exact_mod_cast (pairTime_bounds i).1
      rw [div_eq_mul_one_div, mul_comm]
      exact mul_le_mul_of_nonneg_left (le_mul_of_one_le_right (by positivity) hi)
        (by norm_num))
    (fun i => (spec i).2)
    (fun d hd => Or.inr ⟨rfl, by
      rw [Nat.cast_add, Nat.cast_ofNat]
      exact pair_budget hs ht d hd⟩)
    (fun i => pairTime i + 1)
    (by simpa only [PairSep, Nat.cast_add, Nat.cast_ofNat] using sep)
    hN (fun i => (pairTime_bounds i).1)
  simp_rw [← boxValue_pair_eq] at h
  rw [integral_complex_ofReal, ← norm_prod, hzero, ← Complex.ofReal_sub,
    Complex.norm_real, Real.norm_eq_abs, Complex.norm_real, Real.norm_eq_abs,
    abs_of_nonneg (mul_nonneg (mass_nonneg_of_levels θ ls) (mass_nonneg_of_levels θ lt)),
    Nat.cast_add, Nat.cast_ofNat] at h
  rwa [show -(1/40 : ℝ) * Real.sqrt ((n : ℝ) + 2) =
    -Real.sqrt ((n : ℝ) + 2) / 40 by ring] at h

end NormalityChecker.Phase104
end
