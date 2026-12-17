module

public import NormalityChecker.Phase57QuadraticFamily
public import NormalityChecker.ConvergenceDynamics
import Mathlib.RingTheory.IntegralClosure.IntegrallyClosed
import Mathlib.Tactic

/-!
# Positive cubic and quartic binary carries

The carry is the integer obtained by truncating the polynomial's ordered convolution
at a total index. Evaluation at the dyadic prefix includes additional columns, so the
scaled dyadic-prefix remainder has a separate identity.

This module covers the finite carry estimates. The weak-limit transfer to
`(K_d β_d)^(1/d)` is a paper proof. The GF-496 sector exclusions, including the
435-leaf quadratic cover used for the quartic bound, use finite certificates.
-/

open Finset
open scoped BigOperators

@[expose] public section

noncomputable section

namespace NormalityChecker.Phase65HigherDegreeCarry

open ClassicalDigitBounds SimpleNormalityKernel ConvergenceDynamics

/-- One-based positions of the greedy binary ones through position `N`. -/
def onePositions (y : ℝ) (N : ℕ) : Finset ℕ :=
  ((range N).filter fun i => wordAt 2 1 y i = 1).image Nat.succ

private theorem mem_onePositions {y : ℝ} {N i : ℕ} :
    i ∈ onePositions y N ↔ 0 < i ∧ i ≤ N ∧ wordAt 2 1 y (i - 1) = 1 := by
  simp only [onePositions, mem_image, mem_filter, mem_range]
  constructor
  · rintro ⟨k, ⟨hk, ha⟩, rfl⟩
    exact ⟨Nat.succ_pos _, hk, by simpa using ha⟩
  · rintro ⟨hi, hN, ha⟩
    exact ⟨i - 1, ⟨by omega, ha⟩, by omega⟩

/-- The one-based support has the repository's greedy binary word count. -/
theorem card_onePositions (y : ℝ) (N : ℕ) :
    (onePositions y N).card = wordCount 2 1 y 1 N := by
  rw [onePositions, card_image_of_injective _ Nat.succ_injective]
  rfl

/-- The sum of the positions in an ordered tuple. -/
def tupleSum {h : ℕ} (a : Fin h → ℕ) : ℕ := ∑ i, a i

/-- The ordered tuples of entries in a finite set with prescribed sum. -/
def tuples (E : Finset ℕ) (h j : ℕ) : Finset (Fin h → ℕ) :=
  (Fintype.piFinset fun _ : Fin h => E).filter fun a => tupleSum a = j

private theorem mem_tuples {E : Finset ℕ} {h j : ℕ} {a : Fin h → ℕ} :
    a ∈ tuples E h j ↔ (∀ i, a i ∈ E) ∧ tupleSum a = j := by
  simp [tuples, Fintype.mem_piFinset]

private theorem coord_le {h : ℕ} (a : Fin h → ℕ) (i : Fin h) : a i ≤ tupleSum a :=
  single_le_sum (f := a) (fun _ _ => Nat.zero_le _) (mem_univ i)

private theorem tuples_cutoff (y : ℝ) {j N : ℕ} (hj : j ≤ N) (h : ℕ) :
    tuples (onePositions y j) h j = tuples (onePositions y N) h j := by
  ext a
  simp only [mem_tuples, mem_onePositions]
  constructor
  · rintro ⟨ha, hs⟩
    exact ⟨fun i => ⟨(ha i).1, (ha i).2.1.trans hj, (ha i).2.2⟩, hs⟩
  · rintro ⟨ha, hs⟩
    exact ⟨fun i => ⟨(ha i).1, hs ▸ coord_le a i, (ha i).2.2⟩, hs⟩

/-- Ordered tuples of greedy binary one-positions whose entries sum to `j`. -/
def orderedColumn (y : ℝ) (h j : ℕ) : ℕ := (tuples (onePositions y j) h j).card

/-- The polynomial with a monic degree-`d` term and lower coefficients `b h`
at degrees `h+1`. -/
def polyValue (d : ℕ) (b : ℕ → ℕ) (z : ℝ) : ℝ :=
  z ^ d + ∑ h ∈ range (d - 1), (b h : ℝ) * z ^ (h + 1)

/-- The column mass contributed by all terms below the leading degree. -/
def lowerColumn (y : ℝ) (d : ℕ) (b : ℕ → ℕ) (j : ℕ) : ℕ :=
  ∑ h ∈ range (d - 1), b h * orderedColumn y (h + 1) j

/-- Total weighted polynomial column, including the monic term. -/
def weightedColumn (y : ℝ) (d : ℕ) (b : ℕ → ℕ) (j : ℕ) : ℕ :=
  orderedColumn y d j + lowerColumn y d b j

/-- Positive-orientation integer carry, defined by the exact binary recurrence. -/
def carry (y : ℝ) (d : ℕ) (b : ℕ → ℕ) (C : ℕ) : ℕ → ℤ :=
  Nat.rec (C : ℤ) fun j T => 2 * T - weightedColumn y d b (j + 1)

theorem carry_zero (y : ℝ) (d : ℕ) (b : ℕ → ℕ) (C : ℕ) :
    carry y d b C 0 = C := rfl

theorem carry_succ (y : ℝ) (d : ℕ) (b : ℕ → ℕ) (C j : ℕ) :
    carry y d b C (j + 1) = 2 * carry y d b C j - weightedColumn y d b (j + 1) :=
  rfl

/-- Potential for a reduced positive carry. -/
def potential (v : ℤ) : ℤ := if v = 1 then 4 else if v = 4 then -2 else 0

private theorem potential_bounds (v : ℤ) : -2 ≤ potential v ∧ potential v ≤ 4 := by
  by_cases h1 : v = 1 <;> by_cases h4 : v = 4 <;> simp [potential, h1, h4]

/-- Consecutive positive reduced carries supply a baseline of three per pair. -/
theorem reduced_pair {x y w : ℤ} (hx : 1 ≤ x) (hy : 1 ≤ y)
    (h : y = 2 * x - 3 * w) : 3 ≤ x + y := by omega

