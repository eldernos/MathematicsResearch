# From one decay coefficient to all four limits

**Kernel-verified at tolerance one half.** Let μ be a Borel probability on ℝ. At integer k write μ̂(k) for the integral of exp(−2πikx). Suppose some finite C≥0 and real H satisfy

~~~math
|\widehat\mu(k)|\le C\exp(-13\sqrt{\log |k|})\qquad (|k|\ge H).
~~~

Fix any countable family of lists of integer bases at least two. Each list is injective on indices starting at one. For base b use the N fractional parts of bⁱx for 0≤i<N. Compare their empirical measure with length on half-open subintervals of [0,1), taking the supremum of the absolute difference. Star uses only intervals starting at zero. A base passes at equality. Write J for the first trial with discrepancy strictly above one half, or infinity if none fails. For persistence take the infimum of these indices over future lengths including N.

On one event of full measure, for every prescribed list and all four indices,

~~~math
\lim_{N\to\infty}\frac{\log J}N
= I=\inf_{0<p<1/2}D_{\rm KL}(p+1/2\Vert p).
~~~

Here D is the relative entropy between Bernoulli laws, with natural logarithms. In natural order trial j uses base j+1, so J is the endpoint of the consecutive passing bases. See [countable_four_limits and natural_four_limits](../../../NormalityChecker/Phase104Law.lean). The formal statement uses a real-line probability. A circle law can be represented on [0,1) because all frequencies and all sample multipliers are integral. This identification is a written convention. The [smaller constants](../../phase103/Thresholds/Half.md), [moving tolerances](../Moving/README.md) and [asymptotic threshold order](../Cancellation/README.md) have separate paper proofs.

## Why relative error matters

Put N=n+2. We retain only times 2,…,N−1 in the forcing test but still divide the original count by N. The [optimizer](../../../NormalityChecker/Phase104Optimizer.lean) supplies one p in [5/16,1/3] attaining I. At every n≥100 set

~~~math
h=\lfloor N(p+1/2)\rfloor+1,\qquad
a=\Pr\{\operatorname{Bin}(n,p)\ge h\}.
~~~

Let E_b be the event that at least h retained points lie in [0,p). The [event lemma](../../../NormalityChecker/Phase104Event.lean) proves strict failure of the original star test. The two omitted sites receive no credit. The [forcing theorem](../../../NormalityChecker/Phase104Forcing.lean) proves, eventually uniformly in all b≥⌈exp(N/2)⌉ and all separated pairs,

~~~math
a(1-N^{-8})\le\mu(E_b)\le a(1+N^{-8}),
\qquad \mu(E_b\cap E_c)\le a^2(1+N^{-8}).
~~~

The same theorem gives exp(−NI−10)≤N⁶a. A bare additive error of N⁻⁸ would be too large. The following steps explain how the reference product survives.

## Brackets, shifts and the orbit

1. **The pointwise comparison.** Choose a common translated grid before evaluating x. A translated triangular hat has height one and integral 2⁻ˡ at level l. At a coordinate shifted by at most N⁻¹² its positive support makes the original membership lie between the certain and possible labels, including across the cut at zero. The [support proof](../../../NormalityChecker/Phase104BracketSupport.lean) uses a real lift differing by an integer. In the [tree](../../../NormalityChecker/Phase104BracketTree.lean), an inactive factor keeps its old hat even though its grid label advances. Central refinement has scalar one and each adjacent child scalar one half. Early impossible and certain branches stop. Flags use zero and one, while the final possible and certain counts decide terminal labels. The [pointwise theorem](../../../NormalityChecker/Phase104BracketPointwise.lean) bounds both sums in [0,1] and sandwiches the original indicator by partition of unity.
2. **Product length.** Integrating the leaf products gives the [earlier flag mass](../../phase103/Flags/README.md) exactly. Completing frozen labels by the full child process gives independent uniform terminal centers. The [reference theorem](../../../NormalityChecker/Phase104BracketReference.lean) compares the lower and upper integrals with the binomial tails at the respective proportions of certain and possible centers, paying the actual flag integral once. These proportions differ from p by at most 8/N¹⁰. At the unchanged h the [terminal bounds](../../../NormalityChecker/Phase104BracketRates.lean) give likelihood factors exp(±32/N⁹). The forcing flag cost is at most 10a/N¹⁸.
3. **Independent shifts above one point.** With M=N¹⁴ take the 2N-th power of the modulus of the mean of the characters 0,…,M−1 and normalize over a centered period. The [normalizer](../../../NormalityChecker/Phase104Noise.lean) is at least 2⁻²ᴺ/(3M). The [spectrum](../../../NormalityChecker/Phase104NoiseSpectrum.lean) has bandwidth K=N(M−1), constant coefficient one and coefficient norms at most one. The [product-law calculation](../../../NormalityChecker/Phase104NoiseAverage.lean) bounds a row's total leakage by 3NM/N⁴ᴺ, at most a²/N¹⁰. Multiplying two upper bounds costs at most twice this leakage since the event indicators and the averaged brackets all lie in [0,1].
4. **One leaf.** The [convolution](../../../NormalityChecker/Phase104Convolution.lean) uses the reflected noise law. The [finite Bessel inequality](../../../NormalityChecker/Phase104HatNorm.lean) gives absolute Fourier sum at most one for each translated hat. Thus each [filtered factor](../../../NormalityChecker/Phase104FilteredHat.lean) has the exact old constant coefficient and relative Fourier cost at most 2ˡ. At every time prefix of size T the [actual forcing paths](../../../NormalityChecker/Phase104BracketBudget.lean) have level sum at most 33√(NT)/5 per row, once the logarithmic overhead fits. This uses the number of refinements actually made, including branches that stop early.
5. **One common x.** With actual exponent i+2 the budget time is i+1 for i starting at zero. At last occupied budget time d require absolute signed frequency at least exp(Nd/2) for every nonzero pattern of bandwidth K. [Single separation](../../../NormalityChecker/Phase104Separation.lean) follows by leading-power dominance. For [two rows](../../../NormalityChecker/Phase104BoxPair.lean) use their combined signed frequency before taking absolute value. The good-pair predicate follows off the [earlier exceptional set](../../../NormalityChecker/Phase102Partners.lean). Later coordinates contribute exactly their zero coefficients. The [linear identities](../../../NormalityChecker/Phase104BracketLinear.lean) sum the [single](../../../NormalityChecker/Phase104TreeSingle.lean) and [joint](../../../NormalityChecker/Phase104TreePair.lean) leaf estimates against their actual scalar weights. Their relative error 2C exp(−√N/40) is eventually at most N⁻¹⁰. The [final arithmetic](../../../NormalityChecker/Phase104Relative.lean) combines this with the terminal, flag and leakage estimates.

