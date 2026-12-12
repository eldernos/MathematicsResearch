# Actual hitting times and the discrepancy gap for Euler's number

**Paper proof.** Let \(D_N(x;b)\) be the extreme interval discrepancy of the \(N\) points \(\{b^j x\}\), \(0\le j<N\). Put \(G_N=1-D_N\), \(X=\log N\), and \(C_b=1/(\log b\,\log 2)\). For every fixed integer \(b\ge2\), Euler's continued-fraction estimate gives

\[
 NG_N(e;b)\ \ge\ C_b\bigl(X^2-2X\log X\bigr)-O_b(X).
\tag{1}
\]

The two coefficients are sharp under the waiting-time and fixed-lag hypotheses used here. A two-symbol ternary control attains both, obeys the Wave I mixed-block and interrupted-block caps, and has divergent scaled errors at every fixed ternary cofactor. Combining lags improves the finite arc certificate on actual \(e\) prefixes. A strict asymptotic improvement for \(e\) remains **Open**.

Phase 56, W2-Ex-DiscEuler. Base receipt 12f22054afed354b832fb07b5944111a8ea523c9. All unqualified logarithms are natural. [All-base Wave I](w1-allbase-discrepancy-astra.md) · [Euler Wave I](w1-euler-shortruns-astra.md) · [Hail floors](w1-hail-engine-sol.md) · [Lean displacement lemmas](../../NormalityChecker/Phase55ClassicalRecurrence.lean)

## 1. Actual first hits and finite packing

**Paper proof.** Write \(u_j=\{b^jx\}\), \(a_h=b^h-1\), \(s=1/(b+1)\), and \(d_h(j)=\|a_h b^j x\|=\|u_{j+h}-u_j\|\), where \(\|\,\cdot\,\|\) denotes distance to the integers. For irrational \(x\), let \(t_h(p)\) be the first \(j\ge p\) with \(d_h(j)\ge s\). At consecutive nonhits the nearest integers for \(a_h b^j x\) satisfy \(m_{j+1}=b m_j\), since the integer difference has absolute value less than \((b+1)s=1\). Thus \(d_h(p+r)=b^r d_h(p)\) while the whole segment is a nonhit and an infinite segment is impossible. At the transition, \(d_h(t)\le b\,d_h(t-1)\). Consequently

\[
 s b^{-(t_h(p)-p)}\le d_h(p)<b s b^{-(t_h(p)-p)},\qquad
 t_h(p)=p+\left\lceil\log_b(s/d_h(p))\right\rceil.
\tag{2}
\]

For \(t_h(p)=p\) the upper inequality follows from \(d_h(p)\le1/2<bs\). Formula (2) includes equality at the hit threshold.

**Comparison of lag menus.** Every lag-\(h\) hit at \(j\) is followed by a lag-one hit in \([j,j+h]\). Otherwise \(d_1(j)<s b^{-h}\) by propagation through \(j+h\), while \(d_h(j)\le(1+b+\cdots+b^{h-1})d_1(j)<s\). For the first hit \(t_{\mathcal H}\) of any finite menu containing lag one and having maximum \(H\), this gives

\[
 t_1(p)-H\le t_{\mathcal H}(p)\le t_1(p).
\tag{3}
\]

In particular fixed extra lags can move the first hit only a bounded distance. There are infinitely many hits, so \(\liminf t_{\mathcal H}(p)/p=1\). The upper limit is the relevant quantity. Its value for \(e\) is **Open**. The certified inequalities here bound it by 2.

**Finite packing theorem.** For a half-open circular arc \(I\) of length \(\ell\), write \(M(I)\) for the number of sample indices outside \(I\). Taking complementary arcs for negative excess gives \(NG_N=\inf_I(N\ell+M(I))\). Assume every hit \((h,t)\) in a chosen set has \(1\le h\le H<N\) and \(t+h<N\). If \(I\) contains some pair \(u_m,u_{m+h}\), then for every \(u_j\in I\) the circle triangle inequality gives \(d_h(j)\le \ell+a_h\ell=b^h\ell\). Also \(d_h(j)\ge s b^{-(t-j)}\) for \(0\le j\le t\). Therefore every such \(j\) with \(b^{h+t-j}\ell<s\) lies outside \(I\). If any used lag has no pair in \(I\), each of its \(N-h\) edges meets the outside and an outside vertex meets at most two edges of that lag. Writing \(B(\ell)\) for the union of the certified predecessor indices over the chosen hits, one always has

