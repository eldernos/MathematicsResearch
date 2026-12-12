# Phase 59 W1-D · Nonmonic transfer and opposite orientation

**D1 verdict, proved as written with the fixed-shift comparison supplied below.** For every integer radix \(b\ge2\) and ordered real roots \(x'<x\) of an irreducible integer quadratic \(aX^2+b_1X+c\) with \(a>0\), let \(A_b(N;y)\) count the nonzero digits in the first \(N\) fractional places and \(M_b(N;y)\) count digits different from \(b-1\). Put

\[
D_b=\sqrt{(23/20)K_b^+},\quad H_b=2\sqrt{K_b^+/\pi},
\qquad W_b(m)=\max_{1\le d<b}w_b(md),
\]

where \(K_b^+\) is Phase 58's `radixK b` and \(w_b\) counts nonzero integer digits. For any fixed positive integer \(m\) with \(a\mid mb^{t_0}\) for some \(t_0\ge0\), both \(A_b(N;x)\) and \(M_b(N;x')\) strictly exceed \(D_b\sqrt N/W_b(m)\) at every sufficiently large common cut. For every \(h<H_b/W_b(m)\) they both exceed \(h\sqrt N\) at unbounded common cuts. Their normalized liminfs are both strictly above \(\sqrt{(585561/500000)K_b^+}/W_b(m)\) with the existing paper certificate.

In base two, at unbounded common cuts,

