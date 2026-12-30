# How large a base forces these finite discrepancies?

**Kernel-verified.** Let *x* be either irrational real root of *Ax² + Bx + C = 0*,
where *A*, *B*, *C* are integers and *A* ≥ 1. Put *L* = ⌈log₂(*N* + 1)⌉.
There is a natural number *K* depending only on the fixed data such that
every *N* ≥ 3 admits an integer *b* satisfying all three inequalities

~~~math
2\le b\le 2^{KN(L+1)},\qquad
D_N^\star(x;b)>\frac{\lfloor N/2\rfloor+1}{N}-\frac1{4N},\qquad
D_N^\star(x;b)>\frac12.
~~~

For [norm −1 unit data](../../../NormalityChecker/Phase99MixedTraces.lean)
there is a possibly different *K* such that for every *N* ≥ 2 some integer *b* satisfies

~~~math
2\le b\le 2^{KN^2},\qquad D_N(x;b)>\frac34-\frac{13}{16N}.
~~~

The [Lean proofs](../../../NormalityChecker/Phase100QuadraticSize.lean) are in
`NormalityChecker.Phase100QuadraticSize`. The first statement is
`quadratic_irrational_strict_half_bounded`, the second
`NormNegOneUnitData.unsteered_bounded`. In both, *K* precedes the universal
quantifier on *N*, and the height and discrepancy inequalities share one
existentially quantified *b*. These four specializations have no input hypotheses
beyond the stated horizon. Here φ = (1 + √5)/2.

| Input | Strict half, *K* | Unsteered mixed, *K* |
|---|---|---|
| √2 | 24 · `sqrt_two_strict_half_bounded` | 13 · `sqrt_two_unsteered_three_quarters_bounded` |
| φ | 60 · `phi_strict_half_bounded` | 12 · `phi_unsteered_three_quarters_bounded` |

## A five-point example

Take √2 and *N* = 5. The strict-half construction gives *m* = 2, *a* = 17,
*c* = 12, *H* = 82 and *k* = 13. With *U* the trace sequence starting at
2, 6, the base is 17*U*₁₃ + 12(*U*₃₉ + *U*₆₅), a 169-bit integer.
In the [finite certificate](expected.txt), the five rows of the orbit
lie in the open intervals (*j*/10¹², (*j* + 1)/10¹²) for successive *j* equal to

~~~text
414213562373, 5368, 2450978551, 23490787, 90023468184
~~~

Times 1, 2 and 3 lie in [0, 1/20), giving the designated count 3.
The computed star discrepancy lies between 0.709976 and 0.709977.
The mixed construction at this horizon has *k* = 15 and *m* = 6.
Its 115-bit base gives extreme discrepancy above 0.770547 and star
discrepancy below 0.399985. The transcript includes both full bases and
the corresponding two orbits for φ.

## What the height condition adds

The observations are *yᵢ* = *bⁱx* − ⌊*bⁱx*⌋ for 0 ≤ *i* < *N*, including
time zero and using the floor convention also for negative inputs. For a
half-open interval *I* in [0, 1), take the absolute difference between its
sample fraction and length. The supremum over [0, *t*) is
`Phase93Range.starDiscrepancy`. Over all intervals it is `radixDiscrepancy`,
equivalently the supremum of positive excess over circular arcs since a
wrapping arc has a linear complement.

