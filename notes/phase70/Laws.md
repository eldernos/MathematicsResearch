# Discrepancy and entropy of five binary expansions

For each fixed positive integer *k*, consider the sums of 1/(2<sup>kj</sup> ± 1) over the positive integers *j*, the odd positive integers or the squarefree positive integers, with signs as in the table. For a number *x* take the points {2ⁿ*x*}, starting at *n* = 0. The extreme discrepancy is the largest absolute difference between the empirical mass and length of a half-open interval. Write *D* for its limit and *h* for the entropy rate of the limiting binary process, in bits per bit.

**CC-59 · Paper proof and finite certificate with external input.** At *k* = 1 the five discrepancies increase strictly down the table. The entropy rates decrease strictly by [CC-56](../phase69/entropy/Separation.md). Moreover adding 1/3 reverses the zero bias of [CC-52](../phase69/lambert/README.md) in all five examples. Each interval below is rounded outward.

| Index set and denominator sign | Extreme discrepancy | Frequency of zero after adding 1/3 |
|---|---|---|
| All, minus | [0.013967238058, 0.013971991967] | [0.496824502334, 0.496828146842] |
| Odd, minus | [0.020995322506, 0.021000068995] | [0.495443105373, 0.495446989745] |
| Squarefree, minus | [0.029655724769, 0.029657632124] | [0.494137062561, 0.494139976031] |
| All, plus | [0.047509698452, 0.047514446796] | [0.491199579160, 0.491202058545] |
| Squarefree, plus | [0.069317265516, 0.069319172871] | [0.486816861648, 0.486817632929] |

**CC-60 · Paper proof.** Within each row *D* increases strictly and *h* decreases strictly with integer *k*. The [shift theorem](Shifts.md) explains why these orderings cannot give a general relation between discrepancy and entropy. See also the separate [fourth-divisor parity law](Parity.md).

## The arithmetic input

We use Stefan Ringer's [Theorem 3.6](https://hexagonmath.org/pdf/2612.01141v1), an external preprint, through the [five specializations and binary offset argument](../phase69/lambert/README.md). The arithmetic theorem and its classification are Ringer's. Our deductions use the full binary orbit, including every offset within a block of *k* bits. There is no new Lean endpoint here. Internal AI review is distinct from independent human peer review.

