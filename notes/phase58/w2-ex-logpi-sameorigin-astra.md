# A signed same-origin test for π and ln 2

Phase 58, Wave II, Tracks B and D. Base revision <code>cfe6a7ed4c0e967e710e0cd3be28db5c11006695</code>.

**Paper proof.** A fixed one-sided arctangent enclosure of width at most \(16^{-N}\) determines the signed lag-\(h\) threshold counts for the first \(N\) hexadecimal shifts of π to within **one start**, simultaneously on every subinterval at each specified lag. A carry can reverse many signs of small displacements. It can change membership in the positive or negative quarter-distance test at only one start. On the logarithm removal window the single-slot prime residues further reduce the unknown modulus, from \(M_j/q\) to \((M_j/q)/U\) for the overlapping prime product \(U\). One coherent avoiding origin still passes the enlarged tests on both sides of the 5-insertion.

**Finite certificate.** Among all adjacent pairs of the first 128 hexadecimal shifts of π, 34 signed displacements are below \(-1/4\) and 33 are above \(1/4\). For the first 169 quaternary shifts of \(\ln 2\) the counts are 42 and 43. Using all the distances gives \(D_{128}(\pi;16)\le74927/100000\) and \(D_{169}(\ln 2;4)\le74645/100000\). On the 29 adjacent pairs internal to the logarithm removal window at \(q=243\), the literal total gives 9 negative and 7 positive hits. A single translated total gives zero there and still preserves all 721 overlapping prime incidences.

**Open.** A positive lower bound for the fraction of literal separated pairs on unbounded prefixes remains missing for both constants. The signed comparisons below identify the origin when their unwrapped accuracy increases. A finite list of comparisons can admit a different fixed real with discrepancy tending to one, even when every tested BBP head is literal.

## 1. One enclosure for a whole hexadecimal word

