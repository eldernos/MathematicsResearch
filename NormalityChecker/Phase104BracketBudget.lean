module

public import NormalityChecker.Phase104BracketTree
public import NormalityChecker.Phase102Sharp

/-! Prefix costs for the actual hats retained by the stopped forcing tree. -/
@[expose] public section
noncomputable section
open Finset NormalityChecker.Phase103
open scoped Classical
namespace NormalityChecker.Phase104

variable {n j : ℕ} {v θ : ℝ} {h : ℕ}

/-- Total level of the first `d` factors in the box, for every nonempty prefix. -/
def BoxBudget (s : Box n) : Prop :=
  ∀ d : ℕ, 1 ≤ d → d ≤ n →
    ((∑ i : Fin n, if i.val + 1 ≤ d then (s i).1 else 0 : ℕ) : ℝ) ≤
      33 / 5 * Real.sqrt (((n : ℝ) + 2) * d)

/-- Nodes reached after `j` refinements, including early stops. A step must
pass both stopping tests and have nonzero weight in the sum defining `node`. -/
inductive ForcingPath {n : ℕ} (v θ : ℝ) (h : ℕ) :
    (j : ℕ) → Row n (5 + j) → Box n → Prop
  | root (x : Row n 5) : ForcingPath v θ h 0 x (rootBox x)
  | step {j : ℕ} {x : Row n (5 + j)} {s : Box n} (y : Row n (5 + j + 1))
      (prev : ForcingPath v θ h j x s)
      (depth : j < terminal (n + 2) - 5)
      (undecided : ¬ (hits (cut v θ (5 + j)) x < h ∨ h ≤ sure (cut v θ (5 + j)) x))
      (below : (pending (cut v θ (5 + j)) x : ℝ) ≤ threshold (n + 2) 25 (5 + j))
      (weight : scalar (cut v θ (5 + j)) x y ≠ 0) :
      ForcingPath v θ h (j + 1) y (nextBox (cut v θ (5 + j)) x y s)

variable {x : Row n (5 + j)} {s : Box n}

theorem ForcingPath.levels (p : ForcingPath v θ h j x s) (i : Fin n) : 5 ≤ (s i).1 := by
  induction p with
  | root => exact le_rfl
  | step _ _ _ _ _ _ ih =>
    unfold nextBox
    split
    · dsimp
      omega
    · exact ih

/-- An inactive label can only pass on its central descendant. The comparison
of consecutive cuts holds even without assumptions on the arc endpoints. -/
private theorem active_parent {l : ℕ} {u : Row n l} {y : Row n (l + 1)}
    (hw : scalar (cut v θ l) u y ≠ 0) (i : Fin n)
    (hy : active (cut v θ (l + 1)) (y i)) : active (cut v θ l) (u i) := by
  by_contra hx
  have hc : (y i).val = 2 * (u i).val := by
    by_contra hne
    exact hw (prod_eq_zero (mem_univ i) (by simp [leafCoeff, hx, hne]))
  have hcut : cut v θ (l + 1) ≤ 2 * cut v θ l ∧
      2 * cut v θ l ≤ cut v θ (l + 1) + 1 := by
    let z := (v - θ) * (2 : ℝ)^l
    unfold cut
    rw [show (v - θ) * (2 : ℝ)^(l + 1) = 2 * z by unfold z; ring]
    change ⌈2 * z⌉₊ ≤ 2 * ⌈z⌉₊ ∧ 2 * ⌈z⌉₊ ≤ ⌈2 * z⌉₊ + 1
    constructor
    · apply Nat.ceil_le.mpr
      push_cast
      gcongr
      exact Nat.le_ceil z
    · rcases le_or_gt z 0 with hz | hz
      · rw [Nat.ceil_eq_zero.mpr hz]
        omega
      have hl : ((2 * ⌈z⌉₊ : ℕ) : ℝ) < ↑⌈2 * z⌉₊ + 2 := by
        push_cast
        linarith [Nat.ceil_lt_add_one hz.le, Nat.le_ceil (2 * z)]
      have : 2 * ⌈z⌉₊ < ⌈2 * z⌉₊ + 2 := by exact_mod_cast hl
      omega
  unfold active possible certain at hx hy
  have hpow : 2^(l+1) = 2^l * 2 := pow_succ 2 l
  omega

