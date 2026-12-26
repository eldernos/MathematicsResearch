module

public import NormalityChecker.Phase90GuardSpec

/-!
# Phase 90 Guard Theorem: Unconditional Same-Selector Joint Normality and Exponent Two

Combines the forced-choice budget theorem (`Phase90GuardBudget`) and the finite
rational guard bridge (`Phase90GuardBridge`) on the SINGLE concrete computable
guarded selector `guardLabels` (`Phase90GuardSpec`, class-zero value `guardX`):

1. **Joint normality through all degrees & polynomial normality** (unconditional):
   - Every finite power tuple `(guardX, guardX^2, ..., guardX^D)` is jointly
     uniform and obeys the simultaneous overlapping (and strictly-inside) word
     laws in every integer base `b ≥ 2`.
   - For every `P : Polynomial ℚ`, `NormalIn b (Polynomial.aeval guardX P) ↔ 0 < P.natDegree`.
   - `Transcendental ℚ guardX`.
   - Joint uniformity and word laws for every finite tuple of rational polynomials
     whose nonzero integer combinations are nonconstant.

2. **Irrationality exponent two** on the EXACT SAME `guardX` (unconditional):
   - Explicit closed-form effective onset `effectiveOnset 0 216 1 1 ε` for `guardX`.
   - Explicit closed-form effective onset `effectiveOnset 1 216 1 2 ε` for `guardX ^ 2`.
   - Explicit effective onset from any certified shell `(rL, c0, C0)` for any
     integer-list rational expression.
   - Unconditional definedness (`aeval guardX Q ≠ 0`), irrationality, and
     irrationality exponent at most two (both approximation-error and linear-form
     versions) for EVERY nonconstant rational image `P(guardX) / Q(guardX)`.

3. **Concrete Lean replays and controls:**
   - Non-greedy forced choice on `descendWith` vs greedy `descend`,
   - Failed guard certifications (critical point, pole, constant, zero denominator)
     and recovery after interval shrinkage,
   - Ordinary greedy step at an unreserved block in shell 216,
   - Active rational guard avoiding a threatened zero at `m = 5, w = 2` with a
     negative control where the unchosen branch violates the margin.
-/

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase90Guard
open Phase85Deterministic Phase84ConcreteMean Phase85Mesh Phase85Patterns
open Phase86Det Phase89Joint Phase88Boxes SimpleNormalityKernel
open Phase87Square (partialQ)

/-! ### 1. Joint normality, words, polynomials, and transcendence on `guardX` -/

theorem guard_powers_fourier (b : ℕ) (hb : 2 ≤ b) {D : ℕ} (c : Fin D → ℤ) (hc : c ≠ 0) :
    Tendsto (mean (fun n => phase ((b : ℝ) ^ n * ∑ i, (c i : ℝ) * guardX ^ (i.val + 1))))
      atTop (𝓝 0) :=
  perturbed_powers_fourier guardOverride guard_budgetSmall b hb c hc

theorem guard_powers_normal (b : ℕ) (hb : 2 ≤ b) {D : ℕ} (c : Fin D → ℤ) (hc : c ≠ 0) :
    NormalIn b (∑ i, (c i : ℝ) * guardX ^ (i.val + 1)) :=
  perturbed_powers_normal guardOverride guard_budgetSmall b hb c hc

theorem guard_powers_uniform (b : ℕ) (hb : 2 ≤ b) (D : ℕ) :
    JointUniform b (fun i : Fin D => guardX ^ (i.val + 1)) :=
  perturbed_powers_uniform guardOverride guard_budgetSmall b hb D

theorem guard_powers_box (b : ℕ) (hb : 2 ≤ b) {D : ℕ} (a z : Fin D → ℝ)
    (ha : ∀ i, 0 ≤ a i) (haz : ∀ i, a i ≤ z i) (hz : ∀ i, z i ≤ 1) :
    Tendsto (fun N : ℕ => (((range N).filter (fun n => ∀ i,
        a i ≤ Int.fract ((b : ℝ) ^ n * guardX ^ (i.val + 1)) ∧
        Int.fract ((b : ℝ) ^ n * guardX ^ (i.val + 1)) < z i)).card : ℝ) / N)
      atTop (𝓝 (∏ i, (z i - a i))) :=
  perturbed_powers_box guardOverride guard_budgetSmall b hb a z ha haz hz

theorem guard_powers_words (b : ℕ) (hb : 2 ≤ b) {D : ℕ} (k v : Fin D → ℕ)
    (hv : ∀ i, v i < b ^ k i) :
    Tendsto (fun N : ℕ => (((range N).filter
        (fun n => ∀ i, wordAt b (k i) (guardX ^ (i.val + 1)) n = v i)).card : ℝ) / N)
      atTop (𝓝 (1 / (b : ℝ) ^ ∑ i, k i)) :=
  perturbed_powers_words guardOverride guard_budgetSmall b hb k v hv

theorem guard_powers_inside (b : ℕ) (hb : 2 ≤ b) {D : ℕ} (k v : Fin D → ℕ)
    (hv : ∀ i, v i < b ^ k i) :
    Tendsto (fun N : ℕ => (((range (N - (univ.sup k - 1))).filter
        (fun n => ∀ i, wordAt b (k i) (guardX ^ (i.val + 1)) n = v i)).card : ℝ) / N)
      atTop (𝓝 (1 / (b : ℝ) ^ ∑ i, k i)) :=
  perturbed_powers_inside guardOverride guard_budgetSmall b hb k v hv

