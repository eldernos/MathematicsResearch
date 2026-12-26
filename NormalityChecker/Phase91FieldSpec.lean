module

public import NormalityChecker.Phase91FieldBudget
public import NormalityChecker.Phase90GuardSpec

/-!
# Phase 91 Field Spec: Frozen Computable Multivariate Guarded Selector (`fieldLabels`)

Freezes the single concrete computable multivariate selector `fieldLabels` combining
the bivariate rational-pair score tree (`fieldScore`, `descendWith`) with the exact
two-generator + inactive-spare-label rational guard (`fieldOverride`, `bivCertify`,
`findThreat`, `fieldGuardDecision`):

- Shells `r < 216` (`width r = 1`): identity permutation `1` (all odd slots get label `0`).
- Shells `216 ≤ r < 729` (`width r = 2`): active labels `{0, 1}` are permuted by greedy
  `pick` on `fieldScore`; `fieldOverride` declines (`none`) because no third inactive
  spare label `2` exists yet (`width r < 3`).
- Shells `r ≥ 729` (`width r ≥ 3`): `descendWith` on `fieldScore r past` using
  `fieldOverride r past`:
  - At unreserved blocks (`slotOf r j = none`), ordinary greedy `pick` with
    lexicographic inverse-permutation tie-breaking (`Phase86Det.order`).
  - At reserved blocks (`slotOf r j = some t`, `0 ≤ t < r`, `j = rankOf r t`),
    evaluate `bivCertify p q [S0, S0 + tailQ m] [S1, S1 + tailQ m]` for
    `(p, q) = decodeBivExpr (trailingZeros (t + 1))`.
  - If certification fails (`none`: pole, critical curve, `2c < C`, constant ratio,
    zero denominator, or interval overestimation), fall back to greedy `pick`.
  - If certification succeeds (`some (axis, c, C)`), force `fieldCand1 axis hw` or
    `fieldCand0 axis hw` via `fieldGuardDecision`, swapping active `axis ∈ {0, 1}` with
    inactive spare label `2` while holding the other active label fixed at slot offset `2`.
-/

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase91Field
open Phase85Deterministic Phase84ConcreteMean Phase85Patterns Phase86Det Phase89Joint
open Phase90Guard
open Function
attribute [local instance] order

/-- Exact computable per-block multivariate guard override in shell `r`, reading ONLY
the disclosed past `past` from shells `< r` and disclosed blocks `< j` of `x`.
Requires `3 ≤ width r` so active labels `0, 1` and inactive spare label `2` all exist. -/
def fieldOverride (r : ℕ) (past : ℕ → ℕ) (j : ℕ) (x : Path (P r)) : Option (P r) :=
  if hw : 3 ≤ width r then
    match slotOf r j with
    | none => none
    | some t =>
      let pq := decodeBivExpr (trailingZeros (t + 1))
      let m := first r j
      let S0 := partialQFor 0 (view r past x) (m - 1)
      let S1 := partialQFor 1 (view r past x) (m - 1)
      match bivCertify pq.1 pq.2 (S0, S0 + tailQ m) (S1, S1 + tailQ m) with
      | none => none
      | some (axis, c, C) =>
        some (if fieldGuardDecision pq.1 pq.2 S0 S1 m (width r) axis c C
              then fieldCand1 axis hw else fieldCand0 axis hw)
  else none

/-- Shell selection path for the frozen Phase 91 multivariate selector. -/
def fieldChoose (r : ℕ) (past : ℕ → ℕ) : Path (P r) :=
  fieldPerturbedChoose fieldOverride r past

/-- Shell-by-shell disclosed state for the frozen Phase 91 multivariate selector. -/
def fieldState : ℕ → ℕ → ℕ := fieldPerturbedState fieldOverride

/-- The ONE concrete computable multivariate guarded label stream for Phase 91 Package E. -/
def fieldLabels (m : ℕ) : ℕ := fieldPerturbedLabels fieldOverride m

/-- Selected permutation path in shell `r`. -/
def fieldPath (r : ℕ) : Path (P r) := fieldPerturbedPath fieldOverride r

/-- Real series value `W_i = ∑_{m odd, fieldLabels m = i} 2 / (m * 3^m)` for ANY class `i : ℕ`
on the single stream `fieldLabels` (in particular active `W_0, W_1` and inactive `W_2, ...`). -/
noncomputable def fieldW (lbl : ℕ) : ℝ := fieldPerturbedW fieldOverride lbl

