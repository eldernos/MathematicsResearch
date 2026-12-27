# Coincidence, re-entry and extrema for Champernowne in every radix

Concatenate the base-$b$ expansions of $1,2,\ldots$ without leading zeros after the radix point. Among the first $N$ digit starts, measure discrepancy on half-open intervals (extreme) or on intervals starting at zero (star). Inside width $k$ let $t$ count whole integers read in that width in units of $b^{k-1}$. Write $E,S$ for the respective continuous limiting profiles after multiplication by $\log_b N$, on $0\le t\le b-1$.

**Coincidence theorem (Paper proof).** Binary has $E=S$ everywhere. For every $b\ge3$ put $a=1/(b-1)$ and define

~~~math
W(x)=\min(x,(b-1)(1-x)),\qquad
R(t)=\sum_{i\ge0}b^{-i}W(\{b^it\}),\qquad V(t)=t+R(t)-a.
~~~

Then $E=S$ exactly at $b-1$ and on the closed sublevel set $V\le0$ in $[0,1]$. Everywhere else $E>S$. This sublevel set is a finite union of intervals. The digit rule below determines their number by depth $b-3$ and all endpoints by convergent series with explicit errors. Every crossing lies between $(a-b^{-2})/3$ and $a/3$, so each is $1/(3b)+O(b^{-2})$. For every $b\ge8$ congruent to 2 modulo 3 the set has at least two intervals before the isolated end. In base 8 it has exactly two.

**Extrema (Paper proof with finite certificates).** Both ends of the extreme limit interval strictly exceed their respective star counterparts for every $b\ge3$. In decimal both maxima occur only at $t=7/3$ (mantissa $10/3$). The star maximum is $46/81$. The extreme maximum is strictly between $0.645723467$ and $0.645723468$. The completed-width constant for either discrepancy in **every** base is

~~~math
\beta_b=\frac{b(b-2)}{(b-1)^3}+\frac{b}{(b-1)^2(b^b-1)}.
~~~

This settles C6 and the maximizing-cut conjecture D6 of [GF-564](../../phase65/w1-x-wildcard-opus.md). The transfer, binary sign and ternary conclusions below are controls. No claim of priority, kernel verification or independent human peer review is made.

## Counting actual starts

Let $H_N(z)$ count $\{b^n C_b\}<z$ for $0\le n<N$, minus $Nz$, with $C_b$ the concatenation. Write $L=b^{k-1}$, $M=L+A$ for the integer containing digit $N+1$, $0\le A<(b-1)L$, $t=A/L$, $y=M/L=1+t$. The first $f$ digits of $M$ have been read, $0\le f<k$. Counting once at each remaining length gives

~~~math
N=\sum_{d=1}^k(M-b^{d-1})+f=kLy-\frac{bL-1}{b-1}+f .
~~~

Use fractional parts in $[0,1)$ even at index zero, $s_i=\{b^iz\}$, $u_i=\{b^it\}=\{b^iy\}$. Put $r(s)=(bs-1)_+$,

~~~math
g(s)=a r(s)-s,\quad B_v(s)=\min(v,r(s))-vs,\quad
h_t=g+B_t,\quad K(u,z)=\min(u,z)-uz,
~~~
~~~math
F(t,z)=\sum_{i\ge0}b^{-i}\big(h_t(s_i)+K(u_i,z)\big).
~~~

Thus $F$ here is GF-564's signed $\Phi_{b,y}$, before taking a range. The three pieces of $h_t$, cut at $1/b$ and $y/b$, are $-ys$, $(b+a-t)s-ba$, $(t-a)(1-s)$. Both wrapped arguments have matching zero values at 0 and 1. Uniform geometric convergence gives continuity, including at terminating expansions. Put $c=b/(b-1)$. Since $-1\le h_t\le b/4$ by the vertices and $0\le K\le z(1-z)$, the remainder after $n$ terms lies in $b^{-n}[-c,c(b+1)/4]$.

