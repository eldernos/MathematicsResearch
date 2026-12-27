# Which rational images can fail normality?

**C1–C3 · Paper proof.** Fix a non-affine $f\in\mathbb Q(t)$. In every
nonempty open interval one can select a computable transcendental $X$
such that, simultaneously for every $R\in\mathbb Q(t)$,

~~~math
 R(X)\text{ is absolutely normal}
 \quad\Longleftrightarrow\quad R\notin E_f,\qquad
 E_f=\{a+cf:a,c\in\mathbb Q\}.
~~~

Every exception fails in base three. Every finite tuple is jointly
absolutely normal exactly when its entries are linearly independent
modulo $E_f$ over the rationals. These conclusions hold also almost surely
for the singular law constructed below. A [second construction](Several.md)
realizes **any finite union** of such exceptional spaces, with its own
joint criterion. In particular several independent nonlinear failures
can coexist.

The proofs use [explicit Fourier estimates and the second-moment argument](Decay.md)
and [a digit selection algorithm](Selection.md). [Sources and scope](Sources.md)
separates historical attribution from proof dependencies.
[Finite checks and replay](Replay.md) concern algebra and examples only.
No Lean claim, priority claim, transfer to an unchanged classical constant
or growth law for a varying range of bases is intended.

## C1. What is universal?

For $b\ge2$ an integer, normality means uniform distribution of
$\{b^nx\}$ for $n\ge0$, with fractional parts in $[0,1)$, hence the usual
overlapping word frequencies, taking terminating expansions at endpoints.
Absolute normality means this for each base. Joint normality uses the
same base and time in all coordinates and product Lebesgue measure.
The [character argument](Decay.md) proves the equivalences used here.

**Rational affine invariance, in both directions.** For any nonzero
integer $d$, normality of $x$ implies normality of $dx$ by testing
frequencies $dl$. Conversely suppose $dx$ is normal. Any subsequential
weak limit $\rho$ of empirical orbit measures of $x$ on the circle
is invariant under multiplication by $b$ by telescoping, and pushes
forward under multiplication by $d$ to Lebesgue measure. For an arc
of length $s$, its image has measure at most $|d|s$, so the arc has
$\rho$-mass at most $|d|s$. By interval coverings $\rho$ has a bounded
density. Its Fourier coefficients tend to zero at infinity (approximate
the density in integral norm by step functions and integrate each step).
Invariance gives $\widehat\rho(l)=\widehat\rho(b^nl)$, thus zero for
$l\ne0$. Hence $\rho$ is Lebesgue measure. Compactness of the probability
measures on the circle now gives convergence of the whole sequence.
For $z=rx+s$ with rational $r\ne0,s$, clear denominators to get
$dz=mx+k$ with integers $dm\ne0,k$. Integer translations do not change
fractional orbits. Apply the two directions to $d$ and $m$. This argument
works separately in every base, also with negative coefficients.

**Examples under a singular law.** Take $Y$ with the fair Cantor law
$\mu$ of [Decay](Decay.md), supported on the middle-thirds set $C$.
Except for the countable ternary endpoints the fractional digits of
$1+Y$ omit 1. Endpoints are rational, hence nonnormal by eventual
periodicity, even when canonical digits change. For $H(y)=\sqrt{1+y}$
and $G(y)=1/(1+y)$,

~~~math
 H''(y)=-\frac1{4(1+y)^{3/2}},\qquad
 G''(y)=\frac2{(1+y)^3}.
~~~

Both have curvature bounded away from zero on $[0,1]$. The decay
and second-moment lemmas imply that $H(Y)$ and $G(Y)$ are almost
surely absolutely normal, even simultaneously. Squaring the first or
inverting the second gives $1+Y$. Both laws are singular since the
maps are Lipschitz on this interval and $C$ has length zero. Their
typical realizations are distinct from the computable selections below.

**Per map.** Let $f$ be non-affine real analytic on a nontrivial open
interval $I$. There is a smaller interval $I_0$ on which both $f''$
and $f'$ are nowhere zero. Indeed choose a neighborhood with $f''$
of strict sign, then avoid the at most one zero of $f'$ there. This
works inside any open subinterval by analytic uniqueness. On $f(I_0)$
the inverse $g$ is analytic with

