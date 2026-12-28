# Where does the first failure occur?

**Phase 94 D · Paper proof.** For a fixed deterministic set with $H^{\theta+o(1)}$ members in every large dyadic shell, $0<\theta\le1$, the almost sure exponential rate of the first failing **base** is $I(\epsilon)/\theta$. For powers of one integer the same rate $I(\epsilon)$ as for all bases applies to the **exponent** of the first failing power. Both statements extend to the two Fourier hypotheses in [A1](../Fourier/Lower/README.md) and [A2](../Fourier/Upper/README.md).

Under Lebesgue measure, the first location among all bases has the following finer scales. Here $O_{\Pr}(1)$ means a tight family of errors as $N\to\infty$. Each row holds both instantaneously and persistently.

| Failure test | Logarithm of first base |
|---|---|
| Excess on one fixed $[0,p)$, $0<p<1-\epsilon$ | $N D(p+\epsilon\Vert p)+\tfrac12\log N+O_{\Pr}(1)$ |
| Star discrepancy | $N I(\epsilon)+O_{\Pr}(1)$ |
| Extreme discrepancy | $N I(\epsilon)-\log N+O_{\Pr}(1)$ |

[Assignment](../../../docs/phase94-dispatch.md) · Package base `8e04d5734838845746a342e96baba3b90b217b6e` · Tree `0d73e3cfabf71d50d628d98b87ab654f58f8c839`. The [bounded searches](#8-bounded-identity-diagnostics) have separate evidence level **Finite certificate**.

## 1. Definitions and quantifiers

All logarithms are natural. Use the circle represented by $[0,1)$ and samples $y_i=\{b^ix\}$ for $0\le i<N$, integer $b\ge2$. Write $E(J)$ for the fraction in a half-open interval minus its length. Extreme discrepancy $D_N$ is the supremum of $|E(J)|$ over ordinary intervals. Equivalently it is the supremum of positive excess on circular arcs, by complementation. Star discrepancy $D_N^\star$ uses only initial intervals in the absolute value, equivalently initial and terminal intervals for positive excess. The single test below uses **positive** excess on $[0,p)$. Failure is strictly above a fixed $0<\epsilon<1$. Equality passes.

For a deterministic set $\mathcal B$ of allowed bases let $F$ be the minimum failing member, with $\min\varnothing=\infty$. A range $R=F-1$ is an integer cutoff including the gaps in $\mathcal B$. Failure at 2 gives range 1. Persistence replaces failure at $N$ by failure at **some** $n\ge N$ at the same tolerance. Thus the persistent range is the infimum of the instantaneous ranges over those lengths.

| Test on allowed bases | Instantaneous | Persistent | Phase 93 Frontier notation for all bases |
|---|---|---|---|
| Extreme | $B_{\mathcal B}$ | $P_{\mathcal B}$ | $B,B^*$ |
| Star | $B_{\mathcal B,\rm star}$ | $P_{\mathcal B,\rm star}$ | $S,S^*$ |

Phase 93's persistence superscript also occurred as $B^{\mathrm{star},*}$ for persistent star. With the set suppressed, $F_x=B_x+1$ denotes instantaneous extreme first failure. Each of the four ranges lies between $P$ and $B_{\rm star}$. Write $F^{(p)}$ for the first failure of the fixed test. Separately, $Z_H$ counts failing members of $[H,2H)$ for a specified test and convention. If $Z_H>0$ then $F<2H$. A previous failure below $H$ is still possible. Infinitely many failures among primes alone say nothing about which base fails first among all integers.

Put
~~~math
D(q\Vert p)=q\log(q/p)+(1-q)\log((1-q)/(1-p)),
~~~
~~~math
\Phi(p)=D(p+\epsilon\Vert p),\qquad
I(\epsilon)=\inf_{0<p<1-\epsilon}\Phi(p).
~~~
Use continuous endpoint values in $q$. By [A1 §1](../Fourier/Lower/README.md), $I\ge2\epsilon^2$ is finite, nondecreasing and convex, hence locally Lipschitz. Section 4 checks the minimum directly. All tests are Borel by the order-statistic formulas in §8 and countable unions or intersections.

## 2. D1 · Restricted ranges

**Theorem 1.** Suppose for $H=2^j$, along all large $j$,
~~~math
M_H=|\mathcal B\cap[H,2H)|=H^{\theta+o(1)},\qquad 0<\theta\le1.
~~~
Under Lebesgue measure, on one set of full measure, for all four ranges and every real fixed tolerance,
~~~math
\lim_{N\to\infty}\frac{\log R}{N}
=\lim_{N\to\infty}\frac{\log F}{N}
=\frac{I(\epsilon)}{\theta}.
~~~
For each fixed $\lambda>0$ use $H=2^{\lfloor\lambda N/\log 2\rfloor}$. If $\theta\lambda<I$, eventually $Z_H=0$ almost surely. If $\theta\lambda>I$, then almost surely
~~~math
\lim_{N\to\infty} N^{-1}\log Z_H=\theta\lambda-I(\epsilon).
~~~
Here and below shell assertions for a prescribed real $\lambda$ allow the exceptional set to depend on it. The first-location theorem allows any countable collection of predetermined sets on the same full-measure set. There is no choice of $\mathcal B$ after seeing $x$.

**Lebesgue proof.** The shell condition implies $\#\{b\in\mathcal B:b\le X\}\le X^{\theta+o(1)}$ by summing geometric bounds with exponent $\theta+\eta$ for each $\eta>0$. Fix $\theta\lambda<I$. Choose $d<\epsilon$ positive and $\theta\lambda<\rho<I(d)$. Round a failing arc outward on a fixed grid of mesh $1/g$ with $2/g<\epsilon-d$. For each of the at most $g^2$ grid arcs of length $p$, cover by whole base-$b$ digit cells, total length at most $p+2/b$. Under Lebesgue measure the counts in these unions are binomial because the first $N$ digits are independent uniform by equal cylinder lengths. The count must exceed $N(p+d)$. Discard $p+d\ge1$. For all sufficiently large $b$, Chernoff's bound gives at most $e^{-\rho N}$ per arc, by continuity for the finite grid. Indeed optimizing Markov's inequality for the exponential gives $e^{-ND(q\Vert p')}$ at threshold $q>p'$ and success probability $p'$. The sum through $e^{\lambda N}$ is summable. Each remaining fixed base passes eventually by [A1 Lemma 1](../Fourier/Lower/README.md). The first Borel–Cantelli lemma gives eventual passage through this increasing cutoff at all later lengths, hence the lower bound even for $P$.

For the other direction fix $\theta\lambda>I$. Choose $I<\lambda'<\theta\lambda$. Use the [A2 §§2–3](../Fourier/Upper/README.md) auxiliary test with entropy budget $\lambda'$ and leakage exponent $2\lambda$. In detail, choose $p,\tau,\rho$ with $\tau>p+\epsilon$, $\tilde p=p-3\rho>0$ and $D(\tau\Vert\tilde p)<\lambda'$. Cut $s=\lfloor\delta N\rfloor$ initial samples with fixed $\delta>0$ small enough that $N(p+\epsilon)/(N-s)\le\tau-\sigma$ for fixed $\sigma>0$. Smooth the inner interval by a bounded-degree Fejér taper of mean $\tilde p$ and leakage $\eta$ with $(1-\delta)D(\sigma\Vert\eta)>2\lambda$. Its independent auxiliary trials on the remaining coordinates give the probability $W_b\in[0,1]$ of at least $\lceil\tau(N-s)\rceil$ successes. A star pass has $W_b\le e^{-2\lambda N}$. For degree $K$ fixed before $N$, the only zero frequency for one base is the zero row, by the lowest nonzero digit modulo $b>K$. The constant coefficient is
~~~math
a=\Pr\{\mathrm{Bin}(N-s,\tilde p)\ge\lceil\tau(N-s)\rceil\}
\ge e^{-\lambda'N}
~~~
eventually by the modal mass bound of A2. This uses no independence of orbit coordinates across bases.

For a pair use frequencies $\sum_{s\le i<N}h_i b^i+\sum_{s\le j<N}k_j c^j$ with integer digits of magnitude at most $K$. Call the pair near if two nonzero rows give modulus $<H^{s-1}$. One nonzero row alone has modulus at least $H^s$. Opposite top signs and the lower-power geometric sums in [A2 §4](../Fourier/Upper/README.md) give
~~~math
|i\log b-j\log c+\log(u/v)|\le 6K/(H-1),
\qquad 1\le u,v\le K,
~~~
for some top indices $i,j$. For fixed $b,i,j,u,v$ the possible $\log c$ occupy length at most $12K/(j(H-1))$, with spacing at least $1/(2H)$. Thus there are at most $C_K N^2$ partners per base even after restriction. The diagonal is included. Lebesgue expectations are exactly $a$ and, for far pairs, $a^2$. Near products are at most $W_b$. For $S=\sum W_b$ over the restricted shell, this gives
~~~math
\frac{\mathrm{Var}(S)}{(M_H a)^2}
\le\frac{C_K N^2}{M_H a}
\le C_K N^2 e^{-(\theta\lambda-\lambda'+o(1))N}.
~~~
Chebyshev and Borel–Cantelli give $S\ge M_Ha/2$ eventually. The leakage bound yields at least $M_Ha/3$ actual star failures. Hence $B_{\rm star}<2H$ and the count lower rate follows by decreasing $\lambda'$ to $I$. For the count upper rate, use the grid bound above with any $0<\rho<I$, summed over all lengths from $N$ onward. The mean persistent extreme count is $O(M_H e^{-\rho N})$. Markov with factor $e^{\eta N}$ and then countably decreasing $\eta$ and increasing $\rho$ prove the claim. Below threshold use the first-location lower bound at a slightly larger rate.

**Transfer to Fourier decay.** Write $T(L)=\sup_{h\in\mathbb Z,\ |h|\ge L}|\int e^{2\pi i h x}\,d\mu|$ for a circle probability $\mu$. Theorem 1 holds for each such $\mu$ under either of the following conditions.

* $T(L)\le C_0 L^{-\beta}$ eventually for some $\beta>0$.
* For every $A>0$, eventually $T(L)\le\exp(-A\sqrt{\log L})$, with onset allowed to depend on $A$.

For the lower rate choose $d,\rho$ as above, then $\delta>0$ with $(1-\delta)\rho>\theta\lambda$ and $\epsilon-\delta>d$. Use [A1 Lemmas 2–4](../Fourier/Lower/README.md) with this slack and a sufficiently fine fixed grid. A retained block of length $m$ at base $b>K$ costs at most
~~~math
e^{-\rho m}+C^m T(b^s),\qquad s=\lfloor\delta N\rfloor.
~~~
Here $C,K$ are fixed. Under polynomial decay use the full remainder and fix $b_*>K$ with $(\beta\delta/2)\log b_*\ge\log C+\rho$. Above it the second term is $O(e^{-\rho N})$. Below it A1 Lemma 1 suffices. For the weaker decay use $u=\log b+\log N$, $m_0=\lceil T_0u\rceil$, $\rho T_0>5$. Use one block when $N-s\le m_0$, otherwise blocks of length $m_0$ with the leftover appended to the last. One has excess on some block. For $b\le e^{\lambda N}$,
~~~math
u/\sqrt{s\log b}\le \sqrt{2/\delta}\,(\sqrt\lambda+1/\sqrt{\log 2})
~~~
eventually. Every length is at most $2(T_0+1)u$. A single sufficiently large $A$ pays the coefficient cost plus $5u$, giving $(bN)^{-5}$ for the second term. For split blocks the first term also costs at most $(bN)^{-5}$. In the whole-remainder case charge the first term only to the restricted count. The total above $K$ is
~~~math
O\left(e^{(\theta\lambda+o(1))N-\rho(N-s)}
+N\sum_{b\ge2}(bN)^{-5}\right),
~~~
which is summable. In the bound on $u$ the exponent is the actual $\lambda$, even when $\lambda>I$.

For the upper rate keep the dyadic $H$ and $M_H$ above. The coefficient norm of a test is at most $(6K)^N$. The single and far expectations differ from $a,a^2$ by at most
~~~math
E_N=(6K)^{2N}T(H^{s-1})\le e^{-4\lambda N}.
~~~
Indeed $\log(H^{s-1})=\delta\lambda N^2+O(N)$, with $\lambda$ approaching $I/\theta$ from above. Polynomial decay wins quadratically. In the other case choose $A\sqrt{\delta\lambda}>2\log(6K)+4\lambda$ **after** fixing the test. Near products cost at most $a+E_N$ in expectation. The normalized variance is now $O_K(N^2/(M_H a)+E_N/a^2)$, still summable, and $\mathbb E S\sim M_H a$. This proves the same lower count and upper location estimates. For the upper count, at every length $n\ge N$ apply the block argument with $b\in[H,2H)$, $b\le e^{(\lambda+1)n}$ and any $(1-\delta)\rho$ arbitrarily close to $I$ from below. Summing in $n$ gives per base $O(e^{-(1-\delta)\rho N}+b^{-5}N^{-3})$. Above threshold $5\lambda>I$, so the same Markov argument applies.

Intersect over rational tolerances and rational location rates on either side of $I/\theta$. Monotonicity and continuity squeeze every real fixed tolerance on this one set. For a fixed shell exponent one can likewise squeeze counts away from the critical equality. Both $F$ and $R$ tend to infinity, so adding one has no effect. No uniform onset or assertion at a moving tolerance is used.

### Examples and arithmetic checks

* **Primes.** The exponent is 1. For completeness let $\vartheta(t)=\sum_{\ell\le t,\ \ell\ {\rm prime}}\log\ell$. Primes in $(\lceil t/2\rceil,\lfloor t\rfloor]$ divide the central binomial coefficient of order $\lfloor t\rfloor$, so iteration gives $\vartheta(t)\le2t\log 2+O(\log t)$ (round up at each halving). In $\binom{2n}{n}$ primes through $\sqrt{2n}$ contribute $O(\sqrt n\log n)$ to the logarithm since each power contributes at most once by the factorial floor formula. Larger primes occur at most once and none in $(2n/3,n]$ for large $n$. Since the central coefficient is at least $4^n/(2n+1)$, subtracting $\vartheta(2n/3)$ leaves at least $(2/3)n\log 2-o(n)$ from $(n,2n]$. Thus $M_H\asymp H/\log H$ including the upper bound from $\vartheta$. The location rate is $I$.
* **Fixed progressions.** Any one residue modulo a fixed positive $q$ has $M_H=H/q+O(1)$, regardless of coprimality. The rate is $I$.
* **Perfect $k$-th powers.** For fixed positive integer $k$, $M_H=(2^{1/k}-1)H^{1/k}+O(1)$, so the rate is $kI$. Substituting $b=m^k,c=n^k$ merely restricts the integers in the log interval. Each root is unique. In fact for **any** distinct $b,c$ in the same half-open shell there is no equality $b^u=c^v$ for positive integers $u,v$. Reducing the exponents to coprime ones and comparing prime valuations makes $b,c$ distinct positive powers of one integer, forcing ratio at least two. Weighted relations and lower terms still require the near count. The boundary pair $8,16$ shows why the half-open convention matters.

## 3. D1 · Powers of one integer

**Theorem 2.** Fix $b_0\ge2$ integral and allow only $b=b_0^m$, $m\ge1$. Some shells can be empty, so this case requires a different argument. Let $L$ be the first failing exponent. Under Lebesgue measure or either Fourier hypothesis, on one full-measure set for all four versions and all fixed tolerances,
~~~math
\frac{\log L}{N}\longrightarrow I(\epsilon),\qquad
\frac{\log\log F}{N}\longrightarrow I(\epsilon).
~~~
The latter also holds for $R=F-1$ eventually. This implies escape from every exponential base cutoff.

**Proof.** For $0<\lambda<I$ first cover $m\le N$ by the lower proof of §2 using only its count bound. The base cutoff here is $e^{N\log b_0}$ but the count is $N$, so any positive $(1-\delta)\rho$ beats it. For $N<m\le e^{\lambda N}$ take $(1-\delta)\rho>\lambda$ and the whole remainder. Now $s\log b\ge(\delta\log b_0)N^2/2$. Lebesgue has zero Fourier error. Polynomial decay or a sufficiently large fixed $A$ makes $C^N T(b^s)\le e^{-\rho N}$. Summation and persistence follow as before.

For $\lambda>I$ take the **exponent** shell $M\le m,n<2M$ with $M=\lceil e^{\lambda N}\rceil$. Use the §2 upper test with $I<\lambda'<\lambda$. The frequency cutoff is now $b_0^{sM-1}$. For two nonzero rows with top indices $i,j$, their individual moduli lie between $\tfrac12 b_0^{mi}$ and $2K b_0^{mi}$, and likewise for $nj$. More precisely the leading magnitude is at least one and the fractional tail relative to its power is at most $K/(b_0^M-1)$. To sum to less than the cutoff in modulus the smaller power must therefore be at least $1/(8K)$ times the larger for large $M$, since the cutoff is at most half the larger power. Thus $|mi-nj|\le\log_{b_0}(8K)$. At fixed $m,i,j$ this permits $O_K(1)$ integers $n$, including exact coincidences. One nonzero row alone is a nonzero multiple of $b_0^{sM}$. The far errors satisfy the same $e^{-4\lambda N}$ bound since $(sM-1)\log b_0$ grows faster than $N^2$. The variance proof with $M$ trials in place of $M_H$ now yields a strict star hit eventually in each such shell. Rational squeezing and $\log F=L\log b_0$ finish the proof.

## 4. D2 · The cost of one trial

From here through §7 use **Lebesgue measure** and one fixed tolerance. The refined results below hold separately for each such tolerance. The scan tests have $J=I(\epsilon)$. For the single interval fix a rational $0<p<1-\epsilon$ and use $J=\Phi(p)$. If $p+\epsilon\ge1$, positive failure is impossible, even at equality. A negative excess test uses the complementary interval of length $1-p$. For an absolute fixed-interval test one can use the cheaper feasible sign, by inclusion and a union bound, with no failures if neither sign is feasible.

Let $a_N$ denote the probability of failure for **independent uniform points** of length $N$. We prove
~~~math
a_N\asymp N^\alpha e^{-NJ},
\qquad
\alpha=-1/2,\ 0,\ 1
~~~
for the fixed positive test, star scan and extreme scan respectively. Constants may depend on the fixed parameters. These orders remain valid for $N-O(1)$ independent points with required counts changed by bounded amounts. In particular, if the first of $N$ points is fixed arbitrarily at $t$ and all others are independent uniforms, the resulting failure probability $r_N(t)$ satisfies $c a_N\le r_N(t)\le C a_N$ uniformly in $t$. Indeed the fixed point can add at most one hit to any count and can be ignored for the lower bound.

### Exact digit cells, lattice factors and the first point

For an anchored digit cell union $[0,j/b)$ the orbit count under Lebesgue measure is exactly $\mathrm{Bin}(N,j/b)$. For $[0,p)$ bracket the count by replacing $p$ with $\lfloor bp\rfloor/b$ and $\lceil bp\rceil/b$ **only in the success probability**, retaining the original required count. The bracket collapses at multiples of the denominator. With $q=p+\epsilon$ the weak event would use $\lceil Nq\rceil$. Actual failure uses
~~~math
k=\lfloor Nq\rfloor+1=\lceil Nq\rceil+\mathbf1_{\{Nq\in\mathbb Z\}},
\qquad d_N=k-Nq\in(0,1].
~~~
The exact tail at success probability $v$ is $\sum_{j=k}^N\binom Nj v^j(1-v)^{N-j}$. Write $t_q=\log(q(1-p)/(p(1-q)))>0$. For $v=p+o(1/N)$ this tail equals
~~~math
(1+o(1))\frac{e^{-NJ-t_q d_N}}
{(1-e^{-t_q})\sqrt{2\pi Nq(1-q)}}.
~~~
Indeed Stirling's formula at $k$ gives the local prefactor at $k/N\to q$, and the exponent follows by Taylor expansion of $ND(k/N\Vert v)$. Successive mass ratios $(N-j)v/((j+1)(1-v))$ decrease, are uniformly below one for $j\ge k$, and at each fixed distance from $k$ tend to $e^{-t_q}$. Dominated summation gives the geometric factor. In particular the local variance here uses $q(1-q)$. For $v=p+O(1/N)$ the same order holds, with a possible bounded multiplier. All estimates are uniform on compact interior parameter sets separated from zero excess.

If the zeroth sample is left out, the count on the other $N-1$ digit positions has the corresponding shorter binomial law. Requiring $k$ hits suffices for failure, and $k-1$ is necessary. Both costs are $\asymp N^{-1/2}e^{-NJ}$ by the same expansion. For a true digit cell the first digit is independent of the remaining digits for that base. Across bases the first point is always $\{x\}$. In the independent comparison with this point prescribed,
~~~math
r_N(t)=\Pr\{\mathrm{Bin}(N-1,p)\ge k-\mathbf1_{[0,p)}(t)\}.
~~~
This is a comparison function, never a claim that conditioning on the real $x$ leaves any random orbit coordinates.

### How many thresholds contribute?

Differentiation gives, for $q=p+\epsilon$,
~~~math
\Phi'(p)=\log\frac{q(1-p)}{p(1-q)}-\frac{\epsilon}{p(1-p)},
\qquad
\Phi''(p)=\frac{\epsilon^2}{qp^2}+
\frac{\epsilon^2}{(1-q)(1-p)^2}.
~~~
The first derivative goes from negative infinity to positive infinity. Thus the unique minimum is interior at $p_*$ and locally
~~~math
\Phi(p)=I+\tfrac12\kappa(p-p_*)^2+O(|p-p_*|^3),
\qquad \kappa=\Phi''(p_*)>0.
~~~
Away from any fixed neighborhood of $p_*$ there is a strict gap, including at the feasible upper endpoint by continuity and strict increase there. At zero use $D(q\Vert p)\ge q\log(1/p)-\log 2$. These bounds also give a uniform gap if the displacement is decreased by $O(1/N)$, by compactness away from zero.

For an upper bound round intervals outward on a grid of spacing $1/N$, changing the required excess by at most $2/N$. For star there are two orientations and for extreme at most $N$ starts per length. In a small compact neighborhood of $p_*$, the fixed-tail estimate bounds each probability by
~~~math
C N^{-1/2}\exp(-NI-cN(p-p_*)^2).
~~~
Uniform bounded changes in the required count or a bounded number of omitted points only change the constant. Elsewhere Chernoff and the uniform gap suffice, including threshold exactly one, with impossible counts discarded. Summing the Gaussian over lengths costs $O(\sqrt N)$ by comparison with its integral. This proves both scan upper bounds. The same estimate holds if each grid arc is enlarged by $O(1/N)$ on both sides, even around the cut for an anchored arc, since there are still only two choices per length for star.

**Lower bound with dependence.** Use lengths $p$ on that grid within $N^{-1/2}$ of $p_*$. For star take start zero, and for extreme take all $N$ starts. There are $\asymp\sqrt N$ or $\asymp N^{3/2}$ candidate arcs. For each $A$ use its strict event $G_A$, with any uniformly bounded count adjustments as above. Its probability is comparable to $N^{-1/2}e^{-NI}$, uniformly including ceiling effects. We show that for any two candidates of lengths $p_A,p_B$,
~~~math
\Pr(G_A\cap G_B)\le
C N^{-1/2}e^{-NI-cN|A\triangle B|}.
~~~
Here $|A\triangle B|$ is length. On the circle put
~~~math
t_A=\log\frac{(p_A+\epsilon)(1-p_A)}{p_A(1-p_A-\epsilon)},
\qquad
f_A(z)=\frac{\exp(t_A\mathbf1_A(z))}{1-p_A+p_A e^{t_A}},
~~~
and analogously for $B$. These densities are uniformly bounded above and below by positive constants. On its arc each density is uniformly above one, off it uniformly below one. Hence
~~~math
h=\int\sqrt{f_A f_B}
=1-\tfrac12\int(\sqrt{f_A}-\sqrt{f_B})^2
\le e^{-c|A\triangle B|}.
~~~
Change each of the $m=N-O(1)$ independent uniforms to density $\sqrt{f_Af_B}/h$. On the intersection, writing $R_A,R_B$ for counts above the respective required integers, the inverse likelihood ratio is at most
~~~math
C h^m \exp(-m(\Phi(p_A)+\Phi(p_B))/2)
\exp(-(t_A R_A+t_B R_B)/2).
~~~
Under this product law the count on $A$ is binomial with parameter bounded away from both endpoints. Its maximum mass is $O(N^{-1/2})$ by Stirling at the mode. Drop the last $B$ penalty and sum the $A$ penalty over $R_A\ge0$ geometrically. This recovers the crucial $N^{-1/2}$ and proves the joint bound.

For each $A$ the sum over $B$ of the last distance factors is bounded uniformly. In fact, for lengths in $[a,1-a]$ with fixed $a>0$, the length difference is at most $|A\triangle B|$. Moving the start at the same length by circular distance $d$ changes length of the symmetric difference from zero to $2\min(d,p_A,1-p_A)$. The triangle inequality therefore bounds $d$ by a constant times $|A\triangle B|$. The grid sums in both coordinates are geometric. If $V$ counts successful candidates, then $\mathbb E V^2\le C\mathbb E V$. Cauchy–Schwarz gives $\Pr(V>0)\ge\mathbb E V/C$. This proves all claims about $a_N$ and $r_N$. Nearby thresholds can succeed together, but their summed cost per threshold is bounded at this mesh.

## 5. From independent points to actual orbit pairs

Fix $0<\gamma<\Gamma$ and consider a shell with $\gamma N\le\log H\le\Gamma N$. Write $A_b$ for actual instantaneous failure of one of the three tests and $X_b=\mathbf1_{A_b}$. The following estimates hold uniformly as $N$ grows.

1. $\mathbb E X_b=a_N+O(N^{-5}a_N)$.
2. Except for at most polynomially many $c$ per $b$, $\mathbb E X_b X_c=\int_0^1 r_N(t)^2\,dt+O(N^{-5}a_N^2)$.
3. For **every distinct** $b,c$ in this shell, including the exceptions, $\Pr(A_b\cap A_c)=\exp(-2NJ+o(N))$. The upper bound also holds for two persistent failures. The diagonal has only a single failure cost.

Here the $o(N)$ in the exponent is uniform. Item 3 needs only a much coarser approximation than item 2. We prove it in §6.

### A small independent perturbation

Set $w=N^{-10}$, $L=N^{12}$ and $K=N(L-1)$. Add independent circular shifts to the sampled coordinates with common density proportional to
~~~math
\left|L^{-1}\sum_{j=0}^{L-1} e^{2\pi i j t}\right|^{2N}.
~~~
This is a trigonometric polynomial of degree at most $K$. At circular distance at least $w$ the expression is at most $(2Lw)^{-2N}$ by the geometric sum and sine bound. Within $1/(10L)$ the real part of the average is at least $1/2$, so the integral is at least $2^{-2N}/(5L)$. For $O(N)$ shifts the probability of any shift exceeding $w$ is $e^{-\Omega(N\log N)}$.

For positive times take the frequencies $b^i$ and, for a pair, $c^j$, $1\le i,j<N$. Include frequency 1 **once** for the shared zeroth point. If there is no nontrivial relation among these frequencies with integer coefficients bounded by $K$, the perturbed points are exactly independent uniforms, with the zeroth point still shared between rows. Indeed the shifted joint density is the integral in $x$ of the product of translated kernels. Only the all-zero term survives the finite expansion. For one base the lowest digit proves separation. For two bases, any relation requires both positive-time rows nonzero, since $H>K$. Its leading powers satisfy the §2 inequality, now with residual at most $K$ from index zero. To see this, the sum of lower terms including that index is at most $K(b^i+c^j)/(H-1)$, giving opposite signs and the stated log bound for large $N$. The same spacing count gives $O((1+K)^3N^2)$ possible partners. Call all partners satisfying this leading inequality exceptional, whether or not there is a relation. The remaining pairs are separated.

### Paying for changes of the failure indicator

For a vector of independent points let $U$ indicate that failure is possible under moves of each point by at most $w$ on the circle. Let $V$ indicate that every such move fails. These envelopes are measurable, for instance by splitting into the finitely many wrap and order choices and eliminating the movement variables in linear inequalities. On the good perturbation event the actual indicator lies between the envelopes evaluated at the shifted points. Write $u(t),v(t)$ for the corresponding independent probabilities conditional on the first point $t$. Then
~~~math
0\le v(t)\le r_N(t)\le u(t)\le C a_N,\qquad
\int_0^1(u-v)\le C N^{-5}a_N.
~~~
For the uniform upper bound ignore that point, lower the required count by one and expand the testing arcs by $w$ at both ends before counting the other points. Use the §4 grid bound, or just the expanded fixed interval. The same argument works fixing **any** one coordinate.

To prove the integral estimate, a coordinate within $w$ of zero, or of $p$ in the fixed test, together with possible failure costs $O(Nw a_N)$ by this conditional bound. This handles the whole fixed-test boundary. Away from zero there is no wrap. The sorted coordinates change by at most $w$, so star changes by at most $w$ and extreme by at most $2w$ by §8. Thus the original independent statistic must lie within $2w$ of $\epsilon$ for ambiguity.

For star there is then a labeled sample and a rank such that its initial or terminal span of length $\ell$ has $k$ points counting the endpoint by a one-sided limit, with $|k/N-\ell-\epsilon|\le2w$. For each label, orientation and $k$, the length is uniform and constrained to width at most $4w$. Given that endpoint the remaining points are independent uniforms and at least $k-1$ must lie in the span. For extreme use an ordered pair of distinct endpoint labels and a count $k$. Their directed distance is uniform, and at least $k-2$ other points must lie in that arc. Coincident points are null and a singleton gives only $1/N$, too small eventually. For either test the conditional probability is bounded by
~~~math
e^{-(N-j)I(\epsilon-O(1/N))}\le C e^{-NI},
\qquad j\in\{1,2\},
~~~
by Chernoff, since $(k-j)/(N-j)\ge\ell+\epsilon-O(1/N)$, and by local Lipschitz continuity. Summing over $O(N^3)$ choices costs $O(N^3 w e^{-NI})$. This proves the claimed integral estimate.

Integrating the sandwich proves item 1. For a separated pair the two perturbed rows share precisely one coordinate, so the joint probability is between $\int v^2$ and $\int u^2$ up to the negligible bad-shift probability. Their difference is $O(N^{-5}a_N^2)$, giving item 2. Also
~~~math
\mathbb E[X_b r_N(\{x\})]=\int r_N^2+O(N^{-5}a_N^2).
~~~
Indeed append an independent uniform row with the same zeroth sample and independent remaining points. Perturb that sample once and both sets of other coordinates independently. The additional uniforms remain independent uniforms under their shifts, so the same sandwich applies.

## 6. Multiple hits and exceptional pairs

### Distinct bases in one exponential shell

**A bounded deletion argument.** Fix a degree $K_0$ independently of $N$. Allow either length up to $3N$. For a pair of distinct shell bases, remove from the positive indices of the first row every $i$ that can occur in
~~~math
|(i-j)\log b+j\log(b/c)+\log(u/v)|\le 6K_0/(H-1)
~~~
for some $1\le i,j\le3N$ and $1\le u,v\le K_0$. Only $O_{\gamma,K_0}(1)$ positions are removed. Indeed $|i-j|\log H\le 3N\log 2+\log K_0+O(K_0/H)$, hence there are boundedly many differences. For a fixed difference and fixed $u,v$ the successive values in $j$ have spacing $|\log(b/c)|\ge1/(2H)$. This leaves boundedly many $j$ even for consecutive bases. Discard time zero in both rows. No nonzero bounded-digit relation remains, by the leading-power argument of §5. Missing lower indices only shorten the geometric tails. This use of a **fixed** degree is separate from the polynomial degree used for separated pairs.

For any $\rho<J$ sufficiently close to $J$, choose a fixed grid and majorants of degree $K_0$ as in [A1 §§3–4](../Fourier/Lower/README.md), before making the deletions. For scans round arcs outward and choose displacement $d<\epsilon$ with $I(d)>\rho$. For the single test keep $p$ fixed and use $D(p+d\Vert p)>\rho$. Leave strict positive rounding slack. Then for lengths $N\le n,l\le3N$ the bounded deletions lose less than this slack for all large $N$. On a failure the remaining count for some arc exceeds its remaining length in samples times the arc length plus displacement, that is, exceeds $m(p+d)$ for $m$ retained samples and arc length $p$. For that arc the product of positive polynomial majorants of $\exp(t(\mathbf1_A-p-d))$ exceeds one, with mean per factor below $e^{-\rho}$. For both rows together the integral of the product is exactly the product of all constant terms, by separation. A finite union gives joint probability at most $C_\rho e^{-\rho(n+l)}$. For persistence, lengths beyond $3N$ cost $O_\rho(e^{-3\rho N})$ by the one-row bound summed over those lengths. Summing and taking $\rho\uparrow J$ proves the uniform exponential upper bound.

For the reverse bound at length $N$ fix $\rho>J$. Use the §2 inner taper, choosing an initial interval with cost below $\rho$ for scans, and the prescribed $p$ for the fixed test. Take parameters with $D(\tau\Vert\tilde p)<\rho$ and leakage on passage at most $e^{-3\rho N}$. This is possible by choosing $\eta$ small after fixing positive passage slack. Make the same deletions with this taper's degree, keeping $m=N-O(1)$ trials per row. Eventually $N(p+\epsilon)/m\le\tau-\sigma$ for some fixed $\sigma>0$, and the modal mass gives each constant term at least $e^{-\rho N}$. The two auxiliary probabilities have product integral equal to the product of constant terms. Outside simultaneous failure this product is at most $e^{-3\rho N}$, including for extreme passage since it implies star passage. Inside it is at most one. Thus the actual joint probability is at least $e^{-2\rho N}-e^{-3\rho N}$. Let $\rho\downarrow J$. This proves item 3 of §5.

**Classification.** Exact unweighted collisions at positive times occur only on the diagonal here. A small reduced ratio $c/b=r/s>1$ gives exact weighted equal-index collisions $u b^i=v c^i$ precisely for $(u,v)$ multiples of $(r^i,s^i)$. They can occur at only boundedly many indices at fixed degree. Unequal indices, mixed lower powers and leading inequalities without exact equality are all covered by deletion. Examples are $3\cdot6=2\cdot9$ and $2\cdot6^2=8^2+8$. A leading inequality alone does not imply that a surviving Fourier term has a nonzero coefficient or that a specified $x$ fails twice. At a shell with $\log H=NJ+O(\log N)$ the expected number of ordered **distinct exceptional** simultaneous failures among all bases is at most
~~~math
H\,N^{O(1)} e^{-2NJ+o(N)}=o(1).
~~~
The same conclusion holds at any shell having only $e^{NJ+o(N)}$ allowed members and $\log H\asymp N$. This also covers the persistent joint event. A bounded fixed ratio gives only $O(1)$ partners per base, regardless of the chosen exception rule.

For concrete actual joint events take $N=3$, $p=1/2$, $\epsilon=1/4$. All three points must lie in the interval. The joint probabilities are $1/16$ at $(4,16)$ with the shared positive power $4^2=16$ across shells, $25/648$ at $(6,9)$, $1/32$ at $(6,8)$ and $271/7744$ at $(8,11)$. These finite values are checked in §8. They carry no estimate in $N$.

### Exact shared powers in the exponent search

For bases $b_0^m,b_0^n$ in §3's exponent shell there really can be shared positive samples. If $g=\gcd(m,n)$, coincidences $mi=nj$ are exactly $(i,j)=k(n/g,m/g)$. At equal length $N$ there are $\lfloor(N-1)g/\max(m,n)\rfloor$ positive coincidences. In particular distinct exponents in $[M,2M)$ share at most $(N-1)/3$ since the larger reduced integer must be at least three. At $m=2h,n=3h$ this upper fraction is attained up to rounding.

We give the extra estimate needed to use this search also at the finer scales of §7. Suppose $\log M\asymp N$. Use §5's shift degree $K$ and put $D_0=\lceil\log_{b_0}(4K+2)\rceil$. Call a pair exceptional if $|mi-nj|\le D_0$ for some positive $i,j<N$. There are $O(N^2(1+D_0))$ partners per exponent. Outside these pairs all distinct exponents of $b_0$, including zero, are separated by gaps $>D_0$. A top term dominates the lower geometric sum with digits bounded by $K$, so §5's perturbation proof applies. The single-row argument also applies.

For exceptional distinct exponents any two pairs of close indices satisfy
~~~math
m|ij'-i'j|\le (j+j')D_0<m.
~~~
Hence all such pairs are multiples of one primitive pair. If there is no exact equality, there are only $O(D_0)$ multiples since the primitive difference is a nonzero integer. Delete the first index of each such pair and both zeroth indices. The remaining distinct powers are separated as above. Applying the §6 fixed-degree upper argument with these $o(N)$ deletions gives joint cost at most $e^{-2NJ+o(N)}$.

If there is an exact equality then $g\ge M/N$. Collapse coincident powers into single coordinates, including time zero. All distinct exponents have gaps at least $g>D_0$, so after §5's shifts these coordinates are independent uniforms. Each shared coordinate uses the same shift in both rows. We claim an upper bound $O(e^{-(J+\eta)N})$ with fixed $\eta>0$ for two actual failures. The following half-tilt calculation supplies the strict gain, even though there need not be a double cost.

For an arc of length $p$ write
~~~math
f_p(t)=t(p+\epsilon)-\log(1-p+p e^t).
~~~
For every $p\in[0,1]$ in the scan, or just the fixed $p$ in the single test, one can choose finite $t>0$ with
~~~math
\tfrac12 f_p(t)+ f_p(t/2)>J.
~~~
Indeed if the supremum of $f_p$ is greater than $J$, use concavity and $f_p(0)=0$. For $p=0$ or $p+\epsilon>1$ the supremum is infinite. At $p+\epsilon=1$ the scan cost is strictly above $I$ by §4. At an interior minimizing length or the fixed feasible length take the positive optimizer and use strict concavity. By continuity and compactness a finite list of $t$ gives uniform slack. The same strict bound with slack $\eta>0$ holds if the displacement is slightly decreased. Thus round outward on a sufficiently fine fixed grid and enlarge by the shift width, using that reduced displacement. This covers actual failures except on the negligible large-shift event.

For two chosen arcs use exponential Markov with parameters $t_1/2,t_2/2$ on their shifted counts. At a shared coordinate Cauchy–Schwarz bounds the exponential moment by the geometric mean of the two full-tilt moments. At all other coordinates use the separate half-tilt moments. If $r$ is the shared fraction, the resulting exponent per sample is the sum over the two arcs of
~~~math
(r/2) f_p(t)+(1-r)f_p(t/2),
~~~
with the reduced displacement understood. Here $r\le1/3+1/N\le1/2$ eventually. By concavity this expression is smallest at $r=1/2$ on that range, so the sum exceeds $J+\eta$. The finite grid and bad shifts preserve the claimed bound. This classifies the loss needed for the second moment. An exact optimal joint rate for every overlap fraction is not claimed.

## 7. D2 · Fluctuations of the first location

Let $Z=\sum X_b$ in a shell over any $M_H$ prescribed members, and $\bar r^2=\int_0^1 r_N(t)^2\,dt$ (the mean square). Expanding the second factorial moment and the square about the shared-point predictor in §5 gives, for ordinary exponential base shells,
~~~math
\left|\mathbb E[Z(Z-1)]-M_H(M_H-1)\bar r^2\right|
\le C N^{-5} M_H^2 a_N^2+M_H e^{-2NJ+o(N)},
~~~
~~~math
\mathbb E[(Z-M_H r_N(\{x\}))^2]
\le C M_H a_N+C N^{-5} M_H^2 a_N^2.
~~~
Indeed the per-base polynomial exceptional multiplicity is absorbed into the first display's $o(N)$. Its term is $o(M_Ha_N)$, and the diagonal costs $O(M_Ha_N)$. The mixed term uses the last estimate of §5. For exponent shells the same inequalities hold with the first display's final term replaced by $O(M_H e^{-(J+\eta')N})$ for some $\eta'>0$, by §6. The lower bound $r_N(t)\ge c a_N$ now gives
~~~math
\Pr(Z=0)\le C/(M_H a_N)+C N^{-5}.
~~~
In fact the same bound holds for $Z<c M_H a_N/2$. This is a count statement. The first-location upper bound uses a shell wholly below the proposed cutoff. The converse must account for **all earlier bases**.

The shared point matters even far from arithmetic exceptions. For extreme discrepancy rotation makes $r_N$ constant. For the fixed interval,
~~~math
\frac{\bar r^2}{a_N^2}
\longrightarrow \frac{q^2}{p}+\frac{(1-q)^2}{1-p}
=1+\frac{\epsilon^2}{p(1-p)}.
~~~
Indeed conditional on the independent tail, the chance the first point hits is the conditional expected count divided by $N$, tending to $q$ by the geometric mass ratios of §4. Bayes' formula gives the two ratios $r_N/a_N$ on and off the interval. For $M_H a_N\to z\in(0,\infty)$ the fixed-test second factorial moment thus tends to $z^2(1+\epsilon^2/(p(1-p)))$. It cannot be replaced by the product-of-means answer. For star the formula retains the actual function $r_N$.

**Theorem 3.** Suppose in addition to §2 that $M_H\asymp H^\theta(\log H)^\beta$ on the large dyadic shells, for fixed $\theta>0,\beta\in\mathbb R$. For each of the three tests use
~~~math
h_N=\exp(NJ/\theta)\,N^{-(\alpha+\beta)/\theta}.
~~~
For Lebesgue measure, for the instantaneous and the persistent first failing bases,
~~~math
\log F=\log h_N+O_{\Pr}(1).
~~~
For the powers of one integer the same statement holds for $\log L$, using $\theta=1,\beta=0$ in $h_N$ for the **index** search. For every fixed $\zeta>0$ the corresponding almost sure windows eventually have half-width $(1+\zeta)\log N/\theta$ about $\log h_N$. Along $N=2^j$ one can use $(1+\zeta)\log j/\theta$. These windows are for each fixed tolerance. They do not assert a bounded almost sure error at all lengths.

**Proof.** Geometric summation gives $O(X^\theta(\log X)^\beta)$ allowed bases up to $X$ (split at $\sqrt X$ for either sign of $\beta$). Consider $1\le t\le N^C$ for any fixed $C$. To bound a first failure above $t h_N$ take the largest dyadic $H$ with $2H\le t h_N$. Then $M_H a_N\asymp t^\theta$ since $\log H\asymp N$. The void bound makes this upper tail $O(t^{-\theta}+N^{-5})$. An instantaneous hit also bounds the persistent location above in the sense $F_{\rm persistent}\le F_{\rm instantaneous}$.

For the lower tail first observe a coarse **uniform** Lebesgue estimate. By §2's fixed grid and digit cells there are $b_*,c_0>0$ such that for every integer $b\ge b_*$ the probability of extreme failure at length $n$ is $O(e^{-c_0 n})$. Choose an integer $l$ with $2^l\ge b_*$. For any base split the orbit by time residues modulo $l$. A failing arc forces excess above $\epsilon$ on one of the nonempty subsequences. Each subsequence has base $b^l$ and starts at $\{b^i x\}$, itself uniform by length preservation. A union over the residues and then over lengths $n\ge N$ bounds persistent extreme failure in **any** base by $O(e^{-cN})$ for some fixed $c>0$. Thus for $0<\gamma<\min(c,I(\epsilon))$ the probability of any failure through $e^{\gamma N}$ is exponentially small. This same estimate covers that many search indices in the exponent problem.

For every larger base, at lengths $N\le n\le3N$ the per-base probability is $O(n^\alpha e^{-nJ})$ uniformly. Apply the digit-cell upper bound of §2 to §4's mesh $1/n$. Covering each grid arc enlarges its probability by at most $2/b=o(1/n)$, so the same Stirling and gap estimates hold. For $n>3N$ use the coarser fixed-grid rate $J/2<\rho<J$ as in §6, valid at sufficiently large $b$. This gives $O(e^{-\rho n})$ there. Summing the two estimates gives $O(a_N)$ for the persistent event. The base count through $h_N/t$ therefore bounds the remaining lower tail by $O(t^{-\theta})$.

For the exponent search discard indices $m\le e^{\gamma N}$ using the same uniform estimate and use $b=b_0^m$ in the identical per-base upper bounds for the rest. For the other tail use the §6 exponent shell and its void bound. This gives the estimates with $\theta=1$ in index units. Taking fixed $t$ then sending it to infinity proves tightness. Taking $t=N^{(1+\zeta)/\theta}$ or $t=j^{(1+\zeta)/\theta}$ on the indicated subsequence and applying Borel–Cantelli gives the almost sure assertions. No independence between lengths is required.

For all bases or a fixed progression use $(\theta,\beta)=(1,0)$. For primes use $(1,-1)$, adding $\log N$ to each center in the opening table. For perfect $k$-th powers use $(1/k,0)$, multiplying each center by $k$. The weaker $H^{\theta+o(1)}$ hypothesis alone gives no specified power of $\log H$. A fixed progression can exclude every prime except finitely many, even while keeping the same exponential rate as the primes.

### Which bases can come first?

For the unrestricted search the prime center exceeds the unrestricted center by $\log N$. Hence $\log(F_{\rm primes}/F_{\rm all})=\log N+O_{\Pr}(1)$, since a difference of tight errors is tight even for dependent searches. In particular the probability that the first failure is prime tends to zero. This deduction uses **locations** in both searches. The existence of infinitely many prime failures by itself supplies no such comparison.

More quantitatively let $h_N=e^{NJ}N^{-\alpha}$ be the unrestricted center in base units. A prime first failure requires either no failure through $\sqrt N h_N$ or a prime failure by then. The void bound costs $O(N^{-1/2})$, and §2 gives $O(\sqrt N h_N/N)$ primes through that cutoff. Using the persistent per-base bound outside the exponentially small initial exception gives the following bound for the set $\mathbb P$ of primes.
~~~math
\Pr(F_{\rm all}\in\mathbb P)=O(N^{-1/2}).
~~~
Consequently almost surely the lengths with prime first failure have natural density zero. The expected fraction through $2^j$ is $O(2^{-j/2})$, summable in $j$, so the fractions tend to zero almost surely. Between such lengths the fraction is bounded by twice the next dyadic fraction. This does not exclude infinitely many prime first failures.

More generally any fixed set containing $o(X)$ integers through $X$ has vanishing first-hit probability. Use $t h_N$ with fixed $t$, apply the count times $O(a_N)$ after the small-base exception and then send $t$ to infinity. For the union of all proper perfect powers there are at most $\sqrt X\log_2 X$ possibilities by counting roots for exponents $2$ through $\lfloor\log_2 X\rfloor$. At $X=N^2h_N$ both the resulting early-hit bound and the void bound are summable. Almost surely the first failure is therefore eventually never a proper perfect power. These conclusions hold for each test and both time conventions at the prescribed fixed tolerance.

**First unsupported implications.** These estimates do not identify the first base at a given length, give an asymptotic equivalent for its prime probability or settle its distribution among fixed residue classes. A void-probability limit needs information beyond these pair estimates. The shared-point variance already obstructs a naive product calculation, and the lattice factor need not converge. Neither Poisson nor Gumbel convergence is inferred. Also §5 uses exact annihilation of every nonzero integer frequency by Lebesgue measure. Polynomially growing degrees with a common zeroth point do not justify that step for a general Fourier-decay law. The transfer in §§2–3 is on the exponential scale only.

## 8. Bounded identity diagnostics

**Finite certificate.** The protocol is fixed in [calculator.py](calculator.py) and checked independently by [verify.py](verify.py). Each of nine inputs uses $N=8,12$, $\epsilon=1/2$, integer bases 2 through 96 in increasing order, and all three instantaneous tests, with $p=1/4$ for the positive test. The stopping rule is first strict failure, first unresolved comparison, or exhaustion of the list. There is no extension of a censored run. No finite search here tests every future length.

### Enclosures fixed before testing

All input intervals have endpoints on the $2^{-256}$ grid. The exact numerators, base list, precision and sample convention are printed in [expected.txt](expected.txt).

* Four deterministic dyadics use one point in each quarter. For quarter $i=0,1,2,3$ take $r=3,5,7,11$ respectively, truncate $2^{254}\{\sqrt r\}$ to an integer, set its low bit to one, and add $i2^{254}$ for the numerator. These stratified inputs are a finite uniform-like control with no randomness assumption.
* For the singular image use the first 192 ternary digits $2s_j$, where $s_j$ is the parity of the number of ones in the binary representation of $j$, starting at zero. If their value is $y$, the whole Cantor cylinder lies in $[y,y+3^{-192}]$. Apply $\sqrt{1+Y}-1$ monotonically and round outward by integer square roots. This certifies the entire cylinder, including the indicated infinite continuation. The fair Cantor law is singular on a null set whose image here remains null by Lipschitz continuity. This chosen prefix has no asserted typicality.
* For $\sqrt2$ use floor and next integer at the scaled square root. For $e$ sum through $1/80!$ and add an upper remainder $2/81!$ by a geometric bound. For $\ln2=2\,\mathrm{atanh}(1/3)$ sum through power 191 and bound the remaining series by $2(9/8)/(193\cdot3^{193})$. For $\pi$ use $16\arctan(1/5)-4\arctan(1/239)$ with 80 alternating terms per arctangent and the first omitted term as error. Two tangent doublings give $120/119$, and subtraction gives tangent one in the first quadrant. Each series is rounded outward only after the indicated rational operations.
* The verifier checks the radical endpoints by squaring. Its other enclosures use the factorial series through 100 in reverse order, $\pi=4(\arctan(1/2)+\arctan(1/3))$ and $\ln2=2(\mathrm{atanh}(1/5)+\mathrm{atanh}(1/7))$. These identities follow from the tangent addition formula and $(3/2)(4/3)=2$. It uses 160 terms and twice the first omitted magnitude for each series, valid by the geometric ratios. The resulting intervals must lie inside the reported ones.

### Computing the supremum and the first identity

For the closed input interval propagate both endpoints by exact integer powers. If the integer parts differ, stop unresolved. Otherwise the fractional coordinates are affine on the box. Check that one order of the labels is valid at both ends, hence throughout. For sorted coordinates $z_1\le\cdots\le z_N$ put
~~~math
U=\max_j(j/N-z_j),\qquad V=\max_j(z_j-(j-1)/N).
~~~
The empirical initial-interval excess decreases with slope $-1$ between samples. Its supremum is $U$ by right limits at the last tied rank, its infimum $-V$ by the first tied rank. The extreme statistic is the oscillation $U+V$ and star is $\max(U,V)$. A maximizing extreme arc starts at the label giving $V$ and ends just after the one giving $U$, going forward modulo one. A coincident start and end gives the limiting zero span. For star a terminal interval records a negative initial excess. A `+` after a sample denotes a right limit, and labels are **zero-based orbit times**. These are supremum witnesses even when an endpoint cannot be included at the limiting length.

Each candidate is affine once order and wraps are certified. A maximizer common to both input endpoints works everywhere, including ties. The calculator uses a midpoint winner with deterministic tie breaking and requires dominance at both endpoints. It can conservatively return `UNRESOLVED` if a maximizer changes. For the fixed test any undecided half-open membership also stops the scan. Subtract the tolerance before checking the sign. Positive lower margin certifies failure, nonpositive upper margin certifies passage, and a straddling comparison is unresolved. All decisions use unrounded values. Printed margins are outward bounds in units of $10^{-12}$. The previous bases' largest upper margin is recorded separately. A censored row reports the statistic at the cap and leaves $F$ blank. An earlier unresolved base can never be skipped to claim a later first hit.

Every base comparison is checked a second way at both box endpoints. For extreme the verifier tries every oriented span from every sample, counting all points at directed distance at most its length. For star it enumerates both directions at each sample by direct counts. It checks the winning labels, exact margins, uninterrupted tested prefix and stopping rule. Trial division gives prime factors with multiplicity. The continued-fraction recurrence starts with denominators $1,0$ and replaces the pair by $q_{\rm current},a q_{\rm current}+q_{\rm previous}$ at digit $a$. Reciprocal steps reverse the enclosure endpoints. A differing next digit stops unresolved unless even the smallest possible next denominator exceeds 96. Exact rationals use their terminating expansion. Denominators through 96 are also reconstructed by evaluating the finite continued fractions from their last digit at both endpoints. The transcript records membership of $F$ and $F-1$ separately, including denominator one. The motivation for the latter is $D_2=1-\|(b-1)x\|$ in [Phase 93 Applications](../../phase93/Applications/README.md). No analogous characterization is assumed for larger $N$.

### Observed identities and controls

Each pair of entries below gives $N=8,12$ in order. A dash means censored through 96. None of the 54 protocol rows was unresolved.

| Input | Extreme | Star | Positive |
|---|---|---|---|
| Grid 0 | 12, 77 | 90, – | –, – |
| Grid 1 | 11, 11 | 11, 11 | –, – |
| Grid 2 | 2, 2 | –, – | –, – |
| Grid 3 | 3, 7 | 66, – | –, – |
| Curved cylinder | 2, 7 | 7, 7 | –, – |
| √2 | 4, 76 | 27, – | –, – |
| π | 2, 26 | 30, – | 78, – |
| ln 2 | 13, 76 | –, – | –, – |
| e | 5, – | 57, – | –, – |

| Group | Searches | Hits | Prime hits | $F$ a convergent denominator | $F-1$ a convergent denominator |
|---|---:|---:|---:|---:|---:|
| Four grid points | 24 | 12 | 8 | 2 | 4 |
| Curved cylinder | 6 | 4 | 4 | 3 | 1 |
| Four constants | 24 | 11 | 3 | 1 | 2 |

For example the curved sample has star identity 7, itself a convergent denominator. At eight samples the first extreme failure for $\ln2$ is 13, also a convergent denominator, whereas for $\sqrt2$ it is $4=2^2$ with neither 4 nor 3 in that list. The fixed test on $\pi$ first fails at $78=2\cdot3\cdot13$ at eight samples and has earlier equality. All 3,258 base comparisons concern only these bounded inputs. Repeated identities are counted once **per search**. No benchmark, prime frequency, limiting distribution or normality status follows.

For the §6 joint probabilities the verifier independently partitions the input circle two ways. Use the common grid of denominator twice the least common multiple of all sample multipliers for both bases, testing the left endpoints. Then sort the union of actual half-cell breakpoints and sum lengths by midpoint tests. The two rational masses must agree with each displayed value. Additional controls cover a repeated point, a two-point regular grid passing at equality, an excluded right endpoint, a margin spanning zero, ambiguous wraps and continued fractions, reversed input bounds, a disordered list, a changed margin and an incorrect denominator list. A deliberately mismatched transcript must be rejected before any stdout.

### Replay

For a custom bounded calculation, import the local module from this directory in Python 3.10 or later. For example the two points at base 2 below are a regular grid. They pass at equality and base 3 is the first failure.

~~~python
from fractions import Fraction as Q
from calculator import Box, search

x = Box(Q(1, 2), Q(1, 2))
status, trace = search(x, 2, Q(1, 2), "extreme", bases=range(2, 11))
print(status, trace[-1].base, trace[-1].margin)
~~~

Use a closed rational `Box(lo, hi)` for an inexact input. The other test names are `star` and `positive`, the latter accepting a rational `p`. The returned trace includes every earlier base and the stopping comparison. Read its last base as $F$ only when the status is `FAIL`.

From this directory, or with only the two scripts and transcript copied into an empty scratch directory, run

~~~sh
python -I -B calculator.py
python -I -B verify.py
python -I -B -O verify.py --check expected.txt
~~~

Each command must exit zero, write no stderr and reproduce `expected.txt` byte for byte. The verifier defaults to the sibling transcript. As negative controls run the following and require nonzero exit, empty stdout and `transcript mismatch` on stderr.

~~~sh
python -I -B verify.py --check calculator.py
python -I -B -O verify.py --check calculator.py
~~~

On Windows CPython 3.13.13 fresh package-local scratch runs in both modes, with and without the explicit transcript argument, reproduced 9,184 LF bytes, SHA-256 `337d9cc887b03f7da57f8f531fdaf3c374a529a1d7cd71d2fc1c887830de90df`. Each verifier run took under one second in that replay. Both modes also rejected separate mutations of `F=12` to `F=13`, the strict sign to a weak one, and the upper square-root endpoint to the lower one. The scripts need only the Python standard library and use exact arithmetic. No Lean or project-wide verification is claimed.

## 9. Dependencies and limits

| Prior work or input | Use and distinction |
|---|---|
| [Phase 93 Frontier §§1–3](../../phase93/Frontier/README.md) | Range conventions, digit cylinders, entropy minimization and Lebesgue unions. The fixed-tolerance exponential law alone does not give a logarithmic correction. |
| [GF-663 Resonance §§2–5](../../phase93/Resonance/README.md) | Tapered trials, row separation, partner counts and the shared-time-zero warning. Sections 5–7 here treat actual failure indicators and quantify the contribution of the common point. |
| [Phase 93 Applications](../../phase93/Applications/README.md) | Finite extreme caps, two-point identity and enclosure methods. Those worst-case caps have different quantifiers from a metric location and from the chosen diagnostic cap. |
| [A1](../Fourier/Lower/README.md) and [A2](../Fourier/Upper/README.md) | The block and small-base bounds, fixed-fraction cut, coefficient costs, leakage and variance. Section 2 changes the available number of bases. Section 3 changes the relevant frequency comparison. |
| [GF-665 curved images](../../phase93/Images/Decay.md) | Supplies examples of laws with polynomial decay. The finite curved cylinder calculation needs only radical bounds. |
| Classical binomial tails, Kolmogorov–Smirnov and Kuiper statistics | Stirling's formula and elementary exponential tilting are used above. The independent-point statistics correspond to the two-sided anchored and circular scans. No limiting empirical-process approximation or external scan asymptotic is invoked. |

This comparison is confined to the repository and standard mathematical tools. There is no literature priority claim. Sections 1–7 are paper arguments. The computations certify only §8's finite inputs and the listed controls. Cross-model review is not independent human peer review. Here $N$ counts orbit samples. A base with $\log b\asymp N$ already has $\log_2(b^{N-1})\asymp N^2$, and the power search can require exponentially more input bits. There is no universal fixed precision near equality, computable onset, or inference for any individual constant from the measure-one statements.