Here is a direct uniform estimate. In a single width $w$ let $P=b^{w-1}$, take the first $T$ integers $P\le m<P+T$, and put $v=T/P$. The leading position has signed count $P B_v(z)$ within one, since its value lies strictly between $m/(bP)$ and $(m+1)/(bP)$. Every successor tail is strictly between zero and one by the recurring nonzero digits and zeros.

For $1\le d<w$ digits remaining, including the chosen position, put $Q=b^d$ and $Qz=j+s$ with $j$ integral and $0\le s<1$. Take $z<1$. The actual shift is $(m\bmod Q+\theta_m)/Q$, where $\theta_m$ starts at $m+1$. Below residue $j$ all pass, above it none do. Since $Q$ divides $P$, complete cycles and the final prefix give exactly

~~~math
Tj/Q+QK(\{T/Q\},j/Q)
~~~

below residue $j$. Replacing $j/Q$ by $z$ in the tent costs at most one. In residue $j$ we need $\theta_m<s$. Except at $m=bP-1$, the successor lies strictly between $(m+1)/(bP)$ and $(m+2)/(bP)$ as a fractional string. Comparing instead with $m<bPs$ costs at most one in the class (the possible exceptions occupy a half-open interval of length two), plus one for that outgoing carry. Counting the class in this truncated real interval gives $P\min(v,r(s))/Q$ within one. Subtracting $Tz$ therefore leaves

~~~math
(P/Q)B_v(s)+Q K(\{T/Q\},z)
~~~

within four. This includes $s=0$. At $z=1$ all signed counts and terms vanish.

Extending the $B$ sum through $d\ge w$ costs at most one per width since $|B_v|\le b-1$. In a complete width $B_{b-1}=(b-1)g$ and all tents vanish. Earlier widths thus supply coefficient $L-1$ on the $g$ series. Replacing it by $L$ costs at most $c/b\le1$. In width $k$, $P=L$, $T=A$ and $i=k-1-d$ gives exactly the sweep terms, zero for $i\ge k-1$. The $f$ additional starts, with their actual lookahead, cost at most $f$. Hence

~~~math
\sup_z|H_N(z)-LF(t,z)|\le 2k(k-1)+2k+1+f\le 2k^2+k .
~~~

The sharper $k^2+3k$ bound from GF-564 is also tested in the literal checks. At a width boundary use the next width with $A=f=0$. The opposite limiting convention is consistent since $F(b-1,z)=bF(0,z)$.

Put $p=\max_z F$, $q=-\min_z F$. Since $ND_N$ is the oscillation of $H_N$ and $ND_N^*$ its absolute supremum, their finite errors relative to $L(p+q)$ and $L\max(p,q)$ are bounded by twice and once the displayed error respectively. As $\log_b N=k+O_b(\log k)$ the scaled discrepancies differ by $o(1)$ from

~~~math
E(t)=\frac{p+q}{1+t},\qquad S(t)=\frac{\max(p,q)}{1+t}.
~~~

Every limiting cut is attained along $A=\min(\lfloor Lt\rfloor,(b-1)L-1)$ with $f=0$. Compactness and continuity give exactly the two interval images as limit sets.

**At every finite $N\ge1$, including every digit boundary, $D_N>D_N^*$.** All the shifts lie strictly between 0 and 1. Below their minimum a positive endpoint has $H_N<0$, and between their maximum and 1 it has $H_N>0$. The oscillation therefore strictly exceeds the absolute supremum. When $p(t)=0$ the same uniform estimate bounds $N(D_N-D_N^*)$ by $2k^2+k$, since the gap is the smaller of the two signed suprema and the positive one is bounded by the transfer error.

## One endpoint suffices

At $z=b^{-n}$ the first $n$ nonsweep terms each give $-yz$ after weighting, then zero. The sweep is at most $cz$, so $q>0$ always (take $n=3$). Thus agreement means $p=0$. At $t=b-1$ it holds by $g\le0$. For $a<t<b-1$ take $J\ge1$ with $b^{-J}\le(b-1-t)/b$. At $z=1-b^{-n}$, $n\ge J$, the terms with $n-i\ge J$ each contribute $(t-a)b^{-n}$ before tents. The other nonsweep terms cost at most $b^{-n}\sum_{j=1}^{J-1} b^j$ in total. Taking $n$ large gives $p>0$.

