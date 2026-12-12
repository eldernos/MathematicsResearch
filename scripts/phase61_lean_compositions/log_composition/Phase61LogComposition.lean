import MuBLog.Final
import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics
import Mathlib.Data.Nat.Factorization.Basic
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Tactic

/-!
# Closed all-radix discrepancy for rational logarithms (Lean 4.34.1)

This port uses the same finite sample as the repository's Lean 4.36.0
development. The packing and recurrence arguments come from Phases 56 and 60.
The approximation bound is supplied by `MuBLog.theoremB` in this environment.
-/

open Filter Finset
open scoped Topology

namespace Phase61.LogComposition

/-! ## Discrepancy and circular distances -/

/-- The part of a real number exposed after shifting its radix point by `n` places. -/
noncomputable def shift (b : ℕ) (x : ℝ) (n : ℕ) : ℝ := Int.fract ((b : ℝ) ^ n * x)

/-- Fraction of the first `N` starting positions in the half-open interval `[a,c)`. -/
noncomputable def frequency (u : ℕ → ℝ) (a c : ℝ) (N : ℕ) : ℝ :=
  ((range N).filter (fun i => a ≤ u i ∧ u i < c)).card / (N : ℝ)

/-- Extreme interval discrepancy of the first N radix shifts, counting overlapping starts. -/
noncomputable def radixDiscrepancy (b : ℕ) (x : ℝ) (N : ℕ) : ℝ :=
  sSup {d | ∃ a c : ℝ, 0 ≤ a ∧ a < c ∧ c ≤ 1 ∧
    d = |frequency (shift b x) a c N - (c-a)|}

def Near (y ε : ℝ) : Prop := ∃ j : ℤ, |y - j| ≤ ε

/-- Exact distance from `y` to the nearest integer: `min {y} (1 - {y})`. -/
noncomputable def distInt (y : ℝ) : ℝ :=
  min (Int.fract y) (1 - Int.fract y)

/-- `Near y r` holds if and only if `distInt y ≤ r`. -/
theorem near_iff_distInt_le {y r : ℝ} : Near y r ↔ distInt y ≤ r := by
  constructor
  · rintro ⟨z, hz⟩
    unfold distInt
    rcases le_or_gt z ⌊y⌋ with hle | hgt
    · refine min_le_of_left_le ?_
      have hz' : (z : ℝ) ≤ (⌊y⌋ : ℝ) := by exact_mod_cast hle
      have hfr : 0 ≤ Int.fract y := Int.fract_nonneg y
      have heq : y - (z : ℝ) = Int.fract y + ((⌊y⌋ : ℝ) - (z : ℝ)) := by
        rw [Int.fract]; ring
      have hnn : 0 ≤ y - (z : ℝ) := by linarith
      rw [abs_of_nonneg hnn] at hz
      linarith
    · refine min_le_of_right_le ?_
      have hle' : ⌊y⌋ + 1 ≤ z := by omega
      have hz' : (⌊y⌋ : ℝ) + 1 ≤ (z : ℝ) := by exact_mod_cast hle'
      have hfr : Int.fract y < 1 := Int.fract_lt_one y
      have heq : (z : ℝ) - y = (1 - Int.fract y) + ((z : ℝ) - ((⌊y⌋ : ℝ) + 1)) := by
        rw [Int.fract]; ring
      have hnp : y - (z : ℝ) ≤ 0 := by linarith
      rw [abs_of_nonpos hnp] at hz
      linarith
  · intro h
    unfold distInt at h
    rcases le_total (Int.fract y) (1 - Int.fract y) with hle | hle
    · rw [min_eq_left hle] at h
      refine ⟨⌊y⌋, ?_⟩
      rw [show y - (⌊y⌋ : ℝ) = Int.fract y from rfl, abs_of_nonneg (Int.fract_nonneg y)]
      exact h
    · rw [min_eq_right hle] at h
      refine ⟨⌊y⌋ + 1, ?_⟩
      have hsub : y - ((⌊y⌋ + 1 : ℤ) : ℝ) = -(1 - Int.fract y) := by
        rw [Int.fract]; push_cast; ring
      rw [hsub, abs_neg, abs_of_pos (by linarith [Int.fract_lt_one y])]
      exact h

private lemma near_add {y₁ y₂ r₁ r₂ : ℝ} (h₁ : Near y₁ r₁) (h₂ : Near y₂ r₂) :
    Near (y₁ + y₂) (r₁ + r₂) := by
  obtain ⟨k₁, hk₁⟩ := h₁
  obtain ⟨k₂, hk₂⟩ := h₂
  refine ⟨k₁ + k₂, ?_⟩
  have hrew : y₁ + y₂ - ((k₁ + k₂ : ℤ) : ℝ) = (y₁ - (k₁ : ℝ)) + (y₂ - (k₂ : ℝ)) := by
    push_cast; ring
  rw [hrew]
  exact (abs_add_le _ _).trans (add_le_add hk₁ hk₂)

private lemma near_mul_nat {y r : ℝ} (m : ℕ) (h : Near y r) :
    Near ((m : ℝ) * y) ((m : ℝ) * r) := by
  obtain ⟨k, hk⟩ := h
  refine ⟨(m : ℤ) * k, ?_⟩
  have hrew : (m : ℝ) * y - (((m : ℤ) * k : ℤ) : ℝ) = (m : ℝ) * (y - (k : ℝ)) := by
    push_cast; ring
  rw [hrew, abs_mul, abs_of_nonneg (Nat.cast_nonneg m)]
  exact mul_le_mul_of_nonneg_left hk (Nat.cast_nonneg m)

private lemma shift_mem (b : ℕ) (x : ℝ) (n : ℕ) : 0 ≤ shift b x n ∧ shift b x n < 1 :=
  ⟨Int.fract_nonneg _, Int.fract_lt_one _⟩

/-- Extreme interval discrepancy of an arbitrary finite sample. -/
noncomputable def sampleDisc (u : ℕ → ℝ) (N : ℕ) : ℝ :=
  sSup {d | ∃ a c : ℝ, 0 ≤ a ∧ a < c ∧ c ≤ 1 ∧ d = |frequency u a c N - (c - a)|}

theorem radixDiscrepancy_eq_sampleDisc (b : ℕ) (x : ℝ) (N : ℕ) :
    radixDiscrepancy b x N = sampleDisc (shift b x) N := rfl

theorem sampleDisc_le_of {u : ℕ → ℝ} {N : ℕ} {D : ℝ}
    (H : ∀ a c : ℝ, 0 ≤ a → a < c → c ≤ 1 → |frequency u a c N - (c - a)| ≤ D) :
    sampleDisc u N ≤ D := by
  refine csSup_le ⟨_, 0, 1, le_rfl, zero_lt_one, le_rfl, rfl⟩ ?_
  rintro _ ⟨a, c, ha, hac, hc, rfl⟩
  exact H a c ha hac hc

/-- Number of samples `n < N` in the arc `[α, α+l)` of the circle. -/
noncomputable def arcCount (u : ℕ → ℝ) (α l : ℝ) (N : ℕ) : ℕ :=
  ((range N).filter (fun n => Int.fract (u n - α) < l)).card

private lemma fract_of_mem {t : ℝ} (h0 : 0 ≤ t) (h1 : t < 1) : Int.fract t = t :=
  Int.fract_eq_self.mpr ⟨h0, h1⟩

private lemma fract_of_neg {t : ℝ} (h0 : -1 ≤ t) (h1 : t < 0) : Int.fract t = t + 1 := by
  rw [Int.fract_eq_iff]
  exact ⟨by linarith, by linarith, -1, by push_cast; ring⟩

