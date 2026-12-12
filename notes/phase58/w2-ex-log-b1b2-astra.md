# A surviving numerator and two possible packet words for ln 2

Phase 58, Wave II, B1–B2 exchange. Working tree at base \(\mathtt{cfe6a7ed4c0e967e710e0cd3be28db5c11006695}\).

**Paper proof.** Fix a B1 removal window \(W_q=\{n:q<2n\le5q/4\}\). One rational coprime logarithm head gives two possible words for the *whole* genuine packet. If their digits agree on \(W_q\), they give every literal match there exactly. If they disagree anywhere on \(W_q\), the genuine packet contains at least \(7q/32-O(\sqrt q\log^2(2q))\) matches. Both alternatives can be recognized using integers. The simpler test which just drops the removed rays has its own dichotomy. A single actual restoration crossing on \(W_q\) gives at least \(15q/1184-O(\sqrt q\log^2(2q))\) genuine packet matches. Neither dichotomy proves that a packet with a match recurs.

The odd coefficient lcm on \(W_q\) is \(M_i/3\), where \(M_i\) is the odd part of \(\mathrm{lcm}(1,\ldots,i)\). The actual reduced denominator has 3-part exactly \(q/3\). Seeding this known prime-power block reduces the independent odd rounding mask to \(M_i/q\). These savings come from the core cut and the position of the window. Removing the integer ray heads preserves the entire reduced denominator and all circle residues of the original remainder.

**Best prior bound.** B2 transfers match counts with error \(O(\sqrt q\log^2(2q))\) for the restored infinite filtered orbit, and \(O(q/\sqrt{\log(2q)})\) for the short rational Taylor test. Phase 57 certified 558 genuine hits on \(B_{2187}\). The lower bound for the asymptotic literal match proportion from those results is zero. [B1, §§1–4](w1-b1-log-filter-sol.md) · [B2, (6)–(10)](w1-b2-log-surviving-astra.md) · [Phase 57 fixed anchors](../phase57/w2-ex-log-pi-astra.md)

## 1. The same rows and the actual denominator

