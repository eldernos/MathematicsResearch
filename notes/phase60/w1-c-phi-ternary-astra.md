# Phase 60 Track C — The parity of a companion square remainder

**Paper proof (with restricted-denominator External input for the final $o(n)$ sentence).** Let $Q=3^n$ and $S=\lfloor Q\sqrt5\rfloor$. If $n\ge4$ and $(S^2\bmod Q)/Q\in[4/81,1/2]$, the next two ternary digits of $\varphi=(1+\sqrt5)/2$ contain a **1 if and only if the integer $S^2\bmod Q$ is even**. Consecutive wide-band hits with odd remainders follow the unique branch cycle $1\to3\to4\to2\to1$. It reads the periodic word $0022$ in $\varphi$. A genuine run starting at $n$ has length $o(n)$ as $n\to\infty$, using the restricted-denominator theorem (External input) cited below.

**Conditional.** Cofinal visits to the union of the three $\varphi$ bands and the wide $\sqrt5$ band give recurrence of both outer trits of $\varphi$. Restricting the wide hits to even remainders, and also admitting the narrow $\sqrt5$ band, gives a sufficient cofinal target for all three trits. Its one-cut phase length exceeds $303520/10^6$, compared with less than $137747/10^6$ for the three $\varphi$ bands alone. **Open.** Establishing either cofinality for the actual orbit remains the missing step.

## 1. The two floors at one cut

**Paper proof.** Put $P=\lfloor Q\varphi\rfloor$, $u=Q\varphi-P$, $v=Q\sqrt5-S$, $c=\lfloor2u\rfloor$, $R=P^2\bmod Q$ and $T=S^2\bmod Q$, using least nonnegative remainders. Both tails are irrational and lie strictly between zero and one. The floor, norm and residue identities are

$$
\begin{aligned}
S&=2P-Q+c,& v&=2u-c,& c&=(S+Q)\bmod2,\\
F&=Q^2+PQ-P^2=\sqrt5\,Qu-u^2,&
D&=5Q^2-S^2=4F-c(4P-2Q+c),\\
R/Q&=\{-\sqrt5\,u+u^2/Q\},&
T/Q&=\{-2\sqrt5\,v+v^2/Q\},&
T&=(4R+4cP+c^2)\bmod Q .
\end{aligned}
$$

In particular the zero-carry branch reads $T/Q=\{4R/Q\}$. The one-carry branch uses the same $P$. For a block of $h$ successive trits put $B=3^h$, and let $a,b$ be its values in $\varphi,\sqrt5$, respectively. Primes denote the cut at $n+h$. Expanding the squares and applying the floor identity twice gives

$$
\begin{aligned}
P'&=BP+a,& S'&=BS+b,& b&=2a+c'-Bc,\\
R'&=(B^2R+2BaP+a^2)\bmod BQ,&
T'&=(B^2T+2BbS+b^2)\bmod BQ,\\
F'&=B^2F+Ba(Q-2P)-a^2,& u'&=\{Bu\},& v'&=\{Bv\}.
\end{aligned}
$$

At a genuine cut $0<F<2P-Q+1$ follows by evaluating $Q^2+QX-X^2$ at $P,P+1$. On the positive branch $P\ge Q$, this bracket uniquely specifies $P$.

**Paper proof with finite rational comparisons.** Write $A$ for the union of the open raw $\varphi$ intervals $(345,419)/1000$, $(669,709)/1000$ and $(172,212)/1000$. Their lengths sum to $77/500$. For $n\ge10$ each forces $0,1,2$ in positions $n+1,\ldots,n+7$. Write $W=[4/81,1/2]$ and $N=[0,1/20000]$ for the **closed** raw $\sqrt5$ intervals. At $n\ge4$, $W$ forces a $1$ in the next two trits of $\sqrt5$. At $n\ge12$, $N$ forces all three trits within six places of $\sqrt5$ and thirteen places of $\varphi$. Membership in $A$ tests $R/Q$, while membership in $W,N$ tests $T/Q$. [Phase 59 macro bands](../phase59/w1-w-wildcard-neon.md) · [Phase 58 companion windows](../phase58/w2-ex-ternary-ac-sol.md)

For the endpoint check let $f_Q(t)=\lambda t-t^2/Q$, with $\lambda=\sqrt5$ or $\sqrt{20}$, and $Q\ge Q_0$. For a raw band with endpoints $l,h$, every possible tail belongs to a branch $j-h\le f_Q(t)\le j-l$, with $1\le j\le\lceil\lambda\rceil$. Indeed $f_Q(t)>0$ on the open tail interval. Take rational bounds $\lambda_-<\lambda<\lambda_+$ using the integer square root at scale $10^{12}$. Clip the following intervals to $[0,1]$:

