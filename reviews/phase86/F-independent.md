# Phase 86 F: independent blind derivation of the LS-46 control capacity

**Base commit.** `17e083832c2c20e5dfa7fa2a28b810eeb9a65f41` (verified as the checked-out `HEAD`, clean tree).
**Blind conditions.** I read `AGENTS.md`, [notes/phase85/Recombination](../../notes/phase85/Recombination/README.md)
(README, checker, expected output), [notes/phase84/Logarithm](../../notes/phase84/Logarithm/README.md)
(README, checker, inputs, expected output), [Phase 63 B1](../../notes/phase63/w1-b1-ln2-heads-sol.md), and the
registered statements of LS-41, LS-46, GF-545, BA-160, BA-294, BA-334 and BA-337. I did not open the Phase 86
dispatch or any other Phase 86 file. I saw only the subject line of commit `17e08383` in `git log`. The directory
`reviews/phase86` did not exist when I listed `reviews/`.
**Reviewer.** I am a single model (Claude Opus 5.5) and wrote this review alone. It is a cross-model review,
not an independent human peer review.

## 0. Verdict

The question is how many low base-*q* numerator digits and how long a restored block the LS-46 controls can keep
at the exact cuts *J* and *M*, for the targets 1 and 1/3. The two kinds of preserved data draw on **one** budget,
counted in base-*q* digits, and that budget can be computed exactly.

1. **Capacity identity (Paper proof).** On side *q*, the controls with *λ* protected digits and block end *t* are
   the multiples of *q*<sup>*λ*</sup>, subject to one coprimality condition, in a single open interval. That
   interval has length *Λ*<sub>*t*</sub>. Its logarithm is exactly
   log<sub>*q*</sub>*Λ*<sub>*t*</sub> = *C*<sub>*q*</sub>(*s*) − (*t* − *s*) − log<sub>*q*</sub>(*κ*<sub>*q*</sub>(*t*)/*κ*<sub>*q*</sub>(*s*)).
   The capacity *C*<sub>*q*</sub>(*s*) is log<sub>*q*</sub> of the prime-to-*q* part *Q*′ of the reduced
   denominator, plus *v*<sub>*q*</sub>(*s*), minus a logarithmic term (§3). The feasible set shrinks in both *λ* and
   *t* (§2).
2. **The denominator, exactly (Paper proof, initialized).** Take a prime *p* in (√*s*, *s*] with *p* ≠ *q*. Then
   *p* divides *Q* exactly when *p* does not divide the numerator of *H*<sub>*q*</sub>(⌊*s*/*p*⌋), and then
   *p* ∥ *Q*. Hence log *Q*′ = *θ*(*s*) + *O*(*s*<sup>2/3</sup>) (§4).
3. **Sharp counting threshold (Paper proof, with the prime number theorem fixing the constants).** Fix *ε* > 0.
   For every large *j* and both targets:
   - if *λ* + (*t* − *s*) ≤ (1/ln *q* − *ε*)*s*, there are at least *q*<sup>*εs*/2</sup> controls;
   - if *λ* + (*t* − *s*) ≥ (1/ln *q* + *ε*)*s*, there is at most one, and it exists only if a specific digit
     window of the real number *Q*·ln 2 is constant (§5–6).

   So the capacity is about 0.9102*M* ternary digits and 1.4427*J* binary digits. LS-46 uses about *s*/6
   (⌊*s*/12⌋ digits plus a block of about *s*/12). The prior Chebyshev argument could prove a capacity of only
   0.2103*M* and *J*/3.
4. **Targets 1 and 1/3 are interchangeable (Paper proof).** On the ternary side, *B* ↦ *B* − 2*Q*/3 is a bijection
   from the controls for 1 onto those for 1/3 whenever *λ* ≤ *M* + *j* − 1. On the binary side the same holds when
   *λ* ≤ *v*<sub>2</sub>(*Q*) + 1. Within that range the target 1/3 adds no constraint beyond the target 1, although
   their hit counts differ completely (§2).
5. **Exact frontiers at *j* = 3,…,7 (Finite certificate).** The largest *λ* at each *t* lies within
   [−6.64, +7.97] digits of log<sub>*q*</sub>*Λ*<sub>*t*</sub>. Two examples at *j* = 7, *M* = 2187:
   - with the LS-46 blocks restored, 1776 ternary digits and 4638 raw binary digits survive, against
     ⌊*s*/12⌋ = 182 and 288;
   - the longest synchronized block that keeps ⌊*s*/12⌋ digits on both sides has *R* − *M* = 1778, against
     LS-46's 182 (§7).
