# E0 blind reconstruction · first failures under polynomial Fourier decay

**Paper proof.** Independent first pass from receipt 05d256be909cf3089cf84c827a5b905072cbd24a, verified as the starting HEAD. This argument has not been formalized or independently reviewed. Cross-model review is not independent human peer review.

**Verdict.** All six natural-order distribution laws transfer with the same independent-trial scales. Integrate the common-point predictor against the sampling law $\mu$. The two fixed-interval rates survive, but a component with zero mass disappears. The arbitrary-order tight windows and the natural-order prime and residue conclusions also transfer. The sharp comparison below retains every positive time. Only upper bounds that can afford a loss in the exponent discard early observations.

The references below are to [GF-690, Fluctuations](../../notes/phase95/Fluctuations/README.md) (E), [Index](../../notes/phase95/Index/README.md) (A), [GF-678, FirstFailure](../../notes/phase94/FirstFailure/README.md) (D), and GF-674 [Lower](../../notes/phase94/Fourier/Lower/README.md) and [Upper](../../notes/phase94/Fourier/Upper/README.md). I use the independent-sample estimates there and give the transfer argument here.

## 1. Experiment and conclusions

Fix a Borel probability $\mu$ on the circle, possibly singular, with

~~~math
|\widehat\mu(h)|=\left|\int e^{-2\pi i h x}\,d\mu(x)\right|
\le C |h|^{-\sigma}\qquad (0\ne h\in\mathbb Z)
~~~

for fixed finite $C$ and $\sigma>0$. Sample $x$ once. Use representatives in $[0,1)$, points $y_i=\{b^i x\}$ for integers $b\ge2$, $0\le i<n$, and excess $n^{-1}\sum_{i<n}\mathbf1_A(y_i)-|A|$ on half-open arcs. For each fixed real $0<\epsilon<1$ take one of the following statistics.

* Fixed positive excess on one prescribed $J=[u,v)$ with rational endpoints, $p=v-u>0$, $q=p+\epsilon<1$. If $q\ge1$ failure is impossible and all the failure ranks are infinite.
* Star discrepancy, the supremum of absolute excess over initial intervals, equivalently of positive excess over initial and terminal intervals.
* Extreme discrepancy, the supremum of absolute excess over ordinary intervals, equivalently of positive excess over circular arcs.

Failure is strict excess of the statistic over $\epsilon$. Equality passes. Instantaneous failure uses $n=N$. Persistent failure uses some integer $n\ge N$ at that same base. Each base counts once. Let $R$ be the first failing rank in a prescribed injective list starting at rank one, with $\min\varnothing=\infty$. In natural order $2,3,\ldots$ the winner is $F=R+1$. An infinite winner receives no mark.

Let $a_N$ be the exact probability of the chosen failure on a sequence of independent uniform points, and $r_N(t)$ the same probability with point zero fixed at $t$ and only the later points independently uniform. Thus $\int_0^1 r_N(t)\,dt=a_N$. In the actual experiment every row starts with the **same** $y_0=x\sim\mu$. Given $x$ the orbits are deterministic.

Use natural logs, $D(z\Vert p)=z\log(z/p)+(1-z)\log((1-z)/(1-p))$, $\Phi(p)=D(p+\epsilon\Vert p)$, $p_*$ its unique interior minimizer on $(0,1-\epsilon)$ and $I=\Phi(p_*)$. Set $h=h_N=e^{NL}N^{-\alpha}$. For $|A|=v$ in this domain put

~~~math
f_A(t)=\frac{v+\epsilon}{v}\mathbf1_A(t)
       +\frac{1-v-\epsilon}{1-v}\mathbf1_{A^c}(t).
~~~

The triples $(L,\alpha,W)$ for **both** time conventions are

~~~math
\begin{aligned}
\text{fixed}&:\quad(\Phi(p),-1/2,f_J),\\
\text{star}&:\quad(I,0,(f_{[0,p_*)}+f_{[1-p_*,1)})/2),\\
\text{extreme}&:\quad(I,1,1).
\end{aligned}
~~~

For each fixed $z>0$, integer $l\ge0$, and $g=1$ or the indicator of a fixed interval or its complement, let $Z_N(z)$ count natural-order failures through $\lfloor z/a_N\rfloor$ in base units. Then

~~~math
\begin{aligned}
\mathbb E_\mu[g(x)\mathbf1_{\{Z_N(z)=l\}}]
&\longrightarrow \int g(t)e^{-zW(t)}\frac{(zW(t))^l}{l!}\,d\mu(t),\\
\mathbb E_\mu[g(x)\mathbf1_{\{a_N F>z\}}]
&\longrightarrow \int g(t)e^{-zW(t)}\,d\mu(t).
\end{aligned} \tag{1}
~~~

The rank version holds for increasing primes, a fixed increasing infinite arithmetic progression and the increasing list of $d$-th powers for each fixed integer $d\ge1$, counting through rank $\lfloor z/a_N\rfloor$. For **any** infinite predetermined injective order, even chosen separately for each $N$, uniformly in that order,