/-- Computable rational partial-sum approximation to `fieldW lbl` through slot `u`. -/
def fieldApproximate (lbl u : ℕ) : ℚ := partialQFor lbl fieldLabels u

theorem fieldStable {r m : ℕ} (hm : m < 3 ^ r) :
    fieldLabels m = fieldState r m :=
  fieldPerturbedStable fieldOverride hm

theorem fieldW_series (lbl : ℕ) :
    fieldW lbl = ∑' m : ℕ, if m % 2 = 1 ∧ fieldLabels m = lbl then
      2 / ((m : ℝ) * 3 ^ m) else 0 := by
  change value fieldLabels (singleLabel lbl) = _
  unfold value
  apply tsum_congr
  intro m
  by_cases h : fieldLabels m = lbl <;> simp [oddTerm, singleLabel, h, aval]

theorem fieldApproximate_error (lbl u : ℕ) :
    |fieldW lbl - (fieldApproximate lbl u : ℝ)| ≤ 1 / (((u : ℝ) + 1) * 3 ^ u) := by
  have h : (fieldApproximate lbl u : ℝ) = through fieldLabels (singleLabel lbl) u :=
    partialQFor_cast lbl fieldLabels u
  rw [h]
  change |value fieldLabels (singleLabel lbl) - through fieldLabels (singleLabel lbl) u| ≤ _
  simpa only [Nat.cast_one] using value_tail fieldLabels (singleLabel_bounded lbl) u

/-! ### Every class `lbl : ℕ` occurs infinitely often and has `0 < fieldW lbl` -/

/-- Every class `lbl : ℕ` (including active generators `0, 1`, inactive guard label `2`,
and all higher classes `3, 4, ...`) occurs infinitely often at odd slots of `fieldLabels`. -/
theorem field_infinite_label (lbl : ℕ) :
    Set.Infinite {m | m % 2 = 1 ∧ fieldLabels m = lbl} := by
  intro h
  obtain ⟨M, hM⟩ := h.bddAbove
  obtain ⟨r, hr, hi, hm⟩ := ((K_tendsto.eventually_ge_atTop 20).and
    ((wlim.eventually_ge_atTop (lbl + 1)).and (eventually_ge_atTop M))).exists
  let x := fieldPath r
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
  have he : fieldLabels (place r 0 t.val) = lbl := by
    rw [fieldStable hl, fieldState, fieldPerturbedState, view_place _ _ _ hj]
    change ((x 0).symm (x 0 ⟨lbl, hi⟩)).val = lbl
    simp
  have ho : place r 0 t.val % 2 = 1 := by
    have := odd_pow3 r
    unfold place first
    omega
  have hle : place r 0 t.val ≤ M := hM ⟨ho, he⟩
  unfold place first at hle
  omega

theorem fieldW_pos (lbl : ℕ) : 0 < fieldW lbl := by
  obtain ⟨m, hm⟩ := (field_infinite_label lbl).nonempty
  obtain ⟨ho, hlbl⟩ := hm
  have hm_pos : 0 < m := by omega
  have hterm_pos : 0 < oddTerm fieldLabels (singleLabel lbl) m := by
    simp only [oddTerm, ho, ↓reduceIte, singleLabel, hlbl, Int.cast_one, one_mul, aval]
    positivity
  exact lt_of_lt_of_le hterm_pos
    ((summable_oddTerm fieldLabels (singleLabel_bounded lbl)).le_tsum m
      fun k _ => oddTerm_singleLabel_nonneg lbl fieldLabels k)

/-! ### Explicit positive-term enclosures for `W_0` and `W_1` -/

theorem fieldLabels_one : fieldLabels 1 = 0 :=
  fieldPerturbedLabels_one fieldOverride

theorem fieldState_eq_zero_of_le_216 {r : ℕ} (hr : r ≤ 216) (m : ℕ) :
    fieldState r m = 0 := by
  induction r generalizing m with
  | zero => rfl
  | succ r ih =>
    have hr_lt : r < 216 := by omega
    have hnr : Nat.nthRoot 3 r < 6 := by
      by_contra hge
      have h6 : 6 ≤ Nat.nthRoot 3 r := not_lt.mp hge
      have : 6 ^ 3 ≤ r := (Nat.le_nthRoot_iff (by decide : 3 ≠ 0)).mp h6
      omega
    have hw1 : width r = 1 := by
      unfold width K
      omega
    have hv := view_lt r (fieldState r) (fieldChoose r (fieldState r))
      (fun k => by rw [ih (by omega) k, hw1]; decide) m
    rw [hw1] at hv
    change fieldState (r + 1) m = 0
    change view r (fieldState r) (fieldChoose r (fieldState r)) m = 0
    omega

