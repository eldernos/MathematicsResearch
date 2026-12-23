# Phase 80 · Package D · Algebraic families, powers and the golden mean

*Wave 1 builder note, base commit `63decaf191c64a138313b4275d2ddebb36ac5ca3` (branch `t3/phase80-algebraic-golden-bases`). Every new claim here is **Open** until human review; no cross-model review has happened yet, and when one does it is not independent human peer review. Nothing outside `notes/phase80/Bases/` is changed, no registry identifier is assigned, and no Lean file is added.*

Files: this note, [check_bases80.py](check_bases80.py) (exact checker, stdlib only, no `assert`, 223 output lines) and [expected_output.txt](expected_output.txt) (LF endings). There are no separate input files: every input is a constant inside the checker.

**What this note does.** It tests two experiments that the Phase 79 note [Bases](../../phase79/Bases/README.md) left open.

1. *Height experiment.* The family of square roots β = √(*p*/*q*) of reduced fractions has counting exponent 2 against 1 for the rational translates of Phase 79. Its score is the *restricted* irrationality exponent of *x*², and the restriction (no rational squares) is real: a designed example has all of its exponent carried by rational squares.
2. *Golden-mean experiment.* The naive analogue of [GF-589](../../../NormalityChecker/Phase78Multipliers.lean#L63) is false at β = φ in both of its natural forms (raw powers, greedy orbit). Two restricted analogues are proved, with polynomial instead of linear loss, and a third with the linear constant holds almost everywhere.

Throughout, *I* = [*a*, *b*] ⊂ (1, ∞) is a compact interval with *a* < *b*, "reduced" means lowest terms, *H* is the height of the primitive minimal polynomial (largest absolute coefficient), and ‖*t*‖ is the distance from *t* to the nearest integer. Evidence labels follow `AGENTS.md`; each claim carries exactly one, and the checker section that supports it is named separately.

## 0. Claims at a glance

| # | Claim | Label | Checker |
| --- | --- | --- | --- |
| D1 | For *F*(*I*) = {√(*p*/*q*)}: density, unique reduced representation, primitive minimal polynomial *q**X*² − *p*, height *p*, and *N*<sub>*F*</sub>(*T*) = (3/π²)(*a*<sup>−2</sup> − *b*<sup>−2</sup>)*T*² + *O*(*T* log *T*) | Paper proof | §1, §2 |
| D2 | The score of *F* at *x* is μ<sub>sq</sub>(*x*²), the exponent of rational approximation of *x*² by non-squares | Paper proof (elementary reformulation) | §4 |
| D3 | No two positive rational *ℓ*-th powers are Farey neighbours; so consecutive convergents are never both squares, and μ<sub>sq</sub>(*y*) ≥ 2 for irrational *y* | Paper proof | §3 |
| D4 | An exceptional subsequence of rational squares can carry the whole exponent: for *x* = 1 + Σ 10<sup>−*k*!</sup>, μ(*x*²) = ∞ but μ<sub>sq</sub>(*x*²) ≤ 3; and *S*<sup>*F*</sup> = ∞ is realised with non-squares only | Paper proof | §5 |
| D5 | *S*<sup>*F*</sup>(*x*) = 1 if *x*² ∈ ℚ; = 2 for almost every *x*; ≥ 2 whenever *x*² is irrational | Paper proof | §4 |
| D5′ | *S*<sup>*F*</sup>(*x*) = 2 when *x*² is algebraic irrational (Roth) and for *x* = e (Euler's continued fraction of e²) | External input | §4 |
| D6 | Higher roots (*p*/*q*)<sup>1/*k*</sup>: Capelli irreducibility criterion, height after reduction, uniqueness, counting exponent 2 for every *k*, neighbour lemma fails for composite *k* (8/1, 9/1) | Paper proof | §1, §3, §6 |
| D7 | Reflecting upper approximants pairs working bases *A* − β ∈ *A* − *F* strictly with the reflected target *A* − *x*, computing the unchanged two-sided score *S*<sup>*F*</sup>(*x*) (heights within *K*(2, *A*), counting exponent 2); allowing *A* − *F* as approximants to *x* itself enlarges the score to max(μ<sub>sq</sub>(*x*²), μ<sub>sq</sub>((*A* − *x*)²)), which strictly increases at *x* = √2, *A* = 3 (1 → 2) | Paper proof | §1 |
| D8 | Golden mean: greedy map, admissible words, endpoint convention, Parry density, exact cylinder masses μ[*w*] = φ<sup>3−*n*−[*w*₁=1]−[*w*<sub>*n*</sub>=1]</sup>/(φ+2) | Paper proof | §7 |
| D9 | Orbit iteration ≠ reduction: *T*ⁿ*x* = φⁿ*x* − *P*ₙ with *P*ₙ ∈ ℤ[φ], and *T*(*M*ₘ*x*) − *M*ₘ(*T**x*) ≡ −φ⌊*m**x*⌋ (mod 1) | Paper proof | §8 |
| D10 | The naive GF-589 analogue is false at φ: (i) powers, every *x* ∈ ℚ(√5); (ii) orbit, every terminating *x*; (iii) orbit, non-terminating *x* = (φ − 1)/2 at *Q* = 5 | Paper proof | §9 |
| D11 | Restricted analogues: G1 (powers, *x* ∉ ℚ(√5), constant 1/(3*Q*²), sharp in the hypothesis); G2 (orbit, infinitely many digits 1, constant 1/(9*Q*⁴)); G3 (orbit, almost every *x*, constant 1/(4*Q*)) | Paper proof (G1, G2); External input for ergodicity/Birkhoff (G3) | §9, §10 |
| D12 | For Lebesgue-almost every *x*, digit-word frequencies are the Parry masses μ[*w*], not 2<sup>−*n*</sup> | External input (Rényi, Parry, Birkhoff) | §7, §10 |
| D13 | Neither Lemma R (rational base) nor a raw power orbit gives a greedy β-shift theorem | Paper proof (non-implication, §8) | §8 |
| D14 | Parry-normality of integer multiples of a Parry-normal number, joint tails, sharp exponents in G1 and G2, μ<sub>sq</sub> for composite *k*, exact value of μ<sub>sq</sub> in the §5 example | Open | — |

Inherited (not re-proved): window lemma and zero-run formula (E1, E2), reflection height constant *K*(*d*, *A*) (E3), score identity σ − *e* → 0 (Proposition 3), counting restriction (Proposition 7, E10), translate family (E7), the φ counterexample to the GF-589 conclusion at *x* = φ and Lemma R (E8). The checker reproduces the translate counts 32, 307, 3 051, 30 557 of Phase 79 before using the translate family.

## 1. The square-root family (D1, D7)

Let *F*(*I*) = {√(*p*/*q*) ∈ *I* : *p* > *q* ≥ 1, gcd(*p*, *q*) = 1, *p* and *q* not both perfect squares}. Since gcd(*p*, *q*) = 1, the ratio *p*/*q* is a rational square exactly when both *p* and *q* are squares, equivalently when *pq* is a square. These are the ratios whose root is rational, and they are excluded.

**Proposition 1.**
(a) *F*(*I*) is dense in *I*. (b) β ↦ β² = *p*/*q* is injective, so the reduced representation (*p*, *q*) of β is unique. (c) The primitive minimal polynomial of β is *q**X*² − *p*, and *H*(β) = max(*p*, *q*) = *p*. (d) *N*<sub>*F*</sub>(*T*) = #{β ∈ *F*(*I*) : *H*(β) ≤ *T*} = *c*<sub>*I*</sub>*T*² + *O*(*T* log *T*) with *c*<sub>*I*</sub> = (3/π²)(*a*<sup>−2</sup> − *b*<sup>−2</sup>). (e) With *N*<sub>*T*</sub>(*T*) the count of Phase 79 translates *p*/*q* + √2 in *I*, *N*<sub>*T*</sub>(*T*) ≤ (*b* − *a* + 1)*T*; hence *N*<sub>*F*</sub>(*T*)/*N*<sub>*T*</sub>(*T*) ≥ *c T* for large *T*.

