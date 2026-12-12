# Confirmed hexadecimal escapes of π and the discrepancy gap in every radix

**Paper proof.** A long interval on which the rounded BBP head and the true Machin rounding never confirm an escape from a specified hexadecimal symbol gives one rational approximation to π. Confirmation costs at most the last row of the interval. Consequently the confirmed escape count inherits the **full** coefficient \(1/\log M\), where \(M=7.1032053341370017275\ldots\) is Zeilberger and Zudilin's published upper bound on \(\mu(\pi)\). With Yu's fixed-prime-support bound, even the *minimum confirmed escape count* over the fifteen candidate symbols diverges on every fixed proportional window and grows faster than \(\log N\) on prefixes.

Phase 60 Wave II, exchanges A and E. Verified mathematics `3d2f23779f8f7aca95a7f16a57007949ee0d33fb`, Phase 59 verification receipt `28da3c13618aadf70d8c002d9a2c02e8aaaef29e`. All logarithms are natural. The source and replay checks below were made on 2026-12-11. [Track A, §§1–3 and Hail receipt](w1-a-allradix-logpi-sol.md) · [Track E, §§1–3](w1-e-direct-pie-astra.md) · [Track E review, Minor 3](r1-e-direct-pie-review-neon.md)

## 1. Four counts on the same rows