Now let $b\ge3$, $0\le t\le a$ and $Z=(b-1)/b$. At every $z=j/b$, $2\le j<b$, all later nonsweep terms vanish, and

~~~math
\frac{F(t,z)}{1-z}=t-a+\sum_{i\ge0}b^{-i}\min\left(u_i,\frac{j}{b-j}(1-u_i)\right).
~~~

In particular $bF(t,Z)=V(t)$, strictly positive at $t=a$. Suppose $V\le0$. The first tent in $R$ is $t$, so $t\le a/2$. For $b\ge4$ this implies $bt\le Z$. In ternary the remaining possibility $2/9< t\le1/4$ gives $V\ge2t-1/2+(2-6t)/3>0$. Hence always $bt\le Z$ and $3t\le a$. Write $d=a-t$. All nonsweep terms are nonpositive.

* For $1/b\le z\le Z$, $h_t(z)\le-d(1-z)$ even on the middle piece, including the moving break. The ratio $K(u,z)/(1-z)$ is nondecreasing in $z$. Thus the sweep is at most $(1-z)R(t)\le d(1-z)$.
* Below $1/b$, for $z\le b^{-2}$ the first two costs total $2yz\ge cz$. Otherwise the costs total at least $yz+d(1/b-z)$. Subtracting $cz(1-z)$ gives $cz^2-2dz+d/b\ge0$ by $d\le c/b$.
* Above $Z$, subtract $(1-z)W(u)$ from each tent. Only $u>Z$ can give positive excess. For $z\le u$ it equals $b(1-u)(z-Z)$, for $z\ge u$ it equals $(bu-b+1)(1-z)$. Thus it is bounded by $\min(z-Z,1-z)$ (use the value at the peak for the other bound). Neither $u_0$ nor $u_1$ qualifies. The total excess is at most $a/b$ times that minimum. The first cost covers $(1-z)R(t)$ and the next, $-h_t(bz-b+1)/b$, covers at least $d$ times the minimum by its two lower estimates. Here $d\ge a/b$. The endpoint 1 is immediate.

This proves the implication throughout. A direct bound by $(1-z)W(u)$ above $Z$ would fail for $u=z>Z$, which is why the second cost enters.

## All crossings and how to compute them

On $0\le t\le a/3$ the two leading tents give
$V(t)=3t-a+b^{-2}R(b^2t)$. Since $0\le R\le1$ (sum the bound $W\le Z$), this proves the stated uniform initial interval and crossing bounds. Beyond $a$ the scalar function is positive anyway.

For a complete description keep a state of two integers $(m,r)$ representing
$G(x)=mx+R(x)-r-a$ on $[0,1]$. Start at $(1,0)$. Reading digit $j$ gives $bG((j+x)/b)$ in the same form with

~~~math
m'=m+1-b\,{\bf1}_{j=b-1},\qquad r'=br+1-(m+1)j .
~~~

This follows from $ba=1+a$ and the two linear pieces of $W$. The formula holds at both ends of a closed digit cell. No digit boundary is a zero since state endpoint values are integers minus $a$.

Keep precisely the following states, discarding the rest with the sign of either endpoint.

1. $m>0$, $0\le r<m$ (rising crossing).
2. $m<0$, $m\le r<0$ (falling crossing).
3. $0\le m\le b-3$, $r=m$ (both ends negative, positive inside).

To prove completeness, opposite endpoint signs give the first two cases, and positive ends suffice for positivity. With negative ends, $R\le1$ suffices unless $r=\max(m,0)$. For $m<0$ use $R(x)-x\le1/b<a$ since $W(x)\le x$. For $m\ge0$ consider $mx+R(x)-m$. At $Z$ it equals $(b-1-m)/b>a$ for $m\le b-3$. For $m\ge b-2$ it suffices to bound the case $m=b-2$. Write $x=(j+v)/b$. After multiplication by $b$, the expression on the last digit is $1-v+R(v)\le1+1/b$. On earlier digits it is largest at $j=b-2$ and then equals $1-(b-1)(1-v)+R(v)\le1+1/b$, using $W(v)\le(b-1)(1-v)$. Finally $(1+1/b)/b<a$. This proves the test.