The [blind review](../../../reviews/phase100/C0-blind.md) explains the
qualitative Weyl objection. For fixed *N* ≥ 2, every nonzero integer linear
combination of *bx*, …, *b*⁽ᴺ⁻¹⁾*x* has irrational leading coefficient as a
polynomial in *b*. Polynomial equidistribution therefore allows all positive
times to approach any prescribed point together. Approaching *y₀* gives
supremum 1 for extreme discrepancy. Approaching zero or one gives the
(*N* − 1)/*N* star contribution, and approaching *y₀* gives both endpoint
contributions. Splitting an initial interval according to whether it contains
*y₀* gives the matching upper bound. Thus the unrestricted star supremum is
max((*N* − 1)/*N*, *y₀*, 1 − *y₀*). This argument supplies no cut-off of
the displayed size. Here the successful integers come from trace recurrences
with controlled indices. No priority claim or comparison with general
quantitative equidistribution bounds is needed.

## Proof of the strict-half height

Use [Phase 98](../../../NormalityChecker/Phase98QuadraticTrace.lean) data
with conjugate *x̄*, gap *G* = |*x* − *x̄*| and positive norm-one unit
*u* = *t* + *v*√*d* > 1 with positive integral Pell coordinates.
The unit trace *T* = *u* + 1/*u* is an integer ≥ 3.
The traces of *Axuⁱ* are integral. The unconditional theorem obtains these
data with *d* = *B²* − 4*AC* by `exists_pell_data`. The general
`QuadraticUnitData.strict_half_bounded` requires Pell data and *x̄* ≠ *x*.

Write *U*₀ = 2, *U*₁ = *T* and *U*ⱼ₊₂ = *T U*ⱼ₊₁ − *U*ⱼ.
Let *S*(*C*) be the first positive index with *U*ⱼ ≥ ⌈8*NC*⌉ + 1.
Minimality, including the index-one case, gives

~~~math
u^{S(C)}\le U_{S(C)}\le T(\lceil8NC\rceil+1)\le T(8NC+2).
~~~

The [D0 generator](../../../NormalityChecker/Phase99StrictHalf.lean) takes
*m* = ⌈*S*(*A²G*)/2⌉, *uᵐ* = *a* + *c*√*d*, *H* = 2*A*(*a* + *dc*) and
*k* = *S*(*G H*⁽ᴺ⁻¹⁾). Its integer base is

~~~math
b=A\left(aU_k+c\sum_{h=1}^d U_{k(2h+1)}\right).
~~~

Odd powers have vanishing constant coefficient. At time two the coefficient
before the factor *A²* is 2(*a²* + *dc²*) = *U*₂ₘ. Its conjugate residual
and the noncentral error are each strictly below 1/(8*N*) in magnitude,
on the side determined by *x* − *x̄*. The [counting proof](../../phase99/StrictHalf/README.md)
uses the odd indices and time two, charging 1/(4*N*) in all. This gives a
strict improvement at each horizon with a margin tending to zero.

Set *M* = *T*(8*A²G* + 2) and *F* = 2*A*(*d* + 1)*M*. For any *R* ≥ *FN*,
the first scale gives *a*, *c* ≤ *uᵐ* ≤ *MN*, so 1 ≤ *H* ≤ *R*.
The second gives *uᵏ* ≤ *MN H*⁽ᴺ⁻¹⁾ ≤ *Rᴺ*. Bounding every trace by twice
the largest positive power proves `d0_height` for these exact indices,

~~~math
b\le H(u^k)^{2d+1}\le R^{(2d+2)N}.
~~~

In `QuadraticUnitData.strict_half_of_budget` choose *s* ≥ 1 with
4*F* ≤ 2³ˢ. Since *L* ≥ 2, 3*s* + *L* ≤ 2 + *s*(*L* + 1), so one can
take *R* = 2<sup>*s*(*L* + 1)</sup> and *K* = (2*d* + 2)*s*. For √2 use *d* = 2,
*u* = 3 + 2√2, *s* = 4. For φ use *d* = 5, *u* = 9 + 4√5, *s* = 5.
The latter choice has integral Pell coordinates and initial traces of
φ*uⁱ* equal to 1 and 29. Both use *A* = 1.

## Proof of the mixed height

Here *u* > 1 has positive integer trace *u* − 1/*u* and the required
integer traces are *A*(*xuⁱ* + *x̄*(−1/*u*)ⁱ). The proof needs only this
data interface. Take *m* = 2⌈*N*/2⌉ and the least positive odd *k* with
*z* = *uᵏ* > *T* = 32*NG*(4*A*)ᴺ. Consecutive odd powers differ by a
factor *u²*, hence *z* ≤ *u²* max(1, *T*). The signed unit traces *V* start
at 2, *u* − 1/*u* and use the plus recurrence. The base is
*A*(*V*ₖ + *V*ₖₘ). For integers *r*, *j* with

~~~math
u^2(32G+1)\le2^{2r},\qquad 4A\le2^j,
~~~

`NormNegOneUnitData.bounded_index` gives *z* ≤ 2<sup>(*r* + *j* + 1)*N*</sup>
using *N* ≤ 2ᴺ and *N* ≥ 2. Since 2*m* ≤ 3*N* and *b* ≤ 4*A zᵐ*,
`NormNegOneUnitData.unsteered_of_budget` accepts any
2*K* ≥ *j* + 3(*r* + *j* + 1). Use *j* = 2 and respectively
(*u*, *r*) = (1 + √2, 5) and (φ, 4).

For 0 < *i* < *N* ≤ *m*, the two frequencies must balance separately.
The [signed central coefficient](../../phase99/ThreeQuartersLean/README.md)
vanishes when 4 does not divide *i*. Those ⌊3*N*/4⌋ points are strictly
within 1/(32*N*) of an integer. A slightly smaller circular arc around
zero still covers them, giving the strict bound after charging at most
3/(4*N*) for rounding and 1/(16*N*) for arc length. The theorem approaches
three quarters from below and guarantees every fixed smaller tolerance
eventually. It neither asserts a star bound nor guarantees the endpoint.


