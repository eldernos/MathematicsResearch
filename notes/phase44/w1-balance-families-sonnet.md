# Phase 44, Campaigns I and II (Tracks A and B): an independent transducer, involution and wrap-law attack on first-order balance and finite-family decomposition

Assignment `W1-AB-Alternative-Sonnet` (`claude-sonnet-5-5`). Companion script: [`scripts/phase44_balance_families_sonnet.py`](../../scripts/phase44_balance_families_sonnet.py), run with `python -B scripts/phase44_balance_families_sonnet.py`. It uses only integers and `fractions.Fraction`, contains no float (it parses its own source to check), runs in about 25 s and makes 1,429,058 exact assertions.

**Epistemic statement.** Cross-provider AI review is not independent human peer review; nothing here has had any review, and priority is provisional (a literature or repository search that finds nothing does not establish novelty). Finite computations below are *finite certificates* or *finite measurements*; none is evidence about a limiting property. No benchmark status, registry entry or constant-specific distributional status changes. No new unconditional normality, nonnormality or discrepancy theorem for a classical constant is claimed.

## 0. What this note does, and what it overlaps

The note replaces exponential-sum and ray-grouping templates by three exact mechanisms: **orbit digit-mass and carry (wrap) laws** (§1–2), a **complement involution with a cyclotomic balance criterion** (§4–5), and **signed digits as an orbit-set statistic** (§6). Track B is treated through carry synthesis and decomposition barriers (§7).

Overlap with the repository and the literature, stated so that it is not mistaken for novelty:

