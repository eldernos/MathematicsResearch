# Phase 55 W1-LogB · The whole remainder of ln 2 in base 4

1. **Desired theorem.** Prove \(D^-(\ln 2;4)<1\), or the stronger \(D^+(\ln 2;4)<1\).
2. **Previous best result.** Phase 54 obtains recurrence for a disjunction involving \(x=\ln 2\) and \(9x\), plus finite exclusions for anchored paired heads. The single-constant gap is open.
3. **First missing implication.** Prove a positive proportion of designated numerator hits along unbounded prefixes, or exclude each of three specific digit predictions on its own unbounded sequence of prefixes.
4. **New arithmetic input.** The positive Taylor series with powers of three removed gives a signed, one-sided floor test for the whole remainder. At the very same place the digit of three times the removed component is exact from its rational head.
5. **Strongest counterexample.** A disjunctive transcendental can match any prescribed prefix, have irrationality exponent exactly \((3+\sqrt5)/2\) and maximal limiting discrepancy, and have normal remainders against every base-4 normal core.
6. **Smallest useful success.** Reduce a strict lower-discrepancy gap to a single explicit congruence interval for each actual Taylor numerator, and identify precisely which joint clock observations can distinguish maximal discrepancy.

## 1. What a bias of the whole remainder would prove

Write \(Tz=\{4z\}\), \(S=A_3\), \(F=A_5\), \(A_p=\sum_{i\ge1}2^{-p^i}/p^i\), \(x=\ln 2\), and \(R=x-S\). Throughout, \(D_N(z)\) is extreme interval discrepancy over \(T^n z\), \(0\le n<N\), with greedy digits and half-open intervals. Write \(D^-,D^+\) for its liminf and limsup. Arc excess may be taken positive by passing to a complement, including wrapping arcs. The finite paired inequality below is **Kernel-verified** by applying the cited theorem to the three shifts. Its asymptotic uses and the new arguments below are **Paper proof**. No new Lean declaration is claimed. [Lean definitions and paired theorem](../../NormalityChecker/SharpTranslation.lean) · [Phase 54 frontier](../../docs/research-frontier.md)

For \(N>0\), take \(p_n=T^n S,\ q_n=T^n x,\ r_n=T^nR\) and sign \(+1\) in \(\mathrm{sampleDisc\_paired}\). Since \(q_n=p_n+r_n\bmod1\) and \(D_N(S)\to0\),
\[
 D_N(x)+D_N(R)\le1+D_N(S),\qquad
 D^-(x)\le1-D^+(R),\qquad D^+(x)\le1-D^-(R).
\]
For the first limit select prefixes attaining the limsup for \(R\) and then bound the unrestricted liminf for \(x\). The second bound holds eventually with arbitrary positive slack. The same proof works for any base-4 normal core. Individual normality and joint uniformity of the distinct prime rays used here follow from the repository's finite compatibility theorem with stride 2 as in Phase 53. [Finite-ray proof](../phase18/summation.md#partitioning-the-logarithm) · [Base-4 specialization](../phase53/w2-ex-log-3node-carry-astra.md#3-cancellation-on-the-joint-3-adic-and-5-adic-clock)

**Conditional.** On unbounded actual prefixes, an absolute mass error \(\eta>0\) for a fixed cylinder of \(R\) gives \(D^-(x)\le1-\eta\). On all sufficiently large prefixes it gives \(D^+(x)\le1-\eta\). For a fixed integer \(h\ne0\), a Fourier magnitude at least \(\eta\) gives the same conclusions with \(\eta/(2|h|)\). Rotate the Fourier average to be real and integrate the superlevel sets of the cosine from \(-1\) to \(1\). Each is a union of at most \(|h|\) arcs, with endpoint conventions obtained by approximation. Its error from Haar mass is at most \(|h|D_N\).

