# Binary visits at the quadratic approximation boundary

Let $y_n=\|2^n x\|$, where the bars mean distance to the nearest integer.
Suppose, for some $L\ge0$, every $P\in\mathbb Z$ and positive integer $Q$ satisfy

~~~math
 |x-P/Q|\ge 2^{-L}/Q^2 .
~~~

Thus any badly approximable number with constant $c>0$ qualifies with
$L=\max(0,\log_2(1/c))$. For integers $p,r\ge0$, put $s=2^r$ and

~~~math
 c_r=\frac12-\frac{\prod_{i<r}(1-2^{-2^i})}{4(1+2^{-s})},
 \qquad \theta=\frac12-\frac14\prod_{i\ge0}(1-2^{-2^i}).
~~~

**Finite deadline (Kernel-verified).** If $T\ge p$ is an integer and $y_n<c_r$ at
every $p\le n<T$, then

~~~math
 T < (4p+23+4L+5r)2^r - (2+L).                         \tag{1}
~~~

In particular every interval from $p$ up to, but excluding, the ceiling
of the right side contains a hit. An eventual bound for $Q\ge Q_0$
suffices whenever $2^p\ge Q_0$, uniformly in the depth.

**Asymptotic consequence (Lean-supported paper proof).** For every fixed $p$ and all sufficiently
large integers $N$ there is a start $p\le n<N$ with

~~~math
 y_n>\theta-2^{-N/(5\log_2 N)}.
~~~

Indeed the start can be forced to tend to infinity.

**Explicit moving target (Kernel-verified).** Write $h=\lfloor\log_2 N\rfloor$.
For every integer $N\ge2048$ with $23+4L\le3h$, there is an $h\le n<N$
with $y_n>\theta-2^{-N/(12h)}$. The approximation hypothesis is needed
only from $Q=2^h$ onward. For $x=\sqrt2$ the conclusion holds for
**every** $N\ge2048$ without additional premises. In both moving results the same start gives
$\|3\cdot2^n x\|=3y_n-1$ since $1/3\le y_n\le1/2$.
These are one-sided visits. A point well above $\theta$ qualifies.

## A finite descent and its time cost

The [Phase 86 argument](../../phase86/Logarithm/Moving.md) paid twice
at every depth and used a convergent geometric sum for an approximation
exponent above two. We keep the first return and sum the costs at
exponent two directly. The argument here is independent of any
irrationality estimate for logarithms.

Set $F_b(w)=b\min(w,1-w)$ and define

~~~math
 h_b(0)=\frac b{b+1},\qquad
 h_b(k+1)=1-\frac1{2b}+\frac{b-1}{b(b+1)}(h_{b^2}(k)-1/2).
~~~

Induction gives $b/(b+1)\le h_b(k)\le1-1/(b(b+1))$ for $b\ge2$.
Substitution also gives
$2h_b(k)-1=(b-1)(1-\prod_{i<k}(1-b^{-2^i})/(1+b^{-2^k}))$,
starting with $(b-1)/(b+1)$ and using $(b-1)(b+1)=b^2-1$.
Hence $h_2(r)=2c_r$. Folding a doubled fractional part gives
$2y_{n+1}=F_2(2y_n)$. We start with the samples $2y_n$ for $p\le n<T$.

At spacing $u=2^i$, the slope is $b=2^u$ and the remaining depth is
$k=r-i$. All present samples lie in $[0,h_b(k))$. Take the initial run
below $1/2$ (possibly empty) and then the run at or above $1/2$.
At $k=0$ a right sample has image strictly above $h_b(0)$, so it must
be last. If there is a first return $w$ to the left after a right sample,
then $k>0$ and, putting $\ell=b(1-h_b(k))$, we have

~~~math
 1/(b+1)\le\ell<w<1/2,\qquad
 z=\frac{b-(b+1)w}{b-1}=\frac12+\frac{b+1}{b-1}(1/2-w)>1/2.
~~~

Keep **that sample** and then every second one. From any retained
$w\in(\ell,b/(b+1)]$ the intermediate value is at least $b/(b+1)$.
If the next retained value exists it is therefore in the same band.
The change of variable sends the band into $[0,h_{b^2}(k-1))$ by the
height recursion. On the two branches, substitution of
$F_b^2(w)=b-b^2\min(w,1-w)$ gives $z_{\rm next}=F_{b^2}(z)$.
This proves induction even for a singleton. Every descended left run
is empty.

