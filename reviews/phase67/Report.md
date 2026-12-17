# Phase 67 · Recurring digits and first repetitions

**We still cannot name a newly proved recurrent digit in base three or higher for any of the five constants.** Ternary 1 in $e$ remains open. Ternary 1 in $2e$ remains open, so the doubling equivalence gives no new proof that both 0 and 2 recur in $e$. The full ternary alphabet remains open as well.

There is an effective result on two full constants. For **both $\sqrt2$ and the golden ratio**, the ternary digits in positions $n+1,\ldots,2n-1$ include a change for **every** $n\ge3$. At $n=2$ this shorter window has one place. The proof uses signed norms and complete modular cycles, with no appeal to an unknown cutoff. A change may simply alternate the two outer trits. [Proof](Q/Doubling.md) · [Exact sieve](Q/sieve.py)

## What changed

Here $r(n)$ is the shortest prefix containing a repeated length-$n$ block, including overlapping copies and offset zero. A density statement concerns lengths. $D_N$ measures discrepancy over all half-open intervals of the first $N$ orbit points.

| Constant | Before | Phase 67, evidence and unresolved step | Benchmark delta |
|---|---|---|---|
| $e$ | Phase 66 gave density one above $2n+h(n)$ for each sublinear allowance | For fixed $\delta>0$ the upper density of lengths with $r(n)\le(2+\delta)n$ is at most $\min(1,7\delta/(1+\delta))$. [Generic theorem](R/General.lean) **Kernel-verified**, applied using the separate Phase 66 hypothesis. At $\delta=1/10$ this leaves at least $4/11$ of lengths in lower density with all windows distinct. Fixed-allowance improvement remains open. | 0 |
| $e$ and $2e$ | Individual cuts and signed-return tests | [Doubled-scale one-unit test](A/Suffix.lean) **Kernel-verified** for every positive integer multiplier. Unbounded rational counts are equivalent to actual recurrence. The unboundedness itself is **Open**. [One common orbit](T2/proof.md) yields a sharp limitation. | 0 |
| Binary $e$ | Restricted adjacent marked pairs, $1/62$ restart strip | [Paper proof](E/proof.md) for fourfold growth over every sufficiently long fixed change-index distance under failure of superlogarithmic growth, and a tower count when height and intervening span are bounded. Large classes remain uncontrolled. | 0 |
| $\sqrt2$ | Phase 66 had a paper logarithmic exception count and balanced support $>1.9862$ on the cube-root scale | [Formal specialization](R/General.lean) and the all-index shorter ternary window above, **Paper proof** with **Finite certificate**. The specific middle digit and reflected long-gap estimate remain open. | 0 |
| $\varphi$ | Quadratic ceiling on paper, relaxed carry tests | Same formal specialization and shorter ternary window. Also $W_*(N)\ge\lfloor\log_2 N\rfloor$ for nonzero balanced corrections, **Paper proof**. This does not count ordinary trit 1. | 0 |
| $\ln2$ in base 4 | Signed-increment criterion | [Separated pairs](LP/proof.md) recover the small-discrepancy-deficit profile. Every two-cut Taylor difference retains exponentially large odd denominator factors. **Paper proof** with **External input**. No positive fraction of separated pairs is proved. | 0 |
| $\pi$ in base 16 | Signed-increment criterion | The [BBP obstruction](LP/proof.md) persists with arbitrary common padding, under the precise quantifiers in §3. **Paper proof** with **External input**. A gap below one in orbit discrepancy remains open. | 0 |

## The strongest general results

**First repetitions.** For every word on a finite alphabet, the following are equivalent.

* $\liminf r(n)/n\ge2$.
* The proportion of lengths with $r(n)>2n$ tends to one.
* For every prescribed nonnegative integer $h=o(n)$, the proportion with $r(n)>2n+h(n)$ tends to one.

[General.lean](R/General.lean) verifies this end to end, the proportional bound above, and the direct quadratic applications. [The paper transfer](V/Transfers.md) treats every real threshold $c>1$. A separate stronger hypothesis $L(i,j)\le j-i+o(j)$ uniformly in $i$ gives the **sharp** upper density $2\delta/(1+\delta)$ for $0<\delta<1/2$, attained by a single [binary example](Reviews/construction.md). Its application to $\pi$ and $\ln2$ uses external, unrefereed denominator-form results. The sharper hypothesis has not been established here for $e$. For irrational algebraic numbers, an older published transcendence criterion already implies $r(n)/n\to\infty$. We do not claim that asymptotic as a discovery.

**How much memory is needed?** In base four the maximum nonnegative even-minus-odd bias compatible with interval discrepancy equal to one quarter of that bias is $1/3$ for every allowed memory of at least two digits. Phase 66's one-digit maximum was about 0.306303494. In every even base $b=2m\ge6$, one digit of memory already suffices to reach $(m-1)/(2m-1)$ with discrepancy $p/b$. These are **Paper proofs** with exact checks. A separate [Lean theorem](V/Memory.lean) proves the full real-interval estimate under the endpoint example's branch equations. See [the base-four proof](D/proof.md), [higher bases](Reviews/even.md) and [short review draft](Draft.md). No Markov assumption is made on a named constant.

## What the initialized arithmetic buys

The actual ratio $Q_{k-1}/Q_k$ has tightly controlled partial quotients. That fact rules out certain short simultaneous resonances at all but logarithmically many indices through $K$. It controls the digits of the **denominators**. It does not locate the residues of the true quotient inside a specified third.

Fix the exact denominator at each selected index and require the stated signs, approximation bounds, determinant, mod-six data and recurrence for about 5% of the index backward and 10% forward. For a fixed $y\in(5/2,3)$ different from $e$, at most $O_y(\log(2K))$ such indices through $K$ are possible. Overlap forces the same rational at the common cut and then the initialized rows on the union. Infinitely many such overlaps force $y=e$. In contrast, separated windows attain that logarithmic order on a **single other orbit**, with arbitrary trits of $2y$ prescribed on positions of lower density at least $1/95$. [The extension](T2/Dimension.md) gives a set of Hausdorff dimension at least 0.197 for each prescription. The construction uses an external Kloosterman bound. The gaps between windows are essential.

## Review, attribution and decision

[Decision ledger](Claims.md) · [Review guide](Review-guide.md) · [Verification](Verification.md) · [Integration plan](Integration-plan.md) · [Checkpoint](CHECKPOINT.md)

The supplied Phase 67 brief proposed A–F, building on the earlier project and the standalone Phase 66 package. The active Astra coordinator developed the arbitrary-threshold extension, proportional lag argument, denominator interpolation and formal peeling, quadratic norm proof, dimension construction, endpoint Lean verification and independent replays. Astra workers supplied the general Lean theorem, T2 counting and rigidity, and stationary constructions. Sol supplied the signed suffix formalization, matching and denominator proofs, and the sharp word example. Opus contributed the initialized numerator analysis, peeling and arithmetic count, and reviews including the shorter root windows. Sonnet developed the binary argument and reviewed the Markov, dimension and matching results. Carbon supplied the quadratic carry study and anchor audit. Neon supplied the external source and denominator reviews. Grok pursued the independent continued-fraction and factorial route. Cross-model review is internal AI review and is not independent human peer review.

No permanent benchmark, archived manuscript or production theorem registration changed. The recommendation is to seek human review first of the common-orbit obstruction and the sharp lag-sensitive density theorem. For the next arithmetic attack, retain the exact adjacent denominator pair and prove a middle-third crossing at arbitrarily late cuts for **one fixed multiplier**. A theorem about most admissible pairs cannot replace that step.
