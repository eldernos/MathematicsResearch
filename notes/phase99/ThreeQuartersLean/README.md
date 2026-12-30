# Three quarters of a changing-base orbit

**Kernel-verified.** For either *x* = √2 or *x* = φ = (1 + √5)/2, and every integer *N* ≥ 5, there exists an integer base *b* ≥ 2 such that

~~~math
D_N(x;b)>\frac34+\frac1{8N}.
~~~

Here *D* is extreme discrepancy. Take the fractional parts of *b*ⁱ*x* for 0 ≤ *i* < *N*, including time zero. On every half-open subinterval of [0, 1) compare the fraction of samples in it with its length. Take the supremum of the absolute differences. The base may change with *N*. The guaranteed excess above three quarters tends to zero.

The [mixed trace module](../../../NormalityChecker/Phase99MixedTraces.lean) proves this more generally for every irrational *x* with the integer trace data below. The [steering module](../../../NormalityChecker/Phase99WeylSteering.lean) proves qualitative selection in every positive degree. This closes the existence and discrepancy parts of [GF-715, E1–E3](../../phase98/MixedTraces/README.md). The nearest earlier formal result is [GF-713](../../phase98/QuadraticLean/README.md), which uses norm +1 and odd samples to reach tolerances below one half.

## Public statements

In `NormalityChecker.Phase99Mixed`, `phi` denotes `NormalityChecker.Phase98Quadratic.phi`. These two results require only the horizon inequality.

~~~lean
theorem sqrt_two_strict_three_quarters {N : ℕ} (hN : 5 ≤ N) :
    ∃ b : ℕ, 2 ≤ b ∧ 3 / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy b (Real.sqrt 2) N

theorem phi_strict_three_quarters {N : ℕ} (hN : 5 ≤ N) :
    ∃ b : ℕ, 2 ≤ b ∧ 3 / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy b phi N
~~~

In `NormalityChecker.Phase99Mixed.NormNegOneUnitData` the following signatures share the indicated parameters. The index versions exhibit the base formula. The shorter `unsteered` and `steered` wrappers return an existential base with the same bounds.

~~~lean
variable {x : ℝ} (D : NormNegOneUnitData x)
include D

theorem unsteered_index {N : ℕ} (hN : 2 ≤ N) :
    ∃ k : ℕ, Odd k ∧ 2 ≤ D.base 1 k (scale N) ∧
      3 / 4 - 13 / (16 * (N : ℝ)) < radixDiscrepancy (D.base 1 k (scale N)) x N

theorem eventually_three_quarters {ε : ℝ} (hε : ε < 3 / 4) :
    ∃ N₀ : ℕ, ∀ N ≥ N₀, ∃ b : ℕ, 2 ≤ b ∧ ε < radixDiscrepancy b x N

theorem steered_index {N q : ℕ} (hN : 5 ≤ N) (hq : 1 ≤ q)
    (hs : 0 < Int.fract (-12 * (D.A : ℝ) ^ 4 * x * (q : ℝ) ^ 4) ∧
      Int.fract (-12 * (D.A : ℝ) ^ 4 * x * (q : ℝ) ^ 4) < 1 / (32 * (N : ℝ))) :
    ∃ k : ℕ, Odd k ∧ 2 ≤ D.base q k (scale N) ∧
      3 / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy (D.base q k (scale N)) x N

theorem strict_three_quarters (hx : Irrational x) {N : ℕ} (hN : 5 ≤ N) :
    ∃ b : ℕ, 2 ≤ b ∧ 3 / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy b x N
~~~

The third statement fixes *q* before choosing an odd *k*. The last theorem supplies *q* by applying `exists_gf715` to *x*. Irrationality is required only for the selection step.

## Choosing the multiplier

The following statements belong to `NormalityChecker.Phase99Weyl`. The lemmas `exists_small_fract_sq` and `exists_small_fract_fourth` specialize the first to degrees two and four. The final two signatures include the exact multipliers and windows for [D2](../../phase98/HalfThreshold/README.md) and GF-715.

~~~lean
theorem exists_small_fract_pow {α : ℝ} (hα : Irrational α) {d : ℕ} (hd : 1 ≤ d)
    {w : ℝ} (hw : 0 < w) :
    ∃ q : ℕ, 1 ≤ q ∧ 0 < Int.fract (α * (q : ℝ) ^ d) ∧ Int.fract (α * (q : ℝ) ^ d) < w

