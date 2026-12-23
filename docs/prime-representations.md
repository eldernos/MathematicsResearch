# What happens to the digits of reciprocal primes?

[Roadmap for Phases 78–83](research-roadmap.md) · [Representation geometry](representation-geometry.md)

*Research design · Open targets for Phases 78–80.* Keep the primes fixed and change one feature at a time. First move a finite block. Then let each reciprocal continue forever. Finally change the order in which the primes enter. The bounds below are candidates to prove or refute, with the checks needed to decide them.

## Two controls and two questions

[Copeland and Erdős](https://users.renyi.hu/~p_erdos/1946-01.pdf) proved decimal normality of 0.235711131719… by counting. For each fixed word and tolerance, atypical strings of length *k* are exponentially scarce among all decimal strings. There are enough distinct *k*-digit primes to overwhelm them. [CC-70](../notes/phase76/Results.md#5-the-prime-decimal-first-order-profile) measures the remaining discrepancy, including prime boundaries. Compare [GF-564](results.md#gf-564) for the consecutive integers and retain the [two-digit word tests](research-directions.md#3-quantify-the-approach-to-normality).

**Arithmetic question.** Can the prime decimal be proved transcendental? [BC-48](constants/bc-48.md) keeps this open. [Mahler's 1937 result](https://ems.press/books/dms/252/4981) covers the consecutive integers in [BC-47](constants/bc-47.md). Reconstruct the rational approximation for one fixed digit length there. Replace consecutive integers by successive primes and write the error as a weighted sum of prime-gap deviations. Account for both the old prefix and the reduced denominator of the new approximation. One sufficient target is infinitely many distinct reduced fractions with error below 1/*q*<sup>2+ε</sup> for a fixed ε > 0. Test whether the proposed gap estimate achieves that saving. Failure of this construction leaves transcendence open.

**Distribution question.** How much of the counting proof survives replacing a prime with its reciprocal? Pair each positive example with a construction for which the same test should fail. Prefix counts, limiting frequencies, irrationality and transcendence have separate conclusions.

## One block, two placements

Fix an integer base *b* ≥ 2. For prime *p*, put *k* = 1 + ⌊log base *b* of *p*⌋. Use the following *k*-place block, with leading zeros if needed.

~~~math
B_b(p)=\left\lfloor\frac{b^{2k-1}}{p}\right\rfloor
\pmod{b^k}.
~~~

Use the least nonnegative residue. Equivalently take the first *k* fractional digits of the fractional part of *b*<sup>*k*−1</sup>/*p*. This convention covers *p* = *b* in prime bases. A finite exceptional term must be tracked exactly when restoring the tails. In decimal, 11 gives 90, 13 gives 76 and 17 gives 58.

**Consecutive placement.** For increasing primes *p*ⱼ write *k*ⱼ for their lengths and *S*ⱼ for the sum of lengths through *j*, with *S*₀ = 0. Test normality of

~~~math
C_b^{\rm rec}=\sum_{j\ge1} B_b(p_j)b^{-S_j}.
~~~

On a length class the absolute derivative of *b*<sup>2*k*−1</sup>/*t* exceeds 1/*b*. Bound the number of preimages of each block by a constant depending only on the base. Apply the atypical-string count before concatenation. Handle partial length classes using the total length of earlier complete classes, and count words crossing boundaries. Compare [Pollack and Vandehey](https://arxiv.org/abs/1309.7386) before claiming novelty. Test the generalization to maps with exp(*o*(*k*)) preimages by constructing a map with exponentially many collisions.

**Original logarithm positions.** Put the identical blocks back at their positions in the prime subseries of the Taylor expansion of log(*b*/(*b*−1)).

~~~math
T_b=\sum_p B_b(p)b^{-(p+2k-1)},\qquad
P_b=\sum_p \frac{1}{p b^p},\qquad R_b=P_b-T_b.
~~~

Here *k* depends on *p*. In decimal the 76 from 13 occupies places 15 and 16. In the concatenation it occupies places 7 and 8. The full logarithm also contains the term at 1 and all composite indices.

**Candidate bound.** If *Z*<sub>*N*</sub> counts zeros in the first *N* fractional places of *T*<sub>*b*</sub>, test

~~~math
\liminf_{N\to\infty}\frac{Z_N}{N}
\ \ge\ \max\left(0,1-\frac{1}{\log b}\right),
~~~

where log denotes the natural logarithm. The [prime number theorem](https://mathworld.wolfram.com/ChebyshevFunctions.html) gives a total length through primes ≤ *N* asymptotic to *N*/log *b*. This counts overlaps with multiplicity. For carries, examine a place *i* outside every block extended one place to the left. Blocks ending earlier vanish modulo one after scaling by *b*<sup>*i*−1</sup>. Later starts are distinct and at least *i*+2. Bound their geometric sum strictly below 1/*b*, checking strictness in binary. Charge at most one extra place per prime and handle the last cut. In decimal the proposed lower bound is about 56.57%. It would rule out simple normality. In ternary the zero bound alone falls below 1/3.

Vary the number of retained places to ⌊α log base *b* of *p*⌋ for fixed α > 0. Derive the nominal mass α/log *b*. Test true union lengths using prime gaps before trying any converse. Mass one at *b* = exp(α) is a counting threshold. It does not predict a transition in normality. For longer blocks the bounded-multiplicity argument alone may no longer suffice.

## Restore the tails

**Phase 79.** Ask whether decimal normality of *P*₁₀ would force every fixed length-*L* word of *R*₁₀ to have lower frequency at least (1 − 1/ln 10)10⁻ᴸ, and conversely with the roles exchanged in the implication. Both premises remain open.

1. Decompose the uncovered positions into intervals. Bound the number of endpoints by a constant times the prime count. Remove a fixed margin from each end, then let the margin grow after the prefix limit.
2. Prove that restricting a normal orbit to these positions preserves its law when their lower density is positive. One route takes subsequential measures of both pieces. Negligible boundaries give invariance and ergodicity of Lebesgue measure forces each positive-weight component to be Lebesgue.
3. On interiors bound the circular distance of the two orbits by the contribution of the next blocks. Control word endpoints before passing to digit counts. Try to break the proof by selecting isolated sites instead of intervals. Compare [OP-01](results.md#op-01) and [GF-248](results.md#gf-248).

For binary, first shorten the retained blocks until the bound leaves a positive fraction uncovered. For ln 2 itself, restore the composite terms and 1 explicitly. Identify the additional joint estimate needed at that step.

## Change only the order

**Phase 80.** Return to consecutive placement but let each reciprocal continue. For an ordering within each length class study

~~~math
U_b=\sum_{j\ge1} b^{-S_{j-1}}\frac{b^{k_j-1}}{p_j}.
~~~

At each cut multiply the partial sum by *b*<sup>*S*ⱼ</sup>. Check that its reduced denominator is the product of the primes so far coprime to *b*, since each occurs in just one denominator. Compare its base-*b* logarithm with *S_j*. [GF-10](results.md#gf-10) and [GF-33](results.md#gf-33) already allow all primes to persist in other constructions. The question here concerns short consecutive blocks with accumulated tails.

- First use independent uniform permutations in each length class. Given an output prefix and previously chosen primes, bound the number of choices compatible with the next complete block. Include the known offset from earlier terms and the bounded uncertainty from **all** future terms. Multiply the branching bounds and divide by the counts of ordered draws without replacement. [LS-20](results.md#ls-20) is a comparison for conditioning on the remaining pool.
- Target a uniform cylinder probability at most *b*<sup>−*N*+*o*(*N*)</sup> through **every** cut. To deduce almost-sure absolute normality, cover cylinders in each other integer radix by comparable base-*b* cells and sum exponential deviation bounds for fixed words and tolerances. Check the countable intersection.
- Restrict permutations to primes sharing the first ⌊√*k*⌋ digits. Estimate the total permutation loss, including small pools. Then test increasing order by writing the incoming fractional offset as a deterministic function of earlier primes. Identify which concentration bound fails or find a replacement.

An almost-sure theorem leaves the natural order unresolved. A useful negative result would exhibit identical denominator growth and demonstrably different digit laws. As further controls, compare prime gaps, prime-counting values, primorials, least common multiples and factorial valuations. For each, test the number of distinct blocks per length **before** importing a concatenation argument.
