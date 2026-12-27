# Several independent failures on the same number

**Paper proof.** Let $f_1,\ldots,f_s$ be any nonempty finite list of
non-affine rational functions over $\mathbb Q$. In any nonempty open
interval there is a computable transcendental $x$ with the following
exact classification for $R\in\mathbb Q(t)$.

~~~math
 R(x)\text{ fails base three}\quad\Longleftrightarrow\quad
 R\in\bigcup_{i=1}^s E_{f_i}
 \quad\Longleftrightarrow\quad R(x)\text{ fails absolute normality}.
~~~

The same holds almost surely under the probability constructed here.
Thus $x$ itself passes. A tuple passes jointly in every base exactly
when every nonzero integer character avoids the union, by the
[projection argument](README.md). For example one may fail the square
and cube simultaneously and still pass their sum. For a proposed finite
list of nonconstant failures and successes, with $x$ required absolutely
normal, the only obstructions are an affine failure or a proposed success
rational-affinely related to a failure. Necessity is rational affine
invariance, and sufficiency follows here (with only successes one can
choose an extra nonlinear failure of larger degree). Rational constants
always fail. This statement concerns prescribed failures of absolute
normality, all realized already in base three. It makes no assertion
for arbitrary countable unions.

## Building the measure

Choose a closed rational interval $J$ of positive length in the given
interval on which every $f_i$ is regular and $f_i',f_i''$ have absolute
values bounded away from zero. Only finitely many points are forbidden.
Start with the constant density $w_0=1/|J|$ on $J$. All densities below
are taken on $J$, with no boundary smoothness required outside it.

Use a nonnegative $C^2$ bump $\psi$ supported on $[1/4,3/4]$ with
integral one, for example a normalized product of the cubes of the
distances to the two endpoints inside, zero outside. For $L=3^d$,
$d\ge1$, periodize $L\psi(Lu)$ with period one to give $p_L(u)$.
Its mean is one and its nonzero Fourier coefficients satisfy

~~~math
 |c_k|\le \frac{L^2\|\psi''\|_1}{4\pi^2 k^2},
 \qquad \sum_{k\ne0}|c_k|\le C L^2 .
~~~

This follows by two integrations by parts. Absolute convergence and
uniqueness by the approximate identity of [Decay](Decay.md) justify
termwise integration. Bounds for $p_L,p_L'$ are respectively $CL,CL^2$,
enlarging $C$ by computable amounts.

Cycle through the list indefinitely. At step $j\ge1$ with current map
$f$, choose $d=d_j$ strictly increasing, as large as required below, and put

~~~math
 w_j(x)=w_{j-1}(x)p_L(L^8 f(x)).
~~~

This confines the support to the closed condition
$\{3^{8d}f(x)\}\in[1/(4L),3/(4L)]$. It forces ternary digits
$8d+1,\ldots,9d$ all zero. Every later density retains that condition.
A weak limit carried by these closed sets therefore gives every $f_i$
infinitely many such blocks. Simple normality would give zero count
$d/3+o(d)$ in the block by subtraction of prefix counts, contradicting
$d$ zeros. This argument uses fractional parts also for negative values.

## Uniform control at each step

Use a countable list of pairs $(R,\chi)$ as follows. Include $(t,1)$
first. For every rational function outside the union, take nonnegative
continuous piecewise linear cutoffs $\chi\le1$ supported on rational
subintervals $K$ of $J$ where $R$ is pole-free and

~~~math
 |R'|>0,\qquad
 |R'' f_i'-R'f_i''|>0\quad(1\le i\le s).
~~~

Take tents positive on the interiors. By the identity test in the main
proof the omitted points per $R$ are at most finitely many algebraic
points and the endpoints. All pairs admit computable upper and positive
lower derivative bounds as needed, by subdivision and rational interval
certification. Enumerate certificates fairly. The first pair works on
all of $J$ by construction.

For each of the first $j$ pairs we require at step $j$, for all real
$\xi$,

~~~math
 \left|\int_K \chi(x)e(-\xi R(x))(w_j-w_{j-1})(x)\,dx\right|
 \le 2^{-j-2}\max(1,|\xi|)^{-1/16}.                         \tag{1}
~~~

