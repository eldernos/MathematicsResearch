# Binary Champernowne optimizer rigidity

**Paper proof with finite certificate.** At any minimizing cut, rationality of the cut is equivalent to rationality of **any one** active endpoint, and would imply rationality of **all** of them. In that case there are finitely many active endpoints, at least two, with opposite nonzero sweep drifts. Between any two of them lies a doubling iterate of the cut. Both reduced denominators, if rational, satisfy

~~~math
q_t,\ q_z > 2^{66\,068\,480}.
~~~

A singleton active set therefore forces both coordinates irrational. The converse, uniqueness of the cut, existence of an irrational minimizing cut and irrationality of the minimum remain **Open**. These conclusions concern the binary series below. Cross-model review is not independent human peer review.

The nearest prior results are [Phase 90 Profile, GF-645](../../phase90/Profile/README.md) (fixed-endpoint drift, a conditional unique-peak test, twins and the candidate cascade) and [Phase 90 Extremizers, GF-646](../../phase90/Extremizers/README.md) (one-sided cost slopes, localization, uniform descent at a specific cut and denominator bounds $10^8,10^{10}$). We use their minimax enclosure and localization as inputs, and the former's upper proof for the twin control. [Phase 89](../../phase89/Persistence/Profile.md) and the [sign correction](../../../reviews/phase89/Sharp.md) give the discrepancy context. No Lean claim is made for the new results.

## Definitions and input

Write $Sx=\{2x\}$, $h=1+t$ and use $0\le t,z\le1$. Define

~~~math
c_t(y)=\min(y,1-y)-\min(t,(2y-1)_+)+ty,\qquad K(u,z)=\min(u,z)-uz,
~~~
~~~math
C(t,z)=\sum_{i\ge0}2^{-i}c_t(S^iz),\qquad
W(t,z)=\sum_{i\ge0}2^{-i}K(S^it,z),\qquad H(t,z)=\frac{A(t,z)}{1+t},\quad A=C-W.
~~~

The sign is $A=-F$ in GF-639. We use $W$ for the sweep, reserving $P$ for a period. Both summands vanish at their wrap edges. Their unweighted ranges lie in $[0,1]$ and $[0,1/4]$, so the series are continuous by uniform convergence, also with the unwrapped value at 1. Write $\Psi(t)=\max_z H(t,z)$, $Z(t)=\{z:H(t,z)=\Psi(t)\}$ and $M=\min_t\Psi(t)$. Compactness gives all extrema. We use

~~~math
0.3314557452181704<M<0.33145574521817042=U<1/3.
~~~

At $t=0,1$ the normalized series is the Takagi sum $\sum_i2^{-i}\min(S^iz,1-S^iz)$, worth $2/3$ at $1/3$. Thus minimizing cuts are interior. All active endpoints are interior since both edges have value zero.

Put $D=2^{50}$. The Phase 90 closed hulls $I,J$ are given by

~~~math
363204619577674\le Dt\le363204619577687,\qquad
640229913544984\le Dz\le640229913545000.
~~~

We use $t\in I,\ Z(t)\subset J$ whenever $\Psi(t)\le U$. Indeed the Phase 90 lower discard at target $U$ cannot remove such a cut, and the upper discard on the surviving cells cannot remove an active endpoint since $\Psi\ge M$. This includes $T=167809/520192$ by the prior upper certificate. Neither width alone implies uniqueness.

## A1. Two independent drift tests

### Vary the endpoint first

Fix an interior cut, without assuming minimality. The slopes of $c_t$ between $0,1/2,h/2,1$ are $h,h-4,h-2$. The sweep is 2-Lipschitz in $z$. For an interior rational $z$, let $p,s$ be its binary preperiod and period. Choose $\eta>0$ smaller than the distance from every cyclic residue to every **distinct** break or wrap. For a sufficiently small signed increment $\delta$, put

~~~math
n=\lfloor\log_2(\eta/|\delta|)\rfloor,\qquad 2^{-n}\le 2|\delta|/\eta .
~~~

