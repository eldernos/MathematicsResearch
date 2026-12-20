# Phase 78 · Package A review (Joint Pell controls)

**Reviewed revision.** Commit `174e5d62ee48da4c456421ad359df595dfa961f1`, tree `9fe49d34f15542757699c50d615de781326f0881`. `git rev-parse HEAD` matched both before any edit. Reviewed files: `notes/phase78/Pell/README.md` (232 lines), `check.py`, `expected.txt`, `rows.txt`.

**Reviewer.** Claude Opus 5.5 (Anthropic) as the Wave 2 cross-provider referee. This is cross-model review. It is not independent human peer review.

**Method.** I rebuilt each claim from the definitions in README §1, then checked it against the cited sources at their actual hypotheses:

* `notes/phase71/Pell/{README,Controls,Separation}.md` and `notes/phase71/Projection.md`
* `docs/barriers.md#ba-308`, `notes/phase72/Quadratic.md`, `notes/phase74/Results.md` §2 and `notes/phase59/w2-ex-ternary-a1c2-astra.md`
* `NormalityChecker/Phase71Pell.lean` (`res_modEq_q`, `res_modEq_p`, `pell_trit_reader`, `pell_trit_one_iff_phase`) and `NormalityChecker/Phase72Parity.lean` (`earlier_trit`, `earlier_floor`)
* the text of Corvaja–Zannier, arXiv math/0311030v2, Proposition 2. I extracted it with `pdftotext` on Hail and read (2.8) and its conclusion verbatim.

I also wrote a separate exact-arithmetic script of my own, not part of the package, and ran it outside the repository. It covered these checks:

* §5 lift formulas: 10,305 (row, multiplier, offset) cases on rows 6–60, including 69 multipliers with *H* = −1.
* §3 reduced denominators and CRT signs.
* §4 exact-zero lattice: 34,350 random (*B*, *D*) pairs, plus the τ–*w* exception algebra for both signs.
* The odd-row claim 3 ∤ *q* on rows up to 200.
* §7 identity and chord inequalities on a grid of 200,001 points.
* §2 margin and critical point.
* §3 Fourier-tent bound.

Every assertion passed. These checks are finite evidence. They support the algebra but establish no limiting claim.

## Verdicts

| Id | Section | Claim | Verdict |
|---|---|---|---|
| A-1 | §1 and table | Reader, the four tests and the comparison table | ACCEPT WITH MINOR REVISIONS |
| A-2 | §2 | Analytic law: margin, every projection including *c* = 1/2, transfer to *b* = *f* + *o*(1) | ACCEPT |
| A-3 | §3 | Sieve (2) and sequence J: grid, denominators, congruences | ACCEPT WITH MINOR REVISIONS |
| A-4 | §4 | (1) for J, short prefixes, exact zeros, rigidity, failed update | ACCEPT WITH MINOR REVISIONS |
| A-5 | §5 | Lift formulas, the 1/6 obstruction on odd rows, the variant with both offsets | ACCEPT WITH MINOR REVISIONS |
| A-6 | §6 | A common tape is incompatible with a uniform even-row marginal; random Cantor tail | ACCEPT WITH MINOR REVISIONS |
| A-7 | §7 | Genuine sign at *i* = *j* − 3, both consequences, use of GF-519 | ACCEPT |
| A-8 | §8 and `check.py` | Finite certificate and replay | ACCEPT WITH MINOR REVISIONS |

No finding is a false statement, a fatal gap or an inapplicable citation. Every item below is either a minor incomplete justification or a wording and scope correction.

**Strongest surviving version.** The abstract survives as written once "no sufficiently late row hits" is restricted to the cut at offset 0 (finding A-1a). The statement then reads: on the true scales there is one grid sequence J with these properties:

* reduced denominators *q*/gcd(*q*, *s*) and *P*/gcd(*P*, *s*) at every offset;
* a uniform residue law within each parity and absolutely continuous projections for every *c*, including *c* = 1/2;
* the two-coefficient inequality (1) and *o*(*j*) prefixes across (*b*, τ, *w*);
* the unreduced congruences modulo *M* = *g*⌊√ℓ⌋!, and agreement with any finite initial segment;
* a uniform margin from the middle third at offset 0.

