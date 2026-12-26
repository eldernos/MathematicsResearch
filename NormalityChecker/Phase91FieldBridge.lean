module

public import NormalityChecker.Phase90GuardBridge
public import Mathlib.Algebra.MvPolynomial.Basic
public import Mathlib.Algebra.MvPolynomial.PDeriv
public import Mathlib.Algebra.MvPolynomial.Degrees

/-!
# Phase 91 Field Bridge: Multivariate Rational Interval Guard and Simplex Enclosures

Formalizes the finite rational multivariate guard bridge in exact `ℚ`/`ℕ`/`ℤ` arithmetic
for two active generators `(W_0, W_1)` plus an inactive spare label (`2`, within infinitely
many classes) on one stream:

1. Multi-label partial sums `partialQFor lbl l u`, coordinatewise box nesting
   `parentBoxFor_nest`, shared future mass (`simplex_tail_enclosure`: for any finite set
   of distinct labels `I`, `∑_{i ∈ I} (W_i - S_i) ≤ U_m`), block advances, and
   strict invariance of `(W_0, W_1)` and `R(W_0, W_1)` under modifications of inactive
   labels `≥ 2`.
2. Bivariate integer polynomial representation `BivPoly = List (List ℤ)`, exact `ℚ`/`ℝ`
   Horner evaluation, bridge to `MvPolynomial (Fin 2) ℚ` (`toMvPoly`, denominator clearing
   `exists_bivPoly_of_mvPolys`), formal partial derivatives `bivDeriv0`, `bivDeriv1`,
   partial Wronskians `bivWronskian0`, `bivWronskian1`, and 1D calculus along each axis.
3. Exact rational bivariate interval Horner arithmetic (`evalBivBox`), inclusion
   monotonicity, convergence as boxes shrink, partial-derivative certification (`bivCertify`
   with `0 < c`, `C ≤ 2 * c`, permitting non-selected partials to vanish), nested future
   persistence (`bivCertify_mono`) without mutable cross-shell caches, and two-step
   axis-aligned Mean Value Theorem transfer over the positive completion simplex.
4. Candidate permutations `fieldCand0` and `fieldCand1` (`3 ≤ width r`) swapping the
   certified active axis `axis ∈ {0, 1}` with inactive spare label `2` while fixing the
   other active generator at slot offset `2`, denominator cap `fieldCap`, threat avoidance
   `biv_guard_step_margin`, surjective enumeration `decodeBivExpr` (with early indices for
   `W_0`, `W_1`, `W_0 * W_1`, `W_0 / W_1`, `W_0 + W_1`), and effective denominator coverage
   `field_denominator_coverage_effective`.
-/

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase91Field
open Phase85Deterministic Phase84ConcreteMean Phase85Patterns Phase86Det
open Phase87Square (partialQ)
open Phase90Guard

/-! ### 1. Multi-label partial sums, shared future mass simplex, and inactive invariance -/

/-- Exact rational partial sum through slot `u` for an arbitrary class `lbl : ℕ`. -/
def partialQFor (lbl : ℕ) (l : ℕ → ℕ) (u : ℕ) : ℚ :=
  ∑ m ∈ range (u + 1), if m % 2 = 1 then
    (singleLabel lbl (l m) : ℚ) * (2 / ((m : ℚ) * 3 ^ m)) else 0

theorem partialQFor_zero_eq (l : ℕ → ℕ) (u : ℕ) :
    partialQFor 0 l u = partialQ l u := rfl

theorem partialQFor_cast (lbl : ℕ) (l : ℕ → ℕ) (u : ℕ) :
    (partialQFor lbl l u : ℝ) = through l (singleLabel lbl) u := by
  simp [partialQFor, through, oddTerm, aval, Rat.cast_sum, apply_ite]

theorem singleLabel_bounded (lbl : ℕ) : bounded 1 (singleLabel lbl) := by
  intro j
  unfold singleLabel
  split <;> norm_num

theorem oddTerm_singleLabel_nonneg (lbl : ℕ) (l : ℕ → ℕ) (k : ℕ) :
    0 ≤ oddTerm l (singleLabel lbl) k := by
  unfold oddTerm singleLabel
  have := aval_nonneg k
  split_ifs <;> positivity

theorem partialQFor_nonneg (lbl : ℕ) (l : ℕ → ℕ) (u : ℕ) :
    0 ≤ partialQFor lbl l u := by
  unfold partialQFor
  refine sum_nonneg fun k _ => ?_
  split_ifs
  · unfold singleLabel
    split_ifs <;> positivity
  · exact le_rfl

theorem partialQFor_mono (lbl : ℕ) (l : ℕ → ℕ) {u v : ℕ} (huv : u ≤ v) :
    partialQFor lbl l u ≤ partialQFor lbl l v := by
  unfold partialQFor
  apply sum_le_sum_of_subset_of_nonneg (range_mono (Nat.succ_le_succ huv))
  intro k _ _
  split_ifs
  · unfold singleLabel
    split_ifs <;> positivity
  · exact le_rfl

theorem sum_oddTerm_singleLabel_le (I : Finset ℕ) (l : ℕ → ℕ) (k : ℕ) :
    ∑ i ∈ I, oddTerm l (singleLabel i) k ≤ if k % 2 = 1 then aval k else 0 := by
  by_cases hk : k % 2 = 1
  · simp only [oddTerm, hk, ite_true, ← sum_mul]
    have h1 : (∑ i ∈ I, (singleLabel i (l k) : ℝ)) ≤ 1 := by
      by_cases hmem : l k ∈ I
      · rw [sum_eq_single (l k)]
        · simp [singleLabel]
        · intro i _ hne
          simp [singleLabel, hne.symm]
        · intro hnot; exact (hnot hmem).elim
      · rw [sum_eq_zero]
        · norm_num
        · intro i hi
          have hne : l k ≠ i := fun e => hmem (e ▸ hi)
          simp [singleLabel, hne]
    exact (mul_le_mul_of_nonneg_right h1 (aval_nonneg k)).trans_eq (one_mul _)
  · simp [oddTerm, hk]

