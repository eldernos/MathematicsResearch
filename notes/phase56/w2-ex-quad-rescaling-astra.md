# Quadratic binary digits under rescaling

**Paper proof.** Let \(S(N)\) count ones among the first \(N\) fractional binary digits of either \(\sqrt2\) or \(\varphi=(1+\sqrt5)/2\), and put \(c=\sqrt{8/\pi}\). Then

\[
 \limsup_{N\to\infty}\frac{S(N)-c\sqrt N}{N^{1/10}}
 \ \ge\ \frac{(40\sqrt3)^{-4/5}}{6c\,2^{3/5}}\ >\ \frac1{480}.
\]

The proof transfers the Phase 54 absolute defect into a signed excess of ordered pairs using the actual positive quadratic carries. The conclusion is unconditional. Under saturation, arbitrarily long runs of cuts sharing their first deficient column are necessary. On the continuous side, degree 12 is the first moment degree that separates the Wave I target of total mass \(17238/15625\) from convolution squares. One squared Chebyshev polynomial detects it. [Phase 54 endpoint estimate](../phase54/w1-q-quadratic-sol.md#2-binary-saturation-at-the-endpoint-exponent) · [Wave I proof and residual](w1-quad-discrete-dual-sol.md) · [Wave I review](r1-quadformal-review-grok.md) · [Exact replay](../../scripts/phase56_w2_ex_quad_astra.py)

## 1. An interval charge from the actual carries

**Paper proof.** Write \(y=\sqrt2-1\) or \(\varphi-1\). In \(y^2+By=1\), the coefficient \(B\) is respectively 2 or 1. Write \(a_i\) for its binary bits, \(E\) for their positive occupied positions, and \(r_n=\sum_{i+j=n}a_i a_j\) for ordered pairs. For an integer interval \(I=(l,u]\subset[0,N]\), put

\[
 V_I=\sum_{n\in I}r_n,\quad H_I=\sum_{n\in I}(2-r_n)_+,\quad
 \Lambda_I=\sum_{n\in I}|r_n-2|,\quad
 A_B(N)=(8+2B)S(N)+2B+5 .
\]

For every such interval,

\[
 V_I-2|I|\ \ge\ H_I-A_B(N),\qquad
 \Lambda_I\ \le\ 3(V_I-2|I|)+2A_B(N).                         \tag{1}
\]

Indeed \(T_n=\sum_{h\ge1}2^{-h}(r_{n+h}+Ba_{n+h})\) is positive, \(T_0=1\), and \(T_n=2T_{n-1}-r_n-Ba_n\) is integral. Positivity uses the infinitely many occupied positions of the irrational expansion. Since \(r_{n+h}\le S(n)+h\), one has \(T_n\le S(n)+B+2\). Put \(s_n=T_n-2\), \(e_n=\mathbf1_{\{T_n=1\}}\), \(d_n=(2-r_n)_+\). Where \(r_n\le1\) use the recurrence, and where \(r_n\ge2\) use \(s_n\ge-e_n\). Together these give

\[
 s_n\ge d_n-2e_{n-1}-e_n-Ba_n,\qquad
 r_n-2=2s_{n-1}-s_n-Ba_n .
\]

For \(n>0\), an odd \(T_n\) requires \(a_n=1\) or an occupied diagonal \(n=2i\). Thus \(\sum_{n=0}^{N}e_n\le1+2S(N)\). Summing the second identity costs the boundary \(2(s_l-s_u)\ge-2(S(N)+B+1)\). Inserting the first inequality gives (1), since \(\Lambda_I=V_I-2|I|+2H_I\).

### A finite stability inequality and the one-count overshoot

Write \(V(N),\Lambda(N)\) for the initial interval and let
\(D(N)=\max_{0\le j\le N}(S(j)-c\sqrt j)_+\). Then

\[
 \Lambda(N)\le 6c\sqrt N\,D(N)+3D(N)^2+2A_B(N).                \tag{2}
\]

To prove this, dominate the counting distribution function up to \(N\) by \(c\sqrt t+D(N)\) for real \(0\le t\le N\), using \(S(\lfloor t\rfloor)\). The comparison measure has an atom \(D(N)\) at zero and density \(c/(2\sqrt t)\). Cumulative domination increases the integral of every nonnegative decreasing test, by integration over its level sets. Apply it in each coordinate to \(\mathbf1_{\{x+y\le N\}}\). The density paired with itself has mass \(\pi c^2N/4=2N\) on the triangle, by the beta integral. Hence \(V(N)\le 2N+2c\sqrt N D(N)+D(N)^2\), and (1) gives (2). This quantifies the earlier qualitative implication from an Abel upper envelope to saturation. [Phase 51 cross-scale and carry argument](../phase51/w1-a1-quadratics-extremal-sol.md#a3-cross-scale-and-carry-constraints)

Suppose \(S(n)\le c\sqrt n+K n^{1/10}\) eventually for some \(K>0\). One constant absorbs the finite initial segment, giving \(D(N)\le K N^{1/10}+O(1)\). Thus (2) implies saturation \(\Lambda(N)=o(N)\) and
\(\limsup \Lambda(N)/N^{3/5}\le6cK\). Phase 54 proves that under exactly that saturation assumption, \(\Lambda(2X)\ge (40\sqrt3)^{-4/5}X^{3/5}\) for infinitely many \(X\). Substitution gives the claimed lower bound for \(K\). Taking all possible eventual envelopes proves the headline, including when the normalized overshoot is unbounded. The rational simplification uses \(40\sqrt3<70\), \(70^4<30^5\), \(2^{3/5}<8/5\), and \(c<5/3\) (from \(\pi>157/50>72/25\), checked in the verifier). The \(N^{1/10}\) conclusion concerns the limsup and the two original one-counts. [Phase 54, inequality (4)](../phase54/w1-q-quadratic-sol.md#2-binary-saturation-at-the-endpoint-exponent)

### A sufficient packing threshold for the liminf

**Conditional · Paper proof.** Write \(M=\liminf S(N)/\sqrt N\) and work along a subsequence tending to finite \(M\). Suppose that for every fixed \(0<a<b<1\), the number of **distinct** \(n\in(aN,bN]\) with \(r_n\le1\) has lower limit after division by \(N\) at least \(\theta(b-a)\) on this subsequence. Then

\[
 M\ \ge\ \sqrt{2(1+\theta)\beta_2}.
\]

Here \(\beta_2\) is the infimum of \(\mu([0,1])^2\) over positive measures on \([0,1]\) with \(\mu*\mu\ge dt|_{[0,1]}\). Columns with \(r_n=1\) require an occupied diagonal, so \(H_I\ge2\#\{n\in I:r_n\le1\}-S(N)\). Formula (1) gives a lower pair density \(2(1+\theta)\) on each fixed interval. Pass to a weak limit of \(N^{-1/2}\sum_{i\in E,\,i\le N}\delta_{i/N}\). Its convolution dominates \(2(1+\theta)\,dt\) on \([0,1]\) by testing closed subintervals and exhausting open intervals from inside. Scaling the limit measure proves the assertion. **Conditional · Paper proof with Finite certificate** (using Phase 55's finite certificate \(\beta_2>585561/500000\), zero Ridout): a sufficient rational choice is \(\theta=9/100\), since \((109/100)(585561/500000)>4/\pi\), which puts \(M\) strictly above \(c\). [Phase 55 certified value](../phase55/w2-hail-engine-sol.md#quadratic-convolution)

**External input.** The same sufficient threshold applies to either complementary digit orientation upon using the Phase 51 Ridout argument. For \(B<0\), the tails are bounded below by \(-|B|\), and Phase 51 shows that the number of nonpositive tails along every sequence with \(S(N)=o(N)\) is \(o(N)\) (each nonpositive tail contributes \(O_B(1)\), and a tail equal to \(1\) is an odd integer tail requiring an occupied digit or diagonal). Thus \(\sum_{n\le N}(2-T_n)_+=o(N)\). Replace the errors \(e_n\) above by \((2-T_n)_+\) and \(B\) in the loss terms by \(\max(B,0)\). The boundary is \(O_B(S(N)+1)\), so \(V_I-2|I|\ge H_I-o(N)\) uniformly along the subsequence. This extends the conditional liminf transfer. The polynomial-size error in (2) was proved for the two positive orientations. [Phase 51 signed-tail positivity](../phase51/w1-a1-quadratics-extremal-sol.md) · [Bugeaud, Theorem E.8 and its base-power consequence](https://staff.dc.uba.ar/becher/aa/Bugeaud2012.pdf#page=266)

## 2. Repeated first holes at genuine quadratic cuts

**Conditional · Paper proof.** Suppose \(\Lambda(N)=o(N)\) in either positive orientation. For every fixed \(L\), a density-one set of starting cuts \(m\) has the **same first missing mixed column** at \(m,m+1,\ldots,m+L\). This column has \(r_n\le1\) and belongs to the tightened Wave I window at each of the cuts.

At cut \(m\) the mixed pairs have endpoints \(i\le m<j\le2m\). Write \(f_m(h)\) for their number at \(i+j=2m+h\), \(h\ge1\), and \(W_m=\sum_{h\ge1}2^{-h}f_m(h)\). Call a step regular if

\[
 a_{m+1}=a_{2m+1}=a_{2m+2}=0,\qquad r_{2m+1}=r_{2m+2}=2 .
\]

The endpoint sets are unchanged at a regular step. Both leading columns have one mixed pair, since a far pair and a pair with both endpoints above \(m\) are impossible there. Hence \(f_{m+1}(h)=f_m(h+2)\), \(W_{m+1}=4W_m-3\), and the first missing absolute column is unchanged. The exact carry obeys \(T_{2m+2}=4T_{2m}-6\), so a clean cut \(T_{2m}=2\) stays clean. In the signed norm identity put \(z_m=\{2^m y\}\) and \(D_m=B+2\lfloor2^my\rfloor/2^m\). At a regular step \(D_m\) is fixed, \(z_m\) doubles and \(z_{2m}\) quadruples. Both

\[
 4^{-m}2(1-W_m),\qquad 4^{-m}(z_m^2+D_m z_{2m})
\]

are constant along the run. Each step transports the **same** norm equality. [Signed cut identity](../phase55/w2-ex-q-conv-exchange-astra.md#3-a-missing-reflected-fiber-at-almost-every-saturated-positive-orientation-cut)

There are \(O(S(2Y+2)+\Lambda(2Y+2))\) irregular steps through \(Y\), by charging the failed conditions individually. Phase 55 gives density-one clean cuts under saturation, and the Abel profile \(S(n)\sim c\sqrt n\) makes the next occupied gap \(g_n=o(n)\) uniformly at large \(n\). Wave I therefore gives a full defect in the tightened window on every sufficiently large clean cut. Earlier occupied mixed columns have \(r\ge2\), and the first missing fiber within that window admits at most its diagonal by the Wave I endpoint exclusion. Deleting the starting cuts with an irregular step in the next \(L\) positions proves the assertion. In fact, on \(X\le m\le2X\) it works for any integer \(1\le L_X\le X\) with
\[
 L_X\big(S(6X+2)+\Lambda(6X+2)+1\big)=o(X).
\]
Such lengths can tend to infinity. Conversely \(n-2m\le g_{2m}=o(X)\) throughout this annulus at eligible cuts, so any single charged column has \(o(X)\) preimages. The number of distinct charged columns on each such annulus tends to infinity. These estimates leave room between diverging local multiplicity and a sublinear maximum. [Tightened hole and its charge interval](w1-quad-discrete-dual-sol.md#a-full-defect-in-a-tighter-window)

**Paper proof.** The literal Wave I supports contain a run of \(k=4t\) ones ending at \(15t\). Any support containing a run of \(k\) ones through position \(X\) has \(\Lambda(2X)\ge k^2-2(2k-1)\), since the \(k^2\) ordered pairs occupy just \(2k-1\) columns. Consequently literal copies with unbounded \(t\) at the original proportional scales cannot coexist with saturation, even if further ones are added. For translated copies saturation requires \(k=o(\sqrt X)\). The transport calculation explains why enforcing the norm again at every regular cut inside a copy supplies just one equality. Existence of a saturated quadratic expansion or of arbitrarily large translated exact templates in it remains open.

## 3. A sharp loss of information in the rescaled measures

**Paper proof.** In the normalization \(\mu_N=(2N)^{-1/2}\sum_{i\in E,\,i\le N}\delta_{i/N}\), the restriction of \(\mu_N*\mu_N\) to \([0,1]\) has masses \(r_j/(2N)\) at \(j/N\). Its difference from the uniform grid has total variation norm exactly \(\Lambda(N)/(2N)\), using the mass of the variation measure. Replacing one deficient column by the reference value costs \(d_j/(2N)\le1/N\). Against a continuous test \(f\), comparison with Lebesgue measure additionally costs at most its modulus of continuity at \(1/N\), after multiplying the variation error by \(\|f\|_\infty\). Multiple cuts pointing to the same column incur that column's cost once.

There is a single infinite binary support with this same Abel weak limit, an empty first mixed and full column \(2m+1\) at **every** cut, and \(\Lambda(N)/N\to4\), the largest possible limit for this profile. For \(k\ge1\), put

\[
 q_k=2^{1+\lfloor\log_4 k\rfloor},\qquad
 E=\left\{q_k\left\lceil\frac{\pi k^2}{8q_k}\right\rceil:k\ge1\right\}.
\]

The rounding error is \(O(\sqrt k)\) while successive unrounded positions differ by order \(k\). The entries are eventually strictly increasing and \(S(N)=c\sqrt N+O(1)\), with \(S(N)\le c\sqrt N\) for every \(N\). Thus the empirical measures converge to \(dt/\sqrt{\pi t}\) on \((0,1]\), of squared mass \(4/\pi\). Their convolution on \((0,1)\) has density 1. It has no atom at either endpoint, so \(V(N)/N\to2\). Every position is even. For every fixed power of two \(q\), all but finitely many positions are multiples of \(q\), and sums involving an exceptional position occupy \(O_q(\sqrt N)\) columns through \(N\). Hence the sumset has upper density at most \(1/q\) for every \(q\), giving density zero. It follows that \(H_{(0,N]}=2N-o(N)\) and \(\Lambda(N)=4N+o(N)\). Conversely \(\Lambda(N)\le V(N)+2N\) for all supports, proving sharpness. This is an unrestricted binary control. It violates the quadratic carry charge (2) despite having \(D(N)=0\). Density of cuts with a hole, density of distinct holes, and total variation are thus three different observations.

## 4. The first separating moment degree

**Paper proof with Finite certificate.** Let \(\sigma=dt|_{[0,1]}\). Use the Wave I residual \(\rho\) with three atoms of total mass \(M-1\), \(M=17238/15625\). In the order of its defining packet the locations are \((1402085,1211307,1138774)/10^6\) and the relative weights are \((386914,373058,240028)/10^6\). Normalize \(\nu=(\sigma+\rho)/M\) and set \(b_k=\int(s-1)^k\,d\nu(s)\). If \(\nu\) is the square of a probability law on \([0,1]\), let \(m_k\) be its root moments in the variable \(2x-1\). The sum of two independent centered root variables is \(2(s-1)\). Thus their only possible moments are \(m_0=1\) and

\[
 m_k=2^{k-1}b_k-\frac12\sum_{j=1}^{k-1}{k\choose j}m_jm_{k-j}.             \tag{3}
\]

Through degree 11 both \(6\)-by-\(6\) matrices \((m_{i+j}\pm m_{i+j+1})_{0\le i,j\le5}\) have strictly positive Schur pivots. Their positive forms give a self-adjoint compression of multiplication by the centered coordinate to polynomials of degree at most five, with spectrum in \((-1,1)\). Its spectral measure at the constant polynomial realizes the moments through degree 11, hence a quadrature with at most six nodes supplies the convolution match. The Wave I note gives the even and odd moment identities separately. The actual reconstructed mean in the original coordinate is \(1232164877191873/4309500000000000<1/3\), while the normalized truncated Abel root has mean \(1/3\). The low-degree agreement is a truncated positive moment representation of these residual data. It already differs from Abel in degree one. [Wave I degree obstruction](w1-quad-discrete-dual-sol.md#3-the-minus-sign-dual-and-its-low-degree-obstruction)

Let \(\ell(x^k)=m_k\), and \(T_6(x)=32x^6-48x^4+18x^2-1\). Applying (3) at degree 12 gives

\[
 \left\lfloor10^8\,\ell(T_6^2)\right\rfloor=-865878106 .
\]

Every positive root would give \(\ell(T_6^2)\ge0\). This proves minimality of 12 for separation by the normalized sum moments of this residual, even allowing nonlinear tests of those moments. The verifier independently centers the raw root moments and evaluates \((1+T_{12})/2=T_6^2\).

The separation persists on a closed 12-dimensional box. Perturb each \(b_k,\ 1\le k\le12\), by at most \(r=2^{-34}\), keeping \(b_0=1\). With \(e_0=0\) compute

\[
 e_k=2^{k-1}r+\tfrac12\sum_{j=1}^{k-1}{k\choose j}
          (2|m_j|e_{k-j}+e_je_{k-j}).
\]

The triangle inequality in (3), using symmetry of the binomial weights, gives \(|\Delta m_k|\le e_k\). Multiplying by the absolute monomial coefficients of \(T_6^2\) gives a uniform upper bound for the perturbed evaluation of at most \(-786408/10^6\). This excludes a continuum of candidate moment vectors by exact rational arithmetic.

### A four-copy polynomial separating this residual

**Paper proof with Finite certificate.** Regard \(P(b)=\ell(T_6^2)\) from (3) as a polynomial in the 12 moment coordinates, and let \(w\) denote the witness vector. Write \(P=\sum_\alpha p_\alpha b^\alpha\). The checker expands its 160 monomials and obtains

\[
 K=\tfrac12\sum_\alpha |p_\alpha|\,|\alpha|(|\alpha|-1)
     =45835121387307500 .
\]

On the unit moment cube, Taylor's formula along a segment gives
\(P(b)\le P(w)+\nabla P(w)\cdot(b-w)+K\sum_j(b_j-w_j)^2\). Indeed each monomial's directional second derivative is bounded by \(|\alpha|(|\alpha|-1)\|b-w\|_\infty^2\) there. Write \(v_j(s)=(s-1)^j-w_j\). The symmetric polynomial

\[
 F(s,t)=P(w)+\tfrac12\sum_{j=1}^{12}\partial_jP(w)(v_j(s)+v_j(t))
                  +K\sum_{j=1}^{12}v_j(s)v_j(t)
\]

has bidegree at most \((12,12)\). For every probability convolution square its integral against \(\nu^{\otimes2}\) is the Taylor upper bound, hence at least \(P(b)\ge0\). Its integral on the witness equals \(P(w)<0\). Scaling from a probability multiplies the integral by the square of the mass. This gives minimum degree 12 also for four-copy polynomials certified **after integration**. The proof uses independence and moment inversion. A pointwise corrected Gram decomposition for this \(F\), and uniform negativity for all residuals at any BA-256 target, remain open.

## 5. An exact Hail search beyond the shell dictionary

**Paper proof.** The following moment tests are complete in increasing degree for strict exclusions \(B<\beta_2\). This gives an alternative to refining the 32-shell Fourier partition. For a proposed squared mass bound \(B>1\), use coordinates
\(u\in[1/B,1]\) and \(b_1,\ldots,b_d\in[-1,1]\), with \(b_0=1\). Here \(u\) is reciprocal total mass. Set \(h_k=b_k-u(-1)^k/(k+1)\), the moments of the normalized residual in variable \(s-1\), with mass \(h_0=1-u\). Reconstruct \(m\) from (3).

1. For both moment lists \(h,m\), require nonnegative evaluations on \((1+x)^i(1-x)^j\) for \(i,j\ge0,\ i+j\le d\). Add the squares \(T_i(x)^2\) for \(2i\le d\), including the separating \(i=6\) row. All coefficients are integers. The degree-12 witness box above is a verified pruning test.
2. Use rational closed boxes. Enclose (3) and each test by interval arithmetic, using the sign of its coefficient. Discard only when a test's upper endpoint is strictly negative. A deterministic subdivision cycles through all coordinates and bisects each interval. A proof certificate consists of the binary cover tree with a test ID at each excluded leaf, replaying strict signs on the entire closed box. A resource cap reports surviving boxes.
3. Start at \(d=12,\ B=2343/2000\) (the earlier stalled \(1.1715\) target), then try \(d=16,24\). For a completeness search run \((d,\text{maximum subdivision depth})\) on increasing diagonals, so every finite pair is included. No full cover at this proposed bound is reported here. [Phase 55 Hail run and its 15 unresolved leaves](../phase55/w2-hail-engine-sol.md#quadratic-convolution)

For completeness, at every true solution \(m\) represents the normalized root and \(h\) represents the nonnegative residual, so each test is necessary. If all finite-degree relaxations survive, compactness and a diagonal subsequence give compatible infinite \(u,b,h,m\). For either list let \(\ell\) be its moment functional and set \(z=(1+x)/2\). All weights \({n\choose i}\ell(z^i(1-z)^{n-i})\) are nonnegative with sum \(\ell(1)\). Put those weights at \(i/n\). Their \(k\)-th moments tend to \(\ell(z^k)\), since the binomial Bernstein polynomial of \(z^k\) has degree at most \(k\) and its coefficients tend to those of \(z^k\) (expand ordinary powers in falling factorials). A weakly convergent subsequence realizes every moment, including when \(\ell(1)=0\). Map back to \([-1,1]\) and then undo each centering. The root square has the target moments by (3), and the target equals \(u\sigma\) plus the positive residual by the definition of \(h\). Polynomial approximation on \([0,2]\) gives equality of measures. Dividing the root by \(\sqrt u\) yields a feasible measure of squared mass \(1/u\le B\).

Thus for \(B<\beta_2\) some finite degree is infeasible. At that degree the minimum of the finitely many test functions is strictly negative throughout a compact box, with a uniform negative upper bound. Rational interval enclosures of fixed polynomial expressions converge uniformly as box widths shrink, yielding a finite strict-sign cover. The argument gives termination in this strict regime and no practical depth bound.

## Evidence and replay

**Finite certificate.** The verifier checks every one of the 131328 nonempty integer intervals through 512 separately for each original root, the Wave I model at \(t=2,7,23\), and the rounded Abel control through 65536. The control has 407 occupied positions, 10766 occupied sum columns and absolute defect 217835. The six-by-six localizers, the separating polynomial, its local error bound and its Taylor bound use exact integers and fractions. A direct four-copy sum reproduces the Taylor expression for two endpoint controls and an unequal two-atom root. The AST check exercises nine forbidden-source mutations. From the repository root run

~~~sh
python -I -B scripts/phase56_w2_ex_quad_astra.py
python -I -B -O scripts/phase56_w2_ex_quad_astra.py
~~~

At base revision 12f22054afed354b832fb07b5944111a8ea523c9, the Windows CPython 3.13.13 and Hail Linux x86-64 CPython 3.14.4 replays all exited 0 with empty stderr and identical 666-byte LF stdout. Hail ran the authenticated source from an anonymous memory file. The verifier is self-contained.

- Verifier SHA-256 7925814e72d982e1aa99bc1423abff807218e75828abfde889d5d6fde1af4599
- Stdout SHA-256 7eca0b4a51441b6b1cb4cb84a4abfdaa6fac78e549573afd82d8e53a9d81946e
- Empty stderr SHA-256 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855

**Open.** For the actual roots, a lower bound of positive interval density for distinct deficient columns, a strengthened defect exponent above \(3/5\), and an unconditional liminf above \(\sqrt{8/\pi}\) remain open. The continuous upper bound \(4/\pi\) and the certified lower bound \(585561/500000\) leave a gap. This lane is a paper proof and exact finite replay with author self-review. Cross-model review is not independent human peer review.
