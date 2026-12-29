# How much of a real must one read to choose a failing base?

**D2 · Paper proof.** For any fixed $0<\epsilon<1$, the sharp leading cost of one choice is $a(\epsilon)N^2$ binary digits. The same cost holds for any subexponential list. At positive list rate the exact strict boundary is a minimization over **two frequencies for one interval**. The front frequency determines how many bases survive the prefix test. The remaining frequency determines the list size.

## 1. Experiment and conclusions

Take one Lebesgue-uniform $x\in[0,1)$, using terminating expansions. At each integer $N\ge1$ the observer receives $N$ and just the first $m_N$ binary fractional digits (the padded integer $\lfloor 2^{m_N}x\rfloor$). A prescribed rule returns at most $K_N\ge1$ integer bases $b\ge2$. Schedules and all the rules, which can vary with $N$, are fixed before sampling. There is no feedback, extra query, memory of longer prefixes or data specific to the realized $x$. Arbitrary noncomputable tables on these finite domains are allowed. Random output laws may depend on the prefix but must be conditionally independent of the hidden tail given it. Joint probabilities include the randomization. No independence across horizons is needed.

At length $M$ use $y_i=\{b^ix\}$ for $0\le i<M$, including $y_0=x$. Take the supremum of the absolute difference between frequency and length over half-open intervals in $[0,1)$ for extreme discrepancy $D_M$, or initial intervals for star $D_M^*$. A **success** means some listed base has discrepancy **strictly above** $\epsilon$. Equality passes. Instantaneous means $M=N$, persistent means some $M\ge N$ at that listed base. Instantaneous star implies all three other successes, and persistent extreme contains all four. Complementing a deficit converts extreme failure to positive excess on a half-open circular arc. Rational endpoint approximation from below (zero fixed) gives Borel events.

Write natural logarithms for costs and define

~~~math
D(q\Vert p)=q\ln(q/p)+(1-q)\ln((1-q)/(1-p)),
\qquad I(e)=\inf_{0<p<1-e}D(p+e\Vert p),\qquad
a(e)=I(e)/\ln 2 .
~~~

Use zero for a zero numerator term, infinity for positive mass against zero mass. Set $I(0)=0$, $I(1)=+\infty$. [GF-663 §2](../../phase93/Frontier/README.md) gives a unique interior minimizer, continuity and strict increase on $(0,1)$, and $I(e)\ge2e^2$.

**One choice.** For every prescribed rule and each fixed $c<a(\epsilon)$, on all horizons with $m_N\le cN^2$ the probability of persistent extreme success is $O(e^{-\eta N})$ for some $\eta>0$ uniform in the rule. Thus almost surely only finitely many such horizons succeed. For each fixed $c>a(\epsilon)$ a computable rule succeeds at instantaneous star almost surely at all sufficiently large horizons with $m_N\ge cN^2$. The rule can hardwire finitely many rational slack parameters even for a fixed noncomputable tolerance. This is existence per strict margin, with no effective onset. This gives the following four comparisons for $m_N/N^2$.

| Strict comparison with $a(\epsilon)$ | Consequence almost surely |
|---|---|
| limsup below | Each prescribed rule succeeds only finitely often |
| liminf below | Each prescribed rule misses infinitely often |
| liminf above | One rule succeeds eventually |
| limsup above | One rule succeeds infinitely often |

The probability-one set may depend on the rule. Countable prescribed collections allow intersection. The assertion for all noncomputable rules on one common set would be false (§6). No conclusion is inferred at equality from these comparisons.

**Lists.** Put $h_N=m_N\ln 2/N^2$, $\lambda_N=\ln K_N/N$. For $0\le r\le1$, $0<p<1$, $p\le u,v\le1$ define

~~~math
A=rD(u\Vert p),\qquad B=(1-r)D(v\Vert p),\qquad T=A+B .
~~~

Define the necessary prefix rate in nats by

~~~math
H_\epsilon(\lambda)=\min \{rT \mid ru+(1-r)v\ge p+\epsilon,\ B\le\lambda\}.
\tag{1}
~~~

