module

public import NormalityChecker.Phase87SquareBin
public import Mathlib.Analysis.Calculus.MeanValue
public import Mathlib.Analysis.SpecialFunctions.Pow.Real
public import Mathlib.Analysis.Complex.ExponentialBounds
public import Mathlib.Data.Nat.Pairing
public import Mathlib.Algebra.Polynomial.Derivative

/-!
# Phase 90 Guard Bridge: Exact Rational Interval Guard and Denominator Coverage

Formalizes the finite rational guard bridge in exact `ℚ`/`ℕ`/`ℤ` arithmetic:
1. Closed-interval series enclosures `I_m = [S, S + (9/8) a_m]`, nesting, and
   candidate branch boxes `J_0, J_1` with strict gap `> (7/8) a_m`.
2. Exact rational interval Horner arithmetic, Wronskian derivative certification
   (`certify`), inclusion monotonicity (`certify_mono`), convergence as boxes
   shrink, and Mean Value Theorem transfer for `R(x) = P(x)/Q(x)`.
3. Closed-interval spacing (`U - L < 1 / Q^2` holds at most one rational of
   denominator `≤ Q`, auditing closed/weak endpoints vs strict length),
   computable threat locator (`findThreat`), exact guard branch selection
   (`chooseBranch`), positive margin for all completions, and the factor-`q`
   equivalence between approximation error and linear forms.
4. Surjective computable enumeration of integer polynomial pairs (`decodeExpr`),
   ruler-function reservation schedule (`rankOf`, `slotOf`, `trailingZeros`),
   consecutive offer ratio `r * m' ≤ (r + 6 * P) * m`, and effective denominator
   coverage giving irrationality exponent 2 from any certified offer.
-/

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase90Guard
open Phase85Deterministic Phase84ConcreteMean Phase85Patterns Phase86Det
open Phase87Square (partialQ)

/-! ### 1. Exact rational weights, enclosures, and candidate boxes -/

/-- Exact rational weight `a_m = 2 / (m * 3^m)`. -/
def weightQ (m : ℕ) : ℚ := 2 / ((m : ℚ) * 3 ^ m)

/-- Upper tail enclosure `U_m = (9/8) * a_m`. -/
def tailQ (m : ℕ) : ℚ := (9 / 8 : ℚ) * weightQ m

/-- A closed rational interval `[I.1, I.2]`. -/
abbrev Box := ℚ × ℚ

def boxMem (x : ℝ) (I : Box) : Prop := (I.1 : ℝ) ≤ x ∧ x ≤ (I.2 : ℝ)

