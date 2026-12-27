# Lower bounds with a changing tolerance

**Paper proof · Phase 93 A3, Lebesgue measure.** Use the [definitions and digit convention](README.md). For either instantaneous range $R=B,S$ put

~~~math
R_{\rm frozen}(N)=R^*(N,\epsilon_N),\qquad
R_{\rm moving}(N)=\inf_{M\ge N}R(M,\epsilon_M).
~~~

There is one event of full measure on which, for **every** sequence $0<\epsilon_N<1$ tending to zero with $s_N=N\epsilon_N^2$ and $s_N/\log\log N\to\infty$,

~~~math
\liminf_{N\to\infty}\frac{\log R(N,\epsilon_N)}{2s_N}\ge1,\qquad
\liminf_{N\to\infty}\frac{\log R_{\rm frozen}(N)}{2s_N}\ge1,\qquad
\liminf_{N\to\infty}\frac{\log R_{\rm moving}(N)}
{2\inf_{M\ge N}s_M}\ge1 .
~~~

In particular the moving denominator can be replaced by $2s_N$ when $s_N$ is eventually nondecreasing or $\inf_{M\ge N}s_M\sim s_N$. Monotonicity of $\epsilon_N$ alone does not imply this condition. For example, with $n_{j+1}=n_j^2$, $n_1=4$, set $\epsilon_N=n_j^{-1/4}$ on $[n_j,n_{j+1})$. At $N=n_{j+1}-1$ the next $s$ divided by $s_N$ tends to zero. For decreasing tolerances moving passage implies frozen passage. The frozen proof below does not require decreasing tolerances.

This covers $\epsilon_N=N^{-a}$ for the entire range $0<a<1/2$ and $(\log N)^{-a}$ for every fixed $a>0$, with all three denominators $2s_N$ (ignore finitely many initial indices). For powers with $a\ge1/2$ even base two fails infinitely often almost surely, as proved below. The general transition at $s_N$ comparable to $\log\log N$ is left open.

## A uniform estimate

For every $\eta>0$ there is a finite constant $C_\eta$ such that, almost surely, eventually for all $b\ge2$,

~~~math
D_N(x;b)\le (1+\eta)\sqrt{\frac{\log b+C_\eta\log\log N}{2N}} .
\tag{3}
~~~

Here the coefficient of $\log b$ matters. A direct union over lengths and fine grids would spend order $\log N$ instead of $\log\log N$. We prove (3) with a coarse fixed grid, successive dyadic refinements and maximal estimates in short geometric epochs. We may restrict to $0<\eta<1$.

For $\log b>(\log N)^3$ use (1) of the [fixed proof](README.md) with $g=b_0=N$ and tolerance $(1+\eta)\sqrt{\log b/(2N)}$. Ignore tolerances at least one. Subtract $4/N$ to obtain $d$, still at least $(1+\eta/2)\sqrt{\log b/(2N)}$ for large $N$. Summing $N^2 b^{-(1+\eta/2)^2}$ above the cutoff gives a summable bound in $N$ by integral comparison.

### Two maximal bounds

Use unnormalized centered sums $Z_n(f)=\sum_{i=0}^{n-1}(f(y_i)-\int_0^1 f)$ and horizon $L$. If $f$ is a zero-one function of the first digit then

~~~math
\mathbb P\left(\max_{n\le L}|Z_n(f)|>\sqrt{Lu/2}\right)\le2\exp(-u),\qquad u>0 .
\tag{4}
~~~

Indeed the log moment generating function of a centered Bernoulli has value and derivative zero at zero and second derivative at most $1/4$ (the tilted Bernoulli variance). Hence it is bounded by $t^2/8$. For independent centered variables with log moment bound $A(t)\ge0$ for each, the probability of crossing level $z$ by step $m$ is at most $\exp(mA(t)-tz)$ for $t>0$. On the disjoint first crossing events the conditional expectation of the final exponential is at least $\exp(tz)$ by independence and Jensen. Apply also to the negatives and optimize at $t=4z/L$ to obtain (4).

Suppose $f$ depends on $k$ digits, $|f|\le1$, $\int f^2\le v$, $1\le k\le L$. Then except on a set of measure at most $2k\exp(-u)$,

~~~math
\max_{n\le L}|Z_n(f)|\le 4\sqrt{Lkvu}+4ku .
\tag{5}
~~~

In each start class modulo $k$ there are at most $m=\lceil L/k\rceil\le2L/k$ independent centered terms of absolute value at most 2 and variance at most $v$. Since $\exp(w)\le1+w+w^2$ for $|w|\le1$ by the series, either sign has log moment at most $vt^2$ for $0<t\le1/2$. Use $t=\min(1/2,\sqrt{u/(mv)})$ for $v>0$ and level $2\sqrt{mvu}+4u$. The crossing bound is at most $\exp(-u)$ (for $t=1/2$ use $mv\le4u$). Zero variance is immediate. Sum the bounds on the maxima over the $k$ classes and take a union of their exceptions. Every prefix restricts to a prefix within each class.

### Chaining the interval counts

Take epochs $\rho^m\le N<\rho^{m+1}$ with fixed $\rho>1$, $L=\lceil\rho^{m+1}\rceil$, and $u=(1+\delta)\log b+3\log m$ for a fixed $\delta>0$. Consider $m\ge2$ and $\log b\le(\log L)^3$. Write $K=\lceil3\log_2 L\rceil$, so eventually $K\le L$ and $L b^{-K}\le L^{-2}$. Fix a coarse dyadic level $J\ge1$, eventually below $K$.

For an ordinary interval $A$ let $f$ be its indicator and $f_k(y)=f(\lfloor b^ky\rfloor/b^k)$. For $1\le j\le K$ write

