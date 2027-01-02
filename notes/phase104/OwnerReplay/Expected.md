# From independent expectations to the checked claims

The mathematical targets below were recorded before the implementation
was read. The [consumer](OwnerReplay.lean) was written after reading the
sources. The map explains refinements to the first reading and identifies
which hypotheses have separate proofs. The [earlier specifications](../../phase103/OwnerReplay/Expected.md)
and [orbit conventions](../../phase103/OwnerReplay/Supplement.md) still
apply to the inherited records.

## Stopped brackets

For N = n+2 with n ≥ 100 use a common valid translation θ chosen before
sampling. On a rotated half-open arc of length v the target is the indicator
of at least h hits. The lower and upper sums at z+u should bracket
that indicator at z whenever every |uᵢ| ≤ N⁻¹². Their factors are translated
periodic hats. A frozen coordinate keeps its earlier hat. A child scalar
multiplies the entire descendant contribution.

* [H-82 and H-83](../../../NormalityChecker/Phase104BracketPointwise.lean)
  separate bounds in [0,1] from the sandwich. The latter works for any
  n, initial level a from 1 through the terminal level, v ≤ 1 and valid θ.
  No rotation invariance of μ is used. The consumer checks both equations
  of [node](../../../NormalityChecker/Phase104BracketTree.lean). At depth
  zero use the certain count below and the possible count above, with
  no flag. Earlier decided rows stop before the overload test. On strict
  overload the lower contribution vanishes and the upper and flag
  contributions keep the current functional.
* [H-84](../../../NormalityChecker/Phase104BracketTree.lean) identifies
  the integrated flag contribution with the very same weighted sum as
  H-64 and H-65. [H-85](../../../NormalityChecker/Phase104BracketBudget.lean)
  lets a leaf calculation use the level floor 5 and the inclusive budget
  (33/5)√(Nd) through each time d. It assumes the overhead
  (L−5)·25 log N ≤ (3/80)√N, with L the terminal level and subtraction
  in the naturals. Two rows cost (66/5)√(Nd).
* The initial expectation was a reference between perturbed binomial
  tails at v ± 8/N¹⁰, clipped to [0,1], with one flag cost on each side.
  [H-86](../../../NormalityChecker/Phase104BracketReference.lean) uses
  the exact fractions of certain and possible finest-grid sites at
  initial level 5 and flag constant 25. The [terminal estimates](../../../NormalityChecker/Phase104BracketRates.lean)
  bound the perturbations for 5/16 ≤ v ≤ 1/3. H-69 keeps h fixed.
  Covering starts at level 7 with flag constant 100 and has its own
  threshold. H-86 makes no corresponding relative claim for tiny arcs.

## Noise, coefficients and leakage

Put M = N¹⁴ and K = N(M−1). Raise the modulus of the average of the
characters at 0,…,M−1 to power 2N. Divide by its integral Z over
(−1/2,1/2]. The expected one-coordinate tail is at most 3M/N⁴ᴺ.
Independent shifts above a shared x cost at most twice the row leakage
ℓ = 3NM/N⁴ᴺ for a pair.

* [H-87 through H-90](../../../NormalityChecker/Phase104Noise.lean)
  check Z ≥ 2⁻²ᴺ/(3M), nonnegativity, normalization and the tail including
  the boundary. [H-91](../../../NormalityChecker/Phase104BracketRates.lean)
  makes the needed comparison explicit, ℓ ≤ a²/N¹⁰ with
  a = Pr(Bin(n,p) ≥ ⌊N(p+1/2)⌋ + 1) in the forcing range.
* [H-92](../../../NormalityChecker/Phase104NoiseSpectrum.lean) gives
  the exact polynomial by counting sums of signed differences. [H-93
  through H-95](../../../NormalityChecker/Phase104FilteredHat.lean) check
  the kernel coefficients, convolution identity and coefficient bound.
  The average evaluates the hat at y+u−θ. The Fourier integral uses
  the negative phase. At level l ≥ 5 the zero coefficient is the
  translated integral 2⁻ˡ by H-71, so 2ˡ times its norm is one.