For $p\le i<n$, the weighted cost increment is exactly $\delta$ times the slope on the indicated side, using $1^-$ on the left of a zero wrap and $0^+$ on its right. The preperiod costs at most $3p|\delta|$ by periodic Lipschitz continuity, the incomplete cycle costs a bounded multiple of $s|\delta|$, and the tail difference is at most $2^{1-n}$. Hence for the corresponding cyclic mean $m_\pm$,

~~~math
A(t,z+\delta)-A(t,z)=\delta(nm_\pm+O(1)).
~~~

A dyadic endpoint has right mean $h>0$ and cannot maximize. A nondyadic cycle avoids the wraps and $1/2$. If it hits $h/2$ a total of $e$ times, then $m_+-m_-=2e/s$. Local maximality requires $m_-\ge0\ge m_+$, forcing $e=0$ and both means zero. If the three branch counts are $l,m,r$, this gives

~~~math
s(1+t)=4m+2r .
~~~

In particular $st$ is integral. A finite preperiod kink or a sweep corner cannot cancel a nonzero mean. For example at $t=1/3,z=2/3$ the two slope sums are $-4/3,2/3$, with the wrong signs for a maximum. This argument also excludes dyadics for $C(t,z)+Lz$ at every finite tilt $L$, including 0 by the right slope and 1 by the negative left slope $t-1$.

An irrational cut has no rational active endpoint. If $t=a/q$ is reduced, a rational active $z=c/b$ in lowest terms has $q\mid s$ and $s<b$ since its nonzero cyclic residues are distinct multiples of $1/b$. For nondyadic rational $t$ the same counting gives eventual period $P<q$. Every $S^it$ has denominator at most $q$, even before cycling, and every $j/P$ has denominator at most $P$. All are excluded from $Z(t)$.

### Vary the cut with the whole active set present

For an interior nondyadic rational cut let $p$ now denote **its** preperiod. Define

~~~math
a(z)=\#\{p\le i<p+P:S^it<z\},\qquad d(z)=z-a(z)/P .
~~~

The preceding exclusions and compactness give a closed neighborhood $V$ of $Z(t)$ missing the finite orbit, the mesh $j/P$ and the edges. It can be a union of intervals. On $V$, $|d|$ is bounded below by a positive constant. Choose a single $\eta$ smaller than the cyclic distances to $0,1,V$ and use the same $n$ as above. For $p\le i<n$ each weighted negative sweep increment is exactly $\delta(z-{\bf1}_{S^it<z})$. At a sweep kink the slope would jump **up** from $z-1$ to $z$, and at a wrap **down** from $z$ to $z-1$. The chosen clearance avoids both. Each preperiod term costs at most $|\delta|$ including wraps, the incomplete cycle error at most $2P|\delta|$, and the tail at most $2^{-n-1}$. The cost varies by at most $2|\delta|$ since its unweighted cut slopes are $y-1,y$ with an upward jump. The denominator contributes $-\delta H(t,z)$. Thus uniformly on $V$,

~~~math
(1+t+\delta)(H(t+\delta,z)-H(t,z))=\delta(nd(z)+O(1)).
~~~

If the active drifts have one sign, shrink $V$ to preserve it and take the opposite sign of $\delta$. Every point in $V$ then falls uniformly below $\Psi(t)$. On the compact complement of the **interior** of $V$, the strict gap at $t$ persists by uniform continuity. This proves descent even for infinitely many active endpoints. Conversely, opposite signs give a strict local minimum by keeping just one increasing witness on each side. Thus for such cuts opposite signs characterize local minimality.

For an interior dyadic cut take $V$ away from the edges. Beyond the preperiod the right drift is $z-1$ and the left drift is $z$ by the two wrap conventions. Both increments are negative, uniformly on $V$ for small nonzero $\delta$, and the same gap argument applies. Such a cut is a strict local maximum of $\Psi$.

**Joint hull test.** At any rational minimizing cut the closed interval spanned by $Z(t)$ contains either a cyclic residue or some $j/P$, strictly between active endpoints. Otherwise the drift is continuous of constant nonzero sign there. Preperiod residues do not count in this test. In particular the hull contains a rational of denominator at most $q$. Below we exclude small rationals from the entire active hull, including inactive points between peaks.

## A2. An exact branch recursion

The two doublings act separately. Splitting after $n$ terms leaves

~~~math
2^{-n}\big(C(t,S^nz)-W(S^nt,z)\big).
~~~