Write \(\langle z\rangle=z-\lfloor z+1/2\rfloor\in[-1/2,1/2)\) and \(\|z\|=|\langle z\rangle|\). Digits are greedy, with the first fractional digit at shift zero. Fix the **same** \(F=F(P,t)\) at all starts, where \(0<\pi-F<2^{-t}\). Explicitly, put \(u=2^{t+3}P\), \(m=2\lceil(t+4)/4\rceil\), \(A_m(x)=\sum_{k=0}^{m-1}(-1)^k x^{2k+1}/(2k+1)\). Then \(F=4(A_m(u/(2u+1))+A_m(u^2/(3u^2+3u+1)))\). Its summand denominators are coprime to \(P\). One can take \(P\) to contain the entire BBP coefficient lcm on the prefix. The counting argument also works with a single certified Machin enclosure. [GF-509, Theorem 1](../phase57/w1-d2-pi-cofactors-astra.md#1-a-denominator-profile-chosen-before-evaluating-the-angles)

**Paper proof.** For an open interval \(I=(l,r)\), a positive integer multiplier \(L\), radix \(b\), and word length \(m\ge1\), set \(s=Lb^m\). The possible unwrapped terminal integers \(\lfloor sx\rfloor\), \(x\in I\), are precisely

\[
 A=\lfloor sl\rfloor,\quad A+1,\ldots,\quad B=\lceil sr\rceil-1.
 \tag{1}
\]

Indeed the cell \([k/s,(k+1)/s)\) meets \(I\) exactly when \(k<sr\) and \(k+1>sl\). The \(m\) fractional digits of \(Lx\) are the base-\(b\) digits of \(k\bmod b^m\), padded on the left. Thus the exact number of words is \(\min(b^m,\lceil sr\rceil-\lfloor sl\rfloor)\). For \(I=(F,F+\varepsilon)\) of arbitrary width it is at most \(\min(b^m,1+\lceil s\varepsilon\rceil)\). In particular \(s\varepsilon\le1\) gives one or two words. A symmetric estimate \(|x-F|<\varepsilon\) has width \(2\varepsilon\) and can give three words even when the radius is below one cell. Exact upper boundaries in (1) matter.

Use \(b=16,L=1,m=N\) for the digit word of π. For the signed displacement between starts \(n\) and \(n+h\) use

\[
 L=16^h-1,\qquad m=N-h,\qquad
 d_n(x)=\langle16^n Lx\rangle,\quad 0\le n<m,\quad 1\le h<N .
 \tag{2}
\]

The \(n\)-th digit of \(Lx\) quantizes the genuine signed displacement at the original pair. Digits 4 through 7 mean \(d_n\in[1/4,1/2)\). Digits 8 through 11 mean \(d_n\in[-1/2,-1/4)\). To include exact equality at \(-1/4\) for a rational control, also admit digit 12 when \(16^{n+1}Lx\) is integral. The literal constants and the irrational controls below avoid all these boundaries. The precise **real-valued** displacement vector varies continuously away from its wraps and takes infinitely many values on every open enclosure. Formula (1) counts its hexadecimal encoding. For a coarser threshold alphabet one maps the integers in (1) to their threshold strings and removes duplicates.

Here \(s=16^N-16^{N-h}<16^N\), so the **original** width \(16^{-N}\) suffices for each lag. At coarser width use (1) with this \(s\). A paired-window query must use one \(k\) for the whole word. Across different multipliers, a proposed list \(k_d\) is jointly possible exactly when \(I\cap\bigcap_d[k_d/s_d,(k_d+1)/s_d)\) is nonempty, using integer lifts for wrapped words. This keeps the BBP and arctangent measurements on a single real.

For example, the **joint** native and lag-\(h\) encoding can have three possibilities at fine precision. The unwrapped joint count is one plus the number of distinct grid boundaries of either scale strictly inside \(I\), since crossing any such boundary increases at least one terminal integer. For \(N=2,h=1\), an interval of width below \(1/256\) enclosing both \(1/256\) and \(1/240\) and no other grid boundary gives the joint pairs \((0,0),(1,0),(1,1)\). For one multiplier separately the original two-word bound applies.

**What a disagreement proves.** With adjacent terminal integers, addition of one increments one digit and changes its trailing fifteens to zeros, allowing a carry through the entire fractional word. If the candidates disagree at start \(j\), then every later digit of the lower candidate is 15 and every later digit of the upper one is 0. For the word of \(Lx\), put \(v=\{16^m Lx\}\). At \(j<n<m\) the actual signed displacement is respectively \(-16^{n-m}(1-v)\) or \(16^{n-m}v\). Both are below \(1/4\) in magnitude. Reading each candidate with the digit lookup above, the two indicator strings differ in at most **one** position for either threshold sign and for their union. Either candidate count is within one of the literal π count on every subinterval. The argument handles a carry through the entire word, when both counts agree. A pure sign test, which also distinguishes tiny positive and tiny negative values, can differ on the full suffix.

For the digit word of \(x\) itself the same carry implies a stronger signed formula on pairs wholly inside the tail. Put \(v=\{16^Nx\}\). If \(j<n<n+h<N\), their displacement is either \(-(16^h-1)16^{n-N}(1-v)\) on the lower word or \((16^h-1)16^{n-N}v\) on the upper word. Both values already lie inside \((-1/16,1/16)\). This follows by multiplying the common terminal fraction through the constant suffix. An ambiguous early digit can certify many *small* displacements. Track B's different consequence, a positive match count on such a suffix, uses the independently counted labels 0 and 3 of its Stoneham core. [Track B, §3](w2-ex-log-b1b2-astra.md#3-a-fixed-rational-test-for-the-whole-word)

For coarser precision, discard \(d\) terminal digits until \(Lb^{m-d}\varepsilon\le1\). When such a \(d\) exists, the spread of each threshold count is at most \(\min(m,d+1)\), by applying the carry result to the shorter word. There is also a bound for the actual unnormalized distance sum at any two origins in \(I\). The circle distance to zero is 1-Lipschitz, so the difference in sums is at most \(L\varepsilon(16^m-1)/15\), which is below \(1/15\) at original prefix precision. None of these bounds prescribes the value of the count.

## 2. Two unadjusted signed comparisons and the sparse π control

Write \(c_k=4/(8k+1)-2/(8k+4)-1/(8k+5)-1/(8k+6)\), \(H_n=\sum_{k=0}^n16^{n-k}c_k\), \(E_n=\mathrm{lcm}_{k\le n}\mathrm{den}(c_k)\). The coefficients give \(16^n\pi=H_n+\tau_n\), with \(0<\tau_n<1/(15(n+1)^2)\). The identity is the external input for the BBP interpretation. [Bailey, equation (1)](https://www.davidhbailey.com/dhbpapers/bbp-formulas.pdf) · [Tail bound and unique BBP slots](../phase57/w2-ex-log-pi-astra.md#4-an-exponentially-large-block-of-single-bbp-terms)

**Paper proof.** The signed comparison at a row is \(H_n-16^nF\), unwrapped. Track D's modified head is \(H_n+V_n\), where \(V_n=16^{n-a}A_a\) on the packet starting at \(a\). At a fixed \(F\) the signed residual changes by **exactly** \(V_n\). Thus exact equality on either tested window forces \(V_n=0\) at every tested row. For a single propagated lift \(A_a=z/G\) and allowed unwrapped errors \(\delta_n\ge0\), the exact admissible lifts have

\[
 |z|\le G\min_{n\ \mathrm{tested}}16^{a-n}\delta_n.
 \tag{3}
\]

This is one integer shared by both windows in that packet. On different packets the designated lifts must satisfy their respective tests against the same \(F\). If only the circle residual is compared, equality requires \(16^{n-a}A_a\in\mathbb Z\). Track D's entry moduli are odd, so this still rejects every nonintegral entry class. If instead both heads are translated, the rational adjustment \(16^{-a}A_a\) to \(F\) cancels the residual exactly. At an insertion a propagation identity for the two errors records that cancellation. Its absolute value relative to the **unadjusted** head remains measurable. [Track D, §4](w1-d-euler-pi-astra.md#4-a-common-origin-counterexample-with-the-exact-bbp-lcm-at-every-row)

A signed **lag-only** head test compares \(H_{n+h}-H_n-(16^{n+h}-16^n)F\). Its residual changes by \(V_{n+h}-V_n\). Within one splice packet this is \((16^h-1)16^{n-a}A_a\), so a single exact unwrapped comparison still forces \(A_a=0\). Modulo one, for an odd grid of order \(G\) and tested internal lags \(h_1,\ldots,h_s\), the number of surviving entry classes is exactly \(\gcd(G,16^{h_1}-1,\ldots,16^{h_s}-1)\), by divisibility of the reduced entry denominator. Across a splice an unwrapped lag equality alone imposes \(V_{n+h}=V_n\), allowing equal nonzero shifts. Likewise, if one compares only the **true circle displacements** at two starts of the same lag, a translate by \(k/[16^{n_0}(16^h-1)]\) passes at the earlier start \(n_0\) and every later one. Repeating that test at the second window adds no absolute origin information.

**A sharper finite counterexample.** Fix any finite collection of genuine BBP rows, digit or signed-threshold windows, and strict positive-error brackets for π. Include the **exact** equalities \(H'_n-16^nF=H_n-16^nF\) at the specified rows. Pick a sufficiently long finite hexadecimal prefix of π and append the fractional digits of \(\sum_{k\ge0}16^{-2^k}\). This gives a single irrational \(y\). All finite strict real inequalities persist by continuity at π. Literal digit and lag cells have positive clearance there. If necessary choose another position for the first sparse digit to ensure \(y\ne\pi\), since distinct such tails give distinct reals. Start Track D's first splice **after** all required native rows, keeping their entire coefficient histories. Its construction gives the coefficient sum \(y\), exactly \(E_n\) at every row, and every original single-slot prime principal part at its original slot. In particular the two or more tested windows pass the exact signed comparison with the original \(F\). For any fixed splice entry, agreement of sufficiently many initial digits also makes the first coefficient correction arbitrarily small, up to the rounding radius. Entries may be chosen sufficiently late for positivity as in Track D.

The tail has \(O(\log(2N))\) spikes through position \(N\). Summing each spike's contribution backwards as a geometric series gives \(\sum_{n<N}\|16^ny\|=O_y(\log(2N))\). The fixed initial prefix contributes a bounded amount. The triangle inequality bounds the normalized lag sum by twice this normalized sum, uniformly in \(1\le h<N\). Hence \(D_N(y;16)\to1\). The same \(y\) serves both windows and all subsequent prefixes, with literal anchor agreement proved on the prescribed finite observations.

**Rigidity on an unbounded sequence.** If one fixed \(y\) passes literal origin enclosures containing π of widths tending to zero, then \(y=\pi\). Even one fixed rational \(F\) suffices if the **signed native-head comparisons** hold on unbounded rows with unwrapped residual error \(\delta_n=o(16^n)\). Indeed \(16^{-n}H'_n\to y\), \(16^{-n}H_n\to\pi\), and \(|H'_n-H_n|\le\delta_n\). If one fixes the exact real tail as well as the exact native head, their sum determines the real already at that row. The order of the quantifiers is essential. A separate sparse continuation for each finite test gives no different real passing all shrinking absolute tests.

The same rigidity holds for **unwrapped lag-only** comparisons on pairs with \(n\to\infty\), arbitrary \(h=h_n\ge1\), and residual error \(o(16^{n+h}-16^n)\), even across splice boundaries. Put \(e_n=16^{-n}(H'_n-H_n)\to y-\pi\). The normalized lag residual is \((e_{n+h}-16^{-h}e_n)/(1-16^{-h})\to y-\pi\) since \(1-16^{-h}\ge15/16\). A residual tending to zero therefore fixes the real. Reducing each lag on the circle loses the integer needed for this implication.

## 3. Single-slot Taylor primes after the two ray removals

Let \(X=\ln 2=\sum_{m\ge1}2^{-m}/m\), \(S=\sum_{k\ge1}2^{-3^k}/3^k\), \(R=X-S\), \(F_d=\sum_{k\ge0}2^{-d2^k-k}/d\), \(Z=R-F_5-F_7\). A retained index belongs to \(Z\). For \(q=3^a\) use the packet \(B_q=\{n:q<2n<3q\}\) and \(W_q=\{n:q<2n\le5q/4\}\). On the admissible B1 subsequence the finite 5- and 7-ray heads are integral throughout \(W_q\). Write \(Y_i=\sum_{m\le i,\ \mathrm{retained}}2^{i-m}/m\), \(T_i=2^{\lfloor\log_2 i\rfloor}\), and \(M_i=\mathrm{lcm}(1,\ldots,i)/T_i\). At \(i=2n\) on this window the retained coefficient lcm is \(E'_i=T_i M_i/3\) for sufficiently large \(q\). The exact 3-part of the reduced denominator of \(Y_i\) is \(q/3\). Of the multiples of \(q/3\) through \(i\), only \(2q/3\) survives. Seeding modulo \(T_i(q/3)\) leaves the complementary modulus \(M_i/q\). The two-word test of Track B recovers its genuine label-match count on any subinterval to \(O(\sqrt q\log^2(2q))\) with either endpoint word. [B1, removal window](w1-b1-log-filter-sol.md#1-the-two-ray-certificate) · [B2, designated numerator](w1-b2-log-surviving-astra.md#2-the-designated-odd-numerator-at-the-same-start) · [Track B, §1](w2-ex-log-b1b2-astra.md#1-the-same-rows-and-the-actual-denominator)

**Paper proof.** For sufficiently large \(i\), the complete single-slot prime band of the retained Taylor denominators is \(i/2<p\le i\). For \(p>7\), \(p\) and \(2p\) are both retained, so \(p\) occurs exactly once precisely in this band, at \(m=p\). Each smaller prime divides at least two fixed retained indices. At the unique slot the normalized principal part of the shifted head is \(pY_i\equiv2^{i-p}\pmod p\), with the congruence taken on \(p\)-integral rationals.

Take \(i=2n\), \(j=i+2h\) both on \(W_q\), and \(E=E'_j\). For each overlapping prime \(j/2<p\le i\) the exact signed numerator satisfies

\[
 E(Y_j-Y_i)\equiv (E/p)(4^h-1)2^{i-p}\pmod p .
 \tag{4}
\]

Here \(v_p(E)=1\). Both Taylor heads use the same slot, hence cancellation at \(p\) occurs exactly when \(p\mid4^h-1\). Let \(U\) be the product of the overlapping primes with nonzero residue. A cancelled prime can equally be seeded with zero. Put \(A=T_j(q/3)U\), \(m_*=(M_j/q)/U\). Compute \(w=[E(Y_j-Y_i)]_A\) by the dyadic and ternary seeds and (4) using CRT, with square brackets denoting least residues. Then the complete rational lag is of the form

\[
 Y_j-Y_i=w/E+k/m_*,\qquad k\in\mathbb Z,\qquad A m_*=E .
 \tag{5}
\]

For a fixed lag, \(\log m_*=j/2+o(j)\) as \(j\to\infty\) on these pairs. Indeed \(\log\mathrm{lcm}(1,\ldots,j)=j+o(j)\), and \(\sum_{j/2<p\le i}\log p=j/2+o(j)\) since \(j-i=2h\). The discarded dyadic and ternary factors have logarithm \(O(\log j)\). These estimates follow by partial summation of the prime number theorem, with higher powers contributing \(O(\sqrt j\log^2 j)\). Even after seeding this exponential prime product, (5) by itself permits a phase within \(1/(2m_*)\) of any prescribed point on the circle, including after adding a fixed signed tail. [Prime number theorem, DLMF §27.2](https://dlmf.nist.gov/27.2.E3)

The literal independent logarithm head can select \(k\). Let \(D_i=H_i-Y_i\) be the core and removed-ray heads cut at Taylor index \(i\), \(H_i=\sum_{m\le i}2^{i-m}/m\), and \(t_i=2^iX-H_i\). Exactly

\[
 Y_j-Y_i=(2^j-2^i)X+D_i-D_j+t_i-t_j.
 \tag{6}
\]

If both lookaheads stop at the **same index** \(d\ge j\), set \(t_{i,d}=\sum_{k=i+1}^d2^{i-k}/k\). The error in replacing \(t_i-t_j\) by \(t_{i,d}-t_{j,d}\) is negative, with absolute value below \((2^j-2^i)2^{-d}/(d+1)\). Insert the unadjusted \(X\) bracket and these two bounds in (6), subtract \(w/E\), and multiply by \(m_*\). Isolating one integer recovers the unwrapped lag. Adding the true filtered tail difference instead yields the lag of \(Z\). Restoring the core and rays yields the lag of \(X\). Each target uses its own signed correction.

## 4. A common obstruction for the two series

**Paper proof, paired logarithm windows.** Let \(i_0=q+1\) and \(G\) be the part of \(\mathrm{lcm}(1,\ldots,\lceil i_0/3\rceil)\) coprime to 210. The B2 control adds \(\Delta=z/(2^{i_0}G)\) to the total and its projected companions. The same shift runs from the removal window through the next effective 5-insertion and the second window. The two ray heads satisfy \(L_j-2^{j-i}L_i=2^{j-s}/5\) across the insertion at \(s\), and the ray tails have the opposite difference. Both identities persist. All new single-slot primes have \(p>i_0/2>\lceil i_0/3\rceil\) for large \(q\). Thus \(2^i\Delta\) is \(p\)-integral, and adding it preserves each absolute single-slot principal part as well as (4). Its denominator divides \(M_i/q\) on \(W_q\) and is prime to the entire seed \(T_i(q/3)U\). The seed is unchanged even on pairs involving two different rows.

One can implement this addition in the retained coefficient list by adding \(z/G\) to the coefficient \(1/i_0\) at entry only. For large admissible \(q\), \(i_0\) is retained. It lies strictly between the last removed original indices and the next one, and is even. Every prime power of \(G\) already occurs as a retained odd index below \(i_0\). Thus the retained coefficient lcm at every row is preserved. All corrections at protected slots are \(p\)-integral. The inherited CRT choice of \(z\) also passes the old fresh absolute anchors. On \(W_q\) and through the second window the translated total lies within \(1/(200q)\) of integers for all sufficiently large admissible packets. Every translated total lag internal to this span has distance at most \(1/(100q)\), and the translated remainder has zero genuine label matches on both windows. The phase estimate follows from the size of \(G\) in the paired-window theorem. Literal fixed comparison with an adaptive head coprime to \(G\) still vetoes a nonzero class at entry. [B2, paired-window control](w1-b2-log-surviving-astra.md#4-a-single-avoiding-origin-on-opposite-sides-of-an-insertion) · [Track B, extended span and fixed-anchor test](w2-ex-log-b1b2-astra.md#4-one-origin-across-the-insertion)

**Paper proof, one fixed logarithm control over all prefixes.** There is also a sparse-coefficient analogue of Track D's fixed-origin construction. It preserves every retained coefficient lcm, every single-slot residue just proved, and the dyadic and ternary seeds on every sufficiently large \(W_q\). Fix a real target \(y\) for the **total**. Begin at a large \(a\equiv1\bmod6\), and use consecutive binary-shift packets \([a,b)\), where \(b\) is the least integer \(1\bmod6\) at least \(5a/4\). Every entry is a retained odd index. Let \(G_a\) be the part of \(\mathrm{lcm}(1,\ldots,\lfloor a/3\rfloor)\) coprime to 210. Put

\[
 v_a=\frac{\lfloor G_a2^a(y-X)+1/2\rfloor}{G_a},
 \qquad V_i=2^{i-a}v_a\quad(a\le i<b).
 \tag{7}
\]

Set \(V_i=0\) before the first entry. Add \(V_i-2V_{i-1}\) to the retained coefficient at each entry and leave every other coefficient, the core, and the two rays literal. The new total Taylor head is \(H_i+V_i\). Write \(r=\lfloor a/3\rfloor\). The middle binomial coefficient gives \(G_a\ge 2^r/((r+1)r^4)\), since every binomial coefficient of order \(r\) divides the lcm through \(r\) by the factorial valuation formula. Removing the four listed prime powers costs at most \(r^4\). Hence uniformly throughout each packet

\[
 |V_i-2^i(y-X)|\le 2^{b-a-1}/(2G_a)
       \ll a^5 2^{-a/12}.
 \tag{8}
\]

Telescoping the heads and dividing by \(2^i\) gives the fixed sum \(y\). The corrections after the initial entry are exponentially small, so absolute convergence holds, with positive coefficients eventually. There are \(O(\log N)\) changed slots through \(N\). At an entry the denominators of both adjustments divide the previous retained lcm, since every contributing prime power is itself a retained index. Taking the lcm with the old coefficient denominator is reversible after the addition. At every future test row \(i\), every correction through \(i\) is integral at \(p>i/2\), since all its denominator primes are \(\le i/3\). This preserves the unique slot and its signed normalized residue term by term. At a removal-window row the denominator of \(V_i\) divides \(M_i/q\) and is coprime to \(T_i(q/3)U\), so all those normalized seeds persist as well.

Taking \(y=\sum_{k\ge0}4^{-2^k}\) makes the total lag means tend to zero uniformly in the lag by the same geometric-series argument as for π. To test a proposed conclusion for the **filtered** real, take \(y=S+F_5+F_7+\sum_{k\ge0}4^{-2^k}\). This separately makes \(Z\)'s lag means tend to zero. The two choices address two different observables. The global construction establishes preservation of the stated coefficient and seed data. The preceding one-packet construction additionally meets B2's four companion lattice conditions and its old fresh anchors on the paired windows.

Thus at both constants the prime data fix residues of a numerator and leave an absolute integer undetermined. A sparse change in an older denominator grid preserves the residues coherently even on many rows. A fixed absolute rational comparison can recover the integer on each tested row. Recurrence concerns where those *designated* integers land after the signed tails are restored. The examples isolate that missing implication.

## 5. Finite replay and open targets

**Finite certificate for π.** The verifier brackets one \(F(E_{127},544)\) by outward integer arithmetic and independently sums 352 entire BBP coefficients. It certifies the 128-digit word and all displacement words for \(h=1,3,9\). If the same head is given the coarser width \(16^{-126}\), (1) yields exactly 257 hexadecimal words or 241 hexadecimal lag-one words. For \(h=1\) the old 120 prime-bearing pairs with 1,314 incidences give the Track D split \(33,32\) and \(D_{128}\le75908/100000\). All 127 pairs give the sharper bound in the opening paragraph. At \(35\to36\) the signed displacement lies strictly between \(-356934/10^6\) and \(-356933/10^6\).

On the two adjacent splice windows \([24,36)\) and \([36,54)\) every one of the 30 immediate-splice heads fails the signed comparison at the fixed \(F\), including modulo integers. All 29 adjacent lag residuals change modulo one, including the pair across the splice. A second fixed target copies 160 literal digits and appends the sparse tail. It lies strictly inside the **same** unadjusted arctangent enclosure, differs from π, copies all 128 BBP heads, and passes all 128 native positive tail bounds. Its first two changed slots are 128 and 176. Through row 255 the verifier checks the exact lcm, positivity and the support of both corrections. This finite instance uses a shorter first splice packet. The proof above supplies the infinite continuation and single-slot preservation.

**Finite certificate for \(\ln 2\).** Use \(q=243\), with binary shifts \(244,246,\ldots,302\) on \(W_q\). This finite fixture has the required simultaneous cancellation by direct evaluation, although \(243/32\) lies outside B1's asymptotic ratio strip. All 30 rows retain the exact 3-part 81 and give 753 single-slot prime incidences. At each of the 29 internal adjacent pairs the CRT seed and a single coprime logarithm head, of precision 896 bits with mask the odd part of \(\mathrm{lcm}(1,\ldots,336)\), recover the exact unwrapped rational lag (5). A separate 1,024-term Taylor interval certifies the restored total. The filtered \(Z\) gives 7 negative and 6 positive quarter-distance hits. The literal label-match count is six. The 94-bit four-companion grid gives a nonzero translated origin with zero matches on all 47 even shifts \(244,\ldots,336\). On the cross-insertion pair \(302\to328\) (base-4 lag 13) the literal signed total lies strictly between \(-335253/10^6\) and \(-335252/10^6\), while the control has magnitude below \(1/4\). The effective 5-head jump is exactly \(4/5\). The independent global-control replay follows three coefficient changes through binary shift 372, preserving every retained prefix lcm and checking 4,536 prime incidences from shift 193.

For the stated discrepancy bounds, \(D_N\) is the extreme interval discrepancy of \(\{b^nx\}\), \(0\le n<N\), and \(D^-=\liminf_{N\to\infty}D_N\). Given an arc \(I\) of length \(\ell\), let \(\#I\) count its prefix points with multiplicity. Pairs with both endpoints in \(I\) have distance at most \(\ell\). Each endpoint outside \(I\) is charged at most twice at cost at most \(1/2\). Thus the lag-one sum divided by the **full** \(N\) is at most \(\ell+1-\#I/N\). Applying this also to the complementary arc yields \(D_N\le1-N^{-1}\sum_{n<N-1}\|b^{n+1}x-b^nx\|\). The rational lower sums rounded down in units of \(1/100000\) are 25073 for π and 25355 for \(\ln 2\). [Track D's original certificate](w1-d-euler-pi-astra.md)

**Open.** It suffices to prove a fixed positive lower bound for the normalized sum on unbounded prefixes, or a fixed positive fraction of genuine fixed-threshold hits at one lag per prefix. For the logarithm, a fixed positive genuine label-match proportion on unbounded packets also suffices by Track B. No recurrence of these events follows here. \(D^-(\ln 2;4)<1\), \(D^-(\pi;16)<1\), OB-07 and OB-12 remain **Open**. These are paper arguments and finite computations with author self-review. Cross-model review is not independent human peer review.

Run the [standalone verifier](../../scripts/phase58_w2_ex_logpi_sameorigin_astra.py) from the repository root.

~~~sh
python -I -B scripts/phase58_w2_ex_logpi_sameorigin_astra.py
python -I -B -O scripts/phase58_w2_ex_logpi_sameorigin_astra.py
~~~

Windows 11 AMD64, CPython 3.13.13. Both local commands exited 0 with empty stderr and byte-identical ASCII/LF stdout. The script bytes agreed before and after both runs. The verifier audits its own AST and exercises eight forbidden examples covering floating and complex literals and casts, true division and removable assertions.

- Script, 20,693 bytes, SHA-256 <code>698725563fff02849abec5afeda74ac35789185dccd4673bf65e8eb4b9c4338b</code>.
- Stdout in either mode, 706 bytes, SHA-256 <code>cfd4a6e618f06c824b05d773e50b1b1d3da54f732f9e403c25660a0146be8064</code>.
- Stderr in either mode, zero bytes, SHA-256 <code>e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855</code>.
