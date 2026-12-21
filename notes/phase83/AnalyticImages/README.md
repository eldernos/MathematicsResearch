# Phase 83 B · Real analytic images of pattern sums

**One coordinate (Paper proof).** Take one [prefix path](../../phase82/Independence/README.md#62-a-perfect-family-of-independent-normal-subsums)
and sum the classes indexed by its finite prefixes to get $z$. Almost surely
in the experiment below, for a fixed real analytic $f$ on an open interval
containing $z$, nonconstant there, $f(z)+y$ is absolutely normal for
every $y\in C_0$. For instance $0<z<\ell=\ln 2<1$ since a prefix and
a nonprefix both occur. Take $\exp,\sin$ on the line and $\log,\sqrt{\cdot}$
on $(0,\infty)$. Their derivatives at $z$ are $e^z,\cos z,1/z,1/(2\sqrt z)$,
all positive. Thus just the regular test below, localized for the last two,
suffices. Its witness compares a prefix with a nonprefix. More generally, if
$f'(z)=0$, analyticity and nonconstancy give a first $k>1$ with
$f^{(k)}(z)\ne0$. The regular test on $f^{(k-1)}$ at translation zero
would make zero normal. Prelisting all derivatives makes this contradiction
valid even with $k$ and the path chosen after the draw.

The output shift $f(z)+y$ adds a known phase for fixed $y$. An input shift
$f(z+y)$ changes the derivative and possibly the domain. A fixed shift
can enter the dictionary beforehand. Section 6 gives a **separate** argument
for simultaneous shifts from $C_0$, always requiring $z+y$ in the domain.

## Experiment and statement for use in other packages

Use exactly [LS-29 §1](../../phase81/Partitions/README.md#1-definitions-and-quantifier-order).
Fix a countable real field $F$ containing $\ell$, a nonempty compact
$C\subset\mathbb R$ of upper box dimension zero and $C_0=C\cup\{0\}$.
For $r\ge1$ let $N=3^r$, and $H_r$ be the log of the minimum size of
an internal $3^{-4N}$-net of $C_0$. Then $H_r=o(N)$ by taking
external covers at half radius. Fix one nondecreasing positive integer
sequence $K=K_r$ satisfying

~~~math
K\to\infty,\qquad K\le r/4\ \text{eventually},\qquad
K(H_r+\log N+1)=o(N). \tag{S}
~~~

For existence take the floor of the tail infimum of
$\min(r/4,\sqrt{N/(H_r+\log N+1)})$, raised to at least one.
In shell $r$ split the $N$ odd slots $N,N+2,\ldots,3N-2$ into full
blocks of $w=\max(1,\lfloor K/3\rfloor)$ and $s_0=N\bmod w$
remaining slots. Independently in each full block assign labels
$0,\ldots,w-1$ by a uniform permutation. Use $0,\ldots,s_0-1$ in order
in the remainder, even if it fills the shell. Put $\lambda(1)=0$.
Every label eventually occurs in every full block. The same labeling
$\lambda$ is used throughout. For odd positive $m$ set

~~~math
a_m=\frac{2}{m3^m},\qquad W_i=\sum_{\lambda(m)=i}a_m,\qquad
X=\sum_i v_iW_i,\qquad V=\mathrm{span}_{\mathbb R}\{v_i-v_0:i\ge0\},
\qquad A=\ell v_0+V.
~~~

The log series at $\pm1/3$ give $\sum_m a_m=\ell$. Thus $X\in A$
by absolute convergence for bounded columns.

**Analytic theorem (B1–B4, Paper proof).** Prescribe before sampling any
countable list of pairs $(U,f)$ with $U\subseteq\mathbb R^d$ open,
$f:U\to\mathbb R$ real analytic, allowing varying finite $d$. On one
probability-one event the following holds simultaneously for all
integers $d,H\ge1$, all sequences of columns $v_i\in[-H,H]^d\cap\mathbb Z^d$,
all matching tests on the list and all $y\in C_0$. If $X\in U$ and $f$
is nonconstant on the connected component of $A\cap U$ containing $X$,
then some $D_{v_i-v_0}f(X)\ne0$ and **$f(X)+y$ is absolutely normal**.
All these choices, including the particular entry on the list, may follow
the draw. Absolute normality means uniform distribution of the fractional
parts of $b^n(f(X)+y)$ for each integer $b\ge2$, starting at $n=0$,
also for negative values. Base-$b$ intervals give the word frequencies.

The list may include specified local branches on rational boxes. In
particular, for each polynomial over $F$ in $(x,t)$, list on each rational
open box in $x$ the analytic solutions $t=g(x)$ with
$\partial_t P(x,g(x))\ne0$ throughout. There are only finitely many on
each box. At its center the roots are simple, and two branches through the
same simple root coincide locally by uniqueness (strict monotonicity in
$t$ nearby), hence throughout by the identity argument in §4. Any given
local simple analytic branch restricts to one of these on a smaller such
box around its point. **Interface for C.** This covers branches once
local analytic existence, simplicity and relative nonconstancy have been
established. It supplies no normality test for a constant branch.

This law satisfies $w_r^2=o(N)$ and has exactly the same blocks as
[LS-30](../../phase82/Independence/README.md) and
[LS-31](../../phase82/Nonlinear/README.md). With the same $F,C,K_r$
their rank and rational-image events can be intersected with ours.
There is no intersection across laws. Neither rank nor a theorem over
an uncountable coefficient field nor a slower schedule is an input.
See also the [prior law comparison](../../../reviews/phase82/ABC-combined-review.md)
and [regular-test audit](../../../reviews/phase82/B-review.md).

## 1. B1 · The global regular test (Paper proof)

Prescribe countably many globally $C^2$ functions $P:\mathbb R^d\to\mathbb R$.
For each fixed $P,d,H$, let $G,T$ bound the Euclidean gradient norm and
Hessian operator norm on $[-H\ell,H\ell]^d$. These bounds exist by
compactness and may depend on all three data. For fixed $P,d,H,b$,
integer $h\ne0$, labels $u,v$ and positive rational $\eta$, almost surely

~~~math
\frac1M\sum_{0\le n<M}e\big(hb^n(y+P(X))\big)\longrightarrow0,\qquad
e(t)=\exp(2\pi i t),
~~~

uniformly in $y\in C_0$ and in columns satisfying
$|\nabla P(X)\cdot(v_u-v_v)|\ge\eta$. All fixed choices share one
event. The proof reconstructs [LS-31 §§1–5](../../phase82/Nonlinear/README.md#1-the-law-and-the-regular-point-test-paper-proof).
The premise involves the future and will be used only as a pathwise implication.

### Cuts and deterministic errors

Put $\alpha=\log_3 b>1/2$. For $N\le x=\alpha n<3N$ use

~~~math
B_n=2\lfloor(x-r)/2\rfloor,\quad \theta_n=x-r-B_n\in[0,2),\quad
l_n=B_n-2K,\quad u_n=B_n+K.
~~~

Keep $l_n\ge N$ and $u_n<3N-2s_0$. Removed starts have
$x<N+r+2K+2$ or $x\ge3N-2s_0-K$, hence cost $O_b(r+K+w+1)$ in
every prefix. Work in late shells with $w>\max(u,v)$ and $K\ge3$.
The $K$ odd slots of $(l_n,B_n]$ start at slot $(l_n+1-N)/2$.
Rounding up to a multiple of $w$ skips at most $w-1$ slots.
Since $2w-1\le K$, a full block $J_n$ fits there. Its slots
$m=B_n-(2i+1)$ correspond to an integer interval $I_n\subset[0,K)$
of length $w$. Reveal entire blocks at their first slot, writing
$\mathcal F_t$ for the information through $t$. Thus $J_n$ is fresh
at $l_n$ and included by $u_n$.

Write $X_t=\sum_{m\le t}a_m v_{\lambda(m)}$ over odd slots,
$R=X_{N-1}$, $L=X_{l_n}$, $D=X_{u_n}-L$, $g=\nabla P(R)$,
$B=H\sqrt d$. On **every completion** all sums and segments used are
in the convex box. The integral along $L+tD$ gives

~~~math
P(X_{u_n})=P(L)+g\cdot D+E_n,\qquad
|E_n|\le T(\|L-R\|+\|D\|/2)\|D\|.
~~~

Indeed the gradient differs from $g$ by at most $T(\|L-R\|+t\|D\|)$.
The scalar tail after integer $t\ge0$ is at most $3^{-t}/(t+1)$ by
including the even terms. At $N-1$ this gives
$\max(\|L-R\|+\|D\|,\|X-R\|)\le3B3^{-N}/N$.
At the cuts use $3^{x-l_n}=N3^{\theta_n}9^K$ and
$3^{x-u_n}=N3^{\theta_n-K}$ to get

~~~math
b^n\|D\|\le9B9^K,\qquad
b^n|E_n|\le27TB^2\,3^{-N}9^K/N,\qquad
b^n|P(X)-P(X_{u_n})|\le9GB3^{-K}.
~~~

Multiply errors by $2\pi|h|$ for phases. Both tend to zero since
$9^K\le\sqrt N$ eventually. The projected slope moves by at most
$2BT\|X-R\|$, so the true gap implies a frozen gap at least $\eta/2$
eventually, uniformly. Keep the **exact** lower intercept $P(L)$.
Replacing it by $P(R)$ incurs an uncontrolled scaled error already for
$P(t)=t$ and the label-zero indicator near $x=2N$, where
$b^n(L-R)\ge3^x a_{N+2w-2}$.

### Moving blocks at real frequencies

Here is the compact-range calculation from
[LS-31 §3](../../phase82/Nonlinear/README.md#3-real-frequency-moving-blocks-b3-deterministic-paper-proof).
For fixed $0<\delta\le D_*$ and retained starts,

~~~math
M_n(\xi)=\frac1w\sum_{m\in J_n}e(\xi b^n a_m),\qquad
\sup_{\delta\le|\xi|\le D_*}\sum_n|M_n(\xi)|
\ll_{b,\delta,D_*}NK^{-1/8}.
~~~

Write $v'=x/N$, $t_n=3^{\theta_n}/v'$. Replacing $1/m$ by $1/x$
in the turns gives $6\xi9^i t_n$, since $3^{x-m}=3N3^{\theta_n}9^i$.
With $m,x\ge N$ the error in the mean is at most
$108\pi|\xi|(r+2K+2)\sum_{0\le i<K}9^i/(wN)$.
For any **fixed** integer interval $I\subset[0,K)$ let
$p(s)=\sum_{i\in I}e(6\cdot9^i s)$. Orthogonality gives unit-period
energy $|I|\le K$ and $|p'|\le12\pi(9^K-1)/8$. On any subinterval of
$[1/3,9]$, the integral of $|p(\xi t)|^2$ is at most
$(9+2/\delta)K$ by substitution, reversing negative dilations and
allowing two incomplete periods.

Put $Q=\lfloor\sqrt N\rfloor$. Bin the $Q+1$ fractional parts of
$j\alpha/2$, $0\le j\le Q$, into $Q$ equal bins. Two in one bin give
$1\le q\le Q$ and integer $a$ with $|q\alpha-2a|\le2/Q$. On
$n=z+qk$, $0\le z<q$, the $v'$ mesh has spacing $\Delta=\alpha q/N$.
Set $A'=(\alpha-2a/q)N/\alpha$, $c=2az/q-r$. Then
$\Delta(1+|A'|)\le(\alpha+4)/\sqrt N$ and
$c+A'v'=x-r-2ak$. On $1\le t\le3$ put
$S(t)=3^{((c+A't)\bmod 2)}/t$ using residues in $[0,2)$.
This interpolates $t_n$ at $v'$. There are at most $|A'|+2$ resets
(none for $A'=0$). Between them $1/3\le S\le9$ and
$S'/S=g_0=A'\log3-1/t$, with $g_0'\ge1/9$.

* If $|A'|\ge2$, then $|g_0|\ge|A'|/2$. Substitution bounds the
  integral of $|p(\xi S)|^2$ per piece by $6(9+2/\delta)K/|A'|$.
* Otherwise $|g_0|<K^{-1/2}$ occupies length at most $18K^{-1/2}$,
  charged at height $K^2$. The bounded number of remaining pieces
  have $|S'|\ge K^{-1/2}/3$. The total integral in either case is
  $O_\delta(K^{3/2})$.

The smooth derivative of the integrand is
$O(|\xi|K9^K(1+|A'|))$. Allow $2K^2$ variation per reset, including
sample hits. The difference between integral and $\Delta$ times
the sample sum is bounded by $\Delta$ times total variation plus
$3\Delta K^2$ for the end gaps and last sample, by oscillation between
successive points (an empty mesh costs at most $\Delta K^2$).
Thus the error is $O_{b,\delta}(|\xi|K9^K/\sqrt N)$ since $K\le9^K$.
Summing over residues using $q/\Delta=N/\alpha$ yields

~~~math
\sum_{N\le\alpha n<3N}|p(\xi t_n)|^2
\ll_{b,\delta}N(K^{3/2}+|\xi|K9^K/\sqrt N).
~~~

Round both half-open endpoints of $I_n$ down to
$\lfloor jK/J\rfloor$, $0\le j\le J$, changing at most
$2\lceil K/J\rceil$ terms. Bound the squared maximum by the sum of
squares over at most $(J+1)^2$ fixed intervals, including empty ones.
Cauchy–Schwarz over at most $4N+1$ starts and $w\ge K/5$ give

~~~math
\frac1N\sum_n|M_n(\xi)|\ll_{b,\delta}
\frac{|\xi|(r+2K+2)9^K}{wN}+\frac1J+\frac1K+
(J+1)\left(K^{-1/4}+\sqrt{\frac{|\xi|9^K}{K\sqrt N}}\right).
~~~

Take $J=\lceil K^{1/8}\rceil$. Under (S) the first term is
$O_{D_*}(r/\sqrt N)$ and the claimed bound follows. The supremum
is **outside** the sum. A new real frequency at every start would
invalidate this application.

### Exposure and the conditional mean

Fix a deterministic restriction of the columns to $[0,w)$ and a net
point $y'$. Every label through this shell is below $w$ by monotonicity,
even for an early oversized width. Define

~~~math
Z_n=e(hb^n(y'+P(X_{u_n}))),\qquad
A_n=\mathbb E(Z_n\mid\mathcal F_{l_n}).
~~~

Use the finite average over fresh permutations as the version on every
past. Substitution of $P(L)+g\cdot D$ in that average costs at most
$54\pi|h|TB^2 3^{-N}9^K/N$, regardless of the true gap. The resulting
phase factors over independent blocks. Slots in blocks straddling the
lower cut join the known phase. A fresh block cut by $u_n$ contributes
a mean of modulus at most one. The complete $J_n$ has turns
$hb^n a_m g\cdot v_{\lambda(m)}$.

On a past with frozen gap at least $\eta/2$, take a most frequent
column $c$ with lexicographic tie breaking, of multiplicity
$f_0\ge w/(2H+1)^d$. By the triangle inequality the first passing
$i_*$ among $u,v$ has $|g\cdot(v_{i_*}-c)|\ge\eta/4$.
Merely differing from $c$ could give zero projection. These choices
use only the restriction and $R$, known at the shell start.

Expose positions in $J_n$ of all labels except the copies of $c$ and
$i_*$. The $s=f_0+1$ remaining slots form a uniform subset $S$ since
each allows $(w-s)!$ exposed injections, each with $s!$ completions.
The exceptional position is then uniform in $S$. Using $c$ throughout
$S$ as baseline, the conditional mean is a unit times the average on
$S$ of $z_m=e(\xi b^n a_m)$ with $\xi=h g\cdot(v_{i_*}-c)$.
Average back over exposures. By Cauchy–Schwarz the squared modulus
of the block mean is bounded by

~~~math
\mathbb E_S\left|\frac1s\sum_{m\in S}z_m\right|^2
=|M_n(\xi)|^2+\frac{w-s}{s(w-1)}(1-|M_n(\xi)|^2)
\le |M_n(\xi)|^2+1/s .
~~~

The diagonal and ordered distinct inclusion probabilities are $s/w$
and $s(s-1)/(w(w-1))$, also valid for $s=w$. This estimate need not
hold for any specified exposure. The modulus loss is at most
$(2H+1)^{d/2}/\sqrt w$.

On any passing path the shell uses a single $g$. Even bounding by the
maximum over all $a\in[-2H,2H]^d\cap\mathbb Z^d$ with
$|g\cdot a|\ge\eta/4$ costs at most $(4H+1)^d$ sums, each at one
frequency $h g\cdot a$ with magnitude in
$[|h|\eta/4,2|h|BG]$. The real-frequency estimate applies uniformly
to this list. Together with the sampling and Taylor losses it gives
$\sum_{\rm retained}|A_n|=o(N)$ uniformly on the stated stratum.

### Concentration before choosing columns

For **every** deterministic restriction, use the actual $Z_n-A_n$,
bounded by 2, measurable at $\mathcal F_{u_n}$ and centered at
$\mathcal F_{l_n}$. Along progressions of step $8K$ we have
$B_{n+8K}-B_n\ge8K\alpha-2\ge3K$ eventually, hence
$u_n\le l_{n+8K}$. The tower property makes partial sums martingales
at successive upper fields, starting at zero at the first lower field.
A retained shell prefix with modulus above $\varepsilon N$ forces
one progression prefix and one signed real or imaginary component
above $\varepsilon N/(8\sqrt2 K)$. There are at most
$(4N+1)/(8K)+1\le N/K$ terms per progression eventually.

**External input.** [Zhao, MIT 18.226, Theorem 9.2.8, PDF p. 4](https://ocw.mit.edu/courses/18-226-probabilistic-methods-in-combinatorics-fall-2022/mit18_226_f22_lec18-23.pdf#page=4)
gives the one-sided tail $\exp(-t^2/(2\sum c_i^2))$ with absolute
increment bounds $c_i=2$. Each nonempty progression prefix has a
unique last observation. Union over endpoints, four components,
net points and $(2H+1)^{dw}$ restrictions gives failure probability at most

~~~math
4(4N+1)\exp\left(H_r+dw\log(2H+1)-\frac{\varepsilon^2N}{1024K}\right).
~~~

No gap test, slope net or conditioning on a future event enters.
By (S) and $Kw=O(r^2)$ this is eventually at most
$\exp(-\varepsilon^2N/(2048K))$, summable in $r$. The tail union
therefore has probability tending to zero. Intersect over the countable
family, integer data, rational $\varepsilon>0$ and, harmlessly, labels
and rational thresholds.

Now substitute the restriction of **any** realized pattern into the
simultaneous inequalities. For $|y-y'|\le3^{-4N}$ the full phase differs
from $Z_n$ by at most $2\pi|h|(3^{-N}+9GB3^{-K})$ since $b^n<3^{3N}$.
The full sum over any late shell prefix on the stratum has modulus at most

~~~math
O_b(r+K+w+1)+(4N+1)2\pi|h|(3^{-N}+9GB3^{-K})
+\varepsilon N+\sum_{\rm retained}|A_n|.
~~~

This is uniformly $o(N)$ by arbitrary rational $\varepsilon$. For
$3^j\le\alpha M<3^{j+1}$, complete shells and the final partial one
have total scale $\sum_{r\le j}3^r\le3\alpha M/2$. The fixed initial
length costs $O(1)$, proving B1. The only polynomial-specific estimates
before descent in LS-31 were optional formulas for $G,T$.
Finite column counts, real dilations and unconditional concentration
do not require polynomial coefficients.

**External input.** We use the [Weyl criterion, Kuipers and Niederreiter,
Ch. 1 §6, Theorem 6.2, (6.2), p. 48](https://math.rice.edu/~michael/teaching/426_Spr14/Kuipers_Nied_UD.pdf#page=64)
in every finite dimension, including one. A sequence modulo one is
uniformly distributed exactly when every nonzero integer character
has mean tending to zero. Starting at zero changes no limit. This
converts B1 into absolute normality for each regular point.

## 2. B2 · Localizing a test (Paper proof)

For each specified open $U$ take all bounded open rational boxes
$B_{\rm in}\Subset B_{\rm out}\Subset U$ (each closure compact in
the next open set). They cover $U$ by inner boxes. In each coordinate
choose rational $a<b<c<d$ strictly in the outer interval with $[b,c]$
containing the closed inner interval in its interior. Put
$\rho(t)=e^{-1/t}$ for $t>0$, zero otherwise, and
$\sigma(t)=\rho(t)/(\rho(t)+\rho(1-t))$. Every positive-side derivative
of $\rho$ is a polynomial in $1/t$ times $e^{-1/t}$, tending to zero
at zero, so the step is smooth with positive denominator. Multiply

~~~math
\sigma\left(\frac{x_j-a}{b-a}\right)
\sigma\left(\frac{d-x_j}{d-c}\right)
~~~

over coordinates with their own endpoints. The product $\chi$ is
one near the closed inner box and supported in a compact subset of
the outer box. Define $P=\chi f$ inside the outer box and **zero by
definition** outside. This is globally $C^2$ for local $C^2$ tests
and smooth for analytic ones. For example the gradient bound is at most
$\|f\|_\infty\|\nabla\chi\|_\infty+\|\nabla f\|_\infty$, and the
Hessian bound at most
$\|f\|_\infty\|\nabla^2\chi\|_\infty+2\|\nabla f\|_\infty\|\nabla\chi\|_\infty+\|\nabla^2 f\|_\infty$
using suprema on the closed outer box. At $X$ in the inner box the
value and all available derivatives agree. Other completions and partial
sums may leave $U$ or even $A$. B1 always evaluates the global extension.
We choose the box after applying B1 simultaneously to all such extensions,
without conditioning on membership in a box.

## 3. B3 · Which derivatives to list (Paper proof)

Let $p=\ell v_0$, $s=\dim V$. For $s=0$ the restriction is constant.
Otherwise select a basis $d_j=v_{i_j}-v_0$ of $V$ and write
$D=[d_1,\ldots,d_s]$. A nonsingular row minor gives a rational left
inverse $L_0$ by projecting to those rows and inverting. The chart
$\phi(t)=p+Dt$ has inverse $L_0(x-p)$ on $A$. Thus even all possible
charts are specified by finite integer data with the same $\ell$.
For functions given only in chart coordinates on an open set $O$, one
can include the ambient lifts $x\mapsto g(L_0(x-p))$ on the open
preimages of $O$ for all these charts.

Before sampling include all desired finite expressions (§6), then
for each analytic entry all finite iterated directional derivatives
in rational directions, including the empty word. This remains
countable. Localize **each** derivative as in §2 and take B1 once.
For a multi-index $\beta$ the chain rule with constant directions gives

~~~math
\partial^\beta(f\circ\phi)(t)
=(D_{d_1}^{\beta_1}\cdots D_{d_s}^{\beta_s} f)(\phi(t)).
~~~

This includes mixed partials, independently of the eventual basis.
For example on $A=\{x_1=x_2\}$ the ambient function
$(x_1-x_2)^2$ and both first partials vanish there. Even $x_1-x_2$
has a nonzero gradient with zero tangent projection. Conversely
$x_1+(x_1-x_2)^2$ varies there despite its second-coordinate partial
vanishing throughout the slice. Only tangent derivatives decide the test.

## 4. B4 · Excluding critical points by descent (Paper proof)

Work pathwise on the event already constructed. Put $t_*=L_0(X-p)$
and $q=f\circ\phi$ on $\phi^{-1}(U)$. If all positive-order derivatives
vanish at $t_*$, the convergent series gives $q=q(t_*)$ nearby. Within
the component the set where the entire jet of $q-q(t_*)$ is zero
is relatively closed by continuity and open by power series expansion.
Thus $q$ is constant throughout that component. The same reasoning
for a zero of infinite order gives the zero identity precisely on its
component, without extending through a missing boundary.

For a nonconstant restriction choose the least positive order $k$
with some $\partial^\beta q(t_*)\ne0$, $|\beta|=k$. Pick $j$ with
$\beta_j>0$. If $k>1$, the ambient derivative $P_*$ from §3 for
$\beta-e_j$ has

~~~math
P_*(X)=0,\qquad D_{v_{i_j}-v_0}P_*(X)=\partial^\beta q(t_*)\ne0 .
~~~

Minimality applies since $k-1$ is positive. Take a rational threshold
strictly below the magnitude and a prelisted box around $X$. B1 for
the localized predecessor with $y=0,b=2,h=1$ forces a zero limit,
yet every term is one. This uses **only the regular theorem**.
Consequently $k=1$, and B1 for the original localized test yields
the assertion for all output translations. The mixed derivative of $t_1t_2$ at the origin illustrates why checking pure powers of individual basis directions alone cannot locate the least nonzero derivative order (all pure powers vanish at the origin, though $\partial_1(t_1t_2)=t_2$ is itself regular; for $t_1t_2t_3$, every regular predecessor is mixed).

## 5. B5 · Scope controls (Paper proof)

* The smooth function $\rho(t-1)$ from §2 is nonconstant on the
  connected line but zero at every path sum, with all derivatives
  zero there. Even requiring a nonconstant smooth **germ** does
  not suffice in general. Let $K$ be the compact set of all subsums
  of the odd series (binary sequences, continuous map by uniform tails).
  It has empty interior since the first $n$ choices cover it by $2^n$
  intervals of length at most $3^{-2n}/(2n+1)$. Enumerate rational
  intervals with closure in its complement and place a nonnegative
  smooth bump positive on each interval and zero outside its closure,
  using $\rho(t-a)\rho(b-t)$. Scale bump $j\ge1$ by
  $2^{-j}/(1+\max_{0\le i\le j}\|D^i{\rm bump}_j\|_\infty)$.
  Uniform convergence in every derivative gives a fixed smooth sum
  flat throughout $K$ but positive off $K$. Every path sum lies in
  $K$ and has a nonconstant germ with value zero.
* On $(-2,-1)\cup(0,1)$ take $t$ on the first interval and zero
  on the second. It is analytic and globally nonconstant there,
  yet zero at all path sums. For a slice-specific example use
  $f(x_1,x_2)=x_1+x_2-\ell$ on complementary coordinates.
  It vanishes identically on their line. The unshifted sum of those
  coordinates is $\ell$, whose normality remains open.
* For any realized path value $z$, the function $t\mapsto t-z$
  is entire, regular and zero at $z$. Hence no outcome works for
  **all** analytic tests, or for an adaptively specified dictionary.
  Choosing $y=-z$ from an adaptive background has the same defect.
* Values at poles and outside open domains are excluded. A prescribed
  denominator can be tested separately by §7. A removable extension
  must be specified as a test. The positive square root at zero has
  no analytic neighborhood there. No uniformity toward a boundary,
  over bases, or over all witnesses is asserted. At each finite horizon
  an arbitrarily late singleton label gives an arbitrarily small sum
  and Weyl mean near one at $y=0,b=2,h=1$.

## 6. B6 · Compositions, translations and joint tests (Paper proof)

**Finite expressions.** Add projections, constants from $F$ and the
usual arithmetic operations to the prescribed dictionary. Allow finite
tuples, coordinate substitutions, and composition. For inner maps
$g_i:U_i\to\mathbb R$ and outer $f:O\to\mathbb R$ the domain is

~~~math
\{x\in\bigcap_i U_i:(g_1(x),\ldots,g_m(x))\in O\}.
~~~

It is open by continuity. Substituting convergent power series on a
sufficiently small neighborhood proves analyticity (shrink until the
absolute sums of the inner increments fit inside a polydisc of absolute
convergence of the outer series). Finite expression trees on a countable
alphabet are countable. Include them before §3. Division requires a
nonzero denominator, logarithm and positive square root a positive
argument. Test the **final expression** on its own relative component.
For example $\log(\exp z)=z$ passes, while $\exp(\log z)-z$ is
identically zero on the positive domain. No claim follows by applying
a function to an arbitrary normal input.

**Joint test.** For a finite list $f_1,\ldots,f_m$ defined at $X$ use
the common domain and the component of its intersection with $A$
containing $X$. If every $a\in\mathbb Z^m\setminus\{0\}$ gives a
nonconstant $\sum a_j f_j$ there, the vector $b^n(f_j(X))_{j=1}^m$
is uniformly distributed modulo one for every integer $b\ge2$.
Indeed each such scalar expression is prelisted and kills that
character at $h=1,y=0$. Apply the criterion in §1. In any fixed base
the exact remaining condition when some rows are constant is normality
of each such scalar value, since all integer multiples of the row
also occur.

For $z$ as above, a constant $at+be^t+c\sin t$ on an interval would
be constant on the line by §4. Its second derivative is
$be^t-c\sin t$, forcing $b=0$ at zero, then $c=a=0$. So
$(z,e^z,\sin z)$ passes. Both $\sin^2 z$ and $\cos^2 z$ separately
pass, yet their sum is 1 and the character $(1,1)$ is always one.
Even joint uniformity allows algebraic dependence, as $(z,z^2)$ shows.

**Separate product-net extension under (S).** For a fixed countable
list of analytic templates $f(x,t)$ on open subsets of
$\mathbb R^{d+j}$ one may take **all** $t\in C_0^j$ after the draw.
Use the component through $X$ of $A\cap\{x:(x,t)\in U\}$ and test
nonconstancy in $x$ there. To prove this, form the same derivative
dictionary in the spatial directions $(a,0)$ and localize on rational
boxes in the full product space. For each global extension take
$G,T$ in the spatial variables and a gradient bound $G_t$ in the
parameters on the product of the spatial box with $[-M_C,M_C]^j$,
where $M_C=\max_{c\in C_0}|c|$. At fixed $t$ the cuts, Taylor bounds,
moving blocks and exposure in §1 hold unchanged, uniformly with these
bounds. For concentration take a product net for $(t,y)$, changing
$H_r$ to $(j+1)H_r$, still affordable for each fixed $j$ by (S).
The truncated phase at $(t,y)$ differs from that at its net point by
at most $2\pi|h|(1+\sqrt j G_t)3^{-N}$ on **all** completions, hence
so does its conditional mean by finite averaging. Thus centered sums
transfer with at most twice this cost per term. Apply the frozen gap
and conditional-mean estimate at the actual parameter. No net point
needs a gap or domain test. Sections 2–4 now apply pathwise for each
parameter with $y=0$ available separately for descent. This proof
does not use a result about adjoining background coefficients.

In particular take $f(x,t)=g(x+t)$ on the open preimage of the
domain of $g$. This proves the input-shift assertion, even with an
additional output shift. For a joint output shift $y\in C_0^m$ take
the templates $\sum a_j(f_j(x)+t_j)$, since $\sum a_j y_j$
itself need not lie in $C_0$. These are separate deductions by
product nets, with no unrestricted real parameters.

## 7. Absence of accidental analytic identities (Paper proof)

For each prelisted scalar relation $G$ defined at $X$ we have
$G(X)=0$ **if and only if** $G$ vanishes identically on the component
of $A\cap\mathrm{dom}(G)$ through $X$. A constant restriction gives
the assertion directly. A nonconstant restriction makes $G(X)$ normal
at translation zero. Thus an equality of prelisted expressions can be
tested by listing their difference. For distinct prefix paths, some
common level has distinct prefixes and a spare string, giving columns
$e_1,\ldots,e_d,0$. Here $A=\mathbb R^d$ so identities are ordinary
local functional identities.

For an explicit list use all finite expressions over $F$ in §6 with
$\exp,\sin,\cos,\log,\sqrt{\cdot}$, including every polynomial in their
outputs. The true identity $\sin^2 t+\cos^2 t-1=0$ survives. In contrast,
**$z,e^z,\sin z$ are algebraically independent over $F$**. This requires
a functional independence proof. Write a nonzero polynomial as
$\sum_{j,k}p_{jk}(t)Y^j Z^k$. After $Y=e^t$ and
$Z=(e^{it}-e^{-it})/(2i)$, collect terms as
$\sum_\lambda q_\lambda(t)e^{\lambda t}$ with distinct complex exponents
$\lambda=j+im$. For any occupied $j$, the largest occupied $k$ there
gives coefficient $p_{jk}(t)/(2i)^k\ne0$ at $j+ik$. Such a sum cannot
vanish on an interval. Fix a nonzero coefficient at $\lambda$ and apply
the product of $(d/dt-\mu)^{1+\deg q_\mu}$ over other occupied exponents.
Those terms disappear. On the selected polynomial each factor acts,
after removing $e^{\lambda t}$, by powers of $d/dt+\lambda-\mu$,
preserving degree and nonvanishing. This contradicts vanishing.
The listed relations therefore give no polynomial relation at the path
sum. This says nothing about substituting a prescribed classical constant.

## 8. Evidence and replay

All new infinite statements above are **Paper proof**. The two external
inputs are identified in §1. The result is existential, with no
algorithm for finding a good partition or uniform convergence rate.
Cross-model review is not independent human peer review. No benchmark
status changes. **Open here** are formal verification of the full
argument and extension beyond (S). The first quantitative gap for a
different schedule is summability of the restriction and net bound in
§1. A direct next check is independent reconstruction of the real
frequency sum with resets and of the derivative dictionary for local
branches.

**Finite certificate.** [checker.py](checker.py) contains all fixtures.
It checks the LS-31 reciprocal Hermite patch, a rational quintic
$C^2$ step with zero first and second endpoint derivatives as a finite
model for §2, product cutoffs, frozen Taylor estimates, mixed tangent
derivatives in two bases, truncated elementary series and negative
controls. In shell 3 with early width 4 it varies one complete block
over 24 permutations, using the finite sum through slot 79 as the
tail target. The scaled deterministic estimates hold even though
this shell precedes the eventual width bound. The quintic is sufficient
for B1. It is distinct from the
smooth step used in §2. The flat-function test uses its derivative
recurrence and the zero branch. No finite jet proves infinite flatness
or a functional identity. No finite run establishes any limiting digit
law. From this directory compare with [expected_output.txt](expected_output.txt)
on Hail using

~~~sh
python3 -I -B checker.py > plain
python3 -I -B -O checker.py > optimized
cmp plain expected_output.txt
cmp optimized expected_output.txt
sha256sum plain optimized
~~~

Hail (Python 3.14.4) produced the same LF output in both modes,
SHA-256 `561f94927671fb71456d9ea5e5d1dd9a562437beaf56600ae021cc718ca8830c`.