J violates the consecutive update even with vanishing error. It hits at offset 1 on at least relative lower density 1/6 of odd rows (§5). A variant that changes the 3-adic lift avoids both offsets. A single common tape that avoids both offsets and passes the prefix test cannot have a uniform even-row marginal.

## Findings by claim

### A-1 · §1 reader, tests and table

**Reconstruction.** I confirmed these steps:

* *p*² − 2*q*² = ε, *A* = 2*p*² − ε = 4*q*² + ε and *A*² − 8*P*² = 1.
* *r* = *sA* mod *P* = (2*pu* − ε*s*) mod *P*. The congruences *r* ≡ ε*s* (mod *q*) and *r* ≡ −ε*s* (mod *p*) are kernel-verified for general *t* in `res_modEq_q` and `res_modEq_p`, and the trit reader in `pell_trit_reader` and `earlier_trit`.
* *E*<sub>*s*</sub> = *s*/[*P*(*A* + 2√2·*P*)] < 1/(3*P*), because *A* + 2√2·*P* > 4√2·*P* and *s* ≤ *P*.
* A nonintegral point on the 1/*P* grid has fractional part at least 1/*P* > 3*E*<sub>*s*</sub>, so the floors at multipliers 1 and 3 agree.
* *P*<sub>ℓ+1</sub> = 3*P* + *A* lies in (3*P*, 6*P*], so the gaps in *j* are 1 or 2.
* Row 2 gives *a* = {9/2} = 1/2. Row 1 gives rational trit 0 and true trit 2, which `check.py` line 76 checks via ⌊√72⌋ = 8.
* The update constant is −ε<sub>ℓ</sub>·*t*<sub>ℓ+1</sub>/(*q*<sub>ℓ</sub>*q*<sub>ℓ+1</sub>), from Phase 71 README §2 with *q*<sub>1</sub> = 1. Hand check from row 2 to row 3: 9·(1/2) − 27/10 ≡ 4/5 = {189/5}.

I checked every table cell against Controls §§1–3, Separation, Projection and §§2–6 of the note. All are correct except the following.

* **A-1a (wording and scope), line 3.** "yet no sufficiently late row hits the middle third." The note defines "hit" as the test at *d* = 0 only in §1 (line 11), after the abstract. Its own §5 (line 152) shows that J hits at offset 1, a covered cut, on at least relative lower density 1/6 of odd rows. Without the qualifier a reader may infer avoidance of the digit 1 of 2√2 at every late cut.
  **Correction:** write "no sufficiently late row hits the middle third at offset 0 (fractional place *j* + 1)".
* **A-1b (wording), line 42, J cell "Modulo *p* only at 0".** *r*<sub>*d*</sub> ≡ −ε*s* (mod *p*) holds at **every** offset. The sign modulo *q* fails at every offset, because it would need (*q*/gcd(*q*, *s*)) | 2(*k* − 1), while *q*/gcd(*q*, *s*) ≥ *q*′ > 2(*k* − 1) ≥ 2*M* eventually. My script confirmed the equivalence on all 10,305 cases.
  **Correction:** write "Modulo *p* only (every offset), §4".
* **A-1c (wording), lines 40–41, Controls §2 column.** "No grid in random version" and "Almost surely no" understate the deterministic version. Controls §2 requires an irrational *y*, so every *b* is irrational, there is no grid, and no denominator exists.
  **Correction:** write "No (irrational *y*; random tapes a.s.)" in both cells.

### A-2 · §2 analytic projection

**Reconstruction.**

