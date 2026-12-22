# Equal exponential rates on one partition

**Paper proof.** The same random labels give joint absolute normality
for the selected dyadic logarithm, dilogarithm and trilogarithm, even
with three different bounded nonconstant integer patterns chosen after
the draw. One deterministic polynomial-time selector also works.
No assertion of normality for their totals follows.
[Packet conventions](Interface.md) · [Deterministic algorithm](Selector.md) ·
[Checks](Checks.md) · [Finite Lean comparison](../../../NormalityChecker/Phase86EqualRate.lean).
Cross-model review is not independent human peer review.

## 1. Start with orders one and two

Use the [common law](Interface.md) throughout. Write
$A_s(m)=m^{-s}+(m+1)^{-s}/2$ on positive odd $m$, and
$X_s(c)=\sum_m 2^{-m}A_s(m)c_{\lambda(m)}$.
For any two bounded nonconstant integer sequences $c,d$ on the
nonnegative labels, consider the row $hX_1(c)+kX_2(d)$,
$(h,k)\in\mathbb Z^2$ nonzero. If $h\ne0$, two labels with different
$c$ give a prefactor difference

~~~math
h(c_i-c_j)A_1(m)+k(d_i-d_j)A_2(m)
=\frac{3h(c_i-c_j)}{2m}+O(m^{-2}).
~~~

This remains true for $c=d$. If $h=0$ the difference starts at order
two on some pair, with coefficient $3k(d_i-d_j)/2$. Thus the clocks
are respectively shifted by $\lfloor\log_2 N\rfloor$ and
$\lfloor\log_2 N^2\rfloor$. Sections 3–5 below prove cancellation
whenever this first difference exists. By the character criterion the
pair is jointly absolutely normal. Here and below that means uniform
distribution of $b^n$ times the tuple modulo one for every integer
$b\ge2$. The same reasoning takes the least order with nonzero
character coefficient in any finite list of distinct positive integer
orders. This includes $1,2,3$ with one common indicator of any
nonempty proper union. Exact regrouping gives the totals
$\sum_{j\ge1}2^{-j}/j^s$.