Let \(c_j=4/(8j+1)-2/(8j+4)-1/(8j+5)-1/(8j+6)\), \(H_n=\sum_{j=0}^n16^{n-j}c_j\), and \([x]=\lfloor x+1/2\rfloor\). Use the actual BBP and Machin identities for π. Put \(r_n=[H_n]\) and \(m_n=[16^n\pi]\), the latter independently accessible through \(16\arctan(1/5)-4\arctan(1/239)\). Write \(d_n=r_n-16r_{n-1}\), \(g_n=m_n-16m_{n-1}\), \(e_n=16^n\pi-r_n\) and \(\chi_n=m_n-r_n\). The BBP truncation error is \(0<\tau_n=16^n\pi-H_n<\beta_n=1/[64(n+1)^2]\). Hence \(|e_n|\le1/2+\beta_n\), \(\chi_n\in\{0,1\}\), and \(-8\le d_n,g_n\le 8\) for \(n\ge1\). For the last bound use the centered rounding errors, \(H_n=16H_{n-1}+c_n\), and \(0<c_n<1/2\) for \(n\ge1\). [BBP identity and tail estimate](../phase59/w1-e-direct-pie-astra.md#5-the-rounded-bbp-numerator-and-the-sparse-π-control)

Both identities used here have elementary checks. Integrating the geometric series on \(0\le x\le1\) gives \(\sum_{j\ge0}16^{-j}c_j=\int_0^1(4-2x^3-x^4-x^5)/(1-x^8/16)\,dx\). An antiderivative is \(2\log((2-x^2)/(x^2-2x+2))+4\arctan(x-1)\), with endpoint difference π. Positivity and \(c_j<15/(64j^2)\) for \(j\ge1\) follow by expanding around \(1/(8j+4)\). The numerator gaps with their multiplicities sum to \(4\cdot3+1+2=15\). Summing the tail gives \(\beta_n\). For \(a=\arctan(1/5)\), doubling gives \(\tan(2a)=5/12\) and \(\tan(4a)=120/119\), with \(4a\in(\pi/4,\pi/2)\). Subtraction then gives \(\tan(4a-\pi/4)=1/239\).

For a finite integer interval \(I\subseteq[1,\infty)\), take \(h\) in \(\mathcal H=\{-7,-6,\ldots,7\}\). Define

\[
\begin{aligned}
 C(I)&=\#\{n\in I:r_n\not\equiv0\pmod {16}\},\\
 U_h(I)&=\#\{n\in I:r_n=m_n,\ r_n\not\equiv h\pmod {16}\},\\
 L(I)&=\min_{h\in\mathcal H}\#\{n\in I:d_n\ne h\},\qquad
 W(I)=\min_{h\in\mathcal H}U_h(I).
\end{aligned}
\]

For literal π, \(C(I)=\#\{n\in I:d_n\ne0\}\) because \(|d_n|\le8\). Write \(U=U_0\) for the Machin-confirmed active count. A residue \(8\) escapes **every** \(h\), including when the signed increment is \(-8\). Each of the other residues has a unique signed representative in \(\mathcal H\). Thus \(W\le U\le C\), \(W\le L\le C\). \(W\) asks for a lower bound for every candidate separately. Different candidates may have different witness rows. A subscript \(N\) means \(I=[1,N]\).

At a crossing the true phase is \(k+1/2+u\), \(0\le u<\tau_n\). Then \(r_n=k,m_n=k+1\), and both next integers equal \(16k+8\) because \(16u<1/4\). The successor is a confirmed escape for every candidate. If \(V_h(I)\) counts rows where either residue differs from \(h\bmod16\), charging each counted crossing to its successor gives \(U_h\le V_h\le2U_h+1\). More importantly, if a contiguous interval has **no** confirmed \(h\)-escape, every row before its last is free of crossings and has \(d_n=h\). This localization is the extra information needed to retain the full logarithmic coefficient.

## 2. One approximation for each constant run

**Paper proof.** If \(d_{s+1}=\cdots=d_t=h\), then iterating \(e_{n-1}=(e_n+d_n)/16\) gives

\[
 \pi-\frac{15r_s+h}{15\cdot16^s}
 =16^{-t}(e_t-h/15),\qquad
 |e_t-h/15|\le\tfrac12+\tfrac1{64}+\tfrac7{15}<1.                 \tag{1}
\]

This includes \(t=s\). The displayed denominator for \(h=0\) reduces to the presentation \(16^s\). In particular the A3 approximation for an inactive run is the \(h=0\) case. The finite roster of other symbols costs only a fixed cofactor. If \((s,t]\) has no confirmed \(h\)-escape and \(t>s\), (1) applies through at least \(t-1\).

**Conditional.** Suppose the applicable denominators \(Q_s=15\cdot16^s\) eventually satisfy \(\lvert\pi-p/Q_s\rvert\ge c Q_s^{-\nu}\) for all integers \(p\), some \(c>0\) and fixed \(\nu>1\). A quiet \((s,t]\) for \(U_h\) then has
\(t-1<\nu s+\nu\log_{16}15-\log_{16}c\). Thus for every start \(s\) there is a confirmed escape in \((s,\nu s+B]\), with a constant independent of \(h\). A larger \(B\) absorbs all early starts by using a witness after the cutoff. Iterating at the witness row gives a \(j\)-th witness by \(\nu^j(s_0+B/(\nu-1))\). Consequently
\[
 W_N\ \ge\ \frac{\log N}{\log\nu}-O_{\nu,c,\pi}(1).               \tag{2}
\]
There are only fifteen symbols, and the same bound holds before taking their minimum. This proof also bounds the last incomplete gap.

**External input, published.** Let \(M=1+B/A\), where \(B\) and \(-A\) are the exponential growth rate of the cleared integer coefficient and the limsup exponential rate of the cleared linear form in the final calculation of Zeilberger and Zudilin. Their respective values are \(B=11.613890045331\ldots\) and \(-A=-1.90291648559998\ldots\). They prove \(\mu(\pi)\le M\), with \(M=7.10320533413700172750577342281\ldots<u=7.103205334138\). Each fixed \(\nu>M\) gives the stated error bound for all sufficiently large denominators. Reduction of a presentation only strengthens it, and finitely many small reduced denominators have positive distance from π in any bounded range. This is the sole Diophantine input in the published-only conclusion. [Zeilberger and Zudilin, *Moscow J. Combin. Number Theory* 9 (2020), 407–419](https://doi.org/10.2140/moscow.2020.9.407) · [Authors' final formula, p. 13](https://sites.math.rutgers.edu/~zeilberg/mamarim/mamarimPDF/pimeas.pdf#page=13)

**Paper proof, without December preprints.** For each \(A=C,U,L,W\),
\[
 A_N\ \ge\ \frac{\log N}{\log u}-O_\pi(1),\qquad
 \liminf_{N\to\infty}\frac{A_N}{\log N}\ \ge\ \frac1{\log M}.    \tag{3}
\]
Take \(\nu=u\) for the additive-constant statement and then \(\nu\downarrow M\) for the liminf. The arbitrary-window factor-two inequality alone gives \(1/(2\log M)\) for \(U\). The quiet-run proof improves that coefficient to \(1/\log M\) for all four counts. On \(I_T=[T,(1+\eta)T]\cap\mathbb Z\) it also gives at least \(k\) witnesses per candidate eventually for each fixed \(k\ge1\) satisfying \(M^k<1+\eta\). Iterate with \(M<\nu<(1+\eta)^{1/k}\), starting at \(\lceil T\rceil-1\). A single fixed wait slope permits geometric witness sequences with bounded counts per proportional window.

**External input, preprint.** Yu v3, Theorem 1.2, gives the strict bound \(q^{-1-\epsilon}\) for every numerator and every sufficiently large \(q\) supported on a fixed finite prime set, for each \(\epsilon>0\). For (1) take \(S=\{2,3,5\}\). For \(h=0\) his Theorem 1.1 at base 16 suffices. Track A's Hail build and `leanchecker` replay cover both declarations at `96ae451c6e9d88c68289832334c981ebd6b1bf74`, Lean 4.36.0. This exchange rechecked the Hail logs with SHA-256 hashes `0538a9f25289f44165b1cbb2d0edc965bd568ff9a619718e32ed1d09ad7ba71c` (declarations and standard axioms) and `e159814ea5aa587331297f6fa4644918f5c86603aeca1dda8b6ce03492a9102c` (kernel replay). The exchange deductions are paper arguments. [Yu v3, Theorems 1.1–1.2](https://hexagonmath.org/pdf/2612.00356v3#page=2) · [Pinned Lean statement](https://github.com/YinkaiYu/pi-base-b-irrationality-exponent/blob/96ae451c6e9d88c68289832334c981ebd6b1bf74/lean/Main.lean#L23) · [Track A replay receipt](w1-a-allradix-logpi-sol.md#7-hail-external-replay)

**Paper proof, with Yu.** For every real \(K>0\) there exists \(N_0(K)\) such that \(W_N>K\log N\) for every integer \(N\ge N_0(K)\), by (2) at a sufficiently small fixed \(\nu-1>0\). For every fixed \(\eta>0\) and integer \(k\ge1\) there exists \(T_0(\eta,k)\) such that \(W(I_T)\ge k\) for **every real** \(T\ge T_0(\eta,k)\). Choose \(1<\nu<(1+\eta)^{1/k}\) and iterate the every-start wait \(k\) times. All four counts thus tend to infinity on every proportional window, and all four counts divided by \(\log N\) tend to infinity on prefixes. In particular \(L_N/\log N\to\infty\) even though the modal symbol can change with \(N\). No uniform cutoff over shrinking \(\eta\) is required.

## 3. Which normalization measures which conclusion?

Write \(D_N(x;b)\) for extreme interval discrepancy of \(\{b^nx\}\), \(0\le n<N\), and \(D^-(x;b)=\liminf_N D_N(x;b)\). Thus \(1-D_N\) is the infimum of \(|I|+\#\{\text{outside }I\}/N\) over circular arcs \(I\). Define \(F_b(N;x)=N(1-D_N(x;b))/(\log N)^2\) for \(N\ge2\).

**Paper proof, each fixed integer \(b\ge2\).** Put \(z=(b-1)\pi\), \(s_b=1/(b+1)\). A hit at \(j\) means \(\|b^j z\|\ge s_b\), where \(\|\cdot\|\) is distance to the nearest integer. A hit-free integer interval \([p,t]\) gives \(|z-M'/b^p|<s_b b^{-t}\). Indeed the successive nearest integers have integer defect of magnitude \(<(b+1)s_b=1\). For π itself this approximant has displayed denominator \((b-1)b^p\). The published input gives a hit by \(\nu p+O_{b,\nu}(1)\) for each \(\nu>M\). Yu gives this for **each** \(\nu>1\), fixing the prime divisors of \(b(b-1)\) first. Apply the Phase 56 disjoint-hit packing theorem for that slope, then take \(\nu\downarrow M\) or \(\nu\downarrow1\), respectively. The results are
\[
 \liminf_{N\to\infty} F_b(N;\pi)\ \ge\
 \frac{1}{\log b\,\log M}\quad\text{(Zeilberger–Zudilin only)},\qquad
 F_b(N;\pi)\longrightarrow+\infty\quad\text{(with Yu)}.          \tag{4}
\]
Here the general wait-to-discrepancy implication is **Kernel-verified** and its application to π is **Paper proof using External input**. [Single-slope packing](../../NormalityChecker/Phase56ClassicalRecurrence.lean#L1089) · [All-slope packing](../../NormalityChecker/Phase56ClassicalRecurrence.lean#L1181)

At \(b=2,16\) the coefficients in (4) are \(1/(\log2\,\log M)\) and \(1/(4\log2\,\log M)\). There are \(4N\) binary shifts for \(N\) hexadecimal rows. If the binary gap is reported as \(N(1-D_{4N}(\pi;2))/(\log N)^2\), the coefficient is divided by four since \(\log(4N)/\log N\to1\). This gives the hexadecimal coefficient with that choice of units. Counts through \(N\) in (3) always count hexadecimal rows.

**Paper proof, positive density.** Track E gives the two distinct tests
\[
 \begin{aligned}
 D^-(\pi;2)<1 &\ \Longleftrightarrow\ \limsup C_N/N>0
                 \ \Longleftrightarrow\ \limsup U_N/N>0,\\
 D^-(\pi;16)<1 &\ \Longleftrightarrow\ \limsup L_N/N>0
                 \ \Longleftrightarrow\ \limsup W_N/N>0.
 \end{aligned}                                                     \tag{5}
\]
For the binary test, \(C_N\le\sum|d_n|\le8C_N\) and \(15S_N-3/2<\sum|d_n|<17S_N+3/2\), where \(S_N=\sum_{j<N}\|16^j\pi\|\). On the \(4N\) binary shifts the pairs starting at \(4j\) give \(1-D_{4N}\ge S_N/(4N)\). When \(S_N=o(N)\), the inequalities \(\|2^{4j+i}\pi\|\le2^i\|16^j\pi\|\) for \(0\le i<4\) give concentration at zero, including the intermediate prefixes. For the hexadecimal test a short arc containing an adjacent pair is close to a fixed point \(h/15\bmod1\). The integer increment between two phases in that arc equals \(h\). Conversely \(k\) successive copies of \(h\) put the initial phase within \(16^{-k}\) of \(h/15\bmod1\) by (1). Quantitatively, for \(1\le k\le N\),
\[
 \min\{1/64,(L_N-1)/(2N)\}\le1-D_N(\pi;16)
 \le 2\,16^{-k}+(kL_N+k)/N .
\]
Finally \(L_N\le2W_N+1\) by applying the union comparison to a minimizing confirmed candidate. [Track E, short-arc bounds and residue tests](w1-e-direct-pie-astra.md#2-which-radix-does-the-statistic-detect)

The unwrapped identity \(d_n-g_n=16\chi_{n-1}-\chi_n\) gives signed agreement precisely when \(\chi_{n-1}=\chi_n=0\). A crossing at \(j\) has no successor crossing at \(j+i\) while \(i\ge1\) and \(16^i\beta_j\le1/2\). Indeed the new fractional part is below \(1/2\), with the BBP tail too small to round below its floor. Thus the dyadic block \([T,2T]\) has \(O(T/\log T)\) crossings, and their prefix count is \(o(N)\) by summing blocks. Deleting edges incident to crossings changes each of the fifteen escape counts by \(o(N)\), uniformly in \(h\). Equation (5) therefore holds with \(C_N\) replaced by the number of **agreeing nonzero signed increments**, and \(L_N\) replaced by \(\min_h\#\{n\le N:d_n=g_n,\ d_n\ne h\}\) on rows \(1,\ldots,N\). The binary observable only tests zero. In hexadecimal a constant nonzero increment can concentrate phases at its own fixed point, so escapes must be measured against every candidate. The same subsequence of prefixes must work for all fifteen candidates.

## 4. One sparse origin satisfying all the hypotheses

**Paper proof.** Given any positive nondecreasing \(G(N)\to\infty\), one can choose a single transcendental \(y_8=3+8(y-3)\) with \(\mu(y_8)=2\) satisfying every fixed finite-prime-support bound. For this **same** \(y_8\), (4)'s divergence holds for every fixed \(b\ge2\). Its spliced head and same-origin rounding give \(W_N/\log N\to\infty\) and \(W(I_T)\to\infty\) for every fixed \(\eta>0\). Yet \(D_N(y_8;2)\to1\), \(D_N(y_8;16)\to1\), and its agreeing nonzero signed increments eventually disappear.

Here is how the simultaneous quantifiers enter. In the shell \([2^j,2^{j+1})\) of hexadecimal positions choose one digit 1 uniformly in the middle half of each of \(k_j\) consecutive nearly equal cells and fill the other positions with zero. Track E takes \(k_j=\max(1,\min(j,\lfloor\sqrt{G(2^{\lfloor j/2\rfloor})}\rfloor))\), starting at \(j=4\), with integer part 3. The number of complete cells in every fixed proportional window tends to infinity. Consecutive spikes at scale \(t\) are separated by \(\gg t/\log t\). The number of spikes through \(N\) is \(O((1+\sqrt{G(N)})\log N)\) and also \(O((\log N)^2)\).

For \(16^n\le q<16^{n+1}\), fix \(0<\epsilon<1\) and condition on all cells except complete cells in \((n,(1+\epsilon/2)n]\). There are \(k\to\infty\) free cells with at least \(\sqrt n\) choices each. Their possible values of \(y\) lie in a translate of an interval of width \(16^{-n}/15\) and are separated by \(16^{-\lfloor(1+\epsilon/2)n\rfloor}\). For each \(q\) only \(O(1)\) numerators can come within \(q^{-1-\epsilon}\) of the possible values, and each such approximation interval admits at most one choice vector eventually. The shell has \(O_S((n+1)^{|S|})\) smooth denominators. The total bad probability bound is summable because the cost per vector is at most \(n^{-k/2}\). For ordinary exponent use free cells with positions \(2n+3,\ldots,\lfloor(2+\epsilon/2)n\rfloor\). Their range, enlarged on both sides by \(16^{-(2+\epsilon)n}\), has width strictly below \(16^{-2n-2}\) eventually. Two distinct rationals in the entire denominator shell differ by at least that amount. For the single possible rational its approximation interval again admits at most one vector. The same summability argument works over all denominators. Intersect these probability-one events over finite \(S\) and rational \(\epsilon>0\) below one. The product distribution is nonatomic, so transcendental choices remain. Dirichlet gives the opposite inequality \(\mu(y)\ge2\). [Track E, construction and both shell estimates](w1-e-direct-pie-astra.md#3-a-sharp-obstruction-to-a-faster-count-from-approximation-exponents)

For \(y_8=8y-21\), use \(|y_8-p/q|=8|y-(p+21q)/(8q)|\), adjoin 2 to the support, and apply any smaller positive error exponent to absorb the fixed factor. The unrestricted upper bound transfers in the same fashion. Use §3's hit argument with \(x=y_8\) in place of π and \(Q=(b-1)b^p\). Since the smooth bounds hold on this single real for all finite supports, this proves all-radix divergence simultaneously in the stated fixed-base sense.

Apply the BA-269 splice to \(y_8\) itself. It preserves each literal prefix lcm of reduced whole coefficients and the original slotwise prime principal parts in the band \(3n<p\le4n\), altering only \(O(\log N)\) entry coefficients through \(N\). The adjusted head \(H'_n\) satisfies \(16^ny_8-H'_n=\tau_n+O(\exp(-c n))\) for some \(c>0\). Indeed an entry grid of size \(\exp((3/2+o(1))a)\) compensates for at most \(16^{a/2}\) propagation after entry \(a\). The prime number theorem is the classical input to this construction. The tail satisfies \(\tau_n\asymp(n+1)^{-2}\) by the first summand \(16^{-1}c_{n+1}\) and the upper tail estimate. A digit 8 at \(t\) puts the preceding fractional part at \(1/2+o(t^{-A})\) for every fixed \(A>0\) by spike separation. At other late rows the next digit is zero and the fractional part is at most \(1/30\). Thus eventually \([H'_n]=\lfloor16^ny_8\rfloor\), whereas the nearest integer to \(16^ny_8\) rounds up exactly before a spike. [BA-269 packet construction and error bound](../phase58/w1-d-euler-pi-astra.md#4-a-common-origin-counterexample-with-the-exact-bbp-lcm-at-every-row)

At each late spike \(t\), the two signed pairs \((d_{t-1},g_{t-1})\) and \((d_t,g_t)\) are \((0,1)\) and \((8,-8)\). All other late pairs are \((0,0)\). Each spike contributes one common active row, one escape from every candidate, and two union-active rows on a complete pair. Zero is modal on sufficiently long prefixes and fixed proportional windows since the minimum spacing between successive late spikes tends to infinity. Up to bounded endpoint and initial terms \(C,U,L,W\) all equal the spike count. Thus all four have the window and prefix divergences, with \(o(G(N)\log N)\) counts through \(N\) and \(o(G(T))\) on \(I_T\). For base 16 the spikes are at \(t\), and for base 2 the single bit is at **\(4t-3\)**. In either radix take \(k=\lceil\log_b N\rceil\). At most \(k\) shifts per spike through \(N+k\) can see it in their next \(k\) digits. Every other shift is in an arc of length \(b^{-k}\) at zero. Since spike counts are \(O((\log N)^2)\), \(1-D_N=O((\log N)^3/N)\). These estimates give the two limits \(D_N\to1\) alongside \(F_b\to\infty\).

**Scope of the obstruction.** Any implication using only the smooth inequalities, a finite ordinary exponent upper bound down to 2, the preserved lcms and slot principal parts, and the structural same-row factor-two comparison must hold for this control. It therefore cannot force a positive density in (5) or a positive lower discrepancy gap in either radix. At every spike the confirmed residue 8 hides opposite signed increments. On literal π, a positive upper density of signed agreements escaping zero would settle the binary target. A positive upper density of agreements escaping the best of all fifteen symbols would settle the hexadecimal target. Showing an isolated violation of the sparse crossing pattern only distinguishes the pattern. It supplies no density estimate.

The companion on \(y_8\) rounds its **own** true phase. The fixed unadjusted Machin formula rounds π. In fact \(16^n\pi-H'_n=16^n(\pi-y_8)+o(1)\), which leaves the shrinking literal BBP tail window for all large \(n\) when \(y_8\ne\pi\). These targets already differ in their early digits. Consequently a universal claim of indistinguishability allowing the fixed absolute Machin evaluation would be false. **Open.** The positive upper densities in (5) for literal π remain unresolved here, with either choice of Diophantine input.

## 5. Euler's either-endpoint share

**Paper proof using Track E's spacing lemma.** On the greedy chain for \(e\) keep the covered dyadic tubes with \(0\le\kappa<(\log2)/2\) and the annuli \([8\cdot8^j/7,7\cdot8^j/4]\), \(0<\delta\le1/8\). The latter have lower natural density \(17/224\) among integer labels. An arrival is marked when covered and incident to an exceptional departure edge. For \(r=1,2\), the spacing lemma forbids two covered vertices at distance \(r\) joined entirely by exceptional edges, on sufficiently late chains. [Track E, spacing lemma and flag conventions](w1-e-direct-pie-astra.md#5-counting-marked-jumps-outside-the-dyadic-tubes)

1. Send every marked arrival in a block of \(L\ge1\) arrivals across one incident exceptional edge.
2. By \(r=1\), its image is unmarked or one of the two exterior neighbors.
3. By \(r=2\), two marks cannot have the same image. Thus \(m\le L-m+2\) and \(m\le\lfloor L/2\rfloor+1\).
4. Cover arrival 1 and all even arrivals, and flag edge \(i\to i+1\) for even \(i\in[0,L]\). Both spacings hold and every covered arrival is marked, attaining the bound.

The sharp asymptotic share permitted by the masks is \(1/2\). For \(J\) total jumps take \(L=J-1\) interior arrivals and divide by \(J\). The bound applies also to the actual exceptional flags dominated by the enclosure flags. Attainment on Euler's actual chain remains open.

## 6. Finite certificate and replay

**Finite certificate.** The [standalone verifier](../../scripts/phase60_w2_ex_pi_ae_astra.py) uses standard-library integers and fractions. For π it encloses the unadjusted Machin formula by outward-rounded alternating sums and computes the BBP head independently from the reduced rational slots. It checks the centered-numerator residue modulo 16 for every row \(0,\ldots,192\) at both origins.

For the control, fix a positive-probability cylinder with one cell in shells \(j=4,\ldots,9\) (take \(G=1\) initially) and spikes at \(26,48,96,192,384,768\). The unknown tail after position 1023 is bounded by \(8/(15\cdot16^{1023})\). The interval calculation applies to **every continuation** of that cylinder and hence, by §4, to some \(y_8\) with all the infinite properties. It computes the packet lifts starting at 24, each rounded control head, and the independent same-origin target rounding. All 2,951 finite prime incidences pass the slot correction test and all 169 spliced heads on \(24,\ldots,192\) fail the fixed unadjusted Machin tail test.

The program reports \((C,U,L,W,\#\{d=g\ne0\})\) on matching prefixes through \(32,64,128,192\) and on the same prefixes after the packet initialization. On \(1,\ldots,192\) the literal result is \((179,179,174,174,179)\), and the control result is \((27,4,28,4,0)\). The control's first splice has an unwrapped increment outside \([-8,8]\) at 24, so a signed modal-escape count can exceed its residue activity on a full finite prefix. Before 24 its head coefficients still equal the literal ones. On the common stabilized interval \(25,\ldots,192\) the two results are \((155,155,154,154,155)\) and \((4,4,4,4,0)\). There, as for literal π, the residue and signed activity definitions coincide. Quiet-word endpoint tests include 180 literal and 220 stabilized control cases.

For the published constants, rational bounds on the log series put \(10^6/\log M\) in \([510061,510062)\) and \(10^6/(\log b\,\log M)\) in the unit bins starting at \(735863,464278,221517,183965\) for \(b=2,3,10,16\). The code checks the printed external bracket for \(M\) and rounds the logarithms outwards. For the smooth conclusion, the choice \(\nu=1+1/(bK)\) gives \(1/\log\nu>K\) and \(1/(\log b\,\log\nu)>K\) by \(\log(1+x)<x\), \(\log b<b\). Sixteen exact parameter cases test that normalization. The infinite approximation estimates come from the external theorems. Exhaustion of both Boolean masks on every length \(1,\ldots,10\) tests 2,796,200 cases before filtering. The observed maxima are \(1,2,2,3,3,4,4,5,5,6\).

From the repository root run

~~~sh
python -I -B scripts/phase60_w2_ex_pi_ae_astra.py
python -I -B -O scripts/phase60_w2_ex_pi_ae_astra.py
~~~

The embedded AST audit rejects floating and complex literals and constructors, true division, augmented true division and removable assertions. Ten rejection fixtures exercise it. Windows CPython 3.13.13 and Hail Linux CPython 3.14.4 each ran both modes. Hail executed identical source bytes from an anonymous memory file. All four processes exited 0, emitted byte-identical stdout and left stderr empty. The source hash agreed before and after.

- Source, 10,476 bytes, SHA-256 `05dc1bf4630a9311fe036286897ee12faafb6a2676aae5a7923ad1ec4d853bd4`.
- Stdout, 755 bytes, SHA-256 `a1dc3b93abb8ef0f73ff6b5df4bd5e487249faba6905cbe55d2e124a9f434eb4`.
- Stderr, zero bytes, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

The paper arguments received author self-review. The cited Wave I audit was a cross-provider AI review. Cross-provider review is not independent human peer review.
