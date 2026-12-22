# Phase 85 C, D and F · One labelling for several series

[Dispatch](phase85-dispatch.md) · [LS-42 transfer](../notes/phase84/Transfer/README.md) · [LS-39 computation](../notes/phase84/Computable/README.md) · [LS-41 tests](../notes/phase84/Logarithm/README.md)

**Open at dispatch.** LS-42 treats a series at a time. Separate probability-one statements on different block laws do not yield a common labelling. Prove or refute the following proposals on one explicitly defined probability space. Use absolute normality to mean normality in each integer observation radix. It does not imply uniform rates as the radix varies.

## C1. Three inputs and one choice

For odd *m* use these three weights. The subscript records the dominant geometric ratio in the denominator.

~~~math
a_{2,m}=\frac{2}{m2^m},\qquad
a_{3,m}=\frac{2}{m3^m},\qquad
a_{5,m}=(-1)^{(m-1)/2}
\left(\frac{16}{m5^m}-\frac{4}{m239^m}\right).
~~~

The endpoint sums are ln 3, ln 2 and π, respectively. Keep each Machin pair together at the same odd index. Let λ label all positive odd integers and *Dᵢ* be its classes. Write *W*<sub>*q,i*</sub> for the sum over that class with weight *a*<sub>*q,m*</sub>.

**First objective.** Seek one partition into infinite classes, uniformly of density zero, such that every nonempty proper union, chosen after the partition, has absolutely normal sums for all three series. Then allow separate bounded nonconstant integer patterns in each series. Start with zero background. Next test one prescribed compact zero-box-dimensional background and a fixed countable field containing the three endpoints. State separate verdicts for rational images, for a common deterministic procedure and for joint distributions. Coordinatewise normality does not give joint normality.

## C2. Rebuild the moving window on a common index scale

