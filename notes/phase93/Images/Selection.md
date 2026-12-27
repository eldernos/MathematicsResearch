# C3. A computable choice of digits

**Paper proof.** This gives an algorithm, without a time bound. The
constants come from [Decay](Decay.md). No effective interpretation of
an unspecified big-O constant, random oracle or generic-point oracle
is used. Even a computably presented probability-one set need not
automatically supply the desired computable point.

## Selection lemma

Let $\lambda$ be an atomless probability on a computable compact interval
with computable integrals of computably continuous functions (given
uniform approximation procedures and moduli). Suppose we can enumerate
continuous nonnegative tests $F_{ij}$, $i,j\ge1$, with such procedures
and rational $B_i\ge1$ computable from $i$, satisfying

~~~math
 \int F_{ij}\,d\lambda\le B_i/j^2 .
~~~

We shall also avoid all real algebraic points. Enumerate them as
$\alpha_i$ by enumerating nonzero integer polynomials and isolating
their distinct real roots, allowing repetitions. For instance take the
square-free part by polynomial gcd, bracket its roots in a rational
root bound, and split using the recursively isolated derivative roots.
At those roots the polynomial has nonzero value by square-freeness,
so signs can be certified by refinement. The monotonic pieces give
isolating intervals by bisection, recording exact rational hits.
Compute a continuous tent $T_i$ of height 4 centered at $\alpha_i$ and
dyadic radius so small that its integral is below $2^{-i-2}$.
Search with increasing precision over candidate radii in parallel.
Atomlessness and dominated convergence guarantee success.

Use the nonnegative potential

~~~math
 P=\sum_{i\ge1} T_i+
 \sum_{i\ge1}\frac{2^{-i-2}}{B_i}\sum_{j\ge1}F_{ij}.
~~~

Its integral is at most $1/4+1/2$. Integrals on any rational closed
subinterval are computable. For the first $I$ rows truncate after $J$
columns, with total omitted integral bounded by
$3\cdot2^{-I-2}+1/(4J)$, using $\sum_{j>J}j^{-2}\le1/J$.
For finite terms bound interval indicators above and below by continuous
piecewise linear ramps and refine until the integral gap is small.
Endpoint masses vanish, hence this search terminates. The same method
computes interval masses.

Starting at the whole interval, at step $n\ge1$ bisect the current
interval into two closed children and find a child $D$ satisfying

~~~math
 \int_D P\,d\lambda <
 (1+\sum_{k=1}^n 2^{-k})\,\lambda(D).
~~~

Dovetail strict rational enclosure comparisons on both children, taking
the left in case of simultaneous certification. The previous strict
bound, additivity up to null endpoints and the increased threshold
guarantee success with positive mass. In the Cantor case use the two
ternary children instead, which also partition the mass. Output the
successive choices as bits, or as digits 0 and 2 in that case.

At the common point every finite partial sum is at most 2 by continuity.
Otherwise on all sufficiently small selected intervals its conditional
average would exceed 2. Thus $P\le2$ there by positivity, excluding
every $\alpha_i$ and forcing $\sum_j F_{ij}<\infty$ for every row.
In particular $F_{ij}\to0$. This step avoids deciding membership in
an infinite intersection and never evaluates the infinite sum at a point.

## Instructions for the inverse branch

Use $f,a,q,g$ as in the [main proof](README.md). Given a rational
function $f$ and an open rational search interval, find a closed
rational subinterval without poles where $f',f''$ stay separated from
zero. Search rational endpoints and certify by ordinary rational interval
arithmetic on successively smaller intervals, using nonzero polynomial
numerators and denominators. Choose a nondegenerate rational segment
strictly inside its image by evaluating the endpoints. This search
terminates by continuity and non-affineness. For $t^k$ and $1/t$
one can prescribe $a=q=1$ directly on the positive branch, for instance
using the bracket $[1/3,3]$.

The inverse of $f$ on that segment is computable. At rational arguments
bisect the monotone bracket by exact comparisons, allowing equality.
At general computable arguments use rational approximations in the
segment and the reciprocal of the certified lower derivative bound
as Lipschitz constant. Thus the map $y\mapsto g(a+qy)$ has a known
modulus. Use $\lambda=\mu$ on the **code variable** $y$. Integrate
continuous functions by averaging their values at the $2^m$ left
endpoints, with error bounded by their modulus at $3^{-m}$.

