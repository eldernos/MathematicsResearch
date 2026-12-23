# Phase 81 A · One selection per block

## 1. Result and scope

Let $\mathcal O$ be the positive odd integers, $a_m=2/(m3^m)$,
$U(D)=\sum_{m\in D}a_m$, $d_D(X)=\#(D\cap[1,X])$ and
$e(t)=\exp(2\pi i t)$. All these subsums converge absolutely. Use
fractional parts, terminating expansions at endpoints and overlapping
word starts. Logs are natural unless marked otherwise.

**Theorem.** Fix a nonempty compact real set $C$ of upper box dimension
zero. Choose nets and a schedule as below, then make independent uniform
choices of one odd slot per complete block. With probability one the
resulting single $D\subseteq\mathcal O\setminus\{1\}$ is infinite,
$d_D(X)=o(X)$, and for every integer base $b\ge2$ and every nonzero
integer $h$,

~~~math
\lim_{M\to\infty}\sup_{y\in C}
\left|\frac1M\sum_{0\le n<M}e(hb^n(y-U(D)))\right|=0 .
~~~

Thus **every** $y-U(D)$ is absolutely normal, with uniform convergence
over $C$ for each fixed base and word. One may adjoin zero to $C$ before
choosing the schedule. No uniformity in unbounded bases or frequencies
is asserted.

