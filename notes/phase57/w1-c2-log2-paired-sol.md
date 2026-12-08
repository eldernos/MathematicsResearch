# Phase 57 Wave I · Same-shift pairs for literal ln 2

**Target quantifiers.** Find a fixed \(\gamma>0\) and infinitely many complete \(B_q\), \(q=3^m\), with at least \(\gamma q\) corrected fourth-label hits, or a fixed positive upper prefix density of such hits. The start is \(i=2n\) in every representation. Under the inherited discrepancy transfer, the respective bounds are \(D^-(\ln 2;4)\le1-\gamma/8\) and \(D^-(\ln 2;4)\le1-3\lambda/16\). [Phase 56 transfer](../phase56/w2-ex-log-pi-cofactors-astra.md#5-transferring-the-digit-test-and-specifying-the-discrepancy-gap)

**Previous best.** BA-260 excludes every fixed nonzero rational shift eventually with the fresh absolute Taylor congruences. A packet-dependent shift can pass every fresh anchor and the Taylor quotient congruences on a proportional subwindow with zero corrected hits. Carrying all earlier absolute anchors into a fixed unwrapped tube can restore uniqueness. [BA-260](../phase56/w2-ex-log-pi-cofactors-astra.md#4-a-logarithm-window-passing-all-of-its-fresh-absolute-anchors)

**First missing implication.** A nonzero CRT residue of the head difference gives separation on its rational grid. It gives no bound on the number of literal starts where the signed remainder occupies the quarter prescribed by the core.

**New input.** Four companion series on the same binary shift, with explicit absolute error bounds and an exact formula for restoring the complementary Taylor numerator. Their simultaneous lattice tests remove an exponentially large fraction of the BA-260 candidate origin classes.

**Surviving control.** A single explicit origin on the smaller common grid preserves the fresh absolute Taylor anchors, all the stated companion quotient congruences, every same-shift head difference and every signed tail error. It has zero corrected hits on a proportional subwindow of every sufficiently late packet. The unshifted companion heads and their absolute enclosures determine different data.

**Smallest worthwhile theorem.** A comparison of the Taylor head with all four companions reduces the BA-260 ambiguity exactly to the rough part of \(E_{\lceil i_0/3\rceil}\) at the initial row \(i_0\). The reduced grid still admits the zero-hit construction on every initial subwindow of length \(\lfloor c i_0/2\rfloor+1\), for fixed \(0<c<1/3\) and sufficiently large \(q\). With the atanh companion alone the range is \(0<c<2/3\). The literal hit-density target remains **Open**.

Track C2 starts at \(\mathtt{4b81542ecccd4a93427e3f1e45fbecca6b431c0b}\). The distinction between a finite empirical law on matched starts and a bound on the selected orbit follows the earlier common-information and same-shift comparisons. [Phase 32](../phase32/coupled-information.md) · [Phase 52](../phase52/w2-ex-log-same-shifts-astra.md#2-the-225-mixed-sums-at-these-shifts)

## 1. Signed comparisons at the literal shifts

**Paper proof.** Let \(x=\ln 2\), \(S=\sum_{a\ge1}2^{-3^a}/3^a\), and \(R=x-S\). At binary shift \(i=2n\), use

\[
 E_i=\operatorname{lcm}(1,\ldots,i),\quad
 H_i=\sum_{k=1}^{i}\frac{2^{i-k}}k,\quad
 G_i=\sum_{3^a\le i,\ a\ge1}\frac{2^{i-3^a}}{3^a},\quad
 Y_i=H_i-G_i .
\]

Set \(B_q=[(q+1)/2,(3q+1)/2)\cap\mathbb Z\) and \(b_n=[\lfloor3G_{i+2}\rfloor]_4\). Here \([z]_d\) denotes least nonnegative residue for an integer \(z\). The true hit condition is \([\lfloor4\cdot2^iR\rfloor]_4=b_n\). On \(B_q\), \(qG_i\) is an integer prime to 3, since the term of index \(q\) contributes a power of 2 modulo 3. For \(C_i=2^iS-G_i\), retaining its first omitted term and bounding all later indices by the geometric tail yields

\[
 \frac{2^{i-3q}}{3q}<C_i<\frac{2^{i-3q+1}}{3q}.
\]

On these starts \(i\le3q-1\), so the first omitted term is at most \(1/(6q)\). The contribution from indices at least \(9q\) is at most \(2^{-6q}/(9q)\), and hence \(C_i<1/(5q)\). This improved bound applies at \(i+2\) using the latest ternary power at that row. As \(3G_{i+2}\) lies on its corresponding \(1/q'\) grid, the positive tail cannot change its floor. Thus \(b_n\) is also \([\lfloor12\cdot2^i S\rfloor]_4\). The core has clearance \(>1/(20q)\) from every quarter at shift \(i\), by \(1/(4q)-1/(5q)=1/(20q)\).

For the total Taylor tail \(T_i=2^ix-H_i\), at any integer lookahead \(t\ge0\) put

\[
 T_i^-=2^{-t}H_{i+t}-H_i,\qquad
 T_i^+=T_i^-+\frac{2^{-t}}{i+t+1}.
\]

Then \(T_i^-<T_i<T_i^+\). The true remainder is \(Y_i+T_i-C_i\). It has strictly positive Taylor remainder tail \(T_i-C_i<1/(i+1)\), directly from the retained index set.

**The companion series (Paper proof).** With \(r=\lceil i/3\rceil\), the first companion is

\[
 A_i=2^i\sum_{m=0}^{r-1}\frac{2}{3(2m+1)9^m},\qquad
 F_i^{A}=3\cdot9^{r-1}\operatorname{lcm}(1,3,\ldots,2r-1).
\]

The factor \(1/3\) in the task's atanh example is required. Integrating \(2/(1-z^2)\) from 0 to \(1/3\) gives the displayed coefficients and \(\ln((1+1/3)/(1-1/3))=\ln 2\). Its error \(U_i=2^ix-A_i\) is strictly between \(e=2^{i+1}/(3(2r+1)9^r)\) and \(9e/8\). These are the first omitted term and its geometric majorant.

The three other companions use weighted nodes \((w,a,b)\) representing \(w\ln(b/(b-a))\). Their node lists and cuts are

1. Machin \((1,1,9),(2,2,27),(4,1,10)\) with \(r=\lceil i/3\rceil\).
2. Signed Machin \((7,1,10),(-2,1,25),(3,1,81)\) with \(r=\lceil i/3\rceil\).
3. Binary split \((1,1,3),(1,1,4)\) with \(r=\lceil2i/3\rceil\).

For each list the product of \((b/(b-a))^w\) is exactly 2. The scaled head is \(A_i=2^i\sum_{(w,a,b)}\sum_{k=1}^r w a^k/(kb^k)\). If \(L_0=\operatorname{lcm}_{(w,a,b)}b\), the scaled coefficient lattice \(F_i\) is

\[
 F_i=\frac{E_r L_0^r}{\gcd(E_r L_0^r,2^i)}.
\]

For each node put \(e=2^i w(a/b)^{r+1}/(r+1)\). Its signed tail lies strictly between \(\min(e,be/(b-a))\) and \(\max(e,be/(b-a))\). Sum the lower and upper endpoints to obtain \(U_i^-<U_i<U_i^+\). In the signed Machin list even the lower endpoint is positive, since \(7(1/10)^{r+1}>(25/24)\,2(1/25)^{r+1}\). These are absolute scaled bounds. For the first three companions they tend to zero at least geometrically, since \(2^i\le8^r\) and the largest node or atanh ratio is \(1/9\). For the split, \(2^i\le 2^{3r/2}\) and the largest ratio is \(1/3\).

**Signed carry and coverage (Paper proof).** For each companion take the total interval \((A_i+U_i^-,A_i+U_i^+)\), also available independently of the Taylor interval \((H_i+T_i^-,H_i+T_i^+)\). Intersect any collection of total intervals, subtract \(G_i\), then subtract \((C_i^-,C_i^+)\) to get an open remainder interval \((a_i,d_i)\). Its possible absolute quarter indices are \(\lfloor4a_i\rfloor,\ldots,\lceil4d_i\rceil-1\). A singleton \(k\) covers that start and certifies a hit exactly when \([k]_4=b_n\). The clearances to the lower and next upper boundaries are \(a_i-k/4\) and \((k+1)/4-d_i\). For a raw head \(Z\) the exact distance to the next quarter is \((\lfloor4Z\rfloor+1)/4-Z\), including when \(Z\) is on a boundary. For a companion remainder head \(Z=A_i-G_i\), the signed correction is \(U_i-C_i\) and may go in either direction. For \(Z=Y_i\) it is \(T_i-C_i>0\). This supplies the exact test before any reduction modulo 1.

## 2. Which numerator information survives

**Paper proof.** For one companion let \(F=F_i\), \(E=E_i\), \(L=\operatorname{lcm}(E,F)\), \(B=FA_i\), and \(D=L(H_i-A_i)\). Both \(B\) and \(D\) are integers. The difference satisfies

\[
 U_i^- -T_i^+ < D/L < U_i^+-T_i^- .
\]

Fix a prime \(p\). If the reduced head denominators have unequal \(p\)-adic exponents, the higher exponent \(h\) is retained in the difference. In \(p^h(H_i-A_i)\bmod p\), the term from the smaller exponent vanishes while the other term is a unit with its original sign. Equivalently, for an ambient block \(p^a\parallel L\), the residue of \(D\) modulo \(p^a\) is obtained from \(p^a(H_i-A_i)\) by multiplying by \(L/p^a\), a unit. Examples in the two directions are as follows.

- A Taylor-only prime \(i/2<p\le i\) with \(p\nmid F\) has \(p(H_i-A_i)\equiv2^{i-p}\bmod p\), since index \(p\) is the sole Taylor term with such a pole. The atanh lattice has no \(p\)-factor for \(p>3\) and \(p>2r-1\), and either Machin lattice has none for \(p>5\) and \(p>r\).
- For atanh at \(2r-1=3^a\), the unique top 3-pole is the last term, of exponent \(2r-1+a\). This eventually exceeds \(v_3(E_i)\), since \(i\le3r\). Such cuts occur at infinitely many even \(i\). For the first Machin formula at \(r=3^a\), its \((2,2,27)\) node has the unique top 3-pole of exponent \(3r+a\). At \(r=5^a\), its \((4,1,10)\) node has the unique top 5-pole of exponent \(r+a\). Earlier terms have smaller base exponent and no larger index valuation. The other nodes at these prime powers also have smaller valuations of their denominators. Both comparisons give companion-only depth for all sufficiently large cuts in their indicated families.

For the fully restored difference the exact raw circle separation is \(\min([D]_L,L-[D]_L)/L\). If only \(D\bmod M\) is known for \(M\mid L\), with residue \(u\), its minimum among all compatible grid phases is \(\min(u,M-u)/L\). Indeed the numerator can vary by multiples of \(M\), and \(L\mathbb Z\) is contained in \(M\mathbb Z\). A sole pole forces strict separation, at least \(1/L\). This gap can be much smaller than a quarter-boundary distance. Moreover, the signed correction to the *difference* is exactly \(T_i-U_i=-D/L\), as both heads approximate the same total. A separation of the raw heads supplies no nonzero separation between the two corrected totals.

### Wave II exchange with C1 and D2

**Paper proof.** At \(i=2n\), send \((E,F,L,B,D,G_i,U_i^-,U_i^+,T_i^-,T_i^+,C_i^-,C_i^+,b_n)\), retaining the unwrapped value of \(D\) when available. The exact numerator \(V_i=[E Y_i]_E\) is

\[
 V_i=\left[\frac{D+(L/F)B-LG_i}{L/E}\right]_E .
\]

The numerator in this expression is divisible by \(L/E\). Divide before reducing modulo \(E\), or reduce the numerator modulo \(L\) before dividing. For a block \(M\mid E\) with \(v=V_i\bmod M\) and \(Q=E/M\), the missing lift is \(j=[(E Y_i-v)/M]_Q\). Its absolute precursor \(J=(E Y_i-v)/M\) lies strictly between \(\ell\) and \(u\), defined by

\[
 \begin{aligned}
 \ell&=Q(A_i-G_i+U_i^- -T_i^+)-v/M,\\
 u&=Q(A_i-G_i+U_i^+-T_i^-)-v/M .
 \end{aligned}
\]

The least admissible integer is the floor of the lower endpoint plus one, and the greatest is the ceiling of the upper endpoint minus one. When these agree, \(V_i=v+M[J]_Q\). At every literal start arbitrary known \(v\) can be completed by sufficiently deep cuts. For example, choose \(t\) with \(2^t>4Q\) and use atanh at any \(r\) with \(3r\ge i+t+2\). The Taylor endpoint width is less than \(2^{-t}\) and the atanh width is less than \(2^{-t}\), since \(9^r\ge 2^{3r}\). Thus the lift interval has width less than \(1/2\) and contains the unique absolute integer \(J\). This exact reconstruction consumes the extra Taylor tail terms and atanh numerator. It leaves open an estimate for the placement of \(V_i\) in the designated moving cells on infinitely many packets.

## 3. BA-260 against the joint lattices

**Theorem (Paper proof).** Let \(q=3^m,\ m\ge2,\ i_0=q+1,\ r_0=\lceil i_0/3\rceil\). Write \(E_j^{>7}\) for the part of \(E_j\) coprime to 210. Within the BA-260 origin grid \(Q_0=E_{i_0}^{>7}\) at the start \(i_0\), use one shift \(\Delta=j/(2^{i_0}Q_0)\) for the total, remainder and all four companion heads. Membership in every companion coefficient lattice at the initial row, or at all rows \(i_0+2s\) simultaneously, is equivalent to

\[
 j\equiv0\pmod{Q_0/Q_*},\qquad Q_*=E_{r_0}^{>7}.
\]

Indeed the rough parts of the two Machin lattices at \(i_0\) are exactly \(E_{r_0}^{>7}\). Atanh's odd lcm contains every odd prime power through \(r_0\), and the split's lcm contains \(E_{r_0}\). These rough components persist because the cuts are nondecreasing, and scaling by 2 only affects the dyadic part. In the one-companion atanh case replace \(Q_*\) by \(E_{2r_0-1}^{>7}\), since odd prime powers through that cut all occur in the odd lcm and \(2r_0-1\le i_0\). In each case the entire grid preserves the corresponding quotient congruences on the companion numerators modulo \(F_i/Q_*\). The shift changes such a numerator by a multiple of \(F_i/Q_*\), and changes the Taylor numerator by a multiple of \(E_i/Q_*\).

The proportion of old origin classes retained in the comparison with all four companions is \(Q_*/Q_0\le (i_0+1)i_0^4 2^{2r_0-i_0}\). The lower bound \(E_j^{>7}\ge 2^j/((j+1)j^4)\) is the binomial bound of BA-260. For the upper bound \(E_j\le4^j\), \(E_j\) divides \(E_{\lceil j/2\rceil}\binom{j}{\lfloor j/2\rfloor}\), because there is at most one power of any given prime in \((\lceil j/2\rceil,j]\) and it contributes a factor of that prime to the binomial. Start the induction at \(j=1\). Bound the middle binomial by \(2^j\) for even \(j\) and by \(2^{j-1}\) for odd \(j\) where there are two equal middle coefficients. This exponential veto counts allowable residue classes. The specific BA-260 nearest-grid representative on each packet is a designated class with no uniform sampling hypothesis.

**The surviving family (Paper proof).** For any fixed \(0<c<1/3\), let \(W=\lfloor c i_0/2\rfloor\) and test every start \(n=i_0/2,\ldots,i_0/2+W\). In the atanh-only comparison the same proof allows \(0<c<2/3\). Put \(K=9\prod p\) over primes whose first or second Taylor anchor row is in the window, equivalently \(i_0-1\le p\le i_0+2W+1\) with \(p>3\). Each exceeds \(i_0\), since \(i_0-1\) is composite and \(i_0\) even. Thus \((K,Q_*)=1\). With \(\nu=\lfloor Q_*2^{i_0}x+1/2\rfloor\), use the explicit alternative origin

\[
 j_*=K[-\nu K^{-1}]_{Q_*},\qquad \Delta_*=\frac{j_*}{2^{i_0}Q_*}.
\]

An additive multiple of \(K Q_*\) in \(j_*\) may be used to ensure the origin is nonzero. This preserves all phases and congruences. The absolute Taylor anchors from BA-260, writing \(U_j^{\rm Tay}=2^{-j}Y_j\), \(\sigma=2^{-(p-1)}G_{p-1}\) and \(f_p=(2^{p-1}-1)/p\), are

\[
 U_{p-1}^{\rm Tay}\equiv f_p-\sigma\pmod p,\qquad
 pU_{p+1}^{\rm Tay}\equiv \tfrac12+p(\tfrac12 f_p+\tfrac14-\sigma)\pmod{p^2}.
\]

These are congruences of rationals with denominators prime to \(p\). The first identity follows from the binomial expansion of \((1-1/2)^p\), using \(\binom pk/p\equiv(-1)^{k-1}/k\bmod p\). The second follows by adding the terms at \(p,p+1\) and using \(2^{-p}\equiv(1-pf_p)/2\bmod p^2\). The translated left sides change by \(\Delta_*\) and \(p\Delta_*\). Both anchors pass since \(\Delta_*\in p\mathbb Z_{(p)}\), and the mod-nine origin constraint passes since \(\Delta_*\in9\mathbb Z_{(3)}\). The same construction permits every old class modulo \(Q_0\) before imposing the companion lattices, since \(K\) is a unit modulo \(Q_0\).

At row \(i_0+2s\) each head gains the same \(4^s j_*/Q_*\). The Taylor recurrence, common head differences, every signed tail error relative to \(x+\Delta_*\) and the stated companion and Taylor projections therefore persist. The translated total lies within \(4^W/(2Q_*)\) of zero modulo 1 on all visited starts. The bound for \(E_j^{>7}\) makes this less than \(1/(20q)\) for all sufficiently large \(q\), using \(j=r_0\) with all four companions and \(j=2r_0-1\) for atanh alone.

By the core clearance the translated true remainder has exactly the digit of \(-2^iS\) at each row. This is the zero fixed-point predictor and differs from \(b_n\) by the fourth-label rule. Thus all corrected-hit indicators are zero on the visited starts. The comparison has reduced the permissible grid while retaining a single avoiding origin across the packet. This model fixes the actual core throughout. It shifts the absolute companion enclosures along with their heads. Requiring any one exact literal companion numerator with its unshifted head would force the zero translate. The all-past-anchor conclusion of Phase 56 is also stronger than the fresh tests in this construction.

## 4. Lambert positive control

**Paper proof.** At \(N\ge2\) let \(d_0\) be the largest power of 2 at most \(N\), and \(J=2^{d_0/2}+1\). For any prime divisor \(p\) of \(J\), the order of 2 modulo \(p\) is \(d_0\). With \(1\le d\le N<2d_0\), exactly \(d=d_0\) supplies a pole at every such prime. The other factor \(J-2\) of \(2^{d_0}-1\) is a unit modulo \(J\). At either origin \(s=0,5\), the modular Lambert heads \(H_\ell=\sum_{d\le N} d^\ell 2^{(N+s)\bmod d}/(2^d-1)\) satisfy \(JH_\ell\equiv -d_0^\ell 2^{(N+s)\bmod d_0}/2\bmod J\). The difference \(H_3-d_0^2H_1\) cancels the whole factor \(J\). Increasing the multiplier by one retains all of \(J\), since the uncancelled term has unit numerator after clearing \(J\). This is exact composite-modulus cancellation before the boundary test.

The omitted first powers contribute the integer \(2^s\sum_{k\ge1}((N+k)^3-d_0^2(N+k))2^{-k}\), since the geometric sums of \(1,k,k^2,k^3\) at \(1/2\) are \(1,2,6,26\). After removing that integer, the signed residual is

\[
 2^s\sum_{d>N}\frac{d(d^2-d_0^2)}{2^{d-N}(2^d-1)}>0.
\]

The paper bound after the first 16 terms is \((88/27)(N+17)^3 2^{s-N-32}\), by the positive \(d^3\) majorant and the geometric cubic sum. The verifier computes the two separate heads and the termwise combination independently of one another. It checks each cancelled and retained \(J\) and then compares the raw and corrected binary boundary indices. [Phase 56 positive control](../phase56/w1-log-pi-paired-sol.md#i-lambert-known-answer-control)

## 5. Exact replay and interpretation

**Finite certificate.** The [standalone verifier](../../scripts/phase57_w1_c2_log2_sol.py) audits its AST and rejects floating-point and complex literals and casts, true division, and assertions. Every arithmetic operation in the replay uses integers or exact fractions. The finite assertion covers all 363 literal starts in the complete packets \(q=3,9,27,81,243\). An independent deeper Taylor interval and a separate Stoneham sum certify the comparison digit. For each literal row the empirical variable is the pair of the actual fourth label \(b_n\) and the set of feasible actual remainder digits from the selected signed tube, under uniform measure on the indicated packet. A covered start contributes to the joint hit count only when its feasible set is a singleton equal to \(b_n\). The denominators for these counts are the full packet sizes. No marginal or information estimate is used to infer hits.

**Finite certificate.** In packet order \(3,9,27,81,243\), the Taylor tube after core subtraction covers \(2,7,25,81,240\) starts and certifies \(0,2,12,24,55\) hits. Each companion independently covers all starts and certifies \(0,2,12,24,56\) hits, as does the intersection. The deep brackets give a lower bound \(2510605/2^{32}\) for the minimum distance to the next corrected boundary across all starts. The raw quarter index changes after correction at seven Taylor starts and one split start. Atanh and both Machin raw indices already agree with the corrected indices in this range. The short atanh cut with the native Taylor tail bounds uniquely recovers the rough complementary numerator at five starts. The high-precision reconstruction recovers it at all 363. Each pair has a witnessed Taylor-only fresh pole on 359 rows and a witnessed companion denominator exponent strictly above the corresponding Taylor lattice exponent on all 363 rows.

For the BA-260 control at \(q=243\), the published translate passes 20 fresh anchors and has zero raw and corrected hits on starts \(122,\ldots,183\). Every companion individually vetoes that origin at the initial row \(i=244\). The least prime with insufficient denominator exponent is 13 for atanh and split and 11 for both Machin variants. Replacing the origin by the paired-grid construction with atanh gives zero raw and corrected hits on those same 62 starts, preserving all 20 anchors. The construction with all four companions gives zero raw and corrected hits on starts \(122,\ldots,152\), preserving all nine fresh anchors there. The atanh and simultaneous grids have 208 and 94 bits, and the reduced unscaled alternate origin denominators have 447 and 320 bits, respectively.

For Lambert at \(N=2,\ldots,511\), including \(J=2^{32}+1\) divisible by 641, the wrong multiplier retains the whole \(J\) on all rows. The correct multiplier leaves a nonintegral restored cofactor on 508 starts at each origin. The positive residual crosses the next binary floor on 10 starts at origin 0 and 16 at origin 5.

From the repository root the two replay commands are

~~~sh
python3 -I -B scripts/phase57_w1_c2_log2_sol.py
python3 -I -B -O scripts/phase57_w1_c2_log2_sol.py
~~~

Both modes ran on Hail (Linux x86-64, CPython 3.14.4), using the same local source bytes via an in-memory file. The two runs completed in 51,483 and 52,850 milliseconds, respectively. Both exited 0 with empty stderr and byte-identical 1,084-byte ASCII stdout with LF endings.

- Script SHA-256 \(\mathtt{5edc03ccbb9e5de841dc01205a9ea3244e6dcab306fd909eff59ef1939721c18}\).
- Stdout SHA-256 \(\mathtt{43c3952364c344aa75d7e1ddb8ee6ca40fbebfa3deed293e2934fa9d9d5dcfbf}\).

**Open.** The projected certificates do not supply a positive lower bound on the joint hit count as a proportion of infinitely many literal complete packets. The finite checks, the analytic lattice veto and the translated models concern their stated domains. This paper and computation received self-review. Cross-model review is not independent human peer review.