Here $r$ is the visible fraction of the orbit. $p$ is an arc length. The empirical frequencies sought on the front and back are $u,v$. Zero-weight blocks cost zero.

* If $h<H_\epsilon(\lambda)$, then at every horizon with $h_N\le h$ and $\lambda_N\le\lambda$ every prescribed rule has persistent extreme success probability $O(e^{-\eta N})$. This still holds with both caps increased by some fixed positive amount.
* If $h>H_\epsilon(\lambda)$, a computable search gives eventual instantaneous star success almost surely along the horizons with those resources available ($h_N\ge h$, $\lambda_N\ge\lambda$). The construction works with slightly reduced rates, keeping a zero list rate at zero. For varying caps truncate the search output at the prescribed cap. This last operation needs access to the cap if it varies noncomputably. For eventual budgets with fixed slack, a computable rule using only the prefix and $N$ works by hardwiring finitely many initial exceptions. For $\lambda>I(\epsilon)$ even an empty prefix suffices by [GF-684 §§3–5](../../phase95/Index/README.md), using a predetermined initial list at an intermediate exponential rate.

Thus for $m_N/N^2\to c$, $\lambda_N\to\lambda$ compare $c\ln2$ with (1). In particular a cap $\lfloor\exp(\lambda N)\rfloor$ works on the achievable side. Costs are leading rates, with no general critical-window assertion. The estimates also hold on subsequences with the indicated fixed slack.

## 2. Entropy and the shape of the boundary

For $0<p<p+d<1$, Taylor's formula with integral remainder in the first argument gives

~~~math
D(p+d\Vert p)=d^2\int_0^1
\frac{1-t}{(p+td)(1-p-td)}\,dt .
~~~

Indeed value and first derivative vanish at $p$ and the second derivative is $1/(z(1-z))$. For $0<r\le1$ put $C_r(z)=1/2+r(z-1/2)$. Then

~~~math
C_r(z)(1-C_r(z))-z(1-z)=(1-r^2)(z-1/2)^2\ge0 .
~~~

Apply the integral formula to the contracted segment. Its length is $rd$ and the reciprocal denominator decreases pointwise. Hence $D(C_r(p+d)\Vert C_r(p))\le r^2D(p+d\Vert p)$, strictly for $r<1$ since a nonconstant segment meets $1/2$ at most once. Take the minimizing segment for $d$ and bound the contracted cost below by $I(rd)$. Consequently $I(d)/d^2$ is strictly increasing and

~~~math
r^2 I(\epsilon/r)\ge I(\epsilon)\qquad(\epsilon<r\le1).
\tag{2}
~~~

For $r\le\epsilon$ the front alone cannot supply the displacement at positive $p$, even if all its points hit. At the limiting displacement one the entropy is infinite. This argument includes $r=1$ without dividing by $1-r$.

Convexity in the first argument gives $T\ge D(ru+(1-r)v\Vert p)\ge I(\epsilon)$. In particular a bounded $T$ keeps $p$ away from zero by $T\ge\epsilon\ln(1/p)-\ln2$, and $p\le1-\epsilon$. For $r$ bounded below and $rT$ bounded this gives compactness. For $r\to0$ with $B$ bounded, $v\ge p+\epsilon-o(1)$ gives the same exclusion and $\liminf B\ge I(\epsilon)$. Therefore for $\lambda<I(\epsilon)$ the minimum exists and is positive (compare $r=1$). For $\lambda\ge I(\epsilon)$ use $r=0$ and the minimizing back block. When $\lambda=0$, either $r=1$ or $v=p$, so (2) gives $rT\ge r^2 I(\epsilon/r)\ge I(\epsilon)$. Equality is feasible at $r=1$. This proves the one-choice and subexponential boundary once §§3–4 are established.

