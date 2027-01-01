# The integrated flag estimate at the original schedules

**Kernel-verified finite probability bounds.** The [closure](../../../NormalityChecker/Phase103FlagClosure.lean) proves a statement about the actual weighted products of translated triangular hats in [GF-729](../../phase102/Lower/README.md). This is a bound under product length. It is used before comparing against a possibly singular measure. The full rate law has a substantial written part.

Let n=N−2≥100 and let I be the Bernoulli rate at tolerance one half. The same minimizing p in [5/16,1/3] works for every n. Write h=⌊N(p+1/2)⌋+1 and let a_N be the probability of at least h successes in n independent Bernoulli trials at p. For each N there is a translation representing the enlarged supports at every dyadic level used in the proof. The sum F of the flagged products' actual one-dimensional integrals times their scalar weights at initial level 5 and D=25 satisfies

~~~math
N^{18} F\le10a_N,\qquad N^{24} F\le10\exp(28/3-NI).
~~~

For every 0<v<1 there is a corresponding translation at initial level 7 and D=100 with threshold ⌈N(v+1/2)−4⌉. The covering flag sum satisfies

~~~math
N^{99}F\le10\exp(28/3-NI).
~~~

These are [forcing_flags and covering_flags](../../../NormalityChecker/Phase103FlagClosure.lean). They require no conjectural input. They use the original schedules, independently of the [new paper thresholds](../Thresholds/Half.md).

## Exact probability space

Rotate the tested arc to [0,v). Lebesgue length and translated hats allow this change of coordinates in the product experiment. No invariance of the original law under this rotation is assumed. The auxiliary sites have actual times 2,…,N−1. Forcing keeps h=⌊N(p+1/2)⌋+1 on those retained sites. The omitted sites can only add hits. The two omitted sites are times 0 and 1, and are still present in the original discrepancy. Strict extreme failure can be converted to positive excess by complementing a deficit and using a wrapping half-open arc. Rounding endpoints outward to mesh 1/N loses at most two hits in the threshold; dropping two observations loses at most two more. The forcing test uses an initial interval and strict excess. An impossible count yields no flags. Empty and whole arcs are deterministic and are handled separately in the written application. Finitely many N<102 do not affect summability.

[Core](../../../NormalityChecker/Phase103FlagCore.lean) uses terminal level L=clog₂(N¹⁰), i.e. ⌈10 log₂ N⌉. Put δ=N⁻¹². The [grid lemma](../../../NormalityChecker/Phase103FlagGrid.lean) chooses a common shift θ at a quarter or three quarters of the final mesh, so no endpoint lies within δ of a grid center. The centers at level l are θ+x/2ˡ for x=0,…,2ˡ−1. Write m=⌈(v−θ)2ˡ⌉ clipped below by zero. The closed support, enlarged by δ, admits a hit if x≤m or x=2ˡ−1. It forces a hit if 0<x and x+1<m. Activity means possible but not certain. These equivalences use real lifts of the circle, including the two end slivers. The [cut inequalities](../../../NormalityChecker/Phase103FlagCost.lean) give 2m−1≤m′≤2m at the next level.

Each [periodic hat](../../../NormalityChecker/Phase103FlagHat.lean) has integral r=2⁻ˡ. Its central child has scalar one and each adjacent child scalar one half. In the [translated integral calculation](../../../NormalityChecker/Phase103FlagIntegral.lean), the root factors sum to one and their integrals are r. The probability of an actual refinement is the scalar times the new integral divided by the old integral. The three probabilities are 1/2, 1/4, 1/4. Frozen labels are stored at the central descendant with probability one, while the original coarser factor integral is retained. The recursion leafProducts keeps that vector of integrals until a flag. Repeated histories remain separate. The telescoping identity applies to the sum of these weighted products without assuming disjoint supports. Fubini identifies each product with the integral of the corresponding product function.

The [coupling](../../../NormalityChecker/Phase103FlagPaths.lean) matches the adaptive and fully refined experiments coordinate by coordinate. Each joint transition has the two required marginals and preserves agreement on possible and certain labels, and on the center of every active coordinate. Completing frozen paths cannot change the decision. The full kernel has row sum one and column sum one half, taking the uniform law to the uniform law on twice as many centers. Its product gives independent coordinates at each deterministic level. It would be incorrect to assert this independence after conditioning on reaching that level.

Stop first if impossible or certain. A terminal unresolved product has no flag. Otherwise flag exactly when more than D(Nr+log N) coordinates are active. Thus each flagged history is charged to an unconditional deterministic-level event with enough possible hits and more than that many active centers. A sum over levels bounds the mass, without a sum over overlapping supports.

## Exponential and relative estimates

For nonnegative t put Z=1+v(exp t−1). On one center score t for a possible hit and add one for activity. There are at most m+2 possible centers and at most four active ones. The active centers all admit hits. Thus the exponential score mean is at most

~~~math
Z+r(3(e^t-1)+4(e-1)e^t).
~~~

