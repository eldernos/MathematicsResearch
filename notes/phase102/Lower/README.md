# One coefficient for the lower rate

**Paper proof.** Write e(t)=exp(2πit). Let μ be any Borel probability on the circle, or on the real line projected to the circle. Write T(H) for the supremum of the magnitudes of its Fourier coefficients at integer frequencies of magnitude at least H. Assume, with a finite measure-dependent C and onset H₀ ≥ 1,

~~~math
T(H)\le C\exp(-13\sqrt{\log H})\qquad(H\ge H_0).
~~~

Fix a countable collection of lists L of distinct integer bases ≥ 2 before sampling. Trial j starts at one and uses L(j). Sample the N fractional parts of bⁱx for 0 ≤ i < N, with terminating expansions at radix rationals. Extreme discrepancy is the supremum of the absolute difference between empirical mass and length over half-open intervals [a,b) in [0,1). Star uses [0,b). Equality at the tolerance passes. The trial index J is the first strict failure, infinity if none. The persistent test at N requires passage at every length from N onward at the same tolerance. Its first failure is the infimum of the future instantaneous indices.

For μ-almost every x, simultaneously for those lists, the lower limit of log J divided by N is at least I for all four tests at tolerance one half. The [two-row proof](../Upper/README.md) gives the matching upper limit. In natural order L(j)=j+1 the first failing trial equals the last consecutive passing base, including 1 for failure at 2 and infinity for universal passage. This is the convention in [the natural-order bridge](../../../NormalityChecker/Phase98HeadlineClosures.lean). All events are Borel. For the discrepancy supremum approximate both endpoints from below by rationals with clipping at zero. Membership of any finite sample eventually agrees, including points equal to the endpoints.

## The supporting tilt

Define D(q‖p)=q log(q/p)+(1−q) log((1−q)/(1−p)) with the continuous convention at q=1. Put I=min D(v+1/2‖v) over 0<v<1/2. Denote its minimizer by p, put q=p+1/2 and τ=log(q(1−p)/(p(1−q))). The integral representation

~~~math
D(v+1/2\Vert v)=\int_0^{1/2}\frac{1/2-s}{(v+s)(1-v-s)}\,ds
~~~

shows strict convexity by partial fractions, and I>1/2 by the strict inequality with 4 in the reciprocal factor except at one point. The derivative is log((v+1/2)(1−v)/(v(1/2−v)))−1/(2v(1−v)). At 5/16 it is log(143/15)−128/55<0, and at 1/3 it is log 10−9/4>0. Thus 5/16<p<1/3. In particular τ=1/(2p(1−p))<7/3, q/p<13/5 and exp τ<10. For the last bound the odds ratio is 1+(1/2)/(p(1/2−p)), increasing above 1/4. These bounds can also be read from [GF-699 §1](../../phase96/Saturation/README.md).

Write Z(v)=1+v(exp τ−1). The function τ(v+1/2)−log Z(v) is convex, equals I at p and has derivative zero there by the stationarity equation. Hence

~~~math
\log Z(v)-\tau(v+1/2)\le-I\qquad(0\le v\le1).
~~~

## Small bases without a slack parameter

This strengthens the cutoff used in [GF-674 §6](../../phase94/Fourier/Lower/README.md) by grouping terms by their last frequency. We prove summability of the extreme-failure union for 2 ≤ b ≤ exp(6N/25). The old positive-rate conclusion alone would not give this cutoff.

Take s=⌊N/64⌋, g=512 and d₀=15/32. Complement a deficit to positive excess on a circular arc, preserving half-open endpoints. Round the lifted start down and end up to mesh 1/g. The original arc has length <1/2, so the rounded arc has length v<1. Dropping s samples leaves excess >d₀ relative to the remaining length since 2/g+1/64<1/2−d₀. In any partition of the remaining indices some part has that excess on the same arc.

For each rounded J, let J⁺ expand by 1/1024 at both ends, capped at the circle. Use F of integral one given by the squared modulus of the length K geometric sum divided by K, K=2¹⁸. By the chord bound, integrating 1/(4K t²) on both tails gives leakage at most 1/512. The following nonnegative polynomial majorizes exp(2(1_J−v−d₀)) pointwise, including boundaries.

~~~math
Q=e^{-2(v+d_0)}\left[1+(e^2-1)(1_{J^+}*F+1/512)\right].
~~~