* *f* = ({ε(*U* + 1/6)} + β)/2 is uniform on [β/2, (β + 1)/2) within each class modulo four. Within a parity the two classes have weight 1/2 each, so *f* is uniform within parity. The rotation on *U* = log<sub>3</sub>(3τ) has an irrational slope by the norm argument.
* 2*f* − ετ ≡ ε(*U* − τ + 1/6). Concavity gives *U* − τ ≥ −1/3. From log τ ≤ τ − 1, *U* − τ ≤ 1 − 1/log 3 + τ(1/log 3 − 1) < 1 − 1/log 3 ≈ 0.0898. The bound is valid but loose: the true maximum is ≈ 0.0042, at *U* = 1 − log<sub>3</sub>log 3. The phase therefore stays at distance ≥ 0.1625 from [1/3, 2/3), at both endpoints of the half-open middle third and for both signs of ε.
* The derivative of *f* − *c*ετ in *U* is ε(1/2 − *c*·log 3·3<sup>*U*−1</sup>). It is strictly monotone in *U* for *c* ≠ 0, so it has at most one zero. At *c* = 1/2 the zero is at *U* ≈ 0.9144, inside (0, 1), and is deleted as stated.
* On compact pieces the inverse is Lipschitz. Reducing modulo 1 adds countably many translates, so null sets pull back to null sets. The pushforward of uniform *U*, restricted to a τ interval and a parity, is absolutely continuous. The block limit follows from the continuous-mapping theorem, since the discontinuities are null. A uniform *o*(1) perturbation preserves weak limits and the strict margin.

No objection.

### A-3 · §3 sieve and sequence J

Each pressure point checked:

