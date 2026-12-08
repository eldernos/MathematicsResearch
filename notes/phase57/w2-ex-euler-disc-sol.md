# Signed Padé hits and ordinary cofactor multiplicity for Euler's number

Phase 57, Wave II, W2-Ex-EulerDisc. Base receipt `4b81542ecccd4a93427e3f1e45fbecca6b431c0b`. Logarithms are natural unless a base is shown. Ternary digits start at position 1. All greedy chains start at a shift, so a run starting at digit \(n+1\) has start shift \(n\).

- **Target quantifiers.** For a fixed integer \(b\ge2\), seek a fixed \(0<\delta<1\) and a bound \(\theta<1\) on the limiting upper exceptional share on the Phase 57 chains. The stronger global target is \(o(\log Y)\) exceptions at shifts \(p\le Y\). In base 3 also test whether thin maximal middle runs give an extra packing term.
- **Previous best.** Phase 56 proves \(N(1-D_N(e;b))\ge ((\log N)^2-2\log N\log\log N)/(\log b\,\log2)-O_b(\log N)\). Wave I supplies the signed doubled-prefix congruence, its mod-six pivot and two-column reconstruction, and a multiplicity bound for a fixed primitive Padé direction. [Phase 56 packing](../phase56/w2-ex-disc-euler-sol.md) · [Wave I Euler proof](w1-d1-euler-starts-astra.md) · [Wave I cross-provider review](r1-d1-euler-review-grok.md)
- **First missing implication.** A proportion of ordinary departures or a proportion of thin middle-run departures has to be forced along the actual Euler chains. Constraining the reuse of one row does not bound the number of distinct large rows that meet the literal denominator and signed carry conditions.
- **New input.** The sign inside the Padé rounding cell determines the lag-one hits on the entire certified alternating window. At a pair of exceptional departures the last certified hit lies inside the restart and adds disjoint predecessor mass. A fixed primitive **ordinary** two-column row has multiplicity at most three across all eligible adjacent Euler column pairs in a chain, in every fixed base divisible by 2 or 3.
- **Surviving control.** An explicit family grafts a nonvacuous thin middle run onto a guarded spike word. It passes the exact full doubled-prefix congruence with the prescribed Euler Padé denominator product, has two consecutive exceptional departures, and reconstructs both signed cofactors on its own true continued-fraction columns. At each fixed graft, the subsequent guarded tail has share one. Section 4 gives the separate consequence of reconstruction on the literal Euler denominators.
- **Smallest worthwhile theorem.** The signed packing bonus, ordinary-row multiplicity, and denominator-only implication in ``1–2 and 4 are unconditional. The leading gain from a positive thin-run share is **Conditional**. The actual shares for \(e\), an unconditional improvement of its two leading discrepancy terms, and `OB-16` remain **Open**.

## 1. The signed shadow and its exact charge

**Paper proof.** For the rest of this section let \(b=3\), \(x_j=\{3^j e\}\), \(d_p=\|2x_p\|\), \(s=1/4\), and \(t(p)=\min\{j\ge p:d_j\ge s\}\). Write \(u=t(p)+K\), \(K\ge2\), and call \(p\) exceptional if \(d_p<(3/4)3^{-(1-\delta)p}\). Propagation through nonhits gives \(s\le3^{t(p)-p}d_p<3s\), hence exceptionality implies \(t(p)>(2-\delta)p-1\). Use \(A_j=\lfloor3^j e\rfloor\).

