# All-radix discrepancy of \(\ln 2\) and \(\pi\)

**Paper proof using External input.** For each fixed integer \(b\ge2\), and for \(x=\ln 2\) or \(x=\pi\), let \(D_N(x;b)\) denote the extreme interval discrepancy of \(\{b^n x\}\) for \(0\le n<N\). For \(N\ge1\), this is the supremum over half-open intervals \(I\subseteq[0,1)\) of \(\big|N^{-1}\#\{0\le n<N:\{b^nx\}\in I\}-|I|\big|\). Then

\[
 \lim_{N\to\infty}\frac{N(1-D_N(x;b))}{(\log N)^2}=+\infty .
\]

The same conclusion holds for \(u\log s+v\) with \(s,u,v\in\mathbb Q\), \(s>0\), \(s\ne1\), \(u\ne0\), and for \(u\pi+v\) with \(u,v\in\mathbb Q\), \(u\ne0\). The external inputs are the fixed-prime-support bounds of Krisman and Yu. The Hail replay addresses those bounds at their own pins. The discrepancy packing theorem is already **Kernel-verified** in this repository. The bridge and the applications below are **Paper proof**, with author self-audit. They are **Conditional** on the stated approximation hypotheses when considered separately from the external leaves. Cross-provider AI review is not independent human peer review.

Baseline `3d2f23779f8f7aca95a7f16a57007949ee0d33fb`, Phase 59 verification receipt `28da3c13618aadf70d8c002d9a2c02e8aaaef29e`. Sources checked on 2026-12-11. [Krisman, Hexagon 2612.00426 v1, Theorem 1.2](https://hexagonmath.org/pdf/2612.00426v1#page=2) · [Yu, Hexagon 2612.00356 v3, Theorems 1.1–1.2](https://hexagonmath.org/pdf/2612.00356v3#page=2) · [GF-501 and Phase 56 packing](../../NormalityChecker/Phase56ClassicalRecurrence.lean#L1181)

## 1. From a quiet interval to one rational

Fix \(g=b-1\), \(z=gx\), and \(s_b=1/(b+1)\). Write \(\|y\|=\min_{k\in\mathbb Z}|y-k|\). A hit is an index \(j\) at which \(\|b^jz\|\ge s_b\). With \(y_j=\{b^jx\}\), the difference \(y_{j+1}-y_j\) equals \(b^jz\) modulo \(\mathbb Z\), so these hits are lag-one circular displacements on the orbit of \(x\).

Suppose the integers \(p,\ldots,t\), \(0\le p\le t\), are all nonhits. Since \(s_b\le1/3<1/2\), the nearest integer \(m_j\) is unique and \(e_j=b^j z-m_j\) satisfies \(|e_j|<s_b\). The integer \(m_{j+1}-b m_j=b e_j-e_{j+1}\) has absolute value at most \(b|e_j|+|e_{j+1}|<(b+1)s_b=1\). Thus \(m_{j+1}=b m_j\) and \(e_{j+1}=b e_j\) for every internal edge. With \(M=m_p\) this proves

\[
 \left|z-\frac{M}{b^p}\right|= b^{-t}|b^tz-m_t|<s_b b^{-t}.
 \tag{1}
\]

The recurrence uses \(b=2\) with exactly the same strict inequality. For \(p=0\) the denominator is \(1\), and for \(t=p\) there is no internal edge. The signed error handles negative \(z\) and both sides of an integer. The witness \(M\) may be zero, negative or divisible by \(b\). The lower bounds below accept every numerator, so (1) can retain the displayed denominator. If a second integer satisfied (1), its difference from \(M\) would have absolute value \(<2s_b b^{p-t}<1\). Equality is a hit on either side of an integer. For instance, \(z=s_b\) gives errors \(s_b,-s_b\) at indices 0 and 1, with nearest integers \(0,1\), so allowing equality in both nonhit inequalities would break the recurrence.

## 2. External approximation and every-start waits

Fix \(\epsilon>0\) and put \(\lambda=1+\epsilon\). We show that there are \(p_0\) and \(c>0\) such that

\[
 \left|z-\frac{M}{b^p}\right|\ \ge c\,b^{-\lambda p}
 \qquad(p\ge p_0,\ M\in\mathbb Z).
 \tag{2}
\]

**Logarithms.** Krisman's `MuBLog.theoremB` gives the strict lower bound \(Q^{-1-\epsilon}\) on the error of any integer numerator over every sufficiently large natural denominator \(Q\) supported on any fixed finite prime set. For \(z=g\ln 2\) use parameters \((s,u,v)=(2,g,0)\), \(Q=b^p\) and the primes dividing \(b\). Then \(c=1\) works. For \(x=u\log s+v\) in the stated class, the \(z\)-parameters are \((s,gu,gv)\), again admissible because \(g\ge1\). This also covers the rational translates of every nonzero finite rational linear combination of logs of positive rationals. Clear the coefficient denominators by a positive integer \(L\), combine the resulting integer powers into one positive rational \(s\), and use \(u=1/L\). The combination is nonzero exactly when \(s\ne1\). If \(u=0\), \(s=1\), or the combination vanishes, the result is rational. A rational radix orbit is eventually periodic with a finite set of phases. For the stated affine templates the nonzero coefficient and \(s\ne1\) are the exact restrictions of the external logarithm leaf. [`StatementB` in `Statements.lean`](https://github.com/telaviv/log-base-b-irrationality-exponent/blob/7c531763a45e8d40ad13b902afd3579614e035c6/MuBLog/Statements.lean#L44) · [`theoremB` in `Final.lean`](https://github.com/telaviv/log-base-b-irrationality-exponent/blob/7c531763a45e8d40ad13b902afd3579614e035c6/MuBLog/Final.lean#L24)

**Circle constant.** For \(z=g\pi\), write the error in (2) as \(g|\pi-M/(gb^p)|\). Put \(Q=gb^p\) and take the fixed primes dividing \(bg\). The hypotheses of Yu's `PiPower.prime_support_bound` hold for all large \(p\), including \(b=2\), when \(g=1\) and `PiPower.power_bound` at base 2 also suffices. The resulting constant is \(c=g^{-\epsilon}\). For general \(x=u\pi+v\), choose a common positive denominator \(d\) and write \(gu=A/d,\ gv=B/d\) with \(A,B\in\mathbb Z\), \(A\ne0\). Set \(Q=|A|b^p\) and \(P=\operatorname{sgn}(A)(dM-Bb^p)\). Then

\[
 \left|z-\frac{M}{b^p}\right|
 =\frac{|A|}{d}\left|\pi-\frac{P}{Q}\right|
 >\frac{|A|^{-\epsilon}}{d}\,b^{-\lambda p}
\]

for large \(p\) by fixing the prime support of \(b|A|\). The bound allows unreduced presentations, so repeated rational values pose no issue as \(Q\to\infty\). The direct power leaf suffices when \(Q\) divides \(b^{p+k}\) for a fixed \(k\). For a general fixed cofactor the prime-support leaf applies. This covers every nonzero rational coefficient and every rational shift, with no sign restriction. [Yu's pinned `Main.lean`](https://github.com/YinkaiYu/pi-base-b-irrationality-exponent/blob/96ae451c6e9d88c68289832334c981ebd6b1bf74/lean/Main.lean)

**Waiting lemma.** Choose \(H\in\mathbb N\) with \(s_b b^{-H}\le c\). For \(p\ge p_0\) put \(t=\lceil\lambda p\rceil+H\). If all rows of \([p,t]\) are nonhits, (1) bounds the error strictly below \(s_b b^{-t}\le c b^{-\lambda p}\), violating (2). For each early \(p\) use the hit obtained from \(p_0\), at an index at most \(\lceil\lambda p_0\rceil+H\). Thus \(C=\lceil\lambda p_0\rceil+H+1\) is nonnegative and, for **every** \(p\ge0\), a hit occurs at some integer \(j\) with

\[
 p\le j\le (1+\epsilon)p+C.
 \tag{3}
\]

This proof absorbs the fixed multiplier and every exceptional starting index explicitly. It needs an eventual lower bound for all numerators at each large unreduced denominator. No separate irrationality hypothesis is needed for the bridge.

Apply `NormalityChecker.Phase56ClassicalRecurrence.tendsto_radix_gap_of_all_waits`. Here is the packing argument on paper. For a circular half-open arc \(I\) of length \(\ell\), let \(M(I)\) be the count of the first \(N\) points outside \(I\), counted with multiplicity. Taking complements converts a negative interval excess into a positive arc excess, giving \(N(1-D_N)=\inf_I(N\ell+M(I))\). If no consecutive pair lies in \(I\), \(2M(I)\ge N-1\). Otherwise, fixing any consecutive pair inside \(I\), the circle triangle inequality and the \((b-1)\)-Lipschitz bound under multiplication show \(\|b^jz\|\le b\ell\) whenever \(y_j\in I\). At a hit \(j\), the previous \(K-1\) displacements and the displacement at \(j\) are at least \(s_b b^{-(K-1)}\), since \(\|b^k y\|\le b^k\|y\|\). For \(\ell\le L_K=s_b b^{-(K+1)}\), all \(K\) predecessor rows lie outside \(I\), when defined.

Restart (3) at \(K\) and then \(K\) after each selected hit. Writing \(B_K=(\lambda K+C)/(\lambda-1)\), the \(i\)-th hit occurs by \(B_K(\lambda^i-1)\), by induction. Thus \(B_K\lambda^J<N-1\) gives \(J\) usable disjoint blocks. In every arc case the cost is at least \(\min(N L_K,(N-1)/2,KJ)\). For \(X=\log N\) choose \(K=\lfloor\log_b(s_b N/X^3)\rfloor-1\) and \(J=\lceil\log_\lambda((N-1)/B_K)\rceil-1\) for large \(N\). Then \(N L_K\ge X^3\), \(K/X\to1/\log b\), and \(J/X\to1/\log\lambda\), since \(B_K\) grows on the scale of \(K\). This yields the eventual lower bound for every coefficient strictly below \(1/(\log b\log\lambda)\) on the normalized gap. For any real target first fix \(b,x\) and choose a fixed \(\epsilon>0\) small enough for that coefficient, then take \(N\) large at this \(\epsilon\). No uniform or effective cutoff in \(b,x,\epsilon\) is supplied.

## 3. Proportional windows and the restored heads

The following counting argument uses a hit set \(A\subseteq\mathbb N\) satisfying (3) at every fixed \(\epsilon>0\), allowing its own \(C_\epsilon\). Fix \(\rho>1\) and use \(\epsilon<\rho-1\), so every sufficiently late start \(p\) gives a hit by \(\rho p\). Starting at a fixed sufficiently late integer \(p_*\) and restarting one after each hit gives \(p_{j+1}\le\rho p_j+1\), with \(p_1=p_*\). Induction gives \(p_{j+1}\le \rho^j(p_*+1/(\rho-1))-1/(\rho-1)\). This puts at least \((\log N)/\log\rho-O_\rho(1)\) hits in \([0,N]\). Taking the eventual lower bound at arbitrarily small fixed \(\rho-1\) proves the count divided by \(\log N\) tends to \(+\infty\).

Fix \(\eta>0\) and a positive integer \(m\). Divide \([T,(1+\eta)T]\) into \(m\) half-open intervals of equal length \(\eta T/m\), leaving the last endpoint available. Each ratio of right to left endpoint is at least \(1+\eta/(m(1+\eta))\). Fix \(\rho>1\) strictly below this lower bound. For every sufficiently large \(T\), the ceiling of each left endpoint gives a start with \(\rho p\) strictly below its right endpoint. This produces \(m\) distinct hits. The argument also works in the open-left interval, by starting at the floor of the left endpoint plus one. For \(W_q=(q/2,\lfloor5q/8\rfloor]\), take \(T=q/2\) and any \(0<\eta<1/4\) so the right endpoint lies below \(\lfloor5q/8\rfloor\) eventually.

**The \(1/5\) lag.** With \(x=X=\ln 2\), \(b=4\) and \(z=3X\), the set of hits is exactly \(\{n:\|3\cdot4^n X\|\ge1/5\}\). Equation (3) proves both counting conclusions, including within every sufficiently late \(W_q\). The same holds for pairs required to be internal to the window, since discarding its final row loses at most one hit.

**Both restored Taylor heads.** Set

\[
 H_i=\sum_{k=1}^i\frac{2^{i-k}}k,\qquad
 t_i=2^iX-H_i\in(0,1/(i+1)),\qquad U_n^{(r)}=\lfloor rH_{2n}+1/2\rfloor,\quad r\in\{1,3\}.
\]

The bound on \(t_i\) follows from the positive Taylor tail and the geometric weights, with strict inequality beyond the first tail term. The full \(H_i\) is exactly the restored head on each packet. The increment of the raw real head across an aligned pair is \(r(H_{2n+2}-4H_{2n})=r(2/(2n+1)+1/(2n+2))\), which is less than \(1/2\) for all large \(n\). The two rounding errors contribute at most \(5/2\) in absolute value. Hence the integer \(U_{n+1}^{(r)}-4U_n^{(r)}\) has absolute value \(<3\). If \(U_{n+1}^{(r)}\equiv0\bmod 4\), that difference is zero. This argument includes a half-integer tie under the displayed convention.

If \(p\ge9\) (ensuring the increment bound \(<1/2\) above holds from \(p\) onward) and \(p+1,\ldots,t\) are inactive, \(U_t^{(r)}=4^{t-p}U_p^{(r)}\) and

\[
 \left|X-\frac{U_p^{(r)}}{r4^p}\right|\le 4^{-t}(t_{2t}+1/(2r)).
\]

Apply Krisman to \(X\) with fixed support containing the primes of \(4r\). For every fixed \(\nu>1\) and all large \(p\), the error exceeds \(r^{-\nu}4^{-\nu p}\). The upper bound is a constant times \(4^{-t}\), so \(t\le\nu p+O_\nu(1)\). Equivalently one may take \(t=\lceil\nu p\rceil+H\) with fixed \(H\) large enough that the bounds contradict each other. Quiet runs starting at \(p\) are covered since they are also quiet from \(p+1\). Using one hit at the cutoff handles earlier starts. Both restored active counts therefore satisfy the prefix and every-window conclusions. [Phase 59 Taylor heads and lags](../phase59/w2-ex-log-pie-astra.md#2-prefix-counts-for-the-restored-heads-and-genuine-signed-lags)

**The \(4/17\) lag.** Put \(a_n=\|3\cdot4^nX\|\) and \(h=4/17\). In a quiet interval \([p,t]\) for threshold \(h\) all \(a_j<h\). At an internal edge \(4a_j<16/17<1\), so the exact next distance is \(\min(4a_j,1-4a_j)\). A tie at \(4a_j=1/2\) would give \(a_{j+1}=1/2\), outside the quiet interval. Call the two edge types multiplication and fold, respectively. A fold followed by a multiplication would force

\[
 1=4a_j+a_{j+2}/4 < (4+1/4)h=1.
\]

Thus the quiet interval consists of a multiplication run from \(p\) through a junction \(u\) and a fold run from \(u\) through \(t\), possibly with \(u=p\) or \(u=t\). The first run gives \(a_p=4^{p-u}a_u\), so some \(M/(3\cdot4^p)\) approximates \(X\) with error \(< (h/3)4^{-u}\). In the fold run the fixed point is \(1/5\) and \(a_{j+1}-1/5=-4(a_j-1/5)\). For the nearest integer \(M'\) to \(3\cdot4^u X\), choose \(\sigma\in\{-1,1\}\) with \(3\cdot4^u X-M'=\sigma a_u\), using either sign at zero. The approximation to \(X\) by \((5M'+\sigma)/(15\cdot4^u)\) has error \(4^{-t}|a_t-1/5|/3 \le 4^{-t}/15\), because \(0\le a_t<h<2/5\). Both approximations are valid even for zero-length runs. Apply Krisman with fixed supports for \(3\) and \(15\) times powers of \(4\), at the same fixed \(\nu>1\). Comparing the lower bounds to these two errors gives \(u\le\nu p+C_1\), \(t\le\nu u+C_2\), and hence \(t\le\nu^2 p+\nu C_1+C_2\), for \(u\ge p\) sufficiently large. Picking \(1<\nu<\sqrt{1+\epsilon}\) gives (3) for threshold \(h\), by taking a larger integer end and extending over the finitely many early starts. It follows that the count is superlogarithmic and diverges on every proportional window. Equality at \(4/17\) is a hit, and the strict boundary matters. The sequence \(4/17,1/17,4/17\) shows the forbidden two-edge pattern with equality. The sequence \(31/128,1/32,1/8\) shows the same pattern below \(1/4\). These counts pool both signs.

**Rounded hexadecimal BBP heads.** Let \(H_n^\pi=16^n\pi-\tau_n\) be the Phase 59 BBP head, with \(0<\tau_n<1/(64(n+1)^2)\), and \(r_n=\lfloor H_n^\pi+1/2\rfloor\). Its step is \(H_{n+1}^\pi-16H_n^\pi=16\tau_n-\tau_{n+1}\), of absolute value \(<1\). The integer rounding defect has absolute value \(<1+17/2<16\). Thus an inactive next residue, \(r_{n+1}\equiv0\bmod16\), gives \(r_{n+1}=16r_n\). If every row \(p+1,\ldots,t\) is inactive, then

\[
 |\pi-r_p/16^p|=16^{-t}|16^t\pi-r_t|<16^{-t}.
\]

For consecutive active rows \(p<m\), taking \(t=m-1\) recovers \(|\pi-r_p/16^p|<16^{1-m}\). The arbitrary-start version handles a possible final quiet tail. Yu's `power_bound` at base 16 gives the lower bound \(16^{-\nu p}\) for each fixed \(\nu>1\) and all large \(p\), so \(t=\lceil\nu p\rceil\) cannot finish such a quiet interval. This gives (3) for the active BBP heads, with the earlier starts absorbed as before. Thus the prefix active count divided by \(\log N\) tends to infinity and the active count tends to infinity on every proportional window. [Phase 59 terminal BBP congruence and tail bounds](../phase59/w2-ex-log-pie-astra.md#5-a-terminal-congruence-for-all-rounded-bbp-heads)

## 4. Wave II Handoff

**B1, fixed \(\{2,3\}\)-smooth enclosure.** Take \(q=3^a\ge9\), \(w=2\lfloor5q/8\rfloor\) and \(Q=q2^{w+2}\). Let \(S=\sum_{j\ge1}2^{-3^j}/3^j\), \(s_q=\sum_{1\le j\le a}2^{-3^j}/3^j\), \(R=X-S\). Using Phase 59 B1's fixed-anchor enclosure \(0<X-f<2^{-t}\) (with \(t=e+\lfloor\log_2 E^*\rfloor+5\), \(e=3q-1\), \(E^*=\operatorname{lcm}(1,\ldots,e)\), so \(t\ge3q+4\)) together with \(0<S-s_q<2^{1-3q}/(3q)\), both \(R\) and \(X-s_q\) lie inside \((f-s_q-2^{1-3q}/(3q),\, f-s_q+2^{-t})\); equivalently, adding \(s_q\) places \(X\) itself inside the same bracket shifted by \(s_q\), of exact width \(E_q=(2/(3q)+2^{3q-t})2^{-3q}\le (2/(3q)+1/16)2^{-3q}\). If its two endpoints gave different depth-\((w+2)\) floors, a boundary \(k/2^{w+2}\) would lie between them, even if it coincided with the upper endpoint. The rational \(s_q+k/2^{w+2}\) has an integer numerator over \(Q\): each \(3^j2^{3^j}\) divides \(Q\) since \(w+2>5q/4\ge q\). Its distance to \(X\) is at most the bracket width, bounded by

\[
 E_q=\left(\frac{2}{3q}+\frac1{16}\right)2^{-3q}<2^{-3q}.
\]

Exactly, \(q^2\le2^q\) for \(q\ge4\), by induction from \(q=4\) using \((q+1)^2<2q^2\). Consequently

\[
 Q^3=q^3 2^{3(w+2)}
 \le 2^{3q/2+15q/4+6}=2^{21q/4+6}<2^{6q}\quad(q\ge9).
\]

In particular \(Q^3 E_q^2<1\), and \(Q^{-3/2}=2^{-(15/8+o(1))q}\) since \(\log_2 Q=w+2+\log_2 q\). The same strict comparison holds eventually for any width \(O(2^{-3q})\) by the exponential margin. Krisman at \(\epsilon=1/2\) on \(\{2,3\}\) excludes every such boundary for sufficiently large packets. This gives eventual equality of the endpoint floors on \(W_q\), and reads each shallower digit on that window. The precision is tied to the **actual** \(s_q\) and the unadjusted enclosure of \(X\). At full-packet terminal depth \(e+2\), the analogous bound is \((q2^{e+2})^{-3/2}=2^{-9q/2+o(q)}\). That grid would require a sharper error estimate at this \(\epsilon\). [Phase 59 B1 fixed anchor](../phase59/w1-b1-log-short-hits-sol.md) · [Two-word terminal floor and nested boundaries](../phase59/w1-b2-log-placed-hit-astra.md#3-the-terminal-floor-and-the-agreeing-word)

**B1 and B2, location information.** Both restored head counts and the genuine lag counts at \(1/5\) and \(4/17\) diverge inside \(W_q\). The enclosure agreement above also applies to B2's alternative anchor whenever its certified enclosure places \(X\) within an interval of width \(O(2^{-3q})\) containing both endpoints (so the shifted bracket around \(X\) has width \(O(2^{-3q})\)). Match counts for the raw head \(Y_i^0\), a specified sign, quarter-separated \(1/4\) lags, a growing family of designated blocks, and escape inside a particular placed block need further information. In particular the old branch requiring infinitely many disagreement windows cannot be used with these endpoint widths. The proportional-window result alone gives no lower bound of order \(q^{4/5}\) on the number of genuine B1 matches.

**E, rounded BBP heads.** The literal activity count diverges on every fixed proportional window, and the prefix count is superlogarithmic. Phase 59's ordinary fixed-anchor ambiguity \(O(\log^2(2N))\) can exceed these guaranteed counts. Its finer grid bound of at most one changed row preserves proportional-window divergence under readout. The result supplies no positive density or quarter-lag magnitude bound. [Phase 59 BBP readout](../phase59/w2-ex-log-pie-astra.md#5-a-terminal-congruence-for-all-rounded-bbp-heads)

## 5. Registry overlap and evidence without the new leaves

I parsed all 718 records across the eleven TOML files in the permanent registry at the Phase 59 baseline and compared titles, statements, scopes and proof links for the discrepancy, shift, digit and approximation matches. The connected benchmark and open-problem rows were checked separately. The scope of the advance is the all-radix specialization of the existing discrepancy packing theorem to the two named transcendental constants and their affine classes, plus the local window and enclosure deductions. Global priority is **Open**.

- **GF-501** already gives the general conditional packing implication in Lean, the divergence for algebraic irrationals on paper with Ridout, a stronger quantitative algebraic bound, and finite-irrationality-exponent coefficients for the three named transcendental constants. **GF-495** gives the earlier finite-exponent and sharpness result. **CC-19** has a binary squared-logarithm discrepancy gap for \(\ln 2\). Phase 60 replaces a fixed finite-exponent coefficient by divergence for \(\ln 2,\pi\) through the all-start hypothesis. Setting the two December preprints aside retains the all-base finite-measure lower coefficients from GF-501, including \(1/(\log b\log 3.57455391)\) for \(\ln 2\) and \(1/(\log b\log 7.103205334138)\) for \(\pi\) as valid lower bounds. The algebraic theorem is independent of the two December leaves. For \(\ln 2\), the Phase 59 integral argument also gives an all-base coefficient \(1/(\log b\log\nu_0)\) without any external input, where \(\nu_0=\log(180)/\log(4/3)\). Its eventual error lower bound is \(cQ^{-\nu_0}\) for every natural denominator \(Q\) sufficiently large and every numerator. Using \(Q=(b-1)b^p\) gives (2) at \(\lambda=\nu_0\), so the same waiting and packing argument applies at this fixed slope. [GF-501](../../docs/results.md#gf-501) · [GF-495](../../docs/results.md#gf-495) · [CC-19](../../docs/results.md#cc-19) · [Phase 59 integral argument](../phase59/w2-ex-log-pie-astra.md#2-prefix-counts-for-the-restored-heads-and-genuine-signed-lags)
- **GF-402** had a conditional binary \(\ln2\) result for the GF-348 **unwrapped Taylor shift count**, \(U_N/(\log N)^2\to+\infty\). **GF-441** already gives the equivalence of all-fixed-radix bounds and all-fixed-support bounds, bounded-period exclusions, digit-change counts and grid guards, conditional on the input. Phase 46 also analyzed affine transfer, and the source papers already obtain superlogarithmic digit-change counts and short constant-run bounds. The nearest-integer run and packing connection is the discrepancy argument here. The B1 enclosure is a new application of the GF-441 grid guard with an explicit growing \(\{2,3\}\)-smooth denominator. The separate **GF-447** base-4 residue and Legendre tests address a \(1/12\)-grid guard and aligned zero recurrence. [GF-402](../../docs/results.md#gf-402) · [GF-441](../../docs/results.md#gf-441) · [GF-447](../../docs/results.md#gf-447) · [Phase 46 source audit and downstream deductions](../phase46/s0-hexagon-preprints-audit-sol.md)
- **GF-522** already counts the two restored Taylor heads, the \(1/5\) lags, and the rounded hexadecimal BBP heads logarithmically with finite-measure inputs. Its Phase 59 note also treats the \(4/17\) threshold. Those counts stand with their cited inputs, as does the \(\ln 2\) logarithmic analogue using the integral bounds behind **CC-05**. **GF-72** supplies the previous restricted-denominator improvement at fixed exponent above \(3.377684\) in the Phase 59 logarithm application. The new local conclusions use arbitrarily small excess waiting slopes. **GF-508**, **GF-515**, **GF-516** and **GF-521** concern literal heads, carry decisions or finite discrepancy, and include a stronger match conclusion on the specific disagreement branch. [GF-522](../../docs/results.md#gf-522) · [GF-72](../../docs/results.md#gf-72) · [GF-515](../../docs/results.md#gf-515) · [GF-516](../../docs/results.md#gf-516) · [GF-521](../../docs/results.md#gf-521)
- **OB-05** and **OB-10** already state the preprint-based conditional binary digit consequences. The present application is to discrepancy and selected observables. **Open.** A fixed positive lower or upper discrepancy gap for the named constants, every prescribed aligned base-4 digit recurring (**OB-07**, **OB-12**), positive digit frequencies, disjunctivity and normality are outside the conclusion. A growing normalized gap can coexist with \(1-D_N\to0\). The weaker constant-run hypothesis can even hold for explicit maximal-discrepancy examples in the repository. No benchmark status changes are part of this handoff. [Occurrence benchmarks](../../docs/benchmarks/occurrence-benchmarks.toml#L98) · [Barriers atlas](../../docs/atlas/barriers.toml)

## 6. Wave III Lean 4.36.0 blueprint

Add `NormalityChecker/Phase60AllRadixDiscrepancy.lean` with the Phase 56 module imported, and open `Filter`, `NormalityChecker` and `NormalityChecker.SimpleNormalityKernel` as needed. The existing project declarations are in `NormalityChecker.Phase56ClassicalRecurrence`, and have these source types.

~~~lean
def RadixHitWait (b : ℕ) (x η C : ℝ) : Prop :=
  ∀ p : ℕ, ∃ t : ℕ, p ≤ t ∧ (t : ℝ) ≤ η * (p : ℝ) + C ∧
    1 / ((b : ℝ) + 1) ≤ distInt ((b : ℝ) ^ t * (((b : ℝ) - 1) * x))

theorem tendsto_radix_gap_of_all_waits {b : ℕ} {x : ℝ} (hb : 2 ≤ b)
    (hw : ∀ ε : ℝ, 0 < ε → ∃ C : ℝ, 0 ≤ C ∧ RadixHitWait b x (1 + ε) C) :
    Tendsto (fun N : ℕ =>
      (N : ℝ) * (1 - radixDiscrepancy b x N) / (Real.log (N : ℝ)) ^ 2)
      atTop atTop
~~~

Use a small analytic interface in the new module. Proposed declarations, with no body or proof claim in this note, are

~~~lean
def RadixApprox (b : ℕ) (z : ℝ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ c : ℝ, 0 < c ∧
    ∀ᶠ p : ℕ in atTop, ∀ M : ℤ,
      c * (b : ℝ) ^ (-(1 + ε) * (p : ℝ)) ≤
        |z - (M : ℝ) / (b : ℝ) ^ p|

def SmoothBound (x : ℝ) : Prop :=
  ∀ S : Finset ℕ, (∀ r ∈ S, Nat.Prime r) → ∀ ε : ℝ, 0 < ε →
    ∀ᶠ q : ℕ in atTop, q.primeFactors ⊆ S → ∀ M : ℤ,
      (q : ℝ) ^ (-(1 + ε)) < |x - (M : ℝ) / (q : ℝ)|

theorem exists_radix_approx_of_nonhits {b p t : ℕ} {z : ℝ}
    (hb : 2 ≤ b) (hpt : p ≤ t)
    (h : ∀ j : ℕ, p ≤ j → j ≤ t →
      distInt ((b : ℝ) ^ j * z) < 1 / ((b : ℝ) + 1)) :
    ∃ M : ℤ, |z - (M : ℝ) / (b : ℝ) ^ p| <
      (1 / ((b : ℝ) + 1)) / (b : ℝ) ^ t

theorem radixHitWait_of_radixApprox {b : ℕ} {x : ℝ} (hb : 2 ≤ b)
    (ha : RadixApprox b (((b : ℝ) - 1) * x)) :
    ∀ ε : ℝ, 0 < ε →
      ∃ C : ℝ, 0 ≤ C ∧ Phase56ClassicalRecurrence.RadixHitWait b x (1 + ε) C
~~~

For the first theorem, `near_iff_distInt_le {y r : ℝ} : Near y r ↔ distInt y ≤ r` gives a witness at \(r=\operatorname{distInt}(y)\). Induct on \(t-p\) along the consecutive witnesses. The integer defect whose real absolute value is below one vanishes by casting to integer bounds and using `omega`. The exact signed identity follows by `pow_succ` and ring arithmetic. Positivity of \(b^p,b^t\) permits division. For the wait theorem, unwrap the eventual lower bound with `Filter.eventually_atTop`. Choose \(H\) by `tendsto_pow_atTop_atTop_of_one_lt` on the real base, using the eventual inequality \(b^H\ge s_b/c\). The endpoint \(t=\lceil(1+\epsilon)p\rceil_++H\) is a natural via `Nat.le_ceil` and `Nat.ceil_lt_add_one` on the nonnegative argument. Use `Real.rpow_natCast` and `Real.rpow_le_rpow_of_exponent_le` for the power comparison, or multiply both sides by \(b^t\). Negating existence of a hit gives strict nonhits at every row of the closed interval. Extend over \(p<p_0\) with a hit from \(p_0\) and apply the exact Phase 56 limit.

The source adapters should take a `SmoothBound` hypothesis (or an exact local copy of the upstream proposition) and derive `RadixApprox` via the substitutions in §2. With `q = g * b ^ p`, take a finite prime set containing `g.primeFactors ∪ b.primeFactors`. Prove \(q\ne0\) before applying `Nat.mem_primeFactors`, `Nat.dvd_of_mem_primeFactors` and prime divisibility of a product or power. Pull the eventual denominator bound back along the natural powers (or their fixed positive multiple), and split the exponent with `Real.mul_rpow` and `Real.rpow_mul`. Keep the numerator integral and the denominator unnormalized as in the paper. In the logarithm adapter instantiate the coefficient with \(b-1\) for the direct Krisman path, or take `SmoothBound (Real.log 2)` and use the same fixed-cofactor adapter as for \(\pi\).

**Non-vacuity checks.** Verify both shipped leaf proposition shapes when specializing, the concrete constants `Real.log (2 : ℝ)` and `Real.pi`, \(b=2\) and \(b=4\) (cofactor \(1\) and an extra prime \(3\)), every integer numerator, and natural denominators tending to infinity. Check positivity of \(c\) and of the base powers, equality as a hit, and a real waiting constant that covers \(p=0\). Use `#check` and `#print axioms` for exported declarations, `lake build` and module-targeted `lake env leanchecker`. For a parameterized module the Lean 4.36.0 kernel certifies the implication from the explicit hypothesis. A successful separate replay supplies the external leaf and the paper identification of the two types. An end-to-end kernel claim for named constants requires accepted leaf proof terms in the same environment.

**Integration choice.** Use the parameterized module with pinned external replays for the common Wave III implementation. Yu and the project already agree on both Lean 4.36.0 and Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. A direct Yu adapter is technically plausible with a pinned source dependency, a Lake package check and a fresh build of the combined closure. The upstream `Main` and `OAI` module names need a collision check before adding that dependency. Krisman's Lean 4.34.1 artifacts cannot serve as a 4.36.0 import. A direct Krisman bridge requires a source-level port of its vendored interpolation and proof closure on the newer Mathlib, followed by independent checks. This report makes neither integration change. [Phase 56 definitions and theorem](../../NormalityChecker/Phase56ClassicalRecurrence.lean#L856) · [Mathlib pin](../../lake-manifest.json#L9)

**Signature replay.** `lake env lean Phase60MathlibApi.lean` in the isolated Yu checkout elaborated `RadixApprox` and `SmoothBound` using the project's exact Lean and Mathlib pins. It checked the cited Mathlib APIs without needing the upstream proof modules. In particular the real exponent lemmas have the following forms, with \(x,y,z:\mathbb R\).

~~~lean
Real.rpow_natCast (x : ℝ) (n : ℕ) : x ^ (n : ℝ) = x ^ n
Real.rpow_le_rpow_of_exponent_le (hx : 1 ≤ x) (hyz : y ≤ z) : x ^ y ≤ x ^ z
Real.mul_rpow (hx : 0 ≤ x) (hy : 0 ≤ y) : (x * y) ^ z = x ^ z * y ^ z
Real.rpow_mul (hx : 0 ≤ x) (y z : ℝ) : x ^ (y * z) = (x ^ y) ^ z
Nat.mem_primeFactors {n p : ℕ} : p ∈ n.primeFactors ↔ Nat.Prime p ∧ p ∣ n ∧ n ≠ 0
Nat.Prime.dvd_mul (pp : Nat.Prime p) : p ∣ m * n ↔ p ∣ m ∨ p ∣ n
Nat.Prime.dvd_of_dvd_pow (pp : Nat.Prime p) (h : p ∣ m ^ n) : p ∣ m
~~~

The 4.36.0 kernel also checked the fixed-cofactor adapter in `~/p60-ext-replay/yu/Phase60AdapterCheck.lean`, with the two local interface definitions above. Its type is `radixApprox_of_smoothBound {x : ℝ} {b g : ℕ} (hb : 2 ≤ b) (hg : 0 < g) (hx : SmoothBound x) : RadixApprox b (↑g * x)`. The smooth hypothesis appears in the theorem type. The scratch file `~/p60-ext-replay/yu/Phase60NonhitCheck.lean` uses local copies of the project definitions of `distInt` and `RadixHitWait` and proves both `Phase60Replay.exists_radix_approx_of_nonhits` and `Phase60Replay.radixHitWait_of_radixApprox`. The latter proof takes the late endpoint from \(\max(p,p_0)\) and uses the real constant \((1+\epsilon)p_0+H+1\). All three scratch theorems were accepted with transitive axioms `[propext, Classical.choice, Quot.sound]`. Re-run each file with `lake env lean` from the isolated Yu checkout. Their respective SHA-256 digests are `3fe42deb7fba4e812176d999fc1582fc1c6e69f8f1d4244763220db5101f54ca` and `4c275c412f46f7fa56af936b50851031eb083fa2c04b082fb17add71342b5194`. The proposed project module still needs the import and the composition with the existing Phase 56 limit.

A same-environment test importing Yu's rebuilt `Main` and the scratch adapter checked `RadixApprox 2 Real.pi` at \(g=1\) and `RadixApprox 4 (3 * Real.pi)` at \(g=3\). Each example uses the actual `PiPower.prime_support_bound` proof and prints the same three standard axioms. This tests the casts and the extra prime in the nontrivial cofactor with a real approximation leaf.

## 7. Hail external replay

The package-level builds use fresh detached checkouts under `~/p60-ext-replay/`, the toolchains named by the checked-in `lean-toolchain` files and the existing local Mathlib download cache. Both manifest Mathlib revisions match the actual dependency Git HEAD. The replay uses `export PATH="$HOME/.elan/bin:$PATH"`, `lake exe cache get`, `lake build`, `lake env lean` for the audit files, and `lake env leanchecker -v` with explicit module arguments.

- **Krisman.** Pin `7c531763a45e8d40ad13b902afd3579614e035c6`. Remote `master` and remote HEAD point to this exact commit on 2026-12-11. The Git log shows the initial commit and no subsequent commit. The PDF explicitly points to its abbreviated SHA. The `MuBLog` Lake package builds its library using the vendored `OAI017ReviewDelivery` at `vendor/rational_log`. Lean 4.34.1, x86_64 Linux Release, compiler commit `5045d0056413266e57c625dcd7c365b10e377c52`. Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612`. Whole-word scan of all 912 tracked `.lean` files including the vendor subtree for `axiom`, `sorry`, `admit`, `native_decide`, `unsafe`, `implemented_by`, and `ofReduceBool` gives five lines, all comments in `AdapterAxiomAudit.lean`, `DistinctMultiplicativeAmple.lean`, `DistinctMultiplicativeGlobal.lean`, `DistinctMultiplicativeStatement.lean` and `Round2MainTypeChecker.lean` (zero `ofReduceBool` hits). The Mathlib cache step used 99.54 s and decompressed 8,907 existing entries. [Pinned repository](https://github.com/telaviv/log-base-b-irrationality-exponent/tree/7c531763a45e8d40ad13b902afd3579614e035c6) · [Current Hexagon deposit](https://hexagonmath.org/2612.00426v1)
- **Yu.** Pin `96ae451c6e9d88c68289832334c981ebd6b1bf74`. Remote `main` and remote HEAD are `9b4e21975e43765af5216efa79ad3649b7512a94` on 2026-12-11. The subsequent commits are `76f2f26` (follow-up arXiv link), `e7983df` (citation metadata), `c6867a0` (Paperlane report) and `9b4e219` (Paperlane badge). They touch only `CITATION.cff`, `README.md`, `docs/README.md`, `paper/main.html` and `scripts/export_paper.py`. The pinned Lean sources, toolchain, Lake files and authoritative TeX are byte-identical at remote HEAD. The `piPower` Lake package sets `srcDir := "lean"` and `fixedToolchain := true`, and builds the `PiPower` library with `Main` and the vendored `OAI` modules. Lean 4.36.0, x86_64 Linux Release, compiler commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. The same whole-word scan of all 873 tracked `.lean` files including `lean/OAI` gives zero matches. The Mathlib cache step used 75.96 s and decompressed 9,116 existing entries. [Pinned repository](https://github.com/YinkaiYu/pi-base-b-irrationality-exponent/tree/96ae451c6e9d88c68289832334c981ebd6b1bf74) · [Default-branch comparison](https://github.com/YinkaiYu/pi-base-b-irrationality-exponent/compare/96ae451c6e9d88c68289832334c981ebd6b1bf74...9b4e21975e43765af5216efa79ad3649b7512a94) · [Current Hexagon deposit](https://hexagonmath.org/2612.00356v3)

The Hail fetch gave PDF SHA-256 `07cd587c93d3ac4f8d9ab05e5a5956a231908aa44b0b08fcf0b231988ea1d07f` for Krisman v1 and `8d63667b233fac2d3cff16bfa3e868db16e35c690e10e59bfc54549950082f02` for Yu v3, matching the Phase 46 record. The current deposits still list those versions. The later Yu and Krisman Ridout papers extend the results in separate deposits. Paperlane independently reports Yu builds for both his pin and the current default branch. That entry is third-party evidence distinct from the Hail replay. The Phase 46 local attempts audited narrower modules after their builds stalled before the final declarations. [Yu follow-up](https://arxiv.org/abs/2612.11441) · [Krisman follow-up](https://hexagonmath.org/2612.00577v1) · [Paperlane build history](https://pragyaangaur.dev/Paperlane/lean/YinkaiYu/pi-base-b-irrationality-exponent.html) · [Phase 46 replay scope](../phase46/s0-hexagon-preprints-audit-sol.md#lean-statement-and-dependency-audit)

The exact source declaration types used in the audit are as follows, with coercions displayed explicitly and `open Filter`.

~~~lean
def MuBLog.StatementB : Prop :=
  ∀ s : ℚ, 0 < s → s ≠ 1 → ∀ u : ℚ, u ≠ 0 → ∀ v : ℚ,
    ∀ S : Finset ℕ, ∀ ε : ℝ, 0 < ε →
      ∃ Q : ℕ, ∀ q : ℕ, Q ≤ q → q.primeFactors ⊆ S → ∀ p : ℤ,
        (q : ℝ) ^ (-(1 + ε)) <
          |((u : ℝ) * Real.log (s : ℝ) + (v : ℝ)) - (p : ℝ) / (q : ℝ)|

theorem MuBLog.theoremB : MuBLog.StatementB

theorem PiPower.prime_support_bound (S : Finset ℕ) (hS : ∀ r ∈ S, Nat.Prime r)
    (ε : ℝ) (hε : 0 < ε) :
    ∀ᶠ q : ℕ in atTop, q.primeFactors ⊆ S → ∀ p : ℤ,
      (q : ℝ) ^ (-(1 + ε)) < |Real.pi - (p : ℝ) / (q : ℝ)|

theorem PiPower.power_bound (b : ℕ) (hb : 2 ≤ b) (ε : ℝ) (hε : 0 < ε) :
    ∀ᶠ n : ℕ in atTop, ∀ p : ℤ,
      ((b ^ n : ℕ) : ℝ) ^ (-(1 + ε)) < |Real.pi - (p : ℝ) / (b ^ n : ℕ)|
~~~

**Krisman replay result.** `lake build` exited 0 after 1,313.31 s. `lake env lean Phase60KrismanAudit.lean` exited 0 after 9.13 s. It printed `MuBLog.StatementB : Prop` and `MuBLog.theoremB : MuBLog.StatementB`, unfolded `StatementB` to the type above and checked the instance for \(3\ln 2\) on \(\{2,3\}\). Both declarations independently printed `[propext, Classical.choice, Quot.sound]`. `lake env leanchecker -v MuBLog.Statements MuBLog.Final` exited 0 after 26.01 s. This replays the declarations defined in the two target modules against their imports. The preceding build compiled the pinned upstream project and its vendored dependency using cached Mathlib. The Lean 4.34.1 kernel thus checks the external logarithm leaf at this pin. The transcript hashes are `db2573bbec7af3202bca535058346cf8716d37adf8b5cf5483c03a1d0e3ea978` for `krisman-axioms.log` and `848f7826d990ae1d107276223fe40f820e202685de1e328838406aae18946485` for `krisman-leanchecker.log`, both under `~/p60-ext-replay/`.

**Yu replay result.** `lake build` exited 0 after 2,116.44 s. `lake env lean Phase60YuAudit.lean` exited 0 after 5.72 s, printed the two declarations at the types above and checked the exact `SmoothBound Real.pi` proposition and the base-16 instance of the power bound. Both declarations independently printed `[propext, Classical.choice, Quot.sound]`. `lake env leanchecker -v Main` exited 0 after 10.05 s, replaying the `Main` declarations against their imports compiled in the preceding build, with cached Mathlib. The Lean 4.36.0 kernel thus checks the external \(\pi\) leaves at this pin. The transcript hashes are `0538a9f25289f44165b1cbb2d0edc965bd568ff9a619718e32ed1d09ad7ba71c` for `yu-axioms.log` and `e159814ea5aa587331297f6fa4644918f5c86603aeca1dda8b6ce03492a9102c` for `yu-leanchecker.log`, both under `~/p60-ext-replay/`. Both checkouts retained their exact pins and had zero tracked source changes after the audits.

## 8. Exact Python replay

**Finite certificate.** The [stdlib verifier](../../scripts/phase60_w1_a_allradix_sol.py) uses only integer and rational arithmetic. Its embedded AST audit rejects float and complex constants and constructor names or attributes, true division, including augmented division, and removable assertions. Ten rejection controls exercise the audit. The finite checks cover:

- 69,776 nonhit intervals from \(b\in\{2,3,4,6,10,16\}\), signed fractions of displayed denominators \(1,\ldots,24\) and indices \(0,\ldots,10\), including repeated rational presentations. Separate fixtures check equality at the threshold and a nonzero error with an unreduced witness.
- 924 affine waiting restarts and 27 exact arc-cost comparisons (three radices, three rational orbit periods and three block sizes), including the starting index, strict terminal fit, disjoint predecessor indices and arc lower bound.
- 21,868 intervals with at least one edge below \(4/17\), from base-4 distance orbits of fractions in \([0,1)\) of displayed denominator at most 92 over indices \(0,\ldots,9\). The script checks both run recurrences, the denominator-15 identity and the equality and quarter-threshold counterexamples.
- Seven packets \(q=3^a\), \(2\le a\le8\), checking all component denominators, the Taylor enclosure width and the strict comparison \(Q^3 E_q^2<1\). It also checks the integer induction inequalities for \(q^2\le2^q\) through \(q=300\).

From the repository root on Windows, run `python -I -B scripts/phase60_w1_a_allradix_sol.py` and `python -I -B -O scripts/phase60_w1_a_allradix_sol.py`. On Hail the same source bytes in `~/p60-ext-replay/` were executed with `python3 -I -B` and `python3 -I -B -O`. All four executions exited 0. Windows CPython 3.13.13 AMD64 and Hail Linux CPython 3.14.4 x86-64 gave the same raw stdout bytes without newline normalization.

- Input, 10,887 bytes, SHA-256 `c8d6154b8215c2f027d4b9c17ead486d28a7ad68e4acb9bd35f98e8f684ef3d8`.
- Stdout, 177 ASCII bytes, SHA-256 `13526f3afbc30e6d5a77916499e3c093c5258f1ca2e4a6e2082b89f945f2de78`.
- Stderr, zero bytes, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

These executions certify the stated finite arithmetic. The infinite implications are the analytic inputs and the arguments in §§1–4.
