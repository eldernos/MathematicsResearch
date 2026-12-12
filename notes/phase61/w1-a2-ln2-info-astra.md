# Nine shifted quarter comparisons and odd-part peeling for ln 2

**Open.** Neither \(D^-(\ln 2;4)<1\) nor a native match on infinitely many packets follows here. The nine comparisons encode two integer ranks, with an exact formula for the number of matches on every row. Retaining one more part of the known Stoneham clock gives a complete discrepancy test on prefixes, including a case invisible to the entire nine-shift law. The odd-part decomposition gives a stronger arithmetic readout: keep the periodic terms, the **first pending term on each selected ray**, and one absolute Taylor prefix for the complement. The signed residual is exponentially small uniformly on the full packet. Using the smooth-denominator theorem, this certifies all nine comparisons on **every** row of every sufficiently late packet, even with a packet-dependent ray set. The clearance proof also gives base-2 restricted irrationality exponent one for \(\ln 2-S\). The distribution of the certified ranks remains open.

Track A, Route 2, starts at revision ab69fc280a9b5e9d7c2568ce1df1f2ea49f21f43. The comparator laws and discrepancy conventions come from the three Phase 60 notes. [Common logarithm prefix and control laws](../phase60/w2-ex-log-ab-astra.md) · [Label clock and translated origins](../phase60/w1-b1-log-clock-astra.md) · [Conditional entropy and local discrepancy transfer](../phase60/w1-b2-log-bias-sol.md)

## The ranks on a single row

Write \(X=\ln 2=\sum_{m\ge1}2^{-m}/m\), \(S=\sum_{h\ge1}2^{-3^h}/3^h\), and \(R=X-S\). The comparisons also apply to any total \(X\) with this \(S\). At a start \(n\) put \(i=2n\), \(g=\{4^nS\}\), \(r=\{4^nR\}\), \(u=\{4^nX\}\) and \(d(x)=\lfloor4x\rfloor\bmod4\). Braces denote fractional part and residues are least nonnegative. For each physical shift \(0\le j<9\) put \(h=4^nj\bmod9\). Its pair is \(L_{n,j}=d(3g+3h/9)\), \(C_{n,j}=d(r-h/9)\). Define

\[
 G=\lfloor36g\rfloor,\quad A=G\bmod12,\quad B=\lfloor36r\rfloor,\quad
 V=(G+B+1)\bmod36,\quad k=V\bmod12 .
\]

**Paper proof.** In shift order \(h\), the digits are

\[
 L_h=\lfloor(A+4h)/3\rfloor\bmod4,\qquad
 C_h=\lfloor(B-4h)/9\rfloor\bmod4 .
\]

Integer division proves these identities including left endpoints. The label digits at \(h=0,1,2\) determine the quotient and residue of \(A\) upon division by 3. The digit \(C_0\) fixes the block of nine containing \(B\), and the residues \(4h\bmod9\) test all positions within that block. Thus the complete normalized nine-vector and \((A,B)\) determine each other. The permutation of the physical columns must use the **same** \(4^n\bmod9\) on each row.

Write \(B-4h\equiv9c+t\bmod36\) with \(0\le t<9\). Then \(C_h=c\) and \(L_h-c\equiv\lfloor(k-1-t)/3\rfloor\bmod4\). As \(h\) varies, \(t\) runs once through \(0,\ldots,8\). Intersecting these nine integers with the three residues \(k-3,k-2,k-1\bmod12\) proves

\[
 \#\{j:L_{n,j}=C_{n,j}\}=\min(k,12-k,3). \tag{1}
\]

All nine miss precisely when \(A+B+1\equiv0\bmod12\). The native match requires \(\lfloor A/3\rfloor=\lfloor B/9\rfloor\). The fractional parts discarded in computing \(G,B\) show that \(36u\) is within 1 of \(V\) modulo 36. The signed error is in \([-1,1)\), and has absolute value strictly less than 1 for our irrational clock. Thus \(\|3u\|\ge 1/12\) forces a match somewhere, and \(\|3u\|\ge1/4\) forces three. Neither conclusion chooses the native column.