* **Equivalence (line 91).** Write *X* = *ktp*/*q* = *F* + φ with *F* = *MQ* + *R*′ and 0 ≤ *R*′ < *M*. Then *X*/*M* = *Q* + (*R*′ + φ)/*M* with (*R*′ + φ)/*M* ∈ [0, 1). So {*X*/*M*} ∈ (*R* + *I*)/*M* exactly when *R*′ = *R* and φ ∈ *I*, using *I* ⊂ [0, 1) and 0 ≤ *R* < *M*. Also *X*/*M* = *tp*/(*qM*) + *n*·*tp*/*q* ≡ *tp*/(*qM*) + *na* (mod 1). The claim is correct.
* **Tent.** *T* = *v*<sup>−1</sup>·1<sub>[−*v*/2, *v*/2]</sub> ∗ 1<sub>[−*v*/2, *v*/2]</sub> has height 1, half-width *v*, mean *v*, and *T̂*(*h*) = *v*<sup>−1</sup>(sin(π*hv*)/(π*h*))². The bound min(*v*, 1/(*vh*²)) holds, and actually improves by a factor 1/π². The support has length 2*v* = |*I*|/(2*M*), which fits inside (*R* + *I*)/*M*.
* **Sieve.** For π ∤ *M* the excluded classes are *k* ≡ 0 and 2*k* ≡ 1 modulo π, at most two (one at π = 2). For π | gcd(*q*, *M*), *k* ≡ 1 gives *k*(2*k* − 1) ≡ 1, so no condition is needed (see A-3b). There are at most ∏(1 + ν<sub>π</sub>) ≤ 3<sup>*r*</sup> signed terms. The main term is ≥ *vH*·3<sup>−*r*</sup>, and rounding costs ≤ *v*·3<sup>*r*</sup>. Since *r*! ≤ *q*, *r* log *r* ≲ log *q*, so 3<sup>*r*</sup> = *P*<sup>*o*(1)</sup>.
* **Error terms.** Large-modulus progressions cost ≤ 3<sup>*r*</sup>·2(*H*·*P*<sup>−η/4</sup> + 1). The tail costs ≤ 3<sup>*r*</sup>·2(*H* + 1)/(*vL*). Low frequencies cost ≤ 3<sup>*r*</sup>·2*P*<sup>7η/8</sup>. Here *hd* ≤ *P*<sup>η/2</sup> < *q*′, so (1) with *B* = *hd*, *D* = 0 and δ = η/8 gives ‖*hda*‖ > *P*<sup>−η/8</sup>/(*hd*), and each geometric sum is < *P*<sup>5η/8</sup>. Each error is *o*(*vH*·3<sup>−*r*</sup>) because *v*, 3<sup>−*r*</sup> and *M*<sup>−1</sup> are all *P*<sup>−*o*(1)</sup>. In particular *H*/(*vL*) ≪ *vH*·3<sup>−*r*</sup> reduces to *v*²·*L*·3<sup>−*r*</sup> → ∞, which holds with room *P*<sup>η/4 − *o*(1)</sup>. No factor of *P*<sup>*o*(1)</sup> is lost.
* **Choice of *n*.** For each fixed η, the least admissible *n* is ≤ *P*<sup>η</sup> eventually, so *k* = *P*<sup>*o*(1)</sup>. Also *n* ≥ 1 gives *k* ≥ 2.
* **Sequence J.** I verified all of the following exactly:
  * *r*<sub>*d*</sub> = *s*(2*kp*² − ε) mod *P*, *w*<sub>*d*</sub> = *r*<sub>*d*</sub>/*P*, and the tripling relations.
  * The unit claims: 2*kp*² − ε ≡ −ε (mod *p*) and ≡ ε(2*k* − 1) (mod *q*).
  * The reduced denominators *q*/gcd(*q*, *s*) and *P*/gcd(*P*, *s*) at every offset.
  * *ksp* − *sp* = *Mnsp* and *s*(2*kp*² − ε) − *sA* = 2(*k* − 1)*sp*².
  * At *d* = 0, *u*<sub>0</sub> ≡ *tp* (mod *M*).
  * gcd(*u*<sub>0</sub>, *q*) = *g*, matching Controls §1.

  The alternative *R* = ⌊*tp*/*q*⌋ mod *M* gives *u*<sub>0</sub> ≡ *tp* mod *q* modulo *M*, and the floor lifts modulo every fixed power of 3 eventually, since 3<sup>*D*</sup> | ⌊√ℓ⌋! eventually.

Minor items:

* **A-3a (justification not stated), line 103.** *M* = *g*⌊√ℓ⌋! = *P*<sup>*o*(1)</sup> needs *g* = gcd(*q*, *t*) = *P*<sup>*o*(1)</sup>. The note never says so. It follows from the unit lemma of [GF-574 §1](../../notes/phase71/Pell/Separation.md#1-unit-coordinates), which gives *v*<sub>3</sub>(*P*) = *o*(ℓ). Controls §1 already records *gM* = exp(*o*(ℓ)).
  **Correction:** one clause citing the lemma.
* **A-3b (justification not stated), line 93.** "Sieve the primes dividing *q* but not *M*" should say why the others are harmless: *k* = 1 + *Mn* ≡ 1 modulo π | *M*, so *k*(2*k* − 1) ≡ 1. This also covers π = 2 and π = 3. For ℓ ≥ 4 both lie in ⌊√ℓ⌋!, and 3 | *q* implies 3 | *g*.

### A-4 · §4 separation, exact zeros and update

* **(1) for J.** *Bb* + *D*τ ≡ *kBa* + *D*τ. True (1) at (*C* + 1, δ/2) together with (*kB*)<sub>∗</sub> ≤ *k*·*B*<sub>∗</sub> (also when *B* = 0) gives the bound. The exact alternative is *P* | *t*(*kBp*² + *D*), equivalently *p*′ | *D* and *q*′ | ε*kB* + *D*. My script confirmed this on 34,350 pairs, including the integrality of *Bb* + *D*τ. The relation (1, −*p*²) lies in the original lattice, since *p*′ | *p*² and *q*′ | ε − *p*² = −2*q*², and it forces *b* ≡ *p*²τ = {*tp*/*q*}.
* **Prefixes.** The axis decomposition (*k*3<sup>*m*</sup>, 0), (0, 3<sup>*m*</sup>), (2*k*3<sup>*m*</sup>, −ε3<sup>*m*</sup>) is correct. The sum version is stated verbatim in Separation lines 14 and 51: "for a fixed finite list of integer vectors … even for repeated vectors", and "two copies of a vector with opposite signs". Only the two pure axes occur, with at most four coefficients. The worst case is *w* against *w*, with stripped product ≤ (2*k*)² = 4*k*².
* **Exceptions, both signs, all label pairs.**
  * *b* against τ or *w*: *D* is a signed power of 3, which *p*′ does not divide.
  * *b* against *b*: *q*′ | 3<sup>*m*</sup> ∓ 3<sup>*n*</sup>, using gcd(*k*, *q*) = 1.
  * *w* against *w*: *q*′ | (2*k* − 1)(3<sup>*m*</sup> ∓ 3<sup>*n*</sup>), using gcd(2*k* − 1, *q*) = 1.
  * τ against τ: *p*′*q*′ divides the difference.
  * τ against *w*: the coefficients are *B̃* = ∓2*k*3<sup>*n*</sup> and *D* = 3<sup>*m*</sup> ± ε3<sup>*n*</sup>. At *m* = *n*, either *D* = 2·3<sup>*n*</sup>, or *D* = 0 and then *q*′ | 2*k*3<sup>*n*</sup>, which forces *q*′ | 2. At *m* ≠ *n*, *p*′ | 3<sup>|*m*−*n*|</sup> ± ε, so *p*′ | 3<sup>2|*m*−*n*|</sup> − 1. This is the correct divisor: the *q*′ condition 3<sup>*m*</sup> ∓ ε(2*k* − 1)3<sup>*n*</sup> is not a difference of powers of 3 once *k* > 1. The note's switch to "either divisor" is necessary and correct.
