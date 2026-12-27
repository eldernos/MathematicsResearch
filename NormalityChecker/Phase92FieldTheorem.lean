module

public import NormalityChecker.Phase92FieldSpec

/-!
# Phase 92 Field Theorem: Uniform Finite-Dimensional Normal Fields in Lean 4 on ONE Selector

Establishes the Phase 92 Package E single-selector finite-dimensional rational-field theorem
over `ℚ` on the **ONE total computable selector** `mvFieldLabels : ℕ → ℕ` (`Phase92FieldSpec`),
independent of dimension `d : ℕ` and independent of the label injection `ι : Fin d → ℕ`:

1. **Arbitrary-dimension algebraic independence and rational-field normality on `mvFieldLabels`**:
   - For EVERY `d : ℕ` (including `d = 0`) and EVERY injective `ι : Fin d → ℕ`:
     `AlgebraicIndependent ℚ (fun k : Fin d => mvFieldW (ι k))` (`mvField_algIndep`).
   - Every multivariate polynomial `P : MvPolynomial (Fin d) ℚ` satisfies
     `NormalIn b (aeval (mvFieldW ∘ ι) P) ↔ 0 < P.totalDegree` (`mvField_mvPoly_normal_iff`).
   - Every nonconstant rational function `P / Q` (`Q ≠ 0`, `MvRatNonconstant P Q` — equivalently
     `∀ c : ℚ, P ≠ C c * Q` by `mvRatNonconstant_iff_not_const_mul`) satisfies definedness
     `aeval (mvFieldW ∘ ι) Q ≠ 0` and all-base normality `∀ b ≥ 2, NormalIn b (P(W ∘ ι) / Q(W ∘ ι))`
     (`mvField_mvRat_normal`, `mvField_mvRat_normal_of_not_const_mul`).

2. **Exact base-independent joint character `iff` criterion (`mvField_mvRat_jointUniform_iff`)**:
   - For EVERY `d, m : ℕ`, EVERY injective `ι : Fin d → ℕ`, EVERY tuple of rational functions
     `(P_0 / Q_0, ..., P_{m-1} / Q_{m-1})` (`∀ j, Q j ≠ 0`), and EVERY base `b ≥ 2`,
     `JointUniform b (fun j => P_j(W ∘ ι) / Q_j(W ∘ ι))` holds **if and only if** no nonzero
     `ℤ`-linear combination of `(P_0 / Q_0, ..., P_{m-1} / Q_{m-1})` is a constant rational
     function over `ℚ`, implying the simultaneous word-frequency law (`mvField_mvRat_words`).

3. **Irrationality and exact irrationality exponent `2` on the SAME `mvFieldLabels` —
   strictly separating four levels of effectivity**:
   - **(a) Explicit closed-form onsets** (zero search, zero giant power reduction):
     `mvW0_exponent_effective` (`W_0`, `spare = 1`, `rL = 216`),
     `mvProd2_exponent_effective` (`W_0 * W_1`, `spare = 2`, `rL = 729`),
     `mvQuot2_exponent_effective` (`W_0 / W_1`, `spare = 2`, `rL = 729`),
     `mvProd3_exponent_effective` (`W_0 * W_1 * W_2`, dynamic `spare = 3`, `rL = 1728`), and
     `mvQuot3_exponent_effective` (`(W_0 * W_2) / W_1`, dynamic `spare = 3`, `rL = 1728`).
   - **(b) Verified effective certificate-to-onset algorithm** (`mvField_certified_exponent_effective`):
     maps any `(i, rL, c0, C0)` certified at shell `rL` to the closed-form threshold
     `mvEffectiveOnset i (freshSpare (activeVars p q)) rL c0 C0 ε`.
   - **(c) Terminating computable certificate search** (`mvCertifyAtShell`, `mvSearchCertUpTo`,
     `mvSearchCertUpTo_sound`, `mvField_sparse_certify_terminates`): total computable bounded
     shell search proved unconditionally to terminate on every nonconstant rational expression
     (without claiming polynomial bit-complexity from termination alone).
   - **(d) Existential onset & exact exponent two** (`mvField_mvRat_exponent`):
     `aeval (mvFieldW ∘ ι) Q ≠ 0`, `ExponentAtMostTwo`, `Irrational`, and
     `IrrationalityExponentTwo` (combining `ExponentAtMostTwo` with the separately proved
     `dirichlet_exponent_at_least_two`).

4. **Concrete kernel-verified sanity replays**:
   - `replay_three_var_prod_and_quot_spare3`: 3-variable product `W_0 W_1 W_2` and quotient
     `(W_0 W_2) / W_1` with dynamically computed `freshSpare = 3`, signed negative Wronskian
     along `W_1`, active threat avoidance at width `4`, and branch-0 negative control.
   - `replay_nonconsecutive_injection_1_4_7`: nonconsecutive label injection `ι = ![1, 4, 7]`
     (algebraic independence, normality & exponent 2 of `(W_1 W_7) / W_4`, dynamic `freshSpare = 8`).
   - `replay_arity_zero_and_redundant_variable`: `d = 0` empty arity (`Fin.elim0`) and redundant
     cancelling variable `((X_0 + 1) X_2) / (X_0 + 1)` where `∂_0 = ∂_1 = 0` yet `axis = 2` certifies.
   - `replay_nontrivial_declined_guards`: six declined-guard mechanisms (arity-0 constant,
     dynamic spare `3` unavailable at `r = 729` where `width 729 = 3` vs available at `r = 1728`,
     critical hyperplane, `C > 2c` + recovery, interior pole + recovery, constant ratio).
   - `replay_inactive_label_invariance_and_counterexample`: arbitrary-arity inactive invariance
     + 3-variable certified counterexample where swapping with an active coordinate instead of
     `freshSpare = 3` collapses branch separation to `0`.
   - `replay_joint_character_iff_control`: 5-tuple `JointUniform` positive witness vs
     `¬ JointUniform b ![W_0 / W_1, (W_0 + W_1) / W_1]` where both coordinates are normal yet
     differ by `1 ∈ ℚ`.
-/

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase92Field
open Phase85Deterministic Phase84ConcreteMean Phase85Mesh Phase85Patterns
open Phase86Det Phase89Joint Phase88Boxes SimpleNormalityKernel
open Phase90Guard Phase91Field

/-! ### 1. Arbitrary-dimension algebraic independence, rational-field normality, and joint `iff` -/

/-- **Single-Selector Arbitrary-Dimension Algebraic Independence over `ℚ`.**
Holds for EVERY `d : ℕ` (including `d = 0`) and EVERY injective `ι : Fin d → ℕ` on the
ONE computable selector `mvFieldLabels`. -/
theorem mvField_algIndep {d : ℕ} (ι : Fin d → ℕ) (hι : Function.Injective ι) :
    AlgebraicIndependent ℚ (fun k : Fin d => mvFieldW (ι k)) :=
  mvPerturbed_algIndep mvOverride mv_budgetSmall ι hι

theorem mvField_mvPoly_normal_iff {d : ℕ} {ι : Fin d → ℕ} (hι : Function.Injective ι)
    (b : ℕ) (hb : 2 ≤ b) (P : MvPolynomial (Fin d) ℚ) :
    NormalIn b (MvPolynomial.aeval (fun k => mvFieldW (ι k)) P) ↔ 0 < P.totalDegree :=
  mvPerturbed_mvPoly_normal_iff mvOverride mv_budgetSmall hι b hb P

/-- **Single-Selector Arbitrary-Dimension Rational-Field Normality Theorem (Wronskian form).** -/
theorem mvField_mvRat_normal {d : ℕ} {ι : Fin d → ℕ} (hι : Function.Injective ι)
    (P Q : MvPolynomial (Fin d) ℚ) (hQ : Q ≠ 0) (hW : MvRatNonconstant P Q) :
    MvPolynomial.aeval (fun k => mvFieldW (ι k)) Q ≠ 0 ∧
    ∀ b : ℕ, 2 ≤ b →
      NormalIn b (MvPolynomial.aeval (fun k => mvFieldW (ι k)) P /
                  MvPolynomial.aeval (fun k => mvFieldW (ι k)) Q) :=
  mvPerturbed_mvRat_normal mvOverride mv_budgetSmall hι P Q hQ hW

/-- **Single-Selector Arbitrary-Dimension Rational-Field Normality Theorem (Non-proportional form).** -/
theorem mvField_mvRat_normal_of_not_const_mul {d : ℕ} {ι : Fin d → ℕ} (hι : Function.Injective ι)
    (P Q : MvPolynomial (Fin d) ℚ) (hQ : Q ≠ 0)
    (hnc : ∀ c : ℚ, P ≠ MvPolynomial.C c * Q) :
    MvPolynomial.aeval (fun k => mvFieldW (ι k)) Q ≠ 0 ∧
    ∀ b : ℕ, 2 ≤ b →
      NormalIn b (MvPolynomial.aeval (fun k => mvFieldW (ι k)) P /
                  MvPolynomial.aeval (fun k => mvFieldW (ι k)) Q) :=
  mvField_mvRat_normal hι P Q hQ ((mvRatNonconstant_iff_not_const_mul P Q hQ).mpr hnc)

/-- **Exact Base-Independent Joint Character `iff` Criterion on `mvFieldLabels`.** -/
theorem mvField_mvRat_jointUniform_iff {d m : ℕ} {ι : Fin d → ℕ} (hι : Function.Injective ι)
    (b : ℕ) (hb : 2 ≤ b)
    (P Q : Fin m → MvPolynomial (Fin d) ℚ) (hQ : ∀ j, Q j ≠ 0) :
    JointUniform b (fun j : Fin m =>
      MvPolynomial.aeval (fun k => mvFieldW (ι k)) (P j) /
      MvPolynomial.aeval (fun k => mvFieldW (ι k)) (Q j)) ↔
    (∀ t : Fin m → ℤ, t ≠ 0 → ∀ c : ℚ,
      ∑ j : Fin m, MvPolynomial.C (t j : ℚ) * tupleClearedNum P Q j ≠
        MvPolynomial.C c * tupleClearedDen Q) :=
  mvPerturbed_mvRat_jointUniform_iff mvOverride mv_budgetSmall hι b hb P Q hQ

theorem mvField_mvRat_words {d m : ℕ} {ι : Fin d → ℕ} (hι : Function.Injective ι)
    (b : ℕ) (hb : 2 ≤ b)
    (P Q : Fin m → MvPolynomial (Fin d) ℚ) (hQ : ∀ j, Q j ≠ 0)
    (hcomb : ∀ t : Fin m → ℤ, t ≠ 0 → ∀ c : ℚ,
      ∑ j : Fin m, MvPolynomial.C (t j : ℚ) * tupleClearedNum P Q j ≠
        MvPolynomial.C c * tupleClearedDen Q)
    (k v : Fin m → ℕ) (hv : ∀ j, v j < b ^ k j) :
    Tendsto (fun N : ℕ => (((range N).filter
        (fun n => ∀ j, wordAt b (k j)
          (MvPolynomial.aeval (fun i => mvFieldW (ι i)) (P j) /
           MvPolynomial.aeval (fun i => mvFieldW (ι i)) (Q j)) n = v j)).card : ℝ) / N)
      atTop (𝓝 (1 / (b : ℝ) ^ ∑ j, k j)) :=
  mvPerturbed_mvRat_words mvOverride mv_budgetSmall hι b hb P Q hQ hcomb k v hv

/-! ### 2. Four levels of irrationality-exponent effectivity on `mvFieldLabels` -/

/-- Computable shell-start interval enclosure `mvShellBoxes r lbl = [S_lbl(3^r - 1), S_lbl(3^r - 1) + U_{3^r}]`. -/
def mvShellBoxes (r : ℕ) (lbl : ℕ) : Box :=
  (mvFieldApproximate lbl (3 ^ r - 1), mvFieldApproximate lbl (3 ^ r - 1) + tailQ (3 ^ r))

/-- Computable single-shell certificate check on `mvFieldLabels`. -/
def mvCertifyAtShell (p q : SparsePoly) (r : ℕ) : Option (ℕ × ℚ × ℚ) :=
  mvCertify p q (mvShellBoxes r)

/-- Total computable bounded shell search returning the first certified `(rL, axis0, c0, C0)`
in `{0, ..., R}` when one exists. -/
def mvSearchCertUpTo (p q : SparsePoly) : ℕ → Option (ℕ × ℕ × ℚ × ℚ)
  | 0 =>
    match mvCertifyAtShell p q 0 with
    | none => none
    | some (ax, c, C) => some (0, ax, c, C)
  | R + 1 =>
    match mvSearchCertUpTo p q R with
    | some res => some res
    | none =>
      match mvCertifyAtShell p q (R + 1) with
      | none => none
      | some (ax, c, C) => some (R + 1, ax, c, C)

theorem mvSearchCertUpTo_sound (p q : SparsePoly) :
    ∀ {R rL ax : ℕ} {c0 C0 : ℚ},
      mvSearchCertUpTo p q R = some (rL, ax, c0, C0) →
      rL ≤ R ∧ mvCertifyAtShell p q rL = some (ax, c0, C0) := by
  intro R
  induction R with
  | zero =>
    intro rL ax c0 C0 h
    unfold mvSearchCertUpTo at h
    cases hc : mvCertifyAtShell p q 0 with
    | none => rw [hc] at h; cases h
    | some trip =>
      rcases trip with ⟨a', c', C'⟩
      rw [hc] at h
      cases h
      exact ⟨le_rfl, hc⟩
  | succ R ih =>
    intro rL ax c0 C0 h
    unfold mvSearchCertUpTo at h
    cases hprev : mvSearchCertUpTo p q R with
    | some res =>
      rw [hprev] at h
      cases h
      obtain ⟨hle, hcert⟩ := ih hprev
      exact ⟨hle.trans (Nat.le_succ R), hcert⟩
    | none =>
      rw [hprev] at h
      cases hc : mvCertifyAtShell p q (R + 1) with
      | none => rw [hc] at h; cases h
      | some trip =>
        rcases trip with ⟨a', c', C'⟩
        rw [hc] at h
        cases h
        exact ⟨le_rfl, hc⟩

theorem mvSearchCertUpTo_complete (p q : SparsePoly) {rL ax : ℕ} {c0 C0 : ℚ}
    (hc : mvCertifyAtShell p q rL = some (ax, c0, C0)) :
    (mvSearchCertUpTo p q rL).isSome = true := by
  induction rL with
  | zero =>
    simp [mvSearchCertUpTo, hc]
  | succ R _ =>
    unfold mvSearchCertUpTo
    cases mvSearchCertUpTo p q R with
    | some _ => rfl
    | none => simp [hc]

private lemma pow3_le_offerSlot_mv {r0 r t : ℕ} (h : r0 ≤ r) : 3 ^ r0 ≤ offerSlot r t :=
  (Nat.pow_le_pow_right (by decide) h).trans (Nat.le_add_right (3 ^ r) _)

private lemma three_le_of_pow3_mv {r0 m : ℕ} (hr0 : 1 ≤ r0) (hm : 3 ^ r0 ≤ m) : 3 ≤ m :=
  le_trans (by decide : 3 ≤ 3 ^ 1) ((Nat.pow_le_pow_right (by decide) hr0).trans hm)

