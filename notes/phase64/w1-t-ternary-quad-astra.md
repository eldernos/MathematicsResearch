# Phase 64 T · Common ternary cuts and one missing ternary digit of precision

**Open.** For √2 the recurrence of the ternary digit 1 remains open here. For φ = (1+√5)/2 the same question remains open here. The two arguments below apply separately, with no hypothesis on the other number. BC-01 and BC-04 have no status change. Cross-model review is not independent human peer review.

## 1. Common cuts

Write $C_j(n)$ for the count of fractional trits equal to $j$ through position $n$ in the greedy expansion of the specified number. Call an absolute cut $n$ good if

$$
\min(C_0(n),C_2(n))>c\sqrt n+n^{1/4}/600,\qquad c=\sqrt{4/\pi}.
$$

**Paper proof.** For $x=\sqrt2$, for every sufficiently large integer $H$, put $M=\lfloor(\log_3 H)/5\rfloor$. Either there is a 1 at some position in $(M,H]$, or there is an integer $n$ with

$$
H^{5/6}/20000\le n,\qquad n+\lfloor n^{3/4}/100000\rfloor\le H
$$

such that **every** cut from $n$ through $n+\lfloor n^{3/4}/100000\rfloor$ is good.

**Paper proof.** For $x=\varphi$ the identical assertion holds with its own counts, alternatives and starting cut.

**Conditional.** For √2 under eventual omission, the second conclusion holds for every sufficiently large $H$. For φ under its own eventual omission, the second conclusion likewise holds for every sufficiently large $H$. The [Phase 63 exchange, §§1–2 and 5](../phase63/w2-ex-quad-ternary-ac-astra.md) gave separate unbounded sets of cuts. Even coincidence infinitely often follows by an elementary crossing argument. If the less frequent outer digit eventually stays the same, use its subsequence. Otherwise at unbounded ties the two counts are each $(n-O(1))/2$. The window and run lengths above need further estimates.

### Uniform carry cost

**Paper proof.** Work along any unbounded sequence of $H$ for which the first alternative fails. In $x^2+bx=c_0$ use $(b,c_0)=(0,2)$ for √2 and $(-1,1)$ for φ. Count 2 using $x$, and 0 using $2-x$, whose coefficients are $(-4-b,c_0-4-2b)$ and whose fractional trits are the exact complements by irrationality. For this paragraph take the coefficients of the chosen coordinate, its floor $P_M$ at $Q=3^M$, $B=2P_M+bQ$, $F=c_0Q^2-bP_MQ-P_M^2$. Both $|B|$ and $|F|$ are $O(Q)$ by the quadratic equation and the fractional part in $(0,1)$.

For $1\le j\le H-M$ write the shifted trits as $2e_j$, $e_j\in\{0,1\}$. Write $S(k)=\sum_{j\le k}e_j$, $r_k=\sum_{j=1}^{k-1}e_j e_{k-j}$, $P(k)=\sum_{s\le k}r_s$ (pair mass, distinct from the subscripted floor), $A(k)=\sum_{s\le k}(r_s-2)_+$. The initialized carry is

$$
U_0=F,\qquad U_k=3U_{k-1}-2Be_k-4r_k.
$$

One must allow arbitrary trits beyond $H$. There extend $e_j$ by half the actual trit. Expanding the true quadratic tail gives $U_k=\sum_{j\ge1}3^{-j}(2Be_{k+j}+4r_{k+j})$. Since $r_{k+j}\le S(k)+j$ (if $j\le k$, every $i>k$ has partner $k+j-i<j\le k$, giving $r_{k+j}\le S(k)+j-1$; if $j>k$, then $r_{k+j}\le 2S(k)+(j-k-1)\le S(k)+j-1$ using $S(k)\le k$), we still have $-|B|\le U_k\le |B|+2S(k)+3$ throughout the measured range.

