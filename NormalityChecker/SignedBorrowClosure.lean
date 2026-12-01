module

public import NormalityChecker.ExpansionArchitecture
public import Mathlib.NumberTheory.Harmonic.Defs
import NormalityChecker.CarryClosure
import NormalityChecker.RadixTelescoping

/-! # Signed binary carries, canonical NAF tails, and Vacca sums

Phase 37 Wave II. The carry bounds retain both endpoint contributions, and the
Vacca identity holds over the rationals at every dyadic truncation.
-/

@[expose] public section

open Finset
open scoped Topology

namespace NormalityChecker.SignedBorrowClosure

open ExpansionArchitecture (binDigit signedPrefix blockWeight blockWeightSum carryState carryStep
  selectCost)

/-- A signed floor is bounded by the two individual floors and the strict borrow indicator. -/
theorem floor_sub_bounds {p m : ℝ} (hp : 0 ≤ p) (hm : 0 ≤ m) :
    -⌊m⌋ - (if p < m then 1 else 0) ≤ ⌊p - m⌋ ∧
      ⌊p - m⌋ ≤ ⌊p⌋ - (if p < m then 1 else 0) := by
  by_cases h : p < m
  · simp only [ite_eq_left h]
    have hneg : ⌊p - m⌋ < 0 := Int.floor_lt.mpr (by simpa using sub_neg.mpr h)
    have hp' : 0 ≤ ⌊p⌋ := Int.floor_nonneg.mpr hp
    refine ⟨Int.le_floor.mpr ?_, by omega⟩
    push_cast
    linarith [Int.lt_floor_add_one m]
  · simp only [ite_eq_right h, sub_zero]
    exact ⟨(neg_nonpos.mpr (Int.floor_nonneg.mpr hm)).trans
      (Int.floor_nonneg.mpr (sub_nonneg.mpr (le_of_not_gt h))),
      Int.floor_mono (sub_le_self p hm)⟩

