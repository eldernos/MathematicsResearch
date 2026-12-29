# Five sources and a bounded search for star discrepancy

**Paper proof.** For any fixed finite family of reals with primitive-recursive rational enclosures, one primitive-recursive permutation of the integer bases, with primitive-recursive inverse, gives all four first-failure indices $O(\log N)$ for every member and every fixed tolerance. This includes √2, φ, π, ln 2 and e. The key change to [GF-667](../../phase93/Applications/README.md) is to use a **multiple** of a small denominator. Its positive-time observations stay on one side of zero. We can certify the disjunction of the two sides even when we cannot decide the sign.

**Finite certificate.** At length eight the five searches below reduce 20,475 candidate tests to 6,990 by enumerating residues. The same small fractions that locate candidates lose every one of the five selected witnesses if used for the whole orbit. A second, more accurate fraction certifies them. No speedup in bit time follows from these counts.

## What the search certifies

For $b\ge2$ integral, take $y_i=\{b^ix\}$ for $0\le i<N$, with terminating expansions. Star discrepancy is the supremum of the absolute difference between frequency and length for $[0,u)$. Extreme discrepancy uses all $[v,u)\subseteq[0,1)$. Instantaneous failure means discrepancy **strictly greater** than fixed $0<\epsilon<1$ at $N$, persistent-range failure means instantaneous failure at some $M\ge N$ in the same base. Equality passes. Write $J$ for the first failing position in the chosen order for the given test, infinity if absent. A certified position bounds $J$ from above. It need not win or minimize the numerical base.

For a nonempty family, at stage $j\ge2$ set $d=2^j-1$, $w=1/j$. Either of the following conditions suffices. We call them the box and edge predicates, respectively. Write $\|u\|$ for distance to an integer.

~~~math
0<\{b^i x\}<w\quad(1\le i\le d)
\qquad\lor\qquad b^{d-1}\|bx\|<w .
~~~

For the edge write $bx=m+e_0$ with $m$ the nearest integer. The offsets $b^{i-1}e_0$ all lie in $[0,w)$ or all in $(-w,0)$. In the former case, including exact zero, use excess on $[0,w)$. In the latter use deficit on $[0,1-w)$. The box uses the former interval. Thus for **every** $1\le N\le d+1$,

~~~math
D_N^\star(x;b)\ge 1-1/N-w .
~~~

Time zero may be anywhere. This also suffices for extreme and both persistent tests whenever the right side exceeds the tolerance. Closeness to zero on the circle without a common side would not justify this star estimate.

### Shared dyadic search

Visit complete blocks $H/2<b\le H$, $H=2^h$, $h=1,2,\ldots$. Let $L(u)=\lceil\log_2 u\rceil$ for positive integers. Use

~~~math
g=L(256j),\qquad \eta=2^{-g},\qquad P=hd+g.
~~~

Given an enclosure of width at most $2^{-(P+1)}$, round its lower endpoint down to the grid of that same mesh to get $z$. Then $|x-z|\le2^{-P}$ and $b^i|x-z|\le\eta$ for $i\le d$. Test

~~~math
b^{d-1}\|bz\|+\eta<w
\quad\lor\quad
\eta<\{b^i z\}<w-\eta\quad(1\le i\le d).
~~~

Use the smallest acceptance in the first successful block. Both tests imply their true predicates by the triangle inequality, including across an integer for the distance test. A rejection need not decide the true predicate. The spare guard bits make the two finite searches easy to compare.

### A uniform stopping bound, including rational inputs

