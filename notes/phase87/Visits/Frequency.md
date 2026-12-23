# Counting fixed binary visits to ln 2

**Paper proof.** See the [interpolation](../../../reviews/phase87/A2-interpolation.md), [determinant](../../../reviews/phase87/A2-determinant.md) and [full](../../../reviews/phase87/A2-full.md) reviews. Cross-model review is not independent human peer review. Write $x=\ln 2$, $y_n=\|2^n x\|$
(distance to the nearest integer), $c=106/257$ and
$V(N)=\#\{0\le n<N:y_n\ge c\}$. Logs without a base are natural.
For all sufficiently large integers $N$ the bound obtained here is

~~~math
 V(N)\gg \frac{(\log N)^{5/4}}{(\log\log N)^{3/4}}.
 \tag{1}
~~~

In particular any exponent $1+\eta$ with $0<\eta<1/4$ works.
Each visit forces $\|3\cdot2^n x\|=3y_n-1\ge61/257$. This is one
interval test. No positive power of $N$, positive lower density,
or specified recurrent ternary digit is proved.

[Phase 86, Literal §1](../../phase86/Logarithm/Literal.md) gives order
at least $\log N$ by an ordinary irrationality measure, and divergence
after division by $\log N$ with a provisional input S.
[Moving](../../phase86/Logarithm/Moving.md) and its
[audit](../../../reviews/phase86/F-moving.md) treat a changing threshold.
Here the gain comes from counting **separated** good rational
approximations. We bound how much logarithmic time exceptional waits
can occupy, without bounding the last exception for a given accuracy.