/-- A non-wrapping arc. -/
private lemma arc_iff_inner {a l y : ℝ} (ha : 0 ≤ a) (hl : 0 ≤ l) (hal : a + l ≤ 1) (hy0 : 0 ≤ y)
    (hy1 : y < 1) : Int.fract (y - a) < l ↔ a ≤ y ∧ y < a + l := by
  by_cases h : a ≤ y
  · rw [fract_of_mem (by linarith) (by linarith)]
    constructor
    · intro h'; exact ⟨h, by linarith⟩
    · intro h'; linarith [h'.2]
  · push Not at h
    rw [fract_of_neg (by linarith) (by linarith)]
    constructor
    · intro h'; linarith
    · intro h'; linarith [h'.1]

private lemma card_compl (N : ℕ) (P : ℕ → Prop) [DecidablePred P] :
    ((range N).filter (fun n => ¬ P n)).card = N - ((range N).filter P).card := by
  have := Finset.card_filter_add_card_filter_not (s := range N) P
  rw [card_range] at this
  omega

/-- **Complementation.** Every centered interval count is the positive excess of an arc. -/
theorem interval_eq_arc_excess {u : ℕ → ℝ} (hu : ∀ n, 0 ≤ u n ∧ u n < 1) {N : ℕ}
    (hN : 0 < N) {a c : ℝ} (ha : 0 ≤ a) (hac : a < c) (hc : c ≤ 1) :
    ∃ α l : ℝ, 0 ≤ l ∧ l ≤ 1 ∧
      (arcCount u α l N : ℝ) / N - l = |frequency u a c N - (c - a)| := by
  classical
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  have hf : frequency u a c N = (((range N).filter (fun n => a ≤ u n ∧ u n < c)).card : ℝ) / N :=
    rfl
  by_cases hs : c - a ≤ frequency u a c N
  · refine ⟨a, c - a, by linarith, by linarith, ?_⟩
    have heq : arcCount u a (c - a) N = ((range N).filter (fun n => a ≤ u n ∧ u n < c)).card := by
      unfold arcCount
      congr 1
      exact Finset.filter_congr (fun n _ => by
        rw [arc_iff_inner ha (by linarith) (by linarith) (hu n).1 (hu n).2, show a + (c - a) = c by ring])
    rw [heq, ← hf, abs_of_nonneg (by linarith)]
  · push Not at hs
    refine ⟨c, 1 - (c - a), by linarith, by linarith, ?_⟩
    have hpt : ∀ y, 0 ≤ y → y < 1 → (Int.fract (y - c) < 1 - (c - a) ↔ ¬ (a ≤ y ∧ y < c)) := by
      intro y hy0 hy1
      by_cases h : c ≤ y
      · rw [fract_of_mem (by linarith) (by linarith)]
        constructor
        · intro _ h'; linarith [h'.2]
        · intro _; linarith
      · push Not at h
        rw [fract_of_neg (by linarith) (by linarith)]
        constructor
        · intro h' h''; linarith [h''.1]
        · intro h'
          by_contra h''
          push Not at h''
          exact h' ⟨by linarith, h⟩
    have heq : arcCount u c (1 - (c - a)) N =
        N - ((range N).filter (fun n => a ≤ u n ∧ u n < c)).card := by
      unfold arcCount
      rw [← card_compl]
      congr 1
      exact Finset.filter_congr (fun n _ => hpt _ (hu n).1 (hu n).2)
    have hle : ((range N).filter (fun n => a ≤ u n ∧ u n < c)).card ≤ N :=
      (card_filter_le _ _).trans_eq (card_range N)
    rw [heq, Nat.cast_sub hle, abs_of_neg (by linarith), hf]
    field_simp
    ring

private theorem distInt_sub_le_of_arc {x y α l : ℝ}
    (hx : Int.fract (x - α) < l) (hy : Int.fract (y - α) < l) :
    distInt (y - x) ≤ l := by
  apply near_iff_distInt_le.mp
  refine ⟨⌊y - α⌋ - ⌊x - α⌋, ?_⟩
  rw [Int.cast_sub, show y - x - ((⌊y - α⌋ : ℝ) - ⌊x - α⌋) =
      Int.fract (y - α) - Int.fract (x - α) by simp only [Int.fract]; ring]
  exact abs_le.mpr ⟨by linarith [Int.fract_nonneg (y - α)],
    by linarith [Int.fract_nonneg (x - α)]⟩

private theorem fract_nat_mul_fract (m : ℕ) (x : ℝ) :
    Int.fract ((m : ℝ) * Int.fract x) = Int.fract ((m : ℝ) * x) := by
  rw [show (m : ℝ) * Int.fract x = (m : ℝ) * x - (((m : ℤ) * ⌊x⌋ : ℤ) : ℝ) by
    simp only [Int.fract, Int.cast_mul, Int.cast_natCast]; ring, Int.fract_sub_intCast]

private theorem shift_add_of_fract (b : ℕ) (x : ℝ) (n H : ℕ) :
    shift b x (n + H) = Int.fract ((b : ℝ) ^ H * shift b x n) := by
  simp only [shift, pow_add, ← Nat.cast_pow (n := H), fract_nat_mul_fract]
  congr 1
  ring

/-! ## Discrepancy gap from disjoint hit blocks -/

/-- Starting at any position, a displacement hit occurs within a linear waiting bound. -/
def RadixHitWait (b : ℕ) (x η C : ℝ) : Prop :=
  ∀ p : ℕ, ∃ t : ℕ, p ≤ t ∧ (t : ℝ) ≤ η * (p : ℝ) + C ∧
    1 / ((b : ℝ) + 1) ≤ distInt ((b : ℝ) ^ t * (((b : ℝ) - 1) * x))

private theorem distInt_sub_int (y : ℝ) (z : ℤ) : distInt (y - z) = distInt y := by
  simp only [distInt, Int.fract_sub_intCast]

private theorem radix_disp_shift (b : ℕ) (x : ℝ) (n : ℕ) :
    distInt ((b : ℝ) ^ n * (((b : ℝ) - 1) * x)) =
      distInt (((b : ℝ) - 1) * shift b x n) := by
  unfold shift Int.fract
  rw [show ((b : ℝ) - 1) * ((b : ℝ) ^ n * x - ↑⌊(b : ℝ) ^ n * x⌋) =
    (b : ℝ) ^ n * (((b : ℝ) - 1) * x) -
      ((((b : ℤ) - 1) * ⌊(b : ℝ) ^ n * x⌋ : ℤ) : ℝ) by push_cast; ring, distInt_sub_int]

private theorem radix_disp_succ (b : ℕ) (x : ℝ) (n : ℕ) :
    distInt (shift b x (n + 1) - shift b x n) =
      distInt (((b : ℝ) - 1) * shift b x n) := by
  rw [show shift b x (n + 1) = Int.fract ((b : ℝ) * shift b x n) by
    simpa only [pow_one] using shift_add_of_fract b x n 1]
  rw [show Int.fract ((b : ℝ) * shift b x n) - shift b x n =
    ((b : ℝ) - 1) * shift b x n - (⌊(b : ℝ) * shift b x n⌋ : ℤ) by unfold Int.fract; ring,
    distInt_sub_int]