A diagonal iterate of $A$ would lose the frozen parameters. For fixed $t$, $-W$ is convex in $z$. At an active $z$ choose any supporting slope

~~~math
L=\sum_{i\ge0}2^{-i}\big(S^it-{\bf1}_{S^it>z}\big)
~~~

with the indicator allowed any value in $[0,1]$ at equality. The supporting line is a minorant touching at $z$, so $z$ maximizes $C(t,x)+Lx$ over $x$. Every other maximizer for this tilt is also active, with equality in the support inequality. This retains the full sweep orbit, including preperiod terms.

Let $G(L)=\max_x(C(t,x)+Lx)$, suppressing $t$. Set $X=L+h$. Splitting $x=(b+w)/2$ at its first bit gives

~~~math
2G(L)=\max\{G(X),\ X+G(X-4),\ X-2t+G(X-2)\}.
~~~

Call the actions $0,4,2$ in this order. They emit bits $0,1,1$, respectively, and send $L$ to $X-k$ for action $k$. For bit 1 the cost is the **maximum** of its two affine extensions, so both alternatives range over the entire residual interval. This is an equality including the kink. A length-$n$ path contributes the sum of the displayed immediate rewards with weights $2^{-i-1}$ and leaves $2^{-n}G(L_n)$. Thus even an arbitrary path evaluated with a specified suffix gives a lower bound at its encoded point. Optimal paths give actual maximizers since $|L_n|\le |L|+4n$ makes the remainder vanish. Conversely any maximizing point follows optimal actions by splitting its digits.

### Two exact thresholds throughout I

**Paper proof and finite certificate.** Define

~~~math
\alpha=(3-7t)/5,\qquad \beta=(4108699+83543707t)/28760941 .
~~~

The optimal actions are successively $0,4,2$ as $L$ crosses $\alpha,\beta$, with exactly the adjacent choices tied at each threshold.

Here are the details establishing this rule without assuming a repeating itinerary. The advantage of 4 over 0 in the doubled equation is strictly increasing since the slope of every secant of $G$ lies strictly between 0 and 1 (compare optimizing interior points at both ends). The advantage of 2 over 4 is nondecreasing by convexity of $G$.

First bracket the switches in $[147,150]/1000$ and $[1078,1082]/1000$. At the four boundaries the respective winners $0,4,4,2$ beat each alternative by more than $1/3000$ in the depth-16 recursion at $T$, with terminal value $\max(L,0)$. The missing cost is at most $2^{1-15}$ per doubled score by the geometric bound on the child. For transfer to $I$ put $E=\max_{t\in I}|t-T|$. The first cost on each fixed action has cut slope of magnitude at most 1 before doubling, and the remaining child cost contributes at most 2 after doubling. Thus each doubled score changes by at most $4E$ and the difference by at most $8E$. Even $2/2^{14}+8E<1/3000$. Monotonicity now forces the actions outside these brackets.

At the proposed thresholds compare the following action strings, where powers mean concatenation.

| State | Lower-tilt choice | Higher-tilt choice | Length |
| --- | --- | --- | --- |
| $\alpha$ | 02400 | 40002 | 5 |
| $\beta$ | $(400)^9$ | $2(400)^8 02$ | 27 |

After the first step every intermediate choice is forced by the coarse brackets. Within each row both accumulated rewards and both final states coincide. The verifier checks all inequalities and identities at both ends of $I$ since the paths give affine functions there. The third action loses by the other bracket. Near $\beta$, the child of 2 starts with bit 1 and that of 4 with bit 0 by the coarse tests, so their $G$ secants are respectively above and below $1/2$. The advantage is strictly increasing there, hence this tie too is isolated. In particular a first difference at $\beta$ distinguishes the **next** bit. The identical residual state in each row accounts for the entire unknown tail.

### An invariant interval, synchronization and its limit

The interval $[\alpha+h-4,\alpha+h]$ is invariant under all optimal actions. On the three branches the images are bounded respectively by the endpoint images under translation by $h,h-4,h-2$ (on the last branch $\beta+h-2>\alpha+h-4$ and $h<2$). Outside the interval the successive translations point inward and cannot skip it. All the starting tilts in the localized calculation below are inside.

