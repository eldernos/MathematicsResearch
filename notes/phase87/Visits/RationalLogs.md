# Binary returns for logarithms of positive rationals

**Paper proof.** The [exception theorem and packing proof](Frequency.md)
extend to the natural logarithm of each fixed positive rational other
than one. We also give a common-start consequence for each such orbit
at smaller margins than the [single-hit estimate](README.md). The
[determinant review](../../../reviews/phase87/A2-determinant.md) suggested
the last range for ln 2. The only comparison between different logarithms
here is that the same proof applies to each separately.

Set $x=\ln(a/b)$ for distinct positive integers $a,b$. Use the binary
levels $c_r$ and limit $\theta$ from the waiting theorem. In the following
bounds $L=\log N$ and $l=\log L$, using natural logarithms. Fix
$0<\rho<1$. For all sufficiently large integers $N$, **uniformly in
integers** $r\ge0$ with $2^r\le N^{\rho}$, we have

~~~math
\#\{n:\lceil N^{(1+\rho)/2}\rceil\le n<N,\quad
           \|2^nx\|\ge c_r\}
\gg_{x,\rho}\frac{L^{5/4}}{(r+1)l^{3/4}} .
~~~

All starts counted here also satisfy
$\|3\cdot2^nx\|\ge3c_r-1$. For instance the fixed level $r=3$
gives the pair $106/257,61/257$. This is a single interval event.
At the limiting lower threshold $\theta-\epsilon$ with the associated
tripled threshold $3\theta-1-3\epsilon$, the number of starts below
$N$ is at least of order

* $L^{5/4}/l^{7/4}$ for $\epsilon=N^{-A}$, each fixed $A>0$,
* $L^{1/4}/l^{3/4}$ for $\epsilon=2^{-N^\delta}$, each fixed
  $0<\delta<1$.

The count in the second line tends to infinity. It makes no assertion
at $\delta=1$, about the last exceptional time, or about a visit
exactly at the limit. It does not require an irrationality exponent
of two. The argument below instead bounds the total logarithmic
length of exceptional runs. Neither a positive power of $N$ nor a
positive density follows.

## Changing the centres

Compare the twisted rows in [Krisman, Lemma 3.1](https://hexagonmath.org/pdf/2612.00426v1#page=7)
and the column clearing in [Liu–Jiang–Zhang, Lemma 7, (19)](https://arxiv.org/pdf/2610.10192v3#page=12).
We clear the extra powers from the rational centres by rows.

Keep every parameter of [Frequency §§3–4](Frequency.md), including
the integer shift indices, the powers of two $q_i=D2^{v_i}$,
the rounding weights $w_i=\lceil v_i\log 2\rceil$ and all local orders.
Only the multiplicative centre $y_j$ changes to $(a/b)^j$.
These centres are nonzero and distinct. They obey exactly

~~~math
\exp(jx+\log(1+t))=(a/b)^j(1+t).
~~~

The interpolation lemma permits arbitrary such centres. Thus the
truncated-logarithm change, the rank assertion and both simplex counts
are unchanged. No estimate uniform in the heights of the centres is
used when the polynomial degree tends to infinity.

For the integer determinant multiply every row at centre $j$ by the
additional factor $b^{j h_*}$, $h_*=\lfloor H/w_0\rfloor$.
The entry factor $2^{jh}$ in the integer **vector** of §4 becomes
$a^{jh}b^{j(h_*-h)}$. It still depends only on the label and
the column, and is integral. No factor is removed from the scalar
$q^{a'-\beta}$, where $a'$ is the expansion multi-index, so the
common two-adic divisibility argument is unchanged even for even $b$.
Undoing the new row factors subtracts at most $K\log b/w_0$ from
the right side of (11).

For the analytic estimate choose $C_x=4(1+|x|)$ and expand the
functions $f_{a'}$ on the circle of radius $C_xK$. On $|t|=1/2$,
$|jx+\log(1+t)|\le K|x|+\log 2<C_xK/2$,
so the same geometric decay in the coefficient index applies.
The term $4K/w_0$ in (12) becomes $C_xK/w_0$, and the term
$\log(8K)/w_*$ from the bound on the functions becomes
$\log(2C_x K)/w_*$. There are no changes to the signed errors
or to their order. Each additional cost is $o(t_0^2)$ by (8) for
fixed $a,b$. The contradiction therefore proves the same exception
theorem, with a possible dependence on $a,b$ only in how large $d$
must be. In particular, it permits any positive integer $D$ for each
such $d$.

## Uniform depths

Use the **same** multiplier $D=2(2^{2^{r+1}}-1)$ throughout the
packing at depth $r$. It is common to all the runs in all the gaps
of that count. It can change for a different $N$ or $r$.
With a sufficiently small fixed $\lambda>0$ put

~~~math
d=\left\lfloor \lambda L^{1/4}/l^{3/4}\right\rfloor,\qquad
P=\left\lceil N^{(1+\rho)/2}\right\rceil .
~~~

Then $m\log m=O(\sqrt{L l})$, $\log D=O(N^\rho)$ and each of
$U_d(1+\log D)$ and $d(2^r+\log_2 D)$ is at most $N^{\rho+o(1)}$,
uniformly over the indicated depths. Thus the two cutoffs in §5 hold.
Let $H_r$ be the hit count on $[P,N)$. The logarithmic lengths of
the hit units are at most $H_r/P$ in total. The $H_r+1$ possible
strings of misses cost at most $4(r+1)(H_r+1)/d$ for the small runs.
For all the large runs together (13) costs at most $C d^4(\log d)^3$.
There is no dependence of $C$ on the chosen depth or multiplier.
Consequently

~~~math
\frac{1-\rho}{2}L+o(1)=\log(N/P)
\le H_r/P+4(r+1)(H_r+1)/d+C d^4(\log d)^3.
~~~

Choose $\lambda$ so the last term is at most $(1-\rho)L/4$.
Since $P\ge d$ eventually and $r+1=O(L)$, the lower bound for
$H_r+1$ tends to infinity uniformly. Absorbing the one proves the
claim. This use of a single finite-scale bound avoids changing a
parameter inside an unspecified eventual assertion.

For either margin choose the first dyadic $2^r\ge1+\log_2(1/\epsilon)$.
In the polynomial case $r=O_A(l)$, and in the exponential case take
any $\delta<\rho<1$ and use $r=O_\delta(L)$. In both cases
$2^r\le N^\rho$ eventually. The height loss is less than
$\epsilon/4$. Thus for ln 2 the [literal head estimates](README.md#literal-heads)
also apply at the same starts when $N=3^j$. They are not used for
any other logarithm.

## A digit consequence

[Krisman, Corollary 1.4](https://hexagonmath.org/pdf/2612.00426v1#page=2)
already gives qualitative superlogarithmic digit growth for these
logarithms. The rate has a precedent in Darling's
[π theorem](https://hexagonmath.org/pdf/2612.03143v1#page=1).
The deduction below records a quantitative binary interval count
and its consequence for each transition direction.

At a fixed-level hit the first two binary digits of the fractional
part are 01 or 10, since the part lies strictly between $1/4$ and
$3/4$. Thus the lower bound counts actual changes of bit in the
fractional expansion, even for a negative logarithm using fractional
parts. Among **all** changes the two directions alternate. In
particular the occurrences of each of 01 and 10, and hence of each
individual digit, in the first $N$ bits are separately
$\gg_x L^{5/4}/l^{3/4}$, discarding at most one crossing of the
right endpoint. This says nothing about a prescribed ternary digit.
