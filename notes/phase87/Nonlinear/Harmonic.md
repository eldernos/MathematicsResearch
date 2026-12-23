# Harmonic variables in rational functions and a limit of score approximation

**Paper proofs, G4.** At base commit `90e2b497e79f985eae9718085112eb0fa12d9626`
the [harmonic theorem](../../phase86/Endpoints/Harmonic.md) treats the two
harmonic variables linearly. Its deterministic algorithm **Harmonic86**
already scores much more. On that very stream the harmonic variables can
occur jointly in arbitrary rational functions with ordinary variables, subject
to the restrictions below. This settles polynomial D86-H there and on a
single event of probability one. On **EqualRate86** even the single harmonic
coordinate remains open. Sections 4–6 prove a quantitative obstruction to
transferring the old scores, including their nonlinear tests of growing length.
Cross-model review is not independent human peer review.

## 1. Joint theorem

Use the [cube-root schedule](../../phase86/Mixed/Interface.md). Slot 1 has
label 0. In shell $r\ge1$ put $N=3^r$, $K=\max(3,\lfloor r^{1/3}\rfloor)$,
$w=\lfloor K/3\rfloor$, $t=N\bmod w$. Take the odd slots from $N$ through
$3N-2$ in order. Each complete block of $w$ gets a permutation of the
labels below $w$ in slot order, revealed at its first slot. The last $t$
get $0,\ldots,t-1$. The random law uses independent uniform permutations.
The two algorithms use their own minimizing choices.

Write $H_m=\sum_{i=1}^m1/i$, $e(y)=\exp(2\pi i y)$. For $j=1,2$ adjoin
the two sources with weights

~~~math
2^{-m}G_j(m),\qquad
G_j(m)=\frac{H_m^j}{m}+\frac{H_{m+1}^j}{2(m+1)}.
~~~

