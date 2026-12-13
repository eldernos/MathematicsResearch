# Phase 65 Q2 · A cube-root bound for √2 and a half-index test for φ

**Open.** Does the ternary digit 1 occur infinitely often in √2? The question for φ is also **Open**. Each argument below uses one root at a time. The [fixed roster](../../docs/benchmarks/classical-constants.toml) assigns √2 to BC-01 and φ to BC-04. BC-02 in the lane description denotes √3 in that roster. No benchmark status changes.

**Paper proof.** Count nonzero balanced ternary digits in positions 1 through $n$ by $W_*(n)$. For √2, without an omission hypothesis, I obtain

$$
 \liminf_{n\to\infty}\frac{W_*(n)}{n^{1/3}}\ge\sqrt[3]6,\qquad
 \limsup_{n\to\infty}\frac{W_*(n)}{n^{1/3}}
 \ge\frac{(4\sqrt[3]2)^{1/3}}{\Gamma(4/3)}.
$$

On a tail of 0s and 2s this counts changes of digit up to a bounded error. The proof gives an ordered triple inequality on **every interval** in §4. For φ, the estimate in §5 instead bounds the number of agreements between the trits at $k+1$ and $\lfloor k/2\rfloor+1$ on an outer stretch. In particular, if 1 eventually disappears and $W_*(n)=o(\sqrt n)$ along a sequence, then **each** outer digit has proportion at least $1/3-o(1)$ there. These results constrain true prefixes. Neither makes an assumption on a companion number.

