# Phase 63 Wave II — Euler carry and discrepancy on a shared denominator

**Lean-supported paper proof.** For each smooth-23 radix \(b>1\) and \(x=(ae+c)/d\) with \(a,c\in\mathbb Z\), \(a\ne0\), \(d\in\mathbb N_{>0}\), the smooth-23 Euler floor gives an explicit finite lower bound for the discrepancy deficit in any sufficiently late window satisfying the finite guard hypotheses of §4. In doubling windows, retaining the integer miss count gives a phase-dependent improvement over the additive constant in Wave I G, with a positive gain on subsequences of horizons. In binary, a bounded-centered G witness has its E first hit beyond the common right endpoint. The binary shifted control with \(B=0\) escapes E's cutoff and has \(A_p\to+\infty\). Summing disjoint doubling windows gives a quadratic logarithmic prefix lower bound with one quarter of E's binary leading coefficient. The Phase 53 count strengthens that sum by more than any fixed multiple of \(\log N\).

Frozen inputs are [Wave I E](w1-e-euler-carry-astra.md), [Wave I G](w1-g-doubling-window-sol.md), [Track G finite results](search-runs.md#track-g), and [the existing smooth-23 theorem](../../NormalityChecker/ComplementaryRadixBounds.lean#L2089). Cross-model review is not independent human peer review.

## 1. Shared denominator, signed numerator, and cutoff

Write \(\|z\|=\min_{k\in\mathbb Z}|z-k|\). For an integer radix \(b\ge2\), a real \(x\), and every \(p\in\mathbb N\), use
\[
 v_p=(b-1)b^p,\qquad \delta_p=\|v_px\|,\qquad A_p=b^p\delta_p.
\]
For \(m\ge0,\ N\ge1\) integers, let \(W(m,N)=N(1-D_{[m,m+N)}(x;b))\), where \(D\) is extreme interval discrepancy of the fractional parts \(\{b^jx\}\) at the listed indices. Write \(W_T=W(T,T)\) and \(B_T=W_T-\tfrac12\log_b T\). Use \(T\) for the start and size of a doubling window. Its right endpoint, and the horizon of the corresponding E prefix comparison, is \(2T\).

**Kernel-verified.** For every fixed natural \(s>0\) and real \(\epsilon>0\), `euler_smooth23_floor_five_halves` returns an existential natural \(Q\) such that for every \(u,v\in\mathbb N\), \(q=s2^u3^v\ge Q\) implies \(q\|qe\|>5/2-\epsilon\).

**Lean-supported paper proof.** Reading the explicit witness out of the same proof (as in frozen G) gives
\[
 C=\lfloor576/\epsilon\rfloor+1,\qquad
 G\ge5,\quad 64s(G+1)^4<2^{G+1},\qquad
 J=\max(s+1,C,G),\qquad Q=\max(7,D_{J+1}).
\]
Here \(D_0=D_1=1,\ D_{j+1}=(4j+2)D_j+D_{j-1}\) for \(j\ge1\) are the full Padé denominators. One can find \(G\) by increasing from five. The ratio \(k^4/2^k\) decreases for integers \(k\ge6\), since \((7/6)^4<2\), and tends to zero. Thus the witness gives the tail bound used in Lean. For the Wave III finite interface, the existential \(Q\) suffices. [Lean theorem and proof](../../NormalityChecker/ComplementaryRadixBounds.lean#L2089)

**Lean-supported paper proof.** Fix \(b=2^i3^j\ge2\) with \(i,j\in\mathbb N\), and \(x=(ae+c)/d\) as above. Put \(s=|a|(b-1)\) and
\[
 q_p=|a|v_p=s b^p=s2^{ip}3^{jp},\qquad
 P=P(s,b,\epsilon)=\min\{p\in\mathbb N:s b^p\ge Q(s,\epsilon)\}.
\]
For bare Euler, \(q_p=v_p\) throughout. If \(k_p\) is any nearest integer to \(v_px\), put \(P_a=\operatorname{sgn}(a)(dk_p-cv_p)\). At this same \(p\) we have the exact signed identity and the residue restriction
\[
 q_pe-P_a=\operatorname{sgn}(a)d(v_px-k_p),\qquad
 P_a\equiv-\operatorname{sgn}(a)cv_p\pmod d.
\]
Consequently \(ds A_p=q_p|q_pe-P_a|\ge q_p\|q_pe\|\). For every \(p\ge P\) and \(0<\epsilon<5/2\), this gives \(A_p>\lambda_\epsilon=(5/2-\epsilon)/(ds)>0\). In a small-cost window the exponent is \(p=m+h\), where \(h\) is its first hit offset. The test is \(q_{m+h}\ge Q\); \(m\ge P\) guarantees it for every admissible \(h\).

Base **10 is excluded**. The exponent of 5 in \(s10^p\) grows with \(p\), and it is fixed in \(s'2^u3^v\) for each fixed \(s'\). The geometric statements apply to every integer radix, including 10. The arithmetic specialization here requires a smooth-23 radix.

**Paper proof.** E's signed calculation can also be fed into the span at this denominator. For any fixed pair \((q_p,P_a)\) from above and every \(k\ge2\) let
\[
 \sigma=(-1)^{k-1},\quad
 U=\sigma(D_{k-1}P_a-E_{k-1}q_p),\quad
 V=\sigma(E_kq_p-D_kP_a),\quad
 Z=q_p(q_pe-P_a).
\]
Here \(E_0=1,E_1=3\) with the same recurrence as \(D_k\). For \(x_k=D_{k-1}/D_k,\ z_k=D_{k-2}/D_{k-1},\ y_k=I_{k+1}/I_k\), E's determinant and integral give
\[
 \sigma(2Z-\sigma UV)=
 \frac{(4k+2+y_k)V^2-(4k-2+z_k)U^2-2UV}
 {(4k-2+z_k)(4k+2+x_k+y_k)}.
\]
The identity uses \(2q_p=UD_k+VD_{k-1}\), \(D_k I_k=2/(4k+2+x_k+y_k)\), and \(Z=\sigma Vq_p/D_k-\sigma(q_p/D_k)^2D_k I_k\). It therefore holds before any parity, odd numerator, or height assumption. E's subsequent dyadic carry exclusion uses additional hypotheses. At any \(p\), a bracket \([L,H]\) for \(e\) from adjacent Padé columns or the factorial series can certify the nearest affine numerator by testing the two endpoints in its nearest-integer cell. Then
\[
 \lambda_p^{\rm signed}=\frac{q_p}{ds}\min_{z\in[L,H]}|q_pz-P_a|
 \ \le A_p.
\]
The minimum is zero if the segment contains \(P_a/q_p\), and is otherwise attained at an endpoint. This is an exact rational improvement available at the actual numerator. The bracket can be refined for each finite \(p\) since \(a\ne0\) and \(e\) is irrational. In the formula below one may take the maximum of the signed lower bound and the smooth-23 bound wherever \(q_p\ge Q\). This calculation gives an effective lower bound without a uniform claim about which residue classes occur for affine Euler.

## 2. A finite integer profile and its doubling and proportional limits

**Paper proof.** Fix integers \(b\ge2,\ m\ge0,\ N\ge1,\ K\ge1\), a real \(x\), and nonnegative numbers \(\lambda_p\le A_p\) for \(m\le p<m+K\). Assume
\[
 2K<N-1,\qquad (b^{K+1}-1)K<(b-1)N .
 \tag{G}
\]
Then
\[
 W(m,N)\ \ge\
 \min\left(K,\ \min_{0\le h\le j<K}
       \left[j+\frac{\lambda_{m+h}N(b^{N-1-j}-1)}
                        {(b-1)b^{m+h}}\right]\right).
 \tag{1}
\]
In particular a constant floor \(\lambda\le A_p\) throughout these \(K\) indices gives
\[
 W(m,N)\ \ge\
 \min\left(K,\ \min_{0\le j<K}
       \left[j+\frac{\lambda N(b^{N-1-j}-1)}{(b-1)b^{m+j}}\right]\right).
 \tag{2}
\]
All tests and evaluations in (1)–(2) use integers and rationals for rational inputs \(\lambda_p\).

To prove (1), take a minimizing closed circular arc of length \(\ell<1\), with \(M\) misses, first and last temporal hits \(p=m+h,\ t=m+N-1-r\), and largest consecutive temporal hit gap \(g\). Wave I G proves attainment with \(W=M+N\ell\), counting repeats by index, and \(h+r\le M,\ g\le M-h-r+1\) when \(2M<N-1\). If \(W<K\), we have \(M\le K-1\) and \(\ell<K/N\). Now (G) gives adjacency and \(\ell(b^{g+1}-1)<b-1\). The G lift takes a residue from an adjacent pair, translates all hit lifts by that residue divided by \(b-1\), and forces successive translated lifts to differ from the appropriate \(b\)-power multiple by an integer of absolute value less than one. The first-to-last span therefore gives
\[
 A_p(b^{t-p}-1)\le b^p(b-1)\ell .
\]
Substitute \(A_p\ge\lambda_p,\ t-p=N-1-h-r\ge N-1-M>0\) and choose \(j=M\). The \(W\ge K\) case is immediate. For (2) the smallest value of the bracket for a fixed \(j\), with a constant floor, is at \(h=j\). This is the smallest coefficient obtainable at fixed \(M\) just from \(h+r\le M\); it puts all misses before the first hit. The factor \(b^{N-1-j}-1\) retains the last-hit endpoint exactly. [Frozen span and upper tail estimate](w1-g-doubling-window-sol.md#2-both-finite-estimates)

**Lean-supported paper proof.** For every \(0<\epsilon<5/2\), every \(m\ge P(s,b,\epsilon)\) and all \(N,K\) satisfying (G), substitute \(\lambda=\lambda_\epsilon\) into (2) to obtain the effective smooth-23 floor. In particular \((m,N)=(T,T)\) gives a lower bound on \(W_T\) and, after subtracting \(\tfrac12\log_b T\), on \(B_T\). For proportional windows with \(0<\alpha<\beta\) and \(T\in\mathbb N_{>0}\), use \(m=\lceil\alpha T\rceil,\ N=\lceil\beta T\rceil-m\) whenever \(N\ge1\). The same finite floor and cutoff apply with these integers.

**Paper proof.** For a fixed constant floor \(\lambda>0\), write
\[
 F_N(j)= j+C_N b^{-2j},\qquad
 C_N=\frac{\lambda N b^{N-m}}{b(b-1)} .
\]
The term in (2) is \(F_N(j)-C_N b^{-(N-1+j)}\). Its correction is at most \(C_N b^{1-N}\). The unrestricted minimum of \(F_N(j)\) over \(j\in\mathbb N\) occurs at the first \(j\ge0\) with \(C_N(1-b^{-2})b^{-2j}\le1\) by taking \(F_N(j+1)-F_N(j)\). Equality allows the next integer as well. This gives the finite comparison \(W\ge\min(K,\min_{j\ge0} F_N(j)-C_Nb^{1-N})\) on the same \(N\) and cutoff.

If \(N-m=O(1)\) as \(N\to\infty\), \(K=\lfloor(3/4)\log_b N\rfloor\) satisfies (G) for all sufficiently large \(N\). The above grid minimum is \(\tfrac12\log_b N+O(1)\), below \(K\). Define, with \(\theta\in[0,1)\),
\[
 z_N=\tfrac12\log_b N+\tfrac12(N-m),\qquad
 a_\lambda=\tfrac12\log_b\!\left(\frac{2\lambda\ln b}{b(b-1)}\right),
 \qquad H_\lambda=a_\lambda+\frac1{2\ln b},
\]
\[
 \Phi_b(\theta)=\min_{i\in\{0,1\}}
 \left[i-\theta+\frac{b^{-2(i-\theta)}-1}{2\ln b}\right].
\]
The real minimizer of \(F_N\) is \(z_N+a_\lambda\); monotonicity on either side restricts the grid minimum to its floor and ceiling, eventually both nonnegative. Thus, for every sufficiently large \(N\) on this schedule,
\[
 W(m,N)\ \ge\
 z_N+H_\lambda+\Phi_b(\{z_N+a_\lambda\})-C_N b^{1-N}.
 \tag{3}
\]
The continuous periodic phase term is zero at integers and positive at every other phase by strict convexity. In doubling windows \(z_T=\tfrac12\log_b T\), and writing \(\lambda_*=5/(2ds)\), for every \(\eta>0\) there is a \(T_0\) such that all integers \(T\ge T_0\) satisfy
\[
 B_T(x;b)\ \ge\ H_{\lambda_*}+\Phi_b(\{\tfrac12\log_b T+a_{\lambda_*}\})-\eta.
 \tag{4}
\]
To see this, choose \(\epsilon>0\) small using continuity of the logarithms and uniform continuity of the periodic term, then use \(P(s,b,\epsilon)\) and (3). The phase runs arbitrarily near each point of the circle as \(T\) increases, since \(\tfrac12\log_b T\) grows unboundedly in steps tending to zero. In particular there are subsequences with a fixed positive gain over frozen G's \(H_{\lambda_*}\). Phases can also approach zero, so this comparison alone leaves the additive liminf constant of G intact. This improves the finite transfer from the same arithmetic floor, whose value can independently be replaced by a stronger valid floor.

For \(\beta=2\alpha\), \(N-m\) is either \(-1\) or \(0\), so (3) keeps the rounding effect for each horizon. For \(\beta>2\alpha\), take \(K=\lfloor\log_b N-\log_b\log_b N-2\rfloor\). Eventually (G) holds, since \(K b^{K+1}\le N/b\). For each \(j<K\) the positive term in (2) grows uniformly to infinity faster than \(K\), because \(N-m\) grows linearly in \(T\) and \(2j=O(\log N)\). Hence \(W(m,N)\ge K\) eventually. For \(\beta<2\alpha\) the entry with \(j=0\) tends to zero, so the uniform arithmetic floor fed into (2) gives no growing estimate by that route. These are all consequences of the same \(q_p\) family, with no change to the approximation exponent.

For bare binary Euler, frozen G also records the existing dyadic floor \(9/2\). Its eventual lower bounds \(9/2-\epsilon\) can replace \(\lambda_\epsilon\) on \(q_p=2^p\) in the same profile and phase formula. This uses the dyadic floor's own cutoff. Equations (2)–(4) with \(5/(2ds)\) apply uniformly to the smooth-23 affine family at the shared smooth-23 cutoff. [Frozen G Euler arithmetic comparison](w1-g-doubling-window-sol.md#4-eulers-number-and-rational-affine-images)

## 3. E's restart at a G witness

**Lean-supported paper proof.** Fix a real \(H\). For bare binary Euler and every sufficiently large integer \(T\) with \(B_T\le H\), every minimizing arc yields \(p=T+h\) with
\[
 0<c_0\le A_p\le C_H,\qquad h=\tfrac12\log_2 T+O_H(1)
 \tag{5}
\]
for a fixed \(c_0>0\) and constants independent of \(T\). Indeed the lower floor applies once \(T\ge P\). Wave I G's equation (4) bounds \(A_p\) above by a constant times \(2^{-(M-h)}u2^{-2u}\), where \(u=T\ell\) and the constant depends on \(H\). The inverse span factor tends to one since \(t-p\ge T-1-M\). Since \(u2^{-2u}\) is bounded and tends to zero as \(u\to\infty\), the floor bounds both \(M-h\) and \(u\) above. The lower bound on \(B_T\) then proves (5) from \(W_T=h+(M-h)+u\).

Use E's binary first hit \(\tau(p)=\min\{j\ge p:\|2^je\|\ge1/3\}\). The E propagation inequality and \(\|2^pe\|=2^{-p}A_p\) give \(\tau(p)=2p+O_H(1)\). Therefore
\[
 \tau(p)=2T+\log_2 T+O_H(1)>2T
 \tag{6}
\]
for all sufficiently large \(T\) in this regime, at exactly the denominator \(2^p\) used by G. If the nearest numerator at \(p\) has \(g\) trailing zeros, the reduced exponent is \(n=p-g\) and the signed scaled errors satisfy \(Z_p=4^g Z_n\). The reduced numerator is nearest at \(n\). Along these witnesses \(n\to\infty\), since bounded \(n\) would give finitely many reduced rationals approximating the irrational \(e\) arbitrarily closely. Applying the same positive floor at \(n\) and (5) bounds \(g=O_H(1)\). The first hit from \(n\) is still \(\tau(p)\), since the intermediate errors are at most \(\|2^pe\|<1/3\). This also covers an E departing index \(u\) with reduced exponent equal to G's raw \(p\). For such an edge the nearest integer at every intermediate index from \(p\) to the exceptional \(u\) is the integer obtained by binary scaling, and the first hit is the same. E's comparison is on \(2^n\) only after this reduction or when \(g=0\).

At a common right horizon \(N=2T\), equation (6) places the associated restart \(v=\tau+K_{\rm E}\) beyond the endpoint. If the indices align on the greedy chain, this can only be the terminal step, outside the \(J-1\) completed edges in E's packing bound. If E's right horizon were \(N=T\), its departing indices and their reduced exponents would all be below G's first possible index \(p=T\).

**Paper proof.** For the whole-band use of E's cutoff (5), write \(X=\ln(2T)\), \(W_{\rm E}=2^{K_{\rm E}}\asymp 2T/X^3\), \(d_{\rm E}=2n-\tau\), and \(k_{\rm E}\) for the selected full Padé index. An odd carry in the passing band forces \(k_{\rm E}\ge256W_{\rm E}\); \(k_{\rm E}=O(u/\log u)\) then forces \(u\gg 2T/X^2\). Such lag-passing departures multiply their index by at least \(15/8\) until the stop, so only \(O(\log\log T)\) whole bands can be rejected this way. At a bounded-centered G witness, \(d_{\rm E}=O_H(1)\) at the corresponding reduced exponent; even when that puts individual power carries within E's exclusion range, (6) prevents charging a completed greedy edge. A first-to-last arc span does not prescribe the carry \(c\) or the exceptional status of the next E departure. [Frozen E cutoff and packing](w1-e-euler-carry-astra.md#3-a-signed-exclusion-on-the-actual-numerator)

## 4. Prefix summation

**Paper proof.** If a prefix of length \(N\) contains disjoint time windows of positive lengths, its normalized discrepancy deficit \(W(0,N)\) is at least the sum of their deficits. For a fixed arc its cost is length times \(N\) plus misses, and it splits additively over the subwindows and the leftover indices. Each subwindow cost bounds its own minimum, and the leftover cost is nonnegative. Now take \(k=\lfloor\log_2 N\rfloor\) and windows \([2^j,2^{j+1})\) for \(j=0,\ldots,k-1\). Whenever the eventual doubling floor holds with a fixed additive constant, as it does for the smooth-23 affine Euler family, this gives
\[
 W(0,N)\ \ge\ \sum_{j=0}^{k-1} W_{2^j}
 \ \ge\ \frac{\log_b 2}{4} k(k-1)-O(k)
 \ =\ \frac{(\ln N)^2}{4\ln 2\ln b}-O(\ln N).
 \tag{7}
\]

**Lean-supported paper proof.** For bare binary Euler, the Phase 53 count audited in frozen G gives, for each fixed real \(H\), \(\#\{1\le T\le X:B_T\le H\}=O_H(1+\log^* X)\). It counts bounded scaled distances at binary shifts and hence bounded-centered starts via (5) and the bounded multiplicity of \(T\mapsto p\): \(T+\tfrac12\log_2 T\) is increasing with step at least one. The count at \(T\le2^k\) is \(o(k)\). Since \(B_T\) is bounded below eventually, for each fixed \(H\) the average \(k^{-1}\sum_{j<k} B_{2^j}\) has lower limit at least \(H\). As \(H\) was arbitrary, that average tends to \(+\infty\), giving
\[
 \frac{W(0,N)-\tfrac14(\log_2 N)^2}{\log_2 N}\ \longrightarrow\ +\infty
\]
in the extended-real sense. The frozen count concerns binary Euler; it supplies no corresponding affine smooth-23 bound on bounded-centered starts. [Frozen G audit of the Phase 53 count](w1-g-doubling-window-sol.md#5-separate-audit-of-the-phase-53-binary-log-star-count)

**Paper proof.** E's packing and growth estimates at zero matched share already imply \(\liminf W(0,N)/(\log_2 N)^2\ge1\). The leading coefficient in the summed G floors is \(1/4\). The log-star count alone permits smaller-order corrections after summation: for example, the numerical excess profile \(B_T=\sqrt{\log_2 T}\) has finitely many starts below any fixed \(H\), and contributes \(O(k^{3/2})\) on the dyadic schedule. This is a comparison of the information in the bounds. Actual deficits can be larger, and the prefix may pay additional cost because one common minimizing arc has to serve all windows.

**Conditional.** A disjoint matching of at least \(\rho J-o(J)\) rejected E edges, for fixed \(\rho>0\), would improve E's coefficient by the formula in frozen E, equation (3). The slice where the sufficient cutoff can be applied to every carry is \(o(J)\); the prefix sum and the terminal-window separation give no positive share. **Open.** The matching inequality \(100M_N\ge J-1\) remains open on the literal E chain.

## 5. The shifted sparse control clears the floor

**Paper proof.** Take exactly E's binary control with \(B=0\):
\[
 r_0=33/32,\quad h_j=\lfloor\log_{r_0} j\rfloor,\quad m_j=j-h_j,\quad
 n_j=\lfloor(6/5)r_0^{h_j}2^{m_j}\rfloor,\quad
 s_j=n_j+\lfloor m_j/2\rfloor,\quad
 x_0=\sum_{j\ge170}2^{-s_j}.
\]
For every sufficiently large \(j\), the gaps grow and are at least three. For \(s_j\le p\le s_{j+1}-2\) the tail is below \(1/2\) and \(\{2^px_0\}\ge2^{p-s_{j+1}}\). At \(p=s_{j+1}-1\) the fractional part is \(1/2+o(1)\), and the distance to the nearest integer is at least \(1/3\) eventually. There \(2^{s_{j+1}-1}/3\ge2^{2s_j-s_{j+1}}\) by the gap bound. Thus for every \(s_j\le p<s_{j+1}\) and every sufficiently large \(j\),
\[
 A_p(x_0;2)\ge 2^{2s_j-s_{j+1}}.
\]
At \(p=s_j\), \(A_{s_j}=2^{2s_j-s_{j+1}}(1+o(1))\), since the tail beyond the next spike has relative size tending to zero.

On doublings \(m_{j+1}=m_j+1,\ n_{j+1}=2n_j+e_j\) with \(e_j\in\{0,1\}\), so
\(2s_j-s_{j+1}=2\lfloor m_j/2\rfloor-\lfloor(m_j+1)/2\rfloor-e_j=m_j/2+O(1)\).
On resets \(m_{j+1}=m_j\) and \(s_{j+1}/s_j\to33/32\), so \(2s_j-s_{j+1}\gg s_j\). Since \(r_0^{h_j}\asymp j,\ \log_2 s_j\sim j\), and \(p\asymp s_j\) uniformly in the block, there is a fixed \(c_1>0\) with
\[
 A_p(x_0;2)\ge c_1\sqrt{p/\log_2 p}
\]
for every sufficiently large \(p\). At \(p=s_j\) on infinitely many doublings this is the correct order. The restricted approximation exponent is still two: this bound implies \(\limsup(-\log_2\delta_p)/p\le1\) and the spike subsequence gives equality.

Use (2) in doubling windows with \(\lambda=c_2\sqrt{T/\log_2 T}\), where \(c_2>0\) is fixed and small enough for all first offsets. The choice \(K=\lfloor(7/8)\log_2 T\rfloor\) satisfies (G) eventually and lies above the grid minimum. The expression for \(F_T\) and optimization give
\[
 W_T(x_0;2)\ \ge\ \tfrac34\log_2 T-\tfrac14\log_2\log_2 T-O(1)
\]
for every sufficiently large \(T\). For the corresponding upper bound on infinitely many windows, take \(p=s_j\) on a doubling and \(h=\lceil\tfrac12\log_2(p A_p)\rceil\), \(T=p-h\). Eventually \(0\le h<T\). G's upper tail estimate gives \(W_T\le h+1/2\), proving the same centered growth up to a bounded term along that subsequence.

At the same \(q_p=2^p\) with \(p=s_j\), E's sparse departure \(u=s_j+K_{\rm E}-1\) has reduced exponent \(p\), first hit \(\tau=s_{j+1}-1\), and carry \(c=2^{K_{\rm E}-1}\). E's carry-grid exponent is zero on every sufficiently late doubling because \(d_{\rm E}=2s_j-s_{j+1}+1\ge0\). Its first threshold is \(512\,2^{2d_{\rm E}}\), at least \(2^{m_j+6}\), whereas the selected Euler Padé index is eventually between \(2^{m_j}\) and \(2^{m_j+1}\). Thus this control escapes E's sufficient cutoff and at the same indices clears every fixed positive bound on \(A_p\), including the smooth-23 Euler floor for binary denominators beyond each prescribed cutoff \(Q\). G's floor admits the control; the control has its own numerators and does not certify any literal Euler carry. [Frozen comparison of shifted and unshifted controls](w1-e-euler-carry-astra.md#4-what-the-sparse-replay-separates)

## 6. Exact Wave III handoff

**Paper proof.** The following are target signatures. Use the frozen G definitions `windowDeficit`, `scaledDist`, `sharpCoeff`, `eulerAffine` and `doublingCenter`. A new module can import `NormalityChecker.SharpTranslation` and `NormalityChecker.ComplementaryRadixBounds`. The endpoint exponents are natural numbers. The first theorem below states the profile by universal comparison, avoiding a public `Finset.min'` specification.

~~~lean
noncomputable def missCost (b m N h j : ℕ) (lam : ℝ) : ℝ :=
  (j : ℝ) + lam * (N : ℝ) * ((b : ℝ) ^ (N - 1 - j) - 1) /
    (((b : ℝ) - 1) * (b : ℝ) ^ (m + h))

theorem windowDeficit_ge_missCost_of_le
    {b m N K : ℕ} {x L : ℝ} {lam : ℕ → ℝ}
    (hb : 2 ≤ b) (hK : 0 < K) (hsize : 2 * K < N - 1)
    (hguard : (((b : ℝ) ^ (K + 1) - 1) * K) < ((b : ℝ) - 1) * N)
    (hfloor : ∀ h < K, 0 ≤ lam (m + h) ∧ lam (m + h) ≤ scaledDist b x (m + h))
    (hcap : L ≤ (K : ℝ))
    (hprofile : ∀ j < K, ∀ h ≤ j, L ≤ missCost b m N h j (lam (m + h))) :
    L ≤ windowDeficit b x m N := ...

theorem eulerAffine_scaledDist_smooth23
    {b i j : ℕ} (hb : 2 ≤ b) (hsmooth : b = 2 ^ i * 3 ^ j)
    {a : ℤ} (c : ℤ) (ha : a ≠ 0) {d : ℕ} (hd : 0 < d)
    {ε : ℝ} (hε : 0 < ε) :
    ∃ Q : ℕ, ∀ p : ℕ, Q ≤ a.natAbs * (b - 1) * b ^ p →
      ((5 : ℝ) / 2 - ε) / ((d : ℝ) * (a.natAbs : ℝ) * ((b : ℝ) - 1)) <
        scaledDist b (eulerAffine a c d) p := ...

theorem eulerAffine_windowDeficit_smooth23
    {b i j : ℕ} (hb : 2 ≤ b) (hsmooth : b = 2 ^ i * 3 ^ j)
    {a : ℤ} (c : ℤ) (ha : a ≠ 0) {d : ℕ} (hd : 0 < d)
    {ε : ℝ} (hε : 0 < ε) (hε' : ε < 5 / 2) :
    let lam := ((5 : ℝ) / 2 - ε) / ((d : ℝ) * (a.natAbs : ℝ) * ((b : ℝ) - 1))
    ∃ Q : ℕ, ∀ {m N K : ℕ} {L : ℝ},
      Q ≤ a.natAbs * (b - 1) * b ^ m →
      0 < K → 2 * K < N - 1 →
      (((b : ℝ) ^ (K + 1) - 1) * K < ((b : ℝ) - 1) * N) →
      L ≤ (K : ℝ) → (∀ j' < K, L ≤ missCost b m N j' j' lam) →
      L ≤ windowDeficit b (eulerAffine a c d) m N := ...
~~~

1. Prove the finite arc cost identity and both finite span bounds in frozen G §7. Use the precise guard \(((b:\mathbb R)^{g+1}-1)\ell<b-1\) with the largest temporal gap, or its version with \(g\) replaced by \(M+1\). Then prove the first signature with \(M<K,\ h\le M,\ t-p\ge N-1-M\) and positivity. The uniform profile substitutes \(h=j\) in the comparison by monotonicity. This finite route uses no logs or limits.
2. Prove the second signature directly from `euler_smooth23_floor_five_halves` at \(s=|a|(b-1)\). Rewrite \(q_p=s2^{ip}3^{jp}\) with `mul_pow` and `pow_mul`, use the nearest witness in the proof of frozen G (the existing Lean witness is private), then apply the signed identity from §1. The first two signatures give the third by taking \(\lambda\) constant and using monotonicity from \(Q\le |a|(b-1)b^m\). Naturals \(m=\lceil\alpha T\rceil\) and \(N=\lceil\beta T\rceil-m\), with \(N>0\), instantiate it directly. Smoothness itself excludes base 10.
3. For the sharp constant with a simple public analytic interface, first implement frozen G's `floor_to_doubling_eventually` with the single arithmetic premise \(\forall^{\rm ev}p,\ c_0\le \mathtt{scaledDist}\ b\ x\ p\), \(c_0>0\), and \(C_b\exp(2H\ln b)<c_0\). It concludes \(\forall^{\rm ev}T,\ H\le\mathtt{doublingCenter}\ b\ x\ T\). Apply the affine lemma to obtain frozen G's `euler_affine_doubling_eventually` for every \(\eta>0\). The right-hand additive constant is \(H_{\lambda_*}-\eta\). The phase refinement (3)–(4) is a separate corollary of the uniform finite profile, via the adjacent difference of \(F_N\), the two integers around its continuous minimizer, and periodic continuity. An eventual inequality for each \(\eta>0\) avoids any choice of extended-real limit representation. If formalizing only the shortest direct Euler application, the finite geometry, two signatures, and the sharp constant implication suffice. [Frozen G theorem signatures](w1-g-doubling-window-sol.md#7-wave-iii-lean-4-implementation-blueprint)
4. The prefix lower bound (7) uses only partition additivity of the finite closed-arc costs. It can be formalized for arbitrary disjoint integer windows. The log-star refinement additionally uses the Phase 53 binary count; it is independent of the smooth-23 instantiation. The shifted control and signed E carry comparison can stay as paper proofs while the core interface is formalized.

Wave III should run `lake build`, kernel replay, and `#print axioms` on Hail for the new finite and Euler declarations. The intended axiom set is contained in \(\{\mathtt{propext},\mathtt{Classical.choice},\mathtt{Quot.sound}\}\). This exchange changes no Lean source and does not claim a new kernel replay or theorem. **External input.** The above Euler applications use no external mathematical premise.

## 7. Exact finite certificate

**Finite certificate.** The [standalone verifier](../../scripts/phase63_w2_ex_euler_eg_sol.py) uses only standard-library integer and rational arithmetic. Its finite assertions are agreement of arc and interval deficit on sampled orbits, the span and integer-profile inequalities, grid minimization and finite span correction, partition superadditivity and triangular normalization, signed affine conversion and Padé correction at shared denominators, the smooth-23 floor at selected denominators meeting the explicit cutoff, and the sparse power-carry and distance comparisons. The windows and sparse controls are deterministic. There are no random inputs.

The rational geometry grid uses \(b=2,3,4,6\), three \((m,N)\) pairs, four offsets, and both signs of a perturbation of \(1/(b-1)\). The profile checks use \(b=2,3,6\), five doubling sizes and three floors; prefix checks use these bases, four rational origins, and right endpoints \(2,\ldots,64\) on the dyadic schedule. The Euler grid uses bases \(2,3,4,6,9,12,36\), four affine triples in the source, \(\epsilon=1,2\), and shifts \(P,P+1,P+3\). The other Euler checks use \((m,N)=(40,40),(27,42)\) with signed Padé lower endpoints and independent factorial enclosures. When both endpoints preserve the orbit order and cells, the deficit is concave across the bracket as a finite minimum of affine arc costs. The sparse checks generate \(170\le j\le2440\), test the late power-carry comparison for \(j\ge1024\) on doublings, and bracket four shifts on each of seven early blocks. These finite domains give no asymptotic coverage on their own.

Hail was `x86_64` with CPython 3.14.4. The baseline Git revision was `03e83e6d96c58511c3ecadd76b2fac546b3adad3` with untracked research inputs. The source was streamed to an anonymous Hail memory file and run through its descriptor in both modes. The equivalent commands with the script present are

~~~text
python3 -I -B scripts/phase63_w2_ex_euler_eg_sol.py
python3 -I -B -O scripts/phase63_w2_ex_euler_eg_sol.py
~~~

| Flags | Exit | Stderr bytes | Stdout bytes | Elapsed ns | Stdout SHA-256 |
| --- | ---: | ---: | ---: | ---: | --- |
| `-I -B` | 0 | 0 | 333 | 8869553916 | `bc0a3dc64ccbaa03570a25240d5d743d58b47e38926c378cd69b9eb405d1cad0` |
| `-I -B -O` | 0 | 0 | 333 | 8811372280 | `bc0a3dc64ccbaa03570a25240d5d743d58b47e38926c378cd69b9eb405d1cad0` |

The launcher compared stdout byte for byte and matched the Hail source SHA-256 to the local source. The source was 17,048 bytes with zero CR bytes and SHA-256 `18f5d3ec034b85396fc5c36581fc63d2fe45428a2e1a22e994ec1ad3afcc5c46`. The embedded AST audit checks the requested constructors, literals and operations, rejects negative or unchecked powers, and checks the sole dynamic exponent helper against its guarded form. Both the negative exponent guard and a deliberately false finite check exercise active failure paths.

~~~text
AST negatives 19; active exponent and check failures
Exact windows 96; guarded inverse arcs exercised in 32 windows
Integer profiles 45; strict grid minimizers 39; prefix partitions 72
Smooth Euler denominators at or above shared cutoff 168; signed Padé windows 56
Shifted power-carry escapes 1389; sparse resets 87; tail probes 28
~~~
