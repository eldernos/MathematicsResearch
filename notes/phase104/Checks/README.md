# Finite checks for the two tolerance laws

**Finite certificate.** [Moving](../Moving/README.md) and
[Cancellation](../Cancellation/README.md) give paper proofs. The
[checker](check.py) independently tests particular finite identities,
inequalities and counterexamples to shortcuts. It gives no uniform onset,
almost-sure conclusion, optimal coefficient or result about a named number.

Run from this directory with Python 3 and the standard library. Both runs
must exit successfully with empty standard error and agree byte for byte
with the [recorded output](expected.txt).

~~~sh
set -eu
python3 -I -B check.py > plain.out 2> plain.err
python3 -I -B -O check.py > optimized.out 2> optimized.err
test ! -s plain.err
test ! -s optimized.err
cmp expected.txt plain.out
cmp expected.txt optimized.out
~~~

All inputs are in the script. It raises explicit exceptions in both modes.
Arithmetic uses integers and fractions. To enclose log *x* for *x* ≥ 1,
put *y* = (*x*−1)/(*x*+1). Sum 2*y*ⁱ/*i* for odd *i* from 1 through 35.
Replacing every remaining denominator by 37 gives the upper error
2*y*³⁷/(37(1−*y*²)). Both bounds must give the same ceiling whenever
the script extracts one from a logarithm.

## Paths and endpoints

For [Cancellation §3](../Cancellation/README.md#3-resolving-a-monomial)
take two sites, arc [224,32) modulo 256, initial mesh 8 and three
individual refinements per branch. A closed support has diameter at most
16, so testing its two ends decides constancy. At a left touch the value
agrees with the interior by the half-open convention. The enumeration
retains all 3,384 leaves with their multiplicities, tests the partition and
both bounds on 64 pairs including the endpoints and half-unit neighbors,
and integrates each hat using its mesh divided by 256.

Independently, propagate uniform center mass with child probabilities
1/2, 1/4, 1/4. Nesting makes unresolved mass at depth *u* equal to
Pr(*T* > *u*) for one resolution time *T*. Convolving the two laws gives
Pr(*T*₁ + *T*₂ > 3) = 9/256, exactly the integrated gap. Independence here
belongs to product length.

For [Moving](../Moving/README.md#means-and-flags), use circumference 1024,
radius 1 and translation 2 on meshes 32, 16, 8, 4. Test arcs from zero
of lengths 1/2, 256 and 2047/2, including saturation of the enlargement.
Each endpoint has at most two centers within one mesh plus the radius.
Aligning it with a grid point admits three and breaks that count.

## Signed products and costs

With 768 sites at the two endpoints of [0,1/2), every nonempty monomial
has bounds [0,1] at budget zero. Put *X* = hits − 384 and *u* = *X*/128.
The checker expands 1 + *u* + *u*²/2 on binary inputs and tests every
hit count. At 384 hits the value is one. Using all lower labels gives
5/2, already too large. Exchanging labels on negative coefficients gives
a valid lower bound −1213/128, whose square exceeds one. Thus two such
lower bounds cannot be multiplied. This degree-two example isolates the
sign issue. It does not use the large approximation degree in §4.

The [§6 telescoping inequality](../Cancellation/README.md#6-returning-to-the-restricted-weight)
holds for all 64 ordered triples drawn from this example, a zero factor,
a zero value bracketed by −1 and 2, and the constant one. For the empty
arc the centered power mark has mean zero. Dividing by that mean is
undefined, while the ordinary normalizer is one.

On seven bits the checker reconstructs a fourth-degree Taylor polynomial,
a squared mark and their product by binomial inversion at all eight hit
counts. The reduced degree is six and the coefficient sum weighted by
32 to the support size satisfies the product bound. Separately, at
ε = 1/1000 and *m* = 2²⁰ + 5 the final block has four sites. The script
checks the ceilings, Taylor and moment margins and the coefficients of
1 and log *x*ₗ in the cost estimate. It uses 2 < exp(1) < 3. It also
checks the last-block numerical margins and the Moving overhead at
*m* = 2¹⁰²⁴.

## Tilts, partitions and offsets

* At ε = 1/1000 the entropy derivative is negative at 49966/100000
  and positive at 49967/100000. With ρ = 1/2 the script checks the
  adjacent tilts, curvature bounds, strict band slack, cap and tail cost.
  Uniqueness of the minimizer uses the paper's convexity argument.
* At *N* = 2⁴⁸ and ε = 1/1024 use bases with binary logarithms 1, 1920,
  2²⁸ and 2²⁹. Check residue coverage, original starts, effective
  bandwidth and local scales by block endpoints. These cases include a
  split at base two, a step-one split, an intact row and a row above the
  cutoff. Small partitions also test a single group absorbing a remainder.
* At *N* = 2¹²⁰, ε = 1/1024 and ρ = 1/2, the small-base omission is
  3,981,379,129 sites and the forcing test omits 84 + 1. Check the loss
  of hits, Fourier saving and powers after paying for the tolerance grid.
  With test length 1/2, equality at *N*(1/2 + ε) passes. A strict excess
  at the shortened length alone can still fall below that count.
* Two smaller algebraic tests isolate the offsets. Among the 6⁴ ordered
  sums from ±8, ±16, ±32 there are 114 zeros. Every nonzero sum is
  divisible by 8. At scale *S* = 40·84 the inequality *Sr* ≥ (log *N*)²
  holds for *r* = 84 and fails for *r* = 1. This scale tests only the
  exponent, outside the stated single-logarithm cutoff.

## Quantifiers and common samples

* Declare an exception when *N*ε⁴ ≤ 1. At fixed ε these stop after
  ⌊ε⁻⁴⌋, but ε = *N*⁻¹ᐟ⁴ always gives equality. The script checks four
  such points. Separately, 32 disjoint singleton exceptions on 1024
  equiprobable atoms require the full grid factor. These are logical
  examples, with no discrepancy law assumed.
* In the [step schedule](../Moving/README.md#simultaneous-schedules-and-persistence)
  starting at *n* = 4 and repeatedly squaring, the scale increases
  within each step. At *N* = *n*² − 1 the frozen minimum is
  *N*/√*n*. The next step starts at scale *n* and subsequent step minima
  increase, so the moving tail infimum is exactly *n*. The checker
  compares the first five endpoints.
* Take base 1001 first, *x* = 1/10⁶ and ε = 1/1000. The first 1000
  points pass star discrepancy although the even progression fails.
  At 1001 points the repeated first point forces failure. Thus a local
  failure need not imply global failure, and instantaneous passage need
  not persist even with frozen tolerance.
* On a uniform 64-point grid, 2⁴ and 4² give the same multiplier.
  Independent shifts of ±1/8 give joint hit probability 3/8 for [0,1/2).
  Drawing a fresh sample for each row gives 1/4. This is an exceptional
  pair with discrete noise.
* For the density 15/16 + *F*₈₁/16 with the [Fejér kernel of §10](../Cancellation/README.md#10-what-fails-for-unrestricted-weights),
  translate an 81-element interval by 0, 9, 27 and 36. Its overlap
  matrix divided by 81 is a Gram matrix. Mixing with the identity gives
  the density's character Gram matrix, positive semidefinite with
  constant-vector Rayleigh quotient 41/36. This verifies one component
  calculation only. The infinite density and its tail require the paper proof.