$$
I^{\rm in}_j=
\left(\frac{j-h+1/Q_0}{\lambda_-},\frac{j-l}{\lambda_+}\right),
\qquad
I^{\rm out}_j=
\left[\frac{j-h}{\lambda_+},\frac{j-l+1/Q_0}{\lambda_-}\right].
$$

The first lies in the strict interior of the band preimage and the second contains the closed preimage on that branch. Empty intervals contribute nothing. Rational cylinder endpoints cannot be genuine irrational tails. Enumerating the depth-$H$ cells meeting the outer intervals proves the assertions, including the narrow endpoint zero. There are 306 depth-seven cells in the outer check for $A$. For the narrow companion check lift $v$ to $u=(c+v)/2$ for both carries.

### The wide-band parity test and its one surviving cycle

**Paper proof.** On $W$ put $j=(D+T)/Q=\lceil D/Q\rceil$. The preceding bounds with $Q_0=81$ give exactly four possible branches. In branch order $j=1,2,3,4$, the ranges for $v$ lie respectively in $(1/9,2/9)$, $(1/3,4/9)$, $(5/9,2/3)$ and $(7/9,8/9)$. Passing to $u=(c+v)/2$ gives the following conclusions.

- If $c\equiv j\bmod2$, a $1$ occurs within two places of $\varphi$. For $(j,c)=(1,1),(4,0)$ it is the **first** trit. For $(2,0),(3,1)$ the words are respectively $01,21$.
- For the other carry, the two trits in branch order are exactly $00,20,02,22$.

Since $Q$ is odd, $D\equiv1-S\equiv c\bmod2$. Thus $T=jQ-D$ is even precisely in the first case. The equivalence includes both endpoints of $W$.

For an odd-remainder wide hit, denote its four outer intervals in $u$ by $J_j=(c+I^{\rm out}_j)/2$ with $c=1-(j\bmod2)$. In branch order they lie inside $(55,109)/1000$, $(667,721)/1000$, $(279,333)/1000$, $(891,945)/1000$. Tripling these four rational intervals modulo one gives $(165,327)/1000$, $(1,163)/1000$, $(837,999)/1000$, $(673,835)/1000$. Comparison leaves only $1\to3$, $3\to4$, $4\to2$, $2\to1$. Every genuine consecutive run projects to this graph by $u'=\{3u\}$. Each edge is realized in the phase relaxation by a rotation of $1/10,3/10,9/10,7/10$. Those phases lie strictly inside the respective lifted wide intervals even with $Q_0=81$. This gives the complete directed cycle census of the odd-wide graph.

If $L\ge1$ such cuts follow one another, $L+1$ trits agree with a rotation of $\overline{0022}$. Its tail is $t/10$ for $t\in\{1,3,9,7\}$, so $|\varphi-(10P+t)/(10Q)|<1/(Q3^{L+1})$. Evaluating $X^2-X-1$ at that rational gives absolute value at least $1/(100Q^2)$. Factoring at $\varphi$ gives $3^{L+1}<100(\sqrt5+1)Q$. The fixed root cannot stay forever on this cycle.

