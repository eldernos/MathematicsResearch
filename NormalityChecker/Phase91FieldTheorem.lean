module

public import NormalityChecker.Phase91FieldSpec
public import NormalityChecker.Phase90GuardTheorem

/-!
# Phase 91 Field Theorem: Unconditional Same-Selector Bivariate Field Normality and Exponent Two

Combines the bivariate rational score-tree budget (`Phase91FieldBudget`) and the
two-generator + inactive-spare-label rational guard bridge (`Phase91FieldBridge`) on
the SINGLE concrete computable multivariate selector `fieldLabels` (`Phase91FieldSpec`,
producing active generators `W_0 = fieldW 0`, `W_1 = fieldW 1`, inactive guard label
`W_2 = fieldW 2`, and infinitely many positive classes `fieldW i`, `i : ℕ`):

1. **Algebraic independence & bivariate rational-field normality on `(W_0, W_1)`**:
   - `AlgebraicIndependent ℚ ![fieldW 0, fieldW 1]`.
   - Every bivariate polynomial `P ∈ ℚ[x_0, x_1]` has `NormalIn b (P(W_0, W_1)) ↔ 0 < P.totalDegree`.
   - Every nonconstant bivariate rational function `P(W_0, W_1) / Q(W_0, W_1)` (`Q ≠ 0`,
     `BivNonconstant P Q`) is defined (`Q(W_0, W_1) ≠ 0`) and normal in EVERY base `b ≥ 2`.
   - In particular, `W_0 * W_1` and `W_0 / W_1` are normal in every base `b ≥ 2`, and
     the four-tuple `![W_0, W_1, W_0 * W_1, W_0 / W_1]` is jointly uniform and satisfies
     the simultaneous overlapping four-coordinate word-frequency law in every base `b ≥ 2`.
   - Univariate specialization `fieldW0_univariate_rational_normal` verifies that the
     split-row rational-pair test menu yields one-generator rational-function normality
     `P(W_0) / Q(W_0)` as well.

2. **Irrationality exponent two on the EXACT SAME `(W_0, W_1)`**:
   - Explicit closed-form computable onsets `fieldEffectiveOnset` for:
     - `W_0` (`fieldEffectiveOnset 0 729 1 1 ε`),
     - `W_1` (`fieldEffectiveOnset 1 729 1 1 ε`),
     - `W_0 + W_1` (`fieldEffectiveOnset 4 729 1 1 ε`),
     - `W_0 * W_1` (`fieldEffectiveOnset 2 729 (2 / 3) 1 ε`), and
     - `W_0 / W_1` (`fieldEffectiveOnset 3 729 fieldQuot_c0 fieldQuot_C0 ε`).
   - Explicit closed-form onset from any certified shell `rL` (`field_certified_exponent_effective`).
   - Unconditional definedness, `ExponentAtMostTwo`, and `Irrational` (paired with
     `NormalIn b` for every `b ≥ 2`!) for EVERY nonconstant bivariate rational image
     `P(W_0, W_1) / Q(W_0, W_1)` (`field_mvRat_exponent`, `field_main_theorem`).

3. **Concrete kernel-verified witnesses, declined guards, and negative controls**:
   - `replay_field_prefix_and_LS82_slot3`: prefix values + `LS-82` §7's slot-3 `(2, 0, 1)`
     certificate against `1/2` (`cap = 3`, `margin = 1/162`).
   - `replay_product_and_quotient_small_params`: small-parameter product and quotient guards
     with negative controls on the unchosen branch.
   - `replay_nontrivial_declined_guards`: five declined-guard mechanisms (`width 216 = 2`
     missing spare label at reserved slot `0`, critical diagonal, `C > 2c` gradient ratio
     + recovery, interior pole + recovery, and constant rational pair).
   - `replay_vanishing_other_partial_allowed`: `0 ∈ w1Box` permitted when `axis = 0` certifies.
   - `replay_inactive_label_invariance_and_counterexample`: proves inactive-label invariance
     and exhibits an explicit certified counterexample where swapping with an active coordinate
     instead of inactive label `2` collapses branch separation to `0` and fails threat avoidance.
   - `replay_dependent_pair_negative_control`: `¬ PairNormalIn b (W_0 * W_1) (W_0 * W_1)` vs
     `PairNormalIn b (W_0 * W_1) (W_0 / W_1)`.
-/

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase91Field
open Phase85Deterministic Phase84ConcreteMean Phase85Mesh Phase85Patterns
open Phase86Det Phase89Joint Phase88Boxes SimpleNormalityKernel
open Phase90Guard

/-! ### 1. Algebraic independence, bivariate rational-field normality, and joint laws -/

theorem field_algIndep : AlgebraicIndependent ℚ ![fieldW 0, fieldW 1] :=
  fieldPerturbed_algIndep fieldOverride field_budgetSmall

theorem field_mvPoly_normal_iff (b : ℕ) (hb : 2 ≤ b) (P : MvPolynomial (Fin 2) ℚ) :
    NormalIn b (MvPolynomial.aeval ![fieldW 0, fieldW 1] P) ↔ 0 < P.totalDegree :=
  fieldPerturbed_mvPoly_normal_iff fieldOverride field_budgetSmall b hb P

theorem field_mvRat_normal (P Q : MvPolynomial (Fin 2) ℚ) (hQ : Q ≠ 0)
    (hW : BivNonconstant P Q) :
    MvPolynomial.aeval ![fieldW 0, fieldW 1] Q ≠ 0 ∧
    ∀ b : ℕ, 2 ≤ b →
      NormalIn b (MvPolynomial.aeval ![fieldW 0, fieldW 1] P /
                  MvPolynomial.aeval ![fieldW 0, fieldW 1] Q) :=
  fieldPerturbed_mvRat_normal fieldOverride field_budgetSmall P Q hQ hW

theorem field_mvRat_uniform (b : ℕ) (hb : 2 ≤ b) {d : ℕ}
    (P : Fin d → MvPolynomial (Fin 2) ℚ) (Q : MvPolynomial (Fin 2) ℚ) (hQ : Q ≠ 0)
    (hcomb : ∀ t : Fin d → ℤ, t ≠ 0 →
      BivNonconstant (∑ i, MvPolynomial.C (t i : ℚ) * P i) Q) :
    JointUniform b (fun i =>
      MvPolynomial.aeval ![fieldW 0, fieldW 1] (P i) /
      MvPolynomial.aeval ![fieldW 0, fieldW 1] Q) :=
  fieldPerturbed_mvRat_uniform fieldOverride field_budgetSmall b hb P Q hQ hcomb

theorem field_mvRat_words (b : ℕ) (hb : 2 ≤ b) {d : ℕ}
    (P : Fin d → MvPolynomial (Fin 2) ℚ) (Q : MvPolynomial (Fin 2) ℚ) (hQ : Q ≠ 0)
    (hcomb : ∀ t : Fin d → ℤ, t ≠ 0 →
      BivNonconstant (∑ i, MvPolynomial.C (t i : ℚ) * P i) Q)
    (k v : Fin d → ℕ) (hv : ∀ i, v i < b ^ k i) :
    Tendsto (fun N : ℕ => (((range N).filter
        (fun n => ∀ i, wordAt b (k i)
          (MvPolynomial.aeval ![fieldW 0, fieldW 1] (P i) /
           MvPolynomial.aeval ![fieldW 0, fieldW 1] Q) n = v i)).card : ℝ) / N)
      atTop (𝓝 (1 / (b : ℝ) ^ ∑ i, k i)) :=
  fieldPerturbed_mvRat_words fieldOverride field_budgetSmall b hb P Q hQ hcomb k v hv

private lemma bnc_X0 : BivNonconstant (MvPolynomial.X 0) 1 := by
  left; intro h
  have hp := congrArg (MvPolynomial.eval ![(0 : ℚ), 0]) h
  simp at hp

private lemma bnc_X1 : BivNonconstant (MvPolynomial.X 1) 1 := by
  right; intro h
  have hp := congrArg (MvPolynomial.eval ![(0 : ℚ), 0]) h
  simp at hp

private lemma bnc_sum : BivNonconstant (MvPolynomial.X 0 + MvPolynomial.X 1) 1 := by
  left; intro h
  have hp := congrArg (MvPolynomial.eval ![(0 : ℚ), 0]) h
  simp at hp

private lemma bnc_prod : BivNonconstant (MvPolynomial.X 0 * MvPolynomial.X 1) 1 := by
  left; intro h
  have hp := congrArg (MvPolynomial.eval ![(0 : ℚ), 1]) h
  simp at hp

private lemma bnc_quot : BivNonconstant (MvPolynomial.X 0) (MvPolynomial.X 1) := by
  left; intro h
  have hp := congrArg (MvPolynomial.eval ![(0 : ℚ), 1]) h
  simp at hp

theorem fieldW0_normal (b : ℕ) (hb : 2 ≤ b) : NormalIn b (fieldW 0) := by
  have h := (field_mvRat_normal (MvPolynomial.X 0) 1 one_ne_zero bnc_X0).2 b hb
  simpa using h

theorem fieldW1_normal (b : ℕ) (hb : 2 ≤ b) : NormalIn b (fieldW 1) := by
  have h := (field_mvRat_normal (MvPolynomial.X 1) 1 one_ne_zero bnc_X1).2 b hb
  simpa using h

theorem fieldSum_normal (b : ℕ) (hb : 2 ≤ b) : NormalIn b (fieldW 0 + fieldW 1) := by
  have h := (field_mvRat_normal (MvPolynomial.X 0 + MvPolynomial.X 1) 1 one_ne_zero bnc_sum).2 b hb
  simpa using h

theorem fieldProd_normal (b : ℕ) (hb : 2 ≤ b) : NormalIn b (fieldW 0 * fieldW 1) := by
  have h := (field_mvRat_normal (MvPolynomial.X 0 * MvPolynomial.X 1) 1 one_ne_zero bnc_prod).2 b hb
  simpa using h

theorem fieldQuot_normal (b : ℕ) (hb : 2 ≤ b) : NormalIn b (fieldW 0 / fieldW 1) := by
  have hX1_ne : (MvPolynomial.X 1 : MvPolynomial (Fin 2) ℚ) ≠ 0 := by
    intro h
    have := congrArg (MvPolynomial.eval ![0, 1]) h
    norm_num at this
  have h := (field_mvRat_normal (MvPolynomial.X 0) (MvPolynomial.X 1) hX1_ne bnc_quot).2 b hb
  simpa using h

