# Phase 61 W1-A1 · Signed Taylor returns for the literal logarithm

**Paper proof.** A single directed cell count costs at most \(4\ell/3\) in clock measure when an arc of length \(\ell\) contains the good total phases. **Conditional (using Stoneham normality External input).** On proportional internal-start windows \(I\subset B_q\) of fraction \(\rho\) (where \(\rho\le 2/3<3/4\); in general \(\min(3/4,\rho)\delta\)), a persistent cell deviation \(\delta\) gives a discrepancy gap of \(\rho\delta\). **Paper proof.** The unadjusted \(\operatorname{atanh}(1/3)\) sum recovers the absolute Taylor numerator with a strictly **positive** rounding error at each start. This identifies the origin even against BA-268's protected lattice lift.

**Conditional.** For all sufficiently large \(q\), Krisman's denominator theorem forbids two identical genuine remainder words at a label return \(h=q/9\) or a finite-clock return \(h=q/3\) if their length exceeds \(h\) by a fixed positive fraction of the packet and both words fit inside \(B_q\). At the logarithmic guard length the reciprocal-error exponent in base 2 falls short by \(2h-O(\log q)\). **Paper proof.** A fair Cantor translate with the same core satisfies the *full denominator-form bound* almost surely and avoids every native match. **Open.** For the literal \(X=\ln 2\), both \(H_{B_q}(0)\ge1\) on unbounded packets and \(D^-(X;4)<1\) (`OB-12`) remain open in this route.

The starting checkout was \(\mathtt{ab69fc280a9b5e9d7c2568ce1df1f2ea49f21f43}\). The Phase 60 inputs were the [logarithm exchange](../phase60/w2-ex-log-ab-astra.md), [B1 clock and signed displacement](../phase60/w1-b1-log-clock-astra.md), and [B2 raw and genuine tests](../phase60/w1-b2-log-bias-sol.md). The return families below are fixed by the Stoneham clock on **all** \(q=3^a\), \(a\ge3\).

## 1. A single cell on the internal starts

Write \(S=\sum_{a\ge1}2^{-3^a}/3^a\), \(S_j=S+j/9\), \(R_j=X-S_j\) for \(0\le j<9\), and \(d(z)=\lfloor4z\rfloor\bmod4\) with residues in \(\{0,1,2,3\}\). Put \(B_q=\{n:q<2n<3q\}\), \(W_q=\{n\in B_q:2n\le w\}\), and \(w=2\lfloor5q/8\rfloor\). The genuine pair is \((L_{n,j},C_{n,j})=(d(3\cdot4^nS_j),d(4^n R_j))\). The count \(H_I(j)\) uses all starts in \(I\).

**Paper proof.** Let \(I\subset B_q\) be consecutive with \(M=|I|-1>0\), \(I^\circ=I\setminus\{\max I\}\), and \(N=1+\max I\). Use \(I^\circ\) for the cell count \(F\) and for the clock count error \(E\), the supremum of the absolute error from \(M\) times length over arcs of the phases \(\{4^n S_j\}\). Let \(u_{\alpha\beta}=0\) for \(\alpha=\beta\) and \(u_{\alpha\beta}=1/12\) otherwise. For extreme interval discrepancy \(D_N\) of the first \(N\) total phases, starting at \(n=0\), one has

\[
 |F-Mu_{\alpha\beta}|
 \le \max(4M/3,N)\,(1-D_N(X;4))+3E.
 \tag{1}
\]

Indeed, consider a circular arc of length \(\ell\) missing \(Nv\) prefix phases. The infimum of \(\ell+v\) equals \(1-D_N\) by taking complements for the other sign of discrepancy. If the arc contains a consecutive pair of prefix phases, lift them to \(x,y\in[a,a+\ell]\). Put \(c=(4x-y)/3\). Since \(4x-y\) is integral, \(3c\) is integral, and the hull of \(c\) and the lifted arc has length at most \(4\ell/3\). Denote the hull by \([c-\lambda_-,c+\lambda_+]\). In the reference comparison \((d(3g),d(c-g))\), \(g=\{4^n S_j\}\), translation by \(c\) fixes the label. On the twelve open subintervals \((k/12,(k+1)/12)\) of the translated clock the pairs are \((k\bmod4,3-\lfloor k/3\rfloor)\). They give each off-diagonal cell once. There is no clock at the subdivision endpoints because \(S_j\) is irrational. The reference count differs from \(Mu_{\alpha\beta}\) by at most \(E\).