## Both summability inputs

**Ceiling prefix.** For rational q>I, retain all bases at least ⌈exp(N/2)⌉ among the first ⌈exp(qN)⌉ trials. There are asymptotically exp(qN) since I≥1/2 and the list is injective. With m retained bases, [finite variance](../../../NormalityChecker/Phase103FlagVariance.lean) charges the diagonal and exceptional pairs by one probability, giving a bound 3/N⁸ plus a polynomial in N divided by ma. The tail lower bound makes the second term summable. See [upper_input](../../../NormalityChecker/Phase104Upper.lean) and the [exponential comparison](../../../NormalityChecker/Phase104UpperSum.lean).

**Floor prefix.** The proof uses a different small-base split from the original [written proof](../../phase102/Lower/README.md). For covering use level 7, flag constant 100, and count ⌈N(v+1/2)−4⌉ at arc length v. A grid of 2N sites costs at most two hits on rounding, and omission costs another two. The [grid reduction](../../../NormalityChecker/Phase104CoverGrid.lean) preserves the original horizon. The [mass estimate](../../../NormalityChecker/Phase104CoverMass.lean) is uniform even for tiny arcs. It uses the supporting tilt on the common exponential scale. With prefix cost 43√(NT)/5, the [covering integral](../../../NormalityChecker/Phase104CoverOrbit.lean) works at log b≥6N/25. For any positive integer multiplier R, use the actual frequencies multiplied by R, and translate the hats for an arc origin. The [large-base theorem](../../../NormalityChecker/Phase104Large.lean) bounds the probability of extreme failure at Rx by A N² exp(−NI) with A independent of b, R and N.

For smaller b put z=log b. The [split parameters](../../../NormalityChecker/Phase104Split.lean) are

~~~math
d=\lceil1000\log N/z\rceil,\qquad
k=\lceil(101/50)z+20\log N\rceil .
~~~

Eventually dk≤N uniformly. Split the positions by residue modulo d, then into blocks of length k with the remainder appended to the last full block. An [actual failure](../../../NormalityChecker/Phase104Progression.lean) forces one such failure of length k≤m≤2k at base bᵈ with multiplier bʳ for the block's initial exponent r. This uses all observations before taking a weighted average. The choices ensure (6/25)m≤dz and exp(−mI)≤N⁻¹⁰ b⁻¹·⁰¹. Union over at most (N+1)² choices of r,m. This gives [a summable small-base contribution](../../../NormalityChecker/Phase104AllBases.lean) of order N⁻⁶ b⁻¹·⁰¹ per base. For the large bases the first ⌊exp(qN)⌋ trials cost at most A N² exp(−N(I−q)) for rational 0<q<I. The [summability proof](../../../NormalityChecker/Phase104LowerSum.lean) includes finite initial horizons.

Finally [the original transfer](../../../NormalityChecker/Phase102Transfer.lean) takes the two inputs, converts passage to persistence by increasing floor prefixes and squeezes all four rates. [Phase104Law](../../../NormalityChecker/Phase104Law.lean) supplies the inputs and takes a countable intersection. No paper probability step remains as a premise of this coefficient-13 result. See [owner replay](../OwnerReplay/README.md) for the tested types.
