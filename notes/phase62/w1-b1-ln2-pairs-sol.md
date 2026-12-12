# Phase 62 Wave I B1 · Odd-part returns and the exact native column for ln 2

**Paper proof using External input.** On each sufficiently late proportional window inside a packet, the maximum number of endpoint-disjoint unequal-$V$ pairs of lag six, with no selected odd-part activation between the endpoints, tends to infinity. These pairs have exactly the same activated residue modulo 105. The sum of their counts over complete packets in $[0,N)$, divided by $\log N$, tends to infinity. A separate unconditional alternative uses equal-label triples of starts across the full packet. If $T_q$ rows have three matching shifts, the native count plus the number of triples supplying an unequal-$V$ pair is at least $\lceil T_q/3\rceil$.

**Finite certificate.** The lag-six matching and the physical column-0 gate were replayed at discovery packets $q=81,243$ and held-out packets $q=729,2187$. The two held-out full packets have 344 and 1,072 disjoint lag-six pairs and 192 and 558 exact native hits. The five inherited controls and a packet-dependent rational translate were tested on the same starts. **Open.** The fixed positive density required for $D^-(\ln 2;4)<1$ and an unbounded sequence of genuine column-0 hits remain open. No new result here carries the Kernel-verified or Lean-supported paper proof label.

## 1. The native sector and the same-label alternative

**Paper proof.** Let $X=\ln 2$, $S=\sum_{a\ge1}2^{-3^a}/3^a$, $R=X-S$, and $d(z)=\lfloor4z\rfloor\bmod4$. At start $n$ write $g=\{4^nS\}$, $r=\{4^nR\}$, $u=\{4^nX\}$, $G=\lfloor36g\rfloor$, $B=\lfloor36r\rfloor$, and $V=(G+B+1)\bmod36$. Put $G=3k+a$ with $0\le a<3$, and $V=12v+b$ with $0\le b<12$. The literal comparison is $d(3g)=d(r)$, or $k\bmod4=\lfloor B/9\rfloor$. Thus $B$ ranges over the nine consecutive ranks starting at $9(k\bmod4)$, and the exact gate is

\[
v=k\bmod3,\qquad a+1\le b\le a+9. \tag{1}
\]

For physical column $j=3t$ the phase shift is $4^n j\bmod9=3t$, so $G$ changes by $12t$ and $B$ by $-12t$, both modulo 36. This preserves $V$ and $a$. If the inequality in (1) holds, the unique matching column in the residue class of zero is $3((v-k)\bmod3)$. If it fails, that residue class has no matching column. On Phase 61's exactly-three-match rows, $3\le b\le9$, so the inequality always holds and the sector equality alone decides column 0. This is the arithmetic barrier to inferring a native hit from the three-shift theorem. [Phase 61 lifted comparison](../phase61/w2-ex-ln2-a1a2-sol.md#1-the-lifted-comparison-and-a-forced-third-match)

An ordinary digit of $X$ at this start means $d(u)$, the digit in position $n+1$. To see exactly what a native hit implies, write $g=k/12+\xi$ with $0\le\xi<1/12$. The native condition is equivalent to

\[
u\in [(k\bmod3)/3+\xi,\ (k\bmod3)/3+\xi+1/4).
\]

This interval is contained in $[v/3,(v+1)/3)\subset[0,1)$. Hence the ordinary digit lies in $\{v,v+1\}$. The matched digit is $k\bmod4$, which can differ from the ordinary digit. For example, the replay first hits at $n=41$ with $G=35$ and $V=29$, and at $n=126$ with $G=34$ and $V=27$. Both match digit 3, while the ordinary digits are 3 and 2, respectively. The two-digit constraint alone gives no frequency claim for the ordinary expansion.

Use $B_q=\{n:q<2n<3q\}$ for $q=3^A\ge27$, with first binary index $s=q+1$ and last $e=3q-1$. Write $i=2n=s+2j$ and $s_q=\sum_{3^a\le q}2^{-3^a}/3^a$ with $a\ge1$. Since $2^{q-3^a}\equiv1\pmod{3^a}$ and $\sum_{a=1}^A q/3^a=(q-1)/2$, the finite clock has fractional phase $p_j/q$, where $p_j=-4^j\bmod q$. The distance from $36p_j/q$ to each adjacent integer is at least $9/q$. The scaled omitted correction is less than $7/q$ by including the first omitted term at $3q$ and bounding the remaining geometric tail starting at $9q$. Therefore the exact clock is $G=\lfloor36p_j/q\rfloor$, and on every row the true clock phase is more than $1/(18q)$ from the rank grid $36^{-1}\mathbb Z$.

