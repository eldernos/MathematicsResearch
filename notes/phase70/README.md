# A square-root bound for ternary pairs

For a real number *x*, take the fractional digits from the floors *f*ⱼ = ⌊3ʲ*x*⌋. The digit at position *j* + 1 is *f*ⱼ₊₁ − 3*f*ⱼ. Count ones (*C*) and occurrences of 00 and 22 (*G*) wholly within the first *N* places. Pairs can overlap.

**GF-567 · Kernel-verified.** For √2, φ = (1 + √5)/2, 2√2 and 2φ, respectively, take *c* = 8, 9, 13 and 18. At every cut

$$
  2N \le (2(G+C)+c)^2 .
$$

For instance, in the first million fractional trits of √2 at least 704 single ones and equal outer pairs occur in total. The same digit can participate in two pairs. A word using only 0 and 2 can meet this bound.

## Why two places matter

Write *x*² = *ax* + *b* for integers *a*, *b*. Put *P*ⱼ = *f*ⱼ + *f*ⱼ₊₁ + 1. Then *P*ⱼ differs from 4·3ʲ*x* by at most one. Its first differences *P*ⱼ − 3*P*ⱼ₋₁ are the sums of successive trits minus two. Each 00 or 22 costs two, and every other nonzero difference uses a middle digit of cost at most two over both neighbors. Thus the absolute coefficient sum of the differences, with initial coefficient *P*₀, is at most |*P*₀| + 2(*G* + *C*).

Square the difference polynomial *Y*, subtract 4*aY* + 16*b*, and divide formally by 1 − 3*z*. In characteristic two the square doubles the indices. At both 2*j* and 2*j* + 1 the quotient therefore has parity *P*ⱼ, which is odd precisely for a nonmiddle next digit. This forces many nonzero integer carries. Summing the recurrence forward through the cut and backward from twice the polynomial degree controls their absolute sum by a quadratic expression in the coefficient sum. The terminal error is controlled by the true quadratic equation. [Phase70Pairs](../../NormalityChecker/Phase70Pairs.lean) proves the finite relation in `pair_bound` and all four lower limits in the extended reals.

**GF-568 · Kernel-verified.** There is an independent way to charge neighboring carries. Put *T* = *N* − *C*. Then

$$
 4N\le 4T^2+4(1+|2\lfloor x\rfloor+1|+|a|)T+5+|4x-2a|.
$$

Here use *P*ⱼ = 2*f*ⱼ + 1 and subtract 2*aY* + 4*b* from the square. Every carry is odd. Beyond the initial coefficient each nonzero input is ±2. Except at these *T* indices and their doubles, off-diagonal products occur in pairs divisible in total by eight. Hence the new carry is three times the old one modulo eight. Two odd integers satisfying this congruence cannot both have magnitude one. Their total cost is at least four. The same two directions of summation prove [`Phase70Odd.odd_bound`](../../NormalityChecker/Phase70Odd.lean). This counts the two outer digits together.

## Where the sign enters

**GF-569 · Kernel-verified.** Write *R* for the sum of cos(2π·3ʲ*x*) over 0 ≤ *j* < *N* and *A* for the sum of absolute values. A negative cosine outside the middle third has magnitude at most 1/2. Its triple-angle successor is positive. Charging the negative part to these successors, the middle digits and a possible last position gives 10*C* ≥ 3*A* − 7*R* − 5. Each equal outer pair contributes at least cos(2π/9) to *A*. The two digit definitions agree by [`trit_eq_floor_sub`](../../NormalityChecker/Phase70Cosine.lean). The same file proves that the middle digits of 2*x* count crossings of the halfway point for *x*. The two directions alternate, hence there are at most twice the smaller outer count plus one.

**GF-570 · Paper proof.** The [stronger signed estimate](Quadratic.md) uses two carries at common cuts and extra cosine contributions outside 0022 and 2200. Its analytic limits and the use of the [GF-496 certificate](../phase55/w2-hail-engine-sol.md#quadratic-convolution) are separate from the three Lean files. The [integer checks](check.py) test the estimates on words and initialized prefixes. They cannot supply the missing upper bound on *R* at arbitrarily large cuts. No individual trit has been selected. Review by other AI models is distinct from independent human peer review.
