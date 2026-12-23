# The stabilization recurrence and its congruences

**Paper proof.** For the natural reciprocal-prime sum in any fixed
integer base, unbounded two-class minima along a subsequence are
equivalent to irrationality. For an eventual finite minimum *q* the
numerators satisfy an exact integer carry. The resulting congruences
are consequences of a single rational value for the initialized sum.
The local congruences below leave open whether the genuine minima
stabilize.

## The true grid and the overlap

Use the notation of [the certificate note](README.md). Let *Vₖ* be the
partial sum of all slots before class *k*. Define

~~~math
C_k=D_k b^{s_k},\qquad I_k=C_k V_k,\qquad
P_k=D_{k+1}/D_k,\qquad R_k=P_k W_k .
~~~

We have *Cₖ₊₁* = *RₖCₖ*. The integer *Iₖ* can be verified slot by
slot. Each earlier head *b*<sup>*ℓ*−1</sup>/*p* gets a combined
power of *b* with exponent at least 2*ℓ* − 1 after multiplying by
*b*<sup>*sₖ*</sup>. This clears *p* if *p* divides *b*, and *Dₖ*
clears the other primes. For each *p* dividing *Dₖ*, exactly one
summand of *Iₖ* is nonzero modulo *p*. It contains the factor
*Dₖ*/*p* and a power of the unit *b*, so *Iₖ* is a unit modulo *p*.
In particular the exact denominator of *b*<sup>*sₖ*</sup>*Vₖ*
is *Dₖ*. The carry from the next complete class is

~~~math
M_k=R_kD_kF_k=I_{k+1}-R_k I_k .
~~~

It is integral by the same slot check, also when the class is empty
or contains a base-dividing prime. At all cuts in question
*CₖUᵦ* ∈ *Iₖ* + *Jₖ*. Choose reduced *aₖ/qₖ* ∈ *Jₖ*, with
*qₖ* = *Qₖ*. Write *yₖ* = *Iₖ* + *aₖ/qₖ*. For *k* ≥ 2, both
*Rₖyₖ* and *yₖ₊₁* lie in the common open interval

~~~math
I_{k+1}+D_{k+1}\big(F_{k+1}+W_{k+1}^{-1}(1/b,1)\big).
~~~