\[
A_2(N;x),\ M_2(N;x')>
    \frac{\sqrt{8N/\pi}}{w_2(m)}+\frac{K_0}{w_2(m)}N^{1/10},
\]

where \(K_0\) is `Phase57QuadraticFamily.overshootConstant` and \(K_0>1/480\). If \(a\mid b^t\), the direct whole-digit shift gives divisor one. For \(W_b(m)>1\) both scale coefficients carry the displayed loss. The full leading coefficient in the binary odd-leading case remains **Open**.

The underlying monic bounds are **Kernel-verified** in [Phase58AllRadixQuadratic](../../NormalityChecker/Phase58AllRadixQuadratic.lean#L1298) and [Phase58SaturationEndpoint](../../NormalityChecker/Phase58SaturationEndpoint.lean#L1943). D1 is a **Paper proof** using these kernel inputs. The strict 435-leaf liminf also uses the existing **Paper proof** and **Finite certificate**. The bounded multiplier inequality and normalized-limit transfers already appear in the [Phase 58 note, §4](../phase58/w1-c-allradix-quad-sol.md) and the [v6 manuscript](../../papers/candidate-p-quadratic-binary-digits-v6/paper.tex). The fixed-prefix argument below recovers their exact eventual and second-order thresholds, pairs the witnesses, and optimizes the multiplier. No external arithmetic input enters D1.

**D2 verdict, incomplete at the power-saving estimate.** The signed recurrence gives a precise reduction to counting zero carries on the opposite orientation. The existing Ridout spacing gives \(o(N)\) under the square-root envelope. The power-scale condition for the present endpoint is \(o(N^{3/5})\) for the carry charge. The fixed-root binary zero excess remains **Open**.

## D1. Greedy prefixes and the carry allowance

Write \(F_n(y)=\lfloor b^ny\rfloor\in\mathbb Z\). The one-based digit \(d_i(y)=F_i(y)-bF_{i-1}(y)\) lies in \(\{0,\ldots,b-1\}\) and equals `wordAt b 1 y (i-1)`. In Lean, `wordAt` takes the natural floor of \(b\,\{b^{i-1}y\}\), a nonnegative quantity. The relevant prefix floor remains the **integer** floor for arbitrary \(y\), including a negative integer part. See [ConvergenceDynamics.wordAt_eq_prefix_sub](../../NormalityChecker/ConvergenceDynamics.lean#L32), [digitCount, nonzeroCount and nonmaxCount](../../NormalityChecker/Phase57QuadraticFamily.lean#L874), and `radixCoeff` in [Phase58AllRadixQuadratic](../../NormalityChecker/Phase58AllRadixQuadratic.lean#L21). `digitCount` filters zero-based shifts \(0,\ldots,N-1\). The prefix value is

\[
U_N(y)=F_N(y)-b^NF_0(y)
      =\sum_{i=1}^N d_i(y)b^{N-i}
      \in[0,b^N).
\]

Thus \(A_b(N;y)=w_b(U_N(y))\), with leading zeros allowed. At \(N=0\) the block is \(0\) and the modulus is \(1\). Rational and terminating expansions use the same floor identity. For \(m\ge1\),

\[
F_N(my)=mb^NF_0(y)+mU_N(y)+C_N,\qquad
C_N=\lfloor m\{b^Ny\}\rfloor,\quad 0\le C_N<m .
\]

The signed integer-part term disappears modulo \(b^N\), so \(U_N(my)\) is the low block of the **nonnegative** integer \(mU_N(y)+C_N\). Reduction modulo \(b^N\) only deletes digits. Integer weight is subadditive. To see this, add a shifted nonzero digit \(e b^i\), \(1\le e<b\). A nonoverflowing column costs at most one new nonzero digit. For an overflow the old digit was nonzero, and the outgoing carry clears a run of \(b-1\)'s and creates at most one new nonzero digit at its end. Adding the shifted digits of a summand gives subadditivity. Since \(w_b(md_i b^{N-i})=w_b(md_i)\), this proves

\[
A_b(N;my)\le W_b(m)A_b(N;y)+w_b(C_N)
              \le W_b(m)A_b(N;y)+L_b(m),\qquad
L_b(m)=\max_{0\le j<m}w_b(j).
\tag{1}
\]

The bound is uniform in every real \(y\) and every \(N\). For each \(j<m\), take \(b^N>j\), integer \(I\), and \(y=I+(j+\xi)/(mb^N)\), \(0<\xi<1\). Then the input block is zero, the carry is \(j\), and the output block is \(j\). This makes \(L_b(m)\) the smallest universal additive allowance at divisor \(W_b(m)\), even with irrational \(\xi\). For sharpness of \(W_b(m)\) among all real inputs with a fixed additive allowance, repeat a maximizing digit at increasingly separated positive positions. Start after the length of its integer product, and leave room for the full product of each digit. The shifted product blocks are disjoint and stay within the fractional places. At the occupied input cuts their nonzero count is exactly \(W_b(m)\) times the input count. This argument concerns universal multiplication inequalities. Optimality of a divisor on a family of quadratics remains open.

For \(s=\lceil\log_b a\rceil=\text{`Nat.clog b a`}\), \(ad<b^{s+1}\) when \(1\le d<b\), so \(W_b(a)\le s+1\). The elementary Phase 58 carry-window lemma uses lookahead \(s\), and the weight bound (1) gives a same-cut alternative. The improvement in the divisor is strict whenever \(W_b(a)<s+1\), for example \(b=2,\ a=11\), with \(W_2(11)=3<5\); the multiplier 33 further lowers it to 2.

## D1. Fixed-prefix payment and common cuts

Put \(s=-b_1,\ p=c\), so \(a(x+x')=s\), \(axx'=p\). For \(v=mb^t=ak>0\), the ordered scaled roots have integer trace \(ks\) and norm \(vkp\); the monic polynomial is \(X^2-ksX+vkp\). The roots are irrational since the original degree-two polynomial is irreducible over \(\mathbb Q\), and they remain irrational under nonzero rational scaling. In particular \(a b^t x\) is a quadratic algebraic integer for every \(t\ge0\). For irrational \(z\),

\[
F_n(-z)=-F_n(z)-1,\qquad
d_i(-z)=b-1-d_i(z),\qquad M_b(N;z)=A_b(N;-z).
\]

These identities use irrationality and \(b\ge2\). No integer trace is assumed before scaling. After scaling, integer trace also gives \(A_b(n;vx)=A_b(n;-vx')=M_b(n;vx')\) at **every** \(n\). The shift is governed by \(F_n(b^ty)=F_{n+t}(y)\), so for any digit predicate \(P\) the count at \(n+t\) equals the count at \(t\) plus the corresponding shifted count at \(n\).

An irrational \(y\) has infinitely many nonzero digits, since an eventually zero stream reconstructs \(y=F_0(y)+U_t(y)/b^t\). Apply this to \(x\) and \(-x'\). Choose **one** \(t\ge t_0\) with \(W_b(m)\min(A_b(t;x),A_b(t;-x'))>L_b(m)\). Divisibility persists from \(t_0\) to every such \(t\). For each \(z=x,-x'\), set \(\delta_z=W_b(m)A_b(t;z)-L_b(m)\ge1\). Apply (1) to \(b^tz\), obtaining for every \(n\ge0\)

\[
W_b(m)A_b(n+t;z)\ge A_b(n;mb^t z)+\delta_z.
\tag{2}
\]

Thus a strict monic bound \(A_b(n;mb^tz)> f(n)\) gives exactly the proposed inequality at \(N=n+t\). First fix \(b,a,x,x',m\), then \(t\), and then invoke the monic theorem for the resulting scaled pair. For any fixed \(t\), \(N^\gamma-(N-t)^\gamma\to0\) for \(0<\gamma<1\), by the mean-value theorem for \(N>t\). For the square root it is exactly \(t/(\sqrt N+\sqrt{N-t})\) when \(N>t\). Take \(f(n)=D_b\sqrt n\), or \(f(n)=\sqrt{8n/\pi}+K_0 n^{1/10}\). For all sufficiently large \(N\), \(f(N)-f(N-t)<\min(\delta_x,\delta_{-x'})\). Use `monic_allRadix_eventually_23_20` or the *binary first projection* of `monic_quadratic_exact_overshoot`. The exact theorem supplies a frequent **conjunction**, whereas two separate frequent assertions would be insufficient. In base two, `wordAt_lt` gives digits 0 or 1, so `wordCount 2 1 x 1 N = nonzeroCount 2 x N` and `wordCount 2 1 x' 0 N = nonmaxCount 2 x' N`. Fixed translation of the cut map sends eventual tails to eventual tails and unbounded sets to unbounded sets. This proves the two exact assertions above.

For the localized branch, use the direct shift \(v=b^t\) with \(a\mid b^t\). Increase \(t\) until both input prefix counts are positive, preserving divisibility. Then for \(z=x,-x'\),
\(A_b(n+t;z)=A_b(n;b^tz)+A_b(t;z)\). The same small-difference argument with these positive prefixes gives the full exact eventual threshold, also the full binary second-order threshold when \(b=2\). A shift fixed at the smallest divisibility witness may leave a zero prefix, so its identity alone need not absorb \(f(N)-f(N-t)\).

For \(0<h<H_b/W_b(m)\), choose \(\kappa\) with \(W_b(m)h<\kappa<H_b\). The first component of `monic_allRadix_bounds` gives the frequent bound at \(\kappa\) for the larger scaled root; trace complementation gives the second at exactly those cuts. Now \(W_b(m)h\sqrt{n+t}<\kappa\sqrt n\) for all large \(n\). For \(h\le0\), the positive eventual bound supplies the frequent assertion. The localized **normalized** limsup threshold \(H_b\) already appears in Phase 58. The new transfer gives common cuts explicitly and upgrades the general threshold from \(H_b/(1+s)\) to \(H_b/W_b(m)\). It does not turn a subcritical frequent bound into exact frequent strictness at \(H_b/W_b(m)\) in nonbinary radices.

For the strict paper liminf, the attained mass-squared infimum \(\beta_2\) exceeds \(585561/500000\) by the Phase 55 certificate. The Phase 58 monic paper argument gives liminf at least \(\sqrt{\beta_2K_b^+}\). Divide (2) by \(\sqrt{n+t}\), using \(\sqrt n/\sqrt{n+t}\to1\). The two transferred liminfs are at least \(\sqrt{\beta_2K_b^+}/W_b(m)\), including when the source liminf is infinite. Strictness against the displayed rational threshold comes from the certificate margin. The direct localized shift keeps the full paper coefficient. This recovers the normalized-limit transfer in Phase 58 §4 and makes the improved evidence scope explicit for arbitrary leading coefficient. [Certificate receipt](../phase55/w2-hail-engine-sol.md) · [Phase 58 priority and readiness](../../papers/candidate-p-quadratic-binary-digits-v6/PRIORITY_AND_READINESS.md).

## D1. Optimizing the multiplier

Let \(a_\perp\) be the part of \(a\) supported on primes not dividing \(b\). The condition \(a\mid mb^{t_0}\) for some \(t_0\) is exactly \(a_\perp\mid m\). Since \(W_b(b^jm)=W_b(m)\), the minimum over multiples of \(a\) equals the minimum over multiples of \(a_\perp\). It exists by well-ordering and is attained by a positive multiplier. If the particular \((s,p)\) is exploited, it suffices to demand \(a\mid vs\) and \(a\mid v^2p\) for \(v=mb^t\), the exact integrality conditions for the scaled trace and norm. For example \(9X^2-2\) admits \(m=3,t=0\). The \(a_\perp\) search gives the uniform guarantee depending on \(a\) alone.

**Binary minimum.** For \(q=a_\perp>1\) odd, a one-bit multiple is impossible. A two-bit multiple exists exactly when some \(2^r\equiv-1\bmod q\) for \(r\ge1\). Indeed remove the common power of two from the two terms. If \(d=\operatorname{ord}_q(2)\), the test is \(d\) even and \(2^{d/2}\equiv-1\bmod q\). A multiple of the form \(2^d-1\) always exists, with \(d\) ones. The minus form therefore gives no automatic two-bit multiplier.

The exact minimum for arbitrary odd \(q>1\) is one plus the shortest path length from \(1\) to \(0\) on the residues modulo \(q\), where a step adds one residue from \(\{2^e\bmod q:0\le e<d\}\). Factor out the lowest bit of a candidate witness to see the lower bound. For the converse, realize a path as \(1+\sum_j2^{e_j+dj}\) with \(j\) starting at 1, giving distinct positive exponents, the same residue, and the exact weight. Reachability follows even from repeatedly adding 1. For \(q=1\) the minimum is 1.

- \(a=11\) and \(a=22\) improve from 3 to 2 via 33 and 66, respectively. For \(a=13\) use \(65=5\cdot13\), and for \(a=19\) use \(513=27\cdot19\). Each improves 3 to 2. For \(a=37\), the two-bit multiple \(2^{18}+1=262145=37\cdot7085\) improves 3 to 2.
- \(a=3,5,9,17\) already have weight 2. The proposed \(m=15\) for \(a=3,5\) has weight 4. For \(a=7\), the subgroup is \(\{1,2,4\}\), so the minimum is 3, already attained at 7. The multiples 21, 63 and 259 of 7 have weights 3, 6 and 3, respectively. At the distinct coefficient \(a=259\), reduction modulo 7 still rules out weight 2, so the minimum there is also 3. For 15, powers modulo 15 are \(1,2,4,8\); after fixing the lowest bit at 1, a weight-three multiple would require two of these summing to 14 modulo 15, which is impossible. Since two bits also fail, the minimum is 4.

**Other radices.** The exact minimum is decidable with a finite search for each cap \(w=1,\ldots,W_b(a)\). Work modulo \(a_\perp\). Feed the digits of \(m\) from least to most significant, taking a nonzero first digit by radix-shift invariance and coprimality. For each \(1\le j<b\), keep the carry \(0\le c_j<j\) and the count of nonzero output digits up to the cap. On a new digit \(e\), divide \(c_j+je\) by \(b\) and use the quotient as the next carry and the remainder as the new output digit. Also keep the partial residue and the next radix power modulo \(a_\perp\). End at residue zero with every count plus the weight of its carry at most the cap. All state components range over finite sets and future acceptance depends only on the state. A supplementary initial marker distinguishes the empty word. The first accepted cap is the true minimum, and multiplying a witness by a sufficiently high power of \(b\) recovers a multiple of \(a\).

For instance \(a=7\) in base three has \(W_3(7)=3\), and \(m=28\) has \(W_3(28)=2\) since \(28=1001_3\) and \(56=2002_3\). For \(a=13\) in base four the exact finite search gives minimum 2 via \(m=65\), with \(65=1001_4\), \(130=2002_4\) and \(195=3003_4\), improving \(W_4(13)=3\).

Divisor 1 occurs exactly when \(a\) divides a power of \(b\) under the coefficient-only sufficient condition. If \(W_b(m)=1\), \(j=1\) forces \(m=e b^r\). For \(e>1\), taking \(j=\lceil b/e\rceil\) gives \(b\le ej<b+e\); it can have weight one only if \(ej=b\). In that case \(b\ge4\) and the next allowed \(j=b/e+1\le b-1\) gives \(b+e\) of weight two. Consequently \(e=1\).

## D2. Fixed-root signed carries and the required scale

Use the reflected fractional part \(z=1-\{x\}\), whose nonzero digits count the larger root's nonmaximal digits. For \(\sqrt2\), \(z=2-\sqrt2\) and \(B=-4,\ C=2\) in \(z^2+Bz+C=0\). For \(\varphi\), \(z=2-\varphi\) and \(B=-3,\ C=1\). Distinguish this sign convention from Lean's `radixCarry b B (-C)`, which starts at \(-C\) and has \(T_i=bT_{i-1}-r_i-Bd_i\), \(r_i=\sum_{j+k=i}d_jd_k\), \(d_0=0\). Its real tail is exact:

\[
T_m=\sum_{i>m}r_i b^{m-i}+B u_m,\qquad u_m=\{b^m z\}.
\tag{3}
\]

An equivalent expression that uses the fixed discriminant \(\Delta=B^2-4C\) is

\[
T_m=\sum_{\substack{j,k\le m\\j+k>m}}d_jd_k b^{m-j-k}
     -\sqrt{\Delta}\,u_m - b^{-m}u_m^2 .
\tag{4}
\]

Indeed write \(z=F_m(z)/b^m+u_m/b^m\) and expand the square, using \(2z+B=-\sqrt{\Delta}\). This gives an ordered pair test for \(T_m=0\), including its exact sign and finite pair side. In particular the discriminant controls the coefficient of \(u_m\); it gives no independent lower bound on the finite weighted pair sum.

Let \(E=\{i\ge1:d_i\ne0\}\), and let \(p<R\) be consecutive in \(E\). For \(p\le m<R\), \(u_m<b^{m+1-R}\). Fix a positive integer \(g\) with \(b^g\ge b|B|\). Then \(T_m\) is nonnegative on \([p,R-g)\), since the negative term in (3) has magnitude below 1 and the carry is integral. In particular all strictly negative cuts through \(N\) number \(O_{z,b}(A_b(N;z)+1)\), including the initial gap and terminal partial gap. For positivity let \(\sigma(v)=\max(\{j+k\le v:j,k\in E\}\cup\{0\})\), with the set empty for \(v<0\). If \(p\le m<\sigma(R-g)\), a single ordered pair in its column already contributes at least \(b^{m-R+g}>|B|u_m\). Therefore the nonpositive cuts through \(N\) are at most

\[
p_{\rm first}
 +\sum_{\substack{p<R\ {\rm consecutive}\\p\le N}}
 \bigl(\min(R,N+1)-\max(p,\sigma(R-g))\bigr)_+ .
\tag{5}
\]

Here \(p_{\rm first}=\min E\). This includes the gap crossing \(N\), and if \(N\) is occupied the summation includes the gap beginning at \(N\). A weaker one-dimensional charge uses \(Q(v)=\max((E\cap[1,v])\cup\{0\})\), replacing the last maximum by \(p+Q(R-p-g)\). If \(Q>0\), \(p+Q\) is a pair position at most \(R-g\). This proves the comparison even when the earlier search is empty.

For a precise binary defect inequality, set \(P(l,u)=\sum_{m=l}^{u-1} r_{m+1}\), \(\Lambda(l,u)=\sum_{m=l}^{u-1}|r_{m+1}-2|\), \(s_m=T_m-2\), and \(e_m=(2-T_m)_+\). Write \(S(N)=A_2(N;z)\) and \(J(N)=\#\{0\le m\le N:T_m\le0\}\). The signed recurrence gives \(r_{m+1}-2=2s_m-s_{m+1}-Bd_{m+1}\), so

\[
(2-r_{m+1})_+\le 2e_m+s_{m+1}+e_{m+1}+|B|d_{m+1}.
\]

Sum this estimate, substitute \(\sum_{m=l}^{u-1}s_{m+1}=P(l,u)-2(u-l)+2(s_u-s_l)+B\sum_{m=l}^{u-1}d_{m+1}\), and use \(B<0\). The result is

\[
\Lambda(l,u)\le3(P(l,u)-2(u-l))+4(T_u-T_l)
     +4\sum_{m=l}^{u-1}e_m+2\sum_{m=l}^{u-1}e_{m+1}.
\tag{6}
\]

Equation (3) gives \(-|B|\le T_m\le S(m)+2\) in binary, since \(r_{m+h}\le S(m)+h\). For \(m\ge1\), \(T_m=1\) forces \(r_m+Bd_m\) odd. Off-diagonal terms of \(r_m\) cancel modulo 2; the only charges are the occupied digits and their doubled positions. Thus \(\sum_{m=0}^N e_m\le1+2S(N)+(2+|B|)J(N)\). For all \(0\le l\le u\le N\), (6) gives

\[
\Lambda(l,u)\le3(P(l,u)-2(u-l))
     +16S(N)+14+4|B|+6(2+|B|)J(N).
\tag{7}
\]

With the negative-cut count just proved, it suffices to control \(J_0(N)=\#\{m\le N:T_m=0\}\) and charge \(O_{z}(S(N)+1)\) for the remaining terms. Direct control of \(\sum e_m\) or the right side of (5) also suffices.

Assume the negation of the desired frequent binary excess, so \(S(n)\le C_\ast\sqrt n+Kn^\beta+O(1)\) for all \(n\), with \(C_\ast=\sqrt{8/\pi}\), \(K\ge0\), and \(0<\beta<1/2\). In Phase 57's Abel envelope use \(D=KN^\beta+O(1)\) uniformly for \(n\le N\). The envelope gives \(P(0,N)\le2N+2C_\ast\sqrt N D+D^2\). Combining with (7) gives

\[
\Lambda(0,N)\le
 6C_\ast K N^{1/2+\beta}
 + O(N^{1/2}+N^{2\beta})+6(2+|B|)J(N).
\tag{8}
\]

Thus the scale to preserve the coefficient of the contradiction is \(J_0(N)=o(N^{1/2+\beta})\) under this envelope, specifically \(o(N^{3/5})\) for \(\beta=1/10\). In digit-count units a pair or defect error \(E(N)\) on the corresponding scale costs order \(E(N)/\sqrt N\), so the corresponding sufficient loss bound is \(o(N^\beta)\). Phase 58 supplies the strengthened \(3/5\) endpoint lower coefficient \(M_\ast=(36\sqrt3)^{-4/5}/2^{3/5}>6C_\ast K_0\) on unbounded cuts \(N=2X\), provided \(\Lambda(0,N)=o(N)\). Equation (8) under the stronger charge hypothesis supplies saturation and the needed upper bound. At the critical exponent, a bound \(J_0(N)\le\lambda N^{3/5}+o(N^{3/5})\) on those cuts suffices if \(6(2+|B|)\lambda<M_\ast-6C_\ast K_0\) and saturation has been obtained globally. A conclusion at a different \(\beta\) also needs an endpoint at \(1/2+\beta\) with a matching lower coefficient. [Phase 57 envelope](../../NormalityChecker/Phase57QuadraticFamily.lean#L521) · [Phase 58 strengthened endpoint and coefficient](../../NormalityChecker/Phase58SaturationEndpoint.lean#L1560).

## D2. What gap arithmetic supplies

- **Ridout, External input.** For successive occupied positions \(p<R\), the truncation with denominator dividing \(b^p\) has error at most \(b^{1-R}\). The reduced denominators tend to infinity, since the approximants converge to \(z\) and bounded denominators in a bounded interval give a finite set. Ridout gives \(R-p=o(p)\) for fixed \(b,z\). Equivalently \(v-Q(v)=o(v)\). In (5)'s weaker sum, the charge per complete gap of length \(d\) is at most \(\varepsilon d+O_{z,b,\varepsilon}(1)\) for each \(\varepsilon>0\). Its terminal partial gap has length \(o(N)\), since its left endpoint \(p\le N\) tends to infinity and \(R-p=o(p)\). The complete gaps have total length \(\le N\). Therefore \(J(N)=o(N)\) whenever \(A_b(N;z)=o(N)\), including on square-root-envelope scales. This gives saturation through (8), with the power-scale charge still open. [Ridout, Mathematika 4 (1957)](https://www.cambridge.org/core/journals/mathematika/article/abs/rational-approximations-to-algebraic-numbers/9B22B10EFDE4FFC405FCAAFB12C67D3C).
- **Effective fixed-field estimates, External input.** At a binary occupied position \(p\), \(q=2^p\) and \(U=2q-F_p(z)=\lceil qx\rceil\) is odd. The fixed-form norms \(U^2-2q^2\) and \(U^2-qU-q^2\), respectively, are positive and \(1\bmod8\) for \(p\ge3\). In either case the norm equals \(\sqrt\Delta\,q\,u_p+u_p^2\); in a gap it is \(\ll 2^{\,p-(R-p)}\). The congruence forces a smallest positive norm but alone gives only \(R-p\le p+O(1)\). Bennett–Bugeaud's Theorem 1.2 improves this to \(R-p\le(1-\tau)p+O(1)\), with effective fixed \(\tau>0\), by a non-Archimedean two-logarithm argument. Apply it to the distance to the nearest integer, since that distance is at most \(u_p\). This also excludes bounded-norm approximants on a tail. It does not give \(R-p=O(p^\eta)\) for any \(\eta<1\). The \(\sqrt{b^{2k}+1}\) refinement in their Theorem 1.4 does not furnish such a gap theorem for either of these roots. [Bennett–Bugeaud, Acta Arith. 155 (2012), pp. 259–269](https://personal.math.ubc.ca/~bennett/BeBu-Acta-2012.pdf).
- **Ordinary Baker–Matveev bounds.** The direct real logarithm \(\log(U/(qx))\) has a variable rational argument \(U\) of logarithmic height \(\asymp p\). For the three-logarithm form using \(x,2,U\) and an exponent of size \(p\), the height product and exponent factor permit a lower bound of the form \(\exp(-C p\log p)\) for that relative error. Grouping \(U/q\) into one argument still costs height \(\asymp p\). This direct application supplies no sublinear power gap. Representing \(U+qx\) via a fixed fundamental unit introduces a varying factor with norm \(U^2-2q^2\) or \(U^2-qU-q^2\); fixed discriminant does not bound that factor. [Matveev, Izv. Math. 64 (2000), II](https://www.mathnet.ru/links/11696330cc866d273c92c771a63da235/im314_eng.pdf).
- **Quantitative Ridout through Bugeaud–Evertse.** In Corollary 5.2 take \(S_1=\varnothing,\ S_2=\{\ell:\ell\mid b\}\), \(y=b^p\), \(f_\ell=-\log|b|_\ell/\log b\), \(f_\infty=1+\varepsilon\). The gap criterion \(R\ge(1+\varepsilon)p+1\) supplies the real inequality. In binary the denominator \(2^p\) is already coprime to the odd numerator. For composite \(b\), the corollary applies with the original \(y=b^p\), and distinct occupied truncations give distinct fractions and rational lines. The threshold is \(y>\max(2H(z),2^{4/\varepsilon})\), with \(O((1+\varepsilon^{-1})^3\log(2+\varepsilon^{-1}))\) lines for fixed degree. Hence this bounds the number of high cuts at a given relative threshold, while a single surviving gap can dominate a power-scale budget. The varying-exponent theorem in §9 yields sparseness in iterated logarithms of the heights. The announced effective Ridout statement has a threshold for \(\log y\) that grows faster than any polynomial in inverse exponent and cannot be specialized at \(\varepsilon=p^{\eta-1}\) by that formula. Its public statements are conditional here. [Corollary 5.2](https://arxiv.org/pdf/0709.1560v1#page=9) · [Theorem 9.1](https://arxiv.org/pdf/0709.1560v1#page=21) · [Announced effective statement and threshold](https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/).

For a conditional quantitative benchmark, assume \(v-Q(v)=O(v^\eta+1)\) for \(0\le\eta<1\). For a complete gap with length \(d\), the single-predecessor charge is \(O(d^\eta+1)\). Through \(N\), sum by concavity over the complete gaps and use \(R=O(N)\) for the last gap, with charge \(O(N^\eta+1)\). Under \(S(N)=O(\sqrt N)\), this gives \(J(N)=O(N^{(1+\eta)/2})\). In particular \(\eta<1/5\) suffices at the \(1/10\) endpoint. This numerical test is for the one-predecessor certificate; (5) may give a stronger estimate without a global power bound on single-position gaps.

**Two controls for the handoff.** The Phase 58 zero-carry control cited with BA-271 in the registry takes \(z\) the smaller root of \(X^2-b^mX+1\), \(m\ge2\). It has a single 1 in its first \(2m-1\) fractional digits, at \(m\). Indeed \(q=b^m\), \(1/q<z<2/q\), and \(z-1/q=z^2/q<4/q^3\le b/q^2\). The recurrence has \(T_m=\cdots=T_{2m-1}=0\); the discriminant \(q^2-4\) varies and this family does not refute a power bound at a fixed root. [Phase 58 control and proof](../phase58/w1-c-allradix-quad-sol.md#L168) · [Registry linkage](../../docs/registry/GF.toml#L7653).

Even fixed-support spacing \(R-p=o(p)\) plus \(S(N)\sim C_\ast\sqrt N\) cannot give a power bound on the **single-predecessor charge**. Take a support with baseline positions \(\lfloor(j/C_\ast)^2\rfloor\), discarding zero and any duplicates. Fix \(P_i=2^{i^2},\,d_i=\lfloor P_i/i\rfloor,\,h_i=\lfloor d_i/i\rfloor\) for all sufficiently large \(i\). Delete the open interval \((P_i,P_i+d_i)\) and the integer interval \((d_i-h_i,d_i]\) from the support. Insert \(P_i,P_i+d_i,d_i-h_i\) as occupied points. For large \(i\) all the modified intervals are disjoint, ordered by stage, since \(P_{i-1}+d_{i-1}<d_i-h_i<P_i\). Locally each hole has length \(o\) of its left endpoint. Up through any cut inside or after a hole of left endpoint \(u\) and length \(h\), at most \(O(1+h/\sqrt u)=o(\sqrt u)\) baseline points were removed by that hole. The previous holes contribute \(o(\sqrt N)\) in total, by the geometric separation of the stages and the shrinking relative hole lengths. Thus the new support has the same square-root profile and sublinear gaps. It even has \(O(\varepsilon^{-1})\) gaps of relative length at least \(\varepsilon\) for \(0<\varepsilon\le1\). The unchanged gaps have length \(O(\sqrt p)\), so only \(O(\varepsilon^{-1})\) of their left endpoints can satisfy \(p\ll\varepsilon^{-2}\). Each stage creates \(O(1)\) altered gaps, each of relative size \(O(i^{-1})\). For \(h_i\ge g\), \(Q(d_i-g)=d_i-h_i\). The one-predecessor charge from \([P_i,P_i+d_i)\) is \(h_i\asymp P_i/i^2\), larger than \(N^\theta\) at \(N=P_i+d_i\) for every fixed \(\theta<1\) along these cuts. This countermodel addresses the stated support data and the one-predecessor method. The quadratic recurrence and the sharper pair charge (5) supply additional structure.

## Wave II handoff to Track A

Use (4) or (5) at the actual reflected root. The smallest missing estimate for the present proof is \(J_0(N)=o(N^{3/5})\) under \(S(N)\le C_\ast\sqrt N+K_0N^{1/10}+O(1)\), or an explicit small coefficient at \(N^{3/5}\). The estimate can alternatively be targeted on the unbounded strengthened-endpoint cuts once saturation is obtained from Ridout. Negative carries are already covered by the \(O(S(N)+1)\) term. One concrete test is to bound the total gap length left uncovered by the last *ordered pair column* \(\sigma(R-g)\) in (5). Testing only \(p+Q(R-p-g)\) cannot give a power bound from the square-root profile and qualitative spacing alone. Genuine fixed-root \(T_m=0\) occurs even in binary at \(m=1,4,6,9,10\) for \(\sqrt2\) and \(m=5,12,21\) for \(\varphi\) in the tested range. These cuts disprove pointwise positivity for the specific reflected expansions. They leave tail frequency open.

## Wave III blueprint for `Phase59NonMonicQuadratic.lean`

Use public imports of `NormalityChecker.Phase58AllRadixQuadratic`, `NormalityChecker.Phase58SaturationEndpoint`, `NormalityChecker.ConvergenceDynamics` and `NormalityChecker.DigitMassTransfer`. In `NormalityChecker.Phase59NonMonicQuadratic` open `Filter Finset Real`, `BigOperators Topology`, `SimpleNormalityKernel`, `Phase57QuadraticFamily`, `Phase58AllRadixQuadratic` and `Phase58SaturationEndpoint`. Reuse `DigitMassTransfer.nonzeroDigits` for \(w_b\). The following are declaration interfaces and proof steps for an implementation. This work packet contains no Lean file or kernel verification of these transfers.

~~~lean
def mulWeight (b m : ℕ) : ℕ :=
  (Finset.Ico 1 b).sup fun d => DigitMassTransfer.nonzeroDigits b (m * d)

def carryWeight (b m : ℕ) : ℕ :=
  (Finset.range m).sup fun j => DigitMassTransfer.nonzeroDigits b j

noncomputable def prefixValue (b : ℕ) (z : ℝ) (n : ℕ) : ℕ :=
  wordAt b n z 0

noncomputable def pairedExceeds (b : ℕ) (x x' : ℝ)
    (f : ℕ → ℝ) (N : ℕ) : Prop :=
  f N < (nonzeroCount b x N : ℝ) ∧ f N < (nonmaxCount b x' N : ℝ)

noncomputable def radixThreshold (b : ℕ) (N : ℕ) : ℝ :=
  Real.sqrt ((23 : ℝ) / 20 * radixK b) * Real.sqrt (N : ℝ)

noncomputable def binaryThreshold (N : ℕ) : ℝ :=
  leadingConstant * Real.sqrt (N : ℝ) +
    overshootConstant * (N : ℝ) ^ (1 / 10 : ℝ)
~~~

Prove the helpers in this order.

1. Reuse `nonzeroDigits_zero`, `nonzeroDigits_add_le`, `nonzeroDigits_eq`, `nonzeroDigits_mul_add` and `nonzeroDigits_mul_base` from `DigitMassTransfer`. For the truncation lemma `nonzeroDigits b (u % b^N) ≤ nonzeroDigits b u`, induct on \(N\), generalizing \(u\). At the successor, \(u\bmod(b^N b)\) has the same remainder modulo \(b\) as \(u\), and dividing it by \(b\) gives \((u/b)\bmod b^N\). Use `nonzeroDigits_eq` twice and apply the induction hypothesis to \(u/b\). The corresponding power-shift invariance is induction on \(t\) with `nonzeroDigits_mul_base`. Use the positive-number digit recursion or `Nat.ofDigits_digits` to conclude that weight zero forces \(u=0\). [Integer digit lemmas](../../NormalityChecker/DigitMassTransfer.lean#L62).
2. `prefixValue_succ` with \(U_{n+1}=bU_n+d_{n+1}\) and `prefixValue_zero`. Use `ConvergenceDynamics.wordAt_eq_prefix_sub b n z 0` at \(n,n+1\) and its one-digit specialization at shift \(n\). Combining the three equalities by `ring` gives the recurrence on integers. Cast it back with `exact_mod_cast`. `wordAt_lt` gives \(U_n<b^n\) and the one-digit bound. Induct on \(n\) using `nonzeroDigits_mul_add` to identify `nonzeroDigits b (prefixValue b z n)` with `nonzeroCount b z n`. At each step `digitCount` increases by the indicator of the new nonzero digit by `Finset.range_add_one` (or `Finset.sum_range_succ`).
3. `nonzeroCount_mul_le_weight` below. Obtain the exact prefix multiplication on the integer side using `Int.floor_add_intCast` and `Int.fract`, with \(j=\lfloor (m:\mathbb R)\{b^nz\}\rfloor\). Prove \(0\le j<m\) using `Int.fract_nonneg` and `Int.fract_lt_one`. Since \(U_n(mz)<b^n\), reducing with integer Euclidean remainder gives \(U_n(mz)=(mU_n(z)+j)\bmod b^n\), then use `Int.toNat_of_nonneg` and exact casts. Bound `nonzeroDigits b (m * prefixValue b z n)` by induction on the prefix recurrence from step 2. Distribute \(m\), use subadditivity and invariance under multiplication by \(b\), and bound the added digit's weight by `Finset.le_sup` on `Ico 1 b` if the digit is nonzero. Apply `Finset.le_sup` on `range m` to the terminal carry. Prove `mulWeight_pos` from \(1\in\mathrm{Ico}(1,b)\) and positive weight of \(m\). Prove `mulWeight_le_clog` from \(md<b^{\operatorname{clog}_b(m)+1}\), using `Nat.le_pow_clog` and the digit-length bound.
4. `nonzeroCount_eventually_gt`. For `hz : Irrational z` and any \(J:\mathbb N\), prove \(\forall^{\mathrm f}n,\ J<A_b(n;z)\). Counts are monotone by the range inclusion. If bounded by \(J\), their image has a maximum attained at a cut \(t\), hence the counts are constant thereafter and every later digit is zero by `Finset.range_add_one`. From step 2, \(U_{t+n}=b^nU_t\); the signed-floor identity gives \(F_{t+n}/b^{t+n}=F_t/b^t\). Floor inequalities give \(0\le z-F_t/b^t<b^{-(t+n)}\) for every \(n\), so the difference is zero. Exhibit the rational \(F_t/b^t\) to contradict `irrational_iff_ne_rational`. Combine the eventual conditions for \(z=x,-x'\) with `eventually_ge_atTop t₀`, applying the count result with \(J=L_b(m)\) and using \(W_b(m)\ge1\). Recover irrationality of the smaller root from \(x'=(s/a:\mathbb Q)-x\) after clearing the positive \(a\) in the trace equation, using `hx.ratCast_sub`. Negation preserves irrationality.
5. `scaled_monic_data`. For `hv : 0 < v`, `hv_eq : v = a * k` and trace/norm hypotheses, construct `Irrational ((v : ℝ) * x)` using `hx.natCast_mul hv.ne'` and scaled order by positive multiplication. Use integer witnesses \((k:\mathbb Z)s\) and \((v:\mathbb Z)(k:\mathbb Z)p\). These are the same casts and polynomial calculations as the private `scaled_monic_bounds` in Phase 58, with data returned before invoking any result. For root-equation wrappers, `quadratic_vieta` gives the trace/norm, and irreducibility over \(\mathbb Q\) implies irrationality by `Polynomial.degree_eq_one_of_irreducible_of_root` on a hypothetical rational root. Use `natDegree_mul` for `Polynomial.C (a : ℚ) * X^2`, then termwise degree inequalities for `C (s : ℚ) * X` and `C (p : ℚ)` as in Phase 58's `irrational_of_irreducible_dyadic` proof. That lemma is private, so use its argument with arbitrary positive leading coefficient.
6. `paidPrefix_pair` below. For \(z=x,-x'\), use `digitCount_scale_pow b t (· ≠ 0) z n` and step 3 at \((b:\mathbb R)^t z\). Reassociate real multiplication and use `Nat.cast_mul` and `Nat.cast_pow` to identify \(m(b^tz)\) with \((mb^t)z\). Use natural arithmetic with `omega` to carry the extra unit on both sides. Rewrite the second inequality with `nonmaxCount_eq_nonzeroCount_neg` on the unscaled and scaled smaller roots. All quantities in this helper are naturals. The ≥1 margin eliminates natural subtraction and sidesteps premature real casts.
7. `threshold_shift_lt_one` below. For \(U=(n+t)^{1/k}, V=n^{1/k}\) and \(k=2,10\), \(U\ge V\ge0\) and \(U^k-V^k=t\). Factor \(U^k-V^k=(U-V)\sum_{j=0}^{k-1}U^{k-1-j}V^j\), keeping the final term \(V^{k-1}\). For \(n>0\), \(U-V\le t/V^{k-1}\to0\). Use `Real.sq_sqrt` for \(k=2\), and `Real.rpow_mul` with nonnegative cast and `Real.rpow_natCast` for \(k=10\). The finite factorization can also be proved by `ring` for these two exponents and bounded below by `Finset.single_le_sum`. The two denominator functions tend to infinity via `Real.tendsto_rpow_atTop` at exponents \(1/2\) and \(9/10\). Multiply by the fixed threshold coefficients and add limits to obtain the strict eventually bound by 1. Keep \(n+t\) as a natural cut and use `Nat.cast_add` in the real calculations.
8. Compose the monic bounds at \(n\) with steps 6–7. Real-cast the two margin inequalities using `exact_mod_cast`, combine the strict comparisons with linear arithmetic, then divide by `mulWeight b m : ℝ`. For eventual quantification use `eventually_atTop`, reindexing the tail at \(t+M\) by \(n=N-t\). For frequency use `frequently_atTop`, intersect with the eventually shift comparison, and send any witness \(n\) to \(n+t\). In `monic_quadratic_exact_overshoot` take only `.1`. First get `nonzeroCount 2 = wordCount 2 1 · 1` and `nonmaxCount 2 = wordCount 2 1 · 0` from `wordAt_lt` and equality of the two range filters.
9. For the exact same-cut frequent subcritical square-root statement below, project `.1.2` of `monic_allRadix_bounds` for the scaled larger root at \(c'<H_b\) strictly above \(W_b(m)c\), with \(c'\) positive. Rewrite through `nonmaxCount_eq_nonzeroCount_conjugate` from Phase 58 to get both counts on the same witnesses. For \(c>0\) use \(W_b(m)c(\sqrt{n+t}-\sqrt n)\to0\) and \((c'-W_b(m)c)\sqrt n\to\infty\) to compare. A nonpositive \(c\) follows from strict eventual positivity. When \(a\mid b^{t_0}\), take \(m=1\), so `mulWeight b 1 = 1` and `carryWeight b 1 = 0` by step 1. Step 6 becomes exactly the whole-digit shift identity with a positive prefix. The proposed paired declarations imply both `sqrtCountBounds (radixK b / (mulWeight b m : ℝ)^2)` conclusions by the strict coefficient comparisons and `radixK_pos`. The existing paper 435-leaf input requires the real weak-limit transfer for a later formalization.

Target theorem types follow. `prefixValue` and the weight definitions above are implementation-facing, and the statements continue to expose the repository's existing counts.

~~~lean
-- From helper steps 2–3
theorem nonzeroCount_mul_le_weight {b m : ℕ} (hb : 2 ≤ b) (hm : 0 < m)
    (z : ℝ) (n : ℕ) :
    nonzeroCount b ((m : ℝ) * z) n ≤
      mulWeight b m * nonzeroCount b z n + carryWeight b m

-- From helper step 6
theorem paidPrefix_pair {b m t : ℕ} (hb : 2 ≤ b) (hm : 0 < m)
    {x x' : ℝ} (hx' : Irrational x')
    (h₁ : carryWeight b m < mulWeight b m * nonzeroCount b x t)
    (h₂ : carryWeight b m < mulWeight b m * nonmaxCount b x' t)
    (n : ℕ) :
    let v := m * b ^ t
    nonzeroCount b ((v : ℝ) * x) n + 1 ≤
      mulWeight b m * nonzeroCount b x (n + t) ∧
    nonmaxCount b ((v : ℝ) * x') n + 1 ≤
      mulWeight b m * nonmaxCount b x' (n + t)

-- The same comparison proof works for either threshold.
theorem threshold_shift_lt_one (b t : ℕ) :
    ∀ᶠ n : ℕ in atTop,
      radixThreshold b (n + t) - radixThreshold b n < 1 ∧
      binaryThreshold (n + t) - binaryThreshold n < 1

theorem nonmonic_allRadix_eventually_23_20_weight
    {b a m t₀ : ℕ} (hb : 2 ≤ b) (ha : 0 < a) (hm : 0 < m)
    (hdvd : a ∣ m * b ^ t₀) {x x' : ℝ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x)
    (hs : (a : ℝ) * (x + x') = s) (hp : (a : ℝ) * (x * x') = p) :
    ∀ᶠ N : ℕ in atTop,
      pairedExceeds b x x' (fun n => radixThreshold b n / (mulWeight b m : ℝ)) N

theorem nonmonic_allRadix_frequently_weight
    {b a m t₀ : ℕ} (hb : 2 ≤ b) (ha : 0 < a) (hm : 0 < m)
    (hdvd : a ∣ m * b ^ t₀) {x x' : ℝ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x)
    (hs : (a : ℝ) * (x + x') = s) (hp : (a : ℝ) * (x * x') = p)
    {c : ℝ} (hc : c < 2 * Real.sqrt (radixK b / Real.pi) / (mulWeight b m : ℝ)) :
    ∃ᶠ N : ℕ in atTop, pairedExceeds b x x' (fun n => c * Real.sqrt (n : ℝ)) N

theorem nonmonic_binary_exact_overshoot_weight
    {a m t₀ : ℕ} (ha : 0 < a) (hm : 0 < m)
    (hdvd : a ∣ m * 2 ^ t₀) {x x' : ℝ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x)
    (hs : (a : ℝ) * (x + x') = s) (hp : (a : ℝ) * (x * x') = p) :
    ∃ᶠ N : ℕ in atTop,
      pairedExceeds 2 x x' (fun n => binaryThreshold n / (mulWeight 2 m : ℝ)) N
~~~

For the public optimum form, define `minMulWeight b a := sInf {w : ℕ | ∃ m : ℕ, 0 < m ∧ a ∣ m ∧ mulWeight b m = w}`, use `Nat.sInf_mem` on the witness \(m=a\), and invoke each paired theorem with the attaining multiplier and \(t_0=0\). If the optimum definition is deferred, the witness-parametrized theorems already apply to every explicit multiplier, including 33 for lead 11. Useful Wave III checks are negative ordered roots of \(X^2+11X+29\), localized \(2X^2-1\) in base four, and the paired binary coefficients for \(11X^2-2\) using 33. Verify `#print axioms` on each public transfer and replay on Hail in the implementation wave.

The following two helper proofs passed in the baseline Lean environment with `open DigitMassTransfer ConvergenceDynamics` in addition to the opens above.

~~~lean
theorem nonzeroDigits_mod_pow_le {b : ℕ} (hb : 2 ≤ b) (u N : ℕ) :
    nonzeroDigits b (u % b ^ N) ≤ nonzeroDigits b u := by
  induction N generalizing u with
  | zero => simp [Nat.mod_one]
  | succ N ih =>
    rw [pow_succ, Nat.mul_comm (b ^ N) b,
      nonzeroDigits_eq hb (u % (b * b ^ N)), nonzeroDigits_eq hb u,
      Nat.mod_mul_right_mod, Nat.mod_mul_right_div_self]
    exact Nat.add_le_add_left (ih (u / b)) _

theorem prefixValue_succ (b : ℕ) (z : ℝ) (n : ℕ) :
    prefixValue b z (n + 1) = b * prefixValue b z n + wordAt b 1 z n := by
  have h := wordAt_eq_prefix_sub b (n + 1) z 0
  have h₀ := wordAt_eq_prefix_sub b n z 0
  have hd := wordAt_eq_prefix_sub b 1 z n
  simp only [Nat.zero_add] at h h₀
  simp only [pow_one] at hd
  have he : (wordAt b (n + 1) z 0 : ℤ) =
      (b : ℤ) * (wordAt b n z 0 : ℤ) + (wordAt b 1 z n : ℤ) := by
    rw [h, h₀, hd, pow_succ]
    ring
  unfold prefixValue
  exact_mod_cast he
~~~

## Finite verification receipt

**Finite certificate, completed.** [Verifier](../../scripts/phase59_w1_d_quad_nonmonic_sol.py). Math baseline `530d2a864db055eeb0e6638b9ebf73c4c45c5ab2`, inspected branch `research/phase-59-classical-digit-distribution` at `2a5b64e0506d4ee2f386bba8f797b2d068c5f722`. The diff between these revisions was confined to Phase 58 bookkeeping notes. This was a self-audit in a shared checkout. No files beyond the two owned artifacts or commits belong to this work packet. Cross-model review is not independent human peer review.

- Script SHA-256 `afc0cd44824b66a41c3b6099ff649e3663aa4f750b7f80f6c8528982f4ff265a`, verified before and after the paired runs and in transit to Hail.
- Windows Python 3.13.13. Both `python -I -B scripts/phase59_w1_d_quad_nonmonic_sol.py` and `python -I -B -O scripts/phase59_w1_d_quad_nonmonic_sol.py` exited 0 with empty stderr and byte-identical stdout of 1,901 bytes, SHA-256 `76afd7f010f422a20a45b89692518286cb416a8e3eb96cea5780c3aaef9a7937`.
- Hail Linux x86-64, Python 3.14.4. The same bytes ran with `python3 -I -B` and `python3 -I -B -O` from a temporary copy, with exit 0 and empty stderr in 2,438 and 2,534 ms. Their byte-identical stdout was 1,884 bytes, SHA-256 `43b81b40ecd0554350dc2a907cef9db180682b9c5f5d792ffacff5e14bcb4c84`. The 17-byte difference from Windows matches the 17 line endings.
- The baseline Lean session on Hail accepted the blueprint definitions, the statement interfaces as temporary declaration stubs, and the two helper proofs via `lake env lean --stdin`. The Wave III main proofs are specified in this note and await implementation.
- The embedded AST check rejects float and complex literals and direct names, true division and `assert`. All six rejection controls fire. The finite checks use integer square-root brackets with strict signed endpoints for quadratic floors, Euclidean integer remainders for signed blocks, and rational intervals for the signed real carry tail. Both runs compare raw streams before any output decoding.
- Deterministic coverage includes 411,075 rational multiplication cuts in bases 2–10 through \(N=8\), multipliers 1–35, five fixed denominators and numerators \(-14,\ldots,14\). It realizes all 5,670 corresponding carry values on zero input prefixes. The ten quadratic pairs give 833 paired cuts across five bases, including 127 negative scaled integer parts counted across settings and four settings requiring a later common prefix than the larger root alone. The exact binary minimum search treats \(a=1,\ldots,299\), with direct bounded scans as a second check. Exact finite-state searches cover base three \(a=1,\ldots,40\), base four \(a=1,\ldots,24\), base six \(a=7\), and base ten \(a=9,11,37,99\).
- The reflected carry counts include cuts \(0,\ldots,4096\) in binary and \(0,\ldots,1024\) in bases three and ten, with 24 lookahead digits and sampled exact rational tail intervals including all observed nonpositive cuts. In the order \(b=2,3,10\), the zero/negative counts are \(5/6,\,2/4,\,1/1\) for \(\sqrt2\) and \(3/6,\,3/3,\,0/2\) for \(\varphi\). The varying-root control checks 308 consecutive-block zero cuts in 44 cases (\(b=2,3,4,10\), \(m=2,\ldots,12\)). The synthetic endpoints check the size of the designated one-predecessor budget at four stage indices. These finite measurements establish the listed cuts and arithmetic assertions. The asymptotic proof status is given above.
