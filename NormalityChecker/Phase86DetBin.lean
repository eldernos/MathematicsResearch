module

public import NormalityChecker.Phase86DetTree

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase86Det
open Phase85Deterministic Phase84ConcreteMean Phase85Mesh Phase85Patterns

theorem wpos (r : ℕ) : 0 < width r := by unfold width K; omega

theorem wmono : Monotone width := by
  intro a b h
  unfold width K
  apply Nat.div_le_div_right
  apply max_le_max le_rfl
  exact (Nat.le_nthRoot_iff (by decide : 3 ≠ 0)).mpr
    ((Nat.pow_nthRoot_le_iff.mpr (Or.inl (by decide : 3 ≠ 0))).trans h)

theorem wlim : Tendsto width atTop atTop := by
  refine tendsto_atTop.2 fun k => ?_
  filter_upwards [K_tendsto.eventually_ge_atTop (3*k)] with r hr
  unfold width
  omega

def count (r : ℕ) := 3^r / width r

abbrev P (r : ℕ) := Equiv.Perm (Fin (width r))

@[instance_reducible] def order (r : ℕ) : LinearOrder (P r) :=
  LinearOrder.lift' (fun p : P r => List.ofFn p.symm)
    (fun _ _ h => Equiv.symm_bijective.injective (Equiv.ext (congrFun
      (List.ofFn_injective h))))

attribute [local instance] order

def first (r j : ℕ) := 3^r + 2*(width r*j)
def place (r j t : ℕ) := first r j + 2*t
def index (r m : ℕ) := (m - 3^r)/2

def view (r : ℕ) (past : ℕ → ℕ) (x : Path (P r)) (m : ℕ) : ℕ :=
  if m < 3^r then past m else
    let k := index r m
    if k / width r < count r then
      ((x (k / width r)).symm ⟨k % width r, Nat.mod_lt _ (wpos r)⟩).val
    else k % width r

theorem view_place (r : ℕ) (past : ℕ → ℕ) (x : Path (P r)) {j : ℕ}
    (hj : j < count r) (t : Fin (width r)) :
    view r past x (place r j t.val) = ((x j).symm t).val := by
  have h : 3^r ≤ place r j t.val := by unfold place first; omega
  have hi : index r (place r j t.val) = t.val + width r * j := by
    unfold index place first
    omega
  simp [view, not_lt.mpr h, hi, Nat.add_mul_div_left _ _ (wpos r), Nat.div_eq_of_lt t.isLt,
    hj, Nat.mod_eq_of_lt t.isLt]

theorem view_lt (r : ℕ) (past : ℕ → ℕ) (x : Path (P r))
    (hp : ∀ m, past m < width r) (m : ℕ) : view r past x m < width r := by
  unfold view
  split
  · exact hp m
  · dsimp only
    split
    · exact Fin.isLt _
    · exact Nat.mod_lt _ (wpos r)

def clock (b n : ℕ) := Nat.log 3 (b^n)

theorem clock_eq (B : Mesh) (hb : 2 ≤ B.b) (n : ℕ) : clock B.b n = B.tick n := by
  have hp : 0 < B.b := by omega
  apply (Nat.log_eq_iff (Or.inr ⟨by decide, by positivity⟩)).mpr
  have hl := Real.rpow_le_rpow_of_exponent_le (by norm_num : (1 : ℝ) ≤ 3) (B.tick_le n)
  have hu := Real.rpow_lt_rpow_of_exponent_lt (by norm_num : (1 : ℝ) < 3) (B.tick_gt n)
  rw [Real.rpow_natCast, B.power] at hl
  rw [B.power, Real.rpow_add (by norm_num : (0 : ℝ) < 3), Real.rpow_one, Real.rpow_natCast] at hu
  rw [pow_succ]
  exact_mod_cast And.intro hl hu

def cut (r b n : ℕ) := Bc r (clock b n) + K r

def starts (r b M : ℕ) : Finset ℕ :=
  (range M).filter fun n => 3^r ≤ clock b n ∧ clock b n < 3^(r+1) ∧
    3^r + 2*K r ≤ Bc r (clock b n) ∧ cut r b n < remainderStart r

theorem starts_iff (B : Mesh) (hb : 2 ≤ B.b) (r M n : ℕ) :
    n ∈ starts r B.b M ↔ n < M ∧ n ∈ B.starts r ∧ retained B r n := by
  simp only [starts, mem_filter, mem_range, cut, clock_eq B hb, B.mem_starts, retained,
    upper, and_assoc]

