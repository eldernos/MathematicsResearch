# Phase 50 A1 · Anchored numerators and the base-4 Fourier threshold

**Paper proof.** For any real \(x\), put \(e(t)=\exp(2\pi i t)\) and \(F_h(N;x)=N^{-1}\sum_{n=0}^{N-1}e(h4^n x)\). If
\[
\limsup_{N\to\infty}\max_{1\le h\le3}|F_h(N;x)|<\sqrt5-2,
\]
then the lower frequency of base-4 digit \(0\) is positive. The strict threshold is sharp for arbitrary real orbits. There is an irrational \(x\) whose greedy base-4 digits all belong to \(\{1,2,3\}\) and for which all three magnitudes converge to \(\sqrt5-2\). For all four digits simultaneously, the degree-4 minorant below gives a positive lower frequency for each when the same limsup is at most \(5/48\) (a rounded rational below the exact quartic threshold \(C_0/(K_{1,2}+9/16)\approx 0.104573\); see [w1-e-discovery-transfer-neon.md](w1-e-discovery-transfer-neon.md) Theorem 2 for the stronger multi-step coboundary all-4-digit lower bound \(2472/15445 > 4/25\), with upper bound \(\le 413/2500\)). Its mean is optimal among all degree-at-most-4 trigonometric minorants of a quarter interval.

For \(x=\ln 2\), these tests admit exact Taylor-residue averages with an explicit finite error. The Taylor and Legendre columns give a signed cross numerator and a sharp order at which the Legendre center overtakes the Taylor center. The location of the numerator modulo its denominator remains **Open** (OB-12). The finite replay is a **Finite certificate**. Cross-model review is not independent human peer review.

## 1. The anchored Taylor and Legendre centers

Let \(x=\ln 2\), \(D_k=\operatorname{lcm}(1,\ldots,k)\), \(D_0=1\), and put
\[
R_k=\sum_{j=1}^k\frac{2^{k-j}}j,\qquad A_k=D_kR_k,\qquad
t_k=2^kx-R_k=\sum_{\ell\ge1}\frac{2^{-\ell}}{k+\ell}.
\]
The geometric weights have mean \(\ell=2\). Strict convexity and the upper bound on the summands give \(1/(k+2)<t_k<1/(k+1)\). Also \(R_{k+1}=2R_k+1/(k+1)\), with \(R_0=0\). The Taylor center establishes the phase reference and contributes the signed error \(2^{-k}t_k\).

Write \(z_m=V_m/U_m\), where \(U_0=1,U_1=3,V_0=0,V_1=2\), and \((m+1)W_{m+1}=3(2m+1)W_m-mW_{m-1}\) for both columns. The formulas from Phase 47 are
\[
U_m=\sum_{j=0}^m\binom mj^2 2^j,\qquad
V_m=2\sum_{j=1}^m\frac{U_{j-1}U_{m-j}}j.
\]
For the ordinary Legendre polynomial \(P_m\), the integral needs the sign shown here.
\[
U_m x-V_m
=(-1)^m\int_0^1\frac{P_m(2t-1)}{1+t}\,dt
=\int_0^1\frac{t^m(1-t)^m}{(1+t)^{m+1}}\,dt .
\]
Divide the shifted polynomial by \(1+t\). Its value at \(t=-1\) is \((-1)^mP_m(3)\). The second equality follows from Rodrigues' formula on \(t^m(t-1)^m\) and \(m\) integrations by parts. Since \(t(1-t)/(1+t)<1/5\) on \([0,1]\), \(0<E_m:=x-z_m<1/(5^m U_m)\). The column determinant follows by induction from the recurrence:
\[
V_mU_{m-1}-V_{m-1}U_m=\frac2m,\qquad
d_{m+1}:=z_{m+1}-z_m=\frac{2}{(m+1)U_mU_{m+1}} .
\]
The recurrence gives \(U_m/U_{m-1}\ge3\) for \(m\ge1\), so \(0<d_{m+2}/d_{m+1}<1/9\). Summing the increments yields \(d_{m+1}<E_m<(9/8)d_{m+1}\).