For φ in either coordinate $F$ is odd and the carry stays odd. For √2 in either coordinate $B$ is even and $F\equiv 1$ or $2\pmod 4$, so $U_k\equiv3U_{k-1}\pmod4$ never vanishes modulo 4. Let $\lambda_k\in\{1,2,3\}$ represent $U_k$ modulo 4. On zero stretches 1 and 3 alternate or 2 persists, hence $\sum_{k<t}\lambda_k\ge2t-S(t)-1$ (starting at 0). A negative carry followed by $J=M+4$ zeros would drop below $-|B|$, since $3^J>|B|$. Thus at most $J(S(t)+1)$ negative cuts occur through $t$, including the last incomplete stretch. For $v_k=(U_k-\lambda_k)/4$ the total negative part is $O(E_t)$ with

$$
E_t=(M+1)3^M(S(t)+1).
$$

Summing gives $2\sum_{k<t}U_k=4P(t)+2BS(t)+U_t-U_0$. Consequently $\sum_{k<t}(v_k)_+\le(P(t)-t)/2+O(E_t)$. Using $(3\lambda_{k-1}-\lambda_k)/4\le2$ in the recurrence gives $(r_k-2)_+\le3(v_{k-1})_++(-v_k)_++|B|e_k/2$. Thus uniformly for both coordinates

$$
P(t)\ge t-O(E_t),\qquad A(t)\le\tfrac32(P(t)-t)+O(E_t). \tag{1}
$$

### Localizing the square-root envelope

**Paper proof.** Let $N=2X$ be the largest even integer at most $H-M-H^{3/4}$ and $L=\lceil N^{5/6}/10000\rceil$. We claim that at some $t\in[L,N]$ both shifted counts exceed $c\sqrt t+t^{1/4}/590$. Otherwise along an unbounded sequence, one fixed coordinate on each interval obeys this upper envelope throughout. Indeed the counts sum to $t$, so a swap of the smaller coordinate would require the two counts to cross near $t/2$, which exceeds the envelope $c\sqrt t+t^{1/4}/590$ for $t\ge L$. Choose this smaller coordinate. Then $E_N=O(H^{7/10}\log H)=o(N^{3/4})$.

Put $D=N^{1/4}/590$. The counting measure of the support through $N$ has cumulative function bounded on $[0,N]$ by

$$
G(v)=D+c\sqrt{\max(v,L)}.
$$

This uses monotonicity before $L$. The measure with cumulative function $G$ has an atom at 0. Replacing both factors by this measure increases the mass of the triangle $s+t\le N$ by cumulative domination, applied one variable at a time. Compare it with the measure of cumulative function $G_0(v)=D+c\sqrt v$. Their difference is supported on $[0,L]$, has total mass zero and moves the density $c/(2\sqrt v)$ from there to 0. Its self-convolution has zero total contribution since $2L<N$. The two cross terms therefore give

$$
P(N)\le N+2cD\sqrt N+D^2+
2\int_0^L c(\sqrt N-\sqrt{N-v})\frac{c}{2\sqrt v}\,dv
\le N+2cD\sqrt N+D^2+c^2 L^{3/2}/\sqrt N .
$$

Here the continuous square contributes $\pi c^2 N/4=N$. The last bound uses $\sqrt N-\sqrt{N-v}\le v/\sqrt N$. This cancellation is why the uncontrolled initial segment can reach the power $5/6$.

For the profile alone the global envelope $c\sqrt v+D+c\sqrt L$ suffices. Its additive term is $o(\sqrt X)$, and (1) gives $P(i)\ge i-o(X)$ uniformly through $X$. Thus [exchange §2, (3)–(5)](../phase63/w2-ex-quad-ternary-ac-astra.md) yields $S(i)=c\sqrt i+o(\sqrt X)$ uniformly through $X$ and then $A(2X)>X^{3/4}/100$ eventually along the sequence of varying finite supports $E_H\cap[1,N_H]$. This transfer is legitimate because (2) of Phase 63 is a finite inequality, the Abel deficit and rectangle estimate use only cuts through $2X$, and every $o(\cdot)$ error in (2), (4) and (5) depends only on $N$ and the uniform envelope rather than on the individual support. In detail, a deficit $\epsilon\sqrt X$ at $i$ persists at half size over the preceding $\epsilon^2 X/(4c^2)$ units, losing order $X$ in the Abel integral. The resulting profile gives the close-pair limit and degree bound of (4) there with $k=128$ and degree threshold $X^{1/4}/2$.