theorem exists_large_fract_pow {α : ℝ} (hα : Irrational α) {d : ℕ} (hd : 1 ≤ d)
    {w : ℝ} (hw : 0 < w) :
    ∃ q : ℕ, 1 ≤ q ∧ 1 - w < Int.fract (α * (q : ℝ) ^ d) ∧ Int.fract (α * (q : ℝ) ^ d) < 1

theorem exists_d2 {x s : ℝ} (hx : Irrational x) (hs : s = 1 ∨ s = -1)
    {A N : ℕ} (hA : 1 ≤ A) (hN : 1 ≤ N) :
    ∃ q : ℕ, 1 ≤ q ∧ 0 < Int.fract (2 * s * (A : ℝ) ^ 2 * x * (q : ℝ) ^ 2) ∧
      Int.fract (2 * s * (A : ℝ) ^ 2 * x * (q : ℝ) ^ 2) < 1 / (16 * (N : ℝ))

theorem exists_gf715 {x : ℝ} (hx : Irrational x) {A N : ℕ} (hA : 1 ≤ A) (hN : 1 ≤ N) :
    ∃ q : ℕ, 1 ≤ q ∧ 0 < Int.fract (-12 * (A : ℝ) ^ 4 * x * (q : ℝ) ^ 4) ∧
      Int.fract (-12 * (A : ℝ) ^ 4 * x * (q : ℝ) ^ 4) < 1 / (32 * (N : ℝ))
~~~

**Proof.** Take an additive idempotent ultrafilter *U* on the positive integers, using the compact semigroup theorem and Mathlib's ultrafilter addition from `Mathlib.Combinatorics.Hindman`. Write *L* for the limit along *U* of α*n*ᵈ in the compact circle ℝ/ℤ. Induct on *d*, allowing every real α. For fixed *m*, the binomial expansion of α(*m* + *n*)ᵈ has two pure terms and mixed terms of positive degree below *d* in *n*. Every mixed term tends to zero by induction. The inner limit over *n* is α*m*ᵈ + *L*. The outer limit over *m* is *L* + *L*. By the definition of ultrafilter addition this is the limit along *U* + *U* = *U*, so *L* = 0. This argument also covers degree one, where the mixed sum is empty.

