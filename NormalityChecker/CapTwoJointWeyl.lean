module

public import NormalityChecker.JointWeyl
public import Mathlib.Data.List.MinMax
public import Mathlib.RingTheory.AlgebraicIndependent.AlgebraicClosure

/-!
# Joint radix uniformity and finite capital selection for GF-94

The scalar-to-joint transfer is `JointWeyl.rectangle_of_scalar_normal`. Its
conclusion uses simultaneous visits to half-open boxes. Here we apply it to
real fields with a scalar normality hypothesis and to families of monomials.

The fair-capital lemmas concern finite calculations with certified errors.
The normality hypothesis in the field corollaries is an input from the
analytic construction.
-/

@[expose] public section

open Finset

namespace NormalityChecker.CapTwoJointWeyl

/-- Rational linear independence of a tuple in the quotient of the reals by
the vector space of real algebraic numbers. -/
def IndependentModAlgebraic {d : ℕ} (x : Fin d → ℝ) : Prop :=
  ∀ q : Fin d → ℚ, q ≠ 0 → ¬ IsAlgebraic ℚ (∑ i, (q i : ℝ) * x i)

/-- In a field whose transcendental elements are normal in base `b`, a tuple
independent modulo the real algebraic constants has joint box frequencies. -/
theorem jointUniform_of_independentModAlgebraic {b d : ℕ} {K : Subfield ℝ}
    {x : Fin d → ℝ} (hx : ∀ i, x i ∈ K) (hind : IndependentModAlgebraic x)
    (hnormal : ∀ y ∈ K, ¬ IsAlgebraic ℚ y → NormalIn b y) : JointUniform b x := by
  apply JointWeyl.rectangle_of_scalar_normal
  intro t ht
  apply hnormal
  · exact sum_mem fun i _ => K.mul_mem (K.intCast_mem _) (hx i)
  · have hq : (fun i => (t i : ℚ)) ≠ 0 := by
      intro h
      apply ht
      funext i
      have hi := congrFun h i
      change (t i : ℚ) = 0 at hi
      change t i = 0
      exact_mod_cast hi
    simpa using hind (fun i => (t i : ℚ)) hq

/-- Distinct nonconstant monomials in algebraically independent generators
are rationally linearly independent modulo the real algebraic constants. -/
theorem independentModAlgebraic_monomials {ι : Type*} {d : ℕ} {x : ι → ℝ}
    (hx : AlgebraicIndependent ℚ x) (e : Fin d → ι →₀ ℕ)
    (he : Function.Injective e) (h0 : ∀ i, e i ≠ 0) :
    IndependentModAlgebraic (fun i => (e i).prod (fun j k => x j ^ k)) := by
  classical
  intro q hq halg
  obtain ⟨j, hj⟩ : ∃ j, q j ≠ 0 := by
    by_contra! h
    exact hq (funext h)
  let A := algebraicClosure ℚ ℝ
  let c : A := ⟨_, mem_algebraicClosure_iff.mpr halg⟩
  let p : MvPolynomial ι A := ∑ i, MvPolynomial.monomial (e i) (algebraMap ℚ A (q i))
  have heval : MvPolynomial.aeval x p = MvPolynomial.aeval x (MvPolynomial.C c) := by
    simp only [p, map_sum, MvPolynomial.aeval_monomial, MvPolynomial.aeval_C,
      IntermediateField.algebraMap_apply]
    rfl
  have hp : p = MvPolynomial.C c := hx.algebraicClosure heval
  have hc := congrArg (fun f : MvPolynomial ι A => f.coeff (e j)) hp
  rw [MvPolynomial.coeff_C_of_ne_zero (h0 j)] at hc
  simp only [p, MvPolynomial.coeff_sum, MvPolynomial.coeff_monomial, he.eq_iff] at hc
  exact hj (by simpa using hc)

/-- The monomial corollary applies to any finite list, including mixed
monomials in an infinite family of algebraically independent generators. -/
theorem jointUniform_monomials {b d : ℕ} {ι : Type*} {K : Subfield ℝ} {x : ι → ℝ}
    (hx : ∀ j, x j ∈ K) (hind : AlgebraicIndependent ℚ x)
    (e : Fin d → ι →₀ ℕ) (he : Function.Injective e) (h0 : ∀ i, e i ≠ 0)
    (hnormal : ∀ y ∈ K, ¬ IsAlgebraic ℚ y → NormalIn b y) :
    JointUniform b (fun i => (e i).prod (fun j k => x j ^ k)) := by
  apply jointUniform_of_independentModAlgebraic _ (independentModAlgebraic_monomials hind e he h0)
    hnormal
  intro i
  exact prod_mem fun j _ => K.pow_mem (hx j) _

