# Phase 79 · Package E · Algebraic bases and near misses (bounded first study)

*Wave 1 builder note (base commit `465e90843362190854bb282c257bd6ea241ce7fe`), repaired in Wave 3 against `reviews/phase79/E-review.md` (repair base `1a3b2cc480c4f81f6e044dce968a831605fa90c0`). New claims are **Open** until human review; the Wave 2 cross-model review is not independent human peer review.*

Files in this folder: this note, [check_bases.py](check_bases.py) (exact checker, stdlib only) and [expected_output.txt](expected_output.txt) (LF endings, 125 lines).

**Scope.** One translation (zero run of a greedy base-β expansion ↔ Koksma's exponent), one elementary comparison (heights under *t* ↦ *A* − *t*), one control table, one restricted-family obstruction, one restricted-family conversion, and one audit of [GF-589](../../../docs/results.md#gf-589). Nothing here is a novel theorem about normality. The translation is a **classical reformulation** and is labelled so. Broad searches, engine changes, mixed analytic products and β-normality are deferred.

Evidence labels follow `AGENTS.md`: *Paper proof*, *Finite certificate*, *External input*, *Open*. No Lean file is added or changed.

## 0. Claims at a glance

| # | Claim | Label |
| --- | --- | --- |
| E1 | Window lemma and zero-run formula *L* = ⌈−log(*x*−β)/log β⌉ − 1, exact powers, exclusion of β = *x*, necessity of the hypotheses | Paper proof + Finite certificate (§1) |
| E2 | Upper approximants: reflection *t* ↦ *A* − *t* with working base *A* − β and an explicit window | Paper proof + Finite certificate (§1) |
| E3 | Two-sided height comparison with explicit constant *K*(*d*, *A*) | Paper proof + Finite certificate (§2) |
| E4 | limsup of the score = 1 + *w*<sub>*d*</sub><sup>\*,ℝ</sup>(*x*) (real approximants), equal to 1 + *w*<sub>*d*</sub><sup>\*</sup>(*x*) for *d* ≤ 2, with conventions for rational and algebraic *x* | Paper proof of the identity; **classical reformulation** (§3) |
| E5 | Values of 1 + *w*<sub>*d*</sub><sup>\*</sup>: rational (elementary proof here); algebraic and transcendental (external) | Paper proof / External input (§3.3) |
| E6 | Quadratic units are locally finite away from 0 and ∞: no approximants | Paper proof + Finite certificate (§5.1) |
| E7 | Rational translates of ω = √2: score = μ(*x* − √2)/2, a cost of 2 in log height (proved for ω = √2 only) | Paper proof + Finite certificate; External input for part (d) (§5.2) |
| E8 | GF-589: failing identity, an exact counterexample to the conclusion of `common_cut` for β = φ, and a valid replacement for rational β = *u*/*v* | Paper proof + Finite certificate (§6) |
| E9 | A finite zero run cannot certify degree, transcendence or β-normality (three numbers, identical data) | Finite certificate (§7) |
| E10 | Counting bound: a target-independent family with counting exponent γ has score ≤ γ for almost every target (translates: γ = 1) | Paper proof + Finite certificate (§5.3) |

## 1. Zero runs of greedy expansions

**Conventions.** For β > 1 and *x* ≥ 1 the greedy (Rényi) expansion is *x* = Σ<sub>*k*≤*N*</sub> *d*<sub>*k*</sub>β<sup>*k*</sup>, where *d*<sub>*k*</sub> is the largest integer with the partial sum still ≤ *x*. The word is written *d*<sub>*N*</sub>…*d*<sub>1</sub>*d*<sub>0</sub> . *d*<sub>−1</sub>*d*<sub>−2</sub>…, so "begins with 10" means *d*<sub>1</sub> = 1, *d*<sub>0</sub> = 0 and *N* = 1. Fractional digits satisfy *d*<sub>−*j*</sub> = ⌊β*s*<sub>*j*−1</sub>⌋ and *s*<sub>*j*</sub> = β*s*<sub>*j*−1</sub> − *d*<sub>−*j*</sub>, with *s*<sub>0</sub> the remainder after position 0. *L* counts the fractional zeros before the first nonzero digit.

**Lemma 1 (lower approximants).** Let *x* > 1 and β real with max(√*x*, *x* − 1) < β < *x* (the *lower window* W⁻(*x*)). Put *r* = *x* − β ∈ (0, 1). Then:

1. β ≤ *x* < β² and 0 < *r* < 1, and these inequalities hold exactly on W⁻(*x*) (given β > 1); the greedy expansion begins `10.`
2. *L* is the unique integer ≥ 0 with β<sup>−(*L*+1)</sup> ≤ *r* < β<sup>−*L*</sup>, equivalently *L* = ⌈−log *r*/log β⌉ − 1.
3. At an exact power *r* = β<sup>−*m*</sup> (*m* ≥ 1): *L* = *m* − 1 and the expansion is the finite word `10.`0<sup>*m*−1</sup>`1`. Moreover *L* = *m* − 1 on the whole interval [β<sup>−*m*</sup>, min(β<sup>−*m*+1</sup>, β² − β)) (all of [β<sup>−*m*</sup>, β<sup>−*m*+1</sup>) when β<sup>−*m*+1</sup> ≤ β² − β, in particular whenever β ≥ φ), and *L* = *m* on [β<sup>−*m*−1</sup>, β<sup>−*m*</sup>). The cap β² − β is the window: by (1), *x* = β + *r* < β² means *r* < β² − β, and without it the claim is false (β = √2, *m* = 2, *r* = 3/5 ∈ [β<sup>−2</sup>, β<sup>−1</sup>) gives *x* > β², integer digits `100` and zero run 12 ≠ 1).
4. For β = *x* the remainder is 0, the expansion is `10` followed by zeros, there is no first nonzero digit, and the formula is undefined: this case is excluded.

*Proof.* (1) β > √*x* gives *x* < β²; β > *x* − 1 gives *r* < 1; β < *x* gives *r* > 0; β > 1 because √*x* > 1. Hence the largest *N* with β<sup>*N*</sup> ≤ *x* is 1. Since *x* < β + 1 < 2β, *d*<sub>1</sub> = 1. The remainder *r* < 1 = β<sup>0</sup> so *d*<sub>0</sub> = 0 and *s*<sub>0</sub> = *r*. (2) While digits vanish, *s*<sub>*j*</sub> = β<sup>*j*</sup>*r*. The first nonzero digit is at the least *j*<sub>0</sub> ≥ 1 with β<sup>*j*₀</sup>*r* ≥ 1, i.e. *j*<sub>0</sub> = ⌈*t*⌉ for *t* = −log *r*/log β > 0, and *L* = *j*<sub>0</sub> − 1. Then *L* < *t* ≤ *L* + 1 is the displayed double inequality. (3) *t* = *m* is an integer, so ⌈*t*⌉ = *m*; the digit at −*m* is ⌊β<sup>*m*</sup>·β<sup>−*m*</sup>⌋ = 1 and the remainder vanishes. The constancy on the displayed intervals is (2) (for *r* in the interval, β<sup>−(*L*+1)</sup> ≤ *r* < β<sup>−*L*</sup> with the stated *L*), restricted to *r* < β² − β by (1); the interval just below β<sup>−*m*</sup> lies in the window because β<sup>−*m*</sup> does. (4) is the case *r* = 0. ∎

The checker verifies (2) against an independent route: the digit-by-digit greedy algorithm in exact arithmetic of Q(θ) (θ = √2, ∛2, φ, or Q) with floors decided by exact signs, versus the smallest *k* with *r*β<sup>*k*</sup> ≥ 1 found by exact power comparison. **217** expansions (54 + 80 for √2, 21 + 62 for ∛2, bases β = *p*/*q* with *q* ≤ 28 and *q* ≤ 22; 565 further pairs fall outside the window and are skipped). **234** exact-power cases for β ∈ {φ, √2, ∛2, 3/2, 7/5, 2}, *m* = 1…40 within the window: *L* = *m* − 1 at *r* = β<sup>−*m*</sup> and at *r* = β<sup>−*m*</sup>(1 + 10<sup>−6</sup>), *L* = *m* at *r* = β<sup>−*m*</sup>(1 − 10<sup>−6</sup>). The minimal exact-power index inside the window is *m* = 1 for β ∈ {φ, 3/2, 2}, 2 for √2 and 7/5, and 5 for ∛2 (smaller *m* violate *x* < β²).

**Do not evaluate the formula in floating point at a boundary.** In 12-digit decimal arithmetic the formula returns the wrong *L* in 47 of 180 cases *r* = *b*<sup>−*m*</sup> (*b* ∈ {3, 5, 7}, *m* ≤ 60); the comparison β<sup>−(*L*+1)</sup> ≤ *r* < β<sup>−*L*</sup> is exact.

**Hypotheses are necessary** (negative controls; the checker prints the β = √2, *r* = 3/5 control for the cap in Lemma 1(3)). β = ∛2, *x* = β + 1/2 has β² < *x*: the integer digits are `100`, the formula predicts *L* = 2 (it is the exact power β<sup>−3</sup> = 1/2) and the actual fractional zero run is 7. β = 9/5, *x* = 29/10 has *x* − β ≥ 1: the integer digits are `11`. Window edge for *x* = √2: lower edge 2<sup>1/4</sup> = 1.1892… (1.189 fails, 1.190 passes).

**Upper approximants (E2).** Fix an integer *A* > *x* + 1 (so *A* ≥ 3). For β > *x* put *x*′ = *A* − *x* > 1, β′ = *A* − β. Define the *upper window* W⁺<sub>*A*</sub>(*x*) = (*x*, min(*x* + 1, *A* − √(*A* − *x*))). It is nonempty because *A* − *x* > √(*A* − *x*).

**Lemma 1′.** For β ∈ W⁺<sub>*A*</sub>(*x*) the pair (*x*′, β′) lies in W⁻(*x*′), the working base is β′ = *A* − β, *x*′ − β′ = β − *x*, and
*L*<sup>+</sup> = ⌈−log(β − *x*)/log(*A* − β)⌉ − 1.

*Proof.* β′ < *x*′ and *x*′ − β′ = β − *x* ∈ (0, 1) are immediate. β′ > √*x*′ ⇔ (*A* − β)² > *A* − *x* ⇔ β < *A* − √(*A* − *x*) (as *A* − β > 0). Apply Lemma 1. ∎

Verified: reflected sweeps above; the boundary pair β = 3 − φ above *x* = 3 − φ − φ<sup>−*m*</sup> with working base φ gives *L* = *m* − 1 for *m* = 3…30 (*x* > 1 needs *m* ≥ 3); window edges for *x* = √2, *A* = 3: upper edge 3 − √(3 − √2) = 1.7407… (1.74 passes, 1.7408 fails).

## 2. Heights under reflection (E3)

*H*(α) is the largest absolute coefficient of the primitive minimal polynomial over ℤ (for *p*/*q* in lowest terms, max(|*p*|, *q*)).

**Lemma 2.** Let *A* ≥ 2, *d* ≥ 1 and let α be real algebraic of degree *n* ≤ *d* with primitive minimal polynomial *P*. Then *Q*(*t*) = *P*(*A* − *t*) is a primitive irreducible integer polynomial of degree *n*, *Q*(*A* − α) = 0, so *H*(*A* − α) = *H*(*Q*), and

*K*(*d*, *A*)<sup>−1</sup> *H*(α) ≤ *H*(*A* − α) ≤ *K*(*d*, *A*) *H*(α), where *K*(*d*, *A*) = max<sub>0≤*j*≤*d*</sub> Σ<sub>*i*=*j*</sub><sup>*d*</sup> C(*i*, *j*) *A*<sup>*i*−*j*</sup> ≤ ((*A*+1)<sup>*d*+1</sup> − 1)/*A*.

*Proof.* *t* ↦ *A* − *t* is an automorphism of ℤ[*t*] preserving degree and, as an involution, content and irreducibility; the leading coefficient becomes (−1)<sup>*n*</sup>*a*<sub>*n*</sub> (replace *Q* by (−1)<sup>*n*</sup>*Q* if a positive leading coefficient is required; *H* is unchanged). The coefficient of *t*<sup>*j*</sup> in *Q* is (−1)<sup>*j*</sup> Σ<sub>*i*≥*j*</sub> *a*<sub>*i*</sub> C(*i*, *j*) *A*<sup>*i*−*j*</sup>, of modulus ≤ *H*(*P*) Σ<sub>*i*=*j*</sub><sup>*n*</sup> C(*i*, *j*) *A*<sup>*i*−*j*</sup> ≤ *K H*(*P*). The reverse inequality is the same statement for the involution. Finally C(*i*, *j*)*A*<sup>*i*−*j*</sup> ≤ (*A*+1)<sup>*i*</sup>, and Σ<sub>*i*≤*d*</sub> (*A*+1)<sup>*i*</sup> = ((*A*+1)<sup>*d*+1</sup> − 1)/*A*. ∎

*K* is sharp over primitive integer polynomials: *P* = 1 + *t* + … + *t*<sup>*d*</sup> gives *H*(*Q*) = *K*(*d*, *A*) (checked for *d* ≤ 4, *A* ∈ {3, 4, 5}). Real irreducible instances may have a smaller constant; none is claimed. For rationals, *K*(1, *A*) = *A* + 1; for example *H*(7/5) = 7, *H*(3 − 7/5) = *H*(8/5) = 8. Exact reflected minimal polynomials: φ: *t*² − *t* − 1 ↦ *t*² − 5*t* + 5; ∛2: *t*³ − 2 ↦ −*t*³ + 9*t*² − 27*t* + 25; √2: *t*² − 2 ↦ *t*² − 6*t* + 7; each verified to vanish at 3 − α in exact field arithmetic.

Verified: all 13 976 nonzero integer polynomials in the boxes (*d*, *A*, coefficient bound) = (1, 3, 12), (2, 3, 6), (2, 4, 6), (3, 3, 4), (3, 5, 3): both inequalities, preservation of degree and content, no violations.

## 3. The translation (E4, E5): a classical reformulation

### 3.1 Elementary identity

Fix *x* > 1, *d* ≥ 1 and an integer *A* > *x* + 1. For real algebraic α ≠ *x* of degree ≤ *d* with *H*(α) ≥ 2 inside W⁻(*x*) ∪ W⁺<sub>*A*</sub>(*x*) (so log *H*(α) > 0; the finitely many α with *H*(α) = 1 are discarded: by Northcott they never affect a limsup, and e.g. φ, ρ have *H* = 1) let *b*(α) = α if α < *x*, *A* − α if α > *x*, let *L*(α) be the zero run of Lemma 1 or 1′, and define

σ(α) = *L*(α) log *b*(α) / log *H*(α), *e*(α) = −log|*x* − α| / log *H*(α).

**Proposition 3 (elementary).** Let *H*(α) ≥ 2. With *c*<sub>0</sub> = log max(*x*, *A* − *x*): −log|*x* − α| − log *b*(α) ≤ *L* log *b* < −log|*x* − α|, hence |σ(α) − *e*(α)| ≤ *c*<sub>0</sub>/log *H*(α). Replacing *H*(α) by *H*(*A* − α) in the denominator does not change the limsup below: Lemma 2 gives |log *H*(*A* − α) − log *H*(α)| ≤ log *K*(*d*, *A*), so for *H*(α) > *K*(*d*, *A*) the ratio log *H*(α)/log *H*(*A* − α) lies between 1/(1 + log *K*/log *H*(α)) and 1/(1 − log *K*/log *H*(α)) and tends to 1 as *H*(α) → ∞; since σ ≥ 0 the limsup is unchanged.

