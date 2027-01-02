module

public import NormalityChecker.Phase104BoxPair
public import NormalityChecker.Phase104Separation
public import NormalityChecker.Phase104BracketLinear
public import NormalityChecker.Phase104NoiseAverage

/-! Summing the actual convolved forcing tree on a single orbit. -/
@[expose] public section
noncomputable section
open Finset MeasureTheory NormalityChecker.Phase103 NormalityChecker.Phase94Fourier
open scoped Classical
namespace NormalityChecker.Phase104
variable {n : ℕ}

private theorem one_eq (θ : ℝ) (b : ℕ) (s : Box n) (x : ℝ) :
    (boxValue θ b x s : ℂ) =
      ∏ i, trigPoly (bandwidth (n+2)) (filteredCoeff (n+2) θ (s i))
        ((b : ℝ) ^ (i.val+2) * x) := by
  simp only [boxValue, Complex.ofReal_prod, filteredCoeff_value]

theorem integrable_box (μ : Measure ℝ) [IsFiniteMeasure μ]
    (θ : ℝ) (b : ℕ) (s : Box n) : Integrable (fun x => boxValue θ b x s) μ := by
  have h := integrable_orbit_prod μ (bandwidth (n+2)) (fun _ : Fin n => b)
    (fun i => i.val+2) (fun i => filteredCoeff (n+2) θ (s i))
  simp_rw [← one_eq] at h
  exact h.re

theorem abs_integral_tree_sub_le (μ : Measure ℝ) [IsProbabilityMeasure μ]
    (θ v : ℝ) (b h : ℕ) (r : Label) (C H : ℝ) (hc : 0 ≤ C)
    (decay : ∀ k : ℤ, H ≤ |(k : ℝ)| →
      ‖fourierCoeff μ k‖ ≤ C * Real.exp (-13 * Real.sqrt (Real.log |(k : ℝ)|)))
    (onset : H ≤ Real.exp (((n : ℝ) + 2)/2))
    (hN : 25600 ≤ n+2) (hb : Real.exp (((n:ℝ)+2)/2) ≤ b)
    (hk : 4 * bandwidth (n+2) + 2 ≤ b)
    (hover : ((terminal (n+2)-5 : ℕ) : ℝ) * 25 * Real.log ((n:ℝ)+2) ≤
      3/80 * Real.sqrt ((n:ℝ)+2)) :
    |(∫ x, tree n 5 h 25 v θ r (boxValue θ b x) ∂μ) - tree n 5 h 25 v θ r (mass θ)| ≤
      2*C*Real.exp (-Real.sqrt ((n:ℝ)+2)/40) * tree n 5 h 25 v θ r (mass θ) := by
  rw [(tree_integral 5 h 25 v θ r (boxValue θ b) (integrable_box μ θ b)).2]
  let F (s : Box n) := if BoxBudget s ∧ (∀ i, 5 ≤ (s i).1) then
    ∫ x, boxValue θ b x s ∂μ else mass θ s
  rw [tree_congr_of_boxBudget_levels n h v θ r _ F hover
    (fun s hs ls => by simp [F,hs,ls])]
  apply tree_bound
  intro s
  have hm : 0 ≤ mass θ s := by
    apply prod_nonneg
    intro i _
    exact intervalIntegral.integral_nonneg zero_le_one (fun _ _ => le_max_left ..)
  unfold F
  split
  · rename_i hs
    let time (i : Fin n) := i.val+1
    have spec := fun i => filteredCoeff_spec (N := n+2) (by omega) θ _ (hs.2 i)
    have hzero : (∏ i, filteredCoeff (n+2) θ (s i) 0) = (mass θ s : ℂ) := by
      simp_rw [fun i => (spec i).1]
      rw [mass, Complex.ofReal_prod]
    have z := norm_integral_orbit_powers_sub_const_le_uniform μ (n+2) (bandwidth (n+2))
      (fun _ : Fin n => b) time (fun i => (s i).1)
      (fun i => filteredCoeff (n+2) θ (s i)) C H (1/2) hc decay
      (by
        intro d hd
        obtain ⟨i, _, rfl⟩ := mem_image.mp hd
        apply onset.trans
        rw [Real.exp_le_exp, Nat.cast_add, Nat.cast_ofNat]
        have hi : (1 : ℝ) ≤ time i := by exact_mod_cast Nat.le_add_left 1 i.val
        rw [div_eq_mul_one_div, mul_comm]
        exact mul_le_mul_of_nonneg_left (le_mul_of_one_le_right (by positivity) hi) (by norm_num))
      (fun i => (spec i).2)
      (by
        intro d hd
        obtain ⟨i, _, rfl⟩ := mem_image.mp hd
        refine Or.inr ⟨rfl, ?_⟩
        rw [Nat.cast_add, Nat.cast_ofNat]
        refine (hs.1 (time i) (by unfold time; omega) (by unfold time; omega)).trans ?_
        gcongr
        norm_num)
      (fun i => i.val+2)
      (by simpa only [Nat.cast_add, Nat.cast_ofNat] using single_sep hb hk)
      hN (by intro i; unfold time; omega)
    simp_rw [← one_eq] at z
    rw [integral_complex_ofReal, ← norm_prod, hzero, ← Complex.ofReal_sub,
      Complex.norm_real, Real.norm_eq_abs, Complex.norm_real, Real.norm_eq_abs,
      abs_of_nonneg hm, Nat.cast_add, Nat.cast_ofNat] at z
    rwa [show -(1/40 : ℝ) * Real.sqrt ((n:ℝ)+2) =
      -Real.sqrt ((n:ℝ)+2)/40 by ring] at z
  · rw [sub_self, abs_zero]
    positivity

end NormalityChecker.Phase104
end
