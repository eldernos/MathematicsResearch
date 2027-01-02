module

public import NormalityChecker.Phase104BracketTree
public import NormalityChecker.Phase103FlagOrbit

/-! Exchange integration and the stopped sum before spending any leakage.
Relative errors are accumulated against the original nonnegative leaf masses. -/
@[expose] public section
noncomputable section
open Finset MeasureTheory NormalityChecker.Phase103
open scoped Classical
namespace NormalityChecker.Phase104
variable {n l : ℕ} {Ω : Type} [MeasurableSpace Ω] {μ : Measure Ω}

private theorem node_integral (m : ℕ → ℕ) (h D : ℕ) (r : Label) (F : Ω → Box n → ℝ)
    (hi : ∀ s, Integrable (fun t => F t s) μ) (k : ℕ) (x : Row n l) (s : Box n) :
    Integrable (fun t => node m h D r (F t) k l x s) μ ∧
    (∫ t, node m h D r (F t) k l x s ∂μ) =
      node m h D r (fun w => ∫ t, F t w ∂μ) k l x s := by
  induction k generalizing l s with
  | zero =>
    cases r <;> simp only [node] <;> first | exact ⟨integrable_zero .., integral_zero ..⟩ | split <;>
      simp [hi]
  | succ k ih =>
    by_cases ht : hits (m l) x < h ∨ h ≤ sure (m l) x
    · simp only [node, ite_eq_left ht]
      cases r <;> by_cases he : h ≤ sure (m l) x <;> simp [he, hi]
    by_cases hf : threshold (n+2) D l < (pending (m l) x : ℝ)
    · cases r <;> simp [node, ht, hf, hi]
    simp only [node, ite_eq_right ht, ite_eq_right hf]
    have hh (y : Row n (l+1)) (_ : y ∈ univ) :=
      (ih y (nextBox (m l) x y s)).1.const_mul (scalar (m l) x y)
    refine ⟨integrable_finsetSum _ hh, ?_⟩
    rw [integral_finsetSum _ hh]
    exact sum_congr rfl fun y _ => by
      rw [integral_const_mul, (ih y (nextBox (m l) x y s)).2]

theorem tree_integral (a h D : ℕ) (v θ : ℝ) (r : Label) (F : Ω → Box n → ℝ)
    (hi : ∀ s, Integrable (fun t => F t s) μ) :
    Integrable (fun t => tree n a h D v θ r (F t)) μ ∧
    (∫ t, tree n a h D v θ r (F t) ∂μ) =
      tree n a h D v θ r (fun w => ∫ t, F t w ∂μ) := by
  unfold tree
  have z (x : Row n a) := node_integral (cut v θ) h D r F hi (terminal (n+2)-a) x (rootBox x)
  refine ⟨integrable_finsetSum _ (fun x _ => (z x).1), ?_⟩
  rw [integral_finsetSum _ (fun x _ => (z x).1)]
  exact sum_congr rfl fun x _ => (z x).2

private theorem node_bound (m : ℕ → ℕ) (h D : ℕ) (r : Label) {F G : Box n → ℝ} {c : ℝ}
    (hfg : ∀ s, |F s - G s| ≤ c * G s) (k : ℕ) (x : Row n l) (s : Box n) :
    |node m h D r F k l x s - node m h D r G k l x s| ≤ c * node m h D r G k l x s := by
  induction k generalizing l s with
  | zero => cases r <;> simp only [node] <;> first | solve | simp | split <;> simp [hfg]
  | succ k ih =>
    by_cases ht : hits (m l) x < h ∨ h ≤ sure (m l) x
    · simp only [node, ite_eq_left ht]
      cases r <;> by_cases he : h ≤ sure (m l) x <;> simp [he, hfg]
    by_cases hf : threshold (n+2) D l < (pending (m l) x : ℝ)
    · cases r <;> simp [node, ht, hf, hfg]
    simp only [node, ite_eq_right ht, ite_eq_right hf, ← sum_sub_distrib]
    refine (abs_sum_le_sum_abs ..).trans ?_
    rw [mul_sum]
    refine sum_le_sum fun y _ => ?_
    rw [← mul_sub, abs_mul, abs_of_nonneg (scalar_nonneg ..), mul_left_comm c]
    exact mul_le_mul_of_nonneg_left (ih y _) (scalar_nonneg ..)

theorem tree_bound (a h D : ℕ) (v θ : ℝ) (r : Label) {F G : Box n → ℝ} {c : ℝ}
    (hfg : ∀ s, |F s - G s| ≤ c * G s) :
    |tree n a h D v θ r F - tree n a h D v θ r G| ≤ c * tree n a h D v θ r G := by
  unfold tree
  rw [← sum_sub_distrib, mul_sum]
  exact (abs_sum_le_sum_abs ..).trans (sum_le_sum fun x _ => node_bound _ _ _ _ hfg _ x _)

end NormalityChecker.Phase104
end