- The mean-orbit form of digit mass (SB-01) and the carry form (SB-02) are elementary and are the same mechanism as the Phase 24 Track A digit-mass identity (the *E*(4) identity *f*₁(*N*) = *C*/2 − κ(*N*)/*N* + *o*(1)). SB-02 only generalises it to *k* components with an exact column law.
- The crossing/carry analysis of ln 2 in Phases 30–34 (exits/entries of the carry state, `GF-88`) is a refinement of the wrap decomposition SB-03; SB-03 is the model-independent statement. The sibling wrap barrier of [`w1-arithmetic-balance-sol.md` §2.3](w1-arithmetic-balance-sol.md#L102) changes the *initial state* to *R*′₀ = *x*′ − *x* with *x*′ = 0.0¹1¹0²1²0³1³… (simply normal, wrap density 1/2) and says nothing about the rational states of ln 2; SB-04 has different hypotheses (the model is exactly balanced in mean, with polynomial dyadic denominators, errors in (0, 1/(*n*+1)) and a prescribed rational wrap density κ and deficit *f*₁ = 1/2 − κ). Both are barriers for the same step.
- **Signed digits (SB-09, SB-10) overlap `GF-44` heavily.** [`GF-44`](../phase25/digit-complexity-and-lp-witnesses.md#L172) (Phase 25, Theorems 1.2 and 1.7) already gives the same half-open event set *A* as a preimage of the middle interval [1/3, 2/3) (indeed 1_*A*(*y*ₙ) = 1_[1/3,2/3)(*y*ₙ₊₁) exactly, so the event counts here differ from the `GF-44` middle-interval statistic *K*_{*I*₂} by at most one), the same asymptotic orbit statistic, the sharper order-*L* signed-weight bound ḡ_L ≤ liminf σ₁/*N* (at order two it already gives the lower density 1/4), the de Bruijn cost law and the balanced growing-run examples. Real separated signed binary expansions also have a literature (for example Dajani, Kraaikamp and Liardet, [Ergodic properties of signed binary expansions](https://www.aimsciences.org/article/doi/10.3934/dcds.2006.15.87)). The contributions here are only the explicit product-digit derivation *x* = (3*x* − *x*)/2 digit by digit and the 0/1 *charging sandwich* ν ≤ min(*f*₁, 1 − *f*₁); priority is provisional.
- NAF minimal weight and the NAF width wall are Phase 22–23 (`GF-27`, Reitwiesner). SB-09 does not use minimality; it identifies the NAF digit set with an orbit set.
- SB-07 is the binary two-block case of the Midy-type criterion (compare [Hamarsheh, Midy's theorem in base *b*](https://www.diogenes.bg/ijam/contents/2013-26-2/5/index.html)); the local-valuation mechanism is already used in Phase 43 ([local orders](../phase43/w3-cross-track-exploitation-sol.md#L121)). What is added is the explicit prime-power dichotomy, the odd-order parity inequality and the finite classification.
- The Fermat renormalisation of large-prime shadows of *R*ₙ and the CRT carry decomposition (SB-08) were proved in Phase 24 Track E1 (Thm 1.1) and Phase 25. SB-08 here is an independent exact re-check and is recorded only for the reconciliation of §8.

I believe the following are not in the repository: the **sharp circle-control/wrap family** (SB-04, a balanced dyadic model with a prescribed rational deficit) and the **pair-complement carry-cancellation family with its order-two criterion** (SB-11). That is a belief, not a search result.

Notation. Base *b* ≥ 2. For real *x*: *y*ₙ = {*b*ⁿ*x*}, *d*ₙ₊₁ = ⌊*b y*ₙ⌋, so *b y*ₙ = *d*ₙ₊₁ + *y*ₙ₊₁ (this is the standard expansion of a non-*b*-adic *x*; for a *b*-adic rational it is the terminating expansion). *f*ₐ(*x*) is the limiting frequency of the digit *a*, when it exists.

## 1. Orbit digit mass (SB-01)

**Theorem SB-01 (Paper proof; Finite certificate).** For every *N*,

```math
\sum_{n<N} d_{n+1} = (b-1)\sum_{n<N} y_n + y_0 - y_N .
```

In base 2 this reads Σ *d*ₙ₊₁ = Σ *y*ₙ + *y*₀ − *y*_N, so *f*₁(*x*) exists and equals *m* if and only if the orbit mean (1/*N*) Σ *y*ₙ → *m*. In base *b* the mean digit is (*b* − 1) times the orbit mean.

*Proof.* Sum *b y*ₙ = *d*ₙ₊₁ + *y*ₙ₊₁ over *n* < *N*. ∎

*Consequence for the boundary structure.* The sawtooth *y* ↦ *y* is continuous on the circle except at the integer. A digit-class indicator such as 1[1/2,1) also jumps at 1/2. By SB-01 both give the same limit in base 2, but the mean form has the cleaner model-error behaviour: when a model of the orbit is perturbed by a vanishing circle error, the mean changes only through jumps at the integer. This is the reason the single-boundary wrap decomposition SB-03 exists in base 2.

Verified for bases 2, 3, 5, 10 and 7 on 241 random rationals and a high-precision dyadic (1,202 assertions).

## 2. The wrap law and carry conservation (SB-02)

**Theorem SB-02 (Paper proof; Finite certificate).** Let *x*₁, …, *x*ₖ be real, *s* = {Σ*x*ᵢ}, *y*ₙ⁽ⁱ⁾ = {*b*ⁿ*x*ᵢ}, and define the *carry*

```math
C_n = \Big\lfloor \sum_{i=1}^k y_n^{(i)} \Big\rfloor \in \{0,\dots,k-1\}.
```

Then (a) *y*ₙ(*s*) = Σᵢ *y*ₙ⁽ⁱ⁾ − *C*ₙ; (b) the column law Σᵢ *d*ₙ₊₁⁽ⁱ⁾ + *C*ₙ₊₁ = *d*ₙ₊₁(*s*) + *b C*ₙ holds, so *C*ₙ is exactly the carry of schoolbook addition of the expansions, with carry flowing from right to left; (c)

```math
\sum_{n<N} d_{n+1}(s) = \sum_{i}\sum_{n<N} d^{(i)}_{n+1} - (b-1)\sum_{n<N} C_n + C_N - C_0 .
```

*Proof.* (a) is {Σ*u*ᵢ} = Σ{*u*ᵢ} − ⌊Σ{*u*ᵢ}⌋. For (b) put *Y*ₙ = Σᵢ *y*ₙ⁽ⁱ⁾ = *y*ₙ(*s*) + *C*ₙ. From *b y*ₙ⁽ⁱ⁾ = *d*ₙ₊₁⁽ⁱ⁾ + *y*ₙ₊₁⁽ⁱ⁾ we get *b Y*ₙ = Σᵢ *d*ₙ₊₁⁽ⁱ⁾ + *Y*ₙ₊₁. Substitute and use *b y*ₙ(*s*) − *y*ₙ₊₁(*s*) = *d*ₙ₊₁(*s*). (c) sums (b). ∎

**Corollary SB-02a (digit-mass subadditivity and the sparse-sum barrier).** In base 2, for *x* = Σ*x*ᵢ with *x*ᵢ ≥ 0 and finite *k*, and *f̄*₁ the upper density of ones of the fractional part, SB-02(c) gives, with *C*ₙ ∈ {0, …, *k*−1} bounded,

**f̄₁(x) ≤ Σᵢ f̄₁(xᵢ) − lim inf (1/N) Σ_{n<N} Cₙ ≤ Σᵢ f̄₁(xᵢ),**

where the carry can be discarded because it is nonnegative; if the mean carry has a limit γ, subtract it. In particular **a finite sum of numbers whose total upper density of ones is below 1/2 is not simply normal in base 2.** For example, no finite sum of Stoneham-type zero-density numbers is simply normal. When all limits exist the identity is *f*₁(*x*) = Σᵢ *f*₁(*x*ᵢ) − γ with γ the mean carry.

This is a limitation statement for the *method* "decompose a simply normal number as a finite sum of nonnegative nonnormal pieces": the pieces must carry total digit mass at least 1/2 plus the carry mass, so the cancellation must be *carry*, not additive. SB-11 is the explicit extremal example.

Verified for *k* = 2, 3, 4 in bases 2, 3, 10 on 225 random tuples over 45 shifts (21,375 assertions) and for the integer digit-sum form *S*(Σ*A*ᵢ) = Σ*S*(*A*ᵢ) − (*b* − 1)·(total carry) in bases 2 and 10 (800 assertions).

## 3. Model-wrap decomposition and boundary-hit criteria (SB-03)

Let *R*ₙ be real (in applications rational) with *ε*ₙ = *b*ⁿ*x* − *R*ₙ ∈ [0, 1). Put *w*ₙ = 1 if {*R*ₙ} + *ε*ₙ ≥ 1 and 0 otherwise (a **wrap event**).

**Theorem SB-03 (Paper proof; Finite certificate).** (a) Exactly, *y*ₙ = {*R*ₙ} + *ε*ₙ − *w*ₙ, and *w*ₙ = 1 ⟺ *y*ₙ < {*R*ₙ}. Hence, with *W*_N = (1/*N*) Σ_{*n*<*N*} *w*ₙ,

```math
\frac1N\sum_{n<N} y_n = \frac1N\sum_{n<N}\{R_n\} + \frac1N\sum_{n<N}\varepsilon_n - W_N .
```

(b) If the Cesàro mean of *ε*ₙ tends to 0, then in base 2 the frequency *f*₁(*x*) exists and equals *m* ⟺ (1/*N*) Σ{*R*ₙ} − *W*_N → *m*.

(c) **Boundary-hit sandwich.** If 0 ≤ *ε*ₙ ≤ δₙ then *W*_N ≤ (1/*N*) #{*n* < *N* : {*R*ₙ} ≥ 1 − δₙ}. If *ε*ₙ ≥ δₙ′ then *W*_N ≥ (1/*N*) #{*n* < *N* : {*R*ₙ} ≥ 1 − δₙ′}.

(d) **Equidistribution implies no wrap.** If δₙ → 0 and ({*R*ₙ}) is uniformly distributed mod 1, then *W*_N → 0, and {*b*ⁿ*x*} is uniformly distributed with the same limits.

*Proof.* (a) is {*u*+*v*} = {*u*} + *v* − ⌊{*u*}+*v*⌋ for 0 ≤ *v* < 1 (the case {*R*}+*ε* < 2 holds because both are below 1). (b) combines (a) with SB-01. (c) is the definition of *w*ₙ. For (d), for fixed δ > 0 and large *n*, δₙ ≤ δ, so lim sup *W*_N ≤ lim (1/*N*) #{{*R*ₙ} ≥ 1 − δ} = δ. ∎

**Application to ln 2 (Paper proof).** With *R*₀ = 0, *R*ₙ₊₁ = 2*R*ₙ + 1/(*n*+1) we have *ε*ₙ = Σ_{j≥1} 2⁻ʲ/(*n*+*j*) = E[1/(*n*+J)] with J geometric of mean 2, so by Jensen and the trivial bound

```math
\frac{1}{n+2} < \varepsilon_n < \frac{1}{n+1}.
```

Hence the wrap indicator is *forced to 1* when {*R*ₙ} ≥ 1 − 1/(*n*+2) and *forced to 0* when {*R*ₙ} ≤ 1 − 1/(*n*+1) (equality included, because both bounds on *ε*ₙ are strict). **ln 2 is simply normal in base 2 if and only if** (1/*N*) Σ{*R*ₙ} − *W*_N → 1/2, where *W*_N is sandwiched between the two boundary-proximity counts above. The two arithmetic quantities that decide first-order balance are therefore the *mean of the rational orbit* and the *density of its approaches to the integer boundary within 1/*n*.* Neither follows from the other (SB-04).

*Finite certificate* (200 values of *n* for the Jensen sandwich; 320 positions for the digits): for *n* < 320, each digit and each wrap indicator is certified from a rational enclosure of ln 2 of width below 2⁻⁴⁰⁰, the per-*n* identity *ε*ₙ = *y*ₙ − {*R*ₙ} + *w*ₙ lies in (1/(*n*+2), 1/(*n*+1)), and the forced-wrap and forced-no-wrap implications hold at every index: 5 forced wraps and 1 index undecided by the sandwich. The finite measurement for *n* < 320 is: 171 ones, *W* count 5, mean of {*R*ₙ} 0.5312. **This is a finite measurement and says nothing about limits.**

**Native ternary model (Paper proof; Finite certificate).** From ln 2 = 2 atanh(1/3) = Σ_{j≥0} 2/((2*j*+1)3²ʲ⁺¹), put *R*_J = 9^J Σ_{j<J} 2/((2*j*+1)3²ʲ⁺¹). Then

```math
R_0=0,\qquad R_{J+1}=9R_J+\frac{6}{2J+1},\qquad \frac{2}{3(2J+1)}<9^J\ln 2-R_J<\frac{3}{4(2J+1)} .
```

The denominator of *R*_J divides lcm{1, 3, …, 2*J*−1}. SB-01 and SB-03(a) hold verbatim in base 9 with *b* − 1 = 8, so the mean base-9 digit of ln 2 equals 8 (mean {*R*_J} − *W*_J) + *o*(1) with the wrap defined at the single integer boundary. The mean digit is one scalar; it is necessary but not sufficient for the frequencies of the nine base-9 digits. Verified: the recurrence for *J* ≤ 20, the sandwich for *J* < 120 by exact enclosure, and 150 base-9 digits and wrap indicators certified (725 assertions).

## 4. Circle control does not control first order (SB-04)

**Theorem SB-04 (Paper proof; Finite certificate).** Here *b* = 2. For every rational κ = *a*/*c* ∈ [0, 1/2) there is an explicit real *x*_κ and dyadic rationals *R*ₙ with

1. 0 < *b*ⁿ*x* − *R*ₙ < 1/(*n*+1) (so the circle distance is below 1/(*n*+1) and the errors are positive, as for ln 2),
2. the denominator of {*R*ₙ} divides 2^{*τ*ₙ} with 2^{*τ*ₙ} ≤ 4(*n*+1), a polynomial denominator,
3. (1/*N*) Σ{*R*ₙ} → 1/2, **yet**
4. *f*₁(*x*_κ) = 1/2 − κ exists, and *W*_N → κ.

So a perfectly balanced polynomial-denominator model with errors → 0 can sit on a number whose true digit frequency is *any* value in (0, 1/2].

*Construction.* Let *τ*ₙ = bitlength(*n*) + 1, with bitlength(0) = 0 so *τ*₀ = 1 (for *n* ≥ 1 this is ⌊log₂ *n*⌋ + 2), so that 2(*n*+1) ≤ 2^{*τ*ₙ} ≤ 4(*n*+1) for every *n* ≥ 0, and let the model be *R*ₙ = 2ⁿ·(truncation of *x* after *n* + *τ*ₙ places) − 2^{−*τ*ₙ}. Then 2^{−*τ*ₙ} ≤ *ε*ₙ < 2·2^{−*τ*ₙ} ≤ 1/(*n*+1), so the error is strictly positive and below 1/(*n*+1) (subtracting one last-place unit from the truncation), and a wrap occurs exactly when the *τ*ₙ digits *d*ₙ₊₁ … *d*_{n+*τ*ₙ} are all 0. Define *x*_κ by concatenating blocks *k* = 1, 2, …: block *k* has length 2*c k* and consists of *k* copies of a fixed word of length 2(*c*−*a*) with *c*−2*a* ones evenly spread (so its zero runs are bounded by some *r*₀) followed by 2*a k* zeros.

*Proof of 3 and 4.* Through block *k* the number of ones is (*c*−2*a*)*k*(*k*+1)/2 out of a prefix of length *c k*(*k*+1), and a partial block has length at most 2*c k* = *O*(√*N*), so *f*₁ → (*c*−2*a*)/(2*c*) = 1/2 − κ (including κ = 0). A position *n* wraps iff the next *τ*ₙ digits vanish. Inside the zero part of block *k* this holds for all but *τ*ₙ − 1 positions; a wrap can also start in the mix part only within the last *r*₀ positions before the zero part (because mix zero runs are shorter than *τ*ₙ for large *n*). So the wrap count through block *k* differs from the deliberate zero-block mass *a k*(*k*+1) by *O*(*k* log *k*), a bounded periodic mix run can contribute only at the interface once *k* is large, and incomplete blocks contribute *O*(*k*); hence *W*_N → *a*/*c* = κ (and *W*_N → 0 when κ = 0). By SB-03(a), mean {*R*ₙ} = mean *y*ₙ − mean *ε*ₙ + *W*_N → (1/2 − κ) − 0 + κ = 1/2, using SB-01 and *ε*ₙ ≤ 1/(*n*+1). ∎

*Finite certificate.* For κ = 0, 1/5, 1/3, 2/5 and 60 blocks (prefixes up to 18,260 digits) the script verifies, exactly and for every position, that 2^{−*τ*ₙ} ≤ *ε*ₙ < 1/(*n*+1), that wrap ⟺ *y*ₙ < {*R*ₙ} ⟺ the zero window, and the exact decomposition of §3. The finite measurements (mean {*R*ₙ} 0.4994, 0.4666, 0.4536, 0.4764; *W* 0.0001, 0.1662, 0.2867, 0.3765) approach the stated limits slowly, as the *O*(log *k*/*k*) loss predicts. **These are finite measurements, not evidence for the limits, which come from the proof above.**

**What the theorem says about ln 2.** Closeness of the model to the true orbit in circle distance, polynomial denominators and exact first-order balance of the *model* together do not determine *f*₁. The missing arithmetic information is the **boundary-hit density at the integer**, equivalently the zero-run structure of the true expansion. Any certificate of first-order balance for ln 2 must control it separately, as SB-03(b) states; equivalently a certificate can target the *difference* of the two means, (1/*N*) Σ{*R*ₙ} − *W*_N, directly. This sharpens the existing observation that the model adjustment *h*/(*n*+1) of `notes/complementary-models.md` can attain any target: such an adjustment moves mean {*R*ₙ} and *W*_N by the same amount.

## 5. Complement involution (SB-06)

**Theorem SB-06 (Paper proof; Finite certificate).** For non-*b*-adic *x*, the expansion digits satisfy *d*ₙ(1 − *x*) = *b* − 1 − *d*ₙ(*x*), *y*ₙ(1 − *x*) = 1 − *y*ₙ(*x*), *f*ₐ(*x*) = *f*_{b−1−a}(1 − *x*) and the base-2 orbit mean of 1 − *x* is 1 minus that of *x*. *Proof.* {−*u*} = 1 − {*u*} for non-integer *u*. ∎ Verified for all reduced *a*/*q* with odd *q* ≤ 301 in base 2, and bases 3, 5, 10 for *q* < 120 (358,522 assertions).

**Corollary SB-06a (involution barrier; Paper proof).** Any statistic *S* invariant under *x* ↦ 1 − *x* has *S*(*x*) = *S*(1 − *x*). A bound of the form *f*₁ ≤ *g* derived from invariant data alone for *x* applies to 1 − *x*, so it implies *f*₁(*x*) ≥ 1 − *g*. Hence **no argument that uses only complement-invariant information can prove a bias direction**: the admissible set of values of *f*₁ is invariant under *f*₁ ↦ 1 − *f*₁. That set can nevertheless exclude 1/2 when the invariant supplies a bias *magnitude*: SB-07 item 1 (odd order) gives |*f* − 1/2| ≥ 1/(2*T*) from the denominator alone. By contrast the interval *f*₁ ∈ [ν₀, 1 − ν₀] of SB-10 always contains 1/2.

## 6. Cyclotomic balance criterion for periodic models (SB-07)

Let *q* > 1 be odd, *a*/*q* reduced, *T* = ord_*q*(2), and let *f* be the frequency of 1 in the period of the binary expansion of *a*/*q*, so *f* = (number of ones)/*T*.

**Theorem SB-07 (Paper proof; Finite certificate).**

1. If *T* is odd then *f* ≠ 1/2, indeed |*f* − 1/2| ≥ 1/(2*T*), for every *a*.
2. The period is **self-complementary** (second half is the digitwise complement of the first, which forces *f* = 1/2 exactly) if and only if *T* is even and 2^{*T*/2} ≡ −1 (mod *q*), which holds if and only if *v*₂(ord_*p*(2)) = *v*₂(*T*) ≥ 1 for every prime *p* | *q*. This holds for every *a* coprime to *q* simultaneously.
3. For a prime power *q* = *p*ᵉ: *f* = 1/2 for all *a* if *T* is even; *f* ≠ 1/2 for all *a* if *T* is odd. This is a complete dichotomy.
4. In the self-complementary case freq(00) = freq(11) and freq(01) = freq(10); these two numbers remain free, so self-complementarity gives *f*₁ = 1/2 but **does not imply order-two normality**: 1/3 = (01)^∞ = 0.0101…₂ is self-complementary with freq(00) = 0, while 1/5 = 0.00110011…₂ is self-complementary and order-two normal.
5. The criterion is sufficient but not necessary for *f* = 1/2: among all 18,484 reduced pairs *a*/*q*, *q* ≤ 301 odd, 8,294 are self-complementary and 1,500 further pairs are balanced without being self-complementary (first: 11/63 = 0.001011001011…₂, *T* = 6, since 2³ = 8 ≢ −1 mod 63).

*Proof.* 1 is *f* = *k*/*T* with *T* odd. For 2, write *a*/*q* = *W*/(2^T − 1) with *W* the period integer, *T* = 2*m*, and *W* = *U*2^m + *V* with 0 ≤ *U*, *V* < 2^m. The halves are complementary (*V* = 2^m − 1 − *U*) iff *W* = (*U*+1)(2^m − 1), iff (2^m − 1) | *W*. Since *W* = *a*(2^m − 1)(2^m + 1)/*q* and gcd(*a*, *q*) = 1, this is *q* | 2^m + 1. For the prime-factor form: if 2^m ≡ −1 (mod *p*) then 2^m is a square root of 1 modulo *p*ᵉ that is −1 modulo *p*; the unit group modulo an odd prime power is cyclic, so it is −1 modulo *p*ᵉ. Modulo *p*: 2^m ≡ −1 iff ord_*p* | 2*m* and ord_*p* ∤ *m*, iff *v*₂(ord_*p*) = *v*₂(*T*) ≥ 1. 3 follows because in a cyclic group the only involution is −1. For 4, complementation swaps 00 and 11 and swaps 01 and 10, and cyclic words have equal counts of 01 and 10. ∎

**External input (not proved here).** Hasse (1966, [Math. Ann. 166](https://gdz.sub.uni-goettingen.de/id/PPN235181684_0166)): the primes with ord_*p*(2) odd have natural density 7/24, so the odd-order obstruction of item 1 applies to a positive proportion of primes (see also [Nature of the density, Theorem 1](https://link.springer.com/article/10.1007/s40574-024-00427-6)). Quoted, not re-verified here.

**Use for local models.** For a model whose relevant component is a complete periodic orbit of denominator *q*, item 1 gives a lower bound 1/(2*T*) on the first-order imbalance when *T* is odd (the universal inequality is attained across examples, for instance at 1/7, but can be strict for every numerator at a given denominator: for *q* = 23 the two orbits of length 11 have weights 4 and 7, imbalance 3/22 > 1/22), and item 2 gives exact balance with a one-line test. For ln 2 the large-prime shadows (*n*/2 < *p* ≤ *n*) of *R*ₙ are exactly {2^{*n*−*p*}/*p*}, a periodic doubling orbit, so SB-07 classifies the **complete** orbit period of each such shadow as balanced (self-complementary), imbalanced by at least 1/(2*T*) (odd order) or undetermined; a finite prefix of the orbit is not a complete period and gets no such classification.

## 7. Signed digits as an orbit-set statistic (SB-09, SB-10)

Let *x* ∈ (0, 1) be non-dyadic, *D*ⱼ the *j*-th binary digit of *x* and *e*ⱼ the *j*-th binary digit of 3*x* (the expansion of the fractional part {3*x*}). Put *F* = ⌊3*x*⌋ ∈ {0, 1, 2} and define the **head** (*s*₀, *s*₁) = (0, 0), (0, 1) or (1, 0) according as *F* = 0, 1 or 2, so that *s*₀ + *s*₁/2 = *F*/2 and every head digit lies in {−1, 0, 1}. (For *x* = 4/5 the unrestricted choice *s*₁ = *F* = 2 would leave the alphabet.) Put *s*ⱼ₊₁ = *e*ⱼ − *D*ⱼ ∈ {−1, 0, 1} for *j* ≥ 1 and

```math
A = [\tfrac16,\tfrac13)\cup[\tfrac23,\tfrac56),\qquad |A| = \tfrac13 .
```

**Theorem SB-09 (Paper proof; Finite certificate).**

1. *x* = *s*₀ + Σ_{*j*≥1} *s*ⱼ 2⁻ʲ. *Proof.* (3*x* − *x*)/2 = *x*, subtracting the two binary expansions; the truncated identity with remainder (*y*′_N − *y*_N)/2^{N+1} is checked exactly.
2. *s*ⱼ₊₁ ≠ 0 ⟺ *y*ⱼ₋₁ ∈ *A*. *Proof.* *D*ⱼ = [*y*ⱼ₋₁ ≥ 1/2] and *e*ⱼ = [{3*y*ⱼ₋₁} ≥ 1/2]; comparing ⌊2{3*y*}⌋ with ⌊2*y*⌋ gives exactly the half-open set *A*, by direct computation of the three intervals.
3. **Non-adjacency.** *y* ∈ *A* ⟹ {2*y*} ∈ [1/3, 2/3), which is disjoint from *A*; in fact 1_*A*(*y*ₙ) = 1_[1/3,2/3)(*y*ₙ₊₁) exactly. So the tail *s*₂, *s*₃, … has no two adjacent nonzero digits. The head does not break this: if *F* = 1 (*x* ∈ [1/3, 2/3)) then *s*₁ = 1 and *s*₂ = 0 because *x* ∉ *A*; if *F* = 2 then *s*₀ = 1, *s*₁ = 0; if *F* = 0 then *s*₁ = 0. For integers the expansion equals Reitwiesner's NAF: *s*ᵢ = bit_{i+1}(3*n*) − bit_{i+1}(*n*), checked for all *n* < 2¹⁴ against the classical algorithm and, for *n* < 2¹², against a dynamic-programming minimal signed weight.
4. **Injective charging, hence ν ≤ min(*f*₁, 1 − *f*₁).** Let *E*_N = #{*k* < *N* : *y*ₖ ∈ *A*}. If *y*ₖ ∈ [1/6, 1/4) the next three digits are 001, if *y*ₖ ∈ [1/4, 1/3) they are 010, if *y*ₖ ∈ [2/3, 3/4) they are 101, and if *y*ₖ ∈ [3/4, 5/6) they are 110. In each of the four cases the two digits at the places *k*+2, *k*+3 are 01 or 10: **every event at *k* has exactly one 0 and one 1 at those two places.** By 3, two events *k* < *k*′ have *k*′ ≥ *k* + 2, so their place pairs {*k*+2, *k*+3} and {*k*′+2, *k*′+3} are disjoint. Hence *E*_N is at most the number of ones, and at most the number of zeros, among the first *N* + 3 digits. This proves both bounds at once, including all endpoints: **the upper and lower densities ν of *E*_N/*N* satisfy ν ≤ *f*₁ and ν ≤ 1 − *f*₁ for every *x*.** Pointwise reflection 1_*A*(*y*) = 1_*A*(1 − *y*) fails exactly at the four endpoints 1/6, 1/3, 2/3, 5/6, each of which enters the alternating cycle {1/3, 2/3} within one further step (1/6 → 1/3, 5/6 → 2/3); the cycle has one point in *A* (2/3) and one outside, so ν(*x*) = ν(1 − *x*) holds for every non-dyadic *x* (the direct 0 and 1 charges above cover the endpoints).
5. **Transition lemma.** An event at *k* has a non-constant prefix (001, 010, 101 or 110), so there is a transition *d*ⱼ ≠ *d*ⱼ₊₁ with *j* ∈ {*k*+1, *k*+2}; map the event to the first such *j*. By 3, two events *k* < *k*′ have *k*′ ≥ *k*+2, so their first transitions satisfy *j*′ ≥ *k*′+1 ≥ *k*+3 > *j*; the map is injective. Hence *E*_N ≤ (number of transitions among the first *N*+3 digits), and ν ≤ *f*₀₁ + *f*₁₀ (upper and lower densities).
6. **L-normality.** If every word of length *L* has frequency 2⁻ᴸ, the frequency of *A* lies between the numbers of level-*L* dyadic cells inside and meeting *A*, times 2⁻ᴸ, so |ν − 1/3| ≤ 4·2⁻ᴸ. This coarse bound is vacuous at *L* = 1. It is not sharp: `GF-44` Theorem 1.7 gives the sharper order-*L* lower density ḡ_L (already 1/4 at *L* = 2).

*Finite certificate.* All 32,738 periodic words of period ≤ 14: (1)–(3), ν ≤ min(*f*₁, 1 − *f*₁), the transition bound *E* ≤ (number of cyclic transitions) and the involution equality are verified exactly, and for the 2,190 periodic words with no two adjacent ones, ν = *f*₁ exactly (so the charging bound is attained). The verifier now checks the repaired head and the signed alphabet and non-adjacency of the full sequence (*s*₀, *s*₁, *s*₂, …) on 300 random periodic points and on 1/6, 1/3, 2/3, 5/6, 4/5 and other rationals; that 1_*A* is reflection-symmetric at every rational *r*/*M* (*M* ≤ 180) except exactly the four endpoints; the one-0-one-1 charge and the disjointness of the place pairs for every event of every periodic word; and the involution equality ν(*x*) = ν(1 − *x*) over **all** periodic words, with no skip of the alternating cycle. The cyclic de Bruijn numbers of order *L* = 2, …, 8 (exactly *L*-normal) have *E*/*T* = 2/4, 3/8, 5/16, 10/32, 21/64, 42/128, 85/256, so |3*E* − *T*| = 2, 1, 1, 2, 1, 2, 1 — far inside the bound 12, which is a finite observation, not a theorem (the true rate for de Bruijn orbits is not claimed).

**Theorem SB-10 (first-order intervals from signed-digit weight; barrier) (Paper proof).**

(a) *Interval.* lim inf *f*₁ ≥ lim inf ν and lim sup *f*₁ ≤ 1 − lim inf ν. So a proved lower bound ν ≥ ν₀ gives *f*₁ ∈ [ν₀, 1 − ν₀] (for the lim inf and lim sup), and by item 6 such a bound follows from lower bounds on the frequencies of the words indexing the level-*L* dyadic cells contained in *A* (their total is at least 1/3 − 4·2⁻ᴸ when each has the correct frequency).

(b) *Sharpness.* Both endpoints are attained. If *x* has no adjacent ones, then each one at a place *j* ≥ 2 has a preceding 0 and a following 0, so *y*_{j−2} begins 010 and lies in [1/4, 1/3]; it lies in *A* unless its tail is exactly the alternating tail (value 1/3), after which ν = *f*₁ = 1/2 anyway. So ν = *f*₁. Complementation gives ν = 1 − *f*₁ for numbers without adjacent zeros.

(c) *Barrier (precisely what the event density does not control).* An **upper** bound on ν places no restriction on *f*₁: concatenate blocks *k* = 1, 2, … consisting of ⌊(1−*p*)*k*⌋ zeros followed by ⌊*p k*⌋ ones. For 0 < *p* < 1 this has *f*₁ = *p* and event density 0 (2*K* transitions among ~*K*²/2 digits, so ν = 0 by item 5); at *p* = 0 or 1 use one digit of the minority symbol per growing block. A **lower** bound on ν alone permits *f*₁ = 1/2, since the alternating orbit (01)^∞ = 0.0101…₂ realises the maximum event density 1/2 with *f*₁ = 1/2; so the interval [ν₀, 1 − ν₀] of (a) always contains 1/2 and no event-density lower bound can exclude exact simple normality. (The example (0^m 1^m)^∞ has *f*₁ = 1/2 and ν = 1/*m*, also checked for *m* = 2, …, 20.) The information missing in these statements is the *direction* of the imbalance (SB-06a): a complement-invariant argument cannot supply it, though an invariant bias *magnitude* can exclude 1/2 (SB-07 item 1).

*Relation to Phase 22–23 and `GF-44`.* The repository's NAF results bound the minimal signed width of integer prefixes from below, and `GF-44` already identifies the signed-weight statistic of a real with a middle-interval orbit count. SB-09/SB-10 add the explicit digit-by-digit product derivation of the NAF digit set as a union of two half-open intervals with non-dyadic endpoints, and the charging sandwich *f*₁ ∈ [ν, 1 − ν] for the *binary* digit. Priority is provisional.

## 8. Track B: finite-family decomposition and carry synthesis (SB-11, SB-12, SB-08)

**Theorem SB-11 (pair-complement family; Paper proof; Finite certificate).** Let *x* = Σₙ *e*ₙ 4⁻ⁿ with *e*ₙ ∈ {1, 2}; equivalently every aligned pair of binary digits is 01 or 10 (*ε*ₙ = 0 ↔ 01, *ε*ₙ = 1 ↔ 10). Write *x* = 1/3 + *B* with *B* = Σ *ε*ₙ4⁻ⁿ, *ε*ₙ ∈ {0, 1} arbitrary.

1. *x* is simply normal in base 2, with exactly *m* ones among the first 2*m* digits (and an *O*(1) error at odd prefixes), for **every** ε. The family is uncountable and contains Liouville numbers (ε the indicator of {*k*!} gives 1/3 plus a Liouville number) and numbers that are not 2-normal (item 3).
2. **Exact carry cancellation.** In 1/3 + *B* the carry from the low bit to the high bit in pair *i* is exactly *ε*ᵢ and the carry out of the pair is 0. At 2*m* digits the added digit mass of *B* and the carry mass are both Σ_{*i*≤*m*} *ε*ᵢ, whether or not this sequence has a density; so the digit mass of *x* is exactly *m*. When the density of ε exists, *f*₁(*B*) = (density of ε)/2 equals the carry density γ and *f*₁(*x*) = 1/2 + *f*₁(*B*) − γ = 1/2 (SB-02 with *k* = 2).
3. **Order two (exact criterion).** In *m* pairs let *r*_m = #{*i* < *m* : *ε*ᵢ = *ε*ᵢ₊₁} count repeats. The internal windows at the pairs are 01 (for *ε* = 0) and 10 (for *ε* = 1); the *m* − 1 cross windows, formed by the last digit of pair *i* and the first of pair *i*+1, are 00 or 11 exactly at changes *ε*ᵢ ≠ *ε*ᵢ₊₁ and 10 or 01 at repeats. Hence, exactly, #00 + #11 = *m* − 1 − *r*_m and #01 + #10 = *m* + *r*_m, and |#00 − #11| ≤ 1 because changes alternate in direction. **The pair-complement number *x* is order-two normal if and only if *r*_m = *o*(*m*)**, i.e. *ε* has zero repeat density. Necessity: order-two normality needs #00 + #11 ∼ *m*. Sufficiency: with *r*_m = *o*(*m*) almost all runs of *ε* have length 1, so the ones of *ε* number *m*/2 + *o*(*m*), the internal windows give *m*/2 + *o*(*m*) each of 01 and 10, only *o*(*m*) cross windows are of those types, and each of the four 2-block frequencies is 1/4. *Eventual alternation is not required*: flipping the alternating sequence *ε*ₜ = (*t* mod 2) ⊕ [*t* is a positive square] has repeats exactly beside the squares, *r*_m = *O*(√*m*), is not eventually periodic (so *x* is irrational), and is order-two normal. Order two is destroyed by a positive repeat density. Simple normality is bought entirely by the pair constraint.
4. **Other bases.** In every base *b*, pairs (*d*, *b*−1−*d*) force *f*ₐ = *f*_{b−1−a} for all *a*, equality *within each complementary digit class*, and for odd *b* the middle digit (*b*−1)/2 is a class of its own. For *b* > 2 the relative masses of **distinct classes stay free** (for example repeating (0, *b*−1) gives *f*₀ = *f*_{b−1} = 1/2 and every other digit absent; for *b* = 3 the pair (1, 1) is allowed). So exact simple normality follows from the pair mechanism only for *b* = 2, where there is a single class; the script checks *b* = 3, 4, 5.

*Proof of 1–3.* The pair digit is 01 or 10, hence one 1 per pair. *A* = 1/3 has pair digit 01 and *B* has pair digit 00 or 01; the sum of pair digits is at most 2 < 4, so no carry leaves the pair, and a carry occurs inside the pair exactly when *ε*ₙ = 1. The window counts of item 3 are read off the pair strings as described. ∎ Verified on 300 random strings of 5 to 40 pairs (decomposition, column addition, exact digit-mass law, carry total = Σ*ε*ₙ = Hamming weight of *B*, every pair in {01, 10}) and now, for every one of those strings plus 20 further strings of 200 pairs, the exact cross-pair identities #00 + #11 = *m* − 1 − *r*_m, |#00 − #11| ≤ 1 and #01 + #10 = *m* + *r*_m; the sparse-flip regression at *m* = 50, 400 and 3000 (repeat positions exactly beside the squares, *r*_m ≤ 2⌊√*m*⌋ + 2, each 2-window count within *r*_m + 2 of its mean; finite measurements, e.g. *m* = 3000 has 107 repeats and 00, 01, 10, 11 counts 1446, 1554, 1553, 1446 of 5999); and the class-equality and class-freedom checks in bases 3, 4, 5.

*Corollary (a decomposition that works, and why it does not generalise).* The synthesis succeeds because the biased component sits in the *low bit of a pair* and the unbiased component fills the high bit, so carries are *local to a pair* and equal in number to the ones of *B*. SB-02a shows that no decomposition with all pieces of total density below 1/2 can work, so the cancellation must be a carry. The pair mechanism is the minimal exactly solvable instance that I found; I make no claim that it is the only one.

**Theorem SB-12 (multi-carry law; Paper proof; Finite certificate).** This is SB-02(c) specialised to integers: *S*_b(Σ*A*ᵢ) = Σ*S*_b(*A*ᵢ) − (*b* − 1)·(total carry value), with the carry computed by column addition. It implies *S*_b(*m*+*n*) ≤ *S*_b(*m*) + *S*_b(*n*) with equality iff no carry. Verified for 400 random integer tuples in bases 2 and 10 (800 assertions).

**SB-08 (independent re-check of prior art; Finite certificate).** For 1 ≤ *n* ≤ 260: (i) {*R*ₙ} = {Σ_{p} ρ_p(*n*)}, where ρ_p(*n*) is the *p*-primary part of *R*ₙ in ℚ/ℤ (the CRT carry decomposition; the integer defect *C*ₙ = Σ_p ρ_p − {*R*ₙ} is the *CRT carry*); (ii) for every odd prime *p* with *p*² > *n* and *p* ≤ *n*, with *m* = ⌊*n*/*p*⌋, ρ_p(*n*) = (2^{*n*−*m*} *R*_m mod *p*)/*p*, a consequence of Fermat's little theorem (2^{*p*} ≡ 2). Both statements are the Phase 24 Track E1 band collapse; the script re-derives them exactly (7,086 assertions) and the finite check is not a new result.

## 9. Summary of results and evidence labels

| ID | Statement | Label |
| --- | --- | --- |
| SB-01 | Σ *d* = (*b*−1) Σ *y* + *y*₀ − *y*_N; base-2 *f*₁ equals the orbit mean | Paper proof + Finite certificate |
| SB-02 | *k*-fold wrap law, exact column carry law, carry-conservation of digit mass, sparse-sum barrier | Paper proof + Finite certificate |
| SB-03 | Exact model-wrap decomposition; boundary-hit sandwich; ln 2 simple normality ⟺ mean {*R*ₙ} − *W*_N → 1/2; equidistribution of the model ⟹ no wrap; base-9 native model | Paper proof + Finite certificate |
| SB-04 | Sharp family (*b* = 2): perfectly balanced polynomial-denominator model with vanishing circle error on a number with *f*₁ = 1/2 − κ | Paper proof + Finite certificate |
| SB-06 | Complement law; involution barrier (no bias direction from invariant data; invariant magnitudes can still exclude 1/2) | Paper proof + Finite certificate |
| SB-07 | Binary two-block Midy-type criterion: self-complementary periods ⟺ 2^{*T*/2} ≡ −1 ⟺ *v*₂ criterion; odd order ⟹ |*f* − 1/2| ≥ 1/(2*T*); prime-power dichotomy; sufficiency not necessity; no order-two normality implied | Paper proof + Finite certificate; Hasse density External input |
| SB-09 | NAF digit set = {*y* ∈ *A*} with repaired head (overlaps `GF-44`); non-adjacent; injective 0/1 charging ν ≤ min(*f*₁, 1 − *f*₁); transition lemma; |ν − 1/3| ≤ 4·2⁻ᴸ | Paper proof + Finite certificate; priority provisional |
| SB-10 | *f*₁ ∈ [ν₀, 1 − ν₀] from ν ≥ ν₀; sharp; an event-density lower bound cannot exclude simple normality, an upper bound constrains nothing | Paper proof + Finite certificate |
| SB-11 | Pair-complement family: exact simple normality (*b* = 2), exact carry cancellation, order two ⟺ zero repeat density | Paper proof + Finite certificate |
| SB-12 | Multi-component digit-mass law for integers | Paper proof + Finite certificate |
| SB-08 | CRT carry decomposition and Fermat renormalisation | Finite certificate (prior art: Phase 24 E1) |

Nothing above is Kernel-verified or a Lean-supported paper proof.

## 10. Answers to the assignment questions

1. **Can a two-sided digit-mass/signed-digit inequality on complementary representations of *x* and 1 − *x* give new first-order intervals?** Only in one precise form: SB-10 gives *f*₁ ∈ [ν₀, 1 − ν₀] from a lower frequency of the NAF event set (this overlaps `GF-44`), and the interval is sharp. An event-density **lower** bound alone permits *f*₁ = 1/2 (the alternating orbit), so it cannot exclude exact simple normality, and an event-density **upper** bound alone places no restriction on *f*₁. By SB-06a a complement-invariant argument cannot choose a bias direction, although an invariant bias magnitude (SB-07 item 1) can exclude 1/2. No argument from simple normality alone controls ν (it ranges over [0, 1/2] for exactly balanced numbers).
2. **Exact simple normality for a natural constructed or semi-classical family?** SB-11 (pair-complement numbers) and SB-07 (periodic models with self-complementary period) give *exact* balance; the first contains nonnormal and Liouville numbers, and its order-two criterion (zero repeat density, not eventual alternation) shows exactly what the mechanism can and cannot give. No classical constant (ln 2, ln 3, *e*, 1/*e*, π, BC-24, reciprocal Fibonacci) gains a new result.
3. **Wrap-event cancellation.** SB-03 states the exact criterion; SB-04 shows circle-distance control, polynomial denominators and a perfectly balanced model together do not control first order, with the failure quantified by the wrap density at the integer boundary. The claim "(1/*N*) Σ({*R*ₙ} − *c*ₙ) → 1/2 for ln 2", with *c*ₙ the wrap indicator, is equivalent to simple normality of ln 2 and is not proved. For a sum *x* = *A* + *R* the corresponding exact mean identity is SB-02(c) with *k* = 2 (digit mass of the sum = sum of digit masses minus the mean carry), which is an identity, not a proof of any limit; I did not use the assignment's notation *v*ₙ since its definition is not in this repository's notes.
4. **Multiplicative, *p*-adic and base-change decompositions.** The native ternary model of ln 2 is given in §3 with its error bounds and the denominator divisibility, and the *p*-primary/CRT decomposition is re-verified in SB-08; both are exact decompositions without a new distributional conclusion. The unresolved step in each is the same as in SB-03: control of the mean of the shadow components *and* of the integer-boundary wrap/carry density.

## 11. Engine- and Lean-ready specifications

Everything below is a specification, not a compiled artifact. The Lean statements have **not** been type-checked.

**Engine predicates (implemented and tested in the script).**

- `balance_class(q)` for odd *q* > 1 returns `odd-order` (imbalance ≥ 1/(2*T*) for every numerator), `self-complementary` (exact balance for every numerator, computed from `pow(2, T//2, q) == q-1`) or `even-not-self-complementary`. It costs one multiplicative-order computation and one modular exponentiation, and can filter the denominators of Track T4/T5 rational-orbit certificates. Tested for all odd *q* < 200.
- `wrap_certificate(rho, n)` returns `wrap`, `no-wrap` or `undecided` from 1/(*n*+2) < *ε*ₙ < 1/(*n*+1); it is the exact trichotomy of SB-03(c) and needs only {*R*ₙ} as a rational.
- NAF-event test for a rational orbit point *r*/*M*: (6*r* ≥ *M* ∧ 3*r* < *M*) ∨ (3*r* ≥ 2*M* ∧ 6*r* < 5*M*); the per-period count is ν and gives the interval of SB-10(a).

**Lean statements to formalise (candidates, in order of value).**

```lean
-- SB-01
theorem orbit_digit_mass (b : ℕ) (hb : 2 ≤ b) (x : ℝ) (N : ℕ) :
    ∑ n in Finset.range N, ⌊(b : ℝ) * Int.fract ((b : ℝ)^n * x)⌋
      = (b - 1 : ℝ) * ∑ n in Finset.range N, Int.fract ((b : ℝ)^n * x)
        + Int.fract x - Int.fract ((b : ℝ)^N * x)

-- SB-03(a): model wrap decomposition
theorem fract_add_wrap (u e : ℝ) (he0 : 0 ≤ e) (he1 : e < 1) :
    Int.fract (u + e) = Int.fract u + e - (if 1 ≤ Int.fract u + e then 1 else 0)

-- SB-07: self-complementary iff 2^m ≡ -1
theorem selfCompl_iff (q m : ℕ) (hq : Odd q) (hm : 2^(2*m) ≡ 1 [MOD q]) :
    (q ∣ 2^m + 1) ↔ (period word of a/q is its own complement after m places)

-- SB-09 item 4: injective charging, i.e. nafEvents N ≤ ones (N+2)
```

Priority for formalisation: `orbit_digit_mass` and `fract_add_wrap` (a few lines each), then the charging lemma (a finite case analysis on four prefixes plus the non-adjacency fact).

## 12. Open problems and limits of this work

- **Open (Objective 1):** simple normality of ln 2 in base 2. SB-03 reduces it to two quantities (the mean of the rational orbit and the integer-boundary wrap density); neither is controlled.
- **Open:** a proof that the wrap density *W*_N of the ln 2 model tends to 0 (it would reduce first-order balance to the mean of {*R*ₙ}, by SB-03(b)). Finite data (5 wraps among 320 positions, with one index undecided by the sandwich) are finite measurements only.
- **Open:** whether any numerators-with-denominator-*q* certificate can make the lower bound ν ≥ ν₀ of SB-10 effective for a classical constant; this needs an effective positive lower frequency of the event set (for instance an effective *L*-block statistic with the `GF-44` order-*L* bound), i.e. *D*⁻ > 0-type information.
- **Not claimed:** the exact rate in the de Bruijn observation (|3*E* − *T*| ≤ 2 for *L* ≤ 8), the Hasse density (external, quoted from memory), and minimality of the real-number NAF-type expansion (SB-09 proves non-adjacency and the weight bound against the binary expansion, not Reitwiesner minimality for reals; `GF-44` handles the minimal signed weight).

## 13. Reproduction

```sh
python -B scripts/phase44_balance_families_sonnet.py
git diff --check
```

Both exit with code 0. The script prints per-section assertion counts and the finite measurements quoted above.
