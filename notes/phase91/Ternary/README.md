# Where ternary Champernowne separates star and extreme discrepancy

**Paper proof and finite certificate.** Concatenate the ordinary ternary expansions of the positive integers, without leading zeros, after the radix point to form $C_3$. Use the first $N$ shifts $\{3^n C_3\}$ starting at $n=0$. In the width of $k$ digits, let $L=3^{k-1}$ and let $t$ be the number of whole integers already read in that width divided by $L$. Thus the closed limiting domain is $[0,2]$.

The limit sets of $(\log_3 N)D_N^*$ and $(\log_3 N)D_N$ are respectively $[M_*,U_*]$ and $[M_{\rm ext},U_{\rm ext}]$. All bounds below are strict unless an equality is indicated.

| Quantity | Value or bounds | All optimizing cuts |
| --- | --- | --- |
| Star minimum | 0.14510 to 0.14511 | between 0.379 and 0.380 |
| Extreme minimum | 0.17388 to 0.17389 | between 0.1506 and 476/3159 |
| Star maximum | 21/52 exactly | 0 and 2 only |
| Extreme maximum | 0.49028 to 0.49029 | 7/8 only |

Both endpoints of the extreme limit set are strictly larger than the corresponding star endpoints. Yet the leading profiles agree for **every** $0\le t\le476/3159$ and at $2$. They differ strictly on the single open interval $(476/3159,2)$. In particular, every extreme minimizer is in the equality region. Equality here concerns the leading term. The finite discrepancies need not coincide.

