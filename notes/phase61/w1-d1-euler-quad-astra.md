# Greedy sampling for Euler's number and a local pair test for reflected quadratics

**Open.** A positive lower share of ordinary departures for literal \(e\) and the estimate \(J_0(N)=o(N^{3/5})\) at the Candidate P endpoint cuts for \(2-\sqrt2\) and \(2-\varphi\) remain open. The two reductions below specify which counts would suffice.

**Paper proof.** There is a single real orbit, for each fixed radix and departure parameter, whose greedy exceptional share tends to one although **every interior arrival eventually misses** the Phase 60 Euler label windows. The labels use the actual Euler denominators. For the two quadratic roots, a test using three pair multiplicities at an occupied position and logarithmically many subsequent columns of **earlier** pairs recovers the long part of the zero-carry count exactly. The quadratic equation excludes the BA-279 construction already on its first window. Even uniform relative counts in every residue class of BA-279's prescribed growing modulus permit a pair-gap charge of order \(N^{3/4}\) on an abstract support.

## 1. What the Euler chain samples

Fix \(b\ge2\), \(0<\delta\le1/8\), \(\alpha=1-\delta/2\), \(a=b-1\), \(s=1/(b+1)\). At horizon \(N\) let \(X=\log N\), \(p_0=\lceil X^2\rceil\) and \(K=\lfloor\log_b(sN/X^3)\rfloor-1\). For a real \(x\), put \(v(u)=\|ab^ux\|\) and \(t(u)=\min\{j\ge u:v(j)\ge s\}\). Take \(p_{i+1}=t(p_i)+K\) up to the first \(p_J\ge N-1\). An exceptional departure has \(v(p_i)<\gamma(p_i)=bs\,b^{-(1-\delta)p_i}\). All departure shares use denominator \(J\). At each interior arrival select the two consecutive **Euler** denominators bracketing \(b^{\alpha p_i}\), assigning to each its three Phase 60 labels. Coverage means that any such label meets the dyadic tube of width \(\kappa 2^k/\log(2^k)\), \(0\le\kappa<(\log2)/2\), or the closed interval \([(8/7)8^k,(7/4)8^k]\). The lower integer-label density of the latter union is \(17/224\). [Phase 60 definitions and \(1/2\) mask bound](../phase60/w2-ex-pi-ae-astra.md#5-eulers-either-endpoint-share)

**Paper proof, sampling countermodel.** Set \(q=33/32\), \(t_j=\lfloor\log_q j\rfloor\), \(c=9\log2/(8\alpha\log b)\), and, from any sufficiently large fixed \(j_0\), put

\[
 n_j=\big\lfloor c q^{t_j}2^{j-t_j}\big\rfloor,\qquad
 ax=\sum_{j\ge j_0}b^{-n_j}.
 \tag{1}
\]

On this one real \(x\), for **all** sufficiently large horizons, the number of covered interior arrivals is exactly zero. All but \(O_b(\log\log N)\) of its \(J\asymp_b\log N\) departures are exceptional. In particular the share of interior arrivals with both endpoints exceptional tends to one, and the share with both endpoints exceptional and covered equals zero.

Indeed \(t_{j+1}-t_j\) is zero or one eventually. Apart from a bounded rounding error the next spike position is respectively \(2n_j\) or \(qn_j\). Thus the minimum gap is at least \((q-1)n_j-O(1)\). The only sufficiently late hits are \(n_j-1\). At that row the phase of \(ab^u x\) is \(1/b+o(1)\), whose distance from an integer exceeds \(s\) also for \(b=2\). Between this spike and the next such row the fractional part is at most \(b^{-2}(1+o(1))<s\). This proves the global waiting envelope \(t(u)\le 2u+O_b(1)\), allowing the constant to depend on the fixed construction. At horizons with \(p_0\to\infty\), \(K=O_b(X)=o(p_0)\). The first restart has the form \(n_j+K-1\). Every subsequent restart advances exactly one spike, since even a reset gap exceeds \(K\) there. A row \(u=n_j+K-1\) has \(v(u)=b^{u-n_{j+1}}(1+o(1))\), uniformly on these chains. A doubling gives the strict exceptional inequality for each fixed \(\delta>0\), since \(K=o(n_j)\). A reset is ordinary since \(q<2-\delta\). The start spike is \(O_b(p_0)\), the last is of order \(N\), and the spike ratios are bounded above and bounded away from one. Hence \(J\asymp_b\log N\). Up to the stop the index \(j=O_b(\log N)\), so \(O(\log\log N)\) resets suffice. An ordinary departure spoils at most two adjacent pairs.

The Euler CF gives \(D_0=D_1=1\), \(D_{m+1}=(4m+2)D_m+D_{m-1}\), and \(q_{3m+1}=D_{m+1}\). The two other columns of the triple are \((D_{m+1}\pm D_m)/2\). Consequently every allowed label at \(u\) satisfies

\[
 \alpha u\log b=\lambda\log\lambda+(\log4-1)\lambda+O(\log(2\lambda)).
 \tag{2}
\]

This follows by summing \(\log(D_{m+1}/D_m)=\log(4m)+O(1/m)\) and changing the triple index by a bounded amount. For \(u=n_j+K-1\), \(\log u\sim j\log2\) uniformly since \(t_j=O(\log j)\) and \(K=o(n_j)\). Inverting (2) to first order gives

\[
 \frac{\lambda}{2^{j-t_j}}
    =\frac98\frac{q^{t_j}}j(1+o(1))
    \in [12/11-o(1),\,9/8+o(1)].
 \tag{3}
\]

This is a fixed compact subinterval of \((1,8/7)\) after allowing a sufficiently small error. It misses every dyadic tube and every annulus, including annuli in other octaves. This proves the asserted exact zero chain weight. The construction uses the real moving phases of \(x\) and the true Euler **label scale**. Its signed remainders are those of \(x\). Enforcing Euler's signed numerators is an additional arithmetic condition. [Euler CF, Davis](https://doi.org/10.1017/S1446788700021480) · [Triple indices and label asymptotics](../phase59/w1-e-direct-pie-astra.md#2-the-scale-of-the-selected-euler-columns)

**Conditional, literal \(e\).** Here is an endpoint test that charges uncovered stretches in jump units if enough of them are rejected. For a start \(u\) take a certified nearest integer \(m_u\) and a closed signed error interval \(I_u\ni ab^ue-m_u\). For example take the two convergents at \(k+4,k+5\) from Phase 60, refining until the nearest integer is unique. For the edge \(u\to v\) form the integer \(C=m_v-b^{v-u}m_u\) and the intersection

\[
 I_u\ \cap\ (-\gamma(u),\gamma(u))\
 \cap\ b^{u-v}\big(C+(I_v\cap(-\gamma(v),\gamma(v)))\big).
 \tag{4}
\]

The two flags use the same signed error transported through the **actual** moving residue \(C\). A double exception requires (4) to be nonempty. Include successors which are themselves departures, and let \(D\) count nonempty tests on the \(J-1\) eligible edges. A rejected edge has an ordinary endpoint. Each ordinary departure is incident to at most two eligible edges. Thus the exact lower budget is \(\lceil(J-1-D)/2\rceil\) ordinary departures, or more if rejected edges have a larger disjoint matching. If \(\limsup D/(J-1)\le d<1\), put \(\theta=(1+d)/2\). The upper exceptional share is at most \(\theta\), giving the lower coefficient

\[
 \liminf_{N\to\infty}\frac{N(1-D_N(e;b))}{(\log N)^2}
 \ \ge\ \frac{1}{\log b\,[(1-\theta)\log(2-\delta)+\theta\log2]}.
 \tag{5}
\]

Here \(D_N(e;b)\) is the extreme interval discrepancy of \(\{b^je\}\) for \(0\le j<N\). The implication uses the established every-start envelope and disjoint greedy packing. For the information retained in (1)–(3), the sharp permitted exceptional share is one and substitution in (5) gives the baseline \(1/(\log b\,\log2)\). No unconditional gain for \(e\) follows. [Signed arrival enclosures](../phase60/w1-e-direct-pie-astra.md#4-a-signed-flag-for-every-euler-arrival) · [Packing and coefficient](../phase57/w2-ex-euler-disc-sol.md#1-the-signed-shadow-and-its-exact-charge)

## 2. The quadratic identity that BA-279 violates

Write \(\varphi=(1+\sqrt5)/2\) and \(z=(H-\sqrt\Delta)/2\), with \((H,C,\Delta)=(4,2,8)\) for \(2-\sqrt2\) and \((3,1,5)\) for \(2-\varphi\). Thus \(z^2-Hz+C=0\). Let \(d_j\) be its binary fractional digits, \(E=\{j:d_j=1\}\), \(S(n)=|E\cap[1,n]|\), \(r_s=\sum_{j+k=s}d_jd_k\) counting ordered positive indices, \(F_R=\lfloor2^Rz\rfloor\), and \(u_R=2^Rz-F_R\). For consecutive \(p<R<V\) in \(E\), let \(a_s\) count pairs with both indices at most \(p\). Since \(R\) is occupied, the earlier prefix is \(y=(F_R-1)2^{-R}=z-(1+u_R)2^{-R}\).

**Paper proof.** Expanding \(2^R y^2\) and using \(2z=H-\sqrt\Delta\) gives the exact signed identity

\[
 \frac{(F_R-1)^2}{2^R}
 =H(F_R-1)-C2^R+D_R,\qquad
 D_R=\sqrt\Delta(1+u_R)+2^{-R}(1+u_R)^2.
 \tag{6}
\]

Its left side is also \(\sum_s a_s2^{R-s}\). Hence the fractional part of the old-pair sum strictly after \(R\) equals \(\{D_R\}\). If \(L=\min(R,V-R)\), then \(0<D_R-\sqrt\Delta<10\,2^{-L}\), since \(u_R<2^{1-(V-R)}\). For \(L\ge8\), both roots have \(1/8<\{D_R\}<7/8\), by squaring the endpoints or using \(2+1/8<\sqrt5<\sqrt8<2+7/8-10/256\). This is a constraint on the binary **prefix and the next occupied position** independent of the preceding zero-carry question.

For BA-279 take an upper-half gap in its snapped window. Old pairs with one index \(\le K'_i\) lie below \(R-M_i\) since their other index is at most \(p\). Both later indices and \(R\) are multiples of \(M_i\). Thus there are no old sums in \((R,R+M_i)\), even though sums at \(R\) are possible. The positive tail after \(R\) is at most \(2 S(p)2^{-M_i}\) since \(a_s\le S(p)\). This tends to zero, while the following gap tends to infinity, contradicting (6). There is also a finite contradiction on BA-279's actual first stage. At \((p,R,V)=(524776,525680,526592)\), direct integer squaring gives \(\lfloor256\{(F_R-1)^2/2^R\}\rfloor=18\), below \(32\). Here \(F_R\) denotes the synthetic prefix and the contradiction holds for every continuation of that prefix with the specified next gap. [Original BA-279 construction, §4.5](../phase60/w1-d-gcd-lit-neon.md)

More forward columns are forced even if one repairs the first missing column. Let \(h\ge0\) be integral and \(k=2h+\lceil\log_2 S(p)\rceil+5\). Whenever \(L\ge 2h+8\), there is an old sum in \((R+h,R+k]\). Otherwise truncating (6) at \(R+h\) puts \(\sqrt\Delta\) within \(10\,2^{-L}+S(p)2^{-k}<2^{-2h}/7\) of a dyadic with denominator \(2^h\). Squaring gives a nonzero integer numerator for the difference of squares. Any such dyadic within one of \(\sqrt\Delta\) has sum with it less than seven, proving the opposite bound. Iteration from \(h=0\) gives distinct columns on disjoint windows as long as the displayed length condition holds.

## 3. Recovering the zero-carry charge from earlier pairs

Define the signed carry by \(T_0=-C\), \(T_m=2T_{m-1}-r_m+Hd_m\), and \(J_0(N)=\#\{0\le m\le N:T_m=0\}\). Let \(\sigma(v)=\max(\{s\le v:r_s>0\}\cup\{0\})\). At a gap \(p<R\) of length at least three put

\[
 \begin{aligned}
 W_R&=r_R+2r_{R-1}+4r_{R-2},\qquad h_R=\lceil\log_2 S(p)\rceil,\\
 U_R(h)&=W_R+\sum_{j=1}^{h} a_{R+j}2^{-j},\\
 B_R(N)&=\big[\min(N,R-3)-\max(p,\sigma(R-3))+1\big]_+ .
 \end{aligned}
 \tag{7}
\]

Here \(a_s\) uses only digits through \(p\), including in columns after \(R\). The lookahead is in **pair sums**. In particular (7) needs no digits of \(z\) beyond the successor \(R\).

**Paper proof.** For either reflected root there is an exact criterion

\[
 T_{R-3}=0\quad\Longleftrightarrow\quad 1<U_R(h_R)<7,\qquad
 0\le J_0(N)-
 \sum_{\substack{p<R,\ p\le N\\R-p\ge3}}
 {\bf1}_{\,1<U_R(h_R)<7}\, B_R(N)
 \le p_{\rm first}+2S(N).
 \tag{8}
\]

All gaps in (8) are consecutive, including one crossing the cutoff. To see the criterion, first \(T_{R-1}>-H\) by the real tail \(T_m=\sum_{s>m}r_s2^{m-s}-Hu_m\). Since \(T_{R-1}\le 4T_{R-3}\) and the carries are integers, \(T_{R-3}\ge0\). Three recurrence steps give \(8T_{R-3}=T_R-H+W_R\). The partial recurrence also gives \(T_R=HF_R-C2^R-\sum_{s\le R}r_s2^{R-s}\), and \(r_s=a_s\) for \(s\le R\). Subtract this finite sum in (6) to obtain

\[
 W_R+\sum_{j>0}a_{R+j}2^{-j}=8T_{R-3}+D_R.
 \tag{9}
\]

Here \(R\ge4\), \(2<D_R<7\), and truncating at \(h_R\) costs at most \(S(p)2^{-h_R}\le1\). This proves the strict test; the next possible carry shifts the interval by eight. Within \([p,R-3]\), unwinding the recurrence backwards shows that \(T_m=0\) exactly when \(T_{R-3}=0\) and every \(r_s\) on \(m<s\le R-3\) is zero. This gives precisely \(B_R(N)\) when the test passes. Each remaining gap accounts for at most its last two cuts, also for lengths one and two. The initial indices \(0,\ldots,p_{\rm first}-1\) account for the other endpoint allowance.

For \(L\ge8\) there is a narrower test. With \(h=h_R+6\),

\[
 |U_R(h)-8T_{R-3}-\sqrt\Delta|<1/16 .
 \tag{10}
\]

Indeed the two errors sum to at most \(10/256+1/64<1/16\). Thus on these gaps the indicator in (8) is also exactly \({\bf1}_{|U_R(h)-\sqrt\Delta|<1/16}\). This version excludes an integer-valued score at **every** carry level. In BA-279's upper halves the truncated score is integral for large \(i\), whereas \(\sqrt5\) and \(\sqrt8\) both have distance greater than \(1/8\) from an integer.

Under the Candidate P contrary envelope \(S(n)\le\sqrt{8/\pi}\sqrt n+K_0n^{1/10}+O(1)\), the error in (8) is \(O(\sqrt N)\). Consequently the weighted sum in (8) being \(o(N^{3/5})\) on the designated endpoint cuts is **necessary and sufficient** for the requested zero-carry bound there. Phase 59's Ridout and Abel argument already gives all-scale \(\Lambda(0,X)=\sum_{s=1}^X|r_s-2|=o(X)\) under this envelope. Every zero cut after the first in its contiguous run gives \(r_m=0\), which recovers \(J_0(N)\le S(N)+O(1)+\Lambda(0,N)/2\). This only gives \(o(N)\) from qualitative saturation. The open estimate in (8) involves the simultaneous size of the preceding hole and the arithmetic weight just after its endpoint. [Phase 59 signed recurrence, saturation coefficients and Candidate P cuts](../phase59/w1-d-quad-nonmonic-sol.md#d2-fixed-root-signed-carries-and-the-required-scale)

## 4. A revised obstruction with balanced counts at the prescribed modulus

**Paper proof, abstract supports.** Write \(C_*=\sqrt{8/\pi}\). There is one infinite support \(E\) with \(|S(n)-C_*\sqrt n|\le2\) for every \(n\), consecutive gaps \(\Theta(\sqrt p)\), and upper-half gaps \(R-p=2\sqrt p/C_*+O(p^{1/4})\) at unbounded cuts \(N_i\). Its residues are equidistributed modulo every fixed integer as \(n\to\infty\). At the very modulus \(M=\lfloor N_i^{1/4}/4\rfloor\) proposed in BA-279 it also satisfies

\[
 \max_{0\le r<M}
 \left|\frac{M\,\#\{e\le N_i:e\in E,\ e\equiv r\bmod M\}}{S(N_i)}-1\right|
 \longrightarrow0.
 \tag{11}
\]

Nevertheless for every fixed \(g\ge1\), the Phase 59 full pair-gap bound \(\Phi_g(N)\), which sums \([\min(R,N+1)-\max(p,\sigma(R-g))]_+\) and adds the initial allowance, satisfies

\[
 \liminf_i\frac{\Phi_g(N_i)}{N_i^{3/4}}\ \ge\
 \frac{3 C_*}{8}(1-1/\sqrt2).
 \tag{12}
\]

Start with \(b_j=\lfloor\pi j^2/8\rfloor\), \(j\ge2\). Choose a sufficiently large integer \(M_1\), set \(M_{i+1}=(i+1)(4M_i)^8\) and \(N_i=(4M_i)^4\). At stage \(N=N_i\), put \(M=M_i\), \(K=\lfloor3\sqrt N/4\rfloor\), \(K'=K+4M\). For \(K'<b_j\le N\), move \(b_j\) left to the largest integer \(e_j\le b_j\) with

\[
 e_j\equiv M+(j\bmod M)\pmod {4M}.
 \tag{13}
\]

Leave other points as they are. Windows are disjoint. At their lower boundary \(b_j-b_{j-1}\ge(2/C_*)\sqrt{K}-O(1)>4M\), since \((2/C_*)\sqrt{3/4}>1\). An affected point stays strictly to the right of the previous baseline point. At most one point crosses any cut and the baseline count is \(\lceil C_*\sqrt{n+1}\rceil-2\), proving the counting bound. Affected gaps change by at most \(4M\). At their lower boundary \(4M/\sqrt p\le2/\sqrt3+o(1)<2/C_*\), giving the two global gap bounds. On the upper half \(4M=O(p^{1/4})\).

For (11), the moved block consists of consecutive \(j\)'s, hence each bin receives the block mean to within one. The earlier baseline indices run through \(j\le C_1M\) for an absolute \(C_1\). Uniformly in the bin \(r\), only \(o(M)\) such \(b_j\) have residue \(r\). Otherwise an \(\epsilon M\)-element bin has \(\gg_\epsilon M\) consecutive index differences of bounded size. One fixed \(h=O_\epsilon(1)\) then occurs \(\gg_\epsilon M\) times. But \(b_{j+h}-b_j=(\pi/8)(2hj+h^2)+O(1)\) must be a multiple of \(M\). There are \(O_h(1)\) possible multiples on this range, each allowing \(O_h(1)\) possible \(j\)'s. This contradiction is uniform in \(r\). Changes in earlier windows affect only \(O(\sqrt{N_{i-1}})=o(M)\) indices. The bin mean is \(\asymp M\), proving (11) with relative error.

For a fixed modulus \(m\), one has \(m\mid M_i\) eventually, so each sufficiently late moved block has \(e_j\equiv j\bmod m\). The untouched blocks have uniformly equidistributed baseline residues on intervals of indices of length tending to infinity, independently of their starting points. Indeed \(b_j\bmod m=r\) tests \(\{(\pi/(8m))j^2\}\) in an interval of length \(1/m\). For each nonzero integer frequency \(k\), averaging the corresponding exponentials over \(H\) fixed shifts costs \(O(H/L)\) on a block of length \(L\). Cauchy–Schwarz bounds the squared average by \(1/H+o_{k,H}(1)\) uniformly in the start. Each off-diagonal correlation is a geometric sum with ratio \(\exp(2\pi i\,2k(h-h')\pi/(8m))\ne1\). Sending \(H\to\infty\) and bracketing the interval indicator by trigonometric polynomials proves the claim. There are \(o(J')\) block boundaries through an index \(J'\) by lacunarity. Blocks shorter than any fixed length together have \(o(J')\) terms, and the uniform interval estimate handles the longer ones. Since the \(e_j\) stay strictly increasing, this proves fixed-modulus equidistribution on all position prefixes.

On an upper-half gap, write \(R\bmod4M=M+t\), \(0\le t<M\). Two old indices above \(K'\) have sum congruent to a value in \([2M,4M-2]\), so any such sum below \(R\) is at most \(R-(M+t+2)\). A pair with an earlier index is bounded by \(p+K'\) when both indices are \(<R\). Here \(R-p\ge(\sqrt\pi/2-o(1))\sqrt N>K'+2M+2\). Thus every such gap contributes at least \(M+t+2\) to \(\Phi_g\). There are \(C_*(1-1/\sqrt2)\sqrt N+O(1)\) gaps, with consecutive \(j\)'s cycling through \(t\). Their mean \(t\) is \((M-1)/2+O(M^2/\sqrt N)\), proving (12).

The order in (12) is sharp for this support. In a gap of length \(d=R-p\), the global upper gap bound gives an \(e\in E\) at or below \(d-g\) within \(O(\sqrt d+1)\) positions whenever \(d-g\ge p_{\rm first}\). Then \(p+e\le R-g\), so the charge is \(O_g(\sqrt d+1)\), also for the bounded smaller gaps. Through \(N\) there are \(O(\sqrt N)\) gaps, each with \(d=O(\sqrt N+1)\), including the terminal gap.

Equation (11) defeats a test at one growing modulus, even one enforcing relative equidistribution in **every** bin there. The concentration is visible modulo \(4M\). All but \(O(N^{3/4})\) ordered pairs through \(N\) have both summands above \(K'\), since \(S(K')S(N)=O(N^{3/4})\). On the half of the residues below \(2M\) the total pair mass is consequently \(O(N^{3/4})\), giving \(\Lambda(0,N)\ge(1-o(1))N\). Also for \(t+h_R+6<M\), no old pair occurs at any of \(R-2,\ldots,R+h_R+6\), by the same two cases. This makes \(U_R(h_R+6)=0\), violating (9) for either root. Such gaps form a \(1-o(1)\) fraction of the upper-half gaps. Thus this countermodel strengthens the obstruction to the **unweighted pair-gap method** with the extra hypothesis (11). The joint implication using all-scale saturation and the genuine quadratic identities remains open. Neither abstract construction supplies any value of \(J_0\) for a quadratic root.

## Wave II handoff for W1-H

- **Literal Euler edges.** On each completed horizon record \(J\), the number of rejections of (4), the number of distinct certified ordinary endpoints and the size of a disjoint matching of rejected edges. Keep uncovered endpoints in the denominator. A lower share \(\eta>0\) of rejected edges gives \(\theta\le1-\eta/2\) and (5). Positive matching share gives the same implication with the matching share in place of \(\eta/2\). The phase-window sampling control has zero covered weight and limiting exceptional share one.
- **Candidate P cuts.** For each consecutive gap with \(p\le N\), including its terminal successor, compute \(B_R(N)\) and \(U_R(h_R)\) from earlier pairs. Sum the weight \(B_R(N)\) only for \(1<U_R(h_R)<7\). This is (8), with an explicit endpoint allowance. At isolated successors also audit (10) against the two root discriminants. Separate a large preceding hole with a rejected weight from one that passes. At the \(N=2X\) endpoint cuts, a bound \(o(N^{3/5})\) for the weighted sum suffices. A bound \(\lambda N^{3/5}+o(N^{3/5})\) suffices with the Phase 59 global saturation input and \(6(2+H)\lambda<M_*-6C_*K_0\), using its strengthened endpoint constant \(M_*\).

## Finite certificate and verification

The [standalone verifier](../../scripts/phase61_w1_d1_euler_quad_astra.py) uses integer and rational arithmetic, an embedded AST audit and eight audit rejection fixtures. Hail ran the identical source bytes via an anonymous memory file with both commands below. Both processes exited zero, stderr was empty, and their 1,181 stdout bytes agreed byte for byte.

~~~sh
python3 -I -B scripts/phase61_w1_d1_euler_quad_astra.py
python3 -I -B -O scripts/phase61_w1_d1_euler_quad_astra.py
~~~

- At \(b=2,\delta=1/8,N=32768\), \(p_0=109,K=2\). All **10,863** departures of the full literal \(e\) chain were certified ordinary, with terminal restart \(32768\). A factorial enclosure certifies every hit and tests signed transport on every edge. The first 128 departures also have signed Euler CF checks.
- At \(N=2^{68100}\) the compressed binary control checks all aligned starts \(65000\le j\le68000\). Exactly 3,000 departures are exceptional and one is an ordinary reset. All 3,001 miss the windows. To avoid constructing enormous convergents, the verifier bounds \(D_{m+1}\) between \(m^m\) and \((8m)^m\) using the product bounds and \(m!\ge(m/e)^m\). At \(d=j-t_j\) the tested product inequalities trap every label between \(17\cdot2^d/16\) and \(73\cdot2^d/64\), with four indices of slack for the bracketing columns.
- At \(N=9,512,4096\), the reconstruction (8), adding the explicitly counted final two cuts per gap and initial cuts, reproduces every zero from the direct signed recurrence. At 4096 the zero sets are \(\{1,4,6,9,10\}\) and \(\{5,12,21\}\), respectively. The old-pair test screens 493 and 523 gaps of length at least three. Exactly one deep cut passes for each root. Small cutoffs exercise a clipped gap. Binary digits come from integer square roots and ordered convolution from a packed integer square, cross-checked against direct products through \(\min(256,N+96)\).
- Three separate one-stage fixtures for (13) take \(N=2^{24},2^{28},2^{32}\). The prescribed bin sizes range from 404 to 413, 813 to 822, and 1630 to 1639, respectively. The certified lower bounds on \(\Phi_g\) from upper-half gaps alone are 48,783, 379,079 and 2,986,789. At the largest cut 19,613 of the 30,630 tested upper gaps already force the finer score to zero by the residue bounds. The infinite statements use the proofs above.

Source SHA-256 is <code>7cf07859eefb4ff3b1aabbb4c71ccffa82450bd24137484f50b6dd4e4fc467a7</code>. Stdout SHA-256 is <code>2fc33872d844a8c8a839e8700a65495f48924fad84b938bf7f7a70a3f5f83b43</code>. Prior proof inputs are from Phase 60 receipt <code>ab69fc280a9b5e9d7c2568ce1df1f2ea49f21f43</code>. The new proofs have author self-review. Cross-model review is not independent human peer review. The finite counts provide no benchmark promotion.
