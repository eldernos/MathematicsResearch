# Initialized cells for binary ln 2 and signed BBP π

**Paper proof.** One rational Taylor start can suppress every buffered joint hit through a consecutive segment extending beyond the first Phase 101 window. Suppression by keeping the total near an integer throughout **both** windows has an exact test on the incoming phase. It requires an exponentially small distance for a specific multiple of ln 2. This test is sensitive to the join and gives no lower bound for the sparse prime grid. A separate support calculation shows that a termwise error budget needs linearly many original logarithm rays to certify even a fixed positive fraction of the starts.

**Open.** The initialized lower bound on buffered hits for ln 2 and π remains missing. The calculations below give no improvement to [CC-90](../../phase88/Radices/SharedFibre.md).

## Literal heads and the common remainder

Put $T^nx=\{2^nx\}$, and use terminating expansions, with the first fractional digit at position 1. Fix two disjoint rays $U,V$ and let $W=x-U-V$ be the complementary subsum of the **same** series. A hit means that the three shifted fractional parts all lie in $J=[1/32,7/32]$, or all lie in its reflection $1-J$. For each coordinate work on the unwrapped real line. A closed enclosure contained in one integer translate of $J$ certifies the positive cell in that coordinate. Use the translates of $1-J$ for the reflected cell. The three translating integers can differ. This test includes all cell endpoints and requires no independence, including between the three errors.

For the logarithm, use the least-unused rays $r_i p_i^j$, $j\ge0$, in their original order. For an index set $C$ (one ray, or the complement of both), put $L_0=1$, $L_n=\operatorname{lcm}(1,\ldots,n)$ for $n\ge1$, and write

~~~math
A_C(n)=\sum_{1\le m\le n,\ m\in C}(L_n/m)2^{n-m},\qquad
F_C(n)=A_C(n)/L_n,\qquad
F_C(n+1)=2F_C(n)+\mathbf1_{n+1\in C}/(n+1).
~~~

In particular $F_C(0)=0$. At a window beginning at $a$, the incoming state is $A_C(a)/L_a$, computed with the same coefficients through $a$. At each $n$ in the window the head is $2^{n-a}F_C(a)$ plus the insertions with $a<m\le n$. For any common cutoff $h\ge n$, use

~~~math
2^n\sum_{m\le h,\ m\in C}\frac{2^{-m}}m
\le 2^n x_C <
2^n\sum_{m\le h,\ m\in C}\frac{2^{-m}}m+\frac{2^{n-h}}{h+1}.
~~~

The missing terms are positive. The exact tails for $U,V,W$ add to the one total tail, so the outgoing remainder is the complementary sum with its own selected tail. The endpoints above can be used as a closed enclosure. This applies throughout the two growing windows $[a,2a)$ and $[2a,4a)$ with $a=M^2/2$ for dyadic $M\ge4$, including the prime-grid cuts in those windows. Each window may use its own common cutoff at or beyond its right edge. [Initialized Taylor ledger](../../phase90/Logarithms/README.md) · [Filtered remainder and integer restoration](../../phase58/w1-b1-log-filter-sol.md)

For BBP let $c_1=4,c_4=-2,c_5=-1,c_6=-1$, where subscripts are residue classes modulo 8. A slot $(j,d)$, $d\in\{1,4,5,6\}$, has denominator $8j+d$, coefficient $c_d/(8j+d)$ and binary insertion time $4j$. On a ray of initial point $r\equiv d\pmod 8$ and prime $p\equiv1\pmod8$, this time is $(rp^i-d)/2$ at term $i\ge0$. At binary start $n=4q+s$ with $0\le s<4$, put $D_q=\operatorname{lcm}_{j\le q,d}(8j+d)$ and use the literal integer numerator

~~~math
B_C(n)=\sum_{0\le j\le q,\ (j,d)\in C}
       c_d\frac{D_q}{8j+d}\,2^{4(q-j)+s}.
~~~

Here $C$ is a set of slots and the sum ranges over all four allowed residues. The quotient $B_C(n)/D_q$ is the shifted head. The raw lattice clears each signed slot separately, including the even denominators. Initialize before row 0 with no terms. At $n=0$ insert exactly the selected row-0 coefficients. At the next binary step double, and add the new selected row only when $s=3$. Thus the incoming state at $4q+s$ includes row $q$ and has scale $2^s$ relative to the hexadecimal head. Dropping this factor changes the cell being tested.

