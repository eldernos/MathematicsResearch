# Coupled exceptional starts in the ternary expansion of Euler's number

Phase 57, Wave I, Track D1. Base receipt \(\mathtt{4b81542ecccd4a93427e3f1e45fbecca6b431c0b}\). All logarithms without a subscript are natural. Digit positions start at 1.

**Paper proof.** Suppose a maximal constant ternary run of \(e\) occupies positions \(n+1,\ldots,n+H\). If the digits at \(2n,2n+1,2n+2\) are all equal, then, for sufficiently large \(n\),
\[
 n-H\ \ge\ \tfrac12\log_3(n/\log n)-O(1).
\tag{1}
\]
The estimate is unconditional and uniform in both run symbols. For a run of **ones** with \(3^{2(n-H)}=o(n/\log n)\), the digit at \(2n\) is **0 or 2**, selected by the Padé index modulo six. Equation (3a) recovers the full \(n\)-digit suffix ending at \(2n\). A control with consecutive exceptional starts and alternating interruptions separates this digit prediction from the earlier return-length test. The Phase 56 guarded control survives (1) and realizes consecutive exceptional greedy starts with genuine continued-fraction residues at both scales.

- **Target quantifiers.** For a fixed base \(b\ge2\), seek a strict increase over \(1/(\log b\,\log2)\) in the lower limit of \(N(1-D_N(e;b))/(\log N)^2\). The arithmetic test seeks fixed \(0<\delta<1\) and a uniform asymptotic exceptional share \(\theta<1\) along the Phase 56 greedy chains.
- **Previous best.** The all-base lower bound has numerator \((\log N)^2-2\log N\log\log N\), divided by \(\log b\,\log2\), up to \(O_b(\log N)\). The ternary actual-run count reaches deficits \((1-\eta)\log_3\log n\). The signed dyadic floors affect the waiting time by a constant. [Phase 56 discrepancy proof](../phase56/w2-ex-disc-euler-sol.md) · [Actual-run count](../phase55/w2-ex-e-exchange-astra.md#2-growing-deficits-cofactor-changes-and-displacement) · [Dyadic floors](../phase56/w1-hail-engine-sol.md)
- **First missing implication.** The two centered residues in (8) must reconstruct the prescribed denominator on an actual jump. An upper bound on how frequently the literal Euler columns do this over growing exponents is open.
- **New input.** At an actual run start the nearest numerator is a 3-adic unit. Combining this unit with the signed residue modulo 8 gives a six-class digit prediction and a congruence modulo \(3^n\) for the doubled prefix. At a greedy restart the carry has fewer than \(K+1\) base-\(b\) digits and fixes the exact ternary cancellation. Two adjacent continuants recover the integer approximant from two centered remainders.
- **Surviving control.** The guard \(2^j+8j+24\) gives exceptional share one and near-full continued-fraction cofactors. The thinner guard \(2^j+\lfloor j/8\rfloor+24\) violates (1). The middle-run control in §4 passes the earlier alternating return-length test and violates (3a). The bounded-run marker word has exceptional share zero. [Phase 56 spike and marker controls](../phase56/w2-ex-disc-euler-sol.md#3-the-sparse-controls) · [Marker construction](../phase56/w1-euler-shortruns-astra.md#5-forced-patterns-frequency-and-discrepancy)
- **Smallest worthwhile theorem.** Equations (1), (3) and (3a) hold for \(e\). A subunit exception share would give (4), whose dependence on the share is sharp for radix orbits. An unconditional coefficient improvement for \(e\), a fixed discrepancy margin and ternary digit recurrence remain **Open**.

## 1. A transition forced by the first actual run

**Paper proof using the inherited Padé estimate.** Write \(x_j=\{3^j e\}\), \(A=\lfloor3^n e\rfloor\), and let \(c\in\{0,1,2\}\) be the repeated digit. The center at shift \(n\) is \(c/2\). Set
\[
 Q=2\cdot3^n,\qquad m=2A+c,\qquad Y=Q(Qe-m),\qquad d=n-H .
\]
For \(H\) large, \(m\) is nearest to \(Qe\), and \(|Y|\le4\cdot3^d\) by the width of the length-\(H\) cylinder. The digit immediately before the run is \(A\bmod3\). Thus \(m\equiv c-A\not\equiv0\bmod3\). The eventual pure-run bounds for \(e\) give \(d\ge0\). All claims below with \(d>\tfrac12\log_3 n\), or with \(H\) bounded, already satisfy (1). [Inherited pure-run bounds](../phase54/w2-ex-e-recip-sol.md#5-run-lengths-and-successors)

Take \(U=4\cdot3^d\). At the inherited scale \(k\) there are integers \(a_0,b_0\) and \(P=(-1)^{k-1}a_0b_0\) with \(|2Y-P|<128U^2/k\). Up to signs the two factors are \(mD_{k-1}-QE_{k-1}\) and \(QE_k-mD_k\), where each Padé denominator \(D_i\) is prime to 3. Consequently \(3\nmid P\). For \(3^d\le\sqrt n\), the same scale has \(k\gg n/\log n\). This is a variable-height estimate, so no constant in the error depends on fixing \(d\) before \(n\). [Variable-height lattice and scale bounds](../phase56/w1-euler-shortruns-astra.md#1-the-arithmetic-at-the-doubled-shift) · [Original scale selection](../phase53/w1-e-limit-transitions-astra.md#5-ternary-digits-and-denominators-supported-on-2-and-3)

Put \(z=x_{2n-1}\). Reducing
\[
 2Y=8\cdot3^{2n} e-4m3^n
\]
modulo 24 shows that \(24z\) lies within \(128U^2/k\) of an integer prime to 3, for \(n\ge1\). The pure length-three cylinders are \([13c'/27,(13c'+1)/27]\), \(c'=0,1,2\). Their images under multiplication by 24 have minimum distances \(1/9,5/9,1/9\), respectively, from the integers prime to 3. In particular
\[
 k>18432\cdot3^{2d}\quad\Longrightarrow\quad
 \text{digits }2n,\,2n+1,\,2n+2\text{ contain a transition}.
\tag{2}
\]
If the triple is constant, combine \(k\le18432\cdot3^{2d}\) with the lower bound for \(k\) to obtain (1). The three-symbol window is shortest for this unit-distance argument on its own. The point \(z=1/24\) begins with two zeros and has \(24z=1\). This sharpness concerns the local test. Optimality of the factor \(1/2\) for Euler's digits is open.

**Corollary for coupled actual runs.** When \(18432\cdot3^{2d}<k\), any later constant run starting just after \(m'\) and ending at or beyond \(2n+2\) must satisfy
\[
 m'\ge 2n,\qquad m'-(n+H)\ge d .
\tag{3}
\]
Otherwise it contains all three indicated positions. In particular, if the next run starts immediately after \(n+H\le2n-1\), its length is at most \(d+1\). The same restriction applies when the two long runs are obtained by tracing consecutive exceptional greedy starts back to their actual starts, even if several short runs occur in between. A greedy restart may jump *over* the forced transition. Equation (3) counts the intervening digits on the actual orbit. The Phase 55 interrupted-run cap already gives the exclusion when an intervening word has length \(1\le L<d\), with a stronger endpoint bound. Equations (1)–(3) put this mechanism at fixed absolute positions and include immediate successors. [Phase 55 interrupted-run cap](../phase55/w1-e-euler-sol.md#3-growing-error-and-interrupted-runs)

**Paper proof, exact doubled prefix at a middle run.** In the case \(c=1\) write \(A_j=\lfloor3^j e\rfloor\), \(m=2A_n+1\), \(\sigma=(-1)^{k-1}\), and use the same scale \(k\) and signed product \(P\) as above. Whenever \(|2Y-P|<1\), one has
\[
 \begin{aligned}
 8A_{2n} &=4m3^n+P-7,\\
 8 A_{2n}+7 &\equiv-\sigma\,m^2 D_{k-1}D_k \pmod{3^n},\\
 A_{2n}\bmod3 &=
 \begin{cases}
 0 & k\equiv 2,3,4\pmod6,\\
 2 & k\equiv 0,1,5\pmod6 .
 \end{cases}
 \end{aligned}
 \tag{3a}
\]
The precision hypothesis holds eventually along any sequence of actual middle runs with \(3^{2d}=o(n/\log n)\). The second line determines all \(n\) digits after the cut \(n\), including leading zeros, from the actual prefix and the two Padé denominators.

Indeed the signed middle congruence is \(P\equiv3\bmod8\). Hence \(4m3^n+P\equiv7\bmod8\). Adding the strictly subunit error \(2Y-P\) before dividing by 8 gives the exact integer part in the first line. Reducing the two signed lattice factors modulo \(3^n\) gives the second line. The six values of \(D_k\bmod3\) at \(k=0,\ldots,5\) are \(1,1,1,-1,-1,-1\) and repeat. The unit \(m\) has square 1 modulo 3. Thus the nearby residue of \(24x_{2n-1}\) is 7 modulo 24 in the first set of classes and 23 in the second. The first ternary digit at that shift gives the last line. This also decides an actual hit. In the first classes \(\|2x_{2n-1}\|>1/3\), and in the second classes \(\|2x_{2n-1}\|<1/6\), by perturbing the two limiting displacements \(5/12,1/12\) by less than \(1/12\). In a tail using only \(1,2\) this excludes \(k\equiv2,3,4\bmod6\) at every such actual middle run. A frequency estimate for those classes *among the actual runs* remains open. The earlier \(7/8\) return controls digits beginning at \(2n+1\). Phase 54 had the two possible centers \(7/24,23/24\) at the fixed deficit \(d=1\). Here the full prefix congruence and class selection apply in the growing precision regime. [Middle signed congruence](../phase54/w2-ex-e-recip-sol.md#4-ternary-roster-and-floors) · [Fixed-deficit centers](../phase54/w1-e-euler-astra.md) · [Prior alternating return](../phase55/w2-ex-e-exchange-astra.md#2-growing-deficits-cofactor-changes-and-displacement)

## 2. What a bound on the share would buy

**Conditional, with a sharp coefficient.** Fix an irrational \(x\). Let \(\|y\|\) be distance to the nearest integer, \(a=b-1\), \(s=1/(b+1)\), \(d_p=\|a b^p x\|\), and \(t(p)=\min\{j\ge p:d_j\ge s\}\). The discrepancy \(D_N\) is extreme interval discrepancy for \(\{b^j x\}\), \(0\le j<N\). Write \(X=\log N\),
\[
 K=\lfloor\log_b(sN/X^3)\rfloor-1,\qquad p_0=\lceil X^2\rceil,\qquad p_{i+1}=t(p_i)+K .
\]
Count the \(J\) jumps through the first \(p_J\ge N-1\). Let \(E(p)\) denote the strict inequality \(d_p<bs\,b^{-(1-\delta)p}\), exactly the scaled exception in the question. Suppose \(t(p)\le2p+o(p)\) and \(\limsup_{N\to\infty}J^{-1}\#\{i<J:E(p_i)\}\le\theta\). Then
\[
 \liminf_{N\to\infty}\frac{N(1-D_N(x;b))}{X^2}
 \ \ge\ \frac{1}{\log b\,[(1-\theta)\log(2-\delta)+\theta\log2]} .
\tag{4}
\]
For \(e\) the waiting envelope follows from its continued fraction. The share hypothesis for \(\theta<1\) is open. [Phase 56 waiting envelope and packing](../phase56/w2-ex-disc-euler-sol.md#2-the-second-order-optimization) · [Davis, Theorem 1](https://doi.org/10.1017/S1446788700021480)

Indeed, nearest-integer propagation gives \(s\le b^{t(p)-p}d_p<bs\), including \(t(p)=p\). At an ordinary start \(t(p)\le(2-\delta)p\). Each log jump is at most the appropriate log factor in (4) plus \(o(1)\), uniformly since \(K/p_0=o(1)\). Their sum is at least \(X-O(\log X)\), so \(J\to\infty\) and their average gives the bound on \(J/X\). For arcs shorter than \(X^3/N\), each usable hit supplies \(K\) distinct predecessor indices outside the arc if it contains a lag-one pair. The interval ending at the next hit is disjoint from the preceding one by the restart rule. At most the final hit needs discarding. Arcs without a pair have at least \((N-1)/2\) outside, and longer arcs already cost \(N\ell\ge X^3\). The Phase 56 identity \(N(1-D_N)=\inf_I(N|I|+\#\mathrm{outside})\) and \(K/X\to1/\log b\) finish the proof. [Finite packing and exact hitting](../phase56/w2-ex-disc-euler-sol.md#1-actual-first-hits-and-finite-packing)

For a fixed index spacing \(h\ge1\), a bound of \((\eta+o(1))J\) on the number of pairs \(E(p_i),E(p_{i+h})\) suffices for \(\theta=(1+\eta)/2\). The intersection of the exceptional index set and its translate has size at least \(2\#E-J-h\). In particular exclusion of all adjacent exceptional pairs would give the reciprocal of \(\log b\) times the reciprocal of \(\log\sqrt{2(2-\delta)}\).

**Paper proof of sharpness in the class of radix orbits.** For any \(\theta\in[0,1]\) put \(f_j=\lfloor(j+1)\theta\rfloor-\lfloor j\theta\rfloor\), \(\lambda_j=2\) for \(f_j=1\) and \(\lambda_j=2-\delta\) otherwise. Set \(\nu_{j+1}=\lfloor\lambda_j\nu_j\rfloor-(j+1)\) and put a single digit 1 at each \(\nu_j\) in an otherwise zero expansion. Choose \(\nu_0\) larger than \(2+\sum_{j\ge0}(j+2)/(2-\delta)^{j+1}\), increasing it if necessary so all gaps are positive. Dividing this recursion by \(\prod_{i\le j}\lambda_i\) bounds the normalized positions above and away from zero. Consequently \(\log\nu_j=Lj+O(1)\) for \(L=(1-\theta)\log(2-\delta)+\theta\log2\), and the gaps tend to infinity.

The only sufficiently late hits are \(j'=\nu_j-1\). One place before a spike the displacement tends to \(1/b>s\). With two or more places to go it is bounded by \((b-1)b^{-2}(1+o(1))<s\). After its first jump the greedy chain therefore visits \(\nu_j+K-1\) successively, because the first reached spike has \(\nu_j\ge p_0\), and its following gap and all subsequent gaps exceed \(K\). On a fast step the waiting ratio tends to 2 uniformly. The bounds on \(d_p\) imply \(E(p)\). On a slow step \(d_p\ge a b^{p-\nu_{j+1}}\ge a b^{-(1-\delta)p}>bs b^{-(1-\delta)p}\). Every interval of flags has discrepancy at most one from its length times \(\theta\). Thus the exception share tends to \(\theta\), and the uniform waiting envelope holds for every sufficiently late shift. For \(\theta=1/2\) the flags alternate.

For the reverse discrepancy bound use \([0,2b^{-L_N})\) with \(L_N=\lfloor\log_b N\rfloor\). Only rows whose next \(L_N\) digits include a spike can be outside. Spikes at positions at most \(L_N\) spoil at most \(L_N\) rows in total. There are \(X/L+O(\log X)\) other relevant spikes through \(N+L_N\), each spoiling at most \(L_N\) rows. The arc cost is bounded. This proves equality in the leading coefficient (4) and shows that pair exclusion at spacing one can attain its half-share bound.

## 3. A two-column test at consecutive greedy starts

**Paper proof.** Write \(Q_p=a b^p\), \(m_p\) for the nearest integer to \(Q_p x\), and \(\epsilon_p=Q_p x-m_p\). For a greedy edge \(p\to u=t(p)+K\), put \(B=b^{u-p}\) and \(C=m_u-Bm_p\). For \(K\ge2\),
\[
 C=B\epsilon_p-\epsilon_u,\qquad
 s b^K-\tfrac12\le |C|<bs b^K+\tfrac12<b^K .
\tag{5}
\]
Thus \(C\ne0\), and in base 3, \(v_3(m_u)=v_3(C)\le K-1\) since \(3^K\mid B\). This holds on every restart. The reduced nearest fraction at the arrival has denominator divisible by \(3^{u-K+1}\).

Let \(h_i/q_i\) denote the ordinary simple continued-fraction convergents of \(x\), and let \(R_i=Q_u h_i-m_u q_i\). Reduction gives the exact cofactor and unit condition
\[
 g_i=\gcd(q_i,Q_u)=\gcd(q_i,R_i),\quad M_i=q_i/g_i,\qquad
 R_i/g_i\equiv(Q_u/g_i)h_i\pmod {M_i}.
\tag{6}
\]
For \(M_i>1\) both sides are units modulo \(M_i\). Equivalently, for a fixed column the edge transport is \(R_i(u)=B R_i(p)-Cq_i\), with the same \(C\) for all columns.

Take \(T=b^{(1-\delta/2)u}\) and use the consecutive columns \(q_k\le T<q_{k+1}\), with the largest eligible index. For \(x=e\) the explicit partial quotients are \(O(k+1)\), while \(q_k\) grows at least geometrically over pairs. Thus \(q_k,q_{k+1},q_{k+2}=T^{1+o(1)}\). The same scale statement holds for any irrational with \(\mu(x)=2\), since the convergent error \(<1/(q_iq_{i+1})\) precludes \(q_{i+1}\ge q_i^{1+\varepsilon}\) infinitely often. At an exceptional arrival,
\[
 |R_i|\le Q_u/q_{i+1}+q_i|\epsilon_u|
          \le b^{(\delta/2+o(1))u},\qquad i=k,k+1 .
\tag{7}
\]
If departure is also exceptional, \(t(p)>(2-\delta)p-1\). Hence \((u-p)/u\ge (1-\delta)/(2-\delta)-o(1)\). For \(0<\delta<2-\sqrt2\), this exceeds \(\delta/2\) by a fixed positive margin. In particular \(|R_i|<B/2\) for both columns, uniformly on late exceptional pairs. The restriction on \(\delta\) is a sufficient range for this argument.

Write \([v]_B\) for the centered integer representative in \([-B/2,B/2)\), and \(\sigma=h_kq_{k+1}-h_{k+1}q_k=\pm1\). From the two *denominators* and the carry form \(z_i=[-Cq_i]_B\). The unique lifts of the two residues are \(R_i=z_i\), and
\[
 \sigma(q_{k+1}z_k-q_k z_{k+1})=a b^u,\qquad
 \sigma(h_{k+1}z_k-h_k z_{k+1})=m_u .
\tag{8}
\]
These equalities preserve the sign, the prescribed smooth denominator and the incoming cancellation. Conversely the two left sides reconstruct the unique integer pair \((Q,m)\) with \(Qh_i-mq_i=z_i\) on the two columns, by unimodularity. A candidate for an actual exception must also have \(m=Bm_p+C\), the strict error test at \(u\), and the first-hit relation \(u=t(p)+K\). This describes an exact test including its remaining dynamical conditions. Replacing it with a count of nearby denominator sizes loses both the unit residue in (6) and the prescribed value in (8).

### Specialization to Euler's denominators and multiplicities

**Lean-supported paper proof.** Write \(D_0=D_1=1\), \(D_{\ell+1}=(4\ell+2)D_\ell+D_{\ell-1}\). For \(m\ge1\), Euler's partial quotients give
\[
 q_{3m-1}=(D_{m+1}-D_m)/2,\qquad
 q_{3m}=(D_{m+1}+D_m)/2,\qquad q_{3m+1}=D_{m+1}.
\]
These follow by the three successive convergent steps, starting from \(q_2=3,q_3=4,q_4=7\). The ternary valuations in the same order are
\[
 v_3(m)+v_3(m+2),\qquad v_3(m+1),\qquad 0 .
\tag{9}
\]
The previous Padé adjacent-sum and adjacent-difference identities give the first two. The third follows by the recurrence modulo 3. Only one of \(m,m+2\) can be a multiple of 3. Thus \(M_i\ge q_i/[2(m+2)]\) throughout each triple for \(Q_u=2\cdot3^u\). Powers \(m=3^r\) attain \(v_3(q_{3m-1})=r\). In a Phase 56 chain no arrival fraction \(m_u/Q_u\) is a convergent of \(e\) once \(N\) is sufficiently large. Indeed its denominator is at most \(2\cdot3^u\), giving convergent index \(O(u)\), while (5) requires a 3-part at least \(3^{u-K+1}\) and \(u\ge p_0\gg K\). [Adjacent valuations and ratio isometry](../phase54/w2-ex-e-recip-sol.md#1-what-the-ratio-determines) · [Lean cross-determinant](../../NormalityChecker/ComplementaryRadixBounds.lean)

There is a further multiplicity bound for a fixed primitive Padé direction. At each arrival use \(D_l\le T<D_{l+1}\) and \(D_{l-1}\), and denote their numerator partners by \(E_l,E_{l-1}\). Put
\[
 A=Q_u E_{l-1}-m_u D_{l-1},\qquad
 F=m_u D_l-Q_u E_l .
\]
Divide \((A,F)\) by its gcd and identify simultaneous sign, obtaining \((v,w)\). The determinant of the two Padé columns has magnitude 2. Hence \(g=\gcd(A,F)\) is a multiple of \(\gcd(Q_u,m_u)\) and divides \(2\gcd(Q_u,m_u)\). The identity \(A D_l+F D_{l-1}=\pm2Q_u\) shows
\[
 v\,D_l/D_{l-1}+w\equiv0\pmod {3^{u-v_3(C)}} .
\tag{10}
\]
Both \(v,w\) are units at 3, because \(D_l,D_{l-1}\) are units and the row is primitive.

On any one greedy chain for sufficiently large \(N\), a given primitive direction occurs **at most once per compatible class \(l\bmod3\)** among arrivals through the final jump. Indeed the terminal \(u\) is \(O(N)\) by the Euler waiting envelope and \(l=O(u)\). For two occurrences in the same class with different indices, the ternary ratio isometry and (10) force \(3^{p_0-K+1}\mid l-l'\), impossible for such indices. With equal indices the invertible rational basis gives the same rational \(m_u/Q_u\). Two distinct greedy starts cannot have the same rational. If they did, the earlier hit between them would have displacement at most \(\tfrac12 b^{-K}<s\), by scaling back the later signed error along that rational. Finally \(D_l/D_{l-1}\equiv-1\bmod3\) for \(l\equiv0\) and \(+1\) otherwise. Thus a direction has total multiplicity at most one or two according to its required residue. This extends the fixed-direction counting argument to every greedy arrival with the actual incoming cancellation. The number of possible directions still grows with \(u\). [Earlier small-height direction count](../phase55/w2-ex-e-exchange-astra.md#2-growing-deficits-cofactor-changes-and-displacement)

## 4. The controls at their actual greedy starts

**Paper proof.** For BA-259 let \(\nu_j=2^j+8j+24\) and \(x_*=\sum_j3^{-\nu_j}\). The hit classification in §2 gives \(t(p)=\nu_{j+1}-1\) for all sufficiently large \(\nu_j\le p<\nu_{j+1}\). Apart from the first start, every greedy departure is \(p=\nu_j+K-1\). Uniformly on these chains \(K/\nu_j=o(1)\), \(\nu_{j+1}/\nu_j=2+o(1)\), and \(-\log_3 d_p=(1+o(1))p\). Hence **all** departures after the first are exceptional for each fixed \(\delta>0\). Each lies in the actual zero run after \(\nu_j\) with length \(\nu_{j+1}-\nu_j-1\) and deficit \(8j+17\). Every fixed number of consecutive exceptional starts occurs, and the share tends to one.

Let \(A_j=3^{\nu_j}\sum_{i\le j}3^{-\nu_i}\equiv1\bmod3\). At \(p=\nu_j+K-1\) the nearest numerator is \(2\cdot3^{K-1}A_j\). The exact carry to the next such start is \(2\cdot3^{K-1}\) since \(A_{j+1}=3^{\nu_{j+1}-\nu_j}A_j+1\). This attains the upper valuation \(K-1\) in (5). The reduced center has denominator \(3^{\nu_j}\) and scaled approximation error asymptotic to \(3^{8j+16}\). In particular it cannot be an ordinary convergent at large \(j\). Phase 56 already establishes the two leading discrepancy terms, the mixed-block caps and divergence of the scaled errors at every fixed cofactor for this same word. [Phase 56 control proof](../phase56/w2-ex-disc-euler-sol.md#3-the-sparse-controls)

**External input for the balanced CF scales of this control.** Zhang's Theorem 1 gives \(\mu(x_*)=2\) for the base 3 weights \(3^{-8j-24}\), whose logarithmic heights are \(O(j)=o(2^j)\). Thus (6)–(8) hold for the *actual* ordinary convergents of the control along its consecutive exceptional starts. At least one of \(q_k,q_{k+1}\) is prime to 3, so its cofactor is at least half its denominator at every such scale. The two-column reconstruction uses both true residues, including the gcd of the other column. [Zhang, Theorem 1, November 2026 preprint](https://rz.edu.pl/html/binary-lacunary-irrationality-exponent/)

Even a requirement that the normalized ordinary determinant rows be distinct does not eliminate this example. At the post-initial arrivals \(u\), for either balanced column, \(|h_i-q_i x_*|\) lies between \(1/(q_i+q_{i+1})\) and \(1/q_{i+1}\), and \(q_i,q_{i+1}=3^{(1-\delta/2+o(1))u}\). The two terms in \(R_i=Q_u(h_i-q_i x_*)+q_i\epsilon_u\) have sizes \(3^{(\delta/2+o(1))u}\) and \(3^{(-\delta/2+o(1))u}\), respectively. Unimodularity gives \(\gcd(R_k,R_{k+1})=\gcd(Q_u,m_u)=2\cdot3^{K-1}=3^{o(u)}\). Thus the log-base-3 height of the primitive pair is \((\delta/2+o(1))u\), strictly increasing on successive arrivals for large \(N\) since their ratio tends uniformly to 2. These are statements about the control's own continued fraction. The exact valuations (9), the Padé isometry, and the literal denominator identities defining Euler's columns are additional Euler-specific data. In particular the large cofactor exhibited here pertains to at least one ordinary column, whereas (9) controls all of Euler's columns.

**Separation by the forced transition.** Instead take \(\tilde\nu_j=2^j+\lfloor j/8\rfloor+24\). At the actual zero run after \(n=\tilde\nu_j\) the deficit is \(j/8+O(1)\), above the earlier \(\log_3\log n\) count and below \(\tfrac12\log_3(n/\log n)-\Omega(j)\). The next spike lies before \(2n\) and the one after it lies beyond \(2n+2\). Thus the triple in (2) consists entirely of zeros. Consecutive greedy starts on this control are again eventually all exceptional after initialization. Its next long run starts just one digit after the preceding run ends, violating (3) by an unbounded amount. The same elementary fixed-cofactor divergence argument as for BA-259 applies because \(2\tilde\nu_j-\tilde\nu_{j+1}\to\infty\). For BA-259 the deficit \(8j+17\) exceeds the range in (1), so this separation does not give a gain at proportional deficits.

**A middle-run control separating (3a) from the earlier interrupted and alternating returns.** Start at \(j=16\), \(n_{16}=2^{16}\), with any ternary prefix ending in 2. Set \(d_j=2\lfloor j/8\rfloor\), \(n_{j+1}=2n_j+d_j+1\). After \(n_j\) put \(n_j-d_j\) ones and then \(2d_j+1\) alternating digits beginning and ending with 2. The next middle run begins immediately after \(n_{j+1}\). Here \(n_j\asymp2^j\), by division of the recursion by \(2^{j+1}\), and \(3^{2d_j}=o(n_j/\log n_j)\) because \(\sqrt3<2\).

At every distinguished actual start the digit at \(2n_j\) is **1**, followed by at least \(d_j+1\) digits of \(2121\ldots\). The Phase 55 interrupted-run bounds before \(2n_j\) hold since runs in the interruption have length one. The required alternating length after \(2n_j\) is met, since \(3d_j>\log_3 n_j+O(1)\) with a linearly growing surplus. More explicitly, the old test only certifies \(L\) with \(1024\cdot3^{2d_j+L}\le k\) and \(k=O(n_j)\), so \(d_j+1\) covers every such \(L\). The old growing-deficit count also misses these starts. Equation (3a) rules out this pattern for \(e\) at all sufficiently late distinguished starts, irrespective of the six-class split. No Euler Padé row is being assigned to the control.

This word genuinely produces simultaneous greedy exceptions. Within a long one-run, at a shift with \(r\ge1\) ones remaining the displacement is \(2\cdot3^{-r}(y-1/2)\), where the following phase \(y\) starts with 2 and lies in \([2/3,1]\). The first hit from inside that run is consequently within a bounded distance of its end. For every visited late run with \(n_j=O(N)\), the bridge has length \(2d_j+1\le(\log3/(2\log2)+o(1))K\), with coefficient strictly below 1. A restart after that hit lands \(O(K)\) digits into the next long run, with remaining waiting time \((1+o(1))p\) since \(p\ge p_0\). If the initial start is in a bridge, its first hit is either there or near the end of the following run. After initialization the starts are consecutive long-run exceptions for every fixed \(\delta>0\). This control separates the arithmetic digit test. Its discrepancy coefficient has not been evaluated here.

**Bounded-run control.** The Phase 56 word with marker \(001101\) and suffixes \(0101,1001\), using the latter at powers of two, has constant runs of length at most two, including at joins. In base 3 a delay \(r=t(p)-p\) gives \(\|2x_p\|<(3/4)3^{-r}\), so the distance from a pure center is \(<(3/8)3^{-r}\). At the middle center the two length-\(r\) cylinder boundaries are \(3^{-r}/2\) away, and at the endpoints the inward boundary is \(3^{-r}\) away. Thus \(r\le2\), ruling out every sufficiently late exception. It gives the opposite endpoint for the multiplicity and share tests.

## 5. Wave II exchange and exact replay

**Exchange interface.** Use one record per departure \(p_i\), with \(N,b,\delta,K,p_i,t(p_i),u=p_{i+1}\), the strict flag \(E(p_i)\), the two nearest numerators and the signed \(C\) from (5). At an exceptional ternary departure trace the digit at \(p_i+1\) back to the shift \(n\) immediately before its maximal run, and record the full \((n,H)\) and symbol. Such departures are in distinct runs for large \(N\). A hit cannot have two identical ternary digits left, since this would give \(d_j\le2/9<s\), and the next greedy start is at least two shifts past the hit. For an exceptional edge pair attach \(k,(h_i,q_i,g_i,M_i,z_i)_{i=k,k+1}\) at arrival, the signed reconstruction (8), and \((l\bmod3,v,w)\) from (10). Count each departure once and count ordered pairs at their index spacing. A bounded number of endpoint flags changes a share by \(O(1/J)\).

**Open arithmetic input.** For any fixed \(0<\delta<2-\sqrt2\), an \((\eta+o(1))J\) upper bound with \(\eta<1\) for the literal Euler two-column matches on consecutive exceptional jumps suffices. It also suffices to give that bound for a superset obtained by retaining the actual departures and compatible signed carries and dropping some of the final tests. The primitive row multiplicity limits reuse, but (7) permits exponentially many row coordinates at a proportional deficit. Equation (2) obstructs thin interruptions at logarithmic deficits. Neither estimate covers the linear-deficit range in this counting problem.

**Finite certificate.** The self-contained verifier works with integer enclosures and rational comparisons. For \(\delta=1/2\) the complete exception sets on \(0\le p\le700\) are \(\{0,1,2,5,6\}\) in binary and \(\{0,1,2\}\) in ternary. It follows both an early chain of width two and prefixes of the Phase 56 chains for \(N=2^{24},3^{16}\), stopping when the next start exceeds 700. It checks all 453 tested Euler denominator valuations against ordinary CF recurrence. The ternary Phase 56 prefix has 68 edges and 68 distinct primitive-direction/class keys. At BA-259 with \(N=3^{16}\) the first three edges are \(309\to348\to612\to1132\). The last two have two exceptional endpoints and unique centered lifts. The first departure is ordinary. The normalized row heights at the three arrivals have bit lengths 128, 234 and 441. The verifier also checks the bounded marker, seven slow/fast flags, the three closed-cylinder margins and the thinner guard at \(j=256,512,1024\). Among 56 actual Euler one-run starts through \(n=256\), the verifier checks all six-class residue predictions for the nearby *candidate* grid integer. None satisfies the directly tested condition \(|2Y-P|<1\) at the selected scale. A further 1,152 signed arithmetic cells exercise both ends of the floor interval, and the alternating control is checked at \(16\le j\le1024\). These are finite measurements. [Exact verifier](../../scripts/phase57_w1_d1_euler_astra.py)

The factorial interval and its two endpoint continued fractions independently certify the Euler columns used. Two rational endpoints from the spike digits certify every control column used. All hit and exception inequalities are decided on the full enclosing interval. Greedy parameters for the indicated powers \(N\) use a rational series enclosure for \(\log b\). The AST audit rejects true division, assertions, floating and complex literals, and their constructor names.

~~~sh
python3 -I -B scripts/phase57_w1_d1_euler_astra.py
python3 -I -B -O scripts/phase57_w1_d1_euler_astra.py
~~~

Hail, Linux x86_64, CPython 3.14.4. The working-tree bytes were supplied via an anonymous file descriptor. Both runs exited 0 with empty stderr and byte-identical 753-byte stdout. Adding the argument `--exchange` to either command emits exact JSON rows for every tested edge with two exceptional endpoints, interleaved with the summaries. Each row includes both traced runs, exact cofactor columns and signed residues. For the early ternary Euler edge \(0\to2\), \(C=4\), \((q_k,q_{k+1})=(4,7)\), \((M_k,M_{k+1})=(2,7)\), and \((z_k,z_{k+1})=(2,-1)\). For the two BA-259 exceptional pairs, \(C=162\) in both, with respective gcd pairs \((1,81)\) and \((2,1)\). The cofactor bit lengths are \((728,724)\) and \((1337,1348)\). The diagnostic width-two chain uses a null \(N\). The two exchange runs also exited 0 with empty stderr and byte-identical 7,297-byte stdout.

- Verifier SHA-256 \(\mathtt{35177952da348e9c80e5cc3444312a4f96e3eb7050408a3ff87428ea1f6ec9e3}\).
- Stdout SHA-256 \(\mathtt{78d751d0ba1fe83851fcd9832cd731edd6fb8c1e5971fa140c78fd640606215d}\).
- Exchange stdout SHA-256 \(\mathtt{b7fa83d9bcfc8197b45ad710dc080c3c7c492536059dce63fed213d3b914e585}\).

Proofs and indexing received adversarial self-review. Cross-model review is not independent human peer review.

