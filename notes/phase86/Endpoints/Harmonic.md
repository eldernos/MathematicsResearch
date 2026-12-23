# A separate harmonic window for the rational allocation

**Paper proof.** This supplies the linear premise left conditional in the
[E review](../../../reviews/phase86/E-review.md) on two histories. It uses
[D §§3–6](../Mixed/README.md) and [the selector proof](../Mixed/Selector.md)
at `e18137d9` and incorporates the
[harmonic review's revisions](../../../reviews/phase86/E-harmonic.md#6-minimal-repairs).
Cross-model review is not independent human peer review.

**Linear harmonic theorem.** On one event of probability one for the
[cube-root law](../Mixed/Interface.md), take any finite list of label
sets, even chosen after sampling. Form any tuple of coordinates from
[the three allocations (T), (A), (R)](README.md#3-three-constructions-on-the-same-labels)
on that list. For every integer character with scalar value $f$ whose
restriction to the domain below is nonconstant, and every integer base
$b\ge2$, writing $e(y)=\exp(2\pi i y)$, we have

~~~math
\lim_{J\to\infty}\frac1J\sum_{n=0}^{J-1}e(b^n f)=0.
~~~

The same simultaneous conclusion holds separately on **Harmonic86**
of §4. Only linear terms in the two harmonic inputs occur. Polynomial
D86-H remains open. On unmodified **EqualRate86** the conclusion for
rows with a surviving harmonic term remains conditional.

**Domain for identities.** For sets $S_1,\ldots,S_k$ let
$c_i=(1_{i\in S_a})_{a=1}^k$ and $V=\mathrm{span}_{\mathbb R}\{c_i-c_0:i\ge0\}$.
An odd slot $m$ owns $m,m+1$ with one label. For the selected integers
$S'$ of [E §1](README.md#1-definitions-and-quantifiers) write
$U_j(S)=\sum_{n\in S'}2^{-n}H_n^j/n$, $H_n=\sum_{a=1}^n1/a$.
Thus $U_0(S)=L(S)$ is shared throughout, $P^{\mathrm r}=12U_1$ and
$Z^{\mathrm r}=(8/7)U_2$. Use the following five factors in the input
order $L,D,T,U_1,U_2$, with totals from E0.

~~~math
\mathcal A=(Lc_0+V)\times(Dc_0+V)\times(Tc_0+V)
\times((\pi^2/12)c_0+V)\times((7\zeta(3)/8)c_0+V).
~~~

Indeed the paired prefactors multiplying $2^{-m}$ are

~~~math
A_s(m)=m^{-s}+\frac1{2(m+1)^s},\qquad
G_j(m)=\frac{H_m^j}{m}+\frac{H_{m+1}^j}{2(m+1)}
~~~

for $s=1,2,3$ and $j=1,2$. They are linearly independent over the
reals on the odd slots. In a relation multiply by $m$ and divide first
by $(\log m)^2$, then after eliminating $G_2$ by $\log m$. Since
$H_m\sim\log m$ by integral comparison, the successive limits give
$3/2$ times the coefficients of $G_2,G_1$. Both vanish. Now
$m^s A_s(m)\to3/2$ eliminates $A_1,A_2,A_3$ in order.
For each of these distinct sources, allow a real mass per distinct
column with sum equal to its total. Moving mass from $c_0$ to the
other columns spans exactly $V$ in that factor. This gives the stated
product even with dependent membership columns. Actual masses obtained
by summing slots satisfy the five sum constraints. We use the product
to test identities without assuming that every point is realized or
that the five random vectors are independent.

**Seven coordinates.** For any seven nonempty proper sets, with
repetitions allowed, the theorem gives joint absolute normality of

~~~math
\big(L(S_1),P^{\mathrm t}(S_2),Z^{\mathrm t}(S_3),
P^{\mathrm a}(S_4),Z^{\mathrm a}(S_5),P^{\mathrm r}(S_6),Z^{\mathrm r}(S_7)\big).
~~~

For each $a$ some $v\in V$ has $v_a\ne0$, by taking the difference
of columns on opposite sides of $S_a$. If a character $p$ is constant
on the product, move only in the $U_2$ factor with $v_7\ne0$.
The slope $(8/7)p_7v_7$ forces $p_7=0$. Moving in $U_1$ similarly
gives $12p_6v_6=0$ with $v_6\ne0$. Now apply the
[E1-TA argument](README.md#4-joint-normality-of-a-single-selection-e1).
Moving in $L$ gives cubic coefficient $(8/21)p_3v_3^3$, then after
$p_3=0$ quadratic coefficient $6p_2v_2^2$, so $p_3=p_2=0$.
Successive motions in $T,D,L$ give slopes $(8/7)p_5v_5,12p_4v_4,p_1v_1$
after each preceding entry vanishes. Choosing the direction afresh
each time forces all entries to vanish. Weyl's criterion applies.
For one common set each factor has just one free scalar and the same
elimination works. Repeating the shared $L(S)$ as an eighth coordinate
would give a zero difference row.

Projection onto (R) supplies [E §4.3](README.md#43-rational-weights-e1-r),
hence E2-M for (R) and the per-set finiteness in B4(ii) on these two
histories. Constant rows such as $P^{\mathrm r}(S)+P^{\mathrm r}(S^c)=\pi^2$
are excluded, and there is no onset uniform in the sets proved here.

## 1. Reduce the row before choosing a clock

Combine membership coefficients of each *U*ⱼ, *j* = 1, 2, over labels,
including the multiplier 12 or 8/7. Each resulting scalar column takes
finitely many rational values. In fact for a row vector $a$ on one
harmonic factor the column is $ac_i$. Its constancy is equivalent to
$aV=0$, exactly constancy of that summand on its factor. If constant,
replace it throughout by its
value times the corresponding total, which belongs to ℚ(*L*,*D*,*T*) by
E0. Include it in the true intercept. If both disappear, D applies directly
on the random event. For the new selector §4 below retains D's tests.

Otherwise let *d* be the largest surviving harmonic index. The phase before
scaling is a polynomial in the ordinary inputs over ℚ(*L*,*D*,*T*) plus
the remaining linear harmonic terms. Its top harmonic column has two
distinct values. No nonvanishing derivative assumption about the ordinary
inputs is needed. This covers any restriction involving an active harmonic
direction, even where all ordinary derivatives vanish.

Fix the row, base *b* and integer *M* ≥ 1. Label slot 1 by 0. In shell
$r\ge1$ put $N=3^r$, $K=\max(3,\lfloor r^{1/3}\rfloor)$,
$w=\lfloor K/3\rfloor$, $t=N\bmod w$, $W=MK$ and $R=H_N$.
The $N$ odd slots from $N$ through $3N-2$ use independent uniform
permutations of $0,\ldots,w-1$ in successive complete blocks, then
$0,\ldots,t-1$ in order. Reveal a permutation at its first slot and
write $\mathcal F_y$ for the history through $y$. For starts $n\ge0$ use

~~~math
\alpha=\log_2 b,\quad N=3^r\le x=\alpha n<3N,\quad
h=\lfloor\log_2(N/R^d)\rfloor,\quad \beta=2^h R^d/N\in(1/2,1],
~~~
~~~math
B=2\lfloor(x-h)/2\rfloor,\quad \theta=x-h-B,\quad
l=B-2W,\quad u=B+W,\quad v=x/N.
~~~

Keep *l* ≥ *N*, *u* < 3*N*−2*t*. Since $R\sim\log N$, eventually
0 ≤ *h* = *O*(log *N*). The two edge losses combined are at most
$(|h|+3W+2+2t)/\alpha+2=o(N)$ starts by $0\le\theta<2$
(the lower edge costs at most $\max(0,h+2W+2)$ in $x$ and the
upper at most $\max(0,W+2t-h)$). Among the $W$ odd slots of
$(l,B]$ at most $w-1$ precede the next block boundary and
$(M+1)w-1\le W$. Thus at least $M$ fresh complete blocks fit.
Use the exact head through
*l*. A block straddling *l* is already known, and its slots after *l*
contribute to the increment as known terms.
The upper cut includes every odd slot through *u*.

## 2. Freeze the whole polynomial in the harmonic number

Write $Z_y$ for all remaining input sums through odd slots $m\le y$,
including both terms of each pair. The sum of norms past any integer
cut $N-1\le y\le3N$ is $O(2^{-y}R^d/N)$ since $H_y\le R+O(1)$,
$H_{y+k}\le H_y+k$ and $\sum_{k\ge1}2^{-k}(1+k)^d<\infty$.
Use $b^n=2^{B+\theta+h}$ and $2^h\le N/R^d$.
Thus the scaled tail at *u* is *O*(2⁻ᵂ), and the scaled increment after
*l* is *O*(2^(2*W*)). All partial inputs lie in a fixed compact box.
In $b^nf(Z_u)$ retain $b^nf(Z_l)$ exactly and replace the increment
by $b^n\nabla f(Z_{N-1})\cdot(Z_u-Z_l)$. The segment from $Z_l$
to $Z_u$ stays within $O(2^{-N}R^d/N)$ of $Z_{N-1}$. Integrating
the gradient with bounded second derivatives gives turn error
$O(2^{2W-N}R^d/N)=o(1)$. Orders two and three in the ordinary
**increments** can be discarded at cost *O*(2^(2*W*)/*N*), since
their unscaled tails are *O*(2⁻ˡ/*N*²). All these bounds hold for
every completion and for subsets of the increment slots.

Choose a modal label type below *w* using the entire combined column,
including all ordinary indicators. Its multiplicity is at least *w*
divided by the fixed alphabet size. Choose one of two fixed witness
labels differing in the top harmonic coefficient so that its difference
from the mode is at least half their gap in absolute value. Both are
eventually available. Fix these choices for the shell. For the witness
minus mode the retained prefactor difference is

~~~math
G(m)=\frac{P(H_m)}m+\frac{P(H_{m+1})}{2(m+1)},\qquad
P(z)=\sum_{j=0}^d a_j z^j .
~~~

The constant term is the frozen ordinary order-one difference. The
coefficients can depend on the history and shell but are bounded, and
|$a_d$| (the leading coefficient in absolute value) is bounded below
uniformly. Put

~~~math
C_N(v)=\frac{P(R+\log v)}{a_d R^d},\qquad
T(v)=\beta 2^{\theta(v)}C_N(v)/v .
~~~

Here log is natural. On [1,3], $C_N$ = 1 + *O*(1/*R*) in the norm
including two derivatives, by expanding the polynomial of degree ≤ 2.
In particular it is positive eventually. **Keep it inside the phase.**
Replacing it by one before multiplication could cost 2^(2*W*)/*R*,
which grows without bound.

For every integer $m\ge N$, integrate $1/z$ on each $[a-1,a]$
for $N<a\le m$. The right and left endpoint sums give

~~~math
0\le\log(m/N)-(H_m-H_N)
\le\sum_{a=N+1}^m\left(\frac1{a-1}-\frac1a\right)
=\frac1N-\frac1m\le\frac1N .
~~~

For $m=B-1-2i$, $0\le i<W$, both $m$ and $m+1$ are at least $N$
and within $|h|+2W+2$ of $x$. Replacing their harmonic numbers by
$R+\log v$ therefore costs $O((1+|h|+W)/N)$ each, by the derivative
bound for $\log$ on $[1,3]$, and replacing their scaled
reciprocals *N*/*m*, *N*/(*m*+1) by 1/*v* costs the same. Since
*P* and its derivative there are *O*(*R*ᵈ) and *O*(*R*^(*d*−1)),
respectively, the turn difference satisfies

~~~math
b^n 2^{-m}G(m)
=2^{1+2i}\frac32 a_d T(v)
+O\left(2^{1+2i}\frac{1+|h|+W}{N}\right).
~~~

At samples take θ(*v*) = θ. Even summed in absolute value over the
window the error tends to zero since 2^(2*W*) = *N*^o(1). Retaining
the lower log powers is essential also for opposite signs, for example
*P*(*z*) = *z*² − *z*.

**Finite control.** With *N* = 3⁷, *W* = 3 (a toy window),
*P*(*z*) = *z*ᵈ − *z*^(*d*−1) and *b* = 2, the shifts for
*d* = 1, 2 are 8 and 4. At each of the nine slots per degree in
[the replay](HailReplay.md#harmonic-freezing-control), the absolute
turn error is bounded by 10·2^(1+2*i*)(1+*h*+*W*)/*N*.
This finite example does not bound the asymptotic implied constant.

## 3. The mesh, sampling and simultaneous quantifiers

Here is the [D §4 mesh](../Mixed/README.md#4-mesh-and-sampling)
with the perturbation $C_N$ retained. Bin the fractional parts of
$j\alpha/2$, $0\le j\le\lfloor\sqrt N\rfloor$, in $\lfloor\sqrt N\rfloor$
equal bins. A repeated bin gives integers $1\le k\le\sqrt N$ and $a$
with $|k\alpha-2a|\le4/\sqrt N$. Split the shell into the $k$
progressions $n=z+kj$, $0\le z<k$. On each use

~~~math
\Delta=\frac{\alpha k}{N},\qquad
A=\frac N\alpha\left(\alpha-\frac{2a}{k}\right),\qquad
\theta(v)=(2az/k-h+Av)\bmod 2\ \in[0,2).
~~~

At $v=\alpha n/N$ the unreduced argument is $x-h-2aj$, giving the
required value. The spacing satisfies
$\Delta(1+|A|)=\alpha k/N+|k\alpha-2a|\le(\alpha+4)/\sqrt N$.
There are $O(1+|A|)$ smooth pieces on $[1,3]$, with no resets
when $A=0$. Eventually $1/2\le C_N\le2$, so $1/12\le T\le8$.
With $z'=R+\log v$ as polynomial argument,

~~~math
C_N'=\frac{P'(z')}{v a_d R^d},\qquad
C_N''=\frac{P''(z')-P'(z')}{v^2 a_d R^d}.
~~~

Both are $O(1/R)$ uniformly for the allowed shell coefficients.
Hence $(\log C_N)'=C_N'/C_N$ and
$(\log C_N)''=C_N''/C_N-(C_N'/C_N)^2$ are $O(1/R)$.
On the smooth pieces this gives

~~~math
(\log T)'=A\log 2-1/v+O(1/R),\qquad
(\log T)''=1/v^2+O(1/R)\ge 1/18
~~~

once $|(\log C_N)''|\le1/18$. The formula for the first derivative
extends across resets because the logarithm jumps by a constant.

For clarity, for a fixed interval of indices in [0,*W*) put
*Q*(*z*) = ∑ᵢ e(2^(1+2*i*)*z*). Its square modulus integrates to at
most *W* over one period by orthogonality. With $\xi=3a_d/2$ separated
from zero and bounded, the integral of |*Q*(ξ*y*)|² over the range
is *O*(*W*) by periodicity and rescaling. Take $N$ large enough
also that $|(\log C_N)'|\le1$. If $|A|\ge4/\log 2$, then
$|(\log T)'|\ge |A|\log 2-2\ge |A|\log 2/2$. Substitution $y=T(v)$
costs $O(W/|A|)$ per piece since $T\ge1/12$, hence $O(W)$ in all.
For $|A|<4/\log 2$ charge *W*² on the set where the absolute
logarithmic derivative is at most *W*^(−1/2), of length at most
36*W*^(−1/2). Substitution elsewhere on boundedly many monotone pieces
costs $O(W^{3/2})$ since $|T'|\ge W^{-1/2}/12$ there.

For $F(v)=|Q(\xi T(v))|^2$ use $|Q|\le W$ and
$|Q'|\le2\pi\sum_{i<W}2^{1+2i}=O(2^{2W})$. Since
$|T'|=O(1+|A|)$, the integrated absolute derivative is
$O((1+|A|)W2^{2W})$. Jumps and any samples exactly at resets
cost $O((1+|A|)W^2)$ in variation. Comparing each lattice cell
with its sample by oscillation and charging $O(\Delta W^2)$ for
the two ends gives

~~~math
\left|\Delta\sum_{1\le v_n<3} F(v_n)-\int_1^3 F(v)\,dv\right|
=O\big(\Delta(1+|A|)(W^2+W2^{2W})\big)=o(1)
~~~

per progression, with $v_n=\alpha n/N$, since $W=O_M(r^{1/3})$.
Divide by $\Delta$ and sum using $k/\Delta=N/\alpha$. Each fixed
interval square thus sums to $O(NW^{3/2})$ on the whole shell,
which bounds the retained sum by positivity.

In reverse slot order the first fresh block gives an interval
$I_n\subset[0,W)$ of $w$ indices. Round both endpoints of the
half-open interval down to $\lfloor jW/J\rfloor$,
$0\le j\le J=\lceil W^{1/8}\rceil$, losing at most
$2\lceil W/J\rceil$ terms in symmetric difference. Bound the
varying rounded square by the sum over $O(J^2)$ fixed intervals.
By Cauchy–Schwarz over $O(N)$ starts, the sum of absolute block
sums divided by $Nw$ is at most

~~~math
O\left(\frac{\lceil W/J\rceil}{w}
+\frac{\sqrt{N\cdot J^2 NW^{3/2}}}{Nw}\right)=O(W^{-1/8}),
~~~

since $w\asymp_M W$. The turn errors of §2 add $o(1)$ here,
using $|e(s)-e(t)|\le2\pi|s-t|$.

Put $U_n^*=e(b^nf(Z_u))$. After linearization its conditional
average given $\mathcal F_l$ factors up to $o(1)$ into a known
unit and independent permutation averages of modulus at most one.
In the first fresh block expose every label except the witness and
all modal copies. Their positions form a uniform subset $E$ of size
$s\ge w/D_0$, where $D_0$ bounds the number of types. Given the
exposure the witness is uniform there. Relative to using the mode
everywhere on $E$, the unit for position $m$ is
$z_m=e(b^n2^{-m}G(m))$. Write $\mu=w^{-1}\sum_m z_m$ over the block.
For $w\ge2$ the inclusion probabilities $s/w$ and
$s(s-1)/(w(w-1))$ for one and two distinct slots give, on expanding,

~~~math
\mathbb E\left|\frac1s\sum_{m\in E}z_m\right|^2
=|\mu|^2+\frac{w-s}{s(w-1)}(1-|\mu|^2).
~~~

Taking absolute values after exposure and then Cauchy–Schwarz
bounds the block average in modulus by $|\mu|+\sqrt{D_0/w}$.
The mesh therefore gives $\sum_n|\mathbb E(U_n^*\mid\mathcal F_l)|=o(N)$
over retained starts. One block suffices because the gap uses every
odd slot. These are finite averages with the pattern held fixed.

For centering as in [D §5](../Mixed/README.md#5-one-event-for-all-patterns),
fix a deterministic restriction to labels below $w$. It covers all
earlier labels too. The difference $U_n^*-\mathbb E(U_n^*\mid\mathcal F_l)$
has modulus at most two, is known at $u$ and is centered at $l$.
Stride $p=\lceil(3W+2)/\alpha\rceil$ ensures
$B_{n+p}-B_n\ge\alpha p-2\ge3W$, so along each progression these
are martingale differences. Each signed real or imaginary part has
conditional exponential moment at $\tau$ bounded by
$\cosh(2\tau)\le e^{2\tau^2}$ by convexity and the series.
Iteration and optimization give upper tail $\exp(-y^2/(8j))$ for
$j$ terms at level $y>0$. A prefix exceeding $\epsilon N$ in modulus
requires a progression prefix exceeding $\epsilon N/(\sqrt2 p)$
in some signed component. Each progression has $O(N/W)$ terms.
Union over their endpoints, four components and at most $D_1^w$
restrictions for a fixed alphabet of size $D_1$ costs at most

~~~math
4(2N/\alpha+1)\exp(w\log D_1-c_b\epsilon^2 N/W)
~~~

for some $c_b>0$ eventually. This is summable over shells, so almost
surely the centered prefixes are $o(N)$ simultaneously by taking
positive rational $\epsilon$ tending to zero.
Use countably many bases, dimensions, polynomial descriptions over
ℚ(*L*,*D*,*T*), rational harmonic coefficients and clocks. Intersect
with D's event, then insert any chosen restrictions, keeping them
fixed in the completion averages. Restoring the
conditional means, tails and edges gives *o*(*N*) for all shell prefixes.
Geometric summation proves the claim on this one event.

## 4. A separate deterministic selector

**Harmonic86** answers a positive odd query as in
[EqualRate86 §1](../Mixed/Selector.md#1-finite-lists). Return 0 at
slot 1. Otherwise run shells in order through the query shell, fixing
earlier labels and using the ordered remainder of §1. The query
does not enter any permutation choice.

**Decoding.** Take the first $r$ binary strings in length order, then
lexicographic order with zero first, counting the empty string. Reject
the empty string. Read the first bit of each other string as a branch
and parse the entire suffix by EqualRate86 §1 with these rules.

1. Bit 0 takes the D grammar, clocks and tests unchanged. In particular
   tag 2 is invalid here.
2. Bit 1 still reads the five naturals $b,q,u_0,v_0,M$. Require
   $b\ge2$, $q=2$, $u_0=d\in\{1,2\}$, $v_0=1$, $1\le M\le K$.
   In the nonempty input list retain both old source forms. The only
   additional form is the five consecutive naturals
   $(2,1,0,2,j)$ for radix, period, residue, tag and harmonic degree,
   with $j\in\{1,2\}$. Each natural $a$ uses $a$ ones followed by
   zero. Pay $2^{-m}G_j(m)$ exactly at each positive odd slot,
   multiplied by that input's assigned integer at the slot label.
   Endpoint sources still allow only tags 0 and 1 with constant
   assignment one. Keep D's two polynomial lists and final splice
   exponent. Require no relation between the declared clock and the
   inputs. Extra tests need only be scored.

Both branches inherit all remaining validation, including the finite
denominator test. Reject invalid fields, truncated codes and leftover
bits. Retain repetitions. For each input independently enumerate every
assignment from the labels below $w$ into $[-K,K]\cap\mathbb Z$.

**Integer cuts for bit 1.** Enumerate $n\ge0$ by successive powers
until $b^n\ge2^{3N}$, keeping $2^N\le b^n<2^{3N}$. Compute
$H_N=C/F$ with positive integers by exact summation. Set
$X=NF^d$, $Y=C^d$. For any signed integer $s$ use the predicate

~~~math
2^{\max(s,0)}Y\le 2^{\max(-s,0)}X .
~~~

It means $2^s\le N/H_N^d$. Choose the unique $h$ passing with
$h+1$ failing, including equality at the lower endpoint. Search
between $-2r$ and $2r$ since $1/N\le N/H_N^d\le N$ and
$N=3^r<2^{2r}$. For $N=3,d=2$ the ratio is $108/121$ and $h=-1$.
Let $a$ be the bit length of $b^n$ minus one. Then
$B=2\lfloor(a-h)/2\rfloor$ since $a=\lfloor x\rfloor$.
Use floor division also for negative differences. Form $l,u$ and
apply both retention inequalities of §1 even in the earliest shells.
For either branch with $A$ retained starts in increasing order use
the distinct prefix lengths $\lfloor jA/r\rfloor$, $0\le j\le r$,
including the empty prefix.

**Coverage.** A fixed valid D description prefixed by 0 has finite
rank in this single enumeration. Once $r$ reaches that rank and $K$
reaches its fixed $M$, it stays present forever. The same holds for
each valid bit-1 description. For a required harmonic row after
constant removal use tag 1 at radix 2, period 1, residue 0 and
orders 1, 2, 3 for the ordinary inputs and endpoints $L,D,T$.
Use tag 2 for the remaining harmonic inputs. Assign the corresponding
membership indicator separately to each input. By E0 the two totals
are $U_1=D+L^2/2$ and $U_2=T+LD+L^3/3$. Thus clearing rational
coefficients gives an integer polynomial numerator and even a positive
constant integer denominator. Choose splice exponent 1 so the
denominator exceeds the threshold $1/2$. The total template agrees
with the desired polynomial for every input at the true endpoints.
Every fixed pattern height is eventually covered. The program need
neither compare real coefficients nor find an active direction.

**One score.** Use [D's surrogate](../Mixed/Selector.md#2-rational-surrogate)
with the additional inputs through $u$ exact by rational summation.
The endpoint and ordinary input errors for each fixed test of fixed
pattern height remain $O(2^{-N^2})$. For bit 1 multiplication by
$b^n<2^{3N}$ after the bounded-gradient splice still costs $o(1)$
in turns. Thus D's rounded phase has modulus at most two for every
test and differs from the true truncated phase by $o(1)$ uniformly
over completions for each required fixed test.

Include the test-prefix pairs of **both** branches together in the
[D selector §3 potential](../Mixed/Selector.md#3-selection-and-proof).
Write $s_n,t_n$ for the counts of block starts through $l,u$ in this
shell. Let $A_{i,n}$ average the rounded phase after $i$ blocks over
the remaining uniform permutations through $t_n$, using only history
through $i$. For a test-prefix pair $p$ form

~~~math
M_{i,p}=\sum_{n\in p,\ s_n<i}(A_{i,n}-A_{s_n,n}),\qquad
\Phi_i=\sum_p|M_{i,p}|^2 .
~~~

Recompute each lower average from its own history, undoing any later
choices. Enumerate full permutations even for blocks straddling $u$.
At each step take the lexicographically first permutation in slot
order minimizing this exact rational score, hence the identity for
an empty score.

A summand changes only for $s_n<i\le t_n$, by
$A_{i,n}-A_{i-1,n}$ of modulus at most four and mean zero over
children. For block start $m_i$ this requires $m_i-W\le B<m_i+2W$.
Since each clock shift is fixed throughout the shell, at most
$(3W+2)/\alpha+1$ starts per test can change, using $\alpha=\log_q b$
for the test's clock. As $W\le K^2$ and $\alpha^{-1}\le\log_2 q$,
the component change is bounded by $C_r=O(K^2\log(r+1))$. Each
string has length at most $\lfloor\log_2 r\rfloor$, bounding also
the input count. Thus the combined component count satisfies

~~~math
T'\le r(r+1)(2K+1)^{w\lfloor\log_2 r\rfloor}=N^{o(1)} .
~~~

Averaging the squares cancels the cross terms. The chosen minimum
therefore satisfies $\Phi_i\le\Phi_{i-1}+T'C_r^2$. Starting from zero
and using at most $N$ steps bounds every final centered grid sum by
$C_r\sqrt{NT'}=o(N)$. Grid gaps cost at most $4\lceil A/r\rceil=o(N)$
for fixed tests. Replacing phases and lower averages by their true
versions costs $o(N)$ as well. This proves the centering used in §3
and in D on the same history, including every fixed $M$ needed by D.

There are at most $1+3W/(2w)=O(K)$ block starts in $(l,u]$, hence
at most $(w!)^{O(K)}=N^{o(1)}$ completions per required average.

Factorial denominators through 3*N* have *O*(*N* log *N*) bits and
only fixed powers enter each new slot. Therefore [D selector §4](../Mixed/Selector.md#4-cost-from-a-cold-start)
still gives *N*^(2+o(1)) phase visits per shell with polynomial bit
cost per visit, and polynomial cold bit time and space in the numerical
query index. This is a mathematical algorithm. No implementation or
stream equality is claimed. For **EqualRate86 itself** the missing step
is a centered prefix estimate for these new tests on its actual history.
At all labels the top gap disappears on every stream. Neither this
argument nor the finite floors in [the checker](checker.py) control the
unchanged digit laws.
