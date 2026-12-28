# Passing exponentially many bases under Fourier decay

**Phase 94 A1 · Paper proof.** Suppose a circle probability has Fourier coefficients bounded by a negative power of the frequency. Almost every point then passes the extreme discrepancy test at every base through $\lfloor e^{\lambda N}\rfloor$ and at **every length from $N$ onward**, for all sufficiently large $N$, whenever the fixed tolerance is $\epsilon$ and $0<\lambda<I(\epsilon)$. The same holds if the Fourier tail eventually beats $e^{-A\sqrt{\log H}}$ for **every** $A>0$.

[Theorem 1](#5-theorem-1-polynomial-fourier-decay) proves the polynomial case directly. [Theorem 2](#6-theorem-2-decay-for-every-constant) uses shorter blocks. Both give the lower rate on one set for all four ranges and all real tolerances. The key distinction is between the finitely many bases that can be handled one at a time and the growing set that needs a summable union bound.

[Assignment](../../../../docs/phase94-dispatch.md) · Base commit `954b0438fb6298dbc4b98f697540549ffdd8061d`, tree `139ede1196427002f827d147206e328f62f6c2bb`. The [finite certificate](#8-exact-finite-controls) is separate from the proofs.

## 1. Definitions and the rate

Use natural logarithms. Let $\mu$ be a Borel probability on $\mathbb T=\mathbb R/\mathbb Z$, identified with $[0,1)$. Put $e(y)=\exp(2\pi i y)$ and $\widehat\mu(h)=\int e(-hx)\,d\mu(x)$ for integers $h$. For real $H\ge1$ use

~~~math
T(H)=\sup_{|h|\ge H}|\widehat\mu(h)|.
~~~

At an integer base $b\ge2$ take $y_i=\{b^i x\}$ for $0\le i<N$, with $N\ge1$ integral. Thus radix endpoints use terminating expansions. Write $E_N(J)$ for the proportion of these samples in $J$ minus its length. Define

~~~math
D_N(x;b)=\sup_{0\le u\le v\le1}|E_N([u,v))|,
~~~

~~~math
D_N^\star(x;b)=\sup_{0\le v\le1}|E_N([0,v))|.
~~~

These are Borel functions. One may approximate each endpoint from below by rationals, keeping zero fixed. This preserves the limiting membership of every sample, even at equality. A test passes at error $\le\epsilon$ and fails at error $>\epsilon$.

Suppress $x$ where clear. At $(N,\epsilon)$ let $B$ be the supremum of integers $L\ge1$ for which every base $2\le b\le L$ passes $D_N$. Use $B_{\rm star}$ for $D_N^\star$. The first failing extreme base is $F=B+1$. Failure at two gives range 1 and no failure gives infinity. Require passage at **all** lengths $n\ge N$ with the same tolerance for $P,P_{\rm star}$. Intersecting initial segments gives

~~~math
P(N,\epsilon)=\inf_{n\ge N} B(n,\epsilon)
~~~

and likewise for star. Phase 93 Frontier's $B,S,B^*,S^*$ are respectively $B,B_{\rm star},P,P_{\rm star}$ here. In Resonance the last two were $B^*,B^{\mathrm{star},*}$. The superscript $*$ on a Phase 93 range encoded persistence. Since $D_N^\star\le D_N$, the smallest range is $P$, the largest $B_{\rm star}$. All four increase weakly with tolerance.

For $0<p,q<1$ define Bernoulli relative entropy and its rate at displacement $0<r<1$ by

~~~math
D_{\rm KL}(q\Vert p)
=q\log\frac{q}{p}+(1-q)\log\frac{1-q}{1-p},
~~~

~~~math
I(r)=\inf_{0<p<1-r}D_{\rm KL}(p+r\Vert p).
~~~

For fixed $p$, the value and first derivative in $q$ vanish at $q=p$, and the second derivative $1/(q(1-q))$ is at least 4. Thus $I(r)\ge2r^2$. Taking $p=(1-r)/2$ gives finiteness. The divergence increases with $q>p$ and the feasible interval of $p$ shrinks with $r$, so $I$ is nondecreasing.

The function $v\log(v/w)$ is jointly convex on positive pairs since its second differential is $(dv-(v/w)dw)^2/v$. Adding the complementary term gives joint convexity of the divergence. Interpolate two feasible pairs with divergences arbitrarily close to their respective infima. The interpolated pair is feasible at the interpolated displacement, proving convexity of $I$. On every compact subinterval of $(0,1)$ its secant slopes are bounded by the slopes from the ends to two fixed exterior points in $(0,1)$, proving continuity.

## 2. Fixed bases and the small-base obstruction

**Lemma 1.** Suppose $T(H)\le e^{-c\sqrt{\log H}}$ for all sufficiently large $H$ with **some** $c>0$. For each integer $b\ge2$ and each nonzero integer $h$ put $S_N(b,h)=\sum_{i<N}e(hb^ix)$. Then

~~~math
\int |S_N(b,h)|^2\,d\mu\le VN,
\qquad V=1+2\sum_{j\ge1}jT(2^{j-1})<\infty.
~~~

On a single Borel set of full measure $D_N(x;b)\to0$ for every fixed base $b$.

**Proof.** The diagonal contributes $N$. For $0\le i<j$ the frequency has modulus $|h|(b^j-b^i)\ge 2^{j-1}$. Each term in either order therefore contributes in modulus at most $T(2^{j-1})$, which is $O(e^{-c'\sqrt j})$ with $c'=c\sqrt{(\log 2)/2}$. Grouping $k^2\le j<(k+1)^2$ bounds the weighted series by a convergent polynomial times geometric series. In fact the off-diagonal sum is bounded independently of $N,b,h$.

Chebyshev gives $\mu\{|S_{k^2}|>\eta k^2\}\le V/(\eta^2 k^2)$ for $\eta>0$. The first Borel–Cantelli lemma applies since the union of all events past a cutoff costs at most the tail sum. Intersect over $\eta=1/l$ for integers $l\ge1$, all bases $b\ge2$ and all nonzero integers $h$. Every square-length average then converges to zero. For $k^2\le N<(k+1)^2$ the added sum has modulus at most $2k+1$, so $|S_N|/N\le |S_{k^2}|/k^2+(2k+1)/k^2$.

Here is the Weyl criterion step. Character convergence gives convergence of trigonometric polynomial averages to their length integrals. For $k\ge1$ the Fejér kernel

~~~math
F_k(z)=\frac{1}{k+1}\left|\sum_{j=0}^k e(jz)\right|^2
~~~

has integral one by orthogonality, degree $k$, and is nonnegative. For $0<|z|\le1/2$ the geometric sum and $|\sin(\pi z)|\ge2|z|$ give $F_k(z)\le1/(4(k+1)z^2)$. Thus for $0<w<1/2$ its integral over $w\le |z|\le1/2$ is at most $1/(2(k+1)w)$. Convolving a continuous periodic function against these kernels approximates it uniformly by polynomials, by uniform continuity on $|z|<w$ and this tail bound elsewhere. Continuous upper and lower ramps in arbitrarily small neighborhoods of the endpoints squeeze each half-open interval frequency to length. On a fixed grid of denominator $g$ the maximum error of the finitely many grid intervals tends to zero. Inner and outer rounding of arbitrary intervals costs at most $2/g$ in length (allow an empty inner interval). Letting $g$ increase gives the claimed uniform discrepancy convergence. This proves eventual passage of every fixed finite set of bases by taking the largest of its finitely many onsets. ∎

### Reproduction of Phase 93 Proposition 5.4(2)

Fix $0<\gamma<1$, $r=2^{-\gamma}$, and let $U_m$ be normalized length on $[0,2^{-m})$. The absolutely continuous probability

~~~math
\mu_\gamma=(1-r)\sum_{m\ge1}r^{m-1}U_m
~~~

has polynomial decay. Indeed $|\widehat U_m(h)|\le\min(1,2^m/(\pi |h|))$ by direct integration for $h\ne0$. Take $2^j\le |h|<2^{j+1}$. The tail $m>j$ costs at most $r^j$. The first $j$ terms cost at most

~~~math
\frac{2(1-r)}{|h|}\sum_{l=0}^{j-1}(2r)^l
\le \frac{2(1-r)}{2r-1}r^j.
~~~

Since $r^j\le 2^\gamma |h|^{-\gamma}$, this proves the bound including $j=0$.

For any $0<\epsilon<1$ fix an integer $k\ge1$ with $2^{-k}<1-\epsilon$. Throughout $[0,2^{-(N+k)})$ all $N$ samples at two lie in $[0,2^{-k})$. Counting just the mixture components $m\ge N+k$ gives

~~~math
\mu_\gamma\{D_N^\star(x;2)>\epsilon\}
\ge r^{N+k-1}.
~~~

This exceeds $e^{-\lambda N}$ eventually for **every** $\lambda>\gamma\log 2$. The shift matters. At $x=(99/100)2^{-10}$ the ten samples have star discrepancy $541/800<4/5$, whereas replacing $2^{-10}$ by $2^{-13}$ gives $1501/1600>4/5$. For sorted samples $z_1\le\cdots\le z_N$ these values follow by taking the maximum over $i$ of $i/N-z_i$ and $z_i-(i-1)/N$, using the right limit at the last tie and the value at the first tie.

The example rules out demanding the specified large exponent at every base. Its lower bound is itself summable. Lemma 1 applies to this measure, and will also apply when absolute continuity is unavailable. No uniform exponential estimate at the finitely many small bases is needed.

## 3. One grid and positive trigonometric majorants

Fix $0<\epsilon<1$ and $0<\lambda<I(\epsilon)$. By continuity choose $0<d<\epsilon$ and $\lambda<\rho<I(d)$. Next choose $0<\delta<\epsilon-d$ with $(1-\delta)\rho>\lambda$ and then an integer $g$ with

~~~math
2/g<\epsilon-\delta-d.
~~~

All these choices precede $N$ and $b$. Discard $s=\lfloor\delta N\rfloor$ samples, leaving $M=N-s>0$.

**Lemma 2 (outward rounding).** If $D_N(x;b)>\epsilon$, some grid arc $J$ of length $p$ with $0<p<1-d$ has sample proportion strictly greater than $p+d$ both on the full sample and on the remainder. There are at most $g^2$ possible arcs.

**Proof.** An arc is the projection of $[a,a+\ell)$ with $0\le\ell\le1$. Its complement projects from $[a+\ell,a+1)$, with each cut point assigned to exactly one side when $0<\ell<1$. Their excesses sum to zero. Every wrapping arc is the complement of an ordinary interval, and the empty and full arcs have excess zero. Hence the supremum of positive arc excess is $D_N$. Strict failure gives an arc with count $>N(\ell+\epsilon)$ and $0<\ell<1-\epsilon$ without requiring attainment of the supremum.

On the real line replace $a$ by $\lfloor ga\rfloor/g$ and $a+\ell$ by $\lceil g(a+\ell)\rceil/g$. Keep the resulting interval half open, then project. An endpoint already on the grid stays fixed, so even samples at a cut cause no loss. The resulting $J$ contains the original arc and has length $p<\ell+2/g<1$. Its start modulo one and its grid length give at most $g^2$ choices. The full count in $J$ exceeds $N(p+d+\delta)$. Removing at most $s\le\delta N$ hits leaves more than $N(p+d)\ge M(p+d)$. Empty grid arcs ($p=0$) have no hits and $p+d\ge1$ makes strict excess impossible, including at equality. Both can be discarded. ∎

**Lemma 3 (majorants).** For each remaining grid length put $q=p+d$ and

~~~math
t=\log\frac{q(1-p)}{p(1-q)}>0,\quad
a=e^{-tq},\quad w=a(e^t-1)>0.
~~~

There are real trigonometric polynomials $Q_J$, of common degree bound $K\ge1$, with

~~~math
Q_J\ge \exp(t(1_J-q))>0,\qquad
\widehat Q_J(0)<e^{-\rho}.
~~~

Here coefficients use normalized length on the circle. Their absolute sums are bounded by a common $C\ge1$. The polynomials and bounds are independent of $b,N,\mu$.

**Proof.** Substitution gives the Bernoulli mean with strict slack

~~~math
a+wp=\exp(-D_{\rm KL}(q\Vert p))
\le e^{-I(d)}< e^{-\rho}.
~~~

Write $\Delta=e^{-\rho}-a-wp>0$. Choose $0<v<\min((1-p)/2,\Delta/(4w))$ and an integer $k\ge1$ with $\eta=1/(2(k+1)v)<\Delta/(2w)$. Let $J^+$ extend the lifted arc by $v$ at both ends and project back to the circle. With convolution against normalized length set

~~~math
Q_J=a+w(1_{J^+}*F_k+\eta).
~~~

This is real of degree at most $k$. For any point of the **closed** original arc, shifts of modulus $<v$ stay in $J^+$. By the Fejér tail bound of Lemma 1 the convolution there is at least $1-\eta$. Elsewhere it is nonnegative. Thus the polynomial dominates $a+w1_J$, including the required height at the included endpoint. Its mean is $a+w(p+2v+\eta)<e^{-\rho}$. Take $K$ to be the maximum degree bound over the finite grid. Positivity bounds every coefficient in modulus by the mean, so $C=2K+1$ works. Any smaller verified uniform bound $\ge1$ works as well. ∎

## 4. Block and finite exceptional bounds

**Lemma 4 (one block).** Let $b>K$ and let $L$ consist of $m\ge1$ consecutive indices starting at $r\ge s$. For each grid arc retained in Lemma 2,

~~~math
\mu\left\{\sum_{i\in L}1_J(y_i)>m(p+d)\right\}
\le e^{-\rho m}+C^m T(b^s).
~~~

**Proof.** The product $\prod_{i\in L}Q_J(b^i x)$ is positive everywhere and exceeds one on the event by multiplication of the pointwise exponential bounds. Expand the product as a sum over integer rows $(h_i)_{i\in L}$ with $|h_i|\le K$. A row has frequency $\xi=\sum_{i\in L}h_i b^i$ and coefficient $\prod_{i\in L}\widehat Q_J(h_i)$. The sum of the absolute row coefficients is at most $C^m$ by distributivity.

For a nonzero row let $j$ be the **lowest** index with $h_j\ne0$. Then $\xi/b^j$ is an integer congruent to $h_j$ modulo $b$ and $0<|h_j|<b$. Consequently $\xi$ is nonzero and a multiple of $b^s$, even a multiple of $b^r$. Only the zero row contributes to the constant term, which is $\widehat Q_J(0)^m<e^{-\rho m}$. Integrating all other rows against $\mu$ costs at most $C^m T(b^s)$ by the triangle inequality, proving the claim. No independence of samples, blocks or bases has been used. ∎

Zero-frequency uniqueness is weaker than injectivity. At $K=2,b=3$ the rows $(2,-1)$ and $(-1,0)$ collide at a nonzero frequency. At $b=2$ the former row instead has frequency zero, which can change the integral.

**Lemma 5 (all later failures at small bases).** Under Lemma 1, let $\mathcal S$ be any finite set of bases. Put $\kappa=(1-e^{-\rho})/C$. For every integer $R\ge 6/\kappa$ the probability of some extreme failure at tolerance $\epsilon$ for $b\in\mathcal S$ at some $N\ge R^2$ is at most

~~~math
U_{\mathcal S}(R)=\frac{4VK|\mathcal S|}{\kappa^2(R-1)}.
~~~

**Proof.** Use the full-sample conclusion of Lemma 2. Since $e^z\ge1+z$, the sample mean of the corresponding $Q_J$ exceeds one. Subtract its constant term and expand. Its coefficient sum is at most $C$, so $|S_N(b,h)|>\kappa N$ for some $1\le h\le K$, using conjugacy for negative $h$. This argument needs no restriction on $b$. For $k^2\le N<(k+1)^2$ with $k\ge R$ this forces $|S_{k^2}(b,h)|>\kappa k^2/2$, since $2k+1\le3k\le\kappa k^2/2$. Sum the square-length Chebyshev bounds over bases, frequencies and $k\ge R$, using $\sum_{k\ge R}k^{-2}\le1/(R-1)$. ∎

### From summable bounds to the four ranges

Put $a_0=(1-\delta)\rho-\lambda>0$. For fixed $\epsilon,\lambda$, suppose that outside a finite $\mathcal S$ the sum of failure probabilities over $2\le b\le e^{\lambda N}$ is at most $W_N$ for $N\ge N_0$, with $\sum_{N\ge N_0} W_N<\infty$. Under Lemma 1, for $R$ as in Lemma 5 and $R^2\ge N_0$ the exceptional probability of **any** failure at length $n\ge R^2$ and base $2\le b\le e^{\lambda n}$ is bounded by

~~~math
U_{\mathcal S}(R)+\sum_{n\ge R^2}W_n.
~~~

This tends to zero. Equivalently, use Borel–Cantelli for the growing range and Lemma 1 for $\mathcal S$. Almost surely for all sufficiently large $N$, every $n\ge N$ passes through $\lfloor e^{\lambda n}\rfloor\ge\lfloor e^{\lambda N}\rfloor$. This proves the desired inclusion for $P$ and hence for all four ranges. Instantaneous monotonicity in length is unnecessary.

If these estimates hold for every admissible pair, intersect the full-measure Borel events for **rational** tolerances and positive rational rates strictly below their respective $I$ values. For real $\epsilon,\lambda$ with $0<\lambda<I(\epsilon)$, continuity gives rationals $0<r<\epsilon$ and $\lambda<q<I(r)$. Passage at $(r,q)$ implies the desired passage at $(\epsilon,\lambda)$. The floor costs at most $\log 2$ in the logarithm for large $N$. Letting $\lambda$ increase to $I(\epsilon)$ gives the simultaneous lower rates.

## 5. Theorem 1. Polynomial Fourier decay

**Theorem 1 (polynomial lower law).** Let $\mu$ be any Borel probability on $\mathbb R/\mathbb Z$ with $|\widehat\mu(h)|\le L_\mu |h|^{-\sigma}$ for every nonzero integer $h$, where $L_\mu<\infty$ and $\sigma>0$. There is a Borel set $\Omega_\mu$ of measure one such that for every $x\in\Omega_\mu$, every real $0<\epsilon<1$ and every $0<\lambda<I(\epsilon)$, there exists $N_*(x,\epsilon,\lambda)$ such that for **all** $N\ge N_*$,

~~~math
P_x(N,\epsilon)\ge \lfloor e^{\lambda N}\rfloor .
~~~

In particular, on this same set, for $R=B,B_{\rm star},P,P_{\rm star}$ and every fixed $\epsilon\in(0,1)$,

~~~math
\liminf_{N\to\infty}\frac{\log R_x(N,\epsilon)}{N}\ge I(\epsilon).
~~~

**Proof.** The polynomial bound gives $T(H)\le L_\mu H^{-\sigma}$, hence Lemma 1 applies. In fact $V\le1+2L_\mu/(1-2^{-\sigma})^2$ by summing the geometric derivative. For a fixed admissible pair, make the choices of Section 3. Only now choose a **fixed integer** $b_0>K$ with

~~~math
(\sigma\delta/2)\log b_0\ge\log C+\rho.
~~~

Take $N\ge 2/\delta$, so $s\ge\delta N/2$. For every $b\ge b_0$ use just one block of length $M=N-s$ in Lemma 4. The second term is bounded by

~~~math
C^M T(b^s)\le L_\mu C^N b_0^{-\sigma\delta N/2}
\le L_\mu e^{-\rho N}.
~~~

Thus summing the failure probabilities over $b_0\le b\le e^{\lambda N}$ and using Lemma 2 costs at most

~~~math
W_N=g^2(1+L_\mu)e^{-a_0N}.
~~~

Indeed $M\ge(1-\delta)N$. This covers even the bases growing more slowly than any exponential. Its tail from $R^2$ is $W_{R^2}/(1-e^{-a_0})$. Take $\mathcal S=\{2,\ldots,b_0-1\}$ in Section 4 to conclude, including persistence and the single full-measure set. ∎

Combining Theorem 1 with [Phase 93 Resonance, Theorem 5.3](../../../phase93/Resonance/README.md) on the intersection of their full-measure sets gives the **limit** $I(\epsilon)$ in the polynomial case. This deduction uses the prior upper theorem. The lower proof above is independent of it.

## 6. Theorem 2. Decay for every constant

**Theorem 2 (subexponential lower law).** Let $\mu$ be any Borel probability on the circle satisfying

~~~math
\forall A>0\ \exists H_A\ge1\ \forall H\ge H_A,\quad
T(H)\le e^{-A\sqrt{\log H}} .
~~~

Then on one Borel set of full $\mu$-measure, simultaneously for every real $0<\epsilon<1$ and $0<\lambda<I(\epsilon)$, $P_x(N,\epsilon)\ge\lfloor e^{\lambda N}\rfloor$ for all sufficiently large $N$. For all four ranges the lower limit of $N^{-1}\log R_x(N,\epsilon)$ is at least $I(\epsilon)$ there.

**Proof.** Fix such $\epsilon,\lambda$ and make the choices of Section 3. Only bases $K<b\le e^{\lambda N}$ need the following estimates. Fix $T_0>0$ with $\rho T_0>5$. Put

~~~math
u=\log b+\log N,\qquad m_0=\lceil T_0u\rceil.
~~~

For $M\le m_0$ use the whole remainder as one block, **including equality**. For $M>m_0$ write $M=l m_0+r$, where $l\ge1$ and $0\le r<m_0$. Use $l-1$ consecutive blocks of length $m_0$ and one final block of length $m_0+r$. Thus in the latter case every length lies in $[m_0,2m_0)$, even when $l=1$. There is no separate short final block. In both cases Lemma 2 implies excess above $d$ on some block for the same arc, because the retained frequency is the length-weighted mean of its block frequencies.

**Uniform cost of coefficients.** For $N\ge 2/\delta$ we have $s\ge\delta N/2$, $u\ge1$, and $\log N\le\sqrt N$ (maximize $(\log t)/\sqrt t$ on $t\ge1$). Hence

~~~math
\frac{u}{\sqrt{s\log b}}
=\sqrt{\frac{\log b}{s}}+\frac{\log N}{\sqrt{s\log b}}
\le L,
~~~

~~~math
L=\sqrt{2/\delta}\left(\sqrt\lambda+\frac1{\sqrt{\log 2}}\right).
~~~

Every block in either case has $m\le2m_0\le2(T_0+1)u$. Choose **one** positive constant

~~~math
A\ge L\left(2(T_0+1)\log C+5\right).
~~~

The threshold $H_A$ may depend on this choice and on $\mu$. Take $N$ large enough that $2^{\lfloor\delta N\rfloor}\ge H_A$. This persists at all later lengths and suffices for all bases because $b^s\ge2^s$. From now on,

~~~math
m\log C-A\sqrt{s\log b}\le-5u,
\qquad C^m T(b^s)\le(bN)^{-5}.
~~~

**The first term of Lemma 4.** In the case $M\le m_0$ it is $e^{-\rho M}$. We sum this over at most $e^{\lambda N}$ bases, with only one block at each such base. Charging $(bN)^{-5}$ to this term on a short block would lack justification. In the case $M>m_0$ the first term is at most $e^{-\rho T_0u}\le(bN)^{-5}$ per block. There are at most $N$ blocks per base. Summing both terms and then taking the union over arcs gives a bound for the sum of failure probabilities outside $\mathcal S=\{2,\ldots,K\}$ of

~~~math
W_N=g^2\left(e^{\lambda N-\rho(N-s)}
+2N\sum_{b\ge2}(bN)^{-5}\right).
~~~

The first summand inside parentheses is at most $e^{-a_0N}$ and the second is $2N^{-4}\sum_{b\ge2}b^{-5}$. Choose an integer $N_0\ge2/\delta$ with $2^{\lfloor\delta N_0\rfloor}\ge H_A$. For integers $R\ge2$ with $R^2\ge N_0$ the tail from $R^2$ is at most

~~~math
g^2\left(\frac{e^{-a_0 R^2}}{1-e^{-a_0}}
+\frac{1}{6(R^2-1)^3}\right)
~~~

by integral comparison of both power sums. The hypothesis supplies Lemma 1 already with $c=1$. Apply Section 4 to finish. ∎

### What one fixed constant gives

For one prescribed admissible pair, the displayed choice of $A$ is sufficient. A bound with an arbitrary given $c>0$ may fall short of it.

**Corollary 2.1.** If $T(H)\le e^{-c\sqrt{\log H}}$ eventually for some $c>0$, then almost surely all four lower rates are **positive** simultaneously for every fixed tolerance in $(0,1)$.

**Proof.** Choose $d,\rho,\delta,g,K,C,T_0$ as above without fixing $\lambda$, requiring $0<\rho<I(d)$ and $0<\delta<\epsilon-d$. Set $D=2(T_0+1)\log C+5$. Any positive $\lambda$ satisfying

~~~math
\lambda<\min\{(1-\delta)\rho,\ \delta(c/D)^2\}
~~~

works. In the estimate for $u/\sqrt{s\log b}$ the first term is at most $\sqrt{\lambda N/s}$ and the second is at most $(\log N)/\sqrt{s\log 2}$. Their sum has uniform upper limit at most $\sqrt{\lambda/\delta}<c/D$, so eventually $D u\le c\sqrt{s\log b}$ and the same block proof applies. Intersect for one such rate at each rational tolerance. For any real tolerance, a smaller positive rational tolerance supplies the required positive rate by monotonicity. ∎

**First unsupported implication.** Substituting only the fixed envelope into the coefficient estimate cannot give the same $(bN)^{-5}$ bound uniformly as $\lambda$ approaches $I(\epsilon)$. Even dropping the factor $C^m\ge1$, it would require $c\sqrt{s\log b}\ge5u$. At $b=\lfloor e^{\lambda N}\rfloor$, division by $N$ and passage to the limit require $c\ge5\sqrt{\lambda/\delta}$. But $\delta<1-\lambda/\rho\le1-\lambda/I(\epsilon)$ tends to zero. This is a limitation of the estimate. It gives no necessity claim for an individual measure.

Theorem 2 can request a different constant for each fixed pair. Shrinking or moving tolerances would also require uniform control of the grid, polynomial degrees, small-base bounds and decay thresholds. The argument gives neither passage at $\lambda=I(\epsilon)$ nor a computable onset for an individual point.

## 7. Dependencies and scope

| Nearest repository work | Relation to this proof |
| --- | --- |
| [GF-663, Frontier Sections 1–3](../../../phase93/Frontier/README.md) | Lebesgue lower law, entropy and grid conventions. Sections 1–3 above rederive the needed facts without transferring digit independence. |
| [GF-663, Resonance Lemma 2.3 and Proposition 5.4](../../../phase93/Resonance/README.md) | Bounded digits, polynomial lower estimate on exponential shells and the dyadic obstruction. Lemma 4 controls the full retained block above a fixed threshold in Theorem 1, then shorter blocks in Theorem 2. |
| [GF-663, Resonance Theorem 5.3](../../../phase93/Resonance/README.md) | Used only for the two-sided polynomial deduction. No upper estimate is used to prove either lower theorem. |
| [GF-665, Images](../../../phase93/Images/Decay.md) | Polynomial fixed-base moment proof and a source of singular examples. Lemma 1 extends the moment argument and Lemma 5 bounds all later failures. |

These are paper proofs. For example the GF-665 decay estimate for a curved image of the fair ternary Cantor law satisfies Theorem 1 after reduction modulo one, since integer characters are unchanged. No curvature input is needed in either abstract theorem. This comparison makes no claim of exhaustive priority. Cross-model review is not independent human peer review.

The unit $N$ counts orbit samples. Even locating the last sample to a prescribed resolution by direct multiplication can require input precision of order $N\log b$ bits (quadratic when $\log b$ is proportional to $N$), with additional care at interval endpoints. No complexity, effective selection, or conclusion about an unchanged named constant follows.

## 8. Exact finite controls

**Finite certificate.** [verify.py](verify.py) uses integer and rational arithmetic. [expected.txt](expected.txt) records the exact LF transcript. The concrete choices are

~~~math
\epsilon=31/32,\quad d=7/12,\quad\delta=1/32,\quad g=6,
~~~

~~~math
\lambda=1/64,\quad\rho=1/32,\quad K=2,\quad C=4.
~~~

Here $\rho<2d^2\le I(d)$. Every grid arc with $0<p<1-d$ has length $1/6$ or $1/3$. The script checks outward containment and complementation on the lattice of denominator 96 for all 192 translated arcs with $0<\ell<1-\epsilon$, and the worst prefix loss at every possible failing count for $N=64$.

### Two explicit polynomials

For this grid we can use lower degrees than the general construction. Center the coordinate $z$ at the midpoint of $J$. Write $R=e^t$ for the odds ratio of Lemma 3, and take $a'>R^{-q}$, checked by raising positive rationals to the denominator of $q$. If $F_k\ge f>0$ on the closed centered arc, use

~~~math
Q_J=a'\left(1+(R-1)F_k(z)/f\right).
~~~

| Length | Odds | Upper bound for the exponential prefactor | Degree | Kernel floor | Centered coefficients starting at zero |
| --- | --- | --- | --- | --- | --- |
| 1/6 | 15 | 2/15 | 2 | 9/4 | 26/27, 224/405, 112/405 |
| 1/3 | 22 | 3/50 | 1 | 3/2 | 9/10, 21/50 |

Negative indices have the same centered coefficients. In the original coordinate multiply coefficient $h$ by $e(-h\,\mathrm{mid}(J))$, where the midpoint is taken modulo one. For $|z|\le1/12$, $F_2=(1+2\cos(2\pi z))^2/3\ge(4+2\sqrt3)/3>9/4$. For $|z|\le1/6$, $F_1=1+\cos(2\pi z)\ge3/2$. These floors prove domination throughout each arc. The squared-modulus formula for $F_k$ proves positivity of $Q_J$ everywhere. The verifier reconstructs every centered coefficient by counting differences, also testing 1,025 rational points of the unit circle per polynomial. The two Bernoulli means are strictly below $4/9$ and $12/25$ respectively. The polynomial means $26/27$ and $9/10$ are both below $31/32=1-\rho<e^{-\rho}$. The absolute coefficient sums are $118/45$ and $87/50$.

### Decisive controls and replay

- The verifier enumerates 7,500 degree-two rows of length four with starts 0, 3 and 5 at bases 3, 4, 5 and 7. For the first centered polynomial with coefficients $c_h$, the mean of two consecutive copies at base two is $c_0^2+2c_1c_2>c_0^2$ under normalized length. At base three the mean is $c_0^2$ despite collisions away from zero.
- It checks $b_0=2^{132}$ at $\sigma=1$, and $T_0=192$, $L\le13$, $A=10101$ with a test cutoff $H_A=2^{32}$. For integer $n=2^j x$ with $1\le x<2$ it brackets $\log n=j\log 2+\log x$ by the odd series for $\log y$ at $z=(y-1)/(y+1)$. Integrating the geometric series gives $2\sum_{l\ge0}z^{2l+1}/(2l+1)$, with tail after power 23 at most $2z^{25}/(25(1-z^2))$. Thus the ceilings are certified. At $b=4$ the lengths $1754,1755,1756$ give $M-m_0=-1,0,1$. At $N=4096$ the split is $1864+2104$. An unappended remainder of 240 is rejected.
- For the dyadic example use $r=3/4$, so $\gamma=\log(4/3)/\log 2$. At $N=10,k=3$ the tail $(3/4)^{12}$ exceeds $2^{-10}$. The verifier also checks the two exact discrepancies and the geometric Fourier bound at dyadic cutoffs $2^j$ for $0\le j\le24$.
- The live checks must reject a coarser grid, a changed coefficient, a claimed nontrivial-zero exclusion at base two and the short remainder. With `--check` a changed transcript byte must also fail before stdout. Only these finite identities and inequalities are certified. Neither a measure's tail hypothesis nor an infinite limit is certified by the computation.

From this directory, or with just the two linked files copied to an empty scratch directory, run

~~~sh
python -I -B verify.py
python -I -B -O verify.py
python -I -B verify.py --check expected.txt
python -I -B -O verify.py --check expected.txt
~~~

Each must exit zero with empty stderr and stdout byte-identical to `expected.txt`. The optional path after `--check` defaults to the sibling transcript.