### Signed comparison and remainder

For \(0\le m\le k\), \(D_kV_m\) is integral. Define
\[
L_{k,m}=D_kU_m,\qquad
H_{k,m}=2^kD_kV_m-A_kU_m,\qquad
\frac{H_{k,m}}{L_{k,m}}=2^kz_m-R_k=t_k-2^kE_m .
\]
Thus \(H_{k,m}/L_{k,m}\) lies strictly between \(1/(k+2)-(9/8)2^kd_{m+1}\) and \(1/(k+1)-2^kd_{m+1}\). Increasing the Legendre order by one adds \(2^kd_{m+1}\) to the difference. For \(k=2n,m=n,n\ge2\), \(4^n E_n<(4/15)^n<1/(2n+2)\), so the Legendre center gives a positive correction of size less than \(t_{2n}\), and the remaining error is exponentially small.

Use the least nonnegative remainder \(B_n=(A_{2n}U_n+H_{2n,n})\bmod L_{2n,n}\). If \(L_{2n,n}/32\le B_n<L_{2n,n}/4\) and \(n\ge2\), the Legendre phase is in \([1/32,1/4)\). Its positive remaining error is smaller than \(1/12\), so the true phase is below \(1/3\). This forces a zero at a finite later place, since a tail of nonzero digits has value at least \(1/3\). Conversely, at the last zero of each run the true phase is in \([1/16,1/4)\). Infinitely many zeros of an irrational give unbounded such indices. Since \(4^nE_n\to0\), all sufficiently late last-zero indices pass the numerator test. The same argument applies to \(\{R_{2n}\}\), using \(t_{2n}<1/(2n+1)\to0\), with explicit gates \(n\ge 6\) for the forward implication (\(t_{2n}<1/12\)) and \(n\ge 16\) for the converse (\(t_{2n}\le 1/32\)). [Phase 47, §§2–3](../phase47/w1-b-log2-base4-sol.md)

Under eventual zero avoidance the true phase \(y_n=\{4^nx\}\) is at least \(1/3\) for all large \(n\). Then \(\{R_{2n}\}=y_n-t_{2n}\) and \(B_n/L_{2n,n}=y_n-4^nE_n\), both consistent with the signed comparison. One can also tag the cross numerator at a prime. If \(k/2<p\le k\) is prime, \(m<p\), and \(p\nmid U_m\), then \(pH_{k,m}/L_{k,m}\equiv-2^{k-p}\pmod p\) in the rational ring localized at \(p\). The Legendre contribution is zero and only the \(j=p\) Taylor summand contributes. The tag survives each fixed rational translation at primes above its denominator. It proves divisibility in the reduced denominator and gives no real ordering for the remainder.

**First unresolved location inequality (reformulation of OB-12 for digit 0).** For every integer \(N\), show there is \(n\ge N\) such that
\[
\frac{D_{2n}}{32}\ \le\ A_{2n}\bmod D_{2n}\ <\ \frac{D_{2n}}4 .
\]
By the argument above, this unbounded-visits statement is equivalent in both directions to digit \(0\) occurring infinitely often in base-4 \(\ln 2\) (consistent with the `BA-219` bypass condition). Equivalently, as an unbounded-visits statement about \(\ln 2\) (not term-by-term, since the two phases differ by \(t_{2n}-4^nE_n\approx 1/(2n)\)), one may replace the remainder and grid by \(B_n\) and \(L_{2n,n}\). A bound on the signed cross difference alone gives no bound on either remainder.

### Sharp matching depth

