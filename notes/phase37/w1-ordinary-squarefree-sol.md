# Ordinary Lambert discrepancy and the critical squarefree carry

Phase 37 Wave I, Tracks B and D. Baseline `2a17ac2`.

Let $E(Q)=\sum_{n\ge1}(Q^n-1)^{-1}$ and $E^*(Q)=\sum_{n\ge1}\mu(n)^2/(Q^n-1)$. Write $D^+(x;2)$ for the upper extreme interval discrepancy of the binary doubling orbit of $x$. The binary source expansions at integer stretch $k\ge1$ are

~~~math
E(2^k)=\sum_{n\ge1}\tau(n)2^{-kn},
\qquad E^*(2^k)=\sum_{n\ge1}2^{\omega(n)-kn}.
~~~

**Paper proof.** The ordinary bounds improve to $D^+(E(4);2)<0.928861$, $D^+(E(8);2)<0.868436$ and $D^+(E(16);2)<0.843470$. At every fixed stretch the two families have raw window counts with arbitrarily high power savings for deviations by a fixed positive fraction of the width. The squarefree Lambert raw count also has standard Gaussian fluctuations on the square-root scale when the prefix length tends to infinity before the window width. At $E^*(2)$ this excludes the all-ones raw component in every joint empirical limit, so the Phase 36 critical carry recovery error is zero. The same result eliminates both constant completed digit components and gives uniform first-moment tightness of the completed gaps at stretch one. At each fixed $k\ge2$ the completed gap first-moment tails and the ordinary and squarefree finite-window carry errors decay faster than every inverse power of the window width. The $0.9$ milestone for $E(4)$, binary simple normality of $E(2)$, $E(4)$ and $E^*(2)$, and the prescribed isolated non-power-of-two pile frequencies remain **Open**. [Exact finite certificate](../../scripts/phase37_ordinary_squarefree_sol.py) · [Phase 36 ordinary discrepancy](../phase36/w2-lambert-stretch-discrepancy-sol.md) · [Phase 36 squarefree seam](../phase36/w1-squarefree-signed-sol.md#2-the-critical-squarefree-carry-seam)

## 1. Raw counts on growing windows at fixed stretch

For the ordinary series let $R_j$ count all uncarried unit bits in column $j$, including multiplicity. For the squarefree Lambert series write $A_j=\#\{n:kn-\omega(n)=j\}$. There is one arrival from **every** source index $n$ in this expansion. Let $B$ denote either row, put $S_W(j)=\sum_{i=1}^W B_{j+i}$ and average over uniform cuts $0\le j<N$, with probability $\mathbb P_N$. The respective mean rates are $\rho=C/k$ and $\rho=1/k$, where $1.339103\le C\le1.339116$ is the ordinary divisor-popcount mean.

For every fixed $k$, $a>0$ and integer $m\ge1$,

~~~math
\limsup_{N\to\infty}\mathbb P_N(|S_W-\rho W|>aW)
\ll_{k,a,m} W^{-m}.
~~~

For the squarefree row, writing $\Phi$ for the standard Gaussian distribution function, for every real $u$ one has

~~~math
\lim_{W\to\infty}\limsup_{N\to\infty}
\left|\mathbb P_N\!\left(\frac{S_W-W/k}{\sqrt{W/k}}\le u\right)-\Phi(u)\right|=0.
~~~

### Finite-order comparison for the truncated stream

Fix a moment order $r\ge2$, choose a large integer scale $W$, and put $x=\lfloor N/k\rfloor$, $L=\log\log x$, $z=x^\beta$ and $\beta=W^{-2r-8}/(100r)$. Let $U(n)=\omega_{(P,z]}(n)$ and $\mu_z=\sum_{P<p\le z}1/p$. The prime cutoff $P$ and any mark period below may depend on $W,r$ and stay fixed as $N\to\infty$. Attach a bounded nonnegative weight $w(n)$, periodic modulo $D$ with prime support at most $P$, to the approximate column $q_0(n)=kn-U(n)$. Use the weight one for the squarefree row. Write $b_s=D^{-1}\sum_{t\bmod D}w(t)^s$. Assume $b_s$ stays bounded as $W$ grows for each $s\le r$.

Consider a window of width $v\in[W/2,2W]$. Retain the approximate arrivals whose sources have $|kn-j-\mu_z|\le T\sqrt L$, with $T=W^{r+4}$, and whose product of hit primes in $(P,z]$ is at most $x^{1/(8r)}$. Denote their weighted count by $Z_v$. The probability that any unretained approximate source hits the window has upper limit $O_{k,r}(W(T^{-2}+\beta))$. For the strip, an outside hit requires $|U(n)-\mu_z|\ge T\sqrt L-v$. The source second moment about $\mu_z$ is $O(L)$, by the one-prime and two-prime CRT counts with error $O(x^{2\beta-1})$ after normalization. For the product cutoff the average log hit product is at most $\sum_{p\le z}\log(p)/p\ll\beta\log x$. A discarded source affects at most $v$ cuts. Endpoint source errors vanish when $W$ is fixed, by $q_0(n)=kn+O(\log(n+2))$.

The first $r$ moments of $Z_v$ differ, in upper limit as $N\to\infty$, by $O_{k,r}(W^{-3})$ from the corresponding moments of a compound Poisson variable $X_v$. Its count parameter is $v/k$ and its summand has the distribution of $w$ on uniform residues modulo $D$. Here is the comparison, including the error choices needed at increasing $W$.

1. Expand a moment of order $s\le r$ according to partitions of its $s$ indices into blocks representing the same source. For $h$ distinct sources, choose their target physical offsets $a_1,\dots,a_h\in[1,v]$, and impose $U(n_i)=kn_i-j-a_i$. Write $j=kt+b$ and hold $b$ and $t\bmod D$ fixed. The offsets of the sources from $t$ lie in a strip of diameter $O_{W,k}(\sqrt L)$.
2. Use the fixed-dimensional local inversion from GF-136 in the independent prime-residue model. Each target atom has relative asymptotic $1+o(1)$ against the product of normalized Gaussian densities $L^{-1/2}\varphi((kn_i-j-a_i-\mu_z)/\sqrt L)$. The estimate is uniform on this fixed strip, including after any single prime residue is specified. Indeed the off-diagonal covariances are $o(L)$ and the large primes see disjoint single hits. Pair each hit with the empty outcome to dominate the Fourier integrand by $\exp(-c_h L\sum_i(1-\cos\theta_i))$. Conditional on the target atom the expected log product at one source is $O(\beta\log x)$ by the one-prime estimate. Hence the hit-product cap removes a relative $O_r(\beta)$ in this model, and the joint hit modulus for retained tuples is at most $x^{1/8}$.
3. Transfer retained patterns with the GF-136 log-band CRT sieve. Specify small prime residues directly. In successive log-scale bands the sum of forbidden hit probabilities is $O_r(1)$, and all individual forbidden probabilities above a fixed prime are less than $1/2$. With adjacent Bonferroni degrees $m_0+2i$ and $m_0+2i-1$ in band $i$, the relative errors are bounded by a constant depending on $r$ times $O_r(1)^{m_0+2i}/(m_0+2i)!$. Summing the band errors and using the product upper and lower comparisons gives relative error at most $W^{-r-4}$ for an even $m_0=O_r(1+\log W)$. The total band-test prime product is at most $z^{2m_0+4}$. The residue assignments for fixed joint hit and band products are $x^{o(1)}$ in number, as are the choices of band for an error term. Thus the normalized sum of endpoint errors is $x^{-1+1/8+(2m_0+4)\beta+o(1)}$, even after the polylogarithmic sum over strip tuples. For all sufficiently large $W$ the exponent is negative. The weight bounds and the period $D$ are fixed during this transfer. Restricting $t$ to its residue modulo $D$ is compatible with the tested primes.
4. For a block of size $d$ the weighted Gaussian sum over each residue of the source has limiting mesh $kD/\sqrt L$. Summing over residues and target offsets gives $(v/k)b_d\int_{-T}^T\varphi$. A repeated site in the product of these sums is $o(1)$ in aggregate, since its contribution per site is $O_{W,k,r}(L^{-1/2})$. The strip integral differs from one by $O(T^{-2})$. Summing over the partitions gives the raw moment $\sum_\pi (v/k)^{|\pi|}\prod_{B\in\pi} b_{|B|}$, up to $O_{k,r}(W^r(\beta+W^{-r-4}+T^{-2}))+o(1)$. This is the moment of $X_v$. The fixed-order bounds on $b_d$ keep the displayed error uniform in $W$.

The reference mean is $vb_1/k$. After centering, only partitions without singleton blocks remain, as follows by expanding the powers around this mean. In order $s\le r$ the comparison error is $O_{k,r}(W^{s-r-4})$ using the error before rounding in step 4, since a moment of degree $d$ has error $O_{k,r}(W^d(\beta+W^{-r-4}+T^{-2}))$. In order $2m$, with $r=2m$, the reference central moment is $O_{k,m}(W^m)$. With the unit weight the reference variance is $v/k$. Its normalized centered moments tend to the Gaussian moments, because precisely the pair partitions attain the largest degree when the order is even. These computations use the truncated comparison at the long-window scale. The fixed-column arithmetic input is the GF-136 uniform **truncated** atom and CRT comparison. [GF-136 comparison](../phase34/many-source.md#1-scalar-matching-theorem) · [Log-band and window formulation](../phase36/w1-squarefree-signed-sol.md#4-poisson-counts-at-the-scale-of-the-stretch)

### Transferring to the actual source expansions

For the squarefree row take $P=5$. The true point is translated to the left by at most $\pi(P)+Y(n)$, with $Y(n)=\omega_{(z,2x]}(n)$ on the relevant sources. For the ordinary row, choose $P=\lceil W^{m+4}\rceil$ and an integer exponent cap $e_0\gg_m\log W$. Set $w(n)=0$ if any exponent of a prime $p\le P$ is at least $e_0$. Otherwise $w(n)$ is the popcount of $L_P(n)=\prod_{p\le P}(1+v_p(n))$. This mark is periodic modulo $\prod_{p\le P}p^{e_0}$. Discard as exceptional sources with any prime square above $P$, as well as the cap exclusions. Off the exceptions, the actual popcount equals $w(n)$ and each bit moves to the left of its approximate column by at most $\log_2 L_P(n)+Y(n)$.

For the mass of the ordinary exceptions, the GF-36 product $G(n)=\prod_{p^e\parallel n}s_2(1+e)$ dominates the true and provisional bit counts. Its mean is bounded, and summing $G(p^e)/p^e$ over the prime-power exceptions costs $O(P^{-1}+e_0\,2^{-e_0})$ per source. Thus $|b_1-C|$ has the same bound. The higher $b_s$ are uniformly bounded because the dominating powers of $G$ have Euler factors $1+O_s(p^{-2})$, using $G(p)=1$ and $G(p^e)\le e+1$. These Euler product bounds follow by writing a multiplicative function as a divisor sum, or, for $G^s$, using the pointwise majorant $\prod_{p^e\parallel n,\ e\ge2}(e+1)^s$ whose divisor-sum coefficients are nonnegative. [GF-36 divisor-popcount majorant](../phase24/dense-digit-mass-and-lambert.md) · [Phase 35 source approximation](../phase35/lambert-aggregation.md#1-long-window-concentration-of-actual-raw-arrivals)

The shifted bits can be controlled by their exceptional **mass**. Expanding $\prod_{z<p\le 2x}(1+(e-1)1_{p\mid n})$ and counting divisibility gives $\mathbb E_{n\le 2x}e^{Y(n)}\ll\beta^{-O(1)}$ by prime Mertens. Likewise $\mathbb E_{n\le 2x} L_P(n)^2\ll (1+\log P)^{O(1)}$ by its nonnegative divisor-sum coefficients and Euler factors $1+O(1/p)$. On ordinary nonexceptional sources bit mass is at most $L_P(n)$. Markov on the $L_P^2$ moment controls the mass with $\log_2 L_P > B_0/2$, and Cauchy–Schwarz with the $e^Y$ moment controls the mass with $Y>B_0/2$. In both families one can therefore choose $B_0=O_{k,m}(\log W)$ for $r=2m$ so that the upper mean exceptional mass, including displacements beyond $B_0$, is $O_{k,m}(W^{-m-3})$ per source. Each discarded bit affects at most $O(W)$ cuts in the relevant windows. For the remaining sources the provisional count in $(j+B_0,j+W]$ is a lower bound for the true count in $(j,j+W]$, which in turn is bounded above by the provisional count in $(j,j+W+B_0]$. The initial and final source omissions are negligible for each fixed $W$. Adding the probability of any bad source hitting these windows, or of a strip or product-cutoff omission, costs $O_{k,m}(W^{-m-2})$ in upper limit. The two comparison means differ from $\rho W$ by $O_{k,m}(\log W)$. Markov on the centered $2m$-th moments proves the stated linear-deviation estimate.

For the squarefree Gaussian assertion use the unit-mark comparison. An alternative transfer useful here is the mean absolute error. Moving one point left by $u$ changes at most $2\min(u,W)$ window indicators across all cuts. The omitted prime count per source has mean at most $\pi(P)+\log(1/\beta)+o(1)$, by the divisibility count and prime Mertens. The count difference divided by $\sqrt{W/k}$ therefore tends to zero in probability, for every fixed $r$, using $O_{k,r}(\log W/\sqrt W)$ and the strip and cutoff error estimates. To justify using all moments, choose $r=r(W)\to\infty$ so slowly that each of the preceding normalized errors through order $r$, and the transfer error in probability, tend to zero. More explicitly, for each integer $r$ take a threshold $W_r$ beyond which the upper-limit errors for that fixed comparison through order $r$ are at most $1/r$, and increase the thresholds if needed. For a sequence of growing $W$ on which the claimed double-limit CDF convergence fails, choose the corresponding $N$ tending to infinity far enough to satisfy these estimates and still exhibit the failure. The normalized truncated counts on that sequence converge in every fixed moment to the standard Gaussian. The Gaussian is determined by its moments, so the method of moments and the transfer in probability give convergence in distribution and contradict failure at the given continuity point. The argument fixes all primes, periods, orders and window widths before sending each prefix length to infinity.

## 2. Recovery at the critical stretch and consequences for gaps

Use $c_j=\lfloor\sum_{i\ge1}2^{-i}B_{j+i}\rfloor$ for the carry at cut $j$, and $d_j$ for the canonical completed bit at column $j$. Then $B_j+c_j=d_j+2c_{j-1}$. The Phase 35 joint limits of the raw, digit and carry rows are stationary, preserve first moments and have raw mean $\rho$ in each ergodic component. Their raw and carry moments of every fixed positive integer order are in fact bounded uniformly over the cluster laws. For a raw entry at least $M$, a window containing it with width $\lfloor M/(4(1+\rho))\rfloor$ has an upper deviation by a fixed proportion of that width. The preceding power-savings bound transfers to each cluster law on fixed-width cylinders. Thus the raw entry has tails $O_{k,m}(M^{-m})$ for all $m$. The carry is bounded by the geometric raw tail in each joint law, by iterating the carry identity and using $2^{-i}c_{j+i}\to0$ almost surely from the finite stationary first moment. Jensen on the geometric weights gives the asserted carry moments. In particular

~~~math
\limsup_{N\to\infty}\mathbb P_N(c_j\ge M)\ll_{k,m}M^{-m}.
~~~

At $E^*(2)$, for any fixed $\epsilon>0$, a raw window count equal to $W$ has normalized value in $[-\epsilon,\epsilon]$. The Gaussian comparison and then $\epsilon\downarrow0$ show

~~~math
\lim_{W\to\infty}\limsup_{N\to\infty}\mathbb P_N(S_W=W)=0.
~~~

For every joint limit $\nu$, the all-ones raw event is contained in the cylinder $S_W=W$ for every $W$, so $\nu(A\equiv1)=0$. The same reasoning excludes components with bounded raw count deviations $S_W-W$ along all $W$, by first fixing a bound and then taking the countable union over bounds. A positive lower density of raw zeros alone would allow a mixture with an all-ones component. The count comparison controls the mixture directly. By the exact seam identity of GF-186, with $c_j^{[W]}=\lfloor\sum_{i=1}^W2^{-i}A_{j+i}\rfloor$,

~~~math
\max_{\nu}\nu(A\equiv1,\ d\equiv0)=0,
\qquad \lim_{W\to\infty}\limsup_{N\to\infty}\mathbb E_N(c_j-c_j^{[W]})=0.
~~~

GF-186 identifies both constant completed components with the two carry choices on the raw all-ones event. Both hence vanish. Also, since the conditional raw mean is one, an invariant component with no raw holes or one with no raw piles would each have to be identically one. By continuity on fixed-width cylinders and compactness of the cluster laws, the upper prefix probability that a width-$W$ window avoids raw holes tends to zero, and so does the probability that it avoids piles of size at least two. For example, if the bound failed at widths tending to infinity, a convergent subsequence of the witnessing cluster laws would give positive mass to avoiding the relevant event on every fixed initial window, and hence on the entire row by stationarity. [Phase 35 stationary limits](../phase35/lambert-aggregation.md#2-zero-run-tails-multiple-one-extensions-and-true-carry-means) · [Exact GF-186 seam](../phase36/w1-squarefree-signed-sol.md#2-the-critical-squarefree-carry-seam)

For either family at $k\ge2$, $0<\rho<1$. In a completed $0^{2H}$ block either the central carry vanishes, forcing a raw void in the second half, or all outgoing carries in the first half are positive. In the latter case the first half has raw mass at least $H-c_{j+H}$ by summing the recurrence. Outside a carry-tail event of upper probability $O_{k,m}(H^{-m})$ this exceeds $\rho H$ by a fixed positive fraction of $H$. A completed $1^H$ also forces at least $H-c_{j+H}$ raw units. Thus both constant word probabilities are $O_{k,m}(H^{-m})$ in upper limit for every $m$. The GF-165 finite-window recovery bound with its auxiliary word length $\lfloor W/2\rfloor$ now gives an upper mean error $O_{k,m}(W^{-m})$ for both families. At the critical squarefree stretch the corresponding two word probabilities tend to zero by absence of the constant components and compactness.

For a gap of distance $g$ between consecutive completed ones inside the prefix, there are $(g-H)_+$ complete copies of $0^H$ inside that gap. Since $g\,1_{g>2H}\le2(g-H)_+$, the normalized sum of lengths of gaps $g>2H$ is at most twice the empirical $0^H$ frequency. The total length of the interior gaps is $N-o(N)$ because the boundary zero runs have length $o(N)$, by the same upper word bounds. This proves the squarefree gap assertions in the opening theorem, including that any subsequential probability law of gaps counted per completed one has mean $1/f$ when the one-frequency along the subsequence tends to $f$. The one-frequency has positive lower limit by GF-135. The resulting fixed-stretch law is a tightness and tail estimate. A lower frequency for a specified small gap remains open. [GF-135 one-1 word floors](../phase34/marked-lambert.md#one-sided-squarefree-residual) · [GF-165 recovery bound](../phase35/lambert-aggregation.md#2-zero-run-tails-multiple-one-extensions-and-true-carry-means)

## 3. Binary discrepancy for the ordinary series

### BA-70 and the higher-word inputs

The doubling orbit of $1/(2^n-1)$ has $n$ phases $2^j/(2^n-1)$ for $0\le j<n$. Each transition occurs once per period. The excess of a half-open arc is maximized in the supremum by arcs whose endpoints approach two of these phases, with the included points consecutive in circle order. For the positive excess take the maximum of $a/n$ minus the clockwise distance from the first to the last of $a$ consecutive phases. Negative excess is positive excess of the complementary arc. The replay enumerates these $n^2$ choices and gives

~~~math
D_{59}=\frac{55}{59}-\frac{2^{54}-1}{2^{59}-1}>\frac9{10},
\qquad D_{58}<\frac9{10}.
~~~

The period contains `010`, `001` and `100` once each. It omits `11`, `101`, `110` and `011`. A small positive lower frequency on an omitted word can rule out that exact orbit while leaving discrepancy above $0.9$. In fact mixing it with weight $1/2048$ of the fair Bernoulli digit law gives full support, both transition frequencies strictly above $1/59$, and discrepancy $(1-1/2048)D_{59}>0.9$ because the corresponding phase law is mixed with Lebesgue measure. This establishes a barrier for qualitative positivity even for all words, and also for some floors strictly above $1/59$. These are examples of invariant measures with the indicated inputs. [Phase 36 BA-70](../phase36/w1-lambert-structural-sonnet.md#2-discrepancy-the-transition-floor-barrier-b3-b4)

### Keeping all set bits visible in the CRT residue

Use the GF-178 occupancy method with $P=65536$, exponent cap 24, $z=x^{1/J}$, product cutoff $x^{1/8}$ and square-weight cutoff $x^{3/16}$. Outside the small-exponent, large-square and product exceptions, each source has its least set bit at $q=kn-F-U-Y$ with $F=\sum_{p\le P}v_2(1+v_p(n))$, $U=\omega_{(P,z]}(n)$ and $Y=\omega_{(z,x]}(n)$. Write $a$ for the odd part of $\prod_{p\le P}(1+v_p(n))$ reduced modulo 32. Use every set-bit index of $a$ as a mark offset. If $s$ is one of those indices then $q-s$ is a true arrival. All provisional arrivals $q_0-s$, where $q_0=kn-F-U-4$, have the same displacement $4-Y$.

For a raw window of width $G$, take $w_i=\min(2i-1,2(G-i)+1,\mathrm{cap})$ within it and zero outside. At a start $j$ the score of source $n$ is the maximum of $w_{q_0-j-s}$ over its eligible mark offsets. The first two sums across all starts for mark $a$ are $L_a$ and $B_a$. The corrected source score is the maximum restricted to mark offsets whose true bit lands inside the window. For every residue, kernel and integer displacement $h$, the replay checks a total score loss of at most $h^2$. Beyond its finite test range it uses the total first sum as an upper bound. The CRT mark distribution is the multiplicative convolution of masses $(1-1/p)p^{-e}$ at the odd part of $e+1$ for $e<24$. In the certificate every convolution is rounded down at denominator $2^{56}$. Write $L_*^{\rm lo}$ for the resulting lower first sum averaged over the marks. Put the missing mass at the largest first or second sum to form the upper bounds $L_*^{\rm up}$ and $B_*^{\rm up}$.

The GF-178 pair calculation depends on the nonnegative kernels only through the total mass $L_aL_b$ of their cross-correlation over translations. It also uses $F$ and the marks being periodic with periods whose prime factors are at most $P$. Thus it applies to these maximum-over-offset kernels. With product loss $\epsilon$, displacement square cost $M_2$ and sieve factor $S$, the first moment and the diagonal and off-diagonal second moments give the lower occupancy

~~~math
O_G\ \ge\ \frac{(L_*^{\rm lo}-(P^{-1}+\epsilon)\max_a L_a-M_2)^2}
                       {k B_*^{\rm up}+S(L_*^{\rm up})^2}.
~~~

Here the positive first-moment bound pays for the lost scores on the product and large-square exceptions and the displacement cost on retained sources. The second moment uses the provisional scores. Its diagonal cost is $B_*^{\rm up}/k$ and its off-diagonal cost is $S(L_*^{\rm up})^2/k^2$ as in GF-178. The phase cutoff and loss constants are inherited and rechecked for $(G,\mathrm{cap},J)$ equal to $(16,19/2,44)$, $(11,7,43)$ and $(10,6,42)$ respectively. In the same order the replay gives $O_G\ge0.8361023,0.6971584,0.6168711$ and certifies $O_G>C/k+(G-1)t_0$ with

~~~math
t_0=\frac{111029}{10^7},\quad \frac{250786}{10^7},\quad \frac{313435}{10^7}.
~~~

The extra bits visible modulo 32 yield smaller improvements than the arc geometry below. Simply increasing the modulus can increase the square-weight diagonal and can violate the needed edge estimate when two bit indices are widely separated. [GF-178 second-moment transfer](../phase36/w2-lambert-stretch-discrepancy-sol.md#occupancy-at-fixed-stretch) · [Exact kernel and CRT calculations](../../scripts/phase37_ordinary_squarefree_sol.py)

### Capped run counts and separated chains inside arcs

By the carry recurrence, an occupied raw window after cut $j$ forces an output hit or $c_j\ge1$. Output-hit starts contribute the ones plus $\min(m,G-1)$ per complete zero run of length $m$. The mean total of the digit and carry charges is $C/k+o(1)$, so the lower density of the capped run sum is at least $(G-1)t_0$. In particular each transition lower frequency is at least $t_0$.

**Explicit ordinary-transfer inequality chain (`S0-Audit-Sonnet` M2).** For each stretch $k \in \{2, 3, 4\}$, let $G$ be the window width, $M_{\mathrm{cap}}$ the doubled cap, $J$ the log-band sieve divisor, $\varepsilon_{\mathrm{prod}}$ the product-truncation loss (`exponential_loss` at $(11/4, 1, 1/8)$), $\varepsilon_{\mathrm{sieve}}$ the sieve loss (`exponential_loss` at $(19/8, 2, 3/16)$), and $\delta_{\mathrm{shift}}$ the omitted-prime shift cost (`check_displacement`). Combining the modulo-32 CRT residue masses `masses` with the truncation, sieve, and shift inequalities gives
```math
O_G(E(2^k)) \ge \mathrm{coverage}(k, G, M_{\mathrm{cap}}, \mathrm{masses}, \varepsilon_{\mathrm{prod}}, \varepsilon_{\mathrm{sieve}}, \delta_{\mathrm{shift}}) > \frac{C_{\mathrm{upper}}}{k} + (G - 1) t_0,
\qquad
D^+(E(2^k); 2) \le 1 - \mathrm{phase\_gap}(\mathrm{radial\_floors}(t_0, G)) < D_{\mathrm{ceil}},
```
with exact certified rational parameters verified in `check_ordinary_discrepancy` (`scripts/phase37_ordinary_squarefree_sol.py`):

| Constant | $k$ | $G$ | $M_{\mathrm{cap}}$ | $J$ | $\varepsilon_{\mathrm{prod}}$ | $\varepsilon_{\mathrm{sieve}}$ | $\delta_{\mathrm{shift}}$ | Certified $t_0$ | Certified $D_{\mathrm{ceil}}$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $E(4)$ | 2 | 16 | 19 | 44 | $243 \times 10^{-6}$ | $75 \times 10^{-6}$ | $22367 \times 10^{-4}$ | $111029 \times 10^{-7}$ | $0.928861$ |
| $E(8)$ | 3 | 11 | 14 | 43 | $343 \times 10^{-6}$ | $117 \times 10^{-6}$ | $22241 \times 10^{-4}$ | $250786 \times 10^{-7}$ | $0.868436$ |
| $E(16)$ | 4 | 10 | 12 | 42 | $483 \times 10^{-6}$ | $182 \times 10^{-6}$ | $22143 \times 10^{-4}$ | $313435 \times 10^{-7}$ | $0.843470$ |

For $1\le r\le G-1$ the last $\min(m,r)$ zeros and the last one of the following one run provide phases of circle norm at least $2^{-r-1}$. Their count per run is at least $(r+1)\min(m,G-1)/(G-1)$, so the lower density of these phases is at least $(r+1)t_0$.

A lower frequency $u$ of `101` raises the bound by $(2-(r+1)/(G-1))u$, because each zero run of length one contributes two phases. For $r\ge2$ a lower frequency $v$ of `110` further adds $v$. The penultimate one of every one run of length at least two has this prefix and is distinct from the other marks. These charges use complete windows up to bounded endpoint errors at fixed $G,r$. Let $b_r$ be the corresponding lower bound on phase density.

Let $I$ be a circle arc of length $\ell<1/4$. If it contains $H\ge2$ consecutive phases, lift them to the same interval of length $\ell$. All adjacent differences $2v_i-v_{i+1}$ are integers and lie in a real interval of length $3\ell$, so they equal one integer. The first lift has distance at most $\ell/(2^{H-1}-1)$ from that integer. The whole arc therefore lies at circle norm at most $\ell/(1-2^{1-H})$. The standard no-chain bound is an excluded fraction of $1/H-o(1)$, by disjoint blocks of $H$ consecutive cuts.

Suppose $r\ge2$ and $\ell<(1-2^{1-H})2^{-r-1}$. If there is no chain of five hits, the excluded fraction is at least $1/5-o(1)$. Otherwise the five-hit estimate places every point of $I$ at norm strictly below $2^{-r}$, since $\ell<(1-2^{1-5})2^{-r}$. Its phases then begin with $r$ equal digits. In a run of a fixed leading digit, the norm doubles at each shift that stays in the run, so the hits among those phases are consecutive. After the last hit of a chain the next $r-1$ shifts stay in the same digit run and are outside. If there is no chain of length $H$, each string of at most $H-1$ hits is therefore followed by at least $r-1$ exclusions, except at the prefix boundary. The improved excluded fraction in the no-$H$-chain case is

~~~math
e(H,r)=\max\left(\frac1H,\ \min\left(\frac15,\frac{r-1}{H+r-2}\right)\right)
\qquad(r\ge2).
~~~

Use $e(H,1)=1/H$. On the length threshold above, either there is a chain of length $H$ and the $b_r$ phases lie outside, or the excluded fraction is at least $e(H,r)-o(1)$. Thus the gap of interval excess from one is at least $\ell+\min(e(H,r),b_r)-o(1)$. Take the best test among $2\le H\le64$, $1\le r\le8$. The lower bound on this gap attains its minimum at zero or at a threshold where a test ceases to apply, or is bounded below by $1/4$ for longer arcs. The finite comparisons are uniform in the arc and use strict inequalities at the thresholds. The circle complement transfers the excess bound to deficits with the same half-open convention. Exact evaluation gives the three stated bounds.

**Conditional.** The same calculation would put $D^+(E(4);2)$ below $0.9$ under any of the following inputs. The first is a lower frequency $1719/100000$ for each transition. This supplies the radial base directly, by retaining one mark at the end of each following one run and $r$ zero marks only if the corresponding capped-run density is also supplied. More precisely the first input used by the replay is a lower capped-run sum of $15\cdot1719/100000$ at $G=16$. The second input is a lower frequency $3/100$ of `110` with the proved capped-run sum. The third is a lower frequency $1/100$ of `101` together with $14/1000$ of `110`, again with the proved capped-run sum. The inequalities concern lower frequencies over all prefixes. Input sufficient for the first test is $O_{16}>C/2+15\cdot1719/100000$. [Exact length tests](../../scripts/phase37_ordinary_squarefree_sol.py)

## 4. Carry closure tests and isolation

For any of the binary rows, define $V_H(j)=\sum_{i=1}^H2^{H-i}B_{j+i}$. Iteration of the carry identity gives the exact horizon formulas

~~~math
c_j=\left\lfloor\frac{V_H(j)+c_{j+H}}{2^H}\right\rfloor,
\qquad c_j^{[H]}=\left\lfloor\frac{V_H(j)}{2^H}\right\rfloor.
~~~

The floor of the fractional completed tail beyond the cut drops out because $V_H$ and $c_{j+H}$ are integers. On any prefix the difference between the raw mean and the one-frequency equals the mean carry up to the vanishing carry boundary term. Hence the safe strict comparison for $E(4)$ is above $0.169558$ or below $0.1695515$. For $E(2)$ the corresponding safe thresholds are above $0.839116$ or below $0.839103$.

At each column write $B_j=2a+b$ and $c_j=2q+p$, where $b,p\in\{0,1\}$. Then

~~~math
c_{j-1}=a+q+bp,
\qquad d_j=(b+p)\bmod2,
\qquad c_{j-1}\ge a+1_{b=1,\ c_j\ge1}.
~~~

The last inequality charges a positive even carry to $q$, and a positive odd carry to $bp$. In particular either $\liminf_N\mathbb P_N(R_j\ge2)\ge0.17$, or the two lower bounds $0.11$ for $\mathbb E_N\lfloor R_j/2\rfloor$ and $0.06$ for $\mathbb P_N(R_j\text{ odd},c_j\ge1)$, suffice for the ordinary $E(4)$ lower carry closure. True parity is needed for those identities. The event $R_j\ge2$ can be read after clipping at any cap at least two. Replacing $a$ by the clipped floor divided by two gives only a lower bound, and the parity of any clipped entry must be corrected on its overflow set.

For a disjoint multi-column test of any carry layer $t\ge1$, count the first horizon $i\le H$ at which $V_i(j)\ge t2^i$. These events are disjoint in $i$ and their union is $c_j^{[H]}\ge t$, since the raw weighted partial sums increase. Sum over layers to get the exact lower budget $\mathbb E_N c_j^{[H]}$. For $t=1$ the new two-column events after $R_{j+1}\ge2$ are $(R_{j+1}=1,R_{j+2}\ge2)$ and $(R_{j+1}=0,R_{j+2}\ge4)$. The $E(4)$ power-savings recovery and the $E^*(2)$ critical recovery make strict lower or upper carry separation equivalent to strict separation at a sufficiently long fixed width with appropriate recovery slack.

An upper comparison usable also at $E(2)$ follows by fixing $1\le M<2^H$. If $c_{j+H}\le M$, an additional carry requires $V_H\bmod 2^H\ge2^H-M$. On the complementary carry-tail event the difference is at most $1+2^{-H}c_{j+H}$. Thus

~~~math
\limsup_N\mathbb E_N(c_j-c_j^{[H]})
\le \limsup_N\mathbb P_N(V_H\bmod2^H\ge2^H-M)
     +K_{k,s}M^{-s}+2^{-H}\rho.
~~~

This uses the uniform carry moments above, and a bound of $\rho$ on the upper carry mean. In particular a sufficient upper-side test is an upper bound for the finite carry mean plus the displayed error strictly below the appropriate threshold. For the actual ordinary rows neither side of the critical thresholds has been established here. [Phase 36 ordinary closure diagnostics](../phase36/w1-lambert-ordinary-sol.md#6-remaining-inequalities-for-wave-ii) · [Cap-with-overflow context](../phase36/w1-lambert-structural-sonnet.md)

For exact squarefree piles fix $h\ge0$, size $m=2^{h+1}+1$ and column $q$. If $A_q=m$, the preceding $h+1$ raw columns are empty and $c_q=0$, then the completed word on columns $q-h-1$ through $q$ is $10^h1$. Indeed its uncarried block integer is $m<2^{h+2}$, and the carry entering the block from the right is zero. A sufficient raw guard is $A_{q+1}=\cdots=A_{q+B}=0$ and $c_{q+B}<2^B$. The last condition fails on an upper density at most $K_{k,s}2^{-sB}$ for any fixed $s$. Thus a lower bound for the raw cylinder $0^{h+1},m,0^B$ larger than this loss would suffice. Its lower frequency is the missing arithmetic estimate. An exact collision group could belong to a larger pile, and separated groups of labeled sources could still have unrelated arrivals in their guard columns. The carry-tail bound handles the residual after the guard once the raw cylinder is counted. [GF-137 and BA-73](../phase36/w1-squarefree-signed-sol.md#1-the-marked-diagonal-and-fixed-words)

## 5. Attempts and remaining bottlenecks

- **Ordinary coverage and geometry.** All set bits visible modulo 32 modestly improve the occupancy floors. A direct extension to modulus 64 or 128 can violate the common quadratic loss check. Varying the ordinary ramp widths and caps around the certified choices leaves the single-width $E(4)$ transition estimate near $0.0111$. The separated-chain argument spends more of the existing zero-run information and certifies the stated improvement, with a gap from one near $0.07114$. Crossing a gap of $0.1$ with these tests still requires stronger short-window occupancy, a measured lower distribution of specific run lengths, or stronger conditional carry charges. The power-savings bound fixes an arbitrarily large width before the prefix limit and has no small-width constant for this comparison.
- **Higher words and stationary flows.** Qualitative positivity alone is compatible with discrepancy greater than $0.9$, by the mixture in Section 3. Exact additional word or run floors are needed to improve a stationary-flow optimization. Both transitions at the same floor constrain the number of runs and cannot be counted as two disjoint run budgets at the same positions.
- **Ordinary closure.** The disjoint horizon layers and true-parity formula certify the sufficient conditions. Long-window raw fluctuations and the raw mean do not give the needed fixed-horizon residues or the required joint occupancy and incoming parity. Subcritical recovery reduces the upper test at $E(4)$ to finite-width arithmetic. At ordinary $E(2)$ the additional near-integer-residue term still needs an estimate, and the critical squarefree argument uses a raw mean of one.
- **Squarefree fixed words.** The arithmetic comparison controls truncated atoms and can absorb $O(\log W)$ transport on widths $W$ tending to infinity. Exact one-column collisions and the needed neighboring voids live below that scale. The large-stretch exponential gap law controls scaled intervals of positive length. It gives no one-column approximation for exact gaps. The guard bound above isolates how a genuine lower estimate for the raw cylinder would enter the completed word argument.
- **Dimension.** Quantitative gap tails and anti-concentration of raw counts on long windows do not estimate completed block entropy per position. Positive lower finite-state dimension has not been established here.

The companion script verifies the rational cutoffs, moment coefficients, transport counts, carry recurrences and finite obstructions using exact integer and rational arithmetic with outward rounding. The asymptotic comparisons and deductions are **Paper proofs**. Cross-model review is not independent human peer review.