**External input.** Restricted-denominator approximation gives $|3^n\alpha-p|>3^{-\epsilon n}$ for every algebraic irrational $\alpha$, every $\epsilon>0$, all sufficiently large $n$ and integers $p$. The primitive form at denominator $3^m$ gives this after cancelling powers of three, with bounded reduced denominators handled separately. Applying it to $10\varphi$ yields $L=o(n)$. Applying it to $\sqrt5$ at a nonzero cut $m$ with next nonzero trit $j$ places away gives $3^{-\epsilon m}<\{3^m\sqrt5\}<3^{1-j}$. Hence $j=o(m)$ and the following gap $\ell=o(m+j)=o(m)$. The backward trigger $j+\ell\ge m+3$ can occur only finitely often. This retires it as a recurrence resource without specifying an effective last cut. [Evertse, prime-power denominator example, pp. 2–3](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf#page=2) · [Phase 59 return analysis](../phase59/w2-ex-ternary-a1c2-astra.md)

### Cofinality and length of the combined targets

**Conditional (using the Evertse restricted-denominator External input above).** If for some fixed $\delta>0$ there are consecutive runs of wide hits of length at least $\delta n$ starting at unbounded $n$, then even-remainder wide hits occur cofinally. Otherwise all sufficiently late runs would consist of odd hits and have length $o(n)$. The parity test and the companion count below therefore give full ternary recurrence of $\varphi$ under this run hypothesis.

**Paper proof.** The Phase 56 theorem **ternary_min_outer_count** holds for every real $x$ and every prefix length. The integer quotient $\lfloor C_1(2x)/2\rfloor$ bounds both $C_0(x)$ and $C_2(x)$ from below in that prefix. The companion has exactly the fractional trits of $\sqrt5$ at $x=\varphi$ because $2\varphi=1+\sqrt5$. A cofinal union of $A$ and $W$ has a cofinal member. In the $A$ case the bounded windows already give both outer trits. In the $W$ case the two-place windows give unbounded companion-one counts, hence both outer counts diverge. The same reasoning admits $N$. For full recurrence it suffices that $A\cup N\cup W_{\rm even}$ is cofinal. Given outer recurrence, the remaining necessary and sufficient condition is recurrence of the middle trit in $\varphi$, by **ternary_full_alphabet_goldenRatio_iff**, the integer-translate instance of **ternary_full_alphabet_iff**. The residue parity test supplies one local way to establish that condition. [Phase 56 counting and recurrence theorems](../../NormalityChecker/Phase56ClassicalRecurrence.lean)

**Finite certificate with uniform scope.** For each $n\ge12$ consider the continuum target in $u$ given by the branch formulas at the actual $Q$. For a horizon $k$ take the union of the pullbacks for offsets $i=0,\ldots,k-1$ at their respective denominators $3^iQ$. The bounds above apply uniformly to each term with $Q_0=3^{12}$. The inverse image under multiplication modulo one by $b$ consists of $(a+J)/b$, $0\le a<b$. Use $b=2$ to lift a companion interval and $b=3^i$ to return it to the common start. Merge rational overlaps before summing lengths. Lower and upper bounds in millionths of phase length, in order for one, two and three cuts, are

- $A$ alone gives $[137736,137747]$, $[260855,260874]$, $[361437,361459]$.
- $A\cup W$ gives $[480547,480556]$, $[667816,667827]$, $[774771,774783]$.
- $A\cup W\cup N$ gives $[480585,480597]$, $[667870,667885]$, $[774836,774853]$.
- $A\cup W_{\rm even}\cup N$ gives $[303520,303532]$, $[461246,461265]$, $[579024,579046]$. The continuum version of the even-remainder event uses its branch condition $c\equiv j\bmod2$.

Both additions, including the narrow band after the wide one, strictly enlarge the one-cut union. The raw length $77/500$ and these phase lengths refer to different coordinates. Orbit frequencies still require information on the actual orbit. In the symbolic relaxation, $\varphi$ phases cycling through $1/13,3/13,9/13$ omit $1$ perpetually and have wide visits at offsets $0,2$ in every period.

## 2. One signed numerator for both floors

**Paper proof.** Let $B=F_k$, $A_k=F_{k+1}$ with $F_0=0,F_1=1$, and put $H=2A_k-B=L_k$ (Lucas number). The companion rational is $H/B$. The Fibonacci recurrence gives $\gcd(A_k,B)=1$, hence $\gcd(H,B)=\gcd(2,B)$. The Fibonacci residues modulo two have period three and modulo three repeat $0,1,1,2,0,2,2,1$. Thus $B$ is even exactly at $3\mid k$, and $3\mid B$ exactly at $4\mid k$. The identity $H+B\sqrt5=2\varphi^k$ and its conjugate give $H^2-5B^2=4(-1)^k$.

At cut $n$, put $z=\{QA_k/B\}$, $v_0=\{QH/B\}$ and let $e=Q(\varphi-A_k/B)$. Then

$$
e=\frac{2(-1)^{k+1}Q}{B(H+B\sqrt5)},\qquad
|e|<E=\frac{2Q}{B(H+2B)} .
$$

For $e<0$ put $(E_-,E_+)=(E,0)$ and for $e>0$ put $(E_-,E_+)=(0,E)$. A sufficient signed margin for both rational floors to agree with the true floors is

$$
\gamma=\min(z-E_-,\,1-z-E_+,\,v_0-2E_-,\,1-v_0-2E_+)>0 .
$$

The companion error is exactly $2e$. The two rational floors then give the exact raw remainders and the actual carry. A second margin is the minimum of the distances of the selected raw residue to the two endpoints of its target component. Positivity of both margins certifies a visit before floor agreement expires. Agreement at $n$ also certifies every earlier floor by integer division. At the moving Fibonacci cut $m=\lfloor\log_3 B\rfloor$, set $T_0=B-3^m$. The rational seeds there are $[-T_0 A_k]_B,[-T_0 H]_B$, with $[\,]_B$ denoting least residues. Advance these same seeds by powers of three.

For the moving Pell cut write $(2+\sqrt5)^s=U+V\sqrt5$, $\sigma=(-1)^s$, and $(2+\sqrt5)^{2s}=p+q\sqrt5$. Here $p=2U^2-\sigma=10V^2+\sigma$, $q=2UV$, $p^2-5q^2=1$. Since $2+\sqrt5=\varphi^3$, at Fibonacci index $k=6s$ we have $F_{6s}=2q$, $L_{6s}=2p$, $F_{6s+1}=p+q$. The reduced companion and the unreduced half-sum use the identical Pell numerator. The companion signed budget becomes $2E=Q/[q(p+2q)]$, the Phase 59 downward budget. The opposite CRT signs $p\equiv-\sigma\bmod 2U$, $p\equiv\sigma\bmod 2V$ specify the lift modulo $q$.

Set $m=\lfloor\log_3(2U)\rfloor$, $T_1=2U-3^m$. At offset $i$, the two rational phases are exactly

$$
\left\{3^i\left(-T_1\frac{p+q}{2q}+\frac{\sigma}{2V}\right)\right\},
\qquad
\left\{3^i\left(-T_1\frac{p}{q}+\frac{\sigma}{V}\right)\right\}.
$$

Indeed $2Up/q=10V+\sigma/V$, and halving the sum contributes the integer $U+5V$ before multiplication by $3^i$. For $a=v_3(q)$ and $m+i\ge a$, the genuine rational numerator after reduction is $[3^{m+i-a}p]_{q/3^a}$. On the Phase 59 selected indices $sT_1\le3U,\ 20T_1\le V$ these formulas use the moving-cut grid $3^i\le q/3^a$. They require no choice of a replacement numerator. [Phase 59 moving-cut proof](../phase59/w2-ex-ternary-a1a2-sol.md)

**Finite certificate.** For Fibonacci indices $1\le k\le240$ and offsets $0,\ldots,4$ from their moving cut, 188 index-cut pairs certify $A$, 498 certify $W$, and none certify $N$. Repeated observations of one cut count separately here. At $n=18$ the consecutive indices $34,35$ certify the same $A$ hit from opposite sides, both with $\gamma>1/100$ and raw margin $>1/100$.

- Moving Pell index $s=363$ gives $m=477$ and an $A$ hit at **486**, with seven $\varphi$ trits $2011220$. Index $6155$ gives simultaneous $A,W$ at **8091** with words $2010120,1021011$. Index $14281$ gives simultaneous $A,W$ at **18774** with words $0211212,1200201$. In each example the signed floor and claimed raw margins exceed $1/1000$. All offsets $0,\ldots,11$ were tested at these three anchors.
- The adverse $2889/1292$ is $s=3$, corresponding to $4181/2584$ for $\varphi$. It misses the Phase 59 rational core $[1/8,1/6]$ throughout cuts $0,\ldots,13$, and fails the selected-index condition. The exact wider test gives $W$ at $4,5,8,10,12,13$, and $A$ as well at $10,13$. At cut 10, $\gamma=3161/10946$ and the $A$ margin is $103619/11809800$. Its odd companion remainder gives the $\varphi$ prefix $02$. At 13 the even remainder gives $21$. These six wide hits all lie within the old accuracy range $3^n\le1292^2$.
- The known narrow cut **32415** also passes this joint margin at $k=60000=6\cdot10000$. Here $\gamma>276397/10^6$ and the narrow residue margin is $>14782/10^9$. This witness uses the general signed criterion, with no selected-anchor hypothesis.

**Open.** No positive lower bound for both margins has been established along an unbounded sequence of actual numerator visits, even allowing the bounds to decay with the cut.

## 3. Omission, polynomial gcds and surviving paths

**Paper proof.** For the carry-one branch take the two fixed polynomials in the genuine floor and scale

$$
F(P,Q)=Q^2+PQ-P^2,\qquad M(P,Q)=4P-2Q+1 .
$$

Put $g_n=\gcd(F,M)$. The identity $16F+(M-1)^2=20Q^2$ and oddness of $M$ give

$$
g_n=\gcd(M,20Q^2-1).
$$

When $c=1$, $D=4F-M$, so $g_n=\gcd(F,D)$. When $c=0$, $D=4F$ identically and the common factor comes from polynomial dependence. The carry-one pair is coprime in $\mathbb Q[P,Q]$, since substitution of $M=0$ leaves $(20Q^2-1)/16$.

At two cuts separated by a word $a$ of length $h$, $M'=BM+4a+1-B$, $B=3^h$. Subtracting the two evaluations of $20Q^2-1$ after multiplication by $B^2$ gives

$$
\gcd(g_n,g_{n+h})\mid\gcd(4a+1-B,B^2-1).
$$

**Fixed avoidance implication (Paper proof; Finite certificate for the bounded count).** Under eventual omission of $1$, $c_n=1$ exactly when the next trit is $2$. At successive such cuts the intervening word is $2$ followed by $h-1$ zeros. Write $b=3^{h-1}$, so $B=3b,\ a=2b$. Any common divisor divides $5b+1$ and $9b^2-1$. Reducing $25(9b^2-1)$ modulo that divisor gives $9-25=-16$. Both $g$'s are odd. Consequently **the two adjacent paired-norm gcds are coprime**, at every return length. The same conclusion holds for any individual return of this form ending just before another $2$. (*Finite certificate:* the verifier found 35 such links among cuts $0,\ldots,256$.)

**Paper proof and finite certificate.** To retain a prime-divisibility test in a finite graph, mark the prime 11. Since $3$ has order five modulo 11, $11\mid g_n$ exactly when $n\equiv4\bmod5$ and $P\equiv10\bmod11$. Track $(n\bmod5,P\bmod22,c)$. For omission of $d$, use an edge labelled by $a\ne d$ from $(t,p,c)$ to $(t+1,3p+a,c')$, reducing the first two coordinates in their respective moduli. Require $0\le2a+c'-3c\le2$. If $d=0$ the remaining infinite tail of an irrational is strictly above $1/2$ and both carries are one. If $d=2$ it is strictly below $1/2$ and both carries are zero. For $d=1$ use both carries. The floor transport and the carry digit rule prove that **every genuine perpetually avoiding suffix** gives a path in the indicated graph, starting immediately before the suffix.

For omissions $0,1,2$ respectively, the vertex counts are $110,220,110$ and the edge counts are $220,440,220$. The first and last graphs are strongly connected. The middle graph has two closed strongly connected components of 110 vertices, distinguished by prefix parity. All closed paths have an exact description. An allowed cyclic word of length $h$ and value $a$ closes the phase and prefix coordinates iff $5\mid h$ and $a\equiv0\bmod22$, since $3^5\equiv1\bmod22$. For omission of $1$, the next letter determines the carry. For outer omission the carry is fixed. This characterizes all surviving closed walks including repetitions. For omission of $1$ the $02$ and $002$ cycles close after respectively 10 and 15 trits. For omission of $0$, $12,112$ close after 20 and 15. For omission of $2$, $01,001$ close after 20 and 30. The graph admits nonperiodic concatenations. Its fixed-modulus states discard the true magnitude and archimedean bracket of $F$.

**Finite certificate.** Four recalculations use the Phase 59 varying $\sqrt5$-quadratics with $q_0=3^{18}$, radicand $Z=s^2+d$, root $\beta=\sqrt Z/q_0$ and paired root $(1+\beta)/2$. The period-two inputs $(s,d)$ are $(866515340,432633965),(866562347,430228076)$, and the period-three inputs are $(867032840,133812365),(866488925,135313700)$. In each case $Z\ne5q_0^2$ while $Z\equiv5q_0^2\bmod 280q_0$. At every cut through two periods, including the terminal cut, integer square roots give the prescribed window in $\beta$, exact paired floors and carries, and zero hits in **all three** raw tests $A,W,N$. These floors pass the modular gcd mark, fail the fixed $\varphi$ bracket at every tested cut, and disagree with the jointly signed genuine Fibonacci/Pell floor at index $6n$. In the separate symbolic test where $\varphi$ itself reads $02$ or $002$, both cycles avoid $A,N$ and the latter meets $W$ twice per period. [Phase 59 construction and inputs](../phase59/w2-ex-ternary-a1c2-astra.md)

### Wave II handoff for Track D

**Paper proof.** On the zero-carry branch a gcd estimate for $(F,D)$ must account for $D=4F$. On the one-carry branch Track D can use $(F,M)$ or equivalently $(M,20Q^2-1)$. Under eventual omission of $1$ these are the actual paired-norm gcds at every successive $2$, with the coprimality law above. In particular the same prime cannot divide the paired-norm gcd at two successive returns. At a general separation $h$ its reuse is restricted by both $4a+1-3^h$ and $3^{2h}-1$. The mark at 11 supplies a small exact test case.

**Open.** No argument forces $g_n\ge Q^\epsilon$ along any cofinal subsequence for a fixed $\epsilon>0$ under avoidance. To turn an upper gcd bound into a contradiction one still needs that lower bound or a different fixed polynomial relation. For the odd-wide subgraph an infinite single run is excluded by the fixed root, but paths may leave $W$ between runs. The full omission graphs retain the cycles and concatenations described above.

## 4. Base-four bands

**Paper proof with finite certificate.** For $n\ge8$ one can enlarge all four of the Phase 59 five-digit bands. For $\sqrt2$, $(646447,701902)/10^6$ forces $\{1,3\}$ and $(469671,525126)/10^6$ forces $\{0,2\}$. For $\varphi$, $(43453,183194)/10^6$ forces $1$ and $(580738,720491)/10^6$ forces $2$. All four intervals are open.

For each required digit set enumerate the depth-five base-four cells $[a,b]$ whose word misses a required digit. With $\lambda=\sqrt8$ for $\sqrt2$ and $\sqrt5$ for $\varphi$, the possible raw residues on the cell lie in the union, over integer wraps $j$, of

$$
\left[j-\lambda_+ b,\ j-\lambda_-a+a^2/4^8\right]\cap[0,1].
$$

This follows from monotonicity of $\lambda_-t-t^2/4^8$ on the unit interval. Merge all forbidden intervals, take the complement component containing the original band, and round its endpoints inward to millionths.

Requiring opposite bands at $n,n+1$ in either order forces all four $\sqrt2$ digits in six places, or both inner $\varphi$ digits in six places. In the common starting phase the old two-cut sets have upper lengths $9638/10^6$ and $31085/10^6$, respectively. The enlarged tests have lower lengths $9800/10^6$ and $31244/10^6$. Direct floors give 11 and 10 genuine two-cut hits respectively on $8\le n\le512$, the first at 142 for $\sqrt2$ and 14 for $\varphi$. **Open.** Cofinal occurrence of the enlarged targets is unproved.

## Verification receipt

**Finite certificate.** The [standalone Python verifier](../../scripts/phase60_w1_c_phi_astra.py) uses integer square roots and rational interval arithmetic. Its AST audit rejects floating-point and complex constructors and literals, true division including augmented division, and assertions. Ten negative fixtures exercise these checks. Inputs are embedded and the computation is deterministic. Through cut 256 there were 34 direct $\varphi$-band hits, 89 wide hits (49 even, 40 odd), no narrow hits and a maximum odd-wide run of four. Offsets $1,2,3,7$ independently exercised both raw-square transports and the norm update. These bounded observations do not supply a limiting frequency.

The starting receipt was `28da3c13618aadf70d8c002d9a2c02e8aaaef29e`, with Phase 59 verified mathematics at `3d2f23779f8f7aca95a7f16a57007949ee0d33fb`. The local arithmetic-engine catalogue reported no configured databases; the certificate uses the named project sources and its own arithmetic. Both commands below ran on Windows x86-64 CPython 3.13.13 and Hail Linux x86-64 CPython 3.14.4. On Hail the same script bytes were passed to a memory-backed file descriptor. All four executions exited zero with empty stderr and byte-identical LF stdout. The script bytes matched before and after replay.

```sh
python -I -B scripts/phase60_w1_c_phi_astra.py
python -I -B -O scripts/phase60_w1_c_phi_astra.py
```

- Script SHA-256, 22,914 bytes (after R1 Minor 1 `WIDE_outer` check repair) — `620b603216dec743c3fe757f9439019cf9415b1a7f7a45a469183e3eda26e585`.
- Raw stdout SHA-256, 3,006 bytes — `784086dc63a68886a9be82befc0f196c3672d55097afa696d0c9ea219eb38f6b`.

The new deductions have paper-proof or finite-certificate status. The Phase 56 companion theorems are kernel-verified in the linked file. Cross-provider review is not independent human peer review.
