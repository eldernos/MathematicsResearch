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
