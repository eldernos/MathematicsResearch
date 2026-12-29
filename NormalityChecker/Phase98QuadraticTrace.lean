module

public import NormalityChecker.Phase97Complexity
public import Mathlib.NumberTheory.Pell

/-!
# Phase 98 Track C — conjugate traces of real quadratic irrationals

A formalization of the quadratic trace theorem of `notes/phase97/NativeSearch/README.md`, §§1–2.

1. `traceSeq t₁` is the integer sequence `2, t₁, t₁ T₁ - T₀, …`. `QuadraticUnitData x` records a
   multiplier, a conjugate, a unit and the integer traces of `A x uⁿ`. It contains no statement
   about orbits, fractional parts or discrepancy.
2. At base `b = A T_k` every odd power `b^(2m+1) x` is an integer plus an explicit error with the
   sign of `x - x̄`. The odd samples therefore cluster on one side of zero, which bounds the
   repository's `starDiscrepancy` and `radixDiscrepancy` from below.
3. `exists_unitData_of_quadratic` constructs the data for every real quadratic irrational from
   Mathlib's solution of the Pell equation. `√2` and `φ` have separate explicit data.
4. For monic data the largest trace at most `2 ^ N` is accepted by the Phase 97 surrogate test
   `3 / 8 < D`. That theorem proves `7 / 16 < D` for the true discrepancy. It does not prove
   `1 / 2 < D`.
-/

@[expose] public section
set_option autoImplicit false

open Finset NormalityChecker.Phase93Range NormalityChecker.Phase95Order
open NormalityChecker.Phase96Cost NormalityChecker.Phase97Complexity

namespace NormalityChecker.Phase98Quadratic

/-! ## 1. Integer recurrences -/

/-- The two-term recurrence `S (n + 2) = t S (n + 1) - S n` from integer initial values. -/
def pairSeq (t s₀ s₁ : ℤ) : ℕ → ℤ
  | 0 => s₀
  | 1 => s₁
  | n + 2 => t * pairSeq t s₀ s₁ (n + 1) - pairSeq t s₀ s₁ n

/-- Integer traces of the powers of a norm-one unit of trace `t₁`. -/
def traceSeq (t₁ : ℤ) : ℕ → ℤ
  | 0 => 2
  | 1 => t₁
  | k + 2 => t₁ * traceSeq t₁ (k + 1) - traceSeq t₁ k

theorem traceSeq_zero (t₁ : ℤ) : traceSeq t₁ 0 = 2 := rfl

theorem traceSeq_one (t₁ : ℤ) : traceSeq t₁ 1 = t₁ := rfl

theorem traceSeq_add_two (t₁ : ℤ) (k : ℕ) :
    traceSeq t₁ (k + 2) = t₁ * traceSeq t₁ (k + 1) - traceSeq t₁ k := rfl

/-- One multiplication and one subtraction advance a pair of consecutive traces. -/
def traceStep (t₁ : ℤ) (p : ℤ × ℤ) : ℤ × ℤ := (p.2, t₁ * p.2 - p.1)