**Why the recursion finishes classifying the intervals.** At digit vertices the values multiplied by $b$ rise by $m+1$ per ordinary step and change by $m+1-b$ on the last. For a falling crossing these values are nonincreasing, with exactly one falling child. No other child can survive (a flat ordinary child when $m=-1$ starts positive). For a rising crossing with $m\ge b-2$ there is one rising child. Ordinary children have slope $m+1$, so no third case. A last child with positive left endpoint also has positive right endpoint. If the last child crosses upwards then $br+1\ge(b-1)(m+1)$ and $r\le m-1$ force $m\ge2b-2$, hence $m'\ge b-1$. Thus this regime persists.

For smaller nonnegative slopes the last child has negative slope, and every other child increments $m$. Consequently after $b-3$ digits from the start all surviving paths are single crossings forever. This also covers the third case, whose positive value at $Z$ forces a rise and a fall. Read all surviving paths in order. Each gives one zero

~~~math
x=\sum_{n\ge1}j_n b^{-n},\qquad
0\le x-\sum_{n=1}^D j_n b^{-n}\le b^{-D}.
~~~

Indeed the nested opposite-sign cells shrink to a zero by continuity, and no discarded cell contains one. Signs alternate from negative. This is a finite decision for the number of components in each base, with no presumption of periodicity. A repeated state in the single-crossing regime gives the exact geometric sum $(P'-P)/(b^{D'}-b^D)$ for the two prefix integers at depths $D<D'$. No rationality claim for all bases is needed.

**Re-entry.** If $b\ge8$ and $b\equiv2$ modulo 3, let $j=(b+1)/3$. At the three increasing cuts $(bj-1)/b^3,j/b^2,(j+1)/b^2$ the values of $b^2 V$ are $1-4/b-a,-a,3-a$. This follows by the two leading tents and $R(Z)=Z$. The signs are positive, negative, positive. For example in octal construction the three cuts are $23/512,3/64,1/16$. So the first positive interval does not in general extend to the end.

| Base | Crossings before the isolated end | Completed value |
| --- | --- | --- |
| 2 | None, agreement everywhere | 2/3 |
| 3 | 476/3159 | 21/52 |
| 4 | 217951/2228224 | 76/255 |
| 5 | One in (0.08192, 0.08194) | 1465/6248 |
| 8 | Three, one each in (0.043, 0.044), (0.046, 0.047), (0.047, 0.048) | 2347832/16777215 |
| 10 | One in (0.03521725, 0.03521726) | 1097393690/9999999999 |

The long exact fractions are in [the transcript](expected.txt). The endpoints of every closed agreement interval are also in [the data](figure.json). In particular the decimal onset has mantissa above $1.035217$, the test value in GF-564.

## Completed widths in all bases

Set $f(x)=-(b-1)g(x)=\min((b-1)x,1-x)$ and $T_n(x)=\sum_{i<n} b^{-i}f(\{b^ix\})$. For $0\le n\le b$ let $M_n$ be the maximum of $T_n(x)+(n-b)x$ on $[0,1]$. For $n\ge1$ substitute $x=(j+v)/b$ and multiply the objective by $b$. For $j=0$ it becomes $T_{n-1}(v)+(n-1)v$. All slopes are nonnegative, since each summand has slope at least $-1$. Its maximum is $n-1$ at 1. For $j\ge1$ it becomes

~~~math
b+(n-b-1)j+T_{n-1}(v)+(n-b-1)v .
~~~

Digit 1 wins among these, giving maximum $n-1+M_{n-1}\ge n-1$ (use $v=0$). Consequently $M_0=0$, $bM_n=n-1+M_{n-1}$. At $n=1$ digit zero allows any tail. Thus a repeated block of $b-1$ ones followed by zero attains the maximum in every aligned block of length $b$. Summing blocks gives the sharp constant

