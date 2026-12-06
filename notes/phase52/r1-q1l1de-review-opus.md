# Phase 52 R1-Q1L1DE-Opus · Cross-provider adversarial review of W1-Q1, W1-L1 and W1-DE

Reviewer: Claude Opus 5.5 (Anthropic), reviewing three lanes written on OpenAI and other non-Anthropic models. Base revision `8b257de4eaae2111205008410a41394956066071` (working-tree notes and scripts, untracked). This review edits no file other than itself. It ran no `lake build`, did not use Hail and made no git writes.

**Cross-provider AI review is not independent human peer review.** The verdicts below record one AI model's adversarial check of another model's paper deductions and finite certificates. They do not change any evidence label or benchmark status.

| Lane | Note | Verdict |
|---|---|---|
| W1-Q1 (Sol) | `w1-q1-quadratic-rigidity-sol.md` | **Accept with minor fixes** |
| W1-L1 (Sol) | `w1-l1-log2-taylor-sol.md` | **Accept with minor fixes** |
| W1-DE (Astra) | `w1-de-e-pi-stoneham-astra.md` | **Accept with minor fixes** |

I found no Critical or Major defects. Every identity, constant and inequality listed in the review brief was rederived by hand, and the result is recorded below.

## 0. Dual-mode replay and AST audit

Windows 11, CPython 3.13.13, repository root, `python -I -B` and `python -I -B -O`.

| Script | Exit (both) | stderr | stdout bytes | stdout SHA-256 (both modes) | Script SHA-256 | Matches note |
|---|---|---|---|---|---|---|
| `phase52_q1_quadratic_rigidity_sol.py` | 0 / 0 | empty / empty | 215 | `42de57ed…0024c` | `880279b3…1f532f` | yes / yes |
| `phase52_l1_log2_taylor_sol.py` | 0 / 0 | empty / empty | 516 | `64854b06…94bb` | `9c81acf0…be88d` | yes / yes |
| `phase52_de_e_pi_stoneham_astra.py` | 0 / 0 | empty / empty | 323 | `0fd8b1b1…1527` | `06df8bc0…2c20` | yes / yes |

In each pair the stdout files are byte-identical (`cmp`). All six full hashes match the hashes stated in the notes. The printed counts match the prose: Q1 has 1024 two-scale checks and 16384 linked recurrences. L1 has 599 overlaps, 23,217 indices, 88 nearby pairs, 32 fitted pairs, 13,788 head orders, 31,548 lifts and 79 rigid pairs. DE has 810 values, 486 differences (324 nonzero and 162 zero), 4,200 pairs, 168 candidates, 1,004 triples, 7 shells, 192 translates and 3,264 tests.

**Independent AST audit** (my own walker, not the embedded one). It found zero `ast.Assert` nodes, zero `ast.Div`/true-division `BinOp`/`AugAssign` nodes, zero float or complex constants, no calls to `float`/`complex`/`eval`/`exec`, no negative literal exponents and no float-returning `math` functions. The only `math` attributes in DE are `math.floor`/`math.ceil` at lines 183 and 185. Both apply only to `Fraction` objects, which return exact `int`s through `__floor__`/`__ceil__`. The `float`/`complex` `Name` hits at Q1:21 and DE:198 are the audits' own type tuples. Imports are standard library only. Because no script contains assertions, `-O` cannot change behaviour, and the identical outputs confirm it.

## 1. W1-Q1 — binary quadratic saturation (Sol)

### Checks performed

