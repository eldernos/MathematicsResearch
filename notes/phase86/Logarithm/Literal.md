# The initialized orbit

Write $a=\ln 2$, $y_n=\|2^na\|$ (distance to the nearest integer),
$g_n=\min(y_n,\|3\cdot2^na\|)$. The following estimates are on the
**unchanged number**. They require neither a partition nor substitute heads.

## 1. Simultaneous interior visits

**Paper proof.** Define, for integers $b\ge2$ and $r\ge0$,

~~~math
h_b(0)=\frac{b}{b+1},\qquad
h_b(r+1)=1-\frac1{2b}+\frac{b-1}{b(b+1)}
\left(h_{b^2}(r)-\frac12\right),\qquad c_r=\frac12 h_2(r).
~~~

For each fixed $r\ge2$, the count of $n<N$ with $y_n\ge c_r$ is
$\gg_r\log N$. Every such start has $g_n\ge3c_r-1$. The first two
pairs of thresholds are $(7/17,4/17)$ and $(106/257,61/257)$.
For example the latter restricts the true phase to $[106/257,151/257]$
and simultaneously keeps its triple at distance at least $61/257$.
Indeed $1/3< c_r\le y_n\le1/2$, so $\|3\cdot2^na\|=3y_n-1\le y_n$.

**Paper proof using External input S** (Krisman, Hexagon 2612.00426v1,
Theorem 1.2, page 2, unrefereed). Every sufficiently late interval
$[p,(1+\epsilon)p]$ contains such a visit, for each fixed $\epsilon>0$.
The count divided by $\log N$ tends to infinity, and the number in
each such interval tends to infinity with $p$. Both count conclusions
also hold for simultaneous tests of the two literal heads at **both**
multipliers at threshold $3c_r-1$, with starts restricted to $n<M$
and windows contained there. For the heads take $N=M$ for the prefix
conclusion. Without S their prefix count is still $\gg_r\log M$.