~~~math
\frac{M_b}{(b-1)(1-b^{-b})}
=\frac{\sum_{i=1}^b(b-i)b^{-i}}{(b-1)(1-b^{-b})}
=\beta_b .
~~~

This argument avoids enumerating cylinders even for $b\ge17$. Also $h_t-yg=\min(t,r)-atr\ge0$ for $r=r(s)$. Therefore $q/y\le\beta_b\le a$ at every cut. At $0<t<b-1$ equality with $\beta_b$ is impossible. The comparison is strict at any orbit point in $(1/b,1)$, and otherwise the orbit starts at zero modulo one or at $b^{-n}$ (iterate until the first nonzero leading digit). Its completed cost is at most $n b^{-n}\le1/b<\beta_b$, the strict last inequality following from the block formula.

## Binary and ternary controls

In binary the additional term $B_{1/2}(3/4)=1/8$ rules out a termwise sign argument for $B$. Following the [sign repair](../../../reviews/phase89/Sharp.md), put $G(x)=2x(1-x)$. On the lower half $-h_t\ge x$, on the upper half $-h_t\ge2(1-x)^2$ by maximizing at $t=2x-1$. Subtract $G(x)-G(\{2x\})/2$ from these bounds to get $x(1-2x)$ and zero respectively. Telescoping pays for the entire sweep, bounded by $G(z)$. Thus both profiles equal $q/y$ with maximum $2/3$ at 0 and 1 alone. See [GF-639](../../phase89/Persistence/Profile.md) and [GF-647](../../phase90/Extremizers/README.md) for the prior results and minimum enclosures.

For $b=3$ the unique scalar path starts with 011001 then repeats 211, yielding $476/3159$. The equality set is $[0,476/3159]\cup\{2\}$. At $t=1/2$, $F(t,1/2)=3/8$ and $F(t,1/3)=-1/4$ by fixed orbits and the terminating negative endpoint. For $t\le1/2$ the nonsweep is nonpositive. Otherwise its maximum $(t-1/2)(2-t)/3\le t/4$. Hence $p/y\le3/8$ always, so $U_*=21/52$ only at 0 and 2.