For $0<\lambda<I=I(\epsilon)$ the choice $u=v=p+\epsilon$ at the minimizing $p$ and $r=1-\lambda/I$ gives $H_\epsilon(\lambda)\le I-\lambda$. In fact the saving is **strictly larger** than $\lambda$. Decrease this $r$ by $z>0$, set $v=p+\epsilon-Lz$ and choose $u$ for exact weighted mean $p+\epsilon$. At $z=0$ the derivative of $B$ is $I-(1-r)L\,\partial_q D(p+\epsilon\Vert p)$, negative for sufficiently large fixed $L$. The derivative of $T$ vanishes by the fixed mean, so that of $rT$ is $-I$. Both improve for small $z$. All frequencies stay interior. Thus simply subtracting the list rate misses part of the gain.

## 3. Lower bound for every rule

**Density transfer.** On a fixed dyadic cell $C$ of length $2^{-m}$ and for a fixed selected base, $b^sx$ is uniform on an interval of length $w=b^s2^{-m}$. Reduction modulo one has density between $\lfloor w\rfloor/w$ and $\lceil w\rceil/w$ almost everywhere by counting integer translates. In particular, for every measurable set $E$ of starting points of the ensuing deterministic orbit,

~~~math
\Pr(\{b^sx\}\in E\mid x\in C)\le(1+2^m/b^s)\,|E|.
\tag{3}
~~~

Indeed $\{b^{s+j}x\}=\{b^j\{b^sx\}\}$. No conditional independence of orbit points or independence between candidate bases follows. For $2^m=2,b^s=3$ on the left half-cell the density is $4/3$ on the first half and $2/3$ on the second.

**Warm-up.** Suppose $m_N=o(N^2)$ and $\limsup\lambda_N<I(\epsilon)$. Work at any $M\ge N$. By [GF-663 §3, (1)–(2)](../../phase93/Frontier/README.md) the probability of any extreme failure at $M$ through $\exp(\gamma M)$ is exponentially small in $M$ for fixed $0<\gamma<I(\epsilon)$. For larger bases discard $s=\lceil\delta M\rceil$ terms. Uniformly $b^s\ge2^{m_N}$ eventually. Choose $d<\epsilon$ close and $\delta>0$ small so $(1-\delta)I(d)>\limsup\lambda_N$ and $d+\delta<\epsilon$. A failing arc leaves excess above $d$ on the back for large $M$. Apply (3) and GF-663 (1) at a tolerance strictly between $d$ and $\epsilon-\delta$, with grid rate $I(d)$ and single-digit blocks. Union over at most $K_N$ choices still costs $O(e^{-\eta M})$. Summing over $M\ge N$ proves the claim even for persistent failure.

**Uniform slack.** Now take $h<H_\epsilon(\lambda)$. Necessarily $\lambda<I(\epsilon)$ and $h<I(\epsilon)$ for nonnegative budgets. There exists $\xi>0$ such that no tuple in (1) can satisfy simultaneously

~~~math
ru+(1-r)v\ge p+\epsilon-\xi,\qquad
B\le\lambda+\xi,\qquad rT\le h+\xi .
\tag{4}
~~~

Otherwise take a sequence with slack decreasing to zero and a convergent subsequence in the closed unit cube. The compactness argument of §2 with displacements tending to $\epsilon$ excludes $r\to0$ and both endpoints for $p$. The limit contradicts (1). This avoids substituting a moving tolerance into any pointwise asymptotic theorem.

**Logarithmic bands and types.** Increase both caps to $h'=h+\zeta$, $\lambda'=\lambda+\zeta$ with $0<\zeta<\xi/4$ small. Choose $h'<\gamma<I(\epsilon)$. At length $M\ge N$ one has $m_N\ln2\le h'M^2$, $\ln K_N\le\lambda'M$. Discard the same small-base union as above. For $t=(\ln b)/M>\gamma$ use

~~~math
s=\left\lceil m_N\ln2/\ln b\right\rceil,\qquad r=s/M .
~~~

This is zero for no bits. Always $b^s\ge2^{m_N}$ and $r\le h'/\gamma+1/M<1$ for large $M$. The cut can include one partly resolved sample. We never assume the observer knows the first $s$ points. Upper bounds on their joint frequency with the back will be **unconditional**.