/-- The local charge inequality for a positive reduced carry step. -/
theorem reduced_charge {x y w : ℤ} (hx : 1 ≤ x) (hy : 1 ≤ y) (hw : 0 ≤ w)
    (h : y = 2 * x - 3 * w) :
    6 + 9 * max (w - 1) 0 ≤ 6 * x - 2 * y + potential x - potential y := by
  by_cases hzero : w = 0
  · have hy' : y = 2 * x := by omega
    rw [hzero, hy']
    norm_num
    rcases (show x = 1 ∨ x = 2 ∨ x = 3 ∨ x = 4 ∨ 5 ≤ x by omega) with
      rfl | rfl | rfl | rfl | hx'
    · decide
    · decide
    · decide
    · decide
    · have hpx : potential x = 0 := by simp [potential, show x ≠ 1 by omega, show x ≠ 4 by omega]
      have hpy : potential (2 * x) = 0 := by
        simp [potential, show 2 * x ≠ 1 by omega, show 2 * x ≠ 4 by omega]
      omega
  · rw [max_eq_left (show 0 ≤ w - 1 by omega)]
    by_cases hOne : y = 1
    · have hpx : potential x = 0 := by simp [potential, show x ≠ 1 by omega, show x ≠ 4 by omega]
      have hpy : potential y = 4 := by simp [potential, hOne]
      omega
    · have hpx := (potential_bounds x).1
      have hpy : potential y ≤ 0 := by
        simp only [potential, ite_eq_right hOne]
        split <;> omega
      omega

private theorem sum_difference (f : ℕ → ℤ) {U V : ℕ} (h : U ≤ V) :
    (∑ j ∈ Ico U V, (f j - f (j + 1))) = f U - f V := by
  rw [sum_sub_distrib, sum_Ico_eq_sub _ h, sum_Ico_eq_sub _ h]
  linarith [sum_range_succ f V, sum_range_succ' f V, sum_range_succ f U, sum_range_succ' f U]

/-- Exact boundary form of the three-quarter excess-retention inequality.
Here step `j` takes `v j` to `v (j+1)` with weight `w j`. -/
theorem reduced_excess_interval {v w : ℕ → ℤ} {U V : ℕ} (hUV : U ≤ V)
    (hv : ∀ j, 1 ≤ v j) (hw : ∀ j, 0 ≤ w j)
    (step : ∀ j, v (j + 1) = 2 * v j - 3 * w j) :
    6 * ((V : ℤ) - U) + 9 * (∑ j ∈ Ico U V, max (w j - 1) 0) +
      2 * (v U - v V) - potential (v U) + potential (v V) ≤
      12 * (∑ j ∈ Ico U V, w j) := by
  have h := sum_le_sum (s := Ico U V) fun j _ =>
    reduced_charge (hv j) (hv (j + 1)) (hw j) (step j)
  have he (j : ℕ) :
      6 * v j - 2 * v (j + 1) + potential (v j) - potential (v (j + 1)) =
      12 * w j - 2 * (v j - v (j + 1)) +
        (potential (v j) - potential (v (j + 1))) := by linarith [step j]
  simp_rw [he, sum_add_distrib, sum_sub_distrib, ← mul_sum] at h
  rw [sum_difference v hUV] at h
  have hp := sum_difference (potential ∘ v) hUV
  simp only [Function.comp_apply, sum_sub_distrib] at hp
  rw [hp] at h
  simp only [sum_const, nsmul_eq_mul, Nat.card_Ico, Nat.cast_sub hUV] at h
  omega

/-- Alternating carries attain the baseline with zero excess. The four-step cycle
attains the three-quarter excess coefficient with positive excess and equal endpoints. -/
theorem reduced_sharp_cycles :
    (∃ v w : ℕ → ℤ, v 2 = v 0 ∧ (∀ j, 1 ≤ v j ∧ 0 ≤ w j ∧
      v (j + 1) = 2 * v j - 3 * w j) ∧ (∑ j ∈ range 2, w j) = 1 ∧
      (∑ j ∈ range 2, max (w j - 1) 0) = 0) ∧
    (∃ v w : ℕ → ℤ, v 4 = v 0 ∧ (∀ j, 1 ≤ v j ∧ 0 ≤ w j ∧
      v (j + 1) = 2 * v j - 3 * w j) ∧ (∑ j ∈ range 4, w j) = 5 ∧
      (∑ j ∈ range 4, max (w j - 1) 0) = 4) := by
  constructor
  · refine ⟨fun j => if j % 2 = 0 then 1 else 2, fun j => if j % 2 = 0 then 0 else 1,
      by decide, ?_, by decide, by decide⟩
    intro j
    rcases (show j % 2 = 0 ∨ j % 2 = 1 by omega) with hj | hj
    · simp [hj, show (j + 1) % 2 = 1 by omega]
    · simp [hj, show (j + 1) % 2 = 0 by omega]
  · refine ⟨fun j => 2 ^ (j % 4), fun j => if j % 4 = 3 then 5 else 0,
      by decide, ?_, by decide, by decide⟩
    intro j
    rcases (show j % 4 = 0 ∨ j % 4 = 1 ∨ j % 4 = 2 ∨ j % 4 = 3 by omega) with
      hj | hj | hj | hj
    · norm_num [hj, show (j + 1) % 4 = 1 by omega]
    · norm_num [hj, show (j + 1) % 4 = 2 by omega]
    · norm_num [hj, show (j + 1) % 4 = 3 by omega]
    · norm_num [hj, show (j + 1) % 4 = 0 by omega]

private theorem bit_indicator (y : ℝ) (i N : ℕ) (hi : i ≤ N) :
    (if i ∈ onePositions y N then 1 else 0 : ℕ) = (binaryCoefficient y i).toNat := by
  cases i with
  | zero => simp [mem_onePositions, binaryCoefficient]
  | succ i =>
    have hb := wordAt_lt (b := 2) (by decide) 1 y i
    simp only [pow_one] at hb
    simp only [mem_onePositions, Nat.succ_pos, hi, Nat.add_sub_cancel, true_and,
      binaryCoefficient, Int.toNat_natCast]
    split <;> omega

private theorem tupleSum_cons {h : ℕ} (x : ℕ) (a : Fin h → ℕ) :
    tupleSum (Fin.cons x a) = x + tupleSum a := by
  simp [tupleSum, Fin.sum_univ_succ]

private theorem tuples_succ_card (E : Finset ℕ) (h j : ℕ) :
    (tuples E (h + 1) j).card = ∑ p ∈ antidiagonal j,
      if p.1 ∈ E then (tuples E h p.2).card else 0 := by
  let f (a : Fin (h + 1) → ℕ) := (a 0, tupleSum (Fin.tail a))
  have hmaps : ∀ a ∈ tuples E (h + 1) j, f a ∈ antidiagonal j := by
    intro a ha
    rw [mem_antidiagonal]
    have hs := (mem_tuples.mp ha).2
    rw [← Fin.cons_self_tail a, tupleSum_cons] at hs
    exact hs
  rw [card_eq_sum_card_fiberwise hmaps]
  apply sum_congr rfl
  intro p hp
  by_cases he : p.1 ∈ E
  · rw [ite_eq_left he]
    refine card_bij' (fun a _ => Fin.tail a) (fun a _ => Fin.cons p.1 a) ?_ ?_ ?_ ?_
    · intro a ha
      obtain ⟨ha, h⟩ := mem_filter.mp ha
      obtain ⟨ha, _⟩ := mem_tuples.mp ha
      exact mem_tuples.mpr ⟨fun i => ha i.succ, congrArg Prod.snd h⟩
    · intro a ha
      obtain ⟨ha, hs⟩ := mem_tuples.mp ha
      refine mem_filter.mpr ⟨mem_tuples.mpr ⟨?_, ?_⟩, ?_⟩
      · intro i
        refine Fin.cases ?_ (fun k => ?_) i
        · exact he
        · exact ha k
      · rw [tupleSum_cons, hs]
        exact mem_antidiagonal.mp hp
      · exact Prod.ext (by simp [f]) (by simp [f, hs])
    · intro a ha
      have hh := congrArg Prod.fst (mem_filter.mp ha).2
      change a 0 = p.1 at hh
      rw [← hh, Fin.cons_self_tail]
    · intro a _
      simp
  · rw [ite_eq_right he]
    apply card_eq_zero.mpr
    apply eq_empty_iff_forall_notMem.mpr
    intro a ha
    obtain ⟨ha, h⟩ := mem_filter.mp ha
    have hh := congrArg Prod.fst h
    change a 0 = p.1 at hh
    exact he (hh ▸ (mem_tuples.mp ha).1 0)

private theorem ordered_succ (y : ℝ) (h j : ℕ) :
    orderedColumn y (h + 1) j =
      ∑ p ∈ antidiagonal j, (binaryCoefficient y p.1).toNat * orderedColumn y h p.2 := by
  rw [orderedColumn, tuples_succ_card]
  apply sum_congr rfl
  intro p hp
  have hs := mem_antidiagonal.mp hp
  rw [orderedColumn, tuples_cutoff y (show p.2 ≤ j by omega),
    ← bit_indicator y p.1 j (by omega)]
  split <;> simp

private theorem ordered_zero (y : ℝ) (j : ℕ) :
    orderedColumn y 0 j = if j = 0 then 1 else 0 := by
  have hs : ∀ a : Fin 0 → ℕ, tupleSum a = 0 := fun a => by simp [tupleSum]
  simp only [orderedColumn, tuples, hs]
  by_cases h : j = 0
  · simp [h]
  · simp [h, Ne.symm h]

private theorem ordered_column_zero (y : ℝ) {h : ℕ} (hh : 0 < h) :
    orderedColumn y h 0 = 0 := by
  apply card_eq_zero.mpr
  apply eq_empty_iff_forall_notMem.mpr
  intro a ha
  let i : Fin h := ⟨0, hh⟩
  have hpos := (mem_onePositions.mp ((mem_tuples.mp ha).1 i)).1
  have hle := coord_le a i
  rw [(mem_tuples.mp ha).2] at hle
  omega

private theorem ordered_hasSum {y : ℝ} (hy₀ : 0 ≤ y) (hy₁ : y < 1) (h : ℕ) :
    HasSum (fun j : ℕ => (orderedColumn y h j : ℝ) / 2 ^ j) (y ^ h) := by
  induction h with
  | zero =>
    simp only [ordered_zero, pow_zero]
    have hh : (fun j : ℕ => ((if j = 0 then 1 else 0 : ℕ) : ℝ) / 2 ^ j) =
        Pi.single 0 1 := by
      funext j
      by_cases hj : j = 0
      · subst j
        simp
      · simp [hj, Pi.single_eq_of_ne]
    rw [hh]
    exact hasSum_pi_single 0 1
  | succ h ih =>
    let f (j : ℕ) := (binaryCoefficient y j : ℝ) / 2 ^ j
    let g (j : ℕ) := (orderedColumn y h j : ℝ) / 2 ^ j
    have hf : HasSum f y := binaryCoefficient_hasSum hy₀ hy₁
    have hg : HasSum g (y ^ h) := ih
    have hf' : Summable (fun j => ‖f j‖) := by
      simpa only [show ∀ j, ‖f j‖ = f j from fun j => Real.norm_of_nonneg
        (div_nonneg (by exact_mod_cast (binaryCoefficient_bounds y j).1) (by positivity))]
        using hf.summable
    have hg' : Summable (fun j => ‖g j‖) := by
      simpa only [show ∀ j, ‖g j‖ = g j from fun _ => Real.norm_of_nonneg (by positivity)]
        using hg.summable
    have hm := (summable_sum_mul_antidiagonal_of_summable_norm'
      hf' hf.summable hg' hg.summable).hasSum
    rw [← tsum_mul_tsum_eq_tsum_sum_antidiagonal_of_summable_norm hf' hg',
      hf.tsum_eq, hg.tsum_eq, mul_comm] at hm
    rw [pow_succ]
    convert hm using 1
    funext j
    rw [ordered_succ, Nat.cast_sum, sum_div]
    apply sum_congr rfl
    intro p hp
    have he := mem_antidiagonal.mp hp
    dsimp [f, g]
    rw [Nat.cast_mul, div_mul_div_comm, ← pow_add, he]
    have hb := Int.toNat_of_nonneg (binaryCoefficient_bounds y p.1).1
    have hb' : ((binaryCoefficient y p.1).toNat : ℝ) = (binaryCoefficient y p.1 : ℝ) := by
      exact_mod_cast hb
    rw [hb']

private theorem weighted_hasSum {y : ℝ} (hy₀ : 0 ≤ y) (hy₁ : y < 1) (d : ℕ) (b : ℕ → ℕ) :
    HasSum (fun j : ℕ => (weightedColumn y d b j : ℝ) / 2 ^ j) (polyValue d b y) := by
  have hl := hasSum_sum (s := range (d - 1)) fun h _ =>
    (ordered_hasSum hy₀ hy₁ (h + 1)).mul_left (b h : ℝ)
  unfold polyValue
  convert (ordered_hasSum hy₀ hy₁ d).add hl using 1
  funext j
  simp [weightedColumn, lowerColumn, add_div, sum_div, mul_div_assoc]

/-- Exact integer carry as a scaled remainder of the total-index column truncation. -/
theorem carry_eq_truncated_columns (y : ℝ) {d : ℕ} (hd : 0 < d) (b : ℕ → ℕ) (C j : ℕ) :
    (carry y d b C j : ℝ) = 2 ^ j *
      ((C : ℝ) - ∑ n ∈ range (j + 1), (weightedColumn y d b n : ℝ) / 2 ^ n) := by
  induction j with
  | zero =>
    have hz : weightedColumn y d b 0 = 0 := by
      simp [weightedColumn, lowerColumn, ordered_column_zero, hd]
    simp [carry, hz]
  | succ j ih =>
    rw [carry_succ, Int.cast_sub, Int.cast_mul, Int.cast_ofNat, Int.cast_natCast, ih,
      sum_range_succ _ (j + 1), pow_succ]
    rw [sub_add_eq_sub_sub, mul_sub ((2 : ℝ) ^ j * 2), mul_div_cancel₀ _ (by positivity)]
    ring

/-- The scaled tail of the polynomial's total-index convolution sums to the carry. -/
theorem carry_tail_hasSum {y : ℝ} (hy₀ : 0 ≤ y) (hy₁ : y < 1) {d : ℕ} (hd : 0 < d)
    {b : ℕ → ℕ} {C : ℕ} (hC : polyValue d b y = C) (j : ℕ) :
    HasSum (fun k : ℕ => (weightedColumn y d b (j + k + 1) : ℝ) / 2 ^ (k + 1))
      (carry y d b C j : ℝ) := by
  have hs := weighted_hasSum hy₀ hy₁ d b
  rw [hC] at hs
  rw [carry_eq_truncated_columns y hd b C j]
  have ht := ((hasSum_nat_add_iff' (j + 1)).mpr hs).mul_left ((2 : ℝ) ^ j)
  convert ht using 1
  funext k
  rw [show k + (j + 1) = j + k + 1 by omega, show j + k + 1 = j + (k + 1) by omega, pow_add]
  field_simp
  ring

private theorem prefix_sum_bits {y : ℝ} (hy₀ : 0 ≤ y) (hy₁ : y < 1) (N : ℕ) :
    ∑ j ∈ range (N + 1), (binaryCoefficient y j : ℝ) / 2 ^ j =
      (intPrefix 2 y N : ℝ) / 2 ^ N := by
  induction N with
  | zero => simp [intPrefix, binaryCoefficient, Int.floor_eq_zero_iff.mpr ⟨hy₀, hy₁⟩]
  | succ N ih =>
    have he := wordAt_eq_prefix_sub 2 1 y N
    simp only [pow_one] at he
    rw [sum_range_succ, ih, binaryCoefficient, he, Int.cast_sub, Int.cast_mul, pow_succ]
    push_cast
    ring

private theorem prefix_sum_support {y : ℝ} (hy₀ : 0 ≤ y) (hy₁ : y < 1) (N : ℕ) :
    ∑ i ∈ onePositions y N, (1 : ℝ) / 2 ^ i = (intPrefix 2 y N : ℝ) / 2 ^ N := by
  have hE : onePositions y N = ((range (N + 1)).filter fun i => i ∈ onePositions y N) := by
    ext i
    simp only [mem_filter, mem_range]
    exact ⟨fun hi => ⟨Nat.lt_succ_of_le (mem_onePositions.mp hi).2.1, hi⟩, fun hi => hi.2⟩
  rw [← prefix_sum_bits hy₀ hy₁]
  conv_lhs => rw [hE, sum_filter]
  apply sum_congr rfl
  intro i hi
  rw [mem_range] at hi
  have hb := bit_indicator y i N (by omega)
  have hc := Int.toNat_of_nonneg (binaryCoefficient_bounds y i).1
  by_cases hm : i ∈ onePositions y N
  · simp only [ite_eq_left hm] at hb ⊢
    have h : binaryCoefficient y i = 1 := by omega
    rw [h]
    norm_num
  · simp only [ite_eq_right hm] at hb ⊢
    have h : binaryCoefficient y i = 0 := by omega
    simp [h]

private theorem tupleSum_le {E : Finset ℕ} {h N : ℕ} {a : Fin h → ℕ}
    (ha : a ∈ Fintype.piFinset fun _ : Fin h => E) (hE : ∀ i ∈ E, i ≤ N) :
    tupleSum a ≤ h * N := by
  unfold tupleSum
  calc
    (∑ i, a i) ≤ ∑ _i : Fin h, N :=
      sum_le_sum fun i _ => hE _ (Fintype.mem_piFinset.mp ha i)
    _ = h * N := by simp

private theorem pow_prefix_columns {E : Finset ℕ} {h N M : ℕ}
    (hE : ∀ i ∈ E, i ≤ N) (hM : h * N ≤ M) :
    (∑ i ∈ E, (1 : ℝ) / 2 ^ i) ^ h =
      ∑ j ∈ range (M + 1), ((tuples E h j).card : ℝ) / 2 ^ j := by
  rw [sum_pow']
  have hprod (a : Fin h → ℕ) :
      (∏ i, (1 : ℝ) / 2 ^ a i) = 1 / 2 ^ tupleSum a := by
    simp only [tupleSum, prod_div_distrib, prod_const_one, ← prod_pow_eq_pow_sum]
  simp_rw [hprod]
  rw [← sum_fiberwise_of_maps_to (g := tupleSum) (t := range (M + 1))
    (fun a ha => mem_range.mpr ((tupleSum_le ha hE).trans_lt (Nat.lt_succ_of_le hM)))
    (fun a => (1 : ℝ) / 2 ^ tupleSum a)]
  apply sum_congr rfl
  intro j _
  have he (a : Fin h → ℕ) (ha : a ∈ tuples E h j) : tupleSum a = j := (mem_tuples.mp ha).2
  change (∑ a ∈ tuples E h j, (1 : ℝ) / 2 ^ tupleSum a) = _
  rw [sum_congr rfl (fun a ha => by rw [he a ha])]
  simp [div_eq_mul_inv]

/-- Contributions of tuples using only positions through `N`, grouped by total index. -/
def prefixColumn (y : ℝ) (d : ℕ) (b : ℕ → ℕ) (N j : ℕ) : ℕ :=
  (tuples (onePositions y N) d j).card +
    ∑ h ∈ range (d - 1), b h * (tuples (onePositions y N) (h + 1) j).card

private theorem prefixColumn_eq_weighted {y : ℝ} {d N j : ℕ} (b : ℕ → ℕ) (hj : j ≤ N) :
    prefixColumn y d b N j = weightedColumn y d b j := by
  simp [prefixColumn, weightedColumn, lowerColumn, orderedColumn, tuples_cutoff y hj]

private theorem poly_prefix_columns {y : ℝ} (hy₀ : 0 ≤ y) (hy₁ : y < 1) (d : ℕ)
    (b : ℕ → ℕ) (N : ℕ) :
    polyValue d b ((intPrefix 2 y N : ℝ) / 2 ^ N) =
      ∑ j ∈ range (d * N + 1), (prefixColumn y d b N j : ℝ) / 2 ^ j := by
  have hE : ∀ i ∈ onePositions y N, i ≤ N := fun _ hi => (mem_onePositions.mp hi).2.1
  rw [← prefix_sum_support hy₀ hy₁, polyValue, pow_prefix_columns hE (le_refl (d * N))]
  simp only [prefixColumn, Nat.cast_add, Nat.cast_sum, Nat.cast_mul, add_div, sum_add_distrib]
  congr 1
  calc
    (∑ h ∈ range (d - 1), (b h : ℝ) * (∑ i ∈ onePositions y N, (1 : ℝ) / 2 ^ i) ^ (h + 1)) =
      ∑ h ∈ range (d - 1), ∑ j ∈ range (d * N + 1),
        (b h : ℝ) * ((tuples (onePositions y N) (h + 1) j).card : ℝ) / 2 ^ j := by
          apply sum_congr rfl
          intro h hh
          have hle : h + 1 ≤ d := by have := mem_range.mp hh; omega
          rw [pow_prefix_columns hE (Nat.mul_le_mul_right _ hle), mul_sum]
          simp_rw [mul_div_assoc]
    _ = _ := by rw [sum_comm]; simp_rw [sum_div]

/-- The dyadic-prefix remainder differs from the integer carry by exactly the
contributions of tuples confined to the prefix whose total index exceeds `j`. -/
theorem carry_eq_prefix_remainder_add {y : ℝ} (hy₀ : 0 ≤ y) (hy₁ : y < 1) {d : ℕ}
    (hd : 0 < d) (b : ℕ → ℕ) (C j : ℕ) :
    (carry y d b C j : ℝ) =
      2 ^ j * ((C : ℝ) - polyValue d b ((intPrefix 2 y j : ℝ) / 2 ^ j)) +
        2 ^ j * ∑ n ∈ Ioc j (d * j), (prefixColumn y d b j n : ℝ) / 2 ^ n := by
  rw [carry_eq_truncated_columns y hd, poly_prefix_columns hy₀ hy₁]
  have hle : j ≤ d * j := by
    simpa using Nat.mul_le_mul_right j (show 1 ≤ d by omega)
  have hs (n : ℕ) (hn : n ∈ range (j + 1)) :
      (weightedColumn y d b n : ℝ) / 2 ^ n = (prefixColumn y d b j n : ℝ) / 2 ^ n := by
    rw [prefixColumn_eq_weighted b (by have := mem_range.mp hn; omega)]
  have hI : Ioc j (d * j) = Ico (j + 1) (d * j + 1) := by
    ext i
    simp only [mem_Ioc, mem_Ico]
    omega
  rw [sum_congr rfl hs, hI, sum_Ico_eq_sub _ (Nat.succ_le_succ hle)]
  ring

/-- A positive monic polynomial at an irrational greedy expansion gives positive
integer carries at every cutoff. -/
theorem carry_pos {y : ℝ} (hy : Irrational y) (hy₀ : 0 ≤ y) (hy₁ : y < 1) {d : ℕ}
    (hd : 0 < d) {b : ℕ → ℕ} {C : ℕ} (hC : polyValue d b y = C) (j : ℕ) :
    1 ≤ carry y d b C j := by
  let z : ℝ := (intPrefix 2 y j : ℝ) / 2 ^ j
  have hz₀ : 0 ≤ z := by
    unfold z intPrefix
    have hh : 0 ≤ ⌊(2 : ℝ) ^ j * y⌋ := Int.floor_nonneg.mpr (by positivity)
    exact div_nonneg (by exact_mod_cast hh) (by positivity)
  have hzlt : z < y := by
    have hfloor := Int.floor_le ((2 : ℝ) ^ j * y)
    have hle : z ≤ y := by
      apply (div_le_iff₀ (by positivity : (0 : ℝ) < 2 ^ j)).mpr
      simpa [intPrefix, mul_comm] using hfloor
    refine lt_of_le_of_ne hle fun he => ?_
    apply hy
    refine ⟨(intPrefix 2 y j : ℚ) / 2 ^ j, ?_⟩
    push_cast
    exact he
  have hpow : z ^ d < y ^ d := pow_lt_pow_left₀ hzlt hz₀ (by omega)
  have hp : polyValue d b z < C := by
    rw [← hC, polyValue, polyValue]
    refine add_lt_add_of_lt_of_le hpow (sum_le_sum fun h _ => ?_)
    exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hz₀ hzlt.le _) (by positivity)
  have hh : (0 : ℝ) < carry y d b C j := by
    rw [carry_eq_prefix_remainder_add hy₀ hy₁ hd]
    apply add_pos_of_pos_of_nonneg
    · exact mul_pos (by positivity) (sub_pos.mpr hp)
    · positivity
  exact_mod_cast (show (0 : ℤ) < carry y d b C j by exact_mod_cast hh)

private theorem column_cap (E : Finset ℕ) (h j : ℕ) :
    (tuples E (h + 1) j).card ≤ E.card ^ h := by
  rw [← Fintype.card_piFinset_const]
  apply card_le_card_of_injOn (Fin.tail : (Fin (h + 1) → ℕ) → Fin h → ℕ)
  · intro a ha
    exact Fintype.mem_piFinset.mpr fun i => (mem_tuples.mp ha).1 i.succ
  · intro a ha c hc he
    have hsa := (mem_tuples.mp ha).2
    have hsc := (mem_tuples.mp hc).2
    rw [← Fin.cons_self_tail a, tupleSum_cons] at hsa
    rw [← Fin.cons_self_tail c, tupleSum_cons, ← he] at hsc
    have hhead : a 0 = c 0 := by omega
    rw [← Fin.cons_self_tail a, ← Fin.cons_self_tail c, hhead, he]

private theorem support_growth (y : ℝ) (j k : ℕ) :
    (onePositions y (j + k)).card ≤ (onePositions y j).card + k := by
  have hsub : onePositions y (j + k) ⊆ onePositions y j ∪ Ioc j (j + k) := by
    intro i hi
    obtain ⟨hp, hb, ha⟩ := mem_onePositions.mp hi
    by_cases he : i ≤ j
    · exact mem_union_left _ (mem_onePositions.mpr ⟨hp, he, ha⟩)
    · exact mem_union_right _ (mem_Ioc.mpr ⟨by omega, hb⟩)
  exact (card_le_card hsub).trans ((card_union_le _ _).trans (by simp))

private theorem pow_growth (s k q h : ℕ) (hh : h ≤ q) :
    (s + k) ^ h ≤ (1 + s ^ q) * (1 + k) ^ q := by
  by_cases hs : s = 0
  · subst s
    calc
      (0 + k) ^ h ≤ (1 + k) ^ h := Nat.pow_le_pow_left (by omega) _
      _ ≤ (1 + k) ^ q := Nat.pow_le_pow_right (by omega) hh
      _ ≤ (1 + 0 ^ q) * (1 + k) ^ q := Nat.le_mul_of_pos_left _ (by positivity)
  · have hp : s + k ≤ s * (1 + k) := by
      rw [Nat.mul_add, Nat.mul_one]
      exact Nat.add_le_add_left (Nat.le_mul_of_pos_left _ (by omega)) _
    calc
      (s + k) ^ h ≤ (s * (1 + k)) ^ h := Nat.pow_le_pow_left hp _
      _ ≤ (s * (1 + k)) ^ q := Nat.pow_le_pow_right (by positivity) hh
      _ ≤ _ := by rw [mul_pow]; exact Nat.mul_le_mul_right _ (by omega)

private theorem weighted_cap (y : ℝ) {q : ℕ} (b : ℕ → ℕ) (j k : ℕ) :
    weightedColumn y (q + 1) b (j + k) ≤
      (1 + ∑ h ∈ range q, b h) * (1 + (onePositions y j).card ^ q) * (1 + k) ^ q := by
  let P := (1 + (onePositions y j).card ^ q) * (1 + k) ^ q
  have h (h : ℕ) (hh : h ≤ q) : orderedColumn y (h + 1) (j + k) ≤ P :=
    (column_cap _ h _).trans ((Nat.pow_le_pow_left (support_growth y j k) _).trans
      (pow_growth _ _ _ _ hh))
  rw [weightedColumn, lowerColumn, Nat.add_sub_cancel, mul_assoc, Nat.add_mul, Nat.one_mul, sum_mul]
  refine Nat.add_le_add (h _ le_rfl) (sum_le_sum fun i hi => ?_)
  exact Nat.mul_le_mul_left _ (h _ (Nat.le_of_lt (mem_range.mp hi)))

private theorem half_moment (q : ℕ) (hq : q = 2 ∨ q = 3) :
    HasSum (fun k : ℕ => (1 + (k + 1 : ℕ) : ℝ) ^ q / 2 ^ (k + 1))
      (if q = 2 then 11 else 51) := by
  have hr : ‖(1 / 2 : ℝ)‖ < 1 := by norm_num
  have h0 := hasSum_pow_mul_geometric_of_norm_lt_one 0 hr
  have h1 := hasSum_pow_mul_geometric_of_norm_lt_one 1 hr
  have h2 := hasSum_pow_mul_geometric_of_norm_lt_one 2 hr
  have h3 := hasSum_pow_mul_geometric_of_norm_lt_one 3 hr
  norm_num [sum_range_succ, Nat.stirlingSecond] at h0 h1 h2 h3
  rcases hq with rfl | rfl
  · have hs := (h0.add (h1.mul_left 2)).add h2
    have hs' := (hasSum_nat_add_iff' 1).mpr hs
    convert hs' using 1
    · funext k
      push_cast
      rw [show (1 / 2 : ℝ) ^ (k + 1) = 1 / 2 ^ (k + 1) by rw [div_pow, one_pow]]
      ring
    · norm_num
  · have hs := ((h0.add (h1.mul_left 3)).add (h2.mul_left 3)).add h3
    have hs' := (hasSum_nat_add_iff' 1).mpr hs
    convert hs' using 1
    · funext k
      push_cast
      rw [show (1 / 2 : ℝ) ^ (k + 1) = 1 / 2 ^ (k + 1) by rw [div_pow, one_pow]]
      ring
    · norm_num

/-- Explicit polynomial carry cap. The binary moments are eleven in degree three
and fifty-one in degree four. -/
theorem carry_cap {y : ℝ} (hy₀ : 0 ≤ y) (hy₁ : y < 1) {q : ℕ} (hq : q = 2 ∨ q = 3)
    {b : ℕ → ℕ} {C : ℕ} (hC : polyValue (q + 1) b y = C) (j : ℕ) :
    carry y (q + 1) b C j ≤
      ((if q = 2 then 11 else 51) * (1 + ∑ h ∈ range q, b h) *
        (1 + (wordCount 2 1 y 1 j) ^ q) : ℕ) := by
  let A : ℝ := (1 + (∑ h ∈ range q, b h : ℕ) : ℝ) *
    (1 + (wordCount 2 1 y 1 j : ℝ) ^ q)
  have hs := carry_tail_hasSum hy₀ hy₁ (show 0 < q + 1 by omega) hC j
  have ht := (half_moment q hq).mul_left A
  have hdom (k : ℕ) : (weightedColumn y (q + 1) b (j + k + 1) : ℝ) / 2 ^ (k + 1) ≤
      A * ((1 + (k + 1 : ℕ) : ℝ) ^ q / 2 ^ (k + 1)) := by
    have h := weighted_cap y (q := q) b j (k + 1)
    rw [card_onePositions, ← Nat.add_assoc] at h
    have h' := (show (weightedColumn y (q + 1) b (j + k + 1) : ℝ) ≤
      A * (1 + (k + 1 : ℕ) : ℝ) ^ q by dsimp [A]; exact_mod_cast h)
    rw [← mul_div_assoc]
    exact div_le_div_of_nonneg_right h' (by positivity)
  have hl := hasSum_le hdom hs ht
  have he : (carry y (q + 1) b C j : ℝ) ≤
      (((if q = 2 then 11 else 51) * (1 + ∑ h ∈ range q, b h) *
        (1 + (wordCount 2 1 y 1 j) ^ q) : ℕ) : ℝ) := by
    unfold A at hl
    refine hl.trans_eq ?_
    rcases hq with rfl | rfl <;> push_cast <;> ring
  exact_mod_cast he

private def tupleImage {h : ℕ} (a : Fin h → ℕ) : Finset ℕ := univ.image a

private theorem tuple_fiber_factorial {E : Finset ℕ} {h j : ℕ}
    (hinj : ∀ a ∈ tuples E h j, Function.Injective a)
    {S : Finset ℕ} (hS : S ∈ (tuples E h j).image tupleImage) :
    ((tuples E h j).filter fun a => tupleImage a = S).card = h.factorial := by
  let F := (tuples E h j).filter fun a => tupleImage a = S
  let asEquiv (a : F) : Fin h ≃ S :=
    Equiv.ofBijective (fun i => ⟨a.val i, (mem_filter.mp a.property).2 ▸ mem_image_of_mem _ (mem_univ i)⟩)
      ⟨fun _ _ he => hinj _ (mem_filter.mp a.property).1 (congrArg Subtype.val he), fun x => by
        have hx : x.val ∈ tupleImage a.val := (mem_filter.mp a.property).2.symm ▸ x.property
        obtain ⟨i, _, hi⟩ := mem_image.mp hx
        exact ⟨i, Subtype.ext hi⟩⟩
  obtain ⟨a₀, ha₀, hS₀⟩ := mem_image.mp hS
  let e₀ := asEquiv ⟨a₀, mem_filter.mpr ⟨ha₀, hS₀⟩⟩
  have hSE : ∀ x ∈ S, x ∈ E := by
    intro x hx
    rw [← hS₀] at hx
    obtain ⟨i, _, rfl⟩ := mem_image.mp hx
    exact (mem_tuples.mp ha₀).1 i
  have hsum : (∑ x : S, (x : ℕ)) = j := by
    rw [← e₀.sum_comp (fun x : S => (x : ℕ))]
    exact (mem_tuples.mp ha₀).2
  let fromEquiv (e : Fin h ≃ S) : F := by
    let a (i : Fin h) := (e i).val
    refine ⟨a, mem_filter.mpr ⟨mem_tuples.mpr ⟨fun i => hSE _ (e i).property, ?_⟩, ?_⟩⟩
    · exact (e.sum_comp (fun x : S => (x : ℕ))).trans hsum
    · ext x
      constructor
      · intro hx
        obtain ⟨i, _, rfl⟩ := mem_image.mp hx
        exact (e i).property
      · intro hx
        obtain ⟨i, he⟩ := e.surjective ⟨x, hx⟩
        exact mem_image.mpr ⟨i, mem_univ i, congrArg Subtype.val he⟩
  let equiv : F ≃ (Fin h ≃ S) :=
    ⟨asEquiv, fromEquiv, fun a => Subtype.ext rfl, fun e => Equiv.ext fun i => Subtype.ext rfl⟩
  change F.card = _
  rw [← Fintype.card_coe, Fintype.card_congr equiv, Fintype.card_equiv e₀, Fintype.card_fin]

private theorem factorial_dvd_column {E : Finset ℕ} {h j : ℕ}
    (hinj : ∀ a ∈ tuples E h j, Function.Injective a) :
    h.factorial ∣ (tuples E h j).card := by
  rw [card_eq_sum_card_image tupleImage]
  exact dvd_sum fun _ hS => (tuple_fiber_factorial hinj hS).symm ▸ dvd_rfl

private def repeatSum {k : ℕ} (a : Fin (k + 1) → ℕ) : ℕ := a 0 + tupleSum a

private theorem repeat_mem_image {E : Finset ℕ} {k j : ℕ} {a : Fin (k + 2) → ℕ}
    (ha : a ∈ tuples E (k + 2) j) (hn : ¬ Function.Injective a) :
    j ∈ (Fintype.piFinset fun _ : Fin (k + 1) => E).image repeatSum := by
  obtain ⟨i, l, hil, hne⟩ := Function.not_injective_iff.mp hn
  let p : Fin (k + 2) := (0 : Fin (k + 1)).succ
  let σ := Equiv.swap (0 : Fin (k + 2)) i
  have hσ : σ 0 = i := Equiv.swap_apply_left _ _
  have hl : σ.symm l ≠ 0 := by
    intro he
    apply hne
    rw [← hσ, ← he, Equiv.apply_symm_apply]
  let τ := Equiv.swap p (σ.symm l)
  have hp : p ≠ 0 := by simp [p]
  have hτ₀ : τ 0 = 0 := Equiv.swap_apply_of_ne_of_ne hp.symm hl.symm
  have hτ₁ : τ p = σ.symm l := Equiv.swap_apply_left _ _
  let c := a ∘ (τ.trans σ)
  have h0 : c 0 = a i := by simp only [c, Function.comp_apply, Equiv.trans_apply, hτ₀, hσ]
  have h1 : c p = a l := by
    simp only [c, Function.comp_apply, Equiv.trans_apply, hτ₁, Equiv.apply_symm_apply]
  have hs : tupleSum c = j :=
    ((τ.trans σ).sum_comp a).trans (mem_tuples.mp ha).2
  have htail : repeatSum (Fin.tail c) = j := by
    rw [← Fin.cons_self_tail c, tupleSum_cons] at hs
    have he : Fin.tail c 0 = c 0 := by
      change c p = c 0
      rw [h0, h1, hil]
    unfold repeatSum
    rw [he, hs]
  exact mem_image.mpr ⟨Fin.tail c, Fintype.mem_piFinset.mpr fun i =>
    (mem_tuples.mp ha).1 ((τ.trans σ) i.succ), htail⟩

private def badColumns (E : Finset ℕ) (k : ℕ) : Finset ℕ :=
  ((range (k + 1)).biUnion fun h =>
    (Fintype.piFinset fun _ : Fin (h + 1) => E).image tupleSum) ∪
    (Fintype.piFinset fun _ : Fin (k + 1) => E).image repeatSum

private theorem support_pow_le (s k h : ℕ) (hh₀ : 0 < h) (hh : h ≤ k) :
    s ^ h ≤ s ^ k := by
  by_cases hs : s = 0
  · simp [hs, show h ≠ 0 by omega, show k ≠ 0 by omega]
  · exact Nat.pow_le_pow_right (by omega) hh

private theorem card_badColumns (E : Finset ℕ) (k : ℕ) :
    (badColumns E k).card ≤ (k + 2) * E.card ^ (k + 1) := by
  have hlow : ((range (k + 1)).biUnion fun h =>
      (Fintype.piFinset fun _ : Fin (h + 1) => E).image tupleSum).card ≤
      (k + 1) * E.card ^ (k + 1) := by
    apply card_biUnion_le.trans
    calc
      _ ≤ ∑ _h ∈ range (k + 1), E.card ^ (k + 1) := by
        apply sum_le_sum
        intro h hh
        refine card_image_le.trans ?_
        rw [Fintype.card_piFinset_const]
        exact support_pow_le _ _ _ (by omega) (by have := mem_range.mp hh; omega)
      _ = _ := by simp
  have hrep : ((Fintype.piFinset fun _ : Fin (k + 1) => E).image repeatSum).card ≤
      E.card ^ (k + 1) := by
    exact card_image_le.trans_eq (Fintype.card_piFinset_const _ _)
  unfold badColumns
  refine (card_union_le _ _).trans ((Nat.add_le_add hlow hrep).trans_eq ?_)
  ring

private theorem good_column_dvd {y : ℝ} {V j k : ℕ} {b : ℕ → ℕ} (hj : j ≤ V)
    (hgood : j ∉ badColumns (onePositions y V) k) :
    (k + 2).factorial ∣ weightedColumn y (k + 2) b j := by
  have hlow (h : ℕ) (hh : h < k + 1) : orderedColumn y (h + 1) j = 0 := by
    rw [orderedColumn, tuples_cutoff y hj]
    apply card_eq_zero.mpr
    apply eq_empty_iff_forall_notMem.mpr
    intro a ha
    obtain ⟨hmem, hsum⟩ := mem_tuples.mp ha
    exact hgood (mem_union_left _ (mem_biUnion.mpr
      ⟨h, mem_range.mpr hh, mem_image.mpr ⟨a, Fintype.mem_piFinset.mpr hmem, hsum⟩⟩))
  have hl : lowerColumn y (k + 2) b j = 0 := by
    unfold lowerColumn
    apply sum_eq_zero
    intro h hh
    rw [hlow h (by have := mem_range.mp hh; omega), mul_zero]
  rw [weightedColumn, hl, add_zero, orderedColumn, tuples_cutoff y hj]
  apply factorial_dvd_column
  intro a ha
  by_contra hn
  exact hgood (mem_union_right _ (repeat_mem_image ha hn))

private theorem column_mass_le {y : ℝ} {h V : ℕ} {J : Finset ℕ} (hJ : ∀ j ∈ J, j ≤ V) :
    (∑ j ∈ J, orderedColumn y h j) ≤ (onePositions y V).card ^ h := by
  have he (j : ℕ) (hj : j ∈ J) : orderedColumn y h j = (tuples (onePositions y V) h j).card := by
    rw [orderedColumn, tuples_cutoff y (hJ j hj)]
  rw [sum_congr rfl he, ← Fintype.card_piFinset_const]
  unfold tuples
  rw [sum_card_fiberwise_eq_card_filter]
  exact card_filter_le _ _

private theorem lower_mass_le {y : ℝ} {k V : ℕ} (b : ℕ → ℕ) {J : Finset ℕ}
    (hJ : ∀ j ∈ J, j ≤ V) :
    (∑ j ∈ J, lowerColumn y (k + 2) b j) ≤
      (∑ h ∈ range (k + 1), b h) * (onePositions y V).card ^ (k + 1) := by
  unfold lowerColumn
  rw [show k + 2 - 1 = k + 1 by omega, sum_comm, sum_mul]
  apply sum_le_sum
  intro h hh
  rw [← mul_sum]
  exact Nat.mul_le_mul_left _ ((column_mass_le hJ).trans
    (support_pow_le _ _ _ (by omega) (by have := mem_range.mp hh; omega)))

/-- Pairing the preceding carries of an even-length reduced chain gives
three units of reduced carry per pair. -/
theorem reduced_preceding_pairs {v w : ℕ → ℤ} (hv : ∀ j, 1 ≤ v j)
    (step : ∀ j, v (j + 1) = 2 * v j - 3 * w j) (m : ℕ) :
    3 * m ≤ ∑ j ∈ range (2 * m), v j := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [show 2 * (m + 1) = 2 * m + 1 + 1 by omega,
      sum_range_succ _ (2 * m + 1), sum_range_succ _ (2 * m)]
    have hp := reduced_pair (hv (2 * m)) (hv (2 * m + 1)) (step (2 * m))
    omega

/-- An exact-boundary excess coefficient valid on all reduced chains is at most
three quarters, as witnessed on a closed four-step chain. -/
theorem reduced_excess_coefficient_le (c : ℝ)
    (h : ∀ v w : ℕ → ℤ, v 4 = v 0 →
      (∀ j, 1 ≤ v j ∧ 0 ≤ w j ∧ v (j + 1) = 2 * v j - 3 * w j) →
      6 + 3 * c * ((∑ j ∈ range 4, max (w j - 1) 0 : ℤ) : ℝ) ≤
        3 * ((∑ j ∈ range 4, w j : ℤ) : ℝ)) :
    c ≤ 3 / 4 := by
  obtain ⟨v, w, hends, hstep, hmass, hexcess⟩ := reduced_sharp_cycles.2
  have hs := h v w hends hstep
  rw [hmass, hexcess] at hs
  norm_num at hs ⊢
  linarith

private theorem run_dvd {T R : ℕ → ℤ} (step : ∀ j, T (j + 1) = 2 * T j - R (j + 1))
    (a m : ℕ) (hgood : ∀ i < m, (2 : ℤ) ^ m ∣ R (a + i + 1)) :
    (2 : ℤ) ^ m ∣ T (a + m) := by
  induction m with
  | zero => simp
  | succ m ih =>
    have hd : (2 : ℤ) ^ m ∣ T (a + m) :=
      ih fun i hi => (pow_dvd_pow _ (Nat.le_succ m)).trans (hgood i (by omega))
    obtain ⟨z, hz⟩ := hd
    have hmul : (2 : ℤ) ^ (m + 1) ∣ 2 * T (a + m) := by
      refine ⟨z, ?_⟩
      rw [hz, pow_succ]
      ring
    change (2 : ℤ) ^ (m + 1) ∣ T (a + m + 1)
    rw [step]
    exact dvd_sub hmul (hgood m (Nat.lt_succ_self m))

private def liftedPotential (g x : ℤ) : ℤ :=
  if x = g then 4 * g else if x = 4 * g then -2 * g else 0

private theorem lifted_bounds {g : ℤ} (hg : 0 ≤ g) (x : ℤ) :
    -2 * g ≤ liftedPotential g x ∧ liftedPotential g x ≤ 4 * g := by
  by_cases h1 : x = g
  · simp only [liftedPotential, ite_eq_left h1]
    omega
  · by_cases h4 : x = 4 * g
    · simp only [liftedPotential, ite_eq_right h1, ite_eq_left h4]
      omega
    · simp only [liftedPotential, ite_eq_right h1, ite_eq_right h4]
      omega

private theorem lifted_mul {g : ℤ} (hg : 0 < g) (x : ℤ) :
    liftedPotential g (g * x) = g * potential x := by
  have h1 : g * x = g ↔ x = 1 := by
    constructor
    · intro h
      apply mul_left_cancel₀ hg.ne'
      simpa using h
    · rintro rfl
      ring
  have h4 : g * x = 4 * g ↔ x = 4 := by
    constructor
    · intro h
      apply mul_left_cancel₀ hg.ne'
      linarith
    · rintro rfl
      ring
  simp only [liftedPotential, potential, h1, h4]
  split
  · ring
  · split <;> ring

private theorem charge_interval {T : ℕ → ℤ} (R r : ℕ → ℕ) {U V e : ℕ} (B : Finset ℕ)
    (hUV : U ≤ V) (hT : ∀ j, 1 ≤ T j) (hr : ∀ j, r j ≤ R j)
    (step : ∀ j, T (j + 1) = 2 * T j - (R (j + 1) : ℤ))
    (good : ∀ j ≤ V, j ∉ B → (3 * 2 ^ e : ℕ) ∣ R j) :
    6 * (2 : ℤ) ^ e * ((V : ℤ) - U) +
      3 * (∑ j ∈ Ico U V, max ((r (j + 1) : ℤ) - 3 * (2 : ℤ) ^ e) 0) ≤
      4 * (∑ j ∈ Ico U V, (R (j + 1) : ℤ)) +
        12 * (2 : ℤ) ^ e * ((e : ℤ) + (e + 1) * (B.card : ℤ)) +
        2 * T V + 6 * (2 : ℤ) ^ e := by
  let g : ℤ := (2 : ℤ) ^ e
  have hg : 0 < g := by dsimp [g]; positivity
  let P := liftedPotential g
  let loss := range e ∪ ((B ×ˢ range (e + 1)).image fun p => p.1 + p.2 - 1)
  have hcard : loss.card ≤ e + (e + 1) * B.card := by
    unfold loss
    apply (card_union_le _ _).trans
    refine Nat.add_le_add (by simp) (card_image_le.trans ?_)
    rw [card_product, card_range, mul_comm]
  have hreg {j : ℕ} (hj : j ∈ Ico U V) (hjl : j ∉ loss) :
      (g : ℤ) ∣ T j ∧ (3 * g : ℤ) ∣ (R (j + 1) : ℤ) := by
    have hje : e ≤ j := by
      by_contra! hn
      exact hjl (mem_union_left _ (mem_range.mpr hn))
    have hgood (i : ℕ) (hi : i ≤ e) : j + 1 - i ∉ B := by
      intro hb
      exact hjl (mem_union_right _ (mem_image.mpr
        ⟨(j + 1 - i, i), mem_product.mpr ⟨hb, mem_range.mpr (by omega)⟩, by dsimp; omega⟩))
    have hfact (i : ℕ) (hi : i ≤ e) : (3 * g : ℤ) ∣ (R (j + 1 - i) : ℤ) := by
      have hd := good (j + 1 - i) (by have := (mem_Ico.mp hj).2; omega) (hgood i hi)
      unfold g
      exact_mod_cast hd
    refine ⟨?_, by simpa using hfact 0 (Nat.zero_le _)⟩
    have hd := run_dvd (R := fun n => (R n : ℤ)) step (j - e) e (fun i hi => by
      rw [show j - e + i + 1 = j + 1 - (e - i) by omega]
      exact (dvd_mul_left g 3).trans (hfact _ (Nat.sub_le _ _)))
    simpa only [Nat.sub_add_cancel hje] using hd
  let Q (j : ℕ) := 6 * T j - 2 * T (j + 1) + P (T j) - P (T (j + 1))
  have hQ (j : ℕ) (hj : j ∈ Ico U V) :
      6 * g + 3 * max ((r (j + 1) : ℤ) - 3 * g) 0 ≤
        Q j + if j ∈ loss then 12 * g else 0 := by
    have hR : (r (j + 1) : ℤ) ≤ (R (j + 1) : ℤ) := by exact_mod_cast hr (j + 1)
    by_cases hl : j ∈ loss
    · rw [ite_eq_left hl]
      have hp := (lifted_bounds hg.le (T j)).1
      have hq := (lifted_bounds hg.le (T (j + 1))).2
      have ht := hT (j + 1)
      unfold Q P
      rcases le_total ((r (j + 1) : ℤ) - 3 * g) 0 with h | h
      · rw [max_eq_right h]
        have hf : 0 ≤ (R (j + 1) : ℤ) := by positivity
        linarith [step j]
      · rw [max_eq_left h]
        linarith [step j]
    · rw [ite_eq_right hl, add_zero]
      obtain ⟨⟨x, hx⟩, ⟨w, hw⟩⟩ := hreg hj hl
      have hnext : T (j + 1) = g * (2 * x - 3 * w) := by rw [step, hx, hw]; ring
      let z := 2 * x - 3 * w
      have hxpos : 1 ≤ x := by
        by_contra! hn
        have hh := mul_nonpos_of_nonneg_of_nonpos hg.le (show x ≤ 0 by omega)
        linarith [hT j]
      have hzpos : 1 ≤ z := by
        by_contra! hn
        have hh := mul_nonpos_of_nonneg_of_nonpos hg.le (show z ≤ 0 by omega)
        change T (j + 1) = g * z at hnext
        linarith [hT (j + 1)]
      have hwpos : 0 ≤ w := by
        by_contra! hn
        have hh := mul_neg_of_pos_of_neg (show 0 < 3 * g by omega) hn
        have hnn : 0 ≤ (R (j + 1) : ℤ) := by positivity
        linarith
      have hc := mul_le_mul_of_nonneg_left (reduced_charge hxpos hzpos hwpos (show z = _ from rfl)) hg.le
      change T (j + 1) = g * z at hnext
      unfold Q P
      rw [hx, hnext, lifted_mul hg, lifted_mul hg]
      have hmax : max ((r (j + 1) : ℤ) - 3 * g) 0 ≤ 3 * g * max (w - 1) 0 := by
        apply max_le
        · have hh := mul_le_mul_of_nonneg_left (le_max_left (w - 1) 0) (show 0 ≤ 3 * g by omega)
          linarith
        · exact mul_nonneg (by omega) (le_max_right _ _)
      linarith
  have hsum := sum_le_sum (s := Ico U V) hQ
  have hpenalty : (∑ j ∈ Ico U V, if j ∈ loss then 12 * g else 0) ≤
      12 * g * ((e : ℤ) + (e + 1) * (B.card : ℤ)) := by
    rw [← sum_filter, sum_const, nsmul_eq_mul, mul_comm]
    apply mul_le_mul_of_nonneg_left _ (by omega)
    have hsub : ((Ico U V).filter fun j => j ∈ loss) ⊆ loss :=
      fun _ hj => (mem_filter.mp hj).2
    exact_mod_cast (card_le_card hsub).trans hcard
  have hsumQ : (∑ j ∈ Ico U V, Q j) =
      4 * (∑ j ∈ Ico U V, (R (j + 1) : ℤ)) - 2 * (T U - T V) +
        (P (T U) - P (T V)) := by
    have he (j : ℕ) : Q j = 4 * (R (j + 1) : ℤ) -
        2 * (T j - T (j + 1)) + (P (T j) - P (T (j + 1))) := by
      unfold Q
      linarith [step j]
    rw [sum_congr rfl (fun j _ => he j), sum_add_distrib, sum_sub_distrib, ← mul_sum, ← mul_sum,
      sum_difference T hUV]
    exact congrArg (_ + ·) (sum_difference (P ∘ T) hUV)
  simp only [sum_add_distrib] at hsum
  rw [← mul_sum _ _ 3, sum_const, nsmul_eq_mul, Nat.card_Ico, Nat.cast_sub hUV, hsumQ] at hsum
  have hpu := (lifted_bounds hg.le (T U)).2
  have hpv := (lifted_bounds hg.le (T V)).1
  have htu := hT U
  change P (T U) ≤ 4 * g at hpu
  change -2 * g ≤ P (T V) at hpv
  change 6 * g * ((V : ℤ) - U) + _ ≤
    _ + 12 * g * ((e : ℤ) + (e + 1) * (B.card : ℤ)) + _ + 6 * g
  linarith

private theorem sum_succ_Ico {A : Type*} [AddCommMonoid A] (f : ℕ → A) (U V : ℕ) :
    (∑ j ∈ Ico U V, f (j + 1)) = ∑ j ∈ Ioc U V, f j := by
  refine sum_bij (fun j _ => j + 1) ?_ ?_ ?_ (fun _ _ => rfl)
  · intro j hj
    obtain ⟨_, _⟩ := mem_Ico.mp hj
    exact mem_Ioc.mpr ⟨by omega, by omega⟩
  · intro a _ b _ h
    omega
  · intro j hj
    obtain ⟨_, _⟩ := mem_Ioc.mp hj
    exact ⟨j - 1, mem_Ico.mpr ⟨by omega, by omega⟩, by omega⟩

/-- All-interval carry summation for a positive monic cubic or quartic,
with the three-quarter excess term retained. -/
theorem interval_excess {y : ℝ} (hy : Irrational y) (hy₀ : 0 ≤ y) (hy₁ : y < 1)
    {k e : ℕ} (hk : k = 1 ∨ k = 2) (hfact : (k + 2).factorial = 3 * 2 ^ e)
    {b : ℕ → ℕ} {C : ℕ} (hC : polyValue (k + 2) b y = C) {U V : ℕ} (hUV : U ≤ V) :
    let g : ℤ := 2 ^ e
    let S : ℤ := wordCount 2 1 y 1 V
    let L : ℤ := ∑ h ∈ range (k + 1), (b h : ℤ)
    let A : ℤ := (if k + 1 = 2 then 11 else 51) * (1 + L)
    6 * g * ((V : ℤ) - U) +
      3 * (∑ j ∈ Ioc U V, max ((orderedColumn y (k + 2) j : ℤ) - 3 * g) 0) ≤
      4 * (∑ j ∈ Ioc U V, (orderedColumn y (k + 2) j : ℤ)) +
        12 * g * ((e : ℤ) + (e + 1) * (k + 2) * S ^ (k + 1)) +
        2 * A * (1 + S ^ (k + 1)) + 6 * g + 4 * L * S ^ (k + 1) := by
  let B := badColumns (onePositions y V) k
  have hR (j : ℕ) : orderedColumn y (k + 2) j ≤ weightedColumn y (k + 2) b j :=
    Nat.le_add_right _ _
  have hg (j : ℕ) (hj : j ≤ V) (hjB : j ∉ B) :
      (3 * 2 ^ e : ℕ) ∣ weightedColumn y (k + 2) b j := by
    rw [← hfact]
    exact good_column_dvd hj hjB
  have hraw := charge_interval (weightedColumn y (k + 2) b) (orderedColumn y (k + 2)) B
    hUV (carry_pos hy hy₀ hy₁ (by omega) hC) hR (carry_succ y _ b C) hg
  rw [sum_succ_Ico (fun j => max ((orderedColumn y (k + 2) j : ℤ) - 3 * (2 : ℤ) ^ e) 0),
    sum_succ_Ico (fun j => (weightedColumn y (k + 2) b j : ℤ))] at hraw
  simp only [weightedColumn, Nat.cast_add, sum_add_distrib] at hraw
  have hcard := card_badColumns (onePositions y V) k
  rw [card_onePositions] at hcard
  have hcast : (B.card : ℤ) ≤ (k + 2 : ℤ) * (wordCount 2 1 y 1 V : ℤ) ^ (k + 1) := by
    exact_mod_cast hcard
  have hpen := mul_le_mul_of_nonneg_left
    (add_le_add_left (mul_le_mul_of_nonneg_left hcast (show (0 : ℤ) ≤ e + 1 by positivity)) (e : ℤ))
    (show (0 : ℤ) ≤ 12 * 2 ^ e by positivity)
  have hq : k + 1 = 2 ∨ k + 1 = 3 := by omega
  have hTC := carry_cap hy₀ hy₁ hq hC V
  have hl := lower_mass_le (y := y) (k := k) b (J := Ioc U V) fun j hj => (mem_Ioc.mp hj).2
  have hL : (∑ j ∈ Ioc U V, (lowerColumn y (k + 2) b j : ℤ)) ≤
      (∑ h ∈ range (k + 1), (b h : ℤ)) * (wordCount 2 1 y 1 V : ℤ) ^ (k + 1) := by
    rw [card_onePositions] at hl
    exact_mod_cast hl
  rcases hk with rfl | rfl <;>
    push_cast at hTC <;>
    dsimp only <;>
    norm_num at hraw hTC hL ⊢ <;>
    linear_combination hraw + hpen + 2 * hTC + 4 * hL

/-- All-interval lower bound for the ordered monic columns. Here `K` is half of
the degree factorial. The displayed arithmetic premise supplies an explicit
coefficient for the carry, exceptional columns and lower-degree mass. -/
theorem interval_lower {y : ℝ} (hy : Irrational y) (hy₀ : 0 ≤ y) (hy₁ : y < 1)
    {k e K C_f : ℕ} (hk : k = 1 ∨ k = 2) (hfact : (k + 2).factorial = 3 * 2 ^ e)
    (hK : 2 * K = 3 * 2 ^ e)
    {b : ℕ → ℕ} {C : ℕ} (hC : polyValue (k + 2) b y = C)
    (herror : 12 * 2 ^ e * (e + (e + 1) * (k + 2)) +
      2 * ((if k + 1 = 2 then 11 else 51) * (1 + ∑ h ∈ range (k + 1), b h)) +
      6 * 2 ^ e + 4 * (∑ h ∈ range (k + 1), b h) ≤ 4 * C_f)
    {U V : ℕ} (hUV : U ≤ V) :
    K * (V - U) ≤ (∑ j ∈ Ioc U V, orderedColumn y (k + 2) j) +
      C_f * (1 + wordCount 2 1 y 1 V ^ (k + 1)) := by
  let g : ℤ := 2 ^ e
  let L : ℤ := ∑ h ∈ range (k + 1), (b h : ℤ)
  let A : ℤ := (if k + 1 = 2 then 11 else 51) * (1 + L)
  let p : ℤ := (wordCount 2 1 y 1 V : ℤ) ^ (k + 1)
  let M : ℤ := ∑ j ∈ Ioc U V, (orderedColumn y (k + 2) j : ℤ)
  have hp : 0 ≤ p := by unfold p; positivity
  have hE : 0 ≤ ∑ j ∈ Ioc U V, max ((orderedColumn y (k + 2) j : ℤ) - 3 * g) 0 :=
    sum_nonneg fun _ _ => le_max_right _ _
  have h := interval_excess hy hy₀ hy₁ hk hfact hC hUV
  change 6 * g * ((V : ℤ) - U) + _ ≤
    4 * M + 12 * g * ((e : ℤ) + (e + 1) * (k + 2) * p) + 2 * A * (1 + p) +
      6 * g + 4 * L * p at h
  have hbad : 12 * g * ((e : ℤ) + (e + 1) * (k + 2) * p) ≤
      12 * g * ((e : ℤ) + (e + 1) * (k + 2)) * (1 + p) := by
    rw [mul_assoc (12 * g)]
    refine mul_le_mul_of_nonneg_left ?_ (by positivity)
    calc
      _ ≤ (e : ℤ) * (1 + p) + ((e : ℤ) + 1) * (k + 2) * (1 + p) := by
        exact add_le_add (le_mul_of_one_le_right (by positivity) (by omega))
          (mul_le_mul_of_nonneg_left (by omega) (by positivity))
      _ = _ := by ring
  have hboundary : 6 * g ≤ 6 * g * (1 + p) :=
    le_mul_of_one_le_right (by positivity) (by omega)
  have hlower : 4 * L * p ≤ 4 * L * (1 + p) :=
    mul_le_mul_of_nonneg_left (by omega) (by unfold L; positivity)
  have hcast : 12 * g * ((e : ℤ) + (e + 1) * (k + 2)) + 2 * A + 6 * g + 4 * L ≤
      4 * (C_f : ℤ) := by
    unfold g A L
    by_cases he : k + 1 = 2 <;> simp only [he, ite_true, ite_false] at herror ⊢ <;>
      exact_mod_cast herror
  have hbound := mul_le_mul_of_nonneg_right hcast (show 0 ≤ 1 + p by omega)
  have hs : 6 * g * ((V : ℤ) - U) ≤ 4 * M + 4 * C_f * (1 + p) := by
    linear_combination h + 3 * hE + hbad + hboundary + hlower + hbound
  have hK' : 2 * (K : ℤ) = 3 * g := by unfold g; exact_mod_cast hK
  have he : 4 * ((K : ℤ) * ((V : ℤ) - U)) = 6 * g * ((V : ℤ) - U) := by
    linear_combination (2 * ((V : ℤ) - U)) * hK'
  rw [← he] at hs
  have ht : (K : ℤ) * ((V : ℤ) - U) ≤ M + C_f * (1 + p) := by linarith only [hs]
  rw [← Nat.cast_sub hUV] at ht
  unfold M p at ht
  exact_mod_cast ht

open Polynomial in
/-- A root in `(0,1)` of a monic integer polynomial of the displayed form is irrational. -/
theorem polyValue_irrational {y : ℝ} (hy₀ : 0 < y) (hy₁ : y < 1) {d : ℕ}
    (hd : 0 < d) {b : ℕ → ℕ} {c : ℕ} (hy : polyValue d b y = c) : Irrational y := by
  let q : ℤ[X] := (∑ h ∈ range (d - 1), Polynomial.C (b h : ℤ) * X ^ (h + 1)) -
    Polynomial.C (c : ℤ)
  have hq : q.natDegree ≤ d - 1 := by
    refine (natDegree_sub_le_of_le (m := d - 1) (n := d - 1) ?_ ?_).trans (max_self _).le
    · apply natDegree_sum_le_of_forall_le
      intro h hh
      refine (natDegree_C_mul_le _ _).trans ?_
      rw [natDegree_X_pow]
      have := mem_range.mp hh
      omega
    · simp
  have hnd : q.natDegree < d := by omega
  have hdeg : q.degree < d := degree_le_natDegree.trans_lt (WithBot.coe_lt_coe.mpr hnd)
  have hint : IsIntegral ℤ y := by
    refine ⟨X ^ d + q, monic_X_pow_add hdeg, ?_⟩
    have hs : eval₂ (Int.castRingHom ℝ) y
        (∑ h ∈ range (d - 1), Polynomial.C (b h : ℤ) * X ^ (h + 1)) =
        ∑ h ∈ range (d - 1), (b h : ℝ) * y ^ (h + 1) := by
      change (eval₂RingHom (Int.castRingHom ℝ) y) _ = _
      rw [map_sum]
      simp
    change eval₂ (Int.castRingHom ℝ) y (X ^ d + q) = 0
    rw [eval₂_add, eval₂_pow, eval₂_X]
    unfold q
    rw [eval₂_sub, hs, eval₂_C]
    have he := sub_eq_zero.mpr hy
    unfold polyValue at he
    change y ^ d + ((∑ h ∈ range (d - 1), (b h : ℝ) * y ^ (h + 1)) - ((c : ℤ) : ℝ)) = 0
    rw [Int.cast_natCast]
    linarith only [he]
  rintro ⟨r, hr⟩
  rw [← hr] at hint
  obtain ⟨z, hz⟩ := IsIntegrallyClosed.isIntegral_iff.mp (isIntegral_ratCast_iff.mp hint)
  have he : (z : ℝ) = y := by
    rw [← hr, ← hz]
    simp
  have hz₀ : (0 : ℤ) < z := by exact_mod_cast (show (0 : ℝ) < z by rw [he]; exact hy₀)
  have hz₁ : z < 1 := by exact_mod_cast (show (z : ℝ) < 1 by rw [he]; exact hy₁)
  omega

/-- The real cube root of two. -/
def cbrtTwo : ℝ := (2 : ℝ) ^ ((1 : ℝ) / 3)

private theorem cbrtTwo_data : 1 < cbrtTwo ∧ cbrtTwo < 2 ∧ cbrtTwo ^ 3 = 2 := by
  refine ⟨Real.one_lt_rpow (by norm_num) (by norm_num), ?_, ?_⟩
  · unfold cbrtTwo
    calc
      _ < (2 : ℝ) ^ (1 : ℝ) := (Real.rpow_lt_rpow_left_iff (by norm_num)).mpr (by norm_num)
      _ = _ := Real.rpow_one _
  · unfold cbrtTwo
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num : (0 : ℝ) ≤ 2)]
    norm_num

