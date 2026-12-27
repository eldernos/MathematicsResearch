module

public import NormalityChecker.Phase92FieldBudget
public import NormalityChecker.Phase90GuardSpec

/-!
# Phase 92 Field Spec: ONE Single Computable Multivariate Guarded Selector (`mvFieldLabels`)

Freezes **ONE single total computable selector** `mvFieldLabels : ℕ → ℕ` (completely
independent of dimension `d : ℕ` and independent of any label injection `ι : Fin d → ℕ`!),
combining the arbitrary-support sparse rational score tree (`mvFieldScore`, `descendWith`)
with the dynamic fresh-spare-label rational guard (`mvOverride`, `mvCertify`, `freshSpare`,
`findThreat`, `mvGuardDecision`):

- At unreserved blocks (`slotOf r j = none`) or width-1 shells (`width r = 1`): ordinary
  greedy `pick` on `mvFieldScore` with deterministic lexicographic tie-breaking.
- At reserved blocks (`slotOf r j = some t`, `0 ≤ t < r`, `j = rankOf r t`):
  1. Decode `(p, q) = decodeSparseExpr (trailingZeros (t + 1))`;
  2. Compute the active variable support `vars = activeVars p q` and dynamically compute
     the fresh inactive spare label `spareNat = freshSpare vars = listMaxNat vars + 1`
     (`spareNat ∉ vars` and `∀ v ∈ vars, v < spareNat`);
  3. Check availability `spareNat < width r` (declining to `none` if `width r ≤ spareNat`);
  4. Evaluate `mvCertify p q (fun lbl => [S_lbl, S_lbl + tailQ m])` where
     `S_lbl = partialQFor lbl (view r past x) (m - 1)` and `m = first r j`;
  5. If certification succeeds with `some (axisNat, c, C)`, force `mvCand1` or `mvCand0`
     via `mvGuardDecision`, swapping `(axis, spare)` between slot offsets `0` and `1`
     while fixing EVERY other active and inactive label at identical slot offsets `≥ 2`;
     otherwise return `none` (greedy `pick` fallback).

Also proves symbolic enclosures for `W_0`, `W_1` (born at `r = 216`), and `W_2` (born at
`r = 729`) without reducing giant ground powers, prefix causality `mvOverride_congr`,
forced-choice budget `mv_forcedCount_le` (`≤ r`), `mv_budgetSmall`, and the arity-parametric
offer firing theorem `mv_offer_margin`.
-/

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase92Field
open Phase85Deterministic Phase84ConcreteMean Phase85Patterns Phase86Det Phase89Joint
open Phase90Guard Phase91Field
open Function
attribute [local instance] order

/-- **Single-Stream Dynamic-Spare Rational Guard Override (`mvOverride`).**
Independent of query dimension `d` and label injection `ι`: computes `freshSpare (activeVars p q)`
dynamically from the scheduled expression `(p, q) = decodeSparseExpr (trailingZeros (t + 1))`
and waits until `freshSpare (activeVars p q) < width r`. -/
def mvOverride (r : ℕ) (past : ℕ → ℕ) (j : ℕ) (x : Path (P r)) : Option (P r) :=
  match slotOf r j with
  | none => none
  | some t =>
    let pq := decodeSparseExpr (trailingZeros (t + 1))
    let vars := activeVars pq.1 pq.2
    let spareNat := freshSpare vars
    if hsp : spareNat < width r then
      let m := first r j
      let S : ℕ → ℚ := fun lbl => partialQFor lbl (view r past x) (m - 1)
      match mvCertify pq.1 pq.2 (fun lbl => (S lbl, S lbl + tailQ m)) with
      | none => none
      | some (axisNat, c, C) =>
        if hax : axisNat < width r then
          let hw : 2 ≤ width r := lt_of_le_of_lt (one_le_freshSpare vars) hsp
          let axis : Fin (width r) := ⟨axisNat, hax⟩
          let spare : Fin (width r) := ⟨spareNat, hsp⟩
          some (if mvGuardDecision pq.1 pq.2 S m hw axis spare c C
                then mvCand1 hw axis spare else mvCand0 hw axis spare)
        else none
    else none

/-- Shell selection path for the frozen Phase 92 single-selector multivariate stream. -/
def mvChoose (r : ℕ) (past : ℕ → ℕ) : Path (P r) :=
  mvPerturbedChoose mvOverride r past

/-- Shell-by-shell disclosed state for `mvFieldLabels`. -/
def mvState : ℕ → ℕ → ℕ := mvPerturbedState mvOverride

/-- **The ONE Single Total Computable Selector (`mvFieldLabels : ℕ → ℕ`)** for Phase 92
Package E, independent of dimension `d` and label injection `ι : Fin d → ℕ`. -/
def mvFieldLabels (m : ℕ) : ℕ := mvPerturbedLabels mvOverride m

/-- Selected block permutation path in shell `r`. -/
def mvFieldPath (r : ℕ) : Path (P r) := mvPerturbedPath mvOverride r