/-- **Shared Future Mass (Positive Completion Simplex) Lemma.**
For EVERY finite set `I : Finset ℕ` of distinct labels, EVERY stream `l : ℕ → ℕ`,
and EVERY odd slot `m ≥ 1`, each label value `W_i = value l (singleLabel i)` is at least
its disclosed sum `partialQFor i l (m - 1)`, and the sum of remaining tails across all
`i ∈ I` is bounded by `tailQ m = (9/8) * weightQ m` (no dimension factor `|I|`!). -/
theorem simplex_tail_enclosure (I : Finset ℕ) (l : ℕ → ℕ) {m : ℕ} (hm : m % 2 = 1) :
    (∀ i ∈ I, (partialQFor i l (m - 1) : ℝ) ≤ value l (singleLabel i)) ∧
    ∑ i ∈ I, (value l (singleLabel i) - (partialQFor i l (m - 1) : ℝ)) ≤ (tailQ m : ℝ) := by
  have hmpos : 0 < m := by omega
  have hsplit_i (i : ℕ) :
      value l (singleLabel i) - (partialQFor i l (m - 1) : ℝ) =
        ∑' k, oddTerm l (singleLabel i) (k + m) := by
    have hsum : Summable (oddTerm l (singleLabel i)) :=
      summable_oddTerm l (singleLabel_bounded i)
    have hsp := hsum.sum_add_tsum_nat_add m
    have hpref : ∑ j ∈ range m, oddTerm l (singleLabel i) j =
        (partialQFor i l (m - 1) : ℝ) := by
      rw [partialQFor_cast, through, Nat.sub_add_cancel hmpos]
    rw [hpref] at hsp
    unfold value
    linarith
  refine ⟨fun i _ => ?_, ?_⟩
  · have hnn : 0 ≤ ∑' k, oddTerm l (singleLabel i) (k + m) :=
      tsum_nonneg fun k => oddTerm_singleLabel_nonneg i l (k + m)
    linarith [hsplit_i i]
  · simp_rw [hsplit_i]
    have hsum_all : ∀ i ∈ I, Summable (fun k => oddTerm l (singleLabel i) (k + m)) :=
      fun i _ => (summable_nat_add_iff m).mpr (summable_oddTerm l (singleLabel_bounded i))
    rw [← Summable.tsum_finsetSum hsum_all]
    let f : ℕ → ℝ := fun k => ∑ i ∈ I, oddTerm l (singleLabel i) (k + m)
    have hf_sum : Summable f := summable_sum hsum_all
    have hf_even : Summable (fun t => f (2 * t)) :=
      hf_sum.comp_injective (fun a b h => by omega)
    have hf_odd : Summable (fun t => f (2 * t + 1)) :=
      hf_sum.comp_injective (fun a b h => by omega)
    have hsplit2 := tsum_even_add_odd hf_even hf_odd
    have hodd : ∑' t, f (2 * t + 1) = 0 := by
      have hzero : ∀ t, f (2 * t + 1) = 0 := fun t => by
        have heven : (2 * t + 1 + m) % 2 = 0 := by omega
        simp [f, oddTerm, heven]
      simp [hzero]
    have hgeom : Summable (fun t : ℕ => aval m * ((1 / 9 : ℝ) ^ t)) :=
      (summable_geometric_of_lt_one (by norm_num) (by norm_num)).mul_left _
    have heven_le : ∑' t, f (2 * t) ≤ ∑' t, aval m * ((1 / 9 : ℝ) ^ t) := by
      refine hf_even.tsum_le_tsum (fun t => ?_) hgeom
      refine (sum_oddTerm_singleLabel_le I l (2 * t + m)).trans ?_
      have hmo : (2 * t + m) % 2 = 1 := by omega
      rw [ite_eq_left hmo]
      unfold aval
      have hpow : (3 : ℝ) ^ (2 * t + m) = 3 ^ m * 9 ^ t := by
        rw [pow_add, pow_mul, show (3 : ℝ) ^ 2 = 9 by norm_num, mul_comm]
      rw [hpow, one_div, inv_pow, ← div_eq_mul_inv, div_div]
      have htm : (m : ℝ) ≤ (2 * t + m : ℕ) := by exact_mod_cast (show m ≤ 2 * t + m by omega)
      exact div_le_div_of_nonneg_left (by norm_num) (by positivity)
        (by nlinarith [show (0 : ℝ) < 3 ^ m * 9 ^ t by positivity])
    have hgeom_val : ∑' t, aval m * ((1 / 9 : ℝ) ^ t) = (tailQ m : ℝ) := by
      rw [tsum_mul_left, tsum_geometric_of_lt_one (by norm_num) (by norm_num), tailQ,
        Rat.cast_mul, weightQ_cast]
      norm_num
      ring
    calc
      ∑' k, f k = (∑' t, f (2 * t)) + (∑' t, f (2 * t + 1)) := hsplit2.symm
      _ = ∑' t, f (2 * t) := by rw [hodd, add_zero]
      _ ≤ ∑' t, aval m * ((1 / 9 : ℝ) ^ t) := heven_le
      _ = (tailQ m : ℝ) := hgeom_val

/-- Single-label closed-interval enclosure for any label `lbl : ℕ` and odd `m`. -/
theorem tail_enclosure_for (lbl : ℕ) (l : ℕ → ℕ) {m : ℕ} (hm : m % 2 = 1) :
    boxMem (value l (singleLabel lbl))
      (partialQFor lbl l (m - 1), partialQFor lbl l (m - 1) + tailQ m) := by
  have h := simplex_tail_enclosure {lbl} l hm
  simp only [mem_singleton, forall_eq, sum_singleton] at h
  unfold boxMem
  push_cast
  exact ⟨h.1, by linarith [h.2]⟩

/-- Two-generator completion simplex bound for `(W_0, W_1)` at any odd `m`. -/
theorem biv_simplex_enclosure (l : ℕ → ℕ) {m : ℕ} (hm : m % 2 = 1) :
    (partialQFor 0 l (m - 1) : ℝ) ≤ value l (singleLabel 0) ∧
    (partialQFor 1 l (m - 1) : ℝ) ≤ value l (singleLabel 1) ∧
    (value l (singleLabel 0) - (partialQFor 0 l (m - 1) : ℝ)) +
      (value l (singleLabel 1) - (partialQFor 1 l (m - 1) : ℝ)) ≤ (tailQ m : ℝ) := by
  have h := simplex_tail_enclosure ({0, 1} : Finset ℕ) l hm
  have h0 : (0 : ℕ) ∈ ({0, 1} : Finset ℕ) := by decide
  have h1 : (1 : ℕ) ∈ ({0, 1} : Finset ℕ) := by decide
  have hsum : ∑ i ∈ ({0, 1} : Finset ℕ),
      (value l (singleLabel i) - (partialQFor i l (m - 1) : ℝ)) =
      (value l (singleLabel 0) - (partialQFor 0 l (m - 1) : ℝ)) +
        (value l (singleLabel 1) - (partialQFor 1 l (m - 1) : ℝ)) := by
    rw [sum_pair (by decide)]
  exact ⟨h.1 0 h0, h.1 1 h1, hsum ▸ h.2⟩

/-- Coordinatewise nesting of parent boxes for ANY label `lbl : ℕ` and odd `m₁ ≤ m₂`. -/
theorem parentBoxFor_nest (lbl : ℕ) (l : ℕ → ℕ) {m₁ m₂ : ℕ}
    (h1 : m₁ % 2 = 1) (h2 : m₂ % 2 = 1) (hle : m₁ ≤ m₂) :
    boxSub (partialQFor lbl l (m₂ - 1), partialQFor lbl l (m₂ - 1) + tailQ m₂)
      (partialQFor lbl l (m₁ - 1), partialQFor lbl l (m₁ - 1) + tailQ m₁) := by
  obtain ⟨k, rfl⟩ : ∃ k, m₂ = m₁ + 2 * k := ⟨(m₂ - m₁) / 2, by omega⟩
  induction k with
  | zero => exact ⟨le_rfl, le_rfl⟩
  | succ k ih =>
    have hstep : boxSub
        (partialQFor lbl l (m₁ + 2 * (k + 1) - 1),
          partialQFor lbl l (m₁ + 2 * (k + 1) - 1) + tailQ (m₁ + 2 * (k + 1)))
        (partialQFor lbl l (m₁ + 2 * k - 1),
          partialQFor lbl l (m₁ + 2 * k - 1) + tailQ (m₁ + 2 * k)) := by
      let m := m₁ + 2 * k
      have hmpos : 0 < m := by omega
      have hmo : m % 2 = 1 := by omega
      have hme : (m + 1) % 2 = 0 := by omega
      have hdiff : partialQFor lbl l (m + 1) =
          partialQFor lbl l (m - 1) + if l m = lbl then weightQ m else 0 := by
        unfold partialQFor
        rw [sum_range_succ, sum_range_succ, Nat.sub_add_cancel hmpos]
        simp only [hmo, hme, ite_true, show ¬ (0 = 1) by decide, ite_false, add_zero,
          singleLabel, weightQ]
        split_ifs <;> norm_num
      have hEq1 : m₁ + 2 * (k + 1) - 1 = m + 1 := by omega
      have hEq2 : m₁ + 2 * (k + 1) = m + 2 := by omega
      unfold boxSub
      dsimp only
      rw [hEq1, hEq2, show m₁ + 2 * k - 1 = m - 1 from rfl,
        show m₁ + 2 * k = m from rfl, hdiff]
      constructor
      · split_ifs
        · linarith [weightQ_pos hmpos]
        · linarith
      · have ht := tailQ_step_le hmpos
        split_ifs
        · linarith
        · linarith [weightQ_pos hmpos]
    have hprev := ih (by omega) (by omega)
    exact ⟨hprev.1.trans hstep.1, hstep.2.trans hprev.2⟩

/-- If block `[m, m + 2w)` assigns label `lbl` solely to `m + 2*t0` (`t0 < w`),
then `partialQFor lbl` advances by `weightQ (m + 2*t0)`. -/
theorem partialQFor_block_advance (lbl : ℕ) (l : ℕ → ℕ) {m w t0 : ℕ}
    (hm : m % 2 = 1) (ht0 : t0 < w)
    (hhit : l (m + 2 * t0) = lbl)
    (hother : ∀ t < w, t ≠ t0 → l (m + 2 * t) ≠ lbl) :
    partialQFor lbl l (m + 2 * w - 1) = partialQFor lbl l (m - 1) + weightQ (m + 2 * t0) := by
  have hmpos : 0 < m := by omega
  unfold partialQFor
  have hlen : m + 2 * w - 1 + 1 = m + 2 * w := by omega
  have hlen0 : m - 1 + 1 = m := by omega
  rw [hlen, hlen0, sum_range_add]
  congr 1
  have hmem : 2 * t0 ∈ range (2 * w) := mem_range.mpr (by omega)
  rw [sum_eq_single (2 * t0)]
  · have hmo : (m + 2 * t0) % 2 = 1 := by omega
    simp [hmo, singleLabel, hhit, weightQ]
  · intro k hk hne
    have hlt : k < 2 * w := mem_range.mp hk
    by_cases hpar : (m + k) % 2 = 1
    · have hke : k % 2 = 0 := by omega
      let t := k / 2
      have hkt : k = 2 * t := by omega
      have htne : t ≠ t0 := by omega
      have hne' := hother t (by omega) htne
      rw [hkt]
      simp [singleLabel, hne']
    · simp [hpar]
  · intro hnot; exact (hnot hmem).elim

/-- **Inactive-label invariance for partial sums and full series.**
Reassigning odd slots arbitrarily among inactive labels (any labels `≠ lbl`) leaves
`partialQFor lbl` and `value · (singleLabel lbl)` strictly unchanged. -/
theorem partialQFor_congr_label (lbl : ℕ) {l₁ l₂ : ℕ → ℕ} (u : ℕ)
    (h : ∀ m ≤ u, m % 2 = 1 → (l₁ m = lbl ↔ l₂ m = lbl)) :
    partialQFor lbl l₁ u = partialQFor lbl l₂ u := by
  unfold partialQFor
  refine sum_congr rfl fun m hm => ?_
  by_cases ho : m % 2 = 1
  · have hiff := h m (Nat.le_of_lt_succ (mem_range.mp hm)) ho
    by_cases h1 : l₁ m = lbl
    · have h2 : l₂ m = lbl := hiff.mp h1
      simp [ho, singleLabel, h1, h2]
    · have h2 : l₂ m ≠ lbl := fun e => h1 (hiff.mpr e)
      simp [ho, singleLabel, h1, h2]
  · simp [ho]

theorem value_congr_label (lbl : ℕ) {l₁ l₂ : ℕ → ℕ}
    (h : ∀ m, m % 2 = 1 → (l₁ m = lbl ↔ l₂ m = lbl)) :
    value l₁ (singleLabel lbl) = value l₂ (singleLabel lbl) := by
  unfold value
  refine tsum_congr fun m => ?_
  by_cases ho : m % 2 = 1
  · have hiff := h m ho
    by_cases h1 : l₁ m = lbl
    · simp [oddTerm, ho, singleLabel, h1, hiff.mp h1]
    · have h2 : l₂ m ≠ lbl := fun e => h1 (hiff.mpr e)
      simp [oddTerm, ho, singleLabel, h1, h2]
  · simp [oddTerm, ho]

/-! ### 2. Bivariate integer polynomials (`BivPoly`), `MvPolynomial` bridge, and calculus -/

/-- A bivariate integer polynomial in `ℤ[x_1][x_0]`, represented in ascending powers of `x_0`
with coefficients in `ℤ[x_1]` (`List ℤ` in ascending powers of `x_1`). -/
abbrev BivPoly := List (List ℤ)

/-- Exact rational Horner evaluation of `p : BivPoly` at `(x, y) : ℚ × ℚ`. -/
def evalBivQ : BivPoly → ℚ → ℚ → ℚ
  | [], _, _ => 0
  | row :: rest, x, y => evalListQ row y + x * evalBivQ rest x y

/-- Real Horner evaluation of `p : BivPoly` at `(x, y) : ℝ × ℝ`. -/
noncomputable def evalBivR : BivPoly → ℝ → ℝ → ℝ
  | [], _, _ => 0
  | row :: rest, x, y => Polynomial.aeval y (toPoly row) + x * evalBivR rest x y

theorem evalBivQ_cast (p : BivPoly) (x y : ℚ) :
    (evalBivQ p x y : ℝ) = evalBivR p (x : ℝ) (y : ℝ) := by
  induction p with
  | nil => simp [evalBivQ, evalBivR]
  | cons row rest ih =>
    simp [evalBivQ, evalBivR, evalListQ_cast, ih]

/-- Exact rational bivariate rational-function evaluation `P(x, y) / Q(x, y)` on `ℚ`. -/
def evalBivRatQ (p q : BivPoly) (x y : ℚ) : ℚ :=
  evalBivQ p x y / evalBivQ q x y

/-- Real bivariate rational-function evaluation `P(x, y) / Q(x, y)` on `ℝ`. -/
noncomputable def evalBivRatR (p q : BivPoly) (x y : ℝ) : ℝ :=
  evalBivR p x y / evalBivR q x y

theorem evalBivRatQ_cast (p q : BivPoly) (x y : ℚ) :
    (evalBivRatQ p q x y : ℝ) = evalBivRatR p q (x : ℝ) (y : ℝ) := by
  simp [evalBivRatQ, evalBivRatR, evalBivQ_cast]

/-- Inactive-label invariance of ANY bivariate rational expression `R(W_0, W_1)`:
modifying a stream purely on inactive labels (`≥ 2`, preserving `0`-slots and `1`-slots)
leaves `R(W_0, W_1)` strictly unchanged. -/
theorem evalBivRatR_inactive_invariant (p q : BivPoly) {l₁ l₂ : ℕ → ℕ}
    (h0 : ∀ m, m % 2 = 1 → (l₁ m = 0 ↔ l₂ m = 0))
    (h1 : ∀ m, m % 2 = 1 → (l₁ m = 1 ↔ l₂ m = 1)) :
    evalBivRatR p q (value l₁ (singleLabel 0)) (value l₁ (singleLabel 1)) =
    evalBivRatR p q (value l₂ (singleLabel 0)) (value l₂ (singleLabel 1)) := by
  rw [value_congr_label 0 h0, value_congr_label 1 h1]

/-- Conversion of `List ℤ` (in variable `X 1`) to `MvPolynomial (Fin 2) ℚ`. -/
noncomputable def rowToMvPoly : List ℤ → MvPolynomial (Fin 2) ℚ
  | [] => 0
  | a :: rest => MvPolynomial.C (a : ℚ) + MvPolynomial.X 1 * rowToMvPoly rest

/-- Conversion of `BivPoly` (variables `X 0, X 1`) to `MvPolynomial (Fin 2) ℚ`. -/
noncomputable def toMvPoly : BivPoly → MvPolynomial (Fin 2) ℚ
  | [] => 0
  | row :: rest => rowToMvPoly row + MvPolynomial.X 0 * toMvPoly rest

theorem aeval_rowToMvPoly (row : List ℤ) (x y : ℝ) :
    MvPolynomial.aeval ![x, y] (rowToMvPoly row) = Polynomial.aeval y (toPoly row) := by
  induction row with
  | nil => simp [rowToMvPoly, toPoly]
  | cons a rest ih =>
    simp [rowToMvPoly, toPoly, ih]

theorem aeval_toMvPoly (p : BivPoly) (x y : ℝ) :
    MvPolynomial.aeval ![x, y] (toMvPoly p) = evalBivR p x y := by
  induction p with
  | nil => simp [toMvPoly, evalBivR]
  | cons row rest ih =>
    simp [toMvPoly, evalBivR, aeval_rowToMvPoly, ih]

def bivAdd : BivPoly → BivPoly → BivPoly
  | [], qs => qs
  | ps, [] => ps
  | r1 :: ps, r2 :: qs => listAdd r1 r2 :: bivAdd ps qs

def bivNeg (p : BivPoly) : BivPoly := p.map listNeg

def bivSub (p q : BivPoly) : BivPoly := bivAdd p (bivNeg q)

def bivScaleInt (c : ℤ) (p : BivPoly) : BivPoly := p.map (listScale c)

def bivScaleRow (row : List ℤ) (q : BivPoly) : BivPoly := q.map (listMul row)

def bivMul : BivPoly → BivPoly → BivPoly
  | [], _ => []
  | row :: rest, q => bivAdd (bivScaleRow row q) ([] :: bivMul rest q)

/-- Formal partial derivative `∂/∂x_0` on `BivPoly`. -/
def bivDeriv0 : BivPoly → BivPoly
  | [] => []
  | _ :: rest => bivAdd rest ([] :: bivDeriv0 rest)

/-- Formal partial derivative `∂/∂x_1` on `BivPoly`. -/
def bivDeriv1 (p : BivPoly) : BivPoly := p.map listDeriv

/-- Formal partial Wronskians `H_i = (∂_i P) * Q - P * (∂_i Q)` (`i ∈ {0, 1}`). -/
def bivWronskian0 (p q : BivPoly) : BivPoly :=
  bivSub (bivMul (bivDeriv0 p) q) (bivMul p (bivDeriv0 q))

def bivWronskian1 (p q : BivPoly) : BivPoly :=
  bivSub (bivMul (bivDeriv1 p) q) (bivMul p (bivDeriv1 q))

theorem rowToMvPoly_listAdd (xs ys : List ℤ) :
    rowToMvPoly (listAdd xs ys) = rowToMvPoly xs + rowToMvPoly ys := by
  induction xs generalizing ys with
  | nil => simp [listAdd, rowToMvPoly]
  | cons x xs ih =>
    cases ys with
    | nil => simp [listAdd, rowToMvPoly]
    | cons y ys =>
      simp only [listAdd, rowToMvPoly, Int.cast_add, map_add, ih]
      ring

theorem rowToMvPoly_listNeg (xs : List ℤ) :
    rowToMvPoly (listNeg xs) = -rowToMvPoly xs := by
  induction xs with
  | nil => simp [listNeg, rowToMvPoly]
  | cons x xs ih =>
    change rowToMvPoly ((-x) :: listNeg xs) =
      -(MvPolynomial.C (x : ℚ) + MvPolynomial.X 1 * rowToMvPoly xs)
    simp only [rowToMvPoly, Int.cast_neg, map_neg, ih]
    ring

theorem rowToMvPoly_listScale (c : ℤ) (xs : List ℤ) :
    rowToMvPoly (listScale c xs) = MvPolynomial.C (c : ℚ) * rowToMvPoly xs := by
  induction xs with
  | nil => simp [listScale, rowToMvPoly]
  | cons x xs ih =>
    change rowToMvPoly ((c * x) :: listScale c xs) =
      MvPolynomial.C (c : ℚ) * (MvPolynomial.C (x : ℚ) + MvPolynomial.X 1 * rowToMvPoly xs)
    simp only [rowToMvPoly, Int.cast_mul, map_mul, ih]
    ring

theorem rowToMvPoly_listMul (xs ys : List ℤ) :
    rowToMvPoly (listMul xs ys) = rowToMvPoly xs * rowToMvPoly ys := by
  induction xs with
  | nil => simp [listMul, rowToMvPoly]
  | cons x xs ih =>
    simp only [listMul, rowToMvPoly_listAdd, rowToMvPoly_listScale, rowToMvPoly,
      Int.cast_zero, map_zero, zero_add, ih]
    ring

theorem pderiv0_rowToMvPoly (xs : List ℤ) :
    MvPolynomial.pderiv (0 : Fin 2) (rowToMvPoly xs) = 0 := by
  induction xs with
  | nil => simp [rowToMvPoly]
  | cons x xs ih =>
    rw [rowToMvPoly, map_add, MvPolynomial.pderiv_C, Derivation.leibniz,
      MvPolynomial.pderiv_X_of_ne (by decide), ih]
    simp

theorem pderiv1_rowToMvPoly (xs : List ℤ) :
    MvPolynomial.pderiv (1 : Fin 2) (rowToMvPoly xs) = rowToMvPoly (listDeriv xs) := by
  induction xs with
  | nil => simp [rowToMvPoly, listDeriv]
  | cons x xs ih =>
    rw [rowToMvPoly, listDeriv, rowToMvPoly_listAdd, rowToMvPoly, map_add,
      MvPolynomial.pderiv_C, Derivation.leibniz, MvPolynomial.pderiv_X_self, ih]
    simp
    ring

theorem toMvPoly_bivAdd (p q : BivPoly) :
    toMvPoly (bivAdd p q) = toMvPoly p + toMvPoly q := by
  induction p generalizing q with
  | nil => simp [bivAdd, toMvPoly]
  | cons r1 ps ih =>
    cases q with
    | nil => simp [bivAdd, toMvPoly]
    | cons r2 qs =>
      simp only [bivAdd, toMvPoly, rowToMvPoly_listAdd, ih]
      ring

theorem toMvPoly_bivNeg (p : BivPoly) :
    toMvPoly (bivNeg p) = -toMvPoly p := by
  induction p with
  | nil => simp [bivNeg, toMvPoly]
  | cons row ps ih =>
    change toMvPoly (listNeg row :: bivNeg ps) = -(rowToMvPoly row + MvPolynomial.X 0 * toMvPoly ps)
    simp only [toMvPoly, rowToMvPoly_listNeg, ih]
    ring

theorem toMvPoly_bivSub (p q : BivPoly) :
    toMvPoly (bivSub p q) = toMvPoly p - toMvPoly q := by
  rw [bivSub, toMvPoly_bivAdd, toMvPoly_bivNeg, sub_eq_add_neg]

theorem toMvPoly_bivScaleInt (c : ℤ) (p : BivPoly) :
    toMvPoly (bivScaleInt c p) = MvPolynomial.C (c : ℚ) * toMvPoly p := by
  induction p with
  | nil => simp [bivScaleInt, toMvPoly]
  | cons row ps ih =>
    change toMvPoly (listScale c row :: bivScaleInt c ps) =
      MvPolynomial.C (c : ℚ) * (rowToMvPoly row + MvPolynomial.X 0 * toMvPoly ps)
    simp only [toMvPoly, rowToMvPoly_listScale, ih]
    ring

theorem toMvPoly_bivScaleRow (row : List ℤ) (q : BivPoly) :
    toMvPoly (bivScaleRow row q) = rowToMvPoly row * toMvPoly q := by
  induction q with
  | nil => simp [bivScaleRow, toMvPoly]
  | cons r2 qs ih =>
    change toMvPoly (listMul row r2 :: bivScaleRow row qs) =
      rowToMvPoly row * (rowToMvPoly r2 + MvPolynomial.X 0 * toMvPoly qs)
    simp only [toMvPoly, rowToMvPoly_listMul, ih]
    ring

theorem toMvPoly_bivMul (p q : BivPoly) :
    toMvPoly (bivMul p q) = toMvPoly p * toMvPoly q := by
  induction p with
  | nil => simp [bivMul, toMvPoly]
  | cons row ps ih =>
    simp only [bivMul, toMvPoly_bivAdd, toMvPoly_bivScaleRow, toMvPoly, rowToMvPoly,
      zero_add, ih]
    ring

theorem toMvPoly_bivDeriv0 (p : BivPoly) :
    toMvPoly (bivDeriv0 p) = MvPolynomial.pderiv (0 : Fin 2) (toMvPoly p) := by
  induction p with
  | nil => simp [bivDeriv0, toMvPoly]
  | cons row ps ih =>
    rw [bivDeriv0, toMvPoly_bivAdd, toMvPoly, toMvPoly, rowToMvPoly, zero_add, ih,
      map_add, pderiv0_rowToMvPoly, zero_add, Derivation.leibniz, MvPolynomial.pderiv_X_self]
    simp
    ring

theorem toMvPoly_bivDeriv1 (p : BivPoly) :
    toMvPoly (bivDeriv1 p) = MvPolynomial.pderiv (1 : Fin 2) (toMvPoly p) := by
  induction p with
  | nil => simp [bivDeriv1, toMvPoly]
  | cons row ps ih =>
    change toMvPoly (listDeriv row :: bivDeriv1 ps) =
      MvPolynomial.pderiv (1 : Fin 2) (rowToMvPoly row + MvPolynomial.X 0 * toMvPoly ps)
    rw [toMvPoly, ih, map_add, pderiv1_rowToMvPoly, Derivation.leibniz,
      MvPolynomial.pderiv_X_of_ne (by decide)]
    simp

theorem toMvPoly_bivWronskian0 (p q : BivPoly) :
    toMvPoly (bivWronskian0 p q) =
      MvPolynomial.pderiv 0 (toMvPoly p) * toMvPoly q -
        toMvPoly p * MvPolynomial.pderiv 0 (toMvPoly q) := by
  simp [bivWronskian0, toMvPoly_bivSub, toMvPoly_bivMul, toMvPoly_bivDeriv0]

theorem toMvPoly_bivWronskian1 (p q : BivPoly) :
    toMvPoly (bivWronskian1 p q) =
      MvPolynomial.pderiv 1 (toMvPoly p) * toMvPoly q -
        toMvPoly p * MvPolynomial.pderiv 1 (toMvPoly q) := by
  simp [bivWronskian1, toMvPoly_bivSub, toMvPoly_bivMul, toMvPoly_bivDeriv1]

theorem evalBivR_bivAdd (p q : BivPoly) (x y : ℝ) :
    evalBivR (bivAdd p q) x y = evalBivR p x y + evalBivR q x y := by
  rw [← aeval_toMvPoly, toMvPoly_bivAdd, map_add, aeval_toMvPoly, aeval_toMvPoly]

theorem evalBivR_bivSub (p q : BivPoly) (x y : ℝ) :
    evalBivR (bivSub p q) x y = evalBivR p x y - evalBivR q x y := by
  rw [← aeval_toMvPoly, toMvPoly_bivSub, map_sub, aeval_toMvPoly, aeval_toMvPoly]

theorem evalBivR_bivScaleInt (c : ℤ) (p : BivPoly) (x y : ℝ) :
    evalBivR (bivScaleInt c p) x y = (c : ℝ) * evalBivR p x y := by
  simp [← aeval_toMvPoly, toMvPoly_bivScaleInt]

theorem evalBivR_bivMul (p q : BivPoly) (x y : ℝ) :
    evalBivR (bivMul p q) x y = evalBivR p x y * evalBivR q x y := by
  rw [← aeval_toMvPoly, toMvPoly_bivMul, map_mul, aeval_toMvPoly, aeval_toMvPoly]

/-- Every rational bivariate polynomial `P : MvPolynomial (Fin 2) ℚ` clears denominators
to an integer `BivPoly` with positive integer multiplier `L`. -/
theorem exists_bivPoly_of_mvPoly (P : MvPolynomial (Fin 2) ℚ) :
    ∃ (L : ℕ) (p : BivPoly), 0 < L ∧ toMvPoly p = MvPolynomial.C (L : ℚ) * P := by
  induction P using MvPolynomial.induction_on with
  | C r =>
    refine ⟨r.den, [[r.num]], r.pos, ?_⟩
    simp only [toMvPoly, rowToMvPoly, mul_zero, add_zero]
    rw [← map_mul]
    congr 1
    have hd : (r.den : ℚ) ≠ 0 := by exact_mod_cast r.den_nz
    have hr := (div_eq_iff hd).mp (Rat.num_div_den r)
    linarith
  | add f g ihf ihg =>
    obtain ⟨Lf, pf, hLf, hpf⟩ := ihf
    obtain ⟨Lg, pg, hLg, hpg⟩ := ihg
    refine ⟨Lf * Lg, bivAdd (bivScaleInt Lg pf) (bivScaleInt Lf pg), mul_pos hLf hLg, ?_⟩
    rw [toMvPoly_bivAdd, toMvPoly_bivScaleInt, toMvPoly_bivScaleInt, hpf, hpg]
    push_cast
    simp only [map_mul, mul_add]
    ring
  | mul_X f i ih =>
    obtain ⟨Lf, pf, hLf, hpf⟩ := ih
    fin_cases i
    · refine ⟨Lf, [] :: pf, hLf, ?_⟩
      simp only [Fin.zero_eta, toMvPoly, rowToMvPoly, zero_add, hpf]
      ring
    · refine ⟨Lf, bivMul [[0, 1]] pf, hLf, ?_⟩
      simp only [Fin.mk_one, toMvPoly_bivMul, toMvPoly, rowToMvPoly, Int.cast_zero,
        Int.cast_one, map_zero, map_one, mul_zero, add_zero, zero_add, mul_one, hpf]
      ring

/-- Simultaneous denominator clearing for any pair `P, Q : MvPolynomial (Fin 2) ℚ`. -/
theorem exists_bivPoly_of_mvPolys (P Q : MvPolynomial (Fin 2) ℚ) :
    ∃ (L : ℕ) (p q : BivPoly), 0 < L ∧
      toMvPoly p = MvPolynomial.C (L : ℚ) * P ∧
      toMvPoly q = MvPolynomial.C (L : ℚ) * Q := by
  obtain ⟨LP, p0, hLP, hp0⟩ := exists_bivPoly_of_mvPoly P
  obtain ⟨LQ, q0, hLQ, hq0⟩ := exists_bivPoly_of_mvPoly Q
  refine ⟨LP * LQ, bivScaleInt LQ p0, bivScaleInt LP q0, mul_pos hLP hLQ, ?_, ?_⟩
  · rw [toMvPoly_bivScaleInt, hp0]
    push_cast; simp only [map_mul]; ring
  · rw [toMvPoly_bivScaleInt, hq0]
    push_cast; simp only [map_mul]; ring

/-- 1D calculus of `evalBivR p` along axis `0` (holding `y` fixed). -/
theorem hasDerivAt_evalBivR_fst (p : BivPoly) (x y : ℝ) :
    HasDerivAt (fun t : ℝ => evalBivR p t y) (evalBivR (bivDeriv0 p) x y) x := by
  induction p with
  | nil =>
    simpa [evalBivR, bivDeriv0] using hasDerivAt_const x (0 : ℝ)
  | cons row rest ih =>
    have h1 := (hasDerivAt_const x (Polynomial.aeval y (toPoly row))).add
      ((hasDerivAt_id x).mul ih)
    have hfun : ((fun _ : ℝ => Polynomial.aeval y (toPoly row)) +
        id * fun t : ℝ => evalBivR rest t y) =
        (fun t : ℝ => evalBivR (row :: rest) t y) := by
      funext t; simp [evalBivR]
    rw [hfun] at h1
    dsimp only [id] at h1
    have hval : 0 + (1 * evalBivR rest x y + x * evalBivR (bivDeriv0 rest) x y) =
        evalBivR (bivDeriv0 (row :: rest)) x y := by
      simp [bivDeriv0, evalBivR_bivAdd, evalBivR, toPoly]
    rwa [hval] at h1

/-- 1D calculus of `evalBivR p` along axis `1` (holding `x` fixed). -/
theorem hasDerivAt_evalBivR_snd (p : BivPoly) (x y : ℝ) :
    HasDerivAt (fun t : ℝ => evalBivR p x t) (evalBivR (bivDeriv1 p) x y) y := by
  induction p with
  | nil =>
    simpa [evalBivR, bivDeriv1] using hasDerivAt_const y (0 : ℝ)
  | cons row rest ih =>
    have h1 := (hasDerivAt_toPoly row y).add (( ih).const_mul x)
    have hfun : (fun t : ℝ => Polynomial.aeval t (toPoly row) + x * evalBivR rest x t) =
        (fun t : ℝ => evalBivR (row :: rest) x t) := by
      funext t; simp [evalBivR]
    exact h1

theorem hasDerivAt_evalBivRatR_fst (p q : BivPoly) (x y : ℝ) (hq : evalBivR q x y ≠ 0) :
    HasDerivAt (fun t : ℝ => evalBivRatR p q t y)
      (evalBivR (bivWronskian0 p q) x y / evalBivR q x y ^ 2) x := by
  have h := (hasDerivAt_evalBivR_fst p x y).div (hasDerivAt_evalBivR_fst q x y) hq
  have hnum : evalBivR (bivDeriv0 p) x y * evalBivR q x y -
      evalBivR p x y * evalBivR (bivDeriv0 q) x y =
      evalBivR (bivWronskian0 p q) x y := by
    simp [bivWronskian0, evalBivR_bivSub, evalBivR_bivMul]
  rwa [hnum] at h

theorem hasDerivAt_evalBivRatR_snd (p q : BivPoly) (x y : ℝ) (hq : evalBivR q x y ≠ 0) :
    HasDerivAt (fun t : ℝ => evalBivRatR p q x t)
      (evalBivR (bivWronskian1 p q) x y / evalBivR q x y ^ 2) y := by
  have h := (hasDerivAt_evalBivR_snd p x y).div (hasDerivAt_evalBivR_snd q x y) hq
  have hnum : evalBivR (bivDeriv1 p) x y * evalBivR q x y -
      evalBivR p x y * evalBivR (bivDeriv1 q) x y =
      evalBivR (bivWronskian1 p q) x y := by
    simp [bivWronskian1, evalBivR_bivSub, evalBivR_bivMul]
  rwa [hnum] at h

/-! ### 3. Bivariate interval arithmetic, `bivCertify`, persistence, and 2D MVT -/

/-- Exact rational bivariate interval Horner evaluation of `p : BivPoly` on `I0 × I1`. -/
def evalBivBox : BivPoly → Box → Box → Box
  | [], _, _ => (0, 0)
  | row :: rest, I0, I1 => boxAdd (evalBox row I1) (boxMul I0 (evalBivBox rest I0 I1))

theorem evalBivBox_mem (p : BivPoly) {x y : ℝ} {I0 I1 : Box}
    (hx : boxMem x I0) (hy : boxMem y I1) :
    boxMem (evalBivR p x y) (evalBivBox p I0 I1) := by
  induction p with
  | nil => simp [evalBivBox, evalBivR, boxMem]
  | cons row rest ih =>
    simp only [evalBivBox, evalBivR]
    exact boxAdd_mem (evalBox_mem row hy) (boxMul_mem hx ih)

theorem evalBivBox_valid (p : BivPoly) {I0 I1 : Box} (h0 : I0.1 ≤ I0.2) (h1 : I1.1 ≤ I1.2) :
    (evalBivBox p I0 I1).1 ≤ (evalBivBox p I0 I1).2 := by
  have h := evalBivBox_mem p (x := (I0.1 : ℝ)) (y := (I1.1 : ℝ))
    ⟨le_rfl, by exact_mod_cast h0⟩ ⟨le_rfl, by exact_mod_cast h1⟩
  exact_mod_cast h.1.trans h.2

theorem evalBivBox_mono (p : BivPoly) {I0' I0 I1' I1 : Box}
    (h0' : I0'.1 ≤ I0'.2) (h1' : I1'.1 ≤ I1'.2)
    (hsub0 : boxSub I0' I0) (hsub1 : boxSub I1' I1) :
    boxSub (evalBivBox p I0' I1') (evalBivBox p I0 I1) := by
  induction p with
  | nil => exact ⟨le_rfl, le_rfl⟩
  | cons row rest ih =>
    exact boxAdd_mono (evalBox_mono row h1' hsub1)
      (boxMul_mono hsub0 ih h0' (evalBivBox_valid rest h0' h1'))

theorem evalBivBox_tendsto (p : BivPoly) {X Y : ℝ} {I0 I1 : ℕ → Box}
    (h0lo : Tendsto (fun n => ((I0 n).1 : ℝ)) atTop (𝓝 X))
    (h0hi : Tendsto (fun n => ((I0 n).2 : ℝ)) atTop (𝓝 X))
    (h1lo : Tendsto (fun n => ((I1 n).1 : ℝ)) atTop (𝓝 Y))
    (h1hi : Tendsto (fun n => ((I1 n).2 : ℝ)) atTop (𝓝 Y)) :
    Tendsto (fun n => ((evalBivBox p (I0 n) (I1 n)).1 : ℝ)) atTop (𝓝 (evalBivR p X Y)) ∧
    Tendsto (fun n => ((evalBivBox p (I0 n) (I1 n)).2 : ℝ)) atTop (𝓝 (evalBivR p X Y)) := by
  induction p with
  | nil => simp [evalBivBox, evalBivR]
  | cons row rest ih =>
    obtain ⟨hr1, hr2⟩ := evalBox_tendsto row h1lo h1hi
    obtain ⟨h1, h2⟩ := ih
    have hp1 := h0lo.mul h1
    have hp2 := h0lo.mul h2
    have hp3 := h0hi.mul h1
    have hp4 := h0hi.mul h2
    have hmin : Tendsto (fun n => ((boxMul (I0 n) (evalBivBox rest (I0 n) (I1 n))).1 : ℝ)) atTop
        (𝓝 (X * evalBivR rest X Y)) := by
      simpa [boxMul, min_self] using (hp1.min hp2).min (hp3.min hp4)
    have hmax : Tendsto (fun n => ((boxMul (I0 n) (evalBivBox rest (I0 n) (I1 n))).2 : ℝ)) atTop
        (𝓝 (X * evalBivR rest X Y)) := by
      simpa [boxMul, max_self] using (hp1.max hp2).max (hp3.max hp4)
    constructor
    · simpa [evalBivBox, boxAdd, evalBivR] using hr1.add hmin
    · simpa [evalBivBox, boxAdd, evalBivR] using hr2.add hmax

/-- Distance of `0` to a closed box `[B.1, B.2]` (equals `0` when `0 ∈ [B.1, B.2]`). -/
def boxDistZero (B : Box) : ℚ := max (max B.1 (-B.2)) 0

/-- Maximum absolute value on a closed box `[B.1, B.2]`. -/
def boxMaxAbs (B : Box) : ℚ := max |B.1| |B.2|

theorem boxDistZero_nonneg (B : Box) : 0 ≤ boxDistZero B := le_max_right _ _

theorem boxMaxAbs_nonneg (B : Box) : 0 ≤ boxMaxAbs B := le_trans (abs_nonneg _) (le_max_left _ _)

theorem boxDistZero_le_abs {B : Box} {z : ℝ} (hz : boxMem z B) :
    (boxDistZero B : ℝ) ≤ |z| := by
  unfold boxDistZero
  simp only [Rat.cast_max, Rat.cast_neg, Rat.cast_zero]
  refine max_le (max_le ?_ ?_) (abs_nonneg z)
  · exact hz.1.trans (le_abs_self z)
  · linarith [hz.2, neg_le_abs z]

theorem abs_le_boxMaxAbs {B : Box} {z : ℝ} (hz : boxMem z B) :
    |z| ≤ (boxMaxAbs B : ℝ) := by
  unfold boxMaxAbs
  simp only [Rat.cast_max, Rat.cast_abs]
  rw [abs_le]
  constructor
  · have : -(max |(B.1 : ℝ)| |(B.2 : ℝ)|) ≤ -|(B.1 : ℝ)| := neg_le_neg (le_max_left _ _)
    linarith [hz.1, neg_abs_le (B.1 : ℝ)]
  · exact hz.2.trans ((le_abs_self _).trans (le_max_right _ _))

theorem boxDistZero_le_boxMaxAbs {B : Box} (hB : B.1 ≤ B.2) :
    boxDistZero B ≤ boxMaxAbs B := by
  have h1 := boxDistZero_le_abs (B := B) (z := (B.1 : ℝ)) ⟨le_rfl, by exact_mod_cast hB⟩
  have h2 := abs_le_boxMaxAbs (B := B) (z := (B.1 : ℝ)) ⟨le_rfl, by exact_mod_cast hB⟩
  exact_mod_cast h1.trans h2

theorem boxDistZero_mono {B' B : Box} (hsub : boxSub B' B) :
    boxDistZero B ≤ boxDistZero B' := by
  unfold boxDistZero
  exact max_le_max (max_le_max hsub.1 (neg_le_neg hsub.2)) le_rfl

theorem boxMaxAbs_mono {B' B : Box} (hB' : B'.1 ≤ B'.2) (hsub : boxSub B' B) :
    boxMaxAbs B' ≤ boxMaxAbs B := by
  have h1 := abs_le_boxMaxAbs (B := B) (z := (B'.1 : ℝ))
    ⟨by exact_mod_cast hsub.1, by exact_mod_cast hB'.trans hsub.2⟩
  have h2 := abs_le_boxMaxAbs (B := B) (z := (B'.2 : ℝ))
    ⟨by exact_mod_cast hsub.1.trans hB', by exact_mod_cast hsub.2⟩
  unfold boxMaxAbs
  exact max_le (by exact_mod_cast h1) (by exact_mod_cast h2)

/-- **Bivariate Rational Partial-Derivative Certification (`LS-82` §4).**
Evaluates `Q`, `H_0`, and `H_1` on `I0 × I1`. Fails (`none`) if `0 ∈ evalBivBox q I0 I1`.
Otherwise sets `c_i = dist(0, J_i) / D^2`, `c = max(c_0, c_1)`, `axis = 1` if `c_0 < c_1`
else `0` (least maximizing axis), `C_i = maxAbs(J_i) / d^2`, `C = max(C_0, C_1)`, and
requires `0 < c` and `C ≤ 2 * c`. Note that the non-selected partial is permitted to
contain zero! -/
def bivCertify (p q : BivPoly) (I0 I1 : Box) : Option (Fin 2 × ℚ × ℚ) :=
  match signedBounds (evalBivBox q I0 I1) with
  | none => none
  | some (d, D) =>
    let w0 := evalBivBox (bivWronskian0 p q) I0 I1
    let w1 := evalBivBox (bivWronskian1 p q) I0 I1
    let c0 := boxDistZero w0 / D ^ 2
    let c1 := boxDistZero w1 / D ^ 2
    let axis : Fin 2 := if c0 < c1 then 1 else 0
    let c := max c0 c1
    let C := max (boxMaxAbs w0 / d ^ 2) (boxMaxAbs w1 / d ^ 2)
    if 0 < c ∧ C ≤ 2 * c then some (axis, c, C) else none

private lemma signedBounds_spec' {b : Box} {d D : ℚ} (h : signedBounds b = some (d, D))
    (hb : b.1 ≤ b.2) :
    0 < d ∧ d ≤ D ∧
    ((0 < b.1 ∧ d = b.1 ∧ D = b.2) ∨ (b.2 < 0 ∧ d = -b.2 ∧ D = -b.1)) := by
  unfold signedBounds at h
  split_ifs at h with h1 h2
  · cases h
    exact ⟨h1, hb, Or.inl ⟨h1, rfl, rfl⟩⟩
  · cases h
    exact ⟨by linarith, by linarith, Or.inr ⟨h2, rfl, rfl⟩⟩

private lemma signedBounds_mono' {b' b : Box} {d D : ℚ} (hb' : b'.1 ≤ b'.2) (hsub : boxSub b' b)
    (hs : signedBounds b = some (d, D)) :
    ∃ d' D', signedBounds b' = some (d', D') ∧ d ≤ d' ∧ D' ≤ D := by
  have hb : b.1 ≤ b.2 := hsub.1.trans (hb'.trans hsub.2)
  obtain ⟨_, _, hcase⟩ := signedBounds_spec' hs hb
  rcases hcase with ⟨hpos, rfl, rfl⟩ | ⟨hneg, rfl, rfl⟩
  · have hpos' : 0 < b'.1 := lt_of_lt_of_le hpos hsub.1
    refine ⟨b'.1, b'.2, ?_, hsub.1, hsub.2⟩
    simp [signedBounds, hpos']
  · have hneg' : b'.2 < 0 := lt_of_le_of_lt hsub.2 hneg
    have hnot : ¬ (0 < b'.1) := by linarith
    refine ⟨-b'.2, -b'.1, ?_, by linarith [hsub.2], by linarith [hsub.1]⟩
    simp [signedBounds, hnot, hneg']

/-- **Nested Future Stability of Multivariate Certification.**
Once `bivCertify p q I0 I1` succeeds with `(axis, c, C)`, it automatically succeeds on
EVERY nested subbox `I0' × I1' ⊆ I0 × I1` with improved bounds `c ≤ c'` and `C' ≤ C`
(and `C' ≤ 2 * c'`), without requiring any mutable cross-shell certificate cache. -/
theorem bivCertify_mono (p q : BivPoly) {I0' I0 I1' I1 : Box}
    {axis : Fin 2} {c C : ℚ}
    (h0' : I0'.1 ≤ I0'.2) (h1' : I1'.1 ≤ I1'.2)
    (hsub0 : boxSub I0' I0) (hsub1 : boxSub I1' I1)
    (hc : bivCertify p q I0 I1 = some (axis, c, C)) :
    ∃ axis' c' C', bivCertify p q I0' I1' = some (axis', c', C') ∧ c ≤ c' ∧ C' ≤ C := by
  have h0 : I0.1 ≤ I0.2 := hsub0.1.trans (h0'.trans hsub0.2)
  have h1 : I1.1 ≤ I1.2 := hsub1.1.trans (h1'.trans hsub1.2)
  unfold bivCertify at hc ⊢
  cases hq : signedBounds (evalBivBox q I0 I1) with
  | none => rw [hq] at hc; cases hc
  | some qB =>
    rw [hq] at hc
    dsimp only at hc
    by_cases hcond :
        0 < max (boxDistZero (evalBivBox (bivWronskian0 p q) I0 I1) / qB.2 ^ 2)
              (boxDistZero (evalBivBox (bivWronskian1 p q) I0 I1) / qB.2 ^ 2) ∧
        max (boxMaxAbs (evalBivBox (bivWronskian0 p q) I0 I1) / qB.1 ^ 2)
              (boxMaxAbs (evalBivBox (bivWronskian1 p q) I0 I1) / qB.1 ^ 2) ≤
          2 * max (boxDistZero (evalBivBox (bivWronskian0 p q) I0 I1) / qB.2 ^ 2)
              (boxDistZero (evalBivBox (bivWronskian1 p q) I0 I1) / qB.2 ^ 2)
    · rw [ite_eq_left hcond] at hc
      obtain ⟨hc_pos, hC_2c⟩ := hcond
      cases hc
      obtain ⟨d', D', hq', hd, hD⟩ :=
        signedBounds_mono' (evalBivBox_valid q h0' h1') (evalBivBox_mono q h0' h1' hsub0 hsub1) hq
      obtain ⟨hd0, hdD, _⟩ := signedBounds_spec' hq (evalBivBox_valid q h0 h1)
      obtain ⟨hd'0, hd'D', _⟩ := signedBounds_spec' hq' (evalBivBox_valid q h0' h1')
      have hD'pos : 0 < D' := lt_of_lt_of_le hd'0 hd'D'
      have hDsq : D' ^ 2 ≤ qB.2 ^ 2 := sq_le_sq.mpr (by
        rw [abs_of_pos hD'pos, abs_of_pos (lt_of_lt_of_le hd0 hdD)]; exact hD)
      have hdsq : qB.1 ^ 2 ≤ d' ^ 2 := sq_le_sq.mpr (by
        rw [abs_of_pos hd0, abs_of_pos hd'0]; exact hd)
      have hw0_sub := evalBivBox_mono (bivWronskian0 p q) h0' h1' hsub0 hsub1
      have hw1_sub := evalBivBox_mono (bivWronskian1 p q) h0' h1' hsub0 hsub1
      have hw0'_val := evalBivBox_valid (bivWronskian0 p q) h0' h1'
      have hw1'_val := evalBivBox_valid (bivWronskian1 p q) h0' h1'
      have hc0_le : boxDistZero (evalBivBox (bivWronskian0 p q) I0 I1) / qB.2 ^ 2 ≤
          boxDistZero (evalBivBox (bivWronskian0 p q) I0' I1') / D' ^ 2 :=
        div_le_div₀ (boxDistZero_nonneg _) (boxDistZero_mono hw0_sub) (sq_pos_of_pos hD'pos) hDsq
      have hc1_le : boxDistZero (evalBivBox (bivWronskian1 p q) I0 I1) / qB.2 ^ 2 ≤
          boxDistZero (evalBivBox (bivWronskian1 p q) I0' I1') / D' ^ 2 :=
        div_le_div₀ (boxDistZero_nonneg _) (boxDistZero_mono hw1_sub) (sq_pos_of_pos hD'pos) hDsq
      have hC0_le : boxMaxAbs (evalBivBox (bivWronskian0 p q) I0' I1') / d' ^ 2 ≤
          boxMaxAbs (evalBivBox (bivWronskian0 p q) I0 I1) / qB.1 ^ 2 :=
        div_le_div₀ (boxMaxAbs_nonneg _) (boxMaxAbs_mono hw0'_val hw0_sub) (sq_pos_of_pos hd0) hdsq
      have hC1_le : boxMaxAbs (evalBivBox (bivWronskian1 p q) I0' I1') / d' ^ 2 ≤
          boxMaxAbs (evalBivBox (bivWronskian1 p q) I0 I1) / qB.1 ^ 2 :=
        div_le_div₀ (boxMaxAbs_nonneg _) (boxMaxAbs_mono hw1'_val hw1_sub) (sq_pos_of_pos hd0) hdsq
      have hc_le : max (boxDistZero (evalBivBox (bivWronskian0 p q) I0 I1) / qB.2 ^ 2)
            (boxDistZero (evalBivBox (bivWronskian1 p q) I0 I1) / qB.2 ^ 2) ≤
          max (boxDistZero (evalBivBox (bivWronskian0 p q) I0' I1') / D' ^ 2)
            (boxDistZero (evalBivBox (bivWronskian1 p q) I0' I1') / D' ^ 2) :=
        max_le_max hc0_le hc1_le
      have hC_le : max (boxMaxAbs (evalBivBox (bivWronskian0 p q) I0' I1') / d' ^ 2)
            (boxMaxAbs (evalBivBox (bivWronskian1 p q) I0' I1') / d' ^ 2) ≤
          max (boxMaxAbs (evalBivBox (bivWronskian0 p q) I0 I1) / qB.1 ^ 2)
            (boxMaxAbs (evalBivBox (bivWronskian1 p q) I0 I1) / qB.1 ^ 2) :=
        max_le_max hC0_le hC1_le
      rw [hq']
      dsimp only
      have hcond' : 0 < max (boxDistZero (evalBivBox (bivWronskian0 p q) I0' I1') / D' ^ 2)
            (boxDistZero (evalBivBox (bivWronskian1 p q) I0' I1') / D' ^ 2) ∧
          max (boxMaxAbs (evalBivBox (bivWronskian0 p q) I0' I1') / d' ^ 2)
            (boxMaxAbs (evalBivBox (bivWronskian1 p q) I0' I1') / d' ^ 2) ≤
          2 * max (boxDistZero (evalBivBox (bivWronskian0 p q) I0' I1') / D' ^ 2)
            (boxDistZero (evalBivBox (bivWronskian1 p q) I0' I1') / D' ^ 2) :=
        ⟨lt_of_lt_of_le hc_pos hc_le, by linarith⟩
      rw [ite_eq_left hcond']
      exact ⟨_, _, _, rfl, hc_le, hC_le⟩
    · rw [ite_eq_right hcond] at hc
      cases hc

/-- **Calculus / Mean Value Theorem Specification of `bivCertify`.**
On a certified rectangle `I0 × I1`:
1. `0 < c ≤ C ≤ 2 * c`;
2. `Q(x, y) ≠ 0` everywhere on `I0 × I1`;
3. `|R(x₂, y₂) - R(x₁, y₁)| ≤ C * (|x₂ - x₁| + |y₂ - y₁|)` for all `(x_k, y_k) ∈ I0 × I1`
   (giving dimension-free width bounds on the `ℓ_1` completion simplex!);
4. Along the certified `axis ∈ {0, 1}`, `|R|`-separation is at least `c` times coordinate
   displacement (`c * |x₂ - x₁| ≤ |R(x₂, y) - R(x₁, y)|` when `axis = 0`, and
   `c * |y₂ - y₁| ≤ |R(x, y₂) - R(x, y₁)|` when `axis = 1`). -/
theorem bivCertify_spec (p q : BivPoly) {I0 I1 : Box} {axis : Fin 2} {c C : ℚ}
    (h0 : I0.1 ≤ I0.2) (h1 : I1.1 ≤ I1.2)
    (hc : bivCertify p q I0 I1 = some (axis, c, C)) :
    0 < c ∧ c ≤ C ∧ C ≤ 2 * c ∧
    (∀ x y, boxMem x I0 → boxMem y I1 → evalBivR q x y ≠ 0) ∧
    (∀ x₁ y₁ x₂ y₂, boxMem x₁ I0 → boxMem y₁ I1 → boxMem x₂ I0 → boxMem y₂ I1 →
      |evalBivRatR p q x₂ y₂ - evalBivRatR p q x₁ y₁| ≤
        (C : ℝ) * (|x₂ - x₁| + |y₂ - y₁|)) ∧
    (if axis = 0 then
      ∀ x₁ x₂ y, boxMem x₁ I0 → boxMem x₂ I0 → boxMem y I1 →
        (c : ℝ) * |x₂ - x₁| ≤ |evalBivRatR p q x₂ y - evalBivRatR p q x₁ y|
     else
      ∀ x y₁ y₂, boxMem x I0 → boxMem y₁ I1 → boxMem y₂ I1 →
        (c : ℝ) * |y₂ - y₁| ≤ |evalBivRatR p q x y₂ - evalBivRatR p q x y₁|) := by
  unfold bivCertify at hc
  cases hq : signedBounds (evalBivBox q I0 I1) with
  | none => rw [hq] at hc; cases hc
  | some qB =>
    rw [hq] at hc
    dsimp only at hc
    by_cases hcond :
        0 < max (boxDistZero (evalBivBox (bivWronskian0 p q) I0 I1) / qB.2 ^ 2)
              (boxDistZero (evalBivBox (bivWronskian1 p q) I0 I1) / qB.2 ^ 2) ∧
        max (boxMaxAbs (evalBivBox (bivWronskian0 p q) I0 I1) / qB.1 ^ 2)
              (boxMaxAbs (evalBivBox (bivWronskian1 p q) I0 I1) / qB.1 ^ 2) ≤
          2 * max (boxDistZero (evalBivBox (bivWronskian0 p q) I0 I1) / qB.2 ^ 2)
              (boxDistZero (evalBivBox (bivWronskian1 p q) I0 I1) / qB.2 ^ 2)
    swap
    · rw [ite_eq_right hcond] at hc
      cases hc
    rw [ite_eq_left hcond] at hc
    obtain ⟨hc_pos, hC_2c⟩ := hcond
    cases hc
    obtain ⟨hd0, hdD, hqcase⟩ := signedBounds_spec' hq (evalBivBox_valid q h0 h1)
    have hDpos : 0 < qB.2 := lt_of_lt_of_le hd0 hdD
    have hd0R : (0 : ℝ) < (qB.1 : ℝ) := by exact_mod_cast hd0
    have hD0R : (0 : ℝ) < (qB.2 : ℝ) := by exact_mod_cast hDpos
    let w0 := evalBivBox (bivWronskian0 p q) I0 I1
    let w1 := evalBivBox (bivWronskian1 p q) I0 I1
    have hw0_val : w0.1 ≤ w0.2 := evalBivBox_valid (bivWronskian0 p q) h0 h1
    have hw1_val : w1.1 ≤ w1.2 := evalBivBox_valid (bivWronskian1 p q) h0 h1
    have hc_le_C : max (boxDistZero w0 / qB.2 ^ 2) (boxDistZero w1 / qB.2 ^ 2) ≤
        max (boxMaxAbs w0 / qB.1 ^ 2) (boxMaxAbs w1 / qB.1 ^ 2) := by
      have hdsq : qB.1 ^ 2 ≤ qB.2 ^ 2 := sq_le_sq.mpr (by
        rw [abs_of_pos hd0, abs_of_pos hDpos]; exact hdD)
      exact max_le_max
        (div_le_div₀ (boxMaxAbs_nonneg w0) (boxDistZero_le_boxMaxAbs hw0_val)
          (sq_pos_of_pos hd0) hdsq)
        (div_le_div₀ (boxMaxAbs_nonneg w1) (boxDistZero_le_boxMaxAbs hw1_val)
          (sq_pos_of_pos hd0) hdsq)
    have hq_bounds (x y : ℝ) (hx : boxMem x I0) (hy : boxMem y I1) :
        (qB.1 : ℝ) ≤ |evalBivR q x y| ∧ |evalBivR q x y| ≤ (qB.2 : ℝ) := by
      have hm := evalBivBox_mem q hx hy
      rcases hqcase with ⟨hpos, hd, hD⟩ | ⟨hneg, hd, hD⟩
      · have hxpos : 0 < evalBivR q x y := lt_of_lt_of_le (by exact_mod_cast hpos) hm.1
        rw [abs_of_pos hxpos, hd, hD]; exact hm
      · have hxneg : evalBivR q x y < 0 := lt_of_le_of_lt hm.2 (by exact_mod_cast hneg)
        rw [abs_of_neg hxneg, hd, hD]; push_cast
        exact ⟨by linarith [hm.2], by linarith [hm.1]⟩
    have hq_ne (x y : ℝ) (hx : boxMem x I0) (hy : boxMem y I1) : evalBivR q x y ≠ 0 := by
      intro hz
      have h1' := (hq_bounds x y hx hy).1
      rw [hz, abs_zero] at h1'
      linarith
    have hq_sq (x y : ℝ) (hx : boxMem x I0) (hy : boxMem y I1) :
        (qB.1 : ℝ) ^ 2 ≤ evalBivR q x y ^ 2 ∧ evalBivR q x y ^ 2 ≤ (qB.2 : ℝ) ^ 2 := by
      obtain ⟨hb1, hb2⟩ := hq_bounds x y hx hy
      rw [← sq_abs (evalBivR q x y)]
      exact ⟨sq_le_sq.mpr (by rw [abs_of_pos hd0R, abs_abs]; exact hb1),
             sq_le_sq.mpr (by rw [abs_abs, abs_of_pos hD0R]; exact hb2)⟩
    set Cval : ℚ := max (boxMaxAbs w0 / qB.1 ^ 2) (boxMaxAbs w1 / qB.1 ^ 2)
    set c0 : ℚ := boxDistZero w0 / qB.2 ^ 2
    set c1 : ℚ := boxDistZero w1 / qB.2 ^ 2
    set cval : ℚ := max c0 c1
    -- 1D MVT along axis 0
    have mvt0_ord (x₁ x₂ y : ℝ) (hx₁ : boxMem x₁ I0) (hx₂ : boxMem x₂ I0) (hy : boxMem y I1)
        (hlt : x₁ < x₂) :
        ∃ ξ ∈ Set.Ioo x₁ x₂,
          evalBivR (bivWronskian0 p q) ξ y / evalBivR q ξ y ^ 2 =
            (evalBivRatR p q x₂ y - evalBivRatR p q x₁ y) / (x₂ - x₁) := by
      have hsub : Set.Icc x₁ x₂ ⊆ Set.Icc (I0.1 : ℝ) (I0.2 : ℝ) := fun t ht =>
        ⟨hx₁.1.trans ht.1, ht.2.trans hx₂.2⟩
      have hcont : ContinuousOn (fun t => evalBivRatR p q t y) (Set.Icc x₁ x₂) := fun t ht =>
        (hasDerivAt_evalBivRatR_fst p q t y (hq_ne t y (hsub ht) hy)).continuousAt.continuousWithinAt
      have hderiv : ∀ t ∈ Set.Ioo x₁ x₂, HasDerivAt (fun s => evalBivRatR p q s y)
          (evalBivR (bivWronskian0 p q) t y / evalBivR q t y ^ 2) t :=
        fun t ht => hasDerivAt_evalBivRatR_fst p q t y (hq_ne t y (hsub ⟨ht.1.le, ht.2.le⟩) hy)
      exact exists_hasDerivAt_eq_slope (fun s => evalBivRatR p q s y) _ hlt hcont hderiv
    -- 1D MVT along axis 1
    have mvt1_ord (x y₁ y₂ : ℝ) (hx : boxMem x I0) (hy₁ : boxMem y₁ I1) (hy₂ : boxMem y₂ I1)
        (hlt : y₁ < y₂) :
        ∃ ξ ∈ Set.Ioo y₁ y₂,
          evalBivR (bivWronskian1 p q) x ξ / evalBivR q x ξ ^ 2 =
            (evalBivRatR p q x y₂ - evalBivRatR p q x y₁) / (y₂ - y₁) := by
      have hsub : Set.Icc y₁ y₂ ⊆ Set.Icc (I1.1 : ℝ) (I1.2 : ℝ) := fun t ht =>
        ⟨hy₁.1.trans ht.1, ht.2.trans hy₂.2⟩
      have hcont : ContinuousOn (fun t => evalBivRatR p q x t) (Set.Icc y₁ y₂) := fun t ht =>
        (hasDerivAt_evalBivRatR_snd p q x t (hq_ne x t hx (hsub ht))).continuousAt.continuousWithinAt
      have hderiv : ∀ t ∈ Set.Ioo y₁ y₂, HasDerivAt (fun s => evalBivRatR p q x s)
          (evalBivR (bivWronskian1 p q) x t / evalBivR q x t ^ 2) t :=
        fun t ht => hasDerivAt_evalBivRatR_snd p q x t (hq_ne x t hx (hsub ⟨ht.1.le, ht.2.le⟩))
      exact exists_hasDerivAt_eq_slope (fun s => evalBivRatR p q x s) _ hlt hcont hderiv
    have step0_bounds (x₁ x₂ y : ℝ) (hx₁ : boxMem x₁ I0) (hx₂ : boxMem x₂ I0) (hy : boxMem y I1) :
        (c0 : ℝ) * |x₂ - x₁| ≤ |evalBivRatR p q x₂ y - evalBivRatR p q x₁ y| ∧
        |evalBivRatR p q x₂ y - evalBivRatR p q x₁ y| ≤ (Cval : ℝ) * |x₂ - x₁| := by
      have ord (u v : ℝ) (hu : boxMem u I0) (hv : boxMem v I0) (huv : u < v) :
          (c0 : ℝ) * (v - u) ≤ |evalBivRatR p q v y - evalBivRatR p q u y| ∧
          |evalBivRatR p q v y - evalBivRatR p q u y| ≤ (Cval : ℝ) * (v - u) := by
        obtain ⟨ξ, hξ, hslope⟩ := mvt0_ord u v y hu hv hy huv
        have hξ0 : boxMem ξ I0 := ⟨hu.1.trans hξ.1.le, hξ.2.le.trans hv.2⟩
        have hwξ := evalBivBox_mem (bivWronskian0 p q) hξ0 hy
        have hqξ := hq_sq ξ y hξ0 hy
        have hqξ_pos : 0 < evalBivR q ξ y ^ 2 := lt_of_lt_of_le (sq_pos_of_pos hd0R) hqξ.1
        have habs_slope : |evalBivR (bivWronskian0 p q) ξ y| / evalBivR q ξ y ^ 2 =
            |evalBivRatR p q v y - evalBivRatR p q u y| / (v - u) := by
          have := congrArg abs hslope
          rwa [abs_div, abs_div, abs_of_pos hqξ_pos, abs_of_pos (sub_pos.mpr huv)] at this
        have hlow : (c0 : ℝ) ≤ |evalBivR (bivWronskian0 p q) ξ y| / evalBivR q ξ y ^ 2 := by
          unfold c0; push_cast
          exact div_le_div₀ (abs_nonneg _) (boxDistZero_le_abs hwξ) hqξ_pos hqξ.2
        have hhigh : |evalBivR (bivWronskian0 p q) ξ y| / evalBivR q ξ y ^ 2 ≤ (Cval : ℝ) := by
          refine (div_le_div₀ (by exact_mod_cast boxMaxAbs_nonneg w0) (abs_le_boxMaxAbs hwξ)
            (sq_pos_of_pos hd0R) hqξ.1).trans ?_
          unfold Cval; push_cast; exact le_max_left _ _
        rw [habs_slope, le_div_iff₀ (sub_pos.mpr huv)] at hlow
        rw [habs_slope, div_le_iff₀ (sub_pos.mpr huv)] at hhigh
        exact ⟨hlow, hhigh⟩
      rcases lt_trichotomy x₁ x₂ with hlt | rfl | hgt
      · simpa [abs_of_pos (sub_pos.mpr hlt)] using ord x₁ x₂ hx₁ hx₂ hlt
      · simp
      · obtain ⟨hL, hU⟩ := ord x₂ x₁ hx₂ hx₁ hgt
        rw [abs_sub_comm (evalBivRatR p q x₁ y)] at hL hU
        have habs : |x₂ - x₁| = x₁ - x₂ := by
          rw [abs_sub_comm, abs_of_pos (sub_pos.mpr hgt)]
        rw [habs]; exact ⟨hL, hU⟩
    have step1_bounds (x y₁ y₂ : ℝ) (hx : boxMem x I0) (hy₁ : boxMem y₁ I1) (hy₂ : boxMem y₂ I1) :
        (c1 : ℝ) * |y₂ - y₁| ≤ |evalBivRatR p q x y₂ - evalBivRatR p q x y₁| ∧
        |evalBivRatR p q x y₂ - evalBivRatR p q x y₁| ≤ (Cval : ℝ) * |y₂ - y₁| := by
      have ord (u v : ℝ) (hu : boxMem u I1) (hv : boxMem v I1) (huv : u < v) :
          (c1 : ℝ) * (v - u) ≤ |evalBivRatR p q x v - evalBivRatR p q x u| ∧
          |evalBivRatR p q x v - evalBivRatR p q x u| ≤ (Cval : ℝ) * (v - u) := by
        obtain ⟨ξ, hξ, hslope⟩ := mvt1_ord x u v hx hu hv huv
        have hξ1 : boxMem ξ I1 := ⟨hu.1.trans hξ.1.le, hξ.2.le.trans hv.2⟩
        have hwξ := evalBivBox_mem (bivWronskian1 p q) hx hξ1
        have hqξ := hq_sq x ξ hx hξ1
        have hqξ_pos : 0 < evalBivR q x ξ ^ 2 := lt_of_lt_of_le (sq_pos_of_pos hd0R) hqξ.1
        have habs_slope : |evalBivR (bivWronskian1 p q) x ξ| / evalBivR q x ξ ^ 2 =
            |evalBivRatR p q x v - evalBivRatR p q x u| / (v - u) := by
          have := congrArg abs hslope
          rwa [abs_div, abs_div, abs_of_pos hqξ_pos, abs_of_pos (sub_pos.mpr huv)] at this
        have hlow : (c1 : ℝ) ≤ |evalBivR (bivWronskian1 p q) x ξ| / evalBivR q x ξ ^ 2 := by
          unfold c1; push_cast
          exact div_le_div₀ (abs_nonneg _) (boxDistZero_le_abs hwξ) hqξ_pos hqξ.2
        have hhigh : |evalBivR (bivWronskian1 p q) x ξ| / evalBivR q x ξ ^ 2 ≤ (Cval : ℝ) := by
          refine (div_le_div₀ (by exact_mod_cast boxMaxAbs_nonneg w1) (abs_le_boxMaxAbs hwξ)
            (sq_pos_of_pos hd0R) hqξ.1).trans ?_
          unfold Cval; push_cast; exact le_max_right _ _
        rw [habs_slope, le_div_iff₀ (sub_pos.mpr huv)] at hlow
        rw [habs_slope, div_le_iff₀ (sub_pos.mpr huv)] at hhigh
        exact ⟨hlow, hhigh⟩
      rcases lt_trichotomy y₁ y₂ with hlt | rfl | hgt
      · simpa [abs_of_pos (sub_pos.mpr hlt)] using ord y₁ y₂ hy₁ hy₂ hlt
      · simp
      · obtain ⟨hL, hU⟩ := ord y₂ y₁ hy₂ hy₁ hgt
        rw [abs_sub_comm (evalBivRatR p q x y₁)] at hL hU
        have habs : |y₂ - y₁| = y₁ - y₂ := by
          rw [abs_sub_comm, abs_of_pos (sub_pos.mpr hgt)]
        rw [habs]; exact ⟨hL, hU⟩
    refine ⟨hc_pos, hc_le_C, hC_2c, hq_ne, ?_, ?_⟩
    · intro x₁ y₁ x₂ y₂ hx₁ hy₁ hx₂ hy₂
      have hsplit : evalBivRatR p q x₂ y₂ - evalBivRatR p q x₁ y₁ =
          (evalBivRatR p q x₂ y₂ - evalBivRatR p q x₂ y₁) +
          (evalBivRatR p q x₂ y₁ - evalBivRatR p q x₁ y₁) := by ring
      rw [hsplit]
      refine (abs_add_le _ _).trans ?_
      have hb0 := (step0_bounds x₁ x₂ y₁ hx₁ hx₂ hy₁).2
      have hb1 := (step1_bounds x₂ y₁ y₂ hx₂ hy₁ hy₂).2
      linarith
    · by_cases hlt : c0 < c1
      · have hax : (if c0 < c1 then (1 : Fin 2) else 0) = 1 := ite_eq_left hlt
        have hc_eq : cval = c1 := max_eq_right hlt.le
        rw [hax, ite_eq_right (by decide : ¬ ((1 : Fin 2) = 0)), hc_eq]
        intro x y₁ y₂ hx hy₁ hy₂
        exact (step1_bounds x y₁ y₂ hx hy₁ hy₂).1
      · have hax : (if c0 < c1 then (1 : Fin 2) else 0) = 0 := ite_eq_right hlt
        have hc_eq : cval = c0 := max_eq_left (not_lt.mp hlt)
        rw [hax, ite_eq_left (rfl : (0 : Fin 2) = 0), hc_eq]
        intro x₁ x₂ y hx₁ hx₂ hy
        exact (step0_bounds x₁ x₂ y hx₁ hx₂ hy).1

/-! ### 4. Candidate permutations (`3 ≤ width r`), simplex image boxes, and guard margin -/

theorem width_ge_three {r : ℕ} (hr : 729 ≤ r) : 3 ≤ width r := by
  have h9 : 9 ≤ Nat.nthRoot 3 r := (Nat.le_nthRoot_iff (by decide : 3 ≠ 0)).mpr (by omega)
  unfold width K
  omega

/-- Candidate branch 0 (`LS-82` §4): places active `axis ∈ {0, 1}` at slot offset `0` (`m`),
inactive spare label `2` at slot offset `1` (`m + 2`), the other active label `1 - axis`
at slot offset `2` (`m + 4`), and every label `t ≥ 3` at slot offset `t`. -/
def fieldCand0 (axis : Fin 2) {r : ℕ} (hw : 3 ≤ width r) : P r :=
  if axis = 0 then
    Equiv.swap ⟨1, by omega⟩ ⟨2, by omega⟩
  else
    Equiv.swap ⟨1, by omega⟩ ⟨2, by omega⟩ * Equiv.swap ⟨0, by omega⟩ ⟨1, by omega⟩

/-- Candidate branch 1 (`LS-82` §4): swaps the first two slot assignments of `fieldCand0`,
placing inactive spare label `2` at slot offset `0` (`m`), active `axis ∈ {0, 1}` at
slot offset `1` (`m + 2`), and keeping the other active label FIXED at slot offset `2`
(`m + 4`) and every label `t ≥ 3` at slot offset `t`. -/
def fieldCand1 (axis : Fin 2) {r : ℕ} (hw : 3 ≤ width r) : P r :=
  Equiv.swap ⟨0, by omega⟩ ⟨1, by omega⟩ * fieldCand0 axis hw

private lemma perm_mul_symm {r : ℕ} (a b : P r) (t : Fin (width r)) :
    (a * b).symm t = b.symm (a.symm t) := by
  apply (a * b).injective
  simp [Equiv.Perm.mul_apply]

theorem fieldCand0_symm_slots {r : ℕ} (hw : 3 ≤ width r) :
    ((fieldCand0 0 hw).symm ⟨0, by omega⟩).val = 0 ∧
    ((fieldCand0 0 hw).symm ⟨1, by omega⟩).val = 2 ∧
    ((fieldCand0 0 hw).symm ⟨2, by omega⟩).val = 1 ∧
    ((fieldCand0 1 hw).symm ⟨0, by omega⟩).val = 1 ∧
    ((fieldCand0 1 hw).symm ⟨1, by omega⟩).val = 2 ∧
    ((fieldCand0 1 hw).symm ⟨2, by omega⟩).val = 0 := by
  have ne01 : (⟨0, by omega⟩ : Fin (width r)) ≠ ⟨1, by omega⟩ := fun e => by cases e
  have ne02 : (⟨0, by omega⟩ : Fin (width r)) ≠ ⟨2, by omega⟩ := fun e => by cases e
  have ne12 : (⟨1, by omega⟩ : Fin (width r)) ≠ ⟨2, by omega⟩ := fun e => by cases e
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · simp [fieldCand0, Equiv.swap_apply_of_ne_of_ne ne01 ne02]
  · simp [fieldCand0]
  · simp [fieldCand0]
  · unfold fieldCand0
    rw [ite_eq_right (by decide : ¬ ((1 : Fin 2) = 0)), perm_mul_symm]
    simp [Equiv.swap_apply_of_ne_of_ne ne01 ne02]
  · unfold fieldCand0
    rw [ite_eq_right (by decide : ¬ ((1 : Fin 2) = 0)), perm_mul_symm]
    simp [Equiv.swap_apply_of_ne_of_ne ne02.symm ne12.symm]
  · unfold fieldCand0
    rw [ite_eq_right (by decide : ¬ ((1 : Fin 2) = 0)), perm_mul_symm]
    simp

theorem fieldCand1_symm_slots {r : ℕ} (hw : 3 ≤ width r) :
    ((fieldCand1 0 hw).symm ⟨0, by omega⟩).val = 2 ∧
    ((fieldCand1 0 hw).symm ⟨1, by omega⟩).val = 0 ∧
    ((fieldCand1 0 hw).symm ⟨2, by omega⟩).val = 1 ∧
    ((fieldCand1 1 hw).symm ⟨0, by omega⟩).val = 2 ∧
    ((fieldCand1 1 hw).symm ⟨1, by omega⟩).val = 1 ∧
    ((fieldCand1 1 hw).symm ⟨2, by omega⟩).val = 0 := by
  obtain ⟨h00, h01, h02, h10, h11, h12⟩ := fieldCand0_symm_slots hw
  have ne20 : (⟨2, by omega⟩ : Fin (width r)) ≠ ⟨0, by omega⟩ := fun e => by cases e
  have ne21 : (⟨2, by omega⟩ : Fin (width r)) ≠ ⟨1, by omega⟩ := fun e => by cases e
  have hmul (ax : Fin 2) (t : Fin (width r)) :
      (fieldCand1 ax hw).symm t =
        (fieldCand0 ax hw).symm (Equiv.swap ⟨0, by omega⟩ ⟨1, by omega⟩ t) := by
    unfold fieldCand1
    rw [perm_mul_symm, Equiv.symm_swap]
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · rw [hmul]; simpa using h01
  · rw [hmul]; simpa using h00
  · rw [hmul, Equiv.swap_apply_of_ne_of_ne ne20 ne21]; exact h02
  · rw [hmul]; simpa using h11
  · rw [hmul]; simpa using h10
  · rw [hmul, Equiv.swap_apply_of_ne_of_ne ne20 ne21]; exact h12

theorem fieldCand0_symm_ge3 (axis : Fin 2) {r : ℕ} (hw : 3 ≤ width r)
    {u : ℕ} (hu3 : 3 ≤ u) (huw : u < width r) :
    ((fieldCand0 axis hw).symm ⟨u, huw⟩).val = u := by
  have ne0 : (⟨u, huw⟩ : Fin (width r)) ≠ ⟨0, by omega⟩ := fun e => by
    have := congrArg Fin.val e; dsimp at this; omega
  have ne1 : (⟨u, huw⟩ : Fin (width r)) ≠ ⟨1, by omega⟩ := fun e => by
    have := congrArg Fin.val e; dsimp at this; omega
  have ne2 : (⟨u, huw⟩ : Fin (width r)) ≠ ⟨2, by omega⟩ := fun e => by
    have := congrArg Fin.val e; dsimp at this; omega
  fin_cases axis
  · simp [fieldCand0, Equiv.swap_apply_of_ne_of_ne ne1 ne2]
  · simp only [Fin.mk_one]
    unfold fieldCand0
    rw [ite_eq_right (by decide : ¬ ((1 : Fin 2) = 0)), perm_mul_symm]
    simp [Equiv.swap_apply_of_ne_of_ne ne1 ne2, Equiv.swap_apply_of_ne_of_ne ne0 ne1]

theorem fieldCand1_symm_ge3 (axis : Fin 2) {r : ℕ} (hw : 3 ≤ width r)
    {u : ℕ} (hu3 : 3 ≤ u) (huw : u < width r) :
    ((fieldCand1 axis hw).symm ⟨u, huw⟩).val = u := by
  have ne0 : (⟨u, huw⟩ : Fin (width r)) ≠ ⟨0, by omega⟩ := fun e => by
    have := congrArg Fin.val e; dsimp at this; omega
  have ne1 : (⟨u, huw⟩ : Fin (width r)) ≠ ⟨1, by omega⟩ := fun e => by
    have := congrArg Fin.val e; dsimp at this; omega
  have hmul : (fieldCand1 axis hw).symm ⟨u, huw⟩ =
      (fieldCand0 axis hw).symm (Equiv.swap ⟨0, by omega⟩ ⟨1, by omega⟩ ⟨u, huw⟩) := by
    unfold fieldCand1
    rw [perm_mul_symm, Equiv.symm_swap]
  rw [hmul, Equiv.swap_apply_of_ne_of_ne ne0 ne1]
  exact fieldCand0_symm_ge3 axis hw hu3 huw

/-- Disclosed `(S_0, S_1)` pairs at the end of block `[m, m + 2w)` for `fieldCand0` and `fieldCand1`. -/
def childSums0 (S0 S1 : ℚ) (m : ℕ) (axis : Fin 2) : ℚ × ℚ :=
  if axis = 0 then (S0 + weightQ m, S1 + weightQ (m + 4))
  else (S0 + weightQ (m + 4), S1 + weightQ m)

def childSums1 (S0 S1 : ℚ) (m : ℕ) (axis : Fin 2) : ℚ × ℚ :=
  if axis = 0 then (S0 + weightQ (m + 2), S1 + weightQ (m + 4))
  else (S0 + weightQ (m + 4), S1 + weightQ (m + 2))

/-- Closed parent and child image enclosures `[R(center) ± C * radius]` using the `ℓ_1`
completion simplex radius (`LS-82` §4). -/
def bivParentImg (p q : BivPoly) (S0 S1 : ℚ) (m : ℕ) (C : ℚ) : Box :=
  let y := evalBivRatQ p q S0 S1
  let rad := C * tailQ m
  (y - rad, y + rad)

def bivChildImg (p q : BivPoly) (S : ℚ × ℚ) (m w : ℕ) (C : ℚ) : Box :=
  let y := evalBivRatQ p q S.1 S.2
  let rad := C * tailQ (m + 2 * w)
  (y - rad, y + rad)

/-- Denominator cap scale `A = max 1 (4 * C)` and cap `M_m = ⌊(A * a_m)^(-1/2)⌋` (`LS-82` §4). -/
def fieldScale (C : ℚ) : ℚ := max 1 (4 * C)

def fieldCap (C : ℚ) (m : ℕ) : ℕ := Nat.sqrt ⌊(1 : ℚ) / (fieldScale C * weightQ m)⌋₊

/-- Exact branch choice (`false` = `fieldCand0`, `true` = `fieldCand1`, ties favor `fieldCand0`). -/
def fieldGuardDecision (p q : BivPoly) (S0 S1 : ℚ) (m w : ℕ)
    (axis : Fin 2) (c C : ℚ) : Bool :=
  let g := guardMargin c m
  let Q := fieldCap C m
  let PImg := bivParentImg p q S0 S1 m C
  let z := findThreat (PImg.1 - g) (PImg.2 + g) Q
  let B0 := bivChildImg p q (childSums0 S0 S1 m axis) m w C
  let B1 := bivChildImg p q (childSums1 S0 S1 m axis) m w C
  chooseBranch z B0 B1

/-- Completion simplex predicate for `(W_0, W_1)` relative to `(S0, S1)` and tail `U`. -/
def inBivSimplex (W0 W1 : ℝ) (S0 S1 U : ℚ) : Prop :=
  (S0 : ℝ) ≤ W0 ∧ (S1 : ℝ) ≤ W1 ∧ (W0 - (S0 : ℝ)) + (W1 - (S1 : ℝ)) ≤ (U : ℝ)

theorem inBivSimplex_boxMem {W0 W1 : ℝ} {S0 S1 U : ℚ} (h : inBivSimplex W0 W1 S0 S1 U) :
    boxMem W0 (S0, S0 + U) ∧ boxMem W1 (S1, S1 + U) := by
  obtain ⟨h0, h1, hsum⟩ := h
  unfold boxMem
  push_cast
  exact ⟨⟨h0, by linarith⟩, ⟨h1, by linarith⟩⟩

/-- **Single-Step Multivariate Rational Guard Theorem (`LS-82` §4).**
If `bivCertify p q [S0, S0 + tailQ m] [S1, S1 + tailQ m] = some (axis, c, C)` at an odd
slot `m ≥ 1` with `w ≥ 3` (providing inactive spare label `2`), and `(W0, W1)` lies in the
completion simplex of the child branch selected by `fieldGuardDecision`, then EVERY rational
`a / q_den` (`1 ≤ q_den ≤ fieldCap C m`, reduced or unreduced) satisfies the strict margin
`|R(W0, W1) - a / q_den| > c * weightQ m / 4`. -/
theorem biv_guard_step_margin (p q : BivPoly) (S0 S1 : ℚ) {m w : ℕ}
    (hm : 0 < m) (hw : 3 ≤ w) {axis : Fin 2} {c C : ℚ}
    (hc : bivCertify p q (S0, S0 + tailQ m) (S1, S1 + tailQ m) = some (axis, c, C))
    {W0 W1 : ℝ}
    (hW : let S := if fieldGuardDecision p q S0 S1 m w axis c C
                   then childSums1 S0 S1 m axis else childSums0 S0 S1 m axis
          inBivSimplex W0 W1 S.1 S.2 (tailQ (m + 2 * w)))
    (a : ℤ) {q_den : ℕ} (hq1 : 1 ≤ q_den) (hqQ : q_den ≤ fieldCap C m) :
    (guardMargin c m : ℝ) < |evalBivRatR p q W0 W1 - (a : ℝ) / (q_den : ℝ)| := by
  dsimp only at hW
  let I0 : Box := (S0, S0 + tailQ m)
  let I1 : Box := (S1, S1 + tailQ m)
  have hUm : 0 < tailQ m := tailQ_pos hm
  have hUmw : 0 < tailQ (m + 2 * w) := tailQ_pos (by omega)
  have h0 : I0.1 ≤ I0.2 := by dsimp [I0]; linarith
  have h1 : I1.1 ≤ I1.2 := by dsimp [I1]; linarith
  obtain ⟨hc_pos, hc_le_C, hC_2c, _, hLip, hAx⟩ := bivCertify_spec p q h0 h1 hc
  have hC_pos : 0 < C := lt_of_lt_of_le hc_pos hc_le_C
  let g := guardMargin c m
  let Q := fieldCap C m
  let PImg := bivParentImg p q S0 S1 m C
  let S_0 := childSums0 S0 S1 m axis
  let S_1 := childSums1 S0 S1 m axis
  let B0 := bivChildImg p q S_0 m w C
  let B1 := bivChildImg p q S_1 m w C
  have hQpos : 0 < Q := lt_of_lt_of_le hq1 hqQ
  -- Step-down tail inequalities for `w ≥ 3`
  have hwm : 0 < weightQ m := weightQ_pos hm
  have hwm2 : 0 < weightQ (m + 2) := weightQ_pos (by omega)
  have hwm4 : 0 < weightQ (m + 4) := weightQ_pos (by omega)
  have htail_mw_le_m6 : tailQ (m + 2 * w) ≤ tailQ (m + 6) := by
    unfold tailQ
    exact mul_le_mul_of_nonneg_left (weightQ_anti (by omega) (by omega)) (by norm_num)
  have hstep_m4 := tailQ_step_le (m := m + 4) (by omega)
  have hstep_m2 := tailQ_step_le (m := m + 2) (by omega)
  have hstep_m0 := tailQ_step_le hm
  -- `a_m + a_{m+4} + U_{m+2w} < U_m` and `a_{m+2} + a_{m+4} + U_{m+2w} < U_m`
  have hsum0_lt : weightQ m + weightQ (m + 4) + tailQ (m + 2 * w) < tailQ m := by
    linarith
  have hsum1_lt : weightQ (m + 2) + weightQ (m + 4) + tailQ (m + 2 * w) < tailQ m := by
    linarith
  have hbox_of_rat {x lo hi : ℚ} (hlo : lo ≤ x) (hhi : x ≤ hi) :
      boxMem (x : ℝ) (lo, hi) :=
    ⟨by exact_mod_cast hlo, by exact_mod_cast hhi⟩
  have hS0_mem : boxMem (S0 : ℝ) I0 ∧ boxMem (S1 : ℝ) I1 :=
    ⟨hbox_of_rat le_rfl (by linarith), hbox_of_rat le_rfl (by linarith)⟩
  have hchild_mem (Sk : ℚ × ℚ)
      (hSk : Sk = S_0 ∨ Sk = S_1) :
      S0 ≤ Sk.1 ∧ S1 ≤ Sk.2 ∧ (Sk.1 - S0) + (Sk.2 - S1) + tailQ (m + 2 * w) < tailQ m ∧
      boxMem (Sk.1 : ℝ) I0 ∧ boxMem (Sk.2 : ℝ) I1 := by
    rcases hSk with rfl | rfl
    · fin_cases axis
      · dsimp [S_0, childSums0, I0, I1]
        exact ⟨by linarith, by linarith, by linarith,
          hbox_of_rat (by linarith) (by linarith), hbox_of_rat (by linarith) (by linarith)⟩
      · dsimp [S_0, childSums0, I0, I1]
        exact ⟨by linarith, by linarith, by linarith,
          hbox_of_rat (by linarith) (by linarith), hbox_of_rat (by linarith) (by linarith)⟩
    · fin_cases axis
      · dsimp [S_1, childSums1, I0, I1]
        exact ⟨by linarith, by linarith, by linarith,
          hbox_of_rat (by linarith) (by linarith), hbox_of_rat (by linarith) (by linarith)⟩
      · dsimp [S_1, childSums1, I0, I1]
        exact ⟨by linarith, by linarith, by linarith,
          hbox_of_rat (by linarith) (by linarith), hbox_of_rat (by linarith) (by linarith)⟩
  -- Child boxes lie inside `PImg` (`boxSub B0 PImg` and `boxSub B1 PImg`)
  have hB_sub (Sk : ℚ × ℚ) (hSk : Sk = S_0 ∨ Sk = S_1) :
      boxSub (bivChildImg p q Sk m w C) PImg := by
    obtain ⟨hle0, hle1, hsum_lt, hmem0, hmem1⟩ := hchild_mem Sk hSk
    have hdiffR := hLip (S0 : ℝ) (S1 : ℝ) (Sk.1 : ℝ) (Sk.2 : ℝ)
      hS0_mem.1 hS0_mem.2 hmem0 hmem1
    have h1_abs : |(Sk.1 : ℝ) - (S0 : ℝ)| = (Sk.1 : ℝ) - (S0 : ℝ) :=
      abs_of_nonneg (by exact_mod_cast sub_nonneg.mpr hle0)
    have h2_abs : |(Sk.2 : ℝ) - (S1 : ℝ)| = (Sk.2 : ℝ) - (S1 : ℝ) :=
      abs_of_nonneg (by exact_mod_cast sub_nonneg.mpr hle1)
    rw [← evalBivRatQ_cast p q Sk.1 Sk.2, ← evalBivRatQ_cast p q S0 S1,
      h1_abs, h2_abs] at hdiffR
    have hdiffQ : |evalBivRatQ p q Sk.1 Sk.2 - evalBivRatQ p q S0 S1| ≤
        C * ((Sk.1 - S0) + (Sk.2 - S1)) := by exact_mod_cast hdiffR
    have hrad_le : |evalBivRatQ p q Sk.1 Sk.2 - evalBivRatQ p q S0 S1| +
        C * tailQ (m + 2 * w) ≤ C * tailQ m := by
      nlinarith
    have habs := abs_le.mp (by linarith :
      |evalBivRatQ p q Sk.1 Sk.2 - evalBivRatQ p q S0 S1| ≤
        C * tailQ m - C * tailQ (m + 2 * w))
    unfold boxSub bivChildImg PImg bivParentImg
    exact ⟨by linarith [habs.1], by linarith [habs.2]⟩
  -- Any completion `(W0, W1)` in `Sk`'s simplex maps into `bivChildImg p q Sk m w C`
  have hSimplex_img (Sk : ℚ × ℚ) (hSk : Sk = S_0 ∨ Sk = S_1)
      (hsim : inBivSimplex W0 W1 Sk.1 Sk.2 (tailQ (m + 2 * w))) :
      boxMem (evalBivRatR p q W0 W1) (bivChildImg p q Sk m w C) := by
    obtain ⟨hle0, hle1, hsum_lt, hmem0, hmem1⟩ := hchild_mem Sk hSk
    obtain ⟨hW0_ge, hW1_ge, hW_sum⟩ := hsim
    have hW0_I0 : boxMem W0 I0 := by
      unfold boxMem; dsimp [I0]; push_cast
      have hle0R : (S0 : ℝ) ≤ (Sk.1 : ℝ) := by exact_mod_cast hle0
      have hle1R : (S1 : ℝ) ≤ (Sk.2 : ℝ) := by exact_mod_cast hle1
      have hltR : ((Sk.1 - S0 : ℚ) : ℝ) + ((Sk.2 - S1 : ℚ) : ℝ) +
          (tailQ (m + 2 * w) : ℝ) < (tailQ m : ℝ) := by exact_mod_cast hsum_lt
      push_cast at hltR
      exact ⟨hle0R.trans hW0_ge, by linarith⟩
    have hW1_I1 : boxMem W1 I1 := by
      unfold boxMem; dsimp [I1]; push_cast
      have hle0R : (S0 : ℝ) ≤ (Sk.1 : ℝ) := by exact_mod_cast hle0
      have hle1R : (S1 : ℝ) ≤ (Sk.2 : ℝ) := by exact_mod_cast hle1
      have hltR : ((Sk.1 - S0 : ℚ) : ℝ) + ((Sk.2 - S1 : ℚ) : ℝ) +
          (tailQ (m + 2 * w) : ℝ) < (tailQ m : ℝ) := by exact_mod_cast hsum_lt
      push_cast at hltR
      exact ⟨hle1R.trans hW1_ge, by linarith⟩
    have hdiff := hLip (Sk.1 : ℝ) (Sk.2 : ℝ) W0 W1 hmem0 hmem1 hW0_I0 hW1_I1
    rw [← evalBivRatQ_cast, abs_of_nonneg (sub_nonneg.mpr hW0_ge),
      abs_of_nonneg (sub_nonneg.mpr hW1_ge)] at hdiff
    have hCR : (0 : ℝ) < (C : ℝ) := by exact_mod_cast hC_pos
    have hbound : |evalBivRatR p q W0 W1 - (evalBivRatQ p q Sk.1 Sk.2 : ℝ)| ≤
        (C : ℝ) * (tailQ (m + 2 * w) : ℝ) :=
      hdiff.trans (mul_le_mul_of_nonneg_left hW_sum hCR.le)
    have habs := abs_le.mp hbound
    unfold boxMem bivChildImg
    push_cast
    exact ⟨by linarith [habs.1], by linarith [habs.2]⟩
  -- Separation between `B0` and `B1` exceeds `2 * g` strictly
  have hB_sep : B1.2 + 2 * g < B0.1 ∨ B0.2 + 2 * g < B1.1 := by
    obtain ⟨_, _, _, h0_0, h0_1⟩ := hchild_mem S_0 (Or.inl rfl)
    obtain ⟨_, _, _, h1_0, h1_1⟩ := hchild_mem S_1 (Or.inr rfl)
    have hcenter_sep : c * (weightQ m - weightQ (m + 2)) ≤
        |evalBivRatQ p q S_0.1 S_0.2 - evalBivRatQ p q S_1.1 S_1.2| := by
      have hdiff_pos : 0 ≤ weightQ m - weightQ (m + 2) := by
        have := weightQ_step hm; linarith
      fin_cases axis
      · simp only [Fin.zero_eta, ↓reduceIte] at hAx
        have hR := hAx (S_1.1 : ℝ) (S_0.1 : ℝ) (S_0.2 : ℝ) h1_0 h0_0 h0_1
        have heq_y : S_1.2 = S_0.2 := rfl
        have hsub_x : (S_0.1 : ℝ) - (S_1.1 : ℝ) = ((weightQ m - weightQ (m + 2) : ℚ) : ℝ) := by
          dsimp [S_0, S_1, childSums0, childSums1]; push_cast; ring
        rw [← heq_y] at hR
        nth_rw 2 [heq_y] at hR
        -- rewrite explicitly:
        have hR' := hAx (S_1.1 : ℝ) (S_0.1 : ℝ) (S_1.2 : ℝ) h1_0 h0_0 h1_1
        have h02 : (S_0.2 : ℝ) = (S_1.2 : ℝ) := by rw [heq_y]
        rw [← h02] at hR'
        -- wait: in `hR'`, first `evalBivRatR` has `(S_0.1, S_1.2) = (S_0.1, S_0.2)`!
        have h1' : evalBivRatR p q (S_0.1 : ℝ) (S_1.2 : ℝ) =
            (evalBivRatQ p q S_0.1 S_0.2 : ℝ) := by
          rw [← heq_y, evalBivRatQ_cast]
        have h2' : evalBivRatR p q (S_1.1 : ℝ) (S_1.2 : ℝ) =
            (evalBivRatQ p q S_1.1 S_1.2 : ℝ) := (evalBivRatQ_cast _ _ _ _).symm
        have hR2 := hAx (S_1.1 : ℝ) (S_0.1 : ℝ) (S_1.2 : ℝ) h1_0 h0_0 h1_1
        rw [h1', h2', hsub_x, abs_of_nonneg (by exact_mod_cast hdiff_pos)] at hR2
        exact_mod_cast hR2
      · simp only [Fin.mk_one, show ¬ ((1 : Fin 2) = 0) by decide, ↓reduceIte] at hAx
        have heq_x : S_1.1 = S_0.1 := rfl
        have hsub_y : (S_0.2 : ℝ) - (S_1.2 : ℝ) = ((weightQ m - weightQ (m + 2) : ℚ) : ℝ) := by
          dsimp [S_0, S_1, childSums0, childSums1]; push_cast; ring
        have hR2 := hAx (S_1.1 : ℝ) (S_1.2 : ℝ) (S_0.2 : ℝ) h1_0 h1_1 h0_1
        have h1' : evalBivRatR p q (S_1.1 : ℝ) (S_0.2 : ℝ) =
            (evalBivRatQ p q S_0.1 S_0.2 : ℝ) := by
          rw [heq_x, evalBivRatQ_cast]
        have h2' : evalBivRatR p q (S_1.1 : ℝ) (S_1.2 : ℝ) =
            (evalBivRatQ p q S_1.1 S_1.2 : ℝ) := (evalBivRatQ_cast _ _ _ _).symm
        rw [h1', h2', hsub_y, abs_of_nonneg (by exact_mod_cast hdiff_pos)] at hR2
        exact_mod_cast hR2
    -- Compare `c * (a_m - a_{m+2}) - 2 * C * U_{m+2w}` with `2 * g = c * a_m / 2`
    have hstep1 := weightQ_step hm
    have htwo := weightQ_two_step hm
    have hw_m6 : weightQ (m + 6) < weightQ (m + 4) := by
      have := weightQ_step (m := m + 4) (by omega); linarith [weightQ_pos (m := m + 6) (by omega)]
    have hU_small : tailQ (m + 2 * w) < (1 / 72 : ℚ) * weightQ m := by
      have hU6 : tailQ (m + 6) < (1 / 72 : ℚ) * weightQ m := by
        unfold tailQ; linarith
      exact lt_of_le_of_lt htail_mw_le_m6 hU6
    have hgap_strict : 2 * C * tailQ (m + 2 * w) + 2 * g < c * (weightQ m - weightQ (m + 2)) := by
      unfold g guardMargin
      nlinarith
    set y0 := evalBivRatQ p q S_0.1 S_0.2
    set y1 := evalBivRatQ p q S_1.1 S_1.2
    rcases le_total y1 y0 with hle | hle
    · left
      rw [abs_of_nonneg (sub_nonneg.mpr hle)] at hcenter_sep
      dsimp [B0, B1, bivChildImg]
      linarith
    · right
      rw [abs_of_nonpos (sub_nonpos.mpr hle)] at hcenter_sep
      dsimp [B0, B1, bivChildImg]
      linarith
  -- Enlarged parent length `< 1 / Q^2`
  have hlen : (PImg.2 + g) - (PImg.1 - g) < 1 / (Q : ℚ) ^ 2 := by
    have hwid : (PImg.2 + g) - (PImg.1 - g) < fieldScale C * weightQ m := by
      have hle4 : 4 * C ≤ fieldScale C := le_max_right 1 (4 * C)
      dsimp [PImg, bivParentImg, g, guardMargin, tailQ]
      nlinarith
    have hApos : 0 < fieldScale C * weightQ m := mul_pos (lt_of_lt_of_le zero_lt_one (le_max_left _ _)) hwm
    have hQsq : (Q : ℚ) ^ 2 ≤ 1 / (fieldScale C * weightQ m) := by
      have hnat : Q * Q ≤ ⌊(1 : ℚ) / (fieldScale C * weightQ m)⌋₊ := Nat.sqrt_le _
      have hcast : (Q : ℚ) ^ 2 ≤ (⌊(1 : ℚ) / (fieldScale C * weightQ m)⌋₊ : ℚ) := by
        rw [sq]; exact_mod_cast hnat
      exact hcast.trans (Nat.floor_le (by positivity))
    have hrec : fieldScale C * weightQ m ≤ 1 / (Q : ℚ) ^ 2 := by
      rw [le_div_iff₀ (by positivity)]
      have := (le_div_iff₀ hApos).mp hQsq
      linarith
    linarith
  -- Membership of `R(W0, W1)` in `PImg`
  have hW_PImg : boxMem (evalBivRatR p q W0 W1) PImg := by
    split_ifs at hW with hb
    · exact boxMem_of_sub (hB_sub S_1 (Or.inr rfl)) (hSimplex_img S_1 (Or.inr rfl) hW)
    · exact boxMem_of_sub (hB_sub S_0 (Or.inl rfl)) (hSimplex_img S_0 (Or.inl rfl) hW)
  let r : ℚ := (a : ℚ) / (q_den : ℚ)
  have hr_cast : (r : ℝ) = (a : ℝ) / (q_den : ℝ) := by simp [r]
  rw [← hr_cast]
  have hr_den : r.den ≤ Q := (rat_div_den_le a hq1).trans hqQ
  by_cases hmem : PImg.1 - g ≤ r ∧ r ≤ PImg.2 + g
  · cases hft : findThreat (PImg.1 - g) (PImg.2 + g) Q with
    | none => exact (findThreat_none hft hmem.1 hmem.2 hr_den).elim
    | some z0 =>
      obtain ⟨hz1, hz2, hzd⟩ := findThreat_some hft
      have hz_eq : z0 = r := unique_rat_in_short_Icc hQpos hlen ⟨hz1, hz2⟩ hmem hzd hr_den
      subst hz_eq
      have hmax : g < distBox r B0 ∨ g < distBox r B1 := by
        rcases hB_sep with hsep1 | hsep2
        · by_cases hlt : g < B0.1 - r
          · left; exact lt_of_lt_of_le hlt ((le_max_left _ _).trans (le_max_left _ _))
          · right
            have : g < r - B1.2 := by linarith
            exact lt_of_lt_of_le this ((le_max_right _ _).trans (le_max_left _ _))
        · by_cases hlt : g < B1.1 - r
          · right; exact lt_of_lt_of_le hlt ((le_max_left _ _).trans (le_max_left _ _))
          · left
            have : g < r - B0.2 := by linarith
            exact lt_of_lt_of_le this ((le_max_right _ _).trans (le_max_left _ _))
      have hdec : fieldGuardDecision p q S0 S1 m w axis c C =
          decide (distBox r B0 < distBox r B1) := by
        unfold fieldGuardDecision chooseBranch
        dsimp only
        change chooseBranch (findThreat (PImg.1 - g) (PImg.2 + g) Q) B0 B1 = _
        rw [hft]
        rfl
      rw [hdec] at hW
      by_cases hcmp : distBox r B0 < distBox r B1
      · rw [decide_eq_true hcmp, ite_eq_left rfl] at hW
        have hgt : g < distBox r B1 := by
          rcases hmax with h0' | h1'
          · exact h0'.trans hcmp
          · exact h1'
        have hY : boxMem (evalBivRatR p q W0 W1) B1 := hSimplex_img S_1 (Or.inr rfl) hW
        exact lt_of_lt_of_le (by exact_mod_cast hgt) (distBox_le_abs hY)
      · rw [decide_eq_false hcmp, ite_eq_right Bool.false_ne_true] at hW
        have hgt : g < distBox r B0 := by
          rcases hmax with h0' | h1'
          · exact h0'
          · linarith
        have hY : boxMem (evalBivRatR p q W0 W1) B0 := hSimplex_img S_0 (Or.inl rfl) hW
        exact lt_of_lt_of_le (by exact_mod_cast hgt) (distBox_le_abs hY)
  · have hout : r < PImg.1 - g ∨ PImg.2 + g < r := by
      by_contra h; push Not at h; exact hmem h
    rcases hout with hleft | hright
    · have hlt : (r : ℝ) < (PImg.1 : ℝ) - (g : ℝ) := by exact_mod_cast hleft
      have hsub : (g : ℝ) < evalBivRatR p q W0 W1 - (r : ℝ) := by linarith [hW_PImg.1]
      exact hsub.trans_le (le_abs_self _)
    · have hgt : (PImg.2 : ℝ) + (g : ℝ) < (r : ℝ) := by exact_mod_cast hright
      linarith [hW_PImg.2, neg_le_abs (evalBivRatR p q W0 W1 - (r : ℝ))]

/-! ### 5. Early bivariate expressions, total enumeration, and denominator coverage -/

/-- Fixed early bivariate rational expressions:
`0 ↦ W_0`, `1 ↦ W_1`, `2 ↦ W_0 * W_1` (product), `3 ↦ W_0 / W_1` (quotient), `4 ↦ W_0 + W_1`. -/
def bivExprW0 : BivPoly × BivPoly := ([[], [1]], [[1]])
def bivExprW1 : BivPoly × BivPoly := ([[0, 1]], [[1]])
def bivExprProd : BivPoly × BivPoly := ([[], [0, 1]], [[1]])
def bivExprQuot : BivPoly × BivPoly := ([[], [1]], [[0, 1]])
def bivExprSum : BivPoly × BivPoly := ([[0, 1], [1]], [[1]])

theorem evalBivRatR_W0 (x y : ℝ) : evalBivRatR bivExprW0.1 bivExprW0.2 x y = x := by
  simp [evalBivRatR, bivExprW0, evalBivR, toPoly]

theorem evalBivRatR_W1 (x y : ℝ) : evalBivRatR bivExprW1.1 bivExprW1.2 x y = y := by
  simp [evalBivRatR, bivExprW1, evalBivR, toPoly]

theorem evalBivRatR_Prod (x y : ℝ) : evalBivRatR bivExprProd.1 bivExprProd.2 x y = x * y := by
  simp [evalBivRatR, bivExprProd, evalBivR, toPoly]

theorem evalBivRatR_Quot (x y : ℝ) : evalBivRatR bivExprQuot.1 bivExprQuot.2 x y = x / y := by
  simp [evalBivRatR, bivExprQuot, evalBivR, toPoly]

theorem evalBivRatR_Sum (x y : ℝ) : evalBivRatR bivExprSum.1 bivExprSum.2 x y = x + y := by
  simp [evalBivRatR, bivExprSum, evalBivR, toPoly]
  ring

theorem bivCertify_W0 (I0 I1 : Box) :
    bivCertify bivExprW0.1 bivExprW0.2 I0 I1 = some (0, 1, 1) := by
  simp [bivCertify, bivExprW0, bivWronskian0, bivWronskian1, bivDeriv0, bivDeriv1,
    bivSub, bivMul, bivAdd, bivNeg, bivScaleRow, listDeriv, listMul, listAdd, listNeg,
    listScale, evalBivBox, evalBox, boxAdd, boxMul, signedBounds, boxDistZero, boxMaxAbs]

theorem bivCertify_W1 (I0 I1 : Box) :
    bivCertify bivExprW1.1 bivExprW1.2 I0 I1 = some (1, 1, 1) := by
  simp [bivCertify, bivExprW1, bivWronskian0, bivWronskian1, bivDeriv0, bivDeriv1,
    bivSub, bivMul, bivAdd, bivNeg, bivScaleRow, listDeriv, listMul, listAdd, listNeg,
    listScale, evalBivBox, evalBox, boxAdd, boxMul, signedBounds, boxDistZero, boxMaxAbs]

theorem bivCertify_Sum (I0 I1 : Box) :
    bivCertify bivExprSum.1 bivExprSum.2 I0 I1 = some (0, 1, 1) := by
  simp [bivCertify, bivExprSum, bivWronskian0, bivWronskian1, bivDeriv0, bivDeriv1,
    bivSub, bivMul, bivAdd, bivNeg, bivScaleRow, listDeriv, listMul, listAdd, listNeg,
    listScale, evalBivBox, evalBox, boxAdd, boxMul, signedBounds, boxDistZero, boxMaxAbs]

private lemma boxDistZero_of_nonneg {a b : ℚ} (ha : 0 ≤ a) (hab : a ≤ b) :
    boxDistZero (a, b) = a :=
  le_antisymm (max_le (max_le le_rfl (by linarith)) ha)
    ((le_max_left _ _).trans (le_max_left _ _))

private lemma boxDistZero_of_nonpos {a b : ℚ} (hab : a ≤ b) (hb : b ≤ 0) :
    boxDistZero (a, b) = -b :=
  le_antisymm (max_le (max_le (by linarith) le_rfl) (by linarith))
    ((le_max_right _ _).trans (le_max_left _ _))

private lemma boxMul_zero_right (I : Box) : boxMul I (0, 0) = (0, 0) := by
  simp [boxMul]

private lemma boxMul_one_right {I : Box} (h : I.1 ≤ I.2) : boxMul I (1, 1) = (I.1, I.2) := by
  unfold boxMul
  simp only [mul_one, min_self, max_self]
  exact Prod.ext (min_eq_left h) (max_eq_right h)

private lemma boxMul_neg_one_right {I : Box} (h : I.1 ≤ I.2) :
    boxMul I (-1, -1) = (-I.2, -I.1) := by
  unfold boxMul
  simp only [mul_neg, mul_one, min_self, max_self]
  exact Prod.ext (min_eq_right (neg_le_neg h)) (max_eq_left (neg_le_neg h))

/-- Explicit certification of the product `W_0 * W_1` whenever `2/3 ≤ I0.1 ≤ I0.2 ≤ 1`
and `0 ≤ I1.1 ≤ I1.2 ≤ 2/3`. -/
theorem bivCertify_Prod {I0 I1 : Box}
    (h0_lo : (2 / 3 : ℚ) ≤ I0.1) (h0_val : I0.1 ≤ I0.2) (h0_hi : I0.2 ≤ 1)
    (h1_lo : (0 : ℚ) ≤ I1.1) (h1_val : I1.1 ≤ I1.2) (h1_hi : I1.2 ≤ 2 / 3) :
    ∃ axis c C, bivCertify bivExprProd.1 bivExprProd.2 I0 I1 = some (axis, c, C) ∧
      (2 / 3 : ℚ) ≤ c ∧ C ≤ 1 := by
  have hq : evalBivBox bivExprProd.2 I0 I1 = (1, 1) := by
    simp [bivExprProd, evalBivBox, evalBox, boxAdd, boxMul]
  have hw0 : evalBivBox (bivWronskian0 bivExprProd.1 bivExprProd.2) I0 I1 = (I1.1, I1.2) := by
    simp [bivExprProd, bivWronskian0, bivDeriv0, bivSub, bivMul, bivAdd, bivNeg,
      bivScaleRow, listMul, listAdd, listNeg, listScale, evalBivBox, evalBox, boxAdd,
      boxMul_zero_right, boxMul_one_right h1_val]
  have hw1 : evalBivBox (bivWronskian1 bivExprProd.1 bivExprProd.2) I0 I1 = (I0.1, I0.2) := by
    simp [bivExprProd, bivWronskian1, bivDeriv1, bivSub, bivMul, bivAdd, bivNeg,
      bivScaleRow, listDeriv, listMul, listAdd, listNeg, listScale, evalBivBox, evalBox, boxAdd,
      boxMul_zero_right, boxMul_one_right h0_val]
  have hd0 : boxDistZero (I1.1, I1.2) = I1.1 := boxDistZero_of_nonneg h1_lo h1_val
  have hd1 : boxDistZero (I0.1, I0.2) = I0.1 := boxDistZero_of_nonneg (by linarith) h0_val
  have hm0 : boxMaxAbs (I1.1, I1.2) = I1.2 := by
    unfold boxMaxAbs
    rw [abs_of_nonneg h1_lo, abs_of_nonneg (h1_lo.trans h1_val), max_eq_right h1_val]
  have hm1 : boxMaxAbs (I0.1, I0.2) = I0.2 := by
    unfold boxMaxAbs
    rw [abs_of_nonneg (by linarith), abs_of_nonneg (by linarith), max_eq_right h0_val]
  unfold bivCertify
  rw [hq, hw0, hw1]
  simp only [signedBounds, zero_lt_one, ↓reduceIte, one_pow, div_one, hd0, hd1, hm0, hm1]
  have hmax_c : max I1.1 I0.1 = I0.1 := max_eq_right (by linarith)
  have hmax_C : max I1.2 I0.2 = I0.2 := max_eq_right (by linarith)
  rw [hmax_c, hmax_C, ite_eq_left ⟨by linarith, by linarith⟩]
  exact ⟨_, _, _, rfl, h0_lo, h0_hi⟩

/-- Explicit certification of the quotient `W_0 / W_1` whenever `2/3 ≤ I0.1 ≤ I0.2 ≤ 3/4`,
`0 < d0 ≤ I1.1 ≤ I1.2 ≤ D0`, `I1.2 ≤ 2/3`, and `I1.2 ≤ (11/10) * I1.1` (guaranteeing `C ≤ 2c`). -/
theorem bivCertify_Quot {I0 I1 : Box} {d0 D0 : ℚ}
    (h0_lo : (2 / 3 : ℚ) ≤ I0.1) (h0_val : I0.1 ≤ I0.2) (h0_hi : I0.2 ≤ 3 / 4)
    (hd0 : 0 < d0) (h1_lo : d0 ≤ I1.1) (h1_val : I1.1 ≤ I1.2)
    (h1_hi : I1.2 ≤ D0) (h1_le : I1.2 ≤ 2 / 3) (hratio : I1.2 ≤ (11 / 10 : ℚ) * I1.1) :
    ∃ axis c C, bivCertify bivExprQuot.1 bivExprQuot.2 I0 I1 = some (axis, c, C) ∧
      (2 / 3 : ℚ) / D0 ^ 2 ≤ c ∧ C ≤ 1 / d0 ^ 2 := by
  have hI1_pos : 0 < I1.1 := lt_of_lt_of_le hd0 h1_lo
  have hI1_2pos : 0 < I1.2 := lt_of_lt_of_le hI1_pos h1_val
  have hD0_pos : 0 < D0 := lt_of_lt_of_le hI1_2pos h1_hi
  have hq : evalBivBox bivExprQuot.2 I0 I1 = (I1.1, I1.2) := by
    simp [bivExprQuot, evalBivBox, evalBox, boxAdd, boxMul_zero_right, boxMul_one_right h1_val]
  have hw0 : evalBivBox (bivWronskian0 bivExprQuot.1 bivExprQuot.2) I0 I1 = (I1.1, I1.2) := by
    simp [bivExprQuot, bivWronskian0, bivDeriv0, bivSub, bivMul, bivAdd, bivNeg,
      bivScaleRow, listMul, listAdd, listNeg, listScale, evalBivBox, evalBox, boxAdd,
      boxMul_zero_right, boxMul_one_right h1_val]
  have hw1 : evalBivBox (bivWronskian1 bivExprQuot.1 bivExprQuot.2) I0 I1 = (-I0.2, -I0.1) := by
    simp [bivExprQuot, bivWronskian1, bivDeriv1, bivSub, bivMul, bivAdd, bivNeg,
      bivScaleRow, listDeriv, listMul, listAdd, listNeg, listScale, evalBivBox, evalBox, boxAdd,
      boxMul_zero_right, boxMul_neg_one_right h0_val]
  have hd_w0 : boxDistZero (I1.1, I1.2) = I1.1 := boxDistZero_of_nonneg hI1_pos.le h1_val
  have hd_w1 : boxDistZero (-I0.2, -I0.1) = I0.1 := by
    simpa using boxDistZero_of_nonpos (a := -I0.2) (b := -I0.1) (by linarith) (by linarith)
  have hm_w0 : boxMaxAbs (I1.1, I1.2) = I1.2 := by
    unfold boxMaxAbs
    rw [abs_of_pos hI1_pos, abs_of_pos hI1_2pos, max_eq_right h1_val]
  have hm_w1 : boxMaxAbs (-I0.2, -I0.1) = I0.2 := by
    unfold boxMaxAbs
    rw [abs_neg, abs_neg, abs_of_pos (by linarith), abs_of_pos (by linarith), max_eq_left h0_val]
  unfold bivCertify
  rw [hq, hw0, hw1]
  simp only [signedBounds, hI1_pos, ↓reduceIte, hd_w0, hd_w1, hm_w0, hm_w1]
  have hmax_c : max (I1.1 / I1.2 ^ 2) (I0.1 / I1.2 ^ 2) = I0.1 / I1.2 ^ 2 :=
    max_eq_right (div_le_div_of_nonneg_right (by linarith) (sq_nonneg _))
  have hmax_C : max (I1.2 / I1.1 ^ 2) (I0.2 / I1.1 ^ 2) = I0.2 / I1.1 ^ 2 :=
    max_eq_right (div_le_div_of_nonneg_right (by linarith) (sq_nonneg _))
  rw [hmax_c, hmax_C]
  have hc_pos : 0 < I0.1 / I1.2 ^ 2 := div_pos (by linarith) (sq_pos_of_pos hI1_2pos)
  have hC_2c : I0.2 / I1.1 ^ 2 ≤ 2 * (I0.1 / I1.2 ^ 2) := by
    have hsq : I1.2 ^ 2 ≤ (121 / 100 : ℚ) * I1.1 ^ 2 := by
      have h1 : I1.2 ^ 2 ≤ ((11 / 10 : ℚ) * I1.1) ^ 2 := sq_le_sq.mpr (by
        rw [abs_of_pos hI1_2pos, abs_of_pos (by positivity)]; exact hratio)
      linarith
    rw [mul_div_assoc', div_le_div_iff₀ (sq_pos_of_pos hI1_pos) (sq_pos_of_pos hI1_2pos)]
    nlinarith [sq_pos_of_pos hI1_pos]
  rw [ite_eq_left ⟨hc_pos, hC_2c⟩]
  refine ⟨_, _, _, rfl, ?_, ?_⟩
  · have hDsq : I1.2 ^ 2 ≤ D0 ^ 2 := sq_le_sq.mpr (by
      rw [abs_of_pos hI1_2pos, abs_of_pos hD0_pos]; exact h1_hi)
    exact (div_le_div_of_nonneg_left (by norm_num) (sq_pos_of_pos hI1_2pos) hDsq).trans
      (div_le_div_of_nonneg_right h0_lo (sq_nonneg _))
  · have hdsq : d0 ^ 2 ≤ I1.1 ^ 2 := sq_le_sq.mpr (by
      rw [abs_of_pos hd0, abs_of_pos hI1_pos]; exact h1_lo)
    exact (div_le_div_of_nonneg_right (by linarith : I0.2 ≤ 1) (sq_nonneg _)).trans
      (div_le_div_of_nonneg_left zero_le_one (sq_pos_of_pos hd0) hdsq)

/-- Total surjective enumeration of `BivPoly × BivPoly`. -/
def decodeBivPoly (n : ℕ) : BivPoly :=
  (decodeListNat n).map fun m => (decodeListNat m).map decodeInt

def encodeBivPoly (p : BivPoly) : ℕ :=
  encodeListNat (p.map fun row => encodeListNat (row.map encodeInt))

theorem decodeBivPoly_encodeBivPoly (p : BivPoly) :
    decodeBivPoly (encodeBivPoly p) = p := by
  have h1 : decodeInt ∘ encodeInt = id := funext decodeInt_encodeInt
  induction p with
  | nil => simp [decodeBivPoly, encodeBivPoly, encodeListNat, decodeListNat]
  | cons row rest ih =>
    unfold decodeBivPoly encodeBivPoly at ih ⊢
    simp [List.map_cons, decodeListNat_encodeListNat, List.map_map, h1] at ih ⊢
    exact ih

def decodeBivExpr : ℕ → BivPoly × BivPoly
  | 0 => bivExprW0
  | 1 => bivExprW1
  | 2 => bivExprProd
  | 3 => bivExprQuot
  | 4 => bivExprSum
  | n + 5 =>
    let ab := Nat.unpair n
    (decodeBivPoly ab.1, decodeBivPoly ab.2)

def encodeBivExpr (p q : BivPoly) : ℕ :=
  Nat.pair (encodeBivPoly p) (encodeBivPoly q) + 5

theorem decodeBivExpr_encodeBivExpr (p q : BivPoly) :
    decodeBivExpr (encodeBivExpr p q) = (p, q) := by
  simp [decodeBivExpr, encodeBivExpr, Nat.unpair_pair, decodeBivPoly_encodeBivPoly]

theorem decodeBivExpr_surjective (p q : BivPoly) : ∃ i, decodeBivExpr i = (p, q) :=
  ⟨encodeBivExpr p q, decodeBivExpr_encodeBivExpr p q⟩

/-- Effective start shell (`≥ 729`, guaranteeing `3 ≤ width r` so inactive label `2` is
permanently available alongside active labels `0` and `1`) and closed-form denominator
onset `q_0 = max(M_{m_*} + 1, max(1, ⌈4 * A^2 / c_0⌉^{⌈2/ε⌉}))` (`LS-82` §5). -/
def fieldEffectiveStartShell (i rL : ℕ) (ε : ℚ) : ℕ :=
  let P := 2 ^ (i + 1)
  max (max 729 (rL + 1)) (max (6 * P) ⌈(24 * (P : ℚ)) / ε⌉₊)

def fieldEffectiveOnset (i rL : ℕ) (c0 C0 ε : ℚ) : ℕ :=
  let rStar := fieldEffectiveStartShell i rL ε
  let mStar := offerSlot rStar (2 ^ i - 1)
  let A0 := fieldScale C0
  let BStar : ℕ := ⌈(4 * A0 ^ 2) / c0⌉₊
  let kStar : ℕ := ⌈(2 : ℚ) / ε⌉₊
  max (fieldCap C0 mStar + 1) (max 1 (BStar ^ kStar))

/-- **Effective Denominator Coverage Theorem for Multivariate Guards (`LS-82` §5).**
If `y : ℝ` satisfies the guard margin at every offer `nthOffer i (fieldEffectiveStartShell i rL ε) n`
with bounds `c_n ≥ c0 > 0` and `C_n ≤ C0`, then for EVERY `a : ℤ` and EVERY
`q ≥ fieldEffectiveOnset i rL c0 C0 ε`:
`1 / (q : ℝ)^(2 + ε) < |y - (a : ℝ) / (q : ℝ)|`. -/
theorem field_denominator_coverage_effective (i rL : ℕ) {c0 C0 ε : ℚ}
    (hc0 : 0 < c0) (hε : 0 < ε) {y : ℝ}
    (hguard : ∀ n : ℕ,
      let rt := nthOffer i (fieldEffectiveStartShell i rL ε) n
      let m := offerSlot rt.1 rt.2
      ∃ c C : ℚ, c0 ≤ c ∧ C ≤ C0 ∧
        ∀ (a : ℤ) (q : ℕ), 1 ≤ q → q ≤ fieldCap C m →
          (guardMargin c m : ℝ) < |y - (a : ℝ) / (q : ℝ)|)
    (a : ℤ) {q : ℕ} (hq : fieldEffectiveOnset i rL c0 C0 ε ≤ q) :
    (1 : ℝ) / (q : ℝ) ^ (2 + (ε : ℝ)) < |y - (a : ℝ) / (q : ℝ)| := by
  let P := 2 ^ (i + 1)
  let rStar := fieldEffectiveStartShell i rL ε
  let A0 := fieldScale C0
  have hA0_ge1 : (1 : ℚ) ≤ A0 := le_max_left 1 (4 * C0)
  have hA0_pos : (0 : ℚ) < A0 := lt_of_lt_of_le zero_lt_one hA0_ge1
  have hrStar729 : 729 ≤ rStar := le_trans (le_max_left _ _) (le_max_left _ _)
  have hrStar216 : 216 ≤ rStar := by omega
  have hrStar6P : 6 * P ≤ rStar := le_trans (le_max_left _ _) (le_max_right _ _)
  have hrStarP : P ≤ rStar := le_trans (by omega) hrStar6P
  have hrStarEps : ⌈(24 * (P : ℚ)) / ε⌉₊ ≤ rStar := le_trans (le_max_right _ _) (le_max_right _ _)
  let mSeq : ℕ → ℕ := fun n => offerSlot (nthOffer i rStar n).1 (nthOffer i rStar n).2
  have hm_mono : StrictMono mSeq := nthOffer_slot_strictMono i rStar hrStar216 hrStarP
  have hcap_unbounded : ∃ n, q ≤ fieldCap C0 (mSeq n) := by
    let N0 : ℕ := ⌈(2 * A0 * (q : ℚ) ^ 2 : ℚ)⌉₊ + 1
    have hmn : N0 ≤ mSeq N0 := hm_mono.id_le N0
    refine ⟨N0, ?_⟩
    unfold fieldCap
    refine Nat.le_sqrt.mpr (Nat.le_floor ?_)
    have hwm_pos : (0 : ℚ) < weightQ (mSeq N0) :=
      weightQ_pos (by have := hm_mono.id_le N0; omega)
    rw [le_div_iff₀ (mul_pos hA0_pos hwm_pos)]
    have h3m : (N0 : ℚ) ≤ (3 : ℚ) ^ (mSeq N0) := by
      have h1 : mSeq N0 ≤ 3 ^ (mSeq N0) := (Nat.lt_pow_self (by decide)).le
      exact_mod_cast hmn.trans h1
    have hm1 : (1 : ℚ) ≤ (mSeq N0 : ℚ) := by
      have : 1 ≤ mSeq N0 := by omega
      exact_mod_cast this
    have hN0_ge : 2 * A0 * (q : ℚ) ^ 2 ≤ (N0 : ℚ) := by
      have hceil : 2 * A0 * (q : ℚ) ^ 2 ≤ (⌈(2 * A0 * (q : ℚ) ^ 2 : ℚ)⌉₊ : ℚ) := Nat.le_ceil _
      have : (⌈(2 * A0 * (q : ℚ) ^ 2 : ℚ)⌉₊ : ℚ) ≤ (N0 : ℚ) := by exact_mod_cast Nat.le_succ _
      linarith
    have hprod : ((q * q : ℕ) : ℚ) * (A0 * weightQ (mSeq N0)) =
        (2 * A0 * (q : ℚ) ^ 2) / ((mSeq N0 : ℚ) * (3 : ℚ) ^ (mSeq N0)) := by
      rw [Nat.cast_mul]; unfold weightQ; ring
    rw [hprod, div_le_one (by positivity)]
    calc
      2 * A0 * (q : ℚ) ^ 2 ≤ (N0 : ℚ) := hN0_ge
      _ ≤ (3 : ℚ) ^ (mSeq N0) := h3m
      _ = 1 * (3 : ℚ) ^ (mSeq N0) := (one_mul _).symm
      _ ≤ (mSeq N0 : ℚ) * (3 : ℚ) ^ (mSeq N0) :=
        mul_le_mul_of_nonneg_right hm1 (by positivity)
  classical
  let n' := Nat.find hcap_unbounded
  have hn'_spec : q ≤ fieldCap C0 (mSeq n') := Nat.find_spec hcap_unbounded
  have hn'_pos : 0 < n' := by
    by_contra h0
    have heq : n' = 0 := by omega
    rw [heq] at hn'_spec
    have hq_gt : fieldCap C0 (mSeq 0) + 1 ≤ q := (le_max_left _ _).trans hq
    omega
  let n := n' - 1
  have hn_succ : n + 1 = n' := Nat.sub_add_cancel hn'_pos
  have hn_lt : fieldCap C0 (mSeq n) < q := by
    have hnot : ¬ (q ≤ fieldCap C0 (mSeq n)) := Nat.find_min hcap_unbounded (by omega)
    omega
  obtain ⟨c', C', hc'_ge, hC'_le, hmargin'⟩ := hguard n'
  have hmn'_pos : 0 < mSeq n' := by
    have hodd : mSeq n' % 2 = 1 := offerSlot_odd _ _
    omega
  have hcap_mono : fieldCap C0 (mSeq n') ≤ fieldCap C' (mSeq n') := by
    unfold fieldCap
    apply Nat.sqrt_le_sqrt
    apply Nat.floor_mono
    have hwm : (0 : ℚ) < weightQ (mSeq n') := weightQ_pos hmn'_pos
    have hA_le : fieldScale C' ≤ fieldScale C0 := max_le_max le_rfl (by linarith)
    have hA'_pos : (0 : ℚ) < fieldScale C' := lt_of_lt_of_le zero_lt_one (le_max_left _ _)
    exact div_le_div_of_nonneg_left zero_le_one (mul_pos hA'_pos hwm)
      (mul_le_mul_of_nonneg_right hA_le hwm.le)
  have hq1 : 1 ≤ q := (le_trans (le_max_left _ _) (le_max_right _ _)).trans hq
  have hstep := hmargin' a q hq1 (hn'_spec.trans hcap_mono)
  have hmn_pos : 0 < mSeq n := by
    have hodd : mSeq n % 2 = 1 := offerSlot_odd _ _
    omega
  have hwm_pos : (0 : ℚ) < weightQ (mSeq n) := weightQ_pos hmn_pos
  have hwm_lb : (1 : ℝ) / ((A0 : ℝ) * (q : ℝ) ^ 2) < (weightQ (mSeq n) : ℝ) := by
    have hlt_sq : ⌊(1 : ℚ) / (A0 * weightQ (mSeq n))⌋₊ < q ^ 2 := by
      have h1 : ⌊(1 : ℚ) / (A0 * weightQ (mSeq n))⌋₊ < (fieldCap C0 (mSeq n) + 1) ^ 2 := by
        unfold fieldCap; rw [sq]; exact Nat.lt_succ_sqrt _
      exact lt_of_lt_of_le h1 (Nat.pow_le_pow_left hn_lt 2)
    have hlt_rat : (1 : ℚ) / (A0 * weightQ (mSeq n)) < (q : ℚ) ^ 2 :=
      (Nat.floor_lt (by positivity : (0 : ℚ) ≤ 1 / (A0 * weightQ (mSeq n)))).mp hlt_sq
    have hlt_real : (1 : ℝ) / ((A0 : ℝ) * (weightQ (mSeq n) : ℝ)) < (q : ℝ) ^ 2 := by
      exact_mod_cast hlt_rat
    have hA0R : (0 : ℝ) < (A0 : ℝ) := by exact_mod_cast hA0_pos
    have hwmR : (0 : ℝ) < (weightQ (mSeq n) : ℝ) := by exact_mod_cast hwm_pos
    have hqR : (0 : ℝ) < (q : ℝ) := by exact_mod_cast hq1
    rw [div_lt_iff₀ (by positivity)] at hlt_real ⊢
    nlinarith
  let r := (nthOffer i rStar n).1
  have hr_ge : rStar ≤ r := (nthOffer_spec i rStar hrStar216 hrStarP n).1
  have hr_pos : (0 : ℝ) < (r : ℝ) := by exact_mod_cast (show 0 < r by omega)
  let δ : ℝ := (6 * (P : ℝ)) / (r : ℝ)
  have hδ0 : 0 ≤ δ := by positivity
  have hδ1 : δ ≤ 1 := by
    unfold δ; rw [div_le_one hr_pos]; exact_mod_cast hrStar6P.trans hr_ge
  have hδε : δ ≤ (ε : ℝ) / 4 := by
    unfold δ
    have hεR : (0 : ℝ) < (ε : ℝ) := by exact_mod_cast hε
    rw [div_le_div_iff₀ hr_pos (by norm_num)]
    have h1 : (24 * (P : ℚ)) / ε ≤ (rStar : ℚ) := (Nat.le_ceil _).trans (by exact_mod_cast hrStarEps)
    have h2 : (24 * (P : ℝ)) / (ε : ℝ) ≤ (r : ℝ) :=
      (show (24 * (P : ℝ)) / (ε : ℝ) ≤ (rStar : ℝ) by exact_mod_cast h1).trans
        (by exact_mod_cast hr_ge)
    have h3 := (div_le_iff₀ hεR).mp h2
    linarith
  have hratio_nat := nthOffer_step_ratio i rStar hrStar216 hrStarP n
  rw [hn_succ] at hratio_nat
  have hratio_R : (mSeq n' : ℝ) ≤ (1 + δ) * (mSeq n : ℝ) := by
    have hR : (r : ℝ) * (mSeq n' : ℝ) ≤ ((r : ℝ) + 6 * (P : ℝ)) * (mSeq n : ℝ) := by
      exact_mod_cast hratio_nat
    have heq : (1 + δ) * (r : ℝ) = (r : ℝ) + 6 * (P : ℝ) := by unfold δ; field_simp
    have hR' : (r : ℝ) * (mSeq n' : ℝ) ≤ (r : ℝ) * ((1 + δ) * (mSeq n : ℝ)) := by
      calc
        (r : ℝ) * (mSeq n' : ℝ) ≤ ((r : ℝ) + 6 * (P : ℝ)) * (mSeq n : ℝ) := hR
        _ = (1 + δ) * (r : ℝ) * (mSeq n : ℝ) := by rw [heq]
        _ = (r : ℝ) * ((1 + δ) * (mSeq n : ℝ)) := by ring
    exact le_of_mul_le_mul_left hR' hr_pos
  have hmn6 : 6 ≤ mSeq n := by
    have h3 : 3 ^ 216 ≤ 3 ^ r := Nat.pow_le_pow_right (by decide) (hrStar216.trans hr_ge)
    have hge : 3 ^ r ≤ mSeq n := by
      change 3 ^ r ≤ first r (rankOf r (nthOffer i rStar n).2)
      unfold first; omega
    have h6 : 6 ≤ 3 ^ 216 :=
      le_trans (by decide : 6 ≤ 3 ^ 2) (Nat.pow_le_pow_right (by decide) (by decide))
    omega
  have hweight_step := weight_rpow_le hmn6 hδ0 hratio_R hmn'_pos
  have hA0R1 : (1 : ℝ) ≤ (A0 : ℝ) := by exact_mod_cast hA0_ge1
  have hc0R : (0 : ℝ) < (c0 : ℝ) := by exact_mod_cast hc0
  have hqR : (1 : ℝ) ≤ (q : ℝ) := by exact_mod_cast hq1
  have hqRpos : (0 : ℝ) < (q : ℝ) := by linarith
  have hwm'_gt : (1 : ℝ) / ((A0 : ℝ) ^ 2 * (q : ℝ) ^ (2 + (ε : ℝ) / 2)) <
      (weightQ (mSeq n') : ℝ) := by
    have h1 : ((1 : ℝ) / ((A0 : ℝ) * (q : ℝ) ^ 2)) ^ (1 + δ) <
        (weightQ (mSeq n) : ℝ) ^ (1 + δ) :=
      Real.rpow_lt_rpow (by positivity) hwm_lb (by linarith)
    have h2 : (1 : ℝ) / ((A0 : ℝ) ^ 2 * (q : ℝ) ^ (2 + (ε : ℝ) / 2)) ≤
        ((1 : ℝ) / ((A0 : ℝ) * (q : ℝ) ^ 2)) ^ (1 + δ) := by
      rw [one_div, one_div, Real.inv_rpow (by positivity)]
      refine inv_anti₀ (by positivity) ?_
      rw [Real.mul_rpow (by positivity) (by positivity)]
      have hA : (A0 : ℝ) ^ (1 + δ) ≤ (A0 : ℝ) ^ 2 := by
        calc
          (A0 : ℝ) ^ (1 + δ) ≤ (A0 : ℝ) ^ (2 : ℝ) :=
            Real.rpow_le_rpow_of_exponent_le hA0R1 (by linarith)
          _ = (A0 : ℝ) ^ 2 := Real.rpow_two _
      have hB : ((q : ℝ) ^ 2) ^ (1 + δ) ≤ (q : ℝ) ^ (2 + (ε : ℝ) / 2) := by
        rw [← Real.rpow_natCast (q : ℝ) 2, ← Real.rpow_mul hqRpos.le]
        exact Real.rpow_le_rpow_of_exponent_le hqR (by push_cast; linarith)
      exact mul_le_mul hA hB (by positivity) (by positivity)
    exact lt_of_le_of_lt h2 (h1.trans_le hweight_step)
  have hq_eps : (4 * (A0 : ℝ) ^ 2) / (c0 : ℝ) ≤ (q : ℝ) ^ ((ε : ℝ) / 2) := by
    let BStar : ℕ := ⌈(4 * A0 ^ 2) / c0⌉₊
    let kStar : ℕ := ⌈(2 : ℚ) / ε⌉₊
    have hq_ge : (BStar ^ kStar : ℕ) ≤ q :=
      (le_trans (le_max_right _ _) (le_max_right _ _)).trans hq
    have hB1 : (1 : ℝ) ≤ (BStar : ℝ) := by
      have hpos : (0 : ℚ) < (4 * A0 ^ 2) / c0 := by positivity
      exact_mod_cast Nat.ceil_pos.mpr hpos
    have hk_ge : (1 : ℝ) ≤ (kStar : ℝ) * ((ε : ℝ) / 2) := by
      have h1 : (2 : ℚ) / ε ≤ (kStar : ℚ) := Nat.le_ceil _
      have h2 : (2 : ℝ) / (ε : ℝ) ≤ (kStar : ℝ) := by exact_mod_cast h1
      have hεR : (0 : ℝ) < (ε : ℝ) := by exact_mod_cast hε
      have := (div_le_iff₀ hεR).mp h2
      linarith
    have hB_geQ : (4 * A0 ^ 2) / c0 ≤ (BStar : ℚ) := Nat.le_ceil _
    have hB_ge : (4 * (A0 : ℝ) ^ 2) / (c0 : ℝ) ≤ (BStar : ℝ) := by
      exact_mod_cast hB_geQ
    have hε2 : (0 : ℝ) ≤ (ε : ℝ) / 2 := by
      have : (0 : ℝ) < (ε : ℝ) := by exact_mod_cast hε
      linarith
    have hq_geR : (BStar : ℝ) ^ kStar ≤ (q : ℝ) := by
      calc
        (BStar : ℝ) ^ kStar = ((BStar ^ kStar : ℕ) : ℝ) := by push_cast; rfl
        _ ≤ (q : ℝ) := Nat.cast_le.mpr hq_ge
    calc
      (4 * (A0 : ℝ) ^ 2) / (c0 : ℝ) ≤ (BStar : ℝ) := hB_ge
      _ = (BStar : ℝ) ^ (1 : ℝ) := (Real.rpow_one _).symm
      _ ≤ (BStar : ℝ) ^ ((kStar : ℝ) * ((ε : ℝ) / 2)) :=
        Real.rpow_le_rpow_of_exponent_le hB1 hk_ge
      _ = ((BStar : ℝ) ^ kStar) ^ ((ε : ℝ) / 2) := by
        rw [← Real.rpow_natCast (BStar : ℝ) kStar, ← Real.rpow_mul (by linarith)]
      _ ≤ (q : ℝ) ^ ((ε : ℝ) / 2) :=
        Real.rpow_le_rpow (by positivity) hq_geR hε2
  have hmargin_ge : (1 : ℝ) / (q : ℝ) ^ (2 + (ε : ℝ)) < (guardMargin c' (mSeq n') : ℝ) := by
    have hc'R : (c0 : ℝ) ≤ (c' : ℝ) := by exact_mod_cast hc'_ge
    have h1 : (c0 : ℝ) / (4 * (A0 : ℝ) ^ 2 * (q : ℝ) ^ (2 + (ε : ℝ) / 2)) <
        (guardMargin c' (mSeq n') : ℝ) := by
      unfold guardMargin
      push_cast
      have hwm'pos : (0 : ℝ) < (weightQ (mSeq n') : ℝ) := by exact_mod_cast weightQ_pos hmn'_pos
      have hstep1 : (c0 : ℝ) * (weightQ (mSeq n') : ℝ) / 4 ≤
          (c' : ℝ) * (weightQ (mSeq n') : ℝ) / 4 :=
        div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_right hc'R hwm'pos.le) (by norm_num)
      have hstep2 : (c0 : ℝ) / (4 * (A0 : ℝ) ^ 2 * (q : ℝ) ^ (2 + (ε : ℝ) / 2)) <
          (c0 : ℝ) * (weightQ (mSeq n') : ℝ) / 4 := by
        have := mul_lt_mul_of_pos_left hwm'_gt hc0R
        have heq : (c0 : ℝ) * (1 / ((A0 : ℝ) ^ 2 * (q : ℝ) ^ (2 + (ε : ℝ) / 2))) / 4 =
            (c0 : ℝ) / (4 * (A0 : ℝ) ^ 2 * (q : ℝ) ^ (2 + (ε : ℝ) / 2)) := by ring
        linarith
      exact lt_of_lt_of_le hstep2 hstep1
    have h2 : (1 : ℝ) / (q : ℝ) ^ (2 + (ε : ℝ)) ≤
        (c0 : ℝ) / (4 * (A0 : ℝ) ^ 2 * (q : ℝ) ^ (2 + (ε : ℝ) / 2)) := by
      have hpow_add : (q : ℝ) ^ (2 + (ε : ℝ)) =
          (q : ℝ) ^ (2 + (ε : ℝ) / 2) * (q : ℝ) ^ ((ε : ℝ) / 2) := by
        rw [← Real.rpow_add hqRpos]; congr 1; ring
      rw [hpow_add, div_le_div_iff₀ (by positivity) (by positivity)]
      have hmul := (div_le_iff₀ hc0R).mp hq_eps
      have hpos : (0 : ℝ) < (q : ℝ) ^ (2 + (ε : ℝ) / 2) := by positivity
      nlinarith
    exact lt_of_le_of_lt h2 h1
  exact hmargin_ge.trans hstep

end NormalityChecker.Phase91Field