**Dependencies and priority.** The argument develops the methods of
[OpenAI, §§2–4](https://github.com/openai/math/tree/main/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026),
[Liu, Jiang and Zhang, Part I](https://arxiv.org/pdf/2610.10192v3#page=3),
[Yu, §3](https://hexagonmath.org/pdf/2612.00356v3#page=10) and
[Krisman, §§2–5](https://hexagonmath.org/pdf/2612.00426v1#page=4).
These are preprint methods. In particular the moving centres, twisted
integer rows, common-base divisibility and analytic collisions are
theirs. We prove the needed versions below, using classical algebraic
geometry and complex analysis. No unrefereed theorem is assumed in
(1). Darling had already obtained the same exponents for digit changes
of π, uniformly in every integer base
([16 December 2026, Theorem D and §3, Lemma 2](https://hexagonmath.org/pdf/2612.03143v1#page=3)),
and for binary digit changes of the lemniscate period
([20 December 2026, Theorem 1](https://hexagonmath.org/pdf/2612.05088v1#page=1)).
His basis exchange permits geometric separation in place of products
of earlier weights. We give the argument for moving logarithm centres
and count a stronger interval event. We claim no priority for the
exchange or the exponents. We also keep the
dimension, fixed denominator factor and exception count quantitative.
No priority claim or new Lean verification. Cross-model review is
not independent human peer review.

## 1. Sharpness control for an ordinary measure

Let $\kappa=\sum_{j\ge0}2^{-2^j}$. For a shift $n$ let $D$ be the next
one position, the least power of two strictly above $n$. The fractional
part is $2^{n-D}$ plus a positive tail less than $2^{n+1-2D}$.
For $n=D-1$ its distance tends to $1/2$, and otherwise its distance
is at most $1/4+o(1)$. Thus for each fixed $1/3<c'<1/2$ there are
$\log_2 N+O_{c'}(1)$ visits at level $c'$ before $N$, one per late
power $D\le N$. For $P\in\mathbb Z,Q\ge1$ now choose the least power
of two $D$ with $2^D>4Q$. The truncation through $D$ has odd numerator
over $2^D$, so differs from $P/Q$ by at least $1/(Q2^D)$. Its tail is
less than $2\cdot2^{-2D}<1/(2Q2^D)$. Since $2^{D/2}\le4Q$,
$|\kappa-P/Q|>1/(32Q^3)$.

Even the [published exponent 3.57455391, Theorem 1.1(1)](https://www.impan.pl/shop/publication/transaction/download/product/82234#page=2)
therefore cannot by itself improve the order. The stronger
[GF-28 control](../../phase22/classical-targets-and-recon.md) has
$\|Q\kappa\|\ge1/(8Q)$ and exponent two. For the source distinction,
[Shallit, Theorem 11 and following example](https://cs.uwaterloo.ca/~shallit/Papers/scf.pdf#page=8)
gives partial quotients at most two for $2\kappa$ (the initial theorem
has base at least three). Hence $\|2Q\kappa\|\ge1/(4Q)$ by the
continued-fraction bound, which suffices. This says nothing about
optimality of a moving deadline.

## 2. Exact averages and the initialized approximation problem

Enumerate consecutive hits from any positive hit as
$n_1<n_2<\cdots$, $g_j=n_{j+1}-n_j$, $l_j=\log(1+g_j/n_j)$.
The [ordinary waiting bound](../../phase86/Logarithm/Moving.md) gives
infinitely many hits and $l_j\le L$ for some fixed $L$. Both facts
also follow below without using that bound. Two exact
identities are

~~~math
 \sum_{j\le J}l_j=\log(n_{J+1}/n_1),\qquad
 \sum_{j\le J}g_j=n_{J+1}-n_1 .
~~~

Thus $V(N)/\log N\to\infty$ iff $J^{-1}\sum l_j\to0$, and
$\liminf V(N)/N>0$ iff $\limsup J^{-1}\sum g_j<\infty$.
Indeed on $n_J<N\le n_{J+1}$ the numerator is $J+O(1)$ and each
ratio is smallest at the right endpoint. Likewise $V(N)\gg f(N)$
for increasing unbounded $f$ iff $f(n_{J+1})=O(J)$.
With $B_J(e)=\#\{j\le J:g_j>e n_j\}$,

~~~math
 \log(1+e)B_J(e)\le\sum_{j\le J}l_j
 \le J\log(1+e)+L B_J(e).
~~~

Hence zero log mean is equivalent to $B_J(e)=o(J)$ for every fixed
$e>0$. Bounded ratios alone allow $B_J(e)=J$, as in §1 after a
late start for $e<1$. Below we get a bound uniform in $J$ that is
polynomial in $1/e$ up to logarithms.

Here is the exact orbit reduction. Set $h_b(0)=b/(b+1)$ and

~~~math
 h_b(r+1)=1-\frac1{2b}+\frac{b-1}{b(b+1)}
 (h_{b^2}(r)-1/2),\qquad c_r=h_2(r)/2 .
~~~

Then $c_3=c$. In a consecutive miss interval $[p,t]$ at level $c_r$,
$2y_n$ follows $F_2(w)=2\min(w,1-w)$ below $h_2(r)$. At depth $i$,
spacing $u=2^i$, slope $b=2^u$, remaining depth $k=r-i$, consume the
initial left run ($w<1/2$) then the right run. At $k=0$ a right point
must be last. Otherwise at the first return left take every other
sample starting with that return. Indeed $\ell=b(1-h_b(k))$ lies
strictly between $1/(b+1)$ and $1/2$ by the recurrence
($b/(b+1)\le h_b(k)<1$ by induction). The return lies in
$(\ell,1/2)$, and from $(\ell,b/(b+1)]$ the next value is at least
$b/(b+1)$ and the one after that lies back in this interval whenever
present. The coordinate $z=1/2+(1/2-w)(b+1)/(b-1)$ there evolves by
$F_{b^2}$ and stays in $[0,h_{b^2}(k-1))$ by substitution. In particular
there are at most $2(r+1)$ nonempty runs, even allowing an initial
left run at each depth.

A run of $a$ samples starting at $v$ advances to $v+ua$, the next
start or an endpoint at least $t+1$ (the final unsampled gap is
shorter than $u$). The first value is within $2^{-u(a-1)}$ of
the branch fixed point $0$ or $b/(b+1)$ by expansion. Invert the
previous changes by $w=b/(b+1)-(b-1)z/(b+1)$ at their respective
slopes, halve and choose the actual sign at the nearest integer.
The contractions give

~~~math
 |x-P/(D2^v)|\le 2^{-v-ua+u},\qquad
 D=2\prod_{i=0}^r(2^{2^i}+1)=2(2^{2^{r+1}}-1).
 \tag{2}
~~~

The numerator uses the actual integer part and branch centre. No
coprimality is needed. For $r=3$, $D=131070$. In particular for
$b'=ua$ and every integer $z\ge v$ the same approximation gives

~~~math
 |D2^z x-2^{z-v}P|\le 2^{z-v-b'+u+\log_2 D}.
 \tag{2a}
~~~

The cost $\log_2 D$ is essential when clearing (2). The next sections
control the joint occurrence of runs with $ua\ge v/d+u+\log_2 D$.

**Separate conditional comparison.** [Krisman, Theorem 1.2, p. 2](https://hexagonmath.org/pdf/2612.00426v1#page=2)
is treated as unrefereed External input S. It asserts the lower bound
$q^{-1-\epsilon}$ (strict) for every integer numerator and every
sufficiently large positive denominator supported on a fixed finite
prime set, for each $\epsilon>0$ and fixed $u'\log s+v'$ with
$s>0$ rational other than one, $u'\ne0,v'$ rational. Use $(1,2,0)$
in the order $(u',s,v')$, the primes of $2D$, and $\epsilon=1/(2d)$.
For fixed $r,d$ this excludes (2) with $ua\ge v/d+u+\log_2 D$ eventually.
Consequently $g_j/n_j\to0$, giving the superlogarithmic count and
divergence of counts in every fixed proportional window by subdivision.
This use of S supplies no polynomial estimate for $B_J(e)$.

## 3. Interpolation at geometrically separated weights

We give details because a successive, unspecified threshold would
lose the rate. Fix integers $m,K\ge1$, positive rational weights
$w_0,v_0,w_1,\ldots,w_m$ and rational $0<\theta<1$. Put
$v_i=w_i/\theta$ for $i>0$, $W=(w_0,w)$ and $V=(v_0,v_1,\ldots,v_m)$.
Use $\theta$ here only for the weight ratio. Suppose for rational
$\sigma>0$ that

~~~math
 (1+3\sigma)^{m+1}K(w_0/v_0)\theta^m<1,\qquad
 (1+\sigma)\theta<1.
~~~

Put $C_*=\max_{1\le k\le m}2k!((m+2)/\sigma)^k$ and
$L_*=2C_*\theta^{-m}$. Require only

~~~math
 w_1>L_*\max(w_0,v_0),\qquad w_{i+1}>L_*w_i .
 \tag{3}
~~~

At the $K$ points $(y_j,c_{j1},\ldots,c_{jm})$ take arbitrary complex
$c_{ji}$ and distinct nonzero $y_j$. For arbitrarily large integers
$H$ the polynomials in $Y,X_1,\ldots,X_m$ of $W$-degree at most $H$
prescribe **all** coefficients of $V$-weight $<H$ independently at
these points in the expansions

~~~math
 Y=y_j(1+t),\qquad X_i=c_{ji}+\log(1+t)+u_i.
 \tag{4}
~~~

Only the existence of such $H$ after the points are fixed is needed.

### A transverse estimate

Work where $Y\ne0$ with commuting fields
$D_0=Y\partial_Y+\sum_i\partial_{X_i}$, $D_i=\partial_{X_i}$.
Let $T$ be a positive integer. Suppose $Z$ is an irreducible component of the zero set of polynomials
of $W$-degree at most $T$, of codimension $1\le k\le m$. Suppose also
that every derivative of each equation by these fields of cost
$V\cdot\gamma<\delta=\sigma T/(m+2)$ vanishes on $Z$. At a general
smooth point let $A$ be any $k$ coordinate directions and $B$ any
$k$ frame directions whose respective images are bases modulo the
tangent space. Then

~~~math
 \prod_{i\in A} w_i\le k!((m+2)/\sigma)^k\prod_{i\in B}v_i .
 \tag{5}
~~~

Indeed slice by the affine coordinate $A$-plane through the point.
It cuts out an isolated zero locally, by transversality and avoidance
of other components. Local analytic coordinates consist of a point
of $Z$ and flow times along $B$, by the inverse function theorem.
The flow times restrict to coordinates on the slice. Taylor expansion
along the commuting flows has no monomials in the times of cost
below $\delta$ for **any** nearby initial point on $Z$. Substituting
the initial point as a function of the times on the slice preserves
this vanishing. Thus the local quotient length is at least the count
of monomials of cost below $\delta$, at least
$\delta^k/(k!\prod_B v_i)$ by covering the simplex with unit cubes
based at coordinatewise floors.

For the upper bound take $k$ generic linear combinations still
isolating this zero. At each step avoid vanishing identically on
any positive dimensional local component remaining, possible since
the common zero is isolated. This can only increase length. Translate
the slice origin to the point, multiply all degree weights and $T$
by an integer $a$ making them integral, and substitute
$s_i=z_i^{a w_i}$ for its translated variables. Each equation now
has ordinary degree at most $aT$. The local length multiplies by
$\prod_A(a w_i)$ by freeness with the monomial remainder basis in
the completed rings. The [isolated-zero Bézout bound](https://homepages.math.uic.edu/~jan/Talks/uwo.pdf#page=5)
with multiplicities gives at most $(aT)^k$ upstairs. This proves (5).

### Why one exchange suffices

Compare [Darling, §3, Lemma 2](https://hexagonmath.org/pdf/2612.03143v1#page=3).
Here the two frames share their positive directions and the zeroth
direction follows the logarithm flow.

If $Y$ varies on $Z$, its differential on $Z$ is generically nonzero.
The positive coordinate directions therefore span the normal quotient.
Choose a basis $A$ from them. If the image of $D_0$ is generically
nonzero, replace any member $i$ of $A$ having nonzero coefficient
in that image by $D_0$ to obtain $B$. The ratio in (5) is then
$\theta^{k-1}w_i/v_0>C_*$, impossible.

If $D_0$ is tangent generically, its local flow stays on the smooth
locus for small time at a general point. Thus all defining polynomials
vanish on $(Y e^s,X+s\mathbf1)$ there. Writing each polynomial as
a polynomial in $Y$ shows that each coefficient evaluated at
$X+s\mathbf1$ vanishes identically in $s$. Indeed exponential
polynomials with distinct integer exponents are independent over
polynomials, by letting real $s\to+\infty$ after analytic continuation
and peeling off the largest exponent. Here $Y\ne0$. Hence
the translated arc with $Y$ fixed also lies in the zero set. Locally
the chosen general point lies on the unique reduced component $Z$,
so that arc is on $Z$. In particular $\sum_i\partial_{X_i}$ is tangent, so the positive images sum to
zero. Since they span dimension $k\ge1$, there is a nonbasis positive
image with a nonzero coefficient at a basis member. Exchange the two.
Of these two positive bases use the one containing the larger differing
index as $A$ and the other as $B$. The ratio is
$\theta^k w_{\rm larger}/w_{\rm smaller}>C_*$ by (3). This too
contradicts (5). Thus $Y$ is constant on every such $Z$.
This argument avoids comparing products over arbitrary disjoint
index sets.

### Curves and surjectivity

On the smooth projective model of any irreducible affine curve
$\Gamma$ define $d_W$ as the sum over its points of the maximum
of zero and the pole orders of $Y,X_i$ divided by their respective
weights. On each branch through a centre let $h_P$ be the minimum
of the orders of $t,u_i$ from (4) divided by their respective
$V$-weights, using infinite order for zero. We claim

~~~math
 d_W\ge (1+\sigma)\sum_P h_P .
 \tag{6}
~~~

For constant $Y$ there is at most one centre on the fibre. Take
a nonconstant $X_i$. Its total pole order equals the total zero
order of $X_i-c_{ji}$, proving (6) since $v_i/w_i=1/\theta$.
Curves meeting no centre are automatic.

Otherwise suppose (6) fails. For large $T$ there is a nonzero
polynomial of $W$-degree at most $T$ vanishing to $V$-order at least
$(1+3\sigma)T$ at every centre. Counting simplex lattice points by
volume, the ratio of imposed conditions to unknowns tends to the
first strict product in §3. In local coordinates the fields are
$(1+t)\partial_t,\partial_{u_i}$. They preserve the degree bound
and lower order by at most their cost. All derivatives of cost
$\le\sigma T$ therefore vanish on the curve, since otherwise their
branch zero orders sum to at least $(1+2\sigma)T\sum h_P$, exceeding
their total pole bound $T d_W$.

Take the nested zero sets for derivatives of cost $\le r\delta$,
$r=0,\ldots,m+2$, in $Y\ne0$. Select nested components containing
the curve there, starting at the last set and going backwards.
Their dimensions are between 1 and $m$, so two adjacent ones agree.
The equations of the earlier level and this common component meet
the hypotheses of (5), by commutation. Constancy of $Y$ contradicts
the choice of curve. This proves (6).

For clarity, here is the passage from curves to jets. Choose an
integer $R$ such that all $R/w_i,R/v_i$ including index zero are
positive integers. Embed affine space by all monomials of $W$-degree
at most $R$ including 1 and take its projective closure $X$ with
hyperplane bundle $L$. The constant chart is the original affine
space (all variables occur). The degree of $L$ on the closure of
$\Gamma$ is $R d_W$, since the maximal pole at each branch is
attained by a pure power and 1 prevents common zeros after clearing
maximal poles. Use the ideal $I$ supported at the centres, locally
generated by $t^{R/v_0}$ and $u_i^{R/v_i}$ with the logarithm in
(4) truncated modulo $t^{R/v_0}$. This gives the same completed
ideal as the full series, and its order on a branch is $R h_P$.

On the [blow-up](https://stacks.math.columbia.edu/tag/01OF)
$p:X'\to X$ write $I\mathcal O_{X'}=\mathcal O(-E)$ and $A=p^*L$.
Then $A-(1+\sigma)E$ is nef. On strict transforms this follows
from (6) by pulling back the ideal to the normalized curve, and
curves at infinity miss the centres. On contracted curves $-E$ is
relatively ample. Also $bA-E$ is ample for large integral $b$,
by relative very ampleness and a large twist from the base (equivalently
use global generation of $I\otimes L^{b-1}$ and the product embedding).
Thus $A-E$ is ample as a positive combination of the nef and ample
classes, by [Kleiman's theorem, Lazarsfeld, Corollary 1.4.10](https://www.math.stonybrook.edu/~roblaz/Reprints/Laz.PAG.Chapt1.pdf#page=49).

For large $n$, $p_*\mathcal O(-nE)=I^n$ by the
[graded module theorem on Proj](https://stacks.math.columbia.edu/tag/01YR)
(Lemma 30.14.3) on a finite affine cover applied to the Rees algebra as its own graded module. By projection
formula and the low-degree Leray injection,
$H^1(X,I^n\otimes L^n)$ injects into $H^1(X',\mathcal O(n(A-E)))=0$
by Serre vanishing. Hence sections realize all classes modulo $I^n$,
and by Serre vanishing for the ambient ideal they come from homogeneous
polynomials of degree $n$ in the embedding coordinates. On the affine
chart these have $W$-degree at most $H=nR$. Each local power $I^n$
has order at least $H$, proving the asserted surjection.

## 4. A quantitative exception theorem for ln 2

**Claim.** For every sufficiently large integer $d$ and every
integer $D\ge1$ let

~~~math
 \mathcal E_d(D)=\{v\in\mathbb Z_{\ge1}:\ \|D2^v x\|\le 2^{-v/d}\}.
~~~

There are numbers $m=O(d^2\log d)$, $R_d>1$ and $U_d>1$, independent
of $D$, with $\log R_d,\log U_d=O(m\log m)$, such that no $m$ members
satisfy

~~~math
 v_1\ge U_d(1+\log D),\qquad v_{i+1}\ge R_d v_i .
 \tag{7}
~~~

Consequently all exceptions above this cutoff are covered by fewer
than $m$ intervals $[a,R_d a)$, by taking the least uncovered member
each time. The intervals may start arbitrarily far out. The proof
does not bound the largest exceptional exponent.

### Parameters

Suppose (7) holds. Write $q_i=D2^{v_i}$ and let $p_i$ be the
corresponding integer, so $|x-p_i/q_i|\le 2^{-\nu v_i}/D$ with
$\nu=1+1/d$. In §§4–5 the letters $v_i$ denote shift indices,
**not** the local weights of §3, which will always be written
$w_i/\theta$ for $i>0$. Set

~~~math
 t_0=\frac1{100d},\quad A=1-t_0,\quad B=A+t_0^2,\quad
 C=(A+2t_0^2)^{-1},\quad \theta=C^{-2}+t_0^2,\quad
 \eta=t_0^2,\quad F=t_0^{-3},
~~~
~~~math
 m=\lceil100 t_0^{-2}\log(1/t_0)\rceil,\quad
 K=\lfloor C^m\rfloor,\quad w_0=B^{-m},\quad
 v_0=2K\theta^m w_0,\quad \sigma=\frac1{20(m+1)} .
~~~

Here $t_0$ is a parameter, unrelated to the series variable $t$.
The volume product in §3 is at most $e^{3/20}/2$ and
$(1+\sigma)\theta<1$ for large $d$. The two margins needed below are

~~~math
 \nu(A(1-\eta)-\theta)-(1-A(1-\eta))
   =92t_0^2+O(t_0^3),\qquad
 K/w_0+1/v_0+(CA)^m+(A/B)^m=O(t_0^{40}).
 \tag{8}
~~~

Indeed $\theta=1-2t_0+6t_0^2+O(t_0^3)$ and each of
$CB,B/(C\theta),CA,A/B$ is at most $1-t_0^2/2$ eventually,
with $K\ge C^m/2$. Put $w_i=\lceil v_i\log 2\rceil$,
$w_*=\min_{i>0} w_i$. Take, for example,

~~~math
 R_d=10L_*,\qquad U_d=10 L_*(1+w_0+v_0+K)t_0^{-10},
~~~

using (3). The log sizes follow directly from the factorial bound
in $C_*$ and the definitions. Since $v\log 2\le\lceil v\log 2\rceil
\le 2v$ for $v\ge1$, (7) gives (3), and
$(1+\log D+\log K)/w_*=O(t_0^{10})$.

### Matrix

For $0\le j<K$ use the centres $y_j=2^j,c_{ji}=jp_i/q_i$.
Write $T_i=\lceil F w_i/v_0\rceil$ and take
$G_i(t)=\sum_{1\le l<T_i}(-1)^{l-1}t^l/l$.
Replacing $\log(1+t)$ by $G_i$ in (4) preserves rank, since the
change translates $u_i$ by a series of weight $\ge Fw_i>w_i/\theta$,
and so does its inverse. The rows are indexed by $(j,s,\beta)$ with
$v_0s+w\cdot\beta/\theta<H$. On column $(h,\alpha)$ with
$w_0h+w\cdot\alpha\le H$ use the entry

~~~math
 [t^s u^\beta]\, 2^{jh}(1+t)^h
 \prod_i(jp_i/q_i+G_i(t)+u_i)^{\alpha_i}.
 \tag{9}
~~~

All exponents are nonnegative integers. Let $M$ be the number of
rows. For arbitrarily large $H$ select $M$ columns with nonzero
determinant $\Delta$. For $N_A=\#\{a\in\mathbb N_0^m:w\cdot a\le AH\}$
simplex volumes give, with **all** parameters fixed as $H\to\infty$,

~~~math
 M\sim\frac{K\theta^m H^{m+1}}{(m+1)!v_0\prod_i w_i},
 \qquad N_A\sim\frac{(AH)^m}{m!\prod_i w_i}.
~~~

Thus for large $H$,

~~~math
 K(1+\lfloor H/w_0\rfloor)N_A<\eta M,\qquad
 \frac{\eta^2 M}{H N_A}>100 .
 \tag{10}
~~~

The respective limits after dividing the first left side by $M$
and leaving the second unchanged are $2(m+1)KA^m$ and
$\eta^2(B/A)^m/(2(m+1))$, by (8) small and large enough.
No rate of growth of the required $H$ as a function of the centres
is used.

### Integer lower bound with a common power of two

Let $q^a=\prod_i q_i^{a_i}$, $e(a)=\sum_i v_i a_i$,
$L_i=\mathrm{lcm}(1,\dots,T_i-1)$ (empty lcm one), and
$D_H=\prod_i L_i^{\lfloor H/w_i\rfloor}$.
Then $\log D_H\le 4HFm/v_0$. For instance
$\log\mathrm{lcm}(1,\ldots,n)\le4n$ follows recursively since
the ratio to the lcm through $\lceil n/2\rceil$ divides
$\binom n{\lfloor n/2\rfloor}$ (each new prime power contributes
one prime factor, visible by the factorial valuations).

Multiply column $(h,\alpha)$ by $q^\alpha$ and row $(j,s,\beta)$ by
$D_H/q^\beta$. The resulting row is a sum over $a\ge\beta$,
$w\cdot a\le H$, $0\le l\le\lfloor H/w_0\rfloor$ of integer vectors
labelled by $(j,a,l)$. Their components, taken zero for $a\not\le\alpha$
or $l>h$, and respective scalar multipliers are

~~~math
 2^{jh}\binom hl\binom{\alpha}{a}\prod_i(jp_i)^{\alpha_i-a_i},
 \qquad
 q^{a-\beta}\binom a\beta D_H[t^{s-l}]\prod_i G_i^{a_i-\beta_i}.
~~~

Negative coefficient indices give zero. This is the binomial
expansion of (9) after scaling, with the lcm clearing all series
denominators. In a nonzero determinant term all labels are distinct.
By (10) at least $(1-\eta)M$ labels have $w\cdot a>AH$, hence
$e(a)\log 2\ge AH-H/w_*$ since $|a|=\sum_i a_i\le H/w_*$.
Every term contains a power of two with exponent at least
$(1-\eta)M(AH-H/w_*)/\log 2-\sum_{\rm rows} e(\beta)$.
The nonzero integer determinant satisfies the same divisibility
(round up the exponent, using zero if negative). Undoing the
scaling cancels the row exponents, and the column cost is at most
$H(1+\log D/w_*)$ per column. Therefore

~~~math
 \frac{\log|\Delta|}{MH}\ge
 -1+A(1-\eta)-\frac{1+\log D}{w_*}-\frac{4Fm}{v_0}.
 \tag{11}
~~~

The common power was taken from $2^{v_i}$ only. Discarding the
additional factors of $D$ costs at most the displayed $\log D/w_*$.

### Analytic upper bound with signed errors

Let $z_j=jx+\log(1+t)$, $\epsilon_{ji}=j(p_i/q_i-x)$ and
$\tau_i=G_i-\log(1+t)$. The identity $e^{z_j}=2^j(1+t)$ is the
specific arithmetic input from the initialized logarithm.
For a column let $f_a(z)=\binom{\alpha}{a}e^{hz}z^{|\alpha|-|a|}$
if $a\le\alpha$ and zero otherwise. Expand (9) as a linear
combination of the rows $[t^{s-k}]f_a(z_j)$ with scalars

~~~math
 \binom a\beta\binom{a-\beta}{\gamma}
 \prod_i\epsilon_{ji}^{a_i-\beta_i-\gamma_i}
 [t^k]\prod_i\tau_i^{\gamma_i},
 \quad a\ge\beta,\quad w\cdot a\le H,\quad
 0\le\gamma\le a-\beta,\quad 0\le k\le s .
~~~

Indeed $jp_i/q_i+G_i=z_j+\epsilon_{ji}+\tau_i$ exactly.
A nonzero term needs $\sum_i T_i\gamma_i\le s$, hence
$w\cdot\gamma\le H/F$. On $|t|=1/2$ we have $|\tau_i|\le\log 2$.
Cauchy's estimate, the binomials $\le4^{|a|}$ in product and
$|\epsilon_{ji}|\le K e^{\nu-\nu w_i}$ bound the scalar by

~~~math
 \exp\left(-\nu w\cdot(a-\beta)
 +H\left(\frac\nu F+\frac{\log 2}{v_0}
 +\frac{\log(4K)+\nu}{w_*}\right)\right).
~~~

On $|z|=4K$ each $f_a$ has modulus at most
$\exp(H(4K/w_0+\log(8K)/w_*))$. Expand in $(z/(4K))^l$.
Every coefficient satisfies this bound, and substituting $z_j$
and taking $[t^{s-k}]$ on $|t|=1/2$ costs at most
$2^{H/v_0}2^{-l}$ since $|z_j|\le2K$. The vector of coefficients
depends only on $(a,l)$, so all these pairs must be distinct in a
surviving term. There are two possibilities.

* If at most $\eta M$ rows have $w\cdot a\le AH$, the negative
  scalar exponents sum to at most $-\nu MH(A(1-\eta)-\theta)$
  since $w\cdot\beta<\theta H$.
* Otherwise at least $\eta M$ rows share at most $N_A$ small
  multi-indices. With multiplicities $r_a$ among these rows,
  $\sum l\ge\sum_a r_a(r_a-1)/2\ge(\eta^2 M^2/N_A-M)/2$.
  Use half of the decay $2^{-\sum l}$ here. By (10) this contributes
  at most $e^{-2MH}$ for large $H$. The scalar exponents
  $-\nu w\cdot(a-\beta)$ can be dropped in this case.

In either case the remaining geometric series costs at most
$(\sum_{l\ge0}2^{-l/2})^M$. Absolute convergence justifies expanding
the determinant. The factorial $M!$ and polynomially many choices
of $(a,\gamma,k)$ per row cost $o(MH)$ in the logarithm at fixed
parameters. We obtain

~~~math
 \frac{\log|\Delta|}{MH}
 \le \max\{-2,-\nu(A(1-\eta)-\theta)\}
 +\frac\nu F+\frac{2\log 2}{v_0}+\frac{4K}{w_0}
 +\frac{\log(32K^2)+\nu}{w_*}+o_H(1).
 \tag{12}
~~~

After the $H$ limit the error terms in (11) and (12) together
are $o(t_0^2)$ as $d\to\infty$, uniformly for (7), by (8) and
the lower bound on $w_*$. This contradicts (8) for either branch
of (12), proving the claim. Only a finite tuple of approximants
was assumed. In particular the proof does not substitute a shrinking
exponent into an unspecified eventual onset.

## 5. Packing disjoint waits and deriving (1)

Use half-open intervals on the original clock. In disjoint miss
intervals contained in $[P,N)$, $P\ge1$, assign to each run
$[v,v+ua)$ its intersection with the actual miss interval. This
clips only a possible final overhang. These pieces partition the
misses, including unsampled indices. Give $[v,b)$ length $\log(b/v)$.
Assume $P\ge\max(U_d(1+\log D),d(2^r+\log_2 D))$.
If $ua<v/d+u+\log_2 D$, the log length is at most $2/d$.
Otherwise set
$h=\lfloor(v+ua-u-\log_2 D)/(1+1/d)\rfloor\ge v$.
Every integer $z$ from $v$ through $h$ is in $\mathcal E_d(D)$ by
(2a), even at nonsampled positions. Moreover
$v+ua<(1+1/d)(h+1)+v/d\le 4h$ for $d\ge2$.
By §4 cover these exceptional integers by fewer than $m$ intervals
$[a,R_da)$. Dilating each to $[a,4R_da)$ covers $[z,z+1)$ for
every such integer and $[h,4h)$ for the last one. Thus **all**
large pieces are covered by the same enlarged intervals, even
if an individual run crosses several of the original intervals.
Their total log length is therefore

~~~math
 \le m\log(4R_d)=O(d^4(\log d)^3).
 \tag{13}
~~~

No multiplication by the number of runs in a wait occurs in (13).

For $r=3$ take $P$ the least integer satisfying the cutoffs above
without any ordinary measure cutoff. Then $\log P=O(m\log m)$.
An infinite hit-free tail
is impossible, since every finite segment in it above $P$ would
have log length bounded by (13) plus $16/d$. The same bound applies
to the misses in each gap, giving bounded ratios for fixed $d$.
For $n_j\ge P$, the hit unit costs at most $1/n_j\le1/d$, and at
most eight small runs cost at most $16/d$. A gap crossing $P$
may be clipped at $P$, charging the earlier part to $\log P$.
Thus, uniformly in $J$,

~~~math
 \sum_{j\le J}(l_j-17/d)_+ \ll d^4(\log d)^3 .
 \tag{14}
~~~

Here $a_+=\max(a,0)$. In particular
$B_J(e)\ll e^{-5}\log^3(2/e)$ for $0<e\le1$ by taking
$d=\lceil 100/e\rceil$ for small $e$ and using monotonicity for
the rest. This improves the elementary bounded-ratio count
$B_J(e)\le\log(n_{J+1}/n_1)/\log(1+e)$.
It even gives $g_j/n_j\to0$, without an effective last exception.

For $N>n_1$ use the first hit at or after $N$ as $n_{J+1}$.
Then $J\le V(N)$ and (14) yields
$\log(N/n_1)\le17V(N)/d+O(d^4(\log d)^3)$.
Take $d$ the integer part of
$\lambda(\log N)^{1/4}/(\log\log N)^{3/4}$ with a sufficiently
small fixed positive $\lambda$, so the last cost is at most half
the left side eventually. This proves (1). Since a hit forces a binary
transition (the phase lies strictly between $1/4$ and $3/4$),
both bit counts also satisfy (1)'s order by alternation of transition
directions, allowing a loss of one at the endpoint.
The same order of visits holds
for the hits in $[\lceil\sqrt N\rceil,N)$ alone by partitioning
that interval into hit units and the intervening misses, including
both incomplete waits, and taking $\lambda$ small enough.

**Uniform extension.** On this latter interval one can even take
any $r$ with $2^r\le(\log N)^a$ for fixed $a>0$. Indeed
$\log D=O(2^r)$, $\log U_d=o(\log N)$ and $\log(d(2^r+\log_2 D))=o(\log N)$. Hence $P=\lceil\sqrt N\rceil$
works for all these depths. With $H_r$ hits in the interval there
are at most $H_r+1$ miss intervals, the hit units cost in total
at most $H_r/P$, and the small runs cost at most
$4(r+1)(H_r+1)/d$. Using (13) yields

~~~math
 H_r\gg \frac{(\log N)^{5/4}}{(r+1)(\log\log N)^{3/4}}.
~~~

For example by [Moving's product estimate](../../phase86/Logarithm/Moving.md),
choosing the first $2^r\ge1+A'\log_2 N$ gives
$\gg_{A'}(\log N)^{5/4}/(\log\log N)^{7/4}$ hits from below
at the limiting threshold minus $N^{-A'}$, for each fixed $A'>0$.
The target is a lower threshold, with overshoots allowed.
The same rate does not follow at exponentially small tolerance. A weaker divergent count at each fixed sublinear exponent follows by [choosing a later starting time](RationalLogs.md).

## 6. Two arithmetic controls on the actual sequence

### The two initialized numerators and adjacent determinants

For $q=2,3$ let $H_q(s)$ sum $(q-1)/(i q^i)$ over
$i=1,1+(q-1),\ldots,s$, with empty initial value zero.
Both limits are $x$ by the logarithm series. Start the numerator
and denominator at $(0,1)$ and for each admissible $i$ update

~~~math
 (A,B)\longmapsto(i q^i A+(q-1)B,\ i q^i B)
~~~

with optional simultaneous reduction. Write $\rho_q(s)=x-H_q(s)$.
The next term is a lower bound and a geometric sum gives
$0<\rho_2(s)<2^{-s}/(s+1)$,
$0<\rho_3(s)<3^{-s}/(4(s+2))$ for odd $s$ in the second formula.
For a run let $e_v=D2^v x-P_v$. On either history its exact signed
head error relative to the approximant is

~~~math
 E_{q,v}(s)=D2^v A/B-P_v=e_v-D2^v\rho_q(s).
~~~

Thus if $w=v+h$ starts a later run and $s'\ge s$ are admissible,

~~~math
 2^h E_{q,v}(s)-E_{q,w}(s')
 +D2^w(H_q(s')-H_q(s))
 =2^h e_v-e_w=P_w-2^hP_v.
 \tag{15}
~~~

The update sum is forced, and the cross determinant of the two
approximants has absolute value $D2^v|P_w-2^hP_v|$. With respective
run advances $b,b'$ and spacings $u,u'$, the reduced integer in
(15) has magnitude at most $D(2^{h-b+u}+2^{-b'+u'})$.
Nonoverlap usually has $h\ge b$, already losing the full first
saving. Subtracting the two histories at a common start cancels
the sought error too, leaving only the signed tail difference.
In contrast §4 uses many approximants together and keeps the
powers of two after row expansion.

For the sparse control at $v=2^j,w=2v$ take the truncations of
$\kappa$ through those positions. Then
$0<e_v<2D2^{-v}$ and $P_w-2^vP_v=D$ exactly, at every such pair,
even for $D=1$. This single new bit is the smallest nonzero
integer increment. A fixed shift by $1/2$ of either number adds
$D2^{v-1}$ to each numerator for $v\ge1$, invisible in (15).
More strongly, on any finite range $v\le T/3$ use the single
shift $\lambda_T=2^{-T}\lfloor 2^T(\kappa-x)\rfloor$ on both
Taylor histories. The true shifted errors at sparse starts relative
to the sparse truncations differ from the sparse errors by less
than $D2^{v-T}$ in magnitude, and both exact updates still hold
from the changed initial value. This is a finite shifted control,
with no denominator-preservation assertion. The unshifted identity
$e^{jx}=2^j$ in §4 would fail for a nonzero real shift at $j=1$.
These controls explain why resetting either initial numerator is
excluded, as in [LS-57–59](../../phase86/Logarithm/README.md).

### Integral forms and divisibility

An independent attempt uses the integral
$I_s=\int_1^2(3-z-2/z)^s\,dz/z=A_s x+B_s/L_s$,
$L_s=\mathrm{lcm}(1,\ldots,s)$. The Laurent coefficients at negative
powers $-i$ contain $2^i$, so $A_s,B_s$ are integers,
$|A_s|\le6^s$ and $0<I_s\le x(3-2\sqrt2)^s$.
For $Q_v=D2^v$ put $Z_{s,v}=L_s A_s P_v+Q_v B_s$.
Then

~~~math
 Z_{s,v}=Q_v L_s I_s-L_s A_s e_v,\qquad
 Z_{s,w}-2^hZ_{s,v}=L_s A_s(P_w-2^hP_v).
~~~

Even keeping the full common divisor $L_s A_s$ loses exactly the
factor $2^h$ of (15). Different orders give, before taking moduli,

~~~math
 A_t L_t Z_{s,v}-A_s L_s Z_{t,v}
 =Q_v L_s L_t(A_t I_s-A_s I_t).
~~~

This cancels the entire approximation error. At distinct starts,
$A_s L_s Z_{t,w}-2^h A_t L_t Z_{s,v}$ instead leaves the integral
difference $Q_w L_s L_t(A_s I_t-A_t I_s)$ **plus**
$A_s A_t L_s L_t(P_w-2^hP_v)$. Dividing out the latter coefficient
returns the same integer after subtracting the integral contribution.
The one-form bound pays $L_s6^s$ against the error, while making
$Q_v L_s I_s$ small by the displayed geometric bound costs order
$v$ in $s$ for fixed $D$. For example $s=v$ works eventually
by [Literal §1](../../phase86/Logarithm/Literal.md). This comparison
does not give a sublinear length bound. We do not exclude other
forms or stronger divisibility.

## 7. Signed transfer past the common prefix

Let $Y$ be an actual Taylor head as above or a selected positive
subsum with $0<\delta=x-Y\to0$. Put
$J=\lfloor\log_2(1/\delta)\rfloor$. Exact common binary digits
end by $J$ since $2^{J+1}\delta>1$.
Define $S_n(z)=\sum_{k<n}\exp(2\pi i\,2^k z)$.
At $n=J+b$, $b\ge1$, the following signed estimate distinguishes
the head from the negative defect.

~~~math
 \Re(S_n(-\delta)-S_n(Y))
 \ge (1-\cos(2\pi c)) V(J)-4\pi-2b .
 \tag{16}
~~~

Indeed over the first $J$ positions comparison with $1$ and
$\exp(2\pi i\,2^kx)$ costs at most
$4\pi\delta\sum_{k<J}2^k\le4\pi$. Each hit contributes at least
$1-\cos(2\pi c)>1$ to the real difference before this loss and
every other position contributes nonnegatively. Each further
position can cost two. Thus throughout $1\le b\le V(J)/4$, even
past the prefix, the difference is $\gg V(J)$ for large $J$.
The same proof works for the real part of the head alone against
$n$, with loss $2\pi$ and no $2b$ term. Applying that latter saving
to the negative defect would be false already at $b=1$, where its
real deficit is at most $2\pi+2$. This avoids the symmetric estimate
of [LS-63, B3 / BA-339](../../phase86/Endpoints/README.md).
It spends the visit count and gives no constant normalized saving.

There is also a signed comparison using **only** post-prefix terms.
Write $E_k(z)=\exp(2\pi i\,2^kz)$. For $J\to\infty$,

~~~math
 \Re\sum_{k=J+1}^{J^2-1}\overline{E_k(-\delta)}
       (E_k(-\delta)-E_k(Y))
 \gg \frac{(\log J)^{5/4}}{(\log\log J)^{3/4}} .
~~~

In fact each real summand is $1-\cos(2\pi 2^k x)$ and §5 applies
on $[J,J^2)$, losing at most one hit. Substituting the negative
defect for the head gives identically zero. This demodulation
recovers exactly the initialized character, so it is a consequence
of (1)'s interval version and supplies no independent cancellation
for the unweighted post-prefix sum.

For the literal cuts $M=3^j$, $R=M+2\lfloor M/24\rfloor$,
$U=\lceil R\log_2 3\rceil$, both $Y=H_2(U),H_3(R)$ have
$3\cdot2^M\delta=o(1)$ by §6. Apply §5 at $r=4$ and
$c_4=27031/65537>c$ to keep (1)'s order for simultaneous head
tests at $c$ and $61/257$ after multiplying by 1 and 3 respectively,
with starts below $M$. This is still short of LS-46.

**Separate ternary test.** At $n\ge1$ take the first odd $s\ge7n+1$.
If $\{3^nH_3(s)\}$ lies in $(1/3+3^{-6n},2/3-3^{-6n})$, the
positive tail in §6 certifies trit 1 at position $n+1$.
Conversely the ordinary $Q^{-6}$ bound with $Q=3^{n+1}$ gives
distance of $3^n x$ from either boundary modulo one greater than
$3^{-5n-6}>2\cdot3^{-6n}$ eventually. So unbounded passes are
exactly the remaining recurrence question. Even $1/13$ has a
binary period with changes and ternary period 002. No inference
from binary transitions is warranted.

**Next gaps.** A positive power $V(N)\gg N^\alpha$ would require
$n_{J+1}=O(J^{1/\alpha})$, equivalently
$\sum_{j\le J}l_j\le\alpha^{-1}\log J+O(1)$.
The separate density target requires bounded upper mean of the
actual gaps. The cost in (13) still grows polynomially in the
inverse relative tolerance. Nothing here gives either estimate.

## 8. Finite certificate

[Exact checker](frequency.py) · [Expected output](frequency_expected.txt).
The two Taylor histories run through 448 and 255 respectively.
At $v=2,4,8,16,32$ and $w=2v$ the checker compares (15) for the
true initialization, the half shift and the single $T=192$ shift
certified by a sparse enclosure through 256. It also checks the
integral subtractions, a small version of (9) with two coordinates
and two centres, and integer rounding of the exceptional segment
in §5 by raising both sides to the $d$-th power. The $12$ by $12$
matrix uses rectangular index ranges, so it tests arithmetic identities
only. Its three diagonal Hermite blocks each have determinant of
absolute value two (values and first derivatives at 1 and 2 with
the latter derivative scaled by two). No finite test proves the
interpolation theorem, an asymptotic count or a digit law.

Replay from this directory on Hail in a clean scratch copy.

~~~sh
python3 -I -B frequency.py > natural
python3 -I -B -O frequency.py > optimized
cmp natural frequency_expected.txt
cmp optimized frequency_expected.txt
sha256sum frequency.py frequency_expected.txt natural optimized
~~~

Both runs exited zero with Python 3.14.4 and matched the expected
bytes. Source SHA-256
`63fb4904d10ee9c74add4d51c9cbecf7802f8bf341454fc2da8f5a87064050e5`,
output SHA-256
`46a5d396675331af59bfc134ab61621c3a2f7c17d1b0e52aa2cd135214b4df92`.