~~~math
\log R=NL-\alpha\log N+O_{\Pr_\mu}(1).
\tag{2}
~~~

For each prescribed sequence of such orders and fixed test, the absolute centered error is eventually at most $(1+\zeta)\log N$ almost surely for each $\zeta>0$. Countably many prescribed choices can be intersected. There is no simultaneous assertion over adaptive permutations, no varying tolerance and no full void law claimed here for arbitrary orders.

In unrestricted natural order, for every fixed modulus $m\ge1$ and class $d$,

~~~math
\Pr_\mu(F\equiv d\bmod m)\to 1/m,\qquad
\Pr_\mu(F\text{ prime})=\Theta(1/N).
\tag{3}
~~~

The prime equivalent is $1/(NL)$ using the classical prime number theorem. For the **joint** prime and class mark the equivalent is $1/(\varphi(m)NL)$ for each reduced class using the prime number theorem in arithmetic progressions for fixed modulus. A nonreduced class allows only finitely many primes and costs exponentially little. I treat each prime number theorem as an **External input**. No uniformity in growing moduli is intended.

## 2. The predictor and the lattice

By D §4 and E §§1–2, $a_N\asymp h^{-1}$ and $c a_N\le r_N(t)\le C_1 a_N$ uniformly. The instantaneous bounds allow any fixed bounded count slack and bounded number of prescribed points. The upper bounds follow by rounding outwards on a $1/n$ grid, using the local binomial factor $n^{-1/2}$ and summing the Gaussian in the length near $p_*$ over $O(\sqrt n)$ effective lengths, with $n$ starts for extreme. D §4 gives the matching second-moment lower bound by the geometric-mean tilt. For persistence sum the instantaneous upper bounds and keep the first length for the lower bound. Beyond $N+s$ the independent cost, also with point zero prescribed, is $O(a_N e^{-Ls/2})$.

For $0<\theta<\min(1,\sigma)$ we have the uniform arc estimate

~~~math
\mu(B(t,w))\ll w^\theta,\qquad 0<w<1/2. \tag{4}
~~~

Indeed the Fejér kernel of order $M\asymp 1/w$ with $Mw\le1/4$ is $\gg M$ on that ball after translation (use the sine quotient). Its integral against $\mu$ is at most $1+2C\sum_{j\le M}j^{-\theta}\ll M^{1-\theta}$. Increase the constant for large $w$. In particular $\mu$ has no atoms.

We need $r_N/a_N\to W$ in every finite $L^s(\mu)$, $s\ge1$. Lebesgue convergence alone would leave a gap. Here is the pointwise argument, using the independent experiment of E §5.

* Extreme is invariant under simultaneous circle rotation, so its ratio is identically one. For fixed positive excess the ratio is constant on each of $J,J^c$. For instantaneous failure the conditional mean success fraction tends to $q$ by the geometric binomial tail. Exchangeability gives the two limiting ratios $w_1=q/p$ and $w_0=(1-q)/(1-p)$.
* Truncate persistence at $N+O(\log N)$ with the added horizon tending to infinity. This changes each ratio by $o(1)$ uniformly by the tail bound. Under a fixed hit or an initial-orientation star hit, the empirical law of the first $N$ labels converges on each fixed interval in conditional probability to $f_A(t)\,dt$, with $A=J$ or $[0,p_*)$. Indeed for star round the witnessing initial length up to the $1/n$ grid. Outside a fixed neighborhood of $p_*$ there is a strict entropy gap, including at the feasible endpoint. In that neighborhood an additional fixed upward count deviation also has a gap. For the fixed arc only this second exclusion is needed. Given each deterministic arc count, the remaining allocation within and outside the arc is uniform in its two parts up to relabeling. The count on a test interval deviates from its conditional mean by a fixed fraction with exponentially small probability by the bounded independent indicator bound. The qualifying central counts together cost $O(e^{-nL})$ per arc. Choose the neighborhoods sufficiently small for the required accuracy, then sum over polynomially many arcs and lengths. The resulting error is $o(a_N)$, and removing the last $O(\log N)$ points changes proportions by $o(1)$. Each orientation has probability at least half the star probability by reflection.
* The first $N$ labels remain exchangeable under the truncated events. Thus the conditional distribution of label zero converges on intervals to the indicated density, proving the fixed ratios also for persistence. For the initial orientation its density (the one-point probability divided by the orientation probability) is nonincreasing in $t$. Left and right interval averages squeeze its values at each interior continuity point of the limit. Reflect for terminal hits. On each compact subinterval avoiding $0,p_*,1-p_*,1$ the two orientation densities converge uniformly by monotonicity and the constant limiting values there.
* The overlap of orientations needs its own estimate. Choose an interval on which the two limiting empirical masses differ by $3\Delta>0$. Prescribe **any** first point $t$. Repeat the concentration bound on the other $n-1$ labels, allowing one count of slack in the qualifying grid count. This changes the displacement by $O(1/n)$ and preserves both strict gaps. Conditional allocation applies to the free labels, and restoring the first point and removing the extra times changes the empirical mass by $O((1+\log N)/N)$. For each orientation the probability of its hit together with deviation by at least $\Delta$ from its limiting mass is $\le N^{O(1)}e^{-(I+\eta_0)N}$ for some $\eta_0>0$, uniformly in $t$. A double hit requires one such deviation. This proves a uniform $o(a_N)$ bound for the overlap. Integrating also under length and using reflection gives each orientation probability asymptotic to half the star probability, which yields the half-sum in $W$.