Enumerate all $R\notin E_f$ by the rational identity test. For each
enumerate ternary words $w$ with a certificate on $J_w$ that
$h(y)=R(g(a+qy))$ has no pole, that $|h'|$ stays positive and that
$0<c_0\le |h''|\le D_0$. Use the two derivative formulas of the main
proof on rational enclosures of the inverse image of $J_w$ obtained
from its endpoints. Dovetail precisions, allowing rational subdivisions
and repeated certificates. Polynomial interval bounds converge as the
intervals shrink, so every point off the finite defect set for $R$
has such a cylinder. This enumeration can use finite encodings of
certificates in length then lexicographic order, discarding failures.

For every certified pair and every $b\ge2,l\ne0$ use a row with

~~~math
 F_{ij}(y)=
 j^2\left|j^{-4}\sum_{n=0}^{j^4-1} e(lb^n h(y))\right|^2
 \quad (y\in J_w).
~~~

Use zero on the rest of the Cantor support. To make this continuous on
the ambient interval, extend by linear ramps from the two endpoint
values to zero within the adjacent gaps, of width at most half the
generation spacing $3^{-|w|}$, omitting exterior ramps at 0 and 1.
Distinct level intervals have gaps at least that spacing. For the
empty word no extension is needed. The tests are uniformly computable
with moduli by the derivative upper bounds and finite sums (sines and
cosines can be evaluated by convergent series with remainder bounds).
Take $B_i$ from [Decay](Decay.md) with the rescaled cylinder constants,
rounding up. The mass factor is at most one, and the weighted moment
costs at most $j^2 B_i/j^4=B_i/j^2$. Enumerate the rows fairly,
for instance by total encoding length. These instructions, together with
any fixed effective ordering of the finite encodings and rational
approximations, give an oracle-free digit algorithm.

The selected $Y$ is transcendental. So is $X=g(a+qY)$ since otherwise
$f(X)=a+qY$ would be algebraic. All defects for every $R$ are avoided,
and for each $R\notin E_f$ there is a covering certified word containing
$Y$. In fact $P(Y)\le2$ bounds each $F_{ij}(Y)$ by $2^{i+3}B_i$.
For $j^4\le N<(j+1)^4$, the same interpolation as in
[Decay](Decay.md) therefore gives

~~~math
 |S_N(R(X))|
 \le \frac{\sqrt{2^{i+3}B_i}}{j}
     +2\frac{(j+1)^4-j^4}{j^4}
 \le \frac{\sqrt{2^{i+3}B_i}+30}{j}.
~~~

Here the row index $i$ can be found by enumerating rows for the given
image, base and frequency and matching a certified word against the
computed code. This gives a computable onset for each character.
The exceptional span fails pointwise. The algorithm computes $X$ to arbitrary precision and its
digits by refinement, since transcendence excludes radix boundaries.
It applies in particular to the exact square-root and reciprocal laws,
and uniformly to each integer $k\ge2$ with a separate selection. It
does not specify a fast implementation or give a sharp growing-base
discrepancy schedule.

## What the symbolic decision counts

For each rational image one zero-polynomial test on the numerator of
$R''f'-R'f''$ decides exception membership. For $m$ entries, clear a
common polynomial denominator in $1,f,R_1,\ldots,R_m$ and take the
rational rank $d$ of their coefficient columns. The quotient rank is
$d-2$ and the lattice of bad combinations including zero has rank
$m+2-d$ by clearing a rational kernel basis and using independence of
$1,f$. Thus rank $m+2$ decides joint success without a search over
characters. For a finite union do this once per space, taking the union
of bad lattices. The union need not be a group. For degrees at most
$D\ge k$, the polynomial quotient by $1,t^k$ has dimension $D-1$.
These are decisions about symbolic presentations and absolute normality
at the selected points, with base-three failure for every negative
answer. They do not decide normality in each other base for an exception.

Compare [LS-82](../../phase90/Field/README.md) (Paper proof) and
[LS-85](../../phase92/FieldLean/README.md) (Kernel-verified in the
specified rational scope). Their respective computable selectors for
odd logarithm sums give no nonconstant rational exceptions in finitely
many distinct generators, and the joint test is independence modulo
constants. They also give exponent-two conclusions. The present
transcendental generator gives an isomorphic copy of $\mathbb Q(t)$
with a prescribed nonconstant failure space, or a finite union by
[the second method](Several.md). No logarithm representation, irrationality
exponent, or identification with either earlier selector follows.