private theorem ForcingPath.live (p : ForcingPath v θ h j x s) (i : Fin n)
    (ha : active (cut v θ (5 + j)) (x i)) : (s i).1 = 5 + j := by
  cases p with
  | root => rfl
  | step _ _ _ _ _ hw =>
    rw [nextBox, ite_eq_left (active_parent hw i ha)]
    rfl

private def prefixSet (n d : ℕ) := univ.filter fun i : Fin n => i.val + 1 ≤ d

private theorem prefix_card (n d : ℕ) : (prefixSet n d).card ≤ d := by
  have hle : (prefixSet n d).card ≤ (range d).card := by
    apply card_le_card_of_injOn Fin.val
    · intro i hi
      exact mem_range.mpr (mem_filter.mp hi).2
    · exact Fin.val_injective.injOn
  simpa using hle

private def charge (n d j : ℕ) : ℝ := min (d : ℝ) (threshold (n + 2) 25 (5 + j))

private theorem ForcingPath.cost (p : ForcingPath v θ h j x s) (d : ℕ) :
    ((∑ i ∈ prefixSet n d, (s i).1 : ℕ) : ℝ) ≤
      5 * (d : ℝ) + ∑ t ∈ range j, charge n d t := by
  induction p with
  | root =>
    simp only [rootBox, sum_const, smul_eq_mul, Nat.cast_mul, Nat.cast_ofNat,
      range_zero, sum_empty, add_zero]
    rw [mul_comm]
    gcongr
    exact prefix_card n d
  | @step j x s y p _ _ hb _ ih =>
    let m := cut v θ (5 + j)
    let A := (prefixSet n d).filter fun i => active m (x i)
    have hstep : (∑ i ∈ prefixSet n d, (nextBox m x y s i).1) =
        (∑ i ∈ prefixSet n d, (s i).1) + A.card := by
      unfold A
      rw [card_eq_sum_ones, sum_filter, ← sum_add_distrib]
      refine sum_congr rfl fun i _ => ?_
      unfold nextBox
      split
      · rename_i ha
        rw [p.live i ha]
      · simp
    have hA : (A.card : ℝ) ≤ charge n d j := by
      apply le_min
      · exact_mod_cast (card_filter_le _ _).trans (prefix_card n d)
      · refine le_trans ?_ hb
        have hsub : A ⊆ univ.filter fun i => active m (x i) :=
          fun i hi => mem_filter.mpr ⟨mem_univ i, (mem_filter.mp hi).2⟩
        exact_mod_cast card_le_card hsub
    rw [sum_range_succ, ← add_assoc, hstep, Nat.cast_add]
    exact add_le_add ih hA