*Proof.* (a) In any interval of positive length, the rationals *m*/ℓ with ℓ prime and ℓ ∤ *m* are dense as ℓ → ∞, and such a fraction is a non-square because its denominator ℓ is not a square; take square roots, a homeomorphism of [*a*², *b*²] onto *I*. (b) β > 0 and β² = *p*/*q* in lowest terms. (c) The roots ±√(*p*/*q*) are irrational for a non-square ratio, so *q**X*² − *p* has no rational root and is irreducible; gcd(*q*, *p*) = 1 makes it primitive; *p* > *q* gives the height. (d) Put *A* = *a*², *B* = *b*² and *c* = *a*⁻² − *b*⁻². The number of integers *q* in [*p*/*B*, *p*/*A*] is *c* *p* + θ with |θ| ≤ 1, so *N*₀(*P*) = #{(*p*, *q*) : *p* ≤ *P*, *A* ≤ *p*/*q* ≤ *B*} = *c* *P*²/2 + *O*(*P*). Writing each pair as *d*(*p*′, *q*′) with coprime (*p*′, *q*′) and using Möbius inversion, the coprime count is Σ<sub>*d*≤*T*</sub> μ(*d*)*N*₀(⌊*T*/*d*⌋) = (*c*/2)*T*² Σ μ(*d*)/*d*² + *O*(*T* log *T*) = (3*c*/π²)*T*² + *O*(*T* log *T*). The excluded pairs (*u*², *v*²) with *u*² ≤ *T* number at most *T*. (e) Phase 79 §5.3 proves *N*<sub>*T*</sub>(*T*) ≤ (*b* − *a* + 1)*T* for every interval [*a*, *b*]; divide. ∎

*Checker §1–§2.* All 27 397 reduced pairs with *p* ≤ 300 (27 302 non-square): "ratio is a square ⇔ *pq* is a square", discriminant 4*pq* a non-square exactly for the non-square ratios, primitivity, and injectivity. On *I* = [3/2, 3] (1/π² = 0.101321):

| *T* | *N*<sub>*F*</sub>(*T*) | *N*<sub>*F*</sub>/*T*² | *N*<sub>*T*</sub>(*T*) | *N*<sub>*T*</sub>/*T* | *N*<sub>*F*</sub>/*N*<sub>*T*</sub> |
| --- | --- | --- | --- | --- | --- |
| 10² | 1 007 | 0.10070 | 24 | 0.2400 | 41.96 |
| 10³ | 101 296 | 0.10130 | 231 | 0.2310 | 438.51 |
| 10⁴ | 10 131 496 | 0.10131 | 2 278 | 0.2278 | 4 447.54 |
| 10⁵ | 1 013 206 771 | 0.10132 | 22 766 | 0.2277 | 44 505.26 |

The Möbius count equals a brute-force count of non-square reduced pairs for *T* = 60, 200, 400, and *N*<sub>*T*</sub> ≤ (*b* − *a* + 1)*T* is checked in every row by exact integer comparison. The exponent comparison is therefore 2 against 1 at matched height *H*; the ratio grows like *T*: *N*<sub>*T*</sub>/*T* settles near 0.2277 and *N*<sub>*F*</sub>/(*N*<sub>*T*</sub>*T*) near 0.445 = *c*<sub>*I*</sub>/0.2277.

**Reflection (D7).** For β > *x* the Phase 79 recipe reflects by *t* ↦ *A* − *t* with an integer *A* > *x* + 1 and uses the working base *A* − β to expand the **reflected target** *A* − *x* (Lemma 1′). For β = √(*p*/*q*), the reflected primitive polynomial is *q**X*² − 2*A**q**X* + (*qA*² − *p*) with non-zero linear coefficient, so *A* − β is a quadratic irrational that is **not** a square root of a rational. The admissible family of working bases is therefore *enlarged* from *F* to *F* ∪ (*A* − *F*). Two distinct quantities must be separated: (i) pairing working bases *A* − β ∈ *A* − *F* strictly with the reflected target *A* − *x* computes the unchanged two-sided Diophantine score *S*<sup>*F*</sup>(*x*) = max(*S*<sup>*F*,−</sup>(*x*), *S*<sup>*F*,+</sup>(*x*)) (with heights within the Lemma 2 constant *K*(2, 3) = 13: *H*(3 − β)/*H*(β) ∈ [2/5, 1591/200] ⊂ [1/13, 13] for every non-square pair with *p* ≤ 200 in checker §1, counting exponent 2, and σ − *e* → 0 on both sides; using only the lower window gives only the lower one-sided exponent *S*<sup>*F*,−</sup>(*x*)); (ii) by contrast, allowing elements of *F* ∪ (*A* − *F*) as *approximants to x itself* enlarges the score to max(μ<sub>sq</sub>(*x*²), μ<sub>sq</sub>((*A* − *x*)²)), which strictly increases at *x* = √2, *A* = 3 from *S*<sup>*F*</sup>(√2) = μ<sub>sq</sub>(2) = 1 to *S*<sup>*F*∪(3−*F*)</sup>(√2) = max(μ<sub>sq</sub>(2), μ<sub>sq</sub>(11 − 6√2)) = 2.

## 2. The score and the restricted irrationality exponent (D2)

For *x* ∈ (*a*, *b*) let *S*<sup>*F*</sup>(*x*) = limsup (−log|*x* − β|/log *H*(β)) over β ∈ *F*(*I*), β ≠ *x*, *H*(β) → ∞. By Phase 79 Proposition 3 the zero-run score σ = *L* log β/log *H* (working base β, *L* the fractional zero run after `10.`) has the same limsup.

For real *y*, define the **restricted irrationality exponent**

μ<sub>sq</sub>(*y*) = limsup<sub>*q*→∞</sub> (−log|*y* − *p*/*q*|/log *q*) over reduced *p*/*q* ≠ *y* with *p*/*q* not the square of a rational,

and μ(*y*) the same limsup over all reduced *p*/*q* ≠ *y*. Then μ<sub>sq</sub> ≤ μ; the exact match *p*/*q* = *y* and all rational squares are excluded.

