# Benchmark overlay · 14 December 2026

**Permanent status changes — 0.** All 50 constants and their identifiers are retained. This document compares the questions at [the Phase 67 pin](https://github.com/eldernos/MathematicsResearch/tree/2637db3b8255e4ab45e32ef093d5310ae35d345d/docs/benchmarks) with the incremental evidence. Each row inherits all prior positive and negative statuses. See [Claims](Claims.md) for withdrawn inferences.

| Constant | Before | After this investigation |
|---|---|---|
| BC-01 √2 | Balanced ternary support above $1.9862N^{1/3}$ eventually on paper | Ordinary ternary changes $\gg N^{1/4}$ and a [moving-arc estimate](D/Power-gap.md) on paper. Reflected overshoot and specified trit open. |
| BC-02 √3 | General algebraic estimates | [Signed support](C/Projection.md) $\gg N^{1/3}$ in odd bases on paper. No frequency assertion. |
| BC-04 φ | Logarithmic elementary ternary bounds | [Kernel-verified](C/Changes.lean) ordinary changes and [balanced corrections](C/Golden.lean) at sixth-root scale, including balanced corrections of $2\varphi$. Sharper constants (archived separately) on paper. No separate OB row. |
| BC-05 ∛2 | Algebraic digit bounds | Change exponents $1/5$ binary and $1/9$ ternary and decimal on [paper](C/Projection.md). |
| BC-06 plastic number | Algebraic digit bounds | [Countermodel](Reviews/Algebraic.md) for fixed congruence tests at primes admitting a local embedding, including 23. No general impossibility. |
| BC-07 √2 + √3 | Algebraic digit bounds | [Repaired proof](C/Projection.md) gives binary and ternary change exponents $1/8$ and $1/12$. |
| BC-08 π and BC-09 ln 2 | Restricted approximation results with external dependencies | [Unsigned support](D/Orbits.md) grows faster than log, also for the doubles. [Multi-cut limitations](D/Boundary.md). No opposite-sign bound or positive-density separation. |
| BC-16 $e$ | Signed floor alternatives and separated-window models | [Exact criterion](B/Sign.lean) and [true adjacent fractions](A/Doubled.md). Ternary 1 for $e$ and $2e$ separately open. Both outer trits together and all three together open. |
| BC-29 Euler square | Known nonnormality, simple normality open | [Weighted sign reduction](Reviews/Square.md). No cancellation theorem or persistent bias. |
| BC-31 fourth power | Distribution open | [Prime-count data insufficient](Reviews/Transfer.md). No proved entropy divergence. |
| BC-50 Stoneham product | $D^-=0$ and $D^+\le4/11+2.85\cdot10^{-45}$ | [Plateau test](F/Primary.md) and extended finite exclusions. Same asymptotic bound. |

| Family or problem | Previous question | What changes |
|---|---|---|
| BF-03, BF-08 | Mixed Stoneham products and Euler powers | Specific arithmetic tests in F only. Family statuses retained. |
| BF-22 | Algebraic irrational distributions | [Polynomial projection](C/Projection.md) and [state bounds](B/State-cost.md) under explicit prime hypotheses. No all-base normality. |
| BF-23, BF-24 | Rational logarithms and BBP-type constants | Limitations of denominator and joint entropy arguments. No family-wide upgrade. |
| OB-01–04 | √2 targets including OB-02 | More changes and less concentration still allow trit omission. |
| OB-05–09, OB-10–14 | π and ln 2, including OB-06 and OB-11 | Neither specified trit follows. The base-16 π test does not settle OB-07 in base four. OB-12 for ln 2 remains open. |
| OB-15–19 | $e$, including binary changes and OB-16 | No superlogarithmic binary theorem or recurrence. Earliest-repeat order unchanged. |
| EOP-07, EOP-13, EOP-14 | Borel, Cantor omission, weak Borel | Conditional three-lag test for two quadratics only. No full alphabet established. |
| EOP-08–10 | Normality of ln 2, π and $e$ | No new one-digit frequency, word frequency or normality result. |

A recurrence means unbounded count, which permits zero frequency. A change count can diverge using only two symbols. Even all symbols recurring would leave their frequencies and joint word laws undetermined. No result from the parallel Lambert investigation is counted.