Thus convergence holds off the finite set of possible jumps and the cut, with uniform bounds. Neighborhoods of radius $\delta$ of those points carry $O(\delta^\theta)$ mass by (4). Bounded convergence gives the claimed powers, without assigning a limiting value at a jump. In particular $\int W\,d\mu$ need not be one. For star the weights of the level sets are their $\mu$-masses. The equal coefficients in the half-sum come from reflection in the uniform comparison only.

For the fixed instantaneous test let $k_N=\lfloor Nq\rfloor+1$, $d_N=k_N-Nq=1-\{Nq\}$ and $\tau=\log(q(1-p)/(p(1-q)))$. Stirling at $k_N$ and the decreasing adjacent ratios give

~~~math
h a_N=C(d_N)+o(1),\qquad
C(d)=\frac{e^{-\tau d}}{(1-e^{-\tau})\sqrt{2\pi q(1-q)}}.
\tag{5}
~~~

An integral $Nq$ has defect one. Along $\{Nq\}\to f$ take $d=1-f$, including the one-sided limit zero. With $\beta=\mu(J)$ the survival at $F>zh$ tends to

~~~math
\beta e^{-zC(d)w_1}+(1-\beta)e^{-zC(d)w_0}.
\tag{6}
~~~

This follows from (1) by squeezing moving thresholds. For $\log F-\log h$ substitute $z=e^y$. The two cells separately give the corresponding conditional laws only for cells of positive mass. When $0<\beta<1$ the curvature at zero exceeds the squared slope by $C(d)^2\beta(1-\beta)(w_1-w_0)^2$. The finite nonzero slope also forces exponent one in any candidate $\exp(-c z^\nu)$. When $\beta=0$ or $1$ there is just one exponential, hence one reflected Gumbel on the log scale. Distinct instantaneous defects still give distinct limits in all cases. The support restriction is genuine whenever a singular decaying law is available. Multiplying a translate by a smooth nonnegative bump inside the desired open cell with positive integral and renormalizing preserves singularity and polynomial decay by convolution with rapidly decreasing coefficients.

For rational $q$ and persistent fixed failure, along each residue of $N$ modulo its reduced denominator replace $C(d)$ in (6) by

~~~math
\frac{e^{-\tau d_N}}{\sqrt{2\pi q(1-q)}}\,
\sum_{\ell\in\mathbb Z} e^{-\tau\ell}
 \Pr\{\exists j\ge0:\ell+S_j\ge k_{N+j}-k_N\},
~~~

where $S_j$ is a Bernoulli-$p$ walk from zero. This is E §5's independent scale. For a fixed horizon $M$ condition on the count $k_N+\ell$ at time $N$. Offsets below $-M$ vanish, positive ones are geometrically dominated, and (5)'s local mass calculation gives each summand. The scaled cost after $M$ is $O(e^{-LM/2})$. No replacement of the exact scan scales by unknown constants is required.

## 3. Small bases and long times

We need errors smaller than $1/N$ for the prime mark. Almost-sure eventual passage at finitely many bases alone gives no such estimate. Here is a uniform exponential bound even at base two.

Use the fixed-grid positive trigonometric majorants of Lower §§3–4 and A §2. For any $0<\rho<L$ round witnessing scan arcs outwards to a sufficiently fine fixed grid (leave $J$ unchanged). Choose a slightly reduced displacement $d<\epsilon$ with entropy still above $\rho$ and positive remaining slack after rounding. For each feasible arc of length $v$ choose a finite $t>0$ with

~~~math
t(v+d)-\log(1-v+v e^t)>\rho .
~~~

The positive function $\exp(t(\mathbf1_A-v-d))$ has a positive polynomial majorant of mean below $e^{-\rho}$ by enlarging $A$, convolving its indicator with a Fejér kernel and adding the kernel tail before the affine transformation. This covers included and limiting endpoints. Let $K_0,C_0\ge1$ bound degrees and absolute coefficient sums for this finite family. Dropping the first $s=\lfloor\delta n\rfloor$ positions for fixed sufficiently small $\delta>0$ still leaves excess above $d$ on the retained positions of a witness.

Split those positions by their time residues modulo a fixed integer $D_0$. Some class of length $l=(1-\delta)n/D_0+O(1)$ has excess above $d$. Choose $2^{D_0}>K_0$. Every nonzero frequency row on that class has absolute frequency at least $b^s$ by factoring the lowest power and reducing modulo $b^{D_0}$. Integration of its majorant product bounds the class probability by

~~~math
e^{-\rho l}+ C C_0^l b^{-\sigma s}.
~~~

