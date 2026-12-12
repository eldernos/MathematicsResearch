# Phase 51 Wave I · C1, C2 and C5 · Fresh-prime digits and Fourier twists for logarithms

**Paper proof.** A second \(p\)-adic digit at any sufficiently large fresh prime distinguishes the actual Taylor heads for \(\ln 2\) from each fixed nonzero rational translate in BA-221. The congruence is on the unreduced numerator. Its solutions still project to a translated grid of real fractional parts. On a whole fresh-prime block, averaging over the prime character gives cancellation in mean square and makes the signed Phase 50 statistic positive for a proportion tending to one of the twists. The actual Taylor phase corresponds to one designated twist, whose cancellation remains **Open**. The fresh-prime calculation and the mean-square estimate transfer to ternary \(\ln 2\).

Base checkpoint e1c35de9375dceb15171bb92bacfbbf40539c2d4. Revised after cross-provider adversarial review [`R1-DEC1-Sonnet`](r1-dec1-labs-log2-review-sonnet.md) (Major M1 and minor wording/scope fixes applied). The results below are paper proofs unless another evidence label is given. GF-462 is prior **Lean-supported paper proof**, with its kernel scope specified in the atlas. This lane contributes a **Finite certificate** in the companion script and has no new **Kernel-verified** results. No benchmark status change follows. Cross-model review is not independent human peer review. [Phase 50 numerator note](../phase50/w1-a1-log2-numerator-sol.md) · [Review](../phase50/r-a1-log2-numerator-review-sonnet.md) · [Phase 50 transfer](../phase50/w1-e-discovery-transfer-neon.md) · [BA-219, BA-221 and BA-226](../../docs/atlas/barriers.toml)

## 1. A fresh-prime digit that detects the rational translation

Let \(x=\ln 2\), \(D_k=\operatorname{lcm}(1,\ldots,k)\), \(R_k=\sum_{j=1}^k2^{k-j}/j\), \(A_k=D_kR_k\), and \(t_k=2^kx-R_k\). Thus \(R_0=0\), \(R_{k+1}=2R_k+1/(k+1)\), and \(0<t_k<1/(k+1)\). Congruences for rationals with denominator prime to \(p\) are in \(\mathbb Z_{(p)}\).

**Theorem 1 (Paper proof).** For an odd prime \(p\) and \(k=p+s\) with \(0\le s<p\), put \(q_p(2)=(2^{p-1}-1)/p\) and \(X_s=2^{-s}R_s\). Then
\[
R_k-\frac{2^{k-p}}p\equiv 2^k q_p(2)+2^{k-1}X_s\pmod p.
\]
Equivalently, with \(C_{k,p}\) any integer representing the right side,
\[
A_k\equiv (D_k/p)2^{k-p}+D_k C_{k,p}\pmod {p^2}.
\]
The old pole tag \(pR_k\bmod p\) survives every fixed rational translation at all sufficiently large primes. In contrast, the displayed congruence fails for every nonzero fixed rational translation \(R_k+2^kq\) at all sufficiently large fresh primes. In fact, its defect is \(2^kq\bmod p\) after subtracting the pole. Taking just \(k=p+1\) gives an infinite cofinal family of even orders that fixes the BA-221 translation.

For the proof, expand the binomial and use \((-1)^{j-1}\binom pj/p\equiv 1/j\pmod p\) to obtain
\[
\sum_{j=1}^{p-1}\frac{z^j}{j}\equiv \frac{1-z^p-(1-z)^p}{p}\pmod p
\qquad(z\in\mathbb Z_{(p)}).
\]
At \(z=1/2\) this is \(q_p(2)/2^{p-1}\equiv q_p(2)\). The term \(j=p\) is the only pole. In the terms \(j=p+i\) with \(1\le i\le s\), reduce \(p+i\) to \(i\) and \(2^{-p}\) to \(1/2\). Finally \(v_p(D_k)=1\), giving the integral lift. For a fixed \(q\ne0\), every prime outside its numerator and denominator makes the defect a unit. The earlier checks at \(R_{p-1}\) and of the first pole digit appear in [Phase 48 §2](../phase48/w1-d-log2-location-sonnet.md). The lifted digit and its translation test are the points used here.