Round a positive failing arc outwards on a fixed circular grid of mesh $1/g$, then cover by all intersecting first-digit cells of width $1/b$ as in GF-663 §3. The lifted half-open cover also works across zero. Its length $p$ is positive and grows from the original by at most $2/g+2/b<\xi$ (take $\xi<\epsilon$). At most $g^2$ grid arcs occur. Let $u,v$ be the two cover frequencies raised to at least $p$ (use $p$ on an empty block). They satisfy the first condition in (4). For a uniform start, the covering indicators are independent Bernoulli of mean $p$ by base-$b$ cylinder lengths. Thus for a specified pair of counts the unconditional probability is at most $e^{-MT}$, by the two binomial upper tails with cost zero below the mean. There are at most $(M+1)^2$ count pairs per arc.

* If $B>\lambda+\xi$, condition on the prefix and outputs. Ignore the front entirely. For each listed base and back count, (3) gives at most $2e^{-MB}$. A union over outputs, arcs and counts is exponentially small in $M$.
* Otherwise (4) forces $rT>h+\xi$. In this case $r$ is bounded below by a fixed $\rho>0$ provided $\xi$ was chosen sufficiently small. Indeed $v\ge p+\epsilon-\xi-r$ and $B\ge(1-r)I(\epsilon-\xi-r)$ for small $r$, greater than $\lambda+\xi$ near $(\xi,r)=(0,0)$. This disposes of arbitrarily large bases, including $s=0$. For each remaining integer $s$ the band satisfies $(r-1/M)t\le h'$. Hence the **entire** band has at most $\exp(Mh'/(r-1/M))$ integer bases. Uniformly for $\rho\le r\le1$, for large $M$,