theorem fieldLabels_eq_zero_of_lt_pow216 {m : ℕ} (hm : m < 3 ^ 216) :
    fieldLabels m = 0 := by
  rw [fieldStable hm]
  exact fieldState_eq_zero_of_le_216 le_rfl m

/-- Explicit enclosure `[2/3, 25/36]` on `partialQFor 0 fieldLabels (m - 1)` and its parent
box at EVERY odd slot `m ≥ 3`. -/
theorem field_box0_bounds {m : ℕ} (hm_odd : m % 2 = 1) (hm3 : 3 ≤ m) :
    (2 / 3 : ℚ) ≤ partialQFor 0 fieldLabels (m - 1) ∧
    partialQFor 0 fieldLabels (m - 1) + tailQ m ≤ 25 / 36 := by
  have h2 : partialQFor 0 fieldLabels 2 = 2 / 3 := by
    have hl1 : fieldLabels 1 = 0 := fieldLabels_one
    norm_num [partialQFor, sum_range_succ, singleLabel, hl1]
  have ht3 : tailQ 3 = 1 / 36 := by norm_num [tailQ, weightQ]
  have hnest := parentBoxFor_nest 0 fieldLabels (m₁ := 3) (m₂ := m) (by decide) hm_odd hm3
  unfold boxSub at hnest
  dsimp only at hnest
  rw [show 3 - 1 = 2 by decide, h2, ht3] at hnest
  exact ⟨hnest.1, by linarith [hnest.2]⟩

theorem fieldW0_bounds : (2 / 3 : ℝ) ≤ fieldW 0 ∧ fieldW 0 ≤ 25 / 36 := by
  have hmem : (partialQFor 0 fieldLabels 2 : ℝ) ≤ fieldW 0 ∧
      fieldW 0 ≤ ((partialQFor 0 fieldLabels 2 + tailQ 3 : ℚ) : ℝ) :=
    tail_enclosure_for 0 fieldLabels (m := 3) (by decide)
  obtain ⟨hlo, hhi⟩ := field_box0_bounds (m := 3) (by decide) le_rfl
  rw [show 3 - 1 = 2 by decide] at hlo hhi
  have h1 : (2 / 3 : ℝ) ≤ (partialQFor 0 fieldLabels 2 : ℝ) := by
    simpa using (Rat.cast_le (K := ℝ)).mpr hlo
  have h2 : ((partialQFor 0 fieldLabels 2 + tailQ 3 : ℚ) : ℝ) ≤ 25 / 36 := by
    simpa using (Rat.cast_le (K := ℝ)).mpr hhi
  exact ⟨h1.trans hmem.1, hmem.2.trans h2⟩

private theorem exists_label_one_in_first_block {r : ℕ} (hw : 2 ≤ width r) (hc : 0 < count r) :
    ∃ m1 : ℕ, 3 ^ r ≤ m1 ∧ m1 < 3 ^ r + 2 * width r ∧ m1 % 2 = 1 ∧ fieldLabels m1 = 1 := by
  let t1 : Fin (width r) := (fieldPath r 0) ⟨1, by omega⟩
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
  · rw [fieldStable hl, fieldState, fieldPerturbedState, view_place r _ _ hc t1]
    change ((fieldPath r 0).symm ((fieldPath r 0) ⟨1, by omega⟩)).val = 1
    simp

private theorem partialQFor1_zero_of_lt {N : ℕ} (hN : 0 < N)
    (hlbl : ∀ k < N, fieldLabels k = 0) :
    partialQFor 1 fieldLabels (N - 1) = 0 := by
  unfold partialQFor
  refine sum_eq_zero fun k hk => ?_
  have hk_lt : k < N := by
    have := mem_range.mp hk
    omega
  rw [hlbl k hk_lt]
  simp [singleLabel]