private theorem radix_short_arc_disp {b : ℕ} (hb : 2 ≤ b) {x α l : ℝ} {m j : ℕ}
    (hm : Int.fract (shift b x m - α) < l) (hm' : Int.fract (shift b x (m + 1) - α) < l)
    (hj : Int.fract (shift b x j - α) < l) :
    distInt ((b : ℝ) ^ j * (((b : ℝ) - 1) * x)) ≤ (b : ℝ) * l := by
  have h₁ := distInt_sub_le_of_arc hm hm'
  rw [radix_disp_succ] at h₁
  have h₂ := distInt_sub_le_of_arc hm hj
  have ha : ((b - 1 : ℕ) : ℝ) = (b : ℝ) - 1 := by
    rw [Nat.cast_sub (by omega : 1 ≤ b), Nat.cast_one]
  have h := near_add (near_iff_distInt_le.mpr h₁)
    (near_mul_nat (b - 1) (near_iff_distInt_le.mpr h₂))
  rw [near_iff_distInt_le, ha, show ((b : ℝ) - 1) * shift b x m +
    ((b : ℝ) - 1) * (shift b x j - shift b x m) = ((b : ℝ) - 1) * shift b x j by ring] at h
  rw [radix_disp_shift]
  linarith only [h]

private theorem no_adjacent_arc_count {p : ℕ → Prop} [DecidablePred p] {N : ℕ}
    (h : ∀ j < N - 1, ¬ (p j ∧ p (j + 1))) :
    N - 1 ≤ 2 * ((range N).filter fun j => ¬ p j).card := by
  let outside := (range N).filter fun j => ¬ p j
  let f (j : ℕ) : ℕ × Bool := if p j then (j + 1, true) else (j, false)
  have hcard := card_le_card_of_injOn (s := range (N - 1))
    (t := outside ×ˢ (univ : Finset Bool)) f
    (by
      intro j hj
      simp only [SetLike.mem_coe, mem_range] at hj
      simp only [SetLike.mem_coe, mem_product, mem_univ, and_true]
      by_cases hp : p j
      · have hn : ¬ p (j + 1) := fun hs => h j hj ⟨hp, hs⟩
        simp [outside, f, hp, hn, show j + 1 < N by omega]
      · simp [outside, f, hp, show j < N by omega])
    (by
      intro j _ k _ he
      by_cases hj : p j <;> by_cases hk : p k <;> simp [f, hj, hk] at he <;> omega)
  simpa [outside, mul_comm] using hcard

/-- Disjoint blocks ending at displacement hits give a lower bound on discrepancy gap mass. -/
theorem radix_gap_mass_of_wait {b N K J : ℕ} {x η C : ℝ}
    (hb : 2 ≤ b) (hN : 2 ≤ N) (hK : 1 ≤ K) (_hJ : 1 ≤ J)
    (hη : 1 < η) (hC : 0 ≤ C) (hw : RadixHitWait b x η C)
    (hfit : ((η * (K : ℝ) + C) / (η - 1)) * η ^ J < (N : ℝ) - 1) :
    min ((N : ℝ) / (((b : ℝ) + 1) * (b : ℝ) ^ (K + 1)))
      (min (((N : ℝ) - 1) / 2) ((K : ℝ) * (J : ℝ))) ≤
      (N : ℝ) * (1 - radixDiscrepancy b x N) := by
  classical
  choose next hnext hwait hhit using hw
  let t : ℕ → ℕ := Nat.rec 0 (fun _ p => next (p + K))
  have hsep (i : ℕ) : t i + K ≤ t (i + 1) := hnext _
  have hmon : Monotone t := monotone_nat_of_le_succ (fun i => (Nat.le_add_right _ _).trans (hsep i))
  let B := (η * (K : ℝ) + C) / (η - 1)
  have hBr : 0 ≤ B := by
    dsimp [B]
    exact div_nonneg (by positivity) (by linarith)
  have hB : (η - 1) * B = η * (K : ℝ) + C := by
    dsimp [B]
    field_simp [ne_of_gt (sub_pos.mpr hη)]
  have hti (i : ℕ) : (Nat.cast (t i) : ℝ) + B ≤ B * η ^ i := by
    induction i with
    | zero => simp [t]
    | succ i ih =>
      have h := hwait (t i + K)
      change (Nat.cast (t (i + 1)) : ℝ) ≤ _ at h
      push_cast at h
      rw [pow_succ]
      linarith only [mul_le_mul_of_nonneg_left ih (show 0 ≤ η by linarith), hB, h]
  have htN : t J < N := by
    have h : (Nat.cast (t J) : ℝ) < N := by linarith only [hti J, hBr, hfit]
    exact_mod_cast h
  let u := shift b x
  let L := 1 / (((b : ℝ) + 1) * (b : ℝ) ^ (K + 1))
  let δ := min ((N : ℝ) * L) (min (((N : ℝ) - 1) / 2) ((K : ℝ) * (J : ℝ)))
  have hNp : (0 : ℝ) < N := by exact_mod_cast (show 0 < N by omega)
  have hδ : δ ≤ (N : ℝ) * (1 - radixDiscrepancy b x N) := by
    rw [radixDiscrepancy_eq_sampleDisc]
    suffices hh : sampleDisc u N ≤ 1 - δ / N by
      linarith only [mul_le_mul_of_nonneg_left hh hNp.le, div_mul_cancel₀ δ hNp.ne']
    apply sampleDisc_le_of
    intro a c ha hac hc
    obtain ⟨α, l, hl, _, heq⟩ := interval_eq_arc_excess (shift_mem b x)
      (show 0 < N by omega) ha hac hc
    rw [← heq]
    let inside (j : ℕ) := Int.fract (u j - α) < l
    let S := (range N).filter fun j => ¬ inside j
    have hcount : S.card + arcCount u α l N = N := by
      simpa [S, arcCount, inside, add_comm] using
        card_filter_add_card_filter_not (s := range N) (p := inside)
    have hcnt : (S.card : ℝ) + (arcCount u α l N : ℝ) = (N : ℝ) := by exact_mod_cast hcount
    suffices hcost : δ ≤ (N : ℝ) * l + S.card by
      have hd := div_mul_cancel₀ (δ) hNp.ne'
      have he' := div_mul_cancel₀ (arcCount u α l N : ℝ) hNp.ne'
      have h := show ((arcCount u α l N : ℝ) / N - l) * N ≤ (1 - δ / N) * N by
        linarith only [hcost, hcnt, hd, he']
      exact le_of_mul_le_mul_right h hNp
    by_cases hL : L ≤ l
    · exact (min_le_left _ _).trans (by
        linarith only [mul_le_mul_of_nonneg_left hL hNp.le, Nat.cast_nonneg (α := ℝ) S.card])
    by_cases ha : ∃ m < N - 1, inside m ∧ inside (m + 1)
    · obtain ⟨m, _hm, hm₁, hm₂⟩ := ha
      let index (p : ℕ × ℕ) := t (p.1 + 1) - p.2
      have hcard : K * J ≤ S.card := by
        have h := card_le_card_of_injOn (s := range J ×ˢ range K) (t := S) index
          (by
            intro ⟨i,k⟩ hmem
            have hi := (mem_product.mp hmem).1
            have hk := (mem_product.mp hmem).2
            simp only [mem_range] at hi hk
            have htk := hsep i
            have hsub : t (i + 1) - k + k = t (i + 1) := by omega
            have htop : t (i + 1) ≤ t J := hmon (show i + 1 ≤ J by omega)
            apply mem_filter.mpr
            refine ⟨mem_range.mpr (by dsimp [index]; omega), ?_⟩
            intro hins
            let j := t (i + 1) - k
            have hsmall := radix_short_arc_disp hb hm₁ hm₂ hins
            have hx := near_mul_nat (b ^ k) (near_iff_distInt_le.mpr hsmall)
            rw [near_iff_distInt_le, Nat.cast_pow, ← mul_assoc, ← pow_add, add_comm k j, hsub] at hx
            have hh := (hhit (t i + K)).trans hx
            have hb' : (1 : ℝ) < b := by exact_mod_cast (show 1 < b by omega)
            have hp : (b : ℝ) ^ k ≤ (b : ℝ) ^ K := pow_le_pow_right₀ hb'.le hk.le
            have hpos : (0 : ℝ) < b := by linarith
            have hl' : l < L := lt_of_not_ge hL
            have hlt : (b : ℝ) ^ k * ((b : ℝ) * l) <
                (b : ℝ) ^ K * ((b : ℝ) * L) := by
              exact (mul_le_mul_of_nonneg_right hp (by positivity)).trans_lt
                (mul_lt_mul_of_pos_left (mul_lt_mul_of_pos_left hl' hpos) (by positivity))
            have hcancel : (b : ℝ) ^ K * ((b : ℝ) * L) = 1 / ((b : ℝ) + 1) := by
              dsimp [L]
              rw [pow_succ]
              field_simp
            linarith only [hh, hlt, hcancel])
          (by
            intro ⟨i,k⟩ h₁ ⟨i',k'⟩ h₂ hh
            have hk := mem_range.mp (mem_product.mp h₁).2
            have hk' := mem_range.mp (mem_product.mp h₂).2
            have hs := hsep i
            have hs' := hsep i'
            change t (i + 1) - k = t (i' + 1) - k' at hh
            have hei : i = i' := by
              rcases lt_trichotomy i i' with hlt | heq | hgt
              · have := hmon (show i + 1 ≤ i' by omega)
                omega
              · exact heq
              · have := hmon (show i' + 1 ≤ i by omega)
                omega
            subst i'
            congr 1
            omega)
        simpa [mul_comm] using h
      have hcard' : (K : ℝ) * (J : ℝ) ≤ S.card := by exact_mod_cast hcard
      exact ((min_le_right _ _).trans (min_le_right _ _)).trans (by
        linarith only [hcard', mul_nonneg hNp.le hl])
    · have hh := no_adjacent_arc_count (N := N) (p := inside) (fun j hj hp => ha ⟨j, hj, hp⟩)
      have hh' : (N : ℝ) - 1 ≤ 2 * S.card := by
        have := Nat.cast_le (α := ℝ).mpr hh
        rwa [Nat.cast_sub (show 1 ≤ N by omega), Nat.cast_one, Nat.cast_mul, Nat.cast_ofNat] at this
      exact ((min_le_right _ _).trans (min_le_left _ _)).trans (by
        linarith only [hh', mul_nonneg hNp.le hl])
  simpa [δ, L, div_eq_mul_inv] using hδ

private theorem eventually_log_pow_lt_rpow (p : ℕ) {r : ℝ} (hr : 0 < r) (c : ℝ) :
    ∀ᶠ N : ℕ in atTop, c * Real.log (N : ℝ) ^ p < (N : ℝ) ^ r := by
  let D := max c 0 + 1
  have hD : 0 < D := by dsimp [D]; positivity
  have hcD : c < D := by dsimp [D]; linarith [le_max_left c 0]
  have hl := (isLittleO_log_rpow_rpow_atTop (p : ℝ) hr).bound
    (show 0 < 1 / D by positivity)
  have ht : Tendsto (fun N : ℕ => (N : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  filter_upwards [ht.eventually hl, (Real.tendsto_log_atTop.comp ht).eventually_ge_atTop 1,
    eventually_ge_atTop (1 : ℕ)] with N hn hlog hN
  change ‖Real.log (N : ℝ) ^ (p : ℝ)‖ ≤ 1 / D * ‖(N : ℝ) ^ r‖ at hn
  change 1 ≤ Real.log (N : ℝ) at hlog
  have hpos : 0 < Real.log (N : ℝ) ^ p := pow_pos (by linarith) p
  rw [Real.rpow_natCast, Real.norm_of_nonneg hpos.le, Real.norm_of_nonneg (by positivity)] at hn
  have h := mul_le_mul_of_nonneg_left hn hD.le
  rw [← mul_assoc, mul_one_div_cancel hD.ne', one_mul] at h
  exact (mul_lt_mul_of_pos_right hcD hpos).trans_le h

private theorem floor_log_bounds {z n u v : ℝ} (hz : 1 < z) (hn : 1 < n)
    (hu : 0 < u) (huv : u < v)
    (hlarge : Real.log z / (v - u) ≤ Real.log n) :
    let k := ⌊(v / Real.log z) * Real.log n⌋₊
    1 ≤ k ∧ (u / Real.log z) * Real.log n ≤ k ∧
      (z ^ k : ℝ) ≤ n ^ v ∧ (k : ℝ) ≤ (v / Real.log z) * Real.log n := by
  dsimp only
  let k := ⌊(v / Real.log z) * Real.log n⌋₊
  have hlz := Real.log_pos hz
  have hln := Real.log_pos hn
  have hv : 0 < v := hu.trans huv
  have hlow : (v / Real.log z) * Real.log n < (k : ℝ) + 1 := Nat.lt_floor_add_one _
  have hup : (k : ℝ) ≤ (v / Real.log z) * Real.log n := Nat.floor_le (by positivity)
  have hdiff := (div_le_iff₀ (sub_pos.mpr huv)).mp hlarge
  have hmul : (u / Real.log z) * Real.log n < (k : ℝ) := by
    apply lt_of_mul_lt_mul_right (show
      (u / Real.log z * Real.log n) * Real.log z < (k : ℝ) * Real.log z from ?_) hlz.le
    have hh := mul_lt_mul_of_pos_right hlow hlz
    field_simp [hlz.ne'] at hh ⊢
    nlinarith only [hh, hdiff]
  have hk : 1 ≤ k := by
    by_contra! h
    have hk0 : k = 0 := by omega
    rw [hk0, Nat.cast_zero] at hmul
    exact (not_lt_of_ge (by positivity)) hmul
  refine ⟨hk, hmul.le, ?_, hup⟩
  apply (Real.log_le_log_iff (pow_pos (by linarith) _) (Real.rpow_pos_of_pos (by linarith) _)).mp
  rw [Real.log_pow, Real.log_rpow (by linarith)]
  have h := mul_le_mul_of_nonneg_right hup hlz.le
  rwa [mul_right_comm, div_mul_cancel₀ _ hlz.ne'] at h

/-- Every coefficient strictly below the squared-logarithmic threshold holds eventually. -/
theorem eventually_radix_gap_of_wait {b : ℕ} {x η C : ℝ}
    (hb : 2 ≤ b) (hη : 1 < η) (hC : 0 ≤ C)
    (hw : RadixHitWait b x η C) {A : ℝ}
    (hA : A < 1 / (Real.log (b : ℝ) * Real.log η)) :
    ∀ᶠ N : ℕ in atTop,
      A ≤ (N : ℝ) * (1 - radixDiscrepancy b x N) / (Real.log (N : ℝ)) ^ 2 := by
  let A₀ := max A 0
  let a := Real.log (b : ℝ)
  let e := Real.log η
  have hb' : (1 : ℝ) < b := by exact_mod_cast (show 1 < b by omega)
  have ha : 0 < a := Real.log_pos hb'
  have he : 0 < e := Real.log_pos hη
  have hA₀ : 0 ≤ A₀ := le_max_right _ _
  have hA₁ : A₀ * (a * e) < 1 := by
    apply (lt_div_iff₀ (mul_pos ha he)).mp
    exact max_lt hA (by positivity)
  let ρ := Real.sqrt (A₀ * (a * e))
  have hρ : 0 ≤ ρ := Real.sqrt_nonneg _
  have hρsq : ρ ^ 2 = A₀ * (a * e) := Real.sq_sqrt (by positivity)
  have hρ₁ : ρ < 1 := by nlinarith only [hρsq, hA₁, hρ]
  let u := (ρ + 1) / 2
  let v := (u + 1) / 2
  have hu : 0 < u := by dsimp [u]; linarith
  have hρu : ρ < u := by dsimp [u]; linarith
  have huv : u < v := by dsimp [u,v]; linarith
  have hv : v < 1 := by dsimp [u,v]; linarith
  have hv₀ : 0 < v := hu.trans huv
  have hcoef : A₀ ≤ (u / a) * (u / e) := by
    apply le_of_mul_le_mul_right _ (mul_pos ha he)
    rw [show (u / a) * (u / e) * (a * e) = u ^ 2 by field_simp]
    rw [← hρsq]
    exact sq_le_sq₀ hρ hu.le |>.mpr hρu.le
  let B := (η * (v / a) + C) / (η - 1)
  have hB : 0 < B := by dsimp [B]; exact div_pos (by positivity) (by linarith)
  have ht : Tendsto (fun N : ℕ => Real.log (N : ℝ)) atTop atTop :=
    Real.tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  filter_upwards [eventually_ge_atTop (2 : ℕ),
    ht.eventually_ge_atTop (max 1 (max (a / (v - u)) (e / (v - u)))),
    eventually_log_pow_lt_rpow 1 (sub_pos.mpr hv) (2 * B),
    eventually_log_pow_lt_rpow 2 (sub_pos.mpr hv) (A₀ * (((b : ℝ) + 1) * b)),
    eventually_log_pow_lt_rpow 2 zero_lt_one (4 * A₀)] with N hN hl hwait hmass hpairs
  let n : ℝ := N
  let X := Real.log n
  have hn : 1 < n := by dsimp [n]; exact_mod_cast (show 1 < N by omega)
  have hn₀ : 0 < n := by linarith
  have hX : 1 ≤ X := (le_max_left _ _).trans hl
  have hXa : a / (v - u) ≤ X := (le_max_left _ _).trans ((le_max_right _ _).trans hl)
  have hXe : e / (v - u) ≤ X := (le_max_right _ _).trans ((le_max_right _ _).trans hl)
  let K := ⌊(v / a) * X⌋₊
  let J := ⌊(v / e) * X⌋₊
  obtain ⟨hK, hKlow, hKpow, hKbound⟩ := floor_log_bounds hb' hn hu huv hXa
  obtain ⟨hJ, hJlow, hJpow, _⟩ := floor_log_bounds hη hn hu huv hXe
  have hXX : 0 < X ^ 2 := by positivity
  have hn_prod : n ^ (1 - v) * n ^ v = n := by
    rw [← Real.rpow_add hn₀, sub_add_cancel, Real.rpow_one]
  have hBK : ((η * (K : ℝ) + C) / (η - 1)) ≤ B * X := by
    apply (div_le_iff₀ (sub_pos.mpr hη)).mpr
    dsimp [B]
    rw [div_mul_eq_mul_div, div_mul_cancel₀ _ (sub_pos.mpr hη).ne']
    nlinarith only [mul_le_mul_of_nonneg_left hKbound (show 0 ≤ η by linarith),
      mul_le_mul_of_nonneg_left hX hC]
  have hcount : A₀ * X ^ 2 ≤ (K : ℝ) * (J : ℝ) := by
    have h := mul_le_mul hKlow hJlow (show 0 ≤ (u / e) * X by positivity) (Nat.cast_nonneg K)
    linarith only [h, mul_le_mul_of_nonneg_right hcoef hXX.le]
  have hpair : A₀ * X ^ 2 ≤ (n - 1) / 2 := by
    rw [Real.rpow_one] at hpairs
    have : (2 : ℝ) ≤ (N : ℝ) := by exact_mod_cast hN
    linarith only [hpairs, this]
  have hshort : A₀ * X ^ 2 ≤ n / (((b : ℝ) + 1) * (b : ℝ) ^ (K + 1)) := by
    apply (le_div_iff₀ (by positivity)).mpr
    rw [pow_succ (b : ℝ) K]
    have h : (A₀ * (((b : ℝ) + 1) * b) * X ^ 2) * n ^ v < n ^ (1 - v) * n ^ v :=
      mul_lt_mul_of_pos_right hmass (Real.rpow_pos_of_pos hn₀ v)
    rw [hn_prod] at h
    have h' := mul_le_mul_of_nonneg_left (show (b : ℝ) ^ K ≤ n ^ v from hKpow)
      (show 0 ≤ A₀ * X ^ 2 * (((b : ℝ) + 1) * b) by positivity)
    linarith only [h, h']
  have hlogN : 2 * B * X < n ^ (1 - v) := by
    simpa only [pow_one] using hwait
  have htotal : ((η * (K : ℝ) + C) / (η - 1)) * η ^ J < n - 1 := by
    have h := mul_lt_mul_of_pos_right hlogN (Real.rpow_pos_of_pos hn₀ v)
    rw [hn_prod] at h
    have h' := mul_le_mul hBK hJpow (show 0 ≤ η ^ J by positivity)
      (show 0 ≤ B * X by positivity)
    have : (2 : ℝ) ≤ (N : ℝ) := by exact_mod_cast hN
    linarith only [h, h', this]
  have hg := radix_gap_mass_of_wait hb hN hK hJ hη hC hw htotal
  apply (le_div_iff₀ hXX).mpr
  exact (mul_le_mul_of_nonneg_right (le_max_left A 0) hXX.le).trans
    ((le_min hshort (le_min hpair hcount)).trans hg)

/-- Arbitrarily small excess waiting slopes force the normalized gap mass to diverge. -/
theorem tendsto_radix_gap_of_all_waits {b : ℕ} {x : ℝ} (hb : 2 ≤ b)
    (hw : ∀ ε : ℝ, 0 < ε → ∃ C : ℝ, 0 ≤ C ∧ RadixHitWait b x (1 + ε) C) :
    Tendsto (fun N : ℕ =>
      (N : ℝ) * (1 - radixDiscrepancy b x N) / (Real.log (N : ℝ)) ^ 2)
      atTop atTop := by
  apply tendsto_atTop.mpr
  intro A
  have hb' : (1 : ℝ) < b := by exact_mod_cast (show 1 < b by omega)
  let a := Real.log (b : ℝ)
  have ha : 0 < a := Real.log_pos hb'
  let T := max A 0 + 1
  have hT : 0 < T := by dsimp [T]; positivity
  let η := Real.exp (1 / (a * T))
  have hη : 1 < η := Real.one_lt_exp_iff.mpr (by positivity)
  obtain ⟨C, hC, h⟩ := hw (η - 1) (by linarith)
  rw [show 1 + (η - 1) = η by ring] at h
  apply eventually_radix_gap_of_wait hb hη hC h
  rw [show Real.log (b : ℝ) * Real.log η = 1 / T by
    dsimp [η]; rw [Real.log_exp]; change a * (1 / (a * T)) = _; field_simp]
  rw [one_div_one_div]
  dsimp [T]
  linarith [le_max_left A 0]

/-- Eventual approximation lower bounds on powers of a fixed radix. -/
def RadixApprox (b : ℕ) (z : ℝ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ c : ℝ, 0 < c ∧
    ∀ᶠ p : ℕ in atTop, ∀ M : ℤ,
      c * (b : ℝ) ^ (-(1 + ε) * (p : ℝ)) ≤
        |z - (M : ℝ) / (b : ℝ) ^ p|

/-- The fixed-prime-support approximation hypothesis for rational-affine logarithms. -/
def LogSmoothBound : Prop :=
  ∀ s : ℚ, 0 < s → s ≠ 1 → ∀ u : ℚ, u ≠ 0 → ∀ v : ℚ, ∀ S : Finset ℕ,
    ∀ ε : ℝ, 0 < ε → ∃ Q : ℕ, ∀ q : ℕ, Q ≤ q → q.primeFactors ⊆ S → ∀ p : ℤ,
      (q : ℝ) ^ (-(1 + ε)) < |((u : ℝ) * Real.log (s : ℝ) + (v : ℝ)) -
        (p : ℝ) / (q : ℝ)|

/-! ## Consecutive nonhits and waiting times -/

private theorem exists_int_of_distInt_lt {y s : ℝ} (h : distInt y < s) :
    ∃ k : ℤ, |y - (k : ℝ)| < s := by
  obtain ⟨k, hk⟩ := near_iff_distInt_le.mpr (le_refl (distInt y))
  exact ⟨k, hk.trans_lt h⟩

/-- A consecutive nonhit run forces one rational approximation at its initial denominator. -/
theorem exists_radix_approx_of_nonhits {b p t : ℕ} {z : ℝ}
    (hb : 2 ≤ b) (hpt : p ≤ t)
    (h : ∀ j : ℕ, p ≤ j → j ≤ t →
      distInt ((b : ℝ) ^ j * z) < 1 / ((b : ℝ) + 1)) :
    ∃ M : ℤ, |z - (M : ℝ) / (b : ℝ) ^ p| <
      (1 / ((b : ℝ) + 1)) / (b : ℝ) ^ t := by
  let s : ℝ := 1 / ((b : ℝ) + 1)
  have hbR : 0 < (b : ℝ) := by exact_mod_cast (show 0 < b by omega)
  have hscale : (b : ℝ) * s + s = 1 := by dsimp [s]; field_simp
  obtain ⟨M, hM⟩ := exists_int_of_distInt_lt (h p le_rfl hpt)
  refine ⟨M, ?_⟩
  have hrun (k : ℕ) (hk : p + k ≤ t) :
      |(b : ℝ) ^ (p+k) * z - (b : ℝ) ^ k * (M : ℝ)| < s := by
    induction k with
    | zero => simpa [s] using hM
    | succ k ih =>
      let m : ℤ := (b : ℤ) ^ k * M
      have hmcast : (m : ℝ) = (b : ℝ) ^ k * (M : ℝ) := by simp [m]
      have hm : |(b : ℝ) ^ (p+k) * z - (m : ℝ)| < s := by
        rw [hmcast]
        exact ih (by omega)
      obtain ⟨n, hn⟩ := exists_int_of_distInt_lt (h (p+(k+1)) (by omega) hk)
      have hdef :
          |(n : ℝ) - (b : ℝ) * (m : ℝ)| < 1 := calc
        _ = |(b : ℝ) * ((b : ℝ) ^ (p+k) * z - (m : ℝ)) -
          ((b : ℝ) ^ (p+(k+1)) * z - (n : ℝ))| := by
            rw [show p+(k+1) = (p+k)+1 by omega, pow_succ]
            congr 1
            ring
        _ ≤ (b : ℝ) * |(b : ℝ) ^ (p+k) * z - (m : ℝ)| +
          |(b : ℝ) ^ (p+(k+1)) * z - (n : ℝ)| := by
            have habs := abs_sub_le
              ((b : ℝ) * ((b : ℝ) ^ (p+k) * z - (m : ℝ))) (0 : ℝ)
              ((b : ℝ) ^ (p+(k+1)) * z - (n : ℝ))
            rw [sub_zero, zero_sub, abs_neg, abs_mul, abs_of_pos hbR] at habs
            exact habs
        _ < (b : ℝ) * s + s :=
          add_lt_add (mul_lt_mul_of_pos_left hm hbR) hn
        _ = 1 := hscale
      have hdefI : |n - (b : ℤ) * m| < 1 := by exact_mod_cast hdef
      have hnm : n = (b : ℤ) * m := by
        have h := abs_lt.mp hdefI
        omega
      have hncast : (n : ℝ) = (b : ℝ) ^ (k+1) * (M : ℝ) := by
        rw [hnm, Int.cast_mul, hmcast, pow_succ]
        push_cast
        ring
      simpa only [hncast] using hn
  have hh := hrun (t-p) (by omega)
  rw [show p+(t-p) = t by omega] at hh
  change |z - (M : ℝ) / (b : ℝ) ^ p| < s / (b : ℝ) ^ t
  rw [lt_div_iff₀ (pow_pos hbR _)]
  have hcancel : (M : ℝ) / (b : ℝ) ^ p * (b : ℝ) ^ t =
      (b : ℝ) ^ (t-p) * (M : ℝ) := by
    nth_rw 1 [show t = p+(t-p) by omega, pow_add]
    rw [← mul_assoc, div_mul_cancel₀ _ (pow_pos hbR p).ne']
    ring
  conv_lhs =>
    rw [← abs_of_pos (pow_pos hbR t), ← abs_mul, sub_mul, hcancel, mul_comm z]
  exact hh

/-- A radix approximation bound yields a hit from every start, including early indices. -/
theorem radixHitWait_of_radixApprox {b : ℕ} {x : ℝ} (hb : 2 ≤ b)
    (ha : RadixApprox b (((b : ℝ) - 1) * x)) :
    ∀ ε : ℝ, 0 < ε → ∃ C : ℝ, 0 ≤ C ∧ RadixHitWait b x (1 + ε) C := by
  intro ε hε
  obtain ⟨c, hc, hevent⟩ := ha ε hε
  obtain ⟨p₀, hp₀⟩ := eventually_atTop.mp hevent
  let η : ℝ := 1 + ε
  have hη : 1 ≤ η := by dsimp [η]; linarith
  let s : ℝ := 1 / ((b : ℝ) + 1)
  have hb1 : 1 < (b : ℝ) := by exact_mod_cast (show 1 < b by omega)
  have hbR : 0 < (b : ℝ) := by linarith
  have hs : 0 < s := by dsimp [s]; positivity
  obtain ⟨H, hH⟩ := ((tendsto_pow_atTop_atTop_of_one_lt hb1).eventually_ge_atTop (s / c)).exists
  have hH' : s ≤ c * (b : ℝ) ^ H := by
    simpa [mul_comm] using (div_le_iff₀ hc).mp hH
  let endpoint (p : ℕ) : ℕ := ⌈η * (p : ℝ)⌉₊ + H
  have hh (p : ℕ) (hp : p₀ ≤ p) :
      ∃ t : ℕ, p ≤ t ∧ t ≤ endpoint p ∧
        s ≤ distInt ((b : ℝ) ^ t * (((b : ℝ) - 1) * x)) := by
    let q : ℕ := ⌈η * (p : ℝ)⌉₊
    have hceil : η * (p : ℝ) ≤ (q : ℝ) := Nat.le_ceil _
    have hpq : p ≤ q := by
      exact_mod_cast (calc (p : ℝ) = 1 * (p : ℝ) := by ring
                           _ ≤ η * (p : ℝ) := by gcongr
                           _ ≤ (q : ℝ) := hceil)
    have hp' : p ≤ endpoint p := hpq.trans (Nat.le_add_right q H)
    by_contra hn
    have hquiet (j : ℕ) (hj : p ≤ j) (hj' : j ≤ endpoint p) :
        distInt ((b : ℝ) ^ j * (((b : ℝ) - 1) * x)) < s :=
      lt_of_not_ge (fun hh => hn ⟨j, hj, hj', hh⟩)
    obtain ⟨M, hM⟩ := exists_radix_approx_of_nonhits hb hp' hquiet
    have hq : (b : ℝ) ^ (η * (p : ℝ)) ≤ (b : ℝ) ^ q := by
      rw [← Real.rpow_natCast]
      exact Real.rpow_le_rpow_of_exponent_le hb1.le hceil
    have hsmall : s / (b : ℝ) ^ endpoint p ≤ c * (b : ℝ) ^ (-(1 + ε) * (p : ℝ)) := by
      rw [show -(1+ε) * (p : ℝ) = -(η * (p : ℝ)) by dsimp [η]; ring,
        Real.rpow_neg hbR.le, ← div_eq_mul_inv]
      apply (div_le_div_iff₀ (pow_pos hbR _) (Real.rpow_pos_of_pos hbR _)).mpr
      calc
        _ ≤ (c * (b : ℝ) ^ H) * (b : ℝ) ^ q :=
          mul_le_mul hH' hq (Real.rpow_nonneg hbR.le _) (by positivity)
        _ = c * (b : ℝ) ^ endpoint p := by change _ = c * (b : ℝ) ^ (q+H); rw [pow_add]; ring
    exact (not_lt_of_ge (hp₀ p hp M)) (hM.trans_le hsmall)
  let C := η * (p₀ : ℝ) + (H : ℝ) + 1
  have hη0 : 0 ≤ η := by linarith
  refine ⟨C, by dsimp [C]; positivity, ?_⟩
  intro p
  obtain ⟨t, ht, hfit, hhit⟩ := hh (max p p₀) (le_max_right _ _)
  refine ⟨t, (le_max_left _ _).trans ht, ?_, hhit⟩
  have hmax : ((max p p₀ : ℕ) : ℝ) ≤ (p : ℝ) + (p₀ : ℝ) := by
    exact_mod_cast (show max p p₀ ≤ p + p₀ by omega)
  have hceil := Nat.ceil_lt_add_one (mul_nonneg hη0 (Nat.cast_nonneg (max p p₀)))
  have hprod := mul_le_mul_of_nonneg_left hmax hη0
  have hfitR : (t : ℝ) ≤ (endpoint (max p p₀) : ℝ) := by exact_mod_cast hfit
  dsimp only [endpoint] at hfitR
  rw [Nat.cast_add] at hfitR
  change (t : ℝ) ≤ η * (p : ℝ) + C
  dsimp [C]
  linarith only [hceil, hprod, hfitR]

/-- The approximation bound implies divergence of the squared-logarithmic gap mass. -/
theorem tendsto_radix_gap_of_radixApprox {b : ℕ} {x : ℝ} (hb : 2 ≤ b)
    (ha : RadixApprox b (((b : ℝ) - 1) * x)) :
    Tendsto (fun N : ℕ =>
      (N : ℝ) * (1 - radixDiscrepancy b x N) / (Real.log (N : ℝ)) ^ 2) atTop atTop :=
  tendsto_radix_gap_of_all_waits hb (radixHitWait_of_radixApprox hb ha)

/-! ## Every-start waiting bounds and proportional windows -/

/-- Every start admits a hit with arbitrarily small excess slope and a fixed overhead. -/
def EveryStartHitWait (A : Set ℕ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ C : ℝ, 0 ≤ C ∧
    ∀ p : ℕ, ∃ t ∈ A, p ≤ t ∧ (t : ℝ) ≤ (1 + ε) * (p : ℝ) + C

private theorem exists_geometric_hits {A : Set ℕ} (hA : EveryStartHitWait A)
    {r : ℝ} (hr : 1 < r) :
    ∃ D : ℝ, 0 < D ∧ ∀ p : ℕ, ∃ f : ℕ → ℕ, StrictMono f ∧
      ∀ k : ℕ, f k ∈ A ∧ p ≤ f k ∧
        (f k : ℝ) + D ≤ r ^ (k + 1) * ((p : ℝ) + D) := by
  obtain ⟨C, hC, hw⟩ := hA (r - 1) (sub_pos.mpr hr)
  rw [show 1 + (r - 1) = r by ring] at hw
  choose next hnext using hw
  -- This shift absorbs both the overhead and the restart one index later.
  let D : ℝ := (r + C) / (r - 1)
  have hr₀ : 0 < r := zero_lt_one.trans hr
  have hD : 0 < D := div_pos (add_pos_of_pos_of_nonneg hr₀ hC) (sub_pos.mpr hr)
  have hDr : r + C + D = r * D := by
    have h := div_mul_cancel₀ (r + C) (sub_pos.mpr hr).ne'
    change D * (r - 1) = _ at h
    linarith only [h]
  refine ⟨D, hD, fun p => ?_⟩
  let f : ℕ → ℕ := Nat.rec (next p) (fun _ t => next (t + 1))
  have hf : StrictMono f := strictMono_nat_of_lt_succ fun k =>
    (Nat.lt_succ_self (f k)).trans_le (hnext (f k + 1)).2.1
  have hmem (k : ℕ) : f k ∈ A := by
    cases k with
    | zero => exact (hnext p).1
    | succ k => exact (hnext (f k + 1)).1
  refine ⟨f, hf, fun k => ⟨hmem k, (hnext p).2.1.trans (hf.monotone (Nat.zero_le k)), ?_⟩⟩
  induction k with
  | zero =>
      have h : Nat.cast (f 0) ≤ r * (p : ℝ) + C := (hnext p).2.2
      simp only [Nat.zero_add, pow_one]
      linarith only [h, hDr, hr₀]
  | succ k ih =>
      have h : Nat.cast (f (k + 1)) ≤ r * (Nat.cast (f k) + 1) + C := by
        simpa only [Nat.cast_add, Nat.cast_one] using (hnext (f k + 1)).2.2
      calc
        _ ≤ r * (Nat.cast (f k) + D) := by linarith only [h, hDr]
        _ ≤ r * (r ^ (k + 1) * ((p : ℝ) + D)) :=
          mul_le_mul_of_nonneg_left ih hr₀.le
        _ = _ := by rw [pow_succ r (k + 1)]; ac_rfl

/-- Every sufficiently late open-left proportional window contains any prescribed number of hits. -/
theorem tendsto_proportional_window_hits {A : Set ℕ} (hA : EveryStartHitWait A)
    {η : ℝ} (hη : 0 < η) (m : ℕ) :
    ∀ᶠ T : ℝ in atTop, ∃ S : Finset ℕ, S.card = m ∧
      ∀ n ∈ S, n ∈ A ∧ T < (n : ℝ) ∧ (n : ℝ) ≤ (1 + η) * T := by
  cases m with
  | zero =>
      exact Eventually.of_forall fun _ => ⟨∅, rfl, by simp⟩
  | succ m =>
      let l : ℝ := 1 + η / 2
      have hl : 1 < l := by dsimp [l]; linarith
      let r := Real.exp (Real.log l / (m + 1 : ℕ))
      have hr : 1 < r := Real.one_lt_exp_iff.mpr
        (div_pos (Real.log_pos hl) (by positivity))
      have hrpow : r ^ (m + 1) = l := by
        dsimp [r]
        rw [← Real.exp_nat_mul, mul_div_cancel₀ _ (by positivity),
          Real.exp_log (zero_lt_one.trans hl)]
      obtain ⟨D, hD, h⟩ := exists_geometric_hits hA hr
      filter_upwards [eventually_ge_atTop (0 : ℝ),
        eventually_ge_atTop (l * (1 + D) / (η / 2))] with T hT hlarge
      let p := ⌊T⌋₊ + 1
      have hp : T < (p : ℝ) := by simpa [p] using Nat.lt_floor_add_one T
      have hp' : (p : ℝ) ≤ T + 1 := by
        simpa [p] using add_le_add_right (Nat.floor_le hT) 1
      obtain ⟨f, hf, hfit⟩ := h p
      refine ⟨(range (m + 1)).image f, by simp [card_image_of_injective, hf.injective], ?_⟩
      intro n hn
      obtain ⟨k, hk, rfl⟩ := mem_image.mp hn
      have hkm : k + 1 ≤ m + 1 := mem_range.mp hk
      obtain ⟨hmem, hpf, hupper⟩ := hfit k
      refine ⟨hmem, hp.trans_le (by exact_mod_cast hpf), ?_⟩
      have hpow := pow_le_pow_right₀ hr.le hkm
      rw [hrpow] at hpow
      have hs : l * (1 + D) ≤ T * (η / 2) :=
        (div_le_iff₀ (half_pos hη)).mp hlarge
      calc
        _ ≤ r ^ (k + 1) * ((p : ℝ) + D) := by linarith only [hupper, hD]
        _ ≤ l * (T + 1 + D) := mul_le_mul hpow (add_le_add_left hp' D)
          (by positivity) (zero_lt_one.trans hl).le
        _ ≤ _ := by dsimp [l] at hs ⊢; linarith only [hs]

/-! ## Base-four lag hits -/

/-- Base-four starts whose lag-one circular displacement is at least one fifth. -/
def Base4LagHits (x : ℝ) : Set ℕ :=
  {n | 1 / 5 ≤ distInt (3 * (4 : ℝ) ^ n * x)}

/-! ## Composition with Krisman's fixed-prime-support theorem -/

theorem krisman_logSmoothBound : LogSmoothBound :=
  MuBLog.theoremB

private theorem radixApprox_affine_log {b : ℕ} (hb : 2 ≤ b)
    (s : ℚ) (hs : 0 < s) (hs1 : s ≠ 1) (u : ℚ) (hu : u ≠ 0) (v : ℚ) :
    RadixApprox b ((u : ℝ) * Real.log (s : ℝ) + (v : ℝ)) := by
  intro ε hε
  obtain ⟨Q, hQ⟩ := krisman_logSmoothBound s hs hs1 u hu v b.primeFactors ε hε
  refine ⟨1, zero_lt_one, ?_⟩
  have hb1 : 1 < b := by omega
  filter_upwards [(tendsto_pow_atTop_atTop_of_one_lt hb1).eventually_ge_atTop Q] with p hp
  intro M
  have hsupport : (b ^ p).primeFactors ⊆ b.primeFactors := by
    intro r hr
    obtain ⟨hprime, hdvd, _⟩ := Nat.mem_primeFactors.mp hr
    exact Nat.mem_primeFactors.mpr ⟨hprime, hprime.dvd_of_dvd_pow hdvd, by omega⟩
  have hpow : ((b ^ p : ℕ) : ℝ) ^ (-(1 + ε)) =
      (b : ℝ) ^ (-(1 + ε) * (p : ℝ)) := by
    rw [Nat.cast_pow, ← Real.rpow_natCast, ← Real.rpow_mul (Nat.cast_nonneg b), mul_comm]
  have h := (hQ (b ^ p) hp hsupport M).le
  rw [hpow, Nat.cast_pow] at h
  simpa only [one_mul] using h

private theorem radixApprox_lag_affine_log {b : ℕ} (hb : 2 ≤ b)
    (s : ℚ) (hs : 0 < s) (hs1 : s ≠ 1) (u : ℚ) (hu : u ≠ 0) (v : ℚ) :
    RadixApprox b (((b : ℝ) - 1) * ((u : ℝ) * Real.log (s : ℝ) + (v : ℝ))) := by
  let g := b - 1
  have hg : (g : ℚ) ≠ 0 := by exact_mod_cast (show g ≠ 0 by dsimp [g]; omega)
  have hgR : (g : ℝ) = (b : ℝ) - 1 := by
    rw [show g = b - 1 from rfl, Nat.cast_sub (show 1 ≤ b by omega), Nat.cast_one]
  simpa only [Rat.cast_mul, Rat.cast_natCast, hgR, mul_add, mul_assoc] using
    radixApprox_affine_log hb s hs hs1 ((g : ℚ) * u) (mul_ne_zero hg hu) ((g : ℚ) * v)

/-- The discrepancy gap diverges after squared-logarithmic normalization in every radix. -/
theorem log_affine_all_radix_discrepancy_gap (b : ℕ) (hb : 2 ≤ b)
    (s : ℚ) (hs : 0 < s) (hs1 : s ≠ 1) (u : ℚ) (hu : u ≠ 0) (v : ℚ) :
    Tendsto (fun N : ℕ =>
      (N : ℝ) * (1 - radixDiscrepancy b ((u : ℝ) * Real.log (s : ℝ) + (v : ℝ)) N) /
        (Real.log (N : ℝ)) ^ 2) atTop atTop :=
  tendsto_radix_gap_of_radixApprox hb (radixApprox_lag_affine_log hb s hs hs1 u hu v)

theorem log2_all_radix_discrepancy_gap (b : ℕ) (hb : 2 ≤ b) :
    Tendsto (fun N : ℕ =>
      (N : ℝ) * (1 - radixDiscrepancy b (Real.log (2 : ℝ)) N) / (Real.log (N : ℝ)) ^ 2)
      atTop atTop := by
  simpa using log_affine_all_radix_discrepancy_gap b hb 2 (by norm_num) (by norm_num)
    1 (by norm_num) 0

private theorem log2_base4LagHitWait : EveryStartHitWait (Base4LagHits (Real.log 2)) := by
  have hb : 2 ≤ (4 : ℕ) := by norm_num
  have ha : RadixApprox 4 (((4 : ℝ) - 1) * Real.log 2) := by
    simpa using radixApprox_lag_affine_log hb 2 (by norm_num) (by norm_num) 1 (by norm_num) 0
  intro ε hε
  obtain ⟨C, hC, hwait⟩ := radixHitWait_of_radixApprox hb ha ε hε
  refine ⟨C, hC, fun p => ?_⟩
  obtain ⟨t, hpt, ht, hhit⟩ := hwait p
  refine ⟨t, ?_, hpt, ht⟩
  change 1 / 5 ≤ distInt (3 * (4 : ℝ) ^ t * Real.log 2)
  norm_num at hhit
  simpa only [mul_left_comm, mul_assoc] using hhit

theorem log2_base4_proportional_window_hits {η : ℝ} (hη : 0 < η) (m : ℕ) :
    ∀ᶠ T : ℝ in atTop, ∃ S : Finset ℕ, S.card = m ∧
      ∀ n ∈ S, n ∈ Base4LagHits (Real.log 2) ∧ T < (n : ℝ) ∧ (n : ℝ) ≤ (1 + η) * T :=
  tendsto_proportional_window_hits log2_base4LagHitWait hη m

/-- The number of one-fifth hits in `W_q = (q/2, ⌊5q/8⌋]` tends to infinity. -/
theorem log2_base4_Wq_hits (m : ℕ) :
    ∀ᶠ q : ℕ in atTop, ∃ S : Finset ℕ, S.card = m ∧
      ∀ n ∈ S, n ∈ Base4LagHits (Real.log 2) ∧ (q : ℝ) / 2 < (n : ℝ) ∧
        n ≤ ⌊5 * (q : ℝ) / 8⌋₊ := by
  have htop : Tendsto (fun q : ℕ => (q : ℝ) / 2) atTop atTop :=
    tendsto_natCast_atTop_atTop.atTop_div_const (by norm_num)
  filter_upwards [htop.eventually
    (log2_base4_proportional_window_hits (η := 1 / 4) (by norm_num) m)] with q hq
  obtain ⟨S, hcard, hS⟩ := hq
  refine ⟨S, hcard, fun n hn => ?_⟩
  obtain ⟨ha, hleft, hright⟩ := hS n hn
  exact ⟨ha, hleft, Nat.le_floor (by linarith only [hright])⟩

#print axioms MuBLog.theoremB
#print axioms krisman_logSmoothBound
#print axioms log_affine_all_radix_discrepancy_gap
#print axioms log2_all_radix_discrepancy_gap
#print axioms log2_base4_proportional_window_hits
#print axioms log2_base4_Wq_hits

end Phase61.LogComposition