For a common cutoff $t\ge q$, evaluate the signed slots through $t$ at the **same** shift $n$. If $P_C$ and $N_C$ are the sums of the absolute numerators over the positive and negative residue classes allowed in $C$, the omitted signed tail is bracketed by

~~~math
\left[-\frac{N_C 2^{n-4t}}{15(8(t+1)+1)},
       \frac{P_C 2^{n-4t}}{15(8(t+1)+1)}\right].
~~~

Indeed, every omitted denominator is at least $8(t+1)+1$ and the hexadecimal geometric sum from the following row equals $1/15$ after scaling at row $t$. Each side can use the bound 4 for its numerator sum. The bounds apply throughout, for example, $4Q\le n<8Q$ with all four offsets and $t\ge2Q$. Use the signed interval for the complement even when the total tail is positive. For the **whole** BBP row the coefficient equals

~~~math
\frac{6}{(8j+1)(8j+4)}+
\frac{4}{(8j+1)(8j+5)}+
\frac{5}{(8j+1)(8j+6)}.
~~~

It lies between zero and $15/(64j^2)$ for $j\ge1$. Through the current row $q$ this gives whole-series shifted error strictly between 0 and $2^s/[64(q+1)^2]$. The smaller whole-series error uses within-row cancellation. It need not bound a tail after filtering. In either series, one alternative check encloses the absolute total by a different identity and subtracts the two ray enclosures at the same start. See the [signed BBP and Machin comparison](../../phase61/w1-c-pi-machin-sol.md#1-conventions-and-inputs).

## Signed threshold on the logarithm grid

Let $M=2^s$, $s\ge2$, and use $n=pj$ for primes $M\le p<2M$ and $M/2\le j<M$. No cut repeats because a different prime in the interval would divide $j$. Cuts at successive scales occupy disjoint windows $[M^2/2,2M^2)$. For any number of pairs fixed in advance at a scale, let $B_M$ be the number of **certified** hits on the grid, divided by the number of pairs. In particular each cut contributes at most one. A hit forces $\|2^nx\|\ge3/32$ because the sum lies in $[3/32,21/32]$ or its reflection. Its first four following bits cannot all agree. Charge the hit to the first change among them. Each change receives weight at most three across **all** scales. At horizon $N$ discard starts with $n+4>N$, costing at most three starts in total. For $2\cdot4^S\le N$ this gives

~~~math
3 V_x(N)\ge \sum_{s=2}^S B_{2^s}-3.
~~~

An estimate $B_{2^s}\ge c s$ on a positive lower fraction of indices $s\le S$ would give order $(\log N)^2$ at all large horizons. This would improve CC-90. The bound on the whole Taylor tail costs less than one per scale **in summed circle distance**, since each cut is at least $M^2/2$ and there are at most $M^2/2$ of them. A hit count still needs clearance from the cell boundaries. The [four-square transfer](Coverage.md) uses uniformity of the selected ray coordinates to find hits **given** a change. The [sparse coverage estimate](../Components/SparseCoverage.md) also conditions the guarantee on a change. On a collapse subsequence the limiting relation $W=-U-V$ holds modulo one, and a joint hit is impossible on that graph even though each proper projection of the triple is uniform. Using an independent remainder here would supply the desired conclusion as an assumption.

The true whole Taylor head at $n=pj$ satisfies $pF(n)\equiv F(j)\pmod p$ in the ring of rationals integral at $p$. Terms with $p\nmid m$ vanish after the multiplication and reduction. The rest reduce to $\sum_{\ell\le j}2^{j-\ell}/\ell$ since $j<p$ and $2^p\equiv2\pmod p$. This tests denominator survival. The lifted numerator's distance from a cell boundary is a separate calculation. A first-frequency deficit again requires the signed real lift, as in the [Phase 103 screen](../../phase103/Transfer/README.md).

### The join and one rational start

At each of the two left endpoints $b=a,2a$, let $Q_b$ be $L_b$ with all powers of the sampled primes removed. The [Phase 101 reset](../../phase101/LogGrid/README.md) adds $d_b/Q_b$ to the entering head and propagates it by doubling until $2b$. The same perturbation shifts the total if the Taylor tail is retained and the perturbed remainder is formed by subtracting the original rays. The head lattice and tested congruences survive because $Q_b$ divides $L_b$ and is prime to every sampled prime. Rounding $-Q_b2^b\ln 2$ makes the translated total's distance at most $2^{n-b}/(2Q_b)$ throughout that packet. The distance sum of the perturbed heads is bounded by $2^b/(2Q_b)+1$ per packet, including the omitted Taylor tail. The prime number theorem in Chebyshev form gives $\log Q_b=b+o(b)$, since the removed factor has logarithm at most $2M\log b=o(b)$. In particular the two resets defeat the buffered hit count for all sufficiently large $M$. Their entering states are chosen separately.

For a single free start in $Q_a^{-1}\mathbb Z$ there is an exact consecutive-block criterion. Set $y=2^a\ln 2$, $Q=Q_a$ and fix $0<\delta<1/3$. With $L\ge1$,

~~~math
\exists d\in\mathbb Z\quad \max_{0\le i<L}\|2^i(y+d/Q)\|\le\delta
\quad\Longleftrightarrow\quad
\|Qy\|\le\delta Q2^{1-L}.
~~~

For the forward implication, take the signed nearest-integer errors $e_i$. The difference $2e_i-e_{i+1}$ is integral and has magnitude at most $3\delta<1$. Hence $e_i=2^ie_0$, forcing $|e_0|\le\delta2^{1-L}$. Over all $d$, the smallest initial distance is exactly $\|Qy\|/Q$. Choosing this closest translate proves the reverse implication. On any successful block, the total distance sum is exactly $(2^L-1)|e_0|$.

For fixed $\delta<3/32$, a single start therefore suppresses all buffered hits for at least $1+\lfloor\log_2(2\delta Q)\rfloor$ consecutive cuts for large $M$. This is $(1/\log 2+o(1))a$ cuts, extending past the join at $2a$. The clean full-block condition for the same strategy over $3a$ cuts is exactly

~~~math
\|Q_a 2^a \ln 2\|\le\delta Q_a2^{1-3a}.
~~~

The right side is exponentially small in $a$. This is a necessary condition for **consecutive near-integer suppression** at tolerance $\delta$ and sufficient to exclude all hits there. Other ways of missing the buffered cell are possible. The prime grid is sparse, and over a gap $g$ the error comparison is integral with bound $(2^g+1)\delta$, which can exceed one. Neither the consecutive estimate nor its finite failure below gives a lower bound on sparse-grid hits with one rational start. With the literal zero initialization there is no free $d$ to choose. This is the first unsupported estimate in the signed route.

### What a coefficient control changes

Reweighting every slot of a ray by its positive dyadic weight changes the head numerators, the forward increments at its insertions, and the complementary tails. For Taylor the correction to an increment at $m$ on ray $i$ is $(w_i-1)/m$. For BBP the slot correction is $(w_i-1)c_d/(8j+d)$. The [sparse coefficient control](Schedule.md) can use only positive BBP slots, so its first changed row has exactly one changed slot and a nonzero aggregate increment correction. The original normalization $m c_m=1$ in Taylor, and $(8j+d)c_{j,d}=c_d$ slotwise in BBP, forces weights one. Here $c_m,c_{j,d}$ denote the actual rational coefficients without the powers of two. Constancy of the normalized coefficients along each ray also forces weights one if initialized with the literal first coefficient on every ray. The control satisfies constancy along a ray at its own first normalized value. A dyadic control total is eventually zero on the circle, and its joint cell visits then cease even if its protected rays are unchanged.

## A mean-error budget for growing support

Let $X$ be the sum of any finite set of original ln 2 rays, and let $r$ be the least omitted Taylor index. By positivity,

~~~math
2^{-r}/r\le R=\ln 2-X<2^{1-r}/r.
~~~

For the first $N$ starts the termwise estimate for the circle error is $\min(1/2,2^nR)$. Put $m=\min(N,\max(0,\lceil\log_2(1/(2R))\rceil))$. The unsaturated terms sum to less than one, by the geometric series, and the other $N-m$ terms equal $1/2$. Thus the **mean of the majorant** differs from $(N-m)/(2N)$ by less than $1/N$, with $m$ equal to $r+\log_2 r+O(1)$ clipped to $[0,N]$. At any fixed tolerance $0<\epsilon<1/2$ the majorant certifies precisely the integer starts with $2^nR\le\epsilon$. Their count is $r+\log_2r+O_\epsilon(1)$ clipped to $[0,N]$. These are estimates for the termwise budget. The actual circle distances can wrap and be smaller.

Consequently certifying a fixed fraction $\alpha>0$ by this budget requires including every Taylor index through $\alpha N-O_{\epsilon}(\log N)$. This requires at least $\alpha N-O_{\epsilon}(\sqrt N\log N)$ distinct rays. Indeed, up to index $H$ every noninitial index $r_i p_i^j\le H$ has $r_i<\sqrt H$ and $1\le j\le\log_2 H$. This counting also shows that a cap of $O(\sqrt{\log N})$ rays, as afforded by restricting to the prime range in the [growing comparison](../Components/Growing.md), gives $r=O(\sqrt{\log N}+1)$. Its certified coverage is $O_\epsilon(\sqrt{\log N}+1)$, and the mean majorant tends to $1/2$. Allowing indices to be modeled by adaptive subsets of that same cap cannot decrease this majorant below the one obtained by modeling every available ray.

For modeled pieces covering $G$ starts with model extreme discrepancy at most $d$, and at most $E$ excessive circle errors there, the [Phase 18 finite transfer](../../phase18/summation.md#finite-and-dynamic-transfer) gives

~~~math
D_N(x)\le (N-G)/N+(d+2\epsilon)G/N+E/N.
~~~

The uncovered positions make the estimate trivial in the small-support range, even allowing unfinished pieces. In the large-support range certified by the termwise budget, every positive Taylor index below $r$ is inserted. The proof by long intervals between insertions supplies no local orbit discrepancy there. By contrast, the [Phase 18 normal positive sum](../../phase18/summation.md#a-normal-positive-sum-on-infinitely-many-denominator-primes) has insertions at $2^{(p^j)^2}$, $O(\sqrt{\log N})$ insertion times near the horizon in total and reduced model denominators $N^{o(1)}$. Removing the terminal $O(\log N)$ starts of each piece and paying for the unfinished periods leaves an $o(N)$ error. A surviving 3-power gives uniform grid discrepancy $O((\log N)^{-1/2})$. The same small prime range thus buys both small circular error and coverage in that example.

The literal row-by-row heads give a different comparison. For ln 2 the sum of their circle errors is at most $\sum_{n<N}1/(n+1)$. For the whole BBP head the corresponding sum is bounded since all four offsets have error $O((q+1)^{-2})$. These are mean error estimates for **varying initialized heads**. The finite transfer still needs a discrepancy or cell count for the models. For the logarithm no long free orbit pieces remain, and for BBP the whole head inserts every fourth binary step. Off-diagonal estimates for a few rays leave the diagonal character exactly $e(h2^nx)$ and its average unestimated. The missing estimate here is a useful actual circle-error bound to a model already controlled on enough of the prefix, or a direct count for the initialized head sequence.

## Exact finite replay

**Finite certificate.** The [checker](initialized.py) uses integers and exact fractions and reproduces [the retained output](initialized.txt). It checks lcm numerators against replay from the initial state. Taylor and atanh enclosures both place the third ln 2 pair and its complement in $J$ at start 5. The third pair starts at indices 6 and 7, whose first terms scaled at start 5 are $1/12$ and $1/28$. Freezing the total to $11/16$ preserves the first four bits and removes this hit with the same pair. This fixture recomputes the remainder by subtraction.

For π, the fourth pair starts at signed slots 13 and 14. At shift 5 their shifted heads are $-2/13$ and $-1/7$. Signed BBP with a common cutoff and Machin with independent alternating enclosures both place the triple in the reflected cell. The three other offsets of that row miss. Reversing both selected signs, with the absolute total fixed and the remainder recomputed, also misses.

For $M=4$ the four grid cuts are $10,14,15,21$. The independent reset grids with denominators 24 and 20592 preserve the sampled congruences and break the join. The same two independent logarithm enclosures give

~~~math
(3/32)\cdot24/8<\|24\cdot2^8\ln 2\|<(3/32)\cdot24/4.
~~~

Thus one start can keep the translated total within $3/32$ for three consecutive cuts from 8 and none can do so for four. The closest start gives an explicit three-cut witness. This is a finite comparison of consecutive suppression and the four sampled congruences.

The two replay commands are `python3 -I -B initialized.py` and `python3 -I -B -O initialized.py`. Both exited successfully under Python 3.14.4 with empty stderr and byte-identical stdout. They check the specified finite cases. Cross-model review is not independent human peer review.