private theorem field_box1_bounds_aux {r0 r1 m : ℕ}
    (hr0_pos : 1 ≤ r0) (hr1_ge : r0 + 2 ≤ r1)
    (hw_eq : width r0 = 2) (hc : 0 < count r0)
    (hzero : partialQFor 1 fieldLabels (3 ^ r0 - 1) = 0)
    (hm_odd : m % 2 = 1) (hm_ge : 3 ^ r1 ≤ m) :
    weightQ (3 ^ r0 + 2) ≤ partialQFor 1 fieldLabels (m - 1) ∧
    partialQFor 1 fieldLabels (m - 1) + tailQ m ≤ tailQ (3 ^ r0) ∧
    partialQFor 1 fieldLabels (m - 1) + tailQ m ≤ 2 / 3 ∧
    partialQFor 1 fieldLabels (m - 1) + tailQ m ≤
      (11 / 10 : ℚ) * partialQFor 1 fieldLabels (m - 1) := by
  have hw2 : 2 ≤ width r0 := by omega
  obtain ⟨m1, hm1_ge, hm1_lt, hm1_odd, hlbl_m1⟩ := exists_label_one_in_first_block hw2 hc
  rw [hw_eq] at hm1_lt
  have h3_odd : (3 ^ r0) % 2 = 1 := odd_pow3 r0
  have hm1_le : m1 ≤ 3 ^ r0 + 2 := by omega
  have h3r0_ge3 : 3 ≤ 3 ^ r0 :=
    le_trans (by decide : 3 ≤ 3 ^ 1) (Nat.pow_le_pow_right (by decide) hr0_pos)
  have hm1_pos : 0 < m1 := by omega
  have h9_mul : 3 ^ r0 * 9 ≤ 3 ^ r1 := by
    have h1 : 3 ^ (r0 + 2) ≤ 3 ^ r1 := Nat.pow_le_pow_right (by decide) hr1_ge
    rw [pow_add] at h1
    simpa using h1
  have hm1_add1 : m1 + 1 ≤ m := by linarith
  have hm1_lt_m : m1 ≤ m - 1 := by omega
  have hS1_ge : weightQ (3 ^ r0 + 2) ≤ partialQFor 1 fieldLabels (m - 1) := by
    have hanti : weightQ (3 ^ r0 + 2) ≤ weightQ m1 := weightQ_anti hm1_pos hm1_le
    have hsingle : weightQ m1 ≤ partialQFor 1 fieldLabels (m - 1) := by
      unfold partialQFor
      have hmem : m1 ∈ range (m - 1 + 1) := mem_range.mpr (by omega)
      refine le_trans ?_ (single_le_sum (f := fun k => if k % 2 = 1 then
          (singleLabel 1 (fieldLabels k) : ℚ) * (2 / ((k : ℚ) * 3 ^ k)) else 0)
        (fun k _ => by
          split_ifs
          · exact mul_nonneg (by unfold singleLabel; split_ifs <;> norm_num) (by positivity)
          · exact le_rfl)
        hmem)
      simp [hm1_odd, singleLabel, hlbl_m1, weightQ]
    exact hanti.trans hsingle
  have hm_ge_r0 : 3 ^ r0 ≤ m := by linarith
  have hnest := parentBoxFor_nest 1 fieldLabels (odd_pow3 r0) hm_odd hm_ge_r0
  have hS1_hi : partialQFor 1 fieldLabels (m - 1) + tailQ m ≤ tailQ (3 ^ r0) := by
    have h2 := hnest.2
    dsimp only at h2
    rwa [hzero, zero_add] at h2
  have htail_le : tailQ (3 ^ r0) ≤ 2 / 3 := by
    have ha : tailQ (3 ^ r0) ≤ tailQ 3 := by
      unfold tailQ; exact mul_le_mul_of_nonneg_left (weightQ_anti (by decide) h3r0_ge3) (by norm_num)
    have ht3 : tailQ 3 = 1 / 36 := by norm_num [tailQ, weightQ]
    linarith
  have hratio : partialQFor 1 fieldLabels (m - 1) + tailQ m ≤
      (11 / 10 : ℚ) * partialQFor 1 fieldLabels (m - 1) := by
    have hm_ge_p6 : (3 ^ r0 + 2) + 4 ≤ m := by linarith
    have hw_anti : weightQ m ≤ weightQ ((3 ^ r0 + 2) + 4) :=
      weightQ_anti (Nat.succ_pos _) hm_ge_p6
    have hw_two := weightQ_two_step (m := 3 ^ r0 + 2) (Nat.succ_pos _)
    have hw_pos : 0 < weightQ (3 ^ r0 + 2) := weightQ_pos (Nat.succ_pos _)
    have htail_small : tailQ m ≤ (1 / 72 : ℚ) * weightQ (3 ^ r0 + 2) := by
      unfold tailQ; linarith
    linarith
  exact ⟨hS1_ge, hS1_hi, hS1_hi.trans htail_le, hratio⟩

