# Phase 85 A and E · Efficient deterministic partitions and effective fields

[Dispatch](phase85-dispatch.md) · [LS-39 algorithm and proof](../notes/phase84/Computable/README.md) · [Independent cost suggestion](../reviews/phase84/A-independent.md#73-cost) · [LS-33 field theorem](../notes/phase83/Fields/README.md)

**Open at dispatch.** The following is a proposed reduction of the search cost. Reconstruct the argument and attack the bit complexity independently. Preserve useful weaker results. A smaller test family can preserve eventual coverage while changing the schedule, convergence estimates and class counts.

## A0. Target and cost model

For positive odd *m* let *aₘ* = 2/(*m*·3ᵐ), and let ℓ = ln 2. A label function λ defines *Dᵢ* = { *m* : λ(*m*) = *i* } and *Wᵢ* = Σ over *Dᵢ* of *aₘ*. Seek a total algorithm for λ(*m*) with polynomial **bit cost in the numerical index** *m*, including reconstruction of all earlier stages. For binary input this is not a polynomial bound in the input length log *m*. Report workspace, precision and the separate cost of approximating a real to *n* bits.

Require infinite classes and a common zero-density upper bound on their prefix counts. Start with background zero and all bounded nonconstant integer patterns, in base three and then all integer bases. Target the full polynomial and rational conclusion of LS-39 over ℚ(ℓ) on the same computed partition. State separate verdicts for other effective backgrounds, effective moduli and the mixed-series extension. Do not assume any efficient input oracle or conflate an explicitly specified real with a practical digit algorithm.

## A1. Slow the schedule without losing any fixed test

Let *N* = 3ʳ. One schedule to audit takes *K* = max(3,⌊∛*r*⌋), *w* = max(1,⌊*K*/3⌋), with the same odd slots, complete blocks and deterministic remainder as [LS-39 §1](../notes/phase84/Computable/README.md#1-schedule-and-observation-cuts). Freeze harmless initial shells explicitly. Keep *K* nondecreasing, divergent and eventually ≤ *r*/4. Prove the count for every real cutoff. Expect order *X*/(log *X*)<sup>1/3</sup> for a fixed class and a matching uniform upper bound. Do not reuse the faster schedule's *X*/log *X* count.

At stage *r* try all bases 2 through *r*, all 1 ≤ |*h*| ≤ *r*, dimensions and heights at most *K*, and the first *r* total templates in each dimension from [§2](../notes/phase84/Computable/README.md#2-a-finite-score-and-one-algorithm). Include the linear projections and **all** active column restrictions, constant ones too. The default center is zero. Test a polynomially growing list of additional centers only with evaluation cost included.

Check a bound on the number of tests of the form

~~~math
T_r\le r^{O(1)}(2K+1)^{Kw}=N^{o(1)} .
~~~

Fix every test eventually. This does not claim uniform convergence in a growing frequency, slope or height range. Discuss the nearly logarithmic width tradeoff separately. For example, test a width of order *r*/(log *r*)² with dimension and height caps lowered to keep the log of the family O(*r*). Recheck every cost and every count if changing the schedule.

## A2. Center the finite quantity that is actually computed

Fix the past before the shell starts. Index current independent uniform full-block permutations by 1 through *q* in order. Let ℱⱼ reveal the first *j*. All probabilities below refer to this **auxiliary** finite product, even when the actual candidate is chosen deterministically.

For each retained observation *n* let *lₙ*, *uₙ* be the lower and upper cuts in LS-39. Write *sₙ*, *tₙ* for the number of full blocks **starting** by those cuts. A straddling permutation is entirely revealed at its first slot. For each deterministic test let *Zₙ* be the truncated complex phase, evaluated through *uₙ*. A useful exact implementation is to round it on a fixed dyadic grid **before** centering, using the same deterministic routine on every completion. Prove a uniform complex error O(1/*r*) and a bound |*Zₙ*| ≤ 2 for this surrogate. Then set

~~~math
Y_n=Z_n-\mathbb E[Z_n\mid\mathcal F_{s_n}].
~~~

Do not round the conditional average a second time unless the accumulated drift is bounded. Replacing an exact phase by a uniformly accurate surrogate before centering costs at most twice the pointwise error in a centered increment. Verify this also for total Hermite cutoffs, equality cases and negative turns. The true nonlinear Taylor and sampling estimates must ultimately be applied to the true phase.

## A3. Forecast each partial sum locally

Use at most O(*r*) grid endpoints per test, including the last retained start. For example divide the ordered observation interval of length at most 4*N*+1 into *r* pieces of nearly equal length. A bounded increment gives an O(*N*/*r*+1) interpolation error at any intermediate prefix. Treat empty tests, jumps in the retained range and rounding of endpoints explicitly.

For each test and grid prefix *t*, form the forecast

~~~math
M_{j,t}=\mathbb E\left[\sum_{n<t}Y_n\ \middle|\ \mathcal F_j\right].
~~~

Prove the following case split including coincident lower and upper cuts.

| State of observation | Contribution to the forecast |
| --- | --- |
| *j* ≤ *sₙ* | Zero by the tower identity |
| *sₙ* < *j* < *tₙ* | Average over still hidden local permutations minus the lower-cut average |
| *j* ≥ *tₙ* | Actual centered term, with value zero when *sₙ* = *tₙ* |

Earlier terms may affect the exact nonlinear intercept. They are known once the lower cut has been reached. The nontrivial computational question is whether all the unexposed permutations needed for **each** conditional average lie among O(1) blocks. Verify that later slots have been integrated out and that the number of completions is at most (*w*!)<sup>O(1)</sup>. This is a bound for the truncated phase and its conditional forecast. Evaluating the entire remaining shell is forbidden by the target complexity.

## A4. Keep the quadratic potential small

Index the test-prefix pairs by *t* and let their total count be *T*′. Put

~~~math
\Phi_j=\sum_t |M_{j,t}|^2 .
~~~

For one new block, show that only starts satisfying *sₙ* < *j* ≤ *tₙ* can change a forecast. Translate this into a condition on the first slot of block *j*. Bound the number of such starts by O(*K*) **per test**, using the monotone even centers and log base 3 of *b* ≥ log base 3 of 2. Handle endpoints, ties and clipped intervals. No independence between tests is required.

Prove the conditional identity by expanding the squared complex modulus. With Δ the successive forecast difference, the cross term vanishes. Test

~~~math
\mathbb E[\Phi_j\mid\mathcal F_{j-1}]
=\Phi_{j-1}+\sum_t\mathbb E[|\Delta M_{j,t}|^2\mid\mathcal F_{j-1}]
\le \Phi_{j-1}+O(T'K^2).
~~~

At the current node choose a permutation minimizing the next potential, breaking rational ties lexicographically. Since *q* = O(*N*/*K*) and the initial forecast vanishes, the proposed last potential is O(*T′NK*). Thus each grid sum divided by *N* should have modulus O(√(*T′K/N*)). Restore the interpolation and rounding losses. If exact minimization is replaced by a certified approximation, explicitly sum its full error budget.

### Reference pseudocode to challenge

~~~text
freeze earlier shells
enumerate the current tests and grid prefixes
for each full block j in slot order
    for each permutation p of the w labels
        assume p for this block
        compute forecasts at j by the three cases above
        score p by the sum of their squared moduli
    freeze the first minimum in a fixed order
append the deterministic remainder
~~~

Require both a correctness proof and a bit-operation count. A simple recomputation that scans every retained observation on each trial is acceptable for a polynomial bound. Count all trials, rational denominator sizes, common-denominator reuse, summation, nonlinear evaluations, cut comparisons, accuracy of ℓ and π, and memory. Bound the sum over previous shells and prove consistency under repeated queries. Track whether *N*<sup>o(1)</sup> factors hide an input dependence. A polynomial operation count in a real-number oracle model is insufficient.

## A5. Restore the theorem

1. Prove that the centered bound holds deterministically through every prefix of every sufficiently late shell, for every fixed test. State whether the earlier 2/*r* at stage 32 is lost. Give a new threshold only with a derivation.
2. Reuse [the deterministic restoration](../notes/phase84/Computable/README.md#4-restoring-the-means-with-explicit-constants) at the new widths. Check the real-frequency mesh, safe cuts, actual slope separation, exact lower intercept, tails and first appearance of labels. All uniformities need the correct fixed parameters.
3. Run least-degree descent on that very partition. No intersection with a separate probability-one set is legitimate. Preserve the nonconstant restriction to ℓ*v*₀ + span of the column differences and the pole exclusion. Check rational and repeated-coordinate controls.
4. If the polynomial bound fails, identify whether the remaining cost is local permutation enumeration, too many tests, bit sizes or loss of centering. Recover a narrower theorem or a quasipolynomial result if justified. An exponential cost for one algorithm is not a lower bound on all algorithms.

## A6. Required checks

Enumerate toy shells with two and three labels, a frozen biased past, a straddling cut, different candidate permutations and a nontrivial remainder. Compare each local forecast against exhaustive completion, the tower identity, average one-step potential, greedy choice and final grid loss. Include a case where centering after fixing the candidate as a point mass gives the wrong answer. Run exact tests in both Python modes on Hail. Give the complexity reviewer a separate implementation-independent count. Report algorithms, finite evidence and asymptotic conclusions separately.

## E. Symbolic field and effective access

**Establish the baseline independently of A.** Fix the actual LS-39 partition for zero background and the field of rational expressions in finitely many *Wᵢ* with rational coefficients. Lift to ℚ(ℓ) only in the proof of independence. Use [deterministic descent](../notes/phase84/Computable/README.md#6-deterministic-descent-and-paths) with unit columns and one unused label. Then check:

- The family is algebraically independent over ℚ(ℓ), so nonzero formal polynomials do not vanish. Normalize expressions by collecting repeated labels. Reduce a denominator to a formal polynomial and reject the zero polynomial. For expression trees check all intermediate divisions before cancellation.
- Test by exact rational polynomial arithmetic whether *P* is a constant rational multiple of *Q*. A constant value is rational. An admissible nonconstant quotient is transcendental over ℚ(ℓ) and absolutely normal. Prove equality and normality decidable for this presentation. Give the finite-tuple joint criterion via linear independence with 1, including a decision procedure after clearing denominators. Check that ℓ is excluded.
- Every generator is a computable real by the tail estimate. For division by a nonzero value prove eventual interval separation from zero. Distinguish a computable field presentation, computable real evaluation, complexity for a fixed expression, bit extraction and an effective normality modulus. No general decision procedure for arbitrary programs naming computable reals follows. Compare [LS-33](results.md#ls-33) and the computable-field obstruction [BA-330](barriers.md#ba-330).
- Test a nontrivial explicit family using the power-of-two prefix path of LS-39. If A succeeds, run the corollary again for the new partition. A label algorithm polynomial in the index may imply polynomial-time approximation of a fixed generator in requested precision. It does not automatically give polynomial-time extraction of canonical digits at boundaries or polynomial time in the encoded expression size.

Include exact fixtures for a constant disguised as a quotient, vanishing and removable denominators, a repeated label, a rationally dependent pair and a genuinely nonconstant image. Compare with classical constructions before claiming priority.
