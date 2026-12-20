# Phase 79 · Package E · Algebraic bases and near misses (bounded first study)

*Wave 1 builder note. Base commit `465e90843362190854bb282c257bd6ea241ce7fe`. New claims are **Open** until the Wave 2 challenge. Cross-model review is not independent human peer review.*

Files in this folder: this note, [check_bases.py](check_bases.py) (exact checker, stdlib only) and [expected_output.txt](expected_output.txt) (LF endings, 124 lines).

**Scope.** One translation (zero run of a greedy base-β expansion ↔ Koksma's exponent), one elementary comparison (heights under *t* ↦ *A* − *t*), one control table, one restricted-family obstruction, one restricted-family conversion, and one audit of [GF-589](../../../docs/results.md#gf-589). Nothing here is a novel theorem about normality. The translation is a **classical reformulation** and is labelled so. Broad searches, engine changes, mixed analytic products and β-normality are deferred.

Evidence labels follow `AGENTS.md`: *Paper proof*, *Finite certificate*, *External input*, *Open*. No Lean file is added or changed.

## 0. Claims at a glance

| # | Claim | Label |
| --- | --- | --- |
| E1 | Window lemma and zero-run formula *L* = ⌈−log(*x*−β)/log β⌉ − 1, exact powers, exclusion of β = *x*, necessity of the hypotheses | Paper proof + Finite certificate (§1) |
| E2 | Upper approximants: reflection *t* ↦ *A* − *t* with working base *A* − β and an explicit window | Paper proof + Finite certificate (§1) |
| E3 | Two-sided height comparison with explicit constant *K*(*d*, *A*) | Paper proof + Finite certificate (§2) |
| E4 | limsup of the score = 1 + *w*<sub>*d*</sub><sup>\*</sup>(*x*), with conventions for rational and algebraic *x* | Paper proof of the identity; **classical reformulation** (§3) |
| E5 | Values of 1 + *w*<sub>*d*</sub><sup>\*</sup>: rational (elementary proof here); algebraic and transcendental (external) | Paper proof / External input (§3.3) |
| E6 | Quadratic units are locally finite away from 0 and ∞: no approximants | Paper proof + Finite certificate (§5.1) |
| E7 | Rational translates of a fixed quadratic irrational: score = μ(*x* − ω)/2, a cost of 2 in log height | Paper proof + Finite certificate (§5.2) |
| E8 | GF-589: failing identity, an exact counterexample to the conclusion of `common_cut` for β = φ, and a valid replacement for rational β = *u*/*v* | Paper proof + Finite certificate (§6) |
| E9 | A finite zero run cannot certify degree, transcendence or β-normality (three numbers, identical data) | Finite certificate (§7) |
| E10 | Counting bound: a target-independent family with counting exponent γ has score ≤ γ for almost every target (translates: γ = 1) | Paper proof + Finite certificate (§5.3) |

## 1. Zero runs of greedy expansions

**Conventions.** For β > 1 and *x* ≥ 1 the greedy (Rényi) expansion is *x* = Σ<sub>*k*≤*N*</sub> *d*<sub>*k*</sub>β<sup>*k*</sup>, where *d*<sub>*k*</sub> is the largest integer with the partial sum still ≤ *x*. The word is written *d*<sub>*N*</sub>…*d*<sub>1</sub>*d*<sub>0</sub> . *d*<sub>−1</sub>*d*<sub>−2</sub>…, so "begins with 10" means *d*<sub>1</sub> = 1, *d*<sub>0</sub> = 0 and *N* = 1. Fractional digits satisfy *d*<sub>−*j*</sub> = ⌊β*s*<sub>*j*−1</sub>⌋ and *s*<sub>*j*</sub> = β*s*<sub>*j*−1</sub> − *d*<sub>−*j*</sub>, with *s*<sub>0</sub> the remainder after position 0. *L* counts the fractional zeros before the first nonzero digit.

**Lemma 1 (lower approximants).** Let *x* > 1 and β real with max(√*x*, *x* − 1) < β < *x* (the *lower window* W⁻(*x*)). Put *r* = *x* − β ∈ (0, 1). Then:

1. β ≤ *x* < β² and 0 < *r* < 1, and these inequalities hold exactly on W⁻(*x*) (given β > 1); the greedy expansion begins `10.`
2. *L* is the unique integer ≥ 0 with β<sup>−(*L*+1)</sup> ≤ *r* < β<sup>−*L*</sup>, equivalently *L* = ⌈−log *r*/log β⌉ − 1.
3. At an exact power *r* = β<sup>−*m*</sup> (*m* ≥ 1): *L* = *m* − 1 and the expansion is the finite word `10.`0<sup>*m*−1</sup>`1`. *L* is constant (= *m* − 1) on [β<sup>−*m*</sup>, β<sup>−*m*+1</sup>) and equals *m* just below β<sup>−*m*</sup>.
4. For β = *x* the remainder is 0, the expansion is `10` followed by zeros, there is no first nonzero digit, and the formula is undefined: this case is excluded.

*Proof.* (1) β > √*x* gives *x* < β²; β > *x* − 1 gives *r* < 1; β < *x* gives *r* > 0; β > 1 because √*x* > 1. Hence the largest *N* with β<sup>*N*</sup> ≤ *x* is 1. Since *x* < β + 1 < 2β, *d*<sub>1</sub> = 1. The remainder *r* < 1 = β<sup>0</sup> so *d*<sub>0</sub> = 0 and *s*<sub>0</sub> = *r*. (2) While digits vanish, *s*<sub>*j*</sub> = β<sup>*j*</sup>*r*. The first nonzero digit is at the least *j*<sub>0</sub> ≥ 1 with β<sup>*j*₀</sup>*r* ≥ 1, i.e. *j*<sub>0</sub> = ⌈*t*⌉ for *t* = −log *r*/log β > 0, and *L* = *j*<sub>0</sub> − 1. Then *L* < *t* ≤ *L* + 1 is the displayed double inequality. (3) *t* = *m* is an integer, so ⌈*t*⌉ = *m*; the digit at −*m* is ⌊β<sup>*m*</sup>·β<sup>−*m*</sup>⌋ = 1 and the remainder vanishes. Monotonicity in *r* is (2). (4) is the case *r* = 0. ∎

The checker verifies (2) against an independent route: the digit-by-digit greedy algorithm in exact arithmetic of Q(θ) (θ = √2, ∛2, φ, or Q) with floors decided by exact signs, versus the smallest *k* with *r*β<sup>*k*</sup> ≥ 1 found by exact power comparison. **217** expansions (54 + 80 for √2, 21 + 62 for ∛2, bases β = *p*/*q* with *q* ≤ 28 and *q* ≤ 22; 565 further pairs fall outside the window and are skipped). **234** exact-power cases for β ∈ {φ, √2, ∛2, 3/2, 7/5, 2}, *m* = 1…40 within the window: *L* = *m* − 1 at *r* = β<sup>−*m*</sup> and at *r* = β<sup>−*m*</sup>(1 + 10<sup>−6</sup>), *L* = *m* at *r* = β<sup>−*m*</sup>(1 − 10<sup>−6</sup>). The minimal exact-power index inside the window is *m* = 1 for β ∈ {φ, 3/2, 2}, 2 for √2 and 7/5, and 5 for ∛2 (smaller *m* violate *x* < β²).

**Do not evaluate the formula in floating point at a boundary.** In 12-digit decimal arithmetic the formula returns the wrong *L* in 47 of 180 cases *r* = *b*<sup>−*m*</sup> (*b* ∈ {3, 5, 7}, *m* ≤ 60); the comparison β<sup>−(*L*+1)</sup> ≤ *r* < β<sup>−*L*</sup> is exact.

**Hypotheses are necessary** (negative controls). β = ∛2, *x* = β + 1/2 has β² < *x*: the integer digits are `100`, the formula predicts *L* = 2 (it is the exact power β<sup>−3</sup> = 1/2) and the actual fractional zero run is 7. β = 9/5, *x* = 29/10 has *x* − β ≥ 1: the integer digits are `11`. Window edge for *x* = √2: lower edge 2<sup>1/4</sup> = 1.1892… (1.189 fails, 1.190 passes).

**Upper approximants (E2).** Fix an integer *A* > *x* + 1 (so *A* ≥ 3). For β > *x* put *x*′ = *A* − *x* > 1, β′ = *A* − β. Define the *upper window* W⁺<sub>*A*</sub>(*x*) = (*x*, min(*x* + 1, *A* − √(*A* − *x*))). It is nonempty because *A* − *x* > √(*A* − *x*).

**Lemma 1′.** For β ∈ W⁺<sub>*A*</sub>(*x*) the pair (*x*′, β′) lies in W⁻(*x*′), the working base is β′ = *A* − β, *x*′ − β′ = β − *x*, and
*L*<sup>+</sup> = ⌈−log(β − *x*)/log(*A* − β)⌉ − 1.

*Proof.* β′ < *x*′ and *x*′ − β′ = β − *x* ∈ (0, 1) are immediate. β′ > √*x*′ ⇔ (*A* − β)² > *A* − *x* ⇔ β < *A* − √(*A* − *x*) (as *A* − β > 0). Apply Lemma 1. ∎

Verified: reflected sweeps above; the boundary pair β = 3 − φ above *x* = 3 − φ − φ<sup>−*m*</sup> with working base φ gives *L* = *m* − 1 for *m* = 3…30 (*x* > 1 needs *m* ≥ 3); window edges for *x* = √2, *A* = 3: upper edge 3 − √(3 − √2) = 1.7407… (1.74 passes, 1.7408 fails).

## 2. Heights under reflection (E3)

*H*(α) is the largest absolute coefficient of the primitive minimal polynomial over ℤ (for *p*/*q* in lowest terms, max(|*p*|, *q*)).

**Lemma 2.** Let *A* ≥ 2, *d* ≥ 1 and let α be real algebraic of degree *n* ≤ *d* with primitive minimal polynomial *P*. Then *Q*(*t*) = *P*(*A* − *t*) is a primitive irreducible integer polynomial of degree *n*, *Q*(*A* − α) = 0, so *H*(*A* − α) = *H*(*Q*), and

*K*(*d*, *A*)<sup>−1</sup> *H*(α) ≤ *H*(*A* − α) ≤ *K*(*d*, *A*) *H*(α), where *K*(*d*, *A*) = max<sub>0≤*j*≤*d*</sub> Σ<sub>*i*=*j*</sub><sup>*d*</sup> C(*i*, *j*) *A*<sup>*i*−*j*</sup> ≤ ((*A*+1)<sup>*d*+1</sup> − 1)/*A*.

*Proof.* *t* ↦ *A* − *t* is an automorphism of ℤ[*t*] preserving degree and, as an involution, content and irreducibility; the leading coefficient becomes (−1)<sup>*n*</sup>*a*<sub>*n*</sub>. The coefficient of *t*<sup>*j*</sup> in *Q* is (−1)<sup>*j*</sup> Σ<sub>*i*≥*j*</sub> *a*<sub>*i*</sub> C(*i*, *j*) *A*<sup>*i*−*j*</sup>, of modulus ≤ *H*(*P*) Σ<sub>*i*=*j*</sub><sup>*n*</sup> C(*i*, *j*) *A*<sup>*i*−*j*</sup> ≤ *K H*(*P*). The reverse inequality is the same statement for the involution. Finally C(*i*, *j*)*A*<sup>*i*−*j*</sup> ≤ (*A*+1)<sup>*i*</sup>, and Σ<sub>*i*≤*d*</sub> (*A*+1)<sup>*i*</sup> = ((*A*+1)<sup>*d*+1</sup> − 1)/*A*. ∎

*K* is sharp over primitive integer polynomials: *P* = 1 + *t* + … + *t*<sup>*d*</sup> gives *H*(*Q*) = *K*(*d*, *A*) (checked for *d* ≤ 4, *A* ∈ {3, 4, 5}). Real irreducible instances may have a smaller constant; none is claimed. For rationals, *K*(1, *A*) = *A* + 1; for example *H*(7/5) = 7, *H*(3 − 7/5) = *H*(8/5) = 8. Exact reflected minimal polynomials: φ: *t*² − *t* − 1 ↦ *t*² − 5*t* + 5; ∛2: *t*³ − 2 ↦ −*t*³ + 9*t*² − 27*t* + 25; √2: *t*² − 2 ↦ *t*² − 6*t* + 7; each verified to vanish at 3 − α in exact field arithmetic.

Verified: all 13 976 nonzero integer polynomials in the boxes (*d*, *A*, coefficient bound) = (1, 3, 12), (2, 3, 6), (2, 4, 6), (3, 3, 4), (3, 5, 3): both inequalities, preservation of degree and content, no violations.

## 3. The translation (E4, E5): a classical reformulation

### 3.1 Elementary identity

Fix *x* > 1, *d* ≥ 1 and an integer *A* > *x* + 1. For real algebraic α ≠ *x* of degree ≤ *d* inside W⁻(*x*) ∪ W⁺<sub>*A*</sub>(*x*) let *b*(α) = α if α < *x*, *A* − α if α > *x*, let *L*(α) be the zero run of Lemma 1 or 1′, and define

σ(α) = *L*(α) log *b*(α) / log *H*(α), *e*(α) = −log|*x* − α| / log *H*(α).

**Proposition 3 (elementary).** With *c*<sub>0</sub> = log max(*x*, *A* − *x*): −log|*x* − α| − log *b*(α) ≤ *L* log *b* < −log|*x* − α|, hence |σ(α) − *e*(α)| ≤ *c*<sub>0</sub>/log *H*(α). Replacing *H*(α) by *H*(*A* − α) in the denominator changes σ by a factor within log *K* of 1 in the logarithm (Lemma 2) and does not change the limsup below.

*Proof.* The double inequality of Lemma 1(2) multiplied by log *b* gives the first claim; *b*(α) < max(*x*, *A* − *x*). ∎ (Checker: the bracket is verified in every table row.)

### 3.2 Identification with Koksma's exponent

Koksma's exponent (as in Ooto, introduction, p. 1; Poëls (1.2)): *w*<sub>*d*</sub><sup>\*</sup>(*x*) is the supremum of *w* such that 0 < |*x* − α| < *H*(α)<sup>−*w*−1</sup> has infinitely many solutions in real algebraic α of degree ≤ *d*. Define *S*<sub>*d*</sub>(*x*) = limsup σ(α) over distinct α ≠ *x* in the windows with *H*(α) → ∞.

**Theorem 4 (classical reformulation, not a new theorem).** *S*<sub>*d*</sub>(*x*) = limsup *e*(α) = 1 + *w*<sub>*d*</sub><sup>\*</sup>(*x*) ∈ [1, ∞], for every *x* > 1 and *d* ≥ 1, independent of *A*.

*Proof.* By Northcott, only finitely many algebraic numbers of degree ≤ *d* have *H* ≤ *T*; so "distinct with |α − *x*| → 0" forces *H* → ∞, and the limsup along *H* → ∞ is over a nonempty set (rationals are dense). Proposition 3 gives σ − *e* → 0. Finally limsup *e*(α) is the supremum of *E* with |*x* − α| < *H*<sup>−*E*</sup> infinitely often, which is 1 + *w*<sub>*d*</sub><sup>\*</sup> by definition. ∎

**Convention at algebraic inputs.** The condition α ≠ *x* removes α = *x* when *x* has degree ≤ *d*; the other conjugates of *x* sit at a fixed positive distance and are finitely many, so they never matter. The raw run length *L* alone depends on the side through log *b*; the factor log *b* in σ is what makes the two sides comparable. For *d* = 1, *H*(*p*/*q*) ≍ *q* and 1 + *w*<sub>1</sub><sup>\*</sup>(*x*) = μ(*x*), the irrationality exponent (limsup of −log|*x* − *p*/*q*|/log *q*, equal to 1 + *w*<sub>1</sub><sup>\*</sup> by the conventions above).

### 3.3 Values of *S*<sub>*d*</sub> and what is external

**(a) Rational *x* (proved here).** *S*<sub>*d*</sub>(*x*) = 1 for every *d* ≥ 1. *Lower bound:* for *x* = *a*/*b*, take *p*/*q* with *aq* − *bp* = ±1, so |*x* − *p*/*q*| = 1/(*bq*) and *e* → 1. *Upper bound:* if α ≠ *x* has minimal polynomial *P* of degree *n* ≥ 1 (so *n* = 1 gives α = *p*/*q* ≠ *x*), then *P*(*x*) is a nonzero rational with denominator dividing *b*<sup>*n*</sup>, hence |*P*(*x*)| ≥ *b*<sup>−*d*</sup>; and |*P*(*x*)| = |*P*(*x*) − *P*(α)| ≤ |*x* − α| · *C*(*d*, *x*) *H*(α) for |*x* − α| ≤ 1 (bound the derivative of *P* on [*x* − 1, *x* + 1] by its coefficients). Hence |*x* − α| ≥ *c*(*x*, *d*)/*H*(α) and *e*(α) ≤ 1 + *O*(1/log *H*).

**(b) Algebraic *x* of degree *r* (External input).** *w*<sub>*d*</sub><sup>\*</sup>(*x*) = min{*d*, *r* − 1}, hence **S<sub>d</sub>(x) = min{d + 1, r}**. This is the "expected identity" of the proposal and it is correct, with no exceptions for *r* = 1 (rational, value 1) or for degree-(*r* ≥ 2) inputs with *d* ≥ *r*. Sources: Ooto, *J. Number Theory* **185** (2018) 349–378, arXiv:1611.05719v4 (19 Sep 2017), introduction p. 1, display (1), which is attributed there to the Schmidt Subspace Theorem; and Poëls, arXiv:2405.08341v1 (14 May 2024), p. 2, the sentences after (1.3), which cite Schmidt, *Diophantine Approximation*, LNM 785, Chapter VI, Corollary 1E, for *w*<sub>*d*</sub><sup>\*</sup>(*x*) = *d* when *x* is algebraic of degree ≥ *d* + 1. The upper bound *w*<sub>*d*</sub><sup>\*</sup> ≤ *r* − 1, for every *d*, is the elementary Liouville inequality: if *P* is the minimal polynomial of α and *x* has degree *r*, the norm of *P*(*x*) in Q(*x*) is a nonzero rational of bounded denominator, so |*P*(*x*)| ≥ *c H*(*P*)<sup>−(*r*−1)</sup>, and |*x* − α| ≥ *c*′ *H*(α)<sup>−*r*</sup>. The matching lower bounds are Dirichlet (*r* = 2, *d* = 1), Davenport–Schmidt 1967 (*r* = 3, *d* = 2; Poëls p. 2) and, for every *d*, the Subspace Theorem corollary above. **Applicability caveat.** Ooto's paper concerns Laurent series over a finite field; display (1) is a quoted classical statement about real numbers in the introduction, not a result of the paper. Use the Schmidt citation as the primary source and Ooto only as a pointer. I did not have LNM 785 in hand; the Schmidt chapter and corollary numbers are second-hand through Poëls.

**(c) Transcendental *x* (External input).** *S*<sub>*d*</sub>(*x*) ≥ 1 + (*d* + 1)/2 for every *d* (Wirsing 1961, *J. reine angew. Math.* **206**, 67–77; Poëls (1.4), p. 2). For *d* ≥ 2: *S*<sub>*d*</sub>(*x*) ≥ 1 + *d*/(2 − log 2) (Poëls, Theorem 1.1, p. 2; *a* = 1/(2 − log 2) ≈ 0.765). So *S*<sub>*d*</sub>(*x*) → ∞ with *d*. For almost every *x*, *S*<sub>*d*</sub>(*x*) = *d* + 1 (Sprindžuk 1969, as cited in Poëls (1.3) and Ooto p. 1). Wirsing's problem, *S*<sub>*d*</sub>(*x*) ≥ *d* + 1 for transcendental *x*, is confirmed only for *d* = 1 and *d* = 2 (Poëls p. 2). Note: Poëls' abstract says "infimum" of the admissible ω; the introduction (1.2) and the sense of the results make it the supremum, as used here (v1).

**Consequence (classical).** *x* is algebraic of degree *r* ⇔ (*S*<sub>*d*</sub>(*x*))<sub>*d*</sub> is bounded, and then lim<sub>*d*</sub> *S*<sub>*d*</sub>(*x*) = *r*. A computed plateau in *d* is therefore a restatement of the classical Liouville–Schmidt–Wirsing picture; it adds no information about normality.

**Open (not claimed).** *S*<sub>*d*</sub>(*x*) ≥ *d* + 1 for a specific transcendental *x* and *d* ≥ 3 (Wirsing). Exact *S*<sub>*d*</sub>(e) for *d* ≥ 2 and exact μ(e − √2).

### 3.4 Height budget (restatement, not an extension of BA-36)

Proposition 3 says a zero run of length *L* in base *b* at an approximant of height *H* costs log *H* ≈ *L* log *b*/*S*<sub>*d*</sub>(*x*). For *d* = 1 this is the Pareto relation μ(*x*) behind [BA-36](../../../docs/barriers.md#ba-36). Whether the insertion-cost argument of BA-36 extends to *d* ≥ 2 once leading coefficients, shifts and side information are charged is **Open** and deferred.

## 4. Controls (finite evidence unless a theorem is cited)

All rows are certified by the exact bracket β<sup>−(*L*+1)</sup> ≤ *r* < β<sup>−*L*</sup> (integers or number-field signs); decimal logs only form the displayed scores. Scores fluctuate around the exponent within log *b*/log *H*, so a finite table is a measurement of that fluctuation, not of a limsup.

| Input *x* (class) | *d* | Table in `expected_output.txt` | What is proved vs external |
| --- | --- | --- | --- |
| 3/2 (rational) | 1 | *q* = 3 … 2<sup>20</sup> + 1, lower base (3*q*−1)/(2*q*), reflected upper base with *A* = 3; −log *r*/log *H* = 1.29 … 1.02 | Proved *S*<sub>*d*</sub> = 1 (§3.3a) |
| √2 (quadratic) | 1 | Pell convergents both sides, scores 1.99–2.05 | *S*<sub>*d*</sub> = 2 for all *d* ≥ 1: Dirichlet gives ≥ 2 and Liouville's inequality gives ≤ 2 (both elementary; agrees with Ooto (1)) |
| ∛2 (cubic) | 1, 2 | exact convergents [1; 3, 1, 5, 1, 1, 4, 1, …] (scores 1.84–2.77), and all primitive real quadratics with 10 ≤ *H* ≤ 30: best certified exponents 3.38, 3.36, 3.36 | *S*<sub>1</sub> = 2 (Roth), *S*<sub>*d*</sub> = 3 for *d* ≥ 2 (Subspace Theorem, external). The *d* = 2 search is finite and does not certify 3 |
| e (transcendental) | 1 | convergents on both sides with *A* = 4, scores 1.4 … 2.03; continued fraction checked against Euler's pattern for 60 terms by interval arithmetic | μ(e) = 2 (Euler's expansion; Cohn, *Amer. Math. Monthly* **113** (2006) 57–62), external; hence *S*<sub>1</sub>(e) = 2 and *S*<sub>*d*</sub>(e) ≥ 1 + (*d*+1)/2 unbounded (Wirsing) |
| 1 + Σ 10<sup>−*k*!</sup> (Liouville) | 1 | truncations *n* = 1…4: *H* = 11, 111, 1 110 001, 1.11·10<sup>24</sup>; *L* = 48, 132, 529, 2647; scores 1.91, 2.93, 3.97, 4.99 | μ = ∞ (Liouville), external; table shows growth only |

Checks inherited by every row: the integer digits are `10`; *L* equals the greedy zero run where the greedy algorithm is run (all √2 and ∛2 rows).

## 5. A family fixed independently of the target

### 5.1 Quadratic units are locally finite (E6, obstruction)

**Proposition 5.** Let 0 < δ < *M*. Every real algebraic unit β of degree ≤ 2 with δ ≤ β ≤ *M* is ±1 or a root of *t*² − *at* + ε with ε = ±1, *a* ∈ ℤ and |*a*| ≤ *M* + 1/δ. In particular, such units form a finite set; for every *x* > 0 there is η > 0 with no unit of degree ≤ 2 in (*x* − η, *x* + η) other than possibly *x*. The same holds for the units ±ε<sub>0</sub><sup>*k*</sup> of one real quadratic field (a geometric progression).

*Proof.* Roots of *t*² − *at* + ε are real or complex conjugate; a real root β with the other root β′ = *a* − β real has ββ′ = ε, so *a* = β + ε/β and |*a*| ≤ *M* + 1/δ. Finitely many (*a*, ε), at most two roots each. For a fixed field, consecutive units differ by the factor ε<sub>0</sub> > 1. ∎

So the score σ of the unit family is vacuous at every finite target: the family has **no approximants near *x*** and the loss relative to unrestricted *d* = 2 is total. Mechanism: for a unit of degree 2 the conjugate is ε/β, so *H*(β) ≍ max(|β|, 1/|β|) and a compact range of β has bounded height (Northcott). This is a restriction result for this family, not for bounded-measure families in general (no claim about cubic or higher units).

Checked: 601 values of *a* with both ε, roots in [1/10, 10]: 37 pairs, max |*a*| = 10; distances from √2, 3/2 and e to the nearest unit of degree ≤ 2 are ≥ 0.204, 0.118, 0.100.

### 5.2 Rational translates of a fixed quadratic irrational (E7)

Let ω = √2 and *T* = {α = *p*/*q* + √2 : *p*/*q* in lowest terms}.

**Proposition 6.** (a) *T* is dense in ℝ and every α ∈ *T* has primitive minimal polynomial *q*²*t*² − 2*pq t* + (*p*² − 2*q*²) (content 1 because gcd(*q*², *p*²) = 1; discriminant 8*q*⁴, not a square), so *H*(α) = max(*q*², 2|*p*|*q*, |*p*² − 2*q*²|) ≍<sub>*R*</sub> *q*² for |*p*/*q*| ≤ *R*. (b) |*x* − α| = |*y* − *p*/*q*| with *y* = *x* − √2. (c) Hence the translate score is *S*<sup>*T*</sup>(*x*) = μ(*x* − √2)/2 if *x* − √2 is irrational, and = 1/2 if *x* − √2 is rational; always *S*<sup>*T*</sup>(*x*) ≤ *S*<sub>2</sub>(*x*). (d) For almost every *x*, *S*<sup>*T*</sup>(*x*) = 1 while *S*<sub>2</sub>(*x*) = 3.

*Proof.* (a) Direct expansion of (*qt* − *p*)² − 2*q*². (b) Subtract. (c) Divide −log|*y* − *p*/*q*| by log *H* = 2 log *q* + *O*<sub>*R*</sub>(1); for rational *y* = *a*/*b*, |*y* − *p*/*q*| ≥ 1/(*bq*), so the limsup is ≤ 1/2 and equals 1/2 using *p*/*q* with |*aq* − *bp*| = 1. *T* ⊂ algebraic numbers of degree 2. (d) Khintchine: μ(*y*) = 2 almost everywhere; Sprindžuk (§3.3c). ∎

**Cost.** Same error, same target: translating costs the square of the height of the rational approximation of *x* − √2 (log-height ratio 2), and against unrestricted quadratics at least a factor 3 for almost every *x*. Conversely the family can win spectacularly on a special target: *x*<sub>*B*</sub> = √2 + 10<sup>−60</sup>Λ, Λ = 1 + Σ 10<sup>−*k*!</sup>, is transcendental and has *S*<sup>*T*</sup> = ∞ (so *S*<sub>2</sub> = ∞), because *x*<sub>*B*</sub> − √2 is a rational multiple of a Liouville number. The checker confirms the first rows: α<sub>*n*</sub> = 10<sup>−60</sup>λ<sub>*n*</sub> + √2 (λ<sub>*n*</sub> the *n*th truncation) with *L* = 411, 438, 558 and scores 0.506, 0.530, 0.635, against the heuristic (60 + (*n*+1)!)/(2(60 + *n*!)) = 0.508, 0.532, 0.636 (tolerance 0.02 enforced); the score exceeds any bound only once *n*! ≫ 60.

**Named transcendental target e.** *y* = e − √2 is irrational (otherwise e would be algebraic); μ(*y*) is **not known** to me (only ≥ 2). For the continued-fraction convergents *p*/*q* of *y* up to *q* ≈ 10<sup>15</sup> the translate scores are 0.90–1.10, with matched-error log-height ratios 1.53, 1.68, 1.89 against rational approximations of e itself (translate heights 10<sup>4</sup>, 10<sup>5</sup>, 10<sup>8</sup> against rational heights 10<sup>3</sup>, 10<sup>3</sup>, 10<sup>4</sup>), rising toward the predicted 2. Finite measurements only.

**Target in the family's own field.** For *x* = 1/3 + √2 (quadratic) every translate with *p*/*q* ≠ 1/3 has *r* ≥ 1/(3*q*), *H* ≈ 2*q*², and the exponent log(3*q*)/log *H* = 0.554, 0.528, 0.519 at *q* = 10<sup>3</sup>, 10<sup>6</sup>, 10<sup>9</sup> (+1) tends to 1/2, although *S*<sub>*d*</sub>(*x*) = 2 for all *d* ≥ 1. The family does not see its own field.

### 5.3 A counting restriction (E10)

**Proposition 7.** Let *F* be a set of real numbers with *N*<sub>*F*</sub>(*T*) = #{α ∈ *F* ∩ [*a*, *b*] : *H*(α) ≤ *T*} ≤ *C T*<sup>γ</sup> for all *T* ≥ 1, for some heights *H* on *F*. Then for almost every *x* ∈ [*a*, *b*] and every *E* > γ, only finitely many α ∈ *F* satisfy |*x* − α| < *H*(α)<sup>−*E*</sup>; thus the score of the family satisfies *S*<sup>*F*</sup>(*x*) ≤ γ almost everywhere.

*Proof.* Summing the lengths 2*H*<sup>−*E*</sup> over α with 2<sup>*k*</sup> ≤ *H*(α) < 2<sup>*k*+1</sup> gives ≤ 2*C* 2<sup>(*k*+1)γ</sup> 2<sup>−*kE*</sup>, summable over *k* for *E* > γ; apply Borel–Cantelli. ∎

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

Three real numbers agree to 60 digits: *x*<sub>*A*</sub> = √2 (degree 2, *S*<sub>*d*</sub> = 2), *x*<sub>*C*</sub> = ⌊√2·10<sup>60</sup>⌋/10<sup>60</sup> (rational, *S*<sub>*d*</sub> = 1), and *x*<sub>*B*</sub> = √2 + 10<sup>−60</sup>Λ (transcendental, *S*<sub>2</sub> = ∞ by §5.2; *S*<sub>1</sub> unknown to me). For the 15 Pell bases 7/5, 41/29, … below √2 with *q* ≤ 10<sup>12</sup> the exact zero runs are identical for all three (first six: 22, 32, 42, 52, 63, 73; each run decided on certified rational intervals for *x*<sub>*A*</sub>, *x*<sub>*B*</sub> and *x*<sub>*C*</sub>). A finite zero run, an observed plateau of σ, or a finite table of near misses cannot certify algebraic degree, transcendence or β-normality; the Liouville rows of §4 show the opposite pattern (a table that keeps growing is still a finite table).

**The invariant *S*<sub>1</sub> = ∞ does not decide normality.** 1 + Σ 10<sup>−*k*!</sup> has only digits 0 and 1 and is not normal in base 10, and has *S*<sub>1</sub> = ∞. Bugeaud (*C. R. Acad. Sci. Paris* **335** (2002), 117–120, quoted from memory, **not verified here**) constructs Liouville numbers that are normal. If that citation holds, *S*<sub>1</sub> = ∞ occurs with both a normal and a nonnormal example. For every other value (*S*<sub>*d*</sub> = 1, 2, …) a normal and a nonnormal example with the same value are not supplied here; for the algebraic irrationals normality is itself open. Mark these cells **Open**.

## 8. Evidence per claim, negative controls, unresolved steps

| Claim | Evidence | Negative control |
| --- | --- | --- |
| E1, E2 | Paper proofs §1; sweeps (217 expansions), 234 exact-power cases, 28 reflected-power cases; exact floors | formula fails outside the hypotheses (∛2 + 1/2; 9/5, 29/10); 12-digit decimal evaluation wrong in 47/180 cases |
| E3 | Paper proof §2; 13 976-polynomial box; sharp attainment; exact reflected minimal polynomials | none needed (equalities attained) |
| E4 | Paper proof §3.1–3.2 | α = *x* excluded; rational *x* gives 1 not 0 |
| E5 | (a) proof; (b), (c) external with citations and caveats | table rows are finite measurements and labelled so |
| E6 | Paper proof; scan of 601 values of *a* | cubic or higher units not claimed |
| E7 | Paper proof; min-polynomial identity for 5 889 reduced fractions; tables | target 1/3 + √2 shows the family fails on its own field |
| E10 | Paper proof (Borel–Cantelli); counts 32, 307, 3 051, 30 557 | a family with γ > 1 is needed to exceed score 1 a.e. |
| E8 | Paper proofs; exact Q(φ) check for *n* = 2…79; 6 non-integral determinants; 34 pairs consistent with Lemma R | φ and 3/2 counterexamples; Lemma R not claimed for irrational β |
| E9 | Exact identical runs on 15 bases × 3 numbers | — |

**Unresolved steps.**
1. The only classical inputs (Schmidt LNM 785 Ch. VI Cor. 1E, Wirsing 1961, Davenport–Schmidt 1967, Sprindžuk 1969) were checked through Ooto and Poëls only, not at the primary source. A Wave 2 source check should confirm them at the pages above.
2. Lemma R is a paper proof adapted from the Lean proof; it is not formalized.
3. μ(e − √2) and exact *S*<sub>*d*</sub>(e) for *d* ≥ 2 are unknown; the e tables are finite.
4. The height budget for a predictable prefix with all side information charged (BA-36 extension), the comparison table with finite-state dimension and a normal control, and β-normality (transformation, admissible language, invariant measure) are not attempted.

**Strongest objection.** The zero run after `10.` is −log|*x* − β| in units of log β: it records one Diophantine fact about β, and the "algebraic base" plays no role beyond fixing *H*. The identity *S*<sub>*d*</sub> = 1 + *w*<sub>*d*</sub><sup>\*</sup> is therefore a restatement of the classical theory, carries no digit-distribution content, and a plateau in *d* certifies nothing about normality. The study's value is the exact window, the reflection, the constants, the obstruction for units, the cost-2 translate family and the GF-589 audit, not a new transfer principle.

**Next discriminating test.**
1. Check the five external statements (Schmidt LNM 785 Ch. VI Cor. 1E, Wirsing 1961, Davenport–Schmidt 1967, Sprindžuk 1969, Bugeaud 2002) at their primary sources; that settles E5 and the §7 remark.
2. For the golden mean (an irrational Pisot β), where §6 shows the integer-base separation is false, state the β-shift analogue with its Parry measure and test it exactly on cylinder frequencies. Success would be the first non-integer-base transfer; the φ counterexample predicts a necessary correction term of size φ<sup>−*n*</sup>.
3. Look for a dense target-independent family with counting exponent γ > 1 and a closed height formula (Proposition 7 shows γ = 1 caps the translates at score 1 almost everywhere); then recompute its score for e, ln 2 and π with exact intervals.

## 9. Replay

From this folder, on Hail (`ssh -o BatchMode=yes hail`, Python 3.14.4, not WSL; the checker was also run locally under Python 3.13 with identical output):

```
python3 -I -B check_bases.py > out_n.txt        # exit 0, about 6 s
python3 -I -B -O check_bases.py > out_o.txt     # exit 0
cmp out_n.txt out_o.txt                         # identical
```

Both outputs and `expected_output.txt` have SHA-256 `b11d004ec7f8a52fb06c91178d6bdf5f65ed7dcdc6f745d8f48711dad8291ebf`; `check_bases.py` has SHA-256 `7f5d4f091aab2536784c96c5a4ae12356b15ccdae66f9ba2fbdfb7e2f48d6b4a`. The checker uses no `assert`, so `-O` removes nothing and the outputs coincide. Differences between normal and `-O` runs: none. Replay files lived under a private directory in `/tmp` on Hail and were removed afterwards; `~/wave3b-timing` was not touched.