Modulo 2 the state simply rotates by $h$. In any 40 consecutive steps this rotation visits the open arc represented by $(-0.90,-0.55)$. The verifier bounds the largest circular gap of the first 40 multiples at $T$, adding $80E$ for perturbation, strictly below the arc length. The only lifts inside the invariant interval then are $x$ in that arc and $x+2$. Their actions 0 and 2 send them to the same state. Thus equal phases inside the invariant interval synchronize within 40 steps under a common deterministic tie rule. In particular for rational $t$ and an initial state in this interval the deterministic state sequence repeats after at most 40 steps with period dividing the additive order of $h$ modulo 2, by comparison with its translate by that order. There is no strict contraction of the state on a nondegenerate interval for any fixed positive number of steps, since each finite iterate is a translation on every continuity piece away from the finitely many branch boundaries. The value recursion contracts bounded errors by $1/2$ per step. Neither fact supplies a unique minimizing cut.

### A periodic reference and a uniform common prefix

For $T$ the sweep residues have preperiod 12 and period 7. All 19 are more than $1/100$ from $0,1,J$. Exactly four cyclic residues are below $J$, so $d(z)=z-4/7<0$ there. A1 excludes $T$. Summing its supporting slope over the preperiod and the geometric cycle gives

~~~math
L_0=1496319/8258048.
~~~

At this fixed cut and tilt, iterate the exact threshold rule. The following finite certificate uses integers in units of $1/66064384$.

* The state returns exactly to $L_0$ after $R=1\,040\,384$ steps.
* At all steps before return the distances to **both** thresholds are at least $\rho=36/66064384$.

Consequently the emitted infinite word is periodic from the start and codes the unique active endpoint $w$ at $T$. In particular its denominator is at most $2^R-1$. No conclusion about any other infinite word follows from this finite loop alone.

For $t\in I$ and an active $z\in J$, the first 40 sweep summands defining its supporting slope $L$ use identical indicators and wrap indices to the reference because $2^{39}E<1/100$. Thus

~~~math
|L-L_0|\le40E+2^{-38}<2^{-36}.
~~~

For a common path through $i$ actions the state difference is exactly $L-L_0+i(t-T)$. Both threshold slopes have magnitude below 3. The certificate checks

~~~math
2^{-36}+(N+3)E<\rho,\qquad N=2^{26}=67\,108\,864 .
~~~

Induction therefore forces the first $N$ actions of every such optimizer. In particular all share the first $N$ bits of $w$. This is a uniform first-difference comparison with the full residual included by the two merges.

**Which side of the reference?** To exclude $w$ itself from the hull for $t\ne T$, put $\delta=t-T$ and $n=\lfloor\log_2(1/(100|\delta|))\rfloor$. The same comparison up to $n$ gives

~~~math
L-L_0=n\delta+e,\qquad |e|\le 2^{2-n}\le800|\delta|.
~~~

At every still common state $i\ge N$, its displacement relative to either moving threshold has the strict sign of $\delta$, since $n+i-800-3>0$. There must eventually be a different action, since the displacement grows unboundedly along an identical path while states are trapped. At the first difference a higher action in the ordering $0,4,2$ gives a larger binary point. For the pair $4,2$ this follows at the next bit because after 4 the child is below $\alpha$ and after 2 it is above $\alpha$ (use $L\le\beta$ and $L\ge\beta$ respectively). Dyadic ambiguity is excluded. Thus **all** these active endpoints lie strictly above $w$ for $t>T$, strictly below for $t<T$. Compactness keeps the full hull on that side.

Every minimizing cut differs from $T$. A reduced rational $c/b$ anywhere in its active hull therefore satisfies

~~~math
1/(b(2^R-1))\le |c/b-w|\le 2^{-N},\qquad b>2^{N-R}.
~~~

This proves the endpoint bound. For a rational minimizing cut with $q=2^p d$ and $d$ odd, a cyclic residue has denominator $d$ and $P<d$. A1's joint test therefore gives the stronger **odd part** bound $d>2^{66\,068\,480}$. The proof uses both Phase 90 hulls. Simply excluding $1019/1792$ from the active set would not exclude that rational from its convex hull.

### A local no-tie theorem and the remaining obstruction

