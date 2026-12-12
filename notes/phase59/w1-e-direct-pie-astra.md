# How often can a greedy jump for Euler's number land near a power of two?

Phase 59, Wave I, Track E. Mathematical baseline <code>530d2a864db055eeb0e6638b9ebf73c4c45c5ab2</code>, checkout receipt <code>2a5b64e0506d4ee2f386bba8f797b2d068c5f722</code>.

**Paper proof.** On the literal greedy chain for \(e\), consider an arrival with both endpoints exceptional. Select the two ordinary Euler convergents at its balancing scale and let \(\lambda\) be an index of either column as defined below. For any fixed \(0\le\kappa<(\log 2)/2\), the arrivals satisfying

\[
 |\lambda-2^j|\le \kappa\,2^j/\log(2^j)\qquad (j\ge1)
\]

have upper share at most **one third**, counting each jump once. On any sequence attaining the previous leading discrepancy coefficient their share tends to **zero**. The latter also holds for every fixed finite set of dyadic multiples \(d2^j\), even if both exception flags are dropped. The window allows unbounded odd cofactors. In base three, windows of the same width around \(3^j\) have upper share at most **one quarter** for \(0<\delta<2-\sqrt3\). For either \(\ell=3,5\) and all bounded multipliers \(d\le H\) taken together, the upper share is at most one third at \(\delta=1/(5H)\).