/-- The polynomial defining the plastic constant has a root between one and two. -/
theorem plastic_exists : ∃ x : ℝ, 1 < x ∧ x < 2 ∧ x ^ 3 = x + 1 := by
  let f (x : ℝ) := x ^ 3 - x - 1
  have hcont : ContinuousOn f (Set.Icc 1 2) := by unfold f; fun_prop
  have h0 : (0 : ℝ) ∈ Set.Icc (f 1) (f 2) := by norm_num [f]
  obtain ⟨x, hx, he⟩ := intermediate_value_Icc (by norm_num : (1 : ℝ) ≤ 2) hcont h0
  change x ^ 3 - x - 1 = 0 at he
  have hleft : x ≠ 1 := by rintro rfl; norm_num at he
  have hright : x ≠ 2 := by rintro rfl; norm_num at he
  exact ⟨x, lt_of_le_of_ne hx.1 (Ne.symm hleft), lt_of_le_of_ne hx.2 hright, by linarith⟩

/-- The real root of `x³ = x + 1`. -/
def plastic : ℝ := Classical.choose plastic_exists

private theorem plastic_data : 1 < plastic ∧ plastic < 2 ∧ plastic ^ 3 = plastic + 1 :=
  Classical.choose_spec plastic_exists

private theorem plastic_root_gt_one {x : ℝ} (hx : x ^ 3 = x + 1) : 1 < x := by
  by_contra! hn
  rcases le_or_gt x (-1) with h | h
  · have hm := mul_nonpos_of_nonneg_of_nonpos (sq_nonneg x) (show x + 1 ≤ 0 by linarith)
    nlinarith
  · rcases le_or_gt x 0 with hx₀ | hx₀
    · have hm := mul_nonpos_of_nonneg_of_nonpos (sq_nonneg x) hx₀
      nlinarith
    · have hs : x ^ 2 ≤ 1 ^ 2 := pow_le_pow_left₀ hx₀.le hn _
      have hm := mul_nonneg hx₀.le (sub_nonneg.mpr hs)
      nlinarith

