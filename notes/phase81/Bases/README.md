# Phase 81 · Package E · Restricted approximation, the Tribonacci base and four constant dossiers

*Wave 1 builder note, base commit `9586cc2cfc0c619e49bd2ea11aaceac77a1eb75a` (tree `0076eecae3c80de586a741cadef2c5a9de17d09a`, branch `t3/phase81-bases-package-e`). Every new claim is **Open** until human review. No cross-model review has taken place, and when one does it is not independent human peer review. Finite checks verify finite instances only. Nothing outside `notes/phase81/Bases/` is changed, no registry identifier is assigned, no Lean file is added, and **no benchmark status changes**.*

Files: this note, [check_bases81.py](check_bases81.py) (exact checker, stdlib only, no assertion statements, 104 output lines, about 5 s) and [expected_output.txt](expected_output.txt) (LF endings). There are no separate input files; every input is a constant inside the checker. Replay and digests are in §9.

Throughout, *β* is the real root of *x*³ = *x*² + *x* + 1, ‖*t*‖ is the distance to the nearest integer, "reduced" means lowest terms, and *μ*(*y*), *μ*<sub>sq</sub>(*y*) are the irrationality exponent and the restricted one of [Phase 80 §2](../../phase80/Bases/README.md) (limsup of −log|*y* − *p*/*q*|/log *q* over reduced *p*/*q* ≠ *y*, with *p*/*q* not the square of a rational in the second case). Approximation height, power separation and greedy-orbit separation are kept apart: §1 is about height and the exponent of *x*², §2 about power and orbit separation at *β*, §3 about digit transitions.

## 0. Claims at a glance

| # | Claim | Label | Checker |
| --- | --- | --- | --- |
| E1 | For the Liouville witness *x* = 1 + Σ 10<sup>−*k*!</sup>: *μ*<sub>sq</sub>(*x*²) = **3**, not 2. Phase 80 gave ≤ 3; the non-square rationals *r*<sub>*j*</sub> of §1.2 give ≥ 3. | Paper proof; finite instances certified for *j* = 4…7 | A |
| E2 | Mechanism: after the square convergent *s*<sub>*j*</sub> the continued fraction of *x*² has a second giant partial quotient ≈ 10<sup>(*j*−3)*j*!</sup> at the **non-square** convergent *r*<sub>*j*</sub> with denominator ≈ 10<sup>(*j*+1)!+2*j*!</sup>. It is a Padé-type rewriting of *x*<sub>*j*+1</sub>², not a Farey neighbour of *s*<sub>*j*</sub>. | Paper proof; Finite certificate | A |
| E3 | Tribonacci *β*: Pisot unit, conjugates *β*<sub>2</sub> = *β̄*<sub>3</sub> with \|*β*<sub>2</sub>\|² = 1/*β*; *d*<sub>*β*</sub>(1) = 111, quasi-greedy (110)<sup>∞</sup>; greedy language = no factor 111 (and no tail (110)<sup>∞</sup>), counts 2, 4, 7, 13, 24, … | Paper proof; Finite certificate (exact in ℚ(*β*)) | B |
| E4 | Parry law: density *h* = (1 + *β*<sup>−1</sup>[*x* < *β*−1] + *β*<sup>−2</sup>[*x* < 1/*β*])/*C*, *C* = 3 − 2/*β* − 1/*β*²; exact cylinder masses (§2.3); *μ*[1] = 0.38158; Markov-chain derivation agrees | Paper proof; ergodicity External input | B |
| E5 | Power form **T1**: *x* ∉ ℚ(*β*) ⇒ for all *Q*, *N* some *n* ≥ *N* has ‖*qβ*<sup>*n*</sup>*x*‖ ≥ 1/(4*Q*³) for all *q* ≤ *Q*; hypothesis sharp (every *x* ∈ ℚ(*β*) fails for *Q* ≥ *D*(*x*)) | Paper proof | B |
| E6 | Orbit form **T2**: *x* with infinitely many digits 1 ⇒ some *n* ≥ *N* has ‖*qT*<sup>*n*</sup>*x*‖ ≥ 1/(18*Q*⁵) for all *q* ≤ *Q*; both complex conjugates are controlled by one exact quadratic form; linear threshold 1/((1+*β*)*Q*) is false (rational point 1/2 on a 4-cycle, *Q* = 4) | Paper proof; Finite certificate | B |
| E7 | **T3**: for Lebesgue-almost every *x*, for every *Q* the lower density of *n* with ‖*qT*<sup>*n*</sup>*x*‖ ≥ 1/(4*Q*) for all *q* ≤ *Q* is at least 0.431 | External input (ergodicity, Birkhoff) | B |
| E8 | Remark: the same argument as T2 improves the golden-mean orbit constant of Phase 80 G2 from 1/(9*Q*⁴) to 1/(7*Q*³) | Paper proof (reviewer to recheck) | B9 |
| E9 | Greedy iteration does not commute with integer multiplication: *T*(*M*<sub>*m*</sub>*x*) − *M*<sub>*m*</sub>(*T**x*) ≡ −*β*⌊*mx*⌋ (mod 1); no step uses commutation | Paper proof; Finite certificate | B5 |
| E10 | BC-19 Γ(1/4), BC-20 Γ(1/3): finite effective irrationality exponents are published (Bruiltet 2002: ≤ 10<sup>143</sup>, ≤ 10<sup>151</sup> as quoted). Via GF-501 they give a positive coefficient for liminf *N*(1−*D*<sub>*N*</sub>)/(log *N*)²; the explicit-threshold transition count starts only beyond 10<sup>218</sup>. | External input + Paper proof deduction; primary text not read | C |
| E11 | BC-14 *e*<sup>π</sup>, BC-15 2<sup>√2</sup>: no finite irrationality exponent is published; the Baker–Waldschmidt bound is available only when *B* ≥ max log *A*<sub>*j*</sub>, which fails for *p*/*q* of large height. Documented open problem, not a missing-source accident. | External input (survey statement); Open | C |

## 1. The Liouville witness: the nonsquare exponent is exactly 3

### 1.1 Setting

*x* = 1 + Σ<sub>*k*≥1</sub> 10<sup>−*k*!</sup>, *y* = *x*², *x*<sub>*j*</sub> = 1 + Σ<sub>*k*≤*j*</sub> 10<sup>−*k*!</sup> = *U*<sub>*j*</sub>/10<sup>*j*!</sup> with *U*<sub>*j*</sub> ≡ 1 (mod 10), *s*<sub>*j*</sub> = *x*<sub>*j*</sub>² (reduced; numerator and denominator both squares, so a rational square), *t* = 10<sup>−(*j*+1)!</sup>, so *x* − *x*<sub>*j*</sub> = *t*(1 + *O*(10<sup>−(*j*+1)(*j*+1)!</sup>)). This is the witness of [Phase 80 §5](../../phase80/Bases/README.md), Theorem 5, which proved μ(*y*) = ∞ and *μ*<sub>sq</sub>(*y*) ≤ 3 and left the value in [2, 3] open. The quantifier order is: *μ*<sub>sq</sub> is a limsup over *all* reduced non-square fractions; a lower bound needs one explicit sequence of reduced non-squares, an upper bound needs a separation for every non-square.

### 1.2 Theorem E1 (exactly 3)

**Theorem 1.** *μ*<sub>sq</sub>(*y*) = 3. More precisely, for *j* ≥ 4 let

*m*<sub>*j*</sub> = 2*U*<sub>*j*</sub>·10<sup>(*j*+1)!−*j*!</sup>, *r*<sub>*j*</sub> = *U*<sub>*j*</sub>²(*m*<sub>*j*</sub> + 3) / (10<sup>2*j*!</sup>(*m*<sub>*j*</sub> − 1)).

Then (i) *r*<sub>*j*</sub> is reduced and **not** a rational square, with denominator *Q*\*<sub>*j*</sub> < 2.3·10<sup>(*j*+1)!+2*j*!</sup>; (ii) |*y* − *r*<sub>*j*</sub>| < 10<sup>−3(*j*+1)!</sup>; hence −log|*y* − *r*<sub>*j*</sub>|/log *Q*\*<sub>*j*</sub> ≥ 3(*j*+1)!/((*j*+1)! + 2*j*! + 1) → 3; (iii) *r*<sub>*j*</sub> is a convergent of *y* and the following partial quotient satisfies *a*<sub>*n*+1</sub> ≥ 10<sup>3(*j*+1)!</sup>/*Q*\*<sub>*j*</sub>² − 2 ≈ 10<sup>(*j*−3)*j*!</sup>.

*Proof.* Put *u* = *t*/*x*<sub>*j*</sub> = 2/*m*<sub>*j*</sub> (since *x*<sub>*j*</sub> = *U*<sub>*j*</sub>10<sup>−*j*!</sup> and *t* = 10<sup>−(*j*+1)!</sup>). Then *x*<sub>*j*+1</sub> = *x*<sub>*j*</sub>(1 + *u*) and

*x*<sub>*j*+1</sub>² = *x*<sub>*j*</sub>²(1 + 4/*m* + 4/*m*²), while *r*<sub>*j*</sub> = *x*<sub>*j*</sub>²(1 + 4/(*m* − 1)) = *x*<sub>*j*</sub>²(1 + 4/*m* + 4/*m*² + 4/*m*³ + ⋯).

So *r*<sub>*j*</sub> − *x*<sub>*j*+1</sub>² = 4*x*<sub>*j*</sub>²/(*m*²(*m* − 1)) ≈ 0.45·10<sup>−3(*j*+1)!</sup>, while 0 < *y* − *x*<sub>*j*+1</sub>² < 2.3·10<sup>−(*j*+2)!</sup> and (*j*+2)! > 3(*j*+1)!. This gives (ii). The checker verifies (ii) by exact integer comparison for *j* = 4, 5, 6, 7, using the enclosure *x* ∈ [*x*<sub>*j*+1</sub>, *x*<sub>*j*+1</sub> + 2·10<sup>−(*j*+2)!</sup>].

(i) *m* ≡ 0 (mod 4), so *m* − 1 ≡ 3 (mod 4) is not a square, hence neither is *Q*\* = 10<sup>2*j*!</sup>(*m* − 1) (10<sup>2*j*!</sup> is a square); a reduced fraction is a rational square only if both terms are squares. Reduced: *m* + 3 ≡ 3 (mod 10) is coprime to 10; gcd(*m*+3, *m*−1) divides 4 and *m* − 1 is odd; *m* − 1 ≡ −1 (mod *U*<sub>*j*</sub>). (The checker computes the gcd for *j* = 4…7.) The size bound uses *U*<sub>*j*</sub> < 1.12·10<sup>*j*!</sup>.

(iii) Legendre: |*y* − *r*<sub>*j*</sub>| < 1/(2*Q*\*²) because 2*Q*\*² < 10<sup>3(*j*+1)!</sup> (exact for *j* = 4…7; asymptotically 2(*j*+1)! + 4*j*! < 3(*j*+1)! iff *j* > 3). For a convergent *p*<sub>*n*</sub>/*q*<sub>*n*</sub> one has 1/(*q*<sub>*n*</sub>(*q*<sub>*n*+1</sub>+*q*<sub>*n*</sub>)) < |*y* − *p*<sub>*n*</sub>/*q*<sub>*n*</sub>| and *q*<sub>*n*+1</sub> ≤ (*a*<sub>*n*+1</sub>+1)*q*<sub>*n*</sub>, so *a*<sub>*n*+1</sub> ≥ 1/(*q*<sub>*n*</sub>²·err) − 2.

**Upper bound** (Phase 80 Theorem 5, re-derived). Let *Q*′<sub>*j*</sub> = 10<sup>(*j*+1)!−2*j*!</sup>/9. If *r* = *p*/*q* is a reduced non-square with *q* ≤ *Q*′<sub>*j*</sub>, then *r* ≠ *s*<sub>*j*</sub>, so |*r* − *s*<sub>*j*</sub>| ≥ 1/(*q*10<sup>2*j*!</sup>), and *y* − *s*<sub>*j*</sub> < 4.5·10<sup>−(*j*+1)!</sup> ≤ 1/(2*q*10<sup>2*j*!</sup>) (exact for *j* = 4…7), so |*y* − *r*| ≥ 1/(2*q*10<sup>2*j*!</sup>). For *q* ∈ (*Q*′<sub>*j*−1</sub>, *Q*′<sub>*j*</sub>] this gives exponent ≤ 1 + (log 2 + 2*j*! log 10)/log *Q*′<sub>*j*−1</sub> → 3 (checker table: 5.3729, 4.3824, 4.0067, 3.8009, …, 3.3334 for *j* = 4…14). Together: limsup = 3. ∎

The limsup is **not attained**: each *r*<sub>*j*</sub> has exponent below 3(*j*+1)/(*j*+3) < 3.

### 1.3 Mechanism and what the partial quotients do

After the square convergent *s*<sub>*j*</sub> (denominator *Q*<sub>*j*</sub> = 10<sup>2*j*!</sup>, next partial quotient ≈ 10<sup>(*j*−3)*j*!</sup>), the continued fraction of *y* is governed by 1/(*y* − *s*<sub>*j*</sub>) = 10<sup>(*j*+1)!</sup>/(2*x*<sub>*j*</sub>) − 1/(4*x*<sub>*j*</sub>²) + *O*(10<sup>−(*j*+1)!</sup>). Its rational part has denominator ≈ 4*U*<sub>*j*</sub>² ≈ 10<sup>2*j*!</sup>, so the tail has about 4*j*! digits of ordinary partial quotients and then a **second** giant quotient of size ≈ 10<sup>(*j*+1)!−4*j*!</sup> = 10<sup>(*j*−3)*j*!</sup>. The convergent in front of it is *r*<sub>*j*</sub>. Two different facts therefore have to be kept apart:

* Corollary 3 of Phase 80 (no two consecutive convergents are squares; Farey neighbours of a square are non-squares) controls only *adjacent* convergents. Adjacency does not force the exponent to be inherited, and here it is not: the convergents next to *s*<sub>*j*</sub> carry small partial quotients, while the giant quotient reappears several convergents later.
* The exponent is carried by a *second-order* approximation: the exact relation *t*/*x*<sub>*j*</sub> = 2/*m*<sub>*j*</sub> turns (1 + 2/*m*)² = 1 + 4/*m* + 4/*m*² into the rational function 1 + 4/(*m* − 1), which differs from it only at order 4/*m*³. The denominator *m* − 1 is not a square, so this approximant is not excluded by the "no rational squares" restriction, and it is a different object from the square *s*<sub>*j*</sub> and from its Farey neighbours.

Finite measurement (proxy *s*<sub>7</sub>, 8 988 partial quotients, a measurement and not a statement about *y*): the only partial quotients with at least 20 digits and denominators below 10<sup>8000</sup> are *s*<sub>4</sub> (24 digits), *r*<sub>4</sub> (24), *s*<sub>5</sub> (240), *r*<sub>5</sub> (240), two echoes (25 and 24 digits at *q* ≈ 10<sup>1249</sup>, 10<sup>1369</sup>), *s*<sub>6</sub> (2 160) and *r*<sub>6</sub> (2 160). The non-square exponent log *a*/log *q* of *r*<sub>*j*</sub> is 0.1369, 0.2490, 0.3332, matching (*j*−3)/(*j*+3).

### 1.4 Consequences and scope

*S*<sup>*F*</sup>(*x*) = *μ*<sub>sq</sub>(*x*²) (Phase 80 Theorem 2) is therefore **3** for this *x*, not an element of {1, 2}. The restriction to non-squares removes the exponent ∞ of the squares *s*<sub>*j*</sub> but only down to 3. The Phase 80 items "*μ*<sub>sq</sub> in [2, 3] open" (D4/D14) are settled for this witness. **Not claimed:** any statement for other Liouville *x*. Theorem 5′ of Phase 80 shows *μ*<sub>sq</sub> = ∞ is possible by design; whether *μ*<sub>sq</sub>(*x*²) ≥ 3 for every *x* with *μ*(*x*²) = ∞ is Open (the identity *t* = 2*x*<sub>*j*</sub>/*m* used above needs *x* − *x*<sub>*j*</sub> to be an exact reciprocal integer, which is special to the factorial construction).

## 2. The Tribonacci base

### 2.1 Arithmetic of *β*

*β* ≈ 1.83929 is a unit, norm(*β*) = 1, discriminant −44, irreducible (no rational root). Exactly, *x*³ − *x*² − *x* − 1 = (*x* − *β*)(*x*² + (*β*−1)*x* + *β*⁻¹) with *β*⁻¹ = *β*² − *β* − 1 (checker B1b). The quadratic has discriminant (*β*−1)² − 4/*β* ≈ −1.47 < 0, so *β*<sub>2</sub>, *β*<sub>3</sub> = *β̄*<sub>2</sub> are non-real and |*β*<sub>2</sub>|² = |*β*<sub>3</sub>|² = 1/*β* ≈ 0.5437 < 1 (their product with *β* is 1). Hence **both** conjugates have modulus *β*<sup>−1/2</sup> ≈ 0.737, *β* is a Pisot number and ℤ[*β*] = ℤ[1/*β*].

### 2.2 Greedy language

*T*(*x*) = *βx* − ⌊*βx*⌋ on [0, 1), digits in {0, 1}. The orbit of 1 is 1, *β*−1, 1/*β*, 0, so *d*<sub>*β*</sub>(1) = 111 and the quasi-greedy expansion is (110)<sup>∞</sup> (value (*β*⁻¹+*β*⁻²)/(1−*β*⁻³) = 1 exactly). A cylinder [*w*] of length *n* is the interval [*a*<sub>*w*</sub>, *a*<sub>*w*</sub> + *β*<sup>−*n*</sup>*τ*<sub>*w*</sub>) with *a*<sub>*w*</sub> = Σ*w*<sub>*i*</sub>*β*<sup>−*i*</sup> and *τ* ∈ {1, *β*−1, 1/*β*} according to the number *r* ∈ {0, 1, 2} of trailing ones. The automaton 0→0 (0), 0→1 (1), 1→0 (0), 1→2 (1), 2→0 (0) and 2→1 (**empty**) is closed under *τ* ↦ *βτ* − 1 and *τ* ↦ min(1, *βτ*). So the **admissible finite words are exactly the words without the factor 111**, their number is the Tribonacci sequence 2, 4, 7, 13, 24, 44, 81, 149, 274, 504, 927, 1 705, 3 136, 5 768 (checker B3b, with a brute-force comparison), and an infinite sequence is a greedy expansion iff it has no factor 111 and no tail (110)<sup>∞</sup>. The cylinders of each length tile [0, 1) exactly (equality in ℚ(*β*), *n* ≤ 8).

### 2.3 Parry law

Let *h*<sub>0</sub>(*x*) = 1 + *β*⁻¹·[*x* < *β*−1] + *β*⁻²·[*x* < 1/*β*] and *C* = ∫*h*<sub>0</sub> = 1 + *β*⁻¹(*β*−1) + *β*⁻³ = 3 − 2/*β* − 1/*β*² ≈ 1.6170.

**Theorem 2 (Parry measure, exact).** *h* = *h*<sub>0</sub>/*C* is a *T*-invariant density. For every admissible *w* of length *n* ≥ 2, μ[*w*] = *H*(*w*₁*w*₂)·*β*<sup>−*n*</sup>·*τ*<sub>*w*</sub>/*C*, with *H*(00) = *H*(01) = 1 + 1/*β* + 1/*β*² (= *β*), *H*(10) = 1 + 1/*β*, *H*(11) = 1. Numerically μ[0] = 0.61842, μ[1] = 0.38158, μ[00] = 0.33623, μ[01] = μ[10] = 0.28219, μ[101] = 0.12877, μ[110] = μ[011] = 0.09939.

*Proof.* *h*<sub>0</sub> is constant on [0, 1/*β*), [1/*β*, *β*−1), [*β*−1, 1) (note 1/*β* = *β*⁻¹ and *β*−1 = *β*⁻¹ + *β*⁻² are cylinder endpoints). The preimages of *x* are *x*/*β* and (*x*+1)/*β* (the second only if *x* < *β* − 1); the Perron–Frobenius identity *h*<sub>0</sub>(*x*) = *β*⁻¹[*h*<sub>0</sub>(*x*/*β*) + [*x* < *β*−1]*h*<sub>0</sub>((*x*+1)/*β*)] is an identity in ℚ(*β*) on each of the three pieces. Each cylinder of length ≥ 2 lies in one piece (*H* depends on the first two digits) and has length *β*<sup>−*n*</sup>*τ*. ∎ The checker verifies the identity on all three pieces, the cylinder formula for all 3 734 words of length ≤ 12, additivity on both sides (*m*<sub>0</sub>[*w*] = Σ<sub>*d*</sub> *m*<sub>0</sub>[*wd*] = Σ<sub>*d*</sub> *m*<sub>0</sub>[*dw*], *n* ≤ 9) and, independently, the Markov-chain derivation: states = trailing ones, right/left Perron vectors *v* = (1, 1/*β* + 1/*β*², 1/*β*), *u* = (1, 1/*β*, 1/*β*²), stationary law ∝ *u*<sub>*i*</sub>*v*<sub>*i*</sub>, *P*(0→1) = *v*₁/(*βv*₀), *P*(1→2) = *v*₂/(*βv*₁); the resulting μ[1] agrees with the density computation exactly. It is the measure of maximal entropy log *β*. Lebesgue measure of {*d*<sub>*n*</sub> = 1} for *n* = 1…14 is 0.4563, 0.4088, 0.3571, 0.3884, 0.3824, … → 0.3816. Ergodicity of *T* for μ (Rényi 1957, Parry 1960) is an **External input**, used only for Theorem 5.

Finite digit measurements (certified digits, 1 500 each; measurements only): freq(1) = 0.3720 (√2−1), 0.3727 (*e*−2), 0.3960 (π−3) against μ[1] = 0.3816 and 0.5; they are not evidence for Parry-normality.

### 2.4 No commutation

**Proposition 3.** With *M*<sub>*m*</sub>*x* = fract(*mx*): *T*(*M*<sub>*m*</sub>*x*) − *M*<sub>*m*</sub>(*Tx*) ≡ −*β*⌊*mx*⌋ (mod 1), because *m*⌊*βx*⌋ ∈ ℤ and *β*·*k* ∈ ℤ only for *k* = 0. The two maps commute at *x* iff ⌊*mx*⌋ = 0. Checked exactly on 216 pairs (*x* = *a*/*b*, *b* ≤ 8, *m* ≤ 6); they agree in 104 (all with ⌊*mx*⌋ = 0). Nothing in T1–T3 uses commutation: the separation sets *q*·(orbit point) are formed after iterating.

### 2.5 Separation inequalities (excluded cases first)

**Excluded cases.** (a) Field: *x* ∈ ℚ(*β*). With *D* the least positive integer with *Dx* ∈ ℤ[*β*] (ℤ[*β*] is the ring of integers, disc −44), *z* = *Dβ*<sup>*n*</sup>*x* ∈ ℤ[*β*] has integer trace *z* + *z*<sub>2</sub> + *z*<sub>3</sub>, so ‖*z*‖ ≤ |*z*<sub>2</sub>| + |*z*<sub>3</sub>| = 2|σ(*Dx*)|*β*<sup>−*n*/2</sup> → 0 (σ is either complex embedding; |σ(*y*)|² = *N*(*y*)/*y*). The conclusion of T1 fails for *Q* ≥ *D* and every threshold. Checker B7a: *x* = 1/2 (*D* = 2, *n*<sub>0</sub> = 14), *β*/3 (*D* = 3, 17), (1+2*β*+*β*²)/5 (*D* = 5, 22), 1/*β*² (*D* = 1, 9): ‖*Dβ*<sup>*n*</sup>*x*‖ < 1/(4*D*³) for all *n* ∈ [*n*<sub>0</sub>, 200]. (b) Terminating: *x* ∈ ℤ[*β*] ∩ [0, 1) has a finite greedy expansion (Frougny–Solomyak, context only, not re-verified); *T*<sup>*n*</sup>*x* = 0 for large *n*, so *q T*<sup>*n*</sup>*x* is an integer and every orbit threshold fails. Example: *β*<sup>−*k*</sup> = 0.0<sup>*k*−1</sup>1 (checker B7e). T2 excludes exactly the points with finitely many digits 1.

**Theorem T1 (power form, cost *Q*³).** Let *x* ∈ ℝ ∖ ℚ(*β*), *Q* ≥ 1, *N* ≥ 0. Then some *n* ≥ *N* satisfies |*qβ*<sup>*n*</sup>*x* − *a*| ≥ 1/(4*Q*³) for all integers 1 ≤ *q* ≤ *Q*, *a*.

*Proof.* Put *y*<sub>*n*</sub> = *β*<sup>*n*</sup>*x*; then *y*<sub>*n*+3</sub> = *y*<sub>*n*+2</sub> + *y*<sub>*n*+1</sub> + *y*<sub>*n*</sub>. Suppose the conclusion fails with δ = 1/(4*Q*³): for every *n* ≥ *N* there are *q*<sub>*n*</sub> ≤ *Q* and *a*<sub>*n*</sub> with *E*<sub>*n*</sub> = *q*<sub>*n*</sub>*y*<sub>*n*</sub> − *a*<sub>*n*</sub>, |*E*<sub>*n*</sub>| < δ. Multiplying the recurrence by *q*<sub>*n*</sub>*q*<sub>*n*+1</sub>*q*<sub>*n*+2</sub>*q*<sub>*n*+3</sub> gives the integer *J* = *q*<sub>*n*</sub>*q*<sub>*n*+1</sub>*q*<sub>*n*+2</sub>*a*<sub>*n*+3</sub> − *q*<sub>*n*</sub>*q*<sub>*n*+1</sub>*q*<sub>*n*+3</sub>*a*<sub>*n*+2</sub> − *q*<sub>*n*</sub>*q*<sub>*n*+2</sub>*q*<sub>*n*+3</sub>*a*<sub>*n*+1</sub> − *q*<sub>*n*+1</sub>*q*<sub>*n*+2</sub>*q*<sub>*n*+3</sub>*a*<sub>*n*</sub>, which equals minus the same combination of the *E*'s, so |*J*| < 4*Q*³δ = 1 and *J* = 0 (checker B6c verifies the identity on 100 random instances). Hence *r*<sub>*n*</sub> = *a*<sub>*n*</sub>/*q*<sub>*n*</sub> satisfies the same recurrence for *n* ≥ *N*, and so does *e*<sub>*n*</sub> = *y*<sub>*n*</sub> − *r*<sub>*n*</sub>, which is bounded by δ < 1. A solution is *e*<sub>*N*+*j*</sub> = *Aβ*<sup>*j*</sup> + *Bβ*<sub>2</sub><sup>*j*</sup> + *B̄β̄*<sub>2</sub><sup>*j*</sup>; boundedness forces *A* = 0, so *e* → 0 geometrically (both conjugates have modulus < 1). A ℚ-valued solution of the recurrence is *r*<sub>*N*+*j*</sub> = Tr<sub>ℚ(*β*)/ℚ</sub>(θ*β*<sup>*j*</sup>) for a unique θ ∈ ℚ(*β*) (the trace form is non-degenerate), that is θ*β*<sup>*j*</sup> + θ<sub>2</sub>*β*<sub>2</sub><sup>*j*</sup> + θ<sub>3</sub>*β*<sub>3</sub><sup>*j*</sup>. Then *β*<sup>*N*+*j*</sup>*x* = *r*<sub>*N*+*j*</sub> + *e*<sub>*N*+*j*</sub>; divide by *β*<sup>*j*</sup> and let *j* → ∞: *β*<sup>*N*</sup>*x* = θ ∈ ℚ(*β*), contradicting *x* ∉ ℚ(*β*). ∎ The hypothesis cannot be weakened (excluded case (a)). Checker B7g, *x* = √2 − 1 ∉ ℚ(*β*): the number of *n* ≤ 200 with a certified separation 1/(4*Q*³) is 100, 184, 195, 198, 200 for *Q* = 1, 2, 3, 5, 8, the last one at *n* = 199 or 200 (a finite measurement).

**Theorem T2 (orbit form, cost *Q*⁵, both conjugates).** Let *x* ∈ [0, 1) have infinitely many digits 1, *Q* ≥ 1, *N* ≥ 0. Then some *n* ≥ *N* satisfies |*qT*<sup>*n*</sup>*x* − *a*| ≥ 1/(18*Q*⁵) for all 1 ≤ *q* ≤ *Q*, *a*.

*Proof.* Put *t*<sub>*n*</sub> = *T*<sup>*n*</sup>*x*, δ = 1/(18*Q*⁵), and suppose that for every *n* ≥ *N* there are *q*<sub>*n*</sub> ≤ *Q*, *a*<sub>*n*</sub> with |*q*<sub>*n*</sub>*t*<sub>*n*</sub> − *a*<sub>*n*</sub>| < δ. Since *t*<sub>*n*</sub> ∈ [0, 1), 0 ≤ *a*<sub>*n*</sub> ≤ *q*<sub>*n*</sub>. Choose *n* ≥ *N* with *d*<sub>*n*+1</sub> = 1, so *t*<sub>*n*+1</sub> = *βt*<sub>*n*</sub> − 1 and *t*<sub>*n*</sub> ≥ 1/*β*. With *A* = *q*<sub>*n*</sub>*a*<sub>*n*+1</sub> + *q*<sub>*n*</sub>*q*<sub>*n*+1</sub> and *B* = *q*<sub>*n*+1</sub>*a*<sub>*n*</sub> (integers),

*A* − *βB* = −*q*<sub>*n*</sub>*E*<sub>*n*+1</sub> + *βq*<sub>*n*+1</sub>*E*<sub>*n*</sub>, so |*A* − *βB*| < (1 + *β*)δ*Q*.

Here 1 ≤ *A* ≤ 2*Q*², 0 ≤ *B* ≤ *Q*², so (*A*, *B*) ≠ (0, 0) and *F*(*A*, *B*) = *A*³ − *A*²*B* − *AB*² − *B*³ = ∏(*A* − *β*<sub>*i*</sub>*B*) is a non-zero integer (checker B6: exact factorisation *F* = (*A* − *βB*)(*A*² + (*β*−1)*AB* + *B*²/*β*) in ℚ(*β*), and *F* ≠ 0 on the box |*A*|, |*B*| ≤ 40). The second factor equals |*A* − *β*<sub>2</sub>*B*|² = |*A* − *β*<sub>3</sub>*B*|², so **both complex conjugates are controlled by one exact positive quadratic form**; its coefficients are positive, so on the box it is at most (4 + 2(*β*−1) + 1/*β*)*Q*⁴ = 6.22226…*Q*⁴. Therefore 1 ≤ |*F*| < (1+*β*)δ*Q*·6.2223*Q*⁴ = 17.667·δ*Q*⁵ < 1 (the product (1+*β*)(4 + 2(*β*−1) + 1/*β*) = 17.66679 < 18 is certified exactly), a contradiction. ∎

Checker B7b–d: 215 points (*u* + *vβ* + *wβ*²)/*D* in [0, 1), *D* ≤ 4, |*u*|,|*v*|,|*w*| ≤ 4, all with eventually periodic orbits (checked), 14 cycles of lengths 1, 2, 3, 4, 4, 8 (×7), 13, 13; the cycle {0} is the terminating case. For all 13 non-terminating cycles and *Q* ∈ {1, 2, 3, 4, 5, 6, 8, 10, 13, 21, 30} the certified separation *S*(*c*, *Q*) = max<sub>*z*∈*c*</sub> min<sub>*q*≤*Q*</sub> ‖*qz*‖ exceeds 1/(18*Q*⁵) by a wide margin (finite instances of T2: *S* ≥ 0.352, 0.228, 0.184, 0.087, 0.057, 0.057, 0.057, 0.057, 0.036, 0.021, 0.011). The **naive linear threshold 1/((1+*β*)*Q*) is false**: at *Q* = 4 the cycle (−1+*β*²/2) → (−1/2 −*β*/2 + *β*²/2) → 1/2 → *β*/2, containing the rational point 1/2, has *S* ∈ [0.08737, 0.08738] < 0.08805 (3 further failing pairs exist among the sampled *Q*). This is the analogue of Phase 80 Theorem 9(iii).

**Theorem T3 (almost everywhere, linear constant; External input).** For Lebesgue-almost every *x* ∈ [0, 1), for every *Q* the set of *n* with ‖*qT*<sup>*n*</sup>*x*‖ ≥ 1/(4*Q*) for all *q* ≤ *Q* has lower density at least 0.431. *Proof.* The bad set {*t* : ‖*qt*‖ < 1/(4*Q*) for some *q* ≤ *Q*} has Lebesgue measure ≤ 1/2; the Parry density is at most *β*/*C* (since *H*(00) = *β*), so its μ-measure is ≤ *β*/(2*C*) < 0.5688 and the good set has measure ≥ 0.4312 (certified). Ergodicity (Rényi, Parry; External input), Birkhoff, and countably many *Q*. ∎

**Scope and exponents.** T1 costs *Q*³, T2 costs *Q*⁵, T3 costs *Q*; compare 1·*Q* for integer bases (GF-589) and 2, 4 (Phase 80, §9) for *φ*. Whether 3 and 5 are necessary is **Open**. The pattern (power form: degree *d*; orbit form: 2*d* − 1) is visible in the proofs for an algebraic integer *β* > 1 of degree *d* whose other conjugates have modulus below 1, but only *d* = 3 (Tribonacci) is proved here, and the orbit exponent for φ (*d* = 2) improves as follows.

**Remark (E8, improvement of Phase 80 G2).** Phase 80 bounded |*t*<sub>*n*</sub> − *r*<sub>*n*</sub>| by δ instead of δ/*q*<sub>*n*</sub>. Redoing the T2 argument with φ: |*A* − φ*B*| < (1+φ)δ*Q*, |*A* − ψ*B*| = *A* + *B*/φ ≤ (2 + 1/φ)*Q*² = φ²*Q*², so 1 ≤ |*A*² − *AB* − *B*²| < φ⁴δ*Q*³ with φ⁴ = 3φ + 2 < 7 (certified, checker B9). Hence every *x* with infinitely many digits 1 has a cut with ‖*qT*<sup>*n*</sup>*x*‖ ≥ 1/(7*Q*³), improving 1/(9*Q*⁴). This is a one-line change to a published-in-repository proof and should be rechecked by the reviewer.

### 2.6 Candidate Lean 4 signatures (Wave 3; no file is added here)

```lean
namespace Phase81Bases

/-- Tribonacci norm form N(A - βB). -/
def tribNorm (A B : ℤ) : ℤ := A ^ 3 - A ^ 2 * B - A * B ^ 2 - B ^ 3

theorem tribNorm_ne_zero {A B : ℤ} (h : A ≠ 0 ∨ B ≠ 0) : tribNorm A B ≠ 0
-- no rational root of x^3 - x^2 - x - 1 (rational root theorem, candidates ±1)

theorem tribNorm_factor {β : ℝ} (hβ : β ^ 3 = β ^ 2 + β + 1) (A B : ℤ) :
    (tribNorm A B : ℝ) = (A - β * B) * ((A : ℝ) ^ 2 + (β - 1) * A * B + β⁻¹ * B ^ 2)

theorem trib_quad_le {β : ℝ} (hβ : 1 < β) {A B : ℤ} {Q : ℕ}
    (hA : 0 ≤ A ∧ A ≤ 2 * Q ^ 2) (hB : 0 ≤ B ∧ B ≤ Q ^ 2) :
    ((A : ℝ) ^ 2 + (β - 1) * A * B + β⁻¹ * B ^ 2) ≤ (4 + 2 * (β - 1) + β⁻¹) * (Q : ℝ) ^ 4

/-- finite separation core of T2: a nonzero integer norm and a small linear form cannot coexist -/
theorem trib_sep_core {β : ℝ} (hβ : β ^ 3 = β ^ 2 + β + 1) (h1 : 1 < β)
    {A B : ℤ} {Q : ℕ} (hAB : A ≠ 0 ∨ B ≠ 0)
    (hA : 0 ≤ A ∧ A ≤ 2 * Q ^ 2) (hB : 0 ≤ B ∧ B ≤ Q ^ 2) :
    1 ≤ |(A : ℝ) - β * B| * ((4 + 2 * (β - 1) + β⁻¹) * (Q : ℝ) ^ 4)

/-- integer step of T1: four-term identity and J = 0 when all errors are below 1/(4 Q^3) -/
theorem trib_int_step (q a : Fin 4 → ℤ) (E : Fin 4 → ℝ) {Q : ℕ} (hq : ∀ i, 0 < q i ∧ q i ≤ Q)
    (hE : ∀ i, |E i| < 1 / (4 * (Q : ℝ) ^ 3)) (hrec : /- y_3 = y_2 + y_1 + y_0, y_i = (a_i + E_i)/q_i -/ True) :
    q 0 * q 1 * q 2 * a 3 = q 0 * q 1 * q 3 * a 2 + q 0 * q 2 * q 3 * a 1 + q 1 * q 2 * q 3 * a 0
```

Priority for Wave 3: `tribNorm_ne_zero`, `tribNorm_factor`, `trib_quad_le` (finite algebra over ℤ and ℝ), then `trib_sep_core`. The bounded-recurrence step of T1 (decay, trace argument) and the cylinder-mass identity need more infrastructure and come second.

## 3. Four constant dossiers

**What a transfer needs.** Fix a base *b*. If for a real *x* one has |*x* − *p*/*q*| > *q*<sup>−*μ*</sup> for all reduced *p*/*q* with *q* ≥ *b*<sup>*n*₀</sup>, then a run of *L* equal digits after position *n* ≥ *n*₀ gives ‖*b*<sup>*n*</sup>*x*‖ ≤ *b*<sup>−*L*</sup>, a rational with denominator ≤ *b*<sup>*n*</sup> and error ≤ *b*<sup>−*n*−*L*</sup>, so *L* ≤ (*μ* − 1)*n*: every window [*n*, *μn*] contains a digit change, giving Ω(log *N*) transitions among the first *N* positions (checker C1 verifies the run lemma on 3 200 certified bits of *e*; C2 states it). The repository route is [GF-501](../../results.md#gf-501) (Phase 55 §1): for irrational *x* of finite irrationality exponent liminf *N*(1 − *D*<sub>*N*</sub>(*x*; *b*))/(log *N*)² ≥ 1/(log *b* · log *μ*(*x*)), and [CC-04](../../results.md#cc-04)/[CC-05](../../results.md#cc-05) for the binary transition form. **Both need a finite μ(x).** Qualitative transcendence gives only irrationality, hence infinitely many transitions, with no count or rate. A lower bound only for denominators *b*<sup>*n*</sup> would suffice but is not available either (see below).

### 3.1 Per-constant verdicts

| BC | Constant | Published effective measure of *x* itself | Verdict | Transition consequence |
| --- | --- | --- | --- | --- |
| BC-14 | *e*<sup>π</sup> | none located; finiteness of μ stated open (Waldschmidt 2004) | **Obstruction documented, not a missing source**; no finite μ | only "infinitely many"; no GF-501 coefficient |
| BC-15 | 2<sup>√2</sup> | none located; same condition | same | same |
| BC-19 | Γ(1/4) | μ ≤ 10<sup>143</sup>, valid for *h*(*p*/*q*) ≥ 10<sup>75</sup> (Bruiltet 2002, as quoted); existence of absolute *C*, κ with \|Γ(1/4) − *p*/*q*\| > *C*/*q*<sup>κ</sup> (Philippon 1999, as cited by Waldschmidt) | **Effective measure exists**; primary text of Bruiltet not read | GF-501 coefficient ≥ 0.004381 (*b* = 2), 0.001318 (*b* = 10); explicit-threshold transition count only beyond 10<sup>218</sup> |
| BC-20 | Γ(1/3) | μ ≤ 10<sup>151</sup>, *h*(*p*/*q*) ≥ 10<sup>79</sup> (Bruiltet 2002, as quoted) | same | coefficient ≥ 0.004149 (*b* = 2), 0.001249 (*b* = 10); count beyond 10<sup>230</sup> |

None of this changes a benchmark status. The coefficient says 1 − *D*<sub>*N*</sub> ≥ (*c* − ε)(log *N*)²/*N* eventually, a quantity that tends to 0: it gives no D⁺ < 1, no normality, no disjunctivity, and in particular not *t*(*x*) > 0 of CC-04. The repository rule "cannot promote a benchmark from conditional/External input" applies, and **no finite computation here** measures these constants.

### 3.2 *e*<sup>π</sup> and 2<sup>√2</sup>: the missing hypothesis

Both are values α<sup>β</sup>, i.e. exp of a linear form: *e*<sup>π</sup> = (−1)<sup>−*i*</sup> and 2<sup>√2</sup> = exp(√2 log 2). For rational *p*/*q*, |θ − *p*/*q*| ≍ |Λ| with Λ = β<sub>1</sub> log α<sub>1</sub> − log(*p*/*q*) (β<sub>1</sub> = −*i*, α<sub>1</sub> = −1, resp. β<sub>1</sub> = √2, α<sub>1</sub> = 2), a linear form in two logarithms with *fixed algebraic non-rational* coefficient on the first logarithm and a *variable* algebraic number α<sub>2</sub> = *p*/*q* of height log *q* in the second. Nonvanishing is Gelfond–Schneider/Baker. The missing piece is a bound |Λ| > *q*<sup>−*C*</sup>.

* **Located and read** (text of arXiv:math/0312440v2): M. Waldschmidt, *Open Diophantine Problems*, Moscow Math. J. 4 (2004), 245–305. §2.3 states that for Γ(1/4) absolute constants *C*, κ with |Γ(1/4) − *p*/*q*| > *C*/*q*<sup>κ</sup> exist ("proved only recently", citing P. Philippon, *Mesures d'approximation de valeurs de fonctions analytiques*, Acta Arith. 88 (1999), 113–127) and that "the similar problem for *e*<sup>π</sup> is not yet solved: there is no proof so far that *e*<sup>π</sup> is not a Liouville number". §4.3, after Conjecture 4.15 (the form |Λ| > exp{−*C*<sup>*n*</sup>*D*<sup>*n*+2</sup>(log *A*<sub>1</sub>)⋯(log *A*<sub>*n*</sub>)(log *B* + log *D*)(log *D*)}): "The result is proved now in the so-called rational case (β<sub>0</sub> = 0 and β<sub>*i*</sub> ∈ ℚ)… In the general case, one needs a further condition, namely *B* ≥ max log *A*<sub>*i*</sub>. Removing this extra condition would enable one to prove that numbers like *e*<sup>π</sup> or 2<sup>√2</sup> are not Liouville numbers." (The PDF text extraction drops the π and √ glyphs; the reading follows the sentence structure.)
* For these forms *B* = max *h*(β<sub>*j*</sub>) = *O*(1) while log *A*<sub>2</sub> ≥ log *q*, so the condition holds only for *q* ≤ exp(*B*) (checker C3). Restricting to dyadic or *b*-adic denominators does not help: Λ = π − log *m* + *n* log 2 has log *A*<sub>*m*</sub> ≈ *n* log 2 against *B* ≈ log *n*.
* Confirmation search (2026): the Wikipedia entry on Gelfond's constant says the same; recent arXiv preprints on irrationality exponents of logarithms (arXiv:2611.30820, 2610.28079) were located but concern logarithms of rationals, not *e*<sup>π</sup> or 2<sup>√2</sup>, and were not read.
* **Not located:** any theorem giving finite μ(*e*<sup>π</sup>) or μ(2<sup>√2</sup>) after 2004. Absence of a located source is not proof that none exists; the 2004 survey statement is a *documented state of the art*, not a proved impossibility. No transcendence measure of the form |*P*(*e*<sup>π</sup>)| (Mahler/Reyssat/Waldschmidt) was located either, and one would not substitute for a rational-approximation bound without a degree-1 specialisation of known strength. Nesterenko, *Modular functions and transcendence questions*, Mat. Sb. 187 (1996), 1319–1348 (announcement C. R. Acad. Sci. Paris 322 (1996), 909–914) proves the algebraic independence of π, *e*<sup>π</sup>, Γ(1/4): located by abstract only, qualitative, not read in full.

### 3.3 Γ(1/4) and Γ(1/3)

* **Source:** S. Bruiltet, *D'une mesure d'approximation simultanée à une mesure d'irrationalité : le cas de Γ(1/4) et Γ(1/3)*, Acta Arith. 104 (2002), no. 3, 243–281 (bibliographic record located via EuDML and arXiv:2611.01711; the Acta Arith. PDF could not be fetched: HTTP 502). The values μ(Γ(1/4)) ≤ 10<sup>143</sup>, μ(Γ(1/3)) ≤ 10<sup>151</sup>, with thresholds *h*(*p*/*q*) ≥ 10<sup>75</sup> and 10<sup>79</sup> and the inequality shape |Γ − *p*/*q*| > (1/(*qe*))<sup>10<sup>143</sup></sup> respectively 10<sup>151</sup>, are as quoted in the introduction of arXiv:2611.01711 (D. Niedbala Giraudin, unrefereed, first posted November 2026, which also claims 3.24·10<sup>26</sup> and 1.74·10<sup>26</sup>; **neither the theorem number nor the hypotheses of Bruiltet's paper were read, and the 2026 preprint was not checked**). Qualitative input: Chudnovsky 1976 (transcendence of Γ(1/4), Γ(1/3); not read), Philibert and Philippon (quantitative refinements, as cited in the preprint), Nesterenko 1996 above.
* **Transfer.** With μ(*x*) ≤ 10<sup>143</sup> in the Phase 55 §1 / GF-501 theorem: liminf *N*(1 − *D*<sub>*N*</sub>)/(log *N*)² ≥ 1/(log *b* · 143 ln 10); numerically ≥ 0.004381 for *b* = 2, 0.001318 for *b* = 10 (Γ(1/4)), 0.004149 and 0.001249 (Γ(1/3), 151) (checker C2b, rounded down; assumes the "log" of GF-501 is the natural logarithm). This is a **Paper proof with an External input (Bruiltet)** and requires only the exponent, not the threshold, since it is a liminf. For a *finite-N* explicit transition count the threshold *q* ≥ exp(10<sup>75</sup>), i.e. *n* ≥ 10<sup>75</sup>/ln 2 ≈ 1.44·10<sup>75</sup> binary positions, and the window ratio 10<sup>143</sup> give the first guaranteed transition only at *N* ≈ 10<sup>218.15</sup> and the *k*-th at ≈ 10<sup>75.16+143*k*</sup> (Γ(1/3): 10<sup>230.15</sup>, 10<sup>532.15</sup> for *k* = 1, 3): effective, but vacuous for any computation and giving no *D*<sub>*N*</sub> < 1 for any practical *N*.
* **What is still missing** for any normality-type conclusion: a *linear* density of transitions (equivalently the positive lower density *t*(*x*) of CC-04), which no irrationality exponent can give (compare CC-05, logarithmic count for ln 2). Evidence label of the whole dossier: **External input**; the two new coefficients are conditional on it.

## 4. Evidence per claim, decisive controls, strongest objection

| Claim | Evidence | Decisive control |
| --- | --- | --- |
| E1, E2 | Proof §1.2; exact integer comparisons for *j* = 4…7 (error, Legendre, reducedness, non-square); proxy CF of *s*<sub>7</sub> contains *r*<sub>4,5,6</sub> as convergents with the predicted giant quotient | the squares *s*<sub>*j*</sub> themselves (exponent ∞) are excluded; *r*<sub>*j*</sub> has *m* − 1 ≡ 3 (mod 4) |
| E3, E4 | exact in ℚ(*β*): factorisation, 14 levels of cylinders, tiling, 3 734 masses, two derivations of μ[1] | the forbidden word 111 gives an empty cylinder; Lebesgue ≠ Parry |
| E5 | proof T1; 100 random identities; 4 field examples; √2−1 | *x* ∈ ℚ(*β*) fails exactly as predicted |
| E6, E8 | proof T2; exact factorisation, certified 17.667 < 18; 13 cycles × 11 values of *Q* | linear threshold fails at *Q* = 4 on a 4-cycle containing 1/2; terminating points |
| E7 | proof T3 | uses External ergodicity |
| E9 | 216 pairs exact | commutation holds only when ⌊*mx*⌋ = 0 |
| E10, E11 | cited statements; arithmetic of C1–C3 | e^π/2^√2 have no finite μ available; Γ cases have |

**Strongest objection.** (i) E1 is a statement about one hand-built Liouville number whose structure (an exact reciprocal integer 1/(*x* − *x*<sub>*j*</sub>) = 10<sup>(*j*+1)!</sup>) is what produces *r*<sub>*j*</sub>; it says the restriction to non-squares is *not* robust, not that *μ*<sub>sq</sub> = 3 is typical. It contains no digit-distribution content (the Phase 79 and 80 objection applies in full). (ii) The Tribonacci exponents *Q*³ and *Q*⁵ are not shown necessary; the orbit result T2 is polynomial in *Q* and says nothing about Parry-normality of integer multiples. (iii) The dossier verdicts for BC-19/BC-20 rest on a theorem whose primary text I did not read, and the e^π/2^√2 verdict rests on one 2004 survey plus a 2026 search; a post-2004 theorem could exist.

**First remaining gaps.** E1: whether μ<sub>sq</sub>(*x*²) ≥ 3 for all *x* with μ(*x*²) = ∞ is Open; the exact asymptotics of *a*<sub>*n*+1</sub> after *r*<sub>*j*</sub> beyond the lower bound is not proved (only the proxy). E3–E8: sharp exponents; Parry-normality of *M*<sub>*m*</sub>*x* for Parry-normal *x*; other cubic Pisot bases (the same proof is expected to give exponent 2*d* − 1 for the orbit form, untested). E10, E11: read Bruiltet's Theorem (hypotheses, the meaning of *h*), and search for a post-2004 theorem on |*e*<sup>π</sup> − *p*/*q*|.

