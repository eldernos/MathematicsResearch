# Review: the strong ramified lift (C/Inert.md) and the shifted state-cost version

> Review of an earlier draft. The final proof files and decision ledger record which corrections and constants were adopted. Scratch tests in reviews are supplemental only. See [the decision ledger](../Claims.md).

> Internal AI review of an earlier draft. Later corrections, strengthened constants and final Hail evidence supersede preliminary observations. See [the decision ledger](../Claims.md).

**Reviewer:** Claude Opus 5.5 sub-agent, acting as an internal adversarial reviewer. This is a cross-model AI check. It is **not** independent human peer review.
**Objects:** `C/Inert.md` (final text, 13 Dec 23:54) and the shifted bound as briefed, cross-read against `B/State-cost.md` §§1–3.
**Method:** I re-derived every displayed step by hand. I ran one exact replay of the identities, described in §6. I did not modify any other file.

## Verdict

| Claim | Verdict |
|---|---|
| Lemma (1)–(3), ramified prime *p* ∤ *b*, *p* ‖ *D* | **Accepted** |
| Unit doubling (halved last term) and the constants 24^{1/6}, 6^{1/6} | **Accepted** |
| Genuine-carry cost *u*<sub>*N*</sub> = *O*<sub>*b*,*B*</sub>((*s*<sub>*N*</sub>+1)²) | **Accepted** |
| Fixed multipliers: exponent 1/(2+(*a*+1)(*p*−1)) for *v*<sub>*p*</sub>(*D*) = 2*a*+1 | **Accepted** |
| Rational affine images *r*φ+*t*, ordinary changes in any base prime to 5 | **Accepted** |
| Conditional signed-sum consequence (24^{1/6}/√2) | **Accepted as a conditional implication.** Its premise is open. |
| Inert-prime control at depths *o*(log *N*) | **Accepted, with one repaired justification** (R1) |
| Shifted version: carry cost ≤ 2*K* + *O*<sub>*b*</sub>(*B*²(*s*+1)²) | **Accepted** |
| Shifted descent bound *N*+1 ≤ *p*<sup>*a*+1</sup>(2*K*+1) + (*p*+*s*<sup>*p*−1</sup>)<sup>*a*+1</sup>*u* | **Accepted** (the inequality is in fact strict) |
| State-cost application *E*+1 ≥ *C*(*N*+1)^{1/*d*}/(*S*+1)² | **Accepted**, with the bookkeeping note N1 |
| Priority or novelty | **Not assessed.** See L1. |

I found no mathematical error. Two justifications need a repair or a sharper sentence, and the literature still has to be checked before any priority wording.

## 1. Lemma (1): the mod *p*² square

I checked each inference.

* **Rescaling.** *b* is a unit modulo *p*², so the substitution *z* ↦ *z*/*b* multiplies coefficient *j* by the unit *b*<sup>−*j*</sup>. Supports modulo *p*² are therefore unchanged. Then *A*² − *D* = (1−*z*)*V* holds exactly in (ℤ/*p*²)[[*z*]].
* **Lift *H*.** *t*<sub>*j*</sub> is the prefix sum of *A* modulo *p*. If *A*<sub>*j*</sub> ≡ 0 (mod *p*), then *t*<sub>*j*</sub> = *t*<sub>*j*−1</sub>, so the canonical lifts agree and (*dH*)<sub>*j*</sub> = 0. This gives supp(*dH*) ⊆ supp(*A* mod *p*) and *A* ≡ *dH* (mod *p*). Correct. If one lifted before rescaling, the prefix sums would carry the weights *b*<sup>−*j*</sup> and this step would fail. The remark in the text is right.
* **Frobenius count (2).** Modulo *p* we have *A*<sup>*p*−2</sup>*V* ≡ (*A*<sup>*p*</sup> − *DA*<sup>*p*−2</sup>)/*d* ≡ *A*(*z*<sup>*p*</sup>)/(1−*z*), because *p* | *D* and *A*<sup>*p*</sup> ≡ *A*(*z*<sup>*p*</sup>) coefficientwise. The coefficient at *n* is *t*<sub>⌊*n*/*p*⌋</sub>. Hence each *H*<sub>*j*</sub> ≠ 0 with *j* ≤ *m* fills *pj*, …, *pj*+*p*−1, all of which are ≤ *N* when *m* = ⌊(*N*+1)/*p*⌋ − 1. The multiset count C(*s*<sub>*N*</sub>+*p*−3, *p*−2) of exponent sums is a correct upper bound, and *V* mod *p* has support at most *u*<sub>*N*</sub>. For *p* = 2 the factor is 1. Correct.
* **Identity (3).** Write *A* = *dH* + *pE*. Then *A*² ≡ *d*²*H*² + 2*dH*(*A*−*dH*) = *dH*(2*A*−*dH*) (mod *p*²), so *D*/*d* ≡ (2*A*−*dH*)*H* − *V*. Every coefficient of *D*/*d* equals *D* ≢ 0 (mod *p*²). The support of 2*A*−*dH* lies in supp *A* ⊆ supp *Y*. So *m*+1 ≤ *s*<sub>*m*</sub>*h*<sub>*m*</sub> + *u*<sub>*m*</sub>. Correct.
* **Unit doubling.** Suppose every nonzero *Y*<sub>*j*</sub> through *m* is a unit mod *p*. A coefficient (2*A*−*dH*)<sub>*i*</sub> is nonzero exactly when *A*<sub>*i*</sub> ≠ 0, and it is then ≡ *A*<sub>*i*</sub> (mod *p*), a unit. Each nonzero *H*<sub>*j*</sub> lies in {1, …, *p*−1}. At a position where *V*<sub>*k*</sub> ≡ 0 (mod *p*²), the products sum to *D*, which is nonzero but not a unit. One unit product cannot do that, and neither can zero products. So at least two distinct pairs are needed, and pairs at different *k* are distinct. This gives 2(*m*+1−*u*<sub>*m*</sub>) ≤ *s*<sub>*m*</sub>*h*<sub>*m*</sub>, which halves the last term. Correct.
* **Worked example.** *N*<sub>0</sub> = 2 and *N*<sub>1</sub> = 5, so *Y* = 3 − 2*z* + ⋯. Then *U*<sub>0</sub> = 4 and *U*<sub>1</sub> = 12 − 12 = 0. Modulo 25 we have *A* = (3, 16), *H* = (3, 4) and 2*A*−*dH* = (3, 31 ≡ 6). At *k* = 1 the products give 12 + 18 = 30 ≡ 5 = *D*. Verified.

## 2. Carry cost and constants

* *U*<sub>*n*</sub> = −Σ<sub>*h*≥1</sub> *b*<sup>−*h*</sup>[*z*<sup>*n*+*h*</sup>]*Y*². In column *n*+*h* the first index is either ≤ *n*, which costs at most *B*·*L*<sub>*n*</sub> in total, or one of *h* later indices, which costs *hB*². With Σ *hb*<sup>−*h*</sup> = *b*/(*b*−1)², this is the stated bound.
* Sum the recurrence *bU*<sub>*j*−1</sub> = *U*<sub>*j*</sub> − [*z*<sup>*j*</sup>]*Y*² over *j* = 1, …, *n*. Using Σ<sub>*j*≤*n*</sub> |[*z*<sup>*j*</sup>]*Y*²| ≤ *L*<sub>*n*</sub>² gives (*b*−1)Σ<sub>*j*<*n*</sub>|*U*<sub>*j*</sub>| ≤ *L*<sub>*n*</sub>² + |*U*<sub>*n*</sub>|. Correct.
* **24^{1/6}.** Take *Y* = 2*X*−1, so *L*<sub>*N*</sub> = 3 + 2*W*. Then Σ<sub>*j*≤*N*</sub>|*U*<sub>*j*</sub>| ≤ *L*<sub>*N*</sub>²/2 + *O*(*W*+1) = 2*W*² + *O*(*W*+1). Every *U*<sub>*j*</sub> is divisible by 4, so *u*<sub>*N*</sub> ≤ *W*²/2 + *O*(*W*+1). The units are 3 and ±2 modulo 5. The halved inequality (1) gives (½)·*W*·(*W*³/6)·(*W*²/2) = *W*⁶/24. The floor loss 5(*m*+1) ≥ *N*−3 and the term 5*u*<sub>*m*</sub> = *O*(*W*²) are lower order. For 2φ, take *Y* = *X*−1 with *Y*<sub>0</sub> = 2, so *L* = 2 + *W*, the cost is ≥ 1, and the same *W*²/2 results. Correct.
* **6^{1/6}.** The base-3 digits give *Y*<sub>0</sub> = 1 + *d*<sub>1</sub> = 2. The differences are ±1 or ±2, all units mod 5. Telescoping gives *Y*(1/3) = 1 + 2(φ−1) = √5. We have *s*<sub>*N*−1</sub> = 1 + *T*(*N*) and *L* ≤ 2 + 2*T*, which gives *u* ≤ 2*T*² + *O*(*T*+1) and *N* ≤ *T*⁶/6 + *O*((*T*+1)⁵). Correct. The text's *L* ≤ 3 + 2*T* is looser but harmless.
* **Conditional signed sum.** First, *w*<sub>*j*</sub> ≠ 0 exactly when ‖3<sup>*j*−1</sup>*y*‖ > 1/6. The text writes *r*<sub>*j*</sub>, which is off by one index but harmless. Second, if trit 1 is eventually omitted, then ⌊3<sup>*j*+1</sup>*y*⌋ ≡ ⌊3<sup>*j*</sup>*y*⌋ + *d*<sub>*j*+1</sub> (mod 2) shows the parity is eventually constant, so the signs of sin(π3<sup>*j*</sup>*y*) are eventually constant. Third, the pairing works. The partner of a correction with 1/6 < *r* < 1/4 has *r'* = 1 − 3*r* > 1/4, so the partner never opens a pair of its own. When the partner is itself a correction, the pair pays √2 for two corrections. sin(π*r*) + sin(3π*r*) is concave on [1/6, 1/4], with endpoint values 3/2 and √2. Correct as an implication. Its premise is open.

## 3. Fixed multipliers (*v*<sub>*p*</sub>(*D*) = 2*a*+1)

* **Descent identity.** (*A*−*dH*)² = *D* + *d*(*V* − (2*A*−*dH*)*H*) (mod *p*<sup>*r*</sup>). The left side is ≡ 0 (mod *p*²), *p*² | *D* when *r* − 1 ≥ 2, and *d* is a unit. Hence *V* − (2*A*−*dH*)*H* ≡ 0 (mod *p*²), and the identity *A*'² = *D*' + *dV*' holds modulo *p*<sup>*r*−2</sup> with *v*<sub>*p*</sub>(*D*') = (*r*−2) − 1. The condition *r* ≥ 4 is exactly what keeps *p* | *D*' for the next Frobenius step. Correct.
* **Support.** A zero coefficient of *A* is represented by 0 and has (*dH*)<sub>*i*</sub> = 0, so supp *A*' ⊆ supp *A*. On the shortened prefix ⌊(*n*+1)/*p*⌋ − 1, only *H*<sub>*j*</sub> with *j* in that prefix can enter. So |supp *V*'| ≤ *u* + *s*·*h* = *O*<sub>*p*</sub>(*s*<sup>*p*−1</sup>*u*). Correct.
* **Bookkeeping.** After *a* steps *u* = *O*(*s*<sup>(*p*−1)*a*+2</sup>). The final (1) contributes another *s*<sup>*p*−1</sup> and the prefix loses the factor *p*<sup>*a*+1</sup>. So *N* = *O*(*s*<sup>2+(*a*+1)(*p*−1)</sup>). With *a* = 0 this is the exponent 1/(*p*+1), which matches §1. Correct.
* **Affine images.** Choose *q* clearing the denominators of both *r* and 2*t*+*r*. Then *Y* = *q*(2*X*−2*t*−*r*) is a bounded integer series with *Y*(1/*b*) = *qr*√5 and *M* = *qr* ∈ ℤ∖{0}. Ordinary changes in base *b*: (*b*−1)⌊φ⌋ + *d*<sub>1</sub> + Σ(*d*<sub>*j*+1</sub>−*d*<sub>*j*</sub>)*b*<sup>−*j*</sup> = (*b*−1)φ, verified by telescoping. Note that **base 10 is excluded** for φ, because 5 | 10 (and also for √2, because 2 | 10). The text says so.

## 4. Inert prime (control for depths *o*(log *N*))

* **2-adic root.** *F*² ≡ *F*(*z*²) = *F* − *z* (mod 2), so *E* = *F*² − *F* − 1 − *d* ≡ 2*z* − 2 ≡ 0. By induction 2<sup>*n*</sup> | *L*<sub>*n*</sub>, and *L* = *E* + 2*FL* + *L*² gives *G*² − *G* − 1 = *d*. Modulo 2<sup>*R*</sup> only *L*<sub>*n*</sub> with *n* < *R* survive. Their degree in (*F*, *z*) is at most 2*R*−2, and *z* = *z*<sup>2<sup>0</sup></sup>, so the multiset bound C(*J*+2+2*R*, 2*R*) = 2<sup>*o*(*J*)</sup> follows from (*en*/*k*)<sup>*k*</sup>. Correct.
* **Block recoding.** The displayed identity is right, and constant bits give exactly 0. The subset-sum growth argument is right: if adding a unit *w* does not enlarge a nonempty set *S*, then *S* + *w* = *S*, which forces *S* = ℤ/2<sup>*R*−1</sup>. The 2<sup>*R*−1</sup> − 1 interior units therefore reach every residue. Correct.
* **Schedule.** *R*<sub>*j*</sub> = *o*(*j*). For *j* ≥ δ*J*, the bound *R*<sub>*j*</sub> ≥ *r*<sub>*J*</sub> holds once δ²*J* ≥ *r*<sub>*J*</sub>. Monotonicity of *R*<sub>*j*</sub> is **not** needed: the first block of each stage always repairs to modulus 2<sup>*R*<sub>*j*</sub></sup>. Outside the exceptional blocks, the previous block lies in the same stage and was matched mod 2<sup>*R*<sub>*j*</sub></sup>, so *Q*<sub>*k*</sub> ≡ 0 there. The final identity *X*² − *X* − 1 = *d*(1 + *Q*(*X*+*G*−1)) is verified, and the support counts follow. Correct.
* **R1 (repair).** "The bits change infinitely often … *Hence* this is a genuine nearest-integer expansion" is a non sequitur, though the conclusion is true and the "infinitely often" argument itself is right (an odd stage sum mod 2). The nearest-integer property holds for **every** bit choice. A bit-difference tail equals −*e*<sub>*j*</sub>/3 + Σ 2·3<sup>*j*−*i*−1</sup>*e*<sub>*i*</sub>, which lies in [−1/3, 1/3]. For *j* inside the matched prefix *J*<sub>0</sub>, |tail| ≤ ½(1 − 3<sup>−(*J*<sub>0</sub>−*j*)</sup>) + ⅓·3<sup>−(*J*<sub>0</sub>−*j*)</sup> < ½. That one-line bound belongs in the text, because it is what makes "matching a finite initial segment of φ's balanced expansion" correct at the junction. Infinitely many bit changes are needed only for the separate claim that the **ordinary** trits are eventually 2*e*<sub>*j*</sub>: they rule out an eventually-all-1 bit tail, which would give a terminating ternary representation.
* **Scope.** The statement is correctly limited. It excludes only arguments that use 2-adic projections of the formal carry at depth *o*(log *N*). It says nothing at depth ≍ log *N* or under joint integer size control. The claim *x* ≠ φ follows from the main theorem, and *x*² − *x* − 1 ≠ 0 because *x* > 0.

## 5. Shifted version (as briefed; this is `B/State-cost.md` §2)

**Setting.** *Y*(1/*b*) = *Mb*<sup>−*K*</sup>√*D*, with *p* ∤ *b*, *v*<sub>*p*</sub>(*D*) = 1, *a* = *v*<sub>*p*</sub>(*M*), |*Y*<sub>*j*</sub>| ≤ *B*, and *s* nonzero coefficients through *N*.

* **Carry cost.** *U* = (*Y*² − *M*²*Dz*<sup>2*K*</sup>)/(1−*bz*) is integral, since *Y*² − *M*²*Dz*<sup>2*K*</sup> vanishes at 1/*b*. For *n* ≥ 2*K* the tail formula does not see the monomial *z*<sup>2*K*</sup>, so the column bound gives |*U*<sub>*n*</sub>| ≤ *B*²(*s*/(*b*−1) + *b*/(*b*−1)²). Telescoping from 2*K*+1 to *N* and counting the first 2*K* positions trivially gives *u* ≤ 2*K* + *C*<sub>*b*</sub>*B*²(*s*+1)². This is correct, and the shift is genuinely necessary: *U*<sub>*n*</sub> for *n* < 2*K* is of size about *M*²*Db*<sup>*n*−2*K*</sup>.
* **Descent with a monomial constant.** After rescaling, *A*² = *Cz*<sup>2*K*</sup> + *d*<sub>0</sub>*V* with *C* = *DM*²*b*<sup>−2*K*</sup> and *v*<sub>*p*</sub>(*C*) = 2*a*+1. Every step of §1 and §3 uses only *p* | *C* (Frobenius step) and *p*² | *C* (division), so the monomial factor *z*<sup>2*K*</sup> passes through unchanged. supp *A* never grows. Using C(*s*+*p*−3, *p*−2) ≤ *s*<sup>*p*−2</sup> (valid for *s* ≥ 1, and for *s* = 0 when *p* ≥ 3; *p* = 2 needs the convention *s*⁰ = 1), each step multiplies the count by at most 1 + *s*<sup>*p*−1</sup>/*p*.
* **Final cover.** At modulus *p*², *Cz*<sup>2*K*</sup>/*d*<sub>0</sub> is nonzero exactly from 2*K* on. Hence ⌊(*N*+1)/*p*<sup>*a*+1</sup>⌋ − 2*K* ≤ (1 + *s*<sup>*p*−1</sup>/*p*)<sup>*a*+1</sup>*u*. Iterated floors equal a single floor, and *N*+1 < *p*<sup>*a*+1</sup>(⌊(*N*+1)/*p*<sup>*a*+1</sup>⌋ + 1). This gives exactly *N*+1 < *p*<sup>*a*+1</sup>(2*K*+1) + (*p*+*s*<sup>*p*−1</sup>)<sup>*a*+1</sup>*u*. **Verified**, and the inequality is strict.
* **N1 (bookkeeping, not an error).** In this bound *u* still contains the term 2*K*, so (*p*+*s*<sup>*p*−1</sup>)<sup>*a*+1</sup>·2*K* is present. It cannot be dropped with this method. The early support of *V* feeds the Frobenius count at later positions, and that count is then multiplied by *s*. `State-cost.md` §3 absorbs it correctly into (*K*+1)²(*s*+1)<sup>*D*<sub>1</sub></sup>, using *p* + *s*<sup>*p*−1</sup> ≤ (*p*+1)(*s*+1)<sup>*p*−1</sup>. Any later restatement should keep it.
* **Application inputs.** I checked the potential *e*<sub>*j*</sub> = *d*<sub>*j*</sub> + *v*(*t*<sub>*j*</sub>) − *bv*(*t*<sub>*j*−1</sub>). It vanishes on correct steps, satisfies |*e*<sub>*j*</sub>| ≤ *b*, and telescopes to *x* = *x*<sub>0</sub> + *v*(*t*<sub>0</sub>) + Σ *e*<sub>*j*</sub>*b*<sup>−*j*</sup>. The other inputs:
  * *M* = *b*<sup>*S*</sup>·lcm(*b*<sup>ℓ</sup>−1) clears every *v*(*t*), because the preperiod is ≤ *S*.
  * *M* ≤ *b*<sup>2*S*</sup> and *v*<sub>*p*</sub>(*M*) = max *v*<sub>*p*</sub>(*b*<sup>ℓ</sup>−1) = *a*.
  * *K* = 2*S* + *C*<sub>0</sub>.
  * *B* = (*K*+1)(*b*−1) = *O*(*S*).
  * *s* ≤ (*K*+1)(*E*+1) = *O*(*S*(*E*+1)). Only steps *j* ≤ *i* ≤ *N* reach position *i*.
  * *a* = *O*<sub>*b*,*p*</sub>(log(*S*+1)) by LTE.
* **Taking roots.** Using (*a*+1)/*D*<sub>1</sub> ≤ 1 and 2/*D*<sub>1</sub> ≤ 1 gives *E*+1 ≥ *C*(*N*+1)<sup>1/*d*</sup>/(*S*+1)² with a constant independent of the machine. The growing-state corollary is correct: *d* = *o*(√log *N*) gives log(*E*+1) = ω(√log *N*).
* **Worked cases.** For φ in base 3: ord<sub>5</sub>3 = 4, so *S* ≤ 3 gives *a* = 0 and exponent 1/6, and *S* ≥ 4 gives *d* ≤ 10 + 4⌊log<sub>5</sub>(*S*/4)⌋. For √2 in base 3: *v*<sub>2</sub>(2) = 1, *v*<sub>2</sub>(8) = 3 and *v*<sub>2</sub>(26) = 1, giving 1/4 for a constant guess or repeat-last, and 1/6 for *S* ≤ 3. All verified.