/-- **Simultaneous 4-Tuple Joint Uniformity of `(W_0, W_1, W_0 * W_1, W_0 / W_1)`**
in EVERY integer base `b ≥ 2` on `fieldLabels`. -/
theorem field_four_tuple_uniform (b : ℕ) (hb : 2 ≤ b) :
    JointUniform b ![fieldW 0, fieldW 1, fieldW 0 * fieldW 1, fieldW 0 / fieldW 1] := by
  let X0 : MvPolynomial (Fin 2) ℚ := MvPolynomial.X 0
  let X1 : MvPolynomial (Fin 2) ℚ := MvPolynomial.X 1
  let P : Fin 4 → MvPolynomial (Fin 2) ℚ := ![X0 * X1, X1 ^ 2, X0 * X1 ^ 2, X0]
  have hX1_ne : X1 ≠ 0 := by
    intro h
    have := congrArg (MvPolynomial.eval ![0, 1]) h
    norm_num [X1] at this
  have hcomb : ∀ t : Fin 4 → ℤ, t ≠ 0 →
      BivNonconstant (∑ i, MvPolynomial.C (t i : ℚ) * P i) X1 := by
    intro t ht
    by_contra hboth
    unfold BivNonconstant at hboth
    push Not at hboth
    obtain ⟨h0, h1⟩ := hboth
    have e1 : (t 0 : ℚ) + (t 2 : ℚ) + (t 3 : ℚ) = 0 := by
      have hp := congrArg (MvPolynomial.eval ![(0 : ℚ), (1 : ℚ)]) h0
      simp [Fin.sum_univ_succ, P, X0, X1, pow_two] at hp
      linarith
    have e2 : -(t 0 : ℚ) + (t 2 : ℚ) + (t 3 : ℚ) = 0 := by
      have hp := congrArg (MvPolynomial.eval ![(0 : ℚ), (-1 : ℚ)]) h0
      simp [Fin.sum_univ_succ, P, X0, X1, pow_two] at hp
      linarith
    have e3 : 2 * (t 0 : ℚ) + 4 * (t 2 : ℚ) + (t 3 : ℚ) = 0 := by
      have hp := congrArg (MvPolynomial.eval ![(0 : ℚ), (2 : ℚ)]) h0
      simp [Fin.sum_univ_succ, P, X0, X1, pow_two] at hp
      linarith
    have hev1 : (t 1 : ℚ) = 0 := by
      have hp := congrArg (MvPolynomial.eval ![(0 : ℚ), (1 : ℚ)]) h1
      simp [Fin.sum_univ_succ, P, X0, X1, pow_two] at hp
      linarith
    have ht0Q : (t 0 : ℚ) = 0 := by linarith
    have ht2Q : (t 2 : ℚ) = 0 := by linarith
    have ht3Q : (t 3 : ℚ) = 0 := by linarith
    apply ht
    funext i
    fin_cases i
    · exact_mod_cast ht0Q
    · exact_mod_cast hev1
    · exact_mod_cast ht2Q
    · exact_mod_cast ht3Q
  have hunif := field_mvRat_uniform b hb P X1 hX1_ne hcomb
  have hW1_ne : fieldW 1 ≠ 0 := (fieldW_pos 1).ne'
  have hfun : (fun i : Fin 4 =>
      MvPolynomial.aeval ![fieldW 0, fieldW 1] (P i) /
      MvPolynomial.aeval ![fieldW 0, fieldW 1] X1) =
      ![fieldW 0, fieldW 1, fieldW 0 * fieldW 1, fieldW 0 / fieldW 1] := by
    funext i
    have hi : i = 0 ∨ i = 1 ∨ i = 2 ∨ i = 3 := by fin_cases i <;> simp
    rcases hi with rfl | rfl | rfl | rfl
    · simp [P, X0, X1]; field_simp [hW1_ne]
    · simp [P, X0, X1]; field_simp [hW1_ne]
    · simp [P, X0, X1]; field_simp [hW1_ne]
    · simp [P, X0, X1]
  rwa [hfun] at hunif

theorem field_four_tuple_words (b : ℕ) (hb : 2 ≤ b) {k0 k1 k2 k3 v0 v1 v2 v3 : ℕ}
    (hv0 : v0 < b ^ k0) (hv1 : v1 < b ^ k1) (hv2 : v2 < b ^ k2) (hv3 : v3 < b ^ k3) :
    Tendsto (fun N : ℕ => (((range N).filter (fun n =>
        wordAt b k0 (fieldW 0) n = v0 ∧
        wordAt b k1 (fieldW 1) n = v1 ∧
        wordAt b k2 (fieldW 0 * fieldW 1) n = v2 ∧
        wordAt b k3 (fieldW 0 / fieldW 1) n = v3)).card : ℝ) / N)
      atTop (𝓝 (1 / (b : ℝ) ^ (k0 + k1 + k2 + k3))) := by
  have R := Phase88Joint.words_of_jointUniform hb (field_four_tuple_uniform b hb)
    ![k0, k1, k2, k3] ![v0, v1, v2, v3]
    (by simp [Fin.forall_fin_succ, hv0, hv1, hv2, hv3])
  simpa [Fin.sum_univ_succ, Fin.forall_fin_succ, add_assoc] using R

