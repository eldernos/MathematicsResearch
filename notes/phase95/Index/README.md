# How many distinct bases before the first failure?

**A1 · Paper proof.** Fix any infinite list $\mathcal L=(b_j)_{j\ge1}$ of distinct integers at least two. For almost every $x$ the first failing **index** satisfies

~~~math
\lim_{N\to\infty}\frac{\log J_{\mathcal L,x}(N,\epsilon)}{N}=I(\epsilon)
~~~

simultaneously for all real $0<\epsilon<1$ and all four discrepancy tests below. This holds for Lebesgue measure and separately for each probability satisfying (1). The list may skip bases, run backwards within arbitrary blocks and grow without any upper bound. One can prescribe countably many such lists and obtain all the conclusions on one set of full measure.

[Definitions](#1-tests-and-rate) · [Lower bound](#2-no-early-failure) · [Upper test](#3-detecting-strict-star-failure) · [Partner bound for H](#4-counting-smaller-partners) · [Variance and limit](#5-no-late-failure) · [A2](#6-changing-the-search) · [Finite certificate](#9-finite-certificate)

## 1. Tests and rate

Identify the circle with $[0,1)$. For a Borel probability $\mu$ let $e(t)=\exp(2\pi\mathrm i t)$, $\widehat\mu(h)=\int e(-hx)\,d\mu(x)$ for integer $h$, and $T(H)=\sup_{|h|\ge H}|\widehat\mu(h)|$. Assume

~~~math
\forall A>0\ \exists H_A\ge1\ \forall H\ge H_A,\qquad
T(H)\le\exp(-A\sqrt{\log H}). \tag{1}
~~~

Lebesgue measure has $T(H)=0$ for $H\ge1$. Polynomial Fourier decay also suffices since $\log H$ dominates $\sqrt{\log H}$. The required $A$ may change with the tolerance and the slack in the rate. We do not replace (1) by one prescribed constant.

At integer length $N\ge1$ and base $b$ use $y_i=\{b^ix\}$ for $0\le i<N$, with terminating radix expansions at endpoints. In particular $y_0=\{x\}$ is shared across all bases. For $0\le u\le v\le1$ put

~~~math
E_N([u,v))=N^{-1}\#\{0\le i<N:u\le y_i<v\}-(v-u).
~~~

Extreme discrepancy $D_N$ is the supremum of $|E_N|$ over those intervals, star discrepancy $D_N^\star$ the supremum with $u=0$. Empty and full intervals have zero error. Approximating endpoints from below by rationals, keeping zero fixed, preserves each sample's limiting membership, so the suprema are Borel. All failures below are strict. **Equality passes**, including equality to a supremum achieved only as a limit.

| Index | Failure required at base $b_j$ |
|---|---|
| Instantaneous extreme $J_{\rm E}$ | $D_N>\epsilon$ |
| Instantaneous star $J_{\rm S}$ | $D_N^\star>\epsilon$ |
| Persistent extreme $J_{\rm PE}$ | $D_n>\epsilon$ for some integer $n\ge N$ |
| Persistent star $J_{\rm PS}$ | $D_n^\star>\epsilon$ for some integer $n\ge N$ |

Take the least such $j$ with $\min\varnothing=\infty$, $\log\infty=\infty$. Write $J$ for any of them. The length of the passing prefix is $J-1$, zero at first-trial failure and infinite if all pass. For finite $J$ the winning base $b_J$ and the maximum $\max_{j\le J}b_j$ can differ. Both intermediate indices $J_{\rm E},J_{\rm PS}$ lie between $J_{\rm PE}$ and $J_{\rm S}$ by inclusion of events. Every index is nondecreasing in $\epsilon$.

Use natural logarithms and define

~~~math
D(q\Vert p)=q\log(q/p)+(1-q)\log((1-q)/(1-p)),
\qquad
I(r)=\inf_{0<p<1-r}D(p+r\Vert p).
~~~

For fixed $p$, the divergence and its first derivative in $q$ vanish at $q=p$, and its second derivative is $1/(q(1-q))\ge4$. Hence $I(r)\ge2r^2$, and $p=(1-r)/2$ gives finiteness. Increasing $r$ increases each feasible cost and shrinks the domain. Also $a\log(a/b)$ has nonnegative second differential $(da-(a/b)db)^2/a$ on positive pairs. Adding the complementary term gives joint convexity. Interpolating interior pairs arbitrarily close to the infima proves convexity of $I$, hence continuity on $(0,1)$ by the secant slope bounds on compact subintervals.

## 2. No early failure

Fix $0<\lambda<I(\epsilon)$ and $M_N=\lceil e^{\lambda N}\rceil$. We first prove eventual instantaneous extreme passage for the first $M_N$ entries. We give the natural-order argument too, to account for the very small bases where the one-block estimate need not work.

### Grid and block estimate

Choose $\lambda<\lambda_0<I(\epsilon)$, $0<d<\epsilon$ with $I(d)>\lambda_0$, and $\lambda_0<\rho<I(d)$. Choose $0<\delta<\epsilon-d$ so small that $(1-\delta)\rho>\lambda_0$ and a positive integer $g$ with $2/g<\epsilon-d-\delta$. For now set $s=\lfloor\delta N\rfloor$ and $r=N-s$.

A strict extreme failure gives a half-open circular arc of length $\ell$ with count $>N(\ell+\epsilon)$, by taking the complement of a negative excess interval if needed. Round the left endpoint down and the right endpoint up on a lifted grid of step $1/g$, then project to the circle. This contains the original arc even at grid ties. The new length $p<\ell+2/g<1$ gives a full count $>N(p+d+\delta)$. After losing at most $s$ hits the remaining count still exceeds $r(p+d)$. Thus $0<p<1-d$ and at most $g^2$ grid arcs $B$ need testing. In any partition of the remaining indices some block has excess above $d$ for this same arc.

For each such $B$ let $q=p+d$, $t=\log(q(1-p)/(p(1-q)))>0$, $a_0=e^{-tq}$, $w=a_0(e^t-1)$. Then

~~~math
a_0+wp=e^{-D(q\Vert p)}<e^{-\rho}.
~~~

There is a positive trigonometric polynomial $Q_B\ge a_0+w\mathbf1_B$ of mean $<e^{-\rho}$. Indeed the Fejér kernel

~~~math
F_k(z)=\frac{1}{k+1}\left|\sum_{j=0}^k e(jz)\right|^2
~~~

has degree $k$, integral one by orthogonality and, at circular distance $0<|z|\le1/2$, is at most $1/(4(k+1)|z|^2)$ by the geometric sum and $|\sin\pi z|\ge2|z|$. Its mass outside distance $v\in(0,1/2)$ is at most $\eta=1/(2(k+1)v)$. Enlarge $B$ by $v$ at both ends to $B^+$ of length $p+2v<1$. Then $Q_B=a_0+w(\mathbf1_{B^+}*F_k+\eta)$ dominates even on the closed original arc. Choose $v$ small and then $k$ large so that $a_0+w(p+2v+\eta)<e^{-\rho}$. Fix common degree and absolute coefficient sum bounds $K,C\ge1$ over this finite grid.

For $b>K$ and a consecutive block of length $l$ starting at or after $s$, the probability of more than $lq$ hits is bounded by

~~~math
e^{-\rho l}+C^l T(b^s). \tag{2}
~~~

If $Z$ is the block count, the product of the $Q_B(b^ix)$ on the block dominates $\exp(t(Z-lq))$, hence exceeds one on that event. Its expansion has coefficient sum in absolute value at most $C^l$. A nonzero row of integer coefficients $h_i$ with $|h_i|\le K$ and lowest occupied index $i_0$ gives frequency $\xi=\sum h_i b^i$ with $\xi/b^{i_0}\equiv h_{i_0}\pmod b$. Thus $|\xi|\ge b^s$. The zero row alone contributes the product of means. Integration proves (2) with no independence assumption.

### Natural order through the cutoff

Here is the needed [GF-674 lower estimate](../../phase94/Fourier/Lower/README.md). First, for any fixed $b\ge2$ and nonzero integer $h$, expanding the square gives

~~~math
\int\left|\sum_{i<N}e(hb^ix)\right|^2d\mu
\le N+2\sum_{j\ge1}jT(2^{j-1})=N+O(1).
~~~

Indeed for $i<j$ the difference frequency has modulus at least $2^{j-1}$ and (1) makes the series converge. Chebyshev along $N=k^2$ gives summable bounds for any positive fixed error in the normalized sum. By Borel–Cantelli and countable intersection over reciprocal integer errors, bases and frequencies, the averages tend to zero almost surely along squares, then at all lengths by the gap $2k+1$. Thus each $Q_B$ has orbit average tending to its mean at every fixed base. A full-sample failure forces one such average above one by $e^z\ge1+z$ and the grid count. The finitely many bases $b\le K$ therefore pass eventually together.

For $K<b\le e^{\lambda_0 N}$ set $u=\log(bN)$ and $l_0=\lceil T_0u\rceil$ with constant $T_0>5/\rho$. If $r\le l_0$ take one block. Otherwise take blocks of length $l_0$ appending any remainder to the last full block. Eventually every length is at most $2(T_0+1)u$, and uniformly

~~~math
\frac{u}{\sqrt{s\log b}}
\le \sqrt{2/\delta}\left(\sqrt{\lambda_0}+1/\sqrt{\log 2}\right),
~~~

by $s\ge\delta N/2$ and $\log N\le\sqrt N$. Choose $A$ in (1) greater than this bound times $2(T_0+1)\log C+5$. Eventually $2^s\ge H_A$ and the second term in (2) is at most $(bN)^{-5}$. For split blocks so is the first term. On the whole remainder use its actual first term $e^{-\rho r}$. The total failure probability for these bases is at most

~~~math
g^2\left(e^{\lambda_0 N-\rho r}+2N\sum_{b\ge2}(bN)^{-5}\right),
~~~

summable by the chosen slack. Thus almost surely all $b\le\lfloor e^{\lambda_0 N}\rfloor$ pass eventually. Increasing the length only enlarges this numerical cutoff, giving persistent passage there as well. This covers $b\le M_N$ eventually, including the ceiling.

### Beyond the cutoff in a prefix

Among the first $M_N$ entries at most $M_N$ exceed $M_N$. For each use (2) on the **whole** retained block. The probability of any such failure is bounded by

~~~math
g^2 M_N\left(e^{-\rho(N-s)}+C^N T(M_N^s)\right). \tag{3}
~~~

Here $\log(M_N^s)\ge(\delta\lambda/2)N^2$ eventually. Take $A\sqrt{\delta\lambda/2}>\log C+\lambda+1$ in (1). Both terms after multiplication are summable. Neither estimate uses an upper bound for a listed base.

Almost surely for every sufficiently large $N$ the entire prefix passes instantaneously. For every $n\ge N$ this same prefix is contained in the first $M_n$ entries of the same list. This inclusion gives $J_{\rm PE}>M_N$. Discrepancy itself need not be monotone in length. Section 6 treats changing lists.

## 3. Detecting strict star failure

Now fix $\lambda>I(\epsilon)$ and again $M_N=\lceil e^{\lambda N}\rceil$. Keep the bases at least $H=\lfloor M_N/2\rfloor$ among the first $M_N$ entries. Since there are at most $H-2$ smaller integers at least two for large $N$, the resulting set $\mathcal B$ has $m\ge M_N/2$ elements. We rebuild the [GF-674 upper test](../../phase94/Fourier/Upper/README.md) with fresh constants independent of $\mathcal B$.

Choose $I(\epsilon)<\lambda'<\lambda$, then $0<p<1-\epsilon$ with $D(p+\epsilon\Vert p)<\lambda'$. By continuity choose $\tau\in(p+\epsilon,1)$ and $0<w<p/4$ so that $\tilde p=p-3w$ satisfies $D(\tau\Vert\tilde p)<\lambda'$. Take

~~~math
0<\sigma<\tau-p-\epsilon,\qquad
0<\delta\le1-\frac{p+\epsilon}{\tau-\sigma}.
~~~

Use $s=\lfloor\delta N\rfloor$, $r=N-s$, $k=\lceil\tau r\rceil$, $Q=\{s,\ldots,N-1\}$. Thus $N(p+\epsilon)\le r(\tau-\sigma)$. Choose $0<\eta<\sigma$ with $(1-\delta)D(\sigma\Vert\eta)>2\lambda$, possible since the divergence tends to infinity as $\eta$ decreases to zero.

On the circle let $g$ equal one on $[2w,p-2w]$, vanish outside $[w,p-w]$ and interpolate linearly on both ramps. With $K=\lceil1/(2w\eta)\rceil$ the polynomial $f=g*F_K$ has degree at most $K$, mean $\tilde p$ by area and $0\le f\le1$. For $t$ outside $B=[0,p)$, including $p$, the integrand vanishes at shifts of modulus $<w$, so $f(t)\le\eta$ by the kernel tail in §2. The same bound holds at zero, which still counts as a visit.

Given $x,b$, let $W_b(x)$ be the probability of at least $k$ successes in independent auxiliary trials $U_i<f(y_i)$ for $i\in Q$, with $U_i$ uniform on $[0,1)$. This defines a function of $x$ in $[0,1]$. Only these auxiliary variables are assumed independent. Star passage implies that the full count in $B$ is at most $N(p+\epsilon)$. Even if every retained visit succeeds, at least $\sigma r$ successes outside $B$ are needed. These require $U_i<\eta$. Applying exponential Markov to the number of such small uniforms among all $r$ trials at parameter $\log(\sigma(1-\eta)/(\eta(1-\sigma)))$ gives

~~~math
D_N^\star\le\epsilon\quad\Longrightarrow\quad
W_b(x)\le e^{-rD(\sigma\Vert\eta)}\le e^{-2\lambda N}. \tag{4}
~~~

In particular the test may have positive probability on passage. The discarded samples, including time zero for large $N$, are absent only from the auxiliary trials.

Expand over binary success patterns with at least $k$ ones. Each pattern contributes the product of one factor $f$ or $1-f$ per coordinate. Hence

~~~math
W_b(x)=\sum_h\alpha_h e(x\xi_b(h)),\qquad
\xi_b(h)=\sum_{i\in Q}h_i b^i,\qquad h\in\{-K,\ldots,K\}^Q.
~~~

The coefficients are independent of $b$. Each coefficient of a nonnegative factor is bounded in modulus by its mean. Summing over all patterns and multiplying the coordinate bounds gives $\sum_h|\alpha_h|\le(2K+1)^r\le(6K)^N$, since the two means sum to one. For $b>K$ the lowest-index argument of §2 gives $|\xi_b(h)|\ge b^s$ for $h\ne0$. Thus for all sufficiently large $N$ the common constant coefficient satisfies

~~~math
a=\alpha_0=\Pr\{\mathrm{Bin}(r,\tilde p)\ge k\}\ge e^{-\lambda' N}. \tag{5}
~~~

Indeed eventually $0<k<r$. For $q=k/r$, consecutive binomial masses at parameter $q$ have ratio $(r-l)k/((l+1)(r-k))$ from $l$ to $l+1$. A mode is $k$, of mass at least $1/(r+1)$. Changing parameter to $\tilde p$ multiplies this mass by $e^{-rD(q\Vert\tilde p)}$. Since $q\to\tau$ and $r/N\to1-\delta$, the negative log of this lower bound divided by $N$ tends to $(1-\delta)D(\tau\Vert\tilde p)<\lambda'$. This proves (5) before integration against $\mu$.

## 4. Counting smaller partners

**Finite lemma for H.** Take integers $K\ge1$, $H\ge4K+2$, $1\le s<N$ and any finite set of $m$ distinct integers at least $H$. Put $L=H^{s-1}$. A pair is near if some two nonzero rows in the box of §3 satisfy $|\xi_b(h)+\xi_c(l)|<L$, regardless of their coefficients in the expansion. Every diagonal is near by opposite rows. A single nonzero row against a zero row gives modulus at least $H^s>L$. The two zero rows give the constant product $a^2$. Equality at $L$ does not witness nearness.

Orient a near pair by **numerical** size $b\ge c\ge H$, interchanging the rows if necessary. Let $i,j$ be the highest occupied indices, $u=|h_i|$, $v=|l_j|$. The sum of the moduli of the two tails is at most

~~~math
K\frac{b^i-b^s}{b-1}+K\frac{c^j-c^s}{c-1}
\le \frac{K}{c-1}(b^i+c^j).
~~~

This includes empty tails. Also $L\le c^{s-1}\le(b^i+c^j)/(2c)$. Thus the modulus of the sum of the two signed top terms is bounded by $\theta(b^i+c^j)$ with $\theta=2K/(c-1)<1/2$. Equal signs would give at least $b^i+c^j$. The signs oppose, and for $X=ub^i$, $Y=vc^j$,

~~~math
|X-Y|\le\frac{2K}{c-1}(b^i+c^j)\le\theta(X+Y). \tag{6}
~~~

Consequently $R=\max(X,Y)/\min(X,Y)\le(1+\theta)/(1-\theta)$, so $R-1\le4\theta$. In particular

~~~math
|i\log b-j\log c+\log(u/v)|=\log R\le\frac{8K}{c-1}.
~~~

Put $z=(ub^i/v)^{1/j}$. Dividing by $j$ bounds $|\log(z/c)|$ by $8K/(j(c-1))$. For $c-1\ge8K$ this is at most one, and $|e^t-1|\le2|t|$ for $|t|\le1$ by convexity on $[0,1]$ and the tangent at zero. Hence $|z-c|\le16Kc/(j(c-1))\le32K/j$.

**Shorter algebraic version.** Under just the stated finite hypotheses take any positive real $z$ with $vz^j=ub^i$. Write $D=\max(z,c)/\min(z,c)$. Then $D^j=R$. Bernoulli's inequality, or the geometric sum for $D^j-1$, gives

~~~math
j|z-c|=j\min(z,c)(D-1)\le c(R-1)
\le\frac{8Kc}{c-1}\le16K. \tag{7}
~~~

This stronger bound needs no logarithm, shell endpoint or bound on $b/c$. In particular two eligible integers $c_1\le c_2$ at fixed $b,i,j,u,v$ satisfy $j(c_2-c_1)\le32K$ by (7). To eliminate roots from the proof as well, use
$(c_2/c_1)^j\le(1+8K/(c_1-1))(1+8K/(c_2-1))$ from (6). This gives the looser bound $j(c_2-c_1)\le64K$ by expanding, using $8K/(c_1-1)\le2$, $c_1/(c_1-1)\le2$ and Bernoulli.

For fixed $b,i,j,u,v$ the center $z$ is fixed. The width $32K/j$ on each side permits at most $1+\lfloor64K/j\rfloor$ integer partners $c\le b$. Union over the $r^2 K^2$ tuples, with no multiplicity for the lower digits. Let $C_K=(1+64K)K^2$, $P_b$ be the set of near partners $\le b$, and $P$ the set of ordered near pairs. Then

~~~math
|P_b|\le C_K r^2,\qquad
|P|=2\sum_b|P_b|-m\le2C_K m N^2. \tag{8}
~~~

Symmetry counts each off-diagonal pair twice and each diagonal once. This is a total bound. In the other direction fix $K=s=1$, $H=c=10$ and $j=N-1\ge3$. Each integer $b=10^j+\sum_{l=1}^{j-1}d_l10^l$ with $d_l\in\{-1,0,1\}$ is larger than $c$ and gives an exact cancellation against the lone term $b^1$. All $3^{j-1}$ values are distinct by reducing the first differing digit modulo ten after division by its power. Thus a uniform $O_K(N^2)$ bound on **larger** partners per smaller base would be false for the finite lemma.

## 5. No late failure

Return to §3. Now $\log H=\lambda N+O(1)$, so $\log L=\delta\lambda N^2+O(N)$. Choose $A\sqrt{\delta\lambda}>2\log(6K)+4\lambda$ in (1) after fixing the test. For all sufficiently large $N$,

~~~math
(6K)^{2N}T(L)\le E,\qquad E=e^{-4\lambda N}.
~~~

This one cutoff handles every retained base and every far pair, however large the frequencies. For every base in the first estimate and every far pair in the second, integration of the expansions gives

~~~math
|\mathbb E W_b-a|\le E,\qquad
|\mathbb E(W_bW_c)-a^2|\le E.
~~~

All means and $a$ are in $[0,1]$, so far covariances have modulus at most $3E$. Eventually $E\le a/4$. Near covariances, diagonals included, are bounded above by $\mathbb E(W_bW_c)\le\mathbb E W_b\le5a/4$. This factor of $a$ is essential. For $S=\sum_{b\in\mathcal B}W_b$, we have $\mathbb E S\ge3ma/4$ and by (8)

~~~math
\frac{\mathrm{Var}(S)}{(\mathbb E S)^2}
\le\frac{40 C_K N^2}{9ma}+\frac{16e^{-4\lambda N}}{3a^2}. \tag{9}
~~~

The right side is $O_K(N^2 e^{-(\lambda-\lambda')N}+e^{-(4\lambda-2\lambda')N})$ by (5) and $m\ge M_N/2$. Chebyshev bounds $\Pr(S<ma/2)$ by nine times (9), since the deviation is at least a third of the mean. Borel–Cantelli yields $S\ge ma/2$ eventually almost surely. If every base passed star, (4) would give $S\le me^{-2\lambda N}<ma/2$. In fact at least $ma/3$ bases fail strictly eventually, since each failure contributes at most one. Hence $J_{\rm S}\le M_N$.

**Simultaneity.** Intersect the full-measure events in §§2–5 for rational tolerances and positive rational rates strictly on the appropriate sides of $I$, and for every list in a prescribed countable collection. Given real $\epsilon$ and $0<t<I(\epsilon)<u$, continuity gives rational $d_-<\epsilon<d_+$ in $(0,1)$ and rational rates $t<\lambda_-<I(d_-)$, $I(d_+)<\lambda_+<u$. Monotonicity in tolerance gives, eventually for all four versions,

~~~math
\lceil e^{\lambda_-N}\rceil<J(N,\epsilon)\le\lceil e^{\lambda_+N}\rceil.
~~~

Let $t,u$ tend to $I(\epsilon)$. This proves A1, including eventual finiteness and divergence of $J$. Thus $J-1$ has the same limiting rate once positive. The Borel event of these countable rational comparisons works for every law (1) in the sense that each gives it measure one. Onsets may depend on the point, list, tolerance and rates. There is no assertion at the exact critical budget or for varying tolerances.

## 6. Changing the search

**A2 · Paper deductions.** The following comparisons use the same measure hypotheses. Every collection under discussion is prescribed before sampling, except for the explicit adaptive control.

### Finite sets and families of rules

At length $N$ prescribe a finite family of $R_N\ge1$ finite sets of distinct bases with $\log R_N=o(N)$. No nesting is required. Persistent tests on a set in this family keep that very set at every length $n\ge N$. Almost surely, for every fixed tolerance and any $0<\lambda_-<I(\epsilon)<\lambda_+$, eventually both assertions hold throughout the family.

* Every set of size at most $\lceil e^{\lambda_- N}\rceil$ passes persistent extreme.
* Every set of size at least $\lceil e^{\lambda_+ N}\rceil$ contains an instantaneous star failure.

For the second assertion choose a prescribed subset of the indicated size from each qualifying set. The bound from (9) times $R_N$ is summable, without a union over later lengths. For the first assertion, at length $n$ form the union of all qualifying small sets prescribed at **any** $N\le n$. Its size is at most

~~~math
\sum_{N\le n} R_N\lceil e^{\lambda_-N}\rceil\le e^{(\lambda_-+o(1))n}.
~~~

Indeed bound $R_N$ eventually by $e^{\eta N}$ for arbitrary $\eta>0$ and sum geometrically. Choose $\lambda_-<\lambda_0<I(\epsilon)$. For all large $n$ this union has size at most $M_n=\lceil e^{\lambda_0 n}\rceil$. The natural-order persistent estimate of §2 at an intermediate exponent above $\lambda_0$ handles bases through $M_n$. For larger members apply (3) at length $n$ with rate $\lambda_0$ and fresh slack. Its summability covers all these unions. Thus once $N$ is sufficiently large every length $n\ge N$ passes for all the original small sets. Testing only the sets newly prescribed at $n$ would miss earlier selections. Nesting was used in §2 solely to avoid this additional union. Rational comparisons as in §5 give the simultaneous assertions, using slightly larger small budgets and slightly smaller large budgets when needed.

For $R_N$ predetermined **ordered** injective searches, apply the assertions to their prefixes at each rational rate, intersecting countably many events. Infinite searches therefore satisfy

~~~math
\max_{1\le h\le R_N}
\left|N^{-1}\log J_{\mathcal L_{N,h},x}(N,\epsilon)-I(\epsilon)\right|
\longrightarrow0.
~~~

Finite lists have the same conclusion if their minimum length eventually exceeds a budget of rate strictly above $I(\epsilon)$, for that tolerance. Short lists may be exhausted with no failure. The set statements alone locate no rank inside an unordered set. This uniform result even permits choosing from the prescribed menu after seeing $x$. A decision rule with many possible output prefixes must account for all those possibilities. Countably many fixed lists in A1 give individual convergence with potentially different onsets.

### Reading repeated entries

Write $d(m)$ for the number of distinct bases in the first $m$ entries, $d(0)=0$. If bounded, the whole list passes eventually even persistently by the fixed-base argument of §2. In particular repeating base two gives $J=\infty$ eventually. Otherwise let $\mathcal D$ list first appearances and $t(k)=\min\{m:d(m)\ge k\}$. For every test, including persistence at the same base,

~~~math
J_{\mathcal L}=t(J_{\mathcal D}),\qquad
J_{\mathcal L}\le m\ \Longleftrightarrow\ J_{\mathcal D}\le d(m),
~~~

where $t(\infty)=\infty$. This holds pointwise since repetition cannot change the outcome. Put

~~~math
\theta_-=\liminf_{m\to\infty}\frac{\log d(m)}{\log m},\qquad
\theta_+=\limsup_{m\to\infty}\frac{\log d(m)}{\log m}.
~~~

Almost surely for all four tests and every fixed tolerance, with $I/0=+\infty$,

~~~math
\liminf_N\frac{\log J_{\mathcal L}}{N}=\frac{I}{\theta_+},
\qquad
\limsup_N\frac{\log J_{\mathcal L}}{N}=\frac{I}{\theta_-}. \tag{10}
~~~

Indeed $d(J_{\mathcal L})=J_{\mathcal D}$ eventually and $\log J_{\mathcal D}/N\to I$, giving the lower bound on the liminf and upper bound on the limsup by eventual exponent bounds. To see both extremes are reached, fix $0<\eta<I$. Along $m\to\infty$ attaining $\theta_+>0$ in the limit use $N=\lfloor\log d(m)/(I+\eta)\rfloor$. Then $J_{\mathcal D}\le d(m)$ eventually, so the liminf is at most $(I+\eta)/\theta_+$. Along a sequence attaining $\theta_-$ use $N=\lceil\log d(m)/(I-\eta)\rceil$. Now $J_{\mathcal D}>d(m)$ eventually by the strict rate slack, so the limsup is at least $(I-\eta)/\theta_-$, infinite if $\theta_-=0$. Both choices of $N$ tend to infinity. Let $\eta$ decrease to zero. If $\theta_+=0$ the first lower bound already gives divergence.

Thus $d(m)=m^{\theta+o(1)}$ gives reading rate $I/\theta$, with distinct-trial rate still $I$. For example, place new entries at perfect squares, repeating the first entry elsewhere, for rate $2I$. To realize oscillations start with two distinct entries and alternate repeating the first until the exponent is at most $1/3$, then appending fresh bases until it is at least $2/3$. Each stage ends since continuing it forever would give exponent zero or one. During repetition the exponent decreases, and during insertion it increases since $\log(m-a)/\log m$ increases for fixed $a\ge0$ and $m-a\ge1$. The single-step changes tend to zero by $d(m+1)\le d(m)+1$. Thus (10) gives rates $3I/2$ and $3I$ for the lower and upper limits.

### Adaptive control

Fix a tolerance, for instance $1/2$, and take the natural list in §5 at a supercritical rate. Almost surely the number of instantaneous star failures in its prefix eventually exceeds $2N$ at **every** length $N$, by (5) and the $ma/3$ bound. For such an $x$ build a permutation in stages $N=1,2,\ldots$. Append the least unused failing base in this prefix if available, then append the least unused integer at least two. The second step ensures surjectivity. Fewer than $2N$ bases were used before stage $N$, so eventually $J_{\rm S}(N,1/2)\le2N$ in this one permutation, and the other three indices are no larger. All four rates there are zero. Consequently A1 cannot hold on one full-measure set for every permutation. Even a countable collection of all finite rearrangements of natural order has no common onset for the lower bound, since at each such length a failure can be moved to trial one. No computability of the adaptive permutation is asserted.

## 7. Converting rank to numerical size

For an increasing list let $F=b_J$ be the first failing base. If $\log b_j/\log j\to\kappa$ is finite, then $\log F/N\to\kappa I(\epsilon)$ by substitution. This also gives the same rate for $F-1$.

* In any fixed infinite arithmetic progression with positive integer step, $b_j=qj+O(1)$, so $\kappa=1$ regardless of coprimality.
* For increasing primes, $\kappa=1$ by an elementary estimate. Each prime $p\le2n$ contributes at most $\log(2n)$ to $\log\binom{2n}{n}$ since each factorial floor difference at a power of $p$ is zero or one. The central coefficient is at least $4^n/(2n+1)$ by maximality. Thus $\pi(2n)\gg n/\log n$, giving $p_j\ge j$ and $p_j=O(j\log j)$ by taking $n$ a large constant times $j\log j$ rounded up. This concerns a search restricted to primes.
* For $b_j=(j+1)^k$ with fixed integer $k\ge1$, the rate is $kI$. More generally a counting function $X^{\theta+o(1)}$, $\theta>0$, gives $\kappa=1/\theta$ by evaluation at $X=b_j$. The dyadic count hypothesis of [GF-678 §§2–3](../../phase94/FirstFailure/README.md) implies this by summing geometric upper bounds and using the last complete dyadic block for the lower bound.
* For $b_j=a^j$ with integer $a\ge2$, $\log\log F=\log J+\log\log a$. For $b_j=2^{2^j}$, $\log\log\log F=\log J+O(1)$ eventually. Thus each indicated iterated log divided by $N$ tends to $I$, despite unbounded consecutive ratios in the second list. The bases $2^h,2^{h^2}$ can even share the positive-time sample at indices $h,1$ when $N>h$. Such exact relations are charged in (8).
* An erratic injective example alternates $b_{2j-1}=2^{2^j}$ and $b_{2j}=2j+1$. At even indices the largest base seen can greatly exceed the current base. For dense clusters take $A_1=16$, $A_{j+1}=2^{A_j^2}$ and concatenate the integers in $[A_j,2A_j)$ in reverse order within each cluster. Both have the same trial-index law. Neither example requires a numerical size law for the winner. In general even the smallest possible maximum of $m$ distinct trials is $m+1$, while there is no upper bound from $m$ alone.

## 8. Scope and the second-order question

The nearest inputs are the grid, fixed-base and block arguments of [GF-674 lower](../../phase94/Fourier/Lower/README.md), the taper, coefficient and moment estimates of [GF-674 upper](../../phase94/Fourier/Upper/README.md), and the restricted searches of [GF-678](../../phase94/FirstFailure/README.md). The change in (6) is to retain the **smaller actual base** in the denominator. This yields absolute width and a total count across arbitrary scales. All analytic steps needed for A1 were given above. The finite statements (6)–(8) are interfaces for Package H. No Lean verification is claimed here.

**For Package E.** A rank correction and a numerical correction can differ even deterministically. For example $\log b_j=\kappa\log j+\beta\log\log j+O(1)$ gives $\log b_J=\kappa\log J+\beta\log N+O(1)$ almost surely by A1. The list $b_j=\lceil j\log(j+1)\rceil+1$ has $\kappa=\beta=1$ and is strictly increasing by the derivative bound for $j\ge1$. Under Lebesgue measure [GF-678 §7](../../phase94/FirstFailure/README.md) gives tight errors in probability about $NI$ for star and $NI-\log N$ for extreme in natural order, with the prime-restricted **base** centers shifted by $+\log N$. The order-free analogue for **rank** in arbitrary lists is left to [Package E](../../../docs/phase95-dispatch.md). In (9) the fixed entropy slack, fixed fraction of omitted samples and polynomial partner cost do not give a tight window at $ma$ of order one. A sharper argument needs control of actual simultaneous hits on exceptional pairs across scales, including shared powers and the common zeroth observation. No limiting distribution follows from (9).

These are metric paper proofs. They give no computable onset, efficient way to generate the bases or uniform precision for testing a real near equality. They do not select a specific typical point as in the separate [GF-676 construction](../../phase94/Typicality/README.md), establish a benchmark status or claim literature priority. Cross-model review is not independent human peer review.

## 9. Finite certificate

[verify.py](verify.py) uses integer arithmetic and the Python standard library. [expected.txt](expected.txt) records the LF output. The computation checks finite instances of §§3–4 only.

* For each listed base it enumerates every signed row including zero. For every ordered base pair it scans all row pairs. After separating the zero rows it counts exact cancellations, residuals of magnitude strictly between zero and $L$, and residuals of magnitude exactly $L$. A second calculation builds frequencies by Horner's rule and compares the multiplicities by binary searches. A base pair is classified as exact if it has any nontrivial exact witness, near-only if it has a strict interior witness but no exact one, and far otherwise. Boundary witnesses alone do not qualify.
* The three mixed lists include powers of six and ten at widely separated scales. For example $16^3=8^4$, $11^3-6^4=35<36$, $17^2-2\cdot12^2=1<10$, and $11^3-11^2-10^3-2\cdot10^2=10$ is on the excluded boundary. For each oriented witness the verifier checks both tails, signs, residual budget, (6), the ratio bound and both widths by clearing denominators and taking integer powers. It groups actual partners by $(b,i,j,u,v)$, checks diameter and cardinality, then compares the full ordered count with (8). The final scan has 530 bases and a bound of 65 smaller partners including self, so the bound is nonvacuous.
* The reverse count in §4 with $j=10$ produces 19,683 distinct exact partners, exceeding even $65N^2$ at $N=11$. The check rejects applying the per-tuple bound backwards. Other checks reject deleting a diagonal, counting a duplicate trial, and treating the two time-zero terms as separated. Indeed $6^0-100^0=0$ even though $|6^2-100^2|\ge6$. Time zero stays in the actual discrepancy.
* For the leakage control take $x=1/4$, $b=5$, $N=32$, $s=1$, $p=1/8$, $\epsilon=3/4$. All samples equal $1/4$, so star passes at equality with no visits. At $\tau=15/16$, $\sigma=1/32$, 30 of 31 successes are needed. Assigning the allowed off-interval upper bias $1/D$ with $D=2^{256}$ to each trial gives exact tail $(1+31(D-1))/D^{31}$, positive and at most $4^{-32}$. The zero allowance is rejected. This calculation tests the leakage estimate without evaluating the taper. In the actual convolution $f$ is also strictly positive everywhere because $g$ is positive on an interval and the kernel has only finitely many zeros.

### Replay

In a fresh directory containing just the script run either command. For an additional internal comparison copy the transcript alongside it and append `expected.txt` to the command.

~~~sh
python -I -B verify.py
python -I -B -O verify.py
~~~

On Windows CPython 3.13.13 each mode in a separate fresh directory, both alone and with the comparison argument, exited zero with empty stderr and stdout identical to all 810 bytes of the transcript (SHA-256 `064a72135f8a20b0a5f67620ff0fb56800cd80c86f41923bc5a77c1165b826c9`). Both modes rejected a copy with its final LF changed to an exclamation mark, exiting one with empty stdout and `transcript mismatch` on stderr. This replay does not certify an infinite limit or a Fourier hypothesis.