[The product bound](../../../NormalityChecker/Phase103FlagMGF.lean) and [schedule inequalities](../../../NormalityChecker/Phase103FlagCost.lean) give a mean ≤Z(1+Dr) at the optimizing tilt τ. In the forcing case (exp τ−1)/Z=τ and exp τ/Z=(p+1/2)/p. In the covering case use exp τ≤10 and Z≥1. The level event at threshold h has probability at most Zⁿ exp(−τh) N⁻ᴰ since (1+Dr)ⁿ≤exp(DNr). There are at most 10N levels. The [optimal tilt theorem](../../../NormalityChecker/Phase103FlagTilt.lean) proves existence by a stationary equation and certifies the supporting inequality for every arc length. With h≥N(v+1/2)−4, the two common exponential bounds follow.

For the relative estimate the [mode proof](../../../NormalityChecker/Phase103FlagBinomial.lean) shows Zⁿ≤N⁶ exp(τh)a_N. Inserting this into the sum over forcing levels proves the factor 10N⁻¹⁸. This polynomial loss suffices without using Stirling. In particular a_N≥N⁻⁶ exp(−NI−O(1)) by h≤N(p+1/2)+1 and n=N−2. The [terminal comparison](../../../NormalityChecker/Phase103FlagTerminal.lean) independently bounds the tail at a perturbed probability within 8/N¹⁰ by factors exp(±32/N⁹) at the unchanged h.

**Worked control.** A small illustration uses two coordinates, four initial centers, cut 1 followed by cut 2 at eight centers, threshold one, and a flag only at the second level if unresolved and active. The frozen and completed calculations each give 3/4. For one coordinate the integrated masses counting both neighbors as full children would sum to 3/2. This deliberately different flag rule tests the coupling rather than claiming nonempty flags at a small N in the theorem. See [exact code](../Thresholds/check.py).

Do not demand a comparison to every covering arc's own tail. For v=1/N assign the first h=⌈N/2−3⌉ sites to the nearest level-7 center to the left endpoint and the remainder to a center near the antipode. Keep the h sites central at level eight. The chosen center is within 1/256 of the endpoint, so these sites remain ambiguous. For all large N the level-7 flag threshold exceeds h and the level-8 one is smaller. The cylinder has probability at least 128⁻ⁿ 2⁻ʰ, while the ordinary binomial tail is at most 2ⁿN⁻ʰ. Their ratio diverges. The shared exponential covering scale is the correct target.

## From Fourier decay to the proof boundary

The [finite second moment](../../../NormalityChecker/Phase103FlagVariance.lean) uses a common probability space and m distinct bases at least H≥4K+2 with K≥1. Given measurable events with probabilities a(1±δ), δ≤1/2, and distinct good-pair intersections at most a²(1+δ), the probability of no event is at most 3δ+(3/2)(1+2(1+32K)K²N²)/(ma). The diagonal and exceptional pairs use a single probability. Apply this inequality to the forcing count only after proving the event estimates. It does not require independence of bases or assume product cost on the exceptions.

[The orbit lemma](../../../NormalityChecker/Phase103FlagOrbit.lean) integrates a finite product of trigonometric polynomials against one common x with law μ. The zero row contributes the full product of constant coefficients. Every other row is integrated at the signed sum of its frequencies. Partition by the last occupied budget time. The shifted variant uses actual power i and budget time i−1. The theorem requires the pointwise coefficient-13 envelope with prefactor C, onset reached at each time, a coordinate bandwidth and absolute coefficient bounds, separation of every nonzero row and prefix budget B√(Nd) for (γ,B) equal to (6/25,43/5) or (1/2,66/5). At positive budget times and N≥25600 the summed relative factor is at most 2C exp(−√N/40). The [variable-coefficient layer](../../../NormalityChecker/Phase103ThresholdLayer.lean) accepts a separate explicit margin inequality.

[LowerInput and UpperInput](../../../NormalityChecker/Phase102Transfer.lean) concern the *original* law. For each rational 0<q<I, LowerInput asks for a summable nonnegative extended-real envelope on the measures of strict extreme failures among trials 1 through ⌊exp(qN)⌋. For every rational q>I, UpperInput asks for summability of the measures of universal star passage through ⌈exp(qN)⌉. Both use the same fixed list, angle convention and tolerance one half. The inherited four-limit theorem is conditional on these two inputs.

| Formal component | Remaining written connection |
| --- | --- |
| Grid, hats, integrated mass and terminal comparison | Construct the pointwise original-event brackets after independent finite-band shifts and attach the terminal length perturbations. |
| Prefix estimates and shifted Fourier integral | Prove the stopped tree supplies the prefix budget, convolve the hats with the actual normalized noise, and pay leakage only once relative to the rare-event scale. |
| Single and exceptional pair separation | Instantiate these with every frequency of the retained rows. Preserve the same x in both rows. |
| Original trial transfers | Sum over arcs and admissible trials, handle small bases and convert the actual single and pair estimates to the two required summable inputs. |

Neither implication from the coefficient-13 hypothesis to LowerInput or UpperInput has a complete Lean proof here. No lemma requiring decay at every positive coefficient is used as a substitute. The full four-limit result remains a paper proof.