**Paper proof.** There are also two infinite outer continuations with every successor error at most **one** multiple of the retained modulus, even for the full interval of cuts after the anchor. This unit-error condition excludes both specific [BA-297](../../docs/atlas/barriers.toml#L4775) witnesses. The improved paths still fail the exact lift and the size bound on the initialized signed carry.

## 1. The genuine square and the two BA-297 controls

Use $x^2+cx=A$, with $(c,A)=(0,2)$ for √2 and $(-1,1)$ for $\varphi=(1+\sqrt5)/2$. Write $D=c^2+4A$, respectively 8 and 5. Put $q_i=3^i$, $P_i=\lfloor q_i x\rfloor$, $d_{i+1}=P_{i+1}-3P_i$. For a trial prefix $p_i$ in the same integer cell define

$$
 B_i=2p_i+cq_i,\qquad F_i^*=Aq_i^2-cp_iq_i-p_i^2,\qquad
 G_i^*=B_i+1-F_i^*.
$$

On a genuine prefix use $F_i=F_i^*$ and $G_i=G_i^*$. A trial path can have another label $F_i$, with $G_i=B_i+1-F_i$.

**Paper proof.** At $p_i+s$ the scaled polynomial takes the value $s^2+B_i s-F_i^*$. It increases strictly on $[0,1]$, so $0<F_i^*<B_i+1$ selects exactly the floor. For the true floor its zero is $u_i=q_i x-P_i$. If the next digit is 1 then $1/3<u_i<2/3$ by irrationality. Evaluating at both endpoints gives $3B_i+1<9F_i<6B_i+4$. Conversely, these inequalities give opposite strict signs, so the zero lies between those endpoints and $\lfloor3u_i\rfloor=1$. The two walls are impossible even for integer trial labels, by reduction modulo 3.

The exact square is $B_i^2+4F_i^*=Dq_i^2$. For $j>i$, $h=3^{j-i}$ and intervening word $v=p_j-hp_i$, expansion gives

$$
 B_j=hB_i+2v,\qquad F_j^*=h^2F_i^*-hB_i v-v^2. \tag{1}
$$

Thus the genuine update on any outer stretch is $F_{i+1}=9F_i-3B_i d-d^2$ with $d=0,2$. For a bracketed label call this prediction $R_{i+1}$. The requirement $0<R_{i+1}<3B_i+2d+1$ selects the corresponding third uniquely by substitution for $d=0,1,2$. In particular a zero multiplies $F$ by 9, a two multiplies $G$ by 9, and the opposite label is a unit modulo 3. At any genuine positive cut $3\nmid F_i$ precisely for a nonzero last trit, when $F_i\equiv2\bmod3$. For √2, $F_i\equiv2-(P_i\bmod2)\pmod4$ and $5\nmid F_i$ since 2 is a nonsquare modulo 5. For φ, $F_i$ is odd and $5\mid F_i$ exactly when $5\mid B_i$, then $25\nmid F_i$ by the square. These conclusions alone supply no occurrence of the middle trit.

### Reconstruction before using the projection

**Paper proof.** Here is the rule of [Phase 64 T, §2](../phase64/w1-t-ternary-quad-astra.md), including the data which fix its two paths. Keep $p_{i+1}=3p_i+d$, the exact $B$ updates, the bracket and digit selection for $F_i$, and $F_i\equiv F_i^*\pmod{q_i}$. The last condition is equivalent to the square modulo $4q_i$. Start with the genuine label at $m$ and trit 2.

| Root | $m$ | $p_m$ | $B_m$ | $F_m$ | Bounds for $a=(B_i+1)/q_i$ |
|---|---:|---:|---:|---:|---|
| √2 | 9 | 27835 | 55670 | 53753 | $(282/100,284/100)$ |
| φ | 8 | 10615 | 14669 | 13511 | $(223/100,224/100)$ |

The bracket and walls check the starts. The entire cylinder has $B_m/q_m<a<(B_m+2)/q_m$. At $i>m$ put $q=q_i$, $B=B_i$ and take least residues $r=(-p_i^2)\bmod q$, $g=(p_i+1)^2\bmod q$. Offer 0 with $F_i=r$ if $r/q<a/3-2/(9q)$ and 2 with $F_i=B+1-g$ if $g/q<a/3+2/(9q)$. Switch the preceding trit whenever possible.

Both residues are positive as long as the last run has length $s\le6$. Indeed the valuations of $p_i,p_i+1$ at 3 are $0,s$ in some order since the anchor ends in 1, and $2s<i$. The sum $(r+g)/q$ is $a-1$ or $a-2$, strictly less than $2a/3$, so an offer exists. If a repeat is forced the sum must be $a-1$, since $a-2<a/3-2/(9q)$. The repeated residue fraction $z$ satisfies $a-2<z\le2a/3-1+2/(9q)$ and advances to $\{3z\}$. For √2 the band $(82/100,90/100)$ maps below $70/100$. For φ the band lies in $(23/100,495/1000)$. Below $1/3$ the image exceeds $69/100$. From $1/3$ up, distance below $1/2$ triples, so five consecutive forced repeats are impossible since $81/200>27/100$. This closes the simultaneous induction. Both outer counts are eventually linear.

At the next cuts 10 and 9 the triples $(q,F_i^*,r)$ are $(59049,149753,31655)$ and $(19683,33581,13898)$. Both rules take 0 while the genuine digit is 2. At the following cut the formal bracket fails permanently. Since $R_i-F_i^*$ is divisible by $9q_{i-1}=3q_i$, the congruence on the label gives $F_i-R_i=h_i q_i$ with $|h_i|\le2$ by the common bracket. **One more trit**, $F_i\equiv R_i\pmod{3q_i}$, forces $h_i=0$. From the anchor this is exact propagation. Requiring $F_i\equiv F_i^*\pmod{3q_i}$ at every cut gives the same result. This audits the precision boundary without treating it as a recurrence proof.

## 2. A smaller error still permits infinite avoidance

**Paper proof.** In the same cylinders, require $|h_i|\le1$ on **every** edge. This is the smallest positive error allowance in multiples of $q_i$. The old √2 path first uses a double error at cut 10, the old φ path at cut 30 (finite check below). The following different rule works in both cylinders.

Set $\epsilon=1/200$. At cut $i>m$ the incoming prediction satisfies

$$
 \epsilon\le R_i/q_i\le a-\epsilon. \tag{2}
$$

The first predictions above satisfy this. Offer each correction $h_i\in\{-1,0,1\}$ for which $F_i=R_i+h_i q_i$ is bracketed, selects an outer trit and leaves (2) true at the next cut. Prefer a switch. At most one label per digit works since each outer third has width below $q_i$.

Measure distance $z$ from the end corresponding to the preceding digit, in units of $q_i$. This is $R_i/q_i$ after 0 and $a-R_i/q_i$ after 2. For a proposed digit $d$ let $a_d'=a+(2d-2)/(3q_i)$ and $t_d=(a_d'-\epsilon)/3$. The distance of the corrected label from its **chosen** end must belong to $[\epsilon/3,t_d]$, since the distance triples at the next cut by (1) applied to the prediction. This condition itself implies the outer test. Write $t,t'$ for the repeat and switch thresholds. Both lie between $a/3-2/1000$ and $a/3-1/1000$. In order, four options cover $[\epsilon,a-\epsilon]$ after intersection with that interval.