[LS-25 and LS-26](../../phase80/Selector/README.md) already give
existence and these uniformities. Here every full block has exactly
one selection, the cost control is deterministic and the diverging
factor above $X/\log X$ in [LS-27](../../phase80/Costs/README.md#36-floors-of-the-a-route-and-comparison-with-ls-23)
disappears on the rapid-decay example. A second argument in §5
strengthens the concentration exponent for slower widths.

| Claim | Verdict | Evidence |
|---|---|---|
| Common moving-block lemma for A and B, §3 | Yes, including moving endpoints and base 2 | Paper proof |
| Same outcome, all backgrounds and bases, every prefix, §§2–4 | Yes under (S) | Paper proof |
| Stronger concentration, §5 | Yes under (S′) | Paper proof |
| Rapid-decay set, §6 | $\Theta(X/\log X)$ for this schedule | Paper proof |
| Both fixed grouped images, §6 | Even $o(X/L(X))$ under (S′) | Paper proof |
| Label-zero coupling, §6 | Full blocks agree, sums differ | Paper proof |
| Deterministic extraction and computability from small certified covers, §7 | Yes with the input specified there | Paper proof |
| Universal computable solution for arbitrary compact inputs | False, §7 | Paper proof |
| Finite controls, §8 | Passed on the listed fixtures | Finite certificate |
| Optimal costs and admissible selection on the grouped images | Unresolved | Open |

No benchmark status changes. Cross-model review is not independent human
peer review. The [dispatch packet](../../../docs/phase81-blocks.md)
is the source of the proposed block law and endpoint strategy.

## 2. Law, schedule and cuts

Use $r\ge1$, $N=3^r$, and deterministic finite nets of closed radius
$3^{-4N}$ with log size $H_r=o(N)$. This follows by the definition
of upper box dimension zero, taking one point of $C$ from each occupied
ball in a half-radius cover for internal centers. External centers also
work. For the main theorem choose nondecreasing integers $K_r\ge3$ with

~~~math
\tag{S}
K_r\to\infty,\qquad K_r\le r/4\ \text{eventually},\qquad
K_r(H_r+\log N+1)/N\to0.
~~~

For example, floor the infimum over $s\ge r$ of
$\min(s/4,\sqrt{3^s/(H_s+s+1)})$ and take the maximum with 3.
Both entries diverge and the infimum is at most the current entry,
which gives (S) since $\log N=r\log3$. This is the
[LS-26 envelope](../../phase80/Selector/README.md#a1-nets-the-law-and-all-prefix-counts).

Write $K=K_r$, $w=w_r=\max(1,\lfloor K/3\rfloor)$,
$Q_0=\lfloor N/w\rfloor$, $s=N-Q_0w$ and $E=N+2Q_0w=3N-2s$.
Shell $[N,3N)$ has exactly $N$ odd slots $N+2j$, $0\le j<N$.
Block $q$, $0\le q<Q_0$, takes $qw\le j<(q+1)w$. Draw one
uniform slot in each block, independently over all blocks and shells,
once for all tests. Skip $[E,3N)$ and index 1.

Fix $b,h$ as above. For ternary take $\alpha=1$ and $x=n$.
In general put $\alpha=\log_3 b\ge\log_3 2>1/2$ and $x=\alpha n$.
Use integer $n\ge0$ in $N\le x<3N$, i.e. from $\lceil N/\alpha\rceil$
through $\lceil3N/\alpha\rceil-1$. Define

~~~math
B_n=2\lfloor(x-r)/2\rfloor,\quad \theta_n=x-r-B_n\in[0,2),\quad
v_n=x/N,\quad t_n=3^{\theta_n}/v_n,\quad
l_n=B_n-2K,\quad u_n=B_n+K .
~~~

Eventually $N/2\le l_n<u_n<3N$. Keep only $l_n\ge N$ and $u_n<E$.
This safe convention can discard an extra endpoint. The kept indices
are consecutive, since both cuts are nondecreasing. A dropped index
has $x<N+r+2K+2$ or $x\ge3N-2s-K$. Thus at most
$2(r+3K+2+2w)+2$ observations are lost, even charging them all to
a short prefix. The retained odds in $(l_n,B_n]$ are exactly
$m=B_n-(2i+1)$, $0\le i<K$. In slot coordinates they run from
$a=(l_n+1-N)/2$ through $a+K-1<Q_0w$. The first multiple
$qw\ge a$ is at most $a+w-1$, so $(q+1)w\le a+2w-1\le a+K$.
This supplies a complete block even if both edges cut other blocks.
Its exponents form an integer interval $I_n=[A_n,A_n+w)$ in $[0,K)$,
in reverse slot order. Any deterministic choice among such blocks works.

For coefficients of modulus at most $H$ the tail after the inclusive
upper cut, scaled by $b^n$, is bounded by

~~~math
H\,3^{x-u_n}/(u_n+1)
=H N3^{\theta_n-K}/(u_n+1)\le18H3^{-K}.
~~~

This sums over all integers $m>u_n$ and uses $1/m\le1/(u_n+1)$.
Multiplication by $2\pi|h|$ bounds the exponential error. A uses $H=1$.

## 3. Common moving-block lemma

**Interface for B.** Take the deterministic shells, cuts and retained
blocks $J_n$ of §2, $K\to\infty$, $3\le K\le r/4$, and fixed
$b,h$. For nonempty finite $F\subset\mathbb Z\setminus\{0\}$ define

~~~math
M_n(d)=\frac1w\sum_{m\in J_n}e\left(\frac{2hd\,b^n}{m3^m}\right).
\qquad
\sum_{N\le\alpha n<3N}\max_{d\in F}|M_n(d)|=o(N).
~~~

On dropped starts one may charge 1 in place of the maximum. Notice the
literal interface offset with Package B: B's retained set also includes
starts with $l_n = N - 1$ (at most 4 starts per shell, whose lowest
retained slot is $N$, so §3 applies to them verbatim and charging 1 on
dropped starts covers them at $O(1)$ cost). The bound
also permits changing the chosen complete retained block at every
start and for each $d$. There are no independence, entropy or background
hypotheses in this lemma. For §5 we will use the **single-frequency**
bound $O_b(NK^{-1/8})$ on kept starts uniformly when
$1\le |hd|9^K\le\sqrt N$ and $hd$ is a nonzero integer. This last
uniformity is for the sum at each such frequency, not for the sum
of a growing pointwise maximum.

**Linear denominator.** Put $D_0=|hd|$. Since
$3^{x-m}=3N3^{\theta_n}9^i$, replacement of $1/m$ by $1/x$
gives $e(6hd\,9^i t_n)$. The absolute error in the mean is at most

~~~math
\frac{108\pi D_0(r+2K+2)}{wN}\sum_{0\le i<K}9^i
\ll\frac{D_0(r+2K+2)9^K}{wN}.
~~~

Here $m\ge N$, $x\ge N$, $|x-m|\le r+2K+2$ and $3^\theta<9$.
This vanishes for fixed $d$ because $9^K\le\sqrt N$.

**Fixed interval.** Let $I\subset[0,K)$ be any integer interval,
including the empty one, fixed across the shell. Write
$P(t)=\sum_{i\in I}e(6hd\,9^it)$. Distinct integral frequencies give
$\int_0^1|P|^2=|I|\le K$ by integration, and
$\sup|P'|\le 12\pi D_0(9^K-1)/8$ using absolute exponents.
No bound uses the left endpoint as a constant.

First, in base three, $\theta$ is 0 or 1 on the two parities of $n-r$.
For each fixed parity substitute $t=3^\theta/v$ on $[1,3]$.
The inverse derivative is at most 9 and $1/3\le t\le3$, giving
integral $O(K)$ for $|P(t)|^2$ in $v$. Its derivative in $v$ is
$O(D_0K9^K)$. Each interval of length $2/N$ starting at
$1+2j/N$, $0\le j<N$, samples its left endpoint or midpoint.
Hence the sum over both grids is $O(NK+D_0K9^K)$.

For all bases we reconstruct the [LS-26 mesh](../../phase80/Selector/README.md#all-integer-bases-by-a-moving-window).
Put $Q=\lfloor\sqrt N\rfloor$. Two of the $Q+1$ fractional parts of
$j\alpha/2$, $0\le j\le Q$, fall in one of $Q$ equal bins. Thus
$1\le q\le Q$, $a'\in\mathbb Z$ exist with $|q\alpha-2a'|\le2/Q$.
On $n=z+qk$, $0\le z<q$, the $v$-spacing and slope are

~~~math
\Delta=\alpha q/N,\quad A=(\alpha-2a'/q)N/\alpha,\quad
c=2a'z/q-r,\quad
\Delta(1+|A|)\le(\alpha+4)/\sqrt N .
~~~

Indeed $c+Av_n=x-r-2a'k$. On $[1,3]$ take $\theta(v)$ to be the
representative of $c+Av$ in $[0,2)$, $T=3^{\theta(v)}/v$,
$G=|P(T)|^2$. Use one piece when $A=0$. Otherwise there are at
most $|A|+2$ resets, including endpoints. Between them
$1/3\le T\le9$, $T'=Tg$, $g=A\log3-1/v$, $g'=1/v^2\ge1/9$.

* If $|A|\ge2$, then $|g|\ge|A|/2$. Each monotone piece costs
  at most $6\cdot9K/|A|$ in the integral of $G$ by substitution
  and periodicity. Together they cost $O(K)$.
* Otherwise $|g|<K^{-1/2}$ occupies length at most $18K^{-1/2}$,
  charged at $K^2$. Outside it, boundedly many monotone pieces
  have $|T'|\ge K^{-1/2}/3$. The total integral is $O(K^{3/2})$,
  uniformly in $c$, even at a stationary point.

On smooth pieces $|G'|\ll D_0K9^K(1+|A|)$. Allow $2K^2$ per
reset in total variation to include an exact hit from either direction.
For a residue mesh the difference between $\Delta\sum G(v_n)$ and
the integral is bounded by $\Delta$ times total variation plus
$3\Delta K^2$. Integrate oscillations on full cells from a sample
to its successor and charge the initial gap, terminal gap and last
sample separately. The same bound covers an empty mesh. The error
is $O_b(D_0 K9^K/\sqrt N)$. Summing over residues uses
$q/\Delta=N/\alpha$, giving

~~~math
\sum_{N\le\alpha n<3N}|P(t_n)|^2
\ll_b N\left(K^{3/2}+D_0 K9^K/\sqrt N\right).
~~~

**Moving endpoints.** Round both ends down to the largest grid points
$\lfloor jK/J\rfloor$, $0\le j\le J$, below or equal to them.
The symmetric difference costs at most $2\lceil K/J\rceil$ terms,
including a collapse to an empty interval. Bound the maximum squared
rounded sum by the sum of squares over at most $(J+1)^2$ fixed
intervals. Cauchy–Schwarz over at most $4N+1$ starts, with
$w\ge K/5$, gives on kept starts

~~~math
\frac1N\sum_n |M_n(d)|\ll_b
\frac{D_0(r+2K+2)9^K}{wN}+
\frac1J+\frac1K+
(J+1)\left(K^{-1/4}+\sqrt{\frac{D_0 9^K}{K\sqrt N}}\right).
\tag{1}
~~~

For fixed $d,J$ take $r\to\infty$ first, then $J\to\infty$.
Sum over the fixed list to bound its maximum. For the quantitative
version use (1) directly with $J=\lceil K^{1/8}\rceil$ and
$D_0 9^K\le\sqrt N$. For fixed $d$ the same rate holds with constant
depending also on $D_0$. This argument never infers short-interval
cancellation from a full-window mean.

## 4. Entire-block exposure and every prefix

Let $\mathcal F_t$ reveal the **entire draw** of every block with first
index at most $t$. Write $U_u$ for the selected sum through $u$ and put
$Z_n(y)=e(hb^n(y-U_{u_n}))$ on kept starts. This is
$\mathcal F_{u_n}$-measurable. Given $\mathcal F_{l_n}$ every block
starting by $l_n$ contributes a known phase, including any part of
it used beyond $l_n$. For each block $P$ starting in $(l_n,u_n]$
the remaining factor in the conditional mean is

~~~math
\frac1{|P|}\sum_{m\in P}e(-hb^na_m\,\mathbf1_{m\le u_n}).
~~~

Indeed all unrevealed coordinates retain their independent uniform
laws on each history atom. Multiplying these factors and the known
unit phase defines the mean $A_n(y)$ simultaneously for all histories
and points. A partial upper block is entirely revealed at $u_n$,
even when its draw contributes zero to the truncated sum. The
distinguished block lies strictly above $l_n$ and wholly below $u_n$.
Its factor is $M_n(-1)$, whence $|A_n(y)|\le|M_n(-1)|$.

Center by $W_n=Z_n-A_n$. In base three the even center advances
exactly $8K$ in $8K$ observations. For every base the advance is
at least $4K$ because adding $8K\alpha/2$ inside the floor adds
at least the integer $2K$, even for $b=2$. Thus on each progression
of step $8K$, $u_{n-8K}\le l_n$. Start with the first kept lower
field, then use the successive upper fields. Omissions can only
increase the separation. By the tower property the increments $W_n$
are centered given the preceding field, and $|W_n|\le2$.

Each signed real or imaginary component has conditional exponential
moment at most $\cosh(2\lambda)\le\exp(2\lambda^2)$ by convexity,
centering and the power series. Iteration and exponential Markov
with $\lambda=a/(4j)$ give upper tail $\exp(-a^2/(8j))$ at $a>0$
after $j$ terms. For a shell prefix exceeding $\epsilon N$ in centered
modulus, some signed component on some progression prefix exceeds
$a=\epsilon N/(8\sqrt2 K)$. Each progression has length at most
$2N/(8K)+1$ in ternary and $2N/(8K\alpha)+1\le N/K$ eventually
in general. There are at most $2N$ nonempty progression prefixes
in ternary and $4N+1$ in general, counted by their last term.
Union over signs, components and net points gives failure probability

~~~math
4m_b\exp\left(H_r-\frac{\epsilon^2 N}{1024K}\right),
\qquad m_3=2N,\quad m_b=4N+1\ (b\ne3).
\tag{2}
~~~

No independence between progressions is needed. The same estimate
holds conditional on **any** earlier shells since all kept lower
fields contain that history. Under (S) the right side is summable
for each positive rational tolerance, as eventually its log is at
most $-\epsilon^2N/(2048K)$.

The probability of any failure after a given stage is at most the
corresponding series tail. Intersect the resulting probability-one
events over tolerances, $h$ and $b$. Thus the ternary assertion
holds first on its own event and survives intersection with all
other bases on the **same** draws. Add back means using §3 and
charge omissions by §2. Restore the infinite sums and pass from
each center to its covered points, at per-term cost at most
$2\pi|h|(18\cdot3^{-K}+3^{-N})$ since $b^n<3^{3N}$.
The original shell sums are $o(N)$ uniformly on $C$ and over all
prefixes with normalization $N$ even for short prefixes.

For $n<M$ the last occupied shell has $3^R\le\alpha M$ if present.
For any $\delta>0$ the total contribution after a fixed initial
segment is eventually at most
$\delta\sum_{r\le R}3^r\le3\delta\alpha M/2$, counting the last
incomplete shell. Divide by $M$ and send $\delta$ to zero.

For each point this is the Fourier criterion for normality, as in
[normal_of_fourier](../../../NormalityChecker/Correlations.lean#L113).
For the uniform assertion, trigonometric polynomials have uniform
convergence of their empirical averages to their circle integrals by
finite addition. Continuous periodic functions are uniformly approximated
by their convolutions with $m^{-1}|\sum_{j<m}e(jt)|^2$, since these
nonnegative kernels integrate to one and are $O_\eta(1/m)$ outside
distance $\eta$ from zero by geometric summation. Squeeze each
half-open word interval between continuous ramps inside and outside
both endpoints with arbitrarily small integral gap. This proves the
claimed uniform word frequencies, without intersecting events over $C$.

## 5. A stronger concentration bound for slower widths

Here is an alternative to (2) which changes the affordable entropy.
Keep the law and $K\to\infty$ but replace (S) by (note that (S′) is
incomparable with (S): the rapid schedule $K=\lfloor r/4\rfloor$
satisfies (S) but not (S′), and the $\log N$ term in (S′) is kept for
symmetry though not required by (3)):

~~~math
\tag{S′}
K=o(r),\qquad K(H_r+\log N+1)/(N\log K)\to0 .
~~~

In particular $K\le r/4$ eventually. Group the consecutive kept
observations into consecutive chunks of $K$ observations, ignoring
a final piece of length less than $K$. These chunks are in observation
time, distinct from the odd-slot blocks. For a full chunk $P$ from
$p$ through $p+K-1$ put

~~~math
Y_P=K^{-1}\left|\sum_{n\in P} Z_n(y)\right|\in[0,1],\qquad
V_P=K^{-2}\left(K+2\sum_{j=1}^{K-1}
\sum_{n,n+j\in P}|M_n(1-b^j)|\right).
~~~

**Conditional second moment.** Given $\mathcal F_{l_p}$,
$\mathbb E(Y_P^2\mid\mathcal F_{l_p})\le V_P$ for any fixed center.
Indeed in $Z_n\overline{Z_{n+j}}$ the same draw from $J_n$ is
included in both truncations since $u_{n+j}\ge u_n$.
It is independent of $\mathcal F_{l_p}$ since $l_p\le l_n$,
and independent of the other blocks. Its factor has modulus
$|M_n(b^j-1)|=|M_n(1-b^j)|$. All other blocks, including those
truncated differently, give conditional factors of modulus at most one.
The diagonal contributes $K$. This calculation conditions before the
chunk, without exposing the earlier observation in a pair.

For fixed $b,h$, $|h|b^K9^K\le\sqrt N$ holds for all $r \ge r_0(b,h)$
(specifically $r \ge 4K + 2(K-1)\log_3 b + 2\log_3 |h|$) by $K=o(r)$;
in particular no linear schedule $K \ge cr$ covers bases with
$4 + 2\log_3 b > 1/c$. The implied constant in (3) depends on $b$ only.
For each lag separately each earlier $n$ occurs at most once. By
(1), summing first over the disjoint chunks for that lag,

~~~math
\sum_P V_P\ll_b N/K^2 + K^{-2}(K-1)N K^{-1/8}
\ll_b (N/K)K^{-1/8}.
~~~

No maximum over growing frequencies was used. Cauchy–Schwarz
with at most $5N/K$ chunks gives
$\sum_P\sqrt{V_P}\ll_b(N/K)K^{-1/16}$.

**Exponential bound.** Split chunk numbers modulo 9. From the
previous last observation to the next first in one progression
there are $8K+1$ steps. Thus the preceding upper field lies in
the next initial lower field. Each $Y_P$ is measurable at its
last upper field. For $\lambda>0$ convexity on $[0,1]$ gives

~~~math
\mathbb E(e^{\lambda Y_P}\mid\mathcal F_{l_p})
\le 1+(e^\lambda-1)\sqrt{V_P}
\le\exp(e^\lambda\sqrt{V_P}).
~~~

Here the exponential is real, and $V_P$ is deterministic, which allows
iterating the conditional expectation across chunks in a progression.
Iterate within a progression and
take $\lambda=(\log K)/32$. For any fixed $\epsilon>0$ the
probability that $K\sum_PY_P>\epsilon N$ for any net point is at most

~~~math
9\exp\left(H_r-\frac{\epsilon N\log K}{288K}
+O_b\left(\frac NK K^{-1/32}\right)\right).
\tag{3}
~~~

Indeed one progression would exceed $\epsilon N/(9K)$ in the
sum of $Y_P$. This holds for any earlier history. A prefix uses
some complete chunks and at most $K$ further terms, so the same
event controls every prefix up to additive $K$. Under (S′) the
bound is summable. Restore omissions, tails and backgrounds and
sum shells as in §4. There is no mean term to restore in (3).
This proves the theorem also under (S′). The gain comes from
rare large chunk averages, with the deterministic **sum** of
conditional moment bounds paying for exceptional chunks.

## 6. Costs through real cutoffs

For $1\le X<3$ the count is zero. For $N\le X<3N$ put
$j=1+\lfloor(X-N)/2\rfloor$. Completed shells contribute exactly
$\sum_{1\le t<r}\lfloor3^t/w_t\rfloor$. The current contribution
is between $\min(Q_0,\lfloor j/w\rfloor)$ and
$\min(Q_0,\lceil j/w\rceil)$, charging at most one partially seen
full block and no remainder. In particular every outcome is infinite
since late shells have full blocks. For $p=\max(1,\lfloor r/2\rfloor)$
and nondecreasing widths, early shells contribute at most $3^p$
and later shells together at most $X/w_p+r$. For $r\ge2$,

~~~math
\left\lfloor3^{r-1}/w_{r-1}\right\rfloor
\le d_D(X)\le \sqrt X+X/w_p+r .
\tag{4}
~~~

This proves density zero on all real prefixes. The same upper bound
up to an additive constant applies to the supremum over B's classes
since each has at most one slot in a full block and at most one
in a remainder (charge at most one partial block **or** remainder
per shell). A fixed label eventually occurs once per full block.

**Rapid decay.** Take the terminating [LS-23 sequence](../../phase79/Selection/README.md#31-the-fixed-sequence)
and $C_\gamma=\{\sum_{k\ge1}\sigma_k\gamma_k:\sigma_k\in\{0,1\}\}$.
Explicitly start with $3^{-k^2}$. For $P=16,16^3,16^9,\ldots$
and odd $1\le m<P$ add
$3^{-P^3}\lfloor3^{P^3-5P^2}\{3^{5P^2}a_m\}\rfloor$
at $k=P+m-1$. Since $k<2P$ there, $\gamma_k<2\cdot3^{-k^2}$.
After $j=\lceil2\sqrt N\rceil$ bits the entire tail is at most
$3^{1-(j+1)^2}\le3^{-4N}$, so $H_r\le j\log2$.
Take $K_r=\max(3,\lfloor r/4\rfloor)$, satisfying (S) here and
whenever $H_r=o(N/r)$. Both $w_p$ and $w_{r-1}$ are of order $r$.
Hence every outcome has $d_D(X)=\Theta(X/\log X)$ as $X\to\infty$,
and the upper bound can use $X/\log(2X)$ for all $X\ge1$ with
one constant. The same selector serves every base almost surely.

[LS-23, Theorem 3.4](../../phase79/Selection/README.md#36-the-cost-of-any-selector-that-works)
requires at least $\log_3(\log_2 X/4)-O_D(1)$ even for simple ternary
normality throughout this $C_\gamma$. The first cost gap is between
that $\Omega(\log\log X)$ and the new upper bound. The
[BA-315 independent-bit floor](../../phase80/Costs/README.md#36-floors-of-the-a-route-and-comparison-with-ls-23)
$\omega(X/\log X)$ uses $Kq_r\to\infty$ and $K\le r/4$.
Here marginal probability $1/w$ on full blocks gives bounded $K/w$,
with dependent slots. There is no contradiction.

**Two fixed grouped images.** Put $T_0=1$, $T_{i+1}=2^{T_i}$,
$L(X)=\min\{i:X\le T_i\}$. Use the residual odds left after the
[LS-22 column marks](../../phase78/Partitions/README.md#6-a-thin-repair-whose-births-thin-out).
For the original groups $g_k$, $k\ge0$, fill in order to size
$\min(\max(1,\rho),k+1)$ within range $L(m)=\rho$, closing also
at range ends. In the [carry-over rule](../../phase80/Costs/README.md#55-a-carry-over-grouping-removes-the-oscillating-witness)
omit the range-end closure and test the threshold at each new
element's range. In each case take the compact image
$\{\sum_k\sigma_k U(g_k):\sigma_k\in\{0,1\}\}$ (the original is
$\Psi$). Compactness follows by the uniform tail bound and compactness
of the binary product. Both layouts are fixed **before** selection.

At $Y=4N$ put $u=L(Y)$. Groups started through $Y$ number at most

~~~math
\log_2Y+u+2+(Y+1)/(2(u-1))\qquad(u\ge3).
~~~

Starts through range $u-2$ are at most $T_{u-2}<\log_2Y$.
There are at most $u$ early caps, at most two remaining partial
groups in the last two ranges, and each remaining completed group
there uses at least $u-1$ odds. Fix the started bits including their
later terms, zero the rest and lose at most $3^{-Y}/(Y+1)$.
Conversely through $2N$ all but $O(u^2)$ odds are residual by the
LS-22 stage bound (at most $t+1$ marks per stage $t\le u-2$).
Each group contributes at most $u$ there by the closing rule,
including an unfinished group. Varying the bits started through
$2N$ gives separation at least $7a_m/8>2\cdot3^{-4N}$ eventually
at the first differing odd $m\le2N$, since later odds weigh at most
$a_m/8$. Thus $H_r=\Theta(N/L(N))$ for least nets of either image,
using $L(N)\le L(4N)\le L(N)+1$ eventually. These covers imply
upper box dimension zero by bracketing between consecutive scales.

Write $t=L(N)$ and take $K_r=\max(3,\lfloor f(t)\rfloor)$
with $f$ eventually nondecreasing and diverging, using 3 before
its monotone range. In both cases below $K=o(r)$ since
$L(3^r)=O(\log r)$ (apply two binary logs, then use $L(z)=O(z)$).
For $L=L(X)$ and large $X$,

~~~math
L-1=L(\log_2 X)\le L(3^p)\le L(3^{r-1})\le L .
~~~

This uses $3^p\ge\log_2 X$ eventually, including just after a tower
jump. When $f(L-1)\asymp f(L)$, (4) gives $\Theta(X/f(L))$.

1. Under (S), use $f(t)=t/g(t)$ for positive nondecreasing
   $g(t)\to\infty$ with $t/g(t)$ nondecreasing and divergent.
   The adjacent ratio is bounded by $t/(t-1)$. The cost is
   $\Theta(Xg(L)/L)$ and $KH_r/N=O(1/g(t))$. Indeed (S) alone
   here forces $K=o(t)$, hence $\omega(X/L)$ by (4).
2. Under **(S′)** take $f(t)=t\sqrt{\log t}$ for $t\ge3$.
   Now $KH_r/(N\log K)=O(1/\sqrt{\log t})$ and
   $K(\log N+1)/(N\log K)\to0$. The adjacent ratio tends to 1.
   This gives the strictly smaller cost
   **$\Theta(X/(L\sqrt{\log L}))=o(X/L)$** on either image.
   More generally $f(t)=t(\log t)^\eta$ works for each fixed
   $0<\eta<1$. Even the union of the two fixed images admits one
   such selector, by combining the covers.

The latter gain uses (3), with unchanged covering order, and supersedes
the Wave 1 "$\omega(X/L)$ method floor" (which holds only under (S);
Phase 80 Prop. 3.6(b) and §5.6 concern the independent-bit family under
(S) and remain valid as stated). It does
not reach the admissible budget $d_D(X)\le L(X)$, enforce
disjointness from residual groups, or handle regrouping after $D$
is chosen. The endpoint scale $X/(L\log L)$ would saturate (S′)
for these covers. No lower bound for arbitrary selectors follows.

**Coupling.** Take label 0 in each independent uniform full-block
permutation of B. Each position occurs in $(w-1)!$ permutations
so the law is exactly A's. For the B class $D_0$,
$D_0=D\sqcup R$ with $R$ consisting of 1 and the first odd $E$
in every nonempty remainder. Hence $U(D_0)=U(D)+U(R)$ with
$U(R)\ge2/3$. For a prescribed schedule $R$ is deterministic,
possibly infinite, and there is no circularity: the schedule depends on
$C$ only through $H_r$, which is invariant under translation and
reflection ($y \mapsto y - U(R)$ and $y \mapsto -y - U(R)$), so the same
schedule serves the translated and reflected inputs. Apply the same
proof to $C-U(R)$ for subtraction
of $U(D_0)$, or to $-C-U(R)$ and conjugate for addition. The
translated or reflected nets have unchanged size. Intersect these
events with A's. No invariance under arbitrary translations of
normal numbers is used.

## 7. Extraction, rates and effectiveness

**Finite search.** Freeze earlier shells. On shell $r$ minimize, over
all full-block choices, the maximum absolute truncated prefix sum on
kept starts divided by $N b|h|$, over all supplied centers,
$2\le b\le r$, $1\le |h|\le r$. Use zero on empty tests and fix
arbitrary choices in early shells where cut containment fails.
For each fixed finite list, (2) with §3 under (S), or (3) under
(S′), makes the probability of any fixed positive unweighted
normalized error tend to zero uniformly in earlier choices.
Tests with $b|h|>T$ have weighted score at most $5/T$.
Fix $T$ first, then let it grow. Thus even a minimizer up to $1/r$
has score tending to zero. For each fixed pair remove its constant
weight, then restore omissions, tails and all backgrounds as before.
This gives deterministic extraction without choosing a random seed.

**Rate information.** With $m_r$ centers, (2) gives for all
$2\le b\le r$, $1\le |h|\le r$ simultaneously a centered shell
error divided by $N$ at most

~~~math
\epsilon_r=\sqrt{1024K\log(16r^2(4N+1)m_r)/N}
~~~

with conditional failure probability at most $1/2$ for late shells.
Under (S) this goes to zero. Equivalently one may minimize the
maximum **unweighted centered** score under (S) to within $1/r$
and guarantee $\epsilon_r+1/r$ at each such stage. For this latter
extraction (1) and §4 give the original normalized shell bound
$O_{b,h}(\epsilon_r+1/r+K^{-1/8}+(r+K)/N+3^{-K})$ for fixed
$b,h$. On the rapid example this is $O_{b,h}(r^{-1/8})$ and the
full Weyl average is $O_{b,h}((\log M)^{-1/8})$ by splitting shells
at half the last shell number. This is an asymptotic estimate for
that extraction. Neither a numerical onset for word frequencies
nor an effective modulus from an unspecified little-oh is claimed.

**Computable inputs.** If the schedules and finite rational covers
are computable with the stated radii and entropy bounds, the searches
are effective. Shell membership and $B_n$ use comparisons of
$b^n$ with integer powers of 3, including equality (clear negative
exponents), and $n<6N$. The finite phases and products are computable
by convergent series with remainder bounds. Evaluate scores within
$1/(4r)$, minimize rational approximations with lexicographic ties,
and compute through the requested shell to decide membership. For
the rapid example the finite initial binary sums are rational centers.
No practical complexity guarantee is made.

Even if only a computable list of $m_r$ rational centers at each
scale is given with $\log m_r=o(N)$ and no rate, replace the tail
infimum in §2 by the current entry with $H_r$ replaced by the bit
length of $m_r$. Floors use integer comparisons. This schedule
may decrease, but the cut proof is internal to each shell and (2)
still applies. Counts are $o(X)$ by splitting off finitely many
shells and making $1/w_t$ uniformly small thereafter. This variant
does not require a computable monotone minorant or claim (4) for
nonmonotone widths.

**Negative controls.** For arbitrary compact inputs the
[LS-26 obstruction](../../phase80/Selector/README.md#effectivity)
persists. List all decidable eligible subsets $D_i$, $i\ge1$,
noneffectively. Zero together with $U(D_i)-U_i(D_i)$ is compact
of upper box dimension zero (at most $j+1$ centers at $3^{-j}$).
Each such selector leaves a rational difference at its own point.
For any prescribed deterministic first-slot rule with fixed schedule,
even the singleton containing its sum defeats it. At a fixed
observation the first-slot conditional factor has modulus one.
Independent bits of probability $1/K$ have one expected hit in
$K$ slots but product modulus at least $(1-2/K)^K\to e^{-2}$
on those slots. These controls distinguish mechanisms, without
ruling out other proofs for independent bits.

## 8. Finite replay and Wave 3 targets

[checker.py](checker.py) uses [inputs.json](inputs.json) and exact
integers and fractions. [Expected output](expected_output.txt) has LF
endings. Formal phases are counted modulo one with multiplication
implemented by adding arguments. Equality of counters implies equality
after evaluating the characters, with no numerical trigonometry.
The single and paired tests condition on all three outcomes of a
straddling old block. In the six-observation test the direct squared
sum and the convolution over lags agree on all 2,304 ordered terms
with multiplicity. The toy windows deliberately use larger widths
than the eventual cap to exercise edges, remainders and chunk nesting.
Separate checks use the rapid schedule through shell 320. The grid
includes empty rounded intervals. The negative frequency control
uses $r=24,K=6,b=10$ where $10^5 9^6>\sqrt{3^{24}}$, so applying
the uniform lag estimate at the saturated cap would be unjustified.
The `controls()` checks for growing-frequency slack and slot-count
exposure are descriptive sanity checks rather than decisive obstructions.
Finite computations establish finite facts only.

Replay on Hail over `ssh -o BatchMode=yes hail` in a private temporary
copy (on Windows with `core.autocrlf=true`, stream committed LF blobs
via `git -c core.autocrlf=false archive` so `expected_output.txt` keeps
LF endings), with `umask 077`, `mktemp -d /tmp/p81a.XXXXXXXX` and an EXIT
trap to remove that directory.

~~~sh
python3 -I -B checker.py > plain
python3 -I -B -O checker.py > opt
cmp plain expected_output.txt
cmp opt expected_output.txt
cmp plain opt
~~~

**Lean proposals (Open).** The following are candidate signatures,
without proof bodies or typechecking claims. Import
[Phase80SelectorWindow](../../../NormalityChecker/Phase80SelectorWindow.lean).
Use its `retained_of_even`, `card_retained_windowBase`,
`windowBase_cut_nesting`, `tailSum_bounds` and
`norm_phase_net_le_of_scale`. The earlier ternary shell summation
requires rescaling for general bases. In the inclusion signature
$a$ is the first retained slot, $N$ the odd shell origin and slot
count. The last signature counts chosen slot indices in a prefix
of length $j$, using a function on block numbers.

~~~lean
open NormalityChecker.Phase80SelectorWindow

theorem slot_partition {N w i : ℕ} (hw : 0 < w) :
    (∃! q : ℕ, q < N / w ∧ q * w ≤ i ∧ i < (q+1) * w) ↔
      i < (N / w) * w

theorem complete_block_retained {N w K a r : ℕ} {x : ℝ}
    (hw : 0 < w) (hk : 2*w ≤ K + 1) (ha : a + K ≤ (N / w) * w)
    (hstart : windowBase r x - 2 * (K : ℤ) + 1 = (N : ℤ) + 2 * a) :
    ∃ q : ℕ, q < N / w ∧ ∀ j : ℕ, j < w →
      (N : ℤ) + 2 * ((q*w+j : ℕ) : ℤ) ∈ retained (windowBase r x) K

theorem grid_endpoints {K J a b : ℕ} (hJ : 0 < J)
    (hab : a ≤ b) (hb : b ≤ K) :
    ∃ i j : ℕ, i ≤ j ∧ j ≤ J ∧ i*K/J ≤ a ∧ j*K/J ≤ b ∧
      a - i*K/J + (b - j*K/J) ≤ 2 * ((K+J-1)/J)

theorem selected_prefix {N w j : ℕ} (hw : 0 < w)
    (pick : ℕ → ℕ) (hp : ∀ q, q < N / w → pick q < w) :
    let c := ((Finset.range (N / w)).filter
      (fun q => q*w + pick q < j)).card
    min (N / w) (j / w) ≤ c ∧ c ≤ min (N / w) ((j+w-1)/w)
~~~

The next analytic check is to reconstruct (3) with different upper
cuts in every pair and only the pre-chunk information available.
The first remaining cost question on the two fixed images is whether
the logarithmic endpoint in §6 can be attained or surpassed. No
formal coverage of either probabilistic argument is claimed.