Taking $D_0$ large enough that $\log(C_0)/D_0<\sigma\delta\log 2/2$ and summing over the fixed classes and arcs yields $O(e^{-c_0 n})$ uniformly in **all** $b\ge2$. Fix $0<\gamma<\min(c_0,L)/2$. Summing over $n\ge N$ and $b<e^{\gamma N}$ now costs $e^{-\Omega(N)}$.

For $b\ge e^{\gamma N}$ and $n>3N$ take fresh parameters with $(1-\delta)\rho>L/2$ and one class. The second term is $\le C\exp(n\log C_0-\sigma\gamma N\delta n/2)$ eventually. Thus the entire tail costs $O(e^{-3NL/2})$ per base. For $N\le n\le3N$ the one-row result of §4 at length $n$ applies with lower exponent $\gamma/3$ and gives $O(n^\alpha e^{-nL})$. Therefore the full persistent probability is $O(1/h)$ per large base, and for any fixed $B>0$ the part beyond $N+s_N$, $s_N=\lceil C_B\log N\rceil$, is $O(N^{-B}/h)$ by choosing $C_B$ large. The proof of §4 uses only independent tails and finite horizons. We truncate **before** forming moments and restore by a union bound over bases.

## 4. Sharp comparison with the common point retained

Write $X_b$ for instantaneous or truncated persistent failure, and $a,r$ for its independent probability and predictor. Thus $r(t)\asymp a\asymp a_N$. Fix $k\ge1$, $j\ge0$ integers and $B>0$. Use distinct $b_l\ge e^{\gamma N}$, sampled through the relevant times $i\le N+s_N-1<2N$. All constants may depend on these fixed parameters and $\mu$. The same proof works for any fixed positive lower exponent in place of $\gamma$.

Choose $w=N^{-D_1}$ with $D_1\theta>B+12$ and $D_1>2$, $M=\lceil N^{D_1+2}\rceil$, $K=N(M-1)$. Use independent shifts of density $\psi$ proportional to

~~~math
\left|M^{-1}\sum_{m=0}^{M-1}e^{2\pi i m t}\right|^{2N}.
~~~

Its degree is $K$, each Fourier coefficient has modulus at most one, and the chance any of $O(N)$ shifts exceeds $w$ in circular distance is $e^{-\Omega(N\log N)}$. Indeed the unnormalized integral is at least $2^{-2N}/(5M)$ by the real part near zero and the integrand outside is at most $(2Mw)^{-2N}$. Shift the common point **once**. Append $j$ independent auxiliary rows of post-zero uniforms sharing this point before shifting. They represent $r(x)^j$.

Fix a small $0<\xi<\gamma/2$, to be reduced in §6. A tuple is exceptional if for some integer coefficients of magnitude at most $K$, with at least one positive-time coefficient nonzero and $d$ the largest **time index** occupied anywhere,

~~~math
\left|h_0+\sum_{l=1}^k\sum_{i\ge1}h_{li} b_l^i\right|
< e^{\xi Nd}.
\tag{7}
~~~

A single row is always good for large $N$ by dominance of the highest power. On good tuples expand the joint density of the shifted coordinates with respect to product length. Writing $\widehat\psi$ with the same sign convention as $\widehat\mu$, the coefficient at $(h_0,(h_{li}))$ on the common and actual coordinates is

~~~math
\widehat\psi(h_0)\prod_{l,i}\widehat\psi(h_{li})\,
\widehat\mu\left(h_0+\sum_{l,i}h_{li} b_l^i\right).
~~~

Terms supported on the zero coordinate alone sum to $(\mu*\psi)(t)$, constant in all other coordinates. Auxiliary positive times are already independent uniforms. The remaining density has sup norm at most

~~~math
C\sum_{d=1}^{2N}(2K+1)^{kd+1}e^{-\sigma\xi Nd}
\le e^{-c_1N}
\tag{8}
~~~

for some $c_1>0$ since $\log K=O(\log N)$. This estimate groups by the actual last occupied time. Using the whole box at the weakest frequency would lose $e^{O(N\log N)}$.

Here is why even $c_1\ll kL$ suffices. At a shifted configuration set the upper envelope of each indicator to one if some coordinate moves of radius at most $w$ realize the event, and set the lower one to one if every such choice does. Take their products, including the analogous envelopes of $g$. They bound the original product except on the bad-shift event. These finite-horizon tests have measurable envelopes by splitting into order and wrap choices and eliminating linear inequalities. For every fixed shifted first point, the uniform post-zero volume of one upper event is $O(a)$ by D §4 with one count slack and arcs enlarged at both ends by $2w$, then summed over lengths. For star there are still two orientations per grid length even if enlargement crosses the cut. Consequently the **length volume** of the product support is $O(a^{k+j})$. Integrating (8) there costs $O(e^{-c_1N}a^{k+j})$. A global total variation error of order $e^{-c_1N}$ used without this volume would not suffice.

For the main density $(\mu*\psi)(t)$ couple its first point to $t_0\sim\mu$ with the same single shift. Keep the independent post-zero uniforms unchanged. Outside the bad shift the envelopes about the shifted first point are bracketed by envelopes of radius $2w$ about the unshifted model. The following estimates control ambiguity under this latter model.

