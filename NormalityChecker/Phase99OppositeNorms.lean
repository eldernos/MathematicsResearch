module

public import NormalityChecker.Phase98QuadraticTrace
public import NormalityChecker.Phase99StrictHalf

/-!
# Phase 99 Track C — Opposite-norm and norm-`(-2)` conjugate Laurent trace extensions

Formalizes the conjugate-coefficient Laurent engine over `QuadraticUnitData` (using only a
norm-`+1` unit `u > 1`) together with both accepted field-coverage extensions for changing-base
three-quarter extreme discrepancy:

1. **General `ConjugateLaurent` trace engine (`QuadPair = ℝ × ℝ`)**:
   - Conjugate reflection `conjRev p = p` (`c_{-j} = c̄_j`), preservation under powers, exact
     integrality in a quadratic order `InOrder τ ω`, rational integrality of `P(u^k)`, sign/lead
     dominance `b = A q P(u^k) ≥ 2` for explicit `k`, exact conjugate trace expansion
     `(b : ℝ)^i * x = M_i + (A q)^i c_{i,0} x + (A q)^i (x - x̄) ∑_{j>0} d_{-j} z^{-j}`,
     and uniform error bound `≤ |x - x̄| (A q H)^N / z` for `1 ≤ i < N`.
2. **Norm-`(-1)` with denominators (`√34` and general `OppositeNormData`)**:
   - For `P(Z) = α Z + ᾱ Z⁻¹ + d (Z^m + Z⁻^m)` with `α ᾱ = -d^2` and `m = N`, exact even
     central term `[Z^0] P^{2s} = d^{2s} C(2s, s) [v^s] (1 - v^2)^s`, vanishing for `4 ∤ i`
     (`0 ≤ i < m`), and `[Z^0] P^4 = -12 d^4` (`4 < m`).
   - Also formalizes `C0-blind`'s search-free quartic cancellation identity: for
     `P_sf(X) = c (1 + X - X^2) + a X^5` with `a ā = -ν₀` and `c c̄ = ν₀`,
     `[X^0] (P_sf(X)^2 P̄_sf(X⁻¹)^2) = 0`.
   - Zero-hypothesis `√34` data (`u = 35 + 6√34`, both `(α = 3 + √34, d = 5)` and
     `(α = 5 + √34, d = 3)`), proof that `ℤ[√34]` has no norm-`(-1)` unit
     (`∀ a b : ℤ, a^2 - 34 * b^2 ≠ -1`), unsteered `D_N > 3/4 - 13/(16N)` (`N ≥ 2`), and
     conditional-steered `D_N > 3/4 + 1/(8N)` (`N ≥ 5`).
3. **Norm-`(-2)` autocorrelation (`√3` and general `NormNegTwoData`)**:
   - Exact algebraic autocorrelation identity `g(Y) ḡ(Y⁻¹) = h Y^2 + h̄ Y⁻^2` for
     `g(Y) = 1 + t Y + h Y^2` with `t t̄ = -2` and `h = -t / t̄`.
   - For `P(Z) = d (Z g(Z^m) + Z⁻¹ ḡ(Z⁻^m))` with `m = N`, separate balance `j + m ℓ = 0` for
     `|j| < m`, exact `[Z^0] P^{2s} = d^{2s} C(2s, s) [Y^0] (h Y^2 + h̄ Y⁻^2)^s`, vanishing for
     `4 ∤ i` (`0 ≤ i < m`), and `[Z^0] P^4 = +12 d^4` (`4 < m`).
   - Zero-hypothesis `√3` data (`t = 1 + √3`, `h = u = 2 + √3`, `d = 1`), proof that `ℚ(√3)` has
     no rational norm-`(-1)` element (`∀ p q r : ℤ, r ≠ 0 → p^2 - 3 * q^2 ≠ -r^2`), unsteered
     `D_N > 3/4 - 13/(16N)` (`N ≥ 2`), and conditional-steered `D_N > 3/4 + 1/(8N)` (`N ≥ 5`).
4. **Negative controls**:
   - Conjugating `g` without reversing `Y` (`g(Y) ḡ(Y)` has nonzero constant term `1`);
   - Reversing `Y` without conjugating `g` (`g(Y) g(Y⁻¹)` has nonzero constant term `12 + 6√3`);
   - Unmatched norms in `C0` (`α = 3 + √34`, `d = 4` gives `[Z^0] P^2 = -18 ≠ 0`);
   - `ℚ(√3)` rational norm-`(-1)` impossibility and `ℤ[√34]` integral norm-`(-1)` impossibility.
-/

@[expose] public section
set_option autoImplicit false
noncomputable section

open Finset AddMonoidAlgebra
open NormalityChecker.Phase93Range NormalityChecker.Phase98Quadratic
open NormalityChecker.Phase99StrictHalf

namespace NormalityChecker.Phase99OppositeNorms

/-! ## 1. Paired real embeddings, quadratic orders, and conjugate Laurent polynomials -/

/-- A pair `(y, ȳ)` representing an element of a real quadratic field in its two embeddings. -/
abbrev QuadPair := ℝ × ℝ

/-- Galois conjugation `(y, ȳ) ↦ (ȳ, y)` as a ring homomorphism. -/
def pconjHom : QuadPair →+* QuadPair where
  toFun := Prod.swap
  map_one' := rfl
  map_mul' _ _ := rfl
  map_zero' := rfl
  map_add' _ _ := rfl

@[simp] theorem pconjHom_apply (c : QuadPair) : pconjHom c = (c.2, c.1) := rfl

@[simp] theorem pconjHom_idem (c : QuadPair) : pconjHom (pconjHom c) = c := by
  cases c; rfl

@[simp] theorem pconjHom_intCast (m : ℤ) : pconjHom (m : QuadPair) = (m : QuadPair) := rfl

@[simp] theorem pconjHom_natCast (n : ℕ) : pconjHom (n : QuadPair) = (n : QuadPair) := rfl

/-- Field norm `y * ȳ` and field trace `y + ȳ` on paired embeddings. -/
def pnorm (c : QuadPair) : ℝ := c.1 * c.2

def ptrace (c : QuadPair) : ℝ := c.1 + c.2

theorem pnorm_mul (a b : QuadPair) : pnorm (a * b) = pnorm a * pnorm b := by
  unfold pnorm; dsimp; ring

/-- Membership in the quadratic order `ℤ[ω]` with trace parameter `τ = ω + ω̄`. -/
def InOrder (τ : ℤ) (ω : ℝ) (c : QuadPair) : Prop :=
  ∃ a b : ℤ, c = ((a : ℝ) + (b : ℝ) * ω, (a : ℝ) + (b : ℝ) * ((τ : ℝ) - ω))

theorem InOrder.zero (τ : ℤ) (ω : ℝ) : InOrder τ ω 0 :=
  ⟨0, 0, by ext <;> simp⟩

theorem InOrder.one (τ : ℤ) (ω : ℝ) : InOrder τ ω 1 :=
  ⟨1, 0, by ext <;> simp⟩

theorem InOrder.intCast (τ : ℤ) (ω : ℝ) (m : ℤ) : InOrder τ ω (m : QuadPair) :=
  ⟨m, 0, by ext <;> simp⟩

theorem InOrder.natCast (τ : ℤ) (ω : ℝ) (n : ℕ) : InOrder τ ω (n : QuadPair) :=
  ⟨n, 0, by ext <;> simp⟩

theorem InOrder.add {τ : ℤ} {ω : ℝ} {c₁ c₂ : QuadPair}
    (h₁ : InOrder τ ω c₁) (h₂ : InOrder τ ω c₂) : InOrder τ ω (c₁ + c₂) := by
  rcases h₁ with ⟨a₁, b₁, rfl⟩
  rcases h₂ with ⟨a₂, b₂, rfl⟩
  refine ⟨a₁ + a₂, b₁ + b₂, ?_⟩
  ext <;> dsimp <;> push_cast <;> ring

theorem InOrder.neg {τ : ℤ} {ω : ℝ} {c : QuadPair}
    (h : InOrder τ ω c) : InOrder τ ω (-c) := by
  rcases h with ⟨a, b, rfl⟩
  refine ⟨-a, -b, ?_⟩
  ext <;> dsimp <;> push_cast <;> ring

theorem InOrder.sub {τ : ℤ} {ω : ℝ} {c₁ c₂ : QuadPair}
    (h₁ : InOrder τ ω c₁) (h₂ : InOrder τ ω c₂) : InOrder τ ω (c₁ - c₂) := by
  simpa [sub_eq_add_neg] using h₁.add h₂.neg

theorem InOrder.mul {τ ν : ℤ} {ω : ℝ} (hω : ω ^ 2 = (τ : ℝ) * ω - (ν : ℝ))
    {c₁ c₂ : QuadPair} (h₁ : InOrder τ ω c₁) (h₂ : InOrder τ ω c₂) :
    InOrder τ ω (c₁ * c₂) := by
  rcases h₁ with ⟨a₁, b₁, rfl⟩
  rcases h₂ with ⟨a₂, b₂, rfl⟩
  refine ⟨a₁ * a₂ - ν * b₁ * b₂, a₁ * b₂ + b₁ * a₂ + τ * b₁ * b₂, ?_⟩
  ext <;> dsimp <;> push_cast
  · linear_combination ((b₁ : ℝ) * (b₂ : ℝ)) * hω
  · linear_combination ((b₁ : ℝ) * (b₂ : ℝ)) * hω

theorem InOrder.pow {τ ν : ℤ} {ω : ℝ} (hω : ω ^ 2 = (τ : ℝ) * ω - (ν : ℝ))
    {c : QuadPair} (hc : InOrder τ ω c) (n : ℕ) : InOrder τ ω (c ^ n) := by
  induction n with
  | zero => simpa using InOrder.one τ ω
  | succ n ih => rw [pow_succ]; exact ih.mul hω hc

theorem InOrder.pconj {τ : ℤ} {ω : ℝ} {c : QuadPair}
    (h : InOrder τ ω c) : InOrder τ ω (pconjHom c) := by
  rcases h with ⟨a, b, rfl⟩
  refine ⟨a + τ * b, -b, ?_⟩
  ext <;> dsimp <;> push_cast <;> ring

theorem InOrder.trace_int {τ : ℤ} {ω : ℝ} {c : QuadPair}
    (h : InOrder τ ω c) : ∃ m : ℤ, ptrace c = (m : ℝ) := by
  rcases h with ⟨a, b, rfl⟩
  refine ⟨2 * a + τ * b, ?_⟩
  unfold ptrace; dsimp; push_cast; ring

theorem InOrder.fixed_int {τ : ℤ} {ω : ℝ} (hne : 2 * ω ≠ (τ : ℝ)) {c : QuadPair}
    (h : InOrder τ ω c) (hs : pconjHom c = c) : ∃ m : ℤ, c = (m : QuadPair) := by
  rcases h with ⟨a, b, rfl⟩
  have heq : (a : ℝ) + (b : ℝ) * ((τ : ℝ) - ω) = (a : ℝ) + (b : ℝ) * ω :=
    congrArg Prod.fst hs
  have hb0 : (b : ℝ) * (2 * ω - (τ : ℝ)) = 0 := by linarith
  have hb : (b : ℝ) = 0 := (mul_eq_zero.mp hb0).resolve_right (sub_ne_zero.mpr hne)
  refine ⟨a, ?_⟩
  ext <;> dsimp <;> simp [hb]

/-- Laurent polynomials over paired real embeddings. -/
abbrev ConjugateLaurent := AddMonoidAlgebra QuadPair ℤ

theorem coeff_add_apply (p q : ConjugateLaurent) (j : ℤ) :
    (p + q).coeff j = p.coeff j + q.coeff j := rfl

theorem coeff_sub_apply (p q : ConjugateLaurent) (j : ℤ) :
    (p - q).coeff j = p.coeff j - q.coeff j := rfl

theorem coeff_sum_apply {ι : Type*} (s : Finset ι) (f : ι → ConjugateLaurent) (j : ℤ) :
    (∑ a ∈ s, f a).coeff j = ∑ a ∈ s, (f a).coeff j := by
  classical
  induction s using Finset.induction_on with
  | empty => rfl
  | insert a s ha ih => rw [sum_insert ha, coeff_add_apply, sum_insert ha, ih]

theorem coeff_single_apply (a j : ℤ) (c : QuadPair) :
    (single a c).coeff j = if a = j then c else 0 :=
  Finsupp.single_apply

theorem lcoeff_add_apply (p q : Laurent) (j : ℤ) :
    (p + q).coeff j = p.coeff j + q.coeff j := rfl

theorem lcoeff_sum_apply {ι : Type*} (s : Finset ι) (f : ι → Laurent) (j : ℤ) :
    (∑ a ∈ s, f a).coeff j = ∑ a ∈ s, (f a).coeff j := by
  classical
  induction s using Finset.induction_on with
  | empty => rfl
  | insert a s ha ih => rw [sum_insert ha, lcoeff_add_apply, sum_insert ha, ih]

theorem lcoeff_single_apply (a j : ℤ) (c : ℤ) :
    (single a c : Laurent).coeff j = if a = j then c else 0 :=
  Finsupp.single_apply

theorem single_pow (j : ℤ) (c : QuadPair) (n : ℕ) :
    (single j c : ConjugateLaurent) ^ n = single ((n : ℤ) * j) (c ^ n) := by
  induction n with
  | zero => rw [pow_zero, pow_zero, Nat.cast_zero, zero_mul, one_def]
  | succ n ih =>
    rw [pow_succ, pow_succ, ih, single_mul_single]
    congr 1
    push_cast; ring

theorem lsingle_pow (j : ℤ) (c : ℤ) (n : ℕ) :
    (single j c : Laurent) ^ n = single ((n : ℤ) * j) (c ^ n) := by
  induction n with
  | zero => rw [pow_zero, pow_zero, Nat.cast_zero, zero_mul, one_def]
  | succ n ih =>
    rw [pow_succ, pow_succ, ih, single_mul_single]
    congr 1
    push_cast; ring