Set $p=q/9$. Cubing inductively gives $4^p\equiv1+q/3\pmod q$ and $\operatorname{ord}_q(4)=q/3$. Since $p_j\equiv2\pmod3$, the clocks at $j,j+p,j+2p$ differ by successive additions of 24 modulo 36. The three starts have the same $a$ and $k\bmod4$ and all three values of $k\bmod3$. Use the disjoint groups $j+3tp,j+(3t+1)p,j+(3t+2)p$ with $0\le j<p$ and $0\le t<3$. If their $V$ values are equal, then either no member is eligible for a class-zero match, or exactly one member hits column 0 by (1). If their $V$ values are unequal, take the first unequal pair in the group. Such pairs are disjoint and use lags $p$ or $2p$. With $E_q$ the number of eligible starts, $H_q$ the number of native hits, and $J_q$ the number of unequal groups, this proves

\[
T_q\le E_q\le 3(H_q+J_q). \tag{2}
\]

The factor 3 is attained in the group estimate when all three lifts are equal and all three members are eligible. The full packet has all nine subblocks of length $p$, hence $q/3$ complete groups and three complete periods of the exact clock. In an initial window of length $M$, the number of complete groups is exactly $\sum_{t=0}^2\max(0,\min(p,M-(3t+2)p))$. In particular $W_q=\{n\in B_q:2n\le 2\lfloor5q/8\rfloor\}$ has none. No periodic group average is applied to $W_q$.

**Paper proof using External input.** The inherited $T_q\to\infty$ theorem uses Stoneham normality and the smooth-denominator bound. Equation (2) then gives $H_q+J_q\to\infty$. In particular, on any cofinal subsequence where $H_q$ is bounded, the same-label unequal-pair count tends to infinity. The next result gives an independent unequal-pair count even when the native counts grow. [Phase 61 three-match theorem](../phase61/w2-ex-ln2-a1a2-sol.md#1-the-lifted-comparison-and-a-forced-third-match)

## 2. One absolute numerator for the two floors of every pair

**Paper proof.** Let $Y_i$ be the sum of $2^{i-m}/m$ over $1\le m\le i$ excluding the powers $3^a$ with $a\ge1$, and let $E_i$ be the lcm of its retained indices. Let $\ell(z)=1+\lfloor\log_2 z\rfloor$ for positive integers $z$. Take $T\ge\max(4q+4\ell(q)+96,e+\ell(\operatorname{lcm}(1,\ldots,e))+4)$, $C_T=\sum_{m=1}^T2^{-m}/m$, and $U_T=2^{-T}/(T+1)$. Let $f$ consist of the first $L=\lfloor(T+3)/3\rfloor$ terms of $2\operatorname{atanh}(1/3)$. Its positive tail is less than $3/(4(2L+1)9^L)$, which is less than the first omitted term of $C_T$. Indeed $T+1\le3L$ and $9L8^L<4(2L+1)9^L$. Thus $0<f-C_T<U_T$. At each start the absolute anchor satisfies

\[
E_i\left(2^i(f-s_q)-\sum_{i<m\le T}2^{i-m}/m-Y_i\right)
=E_i2^i(f-C_T)\in(0,1/(16(T+1))). \tag{3}
\]

Round at $e$ and recover backward via $Y_{i-1}=(Y_i-1/i)/2$ down to $s$, since all intervening coefficients are retained. For $i'=i+2h$ put $A=2^{i'}-2^i$ and $\Omega_i=\sum_{r\ge1}2^{-r}/(i+r)$. On those same starts,

\[
Y_{i'}-Y_i-A(f-s_q)=A(X-f)+\Omega_i-\Omega_{i'}>0.
\]

The difference of the two anchor residuals in (3), after division by their $E_i$, is $A(f-C_T)>0$. These signs concern the absolute unwrapped quantities. Neither compares the residues of the final rank floors.

Select odd parts $\mathcal D=\{1,3,5,7\}$. A retained slot $m=d2^r$ in these classes activates at $m+r$. The sum $P_i$ of all activated terms $2^{i-m}/m$ is an exact rational with denominator dividing 105. Across a stretch with no new activation, the residue of its numerator over 105 evolves by multiplication by 4 per start. The order of 4 modulo 105 is six. Cut the sampling window before each even row with a new activation since the preceding row. There are at most eight cuts for all large $q$. A slot activating within the packet has $q+1-\lfloor\log_2(3q-1)\rfloor\le m\le3q-1$, an interval whose endpoint ratio is eventually below four. Each selected ray has at most two slots in it. A segment of length $M_j$ supplies exactly $\max(0,M_j-6)$ lag-six edges. Each of its residues modulo six occurs either $\lfloor M_j/6\rfloor$ or $\lceil M_j/6\rceil$ times. Both the matching and the lower bound below count only complete edges inside segments, including on $W_q$.

