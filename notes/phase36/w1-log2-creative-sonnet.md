# Phase 36 Wave I, Track E: representations, marked entropy and multi-clock couplings for ln 2

Baseline `4f395ec6d521132d9c0a890c9ed2c083138691c0` (repaired per [R4 review](reviews/r4-sonnet-tracks-be-sol.md)). The note is the output of one Claude Sonnet 5.5 sub-agent. Its proofs have grade **Paper proof**. Its numerical sandwiches and exact replays have grade **Finite certificate**. Hypotheses that are not proved are labelled **Conditional**, **External input** or **Open**. Floating-point entropy scans appear only in the exploration lines marked *exploratory*. They are not used by any proof and carry no evidential status. Cross-model review is not independent human peer review. No result below enters the registry, the benchmark suite, the README or the site.

The proofs concern the abstract marked model of Phase 35 §2 and its family extensions. For the pair Taylor–atanh the actual clock law is GF-100/GF-156. For the new three-path family of §5 the actual clock law is proved here from the same recipe. For every path involving the primes 5 or 7 the actual joint clock law is **Open**, and the results for those paths are **Conditional**. [Phase 35 §2](../phase35/classical-intersections.md#2-the-full-taylor-atanh-comparison-restricts-successive-packets) · [GF-123 control](../phase33/marked-survivor.md) · [GF-100 clock law](../phase31/marked-coupling.md#the-natural-pair-has-two-clocks) · [Barrier atlas](../../docs/atlas/barriers.toml)

## 0. Results

| Label | Statement | Grade |
|---|---|---|
| E1 | For $a=1/u\in(7/8,1)$ the zero-disagreement joinings of the Taylor–atanh pair other than $\delta_{1^\infty}$ are exactly the joinings supported on the moving-hole subshift $y_n<H(z_n)$. Ones are isolated and sit on the $C$ window. The ceiling does not depend on $u$. | Paper proof |
| E2 | The zero-disagreement entropy ceiling $h^*$ of the Taylor–atanh pair satisfies $0.176539\le h^*\le0.210727$ nats (strict outward bounds), that is $[0.25469,\,0.30402]$ bits. The new lower bound is $\log_9(7/4)\ln2$. | Paper proof; numbers Finite certificate |
| E3 | For every finite family $F$ of lower-frontier paths containing the Taylor path and the atanh path, $\nu(m_F>4/7)\ln2\le h^*_F\le\nu(m_F>1/2)\ln2$, and $h^*_F>0$ iff $\nu(m_F>1/2)>0$. Here $m_F$ is the least threshold and $\nu$ is the mark law. | Paper proof |
| E4 | The Mercator path for $\ln\frac32+\ln\frac43$ has the ternary clock $z'=2z+\log_3\frac43$ and a binary parity clock. The three-path family Taylor, atanh(1/3), Mercator-3,4 therefore has a **provable** joint clock law (with equality-graph transfer via Poincaré recurrence). Its ceiling is slice dependent: by exact logarithms, at the tabulated $u\in\{1.01,1.05,1.10,1.14\}$ it satisfies $0.068442<h^*<0.169415$ nats, always below the pair's $0.210727$. | Paper proof; numbers Finite certificate |
| E5 | If a path has threshold $\le1/2$ everywhere, the ceiling with the Taylor path is exactly $0$ in the abstract model. Ceilings are therefore a property of path design, not of arithmetic. | Paper proof |
| E6 | Under $(H_{\sigma,K})$ the sharp coefficient for $D_6(N)/(\log_2 N)^2$ is $1/(2\log_2 K_{\mathrm{eff}})$ with $K_{\mathrm{eff}}=1+(K-1)/(1+\sigma)$ (reducing to $1/(2\log_2 K)$ at $\sigma=0$, and strictly larger when $\sigma>0$); it is optimal whenever $K_{\mathrm{eff}}>1+\sigma$ (covering both GF-171 pairs). No window family with $O(\log n)$ windows per transition beats $(\log N)^2$ from $(H_{\sigma,K})$. | Paper proof; Finite certificate |
| E7 | Under joint equidistribution of the clocks of $2\,\mathrm{atanh}(1/5)+2\,\mathrm{atanh}(1/7)$ with the atanh(1/3) clock, the ceiling is at most $\rho_3\omega_{57}\ln2=0.02801$ nats. | Conditional |
| E8 | Coupling finitely many cap-one clocks never drives the abstract ceiling to zero; for a cap-half pair, a positive actual *slice* entropy does force positive disagreement in that joining, whereas a lower finite-state dimension of the whole expansion alone supplies no such slice input. | Paper proof |

The arithmetic content that would turn any of these ceilings into a theorem about $\ln2$ is an arithmetic lower bound for the disagreement density of a path pair. It is **Open** and is the single weakest missing input (§11).

## 1. Frame: lower-frontier paths and the hull rule

A **lower-frontier path** is a sequence of rationals $Y_n\le X_n=2^nx$ with scaled error $\theta_n=X_n-Y_n\in[0,1]$ and an update $\theta_{n+1}=2\theta_n-\beta_n$, where $\beta_n\ge0$ is the scaled term added at that step. Write $X_n=P_n+y_n$ with $P_n$ an integer and $y_n\in[0,1)$.

**Lemma 1 (hull rule).** For paths with thresholds $\theta_1,\dots,\theta_r$, all integer parts $\lfloor Y_n\rfloor$ coincide iff $y_n\notin[\min_i\theta_i,\max_i\theta_i)$.

Indeed $\lfloor X_n-\theta\rfloor=P_n$ if $y_n\ge\theta$ and $P_n-1$ if $y_n<\theta$.

**Lemma 2 (backward ratio).** $\theta_n\ge\theta_{n+1}/2$ for every lower-frontier path, since $\theta_n=(\theta_{n+1}+\beta_n)/2$.

The clocks used below, with $\rho_q=\ln2/\ln q^2=\log_{q^2}2$ and $\lambda=\log_23$, are as follows.

- **T, Taylor.** $\theta=a=1/u$ with $u\in(1,2)$ the dyadic block coordinate. There is no rotation.
- **H3, atanh(1/3).** $\theta=H(z)=9^{z-1}$ with $z\mapsto z+\rho_3$ and $\rho_3=0.315465$, as in GF-100.
- **Q34, Mercator for $\ln\frac32+\ln\frac43$.** $\ln2=\sum_k1/(k3^k)+\sum_k1/(k4^k)$. The threshold is $\theta=\frac12 3^{z'-1}+\frac12 4^{z_4-1}$, derived in §5.
- **Q57.** $\ln2=2\,\mathrm{atanh}\frac15+2\,\mathrm{atanh}\frac17$, with $\theta=\frac12(25^{z_5-1}+49^{z_7-1})$ and rotation numbers $\rho_5=0.215338$, $\rho_7=0.178104$.

All identities used for these representations are checked to $10^{-60}$ in the replay, including $\ln2=4\,\mathrm{atanh}\frac15-2\,\mathrm{atanh}\frac1{17}$ and $14\,\mathrm{atanh}\frac1{31}+10\,\mathrm{atanh}\frac1{49}+6\,\mathrm{atanh}\frac1{161}$.

For a stationary joining of marks and digits, $\mathrm{Ent}$ is the digit entropy rate in nats. Since the rotation has zero entropy, this equals the entropy of the skew system.

## 2. E1: the exact below-hole reduction

**Theorem E1 (Paper proof).** Let $a\in(7/8,1)$ and let the family be $\{T,H3\}$. An ergodic joining other than $\delta_{1^\infty}$ has zero disagreement a.s. iff $y_n<H(z_n)$ for all $n$ a.s. Every maximal run of ones then has length one, every $1\to0$ transition happens at a mark with $H>1/2$ (the $C$ window of length $\rho_3$), and the set of such joinings does not depend on $a$.

*Proof.* Zero disagreement means $y_n<m_n=\min(a,H_n)$ or $y_n\ge M_n=\max(a,H_n)\ge a$.

Suppose a maximal run of ones has length at least two and ends at $n$, so $x_{n-1}x_nx_{n+1}=110$. Then $y_n\in[1/2,3/4)<a$, so $y_n<H_n$ and $H_n>1/2$. Also $y_{n-1}\in[3/4,7/8)<a$, so $y_{n-1}<H_{n-1}$ and $H_{n-1}>3/4$. Then $z_{n-1}>\log_9(3/4)+1=0.869$, so the update wraps and $H_n=9^{\rho_3}H_{n-1}/9=2H_{n-1}/9<2/9$, a contradiction. A run of ones that never ends makes the ergodic component $\delta_{1^\infty}$ (if $E=\{x_j=1\ \forall j\ge0\}$ has positive mass, invariance gives $\mu(x_0=0,E\text{-tail})=0$).

Hence ones are isolated. At an isolated one, $y_n\in[1/2,3/4)<a$ forces $y_n<H_n$, hence $H_n>1/2$. At a zero, $y_n<1/2<a\le M_n$ forces $y_n<m_n$. Since $y_n<3/4<a$ always holds in the isolated regime, $m_n$ may be replaced by $H_n$. Conversely, any joining with $y_n<H_n$ a.s. already forces ones to be isolated by the same two-step wrap argument (using the symbolic value convention at $1^\infty$ and declaring the null seam boundary $z=1-\rho_3$ omitted), hence has zero disagreement. $\square$

The set of marks with $H>1/2$ is $z\in C=[1-\rho_3,1)$. Consecutive visits to $C$ are 3 or 4 steps apart because $2^3<9<2^4$. The Phase 35 packets and $J$-rule are consistent with E1, and the $\rho_3\ln2$ bound of §3 is its immediate consequence. [Replay](../../scripts/phase36_log2_creative_sonnet.py): on 58 rational starts, for every word of length 16 that survives all cylinder tests of lengths 2, 3, 4, 6, 8 at 60-digit precision with a margin guard, no run of two ones ends, every $1\to0$ is on $C$, and the word count is at most $(L+1)2^{\#C}$. The counts per start range from 31 to 96 with 5 or 6 visits to $C$.

## 3. E2: the sandwich for the cap-one pair

**Lower bound (Paper proof).** Let $G=\{z:H(z)>4/7\}$. It has measure $\log_9(7/4)=0.254692$. Take $z$ uniform and put an independent fair bit at every time $n$ with $z_n\in G$ and a zero elsewhere. The joining is shift-invariant and its digit entropy is at least $\nu(G)\ln2=0.176539$ nats.

It has zero disagreement. Visits to $G\subset C$ are at least three steps apart, so $y'=0.x_{n+1}x_{n+2}\ldots\le\sum_{m\ge1}2^{-3m}=1/7$ after a one. Hence $y_n\le1/2+1/14=4/7<H(z_n)$ at every one. At a position $j$ steps before the next one, $y_{n-j}=2^{-j}y_n<2^{-j}H(z_n)\le H(z_{n-j})$ by Lemma 2. This also gives $y<a$ when $a>4/7$.

**Upper bounds.** Isolation gives $h^*\le\nu(C)\ln2=\rho_3\ln2<0.218665$. The Phase 35 GF-172 successive-packet theorem gives $h^*\le\rho_3\ln2-\log_9(17/16)\ln(4/3)<0.210727$ (about $0.2107260231$, and refined to $0.210080$ by the Phase 36 three-packet rule in [Track E analytic](w1-log2-analytic-sol.md)). As strict outward numerical bounds, $0.176539\le h^*\le 0.210727$ nats. All three expressions are enclosed with rational arithmetic in the replay.

So a disagreement theorem for the cap-one Taylor–atanh pair cannot be driven by an entropy hypothesis below $0.1765$ nats ($0.2547$ bits), and is driven by one above $0.2107$ nats ($0.3040$ bits). These are entropies of the actual empirical limits along dyadic blocks on a window $u\in I\subset(1,8/7)$, not of the whole expansion. A positive lower finite-state dimension alone gives neither.

*Exploratory (float).* A cell-by-cell outer relaxation of the full threshold rule (512 cells, 11-digit windows) along one rotation orbit gives a ceiling $\approx0.2100$ at $a=0.80,0.90,0.99$, independent of $a$ to the displayed digits, and larger below: $a=0.75$ about $0.29$, $a=0.65$–$0.70$ about $0.34$, $a\le0.60$ about $0.40$. Finer cells and longer windows lower the value slowly to $\approx0.2097$. These numbers suggest E1 holds on $a\ge0.8$, not only $a>7/8$, and that the ceiling of §3 is within $0.4\%$ of the true one. The slice range $a<7/8$ is not proved.

## 4. E3: families and the window measure

**Theorem E3 (Paper proof).** Let $F$ contain $T$ with $a\in(7/8,1)$ and $H3$, plus any further lower-frontier paths $\theta_i$ with the update of §1. Let $\nu$ be the invariant mark law and $m_F=\min_i\theta_i$. For every zero-disagreement ergodic joining other than $\delta_{1^\infty}$:

- ones are isolated, $y_n<m_F(z_n)$ for all $n$, and ones sit on $\{m_F>1/2\}$;
- $\mathrm{Ent}\le\nu(m_F>1/2)\ln2$;
- joinings with $\mathrm{Ent}\ge\nu(m_F>4/7)\ln2$ exist;
- $h^*_F>0$ iff $\nu(m_F>1/2)>0$.

*Proof.* Zero disagreement of $F$ implies zero disagreement of $\{T,H3\}$, so E1 gives isolation. At isolated ones and zeros $y_n<3/4<a\le M_F$ forces $y_n<m_F$. A one needs $m_F>y_n\ge1/2$. Digits are then determined by the bits on $\{m_F>1/2\}$. Revealing the mark itinerary costs $o(L)$ since the marks form a linear flow, so $\mathrm{Ent}\le\nu(m_F>1/2)\ln2$.

For the lower bound, the construction of §3 works verbatim. Eligible marks lie in $C$, so spacing is at least 3 and $y_n\le4/7<m_F(z_n)$ at ones. Zeros are handled by Lemma 2 applied to every path, hence to the minimum. For positivity put $W_\delta=\{m_F>1/2+\delta\}$ and thin the visits to $W_\delta$ to a uniformly random residue class modulo $S$ (as part of a stationary extension, passing to an ergodic component if needed) with $2^{-S}<\delta$. Then ones are spaced at least $S$, $y_n\le1/2+2^{-S}<m_F$, and the entropy is at least $\nu(W_\delta)\ln2/S$. $\square$

The measure $\omega=\nu(m_F>1/2)$ controls everything. For a single clock it is the Lebesgue measure of the window $\{\theta>1/2\}$, which is $\rho_q$ for atanh(1/$q$). Adding a path can only shrink $\omega$. The dependence on the joint mark law is exactly the dependence on whether the windows overlap.

## 5. E4: a provable multi-clock coupling from the 2–3 world

The clocks of series whose ratios are $2^a3^b$ are not independent of each other in a way that is hard to prove. They are commensurate or periodic, because everything depends on the single number $\lambda=\log_23$.

**The Q34 path.** Let $K_3=\min\{K:2^n3^{-K}\le K+1\}$ and $K_4=\min\{K:2^{n+1}4^{-K}\le3(K+1)\}$. Put $Y_n=2^n\left(\sum_{k\le K_3}\frac1{k3^k}+\sum_{k\le K_4}\frac1{k4^k}\right)$. The two tails satisfy $\sum_{k>K}3^{-k}/k\le3^{-K}/(2(K+1))$ and $\sum_{k>K}4^{-k}/k\le4^{-K}/(3(K+1))$, so $\theta=e_3+e_4\in[0,1]$ with each $e\le1/2$. This is a lower-frontier path.

**Clock laws.** Let $\kappa$ solve $2^n3^{-\kappa}=\kappa+1$ and $\kappa_4$ solve $2^{n+1}4^{-\kappa_4}=3(\kappa_4+1)$. Since $\sum_{j\ge1}3^{-j}/(K+j)=\frac1{2K}(1+O(1/K))$ and $\sum_{j\ge1}4^{-j}/(K+j)=\frac1{3K}(1+O(1/K))$,

~~~math
e_3=\tfrac12\,3^{z'-1}\,(1+O(1/n)),\qquad e_4=\tfrac12\,4^{z_4-1}\,(1+O(1/n)),
~~~

with $z'=\{\kappa\}$ and $z_4=\{\kappa_4\}$. The H3 stopping index $w$ solves $2\lambda w+\log_2(2w+1)=n+\log_2\frac34$, as in GF-100. Subtracting from $\lambda\kappa+\log_2(\kappa+1)=n$ gives $\lambda(\kappa-2w)\to\log_2\frac43$, hence

~~~math
z'=\{2z+\log_3\tfrac43\}+o(1).
~~~

For the 4-series, with $n=2^ku$, $\kappa_4\equiv\frac{n-k}2-\frac12\log_2(3u)\pmod1$, so

~~~math
z_4=\{q/2+\zeta_u\},\qquad q=(n-k)\bmod2,\quad \zeta_u=\{-\tfrac12\log_2(3u)\}.
~~~

**Theorem E4 (Paper proof).** On every compact interval of $u$ in $(1,2)$, every empirical limit of the clock $(u_n,z_n,q_n)$ along dyadic blocks is $du\,dz\,\mathrm{Unif}\{0,1\}$ with update $(z,q)\mapsto(z+\rho_3,q\oplus1)$. The three thresholds of $\{T,H3,Q34\}$ are the explicit functions $a=1/u$, $H(z)$, and $\frac12 3^{\{2z+\log_3(4/3)\}-1}+\frac12 4^{\{q/2+\zeta_u\}-1}$. The theorems E1 and E3 apply to this family.

*Proof.* The pair $(u,z)$ has law $du\,dz$ by GF-100. The parity $q_n$ is independent of $z_n$ in every limit, because $n\mapsto w_n\bmod1$ restricted to each residue class mod 2 is a rotation by $2\rho_3$, which is irrational (freezing the continuous drift on a partition of the $u$-interval and applying uniform Weyl sums). All three thresholds are continuous functions of $(u,z,q)$ away from a null set, and the relations $z'=\{2z+\delta\}$ and $z_4=\{q/2+\zeta_u\}$ hold in circle distance up to $o(1)$. To control the digit equality graphs (where $V$ equals one of the thresholds) on the compact symbolic extension of GF-100, note that every stationary joining has zero mass at eventually constant tails other than the two constants, and each threshold lies strictly inside $(0,1)$ off clock seams. Return after $t\ge 1$ shifts to the Taylor graph forces $(2^t-1)/u\in\mathbb Z$ (countable null set in $u$); return after $t\ge 4$ shifts to the atanh graph forces $2^t H(z)(1-9^{-m})\in\mathbb Z$ with $m\ge 1$ (finite set per branch); and return after $t\ge 2$ shifts to the Mercator graph forces $2^t((1-3^{-m_3})A(z)+(1-4^{-m_4})B(u,q))\in\mathbb Z$ with $m_3\ge 1$, which is strictly increasing in $z$ on each branch for fixed $(u,q,t)$ and hence Lebesgue-null in $z$. Integrating against the product clock marginal and applying Poincaré recurrence gives zero mass to every equality graph (even when digits and clocks are dependent), so the GF-100 endpoint argument transfers the three-path hull counts along empirical subsequences on fixed intervals in $u$ (and disintegrated slices for a.e. $u$). $\square$

**Exact logarithm bounds (replacing midpoint quadrature).** Putting $x=H(z)$, for $u\in(1,8/7)$ and $t\in\{1/2,4/7\}$ the Mercator 3-term is $2x/3$ on $x\in[1/2,3/4)$ and $2x/9$ on $[3/4,1)$, while the 4-term is $2^q/(6u)$. With $v=\max(a,t,3^m(t-2^q/(6u))/2)$ on $(m,a,b)\in\{(1,1/2,3/4),(2,3/4,1)\}$, the window measure is exactly
$$\nu(m_F>t)=\frac{1}{2\ln 9}\sum_{q=0}^{1}\sum_{(m,a,b):\,v<b}\ln(b/v).$$
Directed rational logarithm enclosures (verified in [R4](reviews/r4-sonnet-tracks-be-sol.md)) give strict outward bounds (nonincreasing in $u$):

| $u$ | Certified lower $h^*>$ (nats) | Certified upper $h^*<$ (nats) |
|---|---|---|
| 1.01 | $0.075581$ | $0.169415$ |
| 1.05 | $0.073160$ | $0.155227$ |
| 1.10 | $0.070426$ | $0.139926$ |
| 1.14 | $0.068442$ | $0.129245$ |

So at every tabulated slice the three-path ceiling is strictly between $0.068442$ and $0.169415$ nats. (The script's `commensurate_family()` uses $2\times 10^5$ double-precision midpoints as a numerical check only.) *Exploratory (float)*: the orbit-specific entropy bracket at $u=1.05$ is $[0.1415,0.1434]$. For $\{T,H3\}$ the same exploration gives $[0.2073,0.2097]$.

**What this adds.** Entropy-forcing for the three-path family needs an entropy hypothesis of about $0.13$–$0.17$ nats (depending on the slice) instead of $0.21$, and the joint clock law is unconditional.

**Why the 2–3 world stops here.** For ratios $r_i=2^{a_i}3^{b_i}$ the rotation numbers are $1/(a_i+b_i\lambda)$ with $\lambda=\log_23$. Since $\lambda$ is transcendental (Gelfond–Schneider), a $\mathbb Q$-linear relation among $1,1/(a_i+b_i\lambda)$ holds iff it holds as rational functions of $\lambda$, which happens only for proportional $(a_i,b_i)$. Thus provably independent clock directions are in bijection with distinct directions $(a:b)$. Tails of the form $\sum_k1/(kr^k)=-\ln(1-1/r)$ and $2\,\mathrm{atanh}(1/q)$ represent logarithms of rationals. The ones with $2,3$-smooth value occur for $r\in\{2,3,4,9\}$ (values $\ln2,\ln\frac32,\ln\frac43,\ln\frac98$) and $q\in\{2,3,5,7,17\}$ (values $\ln3,\ln2,\ln\frac32,\ln\frac43,\ln\frac98$). The tail ratios $r$ lie in the directions already used, while $q^2=25,49,289$ involve the primes $5,7,17$. The value $\ln\frac98$ enters $\ln2$ only with a negative sign, so it is not a lower-frontier path without extra sign bookkeeping. A further independent direction needs the prime 5, 7 or 17, whose joint law with $\lambda$ is **Open**.

## 6. E5 and E6: zero ceilings and the sharp quadratic

**Theorem E5 (Paper proof).** Let $F\ni T$ with $a\in(7/8,1)$ and suppose some path satisfies $\theta\le1/2$ a.s. Then every ergodic zero-disagreement joining has entropy $0$.

*Proof.* A $1\to0$ transition at $n$ has $y_n\in[1/2,3/4)<a\le\max_i\theta_i$, so $y_n<\min_i\theta_i\le1/2$, impossible. With no $1\to0$ transition an ergodic sequence is constant. $\square$

For example the atanh path stopped with cap $1/2$ (stop when the scaled tail bound is at most $1/2$) has $\theta=H(z+\log_9 2)/2\in(1/18,1/2]$ on the original clock (shifting the phase by $\log_9 2$). The replay models it as $\theta=H(z)/2$, which has the same range and the same clock up to a phase. The replay shows the contrast: mean numbers of viable words of length $10,14,18$ over 19 starts are $17.5,42.2,103.4$ for cap one (growth $\approx e^{0.22}$ per digit) and $2.8,3.1,3.3$ for cap $1/2$. The abstract ceiling of a pair can therefore be moved from $0.21$ to $0$ by changing one stopping rule (note that for a cap-half pair, a positive actual *slice* entropy would force positive disagreement in that joining, whereas a lower finite-state dimension of the whole expansion supplies no such slice input). The converse direction, that disagreement of a pair with $\theta_{\rm deep}\ge c>0$ forces a fixed-width nonconstant word, is genuine. Disagreement at $n$ means $y_n\in[\theta_{\rm deep},a)$, so the first $L=\lceil\log_2(1/\theta_{\rm deep})\rceil+1$ digits contain a one and not all ones, whenever $a<1-2^{-L}$. So a positive lower density of disagreements for such a pair would give $D^+(\ln2;2)<1$. That density is **Open**.

**Theorem E6 (Paper proof; Finite certificate; corrected per R4).** Let $x$ be an irrational binary number and $(H_{\sigma,K})$ the hypothesis of Phase 35 §1: $\|D2^nx\|>2^{-(K-1)n}$ for $n\ge n_0$ and $1\le D\le2^{\sigma n}$. Put $K_{\mathrm{eff}}:=1+(K-1)/(1+\sigma)$ and $D_6(N)=\#\{n\le N:\ 6/n\le y_n<1-6/n\}$. Then

~~~math
\liminf_{N\to\infty}\frac{D_6(N)}{(\log_2N)^2}\ \ge\ \frac1{2\log_2 K_{\mathrm{eff}}},
~~~

and the constant is optimal whenever $K_{\mathrm{eff}}>1+\sigma$ (which includes both GF-171 pairs and the bare case $\sigma=0$, where $K_{\mathrm{eff}}=K$): for every $1+\sigma<K'<K_{\mathrm{eff}}$ there is $x_{K'}$ satisfying $(H_{\sigma,K})$ with $D_6(N)/(\log_2 N)^2\to 1/(2\log_2 K')$.

*Proof of the lower bound.* For large $m$, set $n=\lceil m/(1+\sigma)\rceil$ and $D=2^{m-n}\le 2^{\sigma n}$. Then $(H_{\sigma,K})$ gives $\|2^m x\|>2^{-(K-1)\lceil m/(1+\sigma)\rceil}$, capping any constant binary block after $m$ at length $(K_{\mathrm{eff}}-1)m+O(1)$. Applying the geometric shell argument with shell ratio $K_1>K_{\mathrm{eff}}$ and backward doubling $\|y_{n-1}\|\ge \|y_n\|/2$ from each transition ($\|y_{t_0}\|\ge 1/4$) gives $\liminf D_6(N)/(\log_2 N)^2\ge 1/(2\log_2 K_{\mathrm{eff}})$.

*Construction.* Put $s_0=100$, $s_{j+1}=\lceil K's_j\rceil$ and $x_{K'}=\sum_j 2^{-s_j}$. For $s_j\le n<s_{j+1}$, write $g=s_{j+1}-n$, $\Delta=s_{j+2}-s_{j+1}$, and $T_n=2^{-g}(1+\epsilon)$ with $2^{-\Delta}\le \epsilon<2^{1-\Delta}$. Since $K'-1>\sigma$, $D\epsilon=o(1)$ uniformly for $1\le D\le 2^{\sigma n}$.
- If $D2^{-g}$ is nonintegral, its distance to $\mathbb Z$ is at least $2^{-g}$ and the perturbation $D2^{-g}\epsilon=o(2^{-g})$, giving $\|DT_n\|\ge 2^{-g-1}>2^{-(K-1)n}$ eventually since $g\le (K'-1)n+O(1)$.
- If $D2^{-g}$ is integral, then $g\le \sigma n$ and $\Delta\le (K'-1)(1+\sigma)n+O(1)$, so $\|DT_n\|\ge 2^{-\Delta}>2^{-(K-1)n}$ eventually since $K'<K_{\mathrm{eff}}$.

In each gap the leading one at $s_{j+1}$ contributes $\log_2 s_{j+1}+O(1)$ interior positions, and between $s_J$ and $s_{J+1}$ the count increases by at most $O(\log s_J)$, giving $D_6(N)/(\log_2 N)^2\to 1/(2\log_2 K')$ for all $N$. Letting $K'\uparrow K_{\mathrm{eff}}$ establishes optimality (and $\sigma=0$ recovers the bare case $K'\uparrow K$). $\square$

*Replay (Finite certificate).* Exact integer counts of $D_6(s_J)$ for $K'=3.3766,\,3.37664,\,3.376664$ at $J=40,100,200,420$, with ratios compared to $1/(2\log_2K')$. At $J=420$ the ratio is $0.28311$ for all three, approaching the predicted $0.28481,0.28480,0.28480$ from below with relative gap $0.6\%$ and shrinking like $1/J$. The hypothesis check is exact on the critical pairs $(n,D)$ near each $s_j$ for $K'=3.39$, $K=3.423$, $\sigma=1/100$. The proven coefficient at $K=3.376665$ is $0.28481$. The same construction shows the log transition count $\log_{K'}N$ is optimal.

**Consequences.**

- *No multi-clock window theorem with $O(\log n)$ windows per transition beats $(\log N)^2$ from the bare exponent.* The pair's windows are $[\theta_{\rm deep},a)$ with $\theta_{\rm deep}\ge c/n$. The sparse model $x_{K'}$ satisfies $(H_{\sigma,K})$ and each transition costs $\log_2s_j+O(1)$ positions.
- *With bounded thresholds the count is $O(\log N)$.* For the cap-one atanh path and cap-$1/2$ variants the window is $O(1)$ per transition, so the sparse model has $H(N)=O(\log N)$.
- *Deeper thresholds trivially give more.* For $\theta=2^{-w(n)}/n$ the count is at least $\sum_{\rm transitions}\min(w,\text{run})$. With $w=cn$ this is a positive lower density, which is already Phase 34's proportional window statement. It has no consequence for word frequencies. A superlogarithmic number of transitions needs an input beyond $(H_{\sigma,K})$.
- This sparse model $x_{K'}$ strengthens the Phase 34 control $\kappa/8$ from exponent $2$ to the proved exponent: it has $O(\log N)$ resets with ratio $3.3766$ inside the BA-26 bracket $[2.4427,\,3.5279]$.

## 7. E7: a conditional third clock

Take $Q57$ with the independent clocks $\rho_3,\rho_5,\rho_7$. The window measure is

~~~math
\omega_{57}=\Pr\big(25^{U-1}+49^{V-1}>1\big)=\frac{\pi^2/6-\mathrm{Li}_2(1/25)}{\ln49\,\ln25}=0.128083.
~~~

The replay checks the closed form against $4\times10^5$-node quadrature. Under **joint equidistribution** of $(n\rho_3,n\rho_5,n\rho_7)$ mod 1, which is equivalent to the $\mathbb Q$-linear independence of $1,\rho_3,\rho_5,\rho_7$, E3 gives

~~~math
0.01197\ \le\ h^*\ \le\ \rho_3\omega_{57}\ln2=0.02801\ \text{nats}.
~~~

The lower bound uses $\nu(m>4/7)=0.2547\times0.0678$. *Exploratory (float)*: the orbit-specific bracket is $[0.0260,0.0273]$. This hypothesis is a Schanuel-type statement: a relation $c_0\ln3\ln5\ln7+c_1\ln2\ln5\ln7+c_2\ln2\ln3\ln7+c_3\ln2\ln3\ln5=0$ would be a polynomial relation among $\ln2,\ln3,\ln5,\ln7$. I did not find an unconditional proof; Baker's theorem handles only linear forms. It is **Open**. Without it the only available bound is the marginal one, $\nu(m>1/2)\le\min(\rho_3,\rho_5+\rho_7)$, which is no better than the pair.

Even with $r$ independent cap-one clocks, the ceiling is positive: $\omega=\prod_i\omega_i>0$ and E3 applies. Each finite family keeps a GF-123-type control. The ceilings decay geometrically in $r$ and reach $0$ only when some cap is $\le1/2$ (E5).

## 8. E4 of the mandate: representations against criteria

Criteria: C1 $D^+(\ln2;2)<1$; C2 $D^-(\ln2;2)<1$ (positive lower frequency of a nonconstant word at all starts); C3 positive lower finite-state dimension; C4 mismatch or transition growth beyond $(\log N)^2$; C5 marked-entropy ceiling below $0.2107$ nats with provable clock law.

| Representation | Clock data | Joint law with $(u,z_3)$ | Window $\omega$ | C5 | C1–C3 | C4 |
|---|---|---|---|---|---|---|
| Mercator/Taylor $\sum1/(n2^n)$ (also its Euler/BBP form) | $\theta=1/u$, no rotation | proved (GF-100) | $1$ | base | Open (§11) | sharp (E6) |
| $2\,\mathrm{atanh}(1/3)$ | $\rho_3=0.3155$ | proved | $0.3155$ | $0.1765$–$0.2107$ (E2) | Open | sharp |
| $\sum\frac1{k3^k}+\sum\frac1{k4^k}$ | $\rho'=2\rho_3$ and parity | **proved (E4)** | $0.19$–$0.24$ jointly with the pair | $0.068$–$0.169$ at the tabulated slices (E4) | Open | sharp |
| $2\,\mathrm{atanh}\frac15+2\,\mathrm{atanh}\frac17$ | $\rho_5,\rho_7$ | Open (primes 5, 7) | $0.1281$ | $\le0.0280$ **Conditional** | Open | sharp |
| $4\,\mathrm{atanh}\frac15-2\,\mathrm{atanh}\frac1{17}$, three-term $14,10,6$ identity | $\rho_5,\rho_{17}$; $\rho_{31},\rho_7,\rho_{161}$ | Open | smaller | needs signed-error caps; same mechanism | Open | sharp |
| Beukers–Legendre integrals, Padé, Rukhadze–Hata forms | algebraic ratio, rotation involves $\log(1+\sqrt2)$ | Open | smaller | same mechanism | Open | sharp |
| Continued fractions, Gauss–Kuzmin joining | no geometric clock | none | none | none | a constant binary run of length $>n+1$ at shift $n$ makes $a/2^n$ a convergent; this is $(H_{\sigma,K})$ again | sharp |

Rows 1–3 are the only combinations with a provable joint clock law. Row 3 is the new one. For criteria C1–C3 no representation lowers the missing input below an arithmetic disagreement or entropy estimate, since each ceiling can be bypassed (E5) and each deep pair is a restatement of the carry (§6). For C4 the exponent $K$ is the only arithmetic input and E6 is sharp. In every pair above, digit-level windows of size $O(\log n)$ per transition give $(\log N)^2$ at best.

## 9. Barrier audit

- **BA-03** (rate $1/2$ among finite dyadic logarithm identities). None of the new paths is a finite dyadic identity: Mercator-3,4, atanh and Machin paths have odd denominators from $3,5,7$. Finite data at shift $n=900$ in the replay: $\log(\text{odd reduced denominator})/n$ equals $0.990$ for the plain Taylor prefix, $1.301$ for atanh(1/3), $1.300$ for Q34 and $1.809$ for Q57. These are single-shift data, not asymptotic rates, and the extremal series of BA-03 are the Mercator–Euler combinations, not the plain prefix.
- **BA-04** (adaptive $5/12$ balanced trace sources). The Q-paths are not balanced algebraic trace sources, and no adaptive height is used.
- **BA-07** (Legendre–Bezout cap). No rational shadowing windows are used. The ceilings and E6 use thresholds only.
- **BA-10** (superpolynomial periods). No complete-period averaging is used.
- **BA-20** (top-band survival). No prime survival is used. The countermodels of this note preserve $(H_{\sigma,K})$ and a mark law, not top-band survival.
- **BA-26** (Θ(log N) resets). The sparse model has $\Theta(\log N)$ resets with ratio $3.3766$, inside the bracket.
- **$\kappa/8$.** Superseded by $x_{K'}$ (E6). It was the exponent-two version.
- **GF-123.** Extended: every finite family with $\nu(m_F>1/2)>0$ has a positive-entropy zero-disagreement joining (E3), and E2 gives the explicit entropy $0.176539$.

## 10. Failed approaches and surviving countermodels

**Failed.**

1. *Driving the two-clock ceiling to zero by refinement.* The continuous threshold family gives only $0.2107\to\approx0.2097$ (exploratory) and E2 gives the rigorous floor $0.1765$. Ones on $C$ are essentially free bits.
2. *An unconditional third irrational clock.* A new rotation number gives a bound only through the marginal window, which does not beat $\rho_3$. The joint law is unknown (E7).
3. *Contradiction with irrationality from three clocks.* Zero disagreement for all large $n$ with a deep path forces no $0\to1$ transition, hence rationality. This is the trivial GF-89 case. With cap-one paths no contradiction exists, since E2 and E4 exhibit positive-entropy controls.
4. *Faster than $(\log N)^2$.* Impossible from $(H_{\sigma,K})$ for $O(\log n)$ windows (E6). Faster with deeper thresholds is trivial and uninformative.
5. *Finer entropy via the Gauss–Kuzmin clock.* No marks. Only the approximation exponent survives.
6. *Using more truncation depths of one series.* The thresholds $r2^{-j}$ give the carry event and the Phase 34 Taylor state, with no new information.

**Eliminated.** Entropy hypotheses below $0.1765$ nats for the cap-one pair; the claim that an entropy lower bound alone forces zero ceiling; the claim that Mercator-3,4 coupling needs an unproved clock law.

**Surviving.** GF-123-type positive-entropy controls for every finite cap-one family with a common window; the sparse control $x_{K'}$ for every $O(\log n)$-window theorem; the three-path controls of E4 with entropy at least $\nu(m>4/7)\ln2$; the conditional Q57 case.

## 11. Weakest missing inputs

1. **Arithmetic disagreement density.** A positive lower density of integer-prefix disagreements for one pair with bounded-below deep threshold. By §6 it implies $D^+<1$. Nothing in the paper supplies it. **Open.**
2. **Entropy of the actual windows.** An entropy lower bound above the slice ceiling (up to $0.1694$ nats for the three-path family at $u=1.01$, or $0.2107$ for the pair) for the actual orbit on a moving window $u\in I\subset(1,8/7)$. A lower finite-state dimension of the whole expansion does not give it. **Open.**
3. **Joint equidistribution of $(n\rho_3,n\rho_5,n\rho_7)$.** Equivalent to a $\mathbb Q$-linear independence statement implied by Schanuel's conjecture. **Open / External input.**
4. **Slice range.** E1 is proved for $u<8/7$. The exploratory scan suggests it extends to $a\ge0.8$ and changes below. **Open.**
5. **Superlogarithmic transitions.** A number of digit changes growing faster than $\log N$ needs an input beyond $(H_{\sigma,K})$. **Open.**

## Verification

Run `python3 -B scripts/phase36_log2_creative_sonnet.py` (add `--explore` for the floating-point scans, which need numpy). The default run checks the rational enclosures, the six representation identities to $10^{-60}$, the exhaustive isolation replay, the sparse-family replay over all subsets, the cap comparison, the commensurate family integrals, the exact integer sharpness replay, the exact restricted-denominator replay for $x_{3.39}$ and the denominator audit. [Replay](../../scripts/phase36_log2_creative_sonnet.py)