Let \(\lambda=3+2\sqrt2\) and \(s_k=(k\log 2+\log k+\log(2\pi/\lambda))/(2\log\lambda)\) for \(k\ge1\). For every \(\epsilon>0\), the first order \(m_*(k)\) with \(2^kz_m>R_k\) satisfies
\[
\lceil s_k-\epsilon\rceil\ \le\ m_*(k)\ \le\ \lceil s_k+\epsilon\rceil
\qquad\text{for all sufficiently large }k.
\]
By expanding \(|1+\sqrt2 e^{i\theta}|^{2m}\), the binomial formula gives
\(U_m=(2\pi)^{-1}\int_{-\pi}^{\pi}(3+2\sqrt2\cos\theta)^m\,d\theta\).
After \(\theta=u/\sqrt m\), divide the integrand by \(\lambda^m\). The pointwise limit is \(\exp(-\sqrt2 u^2/\lambda)\). The inequality \(1-\cos\theta\ge 2\theta^2/\pi^2\) on \([-\pi,\pi]\) and \(1-v\le e^{-v}\) give an integrable Gaussian majorant. Consequently
\[
U_m\sim \lambda^m\sqrt{\frac{\lambda}{4\pi\sqrt2\,m}},\quad
d_{m+1}\sim8\pi\sqrt2\,\lambda^{-2m-2},\quad
E_m\sim\frac{2\pi}{\lambda}\lambda^{-2m}.
\]
For the last step, sum the increments by dominated convergence using the ratio bound and \(\lambda^2-1=4\sqrt2\lambda\). Since \(kt_k\to1\), for \(m=s_k+O(1)\) the ratio \(2^kE_m/t_k\) is \((1+o(1))\lambda^{2(s_k-m)}\). Apply this at the integer orders around \(s_k\pm\epsilon\) and use strict monotonicity of \(z_m\). If \(m-\lceil s_k\rceil\to+\infty\), the same asymptotics give \(2^kE_m/t_k\to0\). These results use only \(\ln 2\)'s two approximation columns. (The replay script checks the algebra \(\lambda^2-1=4\sqrt2\lambda\) rather than \(m_*(k)\) directly; independent exact rational checks in [r-a1-log2-numerator-review-sonnet.md](r-a1-log2-numerator-review-sonnet.md) confirm \(m_*(k)=\lceil s_k\rceil\) for every \(4\le k\le 360\), with \(k=3\) the sole small-\(k\) deviation.)

### BA-221 and BA-219 controls

In BA-221 put \(q=2^{-n_0}\rho\) and \(R_k^q=R_k+2^kq\). The Taylor tail is unchanged for \(x+q\). With the Legendre column fixed, the positive integral equality fails by the exact defect \(qU_m\). The signed cross difference changes by \(-2^kq\) and hence eventually lies outside the original \(O(1/k)\) scale for every fixed \(q\ne0\). Nonzero dyadic translations also have this defect, even though their late fractional phases agree. If \(V_m^q=V_m+qU_m\), the recurrence, determinant, signed errors, paired increments and crossover are unchanged. The shifted column passes the denominator-lattice condition at all sufficiently large orders. The anchored quotient integral now fails to give \(V_m^q\), and \(V_0^q=q\). Thus the signed comparison and matching depth with both columns moved apply throughout the admitted coset, whereas the location test uses the translated remainder. BA-221 supplies no avoiding member of this coset. [Phase 48, §§3–4](../phase48/w1-d-log2-location-sonnet.md)

For the BA-219 witness, the \(\{1,2\}\)-tail gives phases in \([1/3,2/3]\). Each matching positive error less than \(1/12\) yields a head phase greater than \(1/4\). Free rational enclosures can have the signed ordering above, and Phase 48 supplies finite windows with both Taylor tail bounds and the exact lattice recurrence. The *anchored* Legendre guard along unbounded orders forces the limit to equal \(\ln 2\). One may delete the countable coset \(\ln 2+\mathbb Q\) from the positive-measure BA-219 construction, so a witness can be chosen to fail the anchored guard at every sufficiently large order. The finite script uses periodic \(\{1,2\}\)-digit proxies for the window test. [BA-219 and BA-221](../../docs/atlas/barriers.toml)

## 2. The quarter-interval minorant