theorem guard_fourth_uniform (b : ℕ) (hb : 2 ≤ b) :
    JointUniform b ![guardX, guardX ^ 2, guardX ^ 3, guardX ^ 4] := by
  have he : (fun i : Fin 4 => guardX ^ (i.val + 1)) =
      ![guardX, guardX ^ 2, guardX ^ 3, guardX ^ 4] := by
    funext i
    fin_cases i <;> simp
  rw [← he]
  exact guard_powers_uniform b hb 4

theorem guard_fourth_words (b : ℕ) (hb : 2 ≤ b) {k l m p u v w y : ℕ}
    (hu : u < b ^ k) (hv : v < b ^ l) (hw : w < b ^ m) (hy : y < b ^ p) :
    Tendsto (fun N : ℕ => (((range N).filter (fun n => wordAt b k guardX n = u ∧
        wordAt b l (guardX ^ 2) n = v ∧ wordAt b m (guardX ^ 3) n = w ∧
        wordAt b p (guardX ^ 4) n = y)).card : ℝ) / N)
      atTop (𝓝 (1 / (b : ℝ) ^ (k + l + m + p))) := by
  have R := Phase88Joint.words_of_jointUniform hb (guard_fourth_uniform b hb)
    ![k, l, m, p] ![u, v, w, y] (by simp [Fin.forall_fin_succ, hu, hv, hw, hy])
  simpa [Fin.sum_univ_succ, Fin.forall_fin_succ, add_assoc] using R

theorem guard_polynomial_normal_iff (b : ℕ) (hb : 2 ≤ b) (P : Polynomial ℚ) :
    NormalIn b (Polynomial.aeval guardX P) ↔ 0 < P.natDegree :=
  perturbed_polynomial_normal_iff guardOverride guard_budgetSmall b hb P

theorem guard_X_transcendental : Transcendental ℚ guardX :=
  perturbed_X_transcendental guardOverride guard_budgetSmall

theorem guard_polynomial_uniform (b : ℕ) (hb : 2 ≤ b) {d : ℕ} (P : Fin d → Polynomial ℚ)
    (hP : ∀ t : Fin d → ℤ, t ≠ 0 →
      0 < (∑ i, Polynomial.C (t i : ℚ) * P i).natDegree) :
    JointUniform b (fun i => Polynomial.aeval guardX (P i)) :=
  perturbed_polynomial_uniform guardOverride guard_budgetSmall b hb P hP

theorem guard_polynomial_words (b : ℕ) (hb : 2 ≤ b) {d : ℕ} (P : Fin d → Polynomial ℚ)
    (hP : ∀ t : Fin d → ℤ, t ≠ 0 →
      0 < (∑ i, Polynomial.C (t i : ℚ) * P i).natDegree)
    (k v : Fin d → ℕ) (hv : ∀ i, v i < b ^ k i) :
    Tendsto (fun N : ℕ => (((range N).filter
        (fun n => ∀ i, wordAt b (k i)
          (Polynomial.aeval guardX (P i)) n = v i)).card : ℝ) / N)
      atTop (𝓝 (1 / (b : ℝ) ^ ∑ i, k i)) :=
  perturbed_polynomial_words guardOverride guard_budgetSmall b hb P hP k v hv

/-! ### 2. Irrationality exponent two on the SAME `guardX` -/

/-- Irrationality exponent at most `2` (approximation-error form):
for every rational `ε > 0`, eventually `|y - a/q| > 1 / q^(2 + ε)`. -/
def ExponentAtMostTwo (y : ℝ) : Prop :=
  ∀ ε : ℚ, 0 < ε → ∃ q0 : ℕ, ∀ (a : ℤ) (q : ℕ), q0 ≤ q →
    (1 : ℝ) / (q : ℝ) ^ (2 + (ε : ℝ)) < |y - (a : ℝ) / (q : ℝ)|

/-- Equivalent linear-form version: eventually `|q * y - a| > 1 / q^(1 + ε)`. -/
theorem linear_form_of_approx {y : ℝ} {ε : ℚ} {a : ℤ} {q : ℕ} (hq : 1 ≤ q)
    (h : (1 : ℝ) / (q : ℝ) ^ (2 + (ε : ℝ)) < |y - (a : ℝ) / (q : ℝ)|) :
    (1 : ℝ) / (q : ℝ) ^ (1 + (ε : ℝ)) < |(q : ℝ) * y - (a : ℝ)| := by
  have hqpos : 0 < q := by omega
  have hqR : (0 : ℝ) < (q : ℝ) := by exact_mod_cast hqpos
  have hlin := (approx_iff_linear_form hqpos).mp h
  have heq : (q : ℝ) * ((1 : ℝ) / (q : ℝ) ^ (2 + (ε : ℝ))) =
      (1 : ℝ) / (q : ℝ) ^ (1 + (ε : ℝ)) := by
    have hpow : (q : ℝ) ^ (2 + (ε : ℝ)) = (q : ℝ) * (q : ℝ) ^ (1 + (ε : ℝ)) := by
      rw [show (2 : ℝ) + (ε : ℝ) = 1 + (1 + (ε : ℝ)) by ring, Real.rpow_add hqR, Real.rpow_one]
    rw [hpow]
    field_simp
  rwa [heq] at hlin

