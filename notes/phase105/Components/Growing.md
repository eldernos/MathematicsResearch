# A growing collection on the original rays

**Paper proof.** Here is an effective range for the off-diagonal comparison. It uses the heights of the actual initial points and primes, without a uniformity assumption in the fixed-support estimate. The powers are deliberately small. Write log for natural logarithm. Use either original partition in increasing order of its fresh primes, with $p_i>r_i$ and $j=0$ included. In the BBP case retain the signed coefficients. Let $P=(\log N)^{1/2}$ and take
$K=\lfloor\#\{i:p_i\le P\}/2\rfloor$.
Equivalently the test for any desired K is $N\ge\exp(p_{2K}^2)$, subject to an absolute large-N cutoff. In particular K tends to infinity without choosing any qualitative convergence onsets. This section uses only kinematic bounds on the rays. It places **no** restriction on the real total x in recomputing the remainders.

## Four coordinates at a time

For all distinct axes chosen among the first $2K$, from one to four in number, and nonzero integer multipliers of absolute value at most $4\log N$, the binary character average of their linear combination is $O(N^{-\gamma})$ with $\gamma=2^{-50}$. The same holds if each axis is first multiplied by a positive rational of height at most a fixed power of $\log N$ **provided** all denominator primes are at most P. The onset and implied constant may then depend on that power. Numerator primes need no support restriction. They can lower a pole only through a cleared integer of polylogarithmic size. In particular the [dyadic control](../Arithmetic/Schedule.md) on the very same rays satisfies this estimate with its own true total. Indeed $i\le r_i<p_i\le P$, so polynomial height in i gives polylogarithmic height here, and only two occurs below the fraction bar. This observation applies to the higher moments as well.

For BBP use the binary insertion position $(rp^j-a)/2$ and coefficient $c/(rp^j)$ where $c=4,-2,-1,-1$. For the logarithm use position $rp^j$ and $c=1$. Discard starts below $\sqrt N$, then use full blocks of length $T=\lfloor\sqrt N\rfloor$. Discard the last partial block and each block containing any insertion. There are $O(\log N)$ such blocks even counting all four axes. Within a remaining block the inserted part evolves by doubling. Each shifted uninserted term has denominator factor $rp^j\gg\sqrt N$ and a geometric position discount, so the total error in the character is $O(N^{-1/2}(\log N)^{O(1)})$ at each start. This estimate uses distinct positions within each axis, even if different axes insert simultaneously.

At the first start n of this block, clear the fixed rational coefficients of the powers $p_i^{-j}$ by a common integer of polylogarithmic size supported below P. This includes the initial $r_i$, and optionally the weight denominators. The resulting integers are nonzero of polylogarithmic size. The last inserted index on every selected axis satisfies
$p_i^j\gg n/(r_i p_i)$ and $p_i^j\ll N$.
Its pole at $p_i$ loses at most the valuation of the cleared integer, since the earlier terms have strictly smaller pole depth and the other cleared axes are integral there. Undoing the clearing cannot reduce a denominator. Thus the original reduced denominator is at least $N^{1/2}/(\log N)^{O(1)}$ and at most $N^5$ eventually. Its even part is polylogarithmic. Discard the first $\lceil(\log N)^2\rceil$ entries per block to remove that part. The new odd denominator q is still above $N^{1/3}$. All its primes are at most P. The **sum of distinct prime divisors** of the optional weight denominators is $o(\log N)$ uniformly since an integer at most $(\log N)^C$ has at most $O_C(\log\log N)$ distinct factors, here at most P each. The same reasoning for $r_i$ and the four axis primes gives
$\sum_{p\mid q}p=O(\sqrt{\log N}\log\log N)$.

## Explicit short-orbit estimate

Work throughout with the same remaining block length $T'=T-\lceil(\log N)^2\rceil$. For any odd divisor Q of q and any $h\ge1$,
~~~math
\gcd(Q,2^h-1)\le h\,2^{\sum_{p\mid q}p}\le hN^{1/100}
~~~
eventually. Indeed for $p\mid 2^h-1$ the order divides h and $p-1$. The binomial theorem gives $v_p(2^h-1)=v_p(2^{p-1}-1)+v_p(h)$ by lifting at this order. In particular the period d modulo Q is at least $QN^{-1/100}$.

For $N^{1/8}\le Q\le N^{1/3}$ and a unit numerator, the average over a full period has modulus at most $\sqrt Q/d$. Indeed the additive Fourier sums of the subgroup of size d have squared moduli summing to Qd by orthogonality, and each unit frequency gives the same sum on a coset of d frequencies. An unfinished period costs at most $Q/T'$. The normalized sum is therefore $O(N^{-1/32})$.