We now prove that at a **rational minimizing cut** no two active endpoints can share a sweep piece. The very large odd part bound above is used only through $d>2^{40}$.

Suppose $t=a/q$ is such a cut in lowest terms. Write $q=2^p d$ and $B=2^P-1$. Then $d\mid B$ and $P$ is the order of 2 modulo $d$. For an active supporting slope $L$ the indicator is unambiguous by A1. We have

~~~math
BqL\in\mathbb Z,\qquad BqL\equiv 2^P P a\pmod d .
~~~

Indeed put $r_i=2^ia\bmod q$ and write the term of $qL$ as $(r_i-q{\bf1}_{S^it>z})/2^i$. Before $p$ it is integral and multiplication by $B$ kills it modulo $d$. Thereafter sum one cycle with multiplier $2^P/B$. Each numerator in the cycle is divisible by $2^p$, giving integrality after multiplication by $B$. Modulo $d$, division by powers of two is valid and each term before the multiplier is congruent to $a$.

A threshold at step $i$ would give $L=\theta-ih+2j$ for an integer $j$ with $\theta=(u+vt)/m$ equal to one of the two thresholds. Multiplication by $m$ in the congruence gives $d\mid mP$. Cancellation of primes common to $d$ and $m$ needs separate treatment.

**Reduction to two small primes.** Write $r$ for the largest prime factor of $d$, with exponent $e$. The order $P$ divides the least common multiple of $\ell^{f-1}(\ell-1)$ over prime powers $\ell^f$ exactly dividing $d$ by Euler's theorem. Hence the exponent of $r$ in $P$ is at most $e-1$. Since $m$ is either 5 or $28760941=11\cdot2614631$, squarefree, we have $r\mid m$ and this exponent equals $e-1$.

To exclude $r=2614631$, multiply the congruence by $m$ and work modulo $r^{e+1}$. On substituting the expression for $L$, the terms containing $Bq$ or $Bm$ vanish, leaving $Bva\equiv mPa$ since $2^P=1+B$. Cancel $a$. Expanding $2^{P(r-1)}$ first as $(1+B)^{r-1}$ and then as $(1+rQ)^P$, $Q=(2^{r-1}-1)/r$, gives

~~~math
(r-1)B\equiv PrQ\pmod {r^{e+1}} .
~~~

Indeed for $j\ge2$ the $j$th binomial term in the latter expansion contains at least $e-1+j-\nu_r(j)\ge e+1$ factors of $r$, by $j\binom Pj=P\binom{P-1}{j-1}$. We would need $vQ-(r-1)m/r\equiv0\bmod r$. The verifier checks primality by trial division and obtains residue **1309391** using $2^{r-1}$ modulo $r^2$.

Thus $r=5$ for the first threshold or $r=11$ for the second. The same least-common-multiple bound and $d\mid mP$ give only

~~~math
d=5^e,\quad 11^e,\quad 5\cdot11^e .
~~~

Indeed any next smaller prime must divide a larger prime minus one or $m$, allowing only 5 below 11, with exponent at most one since its own contribution to the order loses one factor and 10 supplies just one. No odd prime divides 4. For $r=5,11$ the order modulo $r$ is $r-1$ and $2^{r-1}\not\equiv1\bmod r^2$ by direct check. Raising $1+c r^j$ with $r\nmid c,\ j\ge1$ to the $r$th power increases the valuation of its difference from 1 by exactly one by binomial expansion. Thus the order modulo $r^e$ is $(r-1)r^{e-1}$, giving $P=4\cdot5^{e-1},10\cdot11^{e-1},20\cdot11^{e-1}$ respectively.

**A short binary period would be forced.** Let $x_i=S^it$, $y_i=x_i-{\bf1}_{x_i>z}\in(z-1,z)$ and $L_i=\sum_{k\ge0}2^{-k}y_{i+k}$. Here $L_i$ is a shifted sweep slope, distinct from the branch state. From $L_{i+1}=2L_i-2y_i$ and the proposed threshold equation, some integer $b$ satisfies

~~~math
mL_i\equiv (b-2mi)x_i\pmod1
~~~