Set \(I_d=[d/4,(d+1)/4)\), \(c_d=(d+1/2)/4\), \(u=\cos(2\pi(t-c_d))\) and \(a=1/\sqrt2\). For the supplied \(P_d(t)=(u-a)(1+u)^3/[8(1-a)]\), its numerator is nonpositive for \(-1\le u\le a\). Its factors are nonnegative and increasing on \([a,1]\), so its maximum there is \(8(1-a)\). Both boundary values are zero. Hence \(P_d\le\mathbf1_{I_d}\), including at the half-open endpoints. In cosine orders \(0,\ldots,4\), the numerator coefficients are
\[
\frac{15}{8}-\frac{5a}{2},\quad
\frac{13-15a}{4},\quad \frac{4-3a}{2},\quad \frac{3-a}{4},\quad \frac18 .
\]
They are positive. The normalized mean is \(\mu=5(2-\sqrt2)/64\), and the other coefficients sum to \(1-\mu\) by evaluating at the center. For any \(x\), the shift identity \(F_4(N;x)-F_1(N;x)=(e(4^Nx)-e(x))/N\) gives the error bound \(2/N\). Thus \(\limsup\max_{h=1,2,3}|F_h|\le1/25\) implies lower frequency at least \(\mu-(1-\mu)/25>0\) for each digit.

### Optimal mean and a stronger simultaneous bound

Put \(b=-a/2\), \(Q(u)=(u+1)(u-a)(u-b)^2\), and \(M=Q(1)=(5-a)/4\). Again \(Q/M\le\mathbf1_{I_d}\) by sign outside and monotonicity on \([a,1]\). The cosine coefficients of \(Q\) are
\[
C_0=(3-2a)/16,\quad C_1=(3-a)/8,\quad C_2=5/16,\quad C_3=1/4,\quad C_4=1/8 .
\]
To optimize the mean, symmetrize any candidate about \(c_d\), which preserves constraints and mean and gives a polynomial in \(u\). The boundary values are at most zero by continuity. There is a positive Haar quadrature in the \(u\) coordinate, exact to degree four, on \(-1,b,a,1\). With Haar monomial moments \(1,0,1/2,0,3/8\), the means of the cubic Lagrange basis polynomials give the weights. Their numerators are \(-(1+a)/4,\ a/2,\ b/2,\ (1-a)/4\), with denominators respectively negative, positive, negative and positive. The nodal polynomial \((u^2-1)(u-a)(u-b)\) has mean \(-1/8-ab/2=0\), extending cubic exactness to degree four. All candidates are at most zero at the first three nodes and at most one at \(1\). The maximum mean is the final weight \(C_0/M=(3-2a)/(4(5-a))\), attained by \(Q/M\).

Lifting the quadrature back to the circle gives six distinct points with positive weights. Any maximizer meets the same values as \(Q/M\) at all six points. At the center and at the three points above \(u=-1,b\), the maximizer also has derivative zero, because it reaches the locally constant upper bound. The difference has at least ten zeros counted with multiplicity. A nonzero degree-at-most-4 trigonometric polynomial has at most eight, by multiplying its Laurent polynomial by the fourth power of the circle variable. Thus the maximizer is unique.

The ratio \(C_0/(M-C_0)=(3-2a)/(17-2a)>1/10\) is optimal when all four Fourier moments are treated independently in the triangle test. Remove the center atom of the quadrature and renormalize. The resulting symmetric circle measure lies outside the open interval and has centered moments \(-C_0/(M-C_0)\) at each of the four frequencies. It bounds the threshold for any candidate by duality.

For actual orbits \(e(-4c_d)=-1\), so the signed expression for the mean of \(Q\), with error at most \(2C_4/N\), is
\[
C_0+\Re\big((C_1e(-c_d)-C_4)F_1+C_2e(-2c_d)F_2+C_3e(-3c_d)F_3\big).
\]
For \(d=0,3\) the first complex coefficient has modulus \(\sqrt{C_1^2+C_4^2-2aC_1C_4}\), and for \(d=1,2\) it has modulus \(\sqrt{C_1^2+C_4^2+2aC_1C_4}\). Call this modulus \(K_d\) and the limsup of the maximum \(r\). The lower digit frequency is at least \([C_0-(K_d+C_2+C_3)r]/M\). The common strict threshold furnished by \(Q\) is \(C_0/(\sqrt{C_1^2+C_4^2+2aC_1C_4}+9/16)>5/48\). For digit \(0\) alone it gives \(C_0/(\sqrt{C_1^2+C_4^2-2aC_1C_4}+9/16)>1/8\). These are bounds from the optimal-mean quarter-interval polynomial with the orbit relation.