* Near a cut or fixed endpoint, the prescribed label costs $O(w^\theta a)$ by (4) and the uniform upper bound. A free label costs $O(wa)$ by integrating that label and using the upper bound with two labels fixed. Sum over labels. This covers all fixed-test ambiguity. The two ends of $g$ cost $O(w^\theta)$ times the product upper bound.
* Away from wraps, order statistics move at most $2w$, so star or extreme ambiguity at length $n$ implies distance at most $4w$ from $\epsilon$ by the one-sided order-statistic formulas in D §5. For star a labeled endpoint, orientation and count $u$ then have span length $\ell$ satisfying $|u/n-\ell-\epsilon|\le4w$. For extreme use the directed span of two distinct labels and the count including endpoints by limits. Singletons are too small eventually and ties have probability zero. There are $O(n^3)$ choices. The span condition costs $O(w^\theta)$ for the star endpoint at label zero by (4), and $O(w)$ for any free star endpoint or extreme span since at least one endpoint is free. Given the endpoints and label zero, the remaining independent points must supply at least $u-3$ hits. The binomial Chernoff bound at displacement $\epsilon-O(1/n)$ costs $O(e^{-nI})$ by local Lipschitz continuity of the entropy minimum (A §1). Impossible counts cost zero.
* Ambiguity of a persistent union entails ambiguity at some length. Summing these costs gives $O(N^{-B}a)$ for one row. For products telescope the envelopes conditional on $t_0$, bounding each other row uniformly by $O(a)$ before integrating the ambiguous factor. The bad-shift probability is smaller than $N^{-B}a^{k+j}$.

This proves, on the good tuples,

~~~math
\mathbb E_\mu\!\left[g(x)r(x)^j\prod_{l=1}^k X_{b_l}\right]
=\int g(t)r(t)^{k+j}\,d\mu(t)+O(N^{-B}a^{k+j}).
\tag{9}
~~~

In particular the normalized mean of the full natural count $Z_H$ through integer $H\asymp h$ is

~~~math
\frac{h}{H-1}\mathbb E_\mu[g(x)Z_H]
=h a_N\int gW\,d\mu+o(1)
~~~

by §§2–3 and $k=1$. For fixed instantaneous failure (5) gives multiplier $\beta w_1+(1-\beta)w_0$ for $g=1$, or $w_s$ after conditioning on a positive-mass cell $s$. Exactly, if $D_2$ clears the endpoints and $m_b=D_2 b^{N-1}$, sum $\mu([\ell/m_b,(\ell+1)/m_b))$ over $0\le\ell<m_b$ whose left endpoint gives at least $k_N$ hits, then sum over $2\le b\le H$. This gives $\mathbb E_\mu Z_H$ because the indicator is constant on each such cell. Equal cell weights and digit independence even at denominator multiples cannot be assumed for $\mu$.

## 5. Comparable bases and factorial moments

Consider any search set of size $M_0\le e^{NL}N^{O(1)}$ in $[H N^{-A},H N^A]$, with fixed $A$, $\log H\asymp N$ and $H N^{-A}\ge e^{\gamma N}$ (decrease $\gamma$ if needed). For fixed $k$ the number of exceptional ordered distinct tuples is at most

~~~math
M_0^{k-1}N^{O(1)}(1+e^{\xi N}).
\tag{10}
~~~

Choose a largest occupied power $P=b_a^i$, all row tops and signed top coefficients, allowing empty rows. There are polynomially many patterns. With $B_0=H N^{-A}$ the lower terms including $h_0$ have total modulus $O_k(KP/B_0)$. For $d\ge2$, $P\ge B_0^d$ implies $e^{\xi Nd}\le P/B_0$. Thus for fixed other bases the leading term at $b_a$ approximates a fixed number with relative error $O_k(K/B_0)$. Its feasible logarithmic width in $b_a$ is $O_k(K/(iB_0))$, giving polynomial absolute width. For $d=1$ the extra error in (7) is additive $e^{\xi N}$ in a linear equation with nonzero integer slope. This gives (10) without enumerating long strings of lower coefficients.

**Uniform upper bound, including exceptions.** For every distinct tuple in this range,

~~~math
\mathbb E_\mu\prod_l X_{b_l}\le e^{-kNL+o(N)} .
\tag{11}
~~~

For fixed $\rho<L$ close to $L$ use the majorants of §3. Remove times $i<s=\lceil\sqrt N\rceil$ and put $T=e^{\gamma Ns/2}$. We can remove a further $o(N)$ positions so that every remaining nontrivial sum at the fixed majorant degree $K_0$ has modulus at least $T$. Here are the details adapting E §3 to a residual.

For a proposed smaller sum let $P=b_a^i$ lead, put $D_3=k^2+2$ and retain only occupied powers in $[P H^{-D_3},P]$. All earlier terms together contribute at most $2kNK_0 P H^{-D_3}$ in modulus, and $T/P\le e^{-\gamma Ns/2}\le H^{-D_3}$ eventually. Each retained row top has exponent $i+d_l$ with $|d_l|=O(1+\log N)$ by comparing logs, and each string has span at most $2D_3$. Record the leader row, occupied rows, offsets and strings of signed coefficients padded by zeros. There are $(1+\log N)^{O_k(1)}$ patterns for fixed degree. Each requires