Here is a proof with effective choices of scale. Constants in this step
can depend on the previous density and the finitely many pairs, never on
$L,\xi$ or the nonzero harmonic $k$. In the difference expand $p_L-1$.
Change variables to $u=f(x)$, reordering endpoints if decreasing, and
write $H=R\circ f^{-1}$, $V=(\chi w_{j-1}/|f'|)\circ f^{-1}$.
On this interval $|H'|\le M$ with $M\ge1$ and $|H''|\ge c>0$ by
the displayed conditions. The amplitude is continuous piecewise $C^1$.
Write $A=\|V\|_\infty+\int |V'|$. The phase
$\phi=k L^8 u-\xi H(u)$ obeys the following elementary estimates.

* Where $\phi'$ is monotone and $|\phi'|\ge h>0$ on an interval,
  integration by parts against $1/(2\pi i\phi')$ bounds the integral
  of $Ve(\phi)$ by $4A/h$. Indeed the endpoint terms cost at most
  $2\|V\|_\infty/h$ before division by $2\pi$, the amplitude derivative
  costs at most $\int |V'|/h$, and $1/\phi'$ has variation at most $1/h$.
* Put $T=|k|L^8$. For $|\xi|\le T/(2M)$ apply this with $h=T/2$.
  Otherwise $\phi''$ has constant sign and magnitude at least
  $cT/(2M)$. The set $|\phi'|<\sqrt T$ is an interval of length at
  most $4M/(c\sqrt T)$. Bound there trivially and on the two remaining
  pieces use the first estimate. Either way the result is at most
  $(8+4M/c)A/\sqrt T$.

Summing against the Fourier coefficients gives a bound $C_j L^{-2}$,
uniform even when $\xi$ is near a resonance. For $|\xi|\ge1$ a second
bound is $C_j L^{10}/|\xi|$. Indeed integrate by parts in $x$ against
$1/(-2\pi i\xi R')$, using the bounds for $p_L,p_L'$ and the chain
factor $L^8$. Explicitly, for amplitude $U=\chi(w_j-w_{j-1})$ one can
use $(2\|U/R'\|_\infty+|K|\|(U/R')'\|_\infty)/|\xi|$, taking one-sided
derivatives on each piece. Internal boundary terms cancel. A common
rational $C_j$ can be computed by these formulas using the product and
quotient rules, bounding integrals by length times supremum and
$\sum_{k\ne0}1/k^2\le4$. In particular bounds on earlier densities and
their first derivatives follow recursively from the two bump bounds.
For $V$ the change of variables bounds its derivative by the derivative
bound in $x$ divided by $\inf |f'|$. No numerical extremum search over
frequencies is needed.

For $|\xi|\le L^{16}$ multiply the first estimate by at most $L$.
Above $L^{16}$ multiply the second by $|\xi|^{1/16}$ to obtain at most
$C_j L^{-5}$. Thus choosing $C_j/L\le 2^{-j-2}$ suffices for (1).
This explains why widely separated scales do not leave an uncontrolled
range of frequencies.

## Limit, simultaneous tests and computation

The first pair at zero keeps masses between $3/4$ and $5/4$.
On compact $J$ the measures have weakly convergent subsequences.
For the first pair all real Fourier integrals are Cauchy with the
geometric tail in (1). They determine a unique limit $\eta$, since
exponentials of real frequencies approximate continuous functions on
$J$ by periodic extension to a larger interval and the kernels of
[Decay](Decay.md). Hence the entire sequence converges. Each closed
support condition holds almost everywhere in the limit by testing
continuous functions supported in its complement.

For any pair at index $i$, start with $w_{i-1}$, whose localized
Fourier integral has a computable $O(1/|\xi|)$ bound by the second
integration by parts above with $U=\chi w_{i-1}$. Sum (1) from $i$
onwards. Thus the pushforward of $\chi\eta$ by $R$ has a computable
power bound with exponent $1/16$. The integrand extends by zero off
the cutoff where needed. The first pair gives almost-sure absolute
normality of $x$, and the limit has **no atoms**. Indeed averaging
$\widehat\eta(\xi)e(\xi z)$ over $[-T,T]$ tends to zero by decay and
to $\eta(\{z\})$ by bounded convergence of the averaged exponentials.
Normalize by the mass to get $\lambda$. The countable cutoffs and
[second-moment proof](Decay.md) give simultaneous absolute normality
outside the union, since the discarded sets are null and each cutoff
is positive in its interior. The forced blocks and affine invariance
settle every exception.

For precision about computability, integrals against finite densities
are computable by the known bounds and moduli. The first pair supplies
a computable tail for every real frequency, including mass. For a
continuous test with modulus, extend it periodically across a gap of
length one by linear interpolation. Approximate by the kernel means
on that period, rescaling to the unit circle. At distance at least
$\delta\in(0,1/2)$ from zero the order-$m$ kernel is bounded by
$1/(4m\delta^2)$ by the geometric sum and $\sin(\pi\delta)\ge2\delta$.
The modulus controls the remaining neighborhood. This gives a computable
uniform error and computable coefficients by ordinary integration,
hence computable integrals against $\lambda$.

Apply the [selection lemma](Selection.md) on $J$ with rows for every
pair, base and nonzero frequency. Use the squared averages at $j^4$
of $R$, multiplied by $j^2\chi$, extending by zero. Their bounds follow
from localized decay after normalization (mass at least $3/4$ before
normalization) and $r=99/100$ in the second-moment estimate. Include
also, for each stage, a row repeated at every column equal to the
distance of $L^8 f(x)$ from the closed periodic set
$\mathbb Z+[1/(4L),3/(4L)]$. These continuous tests have integral zero
and force all closed conditions at the selected point. The point is
transcendental, so for each allowed $R$ a positive cutoff covers it.
Division by its fixed positive value yields the required convergence.
For a given image one can search for such a cutoff together with a
positive rational lower bound on its value at the computable point,
by dovetailing strict comparisons. This gives the same character
estimate as in Selection with $B_i$ divided by that lower bound.
This proves the computable assertion with the same finite-union test.
