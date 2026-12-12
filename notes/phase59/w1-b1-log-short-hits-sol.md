# Phase 59 W1 B1 · Short rational hits for the literal logarithm

**Paper proof.** For every \(q=3^a\ge9\), the original Taylor head, with both odd-part rays retained, satisfies

\[
 M\le(h+1)H+3^h\big(\lfloor q/4^h\rfloor+9\big),
 \qquad h=\lfloor\log_4q\rfloor-1.
\]

The first positive lookahead is at \(q=27\). On short blocks the head digits form an exact splice of two adjacent base-4 words. A fixed, unadjusted atanh head selects the absolute numerator. A coherent translate retaining the local recurrence, native tails and protected residues can have at most one short hit on each sufficiently large window when chosen per packet. A lower bound \(M\ge c q^{4/5}\) for the literal numerator on an unbounded sequence remains **Open**.

Mathematical baseline \(\mathtt{530d2a864db055eeb0e6638b9ebf73c4c45c5ab2}\). Working HEAD \(\mathtt{2a5b64e0506d4ee2f386bba8f797b2d068c5f722}\). The audit concerns Phase 58 Track B (4) with the original-head convention of Phase 52. [Phase 58 Track B](../phase58/w2-ex-log-b1b2-astra.md#2-what-a-boundary-crossing-buys) · [Phase 58 B1](../phase58/w1-b1-log-filter-sol.md) · [Phase 52 common shifts](../phase52/w2-ex-log-same-shifts-astra.md)

## 1. Audit of the transfer

Write \(X=\ln 2\), \(S=\sum_{a\ge1}2^{-3^a}/3^a\), \(R=X-S\) and \(d(z)=[\lfloor4z\rfloor]_4\), with least residues. Let \(B_q\) consist of the \(q\) starts \(n\) with \(i=2n\) and \(q<i<3q\), and \(W_q\) be the initial interval with \(i\le5q/4\). Put

\[
 Y_i^0=\sum_{\substack{1\le k\le i\\k\notin\{3,9,27,\ldots\}}}2^{i-k}/k,\qquad
 b_n=d(3\cdot2^iS),\qquad C_n=d(2^iR).
\]

Then \(M\) counts \(d(Y_i^0)=b_n\) on \(W_q\), and \(H\) counts \(C_n=b_n\) on \(B_q\).

1. **Head and tail, passed.** The only use of removal in Phase 58 (4) is to identify its filtered count with the original short count. On the selected family, the original-index heads of the two removed rays are integers, giving \(d(Y_i)=d(Y_i^0)\). For the original head the identification is immediate. Subtraction of precisely the powers of three from the Taylor series gives
   \[
   \tau_i=2^iR-Y_i^0=\sum_{\substack{k>i\\k\notin\{3,9,27,\ldots\}}}2^{i-k}/k,\qquad
   0<\tau_i<1/(i+1).
   \]
   The full future 5 and 7 rays belong to this tail. The bound uses \(1/k\le1/(i+1)\) and the geometric series, with strictness from later terms. The exponentially small deleted-ray remainder and integral restoration preceding Phase 58 (4) are unnecessary.
2. **Crossing sign, successors and room, passed.** Set \(x=2^iR\). Since \(0<4\tau_i<1\), the digit changes exactly when \(\{4x\}<4\tau_i\). The genuine digit is one larger modulo 4. The condition includes \(\{4x\}=0\) and excludes equality at \(4\tau_i\). For \(1\le j\le h\), \(4^j\{4x\}<4^{h+1}\tau_i<1\) because \(4^{h+1}\le q\). Thus \(C_{n+j}=0\). There is room since \(2h\le4^{h+1}\le q\) and \(5q/4+q\le3q-1\). At \(q=9\) the successor range is empty. Neither the signs nor the room use rays.
3. **Clock, passed.** On \(B_q\) let \(G_i=\sum_{3\le3^a\le q}2^{i-3^a}/3^a\). The contribution to \(12(2^iS-G_i)\) from \(3q\) is at most \(2/q\). Bounding the rest by the geometric Taylor tail at indices \(k\ge3q+2\) gives a strict bound \(3/(3q+2)<1/q\). The distance from \(12G_i\) to its next integer is at least \(3/q\). Hence \(b_n=d(3G_i)\) at every start. Put \(u_n=[qG_i]_q\). Its top term \(2^{i-q}\) gives \(u_n\equiv2\bmod3\), and \(u_{n+1}=[4u_n]_q\). With \(Q=q/3\), \(\{3G_i\}=[u_n]_Q/Q\). The order of 4 modulo \(3^k\) is \(3^{k-1}\) for \(k\ge1\), since cubing \(1+3^kv\) for \(3\nmid v\) raises the valuation of its difference from 1 by one. The clock on these fractions visits the \(q/9\) equally spaced points with numerator \(2\bmod3\) modulo \(Q\), nine times each. This step uses the powers of 3 defining \(S\), with no 5 or 7 data.
4. **Word cylinders and charging, passed.** An \(h\)-word reads the first \(h\) base-4 digits of its starting clock phase. Its half-open interval has length \(4^{-h}\) and contains at most \(\lfloor(q/9)/4^h\rfloor+1\) clock points. The cyclic packet therefore has at most \(\lfloor q/4^h\rfloor+9\) occurrences of any one word. The \(3^h\) words omitting zero exhaust the uncharged false hits. Charge every other false short hit to its first successor with zero label, which is a genuine hit. Each genuine hit receives at most \(h\) such charges. There are at most \(H\) true short hits. The word and incidence steps use no ray conditions.

The cancellation congruence, ratio strip, insertion gaps, and comparison mask are absent from the transfer proof. The separate Phase 58 claims about exponentially small ray restoration and its long zero run still use their removal hypotheses.

**Conditional.** With \(\alpha=\log_4 3\), the error is at most \(8q^\alpha\) since \(q/4^h<16\) and \(3^h\le q^\alpha/3\). Since \(3^5<4^4\), \(\alpha<4/5\). If \(M\ge c q^{4/5}\) on unbounded packets, eventually \(H\ge (c/2) q^{4/5}/\lfloor\log_4 q\rfloor\) there.

For a positive linear short count, use a shorter lookahead. Every step works with any integer \(0\le k\le h\), giving \(M\le (k+1)H+q(3/4)^k+9\cdot3^k\). If \(M\ge\eta q\) on unbounded packets, fix \(k\) with \((3/4)^k\le\eta/4\). For \(q\ge\max(4^{k+1},36\cdot3^k/\eta)\), this gives \(H\ge\eta q/(2(k+1))\) on those packets. The separate Phase 57 transfer then gives \(D^-(X;4)\le1-\eta/(16(k+1))\). [Phase 57 exchange](../phase57/w2-ex-log-pi-astra.md#1-one-floor-at-the-literal-logarithm-row)

## 2. Signed Fourier and short blocks

**Paper proof.** Put \(z_n=[d(Y_i^0)-b_n]_4\), \(N_j=\#\{n\in W_q:z_n=j\}\) and \(S_k=\sum_{n\in W_q}\zeta^{kz_n}\) for the fourth root \(\zeta\) with positive imaginary part. Then

\[
 \Re S_1=N_0-N_2,\qquad \Im S_1=N_1-N_3,\qquad
 S_2=N_0+N_2-N_1-N_3,\qquad 2\Re S_1+S_2=4M-|W_q|.
\]

The required signed bound is \(2\Re S_1+S_2\ge-|W_q|+4c q^{4/5}\). Average over an unrestricted additive start \(v\in[0,1)\) at the first row. At offset \(r\), the addition is \(4^rv\), and each quarter has preimage of length \(1/4\). The exact mean of the signed combination is zero. It leaves the designated value undetermined. Section 4 gives admissible local origins where the signed combination is \(-|W_q|+O(1)\).

For a block of \(1\le s\le\lfloor\log_4q\rfloor\) rows of \(W_q\) starting at \(i\), consecutive heads differ by

\[
 Y_{i+2(r+1)}^0-4Y_{i+2r}^0
   =\alpha_r=\frac2{i+2r+1}+\frac1{i+2r+2}.
\]

Both new slots are noncore. At offset \(r\ge1\) the iterated drift from \(4^rY_i^0\) is \(\sum_{k<r}4^{r-1-k}\alpha_k<(4^r-1)/(i+1)\). Use the same terminal grid for every row:

\[
 P_r=4^{s-r}Y_{i+2r}^0
   =4^sY_i^0+\sum_{k<r}4^{s-1-k}\alpha_k,\qquad 0\le r<s.
\]

The \(P_r\) increase, with span \(<(4^s-4)/(i+1)<1\) for \(s>1\), and span zero for \(s=1\). Put \(A=\lfloor P_0\rfloor\) and let \(r_*\) be the first \(r\) with \(P_r\ge A+1\), or \(s\) if absent. With \(W_r(A)=[\lfloor A/4^{s-1-r}\rfloor]_4\), the exact short digit is \(W_r(A)\) before \(r_*\) and \(W_r(A+1)\) from \(r_*\) on. Floor division by a positive integer commutes with taking the preceding integer floor. A boundary changes exactly when \(r\ge r_*\) and \([A]_{4^{s-1-r}}=4^{s-1-r}-1\). This includes an exact boundary, negative floors and wraps. At each changed row add \({\bf1}_{b=W_r(A+1)}-{\bf1}_{b=W_r(A)}\) to the frozen match count, and move one unit between the corresponding cells of the joint table. The true block uses the single integer \(\lfloor4^s2^iR\rfloor\in\{A,A+1\}\) since \(0<4^s\tau_i<1\). Replace the switch flag by that common choice to correct the entire true word.

**Conditional entropy criterion.** For a finite joint table with agreement probability \(p\), the agreement flag gives \(H(B\mid C)\le H_2(p)+(1-p)\log3\). A fixed surplus over \(\log3\) on proportional windows for a literal word yields a positive genuine proportion. For the short rational word, the same conclusion follows by the fixed-lookahead transfer in Section 1. A frozen word or raw filtered word needs the row replacements before its entropy can be used for another word.

## 3. Absolute anchor and B2 handoff

**Paper proof.** Put \(e=3q-1\), \(E^*=\operatorname{lcm}(1,\ldots,e)\) and \(t=e+\lfloor\log_2 E^*\rfloor+5\). Use the following single rational head at every row.

\[
 m=\lfloor(t+3)/3\rfloor,\qquad f=2\sum_{j=0}^{m-1}\frac{1}{(2j+1)3^{2j+1}},\qquad
 0<X-f<\frac{9}{4(2m+1)3^{2m+1}}<2^{-t}.
\]

Integration of the geometric series at \(1/3\) gives \(X=2\operatorname{atanh}(1/3)\). The first omitted denominator \(2m+1\) and the ratio \(1/9\) give the tail bound, which is below \(2^{-t}\) since \(3m\ge t+1\) and \(9^m>8^m\). Let \(t_{i,t}=\sum_{k=i+1}^t 2^{i-k}/k\) be the finite ordinary Taylor tail including every slot, and \(E'_i\) the coefficient lcm for the original noncore head. Then

\[
 J_i=E'_iY_i^0
 =\left\lfloor E'_i(2^if-G_i-t_{i,t})+\tfrac12\right\rfloor.
\]

Before adding \(1/2\), the signed error is strictly between \(-1/16\) and \(1/(16(t+1))\), using the atanh and Taylor tails separately. This fixes the cut, the nearest-integer convention and the unwrapped anchor of every block.

On \(W_q\), \(E'_i=\operatorname{lcm}(1,\ldots,i)/3\) for all \(q\ge9\). Of the three multiples \(q/3,2q/3,q\) only \(2q/3\) occurs in \(Y_i^0\). The residue of \((q/3)Y_i^0\) modulo 3 is \(2^{i-2q/3-1}\), a unit. Thus the reduced denominator has 3-part exactly \(q/3\). The maximal powers of every other prime remain in the coefficient list. If \(T_i\) is the largest power of 2 through \(i\) and \(M_i\) is the odd part of the original lcm, the seed modulus \(L_i=T_i(q/3)\) leaves the odd mask \(m_i=E'_i/L_i=M_i/q\). Compute \(w_i=[J_i]_{L_i}\) by summing the specified terms modulo \(L_i\). The same signed bound gives

\[
 k_i=\left\lfloor m_i(2^if-G_i-t_{i,t})-w_i/L_i+\tfrac12\right\rfloor,\qquad
 J_i=L_i k_i+w_i.
\]

This unwrapped rounding works without coprimality of \(f\)'s denominator and \(E'_i\). A nonzero coherent translation in the lattice changes \(J_i\) by a nonzero integer and, for a fixed seed, changes \(k_i\) by a nonzero integer too. The fixed comparison rejects it already at entry. Translating the comparison together with the local heads preserves the relative differences. The selecting condition is the literal unadjusted atanh comparison, or equivalently the full Taylor recurrence from \(Y_0^0=0\) with every coefficient fixed.

For the full packet let \(s_q=\sum_{3\le3^a\le q}2^{-3^a}/3^a\) and \(v=2^{1-3q}/(3q)\), and use

\[
 A_-=\lfloor4\,2^e(f-s_q-v)\rfloor,\qquad
 A_+=\lfloor4\,2^e(f+2^{-t}-s_q)\rfloor.
\]

The endpoints enclose \(R\), and their width times \(4\,2^e\) is below 1. Read a candidate at shift \(i\) as \([\lfloor A_\pm/2^{e-i}\rfloor]_4\), with one choice for the whole packet. If they disagree at any \(i\in W_q\), incrementing the smaller integer changes all later digits from 3 to 0. The suffix has at least \(7q/9\) starts since \((e-i)/2\ge7q/8-1/2\), and it contains seven full label periods. Each period has at least \(\lfloor q/36\rfloor\) of each label. Thus ambiguity there gives \(H\ge7\lfloor q/36\rfloor\) on every packet in scope. Agreement on \(W_q\) certifies its entire word. [Phase 58 two candidate words](../phase58/w2-ex-log-b1b2-astra.md#3-a-fixed-rational-test-for-the-whole-word)

**Exact restoration.** Add the original \(\tau_i\) before applying \(d\), or add 1 modulo 4 exactly when \(\{4Y_i^0\}+4\tau_i\ge1\). For a filtered short head add back \(P_i\), the sum of scaled deleted terms with original \(k\le i\), to obtain the original head. With effective exponents, \(L_i^D\) includes the deleted terms with \(k+v_2(k)\le i\), so adding their effective head to the filtered short head still requires the difference \(P_i-L_i^D\). The infinite filtered remainder instead needs the full rays. At any restoration \(\lambda\) to phase \(y\), the digit increment is \([\lfloor4\lambda\rfloor+{\bf1}_{\{4y\}+\{4\lambda\}\ge1}]_4\), including a wrap or exact boundary.

**Finite handoff.** Use \(q=243\), with shifts \(244,246,\ldots,302\) on \(W_q\), and the fixed lower endpoint above. The verifier pins all 243 packet digits with \(A_-=A_+\). On the window the common literal and short word is `220330300231210132223323102001` against the labels `333031123221320012110202300333`. There are \(M=6\) short hits and \(H=56\) whole-packet genuine hits. The transfer applies to every power \(q\ge9\).

## 4. Adverse origin tested against the proof

**Paper proof.** On every sufficiently large \(q=3^a\), a translate satisfies the recurrence, native tails, coefficient denominator lattice, dyadic and ternary seeds, and single-slot prime residues on \(W_q\) with \(M\le1\). Put \(i_0=q+1\), \(r=\lceil i_0/3\rceil\) and let \(G\) be the part of \(\operatorname{lcm}(1,\ldots,r)\) coprime to 210. Take \(\Delta=z/(2^{i_0}G)\) with

\[
 z\equiv-\lfloor G2^{i_0}X+1/2\rfloor\pmod G .
\]

CRT can also impose the old fresh lift divisibilities on \(z\) at primes \(>i_0\), and the factor 9. Use the same \(\Delta\) in \(X^\Delta=X+\Delta\) and \(Y_i^\Delta=Y_i^0+2^i\Delta\). A single coefficient change at the retained entry realizes the shifted heads. It preserves the recurrence and exact tails from entry on. The prime powers of \(G\) already occur as retained indices before entry, so the shift stays in the coefficient denominator lattice. The shift is integral at every single-slot prime \(p>i/2\) and retains the dyadic and ternary seeds. In particular the adjacent normalized lag residues at all those primes are unchanged.

Each binomial coefficient of order \(r\) divides the lcm through \(r\) since its \(p\)-valuation is a sum of at most \(\lfloor\log_p r\rfloor\) terms in \(\{0,1\}\). The largest binomial coefficient is at least \(2^r/(r+1)\), and discarding the four prime powers costs at most \(r^4\). Thus \(G\ge2^r/((r+1)r^4)\). The distance of \(2^iX^\Delta\) to an integer is at most \(2^{i-i_0}/(2G)\). This is exponentially small on \(W_q\) since \(i-i_0\le q/4\) and \(r\ge q/3\). The omitted core tail there is exponentially small as well. Hence

\[
 2^i(X^\Delta-S)\equiv -u_n/q+\delta_i\pmod1,\qquad
 |\delta_i|<1/(4q(q+2))
\]

for sufficiently large \(q\). The phase \(-u_n/q\) has quarter clearance at least \(1/(4q)\), so the genuine translated digit is \(d(-u_n/q)\). With \(v=\lfloor12u_n/q\rfloor\), the label and digit are \(([v]_4,3-\lfloor v/3\rfloor)\). For each of the four digits, the three labels in its quarter omit that digit.

To obtain a short hit, subtracting \(\tau_i\) must cross the lower boundary of that quarter. Its distance from \(-u_n/q\) is \(d/(4q)\) with \(d=q-[4u_n]_q>0\) and \(d\equiv1\bmod3\). For \(d\ge4\) the perturbed distance exceeds \(1/(q+2)\ge\tau_i\). For \(d=1\) it is strictly below \(1/(2(i+1))\le\tau_i\) for large \(q\), using the retained next slot. Then \(u_n=(kq-1)/4\) for the unique \(1\le k\le4\) with \(kq\equiv1\bmod4\). The label \([3k-1]_4\) agrees with the short digit \([-k-1]_4\). This residue occurs at most once on \(W_q\) because \(u_n\) has period \(q/3>|W_q|\). Thus on these origins the signed combination is \(-|W_q|+O(1)\). The true joint table has conditional entropy at most \(\log3\) by off-diagonal support. The short table with at most one hit cannot have a fixed surplus over \(\log3\), by the entropy inequality in Section 2. This construction chooses one origin per packet.

**Finite certificate, BA-268.** At \(q=243\) the verifier constructs the Phase 58 lift from the 94-bit grid and a CRT multiple of \(9\prod_{244<p<729}p\), with the product over primes. It applies the same lift on 47 starts through \(i=336\) and checks all 721 overlapping prime-lag incidences on the 29 adjacent window pairs. It checks the original, filtered and translated normalized residues and the translated recurrence on those pairs. The control passes the positive-tail transfer and the block splice with zero short and zero genuine window hits. Its \((\Re S_1,\Im S_1,S_2)=(-13,7,-4)\) gives \(2\Re S_1+S_2=-30\). The literal triple \((-1,3,-4)\) gives \(-6\) and \(M=6\). The fixed atanh anchor rejects the translated numerator at all 30 rows although their seeds agree. The zero genuine count holds through shift 336. The whole translated \(B_{243}\) has 52 genuine hits.

The verifier checks the 5-ray cut gap at shifts \(320,322,324\) and the effective insertion at 326. The normalized effective head jump from 302 to 328 is \(4/5\). On the 47 starts the raw translated filtered short test has two hits, while the restored genuine test has zero. The literal total has 9 negative and 7 positive quarter-separated lags on the 29 window pairs. The control has zero. At the \(302\to328\) pair the literal lag is below \(-1/4\) and the control has magnitude below \(1/4\). Integer ray cancellation at \(q=243\) is checked directly. The control preserves the inputs of the tail and clock proof, the block recursion, and the signed Fourier identity. The literal fixed head condition selects a different numerator. [Phase 58 BA-268 fixture](../phase58/w2-ex-logpi-sameorigin-astra.md#5-finite-replay-and-open-targets)

## 5. Verification and scope

**Finite certificate.** The verifier covers every start on eight consecutive packets \(q=3^2,\ldots,3^9\), every short row on each window and all cyclic \(h\)-word starts. It computes outward fixed-point floors for the original head, \(R\), and \(S\). It compares those label floors with the clock, checks the forward zeros at every observed crossing and verifies the signed Fourier counts and block splices. The \(q=243\) fixture uses exact fractions and an independent atanh enclosure. Two synthetic adjacent terminal integers exercise the ambiguity rule at the last window row. The verifier audits its own AST and six rejection cases for inexact literals and casts, true division and removable assertions.

At \(q=729,2187,6561,19683\) the exact short counts are \(26,68,189,644\), respectively. Each of those four satisfies \(M\ge q/35\). The corresponding whole-packet genuine counts are \(192,558,1602,4970\). These are finite measurements.

Run the [verifier](../../scripts/phase59_w1_b1_log_sol.py) from the root in both modes.

~~~sh
python -I -B scripts/phase59_w1_b1_log_sol.py
python -I -B -O scripts/phase59_w1_b1_log_sol.py
~~~

Both modes exited 0 with empty stderr and byte-identical stdout on Windows 11 AMD64, CPython 3.13.13, and separately on Hail, Linux x86-64, CPython 3.14.4. Hail ran the same input bytes from a memory-backed file. Stdout from the two hosts agrees after converting Windows CRLF to LF. The script bytes were unchanged.

- Script, 14,372 bytes, SHA-256 `550159920384141ba0a08e5c75d0e905e95b549e3fb09876275afd9bff5f1f92`
- Windows stdout, 956 bytes, SHA-256 `cd377d38f2d6013d3adfc489842f43ecf0532ea16cda0c0a6e95a548c9acb916`
- Hail stdout, 946 bytes, SHA-256 `62d6c295eab25136c8b42b23911d0b9782d696038f971db90ac6d677d8157808`
- Stderr, zero bytes in each run, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

**External input.** The conditional discrepancy implication uses base-4 normality of \(S=\alpha_{2,3}\), from Stoneham normality in base 2 and passage to a power of that base. The unrestricted transfer, block formula, absolute recovery and local obstruction are elementary. [Bailey and Borwein, Theorem 1 and Example 1](https://www.davidhbailey.com/dhbpapers/nonnormality.pdf)

**Open.** The remaining step is a signed lower bound away from \(-|W_q|\) for the designated unadjusted numerator, or another quantitative incidence estimate on an unbounded sequence. Exact rounding excludes translated classes. The literal \(M\ge c q^{4/5}\) target, recurrence, and a strict asymptotic discrepancy ceiling remain open here. This audit received author self-review. Cross-model review is not independent human peer review.
