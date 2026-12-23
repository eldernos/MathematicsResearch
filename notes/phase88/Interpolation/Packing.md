# Exceptional run packing and shrinking binary targets

This calculation isolates the earlier one-exchange budget. The [full comparison](Spread.md) supersedes that spacing for the final results. The [cost review](../../../reviews/phase88/B-cost.md) distinguishes the two tests.

**Paper proof from the Phase 87 exception theorem.** Fix $x=\log(a/b)$ for distinct positive integers $a,b$. Logs without a subscript are natural. For $L=\log N$, take any $T=T(N)\to\infty$ with $T=o(L)$ and set $P=\lceil Ne^{-T}\rceil$. There are at least

~~~math
 c_x\frac{T^{5/4}}{(\log N)(\log T)^{3/4}}-1
~~~

starts $P\le n<N$ with both $\|2^n x\|\ge\theta-2^{-Ne^{-2T}}$ and $\|3\cdot2^n x\|\ge3\theta-1-3\cdot2^{-Ne^{-2T}}$, where $\theta$ is the limit of the finite levels $c_r$ in [Moving](../../phase86/Logarithm/Moving.md). The count diverges, for example, for $T=L^{4/5+\epsilon}$ with $0<\epsilon<1/5$. This also gives visits at the corresponding per-start thresholds. At one fixed approximation quality the leading packing cost is sharp even in a compatible binary orbit. An occupancy saving beyond the improved spacing for logarithms remains open.

## 1. The finite packing inequality