Use shells [*N*,3*N*) with *N* = 3ʳ **for the indices** of all three series, including *q* = 2 and 5. Use one independent uniform label permutation per full block of *w* = max(1,⌊*Kᵣ*/3⌋) odd slots. Fix index 1 and the remainder exactly as in [the Phase 81 law](../notes/phase81/Partitions/README.md#1-definitions-and-quantifier-order). Use a nondecreasing *Kᵣ* tending to infinity, for example of order ∛*r*. For the finite list of *q*, check *q*<sup>2*K*</sup> ≤ √*N* eventually. Verify the active-label count, all-prefix cost and infinitude. Do not reuse the different index shells of LS-42 unaltered.

For each fixed observation base *b* and each source *q*, try the following choices:

~~~math
x=n\log_q b,\quad N\le x<3N,\quad s=\lfloor\log_q N\rfloor,\quad
B_n=2\lfloor(x-s)/2\rfloor,\quad l_n=B_n-2K,\quad u_n=B_n+K .
~~~

- Write θ = *x* − *s* − *Bₙ*, *v* = *x*/*N* and β = *qˢ*/*N*. Check 1/*q* < β ≤ 1, including equality cases for *q* = 3. The model phase uses β*q*<sup>θ</sup>/*v*. Bound the mesh and integral constants **uniformly** in that scale factor. Preserve the sign of the alternating Machin term, and account for its secondary contribution both locally and in old partial sums.
- Redo the residue-class mesh for 1 ≤ *v* < 3, the reset and stationary pieces, derivative bounds, moving endpoints and the integer slot convention. Charge both shell edges and clipped prefixes. Obtain a complete fresh block entirely in the window and reveal complete permutations from their first indices. Check the spacing ⌈(3*K*+2)/log base *q* of *b*⌉.
- A compact net at radius 5<sup>−4*N*</sup> is a candidate for all three sources since *bⁿ* < *q*<sup>3*N*</sup>. Check its log cardinality against the schedule. All radices and finite frequencies are countable. Post-selected patterns require a restriction count at each shell. No convergence statement may be obtained by intersecting over arbitrary patterns.
- After proving each marginal on the common law, intersect the events. If a proof fails for three sources, retain any proved pair. As a stretch, allow any prescribed finite family of distinct integer logarithm ratios, then a countable family if a single schedule and all countable intersections are justified.

**Effective variant.** With zero background, C may first use the exhaustive LS-39 search across the combined finite test list. Then use A if its bounds survive the change of schedule. Demand polynomial cost only with a fresh analysis for that law. Use exact power comparisons for cuts and include all earlier-history costs. No computability result follows merely from the random construction.

## D1. A joint theorem by isolating the latest active window

For each fixed source choose a bounded integer pattern *c*<sub>*q*</sub> and set *X*<sub>*q*</sub> = Σᵢ *c*<sub>*q,i*</sub>*W*<sub>*q,i*</sub>. Try to prove joint absolute normality when each of the three patterns is nonconstant, including when all select the same proper union.

Fix a nonzero integer character vector. Absorb each entry into its pattern. Remove constant patterns as exact fixed translations by their endpoint multiples. Choose *q*₀ to be the **smallest** source radix with a nonconstant resulting pattern. Its moving window is latest in the odd index order. For each larger *q* the same slots are far past its own active window. Do not treat the histories of these series as independent.

1. Work in the *q*₀ clock. On the earlier side keep all faster series through the lower cut. Show before using the permutation estimate that
   ~~~math
   b^n\sum_{m>l_n}|a_{q,m}|
   \ \ll_q\ q_0^{2K}(q_0/q)^{l_n}
   ~~~
   for *q* > *q*₀ on retained starts, using the LS-42 absolute tail bound. Charge coefficient and character sizes. Verify uniform decay for each fixed finite family and keep the whole signed Machin pair in the definition.
2. The faster-series heads now give an arbitrary phase known at the lower cut. The chosen block for *q*₀ still has a fresh permutation. Reproduce the estimate for deterministic restrictions, then union-bound over all active columns for all sources. Check the same owner for each index across radices. Test characters with zero entries and different leading active sources.
3. Deduce joint uniform distribution via the multidimensional Weyl criterion. If two components share a source ratio, first combine their labels. A constant combination can return to the original endpoint. Two identical requested coordinates are a negative control. Distinguish constant coefficients from a nonzero row identically annihilating the output.
4. Compare the statement for a *single* partition to the result for independent partitions. Work out at least one actual mixed character, for example the row (1,−1,1) for the same union. Show the first failing step for a degenerate character.

## D2. Nonlinear images and algebraic relations

For vector patterns group columns by source. The natural affine space is a translate by the sum of the endpoint contributions of the zero labels, with direction the sum of the source-specific difference spans. This is a **candidate** even though the labels are shared. Check for extra identities rather than asserting that this space is minimal.

- Begin with independent coordinates within each source. Pick rational bases for the column differences and a fixed countable coefficient field containing all endpoints. Test whether, on a single event, there are no algebraic relations among those coordinates except the forced affine ones. This does not require independence of ln 2, ln 3 and π.
- For a polynomial select the smallest *q* with actual dependence **as a polynomial on the restricted coordinates**. Eliminate any slower directions identically absent on that space before truncating. Do not drop a slower term simply because its derivative happens to vanish at the realized point.
- First prove cancellation when a derivative in the chosen source is separated from zero. Keep the exact earlier intercept, freeze a shell-wide slope, and charge the other tails and the Hessian error. Establish the stratum before intersecting countable tests. In a least-degree polynomial relation a nonzero formal partial in the first active source has smaller degree. Test the descent at zero to exclude that relation without assuming the result. Compare [LS-31 §6](../notes/phase82/Nonlinear/README.md#6-degree-descent-and-consequences-b4-and-b0-paper-proof).
- Only after this step try rational images off their poles, joint monomials and a deterministic version. If the scalar linear theorem is the strongest supported conclusion, preserve it. Do not infer that the ternary and binary partitions of the *same* endpoint are independent by changing their presentation.

## F. What survives when every term is restored?

This bounded study has a distinct success criterion. Start with

~~~math
\ln 2=\sum_{n\ge1}\frac1{n2^n}
      =\sum_{m\ {\rm odd}}\frac{2}{m3^m}.
~~~

For each radix observation synchronize the two exact heads by their **absolute precision**, track their initialized numerators, reduced denominators, signed tails and any carry at endpoints. First prove the overlap identity and determine whether the second head supplies independent information or only the same unknown phase twice. Test a common perturbation that preserves the available inequalities, and an endpoint forced to a rational value. An equal-endpoint duplicate cannot be counted as a new independent coordinate.

For binary *a* = ln 2, fix *z* and its complement *a* − *z* as in [LS-41](../notes/phase84/Logarithm/README.md). Try to bound the carry mean away from both 0 and 1, prove a positive lower density of first-bit agreements, or isolate an arithmetic condition forcing one of these conclusions. A 1/2 carry mean would yield simple normality. A positive agreement density gives a different, weaker target through GF-322. For a genuine gain identify the precise calculation using **both** sets of actual numerators that fails for the coprime surrogates of LS-41 §6. Averaging a partition or a multiplier family must not replace the fixed target.

**Stop rule.** Continue only on an unconditional estimate for the original number, a new independently testable arithmetic inequality or a proved obstruction to the named joint method. Otherwise document the first missing implication and pause. Do not reopen Pell recurrence, the initialized Stoneham test or the prime-pool estimates on the basis of a new subsum theorem.