/-- GF-94's scalar conclusion for a single transcendental generator gives
joint uniformity of its distinct positive powers in every allowed base. -/
theorem jointUniform_powers {b d : ℕ} {x : ℝ} (hx : Transcendental ℚ x)
    (e : Fin d → ℕ) (he : Function.Injective e) (h0 : ∀ i, 0 < e i)
    (hnormal : ∀ y : ℝ, IsAlgebraic (IntermediateField.adjoin ℚ ({x} : Set ℝ)) y →
      ¬ IsAlgebraic ℚ y → NormalIn b y) : JointUniform b (fun i => x ^ e i) := by
  let K := algebraicClosure (IntermediateField.adjoin ℚ ({x} : Set ℝ)) ℝ
  have hxK : x ∈ K.toSubfield := by
    change x ∈ K
    apply mem_algebraicClosure_iff.mpr
    let a : IntermediateField.adjoin ℚ ({x} : Set ℝ) :=
      ⟨x, IntermediateField.subset_adjoin ℚ _ (Set.mem_singleton x)⟩
    exact isAlgebraic_algebraMap a
  have hfamily : AlgebraicIndependent ℚ (fun _ : Unit => x) :=
    algebraicIndependent_unique_type_iff.mpr hx
  let powers (i : Fin d) : Unit →₀ ℕ := Finsupp.single () (e i)
  have hpowers : Function.Injective powers := fun i j hij =>
    he (by simpa [powers] using congrArg (fun f : Unit →₀ ℕ => f ()) hij)
  have hpos (i : Fin d) : powers i ≠ 0 := by
    simpa [powers] using (h0 i).ne'
  simpa [powers, Finsupp.prod_single_index] using
    (jointUniform_monomials (K := K.toSubfield) (fun _ => hxK) hfamily powers hpowers hpos
      (fun y hy => hnormal y (mem_algebraicClosure_iff.mp hy)))

end NormalityChecker.CapTwoJointWeyl

namespace NormalityChecker.CapTwoJointWeyl.FairCapital

section OrderedField

variable {R : Type*} [Field R] [LinearOrder R] [IsStrictOrderedRing R]
variable {n : ℕ}

private theorem one_le_weightedSum {p a : Fin n → R} (hp : ∀ i, 0 ≤ p i)
    (hpSum : ∑ i, p i = 1) (ha : ∀ i, 1 ≤ a i) : 1 ≤ ∑ i, p i * a i := by
  rw [← hpSum]
  exact sum_le_sum fun i _ => le_mul_of_one_le_right (hp i) (ha i)

/-- Rescale the positive child scores to make their weighted mean equal the
parent's capital. Over the rationals this is an executable calculation. -/
def split (parent : R) (p a : Fin n → R) (i : Fin n) : R :=
  parent * a i / (∑ j, p j * a j)

/-- Clamping every computed score below at one suffices for exact fairness,
regardless of the quality of those scores as estimates. -/
theorem split_fair {parent : R} {p a : Fin n → R} (hp : ∀ i, 0 ≤ p i)
    (hpSum : ∑ i, p i = 1) (ha : ∀ i, 1 ≤ a i) : ∑ i, p i * split parent p a i = parent := by
  calc
    ∑ i, p i * split parent p a i =
        ∑ i, (parent * (p i * a i)) / (∑ j, p j * a j) := by
      apply sum_congr rfl
      intro i _
      rw [split, mul_div_assoc]
      ring
    _ = parent := by
      rw [← sum_div, ← mul_sum, mul_div_cancel_right₀]
      exact ne_of_gt (zero_lt_one.trans_le (one_le_weightedSum hp hpSum ha))

theorem split_nonneg {parent : R} {p a : Fin n → R} (hparent : 0 ≤ parent)
    (hp : ∀ i, 0 ≤ p i) (hpSum : ∑ i, p i = 1) (ha : ∀ i, 1 ≤ a i) (i : Fin n) :
    0 ≤ split parent p a i :=
  div_nonneg (mul_nonneg hparent (zero_le_one.trans (ha i)))
    (zero_le_one.trans (one_le_weightedSum hp hpSum ha))