/-- The plastic constant is the unique real solution of its cubic equation. -/
theorem plastic_unique (x : ℝ) : x ^ 3 = x + 1 ↔ x = plastic := by
  constructor
  · intro hx
    have h₁ := plastic_root_gt_one hx
    have h₂ := plastic_data.1
    have hpos : 0 < x ^ 2 + x * plastic + plastic ^ 2 - 1 := by
      have hm := mul_pos (show 0 < x by linarith) (show 0 < plastic by linarith)
      nlinarith [sq_nonneg (x - 1), sq_nonneg plastic]
    have he : (x - plastic) * (x ^ 2 + x * plastic + plastic ^ 2 - 1) = 0 := by
      linear_combination hx - plastic_data.2.2
    exact sub_eq_zero.mp ((mul_eq_zero.mp he).resolve_right hpos.ne')
  · rintro rfl
    exact plastic_data.2.2

/-- The sum of the square roots of two and three. -/
def sqrtTwoAddSqrtThree : ℝ := Real.sqrt 2 + Real.sqrt 3

private theorem sqrt_sum_data : 3 < sqrtTwoAddSqrtThree ∧ sqrtTwoAddSqrtThree < 4 ∧
    sqrtTwoAddSqrtThree ^ 4 - 10 * sqrtTwoAddSqrtThree ^ 2 + 1 = 0 := by
  have hs2 := Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)
  have hs3 := Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 3)
  have h2lo : (7 / 5 : ℝ) < Real.sqrt 2 := by
    rw [Real.lt_sqrt (by norm_num)]
    norm_num
  have h3lo : (8 / 5 : ℝ) < Real.sqrt 3 := by
    rw [Real.lt_sqrt (by norm_num)]
    norm_num
  have h2hi : Real.sqrt 2 < (2 : ℝ) := by
    rw [Real.sqrt_lt (by norm_num) (by norm_num)]
    norm_num
  have h3hi : Real.sqrt 3 < (2 : ℝ) := by
    rw [Real.sqrt_lt (by norm_num) (by norm_num)]
    norm_num
  have hh : sqrtTwoAddSqrtThree ^ 2 - 5 = 2 * (Real.sqrt 2 * Real.sqrt 3) := by
    unfold sqrtTwoAddSqrtThree
    nlinarith
  have hh' := congrArg (fun z : ℝ => z ^ 2) hh
  change (sqrtTwoAddSqrtThree ^ 2 - 5) ^ 2 = (2 * (Real.sqrt 2 * Real.sqrt 3)) ^ 2 at hh'
  rw [mul_pow, mul_pow, hs2, hs3] at hh'
  refine ⟨by unfold sqrtTwoAddSqrtThree; linarith, by unfold sqrtTwoAddSqrtThree; linarith, ?_⟩
  linear_combination hh'