/-- Evaluation in the primary real embedding at a nonzero point `z`. -/
def evalFirst (z : ℝ) (hz : z ≠ 0) : ConjugateLaurent →+* ℝ :=
  liftNCRingHom (RingHom.fst ℝ ℝ)
    { toFun := fun n : Multiplicative ℤ => z ^ n.toAdd
      map_one' := zpow_zero z
      map_mul' := fun _ _ => zpow_add₀ hz _ _ }
    (fun _ _ => Commute.all _ _)

theorem evalFirst_single {z : ℝ} (hz : z ≠ 0) (j : ℤ) (c : QuadPair) :
    evalFirst z hz (single j c) = c.1 * z ^ j := by
  simpa [evalFirst] using liftNCRingHom_single (RingHom.fst ℝ ℝ)
    (show Multiplicative ℤ →* ℝ from
      { toFun := fun n => z ^ n.toAdd
        map_one' := zpow_zero z
        map_mul' := fun _ _ => zpow_add₀ hz _ _ })
    (fun _ _ => Commute.all _ _) j c

theorem evalFirst_expansion {z : ℝ} (hz : z ≠ 0) (p : ConjugateLaurent) :
    evalFirst z hz p = ∑ j ∈ p.coeff.support, (p.coeff j).1 * z ^ j := by
  conv_lhs => rw [← sum_coeff_single p, Finsupp.sum, map_sum]
  simp_rw [evalFirst_single]

def revMonoidHom : Multiplicative ℤ →* ConjugateLaurent where
  toFun n := single (-n.toAdd) (1 : QuadPair)
  map_one' := by change single (-(0 : ℤ)) (1 : QuadPair) = 1; rw [neg_zero, one_def]
  map_mul' a b := by
    change single (-(a.toAdd + b.toAdd)) (1 : QuadPair) =
      single (-a.toAdd) 1 * single (-b.toAdd) 1
    rw [single_mul_single, one_mul, neg_add_rev, add_comm]

def idMonoidHom : Multiplicative ℤ →* ConjugateLaurent where
  toFun n := single n.toAdd (1 : QuadPair)
  map_one' := by change single (0 : ℤ) (1 : QuadPair) = 1; rw [one_def]
  map_mul' a b := by
    change single (a.toAdd + b.toAdd) (1 : QuadPair) =
      single a.toAdd 1 * single b.toAdd 1
    rw [single_mul_single, one_mul]

def scaleMonoidHom (m : ℤ) : Multiplicative ℤ →* ConjugateLaurent where
  toFun n := single (m * n.toAdd) (1 : QuadPair)
  map_one' := by change single (m * (0 : ℤ)) (1 : QuadPair) = 1; rw [mul_zero, one_def]
  map_mul' a b := by
    change single (m * (a.toAdd + b.toAdd)) (1 : QuadPair) =
      single (m * a.toAdd) 1 * single (m * b.toAdd) 1
    rw [single_mul_single, one_mul, mul_add]

/-- Conjugate-and-reverse involution `∑ c_j Z^j ↦ ∑ c̄_j Z^{-j}`. -/
def conjRev : ConjugateLaurent →+* ConjugateLaurent :=
  liftNCRingHom (singleZeroRingHom.comp pconjHom) revMonoidHom (fun _ _ => Commute.all _ _)

theorem conjRev_single (j : ℤ) (c : QuadPair) :
    conjRev (single j c) = single (-j) (pconjHom c) := by
  rw [conjRev, liftNCRingHom_single]
  change single 0 (pconjHom c) * single (-j) 1 = _
  rw [single_mul_single, zero_add, mul_one]

@[simp] theorem conjRev_idem (p : ConjugateLaurent) : conjRev (conjRev p) = p := by
  conv_lhs => rw [← sum_coeff_single p]
  conv_rhs => rw [← sum_coeff_single p]
  simp only [Finsupp.sum, map_sum, conjRev_single, neg_neg, pconjHom_idem]

theorem coeff_conjRev (p : ConjugateLaurent) (j : ℤ) :
    (conjRev p).coeff j = pconjHom (p.coeff (-j)) := by
  conv_lhs => rw [← sum_coeff_single p, Finsupp.sum, map_sum]
  simp_rw [conjRev_single]
  rw [coeff_sum_apply]
  simp_rw [coeff_single_apply]
  by_cases hm : -j ∈ p.coeff.support
  · rw [sum_eq_single (-j)]
    · rw [neg_neg, ite_eq_left rfl]
    · intro b _ hne
      have hbj : -b ≠ j := fun h => hne (by omega)
      exact ite_eq_right_iff.mpr fun h => (hbj h).elim
    · intro h; exact (h hm).elim
  · rw [Finsupp.notMem_support_iff.mp hm, map_zero, sum_eq_zero]
    intro b hb
    have hbj : -b ≠ j := fun h => hm (by simpa [← h] using hb)
    exact ite_eq_right_iff.mpr fun h => (hbj h).elim

/-- Power-substitution homomorphism `Y ↦ Z^m`. -/
def substPow (m : ℤ) : ConjugateLaurent →+* ConjugateLaurent :=
  liftNCRingHom singleZeroRingHom (scaleMonoidHom m) (fun _ _ => Commute.all _ _)

theorem substPow_single (m j : ℤ) (c : QuadPair) :
    substPow m (single j c) = single (m * j) c := by
  rw [substPow, liftNCRingHom_single]
  change single 0 c * single (m * j) 1 = _
  rw [single_mul_single, zero_add, mul_one]

theorem conjRev_substPow (m : ℤ) (p : ConjugateLaurent) :
    conjRev (substPow m p) = substPow m (conjRev p) := by
  conv_lhs => rw [← sum_coeff_single p]
  conv_rhs => rw [← sum_coeff_single p]
  simp only [Finsupp.sum, map_sum, substPow_single, conjRev_single, mul_neg]

/-- Negative-control homomorphisms: conjugating without reversing, and reversing without conjugating. -/
def conjNoRev : ConjugateLaurent →+* ConjugateLaurent :=
  liftNCRingHom (singleZeroRingHom.comp pconjHom) idMonoidHom (fun _ _ => Commute.all _ _)

theorem conjNoRev_single (j : ℤ) (c : QuadPair) :
    conjNoRev (single j c) = single j (pconjHom c) := by
  rw [conjNoRev, liftNCRingHom_single]
  change single 0 (pconjHom c) * single j 1 = _
  rw [single_mul_single, zero_add, mul_one]

def revNoConj : ConjugateLaurent →+* ConjugateLaurent :=
  liftNCRingHom singleZeroRingHom revMonoidHom (fun _ _ => Commute.all _ _)

theorem revNoConj_single (j : ℤ) (c : QuadPair) :
    revNoConj (single j c) = single (-j) c := by
  rw [revNoConj, liftNCRingHom_single]
  change single 0 c * single (-j) 1 = _
  rw [single_mul_single, zero_add, mul_one]

/-- Conjugate symmetry `c_{-j} = c̄_j`, equivalently `conjRev p = p`. -/
def ConjReflected (p : ConjugateLaurent) : Prop :=
  ∀ j : ℤ, p.coeff (-j) = pconjHom (p.coeff j)

theorem conjReflected_iff (p : ConjugateLaurent) :
    ConjReflected p ↔ conjRev p = p := by
  constructor
  · intro hp
    have hcoeff : ∀ j : ℤ, (conjRev p).coeff j = p.coeff j := fun j => by
      have h := hp (-j)
      rw [neg_neg] at h
      rw [coeff_conjRev, ← h]
    ext j <;> simp [hcoeff j]
  · intro hp j
    have h := congrArg (fun q : ConjugateLaurent => pconjHom (q.coeff j)) hp
    simpa [coeff_conjRev] using h

theorem ConjReflected.pow {p : ConjugateLaurent} (hp : ConjReflected p) (i : ℕ) :
    ConjReflected (p ^ i) := by
  rw [conjReflected_iff] at hp ⊢
  rw [map_pow, hp]

theorem ConjReflected.mem_neg {p : ConjugateLaurent} (hp : ConjReflected p) {j : ℤ}
    (hj : j ∈ p.coeff.support) : -j ∈ p.coeff.support := by
  rw [Finsupp.mem_support_iff] at hj ⊢
  rw [hp]
  intro h
  apply hj
  have h' : pconjHom (pconjHom (p.coeff j)) = pconjHom 0 := congrArg pconjHom h
  rw [pconjHom_idem, map_zero] at h'
  exact h'

/-- Every coefficient of `p` lies in the quadratic order `ℤ[ω]`. -/
def IntegralCoeffs (τ : ℤ) (ω : ℝ) (p : ConjugateLaurent) : Prop :=
  ∀ j : ℤ, InOrder τ ω (p.coeff j)

theorem IntegralCoeffs.one (τ : ℤ) (ω : ℝ) :
    IntegralCoeffs τ ω 1 := by
  intro j
  rw [one_def, coeff_single_apply]
  split_ifs
  · exact InOrder.one τ ω
  · exact InOrder.zero τ ω

theorem IntegralCoeffs.add {τ : ℤ} {ω : ℝ} {p q : ConjugateLaurent}
    (hp : IntegralCoeffs τ ω p) (hq : IntegralCoeffs τ ω q) :
    IntegralCoeffs τ ω (p + q) := fun j => by
  rw [coeff_add_apply]
  exact (hp j).add (hq j)

theorem IntegralCoeffs.mul {τ ν : ℤ} {ω : ℝ} (hω : ω ^ 2 = (τ : ℝ) * ω - (ν : ℝ))
    {p q : ConjugateLaurent} (hp : IntegralCoeffs τ ω p) (hq : IntegralCoeffs τ ω q) :
    IntegralCoeffs τ ω (p * q) := by
  intro j
  rw [coeff_mul_apply_left, Finsupp.sum]
  have hsum : ∀ s : Finset ℤ, InOrder τ ω (∑ h ∈ s, p.coeff h * q.coeff (-h + j)) := by
    intro s
    induction s using Finset.induction_on with
    | empty => simpa using InOrder.zero τ ω
    | insert a s ha ih =>
      rw [sum_insert ha]
      exact ((hp a).mul hω (hq (-a + j))).add ih
  exact hsum p.coeff.support

theorem IntegralCoeffs.pow {τ ν : ℤ} {ω : ℝ} (hω : ω ^ 2 = (τ : ℝ) * ω - (ν : ℝ))
    {p : ConjugateLaurent} (hp : IntegralCoeffs τ ω p) (i : ℕ) :
    IntegralCoeffs τ ω (p ^ i) := by
  induction i with
  | zero => simpa using IntegralCoeffs.one τ ω
  | succ i ih => rw [pow_succ]; exact ih.mul hω hp

theorem IntegralCoeffs.single {τ : ℤ} {ω : ℝ} (j : ℤ) {c : QuadPair}
    (hc : InOrder τ ω c) : IntegralCoeffs τ ω (single j c) := by
  intro k
  rw [coeff_single_apply]
  split_ifs
  · exact hc
  · exact InOrder.zero τ ω

/-- Primary-embedding `ℓ¹` coefficient sum `∑_j |c_j|`. -/
def l1First (p : ConjugateLaurent) : ℝ :=
  ∑ j ∈ p.coeff.support, |(p.coeff j).1|

theorem l1First_nonneg (p : ConjugateLaurent) : 0 ≤ l1First p :=
  sum_nonneg fun _ _ => abs_nonneg _

theorem sum_abs_first_le (p : ConjugateLaurent) (s : Finset ℤ) :
    ∑ j ∈ s, |(p.coeff j).1| ≤ l1First p := by
  calc
    _ = ∑ j ∈ s ∩ p.coeff.support, |(p.coeff j).1| := by
      symm
      refine sum_subset inter_subset_left fun j hj hn => ?_
      have : j ∉ p.coeff.support := fun h => hn (mem_inter.mpr ⟨hj, h⟩)
      simp [Finsupp.notMem_support_iff.mp this]
    _ ≤ _ := sum_le_sum_of_subset_of_nonneg inter_subset_right fun _ _ _ => abs_nonneg _

theorem l1First_mul_le (p q : ConjugateLaurent) :
    l1First (p * q) ≤ l1First p * l1First q := by
  let s := (p * q).coeff.support
  calc
    _ ≤ ∑ j ∈ s, ∑ h ∈ p.coeff.support, |(p.coeff h).1| * |(q.coeff (-h + j)).1| := by
      refine sum_le_sum fun j _ => ?_
      rw [coeff_mul_apply_left, Finsupp.sum]
      have hfst : (∑ h ∈ p.coeff.support, p.coeff h * q.coeff (-h + j)).1 =
          ∑ h ∈ p.coeff.support, (p.coeff h).1 * (q.coeff (-h + j)).1 := by
        induction p.coeff.support using Finset.induction_on with
        | empty => rfl
        | insert a t ha ih => rw [sum_insert ha, sum_insert ha]; exact congrArg (_ + ·) ih
      rw [hfst]
      simpa only [abs_mul] using
        abs_sum_le_sum_abs (fun h => (p.coeff h).1 * (q.coeff (-h + j)).1) p.coeff.support
    _ ≤ _ := by
      rw [sum_comm, l1First, sum_mul]
      refine sum_le_sum fun h _ => ?_
      rw [← mul_sum]
      refine mul_le_mul_of_nonneg_left ?_ (abs_nonneg _)
      simpa only [sum_image (show Set.InjOn (fun j => -h + j) s from
        fun _ _ _ _ H => add_left_cancel H)] using sum_abs_first_le q (s.image fun j => -h + j)

theorem l1First_pow_le (p : ConjugateLaurent) (i : ℕ) :
    l1First (p ^ i) ≤ l1First p ^ i := by
  induction i with
  | zero =>
    rw [pow_zero, pow_zero, one_def]
    unfold l1First
    have hsub : (single (0 : ℤ) (1 : QuadPair)).coeff.support ⊆ {0} :=
      Finsupp.support_single_subset
    refine (sum_le_sum_of_subset_of_nonneg hsub fun _ _ _ => abs_nonneg _).trans ?_
    rw [sum_singleton, coeff_single_apply, ite_eq_left rfl]
    norm_num
  | succ i ih =>
    rw [pow_succ, pow_succ]
    exact (l1First_mul_le _ _).trans
      (mul_le_mul_of_nonneg_right ih (l1First_nonneg p))

/-! ## 2. General conjugate-Laurent trace expansion and uniform error bound -/

/-- Order witness attaching an algebraic-integer order `ℤ[ω]` to `D : QuadraticUnitData x`. -/
structure QuadraticOrderData {x : ℝ} (D : QuadraticUnitData x) where
  τ : ℤ
  ν : ℤ
  ω : ℝ
  omega_sq : ω ^ 2 = (τ : ℝ) * ω - (ν : ℝ)
  omega_nondeg : 2 * ω ≠ (τ : ℝ)
  unit_inOrder : InOrder τ ω (D.u, D.u⁻¹)
  ax_inOrder : InOrder τ ω ((D.A : ℝ) * x, (D.A : ℝ) * D.xbar)

def posSupport (p : ConjugateLaurent) : Finset ℤ :=
  p.coeff.support.filter (0 < ·)

theorem paired_first_expansion {p : ConjugateLaurent} (hp : ConjReflected p) {z : ℝ} (hz : z ≠ 0) :
    evalFirst z hz p = (p.coeff 0).1 + ∑ j ∈ posSupport p,
      ((p.coeff j).1 * z ^ j.toNat + (p.coeff j).2 * z⁻¹ ^ j.toNat) := by
  let F := fun j : ℤ => (p.coeff j).1 * z ^ j
  let s := p.coeff.support
  have hzero : (∑ j ∈ s with j = 0, F j) = (p.coeff 0).1 := by
    simp only [sum_filter, sum_ite_eq', F, s, zpow_zero, mul_one]
    split
    · rfl
    · rename_i h; simp [Finsupp.notMem_support_iff.mp h]
  have hsplit : (s.filter (fun j => ¬ j = 0)).filter (0 < ·) = posSupport p := by
    ext j; simp only [posSupport, s, mem_filter]; grind
  have hneg : (∑ j ∈ (s.filter (fun j => ¬ j = 0)) with ¬ 0 < j, F j) =
      ∑ j ∈ posSupport p, F (-j) := by
    refine sum_bij' (fun j _ => -j) (fun j _ => -j) ?_ ?_
      (fun _ _ => neg_neg _) (fun _ _ => neg_neg _) (fun _ _ => by simp)
    · intro j hj
      simp only [mem_filter] at hj
      exact mem_filter.mpr ⟨hp.mem_neg hj.1.1, by omega⟩
    · intro j hj
      obtain ⟨hs, hj⟩ := mem_filter.mp hj
      exact mem_filter.mpr ⟨mem_filter.mpr ⟨hp.mem_neg hs, by omega⟩, by omega⟩
  rw [evalFirst_expansion, ← sum_filter_add_sum_filter_not s (· = 0) F, hzero,
    ← sum_filter_add_sum_filter_not _ (0 < ·) F, hsplit, hneg, ← sum_add_distrib]
  congr 1
  refine sum_congr rfl fun j hj => ?_
  have hj' := (mem_filter.mp hj).2
  dsimp only [F]
  have hneg_coeff : (p.coeff (-j)).1 = (p.coeff j).2 := by
    rw [hp j]; rfl
  rw [hneg_coeff, zpow_neg, inv_pow, ← zpow_natCast, Int.toNat_of_nonneg (by omega)]

/-- Negative-exponent conjugate tail `∑_{j>0} d_{-j} z^{-j}`. -/
def negTail (z : ℝ) (p : ConjugateLaurent) : ℝ :=
  ∑ j ∈ posSupport p, (p.coeff (-j)).1 * z⁻¹ ^ j.toNat

theorem abs_negTail_le {z : ℝ} (hz : 1 < z) (p : ConjugateLaurent) :
    |negTail z p| ≤ l1First p / z := by
  have hz0 : 0 < z := zero_lt_one.trans hz
  unfold negTail
  calc
    |∑ j ∈ posSupport p, (p.coeff (-j)).1 * z⁻¹ ^ j.toNat|
      ≤ ∑ j ∈ posSupport p, |(p.coeff (-j)).1 * z⁻¹ ^ j.toNat| :=
        abs_sum_le_sum_abs _ _
    _ = ∑ j ∈ posSupport p, |(p.coeff (-j)).1| * z⁻¹ ^ j.toNat := by
        refine sum_congr rfl fun j _ => ?_
        rw [abs_mul, abs_of_nonneg (pow_nonneg (inv_nonneg.mpr hz0.le) _)]
    _ ≤ ∑ j ∈ posSupport p, |(p.coeff (-j)).1| * z⁻¹ := by
        refine sum_le_sum fun j hj => ?_
        have hj' := (mem_filter.mp hj).2
        refine mul_le_mul_of_nonneg_left ?_ (abs_nonneg _)
        simpa using pow_le_pow_of_le_one (inv_nonneg.mpr hz0.le)
          (inv_le_one_of_one_le₀ hz.le) (show 1 ≤ j.toNat by omega)
    _ = (∑ j ∈ posSupport p, |(p.coeff (-j)).1|) / z := by
        rw [← sum_mul, div_eq_mul_inv]
    _ ≤ l1First p / z := by
        refine div_le_div_of_nonneg_right ?_ hz0.le
        have hinj : Set.InjOn (fun j : ℤ => -j) (posSupport p) :=
          fun _ _ _ _ h => neg_inj.mp h
        simpa only [sum_image hinj] using
          sum_abs_first_le p ((posSupport p).image fun j => -j)

/-- Leading-term dominance: if `c_L > 0` at `L ≥ 1`, all higher positive coefficients vanish, and
`z ≥ (‖P‖₁ + 2) / c_L` (`z > 1`), then `P(z) ≥ 2`. -/
theorem evalFirst_ge_two {p : ConjugateLaurent} {L : ℕ} (hL : 1 ≤ L)
    (hlead : 0 < (p.coeff (L : ℤ)).1)
    (htop : ∀ j : ℤ, (L : ℤ) < j → p.coeff j = 0)
    {z : ℝ} (hz : 1 < z) (hdom : (l1First p + 2) / (p.coeff (L : ℤ)).1 ≤ z) :
    2 ≤ evalFirst z (zero_lt_one.trans hz).ne' p := by
  have hz0 : 0 < z := zero_lt_one.trans hz
  let s := p.coeff.support
  have hLmem : (L : ℤ) ∈ s := by
    rw [Finsupp.mem_support_iff]
    intro h; rw [h] at hlead; exact lt_irrefl 0 hlead
  rw [evalFirst_expansion, ← add_sum_erase s _ hLmem]
  have hrest : |∑ j ∈ s.erase (L : ℤ), (p.coeff j).1 * z ^ j| ≤
      l1First p * z ^ ((L : ℤ) - 1) := by
    calc
      |∑ j ∈ s.erase (L : ℤ), (p.coeff j).1 * z ^ j|
        ≤ ∑ j ∈ s.erase (L : ℤ), |(p.coeff j).1 * z ^ j| := abs_sum_le_sum_abs _ _
      _ = ∑ j ∈ s.erase (L : ℤ), |(p.coeff j).1| * z ^ j := by
          refine sum_congr rfl fun j _ => ?_
          rw [abs_mul, abs_of_pos (zpow_pos hz0 j)]
      _ ≤ ∑ j ∈ s.erase (L : ℤ), |(p.coeff j).1| * z ^ ((L : ℤ) - 1) := by
          refine sum_le_sum fun j hj => ?_
          obtain ⟨_, hmem⟩ := mem_erase.mp hj
          have hjle : j ≤ (L : ℤ) - 1 := by
            by_contra hgt
            have : (L : ℤ) < j := by omega
            exact Finsupp.mem_support_iff.mp hmem (htop j this)
          exact mul_le_mul_of_nonneg_left (zpow_le_zpow_right₀ hz.le hjle) (abs_nonneg _)
      _ = (∑ j ∈ s.erase (L : ℤ), |(p.coeff j).1|) * z ^ ((L : ℤ) - 1) := by rw [← sum_mul]
      _ ≤ l1First p * z ^ ((L : ℤ) - 1) :=
          mul_le_mul_of_nonneg_right (sum_abs_first_le p _) (zpow_nonneg hz0.le _)
  have hlow := neg_le_of_abs_le hrest
  have hpow : z ^ (L : ℤ) = z * z ^ ((L : ℤ) - 1) := by
    rw [← zpow_one_add₀ hz0.ne', show (1 : ℤ) + ((L : ℤ) - 1) = (L : ℤ) by omega]
  have hzL1 : (1 : ℝ) ≤ z ^ ((L : ℤ) - 1) := by
    rw [← zpow_zero z]
    exact zpow_le_zpow_right₀ hz.le (by omega)
  have hcz : l1First p + 2 ≤ z * (p.coeff (L : ℤ)).1 :=
    (div_le_iff₀ hlead).mp hdom
  have hkey : 2 * z ^ ((L : ℤ) - 1) ≤
      (p.coeff (L : ℤ)).1 * z ^ (L : ℤ) - l1First p * z ^ ((L : ℤ) - 1) := by
    rw [hpow]
    nlinarith [zpow_pos hz0 ((L : ℤ) - 1)]
  nlinarith

/-- **Uniform-in-`N` conjugate error bound** for `1 ≤ i < N` and `H ≥ max 1 ‖P‖₁`. -/
theorem abs_conjugate_error_le {x : ℝ} (D : QuadraticUnitData x) {p : ConjugateLaurent} {H : ℝ}
    (hH1 : 1 ≤ H) (hHp : l1First p ≤ H) {k i N q : ℕ} (hq : 1 ≤ q) (_hi : 1 ≤ i) (hiN : i < N) :
    |((D.A : ℝ) * (q : ℝ)) ^ i * (x - D.xbar) * negTail (D.u ^ k) (p ^ i)| ≤
      |x - D.xbar| * ((D.A : ℝ) * (q : ℝ) * H) ^ N / D.u ^ k := by
  have hz : 1 < D.u ^ k ∨ k = 0 := by
    by_cases hk : k = 0
    · exact Or.inr hk
    · exact Or.inl (one_lt_pow₀ D.one_lt_u hk)
  have hA1 : (1 : ℝ) ≤ D.A := by exact_mod_cast D.one_le_A
  have hq1 : (1 : ℝ) ≤ q := by exact_mod_cast hq
  have hAqH1 : 1 ≤ (D.A : ℝ) * (q : ℝ) * H :=
    one_le_mul_of_one_le_of_one_le (one_le_mul_of_one_le_of_one_le hA1 hq1) hH1
  rcases hz with hz | rfl
  · have htail := (abs_negTail_le hz (p ^ i)).trans
      (div_le_div_of_nonneg_right ((l1First_pow_le p i).trans
        (pow_le_pow_left₀ (l1First_nonneg p) hHp i)) (zero_lt_one.trans hz).le)
    rw [abs_mul, abs_mul, abs_of_nonneg (by positivity : 0 ≤ ((D.A : ℝ) * (q : ℝ)) ^ i)]
    calc
      ((D.A : ℝ) * (q : ℝ)) ^ i * |x - D.xbar| * |negTail (D.u ^ k) (p ^ i)|
        ≤ ((D.A : ℝ) * (q : ℝ)) ^ i * |x - D.xbar| * (H ^ i / D.u ^ k) :=
          mul_le_mul_of_nonneg_left htail (by positivity)
      _ = |x - D.xbar| * ((D.A : ℝ) * (q : ℝ) * H) ^ i / D.u ^ k := by
          rw [mul_pow]; ring
      _ ≤ |x - D.xbar| * ((D.A : ℝ) * (q : ℝ) * H) ^ N / D.u ^ k := by
          have huk : 0 < D.u ^ k := pow_pos (unit_pos D) k
          have hle : i ≤ N := hiN.le
          gcongr
  · simp only [pow_zero, div_one]
    have htail0 : |negTail 1 (p ^ i)| ≤ H ^ i := by
      unfold negTail
      simp only [inv_one, one_pow, mul_one]
      have hinj : Set.InjOn (fun j : ℤ => -j) (posSupport (p ^ i)) :=
        fun _ _ _ _ h => neg_inj.mp h
      calc
        |∑ j ∈ posSupport (p ^ i), ((p ^ i).coeff (-j)).1|
          ≤ ∑ j ∈ posSupport (p ^ i), |((p ^ i).coeff (-j)).1| := abs_sum_le_sum_abs _ _
        _ ≤ l1First (p ^ i) := by
            simpa only [sum_image hinj] using
              sum_abs_first_le (p ^ i) ((posSupport (p ^ i)).image fun j => -j)
        _ ≤ H ^ i := (l1First_pow_le p i).trans (pow_le_pow_left₀ (l1First_nonneg p) hHp i)
    rw [abs_mul, abs_mul, abs_of_nonneg (by positivity : 0 ≤ ((D.A : ℝ) * (q : ℝ)) ^ i)]
    calc
      ((D.A : ℝ) * (q : ℝ)) ^ i * |x - D.xbar| * |negTail 1 (p ^ i)|
        ≤ ((D.A : ℝ) * (q : ℝ)) ^ i * |x - D.xbar| * H ^ i :=
          mul_le_mul_of_nonneg_left htail0 (by positivity)
      _ = |x - D.xbar| * ((D.A : ℝ) * (q : ℝ) * H) ^ i := by rw [mul_pow]; ring
      _ ≤ |x - D.xbar| * ((D.A : ℝ) * (q : ℝ) * H) ^ N := by
          have hle : i ≤ N := hiN.le
          gcongr

namespace QuadraticOrderData

variable {x : ℝ} {D : QuadraticUnitData x}

theorem unit_pow_inOrder (O : QuadraticOrderData D) (n : ℕ) :
    InOrder O.τ O.ω (D.u ^ n, D.u⁻¹ ^ n) := by
  simpa using O.unit_inOrder.pow O.omega_sq n

/-- `P(u^k)` is always a rational integer when `P` is conjugate-reflected and order-integral. -/
theorem eval_int (O : QuadraticOrderData D) {p : ConjugateLaurent} (hp : ConjReflected p)
    (hint : IntegralCoeffs O.τ O.ω p) (k : ℕ) :
    ∃ B : ℤ, (B : ℝ) = evalFirst (D.u ^ k) (pow_ne_zero _ (unit_pos D).ne') p := by
  have hc0 : pconjHom (p.coeff 0) = p.coeff 0 := by simpa using (hp 0).symm
  obtain ⟨m₀, hm₀⟩ := (hint 0).fixed_int O.omega_nondeg hc0
  have hterm : ∀ j ∈ posSupport p, ∃ m : ℤ,
      (p.coeff j).1 * (D.u ^ k) ^ j.toNat + (p.coeff j).2 * (D.u ^ k)⁻¹ ^ j.toNat = (m : ℝ) := by
    intro j _
    have hprod := (hint j).mul O.omega_sq (O.unit_pow_inOrder (k * j.toNat))
    obtain ⟨m, hm⟩ := hprod.trace_int
    refine ⟨m, ?_⟩
    rw [← hm, ptrace]
    dsimp
    rw [← pow_mul, ← inv_pow, ← pow_mul]
  choose! f hf using hterm
  refine ⟨m₀ + ∑ j ∈ posSupport p, f j, ?_⟩
  rw [paired_first_expansion hp, hm₀]
  push_cast
  congr 1
  exact sum_congr rfl fun j hj => (hf j hj).symm

/-- **General conjugate-Laurent trace expansion.** Subtracting the exact integer traces leaves the
central term `(A q)^i c_{i,0} x` plus `(A q)^i (x - x̄) ∑_{j>0} d_{-j} z^{-j}`. -/
theorem conjugate_trace_expansion (O : QuadraticOrderData D) {p : ConjugateLaurent}
    (hp : ConjReflected p) (hint : IntegralCoeffs O.τ O.ω p) {k i : ℕ} (hi : 1 ≤ i)
    {q : ℕ} {b : ℝ}
    (hb : b = (D.A : ℝ) * (q : ℝ) * evalFirst (D.u ^ k) (pow_ne_zero _ (unit_pos D).ne') p) :
    ∃ (M c₀ : ℤ), ((p ^ i).coeff 0).1 = (c₀ : ℝ) ∧
      b ^ i * x = (M : ℝ) + ((D.A : ℝ) * (q : ℝ)) ^ i * (c₀ : ℝ) * x +
        ((D.A : ℝ) * (q : ℝ)) ^ i * (x - D.xbar) * negTail (D.u ^ k) (p ^ i) := by
  obtain ⟨n, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show i ≠ 0 by omega)
  rw [Nat.succ_eq_add_one] at *
  have hpi_ref : ConjReflected (p ^ (n + 1)) := hp.pow (n + 1)
  have hpi_int : IntegralCoeffs O.τ O.ω (p ^ (n + 1)) := hint.pow O.omega_sq (n + 1)
  have hc0_fix : pconjHom ((p ^ (n + 1)).coeff 0) = (p ^ (n + 1)).coeff 0 := by
    simpa using (hpi_ref 0).symm
  obtain ⟨c₀, hc₀⟩ := (hpi_int 0).fixed_int O.omega_nondeg hc0_fix
  have hc₀_fst : ((p ^ (n + 1)).coeff 0).1 = (c₀ : ℝ) := congrArg Prod.fst hc₀
  have hterm : ∀ j ∈ posSupport (p ^ (n + 1)), ∃ m : ℤ,
      (D.A : ℝ) * (((p ^ (n + 1)).coeff j).1 * (D.u ^ k) ^ j.toNat * x +
        ((p ^ (n + 1)).coeff j).2 * (D.u ^ k)⁻¹ ^ j.toNat * D.xbar) = (m : ℝ) := by
    intro j _
    have hprod := (O.ax_inOrder.mul O.omega_sq (hpi_int j)).mul O.omega_sq
      (O.unit_pow_inOrder (k * j.toNat))
    obtain ⟨m, hm⟩ := hprod.trace_int
    refine ⟨m, ?_⟩
    rw [← hm, ptrace]
    dsimp
    rw [← pow_mul, ← inv_pow, ← pow_mul]
    ring
  choose! f hf using hterm
  refine ⟨(D.A : ℤ) ^ n * (q : ℤ) ^ (n + 1) * ∑ j ∈ posSupport (p ^ (n + 1)), f j, c₀,
    hc₀_fst, ?_⟩
  have hpair : ∀ j ∈ posSupport (p ^ (n + 1)),
      (D.A : ℝ) * ((((p ^ (n + 1)).coeff j).1 * (D.u ^ k) ^ j.toNat +
        ((p ^ (n + 1)).coeff j).2 * (D.u ^ k)⁻¹ ^ j.toNat) * x) =
      (f j : ℝ) + (D.A : ℝ) * (x - D.xbar) *
        (((p ^ (n + 1)).coeff (-j)).1 * (D.u ^ k)⁻¹ ^ j.toNat) := by
    intro j hj
    have hneg_c : ((p ^ (n + 1)).coeff (-j)).1 = ((p ^ (n + 1)).coeff j).2 := by
      rw [hpi_ref j]; rfl
    rw [hneg_c, ← hf j hj]
    ring
  have hsum_eq : (D.A : ℝ) *
      ((∑ j ∈ posSupport (p ^ (n + 1)),
        (((p ^ (n + 1)).coeff j).1 * (D.u ^ k) ^ j.toNat +
          ((p ^ (n + 1)).coeff j).2 * (D.u ^ k)⁻¹ ^ j.toNat)) * x) =
      (∑ j ∈ posSupport (p ^ (n + 1)), (f j : ℝ)) +
        (D.A : ℝ) * (x - D.xbar) * ∑ j ∈ posSupport (p ^ (n + 1)),
          ((p ^ (n + 1)).coeff (-j)).1 * (D.u ^ k)⁻¹ ^ j.toNat := by
    rw [sum_mul, mul_sum, mul_sum, ← sum_add_distrib]
    exact sum_congr rfl hpair
  rw [hb, mul_pow, ← map_pow, paired_first_expansion hpi_ref, hc₀_fst]
  unfold negTail
  push_cast
  have hApow : ((D.A : ℝ) * (q : ℝ)) ^ (n + 1) =
      ((D.A : ℝ) ^ n * (q : ℝ) ^ (n + 1)) * (D.A : ℝ) := by
    rw [mul_pow, pow_succ]
    ring
  rw [hApow]
  linear_combination ((D.A : ℝ) ^ n * (q : ℝ) ^ (n + 1)) * hsum_eq

end QuadraticOrderData

/-! ## 3. Separate balance and circular cluster-to-discrepancy bounds -/

theorem coeff_single_mul_substPow_zero {m j : ℤ} (hjm : |j| < m) (c : QuadPair)
    (Q : ConjugateLaurent) :
    (single j c * substPow m Q).coeff 0 = if j = 0 then c * Q.coeff 0 else 0 := by
  have hm0 : 0 < m := lt_of_le_of_lt (abs_nonneg j) hjm
  conv_lhs => rw [← sum_coeff_single Q, Finsupp.sum, map_sum, mul_sum]
  simp_rw [substPow_single, single_mul_single]
  rw [coeff_sum_apply]
  simp_rw [coeff_single_apply]
  have hbal : ∀ l : ℤ, j + m * l = 0 ↔ j = 0 ∧ l = 0 := by
    intro l
    constructor
    · intro h
      by_cases hl : l = 0
      · exact ⟨by simpa [hl] using h, hl⟩
      · exfalso
        have h1 : (1 : ℤ) ≤ |l| := Int.one_le_abs hl
        have h2 : m ≤ m * |l| := le_mul_of_one_le_right hm0.le h1
        have h3 : |m * l| = |j| := by
          have : m * l = -j := by omega
          rw [this, abs_neg]
        rw [abs_mul, abs_of_pos hm0] at h3
        omega
    · rintro ⟨rfl, rfl⟩; simp
  by_cases hj0 : j = 0
  · subst hj0
    rw [ite_eq_left rfl]
    by_cases h0 : (0 : ℤ) ∈ Q.coeff.support
    · rw [sum_eq_single 0]
      · rw [mul_zero, add_zero, ite_eq_left rfl]
      · intro l _ hl0
        have hne : (0 : ℤ) + m * l ≠ 0 := fun h => hl0 ((hbal l).mp h).2
        exact ite_eq_right_iff.mpr fun h => (hne h).elim
      · intro h; exact (h h0).elim
    · rw [Finsupp.notMem_support_iff.mp h0, mul_zero, sum_eq_zero]
      intro l hl
      have hl0 : l ≠ 0 := fun h => h0 (h ▸ hl)
      have hne : (0 : ℤ) + m * l ≠ 0 := fun h => hl0 ((hbal l).mp h).2
      exact ite_eq_right_iff.mpr fun h => (hne h).elim
  · rw [ite_eq_right hj0, sum_eq_zero]
    intro l _
    have hne : j + m * l ≠ 0 := fun h => hj0 ((hbal l).mp h).1
    exact ite_eq_right_iff.mpr fun h => (hne h).elim

/-- Strict circular clustering bound: if `S ⊆ range N` is nonempty and every `i ∈ S` satisfies
`|(b : ℝ)^i * x - M_i| < r` with `0 < r ≤ 1/2`, shrinking `r` slightly over the finite set `S`
excludes `S` from `[r', 1 - r')` and proves `S.card / N - 2 r < radixDiscrepancy b x N`. -/
theorem strict_circular_discrepancy {b N : ℕ} {x r : ℝ} {S : Finset ℕ}
    (hS : S ⊆ range N) (hne : S.Nonempty) (_hr0 : 0 < r) (hr1 : 2 * r ≤ 1)
    (h : ∀ i ∈ S, ∃ M : ℤ, |(b : ℝ) ^ i * x - (M : ℝ)| < r) :
    (S.card : ℝ) / (N : ℝ) - 2 * r < radixDiscrepancy b x N := by
  have hN1 : 1 ≤ N := by
    obtain ⟨i, hi⟩ := hne
    have := mem_range.mp (hS hi)
    omega
  have hNpos : (0 : ℝ) < N := by exact_mod_cast hN1
  choose! M hM using h
  obtain ⟨j, hj, hmax⟩ := exists_max_image S (fun i => |(b : ℝ) ^ i * x - (M i : ℝ)|) hne
  obtain ⟨r', hr', hr'r⟩ := exists_between (hM j hj)
  have hr'0 : 0 < r' := (abs_nonneg _).trans_lt hr'
  have hr'1 : 2 * r' ≤ 1 := by linarith
  have hsub : (range N).filter (fun i => r' ≤ shift b x i ∧ shift b x i < 1 - r') ⊆
      range N \ S := by
    intro i hi
    obtain ⟨hir, hlo, hhi⟩ := mem_filter.mp hi
    refine mem_sdiff.mpr ⟨hir, fun hiS => ?_⟩
    have hlt : |(b : ℝ) ^ i * x - (M i : ℝ)| < r' := (hmax i hiS).trans_lt hr'
    let e := (b : ℝ) ^ i * x - (M i : ℝ)
    have heq : (b : ℝ) ^ i * x = (M i : ℝ) + e := by unfold e; ring
    rcases le_or_gt 0 e with he | he
    · have he' : e < r' := by rwa [abs_of_nonneg he] at hlt
      have hsh := shift_eq_of_nonneg heq he (by linarith)
      linarith
    · have he' : -r' < e := by
        rw [abs_of_neg he] at hlt; linarith
      have hsh := shift_eq_of_neg heq he (by linarith)
      linarith
  have hcard : (((range N).filter (fun i => r' ≤ shift b x i ∧ shift b x i < 1 - r')).card : ℝ) +
      (S.card : ℝ) ≤ (N : ℝ) := by
    have hc := card_le_card hsub
    have hs := card_sdiff_add_card_eq_card hS
    rw [card_range] at hs
    exact_mod_cast (show _ + S.card ≤ N by omega)
  have hfreq : frequency (shift b x) r' (1 - r') N ≤ 1 - (S.card : ℝ) / (N : ℝ) := by
    unfold frequency
    rw [le_sub_iff_add_le, ← add_div, div_le_one hNpos]
    exact hcard
  have hint := interval_le_radixDiscrepancy b x N (a := r') (c := 1 - r')
    hr'0.le (by linarith) (by linarith)
  have habs : (S.card : ℝ) / (N : ℝ) - 2 * r' ≤
      |frequency (shift b x) r' (1 - r') N - ((1 - r') - r')| := by
    have := neg_le_abs (frequency (shift b x) r' (1 - r') N - ((1 - r') - r'))
    linarith
  linarith

/-- Non-multiples of four below `N` (`0` is excluded since `4 ∣ 0`). -/
def nonMultFour (N : ℕ) : Finset ℕ :=
  (range N).filter fun i => ¬ (4 ∣ i)

/-- Multiples of four below `N` have cardinality `(N + 3) / 4 = ⌈N / 4⌉`. -/
theorem card_multFour (N : ℕ) :
    ((range N).filter (fun i => 4 ∣ i)).card = (N + 3) / 4 := by
  have hbij : (range N).filter (fun i => 4 ∣ i) = (range ((N + 3) / 4)).image (4 * ·) := by
    ext i
    simp only [mem_filter, mem_range, mem_image]
    constructor
    · rintro ⟨hi, k, rfl⟩
      exact ⟨k, by omega, rfl⟩
    · rintro ⟨k, hk, rfl⟩
      exact ⟨by omega, k, rfl⟩
  rw [hbij, card_image_of_injective _ (fun a b h => by omega), card_range]

theorem card_nonMultFour (N : ℕ) :
    (nonMultFour N).card = N - (N + 3) / 4 := by
  have hsdiff : nonMultFour N = range N \ (range N).filter (fun i => 4 ∣ i) := by
    ext i
    simp only [nonMultFour, mem_filter, mem_sdiff]
    tauto
  have h := card_sdiff_add_card_eq_card (filter_subset (fun i => 4 ∣ i) (range N))
  rw [← hsdiff, card_multFour, card_range] at h
  omega

theorem nonMultFour_nonempty {N : ℕ} (hN : 2 ≤ N) : (nonMultFour N).Nonempty :=
  ⟨1, mem_filter.mpr ⟨mem_range.mpr (by omega), by omega⟩⟩

theorem mem_nonMultFour {N i : ℕ} (hi : i ∈ nonMultFour N) :
    1 ≤ i ∧ i < N ∧ ¬ (4 ∣ i) := by
  obtain ⟨hr, h4⟩ := mem_filter.mp hi
  have hiN := mem_range.mp hr
  refine ⟨?_, hiN, h4⟩
  by_contra h0
  have : i = 0 := by omega
  exact h4 ⟨0, by omega⟩

theorem unsteered_margin_ge {N : ℕ} (hN : 2 ≤ N) :
    (3 : ℝ) / 4 - 13 / (16 * (N : ℝ)) ≤
      ((nonMultFour N).card : ℝ) / (N : ℝ) - 1 / (16 * (N : ℝ)) := by
  have hNpos : (0 : ℝ) < N := by exact_mod_cast (show 0 < N by omega)
  rw [card_nonMultFour]
  have hnat : 3 * N ≤ 4 * (N - (N + 3) / 4) + 3 := by omega
  have hreal : (3 : ℝ) * N ≤ 4 * ((N - (N + 3) / 4 : ℕ) : ℝ) + 3 := by exact_mod_cast hnat
  field_simp
  linarith

/-- Designated steered index set `{1 ≤ i < N : 4 ∤ i} ∪ {4}` for `N ≥ 5`. -/
def steeredHits (N : ℕ) : Finset ℕ :=
  insert 4 (nonMultFour N)

theorem card_steeredHits (N : ℕ) :
    (steeredHits N).card = N - (N + 3) / 4 + 1 := by
  have h4 : 4 ∉ nonMultFour N := by simp [nonMultFour]
  rw [steeredHits, card_insert_of_notMem h4, card_nonMultFour]

theorem steeredHits_subset {N : ℕ} (hN : 5 ≤ N) : steeredHits N ⊆ range N := by
  intro i hi
  rcases mem_insert.mp hi with rfl | hi'
  · exact mem_range.mpr hN
  · exact (mem_filter.mp hi').1

theorem steered_margin_ge {N : ℕ} (hN : 5 ≤ N) :
    (3 : ℝ) / 4 + 1 / (8 * (N : ℝ)) ≤
      ((steeredHits N).card : ℝ) / (N : ℝ) - 1 / (8 * (N : ℝ)) := by
  have hNpos : (0 : ℝ) < N := by exact_mod_cast (show 0 < N by omega)
  rw [card_steeredHits]
  have hnat : 3 * N + 1 ≤ 4 * (N - (N + 3) / 4 + 1) := by omega
  have hreal : (3 : ℝ) * N + 1 ≤ 4 * ((N - (N + 3) / 4 + 1 : ℕ) : ℝ) := by exact_mod_cast hnat
  field_simp
  linarith

/-! ## 4. C0 — Norm `(-1)` with denominators (`√34` and general fields) -/

/-- The integer polynomial `1 - v^2` inside `Laurent = AddMonoidAlgebra ℤ ℤ`, so
`((oneSubSq) ^ s).coeff s` is literally `[v^s] (1 - v^2)^s`. -/
def oneSubSq : Laurent := 1 - single 2 1

private lemma choose_four_way (s r : ℕ) (hr : r ≤ s) :
    (2 * s).choose (2 * r) * ((2 * r).choose r * (2 * (s - r)).choose (s - r)) =
      (2 * s).choose s * (s.choose r * s.choose r) := by
  have h1 := Nat.choose_mul_factorial_mul_factorial (show r ≤ 2 * r by omega)
  have h2 := Nat.choose_mul_factorial_mul_factorial (show s - r ≤ 2 * (s - r) by omega)
  have h3 := Nat.choose_mul_factorial_mul_factorial (show 2 * r ≤ 2 * s by omega)
  have h4 := Nat.choose_mul_factorial_mul_factorial hr
  have h5 := Nat.choose_mul_factorial_mul_factorial (show s ≤ 2 * s by omega)
  rw [show 2 * r - r = r by omega] at h1
  rw [show 2 * (s - r) - (s - r) = s - r by omega] at h2
  rw [show 2 * s - 2 * r = 2 * (s - r) by omega] at h3
  rw [show 2 * s - s = s by omega] at h5
  have hpos : 0 < (r.factorial * r.factorial) * ((s - r).factorial * (s - r).factorial) := by
    positivity
  apply Nat.eq_of_mul_eq_mul_right hpos
  calc
    (2 * s).choose (2 * r) * ((2 * r).choose r * (2 * (s - r)).choose (s - r)) *
        ((r.factorial * r.factorial) * ((s - r).factorial * (s - r).factorial))
      = (2 * s).choose (2 * r) *
          (((2 * r).choose r * r.factorial * r.factorial) *
            ((2 * (s - r)).choose (s - r) * (s - r).factorial * (s - r).factorial)) := by ring
    _ = (2 * s).choose (2 * r) * (2 * r).factorial * (2 * (s - r)).factorial := by
        rw [h1, h2]; ring
    _ = (2 * s).factorial := h3
    _ = (2 * s).choose s * s.factorial * s.factorial := h5.symm
    _ = (2 * s).choose s * (s.choose r * r.factorial * (s - r).factorial) *
          (s.choose r * r.factorial * (s - r).factorial) := by rw [h4]
    _ = (2 * s).choose s * (s.choose r * s.choose r) *
          ((r.factorial * r.factorial) * ((s - r).factorial * (s - r).factorial)) := by ring

theorem oneSubSq_pow_coeff (s : ℕ) :
    (oneSubSq ^ s).coeff (s : ℤ) =
      if Even s then (-1 : ℤ) ^ (s / 2) * (s.choose (s / 2) : ℤ) else 0 := by
  have heq : oneSubSq = single (2 : ℤ) (-1 : ℤ) + (1 : Laurent) := by
    unfold oneSubSq
    rw [sub_eq_add_neg, ← single_neg, add_comm]
  rw [heq, add_pow, lcoeff_sum_apply]
  have hterm : ∀ q ∈ range (s + 1),
      ((single (2 : ℤ) (-1 : ℤ) ^ q * (1 : Laurent) ^ (s - q) *
        ((s.choose q : ℕ) : Laurent)).coeff (s : ℤ)) =
      if 2 * (q : ℤ) = (s : ℤ) then (-1 : ℤ) ^ q * (s.choose q : ℤ) else 0 := by
    intro q _
    have hcast : ((s.choose q : ℕ) : Laurent) = single 0 (s.choose q : ℤ) := rfl
    rw [one_pow, mul_one, lsingle_pow, hcast, single_mul_single, add_zero, mul_comm (q : ℤ) 2,
      lcoeff_single_apply]
  rw [sum_congr rfl hterm]
  by_cases hs : Even s
  · rw [ite_eq_left hs]
    obtain ⟨k, rfl⟩ := hs
    rw [show k + k = 2 * k by omega, Nat.mul_div_right _ (by decide)]
    rw [sum_eq_single k]
    · have hk_eq : 2 * (k : ℤ) = ((2 * k : ℕ) : ℤ) := by push_cast; rfl
      exact ite_eq_left hk_eq
    · intro q _ hqk
      have hne : 2 * (q : ℤ) ≠ ((2 * k : ℕ) : ℤ) := by omega
      exact ite_eq_right_iff.mpr fun h => (hne h).elim
    · intro hk; exact (hk (mem_range.mpr (by omega))).elim
  · rw [ite_eq_right hs, sum_eq_zero]
    intro q _
    have hne : 2 * (q : ℤ) ≠ (s : ℤ) := fun h => hs ⟨q, by omega⟩
    exact ite_eq_right_iff.mpr fun h => (hne h).elim

theorem sum_alt_sq_choose_eq_oneSubSq (s : ℕ) :
    (∑ r ∈ range (s + 1), (-1 : ℤ) ^ r * (s.choose r : ℤ) ^ 2) =
      (oneSubSq ^ s).coeff (s : ℤ) := by
  have hfact : (single (1 : ℤ) (-1 : ℤ) + (1 : Laurent)) *
      (single (1 : ℤ) (1 : ℤ) + (1 : Laurent)) = oneSubSq := by
    unfold oneSubSq
    rw [one_def, add_mul, mul_add, mul_add, single_mul_single, single_mul_single,
      single_mul_single, single_mul_single]
    norm_num
    abel
  rw [← hfact, mul_pow]
  have hleft : (single (1 : ℤ) (-1 : ℤ) + (1 : Laurent)) ^ s =
      ∑ r ∈ range (s + 1), single (r : ℤ) ((-1 : ℤ) ^ r * (s.choose r : ℤ)) := by
    rw [add_pow]
    refine sum_congr rfl fun r _ => ?_
    have hc : ((s.choose r : ℕ) : Laurent) = single 0 (s.choose r : ℤ) := rfl
    rw [one_pow, mul_one, lsingle_pow, mul_one, hc, single_mul_single, add_zero]
  have hright : (single (1 : ℤ) (1 : ℤ) + (1 : Laurent)) ^ s =
      ∑ j ∈ range (s + 1), single (j : ℤ) (s.choose j : ℤ) := by
    rw [add_pow]
    refine sum_congr rfl fun j _ => ?_
    have hc : ((s.choose j : ℕ) : Laurent) = single 0 (s.choose j : ℤ) := rfl
    rw [one_pow, mul_one, lsingle_pow, mul_one, one_pow, hc, single_mul_single, add_zero, one_mul]
  rw [hleft, hright, sum_mul]
  simp_rw [mul_sum, single_mul_single]
  rw [lcoeff_sum_apply]
  refine sum_congr rfl fun r hr => ?_
  have hrs : r ≤ s := Nat.lt_succ_iff.mp (mem_range.mp hr)
  rw [lcoeff_sum_apply, sum_eq_single (s - r)]
  · rw [lcoeff_single_apply, ite_eq_left (show (r : ℤ) + ((s - r : ℕ) : ℤ) = (s : ℤ) by omega),
      Nat.choose_symm hrs]
    ring
  · intro j _ hjne
    rw [lcoeff_single_apply]
    have hne : (r : ℤ) + (j : ℤ) ≠ (s : ℤ) := by omega
    exact ite_eq_right_iff.mpr fun h => (hne h).elim
  · intro h; exact (h (mem_range.mpr (by omega))).elim

/-- The C0 two-scale opposite-norm Laurent polynomial `α Z + ᾱ Z⁻¹ + d (Z^m + Z⁻^m)`. -/
def c0Poly (α : QuadPair) (d : ℤ) (m : ℕ) : ConjugateLaurent :=
  (single 1 α + single (-1) (pconjHom α)) +
    substPow (m : ℤ) (single 1 (d : QuadPair) + single (-1) (d : QuadPair))

theorem c0Poly_conjReflected (α : QuadPair) (d : ℤ) (m : ℕ) :
    ConjReflected (c0Poly α d m) := by
  rw [conjReflected_iff]
  unfold c0Poly
  simp only [map_add, conjRev_substPow, conjRev_single, neg_neg, pconjHom_idem, pconjHom_intCast]
  abel

private lemma pair_binom_expand (c : QuadPair) (k : ℕ) :
    (single 1 c + single (-1) (pconjHom c)) ^ k =
      ∑ a ∈ range (k + 1),
        single (2 * (a : ℤ) - (k : ℤ))
          ((k.choose a : QuadPair) * (c ^ a * (pconjHom c) ^ (k - a))) := by
  rw [add_pow]
  refine sum_congr rfl fun a ha => ?_
  have hak : a ≤ k := Nat.lt_succ_iff.mp (mem_range.mp ha)
  have hcast : ((k.choose a : ℕ) : ConjugateLaurent) = single 0 (k.choose a : QuadPair) := rfl
  rw [single_pow, single_pow, hcast, single_mul_single, single_mul_single]
  have hexp : (a : ℤ) * 1 + ((k - a : ℕ) : ℤ) * (-1) + 0 = 2 * (a : ℤ) - (k : ℤ) := by omega
  have hval : c ^ a * pconjHom c ^ (k - a) * (k.choose a : QuadPair) =
      (k.choose a : QuadPair) * (c ^ a * pconjHom c ^ (k - a)) := by ring
  rw [hexp, hval]

private lemma pair_binom_coeff_zero (c : QuadPair) (n : ℕ) :
    ((single 1 c + single (-1) (pconjHom c)) ^ n).coeff 0 =
      if Even n then ((n.choose (n / 2) : ℕ) : QuadPair) * (c * pconjHom c) ^ (n / 2) else 0 := by
  rw [pair_binom_expand, coeff_sum_apply]
  simp_rw [coeff_single_apply]
  by_cases hn : Even n
  · rw [ite_eq_left hn]
    obtain ⟨u, rfl⟩ := hn
    rw [show u + u = 2 * u by omega, Nat.mul_div_right _ (by decide)]
    rw [sum_eq_single u]
    · rw [ite_eq_left (show 2 * (u : ℤ) - ((2 * u : ℕ) : ℤ) = 0 by omega),
        show 2 * u - u = u by omega, mul_pow]
    · intro a _ hau
      have hne : 2 * (a : ℤ) - ((2 * u : ℕ) : ℤ) ≠ 0 := by omega
      exact ite_eq_right_iff.mpr fun h => (hne h).elim
    · intro hu; exact (hu (mem_range.mpr (by omega))).elim
  · rw [ite_eq_right hn, sum_eq_zero]
    intro a _
    have hne : 2 * (a : ℤ) - (n : ℤ) ≠ 0 := fun h => hn ⟨a, by omega⟩
    exact ite_eq_right_iff.mpr fun h => (hne h).elim

/-- Odd powers below `m` have zero central coefficient in C0. -/
theorem c0Poly_odd_central_zero (α : QuadPair) (d : ℤ) {m i : ℕ}
    (him : i < m) (hodd : ¬ Even i) :
    ((c0Poly α d m) ^ i).coeff 0 = 0 := by
  unfold c0Poly
  rw [add_pow, coeff_sum_apply]
  refine sum_eq_zero fun k hk => ?_
  have hki : k ≤ i := Nat.lt_succ_iff.mp (mem_range.mp hk)
  have hcast : ((i.choose k : ℕ) : ConjugateLaurent) =
      single 0 ((i.choose k : ℕ) : QuadPair) := rfl
  rw [← map_pow (substPow (m : ℤ)), pair_binom_expand α k, sum_mul, sum_mul, coeff_sum_apply]
  refine sum_eq_zero fun a ha => ?_
  have hak : a ≤ k := Nat.lt_succ_iff.mp (mem_range.mp ha)
  have hterm_eq :
      single (2 * (a : ℤ) - (k : ℤ))
          ((k.choose a : QuadPair) * (α ^ a * pconjHom α ^ (k - a))) *
        substPow (m : ℤ) ((single 1 (d : QuadPair) + single (-1) (d : QuadPair)) ^ (i - k)) *
        ((i.choose k : ℕ) : ConjugateLaurent) =
      single (2 * (a : ℤ) - (k : ℤ))
          (((i.choose k : ℕ) : QuadPair) *
            ((k.choose a : QuadPair) * (α ^ a * pconjHom α ^ (k - a)))) *
        substPow (m : ℤ) ((single 1 (d : QuadPair) + single (-1) (d : QuadPair)) ^ (i - k)) := by
    rw [hcast]
    calc
      _ = (single 0 ((i.choose k : ℕ) : QuadPair) *
            single (2 * (a : ℤ) - (k : ℤ))
              ((k.choose a : QuadPair) * (α ^ a * pconjHom α ^ (k - a)))) *
          substPow (m : ℤ) ((single 1 (d : QuadPair) + single (-1) (d : QuadPair)) ^ (i - k)) := by
            ring
      _ = _ := by rw [single_mul_single, zero_add]
  rw [hterm_eq, coeff_single_mul_substPow_zero
    (abs_lt.mpr ⟨by omega, by omega⟩ : |2 * (a : ℤ) - (k : ℤ)| < (m : ℤ))]
  split_ifs with h2a
  · have hnk : ¬ Even (i - k) := by
      rintro ⟨u, hu⟩
      exact hodd ⟨a + u, by omega⟩
    have hself : pconjHom (d : QuadPair) = (d : QuadPair) := rfl
    have hpd := pair_binom_coeff_zero (d : QuadPair) (i - k)
    rw [hself] at hpd
    rw [hpd, ite_eq_right hnk, mul_zero]
  · rfl

/-- **Exact C0 even constant-term theorem**:
`[Z^0] P^{2s} = d^{2s} C(2s, s) [v^s] (1 - v^2)^s`. -/
theorem c0Poly_even_central {α : QuadPair} {d : ℤ} (hα : α * pconjHom α = -((d : QuadPair) ^ 2))
    {m s : ℕ} (hsm : 2 * s < m) :
    ((c0Poly α d m) ^ (2 * s)).coeff 0 =
      ((d ^ (2 * s) * ((2 * s).choose s : ℤ) * (oneSubSq ^ s).coeff (s : ℤ) : ℤ) : QuadPair) := by
  unfold c0Poly
  rw [add_pow, coeff_sum_apply]
  have hterm : ∀ k ∈ range (2 * s + 1),
      (((single 1 α + single (-1) (pconjHom α)) ^ k *
        (substPow (m : ℤ) (single 1 (d : QuadPair) + single (-1) (d : QuadPair))) ^ (2 * s - k)) *
        ((2 * s).choose k : ConjugateLaurent)).coeff 0 =
      if Even k then
        (((2 * s).choose k : ℕ) : QuadPair) * ((k.choose (k / 2) : ℕ) : QuadPair) *
          (((2 * s - k).choose ((2 * s - k) / 2) : ℕ) : QuadPair) *
          ((-1 : QuadPair) ^ (k / 2) * (d : QuadPair) ^ (2 * s))
      else 0 := by
    intro k hk
    have hki : k ≤ 2 * s := Nat.lt_succ_iff.mp (mem_range.mp hk)
    have hcast : (((2 * s).choose k : ℕ) : ConjugateLaurent) =
        single 0 (((2 * s).choose k : ℕ) : QuadPair) := rfl
    rw [← map_pow (substPow (m : ℤ)), pair_binom_expand α k, sum_mul, sum_mul, coeff_sum_apply]
    have hinner : ∀ a ∈ range (k + 1),
        (single (2 * (a : ℤ) - (k : ℤ))
            ((k.choose a : QuadPair) * (α ^ a * pconjHom α ^ (k - a))) *
          substPow (m : ℤ)
            ((single 1 (d : QuadPair) + single (-1) (d : QuadPair)) ^ (2 * s - k)) *
          (((2 * s).choose k : ℕ) : ConjugateLaurent)).coeff 0 =
        if 2 * (a : ℤ) - (k : ℤ) = 0 then
          (((2 * s).choose k : ℕ) : QuadPair) *
            ((k.choose a : QuadPair) * (α ^ a * pconjHom α ^ (k - a))) *
            ((single 1 (d : QuadPair) + single (-1) (d : QuadPair)) ^ (2 * s - k)).coeff 0
        else 0 := by
      intro a ha
      have hak : a ≤ k := Nat.lt_succ_iff.mp (mem_range.mp ha)
      have hrew :
          single (2 * (a : ℤ) - (k : ℤ))
              ((k.choose a : QuadPair) * (α ^ a * pconjHom α ^ (k - a))) *
            substPow (m : ℤ)
              ((single 1 (d : QuadPair) + single (-1) (d : QuadPair)) ^ (2 * s - k)) *
            (((2 * s).choose k : ℕ) : ConjugateLaurent) =
          single (2 * (a : ℤ) - (k : ℤ))
              ((((2 * s).choose k : ℕ) : QuadPair) *
                ((k.choose a : QuadPair) * (α ^ a * pconjHom α ^ (k - a)))) *
            substPow (m : ℤ)
              ((single 1 (d : QuadPair) + single (-1) (d : QuadPair)) ^ (2 * s - k)) := by
        rw [hcast]
        calc
          _ = (single 0 (((2 * s).choose k : ℕ) : QuadPair) *
                single (2 * (a : ℤ) - (k : ℤ))
                  ((k.choose a : QuadPair) * (α ^ a * pconjHom α ^ (k - a)))) *
              substPow (m : ℤ)
                ((single 1 (d : QuadPair) + single (-1) (d : QuadPair)) ^ (2 * s - k)) := by ring
          _ = _ := by rw [single_mul_single, zero_add]
      rw [hrew, coeff_single_mul_substPow_zero
        (abs_lt.mpr ⟨by omega, by omega⟩ : |2 * (a : ℤ) - (k : ℤ)| < (m : ℤ))]
    rw [sum_congr rfl hinner]
    by_cases hk_ev : Even k
    · rw [ite_eq_left hk_ev]
      obtain ⟨r, rfl⟩ := hk_ev
      have hrs : r ≤ s := by omega
      rw [show r + r = 2 * r by omega, Nat.mul_div_right _ (by decide)]
      rw [sum_eq_single r]
      · rw [ite_eq_left (show 2 * (r : ℤ) - ((2 * r : ℕ) : ℤ) = 0 by omega),
          show 2 * r - r = r by omega]
        have hev' : Even (2 * s - 2 * r) := ⟨s - r, by omega⟩
        have hself : pconjHom (d : QuadPair) = (d : QuadPair) := rfl
        have hpair_d := pair_binom_coeff_zero (d : QuadPair) (2 * s - 2 * r)
        rw [hself] at hpair_d
        rw [hpair_d, ite_eq_left hev', show (2 * s - 2 * r) / 2 = s - r by omega,
          ← mul_pow α (pconjHom α) r, hα]
        have hd_pow : (-((d : QuadPair) ^ 2)) ^ r * ((d : QuadPair) * (d : QuadPair)) ^ (s - r) =
            (-1 : QuadPair) ^ r * (d : QuadPair) ^ (2 * s) := by
          have : (2 * s : ℕ) = 2 * r + 2 * (s - r) := by omega
          rw [this, pow_add, pow_mul, pow_mul]
          ring
        calc
          (((2 * s).choose (2 * r) : ℕ) : QuadPair) *
              ((((2 * r).choose r : ℕ) : QuadPair) * (-((d : QuadPair) ^ 2)) ^ r) *
              ((((2 * s - 2 * r).choose (s - r) : ℕ) : QuadPair) *
                ((d : QuadPair) * (d : QuadPair)) ^ (s - r))
            = (((2 * s).choose (2 * r) : ℕ) : QuadPair) *
                (((2 * r).choose r : ℕ) : QuadPair) *
                (((2 * s - 2 * r).choose (s - r) : ℕ) : QuadPair) *
                ((-((d : QuadPair) ^ 2)) ^ r *
                  ((d : QuadPair) * (d : QuadPair)) ^ (s - r)) := by ring
          _ = _ := by rw [hd_pow]
      · intro a _ har
        have hne : 2 * (a : ℤ) - ((2 * r : ℕ) : ℤ) ≠ 0 := by omega
        exact ite_eq_right_iff.mpr fun h => (hne h).elim
      · intro hr; exact (hr (mem_range.mpr (by omega))).elim
    · rw [ite_eq_right hk_ev, sum_eq_zero]
      intro a _
      have hne : 2 * (a : ℤ) - (k : ℤ) ≠ 0 := fun h => hk_ev ⟨a, by omega⟩
      exact ite_eq_right_iff.mpr fun h => (hne h).elim
  rw [sum_congr rfl hterm]
  have hbij : (∑ k ∈ range (2 * s + 1),
      if Even k then
        (((2 * s).choose k : ℕ) : QuadPair) * ((k.choose (k / 2) : ℕ) : QuadPair) *
          (((2 * s - k).choose ((2 * s - k) / 2) : ℕ) : QuadPair) *
          ((-1 : QuadPair) ^ (k / 2) * (d : QuadPair) ^ (2 * s))
      else 0) =
      ∑ r ∈ range (s + 1),
        (((2 * s).choose (2 * r) : ℕ) : QuadPair) * (((2 * r).choose r : ℕ) : QuadPair) *
          (((2 * (s - r)).choose (s - r) : ℕ) : QuadPair) *
          ((-1 : QuadPair) ^ r * (d : QuadPair) ^ (2 * s)) := by
    rw [← sum_filter]
    refine sum_bij' (fun k _ => k / 2) (fun r _ => 2 * r) ?_ ?_ ?_ ?_ ?_
    · intro k hk
      have hk' := mem_range.mp (mem_filter.mp hk).1
      exact mem_range.mpr (by omega)
    · intro r hr
      have hr' := mem_range.mp hr
      exact mem_filter.mpr ⟨mem_range.mpr (by omega), ⟨r, by omega⟩⟩
    · intro k hk
      obtain ⟨u, rfl⟩ := (mem_filter.mp hk).2
      omega
    · intro r _; omega
    · intro k hk
      obtain ⟨u, rfl⟩ := (mem_filter.mp hk).2
      have hu : u ≤ s := by
        have := mem_range.mp (mem_filter.mp hk).1
        omega
      rw [show u + u = 2 * u by omega, Nat.mul_div_right _ (by decide),
        show 2 * s - 2 * u = 2 * (s - u) by omega, Nat.mul_div_right _ (by decide)]
  rw [hbij, ← sum_alt_sq_choose_eq_oneSubSq]
  push_cast
  rw [mul_sum]
  refine sum_congr rfl fun r hr => ?_
  have hrs : r ≤ s := Nat.lt_succ_iff.mp (mem_range.mp hr)
  have hcw : (((2 * s).choose (2 * r) : ℕ) : QuadPair) * (((2 * r).choose r : ℕ) : QuadPair) *
      (((2 * (s - r)).choose (s - r) : ℕ) : QuadPair) =
      (((2 * s).choose s : ℕ) : QuadPair) * ((s.choose r : ℕ) : QuadPair) ^ 2 := by
    exact_mod_cast (by simpa [sq, mul_assoc] using choose_four_way s r hrs)
  rw [hcw]
  ring

/-- Vanishing of `[Z^0] P^i` across all `0 ≤ i < m` with `4 ∤ i`. -/
theorem c0Poly_central_zero_of_not_dvd {α : QuadPair} {d : ℤ}
    (hα : α * pconjHom α = -((d : QuadPair) ^ 2)) {m i : ℕ}
    (him : i < m) (h4 : ¬ (4 ∣ i)) :
    ((c0Poly α d m) ^ i).coeff 0 = 0 := by
  by_cases hev : Even i
  · obtain ⟨s, rfl⟩ := hev
    rw [show s + s = 2 * s by omega] at him h4 ⊢
    have hs_odd : ¬ Even s := by
      rintro ⟨q, rfl⟩
      exact h4 ⟨q, by omega⟩
    rw [c0Poly_even_central hα him, oneSubSq_pow_coeff, ite_eq_right hs_odd, mul_zero,
      Int.cast_zero]
  · exact c0Poly_odd_central_zero α d him hev

/-- Exact time-four constant term `[Z^0] P^4 = -12 d^4` when `4 < m`. -/
theorem c0Poly_central_four {α : QuadPair} {d : ℤ}
    (hα : α * pconjHom α = -((d : QuadPair) ^ 2)) {m : ℕ} (hm : 4 < m) :
    ((c0Poly α d m) ^ 4).coeff 0 = ((-12 * d ^ 4 : ℤ) : QuadPair) := by
  have h := c0Poly_even_central hα (s := 2) (by omega : 2 * 2 < m)
  rw [show 2 * 2 = 4 by rfl] at h
  have hc42 : Nat.choose 4 2 = 6 := by decide
  have hc21 : Nat.choose 2 1 = 2 := by decide
  rw [h, oneSubSq_pow_coeff, ite_eq_left ⟨1, rfl⟩, show 2 / 2 = 1 by rfl, hc42, hc21]
  push_cast
  ring

/-- **`C0-blind` search-free quartic steering identity**:
for `P_sf(X) = c (1 + X - X^2) + a X^5` with `a ā = -ν₀` and `c c̄ = ν₀`,
the self-conjugate quartic norm square `R(X) = P_sf(X)^2 P̄_sf(X⁻¹)^2` has `[X^0] R(X) = 0`. -/
def searchFreeInner (a c : QuadPair) : ConjugateLaurent :=
  single 0 c + single 1 c + single 2 (-c) + single 5 a

theorem coeff_mul_conjRev_zero (q : ConjugateLaurent) :
    (q * conjRev q).coeff 0 = ∑ j ∈ q.coeff.support, q.coeff j * pconjHom (q.coeff j) := by
  rw [coeff_mul_apply_left, Finsupp.sum]
  refine sum_congr rfl fun j _ => ?_
  rw [add_zero, coeff_conjRev, neg_neg]

theorem searchFree_quartic_central_zero {a c ν₀ : QuadPair}
    (ha : a * pconjHom a = -ν₀) (hc : c * pconjHom c = ν₀) :
    ((searchFreeInner a c ^ 2) * conjRev (searchFreeInner a c ^ 2)).coeff 0 = 0 := by
  let q := searchFreeInner a c ^ 2
  have hsq : q =
      single 0 (c ^ 2) + single 1 (2 * c ^ 2) + single 2 (-(c ^ 2)) +
      single 3 (-(2 * c ^ 2)) + single 4 (c ^ 2) +
      single 5 (2 * a * c) + single 6 (2 * a * c) + single 7 (-(2 * a * c)) +
      single 10 (a ^ 2) := by
    change searchFreeInner a c ^ 2 = _
    unfold searchFreeInner
    rw [sq, add_mul, add_mul, add_mul, mul_add, mul_add, mul_add,
      mul_add, mul_add, mul_add, mul_add, mul_add, mul_add, mul_add, mul_add, mul_add]
    simp only [single_mul_single]
    norm_num
    simp only [map_ofNat]
    ring
  let S : Finset ℤ := {0, 1, 2, 3, 4, 5, 6, 7, 10}
  have hsupp : q.coeff.support ⊆ S := by
    intro j hj
    rw [Finsupp.mem_support_iff, hsq] at hj
    simp only [coeff_add_apply, coeff_single_apply] at hj
    by_contra hnot
    simp only [S, mem_insert, mem_singleton, not_or] at hnot
    rcases hnot with ⟨h0, h1, h2, h3, h4, h5, h6, h7, h10⟩
    rw [ite_eq_right (Ne.symm h0), ite_eq_right (Ne.symm h1), ite_eq_right (Ne.symm h2),
      ite_eq_right (Ne.symm h3), ite_eq_right (Ne.symm h4), ite_eq_right (Ne.symm h5),
      ite_eq_right (Ne.symm h6), ite_eq_right (Ne.symm h7), ite_eq_right (Ne.symm h10)] at hj
    exact hj (by simp)
  have hsum_eq : (q * conjRev q).coeff 0 = ∑ j ∈ S, q.coeff j * pconjHom (q.coeff j) := by
    rw [coeff_mul_conjRev_zero]
    refine sum_subset hsupp fun j _ hjnot => ?_
    rw [Finsupp.notMem_support_iff.mp hjnot, zero_mul]
  change (q * conjRev q).coeff 0 = 0
  rw [hsum_eq]
  have heval : ∀ j : ℤ, q.coeff j =
      (if 0 = j then c ^ 2 else 0) + (if 1 = j then 2 * c ^ 2 else 0) +
      (if 2 = j then -(c ^ 2) else 0) + (if 3 = j then -(2 * c ^ 2) else 0) +
      (if 4 = j then c ^ 2 else 0) + (if 5 = j then 2 * a * c else 0) +
      (if 6 = j then 2 * a * c else 0) + (if 7 = j then -(2 * a * c) else 0) +
      (if 10 = j then a ^ 2 else 0) := fun j => by
    rw [hsq]; simp only [coeff_add_apply, coeff_single_apply]
  dsimp [S]
  repeat rw [sum_insert (by decide)]
  rw [sum_singleton]
  simp only [heval]
  norm_num
  have ha1 : a.1 * a.2 = -ν₀.1 := congrArg Prod.fst ha
  have hc1 : c.1 * c.2 = ν₀.1 := congrArg Prod.fst hc
  have ha2 : a.2 * a.1 = -ν₀.2 := congrArg Prod.snd ha
  have hc2 : c.2 * c.1 = ν₀.2 := congrArg Prod.snd hc
  ext <;> dsimp
  · calc _ = 11 * (c.1 * c.2) ^ 2 + 12 * (a.1 * a.2) * (c.1 * c.2) + (a.1 * a.2) ^ 2 := by ring
      _ = 0 := by rw [ha1, hc1]; ring
  · calc _ = 11 * (c.2 * c.1) ^ 2 + 12 * (a.2 * a.1) * (c.2 * c.1) + (a.2 * a.1) ^ 2 := by ring
      _ = 0 := by rw [ha2, hc2]; ring

/-- Opposite-norm field witness `α ∈ ℤ[ω]` of norm `-d^2` (`d ≥ 1`). -/
structure OppositeNormData {x : ℝ} {D : QuadraticUnitData x} (O : QuadraticOrderData D) where
  α : QuadPair
  d : ℕ
  one_le_d : 1 ≤ d
  alpha_inOrder : InOrder O.τ O.ω α
  alpha_norm : α * pconjHom α = -(((d : ℤ) : QuadPair) ^ 2)

namespace OppositeNormData

variable {x : ℝ} {D : QuadraticUnitData x} {O : QuadraticOrderData D}

theorem c0Poly_explicit (W : OppositeNormData O) (m : ℕ) :
    c0Poly W.α (W.d : ℤ) m =
      (single 1 W.α + single (-1) (pconjHom W.α)) +
      (single (m : ℤ) ((W.d : ℤ) : QuadPair) + single (-(m : ℤ)) ((W.d : ℤ) : QuadPair)) := by
  unfold c0Poly
  rw [map_add, substPow_single, substPow_single, mul_one, mul_neg_one]

theorem c0Poly_integral (W : OppositeNormData O) (m : ℕ) :
    IntegralCoeffs O.τ O.ω (c0Poly W.α (W.d : ℤ) m) := by
  have hd : InOrder O.τ O.ω ((W.d : ℤ) : QuadPair) := InOrder.intCast _ _ _
  rw [W.c0Poly_explicit]
  exact ((IntegralCoeffs.single 1 W.alpha_inOrder).add
    (IntegralCoeffs.single (-1) W.alpha_inOrder.pconj)).add
    ((IntegralCoeffs.single _ hd).add (IntegralCoeffs.single _ hd))

theorem c0Poly_lead (W : OppositeNormData O) {m : ℕ} (hm : 2 ≤ m) :
    ((c0Poly W.α (W.d : ℤ) m).coeff (m : ℤ)).1 = (W.d : ℝ) ∧
    ∀ j : ℤ, (m : ℤ) < j → (c0Poly W.α (W.d : ℤ) m).coeff j = 0 := by
  rw [W.c0Poly_explicit]
  constructor
  · simp only [coeff_add_apply, coeff_single_apply]
    rw [ite_eq_right (by omega : (1 : ℤ) ≠ (m : ℤ)),
      ite_eq_right (by omega : (-1 : ℤ) ≠ (m : ℤ)),
      ite_true,
      ite_eq_right (by omega : -(m : ℤ) ≠ (m : ℤ))]
    dsimp; push_cast; ring
  · intro j hj
    simp only [coeff_add_apply, coeff_single_apply]
    rw [ite_eq_right (by omega : (1 : ℤ) ≠ j),
      ite_eq_right (by omega : (-1 : ℤ) ≠ j),
      ite_eq_right (by omega : (m : ℤ) ≠ j),
      ite_eq_right (by omega : -(m : ℤ) ≠ j)]
    simp

/-- **Unsteered C0 discrepancy (`q = 1`, `N ≥ 2`)**: `D_N(x; b) > 3/4 - 13/(16N)`. -/
theorem unsteered_discrepancy (W : OppositeNormData O) {N : ℕ} (hN : 2 ≤ N) :
    ∃ b : ℕ, 2 ≤ b ∧ (3 : ℝ) / 4 - 13 / (16 * (N : ℝ)) < radixDiscrepancy b x N := by
  let p := c0Poly W.α (W.d : ℤ) N
  let H := max 1 (l1First p)
  have hNpos : (0 : ℝ) < N := by exact_mod_cast (show 0 < N by omega)
  have hd_pos : (0 : ℝ) < W.d := by exact_mod_cast W.one_le_d
  obtain ⟨hlead_eq, htop⟩ := W.c0Poly_lead hN
  have hlead : 0 < (p.coeff (N : ℤ)).1 := by rw [hlead_eq]; exact hd_pos
  let ε : ℝ := 1 / (32 * (N : ℝ))
  have hε0 : 0 < ε := by unfold ε; positivity
  have h2ε1 : 2 * ε ≤ 1 := by
    unfold ε
    rw [show 2 * (1 / (32 * (N : ℝ))) = 1 / (16 * (N : ℝ)) by ring, div_le_one (by positivity)]
    have : (1 : ℝ) ≤ N := by exact_mod_cast (show 1 ≤ N by omega)
    linarith
  let k₁ := scale D (l1First p + 2) (p.coeff (N : ℤ)).1
  let k₂ := scale D (|x - D.xbar| * ((D.A : ℝ) * 1 * H) ^ N) ε
  let k := max k₁ k₂
  have hk₁ := scale_spec D (l1First p + 2) (ε := (p.coeff (N : ℤ)).1) hlead
  have hk₂ := scale_spec D (|x - D.xbar| * ((D.A : ℝ) * 1 * H) ^ N) (ε := ε) hε0
  have hk_pos : 1 ≤ k := hk₁.1.trans (le_max_left _ _)
  have hu1 : 1 < D.u ^ k := one_lt_pow₀ D.one_lt_u (by omega)
  have hdom : (l1First p + 2) / (p.coeff (N : ℤ)).1 ≤ D.u ^ k := by
    have hlt := (div_lt_iff₀ (pow_pos (unit_pos D) k₁)).mp hk₁.2
    rw [mul_comm] at hlt
    rw [div_le_iff₀ hlead]
    refine hlt.le.trans (mul_le_mul_of_nonneg_right ?_ hlead.le)
    exact pow_le_pow_right₀ D.one_lt_u.le (le_max_left _ _)
  have herr_k : |x - D.xbar| * ((D.A : ℝ) * 1 * H) ^ N / D.u ^ k < ε := by
    refine lt_of_le_of_lt ?_ hk₂.2
    refine div_le_div_of_nonneg_left (by positivity) (pow_pos (unit_pos D) k₂) ?_
    exact pow_le_pow_right₀ D.one_lt_u.le (le_max_right _ _)
  obtain ⟨B, hB⟩ := O.eval_int (c0Poly_conjReflected W.α (W.d : ℤ) N) (W.c0Poly_integral N) k
  have hB2 : (2 : ℝ) ≤ (B : ℝ) := hB ▸ evalFirst_ge_two (by omega) hlead htop hu1 hdom
  have hB2_int : (2 : ℤ) ≤ B := by exact_mod_cast hB2
  let b : ℕ := D.A * 1 * B.toNat
  have hb2 : 2 ≤ b := by
    have : 2 ≤ B.toNat := by omega
    simpa [b] using this.trans (Nat.le_mul_of_pos_left _ D.one_le_A)
  have hb_cast : (b : ℝ) = (D.A : ℝ) * ((1 : ℕ) : ℝ) *
      evalFirst (D.u ^ k) (pow_ne_zero _ (unit_pos D).ne') p := by
    have hBn : ((B.toNat : ℕ) : ℤ) = B := Int.toNat_of_nonneg (by omega)
    have hBr : ((B.toNat : ℕ) : ℝ) = (B : ℝ) := by exact_mod_cast hBn
    change ((D.A * 1 * B.toNat : ℕ) : ℝ) = _
    rw [Nat.cast_mul, Nat.cast_mul, hBr, hB]
  refine ⟨b, hb2, (unsteered_margin_ge hN).trans_lt ?_⟩
  rw [show (1 : ℝ) / (16 * (N : ℝ)) = 2 * ε by unfold ε; ring]
  refine strict_circular_discrepancy (filter_subset _ _) (nonMultFour_nonempty hN) hε0 h2ε1 ?_
  intro i hi
  obtain ⟨hi1, hiN, h4⟩ := mem_nonMultFour hi
  obtain ⟨M, c₀, hc₀, hexp⟩ := O.conjugate_trace_expansion
    (c0Poly_conjReflected W.α (W.d : ℤ) N) (W.c0Poly_integral N) hi1 (q := 1) hb_cast
  have hc0_zero : (c₀ : ℝ) = 0 := by
    rw [← hc₀, c0Poly_central_zero_of_not_dvd W.alpha_norm hiN h4]; rfl
  refine ⟨M, ?_⟩
  rw [hexp, hc0_zero]
  simp only [mul_zero, zero_mul, add_zero, add_sub_cancel_left]
  exact (abs_conjugate_error_le D (le_max_left _ _) (le_max_right _ _) le_rfl hi1 hiN).trans_lt
    (by simpa [H, p] using herr_k)

/-- **Conditional-steered C0 discrepancy (`N ≥ 5`)**: given `q ≥ 1` steering
`-12 d^4 A^4 x q^4` into `(0, 1/(32N))`, emits `b ≥ 2` with `D_N(x; b) > 3/4 + 1/(8N)`. -/
theorem conditional_steered_discrepancy (W : OppositeNormData O) {N q : ℕ} (hN : 5 ≤ N) (hq : 1 ≤ q)
    (hsteer : 0 < Int.fract (-12 * (W.d : ℝ) ^ 4 * (D.A : ℝ) ^ 4 * x * (q : ℝ) ^ 4) ∧
      Int.fract (-12 * (W.d : ℝ) ^ 4 * (D.A : ℝ) ^ 4 * x * (q : ℝ) ^ 4) < 1 / (32 * (N : ℝ))) :
    ∃ b : ℕ, 2 ≤ b ∧ (3 : ℝ) / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy b x N := by
  let p := c0Poly W.α (W.d : ℤ) N
  let H := max 1 (l1First p)
  have hNpos : (0 : ℝ) < N := by exact_mod_cast (show 0 < N by omega)
  have hd_pos : (0 : ℝ) < W.d := by exact_mod_cast W.one_le_d
  obtain ⟨hlead_eq, htop⟩ := W.c0Poly_lead (by omega : 2 ≤ N)
  have hlead : 0 < (p.coeff (N : ℤ)).1 := by rw [hlead_eq]; exact hd_pos
  let ε : ℝ := 1 / (32 * (N : ℝ))
  have hε0 : 0 < ε := by unfold ε; positivity
  have hr0 : 0 < 2 * ε := by positivity
  have h2r1 : 2 * (2 * ε) ≤ 1 := by
    unfold ε
    rw [show 2 * (2 * (1 / (32 * (N : ℝ)))) = 1 / (8 * (N : ℝ)) by ring,
      div_le_one (by positivity)]
    have : (1 : ℝ) ≤ N := by exact_mod_cast (show 1 ≤ N by omega)
    linarith
  let k₁ := scale D (l1First p + 2) (p.coeff (N : ℤ)).1
  let k₂ := scale D (|x - D.xbar| * ((D.A : ℝ) * (q : ℝ) * H) ^ N) ε
  let k := max k₁ k₂
  have hk₁ := scale_spec D (l1First p + 2) (ε := (p.coeff (N : ℤ)).1) hlead
  have hk₂ := scale_spec D (|x - D.xbar| * ((D.A : ℝ) * (q : ℝ) * H) ^ N) (ε := ε) hε0
  have hk_pos : 1 ≤ k := hk₁.1.trans (le_max_left _ _)
  have hu1 : 1 < D.u ^ k := one_lt_pow₀ D.one_lt_u (by omega)
  have hdom : (l1First p + 2) / (p.coeff (N : ℤ)).1 ≤ D.u ^ k := by
    have hlt := (div_lt_iff₀ (pow_pos (unit_pos D) k₁)).mp hk₁.2
    rw [mul_comm] at hlt
    rw [div_le_iff₀ hlead]
    refine hlt.le.trans (mul_le_mul_of_nonneg_right ?_ hlead.le)
    exact pow_le_pow_right₀ D.one_lt_u.le (le_max_left _ _)
  have herr_k : |x - D.xbar| * ((D.A : ℝ) * (q : ℝ) * H) ^ N / D.u ^ k < ε := by
    refine lt_of_le_of_lt ?_ hk₂.2
    refine div_le_div_of_nonneg_left (by positivity) (pow_pos (unit_pos D) k₂) ?_
    exact pow_le_pow_right₀ D.one_lt_u.le (le_max_right _ _)
  obtain ⟨B, hB⟩ := O.eval_int (c0Poly_conjReflected W.α (W.d : ℤ) N) (W.c0Poly_integral N) k
  have hB2 : (2 : ℝ) ≤ (B : ℝ) := hB ▸ evalFirst_ge_two (by omega) hlead htop hu1 hdom
  have hB2_int : (2 : ℤ) ≤ B := by exact_mod_cast hB2
  let b : ℕ := D.A * q * B.toNat
  have hb2 : 2 ≤ b := by
    have hAq : 1 ≤ D.A * q := Nat.mul_pos D.one_le_A hq
    have : 2 ≤ B.toNat := by omega
    exact this.trans (Nat.le_mul_of_pos_left _ hAq)
  have hb_cast : (b : ℝ) = (D.A : ℝ) * (q : ℝ) *
      evalFirst (D.u ^ k) (pow_ne_zero _ (unit_pos D).ne') (c0Poly W.α (W.d : ℤ) N) := by
    have hBn : ((B.toNat : ℕ) : ℤ) = B := Int.toNat_of_nonneg (by omega)
    have hBr : ((B.toNat : ℕ) : ℝ) = (B : ℝ) := by exact_mod_cast hBn
    change ((D.A * q * B.toNat : ℕ) : ℝ) = _
    rw [Nat.cast_mul, Nat.cast_mul, hBr, hB]
  refine ⟨b, hb2, (steered_margin_ge hN).trans_lt ?_⟩
  rw [show (1 : ℝ) / (8 * (N : ℝ)) = 2 * (2 * ε) by unfold ε; ring]
  refine strict_circular_discrepancy (steeredHits_subset hN) ⟨4, mem_insert_self _ _⟩ hr0 h2r1 ?_
  intro i hi
  rcases mem_insert.mp hi with rfl | hi'
  · obtain ⟨M, c₀, hc₀, hexp⟩ := O.conjugate_trace_expansion
      (c0Poly_conjReflected W.α (W.d : ℤ) N) (W.c0Poly_integral N) (by decide : 1 ≤ 4) hb_cast
    have hc4 : (c₀ : ℝ) = -12 * (W.d : ℝ) ^ 4 := by
      have h := congrArg Prod.fst (c0Poly_central_four W.alpha_norm (by omega : 4 < N))
      rw [hc₀] at h
      simpa using h
    let y := -12 * (W.d : ℝ) ^ 4 * (D.A : ℝ) ^ 4 * x * (q : ℝ) ^ 4
    refine ⟨M + ⌊y⌋, ?_⟩
    have hy : ((D.A : ℝ) * (q : ℝ)) ^ 4 * (c₀ : ℝ) * x - (⌊y⌋ : ℝ) = Int.fract y := by
      rw [hc4]
      have hf := Int.floor_add_fract y
      unfold y at hf ⊢
      linarith
    have herr4 := (abs_conjugate_error_le D (le_max_left _ _) (le_max_right _ _) hq
      (by decide : 1 ≤ 4) hN).trans_lt herr_k
    rw [hexp, Int.cast_add]
    have hsplit : (M : ℝ) + ((D.A : ℝ) * (q : ℝ)) ^ 4 * (c₀ : ℝ) * x +
        ((D.A : ℝ) * (q : ℝ)) ^ 4 * (x - D.xbar) * negTail (D.u ^ k) (p ^ 4) -
        ((M : ℝ) + (⌊y⌋ : ℝ)) =
        (((D.A : ℝ) * (q : ℝ)) ^ 4 * (c₀ : ℝ) * x - (⌊y⌋ : ℝ)) +
        ((D.A : ℝ) * (q : ℝ)) ^ 4 * (x - D.xbar) * negTail (D.u ^ k) (p ^ 4) := by ring
    rw [hsplit, hy]
    refine (abs_add_le _ _).trans_lt ?_
    rw [abs_of_pos hsteer.1]
    have hs2 : Int.fract y < ε := hsteer.2
    linarith
  · obtain ⟨hi1, hiN, h4⟩ := mem_nonMultFour hi'
    obtain ⟨M, c₀, hc₀, hexp⟩ := O.conjugate_trace_expansion
      (c0Poly_conjReflected W.α (W.d : ℤ) N) (W.c0Poly_integral N) hi1 hb_cast
    have hc0_zero : (c₀ : ℝ) = 0 := by
      rw [← hc₀, c0Poly_central_zero_of_not_dvd W.alpha_norm hiN h4]; rfl
    refine ⟨M, ?_⟩
    rw [hexp, hc0_zero]
    simp only [mul_zero, zero_mul, add_zero, add_sub_cancel_left]
    have herr := (abs_conjugate_error_le D (le_max_left _ _) (le_max_right _ _) hq hi1 hiN).trans_lt
      herr_k
    linarith

end OppositeNormData

/-! ## 5. C1 — Norm `(-2)` autocorrelation (`√3` and general fields) -/

/-- The C1 three-term polynomial `g(Y) = 1 + t Y + h Y^2` over paired field embeddings. -/
def c1G (t h : QuadPair) : ConjugateLaurent :=
  single 0 1 + single 1 t + single 2 h

/-- **Exact norm-`(-2)` autocorrelation identity**:
for `t t̄ = -2` and `h = -t / t̄` (equivalently `t + h t̄ = 0` and `h h̄ = 1`),
`g(Y) ḡ(Y⁻¹) = h Y^2 + h̄ Y⁻^2`. -/
theorem c1G_autocorrelation {t h : QuadPair}
    (ht : t * pconjHom t = (-2 : QuadPair))
    (hh_lag : t + h * pconjHom t = 0)
    (hh_norm : h * pconjHom h = 1) :
    c1G t h * conjRev (c1G t h) = single 2 h + single (-2) (pconjHom h) := by
  have hh_lag_bar : pconjHom t + t * pconjHom h = 0 := by
    have h' := congrArg pconjHom hh_lag
    rw [map_add, map_mul, pconjHom_idem, map_zero, mul_comm] at h'
    exact h'
  unfold c1G
  rw [map_add, map_add, conjRev_single, conjRev_single, conjRev_single, neg_zero, map_one]
  rw [add_mul, add_mul, mul_add, mul_add, mul_add, mul_add, mul_add, mul_add]
  simp only [single_mul_single]
  rw [zero_add, zero_add, zero_add, add_zero, add_neg_cancel,
    show (1 : ℤ) + -2 = -1 by decide, add_zero,
    show (2 : ℤ) + -1 = 1 by decide, add_neg_cancel]
  have hgroup :
      single (0 : ℤ) (1 * 1) + single (-1) (1 * pconjHom t) + single (-2) (1 * pconjHom h) +
      (single 1 (t * 1) + single 0 (t * pconjHom t) + single (-1) (t * pconjHom h)) +
      (single 2 (h * 1) + single 1 (h * pconjHom t) + single 0 (h * pconjHom h)) =
      single 2 (h * 1) + single (-2) (1 * pconjHom h) +
      (single 1 (t * 1) + single 1 (h * pconjHom t)) +
      (single 0 (1 * 1) + (single 0 (t * pconjHom t) + single 0 (h * pconjHom h))) +
      (single (-1) (1 * pconjHom t) + single (-1) (t * pconjHom h)) := by abel
  rw [hgroup]
  simp only [mul_one, one_mul]
  rw [← single_add, hh_lag, single_zero]
  rw [← single_add, ← single_add, ht, hh_norm]
  have h0 : (1 : QuadPair) + (-2 + 1) = 0 := by norm_num
  rw [h0, single_zero]
  rw [← single_add, hh_lag_bar, single_zero]
  abel

/-- Variant accepting `h = (-t.1 / t.2, -t.2 / t.1)` directly from `t.1 * t.2 = -2`. -/
theorem c1G_autocorrelation_of_div {t : QuadPair} (ht : t.1 * t.2 = -2) :
    let h : QuadPair := (-t.1 / t.2, -t.2 / t.1)
    c1G t h * conjRev (c1G t h) = single 2 h + single (-2) (pconjHom h) := by
  intro h
  have ht1 : t.1 ≠ 0 := fun h0 => by rw [h0, zero_mul] at ht; norm_num at ht
  have ht2 : t.2 ≠ 0 := fun h0 => by rw [h0, mul_zero] at ht; norm_num at ht
  refine c1G_autocorrelation ?_ ?_ ?_
  · ext <;> dsimp
    · exact ht
    · linarith
  · ext <;> dsimp [h] <;> field_simp <;> ring
  · ext <;> dsimp [h] <;> field_simp

/-- The C1 outer polynomial `P(Z) = d (Z g(Z^m) + Z⁻¹ ḡ(Z⁻^m))`. -/
def c1Poly (t h : QuadPair) (d : ℤ) (m : ℕ) : ConjugateLaurent :=
  single 0 (d : QuadPair) *
    (single 1 1 * substPow (m : ℤ) (c1G t h) +
      single (-1) 1 * substPow (m : ℤ) (conjRev (c1G t h)))

theorem c1Poly_conjReflected (t h : QuadPair) (d : ℤ) (m : ℕ) :
    ConjReflected (c1Poly t h d m) := by
  rw [conjReflected_iff]
  unfold c1Poly
  rw [map_mul, conjRev_single, neg_zero, pconjHom_intCast, map_add, map_mul, map_mul,
    conjRev_single, conjRev_single, conjRev_substPow, conjRev_substPow, conjRev_idem,
    neg_neg, map_one, add_comm]

theorem autoTwo_pow_coeff_zero {h : QuadPair} (hh : h * pconjHom h = 1) (s : ℕ) :
    ((single 2 h + single (-2) (pconjHom h)) ^ s).coeff 0 =
      if Even s then ((s.choose (s / 2) : ℕ) : QuadPair) else 0 := by
  rw [add_pow, coeff_sum_apply]
  have hterm : ∀ r ∈ range (s + 1),
      (((single 2 h) ^ r * (single (-2) (pconjHom h)) ^ (s - r) *
        ((s.choose r : ℕ) : ConjugateLaurent)).coeff 0) =
      if 2 * r = s then ((s.choose r : ℕ) : QuadPair) * (h ^ r * (pconjHom h) ^ (s - r))
      else 0 := by
    intro r hr
    have hrs : r ≤ s := Nat.lt_succ_iff.mp (mem_range.mp hr)
    have hcast : ((s.choose r : ℕ) : ConjugateLaurent) = single 0 ((s.choose r : ℕ) : QuadPair) :=
      rfl
    rw [single_pow, single_pow, hcast, single_mul_single, single_mul_single, add_zero,
      coeff_single_apply]
    by_cases h2r : 2 * r = s
    · rw [ite_eq_left (show (r : ℤ) * 2 + ((s - r : ℕ) : ℤ) * (-2) = 0 by omega),
        ite_eq_left h2r]
      ring
    · have hne : (r : ℤ) * 2 + ((s - r : ℕ) : ℤ) * (-2) ≠ 0 := by omega
      rw [ite_eq_right hne, ite_eq_right h2r]
  rw [sum_congr rfl hterm]
  by_cases hs : Even s
  · rw [ite_eq_left hs]
    obtain ⟨q, rfl⟩ := hs
    rw [show q + q = 2 * q by omega, Nat.mul_div_right _ (by decide)]
    rw [sum_eq_single q]
    · rw [ite_eq_left rfl, show 2 * q - q = q by omega, ← mul_pow, hh, one_pow, mul_one]
    · intro r _ hrq
      have hne : 2 * r ≠ 2 * q := by omega
      exact ite_eq_right_iff.mpr fun h => (hne h).elim
    · intro hq; exact (hq (mem_range.mpr (by omega))).elim
  · rw [ite_eq_right hs, sum_eq_zero]
    intro r _
    have hne : 2 * r ≠ s := fun h2r => hs ⟨r, by omega⟩
    exact ite_eq_right_iff.mpr fun h => (hne h).elim

private lemma c1_outer_term_pow (Q : ConjugateLaurent) (e m : ℤ) (a : ℕ) :
    (single e (1 : QuadPair) * substPow m Q) ^ a =
      single ((a : ℤ) * e) 1 * substPow m (Q ^ a) := by
  induction a with
  | zero => rw [pow_zero, pow_zero, map_one, mul_one, Nat.cast_zero, zero_mul, one_def]
  | succ a ih =>
    rw [pow_succ, pow_succ, ih, map_mul]
    calc
      (single ((a : ℤ) * e) (1 : QuadPair) * substPow m (Q ^ a)) *
          (single e 1 * substPow m Q)
        = (single ((a : ℤ) * e) 1 * single e 1) *
            (substPow m (Q ^ a) * substPow m Q) := by ring
      _ = single (((a + 1 : ℕ) : ℤ) * e) 1 * (substPow m (Q ^ a) * substPow m Q) := by
          rw [single_mul_single, one_mul]
          congr 2
          push_cast; ring

/-- Odd powers below `m` vanish at `[Z^0]` in C1 by separate balance. -/
theorem c1Poly_odd_central_zero (t h : QuadPair) (d : ℤ) {m i : ℕ}
    (him : i < m) (hodd : ¬ Even i) :
    ((c1Poly t h d m) ^ i).coeff 0 = 0 := by
  unfold c1Poly
  rw [mul_pow, add_pow, mul_sum, coeff_sum_apply]
  refine sum_eq_zero fun a ha => ?_
  have hai : a ≤ i := Nat.lt_succ_iff.mp (mem_range.mp ha)
  have hd_cast : (single (0 : ℤ) (d : QuadPair)) ^ i = single 0 ((d : QuadPair) ^ i) := by
    rw [single_pow, mul_zero]
  have hc_cast : ((i.choose a : ℕ) : ConjugateLaurent) = single 0 ((i.choose a : ℕ) : QuadPair) :=
    rfl
  rw [c1_outer_term_pow, c1_outer_term_pow, hd_cast, hc_cast]
  have hprod : single 0 ((d : QuadPair) ^ i) *
      (single ((a : ℤ) * 1) 1 * substPow (m : ℤ) (c1G t h ^ a) *
        (single (((i - a : ℕ) : ℤ) * (-1)) 1 * substPow (m : ℤ) (conjRev (c1G t h) ^ (i - a))) *
        single 0 ((i.choose a : ℕ) : QuadPair)) =
      single (2 * (a : ℤ) - (i : ℤ))
        ((d : QuadPair) ^ i * ((i.choose a : ℕ) : QuadPair)) *
        substPow (m : ℤ) (c1G t h ^ a * conjRev (c1G t h) ^ (i - a)) := by
    calc
      single 0 ((d : QuadPair) ^ i) *
          (single ((a : ℤ) * 1) 1 * substPow (m : ℤ) (c1G t h ^ a) *
            (single (((i - a : ℕ) : ℤ) * (-1)) 1 *
              substPow (m : ℤ) (conjRev (c1G t h) ^ (i - a))) *
            single 0 ((i.choose a : ℕ) : QuadPair))
        = (single 0 ((d : QuadPair) ^ i) * single ((a : ℤ) * 1) 1 *
            single (((i - a : ℕ) : ℤ) * (-1)) 1 *
            single 0 ((i.choose a : ℕ) : QuadPair)) *
            (substPow (m : ℤ) (c1G t h ^ a) *
              substPow (m : ℤ) (conjRev (c1G t h) ^ (i - a))) := by ring
      _ = _ := by
          simp only [single_mul_single, ← map_mul]
          have hexp : 0 + (a : ℤ) * 1 + ((i - a : ℕ) : ℤ) * (-1) + 0 =
              2 * (a : ℤ) - (i : ℤ) := by omega
          have hval : (d : QuadPair) ^ i * 1 * 1 * ((i.choose a : ℕ) : QuadPair) =
              (d : QuadPair) ^ i * ((i.choose a : ℕ) : QuadPair) := by ring
          rw [hexp, hval]
  rw [hprod, coeff_single_mul_substPow_zero
    (abs_lt.mpr ⟨by omega, by omega⟩ : |2 * (a : ℤ) - (i : ℤ)| < (m : ℤ))]
  have hne : 2 * (a : ℤ) - (i : ℤ) ≠ 0 := fun h2a => hodd ⟨a, by omega⟩
  exact ite_eq_right_iff.mpr fun h0 => (hne h0).elim

/-- **Exact C1 even constant-term theorem**:
`[Z^0] P^{2s} = d^{2s} C(2s, s) [Y^0] (h Y^2 + h̄ Y⁻^2)^s`. -/
theorem c1Poly_even_central {t h : QuadPair}
    (ht : t * pconjHom t = (-2 : QuadPair))
    (hh_lag : t + h * pconjHom t = 0)
    (hh_norm : h * pconjHom h = 1)
    (d : ℤ) {m s : ℕ} (hsm : 2 * s < m) :
    ((c1Poly t h d m) ^ (2 * s)).coeff 0 =
      (d : QuadPair) ^ (2 * s) * (((2 * s).choose s : ℕ) : QuadPair) *
        ((single 2 h + single (-2) (pconjHom h)) ^ s).coeff 0 := by
  unfold c1Poly
  rw [mul_pow, add_pow, mul_sum, coeff_sum_apply]
  have hd_cast : (single (0 : ℤ) (d : QuadPair)) ^ (2 * s) = single 0 ((d : QuadPair) ^ (2 * s)) :=
    by rw [single_pow, mul_zero]
  rw [sum_eq_single s]
  · have hc_cast : (((2 * s).choose s : ℕ) : ConjugateLaurent) =
        single 0 (((2 * s).choose s : ℕ) : QuadPair) := rfl
    rw [c1_outer_term_pow, c1_outer_term_pow, hd_cast, hc_cast, show 2 * s - s = s by omega]
    have hprod : single 0 ((d : QuadPair) ^ (2 * s)) *
        (single ((s : ℤ) * 1) 1 * substPow (m : ℤ) (c1G t h ^ s) *
          (single ((s : ℤ) * (-1)) 1 * substPow (m : ℤ) (conjRev (c1G t h) ^ s)) *
          single 0 (((2 * s).choose s : ℕ) : QuadPair)) =
        single 0 ((d : QuadPair) ^ (2 * s) * (((2 * s).choose s : ℕ) : QuadPair)) *
          substPow (m : ℤ) ((c1G t h * conjRev (c1G t h)) ^ s) := by
      rw [mul_pow]
      calc
        single 0 ((d : QuadPair) ^ (2 * s)) *
            (single ((s : ℤ) * 1) 1 * substPow (m : ℤ) (c1G t h ^ s) *
              (single ((s : ℤ) * (-1)) 1 * substPow (m : ℤ) (conjRev (c1G t h) ^ s)) *
              single 0 (((2 * s).choose s : ℕ) : QuadPair))
          = (single 0 ((d : QuadPair) ^ (2 * s)) * single ((s : ℤ) * 1) 1 *
              single ((s : ℤ) * (-1)) 1 * single 0 (((2 * s).choose s : ℕ) : QuadPair)) *
              (substPow (m : ℤ) (c1G t h ^ s) * substPow (m : ℤ) (conjRev (c1G t h) ^ s)) := by
                ring
        _ = _ := by
            simp only [single_mul_single, ← map_mul]
            congr 2 <;> ring
    rw [hprod, coeff_single_mul_substPow_zero (by simp; omega : |(0 : ℤ)| < (m : ℤ)),
      ite_eq_left rfl, c1G_autocorrelation ht hh_lag hh_norm]
  · intro a ha has
    have hai : a ≤ 2 * s := Nat.lt_succ_iff.mp (mem_range.mp ha)
    have hc_cast : (((2 * s).choose a : ℕ) : ConjugateLaurent) =
        single 0 (((2 * s).choose a : ℕ) : QuadPair) := rfl
    rw [c1_outer_term_pow, c1_outer_term_pow, hd_cast, hc_cast]
    have hprod : single 0 ((d : QuadPair) ^ (2 * s)) *
        (single ((a : ℤ) * 1) 1 * substPow (m : ℤ) (c1G t h ^ a) *
          (single (((2 * s - a : ℕ) : ℤ) * (-1)) 1 *
            substPow (m : ℤ) (conjRev (c1G t h) ^ (2 * s - a))) *
          single 0 (((2 * s).choose a : ℕ) : QuadPair)) =
        single (2 * (a : ℤ) - 2 * (s : ℤ))
          ((d : QuadPair) ^ (2 * s) * (((2 * s).choose a : ℕ) : QuadPair)) *
          substPow (m : ℤ) (c1G t h ^ a * conjRev (c1G t h) ^ (2 * s - a)) := by
      calc
        single 0 ((d : QuadPair) ^ (2 * s)) *
            (single ((a : ℤ) * 1) 1 * substPow (m : ℤ) (c1G t h ^ a) *
              (single (((2 * s - a : ℕ) : ℤ) * (-1)) 1 *
                substPow (m : ℤ) (conjRev (c1G t h) ^ (2 * s - a))) *
              single 0 (((2 * s).choose a : ℕ) : QuadPair))
          = (single 0 ((d : QuadPair) ^ (2 * s)) * single ((a : ℤ) * 1) 1 *
              single (((2 * s - a : ℕ) : ℤ) * (-1)) 1 *
              single 0 (((2 * s).choose a : ℕ) : QuadPair)) *
              (substPow (m : ℤ) (c1G t h ^ a) *
                substPow (m : ℤ) (conjRev (c1G t h) ^ (2 * s - a))) := by ring
        _ = _ := by
            simp only [single_mul_single, ← map_mul]
            have hexp : 0 + (a : ℤ) * 1 + ((2 * s - a : ℕ) : ℤ) * (-1) + 0 =
                2 * (a : ℤ) - 2 * (s : ℤ) := by omega
            have hval : (d : QuadPair) ^ (2 * s) * 1 * 1 * (((2 * s).choose a : ℕ) : QuadPair) =
                (d : QuadPair) ^ (2 * s) * (((2 * s).choose a : ℕ) : QuadPair) := by ring
            rw [hexp, hval]
    rw [hprod, coeff_single_mul_substPow_zero
      (abs_lt.mpr ⟨by omega, by omega⟩ : |2 * (a : ℤ) - 2 * (s : ℤ)| < (m : ℤ))]
    have hne : 2 * (a : ℤ) - 2 * (s : ℤ) ≠ 0 := by omega
    exact ite_eq_right_iff.mpr fun h0 => (hne h0).elim
  · intro hs; exact (hs (mem_range.mpr (by omega))).elim

/-- Vanishing of `[Z^0] P^i` across all `0 ≤ i < m` with `4 ∤ i` in C1. -/
theorem c1Poly_central_zero_of_not_dvd {t h : QuadPair}
    (ht : t * pconjHom t = (-2 : QuadPair))
    (hh_lag : t + h * pconjHom t = 0)
    (hh_norm : h * pconjHom h = 1)
    (d : ℤ) {m i : ℕ} (him : i < m) (h4 : ¬ (4 ∣ i)) :
    ((c1Poly t h d m) ^ i).coeff 0 = 0 := by
  by_cases hev : Even i
  · obtain ⟨s, rfl⟩ := hev
    rw [show s + s = 2 * s by omega] at him h4 ⊢
    have hs_odd : ¬ Even s := by rintro ⟨q, rfl⟩; exact h4 ⟨q, by omega⟩
    rw [c1Poly_even_central ht hh_lag hh_norm d him, autoTwo_pow_coeff_zero hh_norm,
      ite_eq_right hs_odd, mul_zero]
  · exact c1Poly_odd_central_zero t h d him hev

/-- Exact time-four constant term `[Z^0] P^4 = +12 d^4` in C1 (`4 < m`). -/
theorem c1Poly_central_four {t h : QuadPair}
    (ht : t * pconjHom t = (-2 : QuadPair))
    (hh_lag : t + h * pconjHom t = 0)
    (hh_norm : h * pconjHom h = 1)
    (d : ℤ) {m : ℕ} (hm : 4 < m) :
    ((c1Poly t h d m) ^ 4).coeff 0 = ((12 * d ^ 4 : ℤ) : QuadPair) := by
  have h4 := c1Poly_even_central ht hh_lag hh_norm d (s := 2) (by omega : 2 * 2 < m)
  rw [show 2 * 2 = 4 by rfl] at h4
  have hc42 : Nat.choose 4 2 = 6 := by decide
  have hc21 : Nat.choose 2 1 = 2 := by decide
  rw [h4, autoTwo_pow_coeff_zero hh_norm, ite_eq_left ⟨1, rfl⟩, show 2 / 2 = 1 by rfl, hc42, hc21]
  push_cast
  ring

/-- Norm-`(-2)` field witness `(t, h)` cleared by positive integer denominator `d ≥ 1`. -/
structure NormNegTwoData {x : ℝ} {D : QuadraticUnitData x} (O : QuadraticOrderData D) where
  t : QuadPair
  h : QuadPair
  d : ℕ
  one_le_d : 1 ≤ d
  t_norm : t * pconjHom t = (-2 : QuadPair)
  h_lag : t + h * pconjHom t = 0
  h_norm : h * pconjHom h = 1
  h_pos : 0 < h.1
  dt_inOrder : InOrder O.τ O.ω ((d : QuadPair) * t)
  dh_inOrder : InOrder O.τ O.ω ((d : QuadPair) * h)

namespace NormNegTwoData

variable {x : ℝ} {D : QuadraticUnitData x} {O : QuadraticOrderData D}

theorem c1Poly_explicit (W : NormNegTwoData O) (m : ℕ) :
    c1Poly W.t W.h (W.d : ℤ) m =
      single 1 ((W.d : ℤ) : QuadPair) +
      single ((m : ℤ) + 1) (((W.d : ℤ) : QuadPair) * W.t) +
      single (2 * (m : ℤ) + 1) (((W.d : ℤ) : QuadPair) * W.h) +
      single (-1) ((W.d : ℤ) : QuadPair) +
      single (-((m : ℤ) + 1)) (pconjHom (((W.d : ℤ) : QuadPair) * W.t)) +
      single (-(2 * (m : ℤ) + 1)) (pconjHom (((W.d : ℤ) : QuadPair) * W.h)) := by
  unfold c1Poly c1G
  rw [map_add conjRev, map_add conjRev, conjRev_single, conjRev_single, conjRev_single,
    neg_zero, map_one]
  simp only [map_add, substPow_single, mul_add, single_mul_single]
  rw [← add_assoc, ← add_assoc]
  congr 1
  · congr 1
    · congr 1
      · congr 1
        · congr 1
          · congr 1; ring
          · congr 1 <;> ring
        · congr 1 <;> ring
      · congr 1; ring
    · rw [one_mul, map_mul, pconjHom_intCast]; congr 1; ring
  · rw [one_mul, map_mul, pconjHom_intCast]; congr 1; ring

theorem c1Poly_integral (W : NormNegTwoData O) (m : ℕ) :
    IntegralCoeffs O.τ O.ω (c1Poly W.t W.h (W.d : ℤ) m) := by
  have hd : InOrder O.τ O.ω ((W.d : ℤ) : QuadPair) := InOrder.intCast _ _ _
  have hdt : InOrder O.τ O.ω (((W.d : ℤ) : QuadPair) * W.t) := by simpa using W.dt_inOrder
  have hdh : InOrder O.τ O.ω (((W.d : ℤ) : QuadPair) * W.h) := by simpa using W.dh_inOrder
  rw [W.c1Poly_explicit]
  exact (((((IntegralCoeffs.single _ hd).add (IntegralCoeffs.single _ hdt)).add
    (IntegralCoeffs.single _ hdh)).add (IntegralCoeffs.single _ hd)).add
    (IntegralCoeffs.single _ hdt.pconj)).add (IntegralCoeffs.single _ hdh.pconj)

theorem c1Poly_lead (W : NormNegTwoData O) {m : ℕ} (hm : 1 ≤ m) :
    ((c1Poly W.t W.h (W.d : ℤ) m).coeff (((2 * m + 1 : ℕ) : ℤ))).1 = (W.d : ℝ) * W.h.1 ∧
    ∀ j : ℤ, ((2 * m + 1 : ℕ) : ℤ) < j → (c1Poly W.t W.h (W.d : ℤ) m).coeff j = 0 := by
  rw [W.c1Poly_explicit]
  have he : ((2 * m + 1 : ℕ) : ℤ) = 2 * (m : ℤ) + 1 := by push_cast; rfl
  constructor
  · rw [he]
    simp only [coeff_add_apply, coeff_single_apply]
    rw [ite_eq_right (by omega : (1 : ℤ) ≠ 2 * (m : ℤ) + 1),
      ite_eq_right (by omega : (m : ℤ) + 1 ≠ 2 * (m : ℤ) + 1),
      ite_true,
      ite_eq_right (by omega : (-1 : ℤ) ≠ 2 * (m : ℤ) + 1),
      ite_eq_right (by omega : -((m : ℤ) + 1) ≠ 2 * (m : ℤ) + 1),
      ite_eq_right (by omega : -(2 * (m : ℤ) + 1) ≠ 2 * (m : ℤ) + 1)]
    dsimp; push_cast; ring
  · intro j hj
    rw [he] at hj
    simp only [coeff_add_apply, coeff_single_apply]
    rw [ite_eq_right (by omega : (1 : ℤ) ≠ j),
      ite_eq_right (by omega : (m : ℤ) + 1 ≠ j),
      ite_eq_right (by omega : 2 * (m : ℤ) + 1 ≠ j),
      ite_eq_right (by omega : (-1 : ℤ) ≠ j),
      ite_eq_right (by omega : -((m : ℤ) + 1) ≠ j),
      ite_eq_right (by omega : -(2 * (m : ℤ) + 1) ≠ j)]
    simp

/-- **Unsteered C1 discrepancy (`q = 1`, `N ≥ 2`)**: `D_N(x; b) > 3/4 - 13/(16N)`. -/
theorem unsteered_discrepancy (W : NormNegTwoData O) {N : ℕ} (hN : 2 ≤ N) :
    ∃ b : ℕ, 2 ≤ b ∧ (3 : ℝ) / 4 - 13 / (16 * (N : ℝ)) < radixDiscrepancy b x N := by
  let p := c1Poly W.t W.h (W.d : ℤ) N
  let H := max 1 (l1First p)
  let L := 2 * N + 1
  have hNpos : (0 : ℝ) < N := by exact_mod_cast (show 0 < N by omega)
  have hd_pos : (0 : ℝ) < W.d := by exact_mod_cast W.one_le_d
  obtain ⟨hlead_eq, htop⟩ := W.c1Poly_lead (by omega : 1 ≤ N)
  have hlead : 0 < (p.coeff (L : ℤ)).1 := by
    change 0 < (p.coeff (((2 * N + 1 : ℕ) : ℤ))).1
    rw [hlead_eq]
    exact mul_pos hd_pos W.h_pos
  let ε : ℝ := 1 / (32 * (N : ℝ))
  have hε0 : 0 < ε := by unfold ε; positivity
  have h2ε1 : 2 * ε ≤ 1 := by
    unfold ε
    rw [show 2 * (1 / (32 * (N : ℝ))) = 1 / (16 * (N : ℝ)) by ring, div_le_one (by positivity)]
    have : (1 : ℝ) ≤ N := by exact_mod_cast (show 1 ≤ N by omega)
    linarith
  let k₁ := scale D (l1First p + 2) (p.coeff (L : ℤ)).1
  let k₂ := scale D (|x - D.xbar| * ((D.A : ℝ) * 1 * H) ^ N) ε
  let k := max k₁ k₂
  have hk₁ := scale_spec D (l1First p + 2) (ε := (p.coeff (L : ℤ)).1) hlead
  have hk₂ := scale_spec D (|x - D.xbar| * ((D.A : ℝ) * 1 * H) ^ N) (ε := ε) hε0
  have hk_pos : 1 ≤ k := hk₁.1.trans (le_max_left _ _)
  have hu1 : 1 < D.u ^ k := one_lt_pow₀ D.one_lt_u (by omega)
  have hdom : (l1First p + 2) / (p.coeff (L : ℤ)).1 ≤ D.u ^ k := by
    have hlt := (div_lt_iff₀ (pow_pos (unit_pos D) k₁)).mp hk₁.2
    rw [mul_comm] at hlt
    rw [div_le_iff₀ hlead]
    refine hlt.le.trans (mul_le_mul_of_nonneg_right ?_ hlead.le)
    exact pow_le_pow_right₀ D.one_lt_u.le (le_max_left _ _)
  have herr_k : |x - D.xbar| * ((D.A : ℝ) * 1 * H) ^ N / D.u ^ k < ε := by
    refine lt_of_le_of_lt ?_ hk₂.2
    refine div_le_div_of_nonneg_left (by positivity) (pow_pos (unit_pos D) k₂) ?_
    exact pow_le_pow_right₀ D.one_lt_u.le (le_max_right _ _)
  obtain ⟨B, hB⟩ := O.eval_int (c1Poly_conjReflected W.t W.h (W.d : ℤ) N) (W.c1Poly_integral N) k
  have hB2 : (2 : ℝ) ≤ (B : ℝ) := hB ▸ evalFirst_ge_two (L := L) (by omega) hlead htop hu1 hdom
  have hB2_int : (2 : ℤ) ≤ B := by exact_mod_cast hB2
  let b : ℕ := D.A * 1 * B.toNat
  have hb2 : 2 ≤ b := by
    have : 2 ≤ B.toNat := by omega
    simpa [b] using this.trans (Nat.le_mul_of_pos_left _ D.one_le_A)
  have hb_cast : (b : ℝ) = (D.A : ℝ) * ((1 : ℕ) : ℝ) *
      evalFirst (D.u ^ k) (pow_ne_zero _ (unit_pos D).ne') p := by
    have hBn : ((B.toNat : ℕ) : ℤ) = B := Int.toNat_of_nonneg (by omega)
    have hBr : ((B.toNat : ℕ) : ℝ) = (B : ℝ) := by exact_mod_cast hBn
    change ((D.A * 1 * B.toNat : ℕ) : ℝ) = _
    rw [Nat.cast_mul, Nat.cast_mul, hBr, hB]
  refine ⟨b, hb2, (unsteered_margin_ge hN).trans_lt ?_⟩
  rw [show (1 : ℝ) / (16 * (N : ℝ)) = 2 * ε by unfold ε; ring]
  refine strict_circular_discrepancy (filter_subset _ _) (nonMultFour_nonempty hN) hε0 h2ε1 ?_
  intro i hi
  obtain ⟨hi1, hiN, h4⟩ := mem_nonMultFour hi
  obtain ⟨M, c₀, hc₀, hexp⟩ := O.conjugate_trace_expansion
    (c1Poly_conjReflected W.t W.h (W.d : ℤ) N) (W.c1Poly_integral N) hi1 (q := 1) hb_cast
  have hc0_zero : (c₀ : ℝ) = 0 := by
    rw [← hc₀, c1Poly_central_zero_of_not_dvd W.t_norm W.h_lag W.h_norm (W.d : ℤ) hiN h4]; rfl
  refine ⟨M, ?_⟩
  rw [hexp, hc0_zero]
  simp only [mul_zero, zero_mul, add_zero, add_sub_cancel_left]
  exact (abs_conjugate_error_le D (le_max_left _ _) (le_max_right _ _) le_rfl hi1 hiN).trans_lt
    (by simpa [H, p] using herr_k)

/-- **Conditional-steered C1 discrepancy (`N ≥ 5`)**: given `q ≥ 1` steering
`+12 d^4 A^4 x q^4` into `(0, 1/(32N))`, emits `b ≥ 2` with `D_N(x; b) > 3/4 + 1/(8N)`. -/
theorem conditional_steered_discrepancy (W : NormNegTwoData O) {N q : ℕ} (hN : 5 ≤ N) (hq : 1 ≤ q)
    (hsteer : 0 < Int.fract (12 * (W.d : ℝ) ^ 4 * (D.A : ℝ) ^ 4 * x * (q : ℝ) ^ 4) ∧
      Int.fract (12 * (W.d : ℝ) ^ 4 * (D.A : ℝ) ^ 4 * x * (q : ℝ) ^ 4) < 1 / (32 * (N : ℝ))) :
    ∃ b : ℕ, 2 ≤ b ∧ (3 : ℝ) / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy b x N := by
  let p := c1Poly W.t W.h (W.d : ℤ) N
  let H := max 1 (l1First p)
  let L := 2 * N + 1
  have hNpos : (0 : ℝ) < N := by exact_mod_cast (show 0 < N by omega)
  have hd_pos : (0 : ℝ) < W.d := by exact_mod_cast W.one_le_d
  obtain ⟨hlead_eq, htop⟩ := W.c1Poly_lead (by omega : 1 ≤ N)
  have hlead : 0 < (p.coeff (L : ℤ)).1 := by
    change 0 < (p.coeff (((2 * N + 1 : ℕ) : ℤ))).1
    rw [hlead_eq]
    exact mul_pos hd_pos W.h_pos
  let ε : ℝ := 1 / (32 * (N : ℝ))
  have hε0 : 0 < ε := by unfold ε; positivity
  have hr0 : 0 < 2 * ε := by positivity
  have h2r1 : 2 * (2 * ε) ≤ 1 := by
    unfold ε
    rw [show 2 * (2 * (1 / (32 * (N : ℝ)))) = 1 / (8 * (N : ℝ)) by ring,
      div_le_one (by positivity)]
    have : (1 : ℝ) ≤ N := by exact_mod_cast (show 1 ≤ N by omega)
    linarith
  let k₁ := scale D (l1First p + 2) (p.coeff (L : ℤ)).1
  let k₂ := scale D (|x - D.xbar| * ((D.A : ℝ) * (q : ℝ) * H) ^ N) ε
  let k := max k₁ k₂
  have hk₁ := scale_spec D (l1First p + 2) (ε := (p.coeff (L : ℤ)).1) hlead
  have hk₂ := scale_spec D (|x - D.xbar| * ((D.A : ℝ) * (q : ℝ) * H) ^ N) (ε := ε) hε0
  have hk_pos : 1 ≤ k := hk₁.1.trans (le_max_left _ _)
  have hu1 : 1 < D.u ^ k := one_lt_pow₀ D.one_lt_u (by omega)
  have hdom : (l1First p + 2) / (p.coeff (L : ℤ)).1 ≤ D.u ^ k := by
    have hlt := (div_lt_iff₀ (pow_pos (unit_pos D) k₁)).mp hk₁.2
    rw [mul_comm] at hlt
    rw [div_le_iff₀ hlead]
    refine hlt.le.trans (mul_le_mul_of_nonneg_right ?_ hlead.le)
    exact pow_le_pow_right₀ D.one_lt_u.le (le_max_left _ _)
  have herr_k : |x - D.xbar| * ((D.A : ℝ) * (q : ℝ) * H) ^ N / D.u ^ k < ε := by
    refine lt_of_le_of_lt ?_ hk₂.2
    refine div_le_div_of_nonneg_left (by positivity) (pow_pos (unit_pos D) k₂) ?_
    exact pow_le_pow_right₀ D.one_lt_u.le (le_max_right _ _)
  obtain ⟨B, hB⟩ := O.eval_int (c1Poly_conjReflected W.t W.h (W.d : ℤ) N) (W.c1Poly_integral N) k
  have hB2 : (2 : ℝ) ≤ (B : ℝ) := hB ▸ evalFirst_ge_two (L := L) (by omega) hlead htop hu1 hdom
  have hB2_int : (2 : ℤ) ≤ B := by exact_mod_cast hB2
  let b : ℕ := D.A * q * B.toNat
  have hb2 : 2 ≤ b := by
    have hAq : 1 ≤ D.A * q := Nat.mul_pos D.one_le_A hq
    have : 2 ≤ B.toNat := by omega
    exact this.trans (Nat.le_mul_of_pos_left _ hAq)
  have hb_cast : (b : ℝ) = (D.A : ℝ) * (q : ℝ) *
      evalFirst (D.u ^ k) (pow_ne_zero _ (unit_pos D).ne') (c1Poly W.t W.h (W.d : ℤ) N) := by
    have hBn : ((B.toNat : ℕ) : ℤ) = B := Int.toNat_of_nonneg (by omega)
    have hBr : ((B.toNat : ℕ) : ℝ) = (B : ℝ) := by exact_mod_cast hBn
    change ((D.A * q * B.toNat : ℕ) : ℝ) = _
    rw [Nat.cast_mul, Nat.cast_mul, hBr, hB]
  refine ⟨b, hb2, (steered_margin_ge hN).trans_lt ?_⟩
  rw [show (1 : ℝ) / (8 * (N : ℝ)) = 2 * (2 * ε) by unfold ε; ring]
  refine strict_circular_discrepancy (steeredHits_subset hN) ⟨4, mem_insert_self _ _⟩ hr0 h2r1 ?_
  intro i hi
  rcases mem_insert.mp hi with rfl | hi'
  · obtain ⟨M, c₀, hc₀, hexp⟩ := O.conjugate_trace_expansion
      (c1Poly_conjReflected W.t W.h (W.d : ℤ) N) (W.c1Poly_integral N) (by decide : 1 ≤ 4) hb_cast
    have hc4 : (c₀ : ℝ) = 12 * (W.d : ℝ) ^ 4 := by
      have h := congrArg Prod.fst
        (c1Poly_central_four W.t_norm W.h_lag W.h_norm (W.d : ℤ) (by omega : 4 < N))
      rw [hc₀] at h
      simpa using h
    let y := 12 * (W.d : ℝ) ^ 4 * (D.A : ℝ) ^ 4 * x * (q : ℝ) ^ 4
    refine ⟨M + ⌊y⌋, ?_⟩
    have hy : ((D.A : ℝ) * (q : ℝ)) ^ 4 * (c₀ : ℝ) * x - (⌊y⌋ : ℝ) = Int.fract y := by
      rw [hc4]
      have hf := Int.floor_add_fract y
      unfold y at hf ⊢
      linarith
    have herr4 := (abs_conjugate_error_le D (le_max_left _ _) (le_max_right _ _) hq
      (by decide : 1 ≤ 4) hN).trans_lt herr_k
    rw [hexp, Int.cast_add]
    have hsplit : (M : ℝ) + ((D.A : ℝ) * (q : ℝ)) ^ 4 * (c₀ : ℝ) * x +
        ((D.A : ℝ) * (q : ℝ)) ^ 4 * (x - D.xbar) * negTail (D.u ^ k) (p ^ 4) -
        ((M : ℝ) + (⌊y⌋ : ℝ)) =
        (((D.A : ℝ) * (q : ℝ)) ^ 4 * (c₀ : ℝ) * x - (⌊y⌋ : ℝ)) +
        ((D.A : ℝ) * (q : ℝ)) ^ 4 * (x - D.xbar) * negTail (D.u ^ k) (p ^ 4) := by ring
    rw [hsplit, hy]
    refine (abs_add_le _ _).trans_lt ?_
    rw [abs_of_pos hsteer.1]
    have hs2 : Int.fract y < ε := hsteer.2
    linarith
  · obtain ⟨hi1, hiN, h4⟩ := mem_nonMultFour hi'
    obtain ⟨M, c₀, hc₀, hexp⟩ := O.conjugate_trace_expansion
      (c1Poly_conjReflected W.t W.h (W.d : ℤ) N) (W.c1Poly_integral N) hi1 hb_cast
    have hc0_zero : (c₀ : ℝ) = 0 := by
      rw [← hc₀, c1Poly_central_zero_of_not_dvd W.t_norm W.h_lag W.h_norm (W.d : ℤ) hiN h4]; rfl
    refine ⟨M, ?_⟩
    rw [hexp, hc0_zero]
    simp only [mul_zero, zero_mul, add_zero, add_sub_cancel_left]
    have herr := (abs_conjugate_error_le D (le_max_left _ _) (le_max_right _ _) hq hi1 hiN).trans_lt
      herr_k
    linarith

end NormNegTwoData

/-! ## 6. Concrete `√34` and `√3` instantiations and impossibility / negative controls -/

private lemma sqrt34_sq : Real.sqrt 34 * Real.sqrt 34 = 34 := Real.mul_self_sqrt (by norm_num)

private lemma sqrt34_pos : 0 < Real.sqrt 34 := Real.sqrt_pos.mpr (by norm_num)

private lemma sqrt3_sq : Real.sqrt 3 * Real.sqrt 3 = 3 := Real.mul_self_sqrt (by norm_num)

private lemma sqrt3_pos : 0 < Real.sqrt 3 := Real.sqrt_pos.mpr (by norm_num)

theorem sqrt34_unit_inv : (35 + 6 * Real.sqrt 34)⁻¹ = 35 - 6 * Real.sqrt 34 :=
  inv_eq_of_mul_eq_one_right (by linear_combination (-36 : ℝ) * sqrt34_sq)

theorem sqrt3_unit_inv : (2 + Real.sqrt 3)⁻¹ = 2 - Real.sqrt 3 :=
  inv_eq_of_mul_eq_one_right (by linear_combination (-1 : ℝ) * sqrt3_sq)

/-- Zero-hypothesis unit data for `√34` with minimal positive norm-`1` unit `u = 35 + 6√34`. -/
def sqrt34UnitData : QuadraticUnitData (Real.sqrt 34) :=
  .ofInitial 1 le_rfl (-Real.sqrt 34) (35 + 6 * Real.sqrt 34)
    (by linarith [sqrt34_pos]) 70 (by norm_num)
    (by rw [sqrt34_unit_inv]; push_cast; ring) 0 408 (by push_cast; ring)
    (by rw [sqrt34_unit_inv]; push_cast; linear_combination (-12 : ℝ) * sqrt34_sq)

def sqrt34OrderData : QuadraticOrderData sqrt34UnitData where
  τ := 0
  ν := -34
  ω := Real.sqrt 34
  omega_sq := by rw [sq, sqrt34_sq]; norm_num
  omega_nondeg := by push_cast; linarith [sqrt34_pos]
  unit_inOrder := ⟨35, 6, by
    dsimp [sqrt34UnitData, QuadraticUnitData.ofInitial]
    rw [sqrt34_unit_inv]; ext <;> dsimp <;> push_cast <;> ring⟩
  ax_inOrder := ⟨0, 1, by
    dsimp [sqrt34UnitData, QuadraticUnitData.ofInitial]
    ext <;> dsimp <;> push_cast <;> ring⟩

/-- Denominator `d = 5` opposite-norm witness `α = 3 + √34` (`N(α) = -25`). -/
def sqrt34OppNormFive : OppositeNormData sqrt34OrderData where
  α := (3 + Real.sqrt 34, 3 - Real.sqrt 34)
  d := 5
  one_le_d := by decide
  alpha_inOrder := ⟨3, 1, by ext <;> dsimp [sqrt34OrderData] <;> push_cast <;> ring⟩
  alpha_norm := by
    ext <;> dsimp <;> push_cast
    · linear_combination (-1 : ℝ) * sqrt34_sq
    · linear_combination (-1 : ℝ) * sqrt34_sq

/-- Minimal denominator `d = 3` opposite-norm witness `α = 5 + √34` (`N(α) = -9`). -/
def sqrt34OppNormThree : OppositeNormData sqrt34OrderData where
  α := (5 + Real.sqrt 34, 5 - Real.sqrt 34)
  d := 3
  one_le_d := by decide
  alpha_inOrder := ⟨5, 1, by ext <;> dsimp [sqrt34OrderData] <;> push_cast <;> ring⟩
  alpha_norm := by
    ext <;> dsimp <;> push_cast
    · linear_combination (-1 : ℝ) * sqrt34_sq
    · linear_combination (-1 : ℝ) * sqrt34_sq

/-- Zero-hypothesis unsteered three-quarter concentration for `√34` (`N ≥ 2`). -/
theorem sqrt34_unsteered_discrepancy {N : ℕ} (hN : 2 ≤ N) :
    ∃ b : ℕ, 2 ≤ b ∧ (3 : ℝ) / 4 - 13 / (16 * (N : ℝ)) < radixDiscrepancy b (Real.sqrt 34) N :=
  sqrt34OppNormFive.unsteered_discrepancy hN

/-- Zero-hypothesis conditional-steered `> 3/4 + 1/(8N)` theorem for `√34` (`d = 5`, `-7500`). -/
theorem sqrt34_conditional_steered_five {N q : ℕ} (hN : 5 ≤ N) (hq : 1 ≤ q)
    (hsteer : 0 < Int.fract (-7500 * Real.sqrt 34 * (q : ℝ) ^ 4) ∧
      Int.fract (-7500 * Real.sqrt 34 * (q : ℝ) ^ 4) < 1 / (32 * (N : ℝ))) :
    ∃ b : ℕ, 2 ≤ b ∧ (3 : ℝ) / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy b (Real.sqrt 34) N := by
  refine sqrt34OppNormFive.conditional_steered_discrepancy hN hq ?_
  have heq : -12 * (sqrt34OppNormFive.d : ℝ) ^ 4 * (sqrt34UnitData.A : ℝ) ^ 4 *
      Real.sqrt 34 * (q : ℝ) ^ 4 = -7500 * Real.sqrt 34 * (q : ℝ) ^ 4 := by
    change -12 * ((5 : ℕ) : ℝ) ^ 4 * ((1 : ℕ) : ℝ) ^ 4 * Real.sqrt 34 * (q : ℝ) ^ 4 = _
    ring
  rwa [heq]

/-- Zero-hypothesis conditional-steered `> 3/4 + 1/(8N)` theorem for `√34` (`d = 3`, `-972`). -/
theorem sqrt34_conditional_steered_three {N q : ℕ} (hN : 5 ≤ N) (hq : 1 ≤ q)
    (hsteer : 0 < Int.fract (-972 * Real.sqrt 34 * (q : ℝ) ^ 4) ∧
      Int.fract (-972 * Real.sqrt 34 * (q : ℝ) ^ 4) < 1 / (32 * (N : ℝ))) :
    ∃ b : ℕ, 2 ≤ b ∧ (3 : ℝ) / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy b (Real.sqrt 34) N := by
  refine sqrt34OppNormThree.conditional_steered_discrepancy hN hq ?_
  have heq : -12 * (sqrt34OppNormThree.d : ℝ) ^ 4 * (sqrt34UnitData.A : ℝ) ^ 4 *
      Real.sqrt 34 * (q : ℝ) ^ 4 = -972 * Real.sqrt 34 * (q : ℝ) ^ 4 := by
    change -12 * ((3 : ℕ) : ℝ) ^ 4 * ((1 : ℕ) : ℝ) ^ 4 * Real.sqrt 34 * (q : ℝ) ^ 4 = _
    ring
  rwa [heq]

/-- Zero-hypothesis unit data for `√3` with fundamental norm-`1` unit `u = 2 + √3`. -/
def sqrt3UnitData : QuadraticUnitData (Real.sqrt 3) :=
  .ofInitial 1 le_rfl (-Real.sqrt 3) (2 + Real.sqrt 3)
    (by linarith [sqrt3_pos]) 4 (by norm_num)
    (by rw [sqrt3_unit_inv]; push_cast; ring) 0 6 (by push_cast; ring)
    (by rw [sqrt3_unit_inv]; push_cast; linear_combination (-2 : ℝ) * sqrt3_sq)

def sqrt3OrderData : QuadraticOrderData sqrt3UnitData where
  τ := 0
  ν := -3
  ω := Real.sqrt 3
  omega_sq := by rw [sq, sqrt3_sq]; norm_num
  omega_nondeg := by push_cast; linarith [sqrt3_pos]
  unit_inOrder := ⟨2, 1, by
    dsimp [sqrt3UnitData, QuadraticUnitData.ofInitial]
    rw [sqrt3_unit_inv]; ext <;> dsimp <;> push_cast <;> ring⟩
  ax_inOrder := ⟨0, 1, by
    dsimp [sqrt3UnitData, QuadraticUnitData.ofInitial]
    ext <;> dsimp <;> push_cast <;> ring⟩

/-- Norm-`(-2)` witness for `√3`: `t = 1 + √3`, `h = u = 2 + √3`, `d = 1`. -/
def sqrt3NormNegTwo : NormNegTwoData sqrt3OrderData where
  t := (1 + Real.sqrt 3, 1 - Real.sqrt 3)
  h := (2 + Real.sqrt 3, 2 - Real.sqrt 3)
  d := 1
  one_le_d := le_rfl
  t_norm := by
    ext <;> dsimp
    · linear_combination (-1 : ℝ) * sqrt3_sq
    · linear_combination (-1 : ℝ) * sqrt3_sq
  h_lag := by
    ext <;> dsimp
    · linear_combination (-1 : ℝ) * sqrt3_sq
    · linear_combination (-1 : ℝ) * sqrt3_sq
  h_norm := by
    ext <;> dsimp
    · linear_combination (-1 : ℝ) * sqrt3_sq
    · linear_combination (-1 : ℝ) * sqrt3_sq
  h_pos := by linarith [sqrt3_pos]
  dt_inOrder := ⟨1, 1, by ext <;> simp [sqrt3OrderData]; ring⟩
  dh_inOrder := ⟨2, 1, by ext <;> simp [sqrt3OrderData]; ring⟩

/-- Zero-hypothesis unsteered three-quarter concentration for `√3` (`N ≥ 2`). -/
theorem sqrt3_unsteered_discrepancy {N : ℕ} (hN : 2 ≤ N) :
    ∃ b : ℕ, 2 ≤ b ∧ (3 : ℝ) / 4 - 13 / (16 * (N : ℝ)) < radixDiscrepancy b (Real.sqrt 3) N :=
  sqrt3NormNegTwo.unsteered_discrepancy hN

/-- Zero-hypothesis conditional-steered `> 3/4 + 1/(8N)` theorem for `√3` (`d = 1`, `+12`). -/
theorem sqrt3_conditional_steered {N q : ℕ} (hN : 5 ≤ N) (hq : 1 ≤ q)
    (hsteer : 0 < Int.fract (12 * Real.sqrt 3 * (q : ℝ) ^ 4) ∧
      Int.fract (12 * Real.sqrt 3 * (q : ℝ) ^ 4) < 1 / (32 * (N : ℝ))) :
    ∃ b : ℕ, 2 ≤ b ∧ (3 : ℝ) / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy b (Real.sqrt 3) N := by
  refine sqrt3NormNegTwo.conditional_steered_discrepancy hN hq ?_
  have heq : 12 * (sqrt3NormNegTwo.d : ℝ) ^ 4 * (sqrt3UnitData.A : ℝ) ^ 4 *
      Real.sqrt 3 * (q : ℝ) ^ 4 = 12 * Real.sqrt 3 * (q : ℝ) ^ 4 := by
    change 12 * ((1 : ℕ) : ℝ) ^ 4 * ((1 : ℕ) : ℝ) ^ 4 * Real.sqrt 3 * (q : ℝ) ^ 4 = _
    ring
  rwa [heq]

/-! ### Arithmetic impossibility theorems and negative controls -/

private lemma sq_mod_three (a : ℤ) :
    (∃ b : ℤ, a = 3 * b ∧ a ^ 2 = 3 * (3 * b ^ 2)) ∨
    (∃ k : ℤ, a ^ 2 = 3 * k + 1) := by
  let q := a / 3
  have ha : a = 3 * q ∨ a = 3 * q + 1 ∨ a = 3 * q + 2 := by dsimp [q]; omega
  rcases ha with h0 | h1 | h2
  · exact Or.inl ⟨q, h0, by rw [h0]; ring⟩
  · exact Or.inr ⟨3 * q ^ 2 + 2 * q, by rw [h1]; ring⟩
  · exact Or.inr ⟨3 * q ^ 2 + 4 * q + 1, by rw [h2]; ring⟩

/-- **`ℚ(√3)` has no rational element of norm `-1`** (including arbitrary denominators `r ≠ 0`). -/
theorem sqrt3_no_rational_norm_neg_one :
    ∀ p q r : ℤ, r ≠ 0 → p ^ 2 - 3 * q ^ 2 ≠ -r ^ 2 := by
  have haux : ∀ n : ℕ, ∀ p q r : ℤ, r.natAbs = n → r ≠ 0 → p ^ 2 - 3 * q ^ 2 ≠ -r ^ 2 := by
    intro n
    induction n using Nat.strong_induction_on with
    | ind n ih =>
      intro p q r hrn hr0 heq
      have hsum : p ^ 2 + r ^ 2 = 3 * q ^ 2 := by linarith
      rcases sq_mod_three p with ⟨p', hp3, hpsq⟩ | ⟨kp, hpsq⟩
      · rcases sq_mod_three r with ⟨r', hr3, _⟩ | ⟨kr, hrsq⟩
        · have h9 : 3 * q ^ 2 = 9 * (p' ^ 2 + r' ^ 2) := by
            calc 3 * q ^ 2 = p ^ 2 + r ^ 2 := hsum.symm
              _ = (3 * p') ^ 2 + (3 * r') ^ 2 := by rw [hp3, hr3]
              _ = 9 * (p' ^ 2 + r' ^ 2) := by ring
          have hq_sq : q ^ 2 = 3 * (p' ^ 2 + r' ^ 2) := by omega
          rcases sq_mod_three q with ⟨q', hq3, _⟩ | ⟨kq, hqsq⟩
          · have hr'0 : r' ≠ 0 := fun h0 => hr0 (by rw [hr3, h0, mul_zero])
            have hr'_lt : r'.natAbs < n := by
              rw [← hrn, hr3, Int.natAbs_mul]
              change r'.natAbs < 3 * r'.natAbs
              have : 0 < r'.natAbs := Int.natAbs_pos.mpr hr'0
              omega
            have h9eq : 9 * (p' ^ 2 - 3 * q' ^ 2) = 9 * (-r' ^ 2) := by
              calc 9 * (p' ^ 2 - 3 * q' ^ 2) = (3 * p') ^ 2 - 3 * (3 * q') ^ 2 := by ring
                _ = p ^ 2 - 3 * q ^ 2 := by rw [hp3, hq3]
                _ = -r ^ 2 := heq
                _ = -(3 * r') ^ 2 := by rw [hr3]
                _ = 9 * (-r' ^ 2) := by ring
            exact ih r'.natAbs hr'_lt p' q' r' rfl hr'0 (by omega)
          · rw [hqsq] at hq_sq; omega
        · rw [hpsq, hrsq] at hsum; omega
      · rcases sq_mod_three r with ⟨_, _, hrsq⟩ | ⟨kr, hrsq⟩
        · rw [hpsq, hrsq] at hsum; omega
        · rw [hpsq, hrsq] at hsum; omega
  intro p q r hr0
  exact haux r.natAbs p q r rfl hr0

/-- **`ℤ[√34]` has no unit of norm `-1`** (`a^2 - 34 b^2 ≠ -1`), contrasting `√34` with `GF-715`. -/
theorem sqrt34_no_norm_neg_one_unit :
    ∀ a b : ℤ, a ^ 2 - 34 * b ^ 2 ≠ -1 := by
  have hnn : ∀ n : ℕ, ∀ a b : ℤ, 0 ≤ a → 0 ≤ b → b.toNat = n → a ^ 2 - 34 * b ^ 2 ≠ -1 := by
    intro n
    induction n using Nat.strong_induction_on with
    | ind n ih =>
      intro a b ha hb hbn heq
      by_cases hb1 : b ≤ 1
      · have hcases : b = 0 ∨ b = 1 := by omega
        rcases hcases with rfl | rfl
        · nlinarith
        · have ha2 : a ^ 2 = 33 := by linarith
          rcases le_or_gt a 5 with h5 | h6 <;> nlinarith
      · have hb2 : 2 ≤ b := by omega
        let a' : ℤ := |35 * a - 204 * b|
        let b' : ℤ := 35 * b - 6 * a
        have hdiff_pos : (6 * a) ^ 2 < (35 * b) ^ 2 := by nlinarith
        have hb'_pos : 0 < b' := by nlinarith
        have hsmall : (34 * b) ^ 2 < (6 * a) ^ 2 := by nlinarith
        have hb'_lt : b' < b := by nlinarith
        have heq' : a' ^ 2 - 34 * b' ^ 2 = -1 := by
          dsimp [a', b']
          rw [sq_abs]
          linear_combination heq
        have hlt_nat : b'.toNat < n := by
          rw [← hbn]
          omega
        exact ih b'.toNat hlt_nat a' b' (abs_nonneg _) hb'_pos.le rfl heq'
  intro a b heq
  refine hnn (|b|).toNat |a| |b| (abs_nonneg a) (abs_nonneg b) rfl ?_
  rwa [sq_abs, sq_abs]

/-- **Negative control (a)**: conjugating `g(Y)` without reversing `Y` leaves nonzero constant term
`[Y^0] (g(Y) ḡ(Y)) = 1 ≠ 0` and fails the two-term autocorrelation identity. -/
theorem conjugate_without_reverse_control :
    let g := c1G sqrt3NormNegTwo.t sqrt3NormNegTwo.h
    ((g * conjNoRev g).coeff 0).1 = 1 ∧
      g * conjNoRev g ≠
        single 2 sqrt3NormNegTwo.h + single (-2) (pconjHom sqrt3NormNegTwo.h) := by
  intro g
  have hc0 : ((g * conjNoRev g).coeff 0).1 = 1 := by
    dsimp [g, c1G]
    rw [map_add, map_add, conjNoRev_single, conjNoRev_single, conjNoRev_single]
    rw [add_mul, add_mul, mul_add, mul_add, mul_add, mul_add, mul_add, mul_add]
    simp only [single_mul_single, coeff_add_apply, coeff_single_apply]
    norm_num
  refine ⟨hc0, fun heq => ?_⟩
  have hrhs : ((single 2 sqrt3NormNegTwo.h +
      single (-2) (pconjHom sqrt3NormNegTwo.h)).coeff 0).1 = 0 := by
    rw [coeff_add_apply, coeff_single_apply, coeff_single_apply]
    norm_num
  rw [heq, hrhs] at hc0
  norm_num at hc0

/-- **Negative control (b)**: reversing `Y` without conjugating `g(Y)` leaves nonzero constant term
`[Y^0] (g(Y) g(Y⁻¹)) = 12 + 6√3 > 0` and fails the two-term autocorrelation identity. -/
theorem reverse_without_conjugate_control :
    let g := c1G sqrt3NormNegTwo.t sqrt3NormNegTwo.h
    ((g * revNoConj g).coeff 0).1 = 12 + 6 * Real.sqrt 3 ∧
      g * revNoConj g ≠
        single 2 sqrt3NormNegTwo.h + single (-2) (pconjHom sqrt3NormNegTwo.h) := by
  intro g
  have hc0 : ((g * revNoConj g).coeff 0).1 = 12 + 6 * Real.sqrt 3 := by
    dsimp [g, c1G, sqrt3NormNegTwo]
    rw [map_add, map_add, revNoConj_single, revNoConj_single, revNoConj_single, neg_zero]
    rw [add_mul, add_mul, mul_add, mul_add, mul_add, mul_add, mul_add, mul_add]
    simp only [single_mul_single, coeff_add_apply, coeff_single_apply]
    norm_num
    linear_combination (2 : ℝ) * sqrt3_sq
  refine ⟨hc0, fun heq => ?_⟩
  have hrhs : ((single 2 sqrt3NormNegTwo.h +
      single (-2) (pconjHom sqrt3NormNegTwo.h)).coeff 0).1 = 0 := by
    rw [coeff_add_apply, coeff_single_apply, coeff_single_apply]
    norm_num
  rw [heq, hrhs] at hc0
  linarith [sqrt3_pos]

/-- **Negative control (c)**: unmatched norms (`α = 3 + √34` of norm `-25` paired with `d = 4` of
norm `+16`) leave `[Z^0] P^2 = -18 ≠ 0` (`m ≥ 3`). -/
theorem unmatched_norms_control {m : ℕ} (hm : 3 ≤ m) :
    (((c0Poly sqrt34OppNormFive.α 4 m) ^ 2).coeff 0).1 = -18 := by
  have hexp : c0Poly sqrt34OppNormFive.α 4 m =
      single 1 sqrt34OppNormFive.α + single (-1) (pconjHom sqrt34OppNormFive.α) +
      single (m : ℤ) ((4 : ℤ) : QuadPair) + single (-(m : ℤ)) ((4 : ℤ) : QuadPair) := by
    unfold c0Poly
    rw [map_add, substPow_single, substPow_single, mul_one, mul_neg_one, ← add_assoc]
  rw [hexp, sq, add_mul, add_mul, add_mul]
  rw [mul_add, mul_add, mul_add, mul_add, mul_add, mul_add,
    mul_add, mul_add, mul_add, mul_add, mul_add, mul_add]
  simp only [single_mul_single, coeff_add_apply, coeff_single_apply]
  have hne1 : (1 : ℤ) + (m : ℤ) ≠ 0 := by omega
  have hne2 : (1 : ℤ) + -(m : ℤ) ≠ 0 := by omega
  have hne3 : (-1 : ℤ) + (m : ℤ) ≠ 0 := by omega
  have hne4 : (-1 : ℤ) + -(m : ℤ) ≠ 0 := by omega
  have hne5 : (m : ℤ) + 1 ≠ 0 := by omega
  have hne6 : (m : ℤ) + -1 ≠ 0 := by omega
  have hne7 : (m : ℤ) + (m : ℤ) ≠ 0 := by omega
  have hne8 : -(m : ℤ) + 1 ≠ 0 := by omega
  have hne9 : -(m : ℤ) + -1 ≠ 0 := by omega
  have hne10 : -(m : ℤ) + -(m : ℤ) ≠ 0 := by omega
  have hz1 : (m : ℤ) + -(m : ℤ) = 0 := by omega
  have hz2 : -(m : ℤ) + (m : ℤ) = 0 := by omega
  rw [ite_eq_right hne1, ite_eq_right hne2, ite_eq_right hne3, ite_eq_right hne4,
    ite_eq_right hne5, ite_eq_right hne6, ite_eq_right hne7, ite_eq_left hz1,
    ite_eq_right hne8, ite_eq_right hne9, ite_eq_left hz2, ite_eq_right hne10]
  norm_num
  dsimp [sqrt34OppNormFive]
  linear_combination (-2 : ℝ) * sqrt34_sq

end NormalityChecker.Phase99OppositeNorms
