# Same-row complementary numerators for ln 2 and π

Phase 57 Wave II exchange, C1–C2–D2. Base receipt \(\mathtt{4b81542ecccd4a93427e3f1e45fbecca6b431c0b}\).

- **Target quantifiers.** For \(x=\ln 2\), find \(\gamma>0\) and infinitely many complete ternary packets \(B_q\) with at least \(\gamma q\) genuine fourth-label hits. Even unbounded individual hits would be new here. For \(\pi\), find \(\rho,\eta>0\) and unbounded \(N\) for which one common \(1\le h<N\) has at least \(\rho N\) native hexadecimal lag distances at least \(\eta\).
- **Previous best.** C1 isolates a set of binary rows of density \(\delta>239/2040\), with an \(O(\log q)\) packet error and asymptotic relative frequency \(1/4\) for each label. C2's four companions still admit a translated zero-hit window on a smaller common grid. D2 supplies coprime-denominator heads and absolute rounding for each prescribed row. [C1, Theorems 1–3](w1-c1-log2-dyadic-astra.md) · [C2, §§2–3](w1-c2-log2-paired-sol.md) · [D2, Theorems 1 and 5](w1-d2-pi-cofactors-astra.md)
- **First missing implication.** For the logarithm it is a lower bound for the number of *designated integers* in the signed moving intervals (3), or their all-row form in §1. For \(\pi\) it is a positive common-lag mean for the explicit fractions \(\beta_n\) in (8) along unbounded prefixes. The two reconstructions determine each numerator even before such counting estimates are available.
- **New input.** The odd rounding floor at a C1 row needs only the dyadic half as its seed. An adaptive D2 head rejects every nonzero C2 circle class at entry. One fixed lacunary atanh expansion gives an exact earlier-denominator count on whole selected packets. For BBP, every prime in \((3n,4n]\) supplies one explicit summand. Together these primes give an exponentially large factor, seed recovery of the whole integer \(B_n\), and detect exactly which primes persist in the literal interformula lag difference.
- **Surviving control.** A common exact head comparison leaves one circle phase. Signed lag comparisons alone have the kernel in (10). With finite tolerance the exact packet count is (5). With only the projected prime data the BA-260 collapse survives, including every BBP prime in the new band at every row of its window.
- **Smallest worthwhile theorem.** On the literal logarithm rows an unbounded sequence satisfying (3) would certify infinitely many hits. On BBP, the exact pole theorem in §4 gives unconditional separation of rational lag differences on their denominator grids. A positive real separation for the designated limiting sample is **Open**.

Throughout, \([a]_m\) is the least residue, including \([a]_1=0\), \(\{y\}=y-\lfloor y\rfloor\) and \(\|y\|\) is distance to the nearest integer. A circle grid of order \(a\) is \(\mathcal G_a=(1/a)\mathbb Z/\mathbb Z\). A translate of a projected family can have a different real origin. A literal head, its signed error and the core below always refer to the stated constant unless a translation is specified.

## 1. One floor at the literal logarithm row

**Theorem 1 (Paper proof).** Put \(x=\ln 2\), \(S=\sum_{a\ge1}2^{-3^a}/3^a\) and \(i=2n\). Let \(H_i=\sum_{k=1}^i2^{i-k}/k\), let \(G_i\) be the subsum at \(k=3^a,\ a\ge1\), and put \(Y_i=H_i-G_i\). Write \(E_i=\operatorname{lcm}(1,\ldots,i)=TM\) with \(T=2^{\lfloor\log_2 i\rfloor}\), \(M\) odd. Define \(A=E_iY_i\), \(V=[A]_{E_i}\), \(v=[A]_M\). The C1 rows are those \(i\equiv2\bmod4\) where only \(k=i\) contributes to \(A\bmod T\). On such a row let \(\ell=\lceil\log_2 M\rceil\), \(t=i+\ell+2\), and take the **unwrapped** floor
\[
 K=\left\lfloor M\left(2^iF_{\log}(M,t)-G_i-
                 \sum_{k=1}^{\ell+2}\frac{2^{-k}}{i+k}\right)\right\rfloor,
 \qquad J=[K]_M.                                                     \tag{1}
\]
Then \(A=T K+T/2\). The two missing integers of C1 and D2 satisfy
\[
 V=TJ+T/2=v+Mj,\qquad
 j=\left\lfloor\frac{T(J+1/2)}M\right\rfloor=[T/2-vM^{-1}]_T,\qquad
 \{Y_i\}=\frac{J+1/2}M .                                             \tag{2}
\]
In particular (1) uses neither the original odd residue \(v\) nor a previously computed Taylor numerator.