for every $i$ (start with $b=v-mi_0$ for threshold index $i_0$). Take $j=P/2$ for a pure prime power and $j=P/4$ for the mixed case. Then $2^j\equiv-1\bmod r^e$ by the order and the unique element of order two modulo an odd prime power. Also $d\mid mj$. Thus for $i\ge p$ the fractional part $c_i$ of $x_i+x_{i+j}$ is a multiple of $1/5$, zero in the pure cases. The congruence gives $5m(L_i+L_{i+j})\in\mathbb Z$.

The sum $y_i+y_{i+j}$ lies in $(2z-2,2z)$ and is congruent to $c_i$ modulo 1. It has exactly two possible consecutive values there since $2J$ misses the fifths. Subtract the lower value to obtain a bit $\epsilon_i$. The lower values have denominators dividing 5 and period dividing four since $c_{i+1}=\{2c_i\}$. Their weighted sum starting at $p$ has denominator dividing 75. Hence $\sum_{k\ge0}2^{-k}\epsilon_{p+k}$ has denominator dividing $75m$. The bits repeat with period $P$, so their least period divides $P$ and is at most $75m$ (divide the sum by 2 and count doubling residues, treating constant words separately). Since $r^{e-1}\ge d/55>75m$, this least period divides $P/r$.

**Contradiction by lifting residues.** Moving by $P/r$ multiplies a cyclic residue by an element of order $r$ congruent to 1 modulo $d/r$ by the order formulas. Its $r$ successive powers therefore visit all $r$ lifts spaced $1/r$ apart on the circle, since the numerator is a unit and $r^2\mid d$. The value $c_i$ stays fixed (it vanishes identically in the pure prime-power cases, while in the mixed case $d=5\cdot11^e$ we have $P/r=20\cdot11^{e-2}$, so $4\mid P/r$). As $x_i$ varies over these lifts, $y_i$ ranges over the translated grid in $(z-1,z)$, while $y_{i+j}$ is the representative of $c_i-y_i$ in that same interval. The two sum values occupy consecutive subintervals of lengths $\{2z-c_i\}$ and $1-\{2z-c_i\}$, from splitting where $c_i-y_i\equiv z\bmod1$. No sample hits a boundary by A1.

For $r=11$ choose $i$ with $c_i=0$ or $2/5$, possible since doubling permutes the four nonzero fifths transitively. Both lengths exceed $1/11$ throughout $J$, so both bits occur. For $r=5$ the orbit runs through all units modulo $d$. Take $x_i=(d-1)/(2d)$ and the lift $x_i+1/5$. In the first pair both $x_i,1-x_i$ are below $z$, giving sum 1. In the second exactly one exceeds $z$, giving sum 0. This contradicts constancy on the lifts in every case.

Thus an active tilt never hits a threshold at a rational minimizing cut. Its entire optimal path is unique. Two active endpoints in the same open sweep piece would have the same tilt, impossible. The finite orbit misses all active endpoints, so $Z(t)$ is finite and any two of its members enclose an orbit point, possibly preperiodic. The rotation and synchronization argument makes every active word eventually periodic. In fact its least eventual period is the additive order of $h$ modulo 2. It divides that order by synchronization, and the reverse divisibility follows from the even slope sum in A1. This proves the rationality equivalence at the start.

## Failure controls and what is still missing

**Twin peaks.** At $t=1/3$ the six-term period sum divided by $1-2^{-6}$ gives $H=1/3$ at both $2/7,4/7$. The [15-line upper certificate in Phase 90, §5.1](../../phase90/Profile/README.md) establishes global maximality. Their drifts are respectively $2/7$ and $4/7-1/2=1/14$, both positive. They fail the necessary opposite-sign test. They are on different sweep pieces with supporting slopes $-10/9,2/9$, separated by the orbit point $1/3$. The common-tilt argument cannot compare them. The exact sublevel condition $\Psi\le U<1/3$ puts the minimum in $I\times J$ with $t<1/3$ and $9/16<z<4/7$, excluding both twin coordinates and supporting the threshold brackets. This localization by itself does **not** exclude a much later orbit breakpoint inside $J$.

**Level 4 and a shorter explicit refutation.** Put $b_j=(01)^{(j-1)/2}0$, $B=b_9 b_7^6$, and use a bar for infinite repetition of a binary word. The Phase 90 candidates are