Here $d\ge1$ can be arbitrary. With $r=w/4$ use the parameters of [GF-667's polynomial Weyl proof](../../phase93/Applications/README.md#an-explicit-polynomial-weyl-bound) at this radius,

~~~math
K=\lceil8d/r^{d+1}\rceil,\quad t_0=r^d/4,\quad
t_{i+1}=t_i^2/4,\quad T=t_{d-1},\quad
L_0=\lceil1/T\rceil,\quad Q=d!\,K L_0^{d-1}.
~~~

Set

~~~math
\Delta=\frac{r}{2Q^{d-1}},\qquad
B=\max\left(Q,1+\left\lceil\frac{1}{2\Delta T}\right\rceil\right).
~~~

* If $\|qx\|<\Delta$ for some $1\le q\le Q$, take $b=q$ for $q\ge2$ and $b=2$ otherwise. Then $2\le b\le Q$ and $b^{d-1}\|bx\|<2Q^{d-1}\Delta=r$. Consequently the guarded edge left side is less than $r+2\eta<w$. The machine need never decide which $q$ works, or whether $x$ is rational.
* Otherwise the cited row estimate applies to the $M=\lceil1/(2\Delta T)\rceil$ bases starting at two. For each nonzero integral row of height at most $K$ the mean exponential for $x\sum_{i=1}^d m_i b^i$ has modulus at most $t_0$. Indeed the differenced linear slope is $qx$ with $1\le |q|\le Q$, and $M\ge L_0$. **Move the tent center to $2r$ in every coordinate.** The tent $u\mapsto\max(0,1-\|u-2r\|/r)$ has mean $r$, absolute Fourier mass one and coefficients bounded by $1/(r k^2)$ at $k\ne0$ by interval self-convolution. Translation changes only phases. The mean product is at least $r^d-2d/(rK)-t_0\ge r^d/2>0$. Some base therefore puts all positive times in $(r,3r)$. Since $2\eta<r$, it passes the guarded box test.

This proves success by block $h_*=L(B)$, including a possible last block extending to $2^{h_*}<2B$. It also gives a **natural-order** base at most $B$ for the true predicate. For fixed $j$ and $d=N-1$, $\log B=O_j(d^3 2^d)$ by unrolling $t_i=4(t_0/4)^{2^i}$. Taking $1/j< (1-\epsilon)/2$ and $1/N<(1-\epsilon)/2$ suffices for all four tests. This is a uniform upper bound, without the exact boundary decisions or the strictly positive box demanded in [GF-693](../../phase95/Periods/README.md#g2-a-bounded-implementation-on-unchanged-constants). For example $x=0$ could never enter that open box.

### One permutation

For each stage request one base for each member, in the order BC-01, BC-04, BC-08, BC-09, BC-16 here. At a repeated request output the least unused base instead. Finish with one more least-unused output. Every requested base has occurred by its slot. Each replacement or filler at slot $k$ is at most $k+1$ by counting. After $s$ stages all bases from 2 through $s+1$ have appeared. This proves injectivity, coverage and inverse position at most $6(b-1)$. The bounded searches and prefix simulation are primitive recursive for the given enclosure names, as is the inverse by bounded search.

For $j=\lceil\log_2 N\rceil\ge2$ all five targets have $J\le6(j-1)$ once $1-1/N-1/j>\epsilon$, hence $(\log J)/N\to0$ for every fixed tolerance. There are five separate requests, with no joint distribution hypothesis. For $m$ prescribed members replace 6 by $m+1$ and run $m$ searches per stage. No single order for unspecified inputs is asserted.

## Which bases can a fraction select?

For a reduced approximant $a/q$ with certified $|x-a/q|\le\delta$, set $R_0=a\bmod q$ and $R_i=bR_{i-1}\bmod q$ in $[0,q)$. A sufficient condition for the box is

~~~math
q b^i\delta<R_i<q(w-b^i\delta)\qquad(1\le i\le d).
~~~

Indeed $b^ix$ differs from an integer plus $R_i/q$ by at most $b^i\delta$. The edge condition is $b^{d-1}\min(R_1,q-R_1)/q+b^d\delta<w$. The implemented **fine** test replaces each error allowance by $\eta$, requiring $\delta\le2^{-P}$ over the block. It uses only modular products and integer comparisons after clearing denominators.

A smaller **coarse** convergent $a/q$ can locate candidates without iterating over all bases. Require $q\le H$ and $\delta\le1/(qH)$. For either true predicate the first sample has a signed representative between $-w/(H/2)^{d-1}$ and $w$. Therefore enumerate integer $s$ in

~~~math
-1-\left\lfloor\frac{q}{j(H/2)^{d-1}}\right\rfloor
\le s\le 1+\lfloor q/j\rfloor,
\qquad b\equiv a^{-1}s\pmod q .
~~~

The slack one pays for $qb\delta\le1$. For $q=1$ take the sole class. Lift each class to the block by an arithmetic progression, sort and deduplicate before the fine test. This cannot miss a guarded acceptance. There are at most $3+2q/j$ class visits and at most $(3+2q/j)(1+H/(2q))$ lifts before merging. The list can be short even though each surviving orbit still requires high precision.

**Finding the two fractions.** At $t=2P+8$ take the native bracket below. Extract the common prefix of the endpoint simple continued fractions. At a common floor $c$ subtract $c$ and invert, reversing the endpoints, stopping before division by zero or at the first unequal floor. Start columns $(0,1),(1,0)$ and replace $(A,B)$ by $(B,A+cB)$ for each digit, interpreting columns as numerator and denominator. The determinant alternates sign, so the fractions are reduced. Monotonicity at each step makes each extracted digit valid for every interior point. Use the last qualifying coarse and first qualifying fine convergent, with $\delta$ the larger distance to the two endpoints. Both existed in every replayed block.

For totality outside the example, if no fine fraction qualifies use the dyadic rounding above from the native bracket. For a missing coarse fraction take the last convergent of the rational lower endpoint with denominator $q\le H$. If the endpoint itself qualifies as to denominator, use it. Otherwise the next denominator $q'>H$ puts that endpoint between consecutive convergents, so its error from $a/q$ is at most $1/(qq')$ by the determinant. The bracket width is less than $1/(qH(H+1))$, enough for $1/(qH)$ overall. This fallback need only be a rational approximation to $x$. The same stopping proof applies to **either** search even if they return different bases.

**A proved difference.** For √2 and φ, $|x-a/q|\ge1/(4q^2)$ by evaluating the monic quadratic at $a/q$. Its absolute value is at least $1/q^2$, and within distance one of $x$ the other factor is less than four in modulus. Farther away the claim is immediate. Thus any qualifying coarse denominator is at least $H/4$, giving $O(1+H/j)$ lifts. Also when $b\ge q\ge2$ and $d\ge3$, $b^d|x-a/q|\ge q/4\ge w$. Merely setting $b=q$ or $q+1$ cannot certify that horizon by the preceding absolute error test. This excludes a proposed certificate. Actual hits remain possible. For the other sources we use the measured denominators and the general counting formula. The filter itself works with arbitrary sufficiently precise names.

## Five enclosure pairs

For each requested width $2^{-t}$, $t\ge1$, the native rule takes the **first** indicated $n\ge1$. Each stops by $t+3$. The other construction supplies the general dyadic search and separately the width-$2^{-240}$ audit. These are independent formulas for the same real. They share exact rational arithmetic. No stored digits, external tables or irrationality tests enter the searches.

### BC-01 · √2

Start $(a,b)=(1,1)$ and form $(c,f)=(a+2b,a+b)$. Bracket by the two ratios $a/b,c/f$ in increasing order, then advance to $(c,f)$. At step $n$ the initial pair represents $(1+\sqrt2)^n=a+b\sqrt2$. Its norm alternates between $-1$ and $1$, proving opposite signs of the two approximation errors and determinant of absolute value one. Width is exactly $1/(bf)$, so stop at $bf\ge2^t$. Denominators at least double each step. Independently take $S=2^t$, $k=\lfloor\sqrt{2S^2}\rfloor$ by integer square root and endpoints $k/S,(k+1)/S$. The native determinant gives exact error control without a root operation.

### BC-04 · φ

For $\varphi=(1+\sqrt5)/2$ start $(1,1)$ and advance by $(c,f)=(a+b,a)$. The map $u\mapsto1+1/u$ reverses order and fixes φ. Adjacent ratios straddle it and their determinant alternates from absolute value one. Again the width is $1/(bf)$ with the same stopping test. Both denominators at least double every two updates, so their product grows by at least four. Independently use $k=\lfloor\sqrt{5S^2}\rfloor$ and endpoints $(S+k)/(2S),(S+k+1)/(2S)$. Fibonacci denominators grow more slowly than the preceding quadratic denominators. Neither calculation concerns a digit recurrence.

### BC-08 · π

Use $\pi=16\arctan(1/5)-4\arctan(1/239)$. Doubling the first angle twice gives tangent $120/119$. Subtracting the second gives tangent one, with the result in the first quadrant since twice the first angle has tangent $5/12<1$ and the subtracted angle is smaller than the first. For each $(C,m)=(16,5),(-4,239)$ start $u_0=C/m$ and update

~~~math
u_n=-u_{n-1}\frac{2n-1}{m^2(2n+1)}.
~~~

After summing terms 0 through $n-1$ add the interval between zero and $u_n$ for each series. Integration of the finite geometric expansion of $1/(1+s^2)$ gives this signed alternating bound. Stop when the sum of the two absolute next terms is at most $2^{-t}$, which follows by $n=t+3$ even from $4\cdot25^{-n}$. Independently use $\pi=4(\arctan(1/2)+\arctan(1/3))$ by tangent addition. Sum $4(-1)^k/((2k+1)m^{2k+1})$ directly for each $m=2,3$ and $0\le k<n=2\lfloor(t+5)/2\rfloor$. The omitted sums are positive and bounded by their first terms, together at most $4\cdot4^{-n}$.

### BC-09 · ln 2

Integrate $2/(1-s^2)$ from zero to $1/3$. Start $u_0=2/3$ and set $u_n=u_{n-1}(2n-1)/(9(2n+1))$. After $n$ terms the positive tail is at most $9u_n/8$ by the ratio bound. Stop when this is at most $2^{-t}$, guaranteed by $u_n\le(2/3)9^{-n}$. Independently integrate $1/(1-s)$ to $1/2$, summing $1/(k2^k)$ for $1\le k\le t$. The remainder lies between zero and $1/((t+1)2^t)$. The faster geometric ratio reduces the number of terms, without a claim about the location of hits beyond the residue calculation.

### BC-16 · e

Start $(a,b)=(1,1)$. At step $n$ replace it by $(na+1,nb)$, giving the exponential sum through $1/n!$ with denominator $n!$. The positive tail is bounded by $2/((n+1)b)$ by comparison with a geometric series. Stop when $(n+1)b\ge2^{t+1}$, sufficient by $n=t+3$ since $(n+1)!\ge2^n$. This error decays faster than any fixed geometric progression.

For a second enclosure set $n=t+1$, $f(s)=s^n(1-s)^n/n!$, $D_k=\binom nk(n+k)!/n!$ for $0\le k\le n$. At zero $f^{(n+k)}(0)=(-1)^k D_k$, and symmetry gives $f^{(r)}(1)=(-1)^r f^{(r)}(0)$. Thus integration by parts gives

~~~math
0<Ae-B=\int_0^1 e^s f(s)\,ds\le\frac{3}{4^n n!},
\qquad
A=\sum_{k=0}^n(-1)^k D_k,\qquad B=(-1)^n\sum_{k=0}^n D_k.
~~~

Here $s(1-s)\le1/4$ and $e<3$ by the factorial series. The bound is below one, so the nonzero integer $B$ rules out $A=0$. Order the endpoints $B/A$ and $(B+3/(4^n n!))/A$ to cover either sign. Their distance is at most $2^{-t}$.

## Bit and trial costs

The machine receives a canonical binary slot, simulates the prefix afresh and writes an ordinary binary base. Count preprocessing, target evaluation, rejections, repair, storage operations and output. A fixed program includes the five approximation algorithms. There is no advice or persistent cache. In a block the dyadic route asks for $t=P+1$ bits of width, the native route $t=2P+8$. At time $i$ the power needs at most $ih+1$ bits, the dyadic numerator at most $P+3$ for these five values, and an unreduced powered numerator at most $P+3+ih$. The residue route stores $R_i$ in at most the bit length of its denominator, with at most $h+1$ further bits before reduction. The precision at time $d$ is indispensable to this particular uniform guard argument.

For explicit sufficient working sizes put $\ell(v)=\lfloor\log_2 v\rfloor+1$ for integers $v>0$. The table gives sufficient storage budgets per integer.

| Operation at step n | Sufficient bits or common denominator |
|---|---|
| Quadratic ratios | Each entry at most $3^{n+1}$, product at most $3^{2n+2}$. Root radicands need at most $2t+3$ bits. |
| Machin sums and next terms | Common denominator $(2n+1)!\,(5\cdot239)^{2n+1}$ |
| Logarithm sums and tail | Common denominator $8(2n+1)!\,3^{2n+1}$ |
| Factorial sum and tail | Common denominator $(n+1)!$ |
| Second π and ln 2 sums | Respectively $(2n+1)!\,6^{2n+1}$ and $(t+1)!\,2^t$ |
| Integral for e | Each $D_k\le2^n(2n)!$, sums at most $(n+1)2^n(2n)!$, followed by multiplication by $4^n n!$ |

For example let $m=2t+13$, $D=(m!)^3\,(2\cdot3\cdot5\cdot239)^{2m}$ and $W=32(\ell(D)+P+hd+g+10)$. All the displayed denominators and the absolute integer sums for the integral are below $D$, including the integral's final scaling. The reduced series partial sums have absolute value below 16. Pairwise addition or comparison uses cross products, and one can reduce after each operation. The common continued-fraction recursions use Euclidean remainders and convergent denominators bounded by the original endpoint denominators, with numerator at most four times denominator for these inputs. These bounds give the stated conservative $W$ bits throughout the block arithmetic, including comparisons after clearing the guard. Thus $W=O(P\log(2P))$. The extra 240-bit audit is charged separately from the algorithms.

For a loose deterministic bit bound, schoolbook operations, long division and at most $O(W)$ Euclidean divisions per reduction cost $O(W^3)$ per rational operation. Even rebuilding factorials costs $O((t+1)^2)$ integer operations per block. Include $O(W)$ continued-fraction steps and modular inversion. For $A$ class visits plus lifts, merge sorting and deduplication cost $O(A\log(2+A)W)$ bit steps. With $U$ unique candidates a sufficient block budget is

~~~math
O\left(((t+1)^2+W+A+Ud)W^3 + A\log(2+A)W\right).
~~~

For the dyadic route take $A=0,U=H/2$. For the guided route $A=O(1+H/j+H/q)$, $U\le H/2$. Both may still scan exponentially many bases in $h$. Sum over $h\le h_*$ for each search and over five searches per stage through the requested slot. The cap need not be computed to run the loops. Through $k$ slots, if $l$ is the largest bit length among the requests, naive membership scans for each candidate filler through $k+1$ cost at most $O(k^3(l+\ell(k+1)))$ additional bit operations. The maximum emitted base is at most the larger of $k+1$ and the maximum block endpoint reached. Writing it takes its full binary length.

| Comparison | What is paid for |
|---|---|
| [GF-667](../../phase93/Applications/README.md) | Uniform **extreme** cap via an arc about time zero, using $q+1$ and a geometric sum in the small-divisor case. Comparable doubly exponential ceiling at fixed width. Here using $q$ or 2 and a translated tent yields a star witness with a $1/N$ loss. |
| [GF-685 B1](../../phase95/Order/README.md#b1-searching-for-a-concentrated-orbit) | Same horizon $2^j$ and six slots per stage for five computable irrationals. The open-box dovetail gives no common candidate or bit ceiling from computability alone. |
| [GF-686 §§6–7](../../phase95/Order/Effective/README.md#6-two-different-diagonal-arguments) | The bounded extreme construction uses $2(N-1)$ slots through length $N$ for one source. The separate unary construction searches through $4^N$ using $2N(N-1)+5$ bits under its natural-law case split. Neither those costs nor the present much larger bound give a binary polynomial-time order. |
| [GF-693 G2](../../phase95/Periods/README.md#precision-work-and-observed-costs) | At $j=3$ the least fresh open-box searches for √2 and ln 2 tested 4,760 and 1,071 bases, ending at 4,764 and 1,075 with local precision 189 and 1,784. Here the two outputs agree, but we finish entire blocks, allow reuse and certify a guarded sufficient condition. GF-693's all-denominator estimates resolve exact comparisons that we skip. |

For scale, the uniform ceiling here gives $(h_*,P_*)=(292,885)$ at stage 2 and $(69107,483759)$ at stage 3. The finite run stops far below these ceilings. A short termination argument and a small emitted index do not pay for the search. This implementation already spends at least $d$ coordinate steps on a box acceptance, and asks for precision at least $d$ even in block one. In particular materializing even the first grid at stage $j$ costs $\Omega(2^j)$ bit steps in the dyadic implementation, at a slot of order $j$. This rules out binary polynomial time for that implementation. The first missing implication is a way to find qualifying bases with sufficiently low total bit cost and to schedule them injectively within that cost. Even a polynomial-bit output can have exponential magnitude.

## Finite example and controls

[verify.py](verify.py) runs stages 2 and 3 with a safety cutoff $h\le13$ and no fallback. A failed separation or missing certificate stops the replay. It checks intersection with the independent audit bracket, regenerates the full guarded residue scan to detect omissions, and directly scales both construction brackets and the audit bracket at the selected base. Direct checks on the audit bracket also exclude either **unguarded predicate** at every smaller base. This last statement concerns the two sufficient predicates only.

| Source | Base at length 4 | Base at length 8 | Last H at 8 | P at 8 | Native steps n at 8 | Dyadic candidates at 8 | Guided candidates at 8 | Amplified error upper / true margin lower, millionths |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BC-01 √2 | 10 | 4,764 | 8,192 | 101 | 84 | 8,191 | 2,754 | 7 / 11,074 |
| BC-04 φ | 5 | 2,919 | 4,096 | 94 | 143 | 4,095 | 1,382 | 59 / 32,116 |
| BC-08 π | 7 | 1,795 | 2,048 | 87 | 39 | 2,047 | 751 | 10 / 41,930 |
| BC-09 ln 2 | 9 | 1,075 | 2,048 | 87 | 56 | 2,047 | 712 | 2 / 8,652 |
| BC-16 e | 3 | 2,900 | 4,096 | 94 | 46 | 4,095 | 1,391 | 6 / 17,302 |

The shared prefix is $10,5,7,9,3,2,4764,2919,1795,1075,2900,4$. The largest outputs through the two stages are 10 and 4,764. The π request at length four uses the edge, since $7\pi$ is just below 22. All other requests use the box. At length eight the uniform lower bound is $7/8-1/3=13/24>1/2$.

For example the coarse fraction for π in the last block is $355/113$. The fine one is $139755218526789/44485467702853$. With $b=1795$ the latter's error times $b^7$ is at most $10/10^6$. Every true positive-time sample is at least $41930/10^6$ from the nearer box boundary. Substituting the coarse fraction misses at time two. Across all five, the coarse absolute error times $b^7$ exceeds one, and the coarse orbit first misses the guarded box at times 2, 2, 2, 2 and 5 respectively.

In [expected.txt](expected.txt), $h,P,n$ and both fractions describe the last block. `denBits` is the largest bit length of a reduced native endpoint denominator over the visited blocks. Counts accumulate over complete blocks in that search. At length eight there were 8,138 class visits, 7,004 lifts and 6,990 tests after deduplication within each search, with 17,100 coordinates examined versus 30,585 dyadic coordinates. The count includes the first coordinate just once when testing both predicates. The final columns round $b^d\delta$ up and the directly certified minimum box margin down in millionths, using $w-b^{d-1}\|bx\|$ for an edge. The extra exhaustive audit is outside both search counts.

**Controls at length eight.** Rotate the source list by one while retaining each selected base. Also set

~~~math
y=\frac{\lfloor b^4 x\rfloor}{b^4}+
\sum_{i=5}^8\frac{\lfloor(14-i)b/10\rfloor}{b^i}.
~~~

The verifier certifies the floor and equality of $\lfloor2^{32}y\rfloor$ and $\lfloor2^{32}x\rfloor$. It orders all eight samples with disjoint bounds. For increasing samples $v_1,\ldots,v_8$ the star value is the maximum over $k$ of $k/8-v_k$ and $v_k-(k-1)/8$ by the two sides of each jump. Outward bounds in thousandths follow.

| Original | Original lower | Next source upper | Matched rational upper |
|---|---:|---:|---:|
| √2 | 585 | 253 | 160 |
| φ | 573 | 285 | 225 |
| π | 734 | 349 | 342 |
| ln 2 | 550 | 170 | 225 |
| e | 587 | 128 | 225 |

Thus both controls pass the **instantaneous star** test at $1/2$ in every row. They need not pass an extreme or persistent test. The verifier rejects reversed endpoints, another source's bracket, the coarse fraction used at full precision and a one-unit change to the selected base. It also exercises zero, a negative offset, equality and an unresolved threshold.

### Replay and evidence

Copy the verifier alone to an empty scratch directory for each mode. Capture raw stdout and compare to the transcript. For the optional checks also copy the transcript.

~~~sh
python -I -B verify.py
python -I -B -O verify.py
python -I -B verify.py --check expected.txt
python -I -B -O verify.py --check expected.txt
~~~

On CPython 3.13.13 all four runs returned zero with empty stderr and the same 1,344 LF bytes, SHA-256 `249d943f6ebcc843dc392c6cfbdc92df73d540e7e32aa2609862f24c940b72cc`. In separate scratch mutations both modes rejected a changed transcript byte, reversed quadratic brackets and replacing the fine precision test by the block exponent alone. Self-review at the Phase 96 dispatch base `23ad44dd781d8caf7af8f60f552f241fdf733c00` checked the small-denominator dichotomy, translation, sign, strictness and amplification against the cited paper inputs. The finite checks cover only the stated blocks. Cross-model review is not independent human peer review.

## What the five sources have in common

All five let us buy a certified error bound with a finite, explicitly bounded calculation. The quadratic recursions additionally control denominator size. The factorial tail for e shrinks faster than geometrically, and the logarithm and arctangent formulas have explicit geometric tail bounds. These differences affect how we compute the input. The residue calculation tells us where to look for a first sample. It does not predict a long orbit from a short approximation.

The early trial positions come from choosing bases **after** specifying the sources. Nothing here decides normality, simple normality, nonnormality or any limiting digit distribution in a fixed base. No independence or transcendence inference follows. No stopped Pell or logarithm programme is reopened. The benchmark roster and all statuses are unchanged.