But the sharper triangle estimate and (1) imply

$$
\limsup A(2X)/X^{3/4}
\le 2^{3/4}\tfrac32(2c/590+c^2/10^6)<1/100
$$

by $2^{3/4}<27/16$ and $c<8/7$. This proves the claim. Set $n=M+t$. The shift costs $O(M/\sqrt t)=o(1)$ in the threshold. Over the stated run the square-root term rises by at most $c n^{1/4}/200000$ and the fourth-root term by $O(1)$. The slack $1/590-1/600>c/200000$ and monotonicity prove the result, since $N/H\to1$ and the reserved end interval accommodates the run.

## 2. The absolute bracket and the missing lift

**Paper proof.** Return to the original positive root only. For a trial prefix $P_i$ put $Q_i=3^i$, $B_i=2P_i+bQ_i$, and denote the formal square by $F_i^*=c_0Q_i^2-bP_iQ_i-P_i^2$. With $\Delta=b^2+4c_0$, the exact identities are

$$
B_i^2+4F_i^*=\Delta Q_i^2,\quad
P_{i+1}=3P_i+d,\quad B_{i+1}=3B_i+2d,\quad
F_{i+1}^*=9F_i^*-3B_i d-d^2.
$$

The bracket $0<F_i^*<B_i+1$ selects the true floor in the integer cell, by strict increase of the quadratic between the two neighboring integers after scaling. For any integer label $0<F_i<B_i+1$, the predicted successor $R=9F_i-3B_i d-d^2$ is in $(0,B_{i+1}+1)$ for exactly one trit. The three ranges are separated by $9F_i=3B_i+1,6B_i+4$, impossible equalities modulo 3. The middle range is precisely [exchange (14)](../phase63/w2-ex-quad-ternary-ac-astra.md). See also the [φ initialization](../phase63/w1-c1-phi-ternary-sol.md) and [√2 initialization](../phase63/w1-c2-sqrt2-ternary-astra.md).

Consider the relaxation retaining the exact prefix and $B$ updates, genuine initial label, bracket, trit selection by the label, and

$$
F_i\equiv F_i^*\pmod{Q_i},\qquad
B_i^2+4F_i\equiv\Delta Q_i^2\pmod{4Q_i}.
$$

These congruences are equivalent. As a consequence of the cut congruence (not an additional constraint), $R\equiv F_{i+1}^*\pmod{3Q_{i+1}}$ and hence the edge satisfies $F_{i+1}\equiv R\pmod{Q_{i+1}}$. In the cylinders below $B_i+1<3Q_i$. Hence **one additional trit** of edge precision, modulo $3Q_{i+1}$, forces equality because both labels are inside that bracket. The same conclusion follows from imposing the absolute congruence modulo $3Q_i$ on $F_i-F_i^*$ at every cut, by induction from the genuine anchor. This is a sharp precision boundary for these two tests in the stated relaxation.

### Two explicit surviving paths

**Paper proof.** Start at the following genuine cuts. The displayed first trit is the next digit.

| Root | Anchor $m$ | $P_m$ | $B_m$ | First trit | Range of $a=(B_i+1)/Q_i$ |
|---|---:|---:|---:|---:|---|
| √2 | 9 | 27835 | 55670 | 2 | $(2.82,2.84)$ |
| φ | 8 | 10615 | 14669 | 2 | $(2.23,2.24)$ |

The entries follow by integer substitution in the bracket and walls. The range holds throughout each cylinder since $B_m/Q_m<a<(B_m+2)/Q_m$. Both anchors end in 1. At later cuts set $q=Q_i$, $B=B_i$, and take least residues

$$
r=F_i^*\bmod q,\qquad g=(B+1-F_i^*)\bmod q.
$$