~~~math
T-\frac{h'}{r-1/M}>
\frac{h+\xi}{r}-\frac{h'}{r-1/M}\ge \xi/2 .
~~~

Union the unconditional pair bounds over this band, all arcs, counts and at most $M+1$ cuts. No prefix count or list multiplier enters this second union.

This accounts for rounding even when the visible fraction is close to one. Polynomial factors fit a smaller fixed exponential margin. All errors at length $M$ are $O(e^{-\eta M})$, uniformly in $N\le M$ with the caps. The geometric sum gives the persistent bound, and the first Borel–Cantelli lemma gives the asserted almost-sure conclusions.


## 4. A matching computable prefix rule

First suppose $\lambda>0$ and $h>H_\epsilon(\lambda)$. Choose parameters satisfying

~~~math
0<r<1,\quad p<u,v<1,\quad ru+(1-r)v>p+\epsilon,\quad
B<\lambda,\quad rT<h .
\tag{5}
~~~

Starting from a minimizer, if $B=\lambda>0$ slightly increase $r$ toward one **while preserving the displacement**. If this lowers the weighted mean, raise $u$ by the necessary amount (then $u<v$ and there is room). This strictly reduces $B$. At $r=0$ the same operation can set $u=v$. Once both costs have slack, lower $p$ slightly and perturb to interior rational parameters, including moving $r=1$ slightly inward if needed. This preserves strict inequalities. For $\lambda=0$ use $r=1$ and choose rational $p<u<1$ with $u>p+\epsilon$ and $T=D(u\Vert p)<h$ by continuity. Omit the back block throughout this case.

Choose $\beta$ a rational multiple of $\ln2$ with

~~~math
T<\beta,\qquad r\beta<h,\qquad
\beta-A<\lambda\quad(\lambda>0).
\tag{6}
~~~

This is possible since $T-A=B$. Use the integer shell $[R,2R)$ with $R=2^{\lfloor\beta N/\ln2\rfloor}$. Ignore finitely many initial horizons with $R<2$. Put $k=\lfloor r(N-1)\rfloor$, $l=N-1-k$. Use indices $1,\ldots,k$ and $k+1,\ldots,N-1$, leaving time zero uncounted in our lower estimates only. Choose a small rational $d>0$ so that the weighted average of $u-2d,v-2d$ still exceeds $p+\epsilon$, both used thresholds exceed $p$, and for positive list rate

~~~math
\beta-rD(u-2d\Vert p)<\lambda_0<\lambda
~~~

for a positive rational multiple $\lambda_0$ of $\ln 2$.

**Rule.** Read just $m'=\lceil h_0 N^2/\ln2\rceil$ available bits where $r\beta<h_0<h$ and $h_0/\ln2$ is rational. With cell left endpoint $z$, count a front hit only if the closed enclosure

~~~math
[b^i z,b^i(z+2^{-m'})]\subset (j,j+p)
~~~

for some integer $j$. Keep the base if at least $k(u-2d)$ hits are certified. For $r=1$ return the first such base. Otherwise return the retained bases up to $2^{\lfloor\lambda_0 N/\ln2\rfloor}$ entries. Use a harmless legal fallback such as base two for insufficient input, an empty selection or initial exceptions. These are finite integer comparisons. The rule can be used with an actual cap by truncation. The maximum width on the front is at most

~~~math
(2R)^k2^{-m'}\le\exp((r\beta-h_0)N^2+O(N)).
~~~

Thus if $y_i\in[w,p-w]$ for fixed $0<w<p/2$, eventually the entire enclosure lies inside the same translated open interval. This handles wraps and endpoints directly. Mere circular closeness would not control star discrepancy.

**List size.** For a uniform point every certified hit is a genuine visit to $[0,p)$. Cover it by first-digit cells of total length at most $p+1/b$. The expected number retained is bounded by

~~~math
R\exp\{-kD(u-2d\Vert p+1/R)\}
=\exp\{N(\beta-rD(u-2d\Vert p)+o(1))\}.
~~~

Use the upper tail for sufficiently large $N$. Markov's inequality makes overflow summably rare for $\lambda>0$. With one choice, any retained base already wins eventually by $k(u-2d)>N(p+\epsilon)$.

**Existence of a joint hit.** Here is the two-block adaptation of [GF-684 §§3–5](../../phase95/Index/README.md). We prove that eventually some base in the shell has at least fractions $u-d,v-d$ of the two blocks in $[w,p-w]$. Such a base survives and fails instantaneous star since $k(u-d)+l(v-d)>N(p+\epsilon)$ for large $N$, even losing the shared sample. For $r=1$ omit the second block and interpret its count contribution as zero.

Choose rational $0<w<p/6$ small enough that replacing $p$ by $p'=p-5w$ in $T$ gives $T'<\beta$. Let $g$ be zero outside $[2w,p-2w]$, one on $[3w,p-3w]$, linear on the two ramps. Its area is $p'$. Convolve with the degree-$J$ Fejér kernel to obtain $f$ with $0\le f\le1$, mean $p'$ and value at most $\alpha$ outside $[w,p-w]$. Indeed the kernel mass at circular distance at least $w$ is at most $1/(2(J+1)w)$ by GF-684 §2. Choose $\alpha<d$ so small that each nonempty limiting block fraction times $D(d\Vert\alpha)$ exceeds $2\beta$, then fix $J$ accordingly.

For each base take $W_b(x)$ to be the probability, with independent auxiliary uniforms, of at least $\lceil ku\rceil$ successes in the first block **and** at least $\lceil lv\rceil$ in the second, using success probabilities $f(y_i)$. If a required interior fraction is missing, at least a fraction $d$ of that block must succeed outside the interior. Its auxiliary binomial bound gives $W_b\le e^{-2\beta N}$ eventually. This use of auxiliary trials makes no assertion of independence for orbit points.

Expanding over accepted patterns gives a trigonometric polynomial with rows $\sum_{i=1}^{N-1}h_i b^i$, $|h_i|\le J$. For $b>J$ only the zero row has zero frequency by reducing at the lowest occupied power. The mean $a_N$ is the product of the two independent binomial upper tails at parameter $p'$. A single mass at $j=\lceil ku\rceil$ bounds the front factor below by $\exp(-kD(j/k\Vert p'))/(k+1)$ since $j$ is a mode at parameter $j/k$. Similarly for the back. Hence $a_N\ge\exp(-N(T'+o(1)))$.

Apply GF-684 §4, (8), with least base $R\ge4J+2$, degree $J$, start $1$ and length parameter $N$. At most $2C_J RN^2$ ordered pairs including diagonals have a nontrivial cancellation (integer residual below $R^0=1$ in modulus). For every other pair orthogonality gives exactly $\int W_bW_c=a_N^2$. On the exceptional pairs the integral is at most $a_N$ since the weights lie in $[0,1]$. Thus

~~~math
\Pr\left(\sum_b W_b<R a_N/2\right)\le
\frac{8 C_J N^2}{R a_N}.
~~~

This is summable, and $a_N/2>e^{-2\beta N}$ eventually. So some base has both required interior counts. Borel–Cantelli together with the overflow estimate completes the proof. For positive list rate the observer need never locate the successful entry within the returned list.

**Cost and scope.** After choosing rational parameters the direct search takes $O(R\,\mathrm{poly}(N))$ bit operations with ordinary integer arithmetic on $O(N^2)$-bit quantities, including writing the list of $O(N)$-bit bases. It can stop reading after the planned prefix. This is an exponential upper bound, with no claim of optimal time or uniformity in noncomputable margins. A fixed prescribed order costs no prefix bits if one outputs enough entries. A search with pass/fail feedback, a formula specific to a given computable $x$ ([GF-694 §3](../../phase96/Description/README.md)), or an order chosen after seeing $x$ ([GF-684 §6](../../phase95/Index/README.md)) has different information.

## 5. Arbitrary binary positions

Allow $q_N$ adaptive queries to individual binary fractional digits, with the next position a function only of $N$, earlier answers and independent coins. Fixing coins leaves at most $2^{q_N}$ leaves. The union of all possible outputs then has size at most $2^{q_N}K_N$. By [GF-694 §4 (1)](../../phase96/Description/README.md), the small-base union plus the uniform large-base bound gives summably small persistent extreme success whenever

~~~math
\limsup_N (q_N\ln2+\ln K_N)/N < I(\epsilon).
~~~

The same estimate survives averaging over coins. Prefix strategies supply the quadratic upper bound. The linear transcript lower bound does **not** prove linear achievability. Nor can one substitute the number of scattered bits for $m$ in (3). For $b=2^j$ one query at $ij+1$ reveals which half contains $y_i$ for arbitrarily large $i$. A leaf can be a union of many tiny intervals.

**A sharp restricted comparison.** If only powers $2^j$, $j\ge1$, may be output, even scattered queries with a subcritical exponential budget cannot win. More precisely, persistent extreme success is summably rare if $\limsup N^{-1}\ln(q_N+K_N)<I(\epsilon)$. Conversely if either budget alone has liminf log rate above $I(\epsilon)$, eventual instantaneous star success is possible, even using consecutive bits for the query budget.

To prove the lower bound, choose a fixed grid and a fixed binary width $L$ with $2/g+2^{1-L}$ smaller than the slack from $\epsilon$ to a positive $d$ with $I(d)$ above the budget rate. At length $M\ge N$ ignore index zero, absorbing its $1/M$ loss in strict slack. For $j\ge L$, outward grid and $L$-bit covers force some cover count above its mean by $d$ in the remaining sample. Its support uses only

~~~math
S_j=\{ij+t:1\le i<M,\ 1\le t\le L\}.
~~~

These blocks are disjoint within a given $j$. Each queried position touches at most $(M-1)L$ indices $j$. Just **before** a first touch of $S_j$, on any fixed history reaching that query, all its bits are still fair and independent since no previous queried position lies in it. The probability of the covered event is at most $g^2 e^{-(M-1)I(d)}$ there. Union over newly touched indices at each step and the still untouched listed indices at the final transcript, averaging histories at each step. The multiplier is at most $q_N(M-1)L+K_N$. The finitely many $j<L$ use GF-663 §3. Summation over $M\ge N$ proves the claim.

For the upper bound take the first $\lceil e^{\beta N}\rceil$ powers with $\beta>I(\epsilon)$ strictly inside the available rate. Return them all in the list case. In the query case the one-block proof of §4 works on the upper half of this list with $T'<\beta$ and $R$ in the variance estimate replaced by the number of candidates (the partner bound is for arbitrary distinct bases). Reading $(N-1)\lceil e^{\beta N}\rceil+N$ prefix bits suffices for width at most $2^{-N}$. A rational binary exponent can be used as before. This corrects the numerical-size inference in [D0 §12.3](../../../reviews/phase97/D0-blind.md). For powers of two it is the **logarithm of the exponent** $j$ that is asymptotic to $NI(\epsilon)$ at first failure by GF-684 §7. The optimal scattered-query cost over unrestricted bases remains open here.

## 6. A perfect-information game

Fix nondecreasing unbounded $m_N$ with $m_0=0$ and positive finite caps. At round $N$ player I appends exactly $m_N-m_{N-1}$ binary digits, possibly none. Player II sees the full history and outputs a legal list. Both players see all moves, with no discrepancy feedback. Give II the win on eventually-one digit streams (illegal noncanonical expansions), and otherwise evaluate the resulting binary real and award II the win for infinitely many successes, or in a separate game for eventual success. There are countably many finite moves. These payoffs are Borel by the fixed-base Borel tests, countable unions and intersections over lengths and rounds, and the Borel condition on expansions.

[Martin, Borel determinacy, Annals of Mathematics 102 (1975), 363–371](https://www1.cmc.edu/pages/faculty/MONeill/math188/papers/martin1.pdf) gives determinacy in ZFC. For any deterministic II strategy the earlier outputs can be reconstructed recursively from the current prefix. Hence below the boundary II cannot force infinitely many successes, by §3 against fair bits. Determinacy therefore gives I a strategy forcing only finitely many, even against adaptive II. Similarly a strictly subcritical subsequence blocks a forced eventual win. This implication gives neither an algorithm for I nor a rate. Above the boundary §4 beats fair bits almost surely. It does not settle the adversarial winner there.

For each **given** $x$, [GF-663 §1](../../phase93/Frontier/README.md) gives $\sup_b D_N^*\ge1-1/N$ by polynomial equidistribution or a multiple of a rational denominator. One can therefore tailor a zero-read table winning eventually on that point. Interchanging the quantifiers would contradict §3. No higher determinacy axiom or category-to-measure inference enters this comparison. See the [bounded Berkeley audit](BerkeleyAudit.md).


## 7. Reconciliation, dependencies and formal interface

This is an informed self-review of the [frozen D0 derivation](../../../reviews/phase97/D0-blind.md) at f07865481ee57b478703106376ea917c17ee66b2. **The proof as written is incomplete.** Its leading strict threshold survives with the per-rule quantifier. The arguments above are new paper proofs. Cross-model review is not independent human peer review.

| Input or proposed step | Check and disposition |
|---|---|
| D0 §§1–4, 9–11 | Model and strict comparisons retained. §2 here replaces inversion and differentiation by segment contraction. The naming windows in GF-694 do not establish an $N\log N$ separation for prefix strategies. |
| D0 §§5–7 | The transition between the stated polynomial winding cutoffs can take $O(\log N)$ indices for bounded bases. Small bases are removed first here. The deterministic split inequality is valid. Circular movement does not preserve star up to a vanishing error. Half the samples at zero and half at $1-\rho$ have star tending to $1/2$, but moving the latter across the cut to zero gives one. Even the empirical count at a single endpoint can change macroscopically. §4 uses interior hits. |
| D0 §§8.1–8.6 | Total variation $O(N^{-5})$ alone does not imply exponential error. Use multiplicative density (3). A fixed-tolerance almost-sure limit cannot simply be evaluated at a moving tolerance. §3 uses uniform slack and explicit finite bounds, with no conditioning on a front event. |
| D0 §§8.7–8.8 | Summing a fixed $O(e^{-cN})$ over every $M\ge N$ fails. All estimates here decay in $M$. The common-set claim for uncountably many rules fails by §6. |
| D0 §§12–14, prior work | GF-663 supplies the entropy minimum and finite grid bounds. GF-684 supplies the partner count, auxiliary trial method and rank comparison. GF-694 §7 supplies the transcript idea. §§3–5 above address the seam, list costs and powers. Critical corrections, general scattered-query optimality, Fourier-law transfer, and benchmark implications are outside these results. |

**Lean 4 targets for Package I.** All scalar variables below are real unless specified. These are specifications, with no kernel verification claimed.

1. For $0<r\le1$, $0<p<q<1$, $0\le t\le1$, define $z=(1-t)p+tq$, $C_r$ as in §2. Prove $0<z,C_r(z)<1$, $C_r(z)=(1-t)C_r(p)+tC_r(q)$ and
   $(1-t)/(C_r(z)(1-C_r(z)))\le(1-t)/(z(1-z))$
   by the square identity and positive denominators. Integrate on $[0,1]$ (continuous integrands). To connect directly to log KL, integrate the derivative of $(1-t)F'(t)+F(t)$ with $F(t)=D(p+t(q-p)\Vert p)$. Its derivative is $(1-t)(q-p)^2/(z(1-z))$ and its boundary difference is $F(1)$. This proves the pair contraction. Define $I(d)$ by the infimum of the image of $(0,1-d)$ under $p\mapsto D(p+d\Vert p)$. The midpoint gives nonemptiness and the integral gives lower bound zero. For each feasible $p$, $I(rd)\le r^2D(p+d\Vert p)$ by the feasible contracted pair. Divide by $r^2>0$, take the greatest lower bound and substitute $d=\epsilon/r$.
2. A finite density lemma needs only natural numbers. Take $Q=2^m$, $P=b^s>0$, $G>0$ integer and $0\le j<Q$. Scale the lifted image of the cell by $QG$, obtaining the integer half-open interval $[jPG,(j+1)PG)$. For any subset $S$ of residues modulo $QG$, the number $n$ of integers in this interval reducing into $S$ satisfies
   $Q n\le(P+Q)|S|$.
   Write $P=kQ+d$ with $0\le d<Q$. Each of $k$ full periods contributes $|S|$ and the remaining residues are injective, contributing at most $|S|$. Division gives $n/(PG)\le(1+Q/P)|S|/(QG)$. This is (3) on unions of half-open mesh cells. Allowing all $G$ covers rational grids and their finite integer-map pullbacks. The continuous density proof in §3 handles general measurable events.

## 8. Finite certificate

[verify.py](verify.py) emits [expected.txt](expected.txt) using exact integers and rational enclosures. Run each command in a fresh directory containing just the script, comparing stdout bytes and requiring empty stderr and exit zero.

~~~sh
python -I -B verify.py
python -I -B -O verify.py
~~~

The checker brackets actual entropy minima by convex tangents and rational log bounds, tests (2) including equality, enumerates finite density transfers, and checks concrete seam, wrap and list examples. Its deliberate corruptions must raise ValueError even with optimization. The 63 displacements are $i/64$ for $1\le i\le63$. For each pair $e\le d$ the checker uses $r=e/d$, with the diagonal an identity. After reduction to $[1,2]$, the 18-term log series has tail bounded by $2z^{37}/(37(1-z^2))$ at $z=(x-1)/(x+1)$. The derivative of $D(p+e\Vert p)$ in $p$ is the log odds ratio minus $e/(p(1-p))$. Each of 28 bisections uses a certified sign. The last tangent, discounted by the maximum absolute slope bound times the remaining bracket width, and the point value enclose the minimum by convexity. The list example uses $\epsilon=1/4$, $p=1/3$, $r=1/2$, $u=2/3$, $v=13/25$. It verifies $h=2/25$, $\lambda=1/25$ with $h+\lambda<I(1/4)$, leaving room to approximate the tested shell rate by a rational multiple of $\ln2$.

On CPython 3.13.13 both modes, alone and with the optional transcript argument, reproduced all 313 bytes with empty stderr. In fresh copies both modes rejected a changed final transcript byte and separate corruptions of the entropy, wrap, cut, density and list checks. The grids and examples are finite checks only. They do not certify the limit theorem, determinacy, or any individual constant.