- **(1) prefix-norm identities.** Write *L*<sub>*k*</sub> = Σ<sub>*i*,*j*≤*k*, *i*+*j*>*k*</sub> *a*<sub>*i*</sub>*a*<sub>*j*</sub>2<sup>2*k*−*i*−*j*</sup> ≥ 0. Since *T*<sub>*k*</sub> = 2<sup>*k*</sup>(−*C* − Σ<sub>*n*≤*k*</sub>(*r*<sub>*n*</sub>+*Ba*<sub>*n*</sub>)2<sup>−*n*</sup>), the *Bbp* and *Cb*² terms cancel exactly in *Q*<sub>*k*</sub> + *bT*<sub>*k*</sub>, which gives *L*<sub>*k*</sub>. At 2*k* the pairs split three ways: prefix×prefix (*p*², always ≤ 2*k*), cross pairs (2Σ*a*<sub>*i*</sub>*q*<sub>*k*−*i*</sub> = 2*X*<sub>*k*</sub>), and tail×tail (sum > 2*k*, excluded). The linear part is *B*(*bp* + *q*<sub>*k*</sub>). This gives *T*<sub>2*k*</sub> = −*Q*<sub>*k*</sub> − *Bq*<sub>*k*</sub> − 2*X*<sub>*k*</sub>. Identity (2) follows by substitution. **Correct.**
- **Valuation and congruence.** With *p* = 2<sup>*v*</sup>·odd and *m* = *k* − *v* ≥ 1, *v*<sub>2</sub>(*Bbp*) ≥ 2*v* + *m* and *v*<sub>2</sub>(*Cb*²) ≥ 2*v* + 2*m*. This forces *v*<sub>2</sub>(*Q*<sub>*k*</sub>) = 2*v* for every *m* ≥ 1, including odd *B* at *m* = 1. For *m* ≥ 3, odd² ≡ 1 (mod 8) gives *Q*<sub>*k*</sub> ≡ 2<sup>2*v*</sup> (mod 2<sup>2*v*+3</sup>). **Correct.**
- **(3) and the spacing example.** *Q*<sub>*k*</sub> = *b*²*P*(*y* − *u*/*b*) = −(2*y*+*B*)*bu* + *u*², where 2*y*+*B* = √8 or √5. If *s* ≥ 2*k* then −*Q* < √8·2 ≈ 5.66 < 6 ≤ 7. In the complements, *s* ≥ 2*k*+3 gives *Q* < 2√8/8 + tiny < 1. **Correct.**
- **(4) reflection.** I checked *C* − *C*′ = −1 − *B* at *k* = 0, and the recurrence step Δ<sub>*k*</sub> = 2Δ<sub>*k*−1</sub> − (*k*−1−2*S*(*k*−1)) − (−2−*B*+2*a*<sub>*k*</sub>) = *k*−1−2*S*(*k*)−*B*. **Correct.** The parity counts for even and odd *B* and the asymptotic *c*√*N*·(1/2 + 1/√2 − 1/2) = (*c*/√2)√*N* are also correct.
- **(5) Parseval and Abel.** ‖*F*(*te*<sup>*iθ*</sup>)²‖<sub>1</sub> = *F*(*t*²). *c*Γ(3/2) = √(8/π)·√π/2 = √2, so *F*(*t*²) ∼ √2(1−*t*²)<sup>−1/2</sup> ∼ (1−*t*)<sup>−1/2</sup>. The kernel's *L*¹ norm is *O*(log). Squaring ‖*H*‖<sub>2</sub> ≥ ‖*H*‖<sub>1</sub> gives (1−*s*)Σ(*r*<sub>*j*</sub>−2)²*s*<sup>*j*</sup> ≥ (1+*t*)(1−*o*(1)) → 2 with *s* = *t*². The Abelian step from partial sums ≤ (2−ε)*N* to Abel means ≤ 2−ε is standard. **Constant 2 correct.**
- **(6).** For 0 ≤ *r* ≤ *R*, (*r*−2)² ≤ max(2, *R*−2)·|*r*−2|, so the *L*¹ saturation hypothesis removes every bounded level. **Correct.**
- **Carry bound 2/9.** *H* = (2*z*−1)*D* + (*T*<sub>0</sub>−2) − *BF* is verified coefficientwise, using 2·2 − 2 − 2 = 0. ‖*BF*‖<sub>2</sub> = *O*((1−*t*)<sup>−1/4</sup>) and sup|2*z*−1| = 1+2*t* → 3. Then ‖*D*‖<sub>2</sub>² ≥ (1−*t*)<sup>−1</sup>/9, and the Abel factor (1+*t*) → 2 gives **2/9. Correct.**
- **Quasi-Sidon remark.** For *r*<sub>*n*</sub> > 2 the excess of distinct unordered pairs at *n* is at most (*r*<sub>*n*</sub>−2)/2. The bound is valid and its diagonal term is superfluous. I checked (1/4 + 1/(π+2)²)<sup>−1/2</sup> ≈ 1.864 > *c* ≈ 1.596.
- **§4 synthetic model.**
  - *Schedule.* *m*<sub>*j*</sub> ≤ √*j*. Gaps exceed (π/8)(2*j*+1) − 1 − √*j* ≥ 2 at *j* ≥ 64. Occupied positions equidistribute modulo every fixed *m*. *V*(*N*) = 2*N* + *O*(√*N*) from the lattice annulus of radial width *O*(*N*<sup>−1/4</sup>).
  - *Nonnegativity.* For *B* ≤ 1 with states in {2,3}: 4 − 3 − 1 ≥ 0, and *B* < 0 only helps. For *B* = 2, a drop to 1 occurs only at even occupied *k* with *d*<sub>*k*</sub> = 1. The next index is odd and unoccupied, with column 2 − 2 = 0. At occupied *k* with prior carry ≥ 2 the column is ≥ *d*<sub>*k*</sub>.
  - *Upper cap.* The baseline column is at most 6 − 2 + 4 = 8 (*B* = −4), and *S*(*k*−1) ≥ 8 beyond 8192. The reflected cap is equivalent to *r̃* ≤ *S*(*k*−1).
  - *Parity.* Reflected parity follows from *d* + *d*′ = 1 at even *k*.
  - *Pulses.* After ℓ = *j*−3 doublings the carry is 2<sup>*j*−2</sup>, so the peak is 2<sup>*j*−1</sup>−2, which is even and ≤ *c*2<sup>*j*</sup>. The signed and absolute cost per annulus is *O*(2<sup>*j*</sup>), so *O*(√*N*) in total, with *O*((log *N*)²) extra cuts. For the previous annulus, 1024·4<sup>*j*−2</sup>/4<sup>*j*+1</sup> = 16 and 1024·4<sup>*j*−3</sup>/4<sup>*j*+1</sup> = 4. Polynomial growth of the states makes them genuine analytic tails. **All correct.**
  - *Bridge.* The bridge cut *L*+1 can in principle produce a negative column at *L*+2 (for example *B* = 1 with *T*<sub>*L*+1</sub> = 1 and *T*<sub>*L*+2</sub> = 3). For the chosen *L* this is excluded only by the finite verifier, which the note states.