~~~math
\left|\sum_l c_l z_l^i\right|\ll NK_0 H^{-D_3},\quad
z_l=b_l/b_a,\quad
c_l=b_l^{d_l}\sum_{u=0}^{2D_3}h_{l,u} b_l^{-u},
\qquad |c_a|\ge1/2 .
~~~

If a pattern with $m$ rows occurs at $m$ distinct leader indices in a block of length $s$, absorb the smallest exponent $i_0$ into each unknown $c_l z_l^{i_0}$. The leader is unchanged. The resulting matrix of powers with exponents between zero and $s$ has minors at most $e^{o(N)}$ and determinant of modulus at least

~~~math
e^{-o(N)}\prod_{l<l'}|z_l-z_{l'}|
\ge e^{-o(N)}H^{-m(m-1)/2}.
~~~

This is the generalized Vandermonde inequality proved in E §3 by integrating successive row differences, with nodes in $[N^{-2A},N^{2A}]$, lower factor $\gg_m (N^{-2A})^{ms}$ and spacing at least $1/(H N^A)$. Cramer's rule forces $|c_a|=o(1)$, impossible. Delete every possible leader, at most $O(\sqrt N(1+\log N)^{O_k(1)})$ positions. A residual on the remaining positions would have been included since zeros were allowed throughout.

For fixed witnessing arcs and lengths, slack after rounding absorbs all deletions. The majorant product exceeds one on the joint event. Its integral is bounded by the product of means plus $C C_0^{2kN}T^{-\sigma}$, the latter superexponentially small. The first term is at most $\exp(-k\rho N+o(N))$. Sum over the fixed grid and polynomially many lengths and let $\rho$ increase to $L$. This proves (11).

Choose $\xi<L$ as well. By (10)–(11) the exceptional mass, including the lost model mass, is at most $e^{-(L-\xi)N+o(N)}$ after dividing by $a^j$, since $r/a$ is bounded. On good tuples $M_0^k a^k$ is polynomial. Thus **the sum of absolute errors** in (9) over any subset of these tuples, divided by $a^j$, is $O(N^{-P_0})$ for every fixed $P_0>0$ by taking $B$ large. This also permits fixed polynomial weights with the corresponding increase in $B$.

For (1) discard the first $\lfloor h/N^4\rfloor$ ranks. Their hit probability is $O(N^{-4})+e^{-\Omega(N)}$ by §3. Through rank $z/a_N+O(1)$ the remaining bases lie in the required range with $H=h$ for natural order, progressions and primes (D §2 gives the Chebyshev bounds), and $H=h^d$ for $d$-th powers. Truncate persistence as in §3. For the remaining count $Z$ on $M_0$ ranks, with $(Z)_k$ the falling factorial,

~~~math
\mathbb E_\mu[g(x)(Z)_k]=(M_0)_k\int g r^k\,d\mu+o(1)
\longrightarrow z^k\int g W^k\,d\mu .
~~~

Here $M_0 a\to z$ and §2 applies to $r/a$. The two Bonferroni bounds for exactly $l$ hits use alternating terms $\mathbb E_\mu[g(Z)_{l+k}]/(l!k!)$ by choosing $l$ hits and excluding all others. The limiting series converges absolutely by boundedness of $W$. Let the truncation order increase after $N$ to obtain (1), restoring omitted bases and times in probability only. This proves factorial moments for the retained truncated count and makes no uniform integrability claim for the omitted contribution.

## 6. Pairs without a size ceiling

For (2) it suffices to control instantaneous pairs. Let $b>c\ge e^{\gamma N}$. A near relation (7) must involve both rows with opposite leading signs. For $d=\max(i,j)\ge2$ the residual is at most $\max(b^i,c^j)/c$ since $\max(b^i,c^j)\ge c^d$. As in A §4, with $1\le u,v\le K$,

~~~math
|ub^i-vc^j|\ll (K/c)(b^i+c^j)
\quad\Longrightarrow\quad
|c-(ub^i/v)^{1/j}|\ll K/j .
~~~

Indeed the ratio of the larger leading term to the smaller is $1+O(K/c)$, and taking the $j$-th root uses Bernoulli's inequality. When $d=1$ the linear equation permits width $O(K+e^{\xi N})$ at fixed $b,u,v$. Thus among $M_0$ arbitrary bases the number of exceptional ordered pairs is at most $M_0 N^{O(1)}(1+e^{\xi N})$. This counts smaller partners at fixed larger base.

**Strict gain.** Uniformly for all such distinct pairs, the instantaneous joint probability is $O(e^{-(L+\eta)N})$ for some $\eta>0$ independent of $\xi$. Adapt E §6, again omitting $i<s=\lceil\sqrt N\rceil$ and requiring residual at least $T=e^{\gamma Ns/2}$. Write

~~~math
f_v(t)=t(v+\epsilon)-\log(1-v+v e^t)
~~~