Put \(X=\ln2=\sum_{m\ge1}2^{-m}/m\), \(S=\sum_{a\ge1}2^{-3^a}/3^a\), \(R=X-S\), and \(d(x)=[\lfloor4x\rfloor]_4\), where brackets denote least residues. For \(q=3^a\ge9\), \(B_q\) consists of the \(q\) even binary shifts \(q<i=2n<3q\). Write \(H_i=\sum_{m\le i}2^{i-m}/m\), and let \(G_i\) denote its core subsum. We use the proved label \(b_n=[\lfloor12G_i\rfloor]_4=[\lfloor12\cdot2^iS\rfloor]_4\), and \(C_n=d(2^i R)\). Write \(H_I(C)\) for the number of agreements with \(b_n\) on \(I\). On every interval of \(k\) consecutive starts in \(B_q\), the number of occurrences of each label is \(k/4+O(\sqrt q\log^2(2q))\), including intervals selected after observing the remainder. This uses the all-row stride-one estimate. [Phase 57 C1, proof of Theorem 2](../phase57/w1-c1-log2-dyadic-astra.md#3-an-incomplete-sum-estimate-for-the-labels-on-the-selected-rows)

Write \(u=2^J\) and choose \(36/5<q/u<37/5\). For each odd part \(d\) in a family \(D\), let \(s_{d,j}=d2^j+j\), \(F_d=d^{-1}\sum_{j\ge0}2^{-s_{d,j}}\), and \(Z_D=R-\sum_{d\in D}F_d\). At shift \(i\) let \(P_i,L_i\) be the scaled sums of the ray heads cut respectively at original index \(d2^j\le i\) and effective exponent \(s_{d,j}\le i\). Set \(Y_i=H_i-G_i-P_i\) and \(Y_i^0=H_i-G_i\).

The following choices each give infinitely many packets by B1's irrational rotation. On every start of the *same* \(W_q\), \(P_i=L_i=K_i\in\mathbb Z\), with each individual head integral. The next original insertion is \(10u\). Write \(g=15/148\). Then \(10u-i>gq\), and

\[
  2^iR=2^i Z_D+K_i+\eta_i,\qquad
  0<\eta_i<\sum_{d\in D}(2/d)\,2^{i-s_{d,J+k_d+1}}.
  \tag{1}
\]

- For \(D=\{5,7\}\), the offsets are zero and \(J=5\bmod12\). The last bound is \(<(24/35)2^{-gq}\).
- For \(D=\{5,7,23\}\), take \(k_{23}=-2\), \(J=221,353\bmod660\). For \(D=\{5,7,343,355\}\), take \(k_{343}=k_{355}=-6\), \(J=5\bmod2940\). All other offsets are zero.
- One further common family is \(\{5,7,23,343\}\) with those same offsets and \(J=24113,30581\bmod32340\). The full union including 355 cannot use this geometry. Indeed the 23 condition together with 5 and 7 gives \(J=41,53\bmod60\), whereas 355 requires \(J=5,297\bmod420\), both incompatible modulo 60. For the stated ratio strip and \(W_q\), an admissible fixed coefficient \(d2^{k_d}\) must lie between \( (5/8)(36/5)\) and \(37/5\) in the limit (endpoints may be included). This determines the indicated offsets uniquely. The congruences use complete eventual periods of the modular prefix recurrence, checked below. Distinct incompatible families belong to distinct packet subsequences. The 15 and 17 contiguous heads remain nonvanishing by B1.

**Paper proof.** Write \(E_i=T_i M_i=\mathrm{lcm}(1,\dots,i)\), \(T_i=2^{\lfloor\log_2 i\rfloor}\). If \(Y_i^0=v/e\) is reduced, then \(Y_i=(v-eK_i)/e\) is reduced. In particular \(E_iY_i=E_iY_i^0-E_iK_i\) *as integers*. All residues modulo divisors of \(E_i\), the B2 dyadic fraction \(\theta_i=[E_iY_i]_{T_i}/T_i\), and the designated odd coordinate \([\lfloor M_iY_i\rfloor]_{M_i}\) agree at that very start. This gives no division by 5, 7 or their product. Terms with odd parts 15, 17, 25, 35 and 49, for instance, survive every displayed family.

There is a smaller coefficient lcm. Write \(P=q/3\), \(M_0=M_i/q\). The only multiple of \(q\) through \(i\) is the removed core index \(q\). Among multiples of \(P\), precisely \(P,2P,3P\) occur, since \(i<4P\). Of these only \(2P\) survives. Consequently the surviving original indices have maximal 3-part \(P\), and \(P Y_i\) is a 3-adic unit, with residue \(2^{i-2P-1}\bmod3\). Every other odd prime has its maximal prime power through \(i\) present as an odd index for all sufficiently large packets. For primes dividing a member of the fixed set \(D\), that power eventually exceeds \(\max D\), and for the other primes its odd part is already admissible. The maximal power of two survives as well. Hence the lcm of the retained original indices is \(E'_i=E_i/3=T_i P M_0\). The denominator of the summed phase may cancel at other primes.

For \(0\le h\le a-1\), put \(L=T_i3^h\), \(M_h=M_i/3^{h+1}\), so \(E'_i=LM_h\). Compute the seed \(w_h=[E'_iY_i]_L\) by CRT. The \(T_i\) coordinate uses retained \(m\) with \(i-m<\log_2T_i\), as in B2. For \(3^h\), only multiples of \(q/3^h\) contribute, by the 3-adic valuation of each summand. This needs at most \(\lfloor(5/4)3^h\rfloor\) indices before exclusions. For \(h=1\) the seed modulo 3 is the single explicit residue \(T_i M_0\,2^{i-2P-1}\bmod3\). Even when \(L\) and \(M_h\) share a prime, the following absolute rounding identity holds. Set \(D_h=\lceil\log_2 M_h\rceil+2\), \(V_{i,D}=\sum_{k=1}^D2^{-k}/(i+k)\), and \(f_h=F_{\log}(M_h,i+D_h)\). Then

\[
 k_h=\left\lfloor M_h(2^i f_h-G_i-P_i-V_{i,D_h})-w_h/L+1/2\right\rfloor,
 \quad E'_iY_i=Lk_h+w_h,\quad
 \{Y_i\}=\frac{[k_h]_{M_h}+w_h/L}{M_h}.                       \tag{2}
\]

Indeed \(M_hY_i-w_h/L\) is the designated integer. The signed error before rounding is \(M_h\) times the full Taylor tail beyond the lookahead minus \(M_h2^i(X-f_h)\), strictly between \(-1/4\) and \(1/(4(i+D_h+1))\). This is B2's unwrapped floor with the new seed. At \(h=a-1\) the odd mask is exactly \(M_0=M_i/q\). At \(h=0\) it is \(M_i/3\). The reduction to \(M_i/q\) costs the entire ternary seed. It leaves one prescribed odd integer. Explicitly, for \(\tau_i=2^i Z_D-Y_i>0\) put \(\beta_i=\tau_i+\eta_i\). The genuine match at this same start is equivalent to

\[
 M_h(b_n/4+j-\beta_i)-w_h/L \ \le [k_h]_{M_h} <
 M_h((b_n+1)/4+j-\beta_i)-w_h/L
 \quad\text{for some }j\in\mathbb Z .
\]

Here (1) absorbs the integral \(K_i\) into \(j\). Each row supplies its own fixed integer on the left of the incidence problem.

## 2. What a boundary crossing buys

**Paper proof.** Suppose \(d(x)\ne d(x-\delta)\) with \(0<4\delta<1\). The exact crossing condition is \(\{4x\}<4\delta\), including \(\{4x\}=0\). For every \(k\ge1\) with \(4^{k+1}\delta\le1\), one has \(d(4^kx)=0\). Indeed \(4x\) is an integer plus \(r\in[0,4\delta)\), so \(4^k r<1\). The opposite endpoint has a digit 3 on the same successor starts when \(4^{k+1}\delta<1\).

Apply this at any differing start \(i\in W_q\) of \(C_n\) and \(d(2^i Z_D)\), using (1). Throughout \(W_q\) the unscaled deleted head is constant. The first omitted effective exponent is \(10u+J+1\) for sufficiently large \(J\), also for the staggered families, because each other next original index exceeds \(10u\) by a fixed positive multiple of \(u\). Thus \(\eta_i\ll_D 2^{i-10u-J}\). Every even successor through \(10u\) has genuine digit zero for large \(q\). These successors belong to \(B_q\). They give

\[
  H_{B_q}(C)\ \ge\ (10u-i)/8-O(\sqrt q\log^2(2q))
  \ \ge\ 15q/1184-O(\sqrt q\log^2(2q)).                         \tag{3}
\]

Below the bound on the right (with a sufficiently large absolute error constant for the fixed families), restoration therefore costs **zero changed digits on the entire window**. Without such a condition the number can equal \(|W_q|\). For the common translate with true remainder zero and filtered remainder \(-\sum F_d\), the two digits are 0 and 3 at every start of \(W_q\). This carry example uses the literal rays and moves the total. An exponentially small crossing interval is a width in phase space, not a bound on the number of orbit visits.

A fully rational version uses \(N=10u-1\). Add to \(Y_i\) the retained terms \(2^{i-m}/m\) for \(i<m\le N\), giving \(U_i\). Because there is no ray insertion between \(i\) and \(N\), \(U_i+K_i=2^{i-N}(H_N-G_N)\). The positive error to \(2^iR\) is \(<2^{i-N}/(N+1)\). A single disagreement with \(d(U_i)\) again forces genuine zeros through \(10u\), hence (3). A single rational hit on \(W_q\) suffices for a genuine hit somewhere on the packet when \(q\) is large. A boundary margin at that hit is unnecessary.

For B2's *original* rational test, on \(W_q\) the input modulo one is exactly \(Y_i^0\). Its remaining error is the positive ordinary noncore Taylor tail, between \(1/(8(i+3))\) and \(1/(i+1)\) since one of \(i+1,i+3\) survives. Ray cancellation alone gives no exponential bound for this error. The general absolute count estimates (8) and (8a) still apply. The forward-zero argument gives a more sensitive test near zero genuine incidence. Put \(h=\lfloor\log_4q\rfloor-1\), taking \(q\) sufficiently large. Every crossing of this short test forces \(h\) genuine zeros immediately after the start. Thus **one short rational hit whose next \(h\) labels include zero** already certifies a genuine hit in \(B_q\). There is room after every start of \(W_q\) for this lookahead.

More quantitatively, if \(H_{B_q}(C)=H\), then

\[
 H_{W_q}(d(Y_i))\le (h+1)H+3^h\big(\lfloor q/4^h\rfloor+9\big).
 \tag{4}
\]

Every false hit either sees a true zero-label match among its next \(h\) starts (each true hit can pay for at most \(h\) such starts), or its next label word omits zero. The periodic label clock has exactly \(q/9\) equally spaced points each visited nine times. Each specified \(h\)-word thus occurs at most \(\lfloor q/4^h\rfloor+9\) times on the cyclic packet. There are \(3^h\) zero-free words. In particular a zero-hit packet permits at most \(O(q^{\log_4 3})\) short rational hits on \(W_q\). This improves the zero-hit implication of (8a), without asserting a new two-sided absolute error of that size for an arbitrary packet. [B2, proof of (8a)](w1-b2-log-surviving-astra.md#dropping-the-taylor-tail-in-the-count)

## 3. A fixed rational test for the whole word

**Paper proof.** Put \(e=3q-1,\ Q=M_e,\ t=3q+\lceil\log_2 Q\rceil+2\), and use one fixed \(f=F_{\log}(Q,t)\). Explicitly, \(v=2^{t+3}Q,\ z=v/(3v+1),\ m=2\lceil(t+4)/4\rceil\), and \(f=2\sum_{0\le j<m} z^{2j+1}/(2j+1)\). Its denominator is coprime to \(Q\), and \(0<X-f<2^{-t}\) by the Phase 57 atanh split. Since every \(M_i\mid Q\) and \(i+D_h\le t\), this one head can also replace every \(f_h\) in (2) and recover every original B2 numerator on the packet using its original seed. Write \(s=2^{-i}G_i\), constant across \(B_q\), and \(v_S=2^{1-3q}/(3q)\). The first omitted core index is \(3q\) and \(0<S-s<v_S\) by the geometric majorant from \(3q\) on. Define

\[
 x_-=f-s-v_S,\qquad x_+=f+2^{-t}-s,\qquad
 A_\pm=\lfloor 4\,2^e x_\pm\rfloor.                               \tag{5}
\]

We have \(x_-<R<x_+\) and
\[
 4\,2^e(x_+-x_-)=2(2/(3q)+2^{3q-t})<1.
\]
Hence \(A_+-A_-\in\{0,1\}\). For each sign, read the digit at the *original start* \(i\) as \([\lfloor A_\pm/2^{e-i}\rfloor]_4\). The true full word is one of these two words with one choice for the entire packet. This also holds for negative endpoints and an exact upper boundary by monotonicity and integer floor division. To write the lower candidate explicitly in B2 coordinates, its digit is

\[
 d\!\left(\frac{[k_h]_{M_h}+w_h/L}{M_h}
             + 2^if-H_i+P_i-2^iv_S\right).
 \tag{6}
\]

For the upper candidate replace \(-2^iv_S\) by \(+2^{i-t}\). The identity \(Y_i=H_i-G_i-P_i\) proves (6). On \(W_q\), \(P_i\) drops exactly. Outside \(W_q\) use B2's original circle coordinate \(([\lfloor M_iY_i\rfloor]_{M_i}+\theta_i)/M_i\) in (6) and restore the specified \(P_i\). Equation (5) can be evaluated with one pair of unwrapped floors for all the rows.

If the two candidate words disagree at \(i\), they differ by an increment of one at the terminal end. At every start \(i+2,i+4,\ldots,e\) the lower word has digit 3 and the upper word has digit 0. For instance write \(A_-=2^{e-i}a+r\). A change in the digit at \(i\) requires \(r=2^{e-i}-1\). This proves the suffix claim, including a carry through the entire packet. Hence at a disagreement in \(W_q\)

\[
 H_{B_q}(C)\ \ge\ \min(\#_{\rm suffix}(b=0),\#_{\rm suffix}(b=3))
 \ \ge\ (3q-1-i)/8-O(\sqrt q\log^2(2q))
 \ \ge\ 7q/32-O(\sqrt q\log^2(2q)).                                 \tag{7}
\]

This time *enclosure ambiguity* suffices. One need not know whether the true value crosses the boundary. If the words agree throughout \(W_q\), all its digits and its conditional entropy are literal and rationally certified. A useful fully rational alternative is therefore a common match on \(W_q\), or any disagreement there. Infinitely many packets passing this alternative would give infinitely many distinct genuine starts.

There is also an unconditional absolute count estimate for the new rational test. On **every** interval \(I\subseteq B_q\), the true integer count belongs to the two-element set of rationally computed counts \(H_I(d(2^i x_\pm))\), allowing a singleton. Their difference in absolute value is at most one plus the absolute imbalance between labels 0 and 3 on the part of the carry suffix inside \(I\). Thus either rational word alone recovers the literal count to \(O(\sqrt q\log^2(2q))\), improving B2's \(O(q/\sqrt{\log(2q)})\) at the cost of the additional head precision. Computing the two counts gives the exact possible spread for this enclosure. In particular the genuine and either rational **match fractions** have the same limsup on any sequence of proportional removal windows, including the ambiguous packets.

**Conditional, direct discrepancy bounds.** If (5) is ambiguous on \(W_q\) for infinitely many \(q\), then \(D^-(X;4)\le5/12\). If the ray restoration in (1) crosses on \(W_q\) for infinitely many \(q\), then \(D^-(X;4)\le37/40\). To see both estimates, let the constant suffix of \(R\) run through binary shift \(j=e\) or \(10u\), respectively. In either case its length in base 4 is proportional to \(q\). Discard its last \(K\) starts. At each remaining start the circle distance of \(4^nR\) to zero is at most \(4^{-K}\) because its next \(K\) digits are all 0 or all 3. On a segment of proportional length, normality of \(S\) gives uniform interval discrepancy \(o(1)\) by subtraction of the endpoint prefixes. Enlarging or shrinking an arc by \(4^{-K}\), then letting \(K\to\infty\), gives the same equidistribution on this segment for \(X=S+R\). In the prefix ending at \(j/2\), the preceding arbitrary part has relative size at most \(i/j+o(1)\). In (7) its limsup is at most \(5/12\); in (3) it is at most \((5/4)(37/5)/10=37/40\). Here \(D^-\) is the lower limit of extreme interval discrepancy of the base-4 orbit. Base-4 normality of the Stoneham core is **External input**. [Bailey and Borwein, Theorem 1 and Example 1](https://www.davidhbailey.com/dhbpapers/nonnormality.pdf) · [Discrepancy convention](../phase55/w1-log-remainder-astra.md)

The same rational construction allows a longer terminal horizon while testing exactly the same starts. Take \(N=3^k q\), \(k\ge1\), keep the mask \(Q=M_e\), choose \(t_N=N+\lceil\log_2Q\rceil+2\), and retain all core terms strictly before \(N\) in the endpoints (5). The core bound becomes \(2^{1-N}/N\). The two possible words now extend through shift \(N-1\), since their terminal floors still differ by at most one. The recovery at the original row keeps \(G_i\) as in (2); the additional known core terms are subtracted only when forming the endpoints. Ambiguity on \(W_q\) infinitely often gives \(D^-(X;4)\le 5/(4\cdot3^k)\) for a fixed \(k\). If \(k\to\infty\) along such ambiguous packets, it gives \(D^-(X;4)=0\) by the same prefix argument. Changing the depth changes the predicate. Recurrence of any of these ambiguities is open.

## 4. One origin across the insertion

**Paper proof.** Use B2's sets of integer starts \(I_-=\{n:35u/4\le2n\le9u\}\) and \(I_+=\{n:41u/4\le2n\le21u/2\}\). The whole of \(I_-\) lies in \(W_q\). Across this pair exactly one effective insertion changes \(L_i/2^i\), at \(s_*=s_{5,J+1}=10u+J+1\). The other next original indices are \(14u\) for 7, \(23u/2\) for 23, \(343u/32\) for 343 and \(355u/32\) for 355, all above \(21u/2\). For \(n_-\in I_-\), \(n_+\in I_+\), write \(i_\pm=2n_\pm\). Then

\[
 L_{i_+}-2^{i_+-i_-}L_{i_-}=2^{i_+-s_*}/5,\qquad
 \eta_{i_+}-2^{i_+-i_-}\eta_{i_-}=-2^{i_+-s_*}/5.                 \tag{8}
\]

Thus the corrected lag of the rays is zero. At either separated window \(P_i=L_i\). The calibrated rational digit \(d(Y_i+L_i)\) is \(d(Y_i^0)\) on both. Before insertion the raw coordinate equals the old odd coordinate. After insertion its designated integer \([\lfloor M_iY_i\rfloor]_{M_i}\) is translated by \(-M_i[2^{i-s_*}]_5/5\bmod M_i\), and its dyadic seed stays fixed. For \(10u\le i<s_*\) the original Taylor cut has already admitted the new term. Here \(P_i-L_i=2^{i-s_*}/5\), and the calibrated short digit is \(d(Y_i^0-(P_i-L_i))\). Treating both cuts as simultaneous would give a wrong jump there.

More generally at a fixed start let \(y\) be the phase with one insertion left out, \(\lambda=2^{i-s_*}/d\), \(\alpha=\{\lambda\}\). Restoring that term moves the digit by the cyclic increment

\[
 j_i=\left[\lfloor4\alpha\rfloor+
       \mathbf1_{\{4y\}\ge1-\{4\alpha\}}\right]_4,\qquad
 \Delta{\bf1}_{\rm hit}=
 {\bf1}_{d(y)=[b_n-j_i]_4}-{\bf1}_{d(y)=b_n}.                     \tag{9}
\]

This is floor addition, also before entry if one explicitly restores the future term there. The effective-head test includes the term only at \(i\ge s_*\). Formula (9) covers an exact boundary, a wrap, and the corresponding insertion for \(d=7\) with any other heads held at their specified values. On \(I_+\) the fifths alternate \(1/5,4/5\). The uncalibrated and calibrated tests can make different decisions on the same origin.

**Projected countermodel on the full span.** For every sufficiently large admissible packet, including each staggered case, a *single* translated origin passes the old fresh-prime and four-companion lattice constraints from \(i_0=q+1\) all the way to the end of \(I_+\). This covers the whole \(W_q\), both separated windows, and the transition. Let \(r=\lceil i_0/3\rceil\), \(A\) be the part of \(\mathrm{lcm}(1,\ldots,r)\) coprime to 210, and \(B=9\) times the product of primes subject to fresh tests in the packet. Choose one lift

\[
 z\equiv-\lfloor A\,2^{i_0}X+1/2\rfloor\pmod A,\qquad
 z\equiv0\pmod B,\qquad \Delta=z/(2^{i_0}A).
\]

The moduli are coprime by the fresh-prime ranges. Propagate this *same* \(\Delta\) through the total, its Taylor and old companion heads and the remainders. Keep \(S\) and every \(F_d\) fixed. These are precisely the translations admitted by the projected lattices, their signed differences and the fresh anchors. Enlarging the span needs a size estimate beyond B2's crude lower bound. The prime number theorem gives \(\log A=r+o(r)\). Indeed partial summation of \(\pi(x)\sim x/\log x\) gives \(\sum_{p\le r}\log p=r+o(r)\), the higher powers contribute \(O(\sqrt r\log^2r)\), and deleting four prime factors costs \(O(\log r)\). Here \(r>12u/5\), \(21u/2-i_0<33u/10\), and \(12/(5\log 2)>33/10\). Thus \(2^{21u/2-i_0}/(2A)<1/(200q)\) for large packets. The translated total is within that distance of an integer on **all** the stated shifts. There are also nonzero avoiding classes whenever the nearest class happens to be zero. The entry arc giving the same strict clearance has length \(2/(200q\,2^{\lfloor21u/2\rfloor-i_0})\), which contains unboundedly many grid points after multiplication by \(A\). [Phase 57 common lattices](../phase57/w1-c2-log2-paired-sol.md#3-ba-260-against-the-joint-lattices) · [Prime number theorem, DLMF 27.2.3](https://dlmf.nist.gov/27.2.E3)

On this whole span \(2^iS-G_i\) is exponentially small, and \(\{G_i\}\) is a unit divided by \(q\), at distance at least \(1/(4q)\) from quarter boundaries. Thus \(C^\Delta_n=d(-G_i)\) throughout. For \(v=\lfloor12\{G_i\}\rfloor\), the pair is \(([v]_4,3-\lfloor v/3\rfloor)\). These are exactly the twelve off-diagonal pairs. The interval estimate gives frequency \(1/12+o(1)\) on each of \(W_q,I_-,I_+\), with zero genuine matches for the translated orbit. In the separated windows the calibrated short rational digit differs from \(d(-G_i)\) only when \(\{G_i\}\) is within \(O(1/q)\) of a quarter boundary, since its additional Taylor error is \(<1/q\). Only \(O(1)\) grid points qualify, each visited at most three times per packet. Hence the translated short rational count is \(O(1)\) there, fully compatible with (8a). This origin is chosen once per packet. No single translate over an infinite packet sequence is inferred.

On \(I_-\) the raw filtered digit of this control is \(d(-G_i)\). On \(I_+\) it is \(d(-G_i-\alpha_i)\). The clearance of the latter phase is at least \(1/(20q)\) because of its denominator dividing \(5q\) and its ternary unit. All remaining ray tails on the separated windows are exponentially small. The parity progression counts of the sixty equal cells give, for each value \(b\), joint masses \( (10,8,4,8)/120\) at cyclic offsets \(0,1,2,3\). Thus the raw match fraction tends to \(1/3\), and the raw conditional entropy exceeds \(\log3\) in the limit. Restoring the insertion returns zero hits and conditional entropy tending to \(\log3\) on both sides. The same computation works for every listed family because each added ray still has its old integral head on \(I_+\). [B2, (9)](w1-b2-log-surviving-astra.md#4-a-single-avoiding-origin-on-opposite-sides-of-an-insertion)

**Fixed-anchor obstruction.** A nonzero such circle translate cannot satisfy all the conditions in the question with the *literal* adaptive head fixed. At entry the old admissible shift is in \((1/A)\mathbb Z/\mathbb Z\). Even allowing the adaptive head its coefficient lattice, its denominator is coprime to \(A\mid Q\), so preservation of the exact signed comparison forces the shift into the intersection of two coprime grids, namely the zero class. The literal unwrapped numerator fixes the integer lift too. The ray subtractions occur on both sides of this comparison. The three-node logarithm identity likewise computes the literal total if its coefficients and errors are fixed; when the heads are translated together, (8) and the interformula differences keep holding. Equality of differences alone supplies no second sample. The absolute anchor excludes B2's nonzero translates already at entry. Rejection of a translate gives no information about which quarter the remaining designated integer occupies. An all-constraints zero-hit model with the literal heads and exact signed origin would amount to proving the corresponding zero-hit statement for \(\ln2\) itself. Neither existence nor nonexistence of such literal avoiding packets on an unbounded sequence is proved here.

## 5. The remaining incidence and the finite replay

**First missing implication (Open).** For the positive-proportion route it remains to bound the diagonal count for the *designated* integers in (2). In full-packet B2 coordinates, positive upper proportion for the calibrated short rational test is equivalent to positive upper genuine proportion by (8a). On the particular \(W_q\) an explicit sufficient arithmetic input is that infinitely many fixed brackets (5) disagree there, or that on infinitely many agreeing windows their common rational word has at least \(\gamma q\) diagonal entries for fixed \(\gamma>0\). This uses the same labels at the same starts. The existence of infinitely many supports for the filters supplies neither assertion.

**Proposed new input and smallest useful success.** One may instead seek a witnessed rational hit with the short forward label condition of (4), or a single hit in the lower word of (5), in each of an unbounded sequence of these disjoint packets. Either would give infinitely many genuine starts. A positive fixed proportion is a stronger target. For a nonempty sample with match probability \(p\), recording whether the letters agree gives \(H(B\mid C)\le H_2(p)+(1-p)\log3\). On a fixed positive packet fraction, a strict fixed surplus over \(\log3\) for a certified common word forces a positive genuine proportion, as does such a surplus for the lower word on \(W_q\) by (7) in the ambiguous case. A positive genuine packet lower bound \(\gamma q\) infinitely often gives \(D^-(X;4)\le1-\gamma/8\) by the previous transfer. **Conditional.** A lone hit per packet gives no such proportion. The off-diagonal control saturates the entropy bound at zero and falsifies inference from the uncalibrated post-insertion surplus. [B2, entropy threshold](w1-b2-log-surviving-astra.md#5-two-entropy-thresholds-with-different-hypotheses) · [Phase 57 transfer](../phase57/w2-ex-log-pi-astra.md#1-one-floor-at-the-literal-logarithm-row)

**Finite certificate.** The standalone verifier uses integers and exact fractions. It checks complete modular periods for all the displayed staggered classes. At \(q=243\), it reconstructs the unwrapped numerator from the row-specific and common fixed heads at all 47 even shifts \(244,\ldots,336\), checks the two-word floor bounds and compares the literal digit with the independent three-node expansion. At all 30 shifts of \(W_{243}\) it also reconstructs the numerator with each of five ternary seeds. The exact denominator 3-part is 81. All 30 candidate digits agree there, with six matches for the literal and short rational tests. The 38 cancellation-overlap shifts through 318 have ten genuine matches. These finite starts meet the gap conditions directly. \(243/32\) is outside the narrow ratio strip. The 5-insertion occurs at 326, with the cut gap at 320, 322 and 324. The finite BA-260 lift gives zero genuine and zero calibrated short hits throughout the 47 starts, but two raw hits at or after 326. Its nonzero class fails the fixed anchor at all 47 rows. Hail separately found zero cancellation overlaps on \(B_{729}\) and \(B_{2187}\) and the effective 7-entry at 229. [Verifier](../../scripts/phase58_w2_ex_log_b1b2_astra.py) · [Hail evidence](search-runs.md#p58-log-family-cancel--cpu-6-14--44)

For each of \(q=9,27,81,243\), both rational candidates at each terminal horizon \(3q\) and \(9q\) reproduce the whole-packet count, respectively 2, 12, 24 and 56. The script compares the complete candidate words at the original \(q\) starts with a separate positive Taylor enclosure. The script also realizes a 30/30 projected carry. A separate boundary at shift 302 leaves 213 successor digits. The lower, exact-boundary and upper resolutions have respectively 53, 56 and 56 genuine hits against the actual \(q=243\) clock. Short-tail stress tests on \(B_{243}\) and \(B_{2187}\) give 28 and 172 qualifying short rational witnesses, all verified against the synthetic orbit. These controls test the logical alternatives independently of the literal counts.

Run from the repository root.

~~~sh
python -I -B scripts/phase58_w2_ex_log_b1b2_astra.py
python -I -B -O scripts/phase58_w2_ex_log_b1b2_astra.py
~~~

Windows 11 AMD64, CPython 3.13.13. Both local processes exited 0 with byte-identical ASCII/LF stdout and empty stderr. The file bytes were unchanged across the runs. The embedded AST audit rejects floating and complex names, attributes and literals, true division and removable assertions; eight negative probes exercise the guard.

- Script, 17,568 bytes, SHA-256 \(\mathtt{7e499176374fd0fa4f74305cba24311ae070c04f6128f2e586652264ceada6e3}\).
- Stdout, 822 bytes, SHA-256 \(\mathtt{d4cdeff6c69c6cf581a5c32e2c9b439d5650d6eda0c52f22460b2fce6cbe6f31}\).
- Stderr, zero bytes, SHA-256 \(\mathtt{e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855}\).

The exchange received author self-review. B1 and B2 have their own accepted cross-provider reviews. Cross-model review is not independent human peer review. The discrepancy bounds above have explicit hypotheses. The unconditional literal discrepancy target remains **Open**. [B1 review](r1-b1-logfilter-review-grok.md) · [B2 review](r1-b2-logsurviving-review-grok.md)