- **Boundary statement.** *T*\*<sub>*k*</sub> − *W*<sub>*k*</sub> = −2<sup>*k*</sup>*P*(*y*) and |*W*<sub>*k*</sub>| ≤ Σ<sub>*n*>*k*</sub>(*n* + |*B*|)2<sup>*k*−*n*</sup> = *O*(*k*). **Correct.**
- **Script.** The Machin bounds are valid: the 15-term partial sum ends on a positive term, so it is an upper bound, and the next term gives the lower bound. The pulse states 4, 8, 16 and peak 30 are correct, and `check_two_scales` implements (1) literally.

### Findings

- **Critical:** none.
- **Major:** none.
- **Minor**
  1. §1, "Hence *v* tends to infinity in density under saturation". The argument uses only *S*(*N*) = *o*(*N*), so the conclusion holds for every sparse sequence. Say so, so that the reader does not take it as a consequence of saturation.
  2. §4 bridge. State explicitly that nonnegativity at *L*+1 and *L*+2 is a finite fact for the stated *L*. As the counterexample above shows, it does not follow from the {2,3} argument.
  3. External inputs. I could not independently check the Kruer–Kohlmeyer preprint (`hexagon:2611.00761v1`) or the exact hypothesis of Pikhurko's Theorem 3. Both are correctly labelled **External input** and neither carries any conclusion of the lane.
- **Nit**
  1. The 2/9 uses sup|2*z*−1| over the whole circle, so it is valid but probably not sharp. A remark would prevent over-reading it as optimal.
  2. In the verifier, the line `relaxed linked recurrences: 16384` prints `4*(model_limit//2)` rather than a running tally. The loop does execute exactly that many checks.

## 2. W1-L1 — ln 2 Taylor numerator on overlapping prime blocks (Sol)

### Checks performed