Suppose \(p\) is inside a maximal run of ones occupying the positions \(n+1,\ldots,2n-d\) and \(p<2n-d\). Put \(m=2A_n+1\), \(Q=2\cdot3^n\), \(Y=Q(Qe-m)\). Let \(k\) and \(P\) be the Wave I selected Padé index and signed product. It gives \(|2Y-P|<2048\cdot3^{2d}/k\), with \(k\gg n/\log n\) if \(3^d\le\sqrt n\), and \(k=O(n)\). When \(|2Y-P|<1\), its exact integer equality \(8A_{2n}=4m3^n+P-7\) gives
\[
 x_{2n}=(7+\varepsilon)/8,\qquad \varepsilon=2Y-P\ne0 .
\tag{1}
\]
The inequality \(\varepsilon\ne0\) uses irrationality. The full suffix and the hit at \(2n-1\) are exactly those in Wave I (3a). [Wave I Padé estimate and exact congruence](w1-d1-euler-starts-astra.md#1-a-transition-forced-by-the-first-actual-run)

Define \(L\) as the largest nonnegative integer with \(4096\cdot3^{2d+L}\le k\), when one exists. The orbit of \(7/8\) under multiplication by 3 alternates between \(7/8\) and \(5/8\). For \(0\le j\le L\) the signed perturbation of these phases is \(3^j\varepsilon/8\), with magnitude less than \(1/16\) and no wrap. The displacement has slope \(-2\) near \(7/8\) and \(+2\) near \(5/8\). Thus
\[
 \|2x_{2n+j}\|=\tfrac14-(-1)^j\,3^j\varepsilon/4,\qquad
 2n+j\text{ is a hit}\ \Longleftrightarrow\ (-1)^j\varepsilon<0 .
\tag{2}
\]
In particular if \(L\ge1\), the last certified hit \(r\) among these shifts is \(2n+L\) or \(2n+L-1\). This uses the signed error in the same cell as the exact \(n\)-digit congruence. The congruence by itself leaves the sign of that error unspecified.

Let \(h=t(p)\) and \(v=2n-d\). At a shift with at least two ones remaining, \(\|2x_j\|\le1/9\). At shift \(v-1\), its value is \(|2x_v-1|/3\), between \(1/9\) and \(1/3\). If this value is less than \(1/4\), multiplication by 3 puts the next displacement at least \(1/4\), since the uncentered magnitude lies in \([1/3,3/4)\). Consequently \(h\in\{v-1,v\}\). This also holds for a start with one remaining one. Combining with (2),
\[
 d+L-1\ \le r-h\ \le d+L+1 .
\tag{3}
\]
If \(r\ge u\), then \(t(u)-u\le r-u\le d+L+1\), which is \(O(\log n)\) throughout the certified window. For fixed \(\delta<1\), all sufficiently late such starts can therefore have an exceptional successor only if \(r<u\).

For any arc of length \(\ell<s3^{-K}\) containing a lag-one pair, the hits at \(h\) and \(r\) each certify their \(K\) predecessor indices, including the hit. When the successor is exceptional and \(p\) is large with \(K=o(p)\), \(r<u=h+K\) and its \(K\)-block extends that at \(h\) by exactly \(r-h\) rows. The added indices are \(h+1,\ldots,r\). They lie after the old block, before the next restart, and before the next block at \(t(u)\), because \(t(u)-u>(1-\delta)u-1>K\). The same argument at every selected edge gives mutually disjoint added sets. With no lag-one pair the standard outside count is at least \((N-1)/2\). If only the mod-six hit at \(2n-1\) is used, it supplies at most \(d+1\) new rows on such an edge. Formula (2) is what supplies a longer shadow. [Phase 56 arc packing and boundary conventions](../phase56/w2-ex-disc-euler-sol.md#1-actual-first-hits-and-finite-packing)

### A discrepancy dichotomy

**Paper proof and Conditional consequence.** On the Wave I chains set \(X=\log N\), \(p_0=\lceil X^2\rceil\), \(K=\lfloor\log_3(sN/X^3)\rfloor-1\), and \(p_{i+1}=t(p_i)+K\). Write \(J\) for the index of the first \(p_J\ge N-1\). Fix \(0<\beta<1/2\). Let \(M\) count indices \(i\le J-2\) with both \(p_i,p_{i+1}\) exceptional, where \(p_i\) lies just before a one in its actual maximal middle run with \(0\le d\le\beta\log_3 n\). Omitting the terminal edge ensures each extra hit has \(r+1<N\). For these starts, \(L\to\infty\) uniformly and (3) gives the bonus
\[
 r-h\ \ge\ (1-\beta)\log_3 n-O(\log\log n).
\tag{4}
\]
Here the lower bound on \(k\) gives \(L\ge\log_3 n-2d-\log_3\log n-O(1)\). The hypothesis \(H=n-d\le n\) gives \(p_i\le2n\). For the selected departures in increasing order, each has a successor at least \((2-\delta)p_i\), so their logarithms increase by at least \(\log(2-\delta)\) between successive selections. Since \(n\ge p_i/2\), summation in (4) gives at least
\[
 \frac{(1-\beta)\log(2-\delta)}{2\log3}\,M(M-1)-O(M\log X)
\tag{5}
\]
extra rows. In particular \(M=O(X)\), by the same growth.

The uniform waiting envelope \(t(p)\le2p+O(\log(2p))\) gives \(J\ge X/\log2-O(\log X)\). For arcs shorter than \(X^3/N\), apply the union count with the \(J-1\) usable greedy blocks and the bonuses. Longer arcs cost at least \(X^3\). Equations (4)–(5) thus apply to the discrepancy infimum, with the outside count capped by the no-pair bound and the arc-cost bound as needed. For example, if \(\liminf_{N\to\infty} M/J\ge\rho>0\), then
\[
 \liminf_{N\to\infty}\frac{N(1-D_N(e;3))}{X^2}
 \ \ge\ \frac{1}{\log3\,\log2}
  +\frac{(1-\beta)\log(2-\delta)}{2\log3\,(\log2)^2}\,\rho^2 .
\tag{6}
\]
Alternatively a subunit upper exceptional share gives the Wave I bound \(1/(\log3\,[(1-\theta)\log(2-\delta)+\theta\log2])\). Both arguments apply along subsequences, using the corresponding share bounds there. In particular any sequence of \(N\)'s on which the normalized discrepancy gap tends to the baseline coefficient must have exceptional share tending to one and \(M/J\to0\) for every fixed \(\delta,\beta\) in these ranges. Equation (6) contributes a new finite packing term and a sufficient condition for a leading gain. No lower bound on \(M/J\) for Euler's orbit is established here.

## 2. Multiplicity across all ordinary Euler column pairs

**Paper proof using the Euler continued fraction and the inherited ratio isometries.** Let \(h_i/q_i\) be Euler's ordinary convergents, numbered from \(h_0/q_0=2\). The Padé denominators satisfy \(D_0=D_1=1\), \(D_{l+1}=(4l+2)D_l+D_{l-1}\), and are 2- and 3-adic units. Euler's recurrence gives \(q_{3l-2}=D_l\), \(q_{3l-3}=(D_l+D_{l-1})/2\), and \(q_{3l-4}=(D_l-D_{l-1})/2\) for \(l\ge2\). For example \((q_2,q_3,q_4)=(3,4,7)\). These identities follow by multiplying out the three successive ordinary convergent steps with partial quotients \(2(l-1),1,1\). The three adjacent pair types use \(l=\lfloor(k+5)/3\rfloor\) for a pair \(q_k,q_{k+1}\) with \(k\ge1\). [Euler, 1744, E71](https://scholarlycommons.pacific.edu/euler-works/71/) · [Davis, 1978, Lemma 6](https://www.cambridge.org/core/journals/journal-of-the-australian-mathematical-society/article/rational-approximations-to-e/0A59D34AF70DE5ED9A5F3FB1E3703976)

At any arrival \(u\), put \(Q_u=(b-1)b^u\), let \(m_u\) be nearest to \(Q_u e\), and form the signed residuals \(Z_i=Q_u h_i-m_uq_i\). At any chosen pair \(k,k+1\), unimodularity gives \(g=\gcd(Z_k,Z_{k+1})=\gcd(Q_u,m_u)\). Define its primitive row \((r,s)=(Z_k/g,Z_{k+1}/g)\) modulo a common sign. Inverting the pair then yields, up to sign,
\[
 2Q_u/g=A D_l+B D_{l-1}, \qquad
 (A,B)=
 \begin{cases}
 (r,-r-2s) & k\equiv1\pmod3,\\
 (r-s,r+s) & k\equiv2\pmod3,\\
 (2r-s,-s) & k\equiv0\pmod3 .
 \end{cases}
\tag{7}
\]
Each transformation has determinant of magnitude 2, so \(\gcd(A,B)\in\{1,2\}\).

Here is the finite form of the multiplicity statement. Fix a prime \(\ell\in\{2,3\}\) and a cutoff \(T_0\ge2\) on the Padé index. Restrict to distinct reduced fractions \(m_u/Q_u\) with \(v_\ell(Q_u/g)>\log_\ell T_0+5\). Allow *all* ordinary adjacent pairs with \(k\ge1\) and \(l\le T_0\) at each fraction. A fixed primitive row occurs for at most three pairs of a fraction and an ordinary column index. To prove this, fix the pair type in (7), remove a possible factor 2, and write its primitive coefficients as \(a,c\). Both are \(\ell\)-adic units in a high-valuation occurrence, since both \(D_i\) are units. The ratio \(D_l/D_{l-1}\) must agree with \(-c/a\) to precision \(v_\ell(Q_u/g)\). For two occurrences with the same pair type and compatible Padé index class, their ratio difference would therefore have valuation greater than \(\log_\ell T_0+5\).

For \(\ell=3\) the same-class ratio-difference valuation is \(v_3(l-l')\) within each class modulo 3. The ratio is \(-1\bmod3\) in class 0, \(+1\bmod3\) in each of the other two. Substituting the four possible projective rows \((1,0),(0,1),(1,1),(1,-1)\bmod3\) in (7) yields respectively \(3,3,2,1\) allowed combinations of the pair type and Padé index class. For \(\ell=2\) the valuations are \(2+v_2(l-l')\) on even indices and \(4+v_2(l-l')\) within either odd class modulo 4. The even class requires \(c\equiv a\bmod8\), the two odd classes require \(c\equiv-a\bmod64\). If \(r\) is odd and \(s\) even, the only possibilities are an odd class in the first type when \(32\mid s\) and the even class in the second type when \(4\mid s\). If \(r\) is even and \(s\) odd, the only possibilities are the even class in the third type when \(4\mid r\) and an odd class in the second type when \(32\mid r\). If both are odd, the middle row normalizes to opposite parities. The first type then permits only the even class when \(4\mid r+s\), and the third type permits the odd classes when \(32\mid r-s\). These last two tests are mutually exclusive. The bounds on \(|l-l'|\) and the matching valuations now force \(l=l'\) in each allowed combination. At that index and pair type, the primitive row determines the reduced fraction by the invertible ordinary columns. This proves the bound with a maximum of three. [Ternary isometry](../phase54/w2-ex-e-recip-sol.md#1-what-the-ratio-determines) · [Dyadic isometries](../phase53/w1-e-limit-transitions-astra.md#1-exact-2-adic-distances-on-three-index-classes)

**Application to actual greedy arrivals.** For an edge \(p\to u=t(p)+K\), let \(B_0=b^{u-p}\), \(C=m_u-B_0m_p\), \(a=b-1\), \(s_b=1/(b+1)\). First-hit propagation gives \(0<|C|<b^K\) once \(K\ge2\), because \(s_b b^K-\frac12\le |C|<bs_b b^K+\frac12<b^K\). For any \(\ell\in\{2,3\}\) dividing \(b\), if \((u-p)v_\ell(b)>K\log_\ell b\), then \(v_\ell(m_u)=v_\ell(C)<K\log_\ell b\). This condition holds uniformly at sufficiently late arrivals following exceptional departures, since \(u-p>(1-\delta)p+K-1\) and \(p\ge p_0\gg K\). It holds at all arrivals for bases that are powers of \(\ell\) directly from \(|C|<b^K\). For a general composite base this is the reason to specify the incoming departure. Thus \(v_\ell(Q_u/g)\ge u v_\ell(b)-K\log_\ell b\). Through the final jump, \(u=O_b(N)\) by the Euler envelope. With any fixed polynomial cutoff \(T_0=N^A\), \(A>0\), the valuation hypothesis holds for all sufficiently large \(N\). The Wave I scale columns have indices \(O_b(N)\) and are included for a sufficiently large fixed \(A\).

Distinct arrivals on a single greedy chain have distinct reduced nearest fractions. If the same rational is nearest at two starts \(p<v\), at the intervening first hit \(t(p)\) one would have
\[
 \|a b^{t(p)}e\|\le b^{t(p)-v}|a b^v e-m_v|\le \tfrac12 b^{-K}< s_b .
\]
Here the scaled numerator from the earlier nearest rational is an integer at the hit, and \(v\ge t(p)+K\). This contradicts the hit. Applying the finite form of (7) therefore gives at most three occurrences of a fixed normalized ordinary row among the eligible arrivals, counting even choices of different admissible column pairs at the same arrival. This is a bound on genuine rows, including the centered rows when they reconstruct, across all three ordinary pair types. At the Wave I balance scales \(3^{(1-\delta/2)u}\) the permitted heights are exponential in \(u\), so this bound alone gives no subunit share. For bases coprime to 6 this proof provides the waiting and packing criteria only.

## 3. A guarded control with a genuine middle-run antecedent

**Paper proof.** For a large integer \(h\), take \(n=3^h+O(h)\), \(d=\lfloor h/4\rfloor\), and let \(k\) be the Wave I index selector for \(Q=2\cdot3^n\), \(U=4\cdot3^d\). Explicitly use \(D_j\le Q<D_{j+1}\), taking \(k=j\) for \(Q\le4U D_j\) and \(k=j+1\) otherwise. Each residue of \(k\bmod6\) can be chosen in a range of \(O(h)\) consecutive \(n\)'s starting at \(3^h\). In that range \(j\asymp n/\log n\) follows from factorial upper and lower growth of \(D_j\). The switching thresholds \(4U D_j\) lie between \(D_j,D_{j+1}\), since \(D_{j+1}/D_j\ge4j+2\gg U\). Their successive ratios are \(\asymp j\), so consecutive thresholds are separated by between \(\log_3 j-O(1)\) and \(\log_3 j+O(1)\) increments of \(n\). This gives room for every class.

Set \(\sigma=(-1)^{k-1}\), \(F=-\sigma D_{k-1}D_k\). Choose \(v=0\) in classes \(2,3,4\bmod6\) and \(v=2\) otherwise. Select the root \(m\equiv1\bmod3\) of
\[
 m^2\equiv F^{-1}(-4\cdot3^d+8v+7)\pmod{3^n}.
\]
The right side is 1 modulo 3 by the six-class column residues. At each lift the derivative \(2m\) is a unit, so the root lifts uniquely. Choose its odd representative in \([1,2\cdot3^n)\), then put \(A=(m-1)/2\). The first \(n\) digits of the control are the width-\(n\) expansion of \(A\). Prescribe \(n-d\) ones next, and then the width-\(d\) word with value \(v\). For \(d\ge2\) that word starts with 0, and \(A\bmod3\ne1\) since \(3\nmid m\). Thus the one-run is maximal. Put \(P=-4\cdot3^d+8v+7\), which is \(3\bmod8\). At position \(2n\) the prefix is exactly \(A_{2n}=3^n A+(3^n-3^d)/2+v\). It satisfies both \(8A_{2n}=4m3^n+P-7\) and \(8A_{2n}+7\equiv Fm^2\bmod3^n\). In particular all \(n\) digits after \(n\) pass the Wave I modular test, with the required trit at \(2n\).

After position \(2n\), append the first \(L_*=h-2d+O(1)\) digits of \(7/8\), rounding up to the first odd length at least \(h-2d+4\). Put a spike of digit 1 or 2 at \(\nu_0=2n+L_*+1\), then ones at
\[
 \nu_j=(\nu_0-88)2^j+8j+88\qquad(j\ge1),
\]
with zeros elsewhere. This realizes \(2Y-P=8x_{2n}-7\), has magnitude less than \(8\cdot3^{-L_*}\), and satisfies the Wave I precision bound \(2048\cdot3^{2d}/k\) since \(k=O(n/\log n)\) and \(n\asymp3^h\). Its sign is negative with digit 1, positive with digit 2, because the phase of \(7/8\) after an odd cut is \(5/8\) and the control's phase is close to \(1/3\) or \(2/3\). The pivot imposes the same hit or nonhit at \(2n-1\), and the sign induces the same alternating hit law on the certified window. The integer \(P\) here is the cell integer supplied by the displayed construction. The congruence uses literal Euler Padé *denominators*, while fabrication of a literal signed Euler determinant product is a stronger condition.

Take \(N=3^{5h}\) and the exact Phase 57 parameters. Then \(p_0=O(h^2)\) and \(K=5h-O(\log h)>d+L_*+2\). Shift \(n-1\) is a hit, since the outside digit followed by a long run of ones puts its phase near \(1/6\) or \(5/6\). A greedy chain started before \(n\) must enter \([n,n+K-1]\): the hit at \(n-1\) is reached or passed during a restart. Its departure \(p\) in the long middle run has \(t(p)=2n-d+O(1)\), and \(u=t(p)+K>\nu_0\). The next hit is \(\nu_1-1\). For a shift between \(\nu_0\) and \(\nu_1-2\), the sum of the future spikes gives displacement at most \(2\cdot3^{-2}(1+o(1))<1/4\); at \(\nu_1-1\) it tends to \(1/3\). Both waiting ratios \(t(p)/p\) and \(t(u)/u\) tend to 2 as \(h\to\infty\). Thus these are consecutive exceptional departures for each fixed \(\delta>0\) at sufficiently large \(h\). Once the graft is fixed, the late shifted chains enter its sparse tail, and their post-initialization share tends to one. For each fixed control the Phase 56 sparse proof gives the two critical discrepancy terms, with \(O(\log N)\) allowed to depend on the fixed graft. This follows because the finitely many prefix digits add at most \(O(\log N)\) spoiled rows in the sparse upper bound and the waiting envelope remains \(2p+O(1)\) after absorbing the fixed prefix into its constant. [BA-259 sparse packing proof](../phase56/w2-ex-disc-euler-sol.md#3-the-sparse-controls)

**Exact centered columns across the graft.** The following bounds avoid assuming a uniform irrationality-exponent estimate across different grafts. Write \(x\) for the control, \(c/H_0\) for its truncation at the first spike with \(H_0=3^{\nu_0}\). It is reduced and \(0<x-c/H_0=O(3^{80}/H_0^2)\). The nearest arrival fraction is \(m_u/Q_u=c/H_0\), since the next spike is near \(2u\) and the error is much smaller than \(1/(2Q_u)\). Select the control's *actual* ordinary columns at \(q_k\le T=3^{(1-\delta/2)u}<q_{k+1}\). For fixed \(0<\delta<1\), \(T/H_0\to0\) exponentially. As \(q_k<H_0\), the truncation differs from \(h_k/q_k\) by at least \(1/(H_0 q_k)\). Subtracting the tail bound yields \(|x-h_k/q_k|\ge 1/(2H_0q_k)\) for large \(h\). The ordinary convergent upper error bound gives \(q_{k+1}<2H_0\). Both column residuals thus satisfy
\[
 |Q_u h_i-m_uq_i|
 \le Q_u/T+2H_0\,|Q_u x-m_u|
 \le 3^{(\delta/2+o(1))u}\qquad(i=k,k+1).
\]
The carry modulus is \(3^{u-p}=3^{(1/2+o(1))u}\), so both residuals are the unique centered lifts and the inverse recovers \(Q_u,m_u\) exactly. On the guarded tail the same proof works for successive arrivals, with the error factor \(3^{8j+80}\) in place of \(3^{80}\). It is subexponential in \(\nu_j\). The unmodified `BA-259` has the same proof, with error factor \(3^{8j+16}\). For fixed grafts the irrationality exponent 2 also follows from Zhang's Theorem 1, applied with integer base \(3^{\nu_0-88}\) and weights of logarithmic height \(O(j)\), apart from a rational translation. This external input is optional for the centered reconstruction just proved. [Zhang, preprint, Theorem 1](https://rz.edu.pl/html/binary-lacunary-irrationality-exponent/)

## 4. What literal denominator matching would force

**Paper proof.** Fix \(0<\delta<1\). Take proposed ternary edges with \(p\to\infty\), \(u/p\to2\), \(K=o(p)\), and \(t=u-K\). Use the actual Euler column selection \(q_k\le3^{(1-\delta/2)u}<q_{k+1}\). By Euler's partial quotients, \(q_k,q_{k+1}=3^{(1-\delta/2+o(1))u}\). Given a carry \(C\) with
\[
 1/4+\eta\le |C|/3^K\le 3/4-\eta
\]
for a fixed \(\eta>0\), form \(z_i=[-Cq_i]_{B_0}\) for \(B_0=3^{u-p}\). Assume only the signed **denominator** equation \(\sigma(q_{k+1}z_k-q_kz_{k+1})=2\cdot3^u\), where \(\sigma=h_kq_{k+1}-h_{k+1}q_k=\pm1\). The inverse constructs an integer \(m\) even when the proposed control numerator is unspecified. It satisfies \(m\equiv C\bmod B_0\), since \(z_i\equiv-Cq_i\bmod B_0\), \(B_0\mid Q_u\), and \(\gcd(q_k,q_{k+1})=1\). From \(|z_k|\le B_0/2\) and the convergent error estimate,
\[
 |Q_u e-m|\le (B_0/2+Q_u/q_{k+1})/q_k
 \le 3^{-((1-\delta)/2+o(1))u}.
\tag{8}
\]
In particular \(m\) is the actual nearest Euler numerator for all sufficiently late matches. At \(p\) the nearest numerator is \((m-C)/B_0\), with signed error \((C+Q_u e-m)/B_0\). Its magnitude at the proposed hit, before centering, is \(|C+Q_u e-m|/3^K\), strictly between \(1/4\) and \(3/4\). Centering preserves the hit, and at all earlier shifts back to \(p\) the error is strictly below \(1/4\). Thus \(t_e(p)=t\) and \(p\) is exceptional in the strict test for every fixed positive departure parameter. The arrival is exceptional for every fixed parameter \(\delta'>(1+\delta)/2\) with \(\delta'<1\), by (8). A literal denominator-only match to the `BA-259` carry \(C=2\cdot3^{K-1}\) would have exactly these consequences. This projected test demands an actual Euler event at the proposed departure, although it gives a weaker precision at the arrival than Wave I requires at both endpoints with the same \(\delta\).

If, in addition, the reconstructed numerator equals the control's actual nearest numerator at unbounded arrivals of one fixed \(x\), then \(m/Q_u\to x\) and (8) gives \(m/Q_u\to e\). Therefore \(x=e\). In particular the guarded control and each fixed graft cannot survive *full literal Euler* matching at unbounded shifts. This distinguishes literal matching from the centered reconstruction with true control columns established in `3. The projected denominator-only equality on literal columns is an arithmetic condition still to be counted.

## 5. Evidence and exact replay

**External input.** Euler's simple continued fraction was written in 1737 and published in 1744. Davis's 1978 Theorem 1 gives, for every fixed \(\varepsilon>0\), the all-integer lower bound \((\frac12-\varepsilon)\log\log q/(q^2\log q)\) for the rational approximation error at every sufficiently large denominator \(q\). Substituting \(q=(b-1)b^p\) and using the first-hit inequality gives \(t(p)\le2p+O_b(\log(2p))\). The infinitely many upper approximants in Davis are unrestricted in denominator. They do not imply existence of extreme smooth-denominator shifts. The mod-six and valuation inputs are inherited from the linked project proofs. [Euler E71 archive and publication date](https://scholarlycommons.pacific.edu/euler-works/71/) · [Davis, Theorem 1, pp. 497–502](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/0A59D34AF70DE5ED9A5F3FB1E3703976/S1446788700021480a.pdf/rational-approximations-to-e.pdf#page=2)

**Finite certificate.** The replay checks 549 ordinary pair coefficient identities, 1,387 ratio comparisons at Padé indices through 64, the four projective ternary rows and all 12,288 primitive dyadic residue pairs modulo 128. The dyadic compatibility histogram for 0, 1, 2 and 3 allowed combinations is \((5888,5632,256,512)\). For all six mod-six classes, the control rows check the full congruence, signed rounding and hits, actual greedy arrival and strict \(\delta=1/2\) flags inside certified ternary cylinders, and denominator and numerator reconstruction from the common continued-fraction prefix of both rational endpoints. The cuts are \(6561,6568,6576,6583,6591,6598\). At \(N=3^{40}\) the exact parameters are \(p_0=1932,K=27\). The extra predecessor row counts in that order are \(6,7,7,8,7,7\), from shadow hits verified directly on the control cylinders. The literal Euler denominator-only projection has zero matches on these six carries. This is a finite comparison at constructed starts and gives no density statement for Euler. [Exact replay](../../scripts/phase57_w2_ex_euler_disc_sol.py)

~~~sh
python3 -I -B scripts/phase57_w2_ex_euler_disc_sol.py
python3 -I -B -O scripts/phase57_w2_ex_euler_disc_sol.py
~~~

**Replay receipt.** Windows CPython 3.13.13 and Hail Linux x86-64 CPython 3.14.4. Hail executed the same input bytes from an anonymous memory file. The wrapper compared all four raw result tuples byte for byte. Every run exited 0 with empty stderr.

- Script, 12,841 bytes. SHA-256 `6871b9cbd1011c1aa8ed62b21eb161c27912918b4ed7fb655d659cc8ee9a9c30`.
- Standard output, 910 LF-only ASCII bytes. SHA-256 `e41e6af1cb6bc063c8ee7f196d4141496c725b49c39c65d8a7da22ff44fd9835`.
- Standard error, zero bytes. SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

**Open.** The Wave I near-doubling guards are outside the small-deficit precision range, and the new middle graft shows that the congruence and intrinsic centered-column reconstruction can coincide with adjacent exceptions even inside that range. The decisive missing input is an upper bound on the count of literal exceptional rows meeting the prescribed denominator and incoming carry across many logarithmic scales, or a positive supply of extra packing hits in the actual orbit. Neither `OB-16` nor the Phase 56 coefficients are promoted. This note received author self-review. Cross-model review is not independent human peer review.
