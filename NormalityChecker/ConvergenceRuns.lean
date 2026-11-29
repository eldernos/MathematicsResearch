module

public import Mathlib.Tactic

/-! # A single innovation symbol and binary transitions

At a monotone half-place lower frontier, the correction bit can be one only when
the next true digit is zero. The raw innovation is the true digit plus twice the
current correction minus the next correction. This file uses those local hypotheses
to count the symbol zero over an arbitrary finite trajectory.
-/

@[expose] public section

namespace NormalityChecker.ConvergenceRuns

open Finset

/-- An edge carries the digit at its starting vertex. -/
def edge (digit carry next raw : ℤ) : Prop :=
  0 ≤ digit ∧ digit ≤ 1 ∧ 0 ≤ carry ∧ carry ≤ 1 ∧
  0 ≤ next ∧ next ≤ 1 ∧ (carry = 1 → digit = 0) ∧
  0 ≤ raw ∧ raw = digit + 2 * carry - next

/-- The endpoint potential is 2 at (zero, clear), 0 at (zero, carry),
and 1 at (one, clear). -/
def potential (digit carry : ℤ) : ℤ := 2 - digit - 2 * carry

private theorem potential_bounds {u c k a : ℤ} (h : edge u c k a) :
    0 ≤ potential u c ∧ potential u c ≤ 2 := by
  unfold edge at h
  unfold potential
  omega

/-- Indicator identity, including the endpoint correction. -/
theorem low_indicator {u c k a : ℤ} (h : edge u c k a) :
    (if a = 0 then (1 : ℤ) else 0) =
      (if u = 0 then 1 else 0) - (if c = 1 ∧ k = 1 then 1 else 0) + k - c := by
  unfold edge at h
  split_ifs <;> omega

/-- A pointwise integer dual certificate for the transition count. -/
theorem transition_le_low_add_potential {u v c k j a b : ℤ}
    (h : edge u c k a) (h' : edge v k j b) :
    (if u ≠ v then (1 : ℤ) else 0) ≤
      2 * (if a = 0 then 1 else 0) + potential v k - potential u c := by
  unfold edge at h h'
  unfold potential
  split_ifs <;> omega

/-- The number of low innovations equals the number of zero digits, less
adjacent double carries, up to the change in endpoint state. -/
theorem low_count_identity (digit carry raw : ℕ → ℤ)
    (h : ∀ n, edge (digit n) (carry n) (carry (n+1)) (raw n)) (N : ℕ) :
    (∑ n ∈ range N, if raw n = 0 then (1 : ℤ) else 0) =
      (∑ n ∈ range N, if digit n = 0 then 1 else 0) -
      (∑ n ∈ range N, if carry n = 1 ∧ carry (n+1) = 1 then 1 else 0) +
      carry N - carry 0 := by
  induction N with
  | zero => simp
  | succ N ih =>
    simp only [sum_range_succ]
    rw [ih, low_indicator (h N)]
    ring

/-- An endpoint-sensitive count for N consecutive pairs of digits. -/
theorem transition_count_le_low_count (digit carry raw : ℕ → ℤ)
    (h : ∀ n, edge (digit n) (carry n) (carry (n+1)) (raw n)) (N : ℕ) :
    (∑ n ∈ range N, if digit n ≠ digit (n+1) then (1 : ℤ) else 0) ≤
      2 * (∑ n ∈ range N, if raw n = 0 then 1 else 0) +
      potential (digit N) (carry N) - potential (digit 0) (carry 0) := by
  induction N with
  | zero => simp
  | succ N ih =>
    simp only [sum_range_succ]
    have step := transition_le_low_add_potential (h N) (h (N+1))
    linarith

/-- The additive constant two allows a window to cut a carry run at either end. -/
theorem transition_count_le_twice_low_add_two (digit carry raw : ℕ → ℤ)
    (h : ∀ n, edge (digit n) (carry n) (carry (n+1)) (raw n)) (N : ℕ) :
    (∑ n ∈ range N, if digit n ≠ digit (n+1) then (1 : ℤ) else 0) ≤
      2 * (∑ n ∈ range N, if raw n = 0 then 1 else 0) + 2 := by
  have hN := (potential_bounds (h N)).2
  have h0 := (potential_bounds (h 0)).1
  have hT := transition_count_le_low_count digit carry raw h N
  linarith

end NormalityChecker.ConvergenceRuns