| Choice | Range of incoming $z$ | Corrected distance from chosen end |
|---|---|---|
| Repeat exactly | $[\epsilon,t]$ | $z$ |
| Switch with correction | $[a-1-t',a-1-\epsilon/3]$ | $a-1-z$ |
| Repeat with correction | $[1+\epsilon/3,1+t]$ | $z-1$ |
| Switch exactly | $[a-t',a-\epsilon]$ | $a-z$ |

Indeed $t+t'>a-1$ and $a>2+2\epsilon/3$. A forced repeat is either low, with $z<a-1-t'<9/10$, or high, with $a-1-\epsilon/3<z<a-t'$. At most five low repeats occur in succession since $z$ triples from at least $\epsilon$. After a high repeat the corrected distance $s=z-1$ is in $(818/1000,900/1000)$ for √2 and $(228/1000,496/1000)$ for φ. For √2 the next distance $3s$ allows an exact switch. For φ it is above the low range, and consecutive high repeats send $s$ to $3s-1$. Five high repeats would make the distance below $1/2$ exceed $81\cdot4/1000>1/2-228/1000$. Thus every run has length at most ten, counting the first digit. This proves (2) inductively and gives both outer counts at least $\lfloor(i-m)/11\rfloor$ through cut $i$.

For all $i<j$ on this path the reduced absolute square holds, and the exact discrepancy in (1) is

$$
 F_j-(h^2F_i-hB_i v-v^2)
   =q_j\sum_{r=i+1}^j3^{j-r}h_r,\qquad
 \left|F_j-(h^2F_i-hB_i v-v^2)\right|\le q_j(h-1)/2. \tag{3}
$$

The formula follows by iterating the edge error. The first nonzero term dominates all later terms. Thus even this uniform bound at **all pairs** cannot force a 1. Equality with zero in (3) tests every intervening edge. In this smaller class just the extra parity $F_i\equiv R_i\pmod2$ on each edge also suffices since $q_i$ is odd. The new paths first violate it at 14 and 9. They claim neither exact propagation nor a counterexample for either real root.

## 3. An initialized signed square at the very same cuts

**Paper proof.** From now on use the genuine floors. Put $N_i=\lfloor q_i x+1/2\rfloor$, $\eta_i=N_i-P_i$, $w_0=N_0$, $w_i=N_i-3N_{i-1}$ for $i>0$, and $t_i=N_i\bmod2$. Then $w_0=1,2$ respectively, $|w_i|\le1$ for $i>0$, and $x=\sum_{i\ge0} w_i3^{-i}$. Set $W(n)=\sum_{i=0}^n |w_i|=W_*(n)+w_0$. At every cut,

$$
 \eta_i=\mathbf1_{4F_i>2B_i+1},\qquad
 A q_i^2-cN_iq_i-N_i^2=F_i-(B_i+1)\eta_i. \tag{4}
$$

These follow by evaluating the scaled polynomial at its midpoint and upper endpoint. If $d_i,d_{i+1}$ are both outer, then $\eta_{i-1}=d_i/2$, $\eta_i=d_{i+1}/2$, and

$$
 w_i=d_i+\eta_i-3\eta_{i-1}=(d_{i+1}-d_i)/2. \tag{5}
$$

In particular the signs alternate on successive changes inside an outer word. For arbitrary prefixes $W_*(n)$ is at most the number of adjacent 02 or 20 through position $n+1$, plus $2C_1(n+1)$, where $C_d$ counts fractional trits $d$. Compare [Phase 52, Theorem G](../phase52/w1-t-ternary-phi-opus.md) and [Phase 53, §1](../phase53/w1-q-sqrt2-phi-sol.md).

Let $X(z)=\sum_{i\ge0} w_i z^i$. Define the integer carries $U_k$ and absolute pair counts $D_k$ by

$$
 \sum_{k\ge0}U_k z^k=\frac{A-cX(z)-X(z)^2}{1-3z},
 \qquad D_k=\sum_{i+j=k}|w_iw_j|.
$$

In particular $U_0=A-cw_0-w_0^2$ and $U_k=3U_{k-1}-cw_k-\sum_{i+j=k}w_iw_j$ for $k>0$. This is an exact lift of the two-scale square. Splitting the signed prefix square at column $k$ gives

$$
 q_k U_k=F_k-(B_k+1)\eta_k+
 \sum_{0\le i,j\le k,\ i+j>k} w_iw_j\,3^{2k-i-j}. \tag{6}
$$

Thus a cut in a good interval uses its own $F_k,B_k$ and all previous signed digits, with (1) between any two such cuts. No incoming carry is chosen afresh.

Here is the step where an off-root control is lost. Since $X(1/3)=x$, cancellation gives

$$
 U_k=\sum_{h\ge1}3^{-h}\left(cw_{k+h}+\sum_{i+j=k+h} w_iw_j\right),
 \qquad |U_k|\le W(k)+2. \tag{7}
$$

Indeed terms with $i\le k$ cost at most $2W(k)$ (noting $|w_0|\le2$ for our roots while $|w_i|\le1$ for all $i\ge1$, and the $w_0$ term is already included in $W(k)=\sum_{i=0}^k|w_i|$). For $i>k$ the partners are $1,\ldots,h-1$ (plus $0$ at $i=k+h$, absorbed in $W(k)$) with $|w_i|\le1$, costing at most $h+1\le2h$. With $|c|\le1$, summing the uniform bound $2W(k)+2h+1$ gives $W(k)+2$.

For any integer interval $I=[a,b)$, $0\le a<b$, write

$$
 H(I)=\sum_{k=a}^{b-1}|U_k|,\quad
 R(I)=\sum_{k=a+1}^b D_k,\quad V(I)=\sum_{k=a+1}^b|w_k|.
$$

By the recurrence $3|U_k|\le |U_{k+1}|+|c||w_{k+1}|+D_{k+1}$, so

$$
 2H(I)\le R(I)+|c|V(I)+|U_b|-|U_a|. \tag{8}
$$

The parity at the same cuts follows by reducing the generating function modulo 2. The series $T(z)=\sum t_i z^i$ is $X(z)/(1-z)$ modulo 2, and $X(z)^2=X(z^2)$ there. Hence

$$
 U_k\equiv A-c t_k-t_{\lfloor k/2\rfloor}\pmod2. \tag{9}
$$

The two discriminants now give different information.

## 4. √2 forces triples of occupied signed positions

**Paper proof.** In this section $c=0$, $A=2$. Put $t_{-1}=0$, $\delta_i=t_i-t_{i-1}$, so $|\delta_i|\le |w_i|$. Define

$$
 J_k=\sum_{k/2<i\le k}\delta_i t_{k-i},\qquad l=\lfloor k/2\rfloor .
$$

The crucial lift is

$$
 U_k\equiv 2-2J_k-(-1)^k t_l\pmod4. \tag{10}
$$

Indeed $X\equiv(1+z)T$ modulo 2, so their squares agree modulo 4. Since $1-3z\equiv1+z$ modulo 4, the carry series is $2/(1+z)-(1+z)T^2$ modulo 4. The coefficient of $(1-z)T^2$ is $2J_k+t_l$ by pairing the two orientations and using $t_l^2=t_l$ at the central index (for odd $k$, subtract the preceding even diagonal). The coefficient of $2zT^2$ is $2t_l$ modulo 4 for odd $k$ and zero for even $k$. Adding yields (10).

In particular, **if $U_k=0$ then $t_l=0$ and $J_k$ is odd**. There must be some $i>k/2$ with $w_i\ne0$ and $t_{k-i}=1$. For $r=k-i$, (9) makes *both* $U_{2r},U_{2r+1}$ odd. Both cuts are at most $k$. This accounts for positions where signed cancellation could otherwise erase the entire cost. It does not assert nonvanishing of every carry.

### The local inequality and the lower limit

For $I=[a,b)$ define the nonnegative integer

$$
 L(I)=\sum_{a\le k<b}\ \sum_{k/2<i\le k}
 |w_i|\left(D_{2(k-i)+1}+D_{2(k-i)+2}\right).
$$

On every such interval, with $W=W(b)$,

$$
 4|I|\le L(I)+2R(I)+(W+2)^2. \tag{11}
$$

To see this, charge each $k$ to $|U_k|$ if nonzero and otherwise to the preceding witness, allowing all qualifying witnesses. For fixed $i$ the allowed $r=k-i$ form $[u,v)=[\max(0,a-i),\min(i,b-i))$. Skip empty intervals. We have $2v\le b$, and

$$
 4\sum_{u\le r<v}t_r\le2H([2u,2v))\le R([2u,2v))+W+2
$$

by (9), (8) and (7). Multiply by $|w_i|$ and sum. The pair terms give $L(I)$ exactly. The remaining $4H(I)$ costs at most $2R(I)+2(W+2)$. This proves (11).

For $I=[0,n)$ the triples $(i,j,h)$ in $L(I)$ have $j+h\le2i$ and all indices at most $n$. At most two of three choices of distinguished slot can meet that inequality, unless all indices agree. More explicitly, if all three cyclic inequalities hold, summing gives equality in each, forcing equality of the indices. Averaging the indicators over the three cyclic rotations, with product weights invariant and $|w_i|\in\{0,1\}$, gives

$$
 3L([0,n))\le2W(n)^3+W(n).
$$

Since $R([0,n))\le W(n)^2$, (11) implies

$$
 12n\le2W(n)^3+W(n)+6W(n)^2+3(W(n)+2)^2. \tag{12}
$$

This proves the stated lower limit. In ordinary trits, a consequence without any omission hypothesis is that the count of 02 and 20 together plus twice the count of 1 through position $n+1$ is at least $(6n)^{1/3}-O(1)$.

**Paper proof, norm form.** Let $Z(n)$ count $2\le j\le n$ with $27\nmid F_j G_j$. The identity $F_j\equiv-P_j^2\bmod3$ and its companion $G_j\equiv(P_j+1)^2\bmod3$ show that a 1 gives two units. On a 0 the lower norm is multiplied by 9, on a 2 the upper norm is multiplied by 9. Thus among outer endings $Z$ counts exactly those whose preceding digit differs. Each nonzero $w_i$ for $1\le i<n$ either has $d_i=1$ or has a different following digit by (5). Charge it to $i$ in the former case and to $i+1$ in the latter. Only the first position can be lost and each cut costs at most twice. Hence

$$
 2 Z(n)+1\ge W_*(n-1)\ge (6n)^{1/3}-O(1).
$$

**Conditional.** After a last 1, the two types $v_3(F_j)=2$ and $v_3(G_j)=2$ are precisely 20 and 02 respectively, apart from the initial boundary. Each count separately is at least $(6n)^{1/3}/2-O(1)$, by alternation of switches. This conclusion concerns the true norms in the same prefixes used for (11).

### The upper limit along a subsequence

Also $2\le |U_k|+\sum_{i=0}^k |w_i|t_{k-i}$. For $U_k=0$ the coefficient of $(1-z)T^2$ is $2$ modulo 4 by (10), and its absolute value is bounded by the displayed convolution. For odd $U_k$ the coefficient is odd by (9), and for $|U_k|\ge2$ no further argument is required. Summing for $k<m$ and bounding $4\sum_{r<m-i}t_r$ as above, now allowing cuts up to $2m$, gives with $W=W(2m)$

$$
 8m\le \sum_{2i+j+h\le2m}|w_iw_jw_h|
       +2(W^2+W+2)+W(W+2). \tag{13}
$$

If the upper limit is finite, take any larger $C$. The counting measure of $|w_i|$ has cumulative function bounded by $K+C t^{1/3}$ on $t\ge0$ for some constant $K$. For the first coordinate $2i$ replace $C$ by $2^{-1/3}C$. Replacing the three measures by these cumulative upper envelopes increases the simplex mass, by integration one variable at a time over an initial interval. Terms using the atom $K$ at zero cost $O(m^{2/3})$. The three continuous factors give $2^{-1/3}C^3\Gamma(4/3)^3\cdot 2m$. Indeed on the unit simplex the integral against three copies of $d(t^{1/3})$ is $\Gamma(4/3)^3/\Gamma(2)$, by two beta integrals. Divide (13) by $2m$ and let $C$ decrease to the upper limit. This proves the second bound in the introduction.

## 5. φ forces agreement costs at two scales

**Paper proof.** Here $c=-1$, $A=1$. By (9) the carry $U_k$ is odd precisely when $t_k=t_{\lfloor k/2\rfloor}$. If $d_{M+1},\ldots,d_b$ are all outer and $a\ge2M$, then $P_k\bmod2$ is constant from $M$ through $b$. Thus (4) identifies this parity test with agreement of the two digits at $k+1,\lfloor k/2\rfloor+1$ on $I=[a,b)$. Equivalently the two positive norms $F_{k+1}, F_{\lfloor k/2\rfloor+1}$ are either both divisible by 3 (in fact by 9) or both coprime to 3. For disagreements exactly one is a unit modulo 3, the other divisible by 9. Let $E(I)$ count agreements. With $W=W(b)$,

$$
 2E(I)\le2H(I)\le R(I)+2W+2,\qquad
 3\min(C_0(b),C_2(b))\ge |I|-E(I). \tag{14}
$$

The first inequality uses (7)–(8). For the second, each disagreement uses one occurrence of each digit and a position can be used once as the later slot and at most twice as the earlier slot. In particular either at least half of $I$ gives opposite divisibility, or $R(I)+2W+2\ge|I|$. For $a=2M$ fixed and $b\to\infty$ along any subsequence with $W_*(b)=o(\sqrt b)$ we have $E(I)=o(b)$ by $R(I)\le W^2$. This proves the conditional proportion bound. No comparable claim about balanced support growth for φ follows from (10), whose constant term and linear coefficient used √2.

## 6. Applying the tests inside the common intervals

**Paper proof.** Use the [Phase 64 window implication, §1](../phase64/w1-t-ternary-quad-astra.md) separately for each root. For every sufficiently large integer $H$, let $M=\lfloor(\log_3 H)/5\rfloor$. Either a 1 occurs in $(M,H]$ or there is $n\ge H^{5/6}/20000$ such that, writing $s=\lfloor n^{3/4}/100000\rfloor$, $n+s\le H$, every $b\in[n,n+s]$ satisfies

$$
 \min(C_0(b),C_2(b))>\sqrt{4b/\pi}+b^{1/4}/600.
$$

These are consecutive **prefix counts**. They impose no constancy on the trits. In the second case $n>2M$ eventually. Simultaneously, for **every** nonempty $I=[a,b)\subset[n,n+s)$, the actual norms at its two endpoints obey (1), the signed lift (6) has the bound (7), and the following conclusions hold.

* For √2 use (11) on $I$. In particular on $[n,n+s)$, either $W(n+s)\ge\sqrt{s}/2$ or $L([n,n+s))\ge3s$ for all sufficiently large $H$, since $2R+(W+2)^2\le3W^2+4W+4$. On every prefix ending at a good cut $b$, (12) forces at least $(6b)^{1/3}-O(1)-M$ switches **through position $b$** after $M$, using (5) and allowing the one endpoint. The triple demand uses actual differences of outer bits after $M$ and the genuine earlier coefficients, including the integer part. It does not localize all three summands inside $I$.
* For φ, (14) holds on $I$ itself and on $[2M,b)$. Thus at each good $b$ either both counts exceed $b/6$ or $W(b)\ge\sqrt b-O(1+M/\sqrt b)$, which costs at least $\sqrt b-O(M+1)$ changes after $M$ through $b$ by (5). In the former case there is no asserted lower bound of that order on switches. On the short interval, (14) tests the actual half-index cuts without assuming they too are good.

**Conditional.** Under eventual omission for the chosen root the second case holds for every sufficiently large $H$. For √2 the two bounds on balanced support transfer to the count of outer switches, with half the respective constants for each orientation separately since the orientations alternate. For φ the small-support alternative forces both outer proportions into $[1/3-o(1),2/3+o(1)]$ along the indicated sequence. Neither conclusion is a disjunction about a second number.

### What the tests exclude

**Paper proof.** The formal square and (1) hold on every path. A cofinal genuine bracket for that very square would force the real to equal $x$ by convergence of the prefix rationals. The signed carry has the same decisive dependence on the initialization. For a different trial real $y$ in the same cylinder, with its own nearest digits, direct convergence of the series at $1/3$ gives $3^{-k}U_k\to A-cy-y^2\ne0$. Thus (7) eventually fails on both old and both improved controls, although (9) and the applicable formal congruence (10) continue to hold. In particular the signed size argument distinguishes them without testing their digit statistics. The count overshoots, the growth lower bounds alone and the reduced square tests accepting both old paths are rejected as recurrence arguments. The unit-error controls of §2 meet even (3) and have linearly many switches. They do **not** meet (7) or the exact square for their bracketed labels. Compare the distinct projections studied in [Phase 62, §§1–3](../phase62/w2-ex-ternary-a-astra.md) and [Phase 63, §§4–6](../phase63/w1-c2-sqrt2-ternary-astra.md). No claim about their moving-prime or polynomial separation tests is needed here.

There is a further distinction if the carry itself is projected. In (6) replace $F_k^*$ by the bracketed trial label and keep the trial digits. The resulting integer is $\widetilde U_k=U_k+(F_k-F_k^*)/q_k$. It passes the size bound (7) at every outer trial cut. Indeed the signed norm term after division by $q_k$ has magnitude below 1 by the outer test and $B_k+1<3q_k$ in these cylinders. The old square after division has magnitude at most $W(k)/2$ by summing $3^{k-i-j}$ over $j>k-i$ for fixed $i$. But at the first defect the correction is $\pm1$ or $\pm2$. Thus the projected integer fails the formal series coefficient modulo 4 there. For both unit-error paths it fails even (9). This rejects the substitution of small bracketed labels into the signed argument.

**Open.** For √2 a first unproved sufficient step is to deduce from an initialized outer continuation that some interval has $4|I|>L(I)+2R(I)+(W(b)+2)^2$. For φ the analogous step is to force $2E(I)>R(I)+2W(b)+2$. Dense switching can make the pair and triple budgets large. The precise unsolved assertion in each case is that for every genuine $M$ some $i\ge M$ has $3B_i+1<9F_i<6B_i+4$ under the unique propagation from that anchor. The arithmetic restrictions here do not prove that assertion.

## 7. Exact replay

**Finite certificate.** Base 250deacac3e2a771e6ea40e00ef4a8fb92737f57 on research/phase-65-classical-repetitions. The [standalone verifier](../../scripts/phase65_w1_q2_ternary_quad_astra.py) uses integer square roots at each cut, independently of the next-trit rule. It checks all 16,290 bracketed labels with $1\le B\le180$, both implications on both literal prefixes through 4,096, and all pairs of distinct cuts through 384 for each root. The 59,434 checks of (10) include every signed word of length eight following the integer 1, at every prefix including the empty word. The 147,840 interval checks of (8) include 32,896 intervals per root starting at or after 128. All 73,920 √2 intervals also pass (11). The 147,840 true two-cut transports use the same horizons. The counts $Z(4096)$ were 3,190 for √2 and 3,158 for φ. There are **1,032,653** successful checks in each process (post-audit `R1-Q2` `M1`/`M2`/`N3` tightening, adding genuine balanced pre-anchor trial digits, synthetic outer-only $\varphi$ interval checks of (14), and tight mod-2 rejection; pre-fix audited run had `1,027,948` checks with identical wall-loss cuts `12, 12, 17, 12`), including 20 negative fixtures (15 syntax or constructor tests and five arithmetic rejections).

| Root | True counts 0,1,2 | Last sufficient-count failure | $W(4096)$ | Sum of absolute carries on $[0,384)$ | Zero carries there |
|---|---|---:|---:|---:|---:|
| √2 | 1387, 1361, 1348 | 30 | 2755 | 1252 | 48 |
| φ | 1398, 1330, 1368 | 20 | 2716 | 1640 | 46 |

The sufficient test rounds both radicals upward with $4/\pi<32/25$. Entries below count only the trits after the anchor through 4,096. The jump histogram is in order $-2,-1,0,1,2$ for corrected labels strictly after the anchor through cut 4,095. The last three columns report the first nonzero jump, the first failed formal bracket and the first failure of (7). The trial carry uses the actual trial nearest digits fixed by the next outer trit.

| Path | Counts 0,2 | Longest run | Jump histogram | Jump | Bracket | Carry |
|---|---|---:|---|---:|---:|---:|
| BA-297 √2 | 2043, 2044 | 1 | 3, 1020, 2041, 1, 1021 | 10 | 11 | 12 |
| BA-297 φ | 2046, 2042 | 5 | 225, 1212, 1199, 1215, 236 | 9 | 10 | 12 |
| Unit error √2 | 2035, 2052 | 6 | 0, 706, 2658, 722, 0 | 14 | 15 | 17 |
| Unit error φ | 2035, 2053 | 8 | 0, 1217, 1629, 1241, 0 | 9 | 10 | 12 |

The finite checks include every pair from each anchor through 96 additional cuts for (3) or the corresponding doubled bound. The measured prefixes establish no asymptotic result.

~~~sh
python -I -B scripts/phase65_w1_q2_ternary_quad_astra.py
python -I -B -O scripts/phase65_w1_q2_ternary_quad_astra.py
~~~

Windows 11 AMD64, CPython 3.13.13, from the repository root. Both exits were 0, both stderr streams empty and the two raw stdout streams byte-identical. No newline normalization was applied. Source and stdout have zero CR bytes and no BOM. The external AST census found zero true divisions, assertions, floating or complex literals, and floating or complex constructor names. The embedded guard uses explicit exceptions under optimization too.

| Artifact | Bytes | LF | SHA-256 of raw bytes |
|---|---:|---:|---|
| Verifier | 17225 | 427 | 41640e849ec082439c722100df6357f2f1bf5a26c5ccc877263443725be666ee |
| Each stdout | 775 | 9 | 5b2f115caf2abd8f8dda5f5ac54a5d8162454c3bde7df17f6a420288ba281091 |
| Each stderr | 0 | 0 | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |

**Evidence scope.** The deductions are **Paper proof** and the replays are **Finite certificate**. Statements under omission are **Conditional**. The recurrence targets are **Open**. No new **Kernel-verified**, **Lean-supported paper proof** or **External input** claim is made. Cross-model review is internal review and is not independent human peer review. No priority claim is made. (All findings `M1`–`M2` and `N1`–`N3` from `r1-q2-ternary-quad-review-neon.md` have been incorporated, superseding the pre-repair `15,388`-byte verifier digest `0faf10815c...` and stdout digest `c81d85f5be...`.)
