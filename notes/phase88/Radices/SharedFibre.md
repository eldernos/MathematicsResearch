# A common fibre for π and a uniform digit bound

**Paper proof. See the [independent reconstruction](../../../reviews/phase88/D-fibre.md).** Put $G(N)=(\log N)^{3/2}/\log\log N$.
Let $x$ be a fixed nonzero real number for which
$\exp(\gamma x)$ is Gaussian rational for some fixed nonzero Gaussian
integer $\gamma$. The cases of interest are

| Number | Multiplier | Exponential |
| --- | --- | --- |
| $\log(a/c)$ for distinct positive integers | $1$ | $a/c$ |
| $\pi$ | $2i$ | $1$ |
| $\arctan(1/2)$ | $2i$ | $(3+4i)/5$ |

In the last row use the real principal angle and
$e^{2ix}=(1+i\tan x)/(1-i\tan x)$. There is no global choice of
complex logarithm in the argument. We use the specified value
$\gamma x$ and the local series at 1.

For every fixed rational-affine image $z=ux+v$, $u\ne0$, there are
positive constants depending only on the fixed data such that for all
sufficiently large $N$ the following hold.

1. In **every** integer base $b\ge2$, there are at least a constant
   times $G(N)$ adjacent digit changes in the first $N$ fractional places.
2. For $2\le b\le N/G(N)$ the extreme interval discrepancy satisfies

~~~math
 N(1-D_N(z;b))\gg_{x,\gamma,u,v}\frac{\log N}{\log b}G(N).
~~~