* [H-96](../../../NormalityChecker/Phase104NoiseAverage.lean) charges
  leakage once outside the stopped sum. [H-97](../../../NormalityChecker/Phase104Relative.lean)
  combines the two-row allowance 2ℓ with orbit error r ≤ N⁻¹⁰ and flag
  cost ≤ 10a/N¹⁸. The resulting relative error is exactly N⁻⁸ in the
  bounds, with a² as the pair scale.

## One point, two bases and a prefix

Retained coordinate i, numbered from zero, has budget time i+1 and actual
power i+2. The last occupied budget time T controls the separation of
every nonzero signed frequency vector in the window through K. The
absolute value of its sum of multiples of the actual powers must be
at least exp(NT/2). A zero sum is possible without the pair exclusion.
For example, if b = t³ and c = t², then b² = c³.

* [H-98](../../../NormalityChecker/Phase104TreeSingle.lean) and
  [H-99](../../../NormalityChecker/Phase104TreePair.lean) retain the
  onset and nonnegative prefactor C, N ≥ 25600 and the overhead bound.
  The [two-row indexing](../../../NormalityChecker/Phase104BoxPair.lean)
  uses a disjoint sum of coordinate sets. Only one x is integrated.
  The error multiplier 2C exp(−√N/40) acts on the product-length mass
  for one row and its square for a pair of upper sums.
* [H-100 through H-102](../../../NormalityChecker/Phase104Event.lean)
  check measurability, strict star failure and the implication from
  exclusion of ordered exceptional pairs to separation. The threshold
  uses N, even though only n positions are counted. For a rounding
  example outside the asymptotic range take N = 8 and p = 1/4.
  Six hits would only give equality at the tolerance. Seven are required.
* The first reading sought one minimizing p before μ, the bases and the
  rate slack, with a common relative error O(N⁻⁸) on all sufficiently
  large finite base sets. [H-103](../../../NormalityChecker/Phase104Forcing.lean)
  gives N⁻⁸ itself, simultaneously for all large bases and all separated
  pairs, plus N⁶a ≥ exp(−NI−10). Its Fourier onset H may be any real
  number. The base cutoff ⌈exp(N/2)⌉ has a separate role. The
  [optimizer estimate](../../../NormalityChecker/Phase104Optimizer.lean)
  supplies the flag comparison and lower bound for the same p.
* [H-104](../../../NormalityChecker/Phase104UpperSum.lean) assumes a
  no-success bound over all nonempty finite sets of large bases. The
  cost has a term 3/N⁸ and an exceptional-pair term with denominator
  |B|a. [H-105](../../../NormalityChecker/Phase104Upper.lean) supplies
  that input via H-81 and H-100 through H-103. Positive-index injectivity
  suffices for this summability theorem. The transfer to limits retains
  its own admissibility and summability premises.

The [two prefix definitions](../../../NormalityChecker/Phase102Transfer.lean)
have different directions. UpperInput sums the measures of no star failure
through the ceiling prefix for every rational q > I. LowerInput asks for a
summable majorant at every N for some strict extreme failure through the
floor prefix for each rational 0 < q < I. Neither the change of test nor
the quantifiers follow by reversing an upper bound. All checks in H-82
through H-105 concern the fixed half-tolerance argument or its ingredients.

## Expectations for the full law, recorded before reading Phase104Law

From the [earlier lower argument](../../phase102/Lower/README.md), the
[progression estimates](../../phase103/Thresholds/README.md) and
[conditional transfer](../../../NormalityChecker/Phase102Transfer.lean),
I expect the following at coefficient 13 with the same μ, C and Fourier
onset as H-105.

* A strict extreme failure yields excess mass on a circular interval,
  possibly after taking a complement. Round outwards on the 1/N grid.
  Dropping powers 0 and 1 leaves a count at least ⌈N(v+1/2)−4⌉ on a
  rotated arc of length v. Expect a polynomial times exp(−NI) bound for
  large bases, uniform in the base. A relative error at a tiny arc's
  own binomial probability would need a separate justification.
