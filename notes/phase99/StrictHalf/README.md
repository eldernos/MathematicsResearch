# Strict half discrepancy for every real quadratic irrational

**Kernel-verified · GF-714, D0 bound.** Suppose *x* is irrational and
*A x² + B x + C = 0* for integers *A* ≥ 1, *B*, *C*. For each integer
*N* ≥ 3 there is an integer base *b* ≥ 2 for which

~~~math
D_N^\star(x;b) >
\frac{\lfloor N/2\rfloor+1}{N}-\frac{1}{4N}
\ge \frac12+\frac{1}{4N}.
~~~

Here the observations are the fractional parts of *bⁱx* at 0 ≤ *i* < *N*.
Star discrepancy is the supremum of the absolute difference between the observed
frequency in [0, *t*) and *t*. Extreme discrepancy allows all half-open
subintervals and therefore also exceeds one half at this same base.
The margin charged above one half is 3/(4*N*) for even *N* and 1/(4*N*) for odd *N*.

[Lean module](../../../NormalityChecker/Phase99StrictHalf.lean) ·
[Phase 98 trace interface](../../../NormalityChecker/Phase98QuadraticTrace.lean) ·
[D0 paper construction](../../../reviews/phase98/D0-blind.md) ·
[D1 and D2 paper proofs](../../phase98/HalfThreshold/README.md)

[GF-713](../../phase98/QuadraticLean/README.md) covered each fixed tolerance
below one half for sufficiently large horizons. The new step is to put time two
on the same side of zero as all the odd times, with a strict bound at every
horizon from three onwards. No equidistribution theorem enters D0.

## Exact conclusions

The declarations below use the namespace `NormalityChecker.Phase99StrictHalf`,
with `NormalityChecker.Phase98Quadratic` open and the section variables
`{x : ℝ} (D : QuadraticUnitData x)`. Only declarations using `D` take this
parameter. The first three signatures require no unit or steering input.
The symbol `phi` denotes (1 + √5)/2.

~~~lean
theorem quadratic_irrational_strict_half {A : ℕ} {B C : ℤ} (hA : 1 ≤ A)
    (hx : Irrational x) (h : (A : ℝ) * x ^ 2 + B * x + C = 0) :
    ∀ N : ℕ, 3 ≤ N → ∃ b : ℕ, 2 ≤ b ∧ 1 / 2 < starDiscrepancy b x N ∧
      1 / 2 < radixDiscrepancy b x N ∧
      ((N / 2 + 1 : ℕ) : ℝ) / N - 1 / (4 * N) < starDiscrepancy b x N

theorem sqrt_two_strict_half :
    ∀ N : ℕ, 3 ≤ N → ∃ b : ℕ, 2 ≤ b ∧ 1 / 2 < starDiscrepancy b (Real.sqrt 2) N ∧
      1 / 2 < radixDiscrepancy b (Real.sqrt 2) N ∧
      ((N / 2 + 1 : ℕ) : ℝ) / N - 1 / (4 * N) < starDiscrepancy b (Real.sqrt 2) N

theorem phi_strict_half :
    ∀ N : ℕ, 3 ≤ N → ∃ b : ℕ, 2 ≤ b ∧ 1 / 2 < starDiscrepancy b phi N ∧
      1 / 2 < radixDiscrepancy b phi N ∧
      ((N / 2 + 1 : ℕ) : ℝ) / N - 1 / (4 * N) < starDiscrepancy b phi N
~~~

## Why the extra observation works