~~~math
f=f_j+\sum_{k=j+1}^K(f_k-f_{k-1})+(f-f_K).
~~~

The first term has second moment at most $|A|+2b^{-j}$. Each difference is bounded by one in modulus and supported on at most two level-$(k-1)$ cells meeting the endpoints (use the cells containing endpoints below one). The final error is bounded by the indicator $H$ of at most two level-$K$ cells. Consequently its centered sum is bounded in modulus by $|Z_n(H)|+4Lb^{-K}$.

Apply this decomposition to the following finite families, always for **all** $n\le L$.

1. For all ordinary intervals on the level-$J$ grid, start at $j=1$. Use (4) with $u$ for $f_1$. For the differences use (5) with $v=2b^{-(k-1)}$ and parameter $u+4k$. For $H$ use (5) at $K$ with $v=2b^{-K}$ and $u+4K$.
2. For every single dyadic cell of level $J<j\le K$, start at $j$. Use (5) for $f_j$ with $v=3\cdot2^{-j}$ and $u+4j$, then the same difference and final bounds as in step 1.

The exceptional probability per epoch and base is at most $C_J\exp(-u)$ with $C_J$ independent of $m,b$. Indeed there are at most $(2^J+1)^2$ coarse intervals, and for fine cells the cost after factoring out $\exp(-u)$ is bounded by a constant times $\sum_{k\ge1} k\exp(-4k)\sum_{j=1}^k 2^j<\infty$, including the final term. Summing over bases and epochs converges since $\sum b^{-1-\delta}\sum m^{-3}<\infty$. By the union bound on tails, almost surely only finitely many exceptions occur.

Here are details of the size of the resulting bounds. Divide all unnormalized sums by $\sqrt{Lu}$. The linear terms $4k(u+4k)$, summed over at most $K+1$ terms per level and $O(K)$ levels, cost $O(K^3(u+K)/\sqrt{Lu})=o(1)$ uniformly since $1\le u=O((\log L)^3)$. The deterministic final errors also cost $o(1)$. The square-root terms in (5) cost at most $C k\sqrt v$ since $u\ge1$. Thus a coarse interval costs at most

~~~math
1/\sqrt2+C\sum_{k\ge2}k b^{-(k-1)/2}+o(1)
\le 1/\sqrt2+C'/\sqrt b+o(1).
~~~

A single fine cell at level $j$ costs at most $C''\sum_{k\ge j} k2^{-k/2}$ plus the already budgeted errors. Constants here are absolute, independent of $J$.

Round an arbitrary interval both inward and outward to level $K$ (allow an empty inner interval). Monotonicity of counts brackets its centered sum with an error $\le2L2^{-K}$. Each rounded interval is a union of one possibly empty coarse grid interval and at most two cells per finer level. Indeed take the complete coarse cells first and then the complete children of the at most two partial boundary cells at each step. Thus uniformly for $n\le L$,

~~~math
\frac{n D_n(x;b)}{\sqrt{Lu}}\le
\frac1{\sqrt2}+\frac{C'}{\sqrt b}+C'''\sum_{j>J}j^2 2^{-j/2}+o(1)
\qquad(n\ge1).
~~~

To obtain (3), first choose $\rho>1$ close to one and $\delta>0$ small, then $J$ and a base cutoff large. Indeed for $b$ above that cutoff the right side times $\sqrt{2(\rho+o(1))(1+\delta)}$ can be made strictly less than $1+\eta$, while $L/N\le\rho+o(1)$ and $\log m=\log\log N+O_\rho(1)$. The finitely many smaller bases have a uniform $O(\sqrt{\log\log N/N})$ bound by the same display, absorbed by increasing $C_\eta$. Together with the large-base union this proves (3).

### Quantifiers and the obstruction at base two

Intersect (3) over a countable sequence $\eta\downarrow0$. Fix $0<\alpha<1$, take $(1+\eta)^2\alpha<1$, and suppose $\log b\le2\alpha s_N$. For every $M\ge N$ the square of (3) is bounded by

~~~math
(1+\eta)^2\left(\alpha\epsilon_N^2+C_\eta\frac{\log\log N}{2N}\right)
<\epsilon_N^2
~~~

eventually, since $(\log\log M)/M$ eventually decreases. This gives frozen and instantaneous passage. For moving passage instead take $\log b\le2\alpha\inf_{M\ge N}s_M$ and apply instantaneous passage at **each** $M$. Floors cost at most $\log 2$ in the logarithm and both denominators diverge. Let $\alpha\uparrow1$.

Finally, almost surely the base-two star error exceeds any fixed multiple of $N^{-1/2}$ infinitely often. Here is an elementary argument. Twice the centered count on $[0,1/2)$ is a sum of independent fair signs. In a block of $h$ signs the sum $V$ satisfies $\mathbb E V^2=h$, $\mathbb E V^4=3h^2-2h$ by expansion. Cauchy–Schwarz on $\{V^2\ge h/2\}$ gives probability at least $1/12$ since the complementary contribution to the second moment is at most $h/2$. Each sign of the large deviation has probability at least $1/24$. For any fixed integer $r$, use consecutive epochs ending at $N_j=2r\,2^j$, splitting the new half into $r$ equal blocks. Conditional on the past, with probability at least $24^{-r}$ all block sums have the sign of the old sum (choose positive for zero) and modulus at least $\sqrt{N_j/(4r)}$. Thus $\sqrt{N_j}D_{N_j}^*\ge\sqrt r/4$. The conditional probability of skipping this event for $k$ successive epochs is at most $(1-24^{-r})^k$ by iteration. Intersect over starting epochs and $r$. This proves the obstruction, including $a=1/2$, so both instantaneous ranges equal 1 infinitely often there and likewise for the two persistent tests at those lengths.