/-- Explicit positive-term lower and upper bounds on `partialQFor 1 fieldLabels (m - 1)`
at EVERY odd slot `m ≥ 3 ^ 729`: block `0` of shell `216` (`width 216 = 2`) places label `1`
at either `3^216` or `3^216 + 2`, while all slots `< 3^216` carry label `0`. -/
theorem field_box1_bounds {m : ℕ} (hm_odd : m % 2 = 1) (hm729 : 3 ^ 729 ≤ m) :
    weightQ (3 ^ 216 + 2) ≤ partialQFor 1 fieldLabels (m - 1) ∧
    partialQFor 1 fieldLabels (m - 1) + tailQ m ≤ tailQ (3 ^ 216) ∧
    partialQFor 1 fieldLabels (m - 1) + tailQ m ≤ 2 / 3 ∧
    partialQFor 1 fieldLabels (m - 1) + tailQ m ≤
      (11 / 10 : ℚ) * partialQFor 1 fieldLabels (m - 1) := by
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
  have hzero : partialQFor 1 fieldLabels (3 ^ 216 - 1) = 0 :=
    partialQFor1_zero_of_lt (Nat.pow_pos (by decide))
      (fun _ hk => fieldLabels_eq_zero_of_lt_pow216 hk)
  exact field_box1_bounds_aux (by decide) (by decide) hw216 hc216 hzero hm_odd hm729

private theorem fieldW1_bounds_at {m : ℕ} (hm_odd : m % 2 = 1) (hm729 : 3 ^ 729 ≤ m) :
    (weightQ (3 ^ 216 + 2) : ℝ) ≤ fieldW 1 ∧ fieldW 1 ≤ (tailQ (3 ^ 216) : ℝ) := by
  have hmem : (partialQFor 1 fieldLabels (m - 1) : ℝ) ≤ fieldW 1 ∧
      fieldW 1 ≤ ((partialQFor 1 fieldLabels (m - 1) + tailQ m : ℚ) : ℝ) :=
    tail_enclosure_for 1 fieldLabels hm_odd
  obtain ⟨hlo, hhi, _, _⟩ := field_box1_bounds hm_odd hm729
  exact ⟨(Rat.cast_le.mpr hlo).trans hmem.1, hmem.2.trans (Rat.cast_le.mpr hhi)⟩

theorem fieldW1_bounds :
    (weightQ (3 ^ 216 + 2) : ℝ) ≤ fieldW 1 ∧ fieldW 1 ≤ (tailQ (3 ^ 216) : ℝ) :=
  fieldW1_bounds_at (odd_pow3 729) le_rfl

/-! ### Prefix causality, forced-choice budget, and multivariate offer firing -/

theorem fieldOverride_congr (r : ℕ) (past : ℕ → ℕ) (j : ℕ) {x y : Path (P r)}
    (hxy : ∀ i < j, x i = y i) :
    fieldOverride r past j x = fieldOverride r past j y := by
  have hS (lbl : ℕ) : partialQFor lbl (view r past x) (first r j - 1) =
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
  unfold fieldOverride
  simp only [hS 0, hS 1]

/-- In every shell `r`, `fieldOverride` makes at most `r` forced choices. -/
theorem field_forcedCount_le (r : ℕ) : fieldForcedCount fieldOverride r ≤ r := by
  unfold fieldForcedCount
  split_ifs with hw
  · exact Nat.zero_le r
  · let R : Finset ℕ := (range r).image (rankOf r)
    have hR : ∀ j x, j ∉ R → fieldOverride r (fieldState r) j x = none := by
      intro j x hnot
      unfold fieldOverride
      split_ifs with hw3
      · cases hs : slotOf r j with
        | none => rfl
        | some t =>
          exfalso
          apply hnot
          obtain ⟨_, ht, rfl⟩ := slotOf_some_iff.mp hs
          exact mem_image.mpr ⟨t, mem_range.mpr ht, rfl⟩
      · rfl
    refine (forcedSteps_le_card (count r) univ (fieldScore r (fieldState r))
      (fieldOverride r (fieldState r)) R hR le_rfl (fun _ => 1)).trans ?_
    exact card_image_le.trans (by simp)

/-- The frozen multivariate selector unconditionally satisfies `FieldBudgetSmall`. -/
theorem field_budgetSmall : FieldBudgetSmall fieldOverride :=
  fieldBudgetSmall_of_eventually_le_r fieldOverride (Eventually.of_forall field_forcedCount_le)