In particular the fixed-base lower bound has power $5/2$ of
$\log N$ divided by $\log\log N$. It is a bound on the gap **from one**.
The result gives no positive digit density or normality. The times are
not simultaneous across bases. The comparison using
[Darling's Theorem C](Angles.md) is a separate, conditional argument.
Here we prove the necessary interpolation and determinant changes, using
the [full-basis comparison](../Interpolation/Spread.md) rather than
assuming an outside exclusion. The common-fibre branch follows the
strategy of [OpenAI §2](https://raw.githubusercontent.com/openai/math/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026/build/sections/interpolation.tex)
and [Darling §§3–4](https://hexagonmath.org/pdf/2612.03143v1#page=3).
See [the comparison](../PriorArt/README.md) for earlier results.

## Jet interpolation including repeated multiplicative coordinates

Use notation and equation numbers of
[Frequency](../../phase87/Visits/Frequency.md). In addition to its
two volume and fibre margins assume

~~~math
 K(1+3\sigma)^m\theta^m<1 .
~~~

Require geometric ratios as in [Spread](../Interpolation/Spread.md),
with factor $R=2m(m+2)/(\sigma\theta)$. Allow repeated $y_j\ne0$,
but require that **on each fibre**, distinct centres have distinct
values in every positive coordinate. We prove the same surjectivity
as in (4).

For a curve on which $Y$ varies, nothing in the proof of (6) uses
distinctness of the $y_j$. It uses the total number of centres,
the strict volume margin and exclusion of a positive-dimensional
persistent component with varying $Y$. Spread supplies that exclusion.

On a fibre $Y=y$, if a curve meets at most one centre the original
one-coordinate argument still applies. Otherwise every positive
coordinate varies on the curve. Restrict the curve inequality to the
affine $m$-space of that fibre. The local orders are exactly those of
$X_i-c_{ji}$ with weights $v_i=w_i/\theta$ because $t=0$ there.
The pole order contribution from $Y$ is zero. Suppose (6) fails.
At all centres on this fibre impose ordinary weighted jets of order
at least $(1+3\sigma)T$ on polynomials in $X$ of weighted degree
at most $T$. The ratio of conditions to unknowns tends to at most
$K(1+3\sigma)^m\theta^m<1$. Take a nonzero solution for large integral
$T$. Its coordinate derivatives of cost at most $\sigma T$ all vanish
along the curve, by the same zero versus pole count. This is already
impossible for $m=1$. Otherwise take nested components of their zero
sets, through the curve, at the thresholds
$j\sigma T/(m+2)$ for $0\le j\le m+2$. Two consecutive components
agree since their dimensions are between one and $m-1$.
Indeed the auxiliary polynomial is nonzero **on the fibre**, having
been chosen in its polynomial ring, and belongs to every defining
system. Thus no component is the full fibre. Start at the last
system with a component containing the curve, then take a component
of each preceding system containing the one just chosen. At a repeat,
all derivatives of the preceding equations of additional cost at most
$\sigma T/(m+2)$ vanish on the common component by commutation.
The transverse isolated intersection is taken there at a general
point, away from the other components, exactly as in (5).

For the local degree bound in (5), homogenizing the $k$ generic
linear combinations after the power substitution may give excess
components elsewhere. By Fulton, *Intersection Theory*, second
edition, §8.4 and Corollary 13.1, the sum of the isolated intersection
multiplicities is bounded by the product of the hypersurface degrees.
Indeed projective space has globally generated tangent bundle by the
Euler sequence, so the other distinguished components contribute
nonnegative degrees. At the isolated affine point the $k$ equations
form a regular sequence in a regular local ring of dimension $k$,
so the multiplicity is the local length. This is sufficient in both
versions of the transverse comparison.

All positive coordinates vary on this component because it contains
the curve. In the normal quotient at a general smooth point, **no
coordinate direction is a coloop**. Otherwise the corresponding
coordinate differential vanishes on the tangent space generically,
making that coordinate constant in characteristic zero. Use the
ordinary coordinate fields for both frames in the transverse
comparison (5), in the fibre. For codimension $k$ the opposite
greedy bases of this ordered list have weight ratio greater than
$R^k$ by the cut argument. Replacing the smaller basis weights
by costs still gives a ratio greater than $(R\theta)^k$,
contradicting (5). This proves (6) for every curve. Its passage to
the blow-up and the jet map is unchanged. The centres are distinct
as points, including on the common fibre.

Here are details of the final passage. The resulting (6) sums over
branches at all centres, even on a repeated fibre. Choose a common
multiple $M_0$ with $M_0/w_i,M_0/v_i$ integral for all coordinates.
Embed by monomials of weight at most $M_0$ as in Frequency §3. At
each distinct point prescribe the ideal of the pure local powers
of exponents $M_0/v_i$ in the translated logarithmic coordinates
(truncate the logarithm modulo $t^{M_0/v_0}$). These local ideals have disjoint supports,
since even two points with identical $Y$ differ in the additive
coordinates. They define one ideal, of order $M_0h_P$ on each
branch. On its blow-up the pullback $A$ of the hyperplane class
and the exceptional divisor $E$ therefore satisfy nefness of
$A-(1+\sigma)E$ by (6), relative ampleness on contracted curves
and avoidance of the centres at infinity. As $b'A-E$ is ample for
large $b'$, $A-E$ is ample. The projection and vanishing argument
of [Frequency §3](../../phase87/Visits/Frequency.md) now gives
all classes modulo the $n$th ideal power for large $n$. This
suffices for all jets of weight strictly below $nM_0$, because
every monomial in that power has at least that weight. No map
separating the points by $Y$ alone occurs in this argument.

## Arithmetic of the minor

Fix an integer $d$ sufficiently large depending on $x,\gamma$.
Write $\exp(\gamma x)=a/c$ with $a\in\mathbb Z[i]$ nonzero
and $c$ a positive integer. Use the parameters of Frequency (8),
with the new $R$ in place of $L_*$. The additional volume condition
holds since $K\theta^m\le(C\theta)^m$,
$C\theta=1-t_0+O(t_0^2)$ and $(1+3\sigma)^m\le e^{3/20}$.
For any integer $D\ge1$ and any integer radix $b\ge2$ suppose there are
$m$ positive integral exponents $n_i$ with

~~~math
 \|Db^{n_i}x\|\le b^{-n_i/d},\quad
 n_1\ge U_d(1+\log_b D),\qquad n_{i+1}\ge 10R n_i ,
 \qquad U_d=10R(1+w_0+v_0+K)t_0^{-10}.
~~~

Take $q_i=Db^{n_i}$, nearest integers $p_i$ and
$w_i=\lceil n_i\log b\rceil$. Then $p_i\ne0$ by $x\ne0$
and the growing lower cutoff. The weights satisfy the required
strict inequalities since $w_i/(n_i\log b)<3$ and
$w_*\ge U_d(\log b+\log D)$.
Use the centres

~~~math
 y_j=(a/c)^j,\qquad c_{ji}=j\gamma p_i/q_i,\qquad 0\le j<K.
~~~

Distinct $j$ give distinct entries in each positive coordinate.
The extra fibre argument is indispensable when all $y_j=1$.
Take $H$ to infinity along the admissible multiples **after**
fixing all these parameters. Keep the series $G_i$ of Frequency (9)
unchanged, since the twisted jet follows a unit logarithmic increment.

Use the row expansion in Frequency (11). In addition to its scaling,
multiply row $j,s,\beta$ by $c^{j\lfloor H/w_0\rfloor}$.
Replace the integer vector factor $2^{jh}$ by
$a^{jh}c^{j(\lfloor H/w_0\rfloor-h)}$ and $jp_i$ by $j\gamma p_i$.
The vectors are now Gaussian integral. The real rational scalar
cleared by the same lcm is unchanged. Distinct labels are still
necessary. For a multi-index $r$, put $e(r)=\sum n_i r_i$.
Every surviving term contains the rational integer power
$b^{\sum(e(r)-e(\beta))}$ from its scalars. Taking the common minimum
lower bound rounded up as in (11) gives divisibility **in the Gaussian
integers** by that same integer power of $b$. Neither coprimality nor
primality is required. The quotient has modulus at least one if nonzero,
since its squared modulus is a positive integer. Thus (11) holds
with the further loss $K\log c/w_0$. There is no need to estimate a
second complex embedding independently.

In (12) use $z_j=j\gamma x+\log(1+t)$,
$\epsilon_{ji}=j\gamma(p_i/q_i-x)$ and the same truncation errors.
Then $\exp(z_j)=(a/c)^j(1+t)$ exactly and
$|\epsilon_{ji}|\le K|\gamma|\exp(\nu-\nu w_i)$, $\nu=1+1/d$.
Use radius $C_xK$ with $C_x=4(1+|\gamma x|)$. The geometric decay
in the coefficient index and the collision counts are unchanged.
The term $4K/w_0$ is replaced by $C_xK/w_0$, and the last weight
error gains at most $\log(C_x|\gamma|)/w_*$. All additional losses
are $o(t_0^2)$ by (8), uniformly in $D,b$. The positive determinant
margin therefore excludes the tuple. In particular

~~~math
\log U_d=O(d\log d),\qquad
m\log(40R)=O(d^2(\log d)^2).
~~~

These orders concern sufficient parameters, not the position of
the last exceptional exponent. No effective numerical onset is claimed.

## Packing, uniformity and digits

In [the quiet-run argument](../Discrepancy/README.md#5-quiet-runs-fixed-and-growing-radices)
take $Q$ clearing $u,v$ and $D=|Qu|(b-1)$. Now $\log_b D$
is bounded independently of $b$. Take $P=\lceil\sqrt N\rceil$
and $d=\lfloor\lambda\sqrt{\log N}/\log\log N\rfloor$ with
sufficiently small fixed $\lambda$. The cutoff is below $P$ uniformly
and the total cost of disjoint long quiet runs is at most a quarter of
$\log N$ for large $N$. Short runs each cost at most $2/d$.
Indeed the enlarged intervals cost at most $m\log(40R)$ here,
regardless of where the first and last exceptional tuples occur.
Writing $L=\log N$, this is at most $C\lambda^2 L$ with an absolute
constant for all sufficiently large $N$. The fixed affine cutoff
is absorbed since $\log_b(|Qu|(b-1))\le1+\log_2|Qu|$.
Thus before $N-1$ there are $\gg G(N)$ hits of
$\|(b-1)b^nz\|\ge1/(b+1)$ in every base, with common constants.
Each forces a digit change by the repeated-pair calculation there.
Each change also forces at least one disagreement with any given
constant digit, each disagreement paying for at most two changes.

Using the spaced selection (2) there gives $\gg G(N)$ hits at spacing
$K'=\lfloor(\log_b N)/2\rfloor$ when $b\le N^{1/4}$, since
$dK'/P=o(1)$. The cost of a large arc is at least
$\sqrt N/(2(b+1))$, which dominates $(\log_b N)G(N)$ uniformly
in that range. For larger $b\le N/G(N)$ take disjoint forward pairs.
The length cost is at least $N/(2(b+1))$ and $\log_b N<4$.
The two discrepancy signs therefore give the claimed bound.

For binary fixed and moving interior levels, use the same determinant
with the common integer multiplier of [Frequency (2)](../../phase87/Visits/Frequency.md).
The [fixed and moving estimates](../Interpolation/Spread.md#quantitative-consequence)
apply also to π and the angle. For the affine image include $|Qu|$
in the multiplier and pay $\log_2 Q$ extra in the run cutoff, as in
the quiet argument. This does not assume the same start works for
different numbers. Specifically, at $s=2^r$ let $D_r=2(2^{2s}-1)$.
The approximation multiplier is $|Qu|D_r$, while the run allowance
is $s+\log_2(QD_r)$, even when $|Qu|=1$. See the
[cutoff derivation](../../../reviews/phase88/ABD-resolution.md). There is no extension here to $\pi^2$ or
$\zeta(3)$ just from ordinary irrationality measures.