For a run of $m\ge1$ samples from time $v$, the initial coordinate is
within $b^{-(m-1)}$ of 0 or $b/(b+1)$, since the branch expands distance
from its fixed point by $b$ at each of the first $m-1$ steps.
Undo each earlier slope $B$ by $w=(B-(B-1)z)/(B+1)$, a contraction.
The earlier denominator factors multiply to $b-1$ by telescoping.
Undo the fold using the actual sign at time $v$ and a nearest integer.
Thus for some integer $P$,

~~~math
 Q=2^{v+1}(b^2-1),\qquad
 |x-P/Q|\le 2^{-v-u(m-1)},\qquad 2^p\le Q<2^{v+1+2u}.
~~~

This deliberately drops a factor two in the error. No coprimality
is needed. Comparing with the lower bound gives, strictly,

~~~math
 v+um<2v+5u+2+L.                                        \tag{2}
~~~

For $m=0,1$ this holds directly. If the run exhausts the interval,
$T\le v+um$ even with up to $u-1$ trailing unsampled positions.
Otherwise the first retained point has time exactly $v+um$.
After the initial left run put $v_0=2p+7+L$. The right runs are
bounded by $v_{i+1}=2v_i+5\cdot2^i+2+L$ for $0\le i\le r$.
These increasing bounds allow padding after early termination.
Dividing by $2^{i+1}$ leaves $5/2$ at each depth and a summable
$(2+L)2^{-i-1}$. Hence

~~~math
 T<v_{r+1}=2^{r+1}(v_0+2+L)+5(r+1)2^r-(2+L),
~~~

which gives (1). The term $5r$ is the cost of equal growth rates.
Substitution of two in a formula containing $1/(\nu-2)$ would lose it.

## Exponents above two

The same descent gives a second **Kernel-verified** implication.
Let $\nu>2$ and assume $|x-P/Q|\,Q^\nu\ge1$ for all integers $P$
and $Q\ge2^p$. Set $D=3\nu+1$. At any run the same comparison gives

~~~math
 v+um < \nu v+(2\nu+1)u+\nu \le \nu v+Du .
~~~

For $C=D/(\nu-2)$ the next time plus $C$ times the new spacing
is at most $\nu(v+Cu)$. The initial left run ends before
$\nu p+D$ with spacing still one. Hence a no-hit interval satisfies

~~~math
 T < \nu^{r+1}(\nu p+D+C)
   = \nu^{r+2}\left(p+\frac{(3\nu+1)(\nu-1)}{\nu(\nu-2)}\right).
~~~

At six the offset is $95/24<4$. No assertion that an individual
logarithm has the required measure is part of this formal theorem.

## Rounding and the quadratic example

For $z=2^{-s}$, the tail product lies between
$(1-z)(1-z^2/(1-z^2))$ and $1-z$. Subtracting it from $1/(1+z)$
gives a positive difference at most $z^2/(1+z)+z^2/(1-z^2)$.
After multiplication by the initial product divided by four,
$0<\theta-c_r<2^{-2s}$.

Write $H=\log_2 N$. Choose $s$ the least power of two at least
$N/(10H)$, so $s<N/(5H)$ for large $N$ and $r<H-\log_2(5H)$.
As soon as $4p+23+4L\le5\log_2(5H)$, (1) forces a hit before $N$.
This allows even $p=\lfloor\log_2 H\rfloor$ eventually.
For $\sqrt2$ use $L=2$. Indeed if $|\sqrt2-P/Q|<1$ then
$|\sqrt2+P/Q|<2\sqrt2+1<4$, while $|2Q^2-P^2|\ge1$ by irrationality.
Larger errors work immediately. More generally, for an irrational
root $x$ of $A X^2+B X+C$ with integer coefficients and $A\ne0$,
the same argument gives $c=1/(|A|(2|x|+1)+|B|)$ by subtracting
polynomial values when the error is below one.

For the explicit moving start take $p=h=\lfloor H\rfloor\ge11$.
Since $12h\le2^h\le N$ (induction from 11), there is a largest
$r\ge0$ with $12h\,2^r\le N$. Then $r\le h$ and $N<24h\,2^r$.
Consequently $4h+23+4L+5r\le12h$ and $2s>N/(12h)$.
Apply (1) with $T=N$. For $\sqrt2$, $23+4L=31\le3h$.

