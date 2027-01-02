# Which statements reach the kernel?

Start with the unchanged natural logarithm. For each start n write y for the fractional part of 2ⁿ times a given input. The bit is one exactly when y ≥ 1/2. Use terminating digits. The [consumer](OwnerReplay.lean) compares whole elaborated types, including implicit parameters, and separately checks these definitions. The [manifest](manifest.json) gives the hypotheses and boundaries. [Run the replay](README.md).

## Two different kinds of cells

**H-118 · [Run charge](../../../NormalityChecker/Phase105Runs.lean).** For N starts the sum of min(y,1−y) lies between V/4 and V+1, where V counts transitions wholly inside N bits. A change starts in [1/4,3/4). Twice each distance is at most the next distance plus the indicator of a change. Summing only up to the penultimate start leaves at most twice the last distance, hence at most one. This covers the empty and unfinished cases.

**H-119 · [Buffered cells](../../../NormalityChecker/Phase105Cells.lean).** Take any finite family of pairs u,v with w = x−u−v. Count starts below N at which some triple lies in the closed cube with interval [1/32,7/32] or its reflection. At most 2+3T such starts occur, where T counts changes in the first **N+1** bits. The fractional sum stays in [1/16,15/16), so one of the next three transition starts works. The two extra starts cover the right boundary. The [fixed-K converse and examples](../Arithmetic/Coverage.md) are paper proofs.

**H-120–123 · [Five-bit cells](../../../NormalityChecker/Phase105Cells.lean).** For each coordinate record the lower endpoint of its cell on the mesh 1/32. Require their sum through that sum plus 3/32 to lie within one integer translate of [1/8,7/8]. These are more cells than the two buffered cubes. A change at n implies admissibility for every split because the error in adding the three rounded values is below 3/32. Admissibility forces the total into [1/8,7/8). Membership reads five bits per coordinate, up to N+4 bits through N starts.

The [existing logarithmic transition count](../../../NormalityChecker/LogTwoTransitions.lean) gives a single offset D before the family size, the component values and the horizon. At least floor(log base 34 of N) − D starts below N are admissible for all splits simultaneously. H-123 uses the two literal sums over indices 3ʲ and 2·5ʲ starting with j = 0, and subtracts both from ln 2. This unconditional statement does not require a full partition theorem. It gives neither a lower bound on the two buffered cubes nor an improvement of the earlier paper order of growth.

## What a finite Gram estimate costs

**H-124–125 · [Binary bias](../../../NormalityChecker/Phase105Gram.lean).** At the same N let bias be the modulus of the mean complex turn along doubling. If distinct differences yⱼ−yᵢ have bias at most δ, the sum of squared biases of x−yᵢ over K vectors is at most 1+(K−1)δ for positive K,N and nonnegative δ. This follows from the [finite shell estimate](../../../NormalityChecker/Phase75Gram.lean) applied to the vectors of phases with norm squared N. The triple with one common integer frequency h has exactly the bias of hx. No vanishing premise is discharged by that identity. The infinite-dimensional conclusions and the growth bound are [written arguments](../Components/Gram.md).

## Where the analytic input enters

**H-126–128 · [Signed bounds](../../../NormalityChecker/Phase105Signed.lean).** For nonnegative W bounded by U and with gap at most Δ, telescope the difference of products. Bound each unchanged factor by U, leaving one Δ. If a late test Q is at least one, a majorant M of WQ at that index gives a second single-replacement bound. All terms on the right are nonnegative, so one may sum over possible indices. This avoids multiplying signed lower brackets.

For a measurable set G and integrable target E on G, suppose the ordinary product there lies between lo·E and hi·E, and outside G a mark is available. Integrate those pointwise bounds. The integral of the upper product lies between lo times the restricted integral and hi times it plus the two sums of replacement integrals. The hypotheses include integrability of upper and replaced products. There is no division by a marked mean. Relative errors for individual factors and the probability of escape have additional checked lemmas in the module. The [Fourier estimates and subsequent grid argument](../Threshold/Sufficiency.md) are paper proofs.

**H-129 · [First edge](../../../NormalityChecker/Phase105Edge.lean).** In a field of characteristic seven, at nonzero roots of the two equations from lags four and five with nonzero fifth coefficient v, the reciprocal sign is (−1)ʳ. Dividing the logarithmic derivative by the fourth power forces the two roots to agree up to that sign. The values equal the same nonzero fourth power divided by five, so neither is the negative of the other. The general residual lemma states its sign and odd quotient assumptions explicitly. The passage to algebraic critical values and the [global exchange argument](../Slopes/README.md) remain written.

## Controls

The inherited [statement map](../../phase104/OwnerReplay/Expected.md) covers H-01 through H-117 and C-01, X-01–03. Their hypotheses are unchanged. In particular X-01 assumes Schanuel and H-54–56 retain their transfer inputs. New mutations vary the horizon, final run, choice of pair, endpoint, family order, total, cost of correlations, cell width, first Taylor term, denominator, diagonal, remainder sign, product labels, mark coverage, restriction of the integral and reciprocal conclusion. Each requires a type mismatch at its own command. A type mismatch certifies sensitivity to the proposed alteration. It need not disprove a mathematical alternative.