[GF-564](../../phase65/w1-x-wildcard-opus.md) gives the all-base profile and the completed-width value. [GF-639](../../phase89/Persistence/Profile.md) proves a global sign in binary. [GF-647](../../phase90/Extremizers/README.md#base-three-changes-sign) gives the ternary half-cut example. We rederive the transfer, then classify the signs and compare the global extrema. The bounds and locations use rational covers detailed [below](#certifying-the-continuum). There is no claim of kernel verification or independent human peer review. The two implementations here are separate checks by the same author.

## From actual digits to a continuous profile

Write $Sx=\{3x\}$, $s_i=\{3^iz\}$, $u_i=\{3^it\}$ (wrap also at index zero), and set

~~~math
\begin{aligned}
K(u,z)&=\min(u,z)-uz, & g(s)&=(3s-1)_+/2-s,\\
B_t(s)&=\min(t,(3s-1)_+)-ts, & h_t(s)&=g(s)+B_t(s),\\
F(t,z)&=\sum_{i\ge0}3^{-i}\big(h_t(s_i)+K(u_i,z)\big).
\end{aligned}
~~~

This is the signed $F_3$ before scaling. At fixed $t$ the successive pieces of $h_t$ on the intervals cut by $1/3,(1+t)/3$ are

~~~math
-(1+t)s,\qquad (7/2-t)s-3/2,\qquad (t-1/2)(1-s).
~~~

They agree at the breaks. Values at both wrap edges are zero, also for $K$ in its first argument. Thus all terms are continuous. The vertex values give $-1\le h_t\le3/16$, and $0\le K\le z(1-z)\le1/4$. Writing $F_k$ for the first $k$ terms gives uniform convergence with

~~~math
-3/(2\cdot3^k)\le F-F_k\le 3/(4\cdot3^k).
\tag{1}
~~~

Let $H_N(z)$ count shifts below $z$ minus $Nz$. For the whole integers of any one width $w$ put $A=3^{w-1}$, and count the starts contributed by $m=A,\ldots,A+T-1$, where $0\le T\le2A$. Set $v=T/A$. At the leading digit the signed count is $A B_v(z)$ within one, by comparing $m$ with $3Az$.

For a position with $1\le d<w$ digits remaining including itself, write $Q=3^d$, $Qz=a+s$, $a=\lfloor Qz\rfloor$ for $z<1$. The shift is $(m\bmod Q+\theta_m)/Q$ with $\theta_m$ the fractional ternary string starting at $m+1$. Residues below $a$ contribute exactly

~~~math
Ta/Q+QK(\{T/Q\},a/Q)
~~~

because $A$ starts a cycle. Replacing $a/Q$ by $z$ in the tent costs at most one. For residue $a$ we also need $\theta_m<s$. Except for the outgoing carry $m=3A-1$, the successor gives $(m+1)/(3A)<\theta_m<(m+2)/(3A)$. Thus comparison with $m<3As$ changes the count in that residue by at most two, including the carry, since $Q\ge3$. Intersecting this initial interval with the residue class gives $A\min(v,(3s-1)_+)/Q$ within one by rounding. Subtract $Tz$ to obtain, with error at most four,

~~~math
(A/Q)B_v(s)+QK(\{T/Q\},z).
~~~

At $z=1$ all centered quantities vanish. For a completed width $B_2=2g$ and every tent vanishes. Extending each nonsweep sum from $d<w$ to infinity costs at most one per width since $|B_v|\le2$. The earlier widths sum with coefficient $\sum_{w<k}2\cdot3^{w-1}=L-1$ in front of the $g$ series. In the current width $A=L$, $v=t$ and putting $i=k-1-d$ gives exactly the sweep in $LF$ since it vanishes for $i\ge k-1$. The first $f<k$ digits of the next integer cost at most $f$ more. Consequently, uniformly in $z$ and the cut,

~~~math
H_N(z)=L F(t,z)+O(k^2),\qquad
N=kL(1+t)-(3L-1)/2+f .
~~~

The length follows by summing the widths or counting one digit per remaining depth. This recovers the leading term independently of the sharper GF-564 error. Tests of the sharper bound are finite cross-checks.

Put $p(t)=\max_z F(t,z)$ and $q(t)=-\min_z F(t,z)$. Both are continuous by uniform continuity, and nonnegative since $F(t,0)=F(t,1)=0$. Star discrepancy uses $\sup|H_N|/N$. Half-open intervals use differences $H_N(v)-H_N(u)$, so extreme discrepancy uses $(\sup H_N-\inf H_N)/N$. Since $\log_3 N=k+O(\log k)$ the scaled quantities differ by $o(1)$ from

~~~math
\Psi_*(t)=\frac{\max(p(t),q(t))}{1+t},\qquad
\Psi_{\rm ext}(t)=\frac{p(t)+q(t)}{1+t}.
~~~

Take $T=\min(\lfloor Lt\rfloor,2L-1)$ and $f=0$ to realize every limiting cut. Conversely compactness supplies a convergent cut subsequence for every subsequential limit. Continuity gives precisely the two interval images.

At $t=z=1/2$ the nonsweep vanishes and the tent is always $1/4$, giving $3/8$. At $t=1/2,z=1/3$ the nonsweep starts with $-1/2$ then vanishes, and the tents sum to $1/4$, giving $-1/4$. An exact half cut is impossible since $L$ is odd. For $T=(L-1)/2$ the literal digit counts give the following signed values divided by $L$.

| Width | Starts | At 1/2 | At 1/3 |
| --- | --- | --- | --- |
| 5 | 484 | 8/27 | −58/243 |
| 8 | 22960 | 268/729 | −1636/6561 |
| 10 | 265716 | 2452/6561 | −4919/19683 |

The checker looks through every run of ones for the repeating threshold and counts zeros for the other. It also checks 840 comparisons with nonzero $f$ using actual three-digit windows across integer boundaries.

## Which cuts separate the profiles?

At $z=3^{-n}$ the nonsweep is $-n(1+t)z$ and the sweep is at most $3z/2$, so $q>0$ throughout (take $n=2$). At $t=2$ one has $h_2=3g$ and zero sweep. For $1/2<t<2$ choose $J$ with $3^{-J}\le(2-t)/3$ and take $z=1-3^{-n}$, $n\ge J$. The terms with $n-i\ge J$ contribute $(t-1/2)3^{-n}$ each before the sweep. The other nonsweep terms together are at least $-3^{-n}\sum_{j=1}^{J-1}3^j$, since the residues vanish from $n$ onwards. The sweep is nonnegative. Thus $p>0$ for those cuts and the half-cut calculation handles $1/2$.

### Check of the small-cut estimate

For $t\le1/2048$ the proposed bound holds. Below $1/3$ use $h_t=-(1+t)s$. From $1/3$ on use $h_t\le-(1/2-t)(1-s)$, which on $[1/3,1/2]$ is at most $-(1/2-t)s$ and on the upper half already uses the nearer edge. Thus $h_t(s)\le-(1/2-2t)\|s\|$ with distance to the nearest integer. Put $\delta=\min(z,1-z)$. The endpoints give zero. For $0<\delta\le1/81$ the first four weighted distances equal $\delta$ each, beating the whole sweep bound $3\delta/2$. Otherwise the first six tents cost at most $6t$ since $u_i\le3^it$. With their tail,

~~~math
6/2048+(3/8)3^{-6}<(1/2-2/2048)/81,
~~~

so even the first cost suffices.

### A single endpoint detects the exact onset

Let $W(u)=\min(u,2-2u)$ and $R(t)=\sum_{i\ge0}3^{-i}W(u_i)$. For $0\le t\le1/2$,

~~~math
3 F(t,2/3)=t-1/2+R(t)=V(t).
~~~

For $t\le1/6$ we prove that $V(t)\le0$ implies $F(t,z)\le0$ everywhere. Write $a=1/2-t\ge1/3$. All nonsweep terms are nonpositive.

* For $0\le z\le1/9$ the first two costs total at least $2z$, beating the sweep except at zero. For $1/9\le z\le1/3$ they total at least $z+(1/3-z)/3$. The sweep is at most $(\min(z,1/6)+z/2)(1-z)$. The difference decreases up to $1/6$ and increases thereafter, with minimum $1/72$.
* For $1/3\le z\le2/3$, $K(u,z)/(1-z)$ is nondecreasing in $z$ and at $2/3$ equals $W(u)$. Thus the sweep is at most $(1-z)R(t)\le a(1-z)$, covered by the first cost.
* For $2/3<z<1$ only $u>2/3$ can give an excess over $(1-z)W(u)$. Each excess is at most $\min(z-2/3,1-z)$, by the two tent pieces. Neither of the first two residues qualifies. The excess sum is at most one sixth of that minimum. The second cost alone covers it since $-h_t(3z-2)/3\ge\min(z-2/3,1-z)/3$. At $1$ the result is immediate.

To resolve the scalar sign without assuming monotonicity, truncate $V$ after six terms. At $j/729$ the truncated value times $1458$ is

~~~math
v_j=2j-729+2\sum_{d=3,9,\ldots,729}\min(j\bmod d,2(d-(j\bmod d))),
~~~

where the sum uses powers of three. Between these vertices the truncation is affine. The omitted part in these units lies in $[0,2]$. Direct integer evaluation gives $\max_{0\le j\le109}v_j=v_{109}=-13$ and $\min_{110\le j\le365}v_j=v_{110}=1$. Hence only $729t=109+x$, $0\le x\le1$, remains. There the full scaled function is $G(x)=-13+14x+2R(x)$.

After three more terms the vertices of $27G(j/27)$ for the truncation are $14j-351$ plus the same doubled residue sum using $3,9,27$. The maximum through $j=22$ is $-13$ at 22, and the minimum from $j=23$ is $1$ at 23. Again the tail is in $[0,2]$. On the remaining cell we therefore have exactly

~~~math
27G((22+x)/27)=G(x).
~~~

The nested cells shrink to $22/26$, where the function vanishes. Every other point exits on its corresponding side with strict sign. This gives the unique zero on $[0,1/2]$ at

~~~math
c=\frac{109+22/26}{729}=\frac{476}{3159}
  =(0.011001\overline{211})_3.
~~~

In particular $c<1/6$. There is no first strict cut. Its infimum is rational with a repeating tail, never a finite ternary cut. The endpoint $2/3$ witnesses positivity immediately to the right all the way through $1/2$.

## The star maximum

For $r=(3s-1)_+$ the difference $h_t(s)-(1+t)g(s)=\min(t,r)-tr/2$ is nonnegative. The three-term sum of $-g$ along the orbit, with weights $1,1/3,1/9$, is linear between successive multiples of $1/27$. Its maximum there is $21/54$, also attained at the period-three point $5/13$. Grouping consecutive triples gives the sharp bound $(21/54)/(1-1/27)=21/52$ for $q(t)/(1+t)$, attained at $0,2$. At an interior cut the comparison is strict whenever some residue exceeds $1/3$. If all residues are at most $1/3$, the endpoint is zero modulo one or $3^{-n}$, giving cost at most $n3^{-n}\le1/3$ for the $-g$ sum. Compactness gives strictness for the maximum at each such cut.

For $t\le1/2$ we have $p(t)\le3/8$. For larger cuts the greatest nonsweep value is $(t-1/2)(2-t)/3\le t/4$ by completing the square. Adding the tent and summing gives $p(t)/(1+t)\le3/8$ always. This proves the star maximum and both its locations.

## Certifying the continuum

[verify.py](verify.py) proves the table bounds by closed ternary cells. [expected.txt](expected.txt) records the finer rational enclosures. For $D=3^k$ let $P_j,Q_j$ be the positive and negative maxima of $F_k(j/D,b/D)$ on the integer endpoint grid $0\le b\le D$. These are exact full-series grid values since both orbits terminate. The evaluator uses units $1/(2D^2)$, with each division by $3^i$ exact because both residue numerators and $D$ are multiples of $3^i$.

**Between endpoint vertices.** On each closed depth-$k$ cell in $z$, wraps and the $1/3$ breaks of the first $k$ terms are confined to boundaries. The remaining slope jumps are downward, of size $3$ at a moving nonsweep break and $3^{-i}$ at a tent peak. Each can occur at most once per term inside the cell. Hence $F_k$ is concave there, with minimum at an end and maximum at most the larger endpoint value plus

~~~math
E_k/D,\qquad E_k=3k/4+3/8 .
~~~

Indeed a downward jump of size $a$ adds at most $a/(4D)$ above the chord, by linear interpolation on its two sides. These bounds include collisions. Wrap values agree whether the limiting representative is zero or one. In $t$ each weighted nonsweep is $3^{-i}$-Lipschitz and each weighted tent is 1-Lipschitz across the full domain by continuity at each wrap. Thus $F_k$ varies by at most $(k+3/2)/(2D)$ from the nearer cut vertex, including when a break intervenes.

**Pruning the endpoint search.** At a depth-$l$ endpoint $F_k-F_l$ consists only of tents and lies between zero and $(3/8)3^{-l}$ for $k\ge l$. If $A,B$ are the $F_k$ values at the ends of this coarser cell, then $F_k$ throughout it lies between

~~~math
\min(A,B)-(15/8)3^{-l}
\qquad\text{and}\qquad
\max(A,B)+(E_l+3/4)3^{-l}
~~~

by (1) applied to the finite remainder. Skip a cell only if neither grid record can improve. The initial probes affect speed alone.

**Cut cells.** For $j\le Dt\le j+1$, let $P_-,P_+$ denote the smaller and larger of $P_j,P_{j+1}$, and similarly for $Q$. With $B=(k+3/2)/2$ the bounds are

~~~math
\begin{aligned}
P_--(B+3/2)/D &\le p(t)\le P_++(B+E_k+3/4)/D,\\
Q_--(B+3/4)/D &\le q(t)\le Q_++(B+3/2)/D .
\end{aligned}
~~~

Clip negative lower bounds to zero and set the positive upper bound to zero on cells wholly before or ending at $c$. Take the sum or maximum as appropriate and divide lower bounds by $1+(j+1)/D$, upper bounds by $1+j/D$. For each target take the corresponding extremum of the cell lows and of the highs. Retain every cell intersecting that value interval for at least one target, then trisect. Inductively the retained union contains every optimizer of all three searches. At depth 16 the minimizing hulls have numerators $[16322608,16322658]$ and $[6485286,6485532]$ over $43046721$, in table order. The extreme maximizing hull is $[37665860,37665895]$ over the same denominator. It lies within $10^{-6}$ of $7/8$. The next section resolves that hull.

**Independent computation.** [cones.py](cones.py) uses a separate three-branch evaluator, Horner accumulation, fixed rational probes and midpoint Lipschitz bounds. It imports no search data or evaluator. In $z$ the first $n$ terms are $(7n/2+3/2)$-Lipschitz, including wraps. On an endpoint interval of width $1/d$ the possible increase of either signed value over its midpoint is at most $(7n+3)/(4d)$. At a fixed cut the second checker subdivides to $d=3^n$ or stops sooner when both upper estimates are already covered. Its records finish as upper bounds, since every discarded interval is covered and the records only increase. Seed rounding cannot invalidate this rule. On a cut interval of width $3^{-n}$ use its midpoint, adding $(2n+9)/(4\cdot3^n)$ per sign for drift and the absolute tail. Fixed probes suffice for all lower bounds. Tests against affine targets always use the adverse denominator.

This separately checks both minimum lower bounds everywhere, both upper bounds at specific cuts, and the extreme upper bound at $7/8$. It proves a value above $0.4902813$ there and excludes all cuts outside the same $10^{-6}$ neighborhood by that threshold. [The transcript](cones_expected.txt) records the cover sizes. The star maximum uses the elementary three-term argument above. Neither calculation estimates an infinite supremum by its samples alone.

## The unique extreme maximizing cut

Write $t_0=7/8$, $z_0=5/8$, $A(t)=p(t)+q(t)$ and $U=A(t_0)/(1+t_0)$. We prove strict loss for $0<|\delta|=|t-t_0|\le10^{-6}$. The computation above gives $U<1/2$. To keep the logic independent of uniqueness, this follows already from the global upper enclosure or the direct midpoint bound at $t_0$.

**Positive endpoint.** At $t_0$ the pair $h_{t_0}(z)+h_{t_0}(Sz)/3$ has maximum $5/32$ at $z_0$. Evaluate at $z_0$ and $(j+x)/3$ for $j=0,1,2$ and $x=0,1/3,z_0,1$. Every other vertex has value at most $1/8$. The sweep pair $K(7/8,z)+K(5/8,z)/3$ peaks at $z_0$ too, by its slopes there. The orbits repeat after two steps. Thus $p(t_0)=45/128$ and every later nonsweep pair is bounded by its value at $z_0$.

For any maximizing positive endpoint $z$ at the nearby cut, necessarily $13/24\le z\le2/3$. Outside, even the first nonsweep pair loses at least $1/32$, and the other pairs cannot improve at $t_0$. The uniform change of $F$ is at most $(8+3/2)10^{-6}+3/3^8$ by (1), less than half that gap. In the indicated interval, the first pair at $t_0$ has slopes $9/4$ on the left of $z_0$ and $-3/4$ on the right. Hence its loss pays for moving the **entire sweep at the new cut** from $z_0$ to $z$. Indeed the first tent has slope $1-t$ there and the sum of the remaining Lipschitz constants is $1/2$. This step allows the maximizing endpoint to move.

**Negative endpoint.** Every minimizing endpoint $w$ at the nearby cut lies in $[1/3,3/8]$. For $D=3^8$, the maximum of $-F_8(t_0,j/D)$ over $j\le D/3$ or $j\ge\lfloor3D/8\rfloor$ is $896969/1594323$. Concavity of $F_8$ on grid cells covers the outside region. The witness $j=2278$ gives $21722947/38263752$. The gap exceeds twice $(8+3/2)10^{-6}+3/(2D)$, so the conclusion survives both tail and motion.

**Comparison at fixed sweep endpoints.** Let $\epsilon=|\delta|$ and $r=z_0-w\in[1/4,7/24]$. Compare $F(t,z)-F(t,w)$ with $F(t_0,z_0)-F(t_0,w)\le A(t_0)$. By the paid loss above, the only possible gain comes from changing the nonsweep at $z,w$ and changing the sweep difference with endpoints $z_0,w$. Put

~~~math
J(u)=K(u,z_0)-K(u,w).
~~~

Its maximum is at $z_0$, its slope between $w$ and $z_0$ is $1-r$, and above $z_0$ it is $-r$. At the reference cut the residues alternate between $7/8$ and $5/8$. Thus the gain at any omitted term before weighting is at most $r/4$ (zero on odd indices). The tail from $m$ costs at most $(3r/8)3^{-m}$.

* If $\delta>0$, take $m$ maximal with $3^{m-1}\epsilon\le1/8$, so $m\ge11$ and $3^{-m}<8\epsilon$. For the first $m$ terms the sweep difference loses $r\epsilon$ each, including an exact wrap by continuity. The nonsweep difference can gain at most $(1-z+1/2+w+1/2)\epsilon\le(11/6)\epsilon$ by the first terms and the remaining Lipschitz constants. In units of $\epsilon$ the total gain is at most $11/6+7/8-11/4<0$. This already beats $U\delta$.
* If $\delta<0$, take $m$ maximal with $3^{m-1}\epsilon\le1/4$, so $m\ge12$ and $3^{-m}<4\epsilon$. Even terms gain $r\epsilon$ each, odd terms lose $(1-r)\epsilon$ each. There are at least six pairs and at most one unpaired even term. At $z$ the first nonsweep gain is at most $z\epsilon$, the second is nonpositive since $Sz\ge5/8$ for $13/24\le z<2/3$ (at $2/3$ use the representative 1), and the rest cost at most $\epsilon/6$. At $w$ the first nonsweep is on the middle branch, so the subtracted sum gains at most $(-w+1/2)\epsilon$. Together these cost at most $\epsilon$. Including the denominator correction, the gain in $A(t)-A(t_0)-U\delta$ in units of $\epsilon$ is at most
  $1+7/16+7/24-6(5/12)+1/2<0$.

This proves strict maximality throughout the retained neighborhood, with no assumption about ties in $w$. In particular

~~~math
U_{\rm ext}=\frac{8}{15}\left(\frac{45}{128}+q(7/8)\right).
~~~

Exact values of the two minima and of $q(7/8)$, and uniqueness of either minimizing cut, remain open here.

## Figure and replay

[figure.json](figure.json) contains 4,374 closed cells of width $1/2187$. Each row gives $j$, two grid samples at $j/2187$, and the lower and upper bounds for each profile over the entire cell. The column names give the order. The final samples at $2$ are separate. Use the rational strings directly. Draw adjoining uncertainty rectangles and optionally connect the discrete samples as a visual guide. Samples optimize over the endpoint grid only. The exact sign regions supersede any apparent coincidence of the two polylines, particularly near $2$.

From this directory run the commands below. The first script reconstructs the entire JSON and checks its bytes, with negative controls for a missing cell, reversed order and corrupt bounds. Passing `--write` regenerates it. Both scripts use only standard-library integer and rational arithmetic. Compare each LF output byte for byte with its linked fixture.

~~~sh
python -I -B verify.py
python -I -B -O verify.py
python -I -B cones.py
python -I -B -O cones.py
~~~
