# One sparse Taylor subsum for a compact set

## A0. Statement and verdicts

**Theorem.** Fix a nonempty compact $C\subset\mathbb R$ of upper box dimension zero.
There is one infinite set $D$ of odd integers at least 3 such that

~~~math
U(D)=\sum_{m\in D}\frac{2}{m3^m},\qquad
d_D(X)=\#(D\cap[1,X])=o(X)
~~~

and every $y-U(D)$ for $y\in C$ is normal in base three. In fact,
writing $e(t)=\exp(2\pi i t)$, for **every integer base** $b\ge2$ and
**every fixed** $h\in\mathbb Z\setminus\{0\}$ the same set satisfies

~~~math
\lim_{M\to\infty}\sup_{y\in C}
\left|\frac1M\sum_{n=0}^{M-1}e(hb^n(y-U(D)))\right|=0 .
~~~

Every fixed word has the correct limiting frequency uniformly on $C$.
Use fractional parts even for negative reals, terminating expansions at
endpoints, and overlapping starts. The series is absolutely convergent by
comparison with a geometric series. One may adjoin zero to $C$ before
choosing the law, since this adds at most one net point.

| Claim | Verdict | Evidence |
|---|---|---|
| Uniform ternary Weyl limit | Yes, A1–A4, including incomplete shells | Paper proof |
| One selector for all points, ternary normality | Yes, A4 and the existing Fourier implication | Lean-supported paper proof |
| Probability one under a single law fixed from $C$ | Yes, including infinitude and the count at all real cutoffs | Paper proof |
| Quantitative cost | Yes, asymptotic to the cumulative mean, with sufficient schedules in Return to B | Paper proof |
| Powers of three | Yes, even uniform in the background for each fixed power | Paper proof |
| Other integer bases | Yes, by the separate mesh argument below, on the same event after countable intersection | Paper proof |
| Uniform word frequencies | Yes, for each fixed base and word | Paper proof |
| Computable selector for arbitrary $C$ | False. With effective small covers there is a finite search at each stage | Paper proof |
| Finite identities and controls in the replay | Passed on the stated inputs | Finite certificate |