The distinction from [LS-05](../../polynomial-certificates.md#why-signed-orders-survive-together)
is important. There, on sparse multiplicative supports in a specified
base, cancellation at zero leaves an integer numerator with nonzero
constant term for a denominator argument. Here cancellation at
**infinity** selects a moving block for simultaneous all-base tests.
[GF-271 §3.1](../../phase42/w1-partitions-gemini.md) and
[GF-288 §6](../../phase43/w1-partitions-sol.md) construct groups
with controlled denominators, including common groups for several
orders. Those controls do not estimate this permutation average.
[LS-50](../../phase85/Common/README.md) treats marginals.
[LS-47 §§1–6](../../phase85/Mixed/README.md) already handles mixed
radices, common periodic refinements, nonlinear descent and a separate
joint selector for inverse first powers. We reuse its sampling and
centering arguments. The new steps are elimination at a shared radix,
the order-dependent clock, freezing and mesh, and scoring all surviving
orders on the same stream. No priority claim beyond this comparison.
The extension concerns zero background on the cube-root schedule.
LS-47 also treats compact backgrounds and other schedules, which
are outside the present comparison.

## 2. The theorem and the exact affine restriction

A source is indexed by an integer radix $q\ge2$, a period $p\ge1$,
a residue $0\le a<p$ of $(m-1)/2$, and a strictly proper rational
function $R\in\mathbb Q(m)$ without poles on the positive odd slots
of that residue. It pays $q^{-m}R(m)$ there and zero elsewhere.
Use reduced representatives at removable singularities. Also allow
$R=A_s$ for nonintegral positive rational $s$. For the random assertion
one may add $A_s$ for any **prescribed countable** set of positive
real orders. This covers any fixed finite list of distinct positive
real orders. The choice of exceptional real orders precedes the draw.
Absolute convergence follows from boundedness on the discrete support.

Fix a countable real field $F$ containing the source totals before
drawing labels. In the deterministic assertion use the field generated
over the rationals by the allowed totals, omitting the additional real
orders. In either case take **any** finite list of sources, bounded
integer column patterns of any fixed finite dimensions, and finite
$F$-linear combinations of the resulting sums. Call the output $X$.
One may also add a fixed vector over $F$. All such choices, including
the patterns, are simultaneous. For the random law the assertions hold
on one measurable event of probability one. The [selector](Selector.md)
gives the same conclusions for one specific computable stream, by a
separate proof.

Here is the affine space for the theorem.

1. Refine periods to a common multiple, splitting sums by residue.
   At each radix and residue combine literal identities and choose an
   echelon basis of the rational factors with distinct leading orders
   at infinity. Indeed, multiply by one common denominator and eliminate
   the polynomial numerators by descending degree over $\mathbb Q$.
   Discard zeros, then divide back. The orders are the differences of
   degrees and the leading coefficients are nonzero. No new pole occurs
   on that residue. Append distinct nonintegral $A_s$ there. Their
   leading terms $(3/2)m^{-s}$ have distinct orders outside the integer
   list, so no further linear relation arises even over the reals.
   In particular dependence cannot appear merely by sampling along
   the residue, since a first nonzero term dominates eventually.
2. Denote the resulting sources by $j$, with weights $a_j(m)$, totals
   $S_j$, and combined columns $v_{j,i}$ for label $i$. The columns take
   only finitely many values. For the proof one can keep the original
   integer channels in separate coordinates and perform the final
   linear operations afterward. In fact any finite alphabet of vectors
   over $F$ is allowed by using an indicator per alphabet element.
   Put $V_j=\mathrm{span}_{\mathbb R}\{v_{j,i}-v_{j,0}:i\ge0\}$.
   With the optional translation $d$ define

~~~math
X=d+\sum_j\sum_m a_j(m)v_{j,\lambda(m)},\qquad
\mathcal A=d+\sum_j S_jv_{j,0}+\sum_j V_j .
~~~

**Theorem.** Exactly the polynomials over $F$ vanishing identically on
$\mathcal A$ vanish at $X$. Every rational expression whose denominator
restricts to a nonzero polynomial is therefore safe at $X$ (test each
division for nested syntax). For any tuple of such rational functions,
every integer character with nonconstant restriction has vanishing
exponential average in every integer base. Hence joint uniformity
holds if all nonzero integer characters qualify. More generally, in a
given base it holds exactly when every nonzero character with constant
restriction has a value normal in that base. Indeed multiples of each
such row must also cancel. The character criterion follows by the
trigonometric approximation in [LS-47 §5](../../phase85/Mixed/README.md#5-restrict-first-then-descend).

Different sources occupy separate coordinates if desired. In that
product their free coordinates are algebraically independent over
$F$. This asserts no independence among the $S_j$. No proper affine
subspace over $F$ of the displayed space could contain even the realized
point. Arbitrary real coefficients chosen from the outcome are excluded,
since one could subtract the realized value itself.

For example, add the odd logarithms $2/(mq^m)$ and the paired Machin
series with weight
$(-1)^{(m-1)/2}(16\cdot5^{-m}-4\cdot239^{-m})/m$
to the dyadic packets. These represent $\log((q+1)/(q-1))$ and
$\pi$ before selection by [LS-42 §1](../../phase84/Transfer/README.md).
At radix two $1/m$ and all the integer $A_s$ are independent by testing
the highest pole at $-1$ successively. At radix five the two Machin
signs give opposite coefficients on the two residues. A single
Machin pattern also has its own radix 239 term. Even if ordinary
logarithms at both radices are present, cancellation on both residues
forces both the ordinary and signed column differences to vanish.
Thus one nonconstant scalar pattern per such distinct logarithm,
one for Machin and one per distinct packet order give a jointly
absolutely normal tuple. Both Machin terms use the same label.
On an arbitrary refinement the rule remains to test the combined
columns, including every sign.

## 3. The first surviving order

For linear rows remove constant columns after combining sources. They
contribute the exact constants $c_jS_j$ to the intercept. More generally
work with a total $C^2$ scalar test $f(Z)$ of separate source vectors,
ordered by $(q,s)$ where $R(m)=c m^{-s}+O(m^{-s-1})$, $c\ne0$.
This expansion follows by division at infinity or the mean value theorem
for $(1+1/m)^{-s}$. Suppose all input pairs are lexicographically at
least $(q,s)$ and that at the actual point, on some residue with that
pair, the derivative along a column difference has magnitude at least
$\eta>0$. Section 6 proves that such a lift suffices. Constants in the
estimates may depend on any fixed test, column bound and separation.
The selection of a separated test is pathwise, after the simultaneous
centered estimate.

Fix $b\ge2$ integral and $M\ge1$ integral. Write $\alpha=\log_q b$,
$x=\alpha n$, and group nonnegative starts by $N\le x<3N$,
$N=3^r$. With $K,w,t$ from the interface put

~~~math
H=MK,\quad h=\lfloor\log_q N^s\rfloor,\quad
B=2\lfloor(x-h)/2\rfloor,\quad \theta=x-h-B,\quad
l=B-2H,\quad u=B+H .
~~~

Keep $l\ge N$ and $u<3N-2t$. Since $0\le\theta<2$, the discarded
count in every prefix is at most $(h+3H+2+2t)/\alpha+2=o(N)$.
The $H$ odd slots of $(l,B]$ contain at least $M$ full blocks, since
skipping to a boundary loses at most $w-1$ slots and $(M+1)w-1\le H$.
Use the first $M$. Reveal each complete permutation at its first slot,
with history $\mathcal F_y$ through slot $y$. A block straddling $l$
is already known. Each chosen block is fresh.

Write $Z_y$ for the true head through $y$, $R_0=Z_{N-1}$,
$Y=Z_u-Z_l$, $g=\nabla f(R_0)$. Let $Y_*$ contain only increments at
the leading pair. For a source with pair $(j,d)$ the sum of norms
past $y\ge N-1$ is $O(j^{-y}(y+1)^{-d})$ by a geometric sum.
In particular its contribution past $l$ scaled by $b^n$ is

~~~math
O\left(q^{2H+2} N^{s-d}(q/j)^l\right),
~~~

since $b^n=q^{l+2H+\theta+h}$ and $q^h\le N^s$. This is $o(1)$
for $j>q$ even if $d<s$, and for $j=q,d>s$ because
$q^{2H}=N^{o(1)}$. It bounds every subset of those slots, including
the chosen fresh blocks. At $u$ replace $2H$ by $-H$, so the full
scaled tail is $O(q^{-H})$. On a compact box containing all segments
of summation the first two derivatives are bounded. Integrating the
gradient from $Z_l$ to $Z_u$, the error in turns in replacing
$b^nf(Z_u)$ by

~~~math
b^nf(Z_l)+b^n g\cdot Y_*
~~~

is at most a constant times $q^{2H} q^{1-N}+
b^n\|Y-Y_*\|=o(1)$. Indeed the whole segment is within $O(q^{1-N})$
of $R_0$. All heads, signs and translations stay in the first term.
Dropping an earlier faster head would have no such error bound.

Set $v=x/N$, $\beta=q^h/N^s\in(1/q,1]$ and
$T_n=\beta q^\theta v^{-s}$. For $m=B-1-2i$, $0\le i<H$,

~~~math
b^n q^{-m}R(m)=c q^{1+2i}T_n
+O\left(q^{1+2i}\frac{1+h+2H}{N}\right).
~~~

In fact $0\le x-m<h+2H+2$ and the derivative of $z^{-s}$ on
$[1,3]$ has absolute value at most $s$. Thus replacing
$N^sR(m)$ by $c(N/x)^s$ costs $O((1+h+2H)/N)$, also a relative
bound as $|c|3^{-s}>0$. For integral $s$ this step is
[freeze_prefactor](../../../NormalityChecker/Phase86EqualRate.lean).
Even summing the errors over the entire block before division by $w$
costs $O(q^{2H}(1+h+2H)/N)=o(1)$, also for $K=o(r)$ tending to
infinity. The order shift and the factor $v^{-s}$ must change together.

## 4. Mesh and sampling

Keep the source, base, period and number of blocks $M$ fixed as
the shell index tends to infinity.

Write $e(y)=\exp(2\pi i y)$. For any chosen block and one specified
leading residue the mean over retained starts, normalized by $N$, of

~~~math
\left|\frac1w\sum_{m\ {\rm in\ that\ block\ and\ residue}}
e(\xi b^n q^{-m}R(m))\right|
~~~

tends to zero uniformly for $\delta\le|\xi|\le D$, one frequency
per shell. Here are the details adapting
[LS-47 §3](../../phase85/Mixed/README.md#3-real-frequencies-and-permutation-sampling).
In reverse order the block gives an interval in $[0,H)$ filtered
by $i\equiv B/2-1-a\bmod p$. This accounts for parity and any
periodic sign. By §3 use $P_I(c\xi T_n)$ with
$P_I(z)=\sum_{i\in I} e(q^{1+2i}z)$ for the filtered interval.
For fixed $I$ orthogonality gives $\int_0^1|P_I|^2\le H$, so
$\int |P_I(c\xi y)|^2\,dy=O(H)$ on any subinterval of
$[3^{-s}/q,q^2]$ by periodicity. Also $|P_I|\le H$ and
$|P_I'|=O(q^{2H})$.

Bin the fractional parts of $j\alpha/2$, $0\le j\le\lfloor\sqrt N\rfloor$,
in $\lfloor\sqrt N\rfloor$ equal bins. Two in one bin give
$1\le k\le\sqrt N$ and integer $a'$ with $|k\alpha-2a'|\le4/\sqrt N$.
On $n=z+kj$ the mesh spacing in $v$ is $\Delta=\alpha k/N$.
Set $A=(\alpha-2a'/k)N/\alpha$. Reduce $2a'z/k-h+Av$ into
$[0,2)$ modulo two to obtain $\theta(v)$, agreeing at all samples.
Then $\Delta(1+|A|)\le(\alpha+4)/\sqrt N$.
On $[1,3]$, $T(v)=\beta q^{\theta(v)}v^{-s}$ takes values
in the interval above with $O(1+|A|)$ smooth pieces. A constant
argument has no resets. On each piece

~~~math
T'/T=A\log q-s/v,\qquad (T'/T)'=s/v^2\ge s/9.
~~~

For $|A|\ge 2(s+1)/\log q$, substitution on each piece costs
$O(H/|A|)$ for the integral of $|P_I(c\xi T)|^2$. Otherwise the
set where $|A\log q-s/v|\le H^{-1/2}$ has length at most
$18H^{-1/2}/s$. Charge $H^2$ there. Elsewhere substitution on a
bounded number of monotone pieces costs $O(H^{3/2})$ in total.
Smooth variation is $O((1+|A|)Hq^{2H})$ by differentiation,
plus $O((1+|A|)H^2)$ for jumps and exact hits. The weighted lattice
sum differs from the integral by at most $\Delta$ times this variation
plus $O(\Delta H^2)$ at the ends, by bounding each cell by its
oscillation. This is $O(H)$ since $q^{2H}\le\sqrt N$ eventually.
Summing over $k$ progressions gives $O(NH^{3/2})$ for the fixed
square by $k/\Delta=N/\alpha$.

Round both ends down on the grid $\lfloor jH/J\rfloor$,
$0\le j\le J=\lceil H^{1/8}\rceil$. The loss is at most
$2\lceil H/J\rceil$ terms. Bound the varying rounded square by
the sum of $O(p(J+1)^2)$ fixed squares, then apply Cauchy–Schwarz
over $O(N)$ starts. Since $w\asymp_M H$, the normalized mean is
$O(H^{-1/8})+o(1)$. Positivity of $s$ is essential here. At order
zero even the trace $q^{-m}$ with $b=q$ has integer turns at
$m\le n$. No estimate uniform in orders down to zero was used.

For the finite conditional average of $U_n=e(b^nf(Z_u))$ given
$\mathcal F_l$, use the approximation of §3. It factors into a known
unit and independent block factors, each of modulus at most one.
Among the labels below $w$ choose a modal **combined** column for
all leading residues. If there are $D_0$ possible columns it occurs
at least $w/D_0$ times. Eventually both witness labels from §3 are
present and their gap at $R_0$ is at least $\eta/2$ by continuity.
One differs from the mode in frozen derivative on the active residue
by at least $\eta/4$. Use the same witness and mode throughout the
shell. Their projected gap is bounded above by a fixed constant.

In each chosen block expose positions except those of this witness
and all modal copies. The remaining $d$ positions form a uniform
subset before exposure, with the witness uniform among them. Relative
to all modal entries there, the witness at $m$ introduces a unit
$z_m$ with the corresponding derivative difference on its residue.
For $\mu=w^{-1}\sum_m z_m$ the subset mean has second moment
$|\mu|^2+(w-d)(1-|\mu|^2)/(d(w-1))$, by the one- and two-slot
inclusion probabilities $d/w$ and $d(d-1)/(w(w-1))$. Consequently
the modulus of the averaged factor is at most $|\mu|+\sqrt{D_0/w}$
for $w\ge2$. The other residues cost at most $1-1/p+1/w$ in
$|\mu|$, and the active one contributes $o(N)$ summed over starts
by the mesh estimate. Telescoping the product of $M$ factors bounded
by one gives

~~~math
\frac1N\sum_{\rm retained}
|\mathbb E(U_n\mid\mathcal F_l)|
\le (2/\alpha+1/N)(1-1/p)^M+o(1).
~~~

This is a pathwise inequality for the finite averages with the
pattern held fixed in all completions. It never conditions the
probability law on a derivative event.

## 5. One event for all patterns

For now fix all data, including a total template, base, positive
integer $M$ and a finite alphabet of combined columns. Each centered
difference $U_n-\mathbb E(U_n\mid\mathcal F_l)$ for a deterministic
restriction to labels below $w$ is bounded by two, measurable at $u$
and centered at $l$. There are at most $D_1^w$ restrictions for alphabet
size $D_1$. Earlier shells use only these labels. Use stride
$P=\lceil(3H+2)/\alpha\rceil$ in $n$. The next lower cut is at least
the preceding upper cut because $B_{n+P}-B_n\ge\alpha P-2$.
Along each progression even with skips these are martingale differences.

For either signed component the conditional exponential moment at
$t'$ is at most $\cosh(2t')\le\exp(2t'^2)$ by convexity and the
power series. Iteration and minimization bound the upper tail at
$y>0$ for $j$ terms by $\exp(-y^2/(8j))$. Any shell prefix exceeding
$\epsilon N$ in modulus forces a progression component prefix above
$\epsilon N/(\sqrt2 P)$. Each progression has $O(N/H)$ terms.
Union over endpoints, signs, components and restrictions therefore
costs at most

~~~math
4(2N/\alpha+1)\exp(w\log D_1-c_{b,q}\epsilon^2N/H)
~~~

for late shells and a positive constant. This is summable. Take a
countable intersection over rational $\epsilon>0$, all fixed data and
the countable templates of §6. On this event insert any realized
restriction in the simultaneous bound, without adapting it inside
the averages. The centered sums are $o(N)$ through every prefix.

Restore the conditional means, the tails and the discarded starts.
For a separated test the limsup of the maximal true prefix modulus
divided by $N$ is at most $(2/\alpha)(1-1/p)^M$ for each fixed $M$.
The true sums no longer depend on $M$, so the limsup is zero.
As $\sum_{3^r\le\alpha n_*}3^r\le3\alpha n_*/2$, this proves the
full vanishing average. The [deterministic proof](Selector.md) replaces
only the centered estimate.

## 6. Nonlinear descent and controls

In the product of the source spaces choose basis matrices $U_j$ from
column differences and left inverses $B_j$ over $F$ by nonsingular
minors. For $Z_j=\sum_m a_j(m)v_{j,\lambda(m)}$ write

~~~math
Z_j=S_jv_{j,0}+U_j t_j,\qquad
t_j=B_j(Z_j-S_jv_{j,0}).
~~~

Rank zero uses empty coordinates. Absolute convergence proves the
first equality. The second defines a lift even at partial inputs off
the affine space. The map from free coordinates to $X$ has image
$\mathcal A$. Use all polynomial templates over $F$ and templates
$P g_a(Q)$ for $a=2^{-j}$, $j\ge0$, integral, where $g_a(y)=1/y$
for $|y|\ge a$ and otherwise
$g_a(y)=(3z-3z^3+z^5)/a$, $z=y/a$. Values and the first two
derivatives match at both ends by differentiation. All these total
templates form a countable family, including the affine substitutions.

If a nonzero polynomial over $F$ vanishes at $t$, take one of least
total degree. It depends on a variable of a first pair $(q,s)$ after
collecting coefficients at their actual values. Remove all earlier
variables identically before writing its lift. Some partial in that
pair is a nonzero polynomial of lower degree, hence nonzero at the
point. It equals the derivative along a basis column difference by
$B_jU_j=I$. With a smaller positive rational separation, §§3–5 in
base two give cancellation, contradicting the constant unit phase.
This proves independence and the polynomial assertion by substitution.
In particular a nonzero denominator on restriction cannot vanish here.

For a nonconstant rational character restriction, remove inessential
variables in the rational function field. Indeed, in one variable
over the field of the others, $P'Q=PQ'$ with coprime nonzero $P,Q$
forces $P\mid P'$ and $Q\mid Q'$, so both are constant in that
variable. The first genuinely present pair thus has a partial with
nonzero numerator, which survives evaluation by independence.
Choose the splice threshold below the absolute denominator value.
Its lift agrees locally in value and derivative, and §§3–5 apply.
Different reduced representatives agree by cross multiplication.
The order of this argument matters. For $x^2+y$ a derivative zero
at $x=0$ alone would not justify deleting $x$ and choosing a later
clock. Even $5^n(2^{-n}/n)^2$ diverges. Independence excludes that
zero for a free $x$. On a diagonal $x=y$ the expression $1/(x-y)$
instead fails already on restriction.

**Examples and failed transfers.**

* The opposing prefactors $1/m$ and $1/(m+1)$ at the same radix
  have difference $1/(m(m+1))$. Its normalized residual at order
  two is $-1/(m+1)$, exactly as in the Lean comparison. The
  order-one clock sees a vanishing gap. Even the ordinary dyadic
  logarithm collides with the packet since
  $2A_1(m)-3/m=-1/(m(m+1))$.
* Identical selected sources $(x,x)$, proportional $(x,2x)$ and
  opposite $(x,-x)$ fail by rows $(1,-1),(2,-1),(1,1)$ respectively.
  With different patterns on duplicate sources one combines the
  row before testing. Two distinct singletons on the same source have
  two independent directions by a third unused label. For complementary
  sets the sum row gives exactly $S_j$. Taking all labels makes every
  difference zero. A surviving row on another source still keeps this
  constant in the intercept. The full field of totals may have relations.
* For the endpoint interface the tuple $(L(S),D(S),T(S))$ has full
  space for nonempty proper $S$. For several sets the span is that
  of their membership differences **separately at each order**.
  Coefficients involving the true $L$ are permitted by the field.
  For example the triangular linear map with rows
  $(1,0,0),(6L,12,0),(8L^2/21,8L/7,8/7)$ is invertible, so
  every nonzero character survives. This statement needs no
  exponential or logarithmic closure.

**Open.** Even for the dyadic order-one total the missing implication
is a vanishing average for the unchanged constant row, for all
nonzero frequencies. The present forecast on such a row has modulus
one. Approximating it by proper unions supplies no uniform onset,
since any finite prefix uses only finitely many labels. Nor is there
a proof that an earlier computed stream meets the new centered
estimates. The random claims use the precise cube-root law, without
an assertion for all compact parameter sets on that law.
