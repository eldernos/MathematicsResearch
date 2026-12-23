# Least denominators for complete reciprocal-prime class pairs

**Finite certificate.** For the increasing-order decimal reciprocal-prime
sum, the first four complete pairs of length classes give least
denominators of 77, 780, 7,704 and 75,817 bits, respectively, in the
signed open intervals defined below. The first is
105,523,016,060,794,945,894,271. For base 2 the actual minima at
lengths 2 and 3 are 185 and 143, so the minima can decrease. These are
finite results. Natural-order irrationality, simple normality and
normality remain open.

## The interval and its meaning

Fix an integer base *b* ≥ 2 and list all primes increasingly. Write
*kᵢ* for the base-*b* length of *pᵢ*, and *Sᵢ* for the sum of the lengths
through *pᵢ*, with *S₀* = 0. Our real number is

~~~math
U_b=\sum_{i\ge 1}\frac{b^{k_i-1-S_{i-1}}}{p_i}.
~~~

For class *k*, let *sₖ* count the earlier digits, *Dₖ* be the product of
earlier primes coprime to *b*, and *mₖ* be the number of class primes.
Write *Bₖ* = *bᵏ* and *Wₖ* = *Bₖ*<sup>*mₖ*</sup>. With *pₖ,ⱼ* the class
primes in order, starting at index zero, define

~~~math
F_k=\sum_{j=0}^{m_k-1}\frac{b^{k-1}}{p_{k,j}B_k^j},\qquad
Y_k=D_k(F_k+F_{k+1}/W_k),\qquad \rho_k=D_k/(W_k W_{k+1}).
~~~

