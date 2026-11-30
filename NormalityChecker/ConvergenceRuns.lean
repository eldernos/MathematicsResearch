module

public import NormalityChecker.ConvergenceDynamics

/-! # A single innovation symbol and binary transitions

At a monotone half-place lower frontier, the correction bit can be one only when
the next true digit is zero. The raw innovation is the true digit plus twice the
current correction minus the next correction. This file uses those local hypotheses
to count the symbol zero over an arbitrary finite trajectory.
-/

@[expose] public section

namespace NormalityChecker.ConvergenceRuns

open Finset

/-- A full prefix and its fractional part give the same innovation after
subtracting the scaled errors at successive shifts. -/
theorem innovation_from_phase (y r s : ℝ) :
    ⌊2 * y - s⌋ - 2 * ⌊y - r⌋ =
      ⌊2 * Int.fract y - s⌋ - 2 * ⌊Int.fract y - r⌋ := by
  have h := Int.fract_add_floor y
  have h₁ : y - r = (Int.fract y - r) + (⌊y⌋ : ℝ) := by linarith
  have h₂ : 2 * y - s = (2 * Int.fract y - s) + ((2 * ⌊y⌋ : ℤ) : ℝ) := by
    push_cast
    linarith
  rw [h₁, h₂, Int.floor_add_intCast, Int.floor_add_intCast]
  ring

