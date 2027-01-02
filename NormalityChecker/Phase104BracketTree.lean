module

public import NormalityChecker.Phase104BracketSupport

/-! A stopped sum with an arbitrary leaf functional. The state keeps the
actual hat at a frozen coordinate, even as its label is carried forward. -/
@[expose] public section
noncomputable section
open Finset NormalityChecker.Phase103
open scoped Classical
namespace NormalityChecker.Phase104

abbrev Site := Σ l : ℕ, Grid l
abbrev Box (n : ℕ) := Fin n → Site
variable {n l : ℕ}

def rootBox (x : Row n l) : Box n := fun i => ⟨l, x i⟩

def nextBox (m : ℕ) (x : Row n l) (y : Row n (l+1)) (s : Box n) : Box n :=
  fun i => if active m (x i) then ⟨l+1, y i⟩ else s i

def scalar (m : ℕ) (x : Row n l) (y : Row n (l+1)) : ℝ :=
  ∏ i, leafCoeff m (x i) (y i)

theorem scalar_nonneg (m : ℕ) (x : Row n l) (y : Row n (l+1)) : 0 ≤ scalar m x y := by
  apply prod_nonneg
  intro i _
  unfold leafCoeff
  split
  · have := child_nonneg (x i) (y i)
    rw [child_eq_half_refineCoeff] at this
    linarith
  · split <;> norm_num

inductive Label | lower | upper | flags

def node (m : ℕ → ℕ) (h D : ℕ) (r : Label) (F : Box n → ℝ) :
    (k l : ℕ) → Row n l → Box n → ℝ
  | 0, l, x, s => match r with
    | .flags => 0
    | .upper => if h ≤ hits (m l) x then F s else 0
    | .lower => if h ≤ sure (m l) x then F s else 0
  | k+1, l, x, s =>
    if hits (m l) x < h ∨ h ≤ sure (m l) x then
      match r with
      | .flags => 0
      | _ => if h ≤ sure (m l) x then F s else 0
    else if threshold (n+2) D l < (pending (m l) x : ℝ) then
      match r with
      | .lower => 0
      | _ => F s
    else ∑ y : Row n (l+1), scalar (m l) x y *
      node m h D r F k (l+1) y (nextBox (m l) x y s)

def tree (n a h D : ℕ) (v θ : ℝ) (r : Label) (F : Box n → ℝ) : ℝ :=
  ∑ x : Row n a, node (cut v θ) h D r F (terminal (n+2)-a) a x (rootBox x)

def mass (θ : ℝ) (s : Box n) : ℝ := ∏ i, hatIntegral θ (s i).2

def value (θ : ℝ) (w : Fin n → ℝ) (s : Box n) : ℝ :=
  ∏ i, gridHat (s i).1 (s i).2 (w i - θ)

theorem node_flags (θ : ℝ) (m : ℕ → ℕ) (h D k : ℕ) (x : Row n l) (s : Box n) :
    node m h D .flags (mass θ) k l x s =
    leafProducts θ m h D k l x (fun i => hatIntegral θ (s i).2) := by
  induction k generalizing l s with
  | zero => simp [node, leafProducts]
  | succ k ih =>
    rw [node, leafProducts]
    split
    · rfl
    split
    · rfl
    apply sum_congr rfl
    intro y _
    rw [ih]
    refine congrArg (_ * ·) ?_
    refine congrArg (leafProducts θ m h D k (l+1) y) ?_
    funext i
    let f : Site → ℝ := fun w => hatIntegral θ w.2
    change f (if active (m l) (x i) then (⟨l+1, y i⟩ : Site) else s i) = _
    split <;> rfl

theorem tree_flags (n a h D : ℕ) (v θ : ℝ) :
    tree n a h D v θ .flags (mass θ) = weightedFlags n a h D v θ := by
  unfold tree weightedFlags
  exact sum_congr rfl fun x _ => node_flags θ _ h D _ x (rootBox x)

end NormalityChecker.Phase104
end