## Resource accounting and scope

**Kernel-verified** height *b* ≤ 2ᴱ gives at most *E* + 1 binary digits,
including the possible power of two. The new Lean module proves the two
integer inequalities and discrepancy statements above. It contains no
machine model, steering analysis or permutation compilation.

**Paper proof.** Fix the source, field, embedding and unit data, including
precomputed integer traces. Charge operations on arbitrary-length integers
by bit length, with schoolbook arithmetic. Write *W* for the indicated
upper order of the output length. The following are upper estimates for
generating one base, separate from evaluating the full orbit.

| Construction | *W* | Work before emitting the base |
|---|---|---|
| D0 | *N* log *N* | No multiplier trials, *O*(*W*) trace steps |
| Unsteered mixed | *N*² | One multiplier, *q* = 1, *O*(*W*) trace steps |
| Quartic scan then mixed | *N*² log *N* | Up to *O*ₓ(*N*²⁴) multiplier trials, then *O*ₓ(*W*) trace steps |
| [Capped trace](../../phase98/QuadraticLean/README.md) | *N* + 1 | Largest admissible trace at most 2ᴺ, separate surrogate test |

For D0, the two indices are *O*ₓ(log *N*) and *O*ₓ(*N* log *N*) since
*u* > 1 is fixed. For the mixed base the index is *O*ₓ(*N*) before steering
and *O*ₓ(*N* log *N*) with polynomially bounded *q*. One must generate
through *km*, including the large frequency. Recurrence steps multiply by
fixed integers and add or subtract on *O*ₓ(*W*)-bit operands. This costs
*O*ₓ(*W*²) bit operations in total, with *O*ₓ(*W*) bits of working storage
for a streaming implementation. Thresholds can be formed by repeated
squaring with geometrically growing lengths. Compare fixed-field surds
by signs and squaring, or compute a rounded threshold by integer square
root once. For the odd-power test a doubling and binary search using exact
quadratic powering takes *O*ₓ(*N*² log *N*) bit operations without steering,
within the quadratic-in-*W* allowance. These estimates assume multiword
arithmetic. They give no constant-time access to an entire *W*-bit word.