## 5. Next discriminating tests

1. Compute *μ*<sub>sq</sub> for *x* = Σ *b*<sup>−*k*!</sup> in another base *b* and for *x* = Σ 10<sup>−⌊θ<sup>*k*</sup>⌋</sup> (θ ≥ 2): does the exponent 3 persist, or does the exact-reciprocal identity fail and the value drop toward 2?
2. Build the Padé rewriting for a Liouville *x* whose convergent denominators are not powers of the base (Phase 80 Theorem 5′ type) and test whether *μ*<sub>sq</sub>(*x*²) is still ≥ 3.
3. Run the Tribonacci cycle table for a larger box (*D* ≤ 8) to see whether the best constant in T2 is nearer 1/(*c Q*³) than 1/(18*Q*⁵), and test the other cubic Pisot bases (β³ = 2β² − β… etc.) for the pattern 2*d* − 1.
4. For the dossiers: obtain Bruiltet's Theorem and the *h*-normalisation; search for any quantitative result for |*e*<sup>π</sup> − *p*/*q*| (Reyssat 1980, Waldschmidt, Philippon, David–Hirata-Kohno) and for 2<sup>√2</sup> (Gelfond 1949, Feldman 1971).

## 6. What the repository should (not) record from this note

No benchmark status changes; BC-14, BC-15, BC-19, BC-20 stay `open`/`no_barrier_recorded`; the only candidate registry-level facts are E1 (a Paper proof about a designed number) and the E10/E11 *dossier entries* as External input with the caveats above. Nothing here is a proof about any classical constant's digits.