A window \([M,M+H)\) with cylinder error \(\eta\) gives a prefix error at least \(H\eta/(2M+H)\) at \(M\) or \(M+H\), using the difference of their centered counts and omitting a zero-length prefix. Thus proportional windows suffice for the subsequential claim. If the windows start at bounded \(M\) and \(H\to\infty\), the bounded prefixes contribute \(o(H)\). Short windows with \(H=o(M)\) need another argument. Averaging a statistic over translations at a fixed level does not select the literal numerator. Phase 53 proves such averaged cancellation even for a designated two-letter total. [Twist quantifiers and controls](../phase53/w2-ex-log-3node-carry-astra.md#4-the-joint-prime-twist-and-carry-theorem) · [BA-243 and the unanchored \(j=6\) control](../phase54/w2-ex-log-carry-opus.md#5-mandatory-controls-25-and-ba-243)

## 2. Three fixed points and a fourth digit

**Paper proof.** Let \(d(v)=\lfloor4\{v\}\rfloor\), \(t_j=j/3\) for \(j=0,1,2\), and \(s_n=T^nS\). At shift \(n\) define four labels
\[
    a_{j,n}=d(t_j-s_n),\quad b_n=d(3s_n).
\]
They are a permutation of \(0,1,2,3\). Indeed if \(-4s_n=k+f\), \(0\le f<1\), the three labels are \(k,\ k+1+\lfloor f+1/3\rfloor,\ k+2+\lfloor f+2/3\rfloor\bmod4\). The unused label is \(k+3-\lfloor3f\rfloor\equiv\lceil12s_n\rceil-1\bmod4\). Since \(S\) is irrational, \(12s_n\notin\mathbb Z\) and this is \(b_n\). At a rational partition endpoint the unused label is \(b_n-1\bmod4\). The certificate checks both sides of this distinction.

Let \(E_{j,N}\) be the fraction of positions with \(d(T^nR)\ne a_{j,n}\), \(m_N=\min_j E_{j,N}\), and \(C_N\) the fraction with \(d(T^nR)=b_n\). Then \(C_N\le m_N\). More generally use *raw* digits \(d(T^nR+\xi_n)\) for any real errors \(\xi_n\to0\). Put tildes on their three statistics. The actual positive Taylor tail in §3 gives computable raw digits.

**Quantitative bound (Paper proof).** For every \(N\ge2\),
\[
 m_N\le \tfrac{16}{3}(1-D_N(x))+4D_N(S).
 \tag{1}
\]
For raw digits the same upper bound holds with an additional \(o(1)\). To see this, choose \(\delta>1-D_N(x)\). The bound with \(\delta\) is trivial for \(\delta\ge3/16\). Otherwise some lifted arc \(I=[a,a+\ell)\) has mass \(p>1-\delta+\ell\), where \(\ell<\delta\). More than three quarters of the sampled points are in \(I\bmod1\), so two successive points are in it. For their lifts \(v,w\in I\), \(4v-w=k\in\mathbb Z\). Consequently \(t=k/3\) lies in \([a-\ell/3,a+4\ell/3]\), and the interval hull of \(I\) and \(t\) has length at most \(4\ell/3\). Modulo one this \(t\) is one of the three \(t_j\).

On the \(pN\) positions in \(I\), a mismatch with that \(t_j\) requires crossing one of the four digit boundaries when moving from \(t-s_n\) to \(v_n-s_n\), where \(v_n\in I\) lifts \(T^nx\). For each boundary all corresponding \(s_n\) lie in an arc of length at most \(4\ell/3\), obtained by subtracting the boundary from the same hull. The union bound costs \(16\ell/3+4D_N(S)\). Closed endpoints follow by extending each arc by arbitrarily little. Add \(1-p<\delta-\ell\) and let \(\delta\downarrow1-D_N(x)\). For raw digits omit the first \(K\) shifts and enlarge each hull by \(\sup_{n\ge K}|\xi_n|\) at each end. The extra cost is at most \(K/N+8\sup_{n\ge K}|\xi_n|\). Take \(N\to\infty\) and then \(K\to\infty\).

**Converse and exact quantifiers (Paper proof).** If along some prefixes \(E_{j,N}\to0\), almost every starting position on those prefixes matches the next \(L\) digits of \(t_j-S\) for fixed \(L\). At most \(L E_{j,N}+(L-1)/N\) of the starting positions can fail. At the others \(\|T^nx-t_j\|\le4^{-L}\) by the common digits and \(Tt_j=t_j\), where \(\|\cdot\|\) denotes distance to the nearest integer. Taking an enclosing arc and then \(L\to\infty\) gives \(D_N(x)\to1\) along the same prefixes. Finite choices of \(j\) allow \(E_{j,N}\) to be replaced by \(m_N\).

This converse also holds for raw predictions. For fixed \(L\), after a sufficiently large starting index a raw digit differing from the true one at \(n\) forces \(T^{n+1}R\) arbitrarily close to zero on the circle. The next \(L\) raw phases are then within \(1/4\) of zero, because multiplication by \(4\) amplifies the original error by at most \(4^L\) and their own errors tend to zero. Their digits lie in \(\{0,3\}\). Either one of these \(L\) raw digits mismatches the prediction, or all \(L\) predicted digits belong to \(\{0,3\}\). The predicting orbit \(t_j-S\) is uniform because \(T^n(t_j-S)=t_j-s_n\bmod1\). Its frequency of the latter event tends to \(2^{-L}\). Charging mismatches also at the current place and the \(O(L)\) edge positions yields
\[
 E_{j,N}\le (L+1)\widetilde E_{j,N}+2^{-L}+o_L(1).
\]
First take a subsequence with \(\widetilde E_{j,N}\to0\), then let \(L\to\infty\).

In the following equivalences either all statistics are true or all are raw:
\[
\begin{split}
 D^+(x)<1 &\iff \liminf_N m_N>0,\\
 D^-(x)<1 &\iff \limsup_N m_N>0
             \iff \text{for every } j,\ \limsup_N E_{j,N}>0 .
\end{split} \tag{2}
\]
For the last equivalence, put \(\eta_*=\min_j\limsup_N E_{j,N}\). If \(\limsup m_N<1/2\), then eventually \(m_N<1/2-\epsilon\) for some \(\epsilon>0\). Disjointness of the match sets puts both other mismatch fractions above \(1/2+\epsilon\). Each changes by at most \(1/(N+1)\) in one step, so eventually the minimizing label is fixed and \(\limsup m_N=\eta_*\). Consequently \(\limsup m_N\ge\min(1/2,\eta_*)\) in all cases. Equation (1) gives \(D^-(x)\le 1-(3/16)\min(1/2,\eta_*)\), also for raw digits. This explains why different unbounded sequences are allowed for the three exclusions in the lower-discrepancy target.

**Conditional.** Positive upper density \(c\) of the fourth label alone gives \(D^-(x)\le1-3c/16\) by (1), and positive lower density \(c\) gives \(D^+(x)\le1-3c/16\). Both statements also hold for raw hits. Conditioning on a digit of \(F\) is allowed: multiply the conditional hit proportion by the fraction of all sampled positions in that class. The positive contribution is additive, so a proportional subwindow with a positive hit fraction transfers directly to the prefix ending at its right edge.

The fourth-label test is sufficient. Its converse can fail even with the exact core: take the base-4 total \(0.1^1 2^1 1^2 2^2 1^3 2^3\ldots\), where exponents count digit repetitions. Apart from \(O(L\sqrt N)\) boundary positions, the next \(L\) digits lie in a constant run. The two symbols have limiting proportions \(1/2\). The orbit therefore tends in empirical law to the equally weighted atoms \(1/3,2/3\), giving limiting discrepancy \(2/3\): an arc capturing both has limiting minimum length \(1/3\), and one atom contributes at most \(1/2\). Enclosing the atoms in arbitrarily small neighborhoods gives both bounds for the finite discrepancies. Whenever the total lies within \(\epsilon\) of either atom, a fourth-label hit requires the core within \(\epsilon\) of a boundary for the corresponding predictor. Uniformity of \(S\), followed by \(\epsilon\downarrow0\), gives \(C_N\to0\). Formula (2) still detects this example.

## 3. Absolute numerators for the whole remainder

**Paper proof.** For \(P=\{3\},\{3,5\}\), or \(\{3,5,7\}\), the sets \(\{p^i:i\ge1\}\) are pairwise disjoint. Removing their terms from the positive Taylor series gives the *entire* remainder \(R_P=x-\sum_{p\in P}A_p\). Finite groups of retained terms can be summed exactly. At the binary cutoff \(k\) use
\[
 H_k=\sum_{l=1}^k 2^{k-l}/l,\qquad
 G_k=\sum_{3^i\le k,\ i\ge1}2^{k-3^i}/3^i,\qquad
 0<2^kR-(H_k-G_k)<1/(k+1).
\]
The tail estimate follows by bounding all remaining weights \(1/l\) by \(1/(k+1)\) and summing the geometric weights. It also applies to \(S\) and separately to each displayed \(R_P\). Grouping the odd atanh terms gives \(B_K=(2/3)\sum_{i=0}^{K-1}9^{-i}/(2i+1)\) with \(0<x-B_K<3/[4(2K+1)9^K]\). Subtracting the **same** Stoneham core encloses the same real number. Equality of limiting remainders under regrouping supplies no estimate for their centered Fourier averages.

Take \(k=2n+2\) throughout the one-digit test. Let \(D=\mathrm{lcm}(1,\ldots,k)\), \(A=DH_k\), \(G=DG_k\) and \([z]_m\) denote the least nonnegative residue. Set \(B=[A-G]_{4D}\) and \(\widetilde d_n=\lfloor B/D\rfloor\). This is the raw digit in §2 with \(\xi_n=-(2^kR-H_k+G_k)/4\to0\). For finite verification it equals the true digit whenever
\[
 (k+1)(D-[B]_D)\ \ge\ D .
\]
Otherwise the only alternatives are \(\widetilde d_n\) and \(\widetilde d_n+1\bmod4\). The strict tail bound settles equality in the displayed test.

All four predicting labels are exact from \(G_k\):
\[
 b_n=[\lfloor3G_k\rfloor]_4,\qquad
 a_{j,n}=[\lceil 2^k j/3-G_k\rceil-1]_4 .
\]
For \(k\ge3\) put \(q=3^{\lfloor\log_3 k\rfloor}\). The denominator of \(G_k\) divides \(q\), and the positive omitted tail is less than \(1/(k+1)<1/q\). For \(3G_k\) the lattice step is \(3/q\). For \(2^kj/3-G_k\) the step is \(1/q\), and subtraction of the positive tail decrements exactly at integer boundaries. At \(k=2\), \(G_k=0\) and the same formulas follow from the tail \(<1/3\). The implementation may use any common denominator through the greatest tested \(k\); reduction of each fraction is unnecessary.

For the absolute-numerator team the fourth-label raw hit is exactly
\[
       [A-G-b_nD]_{4D}<D.                                      \tag{3}
\]
The raw mismatch with fixed point \(j/3\) is exactly \([A-G-a_{j,n}D]_{4D}\ge D\). These are literal intervals for the Taylor numerator modulo \(4D\) at its designated index. A separate unbounded sequence for each of the latter three tests, with positive mismatch proportion on each, is *equivalent* to \(D^-(x)<1\) by (2). A common positive lower bound for all three on all large prefixes is equivalent to \(D^+(x)<1\). Positive upper density in the single interval (3) is sufficient, with the explicit bound from (1). Excluding ambiguous edge residues gives a sound finite hit count; the raw asymptotic criteria already allow those residues.

**Same-index version for Wave II (Paper proof).** Route 1 can use its existing shift \(i=2n\) directly. Let \(D_i=\mathrm{lcm}(1,\ldots,i)\), \(V_i=[D_i(H_i-G_i)]_{D_i}\), and take \(D_0=1,H_0=G_0=0\). The digit \(\lfloor4V_i/D_i\rfloor\) comes from a phase within \(1/(i+1)\) of \(T^nR\). The single sufficient test now reads
\[
       b_n D_i\ \le\ 4V_i\ <\ (b_n+1)D_i.                       \tag{4}
\]
Excluding the corresponding intervals for each \(a_{j,n}\) gives the exact criterion (2). The verifier also checks the relation between the two heads at every index: with \(H^R_i=H_i-G_i\), \(H^R_{i+2}=4H^R_i+2\mathbf 1_{i+1\notin\{3,9,\ldots\}}/(i+1)+1/(i+2)\). The fourth label still uses its exact formula with \(k=i+2\).

Fixing only \(V_i\bmod M\) for a divisor \(M\mid D_i\) leaves \(L=D_i/M\) equally spaced possibilities on the circle. Each of the four half-open cells in (4) contains either \(\lfloor L/4\rfloor\) or \(\lceil L/4\rceil\) lifts of any one class, by counting successive integers in an interval of length \(L/4\). With four or more lifts every label survives, even if every known modular residue is exact. This is a sharp single-index obstruction for freely lifted classes. The two-step Taylor recurrence correlates lifts across indices and may therefore give more information than the separate class counts.

The same test can read an anchored three-node head. On Phase 53's \(J_m\), \(q=3^m\), set \(Z_n=4^n(L_q-S_m)\). The actual phase is \(Z_n-\eta_n\bmod1\) with
\[
 0<\eta_n<4^n E_q+2^{2n-3q+1}/(3q),\qquad E_q=32/[115(q+1)9^q].
\]
Thus a closed enclosure strictly inside the \(b_n\)-digit cylinder certifies a true hit. Moreover the displayed error tends to zero uniformly on \(J_m\). For a sequence of proportional windows in these levels, a positive fraction of *raw* fourth-label hits suffices. Use these approximations on the union of the windows and the true phases elsewhere. The \(J_m\) are disjoint and the same head applies throughout each level. This gives vanishing phase error and retains all the window hits. A bounded number of hits per growing level gives no positive-density estimate. [Exact signed three-node enclosure](../phase53/w2-ex-log-3node-carry-astra.md#1-the-exact-remainder-word-and-its-thresholds)

## 4. What survives two normal clocks

**Paper proof.** Write \(U=T^n S,\ V=T^n F,\ W=T^n(y-S)\). If \(T^ny\to t_j\) in density, their joint prefix limit is \((U,V,t_j-U)\) with \((U,V)\) Haar on the two-torus. For any continuous test, replace its last argument by \(t_j-U\) using uniform continuity off a set of vanishing density. In particular \(W\) is uniform conditionally on any fixed cylinder of the *second* clock. Even \((y-S,y-F)\) is jointly normal. These conclusions hold for the literal clocks without auxiliary averaging.

The Fourier coefficients of this joint law at \((h,g,l)\in\mathbb Z^3\) are zero unless \(h=l,\ g=0\), in which case the coefficient is \(e^{2\pi i l t_j}\). For the contrasting total \(y=A_7\), the three independent prime axes are jointly Haar, so \((U,V,W)\) is Haar by the invertible shear. All the off-diagonal Fourier coefficients agree in these examples although \(D_N(y)\to1\) in the first and \(D_N(y)\to0\) in the second. On the exceptional line the actual coefficient for **every** finite prefix and **every** total is exactly the Fourier average of \(T^ny\). Thus even complete knowledge that the off-diagonal coefficients vanish supplies no decision between the two endpoints. The joint digit statistic (3) uses the designated dependence on \(U\). The second normal clock can stratify its actual hits but its marginal cannot locate them. [Joint clock input](../phase53/w2-ex-log-3node-carry-astra.md#3-cancellation-on-the-joint-3-adic-and-5-adic-clock)

There is also an obstruction for any preassigned countable family of normal cores \(S'\). For Lebesgue-almost every \(y\), \(y\) and each \(y-S'\) are normal. For completeness, for nonzero \(h\), orthogonality gives squared \(L^2(dy)\)-norm \(1/N\) for \(N^{-1}\sum_{n<N}\exp(2\pi i h4^n(y-S'))\). Chebyshev's bound is summable on square prefix lengths and the relative gaps there tend to zero. Intersect the resulting full-measure sets over characters, cores, and the additional shift 0; Fourier approximation gives uniformity. Conversely, any \(y\) with \(D_N(y)\to1\) has \(D_N(y-S')\to0\) for **every** normal \(S'\), immediately by §1. The same complete list of normal remainder marginals is therefore compatible with both extremes. This obstruction concerns the limiting marginal data, including every fixed cylinder, rather than an arithmetic determination of the actual \(R\).

**Paper proof (irrational, disjunctive controls with a prescribed prefix).** Let \(\rho=(3+\sqrt5)/2\), and let \(n_j=F_{2j}\) with \(F_0=0,F_1=1\) the Fibonacci sequence. Then \(n_{j+1}/n_j\to\rho\). Fix a one-sided word \(v\) formed by concatenating all finite base-4 words in order of length and then lexicographically. After any prescribed finite prefix and a sufficiently long zero gap, insert at positions ending at \(n_j\) the \(j+2\) digits \(v_1\cdots v_j e_j1\), where \(e_j\in\{0,1\}\) is free. Fill the other positions with zeros. The late blocks are disjoint. Every fixed word occurs in every sufficiently late block, hence at least \(\gg_w\log N\) times among the first \(N\) digits. The number of nonzero positions is \(O((\log N)^2)\), so \(T^ny\to0\) in density by applying the same count to length-\(L\) windows for each fixed \(L\). Thus \(D_N(y)\to1\).

Put \(q_j=4^{n_j}\) and take \(p_j/q_j\) to be the truncation at \(n_j\). Its last digit 1 makes it reduced. The next block gives a tail bounded below by \(1/q_{j+1}\) and above by \(4^{j+3}/q_{j+1}\), by filling **every** digit from the start of that block onward with 3 for the upper bound. Hence the tail is \(q_j^{-\rho+o(1)}\). The digit sequence has unbounded zero gaps and infinitely many ones, so is irrational. These truncations give \(\mu(y)\ge\rho\). For the reverse inequality fix small \(\epsilon>0\), and given a large reduced denominator \(q\) choose the least \(j\) with \(q_j^{\rho-1-\epsilon}\ge2q\). Then \(q_j\le (2q)^{(\rho+\epsilon)/(\rho-1-\epsilon)}\), and the tail is at most \(1/(2q q_j)\). A distinct fraction \(p/q\) lies at distance at least \(1/(2q q_j)\) from \(y\); equality with the truncation is handled by the tail lower bound. Let \(\epsilon\downarrow0\) and use \(1+\rho/(\rho-1)=\rho\). This proves \(\mu(y)=\rho\).

There are continuum many choices of \(y\), so all but countably many of them are transcendental. The control meets the published upper bound \(\mu(\ln 2)<3.57455391\) as an inequality, has every digit and word recurrent, and can satisfy any fixed finite set of strict numerical enclosures about \(x\) by taking a sufficiently long prefix. For each of these controls all normal-core remainders are normal. The simplest surviving control is already \(y=0\), where the exact remainder equals \(-S\) and the first label succeeds everywhere. The actual Taylor recurrence together with its initial value fixes \(x\); the controls apply to methods that discard some of that information. The designated \(2/5\) and irrational BA-243 examples instead test two-letter avoidance. A discrepancy gap can coexist with that avoidance. [Marcovecchio, Theorem 1.1, External input for the logarithm comparison only](https://www.impan.pl/shop/en/publication/transaction/download/product/82234) · [Phase 54 controls](../phase54/w2-ex-log-carry-opus.md#5-mandatory-controls-25-and-ba-243)

## 5. Exact measurements and replay

**Finite certificate.** All figures in this section concern only the indicated finite samples. The verifier tests three predetermined prefix lengths \(256,1024,4096\). Their exact maximum discrepancies over intervals with endpoints on the \(1/64\)-grid are as follows, in that order:

- \(R_{\{3\}}\) gives \(17/256,\ 33/1024,\ 13/1024\).
- \(R_{\{3,5\}}\) gives \(17/256,\ 37/1024,\ 37/2048\).
- \(R_{\{3,5,7\}}\) gives \(17/256,\ 13/256,\ 33/2048\).

These grid statistics use every one of the 64 three-digit cylinders and every contiguous union. The script takes the range of their cumulative centered masses, including both endpoints of the cumulative sum. For the fixed digit 1 of \(R_{\{3\}}\) the signed frequency errors are \(1/128,-7/512,-39/4096\). Its final four digit counts are \((1037,985,1055,1019)\). No positive asymptotic bias of the whole remainder is established.

For the true \(R\), the fourth-label counts are \(68,269,1032\) at those prefixes. At \(N=4096\) the true four label counts are \((993,1074,997,1032)\). Conditioning on successive values \(0,1,2,3\) of the digit of \(F\), the fourth-label counts are respectively \(244/1013,\ 259/1033,\ 281/1035,\ 248/1015\), expressed as hits divided by occupied positions. On the Phase 54 windows \(6..10,\ 15..28,\ 42..82,\ 126..250\) the true counts are \(1/5,\ 5/14,\ 14/41,\ 29/125\). All these counts use the designated untranslated logarithm. The \(2/5\) comparison gives 1079 fourth-label hits in 4096 positions even though its digits use only two symbols.

At \(N=4096\) the one-sided Taylor floor test gives 1031 guaranteed fourth-label hits and at most 1033 possible hits. Exact independent enclosures give 1032. The raw label counts at \(k=2n+2\) are \((994,1073,997,1032)\); at the Route 1 index \(i=2n\) they are \((996,1072,994,1034)\). Coincidence of a raw total with the true total is insufficient to certify the individual positions.

The program encloses 4098 base-4 digits using a binary scale with 96 guard bits. Each integer-rounded Taylor term costs at most one unit of this scale; the tail past its bit cutoff costs less than one more unit. The independent atanh enclosure uses the odd powers of 3, rounds each summand down, and bounds its geometric tail by two scale units. The endpoints agree on the full tested prefix in both computations. Summing only retained Taylor atoms independently reproduces the \(R_{\{3\}}\) stream. Separate modular recurrences check all 4096 one-step digit enclosures, all exact core predictions and both binary cutoffs. The 12 open cells of the digit permutation and their 12 endpoints have separate tests. There is no sampling, truncation on failure, or reliance on Python assertions. The embedded AST audit rejects real division, assertions, floating/complex literals and constructors, and exponentiation.

Standalone replay from the repository root:

~~~sh
python -I -B scripts/phase55_w1_log_rem_astra.py
python -I -B -O scripts/phase55_w1_log_rem_astra.py
~~~

Hail (Linux x86_64, Python 3.14.4) and Windows (AMD64, Python 3.13.13) each ran both commands. All four executions exited 0 with empty stderr and identical 1120-byte LF stdout. Source bytes were hashed before and after each two-mode replay. Base receipt was 9407400e45ae9e3b33778b608d69cd4a0f5775ef, with prior verified math commit 963f0f3592bd89d76ec3077549c71da071d96572. The two lane files were uncommitted. The local engine catalogue reported a missing data root, so these measurements use the standalone verifier. [Verifier](../../scripts/phase55_w1_log_rem_astra.py)

- Script SHA-256 is 351448fd80259e211736d5358ffe01a929e23221010231d59207c72221ac74fa.
- Stdout SHA-256 is 69868c09e7f7c14eaaca0b079a84a5b2737290759fee211b0d447359abeed910.

**Wave II handoff — Conditional / Open.** For a single condition, prove a positive fraction in (4) on infinitely many windows whose lengths are proportional to their right endpoints. This implies a strict lower-discrepancy gap for \(\ln2\) itself. For the exact weaker target, exclude concentration in each of the three \(a_{j,n}\) intervals on its own unbounded sequence, as in (2). A free numerator lift can still realize every label when at least four equally spaced lifts survive per index. The required cofinal estimate on actual numerators, and both single-constant discrepancy gaps, remain **Open**. The proof and computation received author self-review. Cross-model review is not independent human peer review.