/-- Real series value `W_i = ∑_{m odd, mvFieldLabels m = i} 2 / (m * 3^m)` for every `i : ℕ`
on the single computable stream `mvFieldLabels`. -/
noncomputable def mvFieldW (lbl : ℕ) : ℝ := mvPerturbedW mvOverride lbl

/-- Total computable rational partial-sum approximation to `mvFieldW lbl` through slot `u`. -/
def mvFieldApproximate (lbl u : ℕ) : ℚ := partialQFor lbl mvFieldLabels u

theorem mvFieldStable {r m : ℕ} (hm : m < 3 ^ r) :
    mvFieldLabels m = mvState r m :=
  mvPerturbedStable mvOverride hm

theorem mvFieldW_series (lbl : ℕ) :
    mvFieldW lbl = ∑' m : ℕ, if m % 2 = 1 ∧ mvFieldLabels m = lbl then
      2 / ((m : ℝ) * 3 ^ m) else 0 := by
  change value mvFieldLabels (singleLabel lbl) = _
  unfold value
  apply tsum_congr
  intro m
  by_cases h : mvFieldLabels m = lbl <;> simp [oddTerm, singleLabel, h, aval]

theorem mvFieldApproximate_error (lbl u : ℕ) :
    |mvFieldW lbl - (mvFieldApproximate lbl u : ℝ)| ≤ 1 / (((u : ℝ) + 1) * 3 ^ u) := by
  have h : (mvFieldApproximate lbl u : ℝ) = through mvFieldLabels (singleLabel lbl) u :=
    partialQFor_cast lbl mvFieldLabels u
  rw [h]
  change |value mvFieldLabels (singleLabel lbl) - through mvFieldLabels (singleLabel lbl) u| ≤ _
  simpa only [Nat.cast_one] using value_tail mvFieldLabels (singleLabel_bounded lbl) u

/-! ### Every class `lbl : ℕ` occurs infinitely often and has `0 < mvFieldW lbl` -/

theorem mvField_infinite_label (lbl : ℕ) :
    Set.Infinite {m | m % 2 = 1 ∧ mvFieldLabels m = lbl} := by
  intro h
  obtain ⟨M, hM⟩ := h.bddAbove
  obtain ⟨r, hr, hi, hm⟩ := ((K_tendsto.eventually_ge_atTop 20).and
    ((wlim.eventually_ge_atTop (lbl + 1)).and (eventually_ge_atTop M))).exists
  let x := mvFieldPath r
  let t := x 0 ⟨lbl, hi⟩
  have hrN : r < 3 ^ r := Nat.lt_pow_self (by decide)
  have hw : width r ≤ r := by
    have := large hr
    have he : width r ≤ K r := Nat.div_le_self _ _
    nlinarith [Nat.mul_le_mul_right (K r ^ 2) hr]
  have hj : 0 < count r := Nat.div_pos (by omega) (wpos r)
  have hl : place r 0 t.val < 3 ^ (r + 1) := by
    rw [pow3_succ]
    have := t.isLt
    simp only [place, first, mul_zero]
    omega
  have he : mvFieldLabels (place r 0 t.val) = lbl := by
    rw [mvFieldStable hl, mvState, mvPerturbedState, view_place _ _ _ hj]
    change ((x 0).symm (x 0 ⟨lbl, hi⟩)).val = lbl
    simp
  have ho : place r 0 t.val % 2 = 1 := by
    have := odd_pow3 r
    unfold place first
    omega
  have hle : place r 0 t.val ≤ M := hM ⟨ho, he⟩
  unfold place first at hle
  omega

theorem mvFieldW_pos (lbl : ℕ) : 0 < mvFieldW lbl := by
  obtain ⟨m, hm⟩ := (mvField_infinite_label lbl).nonempty
  obtain ⟨ho, hlbl⟩ := hm
  have hm_pos : 0 < m := by omega
  have hterm_pos : 0 < oddTerm mvFieldLabels (singleLabel lbl) m := by
    simp only [oddTerm, ho, ↓reduceIte, singleLabel, hlbl, Int.cast_one, one_mul, aval]
    positivity
  exact lt_of_lt_of_le hterm_pos
    ((summable_oddTerm mvFieldLabels (singleLabel_bounded lbl)).le_tsum m
      fun k _ => oddTerm_singleLabel_nonneg lbl mvFieldLabels k)

/-! ### Symbolic birth-shell enclosures for `W_0`, `W_1`, `W_2` (zero giant ground powers!) -/

theorem mvFieldLabels_one : mvFieldLabels 1 = 0 :=
  mvPerturbedLabels_one mvOverride

theorem mvState_lt (r : ℕ) : ∀ m : ℕ, mvState r m < width r := by
  induction r with
  | zero =>
    intro m
    change 0 < width 0
    exact wpos 0
  | succ r ih =>
    intro m
    exact lt_of_lt_of_le
      (view_lt r (mvState r) (mvChoose r (mvState r)) ih m)
      (wmono (Nat.le_succ r))