*Proof.* The double inequality of Lemma 1(2) multiplied by log *b* gives the first claim; *b*(α) < max(*x*, *A* − *x*). ∎ (Checker: the bracket is verified in every table row.)

### 3.2 Identification with Koksma's exponent

Koksma's exponent (as in Ooto, introduction, p. 1; Poëls (1.2)): *w*<sub>*d*</sub><sup>\*</sup>(*x*) is the supremum of *w* such that 0 < |*x* − α| < *H*(α)<sup>−*w*−1</sup> has infinitely many solutions in algebraic α of degree ≤ *d*; the literature allows complex α. Greedy bases are real, so the score only sees real α. Write *w*<sub>*d*</sub><sup>\*,ℝ</sup>(*x*) ≤ *w*<sub>*d*</sub><sup>\*</sup>(*x*) for the same supremum over **real** α. Define *S*<sub>*d*</sub>(*x*) = limsup σ(α) over distinct α ≠ *x* in the windows with *H*(α) → ∞.

**Theorem 4 (classical reformulation, not a new theorem).** *S*<sub>*d*</sub>(*x*) = limsup *e*(α) = 1 + *w*<sub>*d*</sub><sup>\*,ℝ</sup>(*x*) ∈ [1, ∞], for every *x* > 1 and *d* ≥ 1, independent of *A*. Hence *S*<sub>*d*</sub>(*x*) ≤ 1 + *w*<sub>*d*</sub><sup>\*</sup>(*x*), with equality for *d* = 1 and *d* = 2.

