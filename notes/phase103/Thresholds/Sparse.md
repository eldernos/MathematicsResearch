# A second proof by prescribed subsets

**Paper proof.** The same hypotheses and conclusion as in the [tilted-block argument](README.md) hold here with the larger absolute coefficient 50000. This route also proves a relative estimate for any prescribed spread set of hits. Small arcs need a different factorial order from the optimizer. We use 0<ε≤1/1000, fixed while the local horizon m tends to infinity. Write n=m−2 and j=1,…,n for times i=j+1.

## Spread and selection

Given a k-subset U call it spread if each prefix through T contains at most 2048εT+32 log m of its sites. Whenever k/h≤300ε, for any fixed h-subset of the n sites a uniform k-subset of those h sites is spread with probability at least 1−O(m⁻²⁰). Indeed, for a violation take j₀ the first integer above the prefix bound. Any specified j₀ sites are included with probability at most (k/h)^j₀ by falling factorials, zero if too many are requested. A union over the possible prefix locations costs at most

~~~math
{T\choose j_0}(k/h)^{j_0}\le(300e/2048)^{j_0}\le 2^{-j_0}.
~~~

Summing over T works since 32 log 2>21. This is a deterministic count valid for **every** h-set, including the earliest h positions. No union over sampled configurations occurs. Taking h=n also counts the actual spread family.

## Relative rectangles