The source of the dyadic bound is the term \(2\lambda\log 2\) in \(\log D_{2\lambda}-2\log D_\lambda\) for Euler's denominators. Phase 58's first-order estimate discards a term of this size. It gave shares \(1/2,1/3\) for exact powers of 3 and 5, respectively, and a finite-cofactor bound \(L/(L+1)\) with \(L=1+\lfloor\log_2 H\rfloor\). Its irrational-rotation proof of zero share did not apply at 2. [Phase 58, §2](../phase58/w1-d-euler-pi-astra.md#2-counting-distinct-rows-with-a-large-local-factor)

**Paper proof for π.** A positive upper density of nonzero last hexadecimal digits of the **rounded rational BBP heads** is equivalent to \(D^-(\pi;2)<1\). Each digit has an exact test modulo 16 using the centered numerator on the full odd coefficient lcm. The finite measurement gives 239 nonzero residues on the first 256 tested heads. The literal count through \(N\) is at least \(\log N/\log(7.104)-O(1)\). A fixed BA-269 splice preserving every coefficient lcm and every designated single-slot residue has only \(\log_2\log_2 N+O(1)\) such rows. [Wave II handoff](#wave-ii-handoff)

## 1. The Euler chain and its signed arithmetic test

Write \(\|x\|\) for distance to the nearest integer. Fix an integer \(b\ge2\), \(s=1/(b+1)\), \(a=b-1\), \(0<\delta<2-\sqrt2\), and \(\alpha=1-\delta/2\). All unqualified logarithms are natural. Let \(d_p=\|ab^p e\|\), \(t(p)=\min\{j\ge p:d_j\ge s\}\). A departure \(p\) is exceptional when \(d_p<bs\,b^{-(1-\delta)p}\). At horizon \(N\), set

\[
 X=\log N,\quad K=\lfloor\log_b(sN/X^3)\rfloor-1,\quad
 p_0=\lceil X^2\rceil,\quad p_{i+1}=t(p_i)+K.
\]

Take \(N\) large and stop at the first \(p_J\ge N-1\). A marked interior arrival \(p_i\), \(1\le i<J\), requires both \(p_{i-1}\) and \(p_i\) exceptional. Several qualifying columns or labels at \(p_i\) count once, with denominator \(J\). Extreme interval discrepancy \(D_N(x;b)\) uses the shifts \(0,\ldots,N-1\), and \(D^-=\liminf_N D_N\).

**External input.** Use Euler's ordinary continued fraction \([2;1,2,1,1,4,1,1,6,\ldots]\), with \(q_0=1\). Davis's all-denominator lower estimate for \(|e-m/q|\) gives \(t(p)\le 2p+O_b(\log(2p))\) on substituting \(q=ab^p\). Until a first hit, the magnitude of the signed error propagated from the start grows by \(b\) before centering. At the first hit its uncentered magnitude lies in \([s,bs)\), also when \(t(p)=p\). In particular an exceptional step has \(p_{i+1}>(2-\delta)p_i+K-1\). [Euler, E71](https://scholarlycommons.pacific.edu/euler-works/71/) · [Davis, *Rational approximations to e*, Theorem 1 and Lemma 6](https://doi.org/10.1017/S1446788700021480) · [First-hit propagation](../phase57/w1-d1-euler-starts-astra.md#2-what-a-bound-on-the-share-would-buy)

**Paper proof, domain of the count.** At \(p\to u\), set \(Q=ab^u,\ B=b^{u-p}\). Use the largest \(k\) with \(q=q_k\le b^{\alpha u}\), and write the adjacent columns as \(h/q,j/v\), with \(\sigma=hv-jq\). On large chains \(B<q\). Form the actual signed test

\[
 z=[Qh]_q=[\sigma Qv^{-1}]_q,\qquad
 w=(vz-\sigma Q)/q,\qquad m=(Qh-z)/q ,
\]

where brackets denote the representative in \([-q/2,q/2)\). Both \(z,w\) must lie in \([-B/2,B/2)\). Indeed every carry satisfying the centered signed denominator equation must give this \(z\) by reduction modulo \(q\), and then \(w=Qj-mv\). Conversely a pair in the box has the unique candidate carry class \(m\bmod B\). On the actual adjacent-exception chain the two residuals of the nearest \(m\) lie in that box. The balance estimate is \(b^{(\delta/2+o(1))u}\) for either residual, whereas \((u-p)/u\ge(1-\delta)/(2-\delta)-o(1)>\delta/2\). Thus the marked families below bound genuine matches of this signed test, with the first hit and both real flags imposed. The spacing argument needs just the scale and the jump inequalities once these hypotheses hold. [Centered reconstruction](../phase58/w1-d-euler-pi-astra.md#1-a-signed-test-with-the-carry-eliminated)

## 2. The scale of the selected Euler columns

**Paper proof.** Set \(D_0=D_1=1,\ D_{m+1}=(4m+2)D_m+D_{m-1}\). Grouping Euler's three ordinary steps gives

\[
 (q_{3m-1},q_{3m},q_{3m+1})
 =((D_{m+1}-D_m)/2,(D_{m+1}+D_m)/2,D_{m+1})\quad(m\ge1).
\]

For a column in this triple allow the three labels \(\lambda=m,m+1,m+2\). This superset includes the Phase 58 valuation labels. For \(\ell=3,5\), column \(3m-1\) uses the divisible one of \(m,m+2\) when present, column \(3m\) uses \(m+1\) when divisible, and the last column is a unit. At 2, an even \(m\) gives \(v_2(q_{3m-1})=2+v_2(m(m+2))\), and an odd \(m\) gives \(v_2(q_{3m})=1+v_2(m+1)\). Intersecting any theorem below with one of these actual valuation marks preserves its bound. For example \(\lambda=\ell^k(\ell^k+1)\) lies in every fixed positive-width tube about \(\ell^{2k}\) eventually, with both its \(\ell\)-part and its prime-to-\(\ell\) part unbounded. The column \(q_{3\lambda-1}\) realizes the indicated factor. [Valuations and literal primitive coordinates](../phase58/w1-d-euler-pi-astra.md#2-counting-distinct-rows-with-a-large-local-factor)

Put \(A=\alpha\log b,\ f(x)=x\log x+(\log4-1)x\). Uniformly over labels of either selected column,

\[
 A u=f(\lambda)+O(\log(2\lambda)). \tag{1}
\]

In fact \(4m+2<D_{m+1}/D_m\le4m+3\) for \(m\ge1\). Summing \(\log(4m)+O(1/m)\) and comparing the sum of \(\log m\) with its integral gives \(\log D_m=f(m)+O(\log(2m))\). Bounded changes of index and bracketing between the selected columns cost \(O(\log(2m))\). Consequently every label on the chain is \(\gg_b X^2/\log X\), with constants allowed to depend on \(\delta\). Also \(p_J=O_b(N)\). The upper waiting envelope implies, uniformly for every allowed index gap \(r\ge1\),

\[
 p_{i+r}\le2^r(p_i+C_b X). \tag{2}
\]

Indeed each step is at most twice the preceding shift plus \(O_b(X)\). Dividing the iterated error by \(2^r\) sums a bounded geometric series.

**Exclusion at the doubling scale.** Suppose the two selected labels at \(p_i,p_{i+r}\) are within \(\kappa T/\log T,\kappa T'/\log T'\) of respective centers \(T,T'>1\) tending to infinity, where \(2\kappa<\log2\). Then for all large horizons

\[
 T'<2^rT. \tag{3}
\]

Equation (1) gives \(|A p_i-f(T)|\le(\kappa+o(1))T\) and the corresponding estimate at \(T'\), uniformly. If \(T'\ge2^rT\), monotonicity of \(f(x)-(\kappa+o(1))x\), using a uniform error bound, gives from (2)

\[
 r\log2\le 2\kappa+o(1)+O_b(X/T).
\]

The last term tends uniformly to zero. This proves (3) for unbounded as well as fixed \(r\). The restriction to centers tending to infinity avoids any convention for the radius at \(T=1\).

The width threshold is sharp for this one-step comparison of scales. To see the endpoint, maximize the first label at \(T+\kappa T/\log T\) and minimize the second at \(2T-2\kappa T/\log(2T)\), rounding inwards to integers. The second value of \(f\) minus twice the first is

\[
 2T(\log2-2\kappa)
 -2T\kappa\log4\left(\frac{1}{\log T}+\frac{1}{\log(2T)}\right)
 +O_\kappa(T/\log^2 T).
\]

This follows by Taylor's formula with \(f'(x)=\log x+\log4,\ f''(x)=1/x\). At \(\kappa=(\log2)/2\) it is already negative. The \(O(\log T)\) column and rounding errors are smaller. These endpoint indices test the scale obstruction alone. Whether an actual exceptional Euler pair realizes them is open.

## 3. Counts in jump-index weight

**Paper proof, one-third and one-quarter bounds.** Let two marked indices be \(i,i+r\). For fixed \(r\), \(T'/T=(p_{i+r}/p_i)(1+o(1))\) whenever both centers are as in (3). This follows from (1), since the shifts have bounded ratio and the logs of their labels then have ratio \(1+o(1)\). If \(r=1\), the step out of \(p_i\) is exceptional. If \(r=2\), both steps out of \(p_i,p_{i+1}\) are exceptional, the second by the incoming flag at the later mark. Thus

\[
 (2-\delta)^r-o(1)\le T'/T<2^r,\qquad r=1,2. \tag{4}
\]

For powers of 2 the interval contains no possible ratio for either \(r\), since \(2-\delta>1\) and \((2-\delta)^2>2\). Marks are separated by at least three jumps.

For centers \(d\ell^j\), \(1\le d\le H,\ j\ge1,\ \ell=3\) or 5 fixed, every candidate ratio in \([1,5]\) has reduced denominator at most \(H\). For a negative exponent in \(d'\ell^a/d\), its unreduced denominator \(d\ell^{-a}\) is at most \(d'\) by the lower endpoint 1. Hence a ratio strictly below \(2^r\) is at most \(2^r-1/H\). Taking \(\delta=1/(5H)\) makes (4) impossible for both \(r\). These are bounds on the union of the tubes for the chosen prime and all \(d\le H\). For the single family \(3^j\) with \(\delta<2-\sqrt3\), a gap of two **or three** contains two distinct exceptional steps, and the intervening shifts are nondecreasing. The ratio is therefore at least \((2-\delta)^2-o(1)>3\) and is strictly below \(2^3=8\). No power of 3 lies there. A one-step gap is excluded by (4). This gives the one-quarter bound.

**Paper proof, quantitative count near the leading coefficient.** Take any finite nonempty set of positive multipliers \(d\) and centers \(T=d2^j\), with the same width hypothesis. Here let \(M\) count *all* interior chain indices in these tubes, assigning one center at each selected index. In units of natural logarithms let \(\gamma>0\) be the least positive residue of \(\log d-\log d'\) modulo \(\log2\), representing the zero class by \(\log2\) and taking all ordered pairs. Then

\[
 X\le J\log2-(M-1)\gamma+O_{b,\delta,\kappa,d}(\log X). \tag{5}
\]

Between consecutive marked indices at gap \(r\), (3) implies \(r\log2-\log(T'/T)\ge\gamma\). Sum over all such gaps. Conversion of the endpoint center ratio to the endpoint shift ratio costs only \(O(\log X)\) in the logarithm, **once for the entire sum**, since \(p/T\asymp\log T\). Bound the leading and trailing unmarked portions by (2), and use \(\log(p_J/p_0)=X-O(\log X)\). With zero or one mark, (2) alone gives (5). For a single dyadic direction \(\gamma=\log2\).

**Conditional.** If \(M/J\) has lower limit at least \(\rho\) on some sequence of horizons, with \(\rho\gamma<\log2\), the lower leading coefficient of \(N(1-D_N(e;b))/X^2\) on that sequence is at least

\[
 \frac{1}{\log b\,(\log2-\rho\gamma)}.
\]

The prior short-arc packing lower bound is \(K(J-1)\) when the arc contains an adjacent pair. The other cases cost at least \(\min(X^3,(N-1)/2)\). Combine these with (5) and \(K/X\to1/\log b\). In particular \(M/J\to0\) on every sequence attaining \(1/(\log b\,\log2)\). The dyadic conclusion covers a finite union of directions with growing absolute widths. It uses the second-order exclusion that breaks the resonance with shift doubling. [Greedy packing and the baseline](../phase57/w2-ex-euler-disc-sol.md#1-the-signed-shadow-and-its-exact-charge)

## 4. Testing the literal columns against both Euler controls

**Paper proof.** A lower certificate \(\eta\le\|Qe\|\) excludes an entire range of column choices at once. For every \(h/q\) with \(|e-h/q|<1/q^2\) and every integer \(m\),

\[
 |Qh-mq|\ \ge q\|Qe\|-Q/q .
\]

Thus \(2\eta q_*^2>Bq_*+2Q\) excludes the first centered coordinate for **every** such denominator \(q\ge q_*\), all orientations and all incoming carries. The function \(\eta q-Q/q\) is increasing. This also permits testing several arrivals around a control restart without choosing a balance parameter at each one.

**Finite certificate.** At \(N=3^{40}\) the exact parameters are \(p_0=1932,K=27\). The six BA-264 departures and restarts \((p,u)\) are \((6571,13147),(6592,13161),(6594,13176),(6588,13190),(6599,13206),(6609,13221)\). These are the six genuine adjacent-exception edges of the Phase 57 grafts. The inherited verifier was replayed to identify the pairs. The grafts reconstruct their own signed columns. For BA-259 take the fixed ternary number with ones at \(\nu_j=2^j+8j+24\) and zeros elsewhere. The next hit from \(p_0\) is \(\nu_{11}-1\), and the three edges tested are \((\nu_j+26,\nu_{j+1}+26)\), \(j=11,12,13\). With a spike at least two places ahead, the displacement is at most \(2\cdot3^{-2}/(1-3^{-2})=1/4\), strictly so because the later gaps exceed two. Immediately before the spike the uncentered phase multiplied by two lies strictly between \(1/2\) and \(3/4\), using the larger subsequent gap. Both ends of each tested edge pass the \(\delta=1/2\) exceptional flag by the geometric tail bound. [BA-264 grafts and signed reconstruction](../phase57/w2-ex-euler-disc-sol.md#3-a-guarded-control-with-a-genuine-middle-run-antecedent) · [BA-259 spike positions and critical discrepancy](../phase56/w2-ex-disc-euler-sol.md#3-the-sparse-controls)

At each of the nine control departures test every \(u'=u-2,\ldots,u+2\). Use \(Q=2\cdot3^{u'}, B=3^{u'-p}\) and \(q_*=4096\max(B,\lfloor\sqrt Q\rfloor+1)\). A single 18,000-trit enclosure from the factorial series gives \(\|Qe\|\ge612388/387420489\) on all 45 rows. All satisfy the strict veto above. Independently, the verifier constructs Euler's columns at \(q\le3^{3u'/4}<v\), checks \(q\ge q_*\), reconstructs the oriented signed pair and verifies \(2|z|>B\). This separates all the specified guarded edges from the literal Euler boxes, including after changes to the balance scale in the proved range.

On the **actual** Euler chain from the same \(p_0,K\), the first 96 jumps end at shift 4580, the largest first-hit wait is two, and zero signed boxes pass. Each first hit is certified by a real enclosure. Every box result is also checked against the independently recovered nearest numerator from the factorial series. The implication from a successful box to that nearest numerator uses \(B/(2q)+Q/(qv)<1/2\), verified at every one of these jumps. The part of the chain after shift 4580 is outside this computation.

## 5. The rounded BBP numerator and the sparse π control

**External input.** The Bailey–Borwein–Plouffe identity gives \(16^n\pi=H_n+\tau_n\), where \(H_n=\sum_{k=0}^n16^{n-k}c_k\) and

\[
 c_k=\frac4{8k+1}-\frac2{8k+4}-\frac1{8k+5}-\frac1{8k+6}.
\]

**Paper proof.** Subtract \(4/(8k+4)\) from the first term, then pair the two remaining positive copies of \(1/(8k+4)\) with the last two negative terms. The three positive differences give \(c_k<15/(64k^2)\) for \(k\ge1\). Hence \(0<\tau_n<1/[64(n+1)^2]\), \(\sum_{k\ge1}c_k<15/32\), and \(\sum_{n\ge0}\tau_n<1/32\), using \(\sum_{j\ge1}j^{-2}<2\). [Bailey, *A Compendium of BBP-Type Formulas*, equation (1)](https://www.davidhbailey.com/dhbpapers/bbp-formulas.pdf)

Put \(r_n=\lfloor H_n+1/2\rfloor\), \(h_n=H_n-r_n\). The integer \(r_{n+1}-16r_n=16h_n-h_{n+1}+c_{n+1}\) has absolute value at most 8 because its absolute value is strictly below 9. Its absolute value therefore equals the distance of \(r_{n+1}\) to \(16\mathbb Z\), including at residue 8. Write \(E_n=\operatorname{lcm}_{k\le n}\operatorname{den}(c_k)\) over **reduced whole coefficients**, \(A_n=E_nH_n\). The integer \(E_n\) is odd since the two even-denominator summands combine to \(-(3k+2)/[(2k+1)(4k+3)]\). For the centered integer residue \([A_n]_{E_n}\),

\[
 r_n\equiv E_n^{-1}\big(E_n c_n-[A_n]_{E_n}\big)\pmod {16}. \tag{6}
\]

Indeed \(r_n=(A_n-[A_n]_{E_n})/E_n\), while \(A_n-E_nc_n\) is an integer multiple of 16. The known slot \(c_n\) and the centered representative modulo the **full** odd lcm suffice for the scalar test. The centering operation depends on the complementary CRT class.

**Paper proof, test against BA-269.** At a nonentry slot the BA-269 control keeps \(c_n\) and \(E_n\) fixed. Equation (6) gives an exact change in its tested residue, namely \(-E_n^{-1}([A'_n]_{E_n}-[A_n]_{E_n})\bmod16\). At an entry add the term \(E_n^{-1}E_n(c'_n-c_n)\) modulo 16. The construction preserves the single-slot prime residues and all coefficient lcms, while its normalized scalar mean tends to zero. For its modified heads the increments \(c'_n\) differ at only \(O(\log N)\) slots through \(N\), with exponentially small corrections after the first. Thus \(\sum_{n\ge1}|c'_n|<\infty\). The total omitted absolute tail over all rows is at most \(\sum_{n\ge1}|c'_n|/15\) by geometric summation. The integer-weight upper bound derived in the handoff below applies after a finite prefix, giving \(O(\log(2N))\) nonzero head residues for this one fixed control. Delaying its first splice can preserve any prescribed finite prefix of the literal heads. [BA-269 construction](../phase58/w1-d-euler-pi-astra.md#4-a-common-origin-counterexample-with-the-exact-bbp-lcm-at-every-row) · [Finite-prefix extension at the original arctangent origin](../phase58/w2-ex-logpi-sameorigin-astra.md#2-two-unadjusted-signed-comparisons-and-the-sparse-π-control)

**Finite certificate.** Replaying the first four BA-269 corrections toward \(3+\sum_{j\ge0}16^{-2^j}\) leaves the coefficient lcm unchanged at every row through 107. On rows 24 through 107 every changed slot preserves its principal part at all 943 tested single-slot prime incidences. Of these 84 rows, 79 literal heads and two modified heads have nonzero residues. Their full residues differ on 79 rows. On the larger literal prefix \(1\le n\le256\), equation (6) gives 239 nonzero residues of total weight 1051. One independent Machin enclosure of π across the whole prefix gives

\[
 \left\lfloor10^6\,\frac1{256}\sum_{n=0}^{255}\|16^n\pi\|\right\rfloor=255894 .
\]

The Machin identity follows from the tangent addition rule with \(4\arctan(1/5)-\arctan(1/239)=\pi/4\). The enclosure uses outward integer rounding and the alternating-series remainder. These prefix measurements give no lower bound on the limiting upper density.

**External input.** For the numerical bound below take \(\nu=888/125=7.104\). Zeilberger and Zudilin proved \(\mu(\pi)\le7.103205334137\ldots<\nu\). Thus for sufficiently large denominators \(q\), \(|\pi-a/q|>q^{-\nu}\). [Zeilberger and Zudilin, *The irrationality measure of π is at most 7.103205334137…*, published theorem](https://msp.org/moscow/2020/9-4/moscow-v9-n4-p06-s.pdf#page=1)

**Paper proof, an unconditional separation on unbounded prefixes.** Call a row \(m\ge1\) active if (6) is nonzero. If \(n<m\) are consecutive active rows, \(r_{m-1}=16^{m-1-n}r_n\), since each intervening integer defect has absolute value at most 8 and is divisible by 16. Hence

\[
 \left|\pi-\frac{r_n}{16^n}\right|
 \le 16^{1-m}(1/2+\tau_{m-1})<16^{1-m}.
\]

There are infinitely many active rows, since cessation would give \(\pi=r_n/16^n\) by the same estimate at arbitrarily large terminal indices. The reduced denominators of \(r_n/16^n\) tend to infinity since these fractions tend to the irrational \(\pi\). They are at most \(16^n\), so the external bound forces \(m<\nu n+1\) eventually. Iteration gives the unconditional count \(C_N\ge\log N/\log\nu-O(1)\) for the full-modulus BBP residue test.

For a BA-269 splice aimed at a real with a tail of hexadecimal zeros and ones, the modified true tail \(16^ny-H'_n\) tends to zero by absolute summability of the modified coefficients after the initial slot. At every late row \(\{16^ny\}\le1/15\). Therefore \(\lfloor H'_n+1/2\rfloor=\lfloor16^ny\rfloor\) eventually, and its residue modulo 16 is **exactly** the digit at position \(n\). The original control with spikes at \(2^j\) has \(C'_N=\log_2 N+O(1)\). Choose instead the single fixed target with spikes at \(2^{2^j}\), and use the same packet rule. This control preserves every prefix coefficient lcm and every single-slot prime principal part, yet has \(C'_N=\log_2\log_2 N+O(1)\), in contradiction to the literal lower bound if it were substituted for π. Both statements persist after a fixed initial prefix and digit shift. The second control has zero active rows on \(24,\ldots,107\) in the exact replay, with the same 943 prime incidences. This separates the data retained by BA-269 from an unconditional recurrence property of the designated numerator. The original \(2^j\) control is still consistent with logarithmic recurrence.

## Wave II Handoff

**Paper proof, original π.** For \(S_N=\sum_{n<N}\|16^n\pi\|\) starting at zero and \(W_N=\sum_{j=1}^N\operatorname{dist}(r_j,16\mathbb Z)\), the original BBP heads satisfy

\[
 15S_N-\tfrac32<W_N<17S_N+\tfrac32 . \tag{7}
\]

Indeed sum the two triangle bounds on \(|16h_n-h_{n+1}+c_{n+1}|\). With \(T_N=\sum_{n<N}|h_n|\), the lower bound is \(15T_N+|h_0|-|h_N|-\sum c_{n+1}\), and the upper bound is \(17T_N-|h_0|+|h_N|+\sum c_{n+1}\). Use \(|T_N-S_N|\le\sum\tau_n<1/32\) and the coefficient bound in §5. If \(C_N\) counts the nonzero residues (6), then \(C_N\le W_N\le8C_N\). Thus \(\limsup C_N/N>0\) is equivalent to \(\limsup S_N/N>0\), hence to \(D^-(\pi;2)<1\). For the last equivalence, the binary lag-one sum at prefix \(4N\) contains the terms at starts \(4n\); conversely \(\|2^{4n+j}\pi\|\le2^j\|16^n\pi\|\) for \(0\le j<4\). Quantitatively, if \(\limsup C_N/N=\rho\), the binary lag-one arc bound gives \(D^-(\pi;2)\le1-\rho/68\) on taking prefixes of length \(4N\). A vanishing scalar mean concentrates the binary phases on shrinking arcs about zero. [Binary discrepancy criterion](../phase58/w1-d-euler-pi-astra.md#3-a-real-signed-hexadecimal-displacement-from-overlapping-poles)

**Paper proof, original \(\log2\) at base 4.** For the lag-one comparison on Track B's shifts use the restored Taylor head \(L_n=\sum_{k=1}^{2n}2^{2n-k}/k\), \(R_n=\lfloor3L_n+1/2\rfloor\). The factor three gives exactly the difference of the two original phases. Write \(L_{n+1}=4L_n+d_{n+1}\) with \(d_{n+1}=2/(2n+1)+1/(2n+2)\), and \(0<4^n\log2-L_n<1/(2n+1)\). For \(9\le s<t\) define

\[
 S=\sum_{s\le n<t}\|(4^{n+1}-4^n)\log2\|,\qquad
 W=\sum_{s\le n<t}\operatorname{dist}(R_{n+1},4\mathbb Z).
\]

Since \(3d_{n+1}<1/2\), \(|R_{n+1}-4R_n|\le2\), so each absolute defect is its residue weight. Summing as in (7), using \(d_{n+1}<3/(2n)\) and the true tail above, gives the same-window estimate

\[
 3S-\tfrac12-9(t-s)/s\ \le W\le\
 5S+\tfrac12+12(t-s)/s. \tag{8}
\]

On windows with \(t-s\asymp s\) the error is bounded absolutely for fixed comparison constants. A positive lower residue-weight proportion on unbounded such windows forces \(D^-(\log2;4)<1\) by the lag-one arc bound on the full prefixes ending at \(t\). On \(s=122,t=151\) inside the \(q=243\) window, the 29 literal pairs give 24 nonzero residues of weight 34. A separate \(2\,\mathrm{arctanh}(1/3)\) enclosure checks (8) there. [Original Taylor heads and restored phases](../phase58/w2-ex-logpi-sameorigin-astra.md#3-single-slot-taylor-primes-after-the-two-ray-removals)

## Open targets and replay

**Open.** For \(e\) the unrestricted exceptional share, the lower share of signed predecessor bonuses, and an unconditional gain over the leading coefficient \(1/(\log b\,\log2)\) remain open. Formula (5) identifies the quantitative input still needed from the signed Euler rows, a positive lower share in some fixed family covered by its center estimate, or a separate bound on the complement. For π the open input is a positive upper density of the nonzero native residues (6). Phase 58's signed quarter-distance counts and \(D_{128}(\pi;16)\le74927/100000\) retain their finite scope. Equations (7)–(8) establish reductions only. The digit-frequency and discrepancy targets for BC-08 and BC-16 and the obligations OB-07 and OB-16 remain open. [Prior π prefix certificate](../phase58/w2-ex-logpi-sameorigin-astra.md#5-finite-replay-and-open-targets)

**Finite certificate and provenance.** Run the [standalone verifier](../../scripts/phase59_w1_e_direct_pie_astra.py) from the repository root.

~~~sh
python -I -B scripts/phase59_w1_e_direct_pie_astra.py
python -I -B -O scripts/phase59_w1_e_direct_pie_astra.py
~~~

Windows 11 AMD64 CPython 3.13.13 and Hail Linux x86-64 CPython 3.14.4 executed the same input bytes. Hail ran them from an anonymous memory file. All four executions exited 0 with empty stderr and byte-identical ASCII/LF stdout. The script SHA-256 was checked before and after execution. The embedded AST audit covers both literal and named floating or complex values, true division, and removable assertions, with nine negative fixtures.

- Script, 14,342 bytes, SHA-256 <code>cb850b77cfffd29bfb85056b34a2bb3f02c8df9082b8d2b09cded3428d550057</code> (updated after tightening eq. (8) lower-bound error constant from `12` to `9` per `R1-E-DirectPiE-Neon`; stdout unchanged).
- Stdout, 631 bytes, SHA-256 <code>5d9bfda6de2c7643f2b5a8d63475a14bdfb8028a21edc28d6554cdbb51c748d9</code>.
- Empty stderr, SHA-256 <code>e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855</code>.

The scale replay independently constructs 127 ordinary-column triples, compares the exact extremal \(D\)-values in 18 narrow, critical, and wide windows, and checks 2,281 bounded rational ratios. The spacing and limiting conclusions rely on the paper proofs. Review provenance is author self-review. Cross-model review is not independent human peer review.