For one cell, work in a lift and set \(l=c-\beta/4,\ r=c-(\beta+1)/4\). The clock interval for the digit \(\beta\) is the right-closed circular arc \((r,l]\). When the lifted total phase moves by \(s\in[-\lambda_-,\lambda_+]\), the arc moves by \(s\). For a gain in this digit the clock lies in \((r-\lambda_-,r]\) or \((l,l+\lambda_+]\). For a loss it lies in \((l-\lambda_-,l]\) or \((r,r+\lambda_+]\). This covers larger translations too, by using the whole circle for any sweep of length at least one. Each sign uses total length at most \(\lambda_-+\lambda_+\); restricting to label \(\alpha\) only reduces these counts. Hence the absolute change is bounded by \(4M\ell/3+Nv+2E\). If the good phases contain no consecutive pair, \(Nv\ge\lfloor N/2\rfloor\ge M/4\). The label alone is a union of three \(1/12\)-arcs, so \(|F-Mu_{\alpha\beta}|\le M/4+3E\) in that case. Take the infimum. The factor \(4/3\) in (1) uses a directed bound for **one cell**. The Phase 60 replacement bound \(16/3\) controls the whole table in total variation.

**External input.** The Stoneham number \(S=\alpha_{2,3}\) is normal in base 2, hence in base \(4^3\). On each progression \(n\bmod3\), its phase is uniformly distributed and the shifted clock differs by a fixed rotation. Thus \(E=o(M)\) on proportional windows, uniformly over arcs by grid approximation and differencing prefixes with \(M/N\) bounded below. [Bailey–Borwein, Theorem 1](https://www.davidhbailey.com/dhbpapers/nonnormality.pdf#page=4)

**Conditional.** On any such sequence with \(M/N\to\rho>0\) and \(\limsup |F/M-u_{\alpha\beta}|\ge\delta>0\), \(D^-(X;4)\le1-\rho\delta\). Here \(M/N\le2(q-1)/(3q+1)<2/3\), so the denominator in (1) is exactly \(N\). The internal fractions for the complete and early windows are respectively

\[
 \frac{2(q-1)}{3q+1}\ \longrightarrow\ \frac23,\qquad
 \frac{w-q-1}{w+2}\ \longrightarrow\ \frac15.
\]

The resulting gaps are \(2\delta/3\) and \(\delta/5\). With all starts use \(|I|/N\) and the same proof, yielding the same limiting constants. Without convergence of the fraction use its positive lower limit. A single fixed nonzero shift is allowed because the total remains \(X\). A deficit in an off-diagonal cell can supply a gap even when there is no native match.

## 2. The absolute origin and the paired signed test

**Paper proof.** For an even binary index \(i=2n\) in the packet put \(e=3q-1\) and

\[
 s_q=\sum_{3^a\le q,\ a\ge1}\frac{2^{-3^a}}{3^a},\qquad
 Y_i=\sum_{\substack{k\le i\\k\notin\{3,9,27,\ldots\}}}\frac{2^{i-k}}{k},
 \qquad J_i=E_iY_i,
\]

where \(E_i\) is the lcm of the retained indices. The tail \(\tau_i=2^i(X-S)-Y_i\) is positive and less than \(1/(i+1)\). Let \(E^*=\operatorname{lcm}(1,\ldots,e)\), \(t=e+\lfloor\log_2 E^*\rfloor+5\), \(m_0=\lfloor(t+3)/3\rfloor\), and set

\[
 f=2\sum_{r=0}^{m_0-1}\frac{1}{(2r+1)3^{2r+1}},\quad
 C_t=\sum_{k=1}^t\frac{2^{-k}}{k},\quad
 V_{i,t}=\sum_{i<k\le t}\frac{2^{i-k}}{k}.
\]

The usual positive \(\operatorname{atanh}\) tail is bounded by \(3/(4(2m_0+1)9^{m_0})\). This is strictly smaller than the *first* omitted dyadic Taylor term \(2^{-(t+1)}/(t+1)\). Indeed \(t+1\le3m_0\) and \(3(t+1)2^{t+1}\le9m_0\,8^{m_0}<4(2m_0+1)9^{m_0}\), using \((9/8)^{m_0}\ge9/8\). Therefore \(0<f-C_t<2^{-t}/(t+1)\). The origin test on a proposed head \(H\) is

\[
 \mathcal R_i(H)=E_i\bigl[2^i(f-s_q)-V_{i,t}-H\bigr],\qquad
 \mathcal R_i(Y_i)=E_i2^i(f-C_t)\in\left(0,\frac{1}{16(t+1)}\right).
 \tag{2}
\]

Rounding \(E_i[2^i(f-s_q)-V_{i,t}]\) by \(\lfloor z+1/2\rfloor\) yields **the absolute \(J_i\)**. It suffices to round once at \(e\), then run \(Y_{k-1}=(Y_k-1/k)/2\) for \(e\ge k>q+1\), including odd \(k\). All these slots are retained. Neither this recovery nor the sign in (2) requires Krisman.

Fix \(p=q/9\) and \(i' = i+2h\) with \(h=p\) or \(3p\), both entries in the packet. At \(k=(i-q-1)/2\) the finite core is \(2^is_q\equiv-4^k/q\bmod1\). This follows from \(2^{q-3^a}\equiv1\bmod3^a\) for each power in the sum and \(2\sum_{a=1}^{\log_3 q}q/3^a=q-1\). Cubing \(4^{3^{a-2}}\equiv1+3^{a-1}\bmod3^a\) proves the next instance of that congruence. Consequently \(A s_q\equiv-h/(3p)\bmod1\) for \(A=2^{i'}-2^i\). The finite shifted label repeats too, since \(4^p\equiv1\bmod9\) for \(q\ge27\). At every packet start the positive label correction to \(12\cdot2^i(s_q+j/9)\) is less than \(2/q+3/(3q+2)<3/q\). The finite clock is on the \(1/q\)-grid and has distance at least \(3/q\) from the **next** integer after multiplication by 12. Hence its finite label equals the true label even when the finite phase is on a boundary.