**Theorem 2.** *S*<sup>*F*</sup>(*x*) = μ<sub>sq</sub>(*x*²) for every *x* ∈ (*a*, *b*).

*Proof.* With *y* = *x*², *x*² − *p*/*q* = (*x* − β)(*x* + β). Here *x* + β ∈ [2*a*, 2*b*], so −log|*x* − β| = −log|*y* − *p*/*q*| + *O*(1). Also *p*/*q* ∈ [*a*², *b*²] gives *H* = *p* ∈ [*a*²*q*, *b*²*q*], so log *H* = log *q* + *O*(1). Both logarithms tend to infinity, so the limsups agree. Rationals *p*/*q* with |*y* − *p*/*q*| larger than the distance from *y* to the endpoints of [*a*², *b*²] have exponent at most log(1/δ)/log *q* → 0 and do not affect a limsup that is non-negative. ∎

This is a reformulation of rational approximation of *x*²; it adds no information about digits (the "strongest objection" of Phase 79 applies in full).

## 3. Two powers are never neighbours (D3)

**Lemma 3.** Let ℓ ≥ 2 and let *a*, *b*, *c*, *d* be positive integers. Then *c*^ℓ *b*^ℓ − *a*^ℓ *d*^ℓ ≠ ±1.

*Proof.* Put *X* = *cb*, *Y* = *ad*. If *X* = *Y* the difference is 0. Otherwise say *X* > *Y* ≥ 1; then *X*^ℓ − *Y*^ℓ ≥ (*Y* + 1)^ℓ − *Y*^ℓ ≥ 1 + ℓ ≥ 3. For ℓ = 2 this is the identity (*cb* − *ad*)(*cb* + *ad*) with *cb* + *ad* ≥ 2. ∎

**Corollary 3.** Two positive rationals that are Farey neighbours (|*p*′*q* − *pq*′| = 1) are never both perfect ℓ-th powers. In particular two consecutive convergents *p*ₙ/*q*ₙ, *p*ₙ₊₁/*q*ₙ₊₁ of a real *y* > 1 are never both squares (or both cubes, …). The only escape is *a* = 0, which would make a convergent 0/1. Consequently for irrational *y* at least every other convergent is a non-square; each convergent has |*y* − *p*ₙ/*q*ₙ| < 1/(*q*ₙ*q*ₙ₊₁) < 1/*q*ₙ², hence **μ<sub>sq</sub>(*y*) ≥ 2** for irrational *y*. For rational *y* = *p*₀/*q*₀, the Farey neighbours of *y* come in consecutive pairs that are themselves neighbours, so infinitely many are non-squares, and μ<sub>sq</sub>(*y*) = 1 (upper bound |*y* − *p*/*q*| ≥ 1/(*qq*₀)).

The question "can the exponent be carried by an exceptional subsequence of square convergents" is thus not settled by adjacency: the neighbours of a square convergent are non-squares, but they inherit the exponent only through the *neighbouring* partial quotients *a*ₙ and *a*ₙ₊₂, not through *a*ₙ₊₁ (§5 shows this is a real loss).

**Composite *k*.** For *k* with two prime divisors the excluded set is a union such as squares ∪ cubes, and neighbours can both be excluded: 8/1 (cube) and 9/1 (square) are neighbours, and *y* = [8; 1, …] has convergents 8/1 and 9/1 (the checker finds exactly the neighbour pairs 8/1 ∼ 9/1 and 1/9 ∼ 1/8 with numerators and denominators ≤ 200). Lemma 3 therefore applies only when *k* is a prime power. Whether μ<sub>sq</sub> ≥ 2 holds for *k* = 6 is **Open**; it is not needed below.

*Checker §3.* All (*a*, *b*, *c*, *d*) ∈ [1, 30]⁴: |*c*²*b*² − *a*²*d*²| = |*cb* − *ad*|(*cb* + *ad*) ≥ *cb* + *ad* ≥ 2 whenever non-zero; the value ±1 occurs 0 times; the smallest non-zero value is 3. For ℓ = 2…7 the minimum of *X*^ℓ − *Y*^ℓ over 1 ≤ *Y* < *X* < 60 is 2^ℓ − 1 (3, 7, 15, 31, 63, 127).

## 4. Values of the score (D5)

**Corollary 4.** (a) If *x*² is rational then *S*<sup>*F*</sup>(*x*) = 1. (b) For almost every *x*, *S*<sup>*F*</sup>(*x*) = 2. (c) If *x*² is an irrational algebraic number then *S*<sup>*F*</sup>(*x*) = 2. (d) *S*<sup>*F*</sup>(e) = 2. (e) In all cases with *x*² irrational, *S*<sup>*F*</sup>(*x*) ∈ [2, ∞].

*Proof.* (a) Corollary 3 (rational *y*). For *x* = √2 the point β = *x* itself would have *p*/*q* = 2 and is the excluded exact match; for *x* = 3/2 the number *x* is rational and not in *F*. (b) Khintchine / Borel–Cantelli (Phase 79 Proposition 7 with γ = 2 for the rationals) gives μ(*y*) = 2 almost everywhere, *x* ↦ *x*² preserves null sets, and μ<sub>sq</sub> ≥ 2. (c) Roth: μ(*y*) = 2 — **External input**. (d) The continued fraction of e² is [7; 2, 1, 1, 3, 18, 5, 1, 1, 6, 30, 8, 1, 1, 9, 42, …] = [7; (3*m* − 1, 1, 1, 3*m*, 12*m* + 6)<sub>*m*≥1</sub>] (Euler 1737) — **External input**; its partial quotients grow linearly, so log *a*ₙ₊₁/log *q*ₙ → 0 and μ(e²) = 2. (e) Corollary 3. ∎

*Checker §4.* Zero-run rows with the working base, all with certified *L* (greedy zero run on integer enclosures at scale 10⁴⁰⁰, and equality with ⌈−ln *r*/ln β⌉ − 1 decided on enclosures; the lower window β² > *x* and, for upper rows, (*A* − β)² > *A* − *x* are checked; scores are display columns):