1. **Unit and conjugate.** `exists_pell_data` retains the Pell witnesses from
   the construction of `Phase98Quadratic.exists_unitData_of_quadratic`.
   The discriminant Δ = *B²* − 4*AC* equals (2*Ax* + *B*)². Irrationality
   makes Δ positive and nonsquare. Mathlib's `Pell.exists_of_not_isSquare`
   supplies a nontrivial solution. Taking absolute values gives *t*, *v* ≥ 1,
   *t²* − Δ*v²* = 1 and *u* = *t* + *v*√Δ > 1. The other root is
   *x̄* = −*B*/*A* − *x*. Both signs of 2*Ax* + *B* are handled when building
   `QuadraticUnitData.ofInitial`. Its integer recurrence `pairSeq` gives
   the traces of *Axuⁿ*. Write *Uₙ* = *uⁿ* + *u⁻ⁿ* for `traceSeq D.t₁ n`.
2. **Laurent coefficients.** `Laurent` is `AddMonoidAlgebra ℤ ℤ`.
   `eval` is a ring homomorphism at each nonzero real argument.
   `paired_expansion` separates `central p = p.coeff 0` and pairs the
   coefficients at *j* and −*j* under `Symmetric p`. The convolution estimate
   `l1Norm_mul_le` holds for arbitrary signed coefficients. For a polynomial
   of `OddShape`, `OddShape.power` proves nonnegativity, a positive coefficient
   at frequency *i* in power *i*, and the support parity. Hence
   `OddShape.l1Norm_pow` identifies the absolute coefficient sum with *f*(1)ⁱ.
   This extends the one-pair calculation of `odd_binomial_pairing`.
3. **Tuned square.** For *m* ≥ 1, `pell_power` gives positive integers
   *a*, *c* with *uᵐ* = *a* + *c*√Δ and *u⁻ᵐ* = *a* − *c*√Δ.
   Use the following `poly a c Δ.toNat`.

~~~math
f(Z)=a(Z+Z^{-1})+c\sum_{h=1}^{\Delta}(Z^{2h+1}+Z^{-(2h+1)}).
~~~

Every odd power has zero central coefficient by `OddShape.odd_central`.
In the square each new frequency pair contributes exactly 2*c²* because
its positive frequency exceeds all the previous ones. Thus `square_step`,
`poly_square` and `square_trace` give

~~~math
[Z^0]f^2 = 2(a^2+\Delta c^2) = U_{2m}.
~~~

The nonzero square term is essential. It is compatible with the even-power
obstruction in [GF-708](../../phase97/NativeSearch/README.md).

### The base and both error bounds

Let *g* = |*x* − *x̄*|, *s* = 1 if *x̄* < *x* and −1 otherwise, and
*ε* = 1/(8*N*). For *C* ≥ 0, `scale D C ε` is the first positive trace index
with *Uₖ* ≥ ⌈*C*/*ε*⌉ + 1. Since *uᵏ* > *Uₖ* − 1, this gives *C*/*uᵏ* < *ε*.
`halfScale` rounds half this index up, so 2*m* is the first positive even
index reaching the threshold. The formal choice uses the actual gap *g*.
The paper uses Δ as an upper bound and may select a different base.

Take *m* from *C* = *A²g*, then set *H* = *A f*(1) and choose *k* from
the following value.

~~~math
C = g H^{N-1}.
~~~

The base in `polyBase_cast` is

~~~math
b = A f(u^k) = A\left(a U_k+c\sum_{h=1}^{\Delta} U_{k(2h+1)}\right).
~~~

The following generator theorem exposes the choices used by the wrapper.

~~~lean
theorem d0_generator {d t v : ℤ} (P : PellData D d t v) (hne : D.xbar ≠ x)
    {N : ℕ} (hN : 3 ≤ N) :
    let ε : ℝ := 1 / (8 * N)
    let m := halfScale D ((D.A : ℝ) ^ 2 * |x - D.xbar|) ε
    ∃ a c : ℤ, 1 ≤ a ∧ 1 ≤ c ∧ D.u ^ m = a + c * Real.sqrt d ∧
      let H := D.A * eval 1 one_ne_zero (poly a c d.toNat)
      let k := scale D (|x - D.xbar| * H ^ (N - 1)) ε
      let b := polyBase D a c d.toNat k
      2 ≤ b ∧ ((N / 2 + 1 : ℕ) : ℝ) / N - 1 / (4 * N) < starDiscrepancy b x N
~~~

For *pᵢⱼ* the coefficient of *Zʲ* in *fⁱ*, `paired_trace`,
`trace_expansion`, `tail_bounds` and `observation` prove that for every
1 ≤ *i* < *N* an integer *Mᵢ* satisfies

~~~math
b^i x = M_i + A^i p_{i,0} x + s r_i,
\qquad r_i = g A^i \sum_{j>0}p_{i,j} u^{-kj}.
~~~

The positive coefficient at *j* = *i* makes *rᵢ* strictly positive.
Each weight is at most *u⁻ᵏ*, so

~~~math
0 < r_i \le \frac{g H^i}{u^k} \le \frac{g H^{N-1}}{u^k} < \varepsilon.
~~~

This includes the last observation even when
*f* depends on the horizon. At time two, `middle_residual` replaces
*A² U₂ₘ x* by an integer plus *s A²g* / *u²ᵐ*, of absolute value below *ε*.
The signs agree, and the combined magnitude is strictly below 2*ε*.

`hits` inserts time two into the odd indices below *N*. Its cardinality
is ⌊*N*/2⌋ + 1. In `cluster` and `strict_count`, take a width strictly
between the largest of these finitely many errors in absolute value and
2*ε*. The positive side gives excess on the initial interval of that width.
The negative side gives deficit on the complement of the terminal interval.
The Phase 98 shift and discrepancy lemmas handle the half-open endpoints.
The spare width gives strict inequality even though those lemmas are non-strict.

## Conditional steering bridge

**Kernel-verified implication · Conditional on the supplied multiplier.**
Here `side D` unfolds to `if D.xbar < x then 1 else -1`. The caller supplies
*q* before *k* is chosen.

