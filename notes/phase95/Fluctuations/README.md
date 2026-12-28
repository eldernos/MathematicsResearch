# The first failing base has a shared first observation

**Phase 95 E · Paper proof.** Take Lebesgue measure on $[0,1)$ and a fixed tolerance $0<\epsilon<1$. In natural order the first strict positive excess on a fixed interval has a **two-component exponential mixture** after normalization by the independent single-trial probability. Its logarithm has a mixture of reflected Gumbel laws. Even in a fixed lattice class the two rates differ. For star discrepancy the mixing density comes from two optimal arcs. For extreme discrepancy the rate is constant.

The proof uses a bounded-coefficient relation estimate for **every fixed number of rows** in a polynomial enlargement of an exponential shell (§3). A separate two-row estimate works without any upper cutoff on base size (§6). It gives tight rank windows in every predetermined injective order. The probability that the unrestricted winner is prime has order $1/N$ (§7).

[Definitions](#1-tests-and-normalization) · [Lattice](#2-the-fixed-interval-and-the-lattice) · [Deletion lemma](#3-removing-few-positions-from-any-fixed-tuple) · [Joint hits](#4-from-frequency-relations-to-hit-probabilities) · [Limit laws](#5-the-shared-point-and-the-void-law) · [Rank windows](#6-arbitrary-orders) · [Winner](#7-prime-and-residue-marks) · [Finite certificate](#8-exact-bounded-searches)

## 1. Tests and normalization

Use $y_i=\{b^i x\}$, $0\le i<n$, with terminating expansions at endpoints. Excess on a half-open arc is the fraction of points in it minus its length. The fixed test takes positive excess on $J=[u,v)$ with rational endpoints, $p=v-u>0$, $q=p+\epsilon<1$. If $q\ge1$ failure is impossible. Star takes the supremum of absolute excess over initial intervals, equivalently positive excess over initial and terminal intervals. Extreme takes the supremum of absolute excess over ordinary intervals, equivalently positive excess over circular arcs by complementation.

Failure requires **strictly more** than $\epsilon$. Instantaneous means $n=N$, persistent means some $n\ge N$ at that same base. Use $R$ for the first failing rank in a prescribed list of distinct integers at least two, $\infty$ if absent. Thus we treat instantaneous star, instantaneous extreme, persistent star and persistent extreme, and both versions of the fixed test. Persistent extreme has the smallest rank among the four scans and instantaneous star the largest. The passing prefix has length $R-1$, zero if $R=1$. The winning base $F=b_R$ in natural order is $R+1$. In other orders it need not be the largest base tried.

All logs are natural. Put $D(z\Vert p)=z\log(z/p)+(1-z)\log((1-z)/(1-p))$ and $\Phi(p)=D(p+\epsilon\Vert p)$. Use the following parameters.

| Test | Rate $L$ | Power $\alpha$ | Center for log rank |
|---|---|---|---|
| Fixed positive | $\Phi(p)$ | $-1/2$ | $NL+\tfrac12\log N$ |
| Star | $I=\min_{0<p<1-\epsilon}\Phi(p)$ | $0$ | $NI$ |
| Extreme | $I$ | $1$ | $NI-\log N$ |

Write $a_N$ for the probability of the chosen event on an independent sequence of uniform points, including the time convention. Let $r_N(t)$ be that probability with just point zero fixed at $t$ and all subsequent points independent. Thus $\int r_N=a_N$. Define $h_N=e^{NL}N^{-\alpha}$. We use
~~~math
a_N\asymp h_N^{-1},\qquad c a_N\le r_N(t)\le C a_N. \tag{1}
~~~
Here and below constants may depend on the test and tolerance. The instantaneous estimates are [GF-678 §4](../../phase94/FirstFailure/README.md). In brief, at the unique interior minimum $p_*$ the positive curvature gives a Gaussian sum of order $\sqrt N$ over lengths on a $1/N$ mesh. The local binomial prefactor cancels it for star. Extreme has another $N$ possible starts. For the matching lower bounds the geometric-mean likelihood tilt gives joint cost at most $CN^{-1/2}e^{-NI-cN|A\triangle B|}$ in the central band. For each arc the sum of the distance factors is bounded there, giving the same orders by the second moment. Prescribing one coordinate changes required counts by at most one. These arguments use the actual test, including both star orientations. Translation of the fixed arc makes no difference for independent points. For persistence use the instantaneous lower bound and sum the upper estimates over lengths. The probability beyond $N+s$ is $O(a_N e^{-Ls/2})$, also with one point prescribed.

For actual orbits [GF-678 §7](../../phase94/FirstFailure/README.md) gives, for some sufficiently small $\gamma>0$, exponentially small total persistent probability summed over $b<e^{\gamma N}$, and $O(a_N)$ per larger base. Indeed a time-residue split gives a uniform exponential bound for every base. Above the cutoff, covering grid arcs by base-$b$ digit cells adds at most $2/b$ to their probability at lengths through $3N$. The fixed test uses the two boundary cells of $J$. For longer lengths a fixed grid gives any fixed rate just below $L$. In particular for any prescribed $B>0$, restricting persistence to $N\le n\le N+s_N$, $s_N=\lceil C_B\log N\rceil$, costs $O(N^{-B}a_N)$ per larger base by taking $C_B$ large. We use this restriction **before** taking joint moments. Its errors for existence or first location are paid by a union bound, never by multiplying a single omitted probability by the number of tuples.

## 2. The fixed interval and the lattice

For the instantaneous test put
~~~math
k_N=\lfloor Nq\rfloor+1,\quad d_N=k_N-Nq=1-\{Nq\},\quad
\tau=\log\frac{q(1-p)}{p(1-q)},\quad
C(d)=\frac{e^{-\tau d}}{(1-e^{-\tau})\sqrt{2\pi q(1-q)}} .
~~~
At integral $Nq$ the defect is **one**. The exact comparison probability is $a_N=\sum_{j=k_N}^N\binom Nj p^j(1-p)^{N-j}$. Stirling at $k_N$, Taylor expansion of $ND(k_N/N\Vert p)$ and the decreasing adjacent ratios tending at each fixed offset to $e^{-\tau}$ give
~~~math
h_N a_N=C(d_N)+o(1).
~~~
The geometric domination is uniform since $q>p$. In particular the variance in $C$ uses $q$.

Here is also an exact normalized mean for the orbit count $Z_H$ of failures at $2\le b\le H$ for integer $H\ge2$. Choose $D_0$ clearing both endpoints and $m_b=D_0 b^{N-1}$. For $\ell=0,\ldots,m_b-1$ let $S_b(\ell)$ count the $i<N$ with $\{b^i\ell/m_b\}\in J$. Then
~~~math
\frac{h_N}{H-1}\mathbb E Z_H
=\frac{h_N}{H-1}\sum_{b=2}^H
\frac{\#\{\ell:S_b(\ell)\ge k_N\}}{m_b}
=C(d_N)+o(1)\qquad(H\asymp h_N).
\tag{2}
~~~
All jumps are grid boundaries and the left endpoint is included. At $D_0\mid b$ the summand is exactly $a_N$. In general bracketing by complete digit cells gives binomial tails at $p+O(1/b)$ with the **same** threshold. Each mass changes by a factor $1+O(N/b)$ for $b\ge e^{\gamma N}$ by the product formula. The small bases cost exponentially little by §1. This proves (2), including its normalization.

Put $U=\mathbf1_J(x)$, $p_1=p$, $p_0=1-p$. In the comparison model the two probabilities are exactly
~~~math
r_{N,s}=\Pr\{\mathrm{Bin}(N-1,p)\ge k_N-s\},\qquad
\frac{r_{N,1}}{a_N}\to w_1=\frac qp,\qquad
\frac{r_{N,0}}{a_N}\to w_0=\frac{1-q}{1-p}.
\tag{3}
~~~
Indeed conditional on failure the expected success fraction tends to $q$ by the same geometric domination. Use exchangeability and Bayes' formula. In the actual mean conditional on $U=s$, additionally bracket that condition by its own inner and outer digit unions at time zero. Independence of **digits under Lebesgue measure** bounds the joint probability by products with first factor $p_s+O(1/b)$ and post-zero threshold $k_N-s$. Thus the normalized conditional mean in (2) is $w_s C(d_N)+o(1)$. Exactly, restrict the numerator to $\mathbf1_J(\ell/m_b)=s$ and divide by $p_s$. Given the real $x$ every orbit is deterministic.

For rational $q$ fix a residue of $N$ modulo its reduced denominator. More generally on any subsequence with $\{Nq\}\to f$ use $d=1-f$, allowing the one-sided limit $d=0$. The void limit at $H\sim z h_N$ will be
~~~math
p e^{-z C(d)w_1}+(1-p)e^{-z C(d)w_0},\qquad z>0. \tag{4}
~~~
The rates are distinct and both weights positive. Its second derivative at zero exceeds the square of its first derivative by $C(d)^2\epsilon^2/[p(1-p)]$. This rules out a single exponential even after a scale change. Distinct defects give distinct limits, so for rational $0<q<1$ there is no full limit at this unadjusted scale.

## 3. Removing few positions from any fixed tuple

**Lemma.** Fix $r,K_0\ge1$, $A>0$, $\log H\asymp N$. For any distinct integers
~~~math
H N^{-A}\le b_1,\ldots,b_r\le H N^A
~~~
take positive times up to $2N$ in each row. One can delete $o(N)$ positions uniformly so that the remaining powers admit no nonzero integer relation with coefficients of modulus at most $K_0$.

**Proof.** In any proposed relation call a largest occupied power $P=b_a^i$ the leader. Ties may be broken arbitrarily. Set $D=r^2+2$. From each row keep only the terms at powers between $P H^{-D}$ and $P$. The discarded absolute sum is at most $2rNK_0 P H^{-D}$. A kept exponent $j$ satisfies $|j-i|=O(1+\log N)$ by taking logs, since $j,i\le2N$ and every $\log b_l=\log H+O(\log N)$. In any one row the kept exponents span at most $2D$ steps for large $N$.

Record $a$, the nonempty rows, their largest occupied kept offsets $d_l=j_l-i$, and the strings of coefficients $h_{l,k}$ from those tops down through $2D$ steps, padding with zeros outside the kept set. There are at most $(1+\log N)^{O_r(1)}$ patterns with constants depending on the fixed parameters. For a given pattern there are $m\le r$ nonempty rows and the necessary approximate equation is
~~~math
\left|\sum_l c_l z_l^i\right|\le 2rNK_0 H^{-D},\qquad
z_l=b_l/b_a,\qquad c_l=b_l^{d_l}\sum_{k=0}^{2D}h_{l,k}b_l^{-k}. \tag{5}
~~~
Crucially $|c_a|\ge1/2$, since $d_a=0$ and $h_{a,0}\ne0$. The other coefficients can be large. No upper bound on them is needed.

Partition the possible $i$ into consecutive blocks of length $\lceil\sqrt N\rceil$. If (5) holds at $m$ distinct indices in a block, subtract the least index $i_0$ from each exponent and absorb $z_l^{i_0}$ in the unknowns. The leader's coefficient is unchanged. The resulting matrix has entries $z_l^{n_j}$ with $0=n_1<\cdots<n_m\le\lceil\sqrt N\rceil$. Its minors are at most $e^{o(N)}$ in absolute value since $N^{-2A}\le z_l\le N^{2A}$. Its determinant in absolute value is at least
~~~math
e^{-o(N)}\prod_{l<k}|z_k-z_l|
\ \ge\ e^{-o(N)} H^{-m(m-1)/2}. \tag{6}
~~~
For completeness sort the positive nodes increasingly and transpose to put nodes in rows. For any increasing nonnegative integer exponents up to $M$, nodes at least $0<\delta\le1$, the determinant is at least $c_m\delta^{mM}$ times their Vandermonde product. Factor the smallest power from the rows, leaving a column of ones. Subtract preceding rows from bottom to top and expand along that column. Each remaining difference is the integral of a derivative over the corresponding consecutive gap. Multilinearity gives the integral of a determinant with increasing nonnegative derivative exponents and positive integer column factors. Apply induction inside the gaps, whose variables are ordered except on null boundaries. If the smallest power was $s$, the extracted factor is at least $\delta^{ms}$ and the remaining exponent bound is $M-s-1$, with $ms+(m-1)(M-s-1)\le mM$. The integral of the smaller Vandermonde is the original Vandermonde divided by $(m-1)!$, by the very same identity with exponents $0,\ldots,m-1$. The one-node case starts the induction. Taking $\delta=N^{-2A}$ proves the first inequality. Integer spacing gives the second.

Cramer's rule now forces $|c_a|\le e^{o(N)}H^{-D+m(m-1)/2}=o(1)$, a contradiction. Thus each block and pattern permits at most $m-1$ leader positions. Delete all possible leaders from all patterns, at most $O(\sqrt N(1+\log N)^{O_r(1)})$ positions. Any remaining relation would already have had its leader on this list, since zeros were always allowed. This proves the lemma.

Keeping just one leading term per row would give an error of roughly $H^{-1}$, inadequate in (6). The longer strings cover mixed lower powers and approximate cancellations, including very close bases, rational ratios and any size of cluster at fixed $r$. No assertion of pairwise independence enters this argument.

## 4. From frequency relations to hit probabilities

In this section $X_b$ denotes instantaneous failure or **truncated** persistence as in §1. Write $a,r(t)$ for the corresponding independent probability and predictor, so $a\asymp a_N$ and $r(t)\asymp a$ uniformly. Take any fixed number $k$ of distinct bases in the range of §3.

**Coarse bound for every tuple.** Uniformly,
~~~math
\mathbb E\prod_{l=1}^k X_{b_l}\le e^{-kNL+o(N)}. \tag{7}
~~~
Fix $\rho<L$ close to $L$. As in [Package A §2](../Index/README.md), round arcs outwards on a sufficiently fine fixed grid and reduce the displacement slightly to $d<\epsilon$ with $I(d)>\rho$ for scans, or $D(p+d\Vert p)>\rho$ for the unchanged fixed arc. Leave positive slack. For each feasible rounded length $v$ choose $t>0$ so the mean of $\exp(t(\mathbf1_A-v-d))$ is below $e^{-\rho}$. Enlarge the arc slightly, convolve its indicator with a Fejér kernel and add the kernel tail bound to majorize the original indicator, including endpoints. The exponential is affine in the indicator, so this gives a positive polynomial majorant with mean still below $e^{-\rho}$. Fix a common degree $K_0$ before §3. Drop time zero and the lemma's positions. For any witnessing length the retained count still exceeds the retained size times $v+d$ by the slack. Thus the product of the corresponding majorants exceeds one. Integration gives just the product of their means since no nontrivial frequency sum vanishes. Union over the finite grid and at most $(1+s_N)^k$ choices of lengths, then take $\rho\uparrow L$. This proves (7).

**Sharp estimate off a sparse set.** For any fixed $B>0$ and nonnegative integer $j$, except for at most $H^{k-1}N^{O(1)}$ ordered tuples,
~~~math
\mathbb E\left[g(x) r(x)^j\prod_{l=1}^k X_{b_l}\right]
=\int_0^1 g(t)r(t)^{k+j}\,dt+O(N^{-B}a^{k+j}). \tag{8}
~~~
Here $g=1$ or the indicator of any fixed interval or its complement. For $k=1$ no exceptions are needed. The predictor factors represent $j$ auxiliary rows with independent post-zero uniforms sharing the actual zeroth point. This representation follows by integration over independent auxiliary variables.

Use the [GF-678 §5](../../phase94/FirstFailure/README.md) independent circular shifts of width $w=N^{-B-12}$, kernel proportional to $|M^{-1}\sum_{l=0}^{M-1}e^{2\pi i l t}|^{2N}$ with $M=\lceil N^{B+14}\rceil$. The degree is $K=N(M-1)$. The geometric sum bound outside $w$ and the lower bound $2^{-2N}/(5M)$ on the integral give probability $e^{-\Omega(N\log N)}$ of any excessive shift. Perturb time zero **once**. A tuple is exceptional if there is a nontrivial relation of degree at most $K$ in each coordinate among the single frequency one and the row frequencies $b_l^i$ at all sampled positive times. Otherwise integrating the finite kernel expansion over $x$ leaves only the constant term. The shifted coordinates are independent uniforms, with the zeroth coordinate common to all rows.

To count exceptions choose a largest occupied power $P=b_a^i$, its signed coefficient and all other rows' leading indices and signed coefficients, allowing zero rows. These choices cost a polynomial. The lower terms, including frequency one, total at most $C_k K P N^A/H$ by geometric summation. For fixed other bases the signed leading term at $b_a$ therefore has to approximate a fixed number with relative error at most $C_k K N^A/H$. If feasible, possible $b_a$ lie in an interval of logarithmic width $O_k(K N^A/(iH))$, thus of polynomial absolute width. A lone row cannot cancel by dominance. This counts even approximate leading relations and proves the claimed bound without enumerating lower coefficients.

For clarity, sandwich each failure indicator between necessity and possibility under coordinate moves of at most $w$ about the shifted points. Under independent uniforms, conditional on one prescribed point the upper probability is $O(a)$ by §1 with one count of slack and arcs enlarged by $2w$, summed over lengths. The integrated difference is $O(N^{-B}a)$. Indeed at length $n$ the probability of possibility together with any point near the cut or a fixed endpoint is $O(nw\,n^\alpha e^{-nL})$ by the one-point bound. Away from wraps, ordered points move by at most $w$, so ambiguity of a scan requires a discrepancy within $2w$ of $\epsilon$. For star use a labeled endpoint and rank, for extreme a directed span between two labels and a count. The length is uniform in either case and constrained to an interval of width $4w$. Conditional on the endpoints, the remaining uniforms must meet the corresponding count less at most two, at cost $O(e^{-nI})$ by Chernoff at displacement $\epsilon-O(1/n)$ and local Lipschitz continuity of $I$. Singletons cannot witness this band for large $n$. Sum over $O(n^3)$ choices and then lengths. For a persistent union ambiguity implies ambiguity at some length. The interval factor $g$ costs another $O(w)$ in integrated width. Multiplying the conditional envelopes and telescoping with the uniform upper bounds proves (8). Auxiliary post-zero coordinates remain independent after shifts. The bad-shift probability is negligible even relative to $a^{k+j}$.

In particular if $\log H=NL+O(\log N)$, summed over **any subset** of these tuples, the errors of replacing joint probabilities by the integrals in (8) are smaller than any prescribed negative power of $N$, choosing $B$ sufficiently large. More precisely this holds for the **sum of absolute errors**, also after dividing out $a^j$. Indeed (7) times the exceptional count gives $e^{-NL+o(N)}$, while the number of all tuples times $a^k$ is polynomial. The same argument allows $\log H$ of a different positive linear rate for a sparse search of size $m=e^{NL+O(\log N)}$ in that range, replacing the exceptional count by $m^{k-1}N^{O(1)}$ since all but one base are chosen in the search.

## 5. The shared point and the void law

**Theorem.** For either time convention, in natural order, $z>0$ and $g$ as in (8),
~~~math
\lim_N \mathbb E[g(x)\mathbf1_{\{a_N F>z\}}]
=\int_0^1 g(t)e^{-zW(t)}\,dt. \tag{9}
~~~
The number of hits up to $\lfloor z/a_N\rfloor$ has the corresponding mixed Poisson limit, with conditional parameter $zW(t)$ in this integral description. Define for an arc $A$ of length $v$ with $v+\epsilon<1$
~~~math
f_A(t)=\frac{v+\epsilon}{v}\mathbf1_A(t)
+\frac{1-v-\epsilon}{1-v}\mathbf1_{A^c}(t).
~~~
The three choices of $W$ are

* fixed positive, $f_J$,
* star, $(f_{[0,p_*)}+f_{[1-p_*,1)})/2$,
* extreme, $1$.

These are bounded, bounded away from zero, and have integral one. The scale $a_N$ is an exact independent-model probability. We do not replace the scan scales by unspecified leading constants.

**Identification of the mixing function.** We prove $r_N/a_N\to W$ in $L^1$. The instantaneous fixed case is (3). Extreme is rotation invariant, including persistence. For the remaining cases use the truncation in §1, whose uniform relative error tends to zero. In the independent experiment, under a hit on the fixed arc or a positive initial star hit, the empirical distribution of the first $N$ points concentrates on $f_A(t)\,dt$, with $A=J$ or $[0,p_*)$ respectively. Here concentration means convergence in probability of masses on each fixed interval.

To see this for star, round the witnessing initial arc outward to the $1/n$ grid at its witnessing length $n$. The new length $v$ requires count fraction at least $v+\epsilon-1/n$. Outside any fixed neighborhood of $p_*$ the rate has a strict gap by [GF-678 §4](../../phase94/FirstFailure/README.md), including near zero and the feasible upper endpoint. Inside a sufficiently small neighborhood, a further fixed upward deviation of the count fraction above $v+\epsilon$ also has a strict gap by monotonicity and continuity of the divergence. For $J$ simply keep $v=p$ and apply the latter argument. Conditional on the count in a deterministic arc, the points inside and outside are independent uniform samples in their respective regions up to relabeling. For a fixed test interval the number in it thus concentrates exponentially about the sum of the two conditional means, by the exponential Markov bound for bounded independent indicators. This mean divided by $n$ tends uniformly to the desired mass as the neighborhoods and count slack shrink. For each prescribed error choose these widths small first. The exceptional probability is bounded by a polynomial times $e^{-n(L+\eta)}$ for some $\eta>0$, using the binomial upper bound $O(e^{-nL})$ for the qualifying count in the central band, and the fixed gaps elsewhere. The union over lengths and grid arcs remains negligible relative to $a_N$. Removing the last $O(\log N)$ points changes empirical masses by $o(1)$. The initial orientation alone has probability at least half the star probability by reflection. This proves the concentration assertion and its reflected version for terminal arcs.

The first $N$ labels are exchangeable under each truncated event, even when its witnessing length is later. Hence the conditional law of point zero has interval masses tending to the stated limits. For the fixed test its density is constant on each of $J,J^c$, proving $L^1$ convergence also for persistence. For the initial orientation the conditional density is nonincreasing, since moving point zero to the left cannot destroy a hit. Its values are uniformly bounded by (1) and reflection. Averages on short intervals to the left and right squeeze its values at continuity points of the limit density, giving $L^1$ convergence by domination. Reflect for the other orientation. The two empirical limits differ on some interval, so simultaneous hits in both orientations cost $o(a_N)$ by the concentration estimates. Their union therefore has the equal-weight average density in the limit. This proves the claim for star.

**Factorial moments and passage to the void.** Omit $b<h_N/N^4$ and truncate persistence with $B$ large. The chance that this changes the count through $z/a_N$ is $o(1)$ by §1. For the remaining count $Z$ and each fixed $k\ge1$, summing (8) and using (7) gives
~~~math
\mathbb E[g(x)(Z)_k]
=(m)_k\int g(t)r(t)^k\,dt+o(1)
\longrightarrow z^k\int g(t)W(t)^k\,dt ,
~~~
where $m$ is the number retained and $(m)_k=m(m-1)\cdots(m-k+1)$. Use (1) and $L^1$ convergence for the powers. The even and odd inclusion-exclusion truncations bound the void on both sides. Their limiting series converges absolutely since $W$ is bounded, yielding (9). For exactly $l$ hits apply the same bounds after choosing $l$ marked hits and excluding all others, using terms $\mathbb E[g(Z)_{l+k}]/(l!k!)$ with alternating signs. The omitted bases and lengths are restored **in probability**. This last step makes no uniform integrability claim for their higher moments.

For the fixed instantaneous test take $g=\mathbf1_J$ or $\mathbf1_{J^c}$ and apply §2, yielding (4) and the two conditional exponential laws. Equivalently $\Pr(\log F-\log h_N>y)$ tends to (4) at $z=e^y$. A reflected Gumbel with arbitrary scale would give survival $\exp(-c z^\beta)$ for some $\beta>0$, whose finite nonzero initial slope forces $\beta=1$, already excluded. Conditioning on a cell means ordinary conditioning on a positive-measure event. Equation (9) does not give a random orbit after prescribing $x$ exactly.

**Optional explicit persistent scale for rational $q$.** Along a fixed residue class put $D_j=k_{N+j}-k_N$ (independent of the representative $N$), and let $S_j$ be an independent Bernoulli-$p$ walk starting at zero. For the persistent fixed test,
~~~math
\lim h_N a_N=
\frac{e^{-\tau d_N}}{\sqrt{2\pi q(1-q)}}
\sum_{l\in\mathbb Z} e^{-\tau l}
\Pr\{\exists j\ge0:l+S_j\ge D_j\}. \tag{10}
~~~
Here $d_N$ is constant on the class. First restrict to $j\le M$ fixed. Condition on the count at $N$ being $k_N+l$. Terms below $-M$ vanish, positive offsets are geometrically dominated and each fixed offset has the displayed Stirling factor. The scaled cost beyond $M$ is $O(e^{-LM/2})$ by §1, uniformly in $N$. Monotone convergence gives the finite series value in (10) and the same tail control for the approximation by a finite horizon. This is a walk in the comparison experiment only.

## 6. Arbitrary orders

**Theorem.** For every prescribed injective list and each of the six tests,
~~~math
\log R=NL-\alpha\log N+O_{\Pr}(1).
\tag{11}
~~~
The probability bounds are uniform in the choice of list, even one predetermined separately at each length. No simultaneous bound for an adaptive choice among all permutations is implied.

Here is the required pair argument. Work at instantaneous length $N$ with $b>c\ge e^{\gamma N}$, with no upper restriction. The single-row shift estimate and (8) for two separated rows still apply. A relation of degree $K$ as in §4 requires opposite leading signs, and
~~~math
|u b^i-v c^j|\le \frac{2K}{c-1}(b^i+c^j),\qquad
1\le u,v\le K,\quad 1\le i,j<N.
~~~
This follows by summing the two lower tails and the single zeroth coefficient. [Package A §4](../Index/README.md) gives $|c-(u b^i/v)^{1/j}|\le32K/j$ for large $N$. Therefore among $m$ bases only $mN^{O(1)}$ ordered pairs can be exceptional. This is a count of **smaller** partners at fixed larger base.

**Uniform strict gain.** For all distinct such bases the joint instantaneous probability is $O(e^{-(L+\eta)N})$ for some $\eta>0$. To prove it set
~~~math
f_v(t)=t(v+\epsilon)-\log(1-v+v e^t).
~~~
At each scan length $v\in[0,1]$, or at the single fixed length, choose finite $t>0$ so that
~~~math
(3/10) f_v(t)+(2/5) f_v(t/2)>L/2.
\tag{12}
~~~
Indeed $f_v(t/2)\ge f_v(t)/2$ by concavity. If the supremum exceeds $L$, use a value above $L$. This includes the impossible lengths and the feasible endpoint for scans. At an interior minimizer or at the fixed feasible length use the optimizer and strict concavity. By continuity and compactness a finite choice gives uniform slack, retained on reducing $\epsilon$ slightly and rounding out to a fixed fine grid as in §4. For each arc take positive polynomial majorants for the two tilts of this reduced displacement, of common fixed degree $K_0$, with means arbitrarily close to the respective exponential means. Allow enough slack also to omit time zero. Denote the two polynomials for each row by full and half according to the tilt.

Match positive powers across rows whenever their log difference is at most $D=\log(4K_0+4)$. This is a matching since within-row gaps exceed $2D$. If there are at most $3N/5$ matches, form two products. Both use half in **both** rows at all unmatched positions. On matched pairs the first product uses full only in the first row and the second full only in the second row. Within either product all log gaps exceed $D$, so a top frequency dominates the geometric sum of lower frequencies. Each integral therefore factors exactly. On joint failure for the chosen arcs the geometric mean of the products exceeds one by the two half-tilt count inequalities. Cauchy–Schwarz bounds its integral by the geometric mean of the factored integrals. For matched fraction $\lambda$ the exponent per row, up to the small chosen errors and $O(1/N)$, is
~~~math
(\lambda/2)f_v(t)+(1-\lambda)f_v(t/2).
~~~
It is smallest at $\lambda=3/5$ on this range. Equation (12) supplies the uniform strict gain.

If there are more matches, two consecutive smaller-row indices $j,j+1$ are matched for large $N$. Their larger-row indices are increasing and differ by exactly one since $2\log b>\log c+2D$. Hence $0<\log(b/c)\le2D$. Now possible leading cancellations at degree $K_0$ satisfy
~~~math
|(i-j)\log b+j\log(b/c)+\log(u/v)|\le 8K_0/(c-1).
~~~
There are boundedly many differences $i-j$ since $\log b\ge\gamma N$. For each difference and $u,v$, spacing $\log(b/c)\ge\log(1+1/c)\ge1/(2c)$ leaves boundedly many $j$. For this case choose fresh full tilts with rate $\rho$ strictly between $L/2$ and $L$ as in §4, and remove from the first row all possible leading indices at their degree. This bounded deletion leaves no relation. Integrate the product of the full majorants on the retained positions. The bound $\log(b/c)\le2D$ is already available independently of this new degree. The joint rate is at least $2\rho$ up to $o(1)$. A finite union proves the gain in both cases.

This covers $b=c^s$ for integers $s\ge2$, as well as general common powers. If $b^i=c^j$ and $(i_0,j_0)$ is the primitive solution, all positive solutions are its multiples, at most $(N-1)/2$ in number since $\max(i_0,j_0)\ge2$. The matching proof also charges nearby powers, without treating such matches as exact shared coordinates.

**Tails.** For an instantaneous count $Z$ on $m$ retained bases let $a,r$ refer to that instantaneous test. Expanding the square about $m r(x)$, the off-diagonal terms use (8), including the auxiliary-row identity for the mixed term. Exceptional pairs cost $mN^{O(1)}e^{-(L+\eta)N}=o(ma)$ and the diagonal costs $O(ma)$. Consequently
~~~math
\mathbb E(Z-mr(x))^2\le C ma+C N^{-5}(ma)^2.
~~~
Among the first $\lfloor t h_N\rfloor$ bases discard those below $e^{\gamma N}$, choosing $\gamma<L$. For $1\le t\le N^C$ with any fixed $C$ there remain $m\asymp t h_N$. The void costs $O(1/t+N^{-5})$ by (1). This bounds the late tail also for persistence. The early tail through $h_N/t$ is $O(1/t)+e^{-\Omega(N)}$ by §1 even for persistence. These bounds prove (11), and Borel–Cantelli gives eventual half-width $(1+\zeta)\log N$ for any fixed $\zeta>0$ almost surely, separately at each prescribed tolerance. Countably many fixed lists may be intersected for this latter conclusion.

**Examples.** For increasing progressions $\log F=\log R+O(1)$. For primes $\log F=\log R+\log N+O_{\Pr}(1)$ by the Chebyshev bounds in GF-678. For $b_j=(j+1)^k$ multiply the log center by $k$, retaining tight error. For $b_j=2^j$ use $\log\log F=\log R+\log\log2$. Interleaving $2^j$ with the increasing nonpowers starting at three still gives (11), despite the recurring shared samples and a potentially much larger previous maximum. The conclusion also applies to arbitrary rearrangements and gaps. Repeated bases must be counted by first appearances as in [Package A §6](../Index/README.md).

In fact the rank version of (9) holds for the progression, primes and fixed $k$-th powers in increasing order. Remove the first $h_N/N^4$ ranks at negligible probability by §1. The rest through $z/a_N$ lie in the polynomial range of §3 with $H=h_N$ for progressions and primes, $H=h_N^k$ for powers. Use the sparse count at the end of §4. We claim only the window for general lists, including powers of a single integer. The comparable-size determinant estimate does not cover those lists. To extend the factorial argument one would need, for each fixed $k\ge3$, negligible summed joint hit mass on the exceptional distinct tuples in a critical prefix (as well as negligible lost model mass), or a substitute void estimate. The pair gain alone does not supply it.

## 7. Prime and residue marks

**Theorem.** In natural order for each of the six tests,
~~~math
\Pr(F\text{ prime})=\Theta(N^{-1}),\qquad
\Pr(F\equiv d\bmod m)\longrightarrow 1/m
\tag{13}
~~~
for every fixed $m\ge1$ and residue $d$. With the classical prime number theorem as **External input**, the first probability is asymptotic to $1/(NL)$. Here $L$ is the corresponding entropy rate. There is no leading residue bias. A first nonzero lower-order residue term is not identified.

**Proof.** Put $h=h_N$, retain integers in $[h/N^4,N^2 h]$, and truncate persistence so that the total omitted probability in this window is $O(N^{-4})$ by §1. Earlier hits cost $O(N^{-4})+e^{-\Omega(N)}$. By §6 the probability of no hit by the upper endpoint is $O(N^{-2})$. In the retained window let $a,r$ be the independent probability and predictor of §4. For a candidate $b$ let $m_b$ now count earlier retained integers and $Z_b$ count their hits. For a set of marks $\mathcal M$ sum $\mathbb E[X_b\mathbf1_{\{Z_b=0\}}]$ over marked candidates.

First work through $Th$ with $T\ge2$ fixed. Inclusion-exclusion through any fixed order $k$ uses terms
~~~math
\sum_{b\in\mathcal M}\mathbb E[X_b (Z_b)_k]/k!
=\sum_{b\in\mathcal M}\binom{m_b}{k}\int r(t)^{k+1}\,dt+O(N^{-B})
~~~
for arbitrarily large fixed $B$, with sums confined to this part of the window. This is (8) summed over tuples with the first base marked and larger than all others. The right side describes independent trials given the auxiliary common point. Its next-order term is at most $C a\,\#\{b\in\mathcal M:b\le Th\}(CT)^k/k!$. Hence after taking $N$ large and then the truncation order large, the marked probability here differs from
~~~math
\sum_{b\in\mathcal M}\int r(t)e^{-b r(t)}\,dt \tag{14}
~~~
by $o(1/N)$ for primes, $o(1)$ for residues. Indeed the prime count is $O_T(h/N)$ by Chebyshev. Replacing $(1-r)^{m_b}$ by $e^{-b r}$ costs $O_T(N^{-4}+1/h)$ relatively by (1).

**Uniform control of late winners.** For $T h\le b\le N^2 h$ one has $m_b\asymp b$. On $Z_b=0$ the fourth power of $Z_b-m_b r(x)$ is at least $(c m_b a)^4$. Thus for any marked subset of this tail the sum of winning probabilities is at most
~~~math
C\sum_b \frac{\mathbb E[X_b (Z_b-m_b r(x))^4]}{(m_b a)^4}
\ \le\ C'\sum_b\frac{a}{(ba)^2}+O(N^{-4}). \tag{15}
~~~
For the second inequality expand the fourth power and write each ordinary power of $Z_b$ as a fixed linear combination of falling factorials by grouping equal indices. After normalizing each predictor factor by $a$, all remaining weights are bounded by a polynomial in $N$. Each ordered tuple appears with the largest entry $b$ specified. The summed absolute error statement following (8), up to five actual rows and four auxiliary rows, permits replacement by the independent common-point model even after these weights. There, conditionally on $t$, $X_b$ has mean $r(t)$ and is independent of a binomial count of mean $\mu=m_b r(t)$. The fourth central moment is at most $\mu+3\mu^2$ by expanding centered independent indicators. This proves (15). On dyadic blocks $[sh,2sh)$ the right sum costs $O(1/(Ns))$ for primes and $O(1/s)$ for all integers by Chebyshev and (1). Summing gives $O(1/(NT))$ and $O(1/T)$ respectively. The same tail estimates apply to (14) by exponential decay, including beyond $N^2 h$.

It follows that (14) summed over **all** prime bases is an additive $o(1/N)$ formula. The bounds $c/h\le r\le C/h$ and the two Chebyshev estimates through $h$ give the lower bound in (13) and, with the tail estimate, the upper bound. For residues the analogous $o(1)$ formula is a geometric sum with step $m$, tending uniformly after summation to $1/m$. For the prime equivalent use precisely the external statement $\pi(X)\sim X/\log X$. On compact subintervals of $(0,\infty)$ the measures $(\log h)/h$ times counting measure on the scaled primes $b/h$ converge on intervals to length. The functions $s\mapsto (h r)e^{-s h r}$ have uniformly bounded derivatives there, so step approximation is uniform in $t$. The part below $\delta h$ costs $O(\delta)$ after scaling by $\log h$ in the limit by Chebyshev, and (15) handles the upper tail. Each limiting integration with parameter $h r$ has total mass one. Therefore the equivalent is $1/\log h\sim1/(NL)$. This last deduction only uses the named prime number theorem, with no claim of a new proof or an independent source audit.

The prime-restricted search in §6 permits **any** earlier nonprime hits. The factor excluding all earlier hits in (14) is necessary for the unrestricted winner. The probability estimate does not settle whether prime winners occur infinitely often almost surely.

## 8. Exact bounded searches

**Finite certificate.** [calculator.py](calculator.py) and [verify.py](verify.py) reproduce [expected.txt](expected.txt) without floating-point or complex arithmetic, random input or optimization-sensitive assertions. The protocol was fixed before the run. It keeps [GF-678 §8](../../phase94/FirstFailure/README.md)'s nine source programs and closed $2^{-256}$ enclosures, $N=8,12$, $\epsilon=1/2$, positive arc $[0,1/4)$, star and extreme, all instantaneous. Each input uses the same four lists.

| List | Prescribed trials | Hits | Censored | Comparisons |
|---|---|---:|---:|---:|
| natural | 2 through 96 | 27 | 27 | 3,258 |
| primes | primes through 96 | 17 | 37 | 964 |
| powers | all proper perfect powers through 96, increasing | 8 | 46 | 530 |
| mixed | alternate $2^j$, $1\le j\le16$, with the 16 largest nonpowers through 96 in decreasing order | 17 | 37 | 1,395 |

Here nonpowers exclude perfect powers with exponent at least two. The mixed search on grid 0 at $N=12$ first fails extreme at rank 22, base 86, with previous maximum 2,048. On the mixed list a last comparison at base 80 can follow base 65,536. The three additional ties cost seven comparisons, giving 219 searches and 6,154 comparisons in all. No protocol comparison was unresolved. These are bounded observations only.

**Inputs.** The four rational controls have numerators $i2^{254}$ plus the floor of $2^{254}\{\sqrt r\}$ with its low bit set, using $i=0,1,2,3$ and $r=3,5,7,11$ respectively. For the curved cylinder take 192 ternary digits twice the binary digit-sum parity of $j$ starting at zero. Enclose the whole cylinder and apply $Y\mapsto\sqrt{1+Y}-1$ monotonically. Integer square roots give outward bounds for it and $\sqrt2$. The other unchanged inputs use the factorial series for $e$ through $1/80!$ with remainder bounded by $2/81!$, $2\,\mathrm{atanh}(1/3)$ for $\ln2$ through power 191 with tail bounded by $2(9/8)/(193\cdot3^{193})$, and $16\arctan(1/5)-4\arctan(1/239)$ for $\pi$ with 80 alternating terms and the next-term bound. All are rounded outward. The verifier checks radicals and odd grid rounding by squaring, reconstructs the ternary word by doubling with the digit complement, evaluates the factorial series backwards through 100, and uses 160 terms each in $4(\arctan(1/2)+\arctan(1/3))$ and $2(\mathrm{atanh}(1/5)+\mathrm{atanh}(1/7))$ with twice the next magnitude as error. The identities follow by tangent addition and $(3/2)(4/3)=2$, with the Machin identity as in GF-678. The independently enclosed values must lie inside the reported boxes.

**Decisions and cost.** The first strict failure, the first unresolved comparison or the list cap ends each search. After checking constant integer parts on the input box, every coordinate is affine. For sorted points $z_j$ indexed from one, the two directional extrema are $\max(j/N-z_j)$ and $\max(z_j-(j-1)/N)$ by one-sided limits. Star takes their maximum and extreme their sum by oscillation. A common endpoint order and maximizing labels certify the affine values throughout. The verifier independently computes powers, checks all order pairs, counts both star directions at every sample and all directed spans for extreme. It checks both endpoints and the midpoint. With order fixed the statistic is a maximum of affine functions, so equality to the endpoint chord at its midpoint proves affinity throughout. Fixed-arc membership must stay decided throughout. Strictly positive lower margin fails, nonpositive upper margin passes. Ambiguous signs, wraps or membership halt the search. Controls check invalid lists and enforce immediate stopping on undecided comparisons.

The transcript lists every order and source enclosure. Each row gives the stopping rank and base, $J=R$ and $b_J$ only on failure, the number passed, maximum **before** the stopping comparison, a witness with zero-based labels and right limits marked by a plus sign, outward signed margin bounds and maximum earlier upper margin in units of $10^{-12}$. A dash for the previous maximum means the prefix is empty. Decisions use exact unrounded rationals. The three bit lengths measure the stopping base, its power at time $N-1$, and the largest such power tried. At $x=1/2$, $N=2$ the regular grid in base two passes both scans at equality. Base three fails extreme and still passes star at equality. At $x=1/8$, $N=4$ the positive test on $(2,4,8)$ passes at equality in base four before failing in base eight. Points at $1/4$ are excluded.

**Replay.** Copy just the two scripts and transcript into an empty directory. Use Python 3.10 or later. Run each command also with the optimization flag before the script name.

~~~sh
python -I -B calculator.py
python -I -B verify.py
python -I -B verify.py --check expected.txt
python -I -B -O verify.py --check expected.txt
~~~

On Windows CPython 3.13.13 in fresh scratch directories both modes returned zero with empty stderr and stdout exactly 37,173 LF bytes, SHA-256
~~~
9443a5b59c49d6318e6fa138319a33afc442641a354b0c6f01566f52dd6c3980
~~~
Elapsed wall times are recorded here separately from deterministic stdout. In ordinary and optimized modes respectively, the calculator took 534 and 475 ms, the default verifier 2,112 and 2,187 ms, and the explicit comparison 2,093 and 2,415 ms. These are observations on one host. In each mode separate copies with the strict sign weakened, prior maximum 65,536 changed to 65,535, rank 2 at base 3 changed to 1, or an earlier upper margin 0 changed to 1 were rejected by the explicit comparison with exit 1, no stdout and “transcript mismatch” on stderr.

## 9. Scope and dependencies

[GF-678 §§4–7](../../phase94/FirstFailure/README.md) and its [D review](../../../reviews/phase94/D-review.md) supply the nearest comparison, including the single-trial scales, the common-point second moment and the earlier prime bound $O(N^{-1/2})$. [Package A](../Index/README.md) supplies the leading arbitrary-order law and oriented partner count. Sections 3–5 here require exact Lebesgue annihilation of nonzero frequencies. No extension of these refinements to the Fourier-tail hypotheses of [GF-674 lower](../../phase94/Fourier/Lower/README.md) and [upper](../../phase94/Fourier/Upper/README.md) is claimed. The arbitrary-order windows are likewise Lebesgue results. They give no effective onset or uniform input precision. No inference about the unchanged named constants, normality, or the benchmark roster follows from §8. The arguments are paper proofs with the separate finite certificate and the indicated external input. No Lean verification, literature priority or independent human peer review is claimed. Cross-model review is not independent human peer review.
