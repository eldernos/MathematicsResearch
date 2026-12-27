module

public import NormalityChecker.Phase91FieldBridge
public import NormalityChecker.Phase90GuardTheorem
public import Mathlib.Algebra.MvPolynomial.Rename
public import Mathlib.Algebra.MvPolynomial.Equiv
public import Mathlib.RingTheory.Polynomial.UniqueFactorization

/-!
# Phase 92 Field Bridge: Arity-Parametric Rational Interval Guard and Dynamic Fresh Spare Labels

Generalizes the bivariate guard bridge of `Phase91FieldBridge` to **arbitrary finite dimension**
`d : ℕ` and **arbitrary injective label maps** `ι : Fin d → ℕ` in exact `ℚ`/`ℕ`/`ℤ` arithmetic,
requiring **no** fixed global spare label and **no** dimension parameter in the selector:

1. Arbitrary-support sparse integer polynomials `SparsePoly = List (ℤ × List ℕ)`, finite
   variable support `activeVars p q`, and dynamically computed fresh inactive spare label
   `freshSpare vars = listMaxNat vars + 1` (`freshSpare_not_mem`, `lt_freshSpare`), plus
   arbitrary-support inactive-label invariance `evalSparseRatR_inactive_invariant`.
2. Exact bridge between `SparsePoly`, `MvPolynomial ℕ ℚ`, and `MvPolynomial (Fin d) ℚ`
   along any injective `ι : Fin d → ℕ` (`pderiv_rename_of_injective`, `rename_injective`,
   `exists_sparsePolys_of_mvPolys`), together with the UFD equivalence
   `mvRatNonconstant_iff_not_const_mul` (`MvRatNonconstant P Q ↔ ∀ c : ℚ, P ≠ C c * Q` for `Q ≠ 0`).
3. Arbitrary-variable rational interval arithmetic (`evalSparseBox`), partial-derivative
   certification (`mvCertify`), nested future persistence (`mvCertify_mono`) without mutable
   cross-shell state, and `k`-step axis-aligned Mean Value Theorem specification (`mvCertify_spec`)
   with dimension-free `ℓ_1` completion-simplex widths.
4. Dynamic-spare candidate permutations `mvCand0` and `mvCand1` swapping `(axis, spare)` at
   slot offsets `(0, 1)` while fixing all other active and inactive labels at identical offsets
   `≥ 2`, arity-parametric single-step guard theorem `mv_guard_step_margin`, total surjective
   enumeration `decodeSparseExpr`, symbolic certifications for 1D, 2D, and 3D products/quotients
   (with dynamic spare label `3` for `W_0 * W_1 * W_2` and `(W_0 * W_2) / W_1`), effective
   denominator coverage `mv_denominator_coverage_effective`, and a kernel-verified proof of
   Dirichlet's approximation theorem (`dirichlet_approx_finite`, `dirichlet_exponent_at_least_two`,
   `IrrationalityExponentTwo`).
-/

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase92Field
open Phase85Deterministic Phase84ConcreteMean Phase85Patterns Phase86Det
open Phase90Guard Phase91Field

/-! ### 1. Sparse multivariate integer polynomials, dynamic `freshSpare`, and invariance -/

/-- A sparse integer monomial `(coeff, vars)` representing `coeff * ∏_{v ∈ vars} X_v`. -/
abbrev Monom := ℤ × List ℕ

/-- A sparse multivariate integer polynomial in `ℤ[X_0, X_1, X_2, ...]`. -/
abbrev SparsePoly := List Monom

def evalMonomQ (m : Monom) (env : ℕ → ℚ) : ℚ :=
  (m.1 : ℚ) * (m.2.map env).prod

def evalSparseQ (p : SparsePoly) (env : ℕ → ℚ) : ℚ :=
  (p.map (evalMonomQ · env)).sum

noncomputable def evalMonomR (m : Monom) (env : ℕ → ℝ) : ℝ :=
  (m.1 : ℝ) * (m.2.map env).prod

noncomputable def evalSparseR (p : SparsePoly) (env : ℕ → ℝ) : ℝ :=
  (p.map (evalMonomR · env)).sum

def evalSparseRatQ (p q : SparsePoly) (env : ℕ → ℚ) : ℚ :=
  evalSparseQ p env / evalSparseQ q env

noncomputable def evalSparseRatR (p q : SparsePoly) (env : ℕ → ℝ) : ℝ :=
  evalSparseR p env / evalSparseR q env

private lemma map_prod_cast (vs : List ℕ) (env : ℕ → ℚ) :
    (((vs.map env).prod : ℚ) : ℝ) = (vs.map (fun k => (env k : ℝ))).prod := by
  induction vs with
  | nil => simp
  | cons v rest ih => simp [ih]

theorem evalMonomQ_cast (m : Monom) (env : ℕ → ℚ) :
    (evalMonomQ m env : ℝ) = evalMonomR m (fun k => (env k : ℝ)) := by
  simp only [evalMonomQ, evalMonomR, Rat.cast_mul, Rat.cast_intCast, map_prod_cast]

theorem evalSparseQ_cast (p : SparsePoly) (env : ℕ → ℚ) :
    (evalSparseQ p env : ℝ) = evalSparseR p (fun k => (env k : ℝ)) := by
  induction p with
  | nil => simp [evalSparseQ, evalSparseR]
  | cons m rest ih =>
    change ((evalMonomQ m env + evalSparseQ rest env : ℚ) : ℝ) =
      evalMonomR m (fun k => (env k : ℝ)) + evalSparseR rest (fun k => (env k : ℝ))
    rw [Rat.cast_add, evalMonomQ_cast, ih]

theorem evalSparseRatQ_cast (p q : SparsePoly) (env : ℕ → ℚ) :
    (evalSparseRatQ p q env : ℝ) = evalSparseRatR p q (fun k => (env k : ℝ)) := by
  simp [evalSparseRatQ, evalSparseRatR, evalSparseQ_cast]

/-- All variable labels syntactically appearing in `p : SparsePoly`. -/
def sparseVars (p : SparsePoly) : List ℕ :=
  p.flatMap Prod.snd

def insertUniqueNat (acc : List ℕ) (x : ℕ) : List ℕ :=
  if x ∈ acc then acc else acc ++ [x]

/-- Deduplicated list of active variable labels appearing in either `p` or `q`,
preserving first-appearance order. -/
def activeVars (p q : SparsePoly) : List ℕ :=
  (sparseVars p ++ sparseVars q).foldl insertUniqueNat []

private lemma mem_foldl_insertUniqueNat (xs acc : List ℕ) (v : ℕ) :
    v ∈ xs.foldl insertUniqueNat acc ↔ v ∈ acc ∨ v ∈ xs := by
  induction xs generalizing acc with
  | nil => simp
  | cons x rest ih =>
    simp only [List.foldl_cons, ih, insertUniqueNat]
    by_cases hx : x ∈ acc
    · simp only [hx, ↓reduceIte, List.mem_cons]
      constructor
      · rintro (ha | hr)
        · exact Or.inl ha
        · exact Or.inr (Or.inr hr)
      · rintro (ha | rfl | hr)
        · exact Or.inl ha
        · exact Or.inl hx
        · exact Or.inr hr
    · simp only [hx, ↓reduceIte, List.mem_append, List.mem_cons]
      tauto

private lemma nodup_foldl_insertUniqueNat (xs : List ℕ) :
    ∀ {acc : List ℕ}, acc.Nodup → (xs.foldl insertUniqueNat acc).Nodup := by
  induction xs with
  | nil => intro _ h; exact h
  | cons x rest ih =>
    intro acc hacc
    simp only [List.foldl_cons]
    apply ih
    unfold insertUniqueNat
    split_ifs with hx
    · exact hacc
    · refine List.Nodup.append hacc (List.nodup_singleton x) ?_
      intro a ha hb
      rw [List.mem_singleton] at hb
      subst hb
      exact hx ha

theorem mem_activeVars {p q : SparsePoly} {v : ℕ} :
    v ∈ activeVars p q ↔ v ∈ sparseVars p ∨ v ∈ sparseVars q := by
  simp [activeVars, mem_foldl_insertUniqueNat]

theorem nodup_activeVars (p q : SparsePoly) : (activeVars p q).Nodup :=
  nodup_foldl_insertUniqueNat _ List.nodup_nil

/-- Maximum element of a `List ℕ` (`0` on `[]`). -/
def listMaxNat : List ℕ → ℕ
  | [] => 0
  | x :: xs => max x (listMaxNat xs)

/-- Dynamically computed fresh inactive spare label strictly exceeding every label in `vars`. -/
def freshSpare (vars : List ℕ) : ℕ :=
  listMaxNat vars + 1

theorem le_listMaxNat {x : ℕ} {xs : List ℕ} (hx : x ∈ xs) : x ≤ listMaxNat xs := by
  induction xs with
  | nil => cases hx
  | cons y ys ih =>
    rcases List.mem_cons.mp hx with rfl | hmem
    · exact le_max_left _ _
    · exact (ih hmem).trans (le_max_right _ _)

theorem lt_freshSpare {x : ℕ} {xs : List ℕ} (hx : x ∈ xs) : x < freshSpare xs :=
  Nat.lt_succ_of_le (le_listMaxNat hx)

theorem freshSpare_not_mem (xs : List ℕ) : freshSpare xs ∉ xs :=
  fun h => Nat.lt_irrefl _ (lt_freshSpare h)

theorem one_le_freshSpare (xs : List ℕ) : 1 ≤ freshSpare xs := by
  unfold freshSpare
  omega

theorem evalSparseQ_congr (p : SparsePoly) {env1 env2 : ℕ → ℚ}
    (h : ∀ v ∈ sparseVars p, env1 v = env2 v) :
    evalSparseQ p env1 = evalSparseQ p env2 := by
  induction p with
  | nil => rfl
  | cons m rest ih =>
    have hm : (m.2.map env1).prod = (m.2.map env2).prod := by
      congr 1
      refine List.map_congr_left fun v hv => h v ?_
      simp [sparseVars, hv]
    simp only [evalSparseQ, List.map_cons, List.sum_cons, evalMonomQ, hm] at ih ⊢
    rw [ih (fun v hv => h v (by simp [sparseVars] at hv ⊢; exact Or.inr hv))]

theorem evalSparseR_congr (p : SparsePoly) {env1 env2 : ℕ → ℝ}
    (h : ∀ v ∈ sparseVars p, env1 v = env2 v) :
    evalSparseR p env1 = evalSparseR p env2 := by
  induction p with
  | nil => rfl
  | cons m rest ih =>
    have hm : (m.2.map env1).prod = (m.2.map env2).prod := by
      congr 1
      refine List.map_congr_left fun v hv => h v ?_
      simp [sparseVars, hv]
    simp only [evalSparseR, List.map_cons, List.sum_cons, evalMonomR, hm] at ih ⊢
    rw [ih (fun v hv => h v (by simp [sparseVars] at hv ⊢; exact Or.inr hv))]

theorem evalSparseRatQ_congr (p q : SparsePoly) {env1 env2 : ℕ → ℚ}
    (h : ∀ v ∈ activeVars p q, env1 v = env2 v) :
    evalSparseRatQ p q env1 = evalSparseRatQ p q env2 := by
  unfold evalSparseRatQ
  rw [evalSparseQ_congr p (fun v hv => h v (mem_activeVars.mpr (Or.inl hv))),
      evalSparseQ_congr q (fun v hv => h v (mem_activeVars.mpr (Or.inr hv)))]

theorem evalSparseRatR_congr (p q : SparsePoly) {env1 env2 : ℕ → ℝ}
    (h : ∀ v ∈ activeVars p q, env1 v = env2 v) :
    evalSparseRatR p q env1 = evalSparseRatR p q env2 := by
  unfold evalSparseRatR
  rw [evalSparseR_congr p (fun v hv => h v (mem_activeVars.mpr (Or.inl hv))),
      evalSparseR_congr q (fun v hv => h v (mem_activeVars.mpr (Or.inr hv)))]

/-- **Arbitrary-Arity Inactive-Label Invariance Theorem.**
For ANY rational expression `(p, q) : SparsePoly × SparsePoly`, modifying a label stream
arbitrarily among labels outside `activeVars p q` (in particular, permuting or swapping with
`freshSpare (activeVars p q)`) leaves `R(W)` strictly invariant. -/
theorem evalSparseRatR_inactive_invariant (p q : SparsePoly) {l₁ l₂ : ℕ → ℕ}
    (h : ∀ v ∈ activeVars p q, ∀ m, m % 2 = 1 → (l₁ m = v ↔ l₂ m = v)) :
    evalSparseRatR p q (fun i => value l₁ (singleLabel i)) =
    evalSparseRatR p q (fun i => value l₂ (singleLabel i)) :=
  evalSparseRatR_congr p q fun v hv => value_congr_label v (h v hv)

/-! ### 2. `SparsePoly` algebra, formal partial derivatives, `MvPolynomial` bridge, and UFD test -/

def sparseConst (c : ℤ) : SparsePoly := [(c, [])]

def sparseVar (lbl : ℕ) : SparsePoly := [(1, [lbl])]

def sparseAdd (p q : SparsePoly) : SparsePoly := p ++ q

def sparseNeg (p : SparsePoly) : SparsePoly :=
  p.map (fun m => (-m.1, m.2))

def sparseSub (p q : SparsePoly) : SparsePoly :=
  sparseAdd p (sparseNeg q)

def sparseScaleInt (c : ℤ) (p : SparsePoly) : SparsePoly :=
  p.map (fun m => (c * m.1, m.2))

def sparseMul (p q : SparsePoly) : SparsePoly :=
  p.flatMap (fun m1 => q.map (fun m2 => (m1.1 * m2.1, m1.2 ++ m2.2)))

/-- Product-rule expansion of `∂/∂X_{lbl}` on a monomial variable list `vs`. -/
def derivVars (lbl : ℕ) : List ℕ → List (List ℕ)
  | [] => []
  | v :: vs =>
    let rest := (derivVars lbl vs).map (v :: ·)
    if v = lbl then vs :: rest else rest

/-- Formal partial derivative `∂/∂X_{lbl}` on `SparsePoly`. -/
def sparseDeriv (lbl : ℕ) (p : SparsePoly) : SparsePoly :=
  p.flatMap (fun m => (derivVars lbl m.2).map (fun vs => (m.1, vs)))

/-- Formal partial Wronskian `H_{lbl} = (∂_{lbl} P) * Q - P * (∂_{lbl} Q)`. -/
def sparseWronskian (lbl : ℕ) (p q : SparsePoly) : SparsePoly :=
  sparseSub (sparseMul (sparseDeriv lbl p) q) (sparseMul p (sparseDeriv lbl q))

private lemma mem_derivVars_subset {lbl : ℕ} {vs ws : List ℕ}
    (h : ws ∈ derivVars lbl vs) {u : ℕ} (hu : u ∈ ws) : u ∈ vs := by
  induction vs generalizing ws with
  | nil => simp [derivVars] at h
  | cons v rest ih =>
    unfold derivVars at h
    dsimp only at h
    split_ifs at h with hv
    · rcases List.mem_cons.mp h with rfl | hmap
      · exact List.mem_cons_of_mem v hu
      · obtain ⟨ws0, hws0, rfl⟩ := List.mem_map.mp hmap
        rcases List.mem_cons.mp hu with rfl | hu0
        · exact List.mem_cons_self
        · exact List.mem_cons_of_mem v (ih hws0 hu0)
    · obtain ⟨ws0, hws0, rfl⟩ := List.mem_map.mp h
      rcases List.mem_cons.mp hu with rfl | hu0
      · exact List.mem_cons_self
      · exact List.mem_cons_of_mem v (ih hws0 hu0)

theorem mem_sparseVars_sparseAdd {p q : SparsePoly} {u : ℕ}
    (h : u ∈ sparseVars (sparseAdd p q)) : u ∈ sparseVars p ∨ u ∈ sparseVars q := by
  simpa [sparseVars, sparseAdd] using h

theorem mem_sparseVars_sparseNeg {p : SparsePoly} {u : ℕ}
    (h : u ∈ sparseVars (sparseNeg p)) : u ∈ sparseVars p := by
  simp only [sparseVars, sparseNeg, List.mem_flatMap, List.mem_map] at h ⊢
  obtain ⟨m, ⟨m0, hm0, rfl⟩, hu⟩ := h
  exact ⟨m0, hm0, hu⟩

theorem mem_sparseVars_sparseSub {p q : SparsePoly} {u : ℕ}
    (h : u ∈ sparseVars (sparseSub p q)) : u ∈ sparseVars p ∨ u ∈ sparseVars q := by
  rcases mem_sparseVars_sparseAdd h with hp | hq
  · exact Or.inl hp
  · exact Or.inr (mem_sparseVars_sparseNeg hq)

theorem mem_sparseVars_sparseScaleInt {c : ℤ} {p : SparsePoly} {u : ℕ}
    (h : u ∈ sparseVars (sparseScaleInt c p)) : u ∈ sparseVars p := by
  simp only [sparseVars, sparseScaleInt, List.mem_flatMap, List.mem_map] at h ⊢
  obtain ⟨m, ⟨m0, hm0, rfl⟩, hu⟩ := h
  exact ⟨m0, hm0, hu⟩

theorem mem_sparseVars_sparseMul {p q : SparsePoly} {u : ℕ}
    (h : u ∈ sparseVars (sparseMul p q)) : u ∈ sparseVars p ∨ u ∈ sparseVars q := by
  simp only [sparseVars, sparseMul, List.mem_flatMap, List.mem_map] at h ⊢
  obtain ⟨m, ⟨m1, hm1, m2, hm2, rfl⟩, hu⟩ := h
  rcases List.mem_append.mp hu with h1 | h2
  · exact Or.inl ⟨m1, hm1, h1⟩
  · exact Or.inr ⟨m2, hm2, h2⟩

theorem mem_sparseVars_sparseDeriv {lbl : ℕ} {p : SparsePoly} {u : ℕ}
    (h : u ∈ sparseVars (sparseDeriv lbl p)) : u ∈ sparseVars p := by
  simp only [sparseVars, sparseDeriv, List.mem_flatMap, List.mem_map] at h ⊢
  obtain ⟨m', ⟨m, hm, ws, hws, rfl⟩, hu⟩ := h
  exact ⟨m, hm, mem_derivVars_subset hws hu⟩

theorem mem_sparseVars_sparseWronskian {lbl : ℕ} {p q : SparsePoly} {u : ℕ}
    (h : u ∈ sparseVars (sparseWronskian lbl p q)) : u ∈ activeVars p q := by
  rw [mem_activeVars]
  rcases mem_sparseVars_sparseSub h with h1 | h2
  · rcases mem_sparseVars_sparseMul h1 with hdp | hq
    · exact Or.inl (mem_sparseVars_sparseDeriv hdp)
    · exact Or.inr hq
  · rcases mem_sparseVars_sparseMul h2 with hp | hdq
    · exact Or.inl hp
    · exact Or.inr (mem_sparseVars_sparseDeriv hdq)

noncomputable def monomToMvNat (m : Monom) : MvPolynomial ℕ ℚ :=
  MvPolynomial.C (m.1 : ℚ) * (m.2.map MvPolynomial.X).prod

noncomputable def sparseToMvNat (p : SparsePoly) : MvPolynomial ℕ ℚ :=
  (p.map monomToMvNat).sum

private lemma aeval_vars_prod (vs : List ℕ) (env : ℕ → ℝ) :
    MvPolynomial.aeval env (vs.map (MvPolynomial.X (R := ℚ))).prod = (vs.map env).prod := by
  induction vs with
  | nil => simp
  | cons v rest ih => simp [ih]

theorem aeval_sparseToMvNat (p : SparsePoly) (env : ℕ → ℝ) :
    MvPolynomial.aeval env (sparseToMvNat p) = evalSparseR p env := by
  induction p with
  | nil => simp [sparseToMvNat, evalSparseR]
  | cons m rest ih =>
    have hm : MvPolynomial.aeval env (monomToMvNat m) = evalMonomR m env := by
      simp [monomToMvNat, evalMonomR, aeval_vars_prod]
    change MvPolynomial.aeval env (monomToMvNat m + sparseToMvNat rest) =
      evalMonomR m env + evalSparseR rest env
    rw [map_add, hm, ih]

theorem sparseToMvNat_sparseConst (c : ℤ) :
    sparseToMvNat (sparseConst c) = MvPolynomial.C (c : ℚ) := by
  simp [sparseConst, sparseToMvNat, monomToMvNat]

theorem sparseToMvNat_sparseVar (lbl : ℕ) :
    sparseToMvNat (sparseVar lbl) = MvPolynomial.X lbl := by
  simp [sparseVar, sparseToMvNat, monomToMvNat]

theorem sparseToMvNat_sparseAdd (p q : SparsePoly) :
    sparseToMvNat (sparseAdd p q) = sparseToMvNat p + sparseToMvNat q := by
  simp [sparseToMvNat, sparseAdd]

theorem sparseToMvNat_sparseNeg (p : SparsePoly) :
    sparseToMvNat (sparseNeg p) = -sparseToMvNat p := by
  induction p with
  | nil => simp [sparseNeg, sparseToMvNat]
  | cons m rest ih =>
    simp only [sparseNeg, sparseToMvNat, List.map_cons, List.sum_cons, monomToMvNat,
      Int.cast_neg, map_neg, neg_mul] at ih ⊢
    rw [ih, neg_add]

theorem sparseToMvNat_sparseSub (p q : SparsePoly) :
    sparseToMvNat (sparseSub p q) = sparseToMvNat p - sparseToMvNat q := by
  rw [sparseSub, sparseToMvNat_sparseAdd, sparseToMvNat_sparseNeg, sub_eq_add_neg]

theorem sparseToMvNat_sparseScaleInt (c : ℤ) (p : SparsePoly) :
    sparseToMvNat (sparseScaleInt c p) = MvPolynomial.C (c : ℚ) * sparseToMvNat p := by
  induction p with
  | nil => simp [sparseScaleInt, sparseToMvNat]
  | cons m rest ih =>
    simp only [sparseScaleInt, sparseToMvNat, List.map_cons, List.sum_cons, monomToMvNat,
      Int.cast_mul, map_mul] at ih ⊢
    rw [ih]
    ring