in this paragraph for the tilt exponent at length $v$. For every scan length in $[0,1]$ or the fixed feasible length there is finite $t>0$ with

~~~math
(3/10)f_v(t)+(2/5)f_v(t/2)>L/2.
~~~

Concavity gives $f_v(t/2)\ge f_v(t)/2$ when a value above $L$ is available, including the infeasible and boundary lengths. At an interior optimum with supremum $L$ use strict concavity at the maximizing tilt. Compactness gives finitely many choices and uniform slack, retained under slight displacement reduction, fixed fine rounding and positive polynomial majorization at both tilts as in §3. Write $K_0$ for their common degree.

Match retained powers across rows if their logs differ by at most $D_4=\log(4K_0+4)$. Within-row gaps exceed $2D_4$, so this is a matching.

* With at most $3N/5$ matches use two products. Both use half tilt on all unmatched positions of both rows. On each matched pair product one uses only the first row at full tilt and product two only the second row at full tilt. Their geometric mean exceeds one on joint failure for these witnesses. Within either product all log gaps exceed $D_4$, so a nonzero frequency has modulus at least half its leading power by geometric summation, hence at least $T$. Each integral differs from the product of means by at most $C C_0^{2N}T^{-\sigma}$ for a fixed coefficient bound $C_0$. Apply Cauchy–Schwarz. At match count $\lambda N$ the exponent per row per $N$, up to the chosen small losses and $o(1)$, is $(\lambda/2) f_v(t)+(1-\lambda) f_v(t/2)$. Its minimum on this range occurs at $3/5$, giving a strict gain in the sum.
* Otherwise two consecutive smaller-row indices are matched. Their larger-row indices increase by exactly one since $2\log b>\log c+2D_4$. Hence $0<\log(b/c)\le2D_4$. Choose fresh full majorants with mean below $e^{-\rho}$ for $L/2<\rho<L$ and degree $K_1$. Any nontrivial sum of modulus below $T$ needs both leaders and satisfies
  $|(i-j)\log b+j\log(b/c)+\log(u/v)|\ll K_1/c$
  for $1\le u,v\le K_1$. Indeed $T\le c^{s-1}$ and both rows start at $s$, so the residual fits the same geometric tail estimate. Only boundedly many differences $i-j$ are possible because $\log b\ge\gamma N$. At fixed difference and coefficients the spacing $\log(b/c)\ge1/(2c)$ leaves boundedly many $j$. Delete all such leading indices from the first row. The remaining product has the same negligible integration error and rate $2\rho-o(1)$.

The finite union over witness arcs proves the gain. Now fix $0<\xi<\min(\gamma/2,L,\eta)$ in (7). This order of choices makes the exceptional pair cost $o(M_0 a)$.

With $a,r$ now instantaneous, expand the square about $M_0r(x)$ for the count $Z$ on these $M_0$ bases. Use (9) for good pairs and for the single mixed term with $j=1$. The diagonal costs $O(M_0 a)$, and exceptional pairs cost at most their number times $O(e^{-(L+\eta)N}+a^2)$. Consequently

~~~math
\mathbb E_\mu(Z-M_0 r(x))^2\ll M_0 a+N^{-5}(M_0 a)^2 .
~~~

Among the first $\lfloor t h\rfloor$ ranks discard bases below $e^{\gamma N}$, leaving $M_0\asymp t h$ for $1\le t\le N^A$ with any fixed $A>0$. Since $r\gg a$, a void costs $O(1/t+N^{-5})$, also an upper bound on the persistent void. The chance of a hit by rank $h/t$ is $O(1/t)+e^{-\Omega(N)}$ by §3. These are (2) and its almost-sure assertion by taking $t=N^{1+\zeta}$ and applying Borel–Cantelli. Pair control alone does not bound arbitrary-order exceptional tuples of every fixed size.

## 7. Marks on the unrestricted winner

Retain natural bases $h/N^4\le b\le N^2h$ and truncate persistence with total error $O(N^{-4})$ there. Earlier hits cost $O(N^{-4})+e^{-\Omega(N)}$ and the late void is $O(N^{-2})$ by §6. Write $m_b$ for the number of earlier retained bases and $Z_b$ for their truncated hit count. Use $a,r$ for this test, truncated if persistent. For a mark set $\mathcal M$, the desired sum in the window is $\sum_{b\in\mathcal M}\mathbb E_\mu[X_b\mathbf1_{\{Z_b=0\}}]$. All earlier bases, including unmarked ones, enter $Z_b$.

First restrict to $b\le T_0 h$ for fixed $T_0\ge2$. For each fixed inclusion-exclusion order $k$, §5 gives, over the marked candidates here,

~~~math
\sum_b\mathbb E_\mu[X_b (Z_b)_k]/k!
=\sum_b\binom{m_b}{k}\int r^{k+1}\,d\mu+O(N^{-P_0})
~~~