Suppose v≥ε/2, k≤256εvm and U is spread. Allow up to four added sites, counting duplicates only once. Write k′ for this new size. Eventually k′≤300εvm uniformly at fixed ε. Use the same one-row progression and good-pair hypotheses as the [other proof](README.md#a-common-local-experiment). We claim that the event of hits throughout the prescribed set has probability

~~~math
v^{k'}(1+O_\epsilon(m^{-8})),
~~~

with constants also depending on the law. For a good pair the reference is the product of the two rectangle volumes. In particular the selected sets may be different. The comparison does not condition on any common initial random variable.

Use the same noise, translated hats and stopping rule for an all-hit event, now starting at level a=⌈log₂(8/v)⌉. At mesh r flag if the unresolved active count exceeds 32(k′r/v+log m). At a fixed level virtual completion gives the necessary all-possible condition of probability w^k′ under product length, with v≤w≤v+3r. Under precisely this conditioning, before demanding a flag, the coordinates remain independent and each has active probability at most 4r/v. The inflation is at most exp(3k′r/v). The flag fraction relative to v^k′ is therefore at most m⁻³² since 3+4(e−1)<32. This is a bound for total path mass at the level, without assuming independence conditional on reaching it. The terminal reference changes by a factor exp(±Oε(m⁻⁹)) by comparing (v±8m⁻¹⁰)^k′ with v^k′ and clipping. A fixed ε bounds v away from zero. Noise leakage is superexponential even relative to (ε/2)^(2m).

Let s_T denote the selected count in the prefix, including appended sites. Its resolution cost at every leaf is at most

~~~math
a s_T+\sum_{l=a}^{l_f-1}\min(s_T,32k'2^{-l}/v)+O(\log^2 m).
~~~

For the first term use s_T≤min(300εvm,2048εT)+32 log m+4, bounding the minimum by its geometric mean. The coefficient is at most 4√(300·2048) since √v(4−log₂v)≤4 by differentiation. For each summand first remove the additive 32 log m+4 at cost O(log²m) over the actual levels. Then use the geometric mean of 2048εT and 9600εm2^(−l). The sum of 2^(−l/2) from level three is less than 5/4. Together these bounds give at most 10000ε√(mT) eventually, since the remaining Oε(log²m) is negligible even at T=1. Putting an additive logarithm inside the geometric mean would not justify this conclusion.

Every subpattern inherits separation. The [finite Fourier comparison](../../phase102/Lower/README.md#prefix-cost-and-fourier-comparison) on the selected factors gives a relative exponent cost at most 20000 log(2) ε√(mT) for two rows. The available decay is at least 50000ε√(mT/5). Sum over the highest occupied time, retain the zero factors above it, and use positive weighted brackets. This proves the rectangle estimate. The empty request is deterministic.

## Lower bound on the first failing trial

For global bases and for each local progression block use the split in [the first proof](README.md#lower-transfer-including-all-base-sizes). A strict extreme failure gives a rounded arc of length v₀ with at least m(v₀+ε)−4 retained hits. If v₀<ε/2 enlarge this arc at the same start to v=ε/2. Otherwise put v=v₀. This replacement is deterministic, with at most m² tests in total. For v<1/200 set q=v+ε/2. For larger v use q=v+ε. In all cases S≥h=⌈mq−4⌉ is necessary. Drop h>n. Then h/n=q+O(1/m) uniformly, permitting q just above 1 in the long case.

Choose k=⌊nθ⌋ as below. For sufficiently large m these choices have k≤h, k≤256εvm and k/h≤300ε. For interior lengths use 1/(v(1−v))≤202, for long lengths use 3/v≤4, and for short lengths q/v≤2. On S≥h at least half the k-subsets of any h successes are spread. Summing the all-hit indicators over the **predefined** spread family and taking expectations gives

~~~math
\Pr(S\ge h)\le 2(1+O_\epsilon(m^{-8})){n\choose k}v^k/{h\choose k}.
~~~

The negative logarithm of the binomial ratio with v^k included is

~~~math
n L(v,q,\theta)+O_\epsilon(1),\qquad
L(v,q,\theta)=\int_0^\theta\log\frac{q-t}{v(1-t)}\,dt .
~~~

Indeed sum log((h/n−j/n)/(v(1−j/n))) for j=0,…,k−1. The integrand and its derivatives in q,t stay bounded at fixed ε in all three ranges below, since q−θ is bounded below by a positive multiple of ε and θ≤4ε. Thus rounding h and k and replacing the Riemann sum cost a bounded amount. No singular derivative at q=1 enters this representation.

* **Interior, 1/200≤v<3/4.** Take θ=ε/(1−v). This is the stationary point since q−θ=v(1−θ). Integrating gives L=D(q‖v)≥I.
* **Long, v≥3/4.** Take θ=3ε. In the numerator write log(1+(ε−t)/v) and subtract log(1−t). Use log(1+x)≥x−x² for |x|≤1/2 and −log(1−t)≥t. Integrating yields at least (9/2−3/(2v))ε²−22ε³≥(5/2−22ε)ε²>I, including the clipped regime q≥1.
* **Short, ε/2≤v<1/200.** Take θ=6εq. Then log(q/v)≥(q−v)/q, log(1−t/q)≥−2θ/q and −log(1−t)≥0. This gives L≥(3−72q)ε²>I since q≤1/100. Using the weaker displacement after enlargement matters.

In each case the bound per test is Oε(exp(−mI)). The progression split, its initial integer multiplier, grid costs, intact length and summability are exactly as in the first proof.

## Upper rate without assuming a rare-event lower bound

Let v minimize D(v+ε‖v). For λ>I choose v+ε<q′≤v+2ε close enough that D(q′‖v)<λ. Take k=⌊n(q′−v)/(1−v)⌋. Then v∈[1/4,3/4], k≤8εn and the spread and size bounds above hold. For the actual family U of spread k-subsets let E_A denote all hits on A and put

~~~math
W=\frac{\sum_{A\in U}1_{E_A}}{|U|v^k}.
~~~

Its reference mean is one. Under independent length weighted by W the number S has the exact law k+Bin(n−k,v), by conditioning separately on each request. Write b₀=k+(n−k)v. The fourth centered moment is O(n²): in the expansion only four equal indices or two pairs survive. Under μ expand (S−b₀)⁴ into hit monomials. The sum of absolute scalar coefficients is at most (n+|b₀|)⁴. For each A a monomial appends at most four **distinct new** sites. Terms repeated within the monomial or already in A cost no extra factor. The absolute integration error after division by v^k per term is at most Oε(n⁻⁸), since the remaining power of v is at most one. Average over A. The total error is Oε(n⁻⁴), so the weighted fourth moment under μ remains Oε(n²).

For fixed small ζ>0 put V=W on |S/n−q′|≤ζ and zero elsewhere. Since |b₀−nq′|≤1, the discarded expectation is Oε,ζ(n⁻²) by the fourth moment. Thus EV=1+Oε,ζ(n⁻²). Choose ζ with q′−ζ>v+ε, q′+ζ<1. Then V>0 forces strict failure of the original star test eventually. On its support

~~~math
V\le{\lfloor n(q'+\zeta)\rfloor\choose k}/(|U|v^k).
~~~

Since |U|≥(1−O(n⁻²⁰)) times the full subset count, the normalized logarithm of this cap tends to L(v,q′+ζ,(q′−v)/(1−v)). The sign is positive: this is the reciprocal of the earlier probability ratio. At ζ=0 it equals D(q′‖v). Reduce ζ so the cap is eventually bounded by exp(λ′m) with λ′<λ.

Good-pair expectations of V times V are at most 1+Oε(n⁻⁸) by dropping truncation and averaging the rectangle estimates over all pairs of spread sets. On exceptions use just one cap times one mean. The same ordered-pair and variance argument as before gives a summable Oε,ζ(n⁻²) plus an exponentially small term times a polynomial. This is why replacing the fourth moment by a second moment without another gain would be inadequate. No subset is chosen for free after seeing x.