For completeness, D2 uses \(u=2^{t+3}P,\ a=u/(3u+1),\ m=2\lceil(t+4)/4\rceil\) and \(F_{\log}(P,t)=2\sum_{k=0}^{m-1}a^{2k+1}/(2k+1)\). The hyperbolic additions at \(a\) and \(1/(8u+3)\) give \(1/3\). Since \(a<1/3\), the discarded positive part of \(2\operatorname{atanh}(1/3)=\ln 2\) is less than \(4\cdot2^{-2m}+2/u<2^{-t}\). At every \(p\mid u\) the denominator \(3u+1\) is a unit, and \(d\,v_p(u)-v_p(d)\ge v_p(u)\) for \(d=2k+1\). Each retained term is integral at each \(p\mid P\). [D2 logarithm construction](w1-d2-pi-cofactors-astra.md#3-wave-ii-exchange-at-the-actual-shifts)

The terminal term has residue \(T/2\) because \(i/2\) is odd. Thus \(M Y_i=A/T\) is exactly a half-integer. In (1) the error relative to \(M Y_i\) is the positive omitted Taylor tail after \(\ell+2\) terms minus the positive scaled approximation error. It is greater than \(-1/4\) and less than \(M2^{-\ell-2}/(i+\ell+3)\le 1/(4(i+\ell+3))\). The floor is its true integer part. Reducing \(A\) modulo \(TM\) gives the first equality of (2). Division with remainder by \(M\) gives its floor expression. Modulo \(T\) the odd inverse of \(M\) fixes \(T/2\), giving C1's expression for the very same \(j\). This also covers \(i=2,\ M=1\).

Set \(\tau_i=(2^ix-H_i)-(2^iS-G_i)\). The retained positive terms give \(0<\tau_i<1/(i+1)\). For \(q=3^a,\ a\ge2\), the packet \(B_q\) consists of the integer starts \((q+1)/2\le n<(3q+1)/2\). The prescribed label is \(b_n=[\lfloor3G_{i+2}\rfloor]_4\), also \([\lfloor12\cdot2^iS\rfloor]_4\) by C1's signed core clearance. At a single-term row the genuine hit is **equivalent** to the existence of an integer \(d\) with
\[
 \frac{M b_n}{4}+dM-\frac12-M\tau_i
 \ \le J <
 \frac{M(b_n+1)}{4}+dM-\frac12-M\tau_i.                              \tag{3}
\]
Indeed the digit is \([\lfloor4((J+1/2)/M+\tau_i)\rfloor]_4\). This handles equality at a quarter and wrap from 3 to 0. C1's dyadic carry and (1) describe this single number. The lookahead in (1) is for the *whole* Taylor tail; the correction in (3) subtracts the core tail as well.

The same construction gives an all-start version of the missing counting implication. For any positive even \(i\), compute \(w=[A]_T\) by summing just the retained terms with lags \(0\le d=i-k<\lfloor\log_2 i\rfloor\): every later lag contributes valuation \(\lfloor\log_2 i\rfloor+d-v_2(k)\ge\lfloor\log_2 i\rfloor\). Write \(\theta=w/T\) and let \(X\) denote the expression in parentheses in (1). Then \(K=\lfloor MX-\theta+1/2\rfloor\), \(A=TK+w\), and \(\{Y_i\}=([K]_M+\theta)/M\), by the same strict rounding bounds. Replacing the two occurrences of \(1/2\) in (3) by \(\theta\) gives an exact signed test at every start of \(B_q\). Counting the original (3) on the selected rows is sufficient for the full-packet target; counting the generalized test on all rows is equivalent to its fourth-label hypothesis.

**Paper proof, scope of the projected data.** Holding only the dyadic half fixed leaves the \(M\) midpoints \((J+1/2)/M\) exactly once each. For a C2 entry grid of order \(A_*\), described below, its shifts change \(J\) by \(4^s(M/A_*)z\bmod M\) at row \(i=i_0+2s\). Indeed \(A_*\mid M\), and \(E_i4^sz/A_*\) is a multiple of \(T\). Hence exactly \(\lfloor A_*/4\rfloor\) or \(\lceil A_*/4\rceil\) of these shifts satisfy (3) at that row by equal spacing, including the half-open endpoints. The choice of \(z\) must be the same throughout a packet. C1's zero-diagonal control on single-term rows has asymptotic frequency \(1/12\) for each off-diagonal pair on its window. C2's sufficiently late avoiding windows have the same property there: the clearance forces digit \(\lfloor4\{-G_i\}\rfloor\), and C1's interval estimate counts each of its twelve cells. The full literal (1) selects one \(J\). There is no remaining local choice from which to deduce an averaging argument. [C1, §§3–5](w1-c1-log2-dyadic-astra.md)

**Conditional.** A bound \(\gamma q\) for (3) on infinitely many complete packets gives upper prefix hit density at least \(2\gamma/3\) and \(D^-(\ln 2;4)\le 1-\gamma/8\). Here \(D^-\) is the lower limit of extreme interval discrepancy. This uses the established fourth-label transfer and base-4 normality of \(S\). **External input.** Stoneham normality applies with coprime parameters \(2,3\), and normality passes to base \(2^2\). **Open.** No unbounded literal hit count follows here. [Fourth-label transfer](../phase55/w1-log-remainder-astra.md#2-three-fixed-points-and-a-fourth-digit) · [Bailey–Borwein, Theorem 1 and Example 1](https://www.davidhbailey.com/dhbpapers/nonnormality.pdf)

## 2. Exact and approximate tests of the C2 translate

**Theorem 2 (Paper proof).** At entry \(i_0=q+1\), put \(r=\lceil i_0/3\rceil\) and let \(A_*=E_r^{>7}\) be the largest divisor of \(E_r\) coprime to 210. The BA-260 Taylor grid has order \(E_{i_0}^{>7}\), the atanh-only C2 grid order \(E_{2r-1}^{>7}\), and the four-companion grid order \(A_*\). Choose any \(P\) divisible by \(A_*\), or just by its radical. The coefficient lattice of \(2^{i_0}F_{\log}(P,t)\) has denominator \(D\) coprime to \(A_*\). Requiring the *exact signed difference* from the old total head to be preserved on the circle forces their shifts to agree there. Since \(\mathcal G_{A_*}\cap\mathcal G_D=\mathcal G_1\), exactly one of the \(A_*\) classes survives, already on row one. The same proof with each larger grid as the mask covers the atanh-only and BA-260 grids. One sufficiently deep head can be used throughout any specified packet.

For the explicit C2 representative put \(u_0=2^{i_0}x\), \(\nu=\lfloor A_*u_0+1/2\rfloor\). Its physical shift is \(-\nu/A_*\bmod1\). The fresh-anchor multiplier affects only the choice of integer lift. Thus the veto on this particular representative is exact iff \(A_*\nmid\nu\). An integer shift at entry already gives the literal circle digits on every subsequent row. Requiring the unshifted absolute numerator fixes even the integer lift. C1's completed prime anchors and dyadic observation also lock the physical phase once imposed, by a different argument. [C1, Theorem 3](w1-c1-log2-dyadic-astra.md#4-what-the-packet-dependent-translates-can-satisfy) · [C2's explicit representative](w1-c2-log2-paired-sol.md#3-ba-260-against-the-joint-lattices)

There is an unconditional count for an entire set of avoiding translates. Take \(W=\lfloor c i_0/2\rfloor,\ 0<c<1/3\), and \(a=1/(20q4^W)\). Each class with \(\|u_0+z/A_*\|<a\) stays within \(1/(20q)\) of zero on the \(W+1\) rows. C2's core clearance makes every corrected hit indicator zero. Every class has a representative satisfying the fresh anchors, since their multiplier is invertible modulo \(A_*\). An open arc of length \(2a\) contains at least \(\lceil 2aA_*\rceil-1\) points of a translated grid of order \(A_*\). This lower bound grows exponentially in \(i_0\) by \(A_*\ge 2^r/((r+1)r^4)\). At most the zero class in that arc passes the adaptive exact comparison. In particular a physically nonzero avoiding origin is always rejected on sufficiently late packets, including packets where C2's *nearest* representative might be integral. This counts the small arc used in the construction; zero hits alone can have other causes. [C2, §3](w1-c2-log2-paired-sol.md#3-ba-260-against-the-joint-lattices) · [BA-260](../phase56/w2-ex-log-pi-cofactors-astra.md#4-a-logarithm-window-passing-all-of-its-fresh-absolute-anchors)

**One fixed atanh series (Paper proof).** The following choice puts the favorable intervals on *whole ternary packets*. Start with \(q_1=9,\ f_0=0,\ \Lambda_0=1\). At stage \(j\), let \(P_j=210E_{3q_j}\),
\[
 t_j=3q_j+\lceil\log_2 E_{3q_j}\rceil+4,\quad
 f_j=F_{\log}(P_j,t_j),\quad
 \Lambda_j=\operatorname{lcm}(\Lambda_{j-1},\operatorname{den}f_j).
\]
Take \(q_{j+1}\) to be the least power of three greater than
\(\max(3q_j,3\Lambda_j,\Lambda_j^2)\). The series \(\sum_{j\ge1}(f_j-f_{j-1})\) converges absolutely to \(\ln2\), since the errors \(2^{-t_j}\) are summable. Its coefficients here are the rational **first differences**. For every later cut \(k\ge j\), their denominator lcm is \(\Lambda_k\), because integer sums and first differences recover one another. For \(A_*=E_{\lceil(q_j+1)/3\rceil}^{>7}\) the exact intersection order on that packet is
\[
                 \gcd(A_*,\Lambda_k)=\Lambda_{j-1}\le\sqrt{q_j+1}.     \tag{4}
\]
Earlier denominators are coprime to 210. For \(j>1\) their lcm is at most \(\lceil(q_j+1)/3\rceil\), hence divides \(A_*\). All later \(f_a,\ a\ge j\), have denominators coprime to \(A_*\) by the nested masks. Binary scaling leaves these odd intersection factors intact. This proves (4) for the full earlier coefficient lattice. Moreover each \(0<f_j<\ln 2<1\) has denominator greater than one and coprime to \(\Lambda_{j-1}\). Thus the surviving order grows, and the exact value in (4) need not be one. At each selected binary row \(i\) it is at most \(\sqrt i\). The single head \(f_j\) also has more than sufficient precision for (1) everywhere in its packet when used in place of the indicated approximant.

In the avoiding arc above, the survivors of (4) are spaced \(1/\Lambda_{j-1}\) apart. For sufficiently large \(j\) that arc contains **exactly zero or one** of them: it contains one iff \(\|\Lambda_{j-1}u_0\|<\Lambda_{j-1}a\). A particular translated class of reduced order \(d\) survives (4) iff \(d\mid\Lambda_{j-1}\). This distinguishes adaptive exclusion, fixed-series history, and the identity of the designated class. The fixed series can have very widely separated favorable packets.

**Sharp packet tolerance (Paper proof).** Let \(A,D\ge1\), radix \(b\ge2\), and allow one old shift \(z/A\) and one new shift \(k/D\), each propagated by \(b^s\). Test the change of their signed difference modulo one at **every** \(0\le s\le W\) with a common closed tolerance \(0\le\epsilon<1/(b+1)\). With \(g=\gcd(A,D)\), exactly
\[
 g\min\left(\frac A g,\ 1+2\left\lfloor
       \operatorname{lcm}(A,D)\,\epsilon b^{-W}\right\rfloor\right) \tag{5}
\]
old classes admit a coherent new class. In fact the centered errors \(e_s\) satisfy \(b e_s-e_{s+1}\in\mathbb Z\) and \(|b e_s-e_{s+1}|\le(b+1)\epsilon<1\). Thus \(|e_0|\le\epsilon b^{-W}\) is necessary and sufficient. Its minimum over \(k\) for given \(z\) is \(\|Dz/A\|/D\). The residues of \((D/g)z\bmod A/g\) occur \(g\) times each. Counting both endpoints proves (5), also when \(A/g\) is even or one. At the excluded threshold wrap can occur already for a difference \(1/(b+1)\). The \(W=0,\ g=1\) case is D2's one-row formula. For the all-four C2 comparison use \(A=A_*, b=4\). Equation (5) grants the *whole* new lattice. A literal unshifted head or an additional absolute numerator test imposes stronger data.

Even an arbitrarily small positive tolerance on a *fixed finite packet* can admit its designated zero-hit control when the companion depth can be increased and separate coherent shifts are permitted. With D2's \(u=2^{t+3}P\) the retained atanh cubic has reduced denominator divisible by \(d=(3u+1)^3\), including after scaling. Choose the new shift at entry to be a nearest multiple of \(2^{i_0}u/d\) to the old real shift. It is in the coefficient lattice and its unscaled value lies in \(u\mathbb Z_{(p)}\) for every \(p\mid u\). The error through the window is at most \(4^W2^{i_0}u/(2d)\), which tends to zero with \(t\). The old translated digits are the same as before. This comparison grants a change to the new head and tests an error in its difference; it does not satisfy the literal floor (1).

## 3. The literal BBP row at 2, 3 and 5

Let \(H_n=\sum_{k=0}^n16^{n-k}c_k\), \(E_n=\operatorname{lcm}_{0\le k\le n}\operatorname{den}(c_k)\) using the *reduced whole coefficients*, and \(B_n=E_nH_n\). The signed tail is \(\tau_n=16^n\pi-H_n\). **External input.** The BBP identity gives \(\pi=\sum_{k\ge0}16^{-k}c_k\) for the coefficients below. [Bailey, formula (1)](https://www.davidhbailey.com/dhbpapers/bbp-formulas.pdf)

**Proposition 3 (Paper proof).** There is no nontrivial dyadic divisor of \(E_n\). For \(p=3,5\) there is no C1-type single summand modulo the *whole* \(p\)-part of \(E_n\) once \(n\ge5\). There are, however, positive-lower-density intervals with exactly one summand contributing to the leading \(p\)-adic pole, and one can compute exactly what that determines.

Indeed, combine the four BBP fractions to obtain
\[
 c_k=\frac4{8k+1}-\frac1{2(2k+1)}-\frac1{8k+5}-\frac1{2(4k+3)}
 =\frac{120k^2+151k+47}{(8k+1)(2k+1)(8k+5)(4k+3)}.                \tag{6}
\]
Thus \(E_n\) is odd. The unwrapped congruence \(B_n\equiv E_nc_n\bmod 16\) holds at *all* rows, but reducing \(B_n\) to its circle representative modulo the odd \(E_n\) can change that residue. Indeed when \(k\) is even \(c_k\) is a 2-adic unit. For \(n\ge2\) an earlier even \(k\) among \(n-1,n-2\) has valuation \(4(n-k)\le8\) in the scaled numerator. For \(n\ge4\) there are two earlier even indices among the last four with valuations at most 16. Even unwrapped reduction modulo a growing power of two cannot leave a single summand eventually. [Phase 50, BBP lattice and first poles](../phase50/w1-c-pi-numerators-sonnet.md)

For an odd \(p\) with \(p^a\parallel E_n\), the term \(E_n16^{n-k}c_k\) is nonzero modulo \(p^a\) exactly when \(p\mid\operatorname{den}(c_k)\). Every \(k\) with \(8k+5\equiv0\bmod p\) gives a pole, as the other three odd linear factors are then units. In addition \(c_0=47/15\). At \(p=3\) use \(k=0,2\), and at \(p=5\) use \(k=0,5\). Radix 16 propagates both contributions by units indefinitely.

For either \(p\), take \(r=p^{2m}\) with \(m\ge1\), \(k_0=(r-1)/8\), and \(k_0\le n\le\lfloor(r-6)/4\rfloor\). Then \(r\equiv1\bmod8\). Among the odd factors in (6) through \(n\), all are \(<2r\), both \(2k+1,4k+3\) are \(<r\), and only \(8k_0+1=r\) equals \(r\). In the four-fraction expression only \(4/(8k_0+1)\) survives after multiplying by \(r\) and reducing modulo \(p\). Hence \(p^{v_p(E_n)}=r\) and \(rH_n\equiv4\cdot16^{n-k_0}\bmod p\). For \(M=E_n/r,\ v=[B_n]_M\), the high quotient \(J_r=[(B_n-v)/M]_r\) is therefore \(4\cdot16^{n-k_0}-vM^{-1}\bmod p\). Given \(v\) and only this top-pole equation there are exactly \(r/p\) possible \(J_r\bmod r\), by lifting a residue modulo \(p\). Lower-depth poles supply additional data. Each displayed interval has \(r/8+O(1)\) rows. For a large prefix through \(N\) take the largest \(p^{2m}\le4N\), which exceeds \(4N/p^2\). This gives lower density at least \(1/(2p^2)\) for the union, for each fixed prime separately.

## 4. An exponentially large block of single BBP terms

**Theorem 4 (Paper proof).** For \(n\ge6\) take \(\mathcal P_n=\{p\text{ prime}:3n<p\le4n\}\) and \(R_n=\prod_{p\in\mathcal P_n}p\); set \(R_n=1,\ \mathcal P_n=\varnothing\) for \(n<6\). Every \(p\in\mathcal P_n\) occurs in exactly one coefficient, at index \(k_p\) with weight \(w_p\). The pairs \((k_p,w_p)\) are
\[
 ((p-1)/8,4)\ \ (p\equiv1\bmod8),\qquad
 ((p-5)/8,-1)\ \ (p\equiv5\bmod8),\qquad
 ((p-3)/4,-1/2)\ \ (p\equiv3\bmod4).                               \tag{7}
\]
Indeed the four odd linear factors in (6) are each \(\le8n+5<3p\); an odd multiple of \(p\) in this range can only be \(p\) itself. Also \(2k+1<p\). The remaining three progressions partition the odd residues at issue. The indicated indices lie between zero and \(n\), and the weights come from the four separate fractions in (6). Consequently \(p\parallel E_n\) and \(pH_n\equiv w_p16^{n-k_p}\bmod p\). In particular \(p\) survives in the reduced **literal** \(H_n\), regardless of contributions at other primes. Phase 50 determined the interval up to the second pole for a specified prime. Here one band works simultaneously on every sufficiently large row and admits a complementary-integer formula.

Write \(R=R_n,\ M=E_n/R\), let \(u_p=[w_p16^{n-k_p}]_p\) using the unit inverse of 2 when needed, and put \(C=\sum_{p\in\mathcal P_n}(R/p)u_p\). With \(v=[B_n]_M\), the literal complementary integer and its rational approximation to the true phase are
\[
 J_R=[C-vM^{-1}]_R,\qquad \beta_n=J_R/R,\qquad
 \{H_n\}=\beta_n+\frac{v}{MR}.                                       \tag{8}
\]
Here \(R H_n\) is \(p\)-integral for every \(p\mid R\); modulo \(p\) it equals \((R/p)u_p\). The same holds for \(C\). Since \(B_n=M R H_n\), CRT gives \(B_n\equiv M C\bmod R\). Also \(\gcd(M,R)=1\). Subtract \(v\), divide by \(M\) in each prime block and take the least representative to prove (8). For \(R=1\), set \(J_R=C=\beta_n=0\). Taking a singleton \(R=p\) yields precisely the one-term inverse-cofactor formula \(J_p=[w_p16^{n-k_p}-vM^{-1}]_p\), with \(M=E_n/p\). The raw hexadecimal digit is \(\lfloor16(J_R+v/M)/R\rfloor\); the genuine digit adds \(+\tau_n\) inside the phase before applying the digit map.

**Reverse reconstruction (Paper proof).** The single-term data give the complementary residue \(w=[MC]_R\) without knowing \(v\). Use D2 equation (2) with **mask \(M\)** and seed \(w\). Explicitly, with \(\ell=\lceil\log_2 M\rceil,\ L=\lceil\ell/4\rceil\), the floor
\[
 K_M=\left\lfloor M\left(16^n F(M,4n+\ell+2)-
             \sum_{k=1}^L16^{-k}c_{n+k}\right)-w/R+1/2\right\rfloor
\]
gives \(B_n=w+R K_M\) as an **integer**, before any reduction. In the forward direction the same formula with \(R,M\) exchanged and seed \(v\) gives the unwrapped precursor of \(J_R\). D2's explicit \(F(P,t)\) takes \(u=2^{t+3}P\), \(m=2\lceil(t+4)/4\rceil\) and is four times the sum of the two \(m\)-term arctangent polynomials at \(u/(2u+1)\) and \(u^2/(3u^2+3u+1)\). Every term is integral at primes of \(P\), and \(0<\pi-F(P,t)<2^{-t}\). For the rounding proof the quantity before adding \(1/2\) differs from \((B_n-w)/R\) by more than \(-1/4\) and less than \(4/15\). These bounds follow from the approximation error and the BBP tail after \(L\) terms, bounded by \((4/15)16^{-L}\) using \(0<c_k<4\). The interval lies inside the nearest-integer cell. Thus (8) determines the full high quotient from the other residue, and the reverse absolute floor can itself provide that residue without incoming \(B_n\). [D2, Theorems 1 and 5](w1-d2-pi-cofactors-astra.md)

**Literal lag separation (Paper proof).** Fix \(n\ge6,\ h\ge1\). Put \(a_h=16^h-1,\ U_{n,h}=\sum_{k=1}^h16^{h-k}c_{n+k}\), and let \(P\) be the product of primes \(3(n+h)<p\le4n\). For an empty band take \(P=1\). Write \(\Delta H=H_{n+h}-H_n\) and \(L=16^n a_h\). For every \(t\ge0\),
\[
 \gcd(P,\operatorname{den}\Delta H)
 =\gcd(P,\operatorname{den}(\Delta H-LF(P,t)))
 =P/\gcd(P,a_h).                                                     \tag{9}
\]
Each prime occurs at the same single index \(k_p\) in both heads, with no later pole. The normalized residue is \(p\Delta H\equiv a_h w_p16^{n-k_p}\bmod p\), which vanishes exactly at the divisors of \(a_h\). The subtracted rational \(L F(P,t)\) is integral at every such prime, so both reduced denominators have exactly the asserted prime support there. The equality holds even for the primes where the lag cancels the pole.

**External input.** The ordinary prime number theorem gives \(\#\mathcal P_n\sim n/\log n\) and hence \(\log R_n=n+o(n)\), since all its primes have logarithm \(\log n+O(1)\). More generally, for \(0<c<1/3,\ 1\le h\le cn\), it gives \(\log P=n-3h+o(n)\) uniformly: the prime-counting errors on \([3n,4n]\) are uniformly \(o(n/\log n)\). Here and below \(\log\) denotes natural logarithm. [NIST DLMF, §27.2(i), prime number theorem](https://dlmf.nist.gov/27.2)

It follows that, uniformly for \(1\le h\le cn\) with \(0<c<1/(3+\log 16)\), the common factor exhibited in (9) has logarithm at least \((1-(3+\log16)c)n-o(n)\), since \(\gcd(P,a_h)\le16^h\). In particular the literal rational cross difference is nonintegral on all these sufficiently late pairs. Its absolute magnitude can nevertheless be \(O(n^{-2})\) uniformly in this range. In fact \(0<c_k<1/k^2\) for \(k\ge1\) by (6), whose numerator is at most \(318k^2\) and denominator at least \(512k^4\). Hence \(0<\tau_n<1/(15(n+1)^2)\), and
\(\Delta H-LF=\tau_n-\tau_{n+h}+L(\pi-F)\). Choose \(t\ge4(n+h)+\lceil2\log_2(n+1)\rceil\). This proves both a separation on the rational grid and its compatibility with a small real interformula difference.

**The first missing implication for π.** At the literal endpoints the signed lag is
\[
 16^{n+h}\pi-16^n\pi\equiv
 a_h(J_R+v/M)/R+U_{n,h}+\tau_{n+h}-\tau_n\pmod1 .
\]
For long lags there is a uniform way to avoid amplifying a first-row error. The circle distance of \(\beta_n\) to \(16^n\pi\) is at most \(e_n=1/R_n+1/(15(n+1)^2)\) by (8). The sum of \(e_n\) converges by the prime number theorem above. Thus for every \(1\le h<N\) the difference between the two lag means, computed from \(\beta_n\) and from the true phases and normalized by \(N\), has absolute value at most \(2\sum_{n\ge0}e_n/N\). This follows by the triangle inequality at both endpoints, including crossings of the circle origin. By the native variable-lag equivalence,
\[
 D^-(\pi;16)<1 \quad\Longleftrightarrow\quad
 \limsup_{N\to\infty}\ \max_{1\le h<N}
 \frac1N\sum_{n=0}^{N-h-1}\|\beta_{n+h}-\beta_n\|>0 .
\]
This is a test on the actual integer in (8). Each large row has many one-term factors, and either D2 floor can be used to recover the numerator. A positive lower bound for this limsup is **Open**. **Conditional.** If at least \(\rho N\) actual pairs at one common lag have norm at least \(\eta\) on unbounded prefixes, then \(D^-(\pi;16)\le1-\rho\eta\). [Phase 55 native mean-displacement equivalence](../phase55/w2-ex-pi-bbp-exchange-astra.md#3-cofactors-and-poles-in-aligned-bbp-heads)

## 5. Which hexadecimal comparisons distinguish translates?

**Theorem 5 (Paper proof).** At a BA-260 entry \(n_0\) let \(Q\) be the part of \(\operatorname{lcm}(1,\ldots,n_0)\) coprime to 210. On the BBP/Euler/Bellard projection, the shift \(x=j/Q\) propagates as \(16^sx\). At a later row \(n=n_0+s\) the change to the BBP numerator is \(E_n16^s j/Q\), divisible by every prime in \(\mathcal P_n\), since all exceed \(n_0\) and divide \(E_n\). It preserves every \(3\)- and \(5\)-primary factor of \(E_n\) as well. If finitely many additional unwrapped powers of \(2,3,5\) are tested in a window, choose the initial integer numerator representative of \(j\bmod Q\) divisible by their lcm using CRT. The same change respects all these tests, including the unwrapped terminal hex congruence. BA-260's nearest-to-zero phase thus still gives its exponential upper bound for *all* true lag distances of the translated target on windows of width \(\lfloor cn_0\rfloor,\ c<1/4\). The component \(v=[B_n]_{E_n/R_n}\) in (8) need not survive this operation. An exact comparison of a head with the coprime lattice of \(F(Q,t)\) already forces \(x=0\) on the circle by §2. [BA-260, Theorem 4](../phase56/w2-ex-log-pi-cofactors-astra.md#3-a-single-unresolved-lift-for-a-whole-packet-of-lags)

Suppose instead that only exact changes in **signed lag differences** between the two families are observed on the circle. Let the old and new shifts be \(x\in\mathcal G_Q,\ y\in\mathcal G_D\), propagated coherently, and let \(m\) be the gcd of the nonempty set of observed slopes \(16^s(16^h-1)\). Each test requires its slope times \(x-y\) to be integral. Bézout gives \(x-y\in\mathcal G_m\). Thus the exact admissible set of old classes is
\[
 \mathcal G_Q\cap(\mathcal G_D+\mathcal G_m)
       =\mathcal G_{\gcd(Q,\operatorname{lcm}(D,m))}.                \tag{10}
\]
The sum of the two grids is the grid of their lcm; every member has a decomposition, so the count is sharp including noncoprime factors. For D2, \(\gcd(D,Q)=1\), giving \(\gcd(Q,m)\) classes. With offsets zero and lags \(h_1,\dots,h_k\), this is \(\gcd(Q,16^{\gcd(h_1,\dots,h_k)}-1)\) by the Euclidean algorithm. Offsets do not affect its odd factors since \(Q\) is odd. In particular a lag-one signed comparison suffices on **every** BA-260 grid because \(15\) is a unit modulo \(Q\). Lag three at \(Q=143\) retains 13 classes; a lag-one comparison there retains one.

For one lag at entry, the minimum defect for a specified old class is exactly
\(\|D'a_h j/Q\|/D'\), where \(D'=D/\gcd(D,a_h)\). Multiplication by \(a_h\) maps \(\mathcal G_D\) onto \(\mathcal G_{D'}\), proving the formula by nearest-grid distance. When \(D\) is coprime to \(Q\) and \(Q\nmid a_h\), its smallest positive value across old classes is \(\gcd(Q,a_h)/(QD')\). These are sharp separation statements about changes in observed lags. Absolute rounding at a literal BBP row recovers a unique phase. Neither the count (10) nor the pole separation (9) supplies a frequency bound on that phase's own lag distances. [D2, Corollaries 2–3 and Proposition 4](w1-d2-pi-cofactors-astra.md#2-which-common-shifts-survive) · [Phase 55, single-lattice signed slopes](../phase55/w2-ex-pi-bbp-exchange-astra.md#3-cofactors-and-poles-in-aligned-bbp-heads)

## 6. Exact replay and scope

**Finite certificate.** The [standalone verifier](../../scripts/phase57_w2_ex_log_pi_astra.py) encloses both constants using integer and rational operations. It encloses the finite D2 polynomials by directed dyadic multiplication. Independent enclosures use \(2\operatorname{atanh}(1/3)\) for the logarithm, the sparse series for its core, and \(16\arctan(1/5)-4\arctan(1/239)\) for \(\pi\). For the last identity, \(\tan(2\arctan(1/5))=5/12\), \(\tan(4\arctan(1/5))=120/119\), and subtraction of \(\arctan(1/239)\) gives tangent one in the first quadrant.

- All 364 positive even rows through \(i=728\) pass the all-start unwrapped lift check. All 87 single-term rows pass the independent, full unwrapped odd-numerator check (1), both forms of (2), and the signed check (3). In the complete \(B_{243}\), 57 selected rows yield 14 raw and 13 corrected hits. This overlaps the Hail engine's broader finite run of 3,280 even rows, 846/845 raw/corrected hits and 206/205 on its 770 single-term rows. [Wave I Hail certificate](w1-hail-engine-sol.md#c1-and-c2--the-dyadic-coordinate-of-the-logarithm)
- At \(q=243\) the BA-260, atanh-only and four-companion origins have zero corrected hits over their respective 62, 62 and 31 starts. The genuine counts on the same starts are 13, 13 and 6. All three shifts have nontrivial reduced circle order, including order \(106402857894858299856353\) for C2's four-companion shift. A literal \(F_{\log}(P,8)\) term lattice with the respective grid as mask suffices for the exact veto at entry; the larger depths in (1) serve absolute recovery. The prior Hail comparison of BA-260 and literal starts at \(q=243,729,2187\) gave \(0/0/0\) versus \(13/50/139\).
- On \(0\le n<192\), 186 nonempty bands give 2,982 individual one-coefficient witnesses. The forward and reverse D2 floors pass at all 192 rows. In particular the reverse floor reconstructs each entire \(B_n\) using the band residue, the coprime head and future coefficients. There are 178 tested fixed-prime top-depth pairs \((n,p)\). At lags 1, 5 and 11, all overlapping prime/row/lag triples give 6,930 retained poles and 32 cancellations. The code also forms exact rational cross differences at selected cuts using \(F(P,8)\). For threshold \(1/8\) the actual counts are \(138,132,128\) and the counts on the rational centers are \(135,133,127\), with respectively \(191,187,181\) eligible pairs.
- One nonzero BA-260 shift on 25 successive BBP rows preserves the new varying prime band and the stated finite \(2,3,5\) tests. Exhaustive enumeration checks 1,622 instances of (5) and 468 of (10), including shared factors. Twelve small atanh stages test persistence of the complete difference-denominator history. These stages do not instantiate the very large recursive packets of (4); that assertion follows from the proof.

From the repository root run either command.

~~~sh
python -I -B scripts/phase57_w2_ex_log_pi_astra.py
python -I -B -O scripts/phase57_w2_ex_log_pi_astra.py
~~~

Windows AMD64 CPython 3.13.13 and Hail Linux x86_64 CPython 3.14.4 ran both modes on identical source bytes. Hail used an anonymous memory file over SSH. All four processes exited 0 with byte-identical ASCII/LF stdout and empty stderr. The embedded AST audit has nine negative controls for inexact construction and literals, division, power syntax and removable assertions.

- Script, 16,170 bytes, SHA-256 `9e3e41ae1399300d26eea4e73598eed36a0536e73505ec0322d76c9072991679`.
- Stdout, 859 bytes, SHA-256 `a78dc241911e9f6314809555275dc9ab6a3aba87b52e4eeb535aa6da59c6843c`.
- Stderr, zero bytes, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

The new arguments received author self-review. Cross-model review is not independent human peer review. **Open.** OB-07, OB-12, \(D^-(\ln 2;4)<1\) and \(D^-(\pi;16)<1\). Exact identification of an orbit assigns the requested observations to that orbit; a theorem about their unbounded frequency requires the counting implication specified above.