*Proof.* By Northcott, only finitely many algebraic numbers of degree ≤ *d* have *H* ≤ *T*; so "distinct with |α − *x*| → 0" forces *H* → ∞, and the limsup along *H* → ∞ is over a nonempty set (rationals are dense). Proposition 3 gives σ − *e* → 0. Finally limsup *e*(α) is the supremum of *E* with |*x* − α| < *H*<sup>−*E*</sup> infinitely often, which is 1 + *w*<sub>*d*</sub><sup>\*,ℝ</sup> by definition. Equality with 1 + *w*<sub>*d*</sub><sup>\*</sup> for *d* ≤ 2: every algebraic number of degree 1 is real; a non-real quadratic α with primitive minimal polynomial *a t*² + *b t* + *c* has |Im α| = √(4*ac* − *b*²)/(2*a*) ≥ √3/(2*H*(α)) (4*ac* − *b*² is a positive integer ≡ 0 or 3 mod 4), so |*x* − α| ≥ √3/(2*H*(α)): such α give no solutions of exponent above 1, while real rationals always give *w*<sub>1</sub><sup>\*</sup> ≥ 0. For *d* ≥ 3 equality is not claimed here (Mahler's separation bound only excludes non-real approximants beating exponent *d* − 2); the external lower bounds below are stated for *w*<sub>*d*</sub><sup>\*</sup> and pass to *S*<sub>*d*</sub> only where their approximants are real. ∎

**Convention at algebraic inputs.** The condition α ≠ *x* removes α = *x* when *x* has degree ≤ *d*; the other conjugates of *x* sit at a fixed positive distance and are finitely many, so they never matter. The raw run length *L* alone depends on the side through log *b*; the factor log *b* in σ is what makes the two sides comparable. For *d* = 1, *H*(*p*/*q*) ≍ *q* and 1 + *w*<sub>1</sub><sup>\*</sup>(*x*) = μ(*x*), the irrationality exponent (limsup of −log|*x* − *p*/*q*|/log *q*, equal to 1 + *w*<sub>1</sub><sup>\*</sup> by the conventions above; degree-1 numbers are rational, so no real/complex distinction arises).

### 3.3 Values of *S*<sub>*d*</sub> and what is external

**(a) Rational *x* (proved here).** *S*<sub>*d*</sub>(*x*) = 1 for every *d* ≥ 1. *Lower bound:* for *x* = *a*/*b*, take *p*/*q* with *aq* − *bp* = ±1, so |*x* − *p*/*q*| = 1/(*bq*) and *e* → 1. *Upper bound:* if α ≠ *x* has minimal polynomial *P* of degree *n* ≥ 1 (so *n* = 1 gives α = *p*/*q* ≠ *x*), then *P*(*x*) is a nonzero rational with denominator dividing *b*<sup>*n*</sup>, hence |*P*(*x*)| ≥ *b*<sup>−*d*</sup>; and |*P*(*x*)| = |*P*(*x*) − *P*(α)| ≤ |*x* − α| · *C*(*d*, *x*) *H*(α) for |*x* − α| ≤ 1 (bound the derivative of *P* on [*x* − 1, *x* + 1] by its coefficients). Hence |*x* − α| ≥ *c*(*x*, *d*)/*H*(α) and *e*(α) ≤ 1 + *O*(1/log *H*).

**(b) Algebraic *x* of degree *r* (External input).** *w*<sub>*d*</sub><sup>\*</sup>(*x*) = min{*d*, *r* − 1}, hence 1 + *w*<sub>*d*</sub><sup>\*</sup>(*x*) = min{*d* + 1, *r*} (no exception for *r* = 1, rational, value 1, or for *d* ≥ *r*). This is the "expected identity" of the proposal and it is correct. By §3.2 it equals **S<sub>d</sub>(x)** for *d* ≤ 2 and for every *d* whenever the approximants of the cited lower bounds are real (checked here only for *d* ≤ 2; the Wave 2 review reports that Wirsing's and Davenport–Schmidt's approximants are real, which I did not re-verify at the primary source); the upper bound *S*<sub>*d*</sub> ≤ 1 + *w*<sub>*d*</sub><sup>\*</sup> holds for every *d*.

*Upper bounds.* (i) Liouville, every *d*: let α have height *H*(α) > *H*(*x*), so α is not a conjugate of *x* and its minimal polynomial *P* satisfies *P*(*x*) ≠ 0; the norm of *P*(*x*) in ℚ(*x*) is a nonzero rational of bounded denominator, so |*P*(*x*)| ≥ *c H*(*P*)<sup>−(*r*−1)</sup> and |*x* − α| ≥ *c*′ *H*(α)<sup>−*r*</sup>, i.e. *w*<sub>*d*</sub><sup>\*</sup> ≤ *r* − 1. (ii) For *d* < *r* − 1 Liouville gives only *r* − 1 > *d*; the bound *w*<sub>*d*</sub><sup>\*</sup>(*x*) ≤ *w*<sub>*d*</sub>(*x*) ≤ *d* needs the Subspace Theorem (Roth for *d* = 1): Schmidt, *Diophantine Approximation*, LNM 785, Chapter VI, Corollary 1E, gives *w*<sub>*d*</sub>(*x*) ≤ *d* for algebraic *x* of degree ≥ *d* + 1. This is the cited source for the upper bound, not for the lower bound.

*Lower bounds.* *w*<sub>*d*</sub><sup>\*</sup>(*x*) ≥ *d* for *d* ≤ *r* − 1 follows from *w*<sub>*d*</sub>(*x*) ≥ *d* (Dirichlet) together with Wirsing's transference inequality *w*<sub>*d*</sub><sup>\*</sup> ≥ *w*<sub>*d*</sub>/(*w*<sub>*d*</sub> − *d* + 1) (Wirsing 1961; or Schmidt LNM 785, Chapter VIII, §1, Theorem 1E), which gives exactly *d* when *w*<sub>*d*</sub> = *d*. Direct instances: Dirichlet (*d* = 1), Davenport–Schmidt 1967 (*r* = 3, *d* = 2; Poëls p. 2). For *d* ≥ *r* use monotonicity in *d*: *w*<sub>*d*</sub><sup>\*</sup> ≥ *w*<sub>*r*−1</sub><sup>\*</sup> = *r* − 1. The identity is the one displayed in Ooto, *J. Number Theory* **185** (2018) 349–378, arXiv:1611.05719v4 (19 Sep 2017), introduction p. 1, display (1), attributed there to the Subspace Theorem, and in Poëls, arXiv:2405.08341v1 (14 May 2024), p. 2, after (1.3). **Applicability caveat.** Ooto's paper concerns Laurent series over a finite field; display (1) is a quoted classical statement about real numbers in the introduction, not a result of the paper. Use the Schmidt citation as the primary source and Ooto only as a pointer. I did not have LNM 785 in hand; the chapter and corollary numbers are second-hand through Poëls and were confirmed in the Wave 2 review (cross-model, not human peer review); the Wirsing transference statement is as reported there and was not re-read at the primary source.

**(c) Transcendental *x* (External input; bounds on 1 + *w*<sub>*d*</sub><sup>\*</sup>, passing to *S*<sub>*d*</sub> where the approximants are real, always for *d* ≤ 2).** 1 + *w*<sub>*d*</sub><sup>\*</sup>(*x*) ≥ 1 + (*d* + 1)/2 for every *d* (Wirsing 1961, *J. reine angew. Math.* **206**, 67–77; Poëls (1.4), p. 2). For *d* ≥ 2: 1 + *w*<sub>*d*</sub><sup>\*</sup>(*x*) ≥ 1 + *d*/(2 − log 2) (Poëls, Theorem 1.1, p. 2; *a* = 1/(2 − log 2) ≈ 0.765). So 1 + *w*<sub>*d*</sub><sup>\*</sup>(*x*) → ∞ with *d*. For almost every *x*, *w*<sub>*d*</sub><sup>\*</sup>(*x*) = *d* (Sprindžuk 1969, as cited in Poëls (1.3) and Ooto p. 1; the upper bound is already Proposition 7 with γ = *d* + 1). Wirsing's problem, *w*<sub>*d*</sub><sup>\*</sup>(*x*) ≥ *d* for transcendental *x*, is confirmed only for *d* = 1 and *d* = 2 (Poëls p. 2). Note: Poëls' abstract says "infimum" of the admissible ω; the introduction (1.2) and the sense of the results make it the supremum, as used here (v1).