~~~math
t_4=0.b_5^2\overline B,\qquad z_4=0.\overline{(100)^2\,01\,(100)^{18}},\qquad
t_5=0.b_5^2 B^{13}\overline{b_9 b_7^7}.
~~~

The verifier reconstructs $t_4=23245095652971679/72057594037927904$ and $z_4=2622381725880305956/4611686018427387903$. The 62 endpoint steps have branch counts $41,20,1$ and sum $62t_4-20>0$. More explicitly, the first 3230 actions agree with the certified path. At zero-based index 3230 the candidate takes 02400, whereas the better path takes 40002. Replace just those five digits ($01100$ by $10001$) keeping the suffix. Compute the tilt from the full orbit of $t_4$ supporting at $z_4$ and add the first 3230 slope increments. At this state the second block has the identical terminal tilt and immediate discounted reward greater by more than $1/50000$. The original block and prefix realize their actual cost branches. For the replacement each chosen extension is a lower bound for the actual cost and the supporting line is a lower bound for the negative sweep. The gain in $A$ is therefore **greater than $2^{-3230}/50000$**.

For clarity, localization of the active sets at the two candidate cuts can be checked without presupposing the Level-5 gain. Write $H_n$ for the first $n$ terms. Its error is at most $2^{1-n}$, and its separate Lipschitz constants in $t,z$ are at most $n+4,3n+2$ by the slopes in A1 and $|H_n|\le2$. At $T$ the common path gives $|w-z_4|\le 2^{-100}$. The verifier checks

~~~math
H_{100}(T,z_4)+304\cdot2^{-100}+74\cdot2^{-68}+4\cdot2^{-70}<U .
~~~

The last two terms cover a move of less than $2^{-68}$ in the cut via $H_{70}$ with both tails. Hence $\Psi(t_4),\Psi(t_5)<U$. At $t_4$ there are 29 of the 51 cyclic residues below $J$, with the others above and $29/51<\min J$. A1 gives strict descent for **all** sufficiently small negative cut increments. At $t_5$ every active endpoint shares at least 800 bits with $z_4$. Direct rational summation gives

~~~math
\Psi(t_5)\le H_{800}(t_5,z_4)+2404\cdot2^{-800}
< H_{800}(t_4,z_4)-2\cdot2^{-800}-2^{-750}
\le H(t_4,z_4)-2^{-750}.
~~~

This is an envelope comparison. The five-bit replacement alone only improves the fixed-cut witness.

**Open.** The exact missing comparison is across **different** supporting slopes. On a sweep piece write $-W=Lz+b$. Its extended line supports globally, and the maximum of the finitely many $G(L)+b$ is $(1+t)\Psi(t)$ for a rational cut. To exclude rational minimizers it suffices to exclude simultaneous attainment of the largest such score by two pieces whose optimizing points have opposite drift at a globally minimizing cut. The breakpoint between them could be preperiodic, in which case a cyclic breakpoint or mesh point is still required somewhere in the full hull. No uniform strict separation of those scores follows from sharing a finite prefix.

Uniqueness of the minimizing cut is a separate question from uniqueness of its active endpoint. At a minimum, either coordinate irrational forces the other irrational, equivalent for each coordinate to its binary expansion **not being eventually periodic** by the geometric series and finite-remainder arguments. The action word emits the endpoint bits and conversely is determined by comparing the binary suffixes with the two cost breaks (take a fixed rule at equality), so eventual periodicity of that word is equivalent to eventual periodicity of the endpoint bits. This does not classify any proposed substitution sequence for the cascade. Rational coordinates would make $M$ rational by geometric summation. Irrational coordinates alone give no proof of irrationality of $M$.

## Replay

[verify.py](verify.py) uses only standard-library integer and rational arithmetic. Run both commands from the repository root and compare stdout byte for byte with [expected.txt](expected.txt).

~~~sh
python -I -B notes/phase91/Binary/verify.py
python -I -B -O notes/phase91/Binary/verify.py
~~~

The four negative controls change a forced continuation, shift a proposed threshold, truncate the return cycle and double the requested prefix length beyond the clearance budget. Each must fail at its specified check. The replay verifies the finite inequalities and word computations. The infinite deductions above are paper proofs.