6. **Residual exclusions (Paper proof, with Marcovecchio's irrationality measure as External input).**
   - Past the frontier the exclusion is exact at every tested *j*.
   - At *M* = 9 the ternary side has no control at all.
   - For large *s* nothing exists once *t* ≥ *μ*·log<sub>*q*</sub>(*Q*/*q*<sup>*λ*</sup>) + *O*(1), with
     *μ* = 3.5746.

   Between the capacity and that line lies a band of isolated coincidences that this review cannot decide (§6).
7. **Multi-scale history (Paper proof plus External input, and a Finite certificate).** Call substitutes at scales
   *j* < *j*′ consistent when the substitute at *j*′ is the initialized update of the one at *j* through the literal
   terms. For large *j*, no such pair exists with *j*′ ≥ *j* + 2. The pair *j* → *j* + 1 is excluded exactly for
   *j* = 3,…,7. For large *j* it stays open, and no irrationality exponent, even the optimal value 2, can decide it
   (§8).
8. **Literal digit test, kept separate (Paper proof and Finite certificate).** The first binary digit of ln 2
   rejects every 1/3-control and the second rejects every 1-control. The two-head overlap test rejects neither. The
   finite measurements in §9 reproduce LS-41's counts.

**No new frequency bound, normality, nonnormality or benchmark change follows.** Every surrogate statement here
concerns replacements that break the initialized numerator identities. BC-09 is unchanged.

## 1. Definitions

The two sides are *q* ∈ {2, 3}, and *a* = ln 2.

- **Indices and terms.** The index set *I*<sub>*q*</sub> is {*i* ≥ 1 : *i* ≡ 1 mod (*q* − 1)}: every *i* for
  *q* = 2 and the odd *i* for *q* = 3. The terms are *f*<sub>*q*</sub>(*i*) = (*q* − 1)/(*i q*<sup>*i*</sup>).
- **Heads.** *H*<sub>*q*</sub>(*n*) = Σ<sub>*i*∈*I*<sub>*q*</sub>, *i*≤*n*</sub> *f*<sub>*q*</sub>(*i*). Both
  series sum to *a*.
- **Tail corridor.** The step *q* − 1 moves one index to the next. The ratio
  *f*<sub>*q*</sub>(*i*+*q*−1)/*f*<sub>*q*</sub>(*i*) is strictly less than *q*<sup>−(*q*−1)</sup>, that is below
  1/2 or below 1/9. So for *n* ∈ *I*<sub>*q*</sub> the error *e*<sub>*q*</sub>(*n*) = *a* − *H*<sub>*q*</sub>(*n*)
  satisfies *f*<sub>*q*</sub>(*n*+*q*−1) < *e*<sub>*q*</sub>(*n*) < *c*<sub>*q*</sub> *f*<sub>*q*</sub>(*n*+*q*−1),
  with *c*<sub>2</sub> = 2 and *c*<sub>3</sub> = 9/8.
- **Cuts.** These are exactly as in LS-46: *M* = 3<sup>*j*</sup>, *T* = ⌈log<sub>2</sub> 3<sup>*M*</sup>⌉, *J* the
  first maximizer of *i* + *v*<sub>2</sub>(*i*) on [1, *T*], *R* = *M* + 2⌊*M*/24⌋ and
  *U* = ⌈log<sub>2</sub> 3<sup>*R*</sup>⌉. The initial cut is *s* = *s*<sub>*q*</sub>, with *s*<sub>2</sub> = *J*
  and *s*<sub>3</sub> = *M*.
- **Initial head.** *P*/*Q* = *H*<sub>*q*</sub>(*s*) in lowest terms, with *Q* > 0. The prime-to-*q* part is
  *Q*′ = *Q*/*q*<sup>*v*<sub>*q*</sub>(*Q*)</sup>.

**Control.** Fix a target *d*, an integer *λ* ≥ 0 and a block end *t* ∈ *I*<sub>*q*</sub> with *t* ≥ *s*. A
*control* is an integer *B* with three properties:

~~~math
\gcd(B,Q)=1,\qquad B\equiv P \pmod{q^{\lambda}},\qquad
f_q(t+q-1) < d-\frac{B}{Q}-\bigl(H_q(t)-H_q(s)\bigr) < c_q\,f_q(t+q-1).
~~~

Write 𝒜<sub>*q*</sub>(*d*; *λ*, *t*) for the set of controls. LS-46 is the case *λ* = ⌊*s*/12⌋, *t* = *U* or *R*.
Here *B* and *P* are both positive. The congruence therefore says that the lowest *λ* base-*q* digits of *B* equal
those of *P*.

**Raw congruence and congruence modulo *Q*.** The congruence passes to the residues of *k*2<sup>*n*</sup>*B* modulo
*Q* only when *λ* ≤ *v*<sub>*q*</sub>(*Q*). I report raw *λ* throughout and flag the binary cases where *λ* exceeds
*v*<sub>2</sub>(*Q*).

**Notation.** These quantities appear throughout:

- the open interval *V*<sub>*t*</sub> = (*H*<sub>*q*</sub>(*t*) + *f*<sub>*q*</sub>(*t*+*q*−1), *H*<sub>*q*</sub>(*t*) + *c*<sub>*q*</sub>*f*<sub>*q*</sub>(*t*+*q*−1)), which contains *a*;
- its scaled length *Λ*<sub>*t*</sub> = (*c*<sub>*q*</sub> − 1)*Q f*<sub>*q*</sub>(*t*+*q*−1);
- the logarithmic factor *κ*<sub>3</sub>(*t*) = 36(*t* + 2) or *κ*<sub>2</sub>(*t*) = 2(*t* + 1);
- the count *r* of primes *p* ≠ *q* dividing *Q*.

Primes *p* always run over primes, *θ* is the Chebyshev function and *v*<sub>*p*</sub> is the *p*-adic valuation.

## 2. Reformulation and nesting (Paper proof, surrogate)

**Lemma 2.1 (strict nesting).** If *t* < *t*′ are both in *I*<sub>*q*</sub>, then *V*<sub>*t*′</sub> ⊂ *V*<sub>*t*</sub>.

*Proof.* It suffices to take *t*′ = *t* + *q* − 1. The left endpoint increases by
*f*<sub>*q*</sub>(*t*′+*q*−1) > 0. The right endpoint changes by
*f*<sub>*q*</sub>(*t*+*q*−1) + *c f*<sub>*q*</sub>(*t*′+*q*−1) − *c f*<sub>*q*</sub>(*t*+*q*−1). This is negative,
because *c*·*ρ* < *c* − 1 for the ratio *ρ* < *q*<sup>−(*q*−1)</sup>. Binary: 2·*ρ* < 1. Ternary: (9/8)*ρ* < 1/8.
Both inequalities are strict. ∎

**Proposition 2.2 (one interval).** Put *Δ* = *B* − *P*. Then *B* lies in 𝒜<sub>*q*</sub>(*d*; *λ*, *t*) if and only
if three conditions hold:

- *Δ* is a multiple of *q*<sup>*λ*</sup>;
- *Δ* lies in the open interval *I*<sub>*t*</sub>(*d*) = *Q*(*d* − *V*<sub>*t*</sub>), which has length *Λ*<sub>*t*</sub> and contains *Q*(*d* − *a*);
- gcd(*P* + *Δ*, *Q*) = 1.

Consequently 𝒜<sub>*q*</sub>(*d*; *λ*′, *t*′) ⊂ 𝒜<sub>*q*</sub>(*d*; *λ*, *t*) whenever *λ*′ ≥ *λ* and *t*′ ≥ *t*.

*Proof.* Since *H*<sub>*q*</sub>(*s*) = *P*/*Q*, the middle term of the corridor equals *y* − *H*<sub>*q*</sub>(*t*), where
*y* = *d* − *Δ*/*Q*. So the corridor says exactly that *y* lies in *V*<sub>*t*</sub>. The inclusion of sets follows
from Lemma 2.1 and from the fact that a congruence modulo *q*<sup>*λ*′</sup> implies the one modulo
*q*<sup>*λ*</sup>. ∎

So the frontier *λ*\*(*t*) = max{*λ* : 𝒜 ≠ ∅} does not increase with *t*. Once a block length fails, every longer
block fails too. A **restored block is a narrower corridor and nothing more.** Block length and protected digits
are measured in the same currency.

**Proposition 2.3 (the targets are interchangeable).** Suppose 3 divides *Q* and *q*<sup>*λ*</sup> divides 2*Q*/3.
On the binary side also suppose 9 divides *Q*. Then *B* ↦ *B* − 2*Q*/3 is a bijection from
𝒜<sub>*q*</sub>(1; *λ*, *t*) onto 𝒜<sub>*q*</sub>(1/3; *λ*, *t*).

*Proof.* The quantity *d* − *B*/*Q* is unchanged, so the corridor is preserved. The congruence is preserved by the
divisibility hypothesis. For a prime *p* ≠ 3 dividing *Q*, *p* also divides 2*Q*/3. At *p* = 3,
*v*<sub>3</sub>(2*Q*/3) ≥ 1. So gcd(*B* − 2*Q*/3, *Q*) = gcd(*B*, *Q*). ∎

The hypotheses hold in the following cases:

- Ternary side: *v*<sub>3</sub>(*Q*) = *M* + *j*, so the bijection covers *λ* ≤ *M* + *j* − 1.
- Binary side: let *e* = ⌊log<sub>3</sub> *J*⌋. The indices with *v*<sub>3</sub>(*i*) = *e* are *i* = 3<sup>*e*</sup>*u*
  with *u* ∈ {1, 2}. Modulo 3 their scaled contributions are −1 and 2 ≡ −1, with sum −1 or 1. Neither sum is 0, so
  *v*<sub>3</sub>(*Q*<sub>2</sub>) = *e*. Hence 9 divides *Q*<sub>2</sub> once *J* ≥ 9, and the bijection covers
  *λ* ≤ *v*<sub>2</sub>(*Q*) + 1.

This explains why the ternary tables in §7 agree exactly for the two targets. The binary tables differ only where
*λ* exceeds *v*<sub>2</sub>(*Q*) + 1.

**Consequences of a control (Paper proof).** Every control with *t* ≥ *s* has head value
*X̃* = *B*/*Q* + *H*<sub>*q*</sub>(*t*) − *H*<sub>*q*</sub>(*s*), and *X̃* lies within
*c f*<sub>*q*</sub>(*s*+*q*−1) of *d*. For *k* ∈ {1, 3} and *n* < *M*, the bound
3·2<sup>*M*−1</sup>·*c f*<sub>*q*</sub>(*s*+*q*−1) < 1/8 holds at every *j* ≥ 3. So **every** control in the whole
feasible range has the LS-46 hit pattern:

- *d* = 1: no hits at *k* = 1 or 3;
- *d* = 1/3: a hit at every start for *k* = 1 and none for *k* = 3.

BA-337 therefore holds on the entire capacity region found below, not only at ⌊*s*/12⌋.

## 3. Counting (Paper proof, surrogate)

**Theorem 3.1.** For *λ* ≥ 1, set *Y* = *Λ*<sub>*t*</sub>/*q*<sup>*λ*</sup>. Then

~~~math
\frac{Y}{r+1}-2^{r}\ \le\ \#\mathcal A_q(d;\lambda,t)\ \le\ Y+1 .
~~~

*Proof.* Write *Δ* = *q*<sup>*λ*</sup>*h*. The admissible *h* form an open interval of length *Y*.

- *Upper bound.* An open interval of length *Y* contains at most *Y* + 1 integers.
- *Lower bound, the condition.* The congruence makes *P* + *Δ* ≡ *P* modulo *q*, and *P* is not divisible by *q*.
  For each of the *r* other primes *p* dividing *Q*, the condition *P* + *q*<sup>*λ*</sup>*h* ≢ 0 mod *p* removes
  exactly one class of *h*, because *q* is invertible modulo *p*.
- *Lower bound, the count.* By the Chinese remainder theorem, each set *S* of these primes defines one class modulo
  their product. Its count in the interval is *Y*/∏<sub>*S*</sub>*p* + *ϑ*<sub>*S*</sub> with
  |*ϑ*<sub>*S*</sub>| ≤ 1. Inclusion–exclusion gives at least *Y*∏(1 − 1/*p*) − 2<sup>*r*</sup>. The *k*-th smallest
  of the primes is at least *k* + 1, so the product is at least
  ∏<sub>*k*≤*r*</sub>(1 − 1/(*k*+1)) = 1/(*r* + 1). ∎

The loss log<sub>*q*</sub>((*r*+1)2<sup>*r*</sup>) is *O*(*s*/log *s*) digits, since *r* ≤ *π*(*s*). Iwaniec's
bound for the Jacobsthal function would reduce this to *O*(log *s*). Iwaniec is not needed for anything stated
here. The data in §7 show a loss of at most 6.64 digits.

**Capacity identity (exact).** By LS-41 and LS-46, *v*<sub>*q*</sub>(*Q*) = *s* + *v*<sub>*q*</sub>(*s*) at these
cuts, and I recomputed this at every tested *j*. Hence

~~~math
\log_q\Lambda_t=C_q(s)-(t-s)-\log_q\frac{\kappa_q(t)}{\kappa_q(s)},\qquad
C_q(s)=\log_q Q'+v_q(s)-\log_q\kappa_q(s).
~~~

In words: **the controls can absorb as many base-*q* digits as the prime-to-*q* part of the true denominator
provides, plus *v*<sub>*q*</sub>(*s*), minus a logarithmic term.** That total can be spent on protected numerator
digits, on restored block length, or on any mixture of the two.

## 4. The reduced denominator of the literal head (Paper proof, initialized)

**Theorem 4.1.** Let *s* > 9, and let *p* be a prime in (√*s*, *s*] with *p* ≠ *q*. Put *x* = ⌊*s*/*p*⌋. Then
*v*<sub>*p*</sub>(*Q*) ∈ {0, 1}, and

~~~math
p \mid Q\iff p\nmid \operatorname{num} H_q(x).
~~~

Every prime *p* ≤ √*s* satisfies *v*<sub>*p*</sub>(*Q*) ≤ ⌊log<sub>*p*</sub> *s*⌋.

*Proof.* The indices *i* ≤ *s* in *I*<sub>*q*</sub> with *p* | *i* are *i* = *pu* with *u* ≤ *x* < *p*. For *q* = 3,
the index *i* is odd exactly when *u* is odd. So *v*<sub>*p*</sub>(*i*) = 1. Every other term is *p*-integral. The
*p*-singular part is *p*<sup>−1</sup>*G* with *G* = Σ<sub>*u*</sub>(*q* − 1)/(*u q*<sup>*pu*</sup>). Here *G* is
*p*-integral, and *G* ≡ *H*<sub>*q*</sub>(*x*) mod *p* because *q*<sup>*p*</sup> ≡ *q*. The denominator of
*H*<sub>*q*</sub>(*x*) is prime to *p*. ∎

Two cases are immediate:

- *x* = 1: the numerator of *H*<sub>*q*</sub>(1) is *q* − 1 ∈ {1, 2}. So every prime in (*s*/2, *s*] divides *Q*.
- For *q* = 3 and *x* = 2: *H*<sub>3</sub>(2) = 2/3, so every prime in (*M*/3, *M*] divides *Q*.

These recover the prime ranges used by LS-46 and LS-41. They are the first two cases of the criterion.

**Corollary 4.2.** log *Q*′ = *θ*(*s*) + *O*(*s*<sup>2/3</sup>).

*Proof.* Let *E*(*s*) be the set of exceptional primes, those in (√*s*, *s*] that divide
num *H*<sub>*q*</sub>(⌊*s*/*p*⌋).

- *Size of the numerators.* For *x* ≥ 1, 1 ≤ num *H*<sub>*q*</sub>(*x*) ≤ *q*<sup>*x*</sup> lcm(1,…,*x*), since
  *H*<sub>*q*</sub>(*x*) < 1. So its logarithm is at most *Kx* by Chebyshev.
- *Small x.* Put *X* = ⌊*s*<sup>1/3</sup>⌋. For *x* ≤ *X* the exceptional primes exceed *s*/(*x* + 1). At most
  *Kx*/log(*s*/(*x*+1)) of them divide the numerator, and each has log *p* ≤ log *s*. Their total logarithm is at
  most 2*Kx*. Summed over *x* ≤ *X*, this is *O*(*s*<sup>2/3</sup>).
- *Large x.* The exceptional primes with *x* > *X* are below *s*<sup>2/3</sup>. Their total is at most
  *θ*(*s*<sup>2/3</sup>).
- *Primes up to √s.* These contribute between 0 and *ψ*(√*s*).

Adding up gives the claim. The primes 2 and 3 change *θ* by *O*(1). ∎

With the prime number theorem *θ*(*s*) = *s*(1 + *o*(1)) (External input: Hadamard, de la Vallée Poussin, 1896),
the capacity is *C*<sub>*q*</sub>(*s*) = *s*/ln *q* + *o*(*s*).

**Finite certificate (initialized).** The replay checks the criterion at every prime in (√*s*, *s*], including
*v*<sub>*p*</sub>(*Q*) ≤ 1. The exceptional primes are:

| *j* | binary (*s* = *J*) | ternary (*s* = *M*) |
|---|---|---|
| 2 | 5 | none |
| 3 | none | 7 |
| 4 | none | none |
| 5 | 29 | none |
| 6 | none | none |
| 7 | 79, 661 | 421 |

The numerators involved are:

- *H*<sub>2</sub>(2) = 5/8;
- *H*<sub>2</sub>(5) = 661/960;
- *H*<sub>3</sub>(3) = 56/81;
- *H*<sub>3</sub>(5) = 842/1215 = 2·421/1215.

At *j* = 3, 4 and 6 the binary *Q*′ is the full odd lcm, so log<sub>2</sub>*Q*′ = *ψ*′/ln 2. Here *ψ*′ is the Chebyshev
function *ψ* with the prime *q* removed.

## 5. Sharp threshold (Paper proof, surrogate, constants from the prime number theorem)

**Theorem 5.1.** Fix *ε* > 0. For every sufficiently large *j*, on each side *q*, for *d* ∈ {1, 1/3}, every
*λ* ≥ 1 and every *t* ≥ *s* in *I*<sub>*q*</sub>:

- **(a)** if *λ* + (*t* − *s*) ≤ (1/ln *q* − *ε*)*s*, then #𝒜 ≥ *q*<sup>*εs*/2</sup>;
- **(b)** if *λ* + (*t* − *s*) ≥ (1/ln *q* + *ε*)*s*, then #𝒜 ≤ 1. A control exists only if
  dist(*Q*(*d* − *a*), *q*<sup>*λ*</sup>ℤ) < *Λ*<sub>*t*</sub> < *q*<sup>*λ*−*εs*/2</sup>.

*Proof.* By §3 and Corollary 4.2,
log<sub>*q*</sub>*Λ*<sub>*t*</sub> − *λ* = *s*/ln *q* − *λ* − (*t* − *s*) + *o*(*s*).

- (a) follows from Theorem 3.1, since log<sub>*q*</sub>((*r*+1)2<sup>*r*</sup>) = *o*(*s*).
- (b): if *Y* < 1, the open interval holds at most one multiple of *q*<sup>*λ*</sup>, and it lies within
  *Λ*<sub>*t*</sub> of *Q*(*d* − *a*). ∎

The numerical consequences:

| Quantity | Ternary | Binary |
|---|---:|---:|
| Capacity *λ* + (*t* − *s*), in base-*q* digits | 0.9102*M* | 1.4427*J* |
| Digits kept with the LS-46 block, *λ*\* | ≈ (1/ln 3 − 1/12)*M* = 0.8269*M* | ≈ (1/ln 2 − 1/12)*J* = 1.3594*J* |
| Longest block with *λ* = ⌊*s*/12⌋ | 0.8269*M* | 1.3594*J* |
| Longest block with *λ* = 0 | 0.9102*M* | 1.4427*J* |

The second row uses the fact that *U* − *J* = (*R* − *M*)log<sub>2</sub>3 + *O*(log *M*), which is close to *J*/12.

On the binary side, 1.3594*J* is greater than *v*<sub>2</sub>(*Q*) = *J* + *v*<sub>2</sub>(*J*). With the LS-46 block
restored, the controls therefore keep the **entire** 2-primary part of the numerator modulo *Q*, plus about 0.36*J*
further raw digits. Those extra digits do not pass to residues modulo *Q*. The ternary side stays below
*v*<sub>3</sub>(*Q*) = *M* + *j*.

**Synchronized cuts.** If *U* is tied to *R* as in LS-46, the binary constraint allows
*R* − *M* ≤ 1.4427*M* − *λ*<sub>2</sub>/log<sub>2</sub>3. So the ternary side binds, and the common block satisfies
*R* − *M* ≤ (0.9102 − *o*(1))*M* − *λ*<sub>3</sub>.

## 6. Above the threshold: digit runs and a hard exclusion zone (Paper proof, with External input)

**Proposition 6.1 (digit-run form).** Let *d* ∈ {1, 1/3} and 1 ≤ *λ* ≤ *v*<sub>*q*</sub>(*Q*/3), so that *Qd* is a
multiple of *q*<sup>*λ*</sup>. If 𝒜<sub>*q*</sub>(*d*; *λ*, *t*) is nonempty, then

~~~math
\operatorname{dist}(Q\,a,\ q^{\lambda}\mathbb Z) < \Lambda_t .
~~~

Equivalently, the base-*q* digits of the real number *Q* ln 2 in the places
*q*<sup>⌈log<sub>*q*</sub>*Λ*<sub>*t*</sub>⌉</sup>, …, *q*<sup>*λ*−1</sup> are all 0 or all *q* − 1. This condition
does not depend on *d*.

*Proof.* The number *m* = *Qd* − *Δ* lies in *q*<sup>*λ*</sup>ℤ ∩ *QV*<sub>*t*</sub>, and *Qa* lies in
*QV*<sub>*t*</sub>, an interval of length *Λ*<sub>*t*</sub>. ∎

Note that *Qa* = *P* + *Q e*<sub>*q*</sub>(*s*). So this is a statement about the literal head together with its
real tail.

**Theorem 6.2 (zone X).** Let *μ* be an irrationality exponent for ln 2. Marcovecchio (Acta Arith. 139 (2009)
147–184) gives every *μ* > 3.57455391 (External input). In the range of Proposition 6.1, 𝒜 is empty whenever

~~~math
t \ \ge\ \mu\,\log_q\!\bigl(Q/q^{\lambda}\bigr)+C_\mu .
~~~

*Proof.* The rational *m*/*Q* has denominator at most *D* = *Q*/*q*<sup>*λ*</sup>. It satisfies
|*a* − *m*/*Q*| < (*c* − 1)*f*<sub>*q*</sub>(*t*+*q*−1) < *q*<sup>−*t*</sup>. On the other hand
|*a* − *N*/*D*′| ≥ *κ*<sub>*μ*</sub>*D*′<sup>−*μ*</sup> for all *D*′ ≥ 1. ∎

**Hard bound.** There is also a bound that uses no external input. The difference *Δ* is nonzero and
|*Δ*| < *Q*(|*d* − *a*| + *Λ*<sub>*t*</sub>/*Q*). Hence *λ* < log<sub>*q*</sub>*Q* − 0.9 for both targets.

At *λ* = 0 the picture is as follows:

| Region (ternary *t*) | Status |
|---|---|
| *t* ≤ 1.91*M* | robust: exponentially many controls |
| 1.91*M* < *t* < 6.83*M* | isolated coincidences only, **not decided** |
| *t* ≥ 6.83*M* + *O*(1) | excluded |

Even the optimal exponent *μ* = 2 would leave the band (1.91*M*, 3.82*M*) open. This band is a genuine residue of
the method.

**Heuristic only.** If the relevant digits of *Q*ln 2 behaved like independent uniform digits, coincidences beyond
*εs* digits would occur at only finitely many *j*. No such independence is claimed.

## 7. Exact frontiers at exact *J*, *M* (Finite certificate, surrogate)

For each *j*, side and target, the replay does the following:

- It scans every *t* ∈ *I*<sub>*q*</sub> from *s* upward. At each *t* it computes *λ*\*(*t*) exactly: it takes the
  largest *λ* and enumerates the multiples of *q*<sup>*λ*</sup> in *I*<sub>*t*</sub>(*d*), testing gcd.
- It re-verifies every control it returns. It then checks that the 20 block ends after the frontier admit nothing
  at *λ* = 0. By Lemma 2.1, every longer block then fails too.
- "Slack" means the range of *λ*\*(*t*) − log<sub>*q*</sub>*Λ*<sub>*t*</sub> over all scanned *t*.
- "Rejections" counts the scanned *t* at which the top lattice point was removed by the coprimality condition.

All arithmetic is in integers and `Fraction`s.

**Ternary side (*s* = *M*).** The results for *d* = 1 and *d* = 1/3 are identical (Proposition 2.3).

| *j* | *M* | *v*<sub>3</sub>(*Q*) | log<sub>3</sub>*Q* | *C*<sub>3</sub>(*M*) | *λ*\*(*M*) | max block, *λ* = 0 | *λ*\*(*R*) (LS-46 uses) | rejections | slack |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 2 | 9 | 11 | 14.24 | −0.21 | none | none | none (0) | 0 | — |
| 3 | 27 | 30 | 45.56 | 12.23 | 13 | 12 | 9 (2) | 3 | [−2.06, 2.08] |
| 4 | 81 | 85 | 150.55 | 62.26 | 62 | 60 | 54 (6) | 21 | [−2.20, 2.90] |
| 5 | 243 | 248 | 460.07 | 208.80 | 208 | 206 | 188 (20) | 57 | [−2.76, 3.43] |
| 6 | 729 | 735 | 1384.51 | 646.24 | 646 | 644 | 585 (60) | 228 | [−3.21, 3.25] |
| 7 | 2187 | 2194 | 4158.62 | 1961.35 | 1961 | 1958 | 1776 (182) | 714 | [−3.31, 5.14] |

**Binary side (*s* = *J*).** Where the two targets differ, the entry for *d* = 1/3 follows the slash.

| *j* | *J* | *v*<sub>2</sub>(*Q*) | log<sub>2</sub>*Q* | *C*<sub>2</sub>(*J*) | *λ*\*(*J*) | max block, *λ* = 0 | *λ*\*(*U*) (LS-46 uses) | rejections | slack |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 2 | 14 | 15 | 28.14 | 9.23 | 9 | 6 | 7 (1) | 7 | [−1.82, −0.23] |
| 3 | 40 | 43 | 90.25 | 43.89 | 42 | 42 | 37 (3) | 14 | [−3.06, 4.13] |
| 4 | 128 | 135 | 311.12 | 175.11 | 175/171 | 175 | 163 (10) | 58/59 | [−4.99, 7.97]/[−4.99, 7.09] |
| 5 | 384 | 391 | 934.85 | 541.27 | 540/539 | 540 | 510/507 (32) | 228/227 | [−5.36, 6.97]/[−5.36, 5.86] |
| 6 | 1152 | 1159 | 2809.30 | 1646.13 | 1646/1644 | 1640 | 1548/1546 (96) | 691/690 | [−5.97, 4.83] |
| 7 | 3464 | 3467 | 8409.47 | 4932.71 | 4928/4932 | 4929 | 4638 (288) | 2075/2098 | [−6.64, 7.51]/[−6.15, 7.51] |

**Synchronized frontier.** Here *U*(*R*) = ⌈log<sub>2</sub>3<sup>*R*</sup>⌉, and the table gives the largest *R* − *M*
for which both sides keep the stated *λ*. The results are the same for both targets.

| *j* | *R* − *M*, keeping ⌊*s*/12⌋ on both sides | *U*(*R*) − *J* there | binary *λ*\* there | *R* − *M* at *λ* = 0 | LS-46 *R* − *M* |
|---:|---:|---:|---:|---:|---:|
| 4 | 54 | 86 | 88 | 60 | 6 |
| 5 | 188 | 300 | 238 | 206 | 20 |
| 6 | 584 | 930 | 717 | 644 | 60 |
| 7 | 1778 | 2821 | 2108 | 1958 | 182 |

The ternary side binds in every row, as §5 predicts. The ratios *C*<sub>3</sub>(*M*)/*M* are 0.769, 0.859, 0.886 and
0.897. They approach 1/ln 3 = 0.910 from below, as the −log<sub>3</sub>(36(*M* + 2)) term predicts. The binary ratios
are 1.368, 1.410, 1.429 and 1.424, against the limit 1.4427. The dip at *j* = 7 comes from the exceptional primes 79
and 661 and from the fluctuation of *θ*.

These are finite measurements. They are not evidence for any asymptotic statement. The asymptotic statements rest on
§§3–6 alone.

## 8. Multi-scale history (Paper proof plus External input; Finite certificate)

**Definition.** Controls *B*<sub>*j*</sub> and *B*<sub>*j*′</sub> for the same target *d*, at scales *j* < *j*′, are
**history-consistent** when the substitute at *j*′ is the initialized update of the one at *j* through the literal
terms:

~~~math
B_{j'}/Q_{j'}=B_j/Q_j+H_q(s_{j'})-H_q(s_j).
~~~

**Theorem 8.1.** Put *δ* = (*B*<sub>*j*</sub> − *P*<sub>*j*</sub>)/*Q*<sub>*j*</sub>. History consistency forces
*δ* = (*B*<sub>*j*′</sub> − *P*<sub>*j*′</sub>)/*Q*<sub>*j*′</sub>. Subtracting the corridor of the true head at
*j*′ from that of the substitute gives |*δ* − (*d* − *a*)| < (*c* − 1)*f*<sub>*q*</sub>(*s*<sub>*j*′</sub>+*q*−1).
Since *Q*<sub>*j*</sub>*d* is an integer,

~~~math
\|Q_j\,a\| < \omega_{j,j'} := (c_q-1)\,Q_j\,f_q(s_{j'}+q-1).
~~~

This necessary condition holds for every *λ* and every block length, for both targets.

- **(a) Paper proof, using Marcovecchio's exponent and the prime number theorem.** By irrationality,
  ‖*Q*<sub>*j*</sub>*a*‖ ≥ *κ*<sub>*μ*</sub>*Q*<sub>*j*</sub><sup>1−*μ*</sup>. So a consistent pair is impossible once
  *s*<sub>*j*′</sub> ≥ *μ* log<sub>*q*</sub>*Q*<sub>*j*</sub> + *O*(1). The size is
  log<sub>*q*</sub>*Q*<sub>*j*</sub> = (1 + 1/ln *q* + *o*(1))*s*<sub>*j*</sub>, and *s*<sub>*j*+2</sub>/*s*<sub>*j*</sub>
  → 9. The thresholds are 1.9102 × 3.5746 = 6.83 < 9 on the ternary side and 2.4427 × 3.5746 = 8.73 < 9 on the
  binary side. So **for large *j* no history-consistent pair exists with *j*′ ≥ *j* + 2.**
  - The binary margin is thin. Rukhadze's older exponent 3.8913 would give 9.51 and fail on that side, though it
    would still settle the ternary side (7.43).
- **(b) Finite certificate.** The case *j*′ = *j* + 1 is excluded for *j* = 3,…,7 on both sides. The certified
  values are:

  | *j* → *j*+1 | binary log<sub>2</sub>‖*Q a*‖ | binary log<sub>2</sub>*ω* | ternary log<sub>3</sub>‖*Q a*‖ | ternary log<sub>3</sub>*ω* |
  |---|---:|---:|---:|---:|
  | 3 → 4 | −3.17 | −45.76 | −1.31 | −42.72 |
  | 4 → 5 | −1.54 | −82.47 | −0.93 | −100.72 |
  | 5 → 6 | −3.97 | −228.32 | −1.71 | −278.19 |
  | 6 → 7 | −2.35 | −667.46 | −0.89 | −812.76 |
  | 7 → 8 | −1.09 | −2002.87 | −0.77 | −2413.65 |

  The enclosure of ln 2 behind this table is described in §9.
- **(c) Open.** For large *j*, the case *j*′ = *j* + 1 is equivalent to the absence of a run of about
  *s*<sub>*j*+1</sub> − log<sub>*q*</sub>*Q*<sub>*j*</sub> leading zeros or leading (*q* − 1)s after the radix point
  in *Q*<sub>*j*</sub> ln 2. That is about 1.09*M* ternary digits, or about 0.56*J* binary digits. Every
  irrationality exponent *μ* ≥ 2 gives 2(1 + 1/ln *q*) > 3. So no irrationality-measure argument can settle this
  case. It needs new arithmetic input about *Q*<sub>*j*</sub> ln 2.

**Interpretation.** The LS-46 controls are intrinsically single-scale. Any argument that uses initialized updates
between scales *j* and *j* + 2 defeats the whole rational-control family, at every *λ* and every block length.
LS-46 names exactly this as its bypass condition. It does **not** defeat translation controls with irrational targets
*d* = *a* + *δ*<sub>0</sub>, *δ*<sub>0</sub> ∈ *Q*<sub>*j*</sub><sup>−1</sup>ℤ. The Phase 85 note and GF-545 already
record these. Their hit counts are those of *a* + *δ*<sub>0</sub>, so they carry no information in either direction.
Passing the history test therefore proves nothing about the frequencies of ln 2.

## 9. Separate literal digit test (Paper proof; Finite certificate, initialized)

**Proposition 9.1.** Let *j* ≥ 3. Every control with *t* ≥ *s* has head value *X̃* with
0 < *d* − *X̃* < 2<sup>−*M*</sup>/3. Its first *M* binary digits are as follows:

- for *d* = 1 they are 1<sup>*M*</sup>, because 1 − 2<sup>−*M*</sup> < *X̃* < 1;
- for *d* = 1/3 they are (01)… The reason is that 1/3 − ⌊2<sup>*M*</sup>/3⌋2<sup>−*M*</sup> ≥ 2<sup>−*M*</sup>/3.

Since ln 2 = 0.1011…₂, the first literal digit rejects every 1/3-control and the second rejects every 1-control.

The overlap and determinant tests between the two substitute heads pass, because both corridors contain *d*. So a
**literal digit test must compare a head against an enclosure of ln 2 that is independent of it.** A comparison of
the two substitutes with each other is not such a test.

**Finite certificate.** ln 2 is computed in fixed point from the ternary and the binary series separately, to
2.6·*J*<sub>8</sub> + 256 bits. The two agree within their certified errors. Every guarded decision for *n* < *M* is
then certified against the error of that enclosure. The counts below are computed both from that enclosure and from
the literal heads *H*<sub>2</sub>(*U*) and *H*<sub>3</sub>(*R*), and all three agree.

| *M* | ones in first *M* bits | guarded hits, *k* = 1 | guarded hits, *k* = 3 |
|---:|---:|---:|---:|
| 27 | 15 | 18 | 20 |
| 81 | 49 | 57 | 65 |
| 243 | 130 | 180 | 187 |
| 729 | 369 | 558 | 542 |
| 2187 | 1105 | 1686 | 1645 |

These reproduce the LS-41 and LS-46 counts at 81, 243 and 729. They are **finite measurements only**. They are not
evidence of any frequency law for ln 2, and they are kept apart from every surrogate statement above.

## 10. Attacking the argument: controls and failures

Each check below has a result.

1. **Is the threshold really sharp?** Only in the counting sense of Theorem 5.1. Above the threshold I have
   uniqueness, a digit-run criterion and zone X. I have no exclusion for large *j*. The exact frontiers at
   *j* ≤ 7 are exclusions only at those *j*.
2. **The sieve loss.** The elementary bound loses *O*(*s*/log *s*) digits. This affects only the *o*(*s*) term. The
   data show at most 6.64 digits of loss.
3. **Raw digits beyond *v*<sub>2</sub>(*Q*).** The binary *λ*\* exceeds *v*<sub>2</sub>(*Q*) at every tested *j*.
   Those digits do not pass to residues modulo *Q*. I report them as raw digits and state the modulo-*Q* cap
   separately in §5.
4. **The criterion of Theorem 4.1.** The proof needs *p* > *x*, so that *p* does not divide the denominator of
   *H*<sub>*q*</sub>(*x*). That holds because *p* > √*s*. The finite check confirms the criterion at every prime in
   (√*s*, *s*] for *j* = 2,…,7.
5. **Nesting.** The proof needs strict inequalities. In the binary case *c*·*ρ* < *c* − 1 reads 2*ρ* < 1 and is only
   barely true. The replay also confirms that 20 further block lengths fail beyond each frontier.
6. **Initialized against surrogate.** §4 and §9 are about the true heads. §§2, 3, 5–8 are about replacements that
   violate *D*<sub>*s*</sub>*P* = *Q*Σ… at the initial cut. I make no claim that the replacements obey updates
   between scales. §8 shows that they cannot, for *j*′ ≥ *j* + 2.
7. **The multi-scale step depends on Marcovecchio's exponent.** The binary margin of 8.73 against 9 would fail with
   Rukhadze's exponent. The constant 1 + 1/ln 2 comes from the prime number theorem. The explicit Rosser–Schoenfeld
   bound *ψ*(*x*) < 1.03883*x* gives 2.4987 × 3.5746 = 8.93 < 9 instead, which is still enough but thinner.
8. **Failed approach.** I tried to settle the case *j* → *j* + 1 by irrationality measure. This fails for every
   *μ* ≥ 2 (§8(c)).
9. **Failed approach.** I tried to turn the exclusion of rational controls into a hit count for ln 2. This fails:
   translation controls and normal targets pass every test here. Excluding two targets bounds nothing from below.
10. **Correction to my own first framing.** I first treated digits and blocks as separate resources. Proposition 2.2
    shows they are the same currency. The question "how many digits and how long a block" therefore has one answer:
    the total *λ* + (*t* − *s*) is bounded by the capacity.
11. **Replay hygiene.** The replay runs in integers and `Fraction`s and uses no floating point in any decision.
    Floating point appears only in the printed logarithms and in the starting level of the *λ* search. That level
    sits two above log<sub>*q*</sub> max|*I*<sub>*t*</sub>|, and every returned control is re-verified exactly.

## 11. Unresolved steps

- History consistency from *j* to *j* + 1 for large *j*. Equivalently: is ‖*Q*<sub>*j*</sub> ln 2‖ larger than
  *q*<sup>−(*s*<sub>*j*+1</sub>−log<sub>*q*</sub>*Q*<sub>*j*</sub>)+*O*(log *s*)</sup>?
- The coincidence band between *C*<sub>*q*</sub>(*s*) and zone X. In particular: does a control for target 1 ever
  exist with *λ* + (*t* − *s*) ≥ (1/ln *q* + *ε*)*s* for infinitely many *j*?
- The first missing estimate of LS-46 is unchanged: a uniform positive fraction of guarded starts for the
  **initialized** numerator updates, already for the single count of LS-41 §5.

## 12. Comparison with prior work and scope

- **LS-41 §6 and BA-334 (ternary, one cut).** These use *λ* = ⌊*M*/12⌋ and *R* − *M* = 2⌊*M*/24⌋, for about *M*/6
  digits in total. Existence is proved from log(*Q*/3<sup>*M*+*j*</sup>) ≥ *M*(ln 2)/3 − *o*(*M*), which can certify a
  budget of 0.2103*M*. The sharp capacity is 0.9102*M*.
- **LS-46 and BA-337 (both sides).** These use ⌊*s*/12⌋ digits and blocks of about *s*/12 on each side. The binary
  budget certified there is *J*/3, from primes in (*J*/2, *J*]. The sharp capacity is 1.4427*J*. BA-337's witness,
  "at least one twelfth", can be strengthened as follows: with the LS-46 blocks, about 0.827*M* ternary digits and
  the entire 2-primary part of the binary numerator survive. The decoupling of the two sides once *d* is fixed is
  confirmed. The new observation is the interchangeability of targets (Proposition 2.3).
- **GF-545, BA-294 and Phase 63 B1 §3.** These preserve signs, valuations and cleared numerators modulo the retained
  lcm by a translation, and record that the full literal bridge is rigid. Theorem 8.1 is a different, rational-target
  instance of the same principle: initialized data across scales rejects the controls.
- **BA-160.** This is the analogous protected-residue phenomenon in another construction. I compare only with the
  registered statement.
- **External and literature references.**
  - The prime number theorem (Hadamard and de la Vallée Poussin, 1896) and Chebyshev's elementary bounds.
  - R. Marcovecchio, *The Rhin–Viola method for log 2*, Acta Arith. 139 (2009) 147–184.
  - H. Iwaniec, *On the problem of Jacobsthal*, Demonstratio Math. 11 (1978) 225–231 (optional sharpening only).
  - Theorem 4.1 is the analogue for these series of the classical *p*-adic criterion for harmonic numbers. See
    A. Eswarathasan and E. Levine, Discrete Math. 91 (1991) 249–257, and D. W. Boyd, Experiment. Math. 3 (1994)
    287–302. I make no priority claim.

**Evidence labels.**

| Claims | Label |
|---|---|
| §§2–4, Proposition 6.1, Proposition 9.1 | **Paper proof** |
| Theorem 5.1 constants, Theorem 6.2, Theorem 8.1(a) | **Paper proof** using **External input** (the prime number theorem; Marcovecchio) |
| §7, §8(b), the §9 table | **Finite certificate** |
| Theorem 8.1(c), the band in §6 | **Open** |

Nothing here is **Kernel-verified**. Nothing should be registered as a frequency result. No benchmark status changes.

## 13. Replay

The script below is reproduced exactly, with LF line endings. It is the text between the `~~~python` fences plus one
final newline. Save it as `frontier.py` and run `python3 -I -B frontier.py 3 4 5 6 7`. The *j* = 2 rows come from
the same functions with `main([2])`, from a separate diagnostic run whose output is not hashed here.

On Hail (Linux x86_64, CPython 3.14.4) the source went over SSH stdin, and no file was written on Hail. Both
`-I -B` and `-I -B -O` exited 0 with empty stderr and byte-identical stdout. Each run took about 5 minutes. A CRLF
copy of the same source (SHA-256 `6ccec291…05ab`) gave the same stdout. For *j* = 3–6, Windows x64 CPython 3.13.13
gave the same stdout as Hail.

| Bytes | SHA-256 |
|---|---|
| script, as embedded, with LF | `16a76dc0fde61199a5bf40c3f41f5efefa4532f2c84f41dc59b5ab621b5ea1c2` |
| stdout, arguments `3 4 5 6 7` (6641 bytes) | `8332d767935feceb621c6f45fa07878dd8ad15a22439efcbc32cb391901e3449` |
| stdout, arguments `3 4 5 6` | `47c667183d8946d71780939e37343a8c5541616d5b02c691a616812809a84c34` |

~~~python
"""Exact LS-46 control frontiers at exact (J, M). Integer/Fraction arithmetic only."""
import sys
from fractions import Fraction as F
from math import gcd, isqrt, log

C = {2: F(2), 3: F(9, 8)}


def check(ok, msg):
    if not ok:
        raise SystemExit("FAIL " + str(msg))


def term(q, i):
    return F(q - 1, i * q**i)


def v(n, p):
    n = abs(n); c = 0
    while n % p == 0:
        n //= p; c += 1
    return c


def head(q, n):
    return sum((term(q, i) for i in range(1, n + 1, q - 1)), F(0))


def primes(n):
    s = bytearray([1]) * (n + 1); s[0:2] = b"\0\0"
    for i in range(2, isqrt(n) + 1):
        if s[i]:
            s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(n + 1) if s[i]]


def cuts(j):
    M = 3**j
    T = (3**M).bit_length()
    J = max(range(1, T + 1), key=lambda i: (i + v(i, 2), -i))
    R = M + 2 * (M // 24)
    U = (3**R).bit_length()
    return M, T, J, R, U


def lnq(x, q):
    x = F(x)
    return (log(x.numerator) - log(x.denominator)) / log(q)


def structure(q, s, P, Q):
    """Q = q^(s+v_q(s)) * prod of primes in (sqrt s, s] not dividing num H_q(s//p) * small part."""
    check(v(Q, q) == s + v(s, q) and P % q and Q % 3 == 0, ("valuation", q, s))
    root = isqrt(s)
    exc = []
    for p in primes(s):
        if p <= root or p == q:
            continue
        x = s // p
        hit = Q % p == 0
        pred = head(q, x).numerator % p != 0
        check(hit == pred and v(Q, p) == int(hit), ("prime", q, s, p))
        if not hit:
            exc.append(p)
    theta = sum(log(p) for p in primes(s) if p != q)
    psi = sum(log(p) * int(log(s) / log(p) + 1e-12) for p in primes(s) if p != q)
    cof = Q // q**v(Q, q)
    print(f"   logq(Q')={lnq(cof, q):.2f} theta'/lnq={theta/log(q):.2f} psi'/lnq={psi/log(q):.2f}")
    return exc, theta


def scan(q, s, P, Q, d, tLS, lam12):
    """lambda*(t) for t = s, s+(q-1), ... until no admissible numerator exists."""
    c, step = C[q], q - 1
    t, Ht = s, F(P, Q)
    lam = None
    rows, rej, slack = [], 0, []
    while True:
        f = term(q, t + step)
        lo, hi = Q * (d - Ht - c * f), Q * (d - Ht - f)
        check(not (lo < 0 < hi), "zero in interval")
        if lam is None:
            lam = int(lnq(max(abs(lo), abs(hi)), q)) + 2
        found = None; lat = None
        while lam >= 0 and found is None:
            m = q**lam
            k = lo // m + 1
            while k * m < hi:
                if lat is None:
                    lat = lam
                if gcd(P + k * m, Q) == 1:
                    found = k * m; break
                k += 1
            if found is None:
                lam -= 1
        if found is None:
            break
        B = P + found
        e = d - F(B, Q) - (Ht - F(P, Q))
        check(f < e < c * f and gcd(B, Q) == 1 and v(B - P, q) >= lam, "admissible")
        if lat > lam:
            rej += 1
        L = lnq(Q * (c - 1) * f, q)
        slack.append(lam - L)
        rows.append((t, lam))
        t += step; Ht += term(q, t)
    # monotonicity beyond the frontier: the next 20 cut lengths admit nothing at lambda = 0
    tt, HH = t, Ht
    for _ in range(20):
        f = term(q, tt + step)
        lo, hi = Q * (d - HH - c * f), Q * (d - HH - f)
        k = lo // 1 + 1
        while k < hi:
            check(gcd(P + k, Q) != 1, "nonmonotone")
            k += 1
        tt += step; HH += term(q, tt)
    lam_at = dict(rows)
    if not rows:
        return dict(lam_s=-1, tmax=s-step, lamLS=-1, rej=0, smin=0.0, smax=0.0, lam12=lam12, ok12=False)
    return dict(rows=lam_at, t12=max(t for t, l in rows if l >= lam12) if rows[0][1] >= lam12 else None,
                lam_s=rows[0][1], tmax=rows[-1][0], lamLS=lam_at.get(tLS, -1),
                rej=rej, smin=min(slack), smax=max(slack), lam12=lam12,
                ok12=lam_at.get(tLS, -1) >= lam12)


def main(js):
    out = []
    for j in js:
        M, T, J, R, U = cuts(j)
        print(f"j={j} M={M} T={T} J={J} R={R} U={U}")
        bin_rows = {}
        for q, s, tLS in ((2, J, U), (3, M, R)):
            H = head(q, s); P, Q = H.numerator, H.denominator
            exc, theta = structure(q, s, P, Q)
            lQ = lnq(Q, q)
            r = sum(1 for p in primes(s) if p != q and Q % p == 0)
            # predicted budget lambda + (t - s) at lambda-scale: log_q Lambda_t + (t - s)
            budget = lnq(Q * (C[q] - 1) * term(q, s + q - 1), q)
            print(f" q={q} s={s} vq(Q)={v(Q,q)} logq(Q)={lQ:.2f} theta/lnq={theta/log(q):.2f} "
                  f"omega'={r} exceptional={exc} budget(logq Lambda_s)={budget:.2f}")
            for d in (F(1), F(1, 3)):
                res = scan(q, s, P, Q, d, tLS, s // 12)
                print(f"  d={d}: lam*(s)={res['lam_s']} maxblock={res['tmax']-s} "
                      f"lam*(LS46 block {tLS-s})={res['lamLS']} (LS-46 uses {s//12}) "
                      f"coprimality-rejections={res['rej']} slack[{res['smin']:.2f},{res['smax']:.2f}]")
                if j >= 4:
                    check(res["ok12"], "LS-46 control missing")
                out.append((j, q, d, res))
                if q == 2:
                    bin_rows[d] = res
                elif j >= 4:
                    b = bin_rows[d]
                    for lab, tR, need in (("lambda=floor(s/12)", res["t12"], J // 12), ("lambda=0", res["tmax"], 0)):
                        UR = (3**tR).bit_length()
                        lb = b["rows"].get(UR, -1)
                        check(lb >= need, "joint")
                        print(f"  joint d={d} {lab}: max R-M = {tR-M}, U(R)-J = {UR-J}, binary lam*(U(R)) = {lb}")
    return out


def ln2_fixed(bits):
    """A with |A - 2^bits ln 2| <= err, from both literal series independently."""
    one = 1 << bits
    A3 = 0; m = 1; n3 = 0
    while (one >> 1) // (m * 3**m) > 0 or m < 9:
        A3 += (2 * one) // (m * 3**m); m += 2; n3 += 1
    A2 = 0; i = 1; n2 = 0
    while one // (i * 2**i) > 0:
        A2 += one // (i * 2**i); i += 1; n2 += 1
    e3, e2 = n3 + 2, n2 + 2   # floor losses plus a tail below one unit
    check(abs(A3 - A2) <= e3 + e2, "series disagree")
    return A3, e3


def frac_dist(num, den):
    r = num % den
    return min(r, den - r)


def literal_and_history(js):
    jmax = max(js)
    Mx = cuts(jmax + 1)
    bits = int(2.6 * Mx[2]) + 256      # enough for Q_j * ln 2 at every j <= jmax
    A, err = ln2_fixed(bits)
    one = 1 << bits
    for j in js:
        M, T, J, R, U = cuts(j)
        M1, T1, J1, R1, U1 = cuts(j + 1)
        # multi-scale history: necessary condition ||Q_j a|| < Q_j (c-1) f(s_{j+1} + q - 1)
        for q, s, s1 in ((2, J, J1), (3, M, M1)):
            Q = head(q, s).denominator
            check(Q.bit_length() + 64 < bits, "precision")
            lo = frac_dist(Q * A - Q * err, one); hi = frac_dist(Q * A + Q * err, one)
            dist = F(min(lo, hi), one)
            check(Q * err * 2**40 < one, "enclosure too wide")
            w = Q * (C[q] - 1) * term(q, s1 + q - 1)
            print(f" history j->{j+1} q={q}: log_q ||Q a|| = {lnq(dist, q):.2f}, "
                  f"log_q window = {lnq(w, q):.2f}, excluded = {dist > w}")
            check(dist > w, "history not excluded")
        # literal digit test on the first M binary digits of ln 2
        ones = 0; hits = [0, 0]; margin = []
        for n in range(M):
            ones += (A >> (bits - n - 1)) & 1
            for idx, k in enumerate((1, 3)):
                x = (k * A << n) % one
                g = [abs(x - one // 8), abs(x - 7 * one // 8), x, one - x]
                check(min(g) > (k * err << n) + 8, ("guard", n, k))
                hits[idx] += one // 8 <= x <= 7 * one // 8
        X, Y = head(2, U), head(3, R)
        def lit(x, k):
            return sum(F(1, 8) <= (k * 2**n * x) % 1 <= F(7, 8) for n in range(M))
        lh = [min(lit(X, k), lit(Y, k)) for k in (1, 3)]
        check(lh == hits and all(lit(X, k) == lit(Y, k) for k in (1, 3)), "literal heads")
        print(f" literal j={j}: ones in first {M} bits = {ones}, guarded hits (k=1,3) = {hits}")


if __name__ == "__main__":
    js = [int(a) for a in sys.argv[1:]] or [3, 4, 5]
    main(js)
    literal_and_history([j for j in js if j >= 3])
    print("PASS")
~~~