**Consequence (classical).** *x* is algebraic of degree *r* ⇔ (1 + *w*<sub>*d*</sub><sup>\*</sup>(*x*))<sub>*d*</sub> is bounded, and then lim<sub>*d*</sub> (1 + *w*<sub>*d*</sub><sup>\*</sup>(*x*)) = *r* (the same for *S*<sub>*d*</sub> under the realness caveat). A computed plateau in *d* is therefore a restatement of the classical Liouville–Schmidt–Wirsing picture; it adds no information about normality.

**Open (not claimed).** *S*<sub>*d*</sub>(*x*) ≥ *d* + 1 for a specific transcendental *x* and *d* ≥ 3 (Wirsing), and realness of the approximants in the external lower bounds for *d* ≥ 3. Exact *S*<sub>*d*</sub>(e) for *d* ≥ 2 and exact μ(e − √2).

### 3.4 Height budget (restatement, not an extension of BA-36)

Proposition 3 says a zero run of length *L* in base *b* at an approximant of height *H* costs log *H* ≈ *L* log *b*/*S*<sub>*d*</sub>(*x*). For *d* = 1 this is the Pareto relation μ(*x*) behind [BA-36](../../../docs/barriers.md#ba-36). Whether the insertion-cost argument of BA-36 extends to *d* ≥ 2 once leading coefficients, shifts and side information are charged is **Open** and deferred.

## 4. Controls (finite evidence unless a theorem is cited)

All rows are certified by the exact bracket β<sup>−(*L*+1)</sup> ≤ *r* < β<sup>−*L*</sup> (integers or number-field signs); decimal logs only form the displayed scores. Scores fluctuate around the exponent within log *b*/log *H*, so a finite table is a measurement of that fluctuation, not of a limsup.