Use the exception theorem of [Frequency §4, (7)](../../phase87/Visits/Frequency.md#4-a-quantitative-exception-theorem-for-ln-2) and its [rational-logarithm extension](../../phase87/Visits/RationalLogs.md#changing-the-centres). For each sufficiently large integer $d\ge2$, there are an integer $m\ge2$ and reals $R,U>1$, independent of the positive integer $D$, such that the set

~~~math
 E_d(D)=\{v\ge U(1+\log D): v\in\mathbb Z,\ \|D2^v x\|\le2^{-v/d}\}
~~~

contains no $m$ indices in increasing order with successive ratios at least $R$. We use this conclusion at a single finite $d,D$, with no uniform onset in an auxiliary interpolation degree. The Phase 87 sizes are $m=O(d^2\log d)$ and $\log R,\log U=O(m\log m)$.

For an integer depth $r\ge0$, put $s=2^r$, $D=2(2^{2s}-1)$, $A=s+\log_2 D$ and $\nu=1+1/d$. Let $1\le P<N$ be integers with $P\ge U(1+\log D)$. Write $H$ for the count of level-$c_r$ hits in $[P,N)$. Set

~~~math
 W=\log(N/P),\quad C=2(r+1)\log(1+1/d+A/P),\quad
 \delta=\log\bigl(\nu+(\nu+A)/P\bigr),\quad
 B=(m-1)(\log R+\delta).
~~~

Then

~~~math
 W\le H/P+C(H+1)+\min(W,B),\qquad
 H+1\ge\frac{W-B+1/P}{C+1/P}.
 \tag{1}
~~~

To prove this, partition into single-position hit intervals and maximal miss intervals, allowing both partial end waits. Apply the run decomposition of [Frequency §2, (2)–(2a)](../../phase87/Visits/Frequency.md#2-exact-averages-and-the-initialized-approximation-problem) to each miss interval separately. A run starts at $v$, has step $u\le s$, and advances through $a_0\ge1$ samples to $e=v+ua_0$. Its clock interval is $[v,e)$, clipped to the miss interval. This counts the unsampled positions at a descent once. The first sample at the next depth starts at the last sample plus the old spacing, and only the final run can overhang the end. All nonempty pieces are disjoint, so these initializations use each start at most once in this count. All approximants have the same multiplier $D$, including those at smaller depths.

Write $A_u=u+\log_2 D$. Call a run small if $e-v<v/d+A_u$, and charge its log length to $\log(1+1/d+A/P)$. There are at most $2(r+1)$ per wait. For every other run set

~~~math
 h=\left\lfloor\frac{e-A_u}{\nu}\right\rfloor\ge v.
~~~

For each integer $z\in[v,h]$, the same numerator from (2a), multiplied by $2^{z-v}$, gives an error at most $2^{z-e+A_u}\le2^{-z/d}$. Thus $z\in E_d(D)$, including nonsampled integers and equality at the cutoff. We have $h\le e-u-1$ since $d<\infty$, $\log_2D>0$ and $e-A_u>0$. In particular $h<N$, since $e-u$ is the last actual sample. Also

~~~math
 e<\nu(h+1)+A_u\le h\exp(\delta).
~~~

Greedily cover $E_d(D)\cap[P,N)$ by intervals $[a,Ra)$, taking the least uncovered point each time. Their number $k$ is at most $m-1$. Enlarge each right endpoint to $Ra\exp(\delta)$. This covers $[z,z+1)$ for every witness $z$ because $\exp(\delta)>1+1/P$, and covers $[h,e)$ from the interval containing $h$. The disjoint charged pieces of all large runs therefore have combined log length at most $k(\log R+\delta)$. One can instead use the last witness in each greedy interval, say $b_i$, and bound the total by $\sum_{i=1}^k\log((\nu(b_i+1)+A)/a_i)$. This retains the actual spans when they are known. Each hit unit costs at most $1/P$. Adding the charges gives (1), including $H=0$.

When $P\ge dA$, $C\le4(r+1)/d$ and $\delta\le\log(1+2/d+\nu/P)$. In particular (1) separates the occupied length cost $(m-1)\log R+O(m/d)$ from the cutoff. With $P_0=\lceil\max(U(1+\log D),dA)\rceil$, a count starting below $P_0$ pays at most $\log P_0$ for the discarded positive clock, and

~~~math
 \log P_0\le\log 2+\max\{\log U+\log(1+\log D),\ \log d+\log A\}.
~~~

For instance, at $r=3$, any prefix of consecutive positive hit gaps obeys

~~~math
 \sum_j\bigl(\log(n_{j+1}/n_j)-17/d\bigr)_+
 \le\log P_0+(m-1)(\log R+\delta(P_0)).
~~~

Here the finite window ends at the last hit endpoint, all clock below $P_0$ incurs a single charge, and each cropped gap has at most eight small runs and one hit unit. If the last endpoint is at or below $P_0$, the earlier clock charge alone suffices. A positive part can only consume the early clock or large-run charges of its own gap. Thus the cost for a fixed depth is $O(1+\log U+\log d+m(\log R+1/d))$, and $U$ need not be paid at all on a window beginning beyond the cutoff. Refining the expansion factor from 4 to $\exp(\delta)$ leaves an additive allowance $O(m/d)$ above $(m-1)\log R$.

## 2. Moving the start and the target together

The finite inequalities $1+\log D<4s$ and $A<4s$ hold for every dyadic $s\ge1$ by $\log_2D<2s+1$. Thus $s\le S=P/(4\max(U,d))$ suffices for both $P\ge U(1+\log D)$ and $P\ge dA$. A requested tolerance $2^{-Q}$ with $Q>0$ is admissible if the least dyadic $s\ge\max(1,Q/2)$ fits below $S$. The product formula gives $0<\theta-c_r<2^{-2s}\le2^{-Q}$. For an explicit largest-depth choice when $S\ge1$, $s=2^{\lfloor\log_2 S\rfloor}$ has $S/2<s\le S$ and grants tolerance at most $2^{-S}$. These bounds refer to the actual rounded depth.

For $P=\lceil Ne^{-T}\rceil$, eventually $P<N$ and

~~~math
 0\le T-W<e^T/N.
~~~

Fix a sufficiently small constant $0<\lambda\le1$ and choose $d=\lfloor\lambda T^{1/4}/(\log T)^{3/4}\rfloor$. The unrounded quantity tends to infinity, so eventually $d$ is at least half of it and exceeds the single $x$-dependent onset of the exception theorem. The Phase 87 sizes give $m\log m=O(\sqrt{T\log T})$ and $\log\max(U,d)=O(\sqrt{T\log T})=o(T)$. Consequently $S>Ne^{-2T}$ eventually, because $P\ge Ne^{-T}$. For the advertised tolerance one may explicitly take

~~~math
 r=\lfloor\log_2(Ne^{-2T})\rfloor,\qquad Ne^{-2T}/2<2^r\le Ne^{-2T}.
~~~

The argument of the floor tends to infinity, so $r\ge0$, $s\le S$ and $r+1\le1+L/\log 2$. This choice gives $2^{-2s}<2^{-Ne^{-2T}}$. The largest-depth choice instead gives precision exponent $S\ge Ne^{-T-C_x\sqrt{T\log T}}$ for a fixed $C_x>0$ and all sufficiently large $N$.

For these choices $P\ge d$. Using $\delta\le\log(1+2/d+\nu/P)$ and the old size bounds, there is a fixed $K_x$ with $B\le K_x d^4(\log d)^3\le K_x\lambda^4 T$. Choose $K_x\lambda^4\le1/4$. Eventually $W\ge3T/4$ and $C+1/P\le5(r+1)/d$, whence

~~~math
 H+1\ge\frac{Td}{10(r+1)}
 \gg_x \frac{T^{5/4}}{(r+1)(\log T)^{3/4}}.
~~~

The same proof covers every admissible depth for that $P,d$. The choice $T=L^{4/5+\epsilon}$ gives a count $\gg_x L^{5\epsilon/4}/(\log L)^{3/4}$, with the loss of one absorbed. It suffices more generally that $T^{5/4}/(L(\log T)^{3/4})\to\infty$. For example $T=L^{4/5}(\log L)^{3/5}\omega(L)$ works for every positive $\omega\to\infty$ with $T=o(L)$. At $T=L^{4/5}$ the displayed lower bound for $H+1$ tends to zero at maximal depth. The small-run cost per wait scales as $(r+1)/d$ with $r+1\asymp L$. The choice of $d$ keeps the leading exceptional cost $m\log R$ within the clock budget of order $T$. A smaller exceptional budget would allow a larger $d$, and a count of fewer short runs at large depth would reduce the cost per wait. The endpoint with precision exponent a fixed positive multiple of $N$ remains open.

For substitution, suppose improved parameters give $m(\log R+1/d)=O(d^p(\log d)^q)$ with $p>0$. Choosing $d=\lfloor\lambda T^{1/p}(\log T)^{-q/p}\rfloor$ with fixed small $\lambda$ gives $B\le T/4$ once $P\ge dA$. If the new $\log U$ is $o(T)$ along this choice, the same shrinking schedule gives $H+1\gg_x T^{1+1/p}(\log T)^{-q/p}/(r+1)$. More generally the exact cap $P/(4\max(U,d))$ can be applied without an $o(T)$ hypothesis, allowing the change in $U$ to affect the admissible depth directly.

For high depths $c_r>1/3$. When $\|2^n x\|\in[c_r,1/2]$, the tripled distance equals $3\|2^n x\|-1$, so the two lower thresholds hold at the same starts. This is also a per-start result for $T(N)=(\log N)^\alpha$, $4/5<\alpha<1$, with tolerance $2^{-n\exp(-2(\log n)^\alpha)}$. The precision exponent $t\exp(-2(\log t)^\alpha)$ is increasing eventually since the derivative of its log with respect to $\log t$ is $1-2\alpha(\log t)^{\alpha-1}>0$. At every selected $n<N$ the per-start tolerance is therefore at least the uniform tolerance at $N$. The same reasoning applies to any eventually nonincreasing tolerance with the finite admissibility bound. Equality with or overshoot of a lower threshold counts as a hit.

## 3. A compatible orbit that fills the cover

Fix one $d\ge2$, one $R>1$ and $k=m-1>0$. At depth zero $D=6$, $s=1$, $c_0=1/3$. Start from binary filler $001001\cdots$. In each of $k$ disjoint blocks replace the digits at positions $a_i+1$ through $b_i$ by zeros, counting fractional digits from one. Take

~~~math
 b_i=\lceil R(a_i-5)\rceil-1.
~~~

Take $a_1>P+8$, $P$ as large as desired with $2^{-P/d}<1/32$, and choose subsequent $a_i>b_{i-1}+8$. The starts can all tend to infinity with $d,R,k$ fixed. Work first with the eventual periodic filler. When $v\ge P$ has its next six digits untouched, its fractional part differs from a rotation of $1/7$ by at most $2^{-6}$. Hence $\|6\cdot 2^v x\|\ge1/7-6/64>1/32$. All exceptions at and above $P$ are contained in the $k$ intervals $[a_i-5,b_i)\subset[a_i-5,R(a_i-5))$, each of ratio strictly below $R$. An $R$-separated tuple in this range has length at most $k$.

With the starts sufficiently large, $[a_i,b_i-1)$ consists of misses on the left branch since each corresponding tail starts with at least two zeros. Apply the decomposition to the surrounding maximal miss stretch on a window containing all blocks, beginning at $P$ and ending at least nine positions after the final $b_i$. At depth zero a miss stretch has only the initial left run followed by at most a terminal right sample. Thus the entire displayed piece lies in one left run. The positions $a_i-8,a_i-7,a_i-6$ all have six unchanged digits and include the rotation $4/7$, whose distance is $3/7$ before an error at most $1/64$. This gives a nearby hit, so the run starts at $v\le a_i$ and $v\ge a_i-7$. In the positions $b_i,b_i+1,b_i+2$ a hit follows by the same six-digit test. For large $a_i$, $b_i-1-a_i\ge a_i/d+1+\log_2 6$ if $R>1+1/d$. This makes each such run large. Its approximant uses the actual binary prefix at $v$ and the branch centre zero. At a positive tail below $1/4$ this gives $P_v=6\lfloor2^v x\rfloor$. A tail above $3/4$ instead gives $P_v=6\lceil2^v x\rceil$. These are the actual signed initializations for one orbit.

The occupied length is at least $\sum_i\log((b_i-1)/a_i)\to k\log R$. Thus for $R>1+1/d$, no universal replacement of the leading term by $o(m\log R)$, or even by a uniformly smaller fixed fraction of $(m-1)\log R$, follows from a fixed-quality separation bound plus the return decomposition and numerator compatibility. An irrational variant ends the final periodic filler on a word boundary far beyond the last block and follows it by words **001** and **0001**, choosing the longer word exactly at word indices that are powers of two. The gap sequence between ones is then nonperiodic. In the unchanged-to-new transition and in the new tail, the ones are separated by two or three zeros. At every such shift the initial bits put the fractional part in one of $[17/32,5/8]$, $[1/4,5/16]$, $[1/8,5/32]$ or $[1/16,5/64]$, according to the first one position. The distance to the grid $\frac16\mathbb Z$ is at least $1/96$, so no new exceptions arise. The six-bit argument still applies near the edited blocks. This construction varies the number with the parameters. Its conclusion concerns one quality and multiplier at a time.

A first test for a stronger bound is to impose the separation conclusions at two qualities with the same multiplier on this model. The long zero strings also supply witnesses at stronger approximation qualities, so the model at one quality leaves room for a bound that uses more of the exception theorem.

## 4. What ordinary approximation and adjacent comparisons miss

For $\kappa=\sum_{j\ge0}2^{-2^j}$, if $M$ is the least power of two strictly greater than $n$, the fractional part at $n$ is $2^{n-M}$ plus a positive tail less than $2^{n+1-2M}$. For each fixed $c\in(1/3,1/2)$, eventually the only visits are $n=M-1$, one per power of two. This gives order $\log N$ overall and order at most $T+1$ on the late window. Nevertheless $2\kappa$ has partial quotients at most two, hence $\|q\kappa\|\ge1/(8q)$ by the standard bounded-partial-quotient inequality and $\|2q\kappa\|\le2\|q\kappa\|$. So an ordinary measure even with exponent two cannot recover the general fixed-level count or the exceptional occupation estimate. Indeed at $v=M$ the truncation error gives $\|D2^v\kappa\|<2D2^{-v}$ for fixed $D$. For $d>1$ these exceptions contain arbitrarily long finite $R$-separated tuples beyond any cutoff. This control does not bound the moving-target count from above by less than the theorem in §2. [Shallit, Theorem 11 and example, p. 8](https://cs.uwaterloo.ca/~shallit/Papers/scf.pdf#page=8)

For initialized run numerators, write $e_v=D2^v x-P_v$. Two starts $v,w=v+h$ give exactly $P_w-2^hP_v=2^h e_v-e_w$. The bound from (2a) is

~~~math
 |P_w-2^hP_v|\le D(2^{h-b+u}+2^{-b'+u'}),
~~~

where $b,b'$ are the advances and $u,u'$ the spacings. For nonoverlapping untrimmed runs $h\ge b$, so the first term alone is at least $D2^u$. If the first run ended with clipping before the next start then $h\ge b-u+1$, since the last actual sample is at $v+b-u$. The first term is still at least $2D$. The sparse truncations of $\kappa$ at $v=M,w=2M$ have $P_w-2^vP_v=D$ exactly. In the block model compatible numerators can repeat the same approximating rational across many witness starts.

For the binary and ternary Taylor histories of $x=\ln 2$, the rational shift $\lambda_J=2^{-J}\lfloor2^J(\kappa-x)\rfloor$ changes just the initial value in both histories. The signed error against a sparse truncation differs from the corresponding sparse error by less than $D2^{v-J}$ at every $v\le J/3$. Every update and adjacent cancellation from [Frequency §6](../../phase87/Visits/Frequency.md#6-two-arithmetic-controls-on-the-actual-sequence) survives. Any all-denominator inequality $|x-p/q|\ge c q^{-\mu}$ survives a rational shift of denominator $2^J$ with constant $c2^{-J\mu}$ and the corresponding eventual onset if needed. Taking $J$ large gives arbitrary finite ranges of sparse behaviour. The shifted histories lack the unshifted exponential identity used in the determinant. This is a control on finite-range arguments using only the updates and ordinary approximation, with constants and onset that can depend on the shift.

## 5. Finite replay

The [checker](packing.py) exercises the witness floor, including equality and the first excluded integer, and the effect of rounding across a dyadic precision boundary. Its binary fixture uses $d=2$, $R=3$, $D=6$, $P=12$ and zero blocks initialized at 240 and 900. Exact orbit phases check both large runs, witness propagation and the two-element separation limit. The product of occupied clock ratios exceeds 8, against a cover ratio product of 9. These are finite controls on the formulas and the orbit model. The proof of the logarithm count uses (1) and the Phase 87 exception theorem.

From the directory containing the checker and [expected output](packing_expected.txt), compare bytes in both modes.

~~~sh
python3 -I -B packing.py > ordinary.txt
python3 -I -B -O packing.py > optimized.txt
cmp packing_expected.txt ordinary.txt
cmp packing_expected.txt optimized.txt
sha256sum packing.py packing_expected.txt ordinary.txt optimized.txt
~~~

Both runs passed in an isolated temporary directory on Hail with Python 3.14.4. The checker SHA-256 was `1eef2e8df4dc885472ea130a3b0462f7193dd888d9436a9c0a56a9787f1a41fb`. The expected, ordinary and optimized output files shared SHA-256 `bdc60a7be7a343939f8e361223502639edd84048f2c4f7e0773f048a65b08061`.

Cross-model review is not independent human peer review.
