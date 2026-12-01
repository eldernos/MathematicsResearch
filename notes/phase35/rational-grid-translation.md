# Quantitative normality under rational-grid translations

Fix an integer radix *b* ≥ 2, write *T* for multiplication by *b* on the circle, and let *D*ₙ(*y*;*b*) be extreme interval discrepancy. Fix a positive integer *d* and let *B*ₙ(*z*,ε) be the number of *n* < *N* for which *T*ⁿ*z* is farther than ε from the grid of multiples of 1/*d*. Then for every positive integer *M* and 0 < ε < 1/((*b*+1)*d*),

```math
D_N(y+z;b)\le C_b d\left(M^{-1/2}+b^M D_N(y;b)\right)
             +2\varepsilon+\frac{M(B_{N+M}(z,\varepsilon)+1)}{N}.
```

The constant depends only on *b*. Counts here use complete orbit points from shift 0. The translated discrepancy is uniform in the interval, including circular arcs. This estimate needs a discrepancy bound for the unmarked input orbit and a same-orbit grid error count for the translation. It requires no joint distribution assumption.

## Proof

Call a start good if its next *M* orbit values of *z* all lie within ε of the grid. There are at most *MB*ₙ₊ₘ bad starts in the first *N* positions. On a good start, round each value to its unique closest grid point. Consecutive rounded values differ from the required relation *g*ⱼ₊₁ = *Tg*ⱼ by at most (*b*+1)ε. Since distinct grid points have circle distance at least 1/*d*, equality follows. Thus all *M* offsets on the block can be compared to one grid start *g*, with position error at most ε at every offset.

For a circle arc *I*, define the centered block average

```math
F_{g,I}(u)=\frac{1}{M}\sum_{j=0}^{M-1}\left(1_I(T^j(u+g))-|I|\right).
```

Under Haar measure each summand has mean zero. For two times at distance *r*, reduce the covariance by Haar invariance to the covariance of 1ᵢ(*u*) and 1ᵢ(*T*ʳ*u*). Partition into cells of length *b*⁻ʳ. On every complete cell the second indicator has mean |*I*|, while the first indicator is constant except in at most two cells. The absolute covariance is therefore at most 2*b*⁻ʳ. Squaring the average and summing the geometric series gives ∫ |*F*ᵍ,ᵢ|² ≤ *C*ᵦ/*M*. Its mean absolute value is at most the square root of this bound.

The variation of *F*ᵍ,ᵢ on the circle is at most *M*⁻¹Σⱼ<ₘ 2*b*ʲ. The variation of its absolute value is no greater. For the empirical measure of the first *N* shifts of *y*, the integral of this absolute value differs from the Haar integral by at most the variation times *D*ₙ(*y*;*b*), by the bounded variation discrepancy inequality. Both bounds are uniform in *g* and *I*. A starting grid point may depend on the actual orbit of *y*. Bound the contribution by the sum of the absolute values over all *d* possible choices, to avoid unproved independence.

Enlarge or contract *I* at both endpoints by ε and apply the preceding bounds to these arcs. A good block's average lies between the two rounded counts. Each changed arc length differs from |*I*| by at most 2ε. Bad starts contribute at most their fraction. Finally, averaging the same count over all *M* offsets of each start changes an initial-prefix frequency by at most *M*/*N*, by removing and replacing the at most *j* end terms at offset *j*. Taking the supremum over arcs proves the bound.

## Euler remainder and explicit Stoneham applications

Let *E*ᵦ = ∏ⱼ≥₁(1 − *b*⁻ʲ) and *z* = (*a*/*d*)*E*ᵦ, with fixed integer *a* and positive integer *d*. Write the product as Euler's signed pentagonal series. If there is no nonzero coefficient at indices *n*+1 through *n*+*R*, the scaled tail after the integer prefix at shift *n* has absolute value at most *b*⁻ᴿ/(*b*−1). The orbit of *z* at that shift is within |*a*|*b*⁻ᴿ/((*b*−1)*d*) of the grid. The coefficient support count through *X* is *O*(√*X*). By charging each excluded shift to one of the next *R* supported positions, *B*ₙ(*z*,ε) = *O*(*R*√(*N*+*R*)) for ε at least the displayed tail error. [Pentagonal identity and support](../phase20/euler-product.md) · [Kernel support count](../../NormalityChecker/EulerPentagonal.lean)

Suppose *D*ₙ(*y*;*b*) has a power saving with exponent ε₀ > 0. Take *M* = ⌊(ε₀/2) logᵦ *N*⌋ (at least one) and *R* = ⌈logᵦ *N*⌉. With fixed *a*,*d*, the grid error can be taken of order 1/*N*, and the fraction of bad starts is *O*((log *N*)²/√*N*). The bound gives

```math
D_N\bigl(y+(a/d)E_b;b\bigr)=O\bigl((\log N)^{-1/2}\bigr).
```

In particular this applies to every nonconstant rational polynomial in a Stoneham value α(*b*,*c*) with *c* > 2 and coprime to *b*, by ST-28. The bound covers rational remainders whose denominators have primes outside the radix. For denominators dividing a power of the radix, the direct sharp discrepancy transfer can give a better rate. This application is a written deduction from the existing Stoneham power saving and pentagonal support theorem. The qualitative mechanism is consistent with Rauzy's additive deterministic class, including the earlier rational-translation results. It does not supply a decomposition of a major unresolved constant. [ST-28 discrepancy theorem](../../docs/results.md#st-28) · [Earlier deterministic remainder results](../phase18/translations.md)
