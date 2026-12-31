# Five terms survive the test modulo seven

Combine repeated exponents first. For a nonzero Laurent polynomial g over K = ℚ(√7), divide by the power of π = √7 given by the least valuation of its nonzero coefficients. Reduction modulo π gives a nonzero Laurent polynomial h over the field with seven elements. Conjugation acts trivially on this residue field. Write ḡ for coefficientwise conjugation and call the constant term of (g(Y)ḡ(1/Y))ⁿ the original moment of order n. Put A(Y)=h(Y)h(1/Y) and let M(n) be the constant coefficient of its nth power. A nonzero residue rules out exact vanishing of the corresponding moment before reduction. Multiplication by a scalar only contributes a nonzero norm power to the original moment.

**Evidence.** [The Lean module](../../../NormalityChecker/Phase102Trace.lean) proves the coefficient extraction and Frobenius product identities and all odd zeros for the specific undilated example. The finite-dimensional algorithm, arbitrary dilations, lift induction and exact two-lag exclusion are paper proofs. Minimality uses the earlier finite elimination.

## A decision for each polynomial

**Paper proof.** Let W be the difference of the extreme exponents of h. On symmetric Laurent polynomials supported between −W and W put

~~~math
\Lambda f=\sum_j f_{7j}Y^j,\qquad T_r f=\Lambda(f A^r),\quad 0\le r<7 .
~~~

The input to Λ has width on each side at most (1+r)W ≤ 7W. Symmetry is preserved. Since A⁷=A(Y⁷) in this field, collecting multiples of seven gives

~~~math
[Y^0] f A^{7m+r}=[Y^0](T_r f) A^m.
~~~

Start with 1 in the even copy of the space. Read the base-seven digits of n from least to most significant, applying the indicated map and adding the digit to parity modulo two. After the last digit the constant coefficient is M(n). Appending zero digits leaves this output and parity unchanged, even though Λ can change the vector.

Keep a basis separately for each parity, storing each accepted vector with its original generating word. Start with the empty word. For each accepted vector enqueue its seven extensions. Accept a new vector exactly when it is independent of the basis for its parity. Linear dependence is preserved under a common continuation since parity determines the destination copy. Thus the accepted vectors span all reachable vectors at termination. The dimension bound is 2(W+1). A breadth-first search that has no increase in span on one round has stabilized. Starting with dimension one, any nonzero odd output has a witness with at most 2W+1 digits. Either exhibit such a word, or provide generating words including the initial state, with all seven extensions in the indicated spans and zero constant coefficient throughout the odd basis. These are finite certificates. The digit maps are an instance of the standard constant-term congruence method, not a novelty claim.

## Arbitrary dilations of a five-term witness

Take h with coefficients (1,2,2,−2,1) in degrees 0 through 4. Its integer autocorrelation at lags 0 through 4 is (14,0,0,0,1). Consequently A=Y⁴+Y⁻⁴ modulo seven. Every odd power has only exponents four times an odd integer. The invariant certificate is just the even vector 1. For 1 ≤ r ≤ 6 only exponent zero can survive Λ on Aʳ, and no such term occurs at odd r. Translation, reversal, multiplication by a nonzero residue and substitution Y ↦ Yᵈ for any positive integer d preserve all the zeros. This refutes a universal exclusion and works for every positive common step. It supplies a family of equally spaced examples with unbounded step, without classifying the other gap tuples.

The [earlier obstruction](../../phase101/TraceSeven/README.md) makes five minimal. To recheck the decisive enumeration independently, use a displacement z=(x,y,z₃) in the three gap coordinates. The corresponding difference of multiplicities is (−x,x−y,y−z₃,z₃). Its positive mass must be at most n, equivalently the sum of the four absolute values is at most 2n. This also suffices by padding both sides equally. Remove nonzero displacements of a single sign, divide out gcd and identify opposite signs. This gives 20 planes at order three contained in the 95 at order five. The rank of active planes is zero, one or two since all are perpendicular to a positive gap vector.

