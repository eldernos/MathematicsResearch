# Phase 88 B · Review of the full basis spread

**Verdict — proved as written in base two.** For each fixed
$x=\log(a/c)$ with distinct positive integers $a,c$, the revised
separation excludes $m$ suitably spaced exceptional integer shifts
above the stated $D$-dependent cutoff, for every sufficiently large
integer $d$ and every integer $D\ge1$. The total exceptional
logarithmic length is $O(d^2(\log d)^2)$. The fixed and moving counts
in Spread follow, including uniformity in the specified depth range.
The proof needs no weakening. The replacements below make the
rounding, onset and projective arguments explicit.

Separate agent review with the candidate proof visible. I read
[AGENTS](../../AGENTS.md), [dispatch B](../../docs/phase88-dispatch.md#b--interpolation-determinants-and-the-cost-of-exceptions),
[Spread](../../notes/phase88/Interpolation/Spread.md),
[Frequency](../../notes/phase87/Visits/Frequency.md),
[RationalLogs](../../notes/phase87/Visits/RationalLogs.md) and the
Phase 87 [interpolation](../phase87/A2-interpolation.md),
[determinant](../phase87/A2-determinant.md) and
[full](../phase87/A2-full.md) reviews at
fe8569cf5997fe8391a0ee6a9226246f2d6da839. The proof-note blobs in
the order Spread, Frequency, RationalLogs are 5052a56fb4c4,
454247c38e13, 48052d999c99. Mathematical evidence remains
**Paper proof**. The control below is a **Finite certificate**.
Cross-model review is not independent human peer review.

| Obligation | Status | Decisive check |
| --- | --- | --- |
| Ordered bases and coloop exclusion | Passed | One paying cut per forward basis index and no coloop in the logarithm frame on a varying component |
| Weighted length, curves and jets | Passed | Independent transversality for each basis, repeated derivative component and ordinary ideal powers |
| Determinant bounds | Passed | Different label sets for the two expansions, fixed-tuple height limit and positive margin after rational row clearing |
| Cutoffs and packing | Passed | Uniform in the common multiplier with disjoint run pieces and one common cover |
| Fixed and moving counts | Passed | The cutoff grows subexponentially on the working logarithmic scale |
| Finite control | Passed in the stated range | Exhaustive small ordered lists with failure cases |

## B1 · Normal spaces and jets

For each cut $j<m$, let $P_j,S_j$ be the spans of the prefix
through $j$ and the suffix after $j$. The forward greedy basis
$B$ contributes $\dim P_j$ indices to the prefix and the reverse
greedy basis $A$ contributes $k-\dim S_j$. Their prefix count
difference is $\dim(P_j\cap S_j)$. For $j\in B$, deletion
preserves rank, so write $e_j=p+s$ with $p$ in the earlier
prefix and $s\in S_j$. Acceptance forces $s\ne0$, and
$s=e_j-p\in P_j$. The final index cannot be accepted, since
its suffix is zero. Thus every forward basis index pays a cut.
Positive indices spanning ensures $0\notin A$ and is already
implied by absence of coloops. Summing gives index spread at
least $k$. Telescoping $\log u_i$ weights each cut by its
increment $>\log R$, giving a strict product ratio greater
than $R^k$. The argument includes repetitions and loops.

On the smooth open part of a reduced component $Z$, if $Y$
varies then $dY|_{TZ}\ne0$ generically. Subtracting a suitable
tangent vector from any ambient vector leaves a vector in
the span of the positive directions. These directions
therefore span the normal quotient. At positive index $i$
the dual covector to the frame is $dX_i-dY/Y$. The retained
directions span its ambient kernel, so $i$ is a coloop in
the quotient precisely when the covector annihilates $TZ$.
All deletion ranks can be taken on one common smooth open
by the minors criterion. A generic coloop would give
$dX_i=dY/Y$ in the function field. In characteristic zero
the differential criterion gives algebraic dependence of
$Y,X_i$. On a chart with $Y$ one coordinate we have
$X_i=\log Y+c_0$ for a local branch. A nonzero dependence
polynomial would give $Q(e^z,z+c_0)=0$ on a disc and hence
on the complex plane. Writing this as
$\sum_j p_j(z)e^{jz}=0$ and dividing by the largest exponential
with a nonzero coefficient forces that polynomial to tend
to zero on the positive real axis. This is impossible. The
argument includes the case in which the image of $D_0$ is
zero, without a separate tangent-flow branch.

In (5) the reverse basis consists of positive directions
$D_i=\partial_{X_i}$ and serves as the coordinate slice.
The forward basis serves as the flow directions. With
$u_0=v_0$ and $u_i=w_i$ for $i>0$, the actual quotient is

~~~math
 \frac{\prod_A w_i}{\prod_B v_i}
 =\theta^{|B\cap\{1,\ldots,m\}|}\frac{\prod_A u_i}{\prod_B u_i}
 >(R\theta)^k.
~~~

For $R=2m(m+2)/(\sigma\theta)$, $k!\le m^k$ yields the
contradiction to (5). The $w_1>Rw_0$ part of the stated
spacing can be kept for compatibility. The contradiction
uses $w_1>Rv_0$. Darling §3 Lemma 2 already uses the all-pairs
normal comparison and an oriented single exchange between
frames agreeing at positive indices. Its separation condition
contains its whole comparison constant $M$. Spread proves
that every projected frame element can be deleted, then
uses the $k$ cuts to take a $k$-th root of the multiplicity
loss. This step uses the particular logarithm flow and
supplies its own rigidity proof. [Darling, 2612.03143v1, §3](https://hexagonmath.org/pdf/2612.03143v1#page=3).

For the transverse estimate take a general smooth point
away from other components. The coordinate slice cuts an
isolated zero. The map from a smooth patch of $Z$ and the
$B$ flow times is a local coordinate map. These times
restrict to coordinates on the slice, since the kernel of
their differential is $TZ$. Low-weight coefficients vanish
as functions on the patch, so substituting the point of
$Z$ as a function of the slice times preserves the cutoff.
Floors of points in the open simplex give the lower length
bound $\delta^k/(k!\prod_B v_i)$. Choose $k$ constant
combinations successively avoiding all remaining
positive-dimensional local components, so the isolated
quotient can only enlarge. Translate the origin and clear the
degree weights by $b_0\in\mathbb Z_{>0}$. The substitution
$s_i=z_i^{b_0w_i}$ gives ordinary degree at most $b_0T$ and
multiplies the isolated local length by $\prod_A b_0w_i$ by
freeness on the monomial remainders in the completed rings.
Bézout bounds the length upstairs by $(b_0T)^k$. This gives
exactly (5) with one factorial from the lower bound.
[Verschelde, slide 5](https://homepages.math.uic.edu/~jan/Talks/uwo.pdf#page=5).

For a hypothetical violating curve, the first strict margin
gives a polynomial of $W$-degree at most $T$ and local order
at least $(1+3\sigma)T$. The fields preserve degree and
spend at most their local weights. For derivatives of cost
$\le\sigma T$ the required zero sum
$(1+2\sigma)T\sum h_P$ exceeds the pole bound $T d_W$,
forcing them to vanish on the curve. Components containing
the curve at levels $0$ through $m+2$ have dimensions in
$[1,m]$. An adjacent plateau gives the extra
$\delta=\sigma T/(m+2)$ needed in (5) by commutation.
Varying $Y$ contradicts the spread. If $Y$ is constant, at
most one centre lies on the fibre. Any nonconstant $X_i$
has total pole order equal to its total zero order after
subtracting $c_{ji}$, and this is at least $v_i\sum h_P$.
This proves (6) there by $1/\theta>1+\sigma$.

For projective transference, denote the common integral
multiple of the weights by $Q_0$. The constant monomial and
pure powers give degree $Q_0d_W$ on the normalized curve.
Truncating the logarithm preserves the completed ideal
since $t^{Q_0/v_0}$ is a generator. Its order on each
normalized branch is $Q_0 h_P$. The strict transforms
satisfy the nef test by (6), curves at infinity miss the
centres, and $-E$ is relatively ample on the contracted
curves. With $A=p^*L$ and $bA-E$ ample for large integral
$b>1$, the exact combination is

~~~math
A-E=\frac{b-1}{b(1+\sigma)-1}\,[A-(1+\sigma)E]
     +\frac{\sigma}{b(1+\sigma)-1}\,[bA-E].
~~~

It is ample by the nef and ample sum criterion. The degree-one
Noetherian Rees algebra as its own graded module gives
$p_*\mathcal O(-nE)=I^n$ eventually on a finite affine cover.
Projection formula and degree-one Leray inject downstairs
first cohomology into the upstairs group, which vanishes by
Serre. Sections therefore fill the quotient by $I^n$.
Ambient Serre vanishing lifts them to degree-$n$ polynomials
in the monomial coordinates. Since the completed ideal
$I^n$ has weight at least $H=nQ_0$, that quotient maps onto
the low-weight jet quotient. Arbitrarily large such $H$
suffice. [Stacks, blow-ups](https://stacks.math.columbia.edu/tag/01OF),
[Stacks, Lemma 30.14.3](https://stacks.math.columbia.edu/tag/01YR),
[Lazarsfeld, Corollary 1.4.10](https://www.math.stonybrook.edu/~roblaz/Reprints/Laz.PAG.Chapt1.pdf#page=49).

## B1 · Cutoff and determinant

Keep the §4 parameters and write $t=t_0$.
Take $R_d=10R$ and $U_d=10R(1+w_0+v_0+K)t^{-10}$.
There is $d_0(x)$ such that for all integers $d\ge d_0(x)$
and $D\ge1$, the set
$\{v\in\mathbb Z_{\ge1}:\|D2^v x\|\le2^{-v/d}\}$ contains
no $m$ shifts with $v_1\ge U_d(1+\log D)$ and
$v_{i+1}\ge R_d v_i$. The cover above this cutoff uses at
most $m-1$ intervals $[a,R_da)$.

Replace the rounding sentence in Spread by the explicit
bounds

~~~math
\frac{w_{i+1}}{w_i}\ge5\log(2)R>R,\qquad
w_1\ge\log(2)U_d(1+\log D)>R\max(w_0,v_0).
~~~

They follow from $v_i\log 2\le w_i\le2v_i$. The same
estimate gives
$(1+\log D+\log K)/w_*\le t^{10}/(10R\log 2)$.
The factor ten is slack before rounding. Since $\theta$
stays away from zero and $\sigma^{-1}=20(m+1)$, $R=O(m^3)$
and $\log R_d=O(\log d)$. Controlling the onset additionally
uses $\log w_0,\log K,|\log v_0|=O(mt)$, giving
$\log U_d=O(d\log d)$.

Fix the entire proposed tuple before choosing $H$. The
truncated-log translation and its inverse preserve the
jet filtration since $v_0T_i\ge Fw_i>w_i/\theta$. In (10)
the limiting small-label proportion is $2(m+1)KA^m$
and the collision parameter tends to
$\eta^2(B/A)^m/(2(m+1))$. The integer-label count keeps
both the centre and the binomial index via
$K(1+\lfloor H/w_0\rfloor)N_A$. With $S=A+2t^2$ the
deficits from one for $CB,B/(C\theta),CA,A/B$ are
$t^2/S$, $(1+C)t^2/(S+Ct^2)$, $2t^2/S$ and $t^2/B$.
Each deficit is eventually at least $t^2/2$. Each ratio
raised to $m$ is at most $t^{50}$, so the small proportion is
$o(\eta)$ and the collision parameter diverges. The
volume margins are $(1+3\sigma)^{m+1}/2<1$ and
$(1+\sigma)\theta<1$ since $\sigma=o(t)$. With the same
parameters and $m\to\infty$, imposing $m=O(t^{-2})$
keeps $(CA)^m$ bounded below and the first limiting
proportion then grows with $m$. This is a failure of
that substitution in (10).

For the integer determinant, scale columns by $q^\alpha$
and rows by $D_H/q^\beta$. The lcm recursion works because
each prime power newly occurring between $\lceil n/2\rceil$
and $n$ supplies its prime through the central binomial
coefficient. Induction from $n=1$ gives the bound $4n$ on
the log lcm, and $T_i-1<Fw_i/v_0$ implies
$\log D_H\le4HFm/v_0$. Each row is now a sum of integer
vectors with labels $(j,a',l)$ and scalar factors divisible
by $q^{a'-\beta}$. Equal labels give identical vectors and
kill a term. Large labels have $e(a')\log2\ge AH-H/w_*$
since each $w_i$ is rounded up by less than one. The common
two-adic exponent is at least
$(1-\eta)M(AH-H/w_*)/\log2-\sum e(\beta)$,
rounded up and bounded below by zero. Undoing the row
scaling cancels the subtracted row exponents from the
powers of two. The remaining common multiplier cost
is at most $MH\log D/w_*$ by the column products. For
$x=\log(a/c)$ the additional row factor is $c^{j h_*}$,
leaving the integral vector factor $a^{jh}c^{j(h_*-h)}$.
Its normalized cost is at most $K\log c/w_0$. It consumes
none of the common divisibility.

For the analytic upper bound use the exact signed identity
$jp_i/q_i+G_i=z_j+\epsilon_{ji}+\tau_i$, where
$z_j=jx+\log(1+t_{\rm loc})$,
$\epsilon_{ji}=j(p_i/q_i-x)$ and
$\tau_i=G_i-\log(1+t_{\rm loc})$. This step uses the
initialized identity $e^{z_j}=y_j(1+t_{\rm loc})$.
The order of $\tau_i$ is at least $T_i$, so the coefficient
constraint forces $w\cdot\gamma\le H/F$ for each live
remainder index. Its absolute value on the half circle
is at most $\log 2$, and the signed centre error has
$|\epsilon_{ji}|\le K e^{\nu-\nu w_i}$. With the binomial
cost at most $4^{H/w_*}$ these give the scalar exponent
in §4, retaining $-\nu w\cdot(a'-\beta)$.

On the circle of radius $C_xK$, $C_x=4(1+|x|)$, the
entire functions of §4 are bounded by
$\exp(H(C_xK/w_0+\log(2C_xK)/w_*))$.
On the half circle $|z_j|<C_xK/2$, producing the geometric
factor $2^{-l}$ after Taylor expansion. Now vector labels
are $(a',l)$ without a centre index, because the centre
only affects the scalar. If at most $\eta M$ rows use
small $a'$, the raw saving is
$\nu MH(A(1-\eta)-\theta)$ by the row-weight cutoff.
Otherwise $\sum l\ge(\eta^2M^2/N_A-M)/2$ by minimizing
the sum of distinct nonnegative indices for each small
$a'$. Half the decay gives a saving greater than $2MH$
for large $H$ by (10). The remaining geometric factor
is absolutely summable. The factorial and finitely many
polynomially bounded row choices contribute $O(M\log H)$
to the log at fixed tuple, since $M=O(H^{m+1})$.
The normalized analytic costs before this vanishing error
are $\nu/F$, $2\log 2/v_0$ for the two coefficient
extractions, $C_xK/w_0$ for the entire-function radius,
and $[\log(8C_xK^2)+\nu]/w_*$ for the two binomial and
size contributions. At $C_x=4$ these are (12).

Writing $X=A(1-\eta)$, the exact lower-minus-upper
margin before costs in the second branch is

~~~math
\nu(X-\theta)-(1-X)=92t^2-694t^3+496t^4-400t^5.
~~~

The other branch has margin $1+X$. All costs in (11)
and (12), including the rational-centre changes, total
$o(t^2)$ after sending $H\to\infty$ at fixed tuple:
$\nu/F=O(t^3)$, the $w_*$ losses are $O_x(t^{10})$,
$K/w_0=O(t^{50})$, and the $v_0^{-1}$ losses are
$O(Fm t^{50})$. Thus a common large-$d$ onset works for
all $D$ and tuples. The height onset can depend on the
tuple and disappears in the contradiction.

For the exception bound one can also take any integer
observation radix $b\ge2$. Set $q_i=Db^{v_i}$ and
$w_i=\lceil v_i\log b\rceil$. Then
$w_{i+1}/w_i\ge10R\log b/(1+\log b)>R$ and the same
lower bound holds for $w_*$. The common divisor is a
power of $b$, including when $b$ is composite. The
division and multiplication by $\log b$ cancel in
(11), and the analytic error bound is unchanged.
The centres remain $(a/c)^j$. The orbit packing
below uses the binary return decomposition.

## B2 · Packing and optimization

At depth $i$ the miss trajectory has spacing $u=2^i$
and slope $b=2^u$. Before the first return it uses an
initial left and subsequent right run. At positive
remaining depth $k$ the return is in $(\ell,1/2)$ with
$\ell=b(1-h_b(k))>1/(b+1)$. From $(\ell,b/(b+1)]$
the next point is at least $b/(b+1)$ and the following
point, if present, lies again in $(\ell,b/(b+1)]$.
The affine map $z=(b-(b+1)w)/(b-1)$ conjugates the two
steps to $F_{b^2}$ on the sampled trajectory. The upper
cutoff for $z$ comes from the recurrence at $w=\ell$.
At depth zero a right point must be last. Thus there
are at most $2(r+1)$ runs. An $a'$-sample run starts
within $2^{-u(a'-1)}$ of its branch fixed point. Undoing
the affine contractions and signed fold uses the same
multiplier $D=2(2^{2^{r+1}}-1)$ in every run and gap.
This reproduces (2) and (2a) for either sign of $x$.

Take $P\ge\max\{U_d(1+\log D),d(2^r+\log_2D)\}$.
A small run has $ua'<v/d+u+\log_2D\le2v/d$, so its
log length is at most $2/d$. For a large run,
$h=\lfloor(v+ua'-u-\log_2D)/(1+1/d)\rfloor\ge v$.
The integer $2^{z-v}P_v$ in (2a) witnesses every shift
$v\le z\le h$, including unsampled shifts. The endpoint
satisfies $v+ua'<(1+1/d)(h+1)+v/d\le4h$ for $d\ge2$.
The intervals $[a,4R_da)$ from the common exception
cover thus cover all large runs, including the segment
beyond each final exceptional integer. Clip the overhang
to the actual miss interval. The pieces are disjoint and
their total logarithmic length is at most $m\log(4R_d)$,
even if one crosses several cover intervals. This is
$O(d^2(\log d)^2)$ with the spread.

For $r=3$, $\log P=O(d\log d)$ at the least allowed
integer $P$. Each gap above $P$ pays at most $17/d$
before the exceptional charge. The parts below $P$ cost
at most $\log P$ in total, including the initial part
of the single crossing gap. Take
$d=\lceil\max(d_0(x),68/e,2)\rceil$. A gap
with $g_j/n_j>e$ has $\ell_j>\log(1+e)\ge e/2$ for
$0<e\le1$, leaving at least $e/4$ after the small-run
charge. This proves the stated
$O_x(e^{-3}\log^2(2/e))$ tail uniformly in the number
of gaps examined. Infinitely many hits follow since
arbitrarily long hit-free tails would violate the
packing bound at fixed $d,r$.

Put $L=\log N$ and $d=\lfloor\lambda\sqrt L/\log L\rfloor$.
Then the budget is $O(\lambda^2L)$ and
$\log U_d=O(\sqrt L)$. For fixed $0<\rho<1$ and
$2^r\le N^\rho$, $\log D=O(2^r)$ gives both cutoffs
$N^{\rho+o(1)}$ uniformly in $r$. They are below
$P=\lceil N^{(1+\rho)/2}\rceil$ eventually. In $[P,N)$
the at most $H_r+1$ strings of misses pay
$4(r+1)(H_r+1)/d$ for small runs and hit units cost
at most $H_r/P$. The length available is
$(1-\rho)L/2+o(1)$. Choose $\lambda$ so the common
budget is at most $(1-\rho)L/4$ eventually. With
$P\ge d$ and $r+1=O(L)$ this gives
$H_r+1\gg_{x,\rho}L^{3/2}/((r+1)\log L)$, with the
right side diverging uniformly. The same calculation
at fixed $r$ on $[\lceil\sqrt N\rceil,N)$ gives
$L^{3/2}/\log L$. Here fixed level means $c_r$ for
fixed $r$, in particular $c_3=106/257$. For tolerance
$\epsilon$ at the limiting lower threshold take the
first dyadic $2^r\ge1+\log_2(1/\epsilon)$. The height
loss is less than $\epsilon/4$. The depth costs
$O(\log L)$ at $\epsilon=N^{-A}$ and $O(L)$ at
$\epsilon=2^{-N^\delta}$ for $\delta<\rho$. This proves
the stated orders $L^{3/2}/(\log L)^2$ and
$\sqrt L/\log L$. These are interior-interval counts
with overshoots allowed. [Moving, threshold identity](../../notes/phase86/Logarithm/Moving.md#the-benchmark-and-the-increment).

## B3 · Direct starting scale

Suppose $T\to\infty$ and $T=o(L)$. Put
$P=\lceil Ne^{-T}\rceil$, $y=Ne^{-2T}$ and choose the
first dyadic $2^r\ge1+y$. It is less than $2(1+y)$ and
the tolerance can be $\epsilon=2^{-y}$. With
$d=\lfloor\lambda\sqrt T/\log T\rfloor$ the cutoffs obey

~~~math
 \log(U_d(1+\log D))\le L-2T+O(\sqrt T+1),\qquad
 \log(d(2^r+\log_2D))\le L-2T+O(\log T+1).
~~~

Both precede $\log P=L-T+o(1)$ and the window length
is $T+o(1)$. The common budget is $O(\lambda^2 T)$,
so for small fixed $\lambda$,
$H_r+1\gg_x T^{3/2}/((r+1)\log T)$.
Here $r+1\asymp L$. For example $T=L^{2/3+\zeta}$
with fixed $0<\zeta<1/3$ gives a divergent count of
order at least $L^{3\zeta/2}/\log L$, covering the
dispatch's $T=L^{4/5+\varepsilon}$. If the bound on
$H_r+1$ stays bounded, the possible endpoint miss
string can absorb it in this calculation. The
separated-tuple argument uses the initialized
exponential identity. An ordinary irrationality
measure alone allows the sparse Kempner visits and
the shifted-history controls. [Frequency §§1 and 6](../../notes/phase87/Visits/Frequency.md#1-sharpness-control).

## Finite control and replay

[Checker](../../notes/phase88/Interpolation/spread_check.py) ·
[Expected output](../../notes/phase88/Interpolation/spread_expected.txt).
The checker exhausts 37,448 ordered lists of lengths
1 through 5 over $\mathbb F_2^3$. It enumerates maximum
independent subsets by testing every nonempty subset
sum, independently of its greedy span implementation.
For each of 11,550 admitted positive-rank lists without
a coloop it compares the greedy bases to the enumeration,
checks both counts at every cut and checks the index
and product spreads. There are 1,330 admitted equality
cases in the index bound. Consecutive parallel pairs
also attain equality in rank three at length six. The
negative cases cover a positive coloop even when positive
indices span, a necessary index zero without positive
spanning and equality in the product bound at weak ratios.

Both invocations exited zero in a clean temporary
directory on Hail over SSH with Python 3.14.4 and
matched the expected bytes.

~~~sh
python3 -I -B spread_check.py > ordinary
python3 -I -B -O spread_check.py > optimized
cmp ordinary spread_expected.txt
cmp optimized spread_expected.txt
sha256sum spread_check.py spread_expected.txt ordinary optimized
~~~

Source SHA-256 f1520263c7545825a7dbe535ba7601ffc6e1aed92e55063ef731e28a1314fc84.
Fixture and both outputs SHA-256
08a3ebce2d812c8c7c8b90e3c4e0de95043b23ba16535af36aa53f1610b86ed6.
