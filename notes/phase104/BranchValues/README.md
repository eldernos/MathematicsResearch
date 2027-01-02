# Odd moments and the first escaping critical points

**Paper proof, with a finite certificate for the residue step.** Write K=ℚ(√7) with nontrivial conjugation denoted by a bar. If a nonzero Laurent polynomial g over K has all its exponents in an arithmetic progression of at most six positions, then for some positive odd n,

~~~math
[Y^0]\big(g(Y)\overline g(1/Y)\big)^n\ne0.
~~~

The conclusion allows missing positions and arbitrary coefficients. We also give a general necessary condition, valid without simple ramification, and a narrower test at larger widths.

## Branch values at any width

Let A be a complex Laurent polynomial with both extreme exponents −w and w present, w positive. If all odd constant terms of its powers vanish, **the set of finite branch values of A is stable under negation**. We claim neither equality of ramification partitions nor a symmetry of coefficients.

Divide the nonzero exponents by their gcd first. Substitution by an integral power preserves all constant terms. It also preserves the finite branch-value set since the power map surjects unramified onto the punctured plane and both poles remain poles. Thus assume gcd one.

For large t, A(Y)=t has w small and w large roots, with leading powers of t equal to −1/w and 1/w respectively. This follows by scaling at each pole, where the leading equations have simple nonzero roots. Write P(t) for the product of the small roots. As in the [width-four calculation](../../phase103/Lifts/README.md#2-the-small-root-invariant), expand the resolvent on the unit circle and take residues. The integrand 1/(Y(t−A(Y))) is regular at zero and has residue −y′/y at a small inverse branch y. Thus

~~~math
-P'(t)/P(t)=\sum_{j\ge0}[Y^0]A^j\,t^{-j-1}.
~~~

The series is odd, so P(−t)/P(t) is constant. Continue this identity around a loop based near infinity avoiding the branch values of both A and −A. On returning, continue out along the same ray. A continued product with k large factors has leading order −1+2k/w and nonzero leading coefficient. Thus every element of the joint monodromy has the same exchange count k in its two projections. Each projection is onto the corresponding monodromy group, since the finitely many extra regular values can be avoided by perturbing a loop.

If a finite value lacks a negative partner, a small loop reached by a path acts nontrivially in the first cover and trivially in the second. The same holds after conjugation by every joint element. Exchange count zero implies preservation of the whole small set. Consequently the normal closure of the first permutation in the first group preserves the small and large sets separately. Its orbits give an invariant partition. Transitivity makes the orbit sizes equal, greater than one and at most w.

Here is why no such partition exists. A block containing a chosen root gives an intermediate subgroup between its stabilizer and the full group. In the Galois closure of ℂ(Y)/ℂ(A), the fixed field of this subgroup is an intermediate field, hence ℂ(H) by Lüroth. Thus A=B∘H, where deg H is the block size. Indeed, conjugate roots agree on that field exactly when they lie in the same block. For generic large t these blocks are the fibers of H above the inverse images of t under B.

* B can have at most two poles since each has a nonempty inverse image. If it has two, H takes each pole value at just one of zero and infinity. A Möbius transformation taking these values to zero and infinity makes H a constant times a signed power of Y. Its degree would divide all lags by invariance under roots of unity.
* If B has one pole, make that pole infinity by changing the intermediate coordinate. Now B is polynomial and H has poles of positive order at both zero and infinity. Every u with B(u)=t tends in modulus to infinity. For large t each fiber H=u has roots near both poles by the local degrees. This contradicts the separation of the blocks.

This proves the necessary condition. The argument only needs nonidentity of local monodromy at a branch value.

## Exhausting the residue possibilities

Collect equal exponents, translate and remove the step. For A=g(Y)ḡ(1/Y), the actual width of g is the positive pole order when g is nonconstant after translation. Width at most four was treated in [GF-741](../../phase103/Lifts/README.md). Scale to minimum valuation zero at π=√7. Conjugation fixes the residue field and multiplication by a scalar changes moments only by powers of its nonzero norm. Shift the first surviving term to position zero **in the reduction** and normalize that coefficient to one by a unit. This does not shift the autocorrelation. Pad with zeros on the right to length six. It includes reductions losing either end or both.

The [checker](check.py) enumerates all 7⁵ normalized vectors. At each odd j through 17 it computes the constant term by summing squares of coefficients of the jth power of the input. Independently it packs the polynomial and its reversal in base 2¹⁷⁶ and extracts digit 5j of the jth power of their product. No carry is possible since the sum of the nonnegative coefficients is at most 36³⁴. Both methods give the same first failing witness for each eliminated vector. The successive survivor counts are

~~~math
2352,\ 452,\ 70,\ 70,\ 46,\ 38,\ 20,\ 20,\ 4.
~~~

The four vectors are (1,2,2,5,1,0), (1,3,1,4,1,0) and their reversals on the first five positions. Their autocorrelation is exactly Y⁴+Y⁻⁴ modulo seven, so **all** odd moments vanish there by parity. The short sieve alone would not prove this. Run both `python3 -I -B check.py` and `python3 -I -B -O check.py` and compare with [expected output](expected.txt).

## Escaping pair and wider test

Work in one algebraic closure at the ramified place, with valuation normalized by v(π)=1. Write aᵢ for the coefficient at lag i. In width five, a₄ reduces to 1 and a₅=πʳu with r positive and u a unit. More generally let w=4+d, d≥1, suppose the same reduction holds, a_w=πʳu and

~~~math
v(a_{4+j})>rj/d\quad(0<j<d),\qquad 7\nmid wd .
~~~

Assume a₋ᵢ is conjugate to aᵢ. The following test excludes odd cancellation whenever d is odd or twice an odd number, including d=1 and d=2. The strict inequalities exclude additional terms on the outer slope.

Multiplying YA′ by Yʷ gives a polynomial of degree 2w whose reduction is 4Yᵈ(Y⁸−1). Its eight distinct nonzero residue roots lift simply and have integral critical values. Choose λ with λᵈ=πʳ. Put Y=Z/λ and multiply YA′ and A by λ⁴. At unit Z their reductions are respectively

~~~math
Z^4(4+w u_0 Z^d),\qquad Z^4(1+u_0 Z^d)
~~~

where u₀ is the residue of u. Indeed the intermediate terms have positive scaled valuation by the strict inequalities, and terms below lag four vanish after scaling. Clear negative powers by multiplying by a power of the unit Z. The d nonzero derivative roots lift simply by Hensel's lemma over a finite extension containing the residue roots and λ. Their scaled values reduce to (d/w)Z⁴. Repeating for A(1/Y) with the **same** λ yields d small critical points, replacing u₀ by (−1)ʳu₀. Together with the eight units this accounts for the entire degree 2w.

For any two outer scaled values the ratio in the residue field has the form R⁴ with Rᵈ=±1. If R⁴=−1, R has order eight, which cannot divide 2d for these d. None of the outer values has a negative partner among the units either, by valuation. In particular at d=1 the two residues coincide and equal 4⁴/(5⁵u₀⁴). Coincident critical values do not cause an exception. These are statements about equality among algebraic numbers: take the splitting field of the critical polynomial over K and fix an embedding at the chosen place. An equality with a negative under a complex embedding would persist there. The branch-value condition is contradicted.

For width five the same unpaired value and normal subgroup give a second check replacing just the decomposition step. Normal orbits as above must have size five. Some finite inertia must swap the two blocks since finite loops generate and the cover is transitive. That requires five transpositions over a single value. The eight unit critical points split four and four over the two residue values ±2, and only two others escape. All are simple. This independently excludes such a swap.

The [compatible local solutions](../../phase102/TraceSeven/README.md#lifting-through-every-finite-precision) still exist by padding with a zero. They do not yield exact coefficients in K. There is no assertion that order 17 suffices in characteristic zero, that all width-six reductions have the specified form, or that arbitrary gaps, other slopes or ordinary digits of √7 are settled.