At rank zero (1,11,121) avoids every plane by positional uniqueness. For rank one the checker constructs a positive representative and verifies that its active set is exactly the specified singleton. Within either stratum the coincidences of terms through orders three and five are unchanged. Two independent planes give a positive primitive cross product up to sign whenever their intersection meets the positive octant. Every such ray is tested, including intersections of more planes. Higher moments are invariant under dilation. The checker obtains the 16 coefficient representatives by scaling and reversal of all admissible nonzero tuples. Direct convolution of h followed by summing squared coefficients recovers 663 rays and 66, 30, 8 and 0 surviving pairs of a ray and a coefficient representative after orders (3,5), 9, 11 and 13. For one or two terms the first moment cannot vanish. The inherited three-term test checks the complete two-gap arrangement, including repeated steps in ratio 1 to 2.

## Lifting through every finite precision

The first integer lift fails at moment one, but no fixed power of seven suffices to eliminate all lifts. Work with the coefficient vector (1,a,b,−a,1). Its lags below four are

~~~math
2+2a^2+b^2,\qquad 0,\qquad 2b-a^2,\qquad 0.
~~~

Set b=a²/2. Four times the constant term is F(a)=a⁴+8a²+8. At a=2, F=56 and F′=64 is a unit modulo seven. From a solution modulo 7ᵏ add 7ᵏ times the residue −(F(a)/7ᵏ)/F′(a) modulo seven. Taylor expansion gives a solution modulo 7ᵏ⁺¹. Thus for every k there are ordinary integer coefficients reducing to the given h with all odd moments divisible by 7ᵏ. The compatible limit is 7-adic. The order of these quantifiers matters.

## Why the exact two-lag identity fails in K

**Paper proof.** Suppose the conjugate autocorrelation were eY⁴ + ēY⁻⁴, e nonzero. Translate and normalize as above. The extreme coefficient cannot cancel, so g has degree four with nonzero constant. Reduction of its autocorrelation is nonzero because the residue Laurent ring is a domain. Thus e is a unit at π and t=−ē/e reduces to −1. In particular t is nonsquare in K. Multiplying through by Y⁴/e shows that X⁸−t must factor as two quartics exchanged up to scalars by conjugating coefficients and reversing.

Put s²=t. If s is nonsquare in K(s), so is its conjugate −s. A square root of s in the next quadratic extension has relative norm −s, hence cannot itself be square. This would make X⁸−t irreducible by the degree tower. Otherwise s=(a+bs)² over K(s) with a,b in K, giving 2ab=1 and t=−4a⁴. Taking norms gives norm(a)=±1/2. The negative choice would give norm −2 for 2a, excluded by reduction modulo seven and descent. Therefore aā=1/2. The factorization is

~~~math
X^8-t=(X^4+2aX^2+2a^2)(X^4-2aX^2+2a^2).
~~~

Each factor is separately fixed up to scalar by conjugate reversal. Both are irreducible. Indeed the squares of their roots are a(±1±i) of norm 2a² from K(i), a nonsquare in K because √2 does not belong to K. Each square generates K(i) and adjoining its root doubles the degree. The distinct factors therefore cannot be exchanged, a contradiction.

This rules out that exact autocorrelation, including all lifts with just those two lags. The missing implication is that all odd moments vanishing would force those lags alone. Extra lags may vanish upon reduction. No integer base construction or conclusion on the actual digits of √7 follows.

**Finite certificate.** Run `python3 -I -B check.py` and repeat with `-O` in this directory. The [checker](check.py) compares direct moments and digit words, tests lifts through 7⁸, and rejects reversed digits, wrong parity, a changed coefficient and promotion of the unmodified lift. For example (6,1) represents 13 and produces 4 for the four-term input with exponents 0,1,2,4 and coefficients 1,2,6,6. The all-precision statement follows from the induction above.