/-- Any real with `ExponentAtMostTwo y` is irrational (excluding every rational `r : ℚ`). -/
theorem irrational_of_exponentAtMostTwo {y : ℝ} (h : ExponentAtMostTwo y) : Irrational y := by
  rintro ⟨r, rfl⟩
  obtain ⟨q0, hq0⟩ := h 1 zero_lt_one
  let k : ℕ := max 1 q0
  let q : ℕ := k * r.den
  let a : ℤ := (k : ℤ) * r.num
  have hq_ge : q0 ≤ q := by
    have hk : q0 ≤ k := le_max_right 1 q0
    have hd : 1 ≤ r.den := r.pos
    exact hk.trans (Nat.le_mul_of_pos_right k hd)
  have hbd := hq0 a q hq_ge
  have hval : (r : ℝ) = (a : ℝ) / (q : ℝ) := by
    have hkpos : (0 : ℝ) < (k : ℝ) := by exact_mod_cast (show 0 < k by omega)
    have hdpos : (0 : ℝ) < (r.den : ℝ) := by exact_mod_cast r.pos
    have hr : (r : ℝ) = (r.num : ℝ) / (r.den : ℝ) := by
      exact_mod_cast (Rat.num_div_den r).symm
    rw [hr]
    unfold a q
    push_cast
    field_simp
  rw [hval, sub_self, abs_zero] at hbd
  have hqpos : (0 : ℝ) < (q : ℝ) := by
    have hk1 : 1 ≤ k := le_max_left 1 q0
    have : 0 < q := Nat.mul_pos hk1 r.pos
    exact_mod_cast this
  have hpos : (0 : ℝ) < 1 / (q : ℝ) ^ (2 + ((1 : ℚ) : ℝ)) := by positivity
  linarith