Write *t* = 1/*k*. The limiting law μ<sub>t</sub> is the fractional part of

$$
 T_t=\sum_{j\ge1}2^{-j}S_j,\qquad S_j=\sum_{i=1}^{P_j}U_{ji}.
$$

The independent Poisson counts have mean *t*, and the independent marks have the following distribution. Draw independent valuations *v* at primes *p* with masses (*p*−1)/*p*<sup>v+1</sup>. Retain the sign when taking the odd part, and assign zero to zero. At odd primes multiply the odd parts of 1+*v*, except that both squarefree rows use 1. At 2 use respectively the odd part of 1+*v*, 1, 1, the odd part of 1−*v*, and the sign of 1−*v*. Nonzero marks are odd, with total probability δ = 1 for minus and 3/4 for plus. In particular, the atom at zero stays in the simulation.

The product stabilizes almost surely by summability of 1/*p*². At an odd prime, with *x* = 1/*p*, the expected absolute factor is at most 1 + *x*²(2−*x*)/(1−*x*) ≤ 1 + 5*x*²/2 by using 1 at valuation one and 1+*v* thereafter. Summing reciprocal squares over odd integers from three gives less than 1/4. The expected factor at 2 is at most two. Thus E|*U*| ≤ 2 exp(5/8) < 4. Absolute convergence and all first-moment estimates follow.

## Why the limit is an interval oscillation

For any real *t* > 0 the law is invariant and mixing under doubling as a factor of the shift of independent columns. It has full support. With positive probability a finite prefix has any specified binary pattern using only marks +1 or no arrivals, followed by enough empty columns that the independent tail lies in any prescribed neighborhood of zero with positive probability. Use a grid point strictly inside the target arc. Ergodicity and full support exclude atoms, since an atom in an invariant ergodic probability forces a periodic orbit.

Consequently weak convergence from the arithmetic input gives uniform convergence of the empirical distribution functions. Partition at finitely many continuity points with mass increments below ε, use convergence there and sandwich intermediate values by monotonicity. Thus *D* is the range of *F*(*u*) − *u*, where *F*(*u*) = μ<sub>t</sub>[0,*u*). Complements give the same supremum as positive excess on circular arcs. None of this gives an effective onset in the actual expansion.

## Exact bounds at rate one

Run [discrepancy.py](discrepancy.py) with Python 3.11 or later and gmpy2 2.3.2, both `python3 -I -B discrepancy.py 20` and `python3 -I -B -O discrepancy.py 20`. Units are 10⁻¹². The integer pipeline adapts the [earlier carry certificates](../phase69/entropy/Separation.md).

1. Retain lower masses in units 2⁻⁹⁶. Multiply local laws through 10,000 with downward rounding and discard marks of magnitude over 3,200. For primes above this cutoff through *P* = 20,000,000 let *s* be a lower sum of reciprocal squares. An upper bound *b* for the total adds one rounding unit per prime and 1/(3(*P*−6)) for the two progressions ±1 modulo six by integral comparison. Retain factor 1 with mass 1−*b* and factor 3 with mass at least *s*(1−1/10000)(1−*b*) before rounding. These events use no valuation ≥2, or a single valuation exactly two. All omissions remain deficits.
2. Start at the degree-31 lower Taylor sum for exp(−1) rounded down. Convolve with the mark law and divide by the jump number at each step through 24. Drop out-of-range terms. Every stored mass remains a lower bound. Linear convolutions use 200-bit slots with nonnegative coefficients at most 2¹⁹² and explicit offsets for negative indices.
3. The incoming carry is the floor of a fresh tail, including for negative values. A reverse step takes *c* to ⌊(*c*+*S*)/2⌋. For two integer carries at distance one using the same column, the chance of disagreement is at most (1+exp(−2δ))/2 < 5/8 by Poisson parity. Telescope over unit distances and iterate using fresh columns. Starting from zero in place of the true carry costs at most ε = 5(5/8)⁶⁰ after 60 steps, since the initial mean distance is less than five.
4. For *M* = 2²⁰ compute the weighted column sum by doubling and adding, reducing modulo 2ʲ at step *j*. Dropped multiples disappear modulo *M* after the remaining doublings. Add the independent incoming carry and reduce modulo *M*. This gives lower masses for the finite model on the *M* dyadic cells. If their deficit is *f*, every event made of cells has absolute error at most *f* + ε for the true law. No normalization is used.
5. Take the range *w* of the stored cumulative excesses including both endpoints. Differences correspond to single intervals, so one error allowance suffices. Rounding both endpoints of any interval outwards costs at most 2/*M* in length. Hence *w* − *f* − ε ≤ *D* ≤ *w* + *f* + ε + 2/*M*. For the shift column use the [equal mixture of translations](Shifts.md) by 1/3 and 2/3. For each translation sum cells wholly in the first half for a lower bound and all cells meeting it for an upper bound, allowing wraparound and adding the deficit only on the upper side. Charge ε on both sides, then average. The checker also tests a sign mutation, excessive input mass and the floor of a negative odd carry.

## Varying the stretch

Poisson superposition gives μ<sub>s+t</sub> = μ<sub>s</sub> ∗ μ<sub>t</sub> on the circle. Every Fourier coefficient is nonzero, since the logarithm in the compound Poisson formula is an absolutely convergent sum by the first moment. Thus *D* > 0 and *h* < 1, since entropy rate one forces all binary blocks to be uniform. If the discrepancy of the sum equaled that of μ<sub>t</sub>, the positive excess of a maximizing arc translated against μ<sub>s</sub> would attain its maximum almost everywhere. Continuity and full support would force this for all translates. Their Haar average is zero, a contradiction.

For the entropy rate, let *b* denote the conditional mean of the sign (−1)<sup>bit</sup> of the first digit given all later digits. Then *h* is the mean binary entropy of (1+*b*)/2 by stationarity and reverse conditioning. At rate *s*, conditioning on all later **columns** leaves the first-column parity independent with mean exp(−2δ*s*). The incoming carry changes only its sign. Taking conditional expectation again shows |*b*| ≤ exp(−2δ*s*).

Given both future digit strings, the carry into the first bit of their sum is known. Its first-bit conditional sign is therefore the product of the two independent conditional signs up to a known sign. The future of the sum contains at most this conditioning information. By concavity of entropy and the nonnegative even-power expansion

$$
 1-H_2((1+u)/2)=\frac1{\log 2}\sum_{j\ge1}\frac{u^{2j}}{2j(2j-1)}
$$

we obtain 1−*h*<sub>s+t</sub> ≤ exp(−4δ*s*)(1−*h*<sub>t</sub>). This proves strict monotonicity for the rate, without a claim about the entropy of a single digit. For the arithmetic application set *t* = 1/*k* only after doing this comparison.