For strict mixed steering the coefficient is −12*A*⁴ and the target window
has width 1/(32*N*). The qualitative [Phase 99 selection theorem](../../../NormalityChecker/Phase99WeylSteering.lean)
alone gives no polynomial bound for *q*. The separate
[GF-714 paper lemma D1](../../phase98/HalfThreshold/README.md) gives the
ceiling 3 · 2²⁴⁵ *C N*²⁴ for fixed quadratic target α = −12*A*⁴*x*,
where *C* is the positive leading coefficient of its integral quadratic
equation plus ⌊√Δ⌋ + 1 for that equation's discriminant Δ. Each trial
costs *O*ₓ(log² *N*) bit operations. The resulting
[GF-715](../../phase98/MixedTraces/README.md) strict extreme bound
3/4 + 1/(8*N*) for *N* ≥ 5 uses an extra time-four hit and a final index
chosen **after** *q*. The two-sided circular scan below also permits
terminal hits, whereas the Phase 99 Lean premise specifies the initial
cell. The [GF-720 inner polynomial and one-sided norm −2 arguments](../../phase99/OppositeNorms/README.md)
remain separate paper results. [GF-697](../../phase96/BinarySearch/README.md)
uses scheduling, deduplication and rank selection to get polynomial time
in the binary trial or inverse input length. A height bound alone does
not prove that runtime. None of these changing bases gives a fixed-base
normality or nonnormality conclusion.

## Independent finite certificate

[verify.py](verify.py) uses integer pair multiplication and binary powering
to build traces. It brackets monotone index predicates by doubling and binary
search, with a finite cap of 65,536. Scans stop at the first hit and fail
after 200,000 candidates. Neither cap is used as an asymptotic theorem.
The orbit computation uses no recurrence error formula or imported verifier.

For *x* = (*a* + *c*√*d*)/*e*, compute the scaled floor at each time
independently. Put *h* = 10¹² *c bⁱ*. Integer square root gives
*j*² < *h*²*d* < (*j* + 1)², checked explicitly. Use *j* for a positive
radical and −*j* − 1 for a negative one, add the scaled rational numerator,
then floor-divide by *e*. Reducing modulo 10¹² gives the reported cell.
For sorted observations *y*₁ ≤ … ≤ *y*ₙ, let

~~~math
D^+=\max_i(i/N-y_i),\qquad D^-=\max_i(y_i-(i-1)/N).
~~~

These are the two one-sided deviations at the jumps of the empirical
distribution. Its largest absolute deviation is max(*D*⁺, *D*⁻) and its
range is *D*⁺ + *D*⁻. Sorting preserves the cell bounds even when they
overlap. Evaluate each deviation at its outward endpoints before taking
maxima and sums. Comparisons use exact fractions before rounding the
printed intervals outwards in parts per million.

1. **Worked examples.** √2 and φ start at *N* = 3 for D0 and 2 for the
   mixed theorem. Both constructions and the quartic scan also run at
   5, 8, 9, 16 and 24. All four numerical Lean height bounds are tested.
2. **Signs and denominators.** D0 covers −√2, √2/2 and φ/2 at 7, using
   *A* = 1, 2 and 2. Separate GF-714 D2 runs on √2 and −√3/2 test the
   square-steered 1/(8*N*) charge, which does not enter D0.
3. **Wrong sign.** At √3 and 5 the +12 target selects 47. Reversing the
   sign selects 75. Time four is then terminal and fails the initial-arc
   check even though the extreme bound passes.
4. **Aliasing.** At 8, shrinking *m* from 8 to 6 with *k* = 23 gives
   central coefficient 14 at time seven by signed walk enumeration.
   The actual sample misses its designated arc.
5. **Order of choices.** At √2 and 5, retaining *k* = 15 from *q* = 1
   after choosing 46 loses time three and gives extreme discrepancy below
   0.599. Reselecting *k* = 37 succeeds. At √3 with *q* = 47 the analogous
   size check compares 10 and 33.
6. **Opposite norms.** At √34 the pairs (3 + √34, 5) and (5 + √34, 3)
   use −12 times the fourth power of the denominator, giving 68 and 91
   at 5, 8 and 9. The GF-720 search-free example at 5 also checks the
   inner norm squared, *r* = 39 and a 32,734-bit base.
7. **Extreme versus star.** At √2, *N* = 8, *q* = 46 and *k* = 161,
   extreme discrepancy exceeds 0.873454 while star is below 0.498455.
8. **Time four.** The ordinary count is ⌊3*N*/4⌋ ≤ 3*N*/4. At 5 and 9 it
   gives only 3 and 6 points. In all four steered examples moving only
   time four to 1/2 drops the measured extreme discrepancy below 3/4.
   This is a controlled change of point cloud. Time four is essential to
   this designated-count proof. Other hits can help in actual orbits,
   and the tiny sufficient error radius is not a universal necessity.