The centered Bernoulli log moment at 2 is at most 1/2 by integrating its second derivative, the tilted variance ≤1/4, twice. Enlargement and leakage increase the exponential mean by a factor at most 1+7/256. Thus Q has mean ≤exp(−7/16)(1+7/256)<exp(−3/8). The absolute Fourier sum is <exp 4. Indeed the arc coefficients away from zero are bounded by 1/(π|h|), so the sum is at most exp(−2d₀)[1+7(1+1/512+(2/π)(1+log K))].

For b>2K+2 set t=log b, u=t+6 log N and m₀=⌈3u⌉. Keep the remainder intact if its length ≤m₀. Otherwise use consecutive blocks of length m₀, absorbing any leftover into the last full block. On a block with excess >d₀ the product of Q exceeds one. Its constant row contributes ≤exp(−3m/8) for length m. Every other row with last occupied position j counted from one has absolute frequency at least b^(s+j−1)/2 by the geometric series. There is no zero-frequency collision. Frequencies above j are zero and contribute mean factors ≤1. The total absolute cost of layer j is at most

~~~math
C\exp(4j-13\sqrt{(s-2+j)t}).
~~~

The exponent is convex in j. On [0,6u+2] both endpoint values are ≤−u eventually. At zero use u²/t ≤ (6/25)N+o(N) uniformly since t≥log 2 and 169/64>6/25. At the other endpoint (s+6u)t≥6u² because s≥36u log N/t eventually. Now 13√6>25 and u tends uniformly to infinity. This also ensures the fixed Fourier onset is met. Each split block's constant row costs ≤exp(−u). For the intact block keep its separate exp(−3(N−s)/8) charge. Each nonconstant layer costs at most C exp(−u). The blocks together have at most N−s such layers, covered conservatively by N². Summing over bases and a fixed number of arcs gives at most a constant times

~~~math
e^{6N/25-3(N-s)/8}+N^2 N^{-6}\sum_{b\le e^{6N/25}} b^{-1}.
~~~

This is summable. For the finitely many smaller bases separate indices by residue modulo 20 before the block split so b²⁰>2K+2. The same frequency bound holds (position j is no earlier than s+j−1). Each progression has length at least ⌊(N−s)/20⌋ and eventually splits at fixed b. This proves summability even for these bases.

## Two fixed-arc tests at large bases

Drop only indices 0 and 1. Put n=N−2. For extreme failure round outward on mesh 1/N after taking a complement if necessary. Each of at most N² arcs J is tested separately. Some arc of length v has at least ⌈N(v+1/2)−4⌉ retained hits. The cost four covers two roundings and two lost observations. Infeasible thresholds give the empty event. For forcing take J=[0,p), h=⌊Nq⌋+1. Meeting h retained hits implies strict star failure regardless of the two omitted observations. Denote its independent uniform probability by a_N. With θ=h−Nq in (0,1],

~~~math
h/n=q+(2q+\theta)/n,\qquad
nD(h/n\Vert p)=NI-2I+\tau(2q+\theta)+O(N^{-1}).
~~~

The Taylor remainder is uniform on an interior neighborhood of q. Eventually h≤n. The single mass at h and Stirling's bounds give a_N ≥ c N^(-1/2)exp(−NI) with an absolute positive c.

## Noise and positive brackets

Use independent shifts on each retained coordinate of each row, with the original x common to all. Set δ=N^(-12), l_f=⌈10 log₂ N⌉, M=N¹⁴, K′=N(M−1). Normalize the nonnegative polynomial

~~~math
\left|M^{-1}\sum_{m=0}^{M-1}e(mu)\right|^{2N}
~~~

to integrate to one. Its degree is K′ and every normalized coefficient has magnitude at most one. The normalizing integral is at least 2^(-2N)/(3M) by restricting to |u|≤1/(6M). Beyond δ the geometric-sum bound before taking the power is 1/(2Mδ). Thus total leakage in up to two rows is at most 6NM N^(-4N), negligible even compared with N^(-10)a_N². We use this bound once per event.

Following [GF-707 §§4–5](../../phase97/Fluctuations/README.md), use triangular hats max(1−dist(x,y)/r,0) with r=2^(-l), at centers y on a common translate of the level-l grid. Take (initial level a, flag constant D)=(7,100) for covering and (5,25) for forcing. Choose the translation for the fixed arc before sampling, avoiding every endpoint by more than δ at every center through l_f. The excluded proportion is at most ∑ 4δ2ˡ=O(N^(-2)). A single translation works at every level for this test.