~~~math
 g'=\frac1{f'\circ g},\qquad
 g''=-\frac{f''\circ g}{(f'\circ g)^3}.
~~~

Choose rational $a,q$ with $q\ne0$ and the whole segment
$a+q[0,1]\subset f(I_0)$. Put $X=g(a+qY)$. The second derivative
in $y$ is $q^2g''(a+qy)$, uniformly separated from zero by compactness,
even on a decreasing branch. Thus $X$ is absolutely normal almost surely
under its own law $\nu$, while $f(X)=a+qY$ always fails base three
by rational affine invariance. The map of $Y$ is Lipschitz and injective
on the segment in use, so $\nu$ is singular and atomless. This gives
uncountably many inputs **for each map**. It also disproves fixed-base
preservation for base three. For other fixed bases the rational affine
equivalence above applies unchanged. No common draw over uncountably
many maps has been taken.

In fact one can target any fixed base $b$. Use $p=b^2$, with independent
uniform digits $0,\ldots,p-2$ in radix $p$. The word consisting of two
digits $b-1$ is absent at aligned positions. More directly a run of four
such digits contains an aligned pair, so base-$b$ normality fails. There
is no infinite tail of maximal digits. In [Decay](Decay.md) replace
$L$ by $p^m$, prefix masses by $(p-1)^{-m}$, and 27 by $p^3$.
The interval separation of left endpoints is still at least $1/L$.
The squared bound has geometric factor $(p/(p-1)^2)^m<1$ for $m>0$,
and the Taylor error is $O_p(D/L)$. Both give a positive power of
decay since $L^3\le|\xi|<p^3L^3$. This proves the same counterexample
with failure in the designated base.

A constant map preserves absolute normality exactly when its value is
absolutely normal. Such inputs exist in every interval by the Lebesgue
argument below. On the natural domain of a rational function over
$\mathbb Q$, reduced before evaluation, poles are excluded. Affineness
on any open interval forces a global rational identity by clearing
denominators, with rational coefficients by evaluation at two rational
points. Rational constants fail. Consequently **the universal preservers
in $\mathbb Q(t)$ are exactly $rt+s$ with rational $r\ne0,s$**.
The same classification holds if finitely many additional removable
holes are excluded. It is important to specify the coefficient field.
For real affine maps the wider classification reported in [Sources](Sources.md)
allows deterministic translations. Even constant absolutely normal values
would already preclude the same statement over the reals.

For comparison, normalized length on any bounded interval has Fourier
decay of order one by direct integration. Thus almost every real is
absolutely normal. Every nonconstant analytic function pulls null sets
back to null sets off its isolated critical points, by a countable cover
by compact subintervals with Lipschitz inverses. Hence almost every
input and its image are absolutely normal together, even for a fixed
countable list of such maps on a common interval (or off their discrete
poles). One selected common witness is weaker still. For example the
positive simultaneous reciprocal result cited in [Sources](Sources.md)
is consistent with the singular counterexamples.

## C2. The exact exceptional space

Use the same inverse branch and rational segment, now for non-affine
$f\in\mathbb Q(t)$. Almost surely $X$ avoids every real algebraic number
by atomlessness and countability. In particular all nonzero polynomial
denominators are safe. Fix $R\in\mathbb Q(t)$ and put $t=g(a+qy)$,
$h(y)=R(t)$. Where defined,

~~~math
 h' = q\,\frac{R'}{f'},\qquad
 h''= q^2\,\frac{R''f'-R'f''}{(f')^3}.
~~~

All rational functions on the right are evaluated at $t$. The following
conditions are equivalent.

1. The composite is affine on some nonempty open subinterval of definition.
2. $R''f'-R'f''=0$ identically.
3. $R\in E_f$.

Indeed vanishing on an interval gives the identity after clearing
denominators. The derivative of $R'/f'$ then vanishes identically.
On a regular interval its constant value $c$ is rational by evaluation
at a rational point. The same argument gives $R-cf$ rational constant,
and clearing denominators extends the identity globally. Conversely
$R=d+cf$ gives $h=d+ca+cqy$. Thus symmetries, factorization through
$f$, and other real branches give no additional exceptions.

For $R\notin E_f$, poles and zeros of $h'$ and $h''$ are confined to
finitely many preimages of algebraic points under the branch, since
the relevant rational functions are nonzero. Every remaining Cantor
point belongs to some cylinder whose **whole closed interval** avoids
these defects, since diameters tend to zero. On each such cylinder the
conditional decay estimate and the all-base lemma apply. A countable
union of null exceptions suffices, then a countable intersection over
all $R$ gives one event. For $R=d+cf$, the value is rational if $c=0$
and otherwise a nonzero rational scaling and rational translation of $Y$.
In both cases it fails base three. No assertion about omission of a
particular digit after scaling is needed. For example $Y/2$ has digits
$B_j$ and can contain 1 while omitting 2.

For $f=t^k$, $k\ge2$, use $a=q=1$ and the positive root. The obstruction
is $tR''-(k-1)R'=0$ identically, giving precisely
$\mathbb Q+\mathbb Q t^k$. In particular for the square root
$h''=(tR''-R')/(4t^3)$. For $f=1/t$ on the positive branch with the
same segment it is $h''=t^3(tR''+2R')$, giving
$\mathbb Q+\mathbb Q/t$. For $t^2+t$ and $t^3-3t$ the obstructions
are respectively $(2t+1)R''-2R'$ and $(3t^2-3)R''-6tR'$.
One can use $2<t<3$ and a rational segment strictly inside the image
in both examples. In particular $t^2$ alone passes for $t^2+t$.
The space is a **linear span**. Even $f^2$ passes because a nonconstant
rational function takes infinitely many values and cannot satisfy a
nonzero quadratic equation over $\mathbb Q$.

**Joint test.** On the same event, for every finite list $R_1,\ldots,R_m$,
joint absolute normality holds exactly when

~~~math
 \sum_{j=1}^m l_j R_j\notin E_f
 \quad\text{for every }0\ne l\in\mathbb Z^m.
~~~

Sufficiency follows by testing each character at frequency one on the
corresponding sum. Necessity follows because a joint uniform law makes
every nonzero integer projection uniform, by testing all nonzero multiples
of that character. A failing projection need not fail at frequency one.
Clearing denominators in the coefficients converts rational dependence
to integer dependence. For the square example every finite subtuple of
$X,X^3,X^4,X^5,\ldots$ passes by distinct monomial degrees. Repeated
entries would fail. The pair $X,X+X^2$ passes separately and fails
jointly. With $f=t^2+t$ **all** positive powers pass separately but the
first two fail jointly. In the single-branch law further prescribed
nonconstant failures occur exactly for maps rational-affinely related
to $f$. See [Several](Several.md) for independent failures.