Let \(D_h(i)=\sum_{r=1}^{2h}2^{2h-r}/(i+r)\), \(\Omega_i=\sum_{r\ge1}2^{-r}/(i+r)\), and \(K_{i,j}=\lfloor4(Y_i-2^ij/9)\rfloor\). The exact recurrence, unadjusted signed difference, and genuine displacement are

\[
\begin{aligned}
 J_{i'}-4^h(E_{i'}/E_i)J_i&=E_{i'}D_h(i),\\
 Y_{i'}-Y_i-A(f-s_q)&=A(X-f)+\Omega_i-\Omega_{i'}>0,\\
 2^{i'}R_0-2^iR_0&\equiv AX+h/(3p)-A(S-s_q)\pmod1.
\end{aligned}
\tag{3}
\]

In the short displacement the correction to \(AX+h/(3p)\) is **positive** and lies strictly between \(h/((i+1)(i'+1))\) and \(2h/((i+1)(i'+1))\), by the first term and the full sum of the geometric weights. The genuine correction is **negative**. The absolute two-entry recovery offset obeys
\(\mathcal R_{i'}(Y_{i'})/E_{i'}-\mathcal R_i(Y_i)/E_i=A(f-C_t)>0\).
The first line of (3) is invariant under changing the origin by \(Y_i\mapsto Y_i+2^i\Delta\). The pin to the literal origin is the small interval in (2).

For carries put \(u_{i,j}=\{4(Y_i-2^ij/9)\}\) and \(\chi_{i,j}=\lfloor u_{i,j}+4\tau_i\rfloor\in\{0,1\}\), including equality at the upper quarter boundary. The true unwrapped quarter floor is \(K_{i,j}+\chi_{i,j}\). At the repeated label, the signed difference of the two unwrapped true quarter floors is exactly

\[
 (4^h-1)K_{i,j}+\left\lfloor 4^h u_{i,j}+4D_h(i)\right\rfloor
                  +\chi_{i',j}-\chi_{i,j}.
\tag{4}
\]

This follows by inserting the shift \(2^ij/9\) into the exact affine head recurrence. The integer \(K_{i,j}\) supplies the absolute offset and the two carries decide the boundary transfer. One can use (4) without evaluating \(\Omega_i\) as a real number.

**Paper proof, signed cell test.** On a prescribed interval restrict to the starts of label \(\alpha\). With \(\zeta^2=-1\), \(\Im\zeta>0\), let \(A_r=\sum_{L_{n,j}=\alpha}\zeta^{r(K_{2n,j}+\chi_{2n,j})}\) for \(r=1,2\). For a cell \((\alpha,\beta)\) and label count \(M_\alpha\),

\[
 4F-M_\alpha=2\Re(\zeta^{-\beta}A_1)+(-1)^\beta A_2.
\tag{5}
\]

This is four-point inversion and can be checked with real and imaginary parts in integers. Its right side tends to \(-M/4\) to leading order for a diagonal reference cell and to \(M/12\) for an off-diagonal reference cell as \(M_\alpha/M\to1/4\). A fixed signed excess or deficit from these reference values on unbounded proportional windows would invoke (1). Pairing starts by \(h=p\) gives a coboundary test of this idea. For any \(r\), the sum of \(\zeta^{r(K_{i',j}+\chi_{i',j})}-\zeta^{r(K_{i,j}+\chi_{i,j})}\) along a chain telescopes to the two endpoint values. The packet has \(p\) such chains, each of length nine. The endpoint expression can have either sign in a real character projection. The positivity in (3) is an unwrapped head inequality, and reduction modulo four in (4) retains the full floor and carry. It supplies no sign for (5). This is the missing step even when all packets and placements are specified in advance.

## 3. Four origins tested against the same absolute integer

**Paper proof.** For a competing total \(X'=X+\Delta\) use the control head \(H=Y_i+2^i\Delta\) so the tails and in-packet increments are preserved. Equation (2) at the **unadjusted** \(f\) changes by \(-E_i2^i\Delta\). The following margins reject each control using this same test.

- For \(4S+1/3\), \(\Delta< -1/6\). More generally \(1/2<X-4S<8/15\). The lower bound follows from \(X>56/81\) by the first two atanh terms and \(4S<7/40\) by retaining \(3\) and bounding the dyadic tail from \(9\). The upper bound follows from \(X<7/10\) by the same two terms and their geometric tail, and \(4S>1/6\). The origin error for this control is positive and exceeds the allowed interval.
- In the fair Cantor control \(4S+Y\), every \(Y\in\{1,2\}_4^{\mathbb N}\) lies in \([1/3,5/12]\cup[7/12,2/3]\), from the first digit and the range of its tail. Thus \(|\Delta|>1/20\). The recovery error shifts up on the lower arm and down on the upper arm. This applies to every point of the BA-277 family, including the smooth, normal, uniform-marginal points.
- The B2 digit-coupled Cantor map sends input digits \(0,1,2,3\) to \(1,1,2,2\). Its output has the same two-arm support and the same strict clearance. No independence assumption enters this rejection.
- For BA-268 take its nonzero protected lift \(\Delta=z/(2^{q+1}g)\) with \(g\mid E_{q+1}\), as in Phase 60 B1. The extra numerator \(E_i2^i\Delta\) is a nonzero integer on every row. In the representative \(z>0\) its recovery error is less than \(-15/16\). A negative representative is also excluded. The unchanged recurrence in (3) holds for that lift. Using \(f+\Delta\) in (2) would recover its shifted numerator.

The fixed controls have \(|E_i2^i\Delta|>E_i2^i/20\), so the intervals in (2) are disjoint with ample clearance. The one-third and both Cantor controls have native remainder-label separation of at least \(1/3\) on the circle, so no two of those phases can occupy the same quarter. BA-268 instead suppresses the early total phases by its packet-dependent origin. The signed comparisons above distinguish all four as origins. An escape on unbounded literal placements still requires an estimate of the quarter decisions in (4).

## 4. Denominator form at the same cut

**External input.** Krisman, Theorem 1.1, treats \(x=u\log s+v\) with \(s>0,\ s\ne1\) rational, \(u\ne0\) rational and \(v\) rational. For every fixed finite prime set \(D\) and \(\epsilon>0\) there is a threshold \(Q_0(x,D,\epsilon)\) such that for all integers \(Q\ge Q_0\) and all \(P\in\mathbb Z\),

\[
 |x-P/Q|>s_D(Q)Q^{-2-\epsilon},\qquad
 s_D(Q)=\prod_{d\in D}d^{v_d(Q)} .
\]

Unreduced fractions are permitted. The threshold is ineffective. The paper reports a Lean formalization for Theorem 1.1. This route checked the primary statement and uses it as an external input. [Krisman, Hexagon 2612.00577v1, PDF p. 2 and §8](https://hexagonmath.org/pdf/2612.00577v1#page=2)

**Paper proof, mixed denominator and the exponent.** Suppose two genuine length-\(m\) words of \(R_0\) agree, starting at \(i\) and \(i'=i+2h\) as in (3). Their fractional phases differ by less than \(4^{-m}\) because they are in the same half-open \(4^{-m}\)-interval. With \(A=2^i(4^h-1)\), the appropriate rational is \((k-h/(3p))/A\) for some integer \(k\). Write it as \(P/Q\) with \(Q=bA\), \(b=3\) at \(h=p\) and \(b=1\) at \(h=3p\). Taking \(D=\{2,3\}\) gives

\[
 s_D(Q)=2^i q,\qquad r=Q/s_D(Q)=\frac{b(4^h-1)}q,\qquad
 |X-P/Q|< \frac{4^{-m}}{A}+v_q,\quad v_q=\frac{2^{1-3q}}{3q}.
\tag{6}
\]

The valuation used here is \(v_3(4^h-1)=1+v_3(h)\). For powers of three it follows at each cubing from \(z^2+z+1\equiv3\bmod9\) when \(z\equiv1\bmod3\). For any fixed additional prime different from 2 and 3 the valuation in these powers of \(4\) is bounded, since successive factors \(z^2+z+1\) have gcd dividing 3 with \(z-1\). Once an extra prime divides a stage it retains precisely its existing valuation at subsequent stages.

The critical reciprocal error before applying any orbit scaling is \(Qr=Q^2/s_D(Q)\). The two upper-bound terms in these units are exactly

\[
 Qr\left(\frac{4^{-m}}A+v_q\right)
 =\frac{b^2(4^h-1)}{q4^m}
  +\frac{b^2 2^i(4^h-1)^2}{q}\,v_q .
\tag{7}
\]

In base-2 logarithms the bound (6) has reciprocal-error exponent
\(\min(i+2h+2m,3q)+O(\log q)\), and the threshold requires \(i+4h+O(\log q)+\epsilon\log_2 Q\). Thus the two relevant excesses are \(2(m-h)\) and \(3q-i-4h\). With both words inside \(B_q\) one has \(i+2h+2m\le3q+1\); the two excesses are at least \(2\eta q-1\) if \(m\ge h+\eta q\). Also \(\log_2 Q\le 3q+O(1)\). This gives a contradiction for all sufficiently large \(q\), conditional on the theorem with any fixed \(0<\epsilon<\eta/2\). The bound with \(D=\varnothing\) would require excess over \(2i+4h+O(1)\) and its word term gives none when \(0<2(m-h)<i\). The pure smooth theorem does not apply to \(Q\) because \(r\) grows exponentially and has unbounded prime support as \(q\) grows. Absorbing \(r\) into the real number would change that number and its threshold with the packet.

**Paper proof, barrier at the guarded cut.** For a word of length \(m=O(\log q)\), the word term in (7) alone has logarithm \(2h-O(\log q)>0\). This is the rate of that upper-bound term, regardless of whether the true error happens to be smaller. At \(m=h\) it has size comparable to \(1/q\), and \(Q^\epsilon/q\to\infty\) for each fixed \(\epsilon>0\). Thus even that boundary gives no fixed exponent margin. The logarithmic guards in Phase 60 impose restrictions on words and do not imply equality of longer genuine words. For two **frozen short heads** in the same \(4^{-m}\) cell, there is additionally an ordinary-tail difference of order \(h/q^2\) in the scaled phase, by (3). Two equal **live short words** have terminal drifts and may carry as in (4), so equality of those words cannot be substituted into (6).

One way to correct the frozen-head comparison is to subtract the first \(d\) terms of \(\Omega_i-\Omega_{i'}\) from the phase error. The correction has denominator dividing

\[
 B_d=2^d\operatorname{lcm}(i+1,\ldots,i+d,i'+1,\ldots,i'+d).
\]

For the displayed unreduced denominator \(Q B_d\), the new residual cofactor is at least \(r\). The discarded positive tail starts at \(2h\,2^{-(d+1)}/((i+d+1)(i'+d+1))\). Dividing by \(A\) to return to the approximation of \(X\) and multiplying by the new critical reciprocal gives at least

\[
 \frac{b h r}{(i+d+1)(i'+d+1)}.
\]

For \(d=O(q)\) this grows exponentially. Thus the triangle bound using this tail correction and denominator also misses at the critical exponent. These are barriers for the displayed approximants and error bounds. A smaller actual error or systematic large cancellation needs separate control. In particular reduction by \(\gamma=\gcd(P,Q)\) would improve the denominator-form threshold by the exact factor \(\gamma^{2+\epsilon}/s_D(\gamma)\); (3) and equal-word information supply no such uniform exponential gcd gain.

## 5. Denominator form still permits perpetual native avoidance

**Paper proof.** Let \(\mu\) be the law of \(Z=4S+Y\) with independent fair \(\{1,2\}\) base-4 digits in \(Y\). By the cylinder estimate, any interval of length \(l\) has mass at most \(4\sqrt l\) (at lengths greater than 1 use the trivial probability bound). Fix \(D,\epsilon\) and group denominators \(Q=s r\) by the **exact** smooth part \(s=s_D(Q)\) and by \(R\le r<2R\) for \(R=2^k,\ k\ge0\). Distinct fractions \(P/(s r)\) in a group are separated by at least \(d_0=1/(4sR^2)\), by the common factor \(s\) and the integer cross difference. The radius corresponding to \(s_D(Q)Q^{-2-\epsilon}\) is at most \(H=4d_0(sR)^{-\epsilon}\).

For \(sR\) large with \(H\le d_0\), cover the support by the depth \(k_0\) cylinders with \(4^{-k_0}\le d_0<4^{1-k_0}\). There are at most \(2d_0^{-1/2}\) cylinders. Each enlarged by \(H\) on either side has length at most \(3d_0\), so at most four distinct fraction centers in the group can meet it. The union of the closed approximation balls therefore has mass at most

\[
 2d_0^{-1/2}\cdot4\cdot4\sqrt{2H}
 <96(sR)^{-\epsilon/2}.
\]

The sum over \(R=2^k\) is geometric and the sum over \(s\) converges by the finite Euler product \(\prod_{d\in D}(1-d^{-\epsilon/2})^{-1}\). First Borel–Cantelli, then intersection over all finite \(D\) and \(\epsilon=1/j,\ j\ge1\), gives the strict eventual full denominator-form inequality for almost every \(Z\). Each exceptional shell has finitely many denominator values, and equal rational centers were counted as one. This proof allows every integer numerator and does not require reduction.

With Stoneham normality as **External input**, intersect this full-measure set with the Phase 60 normal and uniform-marginal set. The latter follows by testing finite Cantor digit cylinders against deterministic clock arcs. The centered weighted means have variance \(O(m/N)\) for depth \(m\) by disjoint-digit independence. Apply Chebyshev and Borel–Cantelli on square lengths, interpolate, and intersect over the countable tests. The resulting product law with the uniform clock gives both uniform remainder and rounded marginals, and the same argument with \(\{4^nS\}\) gives normality of \(Z\). The displacement is still in \([1/3,2/3]\) at every native start. This strengthens the Phase 60 smooth control and rules out a native-match deduction from the shared core, normality, uniform marginals, and the denominator-form inequality. The example itself satisfies \(D^-(Z;4)=0\) by normality. [Phase 60 B1, fair Cantor control](../phase60/w1-b1-log-clock-astra.md#c-a-cantor-family-satisfying-all-the-smooth-bounds) · [Phase 60 exchange, product law](../phase60/w2-ex-log-ab-astra.md#fair-cantor-and-digit-coupled-cantor-calculations)

## 6. Exact replay and Wave II handoff

**Finite certificate.** The standalone [integer and fraction verifier](../../scripts/phase61_w1_a1_ln2_sol.py) uses two rational enclosures of \(X\), an independent extended core bracket, and exact open interval floors. It audits its own AST and eight rejection probes. It recovers the absolute terminal integer and every row by the backward recurrence, compares the signed identities on both return families at all admissible rows for the prescribed powers \(q=27,81,243,729\), and tests all nine shifts. The 15,120 shifted pair checks, both directed cell sweeps, reference cells, exact window fractions, Fourier inversions, adversary clearances and denominator threshold calculations are finite checks. The BA-268 branch constructs its own nonzero positive lift, even when the CRT class is zero. The five fixed sample packets \(q=9,27,81,243,729\) have native genuine full-packet counts \(2,12,24,56,192\) and early counts \(0,0,3,6,26\). On the \(q=729\) Phase 60 guard the specified entries \(738,900\) have the same labels \(330210\); their first three genuine digits are \(030\) and \(001\).

For the fixed off-diagonal cell \(j=0,\ L=0,\ C=1\), the signed integer \(12F-M\) on full internal windows is \((-8,22,-32,-86,-284)\) in the same packet order. On early internal windows it is \((0,-2,3,-17,-54)\), where the first window has no internal pair. The changes of sign occur in genuine words and use the same counting rule at every cutoff.

~~~sh
python -I -B scripts/phase61_w1_a1_ln2_sol.py
python -I -B -O scripts/phase61_w1_a1_ln2_sol.py
~~~

**Finite certificate, replay receipt.** Both modes on Windows CPython 3.13.13 and Hail Linux CPython 3.14.4 exited zero, produced the same 1,924 ASCII/LF bytes on stdout, and left stderr empty. Hail read the identical source bytes from a memory-backed descriptor.

- Source, 17,756 bytes, SHA-256 \(\mathtt{ba5b8d9a9533612cd38273de4831b2cfc8264452affe59acb63fd99cb8d59e2c}\).
- Stdout, SHA-256 \(\mathtt{5cc29cff7c9f5fc4af166d39f7c82860452906c532fbb108bc9e85fddc6d1e25}\).
- Stderr, SHA-256 \(\mathtt{e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855}\).

- **W1-A2.** For a native return at \((i,i')\), exchange \(q,h,i,i',t,E_i,E_{i'},J_i,J_{i'}\) and the absolute origin residual in (2), together with \(K_{i,0},K_{i',0}\) and both \(\chi\)'s. The signed correction without the absolute offset survives BA-268. A native recurrence argument needs a literal quarter escape; denominator form by itself still admits the fair Cantor control in §5.
- **W1-H.** Count each directed cell on the first \(M=|I|-1\) internal starts if using (1) with the stated exact fractions. Record whether any tested word is genuinely greedy, frozen at an entry, or assembled from live short decisions. For a genuine equal-word event exchange \(i,h,m,b,Q,s_D(Q),r\), both cut errors in (6), and any numerator gcd before claiming an exponent. For the guarded return, report both carries and counts without using them to choose the packet family.

**Open.** The literal origin has a unique numerator and exact signed quarter decisions. This route has no lower bound for the number of native escapes on unbounded packets and no fixed cell deviation on unbounded proportional windows. There is no benchmark update. The analytic inequalities and metric control are paper arguments. The explicit finite checks establish the stated samples. Review provenance is author self-review and exact replay. Cross-model review is not independent human peer review.
