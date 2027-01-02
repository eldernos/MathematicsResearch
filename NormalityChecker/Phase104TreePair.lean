module

public import NormalityChecker.Phase104BoxPair
public import NormalityChecker.Phase104BracketLinear

/-! Joint integration of two stopped upper sums at the same real point. -/
@[expose] public section
noncomputable section
open Finset MeasureTheory NormalityChecker.Phase103 NormalityChecker.Phase94Fourier
open scoped Classical
namespace NormalityChecker.Phase104

variable {n l : ℕ}

private theorem node_const_mul (m : ℕ → ℕ) (h D : ℕ) (r : Label) (d : ℝ)
    (F : Box n → ℝ) (k : ℕ) (x : Row n l) (s : Box n) :
    node m h D r (fun w => d * F w) k l x s = d * node m h D r F k l x s := by
  induction k generalizing l s with
  | zero => cases r <;> simp [node, mul_ite]
  | succ k ih =>
    rw [node.eq_def, node.eq_def (F := F)]
    dsimp only
    split
    · cases r <;> simp [mul_ite]
    split
    · cases r <;> simp
    rw [mul_sum]
    exact sum_congr rfl fun y _ => by rw [ih, mul_left_comm]

private theorem tree_const_mul (a h D : ℕ) (v θ : ℝ) (r : Label) (d : ℝ) (F : Box n → ℝ) :
    tree n a h D v θ r (fun s => d * F s) = d * tree n a h D v θ r F := by
  unfold tree
  rw [mul_sum]
  exact sum_congr rfl fun x _ => node_const_mul _ _ _ _ _ _ _ x _

private theorem tree_mul_tree (a h D : ℕ) (v θ : ℝ) (r : Label) (F G : Box n → ℝ) :
    tree n a h D v θ r F * tree n a h D v θ r G =
      tree n a h D v θ r (fun s => tree n a h D v θ r (fun t => F s * G t)) := by
  simp_rw [tree_const_mul, mul_comm (F _) (tree n a h D v θ r G), tree_const_mul]
  exact mul_comm _ _

/- Restrict both functionals to the boxes reached by the stopped sum.
This keeps the comparison valid even when the reference has unknown sign
outside the budget. -/
private theorem tree_bound_of_boxBudget_levels (h : ℕ) (v θ : ℝ) (r : Label)
    {F G : Box n → ℝ} {d : ℝ}
    (hover : ((terminal (n + 2) - 5 : ℕ) : ℝ) * 25 * Real.log ((n : ℝ) + 2) ≤
      3 / 80 * Real.sqrt ((n : ℝ) + 2))
    (bound : ∀ s : Box n, BoxBudget s → (∀ i, 5 ≤ (s i).1) → |F s - G s| ≤ d * G s) :
    |tree n 5 h 25 v θ r F - tree n 5 h 25 v θ r G| ≤ d * tree n 5 h 25 v θ r G := by
  let restrict (K : Box n → ℝ) (s : Box n) :=
    if BoxBudget s ∧ (∀ i, 5 ≤ (s i).1) then K s else 0
  have eq (K : Box n → ℝ) : tree n 5 h 25 v θ r K = tree n 5 h 25 v θ r (restrict K) :=
    tree_congr_of_boxBudget_levels n h v θ r K _ hover fun _ hs ls => (ite_eq_left ⟨hs, ls⟩).symm
  rw [eq F, eq G]
  apply tree_bound
  intro s
  unfold restrict
  split
  · next hs => exact bound s hs.1 hs.2
  · simp

/-- A separated pair of upper sums has the same relative error as a pair
of admissible boxes. Both rows are integrated against one copy of μ. -/
theorem tree_pair_integral (μ : Measure ℝ) [IsProbabilityMeasure μ]
    (n h : ℕ) (v θ : ℝ) (b c : ℕ) (C H : ℝ) (hc : 0 ≤ C)
    (decay : ∀ h : ℤ, H ≤ |(h : ℝ)| →
      ‖fourierCoeff μ h‖ ≤ C * Real.exp (-13 * Real.sqrt (Real.log |(h : ℝ)|)))
    (onset : H ≤ Real.exp (((n : ℝ) + 2) / 2))
    (hN : 25600 ≤ n + 2) (sep : PairSep n b c)
    (hover : ((terminal (n + 2) - 5 : ℕ) : ℝ) * 25 * Real.log ((n : ℝ) + 2) ≤
      3 / 80 * Real.sqrt ((n : ℝ) + 2)) :
    Integrable (fun x => tree n 5 h 25 v θ .upper (boxValue θ b x) *
      tree n 5 h 25 v θ .upper (boxValue θ c x)) μ ∧
    |(∫ x, tree n 5 h 25 v θ .upper (boxValue θ b x) *
      tree n 5 h 25 v θ .upper (boxValue θ c x) ∂μ) - (tree n 5 h 25 v θ .upper (mass θ)) ^ 2| ≤
      2 * C * Real.exp (-Real.sqrt ((n : ℝ) + 2) / 40) * (tree n 5 h 25 v θ .upper (mass θ)) ^ 2 := by
  have inner (s : Box n) := tree_integral 5 h 25 v θ .upper
    (fun x t => boxValue θ b x s * boxValue θ c x t) (integrable_boxValue_mul μ θ b c s)
  obtain ⟨hi, he⟩ := tree_integral 5 h 25 v θ .upper
    (fun x s => tree n 5 h 25 v θ .upper (fun t => boxValue θ b x s * boxValue θ c x t))
    (fun s => (inner s).1)
  simp only [sq, tree_mul_tree, he, fun s => (inner s).2]
  refine ⟨hi, tree_bound_of_boxBudget_levels h v θ .upper hover ?_⟩
  intro s hs ls
  apply tree_bound_of_boxBudget_levels h v θ .upper hover
  intro t ht lt
  exact abs_integral_boxValue_mul_sub_le μ θ b c s t C H hc decay onset hN sep hs ht ls lt

end NormalityChecker.Phase104
end
