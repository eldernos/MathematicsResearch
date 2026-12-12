# Phase 59 Wave II · Common divisors at ternary returns

**Paper proof, unconditional.** Let \(\alpha=\sqrt d\) for \(d=2\) or \(5\), \(q_m=3^m\), \(P_m=\lfloor q_m\alpha\rfloor\), \(u_m=q_m\alpha-P_m\), and \(D_m=dq_m^2-P_m^2\). Suppose a nonzero trit at cut \(m\) is followed by \(j-1\) zeros and a trit \(a\in\{1,2\}\) at \(n=m+j\). As \(n\to\infty\) through these returns,

$$
v_3(D_n+a^2)=j=o(m),\qquad \gcd(D_m,D_n)=3^{o(n)} .
$$

The gcd includes **all** primes, even when the primes vary with the cut. More generally, \(\gcd(D_m,D_n+c)=3^{o(n)}\) for each fixed integer \(c\). These are conclusions on the genuine floors. The external input is the published \(p\)-adic Subspace Theorem. The gap bound already follows from Wave I C0 on \(P_n-a\). The two-cut gcd estimate requires a further argument.

**Conditional on ordinary rational \(abc\)** (combined with §3's published \(p$-adic Subspace Theorem via Equation (3) for the joint-radical overlap; Equation (4) and the linked-difference bound use \(abc\) alone). At the same returns, the radical of \(D_mD_n\) is \(3^{2n+o(n)}\). Every \(s^2\mid D_mD_n\) has \(s=3^{o(n)}\), with unrestricted prime support. There is also a radical bound for the nonzero linked difference \(3^{2j}D_m-D_n\). The scope of C1's shift is important. It controls \(dq_n^2-(P_n+t)^2\). Its proof does not give an exponent-one radical bound for the additive shift \(D_n+4\).

**Open.** Eventual omission of trit 1, or eventual avoidance of the raw residue bands, has not supplied a power-sized divisor on a single fixed-root trajectory. In particular the results do not establish cofinal occurrence of 1 for either root, and `OB-02` remains open. Section 5 constructs arbitrarily long linked windows satisfying both avoidance tests and the radical limits simultaneously, and identifies the fixed-root equation that the construction relaxes.

The mathematics baseline is `530d2a864db055eeb0e6638b9ebf73c4c45c5ab2`. The inputs are [A1, §§1–4](w1-a1-ternary-multicut-sol.md) and [C0–C2](w1-c-subspace-abc-sol.md).

## 1. What the return forces

Write \(A=3^j\). The floor and norm links are

$$
P_n=AP_m+a,\qquad D_n+a^2=A K,\qquad K=A D_m-2aP_m.
$$

At a nonzero cut \(3\nmid P_mD_m\). Hence \(v_3(K)=0\), \(v_3(P_n-a)=v_3(D_n+a^2)=j\), and \(v_3(2aP_m+K)=j\). Apply C0 to \(P_n-a\), an integer within \(a+1\) of \(3^n\alpha\). This gives \(j=o(n)\), equivalently \(j=o(m)\). There is a direct Ridout comparison at the earlier cut. The error \(u_m=(a+u_n)/3^j\) is between \(3^{-j}\) and \(3^{1-j}\), and C0 gives \(D_m=(2q_m\alpha-u_m)u_m=q_m^{1+o(1)}\). Both arguments give an ineffective asymptotic bound.

There is also a direct check of the terminal shift at *every* sufficiently large cut. The factors \(P_n-2,P_n+2\) have sublinear 3-adic orders by C0. Their product has smaller 3-adic order than \(d9^n\) eventually. Thus

$$
v_3(D_n+4)=v_3(P_n-2)+v_3(P_n+2)=o(n).
$$

The same proof works for any fixed square \(a^2\). Section 2 treats nonsquares, other primes and simultaneous fixed shifts.

The rest of A1's forced factors can now be accounted for individually.

- A length-\(k\) zero block contributes \(3^k\) to \(P\) and \(3^{2k}\) to \(D\) at its end. A length-\(k\) block of twos contributes \(3^k\) to \(P+1\). C0 gives \(k=o(n)\) at terminal cut \(n\). For these fields the exact formula at *every* cut is \(v_3(D_m)=2\min(m,v_3(P_m))\), since \(d\equiv2\bmod3\).
- If a preceding return to \(m\) was also a 2 after \(h\) places and \(a=2\), then \(3^{\min(h,j)}\mid K+8\). This forced factor is subpower. The congruence alone gives no upper bound on excess cancellation in \(K+8\) for varying \(h,j\). The quotient \(K=(D_n+4)/A\) itself has size \(3^{n+o(n)}\) and fixed-prime part \(3^{o(n)}\). Here \(D_n=3^{n+o(n)}\), \(j=o(n)\), and Section 2 controls \(D_n+4\).
- At every cut the possible \(v_2(D_m)\) for \(P_m\) even, odd are respectively \(0,2\) for \(d=5\) and \(1,0\) for \(d=2\), by reduction modulo 8. Omitting 1 preserves the parity of \(P_m\). The difference at an outer return is \(4(AP_m+1)\). Its factor 4 alone forces no growing dyadic power in either norm. At nonzero cuts \(\gcd(P_m,D_m)=\gcd(P_m,d)\). The splitting condition on odd primes outside \(3d\) dividing \(D_m\) selects possible primes and gives no required multiplicity.
- A1 bounds the odd common divisor of three successive 2-return norms by \(\gcd(3^k+1,d^k-1)\), where \(k\) is the second gap. Since \(k=o(n)\) relative to its terminal index, this bound is subpower even for moving primes. Section 3 removes the third cut. A1's genuine \(\sqrt2\) triple at \(90,92,95\) with common odd divisor 7 is consistent with both results.
- The fixed-root floor lock in A1 applies for \(3\le j<m\) and next gap \(\ell\ge m-j+3\) for \(\sqrt5\), with the stated threshold \(m-j+2\) and parity cases for \(\sqrt2\). At cofinal genuine returns \(j=o(m)\) and \(\ell=o(n)=o(m)\). Thus only finitely many pairs can meet either long-gap threshold, even without an omission hypothesis. The pointwise trigger still reads a trit whenever its hypotheses hold. It cannot furnish cofinal hits via those pairs. The bounded-\(K\) regime \(\ell\ge m-C\) likewise occurs only finitely often for each fixed \(C\).

## 2. Fixed-prime parts of additive shifts

**External input.** Use the \(p\)-adic Subspace Theorem with \(N\) independent algebraic linear forms in \(N\) variables at each of finitely many places, including infinity. On primitive integer vectors, a product at most \(C H^{-\delta}\), \(H\) the maximum coordinate magnitude and \(\delta>0\) fixed, puts all solutions in finitely many proper rational subspaces. We use the \(r=n\) case of Theorem 1.1, inequality (1.1), checked in Evertse's May 2011 text on 2026-12-11. All finite-place coefficients below can be rational. No effective threshold or announced theorem enters. [Evertse, *The \(p\)-adic Subspace Theorem*, §1](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf)

**Paper proof.** In this section \(\alpha\) may be any positive real algebraic irrational, \(q=3^m\), \(P=\lfloor\alpha q\rfloor\), \(e=P-\alpha q\), and \([z]_T=\prod_{p\in T}p^{v_p(z)}\) for a nonzero integer \(z\) and a fixed finite set of primes \(T\).

First, for each algebraic number \(\beta\) and each \(\delta>0\), \(|e-\beta|>q^{-\delta}\) eventually. For real \(\beta\), take the primitive vector \((P,q,1)\). At infinity use \(X-\alpha Y-\beta Z,Y,Z\), and at 3 use the coordinates. Their product is at most \(|e-\beta|\). A rational plane containing infinitely many of these points gives a relation \(aP+bq+c=0\). Division by \(q\) gives \(a\alpha+b=0\), forcing \(a=b=c=0\). A nonreal \(\beta\) is separated from the real axis.

Consequently each nonzero \(G\in\mathbb Q[X,Y]\) vanishes on only finitely many \((P,q)\). Indeed expand \(G(\alpha Y+E,Y)=\sum_{i=0}^hY^i g_i(E)\) with \(g_h\ne0\). An infinite zero set in the strip \(|e|\le1\) would give \(|g_h(e)|=O(q^{-1})\) (zero if \(h=0\)). A nonzero constant is impossible. Factoring \(g_h\) otherwise gives a fixed algebraic root approached with power accuracy on a subsequence, contrary to the preceding paragraph. This step disposes of the exceptional subspaces in both polynomial applications.

For every \(F\in\mathbb Z[X,Y]\) with \(F(X,0)\not\equiv0\),

$$
[F(P,q)]_T=q^{o(1)}. \tag{1}
$$

Take all monomials \(X^aY^b\), \(a+b\le k=\deg F\), as coordinates. The claim for a nonzero constant is immediate. The vector is primitive since it contains 1 and has height \(O(q^k)\). At infinity take the basis \((X-\alpha Y)^aY^b\), whose product has magnitude \(O(q^W)\), \(W=\sum_{a+b\le k}b\). At 3 replace one pure \(X^a\) with nonzero coefficient in \(F\) by \(F\), leaving all positive \(Y\)-weights intact. These forms are independent and their product has 3-adic magnitude at most \(q^{-W}|F(P,q)|_3\). Use the same basis at \(p\in T\setminus\{3\}\), with product at most \(|F(P,q)|_p\). A violation of (1) by a fixed power makes the total product power-small in the height. A rational relation among coordinates on the resulting infinite subsequence would contradict the preceding paragraph. In fact if \(F=Y^r F_0\), \(F_0(X,0)\not\equiv0\), the exact structural factor is \([q^r]_T\) times \(q^{o(1)}\).

Taking \(F=dY^2-(X+t)^2+c\) proves (1) for all fixed integer numerator shifts \(t\) **and** additive shifts \(c\). It also applies to any fixed finite word substituted in a linked cut. This result controls any fixed finite set of primes. It does not replace a radical estimate at moving primes.

### Repeated words with varying periods

For \(0\le m<n\), set \(\Delta=P_n-P_m\). Uniformly as \(n\to\infty\),

$$
\log_3[\Delta]_T-\log_3|u_n-u_m|=o(n). \tag{2}
$$

Indeed for \(n-m\to\infty\) take \(x=(3^n,3^m,\Delta)\), the forms \(X,Y,\alpha(X-Y)-Z\) at infinity and the coordinates at \(T\cup\{3\}\). The product equals \(|u_n-u_m|/[\Delta]_{T\cup\{3\}}\). The common gcd of the vector is a power of 3, so primitive reduction leaves this product unchanged. In an exceptional plane divide a rational relation by \(3^n\). The limit forces the first and third coefficients to vanish by irrationality, then the second vanishes too. For a fixed separation \(h=n-m>0\), use \((\Delta,3^m)\) and slope \((3^h-1)\alpha\) in dimension two with forms \(X-(3^h-1)\alpha Y,Y\) at infinity. The same product and rational-line argument apply. Every sequence of gaps has a constant or divergent subsequence after extraction. Both summands on the left of (2) are nonnegative and the tails are distinct by irrationality.

If the two cuts share \(B\) preceding trits and \(L\) following trits, then \(3^B\mid\Delta\) and \(|u_n-u_m|<3^{-L}\). Thus \(B+L=o(n)\). If a word of length \(h\) repeats \(r\ge2\) times just after cut \(m\), comparing cuts \(m,m+h\) gives \((r-1)h=o(m+h)\), even when \(h\) varies. This is the qualitative Subspace Theorem obstruction to long repetitions, with its local-product proof included here. For the broader stammering criterion see [Adamczewski and Bugeaud, *Annals of Mathematics* 165 (2007)](https://annals.math.princeton.edu/2007/165-2/p04).

## 3. Common divisors including moving primes

**Paper proof, unconditional.** For coprime nonzero \(F,G\in\mathbb Z[X,Y]\), where coprime means in \(\mathbb Q[X,Y]\),

$$
\gcd\bigl(|F(P,q)|,|G(P,q)|\bigr)=q^{o(1)}. \tag{3}
$$

Here constants and thresholds may depend on \(F,G,\alpha\). The assertion concerns the gcd of *two values*. A large square dividing a single value need not divide any second value.

Let \(I=(F,G)\subset\mathbb Q[X,Y]\). The codimension of \(I\) in the polynomial ring is a finite number \(C\). To see this, Bézout over \(\mathbb Q(Y)[X]\) and clearing denominators puts a nonzero polynomial of \(Y\) alone in \(I\). Interchanging \(X,Y\) does the same for \(X\). Reduction by the two univariate polynomials leaves only finitely many residue monomials. In total degree at most \(k\), let \(V\) be the subspace in \(I\). Its dimension \(N\) is at least \((k+1)(k+2)/2-C\). Choose a rational basis and clear constant denominators in the representations \(AF+BG\) so that each basis vector belongs to the integer ideal. Its evaluations form an integer vector \(z\) of height \(O_k(q^k)\), all coordinates divisible by the gcd in (3).

We bound the product of two systems of \(N\) forms on \(z\). At infinity express \(V\) in the basis \(E^aY^b\) after \(X=E+\alpha Y\). Row-reduce in descending order of \(b\), with any fixed tie-break. The largest weight in each row is its pivot's \(b\), and the pivots are distinct. Since \(|e|\le1\), the product is \(O_k(q^W)\), with \(W\) from Section 2. At 3 row-reduce the original basis in *ascending* order of \(b\) and clear fixed denominators. Each row is divisible by the pivot power \(Y^b\). At most \(C\) pivots are missing, each of weight at most \(k\). Thus the finite-place product is at most \(q^{-W+Ck}\). Both changes of basis are invertible on \(V\).

Let \(g\) be the gcd of all coordinates of \(z\), and \(g'=g/3^{v_3(g)}\). Dividing by \(g\) multiplies the combined product by \((g')^{-N}\). If the prime-to-3 part of the gcd in (3) exceeds \(q^\eta\) infinitely often, fix \(k \ge 1\) large enough that \(N \ge 2\) and \(\eta N>Ck\). The primitive product is now \(O_k(q^{Ck-\eta N})\). It is power-small in the primitive height, so the Subspace Theorem produces a fixed rational linear relation on an infinite subsequence. The basis independence gives a nonzero polynomial in that relation, excluded by Section 2. Finally at least one of \(F,G\) is not divisible by \(Y\), so (1) bounds their common 3-part. This proves (3).

At a return the identity \(A^2D_m-D_n=a(2P_n-a)\) makes \(\gcd(D_m,D_n+c)\) divide both \(D_n+c\) and \(a(2P_n-a)-c\). The latter fixed linear polynomial is coprime to \(dY^2-X^2+c\), since substitution of its root for \(X\) leaves a polynomial with nonzero \(Y^2\) coefficient. Apply (3) at the terminal cut. In the special case \(a=2,c=0\), the odd common divisor divides \(P_n-1\) and \(d9^n-1\). The ideal \((X-1,dY^2-1)\) has codimension two, with quotient basis \(1,Y\). The same proof works for a block of any fixed nonzero integer value \(a\), independent of its length. For the all-zero block \(D_n=A^2D_m\), the common divisor is the entire earlier norm. This is where the nonzero terminal value matters.

## 4. Exactly where rational abc enters

**Conditional** throughout this section. Assume that for every \(\varepsilon>0\) there is a constant \(K_\varepsilon\) such that \(C\le K_\varepsilon\operatorname{rad}(ABC)^{1+\varepsilon}\) for every coprime positive triple \(A+B=C\). We use this statement as a hypothesis.

There is a uniform version of C1 useful for linked returns. Fix a positive integer \(b\), write \(q=3^n\), and let \(X=bP_n+t_n\) for integer shifts satisfying \(1+|t_n|=q^{o(1)}\). Then for \(M=|b^2dq^2-X^2|\),

$$
\operatorname{rad}(X)=q^{1+o(1)},\qquad
\operatorname{rad}(M)=q^{1+o(1)}. \tag{4}
$$

Eventually \(X>0\), \(X\asymp q\), and \(0<M\le q^{1+o(1)}\). Put \(d'=b^2d,\ g=\gcd(X,q),\ x=X/g,\ v=q/g,\ E=M/g^2,\ h=\gcd(x^2,d')\mid d'\). The positive triple with entries \(x^2,E,d'v^2\), divided by \(h\) and ordered according to the sign of \(d'q^2-X^2\), is pairwise coprime. Its largest entry is at least \(q^2/g^2\). Its radical is at most \(\operatorname{rad}(3d')\) times the smaller of \(xE\) and \(\operatorname{rad}(X)\operatorname{rad}(M)\). For each fixed \(\varepsilon\) the first bound gives