private theorem scaled_tail {raw : ℕ → ℤ} {T : ℕ → ℝ}
    (h : ∀ j, 2 * T j = (raw (j + 1) : ℝ) + T (j + 1)) (j : ℕ) :
    (2 : ℝ) ^ j * T 0 = (signedPrefix raw j : ℝ) + T j := by
  induction j with
  | zero => simp [signedPrefix]
  | succ j ih =>
    simp only [pow_succ', mul_assoc, ih, signedPrefix]
    push_cast
    linarith [h j]

private theorem digit_eq_of_step {raw : ℕ → ℤ} {T : ℕ → ℝ}
    (h : ∀ j, 2 * T j = (raw (j + 1) : ℝ) + T (j + 1)) (j : ℕ) :
    binDigit (T 0) j = raw (j + 1) + ⌊T (j + 1)⌋ - 2 * ⌊T j⌋ := by
  rw [binDigit, scaled_tail h (j + 1), scaled_tail h j, Int.floor_intCast_add,
    Int.floor_intCast_add, signedPrefix]
  ring

/-- The floor readout gives a binary digit, including at dyadic endpoints. -/
theorem binDigit_eq_zero_or_one (x : ℝ) (j : ℕ) :
    binDigit x j = 0 ∨ binDigit x j = 1 := by
  let y := (2 : ℝ) ^ j * x
  have hy : (2 : ℝ) ^ (j + 1) * x = 2 * Int.fract y + ((2 * ⌊y⌋ : ℤ) : ℝ) := by
    rw [pow_succ', mul_assoc]
    simp only [y, Int.fract, Int.cast_mul, Int.cast_ofNat]
    ring
  have hlow : 0 ≤ ⌊2 * Int.fract y⌋ :=
    Int.floor_nonneg.mpr (mul_nonneg (by norm_num) (Int.fract_nonneg y))
  have hhigh : ⌊2 * Int.fract y⌋ < 2 := Int.floor_lt.mpr (by
    push_cast
    linarith [Int.fract_lt_one y])
  unfold binDigit
  change ⌊(2 : ℝ) ^ (j + 1) * x⌋ - 2 * ⌊y⌋ = 0 ∨
    ⌊(2 : ℝ) ^ (j + 1) * x⌋ - 2 * ⌊y⌋ = 1
  rw [hy, Int.floor_add_intCast]
  omega

section Carry

variable {pRaw mRaw : ℕ → ℕ} {P M : ℕ → ℝ}
variable (hp : ∀ j, 2 * P j = (pRaw (j + 1) : ℝ) + P (j + 1))
variable (hm : ∀ j, 2 * M j = (mRaw (j + 1) : ℝ) + M (j + 1))

include hp hm in
private theorem difference_step (j : ℕ) :
    2 * (P j - M j) = (((pRaw (j + 1) : ℤ) - mRaw (j + 1) : ℤ) : ℝ) +
      (P (j + 1) - M (j + 1)) := by
  push_cast
  linarith [hp j, hm j]

include hp hm in
/-- The digit in position `j + 1` is the raw signed column plus the net carry. -/
theorem signed_digit_succ (j : ℕ) :
    binDigit (P 0 - M 0) j = (pRaw (j + 1) : ℤ) - mRaw (j + 1) +
      ⌊P (j + 1) - M (j + 1)⌋ - 2 * ⌊P j - M j⌋ :=
  digit_eq_of_step (raw := fun j => (pRaw j : ℤ) - mRaw j) (T := fun j => P j - M j)
    (difference_step hp hm) j

private theorem sum_carry_shift (c : ℕ → ℤ) (N : ℕ) :
    ∑ j ∈ range N, c j = (∑ j ∈ range N, c (j + 1)) + c 0 - c N := by
  induction N with
  | zero => simp
  | succ N ih => rw [sum_range_succ, sum_range_succ, ih]; ring

private theorem digit_prefix_sum {raw : ℕ → ℤ} {T : ℕ → ℝ}
    (h : ∀ j, 2 * T j = (raw (j + 1) : ℝ) + T (j + 1)) (N : ℕ) :
    (∑ j ∈ range N, binDigit (T 0) j) = (∑ j ∈ range N, raw (j + 1)) -
      (∑ j ∈ range N, ⌊T (j + 1)⌋) + 2 * ⌊T N⌋ - 2 * ⌊T 0⌋ := by
  simp only [digit_eq_of_step h, sum_sub_distrib, sum_add_distrib, ← mul_sum]
  rw [sum_carry_shift (fun j => ⌊T j⌋) N]
  ring

include hp hm in
/-- Exact finite-prefix conservation for the signed stream. -/
theorem signed_prefix_sum (N : ℕ) :
    (∑ j ∈ range N, binDigit (P 0 - M 0) j) =
      (∑ j ∈ range N, ((pRaw (j + 1) : ℤ) - mRaw (j + 1))) -
      (∑ j ∈ range N, ⌊P (j + 1) - M (j + 1)⌋) + 2 * ⌊P N - M N⌋ - 2 * ⌊P 0 - M 0⌋ :=
  digit_prefix_sum (raw := fun j => (pRaw j : ℤ) - mRaw j) (T := fun j => P j - M j)
    (difference_step hp hm) N

include hp hm in
/-- Lower bounds on the zero and one counts, with exact initial and terminal carry terms. -/
theorem signed_prefix_conservation (hP : ∀ j, 0 ≤ P j) (hM : ∀ j, 0 ≤ M j) (N : ℕ) :
    ((∑ j ∈ range N, (if P (j + 1) ≥ M (j + 1) then 1 else 0 : ℤ)) +
      (∑ j ∈ range N, binDigit (M 0) j) - (∑ j ∈ range N, (pRaw (j + 1) : ℤ)) +
      2 * (⌊M 0⌋ - ⌊M N⌋) + 2 * (⌊P 0 - M 0⌋ - ⌊P N - M N⌋) ≤
      ∑ j ∈ range N, (1 - binDigit (P 0 - M 0) j)) ∧
    ((∑ j ∈ range N, (if P (j + 1) < M (j + 1) then 1 else 0 : ℤ)) +
      (∑ j ∈ range N, binDigit (P 0) j) - (∑ j ∈ range N, (mRaw (j + 1) : ℤ)) +
      2 * (⌊P 0⌋ - ⌊P N⌋) + 2 * (⌊P N - M N⌋ - ⌊P 0 - M 0⌋) ≤
      ∑ j ∈ range N, binDigit (P 0 - M 0) j) := by
  classical
  have hzero := sum_le_sum (s := range N) fun j _ =>
    (floor_sub_bounds (hP (j + 1)) (hM (j + 1))).1
  have hone := sum_le_sum (s := range N) fun j _ =>
    (floor_sub_bounds (hP (j + 1)) (hM (j + 1))).2
  have hcount : (∑ j ∈ range N, (if P (j + 1) ≥ M (j + 1) then 1 else 0 : ℤ)) +
      (∑ j ∈ range N, (if P (j + 1) < M (j + 1) then 1 else 0 : ℤ)) = (N : ℤ) := by
    rw [← sum_add_distrib]
    have hterm (j : ℕ) : (if P (j + 1) ≥ M (j + 1) then 1 else 0 : ℤ) +
        (if P (j + 1) < M (j + 1) then 1 else 0 : ℤ) = 1 := by
      by_cases h : P (j + 1) < M (j + 1)
      · simp [h, not_le.mpr h]
      · simp [h, le_of_not_gt h]
    simp [hterm]
  have hpsum := digit_prefix_sum (raw := fun j => (pRaw j : ℤ)) (by simpa using hp) N
  have hmsum := digit_prefix_sum (raw := fun j => (mRaw j : ℤ)) (by simpa using hm) N
  have hzsum := signed_prefix_sum hp hm N
  simp only [sum_sub_distrib, sum_neg_distrib] at hzero hone hzsum
  constructor
  · simp only [sum_sub_distrib, sum_const, card_range, nsmul_eq_mul, mul_one]
    omega
  · omega

end Carry

private theorem carry_window_balance {b : ℕ} (hb : 0 < b) {a c : ℕ → ℚ}
    (h : ∀ i, a (i + 1) + c (i + 1) = b * c i) (j w : ℕ) :
    c j = (∑ i ∈ range w, a (j + i + 1) / (b : ℚ) ^ (i + 1)) + c (j + w) / (b : ℚ) ^ w := by
  have hq : (b : ℚ) ≠ 0 := by exact_mod_cast hb.ne'
  have hstep (i : ℕ) : a (j + i + 1) / (b : ℚ) =
      0 + c (j + i) - c (j + (i + 1)) / (b : ℚ) := by
    rw [zero_add, ← Nat.add_assoc]
    field_simp [hq]
    linear_combination h (j + i)
  have ht := radix_telescope_prefix hb (fun i => a (j + i + 1) / (b : ℚ)) (fun _ => 0)
    (fun i => c (j + i)) hstep w
  simp only [div_div, ← pow_succ', zero_div, sum_const_zero, zero_add, Nat.add_zero] at ht
  linarith

/-- The raw-minus-digit balance over a finite window with its right-boundary carry. -/
theorem carry_window_identity {b : ℕ} (hb : 0 < b) {R c d : ℕ → ℕ}
    (h : ∀ i, R (i + 1) + c (i + 1) = d (i + 1) + b * c i) (j w : ℕ) :
    (c j : ℚ) = (∑ i ∈ range w, ((R (j + i + 1) : ℚ) - d (j + i + 1)) /
      (b : ℚ) ^ (i + 1)) + (c (j + w) : ℚ) / (b : ℚ) ^ w := by
  apply carry_window_balance hb (a := fun i => (R i : ℚ) - d i) (c := fun i => (c i : ℚ))
  intro i
  have hi : (R (i + 1) : ℚ) + c (i + 1) = d (i + 1) + b * c i := by exact_mod_cast h i
  linarith

/-- Exact carry overflow over a window, retaining the capped slack and the right-boundary
overflow. The only dynamical input is the carry recurrence. -/
theorem carry_overflow_window_identity {b : ℕ} (hb : 0 < b) {R c d : ℕ → ℕ}
    (h : ∀ i, R (i + 1) + c (i + 1) = d (i + 1) + b * c i) (MR Mc j w : ℕ) :
    let slack (i : ℕ) : ℚ := (d (i + 1) : ℚ) + b * min (c i) Mc -
      min (R (i + 1)) MR - min (c (i + 1)) Mc
    ((c j - Mc : ℕ) : ℚ) = (∑ i ∈ range w, (((R (j + i + 1) - MR : ℕ) : ℚ) -
      slack (j + i)) / (b : ℚ) ^ (i + 1)) + ((c (j + w) - Mc : ℕ) : ℚ) / (b : ℚ) ^ w := by
  intro slack
  refine carry_window_balance hb (a := fun i => ((R i - MR : ℕ) : ℚ) - slack (i - 1))
    (c := fun i => ((c i - Mc : ℕ) : ℚ)) (fun i => ?_) j w |>.trans ?_
  · have hi : ((R (i + 1) - MR : ℕ) : ℚ) + ((c (i + 1) - Mc : ℕ) : ℚ) -
        b * ((c i - Mc : ℕ) : ℚ) = slack i := by
      dsimp only [slack]
      exact_mod_cast CarryClosure.split_cap MR Mc (h i)
    simp only [Nat.add_sub_cancel]
    linarith
  · simp only [Nat.add_sub_cancel]

/-- A signed binary digit sequence is in nonadjacent form when adjacent digits cannot both be
nonzero. The absolute-value condition specifies the alphabet `{-1, 0, 1}`. -/
def IsCanonicalNAF (e : ℕ → ℤ) : Prop :=
  (∀ j, |e j| ≤ 1) ∧ ∀ j, e j * e (j + 1) = 0

private theorem naf_digit_abs_le {e : ℕ → ℤ} (he : IsCanonicalNAF e) (j : ℕ) :
    |(e j : ℝ)| ≤ 1 := by exact_mod_cast he.1 j

/-- Each finite NAF tail is bounded by the geometric sum `1/2 + 1/8 + ⋯ = 2/3`. -/
theorem naf_prefix_abs_le {e : ℕ → ℤ} (he : IsCanonicalNAF e) (j n : ℕ) :
    |∑ k ∈ range n, (e (j + k + 1) : ℝ) / 2 ^ (k + 1)| ≤ 2 / 3 := by
  induction n using Nat.twoStepInduction generalizing j with
  | zero => norm_num
  | one =>
    simp only [sum_range_one, Nat.zero_add, Nat.add_zero, pow_one, abs_div,
      abs_of_nonneg (by norm_num : (0 : ℝ) ≤ 2)]
    linarith [naf_digit_abs_le he (j + 1)]
  | more n ih _ =>
    have hpair : |(e (j + 1) : ℝ) / 2 + (e (j + 2) : ℝ) / 4| ≤ 1 / 2 := by
      have hadj : e (j + 1) * e (j + 2) = 0 := he.2 (j + 1)
      rcases mul_eq_zero.mp hadj with h | h
      · rw [h]
        norm_num [abs_div, abs_of_nonneg (by norm_num : (0 : ℝ) ≤ 4)]
        linarith [naf_digit_abs_le he (j + 2)]
      · rw [h]
        norm_num [abs_div, abs_of_nonneg (by norm_num : (0 : ℝ) ≤ 2)]
        linarith [naf_digit_abs_le he (j + 1)]
    have hsplit : (∑ k ∈ range (n + 2), (e (j + k + 1) : ℝ) / 2 ^ (k + 1)) =
        ((e (j + 1) : ℝ) / 2 + (e (j + 2) : ℝ) / 4) +
          (∑ k ∈ range n, (e (j + 2 + k + 1) : ℝ) / 2 ^ (k + 1)) / 4 := by
      rw [sum_range_succ', sum_range_succ', sum_div]
      have hshift : (∑ k ∈ range n, (e (j + (k + 1 + 1) + 1) : ℝ) /
          2 ^ (k + 1 + 1 + 1)) =
          ∑ k ∈ range n, ((e (j + 2 + k + 1) : ℝ) / 2 ^ (k + 1)) / 4 := by
        apply sum_congr rfl
        intro k _
        rw [div_div, show k + 1 + 1 + 1 = (k + 1) + 2 by omega, pow_add]
        rw [show j + (k + 1 + 1) + 1 = j + 2 + k + 1 by omega]
        norm_num
      rw [hshift]
      norm_num
      ring
    rw [hsplit]
    refine (abs_add_le _ _).trans ?_
    rw [abs_div, abs_of_nonneg (by norm_num : (0 : ℝ) ≤ 4)]
    linarith [ih (j + 2)]

/-- Every infinite canonical NAF tail has absolute value at most `2/3`. -/
theorem naf_tail_abs_le {e : ℕ → ℤ} (he : IsCanonicalNAF e) (j : ℕ) :
    |∑' k : ℕ, (e (j + k + 1) : ℝ) / 2 ^ (k + 1)| ≤ 2 / 3 := by
  have hgeom : Summable (fun k : ℕ => (1 : ℝ) / 2 ^ (k + 1)) := by
    simpa only [pow_succ', div_div] using (hasSum_geometric_two' 1).summable
  have hs : Summable (fun k : ℕ => (e (j + k + 1) : ℝ) / 2 ^ (k + 1)) := by
    refine hgeom.of_norm_bounded fun k => ?_
    have hpos : 0 < (2 : ℝ) ^ (k + 1) := by positivity
    rw [Real.norm_eq_abs, abs_div, abs_of_nonneg hpos.le]
    exact div_le_div_of_nonneg_right (naf_digit_abs_le he _) hpos.le
  exact le_of_tendsto hs.hasSum.tendsto_sum_nat.abs
    (Filter.Eventually.of_forall fun n => naf_prefix_abs_le he j n)

/-- Integer floor carries of NAF tails are exactly restricted to the two states `0` and `-1`. -/
theorem naf_floor_eq_zero_or_neg_one {e : ℕ → ℤ} (he : IsCanonicalNAF e) (j : ℕ) :
    let c := ⌊∑' k : ℕ, (e (j + k + 1) : ℝ) / 2 ^ (k + 1)⌋
    c = 0 ∨ c = -1 := by
  dsimp only
  have ⟨hlow, hhigh⟩ := abs_le.mp (naf_tail_abs_le he j)
  have hlo : -1 ≤ ⌊∑' k : ℕ, (e (j + k + 1) : ℝ) / 2 ^ (k + 1)⌋ :=
    Int.le_floor.mpr (by push_cast; linarith)
  have hhi : ⌊∑' k : ℕ, (e (j + k + 1) : ℝ) / 2 ^ (k + 1)⌋ < 1 :=
    Int.floor_lt.mpr (by push_cast; linarith)
  omega

private theorem carryStep_attained (d : ℕ) (v : ℕ × ℕ) (t : ℤ) (hd : d ≤ 1)
    (ht : 0 ≤ t ∧ t ≤ 1) :
    ∃ s : ℤ, (0 ≤ s ∧ s ≤ 1) ∧ |(d : ℤ) + t - 2 * s| ≤ 1 ∧
      (selectCost t (carryStep d v) : ℤ) = selectCost s v + |(d : ℤ) + t - 2 * s| := by
  obtain ⟨a, b⟩ := v
  let s : ℤ := if (d : ℤ) = t then t else if a ≤ b then 0 else 1
  refine ⟨s, ?_⟩
  rcases (by omega : d = 0 ∨ d = 1) with rfl | rfl <;>
    rcases (by omega : t = 0 ∨ t = 1) with rfl | rfl <;>
    by_cases hab : a ≤ b <;> norm_num [s, carryStep, selectCost, min_def, hab]

private def pathDigit (G : ℕ → ℕ) (e : ℕ → ℤ) (i : ℕ) : ℤ :=
  (G (i + 1) % 2 : ℕ) + e (i + 1) - 2 * e i

private theorem carryState_attained (G : ℕ → ℕ) (hG : ∀ k, G (k + 1) / 2 = G k)
    (L : ℕ) (t : ℤ) (ht : 0 ≤ t ∧ t ≤ 1) :
    ∃ e : ℕ → ℤ, e L = t ∧ (∀ i ≤ L, 0 ≤ e i ∧ e i ≤ 1) ∧
      (∀ i < L, |pathDigit G e i| ≤ 1) ∧
      (∑ i ∈ range L, |pathDigit G e i|) = selectCost t (carryState L (G L)) := by
  induction L generalizing t with
  | zero => exact ⟨fun _ => t, rfl, fun _ _ => ht, by simp, by simp [carryState, selectCost]⟩
  | succ L ih =>
    let d := G (L + 1) % 2
    have hd : d ≤ 1 := Nat.le_of_lt_succ (Nat.mod_lt _ (by decide))
    obtain ⟨s, hs, hvalid, hcost⟩ := carryStep_attained d (carryState L (G L)) t hd ht
    obtain ⟨e, he, hstates, hdigits, hsum⟩ := ih s hs
    let e' (i : ℕ) := if i = L + 1 then t else e i
    have hend : e' (L + 1) = t := by simp [e']
    have hkeep (i : ℕ) (hi : i ≤ L) : e' i = e i := by simp [e', show i ≠ L + 1 by omega]
    have hkeep_digit (i : ℕ) (hi : i < L) : pathDigit G e' i = pathDigit G e i := by
      unfold pathDigit
      rw [hkeep (i + 1) (by omega), hkeep i hi.le]
    have hlast : pathDigit G e' L = (d : ℤ) + t - 2 * s := by
      unfold pathDigit
      rw [hend, hkeep L le_rfl, he]
    refine ⟨e', hend, ?_, ?_, ?_⟩
    · intro i hi
      rcases (by omega : i ≤ L ∨ i = L + 1) with h | rfl
      · simpa only [hkeep i h] using hstates i h
      · rwa [hend]
    · intro i hi
      rcases (by omega : i < L ∨ i = L) with h | rfl
      · simpa only [hkeep_digit i h] using hdigits i h
      · rwa [hlast]
    · have hstate : carryState (L + 1) (G (L + 1)) = carryStep d (carryState L (G L)) := by
        rw [carryState, hG]
      rw [sum_range_succ, hlast, hstate, hcost,
        sum_congr rfl (fun i hi => congrArg abs (hkeep_digit i (mem_range.mp hi))), hsum]

/-- The block automaton attains its cost on a path using only binary carry states and signed
digits in `{-1, 0, 1}`. Together with `ExpansionArchitecture.blockWeight_le_pathCost`, this
identifies `blockWeight` with the free-boundary minimum. -/
theorem blockWeight_attained (G : ℕ → ℕ) (hG : ∀ k, G (k + 1) / 2 = G k) (L : ℕ) :
    ∃ e : ℕ → ℤ, (∀ i ≤ L, 0 ≤ e i ∧ e i ≤ 1) ∧
      (∀ i < L, |((G (i + 1) % 2 : ℕ) : ℤ) + e (i + 1) - 2 * e i| ≤ 1) ∧
      (∑ i ∈ range L, |((G (i + 1) % 2 : ℕ) : ℤ) + e (i + 1) - 2 * e i|) =
        blockWeight L (G L) := by
  let v := carryState L (G L)
  let t : ℤ := if v.1 ≤ v.2 then 0 else 1
  have ht : 0 ≤ t ∧ t ≤ 1 := by dsimp [t]; split_ifs <;> decide
  have hmin : selectCost t (carryState L (G L)) = blockWeight L (G L) := by
    change selectCost t v = min v.1 v.2
    by_cases h : v.1 ≤ v.2 <;> simp [t, selectCost, min_def, h]
  obtain ⟨e, _, hstates, hdigits, hsum⟩ := carryState_attained G hG L t ht
  exact ⟨e, hstates, hdigits, by simpa only [pathDigit, hmin] using hsum⟩

/-- Exhaustive integer totals of the existing two-state block automaton at lengths `2`, `3`,
and `4`. The starting and ending carry are free. -/
theorem naf_block_weight_sums : blockWeightSum 2 = 2 ∧ blockWeightSum 3 = 6 ∧
    blockWeightSum 4 = 18 := by decide

/-- Dividing the exact totals by `L * 2^L` gives the three normalized block floors. -/
theorem naf_block_floors :
    (blockWeightSum 2 : ℚ) / (2 * 2 ^ 2) = 1 / 4 ∧
    (blockWeightSum 3 : ℚ) / (3 * 2 ^ 3) = 1 / 4 ∧
    (blockWeightSum 4 : ℚ) / (4 * 2 ^ 4) = 9 / 32 := by
  rw [naf_block_weight_sums.1, naf_block_weight_sums.2.1, naf_block_weight_sums.2.2]
  norm_num

private def alternatingReciprocal (n : ℕ) : ℚ := (-1 : ℚ) ^ n / n

/-- The Vacca partial sum through `N`, with weights `(-1)^k * log₂(k) / k` for `1 ≤ k ≤ N`. -/
def vacca (N : ℕ) : ℚ :=
  ∑ i ∈ range N, (Nat.log 2 (i + 1) : ℚ) * ((-1 : ℚ) ^ (i + 1) / (i + 1 : ℕ))

private def alternatingSum (N : ℕ) : ℚ :=
  ∑ i ∈ range N, alternatingReciprocal (i + 1)

private theorem alternatingSum_succ (n : ℕ) :
    alternatingSum (n + 1) = alternatingSum n + alternatingReciprocal (n + 1) := by
  simp only [alternatingSum, sum_range_succ]

private theorem alternatingSum_even (n : ℕ) :
    alternatingSum (2 * n) = harmonic n - harmonic (2 * n) := by
  induction n with
  | zero => simp [alternatingSum]
  | succ n ih =>
    rw [show 2 * (n + 1) = 2 * n + 1 + 1 by omega, alternatingSum_succ (2 * n + 1),
      alternatingSum_succ (2 * n), ih, harmonic_succ (2 * n + 1),
      harmonic_succ (2 * n), harmonic_succ n]
    simp only [alternatingReciprocal, pow_succ, pow_mul, Nat.cast_add, Nat.cast_mul,
      Nat.cast_one, Nat.cast_ofNat]
    norm_num
    have h : (2 * (n : ℚ) + 1 + 1) = 2 * ((n : ℚ) + 1) := by ring
    rw [h]
    simp only [mul_inv_rev]
    ring

private theorem alternatingSum_dyadic (m : ℕ) :
    alternatingSum (2 ^ (m + 1) - 1) = harmonic (2 ^ m - 1) - harmonic (2 ^ (m + 1) - 1) := by
  have hpos : 0 < (2 : ℕ) ^ m := by positivity
  rw [show 2 ^ (m + 1) - 1 = 2 * (2 ^ m - 1) + 1 by rw [pow_succ']; omega,
    alternatingSum_succ, alternatingSum_even, harmonic_succ]
  simp [alternatingReciprocal, pow_succ, pow_mul, div_eq_mul_inv, sub_eq_add_neg]
  ring

private theorem vacca_dyadic_step (m : ℕ) :
    vacca (2 ^ (m + 2) - 1) = vacca (2 ^ (m + 1) - 1) + (m + 1 : ℚ) *
      (alternatingSum (2 ^ (m + 2) - 1) - alternatingSum (2 ^ (m + 1) - 1)) := by
  let a := (2 : ℕ) ^ (m + 1) - 1
  let b := (2 : ℕ) ^ (m + 2) - 1
  have hab : a ≤ b := Nat.sub_le_sub_right (Nat.pow_le_pow_right (by decide) (by omega)) _
  change vacca b = vacca a + (m + 1 : ℚ) * (alternatingSum b - alternatingSum a)
  have hblock : ∀ i ∈ Ico a b, Nat.log 2 (i + 1) = m + 1 := by
    intro i hi
    have ⟨hi₁, hi₂⟩ := mem_Ico.mp hi
    rw [Nat.log_eq_iff (Or.inr ⟨by decide, Nat.succ_ne_zero i⟩)]
    change (2 : ℕ) ^ (m + 1) ≤ i + 1 ∧ i + 1 < 2 ^ (m + 2)
    dsimp only [a, b] at hi₁ hi₂
    have ha : 0 < (2 : ℕ) ^ (m + 1) := by positivity
    omega
  have hsplit : alternatingSum b - alternatingSum a =
      ∑ i ∈ Ico a b, alternatingReciprocal (i + 1) := by
    unfold alternatingSum
    rw [← sum_range_add_sum_Ico _ hab, add_sub_cancel_left]
  rw [hsplit, mul_sum, vacca, vacca, ← sum_range_add_sum_Ico _ hab]
  congr 1
  exact sum_congr rfl fun i hi => by
    rw [hblock i hi, Nat.cast_add, Nat.cast_one, alternatingReciprocal]

/-- Abel summation at powers of two with the last term omitted from each harmonic number. -/
theorem vacca_dyadic (m : ℕ) :
    vacca (2 ^ (m + 1) - 1) = (m + 1 : ℚ) * harmonic (2 ^ m - 1) -
      (m : ℚ) * harmonic (2 ^ (m + 1) - 1) := by
  induction m with
  | zero => norm_num [vacca]
  | succ m ih =>
    rw [vacca_dyadic_step m, ih, alternatingSum_dyadic (m + 1), alternatingSum_dyadic m]
    push_cast
    ring

/-- The harmonic combination at powers of two is the Vacca sum plus its exact endpoint term. -/
theorem vacca_harmonic_identity (m : ℕ) :
    (m + 1 : ℚ) * harmonic (2 ^ m) - (m : ℚ) * harmonic (2 ^ (m + 1)) =
      vacca (2 ^ (m + 1) - 1) + (m + 2 : ℚ) / 2 ^ (m + 1) := by
  have hrec (j : ℕ) : harmonic (2 ^ j) = harmonic (2 ^ j - 1) + ((2 : ℚ) ^ j)⁻¹ := by
    have hpos : 0 < (2 : ℕ) ^ j := by positivity
    have h : (2 : ℕ) ^ j - 1 + 1 = 2 ^ j := Nat.sub_add_cancel hpos
    have hstep := harmonic_succ (2 ^ j - 1)
    rw [h] at hstep
    simpa only [Nat.cast_pow, Nat.cast_ofNat] using hstep
  rw [hrec m, hrec (m + 1), vacca_dyadic, pow_succ (2 : ℚ) m]
  field_simp
  ring

end NormalityChecker.SignedBorrowClosure