theorem mvFieldLabels_lt_width_pred {r m : ℕ} (hr : 1 ≤ r) (hm : m < 3 ^ r) :
    mvFieldLabels m < width (r - 1) := by
  rw [mvFieldStable hm]
  obtain ⟨r', rfl⟩ : ∃ r', r = r' + 1 := ⟨r - 1, by omega⟩
  simpa [mvState, mvPerturbedState, mvChoose] using
    view_lt r' (mvState r') (mvChoose r' (mvState r')) (mvState_lt r') m

theorem mvFieldLabels_eq_zero_of_lt_pow216 {m : ℕ} (hm : m < 3 ^ 216) :
    mvFieldLabels m = 0 := by
  have hlt := mvFieldLabels_lt_width_pred (r := 216) (by decide) hm
  clear hm
  have hw215 : width 215 = 1 := by
    have hnr : Nat.nthRoot 3 215 < 6 := by
      by_contra hge
      have : 6 ^ 3 ≤ 215 := (Nat.le_nthRoot_iff (by decide : 3 ≠ 0)).mp (not_lt.mp hge)
      omega
    unfold width K
    omega
  rw [show 216 - 1 = 215 by decide, hw215] at hlt
  exact Nat.lt_one_iff.mp hlt

theorem mvFieldLabels_lt_two_of_lt_pow729 {m : ℕ} (hm : m < 3 ^ 729) :
    mvFieldLabels m < 2 := by
  have hlt := mvFieldLabels_lt_width_pred (r := 729) (by decide) hm
  clear hm
  have hw728 : width 728 ≤ 2 := by
    have hnr : Nat.nthRoot 3 728 < 9 := by
      by_contra hge
      have : 9 ^ 3 ≤ 728 := (Nat.le_nthRoot_iff (by decide : 3 ≠ 0)).mp (not_lt.mp hge)
      omega
    unfold width K
    omega
  rw [show 729 - 1 = 728 by decide] at hlt
  exact lt_of_lt_of_le hlt hw728

/-- Explicit enclosure `[2/3, 25/36]` on `partialQFor 0 mvFieldLabels (m - 1)` and its parent
box at EVERY odd slot `m ≥ 3`. -/
theorem mv_box0_bounds {m : ℕ} (hm_odd : m % 2 = 1) (hm3 : 3 ≤ m) :
    (2 / 3 : ℚ) ≤ partialQFor 0 mvFieldLabels (m - 1) ∧
    partialQFor 0 mvFieldLabels (m - 1) + tailQ m ≤ 25 / 36 := by
  have h2 : partialQFor 0 mvFieldLabels 2 = 2 / 3 := by
    have hl1 : mvFieldLabels 1 = 0 := mvFieldLabels_one
    norm_num [partialQFor, sum_range_succ, singleLabel, hl1]
  have ht3 : tailQ 3 = 1 / 36 := by norm_num [tailQ, weightQ]
  have hnest := parentBoxFor_nest 0 mvFieldLabels (m₁ := 3) (m₂ := m) (by decide) hm_odd hm3
  unfold boxSub at hnest
  dsimp only at hnest
  rw [show 3 - 1 = 2 by decide, h2, ht3] at hnest
  exact ⟨hnest.1, by linarith [hnest.2]⟩

theorem mvFieldW0_bounds : (2 / 3 : ℝ) ≤ mvFieldW 0 ∧ mvFieldW 0 ≤ 25 / 36 := by
  have hmem : (partialQFor 0 mvFieldLabels 2 : ℝ) ≤ mvFieldW 0 ∧
      mvFieldW 0 ≤ ((partialQFor 0 mvFieldLabels 2 + tailQ 3 : ℚ) : ℝ) :=
    tail_enclosure_for 0 mvFieldLabels (m := 3) (by decide)
  obtain ⟨hlo, hhi⟩ := mv_box0_bounds (m := 3) (by decide) le_rfl
  rw [show 3 - 1 = 2 by decide] at hlo hhi
  have hloR := (Rat.cast_le (K := ℝ)).mpr hlo
  norm_num at hloR
  have hhiR := (Rat.cast_le (K := ℝ)).mpr hhi
  norm_num at hhiR
  rw [Rat.cast_add] at hmem
  exact ⟨hloR.trans hmem.1, hmem.2.trans hhiR⟩

private theorem exists_label_in_first_block (lbl : ℕ) {r : ℕ}
    (hw : lbl < width r) (hc : 0 < count r) :
    ∃ m1 : ℕ, 3 ^ r ≤ m1 ∧ m1 < 3 ^ r + 2 * width r ∧
      m1 % 2 = 1 ∧ mvFieldLabels m1 = lbl := by
  let t1 : Fin (width r) := (mvFieldPath r 0) ⟨lbl, hw⟩
  have ht1 : t1.val < width r := t1.isLt
  have hw_le : width r ≤ 3 ^ r := by
    have h1 : width r * count r ≤ 3 ^ r := by
      unfold count; rw [Nat.mul_comm]; exact Nat.div_mul_le_self (3 ^ r) (width r)
    have h2 : width r * 1 ≤ width r * count r := Nat.mul_le_mul_left _ hc
    omega
  have hl : place r 0 t1.val < 3 ^ (r + 1) := by
    rw [pow_succ]
    unfold place first
    omega
  refine ⟨place r 0 t1.val, ?_, ?_, ?_, ?_⟩
  · unfold place first; omega
  · unfold place first; omega
  · have := odd_pow3 r; unfold place first; omega
  · rw [mvFieldStable hl, mvState, mvPerturbedState, view_place r _ _ hc t1]
    change ((mvFieldPath r 0).symm ((mvFieldPath r 0) ⟨lbl, hw⟩)).val = lbl
    simp

private theorem partialQFor_zero_of_lt (lbl : ℕ) {N : ℕ} (hN : 0 < N)
    (hlbl : ∀ k < N, mvFieldLabels k < lbl) :
    partialQFor lbl mvFieldLabels (N - 1) = 0 := by
  unfold partialQFor
  refine sum_eq_zero fun k hk => ?_
  have hk_lt : k < N := by
    have := mem_range.mp hk
    omega
  have hne : mvFieldLabels k ≠ lbl := ne_of_lt (hlbl k hk_lt)
  simp [singleLabel, hne]

private theorem mv_born_label_bounds_aux {lbl r0 r1 m : ℕ}
    (hr0_pos : 1 ≤ r0) (hr1_ge : r0 + 2 ≤ r1)
    (hw_eq : width r0 = lbl + 1)
    (hlbl_room : 2 * lbl + 6 ≤ 8 * 3 ^ r0)
    (hc : 0 < count r0)
    (hzero : partialQFor lbl mvFieldLabels (3 ^ r0 - 1) = 0)
    (hm_odd : m % 2 = 1) (hm_ge : 3 ^ r1 ≤ m) :
    weightQ (3 ^ r0 + 2 * lbl) ≤ partialQFor lbl mvFieldLabels (m - 1) ∧
    partialQFor lbl mvFieldLabels (m - 1) + tailQ m ≤ tailQ (3 ^ r0) ∧
    partialQFor lbl mvFieldLabels (m - 1) + tailQ m ≤ 2 / 3 ∧
    partialQFor lbl mvFieldLabels (m - 1) + tailQ m ≤
      (11 / 10 : ℚ) * partialQFor lbl mvFieldLabels (m - 1) := by
  have hw_lt : lbl < width r0 := by omega
  obtain ⟨m1, hm1_ge, hm1_lt, hm1_odd, hlbl_m1⟩ := exists_label_in_first_block lbl hw_lt hc
  rw [hw_eq] at hm1_lt
  have h3_odd : (3 ^ r0) % 2 = 1 := odd_pow3 r0
  have hm1_le : m1 ≤ 3 ^ r0 + 2 * lbl := by omega
  have h3r0_ge3 : 3 ≤ 3 ^ r0 :=
    le_trans (by decide : 3 ≤ 3 ^ 1) (Nat.pow_le_pow_right (by decide) hr0_pos)
  have hm1_pos : 0 < m1 := by omega
  have h9_mul : 3 ^ r0 * 9 ≤ 3 ^ r1 := by
    have h1 : 3 ^ (r0 + 2) ≤ 3 ^ r1 := Nat.pow_le_pow_right (by decide) hr1_ge
    rw [pow_add] at h1
    simpa using h1
  have hm1_lt_m : m1 ≤ m - 1 := by omega
  have hS_ge : weightQ (3 ^ r0 + 2 * lbl) ≤ partialQFor lbl mvFieldLabels (m - 1) := by
    have hanti : weightQ (3 ^ r0 + 2 * lbl) ≤ weightQ m1 := weightQ_anti hm1_pos hm1_le
    have hsingle : weightQ m1 ≤ partialQFor lbl mvFieldLabels (m - 1) := by
      unfold partialQFor
      have hmem : m1 ∈ range (m - 1 + 1) := mem_range.mpr (by omega)
      refine le_trans ?_ (single_le_sum (f := fun k => if k % 2 = 1 then
          (singleLabel lbl (mvFieldLabels k) : ℚ) * (2 / ((k : ℚ) * 3 ^ k)) else 0)
        (fun k _ => by
          split_ifs
          · exact mul_nonneg (by unfold singleLabel; split_ifs <;> norm_num) (by positivity)
          · exact le_rfl)
        hmem)
      simp [hm1_odd, singleLabel, hlbl_m1, weightQ]
    exact hanti.trans hsingle
  have hm_ge_r0 : 3 ^ r0 ≤ m := by omega
  have hnest := parentBoxFor_nest lbl mvFieldLabels (odd_pow3 r0) hm_odd hm_ge_r0
  have hS_hi : partialQFor lbl mvFieldLabels (m - 1) + tailQ m ≤ tailQ (3 ^ r0) := by
    have h2 := hnest.2
    dsimp only at h2
    rwa [hzero, zero_add] at h2
  have htail_le : tailQ (3 ^ r0) ≤ 2 / 3 := by
    have ha : tailQ (3 ^ r0) ≤ tailQ 3 := by
      unfold tailQ; exact mul_le_mul_of_nonneg_left (weightQ_anti (by decide) h3r0_ge3) (by norm_num)
    have ht3 : tailQ 3 = 1 / 36 := by norm_num [tailQ, weightQ]
    linarith
  have hratio : partialQFor lbl mvFieldLabels (m - 1) + tailQ m ≤
      (11 / 10 : ℚ) * partialQFor lbl mvFieldLabels (m - 1) := by
    have hm_ge_p4 : (3 ^ r0 + 2 * lbl) + 4 ≤ m := by omega
    have hw_anti : weightQ m ≤ weightQ ((3 ^ r0 + 2 * lbl) + 4) :=
      weightQ_anti (by omega) hm_ge_p4
    have hw_two := weightQ_two_step (m := 3 ^ r0 + 2 * lbl) (by omega)
    have hw_pos : 0 < weightQ (3 ^ r0 + 2 * lbl) := weightQ_pos (by omega)
    have htail_small : tailQ m ≤ (1 / 72 : ℚ) * weightQ (3 ^ r0 + 2 * lbl) := by
      unfold tailQ; linarith
    linarith
  exact ⟨hS_ge, hS_hi, hS_hi.trans htail_le, hratio⟩

private lemma pow3_pos_mv (r0 : ℕ) : 0 < 3 ^ r0 :=
  Nat.pow_pos (by decide)

private lemma room_of_le24 {l r0 : ℕ} (hr0 : 1 ≤ r0) (hl : 2 * l + 6 ≤ 24) :
    2 * l + 6 ≤ 8 * 3 ^ r0 := by
  have h3 : 3 ≤ 3 ^ r0 :=
    le_trans (by decide : 3 ≤ 3 ^ 1) (Nat.pow_le_pow_right (by decide) hr0)
  omega

/-- Symbolic positive-term bounds on `W_1`'s disclosed boxes for every odd `m ≥ 3 ^ 729`. -/
theorem mv_box1_bounds {m : ℕ} (hm_odd : m % 2 = 1) (hm729 : 3 ^ 729 ≤ m) :
    weightQ (3 ^ 216 + 2) ≤ partialQFor 1 mvFieldLabels (m - 1) ∧
    partialQFor 1 mvFieldLabels (m - 1) + tailQ m ≤ tailQ (3 ^ 216) ∧
    partialQFor 1 mvFieldLabels (m - 1) + tailQ m ≤ 2 / 3 ∧
    partialQFor 1 mvFieldLabels (m - 1) + tailQ m ≤
      (11 / 10 : ℚ) * partialQFor 1 mvFieldLabels (m - 1) := by
  have hw216 : width 216 = 2 := by
    have hge : 2 ≤ width 216 := width_ge_two (r := 216) le_rfl
    have hnr : Nat.nthRoot 3 216 < 7 := by
      by_contra hge7
      have : 7 ^ 3 ≤ 216 := (Nat.le_nthRoot_iff (by decide : 3 ≠ 0)).mp (not_lt.mp hge7)
      omega
    unfold width K at hge ⊢
    omega
  have hc216 : 0 < count 216 :=
    lt_of_lt_of_le (by decide : 0 < 216) (r_le_count (r := 216) le_rfl)
  have hroom : 2 * 1 + 6 ≤ 8 * 3 ^ 216 := room_of_le24 (by decide) (by decide)
  have hzero : partialQFor 1 mvFieldLabels (3 ^ 216 - 1) = 0 :=
    partialQFor_zero_of_lt 1 (N := 3 ^ 216) (pow3_pos_mv 216)
      (fun k hk => by rw [mvFieldLabels_eq_zero_of_lt_pow216 hk]; decide)
  exact mv_born_label_bounds_aux (lbl := 1) (r0 := 216) (r1 := 729)
    (by decide) (by decide) hw216 hroom hc216 hzero hm_odd hm729

/-- Symbolic positive-term bounds on `W_2`'s disclosed boxes for every odd `m ≥ 3 ^ 1728`. -/
theorem mv_box2_bounds {m : ℕ} (hm_odd : m % 2 = 1) (hm1728 : 3 ^ 1728 ≤ m) :
    weightQ (3 ^ 729 + 4) ≤ partialQFor 2 mvFieldLabels (m - 1) ∧
    partialQFor 2 mvFieldLabels (m - 1) + tailQ m ≤ tailQ (3 ^ 729) ∧
    partialQFor 2 mvFieldLabels (m - 1) + tailQ m ≤ 2 / 3 ∧
    partialQFor 2 mvFieldLabels (m - 1) + tailQ m ≤
      (11 / 10 : ℚ) * partialQFor 2 mvFieldLabels (m - 1) := by
  have hw729 : width 729 = 3 := by
    have hge : 3 ≤ width 729 := width_ge_three (r := 729) le_rfl
    have hnr : Nat.nthRoot 3 729 < 10 := by
      by_contra hge10
      have : 10 ^ 3 ≤ 729 := (Nat.le_nthRoot_iff (by decide : 3 ≠ 0)).mp (not_lt.mp hge10)
      omega
    unfold width K at hge ⊢
    omega
  have hc729 : 0 < count 729 :=
    lt_of_lt_of_le (by decide : 0 < 729) (r_le_count (r := 729) (by decide))
  have hroom : 2 * 2 + 6 ≤ 8 * 3 ^ 729 := room_of_le24 (by decide) (by decide)
  have hzero : partialQFor 2 mvFieldLabels (3 ^ 729 - 1) = 0 :=
    partialQFor_zero_of_lt 2 (N := 3 ^ 729) (pow3_pos_mv 729)
      (fun _ hk => mvFieldLabels_lt_two_of_lt_pow729 hk)
  exact mv_born_label_bounds_aux (lbl := 2) (r0 := 729) (r1 := 1728)
    (by decide) (by decide) hw729 hroom hc729 hzero hm_odd hm1728

/-- Symbolic dominance `tailQ (3 ^ 729) ≤ weightQ (3 ^ 216 + 2)` proved WITHOUT reducing
ground powers `3 ^ 216` or `3 ^ 729`. -/
theorem tailQ_pow729_le_weightQ_pow216 :
    tailQ (3 ^ 729) ≤ weightQ (3 ^ 216 + 2) := by
  have h_aux : ∀ {r0 r1 : ℕ}, 1 ≤ r0 → r0 + 2 ≤ r1 →
      tailQ (3 ^ r1) ≤ weightQ (3 ^ r0 + 2) := by
    intro r0 r1 hr0 hr1
    have h3 : 3 ≤ 3 ^ r0 :=
      le_trans (by decide : 3 ≤ 3 ^ 1) (Nat.pow_le_pow_right (by decide) hr0)
    have h9 : 3 ^ r0 * 9 ≤ 3 ^ r1 := by
      have h1 : 3 ^ (r0 + 2) ≤ 3 ^ r1 := Nat.pow_le_pow_right (by decide) hr1
      rw [pow_add] at h1
      simpa using h1
    have hanti : weightQ (3 ^ r1) ≤ weightQ ((3 ^ r0 + 2) + 2) :=
      weightQ_anti (by omega) (by omega)
    have hstep := weightQ_step (m := 3 ^ r0 + 2) (by omega)
    have hpos := weightQ_pos (m := 3 ^ r0 + 2) (by omega)
    unfold tailQ
    linarith
  exact h_aux (by decide) (by decide)

/-! ### Prefix causality, forced-choice budget, and arity-parametric offer firing -/

theorem mvOverride_congr (r : ℕ) (past : ℕ → ℕ) (j : ℕ) {x y : Path (P r)}
    (hxy : ∀ i < j, x i = y i) :
    mvOverride r past j x = mvOverride r past j y := by
  have hS (lbl : ℕ) :
      partialQFor lbl (view r past x) (first r j - 1) =
      partialQFor lbl (view r past y) (first r j - 1) := by
    unfold partialQFor
    refine sum_congr rfl fun m hm => ?_
    have hlt : m < first r j := by
      have h1 := mem_range.mp hm
      have hpos : 0 < first r j := by
        unfold first
        have h3 : 0 < 3 ^ r := Nat.pow_pos (by decide)
        omega
      omega
    rw [view_congr_lt past hxy hlt]
  unfold mvOverride
  simp_rw [hS]

theorem mv_forcedCount_le (r : ℕ) : mvForcedCount mvOverride r ≤ r := by
  unfold mvForcedCount
  split_ifs with hw
  · exact Nat.zero_le r
  · let R : Finset ℕ := (range r).image (rankOf r)
    have hR : ∀ j x, j ∉ R → mvOverride r (mvState r) j x = none := by
      intro j x hnot
      unfold mvOverride
      cases hs : slotOf r j with
      | none => rfl
      | some t =>
        exfalso
        apply hnot
        obtain ⟨_, ht, rfl⟩ := slotOf_some_iff.mp hs
        exact mem_image.mpr ⟨t, mem_range.mpr ht, rfl⟩
    refine (forcedSteps_le_card (count r) univ (mvFieldScore r (mvState r))
      (mvOverride r (mvState r)) R hR le_rfl (fun _ => 1)).trans ?_
    exact card_image_le.trans (by simp)

theorem mv_budgetSmall : MvFieldBudgetSmall mvOverride :=
  mvBudgetSmall_of_eventually_le_r mvOverride (Eventually.of_forall mv_forcedCount_le)

theorem mvPartialQFor_view_eq (lbl : ℕ) {r u : ℕ} (hu : u < 3 ^ (r + 1)) :
    partialQFor lbl (view r (mvState r) (mvFieldPath r)) u =
    partialQFor lbl mvFieldLabels u := by
  unfold partialQFor
  refine sum_congr rfl fun m hm => ?_
  have hlt : m < 3 ^ (r + 1) := lt_of_le_of_lt (Nat.le_of_lt_succ (mem_range.mp hm)) hu
  have hEq : mvFieldLabels m = view r (mvState r) (mvFieldPath r) m := by
    rw [mvFieldStable hlt]
    rfl
  rw [hEq]

/-- **Arity-Parametric Multivariate Offer Firing Theorem on `mvFieldLabels`.**
At any reserved offer `(r, t)` (`216 ≤ r`, `t < r`), let `pq = decodeSparseExpr (trailingZeros (t + 1))`
and `m = offerSlot r t`. Whenever the dynamically computed spare label
`freshSpare (activeVars pq.1 pq.2)` satisfies `< width r` and `mvCertify` returns
`some (axisNat, c, C)`, `mvOverride` fires and `mvFieldW` satisfies
`|evalSparseRatR pq.1 pq.2 mvFieldW - a / q_den| > c * weightQ m / 4`
for all `1 ≤ q_den ≤ fieldCap C m`. -/
theorem mv_offer_margin {r t : ℕ} (hr216 : 216 ≤ r) (ht : t < r)
    {axisNat : ℕ} {c C : ℚ}
    (hsp : freshSpare (activeVars (decodeSparseExpr (trailingZeros (t + 1))).1
                                  (decodeSparseExpr (trailingZeros (t + 1))).2) < width r)
    (hcert : let pq := decodeSparseExpr (trailingZeros (t + 1))
             let m := offerSlot r t
             mvCertify pq.1 pq.2
               (fun lbl => (partialQFor lbl mvFieldLabels (m - 1),
                            partialQFor lbl mvFieldLabels (m - 1) + tailQ m)) =
               some (axisNat, c, C))
    (a : ℤ) {q_den : ℕ} (hq1 : 1 ≤ q_den) (hqQ : q_den ≤ fieldCap C (offerSlot r t)) :
    let pq := decodeSparseExpr (trailingZeros (t + 1))
    (guardMargin c (offerSlot r t) : ℝ) <
      |evalSparseRatR pq.1 pq.2 mvFieldW - (a : ℝ) / (q_den : ℝ)| := by
  dsimp only at hcert ⊢
  let pq := decodeSparseExpr (trailingZeros (t + 1))
  let vars := activeVars pq.1 pq.2
  let spareNat := freshSpare vars
  let j := rankOf r t
  let m := offerSlot r t
  let S : ℕ → ℚ := fun lbl => partialQFor lbl mvFieldLabels (m - 1)
  have hw2 : 2 ≤ width r := lt_of_le_of_lt (one_le_freshSpare vars) hsp
  have hwne1 : width r ≠ 1 := by omega
  have hjlt : j < count r := rankOf_lt_count hr216 ht
  have hm_odd : m % 2 = 1 := offerSlot_odd r t
  have hm_pos : 0 < m := by omega
  have hm_lt : m < 3 ^ (r + 1) := by
    unfold m offerSlot first
    have hB2 : width r * count r ≤ 3 ^ r := by
      unfold count; rw [Nat.mul_comm]; exact Nat.div_mul_le_self (3 ^ r) (width r)
    rw [pow_succ]
    have := wpos r
    nlinarith
  have hvars_lt : ∀ v ∈ vars, v < width r := fun v hv => (lt_freshSpare hv).trans hsp
  have hboxes_val : ∀ v ∈ vars, (S v, S v + tailQ m).1 ≤ (S v, S v + tailQ m).2 :=
    fun _ _ => le_add_of_nonneg_right (tailQ_pos hm_pos).le
  have hax_mem : axisNat ∈ vars := (mvCertify_spec pq.1 pq.2 hboxes_val hcert).1
  have hax_lt : axisNat < width r := hvars_lt axisNat hax_mem
  let axis : Fin (width r) := ⟨axisNat, hax_lt⟩
  let spare : Fin (width r) := ⟨spareNat, hsp⟩
  have hS_view (lbl : ℕ) :
      partialQFor lbl (view r (mvState r) (mvFieldPath r)) (m - 1) = S lbl :=
    mvPartialQFor_view_eq lbl (by omega)
  let dec := mvGuardDecision pq.1 pq.2 S m hw2 axis spare c C
  let perm : P r := if dec then mvCand1 hw2 axis spare else mvCand0 hw2 axis spare
  have hov : mvOverride r (mvState r) j (mvFieldPath r) = some perm := by
    unfold mvOverride
    rw [slotOf_rankOf hr216 ht]
    dsimp only
    rw [dite_eq_left hsp]
    change (match mvCertify pq.1 pq.2
        (fun lbl => (partialQFor lbl (view r (mvState r) (mvFieldPath r)) (m - 1),
                     partialQFor lbl (view r (mvState r) (mvFieldPath r)) (m - 1) + tailQ m)) with
      | none => none
      | some (axN, c', C') =>
        if hax' : axN < width r then
          some (if mvGuardDecision pq.1 pq.2
              (fun lbl => partialQFor lbl (view r (mvState r) (mvFieldPath r)) (m - 1))
              m hw2 ⟨axN, hax'⟩ spare c' C'
            then mvCand1 hw2 ⟨axN, hax'⟩ spare else mvCand0 hw2 ⟨axN, hax'⟩ spare)
        else none) = some perm
    simp_rw [hS_view]
    rw [hcert]
    dsimp only
    rw [dite_eq_left hax_lt]
  have hpath_eq : mvFieldPath r =
      descendWith (count r) univ (mvFieldScore r (mvState r))
        (mvOverride r (mvState r)) (count r) (fun _ => 1) := by
    simp [mvFieldPath, mvPerturbedPath, mvPerturbedChoose, mvState, hwne1]
  have hchosen : mvFieldPath r j = perm := by
    rw [hpath_eq] at hov ⊢
    exact descendWith_forced_eq (count r) univ (mvFieldScore r (mvState r))
      (mvOverride r (mvState r))
      (fun j' x y hxy => mvOverride_congr r (mvState r) j' hxy)
      le_rfl (fun _ => 1) (by omega) hjlt hov
  have hblock_end_lt : m + 2 * width r - 1 < 3 ^ (r + 1) := by
    unfold m offerSlot first
    have hB2 : width r * count r ≤ 3 ^ r := by
      unfold count; rw [Nat.mul_comm]; exact Nat.div_mul_le_self (3 ^ r) (width r)
    have hmul : width r * (rankOf r t + 1) ≤ width r * count r :=
      Nat.mul_le_mul_left _ hjlt
    rw [pow_succ]
    have hsum : 3 ^ r + 2 * (width r * rankOf r t) + 2 * width r ≤ 3 ^ r * 3 := by nlinarith
    have hpos : 0 < width r := wpos r
    omega
  have hlabel_at (u : ℕ) (hu : u < width r) :
      mvFieldLabels (m + 2 * u) = (perm.symm ⟨u, hu⟩).val := by
    have hpl : m + 2 * u = place r j u := rfl
    have hlt : place r j u < 3 ^ (r + 1) := by rw [← hpl]; omega
    rw [hpl, mvFieldStable hlt]
    change view r (mvState r) (mvFieldPath r) (place r j u) = _
    rw [view_place r (mvState r) (mvFieldPath r) hjlt ⟨u, hu⟩, hchosen]
  have hadv_lbl (lbl : ℕ) (hlbl : lbl < width r) :
      partialQFor lbl mvFieldLabels (m + 2 * width r - 1) =
        blockChildSums S m perm lbl := by
    let t0 : Fin (width r) := perm ⟨lbl, hlbl⟩
    have hadv := partialQFor_block_advance lbl mvFieldLabels
      (m := m) (w := width r) (t0 := t0.val) hm_odd t0.isLt
      (by
        rw [hlabel_at t0.val t0.isLt]
        have : perm.symm t0 = ⟨lbl, hlbl⟩ := perm.symm_apply_apply ⟨lbl, hlbl⟩
        exact congrArg Fin.val this)
      (fun u hu hne => by
        rw [hlabel_at u hu]
        intro heq
        have hfin : perm.symm ⟨u, hu⟩ = ⟨lbl, hlbl⟩ := Fin.ext heq
        have happ : ⟨u, hu⟩ = t0 := by
          dsimp [t0]; rw [← hfin, perm.apply_symm_apply]
        exact hne (congrArg Fin.val happ))
    rw [hadv]
    simp only [blockChildSums, dite_eq_left hlbl, S, t0]
  have hmo_end : (m + 2 * width r) % 2 = 1 := by omega
  have hsim0 := mv_simplex_enclosure vars.toFinset mvFieldLabels hmo_end
  have hW_simplex :
      inMvSimplex vars.toFinset mvFieldW (blockChildSums S m perm)
        (tailQ (m + 2 * width r)) := by
    unfold inMvSimplex at hsim0 ⊢
    change (∀ v ∈ vars.toFinset, (partialQFor v mvFieldLabels (m + 2 * width r - 1) : ℝ) ≤ mvFieldW v) ∧
      ∑ v ∈ vars.toFinset, (mvFieldW v - (partialQFor v mvFieldLabels (m + 2 * width r - 1) : ℝ)) ≤
        (tailQ (m + 2 * width r) : ℝ) at hsim0
    refine ⟨fun v hv => ?_, ?_⟩
    · rw [← hadv_lbl v (hvars_lt v (List.mem_toFinset.mp hv))]
      exact hsim0.1 v hv
    · have hsum_eq : ∑ v ∈ vars.toFinset, (mvFieldW v - (blockChildSums S m perm v : ℝ)) =
          ∑ v ∈ vars.toFinset,
            (mvFieldW v - (partialQFor v mvFieldLabels (m + 2 * width r - 1) : ℝ)) := by
        refine sum_congr rfl fun v hv => ?_
        rw [hadv_lbl v (hvars_lt v (List.mem_toFinset.mp hv))]
      rw [hsum_eq]
      exact hsim0.2
  have hspare_out : spare.val ∉ vars := freshSpare_not_mem vars
  exact mv_guard_step_margin pq.1 pq.2 S hm_pos hw2 hvars_lt axis spare hspare_out
    hcert hW_simplex a hq1 hqQ

end NormalityChecker.Phase92Field