Use $Z=f-H_T-U_T$, with $H_T$ the sum of every core term and every selected noncore term through $T$. Let $\Pi_i$ be the sum of the first pending term through $T$ on each selected ray, scaled by $2^i$. Then $\widetilde R_i=P_i+2^iZ+\Pi_i$ is a strict lower bound for $2^iR$ and its error is less than $2^{i+1}U_T+2^{i-m'_i+1}/m'_i$, where $m'_i$ is the least second pending slot, capped at $T+1$. A first pending slot satisfies $m>i-\log_2 i$ and any second one is at least twice as large. The resulting absolute error is $O(q2^{-q})$ uniformly throughout the packet. The replay uses outward dyadic rounding at $T+64$ bits, includes the explicit rounding error, and compares each peeled floor to an independent enclosure from $C_T$. [Phase 61 exact pending-term argument](../phase61/w2-ex-ln2-a1a2-sol.md#2-one-absolute-origin-and-one-pending-term-per-ray)

**Paper proof using External input.** The Phase 61 clearance, with $a=1,t=0,b=36$ in its equation (5), is greater than $2^{-q/4}$ for all large $q$. It makes $B=\lfloor36\widetilde R_i\rfloor\bmod36$ exact on both endpoints, including at the packet end. On an admissible return pair $i'=i+12$, write $z_i=\{P_i\}=\{P_{i'}\}$. The exact unequal-pair test now takes the difference of

\[
G_{j/2}+\left\lfloor 36(2^jZ+\Pi_j+z_i)\right\rfloor,\qquad j=i,i',
\]

modulo 36. The rank-$B$ native interval on row $i$ is precisely $\{\widetilde R_i\}\in[(k\bmod4)/4,(k\bmod4+1)/4)$. The two floors, the literal $Z$, and the pending terms must come from these same rows. The activated return removes a residue difference and preserves a common offset inside both floors.

## 3. A disjoint count and its discrepancy consequence

**External input.** Krisman's Theorem 1.1 supplies $|X-P/Q|>s_D(Q)Q^{-2-\alpha}$ for any fixed finite prime set $D$ and $\alpha>0$, for all sufficiently large $Q$ and all integer $P$, including unreduced $P/Q$. The same theorem applies to each fixed rational translate of $\ln 2$, with an origin-dependent threshold. [Krisman, Theorem 1.1](https://hexagonmath.org/pdf/2612.00577v1#page=2)

**Paper proof using External input.** Fix a lag $h\ge1$. Suppose $V_{n+j}=V_{n+h+j}$ for $0\le j<m$. In any row $u$ lies at circle distance less than $1/36$ from $V/36$, because $36u-V\equiv\{36g\}+\{36r\}-1\pmod{36}$. Thus the centered differences of the corresponding total phases have absolute value less than $1/18$. Consecutive differences multiply by 4 as real numbers, since the wrap is an integer of absolute value less than $5/18$. With $Q=4^n(4^h-1)$ this gives

\[
\|QX\|<4^{-(m-1)}/18.
\]