- **§1 overlap.** |*J*| = (2*p*−*q*−1)/2 ≥ 9*p*/20 − 1/2 when *q* ≤ 11*p*/10. For *k* = 2*n* ∈ [*q*+1, 2*p*−2], only *j* = *p* and *j* = *q* carry those primes, and *p*² > *k*. The tags *a* ≡ 2<sup>*k*−*r*</sup> (mod *r*) are right, and *t*<sub>2*n*</sub> < 1/(2*n*+1) ≤ 1/(*q*+2). In the double orthogonality, for gcd(*h*, *pq*) = 1 only *n* ≡ *m* mod lcm(ord<sub>*p*</sub>4, ord<sub>*q*</sub>4) survive, which gives ≤ ⌈*B*/*d*⌉/*B*, with equality when *B* ≤ *d*. **Correct.**
- **§2 lattice criterion.** At fresh *k*, *v*<sub>*r*</sub>(*D*<sub>*k*</sub>) = 1 because *r* > *k*/2 ≥ √*k*. The lift is then equivalent to *v*<sub>*r*</sub>(δ) ≥ 1. Combined with *D*<sub>*s*</sub>δ ∈ ℤ this gives δ ∈ (*Q*<sub>*S*</sub>/*D*<sub>*s*</sub>)ℤ. The proxy tail is *t*<sub>*k*</sub> + 2<sup>*k*−*s*</sup>(*b*−δ). Open windows of length *m*<sub>−</sub>+*m*<sub>+</sub> with period γ cover ℝ exactly when γ < *m*<sub>−</sub>+*m*<sub>+</sub>. **Correct.**
- **Margins.** ℓ<sub>*k*</sub> < *t*<sub>*k*</sub> follows from Jensen with Σ*j*2<sup>−*j*</sup> = 2. For the upper margin, the tangent of *g* at *k*+2 has zero weighted first moment, and the *j* = 1 residual is (1/2)·*g*″(ξ)/2. Here *g*″ = 2(3*z*²+3*z*+1)/(*z*³(*z*+1)³) ≥ 6/(*z*+1)⁴, which gives *u*<sub>*k*</sub> − *t*<sub>*k*</sub> ≥ 3/(2(*k*+3)⁴). **Correct.**
- **(1).** *m*<sub>+</sub> ≥ 2<sup>*s*−*K*</sup>·3/(2(*K*+3)⁴) by monotonicity, so (1) ⇔ γ ≤ that bound. The choice δ = γ⌊*b*/γ⌋ works. **Correct.**
- **§3 band.** *s* = *p*−1, *K* = 2*q*−2, and *K*−*s* = 2*q*−*p*−1 ≤ 6*p*/5 − 1. Every prime in [*p*, *q*] exceeds *s*, so *Q*<sub>*S*</sub> = ∏*r* and log *Q*<sub>*S*</sub> ≤ *p*/10 + *o*(*p*). The constant 6 log 2/5 + 1/10 ≈ 0.8318 + 0.1 = **0.9318 < 1**. The four-term bound exp(0.7) ≥ 2.0022 is valid.
  - *Lifts on both full blocks.* Prime *r* ∈ [*p*, *q*] is fresh exactly on [*r*, 2*r*−1]. Inside the window this covers every even order of *I*<sub>*p*</sub> (prime *p*: [*p*, 2*p*−1] ⊃ [*p*+1, 2*p*−2]) and of *I*<sub>*q*</sub> (prime *q*: [*q*, 2*q*−2]). The verifier tests every fresh order of every band prime in the window (31,548 checks). Primes in ((*p*−1)/2, *p*) are **not** imposed. The note's scope ("all lifts at primes in [*p*, *q*]") states this correctly.
- **Test points.** For *y* = 2/3, the base-4 fixed point gives the chord bound 2π|*h*|/(*q*+2). For *y* = 2/5 = 0.(12)<sub>4</sub>: *w*(2/5) = cos 84° ≈ 0.105 ∈ (0, 1/2) and *w*(3/5) = cos 156° ≈ −0.914 ∈ (−1, −1/2). In both cases *G* < 0. The orbit relation *e*(−4*c*) = −*e*(−*c*) is the Phase 50 reduction to three frequencies. **Correct.**
- **Irrational avoider.** Concatenating the base-4 pairs 21 and 12 never produces three equal digits in a row. The compact set contains neither 1/3 = 0.(1)<sub>4</sub> nor 2/3 = 0.(2)<sub>4</sub>. The only interior zero of *G* on [1/3, 2/3] is at *w* = −*v*<sub>0</sub>, that is 7/15 = 0.(13)<sub>4</sub>, which contains digit 3. **Correct.**
- **§4 all-fresh rigidity.** The union of fresh primes over even *k* ∈ [*q*+1, 2*p*−2] is (*s*/2, *K*], with *r*² for *r* ≤ *s* and *r* for *r* > *s*. This gives log γ = *K* − *s* + *o*(*p*) and log(γ/2<sup>*s*</sup>) ≥ 2*p* − 1.1(1+log 2)*p* + *o*(*p*) ≈ **0.1376*p***. Since |δ| < 2<sup>*s*</sup>+1 < γ, δ = 0. **Correct.** The verifier's `multiplier` independently reproduces ∏(*r*² or *r*).

### Findings

- **Critical:** none.
- **Major:** none.
- **Minor**
  1. Header item 5 and §3 should say up front that the band proxies carry a huge non-anchored offset δ (|δ| ≈ 2<sup>*s*</sup>|*y*−*x*|). §4 shows that adding the fresh lifts of primes in ((*p*−1)/2, *p*) already forces δ = 0. The barrier is therefore specific to the band [*p*, *q*], and §3's last sentences say this only in passing.
  2. §3, "strictly negative values of *G* since 0 < *v*<sub>0</sub> < 1/2". The operative facts are *w*+1 > 0, *w* − 1/2 < 0 and *w* ≠ −*v*<sub>0</sub> at the two orbit points. Rephrase.
- **Nit**
  1. §2 uses *v*<sub>*r*</sub>(*D*<sub>*k*</sub>) = 1 at fresh orders without stating *r*² > *k*.

## 3. W1-DE — Stoneham incomplete periods, Euler runs, π moving origins (Astra)

### §1 Stoneham word law at depth *M*<sub>*k*</sub> ≍ log *k* log log *k*

- **Coefficients.** Expanding (*U*<sup>5<sup>*i*</sup>*x*</sup> − *U*<sup>5<sup>*i*+1</sup>*x*</sup>)/(5<sup>*i*</sup>*x*) gives *c*<sub>*n*</sub> = λ<sup>*n*+1</sup>(1−5<sup>*n*+1</sup>)Σ*h*<sub>*i*</sub>5<sup>*in*</sup>/(*n*+1)!. **Correct.** Integrality holds because *v*<sub>3</sub>((*n*+1)!) ≤ *n*/2. The factor 1−5<sup>*n*+1</sup> ≠ 0, and Σ*h*<sub>*i*</sub>*Y*<sup>*i*</sup> vanishes at only finitely many of the distinct values 5<sup>*n*</sup>, so some *c*<sub>*n*</sub> with 3 ∤ *n* is nonzero. For *p* = 2: *v*<sub>2</sub>(log(−3)) = 2, the Laurent coefficient at *n* = −1 is −*h*, and *F*(3<sup>*k*</sup>) = 3<sup>3<sup>*k*</sup>−*k*</sup>.
- **Does *p* ∤ *n* survive the *p*-adic limit?** Yes. For the fixed index *n*<sub>0</sub>, |*c*<sub>*n*<sub>0</sub></sub>*n*<sub>0</sub><sup>*d*</sup>|<sub>*p*</sub> = |*c*<sub>*n*<sub>0</sub></sub>|<sub>*p*</sub> for every *d*, because *n*<sub>0</sub><sup>*d*</sup> is a unit. Elements of fixed absolute value form a closed set, so the coefficientwise limit keeps that absolute value. Uniform tail decay (|*c*<sub>*n*</sub>*n*<sup>*d*</sup>| ≤ |*c*<sub>*n*</sub>| → 0) upgrades coefficientwise convergence to sup-norm convergence, hence to uniform convergence on units. The finite-zero step is Strassmann's theorem applied to the nonzero limit, composed with the injective map *t* ↦ *b*<sup>*i*</sup>*e*<sup>γ*t*</sup>, where 25<sup>ℤ<sub>3</sub></sup> = 1+3ℤ<sub>3</sub> and 9<sup>ℤ<sub>2</sub></sup> = 1+8ℤ<sub>2</sub>. The contradiction argument for the Haar proportion is then sound, uniformly in *d*.
- ***v*<sub>*p*</sub>(γ<sup>*d*</sup>/*d*!) and *v*<sub>*p*</sub>(*B*<sub>*d*</sub>) when *d* = *O*(log *J*).** *v*<sub>*p*</sub>(γ<sup>*d*</sup>/*d*!) ≤ 3*d* = *O*(log *J*). The bound *v*<sub>*p*</sub>(*B*<sub>*d*</sub>(*x*)) ≤ √*J* holds off an *o*(1) set of classes because *s* ≥ *J*/3 → ∞ and √*J* → ∞ jointly, and the compactness statement is uniform in *d*. This gives *a* ≥ *J*/4 − 3*d* − √*J* ≥ *J*/5 and *a* ≤ *J*/4 + *d* ≤ *J*/3. **Controlled.**
- **Parameter inequalities.** *f*(*m*) = (*m* − *J*/4)/(2*m* + *J*) is increasing, so *s* ≥ 7*J*/20 − 1 > *J*/3 at *m* = 2*J*, and *s* < *J*/2. Also *m* − *ds* ∈ [*J*/4, *J*/4 + *d*) and (*d*+1)*s* ≥ *m* + *J*/12 − *d* ≥ *m*. From *d* ≤ ⌈⌊log<sub>2</sub>*J*⌋/2⌉ we get **2<sup>*d*</sup> ≤ 2√*J***, hence *J*/(*d*2<sup>*d*</sup>) ≥ √*J*/(2*d*) → ∞. **All correct.**
- **Taylor polynomial.** *F*(*xe*<sup>*w*</sup>) = Σ*w*<sup>*j*</sup>*B*<sub>*j*</sub>(*x*)/*j*! with *w* = γ*p*<sup>*s*</sup>*y*. Terms of degree > *d* have valuation ≥ *s*(*d*+1) ≥ *m* because *v*(γ<sup>*j*</sup>/*j*!) ≥ 0. **Correct** (the verifier checks 810 values).
- **Differencing.** After *d*−1 differences the slope has denominator ≥ *p*<sup>*J*/5 − *J*/32 − *O*(log *J*)</sup> > *p*<sup>*J*/8</sup> and ≤ *p*<sup>*J*/3</sup>. The geometric bound is *O*(*p*<sup>*J*/3</sup>/*N*′) with *N* ≥ *p*<sup>*J*/2</sup>. The van der Corput step as written gives (*N*′+*B*)/(*N*′*B*)²·(*BN*′ + *B*²*N*′*U*) ≤ 2/*B* + 2*U*<sub>*j*+1</sub>, so the stated 4/*B* + 4*U*<sub>*j*+1</sub> is valid with room to spare. For the induction, *U*<sub>*j*</sub>² ≤ 4δ + 32δ<sup>*e*<sub>*j*+1</sub></sup> ≤ 36δ<sup>*e*<sub>*j*+1</sub></sup>, so *U*<sub>*j*</sub> ≤ 6δ<sup>*e*<sub>*j*</sub></sup>, and ***U*<sub>0</sub> ≤ 8δ<sup>1/2<sup>*d*−1</sup></sup>** holds. With δ ≤ *p*<sup>−*J*/(32*d*)</sup> + *p*<sup>−*J*/6</sup>, the bound tends to 0 exactly because *J*/(*d*2<sup>*d*</sup>) → ∞.
- **§1.4 return to digits.** I checked the count of tuples, 6<sup>*W*</sup>6<sup>*L*</sup>C(*L*+1, *a*)*p*<sub>*W*</sub><sup>*a*</sup> (the same as the reviewed GF-468 count), and the order of limits (*W* first, then *L*, then the epoch). Also checked: the boundary costs *O*(*J*/*M*<sub>*k*</sub>) = *O*(1/log *J*), the Markov step and the passage from epochs to natural density. The identities *F*<sub>*i*</sub>(5<sup>*k*</sup>) = *F*<sub>0</sub>(5<sup>*k*+*i*</sup>) correctly give the joint law of *L* consecutive forcings. **Correct**, given the inherited GF-468 dictionaries and slice identity.

### §2 Euler

- **Column inversion.** Inverting [[*E*<sub>*k*</sub>, *E*<sub>*k*−1</sub>], [*D*<sub>*k*</sub>, *D*<sub>*k*−1</sub>]] (determinant 2σ) gives 2(*p*, *q*) = *a*(*E*<sub>*k*</sub>, *D*<sub>*k*</sub>) + *b*(*E*<sub>*k*−1</sub>, *D*<sub>*k*−1</sub>). **Correct.** Both *a* and *b* are **odd**, because every *D*<sub>*k*</sub> and *E*<sub>*k*</sub> is odd (*D*<sub>*k*+1</sub> ≡ *D*<sub>*k*−1</sub> mod 2), *q* is even and *p* is odd.
- **Selected index.** *D*<sub>*k*</sub>(*qe*−*p*) − *q*ε<sub>*k*</sub> = σ*b* gives *q*(*qe*−*p*) = σ*br* + *r*²*D*<sub>*k*</sub>ε<sub>*k*</sub>. In the alternative case of the index selection, *q*/*D*<sub>*j*+1</sub> > 3/8.
- **Error bound.** With *x* ≤ 1/(4*k*−2), *D*<sub>*k*</sub>|ε<sub>*k*</sub>| < 2/(4*k*+2) and |*b*| ≤ 8*U*, the error is < 32*U*²(1/(4*k*−2) + 1/(4*k*+2)) ≈ 16*U*²/*k* **< 64*U*²/*k***. Correct, and conservative.
- **Exclusion of 1/2.** |*ab*| = 1 makes *q* = (*D*<sub>*k*</sub> ± *D*<sub>*k*−1</sub>)/2. These are exactly the intermediate convergent denominators (3, 4; 32, 39; 465, 536; …). The even one is GF-469's *B*<sub>*k*−1</sub>, whose only powers of two are 4 and 32. **Correct.**
- **Even nearest *p*.** *C*<sub>*n*</sub> = 4<sup>*v*</sup>*Q*|*Qe*−*P*|. *Q* → ∞, and *v* stays bounded by GF-469's all-shift minimum 32(87−32*e*) ≈ 0.479. Any *v* ≥ 1 gives a factor ≥ 4·(1/2). **liminf ≥ 3/2 follows.**
- **Run spacing.** 2<sup>*H*<sub>*n*</sub></sup>‖2<sup>*n*</sup>*e*‖ = 1 − ‖2<sup>*t*</sup>*e*‖ ∈ (1 − 2<sup>−*L*</sup>, 1 − 2<sup>−*L*−1</sup>), so 0 < *U* − *C*<sub>*n*</sub> < *U*2<sup>−*L*</sup>. *k* ≥ 256·4<sup>*d*</sup> gives error ≤ 1/4, so |*U* − *C*<sub>*n*</sub>| ≥ 1/4 and **L ≤ d+1**. *D*<sub>*k*</sub> ≤ (4*k*+3)<sup>*k*</sup> gives *k* ≫ *n*/log *n*, and 4<sup>*d*</sup> ≤ *n*<sup>1−2ε</sup>. **Correct.**
- **Counting.** Identity (2) telescopes correctly. The conditional coefficient 1/(1 − *g*/*h*) is correct because every δ<sub>*i*</sub> > 0 once *n*<sub>*i*+1</sub> < 2*n*<sub>*i*</sub>. The countermodel *n*<sub>*i*+1</sub> = 2*n*<sub>*i*</sub> − ⌈log<sub>2</sub>*n*<sub>*i*</sub>⌉ has summable δ<sub>*i*</sub>.
- **Finite probe (finite measurement only).** Over the first 3,000 shifts the minimum of *C*<sub>*n*</sub> is at *n* = 5 (0.4794), and *C*<sub>*n*</sub> > 8·10<sup>10</sup> for 40 ≤ *n* < 3000. No start in the first 3,500 bits lies in the near-maximal range of §2.2, so that hypothesis is vacuous on the computed prefix. This is consistent with the note and is not evidence for or against the asymptotic claims.

### §3 π

- **Error windows.** Each BBP bracket lies in (0, 4], so the tail is < 4·16<sup>−*s*</sup>·16/15 < **5·16<sup>−*s*</sup>**. The term ratio of the square series is *j*²/(2(*j*+1)(2*j*+1)) < 1/4 with first term 9, so the tail is < 9·4<sup>−*s*</sup>·4/3 = **12·4<sup>−*s*</sup>**. **|*y*+π+*u*| ≤ 2π + 2 + 5/16 < 10.** The upper bound in (3) is correct.
- **Lower bound.** *r* = (*b*²*c* − *a*²*d*)/(2*abd*) satisfies 2*u*(π − *r*) = 2*u*π + *u*² − *v*. The reduced denominator is ≤ 2|*a*|*bd*. With μ(π) ≤ 7.1032 (Zeilberger–Zudilin) < 8, the bound is ≥ 2<sup>−7</sup>*c*<sub>0</sub>|*a*|<sup>−7</sup>*b*<sup>−9</sup>*d*<sup>−8</sup> ≥ κ*b*<sup>−16</sup>*d*<sup>−8</sup>. The exponent **24/13 < 2** gives the regime *b*, *d* ≤ 2<sup>*s*/13</sup>. In the common-denominator variant, *Q*<sup>−16</sup> allows *Q* ≤ 2<sup>*s*/9</sup> (16/9 < 2). **Correct.** In the countermodel with *u* = 1/3 and growing *d*<sub>*s*</sub>, the square error lies in [0, 1/*d*<sub>*s*</sub>) ⊂ [0, *G*<sub>*s*</sub>].

### Findings

- **Critical:** none.
- **Major:** none.
- **Minor**
  1. §1.2: the finite-zero paragraph ("translate to any zero … first nonzero coefficient dominates") is hard to follow. Cite Strassmann's theorem for nonzero restricted power series, and say explicitly that the limit *B*<sub>∞</sub> is nonzero as a power series in *x* and that *t* ↦ *b*<sup>*i*</sup>*e*<sup>γ*t*</sup> is an injective analytic map onto an open coset. That makes it immediate that the composite has finitely many zeros in *t*.
  2. §1.2–1.3: state that the sup-norm convergence of coefficients transfers to uniform convergence of *t* ↦ *B*<sub>*d*</sub>(*b*<sup>*i*</sup>*e*<sup>γ*t*</sup>) on ℤ<sub>*p*</sub>, because |*x*|<sub>*p*</sub> = 1. The Haar-ball argument uses this.
  3. §2.3: the relation *H*<sub>*n*</sub> = log<sub>2</sub>(*D*<sub>*k*(*n*)</sub>/|ρ<sub>*n*</sub>|) + *O*(1) is cited from GF-464 without a pointer to the exact statement. It enters only the **Conditional** paragraph, and I did not re-derive it.
  4. The DE embedded AST audit checks only assertions, `Div` and float or complex literals. Unlike Q1 and L1, it does not reject `float(...)` calls or float-returning `math` functions. My external audit found none, but the self-audit claim should be read narrowly.
- **Nit**
  1. §1.3: the van der Corput inequality as derived gives 2/*B* + 2*U*<sub>*j*+1</sub>. The stated 4/*B* + 4*U*<sub>*j*+1</sub> is valid but loose.
  2. §1.4: "nonoverlapping occurrences are independent" should read "occurrence indicators at starts at least ℓ apart are independent".
  3. §2.1: GF-469's all-shift minimum is stated for exponents *N* ≥ 1. Note that *Q* ≥ 2 holds because *Q* → ∞.
  4. §2.1: the 64*U*²/*k* constant is about four times the derived bound. That is harmless, but say "for example" or give 32*U*²·(1/(4*k*−2) + 1/(4*k*+2)).

## 4. Scope and evidence labels

All three notes separate **Paper proof**, **Conditional**, **External input**, **Finite certificate** and **Open** consistently with `docs/research-objectives.md`. None claims a benchmark status change, and none uses finite digit statistics as asymptotic evidence. The finite certificates match their prose ranges exactly. Cross-references BA-221, BA-224, BA-228, BA-229, BA-233, GF-464, GF-468, GF-469, OB-08, OB-12 and OB-15 all resolve in `docs/`. The open targets remain **Open**: the W1-Q1 strict limsup, the W1-L1 anchored signed margin and protected zeros, OB-15 superlogarithmic transitions for *e*, OB-08 for π, and full-gap Stoneham control.

**Cross-provider AI review is not independent human peer review.**