| Input *x* (class) | *d* | Table in `expected_output.txt` | What is proved vs external |
| --- | --- | --- | --- |
| 3/2 (rational) | 1 | *q* = 3 … 2<sup>20</sup> + 1, lower base (3*q*−1)/(2*q*), reflected upper base with *A* = 3; −log *r*/log *H* = 1.29 … 1.02 | Proved *S*<sub>*d*</sub> = 1 (§3.3a) |
| √2 (quadratic) | 1 | Pell convergents both sides, scores 1.99–2.05 | *S*<sub>*d*</sub> = 2 for all *d* ≥ 1: Dirichlet gives ≥ 2 and Liouville's inequality gives ≤ 2 (both elementary, real rationals suffice for ≥; agrees with Ooto (1)) |
| ∛2 (cubic) | 1, 2 | exact convergents [1; 3, 1, 5, 1, 1, 4, 1, …] (scores 1.84–2.77), and all primitive real quadratics with 10 ≤ *H* ≤ 30: best certified lower bounds on the exponent 3.383, 3.359, 3.354 (rounded down) | *S*<sub>1</sub> = 2 (Roth, external), *S*<sub>2</sub> = 3 (Davenport–Schmidt 1967 for ≥, external; Liouville for ≤; real automatically at *d* = 2, §3.2), hence *S*<sub>*d*</sub> = 3 for all *d* ≥ 2 by monotonicity in *d* and Liouville. The *d* = 2 search is finite and does not certify 3 |
| e (transcendental) | 1 | convergents on both sides with *A* = 4, scores 1.40 … 2.03 for the rows with *L* > 0 (the trivial first row *k* = 0, *p*/*q* = 2/1, has *L* = 0 and score 0.0000); continued fraction checked against Euler's pattern for 60 terms by interval arithmetic | μ(e) = 2 (Euler's expansion; Cohn, *Amer. Math. Monthly* **113** (2006) 57–62), external; hence *S*<sub>1</sub>(e) = 2 and *S*<sub>*d*</sub>(e) ≥ 1 + (*d*+1)/2 unbounded (Wirsing) |
| 1 + Σ 10<sup>−*k*!</sup> (Liouville) | 1 | truncations *n* = 1…4: *H* = 11, 111, 1 110 001, 1.11·10<sup>24</sup>; *L* = 48, 132, 529, 2647; scores 1.91, 2.93, 3.97, 4.99 | μ = ∞ (Liouville), external; table shows growth only |

Checks inherited by every row: the integer digits are `10` (window test). For the §1 sweeps, the §3 √2 Pell rows (both sides) and the §3 ∛2 *d* = 1 convergent rows the checker runs the greedy algorithm itself in exact Q(√2) or Q(∛2) arithmetic and requires the zero run to equal *L*. The *e*, Liouville, rational *x* = 3/2, §5.2 translate and finite-run-control rows compute *L* by exact comparison (integer or Q(√2) arithmetic on certified rational enclosures), justified by Lemma 1(2) (which the greedy checks test); the ∛2 *d* = 2 quadratic search computes no *L* at all (it reports certified exponents only).

## 5. A family fixed independently of the target

### 5.1 Quadratic units are locally finite (E6, obstruction)

**Proposition 5.** Let 0 < δ < *M*. Every real algebraic unit β of degree ≤ 2 with δ ≤ β ≤ *M* is ±1 or a root of *t*² − *at* + ε with ε = ±1, *a* ∈ ℤ and |*a*| ≤ *M* + 1/δ. In particular, such units form a finite set; for every *x* > 0 there is η > 0 with no unit of degree ≤ 2 in (*x* − η, *x* + η) other than possibly *x*. The same holds for the units ±ε<sub>0</sub><sup>*k*</sup> of one real quadratic field (a geometric progression).

*Proof.* Roots of *t*² − *at* + ε are real or complex conjugate; a real root β with the other root β′ = *a* − β real has ββ′ = ε, so *a* = β + ε/β and |*a*| ≤ *M* + 1/δ. Finitely many (*a*, ε), at most two roots each. For a fixed field, consecutive units differ by the factor ε<sub>0</sub> > 1. ∎

So the score σ of the unit family is vacuous at every finite target: the family has **no approximants near *x*** and the loss relative to unrestricted *d* = 2 is total. Mechanism: for a unit of degree 2 the conjugate is ε/β, so *H*(β) ≍ max(|β|, 1/|β|) and a compact range of β has bounded height (Northcott). This is a restriction result for this family, not for bounded-measure families in general (no claim about cubic or higher units).

Checked: 601 values of *a* with both ε, roots in [1/10, 10]: 37 pairs, max |*a*| = 10; distances from √2, 3/2 and e to the nearest unit of degree ≤ 2 are ≥ 0.203, 0.118, 0.100 (certified lower bounds, rounded down; the true distance from √2 is φ − √2 = 0.2038…).

### 5.2 Rational translates of a fixed quadratic irrational (E7)

Let ω = √2 and *T* = {α = *p*/*q* + √2 : *p*/*q* in lowest terms}. Everything below is proved for ω = √2 only (for a general quadratic irrational the content of the translate's minimal polynomial can be a divisor of a power of the leading coefficient and is not treated here), and for targets *x* > 1.

**Proposition 6** (*x* > 1). (a) *T* is dense in ℝ and every α ∈ *T* has primitive minimal polynomial *q*²*t*² − 2*pq t* + (*p*² − 2*q*²) (content 1 because gcd(*q*², *p*²) = 1; discriminant 8*q*⁴, not a square), so *H*(α) = max(*q*², 2|*p*|*q*, |*p*² − 2*q*²|) ≍<sub>*R*</sub> *q*² for |*p*/*q*| ≤ *R*. (b) |*x* − α| = |*y* − *p*/*q*| with *y* = *x* − √2. (c) Hence the translate score is *S*<sup>*T*</sup>(*x*) = μ(*x* − √2)/2 if *x* − √2 is irrational, and = 1/2 if *x* − √2 is rational; always *S*<sup>*T*</sup>(*x*) ≤ *S*<sub>2</sub>(*x*). (d) For almost every *x*, *S*<sup>*T*</sup>(*x*) = 1 while *S*<sub>2</sub>(*x*) = 3.

*Proof.* (a) Direct expansion of (*qt* − *p*)² − 2*q*². (b) Subtract. (c) Divide −log|*y* − *p*/*q*| by log *H* = 2 log *q* + *O*<sub>*R*</sub>(1); for rational *y* = *a*/*b*, |*y* − *p*/*q*| ≥ 1/(*bq*), so the limsup is ≤ 1/2 and equals 1/2 using *p*/*q* with |*aq* − *bp*| = 1. *T* ⊂ algebraic numbers of degree 2. (d) Khintchine: μ(*y*) = 2 almost everywhere (translation preserves Lebesgue measure); *S*<sub>2</sub>(*x*) = 3 almost everywhere is **External input** (Sprindžuk, §3.3c; the upper bound is Proposition 7). ∎

**Cost.** Same error, same target: translating costs the square of the height of the rational approximation of *x* − √2 (log-height ratio 2), and against unrestricted quadratics at least a factor 3 for almost every *x*. Conversely the family can win spectacularly on a special target: *x*<sub>*B*</sub> = √2 + 10<sup>−60</sup>Λ, Λ = 1 + Σ 10<sup>−*k*!</sup>, is transcendental and has *S*<sup>*T*</sup> = ∞ (so *S*<sub>2</sub> = ∞), because *x*<sub>*B*</sub> − √2 is a rational multiple of a Liouville number. The checker confirms the first rows: α<sub>*n*</sub> = 10<sup>−60</sup>λ<sub>*n*</sub> + √2 (λ<sub>*n*</sub> the *n*th truncation) with *L* = 411, 438, 558 and scores 0.506, 0.530, 0.635, against the heuristic (60 + (*n*+1)!)/(2(60 + *n*!)) = 0.508, 0.532, 0.636 (tolerance 0.02 enforced); the score exceeds any bound only once *n*! ≫ 60.

**Named transcendental target e.** *y* = e − √2 is irrational (otherwise e would be algebraic); μ(*y*) is **not known** to me (only ≥ 2). For the continued-fraction convergents *p*/*q* of *y* up to *q* ≈ 10<sup>15</sup> the translate scores are 0.90–1.10, with matched-error log-height ratios 1.53, 1.68, 1.89 against rational approximations of e itself (translate heights 10<sup>4</sup>, 10<sup>5</sup>, 10<sup>8</sup> against rational heights 10<sup>3</sup>, 10<sup>3</sup>, 10<sup>4</sup>), rising toward the predicted 2. Finite measurements only.

**Target in the family's own field.** For *x* = 1/3 + √2 (quadratic) every translate with *p*/*q* ≠ 1/3 has *r* ≥ 1/(3*q*), *H* ≈ (17/9)*q*² (*H* = |*p*² − 2*q*²| with *p*/*q* ≈ 1/3), and the exponent log(3*q*)/log *H* = 0.554, 0.528, 0.519 at *q* = 10<sup>3</sup>, 10<sup>6</sup>, 10<sup>9</sup> (+1) tends to 1/2, although *S*<sub>*d*</sub>(*x*) = 2 for all *d* ≥ 1. The family does not see its own field.

### 5.3 A counting restriction (E10)

**Proposition 7.** Let *a* < *b*, γ ≥ 0, *F* a set of real numbers and *H* : *F* → [1, ∞) a height such that *N*<sub>*F*</sub>(*T*) = #{α ∈ *F* ∩ [*a*, *b*] : *H*(α) ≤ *T*} ≤ *C T*<sup>γ</sup> for all *T* ≥ 1. Then for almost every *x* ∈ [*a*, *b*] and every *E* > γ, only finitely many α ∈ *F* ∩ [*a*, *b*] satisfy |*x* − α| < *H*(α)<sup>−*E*</sup>. Consequently, for almost every *x* ∈ (*a*, *b*), the score *S*<sup>*F*</sup>(*x*) = limsup −log|*x* − α|/log *H*(α) over α ∈ *F* with *H*(α) → ∞ satisfies *S*<sup>*F*</sup>(*x*) ≤ γ.

*Proof.* Fix *m* ≥ 1 and *E*<sub>*m*</sub> = γ + 1/*m*. The α ∈ *F* ∩ [*a*, *b*] with 2<sup>*k*</sup> ≤ *H*(α) < 2<sup>*k*+1</sup> (*k* ≥ 0; all heights are ≥ 1) number at most *C* 2<sup>(*k*+1)γ</sup>, and the intervals |*x* − α| < *H*(α)<sup>−*E*<sub>*m*</sub></sup> have total length ≤ 2*C* 2<sup>(*k*+1)γ</sup> 2<sup>−*kE*<sub>*m*</sub></sup> = 2<sup>γ+1</sup>*C* 2<sup>−*k*/*m*</sup>, summable over *k*. By Borel–Cantelli the set *Z*<sub>*m*</sub> of *x* lying in infinitely many of these intervals is null, and so is the countable union *Z* = ∪<sub>*m*</sub> *Z*<sub>*m*</sub>. For *x* ∉ *Z* and *E* > γ pick *m* with *E*<sub>*m*</sub> ≤ *E*; since *H* ≥ 1, *H*<sup>−*E*</sup> ≤ *H*<sup>−*E*<sub>*m*</sub></sup>, which gives the first claim. For the second, take *x* ∈ (*a*, *b*) ∖ *Z*; an α with |*x* − α| < *H*(α)<sup>−*E*</sup> ≤ 1 and *H*(α) large has |*x* − α| < min(*x* − *a*, *b* − *x*), hence lies in [*a*, *b*], and only finitely many such α exist, so no sequence with *H*(α) → ∞ has exponent above *E*; let *E* ↓ γ. (Without restricting to [*a*, *b*] the finiteness can fail: *F* = {3 + 1/*n*}, *H* ≡ 1, [*a*, *b*] = [1, 3] has *N*<sub>*F*</sub> ≡ 0.) ∎

*Translates* (γ = 1). For *T* = {*p*/*q* + √2} and *H*(α) ≤ *T*: *H*(α) ≥ *q*², so *q* ≤ √*T*; for each *q* the integers *p* with *p*/*q* + √2 ∈ [*a*, *b*] number at most (*b* − *a*)*q* + 1. Hence *N*<sub>*T*</sub>(*T*) ≤ Σ<sub>*q*≤√*T*</sub> ((*b* − *a*)*q* + 1) ≤ (*b* − *a* + 1)*T* for *T* ≥ 1, i.e. γ = 1 and *C* = *b* − *a* + 1.

All algebraic numbers of degree ≤ *d* have γ = *d* + 1 (the classical count, consistent with *S*<sub>*d*</sub> = *d* + 1 almost everywhere), the rationals γ = 2, and the translates of §5.2 γ = 1: the checker counts 32, 307, 3 051, 30 557 translates in [1, 3] with *H* ≤ 10<sup>2</sup>…10<sup>5</sup> (count/*T* ≈ 0.305). A fixed dense family can therefore beat the translates at a typical target only with a counting exponent larger than 1, that is, with polynomially many more elements at the same height. This is a restriction result with an elementary proof; it is not new.

## 6. Audit of GF-589: integer multiplication modulo one

Source: [`NormalityChecker/Phase78Multipliers.lean`](../../../NormalityChecker/Phase78Multipliers.lean).

**First use.** Line 44–50, `shift_add`: `shift b x (n + i) = Int.fract (b^i · shift b x n)`. The proof rewrites *b*<sup>*i*</sup>·shift as *b*<sup>*n*+*i*</sup>*x* − ((*b*:ℤ)<sup>*i*</sup>⌊*b*<sup>*n*</sup>*x*⌋ : ℤ) and cancels the integer by `Int.fract_sub_intCast`: it needs *b* ∈ ℕ. Inside `common_cut` (line 63), the base multiplication enters at `hy1` (line 84: *b*<sup>*n*+1</sup>*x* = *b*·(*b*<sup>*n*</sup>*x*)) and the integrality step is `hstep` (line 76) with `hz'` (lines 125–133): the integer *b q*<sub>*n*+1</sub>*a*<sub>*n*</sub> − *q*<sub>*n*</sub>*a*<sub>*n*+1</sub> has absolute value < 1 and is therefore 0.

**Failing identity.** For any β and real *y*, fract(β*y*) − fract(β·fract(*y*)) ≡ β⌊*y*⌋ (mod 1), nonzero modulo 1 unless β⌊*y*⌋ ∈ ℤ. Exact instance: β = φ, *y* = 3/2: fract(φ·fract(3/2)) − fract(3φ/2) = φ/2 − (3φ/2 − 2) = 2 − φ ≠ 0 (checked in Q(φ)). Hence the β-transformation orbit *T*<sub>β</sub><sup>*n*</sup>(*x*) = β<sup>*n*</sup>*x* − Σ *d*<sub>*k*</sub>β<sup>*n*−*k*</sup> is *not* fract(β<sup>*n*</sup>*x*), and the integer determinant is replaced by an element of ℤ[β].

**The conclusion itself is false for β = φ.** Take β = φ, *x* = φ (irrational), *Q* = 1, *q* = 1. With ψ = −1/φ, φ<sup>*n*+1</sup> + ψ<sup>*n*+1</sup> = *L*<sub>*n*+1</sub> (Lucas), so |β<sup>*n*</sup>*x* − *L*<sub>*n*+1</sub>| = φ<sup>−(*n*+1)</sup> and (β + 1)|β<sup>*n*</sup>*x* − *L*<sub>*n*+1</sub>| = φ<sup>2</sup>φ<sup>−(*n*+1)</sup> = φ<sup>1−*n*</sup> < 1 for every *n* ≥ 2. The inequality 1 ≤ (β + 1)*Q*|*q*β<sup>*n*</sup>*x* − *a*| of `common_cut` fails for all *n* ≥ 2: **no cut separates**. Verified exactly in Q(φ) for *n* = 2…79; the closed form proves all *n*. The same trace argument works for every Pisot number β and *x* ∈ ℤ[β] ∖ ℚ (classical Pisot–Vijayaraghavan, not re-verified beyond φ).

**A second, non-Pisot-specific failure.** β = 3/2, *Q* = 2, *D* = (β + 1)*Q* = 5, *y* = 17/30: |2*y* − 1| = 2/15 < 1/5 and |(3/2)*y* − 1| = 3/20 < 1/5, but (3/2)·1·1 − 2·1 = −1/2: nonzero and not an integer. The step "integer of modulus < 1 is 0" has no analogue (6 such tuples in the search box).

**Valid replacement for rational non-integer base (Lemma R, paper proof, not formalized).** Let β = *u*/*v* > 1 in lowest terms, *x* irrational, *Q* ≥ 1, *N* ≥ 0. Then there is *n* ≥ *N* with |*q* β<sup>*n*</sup>*x* − *a*| ≥ 1/((*u* + *v*)*Q*) for all 1 ≤ *q* ≤ *Q* and all *a* ∈ ℤ. For *v* = 1 this is `common_cut` with *b* = *u*.

*Proof.* Suppose not: for all *n* ≥ *N* there are *q*<sub>*n*</sub> ≤ *Q*, *a*<sub>*n*</sub> with *E*<sub>*n*</sub> = *q*<sub>*n*</sub> *y*<sub>*n*</sub> − *a*<sub>*n*</sub>, *y*<sub>*n*</sub> = β<sup>*n*</sup>*x*, |*E*<sub>*n*</sub>| < 1/*D*′, *D*′ = (*u* + *v*)*Q*. Put Δ = *u q*<sub>*n*+1</sub>*a*<sub>*n*</sub> − *v q*<sub>*n*</sub>*a*<sub>*n*+1</sub> ∈ ℤ. Using β*y*<sub>*n*</sub> = *y*<sub>*n*+1</sub> one has Δ = *v q*<sub>*n*</sub>*E*<sub>*n*+1</sub> − *u q*<sub>*n*+1</sub>*E*<sub>*n*</sub>, so |Δ| < (*u* + *v*)*Q*/*D*′ = 1 and Δ = 0. Then *a*<sub>*n*+1</sub>/*q*<sub>*n*+1</sub> = β*a*<sub>*n*</sub>/*q*<sub>*n*</sub>, so *e*<sub>*n*</sub> = *y*<sub>*n*</sub> − *a*<sub>*n*</sub>/*q*<sub>*n*</sub> satisfies *e*<sub>*n*+1</sub> = β*e*<sub>*n*</sub>, while |*e*<sub>*n*</sub>| < 1/(*D*′*q*<sub>*n*</sub>) < 1 and *e*<sub>*N*</sub> ≠ 0 (*x* irrational, β rational). Then |*e*<sub>*N*+*j*</sub>| = β<sup>*j*</sup>|*e*<sub>*N*</sub>| → ∞, a contradiction. ∎ (Checker: all 34 compatible consecutive pairs for β = 3/2, *Q* = 2 have Δ = 0.)

**Scope of the replacement.** Lemma R concerns the sequence ‖*q*(*u*/*v*)<sup>*n*</sup>*x*‖ (the Mahler–Z-number setting), not greedy β-expansions or the Rényi orbit. For irrational algebraic β no replacement is offered: the determinant lies in ℤ + ℤβ + …, the conjugate bound grows like β<sup>*n*</sup>, and φ is a counterexample. Importing separation into a non-integer base therefore needs new structure (the β-shift, its Parry measure, and the admissible language), which is **Open**.

## 7. Finite zero runs do not certify degree, transcendence or β-normality (E9)

Three real numbers lie within 2 × 10<sup>−60</sup> of one another and agree to 58 fractional digits (59 significant; the digit at position 60 of √2 is 9 and the carry from 10<sup>−60</sup>Λ reaches position 59): *x*<sub>*A*</sub> = √2 (degree 2, *S*<sub>*d*</sub> = 2), *x*<sub>*C*</sub> = ⌊√2·10<sup>60</sup>⌋/10<sup>60</sup> (rational, *S*<sub>*d*</sub> = 1), and *x*<sub>*B*</sub> = √2 + 10<sup>−60</sup>Λ (transcendental, *S*<sub>2</sub> = ∞ by §5.2; *S*<sub>1</sub> unknown to me). For the 15 Pell bases 7/5, 41/29, … below √2 with *q* ≤ 10<sup>12</sup> the exact zero runs are identical for all three (the first six, starting at 7/5, are 12, 22, 32, 42, 52, 63; each run decided on certified rational intervals for *x*<sub>*A*</sub>, *x*<sub>*B*</sub> and *x*<sub>*C*</sub>). A finite zero run, an observed plateau of σ, or a finite table of near misses cannot certify algebraic degree, transcendence or β-normality; the Liouville rows of §4 show the opposite pattern (a table that keeps growing is still a finite table).

**The invariant *S*<sub>1</sub> = ∞ does not decide normality.** 1 + Σ 10<sup>−*k*!</sup> has only digits 0 and 1 and is not normal in base 10, and has *S*<sub>1</sub> = ∞. Bugeaud, *Nombres de Liouville et nombres normaux*, *C. R. Math. Acad. Sci. Paris* **335** (2002), 117–120 (citation checked in the Wave 2 review, cross-model, not human peer review), constructs Liouville numbers that are normal. Hence *S*<sub>1</sub> = ∞ occurs with both a normal and a nonnormal example. For every other value (*S*<sub>*d*</sub> = 1, 2, …) a normal and a nonnormal example with the same value are not supplied here; for the algebraic irrationals normality is itself open. Mark these cells **Open**.

## 8. Evidence per claim, negative controls, unresolved steps

| Claim | Evidence | Negative control |
| --- | --- | --- |
| E1, E2 | Paper proofs §1; sweeps (217 expansions), 234 exact-power cases, 28 reflected-power cases; exact floors | formula fails outside the hypotheses (∛2 + 1/2; 9/5, 29/10; √2 with *r* = 3/5 beyond the cap β² − β); 12-digit decimal evaluation wrong in 47/180 cases |
| E3 | Paper proof §2; 13 976-polynomial box; sharp attainment; exact reflected minimal polynomials | none needed (equalities attained) |
| E4 | Paper proof §3.1–3.2 | α = *x* excluded; rational *x* gives 1 not 0 |
| E5 | (a) proof; (b), (c) external with citations and caveats | table rows are finite measurements and labelled so |
| E6 | Paper proof; scan of 601 values of *a* | cubic or higher units not claimed |
| E7 | Paper proof (ω = √2); min-polynomial identity for 5 889 reduced fractions; tables | target 1/3 + √2 shows the family fails on its own field |
| E10 | Paper proof (Borel–Cantelli, countable union over *E*<sub>*m*</sub>; translates γ = 1 by a two-line count); counts 32, 307, 3 051, 30 557 | a family with γ > 1 is needed to exceed score 1 a.e. |
| E8 | Paper proofs; exact Q(φ) check for *n* = 2…79; 6 non-integral determinants; 34 pairs consistent with Lemma R | φ and 3/2 counterexamples; Lemma R not claimed for irrational β |
| E9 | Exact identical runs on 15 bases × 3 numbers | — |

**Unresolved steps.**
1. The classical inputs (Schmidt LNM 785 Ch. VI Cor. 1E, Wirsing 1961, Davenport–Schmidt 1967, Sprindžuk 1969) were checked here through Ooto and Poëls only; the Wave 2 review reports confirming them at the primary records (cross-model review, not human peer review). Open: that the approximants in the lower bounds are real for *d* ≥ 3 (needed to pass from 1 + *w*<sub>*d*</sub><sup>\*</sup> to *S*<sub>*d*</sub>).
2. Lemma R is a paper proof adapted from the Lean proof; it is not formalized.
3. μ(e − √2) and exact *S*<sub>*d*</sub>(e) for *d* ≥ 2 are unknown; the e tables are finite.
4. The height budget for a predictable prefix with all side information charged (BA-36 extension), the comparison table with finite-state dimension and a normal control, and β-normality (transformation, admissible language, invariant measure) are not attempted.

**Strongest objection.** The zero run after `10.` is −log|*x* − β| in units of log β: it records one Diophantine fact about β, and the "algebraic base" plays no role beyond fixing *H*. The identity *S*<sub>*d*</sub> = 1 + *w*<sub>*d*</sub><sup>\*</sup> is therefore a restatement of the classical theory, carries no digit-distribution content, and a plateau in *d* certifies nothing about normality. The study's value is the exact window, the reflection, the constants, the obstruction for units, the cost-2 translate family and the GF-589 audit, not a new transfer principle.

**Next discriminating test.**
1. Have a human check the five external statements (Schmidt LNM 785 Ch. VI Cor. 1E, Wirsing 1961, Davenport–Schmidt 1967, Sprindžuk 1969, Bugeaud 2002) at their primary sources, and the realness of the approximants for *d* ≥ 3; that settles E5 and the §7 remark.
2. For the golden mean (an irrational Pisot β), where §6 shows the integer-base separation is false, state the β-shift analogue with its Parry measure and test it exactly on cylinder frequencies. Success would be the first non-integer-base transfer; the φ counterexample predicts a necessary correction term of size φ<sup>−*n*</sup>.
3. Look for a dense target-independent family with counting exponent γ > 1 and a closed height formula (Proposition 7 shows γ = 1 caps the translates at score 1 almost everywhere); then recompute its score for e, ln 2 and π with exact intervals.

## 9. Replay

From this folder, on Hail (`ssh -o BatchMode=yes hail`, Python 3.14.4, not WSL; the checker was also run locally under Python 3.13 with identical output after CRLF removal):

```
python3 -I -B check_bases.py > out_n.txt        # exit 0, about 6 s
python3 -I -B -O check_bases.py > out_o.txt     # exit 0
cmp out_n.txt out_o.txt                         # identical
```

Both outputs and `expected_output.txt` have SHA-256 `a573c28f9721b75fa68a3ce153360ff05d1e0c7fd6eef7bc36a7a04560e1f790`; `check_bases.py` has SHA-256 `684d99ddec61c9b0c482040e4d37a0379659d7bb3ad71f854d9e3053792d0e37` (hashes of the LF blobs; a Windows checkout with `core.autocrlf` gives CRLF working-tree files with different hashes). The Wave 1 hashes (`b11d004e…`, `7f5d4f09…`) are superseded: the Wave 2 review found four printed `>=` bounds rounded upward, now floored (§4, §5.1). The checker uses no `assert`, so `-O` removes nothing and the outputs coincide. Differences between normal and `-O` runs: none. Replay files lived under a private directory in `/tmp` on Hail and were removed afterwards; `~/wave3b-timing` was not touched.