The hats partition unity. Each has integral r and absolute Fourier sum one, since the centered hat is the normalized convolution of an interval with its reflection, with nonnegative summable coefficients and value one at zero. A hat equals its next-level central child plus half each adjacent child, by linear interpolation. Child supports are nested. Start with products over the retained coordinates. Keep every scalar weight from refinement, including repeated products. Enlarge each closed support by δ and test the hit count over the resulting box. Stop with both labels zero if impossible and both one if certain. Otherwise mark coordinates whose enlarged support meets either endpoint. Inactive labels stay constant by nesting, so all active coordinates have the same level l. At the terminal level use possible and certain labels. Before any earlier refinement stop with upper label one and lower zero if the number active exceeds D(Nr+log N). This is a flag. Otherwise refine every active factor. Empty or whole arcs need only the deterministic count test.

Sum the leaf products times their weights and labels to form upper and lower brackets. Even discarded leaves remain in the partition with label zero. Outside the leakage event these brackets at the shifted vector surround the original indicator because every containing leaf admits the original vector in its enlarged box. No disjointness is required.

## Flag mass under independent length

For a fixed flag level l, expand every inactive factor of a flagged product virtually to level l. It remains inactive and has the same membership. A possible hit witness still exists, since any replacement on an inactive coordinate has the same membership. Freeze other branches at l or fill in their missing refinements. Under integration the resulting products have precisely the weights of independent uniform grid centers when all paths are counted. To verify this despite adaptive decisions, pre-sample for each coordinate an independent path from level a to l. Its initial center is uniform. Conditional on a center the next center is the same with probability 1/2 or either neighbor with probability 1/4, exactly the ratios of weighted child integrals to the parent integral. The next center is uniform, by summing its incoming probabilities. Reveal the paths only as the tree asks. A flag has exactly the integrated mass of those revealed branches. Their completed paths are a subevent in the unconditional experiment.

An endpoint has at most two centers within r+δ because each grid point is more than δ from that endpoint. The possible center hits lie in J enlarged by r+δ. The probability w of this expanded arc on the grid satisfies v≤w≤min(1,v+3r). Indeed the two δ slivers beyond distance r contain no centers since translating by r preserves the grid. The length change before dropping the slivers is 2r+2δ. After dropping them, counting costs at most another r in either direction. The same argument on the circle covers wrapping and saturation. At most 4r of the centers are active.

Tilt the independent center law by exp(τ1_expanded)/Z(w) in each coordinate. A flag requires at least N(v+1/2)−4 expanded hits. Undoing the tilt therefore costs at most

~~~math
\exp(-NI+4\tau+N(\log Z(w)-\log Z(v))).
~~~

For covering the last difference is ≤27r and the tilted active probability ≤40r. For forcing the logarithmic derivative at p is τ and decreases, so the difference is ≤7r and the tilted active probability ≤4r q/p≤52r/5. The exponential Markov bound at parameter one for the number active adds a factor at most exp((e−1)n times the tilted active probability − D(Nr+log N)). Since 27+40(e−1)<100 and 7+(52/5)(e−1)<25, summing over levels gives O(exp(−NI)N^(-24)). This argument concerns product length only.

On an unflagged terminal leaf every uncertain coordinate has enlarged diameter ≤2·2^(-l_f)+2δ≤4N^(-10). An inactive coordinate has unchanged membership. Thus an upper label one requires the shifted vector to pass the count test on an expanded arc, and passing on the eroded arc forces a lower label one, except for flag contributions. Use open erosion and closed enlargement to accommodate boundary points. Early certain or impossible leaves satisfy the same implications. The length change is at most 8N^(-10). The supporting tilt bounds the covering upper integral by O(exp(−NI)). At p in the interior, each binomial count mass changes by a ratio between exp(±O(N^(-9))) by taking logs of the two probability factors. Summing at the unchanged h and using the flag estimate and the lower bound on a_N gives a_N(1+O(N^(-9))) for either forcing bracket.

## Prefix cost and Fourier comparison

For a highest occupied time d let T=d−1. The total level through time d in one leaf is at most

~~~math
aT+\sum_{j\ge0}\min(T,t_j N)+O(\log^2 N),\qquad t_j=\frac{25}{32}2^{-j}.
~~~