theorem sparseToMvNat_sparseMul (p q : SparsePoly) :
    sparseToMvNat (sparseMul p q) = sparseToMvNat p * sparseToMvNat q := by
  induction p with
  | nil => simp [sparseMul, sparseToMvNat]
  | cons m1 rest ih =>
    have hrow : sparseToMvNat (q.map (fun m2 => (m1.1 * m2.1, m1.2 ++ m2.2))) =
        monomToMvNat m1 * sparseToMvNat q := by
      clear ih rest
      induction q with
      | nil => simp [sparseToMvNat]
      | cons m2 qs ihq =>
        simp only [sparseToMvNat, List.map_cons, List.sum_cons, monomToMvNat,
          List.map_append, List.prod_append, Int.cast_mul, map_mul] at ihq ⊢
        rw [ihq]
        ring
    simp only [sparseMul, List.flatMap_cons]
    change sparseToMvNat (sparseAdd (q.map (fun m2 => (m1.1 * m2.1, m1.2 ++ m2.2)))
      (sparseMul rest q)) = (monomToMvNat m1 + sparseToMvNat rest) * sparseToMvNat q
    rw [sparseToMvNat_sparseAdd, hrow, ih, add_mul]

private lemma pderiv_vars_prod (lbl : ℕ) (vs : List ℕ) :
    MvPolynomial.pderiv lbl (vs.map (MvPolynomial.X (R := ℚ))).prod =
      ((derivVars lbl vs).map (fun ws => (ws.map (MvPolynomial.X (R := ℚ))).prod)).sum := by
  induction vs with
  | nil => simp [derivVars]
  | cons v rest ih =>
    simp only [List.map_cons, List.prod_cons, Derivation.leibniz, ih, smul_eq_mul]
    have hmul_sum : MvPolynomial.X (R := ℚ) v *
        ((derivVars lbl rest).map (fun ws => (ws.map (MvPolynomial.X (R := ℚ))).prod)).sum =
        (((derivVars lbl rest).map (v :: ·)).map
          (fun ws => (ws.map (MvPolynomial.X (R := ℚ))).prod)).sum := by
      induction (derivVars lbl rest) with
      | nil => simp
      | cons ws wss ihw =>
        simp only [List.map_cons, List.prod_cons, List.sum_cons, mul_add, ihw]
    by_cases hv : v = lbl
    · subst hv
      simp [derivVars, hmul_sum, add_comm]
    · simp [derivVars, hv, hmul_sum]

theorem sparseToMvNat_sparseDeriv (lbl : ℕ) (p : SparsePoly) :
    sparseToMvNat (sparseDeriv lbl p) = MvPolynomial.pderiv lbl (sparseToMvNat p) := by
  induction p with
  | nil => simp [sparseDeriv, sparseToMvNat]
  | cons m rest ih =>
    have hm : sparseToMvNat ((derivVars lbl m.2).map (fun vs => (m.1, vs))) =
        MvPolynomial.pderiv lbl (monomToMvNat m) := by
      unfold monomToMvNat
      rw [Derivation.leibniz, MvPolynomial.pderiv_C, pderiv_vars_prod]
      simp only [smul_eq_mul, mul_zero, add_zero]
      unfold sparseToMvNat monomToMvNat
      induction (derivVars lbl m.2) with
      | nil => simp
      | cons ws wss ihw =>
        simp only [List.map_cons, List.sum_cons, mul_add] at ihw ⊢
        rw [← ihw]
    simp only [sparseDeriv, List.flatMap_cons]
    change sparseToMvNat (sparseAdd ((derivVars lbl m.2).map (fun vs => (m.1, vs)))
      (sparseDeriv lbl rest)) = MvPolynomial.pderiv lbl (monomToMvNat m + sparseToMvNat rest)
    rw [sparseToMvNat_sparseAdd, hm, ih, map_add]

theorem sparseToMvNat_sparseWronskian (lbl : ℕ) (p q : SparsePoly) :
    sparseToMvNat (sparseWronskian lbl p q) =
      MvPolynomial.pderiv lbl (sparseToMvNat p) * sparseToMvNat q -
        sparseToMvNat p * MvPolynomial.pderiv lbl (sparseToMvNat q) := by
  simp [sparseWronskian, sparseToMvNat_sparseSub, sparseToMvNat_sparseMul,
    sparseToMvNat_sparseDeriv]

theorem evalSparseR_sparseAdd (p q : SparsePoly) (env : ℕ → ℝ) :
    evalSparseR (sparseAdd p q) env = evalSparseR p env + evalSparseR q env := by
  simp [← aeval_sparseToMvNat, sparseToMvNat_sparseAdd]

theorem evalSparseR_sparseSub (p q : SparsePoly) (env : ℕ → ℝ) :
    evalSparseR (sparseSub p q) env = evalSparseR p env - evalSparseR q env := by
  simp [← aeval_sparseToMvNat, sparseToMvNat_sparseSub]

theorem evalSparseR_sparseScaleInt (c : ℤ) (p : SparsePoly) (env : ℕ → ℝ) :
    evalSparseR (sparseScaleInt c p) env = (c : ℝ) * evalSparseR p env := by
  simp [← aeval_sparseToMvNat, sparseToMvNat_sparseScaleInt]

theorem evalSparseR_sparseMul (p q : SparsePoly) (env : ℕ → ℝ) :
    evalSparseR (sparseMul p q) env = evalSparseR p env * evalSparseR q env := by
  simp [← aeval_sparseToMvNat, sparseToMvNat_sparseMul]

/-- Formal partial derivative commutes with `MvPolynomial.rename ι` for injective `ι`. -/
theorem pderiv_rename_of_injective {d : ℕ} {ι : Fin d → ℕ} (hι : Function.Injective ι)
    (k : Fin d) (P : MvPolynomial (Fin d) ℚ) :
    MvPolynomial.pderiv (ι k) (MvPolynomial.rename ι P) =
      MvPolynomial.rename ι (MvPolynomial.pderiv k P) := by
  induction P using MvPolynomial.induction_on with
  | C r =>
    simp
  | add f g ihf ihg =>
    simp [map_add, ihf, ihg]
  | mul_X f j ih =>
    rw [map_mul, MvPolynomial.rename_X, Derivation.leibniz, Derivation.leibniz]
    simp only [smul_eq_mul, map_add, map_mul, MvPolynomial.rename_X, ih]
    by_cases hkj : k = j
    · subst hkj
      simp
    · have hne : ι k ≠ ι j := fun e => hkj (hι e)
      simp [hkj, hne]

/-- Injectivity of `MvPolynomial.rename ι` for EVERY `d : ℕ` (including `d = 0`) and
injective `ι : Fin d → ℕ`. -/
theorem rename_injective {d : ℕ} {ι : Fin d → ℕ} (hι : Function.Injective ι) :
    Function.Injective (MvPolynomial.rename (R := ℚ) ι) := by
  cases d with
  | zero =>
    intro P Q hPQ
    have hP0 : P = MvPolynomial.C (P.coeff 0) := by
      ext s
      have hs : s = 0 := Subsingleton.elim s 0
      subst hs; simp
    have hQ0 : Q = MvPolynomial.C (Q.coeff 0) := by
      ext s
      have hs : s = 0 := Subsingleton.elim s 0
      subst hs; simp
    rw [hP0, hQ0] at hPQ ⊢
    have hev := congrArg (MvPolynomial.eval (fun _ : ℕ => (0 : ℚ))) hPQ
    simp only [MvPolynomial.rename_C, MvPolynomial.eval_C] at hev
    rw [hev]
  | succ d =>
    classical
    let inv : ℕ → Fin (d + 1) := fun n =>
      if h : ∃ k : Fin (d + 1), ι k = n then Classical.choose h else 0
    have hleft : inv ∘ ι = id := by
      funext k
      have hex : ∃ k' : Fin (d + 1), ι k' = ι k := ⟨k, rfl⟩
      dsimp only [Function.comp_apply, inv]
      rw [dite_eq_left hex]
      exact hι (Classical.choose_spec hex)
    intro P Q hPQ
    have hback := congrArg (MvPolynomial.rename (R := ℚ) inv) hPQ
    simpa only [MvPolynomial.rename_rename, hleft, MvPolynomial.rename_id,
      AlgHom.coe_id, id_eq] using hback

/-- Denominator clearing from `MvPolynomial (Fin d) ℚ` along `ι : Fin d → ℕ` to `SparsePoly`,
tracking that all variable labels lie in `univ.image ι`. -/
theorem exists_sparsePoly_of_mvPoly {d : ℕ} (ι : Fin d → ℕ) (P : MvPolynomial (Fin d) ℚ) :
    ∃ (L : ℕ) (p : SparsePoly), 0 < L ∧
      sparseToMvNat p = MvPolynomial.C (L : ℚ) * MvPolynomial.rename ι P ∧
      ∀ v ∈ sparseVars p, v ∈ univ.image ι := by
  induction P using MvPolynomial.induction_on with
  | C r =>
    refine ⟨r.den, sparseConst r.num, r.pos, ?_, ?_⟩
    · rw [sparseToMvNat_sparseConst, MvPolynomial.rename_C, ← map_mul]
      congr 1
      have hd : (r.den : ℚ) ≠ 0 := by exact_mod_cast r.den_nz
      have hr := (div_eq_iff hd).mp (Rat.num_div_den r)
      linarith
    · intro v hv
      simp [sparseConst, sparseVars] at hv
  | add f g ihf ihg =>
    obtain ⟨Lf, pf, hLf, hpf, hvf⟩ := ihf
    obtain ⟨Lg, pg, hLg, hpg, hvg⟩ := ihg
    refine ⟨Lf * Lg, sparseAdd (sparseScaleInt Lg pf) (sparseScaleInt Lf pg),
      mul_pos hLf hLg, ?_, ?_⟩
    · rw [sparseToMvNat_sparseAdd, sparseToMvNat_sparseScaleInt, sparseToMvNat_sparseScaleInt,
        hpf, hpg]
      push_cast
      simp only [map_add, map_mul]
      ring
    · intro v hv
      rcases mem_sparseVars_sparseAdd hv with h1 | h2
      · exact hvf v (mem_sparseVars_sparseScaleInt h1)
      · exact hvg v (mem_sparseVars_sparseScaleInt h2)
  | mul_X f k ih =>
    obtain ⟨Lf, pf, hLf, hpf, hvf⟩ := ih
    refine ⟨Lf, sparseMul pf (sparseVar (ι k)), hLf, ?_, ?_⟩
    · rw [sparseToMvNat_sparseMul, sparseToMvNat_sparseVar, hpf, map_mul,
        MvPolynomial.rename_X, mul_assoc]
    · intro v hv
      rcases mem_sparseVars_sparseMul hv with h1 | h2
      · exact hvf v h1
      · simp only [sparseVar, sparseVars, List.flatMap_cons, List.flatMap_nil,
          List.append_nil, List.mem_singleton] at h2
        subst h2
        exact mem_image.mpr ⟨k, mem_univ k, rfl⟩

/-- Simultaneous denominator clearing for any pair `P, Q : MvPolynomial (Fin d) ℚ` along `ι`,
with `activeVars p q ⊆ univ.image ι`. -/
theorem exists_sparsePolys_of_mvPolys {d : ℕ} (ι : Fin d → ℕ)
    (P Q : MvPolynomial (Fin d) ℚ) :
    ∃ (L : ℕ) (p q : SparsePoly), 0 < L ∧
      sparseToMvNat p = MvPolynomial.C (L : ℚ) * MvPolynomial.rename ι P ∧
      sparseToMvNat q = MvPolynomial.C (L : ℚ) * MvPolynomial.rename ι Q ∧
      ∀ v ∈ activeVars p q, v ∈ univ.image ι := by
  obtain ⟨LP, p0, hLP, hp0, hvp⟩ := exists_sparsePoly_of_mvPoly ι P
  obtain ⟨LQ, q0, hLQ, hq0, hvq⟩ := exists_sparsePoly_of_mvPoly ι Q
  refine ⟨LP * LQ, sparseScaleInt LQ p0, sparseScaleInt LP q0, mul_pos hLP hLQ, ?_, ?_, ?_⟩
  · rw [sparseToMvNat_sparseScaleInt, hp0]
    push_cast; simp only [map_mul]; ring
  · rw [sparseToMvNat_sparseScaleInt, hq0]
    push_cast; simp only [map_mul]; ring
  · intro v hv
    rcases mem_activeVars.mp hv with h1 | h2
    · exact hvp v (mem_sparseVars_sparseScaleInt h1)
    · exact hvq v (mem_sparseVars_sparseScaleInt h2)

/-- Arbitrary-dimension nonconstant rational function predicate over `ℚ`:
at least one partial Wronskian `(∂_k P) * Q - P * (∂_k Q)` (`k : Fin d`) is formally nonzero. -/
def MvRatNonconstant {d : ℕ} (P Q : MvPolynomial (Fin d) ℚ) : Prop :=
  ∃ k : Fin d, MvPolynomial.pderiv k P * Q - P * MvPolynomial.pderiv k Q ≠ 0