* **Corvaja–Zannier.** Verified against the source text. Proposition 2: "All but finitely many solutions (*u*, *v*) ∈ (*O*<sub>*S*</sub><sup>×</sup>)² to Σ<sub>μ∈*M*<sub>*K*</sub></sub> log⁻ max{|*u* − 1|<sub>μ</sub>, |*v* − 1|<sub>μ</sub>} < −ε·max{*h*(*u*), *h*(*v*)} (2.8) are contained in finitely many 1-dimensional subgroups … *u*<sup>*p*</sup> = *v*<sup>*q*</sup> …".
  * With *K* = ℚ(√2) and *S* the two real places plus the inert place over 3, both *Z*² and 3<sup>*r*</sup> are *S*-units.
  * *Z* = *A* + 2*P*√2 ≡ ε (mod *q*) and ≡ −ε (mod *p*), so *P* | *Z*² − 1 in ℤ[√2].
  * Every term of (2.8) is ≤ 0, so the places over primes of *p*′ alone push the sum below −log *p*′ = −(1/2 + *o*(1))·log *P*. The heights are *O*<sub>*C*</sub>(ℓ).
  * *Z*<sup>2*p*</sup> = 3<sup>*rq*</sup> forces *q* = 0 (norm 1 against 9<sup>*rq*</sup>) and then *p* = 0. So no pair lies on any 1-dimensional subgroup, and only finitely many pairs, uniformly in *r* ≤ 2*Cj*, can satisfy (2.8) for a small fixed ε. The citation applies.
* **A-4a (exposition), lines 135 and 208.** The note says "multiplicatively independent by norms … excluded eventually". It should state the form of the exceptional set, finitely many subgroups *u*<sup>*p*</sup> = *v*<sup>*q*</sup>, and that independence of **each pair** rules them out. It should also say that (2.8) sums over all places with nonpositive terms. The argument is correct, but these two facts are what make the citation applicable.
* **Rigidity and update.** For J the sign modulo *q* needs *q*′ | 2(*k* − 1) (confirmed). The half-turn is correct. For vanishing update error, subtracting the true update gives Δ<sub>ℓ+1</sub> ≡ *K*Δ<sub>ℓ</sub> + *o*(1). Then *w* − *z* ≡ 2Δ and *z*<sub>ℓ+1</sub> − *Kz*<sub>ℓ</sub> = *E* − *KE*′ → 0, so *w*<sub>ℓ+1</sub> ≡ *Kw*<sub>ℓ</sub> + *o*(1).
  * As *U* → 0⁺, τ → 1/3 and *w*<sub>ℓ</sub> → ε(0 − 1/3 + 1/6) = −ε/6.
  * Both 3·(∓1/6) and 9·(∓1/6) are ≡ 1/2, independent of the sign. This contradicts the ≥ 0.1625 margin on row ℓ + 1.
  * Rows with *U* → 0 exist by equidistribution. *U* → 1⁻ works as well, with limit +ε/6.

  No objection.