## Controls and limits

At depth zero $c_0=1/3$ and $x=1/3$ hits equality forever. At the
midpoint $F_b(1/2)=b/2\ge1$, so the midpoint can only terminate
a surviving trajectory. At slope two, $w=4/5$ maps to $2/5$,
which rescales to $4/5$ at slope four. This is exactly the forbidden
height at depth one. For a strict example at depth two take $w=81/100$,
return $19/50$ and new value $43/50<16/17$. If only that return
and one further old sample remain, the old next value $19/25$
is skipped and the new next time still bounds $T$.

For comparison, [GF-28 §3.2](../../phase22/classical-targets-and-recon.md#32-kempners-number)
uses Shallit's bounded partial quotients for
$\kappa=\sum_{j\ge0}2^{-2^j}$ (external input). It gives $L=3$
in (1) while binary discrepancy tends to one. More precisely,
for a fixed $1/3\le c_*<1/2$, the count of $y_n\ge c_*$ for
$\kappa$ below $N$ is $\log_2 N+O_{c_*}(1)$. If the next one
is $d$ places away at position $2^j$, the fractional part is
$2^{-d}(1+O(2^{-2^j}))$ by the geometric tail bound.
For large $j$ only $d=1$ qualifies, and it always qualifies.
Thus the fixed-level logarithmic count from iterating (1) has the
right order over badly approximable inputs. This control does not
prove sharpness of the moving deadline. The separate
[earlier-denominator proof](ShortDenominator.md) removes the factor
$r$ and gives $2^{-\eta N}$ tolerance for some $\eta>0$ in this class
when the starting cutoff is fixed. No digit frequency,
normality or uniform positive density follows from (1).

## Exact formal scope and replay

[Phase87Visits.lean](../../../NormalityChecker/Phase87Visits.lean)
uses the namespace `NormalityChecker.Phase87Visits`. The definition
`Measure x a L p` requires $1\le |x-P/Q| Q^a 2^L$ for every integer
numerator and every natural $Q\ge 2^p$. The expression `folded x n`
is $2y_n$. The definition `threshold` is the supremum of $h_2(r)/2$.
Theorems `finite_product` and `threshold_product` identify the levels
and the limit of the natural-order partial products. Theorem
`threshold_error` uses a weak upper error bound, sufficient because
the explicit moving estimate has strict slack in $2s$.

* `first_return`, `return_step` and `Trail.return_trail` prove the
  rescaling, two-step dynamics and retention of the actual first
  return. The internal proof clears integer linear expressions
  through every coordinate change and constructs the run approximants.
* `quadratic_step`, `quadratic_wait`, `power_wait`, `sixth_wait`
  and `power_visit` give the recursion and the all-denominator
  implications. The last gives a hit at least $\theta-2^{-2s}$
  whenever $T$ meets the displayed power deadline.
* `quadratic_moving` gives the explicit moving implication.
  Theorems `sqrt_two_measure`, `sqrt_two_visit` and `sqrt_two_moving`
  discharge the arithmetic hypothesis and give both deadlines for
  $\sqrt2$. The finite deadline there is $(4p+31+5r)2^r-4$.
* The coefficient $1/5$ asymptotic consequence, the general polynomial
  estimate, the triple identity and the GF-28 comparison are paper
  deductions. Cross-model review is not independent human peer review.

In a prepared project checkout on Hail, use the pinned toolchain
and the following commands. The module builds silently, the axiom
lists contain only `propext`, `Classical.choice` and `Quot.sound`,
and replay exits successfully.

~~~sh
lake env lean -j2 -DwarningAsError=true \
  -o .lake/build/lib/lean/NormalityChecker/Phase87Visits.olean \
  NormalityChecker/Phase87Visits.lean
{
  echo 'import NormalityChecker.Phase87Visits'
  echo 'open NormalityChecker.Phase87Visits'
  awk '/^theorem / {print "#print axioms " $2}' NormalityChecker/Phase87Visits.lean
} | lake env lean -DwarningAsError=true --stdin
lake env leanchecker -v NormalityChecker.Phase87Visits
~~~
