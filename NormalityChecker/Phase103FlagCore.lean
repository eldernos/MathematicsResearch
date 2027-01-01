module

public import Mathlib.Analysis.SpecialFunctions.Log.Basic
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Data.Fintype.BigOperators
public import Mathlib.Tactic

/-! Label and mass conventions for a single translated half-open arc.
The cut m counts centers inside the arc after rotating the left endpoint to zero.
The adaptive kernel stores the central descendant as a label for a frozen factor. -/

@[expose] public section
noncomputable section
open Finset
open scoped Classical
namespace NormalityChecker.Phase103

abbrev Grid (l : ℕ) := Fin (2^l)
abbrev Row (n l : ℕ) := Fin n → Grid l

def possible {l : ℕ} (m : ℕ) (x : Grid l) : Prop := x.val ≤ m ∨ x.val + 1 = 2^l
def certain {l : ℕ} (m : ℕ) (x : Grid l) : Prop := 0 < x.val ∧ x.val + 1 < m
def active {l : ℕ} (m : ℕ) (x : Grid l) : Prop := possible m x ∧ ¬ certain m x

def hits {n l : ℕ} (m : ℕ) (x : Row n l) : ℕ := (univ.filter fun i => possible m (x i)).card
def sure {n l : ℕ} (m : ℕ) (x : Row n l) : ℕ := (univ.filter fun i => certain m (x i)).card
def pending {n l : ℕ} (m : ℕ) (x : Row n l) : ℕ := (univ.filter fun i => active m (x i)).card

def radius (l : ℕ) : ℝ := 1 / (2:ℝ)^l
def threshold (N D l : ℕ) : ℝ := D * (N * radius l + Real.log N)

def child {l : ℕ} (x : Grid l) (y : Grid (l+1)) : ℝ :=
  (if y.val = 2*x.val then 1/2 else 0) +
  (if y.val = 2*x.val+1 then 1/4 else 0) +
  (if y.val+1 = 2*x.val ∨ (x.val=0 ∧ y.val+1=2^(l+1)) then 1/4 else 0)

def adaptive {l : ℕ} (m : ℕ) (x : Grid l) (y : Grid (l+1)) : ℝ :=
  if active m x then child x y else if y.val = 2*x.val then 1 else 0

def flagEvent {n l : ℕ} (m h D : ℕ) (x : Row n l) : Prop :=
  h ≤ hits m x ∧ threshold (n+2) D l < (pending m x : ℝ)

def uniform {n l : ℕ} (f : Row n l → ℝ) : ℝ := radius l ^ n * ∑ x, f x

def levelMass (n l m h D : ℕ) : ℝ :=
  uniform (n := n) (l := l) fun x => if flagEvent m h D x then 1 else 0

def stopped {n : ℕ} (m : ℕ → ℕ) (h D : ℕ) (full : Bool) :
    (k l : ℕ) → Row n l → ℝ
  | 0, _, _ => 0
  | k+1, l, x =>
    if hits (m l) x < h ∨ h ≤ sure (m l) x then 0
    else if threshold (n+2) D l < (pending (m l) x : ℝ) then 1
    else ∑ y : Row n (l+1),
      (∏ i, if full then child (x i) (y i) else adaptive (m l) (x i) (y i)) *
        stopped m h D full k (l+1) y

def flagMass (n a k : ℕ) (m : ℕ → ℕ) (h D : ℕ) : ℝ :=
  uniform (n := n) (l := a) (stopped m h D false k a)

def binMass (n h : ℕ) (p : ℝ) : ℝ :=
  ∑ j ∈ Icc h n, (n.choose j : ℝ) * p^j * (1-p)^(n-j)

def cut (v θ : ℝ) (l : ℕ) : ℕ := ⌈(v-θ)*(2:ℝ)^l⌉₊
def terminal (N : ℕ) : ℕ := Nat.clog 2 (N^10)

end NormalityChecker.Phase103
end
