# Tolerance one half

**Paper proof.** For the [Phase 102 class](../../phase102/Lower/README.md) with an eventual finite prefactor, coefficient 10 suffices for the four lower rates. In fact **47/5** suffices. Coefficient **25/2** suffices for the four upper rates and therefore for the full limits. Use a predetermined countable collection of injective lists and countable intersections over rate slack exactly as in [the two-row proof](../../phase102/Upper/README.md). Neither the cutoffs nor the Fourier coefficients below depend on that slack. No assertion of optimality is made.

## Small-base and covering checks

Keep the grid 512, s=⌊N/64⌋, displacement 15/32 and Fejér majorant of GF-729. Write t=log b, u=t+6 log N. Denote the exponential mean saving by ρ and the logarithmic absolute Fourier sum bound by B. Use m₀=⌈Au⌉. The following settings are separate sufficient choices.

| c | Cutoff exponent γ | A | ρ | B |
| --- | --- | --- | --- | --- |
| 10 | 9/25 | 14/5 | 3/8 | 4 |
| 47/5 | 403/1000 | 5/2 | 41/100 | 10/3 |

For the second row the earlier mean bound exp(−7/16)(1+7/256) is below exp(−41/100). The absolute sum bound

~~~math
e^{-15/16}[1+7(1+1/512+(2/\pi)(1+18\log 2))]
~~~

is below exp(10/3). The [rational checker](check.py) uses π>31/10 and two independent enclosures for the critical entropy comparison.

Retain one intact block at length ≤m₀. For larger lengths split and absorb the remainder into the final full block. Thus the split lengths lie in [m₀,2m₀), with mean cost ≤exp(−u) since ρA>1. The intact term for a large base uses the full length N−s, with summable union because γ<63ρ/64. In the second row the gap is 19/32000. The finitely many bases ≤2·2¹⁸+2 use step 20 and eventually each of their progressions splits, so they do not receive an intact charge of length N−s.

For b≤exp(γN), the layer with last occupied block position j has cost at most Cμ exp(Bj−c√((s−2+j)t)). Its exponent is convex. At zero use

~~~math
u^2/t=t+12\log N+36(\log N)^2/t\le\gamma N+o(N),\qquad c^2/64>\gamma.
~~~

At the far endpoint 2Au+2, the loss from the ceiling is 2B, in particular 8 in the first row. We have (s+2Au)t≥2Au² eventually since it suffices that s≥12Au log N/t, uniformly O(log²N) on the right. The strict inequalities c√(2A)>1+2AB absorb 2B for all sufficiently large N. Thus both endpoints give at most −u, including the fixed-base progressions whose positions grow at least as fast. The sum over layers and blocks costs at most a constant times N² N⁻⁶ ∑ b⁻¹, summable since the harmonic sum to exp(γN) is O(N).

For larger bases keep the single-row covering prefix 43/5 times R, with R=√(NT), T=d−1 at top time d. Leading-power dominance gives log frequency ≥γNT since the polynomial bandwidth is eventually less than half the base. The positive margins

~~~math
10\sqrt{9/25}-(43/5)\log2>1/40,\qquad
(47/5)\sqrt{403/1000}-(43/5)\log2>1/200
~~~

pay for the full relative layer sum. Neither the center tilt, flag labels, relative integration nor the noise leakage changes. In particular the per-arc probability remains O(exp(−NI)). The extra N² arcs are paid by each fixed subcritical slack, with no change to c.

The limiting endpoint tests for this block method can also be read off exactly. After division by u and with t/N tending to γ, the zero and far endpoint requirements are c≥√(64γ) and c≥(1+2AB)/√(2A+1/(64γ)). The ratio st/u² has lower limit 1/(64γ) uniformly, attained asymptotically at the cutoff. This describes the full bounding interval for j, even if the longest split is not realized there. The simpler far check above discards this extra positive term. In both rows the covering cost is the larger constraint.

## Forcing and the full limit

Retain the forcing arc, threshold and flag constant 25. For every leaf and T between 1 and N−2 the unrounded prefix estimate from [GF-729](../../phase102/Lower/README.md#prefix-cost-and-fourier-comparison) is

~~~math
5T+(25/16)T+(63/10)(R-T)+O(\log^2N)
\le(105/16)R+O(\log^2N).
~~~

The coefficient of T after expansion is positive, so the upper envelope is largest relative to R at T/N tending to one. This is also the limiting supremum of the deterministic increment budget with terms min(T,(25/32)N2^(−j)), since at T=N−2 all geometric caps fit eventually and the finite geometric sum tends to 25/16 after division by N. It need not be the worst actual leaf. Since R≥√N we may absorb the remainder into (3/400)R to get a budget of 657/100 times R.

Choose H=⌈exp(133N/250)⌉. The inequality 133/250<I follows without evaluating the minimizer: take t=57/25 and r=(exp t−1)/t. The Bernoulli tilt gives D(v+1/2‖v)≥t(v+1/2)−log(1+v(exp t−1)). Minimizing the latter on the nonnegative half-line gives 1+t/2−1/r−log r. It decreases in r>1, so the upper exponential enclosure in the checker gives a strict lower bound. The independent convex tangent check confirms the required inequality. A value of the entropy at a trial point alone would give an upper bound.

By injectivity, eliminating bases below H leaves asymptotically exp(λN) trials for every λ>I. At the new cutoff H≥4K+2 eventually with K=N(N¹⁴−1). Thus the [partner theorem](../../../NormalityChecker/Phase102Partners.lean) still gives at most 2(1+32K)K²N² times the number of retained trials, with no upper base cap. Its d−1 exponent matches T. For the two-row forcing comparison

~~~math
(25/2)\sqrt{133/250}-2(657/100)\log2>1/200.
~~~

The bound follows from √(133/250)>7293/10000 and log 2<6932/10000. The sum of at most N terms exp(−R/200) beats every fixed inverse power. The earlier uniform relative likelihood bounds, diagonal charge at the single-event probability, strict original failure and summable variance all remain valid. Reusing the rounded 66/5 two-row cost would fail even at cutoff I. At c=25/2 the first small-base and covering row above holds independently by increasing its coefficient from 10, so both limits follow.

The forcing cutoff may be I itself since λ>I, even though one cannot replace λ by I in the variance argument. Thus this particular prefix envelope works at every c strictly above (105/8) log 2 divided by √I, subject to the separate lower requirements, which are smaller. This gives an infimum bound only. At equality the displayed frequency saving disappears. No behavior at that endpoint is inferred.

The [parameterized Lean layer](../../../NormalityChecker/Phase103ThresholdLayer.lean) accepts explicit separation, support, budget and a verified margin inequality. Instantiating it across the written proof is separate from the formal flag theorem at the original schedules.