These are the residues of $-P_i^2$ and $(P_i+1)^2$. Neither vanishes along the construction. Indeed if the preceding identical outer run has length $s$, then the 3-adic valuations of $P_i,P_i+1$ are $s,0$ in some order, by the preceding different trit or anchor. For $s\le6$ we have $2s<i$ since $i\ge m+s$. This gives a simultaneous induction with the run bound below.

Offer digit 0 with label $r$ when $r/q<a/3-2/(9q)$, and 2 with label $B+1-g$ when $g/q<a/3+2/(9q)$. These are exactly the strict outer tests for the two labels. Both satisfy the bracket and congruence. If neither is available then $(r+g)/q\ge2a/3$, yet $(r+g)/q$ is $a-1$ or $a-2$, both smaller since $a<3$. Prefer switching the preceding digit whenever possible.

If a repeat is forced, let $z=r/q$ for a repeated 0 and $z=g/q$ for a repeated 2. The other residue fraction is at least $a/3-2/(9q)$, excluding a sum of $a-2$ since $a<2.84$. Hence

$$
a-2<z\le 2a/3-1+2/(9q).
$$

During repeats $z$ advances by $z\mapsto\{3z\}$, from the square residues of $P_i$ for 0 and $P_i+1$ for 2. For √2 the forced band lies in $(0.82,0.90)$, mapped below $0.70$. For φ it lies in $(0.23,0.495)$. Below $1/3$ the next fraction is above $0.69$. From $1/3$ upwards the distance below $1/2$ triples, so four successive such steps give distance greater than $81/200>0.27$. Thus five successive forced repeats are impossible in the φ band as well (if below $1/3$ before the last step, the next value leaves). This proves the induction, even with a spare unit in the cap of six. Every seven consecutive tail trits contain both outer digits, giving both overshoots at all sufficiently large cuts.

At cut 10 for √2 and cut 9 for φ the rule chooses 0 where the genuine next trit is 2, by direct substitution. The triples $(Q_i,F_i^*,r)$ are $(59049,149753,31655)$ and $(19683,33581,13898)$ respectively. The first label defect there is a nonzero multiple of $Q_i$ of magnitude below $3Q_i$. At the following cut the formal square loses its bracket forever, since the prefix cylinders have separated. The relaxed labels continue to pass. The paths therefore violate precisely the required unique successor lift at the first defect. They make no claim to pass all other consequences of the true quadratic, such as the separation results of the Phase 63 notes.

**Open.** On the genuine orbit there is no freedom to change lifts. What is missing is a proof that its uniquely propagated labels enter the middle interval at arbitrarily late cuts. A strict bracket exit for genuine floors themselves is impossible. A contradiction must concern a proposed outer continuation with exact propagation. The common counts and the reduced congruences alone allow the paths just constructed.

## 3. Replay

**Finite certificate.** Run the [integer checker](../../scripts/phase64_w1_t_ternary_quad_astra.py) with Python in isolated mode, once with `-I -B` and again with `-I -B -O`. Local and Hail replays of the source via standard input gave exit 0, empty stderr and identical stdout in both modes. SHA-256 after LF normalization was `d590eeda3af90e6d8efcf994b99e56401c9903088e1ff9f34295ddeb528f314a` for source and `15c63e3b1108cb27cb17482a06caef1582e53b0a0694ceb08c8d32f6622f6861` for stdout.

| Root | Actual counts 0,1,2 through 4096 | Last failure of sufficient test | Trial counts after anchor | Longest trial run | First label defect | Inexact edges |
|---|---|---:|---|---:|---:|---:|
| √2 | 1387,1361,1348 | 30 | 2043,0,2044 | 1 | 10 | 2045 |
| φ | 1398,1330,1368 | 20 | 2046,0,2042 | 5 | 9 | 2888 |

The sufficient test rounds up both radicals using $4/\pi<32/25$. Trial counts even discard the anchor contribution. These finite measurements establish no limiting result and the actual prefixes contain 1s. The window implication rests on §1 alone. No Lean verification or historical priority claim is made.