private theorem fract_eq_sub {x : ℝ} {z : ℤ} (h₀ : (z : ℝ) ≤ x)
    (h₁ : x < (z : ℝ) + 1) : Int.fract x = x - z := by
  unfold Int.fract
  rw [Int.floor_eq_iff.mpr ⟨h₀, h₁⟩]

/-- The first cubic equation, at the actual fractional part of the cube root of two. -/
theorem cbrtTwo_fractional_polynomial :
    let y := Int.fract cbrtTwo
    y = cbrtTwo - 1 ∧ 0 < y ∧ y < 1 ∧ y ^ 3 + 3 * y ^ 2 + 3 * y = 1 := by
  obtain ⟨h₀, h₁, he⟩ := cbrtTwo_data
  have hf : Int.fract cbrtTwo = cbrtTwo - 1 := by
    simpa using (fract_eq_sub (z := 1) (by push_cast; linarith) (by push_cast; linarith))
  dsimp only
  rw [hf]
  refine ⟨rfl, by linarith, by linarith, ?_⟩
  linear_combination he

/-- The second cubic equation, at the actual fractional part of the plastic constant. -/
theorem plastic_fractional_polynomial :
    let y := Int.fract plastic
    y = plastic - 1 ∧ 0 < y ∧ y < 1 ∧ y ^ 3 + 3 * y ^ 2 + 2 * y = 1 := by
  obtain ⟨h₀, h₁, he⟩ := plastic_data
  have hf : Int.fract plastic = plastic - 1 := by
    simpa using (fract_eq_sub (z := 1) (by push_cast; linarith) (by push_cast; linarith))
  dsimp only
  rw [hf]
  refine ⟨rfl, by linarith, by linarith, ?_⟩
  linear_combination he