$$
g^{1+3\varepsilon}\ll_\varepsilon q^{2\varepsilon+o(1)} .
$$

Taking the upper logarithmic exponent and then sending \(\varepsilon\) to zero gives \(g=q^{o(1)}\). The second bound gives lower logarithmic exponent at least \(2/(1+\varepsilon)\) for the product of the radicals. Each exponent is at most \(1+o(1)\), so (4) follows. This argument allows moving subpower shifts while keeping \(b,d\) fixed.

For a nonzero integer \(y\), write \(S(y)=\prod_p p^{\lfloor v_p(y)/2\rfloor}\), the largest square root of a square divisor of \(y\). Then \(S(y)\le |y|/\operatorname{rad}(|y|)\le S(y)^2\). In particular \(S(X),S(M)=q^{o(1)}\) in (4).

- At any return of Section 1, C1 gives radical exponents one for both \(D_m,D_n\) on scale \(q_n\), since \(m/n\to1\). Equation (3) bounds their entire overlap. The identity \(\operatorname{rad}(D_mD_n)=\operatorname{rad}(D_m)\operatorname{rad}(D_n)/\operatorname{rad}(\gcd(D_m,D_n))\) gives the exponent two, hence \(S(D_mD_n)=q_n^{o(1)}\).
- More generally take a block of length \(j=o(n)\) with nonzero value \(w<3^j\). Then \(A^2D_m-D_n=w(2P_n-w)\). Equation (4) applies with \(b=2,t_n=-w\). The difference has size and radical \(q_n^{1+o(1)}\) and square root \(S=q_n^{o(1)}\). This includes A1's \(4(AP_m+1)\). A square divisor common to two cuts divides the difference. Divisibility of the difference alone does not put that square into either norm.
- For an **additive** shift the actual split is \((P_n-2)(P_n+2)+(D_n+4)=d q_n^2\). Even in the best case where the common normalization factor \(h\) is bounded (at returns \(h\) carries \(3^j = 3^{o(n)}\), which weakens the lower bound further), the available upper bound on the radical of the first summand is of order \(q_n^2\). This consumes the exponent two on the large side of \(abc\). At ordinary returns the odd overlap of \(P_n-2\) and \(P_n+2\) is one. By (4) both factors have radicals of exponent one, so their joint radical really has exponent two under the hypothesis. This split supplies no positive exponent lower bound for \(\operatorname{rad}(D_n+4)\). The fixed-prime result (1) for \(D_n+4\) still holds unconditionally. A moving square in \(D_n+4\) alone does not contradict (4).