theorem totalDegree_pderiv_lt_mv {d : ℕ} (k : Fin d) {P : MvPolynomial (Fin d) ℚ}
    (hP : 0 < P.totalDegree) :
    (MvPolynomial.pderiv k P).totalDegree < P.totalDegree := by
  have hle : (MvPolynomial.pderiv k P).totalDegree ≤ P.totalDegree - 1 := by
    rw [MvPolynomial.totalDegree]
    refine Finset.sup_le fun m hm => ?_
    have hne : (MvPolynomial.pderiv k P).coeff m ≠ 0 := MvPolynomial.mem_support_iff.mp hm
    rw [MvPolynomial.coeff_pderiv] at hne
    have hpm : m + Finsupp.single k 1 ∈ P.support :=
      MvPolynomial.mem_support_iff.mpr (left_ne_zero_of_mul hne)
    have hsup : (m + Finsupp.single k 1).sum (fun _ e => e) ≤ P.totalDegree :=
      Finset.le_sup (f := fun s => s.sum fun _ e => e) hpm
    have hadd : (m + Finsupp.single k 1).sum (fun _ e => e) = m.sum (fun _ e => e) + 1 := by
      rw [Finsupp.sum_add_index' (fun _ => rfl) (fun _ _ _ => rfl), Finsupp.sum_single_index rfl]
    omega
  omega

theorem exists_pderiv_ne_zero_mv {d : ℕ} {P : MvPolynomial (Fin d) ℚ}
    (hP : 0 < P.totalDegree) :
    ∃ k : Fin d, MvPolynomial.pderiv k P ≠ 0 := by
  have hneC : P ≠ MvPolynomial.C (P.coeff 0) := fun he => by
    have := MvPolynomial.totalDegree_eq_zero_iff_eq_C.mpr he
    omega
  have hex : ∃ s : Fin d →₀ ℕ, s ≠ 0 ∧ P.coeff s ≠ 0 := by
    by_contra h
    push Not at h
    apply hneC
    ext s
    by_cases hs : s = 0
    · subst hs; simp
    · rw [h s hs, MvPolynomial.coeff_C, ite_eq_right (Ne.symm hs)]
  obtain ⟨s, hs0, hcs⟩ := hex
  have hpos : ∃ k : Fin d, 0 < s k := by
    by_contra h
    push Not at h
    apply hs0
    ext k
    have := h k
    simp only [Finsupp.coe_zero, Pi.zero_apply]
    omega
  obtain ⟨k, hk⟩ := hpos
  refine ⟨k, fun hzero => ?_⟩
  let m : Fin d →₀ ℕ := s - Finsupp.single k 1
  have hms : m + Finsupp.single k 1 = s := by
    ext j
    simp only [m, Finsupp.coe_add, Finsupp.coe_tsub, Pi.add_apply, Pi.sub_apply,
      Finsupp.single_apply]
    by_cases hj : k = j
    · subst hj; simp; omega
    · simp [hj]
  have hc_m := MvPolynomial.coeff_pderiv (i := k) P m
  rw [hzero, hms] at hc_m
  simp only [AddMonoidAlgebra.coeff_zero] at hc_m
  exact (mul_ne_zero hcs (by positivity : (m k : ℚ) + 1 ≠ 0)) hc_m.symm

theorem mvPoly_eq_C_of_forall_pderiv_zero {d : ℕ} {P : MvPolynomial (Fin d) ℚ}
    (h : ∀ k : Fin d, MvPolynomial.pderiv k P = 0) :
    P = MvPolynomial.C (P.coeff 0) := by
  by_contra hne
  have hpos : 0 < P.totalDegree := by
    by_contra h0
    exact hne (MvPolynomial.totalDegree_eq_zero_iff_eq_C.mp (Nat.eq_zero_of_not_pos h0))
  obtain ⟨k, hk⟩ := exists_pderiv_ne_zero_mv hpos
  exact hk (h k)

private lemma isolateVar_pderiv {d : ℕ} (k : Fin d) :
    let e : Fin d ≃ Option {j : Fin d // j ≠ k} :=
      { toFun := fun j => if h : j = k then none else some ⟨j, h⟩
        invFun := fun o => match o with | none => k | some j => j.1
        left_inv := fun j => by by_cases h : j = k <;> simp [h]
        right_inv := fun o => by cases o with | none => simp | some j => simp [j.2] }
    let Φ : MvPolynomial (Fin d) ℚ ≃ₐ[ℚ] Polynomial (MvPolynomial {j : Fin d // j ≠ k} ℚ) :=
      (MvPolynomial.renameEquiv ℚ e).trans (MvPolynomial.optionEquivLeft ℚ {j : Fin d // j ≠ k})
    ∀ (F : MvPolynomial (Fin d) ℚ),
      Φ (MvPolynomial.pderiv k F) = Polynomial.derivative (Φ F) := by
  intro e Φ F
  induction F using MvPolynomial.induction_on with
  | C r =>
    simp [Φ]
  | add f g ihf ihg =>
    simp [map_add, ihf, ihg]
  | mul_X f j ih =>
    rw [Derivation.leibniz]
    simp only [smul_eq_mul, map_add, map_mul, Polynomial.derivative_mul, ih]
    by_cases hjk : j = k
    · subst hjk
      have hX : Φ (MvPolynomial.X j) = Polynomial.X := by
        simp [Φ, e]
      rw [MvPolynomial.pderiv_X_self, map_one, hX, Polynomial.derivative_X]
      ring
    · have hX : Φ (MvPolynomial.X j) = Polynomial.C (MvPolynomial.X ⟨j, hjk⟩) := by
        simp [Φ, e, hjk]
      rw [MvPolynomial.pderiv_X_of_ne hjk, map_zero, hX, Polynomial.derivative_C]
      ring

/-- **Equivalence of Partial-Wronskian Nonconstancy and Non-Proportionality over `ℚ`.**
For EVERY `d : ℕ` (including `d = 0`) and EVERY `P, Q : MvPolynomial (Fin d) ℚ` with `Q ≠ 0`,
`MvRatNonconstant P Q` holds if and only if `P` is not a rational constant multiple of `Q`
(`∀ c : ℚ, P ≠ MvPolynomial.C c * Q`). -/
theorem mvRatNonconstant_iff_not_const_mul {d : ℕ} (P Q : MvPolynomial (Fin d) ℚ) (hQ : Q ≠ 0) :
    MvRatNonconstant P Q ↔ ∀ c : ℚ, P ≠ MvPolynomial.C c * Q := by
  constructor
  · rintro ⟨k, hk⟩ c rfl
    apply hk
    rw [Derivation.leibniz, MvPolynomial.pderiv_C]
    simp only [smul_eq_mul, mul_zero, add_zero]
    ring
  · intro hnot
    by_contra hconst
    unfold MvRatNonconstant at hconst
    push Not at hconst
    have hW (k : Fin d) : MvPolynomial.pderiv k P * Q = P * MvPolynomial.pderiv k Q :=
      sub_eq_zero.mp (hconst k)
    obtain ⟨P1, Q1, G, hrel, hPG, hQG⟩ :=
      UniqueFactorizationMonoid.exists_reduced_factors' P Q hQ
    have hG_ne : G ≠ 0 := left_ne_zero_of_mul (hQG ▸ hQ)
    have hQ1_ne : Q1 ≠ 0 := right_ne_zero_of_mul (hQG ▸ hQ)
    have hW1 (k : Fin d) : MvPolynomial.pderiv k P1 * Q1 = P1 * MvPolynomial.pderiv k Q1 := by
      have hk := hW k
      rw [← hPG, ← hQG, Derivation.leibniz, Derivation.leibniz] at hk
      simp only [smul_eq_mul] at hk
      have hfac : G ^ 2 * (MvPolynomial.pderiv k P1 * Q1 - P1 * MvPolynomial.pderiv k Q1) = 0 := by
        linear_combination hk
      rcases mul_eq_zero.mp hfac with hG2 | hdiff
      · exact (pow_ne_zero 2 hG_ne hG2).elim
      · exact sub_eq_zero.mp hdiff
    have hdQ1 (k : Fin d) : MvPolynomial.pderiv k Q1 = 0 := by
      have hdvd : Q1 ∣ P1 * MvPolynomial.pderiv k Q1 :=
        ⟨MvPolynomial.pderiv k P1, by rw [← hW1 k, mul_comm]⟩
      obtain ⟨R, hR⟩ := hrel.symm.dvd_of_dvd_mul_left hdvd
      by_cases hR0 : R = 0
      · rw [hR, hR0, mul_zero]
      · exfalso
        let e : Fin d ≃ Option {j : Fin d // j ≠ k} :=
          { toFun := fun j => if h : j = k then none else some ⟨j, h⟩
            invFun := fun o => match o with | none => k | some j => j.1
            left_inv := fun j => by by_cases h : j = k <;> simp [h]
            right_inv := fun o => by cases o with | none => simp | some j => simp [j.2] }
        let Φ : MvPolynomial (Fin d) ℚ ≃ₐ[ℚ]
            Polynomial (MvPolynomial {j : Fin d // j ≠ k} ℚ) :=
          (MvPolynomial.renameEquiv ℚ e).trans
            (MvPolynomial.optionEquivLeft ℚ {j : Fin d // j ≠ k})
        have hΦQ : Φ Q1 ≠ 0 := fun hz => hQ1_ne (Φ.injective (hz.trans (map_zero Φ).symm))
        have hΦR : Φ R ≠ 0 := fun hz => hR0 (Φ.injective (hz.trans (map_zero Φ).symm))
        have hΦeq : Polynomial.derivative (Φ Q1) = Φ Q1 * Φ R := by
          rw [← isolateVar_pderiv k Q1, hR, map_mul]
        have hder_ne : Polynomial.derivative (Φ Q1) ≠ 0 := by
          rw [hΦeq]; exact mul_ne_zero hΦQ hΦR
        have hdeg_pos : 0 < (Φ Q1).natDegree := by
          by_contra h0
          rw [Polynomial.eq_C_of_natDegree_eq_zero (Nat.eq_zero_of_not_pos h0),
            Polynomial.derivative_C] at hder_ne
          exact hder_ne rfl
        have hlt := Polynomial.natDegree_derivative_lt (ne_of_gt hdeg_pos)
        have hmul_deg := Polynomial.natDegree_mul hΦQ hΦR
        rw [hΦeq] at hlt
        omega
    have hdP1 (k : Fin d) : MvPolynomial.pderiv k P1 = 0 := by
      have hk := hW1 k
      rw [hdQ1 k, mul_zero] at hk
      exact (mul_eq_zero.mp hk).resolve_right hQ1_ne
    have hP1C := mvPoly_eq_C_of_forall_pderiv_zero hdP1
    have hQ1C := mvPoly_eq_C_of_forall_pderiv_zero hdQ1
    have hq0_ne : Q1.coeff 0 ≠ 0 := fun hz => hQ1_ne (by rw [hQ1C, hz, map_zero])
    let c : ℚ := P1.coeff 0 / Q1.coeff 0
    have hc_mul : c * Q1.coeff 0 = P1.coeff 0 := div_mul_cancel₀ _ hq0_ne
    apply hnot c
    rw [← hPG, ← hQG, hP1C, hQ1C]
    calc
      G * MvPolynomial.C (P1.coeff 0)
          = G * MvPolynomial.C (c * Q1.coeff 0) := by rw [hc_mul]
      _ = MvPolynomial.C c * (G * MvPolynomial.C (Q1.coeff 0)) := by
          rw [map_mul]; ring

/-! ### 3. 1D calculus of `SparsePoly` and `evalSparseRatR` along any variable `lbl` -/

private lemma hasDerivAt_vars_prod (lbl : ℕ) (vs : List ℕ) (env : ℕ → ℝ) :
    HasDerivAt (fun t : ℝ => (vs.map (Function.update env lbl t)).prod)
      (((derivVars lbl vs).map (fun ws => (ws.map env).prod)).sum) (env lbl) := by
  induction vs with
  | nil =>
    simpa [derivVars] using hasDerivAt_const (env lbl) (1 : ℝ)
  | cons v rest ih =>
    by_cases hv : v = lbl
    · subst hv
      have hhead : HasDerivAt (fun t : ℝ => Function.update env v t v) 1 (env v) := by
        have hself : (fun t : ℝ => Function.update env v t v) = fun t : ℝ => t := by
          funext t; exact Function.update_self v t env
        rw [hself]
        exact hasDerivAt_id' (env v)
      have hprod := hhead.mul ih
      have hfun : ((fun t : ℝ => Function.update env v t v) *
          fun t : ℝ => (rest.map (Function.update env v t)).prod) =
          (fun t : ℝ => ((v :: rest).map (Function.update env v t)).prod) := by
        funext t; simp
      rw [hfun] at hprod
      have hmap : env v * (((derivVars v rest).map (fun ws => (ws.map env).prod)).sum) =
          ((((derivVars v rest).map (v :: ·)).map (fun ws => (ws.map env).prod)).sum) := by
        induction (derivVars v rest) with
        | nil => simp
        | cons ws wss ihw =>
          simp only [List.map_cons, List.prod_cons, List.sum_cons, mul_add, ihw]
      have hval : 1 * (rest.map (Function.update env v (env v))).prod +
          Function.update env v (env v) v *
            (((derivVars v rest).map (fun ws => (ws.map env).prod)).sum) =
          (((derivVars v (v :: rest)).map (fun ws => (ws.map env).prod)).sum) := by
        simp [Function.update_eq_self, derivVars, hmap]
      rwa [hval] at hprod
    · have hhead : HasDerivAt (fun t : ℝ => Function.update env lbl t v) 0 (env lbl) := by
        have hconst : (fun t : ℝ => Function.update env lbl t v) = fun _ => env v := by
          funext t; exact Function.update_of_ne hv _ _
        rw [hconst]
        exact hasDerivAt_const (env lbl) (env v)
      have hprod := hhead.mul ih
      have hfun : ((fun t : ℝ => Function.update env lbl t v) *
          fun t : ℝ => (rest.map (Function.update env lbl t)).prod) =
          (fun t : ℝ => ((v :: rest).map (Function.update env lbl t)).prod) := by
        funext t; simp
      rw [hfun] at hprod
      have hmap : env v * (((derivVars lbl rest).map (fun ws => (ws.map env).prod)).sum) =
          ((((derivVars lbl rest).map (v :: ·)).map (fun ws => (ws.map env).prod)).sum) := by
        induction (derivVars lbl rest) with
        | nil => simp
        | cons ws wss ihw =>
          simp only [List.map_cons, List.prod_cons, List.sum_cons, mul_add, ihw]
      have hval : 0 * (rest.map (Function.update env lbl (env lbl))).prod +
          Function.update env lbl (env lbl) v *
            (((derivVars lbl rest).map (fun ws => (ws.map env).prod)).sum) =
          (((derivVars lbl (v :: rest)).map (fun ws => (ws.map env).prod)).sum) := by
        rw [Function.update_of_ne hv]
        simp [derivVars, hv, hmap]
      rwa [hval] at hprod

theorem hasDerivAt_evalSparseR (lbl : ℕ) (p : SparsePoly) (env : ℕ → ℝ) :
    HasDerivAt (fun t : ℝ => evalSparseR p (Function.update env lbl t))
      (evalSparseR (sparseDeriv lbl p) env) (env lbl) := by
  induction p with
  | nil =>
    simpa [evalSparseR, sparseDeriv] using hasDerivAt_const (env lbl) (0 : ℝ)
  | cons m rest ih =>
    have hm0 := (hasDerivAt_vars_prod lbl m.2 env).const_mul (m.1 : ℝ)
    have hm_val : (m.1 : ℝ) * (((derivVars lbl m.2).map (fun ws => (ws.map env).prod)).sum) =
        evalSparseR ((derivVars lbl m.2).map (fun vs => (m.1, vs))) env := by
      unfold evalSparseR evalMonomR
      induction (derivVars lbl m.2) with
      | nil => simp
      | cons ws wss ihw =>
        simp only [List.map_cons, List.sum_cons, mul_add] at ihw ⊢
        rw [ihw]
    rw [hm_val] at hm0
    have hsum := hm0.add ih
    have hfun : (fun t : ℝ => (m.1 : ℝ) * (m.2.map (Function.update env lbl t)).prod +
        evalSparseR rest (Function.update env lbl t)) =
        (fun t : ℝ => evalSparseR (m :: rest) (Function.update env lbl t)) := by
      funext t; simp [evalSparseR, evalMonomR]
    have hval : evalSparseR ((derivVars lbl m.2).map (fun vs => (m.1, vs))) env +
        evalSparseR (sparseDeriv lbl rest) env =
        evalSparseR (sparseDeriv lbl (m :: rest)) env := by
      simp [sparseDeriv, ← evalSparseR_sparseAdd, sparseAdd]
    exact hval ▸ hsum

theorem hasDerivAt_evalSparseRatR (lbl : ℕ) (p q : SparsePoly) (env : ℕ → ℝ)
    (hq : evalSparseR q env ≠ 0) :
    HasDerivAt (fun t : ℝ => evalSparseRatR p q (Function.update env lbl t))
      (evalSparseR (sparseWronskian lbl p q) env / evalSparseR q env ^ 2) (env lbl) := by
  have hupd : Function.update env lbl (env lbl) = env := Function.update_eq_self lbl env
  have hq' : evalSparseR q (Function.update env lbl (env lbl)) ≠ 0 := by rwa [hupd]
  have h := (hasDerivAt_evalSparseR lbl p env).div (hasDerivAt_evalSparseR lbl q env) hq'
  have hnum : evalSparseR (sparseDeriv lbl p) env * evalSparseR q env -
      evalSparseR p env * evalSparseR (sparseDeriv lbl q) env =
      evalSparseR (sparseWronskian lbl p q) env := by
    simp [sparseWronskian, evalSparseR_sparseSub, evalSparseR_sparseMul]
  rw [hupd, hnum] at h
  exact h

/-! ### 4. Arbitrary-variable interval arithmetic, `mvCertify`, persistence, and `k`-step MVT -/

def evalVarsBox (boxes : ℕ → Box) : List ℕ → Box
  | [] => (1, 1)
  | v :: vs => boxMul (boxes v) (evalVarsBox boxes vs)

def evalMonomBox (boxes : ℕ → Box) (m : Monom) : Box :=
  boxMul ((m.1 : ℚ), (m.1 : ℚ)) (evalVarsBox boxes m.2)

def evalSparseBox (p : SparsePoly) (boxes : ℕ → Box) : Box :=
  p.foldr (fun m acc => boxAdd (evalMonomBox boxes m) acc) (0, 0)

theorem evalSparseBox_congr (p : SparsePoly) {b1 b2 : ℕ → Box}
    (h : ∀ v ∈ sparseVars p, b1 v = b2 v) :
    evalSparseBox p b1 = evalSparseBox p b2 := by
  induction p with
  | nil => rfl
  | cons m rest ih =>
    have hv : evalVarsBox b1 m.2 = evalVarsBox b2 m.2 := by
      have hsub : ∀ (vs : List ℕ), (∀ v ∈ vs, b1 v = b2 v) →
          evalVarsBox b1 vs = evalVarsBox b2 vs := by
        intro vs hvs
        induction vs with
        | nil => rfl
        | cons u us ihu =>
          simp [evalVarsBox, hvs u List.mem_cons_self,
            ihu (fun v hv => hvs v (List.mem_cons_of_mem _ hv))]
      exact hsub m.2 (fun v hv => h v (by simp [sparseVars, hv]))
    simp only [evalSparseBox, List.foldr_cons, evalMonomBox, hv] at ih ⊢
    rw [ih (fun v hv => h v (by simp [sparseVars] at hv ⊢; exact Or.inr hv))]

private lemma evalVarsBox_mem {vs : List ℕ} {env : ℕ → ℝ} {boxes : ℕ → Box}
    (h : ∀ v ∈ vs, boxMem (env v) (boxes v)) :
    boxMem (vs.map env).prod (evalVarsBox boxes vs) := by
  induction vs with
  | nil => simp [evalVarsBox, boxMem]
  | cons v rest ih =>
    simp only [List.map_cons, List.prod_cons, evalVarsBox]
    exact boxMul_mem (h v List.mem_cons_self)
      (ih (fun u hu => h u (List.mem_cons_of_mem _ hu)))

theorem evalSparseBox_mem (p : SparsePoly) {env : ℕ → ℝ} {boxes : ℕ → Box}
    (h : ∀ v ∈ sparseVars p, boxMem (env v) (boxes v)) :
    boxMem (evalSparseR p env) (evalSparseBox p boxes) := by
  induction p with
  | nil => simp [evalSparseR, evalSparseBox, boxMem]
  | cons m rest ih =>
    simp only [evalSparseR, List.map_cons, List.sum_cons, evalSparseBox, List.foldr_cons,
      evalMonomR, evalMonomBox]
    have hc : boxMem (m.1 : ℝ) ((m.1 : ℚ), (m.1 : ℚ)) := by simp [boxMem]
    have hm : boxMem ((m.1 : ℝ) * (m.2.map env).prod)
        (boxMul ((m.1 : ℚ), (m.1 : ℚ)) (evalVarsBox boxes m.2)) :=
      boxMul_mem hc (evalVarsBox_mem (fun v hv => h v (by simp [sparseVars, hv])))
    exact boxAdd_mem hm (ih (fun v hv => h v (by simp [sparseVars] at hv ⊢; exact Or.inr hv)))

theorem evalSparseBox_valid (p : SparsePoly) {boxes : ℕ → Box}
    (h : ∀ v ∈ sparseVars p, (boxes v).1 ≤ (boxes v).2) :
    (evalSparseBox p boxes).1 ≤ (evalSparseBox p boxes).2 := by
  have hm := evalSparseBox_mem p (env := fun v => ((boxes v).1 : ℝ)) (boxes := boxes)
    (fun v hv => ⟨le_rfl, by exact_mod_cast h v hv⟩)
  exact_mod_cast hm.1.trans hm.2

private lemma evalVarsBox_valid {vs : List ℕ} {boxes : ℕ → Box}
    (h : ∀ v ∈ vs, (boxes v).1 ≤ (boxes v).2) :
    (evalVarsBox boxes vs).1 ≤ (evalVarsBox boxes vs).2 := by
  have hm := evalVarsBox_mem (vs := vs) (env := fun v => ((boxes v).1 : ℝ)) (boxes := boxes)
    (fun v hv => ⟨le_rfl, by exact_mod_cast h v hv⟩)
  exact_mod_cast hm.1.trans hm.2

private lemma evalVarsBox_mono {vs : List ℕ} {b' b : ℕ → Box}
    (hb' : ∀ v ∈ vs, (b' v).1 ≤ (b' v).2)
    (hsub : ∀ v ∈ vs, boxSub (b' v) (b v)) :
    boxSub (evalVarsBox b' vs) (evalVarsBox b vs) := by
  induction vs with
  | nil => exact ⟨le_rfl, le_rfl⟩
  | cons v rest ih =>
    exact boxMul_mono (hsub v List.mem_cons_self)
      (ih (fun u hu => hb' u (List.mem_cons_of_mem _ hu))
          (fun u hu => hsub u (List.mem_cons_of_mem _ hu)))
      (hb' v List.mem_cons_self)
      (evalVarsBox_valid (fun u hu => hb' u (List.mem_cons_of_mem _ hu)))

theorem evalSparseBox_mono (p : SparsePoly) {b' b : ℕ → Box}
    (hb' : ∀ v ∈ sparseVars p, (b' v).1 ≤ (b' v).2)
    (hsub : ∀ v ∈ sparseVars p, boxSub (b' v) (b v)) :
    boxSub (evalSparseBox p b') (evalSparseBox p b) := by
  induction p with
  | nil => exact ⟨le_rfl, le_rfl⟩
  | cons m rest ih =>
    have hmv : ∀ v ∈ m.2, (b' v).1 ≤ (b' v).2 := fun v hv => hb' v (by simp [sparseVars, hv])
    have hms : ∀ v ∈ m.2, boxSub (b' v) (b v) := fun v hv => hsub v (by simp [sparseVars, hv])
    have hm_mono : boxSub (evalMonomBox b' m) (evalMonomBox b m) :=
      boxMul_mono ⟨le_rfl, le_rfl⟩ (evalVarsBox_mono hmv hms) le_rfl (evalVarsBox_valid hmv)
    have hrv : ∀ v ∈ sparseVars rest, (b' v).1 ≤ (b' v).2 :=
      fun v hv => hb' v (by simp [sparseVars] at hv ⊢; exact Or.inr hv)
    have hrs : ∀ v ∈ sparseVars rest, boxSub (b' v) (b v) :=
      fun v hv => hsub v (by simp [sparseVars] at hv ⊢; exact Or.inr hv)
    exact boxAdd_mono hm_mono (ih hrv hrs)

private lemma boxMul_tendsto {A B : ℝ} {Ia Ib : ℕ → Box}
    (halo : Tendsto (fun n => ((Ia n).1 : ℝ)) atTop (𝓝 A))
    (hahi : Tendsto (fun n => ((Ia n).2 : ℝ)) atTop (𝓝 A))
    (hblo : Tendsto (fun n => ((Ib n).1 : ℝ)) atTop (𝓝 B))
    (hbhi : Tendsto (fun n => ((Ib n).2 : ℝ)) atTop (𝓝 B)) :
    Tendsto (fun n => ((boxMul (Ia n) (Ib n)).1 : ℝ)) atTop (𝓝 (A * B)) ∧
    Tendsto (fun n => ((boxMul (Ia n) (Ib n)).2 : ℝ)) atTop (𝓝 (A * B)) := by
  have p1 := halo.mul hblo
  have p2 := halo.mul hbhi
  have p3 := hahi.mul hblo
  have p4 := hahi.mul hbhi
  exact ⟨by simpa [boxMul, min_self] using (p1.min p2).min (p3.min p4),
         by simpa [boxMul, max_self] using (p1.max p2).max (p3.max p4)⟩

private lemma evalVarsBox_tendsto {vs : List ℕ} {env : ℕ → ℝ} {boxes : ℕ → ℕ → Box}
    (hlo : ∀ v ∈ vs, Tendsto (fun n => ((boxes n v).1 : ℝ)) atTop (𝓝 (env v)))
    (hhi : ∀ v ∈ vs, Tendsto (fun n => ((boxes n v).2 : ℝ)) atTop (𝓝 (env v))) :
    Tendsto (fun n => ((evalVarsBox (boxes n) vs).1 : ℝ)) atTop (𝓝 ((vs.map env).prod)) ∧
    Tendsto (fun n => ((evalVarsBox (boxes n) vs).2 : ℝ)) atTop (𝓝 ((vs.map env).prod)) := by
  induction vs with
  | nil => simp [evalVarsBox]
  | cons v rest ih =>
    obtain ⟨r1, r2⟩ := ih (fun u hu => hlo u (List.mem_cons_of_mem _ hu))
      (fun u hu => hhi u (List.mem_cons_of_mem _ hu))
    simpa [evalVarsBox] using boxMul_tendsto
      (hlo v List.mem_cons_self) (hhi v List.mem_cons_self) r1 r2

theorem evalSparseBox_tendsto (p : SparsePoly) {env : ℕ → ℝ} {boxes : ℕ → ℕ → Box}
    (hlo : ∀ v ∈ sparseVars p, Tendsto (fun n => ((boxes n v).1 : ℝ)) atTop (𝓝 (env v)))
    (hhi : ∀ v ∈ sparseVars p, Tendsto (fun n => ((boxes n v).2 : ℝ)) atTop (𝓝 (env v))) :
    Tendsto (fun n => ((evalSparseBox p (boxes n)).1 : ℝ)) atTop (𝓝 (evalSparseR p env)) ∧
    Tendsto (fun n => ((evalSparseBox p (boxes n)).2 : ℝ)) atTop (𝓝 (evalSparseR p env)) := by
  induction p with
  | nil => simp [evalSparseBox, evalSparseR]
  | cons m rest ih =>
    obtain ⟨v1, v2⟩ := evalVarsBox_tendsto (vs := m.2) (env := env) (boxes := boxes)
      (fun v hv => hlo v (by simp [sparseVars, hv]))
      (fun v hv => hhi v (by simp [sparseVars, hv]))
    obtain ⟨m1, m2⟩ := boxMul_tendsto (Ia := fun _ : ℕ => ((m.1 : ℚ), (m.1 : ℚ)))
      (tendsto_const_nhds (x := ((m.1 : ℚ) : ℝ)))
      (tendsto_const_nhds (x := ((m.1 : ℚ) : ℝ))) v1 v2
    obtain ⟨r1, r2⟩ := ih
      (fun v hv => hlo v (by simp [sparseVars] at hv ⊢; exact Or.inr hv))
      (fun v hv => hhi v (by simp [sparseVars] at hv ⊢; exact Or.inr hv))
    constructor
    · simpa [evalSparseBox, evalMonomBox, boxAdd, evalSparseR, evalMonomR] using m1.add r1
    · simpa [evalSparseBox, evalMonomBox, boxAdd, evalSparseR, evalMonomR] using m2.add r2

/-- Scan active variable labels to compute the best partial-derivative axis (`axis ∈ vars`),
maximum `boxDistZero`, and maximum `boxMaxAbs` across all partial Wronskians. -/
def scanWronskians (p q : SparsePoly) (boxes : ℕ → Box) :
    List ℕ → Option (ℕ × ℚ × ℚ)
  | [] => none
  | v :: vs =>
    let wBox := evalSparseBox (sparseWronskian v p q) boxes
    let dist0 := boxDistZero wBox
    let maxA := boxMaxAbs wBox
    match scanWronskians p q boxes vs with
    | none => some (v, dist0, maxA)
    | some (bestAxis, bestDist, bestMax) =>
      let axis' := if dist0 < bestDist then bestAxis else v
      let dist' := max dist0 bestDist
      let max' := max maxA bestMax
      some (axis', dist', max')

theorem scanWronskians_eq_none_iff (p q : SparsePoly) (boxes : ℕ → Box) (L : List ℕ) :
    scanWronskians p q boxes L = none ↔ L = [] := by
  cases L with
  | nil => simp [scanWronskians]
  | cons v vs =>
    unfold scanWronskians
    cases scanWronskians p q boxes vs <;> simp

theorem scanWronskians_spec (p q : SparsePoly) (boxes : ℕ → Box) :
    ∀ {L : List ℕ} {axis : ℕ} {maxD maxA : ℚ},
      scanWronskians p q boxes L = some (axis, maxD, maxA) →
      axis ∈ L ∧
      boxDistZero (evalSparseBox (sparseWronskian axis p q) boxes) = maxD ∧
      (∀ v ∈ L, boxDistZero (evalSparseBox (sparseWronskian v p q) boxes) ≤ maxD) ∧
      (∀ v ∈ L, boxMaxAbs (evalSparseBox (sparseWronskian v p q) boxes) ≤ maxA) ∧
      (∃ vM ∈ L, boxMaxAbs (evalSparseBox (sparseWronskian vM p q) boxes) = maxA) := by
  intro L
  induction L with
  | nil => intro _ _ _ h; simp [scanWronskians] at h
  | cons v vs ih =>
    intro axis maxD maxA h
    unfold scanWronskians at h
    dsimp only at h
    cases hs : scanWronskians p q boxes vs with
    | none =>
      rw [hs] at h
      cases h
      refine ⟨List.mem_cons_self, rfl, ?_, ?_, ⟨v, List.mem_cons_self, rfl⟩⟩
      · have hnil := (scanWronskians_eq_none_iff p q boxes vs).mp hs
        subst hnil; simp
      · have hnil := (scanWronskians_eq_none_iff p q boxes vs).mp hs
        subst hnil; simp
    | some trip =>
      rw [hs] at h
      rcases trip with ⟨bAx, bD, bM⟩
      dsimp only at h
      cases h
      obtain ⟨hmem_b, heq_b, hleD, hleM, ⟨vM, hvM, heqM⟩⟩ := ih hs
      refine ⟨?_, ?_, ?_, ?_, ?_⟩
      · split_ifs
        · exact List.mem_cons_of_mem _ hmem_b
        · exact List.mem_cons_self
      · split_ifs with hlt
        · rw [heq_b, max_eq_right hlt.le]
        · rw [max_eq_left (not_lt.mp hlt)]
      · intro u hu
        rcases List.mem_cons.mp hu with rfl | hus
        · exact le_max_left _ _
        · exact (hleD u hus).trans (le_max_right _ _)
      · intro u hu
        rcases List.mem_cons.mp hu with rfl | hus
        · exact le_max_left _ _
        · exact (hleM u hus).trans (le_max_right _ _)
      · by_cases hcmp : boxMaxAbs (evalSparseBox (sparseWronskian v p q) boxes) ≤ bM
        · exact ⟨vM, List.mem_cons_of_mem _ hvM, by rw [max_eq_right hcmp, heqM]⟩
        · exact ⟨v, List.mem_cons_self, by rw [max_eq_left (le_of_not_ge hcmp)]⟩

/-- **Arbitrary-Arity Rational Partial-Derivative Certification (`LS-82` §4).**
Declines (`none`) if `activeVars p q = []` (constant expression) or `0 ∈ evalSparseBox q boxes`
(potential pole). Otherwise sets `c = max_{v ∈ activeVars} dist(0, J_v) / D^2`,
`C = max_{v ∈ activeVars} maxAbs(J_v) / d^2`, selects the first maximizing `axis ∈ activeVars p q`,
and requires `0 < c ∧ C ≤ 2 * c` (permitting non-selected partials to vanish). -/
def mvCertify (p q : SparsePoly) (boxes : ℕ → Box) : Option (ℕ × ℚ × ℚ) :=
  let vars := activeVars p q
  match signedBounds (evalSparseBox q boxes), scanWronskians p q boxes vars with
  | some (d, D), some (axis, maxDist, maxA) =>
    let c := maxDist / D ^ 2
    let C := maxA / d ^ 2
    if 0 < c ∧ C ≤ 2 * c then some (axis, c, C) else none
  | _, _ => none

theorem mvCertify_congr (p q : SparsePoly) {b1 b2 : ℕ → Box}
    (h : ∀ v ∈ activeVars p q, b1 v = b2 v) :
    mvCertify p q b1 = mvCertify p q b2 := by
  have hq : evalSparseBox q b1 = evalSparseBox q b2 :=
    evalSparseBox_congr q (fun v hv => h v (mem_activeVars.mpr (Or.inr hv)))
  have hscan : ∀ L : List ℕ,
      scanWronskians p q b1 L = scanWronskians p q b2 L := by
    intro L
    induction L with
    | nil => rfl
    | cons v vs ih =>
      have hw : evalSparseBox (sparseWronskian v p q) b1 =
          evalSparseBox (sparseWronskian v p q) b2 :=
        evalSparseBox_congr _ (fun u hu => h u (mem_sparseVars_sparseWronskian hu))
      simp only [scanWronskians, hw, ih]
  unfold mvCertify
  dsimp only
  rw [hq, hscan (activeVars p q)]

private lemma signedBounds_spec_mv {b : Box} {d D : ℚ} (h : signedBounds b = some (d, D))
    (hb : b.1 ≤ b.2) :
    0 < d ∧ d ≤ D ∧
    ((0 < b.1 ∧ d = b.1 ∧ D = b.2) ∨ (b.2 < 0 ∧ d = -b.2 ∧ D = -b.1)) := by
  unfold signedBounds at h
  split_ifs at h with h1 h2
  · cases h; exact ⟨h1, hb, Or.inl ⟨h1, rfl, rfl⟩⟩
  · cases h; exact ⟨by linarith, by linarith, Or.inr ⟨h2, rfl, rfl⟩⟩

private lemma signedBounds_mono_mv {b' b : Box} {d D : ℚ} (hb' : b'.1 ≤ b'.2) (hsub : boxSub b' b)
    (hs : signedBounds b = some (d, D)) :
    ∃ d' D', signedBounds b' = some (d', D') ∧ d ≤ d' ∧ D' ≤ D := by
  have hb : b.1 ≤ b.2 := hsub.1.trans (hb'.trans hsub.2)
  obtain ⟨_, _, hcase⟩ := signedBounds_spec_mv hs hb
  rcases hcase with ⟨hpos, rfl, rfl⟩ | ⟨hneg, rfl, rfl⟩
  · have hpos' : 0 < b'.1 := lt_of_lt_of_le hpos hsub.1
    exact ⟨b'.1, b'.2, by simp [signedBounds, hpos'], hsub.1, hsub.2⟩
  · have hneg' : b'.2 < 0 := lt_of_le_of_lt hsub.2 hneg
    have hnot : ¬ (0 < b'.1) := by linarith
    exact ⟨-b'.2, -b'.1, by simp [signedBounds, hnot, hneg'], by linarith [hsub.2],
      by linarith [hsub.1]⟩

/-- **Nested Future Stability of Arbitrary-Arity Certification.**
Once `mvCertify p q boxes` succeeds with `(axis, c, C)`, it automatically succeeds on
EVERY nested subbox `boxes'` (`boxSub (boxes' v) (boxes v)` on `activeVars p q`) with
improved bounds `c ≤ c'` and `C' ≤ C`, requiring zero mutable cross-shell certificate cache. -/
theorem mvCertify_mono (p q : SparsePoly) {b' b : ℕ → Box}
    {axis : ℕ} {c C : ℚ}
    (hb' : ∀ v ∈ activeVars p q, (b' v).1 ≤ (b' v).2)
    (hsub : ∀ v ∈ activeVars p q, boxSub (b' v) (b v))
    (hc : mvCertify p q b = some (axis, c, C)) :
    ∃ axis' c' C', mvCertify p q b' = some (axis', c', C') ∧ c ≤ c' ∧ C' ≤ C := by
  have hb : ∀ v ∈ activeVars p q, (b v).1 ≤ (b v).2 :=
    fun v hv => (hsub v hv).1.trans ((hb' v hv).trans (hsub v hv).2)
  unfold mvCertify at hc ⊢
  dsimp only at hc ⊢
  cases hq : signedBounds (evalSparseBox q b) with
  | none => rw [hq] at hc; cases hc
  | some qB =>
    rw [hq] at hc
    cases hsc : scanWronskians p q b (activeVars p q) with
    | none => rw [hsc] at hc; cases hc
    | some trip =>
      rw [hsc] at hc
      rcases qB with ⟨d, D⟩
      rcases trip with ⟨ax0, maxD, maxA⟩
      dsimp only at hc
      by_cases hcond : 0 < maxD / D ^ 2 ∧ maxA / d ^ 2 ≤ 2 * (maxD / D ^ 2)
      swap
      · rw [ite_eq_right hcond] at hc; cases hc
      rw [ite_eq_left hcond] at hc
      cases hc
      have hq'_val : (evalSparseBox q b').1 ≤ (evalSparseBox q b').2 :=
        evalSparseBox_valid q (fun v hv => hb' v (mem_activeVars.mpr (Or.inr hv)))
      have hq_val : (evalSparseBox q b).1 ≤ (evalSparseBox q b).2 :=
        evalSparseBox_valid q (fun v hv => hb v (mem_activeVars.mpr (Or.inr hv)))
      have hq_mono : boxSub (evalSparseBox q b') (evalSparseBox q b) :=
        evalSparseBox_mono q (fun v hv => hb' v (mem_activeVars.mpr (Or.inr hv)))
          (fun v hv => hsub v (mem_activeVars.mpr (Or.inr hv)))
      obtain ⟨d', D', hq', hd, hD⟩ := signedBounds_mono_mv hq'_val hq_mono hq
      obtain ⟨hd0, hdD, _⟩ := signedBounds_spec_mv hq hq_val
      obtain ⟨hd'0, hd'D', _⟩ := signedBounds_spec_mv hq' hq'_val
      have hD'pos : 0 < D' := lt_of_lt_of_le hd'0 hd'D'
      have hDsq : D' ^ 2 ≤ D ^ 2 := sq_le_sq.mpr (by
        rw [abs_of_pos hD'pos, abs_of_pos (lt_of_lt_of_le hd0 hdD)]; exact hD)
      have hdsq : d ^ 2 ≤ d' ^ 2 := sq_le_sq.mpr (by
        rw [abs_of_pos hd0, abs_of_pos hd'0]; exact hd)
      have hne_nil : activeVars p q ≠ [] := by
        intro hnil
        rw [hnil] at hsc
        simp [scanWronskians] at hsc
      cases hsc' : scanWronskians p q b' (activeVars p q) with
      | none =>
        exact (hne_nil ((scanWronskians_eq_none_iff p q b' _).mp hsc')).elim
      | some trip' =>
        rcases trip' with ⟨ax', maxD', maxA'⟩
        obtain ⟨hax0_mem, hax0_eq, _, hleA, _⟩ := scanWronskians_spec p q b hsc
        obtain ⟨_, _, hleD', _, ⟨vM', hvM', hvM'_eq⟩⟩ := scanWronskians_spec p q b' hsc'
        have hw_sub (v : ℕ) : boxSub (evalSparseBox (sparseWronskian v p q) b')
            (evalSparseBox (sparseWronskian v p q) b) :=
          evalSparseBox_mono _
            (fun u hu => hb' u (mem_sparseVars_sparseWronskian hu))
            (fun u hu => hsub u (mem_sparseVars_sparseWronskian hu))
        have hw'_val (v : ℕ) :
            (evalSparseBox (sparseWronskian v p q) b').1 ≤
            (evalSparseBox (sparseWronskian v p q) b').2 :=
          evalSparseBox_valid _ (fun u hu => hb' u (mem_sparseVars_sparseWronskian hu))
        have hmaxD_le : maxD ≤ maxD' := by
          rw [← hax0_eq]
          exact (boxDistZero_mono (hw_sub axis)).trans (hleD' axis hax0_mem)
        have hmaxA'_le : maxA' ≤ maxA := by
          rw [← hvM'_eq]
          exact (boxMaxAbs_mono (hw'_val vM') (hw_sub vM')).trans (hleA vM' hvM')
        have hmaxD'_nn : 0 ≤ maxD' :=
          (boxDistZero_nonneg (evalSparseBox (sparseWronskian axis p q) b)).trans
            (by rw [hax0_eq]; exact hmaxD_le)
        have hmaxA_nn : 0 ≤ maxA :=
          (boxMaxAbs_nonneg (evalSparseBox (sparseWronskian vM' p q) b')).trans
            (by rw [hvM'_eq]; exact hmaxA'_le)
        have hc_le : maxD / D ^ 2 ≤ maxD' / D' ^ 2 :=
          div_le_div₀ hmaxD'_nn hmaxD_le (sq_pos_of_pos hD'pos) hDsq
        have hC_le : maxA' / d' ^ 2 ≤ maxA / d ^ 2 :=
          div_le_div₀ hmaxA_nn hmaxA'_le (sq_pos_of_pos hd0) hdsq
        rw [hq']
        dsimp only
        have hcond' : 0 < maxD' / D' ^ 2 ∧ maxA' / d' ^ 2 ≤ 2 * (maxD' / D' ^ 2) :=
          ⟨lt_of_lt_of_le hcond.1 hc_le, by linarith [hcond.2]⟩
        rw [ite_eq_left hcond']
        exact ⟨ax', maxD' / D' ^ 2, maxA' / d' ^ 2, rfl, hc_le, hC_le⟩

/-- **Calculus / `k`-Step Axis-Aligned Mean Value Theorem Specification of `mvCertify`.**
On a certified box `boxes`:
1. `axis ∈ activeVars p q` and `0 < c ≤ C ≤ 2 * c`;
2. `evalSparseR q env ≠ 0` everywhere on the box;
3. Dimension-free `ℓ_1` Lipschitz bound across ALL active coordinates:
   `|R(env2) - R(env1)| ≤ C * ∑_{v ∈ (activeVars p q).toFinset} |env2 v - env1 v|`;
4. Strict lower separation along `axis`:
   `c * |x2 - x1| ≤ |R(update env axis x2) - R(update env axis x1)|`. -/
theorem mvCertify_spec (p q : SparsePoly) {boxes : ℕ → Box} {axis : ℕ} {c C : ℚ}
    (hb : ∀ v ∈ activeVars p q, (boxes v).1 ≤ (boxes v).2)
    (hc : mvCertify p q boxes = some (axis, c, C)) :
    axis ∈ activeVars p q ∧
    0 < c ∧ c ≤ C ∧ C ≤ 2 * c ∧
    (∀ env : ℕ → ℝ, (∀ v ∈ activeVars p q, boxMem (env v) (boxes v)) →
      evalSparseR q env ≠ 0) ∧
    (∀ env1 env2 : ℕ → ℝ,
      (∀ v ∈ activeVars p q, boxMem (env1 v) (boxes v)) →
      (∀ v ∈ activeVars p q, boxMem (env2 v) (boxes v)) →
      |evalSparseRatR p q env2 - evalSparseRatR p q env1| ≤
        (C : ℝ) * ∑ v ∈ (activeVars p q).toFinset, |env2 v - env1 v|) ∧
    (∀ (env : ℕ → ℝ) (x1 x2 : ℝ),
      (∀ v ∈ activeVars p q, boxMem (env v) (boxes v)) →
      boxMem x1 (boxes axis) → boxMem x2 (boxes axis) →
      (c : ℝ) * |x2 - x1| ≤
        |evalSparseRatR p q (Function.update env axis x2) -
         evalSparseRatR p q (Function.update env axis x1)|) := by
  let vars := activeVars p q
  unfold mvCertify at hc
  dsimp only at hc
  cases hq : signedBounds (evalSparseBox q boxes) with
  | none => rw [hq] at hc; cases hc
  | some qB =>
    rw [hq] at hc
    cases hsc : scanWronskians p q boxes vars with
    | none => rw [hsc] at hc; cases hc
    | some trip =>
      rw [hsc] at hc
      rcases qB with ⟨d, D⟩
      rcases trip with ⟨ax0, maxD, maxA⟩
      dsimp only at hc
      by_cases hcond : 0 < maxD / D ^ 2 ∧ maxA / d ^ 2 ≤ 2 * (maxD / D ^ 2)
      swap
      · rw [ite_eq_right hcond] at hc; cases hc
      rw [ite_eq_left hcond] at hc
      cases hc
      obtain ⟨hax_mem, hax_eq, _, hleA, _⟩ := scanWronskians_spec p q boxes hsc
      have hq_val : (evalSparseBox q boxes).1 ≤ (evalSparseBox q boxes).2 :=
        evalSparseBox_valid q (fun v hv => hb v (mem_activeVars.mpr (Or.inr hv)))
      obtain ⟨hd0, hdD, hqcase⟩ := signedBounds_spec_mv hq hq_val
      have hDpos : 0 < D := lt_of_lt_of_le hd0 hdD
      have hd0R : (0 : ℝ) < (d : ℝ) := by exact_mod_cast hd0
      have hD0R : (0 : ℝ) < (D : ℝ) := by exact_mod_cast hDpos
      have hc_le_C : maxD / D ^ 2 ≤ maxA / d ^ 2 := by
        have hw_val : (evalSparseBox (sparseWronskian axis p q) boxes).1 ≤
            (evalSparseBox (sparseWronskian axis p q) boxes).2 :=
          evalSparseBox_valid _ (fun u hu => hb u (mem_sparseVars_sparseWronskian hu))
        have hDA : maxD ≤ maxA := by
          rw [← hax_eq]
          exact (boxDistZero_le_boxMaxAbs hw_val).trans (hleA axis hax_mem)
        have hmaxA_nn : 0 ≤ maxA :=
          (boxMaxAbs_nonneg (evalSparseBox (sparseWronskian axis p q) boxes)).trans (hleA axis hax_mem)
        have hdsq : d ^ 2 ≤ D ^ 2 := sq_le_sq.mpr (by
          rw [abs_of_pos hd0, abs_of_pos hDpos]; exact hdD)
        exact div_le_div₀ hmaxA_nn hDA (sq_pos_of_pos hd0) hdsq
      have hq_bounds (env : ℕ → ℝ) (henv : ∀ v ∈ vars, boxMem (env v) (boxes v)) :
          (d : ℝ) ≤ |evalSparseR q env| ∧ |evalSparseR q env| ≤ (D : ℝ) := by
        have hm := evalSparseBox_mem q (fun v hv => henv v (mem_activeVars.mpr (Or.inr hv)))
        rcases hqcase with ⟨hpos, rfl, rfl⟩ | ⟨hneg, rfl, rfl⟩
        · have hxpos : 0 < evalSparseR q env := lt_of_lt_of_le (by exact_mod_cast hpos) hm.1
          rw [abs_of_pos hxpos]; exact hm
        · have hxneg : evalSparseR q env < 0 := lt_of_le_of_lt hm.2 (by exact_mod_cast hneg)
          rw [abs_of_neg hxneg]; push_cast
          exact ⟨by linarith [hm.2], by linarith [hm.1]⟩
      have hq_ne (env : ℕ → ℝ) (henv : ∀ v ∈ vars, boxMem (env v) (boxes v)) :
          evalSparseR q env ≠ 0 := by
        intro hz
        have h1 := (hq_bounds env henv).1
        rw [hz, abs_zero] at h1
        linarith
      have hq_sq (env : ℕ → ℝ) (henv : ∀ v ∈ vars, boxMem (env v) (boxes v)) :
          (d : ℝ) ^ 2 ≤ evalSparseR q env ^ 2 ∧ evalSparseR q env ^ 2 ≤ (D : ℝ) ^ 2 := by
        obtain ⟨hb1, hb2⟩ := hq_bounds env henv
        rw [← sq_abs (evalSparseR q env)]
        exact ⟨sq_le_sq.mpr (by rw [abs_of_pos hd0R, abs_abs]; exact hb1),
               sq_le_sq.mpr (by rw [abs_abs, abs_of_pos hD0R]; exact hb2)⟩
      -- 1D MVT along any single variable `v ∈ vars`
      have hupd_mem (env : ℕ → ℝ) (henv : ∀ u ∈ vars, boxMem (env u) (boxes u))
          (v : ℕ) {t : ℝ} (ht : boxMem t (boxes v)) :
          ∀ u ∈ vars, boxMem (Function.update env v t u) (boxes u) := by
        intro u hu
        by_cases huv : u = v
        · subst huv; simpa using ht
        · simpa [Function.update_of_ne huv] using henv u hu
      have one_axis_bounds (v : ℕ) (hv : v ∈ vars)
          (env : ℕ → ℝ) (henv : ∀ u ∈ vars, boxMem (env u) (boxes u))
          (x1 x2 : ℝ) (hx1 : boxMem x1 (boxes v)) (hx2 : boxMem x2 (boxes v)) :
          ((boxDistZero (evalSparseBox (sparseWronskian v p q) boxes) / D ^ 2 : ℚ) : ℝ) *
              |x2 - x1| ≤
            |evalSparseRatR p q (Function.update env v x2) -
             evalSparseRatR p q (Function.update env v x1)| ∧
          |evalSparseRatR p q (Function.update env v x2) -
           evalSparseRatR p q (Function.update env v x1)| ≤
            ((maxA / d ^ 2 : ℚ) : ℝ) * |x2 - x1| := by
        have ord (u1 u2 : ℝ) (hu1 : boxMem u1 (boxes v)) (hu2 : boxMem u2 (boxes v))
            (huv : u1 < u2) :
            ((boxDistZero (evalSparseBox (sparseWronskian v p q) boxes) / D ^ 2 : ℚ) : ℝ) *
                (u2 - u1) ≤
              |evalSparseRatR p q (Function.update env v u2) -
               evalSparseRatR p q (Function.update env v u1)| ∧
            |evalSparseRatR p q (Function.update env v u2) -
             evalSparseRatR p q (Function.update env v u1)| ≤
              ((maxA / d ^ 2 : ℚ) : ℝ) * (u2 - u1) := by
          have hsub : Set.Icc u1 u2 ⊆ Set.Icc ((boxes v).1 : ℝ) ((boxes v).2 : ℝ) :=
            fun t ht => ⟨hu1.1.trans ht.1, ht.2.trans hu2.2⟩
          let g : ℝ → ℝ := fun t => evalSparseRatR p q (Function.update env v t)
          let g' : ℝ → ℝ := fun t =>
            evalSparseR (sparseWronskian v p q) (Function.update env v t) /
            evalSparseR q (Function.update env v t) ^ 2
          have hderiv_at (t : ℝ) (ht : boxMem t (boxes v)) : HasDerivAt g (g' t) t := by
            have hbase := hasDerivAt_evalSparseRatR v p q (Function.update env v t)
              (hq_ne _ (hupd_mem env henv v ht))
            have hfun : (fun s : ℝ => evalSparseRatR p q
                (Function.update (Function.update env v t) v s)) = g := by
              funext s; simp [g]
            have hpt : Function.update env v t v = t := Function.update_self v t env
            rw [hfun, hpt] at hbase
            exact hbase
          have hcont : ContinuousOn g (Set.Icc u1 u2) := fun t ht =>
            (hderiv_at t (hsub ht)).continuousAt.continuousWithinAt
          have hderiv : ∀ t ∈ Set.Ioo u1 u2, HasDerivAt g (g' t) t :=
            fun t ht => hderiv_at t (hsub ⟨ht.1.le, ht.2.le⟩)
          obtain ⟨ξ, hξ, hslope⟩ := exists_hasDerivAt_eq_slope g g' huv hcont hderiv
          have hξ_mem : boxMem ξ (boxes v) := hsub ⟨hξ.1.le, hξ.2.le⟩
          have hξ_env := hupd_mem env henv v hξ_mem
          have hwξ := evalSparseBox_mem (sparseWronskian v p q)
            (fun u hu => hξ_env u (mem_sparseVars_sparseWronskian hu))
          have hqξ := hq_sq (Function.update env v ξ) hξ_env
          have hqξ_pos : 0 < evalSparseR q (Function.update env v ξ) ^ 2 :=
            lt_of_lt_of_le (sq_pos_of_pos hd0R) hqξ.1
          have habs_slope :
              |evalSparseR (sparseWronskian v p q) (Function.update env v ξ)| /
                evalSparseR q (Function.update env v ξ) ^ 2 =
              |g u2 - g u1| / (u2 - u1) := by
            have := congrArg abs hslope
            simpa only [g', abs_div, abs_of_pos hqξ_pos, abs_of_pos (sub_pos.mpr huv)] using this
          have hlow : ((boxDistZero (evalSparseBox (sparseWronskian v p q) boxes) / D ^ 2 : ℚ) : ℝ) ≤
              |evalSparseR (sparseWronskian v p q) (Function.update env v ξ)| /
                evalSparseR q (Function.update env v ξ) ^ 2 := by
            push_cast
            exact div_le_div₀ (abs_nonneg _) (boxDistZero_le_abs hwξ) hqξ_pos hqξ.2
          have hhigh : |evalSparseR (sparseWronskian v p q) (Function.update env v ξ)| /
                evalSparseR q (Function.update env v ξ) ^ 2 ≤ ((maxA / d ^ 2 : ℚ) : ℝ) := by
            have hA_le : (boxMaxAbs (evalSparseBox (sparseWronskian v p q) boxes) : ℝ) ≤ (maxA : ℝ) :=
              by exact_mod_cast hleA v hv
            have hmaxA_nn : (0 : ℝ) ≤ (maxA : ℝ) :=
              (abs_nonneg _).trans ((abs_le_boxMaxAbs hwξ).trans hA_le)
            push_cast
            exact div_le_div₀ hmaxA_nn ((abs_le_boxMaxAbs hwξ).trans hA_le)
              (sq_pos_of_pos hd0R) hqξ.1
          rw [habs_slope, le_div_iff₀ (sub_pos.mpr huv)] at hlow
          rw [habs_slope, div_le_iff₀ (sub_pos.mpr huv)] at hhigh
          exact ⟨hlow, hhigh⟩
        rcases lt_trichotomy x1 x2 with hlt | rfl | hgt
        · simpa [abs_of_pos (sub_pos.mpr hlt)] using ord x1 x2 hx1 hx2 hlt
        · simp
        · obtain ⟨hL, hU⟩ := ord x2 x1 hx2 hx1 hgt
          rw [abs_sub_comm (evalSparseRatR p q (Function.update env v x1))] at hL hU
          have habs : |x2 - x1| = x1 - x2 := by
            rw [abs_sub_comm, abs_of_pos (sub_pos.mpr hgt)]
          rw [habs]; exact ⟨hL, hU⟩
      -- Multi-step `ℓ_1` Lipschitz induction over any deduplicated `L ⊆ vars`
      have multi_step : ∀ (L : List ℕ), L.Nodup → (∀ v ∈ L, v ∈ vars) →
          ∀ (e1 e2 : ℕ → ℝ),
            (∀ v ∈ vars, boxMem (e1 v) (boxes v)) →
            (∀ v ∈ vars, boxMem (e2 v) (boxes v)) →
            (∀ v ∈ vars, v ∉ L → e1 v = e2 v) →
            |evalSparseRatR p q e2 - evalSparseRatR p q e1| ≤
              ((maxA / d ^ 2 : ℚ) : ℝ) * (L.map (fun v => |e2 v - e1 v|)).sum := by
        intro L
        induction L with
        | nil =>
          intro _ _ e1 e2 _ _ hagree
          have heq := evalSparseRatR_congr p q (fun v hv => hagree v hv (by simp))
          rw [heq]; simp
        | cons v0 rest ih =>
          intro hnd hsubL e1 e2 he1 he2 hagree
          obtain ⟨hv0_not, hnd_rest⟩ := List.nodup_cons.mp hnd
          have hv0_vars : v0 ∈ vars := hsubL v0 List.mem_cons_self
          let mid : ℕ → ℝ := Function.update e1 v0 (e2 v0)
          have hmid_mem : ∀ v ∈ vars, boxMem (mid v) (boxes v) :=
            hupd_mem e1 he1 v0 (he2 v0 hv0_vars)
          have h1 : |evalSparseRatR p q mid - evalSparseRatR p q e1| ≤
              ((maxA / d ^ 2 : ℚ) : ℝ) * |e2 v0 - e1 v0| := by
            have he1_upd : e1 = Function.update e1 v0 (e1 v0) := (Function.update_eq_self _ _).symm
            have hb1 := (one_axis_bounds v0 hv0_vars e1 he1 (e1 v0) (e2 v0)
              (he1 v0 hv0_vars) (he2 v0 hv0_vars)).2
            simpa only [Function.update_eq_self] using hb1
          have hagree_rest : ∀ v ∈ vars, v ∉ rest → mid v = e2 v := by
            intro v hv hnot
            by_cases hv0 : v = v0
            · subst hv0; simp [mid]
            · simp only [mid, Function.update_of_ne hv0]
              exact hagree v hv (fun hmem => (List.mem_cons.mp hmem).elim hv0 hnot)
          have h2 := ih hnd_rest (fun u hu => hsubL u (List.mem_cons_of_mem _ hu))
            mid e2 hmid_mem he2 hagree_rest
          have hmap_eq : rest.map (fun v => |e2 v - mid v|) =
              rest.map (fun v => |e2 v - e1 v|) := by
            refine List.map_congr_left fun v hv => ?_
            have hne : v ≠ v0 := fun e => hv0_not (e ▸ hv)
            simp [mid, Function.update_of_ne hne]
          rw [hmap_eq] at h2
          have hsplit : evalSparseRatR p q e2 - evalSparseRatR p q e1 =
              (evalSparseRatR p q e2 - evalSparseRatR p q mid) +
              (evalSparseRatR p q mid - evalSparseRatR p q e1) := by ring
          rw [hsplit]
          refine (abs_add_le _ _).trans ?_
          simp only [List.map_cons, List.sum_cons, mul_add]
          linarith
      refine ⟨hax_mem, hcond.1, hc_le_C, hcond.2, hq_ne, ?_, ?_⟩
      · intro e1 e2 he1 he2
        have hnd := nodup_activeVars p q
        have hm := multi_step vars hnd (fun _ h => h) e1 e2 he1 he2
          (fun _ hv hnot => (hnot hv).elim)
        have hsum_eq : (vars.map (fun v => |e2 v - e1 v|)).sum =
            ∑ v ∈ vars.toFinset, |e2 v - e1 v| := by
          rw [← List.sum_toFinset _ hnd]
        rwa [hsum_eq] at hm
      · intro env x1 x2 henv hx1 hx2
        have hb_ax := (one_axis_bounds axis hax_mem env henv x1 x2 hx1 hx2).1
        rwa [hax_eq] at hb_ax

/-! ### 5. Dynamic-spare candidate permutations `mvCand0`/`mvCand1` and `mv_guard_step_margin` -/

/-- Candidate branch 0 (`2 ≤ w`): maps `axis` to slot offset `0` (`m`) and `spare` to
slot offset `1` (`m + 2`). -/
def mvCand0 {w : ℕ} (hw : 2 ≤ w) (axis spare : Fin w) : Equiv.Perm (Fin w) :=
  let τ1 : Equiv.Perm (Fin w) := Equiv.swap axis ⟨0, by omega⟩
  Equiv.swap (τ1 spare) ⟨1, by omega⟩ * τ1

/-- Candidate branch 1 (`2 ≤ w`): swaps slot offsets `0` and `1` of `mvCand0`, placing
`spare` at slot offset `0` (`m`), `axis` at slot offset `1` (`m + 2`), and keeping EVERY
other label `lbl ∉ {axis, spare}` at the exact same slot offset `≥ 2` as `mvCand0`. -/
def mvCand1 {w : ℕ} (hw : 2 ≤ w) (axis spare : Fin w) : Equiv.Perm (Fin w) :=
  Equiv.swap ⟨0, by omega⟩ ⟨1, by omega⟩ * mvCand0 hw axis spare

theorem mvCand0_apply_slots {w : ℕ} (hw : 2 ≤ w) {axis spare : Fin w} (hne : axis ≠ spare) :
    mvCand0 hw axis spare axis = ⟨0, by omega⟩ ∧
    mvCand0 hw axis spare spare = ⟨1, by omega⟩ := by
  let τ1 : Equiv.Perm (Fin w) := Equiv.swap axis ⟨0, by omega⟩
  have hτ0 : τ1 axis = ⟨0, by omega⟩ := Equiv.swap_apply_left _ _
  have hne1 : (⟨0, by omega⟩ : Fin w) ≠ τ1 spare := by
    rw [← hτ0]; exact fun e => hne (τ1.injective e)
  have hne01 : (⟨0, by omega⟩ : Fin w) ≠ ⟨1, by omega⟩ := fun e => by cases e
  refine ⟨?_, ?_⟩
  · change Equiv.swap (τ1 spare) ⟨1, by omega⟩ (τ1 axis) = ⟨0, by omega⟩
    rw [hτ0, Equiv.swap_apply_of_ne_of_ne hne1 hne01]
  · change Equiv.swap (τ1 spare) ⟨1, by omega⟩ (τ1 spare) = ⟨1, by omega⟩
    exact Equiv.swap_apply_left _ _

theorem mvCand1_apply_slots {w : ℕ} (hw : 2 ≤ w) {axis spare : Fin w} (hne : axis ≠ spare) :
    mvCand1 hw axis spare axis = ⟨1, by omega⟩ ∧
    mvCand1 hw axis spare spare = ⟨0, by omega⟩ ∧
    (∀ lbl : Fin w, lbl ≠ axis → lbl ≠ spare →
      mvCand1 hw axis spare lbl = mvCand0 hw axis spare lbl) := by
  obtain ⟨h0_ax, h0_sp⟩ := mvCand0_apply_slots hw hne
  refine ⟨?_, ?_, ?_⟩
  · change Equiv.swap ⟨0, by omega⟩ ⟨1, by omega⟩ (mvCand0 hw axis spare axis) = ⟨1, by omega⟩
    rw [h0_ax, Equiv.swap_apply_left]
  · change Equiv.swap ⟨0, by omega⟩ ⟨1, by omega⟩ (mvCand0 hw axis spare spare) = ⟨0, by omega⟩
    rw [h0_sp, Equiv.swap_apply_right]
  · intro lbl hl_ax hl_sp
    have hne0 : mvCand0 hw axis spare lbl ≠ ⟨0, by omega⟩ := by
      rw [← h0_ax]; exact fun e => hl_ax ((mvCand0 hw axis spare).injective e)
    have hne1 : mvCand0 hw axis spare lbl ≠ ⟨1, by omega⟩ := by
      rw [← h0_sp]; exact fun e => hl_sp ((mvCand0 hw axis spare).injective e)
    change Equiv.swap ⟨0, by omega⟩ ⟨1, by omega⟩ (mvCand0 hw axis spare lbl) = _
    exact Equiv.swap_apply_of_ne_of_ne hne0 hne1

/-- Disclosed partial sums for all labels after placing permutation `perm : Perm (Fin w)`
on the block `[m, m + 2w)` starting from pre-block sums `S : ℕ → ℚ`. -/
def blockChildSums {w : ℕ} (S : ℕ → ℚ) (m : ℕ) (perm : Equiv.Perm (Fin w)) (lbl : ℕ) : ℚ :=
  if h : lbl < w then S lbl + weightQ (m + 2 * (perm ⟨lbl, h⟩).val) else S lbl

def mvParentImg (p q : SparsePoly) (S : ℕ → ℚ) (m : ℕ) (C : ℚ) : Box :=
  let y := evalSparseRatQ p q S
  let rad := C * tailQ m
  (y - rad, y + rad)

def mvChildImg (p q : SparsePoly) (Sk : ℕ → ℚ) (m w : ℕ) (C : ℚ) : Box :=
  let y := evalSparseRatQ p q Sk
  let rad := C * tailQ (m + 2 * w)
  (y - rad, y + rad)

/-- Exact computable branch decision (`false` = `mvCand0`, `true` = `mvCand1`). -/
def mvGuardDecision (p q : SparsePoly) (S : ℕ → ℚ) (m : ℕ) {w : ℕ}
    (hw : 2 ≤ w) (axis spare : Fin w) (c C : ℚ) : Bool :=
  let g := guardMargin c m
  let Q := fieldCap C m
  let PImg := mvParentImg p q S m C
  let z := findThreat (PImg.1 - g) (PImg.2 + g) Q
  let B0 := mvChildImg p q (blockChildSums S m (mvCand0 hw axis spare)) m w C
  let B1 := mvChildImg p q (blockChildSums S m (mvCand1 hw axis spare)) m w C
  chooseBranch z B0 B1

/-- Arbitrary-support positive completion simplex predicate on `I : Finset ℕ`. -/
def inMvSimplex (I : Finset ℕ) (W : ℕ → ℝ) (S : ℕ → ℚ) (U : ℚ) : Prop :=
  (∀ v ∈ I, (S v : ℝ) ≤ W v) ∧ ∑ v ∈ I, (W v - (S v : ℝ)) ≤ (U : ℝ)

theorem mv_simplex_enclosure (I : Finset ℕ) (l : ℕ → ℕ) {m : ℕ} (hm : m % 2 = 1) :
    inMvSimplex I (fun i => value l (singleLabel i)) (fun i => partialQFor i l (m - 1)) (tailQ m) :=
  simplex_tail_enclosure I l hm

theorem sum_block_weights_add_tail_lt {m : ℕ} (hm : 0 < m) :
    ∀ {w : ℕ}, 1 ≤ w →
      (∑ t ∈ range w, weightQ (m + 2 * t)) + tailQ (m + 2 * w) < tailQ m := by
  intro w
  induction w with
  | zero => intro h; omega
  | succ w ih =>
    intro _
    cases w with
    | zero =>
      simpa using tailQ_step_le hm
    | succ w' =>
      have hprev := ih (by omega : 1 ≤ w' + 1)
      have hstep := tailQ_step_le (m := m + 2 * (w' + 1)) (by omega)
      rw [sum_range_succ]
      have hEq : m + 2 * (w' + 1 + 1) = m + 2 * (w' + 1) + 2 := by omega
      rw [hEq]
      linarith

theorem sum_blockChildSums_sub_le (I : Finset ℕ) (S : ℕ → ℚ) (m : ℕ) {w : ℕ}
    (hm : 0 < m) (perm : Equiv.Perm (Fin w)) :
    (∀ v ∈ I, S v ≤ blockChildSums S m perm v) ∧
    ∑ v ∈ I, (blockChildSums S m perm v - S v) ≤ ∑ t ∈ range w, weightQ (m + 2 * t) := by
  refine ⟨fun v _ => ?_, ?_⟩
  · unfold blockChildSums
    split_ifs with hv
    · linarith [weightQ_pos (m := m + 2 * (perm ⟨v, hv⟩).val) (by omega)]
    · exact le_rfl
  · rw [← sum_filter_add_sum_filter_not I (fun v => v < w)]
    have hnot : ∑ v ∈ I.filter (fun v => ¬ (v < w)), (blockChildSums S m perm v - S v) = 0 := by
      refine sum_eq_zero fun v hv => ?_
      have hn : ¬ (v < w) := (mem_filter.mp hv).2
      simp [blockChildSums, hn]
    rw [hnot, add_zero]
    let g : ℕ → ℕ := fun v => if hv : v < w then (perm ⟨v, hv⟩).val else 0
    have hg_maps : ∀ v ∈ I.filter (fun v => v < w), g v ∈ range w := by
      intro v hv
      have hlt : v < w := (mem_filter.mp hv).2
      simp only [g, dite_eq_left hlt, mem_range]
      exact (perm ⟨v, hlt⟩).isLt
    have hg_inj : Set.InjOn g ↑(I.filter (fun v => v < w)) := by
      intro v1 hv1 v2 hv2 heq
      have h1 : v1 < w := (mem_filter.mp hv1).2
      have h2 : v2 < w := (mem_filter.mp hv2).2
      simp only [g, dite_eq_left h1, dite_eq_left h2] at heq
      have hfin : (⟨v1, h1⟩ : Fin w) = ⟨v2, h2⟩ := perm.injective (Fin.ext heq)
      exact congrArg Fin.val hfin
    have hrew : ∑ v ∈ I.filter (fun v => v < w), (blockChildSums S m perm v - S v) =
        ∑ v ∈ I.filter (fun v => v < w), weightQ (m + 2 * g v) := by
      refine sum_congr rfl fun v hv => ?_
      have hlt : v < w := (mem_filter.mp hv).2
      simp [blockChildSums, g, dite_eq_left hlt]
    rw [hrew, ← sum_image (f := fun t => weightQ (m + 2 * t)) hg_inj]
    refine sum_le_sum_of_subset_of_nonneg ?_ (fun t _ _ => (weightQ_pos (by omega)).le)
    intro t ht
    obtain ⟨v, hv, rfl⟩ := mem_image.mp ht
    exact hg_maps v hv

/-- **Arity-Parametric Single-Step Multivariate Rational Guard Theorem (`LS-82` §4).**
For ANY finite-support rational function `(p, q) : SparsePoly × SparsePoly`, if
`mvCertify p q (fun i => (S i, S i + tailQ m)) = some (axis.val, c, C)` at an odd slot `m ≥ 1`
in a block of width `w ≥ 2` where every active variable `v ∈ activeVars p q` satisfies `v < w`
and `spare : Fin w` is an inactive label (`spare.val ∉ activeVars p q`, e.g.,
`freshSpare (activeVars p q)`), then EVERY real vector `W : ℕ → ℝ` in the completion simplex
of the branch selected by `mvGuardDecision` satisfies
`|evalSparseRatR p q W - a / q_den| > c * weightQ m / 4`
for all `1 ≤ q_den ≤ fieldCap C m` (reduced or unreduced). -/
theorem mv_guard_step_margin (p q : SparsePoly) (S : ℕ → ℚ) {m w : ℕ}
    (hm : 0 < m) (hw : 2 ≤ w)
    (hvars_lt : ∀ v ∈ activeVars p q, v < w)
    (axis spare : Fin w) (hspare_out : spare.val ∉ activeVars p q)
    {c C : ℚ}
    (hc : mvCertify p q (fun i => (S i, S i + tailQ m)) = some (axis.val, c, C))
    {W : ℕ → ℝ}
    (hW : let perm := if mvGuardDecision p q S m hw axis spare c C
                      then mvCand1 hw axis spare else mvCand0 hw axis spare
          inMvSimplex (activeVars p q).toFinset W (blockChildSums S m perm) (tailQ (m + 2 * w)))
    (a : ℤ) {q_den : ℕ} (hq1 : 1 ≤ q_den) (hqQ : q_den ≤ fieldCap C m) :
    (guardMargin c m : ℝ) < |evalSparseRatR p q W - (a : ℝ) / (q_den : ℝ)| := by
  let vars := activeVars p q
  let I : Finset ℕ := vars.toFinset
  let boxes : ℕ → Box := fun i => (S i, S i + tailQ m)
  have hUm : 0 < tailQ m := tailQ_pos hm
  have hboxes_val : ∀ v ∈ vars, (boxes v).1 ≤ (boxes v).2 :=
    fun _ _ => le_add_of_nonneg_right hUm.le
  obtain ⟨hax_mem, hc_pos, hc_le_C, hC_2c, _, hLip, hAx⟩ := mvCertify_spec p q hboxes_val hc
  have hC_pos : 0 < C := lt_of_lt_of_le hc_pos hc_le_C
  let axis_nat : ℕ := axis.val
  have hax_lt : axis_nat < w := axis.isLt
  have hne_ax_sp : axis ≠ spare := fun e => hspare_out (by rw [← congrArg Fin.val e]; exact hax_mem)
  dsimp only at hW
  let g := guardMargin c m
  let Q := fieldCap C m
  let PImg := mvParentImg p q S m C
  let p0 := mvCand0 hw axis spare
  let p1 := mvCand1 hw axis spare
  let S_0 := blockChildSums S m p0
  let S_1 := blockChildSums S m p1
  let B0 := mvChildImg p q S_0 m w C
  let B1 := mvChildImg p q S_1 m w C
  have hQpos : 0 < Q := lt_of_lt_of_le hq1 hqQ
  have hwm : 0 < weightQ m := weightQ_pos hm
  have hblock_sum_lt : (∑ t ∈ range w, weightQ (m + 2 * t)) + tailQ (m + 2 * w) < tailQ m :=
    sum_block_weights_add_tail_lt hm (by omega : 1 ≤ w)
  have hS_mem : ∀ v ∈ vars, boxMem ((S v : ℚ) : ℝ) (boxes v) := by
    intro v _
    have hUmR : (0 : ℝ) < (tailQ m : ℝ) := (Rat.cast_pos (K := ℝ)).mpr hUm
    refine ⟨le_rfl, ?_⟩
    dsimp only [boxes]
    rw [Rat.cast_add]
    linarith
  have hchild_props (perm : Equiv.Perm (Fin w)) :
      (∀ v ∈ I, S v ≤ blockChildSums S m perm v) ∧
      (∑ v ∈ I, (blockChildSums S m perm v - S v)) + tailQ (m + 2 * w) < tailQ m ∧
      (∀ v ∈ vars, boxMem ((blockChildSums S m perm v : ℚ) : ℝ) (boxes v)) := by
    obtain ⟨hge, hsum_le⟩ := sum_blockChildSums_sub_le I S m hm perm
    have hlt_tot : (∑ v ∈ I, (blockChildSums S m perm v - S v)) + tailQ (m + 2 * w) < tailQ m := by
      linarith
    refine ⟨hge, hlt_tot, fun v hv => ?_⟩
    have hvI : v ∈ I := List.mem_toFinset.mpr hv
    have hv_le : blockChildSums S m perm v - S v ≤ ∑ u ∈ I, (blockChildSums S m perm u - S u) :=
      single_le_sum (fun u hu => sub_nonneg.mpr (hge u hu)) hvI
    have hUmw_pos : 0 < tailQ (m + 2 * w) := tailQ_pos (by omega)
    have hhi : blockChildSums S m perm v ≤ S v + tailQ m := by linarith
    exact ⟨(Rat.cast_le (K := ℝ)).mpr (hge v hvI), (Rat.cast_le (K := ℝ)).mpr hhi⟩
  -- Every child box `mvChildImg p q (blockChildSums S m perm) m w C` lies inside `PImg`
  have hB_sub (perm : Equiv.Perm (Fin w)) :
      boxSub (mvChildImg p q (blockChildSums S m perm) m w C) PImg := by
    let Sk := blockChildSums S m perm
    obtain ⟨hge, hlt_tot, hSk_mem⟩ := hchild_props perm
    have hdiffR := hLip (fun i => (S i : ℝ)) (fun i => (Sk i : ℝ)) hS_mem hSk_mem
    rw [← evalSparseRatQ_cast p q Sk, ← evalSparseRatQ_cast p q S] at hdiffR
    have hsum_eq : ∑ v ∈ I, |(Sk v : ℝ) - (S v : ℝ)| =
        ((∑ v ∈ I, (Sk v - S v) : ℚ) : ℝ) := by
      rw [Rat.cast_sum]
      refine sum_congr rfl fun v hv => ?_
      rw [Rat.cast_sub]
      exact abs_of_nonneg (sub_nonneg.mpr ((Rat.cast_le (K := ℝ)).mpr (hge v hv)))
    rw [hsum_eq] at hdiffR
    have hdiffR' : (((|evalSparseRatQ p q Sk - evalSparseRatQ p q S| : ℚ) : ℝ)) ≤
        (((C * ∑ v ∈ I, (Sk v - S v) : ℚ) : ℝ)) := by
      simpa only [Rat.cast_abs, Rat.cast_sub, Rat.cast_mul] using hdiffR
    have hdiffQ : |evalSparseRatQ p q Sk - evalSparseRatQ p q S| ≤
        C * ∑ v ∈ I, (Sk v - S v) := (Rat.cast_le (K := ℝ)).mp hdiffR'
    have habs := abs_le.mp (by nlinarith :
      |evalSparseRatQ p q Sk - evalSparseRatQ p q S| ≤
        C * tailQ m - C * tailQ (m + 2 * w))
    unfold boxSub mvChildImg PImg mvParentImg
    exact ⟨by linarith [habs.1], by linarith [habs.2]⟩
  -- Every real vector `W` in `perm`'s completion simplex maps into `mvChildImg`
  have hSimplex_img (perm : Equiv.Perm (Fin w))
      (hsim : inMvSimplex I W (blockChildSums S m perm) (tailQ (m + 2 * w))) :
      boxMem (evalSparseRatR p q W) (mvChildImg p q (blockChildSums S m perm) m w C) := by
    let Sk := blockChildSums S m perm
    obtain ⟨hge, hlt_tot, hSk_mem⟩ := hchild_props perm
    obtain ⟨hW_ge, hW_sum⟩ := hsim
    have hW_mem : ∀ v ∈ vars, boxMem (W v) (boxes v) := by
      intro v hv
      have hvI : v ∈ I := List.mem_toFinset.mpr hv
      have hSk_sub : Sk v - S v ≤ ∑ u ∈ I, (Sk u - S u) :=
        single_le_sum (fun u hu => sub_nonneg.mpr (hge u hu)) hvI
      have hW_sub : W v - (Sk v : ℝ) ≤ ∑ u ∈ I, (W u - (Sk u : ℝ)) :=
        single_le_sum (fun u hu => sub_nonneg.mpr (hW_ge u hu)) hvI
      have hgeR : (S v : ℝ) ≤ (Sk v : ℝ) := (Rat.cast_le (K := ℝ)).mpr (hge v hvI)
      have htotR : ((∑ u ∈ I, (Sk u - S u) : ℚ) : ℝ) + (tailQ (m + 2 * w) : ℝ) < (tailQ m : ℝ) := by
        simpa only [Rat.cast_add] using (Rat.cast_lt (K := ℝ)).mpr hlt_tot
      have hSk_subR : (Sk v : ℝ) - (S v : ℝ) ≤ ((∑ u ∈ I, (Sk u - S u) : ℚ) : ℝ) := by
        simpa only [Rat.cast_sub] using (Rat.cast_le (K := ℝ)).mpr hSk_sub
      refine ⟨hgeR.trans (hW_ge v hvI), ?_⟩
      change W v ≤ ((S v + tailQ m : ℚ) : ℝ)
      rw [Rat.cast_add]
      linarith
    have hdiff := hLip (fun i => (Sk i : ℝ)) W hSk_mem hW_mem
    rw [← evalSparseRatQ_cast p q Sk] at hdiff
    have hsum_abs : ∑ v ∈ I, |W v - (Sk v : ℝ)| = ∑ v ∈ I, (W v - (Sk v : ℝ)) :=
      sum_congr rfl fun v hv => abs_of_nonneg (sub_nonneg.mpr (hW_ge v hv))
    rw [hsum_abs] at hdiff
    have hCR : (0 : ℝ) < (C : ℝ) := by exact_mod_cast hC_pos
    have hbound : |evalSparseRatR p q W - (evalSparseRatQ p q Sk : ℝ)| ≤
        (C : ℝ) * (tailQ (m + 2 * w) : ℝ) :=
      hdiff.trans (mul_le_mul_of_nonneg_left hW_sum hCR.le)
    have habs := abs_le.mp hbound
    unfold boxMem mvChildImg
    push_cast
    exact ⟨by linarith [habs.1], by linarith [habs.2]⟩
  -- Separation between `B0` and `B1` exceeds `2 * g` strictly (even for `w ≥ 2`!)
  have hB_sep : B1.2 + 2 * g < B0.1 ∨ B0.2 + 2 * g < B1.1 := by
    obtain ⟨h0_ax, _⟩ := mvCand0_apply_slots hw hne_ax_sp
    obtain ⟨h1_ax, _, h1_other⟩ := mvCand1_apply_slots hw hne_ax_sp
    obtain ⟨_, _, hS0_mem⟩ := hchild_props p0
    obtain ⟨_, _, hS1_mem⟩ := hchild_props p1
    have hS0_ax : S_0 axis_nat = S axis_nat + weightQ m := by
      simp [S_0, blockChildSums, p0, axis_nat, h0_ax]
    have hS1_ax : S_1 axis_nat = S axis_nat + weightQ (m + 2) := by
      simp [S_1, blockChildSums, p1, axis_nat, h1_ax]
    have hS01_other : ∀ v ∈ vars, v ≠ axis_nat → S_1 v = S_0 v := by
      intro v hv hne_v
      have hv_lt : v < w := hvars_lt v hv
      have hne_fin_ax : (⟨v, hv_lt⟩ : Fin w) ≠ axis := fun e => hne_v (congrArg Fin.val e)
      have hne_fin_sp : (⟨v, hv_lt⟩ : Fin w) ≠ spare :=
        fun e => hspare_out (by rw [← congrArg Fin.val e]; exact hv)
      simp [S_0, S_1, blockChildSums, dite_eq_left hv_lt, p0, p1,
        h1_other ⟨v, hv_lt⟩ hne_fin_ax hne_fin_sp]
    have hR0_eq : evalSparseRatR p q (Function.update (fun i => (S_1 i : ℝ)) axis_nat (S_0 axis_nat : ℝ)) =
        (evalSparseRatQ p q S_0 : ℝ) := by
      rw [evalSparseRatQ_cast]
      refine evalSparseRatR_congr p q fun v hv => ?_
      by_cases hva : v = axis_nat
      · subst hva; simp
      · simp [Function.update_of_ne hva, hS01_other v hv hva]
    have hR1_eq : evalSparseRatR p q (Function.update (fun i => (S_1 i : ℝ)) axis_nat (S_1 axis_nat : ℝ)) =
        (evalSparseRatQ p q S_1 : ℝ) := by
      rw [Function.update_eq_self, evalSparseRatQ_cast]
    have hax_bound := hAx (fun i => (S_1 i : ℝ)) (S_1 axis_nat : ℝ) (S_0 axis_nat : ℝ)
      hS1_mem (hS1_mem axis_nat hax_mem) (hS0_mem axis_nat hax_mem)
    rw [hR0_eq, hR1_eq] at hax_bound
    have hdiff_nn : 0 ≤ weightQ m - weightQ (m + 2) := by
      have := weightQ_step hm; linarith
    have hsub_ax : (S_0 axis_nat : ℝ) - (S_1 axis_nat : ℝ) =
        ((weightQ m - weightQ (m + 2) : ℚ) : ℝ) := by
      rw [hS0_ax, hS1_ax]; push_cast; ring
    rw [hsub_ax, abs_of_nonneg ((Rat.cast_nonneg (K := ℝ)).mpr hdiff_nn)] at hax_bound
    have hax_bound' : (((c * (weightQ m - weightQ (m + 2)) : ℚ) : ℝ)) ≤
        (((|evalSparseRatQ p q S_0 - evalSparseRatQ p q S_1| : ℚ) : ℝ)) := by
      simpa only [Rat.cast_mul, Rat.cast_abs, Rat.cast_sub] using hax_bound
    have hcenter_sep : c * (weightQ m - weightQ (m + 2)) ≤
        |evalSparseRatQ p q S_0 - evalSparseRatQ p q S_1| :=
      (Rat.cast_le (K := ℝ)).mp hax_bound'
    -- For `w ≥ 2`, `U_{m + 2w} ≤ U_{m + 4} < (1 / 72) * a_m`!
    have hstep1 := weightQ_step hm
    have htwo := weightQ_two_step hm
    have htail_mw_le_m4 : tailQ (m + 2 * w) ≤ tailQ (m + 4) := by
      unfold tailQ
      exact mul_le_mul_of_nonneg_left (weightQ_anti (by omega) (by omega)) (by norm_num)
    have hU_small : tailQ (m + 2 * w) < (1 / 72 : ℚ) * weightQ m := by
      have hU4 : tailQ (m + 4) < (1 / 72 : ℚ) * weightQ m := by
        unfold tailQ; linarith
      exact lt_of_le_of_lt htail_mw_le_m4 hU4
    have hgap_strict : 2 * C * tailQ (m + 2 * w) + 2 * g < c * (weightQ m - weightQ (m + 2)) := by
      unfold g guardMargin
      nlinarith
    set y0 := evalSparseRatQ p q S_0
    set y1 := evalSparseRatQ p q S_1
    rcases le_total y1 y0 with hle | hle
    · left
      rw [abs_of_nonneg (sub_nonneg.mpr hle)] at hcenter_sep
      dsimp [B0, B1, mvChildImg]
      linarith
    · right
      rw [abs_of_nonpos (sub_nonpos.mpr hle)] at hcenter_sep
      dsimp [B0, B1, mvChildImg]
      linarith
  -- Enlarged parent length `< 1 / Q^2`
  have hlen : (PImg.2 + g) - (PImg.1 - g) < 1 / (Q : ℚ) ^ 2 := by
    have hwid : (PImg.2 + g) - (PImg.1 - g) < fieldScale C * weightQ m := by
      have hle4 : 4 * C ≤ fieldScale C := le_max_right 1 (4 * C)
      dsimp [PImg, mvParentImg, g, guardMargin, tailQ]
      nlinarith
    have hApos : 0 < fieldScale C * weightQ m :=
      mul_pos (lt_of_lt_of_le zero_lt_one (le_max_left _ _)) hwm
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
  have hW_PImg : boxMem (evalSparseRatR p q W) PImg := by
    split_ifs at hW with hb_dec
    · exact boxMem_of_sub (hB_sub p1) (hSimplex_img p1 hW)
    · exact boxMem_of_sub (hB_sub p0) (hSimplex_img p0 hW)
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
      have hdec : mvGuardDecision p q S m hw axis spare c C =
          decide (distBox r B0 < distBox r B1) := by
        unfold mvGuardDecision chooseBranch
        dsimp only
        change chooseBranch (findThreat (PImg.1 - g) (PImg.2 + g) Q) B0 B1 = _
        rw [hft]
        rfl
      change inMvSimplex I W (blockChildSums S m
        (if mvGuardDecision p q S m hw axis spare c C then p1 else p0))
        (tailQ (m + 2 * w)) at hW
      rw [hdec] at hW
      by_cases hcmp : distBox r B0 < distBox r B1
      · rw [decide_eq_true hcmp, ite_eq_left rfl] at hW
        have hgt : g < distBox r B1 := by
          rcases hmax with h0' | h1'
          · exact h0'.trans hcmp
          · exact h1'
        exact lt_of_lt_of_le (by exact_mod_cast hgt) (distBox_le_abs (hSimplex_img p1 hW))
      · rw [decide_eq_false hcmp, ite_eq_right Bool.false_ne_true] at hW
        have hgt : g < distBox r B0 := by
          rcases hmax with h0' | h1'
          · exact h0'
          · linarith
        exact lt_of_lt_of_le (by exact_mod_cast hgt) (distBox_le_abs (hSimplex_img p0 hW))
  · have hout : r < PImg.1 - g ∨ PImg.2 + g < r := by
      by_contra h; push Not at h; exact hmem h
    rcases hout with hleft | hright
    · have hlt : (r : ℝ) < (PImg.1 : ℝ) - (g : ℝ) := by exact_mod_cast hleft
      have hsub : (g : ℝ) < evalSparseRatR p q W - (r : ℝ) := by linarith [hW_PImg.1]
      exact hsub.trans_le (le_abs_self _)
    · have hgt : (PImg.2 : ℝ) + (g : ℝ) < (r : ℝ) := by exact_mod_cast hright
      linarith [hW_PImg.2, neg_le_abs (evalSparseRatR p q W - (r : ℝ))]

/-! ### 6. Early multivariate expressions, total enumeration, symbolic certificates & onset -/

/-- Early sparse expressions covering 1D, 2D, and 3D products/quotients:
- `0 ↦ W_0` (`activeVars = [0]`, `freshSpare = 1`),
- `1 ↦ W_0 * W_1` (`activeVars = [0, 1]`, `freshSpare = 2`),
- `2 ↦ W_0 / W_1` (`activeVars = [0, 1]`, `freshSpare = 2`),
- `3 ↦ W_0 * W_1 * W_2` (`activeVars = [0, 1, 2]`, `freshSpare = 3`),
- `4 ↦ (W_0 * W_2) / W_1` (`activeVars = [0, 2, 1]`, `freshSpare = 3`),
- `5 ↦ (162 W_0 + 162 W_0 W_1 - 31) / 162` (`LS-82` §7 slot-3 witness). -/
def mvExprW0 : SparsePoly × SparsePoly := ([(1, [0])], [(1, [])])
def mvExprProd2 : SparsePoly × SparsePoly := ([(1, [0, 1])], [(1, [])])
def mvExprQuot2 : SparsePoly × SparsePoly := ([(1, [0])], [(1, [1])])
def mvExprProd3 : SparsePoly × SparsePoly := ([(1, [0, 1, 2])], [(1, [])])
def mvExprQuot3 : SparsePoly × SparsePoly := ([(1, [0, 2])], [(1, [1])])
def mvExprLS82 : SparsePoly × SparsePoly := ([(-31, []), (162, [0]), (162, [0, 1])], [(162, [])])

theorem evalSparseRatR_W0 (env : ℕ → ℝ) :
    evalSparseRatR mvExprW0.1 mvExprW0.2 env = env 0 := by
  simp [evalSparseRatR, mvExprW0, evalSparseR, evalMonomR]

theorem evalSparseRatR_Prod2 (env : ℕ → ℝ) :
    evalSparseRatR mvExprProd2.1 mvExprProd2.2 env = env 0 * env 1 := by
  simp [evalSparseRatR, mvExprProd2, evalSparseR, evalMonomR]

theorem evalSparseRatR_Quot2 (env : ℕ → ℝ) :
    evalSparseRatR mvExprQuot2.1 mvExprQuot2.2 env = env 0 / env 1 := by
  simp [evalSparseRatR, mvExprQuot2, evalSparseR, evalMonomR]

theorem evalSparseRatR_Prod3 (env : ℕ → ℝ) :
    evalSparseRatR mvExprProd3.1 mvExprProd3.2 env = env 0 * env 1 * env 2 := by
  simp [evalSparseRatR, mvExprProd3, evalSparseR, evalMonomR, mul_assoc]

theorem evalSparseRatR_Quot3 (env : ℕ → ℝ) :
    evalSparseRatR mvExprQuot3.1 mvExprQuot3.2 env = (env 0 * env 2) / env 1 := by
  simp [evalSparseRatR, mvExprQuot3, evalSparseR, evalMonomR]

/-- Surjective encoding/decoding of `SparsePoly` and `SparsePoly × SparsePoly`. -/
def decodeMonom (n : ℕ) : Monom :=
  let ab := Nat.unpair n
  (decodeInt ab.1, decodeListNat ab.2)

def encodeMonom (m : Monom) : ℕ :=
  Nat.pair (encodeInt m.1) (encodeListNat m.2)

theorem decodeMonom_encodeMonom (m : Monom) : decodeMonom (encodeMonom m) = m := by
  simp [decodeMonom, encodeMonom, Nat.unpair_pair, decodeInt_encodeInt, decodeListNat_encodeListNat]

def decodeSparsePoly (n : ℕ) : SparsePoly :=
  (decodeListNat n).map decodeMonom

def encodeSparsePoly (p : SparsePoly) : ℕ :=
  encodeListNat (p.map encodeMonom)

theorem decodeSparsePoly_encodeSparsePoly (p : SparsePoly) :
    decodeSparsePoly (encodeSparsePoly p) = p := by
  have h1 : decodeMonom ∘ encodeMonom = id := funext decodeMonom_encodeMonom
  simp [decodeSparsePoly, encodeSparsePoly, decodeListNat_encodeListNat, List.map_map, h1]

def decodeSparseExpr : ℕ → SparsePoly × SparsePoly
  | 0 => mvExprW0
  | 1 => mvExprProd2
  | 2 => mvExprQuot2
  | 3 => mvExprProd3
  | 4 => mvExprQuot3
  | 5 => mvExprLS82
  | n + 6 =>
    let ab := Nat.unpair n
    (decodeSparsePoly ab.1, decodeSparsePoly ab.2)

def encodeSparseExpr (p q : SparsePoly) : ℕ :=
  Nat.pair (encodeSparsePoly p) (encodeSparsePoly q) + 6

theorem decodeSparseExpr_encodeSparseExpr (p q : SparsePoly) :
    decodeSparseExpr (encodeSparseExpr p q) = (p, q) := by
  simp [decodeSparseExpr, encodeSparseExpr, Nat.unpair_pair, decodeSparsePoly_encodeSparsePoly]

theorem decodeSparseExpr_surjective (p q : SparsePoly) :
    ∃ i : ℕ, decodeSparseExpr i = (p, q) :=
  ⟨encodeSparseExpr p q, decodeSparseExpr_encodeSparseExpr p q⟩

private lemma boxAdd_zero_right (I : Box) : boxAdd I (0, 0) = I := by
  ext <;> simp [boxAdd]

private lemma boxMul_one_left {I : Box} (h : I.1 ≤ I.2) : boxMul (1, 1) I = I := by
  unfold boxMul
  simp only [one_mul, min_self, max_self]
  exact Prod.ext (min_eq_left h) (max_eq_right h)

private lemma boxMul_one_right' {I : Box} (h : I.1 ≤ I.2) : boxMul I (1, 1) = I := by
  unfold boxMul
  simp only [mul_one, min_self, max_self]
  exact Prod.ext (min_eq_left h) (max_eq_right h)

private lemma boxMul_neg_one_left {I : Box} (h : I.1 ≤ I.2) :
    boxMul (-1, -1) I = (-I.2, -I.1) := by
  unfold boxMul
  simp only [neg_one_mul, min_self, max_self]
  exact Prod.ext (min_eq_right (neg_le_neg h)) (max_eq_left (neg_le_neg h))

private lemma boxMul_nonneg {A B : Box}
    (ha0 : 0 ≤ A.1) (ha : A.1 ≤ A.2) (hb0 : 0 ≤ B.1) (hb : B.1 ≤ B.2) :
    boxMul A B = (A.1 * B.1, A.2 * B.2) := by
  have ha2 : 0 ≤ A.2 := ha0.trans ha
  have hb2 : 0 ≤ B.2 := hb0.trans hb
  have h12 : A.1 * B.1 ≤ A.1 * B.2 := mul_le_mul_of_nonneg_left hb ha0
  have h13 : A.1 * B.1 ≤ A.2 * B.1 := mul_le_mul_of_nonneg_right ha hb0
  have h24 : A.1 * B.2 ≤ A.2 * B.2 := mul_le_mul_of_nonneg_right ha hb2
  have h34 : A.2 * B.1 ≤ A.2 * B.2 := mul_le_mul_of_nonneg_left hb ha2
  dsimp only [boxMul]
  exact Prod.ext
    (by rw [min_eq_left h12, min_eq_left h34, min_eq_left h13])
    (by rw [max_eq_right h12, max_eq_right h34, max_eq_right h24])

private lemma boxDistZero_nonneg_box {a b : ℚ} (ha : 0 ≤ a) (hab : a ≤ b) :
    boxDistZero (a, b) = a :=
  le_antisymm (max_le (max_le le_rfl (by linarith)) ha)
    ((le_max_left _ _).trans (le_max_left _ _))

private lemma boxDistZero_nonpos_box {a b : ℚ} (hab : a ≤ b) (hb : b ≤ 0) :
    boxDistZero (a, b) = -b :=
  le_antisymm (max_le (max_le (by linarith) le_rfl) (by linarith))
    ((le_max_right _ _).trans (le_max_left _ _))

private lemma boxMaxAbs_nonneg_box {a b : ℚ} (ha : 0 ≤ a) (hab : a ≤ b) :
    boxMaxAbs (a, b) = b := by
  unfold boxMaxAbs
  rw [abs_of_nonneg ha, abs_of_nonneg (ha.trans hab), max_eq_right hab]

private lemma boxMaxAbs_nonpos_box {a b : ℚ} (hab : a ≤ b) (hb : b ≤ 0) :
    boxMaxAbs (a, b) = -a := by
  unfold boxMaxAbs
  rw [abs_of_nonpos (hab.trans hb), abs_of_nonpos hb, max_eq_left (neg_le_neg hab)]

theorem mvCertify_W0 (boxes : ℕ → Box) :
    mvCertify mvExprW0.1 mvExprW0.2 boxes = some (0, 1, 1) := by
  have hvars : activeVars mvExprW0.1 mvExprW0.2 = [0] := by decide
  have hw0 : sparseWronskian 0 mvExprW0.1 mvExprW0.2 = [(1, [])] := by decide
  unfold mvCertify
  dsimp only
  rw [hvars]
  simp only [scanWronskians, hw0]
  simp [mvExprW0, evalSparseBox, evalMonomBox, evalVarsBox,
    boxAdd, boxMul, signedBounds, boxDistZero, boxMaxAbs]

/-- Symbolic certification of the 2-variable product `W_0 * W_1` (`mvExprProd2`, `spare = 2`). -/
theorem mvCertify_Prod2 {boxes : ℕ → Box}
    (h0_lo : (2 / 3 : ℚ) ≤ (boxes 0).1) (h0_val : (boxes 0).1 ≤ (boxes 0).2)
    (h0_hi : (boxes 0).2 ≤ 1)
    (h1_lo : (0 : ℚ) ≤ (boxes 1).1) (h1_val : (boxes 1).1 ≤ (boxes 1).2)
    (h1_hi : (boxes 1).2 ≤ 2 / 3) :
    ∃ axis c C, mvCertify mvExprProd2.1 mvExprProd2.2 boxes = some (axis, c, C) ∧
      (2 / 3 : ℚ) ≤ c ∧ C ≤ 1 := by
  have hvars : activeVars mvExprProd2.1 mvExprProd2.2 = [0, 1] := by decide
  have hw0_poly : sparseWronskian 0 mvExprProd2.1 mvExprProd2.2 = [(1, [1])] := by decide
  have hw1_poly : sparseWronskian 1 mvExprProd2.1 mvExprProd2.2 = [(1, [0])] := by decide
  have hq : evalSparseBox mvExprProd2.2 boxes = (1, 1) := by
    simp [mvExprProd2, evalSparseBox, evalMonomBox, evalVarsBox, boxAdd, boxMul]
  have hw0 : evalSparseBox (sparseWronskian 0 mvExprProd2.1 mvExprProd2.2) boxes = boxes 1 := by
    rw [hw0_poly]
    simp [evalSparseBox, evalMonomBox, evalVarsBox, boxAdd_zero_right,
      boxMul_one_right' h1_val, boxMul_one_left h1_val]
  have hw1 : evalSparseBox (sparseWronskian 1 mvExprProd2.1 mvExprProd2.2) boxes = boxes 0 := by
    rw [hw1_poly]
    simp [evalSparseBox, evalMonomBox, evalVarsBox, boxAdd_zero_right,
      boxMul_one_right' h0_val, boxMul_one_left h0_val]
  unfold mvCertify
  dsimp only
  rw [hvars, hq]
  simp only [scanWronskians, hw0, hw1, signedBounds, zero_lt_one, ↓reduceIte, one_pow, div_one,
    boxDistZero_nonneg_box h1_lo h1_val, boxDistZero_nonneg_box (by linarith) h0_val,
    boxMaxAbs_nonneg_box h1_lo h1_val, boxMaxAbs_nonneg_box (by linarith) h0_val]
  have hmaxD : max (boxes 1).1 (boxes 0).1 = (boxes 0).1 := max_eq_right (by linarith)
  have hmaxA : max (boxes 1).2 (boxes 0).2 = (boxes 0).2 := max_eq_right (by linarith)
  rw [hmaxD, hmaxA, ite_eq_left ⟨by linarith, by linarith⟩]
  exact ⟨_, _, _, rfl, h0_lo, h0_hi⟩

/-- Symbolic certification of the 2-variable quotient `W_0 / W_1` (`mvExprQuot2`, `spare = 2`). -/
theorem mvCertify_Quot2 {boxes : ℕ → Box} {d0 D0 : ℚ}
    (h0_lo : (2 / 3 : ℚ) ≤ (boxes 0).1) (h0_val : (boxes 0).1 ≤ (boxes 0).2)
    (h0_hi : (boxes 0).2 ≤ 3 / 4)
    (hd0 : 0 < d0) (h1_lo : d0 ≤ (boxes 1).1) (h1_val : (boxes 1).1 ≤ (boxes 1).2)
    (h1_hi : (boxes 1).2 ≤ D0) (h1_le : (boxes 1).2 ≤ 2 / 3)
    (hratio : (boxes 1).2 ≤ (11 / 10 : ℚ) * (boxes 1).1) :
    ∃ axis c C, mvCertify mvExprQuot2.1 mvExprQuot2.2 boxes = some (axis, c, C) ∧
      (2 / 3 : ℚ) / D0 ^ 2 ≤ c ∧ C ≤ 1 / d0 ^ 2 := by
  have h1_pos : 0 < (boxes 1).1 := lt_of_lt_of_le hd0 h1_lo
  have h1_2pos : 0 < (boxes 1).2 := lt_of_lt_of_le h1_pos h1_val
  have hD0_pos : 0 < D0 := lt_of_lt_of_le h1_2pos h1_hi
  have hvars : activeVars mvExprQuot2.1 mvExprQuot2.2 = [0, 1] := by decide
  have hw0_poly : sparseWronskian 0 mvExprQuot2.1 mvExprQuot2.2 = [(1, [1])] := by decide
  have hw1_poly : sparseWronskian 1 mvExprQuot2.1 mvExprQuot2.2 = [(-1, [0])] := by decide
  have hq : evalSparseBox mvExprQuot2.2 boxes = boxes 1 := by
    simp [mvExprQuot2, evalSparseBox, evalMonomBox, evalVarsBox, boxAdd_zero_right,
      boxMul_one_right' h1_val, boxMul_one_left h1_val]
  have hw0 : evalSparseBox (sparseWronskian 0 mvExprQuot2.1 mvExprQuot2.2) boxes = boxes 1 := by
    rw [hw0_poly]
    simp [evalSparseBox, evalMonomBox, evalVarsBox, boxAdd_zero_right,
      boxMul_one_right' h1_val, boxMul_one_left h1_val]
  have hw1 : evalSparseBox (sparseWronskian 1 mvExprQuot2.1 mvExprQuot2.2) boxes =
      (-(boxes 0).2, -(boxes 0).1) := by
    rw [hw1_poly]
    simp [evalSparseBox, evalMonomBox, evalVarsBox, boxAdd_zero_right,
      boxMul_one_right' h0_val, boxMul_neg_one_left h0_val]
  unfold mvCertify
  dsimp only
  rw [hvars, hq]
  simp only [scanWronskians, hw0, hw1, signedBounds, h1_pos, ↓reduceIte,
    boxDistZero_nonneg_box h1_pos.le h1_val,
    boxDistZero_nonpos_box (neg_le_neg h0_val) (by linarith), neg_neg,
    boxMaxAbs_nonneg_box h1_pos.le h1_val,
    boxMaxAbs_nonpos_box (neg_le_neg h0_val) (by linarith)]
  have hmaxD : max (boxes 1).1 (boxes 0).1 = (boxes 0).1 := max_eq_right (by linarith)
  have hmaxA : max (boxes 1).2 (boxes 0).2 = (boxes 0).2 := max_eq_right (by linarith)
  rw [hmaxD, hmaxA]
  have hc_pos : 0 < (boxes 0).1 / (boxes 1).2 ^ 2 := div_pos (by linarith) (sq_pos_of_pos h1_2pos)
  have hC_2c : (boxes 0).2 / (boxes 1).1 ^ 2 ≤ 2 * ((boxes 0).1 / (boxes 1).2 ^ 2) := by
    have hsq : (boxes 1).2 ^ 2 ≤ (121 / 100 : ℚ) * (boxes 1).1 ^ 2 := by
      have h1 : (boxes 1).2 ^ 2 ≤ ((11 / 10 : ℚ) * (boxes 1).1) ^ 2 := sq_le_sq.mpr (by
        rw [abs_of_pos h1_2pos, abs_of_pos (by positivity)]; exact hratio)
      linarith
    rw [mul_div_assoc', div_le_div_iff₀ (sq_pos_of_pos h1_pos) (sq_pos_of_pos h1_2pos)]
    nlinarith [sq_pos_of_pos h1_pos]
  rw [ite_eq_left ⟨hc_pos, hC_2c⟩]
  refine ⟨_, _, _, rfl, ?_, ?_⟩
  · have hDsq : (boxes 1).2 ^ 2 ≤ D0 ^ 2 := sq_le_sq.mpr (by
      rw [abs_of_pos h1_2pos, abs_of_pos hD0_pos]; exact h1_hi)
    exact (div_le_div_of_nonneg_left (by norm_num) (sq_pos_of_pos h1_2pos) hDsq).trans
      (div_le_div_of_nonneg_right h0_lo (sq_nonneg _))
  · have hdsq : d0 ^ 2 ≤ (boxes 1).1 ^ 2 := sq_le_sq.mpr (by
      rw [abs_of_pos hd0, abs_of_pos h1_pos]; exact h1_lo)
    exact (div_le_div_of_nonneg_right (by linarith : (boxes 0).2 ≤ 1) (sq_nonneg _)).trans
      (div_le_div_of_nonneg_left zero_le_one (sq_pos_of_pos hd0) hdsq)

/-- **Symbolic Certification of the 3-Variable Product `W_0 * W_1 * W_2`** (`mvExprProd3`,
with dynamically computed fresh spare label `freshSpare [0, 1, 2] = 3`!). -/
theorem mvCertify_Prod3 {boxes : ℕ → Box} {d1 D1 : ℚ}
    (h0_lo : (2 / 3 : ℚ) ≤ (boxes 0).1) (h0_val : (boxes 0).1 ≤ (boxes 0).2)
    (h0_hi : (boxes 0).2 ≤ 3 / 4)
    (hd1 : 0 < d1) (h1_lo : d1 ≤ (boxes 1).1) (h1_val : (boxes 1).1 ≤ (boxes 1).2)
    (h1_hi : (boxes 1).2 ≤ D1) (h1_le : (boxes 1).2 ≤ 2 / 3)
    (hratio1 : (boxes 1).2 ≤ (11 / 10 : ℚ) * (boxes 1).1)
    (h2_lo : (0 : ℚ) ≤ (boxes 2).1) (h2_val : (boxes 2).1 ≤ (boxes 2).2)
    (h2_le1 : (boxes 2).2 ≤ (boxes 1).1) :
    ∃ axis c C, mvCertify mvExprProd3.1 mvExprProd3.2 boxes = some (axis, c, C) ∧
      (2 / 3 : ℚ) * d1 ≤ c ∧ C ≤ D1 := by
  have h1_pos : 0 < (boxes 1).1 := lt_of_lt_of_le hd1 h1_lo
  have hvars : activeVars mvExprProd3.1 mvExprProd3.2 = [0, 1, 2] := by decide
  have hw0_poly : sparseWronskian 0 mvExprProd3.1 mvExprProd3.2 = [(1, [1, 2])] := by decide
  have hw1_poly : sparseWronskian 1 mvExprProd3.1 mvExprProd3.2 = [(1, [0, 2])] := by decide
  have hw2_poly : sparseWronskian 2 mvExprProd3.1 mvExprProd3.2 = [(1, [0, 1])] := by decide
  have hq : evalSparseBox mvExprProd3.2 boxes = (1, 1) := by
    simp [mvExprProd3, evalSparseBox, evalMonomBox, evalVarsBox, boxAdd, boxMul]
  have hw0 : evalSparseBox (sparseWronskian 0 mvExprProd3.1 mvExprProd3.2) boxes =
      ((boxes 1).1 * (boxes 2).1, (boxes 1).2 * (boxes 2).2) := by
    rw [hw0_poly]
    simp only [evalSparseBox, List.foldr, evalMonomBox, evalVarsBox, boxAdd_zero_right,
      boxMul_one_right' h2_val, boxMul_nonneg h1_pos.le h1_val h2_lo h2_val]
    exact boxMul_one_left (mul_le_mul h1_val h2_val h2_lo (h1_pos.le.trans h1_val))
  have hw1 : evalSparseBox (sparseWronskian 1 mvExprProd3.1 mvExprProd3.2) boxes =
      ((boxes 0).1 * (boxes 2).1, (boxes 0).2 * (boxes 2).2) := by
    rw [hw1_poly]
    simp only [evalSparseBox, List.foldr, evalMonomBox, evalVarsBox, boxAdd_zero_right,
      boxMul_one_right' h2_val, boxMul_nonneg (by linarith) h0_val h2_lo h2_val]
    exact boxMul_one_left (mul_le_mul h0_val h2_val h2_lo (by linarith))
  have hw2 : evalSparseBox (sparseWronskian 2 mvExprProd3.1 mvExprProd3.2) boxes =
      ((boxes 0).1 * (boxes 1).1, (boxes 0).2 * (boxes 1).2) := by
    rw [hw2_poly]
    simp only [evalSparseBox, List.foldr, evalMonomBox, evalVarsBox, boxAdd_zero_right,
      boxMul_one_right' h1_val, boxMul_nonneg (by linarith) h0_val h1_pos.le h1_val]
    exact boxMul_one_left (mul_le_mul h0_val h1_val h1_pos.le (by linarith))
  unfold mvCertify
  dsimp only
  rw [hvars, hq]
  have hv0 : (boxes 1).1 * (boxes 2).1 ≤ (boxes 1).2 * (boxes 2).2 :=
    mul_le_mul h1_val h2_val h2_lo (h1_pos.le.trans h1_val)
  have hv1 : (boxes 0).1 * (boxes 2).1 ≤ (boxes 0).2 * (boxes 2).2 :=
    mul_le_mul h0_val h2_val h2_lo (by linarith)
  have hv2 : (boxes 0).1 * (boxes 1).1 ≤ (boxes 0).2 * (boxes 1).2 :=
    mul_le_mul h0_val h1_val h1_pos.le (by linarith)
  simp only [scanWronskians, hw0, hw1, hw2, signedBounds, zero_lt_one, ↓reduceIte,
    one_pow, div_one,
    boxDistZero_nonneg_box (mul_nonneg h1_pos.le h2_lo) hv0,
    boxDistZero_nonneg_box (mul_nonneg (by linarith) h2_lo) hv1,
    boxDistZero_nonneg_box (mul_nonneg (by linarith) h1_pos.le) hv2,
    boxMaxAbs_nonneg_box (mul_nonneg h1_pos.le h2_lo) hv0,
    boxMaxAbs_nonneg_box (mul_nonneg (by linarith) h2_lo) hv1,
    boxMaxAbs_nonneg_box (mul_nonneg (by linarith) h1_pos.le) hv2]
  have h2_le_12 : (boxes 2).2 ≤ (boxes 1).2 := h2_le1.trans h1_val
  have h21_le : (boxes 2).1 ≤ (boxes 1).1 := h2_val.trans h2_le1
  have hD_12 : max ((boxes 0).1 * (boxes 2).1) ((boxes 0).1 * (boxes 1).1) =
      (boxes 0).1 * (boxes 1).1 :=
    max_eq_right (mul_le_mul_of_nonneg_left h21_le (by linarith))
  have hD_all : max ((boxes 1).1 * (boxes 2).1) ((boxes 0).1 * (boxes 1).1) =
      (boxes 0).1 * (boxes 1).1 :=
    max_eq_right (mul_le_mul (h1_val.trans (h1_le.trans h0_lo)) h21_le h2_lo (by linarith))
  have hA_12 : max ((boxes 0).2 * (boxes 2).2) ((boxes 0).2 * (boxes 1).2) =
      (boxes 0).2 * (boxes 1).2 :=
    max_eq_right (mul_le_mul_of_nonneg_left h2_le_12 (by linarith))
  have hA_all : max ((boxes 1).2 * (boxes 2).2) ((boxes 0).2 * (boxes 1).2) =
      (boxes 0).2 * (boxes 1).2 :=
    max_eq_right (mul_le_mul (h1_le.trans (h0_lo.trans h0_val)) h2_le_12
      (h2_lo.trans h2_val) (by linarith))
  rw [hD_12, hD_all, hA_12, hA_all]
  have hc_pos : 0 < (boxes 0).1 * (boxes 1).1 := mul_pos (by linarith) h1_pos
  have hC_2c : (boxes 0).2 * (boxes 1).2 ≤ 2 * ((boxes 0).1 * (boxes 1).1) := by
    nlinarith [h0_lo, h0_hi, hratio1, h1_pos]
  rw [ite_eq_left ⟨hc_pos, hC_2c⟩]
  exact ⟨_, _, _, rfl,
    mul_le_mul h0_lo h1_lo hd1.le (by linarith),
    (mul_le_of_le_one_left (h1_pos.le.trans h1_val) (by linarith)).trans h1_hi⟩

/-- **Symbolic Certification of the 3-Variable Quotient `(W_0 * W_2) / W_1`** (`mvExprQuot3`,
with dynamically computed fresh spare label `freshSpare [0, 2, 1] = 3` and signed negative
partial Wronskian along `W_1`!). -/
theorem mvCertify_Quot3 {boxes : ℕ → Box} {d1 D1 : ℚ}
    (h0_lo : (2 / 3 : ℚ) ≤ (boxes 0).1) (h0_val : (boxes 0).1 ≤ (boxes 0).2)
    (h0_hi : (boxes 0).2 ≤ 3 / 4)
    (hd1 : 0 < d1) (h1_lo : d1 ≤ (boxes 1).1) (h1_val : (boxes 1).1 ≤ (boxes 1).2)
    (h1_hi : (boxes 1).2 ≤ D1) (h1_le : (boxes 1).2 ≤ 2 / 3)
    (hratio1 : (boxes 1).2 ≤ (11 / 10 : ℚ) * (boxes 1).1)
    (h2_lo : (0 : ℚ) ≤ (boxes 2).1) (h2_val : (boxes 2).1 ≤ (boxes 2).2)
    (h2_le1 : (boxes 2).2 ≤ (boxes 1).1) :
    ∃ axis c C, mvCertify mvExprQuot3.1 mvExprQuot3.2 boxes = some (axis, c, C) ∧
      ((2 / 3 : ℚ) * d1) / D1 ^ 2 ≤ c ∧ C ≤ D1 / d1 ^ 2 := by
  have h1_pos : 0 < (boxes 1).1 := lt_of_lt_of_le hd1 h1_lo
  have h1_2pos : 0 < (boxes 1).2 := lt_of_lt_of_le h1_pos h1_val
  have hD1_pos : 0 < D1 := lt_of_lt_of_le h1_2pos h1_hi
  have hvars : activeVars mvExprQuot3.1 mvExprQuot3.2 = [0, 2, 1] := by decide
  have hw0_poly : sparseWronskian 0 mvExprQuot3.1 mvExprQuot3.2 = [(1, [2, 1])] := by decide
  have hw2_poly : sparseWronskian 2 mvExprQuot3.1 mvExprQuot3.2 = [(1, [0, 1])] := by decide
  have hw1_poly : sparseWronskian 1 mvExprQuot3.1 mvExprQuot3.2 = [(-1, [0, 2])] := by decide
  have hq : evalSparseBox mvExprQuot3.2 boxes = boxes 1 := by
    simp [mvExprQuot3, evalSparseBox, evalMonomBox, evalVarsBox, boxAdd_zero_right,
      boxMul_one_right' h1_val, boxMul_one_left h1_val]
  have hw0 : evalSparseBox (sparseWronskian 0 mvExprQuot3.1 mvExprQuot3.2) boxes =
      ((boxes 2).1 * (boxes 1).1, (boxes 2).2 * (boxes 1).2) := by
    rw [hw0_poly]
    simp only [evalSparseBox, List.foldr, evalMonomBox, evalVarsBox, boxAdd_zero_right,
      boxMul_one_right' h1_val, boxMul_nonneg h2_lo h2_val h1_pos.le h1_val]
    exact boxMul_one_left (mul_le_mul h2_val h1_val h1_pos.le (h2_lo.trans h2_val))
  have hw2 : evalSparseBox (sparseWronskian 2 mvExprQuot3.1 mvExprQuot3.2) boxes =
      ((boxes 0).1 * (boxes 1).1, (boxes 0).2 * (boxes 1).2) := by
    rw [hw2_poly]
    simp only [evalSparseBox, List.foldr, evalMonomBox, evalVarsBox, boxAdd_zero_right,
      boxMul_one_right' h1_val, boxMul_nonneg (by linarith) h0_val h1_pos.le h1_val]
    exact boxMul_one_left (mul_le_mul h0_val h1_val h1_pos.le (by linarith))
  have hw1 : evalSparseBox (sparseWronskian 1 mvExprQuot3.1 mvExprQuot3.2) boxes =
      (-((boxes 0).2 * (boxes 2).2), -((boxes 0).1 * (boxes 2).1)) := by
    rw [hw1_poly]
    simp only [evalSparseBox, List.foldr, evalMonomBox, evalVarsBox, boxAdd_zero_right,
      boxMul_one_right' h2_val, boxMul_nonneg (by linarith) h0_val h2_lo h2_val]
    exact boxMul_neg_one_left (mul_le_mul h0_val h2_val h2_lo (by linarith))
  have hv0 : (boxes 2).1 * (boxes 1).1 ≤ (boxes 2).2 * (boxes 1).2 :=
    mul_le_mul h2_val h1_val h1_pos.le (h2_lo.trans h2_val)
  have hv2 : (boxes 0).1 * (boxes 1).1 ≤ (boxes 0).2 * (boxes 1).2 :=
    mul_le_mul h0_val h1_val h1_pos.le (by linarith)
  have hv1 : (boxes 0).1 * (boxes 2).1 ≤ (boxes 0).2 * (boxes 2).2 :=
    mul_le_mul h0_val h2_val h2_lo (by linarith)
  unfold mvCertify
  dsimp only
  rw [hvars, hq]
  simp only [scanWronskians, hw0, hw2, hw1, signedBounds, h1_pos, ↓reduceIte,
    boxDistZero_nonneg_box (mul_nonneg h2_lo h1_pos.le) hv0,
    boxDistZero_nonneg_box (mul_nonneg (by linarith) h1_pos.le) hv2,
    boxDistZero_nonpos_box (neg_le_neg hv1)
      (neg_nonpos.mpr (mul_nonneg (by linarith) h2_lo)), neg_neg,
    boxMaxAbs_nonneg_box (mul_nonneg h2_lo h1_pos.le) hv0,
    boxMaxAbs_nonneg_box (mul_nonneg (by linarith) h1_pos.le) hv2,
    boxMaxAbs_nonpos_box (neg_le_neg hv1)
      (neg_nonpos.mpr (mul_nonneg (by linarith) h2_lo))]
  have h2_le_12 : (boxes 2).2 ≤ (boxes 1).2 := h2_le1.trans h1_val
  have h21_le : (boxes 2).1 ≤ (boxes 1).1 := h2_val.trans h2_le1
  have hD_21 : max ((boxes 0).1 * (boxes 1).1) ((boxes 0).1 * (boxes 2).1) =
      (boxes 0).1 * (boxes 1).1 :=
    max_eq_left (mul_le_mul_of_nonneg_left h21_le (by linarith))
  have hD_all : max ((boxes 2).1 * (boxes 1).1) ((boxes 0).1 * (boxes 1).1) =
      (boxes 0).1 * (boxes 1).1 :=
    max_eq_right (mul_le_mul_of_nonneg_right (h21_le.trans (h1_val.trans (h1_le.trans h0_lo)))
      h1_pos.le)
  have hA_21 : max ((boxes 0).2 * (boxes 1).2) ((boxes 0).2 * (boxes 2).2) =
      (boxes 0).2 * (boxes 1).2 :=
    max_eq_left (mul_le_mul_of_nonneg_left h2_le_12 (by linarith))
  have hA_all : max ((boxes 2).2 * (boxes 1).2) ((boxes 0).2 * (boxes 1).2) =
      (boxes 0).2 * (boxes 1).2 :=
    max_eq_right (mul_le_mul_of_nonneg_right (h2_le_12.trans (h1_le.trans (h0_lo.trans h0_val)))
      h1_2pos.le)
  rw [hD_21, hD_all, hA_21, hA_all]
  have hc_pos : 0 < ((boxes 0).1 * (boxes 1).1) / (boxes 1).2 ^ 2 :=
    div_pos (mul_pos (by linarith) h1_pos) (sq_pos_of_pos h1_2pos)
  have hC_2c : ((boxes 0).2 * (boxes 1).2) / (boxes 1).1 ^ 2 ≤
      2 * (((boxes 0).1 * (boxes 1).1) / (boxes 1).2 ^ 2) := by
    rw [mul_div_assoc', div_le_div_iff₀ (sq_pos_of_pos h1_pos) (sq_pos_of_pos h1_2pos)]
    have hcube : (boxes 1).2 ^ 3 ≤ (1331 / 1000 : ℚ) * (boxes 1).1 ^ 3 := by
      have hsq : (boxes 1).2 ^ 2 ≤ (121 / 100 : ℚ) * (boxes 1).1 ^ 2 := by
        have h1 : (boxes 1).2 ^ 2 ≤ ((11 / 10 : ℚ) * (boxes 1).1) ^ 2 := sq_le_sq.mpr (by
          rw [abs_of_pos h1_2pos, abs_of_pos (by positivity)]; exact hratio1)
        linarith
      have hm := mul_le_mul hsq hratio1 h1_2pos.le (by positivity)
      linarith
    have hL : (boxes 0).2 * (boxes 1).2 * (boxes 1).2 ^ 2 ≤ (3 / 4 : ℚ) * (boxes 1).2 ^ 3 := by
      have : (boxes 0).2 * (boxes 1).2 * (boxes 1).2 ^ 2 = (boxes 0).2 * (boxes 1).2 ^ 3 := by ring
      rw [this]
      exact mul_le_mul_of_nonneg_right h0_hi (by positivity)
    have hR : (4 / 3 : ℚ) * (boxes 1).1 ^ 3 ≤ 2 * ((boxes 0).1 * (boxes 1).1) * (boxes 1).1 ^ 2 := by
      have : 2 * ((boxes 0).1 * (boxes 1).1) * (boxes 1).1 ^ 2 =
          (2 * (boxes 0).1) * (boxes 1).1 ^ 3 := by ring
      rw [this]
      exact mul_le_mul_of_nonneg_right (by linarith) (by positivity)
    linarith [pow_pos h1_pos 3]
  rw [ite_eq_left ⟨hc_pos, hC_2c⟩]
  refine ⟨_, _, _, rfl, ?_, ?_⟩
  · have hDsq : (boxes 1).2 ^ 2 ≤ D1 ^ 2 := sq_le_sq.mpr (by
      rw [abs_of_pos h1_2pos, abs_of_pos hD1_pos]; exact h1_hi)
    have hnum : (2 / 3 : ℚ) * d1 ≤ (boxes 0).1 * (boxes 1).1 :=
      mul_le_mul h0_lo h1_lo hd1.le (by linarith)
    exact (div_le_div_of_nonneg_left (by positivity) (sq_pos_of_pos h1_2pos) hDsq).trans
      (div_le_div_of_nonneg_right hnum (sq_nonneg _))
  · have hdsq : d1 ^ 2 ≤ (boxes 1).1 ^ 2 := sq_le_sq.mpr (by
      rw [abs_of_pos hd1, abs_of_pos h1_pos]; exact h1_lo)
    have hnum : (boxes 0).2 * (boxes 1).2 ≤ D1 :=
      (mul_le_of_le_one_left h1_2pos.le (by linarith)).trans h1_hi
    exact (div_le_div_of_nonneg_right hnum (sq_nonneg _)).trans
      (div_le_div_of_nonneg_left hD1_pos.le (sq_pos_of_pos hd1) hdsq)

/-- Permanent width threshold `(3 * (spare + 1))^3` guaranteeing `spare < width r`. -/
theorem spare_lt_width_of_cube {spare r : ℕ} (hr : (3 * (spare + 1)) ^ 3 ≤ r) :
    spare < width r := by
  have hroot : 3 * (spare + 1) ≤ Nat.nthRoot 3 r :=
    (Nat.le_nthRoot_iff (by decide : 3 ≠ 0)).mpr hr
  unfold width K
  omega

/-- Closed-form start shell for any expression code `i`, dynamic `spare`, and certifying shell `rL`,
guaranteeing `216 ≤ r`, `spare < width r`, `rL < r`, and geometric offer-ratio control for `ε`. -/
def mvEffectiveStartShell (i spare rL : ℕ) (ε : ℚ) : ℕ :=
  let P := 2 ^ (i + 1)
  let rWidth := max 216 ((3 * (spare + 1)) ^ 3)
  max (max rWidth (rL + 1)) (max (6 * P) ⌈(24 * (P : ℚ)) / ε⌉₊)

/-- Closed-form denominator onset `q_0(i, spare, rL, c0, C0, ε)` (`LS-82` §5). -/
def mvEffectiveOnset (i spare rL : ℕ) (c0 C0 ε : ℚ) : ℕ :=
  let rStar := mvEffectiveStartShell i spare rL ε
  let mStar := offerSlot rStar (2 ^ i - 1)
  let A0 := fieldScale C0
  let BStar : ℕ := ⌈(4 * A0 ^ 2) / c0⌉₊
  let kStar : ℕ := ⌈(2 : ℚ) / ε⌉₊
  max (fieldCap C0 mStar + 1) (max 1 (BStar ^ kStar))

/-- **Effective Denominator Coverage Theorem for Arity-Parametric Guards (`LS-82` §5).** -/
theorem mv_denominator_coverage_effective (i spare rL : ℕ) {c0 C0 ε : ℚ}
    (hc0 : 0 < c0) (hε : 0 < ε) {y : ℝ}
    (hguard : ∀ n : ℕ,
      let rt := nthOffer i (mvEffectiveStartShell i spare rL ε) n
      let m := offerSlot rt.1 rt.2
      ∃ c C : ℚ, c0 ≤ c ∧ C ≤ C0 ∧
        ∀ (a : ℤ) (q : ℕ), 1 ≤ q → q ≤ fieldCap C m →
          (guardMargin c m : ℝ) < |y - (a : ℝ) / (q : ℝ)|)
    (a : ℤ) {q : ℕ} (hq : mvEffectiveOnset i spare rL c0 C0 ε ≤ q) :
    (1 : ℝ) / (q : ℝ) ^ (2 + (ε : ℝ)) < |y - (a : ℝ) / (q : ℝ)| := by
  let P := 2 ^ (i + 1)
  let rStar := mvEffectiveStartShell i spare rL ε
  let A0 := fieldScale C0
  have hA0_ge1 : (1 : ℚ) ≤ A0 := le_max_left 1 (4 * C0)
  have hA0_pos : (0 : ℚ) < A0 := lt_of_lt_of_le zero_lt_one hA0_ge1
  have hrStar216 : 216 ≤ rStar :=
    le_trans (le_max_left _ _) (le_trans (le_max_left _ _) (le_max_left _ _))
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

/-! ### 7. Dirichlet's Approximation Theorem (`μ ≥ 2`) and Exact Irrationality Exponent Two -/

/-- **Dirichlet's Finite Pigeonhole Approximation Theorem.**
For EVERY real `y : ℝ` and EVERY integer cap `Q ≥ 1`, there exist `a : ℤ` and `1 ≤ q ≤ Q`
such that `|q * y - a| < 1 / Q` and `|y - a / q| < 1 / q^2`. -/
theorem dirichlet_approx_finite (y : ℝ) {Q : ℕ} (hQ : 1 ≤ Q) :
    ∃ (a : ℤ) (q : ℕ), 1 ≤ q ∧ q ≤ Q ∧
      |(q : ℝ) * y - (a : ℝ)| < 1 / (Q : ℝ) ∧
      |y - (a : ℝ) / (q : ℝ)| < 1 / (q : ℝ) ^ 2 := by
  have hQR : (0 : ℝ) < (Q : ℝ) := by exact_mod_cast (show 0 < Q by omega)
  let f : Fin (Q + 1) → ℝ := fun k => Int.fract ((k.val : ℝ) * y)
  have hf_lt (k : Fin (Q + 1)) : ⌊(Q : ℝ) * f k⌋₊ < Q := by
    rw [Nat.floor_lt (mul_nonneg hQR.le (Int.fract_nonneg _))]
    have h1 := mul_lt_mul_of_pos_left (Int.fract_lt_one ((k.val : ℝ) * y)) hQR
    rwa [mul_one] at h1
  let bucket : Fin (Q + 1) → Fin Q := fun k => ⟨⌊(Q : ℝ) * f k⌋₊, hf_lt k⟩
  have hcard : Fintype.card (Fin Q) < Fintype.card (Fin (Q + 1)) := by
    rw [Fintype.card_fin, Fintype.card_fin]
    omega
  obtain ⟨k1, k2, hne, hbuck⟩ :=
    Fintype.exists_ne_map_eq_of_card_lt bucket hcard
  have ordered {i j : Fin (Q + 1)} (hij : i.val < j.val) (hb : bucket i = bucket j) :
      ∃ (a : ℤ) (q : ℕ), 1 ≤ q ∧ q ≤ Q ∧
        |(q : ℝ) * y - (a : ℝ)| < 1 / (Q : ℝ) ∧
        |y - (a : ℝ) / (q : ℝ)| < 1 / (q : ℝ) ^ 2 := by
    let q : ℕ := j.val - i.val
    let a : ℤ := ⌊(j.val : ℝ) * y⌋ - ⌊(i.val : ℝ) * y⌋
    have hq1 : 1 ≤ q := by omega
    have hqQ : q ≤ Q := by have := j.isLt; omega
    have hqR_pos : (0 : ℝ) < (q : ℝ) := by exact_mod_cast (show 0 < q by omega)
    let B : ℕ := ⌊(Q : ℝ) * f i⌋₊
    have hBeq : ⌊(Q : ℝ) * f j⌋₊ = B := (congrArg Fin.val hb).symm
    have hi_lo : (B : ℝ) ≤ (Q : ℝ) * f i := Nat.floor_le (mul_nonneg hQR.le (Int.fract_nonneg _))
    have hi_hi : (Q : ℝ) * f i < (B : ℝ) + 1 := Nat.lt_floor_add_one _
    have hj_lo : (B : ℝ) ≤ (Q : ℝ) * f j := by
      rw [← hBeq]; exact Nat.floor_le (mul_nonneg hQR.le (Int.fract_nonneg _))
    have hj_hi : (Q : ℝ) * f j < (B : ℝ) + 1 := by
      rw [← hBeq]; exact Nat.lt_floor_add_one _
    have hdiff_Q : |(Q : ℝ) * (f j - f i)| < 1 := by
      rw [mul_sub, abs_lt]
      exact ⟨by linarith, by linarith⟩
    have hlin_eq : (q : ℝ) * y - (a : ℝ) = f j - f i := by
      have hcast_q : (q : ℝ) = (j.val : ℝ) - (i.val : ℝ) := by
        dsimp [q]; rw [Nat.cast_sub hij.le]
      dsimp [f, a]
      rw [hcast_q, Int.fract, Int.fract]
      push_cast
      ring
    have hlin_lt : |(q : ℝ) * y - (a : ℝ)| < 1 / (Q : ℝ) := by
      rw [hlin_eq, lt_div_iff₀ hQR, mul_comm]
      rwa [abs_mul, abs_of_pos hQR] at hdiff_Q
    have happrox_lt : |y - (a : ℝ) / (q : ℝ)| < 1 / (q : ℝ) ^ 2 := by
      have heq : y - (a : ℝ) / (q : ℝ) = ((q : ℝ) * y - (a : ℝ)) / (q : ℝ) := by
        field_simp [hqR_pos.ne']
      rw [heq, abs_div, abs_of_pos hqR_pos, div_lt_iff₀ hqR_pos]
      have h1 : |(q : ℝ) * y - (a : ℝ)| < 1 / (q : ℝ) :=
        hlin_lt.trans_le (one_div_le_one_div_of_le hqR_pos (by exact_mod_cast hqQ))
      have h2 : (1 / (q : ℝ) ^ 2) * (q : ℝ) = 1 / (q : ℝ) := by
        rw [sq]; field_simp [hqR_pos.ne']
      rwa [h2]
    exact ⟨a, q, hq1, hqQ, hlin_lt, happrox_lt⟩
  rcases lt_trichotomy k1.val k2.val with hlt | heq | hgt
  · exact ordered hlt hbuck
  · exact (hne (Fin.ext heq)).elim
  · exact ordered hgt hbuck.symm

/-- **Dirichlet's Universal Lower Irrationality Exponent Theorem (`μ ≥ 2` for every irrational).**
For EVERY irrational `y : ℝ` and EVERY denominator threshold `q0 : ℕ`, there exist `a : ℤ`
and `q ≥ q0` (`1 ≤ q`) satisfying `|y - a / q| < 1 / q^2`. -/
theorem dirichlet_exponent_at_least_two {y : ℝ} (hy : Irrational y) (q0 : ℕ) :
    ∃ (a : ℤ) (q : ℕ), q0 ≤ q ∧ 1 ≤ q ∧ |y - (a : ℝ) / (q : ℝ)| < 1 / (q : ℝ) ^ 2 := by
  have hmin_gap : ∀ m : ℕ, ∃ δ : ℝ, 0 < δ ∧
      ∀ (q' : ℕ), 1 ≤ q' → q' < m → ∀ a' : ℤ, δ ≤ |(q' : ℝ) * y - (a' : ℝ)| := by
    intro m
    induction m with
    | zero => exact ⟨1, zero_lt_one, fun _ _ h => (Nat.not_lt_zero _ h).elim⟩
    | succ m ih =>
      obtain ⟨δ0, hδ0, hbound0⟩ := ih
      by_cases hm1 : 1 ≤ m
      · let fr := Int.fract ((m : ℝ) * y)
        have hfr_ne : fr ≠ 0 := by
          intro hz
          let n_fl : ℤ := ⌊(m : ℝ) * y⌋
          have heq : (m : ℝ) * y = (n_fl : ℝ) := by
            change (m : ℝ) * y - (n_fl : ℝ) = 0 at hz
            linarith
          have hmR : (m : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (by omega)
          have hrat : y = (((n_fl : ℚ) / (m : ℚ) : ℚ) : ℝ) := by
            rw [Rat.cast_div, Rat.cast_intCast, Rat.cast_natCast]
            exact eq_div_of_mul_eq hmR (by linarith)
          exact hy ⟨_, hrat.symm⟩
        have hfr_pos : 0 < fr := lt_of_le_of_ne (Int.fract_nonneg _) hfr_ne.symm
        have hfr_lt1 : fr < 1 := Int.fract_lt_one _
        let δm := min fr (1 - fr)
        have hδm_pos : 0 < δm := lt_min hfr_pos (by linarith)
        refine ⟨min δ0 δm, lt_min hδ0 hδm_pos, fun q' hq1 hq_lt a' => ?_⟩
        by_cases hqm : q' < m
        · exact (min_le_left _ _).trans (hbound0 q' hq1 hqm a')
        · have hq_eq : q' = m := by omega
          subst hq_eq
          refine (min_le_right _ _).trans ?_
          let n0 : ℤ := ⌊(q' : ℝ) * y⌋
          have hdecomp : (q' : ℝ) * y = (n0 : ℝ) + fr := by
            change (q' : ℝ) * y = (n0 : ℝ) + ((q' : ℝ) * y - (n0 : ℝ))
            ring
          by_cases ha_le : a' ≤ n0
          · have haR : (a' : ℝ) ≤ (n0 : ℝ) := (Int.cast_le (R := ℝ)).mpr ha_le
            have h1 : fr ≤ (q' : ℝ) * y - (a' : ℝ) := by linarith
            exact (min_le_left _ _).trans (h1.trans (le_abs_self _))
          · have ha_ge : n0 + 1 ≤ a' := by omega
            have haR : (n0 : ℝ) + 1 ≤ (a' : ℝ) := by
              have hcast := (Int.cast_le (R := ℝ)).mpr ha_ge
              rwa [Int.cast_add, Int.cast_one] at hcast
            have h1 : 1 - fr ≤ (a' : ℝ) - (q' : ℝ) * y := by linarith
            have hneg_eq : (a' : ℝ) - (q' : ℝ) * y = -((q' : ℝ) * y - (a' : ℝ)) := by ring
            exact (min_le_right _ _).trans (h1.trans (by rw [hneg_eq]; exact neg_le_abs _))
      · refine ⟨δ0, hδ0, fun q' hq1 hq_lt _ => by omega⟩
  obtain ⟨δ, hδ_pos, hgap⟩ := hmin_gap q0
  let Q : ℕ := max (max 1 q0) (⌈(1 : ℝ) / δ⌉₊ + 1)
  have hQ1 : 1 ≤ Q := le_trans (le_max_left _ _) (le_max_left _ _)
  obtain ⟨a, q, hq1, hqQ, hlin, happrox⟩ := dirichlet_approx_finite y hQ1
  have hQ_gt_inv : (1 : ℝ) / δ < (Q : ℝ) := by
    have h1 : (1 : ℝ) / δ ≤ (⌈(1 : ℝ) / δ⌉₊ : ℝ) := Nat.le_ceil _
    have h2 : ⌈(1 : ℝ) / δ⌉₊ + 1 ≤ Q := le_max_right _ _
    have h3 : (⌈(1 : ℝ) / δ⌉₊ : ℝ) + 1 ≤ (Q : ℝ) := by exact_mod_cast h2
    linarith
  have hinv_lt_δ : 1 / (Q : ℝ) < δ := by
    have hQR_pos : (0 : ℝ) < (Q : ℝ) := by exact_mod_cast (show 0 < Q by omega)
    rw [div_lt_iff₀ hQR_pos]
    have := (div_lt_iff₀ hδ_pos).mp hQ_gt_inv
    linarith
  have hq_ge : q0 ≤ q := by
    by_contra hlt
    have hge := hgap q hq1 (not_le.mp hlt) a
    linarith
  exact ⟨a, q, hq_ge, hq1, happrox⟩

/-- Exact irrationality exponent `2`: combines the upper bound `ExponentAtMostTwo y`
(`∀ ε > 0`, eventually `|y - a/q| > 1 / q^(2 + ε)`) with Dirichlet's infinitely-many-denominators
lower bound (`∀ q0`, `∃ q ≥ q0` with `1 ≤ q` and `|y - a/q| < 1 / q^2`). -/
def IrrationalityExponentTwo (y : ℝ) : Prop :=
  ExponentAtMostTwo y ∧
  ∀ q0 : ℕ, ∃ (a : ℤ) (q : ℕ), q0 ≤ q ∧ 1 ≤ q ∧ |y - (a : ℝ) / (q : ℝ)| < 1 / (q : ℝ) ^ 2

theorem irrationalityExponentTwo_of_exponentAtMostTwo {y : ℝ} (h : ExponentAtMostTwo y) :
    IrrationalityExponentTwo y :=
  ⟨h, dirichlet_exponent_at_least_two (irrational_of_exponentAtMostTwo h)⟩

end NormalityChecker.Phase92Field