Multiplying *Jₖ* by *Rₖ* absorbs *Mₖ* and maps it precisely to that
interval after the shift. For the second candidate, the normalized
sum of the next complete class plus an arbitrary final value in
(1/*b*, 1) still lies in (1/*b*, 1) by the same telescoping bound.
This argument permits any substitute terminal value strictly within
the prescribed open interval. The claimed width is
*wₖ₊₁* = (1 − 1/*b*)*Dₖ₊₁*/*Wₖ₊₁*.

The difference of the candidates is strictly less than *wₖ₊₁*
in absolute value. If they are distinct, the difference is at least
gcd(*Rₖ,qₖ*)/(*qₖqₖ₊₁*), by clearing denominators. Consequently if
*QₖQₖ₊₁wₖ₊₁* ≤ 1 eventually, the ratio *yₖ/Cₖ* is a single rational
for all sufficiently large *k*. Its distance from *Uᵦ* is strictly
less than (1 − 1/*b*)*b*<sup>−*sₖ₊₂*</sup>, which tends to zero.
If *Uᵦ* is irrational, *QₖQₖ₊₁wₖ₊₁* > 1 infinitely often.

For completeness, *wₖ* tends to zero even in base 2. With *B* = *bᵏ*
the classical prime number theorem in the form
θ(*x*) = *x* + O(*x*/log³ *x*) gives
log *Dₖ* = *B/b* + O<sub>*b*</sub>(*B*/log³ *B*).
Integrate log *B*/log *t* against *dθ(t)* on [*B/b*, *B*] to get
log *Wₖ* = log *B* times the integral of 1/log *t* plus an error
O<sub>*b*</sub>(*B*/log³ *B*). After setting *t* = *Bu*, expand the
integrand log *B*/log(*Bu*) as 1 − log *u*/log *B* with uniform
error O<sub>*b*</sub>(1/log² *B*). This gives

~~~math
\log(W_k/D_k)=(1-2/b)B+\left(1-\frac{1+\log b}{b}\right)
\frac{B}{\log B}+O_b(B/\log^2 B).
~~~

The coefficient of *B*/log *B* is the positive integral of −log *u*
from 1/*b* to 1. This is the sole external analytic input to the
overlap argument here. The prime number theorem estimate is weaker
than the explicit bounds in the indicated reference. [Phase 87
scale proof](../../phase87/Natural/Arcs.md#5-an-all-period-dichotomy-from-two-consecutive-classes)
 · [Johnston and Yang, Corollary 1.2 and Table 1](https://arxiv.org/pdf/2204.01980#page=2).

If *Uᵦ* is rational, let *d* be the coprime-to-*b* part of its
denominator in lowest terms. Eventually the base power clears the
base-supported part and *Dₖ* removes exactly one copy of each prime
in *d*. Hence *CₖUᵦ* − *Iₖ* has reduced denominator
*f* = *d*/rad(*d*), with rad(1) = 1. Since
|*Jₖ*| = *wₖ*/*Wₖ₊₁* → 0, eventually no different fraction of
denominator at most *f* can coexist with it. Thus *Qₖ* = *f*
eventually. The converse follows from the overlap proof since an
eventual bound on *Qₖ* suffices. Equivalently, failure of every
eventual constant value suffices for irrationality, including two
different minima recurring arbitrarily late. The older triple
route needs violations at arbitrarily large lengths divisible by
each proposed period. The pair route has no such requirement.

## What a fixed minimum forces

Suppose *Qₖ* = *q* eventually. For large *k*, the unique surviving
numerator *aₖ* is determined by the open interval, whose width is
below 1/*q*. The overlap forces equality and therefore

~~~math
a_{k+1}=R_k a_k-q M_k,qquad
qI_{k+1}+a_{k+1}=R_k(qI_k+a_k).
~~~

The carry is essential even when *q* = 1. Equivalently it is
*RₖDₖFₖ* in the unshifted class description. The representation
*aₖ₊₁/q* is reduced, so gcd(*Rₖ,q*) = 1 for every such compatible
step. This also holds automatically once every prime dividing
*q* lies in *Dₖ*: those primes are off the base since *q* equals
*d*/rad(*d*), and no later *Pₖ* contains an earlier prime.

Conversely, any sequence of reduced *aₖ/q* in *Jₖ* obeying this
carry from a fixed cut onward makes (*qIₖ* + *aₖ*)/(*qCₖ*)
constant. The interval widths after dividing by *Cₖ* show that
this constant is *Uᵦ*. The reduced denominator of *CₖUᵦ* − *Iₖ*
is then *q*, so *Qₖ* eventually equals *q*.

Here are the exact congruences available from the carry.

- At each new off-base prime *p* in *Pₖ*, the contribution of the
  slot with denominator *p* is a unit in *Mₖ* modulo *p*. Every
  other slot contribution vanishes modulo *p*. Accordingly
  *aₖ₊₁* ≡ −*qMₖ* modulo *p*, a unit on a compatible step.
  But *qIₖ₊₁* + *aₖ₊₁* ≡ 0 modulo *p*. The new factor in the
  clock cancels when the same rational is put in lowest terms.
- For a nonempty sufficiently late class the highest power of *b*
  dividing *Mₖ* is exactly *b*<sup>2*k*−1</sup>. The last slot
  contributes *b*<sup>2*k*−1</sup>(*Dₖ₊₁*/*p*) with unit
  coefficient modulo *b*, and all earlier slots carry at least
  another factor *Bₖ*. The full congruence modulo *Wₖ* is
  *aₖ₊₁* ≡ −*qMₖ*. For each prime of the base the corresponding
  exact valuation of this carry follows from the same unit.
- If *pᵉ* exactly divides *q*, with *e* ≥ 1, then the recurring
  local constraint is *aₖ₊₁* ≡ *Rₖaₖ* modulo *pᵉ*. The lifted
  relation modulo *p*<sup>*e*+1</sup> applies to *qIₖ* + *aₖ*,
  with the same multiplier *Rₖ*. These numerators stay units at
  *p*. The extra power in the lifted modulus comes from the one
  copy of *p* in *Cₖ*, so the reduced rational denominator has
  exactly *e* + 1 copies of *p*. The recurrence prescribes the
  lift through the actual carry. A phase test retaining only
  *aₖ* modulo *pᵉ* does not determine that lift.

More explicitly, start at any sufficiently late fixed cut *K* and
write *A* = *qI*<sub>*K*</sub> + *a*<sub>*K*</sub>. The off-base part of the
resulting rational denominator is the product of *q rad(q)* and
the primes *p* dividing *D*<sub>*K*</sub> for which *p* divides
neither *q* nor *A*. This is just reduction of *A*/(*qCₖ*) at
that cut. Earlier off-base primes are units in every subsequent
*Rₖ*, so their cancellation status persists. Every newly
introduced prime automatically cancels. These relations supply
finite tests on the surviving numerators. Their validity alone
follows directly from propagation of a single rational and gives
no infinite obstruction at the true initialized history.

## Control cases and the first unresolved estimate

With a freely chosen incoming phase, one can use any allowed
terminal completion of the retained heads and cancel it with the
incoming phase, even to give an integer shifted value. This
explains why travel around the circle with arbitrary incoming
phase is insufficient. A grid artificially allowed to vary at
each cut instead has the gcd condition in the certificate note.
For example, the binary length-3 survivor passes some incoming
grid point and fails *Iₖ*. Binary length 4 already fails the
gcd condition at its minimum. If an artificial grid history is
required to obey the carry from some fixed cut, its difference from
the genuine history scales by *Rₖ* each step. The resulting
unshifted series differs by a fixed rational multiple of 1/*Cₖ*
at that initial cut, so that modification preserves rationality or
irrationality. Merely changing the initial rational prefix cannot
provide a model of the opposite eventual behavior.

The checker also reverses the decimal classes 2 and 3, retaining
the earlier history, and computes the different minimum. For a
positive recurrence test, it chooses a rational completion with
denominator a power of 7 strictly inside the initialized decimal
interval at length 3. Nesting puts it inside the length-2
interval. Multiplying by *Cₖ* and subtracting *Iₖ* uses both
genuine clocks and both genuine prefixes. The test checks the
fixed reduced denominator, exact carry, new-prime cancellations
and repeated-power congruences. Adding one to the carry fails
the same equality. The chosen rational is a compatible completion
of a finite block with a free continuation. There is no claim
that its denominator is the minimum or that it equals *Uᵦ*.

**Open.** To reopen this strategy, give an estimate at genuine
cuts which, for every denominator cap *H* and cutoff *K*, excludes
all compatible survivors below the cap on an adjacent pair with
*k* ≥ *K*. Single-cut exclusions of every denominator at most *H*
for such *k* would also suffice. A concrete discriminating target for the
recurrence route is to force two adjacent intervals to lack
candidates with denominator at most *H* satisfying the exact
carry. Under an eventual bound the overlap would force the carry
on every sufficiently late adjacent pair, so failures arbitrarily
late for every *H* would suffice. The finite recurrence, order
controls and growing decimal bit lengths do not provide such an
estimate. Cross-model review is not independent human peer review.