Thus (4) excludes any proposed cofinal return family that actually forces a fixed positive power in \(S(D_mD_n)\), or in the square root of a nonzero short-block difference. General trit omission has so far forced only the explicitly accounted-for factors.

## 5. Linked controls with both kinds of avoidance

**Paper proof, unconditional construction.** Fix \(d\), a prescribed parity, a period \(p=2\) or \(3\), and a length \(L\). The words are repetitions of `02` or `002`. Their first \(L\) trits can be realized after arbitrarily large cuts with the following simultaneous constraints. Write \(Q_i=3^{m+i}\) for \(0\le i\le L\).

1. The prefixes \(P_i^*\) are floors on **one** quadratic trajectory throughout the window. Its integer norms \(N_i\) satisfy \(0<N_i<2P_i^*+1\), the exact two- and three-cut norm identities, and \(N_i\equiv dQ_i^2-(P_i^*)^2\bmod FQ_i\) for any prescribed fixed modulus \(F\) divisible by 280. The parity remains the prescribed one. The modulus includes 8 for the norm parity classes and both odd factors 5 and 7 that can enter A1's triple-gcd sieve for these periods.
2. Every cut, including the terminal one, misses the closed raw bands computed from the **prefix square**. These are \([0,1/20000]\cup[4/81,1/2]\) for \(\sqrt5\) and \([0,1/350]\) for \(\sqrt2\). At every complete return the exact valuation of \(N_i+4\) equals \(p\). Period 3 realizes A1's \(j\ge3\) hypothesis with a short following gap.
3. For any fixed finite list of shifts \(t,c\) and \(\eta>0\), one may require \(S(y)<Q_i^\eta\) for every \(y=P_i^*+t\) and \(y=N_i-2tP_i^*-t^2+c\) at every cut. All these absolute values are comparable to \(Q_i\) for fixed parameters. Diagonalizing gives arbitrarily long windows on which C0's fixed-prime and size conclusions and C1's exponent-one radical conclusions hold **as actual limits**, uniformly across the window for each fixed shift. This existence proof uses no \(abc\) and even handles additive norm shifts in this model.