**Real projection and BA-219 test (Paper proof).** At fixed \(k\), let \(P\) be the product of all odd primes in \((k/2,k]\) and \(M=D_k/P\). The lifted congruences together say \(A'\equiv A_k\bmod P^2\), with \((P,M)=1\). Consequently their possible real fractional parts are exactly
\[
\left\{\left\{\frac{A_k}{D_k}+\frac{j}{M}\right\}:0\le j<M\right\}.
\]
Indeed, \(P^2/D_k=P/M\), a generator of the same additive subgroup as \(1/M\). Since \(M\) contains the maximal power of \(2\) up to \(k\), this grid meets both \([1/32,1/4)\) and \([1/3,2/3]\) for all sufficiently large \(k\). The phase \(A_k\bmod D_k\) by itself does not determine \(A_k\bmod p^2\). One must keep the integer part when applying the extra digit.

For the single fresh prime \(k=p+1\), even the two real tail bounds can be imposed on a free center \(A'/D_k\) of the BA-219 witness \(y\). The admissible real interval for \(A'/D_k\) is \(2^ky-W_k\), where \(W_k\) is the intersection in BA-221, of width \(2/[(k+1)(k+2)(k+3)]\). The spacing \(p^2/D_k\) is smaller for all sufficiently large \(p\). To see this, the largest powers of any six fixed distinct primes up to \(k\) have product \(\gg k^6\) and divide \(D_k\). The resulting head has fractional part \(>1/4\) for late indices of the \(\{1,2\}\)-tail, since the phase of \(y\) is at least \(1/3\) and the positive tail tends to zero. This tests the extra digit and both real inequalities jointly at the same index. An unbounded BA-221 chain plus the extra digit at cofinally many \(p+1\) would instead force \(q=0\). A BA-219 witness chosen outside the countable translate coset already fails the unbounded chain, and the matching centers just constructed are pointwise. The simultaneous all-prime grid assertion imposes congruences only, so it does not give simultaneous fits to all the narrow real windows.

## 2. Exponential, Machin and widely separated orders

**Anchored nonlinear test (Paper proof).** For \(X_k=2^{-k}R_k\) and \(P_m(z)=\sum_{j=0}^m z^j/j!\), the measured exponential residual obeys
\[
0\le 2^{k-1}(2-P_m(X_k))-2^k(1-\exp(-2^{-k}t_k))
\le \frac{3\cdot 2^{k-1}}{(m+1)!}.
\]
The second term in the difference lies in \([t_k-2^{-k-1}t_k^2,t_k]\). Both estimates follow from \(0\le X_k<1\), the Taylor tail bounded by \(3/(m+1)!\) on \([0,1]\), and the integral bounds \(w-w^2/2\le1-e^{-w}\le w\) for \(w\ge0\). This exhibits the scale of the nonlinear information before computing any numerator remainder. With \(m=k+4\), the unscaled residual tends to zero. For an admitted translate the corresponding unscaled residual tends to \(2(1-e^q)\). For free BA-219 centers scaled back by \(2^{-k}\) the limit is \(2-e^y\ne0\). These failures use the fixed right side 2. A test with the right side translated to \(e^y\) again measures the real approximation error of the corresponding center. The small bound on the anchored scaled residual is an estimate on \(t_k\) and supplies no location inequality for \(A_k\bmod D_k\).

For \(k=2^a\), the summand \(2^{-k}/k\) in \(X_k\) has uniquely smallest \(2\)-adic valuation, \(-k-a\). For \(m\ge1\), each successive term \(X_k^j/j!\) strictly decreases in valuation, so
\[
v_2(2-P_m(X_k))=-m(k+a)-v_2(m!).
\]
This is the exact exponent of 2 in the reduced denominator with a minus sign; the full reduced denominator also carries an odd factor dividing \(\operatorname{lcm}(1,\ldots,k)^m m!\), so the true denominator spacing is smaller still. Even on this subsequence the rational Taylor residual is far above the \(2\)-part bound \(2^{-m(k+a)-v_2(m!)}\) (and a fortiori far above the full reduced-denominator spacing) when \(m=k+4\), since the residual is at least \(2^{-k}t_k\) with \(0<2^{-k}t_k<1\). A small residual in real absolute value does not force it to vanish by denominator clearance.

**External input.** Hermite–Lindemann strengthens the rational-translate check to \(e^q\) transcendental for nonzero rational \(q\). In particular, changing the prescribed rational value of the exponential cannot absorb such a translation. The argument with the fixed value 2 uses only real injectivity of the exponential. [Evertse, *Transcendence results*, Corollary 4.10(i)](https://pub.math.leidenuniv.nl/~evertsejh/dio14-4.pdf#page=5)

**Multiplicative identities (Paper proof).** The identity \(x=2\ln(4/3)+\ln(9/8)\) gives the dyadic head
\[
M_n=2\sum_{j=1}^n\frac{4^{-j}}j+\sum_{j=1}^n\frac{(-1)^{j-1}8^{-j}}j.
\]
The alternating tail is bounded by \(8^{-n-1}/(n+1)\). Multiplying the first tail by \(n4^n\) and applying dominated convergence to its geometric weights gives \(n4^n(x-M_n)\to 2/3\). The corresponding limit for \(X_{2n}\) is \(1/2\). Hence \(n4^n(X_{2n}-M_n)\to 1/6\), giving an eventually positive cross difference on the same dyadic scale. For each prime \(n<p\le 2n\), the head \(M_n\) is \(p\)-integral. Its comparison with \(X_{2n}\) retains the binary pole, while the two real phases approach each other modulo 1.

Every multiplicative identity among positive rational arguments, including simultaneous identities for 2, 3 and 5, survives \(L_q(a)=\ln a+qv_2(a)\), since \(v_2\) is additive on products. The anchored Taylor coefficients for the fixed arguments remove that freedom. With \(M_n\) fixed, translating \(X_{2n}\) adds \(q\) to the unscaled cross difference, and free BA-219 centers converge to \(y\ne x\). Allowing the second center to follow the translate preserves the cross difference. Thus fixed arguments and fixed coefficients distinguish the two models, whereas the resulting close real comparison does not bound either fractional part.

**Widely separated Taylor and Legendre orders (Paper proof).** Write \(z_m=V_m/U_m\) as in the Phase 50 note, and \(\Gamma_{k,m}=2^kz_m-R_k\). For \(\ell>k\) and \(m'>m\) the two differences are
\[
\begin{aligned}
\Gamma_{\ell,m}-2^{\ell-k}\Gamma_{k,m}
  &=-\sum_{j=k+1}^{\ell}2^{\ell-j}/j,\\
\Gamma_{k,m'}-\Gamma_{k,m}
  &=2^k\sum_{j=m+1}^{m'}\frac{2}{jU_jU_{j-1}} .
\end{aligned}
\]
The first eliminates the common Legendre center and the second uses the telescoped determinant. Neither difference depends on the reference value \(\Gamma_{k,m}\). Moving both columns by \(q\) preserves both comparisons at arbitrary separations. Requiring the exact Legendre increments between rational centers along one connected unbounded chain would force every center on that chain to be \(z_m+q\) for one rational \(q\), since their deviations from \(z_m\) agree at the ends of every edge. A BA-219 witness chosen outside \(x+\mathbb Q\) consequently fails that chain. Fixing the Legendre integral imposes the stronger guard with defect \(qU_m\) in the shifted error. With this guard the limit must equal \(x\), since \(z_m\to x\).

The binomial formula makes every \(U_m\) odd. In \(V_m=2\sum_{j=1}^m U_{j-1}U_{m-j}/j\), the unique index with the largest \(v_2(j)\) is \(j=2^{\lfloor\log_2m\rfloor}\). It follows that \(v_2(z_m)=1-\lfloor\log_2m\rfloor\) for every \(m\ge1\). This proves the pattern computed in Phase 48. Under a fixed rational translation this valuation and every fixed number of low digits of \(2^{\lfloor\log_2m\rfloor-1}z_m\) are eventually unchanged. A growing congruence on that normalized unit would have to reach beyond \(\lfloor\log_2m\rfloor-1+v_2(q)\) to detect \(q\). BA-219 free centers can be given the same valuation by using large odd denominators and an odd numerator after multiplying by \(2^{\lfloor\log_2m\rfloor-1}\). Those grids can be made arbitrarily fine in any real interval. The fixed quotient integral distinguishes the BA-219 model, whereas the bare valuation does not order the real phase.

## 3. One series converging in two completions

**Theorem 2 (Paper proof).** The same rational heads \(S_m=\frac12\sum_{j=1}^m (3/4)^j/j\) converge to \(\ln 2\) in \(\mathbb R\) and to \(\lambda_3=-\frac12\log_3(1-3/4)\) in \(\mathbb Q_3\), where \(\log_3(1-z)=-\sum_{j\ge1}z^j/j\) on \(3\mathbb Z_3\). Put \(L=m+1\). The real error is between \((3/4)^L/(2L)\) and \(2(3/4)^L/L\). The local error satisfies
\[
v_3(\lambda_3-S_m)\ \ge\ \gamma_m=L-\lfloor\log_3 L\rfloor .
\]
The real bounds follow from the first term and a geometric majorant. For the local bound, \(j-v_3(j)\ge j-\lfloor\log_3j\rfloor\), whose right side is nondecreasing. Fixing either limit rejects a nonzero BA-221 translation with \(S_m+q\), and fixing the local target preserves convergence only for \(q=0\).

The two error bounds, even imposed jointly on a fixed denominator grid, permit BA-219-style free centers. Let \(D_m^{(3)}\) be \(D_m\) with its power of 3 removed. All \(S_m\) lie in \((2\cdot4^m D_m^{(3)})^{-1}\mathbb Z\). In this grid the centers congruent to \(S_m\bmod 3^{\gamma_m}\) have real spacing \(3^{\gamma_m}/(2\cdot4^m D_m^{(3)})\). The width of the stipulated real error interval divided by that spacing is \((3/4)D_m^{(3)}3^{\lfloor\log_3 L\rfloor}/L\), which tends to infinity. Hence the free centers exist for every real \(y\), including BA-219's avoider. This test uses the two bounds and the denominator grid. The specified series forces the actual real limit.

At native scale \(4^m\), the real error of this second series grows on the order of \(3^m/m\). Increasing its order improves the real error but does not impose a phase constraint from the two bounds above. For the proposed \(2\)-adic logarithm of \(1+2^u\), \(u\ge1\), the series in \(2^u\) converges \(2\)-adically and diverges over \(\mathbb R\). The identity using \(-\log(1-2^u/(1+2^u))\) gives a common series with odd denominator base \(1+2^u\). Its rational arguments differ from those of the binary head. The rational binary heads \(X_k\) themselves do not converge \(2\)-adically, since \(v_2(X_k-X_{k-1})=-k-v_2(k)\). An equality of local logarithms at fixed rational arguments would need an additional comparison to the binary real phase.

## 4. Fourier cancellation averaged over prime twists

Put \(e(t)=\exp(2\pi i t)\). For an odd prime \(p>3\), use \(I_p=[(p+1)/2,p-1]\cap\mathbb Z\), or any nonempty consecutive subblock \(I\subseteq I_p\), and \(B=|I|\). For \(n\in I\) write \(a_n=2^{2n-p}\bmod p\) in \([1,p-1]\) and \(U_n^{(p)}=R_{2n}-a_n/p\). This pole-free term has denominator dividing \(D_{2p-2}/p\). Define
\[
Z_h(t)=\frac1B\sum_{n\in I} e(h U_n^{(p)})\,e(ht a_n/p),\qquad t\in\mathbb Z/p.
\]
The actual anchored average is \(Z_h(1)\). For \(t\ne0\) these are cyclotomic conjugate phase averages above the prime-free field. With \(D=D_{2p-2}\), choose the automorphism exponent \(u\equiv1\bmod D/p\), \(u\equiv t\bmod p\). Equivalently, all twists, including \(t=0\), have the same base-4 phases on \(I\) as adding \(q=(t-1)/(p2^p)\) to the real and translating the heads by \(4^nq\).

**Theorem 3 (Paper proof).** For \(p\nmid h\), put \(d=\operatorname{ord}_p(4)\). Then
\[
\frac1p\sum_{t=0}^{p-1}|Z_h(t)|^2
=\frac1{B^2}\sum_{a\bmod p}\left|\sum_{\substack{n\in I\\a_n=a}}e(h U_n^{(p)})\right|^2
\le \frac{\lceil B/d\rceil}{B}.
\]
Indeed, finite additive-character orthogonality eliminates pairs with different tags. The remaining pairs have \(n\equiv n'\pmod d\). The maximum class size is \(\lceil B/d\rceil\). Also \(4^d\ge p+1\). Thus for \(B\to\infty\) and \(p\to\infty\) the mean square tends to zero, including on whole blocks and when restricted to nonzero twists with normalization \(1/(p-1)\). For \(B\le d\) the all-twist mean square is exactly \(1/B\). The average over all twists of \(Z_h(t)\) is zero because every \(a_n\ne0\).

On each residue class modulo \(d\) the prime character is constant. Classwise cancellation thus requires a bound on the pole-free phase sum on that class. There is exact nonvanishing in the case of a singleton tag class, in particular for \(B\le d\). In the field \(\mathbb Q(e(1/(D/p)))\), the polynomial whose coefficient of \(X^a\) is the class sum for \(ha_n\equiv a\pmod p\) has zero constant term and a nonzero coefficient from the singleton. It has degree at most \(p-1\). The minimal polynomial of \(e(1/p)\) over this field is \(1+X+\cdots+X^{p-1}\), since the CRT gives \(p-1\) distinct conjugates. A nonzero polynomial of this degree with zero constant term cannot vanish there. It follows that \(Z_h(1)\ne0\), a conclusion about nonvanishing with no cancellation upper bound.

Use the Phase 50 coefficients \(g_j,c=1/6\) and put \(\alpha_1=(g_1-g_4)e(-c)\), \(\alpha_2=g_2e(-2c)\), \(\alpha_3=g_3e(-3c)\). The signed block expression
\[
\mathcal J_I(t)=g_0+\Re\sum_{h=1}^3\alpha_h Z_h(t)
\]
has mean \(g_0>0\). Its variance is bounded by \((\sum_{h=1}^3|\alpha_h|)^2\lceil B/d\rceil/B\) by the triangle inequality in the finite \(L^2\) norm. Since \(d=\operatorname{ord}_p(4)\ge\log_4(p+1)\), the worst-case Chebyshev rate is only \(O(1/\log p)\), so the proportion-tending-to-one statement carries no power-saving uniform rate across all primes. In particular the fraction of twists with \(\mathcal J_I(t)\le g_0/2\) tends to zero for full blocks. These are translates depending on \(p\), with \(t\ne 1\) changing the pole tag. A mean-square bound of this form leaves the designated twist \(1\) among the potential exceptions.

**Exact limits of this averaging step (Paper proof).** At a specified \(t_0\), coefficients \(e(hU_n^{(p)})=e(-ht_0a_n/p)\) saturate the bound \(|Z_h(t_0)|\le1\) and still obey the orthogonality formula. Coefficients with phases in the \(D/p\) lattice can approximate these choices within \(2\pi |h|/(D/p)\), while retaining each pole tag. This alignment example permits free cofactors. On the actual initial segment \(n=(p+1)/2+j\), \(0\le j<\lfloor(\log_4p)/2\rfloor\), the unreduced tag is \(2\cdot4^j\) and \(a_n/p\le2/\sqrt p\) for large \(p\). Hence the prime factor at the actual twist tends uniformly to 1 on that growing segment. Prime-character cancellation there, even before comparison with a countermodel, requires information from the pole-free term.

On BA-219's \(\{1,2\}\) tail, the true phases lie in \([1/3,2/3]\), and the signed Phase 50 mean is at most the vanishing endpoint error. One can also test prime tags jointly with the recurrence on short blocks of this model by invoking the existing BA-221 window theorem from \(k=p-1\). The initial offset has denominator dividing \(D_{p-1}\), so all pole tags generated inside the window agree with the actual ones. For example, take the first \(\lfloor(\log_4p)/2\rfloor\) terms of \(I_p\). The largest powers of six fixed primes below \(p\) already suffice for the registered window inequality for all large \(p\). The approximating phases are within \(O(1/p)\) of the avoiding phases, and \(\Re Z_1(1)\le -1/2+O(1/p)\) on these windows, even though the twist mean square tends to zero. This application of the registered witness tests the inference from tag cancellation to actual cancellation. It supplies no such matching full block. Under BA-221 a fixed shift prime to \(p\) preserves the tags and shifts the pole-free coefficients. The estimate stays valid, with the exceptional twists allowed to change. BA-226 still applies to deductions based on a proper subset of the requisite frequencies.

**Arbitrary finite differencing (Paper proof).** For integers \(c_j\) supported on finitely many \(j\ge0\), set \(C=\sum_jc_j4^j\). Then
\[
\sum_j c_j R_{2(n+j)}
= C R_{2n}+\sum_j c_j(4^jt_{2n}-t_{2(n+j)}).
\]
The correction is \(O(1/n)\) for fixed coefficients and lags. The average of the exponential product differs by \(o(1)\) from the one-frequency rational average at frequency \(C\), with limit 1 if \(C=0\). In particular, repeated ordinary differencing at fixed positive lags \(d_1,\ldots,d_r\) sends a nonzero initial frequency \(h\) to \(h\prod_i(4^{d_i}-1)\ne0\). A finite differencing identity therefore does not lower a polynomial degree or produce an independent arithmetic phase. The formula is unchanged in form after shifting the heads by \(4^nq\), and applies to each BA-219 recurrence window containing all its shifts, with the window's own tails. It leaves open differencing with growing lags and estimates that use additional information about the coefficients.

**Conditional.** If \(\limsup_{p\to\infty}\mathcal J_{I_p}(1)>0\), digit 0 has positive upper frequency in base 4. The tail transfer changes each block moment by \(O_h(1/p)\), and \(F_4-F_1\) on the true block is an endpoint term bounded by \(2/B\). The Phase 50 lookahead argument applies blockwise. On any positive-margin subsequence, choose a fixed lookahead \(L\) so that the test polynomial on \([(1-4^{-L})/3,1/3]\) is less than half the margin. A positive proportion of block phases then force a zero within \(L\) positions. Each zero accounts for at most \(L\) of those phases, and \(B=(p-1)/2\) is comparable to the endpoint of the prefix containing them.

## 5. Ternary and native bases

**Ternary \(\ln 2\) and \(\ln 3\) (Paper proof).** The identities
\[
\ln 2=\ln\frac{1+1/3}{1-1/3},\qquad
\ln 3=\ln\frac{1+1/3}{(1-1/3)^2}
\]
give native heads \(T_k=\sum_{j\le k}b_j3^{k-j}/j\) with \(b_j=2\mathbf 1_{j\text{ odd}}\) and \(b_j=2+(-1)^{j-1}\), respectively. Their scaled tails are \(O(1/k)\), so the first two rational Fourier averages transfer to the true ternary orbit. For ternary \(\ln2\), \(p>3\), \(p\le k<2p\), the pole is \(2\cdot3^{k-p}/p\). Its first regular digit follows by subtracting the two finite logarithms at \(1/3,-1/3\) for \(j<p\) and adding
\[
2\cdot3^{k-1}\sum_{\substack{1\le i\le k-p\\ i\text{ even}}}\frac{3^{-i}}i
\]
for \(j>p\). For \(\ln3\) the pole is \(3\cdot3^{k-p}/p\), and the same binomial identity uses the coefficients \(2\) and \(-1\) on the two finite logarithms at \(1/3\) and \(-1/3\). The trailing sum uses \(b_{p+i}\) in place of the original parity coefficient. For both logarithms the additional digit detects every fixed nonzero rational translation at large fresh primes by the unit defect \(3^kq\). Free avoiding phases are compatible with the single-prime lifted digit and a real tail window of polynomial width by the same lattice-spacing argument. The ternary period of \(1/4\) avoids 1 and the fixed point \(1/2\) avoids 0 and 2, with positive distance from the excluded intervals in each case. The BA-219 theorem concerns base 4. This ternary test uses its free-center mechanism and does not assume the same witness avoids a ternary digit.

For \(p\le k<2p\) Theorem 3 now has collision classes modulo \(\operatorname{ord}_p(3)\), since \(b_p\not\equiv0\bmod p\). Cancellation still averages over twists and the identity twist is still unestimated. GF-462 gives the existing ternary thresholds \(1/4\) for 1 and \(\sqrt2-1\) for 0 and 2. Both frequencies are required for the unsigned arbitrary-orbit inference in BA-226. These native heads give an arithmetic formulation for OB-11 with the same designated-twist obstacle.

**Other native choices (Paper proof).** The atanh identity at \(1/2\) gives a binary head for \(\ln3\) with \(b_j=2\mathbf 1_{j\text{ odd}}\), and even orders give base-4 phases. For \(\ln(1+1/m)\), \(m\ge2\), use the alternating series in \(1/m\) in radix \(m\), or the positive series in \(1/(m+1)\) in radix \(m+1\). For \(\ln(1-b^{-s})\) use the negative of the positive series in \(b^{-s}\). In that case a native head directly controls the stride \(sn\) subsequence in radix \(b\). For primes \(p\) avoiding the base and the pole coefficient, the complete finite logarithm gives the regular digit and the phase collision order is that of the native multiplier modulo \(p\). With the fixed positive rational exponential value the nonlinear anchor rejects both the translated target and a different free-center limit. The local grid compatibility and distinguished-twist gap apply just as above.

**Decimal \(\ln10\) at increased depth (Paper proof).** In the direct expansion of \(-\ln(1-9/10)\), the scaled error at equal depth is of order \(9^n/n\). Let \(z=9/10\) and instead use \(Y_n=10^n\sum_{j\le22n}z^j/j\). Since \(10z^{22}<1\), the scaled error is bounded by \(10^nz^{22n+1}/((22n+1)(1-z))\) and tends to zero exponentially. At a prime \(p>5\) use \(p\le 22n<2p\). The sole pole is \(10^nz^p/p\), and its residue after multiplication by \(p\) advances by a factor of 10 at each step. Removing the pole gives the regular digit
\[
10^n\left(\frac{1-z^p-(1-z)^p}{p}
             +z\sum_{i=1}^{22n-p}\frac{z^i}{i}\right)\pmod p .
\]
The proof uses \(z^p\equiv z\) on the trailing terms. Theorem 3 gives the same twist estimate for blocks of length \(p/22+O(1)\) and order \(\operatorname{ord}_p(10)\), at each fixed nonzero frequency for sufficiently large \(p\). A fixed rational shift preserves the pole and fails the regular-digit check when \(p\) misses its numerator and denominator. The shifted unreduced numerator can again meet any polynomial-width free real window, by the \(p^2\) spacing argument on the common grid \(10^{21n}D_{22n}\). For a free real error of the exponentially small stated size, the ratio of the error bound to this spacing is of order \(9^{22n}D_{22n}/(n p^2)\), which also tends to infinity on these blocks. A periodic decimal avoiding model such as a fixed digit other than the target passes those free-window tests. The specified anchored heads fix the real limit, and the transfer leaves the actual twist unestimated. The product relations alone still allow the simultaneous-log gauge \(L_q\).

## 6. First unresolved implications and replay

**Open.** The new local congruences fix the rational gauge of an unbounded chain. The first missing localization implication is to use the remaining numerator information to place \(A_{2n}\bmod D_{2n}\) in \([D_{2n}/32,D_{2n}/4)\) for unbounded \(n\). The total fresh-prime lift leaves the displayed cofactor grid before the full real constraints are used. For the Fourier attack the first missing implication is a positive signed margin for the actual twist \(t=1\) on any unbounded subsequence of full prime blocks, or a positive signed margin on actual prefixes. The bounds for almost every twist and the fixed-lag comparison do not give that implication. OB-12 for digit 0 and the ternary target OB-11 remain open.

**Finite certificate.** Run `python -B scripts/phase51_c1_log2_numerator_fourier_sol.py` and `python -B -O scripts/phase51_c1_log2_numerator_fourier_sol.py`. The script reconstructs the anchored heads independently from the explicit sum and recurrence, verifies the lifted congruences and defects for odd primes through 127 and \(p\le k<2p\) (note: the ternary \(\ln 3\) fresh-prime formula in §5 is proved in prose and was independently checked across 786 pairs for \(p\le 79\) in [`R1-DEC1-Sonnet`](r1-dec1-labs-log2-review-sonnet.md), rather than in this script), and checks both locations on the tested fresh-prime cofactor grid at even \(20\le k<254\) using primes \(\le 127\) in \((k/2, k]\) (for \(k\ge 128\) this tests the coarser sub-grid generated by primes \(\le 127\)). It checks rational periodic proxies in the two tail bounds at \(k=p+1\), the whole-block tag and orthogonality identities, the nonlinear residual estimates, the common \(3\)-adic congruences, Legendre valuations, the decimal oversampling identity, and finite phase differences. The proxy tests are finite instances of the free-center constraints. Each run uses rational or integer arithmetic, with explicit failure exceptions. [Exact replay](../../scripts/phase51_c1_log2_numerator_fourier_sol.py)

The same run encloses the **signed values \(\mathcal J_{I_p}(1)\) at the anchored rational heads \(R_{2n}\)** (not the shifted true phases \(\{4^n\ln 2\}=\{R_{2n}+t_{2n}\}\)) on all 29 prime blocks for \(5\le p\le127\). For the rational-head statistic, the signs are positive on 27 blocks and negative at \(p=13,17\). *(Separately, the independent computation in [`R1-DEC1-Sonnet`](r1-dec1-labs-log2-review-sonnet.md) with 120-digit \(\ln 2\) observes that for the true-phase statistic \(\{4^n\ln 2\}\) — which differs by \(O(1/p)\) and leaves all asymptotic theorems unchanged — the negative blocks in this range are \(p=5,17\) while \(p=13\) is positive.)* The certificate evaluates the centered cosines directly at the rational head phases. The enclosure of \(\pi\) uses the alternating arctangent series and Machin's identity \(\pi=16\arctan(1/5)-4\arctan(1/239)\). After phase reduction to \([-1/2,1/2)\), the phase grid \(2^{-24}\) and the cosine Taylor remainder \(4^{22}/22!\) give the stated per-cosine error bound \(10^{-6}\). The coefficient interval comes from squaring the rational endpoints for \(\sqrt5\). These are finite signed measurements of the rational-head model only (showing 27 positive and 2 negative blocks among \(5\le p\le 127\)).

Both commands exited 0 on Windows with Python 3.13.13. The captured stdout was byte-identical (542 bytes) and stderr was empty. AST inspection found zero assertion statements, floating-point literals or constructors. Every division in the verifier operates on a rational operand.

- Script SHA-256 `f904d44aad7a4d4d8245d4216e4c83a1d9c8c87bca36ece010e1fdbdefc7b9bd`
- Stdout SHA-256 `b2e9636c49caf79fca089e2fb12553ed45a510fcc715d9779c16f795a057af44`