/-- All prefixes obey the sharp bound as long as the logarithmic cost fits
the given overhead, including when the recursion stops early. -/
theorem ForcingPath.budget (p : ForcingPath v θ h j x s)
    (hover : ((terminal (n + 2) - 5 : ℕ) : ℝ) * 25 * Real.log ((n : ℝ) + 2) ≤
      3 / 80 * Real.sqrt ((n : ℝ) + 2)) : BoxBudget s := by
  have hdepth : j ≤ terminal (n + 2) - 5 := by
    cases p with
    | root => exact Nat.zero_le _
    | step _ _ hd _ _ _ => exact hd
  have hlog : 0 ≤ Real.log ((n : ℝ) + 2) := Real.log_nonneg (by linarith [Nat.cast_nonneg (α := ℝ) n])
  intro d hd hd'
  rw [← sum_filter]
  refine (p.cost d).trans ?_
  have hB : 0 ≤ 25 * Real.log ((n : ℝ) + 2) := by positivity
  have hL : (j : ℝ) * (25 * Real.log ((n : ℝ) + 2)) ≤
      3 / 80 * Real.sqrt ((n + 2 : ℕ) : ℝ) := by
    push_cast
    rw [mul_assoc] at hover
    exact (mul_le_mul_of_nonneg_right (Nat.cast_le.mpr hdepth) hB).trans hover
  have ha (t : ℕ) (_ : t ∈ range j) : charge n d t ≤ d ∧
      charge n d t ≤ 25 / 32 * (1/2 : ℝ)^t * ((n + 2 : ℕ) : ℝ) +
        25 * Real.log ((n : ℝ) + 2) := by
    refine ⟨min_le_left _ _, (min_le_right _ _).trans ?_⟩
    unfold threshold radius
    push_cast
    rw [pow_add, div_pow, one_pow]
    exact le_of_eq (by ring)
  simpa using Phase102.sharp_budget (n + 2) d j (charge n d) _
    (by omega) hd hL ha hB

private theorem node_congr_path {F G : Box n → ℝ} (r : Label)
    (agree : ∀ {j} {x : Row n (5 + j)} {s}, ForcingPath v θ h j x s → F s = G s)
    (k : ℕ) (depth : j + k = terminal (n + 2) - 5) (p : ForcingPath v θ h j x s) :
    node (cut v θ) h 25 r F k (5 + j) x s = node (cut v θ) h 25 r G k (5 + j) x s := by
  induction k generalizing j s with
  | zero =>
    rw [node.eq_def, node.eq_def (F := G)]
    cases r <;> simp only [agree p]
  | succ k ih =>
    rw [node.eq_def, node.eq_def (F := G)]
    dsimp only
    split
    · cases r <;> simp only [agree p]
    rename_i hu
    split
    · cases r <;> simp only [agree p]
    rename_i hb
    refine sum_congr rfl fun y _ => ?_
    by_cases hw : scalar (cut v θ (5 + j)) x y = 0
    · rw [hw, zero_mul, zero_mul]
    exact congrArg (_ * ·) (ih (j := j + 1) (x := y) (by omega)
      (.step y p (by omega) hu (le_of_not_gt hb) hw))

/-- A leaf functional may use both the prefix bound and the minimum level
of each actual hat, for any of the three stopping labels. -/
theorem tree_congr_of_boxBudget_levels (n h : ℕ) (v θ : ℝ) (r : Label) (F G : Box n → ℝ)
    (hover : ((terminal (n + 2) - 5 : ℕ) : ℝ) * 25 * Real.log ((n : ℝ) + 2) ≤
      3 / 80 * Real.sqrt ((n : ℝ) + 2))
    (agree : ∀ s : Box n, BoxBudget s → (∀ i, 5 ≤ (s i).1) → F s = G s) :
    tree n 5 h 25 v θ r F = tree n 5 h 25 v θ r G := by
  unfold tree
  refine sum_congr rfl fun x _ => ?_
  exact node_congr_path (j := 0) r (fun p => agree _ (p.budget hover) p.levels)
    _ (Nat.zero_add _) (.root x)

/-- Restricting arbitrary leaf functionals to boxes within the prefix budget
preserves the stopped forcing tree. -/
theorem tree_congr_of_boxBudget (n h : ℕ) (v θ : ℝ) (r : Label) (F G : Box n → ℝ)
    (hover : ((terminal (n + 2) - 5 : ℕ) : ℝ) * 25 * Real.log ((n : ℝ) + 2) ≤
      3 / 80 * Real.sqrt ((n : ℝ) + 2))
    (agree : ∀ s : Box n, BoxBudget s → F s = G s) :
    tree n 5 h 25 v θ r F = tree n 5 h 25 v θ r G :=
  tree_congr_of_boxBudget_levels n h v θ r F G hover fun s hs _ => agree s hs

end NormalityChecker.Phase104
end