~~~lean
theorem conditional_steering {N q : ℕ} (hN : 3 ≤ N) (hq : 1 ≤ q)
    (h : 0 < Int.fract (2 * side D * (D.A : ℝ) ^ 2 * x * (q : ℝ) ^ 2) ∧
      Int.fract (2 * side D * (D.A : ℝ) ^ 2 * x * (q : ℝ) ^ 2) < 1 / (16 * (N : ℝ))) :
    ∃ k : ℕ, 1 ≤ k ∧ 2 ≤ D.A * q * (traceSeq D.t₁ k).toNat ∧
      ((N / 2 + 1 : ℕ) : ℝ) / N - 1 / (8 * N) <
        starDiscrepancy (D.A * q * (traceSeq D.t₁ k).toNat) x N
~~~

Use the same argument with `poly q 0 0`, whose square has central
coefficient 2*q²*. Write the signed central term as its floor plus the
given positive fractional part, then multiply back by the sign.
`steering_ne` rules out equal embeddings because in that case the trace
at zero would make the steering argument integral. Each of the two errors
costs less than 1/(16*N*). This gives the D2 charge of 1/(8*N*).
Existence of a suitable multiplier is a separate input to this route.

## Controls and limits

| Lean control | Check |
|---|---|
| `initial_control`, `central_zero_control` | Time zero is the fractional part of *x*, has central coefficient one, and is excluded from the forced hits. |
| `poly_square`, `square_trace`, `middle_residual` | The square retains its full central trace and incurs a second error. |
| `negative_side_control`, `neg_sqrt_two_control` | The sign for −√2 is negative, and the strict conclusion holds at that root. |
| `nonmonic_control` | √2/2 is treated via 2*x²* − 1 = 0 with multiplier two. |
| `short_horizon_control` | At *N* = 3 the forced times are exactly 1 and 2, and the star bound for √2 is strictly above 7/12. |

**Paper proof.** For fixed quadratic data, the D0 paper gives an
*Oₓ*(*N* log *N*) output bit count and a polynomial bit-time construction.
The Lean proof uses real ceilings in its thresholds. A machine-cost theorem
would require exact evaluation or replacement of these ceilings, size bounds
for all intermediates and the cost of the integer recurrences. The
[GF-697 permutation compiler](../../phase96/BinarySearch/README.md#4-a-single-permutation-for-arbitrary-polynomial-lists)
and its complexity claims remain separate paper deductions.

**Open scope.** The base varies with *N*. The proof gives neither a 2ᴺ cap
nor a fixed positive improvement over one half. It makes no fixed-base digit
claim and changes no benchmark status. Cross-model review is not independent
human peer review.

## Hail replay

The isolated build used Lean 4.36.0 and Lake 5.0.0 at base
`eb2eff04c5f8a7b7a6ac23d3aed79384bead77bf` with this module added.
Use a disposable copy with a private dependency cache and the pinned Lean
toolchain on the search path. Until integration, add
`"NormalityChecker.Phase99StrictHalf",` immediately after the Phase 98
quadratic trace entry in the **scratch copy only** of `lakefile.toml`.
Save the audit below as `Scratch.lean` there. Run from that copy.

~~~sh
lake build --wfail NormalityChecker.Phase99StrictHalf
lake env lean -DwarningAsError=true NormalityChecker/Phase99StrictHalf.lean
lake env leanchecker -v NormalityChecker.Phase99StrictHalf
lake env lean -DwarningAsError=true Scratch.lean
~~~

All four commands passed. The module has **64 public source declarations**
(48 theorems, 13 definitions, two structures and one abbreviation).
The environment contains **95 visible names** including 71 theorems and
**178 total constants** including generated declarations. The audit checked
all 178 before filtering names for the visible count. The dependency counts
overlap. They were 178 for `propext`, 150 for `Classical.choice` and 177
for `Quot.sound`, with no other axioms.

~~~lean
import NormalityChecker.Phase99StrictHalf
import Lean.Util.CollectAxioms

open Lean in
run_cmd do
  let env ← getEnv
  let some idx := env.getModuleIdx? `NormalityChecker.Phase99StrictHalf
    | throwError "missing module"
  let names := env.header.moduleData[idx.toNat]!.constNames
  if names.isEmpty then throwError "empty module"
  let allowed := [``propext, ``Classical.choice, ``Quot.sound]
  let mut visible : Nat := 0
  let mut thms : Nat := 0
  let mut counts : Array Nat := #[0, 0, 0]
  for n in names do
    let axs ← collectAxioms n
    if axs.any (fun a => !allowed.contains a) then
      throwError "unexpected dependency at {n} {axs}"
    for i in [:3] do
      if axs.contains allowed[i]! then counts := counts.modify i (· + 1)
    if !isPrivateName n && !n.isInternal then
      visible := visible + 1
      if (env.find? n).any (·.isTheorem) then thms := thms + 1
  logInfo m!"total {names.size}, visible {visible}, visible theorems {thms}"
  logInfo m!"{allowed} dependency counts {counts}"
~~~

Discard the entire scratch copy after replay.