def boxSub (I' I : Box) : Prop := I.1 ≤ I'.1 ∧ I'.2 ≤ I.2

theorem boxMem_of_sub {x : ℝ} {I' I : Box} (h : boxSub I' I) (hx : boxMem x I') :
    boxMem x I :=
  ⟨(by exact_mod_cast h.1 : (I.1 : ℝ) ≤ I'.1).trans hx.1,
   hx.2.trans (by exact_mod_cast h.2 : (I'.2 : ℝ) ≤ I.2)⟩

theorem weightQ_pos {m : ℕ} (hm : 0 < m) : (0 : ℚ) < weightQ m := by
  unfold weightQ
  positivity

theorem weightQ_cast (m : ℕ) : (weightQ m : ℝ) = aval m := by
  unfold weightQ aval
  push_cast
  rfl

theorem tailQ_pos {m : ℕ} (hm : 0 < m) : (0 : ℚ) < tailQ m := by
  unfold tailQ
  have := weightQ_pos hm
  positivity

theorem weightQ_step {m : ℕ} (hm : 0 < m) : 9 * weightQ (m + 2) < weightQ m := by
  unfold weightQ
  have hmQ : (0 : ℚ) < m := by exact_mod_cast hm
  have h3 : (0 : ℚ) < 3 ^ m := by positivity
  rw [pow_add, show (3 : ℚ) ^ 2 = 9 by norm_num]
  have h1 : 9 * (2 / (((m + 2 : ℕ) : ℚ) * (3 ^ m * 9))) = 2 / (((m : ℚ) + 2) * 3 ^ m) := by
    push_cast
    field_simp
  rw [h1]
  exact div_lt_div_of_pos_left (by norm_num) (by positivity) (by nlinarith)

theorem weightQ_two_step {m : ℕ} (hm : 0 < m) : 81 * weightQ (m + 4) < weightQ m := by
  have h1 := weightQ_step hm
  have h2 := weightQ_step (m := m + 2) (by omega)
  linarith

theorem weightQ_anti {m n : ℕ} (hm : 0 < m) (hmn : m ≤ n) : weightQ n ≤ weightQ m := by
  unfold weightQ
  have hmQ : (0 : ℚ) < m := by exact_mod_cast hm
  have hnQ : (m : ℚ) ≤ n := by exact_mod_cast hmn
  have h3 : (3 : ℚ) ^ m ≤ 3 ^ n := pow_le_pow_right₀ (by norm_num) hmn
  exact div_le_div_of_nonneg_left (by norm_num) (by positivity)
    (mul_le_mul hnQ h3 (by positivity) (by positivity))

theorem tailQ_step_le {m : ℕ} (hm : 0 < m) : weightQ m + tailQ (m + 2) < tailQ m := by
  unfold tailQ
  have := weightQ_step hm
  linarith

theorem partialQ_cast (l : ℕ → ℕ) (u : ℕ) :
    (partialQ l u : ℝ) = through l (singleLabel 0) u := by
  simp [partialQ, through, oddTerm, aval, Rat.cast_sum, apply_ite]

theorem oddTerm_zero_nonneg (l : ℕ → ℕ) (k : ℕ) : 0 ≤ oddTerm l (singleLabel 0) k := by
  unfold oddTerm singleLabel
  have := aval_nonneg k
  split_ifs <;> positivity

theorem oddTerm_zero_le (l : ℕ → ℕ) (k : ℕ) :
    oddTerm l (singleLabel 0) k ≤ if k % 2 = 1 then aval k else 0 := by
  unfold oddTerm singleLabel
  have := aval_nonneg k
  split_ifs <;> simp [this]

private lemma singleLabel_zero_bounded : bounded 1 (singleLabel 0) := by
  intro j
  unfold singleLabel
  split <;> norm_num

/-- Every completion of any label stream `l` lies in the closed parent enclosure
`[partialQ l (m - 1), partialQ l (m - 1) + tailQ m]` for every odd `m ≥ 1`. -/
theorem tail_enclosure (l : ℕ → ℕ) {m : ℕ} (hm : m % 2 = 1) :
    boxMem (value l (singleLabel 0)) (partialQ l (m - 1), partialQ l (m - 1) + tailQ m) := by
  have hmpos : 0 < m := by omega
  have hsum : Summable (oddTerm l (singleLabel 0)) :=
    summable_oddTerm l singleLabel_zero_bounded
  have hsplit := hsum.sum_add_tsum_nat_add m
  have hpref : ∑ i ∈ range m, oddTerm l (singleLabel 0) i = (partialQ l (m - 1) : ℝ) := by
    rw [partialQ_cast, through, Nat.sub_add_cancel hmpos]
  rw [hpref] at hsplit
  have hval : value l (singleLabel 0) =
      (partialQ l (m - 1) : ℝ) + ∑' k, oddTerm l (singleLabel 0) (k + m) := hsplit.symm
  constructor
  · rw [hval]
    have hnn : 0 ≤ ∑' k, oddTerm l (singleLabel 0) (k + m) :=
      tsum_nonneg fun k => oddTerm_zero_nonneg l (k + m)
    linarith
  · rw [hval, Rat.cast_add]
    have htail_le : ∑' k, oddTerm l (singleLabel 0) (k + m) ≤ (tailQ m : ℝ) := by
      let f : ℕ → ℝ := fun k => oddTerm l (singleLabel 0) (k + m)
      have hf_sum : Summable f := (summable_nat_add_iff m).mpr hsum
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
        refine (hf_sum.comp_injective (fun a b h => by omega)).tsum_le_tsum (fun t => ?_) hgeom
        refine (oddTerm_zero_le l (2 * t + m)).trans ?_
        have hmo : (2 * t + m) % 2 = 1 := by omega
        rw [ite_eq_left hmo]
        unfold aval
        have hmR : (0 : ℝ) < m := by exact_mod_cast hmpos
        have htm : (m : ℝ) ≤ (2 * t + m : ℕ) := by exact_mod_cast (show m ≤ 2 * t + m by omega)
        have hpow : (3 : ℝ) ^ (2 * t + m) = 3 ^ m * 9 ^ t := by
          rw [pow_add, pow_mul, show (3 : ℝ) ^ 2 = 9 by norm_num, mul_comm]
        rw [hpow, one_div, inv_pow, ← div_eq_mul_inv, div_div]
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
    linarith

theorem partialQ_mono (l : ℕ → ℕ) {u v : ℕ} (huv : u ≤ v) :
    partialQ l u ≤ partialQ l v := by
  unfold partialQ
  apply sum_le_sum_of_subset_of_nonneg (range_mono (Nat.succ_le_succ huv))
  intro k _ _
  split_ifs
  · unfold singleLabel
    split_ifs <;> positivity
  · exact le_rfl

/-- Exact nesting of parent boxes along ANY label stream `l`: for odd `m₁ ≤ m₂`,
`I_{m₂} ⊆ I_{m₁}`. -/
theorem parentBox_nest (l : ℕ → ℕ) {m₁ m₂ : ℕ} (h1 : m₁ % 2 = 1) (h2 : m₂ % 2 = 1)
    (hle : m₁ ≤ m₂) :
    boxSub (partialQ l (m₂ - 1), partialQ l (m₂ - 1) + tailQ m₂)
      (partialQ l (m₁ - 1), partialQ l (m₁ - 1) + tailQ m₁) := by
  obtain ⟨k, rfl⟩ : ∃ k, m₂ = m₁ + 2 * k := ⟨(m₂ - m₁) / 2, by omega⟩
  induction k with
  | zero => exact ⟨le_rfl, le_rfl⟩
  | succ k ih =>
    have hstep : boxSub
        (partialQ l (m₁ + 2 * (k + 1) - 1),
          partialQ l (m₁ + 2 * (k + 1) - 1) + tailQ (m₁ + 2 * (k + 1)))
        (partialQ l (m₁ + 2 * k - 1),
          partialQ l (m₁ + 2 * k - 1) + tailQ (m₁ + 2 * k)) := by
      let m := m₁ + 2 * k
      have hmpos : 0 < m := by omega
      have hmo : m % 2 = 1 := by omega
      have hme : (m + 1) % 2 = 0 := by omega
      have hdiff : partialQ l (m + 1) =
          partialQ l (m - 1) + if l m = 0 then weightQ m else 0 := by
        unfold partialQ
        have h1' : m + 1 + 1 = m + 1 + 1 := rfl
        rw [sum_range_succ, sum_range_succ, Nat.sub_add_cancel hmpos]
        simp only [hmo, hme, ite_true, show ¬ (0 = 1) by decide, ite_false, add_zero,
          singleLabel, weightQ]
        split_ifs <;> norm_num
      have hEq1 : m₁ + 2 * (k + 1) - 1 = m + 1 := by omega
      have hEq2 : m₁ + 2 * (k + 1) = m + 2 := by omega
      have hEq3 : m₁ + 2 * k - 1 = m - 1 := rfl
      have hEq4 : m₁ + 2 * k = m := rfl
      unfold boxSub
      dsimp only
      rw [hEq1, hEq2, hEq3, hEq4, hdiff]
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

/-- Candidate branch 0 (identity permutation: slot `m` gets label 0) and
candidate branch 1 (swap 0 and 1: slot `m + 2` gets label 0). -/
def cand0 (r : ℕ) : P r := 1

def cand1 {r : ℕ} (hw : 2 ≤ width r) : P r :=
  Equiv.swap ⟨0, by omega⟩ ⟨1, by omega⟩

def childBox0 (S : ℚ) (m w : ℕ) : Box :=
  (S + weightQ m, S + weightQ m + tailQ (m + 2 * w))

def childBox1 (S : ℚ) (m w : ℕ) : Box :=
  (S + weightQ (m + 2), S + weightQ (m + 2) + tailQ (m + 2 * w))

theorem childBox0_sub (S : ℚ) {m w : ℕ} (hm : 0 < m) (hw : 1 ≤ w) :
    boxSub (childBox0 S m w) (S, S + tailQ m) := by
  have h1 := weightQ_pos hm
  have h2 : tailQ (m + 2 * w) ≤ tailQ (m + 2) := by
    unfold tailQ
    exact mul_le_mul_of_nonneg_left (weightQ_anti (by omega) (by omega)) (by norm_num)
  have h3 := tailQ_step_le hm
  unfold boxSub childBox0
  exact ⟨by linarith, by linarith⟩

theorem childBox1_sub (S : ℚ) {m w : ℕ} (hm : 0 < m) (hw : 2 ≤ w) :
    boxSub (childBox1 S m w) (S, S + tailQ m) := by
  have h1 := weightQ_pos (m := m + 2) (by omega)
  have h2 : tailQ (m + 2 * w) ≤ tailQ (m + 4) := by
    unfold tailQ
    exact mul_le_mul_of_nonneg_left (weightQ_anti (by omega) (by omega)) (by norm_num)
  have h3 := tailQ_step_le (m := m + 2) (by omega)
  have h4 := tailQ_step_le hm
  have h5 := weightQ_pos hm
  unfold boxSub childBox1
  exact ⟨by linarith, by linarith⟩

/-- Strict gap `> (7/8) * weightQ m` between the closed child boxes `J_1` and `J_0`
whenever `width ≥ 2`. -/
theorem childBox_gap (S : ℚ) {m w : ℕ} (hm : 0 < m) (hw : 2 ≤ w) :
    (childBox1 S m w).2 + (7 / 8 : ℚ) * weightQ m < (childBox0 S m w).1 := by
  unfold childBox0 childBox1 tailQ
  have h1 := weightQ_step hm
  have h2 := weightQ_two_step hm
  have h3 : weightQ (m + 2 * w) ≤ weightQ (m + 4) := weightQ_anti (by omega) (by omega)
  linarith

/-- If a block `[m, m + 2w)` assigns label `0` solely to `m + 2*t0` (`t0 < w`),
then `partialQ` advances by exactly `weightQ (m + 2*t0)`. -/
theorem partialQ_block_advance (l : ℕ → ℕ) {m w t0 : ℕ} (hm : m % 2 = 1) (ht0 : t0 < w)
    (hzero : l (m + 2 * t0) = 0)
    (hother : ∀ t < w, t ≠ t0 → l (m + 2 * t) ≠ 0) :
    partialQ l (m + 2 * w - 1) = partialQ l (m - 1) + weightQ (m + 2 * t0) := by
  have hmpos : 0 < m := by omega
  unfold partialQ
  have hlen : m + 2 * w - 1 + 1 = m + 2 * w := by omega
  have hlen0 : m - 1 + 1 = m := by omega
  rw [hlen, hlen0, sum_range_add]
  congr 1
  have hmem : 2 * t0 ∈ range (2 * w) := mem_range.mpr (by omega)
  rw [sum_eq_single (2 * t0)]
  · have hmo : (m + 2 * t0) % 2 = 1 := by omega
    simp [hmo, singleLabel, hzero, weightQ]
  · intro k hk hne
    have hlt : k < 2 * w := mem_range.mp hk
    by_cases hpar : (m + k) % 2 = 1
    · have hke : k % 2 = 0 := by omega
      let t := k / 2
      have hkt : k = 2 * t := by omega
      have htne : t ≠ t0 := by omega
      have hne0 := hother t (by omega) htne
      rw [hkt]
      simp [singleLabel, hne0]
    · simp [hpar]
  · intro hnot; exact (hnot hmem).elim

/-! ### 2. Exact rational interval Horner arithmetic and MVT certification -/

def boxAdd (a b : Box) : Box := (a.1 + b.1, a.2 + b.2)

def boxMul (a b : Box) : Box :=
  let p1 := a.1 * b.1
  let p2 := a.1 * b.2
  let p3 := a.2 * b.1
  let p4 := a.2 * b.2
  (min (min p1 p2) (min p3 p4), max (max p1 p2) (max p3 p4))

theorem boxAdd_mem {x y : ℝ} {a b : Box} (hx : boxMem x a) (hy : boxMem y b) :
    boxMem (x + y) (boxAdd a b) := by
  unfold boxMem boxAdd at *
  push_cast
  exact ⟨by linarith [hx.1, hy.1], by linarith [hx.2, hy.2]⟩

private lemma mul_mem_corners {x y a1 a2 b1 b2 : ℝ}
    (hx1 : a1 ≤ x) (hx2 : x ≤ a2) (hy1 : b1 ≤ y) (hy2 : y ≤ b2) :
    min (min (a1 * b1) (a1 * b2)) (min (a2 * b1) (a2 * b2)) ≤ x * y ∧
    x * y ≤ max (max (a1 * b1) (a1 * b2)) (max (a2 * b1) (a2 * b2)) := by
  have step (u v1 v2 : ℝ) (hv1 : v1 ≤ y) (hv2 : y ≤ v2) :
      min (u * v1) (u * v2) ≤ u * y ∧ u * y ≤ max (u * v1) (u * v2) := by
    by_cases hu : 0 ≤ u
    · exact ⟨min_le_of_left_le (mul_le_mul_of_nonneg_left hv1 hu),
             le_max_of_le_right (mul_le_mul_of_nonneg_left hv2 hu)⟩
    · have hu' : u ≤ 0 := le_of_not_ge hu
      exact ⟨min_le_of_right_le (mul_le_mul_of_nonpos_left hv2 hu'),
             le_max_of_le_left (mul_le_mul_of_nonpos_left hv1 hu')⟩
  have h1 := step a1 b1 b2 hy1 hy2
  have h2 := step a2 b1 b2 hy1 hy2
  constructor
  · by_cases hy : 0 ≤ y
    · exact (min_le_left _ _).trans (h1.1.trans (mul_le_mul_of_nonneg_right hx1 hy))
    · exact (min_le_right _ _).trans (h2.1.trans (mul_le_mul_of_nonpos_right hx2 (le_of_not_ge hy)))
  · by_cases hy : 0 ≤ y
    · exact (mul_le_mul_of_nonneg_right hx2 hy).trans (h2.2.trans (le_max_right _ _))
    · exact (mul_le_mul_of_nonpos_right hx1 (le_of_not_ge hy)).trans (h1.2.trans (le_max_left _ _))

theorem boxMul_mem {x y : ℝ} {a b : Box} (hx : boxMem x a) (hy : boxMem y b) :
    boxMem (x * y) (boxMul a b) := by
  unfold boxMem boxMul at *
  simp only [Rat.cast_min, Rat.cast_max, Rat.cast_mul]
  exact mul_mem_corners hx.1 hx.2 hy.1 hy.2

theorem boxAdd_mono {a' a b' b : Box} (ha : boxSub a' a) (hb : boxSub b' b) :
    boxSub (boxAdd a' b') (boxAdd a b) :=
  ⟨add_le_add ha.1 hb.1, add_le_add ha.2 hb.2⟩

theorem boxMul_mono {a' a b' b : Box} (ha : boxSub a' a) (hb : boxSub b' b)
    (ha' : a'.1 ≤ a'.2) (hb' : b'.1 ≤ b'.2) :
    boxSub (boxMul a' b') (boxMul a b) := by
  have corner (u v : ℚ) (hu : a.1 ≤ u ∧ u ≤ a.2) (hv : b.1 ≤ v ∧ v ≤ b.2) :
      (boxMul a b).1 ≤ u * v ∧ u * v ≤ (boxMul a b).2 := by
    have hR := boxMul_mem (x := (u : ℝ)) (y := (v : ℝ))
      ⟨by exact_mod_cast hu.1, by exact_mod_cast hu.2⟩
      ⟨by exact_mod_cast hv.1, by exact_mod_cast hv.2⟩
    unfold boxMem at hR
    exact ⟨by exact_mod_cast hR.1, by exact_mod_cast hR.2⟩
  have c1 := corner a'.1 b'.1 ⟨ha.1, ha'.trans ha.2⟩ ⟨hb.1, hb'.trans hb.2⟩
  have c2 := corner a'.1 b'.2 ⟨ha.1, ha'.trans ha.2⟩ ⟨hb.1.trans hb', hb.2⟩
  have c3 := corner a'.2 b'.1 ⟨ha.1.trans ha', ha.2⟩ ⟨hb.1, hb'.trans hb.2⟩
  have c4 := corner a'.2 b'.2 ⟨ha.1.trans ha', ha.2⟩ ⟨hb.1.trans hb', hb.2⟩
  unfold boxSub boxMul
  refine ⟨le_min (le_min c1.1 c2.1) (le_min c3.1 c4.1),
          max_le (max_le c1.2 c2.2) (max_le c3.2 c4.2)⟩

/-- Convert a coefficient list (ascending degree) to a rational polynomial (proof-only). -/
noncomputable def toPoly : List ℤ → Polynomial ℚ
  | [] => 0
  | a :: rest => Polynomial.C (a : ℚ) + Polynomial.X * toPoly rest

/-- Exact rational Horner evaluation of a coefficient list at `x : ℚ`. -/
def evalListQ : List ℤ → ℚ → ℚ
  | [], _ => 0
  | a :: rest, x => (a : ℚ) + x * evalListQ rest x

theorem evalListQ_cast (cs : List ℤ) (x : ℚ) :
    (evalListQ cs x : ℝ) = Polynomial.aeval (x : ℝ) (toPoly cs) := by
  induction cs with
  | nil => simp [evalListQ, toPoly]
  | cons a rest ih =>
    simp [evalListQ, toPoly, ih]

/-- Exact rational interval Horner evaluation of `toPoly cs` on box `I`. -/
def evalBox : List ℤ → Box → Box
  | [], _ => (0, 0)
  | a :: rest, I => boxAdd ((a : ℚ), (a : ℚ)) (boxMul I (evalBox rest I))

theorem evalBox_mem (cs : List ℤ) {x : ℝ} {I : Box} (hx : boxMem x I) :
    boxMem (Polynomial.aeval x (toPoly cs)) (evalBox cs I) := by
  induction cs with
  | nil => simp [evalBox, toPoly, boxMem]
  | cons a rest ih =>
    simp only [evalBox, toPoly, map_add, Polynomial.aeval_C, map_mul, Polynomial.aeval_X]
    exact boxAdd_mem (by simp [boxMem]) (boxMul_mem hx ih)

theorem evalBox_valid (cs : List ℤ) {I : Box} (hI : I.1 ≤ I.2) :
    (evalBox cs I).1 ≤ (evalBox cs I).2 := by
  have h := evalBox_mem cs (x := (I.1 : ℝ)) ⟨le_rfl, by exact_mod_cast hI⟩
  exact_mod_cast h.1.trans h.2

theorem evalBox_mono (cs : List ℤ) {I' I : Box} (hI' : I'.1 ≤ I'.2) (hsub : boxSub I' I) :
    boxSub (evalBox cs I') (evalBox cs I) := by
  induction cs with
  | nil => exact ⟨le_rfl, le_rfl⟩
  | cons a rest ih =>
    exact boxAdd_mono ⟨le_rfl, le_rfl⟩ (boxMul_mono hsub ih hI' (evalBox_valid rest hI'))

/-- Interval Horner enclosures converge to the true polynomial value as boxes shrink to `X`. -/
theorem evalBox_tendsto (cs : List ℤ) {X : ℝ} {I : ℕ → Box}
    (hlo : Tendsto (fun n => ((I n).1 : ℝ)) atTop (𝓝 X))
    (hhi : Tendsto (fun n => ((I n).2 : ℝ)) atTop (𝓝 X)) :
    Tendsto (fun n => ((evalBox cs (I n)).1 : ℝ)) atTop (𝓝 (Polynomial.aeval X (toPoly cs))) ∧
    Tendsto (fun n => ((evalBox cs (I n)).2 : ℝ)) atTop (𝓝 (Polynomial.aeval X (toPoly cs))) := by
  induction cs with
  | nil =>
    simp [evalBox, toPoly]
  | cons a rest ih =>
    obtain ⟨h1, h2⟩ := ih
    have hp1 : Tendsto (fun n => ((I n).1 : ℝ) * ((evalBox rest (I n)).1 : ℝ)) atTop
        (𝓝 (X * Polynomial.aeval X (toPoly rest))) := hlo.mul h1
    have hp2 : Tendsto (fun n => ((I n).1 : ℝ) * ((evalBox rest (I n)).2 : ℝ)) atTop
        (𝓝 (X * Polynomial.aeval X (toPoly rest))) := hlo.mul h2
    have hp3 : Tendsto (fun n => ((I n).2 : ℝ) * ((evalBox rest (I n)).1 : ℝ)) atTop
        (𝓝 (X * Polynomial.aeval X (toPoly rest))) := hhi.mul h1
    have hp4 : Tendsto (fun n => ((I n).2 : ℝ) * ((evalBox rest (I n)).2 : ℝ)) atTop
        (𝓝 (X * Polynomial.aeval X (toPoly rest))) := hhi.mul h2
    have hmin : Tendsto (fun n => ((boxMul (I n) (evalBox rest (I n))).1 : ℝ)) atTop
        (𝓝 (X * Polynomial.aeval X (toPoly rest))) := by
      simpa [boxMul, min_self] using (hp1.min hp2).min (hp3.min hp4)
    have hmax : Tendsto (fun n => ((boxMul (I n) (evalBox rest (I n))).2 : ℝ)) atTop
        (𝓝 (X * Polynomial.aeval X (toPoly rest))) := by
      simpa [boxMul, max_self] using (hp1.max hp2).max (hp3.max hp4)
    constructor
    · simpa [evalBox, boxAdd, toPoly] using tendsto_const_nhds.add hmin
    · simpa [evalBox, boxAdd, toPoly] using tendsto_const_nhds.add hmax

/-! ### Polynomial list algebra, Wronskian, and Mean Value Theorem -/

def listAdd : List ℤ → List ℤ → List ℤ
  | [], ys => ys
  | xs, [] => xs
  | x :: xs, y :: ys => (x + y) :: listAdd xs ys

def listNeg (xs : List ℤ) : List ℤ := xs.map (-·)

def listSub (xs ys : List ℤ) : List ℤ := listAdd xs (listNeg ys)

def listScale (c : ℤ) (xs : List ℤ) : List ℤ := xs.map (c * ·)

def listMul : List ℤ → List ℤ → List ℤ
  | [], _ => []
  | x :: xs, ys => listAdd (listScale x ys) (0 :: listMul xs ys)

def listDeriv : List ℤ → List ℤ
  | [] => []
  | _ :: xs => listAdd xs (0 :: listDeriv xs)

/-- Exact polynomial Wronskian `P' * Q - P * Q'` on coefficient lists. -/
def wronskian (p q : List ℤ) : List ℤ :=
  listSub (listMul (listDeriv p) q) (listMul p (listDeriv q))

theorem toPoly_listAdd (xs ys : List ℤ) :
    toPoly (listAdd xs ys) = toPoly xs + toPoly ys := by
  induction xs generalizing ys with
  | nil => simp [listAdd, toPoly]
  | cons x xs ih =>
    cases ys with
    | nil => simp [listAdd, toPoly]
    | cons y ys =>
      simp only [listAdd, toPoly, Int.cast_add, map_add, ih]
      ring

theorem toPoly_listNeg (xs : List ℤ) : toPoly (listNeg xs) = -toPoly xs := by
  induction xs with
  | nil => simp [listNeg, toPoly]
  | cons x xs ih =>
    change toPoly ((-x) :: listNeg xs) = -(Polynomial.C (x : ℚ) + Polynomial.X * toPoly xs)
    simp only [toPoly, Int.cast_neg, map_neg, ih]
    ring

theorem toPoly_listSub (xs ys : List ℤ) :
    toPoly (listSub xs ys) = toPoly xs - toPoly ys := by
  rw [listSub, toPoly_listAdd, toPoly_listNeg, sub_eq_add_neg]

theorem toPoly_listScale (c : ℤ) (xs : List ℤ) :
    toPoly (listScale c xs) = Polynomial.C (c : ℚ) * toPoly xs := by
  induction xs with
  | nil => simp [listScale, toPoly]
  | cons x xs ih =>
    change toPoly ((c * x) :: listScale c xs) =
      Polynomial.C (c : ℚ) * (Polynomial.C (x : ℚ) + Polynomial.X * toPoly xs)
    simp only [toPoly, Int.cast_mul, map_mul, ih]
    ring

theorem toPoly_listMul (xs ys : List ℤ) :
    toPoly (listMul xs ys) = toPoly xs * toPoly ys := by
  induction xs with
  | nil => simp [listMul, toPoly]
  | cons x xs ih =>
    simp only [listMul, toPoly_listAdd, toPoly_listScale, toPoly, Int.cast_zero, map_zero,
      zero_add, ih]
    ring

theorem toPoly_listDeriv (xs : List ℤ) :
    toPoly (listDeriv xs) = Polynomial.derivative (toPoly xs) := by
  induction xs with
  | nil => simp [listDeriv, toPoly]
  | cons x xs ih =>
    simp only [listDeriv, toPoly_listAdd, toPoly, Int.cast_zero, map_zero, zero_add, ih,
      Polynomial.derivative_add, Polynomial.derivative_C, Polynomial.derivative_mul,
      Polynomial.derivative_X, one_mul]

theorem toPoly_wronskian (p q : List ℤ) :
    toPoly (wronskian p q) =
      Polynomial.derivative (toPoly p) * toPoly q - toPoly p * Polynomial.derivative (toPoly q) := by
  simp [wronskian, toPoly_listSub, toPoly_listMul, toPoly_listDeriv]

theorem hasDerivAt_toPoly (cs : List ℤ) (x : ℝ) :
    HasDerivAt (fun t : ℝ => Polynomial.aeval t (toPoly cs))
      (Polynomial.aeval x (toPoly (listDeriv cs))) x := by
  induction cs with
  | nil =>
    simpa [toPoly, listDeriv] using hasDerivAt_const x (0 : ℝ)
  | cons a rest ih =>
    have h1 := (hasDerivAt_const x (a : ℝ)).add ((hasDerivAt_id x).mul ih)
    have hfun : ((fun _ : ℝ => (a : ℝ)) + id * fun t : ℝ => Polynomial.aeval t (toPoly rest)) =
        (fun t : ℝ => Polynomial.aeval t (toPoly (a :: rest))) := by
      funext t
      simp [toPoly]
    rw [hfun] at h1
    simpa [listDeriv, toPoly_listAdd, toPoly] using h1

/-- Real rational function evaluation `P(x) / Q(x)`. -/
noncomputable def evalR (p q : List ℤ) (x : ℝ) : ℝ :=
  Polynomial.aeval x (toPoly p) / Polynomial.aeval x (toPoly q)

/-- Exact rational function evaluation `P(x) / Q(x)` on `ℚ`. -/
def evalRatQ (p q : List ℤ) (x : ℚ) : ℚ :=
  evalListQ p x / evalListQ q x

theorem evalRatQ_cast (p q : List ℤ) (x : ℚ) :
    (evalRatQ p q x : ℝ) = evalR p q (x : ℝ) := by
  simp [evalRatQ, evalR, evalListQ_cast]

theorem hasDerivAt_evalR (p q : List ℤ) (x : ℝ) (hq : Polynomial.aeval x (toPoly q) ≠ 0) :
    HasDerivAt (evalR p q)
      (Polynomial.aeval x (toPoly (wronskian p q)) / Polynomial.aeval x (toPoly q) ^ 2) x := by
  have h := (hasDerivAt_toPoly p x).div (hasDerivAt_toPoly q x) hq
  have hnum : Polynomial.aeval x (toPoly (listDeriv p)) * Polynomial.aeval x (toPoly q) -
      Polynomial.aeval x (toPoly p) * Polynomial.aeval x (toPoly (listDeriv q)) =
      Polynomial.aeval x (toPoly (wronskian p q)) := by
    simp [wronskian, toPoly_listSub, toPoly_listMul]
  rw [hnum] at h
  exact h

/-- Extract strictly positive magnitude bounds `(lo, hi)` when a box excludes zero. -/
def signedBounds (b : Box) : Option (ℚ × ℚ) :=
  if 0 < b.1 then some (b.1, b.2)
  else if b.2 < 0 then some (-b.2, -b.1)
  else none

/-- Exact rational derivative certificate for `R = P / Q` on closed box `I`.
Returns `some (c, C)` with `0 < c ≤ 1 ≤ C` guaranteeing `Q ≠ 0` and
`c ≤ |R'| ≤ C` with constant derivative sign throughout `I`. -/
def certify (p q : List ℤ) (I : Box) : Option (ℚ × ℚ) :=
  match signedBounds (evalBox q I), signedBounds (evalBox (wronskian p q) I) with
  | some (d, D), some (h, H) => some (min 1 (h / D ^ 2), max 1 (H / d ^ 2))
  | _, _ => none

/-- Endpoint image enclosure of `R = P / Q` on a monotone box `J`. -/
def imageBox (p q : List ℤ) (J : Box) : Box :=
  let v1 := evalRatQ p q J.1
  let v2 := evalRatQ p q J.2
  (min v1 v2, max v1 v2)

private lemma signedBounds_spec {b : Box} {d D : ℚ} (h : signedBounds b = some (d, D))
    (hb : b.1 ≤ b.2) :
    0 < d ∧ d ≤ D ∧
    ((0 < b.1 ∧ d = b.1 ∧ D = b.2) ∨ (b.2 < 0 ∧ d = -b.2 ∧ D = -b.1)) := by
  unfold signedBounds at h
  split_ifs at h with h1 h2
  · cases h
    exact ⟨h1, hb, Or.inl ⟨h1, rfl, rfl⟩⟩
  · cases h
    exact ⟨by linarith, by linarith, Or.inr ⟨h2, rfl, rfl⟩⟩

private lemma signedBounds_mono {b' b : Box} {d D : ℚ} (hb' : b'.1 ≤ b'.2) (hsub : boxSub b' b)
    (hs : signedBounds b = some (d, D)) :
    ∃ d' D', signedBounds b' = some (d', D') ∧ d ≤ d' ∧ D' ≤ D := by
  have hb : b.1 ≤ b.2 := hsub.1.trans (hb'.trans hsub.2)
  obtain ⟨_, _, hcase⟩ := signedBounds_spec hs hb
  rcases hcase with ⟨hpos, rfl, rfl⟩ | ⟨hneg, rfl, rfl⟩
  · have hpos' : 0 < b'.1 := lt_of_lt_of_le hpos hsub.1
    refine ⟨b'.1, b'.2, ?_, hsub.1, hsub.2⟩
    simp [signedBounds, hpos']
  · have hneg' : b'.2 < 0 := lt_of_le_of_lt hsub.2 hneg
    have hnot : ¬ (0 < b'.1) := by linarith
    refine ⟨-b'.2, -b'.1, ?_, by linarith [hsub.2], by linarith [hsub.1]⟩
    simp [signedBounds, hnot, hneg']

/-- **Nested Future Stability of Certification.**
Once `certify p q I` succeeds with `(c, C)`, it automatically succeeds on every
nested subbox `I' ⊆ I` with improved bounds `c ≤ c'` and `C' ≤ C`. -/
theorem certify_mono (p q : List ℤ) {I' I : Box} {c C : ℚ}
    (hI' : I'.1 ≤ I'.2) (hsub : boxSub I' I) (hc : certify p q I = some (c, C)) :
    ∃ c' C', certify p q I' = some (c', C') ∧ c ≤ c' ∧ C' ≤ C := by
  unfold certify at hc ⊢
  cases hq : signedBounds (evalBox q I) with
  | none => rw [hq] at hc; cases hc
  | some qB =>
    cases hw : signedBounds (evalBox (wronskian p q) I) with
    | none => rw [hq, hw] at hc; cases hc
    | some wB =>
      rw [hq, hw] at hc
      cases hc
      obtain ⟨d', D', hq', hd, hD⟩ :=
        signedBounds_mono (evalBox_valid q hI') (evalBox_mono q hI' hsub) hq
      obtain ⟨h', H', hw', hh, hH⟩ :=
        signedBounds_mono (evalBox_valid (wronskian p q) hI')
          (evalBox_mono (wronskian p q) hI' hsub) hw
      have hI : I.1 ≤ I.2 := hsub.1.trans (hI'.trans hsub.2)
      obtain ⟨hd0, hdD, _⟩ := signedBounds_spec hq (evalBox_valid q hI)
      obtain ⟨hh0, hhH, _⟩ := signedBounds_spec hw (evalBox_valid (wronskian p q) hI)
      obtain ⟨hd'0, hd'D', _⟩ := signedBounds_spec hq' (evalBox_valid q hI')
      obtain ⟨hh'0, hh'H', _⟩ := signedBounds_spec hw' (evalBox_valid (wronskian p q) hI')
      refine ⟨min 1 (h' / D' ^ 2), max 1 (H' / d' ^ 2), by simp [hq', hw'], ?_, ?_⟩
      · refine min_le_min le_rfl ?_
        have hDsq : D' ^ 2 ≤ qB.2 ^ 2 := sq_le_sq.mpr (by
          rw [abs_of_pos (lt_of_lt_of_le hd'0 hd'D'), abs_of_pos (lt_of_lt_of_le hd0 hdD)]
          exact hD)
        exact div_le_div₀ hh'0.le hh (sq_pos_of_pos (lt_of_lt_of_le hd'0 hd'D')) hDsq
      · refine max_le_max le_rfl ?_
        have hdsq : qB.1 ^ 2 ≤ d' ^ 2 := sq_le_sq.mpr (by
          rw [abs_of_pos hd0, abs_of_pos hd'0]
          exact hd)
        exact div_le_div₀ (hh0.le.trans hhH) hH (sq_pos_of_pos hd0) hdsq

/-- **Calculus / Mean Value Theorem Specification of `certify`.**
On a certified box `I`, `Q` has no zero and `R = P/Q` is strictly monotone
(either increasing or decreasing) with two-sided slope bounds `0 < c ≤ |R'| ≤ C`. -/
theorem certify_spec (p q : List ℤ) {I : Box} {c C : ℚ}
    (hI : I.1 ≤ I.2) (hc : certify p q I = some (c, C)) :
    0 < c ∧ c ≤ 1 ∧ 1 ≤ C ∧
    (∀ x, boxMem x I → Polynomial.aeval x (toPoly q) ≠ 0) ∧
    ((∀ x y, boxMem x I → boxMem y I → x ≤ y →
        (c : ℝ) * (y - x) ≤ evalR p q y - evalR p q x ∧
        evalR p q y - evalR p q x ≤ (C : ℝ) * (y - x)) ∨
     (∀ x y, boxMem x I → boxMem y I → x ≤ y →
        (c : ℝ) * (y - x) ≤ evalR p q x - evalR p q y ∧
        evalR p q x - evalR p q y ≤ (C : ℝ) * (y - x))) := by
  unfold certify at hc
  cases hq : signedBounds (evalBox q I) with
  | none => rw [hq] at hc; cases hc
  | some qB =>
    cases hw : signedBounds (evalBox (wronskian p q) I) with
    | none => rw [hq, hw] at hc; cases hc
    | some wB =>
      rw [hq, hw] at hc
      cases hc
      obtain ⟨hd0, hdD, hqcase⟩ := signedBounds_spec hq (evalBox_valid q hI)
      obtain ⟨hh0, hhH, hwcase⟩ := signedBounds_spec hw (evalBox_valid (wronskian p q) hI)
      have hDpos : 0 < qB.2 := lt_of_lt_of_le hd0 hdD
      have hHpos : 0 < wB.2 := lt_of_lt_of_le hh0 hhH
      have hd0R : (0 : ℝ) < (qB.1 : ℝ) := by exact_mod_cast hd0
      have hD0R : (0 : ℝ) < (qB.2 : ℝ) := by exact_mod_cast hDpos
      have hh0R : (0 : ℝ) < (wB.1 : ℝ) := by exact_mod_cast hh0
      have hH0R : (0 : ℝ) < (wB.2 : ℝ) := by exact_mod_cast hHpos
      have hcpos : 0 < min (1 : ℚ) (wB.1 / qB.2 ^ 2) :=
        lt_min zero_lt_one (div_pos hh0 (sq_pos_of_pos hDpos))
      have hq_bounds (x : ℝ) (hx : boxMem x I) :
          (qB.1 : ℝ) ≤ |Polynomial.aeval x (toPoly q)| ∧
          |Polynomial.aeval x (toPoly q)| ≤ (qB.2 : ℝ) := by
        have hm := evalBox_mem q hx
        rcases hqcase with ⟨hpos, hd, hD⟩ | ⟨hneg, hd, hD⟩
        · have hxpos : 0 < Polynomial.aeval x (toPoly q) :=
            lt_of_lt_of_le (by exact_mod_cast hpos) hm.1
          rw [abs_of_pos hxpos, hd, hD]
          exact hm
        · have hxneg : Polynomial.aeval x (toPoly q) < 0 :=
            lt_of_le_of_lt hm.2 (by exact_mod_cast hneg)
          rw [abs_of_neg hxneg, hd, hD]
          push_cast
          exact ⟨by linarith [hm.2], by linarith [hm.1]⟩
      have hq_ne (x : ℝ) (hx : boxMem x I) : Polynomial.aeval x (toPoly q) ≠ 0 := by
        intro hz
        have h1 := (hq_bounds x hx).1
        rw [hz, abs_zero] at h1
        linarith
      have hq_sq (x : ℝ) (hx : boxMem x I) :
          (qB.1 : ℝ) ^ 2 ≤ Polynomial.aeval x (toPoly q) ^ 2 ∧
          Polynomial.aeval x (toPoly q) ^ 2 ≤ (qB.2 : ℝ) ^ 2 := by
        obtain ⟨h1, h2⟩ := hq_bounds x hx
        rw [← sq_abs (Polynomial.aeval x (toPoly q))]
        exact ⟨sq_le_sq.mpr (by rw [abs_of_pos hd0R, abs_abs]; exact h1),
               sq_le_sq.mpr (by rw [abs_abs, abs_of_pos hD0R]; exact h2)⟩
      refine ⟨hcpos, min_le_left _ _, le_max_left _ _, hq_ne, ?_⟩
      have mvt (x y : ℝ) (hx : boxMem x I) (hy : boxMem y I) (hxy : x < y) :
          ∃ ξ ∈ Set.Ioo x y,
            Polynomial.aeval ξ (toPoly (wronskian p q)) / Polynomial.aeval ξ (toPoly q) ^ 2 =
            (evalR p q y - evalR p q x) / (y - x) := by
        have hsub : Set.Icc x y ⊆ Set.Icc (I.1 : ℝ) (I.2 : ℝ) := fun t ht =>
          ⟨hx.1.trans ht.1, ht.2.trans hy.2⟩
        have hcont : ContinuousOn (evalR p q) (Set.Icc x y) := fun t ht =>
          (hasDerivAt_evalR p q t (hq_ne t (hsub ht))).continuousAt.continuousWithinAt
        have hderiv : ∀ t ∈ Set.Ioo x y, HasDerivAt (evalR p q)
            (Polynomial.aeval t (toPoly (wronskian p q)) / Polynomial.aeval t (toPoly q) ^ 2) t :=
          fun t ht => hasDerivAt_evalR p q t (hq_ne t (hsub ⟨ht.1.le, ht.2.le⟩))
        exact exists_hasDerivAt_eq_slope (evalR p q) _ hxy hcont hderiv
      have hminR : ((min (1 : ℚ) (wB.1 / qB.2 ^ 2) : ℚ) : ℝ) ≤ (wB.1 : ℝ) / (qB.2 : ℝ) ^ 2 := by
        push_cast
        exact min_le_right _ _
      have hmaxR : (wB.2 : ℝ) / (qB.1 : ℝ) ^ 2 ≤ ((max (1 : ℚ) (wB.2 / qB.1 ^ 2) : ℚ) : ℝ) := by
        push_cast
        exact le_max_right _ _
      rcases hwcase with ⟨hwpos, hh, hH⟩ | ⟨hwneg, hh, hH⟩
      · left
        intro x y hx hy hxy
        rcases eq_or_lt_of_le hxy with rfl | hlt
        · simp
        · obtain ⟨ξ, hξ, hslope⟩ := mvt x y hx hy hlt
          have hξI : boxMem ξ I := ⟨hx.1.trans hξ.1.le, hξ.2.le.trans hy.2⟩
          have hwξ := evalBox_mem (wronskian p q) hξI
          have hqξ := hq_sq ξ hξI
          have hqξ_pos : 0 < Polynomial.aeval ξ (toPoly q) ^ 2 :=
            lt_of_lt_of_le (sq_pos_of_pos hd0R) hqξ.1
          have hlow : ((min (1 : ℚ) (wB.1 / qB.2 ^ 2) : ℚ) : ℝ) ≤
              Polynomial.aeval ξ (toPoly (wronskian p q)) / Polynomial.aeval ξ (toPoly q) ^ 2 := by
            refine hminR.trans ?_
            have h1 : (wB.1 : ℝ) ≤ Polynomial.aeval ξ (toPoly (wronskian p q)) := by
              rw [hh]; exact hwξ.1
            exact div_le_div₀ (by linarith) h1 hqξ_pos hqξ.2
          have hhigh : Polynomial.aeval ξ (toPoly (wronskian p q)) / Polynomial.aeval ξ (toPoly q) ^ 2 ≤
              ((max (1 : ℚ) (wB.2 / qB.1 ^ 2) : ℚ) : ℝ) := by
            refine (div_le_div₀ hH0R.le ?_ (sq_pos_of_pos hd0R) hqξ.1).trans hmaxR
            rw [hH]; exact hwξ.2
          rw [hslope, le_div_iff₀ (sub_pos.mpr hlt)] at hlow
          rw [hslope, div_le_iff₀ (sub_pos.mpr hlt)] at hhigh
          exact ⟨hlow, hhigh⟩
      · right
        intro x y hx hy hxy
        rcases eq_or_lt_of_le hxy with rfl | hlt
        · simp
        · obtain ⟨ξ, hξ, hslope⟩ := mvt x y hx hy hlt
          have hξI : boxMem ξ I := ⟨hx.1.trans hξ.1.le, hξ.2.le.trans hy.2⟩
          have hwξ := evalBox_mem (wronskian p q) hξI
          have hqξ := hq_sq ξ hξI
          have hqξ_pos : 0 < Polynomial.aeval ξ (toPoly q) ^ 2 :=
            lt_of_lt_of_le (sq_pos_of_pos hd0R) hqξ.1
          have hlow : ((min (1 : ℚ) (wB.1 / qB.2 ^ 2) : ℚ) : ℝ) ≤
              (-Polynomial.aeval ξ (toPoly (wronskian p q))) / Polynomial.aeval ξ (toPoly q) ^ 2 := by
            refine hminR.trans ?_
            have h1 : (wB.1 : ℝ) ≤ -Polynomial.aeval ξ (toPoly (wronskian p q)) := by
              rw [hh]; push_cast; linarith [hwξ.2]
            exact div_le_div₀ (by linarith) h1 hqξ_pos hqξ.2
          have hhigh : (-Polynomial.aeval ξ (toPoly (wronskian p q))) / Polynomial.aeval ξ (toPoly q) ^ 2 ≤
              ((max (1 : ℚ) (wB.2 / qB.1 ^ 2) : ℚ) : ℝ) := by
            refine (div_le_div₀ hH0R.le ?_ (sq_pos_of_pos hd0R) hqξ.1).trans hmaxR
            rw [hH]; push_cast; linarith [hwξ.1]
          have hslope' : (-Polynomial.aeval ξ (toPoly (wronskian p q))) / Polynomial.aeval ξ (toPoly q) ^ 2 =
              (evalR p q x - evalR p q y) / (y - x) := by
            rw [neg_div, hslope]; ring
          rw [hslope', le_div_iff₀ (sub_pos.mpr hlt)] at hlow
          rw [hslope', div_le_iff₀ (sub_pos.mpr hlt)] at hhigh
          exact ⟨hlow, hhigh⟩

theorem imageBox_mem (p q : List ℤ) {I J : Box} {c C : ℚ} {x : ℝ}
    (hI : I.1 ≤ I.2) (hsub : boxSub J I) (hc : certify p q I = some (c, C))
    (hx : boxMem x J) : boxMem (evalR p q x) (imageBox p q J) := by
  obtain ⟨hc0, _, _, _, hmon⟩ := certify_spec p q hI hc
  have hcR : (0 : ℝ) < c := by exact_mod_cast hc0
  have hJ1 : boxMem (J.1 : ℝ) I := boxMem_of_sub hsub ⟨le_rfl, hx.1.trans hx.2⟩
  have hJ2 : boxMem (J.2 : ℝ) I := boxMem_of_sub hsub ⟨hx.1.trans hx.2, le_rfl⟩
  have hxI : boxMem x I := boxMem_of_sub hsub hx
  unfold imageBox boxMem
  simp only [Rat.cast_min, Rat.cast_max, evalRatQ_cast]
  rcases hmon with hinc | hdec
  · have h1 := (hinc (J.1 : ℝ) x hJ1 hxI hx.1).1
    have h2 := (hinc x (J.2 : ℝ) hxI hJ2 hx.2).1
    exact ⟨min_le_of_left_le (by nlinarith [hx.1]), le_max_of_le_right (by nlinarith [hx.2])⟩
  · have h1 := (hdec (J.1 : ℝ) x hJ1 hxI hx.1).1
    have h2 := (hdec x (J.2 : ℝ) hxI hJ2 hx.2).1
    exact ⟨min_le_of_right_le (by nlinarith [hx.2]), le_max_of_le_left (by nlinarith [hx.1])⟩

theorem imageBox_sub (p q : List ℤ) {I J : Box} {c C : ℚ}
    (hI : I.1 ≤ I.2) (hJ : J.1 ≤ J.2) (hsub : boxSub J I) (hc : certify p q I = some (c, C)) :
    boxSub (imageBox p q J) (imageBox p q I) := by
  have h1 := imageBox_mem p q hI ⟨le_rfl, le_rfl⟩ hc (boxMem_of_sub hsub ⟨le_rfl, by exact_mod_cast hJ⟩)
  have h2 := imageBox_mem p q hI ⟨le_rfl, le_rfl⟩ hc (boxMem_of_sub hsub ⟨by exact_mod_cast hJ, le_rfl⟩)
  unfold boxMem at h1 h2
  rw [← evalRatQ_cast] at h1 h2
  have h1' : (imageBox p q I).1 ≤ evalRatQ p q J.1 ∧ evalRatQ p q J.1 ≤ (imageBox p q I).2 :=
    ⟨by exact_mod_cast h1.1, by exact_mod_cast h1.2⟩
  have h2' : (imageBox p q I).1 ≤ evalRatQ p q J.2 ∧ evalRatQ p q J.2 ≤ (imageBox p q I).2 :=
    ⟨by exact_mod_cast h2.1, by exact_mod_cast h2.2⟩
  unfold boxSub imageBox
  exact ⟨le_min h1'.1 h2'.1, max_le h1'.2 h2'.2⟩

theorem imageBox_width_le (p q : List ℤ) {I : Box} {c C : ℚ}
    (hI : I.1 ≤ I.2) (hc : certify p q I = some (c, C)) :
    (imageBox p q I).2 - (imageBox p q I).1 ≤ C * (I.2 - I.1) := by
  obtain ⟨hc0, _, _, _, hmon⟩ := certify_spec p q hI hc
  have h1 : boxMem (I.1 : ℝ) I := ⟨le_rfl, by exact_mod_cast hI⟩
  have h2 : boxMem (I.2 : ℝ) I := ⟨by exact_mod_cast hI, le_rfl⟩
  have hIR : (I.1 : ℝ) ≤ (I.2 : ℝ) := by exact_mod_cast hI
  suffices hR : ((imageBox p q I).2 : ℝ) - ((imageBox p q I).1 : ℝ) ≤
      (C : ℝ) * ((I.2 : ℝ) - (I.1 : ℝ)) by exact_mod_cast hR
  unfold imageBox
  simp only [Rat.cast_min, Rat.cast_max, evalRatQ_cast]
  rcases hmon with hinc | hdec
  · obtain ⟨hlo, hhi⟩ := hinc (I.1 : ℝ) (I.2 : ℝ) h1 h2 hIR
    have hle : evalR p q (I.1 : ℝ) ≤ evalR p q (I.2 : ℝ) := by
      have : (0 : ℝ) < c := by exact_mod_cast hc0
      nlinarith
    rw [max_eq_right hle, min_eq_left hle]
    exact hhi
  · obtain ⟨hlo, hhi⟩ := hdec (I.1 : ℝ) (I.2 : ℝ) h1 h2 hIR
    have hle : evalR p q (I.2 : ℝ) ≤ evalR p q (I.1 : ℝ) := by
      have : (0 : ℝ) < c := by exact_mod_cast hc0
      nlinarith
    rw [max_eq_left hle, min_eq_right hle]
    exact hhi

theorem childImage_sep (p q : List ℤ) {I J0 J1 : Box} {c C gap : ℚ}
    (hI : I.1 ≤ I.2) (hJ0 : J0.1 ≤ J0.2) (hJ1 : J1.1 ≤ J1.2)
    (hsub0 : boxSub J0 I) (hsub1 : boxSub J1 I) (hc : certify p q I = some (c, C))
    (hgap0 : 0 ≤ gap) (hgap : J1.2 + gap < J0.1) :
    (imageBox p q J1).2 + c * gap < (imageBox p q J0).1 ∨
    (imageBox p q J0).2 + c * gap < (imageBox p q J1).1 := by
  obtain ⟨hc0, _, _, _, hmon⟩ := certify_spec p q hI hc
  have hcR : (0 : ℝ) < c := by exact_mod_cast hc0
  have h10 : boxMem (J0.1 : ℝ) I := boxMem_of_sub hsub0 ⟨le_rfl, by exact_mod_cast hJ0⟩
  have h20 : boxMem (J0.2 : ℝ) I := boxMem_of_sub hsub0 ⟨by exact_mod_cast hJ0, le_rfl⟩
  have h11 : boxMem (J1.1 : ℝ) I := boxMem_of_sub hsub1 ⟨le_rfl, by exact_mod_cast hJ1⟩
  have h21 : boxMem (J1.2 : ℝ) I := boxMem_of_sub hsub1 ⟨by exact_mod_cast hJ1, le_rfl⟩
  have hgap0R : (0 : ℝ) ≤ (gap : ℝ) := by exact_mod_cast hgap0
  have hgapR : (J1.2 : ℝ) + (gap : ℝ) < (J0.1 : ℝ) := by exact_mod_cast hgap
  rcases hmon with hinc | hdec
  · left
    suffices ((imageBox p q J1).2 : ℝ) + (c : ℝ) * (gap : ℝ) < ((imageBox p q J0).1 : ℝ) by
      exact_mod_cast this
    unfold imageBox
    simp only [Rat.cast_min, Rat.cast_max, evalRatQ_cast]
    have h0le : evalR p q (J0.1 : ℝ) ≤ evalR p q (J0.2 : ℝ) := by
      have := (hinc (J0.1 : ℝ) (J0.2 : ℝ) h10 h20 (by exact_mod_cast hJ0)).1
      have : (J0.1 : ℝ) ≤ J0.2 := by exact_mod_cast hJ0
      nlinarith
    have h1le : evalR p q (J1.1 : ℝ) ≤ evalR p q (J1.2 : ℝ) := by
      have := (hinc (J1.1 : ℝ) (J1.2 : ℝ) h11 h21 (by exact_mod_cast hJ1)).1
      have : (J1.1 : ℝ) ≤ J1.2 := by exact_mod_cast hJ1
      nlinarith
    have hsep := (hinc (J1.2 : ℝ) (J0.1 : ℝ) h21 h10 (by linarith)).1
    rw [max_eq_right h1le, min_eq_left h0le]
    nlinarith
  · right
    suffices ((imageBox p q J0).2 : ℝ) + (c : ℝ) * (gap : ℝ) < ((imageBox p q J1).1 : ℝ) by
      exact_mod_cast this
    unfold imageBox
    simp only [Rat.cast_min, Rat.cast_max, evalRatQ_cast]
    have h0le : evalR p q (J0.2 : ℝ) ≤ evalR p q (J0.1 : ℝ) := by
      have := (hdec (J0.1 : ℝ) (J0.2 : ℝ) h10 h20 (by exact_mod_cast hJ0)).1
      have : (J0.1 : ℝ) ≤ J0.2 := by exact_mod_cast hJ0
      nlinarith
    have h1le : evalR p q (J1.2 : ℝ) ≤ evalR p q (J1.1 : ℝ) := by
      have := (hdec (J1.1 : ℝ) (J1.2 : ℝ) h11 h21 (by exact_mod_cast hJ1)).1
      have : (J1.1 : ℝ) ≤ J1.2 := by exact_mod_cast hJ1
      nlinarith
    have hsep := (hdec (J1.2 : ℝ) (J0.1 : ℝ) h21 h10 (by linarith)).1
    rw [max_eq_left h0le, min_eq_right h1le]
    nlinarith

/-! ### 3. Closed-interval spacing, exact threat finder, and guard margin -/

/-- The reduced denominator of `(a : ℚ) / (q : ℚ)` divides `q`, hence is `≤ q` when `0 < q`. -/
theorem rat_div_den_le (a : ℤ) {q : ℕ} (hq : 0 < q) : ((a : ℚ) / (q : ℚ)).den ≤ q := by
  let r : ℚ := (a : ℚ) / (q : ℚ)
  have hqQ : (q : ℚ) ≠ 0 := by exact_mod_cast hq.ne'
  have hr_eq : (r.num : ℚ) * (q : ℚ) = (a : ℚ) * (r.den : ℚ) := by
    have hd : (r.den : ℚ) ≠ 0 := by exact_mod_cast r.den_nz
    have h1 : (r.num : ℚ) / (r.den : ℚ) = (a : ℚ) / (q : ℚ) := Rat.num_div_den r
    exact (div_eq_div_iff hd hqQ).mp h1
  have hrZ : r.num * (q : ℤ) = a * (r.den : ℤ) := by exact_mod_cast hr_eq
  have hdvdZ : (r.den : ℤ) ∣ r.num * (q : ℤ) := ⟨a, by linarith⟩
  have hdvdN : r.den ∣ r.num.natAbs * q := by
    have := Int.natAbs_dvd_natAbs.mpr hdvdZ
    simpa [Int.natAbs_mul] using this
  have hcop : Nat.Coprime r.den r.num.natAbs := r.reduced.symm
  exact Nat.le_of_dvd hq (hcop.dvd_of_dvd_mul_left hdvdN)

/-- **Closed-interval spacing lemma (auditing closed/weak endpoints vs strict length).**
If `Q > 0` and the CLOSED rational interval `[L, U]` has length strictly less than
`1 / Q^2`, then at most one rational number `z : ℚ` with `z.den ≤ Q` belongs to `[L, U]`. -/
theorem unique_rat_in_short_Icc {L U : ℚ} {Q : ℕ} (hQ : 0 < Q)
    (hlen : U - L < 1 / (Q : ℚ) ^ 2) {z₁ z₂ : ℚ}
    (hz₁ : L ≤ z₁ ∧ z₁ ≤ U) (hz₂ : L ≤ z₂ ∧ z₂ ≤ U)
    (hq₁ : z₁.den ≤ Q) (hq₂ : z₂.den ≤ Q) : z₁ = z₂ := by
  by_contra hne
  have hnum : (1 : ℚ) ≤ |(z₁.num : ℚ) * (z₂.den : ℚ) - (z₂.num : ℚ) * (z₁.den : ℚ)| := by
    have hneZ : z₁.num * (z₂.den : ℤ) - z₂.num * (z₁.den : ℤ) ≠ 0 := by
      intro heq
      apply hne
      have h1 : (z₁ : ℚ) = (z₁.num : ℚ) / (z₁.den : ℚ) := (Rat.num_div_den z₁).symm
      have h2 : (z₂ : ℚ) = (z₂.num : ℚ) / (z₂.den : ℚ) := (Rat.num_div_den z₂).symm
      have hd1 : (z₁.den : ℚ) ≠ 0 := by exact_mod_cast z₁.den_nz
      have hd2 : (z₂.den : ℚ) ≠ 0 := by exact_mod_cast z₂.den_nz
      have heqQ : (z₁.num : ℚ) * (z₂.den : ℚ) = (z₂.num : ℚ) * (z₁.den : ℚ) := by
        have : z₁.num * (z₂.den : ℤ) = z₂.num * (z₁.den : ℤ) := sub_eq_zero.mp heq
        exact_mod_cast this
      rw [h1, h2, div_eq_div_iff hd1 hd2]
      exact heqQ
    have habs : (1 : ℤ) ≤ |z₁.num * (z₂.den : ℤ) - z₂.num * (z₁.den : ℤ)| :=
      Int.one_le_abs hneZ
    exact_mod_cast habs
  have hdiff : |z₁ - z₂| =
      |(z₁.num : ℚ) * (z₂.den : ℚ) - (z₂.num : ℚ) * (z₁.den : ℚ)| /
        ((z₁.den : ℚ) * (z₂.den : ℚ)) := by
    have hd1 : (0 : ℚ) < z₁.den := by exact_mod_cast z₁.pos
    have hd2 : (0 : ℚ) < z₂.den := by exact_mod_cast z₂.pos
    conv_lhs => rw [← Rat.num_div_den z₁, ← Rat.num_div_den z₂, div_sub_div _ _ hd1.ne' hd2.ne']
    rw [abs_div, abs_of_pos (mul_pos hd1 hd2), mul_comm (z₁.den : ℚ) (z₂.num : ℚ)]
  have hden : (z₁.den : ℚ) * (z₂.den : ℚ) ≤ (Q : ℚ) ^ 2 := by
    rw [sq]
    exact mul_le_mul (by exact_mod_cast hq₁) (by exact_mod_cast hq₂) (by positivity) (by positivity)
  have hlow : 1 / (Q : ℚ) ^ 2 ≤ |z₁ - z₂| := by
    rw [hdiff]
    have hd1 : (0 : ℚ) < z₁.den := by exact_mod_cast z₁.pos
    have hd2 : (0 : ℚ) < z₂.den := by exact_mod_cast z₂.pos
    exact div_le_div₀ (by norm_num) hnum (mul_pos hd1 hd2) hden
  have hup : |z₁ - z₂| ≤ U - L := by
    rw [abs_le]
    constructor <;> linarith [hz₁.1, hz₁.2, hz₂.1, hz₂.2]
  linarith

/-- Computable exact rational threat locator on closed `[L, U]` with denominator cap `Q`.
Scans `q = 1, ..., Q` and returns the first fraction `⌈L*q⌉ / q ∈ [L, U]`. On any short
interval (`U - L < 1/Q^2`), the returned `Option ℚ` is unique and agrees with continued-fraction
minimum-denominator search. -/
def findThreat (L U : ℚ) (Q : ℕ) : Option ℚ :=
  (List.range Q).findSome? fun k =>
    let q : ℕ := k + 1
    let p : ℤ := ⌈L * (q : ℚ)⌉
    if p ≤ ⌊U * (q : ℚ)⌋ then some ((p : ℚ) / (q : ℚ)) else none

theorem findThreat_some {L U : ℚ} {Q : ℕ} {z : ℚ} (h : findThreat L U Q = some z) :
    L ≤ z ∧ z ≤ U ∧ z.den ≤ Q := by
  unfold findThreat at h
  obtain ⟨l₁, k, l₂, hsplit, hsome, _⟩ := List.findSome?_eq_some_iff.mp h
  have hk : k ∈ List.range Q := by rw [hsplit]; simp
  have hkQ : k < Q := List.mem_range.mp hk
  dsimp only at hsome
  split_ifs at hsome with hle
  · cases hsome
    have hqpos : (0 : ℚ) < ((k + 1 : ℕ) : ℚ) := by positivity
    have hL : L * ((k + 1 : ℕ) : ℚ) ≤ (⌈L * ((k + 1 : ℕ) : ℚ)⌉ : ℚ) := Int.le_ceil _
    have hU : (⌈L * ((k + 1 : ℕ) : ℚ)⌉ : ℚ) ≤ U * ((k + 1 : ℕ) : ℚ) :=
      (by exact_mod_cast hle :
          (⌈L * ((k + 1 : ℕ) : ℚ)⌉ : ℚ) ≤ (⌊U * ((k + 1 : ℕ) : ℚ)⌋ : ℚ)).trans
        (Int.floor_le _)
    refine ⟨(le_div_iff₀ hqpos).mpr hL, (div_le_iff₀ hqpos).mpr hU, ?_⟩
    exact (rat_div_den_le _ (Nat.succ_pos k)).trans (by omega)

theorem findThreat_none {L U : ℚ} {Q : ℕ} (h : findThreat L U Q = none)
    {z : ℚ} (hL : L ≤ z) (hU : z ≤ U) (hq : z.den ≤ Q) : False := by
  unfold findThreat at h
  have hmem : z.den - 1 ∈ List.range Q := List.mem_range.mpr (by have := z.pos; omega)
  have hnone := List.findSome?_eq_none_iff.mp h (z.den - 1) hmem
  have hqeq : z.den - 1 + 1 = z.den := Nat.sub_add_cancel z.pos
  dsimp only at hnone
  rw [hqeq] at hnone
  have hqpos : (0 : ℚ) < (z.den : ℚ) := by exact_mod_cast z.pos
  have hnum : (z.num : ℚ) = z * (z.den : ℚ) := by
    have h1 : (z.num : ℚ) / (z.den : ℚ) = z := Rat.num_div_den z
    exact (div_eq_iff hqpos.ne').mp h1
  have h1 : ⌈L * (z.den : ℚ)⌉ ≤ z.num := by
    refine Int.ceil_le.mpr ?_
    rw [hnum]
    exact mul_le_mul_of_nonneg_right hL hqpos.le
  have h2 : z.num ≤ ⌊U * (z.den : ℚ)⌋ := by
    refine Int.le_floor.mpr ?_
    rw [hnum]
    exact mul_le_mul_of_nonneg_right hU hqpos.le
  rw [ite_eq_left (h1.trans h2)] at hnone
  cases hnone

/-- Distance from a rational point `z` to a closed box `B = [B.1, B.2]`. -/
def distBox (z : ℚ) (B : Box) : ℚ := max (max (B.1 - z) (z - B.2)) 0

theorem distBox_le_abs {z : ℚ} {B : Box} {y : ℝ} (hy : boxMem y B) :
    (distBox z B : ℝ) ≤ |y - (z : ℝ)| := by
  unfold distBox
  simp only [Rat.cast_max, Rat.cast_sub, Rat.cast_zero]
  refine max_le (max_le ?_ ?_) (abs_nonneg _)
  · exact (sub_le_sub_right hy.1 _).trans (le_abs_self _)
  · linarith [hy.2, neg_le_abs (y - (z : ℝ))]

/-- Guard branch selector: `false` = branch 0 (`cand0`), `true` = branch 1 (`cand1`).
Ties resolve in favor of branch 0. -/
def chooseBranch (z : Option ℚ) (B0 B1 : Box) : Bool :=
  match z with
  | none => false
  | some z0 => decide (distBox z0 B0 < distBox z0 B1)

def guardMargin (c : ℚ) (m : ℕ) : ℚ := c * weightQ m / 4

def guardCap (C : ℚ) (m : ℕ) : ℕ := Nat.sqrt ⌊(1 : ℚ) / (2 * C * weightQ m)⌋₊

/-- Exact branch choice for a certified rational function `R = P / Q` at block `(m, w)`. -/
def guardDecision (p q : List ℤ) (S : ℚ) (m w : ℕ) (c C : ℚ) : Bool :=
  let g := guardMargin c m
  let Q := guardCap C m
  let PImg := imageBox p q (S, S + tailQ m)
  let z := findThreat (PImg.1 - g) (PImg.2 + g) Q
  let B0 := imageBox p q (childBox0 S m w)
  let B1 := imageBox p q (childBox1 S m w)
  chooseBranch z B0 B1

/-- **Factor-`q` equivalence between approximation error and linear form.** -/
theorem approx_iff_linear_form {y g : ℝ} {a : ℤ} {q : ℕ} (hq : 0 < q) :
    g < |y - (a : ℝ) / (q : ℝ)| ↔ (q : ℝ) * g < |(q : ℝ) * y - (a : ℝ)| := by
  have hqR : (0 : ℝ) < q := by exact_mod_cast hq
  have heq : (q : ℝ) * y - (a : ℝ) = (q : ℝ) * (y - (a : ℝ) / (q : ℝ)) := by
    field_simp
  rw [heq, abs_mul, abs_of_pos hqR, mul_lt_mul_iff_right₀ hqR]

/-- **Single-Step Finite Rational Guard Theorem.**
If `certify p q [S, S + tailQ m] = some (c, C)` (with odd `m ≥ 1`, `w ≥ 2`) and `X` lies in
the child box selected by `guardDecision`, then EVERY rational `a / q_den` with
`1 ≤ q_den ≤ guardCap C m` (reduced or unreduced) satisfies the STRICT bound
`|R(X) - a / q_den| > c * weightQ m / 4`. -/
theorem guard_step_margin (p q : List ℤ) (S : ℚ) {m w : ℕ} (hm : 0 < m) (hw : 2 ≤ w)
    {c C : ℚ} (hc : certify p q (S, S + tailQ m) = some (c, C))
    {X : ℝ}
    (hX : boxMem X (if guardDecision p q S m w c C then childBox1 S m w else childBox0 S m w))
    (a : ℤ) {q_den : ℕ} (hq1 : 1 ≤ q_den) (hqQ : q_den ≤ guardCap C m) :
    (guardMargin c m : ℝ) < |evalR p q X - (a : ℝ) / (q_den : ℝ)| := by
  let I : Box := (S, S + tailQ m)
  have hI : I.1 ≤ I.2 := by linarith [tailQ_pos hm]
  obtain ⟨hc0, hc1, hC1, _, _⟩ := certify_spec p q hI hc
  let g := guardMargin c m
  let Q := guardCap C m
  let PImg := imageBox p q I
  let B0 := imageBox p q (childBox0 S m w)
  let B1 := imageBox p q (childBox1 S m w)
  have hQpos : 0 < Q := lt_of_lt_of_le hq1 hqQ
  have hsub0 : boxSub (childBox0 S m w) I := childBox0_sub S hm (by omega)
  have hsub1 : boxSub (childBox1 S m w) I := childBox1_sub S hm hw
  have hJ0 : (childBox0 S m w).1 ≤ (childBox0 S m w).2 := by
    unfold childBox0; linarith [tailQ_pos (m := m + 2 * w) (by omega)]
  have hJ1 : (childBox1 S m w).1 ≤ (childBox1 S m w).2 := by
    unfold childBox1; linarith [tailQ_pos (m := m + 2 * w) (by omega)]
  have hB0_sub : boxSub B0 PImg := imageBox_sub p q hI hJ0 hsub0 hc
  have hB1_sub : boxSub B1 PImg := imageBox_sub p q hI hJ1 hsub1 hc
  have hX_PImg : boxMem (evalR p q X) PImg := by
    split_ifs at hX with hb
    · exact boxMem_of_sub hB1_sub (imageBox_mem p q hI hsub1 hc hX)
    · exact boxMem_of_sub hB0_sub (imageBox_mem p q hI hsub0 hc hX)
  -- Strict length bound on the enlarged parent image `[PImg.1 - g, PImg.2 + g]`
  have hlen : (PImg.2 + g) - (PImg.1 - g) < 1 / (Q : ℚ) ^ 2 := by
    have hw_img := imageBox_width_le p q hI hc
    have hwm : 0 < weightQ m := weightQ_pos hm
    have hwid : (PImg.2 + g) - (PImg.1 - g) < 2 * C * weightQ m := by
      have h1 : PImg.2 - PImg.1 ≤ C * tailQ m := by
        simpa [I] using hw_img
      unfold g guardMargin tailQ at *
      nlinarith
    have hQsq : (Q : ℚ) ^ 2 ≤ 1 / (2 * C * weightQ m) := by
      have hnat : Q * Q ≤ ⌊(1 : ℚ) / (2 * C * weightQ m)⌋₊ := Nat.sqrt_le _
      have hcast : (Q : ℚ) ^ 2 ≤ (⌊(1 : ℚ) / (2 * C * weightQ m)⌋₊ : ℚ) := by
        rw [sq]
        exact_mod_cast hnat
      exact hcast.trans (Nat.floor_le (by positivity))
    have hrec : 2 * C * weightQ m ≤ 1 / (Q : ℚ) ^ 2 := by
      rw [le_div_iff₀ (by positivity)]
      have := (le_div_iff₀ (by positivity : (0 : ℚ) < 2 * C * weightQ m)).mp hQsq
      linarith
    linarith
  -- Reduced fraction `r = a / q_den` with `r.den ≤ q_den ≤ Q`
  let r : ℚ := (a : ℚ) / (q_den : ℚ)
  have hr_cast : (r : ℝ) = (a : ℝ) / (q_den : ℝ) := by simp [r]
  rw [← hr_cast]
  have hr_den : r.den ≤ Q := (rat_div_den_le a hq1).trans hqQ
  by_cases hmem : PImg.1 - g ≤ r ∧ r ≤ PImg.2 + g
  · -- Inside the enlarged parent image: `findThreat` MUST find `r` uniquely!
    cases hft : findThreat (PImg.1 - g) (PImg.2 + g) Q with
    | none =>
      exact (findThreat_none hft hmem.1 hmem.2 hr_den).elim
    | some z0 =>
      obtain ⟨hz1, hz2, hzd⟩ := findThreat_some hft
      have hz_eq : z0 = r := unique_rat_in_short_Icc hQpos hlen ⟨hz1, hz2⟩ hmem hzd hr_den
      subst hz_eq
      have hwm := weightQ_pos hm
      have hsep := childImage_sep p q hI hJ0 hJ1 hsub0 hsub1 hc (by positivity) (childBox_gap S hm hw)
      have h2g : 2 * g < c * ((7 / 8 : ℚ) * weightQ m) := by
        unfold g guardMargin
        nlinarith
      have hmax : g < distBox r B0 ∨ g < distBox r B1 := by
        rcases hsep with hsep1 | hsep2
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
      have hdec : guardDecision p q S m w c C = decide (distBox r B0 < distBox r B1) := by
        unfold guardDecision chooseBranch
        dsimp only
        change chooseBranch (findThreat (PImg.1 - g) (PImg.2 + g) Q) B0 B1 = _
        rw [hft]
        rfl
      rw [hdec] at hX
      by_cases hcmp : distBox r B0 < distBox r B1
      · rw [decide_eq_true hcmp, ite_eq_left rfl] at hX
        have hgt : g < distBox r B1 := by
          rcases hmax with h0 | h1
          · exact h0.trans hcmp
          · exact h1
        have hY : boxMem (evalR p q X) B1 := imageBox_mem p q hI hsub1 hc hX
        exact lt_of_lt_of_le (by exact_mod_cast hgt) (distBox_le_abs hY)
      · rw [decide_eq_false hcmp, ite_eq_right Bool.false_ne_true] at hX
        have hgt : g < distBox r B0 := by
          rcases hmax with h0 | h1
          · exact h0
          · linarith
        have hY : boxMem (evalR p q X) B0 := imageBox_mem p q hI hsub0 hc hX
        exact lt_of_lt_of_le (by exact_mod_cast hgt) (distBox_le_abs hY)
  · -- Outside the closed enlarged parent image: strict distance > g automatically!
    have hout : r < PImg.1 - g ∨ PImg.2 + g < r := by
      by_contra h
      push Not at h
      exact hmem h
    rcases hout with hleft | hright
    · have hlt : (r : ℝ) < (PImg.1 : ℝ) - (g : ℝ) := by exact_mod_cast hleft
      have hsub : (g : ℝ) < evalR p q X - (r : ℝ) := by linarith [hX_PImg.1]
      exact hsub.trans_le (le_abs_self _)
    · have hgt : (PImg.2 : ℝ) + (g : ℝ) < (r : ℝ) := by exact_mod_cast hright
      linarith [hX_PImg.2, neg_le_abs (evalR p q X - (r : ℝ))]

/-! ### Explicit certifications for `X` and `X^2` -/

def exprX : List ℤ × List ℤ := ([0, 1], [1])
def exprXSq : List ℤ × List ℤ := ([0, 0, 1], [1])
def exprRecip : List ℤ × List ℤ := ([1], [1, -1])

theorem evalR_exprX (x : ℝ) : evalR exprX.1 exprX.2 x = x := by
  simp [evalR, exprX, toPoly]

theorem evalR_exprXSq (x : ℝ) : evalR exprXSq.1 exprXSq.2 x = x ^ 2 := by
  simp [evalR, exprXSq, toPoly, sq]

theorem certify_exprX (I : Box) : certify exprX.1 exprX.2 I = some (1, 1) := by
  simp [certify, exprX, wronskian, listSub, listMul, listDeriv, listAdd, listNeg, listScale,
    evalBox, boxAdd, boxMul, signedBounds]

theorem certify_exprXSq {I : Box} (hlo : (2 / 3 : ℚ) ≤ I.1) (hhi : I.1 ≤ I.2) :
    ∃ c C, certify exprXSq.1 exprXSq.2 I = some (c, C) ∧ (1 : ℚ) ≤ c ∧ C ≤ max 1 (2 * I.2) := by
  have hbox : evalBox (wronskian exprXSq.1 exprXSq.2) I = (2 * I.1, 2 * I.2) := by
    simp only [exprXSq, wronskian, listDeriv, listMul, listScale, listAdd, listSub, listNeg,
      List.map_cons, List.map_nil, evalBox, boxAdd, boxMul]
    norm_num
    constructor
    · rw [min_eq_left (by linarith)]; ring
    · rw [max_eq_right (by linarith)]; ring
  have hqbox : evalBox exprXSq.2 I = (1, 1) := by
    simp [exprXSq, evalBox, boxAdd, boxMul]
  have hpos : (0 : ℚ) < 2 * I.1 := by linarith
  have hge1 : (1 : ℚ) ≤ 2 * I.1 := by linarith
  refine ⟨min 1 (2 * I.1 / 1 ^ 2), max 1 (2 * I.2 / 1 ^ 2), ?_, ?_, ?_⟩
  · unfold certify
    rw [hqbox, hbox]
    simp [signedBounds, hpos]
  · simp [hge1]
  · simp

/-! ### 4. Computable enumeration, schedule, and denominator coverage -/

def decodeInt (n : ℕ) : ℤ :=
  if n % 2 = 0 then (n / 2 : ℕ) else -((n / 2 + 1 : ℕ) : ℤ)

def encodeInt (z : ℤ) : ℕ :=
  if 0 ≤ z then 2 * z.toNat else 2 * (-z - 1).toNat + 1

theorem decodeInt_encodeInt (z : ℤ) : decodeInt (encodeInt z) = z := by
  unfold decodeInt encodeInt
  split_ifs <;> omega

def decodeListNat : ℕ → List ℕ
  | 0 => []
  | n + 1 =>
    have : (Nat.unpair n).2 < n + 1 := Nat.lt_succ_of_le (Nat.unpair_right_le n)
    (Nat.unpair n).1 :: decodeListNat (Nat.unpair n).2

def encodeListNat : List ℕ → ℕ
  | [] => 0
  | a :: rest => Nat.pair a (encodeListNat rest) + 1

theorem decodeListNat_encodeListNat (l : List ℕ) : decodeListNat (encodeListNat l) = l := by
  induction l with
  | nil => simp [encodeListNat, decodeListNat]
  | cons a rest ih =>
    simp [encodeListNat, decodeListNat, Nat.unpair_pair, ih]

/-- Total computable enumeration of all integer polynomial pairs `(p, q) : List ℤ × List ℤ`,
with fixed early indices `0 ↦ X`, `1 ↦ X^2`, `2 ↦ 1/(1 - X)`. -/
def decodeExpr : ℕ → List ℤ × List ℤ
  | 0 => exprX
  | 1 => exprXSq
  | 2 => exprRecip
  | n + 3 =>
    let ab := Nat.unpair n
    ((decodeListNat ab.1).map decodeInt, (decodeListNat ab.2).map decodeInt)

def encodeExpr (p q : List ℤ) : ℕ :=
  Nat.pair (encodeListNat (p.map encodeInt)) (encodeListNat (q.map encodeInt)) + 3

theorem decodeExpr_encodeExpr (p q : List ℤ) : decodeExpr (encodeExpr p q) = (p, q) := by
  simp only [decodeExpr, encodeExpr, Nat.unpair_pair, decodeListNat_encodeListNat,
    List.map_map]
  have h : decodeInt ∘ encodeInt = id := funext decodeInt_encodeInt
  simp [h]

theorem decodeExpr_surjective (p q : List ℤ) : ∃ i, decodeExpr i = (p, q) :=
  ⟨encodeExpr p q, decodeExpr_encodeExpr p q⟩

private def buildPolyList (f : ℕ → ℤ) : ℕ → ℕ → List ℤ
  | 0, _ => []
  | n + 1, off => f off :: buildPolyList f n (off + 1)

private theorem toPoly_buildPolyList (f : ℕ → ℤ) (n off : ℕ) :
    toPoly (buildPolyList f n off) =
      ∑ k ∈ range n, Polynomial.C (f (off + k) : ℚ) * Polynomial.X ^ k := by
  induction n generalizing off with
  | zero => simp [buildPolyList, toPoly]
  | succ n ih =>
    simp only [buildPolyList, toPoly, ih (off + 1), sum_range_succ', mul_sum, pow_zero, mul_one,
      add_zero]
    rw [add_comm]
    congr 1
    refine sum_congr rfl fun k _ => ?_
    rw [show off + (k + 1) = off + 1 + k by omega, pow_succ']
    ring

/-- Every rational polynomial pair `(P, Q)` has an integer-list representative `(p, q)`
with `toPoly p = C L * P` and `toPoly q = C L * Q` for a positive integer `L`. -/
theorem exists_int_lists_of_polys (P Q : Polynomial ℚ) :
    ∃ (L : ℕ) (p q : List ℤ), 0 < L ∧
      toPoly p = Polynomial.C (L : ℚ) * P ∧ toPoly q = Polynomial.C (L : ℚ) * Q := by
  let D := max P.natDegree Q.natDegree + 1
  let L : ℕ := (∏ i ∈ range D, (P.coeff i).den) * (∏ i ∈ range D, (Q.coeff i).den)
  have hL : 0 < L :=
    mul_pos (prod_pos fun i _ => (P.coeff i).pos) (prod_pos fun i _ => (Q.coeff i).pos)
  have coeff_int (R : Polynomial ℚ) (hdiv : ∀ i < D, (R.coeff i).den ∣ L)
      (hdeg : ∀ i, D ≤ i → R.coeff i = 0) :
      ∃ cs : List ℤ, toPoly cs = Polynomial.C (L : ℚ) * R := by
    let f : ℕ → ℤ := fun i =>
      if h : i < D then ((L / (R.coeff i).den : ℕ) : ℤ) * (R.coeff i).num else 0
    have hf (i : ℕ) : (f i : ℚ) = (L : ℚ) * R.coeff i := by
      by_cases hi : i < D
      · simp only [f, dite_eq_left hi, Int.cast_mul, Int.cast_natCast]
        have hd := hdiv i hi
        have hpos : (0 : ℚ) < (R.coeff i).den := by exact_mod_cast (R.coeff i).pos
        have hmul : ((L / (R.coeff i).den : ℕ) : ℚ) * ((R.coeff i).den : ℚ) = (L : ℚ) := by
          exact_mod_cast Nat.div_mul_cancel hd
        conv_rhs => rw [← Rat.num_div_den (R.coeff i)]
        field_simp [hpos.ne']
        rw [← hmul]
        ring
      · have h0 := hdeg i (not_lt.mp hi)
        simp [f, hi, h0]
    refine ⟨buildPolyList f D 0, ?_⟩
    rw [toPoly_buildPolyList]
    ext i
    change (Polynomial.lcoeff ℚ i) (∑ k ∈ range D, Polynomial.C (f (0 + k) : ℚ) * Polynomial.X ^ k) =
      (Polynomial.C (L : ℚ) * R).coeff i
    rw [map_sum]
    simp only [Polynomial.lcoeff_apply, Polynomial.coeff_C_mul, Polynomial.coeff_X_pow,
      zero_add, mul_ite, mul_one, mul_zero]
    by_cases hi : i < D
    · rw [sum_eq_single i]
      · simp [hf i]
      · intro k _ hne; simp [hne.symm]
      · intro hnot; exact (hnot (mem_range.mpr hi)).elim
    · rw [sum_eq_zero]
      · simp [hdeg i (not_lt.mp hi)]
      · intro k hk
        have hne : i ≠ k := by have := mem_range.mp hk; omega
        simp [hne]
  obtain ⟨p, hp⟩ := coeff_int P
    (fun i hi => dvd_mul_of_dvd_left (dvd_prod_of_mem _ (mem_range.mpr hi)) _)
    (fun i hi => Polynomial.coeff_eq_zero_of_natDegree_lt (by omega))
  obtain ⟨q, hq⟩ := coeff_int Q
    (fun i hi => dvd_mul_of_dvd_right (dvd_prod_of_mem _ (mem_range.mpr hi)) _)
    (fun i hi => Polynomial.coeff_eq_zero_of_natDegree_lt (by omega))
  exact ⟨L, p, q, hL, hp, hq⟩

/-- Ruler function `v_2(n)` (number of trailing binary zeros). -/
def trailingZeros : ℕ → ℕ
  | 0 => 0
  | n + 1 =>
    if (n + 1) % 2 = 0 then 1 + trailingZeros ((n + 1) / 2) else 0

theorem trailingZeros_mul_odd (i k : ℕ) : trailingZeros (2 ^ i * (2 * k + 1)) = i := by
  induction i with
  | zero =>
    have hodd : (2 * k + 1) % 2 = 1 := by omega
    cases h : 2 * k + 1 with
    | zero => omega
    | succ m =>
      unfold trailingZeros
      simp [← h, hodd]
  | succ i ih =>
    have hpos : 0 < 2 ^ (i + 1) * (2 * k + 1) := by positivity
    cases h : 2 ^ (i + 1) * (2 * k + 1) with
    | zero => omega
    | succ m =>
      have hfac : m + 1 = 2 * (2 ^ i * (2 * k + 1)) := by
        rw [← h, pow_succ]
        ring
      have heven : (m + 1) % 2 = 0 := by rw [hfac]; exact Nat.mul_mod_right 2 _
      have hdiv : (m + 1) / 2 = 2 ^ i * (2 * k + 1) := by
        rw [hfac]
        exact Nat.mul_div_cancel_left _ (by decide)
      unfold trailingZeros
      rw [ite_eq_left heven, hdiv, ih, add_comm]

/-- Reservation schedule in shell `r ≥ 216`: `rankOf r t = (t * count r) / r` for `t < r`. -/
def rankOf (r t : ℕ) : ℕ := (t * count r) / r

/-- Inverse lookup: given block index `j` in shell `r`, recover the unique `t < r`
with `rankOf r t = j` if `r ≥ 216`, else `none`. -/
def slotOf (r j : ℕ) : Option ℕ :=
  if r < 216 then none
  else
    let t := (j * r + count r - 1) / count r
    if t < r ∧ rankOf r t = j then some t else none

theorem width_ge_two {r : ℕ} (hr : 216 ≤ r) : 2 ≤ width r := by
  have h6 : 6 ≤ Nat.nthRoot 3 r := (Nat.le_nthRoot_iff (by decide : 3 ≠ 0)).mpr (by omega)
  unfold width K
  omega

theorem width_le_r {r : ℕ} (hr : 216 ≤ r) : width r ≤ r := by
  have hK : K r ^ 3 ≤ r := by
    have h6 : 6 ≤ Nat.nthRoot 3 r := (Nat.le_nthRoot_iff (by decide : 3 ≠ 0)).mpr (by omega)
    unfold K
    rw [max_eq_right (by omega : 3 ≤ Nat.nthRoot 3 r)]
    exact Nat.pow_nthRoot_le_iff.mpr (Or.inl (by decide))
  have hw : width r ≤ K r := Nat.div_le_self _ _
  have hkpos : 1 ≤ K r := by unfold K; omega
  nlinarith [sq_nonneg (K r)]

theorem four_r_sq_le_three_pow {r : ℕ} (hr : 4 ≤ r) : 4 * r ^ 2 ≤ 3 ^ r := by
  obtain ⟨k, rfl⟩ : ∃ k, r = k + 4 := ⟨r - 4, by omega⟩
  clear hr
  induction k with
  | zero => decide
  | succ k ih =>
    rw [show k + 1 + 4 = (k + 4) + 1 by omega, pow_succ]
    have h1 : 4 * ((k + 4) + 1) ^ 2 ≤ 4 * (k + 4) ^ 2 * 3 := by
      simp only [sq]; nlinarith
    exact h1.trans (Nat.mul_le_mul_right 3 ih)

theorem four_width_r_le_three_pow {r : ℕ} (hr : 216 ≤ r) : 4 * width r * r ≤ 3 ^ r := by
  have hw := width_le_r hr
  have h4 := four_r_sq_le_three_pow (r := r) (by omega)
  nlinarith [sq (r : ℕ)]

theorem r_le_count {r : ℕ} (hr : 216 ≤ r) : r ≤ count r := by
  unfold count
  refine (Nat.le_div_iff_mul_le (wpos r)).mpr ?_
  have := four_width_r_le_three_pow hr
  nlinarith

theorem rankOf_lt_count {r t : ℕ} (hr : 216 ≤ r) (ht : t < r) : rankOf r t < count r := by
  unfold rankOf
  refine (Nat.div_lt_iff_lt_mul (by omega)).mpr ?_
  have hc : 0 < count r := lt_of_lt_of_le (by omega) (r_le_count hr)
  nlinarith

theorem slotOf_rankOf {r t : ℕ} (hr : 216 ≤ r) (ht : t < r) :
    slotOf r (rankOf r t) = some t := by
  have hrnot : ¬ r < 216 := by omega
  have hrc : r ≤ count r := r_le_count hr
  have hc : 0 < count r := by omega
  let j := rankOf r t
  have hj1 : j * r ≤ t * count r := by
    have := Nat.div_mul_le_self (t * count r) r
    simpa [j, rankOf] using this
  have hj2 : t * count r < (j + 1) * r := by
    have := Nat.lt_div_mul_add (a := t * count r) (b := r) (by omega)
    simpa [j, rankOf, Nat.succ_mul] using this
  have ht_eq : (j * r + count r - 1) / count r = t := by
    have hlo : t * count r ≤ j * r + count r - 1 := by
      have : (j + 1) * r ≤ j * r + count r := by nlinarith
      omega
    have hhi : j * r + count r - 1 < (t + 1) * count r := by
      rw [Nat.succ_mul]
      omega
    have h1 := (Nat.le_div_iff_mul_le hc).mpr hlo
    have h2 := (Nat.div_lt_iff_lt_mul hc).mpr hhi
    omega
  simp [slotOf, hrnot, j, ht_eq, ht]

theorem slotOf_some_iff {r j t : ℕ} :
    slotOf r j = some t ↔ 216 ≤ r ∧ t < r ∧ rankOf r t = j := by
  constructor
  · intro h
    unfold slotOf at h
    by_cases h1 : r < 216
    · rw [ite_eq_left h1] at h; cases h
    · rw [ite_eq_right h1] at h
      dsimp only at h
      by_cases h2 : (j * r + count r - 1) / count r < r ∧
          rankOf r ((j * r + count r - 1) / count r) = j
      · rw [ite_eq_left h2] at h
        cases h
        exact ⟨by omega, h2.1, h2.2⟩
      · rw [ite_eq_right h2] at h; cases h
  · rintro ⟨hr, ht, rfl⟩
    exact slotOf_rankOf hr ht

/-- Exact slot `m` for reservation `(r, t)`. -/
def offerSlot (r t : ℕ) : ℕ := first r (rankOf r t)

theorem offerSlot_odd (r t : ℕ) : offerSlot r t % 2 = 1 := by
  have := odd_pow3 r
  unfold offerSlot first
  omega

theorem offerSlot_bounds {r t : ℕ} (hr : 216 ≤ r) (ht : t < r) :
    (r + 2 * t) * 3 ^ r ≤ r * offerSlot r t + 4 * width r * r ∧
    r * offerSlot r t ≤ (r + 2 * t) * 3 ^ r := by
  have hw := wpos r
  have hB1 : 3 ^ r < width r * count r + width r := by
    have := Nat.lt_div_mul_add (a := 3 ^ r) (b := width r) hw
    unfold count
    linarith
  have hB2 : width r * count r ≤ 3 ^ r := by
    unfold count
    rw [Nat.mul_comm]
    exact Nat.div_mul_le_self (3 ^ r) (width r)
  have hR1 : t * count r < r * rankOf r t + r := by
    have := Nat.lt_div_mul_add (a := t * count r) (b := r) (by omega)
    unfold rankOf
    linarith
  have hR2 : r * rankOf r t ≤ t * count r := by
    unfold rankOf
    rw [Nat.mul_comm]
    exact Nat.div_mul_le_self (t * count r) r
  have hexp : r * offerSlot r t = r * 3 ^ r + 2 * width r * (r * rankOf r t) := by
    unfold offerSlot first
    ring
  constructor
  · have h1 : 2 * width r * (t * count r) ≤ 2 * width r * (r * rankOf r t) + 2 * width r * r := by
      nlinarith
    have h2 : 2 * t * 3 ^ r ≤ 2 * t * (width r * count r) + 2 * t * width r := by
      nlinarith
    have h3 : 2 * t * width r ≤ 2 * width r * r := by nlinarith
    nlinarith
  · have h1 : 2 * width r * (r * rankOf r t) ≤ 2 * t * (width r * count r) := by nlinarith
    have h2 : 2 * t * (width r * count r) ≤ 2 * t * 3 ^ r := by nlinarith
    nlinarith

/-- Consecutive offer ratio within shell `r`: `r * m' ≤ (r + 6 * P) * m`. -/
theorem offer_ratio_within {r t P : ℕ} (hr : 216 ≤ r) (hP : 2 ≤ P) (ht' : t + P < r) :
    r * offerSlot r (t + P) ≤ (r + 6 * P) * offerSlot r t := by
  have hb1 := (offerSlot_bounds hr (by omega : t < r)).1
  have hb2 := (offerSlot_bounds hr ht').2
  have h4 := four_width_r_le_three_pow hr
  have hm : 3 ^ r ≤ offerSlot r t := by unfold offerSlot first; omega
  have h1 : r * offerSlot r (t + P) ≤ r * offerSlot r t + (2 * P + 1) * 3 ^ r := by nlinarith
  nlinarith

/-- Consecutive offer ratio across the shell boundary `r → r + 1`:
`r * m' ≤ (r + 6 * P) * m` when `r - P ≤ t < r` and `2 * t' < P`. -/
theorem offer_ratio_join {r t t' P : ℕ} (hr : 216 ≤ r) (hP : 2 ≤ P)
    (ht1 : r ≤ t + P) (ht2 : t < r) (ht'1 : 2 * t' < P) (ht'2 : t' < r + 1) :
    r * offerSlot (r + 1) t' ≤ (r + 6 * P) * offerSlot r t := by
  have hb1 := (offerSlot_bounds hr ht2).1
  have hb2 := (offerSlot_bounds (r := r + 1) (by omega) ht'2).2
  have h4 := four_width_r_le_three_pow hr
  have hm : 3 ^ r ≤ offerSlot r t := by unfold offerSlot first; omega
  have h3succ : 3 ^ (r + 1) = 3 * 3 ^ r := by rw [pow_succ]; ring
  rw [h3succ] at hb2
  have hA : (r + 1) * (r * offerSlot (r + 1) t') ≤ r * (3 * r + 3 + 3 * P) * 3 ^ r := by
    have hcoeff : (r + 1 + 2 * t') * 3 ≤ 3 * r + 3 + 3 * P := by omega
    have hstep1 : (r + 1 + 2 * t') * (3 * 3 ^ r) ≤ (3 * r + 3 + 3 * P) * 3 ^ r := by
      rw [← mul_assoc]
      exact Nat.mul_le_mul_right (3 ^ r) hcoeff
    have hstep2 : (r + 1) * offerSlot (r + 1) t' ≤ (3 * r + 3 + 3 * P) * 3 ^ r := hb2.trans hstep1
    calc
      (r + 1) * (r * offerSlot (r + 1) t') = r * ((r + 1) * offerSlot (r + 1) t') := by ring
      _ ≤ r * ((3 * r + 3 + 3 * P) * 3 ^ r) := Nat.mul_le_mul_left r hstep2
      _ = r * (3 * r + 3 + 3 * P) * 3 ^ r := by ring
  have hlow2 : (3 * r) * 3 ^ r ≤ r * offerSlot r t + (2 * P + 1) * 3 ^ r := by
    have hcoeff : 3 * r ≤ r + 2 * t + 2 * P := by omega
    have h1 : (3 * r) * 3 ^ r ≤ (r + 2 * t + 2 * P) * 3 ^ r := Nat.mul_le_mul_right (3 ^ r) hcoeff
    have h2 : (r + 2 * t + 2 * P) * 3 ^ r = (r + 2 * t) * 3 ^ r + (2 * P) * 3 ^ r := by ring
    linarith
  have hZ : ((r + 1 : ℕ) : ℤ) * ((r : ℤ) * (offerSlot (r + 1) t' : ℤ)) ≤
      ((r + 1 : ℕ) : ℤ) * (((r + 6 * P : ℕ) : ℤ) * (offerSlot r t : ℤ)) := by
    have hA' : ((r : ℤ) + 1) * ((r : ℤ) * (offerSlot (r + 1) t' : ℤ)) ≤
        (r : ℤ) * (3 * (r : ℤ) + 3 + 3 * (P : ℤ)) * (3 ^ r : ℤ) := by exact_mod_cast hA
    have hlow' : (3 * (r : ℤ) - 2 * (P : ℤ) - 1) * (3 ^ r : ℤ) ≤
        (r : ℤ) * (offerSlot r t : ℤ) := by
      have h : (3 * (r : ℤ)) * (3 ^ r : ℤ) ≤
          (r : ℤ) * (offerSlot r t : ℤ) + (2 * (P : ℤ) + 1) * (3 ^ r : ℤ) := by
        exact_mod_cast hlow2
      linarith
    have hm' : (3 ^ r : ℤ) ≤ (offerSlot r t : ℤ) := by exact_mod_cast hm
    have h3pos : (0 : ℤ) ≤ (3 ^ r : ℤ) := by positivity
    have hP2 : (2 : ℤ) ≤ (P : ℤ) := by exact_mod_cast hP
    have hr0 : (0 : ℤ) ≤ (r : ℤ) := by positivity
    have hgap : (r : ℤ) * (3 * (r : ℤ) + 3 + 3 * (P : ℤ)) -
        ((r : ℤ) + 1) * (3 * (r : ℤ) - 2 * (P : ℤ) - 1) ≤
        6 * (P : ℤ) * ((r : ℤ) + 1) := by nlinarith
    have hsub : ((r : ℤ) + 1) * ((3 * (r : ℤ) - 2 * (P : ℤ) - 1) * (3 ^ r : ℤ)) ≤
        ((r : ℤ) + 1) * ((r : ℤ) * (offerSlot r t : ℤ)) :=
      mul_le_mul_of_nonneg_left hlow' (by linarith)
    have hgap3 : ((r : ℤ) * (3 * (r : ℤ) + 3 + 3 * (P : ℤ)) -
        ((r : ℤ) + 1) * (3 * (r : ℤ) - 2 * (P : ℤ) - 1)) * (3 ^ r : ℤ) ≤
        6 * (P : ℤ) * ((r : ℤ) + 1) * (offerSlot r t : ℤ) := by
      calc
        _ ≤ (6 * (P : ℤ) * ((r : ℤ) + 1)) * (3 ^ r : ℤ) :=
          mul_le_mul_of_nonneg_right hgap h3pos
        _ ≤ (6 * (P : ℤ) * ((r : ℤ) + 1)) * (offerSlot r t : ℤ) :=
          mul_le_mul_of_nonneg_left hm' (by nlinarith)
    push_cast
    linarith
  have hnat : (r + 1) * (r * offerSlot (r + 1) t') ≤ (r + 1) * ((r + 6 * P) * offerSlot r t) := by
    exact_mod_cast hZ
  exact Nat.le_of_mul_le_mul_left hnat (Nat.succ_pos r)

/-- Key exponential weight transfer: if `6 ≤ m` and `m' ≤ (1 + δ) * m` with `0 ≤ δ`,
then `(weightQ m : ℝ) ^ (1 + δ) ≤ (weightQ m' : ℝ)`. -/
theorem weight_rpow_le {m m' : ℕ} {δ : ℝ} (hm : 6 ≤ m) (hδ : 0 ≤ δ)
    (hratio : (m' : ℝ) ≤ (1 + δ) * (m : ℝ)) (hm' : 0 < m') :
    (weightQ m : ℝ) ^ (1 + δ) ≤ (weightQ m' : ℝ) := by
  have hmpos : 0 < m := by omega
  have hmR : (0 : ℝ) < m := by exact_mod_cast hmpos
  have hm'R : (0 : ℝ) < m' := by exact_mod_cast hm'
  have hwm : (0 : ℝ) < (weightQ m : ℝ) := by exact_mod_cast weightQ_pos hmpos
  have hwm' : (0 : ℝ) < (weightQ m' : ℝ) := by exact_mod_cast weightQ_pos hm'
  suffices hinv : ((m' : ℝ) / 2) * (3 : ℝ) ^ m' ≤ (((m : ℝ) / 2) * (3 : ℝ) ^ m) ^ (1 + δ) by
    have h1 : (weightQ m : ℝ) = (((m : ℝ) / 2) * (3 : ℝ) ^ m)⁻¹ := by
      unfold weightQ; push_cast; field_simp
    have h2 : (weightQ m' : ℝ) = (((m' : ℝ) / 2) * (3 : ℝ) ^ m')⁻¹ := by
      unfold weightQ; push_cast; field_simp
    rw [h1, h2, Real.inv_rpow (by positivity)]
    exact inv_anti₀ (by positivity) hinv
  have hexp : Real.exp 1 ≤ (m : ℝ) / 2 := by
    have he := Real.exp_one_lt_d9
    have hm6 : (6 : ℝ) ≤ m := by exact_mod_cast hm
    linarith
  have h1d : 1 + δ ≤ ((m : ℝ) / 2) ^ δ := by
    calc
      1 + δ ≤ Real.exp δ := by linarith [Real.add_one_le_exp δ]
      _ = (Real.exp 1) ^ δ := by rw [← Real.exp_mul, one_mul]
      _ ≤ ((m : ℝ) / 2) ^ δ := Real.rpow_le_rpow (Real.exp_pos 1).le hexp hδ
  have hlin : (m' : ℝ) / 2 ≤ ((m : ℝ) / 2) ^ (1 + δ) := by
    calc
      (m' : ℝ) / 2 ≤ (1 + δ) * ((m : ℝ) / 2) := by linarith
      _ ≤ ((m : ℝ) / 2) ^ δ * ((m : ℝ) / 2) := mul_le_mul_of_nonneg_right h1d (by positivity)
      _ = ((m : ℝ) / 2) ^ (1 + δ) := by
        rw [Real.rpow_add (by positivity), Real.rpow_one, mul_comm]
  have hpow : (3 : ℝ) ^ m' ≤ ((3 : ℝ) ^ m) ^ (1 + δ) := by
    rw [← Real.rpow_natCast (3 : ℝ) m', ← Real.rpow_natCast (3 : ℝ) m,
      ← Real.rpow_mul (by norm_num)]
    exact Real.rpow_le_rpow_of_exponent_le (by norm_num) (by linarith)
  rw [Real.mul_rpow (by positivity) (by positivity)]
  exact mul_le_mul hlin hpow (by positivity) (by positivity)

/-- Sequence of all offers for expression index `i` starting from shell `r0` (with `216 ≤ r0`
and `2^(i+1) ≤ r0`), indexed by a single natural number `n : ℕ`. -/
def nextOffer (i : ℕ) (rt : ℕ × ℕ) : ℕ × ℕ :=
  let P := 2 ^ (i + 1)
  if rt.2 + P < rt.1 then (rt.1, rt.2 + P) else (rt.1 + 1, 2 ^ i - 1)

def nthOffer (i r0 : ℕ) : ℕ → ℕ × ℕ
  | 0 => (r0, 2 ^ i - 1)
  | n + 1 => nextOffer i (nthOffer i r0 n)

/-- Clean invariant for `nthOffer`: tracks `(r, t)` with `t + 1 = 2^i * (2*k + 1)`. -/
theorem nthOffer_spec (i r0 : ℕ) (_hr0 : 216 ≤ r0) (hP : 2 ^ (i + 1) ≤ r0) (n : ℕ) :
    let rt := nthOffer i r0 n
    r0 ≤ rt.1 ∧ rt.2 < rt.1 ∧ ∃ k, rt.2 + 1 = 2 ^ i * (2 * k + 1) := by
  induction n with
  | zero =>
    dsimp only [nthOffer]
    have h2 : 1 ≤ 2 ^ i := Nat.one_le_two_pow
    have hlt : 2 ^ i - 1 < r0 := by rw [pow_succ] at hP; omega
    exact ⟨le_rfl, hlt, 0, by omega⟩
  | succ n ih =>
    obtain ⟨hr, ht, k, hk⟩ := ih
    dsimp only [nthOffer, nextOffer]
    split_ifs with hlt
    · refine ⟨hr, hlt, k + 1, ?_⟩
      have hstep : 2 ^ i * (2 * (k + 1) + 1) = 2 ^ i * (2 * k + 1) + 2 ^ (i + 1) := by
        rw [pow_succ]; ring
      omega
    · have h2 : 1 ≤ 2 ^ i := Nat.one_le_two_pow
      have hlt' : 2 ^ i - 1 < (nthOffer i r0 n).1 + 1 := by rw [pow_succ] at hP; omega
      exact ⟨by omega, hlt', 0, by omega⟩

theorem nthOffer_trailingZeros (i r0 : ℕ) (hr0 : 216 ≤ r0) (hP : 2 ^ (i + 1) ≤ r0) (n : ℕ) :
    trailingZeros ((nthOffer i r0 n).2 + 1) = i := by
  obtain ⟨_, _, k, hk⟩ := nthOffer_spec i r0 hr0 hP n
  rw [hk]
  exact trailingZeros_mul_odd i k

theorem nthOffer_slot_strictMono (i r0 : ℕ) (hr0 : 216 ≤ r0) (hP : 2 ^ (i + 1) ≤ r0) :
    StrictMono (fun n => offerSlot (nthOffer i r0 n).1 (nthOffer i r0 n).2) := by
  refine strictMono_nat_of_lt_succ fun n => ?_
  obtain ⟨hr, ht, _⟩ := nthOffer_spec i r0 hr0 hP n
  dsimp only [nthOffer, nextOffer]
  split_ifs with hlt
  · dsimp only
    unfold offerSlot first
    have hlt_rank : rankOf (nthOffer i r0 n).1 (nthOffer i r0 n).2 <
        rankOf (nthOffer i r0 n).1 ((nthOffer i r0 n).2 + 2 ^ (i + 1)) := by
      unfold rankOf
      have hrc := r_le_count (r := (nthOffer i r0 n).1) (by omega)
      have hP1 : 1 ≤ 2 ^ (i + 1) := Nat.one_le_two_pow
      have hadd : (nthOffer i r0 n).2 * count (nthOffer i r0 n).1 + (nthOffer i r0 n).1 ≤
          ((nthOffer i r0 n).2 + 2 ^ (i + 1)) * count (nthOffer i r0 n).1 := by
        rw [add_mul]
        have : (nthOffer i r0 n).1 ≤ 2 ^ (i + 1) * count (nthOffer i r0 n).1 := by nlinarith
        omega
      have := Nat.div_le_div_right (c := (nthOffer i r0 n).1) hadd
      rw [Nat.add_div_right _ (by omega)] at this
      omega
    have hw := wpos (nthOffer i r0 n).1
    nlinarith
  · dsimp only
    have hlt_r : offerSlot (nthOffer i r0 n).1 (nthOffer i r0 n).2 < 3 ^ ((nthOffer i r0 n).1 + 1) := by
      unfold offerSlot first
      have hrc := rankOf_lt_count (r := (nthOffer i r0 n).1) (by omega) ht
      have hB2 : width (nthOffer i r0 n).1 * count (nthOffer i r0 n).1 ≤ 3 ^ (nthOffer i r0 n).1 := by
        unfold count
        rw [Nat.mul_comm]
        exact Nat.div_mul_le_self (3 ^ (nthOffer i r0 n).1) (width (nthOffer i r0 n).1)
      rw [pow_succ]
      have hw := wpos (nthOffer i r0 n).1
      nlinarith
    have hge_next : 3 ^ ((nthOffer i r0 n).1 + 1) ≤ offerSlot ((nthOffer i r0 n).1 + 1) (2 ^ i - 1) := by
      unfold offerSlot first; omega
    omega

theorem nthOffer_step_ratio (i r0 : ℕ) (hr0 : 216 ≤ r0) (hP : 2 ^ (i + 1) ≤ r0) (n : ℕ) :
    let rt := nthOffer i r0 n
    let rt' := nthOffer i r0 (n + 1)
    rt.1 * offerSlot rt'.1 rt'.2 ≤ (rt.1 + 6 * 2 ^ (i + 1)) * offerSlot rt.1 rt.2 := by
  obtain ⟨hr, ht, _⟩ := nthOffer_spec i r0 hr0 hP n
  have hP2 : 2 ≤ 2 ^ (i + 1) := by
    have : 1 ≤ 2 ^ i := Nat.one_le_two_pow
    rw [pow_succ]; omega
  dsimp only [nthOffer, nextOffer]
  split_ifs with hlt
  · exact offer_ratio_within (by omega) hP2 hlt
  · have h2 : 1 ≤ 2 ^ i := Nat.one_le_two_pow
    have ht'1 : 2 * (2 ^ i - 1) < 2 ^ (i + 1) := by rw [pow_succ]; omega
    have ht'2 : 2 ^ i - 1 < (nthOffer i r0 n).1 + 1 := by rw [pow_succ] at hP; omega
    exact offer_ratio_join (by omega) hP2 (by omega) ht ht'1 ht'2

/-- Explicit computable denominator onset `q_0` from a certified shell `rL`,
bounds `(c0, C0)`, expression index `i`, and rational `ε > 0`. -/
def effectiveStartShell (i rL : ℕ) (ε : ℚ) : ℕ :=
  let P := 2 ^ (i + 1)
  max (max 216 (rL + 1)) (max (6 * P) ⌈(24 * (P : ℚ)) / ε⌉₊)

def effectiveOnset (i rL : ℕ) (c0 C0 ε : ℚ) : ℕ :=
  let rStar := effectiveStartShell i rL ε
  let mStar := offerSlot rStar (2 ^ i - 1)
  let BStar : ℕ := ⌈(16 * C0 ^ 2) / c0⌉₊
  let kStar : ℕ := ⌈(2 : ℚ) / ε⌉₊
  max (guardCap C0 mStar + 1) (max 1 (BStar ^ kStar))

/-- **Effective Denominator Coverage Theorem.**
Suppose `y : ℝ` satisfies the guard margin at every offer `(r, t) = nthOffer i rStar n`
(with bounds `c_n ≥ c0 > 0` and `1 ≤ C_n ≤ C0`), where `rStar = effectiveStartShell i rL ε`.
Then for EVERY `a : ℤ` and EVERY `q : ℕ` with `q ≥ effectiveOnset i rL c0 C0 ε`:
`1 / (q : ℝ) ^ (2 + (ε : ℝ)) < |y - (a : ℝ) / (q : ℝ)|`
(and equivalently `1 / (q : ℝ) ^ (1 + (ε : ℝ)) < |(q : ℝ) * y - (a : ℝ)|`). -/
theorem denominator_coverage_effective (i rL : ℕ) {c0 C0 ε : ℚ}
    (hc0 : 0 < c0) (hC0 : 1 ≤ C0) (hε : 0 < ε) {y : ℝ}
    (hguard : ∀ n : ℕ,
      let rt := nthOffer i (effectiveStartShell i rL ε) n
      let m := offerSlot rt.1 rt.2
      ∃ c C : ℚ, c0 ≤ c ∧ C ≤ C0 ∧ 0 < C ∧
        ∀ (a : ℤ) (q : ℕ), 1 ≤ q → q ≤ guardCap C m →
          (guardMargin c m : ℝ) < |y - (a : ℝ) / (q : ℝ)|)
    (a : ℤ) {q : ℕ} (hq : effectiveOnset i rL c0 C0 ε ≤ q) :
    (1 : ℝ) / (q : ℝ) ^ (2 + (ε : ℝ)) < |y - (a : ℝ) / (q : ℝ)| := by
  let P := 2 ^ (i + 1)
  let rStar := effectiveStartShell i rL ε
  have hrStar216 : 216 ≤ rStar := le_trans (le_max_left _ _) (le_max_left _ _)
  have hrStar6P : 6 * P ≤ rStar := le_trans (le_max_left _ _) (le_max_right _ _)
  have hrStarP : P ≤ rStar := le_trans (by omega) hrStar6P
  have hrStarEps : ⌈(24 * (P : ℚ)) / ε⌉₊ ≤ rStar := le_trans (le_max_right _ _) (le_max_right _ _)
  let mSeq : ℕ → ℕ := fun n => offerSlot (nthOffer i rStar n).1 (nthOffer i rStar n).2
  have hm_mono : StrictMono mSeq := nthOffer_slot_strictMono i rStar hrStar216 hrStarP
  have hcap_unbounded : ∃ n, q ≤ guardCap C0 (mSeq n) := by
    have hC0pos : (0 : ℚ) < C0 := by linarith
    let N0 : ℕ := ⌈(4 * C0 * (q : ℚ) ^ 2 : ℚ)⌉₊ + 1
    have hmn : N0 ≤ mSeq N0 := hm_mono.id_le N0
    refine ⟨N0, ?_⟩
    unfold guardCap
    refine Nat.le_sqrt.mpr ?_
    refine Nat.le_floor ?_
    have hwm_pos : (0 : ℚ) < weightQ (mSeq N0) :=
      weightQ_pos (by have := hm_mono.id_le N0; omega)
    rw [le_div_iff₀ (by positivity : (0 : ℚ) < 2 * C0 * weightQ (mSeq N0))]
    have h3m : (N0 : ℚ) ≤ (3 : ℚ) ^ (mSeq N0) := by
      have h1 : mSeq N0 ≤ 3 ^ (mSeq N0) := (Nat.lt_pow_self (by decide)).le
      exact_mod_cast hmn.trans h1
    have hm1 : (1 : ℚ) ≤ (mSeq N0 : ℚ) := by
      have : 1 ≤ mSeq N0 := by omega
      exact_mod_cast this
    have hN0_ge : 4 * C0 * (q : ℚ) ^ 2 ≤ (N0 : ℚ) := by
      have hceil : 4 * C0 * (q : ℚ) ^ 2 ≤ (⌈(4 * C0 * (q : ℚ) ^ 2 : ℚ)⌉₊ : ℚ) := Nat.le_ceil _
      have : (⌈(4 * C0 * (q : ℚ) ^ 2 : ℚ)⌉₊ : ℚ) ≤ (N0 : ℚ) := by
        exact_mod_cast Nat.le_succ _
      linarith
    have hprod : ((q * q : ℕ) : ℚ) * (2 * C0 * weightQ (mSeq N0)) =
        (4 * C0 * (q : ℚ) ^ 2) / ((mSeq N0 : ℚ) * (3 : ℚ) ^ (mSeq N0)) := by
      rw [Nat.cast_mul]
      unfold weightQ; ring
    rw [hprod, div_le_one (by positivity)]
    calc
      4 * C0 * (q : ℚ) ^ 2 ≤ (N0 : ℚ) := hN0_ge
      _ ≤ (3 : ℚ) ^ (mSeq N0) := h3m
      _ = 1 * (3 : ℚ) ^ (mSeq N0) := (one_mul _).symm
      _ ≤ (mSeq N0 : ℚ) * (3 : ℚ) ^ (mSeq N0) :=
        mul_le_mul_of_nonneg_right hm1 (by positivity)
  classical
  let n' := Nat.find hcap_unbounded
  have hn'_spec : q ≤ guardCap C0 (mSeq n') := Nat.find_spec hcap_unbounded
  have hn'_pos : 0 < n' := by
    by_contra h0
    have heq : n' = 0 := by omega
    rw [heq] at hn'_spec
    have hq_gt : guardCap C0 (mSeq 0) + 1 ≤ q := (le_max_left _ _).trans hq
    omega
  let n := n' - 1
  have hn_succ : n + 1 = n' := Nat.sub_add_cancel hn'_pos
  have hn_lt : guardCap C0 (mSeq n) < q := by
    have hnot : ¬ (q ≤ guardCap C0 (mSeq n)) := Nat.find_min hcap_unbounded (by omega)
    omega
  obtain ⟨c', C', hc'_ge, hC'_le, hC'_pos, hmargin'⟩ := hguard n'
  have hmn'_pos : 0 < mSeq n' := by
    have hodd : mSeq n' % 2 = 1 := offerSlot_odd _ _
    omega
  have hcap_mono : guardCap C0 (mSeq n') ≤ guardCap C' (mSeq n') := by
    unfold guardCap
    apply Nat.sqrt_le_sqrt
    apply Nat.floor_mono
    have hwm : (0 : ℚ) < weightQ (mSeq n') := weightQ_pos hmn'_pos
    exact div_le_div_of_nonneg_left zero_le_one (by positivity) (by nlinarith)
  have hq1 : 1 ≤ q := (le_trans (le_max_left _ _) (le_max_right _ _)).trans hq
  have hstep := hmargin' a q hq1 (hn'_spec.trans hcap_mono)
  have hmn_pos : 0 < mSeq n := by
    have hodd : mSeq n % 2 = 1 := offerSlot_odd _ _
    omega
  have hwm_pos : (0 : ℚ) < weightQ (mSeq n) := weightQ_pos hmn_pos
  have hwm_lb : (1 : ℝ) / (2 * (C0 : ℝ) * (q : ℝ) ^ 2) < (weightQ (mSeq n) : ℝ) := by
    have hlt_sq : ⌊(1 : ℚ) / (2 * C0 * weightQ (mSeq n))⌋₊ < q ^ 2 := by
      have h1 : ⌊(1 : ℚ) / (2 * C0 * weightQ (mSeq n))⌋₊ < (guardCap C0 (mSeq n) + 1) ^ 2 := by
        unfold guardCap
        rw [sq]
        exact Nat.lt_succ_sqrt _
      have h2 : (guardCap C0 (mSeq n) + 1) ^ 2 ≤ q ^ 2 := Nat.pow_le_pow_left hn_lt 2
      exact lt_of_lt_of_le h1 h2
    have hlt_rat : (1 : ℚ) / (2 * C0 * weightQ (mSeq n)) < (q : ℚ) ^ 2 := by
      have hnat := (Nat.floor_lt (by positivity : (0 : ℚ) ≤ 1 / (2 * C0 * weightQ (mSeq n)))).mp hlt_sq
      simpa using hnat
    have hlt_real : (1 : ℝ) / (2 * (C0 : ℝ) * (weightQ (mSeq n) : ℝ)) < (q : ℝ) ^ 2 := by
      exact_mod_cast hlt_rat
    have hC0R : (0 : ℝ) < (C0 : ℝ) := by exact_mod_cast (show (0 : ℚ) < C0 by linarith)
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
    unfold δ
    rw [div_le_one hr_pos]
    exact_mod_cast hrStar6P.trans hr_ge
  have hδε : δ ≤ (ε : ℝ) / 4 := by
    unfold δ
    have hεR : (0 : ℝ) < (ε : ℝ) := by exact_mod_cast hε
    rw [div_le_div_iff₀ hr_pos (by norm_num)]
    have h1 : (24 * (P : ℚ)) / ε ≤ (rStar : ℚ) := (Nat.le_ceil _).trans (by exact_mod_cast hrStarEps)
    have h2 : (24 * (P : ℝ)) / (ε : ℝ) ≤ (r : ℝ) := by
      have : (24 * (P : ℝ)) / (ε : ℝ) ≤ (rStar : ℝ) := by exact_mod_cast h1
      exact this.trans (by exact_mod_cast hr_ge)
    have h3 := (div_le_iff₀ hεR).mp h2
    linarith
  have hratio_nat := nthOffer_step_ratio i rStar hrStar216 hrStarP n
  rw [hn_succ] at hratio_nat
  have hratio_R : (mSeq n' : ℝ) ≤ (1 + δ) * (mSeq n : ℝ) := by
    have hR : (r : ℝ) * (mSeq n' : ℝ) ≤ ((r : ℝ) + 6 * (P : ℝ)) * (mSeq n : ℝ) := by
      exact_mod_cast hratio_nat
    have heq : (1 + δ) * (r : ℝ) = (r : ℝ) + 6 * (P : ℝ) := by
      unfold δ; field_simp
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
      unfold first
      omega
    have h6 : 6 ≤ 3 ^ 216 := by
      calc 6 ≤ 3 ^ 2 := by decide
        _ ≤ 3 ^ 216 := Nat.pow_le_pow_right (by decide) (by decide)
    omega
  have hweight_step := weight_rpow_le hmn6 hδ0 hratio_R hmn'_pos
  have hC0R1 : (1 : ℝ) ≤ (C0 : ℝ) := by exact_mod_cast hC0
  have hc0R : (0 : ℝ) < (c0 : ℝ) := by exact_mod_cast hc0
  have hqR : (1 : ℝ) ≤ (q : ℝ) := by exact_mod_cast hq1
  have hqRpos : (0 : ℝ) < (q : ℝ) := by linarith
  have h2C0 : (1 : ℝ) ≤ 2 * (C0 : ℝ) := by linarith
  have hwm'_gt : (1 : ℝ) / (4 * (C0 : ℝ) ^ 2 * (q : ℝ) ^ (2 + (ε : ℝ) / 2)) < (weightQ (mSeq n') : ℝ) := by
    have h1 : ((1 : ℝ) / (2 * (C0 : ℝ) * (q : ℝ) ^ 2)) ^ (1 + δ) < (weightQ (mSeq n) : ℝ) ^ (1 + δ) :=
      Real.rpow_lt_rpow (by positivity) hwm_lb (by linarith)
    have h2 : (1 : ℝ) / (4 * (C0 : ℝ) ^ 2 * (q : ℝ) ^ (2 + (ε : ℝ) / 2)) ≤
        ((1 : ℝ) / (2 * (C0 : ℝ) * (q : ℝ) ^ 2)) ^ (1 + δ) := by
      rw [one_div, one_div, Real.inv_rpow (by positivity)]
      refine inv_anti₀ (by positivity) ?_
      rw [Real.mul_rpow (by positivity) (by positivity)]
      have hA : (2 * (C0 : ℝ)) ^ (1 + δ) ≤ 4 * (C0 : ℝ) ^ 2 := by
        calc
          (2 * (C0 : ℝ)) ^ (1 + δ) ≤ (2 * (C0 : ℝ)) ^ (2 : ℝ) :=
            Real.rpow_le_rpow_of_exponent_le h2C0 (by linarith)
          _ = 4 * (C0 : ℝ) ^ 2 := by rw [Real.rpow_two]; ring
      have hB : ((q : ℝ) ^ 2) ^ (1 + δ) ≤ (q : ℝ) ^ (2 + (ε : ℝ) / 2) := by
        rw [← Real.rpow_natCast (q : ℝ) 2, ← Real.rpow_mul hqRpos.le]
        exact Real.rpow_le_rpow_of_exponent_le hqR (by push_cast; linarith)
      exact mul_le_mul hA hB (by positivity) (by positivity)
    exact lt_of_le_of_lt h2 (h1.trans_le hweight_step)
  have hq_eps : (16 * (C0 : ℝ) ^ 2) / (c0 : ℝ) ≤ (q : ℝ) ^ ((ε : ℝ) / 2) := by
    let BStar : ℕ := ⌈(16 * C0 ^ 2) / c0⌉₊
    let kStar : ℕ := ⌈(2 : ℚ) / ε⌉₊
    have hq_ge : (BStar ^ kStar : ℕ) ≤ q :=
      (le_trans (le_max_right _ _) (le_max_right _ _)).trans hq
    have hB1 : (1 : ℝ) ≤ (BStar : ℝ) := by
      have hpos : (0 : ℚ) < (16 * C0 ^ 2) / c0 := by positivity
      have hBpos : 0 < BStar := Nat.ceil_pos.mpr hpos
      exact_mod_cast hBpos
    have hk_ge : (1 : ℝ) ≤ (kStar : ℝ) * ((ε : ℝ) / 2) := by
      have h1 : (2 : ℚ) / ε ≤ (kStar : ℚ) := Nat.le_ceil _
      have h2 : (2 : ℝ) / (ε : ℝ) ≤ (kStar : ℝ) := by exact_mod_cast h1
      have hεR : (0 : ℝ) < (ε : ℝ) := by exact_mod_cast hε
      have := (div_le_iff₀ hεR).mp h2
      linarith
    have hB_geQ : (16 * C0 ^ 2) / c0 ≤ (BStar : ℚ) := Nat.le_ceil _
    have hB_ge : (16 * (C0 : ℝ) ^ 2) / (c0 : ℝ) ≤ (BStar : ℝ) := by
      simpa using (Rat.cast_le (K := ℝ)).mpr hB_geQ
    have hε2 : (0 : ℝ) ≤ (ε : ℝ) / 2 := by
      have : (0 : ℝ) < (ε : ℝ) := by exact_mod_cast hε
      linarith
    have hq_geR : (BStar : ℝ) ^ kStar ≤ (q : ℝ) := by
      calc
        (BStar : ℝ) ^ kStar = ((BStar ^ kStar : ℕ) : ℝ) := by push_cast; rfl
        _ ≤ (q : ℝ) := Nat.cast_le.mpr hq_ge
    calc
      (16 * (C0 : ℝ) ^ 2) / (c0 : ℝ) ≤ (BStar : ℝ) := hB_ge
      _ = (BStar : ℝ) ^ (1 : ℝ) := (Real.rpow_one _).symm
      _ ≤ (BStar : ℝ) ^ ((kStar : ℝ) * ((ε : ℝ) / 2)) :=
        Real.rpow_le_rpow_of_exponent_le hB1 hk_ge
      _ = ((BStar : ℝ) ^ kStar) ^ ((ε : ℝ) / 2) := by
        rw [← Real.rpow_natCast (BStar : ℝ) kStar, ← Real.rpow_mul (by linarith)]
      _ ≤ (q : ℝ) ^ ((ε : ℝ) / 2) :=
        Real.rpow_le_rpow (by positivity) hq_geR hε2
  have hmargin_ge : (1 : ℝ) / (q : ℝ) ^ (2 + (ε : ℝ)) < (guardMargin c' (mSeq n') : ℝ) := by
    have hc'R : (c0 : ℝ) ≤ (c' : ℝ) := by exact_mod_cast hc'_ge
    have h1 : (c0 : ℝ) / (16 * (C0 : ℝ) ^ 2 * (q : ℝ) ^ (2 + (ε : ℝ) / 2)) <
        (guardMargin c' (mSeq n') : ℝ) := by
      unfold guardMargin
      push_cast
      have hwm'pos : (0 : ℝ) < (weightQ (mSeq n') : ℝ) := by exact_mod_cast weightQ_pos hmn'_pos
      have hstep1 : (c0 : ℝ) * (weightQ (mSeq n') : ℝ) / 4 ≤ (c' : ℝ) * (weightQ (mSeq n') : ℝ) / 4 :=
        div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_right hc'R hwm'pos.le) (by norm_num)
      have hstep2 : (c0 : ℝ) / (16 * (C0 : ℝ) ^ 2 * (q : ℝ) ^ (2 + (ε : ℝ) / 2)) <
          (c0 : ℝ) * (weightQ (mSeq n') : ℝ) / 4 := by
        have := mul_lt_mul_of_pos_left hwm'_gt hc0R
        have heq : (c0 : ℝ) * (1 / (4 * (C0 : ℝ) ^ 2 * (q : ℝ) ^ (2 + (ε : ℝ) / 2))) / 4 =
            (c0 : ℝ) / (16 * (C0 : ℝ) ^ 2 * (q : ℝ) ^ (2 + (ε : ℝ) / 2)) := by ring
        linarith
      exact lt_of_lt_of_le hstep2 hstep1
    have h2 : (1 : ℝ) / (q : ℝ) ^ (2 + (ε : ℝ)) ≤
        (c0 : ℝ) / (16 * (C0 : ℝ) ^ 2 * (q : ℝ) ^ (2 + (ε : ℝ) / 2)) := by
      have hpow_add : (q : ℝ) ^ (2 + (ε : ℝ)) =
          (q : ℝ) ^ (2 + (ε : ℝ) / 2) * (q : ℝ) ^ ((ε : ℝ) / 2) := by
        rw [← Real.rpow_add hqRpos]; congr 1; ring
      rw [hpow_add, div_le_div_iff₀ (by positivity) (by positivity)]
      have hmul := (div_le_iff₀ hc0R).mp hq_eps
      have hpos : (0 : ℝ) < (q : ℝ) ^ (2 + (ε : ℝ) / 2) := by positivity
      nlinarith
    exact lt_of_le_of_lt h2 h1
  exact hmargin_ge.trans hstep

end NormalityChecker.Phase90Guard