## 3. Sharp orbit criterion for digit zero

Widen the interval to \([0,1/3)\) and use a finite lookahead to convert visits into zeros. Let \(\sigma=\sqrt5-2\), \(v=(\sigma+1)/4\), \(c=1/6\), and
\[
G(u)=(u+1)(u-1/2)(u+v)^2,\qquad u=\cos(2\pi(t-c)).
\]
This is nonpositive off the widened interval and vanishes at its endpoints. Its cosine coefficients, using \(v^2+v/2=1/4\), are
\[
g_0=1/8+v/2,\quad g_1=3/8+v/2+v^2/2,\quad
g_2=1/4+(v^2+v)/2,\quad g_3=g_0,\quad g_4=1/8 .
\]
Since \(e(-4c)=-e(-c)\), define the signed statistic
\[
J_N=g_0+\Re\big((g_1-g_4)e(-c)F_1+g_2e(-2c)F_2+g_3e(-3c)F_3\big).
\]
The empirical mean of \(G\) differs from \(J_N\) by at most \(2g_4/N\). The three coefficient magnitudes are positive and \(g_0=\sigma(g_1-g_4+g_2+g_3)\), by \(\sigma^2+4\sigma=1\). Thus \(\eta:=\liminf J_N>0\) if \(r<\sigma\). The signed condition is sufficient on its own.

Put \(M_0=(1+v)^2\) and \(L_0=2\pi\sum_{j=1}^4 jg_j\), which bound \(G\) and its absolute derivative in \(t\). For each integer \(L\ge1\), a phase below \(b_L=(1-4^{-L})/3\) forces a zero among the next \(L\) digits. In \([b_L,1/3]\), the derivative bound gives \(G\le L_0\,4^{-L}/3\). Therefore \(G\le M_0\mathbf1_{[0,b_L)}+L_0\,4^{-L}/3\). Each zero can account for at most \(L\) tested starts, and at most \(L-1\) positions extend past \(N\). It follows that
\[
f_0^-(x)\ \ge\ \frac{\eta-L_0\,4^{-L}/3}{M_0 L}\quad(L\ge1).
\]
Take \(L\) sufficiently large if \(\eta>0\). Reflection gives the same scalar threshold for digit \(3\) for irrational \(x\).

### Avoiding orbit at equality

Let \(\mathcal L\) be the functional on polynomials in \(u\) with moments \(1,-\sigma,(1-\sigma)/2,-\sigma,3(1-\sigma)/8\) through degree four. Its nonconstant Chebyshev moments are \(-\sigma,-\sigma,-\sigma,+\sigma\). It is a positive quadrature on the three nodes \(-1,-v,1/2\). To verify this let \(g=(u+1)(u-1/2)\) and \(b=-v\). Then
\[
\mathcal L(g)=-\sigma,\qquad \mathcal L(ug)=(1-3\sigma)/4,\qquad
\mathcal L(u^2g)=(1-5\sigma)/8 .
\]
Since \(b=(3\sigma-1)/(4\sigma)\), the quadratic equation for \(\sigma\) gives \(\mathcal L(g(u-b))=\mathcal L(ug(u-b))=0\). The quadratic Lagrange weights therefore integrate through degree four. In node order their numerators are \(1/2+b(\sigma+1/2),\ -\sigma,\ (1-3\sigma)/2-b(1-\sigma)\). The denominators have signs \(+,-,+\), so all weights are positive and sum to one.

