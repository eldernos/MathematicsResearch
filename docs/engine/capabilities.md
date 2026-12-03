# Exact adapter coverage

Use `adapters` to list the active checker names. In a direct or grid job, all numeric inputs are integers or exact rational strings. The checkers return an exact finite result, a theorem-backed law, or an open candidate describing the missing hypothesis. A grid can also encounter an invalid input, an exact rejection, or a resource limit. Those outcomes have separate counters.

## Representations, rates and finite arithmetic

- `rational-log` supports rational prime vectors and rational linear combinations of logarithms of positive rationals. It verifies moments and right-closed prime-band cells. Its rate can be restricted to good primes when the node denominator has an unresolved off-radix prime factor.
- `log-identity` replays the Phase 42 dyadic schedule profile at a specified shift. `log-pareto` compares two representations of the same target at the same shift. `log-chamber` optimizes the closure of one two-group chamber using certified rational contraction bounds. It checks the target valuations and the imposed long-group moments.
- `log-dual` verifies the supplied or reconstructed rational functional on the full dyadic alphabet, or on an explicitly submitted equality matrix. For the D = 191 fixture all 264 columns are included. An exclusion applies only to the stated alphabet and constraints.
- `dyadic-packet` computes the exact reduced value, depth and finite two-term criterion. `coupled-recoding` checks the cyclic price inequalities, finite packet pricing and the registered tagged construction hypotheses.
- `gaussian-arctangent` checks the cleared unit product and the angle branch. `gaussian-log` separates a principal logarithm on the open right half-plane into a log modulus and a principal arctangent, then verifies both. Submit each complex number as `[real, imaginary]`.
- `quadratic-log` uses positive field factors of the form 1 + x?d with d a positive nonsquare and d?x? < 1. Submit the target as its two rational coefficients. The adapter checks a cleared field product and returns a two-coefficient Taylor prefix with a rational tail bound. `quadratic-l-value` also covers the named BC-24?BC-26 native series and the registered banded variants for BC-24 and BC-25.
- `bbp-polylog` supports exact equivalence of eight-slot hexadecimal coefficient vectors at order one or formal equality at every supported order, with a rational prefix and geometric tail. The named ? target requires the standard ? reference slots. For a rational polylogarithm argument of modulus less than one, the convergent native and even/odd duplication forms work at every supported order.

## Distribution laws

- `quadratic-digit-law` covers scalar or two-coordinate laws for the Euler, Euler cube, Jacobi phi/psi, false theta and explicit quadratic branch grammars. Its denominator is reduced before checking coprimality; parameters include Euler derivative order, dilation, q sign and rational scaling.
- `quadratic-word-law` applies GF-272 to sums of quadratic clocks. It gives exact algebraic frequencies of every word at the requested width, in coefficients of squarefree square roots. Coefficients are residue-class polynomials with finite overrides. Lower-width marginals give an exact uniformity order when a width fails, and a lower bound when every requested width is uniform. At stride greater than one this is a sampled-start law.
- `stern-residues` gives the GF-277 all-modulus partial-sum law. `stern-clock` pushes the site law to radix words for positive Stern sums on distinct polynomial degrees. It checks that the clock dilation is a multiple of the radix order. It also returns the exact finite normality order and limit discrepancy. An undilated clock outside this hypothesis needs a twisted Stern residue law.
- `kempner-mahler` checks periodic residue heads and gives exact word-frequency extrema and discrepancy via the single-clock polygon or zero-free branch of GF-278. Its reduced model requires a denominator coprime to the radix. Minima and maxima describe the cluster behavior when a limiting frequency fails to exist.

## Unsupported mathematical capabilities

Whole-value digit laws for the classical logarithms, ? and general polylogarithms remain open. Denominator growth at unresolved exceptional primes and general staggered zero-target terminal bands still require additional estimates. BBP equality between distinct higher-order slot vectors requires a value-kernel theorem for that order. Gaussian branches outside the supported half-plane need a branch certificate. Equal-degree Stern clocks need a joint height law. General coincident, signed geometric or mixed Mahler clocks need a theorem that covers their combined residue process. Higher-degree quadratic-stream replacements require a new phase-transfer argument. Factorial, Pad?, hypergeometric and arbitrary continued-fraction representation searches are outside the implemented grammars.

A finite computed prefix, cost or exclusion is evidence for its stated finite claim. Asymptotic laws use the registered paper proofs and their assumptions. Cross-model review is not independent human peer review.