/-- The quartic equation, at the actual fractional part of the sum of square roots. -/
theorem sqrtTwoAddSqrtThree_fractional_polynomial :
    let y := Int.fract sqrtTwoAddSqrtThree
    y = sqrtTwoAddSqrtThree - 3 ∧ 0 < y ∧ y < 1 ∧
      y ^ 4 + 12 * y ^ 3 + 44 * y ^ 2 + 48 * y = 8 := by
  obtain ⟨h₀, h₁, he⟩ := sqrt_sum_data
  have hf : Int.fract sqrtTwoAddSqrtThree = sqrtTwoAddSqrtThree - 3 := by
    simpa using (fract_eq_sub (z := 3) (by push_cast; linarith) (by push_cast; linarith))
  dsimp only
  rw [hf]
  refine ⟨rfl, by linarith, by linarith, ?_⟩
  linear_combination he

/-- Lower coefficients for the fractional part of the cube root of two. -/
def cubicTwoCoeffs (_ : ℕ) : ℕ := 3

/-- Lower coefficients for the fractional part of the plastic constant. -/
def plasticCoeffs (h : ℕ) : ℕ := if h = 0 then 2 else 3

/-- Lower coefficients for the fractional part of the sum of square roots. -/
def quarticCoeffs (h : ℕ) : ℕ := if h = 0 then 48 else if h = 1 then 44 else 12