Lift the weights to the circle symmetrically about \(1/6\). The first goes to the fixed point \(2/3\). The second is split between the period-two points \(7/15,13/15\), and the last is split between the fixed points \(0,1/3\). For the second node, \(-v=\cos(3\pi/5)\) by the real parts of fifth roots of unity. Thus the lifted measure has moments \(-\sigma e(h/6)\) for \(h=1,2,3\). Long blocks of digit \(3\) approximate the atom at zero on the circle.

Construct a word in stages. At stage \(j\), concatenate blocks of \(2\), of repetitions of \(13\), of \(3\), and of \(1\). Each length is rounded down from \(j\) times the mass of its periodic orbit, rounding the \(13\) block to an even length. The masses for \(3,1\) are the masses at \(0,1/3\), respectively. A prefix ending inside stage \(j\) differs from the end of that stage by \(O(j)\) symbols out of \(\Theta(j^2)\). For any fixed \(s\), all but \(O(sj)\) starts in the first \(j\) stages have their next \(s\) digits inside a block. Each of these phases has circle distance at most \(4^{-s}\) from its block's periodic phase. The even length of the \(13\) block divides the mass equally between its two points up to the boundary error. First letting \(j\to\infty\), then \(s\to\infty\), gives convergence of all continuous orbit averages to the lifted measure. The positive masses give unbounded runs of distinct digits, so the word is irrational. Every digit avoids zero at equality \(r=\sigma\).

For BA-219 every late phase belongs to \([1/3,2/3]\), so \(\limsup\Re F_1\le-1/2\) and \(G\le 0\) on every late phase, directly giving \(J_N\le 2g_4/N\) (hence \(\limsup J_N\le 0\)). For BA-221 the non-dyadic offset is eventually periodic and may change the signed or unsigned moments. The Fourier implications apply to the translated orbit with its own statistics.

## 4. Exact rational-phase transfer and short-head remainder

Let \(F_h^{\rm rat}(N)=N^{-1}\sum_{n<N}e(hR_{2n})\). For every integer \(h\) and \(N\ge1\), the chord bound gives
\[
|F_h(N;\ln2)-F_h^{\rm rat}(N)|
\le\frac{2\pi |h|}{N}\sum_{n<N}t_{2n}
\le\frac{2\pi |h|}{N}\big(H_{2N}-H_N/2\big)
\le\frac{2\pi |h|}{N}\big(1+\tfrac12\log(2N-1)\big),
\]
where \(H_J=\sum_{j=1}^J1/j\). The final bound is the integral comparison for \(s\mapsto1/(2s+1)\). The leading correction also has a signed form. With \(w_n=e(hR_{2n})\),
\[
\left|F_h(N;\ln2)-F_h^{\rm rat}(N)
-\frac{\pi ih}{N}\sum_{n<N}\frac{w_n}{n+1}\right|
\le\frac{2\pi |h|+4\pi^2 h^2}{N}.
\]
Indeed \(0<t_{2n}-1/(2n+2)<1/[(2n+1)(2n+2)]\le1/[2(n+1)^2]\), and \(t_{2n}^2\le1/(n+1)^2\). Use \(|e(z)-1-2\pi iz|\le2\pi^2z^2\) for real \(z\) and \(\sum_{j\ge1}1/j^2\le2\). Both estimates hold after BA-221 translation of the real and the heads, with at most \(O(n_0/N)\) extra error if the translated heads start at \(k=n_0\). The chord estimate also applies to BA-219 finite-window heads with their own tails, and gives closeness to the avoiding phases there.