/-- Exact half-open band for the rationally observable symbol zero. Here
`y` is the scaled true value and `r,s` are the two scaled residuals. -/
theorem low_iff_phase_band (y r s : ℝ) (hr : 0 ≤ r) (hr' : r ≤ 1 / 2)
    (hs' : s ≤ 1 / 2) (hmono : s ≤ 2 * r) :
    ⌊2 * y - s⌋ - 2 * ⌊y - r⌋ = 0 ↔
      r ≤ Int.fract y ∧ Int.fract y < (1 + s) / 2 := by
  rw [innovation_from_phase]
  let t := Int.fract y
  have ht : 0 ≤ t := Int.fract_nonneg y
  have ht' : t < 1 := Int.fract_lt_one y
  change ⌊2 * t - s⌋ - 2 * ⌊t - r⌋ = 0 ↔ r ≤ t ∧ t < (1 + s) / 2
  by_cases h : t < r
  · have hfloor : ⌊t - r⌋ = -1 := Int.floor_eq_iff.mpr (by push_cast; constructor <;> linarith)
    have lower : (-1 : ℤ) ≤ ⌊2 * t - s⌋ := Int.le_floor.mpr (by push_cast; linarith)
    rw [hfloor]
    constructor
    · omega
    · intro hh
      linarith [hh.1]
  · have hfloor : ⌊t - r⌋ = 0 := Int.floor_eq_iff.mpr (by push_cast; constructor <;> linarith)
    rw [hfloor]
    simp only [mul_zero, sub_zero, Int.floor_eq_iff, Int.cast_zero, zero_add]
    constructor <;> intro hh <;> constructor <;> linarith [hh.1, hh.2]

/-- The opposite anchor occurs exactly between the half next residual and
the current residual. -/
theorem high_iff_phase_band (y r s : ℝ) (hr : 0 ≤ r) (hr' : r ≤ 1 / 2)
    (hs : 0 ≤ s) :
    ⌊2 * y - s⌋ - 2 * ⌊y - r⌋ = 2 ↔
      s / 2 ≤ Int.fract y ∧ Int.fract y < r := by
  rw [innovation_from_phase]
  let t := Int.fract y
  have ht : 0 ≤ t := Int.fract_nonneg y
  have ht' : t < 1 := Int.fract_lt_one y
  change ⌊2 * t - s⌋ - 2 * ⌊t - r⌋ = 2 ↔ s / 2 ≤ t ∧ t < r
  by_cases h : t < r
  · have hfloor : ⌊t - r⌋ = -1 := Int.floor_eq_iff.mpr (by push_cast; constructor <;> linarith)
    rw [hfloor]
    constructor
    · intro he
      have hz : ⌊2 * t - s⌋ = 0 := by omega
      have hbound := (Int.floor_eq_iff.mp hz).1
      exact ⟨by push_cast at hbound; linarith, h⟩
    · intro hh
      have hz : ⌊2 * t - s⌋ = 0 := Int.floor_eq_iff.mpr (by push_cast; constructor <;> linarith [hh.1])
      omega
  · have hfloor : ⌊t - r⌋ = 0 := Int.floor_eq_iff.mpr (by push_cast; constructor <;> linarith)
    rw [hfloor]
    have hlt : ⌊2 * t - s⌋ < (2 : ℤ) := Int.floor_lt.mpr (by push_cast; linarith)
    constructor
    · omega
    · intro hh
      exact False.elim (h hh.2)

/-- An edge carries the digit at its starting vertex. -/
def edge (digit carry next raw : ℤ) : Prop :=
  0 ≤ digit ∧ digit ≤ 1 ∧ 0 ≤ carry ∧ carry ≤ 1 ∧
  0 ≤ next ∧ next ≤ 1 ∧ (carry = 1 → digit = 0) ∧
  0 ≤ raw ∧ raw = digit + 2 * carry - next

private theorem correction_bounds (y r : ℝ) (hr : 0 ≤ r) (hr' : r ≤ 1 / 2) :
    0 ≤ ⌊y⌋ - ⌊y-r⌋ ∧ ⌊y⌋ - ⌊y-r⌋ ≤ 1 := by
  have hle : ⌊y-r⌋ ≤ ⌊y⌋ := Int.floor_mono (by linarith)
  have hlt : ⌊y⌋ < ⌊y-r⌋ + 2 := by
    apply Int.floor_lt.mpr
    push_cast
    linarith [Int.lt_floor_add_one (y-r)]
  omega

/-- Every real prefix and its two half-place residuals give an admissible
edge as soon as the approximants are monotone (`s ≤ 2*r`). -/
theorem edge_of_residuals (y r s : ℝ) (hr : 0 ≤ r) (hr' : r ≤ 1 / 2)
    (hs : 0 ≤ s) (hs' : s ≤ 1 / 2) (hm : s ≤ 2*r) :
    edge (⌊2*y⌋ - 2*⌊y⌋) (⌊y⌋ - ⌊y-r⌋) (⌊2*y⌋ - ⌊2*y-s⌋)
      (⌊2*y-s⌋ - 2*⌊y-r⌋) := by
  have hd : 2*⌊y⌋ ≤ ⌊2*y⌋ := Int.le_floor.mpr (by push_cast; linarith [Int.floor_le y])
  have hd' : ⌊2*y⌋ < 2*⌊y⌋+2 := Int.floor_lt.mpr (by push_cast; linarith [Int.lt_floor_add_one y])
  have ha : 2*⌊y-r⌋ ≤ ⌊2*y-s⌋ := Int.le_floor.mpr (by push_cast; linarith [Int.floor_le (y-r)])
  obtain ⟨hc, hc'⟩ := correction_bounds y r hr hr'
  obtain ⟨hk, hk'⟩ := correction_bounds (2*y) s hs hs'
  refine ⟨by omega, by omega, hc, hc', hk, hk', ?_, by omega, by ring⟩
  intro h
  have h1 : ⌊y-r⌋ + 1 = ⌊y⌋ := by omega
  have h2 : y-r < (⌊y⌋ : ℝ) := by
    calc
      y-r < (⌊y-r⌋ : ℝ) + 1 := Int.lt_floor_add_one _
      _ = (⌊y⌋ : ℝ) := by exact_mod_cast h1
  have hh : ⌊2*y⌋ < 2*⌊y⌋+1 := Int.floor_lt.mpr (by push_cast; linarith)
  omega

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

open ConvergenceDynamics SimpleNormalityKernel

/-- The abstract edge test holds on the actual digit stream of every
monotone half-place frontier, including terminating expansions. -/
theorem edge_of_calibrated {x : ℝ} {A : ℕ → ℝ} (h : Calibrated 2 x A) (n : ℕ) :
    edge (wordAt 2 1 x n) (correction 2 x A n) (correction 2 x A (n+1))
      (innovation 2 A n) := by
  have hd : wordAt 2 1 x n < 2 := by simpa using wordAt_lt (b := 2) (by decide) 1 x n
  have hc := h.correction_cases n
  have hk := h.correction_cases (n+1)
  have he := digit_eq_innovation 2 x A n
  refine ⟨by positivity, by omega, by omega, by omega, by omega, by omega,
    fun hh => by simp [h.digit_zero_of_correction hh], h.innovation_nonneg n, ?_⟩
  norm_num at he
  omega

theorem binary_transition_count_from_frontier {x : ℝ} {A : ℕ → ℝ}
    (h : Calibrated 2 x A) (N : ℕ) :
    (∑ n ∈ range N, if wordAt 2 1 x n ≠ wordAt 2 1 x (n+1) then (1 : ℤ) else 0) ≤
      2 * (∑ n ∈ range N, if innovation 2 A n = 0 then 1 else 0) + 2 := by
  simpa using transition_count_le_twice_low_add_two
    (fun n => (wordAt 2 1 x n : ℤ)) (correction 2 x A) (innovation 2 A)
    (edge_of_calibrated h) N

end NormalityChecker.ConvergenceRuns