## 7. Lean candidates summary

See §2.6. For E1 a Lean statement would be the exact integer inequality (ii) and the mod-4 non-square lemma: `theorem rj_error (j : ℕ) (hj : 4 ≤ j) : …`; its content is elementary but the real-number tail needs a short convergence lemma, so it is lower priority.

## 8. Notation and conventions

*h* in the Bruiltet threshold denotes the (absolute logarithmic) height as quoted; the checker uses the reading *q* ≥ exp(10<sup>75</sup>) and states it. All printed decimal bounds in the checker are rounded outward except columns marked "display". The Phase 79–80 conventions for ‖·‖, reduced fractions and the score *S*<sup>*F*</sup> are unchanged.

## 9. Replay

From this folder, on Hail (`ssh -o BatchMode=yes hail`, Python 3.14.4, not WSL, in a private `mktemp -d /tmp/phase81e.XXXXXX` removed by a `trap … EXIT`; `~/wave3b-timing` untouched):

```
python3 -I -B check_bases81.py > out_n.txt      # exit 0, about 3 s
python3 -I -B -O check_bases81.py > out_o.txt   # exit 0
cmp out_n.txt out_o.txt                         # identical
cmp out_n.txt expected_output.txt               # identical (sha256 below)
```

The checker uses no assertion statement, so `-O` removes nothing and the outputs coincide. Output uses LF line endings (the checker writes bytes to stdout). SHA-256 of the LF blobs: `check_bases81.py` `127983f0c6f26d13489c3b6fc2186b4c5c6b122e563e0c33a9df3739ed4edf93`; `expected_output.txt` and both Hail outputs `bd3420fa806a0e8c47527153c17f189f3290d9e7b33234b0fe98814c862ce7b5` (104 lines, 11 403 exact checks). The same output was produced locally under Python 3.13.13 (plain). The README digest is reported in the return message, not here, to avoid a circular hash.