For the binary short ray heads of Phase 43, let \(s(j)=j/3^{\nu_3(j)}\) and \(X_S=\sum_{j:\,s(j)\le S}2^{-j}/j\). At \(k=2n\) the rational split is
\[
R_k=A_{n,S}^{\rm short}+B_{n,S}^{\rm rem},\qquad
B_{n,S}^{\rm rem}=\sum_{\substack{j\le k\\s(j)>S}}2^{k-j}/j .
\]
The finite short head differs from \(2^k X_S\) by a positive tail at most \(t_k\). Thus a short-head exponential-sum estimate plus the harmonic error controls the average of \(e(h A_{n,S}^{\rm short})\). The correction to the actual rational sum is exactly
\[
\frac1N\sum_{n<N} e(h A_{n,S}^{\rm short})\big(e(hB_{n,S}^{\rm rem})-1\big).
\]
For every prime \(\max(3,S,k/2)<p\le k\), the remainder has \(p\)-valuation \(-1\) and \(pB_{n,S}^{\rm rem}\equiv2^{k-p}\pmod p\). It contains the \(p\)-atom, the only denominator divisible by \(p\). If \(p\nmid h\) this pole survives multiplication by \(h\). A fixed BA-221 shift can be added to the remainder without changing the tags at primes above its denominator. On a BA-219 lattice window the recurrence only specifies the heads up to an initial rational offset, which can have prime factors from the starting grid. The exact tag for every listed prime uses the explicit anchored summands. The estimate still needed involves the real phase or its correlation with the short head. When \(S\ge k\) the omitted sum is zero, at a scale beyond the known uniform growing-head bounds for all \(n<N\). [Phase 43, Theorems B1.2 and B1.4](../phase43/w1-rays-remainders-gemini.md)

For direct differencing, set \(\Delta_n=2/(2n+1)+1/(2n+2)\), so \(R_{2n+2}=4R_{2n}+\Delta_n\). A lag \(j\ge1\) gives
\[
e\big(h(R_{2n+2j}-R_{2n})\big)
=e\big((4^j-1)hR_{2n}\big)
  e\left(h\sum_{\ell=0}^{j-1}4^{j-1-\ell}\Delta_{n+\ell}\right).
\]
The second factor differs from \(1\) in average absolute value by at most \(2\pi |h|(4^j-1)N^{-1}\sum_{n<N}1/(2n+1)\), since \(\Delta_{n+\ell}\le3/(2n+1)\). For fixed \(j,h\) the error vanishes, but the first factor returns the same problem at higher frequencies. The identity survives BA-221 translation and holds on a BA-219 recurrence window whenever the lag stays inside the window. [Phase 45, Theorem 4.4](../phase45/w1-abc-alternative-sonnet.md)

**First unresolved Fourier bound.** For digit \(0\), it would suffice to show \(\liminf J_N>0\) in §3 with \(F_h^{\rm rat}(N)\) in place of \(F_h(N;\ln2)\). The stronger condition \(\limsup_N\max_{1\le h\le3}|F_h^{\rm rat}(N)|<\sqrt5-2\) is also open. The mixed short-head correction and the direct differencing identity yield no estimate of the needed size.

## Replay

Run **python -B scripts/phase50_a1_log2_numerator_sol.py** and **python -B -O scripts/phase50_a1_log2_numerator_sol.py**. The replay uses integers and rational numbers, encoding quadratic fields as pairs of rationals. It checks the polynomial expansions and quadrature moments, the Legendre recurrence, signed integral coefficients, determinant, matched numerators, gauge defects, prime tags, Taylor tails and ray splits. The arithmetic research catalogue reported a missing data root and supplied no certificate for \(\ln 2\). [Exact replay script](../../scripts/phase50_a1_log2_numerator_sol.py)

Both runs exited 0 with empty stderr and byte-identical 249-byte stdout on Windows. The SHA-256 of stdout was **ebe782d6854e6de6faa4f928320f909c7dfeb068a1e860fe7487060f053bba1b**. The replay covered 79 aligned pairs, 17 guarded Taylor hits, 684 cross-numerator prime tags, 208 model lattice steps, 81 tail checks, 316 head splits, 2,082 omitted-prime tags and 324 lag checks. An AST scan found zero float or complex literals, float calls or assert statements. In the cross-provider AI review [r-a1-log2-numerator-review-sonnet.md](r-a1-log2-numerator-review-sonnet.md) (Anthropic/Claude reviewing OpenAI; **not independent human peer review**), an additional dynamic float-guarded execution confirmed 3,449,564 arithmetic results with zero floats or complexes, and all minor polish items (`M1`, `M2`, `M3`, `M5`, `M6`, `N1`) were incorporated above.