| *x* (class) | *x*² | rows | score columns |
| --- | --- | --- | --- |
| √2 (quadratic) | 2 | β = √((2*q* − 1)/*q*), *q* = 1 001 … 10¹² + 1 | σ = 1.0023, 1.0222, 1.0154, 1.0033 |
| 3/2 (rational) | 9/4 | 4*p* − 9*q* = −1 (neighbours of a square) | σ = 1.2079 … 1.0549 |
| ∛2 (cubic) | ∛4 | non-square convergents of ∛4, lower and reflected upper (*A* = 3) | σ ≈ 2.02 – 2.35 (lower 2.02 – 2.16) |
| e (transcendental) | e² | 5 non-square convergents of e², *q* up to 1.2·10⁸ | σ = 1.81 – 2.04 |

The certified continued fraction of e² (114 terms) equals Euler's pattern, and none of its first 114 convergents is a square. The rows are finite measurements of a limsup and certify nothing about it. For *x* = √2 the neighbour (2*q* + 1)/*q* with *q* = 4 is the square 9/4 and is excluded; infinitely many neighbours remain.

## 5. Exceptional squares can carry the exponent (D4)

**Theorem 5 (squares carry the exponent).** Let *x* = 1 + Σ<sub>*k*≥1</sub> 10<sup>−*k*!</sup> and *y* = *x*². Then μ(*y*) = ∞ and μ<sub>sq</sub>(*y*) ≤ 3. Hence *S*<sup>*F*</sup>(*x*) ≤ 3 on any *I* ∋ *x*, although the rational approximants *x*ⱼ of *x* have unbounded exponent; they are excluded from *F* because β = *x*ⱼ is rational.

*Proof.* Let *x*ⱼ = 1 + Σ<sub>*k*≤*j*</sub> 10<sup>−*k*!</sup> = *U*ⱼ/10<sup>*j*!</sup> with *U*ⱼ ≡ 1 (mod 10), so *x*ⱼ is reduced, and put *s*ⱼ = *x*ⱼ² (reduced, denominator 10<sup>2*j*!</sup>). Since 0 < *x* − *x*ⱼ < (10/9)10<sup>−(*j*+1)!</sup> and *x* + *x*ⱼ < 2.25, we have 0 < *y* − *s*ⱼ < 4.5·10<sup>−(*j*+1)!</sup>.

*μ(y) = ∞.* The exponent of *s*ⱼ is at least ((*j* + 1)! log 10 − log 4.5)/(2 *j*! log 10) = (*j* + 1)/2 − *o*(1) → ∞. (For *j* ≥ 4 the inequality 4.5·10<sup>−(*j*+1)!</sup> < 1/(2·10<sup>4*j*!</sup>) holds, so by Legendre *s*ⱼ is a convergent of *y*; the checker evaluates it for *j* = 4, 5.)

*Separation.* If *r* = *p*/*q* is reduced and *r* ≠ *s*ⱼ, then *r* − *s*ⱼ has denominator dividing *q*·10<sup>2*j*!</sup>, so |*r* − *s*ⱼ| ≥ 1/(*q*·10<sup>2*j*!</sup>). If moreover *q* ≤ *Q*ⱼ := 10<sup>(*j*+1)!−2*j*!</sup>/9, then *y* − *s*ⱼ < 1/(2*q*·10<sup>2*j*!</sup>) and so |*y* − *r*| ≥ 1/(2*q*·10<sup>2*j*!</sup>). Every non-square *r* is different from all *s*ⱼ, and for *q* ∈ (*Q*ⱼ₋₁, *Q*ⱼ] this gives −log|*y* − *r*|/log *q* ≤ 1 + (log 2 + 2 *j*! log 10)/log *Q*ⱼ₋₁, a bound that decreases to 3 as *j* → ∞ (the checker prints 5.3729, 4.3824, 4.0067, 3.8009, …, 3.3334 for *j* = 4, 5, 6, 7, …, 14, each rounded **up** to four places, and the limit is 1 + 2/(1 − 2/*j*) → 3). ∎

*Reading.* The nearest rational squares *s*ⱼ approximate *y* with exponent (*j* + 1)/2, unbounded, while every non-square approximant has exponent at most 3 + *o*(1). The checker's finite measurement on the proxy *s*₆ shows non-square convergents at exponent ≤ 2.269 for 10³ < *q* ≤ 10⁴⁸, ≤ 2.141 up to 10²⁴⁰ and 2.001 up to 10⁴⁸⁰ (these are finite measurements; the exact value of μ<sub>sq</sub>(*y*) in [2, 3] is **Open**). The convergents *s*₄ and *s*₅ of the proxy are squares followed by partial quotients of 24 and 240 digits; there are three square convergents with *q* > 1 (plus convergent 0, 1/1) among its 1 693 partial quotients.

**Theorem 5′ (the opposite design).** Let *y*<sub>B</sub> = 1 + Σ 3<sup>−(*k*!+1)</sup>. The truncations *y*ⱼ = *U*ⱼ/3<sup>*j*!+1</sup> are reduced non-squares (for *j* ≥ 2 the exponent *j*! + 1 of 3 is odd; for *j* = 1, *y*₁ = 10/9 has a non-square numerator), and 0 < *y*<sub>B</sub> − *y*ⱼ < 3<sup>−(*j*+1)!</sup>. Hence the exponent of *y*ⱼ exceeds (*j* + 1)!/(*j*! + 1) → ∞, μ<sub>sq</sub>(*y*<sub>B</sub>) = ∞, and *S*<sup>*F*</sup>(√*y*<sub>B</sub>) = ∞ with every approximant inside *F*. (The checker prints floors 0.999, 1.999, 3.428, 4.799, 5.950, 6.990 for *j* = 1…6.)

So the restricted exponent is genuinely smaller than μ(*x*²) when squares carry the exponent (Theorem 5), and equals ∞ with no squares involved when they do not (Theorem 5′). For every *y* with μ(*y*) = 2 the restriction is invisible: μ<sub>sq</sub>(*y*) = 2 (Corollary 4).

## 6. Higher roots (D6)

For *k* ≥ 2 and a reduced fraction *c* = *p*/*q* > 1 write *c* = Π *r*^{*v*<sub>*r*</sub>}, *g* = gcd<sub>*r*</sub> |*v*<sub>*r*</sub>|, *e* = gcd(*k*, *g*), *m* = *k*/*e*, *s* = *g*/*e*, and *c* = *c*₀^{*g*} with *c*₀ = *p*₀/*q*₀ > 1.

**Proposition 6.** β = *c*^{1/*k*} has degree *m* and primitive minimal polynomial *q*₀^{*s*}*X*^{*m*} − *p*₀^{*s*}; its height is *p*₀^{*s*}. *q**X*^{*k*} − *p* is irreducible over ℚ iff *e* = 1 iff *p*/*q* is not an ℓ-th power in ℚ for any prime ℓ | *k*; then *H*(β) = *p*. For fixed *k* the pair (*p*, *q*) is determined by β, and the families *F*<sub>*k*</sub>(*I*) of irreducible roots for different *k* are disjoint.

*Proof.* Capelli: *X*^{*k*} − *c* is irreducible over a field *K* iff *c* ∉ *K*^ℓ for every prime ℓ | *k* and, when 4 | *k*, *c* ∉ −4*K*⁴ (Lang, *Algebra*, VI Theorem 9.1). The second condition cannot occur for *c* > 0. By unique factorisation β^*t* = *c*^{*t*/*k*} is rational iff *k* | *t**g*, i.e. iff *m* | *t*. So β^*m* = *c*₀^{*s*}, and *c*₀^{*s*} is not an ℓ-th power for ℓ | *m* (ℓ ∤ *s* and *c*₀ is not a perfect power); by Capelli *X*^{*m*} − *c*₀^{*s*} is irreducible, and the primitive scaling is as displayed. Gauss's lemma passes from ℚ to ℤ. Uniqueness: β^{*k*} = *c*. Disjointness: an irreducible root of different degree cannot coincide. ∎

**Counting and score.** For each prime ℓ | *k*, the excluded pairs (*u*^ℓ, *v*^ℓ) number at most *T*^{2/ℓ} ≤ *T*, so *N*<sub>*F*<sub>*k*</sub></sub>(*T*) = (3/π²)(*a*<sup>−*k*</sup> − *b*<sup>−*k*</sup>)*T*² + *O*(*T* log *T*): the counting exponent is **2 for every *k***, against *k* + 1 for all degree-*k* numbers and 1 for translates. Since *x*^{*k*} − β^{*k*} = (*x* − β)·Σ *x*^{*k*−1−*i*}β^{*i*} with the sum in [*k**a*^{*k*−1}, *k**b*^{*k*−1}], |*x* − β| ≍ |*x*^{*k*} − *p*/*q*| and *H* ≍ *q*, so *S*<sup>*F*<sub>*k*</sub></sup>(*x*) is the restricted exponent of *x*^{*k*} with the ℓ-th powers (ℓ | *k* prime) removed; Theorem 2 and Corollary 4 hold verbatim for prime-power *k*. For example *S*<sup>*F*<sub>3</sub></sup>(∛2) = 1 (∛2³ = 2 rational) while *S*<sup>*F*</sup>(∛2) = μ<sub>sq</sub>(∛4) = 2.

*Checker §2, §6.* Counts at *T* = 20 000 on [3/2, 3]: *k* = 2…6 give 40 528 095, 31 523 349, 22 514 730, 15 511 571, 10 506 267, i.e. *N*/*T*² = 0.10132, 0.07881, 0.05629, 0.03878, 0.02627, equal to the predicted constants to the five printed digits (excluded ℓ-th power pairs: 2 033, 77, 2 032, 7, 1 660). For all 7 707 triples (*k* ∈ 2…8, coprime 1 ≤ *q* < *p* ≤ 60) the degree from the exponent vector equals the degree from the independent integer *k*-th-root test (*p*^{*t*}, *q*^{*t*} both *k*-th powers), and irreducibility is equivalent to the Capelli condition. Fourteen examples print the reduced polynomial and height, with an explicit factorisation certificate (verified as an identity in ℤ[*Y*]) for the reducible cases and a prime *r* with *q**X*^{*k*} − *p* irreducible mod *r* for the irreducible ones. Highlights: (4; 4/1) gives √2 (height 2 instead of 4); (4; 9/4) gives 2*X*² − 3 (height 3 instead of 9); (6; 36/1) gives ⁶√36 = ∛6 with height 6 instead of 36; (6; 12/1) is irreducible mod 7. No two irreducible roots with *k* ∈ 2…6, *p* ≤ 40 coincide.

## 7. The golden mean: map, words, Parry measure (D8, D12)

Let φ = (1 + √5)/2 and *T*(*x*) = φ*x* − ⌊φ*x*⌋ on [0, 1), with greedy digits *d*ₙ = ⌊φ*T*^{*n*−1}*x*⌋ ∈ {0, 1} and *x* = Σ *d*ₙφ^{−*n*}. **Initial space:** *x* ∈ [0, 1) (an integer part is split off first; Phase 79 §1 handles it). **Endpoint convention:** 1 ∉ [0, 1); its greedy expansion is the finite word 0.11 (φ⁻¹ + φ⁻² = 1), its quasi-greedy expansion is 0.(10)^∞ (φ⁻¹/(1 − φ⁻²) = 1), and 1/φ = 0.1 = 0.0(10)^∞, the second form being non-greedy. **Admissible words** are the words with no factor 11; an infinite sequence is a greedy expansion iff it has no factor 11 and no tail (10)^∞. There are *F*<sub>*n*+2</sub> admissible words of length *n* (2, 3, 5, 8, 13, …).

**Theorem 7 (Parry measure, exact).** The density *h*(*x*) = *c*(1 + φ⁻¹·[*x* < φ⁻¹]) with *c* = φ²/(φ + 2) = (φ + 2)/5 is *T*-invariant. For every admissible word *w* of length *n*, with ε₁ = [*w*₁ = 1] and ε<sub>*n*</sub> = [*w*<sub>*n*</sub> = 1],

μ[*w*] = ∫<sub>cylinder</sub> *h* = φ<sup>3−*n*−ε₁−ε<sub>*n*</sub></sup>/(φ + 2).

In particular μ[1] = 1/(φ + 2) = 0.27639, μ[0] = φ²/(φ + 2) = 0.72361, μ[00] = φ/(φ + 2) = 0.44721, μ[01] = μ[10] = 1/(φ + 2), μ[101] = φ⁻²/(φ + 2) = 0.10557.

*Proof.* Invariance: for *x* ∈ [0, φ⁻¹) the preimages are *x*/φ and (*x* + 1)/φ with *h* values *c*φ and *c*, and (*c*φ + *c*)/φ = *c*φ = *h*(*x*); for *x* ∈ [φ⁻¹, 1) the one preimage *x*/φ < φ⁻¹ gives *c*φ/φ = *c* = *h*(*x*). Normalisation: *c*φ·φ⁻¹ + *c*(1 − φ⁻¹) = *c*(1 + φ⁻²) = 1. The cylinder of an admissible *w* is an interval of length φ^{−*n*} if *w*<sub>*n*</sub> = 0 and φ^{−*n*−1} if *w*<sub>*n*</sub> = 1 (*T*ⁿ maps it onto [0, 1) resp. [0, φ⁻¹)); it lies in [0, φ⁻¹) if *w*₁ = 0 and in [φ⁻¹, 1) if *w*₁ = 1, where *h* is constant (*c*φ resp. *c*). Multiplying gives the formula. ∎

This is the Rényi–Parry invariant measure, and also the measure of maximal entropy (log φ), the Markov chain with *P*(0→1) = φ⁻², *P*(0→0) = φ⁻¹, *P*(1→0) = 1 and stationary vector (φ², 1)/(φ + 2). Ergodicity of *T* for μ is classical (Rényi 1957, Parry 1960): **External input**. With Birkhoff it gives D12: for Lebesgue-almost every *x* the limiting frequency of each admissible word *w* in the digits is μ[*w*]. The digit 1 has frequency 0.2764, **not** 1/2, and Lebesgue measure itself is not invariant: the Lebesgue measure of {*d*ₙ = 1} for *n* = 1…12 is 0.3820, 0.2361, 0.2918, 0.2705, 0.2786, 0.2755, 0.2767, 0.2763, 0.2764, … → 1/(φ + 2).

*Checker §7.* The Perron–Frobenius identity at six test points of both branches; the integral of *h* over every admissible cylinder equals the formula for all *n* ≤ 12 (exact in ℚ(√5), all admissible words), the masses of the cylinders of each length sum to 1, and μ[*w*] = Σ<sub>*d*</sub> μ[*dw*] over admissible *dw* for all *w* with *n* ≤ 10.

*Finite measurement (not a theorem).* The first 2 500 certified greedy digits (endpoints of enclosures of widths 4·10⁻⁷²⁰ for √2 − 1, 2·10⁻⁷¹⁶ for π − 3, and 2·10⁻⁷¹⁷ for e − 2 give identical digits) of √2 − 1, π − 3 and e − 2 have digit-1 frequencies 0.2724, 0.2836, 0.2656 against the Parry value 0.2764 and the equipartition value 0.5; word frequencies of lengths 2–3 stay within 0.025 of μ[*w*]. Finite digit counts are measurements and not evidence of normality.

## 8. Orbit iteration versus reduction after multiplication (D9, D13)

Three operations are distinct. (i) **Orbit** *T*ⁿ*x*, the φ-shift of the digit string. (ii) **Power reduction** fract(φⁿ*x*), the reduction modulo ℤ used by GF-589 and Lemma R for rational bases. (iii) **Integer multiplication** *M*ₘ*x* = fract(*m**x*) followed by the greedy expansion.

**Proposition 8.** (a) *T*ⁿ*x* = φⁿ*x* − *P*ₙ with *P*ₙ = Σₖ *d*ₖφ^{*n*−*k*} ∈ ℤ[φ], not in ℤ (for an integer base *b*, the corresponding semigroup identity is `shift_add` in `Phase78Multipliers.lean`, lines 44–50). (b) *T*(*M*ₘ*x*) − *M*ₘ(*T**x*) ≡ −φ⌊*m**x*⌋ (mod 1); the two commute iff ⌊*m**x*⌋ = 0. (c) For an integer base *b*, *T*<sub>*b*</sub>*M*ₘ = *M*ₘ*T*<sub>*b*</sub> always, which is the multiplier-commutation step used in `cut_card` (`Phase78Multipliers.lean`, lines 236–239) of GF-589.

*Proof.* (a) Induction on *n*. (b) *T*(*M*ₘ*x*) = fract(φ(*m**x* − ⌊*m**x*⌋)) ≡ φ*m**x* − φ⌊*m**x*⌋ and *M*ₘ(*T**x*) = fract(*m*(φ*x* − *d*₁)) = fract(φ*m**x*), because *m**d*₁ ∈ ℤ; φ*k* ∈ ℤ only for *k* = 0. (c) The same computation with φ replaced by *b* ∈ ℕ. ∎

*Checker §8.* For *x* = 1/2 the orbit is 1/2, φ/2, (φ − 1)/2, 1/2, … (period 3) while fract(φⁿ/2) = 0.5, 0.809, 0.309, 0.118, 0.427, 0.545, …; they agree for *n* ≤ 2 and differ from *n* = 3. The identity (b) holds exactly for all 216 pairs *x* = *a*/*b* (*b* < 9), *m* < 7, and the two maps commute in exactly 74 of them (those with ⌊*m**x*⌋ = 0); for base 2 the same 216 pairs commute. The identity *T*ⁿ*x* = φⁿ*x* − *P*ₙ is checked for *n* ≤ 24 at three starting points.

**D13: no greedy β-shift theorem from the rational-base lemma or from a raw power orbit.** Lemma R concerns the raw sequence ‖*q*(*u*/*v*)ⁿ*x*‖. For β = 3/2 and *x* = 1/2 the greedy orbit is 1/2, 3/4, 1/8, 3/16, 9/32, 27/64, 81/128 while fract((3/2)ⁿ/2) = 1/2, 3/4, 1/8, **11/16**, 17/32, 51/64, 89/128: the raw power orbit is not the greedy orbit. At β = φ the same happens (above). A statement about digit words of multiples must therefore be proved for the orbit *T*ⁿ*x* (Theorem G2 below) or must supply a transfer from raw powers to the orbit, which this note does not.

## 9. The naive GF-589 analogue at β = φ (D10, D11)

GF-589 (`common_cut`) states: for irrational *x*, *Q* ≥ 1, *N* there is *n* ≥ *N* with ‖*q**b*ⁿ*x*‖ ≥ 1/((*b* + 1)*Q*) for all 1 ≤ *q* ≤ *Q*, and its proof uses three steps: the shift identity (c), the integer determinant of modulus < 1 being zero, and the blow-up of the error recursion *e*ₙ₊₁ = *b**e*ₙ. Two naive golden-mean statements:

* **N-pow(φ):** for irrational *x*, *Q*, *N* some *n* ≥ *N* has ‖*q*φⁿ*x*‖ ≥ 1/(φ²*Q*) for all *q* ≤ *Q* (φ² = φ + 1 replaces *b* + 1).
* **N-orb(φ):** the same with *T*ⁿ*x* for *x* ∈ [0, 1) irrational.

**Theorem 9 (refutations).**
(i) N-pow fails for every *x* ∈ ℚ(√5). Let *D* be the least positive integer with *D**x* ∈ ℤ[φ]. For *n* large, ‖*D*φⁿ*x*‖ = *D*|ψⁿ*x*′| → 0 (ψ = −1/φ, *x*′ the conjugate), so for every *Q* ≥ *D* and every threshold δ > 0 the cut fails for all *N* ≥ *N*₀(*x*, *Q*, δ). The irrational-over-ℚ elements of ℚ(√5) are included (*x* = φ is the case of Phase 79).
(ii) N-orb fails for every *x* ∈ ℤ[φ] ∩ (0, 1) of finite greedy expansion, for every *Q* ≥ 1: *T*ⁿ*x* = 0 for *n* ≥ length(*x*), so ‖*q**T*ⁿ*x*‖ = 0. Examples: φ⁻*ᵏ* = 0.0^{*k*−1}1, irrational for every *k* ≥ 1.
(iii) N-orb fails for a non-terminating *x*: for *x* = (φ − 1)/2 = 1/(2φ) = 0.(001)^∞ the orbit is the 3-cycle {(φ − 1)/2, 1/2, φ/2}, and at *Q* = 5 each cycle point has a multiplier *q* ≤ 5 with ‖*q**z*‖ < 1/(5φ²) = 0.07639: *q* = 3 for (φ − 1)/2 (value 0.07295), *q* = 2 for 1/2 (value 0), *q* = 5 for φ/2 (value 0.04508). So for every *N* the inequality fails at every *n* ≥ *N*. (*Q* = 21 and 22 also fail.)

*Proof.* (i) *z* = *D*φⁿ*x* ∈ ℤ[φ], so *z* + *z*′ ∈ ℤ and ‖*z*‖ = |*z*′| once |*z*′| < 1/2. (ii) trivial. (iii) exact arithmetic in ℚ(√5), values above. ∎

*Checker §9.* x = φ: |φⁿ⁺¹ − *L*ₙ₊₁| = φ^{−(*n*+1)} and (φ + 1)|·| = φ^{1−*n*} < 1 for 2 ≤ *n* ≤ 79 (exact). Six elements of ℚ(√5) with *D* = 1, 2, 3, 7, 9, 8: ‖*D*φⁿ*x*‖ is exactly |*z*′| and falls below 1/(3*D*²) at *n* = 2, 6, 5, 10, 14, 17. All 120 elements *a* + *b*φ ∈ (0, 1) with |*a*| ≤ 100, 1 ≤ |*b*| ≤ 60 have finite greedy expansions (longest length 11), consistent with the finite-expansion property of φ (Frougny–Solomyak; used only as context). The 350 start points (*u* + *v*φ)/*D* ∈ [0, 1), *D* ≤ 6, all have eventually periodic orbits and give 8 distinct cycles:

| cycle length | contains a rational point | bad *Q* ≤ 30 for the threshold 1/(φ²*Q*) | G2 threshold 1/(9*Q*⁴) met |
| --- | --- | --- | --- |
| 1 (the point 0) | zero only | all | no (terminates) |
| 3 | yes | 5, 21, 22 | yes |
| 4 | no | none | yes |
| 6, 6, 8, 20, 24 | yes | none | yes |

**Which GF-589 implication fails.** (1) The shift identity fails (Proposition 8). (2) The determinant of two consecutive approximations lies in ℤ[φ], which has non-zero elements of modulus < 1 (φ⁻ᵏ); "an integer of modulus < 1 is 0" has no analogue. (3) The recursion blow-up fails exactly where the error can follow the *decaying* solution *B*ψⁿ of the Fibonacci recursion, and that is precisely the case *x* ∈ ℚ(√5).

**Theorem G1 (power form, sharp).** Let *x* ∈ ℝ ∖ ℚ(√5), *Q* ≥ 1 and *N* ≥ 0. Then some *n* ≥ *N* satisfies |*q*φⁿ*x* − *a*| ≥ 1/(3*Q*²) for all integers 1 ≤ *q* ≤ *Q* and *a*. For *x* ∈ ℚ(√5) and *Q* ≥ *D*(*x*) no such cut exists for large *N*, so the hypothesis cannot be weakened.

*Proof.* Put *y*ₙ = φⁿ*x*; then *y*ₙ₊₂ = *y*ₙ₊₁ + *y*ₙ. Suppose the conclusion fails: for every *n* ≥ *N* there are *q*ₙ ≤ *Q*, *a*ₙ with |*E*ₙ| < δ, *E*ₙ = *q*ₙ*y*ₙ − *a*ₙ, δ = 1/(3*Q*²). Multiply *y*ₙ₊₂ − *y*ₙ₊₁ − *y*ₙ = 0 by *q*ₙ*q*ₙ₊₁*q*ₙ₊₂ and write *y*ₖ = (*a*ₖ + *E*ₖ)/*q*ₖ. The integer *J* = *q*ₙ*q*ₙ₊₁*a*ₙ₊₂ − *q*ₙ*q*ₙ₊₂*a*ₙ₊₁ − *q*ₙ₊₁*q*ₙ₊₂*a*ₙ equals −(*q*ₙ*q*ₙ₊₁*E*ₙ₊₂ − *q*ₙ*q*ₙ₊₂*E*ₙ₊₁ − *q*ₙ₊₁*q*ₙ₊₂*E*ₙ), so |*J*| < 3*Q*²δ = 1 and *J* = 0. Thus *r*ₙ = *a*ₙ/*q*ₙ satisfies *r*ₙ₊₂ = *r*ₙ₊₁ + *r*ₙ for *n* ≥ *N*, and *e*ₙ = *y*ₙ − *r*ₙ satisfies the same recursion and is bounded by δ < 1. A bounded solution of the Fibonacci recursion is *e*<sub>*N*+*j*</sub> = *B*ψ^*j*. Also *r*<sub>*N*+*j*</sub> = *A*′φ^*j* + *B*′ψ^*j* with *A*′, *B*′ ∈ ℚ(√5). Then φ^*N**x* φ^*j* = *y*<sub>*N*+*j*</sub> = *A*′φ^*j* + (*B* + *B*′)ψ^*j*; dividing by φ^*j* and letting *j* → ∞ gives φ^*N**x* = *A*′ ∈ ℚ(√5), a contradiction. The converse is Theorem 9(i). ∎

**Theorem G2 (orbit form, polynomial loss).** Let *x* ∈ [0, 1) have infinitely many digits equal to 1 (equivalently *x* does not have a finite greedy expansion; every *x* ∉ ℤ[φ]), and let *Q* ≥ 1, *N* ≥ 0. Then some *n* ≥ *N* satisfies |*q**T*ⁿ*x* − *a*| ≥ 1/(9*Q*⁴) for all 1 ≤ *q* ≤ *Q* and *a* ∈ ℤ.

*Proof.* Put *t*ₙ = *T*ⁿ*x*, δ = 1/(9*Q*⁴), and suppose for every *n* ≥ *N* there are *q*ₙ ≤ *Q*, *a*ₙ with |*q*ₙ*t*ₙ − *a*ₙ| < δ. Since δ < 1, 0 ≤ *a*ₙ ≤ *q*ₙ. Choose *n* ≥ *N* with *d*<sub>*n*+1</sub> = 1; then *t*ₙ ≥ 1/φ and *t*ₙ₊₁ = φ*t*ₙ − 1. With *r*ₙ = *a*ₙ/*q*ₙ, |*r*ₙ₊₁ − φ*r*ₙ + 1| < (1 + φ)δ = φ²δ. Multiplying by *q*ₙ*q*ₙ₊₁ gives |*A* − φ*B*| < φ²δ*Q*² ≤ 0.2909 with *A* = *a*ₙ₊₁*q*ₙ + *q*ₙ*q*ₙ₊₁ and *B* = *a*ₙ*q*ₙ₊₁ integers, 0 ≤ *B* ≤ *Q*². If *B* ≥ 1: *A*² − *AB* − *B*² = (*A* − φ*B*)(*A* − ψ*B*) is a non-zero integer and |*A* − ψ*B*| < 1 + √5*Q*² ≤ (1 + √5)*Q*², so |*A* − φ*B*| > 1/((1 + √5)*Q*²) > φ²/(9*Q*²) (since φ²(1 + √5) = 4 + 2√5 < 9 as 20 < 25), a contradiction. If *B* = 0 then *a*ₙ = 0 and *t*ₙ < δ < 1/φ, contradicting *t*ₙ ≥ 1/φ. ∎

**Theorem G3 (orbit form, linear constant, almost everywhere; External input for ergodicity/Birkhoff).** For Lebesgue-almost every *x* ∈ [0, 1), for every *Q* ≥ 1 the set of *n* with ‖*q**T*ⁿ*x*‖ ≥ 1/(4*Q*) for all *q* ≤ *Q* has lower density at least 0.41.

*Proof.* The bad set *B*<sub>*Q*</sub> = ∪<sub>*q*≤*Q*</sub> {*t* : ‖*q**t*‖ < 1/(4*Q*)} has Lebesgue measure ≤ *Q*·2/(4*Q*) = 1/2. With *h* ≤ *c*φ = (5 + 3√5)/10 < 1.1709, μ(*B*<sub>*Q*</sub>) ≤ (5 + 3√5)/20 < 0.586, so the good set *G*<sub>*Q*</sub> has μ(*G*<sub>*Q*</sub>) ≥ 0.414. By ergodicity of *T* for μ (Rényi 1957, Parry 1960; External input) and Birkhoff's ergodic theorem, the visit frequency of μ-almost every orbit to *G*<sub>*Q*</sub> is μ(*G*<sub>*Q*</sub>); μ-null and Lebesgue-null sets coincide, and there are countably many *Q*. ∎

*Checker §10.* Among the 200 values *n* = 0…199, the number at which all *q* ≤ *Q* are separated by 1/(3*Q*²) is 66–73 for *Q* = 1 and 198–199 for *Q* = 32 for √2, π, e and √3, but only 2–19 for √5 (*D* = 1), φ/3 (*D* = 3) and 1/7 (*D* = 7) once *Q* ≥ *D*. The finite table is a measurement; it supports but does not prove G1.

**Scope.** G1 and G2 lose a power of *Q* against GF-589; whether the exponents 2 and 4 are necessary is **Open**, and nothing is claimed about the exact smallest constant. G3 shows the loss is not intrinsic for typical *x*, and Theorem 9(iii) shows that a uniform linear constant 1/(φ²*Q*) is false. Parry-normality of integer multiples of a Parry-normal number, and any joint-tail statement, are left to Phase 81.

## 10. Matched-height comparison and separation (summary)

| | translates *p*/*q* + √2 (Phase 79) | square roots √(*p*/*q*) | roots (*p*/*q*)^{1/*k*} | all degree ≤ *d* |
| --- | --- | --- | --- | --- |
| counting exponent in *H* | 1 | 2 | 2 | *d* + 1 |
| score, almost every *x* | 1 | 2 | 2 | *d* + 1 (External) |
| score at *x* with rational *x*² (resp. *x*ᵏ) | — | 1 | 1 | — |
| scores can be carried by | the rational *x* − √2 | non-square rationals near *x*² | non-ℓ-th powers near *x*ᵏ | — |

At matched height *H* the square-root family has polynomially many more elements than the translates (*N*<sub>*F*</sub>/*N*<sub>*T*</sub> ≍ *T*) and a larger typical score (2 against 1); it is also strictly cheaper than all quadratics (typical score 2 against 3). No pointwise comparison of *S*<sup>*F*</sup> and *S*<sup>*T*</sup> is claimed, and the separation of the two families at a *named* transcendental is not claimed: μ(e − √2) is unknown, and μ<sub>sq</sub>(e²) = 2 uses only Euler's continued fraction. The designed controls (§5) show the restriction matters at special targets, and the controls √2 (*S* = 1), ∛2 (*S* = 2 by Roth), e (*S* = 2 by Euler) and the Liouville examples (≤ 3 and = ∞) are all consistent with Theorem 2.

## 11. Evidence per claim, negative controls, unresolved steps

| Claim | Evidence | Negative control |
| --- | --- | --- |
| D1, D7 | Proofs §1; Möbius counts equal brute force; 27 397 pairs; 13-fold height window | reflected base has non-zero linear term |
| D2, D5 | Proof §2, Corollary 4; rows for √2, 3/2, ∛2, e | rational *x*² gives 1; Roth and Euler are External |
| D3 | Lemma 3; exhaustive [1, 30]⁴; ℓ = 2…7 | composite *k*: 8/1 ∼ 9/1 |
| D4 | Proofs §5; table of bounds 5.3729 … 3.3334; proxy *s*₆ with squares *s*₄, *s*₅ | Theorem 5′: all-non-square Liouville example |
| D6 | Capelli; 7 707 triples; 14 certificates | reducible cases with reduced height |
| D8, D9 | Proofs §7, §8; exact masses *n* ≤ 12; commutation for 216 pairs | integer base 2 commutes |
| D10, D11 | Proofs §9; cycles table; G1 sharpness | G1 fails on ℚ(√5); G2 fails on terminating *x*; linear constant fails at *Q* = 5 |
| D12 | External (Rényi, Parry, Birkhoff); finite digit frequencies | equipartition 1/2 |
| D13 | rational base 3/2 and φ examples | — |

**Unresolved steps.**
1. External statements are used and not re-verified at primary sources: Capelli's theorem (Lang, *Algebra*, VI Theorem 9.1), Roth's theorem, Euler's continued fraction of e² (verified here for 114 terms only), Rényi–Parry invariance and ergodicity, and the finite-expansion property of φ (context only).
2. The exact value of μ<sub>sq</sub> in Theorem 5 is open between 2 and 3; sharpness of the exponents in G1 and G2 is open; μ<sub>sq</sub> ≥ 2 for composite *k* is open.
3. Parry-normality of multiples *M*ₘ*x* of a Parry-normal *x* is open and untouched; joint tails belong to Phase 81.

**Strongest objection.** *S*<sup>*F*</sup>(*x*) = μ<sub>sq</sub>(*x*²) is rational approximation of *x*² in disguise, carries no digit-distribution content, and the family is dominated in generality by the full quadratic family. The value of the study is the exact count, the proof that the restriction (squares) can carry the whole exponent, the reflection bookkeeping, and — at the golden mean — the precise identification of which steps of GF-589 survive (G1, G2, G3) and which do not (Theorem 9).

**Next discriminating test.** (1) Decide whether the non-square exponent of the Theorem 5 example is exactly 2 (the finite data suggest it is) by a direct continued-fraction argument for the partial quotients after each square convergent. (2) Test whether G2 improves to a quadratic or linear loss for all non-terminating *x* (equivalent to bounding inf over cycles in ℚ(√5) of the best point's separation constant). (3) Prove or refute that a Parry-normal *x* has Parry-normal fract(*m**x*).

**Lean formalization candidates (Wave 3).** (a) Lemma 3, the difference-of-powers identity, a few lines over ℕ. (b) The integer step of G1 and the bounded-Fibonacci conclusion (a purely algebraic statement over ℤ and ℝ). (c) The exact cylinder-mass identity and invariance in ℚ(√5), and the commutation congruence of Proposition 8. (d) The norm-form lemma |*A* − φ*B*| ≥ 1/(1 + √5|*B*|) for *A* ∈ ℤ, *B* ∈ ℤ ∖ {0} used in G2.

## 12. Replay

From this folder, on Hail (`ssh -o BatchMode=yes hail`, Python 3.14.4, not WSL, in a private `/tmp` directory removed by a `trap … EXIT`; `~/wave3b-timing` and `~/phase79-hail` untouched):

```
python3 -I -B check_bases80.py > out_n.txt      # exit 0, about 3 s
python3 -I -B -O check_bases80.py > out_o.txt   # exit 0
cmp out_n.txt out_o.txt                         # identical
cmp out_n.txt expected_output.txt               # identical
```

The checker uses no `assert`, so `-O` removes nothing and the outputs coincide. Output and `expected_output.txt` have LF line endings (a Windows checkout with `core.autocrlf` gives CRLF working-tree copies with different hashes; hashes below are of the LF blobs). `check_bases80.py` has SHA-256 `0622b022792af3689878f06157fce929638f4c2e47f3d10819bfe80f37765e0e`; both outputs and `expected_output.txt` have SHA-256 `7bbfd7fd13722ea26eb7b491967863737a693aed0d32b962e107bc0db40edcff` (223 lines). The same output was produced locally under Python 3.13 and on Hail under Python 3.14.4, in plain and `-O` mode (exit 0 each); the private Hail directory was removed on exit. Every printed bound is widened by 10⁻⁵⁰ and rounded outward (`ROUND_FLOOR` for lower bounds, `ROUND_CEILING` for upper bounds); other decimal columns are display values.
