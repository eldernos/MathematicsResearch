module

public import NormalityChecker.Correlations
public import NormalityChecker.Phase75Gram

/-! The finite Gram test at one horizon, with arbitrary total and exact remainder. -/
@[expose] public section
open Finset NormalityChecker.Phase75Gram
open scoped ComplexConjugate InnerProductSpace
namespace NormalityChecker.Phase105

noncomputable def bias (N : ℕ) (x : ℝ) : ℝ :=
  ‖∑ n ∈ range N, phase (2^n * x)‖ / N

private theorem difference (a b : ℝ) (n : ℕ) :
    phase (2^n * a) * conj (phase (2^n * b)) = phase (2^n * (a-b)) := by
  have neg (t : ℝ) : phase (-t) = conj (phase t) := by
    rw [phase, phase, ← Complex.exp_conj]
    push_cast
    simp
    ring_nf
    rw [map_ofNat]
  rw [← neg, ← phase_add, mul_sub, sub_eq_add_neg]

/-- Take y to be scaled consecutive partial sums or the two-axis negative twist.
The Gram errors are simultaneous, without assuming anything about x. -/
theorem common_gram (K N : ℕ) (hK : 0 < K) (hN : 0 < N)
    (x : ℝ) (y : ℕ → ℝ) (δ : ℝ) (hd : 0 ≤ δ)
    (off : ∀ i < K, ∀ j < K, i ≠ j → bias N (y j - y i) ≤ δ) :
    ∑ i ∈ range K, bias N (x-y i) ^ 2 ≤ 1 + ((K : ℝ) - 1) * δ := by
  let w (z : ℝ) := shell N (fun n => phase (2^n * z))
  have diag (z : ℝ) : ‖w z‖^2 ≤ (N : ℝ) :=
    shell_norm _ _ (fun n => (norm_phase _).le)
  have hn : (0 : ℝ) < N := by exact_mod_cast hN
  have cross (z t : ℝ) : ‖⟪w z,w t⟫_ℂ‖ = bias N (t-z) * N := by
    dsimp [w, bias]
    rw [shell_inner, div_mul_cancel₀ _ hn.ne']
    simp_rw [difference]
  have H := gram (range K) (fun i => w (y i)) (M := N) (D := N * δ)
    (fun i _ => diag _) (fun i hi j hj hij => by
      rw [cross, mul_comm]
      exact mul_le_mul_of_nonneg_left (off i (mem_range.mp hi) j (mem_range.mp hj) hij) hn.le)
    (by positivity) (nonempty_range_iff.mpr hK.ne') (w x)
  simp only [cross, mul_pow, ← sum_mul, card_range] at H
  apply le_of_mul_le_mul_right _ (sq_pos_of_pos hn)
  refine H.trans ?_
  have one : (1 : ℝ) ≤ K := by exact_mod_cast hK
  have nn := sub_nonneg.mpr one
  calc
    _ ≤ ((N : ℝ) + (K - 1 : ℝ) * (N * δ)) * N :=
      mul_le_mul_of_nonneg_left (diag _) (by positivity)
    _ = _ := by ring

/-- The diagonal cannot be erased by averaging over pairs. -/
theorem diagonal (N : ℕ) (x u v : ℝ) (h : ℤ) :
    bias N (h*u + h*v + h*(x-u-v)) = bias N (h*x) := by
  congr 1
  ring

end NormalityChecker.Phase105