/-- **Effective Onset Theorem from any Certified Shell.**
If `decodeExpr i = (p, q)` and `certify p q [S_L, S_L + tailQ (3^rL)] = some (c0, C0)`
at shell `rL`, then for EVERY rational `ε > 0`, EVERY `a : ℤ`, and EVERY
`q_den ≥ effectiveOnset i rL c0 C0 ε`:
`1 / q_den^(2 + ε) < |evalR p q guardX - a / q_den|`. -/
theorem guard_certified_exponent_effective (i rL : ℕ) {p q : List ℤ}
    (hdec : decodeExpr i = (p, q)) {c0 C0 : ℚ}
    (hcert : certify p q (partialQ guardLabels (3 ^ rL - 1),
      partialQ guardLabels (3 ^ rL - 1) + tailQ (3 ^ rL)) = some (c0, C0))
    {ε : ℚ} (hε : 0 < ε) (a : ℤ) {q_den : ℕ}
    (hq : effectiveOnset i rL c0 C0 ε ≤ q_den) :
    (1 : ℝ) / (q_den : ℝ) ^ (2 + (ε : ℝ)) < |evalR p q guardX - (a : ℝ) / (q_den : ℝ)| := by
  have hmL_odd : (3 ^ rL) % 2 = 1 := odd_pow3 rL
  have hmL_pos : 0 < 3 ^ rL := by positivity
  have hIL : partialQ guardLabels (3 ^ rL - 1) ≤
      partialQ guardLabels (3 ^ rL - 1) + tailQ (3 ^ rL) :=
    le_add_of_nonneg_right (tailQ_pos hmL_pos).le
  obtain ⟨hc0, _, hC0, _, _⟩ := certify_spec p q hIL hcert
  let rStar := effectiveStartShell i rL ε
  have hrStar216 : 216 ≤ rStar := le_trans (le_max_left _ _) (le_max_left _ _)
  have hrStar_rL : rL + 1 ≤ rStar := le_trans (le_max_right _ _) (le_max_left _ _)
  have hrStarP : 2 ^ (i + 1) ≤ rStar :=
    le_trans (by omega) (le_trans (le_max_left _ _) (le_max_right _ _))
  refine denominator_coverage_effective i rL hc0 hC0 hε (fun n => ?_) a hq
  set rt := nthOffer i (effectiveStartShell i rL ε) n
  set m := offerSlot rt.1 rt.2
  have hspec := nthOffer_spec i rStar hrStar216 hrStarP n
  have hr_ge : rStar ≤ rt.1 := hspec.1
  have ht_lt : rt.2 < rt.1 := hspec.2.1
  have htz : trailingZeros (rt.2 + 1) = i := nthOffer_trailingZeros i rStar hrStar216 hrStarP n
  have hm_odd : m % 2 = 1 := offerSlot_odd rt.1 rt.2
  have hm_pos : 0 < m := by omega
  have hrL_le : rL ≤ rt.1 := by omega
  have hm_ge : 3 ^ rL ≤ m := by
    have h1 : 3 ^ rL ≤ 3 ^ rt.1 := Nat.pow_le_pow_right (by decide) hrL_le
    have h2 : 3 ^ rt.1 ≤ m := by
      change 3 ^ rt.1 ≤ first rt.1 (rankOf rt.1 rt.2)
      unfold first
      omega
    exact h1.trans h2
  let Im : Box := (partialQ guardLabels (m - 1), partialQ guardLabels (m - 1) + tailQ m)
  let IL : Box := (partialQ guardLabels (3 ^ rL - 1), partialQ guardLabels (3 ^ rL - 1) + tailQ (3 ^ rL))
  have hnest : boxSub Im IL :=
    parentBox_nest guardLabels hmL_odd hm_odd hm_ge
  have hIm : Im.1 ≤ Im.2 :=
    le_add_of_nonneg_right (tailQ_pos hm_pos).le
  obtain ⟨c', C', hcert', hc_ge, hC_le⟩ := certify_mono p q (I' := Im) (I := IL) hIm hnest hcert
  obtain ⟨_, _, hC'1, _, _⟩ := certify_spec p q (I := Im) hIm hcert'
  refine ⟨c', C', hc_ge, hC_le, lt_of_lt_of_le zero_lt_one hC'1, fun a' q' hq'1 hq'Q => ?_⟩
  have hfire := guard_offer_margin (r := rt.1) (t := rt.2) (by omega) ht_lt
    (c := c') (C := C') (by dsimp only; rw [htz, hdec]; exact hcert') a' hq'1 hq'Q
  dsimp only at hfire
  rw [htz, hdec] at hfire
  exact hfire

/-- **Explicit Closed-Form Exponent-2 Theorem for `guardX`.** -/
theorem guardX_exponent_effective {ε : ℚ} (hε : 0 < ε) (a : ℤ) {q : ℕ}
    (hq : effectiveOnset 0 216 1 1 ε ≤ q) :
    (1 : ℝ) / (q : ℝ) ^ (2 + (ε : ℝ)) < |guardX - (a : ℝ) / (q : ℝ)| := by
  have h := guard_certified_exponent_effective 0 216 (p := exprX.1) (q := exprX.2) rfl
    (certify_exprX _) hε a hq
  simpa only [evalR_exprX] using h

theorem guardX_exponentAtMostTwo : ExponentAtMostTwo guardX :=
  fun ε hε => ⟨effectiveOnset 0 216 1 1 ε, fun a _ hq => guardX_exponent_effective hε a hq⟩

theorem guardX_linear_effective {ε : ℚ} (hε : 0 < ε) (a : ℤ) {q : ℕ}
    (hq : effectiveOnset 0 216 1 1 ε ≤ q) :
    (1 : ℝ) / (q : ℝ) ^ (1 + (ε : ℝ)) < |(q : ℝ) * guardX - (a : ℝ)| := by
  have hq1 : 1 ≤ q := (le_trans (le_max_left _ _) (le_max_right _ _)).trans hq
  exact linear_form_of_approx hq1 (guardX_exponent_effective hε a hq)

/-- **Explicit Closed-Form Exponent-2 Theorem for `guardX ^ 2`.** -/
theorem guardX_sq_exponent_effective {ε : ℚ} (hε : 0 < ε) (a : ℤ) {q : ℕ}
    (hq : effectiveOnset 1 216 1 2 ε ≤ q) :
    (1 : ℝ) / (q : ℝ) ^ (2 + (ε : ℝ)) < |guardX ^ 2 - (a : ℝ) / (q : ℝ)| := by
  -- Certify `exprXSq` at the tiny slot `m0 = 3` (`I_3 = [2/3, 25/36] ⊆ [2/3, 1]`),
  -- then propagate by `parentBox_nest` to every offer `m ≥ 3^216 ≥ 3`.
  have h2_eq : partialQ guardLabels 2 = 2 / 3 := by
    have hl1 : guardLabels 1 = 0 := perturbedLabels_one guardOverride
    norm_num [partialQ, sum_range_succ, singleLabel, hl1]
  have ht3 : tailQ 3 = 1 / 36 := by norm_num [tailQ, weightQ]
  let I3 : Box := (partialQ guardLabels (3 - 1), partialQ guardLabels (3 - 1) + tailQ 3)
  have hlo : (2 / 3 : ℚ) ≤ I3.1 := by
    show (2 / 3 : ℚ) ≤ partialQ guardLabels 2
    rw [h2_eq]
  have hhi_le : I3.2 ≤ 1 := by
    show partialQ guardLabels 2 + tailQ 3 ≤ 1
    rw [h2_eq, ht3]
    norm_num
  have hvalid : I3.1 ≤ I3.2 := by
    show partialQ guardLabels 2 ≤ partialQ guardLabels 2 + tailQ 3
    rw [h2_eq, ht3]
    norm_num
  obtain ⟨c0, C0, hcert, hc0_ge, hC0_le⟩ := certify_exprXSq hlo hvalid
  have hC0_le2 : C0 ≤ 2 := hC0_le.trans (max_le (by norm_num) (by linarith))
  let rStar := effectiveStartShell 1 216 ε
  have hrStar216 : 216 ≤ rStar := le_trans (le_max_left _ _) (le_max_left _ _)
  have hrStarP : 2 ^ 2 ≤ rStar :=
    le_trans (by omega) (le_trans (le_max_left _ _) (le_max_right _ _))
  have hcov := denominator_coverage_effective 1 216 (c0 := 1) (C0 := 2) zero_lt_one (by norm_num) hε
    (y := evalR exprXSq.1 exprXSq.2 guardX) (fun n => by
      set rt := nthOffer 1 (effectiveStartShell 1 216 ε) n
      set m := offerSlot rt.1 rt.2
      have hspec := nthOffer_spec 1 rStar hrStar216 hrStarP n
      have hr_ge : rStar ≤ rt.1 := hspec.1
      have ht_lt : rt.2 < rt.1 := hspec.2.1
      have htz : trailingZeros (rt.2 + 1) = 1 := nthOffer_trailingZeros 1 rStar hrStar216 hrStarP n
      have hm_odd : m % 2 = 1 := offerSlot_odd rt.1 rt.2
      have hm_pos' : 0 < m := by omega
      have hm_ge : 3 ≤ m := by
        have h1' : 3 ^ 1 ≤ 3 ^ rt.1 := Nat.pow_le_pow_right (by decide) (by omega)
        have h2' : 3 ^ rt.1 ≤ m := by
          change 3 ^ rt.1 ≤ first rt.1 (rankOf rt.1 rt.2)
          unfold first
          omega
        omega
      let Im : Box := (partialQ guardLabels (m - 1), partialQ guardLabels (m - 1) + tailQ m)
      have hnest : boxSub Im I3 :=
        parentBox_nest guardLabels (by decide) hm_odd hm_ge
      have hIm : Im.1 ≤ Im.2 :=
        le_add_of_nonneg_right (tailQ_pos hm_pos').le
      obtain ⟨c', C', hcert', hc_ge, hC_le⟩ :=
        certify_mono exprXSq.1 exprXSq.2 (I' := Im) (I := I3) hIm hnest hcert
      obtain ⟨_, _, hC'1, _, _⟩ := certify_spec exprXSq.1 exprXSq.2 (I := Im) hIm hcert'
      refine ⟨c', C', hc0_ge.trans hc_ge, hC_le.trans hC0_le2,
        lt_of_lt_of_le zero_lt_one hC'1, fun a' q' hq'1 hq'Q => ?_⟩
      have hfire := guard_offer_margin (r := rt.1) (t := rt.2) (by omega) ht_lt
        (c := c') (C := C') (by dsimp only; rw [htz]; exact hcert') a' hq'1 hq'Q
      dsimp only at hfire
      rw [htz] at hfire
      exact hfire) a hq
  simpa only [evalR_exprXSq] using hcov

theorem guardX_sq_exponentAtMostTwo : ExponentAtMostTwo (guardX ^ 2) :=
  fun ε hε => ⟨effectiveOnset 1 216 1 2 ε, fun a _ hq => guardX_sq_exponent_effective hε a hq⟩

/-- **Unconditional All-Rational-Images Exponent-2 Theorem on `guardX`.**
For EVERY pair of rational polynomials `P, Q : Polynomial ℚ` with `Q ≠ 0` and
nonvanishing Wronskian `P' * Q - P * Q' ≠ 0` (i.e. nonconstant rational function
`R = P / Q`):
1. `Polynomial.aeval guardX Q ≠ 0` (no pole at `guardX`),
2. `ExponentAtMostTwo (Polynomial.aeval guardX P / Polynomial.aeval guardX Q)`,
3. `Irrational (Polynomial.aeval guardX P / Polynomial.aeval guardX Q)`. -/
theorem guard_rational_image_exponent (P Q : Polynomial ℚ) (hQ : Q ≠ 0)
    (hW : Polynomial.derivative P * Q - P * Polynomial.derivative Q ≠ 0) :
    Polynomial.aeval guardX Q ≠ 0 ∧
    ExponentAtMostTwo (Polynomial.aeval guardX P / Polynomial.aeval guardX Q) ∧
    Irrational (Polynomial.aeval guardX P / Polynomial.aeval guardX Q) := by
  have htrans := guard_X_transcendental
  have haeval_ne (R : Polynomial ℚ) (hR : R ≠ 0) : Polynomial.aeval guardX R ≠ 0 := fun hz =>
    htrans ⟨R, hR, hz⟩
  have hQX : Polynomial.aeval guardX Q ≠ 0 := haeval_ne Q hQ
  obtain ⟨L, p, q, hL, hp, hq⟩ := exists_int_lists_of_polys P Q
  have hLQ : (L : ℚ) ≠ 0 := by exact_mod_cast hL.ne'
  have hLR : (L : ℝ) ≠ 0 := by exact_mod_cast hL.ne'
  have hq_ne : toPoly q ≠ 0 := by
    rw [hq]
    exact mul_ne_zero (Polynomial.C_ne_zero.mpr hLQ) hQ
  have hw_ne : toPoly (wronskian p q) ≠ 0 := by
    rw [toPoly_wronskian, hp, hq, Polynomial.derivative_C_mul, Polynomial.derivative_C_mul]
    have hfac : Polynomial.C (L : ℚ) * Polynomial.derivative P * (Polynomial.C (L : ℚ) * Q) -
        Polynomial.C (L : ℚ) * P * (Polynomial.C (L : ℚ) * Polynomial.derivative Q) =
        Polynomial.C ((L : ℚ) ^ 2) * (Polynomial.derivative P * Q - P * Polynomial.derivative Q) := by
      rw [map_pow]; ring
    rw [hfac]
    exact mul_ne_zero (Polynomial.C_ne_zero.mpr (pow_ne_zero 2 hLQ)) hW
  have hqX : Polynomial.aeval guardX (toPoly q) ≠ 0 := haeval_ne (toPoly q) hq_ne
  have hwX : Polynomial.aeval guardX (toPoly (wronskian p q)) ≠ 0 :=
    haeval_ne (toPoly (wronskian p q)) hw_ne
  -- Boxes `I r = [partialQ guardLabels (3^r - 1), partialQ guardLabels (3^r - 1) + tailQ (3^r)]`
  -- shrink to `guardX` as `r → ∞`.
  let I : ℕ → Box := fun r =>
    (partialQ guardLabels (3 ^ r - 1), partialQ guardLabels (3 ^ r - 1) + tailQ (3 ^ r))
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
  have hlo_tend : Tendsto (fun r : ℕ => ((I r).1 : ℝ)) atTop (𝓝 guardX) := by
    have hsub : Tendsto (fun r : ℕ => guardX - (tailQ (3 ^ r) : ℝ)) atTop (𝓝 guardX) := by
      simpa using tendsto_const_nhds.sub htail_zero
    refine tendsto_of_tendsto_of_tendsto_of_le_of_le hsub tendsto_const_nhds ?_ ?_
    · intro r
      have hm := tail_enclosure guardLabels (odd_pow3 r)
      have h2 : guardX ≤ (partialQ guardLabels (3 ^ r - 1) : ℝ) + (tailQ (3 ^ r) : ℝ) := by
        change value guardLabels (singleLabel 0) ≤ _
        simpa [Rat.cast_add] using hm.2
      change guardX - (tailQ (3 ^ r) : ℝ) ≤ (partialQ guardLabels (3 ^ r - 1) : ℝ)
      linarith
    · intro r
      exact (tail_enclosure guardLabels (odd_pow3 r)).1
  have hhi_tend : Tendsto (fun r : ℕ => ((I r).2 : ℝ)) atTop (𝓝 guardX) := by
    have hadd : Tendsto (fun r : ℕ => ((I r).1 : ℝ) + (tailQ (3 ^ r) : ℝ)) atTop (𝓝 guardX) := by
      simpa using hlo_tend.add htail_zero
    refine hadd.congr fun r => ?_
    simp [I]
  -- Eventual sign separation of `evalBox q (I r)` and `evalBox (wronskian p q) (I r)`
  have hsign (cs : List ℤ) (hcs : Polynomial.aeval guardX (toPoly cs) ≠ 0) :
      ∀ᶠ r in atTop, (signedBounds (evalBox cs (I r))).isSome := by
    obtain ⟨h1, h2⟩ := evalBox_tendsto cs hlo_tend hhi_tend
    rcases lt_or_gt_of_ne hcs with hneg | hpos
    · filter_upwards [h2.eventually (gt_mem_nhds hneg)] with r hr
      have hlt : (evalBox cs (I r)).2 < 0 := by exact_mod_cast hr
      unfold signedBounds
      split_ifs <;> rfl
    · filter_upwards [h1.eventually (lt_mem_nhds hpos)] with r hr
      have hgt : 0 < (evalBox cs (I r)).1 := by exact_mod_cast hr
      unfold signedBounds
      rw [ite_eq_left hgt]
      rfl
  obtain ⟨rL, hq_some, hw_some⟩ := ((hsign q hqX).and (hsign (wronskian p q) hwX)).exists
  obtain ⟨qB, hqB⟩ := Option.isSome_iff_exists.mp hq_some
  obtain ⟨wB, hwB⟩ := Option.isSome_iff_exists.mp hw_some
  have hcert : certify p q (I rL) = some (min 1 (wB.1 / qB.2 ^ 2), max 1 (wB.2 / qB.1 ^ 2)) := by
    simp [certify, hqB, hwB]
  -- `evalR p q guardX = aeval guardX P / aeval guardX Q`
  have heval : evalR p q guardX = Polynomial.aeval guardX P / Polynomial.aeval guardX Q := by
    unfold evalR
    rw [hp, hq, map_mul, map_mul, Polynomial.aeval_C]
    simp only [map_natCast]
    exact mul_div_mul_left _ _ hLR
  have hexp : ExponentAtMostTwo (Polynomial.aeval guardX P / Polynomial.aeval guardX Q) := by
    intro ε hε
    let i := encodeExpr p q
    refine ⟨effectiveOnset i rL (min 1 (wB.1 / qB.2 ^ 2)) (max 1 (wB.2 / qB.1 ^ 2)) ε,
      fun a _ hq_ge => ?_⟩
    rw [← heval]
    exact guard_certified_exponent_effective i rL (decodeExpr_encodeExpr p q) hcert hε a hq_ge
  exact ⟨hQX, hexp, irrational_of_exponentAtMostTwo hexp⟩

/-- **Master Unconditional Same-Selector Theorem (Phase 90 Package D).**
On the SINGLE concrete computable guarded selector `guardLabels` (with class-zero
value `guardX`):
1. Every finite tuple of positive powers `(guardX, ..., guardX^D)` is jointly uniform
   and obeys the simultaneous word law in every base `b ≥ 2`;
2. Every rational polynomial `P(guardX)` is normal in base `b ≥ 2` iff `0 < P.natDegree`,
   and `guardX` is transcendental over `ℚ`;
3. `guardX` and `guardX^2` satisfy explicit closed-form exponent-2 bounds;
4. Every nonconstant rational image `P(guardX)/Q(guardX)` is defined, irrational,
   and has irrationality exponent at most 2. -/
theorem guard_main_theorem :
    (∀ b, 2 ≤ b → ∀ D, JointUniform b (fun i : Fin D => guardX ^ (i.val + 1))) ∧
    (∀ b, 2 ≤ b → ∀ P : Polynomial ℚ, NormalIn b (Polynomial.aeval guardX P) ↔ 0 < P.natDegree) ∧
    Transcendental ℚ guardX ∧
    (∀ ε : ℚ, 0 < ε → ∀ (a : ℤ) (q : ℕ), effectiveOnset 0 216 1 1 ε ≤ q →
      (1 : ℝ) / (q : ℝ) ^ (2 + (ε : ℝ)) < |guardX - (a : ℝ) / (q : ℝ)|) ∧
    (∀ ε : ℚ, 0 < ε → ∀ (a : ℤ) (q : ℕ), effectiveOnset 1 216 1 2 ε ≤ q →
      (1 : ℝ) / (q : ℝ) ^ (2 + (ε : ℝ)) < |guardX ^ 2 - (a : ℝ) / (q : ℝ)|) ∧
    (∀ P Q : Polynomial ℚ, Q ≠ 0 →
      Polynomial.derivative P * Q - P * Polynomial.derivative Q ≠ 0 →
      Polynomial.aeval guardX Q ≠ 0 ∧
      ExponentAtMostTwo (Polynomial.aeval guardX P / Polynomial.aeval guardX Q) ∧
      Irrational (Polynomial.aeval guardX P / Polynomial.aeval guardX Q)) :=
  ⟨fun b hb D => guard_powers_uniform b hb D,
   fun b hb P => guard_polynomial_normal_iff b hb P,
   guard_X_transcendental,
   fun _ hε a _ hq => guardX_exponent_effective hε a hq,
   fun _ hε a _ hq => guardX_sq_exponent_effective hε a hq,
   fun P Q hQ hW => guard_rational_image_exponent P Q hQ hW⟩

/-! ### 3. Concrete Lean Replay Examples and Controls (Deliverable 5) -/

/-- Replay 1 (Prefix stability & exact partial sum on `guardLabels`):
`guardLabels` evaluates to `0` at slots `1, 3, 7`, and `guardApproximate 3 = 56/81`. -/
theorem replay_prefix :
    guardLabels 1 = 0 ∧ guardLabels 3 = 0 ∧ guardLabels 7 = 0 ∧ guardApproximate 3 = 56 / 81 := by
  have h1 : guardLabels 1 = 0 := by decide
  have h3 : guardLabels 3 = 0 := by decide
  have h7 : guardLabels 7 = 0 := by decide
  refine ⟨h1, h3, h7, ?_⟩
  norm_num [guardApproximate, partialQ, sum_range_succ, singleLabel, h1, h3]

/-- Replay 2 (Non-greedy forced choice on `descendWith` vs greedy `descend`):
On a 1-block tree (`q = 1`, `A = Bool`, `T = Unit`) with score `false ↦ 0`, `true ↦ 1`,
greedy `descend` chooses `false` (energy `0`), whereas a forced override chooses `true`
(energy `1`, `forcedSteps = 1`), strictly differing from greedy while satisfying the
square-root energy bound. -/
theorem replay_non_greedy_forced_choice :
    let f : Unit → Path Bool → ℚ := fun _ x => if x 0 then 1 else 0
    let ov : ℕ → Path Bool → Option Bool := fun j _ => if j = 0 then some true else none
    descend 1 univ f 1 (fun _ => false) 0 = false ∧
    descendWith 1 univ f ov 1 (fun _ => false) 0 = true ∧
    forcedSteps 1 univ f ov 1 (fun _ => false) = 1 ∧
    energy 1 univ f 0 (descend 1 univ f 1 (fun _ => false)) = 0 ∧
    energy 1 univ f 0 (descendWith 1 univ f ov 1 (fun _ => false)) = 1 := by
  dsimp only
  let f : Unit → Path Bool → ℚ := fun _ x => if x 0 then 1 else 0
  let ov : ℕ → Path Bool → Option Bool := fun j _ => if j = 0 then some true else none
  let g : Bool → ℚ := fun a => energy 1 univ f 0 (Function.update (fun _ => false) 0 a)
  have hg_false : g false = 0 := by simp [g, energy, forecast, f]
  have hg_true : g true = 1 := by simp [g, energy, forecast, f]
  have hpick : pick g = false := by
    have hle : g (pick g) ≤ g false := (pick_spec g false).1
    cases hp : pick g
    · rfl
    · rw [hp, hg_true, hg_false] at hle
      norm_num at hle
  have hdesc : descend 1 univ f 1 (fun _ => false) = Function.update (fun _ => false) 0 false := by
    change Function.update (fun _ => false) 0 (pick g) = _
    rw [hpick]
  have hwith : descendWith 1 univ f ov 1 (fun _ => false) = Function.update (fun _ => false) 0 true := by
    simp [descendWith, ov]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · rw [hdesc]; simp
  · rw [hwith]; simp
  · simp [forcedSteps]
  · rw [hdesc]; exact hg_false
  · rw [hwith]; exact hg_true

/-- Replay 3 (Failed guard tests → fallback to greedy, and recovery after shrinkage):
- Critical point `t^2 - t` fails `certify` on `[2/5, 3/5]` and succeeds on `[7/12, 3/5]`.
- Pole `1 / (2t - 1)` fails `certify` on `[2/5, 3/5]` and succeeds on `[7/12, 3/5]`.
- Constant `(t + 1) / (t + 1)` and zero denominator `1 / 0` fail `certify`. -/
theorem replay_failed_guard_tests :
    certify [0, -1, 1] [1] (2 / 5, 3 / 5) = none ∧
    (certify [0, -1, 1] [1] (7 / 12, 3 / 5)).isSome = true ∧
    certify [1] [-1, 2] (2 / 5, 3 / 5) = none ∧
    (certify [1] [-1, 2] (7 / 12, 3 / 5)).isSome = true ∧
    certify [1, 1] [1, 1] (2 / 5, 3 / 5) = none ∧
    certify [1] [0] (2 / 5, 3 / 5) = none := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;>
    norm_num [certify, wronskian, listDeriv, listMul, listScale, listAdd, listSub, listNeg,
      evalBox, boxAdd, boxMul, signedBounds]

/-- Replay 4 (Ordinary greedy step at an unreserved block in shell 216):
Block `j = 1` in shell `216` is unreserved (`slotOf 216 1 = none`), so `guardOverride`
returns `none` and `guardChoose` takes an ordinary greedy step. -/
theorem replay_ordinary_greedy_step (past : ℕ → ℕ) (x : Path (P 216)) :
    slotOf 216 1 = none ∧ guardOverride 216 past 1 x = none := by
  have hs : slotOf 216 1 = none := by
    have hr : ¬ (216 < 216) := by decide
    have hge : 2 ≤ count 216 / 216 := by
      have h4 := four_width_r_le_three_pow (r := 216) le_rfl
      have hw := width_le_r (r := 216) le_rfl
      have hrc := r_le_count (r := 216) le_rfl
      have hc : 2 * 216 ≤ count 216 := by
        unfold count
        refine (Nat.le_div_iff_mul_le (wpos 216)).mpr ?_
        nlinarith
      exact (Nat.le_div_iff_mul_le (by decide : 0 < 216)).mpr (by omega)
    have hne : rankOf 216 1 ≠ 1 := by
      unfold rankOf
      simp only [one_mul]
      omega
    have h0 : (1 * 216 + count 216 - 1) / count 216 = 1 := by
      have hrc := r_le_count (r := 216) le_rfl
      have hc : 0 < count 216 := by omega
      have h1 : 1 * count 216 ≤ 1 * 216 + count 216 - 1 := by omega
      have h2 : 1 * 216 + count 216 - 1 < 2 * count 216 := by omega
      have ha := (Nat.le_div_iff_mul_le hc).mpr h1
      have hb := (Nat.div_lt_iff_lt_mul hc).mpr h2
      omega
    unfold slotOf
    rw [ite_eq_right hr]
    dsimp only
    rw [h0, ite_eq_right (fun h => hne h.2)]
  exact ⟨hs, by unfold guardOverride; split_ifs <;> simp [hs]⟩

/-- Replay 5 (Active guard avoiding a real threat + negative control):
At `m = 5`, `w = 2`, `S = 56/81`, for the centered square `R(t) = t^2 - (S + a_5)^2`
whose branch-0 box literally contains `0`:
1. `certify` succeeds with explicit `(c, C)`;
2. `findThreat` locates `0` inside the enlarged parent image;
3. `guardDecision` returns `true` (switches to branch 1 `cand1`, away from `0`);
4. Branch 1 has strict positive distance `distBox 0 B1 > guardMargin c 5`,
   while branch 0 has `distBox 0 B0 = 0` (negative control!). -/
theorem replay_active_guard_and_negative_control :
    let S : ℚ := 56 / 81
    let p : List ℤ := [-708964, 0, 1476225]
    let q : List ℤ := [1476225]
    let I : Box := (S, S + tailQ 5)
    (evalRatQ p q (S + weightQ 5) = 0) ∧
    ∃ c C, certify p q I = some (c, C) ∧
      findThreat ((imageBox p q I).1 - guardMargin c 5)
        ((imageBox p q I).2 + guardMargin c 5) (guardCap C 5) = some 0 ∧
      guardDecision p q S 5 2 c C = true ∧
      guardMargin c 5 < distBox 0 (imageBox p q (childBox1 S 5 2)) ∧
      distBox 0 (imageBox p q (childBox0 S 5 2)) = 0 := by
  dsimp only
  let S : ℚ := 56 / 81
  let p : List ℤ := [-708964, 0, 1476225]
  let q : List ℤ := [1476225]
  let I : Box := (S, S + tailQ 5)
  have hroot : evalRatQ p q (S + weightQ 5) = 0 := by
    norm_num [S, p, q, evalRatQ, evalListQ, weightQ]
  have hcert : certify p q I = some (1, 1123 / 810) := by
    norm_num [S, p, q, I, certify, wronskian, listDeriv, listMul, listScale, listAdd, listSub,
      listNeg, evalBox, boxAdd, boxMul, signedBounds, tailQ, weightQ]
  have hcap : guardCap (1123 / 810) 5 = 14 := by
    have hfl : ⌊(1 : ℚ) / (2 * (1123 / 810) * weightQ 5)⌋₊ = 219 := by
      rw [Nat.floor_eq_iff (by norm_num [weightQ])]
      norm_num [weightQ]
    unfold guardCap
    rw [hfl]
    refine le_antisymm ?_ (Nat.le_sqrt.mpr (by decide))
    exact Nat.le_of_lt_succ (Nat.sqrt_lt'.mpr (by decide))
  have hfind : findThreat ((imageBox p q I).1 - guardMargin 1 5)
      ((imageBox p q I).2 + guardMargin 1 5) (guardCap (1123 / 810) 5) = some 0 := by
    rw [hcap]
    have hrange : List.range 14 = 0 :: List.range' 1 13 := by decide
    unfold findThreat
    rw [hrange, List.findSome?_cons]
    have hlo : ⌈((imageBox p q I).1 - guardMargin 1 5) * ((0 + 1 : ℕ) : ℚ)⌉ = 0 := by
      rw [Int.ceil_eq_iff]
      norm_num [S, p, q, I, imageBox, evalRatQ, evalListQ, guardMargin, tailQ, weightQ]
    have hhi : ⌊((imageBox p q I).2 + guardMargin 1 5) * ((0 + 1 : ℕ) : ℚ)⌋ = 0 := by
      rw [Int.floor_eq_iff]
      norm_num [S, p, q, I, imageBox, evalRatQ, evalListQ, guardMargin, tailQ, weightQ]
    have hstep : (let q0 : ℕ := 0 + 1
      let p0 : ℤ := ⌈((imageBox p q I).1 - guardMargin 1 5) * (q0 : ℚ)⌉
      if p0 ≤ ⌊((imageBox p q I).2 + guardMargin 1 5) * (q0 : ℚ)⌋ then
        some ((p0 : ℚ) / (q0 : ℚ)) else none) = some 0 := by
      dsimp only
      rw [hlo, hhi]
      norm_num
    rw [hstep]
  have hdist0 : distBox 0 (imageBox p q (childBox0 S 5 2)) = 0 := by
    norm_num [S, p, q, distBox, imageBox, childBox0, evalRatQ, evalListQ, tailQ, weightQ]
  have hdist1 : guardMargin 1 5 < distBox 0 (imageBox p q (childBox1 S 5 2)) := by
    norm_num [S, p, q, distBox, imageBox, childBox1, evalRatQ, evalListQ, guardMargin, tailQ, weightQ]
  have hdec : guardDecision p q S 5 2 1 (1123 / 810) = true := by
    unfold guardDecision
    change chooseBranch (findThreat ((imageBox p q I).1 - guardMargin 1 5)
      ((imageBox p q I).2 + guardMargin 1 5) (guardCap (1123 / 810) 5))
      (imageBox p q (childBox0 S 5 2)) (imageBox p q (childBox1 S 5 2)) = true
    rw [hfind]
    dsimp only [chooseBranch]
    rw [hdist0]
    have hpos : (0 : ℚ) < distBox 0 (imageBox p q (childBox1 S 5 2)) :=
      lt_trans (by norm_num [guardMargin, weightQ]) hdist1
    exact decide_eq_true hpos
  exact ⟨hroot, 1, 1123 / 810, hcert, hfind, hdec, hdist1, hdist0⟩

end NormalityChecker.Phase90Guard