/-- The trace at index `k` takes `k` pair steps. The recursive definition itself is not meant for
evaluation, since its two calls repeat work. -/
theorem traceStep_iterate (t₁ : ℤ) (k : ℕ) :
    (traceStep t₁)^[k] (2, t₁) = (traceSeq t₁ k, traceSeq t₁ (k + 1)) := by
  induction k with
  | zero => rfl
  | succ k ih => rw [Function.iterate_succ_apply', ih]; rfl

/-- Closed form of the recurrence, for arbitrary real weights `p`, `q`. -/
theorem pairSeq_closed {t s₀ s₁ : ℤ} {p q u : ℝ} (hu : u ≠ 0) (ht : u + u⁻¹ = (t : ℝ))
    (h₀ : (s₀ : ℝ) = p + q) (h₁ : (s₁ : ℝ) = p * u + q * u⁻¹) (n : ℕ) :
    (pairSeq t s₀ s₁ n : ℝ) = p * u ^ n + q * u⁻¹ ^ n := by
  have huv : u * u⁻¹ = 1 := mul_inv_cancel₀ hu
  induction n using Nat.twoStepInduction with
  | zero => simpa [pairSeq] using h₀
  | one => simpa [pairSeq] using h₁
  | more n ih₀ ih₁ =>
    rw [pairSeq]
    push_cast
    rw [ih₀, ih₁]
    linear_combination (-(p * u ^ (n + 1) + q * u⁻¹ ^ (n + 1))) * ht +
      (p * u ^ n + q * u⁻¹ ^ n) * huv

theorem traceSeq_eq_pairSeq (t₁ : ℤ) (k : ℕ) : traceSeq t₁ k = pairSeq t₁ 2 t₁ k := by
  induction k using Nat.twoStepInduction with
  | zero => rfl
  | one => rfl
  | more n ih₀ ih₁ => rw [traceSeq, pairSeq, ih₀, ih₁]

theorem traceSeq_closed {t₁ : ℤ} {u : ℝ} (hu : 1 < u) (ht : u + u⁻¹ = (t₁ : ℝ)) (k : ℕ) :
    (traceSeq t₁ k : ℝ) = u ^ k + u⁻¹ ^ k := by
  rw [traceSeq_eq_pairSeq, pairSeq_closed (p := 1) (q := 1) (by linarith) ht (by norm_num)
    (by rw [one_mul, one_mul, ht]), one_mul, one_mul]

theorem traceSeq_growth {t₁ : ℤ} (ht : 3 ≤ t₁) (k : ℕ) :
    2 ≤ traceSeq t₁ k ∧ traceSeq t₁ k < traceSeq t₁ (k + 1) := by
  induction k with
  | zero => exact ⟨le_rfl, by rw [traceSeq_zero, zero_add, traceSeq_one]; omega⟩
  | succ k ih =>
    refine ⟨by omega, ?_⟩
    rw [traceSeq_add_two]
    nlinarith [ih.1, ih.2]

theorem traceSeq_strictMono {t₁ : ℤ} (ht : 3 ≤ t₁) : StrictMono (traceSeq t₁) :=
  strictMono_nat_of_lt_succ fun k => (traceSeq_growth ht k).2

/-- Each trace dominates a power of two, so searches for a large trace take logarithmic time. -/
theorem two_pow_lt_traceSeq {t₁ : ℤ} (ht : 3 ≤ t₁) (k : ℕ) : 2 ^ k < traceSeq t₁ k := by
  induction k using Nat.twoStepInduction with
  | zero => rw [traceSeq_zero]; norm_num
  | one => rw [traceSeq_one]; omega
  | more n _ ih₁ =>
    obtain ⟨h, h'⟩ := traceSeq_growth ht n
    rw [traceSeq_add_two, pow_succ]
    nlinarith

theorem unit_pow_unbounded {u : ℝ} (hu : 1 < u) : ∀ M : ℝ, ∃ k : ℕ, M < u ^ k :=
  fun M => pow_unbounded_of_one_lt M hu

theorem traceSeq_unbounded {t₁ : ℤ} (ht : 3 ≤ t₁) : ∀ M : ℤ, ∃ k : ℕ, M < traceSeq t₁ k := by
  intro M
  refine ⟨M.toNat, ?_⟩
  have h : (M.toNat : ℤ) < 2 ^ M.toNat := by exact_mod_cast Nat.lt_two_pow_self
  have := two_pow_lt_traceSeq ht M.toNat
  omega

/-- The natural-number base `A T_k`. -/
def traceBase (A : ℕ) (t₁ : ℤ) (k : ℕ) : ℕ := A * (traceSeq t₁ k).toNat

theorem traceBase_cast (A : ℕ) {t₁ : ℤ} (ht : 3 ≤ t₁) (k : ℕ) :
    (traceBase A t₁ k : ℝ) = A * (traceSeq t₁ k : ℝ) := by
  have h : ((traceSeq t₁ k).toNat : ℤ) = traceSeq t₁ k :=
    Int.toNat_of_nonneg (by have := (traceSeq_growth ht k).1; omega)
  rw [traceBase, Nat.cast_mul]
  congr 1
  exact_mod_cast congrArg (Int.cast : ℤ → ℝ) h

theorem two_le_traceBase {A : ℕ} (hA : 1 ≤ A) {t₁ : ℤ} (ht : 3 ≤ t₁) {k : ℕ} (_hk : 1 ≤ k) :
    2 ≤ A * (traceSeq t₁ k).toNat := by
  have := (traceSeq_growth ht k).1
  exact (show 2 ≤ (traceSeq t₁ k).toNat by omega).trans (Nat.le_mul_of_pos_left _ hA)

/-! ## 2. Terminating searches for an index -/

theorem exists_index {t₁ : ℤ} (ht : 3 ≤ t₁) (B : ℕ) :
    ∃ k, 1 ≤ k ∧ (B : ℤ) ≤ traceSeq t₁ k := by
  refine ⟨B + 1, by omega, ?_⟩
  have h : ((B + 1 : ℕ) : ℤ) < 2 ^ (B + 1) := by exact_mod_cast Nat.lt_two_pow_self
  have := two_pow_lt_traceSeq ht (B + 1)
  push_cast at h
  omega

/-- The first positive index whose trace is at least `B`, found by testing `1, 2, 3, …`. -/
def traceIndex (t₁ : ℤ) (ht : 3 ≤ t₁) (B : ℕ) : ℕ := Nat.find (exists_index ht B)

theorem traceIndex_spec {t₁ : ℤ} (ht : 3 ≤ t₁) (B : ℕ) :
    1 ≤ traceIndex t₁ ht B ∧ (B : ℤ) ≤ traceSeq t₁ (traceIndex t₁ ht B) :=
  Nat.find_spec (exists_index ht B)

/-- The search stops after at most `max 1 ⌈log₂ B⌉` steps. -/
theorem traceIndex_le {t₁ : ℤ} (ht : 3 ≤ t₁) (B : ℕ) :
    traceIndex t₁ ht B ≤ max 1 (Nat.clog 2 B) := by
  refine Nat.find_min' _ ⟨le_max_left _ _, ?_⟩
  have h : (B : ℤ) ≤ 2 ^ max 1 (Nat.clog 2 B) := by
    exact_mod_cast (Nat.le_pow_clog (by norm_num) B).trans
      (Nat.pow_le_pow_right (by norm_num) (le_max_right _ _))
  exact h.trans (two_pow_lt_traceSeq ht _).le

/-- Minimality keeps the selected trace within a factor `t₁` of the threshold. -/
theorem traceSeq_traceIndex_le {t₁ : ℤ} (ht : 3 ≤ t₁) {B : ℕ} (hB : 1 ≤ B) :
    traceSeq t₁ (traceIndex t₁ ht B) ≤ t₁ * B := by
  have hB' : (1 : ℤ) ≤ B := by exact_mod_cast hB
  obtain ⟨h₁, _⟩ := traceIndex_spec ht B
  obtain ⟨k, hk⟩ : ∃ k, traceIndex t₁ ht B = k + 1 := ⟨_, (Nat.sub_add_cancel h₁).symm⟩
  rw [hk]
  cases k with
  | zero => rw [zero_add, traceSeq_one]; nlinarith
  | succ k =>
    have hlt : ¬ (1 ≤ k + 1 ∧ (B : ℤ) ≤ traceSeq t₁ (k + 1)) :=
      Nat.find_min (exists_index ht B) (by change k + 1 < traceIndex t₁ ht B; omega)
    have h : traceSeq t₁ (k + 1) < B := by
      by_contra hc
      exact hlt ⟨by omega, not_lt.mp hc⟩
    rw [traceSeq_add_two]
    nlinarith [(traceSeq_growth ht k).1]

/-! ## 3. Unit data -/

/-- Integer trace data for `x`. The last field says only that `A x uⁿ` has integer trace. The
structure asserts nothing about fractional parts or discrepancy. -/
structure QuadraticUnitData (x : ℝ) where
  A : ℕ
  one_le_A : 1 ≤ A
  xbar : ℝ
  u : ℝ
  one_lt_u : 1 < u
  t₁ : ℤ
  three_le_t₁ : 3 ≤ t₁
  unit_trace : u + u⁻¹ = (t₁ : ℝ)
  trAx : ℕ → ℤ
  trAx_eq : ∀ n, (trAx n : ℝ) = (A : ℝ) * (x * u ^ n + xbar * u⁻¹ ^ n)

/-- Two integer initial values determine every trace through the recurrence. -/
noncomputable def QuadraticUnitData.ofInitial {x : ℝ} (A : ℕ) (hA : 1 ≤ A) (xbar u : ℝ)
    (hu : 1 < u) (t₁ : ℤ) (ht₁ : 3 ≤ t₁) (ht : u + u⁻¹ = (t₁ : ℝ)) (s₀ s₁ : ℤ)
    (h₀ : (s₀ : ℝ) = (A : ℝ) * (x + xbar)) (h₁ : (s₁ : ℝ) = (A : ℝ) * (x * u + xbar * u⁻¹)) :
    QuadraticUnitData x where
  A := A
  one_le_A := hA
  xbar := xbar
  u := u
  one_lt_u := hu
  t₁ := t₁
  three_le_t₁ := ht₁
  unit_trace := ht
  trAx := pairSeq t₁ s₀ s₁
  trAx_eq n := by
    rw [pairSeq_closed (p := A * x) (q := A * xbar) (by linarith) ht
      (by rw [h₀]; ring) (by rw [h₁]; ring)]
    ring

/-! ## 4. Odd powers -/

/-- Pairing the terms `j` and `2m + 1 - j` of an odd binomial expansion when `U V = 1`. -/
theorem odd_binomial_pairing {U V : ℝ} (h : U * V = 1) (m : ℕ) :
    (U + V) ^ (2 * m + 1) = ∑ j ∈ range (m + 1), ((2 * m + 1).choose j : ℝ) *
      (U ^ (2 * (m - j) + 1) + V ^ (2 * (m - j) + 1)) := by
  rw [add_pow, show 2 * m + 1 + 1 = (m + 1) + (m + 1) by ring, sum_range_add,
    ← sum_range_reflect (fun j => U ^ (m + 1 + j) * V ^ (2 * m + 1 - (m + 1 + j)) *
      ((2 * m + 1).choose (m + 1 + j) : ℝ)), ← sum_add_distrib]
  refine sum_congr rfl fun j hj => ?_
  have hjm : j ≤ m := Nat.lt_succ_iff.mp (mem_range.mp hj)
  have hp : (U * V) ^ j = 1 := by rw [h, one_pow]
  rw [mul_pow] at hp
  rw [show m + 1 + (m + 1 - 1 - j) = 2 * m + 1 - j by omega,
    show 2 * m + 1 - (2 * m + 1 - j) = j by omega,
    Nat.choose_symm (by omega : j ≤ 2 * m + 1),
    show 2 * m + 1 - j = j + (2 * (m - j) + 1) by omega, pow_add, pow_add]
  linear_combination ((2 * m + 1).choose j : ℝ) *
    (U ^ (2 * (m - j) + 1) + V ^ (2 * (m - j) + 1)) * hp

namespace QuadraticUnitData

variable {x : ℝ} (D : QuadraticUnitData x)

/-- The base `A T_k` attached to the data. -/
def base (k : ℕ) : ℕ := traceBase D.A D.t₁ k

theorem base_eq (k : ℕ) : D.base k = D.A * (traceSeq D.t₁ k).toNat := rfl

theorem two_le_base {k : ℕ} (hk : 1 ≤ k) : 2 ≤ D.base k :=
  two_le_traceBase D.one_le_A D.three_le_t₁ hk

theorem base_cast (k : ℕ) : (D.base k : ℝ) = D.A * (D.u ^ k + D.u⁻¹ ^ k) := by
  rw [base, traceBase_cast _ D.three_le_t₁, traceSeq_closed D.one_lt_u D.unit_trace]

theorem inv_pow_pos (k : ℕ) : 0 < D.u⁻¹ ^ k :=
  pow_pos (inv_pos.mpr (zero_lt_one.trans D.one_lt_u)) k

theorem inv_pow_le_one (k : ℕ) : D.u⁻¹ ^ k ≤ 1 :=
  pow_le_one₀ (inv_pos.mpr (zero_lt_one.trans D.one_lt_u)).le (inv_le_one_of_one_le₀ D.one_lt_u.le)

theorem trace_sub_one_le (k : ℕ) : (traceSeq D.t₁ k : ℝ) - 1 ≤ D.u ^ k := by
  rw [traceSeq_closed D.one_lt_u D.unit_trace]
  linarith [D.inv_pow_le_one k]

theorem trace_sub_one_lt {k : ℕ} (hk : 1 ≤ k) : (traceSeq D.t₁ k : ℝ) - 1 < D.u ^ k := by
  rw [traceSeq_closed D.one_lt_u D.unit_trace]
  have : D.u⁻¹ ^ k < 1 := pow_lt_one₀ (inv_pos.mpr (zero_lt_one.trans D.one_lt_u)).le
    (inv_lt_one_of_one_lt₀ D.one_lt_u) (by omega)
  linarith

/-- The integer part of the paired expansion at exponent `2m + 1`. -/
def oddHead (k m : ℕ) : ℤ :=
  ∑ j ∈ range (m + 1), ((2 * m + 1).choose j : ℤ) * (D.A : ℤ) ^ (2 * m) *
    D.trAx (k * (2 * (m - j) + 1))

/-- The paired sum of inverse unit powers. -/
noncomputable def oddSum (k m : ℕ) : ℝ :=
  ∑ j ∈ range (m + 1), ((2 * m + 1).choose j : ℝ) * D.u⁻¹ ^ (k * (2 * (m - j) + 1))

/-- The exact distance, with sign, from `oddHead` to `b^(2m+1) x`. -/
noncomputable def oddError (k m : ℕ) : ℝ :=
  (D.A : ℝ) ^ (2 * m + 1) * (x - D.xbar) * D.oddSum k m

/-- **Exact odd pairing.** No term survives at the centre of an odd binomial expansion. -/
theorem odd_pairing (k m : ℕ) :
    (D.base k : ℝ) ^ (2 * m + 1) * x = (D.oddHead k m : ℝ) + D.oddError k m := by
  have huv : D.u ^ k * D.u⁻¹ ^ k = 1 := by
    rw [← mul_pow, mul_inv_cancel₀ (zero_lt_one.trans D.one_lt_u).ne', one_pow]
  rw [D.base_cast, mul_pow, odd_binomial_pairing huv, oddHead, oddError, oddSum]
  push_cast
  rw [mul_sum, sum_mul, mul_sum, ← sum_add_distrib]
  refine sum_congr rfl fun j _ => ?_
  rw [D.trAx_eq, ← pow_mul, ← pow_mul, pow_succ (D.A : ℝ) (2 * m)]
  ring

theorem oddSum_pos (k m : ℕ) : 0 < D.oddSum k m :=
  sum_pos (fun j hj => mul_pos (Nat.cast_pos.mpr (Nat.choose_pos (by
    have := mem_range.mp hj; omega))) (D.inv_pow_pos _)) ⟨0, by simp⟩

/-- The binomial weights below the centre add to `4 ^ m`. -/
theorem oddSum_le (k m : ℕ) : D.oddSum k m ≤ 4 ^ m * D.u⁻¹ ^ k := by
  have hs : (∑ j ∈ range (m + 1), ((2 * m + 1).choose j : ℝ)) = 4 ^ m := by
    exact_mod_cast Nat.sum_range_choose_halfway m
  rw [← hs, sum_mul]
  refine sum_le_sum fun j _ => mul_le_mul_of_nonneg_left ?_ (Nat.cast_nonneg _)
  exact pow_le_pow_of_le_one (inv_pos.mpr (zero_lt_one.trans D.one_lt_u)).le
    (inv_le_one_of_one_le₀ D.one_lt_u.le) (Nat.le_mul_of_pos_right _ (by omega))

/-- Every odd error has the sign of `x - x̄`. -/
theorem sign_oddError (k m : ℕ) :
    SignType.sign (D.oddError k m) = SignType.sign (x - D.xbar) := by
  have hA : (0 : ℝ) < D.A := by exact_mod_cast D.one_le_A
  rw [oddError, sign_mul, sign_mul, sign_pos (pow_pos hA _), sign_pos (D.oddSum_pos k m),
    one_mul, mul_one]

/-- The sharp constant. Equality holds at the first odd exponent. -/
theorem abs_oddError_le_half (k m : ℕ) :
    |D.oddError k m| ≤ (2 * D.A : ℝ) ^ (2 * m + 1) * |x - D.xbar| / D.u ^ k / 2 := by
  have h := D.oddSum_le k m
  have hp : (2 * D.A : ℝ) ^ (2 * m + 1) = 2 * 4 ^ m * (D.A : ℝ) ^ (2 * m + 1) := by
    rw [mul_pow, pow_succ (2 : ℝ), pow_mul, show (2 : ℝ) ^ 2 = 4 by norm_num]; ring
  rw [oddError, abs_mul, abs_mul, abs_of_pos (D.oddSum_pos k m),
    abs_of_nonneg (by positivity : (0 : ℝ) ≤ (D.A : ℝ) ^ (2 * m + 1)), hp]
  calc (D.A : ℝ) ^ (2 * m + 1) * |x - D.xbar| * D.oddSum k m
      ≤ (D.A : ℝ) ^ (2 * m + 1) * |x - D.xbar| * (4 ^ m * D.u⁻¹ ^ k) :=
        mul_le_mul_of_nonneg_left h (by positivity)
    _ = _ := by rw [inv_pow]; ring

theorem abs_oddError_zero (k : ℕ) :
    |D.oddError k 0| = (2 * D.A : ℝ) ^ (2 * 0 + 1) * |x - D.xbar| / D.u ^ k / 2 := by
  have hu : 0 < D.u := zero_lt_one.trans D.one_lt_u
  have hs : D.oddSum k 0 = (D.u ^ k)⁻¹ := by simp [oddSum]
  rw [oddError, hs, abs_mul, abs_mul, abs_of_pos (inv_pos.mpr (pow_pos hu k)),
    abs_of_nonneg (by positivity : (0 : ℝ) ≤ (D.A : ℝ) ^ (2 * 0 + 1))]
  ring

theorem abs_oddError_le (k m : ℕ) :
    |D.oddError k m| ≤ (2 * D.A : ℝ) ^ (2 * m + 1) * |x - D.xbar| / D.u ^ k := by
  have hu : 0 < D.u := zero_lt_one.trans D.one_lt_u
  exact (D.abs_oddError_le_half k m).trans (half_le_self (by positivity))

/-- A bound uniform over the odd exponents below `L + 1`, including the last one. -/
theorem abs_oddError_le_last {k m L : ℕ} (hm : 2 * m + 1 ≤ L) :
    |D.oddError k m| ≤ (2 * D.A : ℝ) ^ L * |x - D.xbar| / D.u ^ k / 2 := by
  have hu : 0 < D.u := zero_lt_one.trans D.one_lt_u
  have hA : (1 : ℝ) ≤ D.A := by exact_mod_cast D.one_le_A
  refine (D.abs_oddError_le_half k m).trans ?_
  gcongr
  linarith

/-! ## 5. From one-sided samples to discrepancy -/

end QuadraticUnitData

theorem shift_eq_of_nonneg {b i : ℕ} {x e : ℝ} {M : ℤ} (h : (b : ℝ) ^ i * x = M + e)
    (h₀ : 0 ≤ e) (h₁ : e < 1) : shift b x i = e := by
  rw [shift, h, Int.fract_intCast_add, Int.fract_eq_self.mpr ⟨h₀, h₁⟩]

theorem shift_eq_of_neg {b i : ℕ} {x e : ℝ} {M : ℤ} (h : (b : ℝ) ^ i * x = M + e)
    (h₀ : e < 0) (h₁ : -1 ≤ e) : shift b x i = 1 + e := by
  rw [shift, h, Int.fract_intCast_add, ← Int.fract_add_one, add_comm,
    Int.fract_eq_self.mpr ⟨by linarith, by linarith⟩]

/-- Samples in `[0, δ)` give an excess on that interval. -/
theorem starDiscrepancy_ge_of_right {b N : ℕ} {x δ : ℝ} {S : Finset ℕ} (hS : S ⊆ range N)
    (h₀ : 0 ≤ δ) (h₁ : δ ≤ 1) (h : ∀ i ∈ S, shift b x i < δ) :
    (S.card : ℝ) / N - δ ≤ starDiscrepancy b x N := by
  have hf : (S.card : ℝ) / N ≤ frequency (shift b x) 0 δ N := by
    unfold frequency
    refine div_le_div_of_nonneg_right (Nat.cast_le.mpr (card_le_card fun i hi => ?_))
      (Nat.cast_nonneg _)
    exact mem_filter.mpr ⟨hS hi, Int.fract_nonneg _, h i hi⟩
  have := (le_abs_self _).trans (anchored_le_starDiscrepancy b x N h₀ h₁)
  linarith

/-- Samples in `[1 - δ, 1)` give a deficit on the complement `[0, 1 - δ)`. -/
theorem starDiscrepancy_ge_of_left {b N : ℕ} {x δ : ℝ} {S : Finset ℕ} (hS : S ⊆ range N)
    (hN : 1 ≤ N) (h₀ : 0 ≤ δ) (h₁ : δ ≤ 1) (h : ∀ i ∈ S, 1 - δ ≤ shift b x i) :
    (S.card : ℝ) / N - δ ≤ starDiscrepancy b x N := by
  have hN' : (0 : ℝ) < N := by exact_mod_cast hN
  have hsub : (range N).filter (fun i => 0 ≤ shift b x i ∧ shift b x i < 1 - δ) ⊆
      range N \ S := by
    intro i hi
    obtain ⟨hr, _, hlt⟩ := mem_filter.mp hi
    exact mem_sdiff.mpr ⟨hr, fun hs => (h i hs).not_gt hlt⟩
  have hc := card_le_card hsub
  have hc' : (((range N).filter (fun i => 0 ≤ shift b x i ∧ shift b x i < 1 - δ)).card : ℝ) +
      S.card ≤ N := by
    have := card_sdiff_add_card_eq_card hS
    rw [card_range] at this
    exact_mod_cast (show _ + S.card ≤ N by omega)
  have hf : frequency (shift b x) 0 (1 - δ) N + (S.card : ℝ) / N ≤ 1 := by
    unfold frequency
    rw [← add_div, div_le_one hN']
    exact hc'
  have := (neg_le_abs _).trans
    (anchored_le_starDiscrepancy b x N (by linarith : 0 ≤ 1 - δ) (by linarith))
  linarith

/-- The first `n` odd exponents. -/
def oddIndices (n : ℕ) : Finset ℕ := (range n).image fun m => 2 * m + 1

theorem card_oddIndices (n : ℕ) : (oddIndices n).card = n := by
  rw [oddIndices, card_image_of_injective _ (fun a b h => by simpa using h), card_range]

theorem oddIndices_subset {n N : ℕ} (h : 2 * n ≤ N) : oddIndices n ⊆ range N := by
  intro i hi
  obtain ⟨m, hm, rfl⟩ := mem_image.mp hi
  have := mem_range.mp hm
  exact mem_range.mpr (by omega)

/-- All odd positions below `N` are the first `⌊N / 2⌋` of them. -/
theorem mem_oddIndices_half {N i : ℕ} : i ∈ oddIndices (N / 2) ↔ i < N ∧ i % 2 = 1 := by
  simp only [oddIndices, mem_image, mem_range]
  constructor
  · rintro ⟨m, hm, rfl⟩
    omega
  · rintro ⟨h, h'⟩
    exact ⟨i / 2, by omega, by omega⟩

namespace QuadraticUnitData

variable {x : ℝ} (D : QuadraticUnitData x)

/-- If `x ≥ x̄` the small odd samples lie in `[0, δ)`. -/
theorem shift_odd_right (hx : D.xbar ≤ x) {k m : ℕ} {δ : ℝ} (hδ : δ ≤ 1)
    (h : |D.oddError k m| < δ) : shift (D.base k) x (2 * m + 1) < δ := by
  have he : 0 ≤ D.oddError k m :=
    mul_nonneg (mul_nonneg (by positivity) (sub_nonneg.mpr hx)) (D.oddSum_pos k m).le
  rw [abs_of_nonneg he] at h
  rwa [shift_eq_of_nonneg (D.odd_pairing k m) he (h.trans_le hδ)]

/-- If `x < x̄` the small odd samples lie in `(1 - δ, 1)`. -/
theorem shift_odd_left (hx : x < D.xbar) {k m : ℕ} {δ : ℝ} (hδ : δ ≤ 1)
    (h : |D.oddError k m| < δ) : 1 - δ < shift (D.base k) x (2 * m + 1) := by
  have hA : (0 : ℝ) < D.A := by exact_mod_cast D.one_le_A
  have he : D.oddError k m < 0 :=
    mul_neg_of_neg_of_pos (mul_neg_of_pos_of_neg (pow_pos hA _) (sub_neg.mpr hx))
      (D.oddSum_pos k m)
  rw [abs_of_neg he] at h
  rw [shift_eq_of_neg (D.odd_pairing k m) he (by linarith)]
  linarith

/-- **Count conversion.** If the first `n` odd errors are below `δ`, both discrepancies are at
least `n / N - δ`. All other observations, including the one at exponent zero, are unrestricted. -/
theorem discrepancy_ge_of_errors {k n N : ℕ} {δ : ℝ} (hN : 1 ≤ N) (hn : 2 * n ≤ N)
    (h₀ : 0 ≤ δ) (h₁ : δ ≤ 1) (h : ∀ m < n, |D.oddError k m| < δ) :
    (n : ℝ) / N - δ ≤ starDiscrepancy (D.base k) x N ∧
      (n : ℝ) / N - δ ≤ radixDiscrepancy (D.base k) x N := by
  have hs : (n : ℝ) / N - δ ≤ starDiscrepancy (D.base k) x N := by
    have hsub := oddIndices_subset hn
    rcases le_or_gt D.xbar x with hx | hx
    · have := starDiscrepancy_ge_of_right (b := D.base k) (x := x) hsub h₀ h₁ (by
        intro i hi
        obtain ⟨m, hm, rfl⟩ := mem_image.mp hi
        exact D.shift_odd_right hx h₁ (h m (mem_range.mp hm)))
      rwa [card_oddIndices] at this
    · have := starDiscrepancy_ge_of_left (b := D.base k) (x := x) hsub hN h₀ h₁ (by
        intro i hi
        obtain ⟨m, hm, rfl⟩ := mem_image.mp hi
        exact (D.shift_odd_left hx h₁ (h m (mem_range.mp hm))).le)
      rwa [card_oddIndices] at this
  exact ⟨hs, hs.trans (starDiscrepancy_le_radixDiscrepancy _ _ _)⟩

/-- An integer threshold that forces every odd error below `N` under `δ`. -/
theorem abs_oddError_lt_of_threshold {k m N : ℕ} {δ : ℝ} (hδ : 0 < δ) (hk : 1 ≤ k)
    (hm : 2 * m + 1 < N)
    (hT : (2 * D.A : ℝ) ^ (N - 1) * |x - D.xbar| / (2 * δ) + 1 ≤ traceSeq D.t₁ k) :
    |D.oddError k m| < δ := by
  have hu : 0 < D.u ^ k := pow_pos (zero_lt_one.trans D.one_lt_u) k
  refine (D.abs_oddError_le_last (by omega : 2 * m + 1 ≤ N - 1)).trans_lt ?_
  have h := D.trace_sub_one_lt hk
  have h' : (2 * D.A : ℝ) ^ (N - 1) * |x - D.xbar| / (2 * δ) < D.u ^ k := by linarith
  rw [div_lt_iff₀ (by positivity)] at h'
  rw [div_div, div_lt_iff₀ (by positivity)]
  linarith

/-- **Terminating choice for any `δ > 0`.** The first trace above an explicit integer threshold
puts every odd observation below `N` on one side of zero within `δ`. -/
theorem all_odd_errors_lt (N : ℕ) {δ : ℝ} (hδ : 0 < δ) :
    ∀ m, 2 * m + 1 < N → |D.oddError (traceIndex D.t₁ D.three_le_t₁
      (⌈(2 * D.A : ℝ) ^ (N - 1) * |x - D.xbar| / (2 * δ)⌉₊ + 1)) m| < δ := by
  intro m hm
  obtain ⟨hk, hB⟩ := traceIndex_spec D.three_le_t₁
    (⌈(2 * D.A : ℝ) ^ (N - 1) * |x - D.xbar| / (2 * δ)⌉₊ + 1)
  refine D.abs_oddError_lt_of_threshold hδ hk hm (le_trans ?_ (Int.cast_le.mpr hB))
  push_cast
  linarith [Nat.le_ceil ((2 * D.A : ℝ) ^ (N - 1) * |x - D.xbar| / (2 * δ))]

/-- The same choice stated for the samples. There are exactly `⌊N / 2⌋` odd exponents below `N`
(`mem_oddIndices_half`, `card_oddIndices`), and the sign of `x - x̄` decides the side. -/
theorem odd_samples_one_sided (N : ℕ) {δ : ℝ} (hδ : 0 < δ) (hδ₁ : δ ≤ 1) :
    ∃ k : ℕ, 1 ≤ k ∧
      (D.xbar ≤ x → ∀ i ∈ oddIndices (N / 2), shift (D.base k) x i ∈ Set.Ico 0 δ) ∧
      (x < D.xbar → ∀ i ∈ oddIndices (N / 2), shift (D.base k) x i ∈ Set.Ioo (1 - δ) 1) := by
  refine ⟨traceIndex D.t₁ D.three_le_t₁
    (⌈(2 * D.A : ℝ) ^ (N - 1) * |x - D.xbar| / (2 * δ)⌉₊ + 1),
    (traceIndex_spec D.three_le_t₁ _).1, fun hx i hi => ?_, fun hx i hi => ?_⟩ <;>
    obtain ⟨m, hm, rfl⟩ := mem_image.mp hi <;>
    have he := D.all_odd_errors_lt N hδ m (by have := mem_range.mp hm; omega)
  · exact ⟨Int.fract_nonneg _, D.shift_odd_right hx hδ₁ he⟩
  · exact ⟨D.shift_odd_left hx hδ₁ he, Int.fract_lt_one _⟩

/-! ## 6. All large horizons -/

/-- The threshold for guard `1 / (4 N)`, given any natural number `g ≥ |x - x̄|`. -/
def threshold (g N : ℕ) : ℕ := 2 * N * (2 * D.A) ^ (N - 1) * g + 1

/-- The index chosen at horizon `N`. -/
def horizonIndex (g N : ℕ) : ℕ := traceIndex D.t₁ D.three_le_t₁ (D.threshold g N)

theorem horizon_error {g N m : ℕ} (hg : |x - D.xbar| ≤ g) (hm : 2 * m + 1 < N) :
    |D.oddError (D.horizonIndex g N) m| < 1 / (4 * N) := by
  have hN : (0 : ℝ) < N := by exact_mod_cast (show 0 < N by omega)
  obtain ⟨hk, hB⟩ := traceIndex_spec D.three_le_t₁ (D.threshold g N)
  refine D.abs_oddError_lt_of_threshold (by positivity) hk hm (le_trans ?_ (Int.cast_le.mpr hB))
  rw [threshold]
  push_cast
  rw [show (2 * D.A : ℝ) ^ (N - 1) * |x - D.xbar| / (2 * (1 / (4 * N))) =
    2 * N * (2 * D.A : ℝ) ^ (N - 1) * |x - D.xbar| by field_simp; ring]
  gcongr

/-- **Quantitative theorem at every horizon.** The base is `A T_k` at the first `k ≥ 1` with
`T_k ≥ 2 N (2A)^(N-1) g + 1`. The last clause bounds its size. -/
theorem horizon_discrepancy {g N : ℕ} (hg : |x - D.xbar| ≤ g) (hN : 1 ≤ N) :
    1 ≤ D.horizonIndex g N ∧ 2 ≤ D.base (D.horizonIndex g N) ∧
    ((N / 2 : ℕ) : ℝ) / N - 1 / (4 * N) ≤ starDiscrepancy (D.base (D.horizonIndex g N)) x N ∧
    ((N / 2 : ℕ) : ℝ) / N - 1 / (4 * N) ≤ radixDiscrepancy (D.base (D.horizonIndex g N)) x N ∧
    (D.base (D.horizonIndex g N) : ℤ) ≤ D.A * (D.t₁ * D.threshold g N) := by
  have hN' : (1 : ℝ) ≤ N := by exact_mod_cast hN
  have hk := (traceIndex_spec D.three_le_t₁ (D.threshold g N)).1
  obtain ⟨hs, hr⟩ := D.discrepancy_ge_of_errors (k := D.horizonIndex g N) (n := N / 2) hN
    (by omega) (by positivity : (0 : ℝ) ≤ 1 / (4 * N))
    (by rw [div_le_one (by positivity)]; linarith)
    (fun m hm => D.horizon_error hg (by omega))
  refine ⟨hk, D.two_le_base hk, hs, hr, ?_⟩
  rw [base, traceBase, Nat.cast_mul, Int.toNat_of_nonneg
    (by have := (traceSeq_growth D.three_le_t₁ (D.horizonIndex g N)).1; omega)]
  exact mul_le_mul_of_nonneg_left
    (traceSeq_traceIndex_le D.three_le_t₁ (by unfold threshold; omega)) (Nat.cast_nonneg _)

/-- Parity of `N` and the unrestricted observation at exponent zero cost at most `1 / (2 N)`. -/
theorem half_count_ge {N : ℕ} (hN : 1 ≤ N) :
    (1 : ℝ) / 2 - 1 / (2 * N) ≤ ((N / 2 : ℕ) : ℝ) / N := by
  have hN' : (0 : ℝ) < N := by exact_mod_cast hN
  have h : (N : ℝ) ≤ 2 * ((N / 2 : ℕ) : ℝ) + 1 := by
    exact_mod_cast (show N ≤ 2 * (N / 2) + 1 by omega)
  rw [le_div_iff₀ hN']
  field_simp
  linarith

theorem horizon_gt {g N : ℕ} {ε : ℝ} (hg : |x - D.xbar| ≤ g) (hN : 1 ≤ N)
    (hε : 3 / (4 * (N : ℝ)) < 1 / 2 - ε) :
    ε < starDiscrepancy (D.base (D.horizonIndex g N)) x N ∧
    ε < radixDiscrepancy (D.base (D.horizonIndex g N)) x N := by
  obtain ⟨_, _, hs, hr, _⟩ := D.horizon_discrepancy hg hN
  have hh := half_count_ge hN
  have hN' : (0 : ℝ) < N := by exact_mod_cast hN
  have he : (1 : ℝ) / (2 * N) + 1 / (4 * N) = 3 / (4 * N) := by field_simp; norm_num
  exact ⟨by linarith, by linarith⟩

/-- **Affirmative theorem from unit data.** For each fixed `ε < 1 / 2`, every sufficiently large
horizon has an explicit trace base with both discrepancies above `ε`. -/
theorem eventually_discrepancy_gt {ε : ℝ} (_h₀ : 0 < ε) (hε : ε < 1 / 2) :
    ∃ N₀ : ℕ, ∀ N ≥ N₀, ∃ k : ℕ, 1 ≤ k ∧ k = D.horizonIndex ⌈|x - D.xbar|⌉₊ N ∧
      2 ≤ D.A * (traceSeq D.t₁ k).toNat ∧
      ε < starDiscrepancy (D.A * (traceSeq D.t₁ k).toNat) x N ∧
      ε < radixDiscrepancy (D.A * (traceSeq D.t₁ k).toNat) x N := by
  obtain ⟨N₀, hN₀⟩ := exists_nat_gt (3 / (4 * (1 / 2 - ε)))
  refine ⟨N₀ + 1, fun N hN => ⟨_, ?_, rfl, ?_⟩⟩
  · exact (traceIndex_spec D.three_le_t₁ _).1
  have hd : 0 < 1 / 2 - ε := by linarith
  have hNN : (N₀ : ℝ) < N := by exact_mod_cast hN
  have hN' : (0 : ℝ) < N := (Nat.cast_nonneg _).trans_lt hNN
  refine ⟨D.two_le_base (traceIndex_spec D.three_le_t₁ _).1,
    D.horizon_gt (Nat.le_ceil _) (by omega) ?_⟩
  have h := hN₀.trans hNN
  rw [div_lt_iff₀ (by positivity)] at h ⊢
  linarith

end QuadraticUnitData

/-! ## 7. Every real quadratic irrational -/

/-- **Existence of unit data.** A root of `A x² + B x + C` that is irrational has unit data with
the same multiplier `A`. The unit comes from the Pell equation for the discriminant. -/
theorem exists_unitData_of_quadratic {x : ℝ} {A : ℕ} {B C : ℤ} (hA : 1 ≤ A) (hx : Irrational x)
    (h : (A : ℝ) * x ^ 2 + B * x + C = 0) :
    ∃ D : QuadraticUnitData x, D.A = A ∧ D.xbar = -B / A - x ∧ D.xbar ≠ x := by
  have hA' : (0 : ℝ) < A := by exact_mod_cast hA
  let d : ℤ := B ^ 2 - 4 * A * C
  have hd : (d : ℝ) = (2 * A * x + B) ^ 2 := by
    simp only [d]; push_cast
    linear_combination (-4 * (A : ℝ)) * h
  have hw : ∀ z : ℤ, 2 * (A : ℝ) * x + B ≠ z := by
    intro z hz
    refine hx ⟨((z - B : ℤ) : ℚ) / ((2 * A : ℕ) : ℚ), ?_⟩
    push_cast
    rw [div_eq_iff (by positivity)]
    linarith
  have hd₀ : 0 < d := by
    have : (0 : ℝ) < d := by
      rw [hd]
      exact lt_of_le_of_ne (sq_nonneg _) (pow_ne_zero 2 (by simpa using hw 0)).symm
    exact_mod_cast this
  have hsq : ¬ IsSquare d := by
    rintro ⟨z, hz⟩
    have hz' : (2 * (A : ℝ) * x + B) ^ 2 = (z : ℝ) ^ 2 := by
      rw [← hd, hz]; push_cast; ring
    rcases sq_eq_sq_iff_eq_or_eq_neg.mp hz' with h' | h'
    · exact hw z h'
    · exact hw (-z) (by push_cast; exact h')
  obtain ⟨a, b, hab, hb⟩ := Pell.exists_of_not_isSquare hd₀ hsq
  have hr : (Real.sqrt d) ^ 2 = d := Real.sq_sqrt (by exact_mod_cast hd₀.le)
  have hr₀ : 0 < Real.sqrt d := Real.sqrt_pos.mpr (by exact_mod_cast hd₀)
  have hab' : (|a| : ℤ) ^ 2 - d * |b| ^ 2 = 1 := by rw [sq_abs, sq_abs]; exact hab
  have hb₁ : 1 ≤ |b| := Int.one_le_abs hb
  have ha₁ : 2 ≤ |a| := by
    by_contra hc
    have : |a| ≤ 1 := by omega
    nlinarith [abs_nonneg a]
  have habR : ((|a| : ℤ) : ℝ) ^ 2 - d * ((|b| : ℤ) : ℝ) ^ 2 = 1 := by exact_mod_cast hab'
  have ha₂ : (2 : ℝ) ≤ ((|a| : ℤ) : ℝ) := by exact_mod_cast ha₁
  have hb₂ : (1 : ℝ) ≤ ((|b| : ℤ) : ℝ) := by exact_mod_cast hb₁
  let u : ℝ := ((|a| : ℤ) : ℝ) + ((|b| : ℤ) : ℝ) * Real.sqrt d
  have hu : 1 < u := by
    have : 0 < ((|b| : ℤ) : ℝ) * Real.sqrt d := by positivity
    simp only [u]; linarith
  have hui : u⁻¹ = ((|a| : ℤ) : ℝ) - ((|b| : ℤ) : ℝ) * Real.sqrt d := by
    refine inv_eq_of_mul_eq_one_right ?_
    simp only [u]
    linear_combination habR - ((|b| : ℤ) : ℝ) ^ 2 * hr
  have hbar : (A : ℝ) * (x + (-B / A - x)) = -B := by field_simp; ring
  have hdiff : (A : ℝ) * (x - (-B / A - x)) = 2 * A * x + B := by field_simp; ring
  have hne : -(B : ℝ) / A - x ≠ x := by
    intro he
    rw [he, sub_self, mul_zero] at hdiff
    exact hw 0 (by simpa using hdiff.symm)
  have build : ∀ s₁ : ℤ, (s₁ : ℝ) = (A : ℝ) * (x * u + (-B / A - x) * u⁻¹) →
      ∃ D : QuadraticUnitData x, D.A = A ∧ D.xbar = -B / A - x ∧ D.xbar ≠ x := fun s₁ hs₁ =>
    ⟨QuadraticUnitData.ofInitial A hA (-B / A - x) u hu (2 * |a|) (by omega)
      (by rw [hui]; push_cast; simp only [u]; push_cast; ring) (-B) s₁
      (by rw [hbar]; push_cast; ring) hs₁, rfl, rfl, hne⟩
  have hexp : (A : ℝ) * (x * u + (-B / A - x) * u⁻¹) =
      -B * ((|a| : ℤ) : ℝ) + ((|b| : ℤ) : ℝ) * ((2 * A * x + B) * Real.sqrt d) := by
    rw [hui]
    simp only [u]
    linear_combination ((|a| : ℤ) : ℝ) * hbar + ((|b| : ℤ) : ℝ) * Real.sqrt d * hdiff
  rcases sq_eq_sq_iff_eq_or_eq_neg.mp (hd.symm.trans hr.symm) with h' | h'
  · refine build (-B * |a| + |b| * d) ?_
    rw [hexp, h']
    simp only [Int.cast_add, Int.cast_mul, Int.cast_neg]
    linear_combination (-((|b| : ℤ) : ℝ)) * hr
  · refine build (-B * |a| - |b| * d) ?_
    rw [hexp, h']
    simp only [Int.cast_sub, Int.cast_mul, Int.cast_neg]
    linear_combination ((|b| : ℤ) : ℝ) * hr

/-- **Unconditional field-general theorem.** Every irrational root of an integer quadratic with
leading coefficient `A ≥ 1` has one integer `t₁ ≥ 3` such that, for each fixed `0 < ε < 1 / 2` and
all sufficiently large `N`, some base `A T_k` has both discrepancies above `ε`. -/
theorem quadratic_irrational_discrepancy {x : ℝ} {A : ℕ} {B C : ℤ} (hA : 1 ≤ A)
    (hx : Irrational x) (h : (A : ℝ) * x ^ 2 + B * x + C = 0) :
    ∃ t₁ : ℤ, 3 ≤ t₁ ∧ ∀ ε : ℝ, 0 < ε → ε < 1 / 2 → ∃ N₀ : ℕ, ∀ N ≥ N₀, ∃ k : ℕ, 1 ≤ k ∧
      2 ≤ A * (traceSeq t₁ k).toNat ∧
      ε < starDiscrepancy (A * (traceSeq t₁ k).toNat) x N ∧
      ε < radixDiscrepancy (A * (traceSeq t₁ k).toNat) x N := by
  obtain ⟨D, rfl, _, _⟩ := exists_unitData_of_quadratic hA hx h
  refine ⟨D.t₁, D.three_le_t₁, fun ε h₀ hε => ?_⟩
  obtain ⟨N₀, hN⟩ := D.eventually_discrepancy_gt h₀ hε
  refine ⟨N₀, fun N hle => ?_⟩
  obtain ⟨k, hk, _, hrest⟩ := hN N hle
  exact ⟨k, hk, hrest⟩

/-! ## 8. Explicit data for `√2`, `φ` and the controls -/

private lemma sqrt_two_sq : Real.sqrt 2 * Real.sqrt 2 = 2 := Real.mul_self_sqrt (by norm_num)

private lemma sqrt_five_sq : Real.sqrt 5 * Real.sqrt 5 = 5 := Real.mul_self_sqrt (by norm_num)

private lemma sqrt_two_bounds : 1.4 < Real.sqrt 2 ∧ Real.sqrt 2 < 1.5 :=
  ⟨Real.lt_sqrt_of_sq_lt (by norm_num), (Real.sqrt_lt' (by norm_num)).mpr (by norm_num)⟩

private lemma sqrt_five_bounds : 2.2 < Real.sqrt 5 ∧ Real.sqrt 5 < 2.25 :=
  ⟨Real.lt_sqrt_of_sq_lt (by norm_num), (Real.sqrt_lt' (by norm_num)).mpr (by norm_num)⟩

theorem silver_unit_inv : (3 + 2 * Real.sqrt 2)⁻¹ = 3 - 2 * Real.sqrt 2 :=
  inv_eq_of_mul_eq_one_right (by linear_combination (-4) * sqrt_two_sq)

theorem golden_unit_inv : ((3 + Real.sqrt 5) / 2)⁻¹ = (3 - Real.sqrt 5) / 2 :=
  inv_eq_of_mul_eq_one_right (by linear_combination (-1 / 4) * sqrt_five_sq)

/-- The golden ratio, written out. -/
noncomputable def phi : ℝ := (1 + Real.sqrt 5) / 2

theorem phi_sq_eq_unit : phi ^ 2 = (3 + Real.sqrt 5) / 2 := by
  unfold phi
  linear_combination (1 / 4) * sqrt_five_sq

/-- `√2` with unit `3 + 2√2`. The initial traces are `0` and `8`. -/
noncomputable def sqrtTwoData : QuadraticUnitData (Real.sqrt 2) :=
  .ofInitial 1 le_rfl (-Real.sqrt 2) (3 + 2 * Real.sqrt 2)
    (by linarith [sqrt_two_bounds.1]) 6 (by norm_num)
    (by rw [silver_unit_inv]; push_cast; ring) 0 8 (by push_cast; ring)
    (by rw [silver_unit_inv]; push_cast; linear_combination (-4) * sqrt_two_sq)

/-- `φ` with unit `φ²`. The initial traces are `1` and `4`. -/
noncomputable def phiData : QuadraticUnitData phi :=
  .ofInitial 1 le_rfl ((1 - Real.sqrt 5) / 2) ((3 + Real.sqrt 5) / 2)
    (by linarith [sqrt_five_bounds.1]) 3 (by norm_num)
    (by rw [golden_unit_inv]; push_cast; ring) 1 4 (by unfold phi; push_cast; ring)
    (by rw [golden_unit_inv]; unfold phi; push_cast; linear_combination (-1 / 2) * sqrt_five_sq)

/-- The negative root. Its odd errors are negative. -/
noncomputable def negSqrtTwoData : QuadraticUnitData (-Real.sqrt 2) :=
  .ofInitial 1 le_rfl (Real.sqrt 2) (3 + 2 * Real.sqrt 2)
    (by linarith [sqrt_two_bounds.1]) 6 (by norm_num)
    (by rw [silver_unit_inv]; push_cast; ring) 0 (-8) (by push_cast; ring)
    (by rw [silver_unit_inv]; push_cast; linear_combination 4 * sqrt_two_sq)

/-- The root `√2 / 2` of `2 x² - 1`, with multiplier two. -/
noncomputable def halfSqrtTwoData : QuadraticUnitData (Real.sqrt 2 / 2) :=
  .ofInitial 2 (by norm_num) (-(Real.sqrt 2 / 2)) (3 + 2 * Real.sqrt 2)
    (by linarith [sqrt_two_bounds.1]) 6 (by norm_num)
    (by rw [silver_unit_inv]; push_cast; ring) 0 8 (by push_cast; ring)
    (by rw [silver_unit_inv]; push_cast; linear_combination (-4) * sqrt_two_sq)

/-- The point `φ / 2`, with multiplier two. -/
noncomputable def halfPhiData : QuadraticUnitData (phi / 2) :=
  .ofInitial 2 (by norm_num) ((1 - Real.sqrt 5) / 2 / 2) ((3 + Real.sqrt 5) / 2)
    (by linarith [sqrt_five_bounds.1]) 3 (by norm_num)
    (by rw [golden_unit_inv]; push_cast; ring) 1 4 (by unfold phi; push_cast; ring)
    (by rw [golden_unit_inv]; unfold phi; push_cast; linear_combination (-1 / 2) * sqrt_five_sq)

private lemma sqrtTwo_gap : |Real.sqrt 2 - sqrtTwoData.xbar| = 2 * Real.sqrt 2 := by
  change |Real.sqrt 2 - -Real.sqrt 2| = _
  rw [abs_of_nonneg (by linarith [sqrt_two_bounds.1])]
  ring

private lemma phi_gap : |phi - phiData.xbar| = Real.sqrt 5 := by
  change |(1 + Real.sqrt 5) / 2 - (1 - Real.sqrt 5) / 2| = _
  rw [abs_of_nonneg (by linarith [sqrt_five_bounds.1])]
  ring

/-- **Unconditional theorem for `√2`.** At every horizon the base is an explicit integer found by
a terminating integer search. No digit of `√2` is read. -/
theorem sqrt_two_horizon {N : ℕ} (hN : 1 ≤ N) :
    let k := traceIndex 6 (by norm_num) (2 * N * 2 ^ (N - 1) * 3 + 1)
    let b := (traceSeq 6 k).toNat
    1 ≤ k ∧ 2 ≤ b ∧
    ((N / 2 : ℕ) : ℝ) / N - 1 / (4 * N) ≤ starDiscrepancy b (Real.sqrt 2) N ∧
    ((N / 2 : ℕ) : ℝ) / N - 1 / (4 * N) ≤ radixDiscrepancy b (Real.sqrt 2) N ∧
    b ≤ 6 * (2 * N * 2 ^ (N - 1) * 3 + 1) := by
  obtain ⟨h₁, h₂, h₃, h₄, h₅⟩ := sqrtTwoData.horizon_discrepancy (g := 3) (N := N)
    (by rw [sqrtTwo_gap]; push_cast; linarith [sqrt_two_bounds.2]) hN
  have e : ∀ k, sqrtTwoData.base k = (traceSeq 6 k).toNat := fun k => one_mul _
  rw [e] at h₂ h₃ h₄ h₅
  refine ⟨h₁, h₂, h₃, h₄, ?_⟩
  have h₆ : (((traceSeq 6 (sqrtTwoData.horizonIndex 3 N)).toNat : ℕ) : ℤ) ≤
      ((1 : ℕ) : ℤ) * (6 * ((2 * N * (2 * 1) ^ (N - 1) * 3 + 1 : ℕ) : ℤ)) := h₅
  rw [mul_one, Nat.cast_one, one_mul] at h₆
  exact_mod_cast h₆

/-- **Unconditional theorem for `φ`.** -/
theorem phi_horizon {N : ℕ} (hN : 1 ≤ N) :
    let k := traceIndex 3 (by norm_num) (2 * N * 2 ^ (N - 1) * 3 + 1)
    let b := (traceSeq 3 k).toNat
    1 ≤ k ∧ 2 ≤ b ∧
    ((N / 2 : ℕ) : ℝ) / N - 1 / (4 * N) ≤ starDiscrepancy b phi N ∧
    ((N / 2 : ℕ) : ℝ) / N - 1 / (4 * N) ≤ radixDiscrepancy b phi N ∧
    b ≤ 3 * (2 * N * 2 ^ (N - 1) * 3 + 1) := by
  obtain ⟨h₁, h₂, h₃, h₄, h₅⟩ := phiData.horizon_discrepancy (g := 3) (N := N)
    (by rw [phi_gap]; push_cast; linarith [sqrt_five_bounds.2]) hN
  have e : ∀ k, phiData.base k = (traceSeq 3 k).toNat := fun k => one_mul _
  rw [e] at h₂ h₃ h₄ h₅
  refine ⟨h₁, h₂, h₃, h₄, ?_⟩
  have h₆ : (((traceSeq 3 (phiData.horizonIndex 3 N)).toNat : ℕ) : ℤ) ≤
      ((1 : ℕ) : ℤ) * (3 * ((2 * N * (2 * 1) ^ (N - 1) * 3 + 1 : ℕ) : ℤ)) := h₅
  rw [mul_one, Nat.cast_one, one_mul] at h₆
  exact_mod_cast h₆

theorem sqrt_two_eventually {ε : ℝ} (h₀ : 0 < ε) (hε : ε < 1 / 2) :
    ∃ N₀ : ℕ, ∀ N ≥ N₀, ∃ k : ℕ, 1 ≤ k ∧ 2 ≤ (traceSeq 6 k).toNat ∧
      ε < starDiscrepancy (traceSeq 6 k).toNat (Real.sqrt 2) N ∧
      ε < radixDiscrepancy (traceSeq 6 k).toNat (Real.sqrt 2) N := by
  obtain ⟨N₀, h⟩ := sqrtTwoData.eventually_discrepancy_gt h₀ hε
  refine ⟨N₀, fun N hN => ?_⟩
  obtain ⟨k, hk, _, hr⟩ := h N hN
  have e : sqrtTwoData.A * (traceSeq sqrtTwoData.t₁ k).toNat = (traceSeq 6 k).toNat := one_mul _
  rw [e] at hr
  exact ⟨k, hk, hr⟩

theorem phi_eventually {ε : ℝ} (h₀ : 0 < ε) (hε : ε < 1 / 2) :
    ∃ N₀ : ℕ, ∀ N ≥ N₀, ∃ k : ℕ, 1 ≤ k ∧ 2 ≤ (traceSeq 3 k).toNat ∧
      ε < starDiscrepancy (traceSeq 3 k).toNat phi N ∧
      ε < radixDiscrepancy (traceSeq 3 k).toNat phi N := by
  obtain ⟨N₀, h⟩ := phiData.eventually_discrepancy_gt h₀ hε
  refine ⟨N₀, fun N hN => ?_⟩
  obtain ⟨k, hk, _, hr⟩ := h N hN
  have e : phiData.A * (traceSeq phiData.t₁ k).toNat = (traceSeq 3 k).toNat := one_mul _
  rw [e] at hr
  exact ⟨k, hk, hr⟩

/-! ## 9. Controls -/

/-- For `-√2` the odd samples lie in `(1 - δ, 1)`, so the discrepancy comes from a deficit. -/
theorem neg_sqrt_two_control {k m : ℕ} {δ : ℝ} (hδ : δ ≤ 1)
    (h : |negSqrtTwoData.oddError k m| < δ) :
    negSqrtTwoData.oddError k m < 0 ∧
      1 - δ < shift (traceSeq 6 k).toNat (-Real.sqrt 2) (2 * m + 1) := by
  have hx : -Real.sqrt 2 < negSqrtTwoData.xbar := by
    change -Real.sqrt 2 < Real.sqrt 2
    linarith [sqrt_two_bounds.1]
  have e : negSqrtTwoData.base k = (traceSeq 6 k).toNat := one_mul _
  constructor
  · have := negSqrtTwoData.sign_oddError k m
    rwa [sign_neg (sub_neg.mpr hx), sign_eq_neg_one_iff] at this
  · rw [← e]
    exact negSqrtTwoData.shift_odd_left hx hδ h

theorem neg_sqrt_two_eventually {ε : ℝ} (h₀ : 0 < ε) (hε : ε < 1 / 2) :
    ∃ N₀ : ℕ, ∀ N ≥ N₀, ∃ k : ℕ, 1 ≤ k ∧
      ε < starDiscrepancy (1 * (traceSeq 6 k).toNat) (-Real.sqrt 2) N ∧
      ε < radixDiscrepancy (1 * (traceSeq 6 k).toNat) (-Real.sqrt 2) N := by
  obtain ⟨N₀, h⟩ := negSqrtTwoData.eventually_discrepancy_gt h₀ hε
  refine ⟨N₀, fun N hN => ?_⟩
  obtain ⟨k, hk, _, _, hr⟩ := h N hN
  exact ⟨k, hk, hr⟩

theorem half_sqrt_two_eventually {ε : ℝ} (h₀ : 0 < ε) (hε : ε < 1 / 2) :
    ∃ N₀ : ℕ, ∀ N ≥ N₀, ∃ k : ℕ, 1 ≤ k ∧
      ε < starDiscrepancy (2 * (traceSeq 6 k).toNat) (Real.sqrt 2 / 2) N ∧
      ε < radixDiscrepancy (2 * (traceSeq 6 k).toNat) (Real.sqrt 2 / 2) N := by
  obtain ⟨N₀, h⟩ := halfSqrtTwoData.eventually_discrepancy_gt h₀ hε
  refine ⟨N₀, fun N hN => ?_⟩
  obtain ⟨k, hk, _, _, hr⟩ := h N hN
  exact ⟨k, hk, hr⟩

/-- The multiplier cannot be dropped at `φ / 2`: its trace is one half. -/
theorem half_phi_needs_multiplier :
    ¬ ∃ z : ℤ, (z : ℝ) = ((1 : ℕ) : ℝ) * (phi / 2 + (1 - Real.sqrt 5) / 2 / 2) := by
  rintro ⟨z, hz⟩
  have h : (2 * z : ℝ) = 1 := by rw [hz]; unfold phi; push_cast; ring
  have h' : 2 * z = 1 := by exact_mod_cast h
  omega

/-- The missing central term. At exponent two a multiple of `x` remains after pairing. -/
theorem square_central_term {x : ℝ} (D : QuadraticUnitData x) (k : ℕ) :
    (D.base k : ℝ) ^ 2 * x = ((D.A * D.trAx (k * 2) : ℤ) : ℝ) + 2 * (D.A : ℝ) ^ 2 * x +
      (D.A : ℝ) ^ 2 * (x - D.xbar) * D.u⁻¹ ^ (k * 2) := by
  have huv : D.u ^ k * D.u⁻¹ ^ k = 1 := by
    rw [← mul_pow, mul_inv_cancel₀ (zero_lt_one.trans D.one_lt_u).ne', one_pow]
  rw [D.base_cast]
  push_cast
  rw [D.trAx_eq, pow_mul, pow_mul]
  linear_combination 2 * (D.A : ℝ) ^ 2 * x * huv

/-- Changing the norm to `-1` breaks the common sign. The conjugate weights at exponents one and
three are `W` and `W³ - 3W`, which have opposite signs for `-1 < W < 0`. -/
theorem norm_neg_one_sign_split {U W : ℝ} (h : U * W = -1) (h₀ : W < 0) (h₁ : -1 < W) :
    (U + W) ^ 3 = (U ^ 3 - 3 * U) + (W ^ 3 - 3 * W) ∧ W < 0 ∧ 0 < W ^ 3 - 3 * W := by
  refine ⟨by linear_combination 3 * (U + W) * h, h₀, ?_⟩
  nlinarith [mul_pos (neg_pos.mpr h₀) (by nlinarith : 0 < 3 - W ^ 2)]

/-! ## 10. The separate height-capped surrogate theorem for monic data -/

/-- The largest index at most `N` whose trace is at most `2 ^ N`. -/
def cappedIndex (t₁ : ℤ) (N : ℕ) : ℕ :=
  Nat.findGreatest (fun k => traceSeq t₁ k ≤ 2 ^ N) N

/-- `cappedIndex` selects the largest trace in the full sequence that is at most `2 ^ N`. -/
theorem cappedIndex_spec {t₁ : ℤ} (ht : 3 ≤ t₁) {N : ℕ} (hN : t₁ ≤ 2 ^ N) :
    1 ≤ cappedIndex t₁ N ∧ cappedIndex t₁ N ≤ N ∧ traceSeq t₁ (cappedIndex t₁ N) ≤ 2 ^ N ∧
      2 ^ N < traceSeq t₁ (cappedIndex t₁ N + 1) := by
  have h₁ : 1 ≤ N := by
    by_contra h
    obtain rfl : N = 0 := by omega
    norm_num at hN
    omega
  refine ⟨Nat.le_findGreatest h₁ hN, Nat.findGreatest_le N,
    Nat.findGreatest_spec (P := fun k => traceSeq t₁ k ≤ 2 ^ N) h₁ hN, ?_⟩
  by_cases h : cappedIndex t₁ N + 1 ≤ N
  · exact not_le.mp (Nat.findGreatest_is_greatest (P := fun k => traceSeq t₁ k ≤ 2 ^ N)
      (Nat.lt_succ_self _) h)
  · exact (pow_le_pow_right₀ (by norm_num) (by omega)).trans_lt (two_pow_lt_traceSeq ht _)

/-- A true value above `7 / 16` passes the surrogate test for every sufficiently accurate input. -/
theorem acceptsTwoGap_of_gt {N b : ℕ} {x : ℝ} (hb : 2 ≤ b) (hc : b ≤ 2 ^ N)
    (h : 7 / 16 < radixDiscrepancy b x N) {xHat : ℝ}
    (hx : |x - xHat| ≤ (1 / 2 : ℝ) ^ twoGapPrecision N) : AcceptsTwoGap N b xHat := by
  refine ⟨hb, hc, ?_⟩
  linarith [(abs_le.mp (twoGap_perturbation_and_separation hc hx).1).2]

/-- The surrogate decision does not certify a true value above one half. At `x = 1 / 5`, base two
and `N = 4` it accepts, and the true discrepancy is below one half. -/
theorem surrogate_accepts_below_half :
    AcceptsTwoGap 4 2 (1 / 5) ∧ radixDiscrepancy 2 (1 / 5) 4 < 1 / 2 := by
  have s₀ : shift 2 (1 / 5) 0 = 1 / 5 := by
    unfold shift; rw [Int.fract_eq_iff]; exact ⟨by norm_num, by norm_num, 0, by norm_num⟩
  have s₁ : shift 2 (1 / 5) 1 = 2 / 5 := by
    unfold shift; rw [Int.fract_eq_iff]; exact ⟨by norm_num, by norm_num, 0, by norm_num⟩
  have s₂ : shift 2 (1 / 5) 2 = 4 / 5 := by
    unfold shift; rw [Int.fract_eq_iff]; exact ⟨by norm_num, by norm_num, 0, by norm_num⟩
  have s₃ : shift 2 (1 / 5) 3 = 3 / 5 := by
    unfold shift; rw [Int.fract_eq_iff]; exact ⟨by norm_num, by norm_num, 1, by norm_num⟩
  have hf : ∀ a c : ℝ, frequency (shift 2 (1 / 5)) a c 4 =
      ((if a ≤ 1 / 5 ∧ 1 / 5 < c then 1 else 0) + (if a ≤ 2 / 5 ∧ 2 / 5 < c then 1 else 0) +
        (if a ≤ 4 / 5 ∧ 4 / 5 < c then 1 else 0) +
        (if a ≤ 3 / 5 ∧ 3 / 5 < c then 1 else 0)) / 4 := by
    intro a c
    unfold frequency
    rw [card_filter]
    simp only [sum_range_succ, sum_range_zero, s₀, s₁, s₂, s₃]
    push_cast
    ring
  constructor
  · refine ⟨le_rfl, by norm_num, ?_⟩
    have h := (le_abs_self _).trans (interval_le_radixDiscrepancy 2 (1 / 5) 4
      (a := 1 / 5) (c := 81 / 100) (by norm_num) (by norm_num) (by norm_num))
    rw [hf] at h
    norm_num at h ⊢
    linarith
  · have hs : starDiscrepancy 2 (1 / 5) 4 ≤ 1 / 5 := by
      refine starDiscrepancy_le_of_forall fun c hc hc' => ?_
      rw [hf, abs_le]
      simp only [show (0 : ℝ) ≤ 1 / 5 by norm_num, show (0 : ℝ) ≤ 2 / 5 by norm_num,
        show (0 : ℝ) ≤ 4 / 5 by norm_num, show (0 : ℝ) ≤ 3 / 5 by norm_num, true_and]
      split_ifs <;> constructor <;> linarith
    linarith [radixDiscrepancy_le_two_mul_starDiscrepancy 2 (1 / 5) 4]

namespace QuadraticUnitData

variable {x : ℝ} (D : QuadraticUnitData x)

/-- **Height-capped theorem for monic data.** Let `|x - x̄| u < 2 ^ r / 8` and `N > 16 (r + 1)`.
The largest trace at most `2 ^ N` has both true discrepancies above `7 / 16`. The Phase 97 test
therefore accepts it for every input of the prescribed precision. -/
theorem capped_surrogate (hA : D.A = 1) {r N : ℕ} (hr : |x - D.xbar| * D.u < 2 ^ r / 8)
    (hN : 16 * (r + 1) < N) (ht : D.t₁ ≤ 2 ^ N) :
    2 ≤ D.base (cappedIndex D.t₁ N) ∧ D.base (cappedIndex D.t₁ N) ≤ 2 ^ N ∧
    7 / 16 < starDiscrepancy (D.base (cappedIndex D.t₁ N)) x N ∧
    7 / 16 < radixDiscrepancy (D.base (cappedIndex D.t₁ N)) x N ∧
    ∀ xHat : ℝ, |x - xHat| ≤ (1 / 2 : ℝ) ^ twoGapPrecision N →
      AcceptsTwoGap N (D.base (cappedIndex D.t₁ N)) xHat := by
  obtain ⟨hk, _, hle, hlt⟩ := cappedIndex_spec D.three_le_t₁ ht
  set k := cappedIndex D.t₁ N
  have hu : 0 < D.u := zero_lt_one.trans D.one_lt_u
  have hcap : D.base k ≤ 2 ^ N := by
    rw [base_eq, hA, one_mul]
    exact Int.toNat_le.mpr (by push_cast; exact hle)
  have hpow : (2 : ℝ) ^ N < D.u ^ k * D.u := by
    have h := D.trace_sub_one_lt (k := k + 1) (by omega)
    have h' : (2 : ℝ) ^ N + 1 ≤ traceSeq D.t₁ (k + 1) := by exact_mod_cast hlt
    rw [pow_succ] at h
    linarith
  have herr : ∀ m < (N - r) / 2, |D.oddError k m| < 1 / 32 := by
    intro m hm
    refine (D.abs_oddError_le_last (by omega : 2 * m + 1 ≤ N - r - 1)).trans_lt ?_
    rw [hA, Nat.cast_one, mul_one, div_div, div_lt_iff₀ (by positivity)]
    have e : (2 : ℝ) ^ N = 2 ^ (N - r - 1) * (2 * 2 ^ r) := by
      rw [← pow_succ', ← pow_add]; congr 1; omega
    have hq : (0 : ℝ) < 2 ^ (N - r - 1) := by positivity
    have h₁ : 2 ^ (N - r - 1) * (|x - D.xbar| * D.u) < 2 ^ (N - r - 1) * (2 ^ r / 8) :=
      mul_lt_mul_of_pos_left hr hq
    have h₂ : 2 ^ (N - r - 1) * |x - D.xbar| * D.u < 1 / 32 * (D.u ^ k * 2) * D.u := by
      nlinarith
    exact lt_of_mul_lt_mul_right h₂ hu.le
  obtain ⟨hs, _⟩ := D.discrepancy_ge_of_errors (k := k) (n := (N - r) / 2) (N := N) (by omega)
    (by omega) (by norm_num : (0 : ℝ) ≤ 1 / 32) (by norm_num) herr
  have hN' : (0 : ℝ) < N := by exact_mod_cast (show 0 < N by omega)
  have hcount : (15 : ℝ) / 32 < (((N - r) / 2 : ℕ) : ℝ) / N := by
    rw [lt_div_iff₀ hN']
    have : 15 * N < 32 * ((N - r) / 2) := by omega
    have : (15 : ℝ) * N < 32 * (((N - r) / 2 : ℕ) : ℝ) := by exact_mod_cast this
    linarith
  have hs' : 7 / 16 < starDiscrepancy (D.base k) x N := by linarith
  have hr' := hs'.trans_le (starDiscrepancy_le_radixDiscrepancy (D.base k) x N)
  exact ⟨D.two_le_base hk, hcap, hs', hr',
    fun _ hx => acceptsTwoGap_of_gt (D.two_le_base hk) hcap hr' hx⟩

theorem capped_surrogate_eventually (hA : D.A = 1) :
    ∃ N₀ : ℕ, ∀ N ≥ N₀,
      2 ≤ D.base (cappedIndex D.t₁ N) ∧ D.base (cappedIndex D.t₁ N) ≤ 2 ^ N ∧
      7 / 16 < starDiscrepancy (D.base (cappedIndex D.t₁ N)) x N ∧
      7 / 16 < radixDiscrepancy (D.base (cappedIndex D.t₁ N)) x N ∧
      ∀ xHat : ℝ, |x - xHat| ≤ (1 / 2 : ℝ) ^ twoGapPrecision N →
        AcceptsTwoGap N (D.base (cappedIndex D.t₁ N)) xHat := by
  obtain ⟨r, hr⟩ := pow_unbounded_of_one_lt (8 * (|x - D.xbar| * D.u)) (one_lt_two (α := ℝ))
  refine ⟨16 * (r + 1) + 1 + D.t₁.toNat, fun N hN =>
    D.capped_surrogate hA (r := r) (by linarith) (by omega) ?_⟩
  have h : (N : ℤ) < 2 ^ N := by exact_mod_cast Nat.lt_two_pow_self
  omega

end QuadraticUnitData

theorem sqrt_two_capped {N : ℕ} (hN : 145 ≤ N) :
    let b := (traceSeq 6 (cappedIndex 6 N)).toNat
    2 ≤ b ∧ b ≤ 2 ^ N ∧ 7 / 16 < starDiscrepancy b (Real.sqrt 2) N ∧
      7 / 16 < radixDiscrepancy b (Real.sqrt 2) N ∧
      ∀ xHat : ℝ, |Real.sqrt 2 - xHat| ≤ (1 / 2 : ℝ) ^ twoGapPrecision N →
        AcceptsTwoGap N b xHat := by
  have h := sqrtTwoData.capped_surrogate rfl (r := 8) (N := N) (by
    rw [sqrtTwo_gap]
    change 2 * Real.sqrt 2 * (3 + 2 * Real.sqrt 2) < _
    norm_num
    nlinarith [sqrt_two_bounds.2, sqrt_two_sq]) (by omega)
    ((show (6 : ℤ) ≤ 2 ^ 3 by norm_num).trans (pow_le_pow_right₀ (by norm_num) (by omega)))
  intro b
  have e : b = sqrtTwoData.base (cappedIndex sqrtTwoData.t₁ N) := by
    change _ = 1 * (traceSeq 6 (cappedIndex 6 N)).toNat
    rw [one_mul]
  rw [e]
  exact h

theorem phi_capped {N : ℕ} (hN : 113 ≤ N) :
    let b := (traceSeq 3 (cappedIndex 3 N)).toNat
    2 ≤ b ∧ b ≤ 2 ^ N ∧ 7 / 16 < starDiscrepancy b phi N ∧
      7 / 16 < radixDiscrepancy b phi N ∧
      ∀ xHat : ℝ, |phi - xHat| ≤ (1 / 2 : ℝ) ^ twoGapPrecision N →
        AcceptsTwoGap N b xHat := by
  have h := phiData.capped_surrogate rfl (r := 6) (N := N) (by
    rw [phi_gap]
    change Real.sqrt 5 * ((3 + Real.sqrt 5) / 2) < _
    norm_num
    nlinarith [sqrt_five_bounds.2, sqrt_five_sq]) (by omega)
    ((show (3 : ℤ) ≤ 2 ^ 2 by norm_num).trans (pow_le_pow_right₀ (by norm_num) (by omega)))
  intro b
  have e : b = phiData.base (cappedIndex phiData.t₁ N) := by
    change _ = 1 * (traceSeq 3 (cappedIndex 3 N)).toNat
    rw [one_mul]
  rw [e]
  exact h

/-! ## 11. The horizon `N = 100` -/

theorem traceSeq_six_values : traceSeq 6 39 = 718626877583933638536009393798 ∧
    traceSeq 6 40 = 4188464385881858665384054620674 := by
  constructor <;> decide +kernel

theorem traceSeq_three_values : traceSeq 3 72 = 1242282009792667284144565908482 ∧
    traceSeq 3 73 = 3252336525249732662226888342243 := by
  constructor <;> decide +kernel

private lemma cappedIndex_eq {t₁ : ℤ} (ht : 3 ≤ t₁) {N k : ℕ} (hN : t₁ ≤ 2 ^ N)
    (h₁ : traceSeq t₁ k ≤ 2 ^ N) (h₂ : 2 ^ N < traceSeq t₁ (k + 1)) : cappedIndex t₁ N = k := by
  obtain ⟨_, _, h₃, h₄⟩ := cappedIndex_spec ht hN
  have h₅ := (traceSeq_strictMono ht).lt_iff_lt.mp (h₁.trans_lt h₄)
  have h₆ := (traceSeq_strictMono ht).lt_iff_lt.mp (h₃.trans_lt h₂)
  omega

private lemma hundred_core {x : ℝ} (D : QuadraticUnitData x) (hA : D.A = 1)
    (hgap : |x - D.xbar| ≤ 3) {k : ℕ} (hk : 1 ≤ k)
    (hT : 7 * 10 ^ 29 ≤ traceSeq D.t₁ k) :
    7 / 16 < starDiscrepancy (D.base k) x 100 := by
  have hT' : (7 * 10 ^ 29 : ℝ) ≤ traceSeq D.t₁ k := by exact_mod_cast hT
  have hu := D.trace_sub_one_lt hk
  have hu₀ : 0 < D.u ^ k := pow_pos (zero_lt_one.trans D.one_lt_u) k
  have herr : ∀ m < 47, |D.oddError k m| < 1 / 40 := by
    intro m hm
    refine (D.abs_oddError_le_last (by omega : 2 * m + 1 ≤ 93)).trans_lt ?_
    rw [hA, Nat.cast_one, mul_one, div_div, div_lt_iff₀ (by positivity)]
    norm_num at hT' ⊢
    linarith
  have h := (D.discrepancy_ge_of_errors (k := k) (n := 47) (N := 100) (by norm_num) (by norm_num)
    (by norm_num : (0 : ℝ) ≤ 1 / 40) (by norm_num) herr).1
  norm_num at h
  linarith

/-- **`√2` at `N = 100`.** The selected index is `39`, and the test accepts every input of the
prescribed precision. The proved true bound is `7 / 16`, below one half. -/
theorem sqrt_two_hundred :
    cappedIndex 6 100 = 39 ∧
    (718626877583933638536009393798 : ℕ) ≤ 2 ^ 100 ∧
    2 ^ 100 < (4188464385881858665384054620674 : ℕ) ∧
    7 / 16 < starDiscrepancy 718626877583933638536009393798 (Real.sqrt 2) 100 ∧
    7 / 16 < radixDiscrepancy 718626877583933638536009393798 (Real.sqrt 2) 100 ∧
    ∀ xHat : ℝ, |Real.sqrt 2 - xHat| ≤ (1 / 2 : ℝ) ^ twoGapPrecision 100 →
      AcceptsTwoGap 100 718626877583933638536009393798 xHat := by
  obtain ⟨v₁, v₂⟩ := traceSeq_six_values
  have e : sqrtTwoData.base 39 = 718626877583933638536009393798 := by
    have h : ∀ k, sqrtTwoData.base k = 1 * (traceSeq 6 k).toNat := fun _ => rfl
    rw [h, v₁, one_mul]
    rfl
  have hs := hundred_core sqrtTwoData rfl
    (by rw [sqrtTwo_gap]; linarith [sqrt_two_bounds.2]) (k := 39) (by norm_num)
    (by change _ ≤ traceSeq 6 39; rw [v₁]; norm_num)
  rw [e] at hs
  have hr := hs.trans_le (starDiscrepancy_le_radixDiscrepancy _ _ _)
  refine ⟨cappedIndex_eq (by norm_num) (by norm_num) (by rw [v₁]; norm_num)
    (by rw [v₂]; norm_num), by norm_num, by norm_num, hs, hr, fun _ hx => ?_⟩
  exact acceptsTwoGap_of_gt (by norm_num) (by norm_num) hr hx

/-- **`φ` at `N = 100`.** The selected index is `72`. -/
theorem phi_hundred :
    cappedIndex 3 100 = 72 ∧
    (1242282009792667284144565908482 : ℕ) ≤ 2 ^ 100 ∧
    2 ^ 100 < (3252336525249732662226888342243 : ℕ) ∧
    7 / 16 < starDiscrepancy 1242282009792667284144565908482 phi 100 ∧
    7 / 16 < radixDiscrepancy 1242282009792667284144565908482 phi 100 ∧
    ∀ xHat : ℝ, |phi - xHat| ≤ (1 / 2 : ℝ) ^ twoGapPrecision 100 →
      AcceptsTwoGap 100 1242282009792667284144565908482 xHat := by
  obtain ⟨v₁, v₂⟩ := traceSeq_three_values
  have e : phiData.base 72 = 1242282009792667284144565908482 := by
    have h : ∀ k, phiData.base k = 1 * (traceSeq 3 k).toNat := fun _ => rfl
    rw [h, v₁, one_mul]
    rfl
  have hs := hundred_core phiData rfl
    (by rw [phi_gap]; linarith [sqrt_five_bounds.2]) (k := 72) (by norm_num)
    (by change _ ≤ traceSeq 3 72; rw [v₁]; norm_num)
  rw [e] at hs
  have hr := hs.trans_le (starDiscrepancy_le_radixDiscrepancy _ _ _)
  refine ⟨cappedIndex_eq (by norm_num) (by norm_num) (by rw [v₁]; norm_num)
    (by rw [v₂]; norm_num), by norm_num, by norm_num, hs, hr, fun _ hx => ?_⟩
  exact acceptsTwoGap_of_gt (by norm_num) (by norm_num) hr hx

/-- What the finite schedule of Phase 97 adds. If request `u` of a sparse stream carries the
`√2` base for horizon `N`, the one permutation built from the stream reaches a true extreme
discrepancy above `1 / 4` no later than that request's slot. The running time is not formalized. -/
theorem sqrt_two_schedule {reqs : ℕ → ℕ × ℕ} (hreqs : IsSparseRequestStream reqs) {N u : ℕ}
    (hN : 145 ≤ N) (hu : 1 ≤ u)
    (hb : (reqs u).2 + 1 = (traceSeq 6 (cappedIndex 6 N)).toNat) :
    extremeTrialIndex (streamLocalPerm reqs hreqs) (Real.sqrt 2) N (1 / 4) ≤
      ((reqs u).1 : ℕ∞) := by
  have hx : |Real.sqrt 2 - Real.sqrt 2| ≤ (1 / 2 : ℝ) ^ twoGapPrecision N := by
    rw [sub_self, abs_zero]; positivity
  refine extremeTrialIndex_streamLocalPerm_le_of_acceptsTwoGap hreqs hu hx ?_
  rw [hb]
  exact (sqrt_two_capped hN).2.2.2.2 _ hx

/-- The same schedule statement for `φ`. -/
theorem phi_schedule {reqs : ℕ → ℕ × ℕ} (hreqs : IsSparseRequestStream reqs) {N u : ℕ}
    (hN : 113 ≤ N) (hu : 1 ≤ u)
    (hb : (reqs u).2 + 1 = (traceSeq 3 (cappedIndex 3 N)).toNat) :
    extremeTrialIndex (streamLocalPerm reqs hreqs) phi N (1 / 4) ≤ ((reqs u).1 : ℕ∞) := by
  have hx : |phi - phi| ≤ (1 / 2 : ℝ) ^ twoGapPrecision N := by
    rw [sub_self, abs_zero]; positivity
  refine extremeTrialIndex_streamLocalPerm_le_of_acceptsTwoGap hreqs hu hx ?_
  rw [hb]
  exact (phi_capped hN).2.2.2.2 _ hx

end NormalityChecker.Phase98Quadratic
