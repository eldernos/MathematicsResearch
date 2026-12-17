# Research directions after Phase 77

*Research questions and proposed tests · 16 December 2026*

Can we prove that **one specified digit recurs infinitely often** in a familiar constant in a base of at least three? A first target is the digit 1 in the ternary expansion of ln 2. We would also count a proof for a different named digit, constant or base as progress. A prediction about an unspecified digit has a different meaning. In any infinite digit string over a finite alphabet at least one digit must recur.

The [research frontier](research-frontier.md) records results by phase. This page suggests what to try next. The [benchmark tables](benchmarks/progress.md), [open problems](open-problems.md) and [result registry](results.md) give the current evidence and scope.

## 1. Test the original logarithm

Two related preprints show how much can be done by selecting terms of a logarithm series. See [normal subsums](https://www.alphaxiv.org/abs/2612.normal-subsums-logarithm) and [normal partitions](https://www.alphaxiv.org/abs/2612.normal-partitions-logarithm). For the original sum we need a way to keep track of the dependence between the parts.

Here is a proposed test that uses every cut of the series. Let *n* start at zero. Set *H*₀ = 0 and compute the rational numbers

```math
H_n = 3H_{n-1} + \frac{1-(-1)^n}{2n} \qquad (n\ge 1).
```

Writing *x* = ln 2, the series for *x*/2 gives

```math
0 < 3^n x/2 - H_n \le \frac{3}{8(n+1)}.
```

Indeed, the terms of *x*/2 are 1/(*m* 3ᵐ) for positive odd *m*. After multiplication by 3ⁿ the omitted geometric weights sum to at most 3/8, and every omitted denominator is at least *n* + 1.

**Open arithmetic task.** Show that the fractional part of *Hₙ* visits each of the intervals [1/8, 3/8] and [5/8, 7/8] infinitely often. The two sets of visits can occur at different scales.

The reason for these intervals is elementary. The parity of ⌊3ⁿ*x*⌋ tells us which half of the unit interval contains the fractional part of 3ⁿ*x*/2. This parity changes precisely when the next ternary digit of *x* is 1. Each late visit by the rational head certifies the corresponding half, since its tail is too small to cross a boundary. Conversely, before a parity change the exact half-scale fractional part belongs to [1/6, 1/3) or [2/3, 5/6), with the two directions alternating. For *n* ≥ 8 the tail is at most 1/24. Thus infinitely many changes would give infinitely many visits to both proposed intervals. This is an equivalent formulation. The hard step is proving the visits.

Try to bound the signed difference between the two kinds of visits while retaining the initial value and every intervening summand. Test the proof on a sequence whose early digits agree with the original and whose later digits deliberately omit 1. Identify the exact arithmetic equality that fails for that sequence. A bound valid for both sequences cannot settle the question.

## 2. Keep several routes to a named digit open

| Input | Next experiment | Information that must survive |
|---|---|---|
| √2 | Apply the two [signed Pell tests](../notes/phase72/Quadratic.md) separately. Try to prove one sign first. | The initialized numerator, both adjacent denominators and the same absolute exponent of 3 |
| φ and √5 | Use 2φ = 1 + √5 at the same ternary positions. A proof that 1 recurs in √5 would force both 0 and 2 to recur in φ. | The orientation of each crossing of the half point, as in [GF-586](results.md#gf-586), with the doubling count in [GF-569](results.md#gf-569) |
| √3 and other algebraic inputs | Try the [signed block estimate](../NormalityChecker/Phase72Sine.lean) on the genuine orbit. Check the exact hypotheses of the [arithmetic remainder](../notes/phase72/Defect.md) separately. | Polynomial degree, integral coefficients, digit sign and choice of root |
| *e* | Look for an unbounded family of successes of one fixed rational-approximation test. Try retaining the preceding denominator in the residue calculation. | The same multiplier and starting phase at every success |
| π | Compare two exact series at identical digit positions. Seek a bound on the actual numerator over the available short interval. | A period averaged over other starting residues need not describe the required start |

For a quick check of the φ implication, write *z* = φ. A 1 in the doubled expansion occurs precisely when the fractional parts of 3ⁿ*z* and 3ⁿ⁺¹*z* are on opposite sides of 1/2. Upward and downward crossings alternate. The next trit of *z* is 0 for the former and 2 for the latter. Subtracting the integer 1 from 2φ leaves its fractional digits unchanged.

## 3. Quantify the approach to normality

The [first-order study of the decimal of the primes](https://www.alphaxiv.org/abs/2612.copeland-erdos-discrepancy) suggests a different question about a number already known to be normal. Even when all words of a given length approach the same frequency, can their counts eventually settle into a strict order?

Start with the 100 two-digit words in the decimal formed by concatenating the primes. Count overlapping occurrences, including pairs that span prime boundaries. Compare two experiments.

- Stop at the last prime below each power of ten. Determine whether two different pairs can remain tied to every order of a proposed expansion.
- Allow arbitrary prefixes. Determine which words approach 1% from one side and which cross 1% infinitely often.

For longer words, test a weighted count before enumerating every word. Counting appearances of a digit as the first member of a pair and subtracting its appearances as the second leaves only boundary terms. Any general test for persistent differences has to admit this cancellation. Compare integer concatenation in GF-564 with prime concatenation to isolate the role of the last digit and the next leading digit.

## 4. Separate the degrees of normality

- **Lambert series.** Seek the first word length at which uniformity fails. Test overlapping and aligned positions separately. Distinguish the probability calculation from the external theorem required to identify a particular arithmetic series with that law. Credit the arithmetic transfer to [Stefan Ringer](https://hexagonmath.org/pdf/2612.01141v1) where used.
- **Stoneham numbers and products.** Ask whether a given word has positive lower frequency along all prefixes. Matching its expected frequency on a subsequence gives a weaker conclusion. Retain the starting residue when changing base.
- **Sparse expansions and repetitions.** Use the [general repetition theorem](../reviews/phase67/R/General.lean) alongside a ternary expansion with 1s at powers of two and zeros elsewhere. Determine which repetition estimates can hold even while the digit 2 is permanently absent. Require any proposed recurrence argument to distinguish that example.
- **Alternative representations.** Test sparse selections in ln 3, arctangent series and polylogarithms. Record whether the selected terms belong to the original series, to one part of a grouped formula, or to a different representation with an added constant.

## 5. How to decide what to pursue

Use the [arithmetic search engine](engine/README.md) to compare the input, base, multiplier, starting positions, allowed errors and quantifiers of two results. A promising combination must work on the same arithmetic object. Two proofs that each supply infinitely many acceptable cutoffs may supply disjoint sets of cutoffs.

For each candidate record the strongest conclusion it really gives. A prescribed digit recurring, a lower count, bounded waiting times, a positive lower frequency, a limiting frequency, uniformity for a fixed word length and full normality are distinct claims. Record nonnormality, discrepancy estimates and rigorous limitations in their own right, following the [four research objectives](research-objectives.md).

Give priority to a result on an unchanged benchmark, a reusable proof that reaches several benchmarks, or a counterexample that eliminates an entire proposed method. A useful negative result identifies what the unsuccessful argument overlooked and gives the next investigator a specific test.
