module

public import Mathlib.RingTheory.AlgebraicIndependent.AlgebraicClosure
public import Mathlib.RingTheory.Localization.Module
public import Mathlib.NumberTheory.Real.Irrational
public import Mathlib.Analysis.SpecialFunctions.Log.Basic
public import Mathlib.Tactic.Ring
public import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
public import Mathlib.Analysis.SpecialFunctions.ExpDeriv
public import Mathlib.Analysis.Calculus.Deriv.Pow
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.FunProp
public import Mathlib.Tactic.Linarith

/-!
# Phase 83 · Rational images and integer characters

A1–A2. Comparing one nonzero denominator coefficient after scalar extension
detects the constants. A positive integral recurrence proves irrationality of log 2.
Construction of the independent log-series family, the
analytic rational-image hypothesis and the Weyl criterion remain on paper.
The joint conclusions here concern scalar tests on all nonzero rows.

E. Classify the three characters before reduction modulo one.
-/

@[expose] public section

set_option autoImplicit false

namespace NormalityChecker.Phase83FieldReduction

open IntermediateField (adjoin)

variable {P : Set ℝ} {x : ℝ} {m : ℕ}

section Images

open MvPolynomial

variable {F : Type*} [Field F] [Algebra F ℝ]

/-- A1(1). Even without independence a finite list of distinct generators suffices.
The denominator is nonzero both formally and at the selected tuple. -/
theorem finite_fraction (hx : x ∈ adjoin F P) :
    ∃ (n : ℕ) (g : Fin n ↪ P) (p q : MvPolynomial (Fin n) F),
      q ≠ 0 ∧ aeval (fun i => (g i : ℝ)) q ≠ 0 ∧
      x = aeval (fun i => (g i : ℝ)) p / aeval (fun i => (g i : ℝ)) q := by
  obtain ⟨s, hs, hx'⟩ := IntermediateField.exists_finset_of_mem_adjoin hx
  let e := s.equivFin.symm
  let g : Fin s.card ↪ P :=
    ⟨fun i => ⟨e i, hs (e i).property⟩,
      fun _ _ h => e.injective (Subtype.ext (congrArg (fun a : P => (a : ℝ)) h))⟩
  let v := fun i => (g i : ℝ)
  have hr : Set.range v = (s : Set ℝ) := by
    ext a
    constructor
    · rintro ⟨i, rfl⟩
      exact (e i).property
    · intro ha
      obtain ⟨i, hi⟩ := e.surjective ⟨a, ha⟩
      exact ⟨i, congrArg Subtype.val hi⟩
  rw [← hr, IntermediateField.mem_adjoin_range_iff] at hx'
  obtain ⟨p, q, he⟩ := hx'
  by_cases h : aeval v q = 0
  · refine ⟨_, g, 0, 1, one_ne_zero, by simp, ?_⟩
    simp [he, h]
  exact ⟨_, g, p, q, fun hq => h (hq ▸ map_zero _), h, he⟩

/-- A1(1). Algebraic independence rules out poles. -/
theorem denominator_ne_zero (hP : AlgebraicIndependent F ((↑) : P → ℝ))
    (g : Fin m ↪ P) {q : MvPolynomial (Fin m) F} (hq : q ≠ 0) :
    aeval (fun i => (g i : ℝ)) q ≠ 0 :=
  fun he => hq (hP.comp g g.injective (he.trans (map_zero _).symm))