The packet \(B_q\) has \(i=q+1,q+3,\ldots,3q-1\), \(q=3^a,\ a\ge2\). The early window \(W_q\) ends at \(w=2\lfloor5q/8\rfloor\). The Phase 60 smooth-denominator deduction gives arbitrarily many \(4/17\)-separated rows on **every** sufficiently late \(W_q\). On each of those rows (1) gives \(k\ne0\) and at least two matches. The original BA-268 translate has \(V=0\) throughout every sufficiently late \(W_q\). Indeed its total phase is exponentially close to zero there. Its finite core \(2^i s_q\), \(s_q=\sum_{3^h\le q,\ h\ge1}2^{-3^h}/3^h\), has numerator a unit modulo 3 over denominator \(q\), hence stays at least \(1/(36q)\) from the rank boundaries for \(q>9\). The omitted core is exponentially small on \(W_q\). This distinguishes unbounded literal **counts** from BA-268. A fixed lower bound on their fraction is open. [Phase 60 exchange, §§2–5](../phase60/w2-ex-log-ab-astra.md)

## What the whole joint law detects

For a consecutive interval \(I\) of starts write \(M=|I|\), \(N=1+\max I\). Assume \(N\to\infty\) and \(M/N\to\rho>0\) for local limits. At any of the three radix-fixed total phases \(c=0,1/3,2/3\), a uniform clock \(g\) is paired with \(r=c-g\bmod1\). Its normalized rank law \(Q_*\) puts mass \(1/36\) at each

\[
 (a,b)=((-1-b)\bmod12,b),\qquad 0\le b<36 .
\]

Its entropy is \(\log_2 36\), with \(H(A\mid B)=0\) and \(H(B\mid A)=\log_2 3\). Each physical shift gives \(U_{\rm off}\), the uniform law on the twelve off-diagonal cells. The vector in physical order has reference law obtained by applying each of the three time permutations with weight \(1/3\).

**Paper proof using External input.** On a sequence of proportional intervals the following are equivalent.

1. The proportion of rows with \(k\ne0\) tends to zero.
2. All nine physical match proportions tend to zero.
3. The normalized rank law tends to \(Q_*\), also separately on each \(n\bmod3\) class.
4. All nine physical 16-cell laws tend to \(U_{\rm off}\).

Equation (1) and the union bound give \(1\Leftrightarrow2\). The implications \(3\Rightarrow4\Rightarrow2\) follow by projection. For \(1\Rightarrow3\), take a weak limit of empirical laws of \((g,u,n\bmod3)\) on two circles times three residues. It is invariant under \((g,u,t)\mapsto(4g,4u,t+1)\), since only two endpoints enter the invariance error. Condition 1 puts its support in \(\|3u\|\le1/12\). An orbit confined to this closed set has \(3u=0\bmod1\), by repeated multiplication of the centered lift by four without wrapping. Invariance gives confinement almost surely at all times.