theorem partialQFor_view_eq (lbl : ℕ) {r u : ℕ} (hu : u < 3 ^ (r + 1)) :
    partialQFor lbl (view r (fieldState r) (fieldPath r)) u =
    partialQFor lbl fieldLabels u := by
  unfold partialQFor
  refine sum_congr rfl fun m hm => ?_
  have hlt : m < 3 ^ (r + 1) := lt_of_le_of_lt (Nat.le_of_lt_succ (mem_range.mp hm)) hu
  have hEq : fieldLabels m = view r (fieldState r) (fieldPath r) m := by
    rw [fieldStable hlt]
    rfl
  rw [hEq]

/-- **Multivariate Offer Firing Theorem.**
At any reserved offer `(r, t)` (`729 ≤ r`, `t < r`) with `m = offerSlot r t` and
`(p, q) = decodeBivExpr (trailingZeros (t + 1))`, if
`bivCertify p q [S0, S0 + tailQ m] [S1, S1 + tailQ m] = some (axis, c, C)`
(where `S_k = partialQFor k fieldLabels (m - 1)`), then `(fieldW 0, fieldW 1)` lies in
the completion simplex of the branch chosen by `fieldGuardDecision`, and satisfies
`|evalBivRatR p q (fieldW 0) (fieldW 1) - a / q_den| > c * weightQ m / 4`
for all `1 ≤ q_den ≤ fieldCap C (offerSlot r t)`. -/
theorem field_offer_margin {r t : ℕ} (hr : 729 ≤ r) (ht : t < r)
    {axis : Fin 2} {c C : ℚ}
    (hcert : let pq := decodeBivExpr (trailingZeros (t + 1))
             let m := offerSlot r t
             let S0 := partialQFor 0 fieldLabels (m - 1)
             let S1 := partialQFor 1 fieldLabels (m - 1)
             bivCertify pq.1 pq.2 (S0, S0 + tailQ m) (S1, S1 + tailQ m) = some (axis, c, C))
    (a : ℤ) {q_den : ℕ} (hq1 : 1 ≤ q_den) (hqQ : q_den ≤ fieldCap C (offerSlot r t)) :
    let pq := decodeBivExpr (trailingZeros (t + 1))
    (guardMargin c (offerSlot r t) : ℝ) <
      |evalBivRatR pq.1 pq.2 (fieldW 0) (fieldW 1) - (a : ℝ) / (q_den : ℝ)| := by
  dsimp only at hcert ⊢
  let pq := decodeBivExpr (trailingZeros (t + 1))
  let j := rankOf r t
  let m := offerSlot r t
  let S0 := partialQFor 0 fieldLabels (m - 1)
  let S1 := partialQFor 1 fieldLabels (m - 1)
  have hr216 : 216 ≤ r := by omega
  have hw3 : 3 ≤ width r := width_ge_three hr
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
  have hS0_view : partialQFor 0 (view r (fieldState r) (fieldPath r)) (m - 1) = S0 :=
    partialQFor_view_eq 0 (by omega)
  have hS1_view : partialQFor 1 (view r (fieldState r) (fieldPath r)) (m - 1) = S1 :=
    partialQFor_view_eq 1 (by omega)
  let dec := fieldGuardDecision pq.1 pq.2 S0 S1 m (width r) axis c C
  let perm : P r := if dec then fieldCand1 axis hw3 else fieldCand0 axis hw3
  have hov : fieldOverride r (fieldState r) j (fieldPath r) = some perm := by
    unfold fieldOverride
    rw [dite_eq_left hw3, slotOf_rankOf hr216 ht]
    dsimp only
    change (match bivCertify pq.1 pq.2
        (partialQFor 0 (view r (fieldState r) (fieldPath r)) (m - 1),
         partialQFor 0 (view r (fieldState r) (fieldPath r)) (m - 1) + tailQ m)
        (partialQFor 1 (view r (fieldState r) (fieldPath r)) (m - 1),
         partialQFor 1 (view r (fieldState r) (fieldPath r)) (m - 1) + tailQ m) with
      | none => none
      | some (ax, c', C') =>
        some (if fieldGuardDecision pq.1 pq.2
            (partialQFor 0 (view r (fieldState r) (fieldPath r)) (m - 1))
            (partialQFor 1 (view r (fieldState r) (fieldPath r)) (m - 1))
            m (width r) ax c' C'
          then fieldCand1 ax hw3 else fieldCand0 ax hw3)) = some perm
    rw [hS0_view, hS1_view, hcert]
  have hpath_eq : fieldPath r =
      descendWith (count r) univ (fieldScore r (fieldState r))
        (fieldOverride r (fieldState r)) (count r) (fun _ => 1) := by
    simp [fieldPath, fieldPerturbedPath, fieldPerturbedChoose, fieldState, hwne1]
  have hchosen : fieldPath r j = perm := by
    rw [hpath_eq] at hov ⊢
    exact descendWith_forced_eq (count r) univ (fieldScore r (fieldState r))
      (fieldOverride r (fieldState r))
      (fun j' x y hxy => fieldOverride_congr r (fieldState r) j' hxy)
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
      fieldLabels (m + 2 * u) = (perm.symm ⟨u, hu⟩).val := by
    have hpl : m + 2 * u = place r j u := rfl
    have hlt : place r j u < 3 ^ (r + 1) := by rw [← hpl]; omega
    rw [hpl, fieldStable hlt]
    change view r (fieldState r) (fieldPath r) (place r j u) = _
    rw [view_place r (fieldState r) (fieldPath r) hjlt ⟨u, hu⟩, hchosen]
  -- Deduce disclosed sums after block `j` for BOTH active generators `0` and `1`
  obtain ⟨c0_00, c0_01, c0_02, c0_10, c0_11, c0_12⟩ := fieldCand0_symm_slots hw3
  obtain ⟨c1_00, c1_01, c1_02, c1_10, c1_11, c1_12⟩ := fieldCand1_symm_slots hw3
  have hmo_end : (m + 2 * width r) % 2 = 1 := by omega
  have hsimplex_end := biv_simplex_enclosure fieldLabels hmo_end
  have hadv_pair :
      let Sk := if dec then childSums1 S0 S1 m axis else childSums0 S0 S1 m axis
      partialQFor 0 fieldLabels (m + 2 * width r - 1) = Sk.1 ∧
      partialQFor 1 fieldLabels (m + 2 * width r - 1) = Sk.2 := by
    dsimp only
    have hax_or : axis = 0 ∨ axis = 1 := by fin_cases axis <;> simp
    by_cases hdec : dec = true
    · rw [ite_eq_left hdec]
      have hperm : perm = fieldCand1 axis hw3 := by simp [perm, hdec]
      rcases hax_or with rfl | rfl
      · dsimp [childSums1]
        refine ⟨?_, ?_⟩
        · simpa [S0] using partialQFor_block_advance 0 fieldLabels (m := m) (w := width r) (t0 := 1)
            hm_odd (by omega) (by rw [hlabel_at 1 (by omega), hperm]; exact c1_01)
            (fun u hu hne => by
              rw [hlabel_at u hu, hperm]
              by_cases hu0 : u = 0
              · subst hu0; rw [c1_00]; decide
              · by_cases hu1 : u = 1
                · exact (hne hu1).elim
                · by_cases hu2 : u = 2
                  · subst hu2; rw [c1_02]; decide
                  · rw [fieldCand1_symm_ge3 0 hw3 (by omega) hu]; omega)
        · simpa [S1] using partialQFor_block_advance 1 fieldLabels (m := m) (w := width r) (t0 := 2)
            hm_odd (by omega) (by rw [hlabel_at 2 (by omega), hperm]; exact c1_02)
            (fun u hu hne => by
              rw [hlabel_at u hu, hperm]
              by_cases hu0 : u = 0
              · subst hu0; rw [c1_00]; decide
              · by_cases hu1 : u = 1
                · subst hu1; rw [c1_01]; decide
                · by_cases hu2 : u = 2
                  · exact (hne hu2).elim
                  · rw [fieldCand1_symm_ge3 0 hw3 (by omega) hu]; omega)
      · dsimp [childSums1]
        refine ⟨?_, ?_⟩
        · simpa [S0] using partialQFor_block_advance 0 fieldLabels (m := m) (w := width r) (t0 := 2)
            hm_odd (by omega) (by rw [hlabel_at 2 (by omega), hperm]; exact c1_12)
            (fun u hu hne => by
              rw [hlabel_at u hu, hperm]
              by_cases hu0 : u = 0
              · subst hu0; rw [c1_10]; decide
              · by_cases hu1 : u = 1
                · subst hu1; rw [c1_11]; decide
                · by_cases hu2 : u = 2
                  · exact (hne hu2).elim
                  · rw [fieldCand1_symm_ge3 1 hw3 (by omega) hu]; omega)
        · simpa [S1] using partialQFor_block_advance 1 fieldLabels (m := m) (w := width r) (t0 := 1)
            hm_odd (by omega) (by rw [hlabel_at 1 (by omega), hperm]; exact c1_11)
            (fun u hu hne => by
              rw [hlabel_at u hu, hperm]
              by_cases hu0 : u = 0
              · subst hu0; rw [c1_10]; decide
              · by_cases hu1 : u = 1
                · exact (hne hu1).elim
                · by_cases hu2 : u = 2
                  · subst hu2; rw [c1_12]; decide
                  · rw [fieldCand1_symm_ge3 1 hw3 (by omega) hu]; omega)
    · rw [ite_eq_right hdec]
      have hperm : perm = fieldCand0 axis hw3 := by simp [perm, hdec]
      rcases hax_or with rfl | rfl
      · dsimp [childSums0]
        refine ⟨?_, ?_⟩
        · simpa [S0] using partialQFor_block_advance 0 fieldLabels (m := m) (w := width r) (t0 := 0)
            hm_odd (by omega) (by rw [hlabel_at 0 (by omega), hperm]; exact c0_00)
            (fun u hu hne => by
              rw [hlabel_at u hu, hperm]
              by_cases hu0 : u = 0
              · exact (hne hu0).elim
              · by_cases hu1 : u = 1
                · subst hu1; rw [c0_01]; decide
                · by_cases hu2 : u = 2
                  · subst hu2; rw [c0_02]; decide
                  · rw [fieldCand0_symm_ge3 0 hw3 (by omega) hu]; omega)
        · simpa [S1] using partialQFor_block_advance 1 fieldLabels (m := m) (w := width r) (t0 := 2)
            hm_odd (by omega) (by rw [hlabel_at 2 (by omega), hperm]; exact c0_02)
            (fun u hu hne => by
              rw [hlabel_at u hu, hperm]
              by_cases hu0 : u = 0
              · subst hu0; rw [c0_00]; decide
              · by_cases hu1 : u = 1
                · subst hu1; rw [c0_01]; decide
                · by_cases hu2 : u = 2
                  · exact (hne hu2).elim
                  · rw [fieldCand0_symm_ge3 0 hw3 (by omega) hu]; omega)
      · dsimp [childSums0]
        refine ⟨?_, ?_⟩
        · simpa [S0] using partialQFor_block_advance 0 fieldLabels (m := m) (w := width r) (t0 := 2)
            hm_odd (by omega) (by rw [hlabel_at 2 (by omega), hperm]; exact c0_12)
            (fun u hu hne => by
              rw [hlabel_at u hu, hperm]
              by_cases hu0 : u = 0
              · subst hu0; rw [c0_10]; decide
              · by_cases hu1 : u = 1
                · subst hu1; rw [c0_11]; decide
                · by_cases hu2 : u = 2
                  · exact (hne hu2).elim
                  · rw [fieldCand0_symm_ge3 1 hw3 (by omega) hu]; omega)
        · simpa [S1] using partialQFor_block_advance 1 fieldLabels (m := m) (w := width r) (t0 := 0)
            hm_odd (by omega) (by rw [hlabel_at 0 (by omega), hperm]; exact c0_10)
            (fun u hu hne => by
              rw [hlabel_at u hu, hperm]
              by_cases hu0 : u = 0
              · exact (hne hu0).elim
              · by_cases hu1 : u = 1
                · subst hu1; rw [c0_11]; decide
                · by_cases hu2 : u = 2
                  · subst hu2; rw [c0_12]; decide
                  · rw [fieldCand0_symm_ge3 1 hw3 (by omega) hu]; omega)
  have hW_simplex :
      let Sk := if dec then childSums1 S0 S1 m axis else childSums0 S0 S1 m axis
      inBivSimplex (fieldW 0) (fieldW 1) Sk.1 Sk.2 (tailQ (m + 2 * width r)) := by
    dsimp only at hadv_pair ⊢
    unfold inBivSimplex fieldW fieldPerturbedW
    rw [← hadv_pair.1, ← hadv_pair.2]
    exact hsimplex_end
  exact biv_guard_step_margin pq.1 pq.2 S0 S1 hm_pos hw3 hcert hW_simplex a hq1 hqQ

end NormalityChecker.Phase91Field