The finite interval is *Jₖ* = (*Yₖ* + *ρₖ*/*b*, *Yₖ* + *ρₖ*). Its two
endpoints are excluded. *Qₖ* is the smallest positive integer *q* for
which *Jₖ* contains *a/q* for some integer *a*. A minimum has a reduced
numerator and denominator. We work on the real line, so an integer
strictly inside the interval counts even when the corresponding arc
crosses zero modulo one.

**Paper proof.** At a cut immediately before a prime *p* > *b*, the
normalized infinite tail lies in (1/*b*, 1). The first head already
exceeds 1/*b*. In length *ℓ* ≥ 2 each head is bounded above by
*b*<sup>*ℓ*−1</sup>/(*b*<sup>*ℓ*−1</sup> + 1), strictly below
1 − *b*<sup>−*ℓ*</sup>. Multiplying by the preceding slot scales makes
the latter upper bounds telescope. At *p* = *b* in a prime base the
head is 1, so this bound cannot be used there. In base 5 the tail
starting at 5 already exceeds 1 + 1/35 from its first two heads.
Every complete pair in this note ends beyond *b*, including the
pair starting with the empty binary length-one class. An empty class
contributes *Fₖ* = 0 and *Wₖ* = 1.

The initialized shift *b*<sup>*sₖ*</sup>*Uᵦ* belongs to
(*Iₖ* + *Jₖ*)/*Dₖ*, where *Iₖ* is the integer from the genuine earlier
slots defined in [the stabilization proof](Stabilization.md). Hence
any decimal period *h* starting no later than the cut requires a reduced
denominator at most 10<sup>*h*</sup> − 1 in that initialized interval,
and in particular *Qₖ* ≤ 10<sup>*h*</sup> − 1. The same implication
holds with *b* in place of 10. The finite certificates restrict both
the cut and the period. The overlapping-pair theorem instead requires
unbounded minima along some subsequence, with no progression condition
on the lengths. It is reconstructed in [Stabilization.md](Stabilization.md).

## How the minimum is certified

The search uses the first integer *g* strictly above the current lower
endpoint. If it is strictly below the upper endpoint, return it in
these coordinates. Otherwise the interval lies in the closed bracket
[*g* − 1, *g*]. With *m* = *g* − 1 use the map *x* ↦ 1/(*x* − *m*),
reversing the endpoints. Equality with *m* maps to an infinite upper
endpoint, while equality with *m* + 1 maps to an excluded lower
endpoint of 1. Reversing the collected steps produces the candidate.

After each inversion the new lower endpoint is at least 1. The
denominator of the image of a reduced fraction *u/v* under the
inverse map assembled so far is *cu* + *dv*, with *c,d* ≥ 0. This
follows from the determinant −1 step *x* ↦ *m* + 1/*x*. The initial
translation can use a negative *m* and still gives denominator
coefficients 1 and 0 after the first inversion. At the stopping
step after an inversion, every reduced fraction in the current
interval has *v* ≥ 1 and *u* ≥ *g*: indeed *u* > (*g* − 1)*v*.
Thus the integer *g* attains the minimum in the original coordinates.
If the search stops before an inversion, denominator 1 is immediate.
The consecutive exact divisions are Euclidean steps on the two
endpoints, so the rational endpoint case terminates.

The checker recovers a separate minimality certificate from the
returned fraction *a/q* alone. For *q* > 1 let *s* be the inverse of
*a* modulo *q*, in [1, *q* − 1], and *r* = (*as* − 1)/*q*. The
fractions *r/s* and (*a* − *r*)/(*q* − *s*) have determinant one.
It checks that the target interval lies inside their closed bracket
and that *a/q* is strictly inside the target. Every rational
strictly between these two parents is a positive integer
combination of their numerator-denominator vectors, so its
denominator is at least *q*. At denominator *q* both coefficients
must be one. This certificate uses only endpoint comparisons and
the determinant identity, independent of the search's quotients.
For *q* = 1 strict membership suffices.

A third check tests integer denominators directly through the returned
denominator when *q* ≤ 4,096. For each tested *v* the first possible
numerator is ⌊*v* times the lower endpoint⌋ + 1. It is accepted exactly
when it is strictly below *v* times the upper endpoint. This also
verifies all 1,596 open intervals formed from distinct fractions in
[−1, 1] with denominator at most 9. Hand checks exercise integral
endpoints, an interior integer, crossing the origin, mediants equal
to the lower or upper endpoint, unreduced input fractions and
negative coordinates. The failure controls reject an excluded
endpoint and an interior fraction with a smaller competitor.

## Exact inputs, work bounds and comparisons

The [fixture](expected.txt) records 27 class pairs, covering lengths
1–10 in base 2, 1–6 in base 3, 1–4 in bases 5 and 10, and 1–3 in
base 6. A sieve below *X* = *b*<sup>*k*+1</sup>
supplies each pair, with no sampling of primes. For *X* ≤ 10,000,
trial division and a separately cleared sum also certify both
endpoints in 26 pairs. The main implementation assembles disjoint adjacent
substrings in a balanced tree with the rule (*F,W*) followed by
(*G,Z*) gives (*F* + *G/W*, *WZ*). Heads with base-dividing prime
denominators are included. Those primes are omitted only in *Dₖ*.

Let *T* = *kmₖ* + (*k* + 1)*mₖ₊₁* and *P* be the product of all primes
in the pair, including primes dividing the base. Both endpoints
have a common denominator dividing *b*<sup>*T*+1</sup>*P*. Their
absolute values are below 2*Dₖ*, by replacing every head and final
tail by 1 and bounding the advances by a geometric series. Thus
numerator and denominator bit lengths are bounded by

~~~math
L=3+\lceil\log_2 D_k\rceil+\lceil(T+1)\log_2 b\rceil
    +\sum_{p\text{ in the pair}}\lceil\log_2 p\rceil .
~~~

The initialized interval similarly uses denominator dividing
*Dₖ* *b*<sup>*T*+1</sup>*P*, with a numerator budget enlarged by
*sₖ* log₂ *b* + O(1) for the earlier shift. Intermediate class
fractions satisfy the same bounds with the corresponding substring.
The sieve uses O(*X*) storage and O(*X* log log *X*) marking work.
For *M* slots through the pair, there are O(*M*) rational operations
and exponentiations by class lengths or by slot counts, in addition
to the Euclidean search and constant number of bracket comparisons.
The search has O(*L*) Euclidean steps on O(*L*)-bit integers, with
O(*L*) more integer operations to evaluate the continued fraction.
These are operation counts, with integer division, multiplication
and gcd charged separately at the operand size. The proof of
minimality never scans to a huge *Qₖ*. There is no integer truncation
or rounding error. The largest pair uses a sieve below 100,000 and
endpoint denominators of at most 295,445 bits in the computation.
The experiment stops at the displayed ranges.

The column for an arbitrary incoming grid point tests whether the
least fraction *a/q* can be realized with some *N/Dₖ*. This requires
*qN* + *a* ≡ 0 modulo *Dₖ*, equivalent to gcd(*q,Dₖ*) = 1 since
gcd(*a,q*) = 1. The initialized column instead tests
*qIₖ* + *a* ≡ 0 modulo *Dₖ*. For example, in binary at length 3 the
grid allows the minimum and the genuine phase fails it. At length
4 a common factor already defeats the arbitrary grid at the relaxed
minimum. These tests concern the least relaxed denominator only.
The checker also separately minimizes in the entire initialized
interval. Reversing both retained decimal classes at length 2,
with the same earlier history, changes the least denominator to
one of 781 bits, from 780 bits in natural order.

Phase 87 gave the same interval and overlap theorem and two exact
decimal two-class period bounds, at lengths 2 and 3. Here the new
finite evidence includes exact fractions with determinant-one
certificates, the first and fourth decimal pairs and the grid
distinctions at their actual minima. The Phase 80 initialized
offset and tail bounds and the Phase 87 independent restriction
check give the comparison scope. The public v1 reciprocal-prime
preprint link could not be retrieved for a fresh reading. Its
scope here is taken from the repository record and Phase 87's
comparison. No conclusion in this note uses that preprint as a
premise. [Phase 80 §§2.1 and 3.3](../../phase80/Primes/README.md)
 · [Phase 87 §§4–7](../../phase87/Natural/Arcs.md)
 · [Phase 87 independent check](../../../reviews/phase87/B-arcs.md)
 · [Public record](https://www.alphaxiv.org/abs/2612.reciprocal-prime-restricted-permutations).

## Replay

Run from this directory in a clean scratch copy of the LF files on
Hail. Both modes compare exact stdout bytes against the fixture.

~~~sh
set -eu
python3 -I -B checker.py > normal.out
python3 -I -B -O checker.py > optimized.out
cmp expected.txt normal.out
cmp expected.txt optimized.out
sha256sum checker.py expected.txt normal.out optimized.out
~~~

For any reported pair, `python3 -I -B checker.py --fraction 10 4`
(with the chosen base and length) emits the exact two endpoints, the
minimum, its two parents when the denominator exceeds 1, and the
initialized minimum, in that order. Each fraction is encoded as
signed lowercase hexadecimal numerator, slash, and lowercase
hexadecimal positive denominator. The SHA-256 in each row is over
these ASCII fields separated by one space and terminated by LF.
Bit lengths in the fixture are metadata for these exact fractions.

The recorded runs used Python 3.14.4 on Hail, Linux x86_64, in a fresh
temporary directory. The ordinary and optimized replays both exited
zero with empty stderr and took 8.340 s and 7.998 s of wall time.
Both matched the 4,836-byte fixture. The input hashes were unchanged
after both runs. The optimized invocation with `--fraction 10 5`
failed at the documented cap with empty stdout. The exported decimal
length-4 record reproduced its row hash.

| File | SHA-256 |
| --- | --- |
| `checker.py` | `0884f9934811bf630e238d8d08e4a6f3dcb80f1721dbd666a66f5715cc8c80c4` |
| `expected.txt`, `normal.out`, `optimized.out` | `72fa41fa3d69fe6a27c20adc68359a85638f27a712cbbb98f043ecdeec33dc92` |
| Decimal length-4 record | `0a30b2f79fab625bd079a890a0f28c37cce5b78f381239b0540e92ed03640a2e` |

Cross-model review is not independent human peer review.

The decimal reversal compares relaxed minima. See the [independent reconstruction of all 27 pairs](../../../reviews/phase88/C-review.md).
