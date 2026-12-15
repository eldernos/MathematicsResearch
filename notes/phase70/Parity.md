# Odd and even digits of the fourth divisor series

**CC-62 · Paper proof with finite certificates and external input.** Let *d*₄(*n*) count ordered quadruples of positive integers of product *n*. In the binary fractional expansion of

$$
 x_k=\sum_{n\ge1}d_4(n)2^{-kn},\qquad k=1,2,\ldots,
$$

let *Z*₀ and *Z*₁ be the limiting zero frequencies at odd and even positions respectively, starting at position one. Then

$$
 (-1)^k(Z_0-Z_1)>0.
$$

In fact the left side exceeds 1/(20*k*) for *k* ≥ 256. At each fixed stretch the digit limit comes first. The [earlier result CC-58](../phase69/Fourth.md) gives existence, pooled zero bias for every stretch, and these signs for 1, 2 and 3. The external input is [Stefan Ringer, Theorem 3.6](https://hexagonmath.org/pdf/2612.01141v1), an unrefereed preprint. His Proposition D.2 distinguishes phase laws at stretch one. The present calculation compares one digit at every stretch.

## Phase and coupling

Retain the joint law π of [CC-58](../phase69/Fourth.md). At each prime take independent valuations *v* of probability (1−1/*p*)/*p*ᵛ. Factor the binomial coefficient (*v*+3 choose 3) as 2ᵉ*u* with *u* odd. Multiply the odd parts to get *U*, and sum the exponents modulo two, subtracting *k* if the valuation at two vanishes, to get *A*. Thus π<sub>a,u</sub> = Pr(*A* = *a*, *U* = *u*). The dependence on *k* is only through parity. The binary cut preceding position one is even. After a cut of parity *s*, column *i* ≥ 1 has independent Poisson jumps of size *u* at rates (2/*k*)π<sub>(s+i) mod 2,u</sub>. Indeed the block subposition indexed by *j*,ρ lands at *i* = *kj* − ρ, and changing the binary cut shifts this parity. The source subtraction in *A* and the cut shift are both necessary.

Write *S*ᵢ for column sums. The incoming carry beyond a block has expectation at most 4 E*U*/(3*k*), since the two alternating sets of binary weights have sums 2/3 and 1/3. For any even block length *n*, put *X* = Σ 2<sup>n−i</sup>*S*ᵢ within the block. Let *w* count one bits of a nonnegative integer. Subadditivity under addition and 2<sup>w(u)</sup> ≤ 1 + *u* give

$$
 \mathbb E\,2^{w(X)}\le\exp(n\mathbb E U/k).
$$

This follows by multiplying the Poisson generating functions, with each class used *n*/2 times. The distance to the next multiple of 2ʳ is at least 2<sup>r−w(X)</sup>, since with at most *w* ones the largest residue uses the highest bits. The independent omitted carry thus crosses this boundary with probability at most its mean times 2⁻ʳ exp(*n* E*U*/*k*). For a block's outgoing carry use *r* = *n*. For its **leading bit** use *r* = *n*−1.

## The infinite tail

Use twelve columns, including the leading bit. The number of jumps has mean *n*/*k* in either phase. With no jumps the phases agree. Exactly one jump contributes exp(−*n*/*k*)*d*/*k* to the signed difference, where, with class subscripts modulo two,

$$
 d=2(-1)^k\sum_{i=1}^{n}\sum_u
 (\pi_{1-i,u}-\pi_{i,u})\,\mathrm{bit}_{i-1}(u).
$$

The sign follows by subtracting one probabilities in the opposite order. Two or more jumps cost at most *n*²/(2*k*²) in the difference since both errors lie in the same interval starting at zero. The [tail checker](tail.py) certifies *d* > 0.47 for both joint laws by using lower masses from the [original checker](../phase69/fourth.py) and deducting twice *n* times the missing mass. The two lower bounds exceed 0.65256 and 0.47983 for even and odd stretches respectively.

The checker also bounds E*U* < 12. At primes through 100 use exact factors through valuation 39 and a geometric majorant thereafter, since successive binomial ratios are ≤ 44/41. Beyond 100, with *x* = 1/*p*, the factor is bounded by (1−*x*)⁻³ − 3*x*(1−*x*) because at valuation one the odd part is one. After subtracting one and dividing by *x*² the remaining series has nonnegative coefficients and value below ten at 1/100. Sum *p*⁻² over these primes by the integral bound 1/100 and use exp(1/10) ≤ 10/9.

For *k* ≥ 256 use exp(144/*k*) < 3, and allow 24/*k* for each tail mean. The scaled signed gap is therefore greater than

$$
 \frac{47}{100}\left(1-\frac{12}{256}\right)
 -\frac{144}{512}-\frac{48\cdot3}{2^{11}}
 =\frac{617}{6400}>\frac1{20}.
$$

## Finite range and replay

For stretches 4 through 255 [finit.py](finit.py) computes the incoming carry *C* for column one from columns *n*+1 down through 2, with a zero terminal condition. The queried bit is (*S*₁ + *C*) modulo two, so

$$
 Z_s=\frac{1+e^{-2\lambda}(2\Pr(C\text{ even})-1)}2,
 \qquad \lambda=2\Pr(A=(s+1)\bmod2)/k .
$$

The Poisson parity formula uses odd marks and independence. For terminal error take the smaller of the preceding bound with *r* = *n* and the initial mean times the product of the maximal column parity probabilities (1+exp(−2λᵢ))/2. The latter follows by coupling adjacent integers under each reverse floor step and telescoping. The [moment bound](eu.py) uses the same geometric argument with its own cutoffs.

Joint probabilities are bounded from below using the prime product through 5,000. The complementary class bounds the rate from above. Alternating exponential bounds, convolution through jump count 23, discarding out-of-range indices and flooring to multiples of 2⁻⁸⁸ preserve lower masses. The algorithm stores products in 184-bit fields, sufficient even for a product of two total masses of 2⁸⁸. It sums even and odd lower masses separately and subtracts coupling error from each, bounding the complementary events from above. Choosing the endpoint of the exponential interval according to the sign gives rational enclosures. Printed floating diagnostics play no role in the sign comparison.

From this directory with Python 3.11+ and gmpy2 2.3.2 run each command again with `-O` after `-B`. The first three stretches can be replayed with the original CC-58 instructions.

```sh
python3 -I -B tail.py
python3 -I -B finit.py 4 255
python3 -I -B finit.py 4 5 5000 16000 1024 40 flip
python3 -I -B finit.py 4 5 5000 16000 1024 40 no2adic
```

The last two runs require rejection of a reversed cut assignment and of omission of the source parity term, respectively. These certificates test limiting probabilities, without predicting the first place at which their ordering is visible.