[Phase 75, Theorem A](../../phase75/Results.md#3-theorem-a-the-common-selector)
and [LS-12](../../../NormalityChecker/Phase75Normal.lean#L27) give the
much smaller log-star budget for a prescribed **countable** list and all
bases divisible by three. [Phase 79, §§2–3](../../phase79/Selection/README.md)
shows why replacing a list by this compact class requires changing the
budget. Here the input determines a schedule, the schedule determines
one product law, and a probability-one event supplies outcomes that
work throughout $C$. There is no priority claim. Cross-model review is
not independent human peer review.

## A1. Nets, the law and all-prefix counts

Write $N=3^r$ for integers $r\ge1$. Throughout this note $\log$ denotes the natural logarithm (never $\log_2$; using $\log_2$ at $K_s=3$ would give $\log_2 3/3\approx0.528>1/2$ and break the A2 bound $2p_m(1-p_m)\ge p_m$). Let $H_r$ be the natural logarithm
of the least cardinality of a net in $C$ of closed radius $3^{-4N}$.
A finite net exists by compactness. For that least cardinality the
covering tuples form a nonempty compact subset of a finite power of
$C$ (intersect the closed conditions for each point). Minimize coordinates
successively for a deterministic choice. A singleton has $H_r=0$.
Arbitrary-center radius-$\delta/2$ covers give internal radius-$\delta$
nets by taking one point of $C$ per occupied ball. Thus upper box
dimension zero, i.e. log covering number $o(\log(1/\delta))$ as
$\delta\downarrow0$, gives $H_r=o(N)$ in this convention.

Take the schedule

~~~math
a_s=\min\left(\frac{s}{4},\sqrt{\frac{3^s}{H_s+s+1}}\right),
\qquad K_r=\max\left(3,\left\lfloor\inf_{s\ge r}a_s\right\rfloor\right).
~~~

Both entries tend to infinity, hence every sufficiently late tail is
above any given bound. Choose $r_1\ge12$ so that $\lfloor\inf_{s\ge r}a_s\rfloor\ge3$
for all $r\ge r_1$; the finitely many earlier shells $r<r_1$ form the fixed
initial segment absorbed at the end of A4. For all $r\ge r_1$, the tail infima
increase weakly (even for irregular entropy growth), $K_r\le a_r\le r/4$, and
$K_r(H_r+\log N+1)/N=O(\sqrt{(H_r+r+1)/N})\to0$. This use of the
**future** entropy of $C$ can be noneffective.

On the countable product space take independent Bernoulli variables
$\xi_m$ on odd $m\ge3$ with means (using the natural logarithm $\ln$)

~~~math
p_m=q_s=\frac{\ln K_s}{K_s}\quad(3^s\le m<3^{s+1}).
~~~

Set all other bits and their means to zero, and let $D$ select the ones.
The $q_s$ decrease weakly to zero and are below $1/2$ since
$\log u/u$ decreases for $u\ge3$. Put $K=K_r$, $p=q_r$. Then
$pK=\log K\to\infty$. All eligible indices between $N/3$ and $3N$
(right endpoint excluded) have means $q_{r-1}$ or $q_r$, hence at
least $p$. No resampling is done at observations or when changing tests.

Let $\mu(X)=\sum_{m\le X}p_m$. It is $o(X)$ by Cesàro averaging.
For $N\le X<3N$ the preceding complete shell has $N/3$ eligible odds,
so eventually $\mu(X)\ge Np/3\ge N/(3r)$.
For integer $X$, Azuma's inequality as stated in A4, applied with
increments $\xi_m-p_m$ bounded by 1, gives

~~~math
\Pr(|d_D(X)-\mu(X)|\ge\epsilon\mu(X))
\le 2\exp\left(-\frac{\epsilon^2\mu(X)^2}{2X}\right).
~~~

This is summable over **all** integers $X$ for each $\epsilon>0$
(the exponent in magnitude is at least a constant times
$\epsilon^2 X/(\log X)^2$). First Borel–Cantelli and countably many
positive rational tolerances give $d_D(X)\sim\mu(X)$ almost surely.
Both step functions use $\lfloor X\rfloor$, so this holds at real
cutoffs too. In particular $D$ is infinite and has density zero.

## A2. Exposing the ternary window

Fix $h\ne0$ integral. Work on $N\le n<3N$ for sufficiently large $r$.
Write $\mathcal F_t=\sigma(\xi_m:m\le t)$, and $U_t$ for the sum
through $t$. Put

~~~math
l_n=n-r-2K,\qquad u_n=n-r+K,\qquad Z_n(y)=e(h3^n(y-U_{u_n})).
~~~

Here $l_n\ge N-r-2K\ge N/2$ and $u_n<3N$. The geometric tail satisfies

~~~math
3^n\sum_{m>u_n}\frac{2}{m3^m}
\le\frac{3^{n-u_n}}{u_n+1}
=\frac{N3^{-K}}{u_n+1}\le2\cdot3^{-K}.
~~~

Thus the complex phase error is at most $4\pi|h|3^{-K}$. Conditional
on $\mathcal F_{l_n}$ the mean is exactly

~~~math
A_n(y)=e(h3^n(y-U_{l_n}))
\prod_{l_n<m\le u_n}\left(1-p_m+p_m e(-2h3^{n-m}/m)\right).
~~~

This product defines a version for all histories and all $y$.
Every factor has modulus at most one. Retain $m=n-r-j$ with
$0\le j<2K$ and $j\equiv n-r-1\bmod 2$. These are exactly the $K$
odd integers in $[l_n+1,n-r]$. At $n=N$ the interval runs from
$N-r-2K+1$ to $N-r$, inside the preceding shell. At $3N-1$ it runs
from $3N-r-2K$ to $3N-1-r$, inside the current shell. The bound
$p_m\ge p$ covers the intervening crossings, also for unused fresh
odd indices.

For $z=2h3^{n-m}/m$ the square of the modulus is
$1-4p_m(1-p_m)\sin^2(\pi z)$. The 2 in $z$ comes from the Taylor
coefficient. Taking square roots and using $1-w\le e^{-w}$ and
$2p_m(1-p_m)\ge p_m\ge p$ on retained indices gives

~~~math
|A_n(y)|\le e^{-p S_n},\qquad
S_n=\sum_j\sin^2\left(\pi\frac{2h3^{r+j}}{n-r-j}\right).
~~~

Only the retained parity is summed. The early offset can be arbitrary.

## A3. Cancellation averaged over starts

Replacing $n-r-j$ by $n$ changes $S_n$ in absolute value by at most

~~~math
\sum_{j=0}^{2K-1}\frac{4\pi |h|(r+2K)3^j}{N}
\le \frac{2\pi |h|(r+2K)3^{2K}}N=o(1).
~~~

Indeed the sine square as a function of $z$ has derivative bounded by
$\pi$, both denominators are at least $N/2$ and $n\ge N$.
Here $3^{2K}\le\sqrt N$. With $\eta\in\{0,1\}$ the retained parity,
$v=n/N$ and $t=1/v$, the model sum equals
$K/2-\Re F_\eta(t)/2$, where

~~~math
F_\eta(t)=\sum_{i=0}^{K-1}e(2h3^\eta9^i t).
~~~

The frequencies are distinct integers. Orthogonality gives integral
$K$ for $|F_\eta|^2$ over $[0,1]$. For $G(v)=|F_\eta(1/v)|^2$,

~~~math
\int_1^3 G(v)\,dv
=\int_{1/3}^1 |F_\eta(t)|^2\,\frac{dt}{t^2}\le9K .
~~~

Differentiating and summing the geometric series gives
$\sup |G'|=O(|h|K9^K)$ on $[1,3]$. For either parity, cell $i$ of
the $N$ equal cells of length $2/N$ contains the associated sample
at its left endpoint or midpoint, respectively, starting at $1$
or $1+1/N$. The last samples are $3-2/N$ and $3-1/N$.
The integral error per cell is at most $(2/N)^2\sup|G'|$.
Consequently the sum on each mesh is at most
$9NK/2+2\sup|G'|=O_h(NK)$.

There are $O_h(N/K)$ starts in total with $|F_\eta|>K/2$.
Else the model sum is at least $K/4$, hence $S_n\ge K/8$ eventually.
Uniformly in $y$, histories and $N\le t\le3N$,

~~~math
\sum_{N\le n<t}|A_n(y)|
\le O_h(N/K)+2N\exp(-pK/8)=o(N).
~~~

This uses the whole-shell bound on nonnegative terms, with normalization
by $N$ even on short prefixes. Growing $|h|$ multiplies the replacement,
mesh and truncation errors, and also the net error below. In particular
$|h|3^{-K}$ need not vanish. A width much larger than $r$ loses the
geometric derivative bounds and can push $u_n$ into the next shell.
These are limits of these estimates.

## A4. Centering, concentration and passage to all points

Let $W_n=Z_n-A_n$. Along a progression of spacing $3K$ starting at
$n_0$ in this shell, start the filtration with $\mathcal F_{l_{n_0}}$
and then use $\mathcal F_{u_n}$ successively. For consecutive terms

~~~math
u_{n-3K}=n-3K-r+K=n-r-2K=l_n.
~~~

Each $W_n$ is measurable at its upper cut, bounded in modulus by 2
and centered given the preceding field, including at the first step.
There is no assertion of independence across histories or progressions.

Use [Yufei Zhao, MIT 18.226, Fall 2022, Chapter 9, Theorem 9.2.8, p. 132](https://ocw.mit.edu/courses/18-226-probabilistic-methods-in-combinatorics-fall-2022/mit18_226_f22_lec18-23.pdf#page=4).
For a real martingale with absolute increments bounded by deterministic
$c_i$, the upper tail of its change by at least $a>0$ is at most
$\exp(-a^2/(2\sum_i c_i^2))$. Apply also to the negative martingale.
In our case this follows directly by bounding each conditional
exponential moment by $\cosh(\lambda c_i)\le\exp(\lambda^2 c_i^2/2)$
by convexity and centering, iterating and minimizing the exponential
Markov bound over $\lambda>0$.

For a progression prefix of length $j\ge1$, either sign of each real
component has tail at most $\exp(-a^2/(8j))$. If the whole prefix
sum exceeds $\epsilon N$ in modulus, some progression prefix exceeds
$\epsilon N/(3K)$, hence some signed component exceeds
$a=\epsilon N/(3\sqrt2 K)$. Each $j\le\lceil2N/(3K)\rceil\le N/K$
eventually. Across all progressions there are just $2N$ nonempty
progression prefixes. Thus for a single fixed net point

~~~math
\Pr\left(\max_{N\le t\le3N}
\left|\sum_{N\le n<t} W_n(y)\right|>\epsilon N\right)
\le 8N\exp\left(-\frac{\epsilon^2N}{144K}\right).
~~~

Union over the deterministic net multiplies this by $\exp(H_r)$.
By A1 its logarithm is eventually at most $-\epsilon^2N/(288K)$,
giving summability in $r$ since $K\le r/4$. First Borel–Cantelli
needs no independence between shells. Intersect over positive rational
$\epsilon$, nonzero integral $h$ and the count event of A1.

On this event the centered sums are $o(N)$ uniformly on the net and in
$t$. A3 adds $o(N)$ for the means, and A2 adds $O_h(N3^{-K})$ to
restore the **original** phases. For each point of $C$, comparison
with its net point now costs at most
$4\pi |h|3^{3N}3^{-4N}$ after division by $N$, by the phase Lipschitz
bound. No intersection over uncountably many events occurs.

For any $\delta>0$, every sufficiently late shell prefix has original
sum at most $\delta 3^r$ in modulus uniformly on $C$. If
$3^R\le M<3^{R+1}$, the completed shells and the last partial one
cost at most $\delta\sum_{r\le R}3^r\le3\delta M/2$, in addition to
a fixed initial segment. Divide by $M$, then let $\delta$ decrease
to zero. This proves the ternary Weyl assertion.

**From phases to words.** For each $y$ apply
[NormalityChecker.normal_of_fourier](../../../NormalityChecker/Correlations.lean#L113)
with $x=y-U(D)$ and $b=3$, exactly the implication used in
[Phase75Normal.all_words](../../../NormalityChecker/Phase75Normal.lean#L27).
The new common selection and supremum are paper arguments.
For uniformity, the Fourier limit implies uniform convergence of
empirical integrals for each trigonometric polynomial to its constant
coefficient by finite summation, hence for every continuous circle
function by uniform trigonometric approximation. A word of length $k$
and value $a$ corresponds to the half-open arc
$[a/b^k,(a+1)/b^k)$. Bound its indicator above and below by continuous
functions using linear ramps outside and inside its two endpoints,
respectively, with arbitrarily small integral gap. This squeezes
frequencies uniformly, also at zero on the circle. This argument
applies unchanged to every base proved below.

## Extensions in the base

### Powers of three

For a fixed positive integer $t$ insert the deterministic weight
$\mathbf1_{t\mid n}$ throughout the ternary shell sums. A2–A3 and
the net error only decrease as absolute bounds, and the weighted
centered increments obey the same martingale bound. Intersect over
$t$ as well. Summing up to $tM$ and dividing by $M$ gives the
uniform assertion for $3^t$ with a fixed factor $t$. This avoids
inferring equidistribution on a subsequence from an unrestricted mean.

### All integer bases by a moving window

Here is a separate proof for each integer $b\ge2$. Put
$\alpha=\log_3 b>1/2$, $x=\alpha n$ and use the rescaled shell $N\le x<3N$.
Rescaling the observation shell to $N\le\alpha n<3N$ keeps $b^n=3^x<3^{3N}$
throughout shell $r$, which is why the same $3^{-4N}$-net suffices for every
base $b\ge2$ (including $b>3$ such as $b=10$).
Its length in observation indices is at most $4N+1$. Use the same
$N,K,p$, law and net. Set

~~~math
B=2\left\lfloor\frac{x-r}{2}\right\rfloor,\qquad
\theta=x-r-B\in[0,2),\qquad v=x/N .
~~~

Replace the lower and upper cuts by $B-2K,B+K$. Eventually they
are between $N/2$ and $3N$ (strictly below $3N$). Since
$b^n=3^x$, the scaled tail is at most $18\cdot3^{-K}$. Retain
$m=B-j$ for $j=1,3,\ldots,2K-1$. These are odd, and A2 applies
with arguments $2h3^{r+\theta+j}/(B-j)$. Replacing $B-j$ by $x$
costs $O_h((r+2K+2)9^K/N)=o(1)$ in total by the same geometric
bound, since $3^\theta<9$. The model sum becomes

~~~math
K/2-\Re F_1(3^\theta/v)/2.
~~~

The new issue is the simultaneous variation of $\theta$ and $v$.
We show that the sum of squared moduli over this shell is
$O_{b,h}(NK^{3/2})$, enough for $o(N)$ exceptional starts.

Let $Q=\lfloor\sqrt N\rfloor$. By putting the $Q+1$ fractional
parts of $i\alpha/2$, $0\le i\le Q$, into $Q$ equal bins, take
$1\le q\le Q$ and $a\in\mathbb Z$ with $|q\alpha-2a|\le2/Q$.
On a residue class $n\equiv d\bmod q$ (writing $n=d+qk$) the $v$ mesh has step
$\Delta=\alpha q/N$, and $\theta$ is exactly the representative in
$[0,2)$ of $c+Av$ modulo 2, where

~~~math
c=2ad/q-r,\qquad A=(\alpha-2a/q)N/\alpha,\qquad
c+Av=\frac{2ad}{q}-r+x-\frac{2an}{q}=x-r-2ak\equiv x-r\pmod2.
~~~

In particular $\Delta(1+|A|)=O_b(N^{-1/2})$.
For continuous $1\le v\le3$, write $\theta(v)$ for this representative,
$T(v)=3^{\theta(v)}/v$ and $G(v)=|F_1(T(v))|^2$.
These functions are smooth between at most $O(1+|A|)$ reset points
(use a single piece for constant $\theta$). We have $1/3\le T\le9$
and on each smooth piece

~~~math
T'=T\,g(v),\qquad g(v)=A\log 3-1/v,\qquad g'(v)=1/v^2\ge1/9.
~~~

**Integral.** Uniformly in the offset $c$, if $|A|\ge2$, then $|g|\ge |A|/2$. Change variables
on each monotone piece. The integral of $|F_1|^2$ over $[1/3,9]$
is at most $9K$ by periodicity and orthogonality. Thus each piece
costs $O(K/|A|)$, or $O(K)$ altogether. If $|A|<2$, the set
$|g|<K^{-1/2}$ has length at most $18K^{-1/2}$. There $G\le K^2$.
Off this set there are boundedly many monotone pieces with
$|T'|\ge K^{-1/2}/3$, so the same substitution gives total
$O(K^{3/2})$, again uniformly in $c$. This estimate includes the possible stationary point.

**Discrete sum.** On smooth pieces $|G'|=O_h(K9^K(1+|A|))$,
and each reset contributes at most $2K^2$ to total variation, even
if a sample lands exactly there. Thus the variation on $[1,3]$ is
$O_h((1+|A|)K9^K)$. The difference between $\Delta$ times the
mesh sum and the integral is at most $\Delta$ times the variation
plus $3\Delta K^2$ for the ends (including any last sample cell that
extends past $v=3$). Indeed, integrate the oscillation
on each full mesh cell inside $[1,3]$ and bound the leftover boundary
and last-cell contributions by at most $3\Delta K^2$ total. The error is $O_{b,h}(K9^K/\sqrt N)=O_{b,h}(K)$.
Summing over the $q$ residues uses $q/\Delta=N/\alpha$, proving
the asserted bound. In particular only $O_{b,h}(N/\sqrt K)$
starts exceed the $K/2$ threshold. A3 now gives a total conditional
mean bound $O_{b,h}(N/\sqrt K+N\exp(-pK/8))$ in absolute values.

**Concentration.** Use spacing $8K$ in $n$. The even center increases
by at least $8K\alpha-2\ge3K$ eventually. The preceding upper field
is contained in the next lower field, so centering follows by the
tower property, starting at the first lower field. The progression
length is at most $N/K$ eventually. With threshold
$\epsilon N/(8\sqrt2 K)$ for signed components the union bound is
at most

~~~math
4(4N+1)\exp\left(H_r-\frac{\epsilon^2N}{1024K}\right)
~~~

over net points and prefixes for fixed $b,h$. The net comparison
uses $b^n=3^x\le3^{3N}$. The countable intersection now includes all
$b$. The shell summation through $M$ costs at most
$3\delta\alpha M/2$ plus the initial segment since the last relevant
$N$ is at most $\alpha M$. This gives the asserted limit for each
fixed base and frequency, with no uniformity in those parameters.
The parameter $q$ here is only a device for estimating a deterministic
sum. It does not alter the selector.

## A5. Controls and scope

* **Fixed-budget image.** For a nondecreasing integer budget
  $\beta=o(X)$, [LS-23, Proposition 2.2](../../phase79/Selection/README.md#2-b1-the-universal-image)
  gives a compact image $C_\beta$ of all selectors obeying that budget.
  At $4N$ its entropy is at most $k(1+\log(4N/k))$ for
  $k=\min(4N,\beta(4N))>0$, and zero for $k=0$. The truncated
  selectors give internal centers. A successful $D$ must violate the
  budget, since otherwise $U(D)$ itself defeats it. Even an eventual
  bound by $\beta$ would fail here. Removing a sufficiently long
  finite prefix then gives a budgeted selector and a rational
  difference. A1 adapts the schedule to the input before sampling.
  In particular no universal deterministic sublinear budget follows.
* **Singleton and positive dimension.** A singleton allows
  $K_r=\max(3,\lfloor r/4\rfloor)$, independently of its value.
  A single outcome for all singletons fails at $\{U(D)\}$.
  For $[0,1]$, $H_r=4N\log 3+O(1)$ defeats the union estimate,
  and $0\le U(D)\le\sum_{m\ge1}2/3^m=1$ gives actual cancellation.
  The argument makes no classification of positive-dimensional sets.
* **Coarse cover.** Points at distance $3^{-2N}/2$ already give opposite
  phases at $n=3N-1$, $h=1$. In fact their phase ratio is $-1$
  throughout $2N\le n<3N$. Such pairs can occur at every scale
  in the compact set consisting of zero and these distances for
  $N=3^r$, whose covering number at $3^{-4N}$ is $O(r+1)$.
  Thus a radius $3^{-2N}$ alone gives no vanishing termwise comparison.
* **Too few choices.** At bounded width and means tending to zero,
  the fresh product has modulus at least $\prod_m(1-2p_m)\to1$
  over the finitely many eligible fresh indices. Even $K\to\infty$
  with $pK$ bounded loses the decay in A3.
* **Short spacing.** With step $3K-1$ the previous upper cut is
  $l_n+1$. For example take $r=12,K=3,n=N+9,h=1$. This reveals
  the odd bit $m=N-8$, coprime to 3 and larger than 2, with a
  nonintegral $2\cdot3^{n-m}/m$. All remaining factors are nonzero
  since their means are below $1/2$. Conditioning on the revealed bit
  therefore changes the mean and $W_n$ is no longer centered for
  that progression filtration. These three proof failures alone
  do not refute the theorem.

### Return to B

Here is a sufficient relation. Use $H_r$ as above or any upper bound,
nondecreasing integer $K_r\to\infty$ eventually at most $r/4$, and
independent eligible bits of shell means $0<q_r\le1/2$ decreasing
weakly to zero. Require

~~~math
\frac{K_r(H_r+\log N+1)}{N}\to0,\qquad
p_m=q_s\quad(3^s\le m<3^{s+1},\ m\ge3\ \mathrm{odd}),\qquad
K_r q_r\to\infty .
~~~

Then A1–A4 and both base extensions hold. In A1 use $q_r\ge1/r$
eventually. With $N=3^r\le X<3N$ and
$J=\#\{m\ \mathrm{odd}:N\le m\le X\}$ the almost sure cost is

~~~math
d_D(X)\sim \sum_{s=1}^{r-1}3^s q_s+J q_r
= o(X).
~~~

Indeed each complete shell has exactly $3^s$ odds. This formula
accounts for jumps in the schedule. In particular
$d_D(X)=O(\sqrt X+X q_{\lfloor r/2\rfloor})$ by splitting at
$3^{\lfloor r/2\rfloor}$. This is a sufficient upper estimate, with
no optimality claim.

**Rapid binary subsums.** The [terminating B2 coefficients](../../phase79/Selection/README.md#31-the-fixed-sequence)
satisfy $0<\gamma_k\le2\cdot3^{-k^2}$. For
$J_0=\lceil\sqrt{4N}\rceil$ their tail is at most
$3^{1-(J_0+1)^2}\le3^{-4N}$. The $2^{J_0}$ initial subsums give
$H_r\le J_0\log2$. Take $K_r=\max(3,\lfloor r/4\rfloor)$ and
$q_r=\log K_r/K_r$. The split estimate gives
$d_D(X)=O(X\log\log X/\log X)$, simultaneously on every prefix.
This settles existence at sublinear cost. The
[Phase 79 lower bound, Theorem 3.4](../../phase79/Selection/README.md#36-the-cost-of-any-selector-that-works)
is $\log_3(\log_2 X/4)-O_D(1)$, excluding the original log-star
budget. The first remaining cost gap is the order between these bounds.

**Fixed grouped image.** Let $T_0=1,T_{i+1}=2^{T_i}$ and
$L(X)=\min\{i:X\le T_i\}$. For the actual fixed groups $g_k$ of
[LS-22, §6, births proof and Proposition 6.2](../../phase78/Partitions/README.md#6-a-thin-repair-whose-births-thin-out)
write $\Psi=\{\sum_k s_kU(g_k):s_k\in\{0,1\}\}$.
Set $Y=4N$ and $L=L(Y)$. The **group** count through $Y$ is at most

~~~math
\frac{Y+1}{2(L-1)}+\log_2 Y+L+2\qquad(L\ge3).
~~~

Indeed groups starting up to range $L-2$ number at most $T_{L-2}$,
full uncapped groups in the two later ranges use at least $L-1$
odds each, at most $L$ groups are capped early and at most two more
are partial. Fix the bits on every group that has started, including
its terms beyond $Y$. All untouched terms together weigh at most
$3^{-Y}$. Thus $H_r$ is at most this count times $\log2$,
hence $O(N/L(N))$.

For example take $K_r=\max(3,\lfloor L(N)/\log L(N)\rfloor)$
once $L(N)\ge3$, with 3 earlier, and $q_r=\log K_r/K_r$.
This schedule is nondecreasing, $o(r)$ since $L(N)=O(\log N)$,
and $K_r/L(N)\to0$. For large $X$,
$3^{\lfloor r/2\rfloor}\ge\log_2 X$, so the log-star there is
at least $L(X)-1$. Thus the split bound gives

~~~math
d_D(X)=O\left(X\frac{(\log L(X))^2}{L(X)}\right).
~~~

This serves every union in the fixed image, including oscillating
ones. A union itself or a finite modification cannot serve, by
rational cancellation as in [Phase 79, §5.3](../../phase79/Selection/README.md#53-the-ls-22-residual-image-and-an-oscillating-union).
The log-star target for this image remains **Open** here.
The selector is unrestricted relative to the groups. Requiring
disjointness removes available fresh bits, while rebuilding the
groups after selection changes the background. No all-thin
partition follows.

## Effectivity

**An obstruction.** List all decidable subsets $D_i$ of the eligible
indices, $i\ge1$, in any order, without requiring an effective list.
Take zero and all points
$y_i=U(D_i)-U_i(D_i)$, where $U_i$ truncates through $i$.
These points lie in $[0,3^{-i}]$. The resulting compact set has
a net of size at most $j+1$ at radius $3^{-j}$, hence upper box
dimension zero by interpolation. Each $y_i-U(D_i)$ is rational.
Thus some compact inputs have **no** computable selector.

**A positive effective variant.** Suppose instead that for every
$r$ we can compute a nonempty finite list of rational centers of
radius $3^{-4N}$ covering $C$, with log list size $o(N)$. Centers
need not lie in $C$. No rate for this little-oh is required.
A computable selector exists, by the following alternative to
sampling the infinite product.

Let $H'_r$ be the bit length of the list size. In A1 use
$K=\max(3,\lfloor a_r\rfloor)$ with $H'_r$ in place of $H_r$,
**omitting** the tail infimum. This is computable by integer
comparisons and preserves divergence, the eventual cap and the
entropy condition. It may decrease. Freeze earlier shells and
choose the $N$ eligible bits of the current shell together. Use
$q=\log K/K$ on these bits for the finite comparison measure.
In the moving-window proof drop the initial starts with lower cut
below $N$, at most $O_b(r+K+1)$ for large $r$. Every remaining window
is internal to the current shell. This removes the need for monotone
probabilities at crossings. Start at $r=12$, fixing earlier bits
arbitrarily to zero, so $K\le r/4$ throughout the search.

For a candidate vector with $S$ ones, minimize to additive error
$1/r$ the maximum of the following quantities.

* $|S-Nq|/(Nq)$.
* The moduli of the sums of $W_n(y)$ divided by $N$ over every
  retained shell prefix, every supplied center, $2\le b\le r$ and
  $1\le |h|\le r$, using the moving-window cuts and product formula.

Here a prefix of an empty list has sum zero. The tests are finite
and computable. Compare integer powers $b^n$ and $3^j$ for shell
membership and the even center, handling equality exactly. The
conditional products, exponentials and score are computable reals.
Approximate every score to within $1/(4r)$ and choose a least
approximation with a deterministic tie rule. This needs no real
equality test.

The minimum tends to zero uniformly over earlier choices. Indeed
for any fixed positive tolerance the concentration bound of the
moving-window proof holds conditional on all earlier shells.
Every "eventually" threshold and constant in the moving-window
concentration estimate (progression length, $8K\alpha-2\ge3K$,
cut bounds, $4N+1$ observations, and dropped-start count) depends
only on $\alpha=\log_3 b>1/2$ and is therefore uniform over $2\le b\le r$,
so the additional union costs at most $2r^2$. The resulting
probability tends to zero by the entropy condition. The relative
count test also fails with probability tending to zero by
$\mathrm{Var}(S)\le Nq$ and $Nq\to\infty$. Thus the selected
scores tend to zero. For each fixed $b,h$ the discarded starts
contribute $o(N)$, the absolute conditional mean bound still holds
on the retained portion, and the net and prefix arguments apply.
The selected shell counts are asymptotic to $Nq$, hence diverge
and are $o(N)$. Summing completed geometric shells and bounding
a partial shell by its full count gives density zero. Computing
finitely many shells decides any given bit. This variant does
not claim a practical running time or an effective modulus of
uniform normality.

## Finite replay and formal scope

[checker.py](checker.py) reads [inputs.json](inputs.json) and produces
[expected_output.txt](expected_output.txt). This local checker covers
window and filtration identities specific to this argument. It does
not query or modify the shared proof store. It uses exact integer cuts
and rational coefficients of formal characters indexed by rational
phases modulo one. Multiplication adds phases, and equality of the
coefficient maps implies equality after evaluation by $e$. The
two-step fixtures use $K=2$ for algebra only, rational probabilities
$1/3,1/4$ on opposite sides of the boundary, $y=1/7$, two variable
old bits and every assignment of each fresh block. Enumeration of
the second step conditions on the full first block. Both fixtures
compare the direct conditional phase law with the product on every
history, so the centered means vanish coefficient by coefficient.

For $d$ the distance of $z$ to the nearest integer, concavity on the
half period and the tangent bound give
$4d^2\le\sin^2(\pi z)\le\min(1,(22d/7)^2)$ using $\pi<22/7$.
The checker verifies the formal squared-factor identity and sums
these rational enclosures. Printed endpoints round outward at both
division and quantization. The small overlap control uses $r=3$,
$K=1$, $n=29$, revealing $m=25$. The other-base sweep checks cuts,
tail bounds and nesting, without testing any limiting assertion.

From this directory on Hail, in a private temporary copy removed by
an EXIT trap, the commands were

~~~sh
python3 -I -B checker.py > plain
python3 -I -B -O checker.py > opt
cmp plain expected_output.txt
cmp opt expected_output.txt
cmp plain opt
~~~

Python 3.14.4 returned success in both modes. All comparisons passed
(16 lines, 1088 bytes, LF). Every check is explicit and runs under
optimization. This **Finite certificate** gives no evidence for
an infinite limit or an almost-sure event beyond the finite identities
it checks.

**Wave 3.** First formalize the retained odd interval as a bijection,
the geometric tail, the squared Bernoulli factor and its exponential
bound, and equality of consecutive cuts. Next isolate the finite
progression-prefix union estimate and the deterministic passage
from nets and geometric shells to every prefix. The existing Lean
word implication is pointwise. The new probability, mesh and uniform
approximation arguments remain paper proofs.
