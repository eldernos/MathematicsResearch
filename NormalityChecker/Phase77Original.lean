module

public import NormalityChecker.Phase77Score
public import NormalityChecker.Phase77Tag
public import NormalityChecker.Phase75Normal

@[expose] public section

open NormalityChecker

/-! Explicit instantiation at the genuine series. The two unbounded packet
hypotheses below are **not** supplied by finite arithmetic or generic deletion. -/
open Phase75Bridge Phase75Normal Phase77Tag NormalityChecker.Phase77Score
open Filter Finset
open scoped Topology Classical
noncomputable section
namespace NormalityChecker.Phase77Original

def ray : Set ℕ := {m | m ∈ oddTerms ∧ ∃ i j : ℕ, m = 3^i * 5^j}
def first := subsum ray
def rest := subsum (oddTerms \ ray)

theorem log_identity : first + rest = Real.log 2 :=
  partition (D := ray) (fun _ h => h.1)

def pass (s r : ℝ) (price : ℕ) : Prop :=
  ∀ K : ℕ, ∃ k, K ≤ k ∧ 3 ≤ k ∧
    price * ∑ w, cnt s r (poolK k) w ^ 2 < (poolK k).card ^ 2

theorem four (s r : ℝ) (h : pass s r 4) : Recurs (Switch (s + r)) := by
  have hlate : ∀ N : ℕ, ∃ P : Finset ℕ, (∀ n ∈ P, N ≤ n) ∧
      4 * ∑ w, cnt s r P w ^ 2 < P.card ^ 2 := by
    intro N
    obtain ⟨k,hk,hk3,hc⟩ := h N
    obtain ⟨-,hl,-⟩ := poolK_macroscopic k hk3
    have height : N < 5^k := lt_of_le_of_lt hk (Nat.lt_pow_self (by norm_num))
    exact ⟨poolK k,fun n hn => height.le.trans (hl n hn),hc⟩
  apply (recurs_switch_iff_halves _).mpr
  constructor
  · intro N
    obtain ⟨n,hn,hx⟩ := (late_halves s r hlate N).1
    exact ⟨n,hn,not_le.mpr hx⟩
  · exact fun N => (late_halves s r hlate N).2

theorem both_outer (h : pass first rest 4) :
    Recurs (fun n => trit (Real.log 2) n = 0) ∧
    Recurs (fun n => trit (Real.log 2) n = 2) := by
  rw [← log_identity]
  exact (recurs_switch_iff_outer _).mp (four _ _ h)

theorem middle (h : pass (first/2) (rest/2) 4) :
    Recurs (fun n => trit (Real.log 2) n = 1) := by
  have a := four _ _ h
  rw [← add_div,log_identity] at a
  simpa only [Recurs,switch_half_iff] using a

theorem direct (h : pass first rest 5) (d : ℕ) (hd : d ≤ 2) :
    Recurs (fun n => trit (Real.log 2) n = d) := by
  rw [← log_identity]
  exact pool_late_digit _ _ h d hd

/-! A deterministic potential estimate for integrated stage costs. At step j
Q j is the realized previous cost and P (j+1) the uniform next-column average. -/
theorem charge {P Q e : ℕ → ℝ}
    (hp : ∀ n, 0 ≤ P n) (hq : ∀ n, 0 ≤ Q n)
    (he : Summable e) (step : ∀ n, Q n + P (n+1) ≤ P n + e n) :
    Summable Q := by
  have bound (n : ℕ) : (∑ i ∈ range n, Q i) + P n ≤ P 0 + ∑ i ∈ range n, e i := by
    induction n with
    | zero => simp
    | succ n ih =>
      rw [sum_range_succ,sum_range_succ]
      linarith [step n]
  apply summable_of_sum_range_le hq (c := P 0 + ∑' i, |e i|)
  intro n
  have h1 : (∑ i ∈ range n, e i) ≤ ∑ i ∈ range n, |e i| :=
    sum_le_sum (fun i _ => le_abs_self _)
  have h2 := he.abs.sum_le_tsum (range n) (fun i _ => abs_nonneg _)
  linarith [bound n,hp n]

end NormalityChecker.Phase77Original