For the finer ternary controls we use the [Phase 91 proof](../../phase91/Ternary/README.md#the-unique-extreme-maximizing-cut) with its two original covers. Both replays were repeated for this package. The minimizing hull for $E$ is $[6485286,6485532]/43046721$, strictly inside the initial agreement interval. The certified star and extreme minima lie in $(0.14510,0.14511)$ and $(0.17388,0.17389)$ respectively. The extreme peak is in $(0.49028,0.49029)$, only at $7/8$. To specify the dependence on the local proof, the ternary cover confines maximizers to distance $10^{-6}$ of $7/8$. At that cut the positive paired maximum occurs at $5/8$, giving $p=45/128$. The negative endpoint in the neighborhood lies in $[1/3,3/8]$. The cited comparison pays for movement of the positive endpoint with the first pair and compares sweeps with the *same* negative endpoint on both sides. Its two bounds on the gain after denominator correction, per unit displacement, are at most $11/6+7/8-11/4$ on the right and $1+7/16+7/24-6(5/12)+1/2$ on the left, both negative. Thus the cover plus strict local loss supplies uniqueness. The grid alone would not.

## Separation of both global endpoints

For $b\ge4$ use $z=2a$, $t=bz-1=1+2a$. Both residues are fixed at $z$ and the moving break is aligned. Thus

~~~math
\frac{p}{y}\ge\frac{b-3}{2(b-1)}(1+3a)\ge a\ge\beta_b .
~~~

The middle difference is $(b-4)(b+1)/(2(b-1)^2)$. For $b=4$, $\beta_4=76/255<1/3$. Hence at any star maximum $p>0$, and $q>0$ makes the extreme maximum strictly larger.

For the minima, at any agreement cut before the isolated end, $t\le a/3$. Test $z=1/b$. The initial tent is $tZ$, and the remaining sweep is at most $a z(1-z)=1/b^2$. Thus $S=E$ there is at least

~~~math
B=\frac1b-\frac{1/(3b)+1/b^2}{1+a/3}.
~~~

Indeed $(tZ+1/b^2)/(1+t)$ increases in $t$. At the isolated end $\beta_b>B$ too.

For $b\ge8$ take $t=2a/3$. Below $1/b$ the first signed term is nonpositive, above it at most $(2t-a)(1-z)$. All later nonsweep terms are nonpositive, and later tents total at most $az(1-z)$. Maximizing the quadratic gives $p\le4a/9$. The first signed term is least at $1/b$ (decreasing then increasing to the break, then nonnegative). The remaining cost is at most $ya/b$ by the completed comparison. Thus

~~~math
S(t)\le\max\left(\frac{4a}{9y},\frac1b-\frac{2}{3by}+\frac ab\right)<B.
~~~

Subtract the two expressions from $B$ and clear denominators $3b^2(3b-2)(3b-1)$ and $b^2(b-1)(3b-2)(3b-1)$ respectively. At $x=b-8$ the numerators are $6x^3+110x^2+647x+1199$ and $3x^4+69x^3+543x^2+1564x+803$.

For the remaining bases take $t=3a/5$. Both checkers certify $S(t)<B$. The first uses the depth-five chord bound below with upper tail $c/4$ in units of $b^{-5}$ since $h_t\le0$.

| Base | Upper bound at the test cut | Agreement lower bound |
| --- | --- | --- |
| 4 | 56303/524288 | 19/160 |
| 5 | 1224/14375 | 33/325 |
| 6 | 2455/36288 | 17/192 |
| 7 | 32651/554631 | 73/931 |

Thus every star minimizer is outside agreement. If the minima were equal, an extreme minimizer would also minimize star and belong to agreement, a contradiction. Together with the ternary control this separates both endpoints in all bases above two.

## The decimal maxima

Here $b=10$, $a=1/9$, $c=10/9$. Write $\alpha=y/10$, $H=\max(0,(t-a)(1-\alpha))$, $P_t(z)=\sum_i10^{-i}K(u_i,z)$ and $t_0=7/3$, $z_0=1/3$. At $t_0$ both orbits at $z_0$ are constant and every summand attains its separate upper bound. Thus $p(t_0)=460/243$. At $w=1001/10000$ the negative test gives

~~~math
E(t_0)\ge\frac{p(t_0)-F(t_0,w)}{1+t_0}=\frac{130759}{202500}>\frac{6457}{10000}.
~~~

Also $U=E(t_0)\le46/81+1/9<7/10$.

### A global polynomial comparison

On each unit interval $j\le t\le j+1$ let $u=t-j$. Use both closed representations at joins. Bound $p$ above by $cH$ plus the following amount.

| Range | Addition |
| --- | --- |
| $j=0$ | $5/18$ |
| $j=1$ | $K(u,\alpha)+1/36$ |
| $j\ge2$ | $K(u,\alpha)+\alpha(1-\alpha)/9$ |

For $j=1$, $h_t+K(u,\cdot)$ attains its maximum at $\alpha$. Below $1/10$ it is nonpositive, the middle slope is positive and to the right the tent slope is at most $1-\alpha\le4/5<t-a$ whenever positive. For $j\ge2$ the same maximum property holds with the **whole** $P_t$. Below $1/10$ use $P_t(z)\le cz$. On either side of $\alpha$ above $1/10$, the absolute slope of $h_t$ is at least $c$, the Lipschitz constant of $P_t$. All later nonsweep terms are bounded by their maxima. In particular we have the stronger bound

~~~math
p(t)\le cH+P_t(\alpha)\qquad (2\le t\le9).
~~~

For $q$ use $y/9$, improved on $j=2$ by subtracting $K(u,1/10)$. Indeed the first term there is least at $1/10$ by the same slopes (nonnegative past the break), and the remaining cost is at most $y/90$.

Denote these tabulated upper bounds by $\bar p,\bar q$. The following finite comparisons are made by both verifiers.

* $\bar p\le46y/81$, strict except at $t_0$.
* $\bar p+\bar q<(6457/10000)y$ outside the open interval $(32/15,38/15)$.

For reproducibility split at $1/9$, integers, $j+1/10$, $(10j+1)/9$, and the two interval ends when applicable. In the coordinate $x\in[0,1]$ on each piece each difference is quadratic $Ax^2+Bx+C$. Test both ends and, if $A>0$ and $-2A<B<0$, require $4AC>B^2$. The other implementation uses steps $1/90$ containing all breaks as vertices and checks positivity of the middle Bernstein coefficient $2f(1/2)-(f(0)+f(1))/2$ as well as endpoint signs. This proves the star assertion since $q/y\le1/9$. It leaves an interval around $t_0$ for the extreme maximum.

### Local loss with a moving negative endpoint

Write $\delta=t-t_0$, $\epsilon=|\delta|\le1/5$, and let $w$ minimize $F(t,\cdot)$. Necessarily $w<1/8$. At $1/10$ the value is at most $-47/150+1/10$. On $[1/8,1]$ it is at least $(10+a-38/15)/8-10/9-(1+38/15)/90$, strictly larger, by the three branches and the remaining negative tail.

Compare $p(t)-F(t,w)$ with $p(t_0)-F(t_0,w)\le(1+t_0)U$. Concavity of $cH$ here gives gain at most $(40/81)\delta$. Moving $P_t(\alpha)$ to $P_t(z_0)$ costs at most $\epsilon/9$. The subtracted first nonsweep at $w$ gains $w\delta$ since $w$ stays before both breaks $\alpha(t),\alpha(t_0)$. The remaining subtracted nonsweep gains at most $\epsilon/9$ by its Lipschitz constants in $t$.

For the sweep difference use $J(u)=K(u,z_0)-K(u,w)$. All old residues equal $z_0$, a global maximum of $J$ by its three slopes. Thus no term can gain. The first new residue $z_0+\delta$ is above $w$ even on the left. The first loss per unit displacement is at least $5/24$ on the right and $2/3$ on the left. In units of $\epsilon>0$ the gain after subtracting $U\delta$ is therefore at most

~~~math
40/81+1/8+2/9-5/24-U=205/324-U<0
~~~

on the right and $-40/81+2/9-2/3+U<0$ on the left. This proves strict global maximality, without fixing a minimizing endpoint across cuts.

Consequently the exact extreme maximum is $(3/10)(460/243+q(7/3))$. The narrower decimal bracket in the introduction follows from a 14-term lower witness at $10010001001/10^{11}$ and a 13-term negative cover in [independent.py](independent.py), also reproducing the [GF-564 D1](../../phase65/w1-x-wildcard-opus.md) enclosure.

## Certificates, figure and replay

The two standard-library implementations use integer and rational arithmetic throughout. These are separate implementations by the same author. The proofs above give the continuum arguments. Finite digit measurements alone supply no limiting inference.

**Scalar check.** [verify.py](verify.py) implements the state proof. [independent.py](independent.py) instead stores the two exact endpoint values multiplied by $(b-1)b^n$ on a depth-$n$ cell. If these are $A,C$, the next vertices in the new units are $(b-i)A+iC+(b-1)i$ for $0\le i<b$ and $bC$ at the right end, by linear interpolation and the next tent. In these units the unknown tail lies in $[0,b-1]$. Discard intervals excluding zero and iteratively remove vertices of the resulting state graph without outgoing edges. Each surviving cycle is checked to have only one continuation throughout, so its limit point is exact. The checker also tests a terminating point between every two consecutive roots and at both sides of the list before comparing with the JSON.

**Chord bounds.** Write $D=b^n$, $F_n$ for the first $n$ terms. On a closed depth-$n$ endpoint cell the wraps and $1/b$ breaks are confined to cell edges. Interior slope jumps in $z$ are downward, of magnitude $b$ at a moving break and $b^{-i}$ at a tent peak, at most one of each per term. Thus $F_n$ is concave there, between its chord and the chord plus $J_n/D$, where $J_n=(bn+c)/4$. Each downward jump of magnitude $v$ adds at most $v/(4D)$ above the chord by linear interpolation. This covers collisions. At a coarser depth $l$, grid-edge values of $F_n-F_l$ contain only tents and lie in $b^{-l}[0,c/4]$. Thus from the two $F_n$ edge values a search can go below the smaller by at most $5cb^{-l}/4$ or above the larger by at most $(J_l+c(b+1)/4)b^{-l}$. This justifies every skipped endpoint cell in the primary grid search.

**Figure data.** [figure.json](figure.json) gives the column order and panels. In each, row $j$ covers $[j/D,(j+1)/D]$, with $D$ in `denominator`. The first four values sample $p,q,S,E$ at the left cut using all depth-$n$ endpoint vertices. The series terminates at the paired grid points. The final right sample is separate. Plot $p$ and $-q$ as signed lobes (negate and reverse the $q$ bounds), and $S,E$ as normalized profiles. Lines between samples are guides only. The remaining eight values give rigorous low and high bounds for each quantity over the entire closed cell. Exact agreement pairs include isolated ends. The extrema fields take the indicated minimum or maximum over cell lows and highs, giving outer bounds, potentially much coarser than the theorems.

Indeed the absolute drift in $F_n$ to the nearer cut edge is at most $(n+c)/(2D)$, since the weighted tents are each 1-Lipschitz in $t$ and the weighted nonsweep constants sum to at most $c$. Start with the smaller and larger neighboring grid extrema for each sign. Allow that drift both ways, the chord excess on the upper positive side, and the corresponding signed tails $[-c,c(b+1)/4]/D$ (reversed and negated for $q$). Clip lower bounds at zero, set $p=0$ throughout cells wholly inside agreement, and divide sums or maxima using the adverse cut edge.

**Independent cones.** The other evaluator uses three explicit branches and Horner accumulation. At fixed $t$, $F_n$ is $[n(b+a)+c]$-Lipschitz in $z$ even across wraps. For each endpoint cell add that constant times the half-width to the chosen sign at the midpoint, plus the absolute tail $c\max(1,(b+1)/4)b^{-n}$. Subdivide unless the bound is strictly below target. This proves the four small-base star comparisons and the decimal negative upper bound. The second checker also compares entire endpoint grids on five slices of each figure panel.

**Literal checks.** The primary check converts positive integers by division, uses three-digit windows with actual lookahead and tests every $0\le f<k$. The second increments a digit vector, sorts two-digit windows and includes both the first and last integer of width four. For example these approximants use $M=L+\lfloor Lt\rfloor$. Starts shown have $f=0$. The two onset rows use the exact roots, without rounding their displayed decimal bounds.

| Base | Target | Width | Integer M | Starts |
| --- | --- | --- | --- | --- |
| 2 | 1/3 | 9 | 341 | 2558 |
| 3 | 7/8 | 7 | 1366 | 8469 |
| 4 | onset | 6 | 1124 | 5379 |
| 5 | onset | 5 | 676 | 2599 |
| 8 | 3/64 | 4 | 536 | 1559 |
| 10 | 7/3 | 5 | 33333 | 155554 |

Run here, comparing stdout byte for byte with [expected.txt](expected.txt) and [independent_expected.txt](independent_expected.txt) respectively. Each run includes three rejection controls. The primary alters cell count, order and a bound independently. The other corrupts agreement, removes a cell and requests an impossible star cap. Passing `--write` to the primary regenerates the JSON.

~~~sh
python -I -B verify.py
python -I -B -O verify.py
python -I -B independent.py
python -I -B -O independent.py
~~~

The [ternary replay instructions](../../phase91/Ternary/README.md#figure-and-replay) reproduce the inherited optimizer controls. The all-radix coincidence proof does not depend on those searches.

**Open.** The first missing step toward an all-base rationality result is proving eventual periodicity of each single-crossing path or exhibiting a nonperiodic one. The recurrence alone gives convergent digits. An exact value for the decimal extreme minimum (GF-564 D7) also remains open. Coincidence at a cut does not imply it minimizes either profile. No general classification of finite-prefix equality is asserted.