Thus `exists_near_integer_pow` finds α*q*ᵈ arbitrarily close to an integer *z*. Irrationality excludes equality. Choose *L₀* ≥ 1 so that (1 − 1/*n*)ᵈ > 1 − *w* for all *n* ≥ *L₀*. Demand distance less than both *w* and 1/*L₀*ᵈ. A return above *z* already works. Below *z*, set *e* = *z* − α*q*ᵈ and let *n* be least with *e n*ᵈ ≥ 1. Then *n* > *L₀* and

~~~math
1-w < (1-1/n)^d \le e(n-1)^d < 1.
~~~

The new integer *q*(*n* − 1) gives fractional part 1 − *e*(*n* − 1)ᵈ in the open window. Applying this result to −α gives the opposite window. The proof uses neither an equidistribution hypothesis nor an effective Fourier estimate.

## The trace calculation

A `NormNegOneUnitData x` supplies a natural *A* ≥ 1, a second real embedding value *x̄*, a real *u* > 1, an integer *t₁* ≥ 1 with *u* − *u*⁻¹ = *t₁*, and integer traces for all natural *n*.

~~~math
T_n=A\bigl(xu^n+\bar x(-u^{-1})^n\bigr).
~~~

The constructor `ofInitial` needs only *T*₀ and *T*₁ and their equalities. The two characteristic roots have product −1, so `plusSeq_eq` gives *T*ₙ₊₂ = *t₁ T*ₙ₊₁ + *T*ₙ. The data assert no orbit or discrepancy bound.

| Data | A | Second value | Unit | Unit trace | Initial pair |
|---|---:|---|---|---:|---|
| `sqrtTwoUnit` | 1 | −√2 | 1 + √2 | 2 | 0, 4 |
| `phiUnit` | 1 | (1 − √5)/2 | φ | 1 | 1, 3 |

Put *m* = 2⌈*N*/2⌉ and *z* = *u*ᵏ with *k* odd. For even *m*, `base_spec` identifies the integer base as *Aq* times the sum of the unit traces at *k* and *km*, and proves it is at least two.

~~~math
b=Aq f(z),\qquad f(Z)=Z-Z^{-1}+Z^m+Z^{-m}.
~~~

Write *c*(*m*, *i*, *t*) for the coefficient at *t* in *f*ⁱ in `AddMonoidAlgebra ℤ ℤ`. The four shifts in `c_succ` give reflection *c*₋ₜ = (−1)ᵗ*c*ₜ, support |*t*| ≤ *im* for *m* ≥ 1, and an absolute coefficient sum at most 4ⁱ. The latter bound holds over every finite subset, so translating the summation set loses nothing.

The reusable `ConjugateLaurent x xbar z A` stores a finite set of positive indices, a center, real coefficients *p*ₜ and *d*₋ₜ and integer paired traces *A*(*xp*ₜ*z*ᵗ + *x̄d*₋ₜ*z*⁻ᵗ). A new field construction must prove those trace equations and identify the evaluation and coefficient bound. For any integer multiplier *l*, `trace_expansion` removes *l* times the trace sum and leaves *lA* times the central contribution plus *lA*(*x* − *x̄*) times the negative tail. The lemma `tail_bound` charges at most the negative coefficient mass divided by *z*.

For the mixed power, `paired_evaluation` separates the center, `expansion` uses reflection and the trace at *kt*, and the integer multiplier is *l* = *A*ⁱ⁻¹*q*ⁱ. In the data namespace this yields

~~~lean
theorem trace_error {q k m i N : ℕ} (hq : 1 ≤ q) (hk : Odd k) (hm : Even m)
    (hm₁ : 1 ≤ m) (hi : 1 ≤ i) (hiN : i ≤ N) :
    ∃ M : ℤ, ∃ δ : ℝ, (D.base q k m : ℝ) ^ i * x =
        M + ((D.A : ℝ) * q) ^ i * c m i 0 * x + δ ∧
      |δ| ≤ |x - D.xbar| * (4 * D.A * (q : ℝ)) ^ N / D.u ^ k
~~~

## Why only multiples of four survive

In a word of length *i*, let *k* steps be positive, *r* positive steps small and *t* negative steps small. The exponent is

~~~math
(r-t)+m\bigl((k-r)-(i-k-t)\bigr).
~~~

When *i* < *m*, the first difference has absolute value below *m*. Thus zero exponent forces both differences to vanish. Equivalently *k* = *i* − *k* and *r* = *t*. This proves `central_odd`. At *i* = 2*s*, choose the *s* positive positions and then the *r* small steps on each side. The negative small steps give the sign. Multiplying (1 − *v*)ˢ and (1 + *v*)ˢ gives the last identity.

~~~math
[Z^0]f^{2s}
=\binom{2s}{s}\sum_{r=0}^{s}(-1)^r\binom{s}{r}^2
=\binom{2s}{s}[v^s](1-v^2)^s.
~~~

The statements `central_binomial`, `signed_squares` and `central_generating` prove the two equalities. The second factor vanishes for odd *s*. At *s* = 2*r* it is (−1)ʳ times the central binomial coefficient of order 2*r*, including *r* = 0. In particular `central_four` gives −12 when *m* > 4.

| Kernel-verified control | Change | Constant term |
|---|---|---:|
| `alias_control` | Scale 6, power 7, one large step can balance six small steps | 14 |
| `odd_scale_control` | Scale 7, both actual trace pairs antisymmetric, power 2 | −4 |
| `even_index_control` | Even unit index, both pairs symmetric at scale 6, power 2 | 4 |

The theorem `controls_nonzero` records all three failures. The controls evaluate an integer coefficient recurrence proved equal to Laurent multiplication.

## Counting with strict inequalities

Let *w* = 1/(32*N*). After *q* is chosen, `choose_index` takes an odd *k* large enough for the uniform error to be strictly less than *w*. For every index below *N* indivisible by four, the center vanishes. This gives *N* − ⌈*N*/4⌉ hits within *w* of an integer. Time zero is counted in the sample and excluded from these hits. At time four the steered center has fractional part in (0, *w*). Adding the signed error gives one more hit within 2*w*.

For any finite set of *H* such hits of radius *r*, `shrink_hits` finds a common smaller positive radius *t*. At most *N* − *H* samples can lie in [*t*, 1 − *t*). The deficit there gives *D* ≥ *H*/*N* − 2*t* > *H*/*N* − 2*r*. This is `discrepancy_of_hits`. Either sign of the trace error is allowed.

With *q* = 1, use *r* = *w* and 4*H* ≥ 3*N* − 3. With steering, use *r* = 2*w*. For the enlarged set `residue_count` gives the following exact margins.

| N modulo 4 | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| 4H − 3N | 4 | 1 | 2 | 3 |

In residue one, `tight_charge` proves that *H*/*N* − 2*r* equals 3/4 + 1/(8*N*). A weak inequality alone would leave equality possible. At *N* = 5, `first_horizon` identifies the set {1, 2, 3, 4}.

## Scope and replay

**Paper proof.** [D1](../../phase98/HalfThreshold/README.md) supplies effective search ceilings of degrees 6 and 24 for fixed quadratic data. The qualitative argument here gives no bound on *q*. The [GF-715 estimates](../../phase98/MixedTraces/README.md) for a prescribed index, coefficient heights and bit costs remain on paper. They include output lengths of order *N*² without steering and *N*² log *N* with steering, and the degree-24 scan with its logarithmic bit cost. The first missing effective implication for steering is a proved polynomial bound on the selected multiplier. [GF-697 compilation](../../phase96/BinarySearch/README.md) into a scheduled permutation is separate. There is no star bound, fixed-base conclusion, bound *b* ≤ 2ᴺ or uniform positive improvement over three quarters. No field-extension theorem follows without its required input data. Cross-model review is not independent human peer review.

**Hail replay.** The two modules were checked in an isolated copy with the pinned Lean 4.36.0 toolchain. Run from the repository root with the toolchain on the search path. The combined checker intermittently exited with signal 11 during import under unrestricted scheduling. Both single-module invocations succeeded. The combined replay also succeeded in three consecutive runs with CPU affinity restricted to one available core.

~~~sh
lake build --wfail NormalityChecker.Phase99WeylSteering NormalityChecker.Phase99MixedTraces
lake env lean -DwarningAsError=true NormalityChecker/Phase99WeylSteering.lean
lake env lean -DwarningAsError=true NormalityChecker/Phase99MixedTraces.lean
lake env leanchecker -v NormalityChecker.Phase99WeylSteering
lake env leanchecker -v NormalityChecker.Phase99MixedTraces
taskset -c 0 lake env leanchecker -v NormalityChecker.Phase99WeylSteering NormalityChecker.Phase99MixedTraces
~~~

| Module | Public source | Source theorems | Visible | Visible theorems | All audited |
|---|---:|---:|---:|---:|---:|
| Weyl steering | 7 | 7 | 7 | 7 | 21 |
| Mixed traces | 73 | 53 | 124 | 77 | 230 |
| Total | 80 | 60 | 131 | 84 | 251 |

Public source counts include named definitions, abbreviations and structures. Visible counts omit private and internal names and include generated declarations. The exhaustive check includes all names. Both modules used precisely `propext`, `Classical.choice` and `Quot.sound` in aggregate. The following standalone check reproduces the audit in an isolated build directory.

~~~sh
cat > TrackBAudit.lean <<'EOF'
import NormalityChecker.Phase99WeylSteering
import NormalityChecker.Phase99MixedTraces
import Lean

open Lean in
run_cmd do
  let env ← getEnv
  let allowed := #[`propext, `Classical.choice, `Quot.sound]
  for m in [`NormalityChecker.Phase99WeylSteering, `NormalityChecker.Phase99MixedTraces] do
    let some idx := env.getModuleIdx? m | throwError "missing module {m}"
    let names := env.header.moduleData[idx.toNat]!.constNames
    if names.isEmpty then throwError "empty module {m}"
    let mut used : Array Name := #[]
    let mut visible : Nat := 0
    let mut thms : Nat := 0
    for n in names do
      for a in ← collectAxioms n do
        unless allowed.contains a do throwError "unexpected axiom {a} in {n}"
        unless used.contains a do used := used.push a
      unless isPrivateName n || n.isInternal do
        visible := visible + 1
        if let some (.thmInfo _) := env.find? n then thms := thms + 1
    logInfo m!"{m} audited {names.size}, visible {visible}, visible theorems {thms}, axioms {used}"
EOF
lake env lean -DwarningAsError=true TrackBAudit.lean
~~~