### A-5 · §5 earlier lift

* **Formulas.** Let ρ = *F* mod 3<sup>*d*</sup>. Then (*u*<sub>0</sub> + *q*ρ)/3<sup>*d*</sup> = *ksp* − *q*⌊*F*/3<sup>*d*</sup>⌋ lies in [0, *q*) and is ≡ *ksp* (mod *q*). Then 2*pu*<sub>*d*</sub> − ε*s* = (*P*(*H* + *w*) + 2*P*ρ)/3<sup>*d*</sup>, so *w*<sub>*d*</sub> = (*w* + ((*H* + 2*F*) mod 3<sup>*d*</sup>))/3<sup>*d*</sup> with the least nonnegative residue. This holds for *H* ∈ {−1, 0, 1, 2}: since 2*b* − ετ ∈ (−1, 3), *H* = −1 occurs and is handled, because (−1 + 2ρ) mod 3<sup>*d*</sup> is nonnegative. My script confirmed the formula on 10,305 cases, 69 of them with *H* < 0. `check.py` lines 54 and 56 test the case *d* = 1. A hit at *d* = 1 occurs exactly when (*H* + 2*F*) ≡ 1 (mod 3).
* **Obstruction.** On odd rows 3 ∤ *q*, since −1 is not a square mod 3 (checked to row 200). Then *u*<sub>0</sub> ≡ *tp* ≡ 0 (mod 3) forces *L* = 0. For 1/3 < *b* < 1/2, 2*b* + τ ∈ (1, 2), so *H* = 1 ≡ 1 and *w*<sub>1</sub> is middle. The odd-row share of *b* ∈ (1/3, 1/2) tends to 1/6. Note that *D*<sub>0</sub> = ⌊√ℓ⌋ gives 3<sup>*D*<sub>0</sub></sup> = *P*<sup>*o*(1)</sup>, since log *P* ≍ ℓ.
* **Variant.** On *I* (length ≤ 2/ℓ) the quantity 2*b* − ετ crosses at most one integer. The longest piece has length ≥ |*I*|/2. If *F* ≡ *R* (mod 3<sup>*D*<sub>0</sub></sup>) and 2*R* ≡ −*H*, then *w*<sub>*d*</sub> = *w*/3<sup>*d*</sup> < 1/3 for 1 ≤ *d* ≤ *D*<sub>0</sub>. The other properties are unchanged, because *k* is still *P*<sup>*o*(1)</sup> with gcd(*k*(2*k* − 1), *q*) = 1 and *b* ∈ *I*.
* **A-5a (wording), line 154.** The enlarged modulus has 3-part 3<sup>*D*<sub>0</sub> + *v*<sub>3</sub>(*M*)</sup>. Fixing *R* modulo 3<sup>*D*<sub>0</sub></sup> and modulo the prime-to-3 part therefore leaves *R* free modulo 3<sup>*v*<sub>3</sub>(*M*)</sup>.
  **Correction:** write "take any *R* with …".
* **A-5b (wording), line 152.** The obstruction for J uses 3 | *M*, which holds once ⌊√ℓ⌋ ≥ 3 or 3 | *g*, so it holds "eventually". Say so.

### A-6 · §6 common tape