private theorem cbrtTwo_polyValue : polyValue 3 cubicTwoCoeffs (Int.fract cbrtTwo) = ((1 : ℕ) : ℝ) := by
  have h := cbrtTwo_fractional_polynomial.2.2.2
  norm_num [polyValue, cubicTwoCoeffs, sum_range_succ]
  linarith

private theorem plastic_polyValue : polyValue 3 plasticCoeffs (Int.fract plastic) = ((1 : ℕ) : ℝ) := by
  have h := plastic_fractional_polynomial.2.2.2
  norm_num [polyValue, plasticCoeffs, sum_range_succ]
  linarith

private theorem sqrt_sum_polyValue : polyValue 4 quarticCoeffs (Int.fract sqrtTwoAddSqrtThree) = ((8 : ℕ) : ℝ) := by
  have h := sqrtTwoAddSqrtThree_fractional_polynomial.2.2.2
  norm_num [polyValue, quarticCoeffs, sum_range_succ]
  linarith

private theorem wordAt_fract (x : ℝ) (i : ℕ) : wordAt 2 1 (Int.fract x) i = wordAt 2 1 x i := by
  have he : (2 : ℝ) ^ i * Int.fract x =
      (2 : ℝ) ^ i * x - (((2 : ℤ) ^ i * ⌊x⌋ : ℤ) : ℝ) := by
    unfold Int.fract
    push_cast
    ring
  unfold wordAt shift
  norm_num only [Nat.cast_ofNat]
  rw [he, Int.fract_sub_intCast]