/-- **Level (b): Verified Effective Certificate-to-Onset Algorithm (`mvField_certified_exponent_effective`).**
Whenever `decodeSparseExpr i = (p, q)` and `mvCertifyAtShell p q rL = some (axis0, c0, C0)`,
the dynamically computed fresh spare `spare = freshSpare (activeVars p q)` yields the explicit
computable threshold `mvEffectiveOnset i spare rL c0 C0 ε` above which EVERY rational `a / q_den`
satisfies `1 / q_den^(2 + ε) < |evalSparseRatR p q mvFieldW - a / q_den|`. -/
theorem mvField_certified_exponent_effective (i rL : ℕ) {p q : SparsePoly}
    (hdec : decodeSparseExpr i = (p, q)) {axis0 : ℕ} {c0 C0 : ℚ}
    (hcert : mvCertifyAtShell p q rL = some (axis0, c0, C0))
    {ε : ℚ} (hε : 0 < ε) (a : ℤ) {q_den : ℕ}
    (hq : mvEffectiveOnset i (freshSpare (activeVars p q)) rL c0 C0 ε ≤ q_den) :
    (1 : ℝ) / (q_den : ℝ) ^ (2 + (ε : ℝ)) <
      |evalSparseRatR p q mvFieldW - (a : ℝ) / (q_den : ℝ)| := by
  let vars := activeVars p q
  let spare := freshSpare vars
  have hmL_odd : (3 ^ rL) % 2 = 1 := odd_pow3 rL
  have hmL_pos : 0 < 3 ^ rL := Nat.pow_pos (by decide)
  have hbL_val : ∀ v ∈ vars, (mvShellBoxes rL v).1 ≤ (mvShellBoxes rL v).2 :=
    fun _ _ => le_add_of_nonneg_right (tailQ_pos hmL_pos).le
  obtain ⟨_, hc0, _, _, _, _, _⟩ := mvCertify_spec p q hbL_val hcert
  let rStar := mvEffectiveStartShell i spare rL ε
  have hrWidth_le : max 216 ((3 * (spare + 1)) ^ 3) ≤ rStar :=
    le_trans (le_max_left _ _) (le_max_left _ _)
  have hrStar216 : 216 ≤ rStar := le_trans (le_max_left _ _) hrWidth_le
  have hrStarCube : (3 * (spare + 1)) ^ 3 ≤ rStar := le_trans (le_max_right _ _) hrWidth_le
  have hrStar_rL : rL + 1 ≤ rStar := le_trans (le_max_right _ _) (le_max_left _ _)
  have hrStarP : 2 ^ (i + 1) ≤ rStar :=
    le_trans (by omega) (le_trans (le_max_left _ _) (le_max_right _ _))
  refine mv_denominator_coverage_effective i spare rL hc0 hε (fun n => ?_) a hq
  set rt := nthOffer i (mvEffectiveStartShell i spare rL ε) n
  set m := offerSlot rt.1 rt.2
  have hspec := nthOffer_spec i rStar hrStar216 hrStarP n
  have hr_ge : rStar ≤ rt.1 := hspec.1
  have ht_lt : rt.2 < rt.1 := hspec.2.1
  have htz : trailingZeros (rt.2 + 1) = i := nthOffer_trailingZeros i rStar hrStar216 hrStarP n
  have hm_odd : m % 2 = 1 := offerSlot_odd rt.1 rt.2
  have hm_pos : 0 < m := by omega
  have hrL_le : rL ≤ rt.1 := by omega
  have hm_ge : 3 ^ rL ≤ m := pow3_le_offerSlot_mv hrL_le
  let bm : ℕ → Box := fun lbl =>
    (partialQFor lbl mvFieldLabels (m - 1), partialQFor lbl mvFieldLabels (m - 1) + tailQ m)
  have hbm_val : ∀ v ∈ vars, (bm v).1 ≤ (bm v).2 :=
    fun _ _ => le_add_of_nonneg_right (tailQ_pos hm_pos).le
  have hnest : ∀ v ∈ vars, boxSub (bm v) (mvShellBoxes rL v) :=
    fun v _ => parentBoxFor_nest v mvFieldLabels hmL_odd hm_odd hm_ge
  obtain ⟨axis', c', C', hcert', hc_ge, hC_le⟩ := mvCertify_mono p q hbm_val hnest hcert
  have hsp_lt : spare < width rt.1 := spare_lt_width_of_cube (hrStarCube.trans hr_ge)
  refine ⟨c', C', hc_ge, hC_le, fun a' q' hq'1 hq'Q => ?_⟩
  have hfire := mv_offer_margin (r := rt.1) (t := rt.2) (hrStar216.trans hr_ge) ht_lt
    (axisNat := axis') (c := c') (C := C')
    (by rw [htz, hdec]; exact hsp_lt)
    (by dsimp only; rw [htz, hdec]; exact hcert') a' hq'1 hq'Q
  dsimp only at hfire
  rw [htz, hdec] at hfire
  exact hfire

/-! ### Level (a): Explicit closed-form exponent-2 bounds (1D, 2D, and 3D with dynamic `spare = 3`) -/

/-- **Closed-Form Exponent-2 Bound for `mvFieldW 0`** (`spare = 1`, `rL = 216`). -/
theorem mvW0_exponent_effective {ε : ℚ} (hε : 0 < ε) (a : ℤ) {q : ℕ}
    (hq : mvEffectiveOnset 0 1 216 1 1 ε ≤ q) :
    (1 : ℝ) / (q : ℝ) ^ (2 + (ε : ℝ)) < |mvFieldW 0 - (a : ℝ) / (q : ℝ)| := by
  have hsp : freshSpare (activeVars mvExprW0.1 mvExprW0.2) = 1 := by decide
  have h := mvField_certified_exponent_effective 0 216 (p := mvExprW0.1) (q := mvExprW0.2) rfl
    (mvCertify_W0 (mvShellBoxes 216)) hε a (q_den := q) (by rw [hsp]; exact hq)
  simpa only [evalSparseRatR_W0] using h

/-- **Closed-Form Exponent-2 Bound for `mvFieldW 0 * mvFieldW 1`** (`spare = 2`, `rL = 729`). -/
theorem mvProd2_exponent_effective {ε : ℚ} (hε : 0 < ε) (a : ℤ) {q : ℕ}
    (hq : mvEffectiveOnset 1 2 729 (2 / 3) 1 ε ≤ q) :
    (1 : ℝ) / (q : ℝ) ^ (2 + (ε : ℝ)) < |(mvFieldW 0 * mvFieldW 1) - (a : ℝ) / (q : ℝ)| := by
  let rStar := mvEffectiveStartShell 1 2 729 ε
  have hrStar216 : 216 ≤ rStar :=
    le_trans (le_max_left _ _) (le_trans (le_max_left _ _) (le_max_left _ _))
  have hrStarCube : (3 * (2 + 1)) ^ 3 ≤ rStar :=
    le_trans (le_max_right _ _) (le_trans (le_max_left _ _) (le_max_left _ _))
  have hrStar729 : 729 ≤ rStar :=
    le_trans (by omega) (le_trans (le_max_right _ _) (le_max_left _ _))
  have hrStarP : 2 ^ 2 ≤ rStar :=
    le_trans (by omega) (le_trans (le_max_left _ _) (le_max_right _ _))
  have hsp_eq : freshSpare (activeVars mvExprProd2.1 mvExprProd2.2) = 2 := by decide
  have hcov := mv_denominator_coverage_effective 1 2 729 (c0 := 2 / 3) (C0 := 1)
    (by norm_num) hε (y := evalSparseRatR mvExprProd2.1 mvExprProd2.2 mvFieldW)
    (fun n => by
      set rt := nthOffer 1 (mvEffectiveStartShell 1 2 729 ε) n
      set m := offerSlot rt.1 rt.2
      have hspec := nthOffer_spec 1 rStar hrStar216 hrStarP n
      have hr_ge : rStar ≤ rt.1 := hspec.1
      have ht_lt : rt.2 < rt.1 := hspec.2.1
      have htz : trailingZeros (rt.2 + 1) = 1 := nthOffer_trailingZeros 1 rStar hrStar216 hrStarP n
      have hm_odd : m % 2 = 1 := offerSlot_odd rt.1 rt.2
      have hm_pos : 0 < m := by omega
      have hm729 : 3 ^ 729 ≤ m := pow3_le_offerSlot_mv (hrStar729.trans hr_ge)
      have hm3 : 3 ≤ m := three_le_of_pow3_mv (by decide) hm729
      obtain ⟨hb0_lo, hb0_hi⟩ := mv_box0_bounds hm_odd hm3
      obtain ⟨_, _, hb1_hi, _⟩ := mv_box1_bounds hm_odd hm729
      let bm : ℕ → Box := fun lbl =>
        (partialQFor lbl mvFieldLabels (m - 1), partialQFor lbl mvFieldLabels (m - 1) + tailQ m)
      have hb_val (lbl : ℕ) : (bm lbl).1 ≤ (bm lbl).2 :=
        le_add_of_nonneg_right (tailQ_pos hm_pos).le
      obtain ⟨axis', c', C', hcert', hc_ge, hC_le⟩ :=
        mvCertify_Prod2 (boxes := bm) hb0_lo (hb_val 0) (hb0_hi.trans (by norm_num))
          (partialQFor_nonneg 1 mvFieldLabels (m - 1)) (hb_val 1) hb1_hi
      have hsp_lt : 2 < width rt.1 := spare_lt_width_of_cube (hrStarCube.trans hr_ge)
      refine ⟨c', C', hc_ge, hC_le, fun a' q' hq'1 hq'Q => ?_⟩
      have hfire := mv_offer_margin (r := rt.1) (t := rt.2) (hrStar216.trans hr_ge) ht_lt
        (axisNat := axis') (c := c') (C := C')
        (by rw [htz]; change freshSpare (activeVars mvExprProd2.1 mvExprProd2.2) < _; rwa [hsp_eq])
        (by dsimp only; rw [htz]; exact hcert') a' hq'1 hq'Q
      dsimp only at hfire
      rw [htz] at hfire
      exact hfire) a hq
  simpa only [evalSparseRatR_Prod2] using hcov

/-- Closed-form derivative constants for `W_0 / W_1` (`rL = 729`, `spare = 2`). -/
def mvQuot2_c0 : ℚ := (2 / 3 : ℚ) / (tailQ (3 ^ 216)) ^ 2
def mvQuot2_C0 : ℚ := 1 / (weightQ (3 ^ 216 + 2)) ^ 2

/-- **Closed-Form Exponent-2 Bound for `mvFieldW 0 / mvFieldW 1`** (`spare = 2`, `rL = 729`). -/
theorem mvQuot2_exponent_effective {ε : ℚ} (hε : 0 < ε) (a : ℤ) {q : ℕ}
    (hq : mvEffectiveOnset 2 2 729 mvQuot2_c0 mvQuot2_C0 ε ≤ q) :
    (1 : ℝ) / (q : ℝ) ^ (2 + (ε : ℝ)) < |(mvFieldW 0 / mvFieldW 1) - (a : ℝ) / (q : ℝ)| := by
  let rStar := mvEffectiveStartShell 2 2 729 ε
  have hrStar216 : 216 ≤ rStar :=
    le_trans (le_max_left _ _) (le_trans (le_max_left _ _) (le_max_left _ _))
  have hrStarCube : (3 * (2 + 1)) ^ 3 ≤ rStar :=
    le_trans (le_max_right _ _) (le_trans (le_max_left _ _) (le_max_left _ _))
  have hrStar729 : 729 ≤ rStar :=
    le_trans (by omega) (le_trans (le_max_right _ _) (le_max_left _ _))
  have hrStarP : 2 ^ 3 ≤ rStar :=
    le_trans (by omega) (le_trans (le_max_left _ _) (le_max_right _ _))
  have hc0_pos : 0 < mvQuot2_c0 :=
    div_pos (by norm_num) (sq_pos_of_pos (tailQ_pos (Nat.pow_pos (by decide))))
  have hd0_pos : 0 < weightQ (3 ^ 216 + 2) := weightQ_pos (Nat.succ_pos _)
  have hsp_eq : freshSpare (activeVars mvExprQuot2.1 mvExprQuot2.2) = 2 := by decide
  have hcov := mv_denominator_coverage_effective 2 2 729 (c0 := mvQuot2_c0) (C0 := mvQuot2_C0)
    hc0_pos hε (y := evalSparseRatR mvExprQuot2.1 mvExprQuot2.2 mvFieldW)
    (fun n => by
      set rt := nthOffer 2 (mvEffectiveStartShell 2 2 729 ε) n
      set m := offerSlot rt.1 rt.2
      have hspec := nthOffer_spec 2 rStar hrStar216 hrStarP n
      have hr_ge : rStar ≤ rt.1 := hspec.1
      have ht_lt : rt.2 < rt.1 := hspec.2.1
      have htz : trailingZeros (rt.2 + 1) = 2 := nthOffer_trailingZeros 2 rStar hrStar216 hrStarP n
      have hm_odd : m % 2 = 1 := offerSlot_odd rt.1 rt.2
      have hm_pos : 0 < m := by omega
      have hm729 : 3 ^ 729 ≤ m := pow3_le_offerSlot_mv (hrStar729.trans hr_ge)
      have hm3 : 3 ≤ m := three_le_of_pow3_mv (by decide) hm729
      obtain ⟨hb0_lo, hb0_hi⟩ := mv_box0_bounds hm_odd hm3
      obtain ⟨hb1_lo, hb1_hi, hb1_le23, hb1_ratio⟩ := mv_box1_bounds hm_odd hm729
      let bm : ℕ → Box := fun lbl =>
        (partialQFor lbl mvFieldLabels (m - 1), partialQFor lbl mvFieldLabels (m - 1) + tailQ m)
      have hb_val (lbl : ℕ) : (bm lbl).1 ≤ (bm lbl).2 :=
        le_add_of_nonneg_right (tailQ_pos hm_pos).le
      obtain ⟨axis', c', C', hcert', hc_ge, hC_le⟩ :=
        mvCertify_Quot2 (boxes := bm) hb0_lo (hb_val 0) (hb0_hi.trans (by norm_num))
          hd0_pos hb1_lo (hb_val 1) hb1_hi hb1_le23 hb1_ratio
      have hsp_lt : 2 < width rt.1 := spare_lt_width_of_cube (hrStarCube.trans hr_ge)
      refine ⟨c', C', hc_ge, hC_le, fun a' q' hq'1 hq'Q => ?_⟩
      have hfire := mv_offer_margin (r := rt.1) (t := rt.2) (hrStar216.trans hr_ge) ht_lt
        (axisNat := axis') (c := c') (C := C')
        (by rw [htz]; change freshSpare (activeVars mvExprQuot2.1 mvExprQuot2.2) < _; rwa [hsp_eq])
        (by dsimp only; rw [htz]; exact hcert') a' hq'1 hq'Q
      dsimp only at hfire
      rw [htz] at hfire
      exact hfire) a hq
  simpa only [evalSparseRatR_Quot2] using hcov

/-- Closed-form derivative constants for the 3-variable product `W_0 * W_1 * W_2`
and 3-variable quotient `(W_0 * W_2) / W_1` (`rL = 1728`, dynamically computed `spare = 3`). -/
def mvProd3_c0 : ℚ := (2 / 3 : ℚ) * weightQ (3 ^ 216 + 2)
def mvProd3_C0 : ℚ := tailQ (3 ^ 216)
def mvQuot3_c0 : ℚ := ((2 / 3 : ℚ) * weightQ (3 ^ 216 + 2)) / (tailQ (3 ^ 216)) ^ 2
def mvQuot3_C0 : ℚ := tailQ (3 ^ 216) / (weightQ (3 ^ 216 + 2)) ^ 2

/-- **Closed-Form Exponent-2 Bound for the 3-Variable Product `mvFieldW 0 * mvFieldW 1 * mvFieldW 2`**
(with dynamically computed fresh spare label `freshSpare [0, 1, 2] = 3` at `rL = 1728`!). -/
theorem mvProd3_exponent_effective {ε : ℚ} (hε : 0 < ε) (a : ℤ) {q : ℕ}
    (hq : mvEffectiveOnset 3 3 1728 mvProd3_c0 mvProd3_C0 ε ≤ q) :
    (1 : ℝ) / (q : ℝ) ^ (2 + (ε : ℝ)) <
      |(mvFieldW 0 * mvFieldW 1 * mvFieldW 2) - (a : ℝ) / (q : ℝ)| := by
  let rStar := mvEffectiveStartShell 3 3 1728 ε
  have hrStar216 : 216 ≤ rStar :=
    le_trans (le_max_left _ _) (le_trans (le_max_left _ _) (le_max_left _ _))
  have hrStarCube : (3 * (3 + 1)) ^ 3 ≤ rStar :=
    le_trans (le_max_right _ _) (le_trans (le_max_left _ _) (le_max_left _ _))
  have hrStar1728 : 1728 ≤ rStar :=
    le_trans (by omega) (le_trans (le_max_right _ _) (le_max_left _ _))
  have hrStar729 : 729 ≤ rStar := le_trans (by decide) hrStar1728
  have hrStarP : 2 ^ 4 ≤ rStar :=
    le_trans (by omega) (le_trans (le_max_left _ _) (le_max_right _ _))
  have hd1_pos : 0 < weightQ (3 ^ 216 + 2) := weightQ_pos (Nat.succ_pos _)
  have hc0_pos : 0 < mvProd3_c0 := mul_pos (by norm_num) hd1_pos
  have hsp_eq : freshSpare (activeVars mvExprProd3.1 mvExprProd3.2) = 3 := by decide
  have hcov := mv_denominator_coverage_effective 3 3 1728 (c0 := mvProd3_c0) (C0 := mvProd3_C0)
    hc0_pos hε (y := evalSparseRatR mvExprProd3.1 mvExprProd3.2 mvFieldW)
    (fun n => by
      set rt := nthOffer 3 (mvEffectiveStartShell 3 3 1728 ε) n
      set m := offerSlot rt.1 rt.2
      have hspec := nthOffer_spec 3 rStar hrStar216 hrStarP n
      have hr_ge : rStar ≤ rt.1 := hspec.1
      have ht_lt : rt.2 < rt.1 := hspec.2.1
      have htz : trailingZeros (rt.2 + 1) = 3 := nthOffer_trailingZeros 3 rStar hrStar216 hrStarP n
      have hm_odd : m % 2 = 1 := offerSlot_odd rt.1 rt.2
      have hm_pos : 0 < m := by omega
      have hm1728 : 3 ^ 1728 ≤ m := pow3_le_offerSlot_mv (hrStar1728.trans hr_ge)
      have hm729 : 3 ^ 729 ≤ m := pow3_le_offerSlot_mv (hrStar729.trans hr_ge)
      have hm3 : 3 ≤ m := three_le_of_pow3_mv (by decide) hm729
      obtain ⟨hb0_lo, hb0_hi⟩ := mv_box0_bounds hm_odd hm3
      obtain ⟨hb1_lo, hb1_hi, hb1_le23, hb1_ratio⟩ := mv_box1_bounds hm_odd hm729
      obtain ⟨_, hb2_hi, _, _⟩ := mv_box2_bounds hm_odd hm1728
      let bm : ℕ → Box := fun lbl =>
        (partialQFor lbl mvFieldLabels (m - 1), partialQFor lbl mvFieldLabels (m - 1) + tailQ m)
      have hb_val (lbl : ℕ) : (bm lbl).1 ≤ (bm lbl).2 :=
        le_add_of_nonneg_right (tailQ_pos hm_pos).le
      have h2_le1 : (bm 2).2 ≤ (bm 1).1 :=
        hb2_hi.trans (tailQ_pow729_le_weightQ_pow216.trans hb1_lo)
      obtain ⟨axis', c', C', hcert', hc_ge, hC_le⟩ :=
        mvCertify_Prod3 (boxes := bm) hb0_lo (hb_val 0) (hb0_hi.trans (by norm_num))
          hd1_pos hb1_lo (hb_val 1) hb1_hi hb1_le23 hb1_ratio
          (partialQFor_nonneg 2 mvFieldLabels (m - 1)) (hb_val 2) h2_le1
      have hsp_lt : 3 < width rt.1 := spare_lt_width_of_cube (hrStarCube.trans hr_ge)
      refine ⟨c', C', hc_ge, hC_le, fun a' q' hq'1 hq'Q => ?_⟩
      have hfire := mv_offer_margin (r := rt.1) (t := rt.2) (hrStar216.trans hr_ge) ht_lt
        (axisNat := axis') (c := c') (C := C')
        (by rw [htz]; change freshSpare (activeVars mvExprProd3.1 mvExprProd3.2) < _; rwa [hsp_eq])
        (by dsimp only; rw [htz]; exact hcert') a' hq'1 hq'Q
      dsimp only at hfire
      rw [htz] at hfire
      exact hfire) a hq
  simpa only [evalSparseRatR_Prod3] using hcov

/-- **Closed-Form Exponent-2 Bound for the 3-Variable Quotient `(mvFieldW 0 * mvFieldW 2) / mvFieldW 1`**
(with dynamically computed fresh spare label `freshSpare [0, 2, 1] = 3` at `rL = 1728`!). -/
theorem mvQuot3_exponent_effective {ε : ℚ} (hε : 0 < ε) (a : ℤ) {q : ℕ}
    (hq : mvEffectiveOnset 4 3 1728 mvQuot3_c0 mvQuot3_C0 ε ≤ q) :
    (1 : ℝ) / (q : ℝ) ^ (2 + (ε : ℝ)) <
      |((mvFieldW 0 * mvFieldW 2) / mvFieldW 1) - (a : ℝ) / (q : ℝ)| := by
  let rStar := mvEffectiveStartShell 4 3 1728 ε
  have hrStar216 : 216 ≤ rStar :=
    le_trans (le_max_left _ _) (le_trans (le_max_left _ _) (le_max_left _ _))
  have hrStarCube : (3 * (3 + 1)) ^ 3 ≤ rStar :=
    le_trans (le_max_right _ _) (le_trans (le_max_left _ _) (le_max_left _ _))
  have hrStar1728 : 1728 ≤ rStar :=
    le_trans (by omega) (le_trans (le_max_right _ _) (le_max_left _ _))
  have hrStar729 : 729 ≤ rStar := le_trans (by decide) hrStar1728
  have hrStarP : 2 ^ 5 ≤ rStar :=
    le_trans (by omega) (le_trans (le_max_left _ _) (le_max_right _ _))
  have hd1_pos : 0 < weightQ (3 ^ 216 + 2) := weightQ_pos (Nat.succ_pos _)
  have hc0_pos : 0 < mvQuot3_c0 :=
    div_pos (mul_pos (by norm_num) hd1_pos)
      (sq_pos_of_pos (tailQ_pos (Nat.pow_pos (by decide))))
  have hsp_eq : freshSpare (activeVars mvExprQuot3.1 mvExprQuot3.2) = 3 := by decide
  have hcov := mv_denominator_coverage_effective 4 3 1728 (c0 := mvQuot3_c0) (C0 := mvQuot3_C0)
    hc0_pos hε (y := evalSparseRatR mvExprQuot3.1 mvExprQuot3.2 mvFieldW)
    (fun n => by
      set rt := nthOffer 4 (mvEffectiveStartShell 4 3 1728 ε) n
      set m := offerSlot rt.1 rt.2
      have hspec := nthOffer_spec 4 rStar hrStar216 hrStarP n
      have hr_ge : rStar ≤ rt.1 := hspec.1
      have ht_lt : rt.2 < rt.1 := hspec.2.1
      have htz : trailingZeros (rt.2 + 1) = 4 := nthOffer_trailingZeros 4 rStar hrStar216 hrStarP n
      have hm_odd : m % 2 = 1 := offerSlot_odd rt.1 rt.2
      have hm_pos : 0 < m := by omega
      have hm1728 : 3 ^ 1728 ≤ m := pow3_le_offerSlot_mv (hrStar1728.trans hr_ge)
      have hm729 : 3 ^ 729 ≤ m := pow3_le_offerSlot_mv (hrStar729.trans hr_ge)
      have hm3 : 3 ≤ m := three_le_of_pow3_mv (by decide) hm729
      obtain ⟨hb0_lo, hb0_hi⟩ := mv_box0_bounds hm_odd hm3
      obtain ⟨hb1_lo, hb1_hi, hb1_le23, hb1_ratio⟩ := mv_box1_bounds hm_odd hm729
      obtain ⟨_, hb2_hi, _, _⟩ := mv_box2_bounds hm_odd hm1728
      let bm : ℕ → Box := fun lbl =>
        (partialQFor lbl mvFieldLabels (m - 1), partialQFor lbl mvFieldLabels (m - 1) + tailQ m)
      have hb_val (lbl : ℕ) : (bm lbl).1 ≤ (bm lbl).2 :=
        le_add_of_nonneg_right (tailQ_pos hm_pos).le
      have h2_le1 : (bm 2).2 ≤ (bm 1).1 :=
        hb2_hi.trans (tailQ_pow729_le_weightQ_pow216.trans hb1_lo)
      obtain ⟨axis', c', C', hcert', hc_ge, hC_le⟩ :=
        mvCertify_Quot3 (boxes := bm) hb0_lo (hb_val 0) (hb0_hi.trans (by norm_num))
          hd1_pos hb1_lo (hb_val 1) hb1_hi hb1_le23 hb1_ratio
          (partialQFor_nonneg 2 mvFieldLabels (m - 1)) (hb_val 2) h2_le1
      have hsp_lt : 3 < width rt.1 := spare_lt_width_of_cube (hrStarCube.trans hr_ge)
      refine ⟨c', C', hc_ge, hC_le, fun a' q' hq'1 hq'Q => ?_⟩
      have hfire := mv_offer_margin (r := rt.1) (t := rt.2) (hrStar216.trans hr_ge) ht_lt
        (axisNat := axis') (c := c') (C := C')
        (by rw [htz]; change freshSpare (activeVars mvExprQuot3.1 mvExprQuot3.2) < _; rwa [hsp_eq])
        (by dsimp only; rw [htz]; exact hcert') a' hq'1 hq'Q
      dsimp only at hfire
      rw [htz] at hfire
      exact hfire) a hq
  simpa only [evalSparseRatR_Quot3] using hcov

/-! ### Level (c) & (d): Terminating certificate search and arbitrary-dimension exponent `2` -/

private lemma derivVars_eq_nil_of_not_mem {lbl : ℕ} {vs : List ℕ} (h : lbl ∉ vs) :
    derivVars lbl vs = [] := by
  induction vs with
  | nil => rfl
  | cons v rest ih =>
    have hne : v ≠ lbl := fun e => h (e ▸ List.mem_cons_self)
    have hrest : lbl ∉ rest := fun hm => h (List.mem_cons_of_mem _ hm)
    simp [derivVars, hne, ih hrest]

private lemma sparseDeriv_eq_nil_of_not_mem {lbl : ℕ} {p : SparsePoly} (h : lbl ∉ sparseVars p) :
    sparseDeriv lbl p = [] := by
  unfold sparseDeriv
  rw [List.flatMap_eq_nil_iff]
  intro m hm
  have hnot : lbl ∉ m.2 := fun hv => h (List.mem_flatMap.mpr ⟨m, hm, hv⟩)
  simp [derivVars_eq_nil_of_not_mem hnot]

theorem wronskian_ne_zero_mem_activeVars {lbl : ℕ} {p q : SparsePoly} {env : ℕ → ℝ}
    (h : evalSparseR (sparseWronskian lbl p q) env ≠ 0) :
    lbl ∈ activeVars p q := by
  by_contra hnot
  rw [mem_activeVars, not_or] at hnot
  have hdp : sparseDeriv lbl p = [] := sparseDeriv_eq_nil_of_not_mem hnot.1
  have hdq : sparseDeriv lbl q = [] := sparseDeriv_eq_nil_of_not_mem hnot.2
  apply h
  simp only [sparseWronskian, hdp, hdq, evalSparseR_sparseSub, evalSparseR_sparseMul]
  simp [evalSparseR]

private noncomputable def listWronskianMax (p q : SparsePoly) (env : ℕ → ℝ) : List ℕ → ℝ
  | [] => 0
  | [v] => |evalSparseR (sparseWronskian v p q) env|
  | v :: u :: us =>
    max |evalSparseR (sparseWronskian v p q) env| (listWronskianMax p q env (u :: us))

private lemma le_listWronskianMax (p q : SparsePoly) (env : ℕ → ℝ) :
    ∀ {L : List ℕ} {v : ℕ}, v ∈ L →
      |evalSparseR (sparseWronskian v p q) env| ≤ listWronskianMax p q env L := by
  intro L
  induction L with
  | nil => intro _ h; cases h
  | cons a rest ih =>
    intro v hv
    cases rest with
    | nil =>
      rcases List.mem_singleton.mp hv with rfl
      exact le_rfl
    | cons b bs =>
      rcases List.mem_cons.mp hv with rfl | hrest
      · exact le_max_left _ _
      · exact (ih hrest).trans (le_max_right _ _)

private theorem mvShellBoxes_tendsto (lbl : ℕ) :
    Tendsto (fun r : ℕ => ((mvShellBoxes r lbl).1 : ℝ)) atTop (𝓝 (mvFieldW lbl)) ∧
    Tendsto (fun r : ℕ => ((mvShellBoxes r lbl).2 : ℝ)) atTop (𝓝 (mvFieldW lbl)) := by
  have htail_zero : Tendsto (fun r : ℕ => (tailQ (3 ^ r) : ℝ)) atTop (𝓝 0) := by
    have h3 : Tendsto (fun r : ℕ => (3 : ℝ) ^ r) atTop atTop :=
      tendsto_pow_atTop_atTop_of_one_lt (by norm_num)
    have hlim : Tendsto (fun r : ℕ => (9 / 4 : ℝ) / (3 : ℝ) ^ r) atTop (𝓝 0) :=
      tendsto_const_nhds.div_atTop h3
    refine squeeze_zero (fun r => by exact_mod_cast (tailQ_pos (by positivity : 0 < 3 ^ r)).le) ?_ hlim
    intro r
    unfold tailQ weightQ
    push_cast
    have hpow_ge : (1 : ℝ) ≤ (3 : ℝ) ^ (3 ^ r) := one_le_pow₀ (by norm_num)
    have h3pos : (0 : ℝ) < (3 : ℝ) ^ r := by positivity
    have h1' : (9 / 8 : ℝ) * (2 / ((3 : ℝ) ^ r * (3 : ℝ) ^ (3 ^ r))) =
        (9 / 4 : ℝ) / ((3 : ℝ) ^ r * (3 : ℝ) ^ (3 ^ r)) := by ring
    rw [h1']
    exact div_le_div_of_nonneg_left (by norm_num) h3pos (le_mul_of_one_le_right h3pos.le hpow_ge)
  have hlo : Tendsto (fun r : ℕ => ((mvShellBoxes r lbl).1 : ℝ)) atTop (𝓝 (mvFieldW lbl)) := by
    have hsub : Tendsto (fun r : ℕ => mvFieldW lbl - (tailQ (3 ^ r) : ℝ)) atTop (𝓝 (mvFieldW lbl)) := by
      simpa using tendsto_const_nhds.sub htail_zero
    refine tendsto_of_tendsto_of_tendsto_of_le_of_le hsub tendsto_const_nhds ?_ ?_
    · intro r
      have hm := tail_enclosure_for lbl mvFieldLabels (odd_pow3 r)
      have h2 : mvFieldW lbl ≤ (partialQFor lbl mvFieldLabels (3 ^ r - 1) : ℝ) + (tailQ (3 ^ r) : ℝ) := by
        change value mvFieldLabels (singleLabel lbl) ≤ _
        simpa [Rat.cast_add] using hm.2
      change mvFieldW lbl - (tailQ (3 ^ r) : ℝ) ≤ (partialQFor lbl mvFieldLabels (3 ^ r - 1) : ℝ)
      linarith
    · intro r
      exact (tail_enclosure_for lbl mvFieldLabels (odd_pow3 r)).1
  refine ⟨hlo, ?_⟩
  have hadd : Tendsto (fun r : ℕ => ((mvShellBoxes r lbl).1 : ℝ) + (tailQ (3 ^ r) : ℝ))
      atTop (𝓝 (mvFieldW lbl)) := by
    simpa using hlo.add htail_zero
  exact hadd.congr fun r => by simp [mvShellBoxes]

private theorem scanWronskians_tendsto (p q : SparsePoly) :
    ∀ (L : List ℕ), L ≠ [] →
      ∃ (axSeq : ℕ → ℕ) (distSeq maxSeq : ℕ → ℚ),
        (∀ r : ℕ, scanWronskians p q (mvShellBoxes r) L = some (axSeq r, distSeq r, maxSeq r)) ∧
        Tendsto (fun r : ℕ => (distSeq r : ℝ)) atTop (𝓝 (listWronskianMax p q mvFieldW L)) ∧
        Tendsto (fun r : ℕ => (maxSeq r : ℝ)) atTop (𝓝 (listWronskianMax p q mvFieldW L)) := by
  intro L
  induction L with
  | nil => intro h; exact (h rfl).elim
  | cons v rest ih =>
    intro _
    obtain ⟨hwlo, hwhi⟩ := evalSparseBox_tendsto (sparseWronskian v p q)
      (env := mvFieldW) (boxes := mvShellBoxes)
      (fun u _ => (mvShellBoxes_tendsto u).1)
      (fun u _ => (mvShellBoxes_tendsto u).2)
    let V := evalSparseR (sparseWronskian v p q) mvFieldW
    have hd_v : Tendsto (fun r => (boxDistZero (evalSparseBox (sparseWronskian v p q) (mvShellBoxes r)) : ℝ))
        atTop (𝓝 |V|) := by
      have hm := (hwlo.max hwhi.neg).max (tendsto_const_nhds (x := (0 : ℝ)))
      have hmaxV : max (max V (-V)) 0 = |V| := by
        rw [← abs_eq_max_neg, max_eq_left (abs_nonneg V)]
      rw [hmaxV] at hm
      exact hm.congr fun r => by simp [boxDistZero]
    have hm_v : Tendsto (fun r => (boxMaxAbs (evalSparseBox (sparseWronskian v p q) (mvShellBoxes r)) : ℝ))
        atTop (𝓝 |V|) := by
      have hm := hwlo.abs.max hwhi.abs
      rw [max_self] at hm
      exact hm.congr fun r => by simp [boxMaxAbs]
    cases rest with
    | nil =>
      refine ⟨fun _ => v,
        fun r => boxDistZero (evalSparseBox (sparseWronskian v p q) (mvShellBoxes r)),
        fun r => boxMaxAbs (evalSparseBox (sparseWronskian v p q) (mvShellBoxes r)),
        fun r => rfl, hd_v, hm_v⟩
    | cons u us =>
      obtain ⟨axR, dR, mR, hscanR, hdR_tend, hmR_tend⟩ := ih (List.cons_ne_nil u us)
      refine ⟨fun r =>
          if boxDistZero (evalSparseBox (sparseWronskian v p q) (mvShellBoxes r)) < dR r
          then axR r else v,
        fun r => max (boxDistZero (evalSparseBox (sparseWronskian v p q) (mvShellBoxes r))) (dR r),
        fun r => max (boxMaxAbs (evalSparseBox (sparseWronskian v p q) (mvShellBoxes r))) (mR r),
        fun r => ?_, ?_, ?_⟩
      · unfold scanWronskians
        dsimp only
        rw [hscanR r]
      · exact (hd_v.max hdR_tend).congr fun r => by push_cast; rfl
      · exact (hm_v.max hmR_tend).congr fun r => by push_cast; rfl

/-- **Level (c): Unconditional Termination of `mvCertifyAtShell` & `mvSearchCertUpTo`.**
For ANY sparse rational expression `(p, q) : SparsePoly × SparsePoly` whose denominator is
nonzero at `mvFieldW` and which has at least one nonvanishing partial Wronskian at `mvFieldW`,
there exists a shell `rL : ℕ` where `mvCertifyAtShell p q rL` succeeds (`some (axL, cL, CL)`)
and `(mvSearchCertUpTo p q rL).isSome = true`. -/
theorem mvField_sparse_certify_terminates (p q : SparsePoly)
    (hqW : evalSparseR q mvFieldW ≠ 0)
    (hW_ex : ∃ lbl_star : ℕ, evalSparseR (sparseWronskian lbl_star p q) mvFieldW ≠ 0) :
    ∃ (rL axL : ℕ) (cL CL : ℚ),
      mvCertifyAtShell p q rL = some (axL, cL, CL) ∧
      (mvSearchCertUpTo p q rL).isSome = true := by
  obtain ⟨lbl_star, hW_star⟩ := hW_ex
  have hmem_star : lbl_star ∈ activeVars p q := wronskian_ne_zero_mem_activeVars hW_star
  let vars := activeVars p q
  have hvars_ne : vars ≠ [] := fun hnil => by
    change lbl_star ∈ vars at hmem_star
    rw [hnil] at hmem_star
    cases hmem_star
  obtain ⟨hqlo, hqhi⟩ := evalSparseBox_tendsto q
    (env := mvFieldW) (boxes := mvShellBoxes)
    (fun u _ => (mvShellBoxes_tendsto u).1)
    (fun u _ => (mvShellBoxes_tendsto u).2)
  obtain ⟨axSeq, distSeq, maxSeq, hscan, hdist_tend, hmax_tend⟩ :=
    scanWronskians_tendsto p q vars hvars_ne
  let Qabs := |evalSparseR q mvFieldW|
  have hQabs_pos : 0 < Qabs := abs_pos.mpr hqW
  let Wmax := listWronskianMax p q mvFieldW vars
  have hWmax_pos : 0 < Wmax :=
    lt_of_lt_of_le (abs_pos.mpr hW_star) (le_listWronskianMax p q mvFieldW hmem_star)
  let Lstar := Wmax / Qabs ^ 2
  have hLstar_pos : 0 < Lstar := div_pos hWmax_pos (sq_pos_of_pos hQabs_pos)
  have hev_q : ∃ (dSeq DSeq : ℕ → ℚ),
      (∀ᶠ r in atTop, signedBounds (evalSparseBox q (mvShellBoxes r)) = some (dSeq r, DSeq r)) ∧
      Tendsto (fun r => (dSeq r : ℝ)) atTop (𝓝 Qabs) ∧
      Tendsto (fun r => (DSeq r : ℝ)) atTop (𝓝 Qabs) := by
    rcases lt_or_gt_of_ne hqW with hneg | hpos
    · refine ⟨fun r => -(evalSparseBox q (mvShellBoxes r)).2,
              fun r => -(evalSparseBox q (mvShellBoxes r)).1, ?_, ?_, ?_⟩
      · filter_upwards [hqhi.eventually (gt_mem_nhds hneg)] with r hr
        have hlt : (evalSparseBox q (mvShellBoxes r)).2 < 0 := by exact_mod_cast hr
        have hval := evalSparseBox_valid q (boxes := mvShellBoxes r)
          (fun _ _ => le_add_of_nonneg_right (tailQ_pos (Nat.pow_pos (by decide))).le)
        have hnot : ¬ (0 < (evalSparseBox q (mvShellBoxes r)).1) := by linarith
        simp [signedBounds, hnot, hlt]
      · have : Qabs = -evalSparseR q mvFieldW := abs_of_neg hneg
        rw [this]; simpa using hqhi.neg
      · have : Qabs = -evalSparseR q mvFieldW := abs_of_neg hneg
        rw [this]; simpa using hqlo.neg
    · refine ⟨fun r => (evalSparseBox q (mvShellBoxes r)).1,
              fun r => (evalSparseBox q (mvShellBoxes r)).2, ?_, ?_, ?_⟩
      · filter_upwards [hqlo.eventually (lt_mem_nhds hpos)] with r hr
        have hgt : 0 < (evalSparseBox q (mvShellBoxes r)).1 := by exact_mod_cast hr
        simp [signedBounds, hgt]
      · have : Qabs = evalSparseR q mvFieldW := abs_of_pos hpos
        rw [this]; exact hqlo
      · have : Qabs = evalSparseR q mvFieldW := abs_of_pos hpos
        rw [this]; exact hqhi
  obtain ⟨dSeq, DSeq, hsb_ev, hd_tend, hD_tend⟩ := hev_q
  have hQ2_ne : Qabs ^ 2 ≠ 0 := (sq_pos_of_pos hQabs_pos).ne'
  have hc_tend : Tendsto (fun r => ((distSeq r / (DSeq r) ^ 2 : ℚ) : ℝ)) atTop (𝓝 Lstar) := by
    exact (hdist_tend.div (hD_tend.pow 2) hQ2_ne).congr fun r => by push_cast; rfl
  have hC_tend : Tendsto (fun r => ((maxSeq r / (dSeq r) ^ 2 : ℚ) : ℝ)) atTop (𝓝 Lstar) := by
    exact (hmax_tend.div (hd_tend.pow 2) hQ2_ne).congr fun r => by push_cast; rfl
  have hdiff_tend : Tendsto (fun r =>
      2 * ((distSeq r / (DSeq r) ^ 2 : ℚ) : ℝ) - ((maxSeq r / (dSeq r) ^ 2 : ℚ) : ℝ))
      atTop (𝓝 Lstar) := by
    simpa [show 2 * Lstar - Lstar = Lstar by ring] using (hc_tend.const_mul 2).sub hC_tend
  obtain ⟨rL, ⟨hsb_rL, hc_rL⟩, h2c_rL⟩ :=
    ((hsb_ev.and (hc_tend.eventually (lt_mem_nhds hLstar_pos))).and
      (hdiff_tend.eventually (lt_mem_nhds hLstar_pos))).exists
  let cL : ℚ := distSeq rL / (DSeq rL) ^ 2
  let CL : ℚ := maxSeq rL / (dSeq rL) ^ 2
  have hcL_pos : 0 < cL := by exact_mod_cast hc_rL
  have hCL_le : CL ≤ 2 * cL := by
    have hR : (CL : ℝ) < 2 * (cL : ℝ) := by linarith
    exact_mod_cast hR.le
  have hcertL : mvCertifyAtShell p q rL = some (axSeq rL, cL, CL) := by
    unfold mvCertifyAtShell mvCertify
    dsimp only
    rw [hsb_rL, hscan rL]
    dsimp only
    rw [ite_eq_left ⟨hcL_pos, hCL_le⟩]
  exact ⟨rL, axSeq rL, cL, CL, hcertL, mvSearchCertUpTo_complete p q hcertL⟩

/-- **Level (d): Single-Selector Arbitrary-Dimension Rational-Field Exponent-Two Theorem.**
For EVERY `d : ℕ`, EVERY injective `ι : Fin d → ℕ`, and EVERY `P, Q : MvPolynomial (Fin d) ℚ`
with `Q ≠ 0` and `MvRatNonconstant P Q`:
1. `aeval (mvFieldW ∘ ι) Q ≠ 0` (definedness),
2. `ExponentAtMostTwo (P(W ∘ ι) / Q(W ∘ ι))`,
3. `Irrational (P(W ∘ ι) / Q(W ∘ ι))`, and
4. `IrrationalityExponentTwo (P(W ∘ ι) / Q(W ∘ ι))` (exact irrationality exponent `2`,
   combining `ExponentAtMostTwo` with `dirichlet_exponent_at_least_two`). -/
theorem mvField_mvRat_exponent {d : ℕ} {ι : Fin d → ℕ} (hι : Function.Injective ι)
    (P Q : MvPolynomial (Fin d) ℚ) (hQ : Q ≠ 0) (hW : MvRatNonconstant P Q) :
    MvPolynomial.aeval (fun k => mvFieldW (ι k)) Q ≠ 0 ∧
    ExponentAtMostTwo (MvPolynomial.aeval (fun k => mvFieldW (ι k)) P /
                       MvPolynomial.aeval (fun k => mvFieldW (ι k)) Q) ∧
    Irrational (MvPolynomial.aeval (fun k => mvFieldW (ι k)) P /
                MvPolynomial.aeval (fun k => mvFieldW (ι k)) Q) ∧
    IrrationalityExponentTwo (MvPolynomial.aeval (fun k => mvFieldW (ι k)) P /
                              MvPolynomial.aeval (fun k => mvFieldW (ι k)) Q) := by
  have hind := algebraicIndependent_iff.mp (mvField_algIndep ι hι)
  have haeval_ne (R : MvPolynomial (Fin d) ℚ) (hR : R ≠ 0) :
      MvPolynomial.aeval (fun k => mvFieldW (ι k)) R ≠ 0 :=
    fun hz => hR (hind R hz)
  have hQW : MvPolynomial.aeval (fun k => mvFieldW (ι k)) Q ≠ 0 := haeval_ne Q hQ
  obtain ⟨k, hkW⟩ := hW
  obtain ⟨L, p, q, hL, hp, hq, _⟩ := exists_sparsePolys_of_mvPolys ι P Q
  have hLR : (L : ℝ) ≠ 0 := by exact_mod_cast hL.ne'
  have hqW : evalSparseR q mvFieldW ≠ 0 := by
    rw [← aeval_sparseToMvNat, hq, map_mul, MvPolynomial.aeval_rename]
    have hLC : (MvPolynomial.aeval mvFieldW (MvPolynomial.C (L : ℚ))) ≠ 0 := by simp [hLR]
    exact mul_ne_zero hLC hQW
  have hWk_ne : evalSparseR (sparseWronskian (ι k) p q) mvFieldW ≠ 0 := by
    have hfac : MvPolynomial.pderiv (ι k) (sparseToMvNat p) * sparseToMvNat q -
        sparseToMvNat p * MvPolynomial.pderiv (ι k) (sparseToMvNat q) =
        MvPolynomial.C ((L : ℚ) ^ 2) *
          MvPolynomial.rename ι (MvPolynomial.pderiv k P * Q - P * MvPolynomial.pderiv k Q) := by
      rw [hp, hq, Derivation.leibniz, Derivation.leibniz, MvPolynomial.pderiv_C,
        pderiv_rename_of_injective hι k P, pderiv_rename_of_injective hι k Q, map_pow]
      simp only [smul_eq_mul, mul_zero, add_zero, map_sub, map_mul]
      ring
    rw [← aeval_sparseToMvNat, sparseToMvNat_sparseWronskian, hfac, map_mul,
      MvPolynomial.aeval_rename]
    have hL2 : (MvPolynomial.aeval mvFieldW (MvPolynomial.C ((L : ℚ) ^ 2))) ≠ 0 := by
      simp [pow_ne_zero 2 hLR]
    exact mul_ne_zero hL2 (haeval_ne _ hkW)
  obtain ⟨rL, axL, cL, CL, hcertL, _⟩ :=
    mvField_sparse_certify_terminates p q hqW ⟨ι k, hWk_ne⟩
  have heval : evalSparseRatR p q mvFieldW =
      MvPolynomial.aeval (fun j => mvFieldW (ι j)) P /
      MvPolynomial.aeval (fun j => mvFieldW (ι j)) Q := by
    unfold evalSparseRatR
    rw [← aeval_sparseToMvNat, ← aeval_sparseToMvNat, hp, hq, map_mul, map_mul,
      MvPolynomial.aeval_rename, MvPolynomial.aeval_rename]
    have hLcast : (MvPolynomial.aeval mvFieldW (MvPolynomial.C (L : ℚ))) = (L : ℝ) := by simp
    rw [hLcast]
    exact mul_div_mul_left _ _ hLR
  have hexp : ExponentAtMostTwo
      (MvPolynomial.aeval (fun j => mvFieldW (ι j)) P /
       MvPolynomial.aeval (fun j => mvFieldW (ι j)) Q) := by
    intro ε hε
    let i := encodeSparseExpr p q
    refine ⟨mvEffectiveOnset i (freshSpare (activeVars p q)) rL cL CL ε, fun a _ hq_ge => ?_⟩
    rw [← heval]
    exact mvField_certified_exponent_effective i rL (decodeSparseExpr_encodeSparseExpr p q)
      hcertL hε a hq_ge
  exact ⟨hQW, hexp, irrational_of_exponentAtMostTwo hexp,
    irrationalityExponentTwo_of_exponentAtMostTwo hexp⟩

theorem mvField_mvRat_exponent_of_not_const_mul {d : ℕ} {ι : Fin d → ℕ} (hι : Function.Injective ι)
    (P Q : MvPolynomial (Fin d) ℚ) (hQ : Q ≠ 0)
    (hnc : ∀ c : ℚ, P ≠ MvPolynomial.C c * Q) :
    MvPolynomial.aeval (fun k => mvFieldW (ι k)) Q ≠ 0 ∧
    ExponentAtMostTwo (MvPolynomial.aeval (fun k => mvFieldW (ι k)) P /
                       MvPolynomial.aeval (fun k => mvFieldW (ι k)) Q) ∧
    Irrational (MvPolynomial.aeval (fun k => mvFieldW (ι k)) P /
                MvPolynomial.aeval (fun k => mvFieldW (ι k)) Q) ∧
    IrrationalityExponentTwo (MvPolynomial.aeval (fun k => mvFieldW (ι k)) P /
                              MvPolynomial.aeval (fun k => mvFieldW (ι k)) Q) :=
  mvField_mvRat_exponent hι P Q hQ ((mvRatNonconstant_iff_not_const_mul P Q hQ).mpr hnc)

/-- **Master Single-Selector Uniform Finite-Dimensional Normal Field Theorem (Phase 92 Package E).**
On the ONE total computable guarded selector `mvFieldLabels : ℕ → ℕ` (independent of dimension `d`
and label injection `ι : Fin d → ℕ`):
1. Every class `i : ℕ` occurs infinitely often on odd slots and satisfies `0 < mvFieldW i`;
2. For EVERY `d : ℕ` and EVERY injective `ι : Fin d → ℕ`:
   - `AlgebraicIndependent ℚ (fun k : Fin d => mvFieldW (ι k))`;
   - Every nonconstant rational function `P / Q` over `ℚ` (`Q ≠ 0`, `∀ c : ℚ, P ≠ C c * Q`)
     is defined (`aeval (mvFieldW ∘ ι) Q ≠ 0`), normal in EVERY integer base `b ≥ 2`,
     irrational, and has exact irrationality exponent `2` (`ExponentAtMostTwo` +
     Dirichlet's `dirichlet_exponent_at_least_two`);
   - Every finite tuple `(P_0 / Q_0, ..., P_{m-1} / Q_{m-1})` (`∀ j, Q j ≠ 0`) is
     `JointUniform b` (`b ≥ 2`) **if and only if** no nonzero `ℤ`-linear combination is
     a constant rational function over `ℚ`;
3. Explicit closed-form effective exponent-2 bounds hold for 3-variable `W_0 * W_1 * W_2`
   and `(W_0 * W_2) / W_1` with dynamically computed fresh spare label `3`. -/
theorem mvField_main_theorem :
    (∀ i : ℕ, Set.Infinite {m | m % 2 = 1 ∧ mvFieldLabels m = i} ∧ 0 < mvFieldW i) ∧
    (∀ (d : ℕ) (ι : Fin d → ℕ), Function.Injective ι →
      AlgebraicIndependent ℚ (fun k : Fin d => mvFieldW (ι k))) ∧
    (∀ (d : ℕ) (ι : Fin d → ℕ), Function.Injective ι →
      ∀ P Q : MvPolynomial (Fin d) ℚ, Q ≠ 0 → (∀ c : ℚ, P ≠ MvPolynomial.C c * Q) →
        MvPolynomial.aeval (fun k => mvFieldW (ι k)) Q ≠ 0 ∧
        (∀ b : ℕ, 2 ≤ b → NormalIn b
          (MvPolynomial.aeval (fun k => mvFieldW (ι k)) P /
           MvPolynomial.aeval (fun k => mvFieldW (ι k)) Q)) ∧
        ExponentAtMostTwo
          (MvPolynomial.aeval (fun k => mvFieldW (ι k)) P /
           MvPolynomial.aeval (fun k => mvFieldW (ι k)) Q) ∧
        Irrational
          (MvPolynomial.aeval (fun k => mvFieldW (ι k)) P /
           MvPolynomial.aeval (fun k => mvFieldW (ι k)) Q) ∧
        IrrationalityExponentTwo
          (MvPolynomial.aeval (fun k => mvFieldW (ι k)) P /
           MvPolynomial.aeval (fun k => mvFieldW (ι k)) Q)) ∧
    (∀ (d m : ℕ) (ι : Fin d → ℕ), Function.Injective ι →
      ∀ (b : ℕ), 2 ≤ b →
      ∀ P Q : Fin m → MvPolynomial (Fin d) ℚ, (∀ j, Q j ≠ 0) →
        (JointUniform b (fun j : Fin m =>
          MvPolynomial.aeval (fun k => mvFieldW (ι k)) (P j) /
          MvPolynomial.aeval (fun k => mvFieldW (ι k)) (Q j)) ↔
         (∀ t : Fin m → ℤ, t ≠ 0 → ∀ c : ℚ,
          ∑ j : Fin m, MvPolynomial.C (t j : ℚ) * tupleClearedNum P Q j ≠
            MvPolynomial.C c * tupleClearedDen Q))) ∧
    (∀ ε : ℚ, 0 < ε → ∀ (a : ℤ) (q : ℕ),
      mvEffectiveOnset 3 3 1728 mvProd3_c0 mvProd3_C0 ε ≤ q →
      (1 : ℝ) / (q : ℝ) ^ (2 + (ε : ℝ)) <
        |(mvFieldW 0 * mvFieldW 1 * mvFieldW 2) - (a : ℝ) / (q : ℝ)|) ∧
    (∀ ε : ℚ, 0 < ε → ∀ (a : ℤ) (q : ℕ),
      mvEffectiveOnset 4 3 1728 mvQuot3_c0 mvQuot3_C0 ε ≤ q →
      (1 : ℝ) / (q : ℝ) ^ (2 + (ε : ℝ)) <
        |((mvFieldW 0 * mvFieldW 2) / mvFieldW 1) - (a : ℝ) / (q : ℝ)|) :=
  ⟨fun i => ⟨mvField_infinite_label i, mvFieldW_pos i⟩,
   fun _ ι hι => mvField_algIndep ι hι,
   fun _ _ hι P Q hQ hnc =>
     let hN := mvField_mvRat_normal_of_not_const_mul hι P Q hQ hnc
     let hE := mvField_mvRat_exponent_of_not_const_mul hι P Q hQ hnc
     ⟨hN.1, hN.2, hE.2.1, hE.2.2.1, hE.2.2.2⟩,
   fun _ _ _ hι b hb P Q hQ => mvField_mvRat_jointUniform_iff hι b hb P Q hQ,
   fun _ hε a _ hq => mvProd3_exponent_effective hε a hq,
   fun _ hε a _ hq => mvQuot3_exponent_effective hε a hq⟩

/-! ### 3. Concrete Kernel-Verified Sanity Replays & Negative Controls -/

private lemma nat_sqrt_eq_mv {n k : ℕ} (h1 : k * k ≤ n) (h2 : n < (k + 1) * (k + 1)) :
    Nat.sqrt n = k := by
  have ha : k ≤ Nat.sqrt n := Nat.le_sqrt.mpr h1
  have hb : ¬ (k + 1 ≤ Nat.sqrt n) := fun h => not_le_of_gt h2 (Nat.le_sqrt.mp h)
  omega

private lemma blockChildSums_lt {w : ℕ} (S : ℕ → ℚ) (m : ℕ) (perm : Equiv.Perm (Fin w))
    (lbl : ℕ) (h : lbl < w) :
    blockChildSums S m perm lbl = S lbl + weightQ (m + 2 * (perm ⟨lbl, h⟩).val) := by
  simp only [blockChildSums, dite_eq_left h]

/-- **Replay 1 (3-Variable Product `W_0 W_1 W_2` & Quotient `(W_0 W_2) / W_1` with Dynamic `freshSpare = 3`).**
1. Prefix & dynamic spare: `mvFieldLabels 1 = 0`, `mvFieldApproximate 0 3 = 56/81`,
   `freshSpare (activeVars mvExprProd3.1 mvExprProd3.2) = 3`,
   `freshSpare (activeVars mvExprQuot3.1 mvExprQuot3.2) = 3`;
2. Both `W_0 * W_1 * W_2` and `(W_0 * W_2) / W_1` are normal in every base `b ≥ 2` and have
   `IrrationalityExponentTwo`;
3. Direct guard execution on `mvExprQuot3` (`(x_0 * x_2) / x_1`, `decodeSparseExpr 4`) at
   `m = 5, w = 4` (`S 0 = 2/3, S 2 = 2/3, S 1 = (2/3 + a_11)(2/3 + a_9) - a_5`) with
   dynamically computed `spare = 3`:
   - `mvCertify mvExprQuot3.1 mvExprQuot3.2` succeeds (`isSome = true`) and selects **`axis = 1`**
     (whose partial Wronskian `H_1 = -x_0 x_2 < 0` is strictly negative!);
   - Branch 0 (`mvCand0` with `axis = 1, spare = 3`) places `(0, 1, 2, 3)` at slots `(11, 5, 9, 7)`,
     hitting the integer threat `1` (`evalSparseRatQ = 1`, `distBox 1 B0 = 0`);
   - `findThreat` locates `some 1`, and `mvGuardDecision` returns `true` (`mvCand1`), keeping
     both non-axis active variables `0` and `2` fixed at slots `11` and `9` while swapping
     `(1, 3)` between slots `(5, 7)`, achieving strict rational avoidance `guardMargin c 5 < distBox 1 B1`! -/
theorem replay_three_var_prod_and_quot_spare3 :
    let p := mvExprQuot3.1
    let q := mvExprQuot3.2
    let S1_val : ℚ := (2 / 3 + weightQ 11) * (2 / 3 + weightQ 9) - weightQ 5
    let S : ℕ → ℚ := fun i => if i = 0 then 2 / 3 else if i = 1 then S1_val else if i = 2 then 2 / 3 else 0
    let boxes : ℕ → Box := fun i => (S i, S i + tailQ 5)
    let hw4 : 2 ≤ 4 := by decide
    let ax : Fin 4 := ⟨1, by decide⟩
    let sp : Fin 4 := ⟨3, by decide⟩
    mvFieldLabels 1 = 0 ∧
    mvFieldApproximate 0 3 = 56 / 81 ∧
    freshSpare (activeVars mvExprProd3.1 mvExprProd3.2) = 3 ∧
    freshSpare (activeVars p q) = 3 ∧
    (∀ b : ℕ, 2 ≤ b → NormalIn b (mvFieldW 0 * mvFieldW 1 * mvFieldW 2)) ∧
    (∀ b : ℕ, 2 ≤ b → NormalIn b ((mvFieldW 0 * mvFieldW 2) / mvFieldW 1)) ∧
    IrrationalityExponentTwo (mvFieldW 0 * mvFieldW 1 * mvFieldW 2) ∧
    IrrationalityExponentTwo ((mvFieldW 0 * mvFieldW 2) / mvFieldW 1) ∧
    (evalSparseBox (sparseWronskian 1 p q) boxes).2 < 0 ∧
    evalSparseRatQ p q (blockChildSums S 5 (mvCand0 hw4 ax sp)) = 1 ∧
    ∃ c C : ℚ,
      mvCertify p q boxes = some (1, c, C) ∧
      findThreat ((mvParentImg p q S 5 C).1 - guardMargin c 5)
        ((mvParentImg p q S 5 C).2 + guardMargin c 5) (fieldCap C 5) = some 1 ∧
      mvGuardDecision p q S 5 hw4 ax sp c C = true ∧
      guardMargin c 5 <
        distBox 1 (mvChildImg p q (blockChildSums S 5 (mvCand1 hw4 ax sp)) 5 4 C) ∧
      distBox 1 (mvChildImg p q (blockChildSums S 5 (mvCand0 hw4 ax sp)) 5 4 C) = 0 := by
  dsimp only
  let p := mvExprQuot3.1
  let q := mvExprQuot3.2
  let S1_val : ℚ := (2 / 3 + weightQ 11) * (2 / 3 + weightQ 9) - weightQ 5
  let S : ℕ → ℚ := fun i => if i = 0 then 2 / 3 else if i = 1 then S1_val else if i = 2 then 2 / 3 else 0
  let boxes : ℕ → Box := fun i => (S i, S i + tailQ 5)
  let hw4 : 2 ≤ 4 := by decide
  let ax : Fin 4 := ⟨1, by decide⟩
  let sp : Fin 4 := ⟨3, by decide⟩
  have h1 : mvFieldLabels 1 = 0 := mvFieldLabels_one
  have h3 : mvFieldLabels 3 = 0 := mvFieldLabels_eq_zero_of_lt_pow216
    (lt_of_lt_of_le (by decide : 3 < 3 ^ 2) (Nat.pow_le_pow_right (by decide) (by decide)))
  have hap0 : mvFieldApproximate 0 3 = 56 / 81 := by
    norm_num [mvFieldApproximate, partialQFor, sum_range_succ, singleLabel, h1, h3]
  have hid_inj : Function.Injective (fun k : Fin 3 => k.val) := fun _ _ => Fin.ext
  let X0 : MvPolynomial (Fin 3) ℚ := MvPolynomial.X 0
  let X1 : MvPolynomial (Fin 3) ℚ := MvPolynomial.X 1
  let X2 : MvPolynomial (Fin 3) ℚ := MvPolynomial.X 2
  have hnc_prod : MvRatNonconstant (X0 * X1 * X2) 1 := by
    refine ⟨0, fun h => ?_⟩
    have hp := congrArg (MvPolynomial.eval ![(1 : ℚ), 1, 1]) h
    simp [X0, X1, X2] at hp
  have hX1_ne : X1 ≠ 0 := by
    intro h
    have hp := congrArg (MvPolynomial.eval ![(0 : ℚ), 1, 0]) h
    norm_num [X1] at hp
  have hnc_quot : MvRatNonconstant (X0 * X2) X1 := by
    refine ⟨0, fun h => ?_⟩
    have hp := congrArg (MvPolynomial.eval ![(1 : ℚ), 1, 1]) h
    simp [X0, X1, X2] at hp
  have hprod_norm : ∀ b : ℕ, 2 ≤ b → NormalIn b (mvFieldW 0 * mvFieldW 1 * mvFieldW 2) := by
    intro b hb
    have hn := (mvField_mvRat_normal hid_inj (X0 * X1 * X2) 1 one_ne_zero hnc_prod).2 b hb
    simpa [X0, X1, X2] using hn
  have hquot_norm : ∀ b : ℕ, 2 ≤ b → NormalIn b ((mvFieldW 0 * mvFieldW 2) / mvFieldW 1) := by
    intro b hb
    have hn := (mvField_mvRat_normal hid_inj (X0 * X2) X1 hX1_ne hnc_quot).2 b hb
    simpa [X0, X1, X2] using hn
  have hprod_exp : IrrationalityExponentTwo (mvFieldW 0 * mvFieldW 1 * mvFieldW 2) :=
    irrationalityExponentTwo_of_exponentAtMostTwo
      (fun ε hε => ⟨mvEffectiveOnset 3 3 1728 mvProd3_c0 mvProd3_C0 ε,
        fun a _ hq => mvProd3_exponent_effective hε a hq⟩)
  have hquot_exp : IrrationalityExponentTwo ((mvFieldW 0 * mvFieldW 2) / mvFieldW 1) :=
    irrationalityExponentTwo_of_exponentAtMostTwo
      (fun ε hε => ⟨mvEffectiveOnset 4 3 1728 mvQuot3_c0 mvQuot3_C0 ε,
        fun a _ hq => mvQuot3_exponent_effective hε a hq⟩)
  have hw1_neg : (evalSparseBox (sparseWronskian 1 p q) boxes).2 < 0 := by
    have hw1_poly : sparseWronskian 1 p q = [(-1, [0, 2])] := by decide
    rw [hw1_poly]
    norm_num [boxes, S, S1_val, evalSparseBox, evalMonomBox, evalVarsBox,
      boxAdd, boxMul, tailQ, weightQ]
  have hp0_0 : (mvCand0 hw4 ax sp ⟨0, by decide⟩).val = 3 := by decide
  have hp0_1 : (mvCand0 hw4 ax sp ⟨1, by decide⟩).val = 0 := by decide
  have hp0_2 : (mvCand0 hw4 ax sp ⟨2, by decide⟩).val = 2 := by decide
  have hp1_0 : (mvCand1 hw4 ax sp ⟨0, by decide⟩).val = 3 := by decide
  have hp1_1 : (mvCand1 hw4 ax sp ⟨1, by decide⟩).val = 1 := by decide
  have hp1_2 : (mvCand1 hw4 ax sp ⟨2, by decide⟩).val = 2 := by decide
  have hb0_hit : evalSparseRatQ p q (blockChildSums S 5 (mvCand0 hw4 ax sp)) = 1 := by
    have hev : evalSparseRatQ p q (blockChildSums S 5 (mvCand0 hw4 ax sp)) =
        (blockChildSums S 5 (mvCand0 hw4 ax sp) 0 * blockChildSums S 5 (mvCand0 hw4 ax sp) 2) /
        blockChildSums S 5 (mvCand0 hw4 ax sp) 1 := by
      simp only [evalSparseRatQ, evalSparseQ, evalMonomQ, p, q, mvExprQuot3,
        List.map_cons, List.map_nil, List.prod_cons, List.prod_nil,
        List.sum_cons, List.sum_nil]
      ring
    rw [hev,
      blockChildSums_lt S 5 _ 0 (by decide),
      blockChildSums_lt S 5 _ 2 (by decide),
      blockChildSums_lt S 5 _ 1 (by decide),
      hp0_0, hp0_2, hp0_1]
    norm_num [S, S1_val, weightQ]
  let c_val : ℚ := (4 / 9 : ℚ) / (S1_val + tailQ 5) ^ 2
  let C_val : ℚ := (2 / 3 + tailQ 5) ^ 2 / S1_val ^ 2
  have hcert : mvCertify p q boxes = some (1, c_val, C_val) := by
    have hvars : activeVars p q = [0, 2, 1] := by decide
    have hw0_poly : sparseWronskian 0 p q = [(1, [2, 1])] := by decide
    have hw2_poly : sparseWronskian 2 p q = [(1, [0, 1])] := by decide
    have hw1_poly : sparseWronskian 1 p q = [(-1, [0, 2])] := by decide
    unfold mvCertify
    dsimp only
    rw [hvars]
    simp only [scanWronskians, hw0_poly, hw2_poly, hw1_poly]
    norm_num [p, q, mvExprQuot3, boxes, S, S1_val, c_val, C_val, evalSparseBox, evalMonomBox,
      evalVarsBox, boxAdd, boxMul, signedBounds, boxDistZero, boxMaxAbs, tailQ, weightQ]
  have hcap_pos : 1 ≤ fieldCap C_val 5 := by
    unfold fieldCap
    refine Nat.le_sqrt.mpr (Nat.le_floor ?_)
    norm_num [C_val, S1_val, fieldScale, tailQ, weightQ]
  obtain ⟨k_cap, hk_cap⟩ : ∃ k, fieldCap C_val 5 = k + 1 := ⟨fieldCap C_val 5 - 1, by omega⟩
  have hfind : findThreat ((mvParentImg p q S 5 C_val).1 - guardMargin c_val 5)
      ((mvParentImg p q S 5 C_val).2 + guardMargin c_val 5) (fieldCap C_val 5) = some 1 := by
    rw [hk_cap]
    unfold findThreat
    rw [List.range_succ_eq_map, List.findSome?_cons]
    have hlo : ⌈((mvParentImg p q S 5 C_val).1 - guardMargin c_val 5) * ((0 + 1 : ℕ) : ℚ)⌉ = 1 := by
      rw [Int.ceil_eq_iff]
      norm_num [p, q, mvExprQuot3, mvParentImg, evalSparseRatQ, evalSparseQ, evalMonomQ,
        S, S1_val, c_val, C_val, guardMargin, tailQ, weightQ]
    have hhi : ⌊((mvParentImg p q S 5 C_val).2 + guardMargin c_val 5) * ((0 + 1 : ℕ) : ℚ)⌋ = 1 := by
      rw [Int.floor_eq_iff]
      norm_num [p, q, mvExprQuot3, mvParentImg, evalSparseRatQ, evalSparseQ, evalMonomQ,
        S, S1_val, c_val, C_val, guardMargin, tailQ, weightQ]
    dsimp only
    rw [hlo, hhi]
    norm_num
  have hd0 : distBox 1 (mvChildImg p q (blockChildSums S 5 (mvCand0 hw4 ax sp)) 5 4 C_val) = 0 := by
    unfold distBox mvChildImg
    dsimp only
    rw [hb0_hit]
    norm_num [C_val, S1_val, tailQ, weightQ]
  have hd1 : guardMargin c_val 5 <
      distBox 1 (mvChildImg p q (blockChildSums S 5 (mvCand1 hw4 ax sp)) 5 4 C_val) := by
    have hev1 : evalSparseRatQ p q (blockChildSums S 5 (mvCand1 hw4 ax sp)) =
        ((2 / 3 + weightQ 11) * (2 / 3 + weightQ 9)) / (S1_val + weightQ 7) := by
      have hev : evalSparseRatQ p q (blockChildSums S 5 (mvCand1 hw4 ax sp)) =
          (blockChildSums S 5 (mvCand1 hw4 ax sp) 0 * blockChildSums S 5 (mvCand1 hw4 ax sp) 2) /
          blockChildSums S 5 (mvCand1 hw4 ax sp) 1 := by
        simp only [evalSparseRatQ, evalSparseQ, evalMonomQ, p, q, mvExprQuot3,
          List.map_cons, List.map_nil, List.prod_cons, List.prod_nil,
          List.sum_cons, List.sum_nil]
        ring
      rw [hev,
        blockChildSums_lt S 5 _ 0 (by decide),
        blockChildSums_lt S 5 _ 2 (by decide),
        blockChildSums_lt S 5 _ 1 (by decide),
        hp1_0, hp1_2, hp1_1]
      norm_num [S]
    unfold distBox mvChildImg
    dsimp only
    rw [hev1]
    norm_num [S1_val, c_val, C_val, guardMargin, tailQ, weightQ]
  have hdec : mvGuardDecision p q S 5 hw4 ax sp c_val C_val = true := by
    unfold mvGuardDecision
    dsimp only
    rw [hfind]
    dsimp only [chooseBranch]
    rw [hd0]
    exact decide_eq_true (lt_trans (by norm_num [c_val, S1_val, guardMargin, tailQ, weightQ]) hd1)
  exact ⟨h1, hap0, by decide, by decide, hprod_norm, hquot_norm, hprod_exp, hquot_exp,
    hw1_neg, hb0_hit, ⟨c_val, C_val, hcert, hfind, hdec, hd1, hd0⟩⟩

/-- **Replay 2 (Nonconsecutive Label Injection `ι = ![1, 4, 7]` with Dynamic `freshSpare = 8`).**
1. `(mvFieldW 1, mvFieldW 4, mvFieldW 7)` are algebraically independent over `ℚ`;
2. `(mvFieldW 1 * mvFieldW 7) / mvFieldW 4` is defined (`mvFieldW 4 ≠ 0`), normal in EVERY
   integer base `b ≥ 2`, irrational, and has `IrrationalityExponentTwo`;
3. For `p147 = [(1, [1, 7])]`, `q147 = [(1, [4])]`, `activeVars p147 q147 = [1, 7, 4]`,
   the dynamically computed spare label is `freshSpare [1, 7, 4] = 8` (`8 ∉ [1, 7, 4]`),
   and `mvCertify` at `m = 3` (`S 1 = 2/3, S 4 = 1/2, S 7 = 2/3`) returns
   `some (4, 576 / 361, 625 / 324)` (selecting `axis = 4` with signed negative derivative). -/
theorem replay_nonconsecutive_injection_1_4_7 :
    let ι : Fin 3 → ℕ := ![1, 4, 7]
    let p147 : SparsePoly := [(1, [1, 7])]
    let q147 : SparsePoly := [(1, [4])]
    let S : ℕ → ℚ := fun i => if i = 1 then 2 / 3 else if i = 4 then 1 / 2 else if i = 7 then 2 / 3 else 0
    Function.Injective ι ∧
    AlgebraicIndependent ℚ (fun k : Fin 3 => mvFieldW (ι k)) ∧
    mvFieldW 4 ≠ 0 ∧
    (∀ b : ℕ, 2 ≤ b → NormalIn b ((mvFieldW 1 * mvFieldW 7) / mvFieldW 4)) ∧
    Irrational ((mvFieldW 1 * mvFieldW 7) / mvFieldW 4) ∧
    IrrationalityExponentTwo ((mvFieldW 1 * mvFieldW 7) / mvFieldW 4) ∧
    activeVars p147 q147 = [1, 7, 4] ∧
    freshSpare (activeVars p147 q147) = 8 ∧
    mvCertify p147 q147 (fun i => (S i, S i + tailQ 3)) = some (4, 576 / 361, 625 / 324) := by
  dsimp only
  let ι : Fin 3 → ℕ := ![1, 4, 7]
  let p147 : SparsePoly := [(1, [1, 7])]
  let q147 : SparsePoly := [(1, [4])]
  let S : ℕ → ℚ := fun i => if i = 1 then 2 / 3 else if i = 4 then 1 / 2 else if i = 7 then 2 / 3 else 0
  have hι : Function.Injective ι := by
    intro i j hij
    fin_cases i <;> fin_cases j <;> simp [ι] at hij ⊢
  let X0 : MvPolynomial (Fin 3) ℚ := MvPolynomial.X 0
  let X1 : MvPolynomial (Fin 3) ℚ := MvPolynomial.X 1
  let X2 : MvPolynomial (Fin 3) ℚ := MvPolynomial.X 2
  have hX1_ne : X1 ≠ 0 := by
    intro h
    have hp := congrArg (MvPolynomial.eval ![(0 : ℚ), 1, 0]) h
    norm_num [X1] at hp
  have hnc : MvRatNonconstant (X0 * X2) X1 := by
    refine ⟨0, fun h => ?_⟩
    have hp := congrArg (MvPolynomial.eval ![(1 : ℚ), 1, 1]) h
    simp [X0, X1, X2] at hp
  have hN := mvField_mvRat_normal hι (X0 * X2) X1 hX1_ne hnc
  have hE := mvField_mvRat_exponent hι (X0 * X2) X1 hX1_ne hnc
  have hevalP : MvPolynomial.aeval (fun k => mvFieldW (ι k)) (X0 * X2) =
      mvFieldW 1 * mvFieldW 7 := by simp [X0, X2, ι]
  have hevalQ : MvPolynomial.aeval (fun k => mvFieldW (ι k)) X1 = mvFieldW 4 := by simp [X1, ι]
  rw [hevalP, hevalQ] at hN hE
  have hcert : mvCertify p147 q147 (fun i => (S i, S i + tailQ 3)) =
      some (4, 576 / 361, 625 / 324) := by
    have hvars : activeVars p147 q147 = [1, 7, 4] := by decide
    have hw1 : sparseWronskian 1 p147 q147 = [(1, [7, 4])] := by decide
    have hw7 : sparseWronskian 7 p147 q147 = [(1, [1, 4])] := by decide
    have hw4 : sparseWronskian 4 p147 q147 = [(-1, [1, 7])] := by decide
    unfold mvCertify
    dsimp only
    rw [hvars]
    simp only [scanWronskians, hw1, hw7, hw4]
    norm_num [p147, q147, S, evalSparseBox, evalMonomBox, evalVarsBox,
      boxAdd, boxMul, signedBounds, boxDistZero, boxMaxAbs, tailQ, weightQ]
  exact ⟨hι, mvField_algIndep ι hι, hN.1, hN.2, hE.2.2.1, hE.2.2.2,
    by decide, by decide, hcert⟩

/-- **Replay 3 (`d = 0` Empty Arity & Redundant / Cancelling Variables).**
1. At `d = 0` (`Fin.elim0 : Fin 0 → ℕ`): `AlgebraicIndependent ℚ (mvFieldW ∘ Fin.elim0)` holds,
   every 0-ary polynomial pair has `¬ MvRatNonconstant P Q`, and `mvCertify` declines constant
   sparse ratios;
2. At `d = 3` (`ι = Fin.val`) for `P = (X_0 + 1) X_2`, `Q = X_0 + 1` (`X_1` unused and `X_0 + 1`
   cancelling between `P` and `Q`): both `∂_0 (P/Q)` and `∂_1 (P/Q)` have identically zero
   Wronskians, yet `∂_2` is nonvanishing so `((W_0 + 1) W_2) / (W_0 + 1)` is normal in every
   base `b ≥ 2` with `IrrationalityExponentTwo`, and on `p_red = [(1, [0, 2]), (1, [2])]`,
   `q_red = [(1, [0]), (1, [])]` at `m = 5` (`S 0 = 2/3, S 2 = 1/3`), `0 ∈ Wronskian_0`
   (`boxDistZero = 0`) while `mvCertify` certifies along `axis = 2` with `freshSpare = 3`! -/
theorem replay_arity_zero_and_redundant_variable :
    let X0 : MvPolynomial (Fin 3) ℚ := MvPolynomial.X 0
    let X2 : MvPolynomial (Fin 3) ℚ := MvPolynomial.X 2
    let P : MvPolynomial (Fin 3) ℚ := (X0 + 1) * X2
    let Q : MvPolynomial (Fin 3) ℚ := X0 + 1
    let p_red : SparsePoly := [(1, [0, 2]), (1, [2])]
    let q_red : SparsePoly := [(1, [0]), (1, [])]
    let boxes : ℕ → Box := fun i =>
      if i = 0 then (2 / 3, 2 / 3 + tailQ 5)
      else if i = 2 then (1 / 3, 1 / 3 + tailQ 5) else (0, tailQ 5)
    AlgebraicIndependent ℚ (fun k : Fin 0 => mvFieldW (Fin.elim0 k)) ∧
    (∀ P0 Q0 : MvPolynomial (Fin 0) ℚ, ¬ MvRatNonconstant P0 Q0) ∧
    mvCertify (sparseConst 5) (sparseConst 2) boxes = none ∧
    MvPolynomial.pderiv 0 P * Q - P * MvPolynomial.pderiv 0 Q = 0 ∧
    MvPolynomial.pderiv 1 P * Q - P * MvPolynomial.pderiv 1 Q = 0 ∧
    (∀ b : ℕ, 2 ≤ b → NormalIn b (((mvFieldW 0 + 1) * mvFieldW 2) / (mvFieldW 0 + 1))) ∧
    IrrationalityExponentTwo (((mvFieldW 0 + 1) * mvFieldW 2) / (mvFieldW 0 + 1)) ∧
    freshSpare (activeVars p_red q_red) = 3 ∧
    boxDistZero (evalSparseBox (sparseWronskian 0 p_red q_red) boxes) = 0 ∧
    (mvCertify p_red q_red boxes).isSome = true := by
  dsimp only
  let X0 : MvPolynomial (Fin 3) ℚ := MvPolynomial.X 0
  let X2 : MvPolynomial (Fin 3) ℚ := MvPolynomial.X 2
  let P : MvPolynomial (Fin 3) ℚ := (X0 + 1) * X2
  let Q : MvPolynomial (Fin 3) ℚ := X0 + 1
  let p_red : SparsePoly := [(1, [0, 2]), (1, [2])]
  let q_red : SparsePoly := [(1, [0]), (1, [])]
  let boxes : ℕ → Box := fun i =>
    if i = 0 then (2 / 3, 2 / 3 + tailQ 5)
    else if i = 2 then (1 / 3, 1 / 3 + tailQ 5) else (0, tailQ 5)
  have h0_inj : Function.Injective (Fin.elim0 : Fin 0 → ℕ) := fun k => Fin.elim0 k
  have h0_alg : AlgebraicIndependent ℚ (fun k : Fin 0 => mvFieldW (Fin.elim0 k)) :=
    mvField_algIndep Fin.elim0 h0_inj
  have h0_nc : ∀ P0 Q0 : MvPolynomial (Fin 0) ℚ, ¬ MvRatNonconstant P0 Q0 := by
    rintro _ _ ⟨k, _⟩; exact Fin.elim0 k
  have hconst_none : mvCertify (sparseConst 5) (sparseConst 2) boxes = none := by
    have hv : activeVars (sparseConst 5) (sparseConst 2) = [] := by decide
    unfold mvCertify; dsimp only; rw [hv]
    cases signedBounds (evalSparseBox (sparseConst 2) boxes) <;> rfl
  have hd0_zero : MvPolynomial.pderiv 0 P * Q - P * MvPolynomial.pderiv 0 Q = 0 := by
    have h02 : (2 : Fin 3) ≠ 0 := by decide
    simp [P, Q, X0, X2, Derivation.leibniz, smul_eq_mul, MvPolynomial.pderiv_X_of_ne h02]
    ring
  have hd1_zero : MvPolynomial.pderiv 1 P * Q - P * MvPolynomial.pderiv 1 Q = 0 := by
    have h10 : (0 : Fin 3) ≠ 1 := by decide
    have h12 : (2 : Fin 3) ≠ 1 := by decide
    simp [P, Q, X0, X2, Derivation.leibniz, smul_eq_mul,
      MvPolynomial.pderiv_X_of_ne h10, MvPolynomial.pderiv_X_of_ne h12]
  have hQ_ne : Q ≠ 0 := by
    intro h
    have hp := congrArg (MvPolynomial.eval ![(0 : ℚ), 0, 0]) h
    norm_num [Q, X0] at hp
  have hnc_PQ : MvRatNonconstant P Q := by
    refine ⟨2, fun h => ?_⟩
    have hp := congrArg (MvPolynomial.eval ![(0 : ℚ), 0, 0]) h
    have h20 : (0 : Fin 3) ≠ 2 := by decide
    simp [P, Q, X0, X2, Derivation.leibniz, smul_eq_mul, MvPolynomial.pderiv_X_of_ne h20] at hp
  have hid_inj : Function.Injective (fun k : Fin 3 => k.val) := fun _ _ => Fin.ext
  have hN := mvField_mvRat_normal hid_inj P Q hQ_ne hnc_PQ
  have hE := mvField_mvRat_exponent hid_inj P Q hQ_ne hnc_PQ
  have hevP : MvPolynomial.aeval (fun k : Fin 3 => mvFieldW k.val) P =
      (mvFieldW 0 + 1) * mvFieldW 2 := by simp [P, X0, X2]
  have hevQ : MvPolynomial.aeval (fun k : Fin 3 => mvFieldW k.val) Q =
      mvFieldW 0 + 1 := by simp [Q, X0]
  rw [hevP, hevQ] at hN hE
  have hw0_dist : boxDistZero (evalSparseBox (sparseWronskian 0 p_red q_red) boxes) = 0 := by
    have hw0_p : sparseWronskian 0 p_red q_red =
        [(1, [2, 0]), (1, [2]), (-1, [0, 2]), (-1, [2])] := by decide
    rw [hw0_p]
    norm_num [boxes, evalSparseBox, evalMonomBox, evalVarsBox, boxAdd, boxMul,
      boxDistZero, tailQ, weightQ]
  have hcert_red : (mvCertify p_red q_red boxes).isSome = true := by
    have hv : activeVars p_red q_red = [0, 2] := by decide
    have hw0_p : sparseWronskian 0 p_red q_red =
        [(1, [2, 0]), (1, [2]), (-1, [0, 2]), (-1, [2])] := by decide
    have hw2_p : sparseWronskian 2 p_red q_red =
        [(1, [0, 0]), (1, [0]), (1, [0]), (1, [])] := by decide
    unfold mvCertify
    dsimp only
    rw [hv]
    simp only [scanWronskians, hw0_p, hw2_p]
    norm_num [p_red, q_red, boxes, evalSparseBox, evalMonomBox, evalVarsBox,
      boxAdd, boxMul, signedBounds, boxDistZero, boxMaxAbs, tailQ, weightQ]
  exact ⟨h0_alg, h0_nc, hconst_none, hd0_zero, hd1_zero, hN.2, hE.2.2.2,
    by decide, hw0_dist, hcert_red⟩

/-- **Replay 4 (Six Nontrivial Declined Guards → Greedy Fallback, plus Recovery).**
1. **Dynamic spare `3` unavailable at `r = 729` (`width 729 = 3 ≤ 3`) vs available at `r = 1728`**:
   Reserved slot `t = 7` (`trailingZeros 8 = 3`) schedules `mvExprProd3` (`W_0 W_1 W_2`,
   `freshSpare [0, 1, 2] = 3`); `slotOf 729 (rankOf 729 7) = some 7`, yet
   `mvOverride 729 past (rankOf 729 7) x729 = none` because `width 729 = 3`, whereas at
   `r = 1728`, `3 < width 1728` holds!
2. **Critical hyperplane**: `(x_0 - x_2)^2` declines at `m = 9, S 0 = 1/3, S 2 = 1/3 + U_9 / 2`.
3. **Gradient ratio violation (`C > 2c`) + recovery**: `(x_0 - x_2)^2` declines at
   `S 2 = 1/3 + 2 U_9` (`C = 3c > 2c`) and recovers (`isSome = true`) at `S 2 = 1/3 + 3 U_9`.
4. **Interior pole + recovery**: `x_0 / (15309 x_2 - 2)` declines when `x_2 = 2/15309` lies at
   the box endpoint (`m = 3`), and recovers (`isSome = true`) at `m = 5, S 2 = 2/15309 + a_3`.
5. **Nontrivial constant rational ratio**: `(-3 x_0 x_2) / (2 x_0 x_2)` has nonempty `activeVars = [0, 2]`
   and strictly positive denominator on `[1/4, 1/4 + U_3]^2`, yet declines (`none`). -/
theorem replay_nontrivial_declined_guards (past : ℕ → ℕ) (x729 : Path (P 729)) :
    let sqDiff : SparsePoly := [(1, [0, 0]), (-2, [0, 2]), (1, [2, 2])]
    let oneQ : SparsePoly := [(1, [])]
    let poleP : SparsePoly := [(1, [0])]
    let poleQ : SparsePoly := [(15309, [2]), (-2, [])]
    (slotOf 729 (rankOf 729 7) = some 7 ∧
     decodeSparseExpr (trailingZeros (7 + 1)) = mvExprProd3 ∧
     freshSpare (activeVars mvExprProd3.1 mvExprProd3.2) = 3 ∧
     mvOverride 729 past (rankOf 729 7) x729 = none ∧
     3 < width 1728) ∧
    mvCertify sqDiff oneQ
      (fun i => if i = 0 then (1 / 3, 1 / 3 + tailQ 3)
                else (1 / 3 + tailQ 3 / 2, 1 / 3 + tailQ 3 / 2 + tailQ 3)) = none ∧
    mvCertify sqDiff oneQ
      (fun i => if i = 0 then (1 / 3, 1 / 3 + tailQ 3)
                else (1 / 3 + 2 * tailQ 3, 1 / 3 + 3 * tailQ 3)) = none ∧
    (mvCertify sqDiff oneQ
      (fun i => if i = 0 then (1 / 3, 1 / 3 + tailQ 3)
                else (1 / 3 + 3 * tailQ 3, 1 / 3 + 4 * tailQ 3))).isSome = true ∧
    mvCertify poleP poleQ
      (fun i => if i = 0 then (1 / 3, 1 / 3 + tailQ 3)
                else (2 / 15309, 2 / 15309 + tailQ 3)) = none ∧
    (mvCertify poleP poleQ
      (fun i => if i = 0 then (1 / 3, 1 / 3 + tailQ 5)
                else (2 / 15309 + weightQ 3, 2 / 15309 + weightQ 3 + tailQ 5))).isSome = true ∧
    mvCertify [(-3, [0, 2])] [(2, [0, 2])]
      (fun _ => (1 / 4, 1 / 4 + tailQ 3)) = none := by
  dsimp only
  let sqDiff : SparsePoly := [(1, [0, 0]), (-2, [0, 2]), (1, [2, 2])]
  let oneQ : SparsePoly := [(1, [])]
  let poleP : SparsePoly := [(1, [0])]
  let poleQ : SparsePoly := [(15309, [2]), (-2, [])]
  have hslot : slotOf 729 (rankOf 729 7) = some 7 :=
    slotOf_rankOf (r := 729) (t := 7) (by decide) (by decide)
  have htz7 : trailingZeros (7 + 1) = 3 := by
    simpa using trailingZeros_mul_odd 3 0
  have hsp3 : freshSpare (activeVars mvExprProd3.1 mvExprProd3.2) = 3 := by decide
  have hw729_not : ¬ (3 < width 729) := by
    have hnr : Nat.nthRoot 3 729 < 10 := by
      by_contra hge
      have : 10 ^ 3 ≤ 729 := (Nat.le_nthRoot_iff (by decide : 3 ≠ 0)).mp (not_lt.mp hge)
      omega
    unfold width K
    omega
  have hov_gen : ∀ {r : ℕ} (past_r : ℕ → ℕ) (xr : Path (P r)),
      slotOf r (rankOf r 7) = some 7 → ¬ (3 < width r) →
      mvOverride r past_r (rankOf r 7) xr = none := by
    intro r past_r xr hsl hnw
    have hnot_sp : ¬ (freshSpare (activeVars (decodeSparseExpr (trailingZeros (7 + 1))).1
        (decodeSparseExpr (trailingZeros (7 + 1))).2) < width r) := by
      rw [htz7]
      change ¬ (freshSpare (activeVars mvExprProd3.1 mvExprProd3.2) < width r)
      rwa [hsp3]
    unfold mvOverride
    rw [hsl]
    exact dite_eq_right hnot_sp
  have hov729 : mvOverride 729 past (rankOf 729 7) x729 = none :=
    hov_gen past x729 hslot hw729_not
  have hw1728 : 3 < width 1728 := spare_lt_width_of_cube (spare := 3) (r := 1728) (by decide)
  have hv_sq : activeVars sqDiff oneQ = [0, 2] := by decide
  have hw0_sq : sparseWronskian 0 sqDiff oneQ =
      [(1, [0]), (1, [0]), (-2, [2])] := by decide
  have hw2_sq : sparseWronskian 2 sqDiff oneQ =
      [(-2, [0]), (1, [2]), (1, [2])] := by decide
  have hv_pole : activeVars poleP poleQ = [0, 2] := by decide
  have hw0_pole : sparseWronskian 0 poleP poleQ = [(15309, [2]), (-2, [])] := by decide
  have hw2_pole : sparseWronskian 2 poleP poleQ = [(-15309, [0])] := by decide
  let ratP : SparsePoly := [(-3, [0, 2])]
  let ratQ : SparsePoly := [(2, [0, 2])]
  have hv_rat : activeVars ratP ratQ = [0, 2] := by decide
  have hw0_rat : sparseWronskian 0 ratP ratQ =
      [(-6, [2, 0, 2]), (6, [0, 2, 2])] := by decide
  have hw2_rat : sparseWronskian 2 ratP ratQ =
      [(-6, [0, 0, 2]), (6, [0, 2, 0])] := by decide
  refine ⟨⟨hslot, by rw [htz7]; rfl, hsp3, hov729, hw1728⟩, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · let bA : ℕ → Box := fun i => if i = 0 then (1 / 3, 1 / 3 + tailQ 3)
        else (1 / 3 + tailQ 3 / 2, 1 / 3 + tailQ 3 / 2 + tailQ 3)
    have hqA : evalSparseBox oneQ bA = (1, 1) := by
      norm_num [oneQ, evalSparseBox, evalMonomBox, evalVarsBox, boxAdd, boxMul]
    have hw0A : evalSparseBox [(1, [0]), (1, [0]), (-2, [2])] bA = (-3 * tailQ 3, tailQ 3) := by
      norm_num [bA, evalSparseBox, evalMonomBox, evalVarsBox, boxAdd, boxMul, tailQ, weightQ]
    have hw2A : evalSparseBox [(-2, [0]), (1, [2]), (1, [2])] bA = (-tailQ 3, 3 * tailQ 3) := by
      norm_num [bA, evalSparseBox, evalMonomBox, evalVarsBox, boxAdd, boxMul, tailQ, weightQ]
    change mvCertify sqDiff oneQ bA = none
    unfold mvCertify; dsimp only; rw [hv_sq, hqA]; dsimp only [scanWronskians]
    rw [hw0_sq, hw2_sq, hw0A, hw2A]
    norm_num [signedBounds, boxDistZero, boxMaxAbs, tailQ, weightQ]
  · let bB : ℕ → Box := fun i => if i = 0 then (1 / 3, 1 / 3 + tailQ 3)
        else (1 / 3 + 2 * tailQ 3, 1 / 3 + 3 * tailQ 3)
    have hqB : evalSparseBox oneQ bB = (1, 1) := by
      norm_num [oneQ, evalSparseBox, evalMonomBox, evalVarsBox, boxAdd, boxMul]
    have hw0B : evalSparseBox [(1, [0]), (1, [0]), (-2, [2])] bB = (-6 * tailQ 3, -2 * tailQ 3) := by
      norm_num [bB, evalSparseBox, evalMonomBox, evalVarsBox, boxAdd, boxMul, tailQ, weightQ]
    have hw2B : evalSparseBox [(-2, [0]), (1, [2]), (1, [2])] bB = (2 * tailQ 3, 6 * tailQ 3) := by
      norm_num [bB, evalSparseBox, evalMonomBox, evalVarsBox, boxAdd, boxMul, tailQ, weightQ]
    change mvCertify sqDiff oneQ bB = none
    unfold mvCertify; dsimp only; rw [hv_sq, hqB]; dsimp only [scanWronskians]
    rw [hw0_sq, hw2_sq, hw0B, hw2B]
    norm_num [signedBounds, boxDistZero, boxMaxAbs, tailQ, weightQ]
  · let bC : ℕ → Box := fun i => if i = 0 then (1 / 3, 1 / 3 + tailQ 3)
        else (1 / 3 + 3 * tailQ 3, 1 / 3 + 4 * tailQ 3)
    have hqC : evalSparseBox oneQ bC = (1, 1) := by
      norm_num [oneQ, evalSparseBox, evalMonomBox, evalVarsBox, boxAdd, boxMul]
    have hw0C : evalSparseBox [(1, [0]), (1, [0]), (-2, [2])] bC = (-8 * tailQ 3, -4 * tailQ 3) := by
      norm_num [bC, evalSparseBox, evalMonomBox, evalVarsBox, boxAdd, boxMul, tailQ, weightQ]
    have hw2C : evalSparseBox [(-2, [0]), (1, [2]), (1, [2])] bC = (4 * tailQ 3, 8 * tailQ 3) := by
      norm_num [bC, evalSparseBox, evalMonomBox, evalVarsBox, boxAdd, boxMul, tailQ, weightQ]
    change (mvCertify sqDiff oneQ bC).isSome = true
    unfold mvCertify; dsimp only; rw [hv_sq, hqC]; dsimp only [scanWronskians]
    rw [hw0_sq, hw2_sq, hw0C, hw2C]
    norm_num [signedBounds, boxDistZero, boxMaxAbs, tailQ, weightQ]
  · let bP0 : ℕ → Box := fun i => if i = 0 then (1 / 3, 1 / 3 + tailQ 3)
        else (2 / 15309, 2 / 15309 + tailQ 3)
    have hqP0 : evalSparseBox poleQ bP0 = (0, 15309 * tailQ 3) := by
      norm_num [poleQ, bP0, evalSparseBox, evalMonomBox, evalVarsBox, boxAdd, boxMul, tailQ, weightQ]
    change mvCertify poleP poleQ bP0 = none
    unfold mvCertify; dsimp only; rw [hv_pole, hqP0]
    norm_num [signedBounds, tailQ, weightQ]
  · let bP : ℕ → Box := fun i => if i = 0 then (1 / 3, 1 / 3 + tailQ 5)
        else (2 / 15309 + weightQ 3, 2 / 15309 + weightQ 3 + tailQ 5)
    have hqP : evalSparseBox poleQ bP =
        (15309 * weightQ 3, 15309 * (weightQ 3 + tailQ 5)) := by
      norm_num [poleQ, bP, evalSparseBox, evalMonomBox, evalVarsBox, boxAdd, boxMul, tailQ, weightQ]
    have hw0P : evalSparseBox [(15309, [2]), (-2, [])] bP =
        (15309 * weightQ 3, 15309 * (weightQ 3 + tailQ 5)) := by
      norm_num [bP, evalSparseBox, evalMonomBox, evalVarsBox, boxAdd, boxMul, tailQ, weightQ]
    have hw2P : evalSparseBox [(-15309, [0])] bP =
        (-15309 * (1 / 3 + tailQ 5), -5103) := by
      norm_num [bP, evalSparseBox, evalMonomBox, evalVarsBox, boxAdd, boxMul, tailQ, weightQ]
    change (mvCertify poleP poleQ bP).isSome = true
    unfold mvCertify; dsimp only; rw [hv_pole, hqP]; dsimp only [scanWronskians]
    rw [hw0_pole, hw2_pole, hw0P, hw2P]
    norm_num [signedBounds, boxDistZero, boxMaxAbs, tailQ, weightQ]
  · let b3 : ℕ → Box := fun _ => (1 / 4, 1 / 4 + tailQ 3)
    have hmem_b3 : ∀ v, boxMem (1 / 4 : ℝ) (b3 v) :=
      fun _ => ⟨by norm_num [b3], by norm_num [b3, tailQ, weightQ]⟩
    have hdz0 : boxDistZero (evalSparseBox (sparseWronskian 0 ratP ratQ) b3) = 0 := by
      have hm := evalSparseBox_mem (sparseWronskian 0 ratP ratQ)
        (env := fun _ => (1 / 4 : ℝ)) (boxes := b3) (fun v _ => hmem_b3 v)
      have hz : evalSparseR (sparseWronskian 0 ratP ratQ) (fun _ => (1 / 4 : ℝ)) = 0 := by
        rw [hw0_rat]; norm_num [evalSparseR, evalMonomR]
      rw [hz] at hm
      have h1 : (evalSparseBox (sparseWronskian 0 ratP ratQ) b3).1 ≤ 0 := by exact_mod_cast hm.1
      have h2 : 0 ≤ (evalSparseBox (sparseWronskian 0 ratP ratQ) b3).2 := by exact_mod_cast hm.2
      exact le_antisymm (max_le (max_le h1 (by linarith)) le_rfl) (le_max_right _ _)
    have hdz2 : boxDistZero (evalSparseBox (sparseWronskian 2 ratP ratQ) b3) = 0 := by
      have hm := evalSparseBox_mem (sparseWronskian 2 ratP ratQ)
        (env := fun _ => (1 / 4 : ℝ)) (boxes := b3) (fun v _ => hmem_b3 v)
      have hz : evalSparseR (sparseWronskian 2 ratP ratQ) (fun _ => (1 / 4 : ℝ)) = 0 := by
        rw [hw2_rat]; norm_num [evalSparseR, evalMonomR]
      rw [hz] at hm
      have h1 : (evalSparseBox (sparseWronskian 2 ratP ratQ) b3).1 ≤ 0 := by exact_mod_cast hm.1
      have h2 : 0 ≤ (evalSparseBox (sparseWronskian 2 ratP ratQ) b3).2 := by exact_mod_cast hm.2
      exact le_antisymm (max_le (max_le h1 (by linarith)) le_rfl) (le_max_right _ _)
    change mvCertify ratP ratQ b3 = none
    unfold mvCertify; dsimp only; rw [hv_rat]; dsimp only [scanWronskians]
    rw [hdz0, hdz2, max_self]
    cases signedBounds (evalSparseBox ratQ b3) with
    | none => rfl
    | some qB =>
      rcases qB with ⟨d, D⟩
      dsimp only
      rw [zero_div]
      simp

/-- **Replay 5 (Arbitrary-Arity Inactive-Label Invariance + 3-Variable Certified Counterexample).**
1. Modifying a label stream arbitrarily among labels `≥ 3` leaves `evalSparseRatR mvExprQuot3.1 mvExprQuot3.2`
   strictly invariant (`evalSparseRatR_inactive_invariant`);
2. At `m = 3, w = 4` (`S 0 = 2/3, S 1 = 1/9, S 2 = 1/9`), for the certified 3-variable expression
   `R(x_0, x_1, x_2) = x_0 + x_1 + x_2 - (S 0 + S 1 + S 2 + a_3 + a_5 + a_7)`
   (`p3 = [(-70066, []), (76545, [0]), (76545, [1]), (76545, [2])]`, `q3 = [(76545, [])]`):
   - `mvCertify` succeeds with `some (0, 1, 1)` (`axis = 0, c = 1, C = 1`) and `freshSpare = 3`;
   - Dropping the inactive-label check and swapping `axis = 0` with **active** label `1`
     (`Equiv.refl (Fin 4)` vs `Equiv.swap 0 1`) yields `R = 0` on **BOTH** branches
     (`distBox 0 B_bad0 = 0 ∧ distBox 0 B_bad1 = 0`, zero separation!);
   - Swapping `axis = 0` with dynamically computed **inactive** label `3` (`mvCand0`/`mvCand1`
     with `ax = 0, sp = 3`) fixes active labels `1` and `2` at slots `7` and `9` and achieves
     strict rational avoidance `guardMargin 1 3 < distBox 0 B_chosen`! -/
theorem replay_inactive_label_invariance_and_counterexample :
    let S : ℕ → ℚ := fun i => if i = 0 then 2 / 3 else if i = 1 then 1 / 9 else if i = 2 then 1 / 9 else 0
    let p3 : SparsePoly := [(-70066, []), (76545, [0]), (76545, [1]), (76545, [2])]
    let q3 : SparsePoly := [(76545, [])]
    let hw4 : 2 ≤ 4 := by decide
    let ax0 : Fin 4 := ⟨0, by decide⟩
    let sp3 : Fin 4 := ⟨3, by decide⟩
    let bad0 : Equiv.Perm (Fin 4) := Equiv.refl (Fin 4)
    let bad1 : Equiv.Perm (Fin 4) := Equiv.swap ⟨0, by decide⟩ ⟨1, by decide⟩
    (∀ l₁ l₂ : ℕ → ℕ,
      (∀ v ∈ [0, 2, 1], ∀ m, m % 2 = 1 → (l₁ m = v ↔ l₂ m = v)) →
      evalSparseRatR mvExprQuot3.1 mvExprQuot3.2 (fun i => value l₁ (singleLabel i)) =
      evalSparseRatR mvExprQuot3.1 mvExprQuot3.2 (fun i => value l₂ (singleLabel i))) ∧
    freshSpare (activeVars p3 q3) = 3 ∧
    S 0 + S 1 + S 2 + weightQ 3 + weightQ 5 + weightQ 7 = 70066 / 76545 ∧
    mvCertify p3 q3 (fun i => (S i, S i + tailQ 3)) = some (0, 1, 1) ∧
    distBox 0 (mvChildImg p3 q3 (blockChildSums S 3 bad0) 3 4 1) = 0 ∧
    distBox 0 (mvChildImg p3 q3 (blockChildSums S 3 bad1) 3 4 1) = 0 ∧
    (let dec := mvGuardDecision p3 q3 S 3 hw4 ax0 sp3 1 1
     let perm := if dec then mvCand1 hw4 ax0 sp3 else mvCand0 hw4 ax0 sp3
     guardMargin 1 3 < distBox 0 (mvChildImg p3 q3 (blockChildSums S 3 perm) 3 4 1)) := by
  dsimp only
  let S : ℕ → ℚ := fun i => if i = 0 then 2 / 3 else if i = 1 then 1 / 9 else if i = 2 then 1 / 9 else 0
  let p3 : SparsePoly := [(-70066, []), (76545, [0]), (76545, [1]), (76545, [2])]
  let q3 : SparsePoly := [(76545, [])]
  let hw4 : 2 ≤ 4 := by decide
  let ax0 : Fin 4 := ⟨0, by decide⟩
  let sp3 : Fin 4 := ⟨3, by decide⟩
  let bad0 : Equiv.Perm (Fin 4) := Equiv.refl (Fin 4)
  let bad1 : Equiv.Perm (Fin 4) := Equiv.swap ⟨0, by decide⟩ ⟨1, by decide⟩
  have hinv : ∀ l₁ l₂ : ℕ → ℕ,
      (∀ v ∈ [0, 2, 1], ∀ m, m % 2 = 1 → (l₁ m = v ↔ l₂ m = v)) →
      evalSparseRatR mvExprQuot3.1 mvExprQuot3.2 (fun i => value l₁ (singleLabel i)) =
      evalSparseRatR mvExprQuot3.1 mvExprQuot3.2 (fun i => value l₂ (singleLabel i)) := by
    intro l₁ l₂ h
    have hv : activeVars mvExprQuot3.1 mvExprQuot3.2 = [0, 2, 1] := by decide
    exact evalSparseRatR_inactive_invariant mvExprQuot3.1 mvExprQuot3.2 (by rwa [hv])
  have hsum : S 0 + S 1 + S 2 + weightQ 3 + weightQ 5 + weightQ 7 = 70066 / 76545 := by
    norm_num [S, weightQ]
  have hcert : mvCertify p3 q3 (fun i => (S i, S i + tailQ 3)) = some (0, 1, 1) := by
    have hv : activeVars p3 q3 = [0, 1, 2] := by decide
    have hw0 : sparseWronskian 0 p3 q3 = [(5859137025, [])] := by decide
    have hw1 : sparseWronskian 1 p3 q3 = [(5859137025, [])] := by decide
    have hw2 : sparseWronskian 2 p3 q3 = [(5859137025, [])] := by decide
    unfold mvCertify
    dsimp only
    rw [hv]
    simp only [scanWronskians, hw0, hw1, hw2]
    norm_num [p3, q3, S, evalSparseBox, evalMonomBox, evalVarsBox, boxAdd, boxMul,
      signedBounds, boxDistZero, boxMaxAbs, tailQ, weightQ]
  have hev_p3 (Sk : ℕ → ℚ) :
      evalSparseRatQ p3 q3 Sk = (-70066 + 76545 * (Sk 0 + Sk 1 + Sk 2)) / 76545 := by
    simp only [evalSparseRatQ, evalSparseQ, evalMonomQ, p3, q3,
      List.map_cons, List.map_nil, List.prod_cons, List.prod_nil,
      List.sum_cons, List.sum_nil]
    ring
  have hb0_0 : (bad0 ⟨0, by decide⟩).val = 0 := by decide
  have hb0_1 : (bad0 ⟨1, by decide⟩).val = 1 := by decide
  have hb0_2 : (bad0 ⟨2, by decide⟩).val = 2 := by decide
  have hb1_0 : (bad1 ⟨0, by decide⟩).val = 1 := by decide
  have hb1_1 : (bad1 ⟨1, by decide⟩).val = 0 := by decide
  have hb1_2 : (bad1 ⟨2, by decide⟩).val = 2 := by decide
  have hd_bad0 : distBox 0 (mvChildImg p3 q3 (blockChildSums S 3 bad0) 3 4 1) = 0 := by
    unfold distBox mvChildImg
    dsimp only
    rw [hev_p3,
      blockChildSums_lt S 3 bad0 0 (by decide),
      blockChildSums_lt S 3 bad0 1 (by decide),
      blockChildSums_lt S 3 bad0 2 (by decide),
      hb0_0, hb0_1, hb0_2]
    norm_num [S, tailQ, weightQ]
  have hd_bad1 : distBox 0 (mvChildImg p3 q3 (blockChildSums S 3 bad1) 3 4 1) = 0 := by
    unfold distBox mvChildImg
    dsimp only
    rw [hev_p3,
      blockChildSums_lt S 3 bad1 0 (by decide),
      blockChildSums_lt S 3 bad1 1 (by decide),
      blockChildSums_lt S 3 bad1 2 (by decide),
      hb1_0, hb1_1, hb1_2]
    norm_num [S, tailQ, weightQ]
  have hcap : fieldCap 1 3 = 3 := by
    have hfl : ⌊(1 : ℚ) / (fieldScale 1 * weightQ 3)⌋₊ = 10 := by
      rw [Nat.floor_eq_iff (by norm_num [fieldScale, weightQ])]
      norm_num [fieldScale, weightQ]
    unfold fieldCap
    rw [hfl]
    exact nat_sqrt_eq_mv (by decide) (by decide)
  have hfind : findThreat ((mvParentImg p3 q3 S 3 1).1 - guardMargin 1 3)
      ((mvParentImg p3 q3 S 3 1).2 + guardMargin 1 3) (fieldCap 1 3) = some 0 := by
    rw [hcap]
    have hr3 : List.range 3 = [0, 1, 2] := by decide
    unfold findThreat
    rw [hr3, List.findSome?_cons]
    have hlo : ⌈((mvParentImg p3 q3 S 3 1).1 - guardMargin 1 3) * ((0 + 1 : ℕ) : ℚ)⌉ = 0 := by
      rw [Int.ceil_eq_iff]
      norm_num [p3, q3, mvParentImg, evalSparseRatQ, evalSparseQ, evalMonomQ,
        S, guardMargin, tailQ, weightQ]
    have hhi : ⌊((mvParentImg p3 q3 S 3 1).2 + guardMargin 1 3) * ((0 + 1 : ℕ) : ℚ)⌋ = 0 := by
      rw [Int.floor_eq_iff]
      norm_num [p3, q3, mvParentImg, evalSparseRatQ, evalSparseQ, evalMonomQ,
        S, guardMargin, tailQ, weightQ]
    dsimp only
    rw [hlo, hhi]
    norm_num
  have hc0_0 : (mvCand0 hw4 ax0 sp3 ⟨0, by decide⟩).val = 0 := by decide
  have hc0_1 : (mvCand0 hw4 ax0 sp3 ⟨1, by decide⟩).val = 3 := by decide
  have hc0_2 : (mvCand0 hw4 ax0 sp3 ⟨2, by decide⟩).val = 2 := by decide
  have hc1_0 : (mvCand1 hw4 ax0 sp3 ⟨0, by decide⟩).val = 1 := by decide
  have hc1_1 : (mvCand1 hw4 ax0 sp3 ⟨1, by decide⟩).val = 3 := by decide
  have hc1_2 : (mvCand1 hw4 ax0 sp3 ⟨2, by decide⟩).val = 2 := by decide
  have hev_c0 : evalSparseRatQ p3 q3 (blockChildSums S 3 (mvCand0 hw4 ax0 sp3)) =
      (-70066 + 76545 * ((2 / 3 + weightQ 3) + (1 / 9 + weightQ 9) + (1 / 9 + weightQ 7))) / 76545 := by
    rw [hev_p3,
      blockChildSums_lt S 3 _ 0 (by decide),
      blockChildSums_lt S 3 _ 1 (by decide),
      blockChildSums_lt S 3 _ 2 (by decide),
      hc0_0, hc0_1, hc0_2]
    norm_num [S]
  have hev_c1 : evalSparseRatQ p3 q3 (blockChildSums S 3 (mvCand1 hw4 ax0 sp3)) =
      (-70066 + 76545 * ((2 / 3 + weightQ 5) + (1 / 9 + weightQ 9) + (1 / 9 + weightQ 7))) / 76545 := by
    rw [hev_p3,
      blockChildSums_lt S 3 _ 0 (by decide),
      blockChildSums_lt S 3 _ 1 (by decide),
      blockChildSums_lt S 3 _ 2 (by decide),
      hc1_0, hc1_1, hc1_2]
    norm_num [S]
  have hgood : guardMargin 1 3 <
      distBox 0 (mvChildImg p3 q3
        (blockChildSums S 3
          (if mvGuardDecision p3 q3 S 3 hw4 ax0 sp3 1 1
           then mvCand1 hw4 ax0 sp3 else mvCand0 hw4 ax0 sp3)) 3 4 1) := by
    have hdec : mvGuardDecision p3 q3 S 3 hw4 ax0 sp3 1 1 = true := by
      unfold mvGuardDecision
      dsimp only
      rw [hfind]
      dsimp only [chooseBranch]
      refine decide_eq_true ?_
      unfold distBox mvChildImg
      dsimp only
      rw [hev_c0, hev_c1]
      norm_num [tailQ, weightQ]
    rw [hdec, ite_eq_left rfl]
    unfold distBox mvChildImg
    dsimp only
    rw [hev_c1]
    norm_num [guardMargin, tailQ, weightQ]
  exact ⟨hinv, by decide, hsum, hcert, hd_bad0, hd_bad1, hgood⟩

/-- **Replay 6 (Joint Character `iff` Positive & Negative Controls).**
1. The 3-variable 4-tuple `![W_0, W_1, W_0 * W_1 * W_2, (W_0 * W_2) / W_1]` satisfies
   `JointUniform b` in EVERY integer base `b ≥ 2`;
2. Both `W_0 / W_1` and `(W_0 + W_1) / W_1` are individually normal in every base `b ≥ 2`,
   yet their pair `![W_0 / W_1, (W_0 + W_1) / W_1]` satisfies a rational affine relation
   `1 * (W_0 / W_1) - 1 * ((W_0 + W_1) / W_1) = -1 ∈ ℚ` and therefore FAILS `JointUniform b`
   in EVERY integer base `b ≥ 2`! -/
theorem replay_joint_character_iff_control (b : ℕ) (hb : 2 ≤ b) :
    JointUniform b ![mvFieldW 0, mvFieldW 1, mvFieldW 0 * mvFieldW 1 * mvFieldW 2,
                     (mvFieldW 0 * mvFieldW 2) / mvFieldW 1] ∧
    NormalIn b (mvFieldW 0 / mvFieldW 1) ∧
    NormalIn b ((mvFieldW 0 + mvFieldW 1) / mvFieldW 1) ∧
    ¬ JointUniform b ![mvFieldW 0 / mvFieldW 1, (mvFieldW 0 + mvFieldW 1) / mvFieldW 1] := by
  have hid_inj : Function.Injective (fun k : Fin 3 => k.val) := fun _ _ => Fin.ext
  let X0 : MvPolynomial (Fin 3) ℚ := MvPolynomial.X 0
  let X1 : MvPolynomial (Fin 3) ℚ := MvPolynomial.X 1
  let X2 : MvPolynomial (Fin 3) ℚ := MvPolynomial.X 2
  have hX1_ne : X1 ≠ 0 := by
    intro h
    have hp := congrArg (MvPolynomial.eval ![(0 : ℚ), 1, 0]) h
    norm_num [X1] at hp
  -- Part 1: Positive 4-tuple
  let P4 : Fin 4 → MvPolynomial (Fin 3) ℚ := ![X0, X1, X0 * X1 * X2, X0 * X2]
  let Q4 : Fin 4 → MvPolynomial (Fin 3) ℚ := ![1, 1, 1, X1]
  have hQ4 : ∀ j : Fin 4, Q4 j ≠ 0 := by
    intro j; fin_cases j <;> simp [Q4, hX1_ne]
  have hcomb4 : ∀ t : Fin 4 → ℤ, t ≠ 0 → ∀ c : ℚ,
      ∑ j : Fin 4, MvPolynomial.C (t j : ℚ) * tupleClearedNum P4 Q4 j ≠
        MvPolynomial.C c * tupleClearedDen Q4 := by
    intro t ht c heq
    have hden : tupleClearedDen Q4 = X1 := by
      simp [tupleClearedDen, Fin.prod_univ_succ, Q4]
    have hn0 : tupleClearedNum P4 Q4 0 = X0 * X1 := by
      have her : (univ.erase (0 : Fin 4)) = {1, 2, 3} := by decide
      simp [tupleClearedNum, P4, Q4, her]
    have hn1 : tupleClearedNum P4 Q4 1 = X1 * X1 := by
      have her : (univ.erase (1 : Fin 4)) = {0, 2, 3} := by decide
      simp [tupleClearedNum, P4, Q4, her]
    have hn2 : tupleClearedNum P4 Q4 2 = X0 * X1 * X2 * X1 := by
      have her : (univ.erase (2 : Fin 4)) = {0, 1, 3} := by decide
      simp [tupleClearedNum, P4, Q4, her]
    have hn3 : tupleClearedNum P4 Q4 3 = X0 * X2 := by
      have her : (univ.erase (3 : Fin 4)) = {0, 1, 2} := by decide
      simp [tupleClearedNum, P4, Q4, her]
    rw [Fin.sum_univ_four, hn0, hn1, hn2, hn3, hden] at heq
    have e_t3 : (t 3 : ℚ) = 0 := by
      have hp := congrArg (MvPolynomial.eval ![(1 : ℚ), 0, 1]) heq
      simp [X0, X1, X2] at hp
      exact_mod_cast hp
    have e_1 : (t 1 : ℚ) = c := by
      have hp := congrArg (MvPolynomial.eval ![(0 : ℚ), 1, 0]) heq
      simp [X0, X1, X2] at hp; linarith
    have e_m1 : (t 1 : ℚ) = -c := by
      have hp := congrArg (MvPolynomial.eval ![(0 : ℚ), -1, 0]) heq
      simp [X0, X1, X2] at hp; linarith
    have e_t0 : (t 0 : ℚ) + (t 1 : ℚ) = c := by
      have hp := congrArg (MvPolynomial.eval ![(1 : ℚ), 1, 0]) heq
      simp [X0, X1, X2] at hp; linarith
    have e_t2 : (t 0 : ℚ) + (t 1 : ℚ) + (t 2 : ℚ) + (t 3 : ℚ) = c := by
      have hp := congrArg (MvPolynomial.eval ![(1 : ℚ), 1, 1]) heq
      simp [X0, X1, X2] at hp; linarith
    have ht1Q : (t 1 : ℚ) = 0 := by linarith
    have hc0 : c = 0 := by linarith
    have ht0Q : (t 0 : ℚ) = 0 := by linarith
    have ht2Q : (t 2 : ℚ) = 0 := by linarith
    apply ht
    funext j
    fin_cases j
    · exact_mod_cast ht0Q
    · exact_mod_cast ht1Q
    · exact_mod_cast ht2Q
    · exact_mod_cast e_t3
  have hju4 := (mvField_mvRat_jointUniform_iff hid_inj b hb P4 Q4 hQ4).mpr hcomb4
  have hfun4 : (fun j : Fin 4 =>
      MvPolynomial.aeval (fun k : Fin 3 => mvFieldW k.val) (P4 j) /
      MvPolynomial.aeval (fun k : Fin 3 => mvFieldW k.val) (Q4 j)) =
      ![mvFieldW 0, mvFieldW 1, mvFieldW 0 * mvFieldW 1 * mvFieldW 2,
        (mvFieldW 0 * mvFieldW 2) / mvFieldW 1] := by
    funext j
    fin_cases j <;> simp [P4, Q4, X0, X1, X2]
  rw [hfun4] at hju4
  -- Part 2: Individual normality + joint non-uniformity of `![W_0 / W_1, (W_0 + W_1) / W_1]`
  have hnc_q0 : MvRatNonconstant X0 X1 := by
    refine ⟨0, fun h => ?_⟩
    have hp := congrArg (MvPolynomial.eval ![(0 : ℚ), 1, 0]) h
    simp [X0, X1] at hp
  have hnc_q1 : MvRatNonconstant (X0 + X1) X1 := by
    refine ⟨0, fun h => ?_⟩
    have hp := congrArg (MvPolynomial.eval ![(0 : ℚ), 1, 0]) h
    simp [X0, X1] at hp
  have hn_q0 : NormalIn b (mvFieldW 0 / mvFieldW 1) := by
    have h := (mvField_mvRat_normal hid_inj X0 X1 hX1_ne hnc_q0).2 b hb
    simpa [X0, X1] using h
  have hn_q1 : NormalIn b ((mvFieldW 0 + mvFieldW 1) / mvFieldW 1) := by
    have h := (mvField_mvRat_normal hid_inj (X0 + X1) X1 hX1_ne hnc_q1).2 b hb
    simpa [X0, X1] using h
  have hnot_ju : ¬ JointUniform b ![mvFieldW 0 / mvFieldW 1, (mvFieldW 0 + mvFieldW 1) / mvFieldW 1] := by
    have hW1_ne : mvFieldW 1 ≠ 0 := (mvFieldW_pos 1).ne'
    let t : Fin 2 → ℤ := ![1, -1]
    have ht_ne : t ≠ 0 := fun h => by
      have := congrFun h 0
      norm_num [t] at this
    refine not_jointUniform_of_rat_comb (t := t) ht_ne (-1 : ℚ) ?_
    simp only [Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one, t]
    push_cast
    field_simp [hW1_ne]
    ring
  exact ⟨hju4, hn_q0, hn_q1, hnot_ju⟩

end NormalityChecker.Phase92Field
