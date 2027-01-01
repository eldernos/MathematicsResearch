# Additional lags in a width-four lift

**Paper proof with a finite certificate.** Let K=ℚ(√7) with its nonidentity automorphism written as a bar. Suppose the nonzero Laurent polynomial g over K has exponents in an arithmetic progression of at most five positions. Put

~~~math
A(Y)=g(Y)\bar g(1/Y),\qquad M_n=[Y^0]A^n.
~~~

**Some odd positive n has Mₙ nonzero.** This allows nonzero lags that disappear on reduction, including the new five-term test of [GF-734 and GF-735](../../phase102/TraceSeven/README.md). There is no bound of 13 for the first nonzero moment in characteristic zero in this argument. It does not concern arbitrary five-term gap tuples, wider support with only five surviving residues, or discrepancy at any fixed base.

## 1. Reduction and the local test

Translate and remove the common step. This preserves every moment since substitution by any nonzero integer power preserves the constant term. Collect equal exponents before reduction. Scale g to minimum valuation zero at π=√7. This multiplies each Mₙ by a nonzero norm power. Conjugation is trivial on the residue field. Shift the reduced polynomial to start at exponent zero and scale its constant coefficient to one. If all odd moments vanish, the [exact sieve](check.py) leaves precisely

~~~math
(1,2,2,5,1),\quad(1,3,1,4,1),\quad(1,4,1,3,1),\quad(1,5,2,2,1)
~~~

modulo seven. Indeed among all 7⁴ possibilities, including zero coefficients, compare direct autocorrelation powers with sums of squares of coefficients of powers of the input at each odd order through 13. Among the 6⁴ all-unit cases the successive counts are 160,38,10,10,10,10,4. Every survivor has autocorrelation Y⁴+Y⁻⁴. In particular no shift of the reduced support was needed once the original support was placed in [0,4]. We may realize the last scaling over K and henceforth assume precisely this reduction.

Write e for the coefficient of Y⁴. Then e and ē reduce to 1 and M₁ forces the constant term to be zero. Write A=U+B with U=eY⁴+ēY⁻⁴ and B having coefficients b₁,b₂,b₃ at positive lags and their conjugates at negative lags. All bᵢ reduce to zero. The derivative polynomial Y⁵A′ reduces to 4(Y⁸−1), so the eight critical points away from the poles are simple, with nonzero values reducing to 2 or −2. Indeed in any extension of the valuation the roots are units by the extreme coefficients, and their reductions are distinct by separability.

For comparison, in M₂ₛ₊₁ the linear term in B vanishes and the quadratic term for s≥1 is

~~~math
{2s+1\choose2}{2s-1\choose s}(e\bar e)^{s-1}
\operatorname{Tr}\big(\bar e(2b_1b_3+b_2^2)\big).
~~~

Only the modes ±4 contribute. The cubic term is the binomial factor (2s+1 choose 3) times the constant term of U^(2s−2) B³. Here the only relevant modes of B³ are 0 and ±8, with coefficients 3 Tr(b₁² b̄₂)+6 Tr(b₁b₂ b̄₃) at zero and 3b₃²b₂ at +8. Pair with the opposite modes of U by the ordinary binomial formula. These coefficients retain their divisibility by seven, for instance the quadratic prefactor at s=3 is 210. No division by such a prefactor modulo seven is implicit.

If the three bᵢ have minimum finite valuation r, write bᵢ=πʳuᵢ. Dividing M₃ by π^(2r) and reducing gives the necessary equation 2u₁u₃+u₂²=0 in the residue field. An isolated minimum at lag two is impossible, as are simultaneous minima at one and three alone. A sole minimum at one or three passes this test, and equal valuations may cancel. For example the formal lags (a,2a,−2a) satisfy the quadratic equation identically. With a real rational multiple of seven these have nonzero cubic constant coefficient. The quadratic equation is only a tangent constraint. Allowing arbitrary conjugate lags relaxes the autocorrelation hypothesis and cannot certify a lift.

A genuine extra-lag example is g with coefficients (1+π,2,2,−2,1+π). Its constant lag vanishes, its positive lags are (−4π,0,4π,−6), and its cubic moment is 8064 by direct signed multiplication. The displayed unmodified integer lift (1,2,2,−2,1) has constant lag 14. Meanwhile the compatible lifts in GF-735 satisfy the two-lag identity to every finite precision. We need a global argument.

## 2. The small-root invariant