private theorem wordCount_fract (x : ℝ) (N : ℕ) :
    wordCount 2 1 (Int.fract x) 1 N = wordCount 2 1 x 1 N := by
  simp only [← card_onePositions]
  congr 1
  simp only [onePositions, wordAt_fract]

private theorem orderedColumn_fract (x : ℝ) (h j : ℕ) :
    orderedColumn (Int.fract x) h j = orderedColumn x h j := by
  simp only [orderedColumn, onePositions, wordAt_fract]

/-- The cubic binary-ones carry estimate for the real cube root of two. -/
theorem cbrtTwo_interval_lower {U V : ℕ} (hUV : U ≤ V) :
    3 * (V - U) ≤ (∑ j ∈ Ioc U V, orderedColumn cbrtTwo 3 j) +
      116 * (1 + wordCount 2 1 cbrtTwo 1 V ^ 2) := by
  obtain ⟨_, h₀, h₁, _⟩ := cbrtTwo_fractional_polynomial
  have hi := polyValue_irrational h₀ h₁ (by decide) cbrtTwo_polyValue
  have h := interval_lower hi h₀.le h₁ (k := 1) (e := 1) (K := 3) (C_f := 116)
    (Or.inl rfl) (by decide) (by decide) cbrtTwo_polyValue
    (by norm_num [cubicTwoCoeffs, sum_range_succ]) hUV
  simpa only [orderedColumn_fract, wordCount_fract] using h

/-- The cubic binary-ones carry estimate for the plastic constant. -/
theorem plastic_interval_lower {U V : ℕ} (hUV : U ≤ V) :
    3 * (V - U) ≤ (∑ j ∈ Ioc U V, orderedColumn plastic 3 j) +
      104 * (1 + wordCount 2 1 plastic 1 V ^ 2) := by
  obtain ⟨_, h₀, h₁, _⟩ := plastic_fractional_polynomial
  have hi := polyValue_irrational h₀ h₁ (by decide) plastic_polyValue
  have h := interval_lower hi h₀.le h₁ (k := 1) (e := 1) (K := 3) (C_f := 104)
    (Or.inl rfl) (by decide) (by decide) plastic_polyValue
    (by norm_num [plasticCoeffs, sum_range_succ]) hUV
  simpa only [orderedColumn_fract, wordCount_fract] using h

/-- The quartic binary-ones carry estimate for the sum of the two square roots. -/
theorem sqrtTwoAddSqrtThree_interval_lower {U V : ℕ} (hUV : U ≤ V) :
    12 * (V - U) ≤ (∑ j ∈ Ioc U V, orderedColumn sqrtTwoAddSqrtThree 4 j) +
      5747 * (1 + wordCount 2 1 sqrtTwoAddSqrtThree 1 V ^ 3) := by
  obtain ⟨_, h₀, h₁, _⟩ := sqrtTwoAddSqrtThree_fractional_polynomial
  have hi := polyValue_irrational h₀ h₁ (by decide) sqrt_sum_polyValue
  have h := interval_lower hi h₀.le h₁ (k := 2) (e := 3) (K := 12) (C_f := 5747)
    (Or.inr rfl) (by decide) (by decide) sqrt_sum_polyValue
    (by norm_num [quarticCoeffs, sum_range_succ]) hUV
  simpa only [orderedColumn_fract, wordCount_fract] using h

/-- Exact rational comparison for the cubic radical in W1-H. -/
theorem cubic_radical_comparison : (1513653 / 1000000 : ℝ) ^ 3 < 867 / 250 := by
  norm_num

/-- Exact rational comparison for the quartic radical in W1-H. -/
theorem quartic_radical_comparison : (1936180 / 1000000 : ℝ) ^ 4 < 1756683 / 125000 := by
  norm_num

/-- At the two-bit cutoff for the fractional part of the cube root of two,
the scaled dyadic-prefix remainder is `3/16`, strictly below the integer carry. -/
theorem cbrtTwo_prefix_remainder_at_two :
    let y := Int.fract cbrtTwo
    let r := 2 ^ (2 : ℕ) * (1 - polyValue 3 cubicTwoCoeffs ((intPrefix 2 y 2 : ℝ) / 2 ^ (2 : ℕ)))
    r = 3 / 16 ∧ r < (carry y 3 cubicTwoCoeffs 1 2 : ℝ) := by
  obtain ⟨hfrac, h₀, h₁, _⟩ := cbrtTwo_fractional_polynomial
  obtain ⟨hlo, _, he⟩ := cbrtTwo_data
  have h5 : (5 / 4 : ℝ) < cbrtTwo := by
    by_contra! hn
    have hp := pow_le_pow_left₀ (show 0 ≤ cbrtTwo by linarith) hn 3
    rw [he] at hp
    norm_num at hp
  have h3 : cbrtTwo < (3 / 2 : ℝ) := by
    by_contra! hn
    have hp := pow_le_pow_left₀ (by norm_num : (0 : ℝ) ≤ 3 / 2) hn 3
    rw [he] at hp
    norm_num at hp
  have hpre : intPrefix 2 (Int.fract cbrtTwo) 2 = 1 := by
    unfold intPrefix
    apply Int.floor_eq_iff.mpr
    rw [hfrac]
    norm_num
    constructor <;> linarith
  have hval : (2 : ℝ) ^ (2 : ℕ) *
      (1 - polyValue 3 cubicTwoCoeffs ((intPrefix 2 (Int.fract cbrtTwo) 2 : ℝ) /
        2 ^ (2 : ℕ))) = 3 / 16 := by
    rw [hpre]
    norm_num [polyValue, cubicTwoCoeffs, sum_range_succ]
  have hi := polyValue_irrational h₀ h₁ (show 0 < 3 by decide) cbrtTwo_polyValue
  have ht := carry_pos hi h₀.le h₁ (show 0 < 3 by decide) cbrtTwo_polyValue 2
  have ht' : (1 : ℝ) ≤ (carry (Int.fract cbrtTwo) 3 cubicTwoCoeffs 1 2 : ℝ) := by exact_mod_cast ht
  dsimp only
  rw [hval]
  exact ⟨rfl, lt_of_lt_of_le (by norm_num) ht'⟩

end NormalityChecker.Phase65HigherDegreeCarry