For fixed $h$, all primes of $Q$ divide $2(4^h-1)$. The smooth case yields $\|QX\|>Q^{-\alpha}$ uniformly for all sufficiently large $n$. On a window of sufficiently large starts ending before $N$, take $m=\lfloor\alpha(N+h)\rfloor+2$. Its repeated words at lag $h$ are excluded because $Q<4^{N+h}$. This is the repeated-$V$ estimate with the prime support fixed before taking the packet limit. [Phase 61 repeated-$V$ bound](../phase61/w2-ex-ln2-a1a2-sol.md#4-repetition-and-origin-tests)

In each activation segment of length $M_j$, partition into blocks of $m+6$ consecutive starts and discard its final incomplete block. Every complete block contributes a pair $(n+r,n+r+6)$ for some $0\le r<m$, by the repeated-word exclusion. Since the blocks include the right endpoints, the pairs use distinct vertices. The maximum admissible matching $K_I$ therefore satisfies, for $M=|I|$,

\[
K_I\ge \sum_j\left\lfloor M_j/(m+6)\right\rfloor\ge M/(m+6)-9.
\]

The last inequality pays for all incomplete blocks. If $M/N$ is bounded below, every prescribed lower bound for $K_I$ follows by first fixing a small enough $\alpha>0$, then taking $q$ sufficiently large. This gives $K_I\to\infty$ for both $B_q$ and $W_q$ without using the three-match theorem. The $B_q$ are disjoint and sequential, and the number completed by $N$ is $\log N/\log3+O(1)$. As $K_{B_q}\to\infty$, the sum of their counts divided by $\log N$ tends to infinity. The estimate supplies no effective growth rate in a single packet and no fixed positive fraction of $M$.

**Paper proof.** With arbitrary lags the maximum disjoint unequal matching of $M$ rows is $\min(\lfloor M/2\rfloor,M-M_*)$, where $M_*$ is the largest count of a single $V$. If a value is a majority, match every minority endpoint with a majority endpoint. Otherwise, discard one endpoint if $M$ is odd and pair the two halves of the sorted list in order. A class of size at most half the even list length cannot occupy both endpoints of a pair. Both bounds follow from the number of endpoints and the largest class. In particular, for any candidate modal $t\in\{0,12,24\}$, $K$ disjoint unequal pairs certify at least $K$ starts with $V\ne t$.

**Conditional.** If one finds $K\ge\eta q$ disjoint unequal pairs on infinitely many $B_q$, the Phase 61 full-packet transfer gives $D^-(X;4)\le1-\eta/5$, and for instance $D_N(X;4)\le1-\eta/10$ at all sufficiently late selected endpoints $N=(3q+1)/2$. The transfer uses two good successors inside an arc of length $\ell<1/5$. It compares $V$ to one fixed modal value, pays $3Nv$ exceptional starts when $Nv$ prefix phases are outside the arc, and bounds the swept clock probability by $3\ell+o(1)$. Here $q/N\to2/3$. A cost of at least $1/5$ already suffices for coefficient 5. On the full packet the clock arc error is $O(1)$ in counts directly from the three traversals of the equally spaced grid $p\equiv2\pmod3$, with the true phase less than $1/q$ to its right. For a family of degree at most $\Delta$, the count of starts escaping a fixed modal value is at least the edge count divided by $\Delta$. [Phase 61 successor transfer](../phase61/w2-ex-ln2-a1a2-sol.md#3-discrepancy-constants-and-the-missing-density)

## 4. Discovery and held-out tests

**Finite certificate.** Each cell below gives the native hits and the maximum activation-preserving lag-six matching, in that order. In the verifier the latter is greedy in increasing left-endpoint order. For each residue class of starts modulo six the usable unequal edges form paths, so taking the first edge in each remaining path achieves the maximum. The replay checks all nine shifts on the 3,888 rank/time cases, tests the physical native floor on every packet row, and independently certifies the support constraint for the ordinary digit. The fair origin uses the inherited SHAKE-256 cylinder, and B2 uses the inherited coupled map of the same clock digits. At $q=81,243$ the rule was replayed on discovery windows. At $729,2187$ it was replayed on held-out windows. [Phase 61 control constructions and replay](../phase61/w2-ex-ln2-a1a2-sol.md#5-held-out-falsification-and-replay)

| Origin | $W_{81}$ | $W_{243}$ | $W_{729}$ | $W_{2187}$ | $B_{81}$ | $B_{243}$ | $B_{729}$ | $B_{2187}$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Literal $\ln 2$ | 3, 3 | 6, 12 | 26, 38 | 68, 134 | 24, 26 | 56, 108 | 192, 344 | 558, 1072 |
| One-third | 0, 3 | 0, 12 | 0, 41 | 0, 132 | 0, 27 | 0, 109 | 0, 350 | 0, 1045 |
| Fair Cantor | 0, 3 | 0, 12 | 0, 40 | 0, 130 | 0, 27 | 0, 108 | 0, 345 | 0, 1068 |
| B2-coupled | 0, 3 | 0, 12 | 0, 41 | 0, 130 | 0, 27 | 0, 109 | 0, 349 | 0, 1050 |
| BA-268 | 0, 2 | 0, 0 | 0, 0 | 0, 0 | 15, 26 | 52, 92 | 134, 273 | 454, 827 |
| $X_*=0.01\,0011\,000111\cdots$ | 0, 3 | 0, 8 | 2, 24 | 1, 42 | 5, 25 | 6, 81 | 10, 165 | 17, 284 |
| Rational-translate freeze | 0, 0 | 0, 0 | 0, 0 | 0, 0 | 0, 0 | 0, 0 | 0, 0 | 0, 0 |

The literal unequal-group counts on full packets are 27, 81, 243 and 728. The one-third and both Cantor controls supply every group in all four full packets. The BA-268 counts are 27, 81, 239 and 704, and $X_*$ gives 27, 52, 218 and 670. On $B_{2187}$ the literal native histogram of ordinary digits is $(161,103,139,155)$, with 1,119 additional starts eligible for a class-zero match in column 3 or 6. The lag-six counts do not give a strict discovery ordering against the five controls, and the literal count is below three controls at $B_{729}$. The exact native inequality distinguishes the literal count on all eight tested windows. These are finite measurements.

## 5. Wave II handoff

**Paper proof.** An origin-changing adversary can force all reported native and pair counts to zero on a full packet while retaining the same clock, selected rays and pending terms. For $n_0=(q+1)/2$, $n_1=(3q-1)/2$, and any $c\in\{0,1/3,2/3\}$, choose a center $X_0=(k+c)4^{-n_0}$. At the center all sampled total phases are $c$. On the open interval of radius $4^{-n_1}/(18q)$ about $X_0$, every remainder phase stays in the same rank because of the exact clock clearance. Thus $V=36c$ on the entire packet, and all nine shifts miss on every row. Choose a center within $2\cdot4^{-n_0}$ of $X$, at distance at least $4^{-n_0}/2$, and any rational $\Delta$ with $X+\Delta$ in that interval. The shift $Y_i\mapsto Y_i+2^i\Delta$ retains the affine Taylor recurrence and tail. Replacing $Z$ by $Z+\Delta$ retains the peeled error and periodic residues. The absolute residual in (3) changes by $-E_i2^i\Delta$ and rejects this choice. The BA-268 rows test the separate requirement of a lift on the Taylor coefficient lattice that preserves the protected congruences. The freeze replay uses the nearest dyadic center $k\cdot4^{-n_0}$ ($c=0$, lying within $4^{-n_0}/2$ of $X$) to place a dyadic translation into the interval for $c=0$ and verifies the displacement against the literal anchor at entry.

By the external theorem each rational translate has the full denominator-form bound with its own threshold. Consequently a proof using that bound for varying origins must show that the threshold applies at the tested starts. The fixed-lag theorem takes $q\to\infty$ at the **fixed** literal origin. Also, the Phase 61 fair-Cantor construction supplies fixed origins with the full denominator-form inequality and perpetual native avoidance. A second distinction is visible at $X_*$. Except for $O(\sqrt q\log q)$ starts near the ends of its runs, its total phase is within $1/(18q)$ of 0 or $1/3$ and its lift is the corresponding modal value. Thus its lag-six unequal-pair count is $O(\sqrt q\log q)$, while arbitrary lags can pair the two modal populations and produce a positive fraction. [Phase 61 full denominator-form Cantor obstruction](../phase61/w1-a1-ln2-taylor-sol.md#5-denominator-form-still-permits-perpetual-native-avoidance) · [Phase 61 discrepancy of $X_*$](../phase61/w2-ex-ln2-a1a2-sol.md#3-discrepancy-constants-and-the-missing-density)

The first remaining test for a native theorem is literal sector alignment $v=k\bmod3$ on an eligible start on each of a cofinal sequence of packets. For a discrepancy theorem, the needed estimate is a positive lower fraction of starts escaping each of the three single modal values on the **same** cofinal packets. A fixed density of the admissible disjoint pairs suffices for this. The return test in §2 identifies the two floors whose difference must be controlled. An argument based on separate periodic averages, the unwrapped signs alone, or an origin-adjusted anchor permits the frozen translation. **Open.** Neither literal estimate follows from the results here. Cross-model review is not independent human peer review.

## Verification receipt

**Finite certificate.** From the repository root, the [standalone verifier](../../scripts/phase62_w1_b1_ln2_pairs_sol.py) ran under both `python -I -B` and `python -I -B -O`. Windows CPython and Hail Linux CPython 3.14.4 each ran both modes. Hail consumed the same source through an anonymous file descriptor. Each run exited 0, stderr was empty, and all four stdout byte strings were identical. The two deliverables contain LF line endings only.

| Bytes hashed | Length | SHA-256 |
|---|---:|---|
| Python source | 14940 | `cf0af7eca2753f7e69293913c2397bb8d72bc89b7f24c7b2f531919fe133a326` |
| Stdout in each mode and host | 5460 | `40d7421cfb962a0f27f8938cf59100fb2b3746b3157ca43de531244ec9e84595` |
| Stderr in each mode and host | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
