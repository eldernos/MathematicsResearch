# Strict extreme discrepancy for √34, √3 and quadratic targets

**Kernel-verified.** For *x* = √34 or √3 and each integer *N* ≥ 5, some integer
base *b* ≥ 2 satisfies

```math
D_N(x;b) > \frac34 + \frac{1}{8N}.
```

Here [extreme discrepancy](../../../NormalityChecker/BinaryDiscrepancy.lean#L10-L13)
is the supremum, over half-open intervals [*s*, *t*) in [0, 1), of the absolute
difference between the fraction of samples in the interval and its length.
The samples are the fractional parts of *b*ⁱ*x* for 0 ≤ *i* < *N*, including
the common observation at time zero. The base may depend on *x* and *N*.

The [Lean module](../../../NormalityChecker/Phase100SteeringClosure.lean) also proves
this for every real *x* given by *Ax* = *m* + *n*√*D*, where *A* ≥ 1 is natural,
*m*, *n* are integers, *n* ≠ 0 and *D* ≥ 2 is a nonsquare natural number.
For this conclusion assume either of the following integer equations has a
solution with the indicated positive denominator.

| Field norm | Equation | Lean proof for coordinates | Special case *x* = √*D* |
| --- | --- | --- | --- |
| −1 | *a*² − *D* · *b*² = −*d*², *d* ≥ 1 | [quadratic_strict_of_norm_neg_one](../../../NormalityChecker/Phase100SteeringClosure.lean#L145) | [sqrt_strict_of_norm_neg_one](../../../NormalityChecker/Phase100SteeringClosure.lean#L223) |
| −2 | *p*² − *D* · *q*² = −2*r*², *r* ≥ 1 | [quadratic_strict_of_norm_neg_two](../../../NormalityChecker/Phase100SteeringClosure.lean#L210) | [sqrt_strict_of_norm_neg_two](../../../NormalityChecker/Phase100SteeringClosure.lean#L230) |

## Why the steering hypothesis disappears

The two [Phase 99 trace implications](../../../NormalityChecker/Phase99OppositeNorms.lean#L1433)
use a unit, a compatible quadratic order, and either opposite norms or a
[norm −2 autocorrelation](../../../NormalityChecker/Phase99OppositeNorms.lean#L1946).
Write *A* for the target multiplier and *d* for the common denominator in the
chosen record. At time four the signed central term is β*Q*⁴, where
β = −12*d*⁴*A*⁴*x* for opposite norms and β = +12*d*⁴*A*⁴*x* for norm −2.
Both *d* and *A* are positive. Hence 12*d*⁴*A*⁴ is a nonzero integer and either
signed multiple of irrational *x* is irrational.

Apply [exists_small_fract_fourth](../../../NormalityChecker/Phase99WeylSteering.lean#L167)
to that signed β with width ε = 1/(32*N*). It supplies an integer *Q* ≥ 1
with 0 < {*βQ*⁴} < ε, where braces denote fractional part. Negating an
irrational argument exchanges the two sides of the nearest integer, so the
sign matters. This is exactly the input used by
[oppositeNorm_strict and normNegTwo_strict](../../../NormalityChecker/Phase100SteeringClosure.lean#L35-L52).
Irrationality is essential to this step. For instance, zero target and zero
conjugate give integral zero traces but never a positive fractional part.

For clarity, the [trace argument](../../phase99/OppositeNorms/README.md)
chooses the unit power after *Q* so the base is integral and at least two
and all relevant errors have magnitude below ε. The central term vanishes
when 4 ∤ *i*. At *i* = 4 the chosen fractional part adds less than ε to the
error. Thus all these samples lie within distance 2ε of zero on the circle.
Time four is available because *N* ≥ 5. The number of designated samples is
*H* = *N* − ⌈*N*/4⌉ + 1, with 4*H* ≥ 3*N* + 1.
Since the set is finite, choose a radius smaller than 2ε still containing
every designated sample. The complementary interval then gives

```math
D_N(x;b) > \frac{H}{N} - 4\varepsilon
          \ge \frac34 + \frac{1}{8N}.
```

This [strict radius estimate](../../../NormalityChecker/Phase99OppositeNorms.lean#L770)
also covers *N* = 5, when the second inequality is equality.

## From integer coordinates to compatible records

[exists_sqrt_order](../../../NormalityChecker/Phase100SteeringClosure.lean#L84)
uses Mathlib's Pell theorem. Take absolute values of a nontrivial solution
*s*² − *D* · *v*² = 1, so *v* ≥ 1 and *s* ≥ 2. Then *u* = *s* + *v*√*D* > 1,
its inverse is *s* − *v*√*D* and its trace is 2*s* ≥ 3. In the order ℤ[√*D*]
the generator has trace zero and norm −*D*. Both *Ax* and its product with
*u* have integral traces. These give the two initial values for the unit
trace recurrence, with conjugate (*m* − *n*√*D*)/*A*. Irrationality of √*D*
and *n* ≠ 0 imply irrationality of *x*.

* For norm −1, take α = *a* + *b*√*D*. It already lies in the order with
  norm −*d*². Dividing by *d* explains the rational norm −1 hypothesis.
* For norm −2, write *z* = *p* + *q*√*D*, *t* = *z*/*r* and *h* = *t*²/2.
  Since *t* times its conjugate is −2, *h* is positive in the first embedding,
  has norm one and satisfies *t* + *h*·conjugate(*t*) = 0. The
  [common denominator](../../../NormalityChecker/Phase100SteeringClosure.lean#L166)
  *d* = 2*r*² gives *dt* = 2*r z* and *dh* = *z*², both in the same order.

**Paper proof of the coordinate reduction.** An arbitrary irrational element
of ℚ(√*D*) has rational coordinates in the basis 1, √*D*, with nonzero
second coordinate. Multiplying by a positive common denominator gives the
displayed target equation. Clearing a separate denominator of a field norm
witness gives the corresponding integer equation. The Lean statements start
with these equations. They cover non-root targets in this form and leave
the translation from abstract field membership to coordinates on paper.
They make no claim for fields lacking both norm witnesses.

## Comparison with the blind review and limits

The [A0 review](../../../reviews/phase100/A0-blind.md) identified the two
general deductions and three concrete routes. The original
[H-24, H-25 and H-29](../../phase99/OwnerReplay/OwnerReplay.lean#L234-L253)
remain conditional. The new concrete statements assume only *N* ≥ 5.

| Lean theorem | Record | Signed β |
| --- | --- | --- |
| [sqrt34_strict](../../../NormalityChecker/Phase100SteeringClosure.lean#L61) | `sqrt34OppNormFive`, α = 3 + √34 | −7500√34 |
| [sqrt34_strict_three](../../../NormalityChecker/Phase100SteeringClosure.lean#L66) | `sqrt34OppNormThree`, α = 5 + √34 | −972√34 |
| [sqrt3_strict](../../../NormalityChecker/Phase100SteeringClosure.lean#L71) | `sqrt3NormNegTwo`, *t* = 1 + √3 | +12√3 |

The two √34 proofs have identical conclusions. No relation between their
bases is asserted. Qualitative Weyl steering gives no polynomial search
ceiling for *Q*, no output bit-length bound, no search-free algorithm or
runtime guarantee, and no cap *b* ≤ 2ᴺ. The circular argument allows hits
on both sides of zero. A star discrepancy bound above 3/4 + 3/(16*N*)
requires separate one-sided estimates. These and the cost claims in
[GF-720](../../phase99/OppositeNorms/README.md) retain their own evidence
levels. The gain tends to zero. There is no fixed-base normality or
nonnormality conclusion and no benchmark status change.

## Hail verification

Lean 4.36.0 with Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.
Both Phase 99 imports built with `lake build --wfail`. The new module and a
separate importing consumer compiled with `-DwarningAsError=true` and zero
warnings. The consumer compared all ten public proposition types by
reflexivity and checked the three concrete proofs for the named records.
It also instantiated both coordinate theorems away from square roots.
Changing the steering sign, dropping the horizon bound and substituting
star discrepancy each failed the corresponding type comparison. Such
failures distinguish statements and do not refute stronger conjectures.

| Count | Scope |
| ---: | --- |
| 10 | Public theorem declarations in source |
| 10 | Manifest-indexed by the [declaration filter](../../../scripts/readme_theorems.lean#L23-L40) |
| 10 | User-visible names after excluding private and internal names |
| 40 | All module declarations checked by `Lean.collectAxioms`, including generated names |

The union of dependencies was exactly `propext`, `Classical.choice` and
`Quot.sound`, with zero uses of `sorryAx`. Kernel replay with
`lake env leanchecker -v` covered the new module and all 27 imported
project modules. The audit concerns this import closure. Cross-model review
and kernel replay are not independent human peer review.