One label owns both terms. Denote the sum with multiplier
$1_{\lambda(m)\in S}$ by $U_j(S)$. Use the ordinary sources of
[Mixed §2](../../phase86/Mixed/README.md#2-the-theorem-and-the-exact-affine-restriction).
These pay $q^{-m}R(m)$ on one residue of $(m-1)/2$ modulo a positive
integer, for an integer $q\ge2$. Use $p$ for the common refined period,
with $p=1$ if there are no ordinary inputs.
Here $R$ is a strictly proper rational function over the rationals without
poles on its support, or $A_s(m)=m^{-s}+(m+1)^{-s}/2$.

* On [Harmonic86](../../phase86/Endpoints/Harmonic.md#4-a-separate-deterministic-selector)
  allow positive rational packet orders, **requiring $s\ge1$ at radix two**
  in this joint theorem. Use the field $F$ generated over the rationals by
  **all** ordinary algorithmic totals, even those with smaller orders.
  Without the two new variables the entire Mixed theorem still applies.
* On the random law allow all positive rational orders and any prescribed
  countable set of positive real orders, without the dyadic lower bound.
  Fix a countable real field $F$ containing the totals before sampling.

The harmonic totals are available as coefficients on both histories.
Writing $L,D,T$ for the full dyadic packets of orders 1, 2, 3,
[the endpoint identities](../../phase86/Endpoints/README.md) give
$D+L^2/2$ and $T+LD+L^3/3$ respectively. There is no periodic mask on
the harmonic sources in the deterministic theorem.

Take any finite list, with bounded integer label patterns of any finite
dimensions, followed by any $F$-affine map. Equivalently allow finite
alphabets of columns over $F$, using indicators. Refine **ordinary** periods
and combine ordinary weights by rational elimination as in Mixed §2, giving
distinct orders $s$ on each radix and residue with
$R(m)=c m^{-s}+O(m^{-s-1})$, $c\ne0$. Keep a single global factor per
harmonic degree, combining repeated uses. For each resulting source $i$
write $a_i(m)$ for its weight, $S_i$ for its total, $v_{i,k}$ for its label
columns and $V_i$ for the real span of $v_{i,k}-v_{i,0}$. With translation $d_0$
the point and the domain for testing identities are

~~~math
X=d_0+\sum_i\sum_m a_i(m)v_{i,\lambda(m)},\qquad
\mathcal A=d_0+\sum_i(S_i v_{i,0}+V_i).
~~~

The same description before the final affine map is a product. There
is no additional linear collision on a residue. In order of decreasing
size at radix two one has the powers with $s<1$ if allowed, then
$G_2,G_1$, then powers with $s\ge1$. Indeed
$G_j(m)\sim (3/2)(\log m)^j/m$. On a residue the first nonzero term dominates.
In particular one must keep the **same** harmonic column across residues.

**Conclusion.** The only polynomial identities over $F$ at $X$ are those
on $\mathcal A$. For every finite tuple of rational functions over $F$
whose denominators restrict to nonzero polynomials, and every integer
character giving a nonconstant restriction $f$, one has for each integer
$b\ge2$

~~~math
\lim_{J\to\infty}J^{-1}\sum_{n<J,\ n\ge0}e(b^nf(X))=0.
~~~

Test each division for nested expressions. All choices are simultaneous,
including label sets chosen after sampling on the one random event.
By the character criterion, joint absolute normality follows when every
nonzero character qualifies. In general the remaining constant characters
require normality of their actual constant values in the base in question,
since all their multiples must cancel too.

For any nonempty proper $S$, the five inputs
$L(S),D(S),T(S),U_1(S),U_2(S)$ have full product space, since each has a
column difference one. They are algebraically independent over $F$.
For example, with $x=L(S),y=U_1(S),z=U_2(S)$ append
$xy+y^2$ and $1/(1+xz)$ to the
[seven endpoint coordinates](../../phase86/Endpoints/Harmonic.md).
Writing $\ell_i=L(S_i)$, $d_i=D(S_i)$ and $t_i=T(S_i)$, the first five are

~~~math
\ell_1,\quad 12d_2+6\ell_2^2,\quad
\frac87(t_3+\ell_3d_3+\ell_3^3/3),\quad
12d_4+6L\ell_4,\quad \frac87(t_5+Ld_5+L^2\ell_5/3).
~~~

The next two are $12U_1(S_6)$ and $(8/7)U_2(S_7)$. All sets may be
arbitrary nonempty proper sets, with repetitions allowed.
To test a constant character, vary the $U_2$ factor in a direction moving
$z$, fixing $x\ne0$. The reciprocal has a pole while the other terms
are polynomial, so its coefficient must vanish. Vary $y$ in its own factor.
Only the new polynomial has a quadratic term there. The old seven are
independent modulo constants by the successive motions in $U_2,U_1$,
then the cubic and quadratic terms in $L$, then $T,D,L$ of the cited
proof. This gives nine jointly absolutely normal numbers. There is no
finite maximum, since one may instead append any finite list of distinct
powers $y^k$, $k\ge2$, by descending degree. Repeating the shared $L(S)$
gives a zero row. Complementary sums can recover an unchanged total,
whose digits receive no new estimate here.

## 2. The clocks and the tests actually scored

Work in separate source coordinates before the affine map. Choose basis
matrices $E_i$ from column differences and left inverses $B_i$ over $F$
by minors. If $Z_i$ is the full vector sum for source $i$, its free
coordinates are $B_i(Z_i-S_iv_{i,0})$. This formula also defines the lift
at partial inputs. Rank zero contributes no variable. Order the sources by
increasing radix, then by decreasing size as above, tying ordinary residues
of the same order. Remove all inessential earlier variables **as identities**
before lifting. All substitutions use finitely many actual coefficients.

First consider a total $C^2$ template with a derivative nonzero along one
basis difference at its first scale, evaluated at the actual point. Use
polynomials or $P g_a(Q)$ with the [Mixed §6 splice](../../phase86/Mixed/README.md#6-nonlinear-descent-and-controls),
equal to $P/Q$ on $|Q|\ge a$, where $a=2^{-j}$ for an integer $j\ge0$.
The inner formula for $g_a$ is $(3z-3z^3+z^5)/a$, $z=Q/a$.
Choose the scale and a positive separation pathwise after simultaneous
centering.

If all harmonic inputs have disappeared, use Mixed §§3–6. If the first
scale is ordinary dyadic $s<1$ and harmonic inputs remain, this case is
random only. Use the ordinary clock of Mixed §3. At the lower cut $l$
each harmonic increment or subset thereof costs at most
$O(2^{2MK}N^{s-1}(1+\log N)^2)=o(1)$ after scaling, by geometric
summation. At the upper cut replace $2MK$ by $-MK$. The harmonic heads
stay in the true phase and the frozen gradient. The ordinary leading
residue proof is unchanged. In particular the mean bound retains the
factor $(1-1/p)^M$ for common period $p$, with fixed $M$ before taking
limits. On Harmonic86 bit 1 does **not** supply this earlier order's
clock. With its harmonic cut even the upper tail bound for $s<1$ would
contain $2^{-MK}N^{1-s}/H_N^j$, which grows. Bit 0 lacks harmonic inputs.

Otherwise the first scale is $G_d$ with $d=2$ or $1$. For each fixed
integer $M\ge1$ set $W=MK$, $R=H_N$, $\alpha=\log_2 b$, $x=\alpha n$,
$N\le x<3N$. Use exactly

~~~math
h=\lfloor\log_2(N/R^d)\rfloor,\quad B=2\lfloor(x-h)/2\rfloor,\quad
\theta=x-h-B,\quad l=B-2W,\quad u=B+W.
~~~

Retain $l\ge N$, $u<3N-2t$. There are $O_b(|h|+W+t+1)=o(N)$ edge losses.
The $W$ odd slots in $(l,B]$ contain at least $M$ fresh blocks after
skipping at most $w-1$ slots. Heads $Z_y$ include all pairs starting
at odd $m\le y$, including the second term even if $m=y$. A block
straddling $l$ is known through its first slot. Its later terms still
enter the increment. For $N-1\le y\le3N$ the entire tail in norm is
$O(2^{-y}R^d/N)$, using $H_{y+k}\le R+O(1)+k$ and geometric decay.
Larger radices are exponentially smaller, even at smaller orders.

Use the full $b^n f(Z_l)$ and add
$b^n\nabla f(Z_{N-1})\cdot(Z_u-Z_l)$. The upper tail costs $O(2^{-W})$.
Integration of the gradient on the segment, with bounded second derivatives
on a compact box, costs $O(2^{2W-N}R^d/N)=o(1)$ in turns. All bounds hold
uniformly in completions. Discard in the increment larger radices and
dyadic orders $s>1$ at cost $o(1)$, since $2^{2W}N^{1-s}=o(1)$ for each.
For ordinary order one on each residue keep $c/m$ with scaled total error
$O(2^{2W}/N)$. Thus the only change from the
[linear harmonic calculation](../../phase86/Endpoints/Harmonic.md#2-freeze-the-whole-polynomial-in-the-harmonic-number)
is that **all** coefficients are frozen derivatives, and the constant
coefficient may vary by residue.

Choose a modal combined label type below $w$ using every input. It occurs
at least $w/D_0$ times for fixed alphabet size $D_0$. Of the two fixed
labels witnessing the top derivative difference, choose one differing
from the mode by at least half their frozen gap. Both are eventually
available. By convergence of the shell head this gives a uniformly
separated top coefficient $a_d$, the same on every residue. The other
coefficients are bounded. Put $v=x/N$, $\beta=2^hR^d/N$.
For $m=B-1-2i$ in $(l,B]$ on residue $\rho$, the witness-minus-mode
turns have the form

~~~math
2^{1+2i}\frac32 a_d\,T_\rho(v)
+O\left(2^{1+2i}\frac{1+|h|+W}{N}\right),\qquad
T_\rho(v)=\frac{\beta 2^\theta}{v}
\frac{P_\rho(R+\log v)}{a_d R^d}.
~~~

Here $P_\rho(z)=\sum_{j=1}^d a_jz^j+a_{0,\rho}$ uses the harmonic
derivative differences and $2/3$ times the sum of the ordinary order-one
differences weighted by their leading coefficients for its constant term.
Indeed $0\le\log(m/N)-(H_m-R)\le1/N$ by integral comparison,
and both $m,m+1$ differ from $x$ by $O(1+|h|+W)$. This also proves the
formula for opposite signs. The absolute errors sum to $o(1)$.
Replacing the polynomial ratio by one prematurely could cost
$O(2^{2W}/R)$, which does not give smallness.

For precision, the ratio is $1+O(1/R)$ in $C^2[1,3]$, uniformly in the
finitely many residues and separated bounded coefficients. The
[harmonic mesh proof](../../phase86/Endpoints/Harmonic.md#3-the-mesh-sampling-and-simultaneous-quantifiers)
therefore applies to each residue. On a progression with spacing $\Delta$
in $v$ and $\theta$ affine of slope $A$ modulo two it uses
$\Delta(1+|A|)=O_b(N^{-1/2})$. The logarithmic derivative of $T_\rho$
is $A\log2-1/v+O(1/R)$, with derivative at least $1/18$ between resets.
For bounded $A$ the strip of absolute logarithmic derivative at most
$W^{-1/2}$ has length at most $36W^{-1/2}$, since that derivative
extends across resets. For large $|A|$ substitution costs $O(1/|A|)$
per piece. These estimates include the stationary case.
For each fixed interval of reverse indices filtered modulo $p$,
orthogonality of the distinct integer frequencies $2^{1+2i}$ still
bounds the period integral of the squared exponential sum by $W$.
The variation and lattice errors only decrease in their termwise bounds.
Thus the fixed square sums to $O(NW^{3/2})$ as there. Round both interval
ends on the same $\lceil W^{1/8}\rceil$ grid, allowing all $p$ shifts of
the filter $i\equiv B/2-1-\rho\bmod p$. Cauchy–Schwarz and summing over
the fixed residues give $O(W^{-1/8})+o(1)$ for the mean modulus of the
first fresh block sum divided by $w$.

Expose all positions there except the witness and modal copies. Their
uniform subset of size $s'\ge w/D_0$ has sample mean with second moment
$|\mu|^2+(w-s')(1-|\mu|^2)/(s'(w-1))$ for population mean $\mu$ of the
unit phases, by counting ordered pairs. Hence averaging the witness
costs at most $|\mu|+\sqrt{D_0/w}$. The other block factors have modulus
at most one. With $\mathcal F_y$ the history through $y$, this proves

~~~math
\sum_{\rm retained}\left|\mathbb E(e(b^nf(Z_u))\mid\mathcal F_l)\right|=o(N).
~~~

This finite averaging bound holds on any history meeting the separation,
with its pattern held fixed. One fresh block suffices here.

## 3. Simultaneous centering and removal of singularities

On the random law take all the countably many templates, alphabets,
bases and clocks just described. For a deterministic restriction below
$w$ use the difference of the truncated phase and its lower conditional
mean. It is known at $u$, centered at $l$, and bounded by two. Earlier
shells use only these labels. Stride $\lceil(3W+2)/\alpha\rceil$ separates
the cuts, so [Mixed §5](../../phase86/Mixed/README.md#5-one-event-for-all-patterns)
bounds the probability of any prefix exceeding $\epsilon N$, including
the union over restrictions, by
$O_b(N)\exp(w\log D_0-c_b\epsilon^2N/W)$ on a dyadic clock. This is
summable for fixed $\epsilon>0$. Take rational $\epsilon\downarrow0$ and
intersect with the ordinary event. Postselection of patterns uses this
simultaneous bound, without conditioning on the derivative event.

For the deterministic proof use the **existing** two-branch Harmonic86
score. Its bit 1 permits all ordinary inputs and endpoints and both tag-2
inputs $(2,1,0,2,j)$, with arbitrary integer numerator and denominator
polynomials and splice exponent. Use indicator inputs for the separate
columns. Clear field denominators using ordinary endpoint variables,
including the displayed substitutions for the harmonic totals. Express
the resulting rational function by integer polynomials and choose a dyadic
threshold **after** clearing, strictly below the absolute denominator at
the point. For a polynomial only endpoint denominators are needed.
This gives the exact value and derivatives locally. Use this actual
total template throughout the estimates, including at partial heads.
No test needs harmonic endpoint tags. Bit 1 takes clock
$(q,u_0,v_0)=(2,d,1)$ with the exact harmonic shift, including its possible early
negative values. The branch requires no match between the inputs and
the declared clock. Bit 0 covers the ordinary-only cases.

Each such fixed code eventually appears forever with all required
restrictions and each fixed $M$. The [existing selection proof](../../phase86/Endpoints/Harmonic.md#4-a-separate-deterministic-selector)
bounds the centered grid sums of **every** scored template by
$O(K^2\log(r+1))\sqrt{NT'}$ with
$T'\le r(r+1)(2K+1)^{w\lfloor\log_2 r\rfloor}=N^{o(1)}$.
It recomputes lower averages using just the lower history. Gaps in the
grid $\lfloor jA/r\rfloor$ for $A$ retained starts cost at most
$4\lceil A/r\rceil$. Harmonic inputs are exact, and the fixed ordinary
input and endpoint errors $O(2^{-N^2})$ cost $o(1)$ after multiplication
by $b^n<2^{3N}$ and the bounded gradient. Rounding costs $O(1/r)$.
Hence every centered prefix is $o(N)$ on this one history. No change to
the enumeration, choice rule or polynomial cold cost is needed.

Restore conditional means, edges and tails. In the ordinary leading case
let $M$ tend to infinity after taking the normalized prefix limsup, as
in Mixed §5. Geometric summation gives cancellation through every final
start. This proves the separated assertion.

If any nonzero polynomial over $F$ vanished at the free coordinates,
take one of least total degree. It is nonconstant. Some partial at its
first scale is a nonzero polynomial of lower degree, hence nonzero at
the point. This is exactly a derivative along a basis difference by
$B_i E_i=I$. The separated assertion in base two contradicts the
identically unit phase. Thus the coordinates are algebraically independent.
This proves the identity claim by affine substitution and excludes zeros
of all denominators nonzero on restriction. For a nonconstant rational
character remove variables with identically zero partials in the function
field. In characteristic zero a reduced univariate fraction over the field
of the other variables with zero derivative is constant, since its
coprime numerator and denominator would each divide their derivatives.
Some first-scale partial now has nonzero numerator, hence survives
evaluation. Apply the separated assertion with the local splice above.
A stationary value alone never permits deletion of an earlier scale.
For example at $y=0$ the derivative of $y^2+x$ in $y$ vanishes, yet
the term cannot be removed as an identity on a free factor. On a diagonal
$y=x$, $1/(y-x)$ is excluded already on restriction.

## 4. The estimate missing on EqualRate86

Return to [EqualRate86](../../phase86/Mixed/Selector.md), keeping its
actual earlier labels and minimizers. Start with $d=1$, any fixed
nonempty proper $S$, integer frequency $a\ne0$ and the true clock of §2.
Write $U_{d,y}(S)$ for the sum through odd slots $m\le y$. Put

~~~math
V_n=e(a b^n U_{d,u}(S)),\qquad
D_n=V_n-\mathbb E(V_n\mid\mathcal F_l).
~~~

The expectation is the finite uniform completion from the actual lower
history. The first missing estimate, even for $S=\{0\},a=1,b=2$, is

~~~math
\max_{P\ \mathrm{retained\ prefix}}
\left|\sum_{n\in P}D_n(\lambda_{\rm EqualRate86})\right|=o(N).
~~~

One fixed $M$, even $M=1$, suffices. Indeed §2 gives $o(N)$ for the sum
of absolute means on every history here, and truncation and edges also
cost $o(N)$. Conversely cancellation of the full Weyl average for this
test implies the displayed estimate by differencing prefixes of size
$O_b(N)$. Thus centering here is already equivalent to the desired
single-frequency cancellation. The corresponding seven-coordinate claim
would require the surviving mixed characters too.

The harmonic shift differs from the ordinary order-one shift by only
$O(\log r)$, but this observation cannot replace the score. For $b=2$
the following gives a lower bound **modulo turns**, allowing arbitrary
old integer assignments and nonlinear templates. It uses the loss of
the $\log(m/N)$ dependence at old order one. The same mechanism then
works for $d=2$, where the highest log power is quadratic.

**Approximation obstruction.** Fix $M\ge1$ and $d=1$ or $2$. For each
retained $n$ resample only the first $M$ fresh blocks of $(l,B]$, keeping
all other blocks of EqualRate86 fixed. Denote this uniform average by
$\mathbb E_*$ and the uniform average over retained starts by $\mathbb A$.
A comparison $Y_n$ may be any **one** old base-two test at the same
start, with one description and assignment per shell, zero when absent.
Use its actual clock, upper cut and optionally its prefix mask. Allow
the raw exact truncated phase, its rounded version, its lower average,
or the corresponding centered difference, each evaluated on the
resampled history. Also allow the constant one. Uniformly,

~~~math
\mathbb A\left|\mathbb E_*(V_n\overline{Y_n})\right|
\ \ll_M\ w^{-M/2}+r^{-1}.
~~~

The implied constant may also depend on the fixed target. For exact
comparisons omit $r^{-1}$. In particular, if
$Z_n=\sum_j c_{j,n}Y_{j,n}$ with multipliers independent of the resampled
blocks and

~~~math
\sum_j\sup_n|c_{j,n}|=o\left(\min(w^{M/2},r)\right),
~~~

then
$\mathbb A\mathbb E_*|D_n-Z_n|\ge1-o(1)$.
Indeed pair with the unit $V_n$. The lower mean in $D_n$ is independent
of the resampled blocks and bounded by one, so the constant comparison
controls it. This also rules out $o(N)$ summed worst-completion errors
since the number retained is $2N-o(N)$. For exact comparisons the
coefficient budget is $o(w^{M/2})$. The proof allows even code lengths
$L_r=o(K/\log K)$ in the same unary grammar with assignments bounded
by $K$, well beyond the admitted $\lfloor\log_2 r\rfloor$.
Thus a single such approximation with vanishing mean error would require
length $\Omega(K/\log K)$, by applying the result on any shorter
subsequence. This necessary condition gives no sufficiency claim.

These statements concern same-start approximation over completions.
They do not exclude cancellations only on the selected path, combinations
outside the stated budget or rearrangements using other starts.

## 5. Removing the history from the comparison

Take $L_*=\max(3,\lceil\log_2(r+1)\rceil,L_r)$, abbreviated $J$ below.
Thus $J\log J=o(K)$ and $J^3\log J=o(r)$. In the chosen blocks all slots
are $m=n-c$ with
$c=h+\theta+B-m$, where $\theta\in\{0,1\}$ and
$2W/3\le B-m\le2W$ for large $r$. Indeed skipping fewer than $w$ slots
and then taking $Mw$ uses at most $(M+1)w\le2W/3$ odd slots.
Consequently $c=O_M(r)$ and $2^c\le4N2^{2W}$.
For an old clock radix $q>2$ its upper cut at the same start is at most
$n/\log_2 q+O(K^2)$, strictly before these blocks. Such a comparison is
constant under resampling. For $q=2$ its upper cut is $n$ plus a
shell constant depending only on parity. An old lower average integrates
out every block starting after its lower cut, even a block partially used
at the upper cut. Its dependence on the resampled blocks is therefore
through the initial subset revealed at that lower cut. These masks are
fixed on each parity and block-alignment class. Missing observations and
prefix masks only decrease an average of absolute values.

Here are uniform bounds needed because the old descriptions may grow.
All old ordinary prefactors on support are bounded by
$\exp(O(J\log J))$. Indeed for $m\le 4(J+1)^2$ use the integer denominator
of modulus at least one and direct evaluation. Beyond this, the leading
denominator term dominates all lower terms by the geometric sum, and
packets are bounded by two. Thus on the entire box of heads, endpoints
and approximants, the template and its first two derivatives are bounded by

~~~math
E=\exp(C J^2\log J).
~~~

The input bound follows by geometric summation and $K\le2^J$.
Each polynomial has at most $J$ terms of total degree at most $J$ each,
and the splice and its first two derivatives cost $O(2^{3J})$ by scaling.
Increase the absolute constant $C$ to absorb products and dimensions.
The old rounding error is consequently $O(1/r)$ uniformly, by
[the surrogate formula](../../phase86/Mixed/Selector.md#2-rational-surrogate):
rounding the powers and cutting the endpoints cost at most
$E2^{3N-N^2}$ in turns. This estimate is needed only for the dyadic clock.

In the old exact phase freeze the derivative at the head through $N-1$
with true endpoints. Every segment between resampled heads, when a
chosen slot enters, lies within $E2^{-N+1}$ of this fixed point.
The scaled variation from the selected slots is at most $E2^{2W}N$
up to an absolute factor, so the linearization error is exponentially
small in $N$. This estimate uses no hypothesis on the actual history.
Terms of radix at least three at these slots cost
$O(E N2^{2W}(2/3)^N)$. The remaining dyadic rational functions have
the uniform expansion $c_1/m+O(E/m^2)$ by leading-term division,
allowing $c_1=0$. For a packet of order $s$ use
$(3/2)m^{-s}+O(Jm^{-s-1})$. Replace $m^{-s}$ by $n^{-s}$ at cost
$O_M(Jr N^{-s-1})$, using $m,n\ge N$. Orders $s>1$ may be dropped
since $s-1\ge1/J$. Every positive order is at least $1/J$.
After scaling, all errors combined are bounded by

~~~math
E^{O(1)}\,2^{2W}(1+r)^{O(1)}N^{-1/J}
\le \exp(-c_0 r/J)
~~~

for some $c_0>0$ eventually. This uses $J^3\log J=o(r)$ and $WJ=o(r)$.
The same bound covers the harmonic approximation from §2.

Up to these errors the old phase is a block-independent unit times
the exponential of a sum of single-slot turns, each a linear combination
of $v^{-s}$ for $v=n/N$, $1/J\le s\le1$. A lower average has the same
form with excluded blocks deleted and a block-independent factor of
modulus at most one, since one averages the linearized formula over
their completions. For a centered comparison use the triangle inequality
on its two parts. Crucially, the frozen coefficients are constant across
the shell once the relative slots, labels, parity and residues have
been specified. The true head itself need never be approximated by a
slowly varying function.

Split $n$ into classes modulo $Q=2w\prod p_i$, multiplying the periods
of all inputs of the comparison. Then $\log Q=O(\log r+J\log J)$.
Within each class the chosen slots have fixed offsets $c$, fixed
residues and fixed old cut masks. The selected labels in each block
are uniform under $\mathbb E_*$. Choose one witness label on the
minority side of $S$ below $w$ (either side in a tie), possible
eventually. In each block, starting with a uniform permutation,
average over swapping this witness with any label of the opposite side
or itself. There are at least $w/2$ choices. The resulting permutation
is still uniform since each specified label transposition preserves
uniformity. Use independent choices in the $M$ blocks.

Drop the block-independent factors in modulus. Jensen bounds the
squared modulus of the permutation average by the expectation over
starting permutations of the squared modulus of this swap average.
Expand the latter. Identical choice vectors contribute at most
$(2/w)^M$. For two different vectors the harmonic selections differ
in at least one position. With $z=\log v$ the difference of the two
combined turns, after the preceding approximations, is

~~~math
F(z)=A e^{-z}(R+z)^d+\sum_{s\in\mathcal S} C_s e^{-sz},\qquad
A=\frac{3a}{2N}\sum_c \epsilon_c 2^c .
~~~

Here $\mathcal S$ consists of at most $J+1$ distinct ordinary orders
including 1, $\epsilon_c\in\{-1,0,1\}$, and some $\epsilon_c\ne0$.
Offsets differ by at least two. The largest contributing power exceeds
the sum of the smaller ones by at least two thirds of itself. Thus

~~~math
|A|\gg_a 2^{2W/3}/R^d\ge \exp(c_1 K)
~~~

for a fixed $c_1>0$ eventually. No comparison coefficient can change
this highest log power. The coefficients $C_s$ may have either sign
and can be large. The preceding slot bounds give
$\sup_{0\le z\le\log3}|F'(z)|\le E^{O(1)}2^{2W}(1+r)^{O(1)}N^{1-1/J}$.
The next step controls cancellation even in this range.

## 6. Oscillation with growing ordinary coefficients

Write $\partial=d/dz$, and form the constant-coefficient operator

~~~math
\mathcal L=(\partial+1)^d
\prod_{s\in\mathcal S,\ s\ne1}(\partial+s).
~~~

Its order $k$ is at most $J+2$. It annihilates the ordinary terms of
$F'$ and leaves

~~~math
\mathcal L F'=-A\,d!\,e^{-z}\prod_{s\in\mathcal S,\ s\ne1}(s-1).
~~~

This has constant sign and modulus at least $\exp(c_1 K/2)$ for large
$r$, since every nonunit gap is at least $1/J$ and $J\log J=o(K)$.
This identity handles $H_m$ first with one factor $\partial+1$.
For $H_m^2$ two factors remove the lower powers.

Here are details making the resulting integral estimate uniform.
A nonzero sum of real exponentials times polynomials has at most
$D-1$ distinct zeros on the interval, with $D$ the sum of one plus
degree over distinct exponents. Divide by one of the exponentials,
differentiate and use Rolle inductively. The chosen degree decreases
by one, deleting a constant term, and a constant quotient is immediate.
Thus $F'\pm \Lambda$ and $F''$ have $O(J)$ zeros for
$\Lambda=\exp(c_1 K/8)$. None is identically zero by the leading
log power.

On any interval of length $\delta>0$ where $|F'|\le\Lambda$,
integrate $\mathcal L F'$ against the probability density proportional
to $t^k(1-t)^k$ in the rescaled coordinate $0\le t\le1$.
Its first $k-1$ derivatives and value vanish at the ends, so all
derivatives transfer to the density by parts. Its derivative of order
$j\le k$ has $L^1$ norm at most
$\exp(O(k\log(k+1)))\delta^{-j}$ in the original coordinate.
Indeed on $[1/4,3/4]$ the unnormalized polynomial is at least
$(3/16)^k$, and termwise differentiation costs at most $2^k(2k)^j$
on $[0,1]$. The operator has coefficient absolute sum at most $2^k$.
It follows that

~~~math
\exp(c_1 K/2)
\le\Lambda\exp(O(k\log(k+1)))\max(1,\delta^{-k}).
~~~

Hence $\delta\le\exp(-c_2 K/J)$ for some $c_2>0$ eventually.
There are $O(J)$ such components. On their complement split also at
zeros of $F''$. Integration by parts against $e^z/(2\pi i F')$
costs $O(1/\Lambda)$ per piece since $1/F'$ is monotone there.
Consequently, uniformly on subintervals of $[1,3]$,

~~~math
\left|\int e(F(\log v))\,dv\right|
\ll J\left(\exp(-c_2 K/J)+\Lambda^{-1}\right).
~~~

In each residue class the spacing is $Q/N$. Comparing each cell to
its sample costs in total at most $O((Q/N)(1+\sup|F'|))$, exponentially
small in $r/J$ by §5. The integral bound decays faster than any fixed
power of $1/r$ since $J\ge\log_2 r$ and $J\log J=o(K)$.
For clarity, when $J\le\sqrt K$ this follows from $K/J\ge\sqrt K$,
and otherwise $\log J\ge(\log K)/2$ and $\log r=O(\log K)$.
The retained interval has length $2N-o(N)$ in $n$, so these estimates
hold for each class average separately. For omitted observations one
may first enlarge the nonnegative squared-modulus sum to the entire
retained class using the same linearized slot formula.

Average the swap squares from §5 over starts **before** taking square
roots. For each class the same uniform starting permutations can be
used in this calculation since only relative slot positions enter.
Each off-diagonal term has the bound just proved, uniformly in the
permutations. The weights of all terms sum to one. Thus the mean square
is at most $(2/w)^M$ plus an error smaller than every power of $1/r$.
Cauchy–Schwarz, the uniform linearization errors and finally the
$O(1/r)$ rounding bound give §4. No hypothesis on the distribution of
the deterministic prefix or independence of its chosen permutations
was used.

**Scope.** This explains why even fitting the local phases, with freedom
to absorb the whole earlier head into a bounded multiplier, is insufficient
by this short-code route. It is not a lower bound on the centered sum
along the one minimizing history. That sum in §4 is the open step on
EqualRate86. Its five ordinary endpoint coordinates retain their
[previous theorem](../../phase86/Endpoints/README.md). The seven and
their rational-function extensions above concern the random law and
Harmonic86. No Lean normality result or finite experimental evidence
is claimed here.