/-- A1(5), A2. Independence over L prevents adjoining P to F from recovering
any element of L outside F. -/
theorem ground_field_descent {L : Type*} [Field L] [Algebra F L] [Algebra L ℝ]
    [IsScalarTower F L ℝ] (hP : AlgebraicIndependent L ((↑) : P → ℝ))
    (hx : x ∈ adjoin F P) (hxL : x ∈ Set.range (algebraMap L ℝ)) :
    x ∈ Set.range (algebraMap F ℝ) := by
  obtain ⟨y, rfl⟩ := hxL
  obtain ⟨n, g, p, q, hq, hd, he⟩ := finite_fraction hx
  let v := fun i => (g i : ℝ)
  let φ := algebraMap F L
  have lift_eval (r : MvPolynomial (Fin n) F) : aeval v (map φ r) = aeval v r := by
    rw [aeval_def, eval₂_map, aeval_def, IsScalarTower.algebraMap_eq F L ℝ]
  have hpoly : map φ p = C y * map φ q := by
    apply hP.comp g g.injective
    change aeval v _ = aeval v _
    rw [map_mul, aeval_C, lift_eval, lift_eval]
    exact ((eq_div_iff hd).mp he).symm
  obtain ⟨d, hd'⟩ : ∃ d, q.coeff d ≠ 0 := by
    by_contra! h
    exact hq (MvPolynomial.ext_iff.mpr fun i => by simp [h])
  have hc := MvPolynomial.ext_iff.mp hpoly d
  rw [coeff_map, coeff_C_mul, coeff_map] at hc
  refine ⟨p.coeff d / q.coeff d, ?_⟩
  rw [IsScalarTower.algebraMap_apply F L ℝ, map_div₀]
  exact congrArg (algebraMap L ℝ) ((div_eq_iff ((map_ne_zero_iff φ φ.injective).mpr hd')).mpr hc)

/-- A1(2), A2. The only algebraic elements of the generated field are constants. -/
theorem transcendental_iff_outside (hP : AlgebraicIndependent F ((↑) : P → ℝ))
    (hx : x ∈ adjoin F P) :
    Transcendental F x ↔ x ∉ Set.range (algebraMap F ℝ) := by
  constructor
  · rintro ht ⟨a, rfl⟩
    exact ht (isAlgebraic_algebraMap a)
  · intro hout ha
    exact hout (ground_field_descent hP.algebraicClosure hx
      ⟨⟨x, mem_algebraicClosure_iff.mpr ha⟩, rfl⟩)

/-- A1(2). This works for all presentations, including those with common factors. -/
theorem outside_iff_nonconstant (hP : AlgebraicIndependent F ((↑) : P → ℝ))
    (hx : x ∈ adjoin F P) :
    x ∉ Set.range (algebraMap F ℝ) ↔
      ∀ (n : ℕ) (g : Fin n ↪ P) (p q : MvPolynomial (Fin n) F), q ≠ 0 →
        x = aeval (fun i => (g i : ℝ)) p / aeval (fun i => (g i : ℝ)) q →
        ¬ ∃ c : F, p = C c * q := by
  constructor
  · rintro hout n g p q hq he ⟨c, rfl⟩
    apply hout
    refine ⟨c, ?_⟩
    rw [he, map_mul, aeval_C, mul_div_cancel_right₀ _ (denominator_ne_zero hP g hq)]
  · rintro hall ⟨c, rfl⟩
    obtain ⟨n, g, p, q, hq, hd, he⟩ := finite_fraction hx
    apply hall n g p q hq he
    refine ⟨c, ?_⟩
    apply hP.comp g g.injective
    rw [map_mul, aeval_C]
    exact ((eq_div_iff hd).mp he).symm

/-- A1–A2. The analytic input for a given family and scalar predicate.
Only nonconstant images of distinct generators with nonzero denominators are tested. -/
def RationalImages (K : Type*) [Field K] [Algebra K ℝ] (S : Set ℝ) (N : ℝ → Prop) : Prop :=
  ∀ (n : ℕ) (g : Fin n ↪ S) (p q : MvPolynomial (Fin n) K), q ≠ 0 →
    (¬ ∃ c : K, p = C c * q) →
    N (aeval (fun i => (g i : ℝ)) p / aeval (fun i => (g i : ℝ)) q)

/-- Conditional A2. The image hypothesis settles every value outside the ground field. -/
theorem image_of_outside {N : ℝ → Prop} (hP : AlgebraicIndependent F ((↑) : P → ℝ))
    (hN : RationalImages F P N) (hx : x ∈ adjoin F P)
    (hout : x ∉ Set.range (algebraMap F ℝ)) : N x := by
  obtain ⟨n, g, p, q, hq, _, he⟩ := finite_fraction hx
  exact he.symm ▸ hN n g p q hq ((outside_iff_nonconstant hP hx).mp hout n g p q hq he)

end Images

/-- A1(2). Irrationality in the rationally generated field is transcendence. -/
theorem irrational_iff_transcendental (hP : AlgebraicIndependent ℚ ((↑) : P → ℝ))
    (hx : x ∈ adjoin ℚ P) : Irrational x ↔ Transcendental ℚ x :=
  (transcendental_iff_outside hP hx).symm

/-- Conditional A1(2). The family and its analytic image theorem are inputs.
The scalar predicate must exclude rational numbers. -/
theorem scalar_equivalences {IsAbsNormal : ℝ → Prop}
    (hP : AlgebraicIndependent ℚ ((↑) : P → ℝ))
    (hN : RationalImages ℚ P IsAbsNormal) (hrat : ∀ q : ℚ, ¬ IsAbsNormal q)
    (hx : x ∈ adjoin ℚ P) :
    (Irrational x ↔ Transcendental ℚ x) ∧ (Transcendental ℚ x ↔ IsAbsNormal x) := by
  refine ⟨irrational_iff_transcendental hP hx, ?_, ?_⟩
  · exact fun ht => image_of_outside hP hN hx ht.irrational
  · intro hn
    apply (irrational_iff_transcendental hP hx).mp
    rintro ⟨q, rfl⟩
    exact hrat q hn

/-- A1(5). Every irrational in the larger ground field is excluded. -/
theorem irrational_not_mem {L : IntermediateField ℚ ℝ}
    (hP : AlgebraicIndependent L ((↑) : P → ℝ)) (hxL : x ∈ L) (hx : Irrational x) :
    x ∉ adjoin ℚ P :=
  fun h => hx (ground_field_descent hP h ⟨⟨x, hxL⟩, rfl⟩)

/-! ## A1(5) · Excluding log 2 -/

section LogTwo

open intervalIntegral Real

private noncomputable def moment (r : ℝ) (n : ℕ) :=
  ∫ x in (0 : ℝ)..r, exp x * (x * (r - x)) ^ n

private theorem moment_pos {r : ℝ} (hr : 0 < r) (n : ℕ) : 0 < moment r n := by
  apply integral_pos hr (by fun_prop)
  · intro x hx
    have := hx.1
    have := sub_nonneg.mpr hx.2
    positivity
  · refine ⟨r / 2, ⟨by linarith, by linarith⟩, ?_⟩
    have : 0 < r - r / 2 := by linarith
    positivity

private theorem moment_initial {r : ℝ} (he : exp r = 2) :
    moment r 0 = 1 ∧ moment r 1 = 3 * r - 2 := by
  have h0 : (∫ x in (0 : ℝ)..r, exp x) = 1 := by
    rw [integral_eq_sub_of_hasDerivAt (fun x _ => hasDerivAt_exp x)
      (continuous_exp.intervalIntegrable _ _), he, exp_zero]
    norm_num
  refine ⟨by simpa [moment] using h0, ?_⟩
  let f := fun x => exp x * (x * (r - x) - (r - 2 * x))
  have hd (x : ℝ) : HasDerivAt f (exp x * (x * (r - x)) + 2 * exp x) x := by
    have hi := hasDerivAt_id' x
    convert (hasDerivAt_exp x).mul
      ((hi.mul (hi.const_sub r)).sub ((hi.const_mul 2).const_sub r)) using 1
    simp only [Pi.sub_apply, Pi.mul_apply]
    ring
  have h := integral_eq_sub_of_hasDerivAt (a := 0) (b := r) (fun x _ => hd x)
    (Continuous.intervalIntegrable (by fun_prop) _ _)
  rw [integral_add (Continuous.intervalIntegrable (by fun_prop) _ _)
    (Continuous.intervalIntegrable (by fun_prop) _ _), integral_const_mul, h0] at h
  simp [f, he] at h
  simp only [moment, pow_one]
  linarith

/-- Integrate the derivative of exp(x) times the difference between the
(n+2)-nd power of x(r-x) and its first derivative. Both endpoints vanish. -/
private theorem moment_rec (r : ℝ) (n : ℕ) :
    moment r (n + 2) + (n + 2 : ℝ) * (4 * n + 6) * moment r (n + 1) =
      (n + 2 : ℝ) * (n + 1 : ℝ) * r ^ 2 * moment r n := by
  let w := fun x => x * (r - x)
  let f := fun x => exp x * (w x ^ (n + 2) - (n + 2 : ℝ) * w x ^ (n + 1) * (r - 2 * x))
  have hd (x : ℝ) : HasDerivAt f (exp x * w x ^ (n + 2) +
      (n + 2 : ℝ) * (4 * n + 6) * (exp x * w x ^ (n + 1)) -
      (n + 2 : ℝ) * (n + 1 : ℝ) * r ^ 2 * (exp x * w x ^ n)) x := by
    have hi := hasDerivAt_id' x
    have hw : HasDerivAt w (r - 2 * x) x := by
      convert hi.mul (hi.const_sub r) using 1
      ring
    convert (hasDerivAt_exp x).mul ((hw.fun_pow (n + 2)).sub
      (((hw.fun_pow (n + 1)).const_mul (n + 2 : ℝ)).mul ((hi.const_mul 2).const_sub r))) using 1
    simp only [Pi.sub_apply, Pi.mul_apply, show n + 2 - 1 = n + 1 by omega,
      Nat.add_sub_cancel, Nat.cast_add, Nat.cast_ofNat, Nat.cast_one, pow_succ, w]
    ring
  have h := integral_eq_sub_of_hasDerivAt (a := 0) (b := r) (fun x _ => hd x)
    (Continuous.intervalIntegrable (by unfold w; fun_prop) _ _)
  rw [integral_sub (Continuous.intervalIntegrable (by unfold w; fun_prop) _ _)
    (Continuous.intervalIntegrable (by unfold w; fun_prop) _ _),
    integral_add (Continuous.intervalIntegrable (by unfold w; fun_prop) _ _)
    (Continuous.intervalIntegrable (by unfold w; fun_prop) _ _),
    integral_const_mul, integral_const_mul] at h
  exact sub_eq_zero.mp (h.trans (by simp [f, w]))

/-- A1(5). If exp r = 2 and r = p/d, the positive moments scaled by d^n/n!
are integers. Their recurrence makes the tail strictly decreasing. -/
theorem log_two_irrational : Irrational (Real.log 2) := by
  let r := Real.log 2
  have hr : 0 < r := Real.log_pos (by norm_num)
  have he : exp r = 2 := Real.exp_log (by norm_num)
  rintro ⟨q, hq⟩
  let d : ℤ := q.den
  have hd : (1 : ℝ) ≤ d := by
    unfold d
    exact_mod_cast Nat.succ_le_of_lt q.den_pos
  have hd' : (0 : ℝ) < d := by linarith
  have hp : (q.num : ℝ) = r * d := by
    apply (div_eq_iff hd'.ne').mp
    simpa [Rat.cast_def, d] using hq
  let J (n : ℕ) := (d : ℝ) ^ n * moment r n / n.factorial
  have hpos (n : ℕ) : 0 < J n := by
    have := moment_pos hr n
    unfold J
    positivity
  have hrec (n : ℕ) :
      J (n + 2) = (q.num : ℝ) ^ 2 * J n - d * (4 * (n : ℝ) + 6) * J (n + 1) := by
    unfold J
    rw [hp, eq_sub_of_add_eq (moment_rec r n), Nat.factorial_succ (n + 1),
      Nat.factorial_succ n]
    push_cast
    have hf : (0 : ℝ) < n.factorial := by positivity
    field_simp
    ring
  have hint (n : ℕ) : ∃ k : ℤ, J n = k := by
    induction n using Nat.twoStepInduction with
    | zero => exact ⟨1, by simp [J, (moment_initial he).1]⟩
    | one =>
      refine ⟨3 * q.num - 2 * d, ?_⟩
      simp [J, (moment_initial he).2, hp]
      ring
    | more n ih ih' =>
      obtain ⟨k, hk⟩ := ih
      obtain ⟨l, hl⟩ := ih'
      refine ⟨q.num ^ 2 * k - d * (4 * n + 6) * l, ?_⟩
      rw [hrec, hk, hl]
      push_cast
      rfl
  obtain ⟨N, hN⟩ := exists_nat_gt ((q.num : ℝ) ^ 2)
  let S (k : ℤ) := ∃ n ≥ N, J n = k
  obtain ⟨j, hj⟩ := hint N
  have hbound : ∃ b, ∀ k, S k → b ≤ k := by
    refine ⟨0, ?_⟩
    rintro k ⟨n, _, hn⟩
    have : (0 : ℝ) < k := hn ▸ hpos n
    exact_mod_cast this.le
  obtain ⟨k, ⟨n, hn, hk⟩, hmin⟩ := Int.exists_least_of_bdd hbound ⟨j, N, le_rfl, hj⟩
  obtain ⟨l, hl⟩ := hint (n + 1)
  have hle : J n ≤ J (n + 1) := by
    rw [hk, hl]
    exact_mod_cast hmin l ⟨n + 1, hn.trans (Nat.le_succ _), hl⟩
  have hc : (q.num : ℝ) ^ 2 ≤ d * (4 * (n : ℝ) + 6) := by
    have hn' : (N : ℝ) ≤ n := by exact_mod_cast hn
    exact le_trans (by linarith : (q.num : ℝ) ^ 2 ≤ 4 * (n : ℝ) + 6)
      (le_mul_of_one_le_left (by positivity) hd)
  have hle' := mul_le_mul hc hle (hpos n).le (by positivity)
  exact (hpos (n + 2)).not_ge ((hrec n).trans_le (sub_nonpos.mpr hle'))

end LogTwo

/-- A1(5). The larger ground field may in particular be ℚ(log 2). -/
theorem log_two_not_mem {L : IntermediateField ℚ ℝ}
    (hP : AlgebraicIndependent L ((↑) : P → ℝ)) (hl : Real.log 2 ∈ L) :
    Real.log 2 ∉ adjoin ℚ P :=
  irrational_not_mem hP hl log_two_irrational


/-! ## A1(3) and A2 · Integer rows -/

/-- Clearing denominators on the entire relation includes the coefficient of 1.
The converse uses a rational coefficient at 1 and the given integer row. -/
theorem independent_iff_irrational_rows (v : Fin m → ℝ) :
    LinearIndependent ℚ (Fin.cons 1 v : Fin (m + 1) → ℝ) ↔
      ∀ h : Fin m → ℤ, h ≠ 0 → Irrational (∑ i, (h i : ℝ) * v i) := by
  constructor
  · rintro hi h hn ⟨q, he⟩
    let c : Fin (m + 1) → ℚ := Fin.cons (-q) (fun i => (h i : ℚ))
    have hc : ∑ i, c i • (Fin.cons 1 v : Fin (m + 1) → ℝ) i = 0 := by
      rw [Fin.sum_univ_succ]
      simp [c, Rat.smul_def, he]
    apply hn
    funext i
    simpa [c] using Fintype.linearIndependent_iff.mp hi c hc i.succ
  · intro hr
    rw [← LinearIndependent.iff_fractionRing ℤ ℚ, Fintype.linearIndependent_iff]
    intro c hc
    rw [Fin.sum_univ_succ] at hc
    simp only [Fin.cons_zero, Fin.cons_succ, zsmul_eq_mul, mul_one] at hc
    have ht : (fun i : Fin m => c i.succ) = 0 := by
      by_contra hn
      apply hr _ hn
      refine ⟨-(c 0 : ℚ), ?_⟩
      push_cast
      exact (eq_neg_of_add_eq_zero_right hc).symm
    have hs (i : Fin m) : c i.succ = 0 := congrFun ht i
    have hz : c 0 = 0 := by simpa [hs] using hc
    exact Fin.cases hz hs

private theorem row_mem {F : Type*} [Field F] [Algebra F ℝ] (v : Fin m → adjoin F P)
    (h : Fin m → ℤ) : (∑ i, (h i : ℝ) * (v i : ℝ)) ∈ adjoin F P :=
  (adjoin F P).sum_mem fun i _ =>
    (adjoin F P).mul_mem ((adjoin F P).intCast_mem _) (v i).property

/-- A1(3). In the generated field the same rows test transcendence. -/
theorem independent_iff_transcendental_rows (hP : AlgebraicIndependent ℚ ((↑) : P → ℝ))
    (v : Fin m → adjoin ℚ P) :
    LinearIndependent ℚ (Fin.cons 1 (fun i => (v i : ℝ)) : Fin (m + 1) → ℝ) ↔
      ∀ h : Fin m → ℤ, h ≠ 0 → Transcendental ℚ (∑ i, (h i : ℝ) * (v i : ℝ)) := by
  rw [independent_iff_irrational_rows]
  exact forall_congr' fun h => imp_congr_right fun _ =>
    irrational_iff_transcendental hP (row_mem v h)

/-- Conditional A1(3). This is the scalar character test. Its interpretation
as joint normality via Weyl and the analytic image theorem remain on paper. -/
theorem independent_iff_normal_rows {IsAbsNormal : ℝ → Prop}
    (hP : AlgebraicIndependent ℚ ((↑) : P → ℝ))
    (hN : RationalImages ℚ P IsAbsNormal) (hrat : ∀ q : ℚ, ¬ IsAbsNormal q)
    (v : Fin m → adjoin ℚ P) :
    LinearIndependent ℚ (Fin.cons 1 (fun i => (v i : ℝ)) : Fin (m + 1) → ℝ) ↔
      ∀ h : Fin m → ℤ, h ≠ 0 → IsAbsNormal (∑ i, (h i : ℝ) * (v i : ℝ)) := by
  rw [independent_iff_transcendental_rows hP]
  exact forall_congr' fun h => imp_congr_right fun _ =>
    (scalar_equivalences hP hN hrat (row_mem v h)).2

/-- Conditional A2. Exactly the rows returning to F need a separate test.
No exclusion of normal constants in F is assumed. -/
theorem rows_iff_ground_rows {F : Type*} [Field F] [Algebra F ℝ] {N : ℝ → Prop}
    (hP : AlgebraicIndependent F ((↑) : P → ℝ)) (hN : RationalImages F P N)
    (v : Fin m → adjoin F P) :
    (∀ h : Fin m → ℤ, h ≠ 0 → N (∑ i, (h i : ℝ) * (v i : ℝ))) ↔
      ∀ h : Fin m → ℤ, h ≠ 0 →
        (∑ i, (h i : ℝ) * (v i : ℝ)) ∈ Set.range (algebraMap F ℝ) →
        N (∑ i, (h i : ℝ) * (v i : ℝ)) := by
  refine ⟨fun hall h hn _ => hall h hn, fun hground h hn => ?_⟩
  by_cases he : (∑ i, (h i : ℝ) * (v i : ℝ)) ∈ Set.range (algebraMap F ℝ)
  · exact hground h hn he
  exact image_of_outside hP hN (row_mem v h) he

/-! ## E · Character obstructions for the three factorizations -/

section Factors

open Polynomial

variable {F : IntermediateField ℚ ℝ} {z : ℝ} {h k : ℤ}

/-- Clear the pole over the relative algebraic closure. A putative algebraic
value changes only the linear coefficient, so the outer coefficients must vanish. -/
private theorem laurent_character (hz : Transcendental F z) (u v w : F)
    (hne : u ≠ 0 ∨ w ≠ 0) :
    Transcendental F ((u : ℝ) * z + (v : ℝ) + (w : ℝ) / z) := by
  intro ha
  let L := algebraicClosure F ℝ
  let φ := algebraMap F L
  let y : L := ⟨_, mem_algebraicClosure_iff.mpr ha⟩
  have h : C (φ u) * X ^ 2 + C (φ v) * X + C (φ w) = C y * X := by
    apply transcendental_iff_injective.mp (hz.extendScalars L)
    simp only [map_add, map_mul, map_pow, aeval_X, aeval_C]
    change (u : ℝ) * z ^ 2 + (v : ℝ) * z + (w : ℝ) =
      ((u : ℝ) * z + (v : ℝ) + (w : ℝ) / z) * z
    rw [add_mul, div_mul_cancel₀ _ hz.ne_zero]
    ring
  rcases hne with hu | hw
  · have hh := congrArg (fun p : L[X] => p.coeff 2) h
    exact hu (by simpa using hh)
  · have hh := congrArg (fun p : L[X] => p.coeff 0) h
    exact hw (by simpa [coeff_C] using hh)

/-- E, product. Every nonzero character of the pair (z, a/z) is transcendental
over the ground field, including either coordinate alone. -/
theorem product_character (hz : Transcendental F z) {a : F} (ha : a ≠ 0)
    (hr : h ≠ 0 ∨ k ≠ 0) :
    Transcendental F ((h : ℝ) * z + (k : ℝ) * ((a : ℝ) / z)) := by
  have hn : (h : F) ≠ 0 ∨ (k : F) * a ≠ 0 :=
    hr.imp (fun hh => Int.cast_ne_zero.mpr hh)
      (fun hk => mul_ne_zero (Int.cast_ne_zero.mpr hk) ha)
  simpa [mul_div_assoc] using laurent_character hz h 0 (k * a) hn

/-- E, sum. The diagonal leaves precisely the scalar multiple k a. -/
theorem additive_character (hz : Transcendental F z) (a : F) (h k : ℤ) :
    ((h : ℝ) * z + (k : ℝ) * ((a : ℝ) - z) = (k : ℝ) * a ↔ h = k) ∧
    (Transcendental F ((h : ℝ) * z + (k : ℝ) * ((a : ℝ) - z)) ↔ h ≠ k) := by
  have he : (h : ℝ) * z + (k : ℝ) * ((a : ℝ) - z) =
      ((h : ℝ) - k) * z + (k : ℝ) * a := by ring
  rw [he]
  constructor
  · simp [mul_eq_zero, hz.ne_zero, sub_eq_zero]
  · constructor
    · rintro ht rfl
      apply ht
      simpa using (isAlgebraic_algebraMap (A := ℝ) ((h : F) * a))
    · intro hn
      have hne : (h : F) - k ≠ 0 := sub_ne_zero.mpr (by exact_mod_cast hn)
      simpa using laurent_character hz (h - k) (k * a) 0 (.inl hne)

/-- E, quotient. A nonzero row vanishes exactly at the indicated rational target.
The guard on h covers the vertical row without dividing by zero. -/
theorem quotient_character (hz : Transcendental F z) (a : F) (hr : h ≠ 0 ∨ k ≠ 0) :
    ((h : ℝ) * ((a : ℝ) * z) + (k : ℝ) * z = 0 ↔
      h ≠ 0 ∧ (a : ℝ) = ((-(k : ℚ) / h : ℚ) : ℝ)) ∧
    (Transcendental F ((h : ℝ) * ((a : ℝ) * z) + (k : ℝ) * z) ↔
      (h : ℝ) * a + k ≠ 0) := by
  rw [← mul_assoc, ← add_mul]
  constructor
  · rw [mul_eq_zero, or_iff_left hz.ne_zero]
    by_cases hh : h = 0
    · simp [hh, hr.resolve_left (not_not.mpr hh)]
    have hh' : (h : ℝ) ≠ 0 := Int.cast_ne_zero.mpr hh
    rw [and_iff_right hh, Rat.cast_div, Rat.cast_neg, Rat.cast_intCast, Rat.cast_intCast,
      eq_div_iff hh', mul_comm (a : ℝ), eq_neg_iff_add_eq_zero]
  · constructor
    · exact fun ht he => ht.ne_zero (by rw [he, zero_mul])
    · intro hn
      have hne : (h : F) * a + k ≠ 0 := by
        intro he
        exact hn (by simpa using congrArg (fun t : F => (t : ℝ)) he)
      simpa using laurent_character hz (h * a + k) 0 0 (.inl hne)

/-- E, quotient. For rational a the numerator and denominator give an explicit
obstructing integer row. For irrational a every nonzero row is transcendental. -/
theorem quotient_rows_iff_irrational (hz : Transcendental F z) (a : F) :
    (∀ h k : ℤ, h ≠ 0 ∨ k ≠ 0 →
      Transcendental F ((h : ℝ) * ((a : ℝ) * z) + (k : ℝ) * z)) ↔ Irrational (a : ℝ) := by
  constructor
  · rintro hall ⟨q, hq⟩
    have hd : (q.den : ℤ) ≠ 0 := by exact_mod_cast q.den_ne_zero
    have hr : (q.den : ℤ) ≠ 0 ∨ -q.num ≠ 0 := .inl hd
    apply (hall _ _ hr).ne_zero
    apply (quotient_character hz a hr).1.mpr
    refine ⟨hd, ?_⟩
    simpa [Rat.num_div_den] using hq.symm
  · intro ha h k hr
    apply (quotient_character hz a hr).2.mpr
    intro he
    have hz' : (h : ℝ) * ((a : ℝ) * z) + (k : ℝ) * z = 0 := by
      rw [← mul_assoc, ← add_mul, he, zero_mul]
    exact ha ⟨_, ((quotient_character hz a hr).1.mp hz').2.symm⟩

end Factors

end NormalityChecker.Phase83FieldReduction