**Construction.** Put \(\theta=2/(3^p-1)\) and \(\theta_i=\{3^i\theta\}\). For \(p=2\) the cycle is \(1/4,3/4\), and for \(p=3\) it is \(1/13,3/13,9/13\). For \(d=5\) all fractional parts \(\{2\sqrt5\,\theta_i\}\) are strictly between 0 and \(1/2\). For \(d=2\) they are strictly between 0 and \(349/350\). These ten comparisons follow by squaring positive endpoints. Each limiting raw residue \(\{-2\alpha\theta_i\}\) has positive distance from the closed forbidden set and from the discontinuity at 0.

Set \(q=3^m\). For a candidate integer \(P\), take the least nonnegative residue

$$
N=(dq^2-P^2)\bmod Fq,\qquad R=P^2+N,\qquad \beta=\sqrt R/q.
$$

Restrict \(P/q\) to a small fixed neighborhood of \(\alpha\) and \(N/q\) to a small fixed neighborhood of \(2\alpha\theta\) inside \((0,F)\). Then \(u=\sqrt R-P=N/(\sqrt R+P)\) is close to \(\theta\). For all \(i\le L\), with \(A_i=3^i,\ w_i=\lfloor A_i\theta\rfloor\), we get

$$
P_i^*=\lfloor A_i\sqrt R\rfloor=A_iP+w_i,\qquad
N_i=A_i^2 R-(P_i^*)^2=A_i^2N-2A_iPw_i-w_i^2 .
$$