The gain concerns the event. The growth orders for individual bit
counts are unchanged. [CC-05](../../../docs/results.md#cc-05) counts
transitions. [GF-524 §3](../../phase60/w1-a-allradix-logpi-sol.md#3-proportional-windows-and-the-restored-heads)
treats the single lag $\|3\cdot4^na\|$ at $4/17$ by two runs.
That lag alone can be large throughout on the control $1/5$ while
$\|2^n/5\|\le2/5$ always. Here the same start works for both
multipliers, at arbitrarily many fixed levels of the recurrence.
The extra step is a rescaling of a two-step return to another tent map.
No priority claim about tent maps or extremal orbits is intended.
The [moving-threshold argument](Moving.md) compares these levels
with the classical spectrum and gives a uniform-in-depth estimate.
The published measure of Marcovecchio (Acta Arith. 139, Theorem 1.1)
improves the waiting ratio by replacing 6 with 3.57455391. The
restricted bounds in GF-72 concern the corresponding restricted
denominators. CC-05 retains stronger individual bit counts and its
ratio-34 wait. The new event requires two tests at the same shift.

### Arithmetic estimates used

For each fixed integer $D\ge1$, all sufficiently large $p$ and every
integer $m$ we use

~~~math
|a-m/(D2^p)|>2^{-\nu p}.
~~~

One can take $\nu=6$ unconditionally. Here is a direct adaptation of
[CC-05's integral](../../../NormalityChecker/LogTwoLinearForms.lean#L14)
and [coefficient argument](../../../NormalityChecker/LogTwoLinearForms.lean#L128).
Write $L_p=\mathrm{lcm}(1,\ldots,p)$ and integrate
$(3-x-2/x)^p\,dx/x$ from 1 to 2 to obtain $I=Aa+B/L_p$ with integral
$A,B$, $|A|\le6^p$. Indeed the Laurent coefficient of $x^{-i}$ for
$i>0$ contains $2^i$, clearing the endpoint denominator. The kernel
is nonnegative, has maximum $3-2\sqrt2$, and exceeds $1/6$ in a fixed
neighborhood of $\sqrt2$. Hence $I\gg6^{-p}$ and
$0<D2^p L_p I<1/2$ eventually by the prime number theorem
($2e(3-2\sqrt2)<1$). Subtracting the integer $L_p A m+D2^p B$
leaves absolute value at least $D2^p L_p I$. Thus the error is at least
$I/6^p\gg36^{-p}$. Equally, for arbitrary large denominator $Q$ use
$p=\lceil\log_2 Q\rceil$ in the integral and replace $D2^p$ by $Q$.
This yields $|a-m/Q|>Q^{-6}$ eventually.

**External input S.** For any fixed $\nu>1$ the displayed estimate
follows by taking exponent excess $(\nu-1)/2$ and the primes of $2D$
in [Krisman, Hexagon 2612.00426v1, Theorem 1.2, p. 2](https://hexagonmath.org/pdf/2612.00426v1#page=2).
See the [pinned StatementB](https://github.com/telaviv/log-base-b-irrationality-exponent/blob/7c531763a45e8d40ad13b902afd3579614e035c6/MuBLog/Statements.lean#L44)
and [Phase 61 replay](../../phase61/w1-f1-lean-compositions-sol.md).
This is an unrefereed external input. No new Lean verification is claimed.

### Return argument

For $F_b(x)=b\min(x,1-x)$ consider a finite trajectory in $[0,h_b(r))$.
The bounds $b/(b+1)\le h_b(r)<1$ and strict increase with $r$
follow by induction. The difference $h_b(1)-h_b(0)$ is positive
since $1-1/(2b)>b/(b+1)$ and $h_{b^2}(0)>1/2$. The positive
coefficient propagates strict increase. Replacing $h_{b^2}(r)$ by
one gives the upper bound $1-1/(b(b+1))<1$.
Call $x<1/2$ left and the rest right. At depth zero, a right value
must be last, since its image exceeds the bound.

At positive depth, follow the initial left run (possibly empty) and then the right run.
If there is a return to the left, denote the return value by $x$.
Put $h=h_b(r)$, $\ell=b(1-h)$ and $d_b=(b-1)/(b+1)$.
Then $1/(b+1)<\ell<x<1/2$. Every second value from here lies in
$(\ell,b/(b+1)]$. In fact for any such value $w$ the next is at least
$b/(b+1)>1/2$ and below $h$ when present. The following value lies
above $\ell$ and at most $b/(b+1)$. On this subsequence the change
of variable $z=1/2+(1/2-w)/d_b$ gives

~~~math
0\le z<h_{b^2}(r-1),\qquad
F_b^2(w)=b-b^2\min(w,1-w),\qquad
z_{\rm next}=F_{b^2}(z).
~~~

The upper bound is the defining recurrence evaluated at $w=\ell$,
with strictness from $w>\ell$. This proves the reduction even if
the last pair is incomplete.

Apply it to $x_n=2y_n$, for which $x_{n+1}=F_2(x_n)$.
At recursion depth $i$ we sample every $s=2^i$ original steps with
slope $b=2^s$, using an invertible rational affine function of $x_n$.
A run of $m$ sampled values starting at original index $v$ stays on
one branch. Its first value is within $b^{-(m-1)}$ of the branch
fixed point (0 or $b/(b+1)$), by expansion. Undoing the affine map
and the distance fold produces integers $P$ and a fixed denominator
factor $D$ with

~~~math
|a-P/(D2^v)|\le C_r\,2^{-v-s(m-1)}.
~~~

Indeed each inverse map is $w=b/(b+1)-d_b z$, a contraction
with denominator factor $b+1$. The last factor two is undone
by choosing the sign at the nearest integer. Thus one can take
$C_r=1$ and $D=2\prod_{j=0}^r(2^{2^j}+1)$ for all depths up to $r$.
At depth zero the branch centers are 0 and 2/3. Inductively,
pulling either center at the next depth back through one inverse
multiplies its denominator by at most the current factor $b+1$
and cannot enlarge the radius. The distance fold adds the factor
two. For a fixed depth the resulting denominator multiplier is
constant. For the ordinary measure, absorb it by using the stronger
bound with exponent strictly below 6 from the integral above and
taking the start sufficiently late. Under S include its prime factors
in the fixed set before choosing the onset.
There are only finitely many rational centers for fixed depth, so
$D$ can be a common multiple, independent of the trajectory. The
arithmetic estimate gives $v+sm\le\nu v+O_r(1)$ for late starts.
There are at most $2r+2$ runs, counting a possible final singleton
on the right at depth zero. At a return the next run starts just after
the preceding sampled run at its old spacing. At the end at most
$2^r-1$ original indices follow the last sample. Thus any interval
$[p,t]$ with no hit satisfies $t\le\nu^{2r+2}p+O_{r,\nu}(1)$ for
large $p$. In particular any fixed ratio above $6^{2r+2}$ works
unconditionally, and with S any ratio above one works.
Disjoint geometric intervals with ratio slightly greater than the
working ratio give the logarithmic count. With S take that ratio
arbitrarily close to one. Subdividing any proportional window into
arbitrarily many fixed smaller proportional windows proves divergence
there. This argument with S alone gives no varying-depth estimate.

For the literal heads of [GF-545](../../../docs/results.md#gf-545)
use depth $r+1$ on the true orbit. Take the unit-multiplier error
below $c_{r+1}-c_r$ and the tripled error below three times that gap.
For instance $c_4-c_3=45/16843009$. Both follow eventually from §2.
At depth 2
the orbit of $3/17$ cycles through distances $3,6,5,7$ divided by 17.
It reaches $7/17$ exactly and illustrates why the no-hit interval
is open at the upper endpoint.

## 2. The LS-46 test remains open

Use the [frozen cuts](Interface.md) and [tail bounds](README.md).
Put $X=H_2(U)$, $Y=H_3(R)$. For $n<M$, both signed head errors
after multiplication by $k2^n$ are negative of magnitude below
$\epsilon_M=3(2/3)^M/R$ for $k=1,3$. Define

~~~math
C_j(k)=\#\{0\le n<M:\min(\|k2^nX\|,\|k2^nY\|)\ge1/8\}.
~~~

The goal is one fixed $k$, one $\eta>0$, and $C_j(k)\ge\eta M$
for **every** sufficiently large $j$. For $M\le N<3M$ this gives,
with $A_N(x)=N^{-1}\sum_{n<N}\|2^nx\|$,

~~~math
k A_N(a)\ge A_N(ka)\ge(\eta/3)(1/8-\epsilon_M).
~~~

On the precise [LS-41 §1 event](../../phase84/Logarithm/README.md#1-the-pair-and-the-surviving-frequencies)
for a fixed countable field containing the roster and $a$, take any
nonempty proper odd-series union $z$ and $w=a-z$. By
[LS-41 §3](../../phase84/Logarithm/README.md#3-the-unsigned-test)
the fraction $E_N$ of equal first bits after the first $N$ binary
shifts of the two summands is $2A_N(a)+o(1)$. Hence
$\liminf E_N\ge\eta/(12k)$. With $T_N$ the number of changes starting
among the first $N$ digits, $2NA_N(a)\le2T_N+2$ by summing the
geometrically weighted disagreements at each lag. Changes alternate,
so each bit has lower frequency at least $\eta/(48k)$.
[GF-322](../../../docs/results.md#gf-322) gives strict upper extreme
interval discrepancy for $ka$ and for $a$ (limsup below one).
Conversely positive lower transition density for $ka$ gives the
test since changes have distance at least $1/4$. These implications
reproduce [LS-46](../../phase85/Recombination/README.md).

**Constant row.** Selecting every class makes the coefficient at
every odd index one, giving $a$ and complement zero. Their first-bit
agreement is then just the zero frequency. For any split the diagonal
character $(k,k)$ equals the character of $ka$ identically. The
proper-union event supplies no bound here. Neither a moving translate
nor a chosen target preserves this row of the initialized sum.

## 3. Odd groups and adjacent starts

At start $n$ let $m$ run over odd positive integers at most $n$.
There are $1+\lfloor\log_2(n/m)\rfloor$ terms in its group,

~~~math
G_m(n)=\sum_{0\le l\le\lfloor\log_2(n/m)\rfloor}
\frac{2^{n-2^l m-l}}{m},\qquad
A(n)=\sum_m G_m(n)=2^n H_2(n).
~~~

Negative exponents in this formula are essential. Take $A(0)=0$.
Then $A(n+1)=2A(n)+1/(n+1)$ and the remaining part of $2^nX$
is $\sum_{i=n+1}^U2^{n-i}/i$, positive and below $1/(n+1)$.
The full residual to $2^na$ is larger but still below $1/(n+1)$.
With multiplier $k$, reduce $kA(n)$ modulo one, add the corresponding
positive scaled residual, then subtract the floor of that sum, even
if the sum is exactly one. For large $n$ the crossing is at most one.
Nearest-integer distance changes by at most the residual regardless
of a crossing. Thus the true visits at $7/17$ also give
$\|kA(n)\|\ge4/17-3/(n+1)$ simultaneously. For adjacent starts,
$\|2^{n+1}a\|=1-2y_n$ when $y_n\ge7/17$, so this particular high
threshold actually forces the next distance down to at most $3/17$.

To see the obstruction to summing per-group clearances, at $n=34$
the actual groups $27,31$ have residues $20/27,8/31$. At 35 they
double modulo one. Each group clears $1/5$ at both starts, yet the
sum has distances $1/837,2/837$. A positive residual below $1/35$
cannot rescue this partial sum at threshold $1/8$, even if it wraps.
Other groups are still required to decide the full orbit at either start.

An explicit remaining inequality for $k=1$ is

~~~math
\liminf_{j\to\infty}\frac1M
\#\{1\le n<M:\ \|\sum_m G_m(n)\|\ge 3/16\}>0.
~~~

It suffices by the residual bounds and is necessary by the transition
criterion in §2, since all sufficiently late changes pass.
Neither the branch count nor the group recurrence provides this
density. Long individual branch runs are limited, but no bound on
their average length has been obtained.

## 4. One specified ternary digit

Independently, take $n\ge1$ and the least odd $v\ge2n+1$ (so $v=2n+1$).
Let $r=\{3^nH_3(v)\}$ and $\rho=3^{-n}$. Test

~~~math
\frac13+\rho<r<\frac23-\rho.
~~~

The omitted positive quantity is below
$3^{n-v}/(4(v+2))<\rho/12$, strictly smaller than either margin.
Every pass certifies digit 1 at place $n+1$. Under S the converse
holds eventually, because distance of $3^n a$ from any multiple
of $1/3$ exceeds $2\rho$ eventually by Theorem 1.2 with denominator
$3^{n+1}$ and excess $1/2$. Without S one may instead use
$\rho=3^{-6n}$, $v=7n+1$ rounded **up** to odd. The same error
comparison holds and §1's general $Q^{-6}$ bound gives clearance
$3^{-5n-6}>2\rho$ eventually. Neither version proves unboundedly
many passes. A binary change alone cannot imply the result. For
example $1/13=0.\overline{002}$ in base three never has trit 1,
while its nonconstant periodic binary expansion has positive change
density. This test uses one initialized residue, independent of the
open support hypotheses in [GF-587](../../../docs/results.md#gf-587).