* **Identity.** 2*tp*/*q* − ετ = *tA*/*P* = 2*t*√2 + *E*<sub>*t*</sub> holds exactly; my script checked it with exact fractions on rows 2–60. Hence 2*b* ≡ *ty* + ετ + *E*<sub>*t*</sub> (mod 2), and *w*<sub>*d*</sub> = {*sy* + *E*<sub>*s*</sub>}. Also *b* − *c*ετ ≡ *t*(*y*/2) + (1/2 − *c*)ετ + *E*<sub>*t*</sub>/2. Projection §2 applies to an arbitrary stationary tape, and §4 there says so explicitly.
* **Omitting 1.** A true middle tail at a covered cut that the positive *E*<sub>*s*</sub> turns into a miss satisfies {*sy*} ∈ [2/3 − *E*<sub>*s*</sub>, 2/3).
  * For *d* = 1, *w*<sub>0</sub> ∈ [0, *E*<sub>*t*</sub>), so ‖3*w*‖ < 3*E*<sub>*t*</sub>.
  * For *d* = 0, ‖3*w*‖ ≤ 3*E*<sub>*t*</sub>.
  * Both are < 1/*P* ≤ 3<sup>−*j*</sup>, inside the stated 9*E*<sub>*s*</sub> < 3/*P*.

  So {3*w*} begins with ≥ *j* − 1 equal trits, and offsets 1 and 2 of *w* share ≥ *j* − 2 trits. This contradicts the prefix test with *C* ≥ 2.
* **Constant parity.** On even rows {*ty*} + τ + *E*<sub>*t*</sub> ∈ (1/3, 2 + *o*(1)), using τ ∈ (1/3, 1) because *P* is not a power of 3.
  * *e* = 0 gives *b* ∈ (1/6, 1) ∪ [0, *o*(1)).
  * *e* = 1 gives *b* ∈ (2/3, 1) ∪ [0, 1/2 + *o*(1)).

  The excluded compact subintervals of (0, 1/6) and (1/2, 2/3) are as stated. The random Cantor-tail sketch matches Controls §2: the coefficient 3<sup>*m*</sup> ∓ 2·3<sup>*n*</sup> or 3<sup>*m*</sup> ± 3<sup>*n*</sup> on *ty*/2 is nonzero, O(*C*²*j*²) pairs each have probability O(3<sup>−γδ*j*</sup>), and the sum is summable.
* **A-6a (exposition), line 171.** Display the exact identity above. The displayed congruence depends on it, and the note leaves it implicit.

### A-7 · §7 genuine sign