/-- A bound valid for every nonnegative fair strategy, including incorrect
guesses. On a path, multiplying these bounds gives the reciprocal cylinder
probability times the initial capital. -/
theorem child_le_div_probability {parent : R} {p child : Fin n → R} (hp : ∀ i, 0 ≤ p i)
    (hchild : ∀ i, 0 ≤ child i) (hfair : ∑ i, p i * child i = parent)
    (i : Fin n) (hi : 0 < p i) : child i ≤ parent / p i := by
  rw [le_div_iff₀ hi, mul_comm, ← hfair]
  exact single_le_sum (f := fun j => p j * child j) (fun j _ => mul_nonneg (hp j) (hchild j))
    (mem_univ i)

/-- For a valid guess, a uniform additive approximation to child means at
least one gives the multiplicative comparison with the ideal split. -/
theorem split_ge_of_approx {parent ε : R} {p a v : Fin n → R}
    (hparent : 0 ≤ parent) (hp : ∀ i, 0 ≤ p i) (hpSum : ∑ i, p i = 1)
    (ha : ∀ i, 1 ≤ a i) (hv : ∀ i, 1 ≤ v i) (hε : 0 ≤ ε)
    (happrox : ∀ i, |a i - v i| ≤ ε) (i : Fin n) :
    ((1 - ε) / (1 + ε)) * split parent p v i ≤ split parent p a i := by
  have lower j : (1 - ε) * v j ≤ a j := by
    have h := (abs_le.mp (happrox j)).1
    nlinarith [mul_le_mul_of_nonneg_left (hv j) hε]
  have upper j : a j ≤ (1 + ε) * v j := by
    have h := (abs_le.mp (happrox j)).2
    nlinarith [mul_le_mul_of_nonneg_left (hv j) hε]
  have haPos := zero_lt_one.trans_le (one_le_weightedSum hp hpSum ha)
  have hsum : (∑ j, p j * a j) ≤ (1 + ε) * ∑ j, p j * v j := by
    rw [mul_sum]
    exact sum_le_sum fun j _ => by
      rw [mul_left_comm]
      exact mul_le_mul_of_nonneg_left (upper j) (hp j)
  calc
    ((1 - ε) / (1 + ε)) * split parent p v i =
        (parent * ((1 - ε) * v i)) / ((1 + ε) * ∑ j, p j * v j) := by
      rw [split, div_mul_div_comm]
      congr 1
      ring
    _ ≤ split parent p a i := by
      apply div_le_div₀
      · exact mul_nonneg hparent (zero_le_one.trans (ha i))
      · exact mul_le_mul_of_nonneg_left (lower i) hparent
      · exact haPos
      · exact hsum

end OrderedField