The marginal of \(g\) on each time class is Haar by base-64 normality of \(S\), followed by differencing prefixes on a proportional interval. For each fixed \(u=c\) and time class the submeasure in \(g\) is dominated by Haar and invariant under multiplication by 64. Its density has Fourier coefficients tending to zero, and invariance identifies coefficient \(m\) with coefficient \(64^t m\) for every \(t\). It is a constant multiple of Haar. The rank boundaries have zero mass on each component, and every component gives \(Q_*\). This proves 3, including mixtures of several fixed phases. Stoneham normality is the external leaf. [Bailey and Borwein, *Nonnormality of Stoneham constants*, May 30, 2012, §2, Theorem 1 with \(b=2,c=3\)](https://www.davidhbailey.com/dhbpapers/nonnormality.pdf#page=4)

**Conditional.** A persistent TV deviation of the full rank law or of a single physical table therefore forces a positive match proportion at *some fixed shift* on a further subsequence. This includes a persistent entropy deficit at the native shift. The native column can still have zero matches. If \(k\ne0\) on fraction \(\gamma\), some column has match proportion at least \(\gamma/9\). The implication from vanishing matches to the full reference law uses the dynamics and a normal clock.

**Paper proof (using Stoneham normality External input for the $Q_*$/$U_{\rm off}$ limits), information lost by all nine comparisons.** Let a fixed total \(X_*\) have base-4 expansion obtained by concatenating \(0^t1^t\) for \(t=1,2,\ldots\). Keep \(S\) and put \(R_*=X_*-S\). Time in each digit tends to \(1/2\). For each fixed lookahead \(h\), only \(O(h\sqrt N)\) starts in the first \(N\) are within \(h\) positions of a change. All others have total phase within \(4^{-h}\) of 0 or \(1/3\). The limiting total measure is \((\delta_0+\delta_{1/3})/2\), also on proportional intervals. The invariant-submeasure proof gives \(Q_*\) and all nine \(U_{\rm off}\) limits. Yet \(D_N(X_*;4)\to2/3\). An arc covering both small neighborhoods can have length approaching \(1/3\); arcs meeting at most one carry at most \(1/2+o(1)\), and arcs meeting both have length at least \(1/3-o(1)\) as the neighborhoods shrink. Complements handle either sign of discrepancy. This example and \(X=0\), which has \(D_N=1\), agree even in their limiting rank law.

**Paper proof (using Stoneham normality External input), a complete prefix test retaining the clock lift.** Put \(f_I(t)=\Pr_I(V=t)\). Then

\[
 D^-(X;4)<1\quad\Longleftrightarrow\quad
 \limsup_{N\to\infty}\bigl(1-\max_{t\in\{0,12,24\}}f_{[0,N)}(t)\bigr)>0 . \tag{2}
\]

If \(D_N\to1\), every weak limit of prefix total measures is a point mass. Near-extremizing arcs have length and excluded fraction tending to zero, and their centers have a convergent subsequence. Invariance makes the point a fixed \(c\). The clock marginal is Haar, so the rank boundaries have zero limiting mass and \(V=36c\) almost surely in that limit. Conversely, if the limsup in (2) vanishes, pass along any convergent subsequence to a constant maximizing \(t\). The limit total is supported within \(1/36\) of \(c=t/36\). Invariance and expansion on this closed tube force \(\delta_c\). Arbitrarily short neighborhoods of \(c\) now give \(D_N\to1\). The extra observable is just the three-valued \(\lfloor G/12\rfloor\), already available from the literal Stoneham clock. Necessity in (2) concerns prefixes.

There is also a quantitative local implication. Take a near-optimal arc of length \(\ell\) excluding \(Nv\) starts, with cost \(\ell+v\) approaching \(1-D_N\). At cost \(<1/4\) the arc contains a consecutive pair for large \(N\). Its lifts \(x,y\) give a fixed \(c=(4x-y)/3\bmod1\) whose hull with the lifted arc has length at most \(4\ell/3\). Moving \(c-g\) to \(u-g\) can cross any of 36 rank boundaries. The uniform clock bounds the swept fraction by \(48\ell+o(1)\), in addition to the exceptional \(Nv/M\). Thus a persistent rank TV deviation from \(Q_*\), or a persistent \(1-\max_t f_I(t)\) with \(t=0,12,24\), of size \(\sigma\) gives \(D^-\le1-\sigma/\max(48,1/\rho)\). Four quarter boundaries give the stronger denominator \(\max(16/3,1/\rho)\) for a single 16-cell table. Costs at least \(1/4\) already suffice for these bounds. [Phase 60 exchange, §4](../phase60/w2-ex-log-ab-astra.md)

## Entropy, singular relative entropy and collision tests

**Paper proof.** Fix a shift. Let \(P\) be its empirical \(4\times4\) law in label-row order, \(p=\sum_l P_{ll}\), and \(h_2\) binary entropy in bits. Splitting according to the match flag gives

\[
 H(C\mid L)\le h_2(p)+(1-p)\log_2 3,\qquad
 K=\sum_l P_L(l)\sum_c P(c\mid l)^2\ \ge\ p^2+(1-p)^2/3 . \tag{3}
\]

Null rows contribute zero. For the collision bound apply Cauchy–Schwarz to the three misses within each row and Jensen to the row match probabilities. Both bounds are sharp simultaneously by dividing the miss mass equally and using the same match probability in every row. A surplus \(H(C\mid L)\ge\log_2 3+\eta\) forces a positive match proportion at **that shift**, bounded below by the inverse of the first bound on its increasing branch up to \(p=1/4\). Also \(K<1/3\) gives \(p\ge(1-\sqrt{12K-3})/4\). A deficit of \(H(C\mid L)\) or \(H(L\mid C)\) allows \(p=0\). A surplus is sufficient for hits; hits can also occur at low entropy.

A fixed deviation in **either direction** from either conditional entropy's reference \(\log_2 3\), from mutual information's reference \(2-\log_2 3\), or from the joint entropy's reference \(\log_2 12\) gives positive TV separation by finite-alphabet continuity. The same holds for \(K\) around \(1/3\), since a row term tends to zero with its row mass. For the rank law the joint entropy reference is \(\log_2 36\). Each yields a discrepancy implication on proportional windows. Equality of a scalar functional with its reference is generally inconclusive.

The direction of the mutual-information test matters for native hits. On proportional windows the label is asymptotically uniform (via Stoneham normality `External input`), so \(I(C;L)\le 2-\log_2 3-\eta\) eventually gives \(H(L\mid C)\ge\log_2 3+\eta/2\). Interchanging \(L,C\) in (3) then forces a matching fraction at that very shift. Likewise \(H(L,C)>\log_2 12\) forces a match since \(H(L)\le2\). A strict surplus on windows with unbounded starting indices (e.g., packet windows \(W_q\) or \(B_q\)) suffices for recurrence even if the surplus tends to zero. A discrepancy gap needs a fixed margin. As a check on equality cases, cyclically relabeling the remainder digit of \(U_{\rm off}\) by one preserves both entropies and mutual information while giving a diagonal fraction \(1/3\).

For a rational score put \(T_{\rm TV}=\operatorname{TV}(P,U_{\rm off})\), \(U=U_{\rm off}\), and \(J=\sum P_{lc}^2\). Expansion and the positive and negative parts of the centered vector give

\[
 T_{\rm TV}\ge p,\qquad
 T_{\rm TV}^2/4\le\sum(P_{lc}-U_{lc})^2=J-1/12+p/6\le 2T_{\rm TV}^2 . \tag{4}
\]

Forward \(D_{\rm KL}(P\Vert U)\) is infinite at **one** hit. Move \(1/M\) from an off-diagonal cell of \(U\) to a diagonal one with \(12\mid M\). Then \(T_{\rm TV}=1/M\). Pinsker in nats gives \(D_{\rm KL}\ge2T_{\rm TV}^2\); the infinity supplies no lower margin for TV. The Jensen–Shannon divergence in nats, with midpoint \(M_0=(P+U)/2\), obeys

\[
 T_{\rm TV}^2/2\le {\rm JS}=\tfrac12D_{\rm KL}(P\Vert M_0)+
 \tfrac12D_{\rm KL}(U\Vert M_0)\le(\ln2)T_{\rm TV}.
\]

For the lower bound group cells where the first distribution exceeds the second. The log-sum inequality reduces Pinsker to binary relative entropy, whose second derivative in its first argument is \(1/(x(1-x))\ge4\), with value and slope zero at equality. Apply this to each half. For the upper bound split each distribution into the common mass \(1-T_{\rm TV}\) and its own residual of mass \(T_{\rm TV}\). Reveal the component flag in the experiment that chooses the distribution by a fair bit. The common component conveys zero information about the bit, and the residual conveys at most \(\ln 2\).

**Paper proof using the Phase 60 control laws.** All three fixed controls miss natively on every row.

- For the fair Cantor \(4S+Y\), the native conditional increment weights are \((0,1,2,1)/4\). Thus \(H(C\mid L)=3/2\), \(K=3/8\), \(T_{\rm TV}=1/6\) in the limit. The total is normal and \(D^-=0\) almost surely.
- For \(4S+1/3\) the increment weights are \((0,2,1,0)/3\), giving entropy \(\log_2 3-2/3\), \(K=5/9\), \(T_{\rm TV}=1/3\), and \(D^-=0\).
- For \(4S+F(\{3S\})\), the digit map \(F\) sends \(0,1\) to 1 and \(2,3\) to 2. Given \(l\), the increments \(F_l,F_l+1\) are equiprobable. This gives entropy 1, \(K=1/2\), \(T_{\rm TV}=1/3\), hence a gap. Its limiting remainder-digit marginal is nonuniform.
- For the original packet-dependent BA-268 origin, \(p=T_{\rm TV}=0\), \(K=1/3\) in the early-window limit. Even the complete normalized law tends to \(Q_*\). The totals vary across packets.

The first three controls all give positive nonnative hit density, as the equivalence predicts. Knowledge that both compared components are normal also permits the couplings \(R=-S\) and \(R=3S\). Their pairs respectively miss and hit natively on every row, with uniform limiting digit marginals in both cases. Statistical independence of the phases on the sampled rows would be an additional joint hypothesis. [Phase 60 exchange, §5, including the fair product and digit-coupled proofs](../phase60/w2-ex-log-ab-astra.md)

## Periodic rays with one absolute starting value

**Paper proof.** Fix a nonempty finite set \(\mathcal D\) of positive odd parts. Exclude precisely \(m=3^h,\ h\ge1\), from all sums for \(R\). Thus the odd-part ray 3 can retain its noncore terms. Put \(s=q+1,\ e=3q-1\), and write \(m=d2^v\). A selected term stabilizes at binary shift \(b(m)=m+v\). Its subsequent phase has odd denominator \(d\). Set \(Q=\mathrm{lcm}(\mathcal D)\) and

\[
 P_i=\sum_{d\in\mathcal D,\ b(m)\le i}2^{i-b(m)}/d .
\]

Start once at \(s\). At each subsequent binary shift double the previous numerator over \(Q\) and add \(Q/d\) for each activation at that shift. Between activations its residue on even shifts is periodic under multiplication by 4 modulo the odd \(Q\). All rays use this one clock.

Let \(T>e\) be an integer precision. One lower prefix for the entire complementary part is

\[
 Z=2^{-T}\sum_{m\le T,\ d\notin\mathcal D}\lfloor 2^{T-m}/m\rfloor .
\]

The complementary phase at entry is \(2^s Z\); row \(i\) multiplies this one value by \(2^{i-s}\). Let \(m_i\) be the first selected noncore \(m\) still unactivated at \(i\), capped at \(T+1\) (use \(T+1\) if no such term occurs before the cap). With \(\widehat R_i=P_i+2^iZ\) one has

\[
 0\le 2^i R-\widehat R_i < E_i=(T+1)2^{i-T}+2^{i-m_i+1}/m_i . \tag{5}
\]

Flooring the complementary terms and bounding the tail after \(T\) gives the first budget term. Sum the geometric weights over every slot from \(m_i\) onward with denominator at least \(m_i\) for the second. Equal floors of \(36\widehat R_i\) and \(36(\widehat R_i+E_i)\) therefore certify **every** shifted decision at that start. A weaker enclosure inside just the native quarter can still certify a native hit.

For a guard \(h\ge0\) and \(T\ge e+h\), delete the rows satisfying \(m-h\le i<b(m)\) for at least one selected \(m\). On all others the second term in (5) is at most \(2^{-h}/(i+h+1)\). A contributing \(m\) lies between \(s-\lfloor\log_2(e+h)\rfloor\) and \(e+h\). For \(h=o(q)\), or \(h=\lfloor\beta q\rfloor\) with fixed \(0<\beta<1/4\), the endpoint ratio is below four eventually. Each ray has at most three contributing slots, each deleting at most \(h+\lfloor\log_2(e+h)\rfloor+1\) binary shifts. For \(h=\lfloor\log_2 q\rfloor+1,\ |\mathcal D|\le\sqrt q,\ T=e+4h+96\), the deleted proportion is \(O(q^{-1/2}\log q)\), summable over \(q=3^a\), and the remaining absolute phase error is \(O(q^{-2})\) uniformly on the full packet. A phase error determines a rank wherever the indicated interval clears its next boundary.

**Paper proof using External input, clearance through the packet endpoint.** For every fixed positive integer \(b\) and every fixed \(\lambda>0\), eventually

\[
 \min_{q\le i<3q}\operatorname{dist}(2^iR,\tfrac1b\mathbb Z)>2^{-\lambda q}. \tag{6}
\]

This covers both parities. For the ranks take \(b=36\). Put \(b_0/b\) for the nearest boundary, reduce \(\lambda\) to at most \(1/2\), and fix \(\kappa=\lambda/3,\ \epsilon=\lambda/30\). For \(i\le(3-\kappa)q\), compare \(X\) with \(s_q+b_0/(b\,2^i)\), whose denominator divides \(D=bq\,2^i\). Krisman's theorem applied with \(s=2,u=1,v=0\) in its notation and support the primes dividing \(6b\) gives

\[
 \operatorname{dist}(2^iR,\tfrac1b\mathbb Z)
 > (bq)^{-1-\epsilon}2^{-\epsilon i}-2^i(S-s_q).
\]

The first term is at least \((bq)^{-1-\epsilon}2^{-3\epsilon q}\), while \(2^i(S-s_q)<2^{1-\kappa q}/(3q)\). For \(i>(3-\kappa)q\), **include the next core term**. The rational \(s_{3q}+b_0/(b\,2^i)\) has denominator dividing \(D'=3bq\,2^{3q}\). The new lower bound is

\[
 2^i(D')^{-1-\epsilon}-2^i(S-s_{3q})
 \ \ge\ (3bq)^{-1-\epsilon}2^{-(\kappa+3\epsilon)q}
          -2^{1-6q}/(9q).
\]

Since \(3\epsilon<\kappa\) and \(\kappa+3\epsilon<\lambda\), both bounds eventually exceed \(2^{-\lambda q}\). Both smooth denominators are allowed unreduced, and \(\epsilon\) and the prime set are fixed before passing to the limit. In particular \(R\) is irrational, since a rational \(R\) would give exact equality with a rank boundary for some fixed \(b\). With \(b=1\), \(q\le i<3q\) covers every sufficiently large binary shift. For all \(\lambda>0\) and all large \(i\), \(\|2^iR\|>2^{-\lambda i}\); rounding supplies approximations of exponent one. Thus the base-2 restricted irrationality exponent of \(R\) equals one. This controls runs, while the native comparison depends on relative digits. [Krisman, pinned StatementB, lines 43–51](https://github.com/telaviv/log-base-b-irrationality-exponent/blob/7c531763a45e8d40ad13b902afd3579614e035c6/MuBLog/Statements.lean#L43-L51) · [Phase 60 formal replay provenance](../phase60/w2-ex-log-ab-astra.md)

The same proof applies to \(X-aS-t\) for any fixed rationals \(a,t\). Replace each core approximant by \(a s_\ell+t\), multiply the smooth denominator by a fixed common denominator of \(a,t\), and multiply the tail bound by \(|a|\). In particular (6) holds both for the shifted remainders \(R-j/9\) and for the native difference of phases \(R-3S=X-4S\), yielding irrationality and base-2 restricted irrationality exponent \(\mu_2(\ln 2-4S)=1\) alongside \(\mu_2(\ln 2-S)=1\) (via Krisman's pinned `StatementB` `External input`). This last conclusion excludes a rational native displacement, as realized in the one-third control. It gives no preferred side of a quarter boundary.

Fix \(\mathcal D\), take \(T=e+4h+96,\ h=\lfloor\log_2 q\rfloor+1\), and use the **adaptive** (5) on \(B_q\). Given \(\beta\in(0,1/4)\), discard for analysis the terminal \(\lceil\beta q\rceil\) binary shifts and the deletion intervals for guard \(h'=\lfloor\beta q\rfloor\). Then \(T>i+h'\) and \(m_i>i+h'\) on surviving rows even with the cap. Their adaptive budget is \(O(2^{-\beta q}/q)+O(q\,2^{-\beta q})\), strictly below (6) with \(\lambda=\beta/2\). Every such rank is certified. The upper limit of the ambiguous fraction on the full packet is \(O((1+|\mathcal D|)\beta)\), with an absolute constant independent of \(\beta\). Let \(\beta\downarrow0\). The **same prefix and adaptive enclosure certify all but \(o(q)\) rows**, without changing the prediction with \(\beta\). Arbitrary fillings on uncertified rows incur TV error \(o(1)\) on proportional packet intervals. For growing ray sets the summable deletion estimate with logarithmic guard still applies; the smooth theorem supplies no rate for growing \(|\mathcal D|\) in the last boundary argument.

**Paper proof (using Krisman `StatementB` External input for full-packet boundary clearance), one pending term per ray removes all exceptional rows.** Take \(T=4q+4h+96\). At the common entry \(s\), list the selected slots through \(T\) in each ray in increasing activation order. At row \(i\) add to \(\widehat R_i\) the exact \(2^{i-m}/m\) for the first still-unactivated slot in each list, when present. Call the sum \(\widetilde R_i\). On activation that term enters \(P_i\) and the next slot takes its place. All lists, their numerators, and the complementary \(Z\) are determined together at entry.

If the first unactivated \(m\le i\), then \(m>i-\log_2 i\), since \(m+v_2(m)>i\). This inequality also holds if \(m>i\). The second unactivated slot in the same odd-part ray is at least \(2m\), even if a core term was skipped. Consequently every omitted selected slot through \(T\) is at least \(3i/2\) for all sufficiently large \(i\). The selected slots are disjoint across rays. If \(m'_i\) is the least second pending slot over the lists, capped at \(T+1\), then

\[
 0\le 2^iR-\widetilde R_i<
 (T+1)2^{i-T}+2^{i-m'_i+1}/m'_i
 =O(q\,2^{-q}+2^{-q/2}) . \tag{7}
\]

Indeed \(m'_i\ge\min(T+1,\lceil3i/2\rceil)\); the geometric-tail bound stays valid when the cap is smaller. The implied constant is independent of the row, the number and choice of rays, and their denominator \(Q\). The error is summable even after summing over all \(q\) rows and \(q=3^a\). Apply (6) with \(b=36,\lambda=1/4\). Eventually the interval from \(\widetilde R_i\) to its upper endpoint in (7) contains **no** rank boundary on **any** row. This proves the full-packet equality of the predicted and literal nine-vectors. Unlike the \(o(q)\) transfer, it also preserves a single native hit. Its threshold is ineffective. It does not presuppose equidistribution of any remainder.

**Where the attack stops.** The unwrapped complementary prefix \(Z\) fixes the relative phase of every periodic term at all starts. On a BA-268 translated origin one can keep the activations, periodic terms, first pending terms and tails and shift the complement by \(\Delta\), adding \(2^i\Delta\) throughout the packet. The literal unadjusted \(Z\) rejects that lift. Clearance, periodicity, high marginal entropy and in-packet increments alone survive the adverse comparison. After (7) the missing implication is purely a sample-count estimate for the literal \(\lfloor36\widetilde R_i\rfloor\bmod36\) relative to \(G\). A single native visit on unbounded packets suffices for recurrence. A fixed information margin needs control of proportions.

## Exact finite certificate and Wave II handoff

**Finite certificate.** The standalone [verifier](../../scripts/phase61_w1_a2_ln2_astra.py) audits its own AST and rejection fixtures, reconstructs \(X\) from a dyadically floored \(2\operatorname{atanh}(1/3)\) series and \(S\) from its sparse series, then independently encloses (5) from the binary Taylor series. At precision \(2^{-T}\) each term of the first logarithm sum loses less than one integer unit and the scaled geometric tail after the stopping test is less than one. The verifier exhausts \(12\cdot36\) rank pairs in all three time orders, including left endpoints, and checks the three lifted reference laws. It checks (3), (4), Pinsker and Jensen–Shannon bounds with rational log enclosures or integer entropy comparisons. For counts \(m_{lc}\), row totals \(m_l\), and sample size \(M\), the conditional entropy sign compares \(\prod m_l^{m_l}\) with \(3^M\prod m_{lc}^{m_{lc}}\), with \(0^0=1\).

All 108 printed 16-cell tables, nine shifts on both windows for six packets through \(q=2187\), match an independent digest derived from the sealed Phase 60 rows. The 3,276 full-packet rows include the early samples. The script needs no external file at runtime beyond its own source. [Sealed row data](../phase60/manifests/p60-ln2-same-rows-results.json)

For \(W_{2187}\), 18 of 273 rows miss at all nine shifts. Exactly 47, 42 and 166 rows have one, two and three matches respectively. The native table in label-row order is

~~~
16 17 20 14
12 24 17 13
20 14 16 16
22 18 22 12
~~~

Here \(p=T_{\rm TV}=68/273\), \(K=1938052/7444437\), \(H(C\mid L)>\log_2 3\), and \(I(C;L)<2-\log_2 3\). The lifted counts at \(V=0,12,24\) are \(5,10,3\). The original protected CRT origins at \(q=243,729,2187\) have \(V=0\) on every tested early row. The fair-Cantor test uses its proved limiting probability table, and the B2 digit-coupled test uses its different conditional law.

For the literal full \(B_{2187}\), the fixed ray set \(\{1,5,7\}\) leaves 13 adaptive rank ambiguities under (5) and certifies 556 native hits. Taking all 23 positive odd parts through \(\lfloor\sqrt{2187}\rfloor\) leaves 56 ambiguities and certifies 545 native hits. The fixed logarithmic guard deletes 45 and 374 rows respectively, with zero further ambiguous ranks on the survivors. Including the first pending term under (7) settles **every one of the 3,276 distinct full-packet rows for both ray choices**. In increasing packet order their native counts are \(2,12,24,56,192,558\). The two peeling tests share the same entry, precision \(T=4q+4h+96\) and literal complementary prefix for each ray choice.

From the repository root run

~~~sh
python3 -I -B scripts/phase61_w1_a2_ln2_astra.py
python3 -I -B -O scripts/phase61_w1_a2_ln2_astra.py
~~~

Hail Linux x86-64, CPython 3.14.4, ran the identical 15,311-byte source through an anonymous descriptor in both modes. Windows CPython 3.13.13 also ran both modes. All four exited 0 with empty stderr and byte-identical stdout (14,655 bytes). Source SHA-256 was d25b4e6ee671ace40a76bfedc86c9bd9539406fda2b579b531a178b1b012f2e1, stdout c2141ddc71fc435553a6337759bf381435dfcc9270dc8a1fe4bda0ef590dad13. The table-only digest is 174ce9fedeaaa7f4777e8ddaa268c1b533da0fc322e15ec733490ea598cc6b12 in \(q,W_q/B_q,j,L,C\) order.

**Wave II Handoff.**

- **W1-A1.** Test independently obtained placements against the native quotient condition after (1). Carry \(G,P_i,2^iZ\) and the first pending numerator of each ray on the same start. By (6)–(7), every sufficiently late placement has the exact rank of \(\widetilde R_i\), including the packet endpoint. On unbounded packets one native visit proves recurrence. A stable fractional excess in one cell, \(K\le1/3-\eta\) for fixed \(\eta>0\), or a positive rank-defect density on proportional windows gives a discrepancy gap. The last condition can select a nonnative shift.
- **W1-H.** Preserve \(G,B,n\bmod3\), including zero-hit rows, and the absolute prefix, activation set and adaptive rank bounds when testing peeled predictions. Formula (1) checks the physical match masks row by row. Count \(V=0,12,24\) separately on prefixes as well as packets. For the same full nine-shift limiting law these counts distinguish concentration at one fixed point from time spent near several. Finite counts, entropy signs, or a nonzero KL flag supply no benchmark update.

The implications and adversarial arguments are **Paper proof** with author self-review. Stoneham normality and the smooth-denominator theorem are **External input**, the latter used for the literal asymptotic clearance and the inherited separated-row count. Discrepancy conclusions requiring an unproved positive margin are **Conditional**. Replay results are **Finite certificate**. The absolute-phase distribution estimate and native recurrence remain **Open**. Cross-model review does not constitute independent human peer review.
