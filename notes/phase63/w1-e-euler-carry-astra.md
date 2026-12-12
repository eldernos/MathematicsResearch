# Binary carries for Euler's number at growing restart widths

Phase 63 Wave I, W1-E-EulerCarry. This note concerns \(e=\exp(1)\), BC-16 and OB-16. Logarithms are natural unless marked. All asymptotic horizon statements below refer to **every sufficiently large integer** \(N\).

**Paper proof.** There is a signed numerator exclusion beyond the lag test. Strip the trailing binary zeros of the departure numerator and call the reduced exponent \(n\). Write \(d=2n-t\) for the deficit at the first hit. In the range \(2^{2\max(0,d)}=o(n/\log n)\), the excluded share of individual integer carries in the unclipped first-hit band \([W/3, 2W/3)\) (and in the clipped lag-passing band for all \(K \ge 5\)) tends to one, uniformly in the width \(K\) (as \(n \to \infty\)). In particular the exact power carry on the original BA-285 doubling steps fails the literal Euler test. A displacement of the spikes by about half a binary logarithm of the Padé index escapes the sufficient cutoff while keeping the same limiting ordinary share zero.

**Paper proof.** Applying cutoff (5) to the entire passing lag band can reject only \(O(\log\log N)\) whole edges. The count uses the actual growing width. A small surviving set of integers can contain the only carry used.

**Open.** The bound \(100M_N\ge J-1\) for the number of disjoint rejected edges on the literal chain remains unproved. There is no unconditional coefficient improvement here. The changed sparse orbit tests the scope of a sufficient inequality. It supplies no Euler numerator identities.

