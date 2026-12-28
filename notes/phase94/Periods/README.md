# Elliptic leading coefficients and the digits of their logarithms

**Phase 94 E** · Base `954b0438fb6298dbc4b98f697540549ffdd8061d` · [Source audit and access log](Sources.md) · [Exact controls](verify.py) · [Output](expected.txt)

For an elliptic curve over the rationals, the real period times the regulator is a polynomial in ordinary path integrals on **one smooth affine curve**. Dividing by the real period puts the regulator in the **field** of Family 382. This is a classical period calculation. It uses neither the strong BSD assertion nor the approximation theorems. Kontsevich and Zagier already gave the extended determinant argument for the BSD product. We spell out the paths, finite terms and normalization below.

For any two real numbers differing by the logarithm of a fixed positive rational other than one, their first *N* fractional digits disagree in at least order $(\log N)^{3/2}/\log\log N$ places, uniformly over all integer bases. This applies to the two BSD logarithms under the leading coefficient identity. The example 11a1 needs only older results.

| Part | Evidence and nearest work | First limit |
| --- | --- | --- |
| E1 | **Conditional** on strong BSD for the quotient identity in general. Schneider supplies transcendence. The approximation and digit results use **External input** 382 through [GF-555](../../phase64/add2-curve-periods-astra.md). | Rank equality and finiteness alone do not evaluate the leading term. |
| E2 | **Paper proof** from classical heights and uniformization. Compare [Bruin, Scholl and Kontsevich–Zagier](Sources.md#classical-sources) and synthetic cohomology III. | No irrationality of the positive-rank product follows from membership. |
| E3 | **Paper proof** from [CC-90](../../phase88/Radices/SharedFibre.md) for the logarithm difference. **Conditional** BSD application in general. Compare [GF-654](../../phase91/Distance/README.md). | No positive density, individual normality or onset uniform in the rational is supplied. |
| E4 | **External input** comparison with [GF-56](../../phase26/external-grh-and-lambert-windows.md). | No new Lambert window. The same loss already occurs for a single varying residue class. |

All logarithms are natural. No result here has been checked by the local Lean kernel. The December manuscripts and formalizations are unrefereed inputs. Cross-model review is not independent human peer review.

## E1. The quotient

Fix a global minimal integral equation for $E/\mathbb Q$. Write $O$ for the origin, $\omega=dx/(2y+a_1x+a_3)$ for its Néron differential and $w=\Omega_E^+$ for the **least positive real period** of $\omega$. Write $c_\infty$ for the number of real components. Translation preserves the differential, so

~~~math
\Omega_E=\int_{E(\mathbb R)}|\omega|=c_\infty w,\qquad
c_\infty=1\ (\Delta<0),\quad c_\infty=2\ (\Delta>0).
~~~

Indeed the completed square is a real cubic with respectively one or three real roots, and the identity circle has parameter $\mathbb R/w\mathbb Z$. The convention for $\Omega_E^+$ varies in the literature. A second component contributes a whole second copy. There is no further infinite Tamagawa factor.

Use $h_x(P)=\log\max(|a|,d)$ for reduced $x(P)=a/d$, $d>0$, and $h_x(O)=0$. Define

~~~math
H(P)=\lim_{n\to\infty}4^{-n}h_x(2^nP),\qquad
B(P,Q)=\frac{H(P+Q)-H(P)-H(Q)}{2}.
~~~

Here $H$ is the height of $2[O]$, Bruin's canonical height. In Silverman's convention $\hat h=H/2$, so $B(P,P)=2\hat h(P)$. Using half-polarization on that $\hat h$ instead gives $B/2$ and divides the determinant by $2^r$. Let $r$ be the Mordell–Weil rank and $\mathrm{Reg}_E$ the determinant of $B$ on a **basis** modulo torsion. It is positive by the Néron–Tate theorem, unchanged by unimodular basis change, and one for the empty basis.

**Conditional.** Take [strong BSD, Theorem 1.1](Sources.md#december-25), for the uncompleted $L$-function with every finite Euler factor, including bad primes. It asserts finiteness of the everywhere locally trivial Tate–Shafarevich group, order of vanishing $r$ at 1 and

~~~math
L^*=\frac{L^{(r)}(E,1)}{r!}=q_E\Omega_E\mathrm{Reg}_E,\qquad
q_E=\frac{|\mathrm{Sha}(E/\mathbb Q)|\prod_{p<\infty}c_p}
{|E(\mathbb Q)_{\rm tors}|^2}.
~~~

Here $c_p=[E(\mathbb Q_p):E_0(\mathbb Q_p)]$ for nonsingular reduction on a minimal model. These are positive integers, one at good primes. The dual torsion order equals the original by the principal polarization. Thus $q_E$ is positive rational and

~~~math
X_E=L^*/\mathrm{Reg}_E=q_E c_\infty w.
~~~

The quotient conclusion uses only a nonzero rational proportionality. For analytic rank zero that proportionality for $L(E,1)$ is classical. Indeed the modular parametrization pulls $\omega$ back to a nonzero rational multiple of $2\pi i f(z)\,dz$ for the normalized newform. Mellin integration along the imaginary axis gives $L(E,1)$ up to orientation. By Manin–Drinfeld the cusp difference has torsion image. Multiplying this real integral by a suitable integer therefore gives a real period. Nonvanishing makes the multiplier of $w$ nonzero. This does not compute the finite factors. In analytic rank zero the algebraic rank is also zero by classical results. In analytic rank one there is also prior work. For instance, in the setting of [Jetchev–Skinner–Wan §1.2](Sources.md#classical-sources), Gross–Zagier already gives nonzero rationality of $L'(E,1)/(\Omega_E\mathrm{Reg}_E)$. We do not need this as an input here. The December 19 rank statement alone gives no such formula in general.

### The field and the real path

Let $F$ be the [field in the actual definition](Sources.md#december-11-editions), and let $A_1$ denote here the $\overline{\mathbb Q}$-algebra generated by **length-one** integrals allowed there. Uniformize with $\omega=dz$ on $\mathbb C/\Lambda$, using a lattice basis $w,\tau$ with $\Im\tau>0$. Here $\tau$ denotes the second period itself. The primitive real period extends to such a basis. Put

~~~math
X=x+(a_1^2+4a_2)/12=\wp(z),\qquad
Y=2y+a_1x+a_3=\wp'(z),\qquad
Y^2=f(X)=4X^3-g_2X-g_3.
~~~

Both invariants are rational and the cubic is separable. On $U=E-\{O\}$ the differential module is locally free of rank one. Even at $Y=0$, $\omega$ is regular. For polynomials $a,b$ with $af+bf'=1$, the identity $2Y\,dY=f'\,dX$ gives $\omega=aY\,dX+2b\,dY$. Thus $\omega$ and $X\omega$ each define a single letter consisting of finitely many terms. Further deletions below are affine localizations.

The straight segment $\tau/2+[0,w]$ projects to a loop $\Gamma$ in $U$ since its second lattice coordinate is $1/2$. Its endpoints are the same algebraic two-torsion point. Thus $\int_\Gamma\omega=w\in A_1$. For all paths below use an affine reparametrization of each segment to $[0,1]$, extended constantly outside. Evaluating regular functions on the path gives algebra maps with one common smooth piece on the closed interval and algebraic endpoint evaluations. Changing derivatives at endpoints does not change the integrals. No algebraicity of the parameter values themselves is required.

By [Schneider, Satz I](Sources.md#classical-sources), at a nonpole $v$ with algebraic $\wp(v)$, $v$ is transcendental when the invariants are algebraic. Apply this at $w/2$, a nonzero two-torsion parameter with $Y=0$. For an arbitrary nonzero period halve repeatedly until the first nonperiod. This also proves the general nonzero-period assertion. In particular $\Omega_E$ is transcendental, and so is $X_E$ under the stated identity. This step does not use the approximation claims.

### What the approximation input buys

**Conditional on Family 382.** Apply the following to $x=\Omega_E$ and, with the proportionality above, to $x=X_E$. For each fixed integer $b\ge2$ use fractional digits $d_k(x)=\lfloor b^kx\rfloor-b\lfloor b^{k-1}x\rfloor$, $k\ge1$. Let $D_N(x;b)$ be the supremum of absolute frequency error on all half-open subintervals of $[0,1)$ for $\{b^i x\}$, $0\le i<N$. The conclusions are

* The ordinary irrationality exponent is two by `irrationality_exponent`. For every fixed finite set $S$ of primes and every $\delta>0$, eventually $|x-p/q|>q^{-1-\delta}$ for all positive $S$-supported denominators and all integer numerators.
* If blocks of length $L$ agree after $0\le i<j$, then $L=o(j)$ uniformly in $i$ as $j\to\infty$, overlaps included. Thus the longest repetition within the first $N$ places is $o(N)$, and the number $p_x(k)$ of distinct length-$k$ factors satisfies $p_x(k)/k\to\infty$.
* The following are lower bounds on the gap from maximal discrepancy.

~~~math
\frac{N(1-D_N(x;b))}{(\log N)^2}\longrightarrow+\infty,\qquad
T(1-D_T(b^T x;b))-\frac{\log T}{2\log b}\longrightarrow+\infty.
~~~

For clarity, the two subspace applications in [GF-555, §§2, 4](../../phase64/add2-curve-periods-astra.md) work as follows. Use identity matrices at finite places. For smooth denominators the rows $U,xU-V$ at $(q,p)$ give total product at most $|qx-p|$. Infinitely many violations give height comparable to $q$ and a recurring rational line by `integer_subspace` with exponent $\delta/2$. Its slope would be $x$. For repeated blocks put $P=\lfloor b^jx\rfloor-\lfloor b^ix\rfloor$. Then $|(b^j-b^i)x-P|<b^{-L}$. Use primes dividing $b$ and rows $U,V,x(U-V)-W$ at $(b^j,b^i,P)$. The finite factors cancel at least $b^{i+j}$. If $L\ge\delta j$ infinitely often, the same theorem gives a recurring rational relation. For unbounded lag pass to $j-i\to\infty$ and divide by $b^j$, giving a relation on $(1,0,x)$, impossible since the only remaining coordinate $b^i$ is nonzero. For fixed lag $h$ use the two rows $U,(b^h-1)xU-V$ at $(b^i,P)$ instead. Their limiting slope is irrational. Fixed starts cannot agree forever. At the first repeated length-$k$ word with later offset $j$, the first $j$ words are distinct and $k=o(j)$. This gives the complexity claim.

For the first gap use [Phase 60's smooth-denominator implication](../../../NormalityChecker/Phase60AllRadixDiscrepancy.lean). For the second, with $q=(b-1)b^p$ and $S$ the primes dividing $b(b-1)$, $b^p\|qx\|>b^pq^{-\delta}\to\infty$ for $0<\delta<1$ and nearest-integer distance $\|\cdot\|$. Apply [Phase 63's doubling-window equivalence](../../../NormalityChecker/Phase63DoublingWindowDiscrepancy.lean). These are fixed-base consequences. They allow $D_N$ tending to one.

Ordinary base-$b$ normality of $X_E$ and $\Omega_E$ is equivalent under the identity. Indeed multiplication by any positive integer $m$ preserves equidistribution. Conversely any subsequential empirical limit for $x$ is invariant under multiplication by $b$ and pushes forward to Lebesgue measure if $mx$ is normal. It is absolutely continuous because multiplication by $m$ maps null sets to null sets. Its nonzero Fourier coefficients vanish by invariance and Riemann–Lebesgue. Apply both directions to numerator and denominator. This gives neither a normality decision nor a transfer of instantaneous or persistent quantitative base ranges at unchanged tolerance.

## E2. Heights and determinants

**Paper proof.** For every $P\in E(\mathbb Q)$, $H(P)\in F$. More precisely, $w B(P,Q)\in A_1$ for every rational pair and $\Omega_E\mathrm{Reg}_E\in A_1$ in every rank. The stronger polynomial assertion will follow from a separate determinant calculation. None of this supposes finiteness of Sha.

### Height differences from a real half-period

Use [Bruin, §§2–3 and start of §4](Sources.md#classical-sources). Away from $O$ we have $H(P)=2\sum_v\lambda_v(P)$ over $\mathbb Q$. At a finite prime the local height is a rational multiple of $\log p$, zero at good primes with integral coordinates. One can avoid all singular-reduction cases. Take $m=2\prod_p c_p$, so $Q=mP$ lies in the real identity component and every $E_0(\mathbb Q_p)$, as does $2Q$. On the nonsingular subgroup the local formula is $\tfrac12\log\max(1,|x|_p)$ up to a place-dependent constant. This follows also from the intersection multiplicity with $O$ on the minimal model, which is $-v_p(x)/2$ at a point reducing to $O$ and zero otherwise. We use only differences. Thus if $d_R$ denotes the positive square root of the reduced denominator of $x(R)$, then

~~~math
\sum_{p<\infty}(\lambda_p(2Q)-\lambda_p(Q))
=\log(d_{2Q}/d_Q).
~~~

Indeed negative $x$-valuations have even order by the integral Weierstrass equation. Only finitely many primes divide the denominators. The constants cancel separately at each place. Torsion has height zero, so assume $P$ nontorsion. The useful difference is

~~~math
3m^2 H(P)=H(2Q)-H(Q)
=2\bigl(\lambda_\infty(2Q)-\lambda_\infty(Q)+\log(d_{2Q}/d_Q)\bigr).
~~~

Subtracting four times the first height gives zero and fails to eliminate a general additive constant.

Write $\eta=\zeta(z+w)-\zeta(z)$ for the real quasi-period. The lattice is stable under conjugation because the equation and differential are real. The normalized Weierstrass functions respect conjugation by their defining series or product. In particular $\eta$ is real. The archimedean formula uses $-\log|\sigma(z)|+\tfrac12 Q_\Lambda(z)$ plus a constant, with $Q_\Lambda$ real quadratic and $Q_\Lambda(w)=\Re(w\eta)$. Consequently on $0<t<w$,

~~~math
\lambda_\infty''(t)=\wp(t)+\eta/w,\qquad
\lambda_\infty'(w/2)=0,\qquad
\eta=-\int_\Gamma X\omega .
~~~

Here $\sigma'/\sigma=\zeta$, $\zeta'=-\wp$, evenness and periodicity give the middle equality, and the translated segment avoids all poles in the last integral. There is no choice of complex logarithm. The nonholomorphic quadratic term cannot simply be discarded.

For $R=Q,2Q$ take the unique lift $u_R\in(0,w)$. Use the oriented segment $\gamma_R$ from $w/2$ to $u_R$, also when $u_R<w/2$. Both endpoints project to algebraic points. Choosing the lift of $2Q$ anew avoids crossing a pole even if $2u_Q>w$. Two integrations give, in the outer-letter-first convention,

~~~math
\lambda_\infty(R)-\lambda_\infty(w/2)
=I_{\gamma_R}(\omega,X\omega)
+\frac{\eta}{w}I_{\gamma_R}(\omega,\omega).
~~~

Indeed $I_\gamma(\omega,\nu)$ integrates the running primitive of $\nu$ against $\omega$. The last word equals $(u_R-w/2)^2/2$. Subtract the two displayed values. The common half-period value disappears. Each $\log p$ is the integral of $dt/t$ on $[1,p]$ in the punctured line. This proves the claim for $H$, since **`IntermediateField.adjoin`** permits division by the nonzero $w$, and products and sums across paths and curves. Polarization gives $B$ and the finite Leibniz sum gives $\mathrm{Reg}_E\in F$. No closure of a set of single words was assumed.

### A determinant using only ordinary integrals

Here is a direct normalization of the extended-regulator argument of Kontsevich and Zagier. It also separates field operations from ring operations. For a basis $P_i$ modulo torsion choose positive multiples $Q_i=m_iP_i$ in the same local subgroups as above with lifts $0<u_i<w/8$. Such multiples exist since the multiples of a nontorsion point on the identity circle are dense (its rotation number is irrational). For $r>0$ put $T=Q_1$, $t=u_1$. Every point in the following second difference is away from $O$, including for $i=j$.

~~~math
B(Q_i,Q_j)=\sum_v\bigl(
\lambda_v(T+Q_i+Q_j)-\lambda_v(T+Q_i)
-\lambda_v(T+Q_j)+\lambda_v(T)\bigr).
~~~

This follows by expanding the quadratic form, using $H=2\sum_v\lambda_v$. The finite part $f_{ij}$ is the logarithm of $d_{T+Q_i+Q_j}d_T/(d_{T+Q_i}d_{T+Q_j})$.

For each $i$ use the algebraic differential

~~~math
\alpha_i=-\frac{Y-Y(Q_i)}{2(X-X(Q_i))}\,\omega .
~~~

At $Q_i$ the apparent pole is removable since $Y(Q_i)\ne0$ and $X-X(Q_i)$ is a local parameter. The only possible poles are $-Q_i$ and $O$. On any horizontal segment avoiding them, the derivative in the real direction of $\lambda_\infty(z+u_i)-\lambda_\infty(z)$ is the real part of the coefficient of $\alpha_i$ in $dz$, plus the real constant

~~~math
k_i=-\zeta(u_i)+(\eta/w)u_i .
~~~

Indeed the zeta addition formula gives $\zeta(z+u_i)-\zeta(z)-\zeta(u_i)=(Y-Y(Q_i))/(2(X-X(Q_i)))$. Equivalently subtract the two sides as elliptic functions of $z$, cancel the principal parts at $0,-u_i$ and evaluate the constant term at zero. In the quadratic part of the local height the difference of horizontal derivatives is the associated bilinear form on $(1,u_i)$, giving exactly $(\eta/w)u_i$ even off the real line.

Integrating around $\Gamma$ gives zero for the height difference by periodicity, so $k_i=-\ell_i/w$ with $\ell_i=\Re\int_\Gamma\alpha_i$. The real part is half the sum on the path and its conjugate since $\alpha_i$ is defined over the reals. For the segment $\gamma_j$ from $t$ to $t+u_j$, put $D_{ij}=f_{ij}+\int_{\gamma_j}\alpha_i$. All integrands here are real. None of these segments meets $-Q_i$ since $t+u_j<w/4$ and $w-u_i>7w/8$. The translated loops and their conjugates avoid both poles. Thus

~~~math
B(Q_i,Q_j)=D_{ij}-\ell_i u_j/w,\qquad
u_j=\int_{\gamma_j}\omega .
~~~

Let $M$ have first row $(w,u_1,\ldots,u_r)$ and subsequent rows $(\ell_i,D_{i1},\ldots,D_{ir})$. Subtract $\ell_i/w$ times the first row from row $i+1$. The resulting determinant identity is

~~~math
\Omega_E\mathrm{Reg}_E
=\frac{c_\infty}{(\prod_i m_i)^2}\det M.
~~~

In particular the right side has degree at most $r+1$ in ordinary path integrals. The square accounts for both arguments of the pairing. It is essential even in rank one. At rank zero take $M=(w)$. For $wB(P,Q)$ one can use just the single entry formula after moving both nontorsion points by suitable multiples, with $T$ the first multiple. Torsion pairs give zero.

**Common affine curve.** Delete $O$ and the finitely many $-Q_i$ for the determinant. The resulting smooth open curve is affine, since the complement in the projective curve is a nonempty finite set. All regular differentials on it are sums of $f\,dg$ by the affine Kähler module description. For the finite logarithms choose a positive integer $M_0$ larger than the moduli of the finite branch values of $X$, the finite deleted coordinates and the values of $X$ along all the chosen compact paths and conjugates. Set $a=\mathrm{i}M_0$ with $\mathrm{i}$ the imaginary unit. Delete also $X^{-1}(a)$. Lift $X=a+s$, $1\le s\le p$, by either continuous square root $Y^2=f(a+s)$. No branch point or deleted point lies over this segment. Its endpoints are algebraic and $dX/(X-a)$ integrates to $\log p$. Thus a single affine curve suffices even for the polynomial assertion. The simpler half-period proof can use the same construction with only its own paths and deletions. No common path is required.

**Open here.** E2 places the product in $A_1$ and therefore $L^*$ there under BSD. It gives no reason for the product to avoid $\mathbb Q$ at positive rank. For example, $1/w$ is positive and belongs to $F$, and $w(1/w)=1$ belongs even to $A_1$. Thus the field and ring memberships alone are consistent with a rational product. The example makes no claim about an actual regulator. Irrationality of the actual product would suffice to apply the irrational-real conclusions of E1 to $L^*$ under the same external assumptions. No such step is taken.

## E3. Disagreement for a rational logarithmic shift

**Paper proof.** Write $H_N(x,y;b)=\#\{1\le k\le N:d_k(x)\ne d_k(y)\}$, so GF-654's proportion is $H_N/N$. For every fixed $q\in\mathbb Q_{>0}\setminus\{1\}$ there are $c(q)>0,N_0(q)$ such that for every $N\ge N_0(q)$, every integer $b\ge2$ and every real $y$,

~~~math
H_N(y+\log q,y;b)\ \ge\ c(q)\frac{(\log N)^{3/2}}{\log\log N}.
~~~

For arbitrary reals $x,y$ put $z=x-y$. Consider two matching places $k,k+1$ with $1\le k<N$. Write

~~~math
b^{k-1}x=A+(j+s)/b^2,\qquad
b^{k-1}y=B+(j+t)/b^2,
~~~

where $A,B$ are integer floors, $0\le j<b^2$ is the common integer word and $0\le s,t<1$. Subtraction leaves integer part $A-B$ plus $(s-t)/b^2$. If $s\ge t$ the fractional part lies in $[0,b^{-2})$, giving digits $00$. Otherwise borrowing one puts it in $(1-b^{-2},1)$, giving two copies of $b-1$. The equality case uses terminating zeros. This is floor division even for negative arguments. No truncation toward zero, sign digit or unknown carry is left.

Every adjacent change of $z$ is therefore incident to a disagreement. Sum over $k=1,\ldots,N-1$. Each interior disagreement pays for at most two edges and each endpoint at most one, including the final edge $(N-1,N)$. For $N\ge2$ and mismatch indicators $e_k$,

~~~math
C_N(z;b)\le 2H_N(x,y;b)-e_1-e_N.
~~~

Here $C_N$ counts adjacent changes. Equality with $2H_N$ occurs for $x=b^{-2},y=0,N=3$. For $N=1$ there are no edges. The input [CC-90](../../../docs/registry/CC.toml#L1908) gives $C_N(\log q;b)\gg_q(\log N)^{3/2}/\log\log N$ with common constants across all integer bases. Take $\gamma=1$, affine parameters $1,0$ and $\exp(\log q)=q$. This includes $q<1$. Equivalently the digits of $-\log q$ are complemented when $\log q$ is irrational. The all-base **change count** is essential. CC-91 has a shorter discrepancy range. An ordinary irrationality exponent alone supplies no such count in this argument. The rate is inherited. Optimality of the Hamming order is not claimed. One cannot take the onset and constant uniform over all such rationals, since $y=0$ and $1<q<1+2^{-N}$ give no binary mismatch in the first $N$ places.

**Conditional application.** Under E1 both factors are positive. Set $x=\log L^*$ and $y=\log(\Omega_E\mathrm{Reg}_E)$. Then $x-y=\log q_E$. If $q_E=1$ the two logs coincide in every place. Changing the height convention without changing the rational factor would even change which case is being tested.

[GF-654 §2](../../phase91/Distance/README.md) already uses matching blocks to force closeness of a difference orbit to integers. Its positive-density and exact distance laws require normality hypotheses on a field or subgroup. [Field 1.0 with Corollary C](../../../reviews/phase93/Publication.md) concerns selected logarithm subsums. It supplies no such hypothesis on these two logs. [Phase 88's rational-logarithm estimate](../../phase88/Radices/README.md#2-quiet-intervals-hits-and-digit-changes) and its [common-fibre extension](../../phase88/Radices/SharedFibre.md) supply the single-number changes. The extra deduction is the finite edge count for **every translate**, hence the BSD instance. No individual digit law follows.

### A check independent of the December claims

For Cremona **11a1** (LMFDB **11.a2**), $y^2+y=x^3-x^2-10x-20$, the discriminant is $-11^5$. The equation is minimal since all valuations are below 12. At 11, $c_4$ is a unit and $-c_6$ a nonzero square modulo 11. Thus reduction is split multiplicative of type $I_5$, $c_{11}=5$, and the conductor is 11. There is one real component. Twice $(5,5)$ is $(16,-61)$, whose double is $(5,-6)=-(5,5)$. Reduction at the good primes 3 and 5 gives five points at each, bounding all prime-to-residue-characteristic torsion and hence proving torsion order five.

[Cremona's exact modular symbol and Miller's theorem](Sources.md#classical-sources) give $L(E,1)/w=1/5$, rank zero and the BSD formula for this curve. In particular the actual Sha order is $(1/5)5^2/5=1$. The regulator is the empty determinant, so $q_E=1/5$. The database's analytic Sha entry alone would not prove that assertion.

For an independent numerical sign and prefix check put $z=e^{-2\pi/\sqrt{11}}$. The weight-two newform has sign $+1$ (also forced by nonvanishing). Split its Mellin integral at $1/\sqrt{11}$ and apply Fricke symmetry on the lower half. Termwise integration on the upper half gives

~~~math
L(E,1)=2\sum_{n\ge1}a_n z^n/n,\qquad
0.25384186085591<L(E,1)<0.25384186085592.
~~~

The coefficients through 24 come from good prime counts, $a_{11}=1$, multiplicativity and $a_{p^{j+1}}=a_p a_{p^j}-p a_{p^{j-1}}$ at good primes. Hasse's bound on the Euler roots gives $|a_n|\le d(n)\sqrt n\le2n$ with $d(n)$ the divisor count. The omitted contribution is at most $4z^{25}/(1-z)$. The script encloses $\pi=16\arctan(1/5)-4\arctan(1/239)$ by alternating series, $\sqrt{11}$ by integer squaring, and the exponential by adjacent Taylor sums. Thus $L(E,1)<1<5L(E,1)=\Omega_E$. For each positive input $v$ the logarithm series uses $s=(v-1)/(v+1)$ and $2\sum_{j<m}s^{2j+1}/(2j+1)$ with error at most $2|s|^{2m+1}/((2m+1)(1-s^2))$. Only intervals whose scaled endpoint floors agree are accepted. In base ten the first ten fractional places have eight mismatches and the difference has nine changes.

## E4. What the release changes for primes

**External input comparison.** The all-character Dirichlet hypothesis of [GF-56](../../phase26/external-grh-and-lambert-windows.md) was already available as a conditional input. Family 384 covers primitive conductors dividing the modulus, including one. Missing Euler factors have no zeros in the open strip and change a prime-power sum through $X$ by at most $\omega(q)\log X$ for $\omega(q)$ distinct prime divisors. The December 19 elliptic RH has a different center. December 25 Artin holomorphy is stronger than just locating possible poles in the strip, but an earlier Artin route already exists. Neither the holomorphy statement nor positive interpolation gives a smaller progression error.

For clarity, the [Phase 25 explicit-formula step](../../phase25/grh-lambert-windows.md) needs the prime-power error $O(\sqrt X\log^2(2qX))$ uniformly for every reduced class, hence a main term $Y/\varphi(q)$ large enough to dominate it on intervals of length $Y$ near $X$. For almost all windows [GF-56, Lemma 3.1](../../phase26/external-grh-and-lambert-windows.md#L334) uses the squared error for $(t,t(1+Y/(6T))]$ integrated over $T\le t\le3T$, bounded by

~~~math
O\bigl(TY\log^2(qT)+T\log^4(qT)\bigr),\qquad 2\le Y\le T,\quad T\ge4,
~~~

uniformly in modulus and class. The comparison with the squared main term costs $\varphi(q)^2$. Prime powers, rescaling to planting coordinates and digit tails are separate obligations. In particular the following inherited ranges stand unchanged.

* For fixed $q_0$ under Paper VI's hypotheses, all windows of length $\lceil\sqrt N(\log N)^C\rceil$ with $C>2$, or at $C=2$ with multiplier $K>4\sqrt2 C_2\varphi(q_0)p_0^u$ for a fixed word in the notation of G2.1A. The discrepancy-gap endpoint there uses $p_0$ instead of $p_0^u$. For almost-all-window word occurrence use $H/\log^2 X\to\infty$.
* For the GF-22 second-moment construction let $f(X)=\log\log X\cdot\log\log\log X$. Its CRT modulus $q'=qQ(N,w_{\rm word})$ has $\log\varphi(q')=(d/\log b+o(1))f(N)$ for the chosen character order $d$. G2.1B uses $H\ge\sqrt N\exp(C_0 f(N))$ with $C_0>d/\log b$. G2.2B uses $H\ge\exp(C_1 f(X))$ with $C_1>2d/\log b$ for almost all starts. At $\sqrt N(\log N)^C$ every fixed $C$ loses to this totient in the single-class estimate. This diagnoses that method only.

**Control with a varying restriction.** Require also complete splitting of $X^3-2$ modulo the prime, avoiding 2 and 3. Its splitting field $K$ has group $S_3$ by Eisenstein at 2 and nonsquare discriminant and unique quadratic field $\mathbb Q(\sqrt{-3})$. If $3\nmid q$, the intersection with $\mathbb Q(\zeta_q)$ is trivial by abelianity and ramification at 3. The joint condition with one reduced class $a\bmod q$ is the singleton $(1,a)$ in a group of size $6\varphi(q)$. If $3\mid q$ and $a\equiv2\bmod 3$ there are no such primes, since splitting forces the quadratic Frobenius to be trivial. One cannot multiply densities without compatibility.

[Effective Chebotarev](Sources.md#classical-sources) unconditionally gives the fixed-field asymptotic with an exceptional-zero term in its effective version. Its large-$X$ condition involving degree and discriminant does not cover arbitrary growing CRT fields. Under Dedekind GRH for the compositum $L$, the same theorem bounds its singleton prime-count error by a constant times

~~~math
\frac{\sqrt X}{[L:\mathbb Q]}\log(|\Delta_L|X^{[L:\mathbb Q]})+\log|\Delta_L|.
~~~

For $3\nmid q$, the tensor product of integral bases gives an order of discriminant at most $|\Delta_K|^{\varphi(q)}q^{6\varphi(q)}$ in absolute value. Thus for $q\le\sqrt X$ the error is $O_K(\sqrt X\log(2qX))$, uniform in $a$. Subtracting endpoints for $H\le X$ still needs $H/(6\varphi(q)\log X)$ to dominate this error. This direct application already uses only Family 384 as zero hypothesis. We drop it as an extension. No almost-all estimate for varying nonabelian restrictions follows from that subtraction.

The [December 25 trace estimate](Sources.md#december-25) weights by $a_v$, with constants depending on the class function and smooth test. Localizing a log-scale bump to width $H/X$ costs derivative norms of order $(X/H)^{j-1/2}$ in degree $j$ for a fixed rescaled profile. Even the paper's sharp-cutoff results for fixed data concern weighted traces. They do not provide the needed unweighted progression variance uniformly over conductors and changing CRT conditions. Interpolation at zeros also gives no such uniformity. **Verdict** — no improved Lambert threshold or new Frobenius digit theorem here.

## Finite certificate and replay

[verify.py](verify.py) checks the two-place rule on finite signed grids, exact boundary and last-edge cases, both orders of the logarithms, a unit-ratio failure control, a rational quadratic model and the arithmetic above. The rank, modular symbol, Miller theorem, local height formulas and infinite estimates are mathematical inputs. No numerical check certifies them. The ten deliberate corruptions must all be rejected, including a false borrow, an unresolved interval and changes to each BSD datum.

Copy only [verify.py](verify.py) and [expected.txt](expected.txt) into an empty scratch directory. Run the following there with exit zero and empty stderr, comparing **bytes** in both modes.

~~~sh
python -I -B verify.py > ordinary.txt
python -I -B -O verify.py > optimized.txt
cmp expected.txt ordinary.txt
cmp expected.txt optimized.txt
~~~

On Windows use binary subprocess capture for the same commands to avoid shell transcoding. The [audit](Sources.md) gives the evidence boundary and access details.