* **Identity.** cos(4π*a*<sub>3</sub>) = 1 − 2*Y*², so *T* − 3 = −8*Y*² + 7*Y* + 1 = (1 − *Y*)(8*Y* + 1).
* **Chord bound.** Put *a*<sub>3</sub> = 1/4 + δ with |δ| = ‖*a*<sub>3</sub> − 1/4‖ ≤ 1/2. Then 1 − *Y* = 2 sin²(πδ) ≥ 8δ² by Jordan's inequality, and ‖4*a*<sub>3</sub>‖ = ‖4δ‖ ≤ 4|δ|. This holds for every *a*<sub>3</sub> ∈ [0, 1); the grid check confirmed it to 10<sup>−12</sup>.
* **Sizes.** sin(π/27) ≈ 0.1161 < 1/8, and 1 − 8 sin(π/27) ≈ 0.0713 > 0.
* **Bound on ‖4*a*‖.** (1) with *B* = 4 gives ‖4*a*‖ > *P*<sup>−δ</sup>/4, because 4<sub>∗</sub> ≤ 4 and *q*′ ∤ 4. Also ‖4*a*‖ ≤ 27‖4*a*<sub>3</sub>‖ since *a* = {27*a*<sub>3</sub>}.
* **Consequence 2.** The empirical laws put mass ≥ 1 − O(1/*N*) on the closed set {*T* ≥ 3}. The limit law is supported on the zeros of *T* − 3, which are at most three points. Pushing forward by ×27 gives a finitely supported limit of *a* on consecutive blocks of growing length. That contradicts GF-573 at *c* = 0, which lies in its hypothesis range *c* ≠ 1/2.
* **GF-519.** The source note states, for a return from a nonzero trit at *m* to trit *a* ∈ {1, 2} at *n* after zeros: *j* = *o*(*m*), gcd(*D*<sub>*m*</sub>, *D*<sub>*n*</sub>) = 3<sup>*o*(*n*)</sup>, and *A*²*D*<sub>*m*</sub> − *D*<sub>*n*</sub> = *a*(2*P*<sub>*n*</sub> − *a*).
  * Applying it to (*m*, *n*) and to (*n*, next nonzero position) gives the two *o*(*i*) gaps.
  * 3 ∤ *N*<sub>*m*</sub> at a nonzero cut, since *v*<sub>3</sub>(*D*<sub>*m*</sub>) = 2 min(*m*, *v*<sub>3</sub>(*P*<sub>*m*</sub>)) = 0. So gcd(*N*<sub>*m*</sub>, 9<sup>*i*−*n*</sup>*N*<sub>*n*</sub>) = gcd(*N*<sub>*m*</sub>, *N*<sub>*n*</sub>).
  * The value *v* = 1 is covered. The warning about all-zero blocks matches GF-519 §3.

No overclaim: the section explicitly proves no recurrence. No objection.

### A-8 · §8 and `check.py`

I inspected every line of `check.py`:

* **Prefix sort (lines 12–30).** It sorts the numerators *pu*, *t* and *r* over *P*, tripled through offset 2*j*, together with their complements. It skips pairs with themselves. The running maximum is valid because a common prefix is an interval and the pairs of the same index are exactly {*x*, *P* − *x*}. The rational expansions do not terminate, because the denominators are not powers of 3.
* **Bin and target (lines 36–37).** The bin index ⌊48*U*⌋ is computed exactly from (3*t*)<sup>48</sup> ≥ *P*<sup>48</sup>·3<sup>*h*</sup>. The target is (*e*(2*b* + 17) mod 96 + 96β)/192 = *f* at the bin midpoint, because 1/6 = 16/96.
* **Modes (line 44).** Mode 1 imposes *F* ≡ 4*H* (mod 6), that is *F* ≡ *H* (mod 3) and *F* even. This is the finite analogue of 2*R* ≡ −*H* (mod 3) with *R* ≡ 0 on the prime-to-3 part. Mode 0 imposes *R* = 0 with *M* = 6.
* **Identity checks (lines 48–58).** They test §3's identities and §5's formulas at *d* = 1.
* **True rows (lines 78–85).** They test the reader at every offset against `isqrt(72s²)` and `isqrt(8s²)`.
* **Half-turn (lines 86–89).** It is tested.
* **Final check (line 96).** It requires zero *d* = 1 hits in mode 1 and a positive count in mode 0, which serves as the negative control.

Minor items:

* **A-8a (finite-only presentation), lines 97–98.** `hits_d0=0` is a literal string. It holds by construction through the filter on line 46 and is not a measurement. Also, `-O` changes nothing, because the script has no `assert` statements: `require` is a function. Both are harmless and the README claims nothing more. Optionally note them in the paragraph at line 232.

**Replay (exact match).**

| Command | Host | Exit | stdout vs `expected.txt` |
|---|---|---|---|
| `Get-Content -Raw check.py \| ssh hail 'python3 -I -B - 24 96'` (streamed via bash `cat`) | Hail, Python 3.14.4 | 0 | identical |
| `… ssh hail 'python3 -I -B -O - 24 96'` | Hail, Python 3.14.4 | 0 | identical |
| `python -I -B check.py` (defaults from `rows.txt` = `24 96`) | Windows, Python 3.13.13 | 0 | identical |
| `python -I -B -O check.py` | Windows, Python 3.13.13 | 0 | identical |

Output in all four runs:

~~~text
true rows 2..96: cuts=7366 row_hits=38 half_turns=48
mode=0 rows=24..96 max_n=3088 hits_d0=0 hits_d1=26 max_prefix=15
mode=1 rows=24..96 max_n=4611 hits_d0=0 hits_d1=0 max_prefix=15
~~~

SHA-256: `check.py` df27cf3e694417a36ffa5119d69e6aa37b2929ca6836e5a7f81c5aa99807776a, `expected.txt` 3c973ee38e3c33b4b9c659f4f6194dc81e10505dbef0fc213614c41ab31d8e81.

These are finite measurements only. They do not certify (1), the prefix bound, the marginal law or any eventual statement.

## Evidence labels

The labels in the note are appropriate:

* **Kernel-verified:** the inherited reader and CRT identities, as listed above.
* **Paper proof:** §§2–7.
* **External input:** the Subspace Theorem (Bilu Theorem 2.3, used through GF-574 and GF-519) and Corvaja–Zannier Proposition 2.
* **Finite certificate:** §8.
* **Open:** the "Open" paragraph and §7 correctly assert no unconditional recurrence.

No benchmark status is affected.