/-- The uncomputed part of a countable pool is bounded by the omitted
weight times a uniform capital bound, for any summable nonnegative weights. -/
theorem pool_truncation {weight capital : ℕ → ℝ} {bound : ℝ} (hw : ∀ j, 0 ≤ weight j)
    (hwSum : Summable weight) (hc : ∀ j, 0 ≤ capital j ∧ capital j ≤ bound) (cutoff : ℕ) :
    let omitted := (∑' j, weight j * capital j) - ∑ j ∈ range cutoff, weight j * capital j
    0 ≤ omitted ∧ omitted ≤ (∑' j, weight (j + cutoff)) * bound := by
  have nonneg j : 0 ≤ weight j * capital j := mul_nonneg (hw j) (hc j).1
  have upper j : weight j * capital j ≤ weight j * bound :=
    mul_le_mul_of_nonneg_left (hc j).2 (hw j)
  have hpool := Summable.of_nonneg_of_le nonneg upper (hwSum.mul_right bound)
  have htail := (summable_nat_add_iff cutoff).mpr hpool
  have hwTail := (summable_nat_add_iff cutoff).mpr hwSum
  dsimp
  rw [← hpool.sum_add_tsum_nat_add cutoff, add_sub_cancel_left]
  refine ⟨tsum_nonneg (fun j => nonneg (j + cutoff)), ?_⟩
  rw [← hwTail.tsum_mul_right]
  exact htail.tsum_le_tsum (fun j => upper (j + cutoff)) (hwTail.mul_right bound)

/-- A countable pool of fair strategies is fair when its weighted child
capitals are summable. -/
theorem pool_fair {n : ℕ} {p : Fin n → ℝ} {weight parent : ℕ → ℝ} {child : ℕ → Fin n → ℝ}
    (hchild : ∀ i, Summable fun j => weight j * child j i)
    (hfair : ∀ j, ∑ i, p i * child j i = parent j) :
    ∑ i, p i * (∑' j, weight j * child j i) = ∑' j, weight j * parent j := by
  calc
    ∑ i, p i * (∑' j, weight j * child j i) = ∑' j, ∑ i, p i * (weight j * child j i) := by
      simp_rw [← (hchild _).tsum_mul_left]
      exact (Summable.tsum_finsetSum fun i _ => (hchild i).mul_left (p i)).symm
    _ = ∑' j, weight j * parent j := by
      apply tsum_congr
      intro j
      rw [← hfair j, mul_sum]
      exact sum_congr rfl fun i _ => mul_left_comm _ _ _

/-- Choose a child using rational scores, breaking ties toward the first
index. The scores can enclose values computed from real branching weights. -/
def selectChild {n : ℕ} (score : Fin (n + 1) → ℚ) : Fin (n + 1) :=
  ((List.finRange (n + 1)).argmin score).getD 0

private theorem selectChild_min {n : ℕ} (score : Fin (n + 1) → ℚ) (i : Fin (n + 1)) :
    score (selectChild score) ≤ score i := by
  unfold selectChild
  cases h : (List.finRange (n + 1)).argmin score with
  | none => simpa using List.argmin_eq_none.mp h
  | some j => exact List.le_of_mem_argmin (List.mem_finRange i) (by simp [h])

/-- The rational minimizer of an approximately computed truncated pool has
full capital at most the parent plus twice the approximation error and the
omitted capital bound. Fairness is with respect to the actual, possibly
nonuniform real probabilities. -/
theorem selectChild_capital_le {n : ℕ} {parent ε tailBound : ℝ}
    {p visible omitted : Fin (n + 1) → ℝ} (score : Fin (n + 1) → ℚ)
    (hp : ∀ i, 0 ≤ p i) (hpSum : ∑ i, p i = 1)
    (hfair : ∑ i, p i * (visible i + omitted i) = parent)
    (happrox : ∀ i, |(score i : ℝ) - visible i| ≤ ε)
    (htail : ∀ i, 0 ≤ omitted i ∧ omitted i ≤ tailBound) :
    visible (selectChild score) + omitted (selectChild score) ≤ parent + 2 * ε + tailBound := by
  let j := selectChild score
  have compare i : visible j + omitted j ≤ visible i + omitted i + (2 * ε + tailBound) := by
    have hs : (score j : ℝ) ≤ (score i : ℝ) := by exact_mod_cast selectChild_min score i
    linarith [(abs_le.mp (happrox j)).1, (abs_le.mp (happrox i)).2, (htail j).2, (htail i).1]
  calc
    visible j + omitted j = ∑ i, p i * (visible j + omitted j) := by
      rw [← sum_mul, hpSum, one_mul]
    _ ≤ ∑ i, p i * (visible i + omitted i + (2 * ε + tailBound)) :=
      sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (compare i) (hp i)
    _ = parent + 2 * ε + tailBound := by
      simp_rw [mul_add (p _) (visible _ + omitted _) (2 * ε + tailBound)]
      rw [sum_add_distrib, hfair, ← sum_mul, hpSum, one_mul, add_assoc]

/-- A finite computation suffices at a node of a countable fair pool. A
certified lower bound on the branching probabilities controls the error from
omitted strategies, including strategies based on invalid guesses. -/
theorem selectChild_pool_le {n : ℕ} {p : Fin (n + 1) → ℝ} {weight parent : ℕ → ℝ}
    {child : ℕ → Fin (n + 1) → ℝ} {probLower bound ε : ℝ} (cutoff : ℕ)
    (score : Fin (n + 1) → ℚ) (hprob : 0 < probLower) (hp : ∀ i, probLower ≤ p i)
    (hpSum : ∑ i, p i = 1) (hw : ∀ j, 0 ≤ weight j) (hwSum : Summable weight)
    (hparent : ∀ j, parent j ≤ bound) (hchild : ∀ j i, 0 ≤ child j i)
    (hfair : ∀ j, ∑ i, p i * child j i = parent j)
    (happrox : ∀ i, |(score i : ℝ) - ∑ j ∈ range cutoff, weight j * child j i| ≤ ε) :
    (∑' j, weight j * child j (selectChild score)) ≤
      (∑' j, weight j * parent j) + 2 * ε + (∑' j, weight (j + cutoff)) * (bound / probLower) := by
  have hp₀ i : 0 ≤ p i := hprob.le.trans (hp i)
  have hbound : 0 ≤ bound := by
    refine le_trans ?_ (hparent 0)
    rw [← hfair]
    exact sum_nonneg fun i _ => mul_nonneg (hp₀ i) (hchild 0 i)
  have hc i j : 0 ≤ child j i ∧ child j i ≤ bound / probLower := by
    refine ⟨hchild j i, (child_le_div_probability hp₀ (hchild j) (hfair j) i
      (hprob.trans_le (hp i))).trans ?_⟩
    exact div_le_div₀ hbound (hparent j) hprob (hp i)
  have hsum i : Summable fun j => weight j * child j i :=
    Summable.of_nonneg_of_le (fun j => mul_nonneg (hw j) (hc i j).1)
      (fun j => mul_le_mul_of_nonneg_left (hc i j).2 (hw j)) (hwSum.mul_right _)
  let full (i : Fin (n + 1)) := ∑' j, weight j * child j i
  let visible (i : Fin (n + 1)) := ∑ j ∈ range cutoff, weight j * child j i
  have parts i : visible i + (full i - visible i) = full i := by ring
  have hpool : ∑ i, p i * (visible i + (full i - visible i)) = ∑' j, weight j * parent j := by
    simp only [parts]
    exact pool_fair hsum hfair
  simpa only [parts] using selectChild_capital_le score hp₀ hpSum hpool happrox
    (fun i => pool_truncation hw hwSum (hc i) cutoff)

/-- Compute a prefix by evaluating the scores for the children of each
successive node. Only finitely many rational operations are needed given a
total score function. -/
def selectPrefix {n : ℕ} (score : List (Fin (n + 1)) → Fin (n + 1) → ℚ) :
    ℕ → List (Fin (n + 1))
  | 0 => []
  | depth + 1 =>
    let u := selectPrefix score depth
    u ++ [selectChild (score u)]

private theorem selectPrefix_length {n : ℕ} (score : List (Fin (n + 1)) → Fin (n + 1) → ℚ)
    (depth : ℕ) : (selectPrefix score depth).length = depth := by
  induction depth with
  | zero => rfl
  | succ depth ih => simp [selectPrefix, ih]

/-- Certified approximation and truncation errors add along the selected
prefix. The branching probabilities can vary from node to node. -/
theorem selectPrefix_capital_le {n : ℕ} (score : List (Fin (n + 1)) → Fin (n + 1) → ℚ)
    {capital : List (Fin (n + 1)) → ℝ} {p visible omitted : List (Fin (n + 1)) → Fin (n + 1) → ℝ}
    {ε tailBound : ℕ → ℝ} (hp : ∀ u i, 0 ≤ p u i) (hpSum : ∀ u, ∑ i, p u i = 1)
    (hfair : ∀ u, ∑ i, p u i * capital (u ++ [i]) = capital u)
    (hparts : ∀ u i, capital (u ++ [i]) = visible u i + omitted u i)
    (happrox : ∀ u i, |(score u i : ℝ) - visible u i| ≤ ε u.length)
    (htail : ∀ u i, 0 ≤ omitted u i ∧ omitted u i ≤ tailBound u.length) (depth : ℕ) :
    capital (selectPrefix score depth) ≤ capital [] + ∑ d ∈ range depth, (2 * ε d + tailBound d) := by
  induction depth with
  | zero => simp [selectPrefix]
  | succ depth ih =>
    let u := selectPrefix score depth
    have hstep := selectChild_capital_le (score u) (hp u) (hpSum u)
      (by simpa only [hparts] using hfair u) (happrox u) (htail u)
    rw [← hparts, selectPrefix_length score depth] at hstep
    rw [sum_range_succ]
    change capital (u ++ [selectChild (score u)]) ≤ _
    linarith

end NormalityChecker.CapTwoJointWeyl.FairCapital