9. **Lengths.** At √2 the D0, direct mixed and steered mixed lengths grow
   from 169, 115, 853 bits at 5 to 792, 1,435, 18,656 bits at 24.
   The capped *N* = 100 controls use the 9,905-bit floor approximation
   and check surrogate extreme discrepancy above 3/8. For both inputs the
   true star exceeds 7/16 but even the true extreme stays below 1/2.
   The finite measurements illustrate the resource estimates only.

## Verification receipt

Starting revision `311de9a65640007a99ac07e1a998334fea5436f7`. On Hail,
Lean 4.36.0 in a fresh isolated checkout with only the package tree copied
as a dependency cache ran the following commands.

~~~sh
lake build --wfail NormalityChecker.Phase99StrictHalf NormalityChecker.Phase99MixedTraces
lake env lean -DwarningAsError=true -o .lake/build/lib/lean/NormalityChecker/Phase100QuadraticSize.olean NormalityChecker/Phase100QuadraticSize.lean
lake env leanchecker -v NormalityChecker.Phase100QuadraticSize
~~~

The dependency build completed 7,595 jobs. The module compiled with zero
warnings and replay succeeded. A scratch Lean audit selected every constant
by exact defining module before calling `Lean.collectAxioms`. Across **62**
entries (60 theorem entries), the union was exactly
`{propext, Classical.choice, Quot.sound}` with zero `sorryAx`.
There are **11 source-public theorems**, **11 manifest-indexable** by the
[manifest filter](../../../scripts/readme_theorems.lean), and **13 user-visible**
entries after excluding private names and `Name.isInternalDetail`. The
extra two are generated `mk.congr_simp` lemmas for the imported data
structures. The weaker `Name.isInternal` exclusion gives 18. The isolated
directory was removed and its absence checked. This receipt covers the
individual module, leaving project integration and manifest regeneration
to the phase build.

From this directory, run each command on Windows or Linux.

~~~sh
python3 -I -B verify.py
python3 -I -B -O verify.py
python3 -I -B verify.py --self-test
python3 -I -B -O verify.py --self-test
~~~

Windows Python 3.12.2 and Hail Python 3.14.4 each returned exit 0, empty
stderr and zero CR bytes in both modes. The ordinary runs matched
[expected.txt](expected.txt) byte for byte. The self-tests rejected eight
corruptions for their specified reasons, including floating syntax, unchecked
assertions, a broken height and a misplaced time-four observation.
The source AST audit runs in both modes. Cross-model review is not
independent human peer review.

| Artifact | SHA-256 |
|---|---|
| Lean source | `88ec5f5b9849ae89e1494fe4f54b59cfda684749eb61fe687b95d27cdef2b20e` |
| Verifier | `91edf8492f9d735d9a4cc01b5d87e08c8c3d691b193d3fa5f065adb3dd67dc8e` |
| Expected stdout, 5,133 bytes | `1810901e831fb26fa9531aefe22e292b760fea4a8f58e3e29c4c36387e28a3fc` |