Sources for the definitions and the comparison are [GF-540](../../docs/registry/GF.toml#L8265), [BA-285](../../docs/atlas/barriers.toml#L4583), [BA-290](../../docs/atlas/barriers.toml#L4663), [Phase 62 (E1)–(E3)](../phase62/w1-d1-pi-euler-sol.md#e--the-integer-window-after-a-first-hit) and [the sharp geometry cutoff](../phase62/w2-ex-quad-pie-sol.md#4-e--exact-limit-of-the-first-hit-geometry-in-base-two).

## 1. Which coefficient the edges would buy

**Paper proof.** Put \(x_j=\{2^j e\}\), \(f_j=\|2^je\|\) (distance to the nearest integer), \(s=1/3\), \(\delta=1/8\) and \(\gamma_j=(2/3)2^{-7j/8}\). A departure is exceptional precisely if \(f_j<\gamma_j\), and ordinary otherwise. For \(X=\log N\) use
\[
 p_0=\lceil X^2\rceil,\quad K=\left\lfloor\log_2\frac{N}{3X^3}\right\rfloor-1,\quad
 t(u)=\min\{j\ge u:f_j\ge s\},\qquad p_{i+1}=t(p_i)+K .
\]
Stop at the first \(p_J\ge N-1\). There are \(J\) departures \(p_0,\ldots,p_{J-1}\), including the seed and the step that overshoots. Only \(J-1\) edges have two departing endpoints. Call an edge rejected if the signed test in §2 rules out two exceptional endpoints. Let \(M_N\) be the maximum number of pairwise vertex-disjoint rejected edges. Every such matching charges distinct ordinary departures, so their count \(O_N\) satisfies \(O_N\ge M_N\). On a run of \(r\) consecutive rejected edges alternate edges give \(\lceil r/2\rceil\), optimal by the vertex count. In particular \(R\) raw rejections give \(M_N\ge R/2\).

At consecutive nonhits the nearest integers double, since their integer difference has magnitude below \(3s=1\). At the hit the propagated magnitude belongs to \([s,2s)\), also for the immediate hit. Irrationality ensures finite waits. In particular
\[
 s2^{u-t(u)}\le f_u<2s2^{u-t(u)}.
\]
An ordinary departure has \(t(u)<15u/8\). For every start \(t(u)\le2u+O(\log(2u))\). Indeed take the first Euler denominator \(q_i\ge 2Q\), \(Q=2^u\). The columns proved in §2 grow at least geometrically over pairs with partial quotients \(O(i+1)\), so \(q_i=O(Q\log(2Q))\). Coprimality gives \(|Qh_i-mq_i|\ge1\) for every integer \(m\), and \(|q_i e-h_i|<1/q_{i+1}\). Thus \(f_u\ge1/(2q_i)\), which gives the asserted wait.

Every restart adds \(K=O(X)\), even after an ordinary step. Since \(X^2\le p_i<N-1\) for \(i<J\), the log of each step ratio is at most \(\log(15/8)+O(1/X)\) or \(\log 2+O(1/X)\) according to its status. Therefore
\[
 X-2\log X-O(1)
 \ \le\ \log(p_J/p_0)
 \ \le\ O_N\log(15/8)+(J-O_N)\log2+O(J/X).
 \tag{1}
\]
This counts the actual terminal step. It first gives \(J\gg X\). No upper estimate \(J=O(X)\) is needed.

Let \(D_N(e;2)\) be the extreme interval discrepancy of \(x_0,\ldots,x_{N-1}\). Complementation turns \(N(1-D_N)\) into the infimum of \(N\ell+\#\{j:x_j\notin I\}\) over half-open circular arcs \(I\) of length \(\ell\). Arcs of length at least \(X^3/N\) cost at least \(X^3\). For shorter arcs with no adjacent pair in the arc, at least \((N-1)/2\) indices are outside. Otherwise some \(x_m,x_{m+1}\in I\) give \(f_m\le\ell\), hence \(f_j\le 2\ell\) whenever \(x_j\in I\). For \(j\in[t_i-K+1,t_i]\), \(t_i=t(p_i)\), one has \(f_j\ge s2^{j-t_i}>2\ell\) by \(2^K\ell<s\). These \(K\)-blocks start above zero, and \(t_{i+1}\ge t_i+K\) makes them disjoint. Use only \(i=0,\ldots,J-2\), for which \(t_i+1<N\). Losing at most the terminal block gives
\[
 N(1-D_N)\ge\min\{X^3,(N-1)/2,K(J-1)\}.
 \tag{2}
\]

**Conditional.** If \(M_N\ge\rho J-o(J)\) uniformly, (1) gives \(J/X\ge 1/(\rho\log(15/8)+(1-\rho)\log2+o(1))\) up to a factor tending to one. Since \(K/X\to1/\log2\), (2) gives
\[
 \liminf_{N\to\infty}\frac{N(1-D_N(e;2))}{(\log N)^2}
 \ \ge\ \frac{1}{\log2\,\big(\rho\log(15/8)+(1-\rho)\log2\big)}.
 \tag{3}
\]
In particular \(100M_N\ge J-1\) suffices for \(\rho=1/100\). The single log in the prose following Phase 62 (E4) loses the packing factor. The square agrees with [Phase 61 (5)](../phase61/w1-d1-euler-quad-astra.md#1-what-the-euler-chain-samples). A finite positive share does not give (3) with positive \(\rho\).

## 2. Exact signed intervals

**Paper proof, including the Euler columns.** This derivation avoids needing the continued fraction as an external assumption. Start \(D_0=D_1=1,\ E_0=1,\ E_1=3\) and use \(V_{j+1}=(4j+2)V_j+V_{j-1}\) for both sequences. Set
\[
 I_j=\frac{1}{j!}\int_0^1 [x(1-x)]^j e^x\,dx .
\]
Then \(I_0=e-1\), \(I_1=3-e\). Using \((1-2x)^2 = 1 - 4x(1-x)\) and twice integrating by parts for \(j\ge1\) (both boundary terms vanish because \([x(1-x)]^{j+1}\) and its first derivative vanish at \(x=0,1\) for \(j\ge1\), following Euler / Hermite–Cohn), we get \(I_{j+1}=I_{j-1}-(4j+2)I_j\). Thus \(D_j e-E_j=(-1)^j I_j\) and \(0<I_{j+1}\le I_j/(4j+4)\). The regular continued fraction with \(a_0=2,\ a_{3j-1}=2j,\ a_{3j}=a_{3j+1}=1\) for \(j\ge1\) and \(a_1=1\) has columns \(h_i/q_i\). Starting at \(2/1,3/1\), the ordinary recurrence gives at \(3j-1,3j,3j+1\) the vector columns
\[
 (V_{j+1}-V_j)/2,\quad (V_{j+1}+V_j)/2,\quad V_{j+1},
 \qquad V_j=(E_j,D_j).
\]
The adjacent determinant \(h_i q_{i+1}-h_{i+1}q_i=(-1)^{i+1}\) follows by induction. Successive closed intervals nest and shrink to the limit of the full columns, \(e\). Their endpoints lie strictly on opposite sides, since the next two intervals remove both endpoints. Irrationality follows also from \(0<I_j\to0\), impossible for a rational with a fixed denominator.

For an actual edge \(u\to v\) put \(t=t(u), L=t-u,\ v=t+K,\ W=2^K,\ D=2^{v-u}\). Let \(m_u\) be the nearest integer to \(2^ue\) and \(\epsilon=\operatorname{sgn}(2^ue-m_u)\). In successor units \(Y=\epsilon(2^ve-Dm_u)=Df_u\). The first-hit band is \([W/3,2W/3)\) if \(t>u\) and \([W/3,W/2]\) otherwise. For the converse halve the propagated magnitude before the hit, placing it below \(1/3\) at every earlier step.

For each \(j=u,v\) take the largest \(i\) with \(q_i\le 2^{15j/16}\). Use the ordered pair of values
\[
 \frac{\epsilon(2^v h_l-Dm_u q_l)}{q_l},\qquad l=i+4,i+5 .
 \tag{E1}
\]
Its width is \(2^v/(q_{i+4}q_{i+5})\). With \(A_0=1,\ A_m=mA_{m-1}+1\), a factorial enclosure is
\[
 \frac{\epsilon(2^v A_m-Dm_u m!)}{m!},\quad
 \frac{\epsilon(2^v(A_m+1)-Dm_u m!)}{m!}.
 \tag{E2}
\]
Order by sign. For \(m\ge1\), \(0<m!e-A_m<1\) by comparison with \(\sum_{r\ge1}(m+1)^{-r}\), strict beyond the first term. Increasing \(m\) resolves the nearest integer and sign, as well as the first hit by irrationality. Closed outer intervals suffice for rejection.

Intersect both (E1) intervals and (E2) with the first-hit band and \(Y<D\gamma_u\). Write \(I\) for the resulting interval of trial values. If empty, reject. Otherwise put \(\ell=\inf I,\ H=\sup I\). The number of integer carries \(c\) with \(I\cap(c-\gamma_v,c+\gamma_v)\ne\varnothing\) equals
\[
 \max\{0,\lceil H+\gamma_v\rceil-\lfloor\ell-\gamma_v\rfloor-1\}.
 \tag{E3}
\]
Indeed \(\ell-\gamma_v<c<H+\gamma_v\), including for singleton \(I\). A real double exception supplies \(m_v=Dm_u+\epsilon c\). Rejection means count zero. Feasibility is relative to the intervals and alone does not certify a double exception.

**Paper proof, geometric control.** Immediate hits at \(u\ge2\) are ordinary. Otherwise the lag-only interval is
\[
 [W/3,\min(2W/3,(W/3)2^{L+1-7u/8})).
\]
It is empty if \(8(L+1)\le7u\). If it passes, the exponent is at least \(1/8\), and \(2^{1/8}>17/16\). For \(K\ge5\) the right endpoint is strictly above \(W/3+2/3\), admitting \(c=\lceil W/3\rceil\) exactly. For \(K=4,\ u\equiv1\bmod8,\ u\ge9,\ L=\lfloor7u/8\rfloor\), the right endpoint is below \(160/27\) since \(2^{1/8}<10/9\). Neither 5 nor 6 is within \(\gamma_v<2/27\). This sharp distinction concerns geometry alone.

## 3. A signed exclusion on the actual numerator

**Paper proof.** Read \(m_u,\epsilon,t\) from the factorial enclosure. Put \(g=\nu_2(m_u)\), \(n=u-g\), \(q=2^n\), \(p=m_u/2^g\) (odd), \(Z=q(qe-p)\) and
\[
 d=2n-t,\qquad U=2^{\max(0,d)},\qquad
 2Z=\epsilon\,2^{2n+1-v}Y,\qquad |Z|<U .
 \tag{4}
\]
The last bound uses \(Y<2W/3\). We take \(n\ge2\), automatic eventually since the dyadics \(p/2^n\) approach the irrational \(e\). Let \(D_j\le q<D_{j+1}\) with largest \(j\), and take \(k=j\) if \(q\le4UD_j\), otherwise \(k=j+1\). Here and below \(k\) indexes full Padé columns and \(K\) is the restart width. For \(k\ge2\) we give an explicit sufficient cutoff. For a positive candidate \(c\), define
\[
 r(c)=\max(0,v-2n-1-\nu_2(c)).
\]
If
\[
 \boxed{\quad k\ge512\,U^2\,2^{r(c)},\qquad
 2^{2n+2-v-7v/8}\le\frac{1}{48k^2}\quad}
 \tag{5}
\]
then \(c\) is impossible even in the clipped outer boxes (E1)–(E3). The second inequality is automatic on all late lag-passing edges. Replacing \(r(c)\) by \(\max(0,v-2n-1)\) suffices to reject the **whole edge**. One can instead restrict the maximum to the carries left by a coarse factorial enclosure. For \(K\ge5\) all candidates lie in \([1,W]\).

### Proof of the gap used in (5)

The scale choice follows [Phase 53 §5](../phase53/w1-e-limit-transitions-astra.md#5-ternary-digits-and-denominators-supported-on-2-and-3). The signed expansion below retains a lower bound even in the case of equal absolute coordinates. Compare [the fixed-coordinate limit in Phase 55 §2](../phase55/w1-e-euler-sol.md#2-signed-tails-four-digit-cylinders-and-missing-symbols).

Write \(R=q/D_k,\ \sigma=(-1)^{k-1}\). The adjacent determinant \(E_kD_{k-1}-E_{k-1}D_k=2\sigma\) follows by recurrence, and the \(D_i\) are odd. Therefore every full column is reduced, and \(D_j>1\) cannot divide \(q\) once \(j\ge2\). If \(q>4UD_j\), then
\[
 1\le |E_jq-D_jp|<D_j U/q+2q/D_{j+1}<1/4+2q/D_{j+1}
\]
by the alternating errors and determinant. Thus \(1/4\le R\le4U\) in either case. We use \(j\ge2\) throughout the test. Define the literal signed coordinates
\[
 a=\sigma(D_{k-1}p-E_{k-1}q),\qquad b=\sigma(E_kq-D_kp),\qquad P=\sigma ab .
\]
They are odd. Inverting gives \(2q=aD_k+bD_{k-1}\) and \(2p=aE_k+bE_{k-1}\). Also \(D_k/D_{k-1}\equiv\sigma\bmod8\) by induction starting at 1 and applying \(R'\equiv4k+2+R^{-1}\) to the successive denominator ratios. Hence \(P\equiv-1\bmod8\) by reducing \(2q\) modulo eight.

Set \(x=D_{k-1}/D_k,\ z=D_{k-2}/D_{k-1},\ y=I_{k+1}/I_k\). Then \(0<z\le1,\ 0<y<1,\ x=(4k-2+z)^{-1}\), and
\[
 D_k I_k=\frac{2}{4k+2+x+y},\qquad
 2R=a+bx,\qquad Z=\sigma bR-\sigma R^2D_k I_k .
\]
The first equality uses \(D_{k+1} I_k+D_k I_{k+1}=2\). Thus \(|b|\le U/R+2R/(4k+2)\le5U\) and \(H_0=\max(|a|,|b|)\le9U\). Exactly,
\[
 \begin{aligned}
 \sigma(2Z-P)
 &= b^2 x-\frac{(a+bx)^2}{4k+2+x+y}\\
 &=\frac{(4k+2+y)b^2-(4k-2+z)a^2-2ab}
 {(4k-2+z)(4k+2+x+y)} .
 \end{aligned}
 \tag{6}
\]
When \(H_0\le k/4\), this gives the two-sided separation
\[
 \frac{1}{24k^2}< |2Z-P|\le \frac{2H_0^2}{k}\le\frac{162U^2}{k}.
 \tag{7}
\]
Indeed if \(a^2\ne b^2\), the leading term \(4k(b^2-a^2)\) has absolute value at least \(4kH_0\), while the remainder is at most \(7H_0^2\). If \(a^2=b^2\), the numerator is at least \((2+y-z)b^2>1\). The denominator is below \(24k^2\), and the first line of (6) gives the upper estimate. In particular the small nonzero correction cannot be discarded when the candidate is exactly at the center of a cell.

### From separation to rejected integers

The interval (E1) at \(v\) has width below \(2^{-7v/8}\) since both denominators exceed \(2^{15v/16}\). The actual \(Y\) is in that original interval even if the departure clipping subsequently removed it. A feasible \(c\) therefore satisfies
\[
 |2Z-\epsilon\,2^{2n+1-v}c|<2^{2n+2-v-7v/8}.
 \tag{8}
\]
On lag-passing edges \(v>15u/8-1\), \(n\le u\), and \(k=O(u)\) by denominator growth. Thus the right side is exponentially small in \(u\). Under (5) we have \(H_0\le k/4\) and (7) applies. The signed dyadic in (8) has reduced denominator \(2^{r(c)}\). Equality with \(P\) contradicts the lower bound in (7). Otherwise it differs from \(P\) by at least \(2^{-r(c)}\), whereas (7) and (8) give at most \(162U^2/k+1/(48k^2)<2^{-r(c)}\). This proves (5) for the actual signed numerators and the interval rule.

**Paper proof, uniform count.** Suppose just \(k\ge512U^2\) and the second inequality in (5). Put \(A=163U^2/k\). Every feasible integer satisfies
\[
 0<|\epsilon\,2^{d+1-K}c-P|\le A,\qquad P\equiv-1\bmod8.
 \tag{9}
\]
If \(d\le-2\), then \(|2Z|<1/3\), inconsistent with (7) and odd \(P\). If \(K\le d+1\), (5) already excludes everything. Otherwise set \(T=2^{K-d-1}\le W\). Even forgetting which product \(P\) occurs, (9) leaves at most \(2\lfloor AT\rfloor\) classes modulo \(8T\), with the central class deleted. In the entire range \(0\le c\le W\) this is at most
\[
 2\lfloor AT\rfloor\,(\lfloor W/(8T)\rfloor+1)\ \le\ \tfrac94 A W .
 \tag{10}
\]
The recurrence gives \(\log D_j=j\log j+O(j)\) by summing log ratios, hence \(k\sim n/\log_2 n\). For \(U^2=o(n/\log n)\), (10) is \(o(W)\). The lag-passing band has length at least \(W/48\), containing at least \(\max(1, \lfloor W/48 \rfloor) \ge W/96\) integers for every \(K \ge 5\) (while the unclipped first-hit band \([W/3, 2W/3)\) has size \(\ge W/3 - 1\) for all \(K \ge 1\)), so the excluded proportion tends to one as \(n \to \infty\) uniformly in \(K \ge 5\) (and at growing widths). The conclusion applies to integer choices **within** edges.

### Where the whole-band cutoff runs out

**Paper proof.** Suppose one tries to eliminate every candidate of the passing geometric band by (5) alone. For all large \(N\) the band contains an odd integer, since \(W/48>2\). For odd \(c\) the first inequality requires
\[
 k\ \ge\ 512\,2^{2\max(0,d)+\max(0,K-d-1)}
 \ \ge\ 256 W .
 \tag{11}
\]
The odd-carry threshold also suffices for the first inequality of (5) on every other carry. Since \(W\asymp N/X^3\) and \(k=O(u/\log u)\), this forces \(u\gg N/X^2\). Indeed first \(u\gg N/X^3\), hence \(\log u\sim X\). Each lag-passing departure jumps to \(v>15u/8-1+K\ge15u/8\). Between \(u\gg N/X^2\) and \(N\) there can be only \(O(\log X)\) such departures, even allowing arbitrary intervening steps. By (1) this is \(o(J)\).

Conversely, for fixed \(0\le a<2\) and \(0<\eta<2-a\), every lag-passing literal edge with \(n\ge N/(2X^a)\) and \(0\le d\le(2-a-\eta)\log_2 X\) is rejected by (5) for all sufficiently large \(N\). Here \(d+1<K\), the right side of the first inequality in (11) is \(256W2^d=O(N/X^{1+a+\eta})\), and \(k\gg N/X^{1+a}\). This gives whole-edge exclusions at growing widths without presuming that these edges occur. The upper obstruction concerns using (5) on **all** geometric candidates. It leaves free the count of failed lags, the effect of (9), and preliminary narrowing by actual signed residues.

## 4. What the sparse replay separates

**Paper proof.** Specialize [Phase 61 (1)](../phase61/w1-d1-euler-quad-astra.md#1-what-the-euler-chain-samples) to \(b=2,\alpha=15/16\). Put \(r_0=33/32,\ h_j=\lfloor\log_{r_0}j\rfloor,\ m_j=j-h_j\). Compare three fixed binary orbits, each \(x=\sum_{j\ge170}2^{-s_j}\), with
\[
 n_j=\left\lfloor\tfrac65 r_0^{h_j}2^{m_j}\right\rfloor,\qquad
 s_j=n_j\quad\text{or}\quad s_j=n_j+\lfloor m_j/2\rfloor+B\quad (B=-6,0).
 \tag{12}
\]
For \(j\ge170\), \(h_j\) increases by zero or one, giving a doubling or a reset, respectively. The gaps tend to infinity and are bounded below by a positive multiple of the current spike. At \(s_j-1\) the phase is \(1/2+o(1)\), while from \(s_{j-1}\) through \(s_j-2\) it is at most \(1/4+o(1)\). This proves the first-hit law and \(t(u)\le2u+O(1)\) since the added shifts can only decrease \(s_{j+1}-2s_j\) up to a bounded constant. For large \(N\), \(K=o(p_0)\). Starting with the first future spike at the seed, successive restarts visit every spike up to the stop, including resets. Thus \(J\asymp\log N\) and the reset count through the terminal step is \(O(\log\log N)\) since \(j=O(\log N)\) and \(h_j=O(\log j)\).

The true Euler denominator labels of these other orbits are taken at the same exponent \(15u/16\). Their triple indices \(\lambda\) (also allowing bounded index changes) satisfy \(\lambda\log_2\lambda+O(\lambda)=15u/16\) by the recurrence. For \(u=s_j+K-1\), \(\log_2u\sim j\), and
\[
 \lambda/2^{m_j}=(9/8)(r_0^{h_j}/j)(1+o(1))
 \ \in\ [12/11-o(1),9/8+o(1)] .
\]
This remains away from the dyadic tubes of relative width tending to zero and the annuli \([(8/7)8^a,(7/4)8^a]\) in every octave.

At such a departure, \(m_u\) for the sparse orbit has exactly \(K-1\) trailing zeros. The reduced exponent is \(n=s_j\). For \(t=s_{j+1}-1,\ v=t+K\), both signed remainders are positive and
\[
 Y=2^{K-1}+\sum_{l>j+1}2^{v-s_l},\qquad c=2^{K-1}.
\]
The tail is below \(1/2\) even on a reset. A doubling gives \(f_u=2^{u-s_{j+1}}(1+o(1))<\gamma_u\) since \(s_{j+1}/u\to2\). A reset gives an ordinary departure since that ratio tends to \(33/32<15/8\). On consecutive doubling departures the actual carry survives (E3) with the sparse orbit's **own** enclosures. Only the seed edge and at most two incidences per reset can reject. In particular \(M_N/J\to0\) for all three orbits.

**Paper proof, comparison on identical inputs to (5).** Test whether a literal Euler edge can have those \(n,t,v,c\). The \(k\) in (5) is determined by \(n,t\) alone. On original doubling steps \(n_{j+1}=2n_j+e_j\) with \(e_j\in\{0,1\}\), so \(d=1-e_j,\ U\le2,\ r(c)=0\). The first bound in (5) holds eventually regardless of \(K\). This rejects the original power carry for literal \(e\).

For shifted doublings \(m=m_j,\ m_{j+1}=m+1\) yield
\[
 d=2\lfloor m/2\rfloor-\lfloor(m+1)/2\rfloor+B+1-e_j,\qquad
 2^{m+2B-3}\le U^2\le2^{m+2B+2}
\]
eventually. Again \(r(c)=0\), and \(k/2^m=(6/5)(r_0^{h_j}/j)(1+o(1))\) lies strictly between 1 and 2 eventually. For \(B=-6\), \(512U^2\le2^{m-1}<k\). For \(B=0\), \(512U^2\ge 2^{m+6}>k\). Thus the order \(d=\tfrac12\log_2(n/\log n)+O(1)\) has examples on both sides of **this sufficient inequality**. No sharpness for Euler's true carry set is implied. The \(B=0\) model defeats a count based on (5) and sparse first-hit data alone. It does not pass for a literal factorial or continued-fraction expansion of \(e\).

## 5. Exact finite checks

**Finite certificate.** The [standalone verifier](../../scripts/phase63_w1_e_euler_carry_astra.py) uses integer and rational arithmetic. It runs under optimization, checks its own AST and rejects 13 negative fixtures including inexact literals, constructors, division, assertions and dynamic execution. It exercises an explicit failure sentinel. Inputs are deterministic and embedded. The path check exhausts the 511 rejected-edge masks on paths of 1 through 9 vertices against minimum vertex covers. For \(\log x\) it sums 28 odd terms of \(2\operatorname{atanh}((x-1)/(x+1))\) and bounds the rest by the first omitted term divided by \(1-((x-1)/(x+1))^2\). The floors after multiplying the right side of (3) by \(10^8\) are \(208136898\) for zero and \(208330873\) for \(1/100\). These are bounds on the formula.

* The geometric checks cover \(2\le u\le129,\ 5\le K\le64\) at the minimal passing lag (7,680 cases) and 16 width-four witnesses. The explicit (E1)–(E3) check uses both signed endpoints and \(96!\) at every \(2\le u\le64,\ 1\le K\le32\). Among 2,016 tests there are 1,024 negative orientations. Only \(2\to5\) at \(K=1\) retains a double exception. In 56 tests with \(K\ge5\) geometry admits a carry and the literal windows reject. Independent eighth-power comparisons verify the two endpoint statuses.
* The code checks 256 full continued-fraction triples. It probes (6)–(7) at \(k=32,64,128,192,256\) for odd \(1\le a\le11,\ 1\le|b|\le11,\ 4H_0\le k\), using the two endpoints from \(640!\). The 320 reconstructed lattice probes include 56 equal-magnitude pairs. Their denominators need not be dyadic. The residue count checks both signs, \(d=-1,\ldots,7,\ K=5,\ldots,13,\ k/U^2\in\{512,8192\}\), and every \(c=0,\ldots,2^K\). Of 588,996 trials, 29,328 pass the punctured mod-eight condition alone.
* For the complete Euler chains use \(m=136000\) and \(B_0=2^{20}\). The exact check \(m!>2^{2B_0}(2B_0+20)^{12}\) places (E2) inside both (E1) intervals for all departing endpoints. Indeed \(q_i\ge2^{(i-1)/2}\) implies \(i\le2B_0+1\) at a balancing index. Each of the next seven denominator ratios is below \(2B_0+20\). Each endpoint at \(i+4,i+5\) is separated from \(e\) by an intervening column at \(i+6\) or \(i+7\), hence by at least \(1/(q_{i+5}q_{i+7})>1/m!\). The two factorial endpoints agree through \(B_0+128\) fractional bits. Outward 48-bit intervals then resolve every tested hit and give the minimum lower clearance from the nearest integer over all departures in the table. Even one unit \(2^{-48}\) exceeds \(\gamma_{p_0}\) in these runs. Thus every departure is ordinary and the departure clipping empties every eligible window. The full runs exercise this early rejection. The small signed tests above separately exercise the carry calculation.

| Horizon | Seed | K | J | Rejected | Disjoint | Terminal restart | Clearance in units of 2⁻⁴⁸ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 16,384 | 95 | 1 | 5,400 | 5,399 | 2,700 | 16,385 | 4,037,622,586 |
| 524,288 | 174 | 5 | 82,201 | 82,200 | 41,100 | 524,291 | 3,050,351,825 |
| 1,048,576 | 193 | 6 | 143,353 | 143,352 | 71,676 | 1,048,575 | 113,570,663 |

**Finite certificate, BA-285 replay.** On the original series the complete \(2^{16}\) and \(2^{19}\) chains give \((J,R,M_N)=(8,4,2),(11,4,2)\) by intersecting the two actual sparse remainder boxes. At \(N=2^{16384}\) each of the three orbits gives \((16496,291,146)\) with 145 interior reset departures, so \(100M_N<J-1\). This larger replay uses exponents. For next spike gap \(G\) the signed remainder is strictly between \(2^{-G}\) and \(2^{1-G}\), sufficient to decide both status and feasibility of the positive carry. For the 15,481 consecutive doubling edges tested per orbit (next spike index at least 1,024), the first two models in §4, original and \(B=-6\), meet (5) for the prescribed carry on every test. The \(B=0\) model meets it on zero tests. These are Euler incompatibility checks on proposed data. For the compressed index bracket use \(a^a<D_{a+1}<(8a)^a\) for \(a\ge1\) by multiplying the recurrence ratios (for the lower bound \(4^a a!>a^a\), by integrating \(\log x\)). With \(T_0=2^{m_j}\) the checked inequalities \((m_j+3)T_0<s_j<m_j(2T_0-1)\) imply \(T_0\le k\le2T_0\). The width test uses this upper bound. No digits of \(e\) at this enormous horizon are computed.

### Verification receipt

**Finite certificate.** On Windows AMD64, Python 3.13.13, base revision `03e83e6d96c58511c3ecadd76b2fac546b3adad3`, the two uncommitted lane files were the only deliverables. Both runs exited 0 with byte-identical LF stdout and empty stderr. Elapsed times were 9,139 and 9,096 ms in parallel, with a 180 s limit per process. The verifier hash was unchanged across execution.

```sh
python -I -B scripts/phase63_w1_e_euler_carry_astra.py
python -I -B -O scripts/phase63_w1_e_euler_carry_astra.py
```

| Artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| Verifier | 17,203 | `596514d56e45edf7200aff7c0070af6eea0012636cacdd259800b9017935fff1` |
| Stdout | 999 | `fff3373158dbae54fb6b20034a63d6e7dbf013b2d72f4504ab740cd6a68b22e4` |
| Stderr | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

## 6. Wave II handoff

**Conditional.** Exchange the ordered tuples \((N,K,i,u,t,v,m_u,\epsilon,n,k,d)\) for \(0\le i\le J-2\) on the identical seed and stop of §1. A carry removed by (5) pays no edge until every remaining integer in (E3) is excluded. Let \(b_i=1\) only for a proved rejection of a double exception. Combine independently certified edge sets by union before taking the maximum matching, never by adding matching sizes. With \(F_0=F_1=0\), use
\[
 F_{i+2}=\max(F_{i+1},F_i+b_i),\qquad 100F_J\ge J-1 .
\]
The last inequality is the proposed target at every sufficiently large \(N\). The start, reset departures, unresolved edges and final departure all stay in \(J\). Compare the cutoff \(k\ge512\,2^{2\max(0,d)+r(c)}\) and the width inequality of (5) against the \(B=0\) orbit at precisely those indices and widths. On that control all consecutive doublings keep the power carry under their own signed test and eventually miss this cutoff. Any additional criterion needs information beyond those comparisons.

**Paper proof.** For a nonempty subset of positive carries left by a separate test, assume the width bound of (5) and \(k\ge512U^2\). Put \(h=\lfloor\log_2(k/(512U^2))\rfloor\). Applying (5) to every survivor is equivalent to
\[
 \min_{c\ \mathrm{remaining}}\nu_2(c)\ \ge\ \max(0,K-d-1-h).
\]
This is a precise test for combining the two sets of information. On early lag-passing edges the odd carry in the unrestricted band prevents this inequality by (11).

**Open.** The missing step is a lower bound on matched literal rejections at this cutoff or another verified criterion. Neither the sparse countermodel nor the finite Euler counts settle it. These are paper arguments and finite checks with author self-review. Cross-model review is not independent human peer review. No benchmark change follows.