The tails \(u_i^*=A_i\sqrt R-P_i^*\) stay in compact subintervals of \((0,1)\) about \(\theta_i\). Thus \(P^2<R<(P+1)^2\) and \(\beta\) is quadratic irrational. Multiplying the anchor congruence by \(A_i^2\) gives the congruence modulo \(FQ_i\). The actual raw residue is

$$
\frac{(P_i^*)^2\bmod Q_i}{Q_i}
 =\{-N_i/Q_i\}=\{-2\beta u_i^*+(u_i^*)^2/Q_i\}.
$$

The strict margins give every required miss for sufficiently small neighborhoods and large \(q\). Prescribe the anchor to end in `02` with either parity. The shifted norm without \(c\) factors as \((u_i^*-t)(2P_i^*+u_i^*+t)\), so adding fixed \(c\) leaves its absolute size comparable to \(Q_i\). The exact return orders follow from the linked identity and the 3-adic unit at each nonzero cut. Reduction modulo \(F\) gives the same dyadic classes as for the target root and supplies the norm congruence for A1's odd triple-gcd calculation modulo \(3^p+1\).

To count candidates, fix a progression \(P\equiv r\bmod B\) of the prescribed suffix and parity on which \(v_3(A_iP+w_i+t)\) takes a fixed finite value for each tested \(i,t\). Choose an anchor in the desired class distinct from the finitely many rational roots and refine the class by a sufficiently high power of 3. We can take \(18\mid B\). There are \(\gg q\) candidates in the two neighborhoods, for these fixed parameters. Indeed on a block \(P=P_0+Bj,\ 0\le j<H\), the phase giving \(N/(Fq)\) is