for arbitrarily large fixed $P_0$. The right main terms are those of the model with independent Bernoulli trials given the common point. Its order-$k$ term is at most $C a\,\#\{b\in\mathcal M:b\le T_0 h\}(C T_0)^k/k!$. For primes the count is $O_{T_0}(h/N)$ by D §2, and for residues it is $O_{T_0}(h)$. Taking $N$ large and then $k$ large in the two Bonferroni bounds gives errors $o(1/N)$ and $o(1)$ respectively in replacing the sum by $\sum_b\int r(1-r)^{m_b}\,d\mu$. Replacing the power by $e^{-br}$ costs $O_{T_0}(N^{-4}+1/h)$ relatively, since $m_b=b+O(h/N^4+1)$.

For $T_0h\le b\le N^2 h$ one has $m_b\asymp b$. On the void $|Z_b-m_b r(x)|\gg m_b a$. Hence the marked tail costs at most

~~~math
C\sum_b \frac{\mathbb E_\mu[X_b(Z_b-m_b r(x))^4]}{(m_b a)^4}
\ll \sum_b\frac{a}{(ba)^2}+O(N^{-4}).
\tag{12}
~~~

To justify replacement in this signed expansion, group repeated indices of each power of $Z_b$ into falling factorials. A term with $r^j$ has weight bounded after extracting $a^j$ by a constant times $(m_b a)^{j-4}$, bounded here. The candidate is the largest tuple entry. Thus §5's summed **absolute** errors apply with at most five actual and four auxiliary rows. In the model, conditionally on $t$, $X_b$ has mean $r(t)$ and is independent of the binomial count with mean $u=m_b r(t)$. Its fourth central moment is at most $u+3u^2$ by expanding the centered summands, which proves (12). On $[s h,2s h)$ this costs $O(1/(Ns))$ for primes and $O(1/s)$ for all integers, apart from the single summed error. Dyadic summation gives $O(1/(NT_0))$ and $O(1/T_0)$. The exponential model sum has the same tail bounds through infinity since $c/h\le r\le C_1/h$.

Let $T_0\to\infty$. Including the negligible lower range, the answer is

~~~math
\Pr_\mu(F\in\mathcal M)
=\sum_{\substack{b\ge2\\ b\in\mathcal M}}
  \int r(t)e^{-b r(t)}\,d\mu(t)
+\begin{cases}
o(1/N)&\mathcal M\text{ the primes or primes in a fixed class},\\
o(1)&\mathcal M\text{ a fixed residue class}.
\end{cases}
\tag{13}
~~~

For a residue class the geometric sum tends uniformly to $1/m$. For primes, Chebyshev lower and upper counts and the bounds on $h r$ give $\Theta(1/N)$. For the equivalent, assume $\pi(X)\sim X/\log X$. On compact subintervals of $(0,\infty)$ the scaled prime counting measure $(\log h)/h\sum_{b\ {\rm prime}}\delta_{b/h}$ tends on intervals to length. Step approximation is uniform for $u e^{-us}$ with $u=h r(t)$ in a fixed positive compact interval. The lower omitted range $b<\delta h$ contributes $O(\delta)$ in the scaled limit by Chebyshev and the upper tail is controlled above. Since $\int_0^\infty u e^{-us}\,ds=1$, the answer is $1/\log h\sim1/(NL)$ regardless of the distribution of $u$. The same calculation using $\pi(X;m,d)\sim X/(\varphi(m)\log X)$ gives the joint reduced-class assertion. For a nonreduced class use §3 on the finitely many possible prime divisors of $m$. This separates ordinary residue marks from prime marks and both from a search restricted to primes.

## 8. Strongest objection and dependencies

The dangerous step is (9) at small $\sigma$. Even at time one, close bases can leave bounded residuals. Exact nonresonance does not imply a useful Fourier saving. A single uniform cutoff across the whole polynomial-degree box can lose more than the exponential rarity of all hits. Dropping a growing initial segment to improve that cutoff would change the prefactor. The proof instead allows a loss $e^{\xi N}$ in the exceptional count, pays for it by (11) or the independent strict pair gain, and uses the last occupied time in (8). It integrates the remaining density error only over the rare event volume. Terms supported entirely at time zero survive. The small-ball bound and the prescribed-label overlap estimate separately protect the two passages involving singular boundary mass. None of these arguments conditions the actual positive-time orbit on an exact point and declares it random.

The substantive inherited paper inputs are D §§2, 4–5 for prime counts, independent scan costs and endpoint formulas, E §§2–3, 5–7 for the lattice, determinant inequality and the comparison arguments adapted above, and A §§1–4 and Lower §§3–4 for entropy, majorants and partner counting. Upper §§3–5 give the earlier coefficient-versus-decay argument with a time cut, useful for coarse estimates only here. The only prime asymptotics used beyond the elementary bounds are the two named external inputs in §7. The ordinary prime number theorem alone is sufficient for the unrestricted prime equivalent. It does not by itself supply equidistribution of primes among reduced classes. No claim is made for slower Fourier tails, a common onset across tolerances, a full distribution in unbounded arbitrary orders, a lower-order residue term or infinitely many prime winners almost surely. This is a paper argument for fixed laws and tests. It changes no finite certificate or benchmark status.
