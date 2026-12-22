# What can the initialized heads of ln 2 detect?

**Original digits.** [The literal orbit argument](Literal.md) gives
$\gg\log N$ starts $n<N$ with $\|2^n\ln 2\|\ge106/257$ and
$\|3\cdot2^n\ln 2\|\ge61/257$ **together**. More generally it gives
a sequence of fixed thresholds. With the pinned smooth-denominator
input the count divided by $\log N$ tends to infinity and every
fixed proportional window contains unboundedly many hits as its start
tends to infinity. This also supplies common hits of both literal
heads. **Open** are the positive fraction required by LS-46, positive
lower bit frequencies and infinitely many ternary ones.

**Moving thresholds.** The [uniform waiting bound](Moving.md) also
gives at least a constant times log *N* / log log *N* simultaneous
visits by time *N* when the two thresholds approach the classical
Dubickas level θ and 3θ − 1 from below with respective errors
*N*⁻ᴬ and 3*N*⁻ᴬ for any fixed *A* > 0. This deduction uses no
smooth-denominator preprint. It does not give a visit at θ itself.

**Surrogates.** Sections 1–2 locate the transition in interval width,
give an exact integer test and a separate exclusion region. Section
3 shows how a single displacement can prescribe **any** first $M$
bits, keeping every intermediate reduced denominator on both grids.
It cannot keep suppressing all hits through the next scale without a
reset, subject to the stated external input. This separates matching
an observation from putting a prescribed rational inside both tail
intervals.