\[
 M(I)\ \ge\ \min\!\left(\lceil(N-H)/2\rceil,\ |B(\ell)|\right).
\tag{4}
\]

The union avoids multiple counting even when hit times coincide. In particular below \(\ell=s b^{-k}\) a lag-\(h\) hit certifies the last \(k-h+1\) indices through \(t\), clipped at zero, for \(k\ge h\). For each band \([s b^{-(k+1)},s b^{-k})\) use (4) plus the arc cost at its lower endpoint. An independent bound applies to any family of pairwise disjoint pairs with distance at least \(u\) when \(\ell<u\). Such pairs each contribute an outside index, including pairs whose lags differ. These two finite bounds require only the specified orbit prefix.

## 2. The second-order optimization

**Paper proof.** In any fixed base, suppose \(t_1(p)\le\lambda p+A\log(2p)\) for all \(p\ge1\), where \(\lambda>1\) and \(A\ge0\) are fixed. Let \(C=1/(\log b\,\log\lambda)\). Then

\[
 NG_N(x;b)\ge C(X^2-2X\log X)-O(X).
\tag{5}
\]

For each \(K\ge1\), put \(p_0=K\), \(t_i=t_1(p_i)\), and \(p_{i+1}=t_i+K\). These hits give disjoint length-\(K\) predecessor blocks and each block is certified by (4) for \(\ell<s b^{-K}\). A crude recurrence \(p_{i+1}\le Dp_i\) holds for some constant \(D\), since \(K\le p_i\) and \(\log(2p_i)=O(p_i)\). Unroll the sharper recurrence and use \(\log(2p_i)\le\log(2K)+i\log D\). The weighted geometric sums give

\[
 p_i\le \lambda^i\left(\frac{\lambda K}{\lambda-1}+O(\log(2K))\right)
\quad\text{uniformly in }i,K.
\tag{6}
\]

Thus at least \((X-\log K)/\log\lambda-O(1)\) blocks fit for \(K\asymp X\), with each hit \(t_i+1<N\). Arcs without a lag-one pair cost at least \((N-1)/2\). Arcs of length at least \(A_0X^2/N\), with \(A_0>C\), already cost \(A_0X^2\). For \(\ell<1/N\) take \(K=\lfloor\log_b(sN)\rfloor-1\). The blocks alone give \(C(X^2-X\log X)-O(X)\).

For the remaining lengths set \(y=N\ell\) and \(K=\lfloor\log_b(s/\ell)\rfloor-1\). Uniformly for \(1\le y\le A_0 X^2\), one has \(K=(X-\log y)/\log b+O(1)\) and \(\log K=\log X+O(1)\). The arc cost plus outside count is at least

\[
 C(X^2-X\log X)+y-CX\log y-O(X).
\]

The global minimum of \(y-CX\log y\) over \(y>0\) occurs at \(y=CX\) and is \(-CX\log X+O(X)\). Taking the infimum gives (5). Each of the block width and the number of usable late blocks contributes one copy of \(-CX\log X\).

**External input, all denominators.** Davis's Theorem 1 gives \(q\|qe\|\ge(\tfrac12-o(1))\log\log q/\log q\) for every sufficiently large integer \(q\), with the asymptotic coefficient attained on an unrestricted subsequence. For fixed \(h\), substitute \(q=a_h b^p\) and apply (2). There exists a real sequence \(\epsilon_p\to0\) with

\[
 t_h(p)\le 2p+\left\lceil
   \log_b p-\log_b\log p+\log_b(2a_hs\log b)+\epsilon_p
 \right\rceil .
\tag{7}
\]