def pivot (r s : ℕ) := (kap r s + width r - K r) / width r
def left (r s : ℕ) := kap r s + 1 - (width r * pivot r s + width r)

theorem geometry {r s : ℕ} (hl : 3^r + 2*K r ≤ Bc r s) (hu : s < 3^(r+1)) :
    pivot r s < count r ∧ Bc r s < first r (pivot r s) + 2*K r ∧
    left r s + width r ≤ K r ∧
    ∀ t < width r, Bc r s = place r (pivot r s) t +
      2*(left r s + (width r-1-t)) + 1 := by
  have ho := odd_pow3 r
  have he := pow3_succ r
  have hk : Bc r s = 2*kap r s + 3^r + 1 ∧ K r ≤ kap r s ∧ kap r s + 1 ≤ 3^r := by
    unfold kap Bc
    unfold Bc at hl
    omega
  have hw := wpos r
  have hw' : 2*width r ≤ K r := by unfold width; omega
  have h1 := Nat.div_add_mod (kap r s + width r - K r) (width r)
  have h2 := Nat.mod_lt (kap r s + width r - K r) hw
  change width r * pivot r s + _ = _ at h1
  refine ⟨?_, ?_, ?_, ?_⟩
  · apply (Nat.le_div_iff_mul_le hw).mpr
    rw [Nat.succ_mul, Nat.mul_comm (pivot r s)]
    omega
  · unfold first
    omega
  · unfold left
    omega
  · intro t ht
    unfold place first left
    omega

def turn (r b n : ℕ) (c : ℕ → ℤ) (l : ℕ → ℕ) : ℚ :=
  (b : ℚ)^n * ∑ m ∈ range (cut r b n + 1),
    if m % 2 = 1 then (c (l m) : ℚ) * (2 / ((m : ℚ)*3^m)) else 0

def bin (r : ℕ) (z : ℚ) := ⌊(K r : ℚ) * Int.fract z⌋₊

def obsBin (r b n : ℕ) (c : ℕ → ℤ) (past : ℕ → ℕ) (i : ℕ) (x : Path (P r)) : ℚ :=
  if bin r (turn r b n c (view r past x)) = i then 1 else 0

def delta (r b n : ℕ) (c : ℕ → ℤ) (past : ℕ → ℕ) (i : ℕ) :=
  centered (pivot r (clock b n)) (obsBin r b n c past i)

def total (r b M : ℕ) (c : ℕ → ℤ) (past : ℕ → ℕ) (i : ℕ) (x : Path (P r)) :=
  ∑ n ∈ starts r b M, delta r b n c past i x

def stride (r : ℕ) := 3^r / K r + 1

abbrev Row (r : ℕ) := Fin (width r) → Fin (2*K r + 1)
abbrev Tests (r : ℕ) := Fin (K r) × Row r × Fin (6*K r + 1) × Fin (K r)

def readRow {r : ℕ} (u : Row r) (i : ℕ) : ℤ :=
  if h : i < width r then ((u ⟨i,h⟩).val : ℤ) - K r else 0

def score (r : ℕ) (past : ℕ → ℕ) (t : Tests r) : Path (P r) → ℚ :=
  total r (t.1.val+2) (t.2.2.1.val * stride r) (readRow t.2.1) past t.2.2.2.val

def choose (r : ℕ) (past : ℕ → ℕ) : Path (P r) :=
  if width r = 1 then fun _ => 1
  else descend (count r) univ (score r past) (count r) (fun _ => 1)

def state : ℕ → ℕ → ℕ
  | 0 => fun _ => 0
  | r+1 => view r (state r) (choose r (state r))

def labels (m : ℕ) := state (Nat.log 3 m + 1) m

theorem state_lt (r m : ℕ) : state r m < width r := by
  induction r generalizing m with
  | zero => exact wpos 0
  | succ r ih =>
    exact lt_of_lt_of_le (view_lt r _ _ ih m) (wmono (Nat.le_succ r))

theorem stable {r m : ℕ} (hm : m < 3^r) : labels m = state r m := by
  induction r with
  | zero => have : m = 0 := by simpa using hm
            subst m
            decide
  | succ r ih =>
    by_cases h : m < 3^r
    · rw [ih h, state, view, ite_eq_left h]
    · have hp : m ≠ 0 := by have : 0 < 3^r := by positivity
                            omega
      rw [labels, (Nat.log_eq_iff (Or.inr ⟨by decide, hp⟩)).mpr ⟨le_of_not_gt h, hm⟩]

example : labels 1 = 0 ∧ labels 3 = 0 ∧ labels 7 = 0 := by decide

end NormalityChecker.Phase86Det