## 6. Exact replay

I wrote a throwaway script, not archived. It computes, with exact integers, the balanced-ternary series of *k*φ for *k* = 1, 5, 25 through *N* = 400. These have *a* = 0, 1, 2 and moduli 5², 5⁴, 5⁶. At every stage of the descent the script asserted:

* *A*² ≡ *D* + *dV*, exactly modulo the current power of 5;
* supp(*dH*) ⊆ supp(*A* mod 5);
* 25 | *V* − (2*A*−*dH*)*H* before each division.

All assertions passed. supp *A* was nonincreasing: 275 → 57 → 9 on prefixes 400 → 79 → 15 for *k* = 25. This is a finite certificate of the algebra only. It says nothing about the asymptotic bounds.

## Issues to resolve before promotion

1. **R1.** Replace the "Hence … nearest-integer" sentence with the bit-tail bound of §4, including the junction inequality.
2. **Index nit.** In the signed-sum paragraph, a correction *w*<sub>*j*</sub> ≠ 0 corresponds to ‖3<sup>*j*−1</sup>*y*‖ > 1/6.
3. **N1.** Keep the 2*K* inside *u* explicit in every restatement of the shifted bound.
4. **L1 (literature, required before any novelty wording).** For **nonnegative** digits, lower bounds on nonzero digits of algebraic irrationals are classical: Bailey–Borwein–Crandall–Pomerance (2004) in base 2, and Adamczewski–Faverjon (2012) in general bases. Their exponent for quadratics is better than 1/6. Kaneko has results on digit changes of algebraic numbers. The new content here appears to be **signed** bounded coefficients, digit changes and finite-state error counts obtained through the ramified-prime carry. That must be checked against those papers, and against Adamczewski–Bugeaud on automatic and finite-state complexity, before claiming anything. I have not verified the exact statements or exponents of these references, so they are leads only.
5. **Evidence labels.** The correct labels are "Paper proof" with internal AI review. There is no human review, and nothing changes a benchmark status: these are quantitative nonpredictability and sparsity bounds, not normality statements.