Indeed D·2^(-a)=25/32 in both schedules. Only performed refinements cost an increment. The additive term covers at most D log N per stage for O(log N) stages, including the unfinished last level. For R=√(NT),

~~~math
\min(T,tN)\le tT+2\sqrt t(R-T).
~~~

If T≤√t R use 2√t R≥2T and (1−√t)²≥0. Otherwise t(R+T)≤2√t T and multiplication by R−T gives the result. Since √tⱼ≤(9/10)(5/7)ʲ, the sums of tⱼ and twice their square roots are bounded by 25/16 and 63/10. Consequently the prefix costs are at most (43/5)R for covering and (33/5)R for forcing, once the logarithmic remainder is ≤(3/80)√N. This covers every prefix and all flags.

Take γ=6/25 for a covering row and γ=1/2 for one or two forcing rows. A tuple is good if every nonzero frequency pattern with |hᵣᵢ|≤K′ and last occupied time d has absolute frequency at least exp(γNT). Singles with base ≥exp(γN) are good eventually by leading-power dominance. The [partner argument](../Upper/README.md) handles pairs.

For a fixed tuple of leaf products let w₀ denote the product of their scalar weights, and Hᵢ the coordinate hats, indexing both rows together. The shifted law has finite density obtained by integrating the product of translated noise kernels over x. Its integral against the weighted product is

~~~math
w_0\sum_{\mathbf h}
\widehat\mu\left(\sum_i h_i b_i^{s_i}\right)
\prod_i \widehat\psi(h_i)\widehat H_i(-h_i),
~~~

where sᵢ is the actual sample time, bᵢ its row base and ψ the normalized noise. This identity uses only finite Fourier expansion of ψ, with no regularity assumption on μ. The zero vector contributes w₀ times the product of hat integrals. In the layer with top time d, every later factor has frequency zero, so its integral cancels on division by that zero product. Bound the absolute sum over earlier frequencies by the product of their absolute sums, each at most one. Relative to its integral each costs at most 2 to its level. Thus the relative layer error is at most

~~~math
C\exp\big((B\log 2-13\sqrt\gamma)R\big)
\le C\exp(-R/40),
~~~

with B=43/5 for one covering row, 33/5 for one forcing row and 66/5 for two forcing rows. The Lean prefix lemma proves the 33/5 estimate. Adding 2T ≤ 2R gives 43/5 on paper, and summing two copies gives 66/5. The layer lemma assumes the relevant budget, allowing the larger forcing budget for a single row too. Use log 2<0.694, √(6/25)>0.48 and √(1/2)>0.707. The onset is uniform since T≥1. The sum over d is smaller than every inverse power eventually. Sum the nonnegative weighted integrals of contributing leaves only. For two rows this gives the product of bracket integrals. Finally charge the noise leakage. This yields per-arc covering probability O(exp(−NI)), single forcing probability a_N(1+O(N^(-8))) and good-pair upper bound a_N²(1+O(N^(-8))). No independent copy of x enters.

## Lower transfer

For each rational 0<λ<I union bound the first ⌊exp(λN)⌋ trials. The small-base part is summable by the first block estimate, even for lists that omit most bases. The large-base part costs O(N² exp(−(I−λ)N)), summable without changing any Fourier constant. Borel–Cantelli gives eventual passage. The floor is increasing with N, so passage holds persistently for that prefix. Countable intersection and λ increasing to I prove the lower conclusion.

[Lean prefix and layer bounds](../../../NormalityChecker/Phase102Sharp.lean) use the retained time index i−1, including T. [The underlying finite product lemma](../../../NormalityChecker/Phase102Budget.lean) also gives a coarser comparison at 100 under its own separation assumptions. [The conditional transfer](../../../NormalityChecker/Phase102Transfer.lean) starts from summability. These are separate kernel statements. The tree construction, flags, small bases and their composition into summability are written mathematics.

## Exact controls

Run `python3 -I -B check.py` and repeat with `-O` here. Compare each run with [the fixture](expected.txt). The [checker](check.py) bounds exponentials by rational partial sums and geometric tails, tests the grid weights and checks examples of clipped arcs, unequal powers and diagonals. At N=8 six hits on a quarter circle give exactly one half excess. The seventh hit forces strict failure. Losing the relative error factor fails the check even for a finite binomial tail. These examples do not replace the uniform estimates above.