Here \(p\) is the shift index. If the variable is instead \(q\), the additional term is \(\log_b\log q-\log_b\log\log q+O(1)\). The sign in (7) is positive relative to a uniform exponent-two floor. In (6) at \(\lambda=2\) its contribution is \(O(\log K)\) to the factor \(2K+O(\log K)\). This changes the real-valued block count before rounding by \(O(\log K/K)\) and the resulting rounded packing bound by \(O(K)=O(X)\). It gives (1) directly in every base, with zero gain in the coefficient of \(X\log X\) relative to a constant-error doubling bound. The controls below bound what follows from this waiting envelope alone. [Davis, Theorem 1 and equation (3)](https://doi.org/10.1017/S1446788700021480)

**Paper proof using the inherited cofactor floors.** If \(\liminf_{p\to\infty}(a_h b^p)d_h(p)>a_h s b^c\) for an integer \(c\ge0\), nonhits through \(2p-c\) contradict (2). Thus eventually \(t_h(p)\le2p-c\). The ternary floors \(35/2,7/2,16\) for \(a_h=2,8,26\) give \(c=3,0,0\), respectively. The coprime-numerator \(53/2\) at \(26\cdot3^p\) gives \(c=1\) at starts with that coprimality. In base two, \(353/2\) unsigned and \(359/2\) for positive signed residuals both give \(c=9\) at lag one. For cofactors three and seven, (7) applies individually and (3) compares their joint menu with lag one. The dyadic floor also transfers whenever the nearest numerator at an odd cofactor \(a\) is a multiple of \(a\). In that case the signed residual is multiplied by \(a\) and the scaled error by \(a^2\).

With \(K\) large enough for an affine bound \(t_h(p)\le2p-c\) and the predecessor test for lag \(h\), the first \(J\) blocks fit whenever \((2K-c)(2^J-1)+h<N\). This follows by unrolling \(p_{i+1}\le2p_i+K-c\). The finite condition can differ from the \(c=0\) condition while leaving both coefficients in (5) unchanged. Under the two-symbol hypothesis, the ternary mixed period-two and period-three caps save \(\tfrac12\log_3(p/\log p)-O(1)\) and a bounded number of shifts, respectively, at starts near the corresponding mixed centers. Indeed nonhits give agreement through \(t_h(p)-p-O(1)\) digits by (2) and the fixed rational separation from ternary cylinder boundaries. The pure centers are shared by all three lags, and (3) applies there as well. [Ternary signed floors](../phase55/w2-ex-e-exchange-astra.md#3-signed-floors-at-ternary-and-dyadic-denominators) · [Wave I mixed-period hypotheses](w1-euler-shortruns-astra.md#2-three-digits-near-a-mixed-repetition)

## 3. The sparse controls

**Paper proof, isolated spikes.** Suppose the one digits of \(x\) in base \(b\) have positions \(\nu_j\asymp\lambda^j\), \(\lambda>1\), and \(\nu_{j+1}\le\lambda\nu_j+O(1)\), with all other digits zero. At \(\nu_{j+1}-1\), the phase is \(1/b+o(1)\) and the lag-one displacement tends to \(1/b>s\). Therefore \(t_1(p)\le\lambda p+O(1)\), uniformly for \(\nu_j\le p<\nu_{j+1}\). For the upper bound take \(K=\lfloor(X-\log X)/\log b\rfloor\) and use the arc \([0,2b^{-K})\). Any row whose next \(K\) digits are zero lies in the arc. The windows of rows spoiled by spikes \(\nu_j\le K\) have total union size at most \(K\). The other spoiled rows number at most \(K\) times

\[
 \#\{j:K<\nu_j\le N+K\}=\frac{X-\log K}{\log\lambda}+O(1).
\]

This arc costs \(O(X)\) in length after multiplication by \(N\). With (5) it gives

\[
 NG_N(x;b)=\frac{X^2-2X\log X}{\log b\,\log\lambda}+O(X).
\tag{8}
\]

In particular the isolated \(3^j\) spikes have \(\mu=3\) by the Wave I proof and are quantitatively separated from \(e\) by the leading discrepancy coefficient. For \(\nu_j=\lfloor c^j\rfloor\), \(c>2\), discarding any initial duplicates, (8) gives \(1/(\log b\,\log c)\) as the leading coefficient. Their irrationality exponent is \(c\) by the lacunary exponent theorem for eventual ratios at least two. Even as \(c\downarrow2\), each fixed \(c>2\) fails the Euler leading bound and the pure-run cap. For \(\nu_j=2^j\) the coefficient is critical and \(\mu=2\), but at \(p=2^j\) in base three the scaled errors at \(q=3^p\) and \(2\cdot3^p\) tend to 1 and 4. These fall below the corresponding Euler floors. [Wave I exponent-three proof](w1-allbase-discrepancy-astra.md#3-named-constants-and-exact-sharpness-example) · [Becher, Bugeaud and Slaman, §2, first proof](https://irma.math.unistra.fr/~bugeaud/travaux/ie.pdf#page=6)

**Paper proof, guarded critical control.** Define

\[
 \nu_j=2^j+8j+24\quad(j\ge0),\qquad x_*=\sum_{j\ge0}3^{-\nu_j}.
\]

Here \(\nu_{j+1}=2\nu_j-(8j+16)\). From any shift \(p\) with \(\nu_j\le p<\nu_{j+1}\), the residual zero run has length at most \(\nu_{j+1}-p-1\). Its deficit relative to \(p\) is at least \(8j+17\). The ones are isolated. For any fixed mixed period \(r\), successive spikes are eventually farther apart than \(2r\), so a mixed match of length \(2r\) is impossible. This gives all the mixed caps for \(r=2,3,4\), and every interrupted test with a first block of length tending to infinity has an impossible antecedent. The long pure runs also lie outside the small-deficit ranges of the Phase 55 sparsity and logarithmic return tests. Both symbols recur, the increasing gaps imply irrationality, and digit 2 is absent.

For each positive integer \(a\) one has \((a3^p)\|a3^p x_*\|\to\infty\). Absorb any factor of 3 in \(a\) into \(p\), so \(3\nmid a\). Put \(g=\nu_{j+1}-p\). The phase equals \(3^{-g}(1+o(1))\) uniformly for \(\nu_j\le p<\nu_{j+1}\). For bounded \(g\), the limiting phases \(3^{-g}\) are separated from the grid \(a^{-1}\mathbb Z\). For \(g\) above a sufficiently large fixed threshold the nearest integer to the multiplied phase is zero, and the scaled error is at least \(a^2 3^{2p-\nu_{j+1}}\ge a^2 3^{8j+16}\). The same control realizes (8) with \(b=3,\lambda=2\). For every fixed menu containing lag one, \(t_{\mathcal H}(\nu_j)=\nu_{j+1}+O_{\mathcal H}(1)\) by (3) and (2), so the upper limit of the actual waiting ratios is 2. These are genuine radix orbits with overlapping lag hits.

**External input, exponent of the guarded control.** Apply Ruiyi Zhang's preprint, Theorem 1, with base 3 and rational weights \(\lambda_j=3^{-8j-24}\). Their logarithmic heights are \(O(j)=o(2^j)\). This gives \(\mu(x_*)=2\). Formula (8) for this control and all its run and cofactor properties have elementary proofs above. A second control, \(3^{-A}\sum_{j\ge0}3^{-2^j}\) with integer \(A\ge16\), attains (8) while satisfying a uniform positive bound \(q\|qx\|\gg1\) (and hence Davis's all-denominator lower inequality), since Shallit proves bounded partial quotients for the unscaled series at base 3 and rational scaling preserves a uniform positive constant; the fixed shift makes the pure-run deficit \(A+1\) at actual spike starts (it does not inherit the specific numerical cofactor floors \(35/2, 7/2, 16, 53/2, 353/2, 359/2\); repaired per `R2-Ex-DiscEuler-Grok` M-1). The stronger Phase 55 growing-deficit sparsity test distinguishes this fixed-shift example. [Zhang, Theorem 1 and its moving-tail proof](https://rz.edu.pl/html/binary-lacunary-irrationality-exponent/) · [Shallit, Simple Continued Fractions for Some Irrational Numbers](https://cs.uwaterloo.ca/~shallit/Papers/scf.pdf) · [Phase 55 growing-deficit sparsity](../phase55/w2-ex-e-exchange-astra.md#2-growing-deficits-cofactor-changes-and-displacement)

**Paper proof, the actual Wave I control with alternating fillers.** This word has pure runs of length \(n_j-2j\) after \(n_j=3^j\), and alternating gaps of length \(n_j+2j\). Let \(\alpha_N\) be the fraction of the first \(N\) digits in the gaps. Before the \(j\)-th pure run the previous gaps have total length \(n_j/2+O(j^2)\). It follows that \(\liminf\alpha_N=1/4\), \(\limsup\alpha_N=1/2\), and \(\alpha_N\) stays within \(o(1)\) of that interval. For fixed \(k\), all but \(O(k\log N)\) of the orbit rows agree in their first \(k\) digits with the pure center or one of the alternating centers. The alternating phases have counts differing by \(O(\log N)\). Moving the good rows to these centers changes the extreme discrepancy by at most \(O(3^{-k}+k\log N/N)\), by expanding any arc by \(O(3^{-k})\) at its endpoints in both comparisons. Taking \(k\to\infty\) after \(N\to\infty\) reduces the calculation to the three atoms with weights \(1-\alpha_N,\alpha_N/2,\alpha_N/2\).

For alphabets \(01\) and \(12\) the center distances, up to reflection, are those of \(0,1/8,3/8\), with the anchor of weight \(1-\alpha_N\) at zero. Among arcs containing the anchor, the possible minima are \(\alpha_N\), \(1/8+\alpha_N/2\) and \(3/8\) in the limit as the endpoints approach the centers. An arc omitting it costs at least \(1-\alpha_N\). For alphabet \(02\) the centers are \(0,1/4,3/4\) with anchor zero on the circle, and the three candidate costs containing the anchor are \(\alpha_N\), \(1/4+\alpha_N/2\) and \(1/2\). Hence the filled-gap word \(x_{\rm fill}\) satisfies

\[
 NG_N(x_{\rm fill};3)=
 \begin{cases}
 N(1/8+\alpha_N/2)+o(N), & 01,\ 12,\\
 N\alpha_N+o(N), & 02.
 \end{cases}
\tag{9}
\]

The Euler leading lower bound is compatible with this linear gap. The exponent and exact discrepancy coefficient of the isolated spike series therefore apply to a different word. The following bound also separates the exponents.

**Paper proof, \(2\le\mu(x_{\rm fill})\le8/3\).** A rational affine change reduces to pure zeros and alternating gaps beginning and ending in 1. Put \(m_j=2n_j-2j\), \(t=3^{n_j}\), \(c=3^{2j+1}\). Let \(Z_j\) be the digit truncation at \(n_j\), and \(A_j\) the truncation at \(m_{j-1}\) continued by \(10\) periodically. The exact contribution of a gap \((m_j,n_{j+1}]\) is \((3\cdot3^{-m_j}-3^{-n_{j+1}})/8\). Consequently

\[
 x_{\rm fill}=Z_j+\frac{c}{8t^2}-\frac1{8t^3}+O(t^{-6+o(1)}),
 \qquad A_j=Z_j+\frac1{8t}.
\]

Use the three rational approximants \(Z_j,\ A_j-1/(8(t+c)),\ Z_j+c^2/(8t(ct+1))\). Write \(Q\) for their reduced positive denominators. Respectively, \(\log_3 Q=(a+o(1))n_j\) and \(-\log_3|Qx_{\rm fill}-P|=(v+o(1))n_j\), with pairs \((a,v)=(1,1),(5/3,4/3),(2,2)\). Indeed their errors in real value have first terms \(c/(8t^2)\), \((c^2-1)/(8t^3)\), and \(-1/(8ct^4)\). The denominator of \(Z_j\) is \(t\) since the final digit is 1. For the middle approximant the reduced 3-part of \(A_j\) is \(3^{m_{j-1}-1}\) since its repeating center is \(3/8\) and the prefix integer is divisible by 9. The correction has smaller 3-part, and every odd prime power of \((t+c)/c\) stays in its denominator because \(A_j\) has no such prime factors in its denominator. For the last approximant the 3-part is \(t\), since \(c^2\) is divisible by 3 while the numerator of \(Z_j\) is a unit. Every odd prime power of \(ct+1\) stays. The powers of 2 change the logarithms by \(O(1)\), since \(t+c\) and \(ct+1\) are powers of 3 times \(3^d+1\), with \(v_2(3^d+1)\le2\).

Given a large denominator \(q\), choose the first row for which \(q|Qx_{\rm fill}-P|\le1/2\). The consecutive scales \(v n_j\) are \(n_j,(4/3)n_j,2n_j,3n_j,\ldots\). The largest ratio of the selected row's \(a n_j\) to the preceding row's \(v n_j\) is \(5/3\), so \(Q\le q^{5/3+o(1)}\). If \(p/q\ne P/Q\), the rational determinant gives \(|x_{\rm fill}-p/q|\ge1/(2qQ)\). In the equality case the real errors of the three rows are \(Q^{-2+o(1)},Q^{-9/5+o(1)},Q^{-2+o(1)}\), respectively, and \(q\ge Q\). This proves the upper bound. The lower bound follows from irrationality and Dirichlet. The exact value of \(\mu(x_{\rm fill})\) is **Open** in this lane.

## 4. A narrowed arithmetic question

**Paper proof.** Fix \(0<\delta<1\), put \(a=b-1\), and consider the set of shifts up to \(Y\) at which

\[
 a b^p\|a b^p e\|<a b s\,b^{\delta p}.
\tag{10}
\]

If its cardinality is \(o(\log Y)\), the coefficient in the leading lower bound rises to \(1/(\log b\,\log(2-\delta))\). It is enough to bound this cardinality along the greedy starts below, with the same \(o(\log Y)\) error. To see this, set \(K=\lfloor\log_b(sN/X^3)\rfloor-1\), start at \(p_0=\lceil X^2\rceil\), and restart with \(p_{i+1}=t_1(p_i)+K\) until reaching \(N-1\). Off (10), (2) gives \(t_1(p_i)\le(2-\delta)p_i\). As \(K/p_i=o(1)\) uniformly, those starts contribute at most \(\log(2-\delta)+o(1)\) each to the telescoping log of the growth of the starts. By (7) every other start contributes at most \(\log 2+o(1)\). If \(J\) is the number of jumps, the total log growth is at least \(X-O(\log X)\). Therefore \(J\ge(1-o(1))X/\log(2-\delta)\). At most the last hit falls outside the required prefix. Use (4) for arcs of length at most \(X^3/N\), and the arc length cost for larger arcs. This proves the implication. The analogous bound for each ratio \(1+\varepsilon\) would imply \(NG_N/X^2\to+\infty\).

**Open.** By (2), (10) implies \(t_1(p)>(2-\delta)p-1\). In base three, lag-one nonhits starting at \(p\) give a pure run of at least \(t_1(p)-p\) digits. The error from its center is less than \(3^{-(t_1(p)-p)}\cdot3/8\) by (2). The middle center has margin \(3^{-(t_1(p)-p)}/2\) and each endpoint has margin \(3^{-(t_1(p)-p)}\) on its own side. Tracing a run back to its actual start decreases its deficit by twice the number of added digits. Greedy starts counted in (10) belong to distinct runs, since a lag-one hit cannot have two pure digits remaining (\(d_1\le2/9<s\)) and \(K\ge2\) eventually. A sufficient ternary replacement is therefore a sublogarithmic count of the corresponding nearly maximal actual runs. The Phase 55 row count controls a deficit cutoff proportional to \(\log\log p\). At the guarded spikes the scaled error is of order \(3^{8j+16}\), below the threshold in (10) for every fixed \(\delta>0\) at a logarithmic number of shifts. A count at that larger threshold, or another source of shorter waits for \(e\), is the unresolved arithmetic step. [Phase 55 row count](../phase55/w2-ex-e-exchange-astra.md#2-growing-deficits-cofactor-changes-and-displacement)

## 5. Lean 4 specification for Wave III

The following is a proposed theorem statement, with names in the namespaces opened by the Phase 55 displacement file. The proof of (4) gives the implementation. The existing lagged-average lemma and the new union bound use the same half-open arc convention.

~~~lean
theorem radixArc_misses_ge_hitUnion
    (b N H : ℕ) (x α ℓ s : ℝ) (T : Finset (ℕ × ℕ))
    (hb : 2 ≤ b) (hHN : H < N) (hℓ₀ : 0 ≤ ℓ) (hℓ₁ : ℓ ≤ 1)
    (hT : ∀ ht ∈ T, 1 ≤ ht.1 ∧ ht.1 ≤ H ∧ ht.2 + ht.1 < N ∧
      s ≤ distInt (((b : ℝ)^ht.1 - 1) * (b : ℝ)^ht.2 * x)) :
    let B : Finset ℕ := by
      classical
      exact (Finset.range N).filter (fun j =>
        ∃ ht ∈ T, j ≤ ht.2 ∧ (b : ℝ)^(ht.1 + (ht.2 - j)) * ℓ < s)
    min ((N - H + 1) / 2) B.card ≤ N - arcCount (shift b x) α ℓ N
~~~

Use the in-arc distance bound specialized to a lag pair as the anchor. Apply the integer norm inequality for multiplication by \(b^{t-j}\) to each marked row. In the missing-anchor case count both endpoints of the lag edges as in the existing lagged-average proof. For a finite grid of lengths use the interval-to-arc excess lemma and the minimum over grid bands. [Phase 55 proof reuse](../../NormalityChecker/Phase55ClassicalRecurrence.lean) · [Half-open arc conventions](../../NormalityChecker/SharpTranslation.lean)

## 6. Finite replay

**Finite certificate.** The verifier classifies hits and rounds pair displacements down on a grid of step \(1/64\), for shifts \(0,\ldots,4095\) in bases 2 and 3 and lags 1–3. It uses two independently constructed enclosures of \(e\), from the factorial series and adjacent continued-fraction convergents. The hit counts in lag order are \(1354,1367,1370\) in base 2 and \(2048,2095,2053\) in base 3. The band certificate takes the better of the predecessor-union bound and a bound from explicitly matched disjoint pairs. For the eight powers of two from 32 through 4096, the menu 1–3 improves this certificate at binary \(N=32\) from 15 to \(31/2\), and at ternary \(N=64,256\) from 30 and 123 to 31 and 124 respectively. The gains come from the disjoint-pair calculation. It also checks the interval-union cardinalities by a difference-array scan, the nearby lag-one implication for in-range hits, 2,118 mixed windows of the guarded control, and four exact gap sums and 34 three-atom costs for the filled control. The printed numbers are finite lower bounds on \(NG_N\). [Exact verifier](../../scripts/phase56_w2_ex_disc_euler_sol.py)

~~~sh
python3 -I -B scripts/phase56_w2_ex_disc_euler_sol.py
python3 -I -B -O scripts/phase56_w2_ex_disc_euler_sol.py
~~~

On Hail, Linux x86_64 and CPython 3.14.4, both modes exited 0 with empty stderr and byte-identical 927-byte stdout. The archived working-tree bytes were passed via an anonymous file descriptor. The verifier's AST audit excludes floating and complex literals and constructor names, true division, and assertions.

- Verifier SHA-256 ce65ee9de61114f124d8293d4961e9e012e29f96f9bce3709b1f8085dccc64c6
- Stdout SHA-256 e4bb02b40cdf204db64d60d41d8c6f3eb7e1b36c019de8e1e68e79826c5070bd
- Stderr SHA-256 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855

The paper arguments received an adversarial self-review. The Lean signature elaborated as a temporary declaration on Hail with Lake and Lean reading stdin. Its proof remains a Wave III specification. Cross-model review is not independent human peer review.