/-- Paired normality of `(W_0 * W_1, W_0 / W_1)` in every base `b ≥ 2`. -/
theorem field_prod_quot_pairNormal (b : ℕ) (hb : 2 ≤ b) :
    PairNormalIn b (fieldW 0 * fieldW 1) (fieldW 0 / fieldW 1) := by
  refine ⟨hb, fun k l m m' hm hm' => ?_⟩
  have hb' : (0 : ℝ) < b := by exact_mod_cast (by omega : 0 < b)
  have top {j r : ℕ} (hr : r < b ^ j) : ((r : ℝ) + 1) / (b : ℝ) ^ j ≤ 1 :=
    (div_le_one (pow_pos hb' j)).mpr (by exact_mod_cast hr)
  have R := field_four_tuple_uniform b hb
    ![0, 0, m / (b : ℝ) ^ k, m' / (b : ℝ) ^ l]
    ![1, 1, (m + 1) / (b : ℝ) ^ k, (m' + 1) / (b : ℝ) ^ l]
    (by simp [Fin.forall_fin_succ]; exact ⟨by positivity, by positivity⟩)
    (by simp [Fin.forall_fin_succ]; exact ⟨by gcongr; linarith, by gcongr; linarith⟩)
    (by simp [Fin.forall_fin_succ, top hm, top hm'])
  have hvol : (∏ i : Fin 4,
      (![1, 1, ((m : ℝ) + 1) / (b : ℝ) ^ k, ((m' : ℝ) + 1) / (b : ℝ) ^ l] i -
       ![0, 0, (m : ℝ) / (b : ℝ) ^ k, (m' : ℝ) / (b : ℝ) ^ l] i)) =
      1 / (b : ℝ) ^ k * (1 / (b : ℝ) ^ l) := by
    simp only [Fin.prod_univ_succ, Matrix.cons_val_zero, Matrix.cons_val_succ]
    ring
  rw [hvol] at R
  refine R.congr fun N => ?_
  have unit0 (n : ℕ) : 0 ≤ shift b (fieldW 0) n ∧ shift b (fieldW 0) n < 1 :=
    ⟨Int.fract_nonneg _, Int.fract_lt_one _⟩
  have unit1 (n : ℕ) : 0 ≤ shift b (fieldW 1) n ∧ shift b (fieldW 1) n < 1 :=
    ⟨Int.fract_nonneg _, Int.fract_lt_one _⟩
  simp [rectangleFrequency, boxFrequency, Fin.forall_fin_succ, unit0, unit1]

/-! ### Univariate rational-function normality specialization (`LS-83` assessment corollary) -/

private theorem pderiv0_aeval_X0 (P : Polynomial ℚ) :
    MvPolynomial.pderiv (0 : Fin 2)
      (Polynomial.aeval (MvPolynomial.X 0 : MvPolynomial (Fin 2) ℚ) P) =
    Polynomial.aeval (MvPolynomial.X 0 : MvPolynomial (Fin 2) ℚ) (Polynomial.derivative P) := by
  induction P using Polynomial.induction_on with
  | C a =>
    rw [Polynomial.derivative_C, map_zero, Polynomial.aeval_C,
      ← MvPolynomial.C_eq_algebraMap, MvPolynomial.pderiv_C]
  | add p q ihp ihq =>
    simp [ihp, ihq]
  | monomial n a ih =>
    have hstep : Polynomial.C a * Polynomial.X ^ (n + 1) =
        (Polynomial.C a * Polynomial.X ^ n) * Polynomial.X := by ring
    rw [hstep, map_mul, Derivation.leibniz, Polynomial.derivative_mul,
      Polynomial.derivative_X, Polynomial.aeval_X, MvPolynomial.pderiv_X_self, ih]
    simp
    ring

private theorem aeval_X0_injective :
    Function.Injective (Polynomial.aeval (R := ℚ) (MvPolynomial.X 0 : MvPolynomial (Fin 2) ℚ)) := by
  intro P Q hPQ
  let evalBack := MvPolynomial.aeval (R := ℚ) ![(Polynomial.X : Polynomial ℚ), (0 : Polynomial ℚ)]
  have hleft (R : Polynomial ℚ) :
      evalBack (Polynomial.aeval (R := ℚ) (MvPolynomial.X 0 : MvPolynomial (Fin 2) ℚ) R) = R := by
    induction R using Polynomial.induction_on with
    | C a => simp [evalBack]
    | add p q ihp ihq => simp [evalBack, ihp, ihq]
    | monomial n a _ => simp [evalBack]
  simpa only [hleft] using congrArg evalBack hPQ

/-- **One-Generator Rational-Function Normality under the Split-Row Rational-Pair Menu.**
Specializing `field_mvRat_normal` to polynomials in `X_0` alone verifies in Lean 4 that
scoring total rational pairs `P(U)/Q(U)` inside `Phase86Det.Row r` achieves full univariate
rational-function normality `P(W_0) / Q(W_0)` for every nonconstant `P / Q ∈ ℚ(t)`. -/
theorem fieldW0_univariate_rational_normal (P Q : Polynomial ℚ) (hQ : Q ≠ 0)
    (hW : Polynomial.derivative P * Q - P * Polynomial.derivative Q ≠ 0) :
    Polynomial.aeval (fieldW 0) Q ≠ 0 ∧
    ∀ b : ℕ, 2 ≤ b →
      NormalIn b (Polynomial.aeval (fieldW 0) P / Polynomial.aeval (fieldW 0) Q) := by
  let lift := Polynomial.aeval (R := ℚ) (MvPolynomial.X 0 : MvPolynomial (Fin 2) ℚ)
  have hQ_mv : lift Q ≠ 0 := fun hz => hQ (aeval_X0_injective (by simpa [lift] using hz))
  have hW_mv : BivNonconstant (lift P) (lift Q) := by
    left
    rw [pderiv0_aeval_X0, pderiv0_aeval_X0]
    have hmap : lift (Polynomial.derivative P) * lift Q - lift P * lift (Polynomial.derivative Q) =
        lift (Polynomial.derivative P * Q - P * Polynomial.derivative Q) := by
      simp [lift]
    rw [hmap]
    exact fun hz => hW (aeval_X0_injective (by simpa [lift] using hz))
  have heval (R : Polynomial ℚ) :
      MvPolynomial.aeval ![fieldW 0, fieldW 1] (lift R) = Polynomial.aeval (fieldW 0) R := by
    induction R using Polynomial.induction_on with
    | C a => simp [lift]
    | add p q ihp ihq => simp [lift, ihp, ihq]
    | monomial n a _ => simp [lift]
  have hmain := field_mvRat_normal (lift P) (lift Q) hQ_mv hW_mv
  simpa only [heval] using hmain

/-! ### 2. Irrationality exponent two on the SAME `(W_0, W_1)` -/

private lemma pow3_le_offerSlot {r0 r t : ℕ} (h : r0 ≤ r) : 3 ^ r0 ≤ offerSlot r t :=
  (Nat.pow_le_pow_right (by decide) h).trans (Nat.le_add_right (3 ^ r) _)

private lemma three_le_of_pow3 {r0 m : ℕ} (hr0 : 1 ≤ r0) (hm : 3 ^ r0 ≤ m) : 3 ≤ m :=
  le_trans (by decide : 3 ≤ 3 ^ 1) ((Nat.pow_le_pow_right (by decide) hr0).trans hm)

/-- **Effective Onset Theorem from any Certified Shell (`rL`).**
If `decodeBivExpr i = (p, q)` and `bivCertify p q I0_L I1_L = some (axis0, c0, C0)` at
shell `rL`, then for EVERY rational `ε > 0`, EVERY `a : ℤ`, and EVERY
`q_den ≥ fieldEffectiveOnset i rL c0 C0 ε`:
`1 / q_den^(2 + ε) < |evalBivRatR p q (fieldW 0) (fieldW 1) - a / q_den|`. -/
theorem field_certified_exponent_effective (i rL : ℕ) {p q : BivPoly}
    (hdec : decodeBivExpr i = (p, q)) {axis0 : Fin 2} {c0 C0 : ℚ}
    (hcert : bivCertify p q
      (partialQFor 0 fieldLabels (3 ^ rL - 1),
       partialQFor 0 fieldLabels (3 ^ rL - 1) + tailQ (3 ^ rL))
      (partialQFor 1 fieldLabels (3 ^ rL - 1),
       partialQFor 1 fieldLabels (3 ^ rL - 1) + tailQ (3 ^ rL)) = some (axis0, c0, C0))
    {ε : ℚ} (hε : 0 < ε) (a : ℤ) {q_den : ℕ}
    (hq : fieldEffectiveOnset i rL c0 C0 ε ≤ q_den) :
    (1 : ℝ) / (q_den : ℝ) ^ (2 + (ε : ℝ)) <
      |evalBivRatR p q (fieldW 0) (fieldW 1) - (a : ℝ) / (q_den : ℝ)| := by
  have hmL_odd : (3 ^ rL) % 2 = 1 := odd_pow3 rL
  have hmL_pos : 0 < 3 ^ rL := Nat.pow_pos (by decide)
  let I0L : Box := (partialQFor 0 fieldLabels (3 ^ rL - 1),
                    partialQFor 0 fieldLabels (3 ^ rL - 1) + tailQ (3 ^ rL))
  let I1L : Box := (partialQFor 1 fieldLabels (3 ^ rL - 1),
                    partialQFor 1 fieldLabels (3 ^ rL - 1) + tailQ (3 ^ rL))
  have hI0L : I0L.1 ≤ I0L.2 := le_add_of_nonneg_right (tailQ_pos hmL_pos).le
  have hI1L : I1L.1 ≤ I1L.2 := le_add_of_nonneg_right (tailQ_pos hmL_pos).le
  obtain ⟨hc0, _, _, _, _, _⟩ := bivCertify_spec p q (I0 := I0L) (I1 := I1L) hI0L hI1L hcert
  let rStar := fieldEffectiveStartShell i rL ε
  have hrStar729 : 729 ≤ rStar := le_trans (le_max_left _ _) (le_max_left _ _)
  have hrStar216 : 216 ≤ rStar := by omega
  have hrStar_rL : rL + 1 ≤ rStar := le_trans (le_max_right _ _) (le_max_left _ _)
  have hrStarP : 2 ^ (i + 1) ≤ rStar :=
    le_trans (by omega) (le_trans (le_max_left _ _) (le_max_right _ _))
  refine field_denominator_coverage_effective i rL hc0 hε (fun n => ?_) a hq
  set rt := nthOffer i (fieldEffectiveStartShell i rL ε) n
  set m := offerSlot rt.1 rt.2
  have hspec := nthOffer_spec i rStar hrStar216 hrStarP n
  have hr_ge : rStar ≤ rt.1 := hspec.1
  have ht_lt : rt.2 < rt.1 := hspec.2.1
  have htz : trailingZeros (rt.2 + 1) = i := nthOffer_trailingZeros i rStar hrStar216 hrStarP n
  have hm_odd : m % 2 = 1 := offerSlot_odd rt.1 rt.2
  have hm_pos : 0 < m := by omega
  have hrL_le : rL ≤ rt.1 := by omega
  have hm_ge : 3 ^ rL ≤ m :=
    (Nat.pow_le_pow_right (by decide) hrL_le).trans (Nat.le_add_right (3 ^ rt.1) _)
  let I0m : Box := (partialQFor 0 fieldLabels (m - 1), partialQFor 0 fieldLabels (m - 1) + tailQ m)
  let I1m : Box := (partialQFor 1 fieldLabels (m - 1), partialQFor 1 fieldLabels (m - 1) + tailQ m)
  have hnest0 : boxSub I0m I0L := parentBoxFor_nest 0 fieldLabels hmL_odd hm_odd hm_ge
  have hnest1 : boxSub I1m I1L := parentBoxFor_nest 1 fieldLabels hmL_odd hm_odd hm_ge
  have hI0m : I0m.1 ≤ I0m.2 := le_add_of_nonneg_right (tailQ_pos hm_pos).le
  have hI1m : I1m.1 ≤ I1m.2 := le_add_of_nonneg_right (tailQ_pos hm_pos).le
  obtain ⟨axis', c', C', hcert', hc_ge, hC_le⟩ :=
    bivCertify_mono p q (I0' := I0m) (I0 := I0L) (I1' := I1m) (I1 := I1L)
      hI0m hI1m hnest0 hnest1 hcert
  refine ⟨c', C', hc_ge, hC_le, fun a' q' hq'1 hq'Q => ?_⟩
  have hfire := field_offer_margin (r := rt.1) (t := rt.2) (by omega) ht_lt
    (axis := axis') (c := c') (C := C')
    (by dsimp only; rw [htz, hdec]; exact hcert') a' hq'1 hq'Q
  dsimp only at hfire
  rw [htz, hdec] at hfire
  exact hfire

/-- **Explicit Closed-Form Exponent-2 Theorem for `fieldW 0`.** -/
theorem fieldW0_exponent_effective {ε : ℚ} (hε : 0 < ε) (a : ℤ) {q : ℕ}
    (hq : fieldEffectiveOnset 0 729 1 1 ε ≤ q) :
    (1 : ℝ) / (q : ℝ) ^ (2 + (ε : ℝ)) < |fieldW 0 - (a : ℝ) / (q : ℝ)| := by
  have h := field_certified_exponent_effective 0 729 (p := bivExprW0.1) (q := bivExprW0.2) rfl
    (bivCertify_W0 _ _) hε a hq
  simpa only [evalBivRatR_W0] using h

/-- **Explicit Closed-Form Exponent-2 Theorem for `fieldW 1`.** -/
theorem fieldW1_exponent_effective {ε : ℚ} (hε : 0 < ε) (a : ℤ) {q : ℕ}
    (hq : fieldEffectiveOnset 1 729 1 1 ε ≤ q) :
    (1 : ℝ) / (q : ℝ) ^ (2 + (ε : ℝ)) < |fieldW 1 - (a : ℝ) / (q : ℝ)| := by
  have h := field_certified_exponent_effective 1 729 (p := bivExprW1.1) (q := bivExprW1.2) rfl
    (bivCertify_W1 _ _) hε a hq
  simpa only [evalBivRatR_W1] using h

/-- **Explicit Closed-Form Exponent-2 Theorem for `fieldW 0 + fieldW 1`.** -/
theorem fieldSum_exponent_effective {ε : ℚ} (hε : 0 < ε) (a : ℤ) {q : ℕ}
    (hq : fieldEffectiveOnset 4 729 1 1 ε ≤ q) :
    (1 : ℝ) / (q : ℝ) ^ (2 + (ε : ℝ)) < |(fieldW 0 + fieldW 1) - (a : ℝ) / (q : ℝ)| := by
  have h := field_certified_exponent_effective 4 729 (p := bivExprSum.1) (q := bivExprSum.2) rfl
    (bivCertify_Sum _ _) hε a hq
  simpa only [evalBivRatR_Sum] using h

/-- **Explicit Closed-Form Exponent-2 Theorem for the Product `fieldW 0 * fieldW 1`.** -/
theorem fieldProd_exponent_effective {ε : ℚ} (hε : 0 < ε) (a : ℤ) {q : ℕ}
    (hq : fieldEffectiveOnset 2 729 (2 / 3) 1 ε ≤ q) :
    (1 : ℝ) / (q : ℝ) ^ (2 + (ε : ℝ)) < |(fieldW 0 * fieldW 1) - (a : ℝ) / (q : ℝ)| := by
  let rStar := fieldEffectiveStartShell 2 729 ε
  have hrStar729 : 729 ≤ rStar := le_trans (le_max_left _ _) (le_max_left _ _)
  have hrStar216 : 216 ≤ rStar := by omega
  have hrStarP : 2 ^ 3 ≤ rStar :=
    le_trans (by omega) (le_trans (le_max_left _ _) (le_max_right _ _))
  have hcov := field_denominator_coverage_effective 2 729 (c0 := 2 / 3) (C0 := 1)
    (by norm_num) hε (y := evalBivRatR bivExprProd.1 bivExprProd.2 (fieldW 0) (fieldW 1))
    (fun n => by
      set rt := nthOffer 2 (fieldEffectiveStartShell 2 729 ε) n
      set m := offerSlot rt.1 rt.2
      have hspec := nthOffer_spec 2 rStar hrStar216 hrStarP n
      have hr_ge : rStar ≤ rt.1 := hspec.1
      have ht_lt : rt.2 < rt.1 := hspec.2.1
      have htz : trailingZeros (rt.2 + 1) = 2 := nthOffer_trailingZeros 2 rStar hrStar216 hrStarP n
      have hm_odd : m % 2 = 1 := offerSlot_odd rt.1 rt.2
      have hm_pos : 0 < m := by omega
      have hm729 : 3 ^ 729 ≤ m := pow3_le_offerSlot (hrStar729.trans hr_ge)
      have hm3 : 3 ≤ m := three_le_of_pow3 (by decide) hm729
      obtain ⟨hb0_lo, hb0_hi⟩ := field_box0_bounds hm_odd hm3
      obtain ⟨_, _, hb1_hi, _⟩ := field_box1_bounds hm_odd hm729
      let I0m : Box := (partialQFor 0 fieldLabels (m - 1), partialQFor 0 fieldLabels (m - 1) + tailQ m)
      let I1m : Box := (partialQFor 1 fieldLabels (m - 1), partialQFor 1 fieldLabels (m - 1) + tailQ m)
      have hb0_val : I0m.1 ≤ I0m.2 := le_add_of_nonneg_right (tailQ_pos hm_pos).le
      have hb1_val : I1m.1 ≤ I1m.2 := le_add_of_nonneg_right (tailQ_pos hm_pos).le
      obtain ⟨axis', c', C', hcert', hc_ge, hC_le⟩ :=
        bivCertify_Prod (I0 := I0m) (I1 := I1m) hb0_lo hb0_val (hb0_hi.trans (by norm_num))
          (partialQFor_nonneg 1 fieldLabels (m - 1)) hb1_val hb1_hi
      refine ⟨c', C', hc_ge, hC_le, fun a' q' hq'1 hq'Q => ?_⟩
      have hfire := field_offer_margin (r := rt.1) (t := rt.2) (hrStar729.trans hr_ge) ht_lt
        (axis := axis') (c := c') (C := C')
        (by dsimp only; rw [htz]; exact hcert') a' hq'1 hq'Q
      dsimp only at hfire
      rw [htz] at hfire
      exact hfire) a hq
  simpa only [evalBivRatR_Prod] using hcov

theorem fieldProd_linear_effective {ε : ℚ} (hε : 0 < ε) (a : ℤ) {q : ℕ}
    (hq : fieldEffectiveOnset 2 729 (2 / 3) 1 ε ≤ q) :
    (1 : ℝ) / (q : ℝ) ^ (1 + (ε : ℝ)) < |(q : ℝ) * (fieldW 0 * fieldW 1) - (a : ℝ)| := by
  have hq1 : 1 ≤ q := (le_trans (le_max_left _ _) (le_max_right _ _)).trans hq
  exact linear_form_of_approx hq1 (fieldProd_exponent_effective hε a hq)

theorem fieldProd_exponentAtMostTwo : ExponentAtMostTwo (fieldW 0 * fieldW 1) :=
  fun ε hε => ⟨fieldEffectiveOnset 2 729 (2 / 3) 1 ε,
    fun a _ hq => fieldProd_exponent_effective hε a hq⟩

/-- Closed-form derivative constants for the quotient `W_0 / W_1` certified at shell `729`. -/
def fieldQuot_c0 : ℚ := (2 / 3 : ℚ) / (tailQ (3 ^ 216)) ^ 2
def fieldQuot_C0 : ℚ := 1 / (weightQ (3 ^ 216 + 2)) ^ 2

/-- **Explicit Closed-Form Exponent-2 Theorem for the Quotient `fieldW 0 / fieldW 1`.** -/
theorem fieldQuot_exponent_effective {ε : ℚ} (hε : 0 < ε) (a : ℤ) {q : ℕ}
    (hq : fieldEffectiveOnset 3 729 fieldQuot_c0 fieldQuot_C0 ε ≤ q) :
    (1 : ℝ) / (q : ℝ) ^ (2 + (ε : ℝ)) < |(fieldW 0 / fieldW 1) - (a : ℝ) / (q : ℝ)| := by
  let rStar := fieldEffectiveStartShell 3 729 ε
  have hrStar729 : 729 ≤ rStar := le_trans (le_max_left _ _) (le_max_left _ _)
  have hrStar216 : 216 ≤ rStar := by omega
  have hrStarP : 2 ^ 4 ≤ rStar :=
    le_trans (by omega) (le_trans (le_max_left _ _) (le_max_right _ _))
  have hc0_pos : 0 < fieldQuot_c0 :=
    div_pos (by norm_num) (sq_pos_of_pos (tailQ_pos (Nat.pow_pos (by decide))))
  have hd0_pos : 0 < weightQ (3 ^ 216 + 2) := weightQ_pos (Nat.succ_pos _)
  have hcov := field_denominator_coverage_effective 3 729 (c0 := fieldQuot_c0) (C0 := fieldQuot_C0)
    hc0_pos hε (y := evalBivRatR bivExprQuot.1 bivExprQuot.2 (fieldW 0) (fieldW 1))
    (fun n => by
      set rt := nthOffer 3 (fieldEffectiveStartShell 3 729 ε) n
      set m := offerSlot rt.1 rt.2
      have hspec := nthOffer_spec 3 rStar hrStar216 hrStarP n
      have hr_ge : rStar ≤ rt.1 := hspec.1
      have ht_lt : rt.2 < rt.1 := hspec.2.1
      have htz : trailingZeros (rt.2 + 1) = 3 := nthOffer_trailingZeros 3 rStar hrStar216 hrStarP n
      have hm_odd : m % 2 = 1 := offerSlot_odd rt.1 rt.2
      have hm_pos : 0 < m := by omega
      have hm729 : 3 ^ 729 ≤ m := pow3_le_offerSlot (hrStar729.trans hr_ge)
      have hm3 : 3 ≤ m := three_le_of_pow3 (by decide) hm729
      obtain ⟨hb0_lo, hb0_hi⟩ := field_box0_bounds hm_odd hm3
      obtain ⟨hb1_lo, hb1_hi, hb1_le23, hb1_ratio⟩ := field_box1_bounds hm_odd hm729
      let I0m : Box := (partialQFor 0 fieldLabels (m - 1), partialQFor 0 fieldLabels (m - 1) + tailQ m)
      let I1m : Box := (partialQFor 1 fieldLabels (m - 1), partialQFor 1 fieldLabels (m - 1) + tailQ m)
      have hb0_val : I0m.1 ≤ I0m.2 := le_add_of_nonneg_right (tailQ_pos hm_pos).le
      have hb1_val : I1m.1 ≤ I1m.2 := le_add_of_nonneg_right (tailQ_pos hm_pos).le
      obtain ⟨axis', c', C', hcert', hc_ge, hC_le⟩ :=
        bivCertify_Quot (I0 := I0m) (I1 := I1m) hb0_lo hb0_val (hb0_hi.trans (by norm_num))
          hd0_pos hb1_lo hb1_val hb1_hi hb1_le23 hb1_ratio
      refine ⟨c', C', hc_ge, hC_le, fun a' q' hq'1 hq'Q => ?_⟩
      have hfire := field_offer_margin (r := rt.1) (t := rt.2) (hrStar729.trans hr_ge) ht_lt
        (axis := axis') (c := c') (C := C')
        (by dsimp only; rw [htz]; exact hcert') a' hq'1 hq'Q
      dsimp only at hfire
      rw [htz] at hfire
      exact hfire) a hq
  simpa only [evalBivRatR_Quot] using hcov

theorem fieldQuot_linear_effective {ε : ℚ} (hε : 0 < ε) (a : ℤ) {q : ℕ}
    (hq : fieldEffectiveOnset 3 729 fieldQuot_c0 fieldQuot_C0 ε ≤ q) :
    (1 : ℝ) / (q : ℝ) ^ (1 + (ε : ℝ)) < |(q : ℝ) * (fieldW 0 / fieldW 1) - (a : ℝ)| := by
  have hq1 : 1 ≤ q := (le_trans (le_max_left _ _) (le_max_right _ _)).trans hq
  exact linear_form_of_approx hq1 (fieldQuot_exponent_effective hε a hq)

theorem fieldQuot_exponentAtMostTwo : ExponentAtMostTwo (fieldW 0 / fieldW 1) :=
  fun ε hε => ⟨fieldEffectiveOnset 3 729 fieldQuot_c0 fieldQuot_C0 ε,
    fun a _ hq => fieldQuot_exponent_effective hε a hq⟩

/-- **Unconditional All-Bivariate-Rational-Images Exponent-2 Theorem on `(W_0, W_1)`.**
For EVERY pair `P, Q : MvPolynomial (Fin 2) ℚ` with `Q ≠ 0` and `BivNonconstant P Q`:
1. `MvPolynomial.aeval ![fieldW 0, fieldW 1] Q ≠ 0`,
2. `ExponentAtMostTwo (P(W_0, W_1) / Q(W_0, W_1))`,
3. `Irrational (P(W_0, W_1) / Q(W_0, W_1))`. -/
theorem field_mvRat_exponent (P Q : MvPolynomial (Fin 2) ℚ) (hQ : Q ≠ 0)
    (hW : BivNonconstant P Q) :
    MvPolynomial.aeval ![fieldW 0, fieldW 1] Q ≠ 0 ∧
    ExponentAtMostTwo (MvPolynomial.aeval ![fieldW 0, fieldW 1] P /
                       MvPolynomial.aeval ![fieldW 0, fieldW 1] Q) ∧
    Irrational (MvPolynomial.aeval ![fieldW 0, fieldW 1] P /
                MvPolynomial.aeval ![fieldW 0, fieldW 1] Q) := by
  have hind := algebraicIndependent_iff.mp field_algIndep
  have haeval_ne (R : MvPolynomial (Fin 2) ℚ) (hR : R ≠ 0) :
      MvPolynomial.aeval ![fieldW 0, fieldW 1] R ≠ 0 :=
    fun hz => hR (hind R hz)
  have hQW : MvPolynomial.aeval ![fieldW 0, fieldW 1] Q ≠ 0 := haeval_ne Q hQ
  obtain ⟨L, p, q, hL, hp, hq⟩ := exists_bivPoly_of_mvPolys P Q
  have hLR : (L : ℝ) ≠ 0 := by exact_mod_cast hL.ne'
  have hqW : evalBivR q (fieldW 0) (fieldW 1) ≠ 0 := by
    rw [← aeval_toMvPoly, hq]
    have hLC : (MvPolynomial.aeval ![fieldW 0, fieldW 1] (MvPolynomial.C (L : ℚ))) ≠ 0 := by
      simp [hLR]
    rw [map_mul]
    exact mul_ne_zero hLC hQW
  have hW_biv : evalBivR (bivWronskian0 p q) (fieldW 0) (fieldW 1) ≠ 0 ∨
      evalBivR (bivWronskian1 p q) (fieldW 0) (fieldW 1) ≠ 0 := by
    have hfac (i : Fin 2) :
        MvPolynomial.pderiv i (toMvPoly p) * toMvPoly q -
          toMvPoly p * MvPolynomial.pderiv i (toMvPoly q) =
        MvPolynomial.C ((L : ℚ) ^ 2) *
          (MvPolynomial.pderiv i P * Q - P * MvPolynomial.pderiv i Q) := by
      rw [hp, hq, Derivation.leibniz, Derivation.leibniz, MvPolynomial.pderiv_C, map_pow]
      simp only [smul_eq_mul, mul_zero, add_zero]
      ring
    rcases hW with hW0 | hW1
    · left
      rw [← aeval_toMvPoly, toMvPoly_bivWronskian0, hfac 0, map_mul]
      have hL2 : (MvPolynomial.aeval ![fieldW 0, fieldW 1]
          (MvPolynomial.C ((L : ℚ) ^ 2))) ≠ 0 := by
        simp [pow_ne_zero 2 hLR]
      exact mul_ne_zero hL2 (haeval_ne _ hW0)
    · right
      rw [← aeval_toMvPoly, toMvPoly_bivWronskian1, hfac 1, map_mul]
      have hL2 : (MvPolynomial.aeval ![fieldW 0, fieldW 1]
          (MvPolynomial.C ((L : ℚ) ^ 2))) ≠ 0 := by
        simp [pow_ne_zero 2 hLR]
      exact mul_ne_zero hL2 (haeval_ne _ hW1)
  -- Shell boxes `I0 r` and `I1 r` shrink to `fieldW 0` and `fieldW 1`.
  let I : ℕ → ℕ → Box := fun lbl r =>
    (partialQFor lbl fieldLabels (3 ^ r - 1),
     partialQFor lbl fieldLabels (3 ^ r - 1) + tailQ (3 ^ r))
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
    have h1 : (9 / 8 : ℝ) * (2 / ((3 : ℝ) ^ r * (3 : ℝ) ^ (3 ^ r))) =
        (9 / 4 : ℝ) / ((3 : ℝ) ^ r * (3 : ℝ) ^ (3 ^ r)) := by ring
    rw [h1]
    exact div_le_div_of_nonneg_left (by norm_num) h3pos (le_mul_of_one_le_right h3pos.le hpow_ge)
  have hbox_tend (lbl : ℕ) :
      Tendsto (fun r : ℕ => ((I lbl r).1 : ℝ)) atTop (𝓝 (fieldW lbl)) ∧
      Tendsto (fun r : ℕ => ((I lbl r).2 : ℝ)) atTop (𝓝 (fieldW lbl)) := by
    have hlo : Tendsto (fun r : ℕ => ((I lbl r).1 : ℝ)) atTop (𝓝 (fieldW lbl)) := by
      have hsub : Tendsto (fun r : ℕ => fieldW lbl - (tailQ (3 ^ r) : ℝ)) atTop (𝓝 (fieldW lbl)) := by
        simpa using tendsto_const_nhds.sub htail_zero
      refine tendsto_of_tendsto_of_tendsto_of_le_of_le hsub tendsto_const_nhds ?_ ?_
      · intro r
        have hm := tail_enclosure_for lbl fieldLabels (odd_pow3 r)
        have h2 : fieldW lbl ≤ (partialQFor lbl fieldLabels (3 ^ r - 1) : ℝ) + (tailQ (3 ^ r) : ℝ) := by
          change value fieldLabels (singleLabel lbl) ≤ _
          simpa [Rat.cast_add] using hm.2
        change fieldW lbl - (tailQ (3 ^ r) : ℝ) ≤ (partialQFor lbl fieldLabels (3 ^ r - 1) : ℝ)
        linarith
      · intro r
        exact (tail_enclosure_for lbl fieldLabels (odd_pow3 r)).1
    refine ⟨hlo, ?_⟩
    have hadd : Tendsto (fun r : ℕ => ((I lbl r).1 : ℝ) + (tailQ (3 ^ r) : ℝ)) atTop (𝓝 (fieldW lbl)) := by
      simpa using hlo.add htail_zero
    exact hadd.congr fun r => by simp [I]
  obtain ⟨h0lo, h0hi⟩ := hbox_tend 0
  obtain ⟨h1lo, h1hi⟩ := hbox_tend 1
  obtain ⟨hqlo, hqhi⟩ := evalBivBox_tendsto q h0lo h0hi h1lo h1hi
  obtain ⟨hw0lo, hw0hi⟩ := evalBivBox_tendsto (bivWronskian0 p q) h0lo h0hi h1lo h1hi
  obtain ⟨hw1lo, hw1hi⟩ := evalBivBox_tendsto (bivWronskian1 p q) h0lo h0hi h1lo h1hi
  -- Convergence of `boxDistZero` and `boxMaxAbs` to `|evalBivR|`
  have hdist_tend (w : BivPoly)
      (hlo : Tendsto (fun r => ((evalBivBox w (I 0 r) (I 1 r)).1 : ℝ)) atTop
        (𝓝 (evalBivR w (fieldW 0) (fieldW 1))))
      (hhi : Tendsto (fun r => ((evalBivBox w (I 0 r) (I 1 r)).2 : ℝ)) atTop
        (𝓝 (evalBivR w (fieldW 0) (fieldW 1)))) :
      Tendsto (fun r => (boxDistZero (evalBivBox w (I 0 r) (I 1 r)) : ℝ)) atTop
        (𝓝 |evalBivR w (fieldW 0) (fieldW 1)|) ∧
      Tendsto (fun r => (boxMaxAbs (evalBivBox w (I 0 r) (I 1 r)) : ℝ)) atTop
        (𝓝 |evalBivR w (fieldW 0) (fieldW 1)|) := by
    let V := evalBivR w (fieldW 0) (fieldW 1)
    have h1 : Tendsto (fun r => (boxDistZero (evalBivBox w (I 0 r) (I 1 r)) : ℝ)) atTop
        (𝓝 (max (max V (-V)) 0)) := by
      have hm := (hlo.max hhi.neg).max (tendsto_const_nhds (x := (0 : ℝ)))
      refine hm.congr fun r => ?_
      simp [boxDistZero]
    have hmaxV : max (max V (-V)) 0 = |V| := by
      rw [← abs_eq_max_neg, max_eq_left (abs_nonneg V)]
    rw [hmaxV] at h1
    have h2 : Tendsto (fun r => (boxMaxAbs (evalBivBox w (I 0 r) (I 1 r)) : ℝ)) atTop
        (𝓝 (max |V| |V|)) := by
      have hm := hlo.abs.max hhi.abs
      refine hm.congr fun r => ?_
      simp [boxMaxAbs]
    rw [max_self] at h2
    exact ⟨h1, h2⟩
  obtain ⟨hd0_tend, hm0_tend⟩ := hdist_tend _ hw0lo hw0hi
  obtain ⟨hd1_tend, hm1_tend⟩ := hdist_tend _ hw1lo hw1hi
  -- Eventual `signedBounds` on `q` with both `d_r, D_r → |Q(W)|`
  let Qabs := |evalBivR q (fieldW 0) (fieldW 1)|
  have hQabs_pos : 0 < Qabs := abs_pos.mpr hqW
  let Wmax := max |evalBivR (bivWronskian0 p q) (fieldW 0) (fieldW 1)|
                  |evalBivR (bivWronskian1 p q) (fieldW 0) (fieldW 1)|
  have hWmax_pos : 0 < Wmax := by
    rcases hW_biv with h0 | h1
    · exact lt_of_lt_of_le (abs_pos.mpr h0) (le_max_left _ _)
    · exact lt_of_lt_of_le (abs_pos.mpr h1) (le_max_right _ _)
  let Lstar := Wmax / Qabs ^ 2
  have hLstar_pos : 0 < Lstar := div_pos hWmax_pos (sq_pos_of_pos hQabs_pos)
  have hev_q : ∃ (dSeq DSeq : ℕ → ℚ),
      (∀ᶠ r in atTop, signedBounds (evalBivBox q (I 0 r) (I 1 r)) = some (dSeq r, DSeq r)) ∧
      Tendsto (fun r => (dSeq r : ℝ)) atTop (𝓝 Qabs) ∧
      Tendsto (fun r => (DSeq r : ℝ)) atTop (𝓝 Qabs) := by
    rcases lt_or_gt_of_ne hqW with hneg | hpos
    · refine ⟨fun r => -(evalBivBox q (I 0 r) (I 1 r)).2,
              fun r => -(evalBivBox q (I 0 r) (I 1 r)).1, ?_, ?_, ?_⟩
      · filter_upwards [hqhi.eventually (gt_mem_nhds hneg)] with r hr
        have hlt : (evalBivBox q (I 0 r) (I 1 r)).2 < 0 := by exact_mod_cast hr
        have hval := evalBivBox_valid q (I0 := I 0 r) (I1 := I 1 r)
          (le_add_of_nonneg_right (tailQ_pos (Nat.pow_pos (by decide))).le)
          (le_add_of_nonneg_right (tailQ_pos (Nat.pow_pos (by decide))).le)
        have hnot : ¬ (0 < (evalBivBox q (I 0 r) (I 1 r)).1) := by linarith
        simp [signedBounds, hnot, hlt]
      · have : Qabs = -evalBivR q (fieldW 0) (fieldW 1) := abs_of_neg hneg
        rw [this]
        simpa using hqhi.neg
      · have : Qabs = -evalBivR q (fieldW 0) (fieldW 1) := abs_of_neg hneg
        rw [this]
        simpa using hqlo.neg
    · refine ⟨fun r => (evalBivBox q (I 0 r) (I 1 r)).1,
              fun r => (evalBivBox q (I 0 r) (I 1 r)).2, ?_, ?_, ?_⟩
      · filter_upwards [hqlo.eventually (lt_mem_nhds hpos)] with r hr
        have hgt : 0 < (evalBivBox q (I 0 r) (I 1 r)).1 := by exact_mod_cast hr
        simp [signedBounds, hgt]
      · have : Qabs = evalBivR q (fieldW 0) (fieldW 1) := abs_of_pos hpos
        rw [this]; exact hqlo
      · have : Qabs = evalBivR q (fieldW 0) (fieldW 1) := abs_of_pos hpos
        rw [this]; exact hqhi
  obtain ⟨dSeq, DSeq, hsb_ev, hd_tend, hD_tend⟩ := hev_q
  have hc_tend : Tendsto (fun r =>
      ((max (boxDistZero (evalBivBox (bivWronskian0 p q) (I 0 r) (I 1 r)) / (DSeq r) ^ 2)
            (boxDistZero (evalBivBox (bivWronskian1 p q) (I 0 r) (I 1 r)) / (DSeq r) ^ 2) : ℚ) : ℝ))
      atTop (𝓝 Lstar) := by
    have hD2 : Tendsto (fun r => ((DSeq r : ℝ)) ^ 2) atTop (𝓝 (Qabs ^ 2)) := hD_tend.pow 2
    have hQ2_ne : Qabs ^ 2 ≠ 0 := (sq_pos_of_pos hQabs_pos).ne'
    have h0' := hd0_tend.div hD2 hQ2_ne
    have h1' := hd1_tend.div hD2 hQ2_ne
    have hm := h0'.max h1'
    have hlim_eq : max (|evalBivR (bivWronskian0 p q) (fieldW 0) (fieldW 1)| / Qabs ^ 2)
        (|evalBivR (bivWronskian1 p q) (fieldW 0) (fieldW 1)| / Qabs ^ 2) = Lstar := by
      unfold Lstar Wmax
      rw [max_div_div_right (sq_nonneg Qabs)]
    rw [hlim_eq] at hm
    exact hm.congr fun r => by push_cast; rfl
  have hC_tend : Tendsto (fun r =>
      ((max (boxMaxAbs (evalBivBox (bivWronskian0 p q) (I 0 r) (I 1 r)) / (dSeq r) ^ 2)
            (boxMaxAbs (evalBivBox (bivWronskian1 p q) (I 0 r) (I 1 r)) / (dSeq r) ^ 2) : ℚ) : ℝ))
      atTop (𝓝 Lstar) := by
    have hd2 : Tendsto (fun r => ((dSeq r : ℝ)) ^ 2) atTop (𝓝 (Qabs ^ 2)) := hd_tend.pow 2
    have hQ2_ne : Qabs ^ 2 ≠ 0 := (sq_pos_of_pos hQabs_pos).ne'
    have h0' := hm0_tend.div hd2 hQ2_ne
    have h1' := hm1_tend.div hd2 hQ2_ne
    have hm := h0'.max h1'
    have hlim_eq : max (|evalBivR (bivWronskian0 p q) (fieldW 0) (fieldW 1)| / Qabs ^ 2)
        (|evalBivR (bivWronskian1 p q) (fieldW 0) (fieldW 1)| / Qabs ^ 2) = Lstar := by
      unfold Lstar Wmax
      rw [max_div_div_right (sq_nonneg Qabs)]
    rw [hlim_eq] at hm
    exact hm.congr fun r => by push_cast; rfl
  have hdiff_tend : Tendsto (fun r =>
      2 * ((max (boxDistZero (evalBivBox (bivWronskian0 p q) (I 0 r) (I 1 r)) / (DSeq r) ^ 2)
                (boxDistZero (evalBivBox (bivWronskian1 p q) (I 0 r) (I 1 r)) / (DSeq r) ^ 2) : ℚ) : ℝ) -
      ((max (boxMaxAbs (evalBivBox (bivWronskian0 p q) (I 0 r) (I 1 r)) / (dSeq r) ^ 2)
            (boxMaxAbs (evalBivBox (bivWronskian1 p q) (I 0 r) (I 1 r)) / (dSeq r) ^ 2) : ℚ) : ℝ))
      atTop (𝓝 Lstar) := by
    simpa [show 2 * Lstar - Lstar = Lstar by ring] using (hc_tend.const_mul 2).sub hC_tend
  obtain ⟨rL, ⟨hsb_rL, hc_rL⟩, h2c_rL⟩ :=
    ((hsb_ev.and (hc_tend.eventually (lt_mem_nhds hLstar_pos))).and
      (hdiff_tend.eventually (lt_mem_nhds hLstar_pos))).exists
  let cL : ℚ := max (boxDistZero (evalBivBox (bivWronskian0 p q) (I 0 rL) (I 1 rL)) / (DSeq rL) ^ 2)
                    (boxDistZero (evalBivBox (bivWronskian1 p q) (I 0 rL) (I 1 rL)) / (DSeq rL) ^ 2)
  let CL : ℚ := max (boxMaxAbs (evalBivBox (bivWronskian0 p q) (I 0 rL) (I 1 rL)) / (dSeq rL) ^ 2)
                    (boxMaxAbs (evalBivBox (bivWronskian1 p q) (I 0 rL) (I 1 rL)) / (dSeq rL) ^ 2)
  have hcL_pos : 0 < cL := by exact_mod_cast hc_rL
  have hCL_le : CL ≤ 2 * cL := by
    have hR : (CL : ℝ) < 2 * (cL : ℝ) := by linarith
    exact (by exact_mod_cast hR.le)
  have hcert_rL : ∃ axL, bivCertify p q (I 0 rL) (I 1 rL) = some (axL, cL, CL) := by
    unfold bivCertify
    rw [hsb_rL]
    dsimp only
    rw [ite_eq_left ⟨hcL_pos, hCL_le⟩]
    exact ⟨_, rfl⟩
  obtain ⟨axL, hcertL⟩ := hcert_rL
  have heval : evalBivRatR p q (fieldW 0) (fieldW 1) =
      MvPolynomial.aeval ![fieldW 0, fieldW 1] P /
      MvPolynomial.aeval ![fieldW 0, fieldW 1] Q := by
    unfold evalBivRatR
    rw [← aeval_toMvPoly, ← aeval_toMvPoly, hp, hq]
    simp [mul_div_mul_left _ _ hLR]
  have hexp : ExponentAtMostTwo
      (MvPolynomial.aeval ![fieldW 0, fieldW 1] P /
       MvPolynomial.aeval ![fieldW 0, fieldW 1] Q) := by
    intro ε hε
    let i := encodeBivExpr p q
    refine ⟨fieldEffectiveOnset i rL cL CL ε, fun a _ hq_ge => ?_⟩
    rw [← heval]
    exact field_certified_exponent_effective i rL (decodeBivExpr_encodeBivExpr p q)
      hcertL hε a hq_ge
  exact ⟨hQW, hexp, irrational_of_exponentAtMostTwo hexp⟩

/-- **Master Unconditional Same-Selector Multivariate Theorem (Phase 91 Package E).**
On the SINGLE concrete computable guarded selector `fieldLabels` (with active generators
`W_0 = fieldW 0`, `W_1 = fieldW 1`, inactive guard label `W_2 = fieldW 2`, and infinitely
many positive classes `fieldW i`):
1. Every class `i : ℕ` occurs infinitely often on odd slots and satisfies `0 < fieldW i`;
2. `AlgebraicIndependent ℚ ![fieldW 0, fieldW 1]`;
3. `![fieldW 0, fieldW 1, fieldW 0 * fieldW 1, fieldW 0 / fieldW 1]` is jointly uniform
   in every base `b ≥ 2`;
4. Both the product `fieldW 0 * fieldW 1` and the quotient `fieldW 0 / fieldW 1` satisfy
   explicit closed-form effective exponent-2 bounds (`fieldEffectiveOnset 2 729 (2/3) 1 ε`
   and `fieldEffectiveOnset 3 729 fieldQuot_c0 fieldQuot_C0 ε`);
5. EVERY nonconstant bivariate rational image `P(W_0, W_1) / Q(W_0, W_1)` over `ℚ` is
   defined (`Q(W_0, W_1) ≠ 0`), normal in every integer base `b ≥ 2`, irrational, and has
   irrationality exponent at most `2` (hence equal to `2`). -/
theorem field_main_theorem :
    (∀ i : ℕ, Set.Infinite {m | m % 2 = 1 ∧ fieldLabels m = i} ∧ 0 < fieldW i) ∧
    AlgebraicIndependent ℚ ![fieldW 0, fieldW 1] ∧
    (∀ b, 2 ≤ b →
      JointUniform b ![fieldW 0, fieldW 1, fieldW 0 * fieldW 1, fieldW 0 / fieldW 1]) ∧
    (∀ ε : ℚ, 0 < ε → ∀ (a : ℤ) (q : ℕ), fieldEffectiveOnset 2 729 (2 / 3) 1 ε ≤ q →
      (1 : ℝ) / (q : ℝ) ^ (2 + (ε : ℝ)) < |(fieldW 0 * fieldW 1) - (a : ℝ) / (q : ℝ)|) ∧
    (∀ ε : ℚ, 0 < ε → ∀ (a : ℤ) (q : ℕ),
      fieldEffectiveOnset 3 729 fieldQuot_c0 fieldQuot_C0 ε ≤ q →
      (1 : ℝ) / (q : ℝ) ^ (2 + (ε : ℝ)) < |(fieldW 0 / fieldW 1) - (a : ℝ) / (q : ℝ)|) ∧
    (∀ P Q : MvPolynomial (Fin 2) ℚ, Q ≠ 0 → BivNonconstant P Q →
      MvPolynomial.aeval ![fieldW 0, fieldW 1] Q ≠ 0 ∧
      (∀ b, 2 ≤ b → NormalIn b
        (MvPolynomial.aeval ![fieldW 0, fieldW 1] P /
         MvPolynomial.aeval ![fieldW 0, fieldW 1] Q)) ∧
      ExponentAtMostTwo
        (MvPolynomial.aeval ![fieldW 0, fieldW 1] P /
         MvPolynomial.aeval ![fieldW 0, fieldW 1] Q) ∧
      Irrational
        (MvPolynomial.aeval ![fieldW 0, fieldW 1] P /
         MvPolynomial.aeval ![fieldW 0, fieldW 1] Q)) :=
  ⟨fun i => ⟨field_infinite_label i, fieldW_pos i⟩,
   field_algIndep,
   fun b hb => field_four_tuple_uniform b hb,
   fun _ hε a _ hq => fieldProd_exponent_effective hε a hq,
   fun _ hε a _ hq => fieldQuot_exponent_effective hε a hq,
   fun P Q hQ hW =>
     let hN := field_mvRat_normal P Q hQ hW
     let hE := field_mvRat_exponent P Q hQ hW
     ⟨hN.1, hN.2, hE.2.1, hE.2.2⟩⟩

/-! ### 3. Concrete Kernel-Verified Witnesses, Declined Guards, and Negative Controls -/

private lemma nat_sqrt_eq {n k : ℕ} (h1 : k * k ≤ n) (h2 : n < (k + 1) * (k + 1)) :
    Nat.sqrt n = k := by
  have ha : k ≤ Nat.sqrt n := Nat.le_sqrt.mpr h1
  have hb : ¬ (k + 1 ≤ Nat.sqrt n) := fun h => not_le_of_gt h2 (Nat.le_sqrt.mp h)
  omega

/-- Replay 1 (`fieldLabels` prefix + `LS-82` §7 slot-3 `(2, 0, 1)` certificate):
1. `fieldLabels 1 = 0`, `fieldLabels 3 = 0`, `fieldLabels 7 = 0`, `fieldApproximate 0 3 = 56/81`,
   `fieldApproximate 1 3 = 0`, `fieldApproximate 2 3 = 0`.
2. At `m = 3, w = 3, S0 = 2/3, S1 = 0` for `LS-82` §7's expression
   `R(x, y) = (162 x + 162 x y - 31) / 162`:
   - `bivCertify` returns `some (0, 1, 37/36)` (`axis = 0, c = 1, C = 37/36`);
   - `fieldCap (37/36) 3 = 3`, `guardMargin 1 3 = 1/162`, enlarged parent `[571/1296, 661/1296]`;
   - `findThreat` locates `some (1/2)`;
   - `fieldGuardDecision` returns `true` (selecting `(2, 0, 1)` via inactive spare `2`),
     achieving strict positive distance `> 1/162` from `1/2`, while branch 0 `(0, 2, 1)`
     violates the margin (`distBox (1/2) B0 < 1/162`). -/
theorem replay_field_prefix_and_LS82_slot3 :
    let p : BivPoly := [[-31], [162, 162]]
    let q : BivPoly := [[162]]
    fieldLabels 1 = 0 ∧ fieldLabels 3 = 0 ∧ fieldLabels 7 = 0 ∧
    fieldApproximate 0 3 = 56 / 81 ∧ fieldApproximate 1 3 = 0 ∧ fieldApproximate 2 3 = 0 ∧
    bivCertify p q (2 / 3, 2 / 3 + tailQ 3) (0, tailQ 3) = some (0, 1, 37 / 36) ∧
    fieldCap (37 / 36) 3 = 3 ∧
    guardMargin 1 3 = 1 / 162 ∧
    findThreat ((bivParentImg p q (2 / 3) 0 3 (37 / 36)).1 - guardMargin 1 3)
      ((bivParentImg p q (2 / 3) 0 3 (37 / 36)).2 + guardMargin 1 3) 3 = some (1 / 2) ∧
    fieldGuardDecision p q (2 / 3) 0 3 3 0 1 (37 / 36) = true ∧
    guardMargin 1 3 < distBox (1 / 2) (bivChildImg p q (childSums1 (2 / 3) 0 3 0) 3 3 (37 / 36)) ∧
    distBox (1 / 2) (bivChildImg p q (childSums0 (2 / 3) 0 3 0) 3 3 (37 / 36)) < guardMargin 1 3 := by
  dsimp only
  let p : BivPoly := [[-31], [162, 162]]
  let q : BivPoly := [[162]]
  have h1 : fieldLabels 1 = 0 := fieldLabels_one
  have h3 : fieldLabels 3 = 0 := fieldLabels_eq_zero_of_lt_pow216
    (lt_of_lt_of_le (by decide : 3 < 3 ^ 2) (Nat.pow_le_pow_right (by decide) (by decide)))
  have h5 : fieldLabels 5 = 0 := fieldLabels_eq_zero_of_lt_pow216
    (lt_of_lt_of_le (by decide : 5 < 3 ^ 2) (Nat.pow_le_pow_right (by decide) (by decide)))
  have h7 : fieldLabels 7 = 0 := fieldLabels_eq_zero_of_lt_pow216
    (lt_of_lt_of_le (by decide : 7 < 3 ^ 2) (Nat.pow_le_pow_right (by decide) (by decide)))
  have hap0 : fieldApproximate 0 3 = 56 / 81 := by
    norm_num [fieldApproximate, partialQFor, sum_range_succ, singleLabel, h1, h3]
  have hap1 : fieldApproximate 1 3 = 0 := by
    norm_num [fieldApproximate, partialQFor, sum_range_succ, singleLabel, h1, h3]
  have hap2 : fieldApproximate 2 3 = 0 := by
    norm_num [fieldApproximate, partialQFor, sum_range_succ, singleLabel, h1, h3]
  have hcert : bivCertify p q (2 / 3, 2 / 3 + tailQ 3) (0, tailQ 3) = some (0, 1, 37 / 36) := by
    norm_num [p, q, bivCertify, bivWronskian0, bivWronskian1, bivDeriv0, bivDeriv1,
      bivSub, bivMul, bivAdd, bivNeg, bivScaleRow, listDeriv, listMul, listAdd, listNeg,
      listScale, evalBivBox, evalBox, boxAdd, boxMul, signedBounds, boxDistZero, boxMaxAbs,
      tailQ, weightQ]
  have hcap : fieldCap (37 / 36) 3 = 3 := by
    have hfl : ⌊(1 : ℚ) / (fieldScale (37 / 36) * weightQ 3)⌋₊ = 9 := by
      rw [Nat.floor_eq_iff (by norm_num [fieldScale, weightQ])]
      norm_num [fieldScale, weightQ]
    unfold fieldCap
    rw [hfl]
    exact nat_sqrt_eq (by decide) (by decide)
  have hmarg : guardMargin 1 3 = 1 / 162 := by norm_num [guardMargin, weightQ]
  have hfind : findThreat ((bivParentImg p q (2 / 3) 0 3 (37 / 36)).1 - guardMargin 1 3)
      ((bivParentImg p q (2 / 3) 0 3 (37 / 36)).2 + guardMargin 1 3) 3 = some (1 / 2) := by
    have hr3 : List.range 3 = [0, 1, 2] := by decide
    unfold findThreat
    rw [hr3]
    have hlo0 : ⌈((bivParentImg p q (2 / 3) 0 3 (37 / 36)).1 - guardMargin 1 3) * (1 : ℚ)⌉ = 1 := by
      rw [Int.ceil_eq_iff]
      norm_num [p, q, bivParentImg, evalBivRatQ, evalBivQ, evalListQ, guardMargin, tailQ, weightQ]
    have hhi0 : ⌊((bivParentImg p q (2 / 3) 0 3 (37 / 36)).2 + guardMargin 1 3) * (1 : ℚ)⌋ = 0 := by
      rw [Int.floor_eq_iff]
      norm_num [p, q, bivParentImg, evalBivRatQ, evalBivQ, evalListQ, guardMargin, tailQ, weightQ]
    have hlo1 : ⌈((bivParentImg p q (2 / 3) 0 3 (37 / 36)).1 - guardMargin 1 3) * (2 : ℚ)⌉ = 1 := by
      rw [Int.ceil_eq_iff]
      norm_num [p, q, bivParentImg, evalBivRatQ, evalBivQ, evalListQ, guardMargin, tailQ, weightQ]
    have hhi1 : ⌊((bivParentImg p q (2 / 3) 0 3 (37 / 36)).2 + guardMargin 1 3) * (2 : ℚ)⌋ = 1 := by
      rw [Int.floor_eq_iff]
      norm_num [p, q, bivParentImg, evalBivRatQ, evalBivQ, evalListQ, guardMargin, tailQ, weightQ]
    simp only [List.findSome?_cons, Nat.cast_add, Nat.cast_zero, Nat.cast_one, zero_add]
    rw [hlo0, hhi0, show ((1 : ℚ) + 1) = 2 by norm_num, hlo1, hhi1]
    norm_num
  have hd1 : guardMargin 1 3 <
      distBox (1 / 2) (bivChildImg p q (childSums1 (2 / 3) 0 3 0) 3 3 (37 / 36)) := by
    norm_num [p, q, distBox, bivChildImg, childSums1, evalBivRatQ, evalBivQ, evalListQ,
      guardMargin, tailQ, weightQ]
  have hd0 : distBox (1 / 2) (bivChildImg p q (childSums0 (2 / 3) 0 3 0) 3 3 (37 / 36)) <
      guardMargin 1 3 := by
    norm_num [p, q, distBox, bivChildImg, childSums0, evalBivRatQ, evalBivQ, evalListQ,
      guardMargin, tailQ, weightQ]
  have hdec : fieldGuardDecision p q (2 / 3) 0 3 3 0 1 (37 / 36) = true := by
    unfold fieldGuardDecision
    dsimp only
    rw [hcap, hfind]
    dsimp only [chooseBranch]
    exact decide_eq_true (hd0.trans hd1)
  exact ⟨h1, h3, h7, hap0, hap1, hap2, hcert, hcap, hmarg, hfind, hdec, hd1, hd0⟩

/-- Replay 2 (Direct quotient guard at small parameters + negative control):
At `m = 5, w = 3, S0 = 2/3, S1 = 1/3`, for the centered quotient
`R(x, y) = (296703 x - 590500 y) / (296703 y) = x / y - (S0 + a_9) / (S1 + a_5)`
whose branch-0 center hits `0` (notice `axis = 1` with negative partial derivative
`H_1 = -296703^2 x_0 < 0`!):
1. `bivCertify` succeeds along `axis = 1` (`some (1, 194400 / 32761, 361 / 60)`);
2. `findThreat` locates `some 0`;
3. `fieldGuardDecision` returns `true` (`fieldCand1 1`, switching away from `0`);
4. Branch 1 achieves strict margin `> guardMargin c 5`, while branch 0 has `distBox 0 B0 = 0`. -/
theorem replay_quotient_guard_small_params :
    let S0 : ℚ := 2 / 3
    let S1 : ℚ := 1 / 3
    let p : BivPoly := [[0, -590500], [296703]]
    let q : BivPoly := [[0, 296703]]
    (S0 + weightQ 9) / (S1 + weightQ 5) = 590500 / 296703 ∧
    evalBivRatQ p q (S0 + weightQ 9) (S1 + weightQ 5) = 0 ∧
    bivCertify p q (S0, S0 + tailQ 5) (S1, S1 + tailQ 5) =
      some (1, 194400 / 32761, 361 / 60) ∧
    findThreat ((bivParentImg p q S0 S1 5 (361 / 60)).1 - guardMargin (194400 / 32761) 5)
      ((bivParentImg p q S0 S1 5 (361 / 60)).2 + guardMargin (194400 / 32761) 5)
      (fieldCap (361 / 60) 5) = some 0 ∧
    fieldGuardDecision p q S0 S1 5 3 1 (194400 / 32761) (361 / 60) = true ∧
    guardMargin (194400 / 32761) 5 <
      distBox 0 (bivChildImg p q (childSums1 S0 S1 5 1) 5 3 (361 / 60)) ∧
    distBox 0 (bivChildImg p q (childSums0 S0 S1 5 1) 5 3 (361 / 60)) = 0 := by
  dsimp only
  let S0 : ℚ := 2 / 3
  let S1 : ℚ := 1 / 3
  let p : BivPoly := [[0, -590500], [296703]]
  let q : BivPoly := [[0, 296703]]
  let c0 : ℚ := 194400 / 32761
  let C0 : ℚ := 361 / 60
  have hr0 : (S0 + weightQ 9) / (S1 + weightQ 5) = 590500 / 296703 := by
    norm_num [S0, S1, weightQ]
  have hroot : evalBivRatQ p q (S0 + weightQ 9) (S1 + weightQ 5) = 0 := by
    norm_num [p, q, S0, S1, evalBivRatQ, evalBivQ, evalListQ, weightQ]
  have hcert : bivCertify p q (S0, S0 + tailQ 5) (S1, S1 + tailQ 5) =
      some (1, c0, C0) := by
    norm_num [p, q, S0, S1, c0, C0, bivCertify, bivWronskian0, bivWronskian1,
      bivDeriv0, bivDeriv1, bivSub, bivMul, bivAdd, bivNeg, bivScaleRow, listDeriv,
      listMul, listAdd, listNeg, listScale, evalBivBox, evalBox, boxAdd, boxMul,
      signedBounds, boxDistZero, boxMaxAbs, tailQ, weightQ]
  have hcap : fieldCap C0 5 = 5 := by
    have hfl : ⌊(1 : ℚ) / (fieldScale C0 * weightQ 5)⌋₊ = 25 := by
      rw [Nat.floor_eq_iff (by norm_num [C0, fieldScale, weightQ])]
      norm_num [C0, fieldScale, weightQ]
    unfold fieldCap
    rw [hfl]
    exact nat_sqrt_eq (by decide) (by decide)
  have hfind : findThreat ((bivParentImg p q S0 S1 5 C0).1 - guardMargin c0 5)
      ((bivParentImg p q S0 S1 5 C0).2 + guardMargin c0 5) (fieldCap C0 5) = some 0 := by
    rw [hcap]
    have hr5 : List.range 5 = 0 :: List.range' 1 4 := by decide
    unfold findThreat
    rw [hr5, List.findSome?_cons]
    have hlo : ⌈((bivParentImg p q S0 S1 5 C0).1 - guardMargin c0 5) * ((0 + 1 : ℕ) : ℚ)⌉ = 0 := by
      rw [Int.ceil_eq_iff]
      norm_num [p, q, S0, S1, c0, C0, bivParentImg, evalBivRatQ, evalBivQ, evalListQ,
        guardMargin, tailQ, weightQ]
    have hhi : ⌊((bivParentImg p q S0 S1 5 C0).2 + guardMargin c0 5) * ((0 + 1 : ℕ) : ℚ)⌋ = 0 := by
      rw [Int.floor_eq_iff]
      norm_num [p, q, S0, S1, c0, C0, bivParentImg, evalBivRatQ, evalBivQ, evalListQ,
        guardMargin, tailQ, weightQ]
    dsimp only
    rw [hlo, hhi]
    norm_num
  have hd0 : distBox 0 (bivChildImg p q (childSums0 S0 S1 5 1) 5 3 C0) = 0 := by
    norm_num [p, q, S0, S1, C0, distBox, bivChildImg, childSums0, evalBivRatQ,
      evalBivQ, evalListQ, tailQ, weightQ]
  have hd1 : guardMargin c0 5 < distBox 0 (bivChildImg p q (childSums1 S0 S1 5 1) 5 3 C0) := by
    norm_num [p, q, S0, S1, c0, C0, distBox, bivChildImg, childSums1, evalBivRatQ,
      evalBivQ, evalListQ, guardMargin, tailQ, weightQ]
  have hdec : fieldGuardDecision p q S0 S1 5 3 1 c0 C0 = true := by
    unfold fieldGuardDecision
    dsimp only
    rw [hfind]
    dsimp only [chooseBranch]
    rw [hd0]
    exact decide_eq_true (lt_trans (by norm_num [c0, guardMargin, weightQ]) hd1)
  exact ⟨hr0, hroot, hcert, hfind, hdec, hd1, hd0⟩

/-- Replay 3 (Five distinct nontrivial declined-guard witnesses → greedy fallback, plus recovery):
1. **No spare inactive label at `r = 216` (`width 216 = 2 < 3`)**: block `j = 0` IS a reserved
   mesh rank (`slotOf 216 0 = some 0`), yet `fieldOverride 216 past 0 x = none`!
2. **Critical diagonal**: `(x - y)^2` at `m = 9, S0 = 1/3, S1 = 1/3 + U_9 / 2` declines (`c = 0`).
3. **Gradient ratio violation (`C > 2c`)**: `(x - y)^2` at `m = 9, S0 = 1/3, S1 = 1/3 + 2 U_9`
   has nonzero partials (`c > 0`) yet declines because `C = 3c > 2c`, then **recovers** at
   `S1 = 1/3 + 3 U_9` (`C = 2c`).
4. **Interior pole**: `x / (15309 y - 2)` (`LS-82` index 4) declines when `y = 2/15309` lies
   at the box endpoint, then **recovers** at `m = 15, S1 = 2/15309 + a_9`.
5. **Constant rational ratio**: `(-3 x y) / (2 x y)` declines (`H_0 = H_1 = 0`). -/
theorem replay_nontrivial_declined_guards (past : ℕ → ℕ) (x216 : Path (P 216)) :
    let sqDiff : BivPoly := [[0, 0, 1], [0, -2], [1]]
    let poleP : BivPoly := [[], [1]]
    let poleQ : BivPoly := [[-2, 15309]]
    (slotOf 216 0 = some 0 ∧ fieldOverride 216 past 0 x216 = none) ∧
    bivCertify sqDiff [[1]] (1 / 3, 1 / 3 + tailQ 9)
      (1 / 3 + tailQ 9 / 2, 1 / 3 + tailQ 9 / 2 + tailQ 9) = none ∧
    bivCertify sqDiff [[1]] (1 / 3, 1 / 3 + tailQ 9)
      (1 / 3 + 2 * tailQ 9, 1 / 3 + 3 * tailQ 9) = none ∧
    (bivCertify sqDiff [[1]] (1 / 3, 1 / 3 + tailQ 9)
      (1 / 3 + 3 * tailQ 9, 1 / 3 + 4 * tailQ 9)).isSome = true ∧
    bivCertify poleP poleQ (1 / 3, 1 / 3 + tailQ 9)
      (2 / 15309, 2 / 15309 + tailQ 9) = none ∧
    (bivCertify poleP poleQ (1 / 3, 1 / 3 + tailQ 15)
      (2 / 15309 + weightQ 9, 2 / 15309 + weightQ 9 + tailQ 15)).isSome = true ∧
    bivCertify [[], [0, -3]] [[], [0, 2]] (1 / 4, 1 / 4 + tailQ 9)
      (1 / 4, 1 / 4 + tailQ 9) = none := by
  dsimp only
  have hslot : slotOf 216 0 = some 0 := by
    have h1 := slotOf_rankOf (r := 216) (t := 0) le_rfl (by decide)
    have hr0 : rankOf 216 0 = 0 := by unfold rankOf; rw [Nat.zero_mul, Nat.zero_div]
    rwa [hr0] at h1
  have hw216_not3 : ¬ (3 ≤ width 216) := by
    have hnr : Nat.nthRoot 3 216 < 7 := by
      by_contra hge
      have : 7 ^ 3 ≤ 216 := (Nat.le_nthRoot_iff (by decide : 3 ≠ 0)).mp (not_lt.mp hge)
      omega
    unfold width K
    omega
  have hov216 : fieldOverride 216 past 0 x216 = none := by
    unfold fieldOverride
    exact dite_eq_right hw216_not3
  refine ⟨⟨hslot, hov216⟩, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;>
    norm_num [bivCertify, bivWronskian0, bivWronskian1, bivDeriv0, bivDeriv1,
      bivSub, bivMul, bivAdd, bivNeg, bivScaleRow, listDeriv, listMul, listAdd, listNeg,
      listScale, evalBivBox, evalBox, boxAdd, boxMul, signedBounds, boxDistZero, boxMaxAbs,
      tailQ, weightQ]

/-- Replay 4 (Vanishing non-selected partial derivative permitted):
For `R(x, y) = x + (3 y - 1)^2` at `S0 = 2/3, S1 = 1/3, m = 5`, `∂_1 R = 6 (3 y - 1)`
vanishes at `y = 1/3 ∈ [1/3, 1/3 + U_5]` (`0 ∈ w1Box`), yet `∂_0 R = 1` certifies along
`axis = 0`! -/
theorem replay_vanishing_other_partial_allowed :
    let p : BivPoly := [[1, -6, 9], [1]]
    let q : BivPoly := [[1]]
    let I0 : Box := (2 / 3, 2 / 3 + tailQ 5)
    let I1 : Box := (1 / 3, 1 / 3 + tailQ 5)
    boxDistZero (evalBivBox (bivWronskian1 p q) I0 I1) = 0 ∧
    (bivCertify p q I0 I1).isSome = true := by
  dsimp only
  refine ⟨?_, ?_⟩ <;>
    norm_num [bivCertify, bivWronskian0, bivWronskian1, bivDeriv0, bivDeriv1,
      bivSub, bivMul, bivAdd, bivNeg, bivScaleRow, listDeriv, listMul, listAdd, listNeg,
      listScale, evalBivBox, evalBox, boxAdd, boxMul, signedBounds, boxDistZero, boxMaxAbs,
      tailQ, weightQ]

/-- **Replay 5 (Inactive-Label Invariance + Counterexample to Dropping the Inactive-Label Check).**
1. Swapping slots among inactive labels `≥ 2` leaves `evalBivRatQ p q` of `(S0, S1)` strictly
   invariant (`evalBivRatR_inactive_invariant`).
2. **Counterexample to dropping the inactive-label check**:
   At `m = 5, w = 3, S0 = 2/3, S1 = 1/9`, take the certified linear expression
   `R(x, y) = x + y - (S0 + S1 + a_5 + a_7)`:
   - `bivCertify` succeeds with `some (0, 1, 1)` (`axis = 0, c = 1, C = 1`).
   - If one drops the inactive-label check and swaps active `axis = 0` with **active** label `1`
     (placing `(0, 1, 2)` vs `(1, 0, 2)` at `(m, m+2, m+4)`), the disclosed sums are
     `bad0 = (S0 + a_5, S1 + a_7)` and `bad1 = (S0 + a_7, S1 + a_5)`, which give
     `R(bad0) = R(bad1) = 0` (**zero branch separation**!), so **BOTH** candidate boxes contain
     the rational threat `0` (`distBox 0 B_bad0 = 0 ∧ distBox 0 B_bad1 = 0`)!
   - By contrast, swapping active `axis = 0` with **inactive** label `2` (`childSums0` `(0, 2, 1)`
     vs `childSums1` `(2, 0, 1)`) leaves active label `1` fixed at `m + 4 = 9` and achieves
     strict rational avoidance `guardMargin 1 5 < distBox 0 B_chosen`! -/
theorem replay_inactive_label_invariance_and_counterexample :
    let S0 : ℚ := 2 / 3
    let S1 : ℚ := 1 / 9
    let p : BivPoly := [[-59671, 76545], [76545]]
    let q : BivPoly := [[76545]]
    let bad0 : ℚ × ℚ := (S0 + weightQ 5, S1 + weightQ 7)
    let bad1 : ℚ × ℚ := (S0 + weightQ 7, S1 + weightQ 5)
    S0 + S1 + weightQ 5 + weightQ 7 = 59671 / 76545 ∧
    bivCertify p q (S0, S0 + tailQ 5) (S1, S1 + tailQ 5) = some (0, 1, 1) ∧
    evalBivRatQ p q bad0.1 bad0.2 = 0 ∧
    evalBivRatQ p q bad1.1 bad1.2 = 0 ∧
    distBox 0 (bivChildImg p q bad0 5 3 1) = 0 ∧
    distBox 0 (bivChildImg p q bad1 5 3 1) = 0 ∧
    (let dec := fieldGuardDecision p q S0 S1 5 3 0 1 1
     let chosen := if dec then childSums1 S0 S1 5 0 else childSums0 S0 S1 5 0
     guardMargin 1 5 < distBox 0 (bivChildImg p q chosen 5 3 1)) := by
  dsimp only
  let S0 : ℚ := 2 / 3
  let S1 : ℚ := 1 / 9
  let p : BivPoly := [[-59671, 76545], [76545]]
  let q : BivPoly := [[76545]]
  have ht_val : S0 + S1 + weightQ 5 + weightQ 7 = 59671 / 76545 := by
    norm_num [S0, S1, weightQ]
  have hcert : bivCertify p q (S0, S0 + tailQ 5) (S1, S1 + tailQ 5) = some (0, 1, 1) := by
    norm_num [p, q, S0, S1, bivCertify, bivWronskian0, bivWronskian1, bivDeriv0, bivDeriv1,
      bivSub, bivMul, bivAdd, bivNeg, bivScaleRow, listDeriv, listMul, listAdd, listNeg,
      listScale, evalBivBox, evalBox, boxAdd, boxMul, signedBounds, boxDistZero, boxMaxAbs,
      tailQ, weightQ]
  have hb0 : evalBivRatQ p q (S0 + weightQ 5) (S1 + weightQ 7) = 0 := by
    norm_num [p, q, S0, S1, evalBivRatQ, evalBivQ, evalListQ, weightQ]
  have hb1 : evalBivRatQ p q (S0 + weightQ 7) (S1 + weightQ 5) = 0 := by
    norm_num [p, q, S0, S1, evalBivRatQ, evalBivQ, evalListQ, weightQ]
  have hd_bad0 : distBox 0 (bivChildImg p q (S0 + weightQ 5, S1 + weightQ 7) 5 3 1) = 0 := by
    norm_num [p, q, S0, S1, distBox, bivChildImg, evalBivRatQ, evalBivQ, evalListQ,
      tailQ, weightQ]
  have hd_bad1 : distBox 0 (bivChildImg p q (S0 + weightQ 7, S1 + weightQ 5) 5 3 1) = 0 := by
    norm_num [p, q, S0, S1, distBox, bivChildImg, evalBivRatQ, evalBivQ, evalListQ,
      tailQ, weightQ]
  have hcap : fieldCap 1 5 = 12 := by
    have hfl : ⌊(1 : ℚ) / (fieldScale 1 * weightQ 5)⌋₊ = 151 := by
      rw [Nat.floor_eq_iff (by norm_num [fieldScale, weightQ])]
      norm_num [fieldScale, weightQ]
    unfold fieldCap
    rw [hfl]
    exact nat_sqrt_eq (by decide) (by decide)
  have hfind : findThreat ((bivParentImg p q S0 S1 5 1).1 - guardMargin 1 5)
      ((bivParentImg p q S0 S1 5 1).2 + guardMargin 1 5) (fieldCap 1 5) = some 0 := by
    rw [hcap]
    have hr12 : List.range 12 = 0 :: List.range' 1 11 := by decide
    unfold findThreat
    rw [hr12, List.findSome?_cons]
    have hlo : ⌈((bivParentImg p q S0 S1 5 1).1 - guardMargin 1 5) * ((0 + 1 : ℕ) : ℚ)⌉ = 0 := by
      rw [Int.ceil_eq_iff]
      norm_num [p, q, S0, S1, bivParentImg, evalBivRatQ, evalBivQ, evalListQ, guardMargin,
        tailQ, weightQ]
    have hhi : ⌊((bivParentImg p q S0 S1 5 1).2 + guardMargin 1 5) * ((0 + 1 : ℕ) : ℚ)⌋ = 0 := by
      rw [Int.floor_eq_iff]
      norm_num [p, q, S0, S1, bivParentImg, evalBivRatQ, evalBivQ, evalListQ, guardMargin,
        tailQ, weightQ]
    dsimp only
    rw [hlo, hhi]
    norm_num
  have hgood : guardMargin 1 5 <
      distBox 0 (bivChildImg p q
        (if fieldGuardDecision p q S0 S1 5 3 0 1 1
         then childSums1 S0 S1 5 0 else childSums0 S0 S1 5 0) 5 3 1) := by
    have hdec : fieldGuardDecision p q S0 S1 5 3 0 1 1 = true := by
      unfold fieldGuardDecision
      dsimp only
      rw [hfind]
      dsimp only [chooseBranch]
      refine decide_eq_true ?_
      norm_num [p, q, S0, S1, distBox, bivChildImg, childSums0, childSums1, evalBivRatQ,
        evalBivQ, evalListQ, tailQ, weightQ]
    rw [hdec, ite_eq_left rfl]
    norm_num [p, q, S0, S1, distBox, bivChildImg, childSums1, evalBivRatQ, evalBivQ, evalListQ,
      guardMargin, tailQ, weightQ]
  exact ⟨ht_val, hcert, hb0, hb1, hd_bad0, hd_bad1, hgood⟩

/-- Replay 6 (Joint dependency negative control vs independent product/quotient pair):
Equal coordinates `(W_0 * W_1, W_0 * W_1)` fail `PairNormalIn` in every base, whereas
`(W_0 * W_1, W_0 / W_1)` satisfies `PairNormalIn` in every base `b ≥ 2`. -/
theorem replay_dependent_pair_negative_control (b : ℕ) (hb : 2 ≤ b) :
    ¬ PairNormalIn b (fieldW 0 * fieldW 1) (fieldW 0 * fieldW 1) ∧
    PairNormalIn b (fieldW 0 * fieldW 1) (fieldW 0 / fieldW 1) :=
  ⟨not_pairNormalIn_self b (fieldW 0 * fieldW 1), field_prod_quot_pairNormal b hb⟩

end NormalityChecker.Phase91Field