$$
\frac{dq^2-P_0^2}{Fq}-\frac{2P_0B}{Fq}j-\frac{B^2j^2}{Fq}\pmod1.
$$

Rotation by \(2\alpha B/F\) is irrational. For some fixed \(H\) its initial orbit comes within a quarter of the phase interval's length of every point of the circle, uniformly after translation. Shrink the \(P/q\) neighborhood so the linear coefficient perturbation over \(H\) steps is smaller than one eighth of that length. At large \(q\) the quadratic perturbation is smaller than another eighth. Thus each block meets the phase interval. There are \(\gg q\) disjoint blocks. All constants may depend on the fixed stage.

At most \(O_C(q^{1-\eta})\) nonzero integers \(|y|\le Cq\) have \(S(y)\ge q^\eta\), by summing \(2\lfloor Cq/s^2\rfloor\) over \(s\ge q^\eta\), with \(0<\eta<1/2\) sufficient. The prefix maps are injective. For a shifted norm the residue modulo \(q\) is \(c-(A_iP+w_i+t)^2\). Equality of a value at \(P,P'\) implies

$$
q\mid A_i(P-P')\bigl(A_iP+A_iP'+2w_i+2t\bigr).
$$

By the choice of progression the last factor has the same fixed 3-adic order \(v\) as \(A_iP+w_i+t\), since 2 is a unit. Thus \(3^{m-i-v}\mid P-P'\) for large \(m\). Each value has only \(O_{i,v}(1)\) preimages in the anchor interval of length \(O(q)\). The finitely many square-divisor filters together remove \(o(q)\) candidates. Removing the genuine anchor \(\lfloor q\alpha\rfloor\) removes at most one further candidate.

For an explicit sequence take stages \(k\ge3\), \(L=k,\ F=280k!,\ |t|,|c|\le k,\ \eta=1/k\). Require increasing \(m\ge k^2\), \(|P/q-\alpha|<1/k\), and \(|u_i^*-\theta_i|<1/1000\) for every \(i\). Choose the least \(m\) and then the least admissible \(P\) by exact finite search over the digit, congruence, raw-miss and square-divisor tests, excluding the genuine anchor. The count proves termination with these additional open conditions. The tail margin supplies uniform size constants for each fixed shifted absolute value, since the possible centers are finite. Now \(|y|/\operatorname{rad}(|y|)\le S(y)^2\) and \([y]_T\le(\prod_{p\in T}p)S(y)^2\) give the asserted limits. The varying roots \(\beta\to\alpha\) share arbitrarily long initial prefixes with \(\alpha\), although the prescribed windows can occur after a bridge. Their length \(o(m)\) respects (2).

**Scope.** The fixed-root equality would require \(R=dq^2\) at the anchor. Under the strict floor bracket this identifies the genuine prefix and norm. The construction has \(R\ne dq^2\) and matches its reduction modulo \(Fq\). It proves neither an infinite avoiding trajectory for either prescribed root nor the splitting law for every moving prime of its surrogate norms. The sieve bounds square divisors of the listed individual values. It does not sieve common moving primes of distinct values.

**A complementary control preserving the two-cut gcd bound.** For each fixed length and either cycle, one can choose a fixed rational rescaling \(\beta=(s/3^v)\sqrt d\), arbitrarily close to \(\sqrt d\), whose genuine expansion realizes the window at infinitely many starts. The accumulation set of \(\{3^k\alpha\}\) on the circle is infinite. Otherwise it is a finite invariant set permuted by tripling. Eventually each orbit point is close to a unique point of this set, and successive nearest points follow the permutation. While sufficiently small, this circular distance is multiplied by 3 at every step, forcing it to be zero. That would make \(\alpha\) rational.

Choose an accumulation point \(z\) irrational or of denominator greater than \(F/\delta\), where \(\delta>0\) is smaller than the desired phase and slope tolerances. The values \(\{s z\}\) with \(s\equiv3^v\bmod F\) in \(3^v<s<(1+\delta)3^v\) form a \(\delta\)-net for large \(v\). For rational \(z\) this follows from the grid with denominator at least \(\operatorname{den}(z)/F\), and for irrational \(z\) from the finite rotation argument. Choose \(s\) placing \(\{sz\}\) within \(\delta\) of \(\theta\). Along a subsequence with \(\{3^k\alpha\}\to z\), the cuts \(m=k+v\) of \(\beta\) then have the required trits and raw misses by the same strict margins.

Here the norms are \(N_i=d s^2 3^{2(k+i)}-(P_i^*)^2\), with \(N_i\equiv dQ_i^2-(P_i^*)^2\bmod FQ_i\) once \(k\ge v\). In these congruences \(s\equiv3^v\bmod F\). The coefficient \(d s^2\) is a fixed nonsquare at denominator scale \(3^{k+i}\). Section 3 therefore applies to all complete adjacent returns on each such orbit. All prime divisors also obey the usual quadratic splitting condition away from \(3ds\). **Conditional on rational \(abc\)**, (4) and the product-radical conclusion hold on each fixed rescaling. Taking one sufficiently late window on each successive rescaling gives the corresponding diagonal limits. This complementary construction gives no unconditional moving-prime radical estimate on a prescribed rescaled orbit. Its coefficient at the original denominator scale changes between stages.

## 6. Finite certificate and review

The [standalone verifier](../../scripts/phase59_w2_ex_ternary_a1c2_astra.py) uses integer square-root floors, integer factorization and exact rational local products. Its embedded AST audit rejects floating and complex literals, the names `float` and `complex`, true division including augmented division, and optimization-sensitive assertions. Ten negative fixtures exercise these checks.

- **Finite certificate, unconditional identities.** For each root the verifier reconstructs all cuts \(0,\ldots,256\). It checks all consecutive nonzero returns with a positive initial cut, 176 for \(\sqrt2\) and 159 for \(\sqrt5\), including the prior-return congruence in 47 and 35 cases. It verifies the odd overlap at 98 and 78 returns to 2. The degree-two local product uses \(1\le n\le24,\ -2\le t\le2,\ c\in\{-4,0,1,4\}\), \(T=\{2,3,5,7\}\). There are 480 and 479 nonzero evaluations, with one zero skipped for \(\sqrt5\). All 4,560 pairs \(1\le m<n\le96\) per field test the backward-match valuation and the local factors in (2). Pivot counts and weight loss in the codimension-two example are checked at degrees 2 through 12. These are finite identities. They supply no asymptotic threshold.
- **Finite certificate, genuine adverse controls.** All ten strict cycle margins pass. Reading the three genuine A1 windows by integer square roots recovers their prescribed trits. Testing the raw residue just before each trit gives 12 misses in 13 cuts starting at the \(\sqrt5\) anchor 297, 13 in 14 starting at the \(\sqrt5\) anchor 328, and all 17 starting at the \(\sqrt2\) anchor 669. A finite trit window can include a terminal raw-band hit whose forcing argument uses further lookahead.
- **Finite certificate, conditional algebra only.** At \(1\le m\le9,\ d=2,5,\ b=1,2\), offsets \(-m,\ldots,m\) from \(\lfloor bq\sqrt d\rfloor\), all 396 normalized triples and radical upper bounds pass. The linked difference is checked at 65 nonzero blocks starting at the same cuts of the two roots with lengths 1 through 4. No uniform \(abc\) constant is inferred.
- **Finite certificate, relaxed controls.** At \(m=18,F=280\) the search constructs all eight combinations of field, parity and period \(p=2,3\), for two full periods each. It verifies the actual floors for \(\sqrt R/q\), linked norms, fixed-root congruences, raw misses, and \(S(y)^4<Q_i\) for \(t=-1,0,1\) and \(c=0,4\). There are 45 tested entries per period-two window and 63 per period-three window, counting repeats. For example the even \(\sqrt5\)-target period-three window has \(q=387420489,\ P=867032840,\ N=133812365\). Its largest tested \(S(y)\) is 32. Both complete return valuations equal 3. The finite exponent \(1/4\) illustrates the filter. The asymptotic limit rests on the count in Section 5.

The script bytes were sent over SSH to a memory-backed file on Hail, Linux x86_64, CPython 3.14.4, and executed with `python3 -I -B <script>` and `python3 -I -B -O <script>`. Both exited 0, with empty stderr and byte-identical 1,502-byte stdout. Repeating both modes on Windows with CPython 3.13.13 gave the same exit codes, empty stderr and the identical stdout digest.

- Script SHA-256 (12,340 bytes) `004aee1a2b8bf34f98a2a6ca877766c4b57d2bb9f939da48acb6fff693a96b7a`
- Raw stdout SHA-256 `8b1ca555b7ec957d74221c286fd238caef78cd87450939d128dc1de224f66d6a`
- Input SHA-256 at final review for A1 `25d9ecd5d2a5a1e562f0aaa54729a37fc943ae4452160f3297a3ae8defe2ea78` and for C0–C2 `7ee58639e6dc35c2a020227749f5df56f5b14cfd0036a1067da7b8644385320f`.

**Self-review.** The proof checks primitive normalization at the chosen places, the exceptional subspaces of the monomial lift, both signs of the shifted norm, the zero-word boundary of the gcd theorem, and the order of quantifiers in the window constructions. The mathematical deductions are paper proofs with the indicated external input or conditional hypothesis. Cross-model review is not independent human peer review.