Now argue by contradiction over the complex numbers, fixing an embedding of K. Suppose every odd moment vanishes. For large t, A(Y)=t has four small roots of order t^(−1/4) and four large ones of order t^(1/4), by its two order-four poles. Let P(t) be the product of the small roots. On the unit circle the resolvent series converges for large |t|. Taking residues of 1/(Y(t−A(Y))) at the small roots, and observing regularity at zero, gives

~~~math
-\frac{P'(t)}{P(t)}=\sum_{j\ge0}M_j t^{-j-1}.
~~~

Here the residue at a root y equals −y′/y. The series is odd, so P(−t)/P(t) is a nonzero constant. Continue this identity around any loop based near infinity avoiding the branch values of both A and −A. A subset of four roots with k large members has product of order t^(−1+k/2). Consequently **each element of the joint monodromy group exchanges the same number of small roots for large roots in the two actions**. This holds for all conjugates, including conjugates of a small loop around a finite branch value. The two projections onto the individual monodromy groups are surjective since deleting additional regular values does not prevent continuation. A uniform element of the joint finite group therefore has uniform projections, without any independence assumption.

We use the usual correspondence between blocks and intermediate fields of a rational function. More explicitly, pass to the common Galois closure over ℂ(t). Its permutation actions on the roots are the analytic continuation actions. A block containing a chosen root gives a subgroup between its stabilizer and the group. By Galois correspondence and Lüroth's theorem a nontrivial block system gives a rational decomposition. Equivalent transitive actions give conjugate stabilizers, hence isomorphic intermediate function fields over ℂ(t). An isomorphism between the rational function fields in one coordinate is a Möbius change of variable, since the degrees of the map and its inverse multiply to one.

## 3. Dilations and reciprocal symmetries

If all lags are even, put b=b₂. Then M₃=3 Tr(b²ē). If b≠0, divide by π^(2v(b)) before reducing. The two terms contribute the same nonzero residue because the total valuation exponent is even. Hence b=0, leaving exactly the two lags forbidden by [GF-735](../../phase102/TraceSeven/README.md#why-the-exact-two-lag-identity-fails-in-k). Otherwise the lag gcd is one since 4 occurs.

Suppose A(λ/Y)=A(Y). Comparing nonzero coefficients expresses each λʲ in K, so the gcd gives λ in K. Also λ⁴=ē/e, and λ² reduces to 1. Indeed the reduction of λ is nonzero with order dividing both four and six, hence equals ±1. With Y=√λ Z the Laurent polynomial is reciprocal, hence a quartic in Z+1/Z. Its small set contains one element of each inverse pair. For a permutation preserving the pairs, exchange count modulo two is its sign parity: permutations of whole pairs are even and a flip changes one membership.

On each of the two covers only the two points Z=±1 can give an odd sign contribution at a finite branch value. A critical point elsewhere has its reciprocal partner with the same value. All are simple, and a small loop acts by one transposition per critical point at that value. Thus the two endpoint values A(±√λ), counted modulo two, must be invariant under negation by the joint exchange identity. Both reduce to 2 whereas their negatives reduce to −2. They must coincide. After dividing the scaled polynomial by its leading coefficient its lags 0 through 4 are therefore (0,x,c,−x,1).

Put z=x². Direct multiplication gives M₃=−6F, M₅=−10Q for this last normalization, where

~~~math
F=(c+2)z-c^2,\qquad
Q=-4c^4+4c^3z-6c^2+8cz^2+6cz+17z^2+12z.
~~~

Multiply Q by (c+2)² and substitute (c+2)z=c². The result is c⁴, with no division, so c=x=0. The [checker](check.py) derives these expressions by signed word expansion. This again leaves only the two lags excluded by the paper proof of GF-735.

## 4. Primitive actions

A primitive transitive group in degree eight is doubly transitive. Here is a short verification. The orbits on ordered pairs off the diagonal have constant out-valencies totaling seven, with a reverse orbit of equal valency. Valency one would give a fixed-point-free permutation commuting with the action. Its cycles form blocks, and even a single eight-cycle gives invariant blocks by taking its square. A symmetric valency-two graph would be a connected eight-cycle by primitivity and preserve its bipartition. If the action is not doubly transitive the smallest valency is at most three. A nonsymmetric three leaves one after its reverse. A nonsymmetric two leaves a symmetric three or a one. Thus the only remaining possibility gives a connected invariant cubic graph. Neither its three neighbors nor its four nonneighbors can split into smaller symmetric orbital unions, since these have valency at least three. Common-neighbor counts on edges and nonedges are consequently constants λ₀,μ₀, and counting paths of length two gives 3(2−λ₀)=4μ₀, impossible with μ₀ positive.

For the two degree-eight actions of the joint group, map their rational permutation modules to the multiplicative group of the common splitting field modulo nonzero constants, tensored with ℚ, by sending each basis vector to its root class. The all-ones vector maps to zero since the product of the roots is constant. The sum-zero submodules are irreducible: the commuting matrices are constant on the diagonal and off it by double transitivity, leaving room for just one nontrivial irreducible summand by complete reducibility. Both individual groups have the same transitivity properties since the target change t ↦ −t only relocates branch values. Each map is nonzero by growth at infinity, and the small-product identity gives a common nonzero image vector. Indeed the small product has order t⁻¹ and no positive power is constant. Hence the permutation modules are isomorphic.

A point stabilizer in one action thus has two orbits in the other, by the dimension of invariants. Translate an orbit of size k by the eight choices of the first point. Double transitivity on the second set gives a constant number k(k−1)/7 of these indexed blocks through each distinct ordered pair. Thus k=1 or 7. A singleton gives an equivariant bijection. The corresponding Möbius transformation preserves the pole pair, so A(aY)=−A(Y) or A(a/Y)=−A(Y). In the first case a² fixes every lag, hence a²=1, impossible at lag four. In the second the gcd again gives a in K and a⁴=−ē/e, impossible by reduction modulo π.

## 5. Imprimitive actions and the crossing case

Write A=B(H) with both degrees greater than one. If B has two poles, each has just one preimage by H, at zero or infinity. Changing the intermediate coordinate makes H a monomial up to scalar, already excluded by the lag gcd. More poles are impossible. Otherwise make B polynomial. Then H has equal pole orders one or two, as those orders times deg B equal four. Order one gives H=aY+b+c/Y and scaled reciprocity. At order two complete the square, obtaining A=H²+c₀. If H itself decomposes, the same pole argument gives dilation or scaled reciprocity. Otherwise H has primitive degree-four monodromy. It is doubly transitive since splitting three nontrivial neighbors into more than one orbit would give valency one, impossible as above.

Over u²=t−c₀ the two blocks of four solve H=±u. Each has two small and two large roots at infinity. The group preserving both blocks projects onto the quartic monodromy group on either block. If the two projection kernels coincide, the resulting faithful actions of the quotient are equivalent by the same stabilizer argument: both images are A₄ or S₄, since their orders divide 24 and are divisible by 12. Subgroups of index four are conjugate in either group (order three in A₄, point stabilizers in S₄ since a group of order six cannot act transitively on four points or faithfully with orbits of size at most two). Hence H(aY)=−H(Y) or H(a/Y)=−H(Y). Squaring gives dilation symmetry or scaled reciprocity of A, both excluded.

If the kernels differ, they have equal order as the two projection groups have equal order. The kernel fixing one block pointwise acts on the other as a nontrivial normal subgroup, thus transitively by primitivity. This holds in both directions. In a uniform conjugator coset, postcomposition by the kernel preserves the uniform distribution, fixes the first image and permutes the other images transitively. Thus the second image is uniform even conditional on the first.

At c₀ the four zeros of H are simple since a repeated zero would make a nonsimple critical point of A. Thus c₀ is nonzero by reduction, and its inertia is four transpositions each joining distinct blocks. At any other finite branch the transpositions are within blocks. Average the exchange identity from §2 over conjugation by the **whole joint group**. For the c₀ fiber, condition on which way the conjugator sends the blocks. A cross-block transposition hits the small/large cut with probability 1/2: fixing one image, the kernel moves the other endpoint transitively among four points. For a within-block transposition the probability is 4/6=2/3 by double transitivity, also on either coset. Exchange counts add for disjoint transpositions.

Consequently every finite branch value has its negative as a branch value. The expected count at c₀ is 2. At −c₀ it must be 2r/3, where r is the number of simple critical points there. This forces r=3. Of the eight finite critical points only one remains. It cannot lie above c₀ or −c₀, cannot have value zero and cannot have a partner above its negative. This contradiction completes the proof. It never requires a particular matching to send a selected pair to its complement.

## Verification and boundary

Run `python3 -I -B check.py` and repeat with `-O` here. Compare with [expected.txt](expected.txt). The rank of an arbitrary larger support is not bounded by this test. A different residue mechanism, extra higher-valuation terms outside the progression, a nonaliasing integer specialization and an actual discrepancy improvement for √7 are separate questions.