* Smaller bases require control on progressions. The point at position i
  is the fractional part of b^(a+di)x for start a and step d ≥ 1.
  Use the original measure. The total small-base cost should be summable.
  For each rational 0 < q < I the union over trials 1 through ⌊exp(qN)⌋
  should have a summable majorant for every N, including initial N.
* Fix L before sampling, injective for j ≥ 1 with L(j) ≥ 2 there.
  Expect the two summability hypotheses of H-55 to be discharged.
  On one μ-full set, log J(N)/N tends to I for the instantaneous and
  persistent versions of both extreme and star tests. J counts trials
  from one. Equality passes, persistence tests every M ≥ N, and an
  empty failure set gives infinity. For a fixed countable family the
  universal quantifier over its members belongs inside the almost-everywhere
  statement. In natural order j ↦ j+1 the four limits concern the last
  contiguous passing base, with endpoint 1 if base 2 fails.

## How the formal proof supplies the lower input

* [H-106](../../../NormalityChecker/Phase104CoverMass.lean) gives one
  A > 0 before n ≥ 100 and 0 < v < 1. For some valid θ, twice the
  level-7 upper mass plus one leakage term costs at most A exp(−NI).
  [H-107](../../../NormalityChecker/Phase104CoverOrbit.lean) bounds the
  integral by twice the mass uniformly for large N, b ≥ exp(6N/25) and
  every positive integer multiplier R. The box translation is θ+o.
  Each hit tests the fractional part of b^(i+2)(Rx)−o in [0,v).
  Subtracting o from x before multiplying would rotate different
  coordinates by different amounts.
* [H-108](../../../NormalityChecker/Phase104CoverGrid.lean) assumes a
  bound for every arc. The proof uses mesh 1/(2N), refining the expected
  1/N mesh. Its union costs at most (2N)² times the bound. The inherited
  covering threshold still loses four. [H-109](../../../NormalityChecker/Phase104Large.lean)
  absorbs the factor four into a new A. For all sufficiently large m,
  all b ≥ exp(6m/25) and all R ≥ 1, the probability of strict extreme
  failure at Rx is at most A m² exp(−mI). The lower argument uses a
  different base cutoff from H-103.
* [H-110](../../../NormalityChecker/Phase104Progression.lean) turns a
  strict failure into one at base bᵈ and point bʳx for some r,m ≤ N,
  k ≤ m ≤ 2k, given d,k ≥ 1 and dk ≤ N. For b ≥ 2 below the cutoff,
  [H-111](../../../NormalityChecker/Phase104Split.lean) chooses d,k with
  k beyond any fixed onset. Every such m has bᵈ ≥ exp(6m/25) and
  exp(−mI) ≤ N⁻¹⁰ b^(−101/100). In H-109 use R = bʳ. The factor m²
  costs at most N² and there are at most (N+1)² choices of r,m.
* [H-112](../../../NormalityChecker/Phase104LowerSum.lean) assumes a
  uniform eventual bound by a constant times N² exp(−NI) + N⁻⁶ b^(−101/100).
  In the floor prefix the first term pays at most exp(qN) trials.
  Injectivity lets the second sum over bases once each. [H-113](../../../NormalityChecker/Phase104AllBases.lean)
  reduces this argument to the large-base premise. [H-114](../../../NormalityChecker/Phase104Law.lean)
  supplies lower summability under Decay13. Its comparison expands the
  entire floor event and the majorant quantifiers.

## Scope of the four limits

[H-115 through H-117](../../../NormalityChecker/Phase104Law.lean) assume
probability and coefficient-13 decay, with no remaining summability
inputs. The countable statement writes out C ≥ 0 and the integer-frequency
bound and compares the type at an arbitrary index universe. Its quantifier
order is a fixed family, almost every x, then every member of the family.
It gives no common event over all choices of a family after observing x.

The consumer compares each of the eight named indices and ranges against
the corresponding trial or endpoint formula. The inherited checks expand
the infima, suprema, discrepancies, half-open frequency, natural order,
Fourier coefficient, rate and scaled logarithm. Infinite range maps to
positive infinity. The limit is in the extended reals and its value is
the finite Bernoulli rate. These conclusions use tolerance 1/2 throughout.