All new deductions are **Paper proof**. External dependencies are
identified where used. [Finite certificate](#4-replay-and-stop-rule)
checks examples only. Cross-model review is not independent human
peer review.

## 1. Reduced denominators and common divisors

Use the [interface](Interface.md). Explicitly, for $j\ge1$ take
$M=3^j$, $T=\lceil\log_2 3^M\rceil$, $J$ the first maximizer of
$i+v_2(i)$ for $1\le i\le T$, and $s_2=J,s_3=M$.
Here $v_p$ denotes prime valuation. Write

~~~math
f_q(i)=\frac{q-1}{iq^i},\qquad H_q(s)=\sum_{i=1,\,1+(q-1),\,\ldots,s} f_q(i)=P_q/Q_q
~~~

in lowest terms with $Q_q>0$. Start at zero and add each term in order.
The two series sum to $a=\ln 2$ by geometric integration at $1/2$
and odd-series integration at $1/3$. With $c_2=2,c_3=9/8$ the error is

~~~math
F_q(t)<e_q(t)=a-H_q(t)<c_q F_q(t),\qquad F_q(t)=f_q(t+q-1),
~~~

since the ratios are strictly below $q^{1-q}$.
All logarithms without base are natural. Set $L_s=\mathrm{lcm}(1,\ldots,s)$.
The prime number theorem used below is
$\log L_s=s+o(s)$, as in Mathlib v4.36.0
[WeakPNT, Nat.tendsto_log_lcmUpto_div_atTop](https://github.com/leanprover-community/mathlib4/blob/v4.36.0/Mathlib/NumberTheory/LSeries/WeakPNT.lean)
([local use](../../../NormalityChecker/DenominatorGrowth.lean#L171)).
Prime powers above the first contribute $O(\sqrt s\log s)$ by
charging at most $\log s$ to each prime up to $\sqrt s$.

The first-maximizer rule gives $T-\log_2 T\le J\le T$ and a unique
largest exponent through $J$. At $M$ the last ternary exponent is
also uniquely largest. Thus $v_q(Q_q)=s_q+v_q(s_q)$ at both starts,
with no requirement that $J=T$. For $s=s_q$,

~~~math
\log Q_q=(s+v_q(s))\log q+\log L_s+O(s^{2/3})
=(1+\log q)s+o(s).
~~~

Here and below the binary rate is inherited. Compare
[the single-row theorem and loss bound](../../../NormalityChecker/DenominatorGrowth.lean#L133),
[CC-40](../../phase15/nearby-taylor.md) and
[the general binary bands](../../../NormalityChecker/LogarithmBands.lean#L89).
We need simultaneous survival on the odd ternary grid too.

In fact for $p>\sqrt s$, $p>3$ prime and $v=\lfloor s/p\rfloor$,
reduction of $pH_q(s)$ modulo $p$ gives exactly $H_q(v)$ modulo $p$
(where the sum stops at the last grid index at most $v$).
Only multiples $lp$ remain, with $l$ odd when $q=3$.
Fermat gives $q^{lp}\equiv q^l\bmod p$ and $l<p$. In particular
for $p>\epsilon s$ only a fixed finite list of positive rational
sums occurs, so eventually every such prime through $s$ survives.
For a quantitative version, discard primes up to $s^{2/3}$ at total
log cost $O(s^{2/3})$ by the prime number theorem and the prime-power
bound. The remaining exceptions divide numerators of $H_q(v)$,
$1\le v\le s^{1/3}$. Each has log numerator $O(v)$ by clearing
$q^v L_v$ and using $0<H_q(v)<1$. Their summed cost is
$O(s^{2/3})$. The same clearing denominator bounds the non-$q$
part from above, proving the formula.

For arbitrary $0\le u_q\le v_q(Q_q)$ define
$D_q=Q_q/q^{u_q}$ and $G=\gcd(D_2,D_3)$. Uniformly,

~~~math
\log G=M+o(M).
~~~

Indeed the large primes through $M$ survive together except for
$O(M^{2/3})$ lost log mass, since $J/M\to\log_2 3$.
Away from 2 and 3 the gcd divides $L_M$ for large $j$, and the
2- and 3-parts are bounded by the opposite non-native lcms.
In fact $Q_3$ is odd.

## 2. Prescribing the endpoint separately on the two grids

Here $t=t_q\ge s=s_q$ is arbitrary on its grid. Restore exactly
$W=H_q(t)-H_q(s)$, replace $P=P_q$ by $B=P+q^u h$ with $h$ integral,
and retain the reduced denominator $Q=Q_q$. Protecting $u$ low
digits survives residue reduction because $q^u\mid Q$.
For a prescribed rational $d$, put $D=Q/q^u$, $F=F_q(t)$.
The exact open interval for $h$ is

~~~math
(L,H)=D\left(d-H_q(t)-c_q F,\ d-H_q(t)-F\right),
\qquad \Delta=(c_q-1)FD .
~~~

Indeed the restored head is $H_q(t)+h/D$. In addition require
$\gcd(P+q^u h,Q)=1$. The integers run from $\lfloor L\rfloor+1$
through $\lceil H\rceil-1$, possibly none. Equivalently for
$\Delta\le1$ take the nearest integer to $(L+H)/2$, breaking ties
either way, and demand distance **strictly** below $\Delta/2$ and
the gcd test. Neither endpoint is allowed. For fixed $d$ simultaneous
feasibility means passing both independent tests. This exact criterion
also works for varying $d$, including in the transition region.

For every $p\mid Q$ with $p\nmid q^u$, exclude one class of $h$
modulo $p$. Other primes impose nothing since $P$ is a unit there.
If there are $r$ exclusions the exact count differs from
$\Delta\prod_p(1-1/p)$ over those primes by at most $2^r$, by
inclusion-exclusion with at most one integer of rounding error per
intersection. Here $r=o(s)$ by splitting at $\sqrt s$ and using
$\log L_s=O(s)$. The product is at least $2^{-r}$.

Writing $w=u+t-s$ gives the exact scale

~~~math
\log\Delta=\log Q-(u+t+q-1)\log q-\log(t+q-1)
 +\log((c_q-1)(q-1)).
~~~

* If $w\log q\le(1-\epsilon)s$ for fixed $\epsilon>0$, then
  $t=O(s)$ and $\log\Delta=s-w\log q+o(s)$. The surviving count
  is $\exp(s-w\log q+o(s))$, uniformly even in the position.
* If $w\log q\ge(1+\epsilon)s$, then $\Delta$ is exponentially
  small. There is at most one candidate. This does **not** prove
  failure.
* With **External input K** below, $w\log q\ge(2+\epsilon)s$
  excludes every candidate eventually for fixed rational $d$.
  Failure on either grid suffices.

For the third claim, [Krisman, Hexagon 2612.00577v1, Theorem 1.1,
p. 2, (1.1)](https://hexagonmath.org/pdf/2612.00577v1#page=2)
gives, for $x=u'\log s'+v'$ with rational parameters,
$u'\ne0$, $s'>0$, $s'\ne1$, any fixed finite set of primes $S$
and any $\delta>0$,

~~~math
|x-m/N|>N^{-2-\delta}\prod_{p\in S}p^{v_p(N)}
~~~

for all large $N$ and all integers $m$, without reduction.
This unrefereed input is separate from [S in the literal proof](Literal.md).
The PDF checked against the [project pin](../../../docs/external-inputs.md#krisman-2026-ridout)
has SHA-256 `32ca15f27bbeca3a681b3a15ad76a6c177ddc1bd0f7b209878d9dd6a0fa78b1e`.
Use $x=d-a$, $N=D$, $S=\{q\}$. A pass implies

~~~math
|d-a-h/D|<(c_q-1)F.
~~~

The negative log of K's lower bound is
$2s+(s-u)\log q+\delta\log D+o(s)$, whereas the upper bound
has negative log at least $t\log q-O(1)$. Since $\log D=O(s)$
uniformly and $D$ grows exponentially, choosing $\delta$ sufficiently
small proves exclusion. One may also apply K to $a$ with denominator
$D\,\mathrm{den}(d)$, allowing even varying $d$ of subexponential
denominator. The extra negative log cost is $o(s)$. Without K the
general bound in [Literal §1](Literal.md) still excludes
$t\log q\ge6\log D+\epsilon s$ for fixed $d$ after clearing its
denominator. Arbitrary moving rationals can always be chosen inside
the literal intersection by density.

For the [LS-46 schedule](../../phase85/Recombination/README.md),
$R=M+2\lfloor M/24\rfloor$, $U=\lceil\log_2 3^R\rceil$,
$t_2=U,t_3=R$. The lengths satisfy $U-J=J/12+O(\log J)$,
$R-M=M/12+O(1)$. Thus even full binary protection works there.
The ternary wide side includes $u_3/M$ uniformly below
$1/\log3-1/12$ by any fixed margin. This extends the particular
$\lfloor s/12\rfloor$ choices in BA-337 for **both** $1,1/3$.
For those targets the LS-46 hit vectors at $(1,3)$ are respectively
$(0,0)$ and $(M,0)$ for large $j$, by the scaled tail errors.
Both targets violate initialization since $2/3<a<3/4$.
The asymptotic gap between coefficients 1 and 2 above remains open
for fixed targets. The width transition is not an exact asymptotic
existence threshold.

## 3. A common displacement and the cost of history

For any finite collection of cuts indexed by $i$ with literal reduced
data $(P_i,Q_i)$ and protected powers $b_i=q_i^{u_i}\mid Q_i$,
put $G_*=\gcd_i(Q_i/b_i)$. The exact recurrence on a grid adds the
same terms to either head, so the difference from the literal sum is
constant. Requiring the literal difference **between** grids as well
forces one displacement $\lambda$. All such displacements are exactly

~~~math
\lambda=m/G_*,\qquad
\gcd(P_i+(Q_i/G_*)m,Q_i)=1\quad\hbox{for every }i.
~~~

Indeed the protected changes require $\lambda Q_i/b_i$ integral,
which is equivalent to the grid by Bézout. The gcd tests then enforce
reduction. At each endpoint test further intersect the open intervals
$(d-H_q(t)-c_q F,d-H_q(t)-F)$ for $\lambda$. Multiply their intersection
by $G_*$ and use the strict integer bounds of §2, checking **all**
unit conditions. The same formula with separate gcds applies to
independent grid histories. Literal initialization forces zero.
Exact updates without initialization only force rational shifts.
If different fixed shifts on the two sides have overlapping tail
intervals at unbounded cuts, the shifts coincide by shrinking errors.
With boundedly many resets this applies after the last reset.

Already at one scale with the two starts, $G_*=G$ and the common
interval has length $O(3^{-M}/M)$ from the ternary side. Thus at most
one common candidate survives eventually, even at $u_2=u_3=0$.
K with $N=G$ and no prime factors credited excludes it for fixed $d$
if either $t_q\log q\ge(2+\epsilon)M$. This alone does not exclude
the common candidate for the LS-46 lengths. A fixed shift cannot put
a fixed rational $d$ inside such intervals infinitely often by
irrationality. More quantitatively, **even for independent shifts**
the ternary displacement at $M$ cannot persist to a successful fixed
target at $3M$, with K. Indeed the old denominator $D_3$ gives lower
bound $\exp(-(2+\log3+o(1)+O(\delta))M)$ on the distance to $d-a$
by §2 even with zero protection. The new target requires error
$O(3^{-3M})$, and $3\log3>2+\log3$.

### Exact observational threshold with both histories

**Paper proof.** Fix any $C>2$ and retain on each grid every admissible
cut from its start through $\lfloor CM\rfloor$. At **every** retained
cut keep its reduced denominator and every low numerator digit through
the full native valuation. Require literal updates, hence one common
shift preserving all cross differences and signed endpoint errors.
For each fixed $\epsilon>0$ and all sufficiently large $j$ the
following hold.

* Every binary word of length $L\le(1-\epsilon)M/\log2$ occurs as
  the first $L$ bits of the fractional part of some $a+\lambda$,
  and also of both translated LS-46 final heads for that shift.
* Universal prescription fails for $L\ge(1+\epsilon)M/\log2$,
  even for the translated endpoint alone.

To prove the lower bound choose $K_0=\lfloor\sqrt{\log M}\rfloor$,
and take the product $B$ of all primes in $(M/K_0,M]$. Its log is
$M+o(M)$. All these primes exceed 3 and $\sqrt{CM}$ eventually.
At any retained cut $i$ each occurs to depth one in the reduced
denominator by §1. Indeed $1\le\lfloor i/p\rfloor\le CK_0$ and the
positive short sums there have numerator at most $\exp(O_C(K_0))<p$.
Thus $\lambda=m/B$ preserves all native protections and cannot
introduce any new denominator prime. For each $p\mid B$ cancellation
is forbidden exactly at

~~~math
m\equiv -(B/p)\,p H_q(i)\pmod p.
~~~

There are $O_C(K_0)$ forbidden classes per prime across **all**
cuts, because the short residue changes only when a new multiple
enters. In any interval of $H$ consecutive integers the excluded
fraction is at most

~~~math
O_C\left(K_0\sum_{M/K_0<p\le M}1/p+K_0 M/H\right).
~~~

On dyadic subintervals the prime count through $x$ is $O(x/\log x)$
by the prime number theorem. The sum is therefore
$O((1+\log K_0)/\log M)$, so the fraction tends to zero for
exponentially large $H$. The middle half of the desired cylinder
gives $B2^{-L}/2+O(1)$ consecutive choices for $m$ after subtracting
$a$ and scaling. Both final tails are $o(2^{-L})$, so the same word
survives on both heads. For the upper bound, there are at most $G$
shifts modulo one at the starts, fewer than $2^L$. This proves the
two strict sides for **all words**, with no claim at equality or
about the impossibility of any particular word above the boundary.

In particular choose the translated endpoint inside
$(d-2^{-M}/64,d)$ for either $d=1,1/3$, again an exponentially
large selection interval. After multiplying by $k2^n$, $k=1,3$,
$n<M$, the perturbation is below $3/128$ plus a vanishing tail.
Thus even with this exact history the same extreme vectors
$(0,0),(M,0)$ occur. The corrected endpoint is $a+\lambda$,
**not** $d$. This does not solve the narrow-interval question.
Taking $C=6$ covers the next starts and final cuts too, while the
prescribed word concerns the first $M$ bits only.

### Resets and errors measured in numerator units

Call a seam hit a start passing both head tests at a given multiplier.
With K, a common shift valid at $M$ cannot give **zero** seam hits
at the next LS-46 scale even at just one $k\in\{1,3\}$. More generally
let the new displacements be $\lambda+E_q/Q'_q$ at the next initial
cuts of reduced denominators $Q'_q$, restoring subsequent terms
exactly. Here $E_q$ measures the numerator deviation from the
prediction obtained by exact addition and expression over $Q'_q$.
It can be rational if that prediction is off the new grid.
For every fixed $\gamma>0$, sufficiently late zero-hit outcomes require

~~~math
\max_q |E_q|/Q'_q > \exp(-(2+\gamma)M).
~~~

Indeed otherwise at each start the distance $\|k2^n(a+\lambda)\|$
is below $1/8$ plus the maximum scaled error. This error need not
stay small through $3M$.
Restrict to $0\le n<L=\lfloor(2+\beta)M/\log2\rfloor$ with
$0<\beta<\min(\gamma,3\log2-2)$. Now the scaled error tends
uniformly to zero, including the new literal tails. With no hit,
each true distance for the old translate is below $1/4$ on this
prefix. It doubles at each step. Hence $a$ is within $O(2^{-L})$
of a rational of denominator $kG$, contradicting K with empty set
and sufficiently small excess. This works for either fixed $k$ and
allows the missing head to vary with $n$. The initial restriction
$L<3M$ is essential to this proof.

Consequently bounded numerator errors on both grids
cannot maintain these zero-hit simulations. For a common new shift
the lower bound applies separately to each normalized error.
The same proof covers defects inside the restored blocks. If the
update to cut $i$ injects numerator error $e_i$ in units of the
literal reduced denominator $Q_i$, replace $E_q/Q'_q$ by
$E_q/Q'_q+\sum_i e_i/Q_i$ on that grid. In particular a budget
on the sum of absolute normalized errors suffices. All the new cuts
on the ternary side have index at least $3M$, and those on the binary
side at least $(3\log_2 3-o(1))M$. The non-native prime survival
proof in §1 works without a valuation maximum, so $\log Q_i\ge
i-o(i)$ there. Even $O(M)$ individual errors of size $\exp(o(M))$
in those numerator units fit the forbidden budget for small $\gamma$.

With exact recurrence except at resets, zero hits at every late scale
require a reset at every late step. One fresh choice per scale
suffices by the construction above (use each choice up to the next
starts before replacing). Boundedly many resets cannot suffice.
Even without K, after the last reset a fixed irrational translated
endpoint cannot have all distances below $1/4$ forever by doubling.
None of these conclusions gives a positive fraction of seam hits.

### Nearest comparisons

[GF-55 §1.2](../../phase26/classical-constants-and-nonlinear-boundaries.md#12-geometric-resets-up-to-the-information-ratio)
already sieves primes over a block of scaled Taylor states.
[GF-491 §6](../../phase54/w1-log-paired-opus.md#6-theorem-a-anchored-pairs-exclude-the-universal-steering-countermodel)
uses the common gcd with **additional** anchored residues and a
different partner. [GF-545 §3](../../phase63/w1-b1-ln2-heads-sol.md#3-the-absolute-head-and-an-exact-obstruction-for-residue-only-use)
freezes shifted packets preserving projected signed congruences and
valuations, while [BA-294](../../../docs/barriers.md#ba-294)
keeps reduced scaled denominators with a fixed sparse series.
Here a moving rational shift preserves both unscaled histories,
including every intermediate reduced denominator, with an exact
universal word-length rate and a next-scale cost. We do not preserve
anchored residues at the non-native primes. K is applied to the
**fixed** $a$ after clearing the moving denominator. Applying a
fixed-translate threshold separately to each moving origin would
give no uniform estimate.

## 4. Replay and stop rule

[checker.py](checker.py) uses integer and rational arithmetic.
[Expected output](expected_output.txt) separates feasibility,
history and the literal tests.

* At the starts for $M=27$, try all protected powers and all admissible
  ends through three times the start on both targets. Among cases
  with $\Delta\le1$, the binary side has 70 passes and 5,096 misses,
  the ternary side 10 and 1,632. A separate enumeration checks the
  nearest-integer test, and artificial exact endpoints must fail.
  Wider examples at cuts 8 and 21 compare inclusion-exclusion with
  direct enumeration, including the case of zero protected digits.
* At $M=81,243$ check the initialized lcm sums and both extreme
  replacement vectors. The literal counts at $1,3$ reproduce LS-46.
  The strong-hit column counts enclosures certified by the lower
  endpoint minus the interval width after scaling. These are finite
  lower bounds only. Dropping the last binary term or doubling the
  last ternary term with the original tail bounds breaks overlap.
* At $M=243$ the checker computes the full protected gcd across 1,683
  cuts through $6M$, sieves, and prints each exact shift. Both
  reproduce the predicted extreme vectors while no common shift
  places the corresponding exact rational in both intervals. The
  next two counts use the same shift at $M=729$. This tests the
  distinction between word prescription and endpoint prescription.
* The return checks test the rescaling algebra. The ternary line
  gives the first simultaneous pass and miss of the two margins
  in [Literal §4](Literal.md), with the digits checked by the binary
  series independently. The checker also tests the constant row,
  the two-group cancellation and the floor at a wrap.

Replay from this directory with Bash.

~~~sh
set -euo pipefail
python3 -I -B checker.py | cmp - expected_output.txt
python3 -I -B -O checker.py | cmp - expected_output.txt
~~~

**Stop** trying to derive the initialized count from relaxed heads
that admit the two simulations. Resume the original problem with
an estimate controlling the initialized sum across groups, for example
the positive liminf in [Literal §3](Literal.md), or unboundedly many
strict interior passes in §4 for the separate ternary goal. No claim
of normality, nonnormality, strict upper discrepancy, or benchmark
status change follows.