For $Q>N^{1/3}$ multiply successive prime factors with multiplicity to obtain $D\mid Q$ between $N^{1/8}$ and $PN^{1/8}$. Let v be the order modulo D, and $R=\lfloor N^{1/32}\rfloor$. Replace the average by the mean of R translates through steps $0,v,\ldots,(R-1)v$. This costs at most $2Rv/T'$. Squaring after this replacement and applying Cauchy–Schwarz in time bounds the squared modulus of the original average by
~~~math
O(Rv/T')+1/R+\max_{0\le a<b<R}\left|\frac1{T'}\sum_{n<T'} e(2^n y_{a,b})\right|,
~~~
where $y_{a,b}$ is the current rational times $2^{av}(2^{(b-a)v}-1)$. The factor lost in the denominator lies between D and $Rv N^{1/100}\le N^{1/5}$ by the gcd bound. Thus the next denominator exceeds $N^{1/8}$ and is at most $Q/N^{1/8}$. At most 40 such steps reach the full-period case. Each square root halves the available exponent. This proves the claimed bound including all discarded starts. The argument quantifies the stride method of [SmoothOrbit](../../../NormalityChecker/SmoothOrbit.lean) in this four-axis regime.

## What the extra uniformity buys

For a disjoint-pair triple frequency $(a,b,c)$ with $\max(|a|,|b|,|c|)\le\log N$ off the diagonal, the correlation between two different pair characters uses at most four axes, with coefficients $\pm(a-c),\pm(b-c)$ after deleting zeros. Thus the joint average over the K pairs and N starts has modulus at most
$(1/K+O(N^{-\gamma}))^{1/2}$
by Cauchy–Schwarz, uniformly in x. The diagonal is the exact empirical character of x. Consequently for any fixed trigonometric polynomial the difference from the fiber average tends to zero along this explicit schedule. Continuous functions follow by uniform approximation. Here the fiber at t is the law of $(u,v,t-u-v)$ for independent uniform u,v.

There is even a box rate. Let $H=\lfloor\log N\rfloor$, and $\eta=H^{-1/2}$. Enlarge or erode each of the three arcs by $\eta$ at each end, including empty or full cases by clipping, and convolve the box indicators with three independent Fejér kernels of order H. Each kernel has mass at most $1/(2H\eta)$ beyond radius $\eta$ by the sine chord bound. Adding or subtracting $3/(2H\eta)$ gives brackets at all points including endpoints. Each fiber coordinate is uniform, so the bracket integrals differ from the desired box mass by $O(\eta+1/(H\eta))$ uniformly. The absolute coefficient sum is $O((1+\log H)^3)$ by the interval coefficient bound $1/(\pi |h|)$ in each coordinate. The error is at most
~~~math
O\left(H^{-1/2}+(1+\log H)^3(K^{-1/2}+N^{-\gamma/2})\right).
~~~
For slow schedules replace H by $\min(\lfloor\log N\rfloor,K)$ and reset $\eta=H^{-1/2}$, so this always tends to zero. This is a bound for averaging over splits. No claim about an individual growing split follows.

## The missing support estimate

For the unweighted logarithm the absolute omitted tail after K initial rays is at least $2^{-r_{K+1}}/r_{K+1}$. In the growing experiment even $r_{K+1}\le P$. Certifying mean circle error by the termwise bound $\min(1/2,2^n\sum_{i>K}|A_i|)$ gives a bound equal to $1/2$ at all but $O(P+\log P)$ starts. Allowing the number modeled to vary up to K does not help this majorant. With a tolerance below $1/2$ it certifies only a vanishing fraction. This is a failure of that bound, not a lower bound for the actual error. The [initialized calculation](../Arithmetic/Initialized.md) quantifies the linear support required for a fixed positive fraction.

For a method using actual circle errors, put $d_j(n)=\|2^n(x-U_j-V_j)\|$. The empirical fraction across j satisfying $d_j(n)<\delta$ can be controlled **without** knowing x. Indeed partition the circle into M equal cells, count the empirical fraction of the pair sums in each at time n, and compare with $1/M$. For fixed M the time mean of the squared difference per cell is at most $1/K+o(1)$ by expanding the square and using the four-axis estimate with fixed continuous brackets, uniformly over pairs. The diagonal terms are bounded by one. Here a pair sum and two disjoint pair sums have uniform one- and two-dimensional reference laws by the character criterion. Summing over M cells and using Cauchy–Schwarz shows that the time mean of the **supremum over all arc centers** of the error for an arc of radius $\delta<1/2$ is at most $2/M+o_M(1)$. Send M to infinity. Thus even on adaptively selected sets of starts, the average fraction of such good pair models differs from $2\delta$ by vanishing absolute error when divided by the full horizon. Similarly the mean distance over pairs tends in time-mean absolute error to $1/4$ by integrating in $\delta$. The normalization by N makes this last adaptive statement vacuous on sets of zero density. See the [higher-moment test](SparseCoverage.md) for thinner windows. This rules out simultaneous high coverage at small tolerance for most disjoint pairs. It cannot rule out one good model, nor replace a pair by a consecutive partial sum.
