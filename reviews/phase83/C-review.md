# Phase 83 C · Independent adversarial review of the real-closure package

**Overall verdict: ACCEPT WITH MINOR REVISIONS, except C5, which needs a REVISE for one corollary.** The main theorem for *R*(ω) and *R*₁(ω) stands on LS-30 and LS-31 alone. Its proof combines the coordinate reduction, the separable primitive polynomial, the countable atlas with its *C*² cutoff and the first-order resultant step. I found no faulty step in that chain, and it never uses Package B. The **earliest faulty step** is [Corollary 4.2(2)](../../notes/phase83/RealClosure/README.md#41-the-main-theorems-for-r-r_1-and-r_mathrmalg) (README line 181). It claims that, inside *R*<sub>alg</sub>(ω), absolute normality is *equivalent* to transcendence. Since √2 ∈ *R*<sub>alg</sub>(ω), that sentence would say √2 is not absolutely normal. This contradicts the note's own §1.3 and the Open status of `BC-01`. The rest of the corrections concern tables and wording. C8(c) is correctly labelled `Conditional` and must stay so.

Reviewed commit `d21a67b30c41471789cab9c5cee438e984c77f27`, tree `9d769c925175983d0cba558eb8cbffb1b9e2f93c`. I checked both with `git rev-parse HEAD 'HEAD^{tree}'` before editing. The package subtree `notes/phase83/RealClosure/` is unchanged since the builder commit `fa56b26f` (`git diff --stat fa56b26f HEAD` is empty). Line numbers below refer to the README at the reviewed commit.

This is an AI adversarial review, written by one reviewer with no child agents. I read [AGENTS.md](../../AGENTS.md), [dispatch §C and §Independent review](../../docs/phase83-dispatch.md#c--real-closed-extensions), [packet §C](../../docs/phase83-fields.md#c--real-closed-extensions), the [package README](../../notes/phase83/RealClosure/README.md), [checker](../../notes/phase83/RealClosure/checker.py), [inputs](../../notes/phase83/RealClosure/inputs.json) and [expected output](../../notes/phase83/RealClosure/expected_output.txt). I also read [LS-30](../../notes/phase82/Independence/README.md) §§1, 5–7 and [LS-31](../../notes/phase82/Nonlinear/README.md) §§1–7. I did not read the Package B note. I read only the verdict table and the "Pinned scope for Package C" section of the [B review](B-review.md), and only after finishing C1–C7, so that I could place C8(c). I did not reopen the external sources (Zhao, Theorem 9.2.8; Kuipers–Niederreiter, Theorem 6.2; Lindemann–Weierstrass). C cites them at the same locators that the Phase 82 reviews verified. **Cross-model review is not independent human peer review.** No benchmark status changes. Nothing here bears on the normality of √2 (`BC-01`), ln 2 (`BC-10`) or any element of the ground field.

## Verdicts

| Claim | Verdict | Decisive check | Correction |
|---|---|---|---|
| **C1** countable *F*, real closure, √2 | ACCEPT | Every relative real algebraic closure *L* of a real field is real-closed, because *L*(*i*) is algebraically closed. Countability needs no relation among the roster. | — |
| **C2** reduction and separable Φ | ACCEPT | Proposition 2.1 never uses an ambient polynomial. It projects to independent coordinates *t* = *X*<sub>*J*</sub> first and then takes the minimal polynomial of α over *F*(*t*). Both hostile cases pass. | — |
| **C3** countable atlas and *C*² cutoff | ACCEPT WITH MINOR REVISIONS | The atlas index set is fixed before the draw. χ ≡ 1 on *B*<sub>in</sub> and χ ≡ 0 off *B*<sub>out</sub>. ψ is globally *C*² with compact support, so *G* and *T* are finite on every completion. | Two wording fixes (line 127; label of checker E) |
| **C4** first-order resultant step | ACCEPT | Φ ∤ ∂<sub>*T*<sub>*j*</sub></sub>Φ, by comparing *T*<sub>*j*</sub>-degrees. The resultant is taken with the actual *Y*-degrees, so it is nonzero. Bézout plus independence of *t* gives ∂<sub>*T*<sub>*j*</sub></sub>Φ(*t*, α) ≠ 0. | — |
| **C5** main theorem, joint law, *R*<sub>alg</sub> | **REVISE** (one corollary) | Theorem 4.1(1)–(3) and Corollary 4.2(1) are correct. Corollary 4.2(2) wrongly claims "absolute normality ⇒ transcendence" and an unproved base-independence. | Replace Corollary 4.2(2) by the version in §C5 below |
| **C6** dimension 0 vs closure ℝ | ACCEPT | The tail bound and the interpolation of scales are exact. The cover by countably many compact Lipschitz pieces holds for every outcome. Packing dimension follows from modified box dimension. | — |
| **C7** worked examples and controls | ACCEPT WITH MINOR REVISIONS | Every verdict in the table holds. Two resultant entries are wrong: the quotient's *R*<sub>*Y*</sub> is *T*₂, and the quintic's *R*<sub>*T*₁</sub> is −1. | Fix lines 214, 217; state the convention |
| **C8** (exp, ln) stretch | ACCEPT WITH MINOR REVISIONS | Parts (a), (b) and (d) are unconditional. Part (c) is correctly `Conditional`. Constants that exp and ln return are absorbed into *F*<sub>exp,log</sub> before the draw. | Narrow the table wording of (a); spell out the hypothesis needed for (c) |

**Independence from Package B.** **Confirmed for C1–C7.** The only analytic inputs are LS-30 Theorems 5.1 and 6.1 (algebraic independence on Ω<sub>*A*</sub>) and LS-31 §§1–5 (the regular-point test for a countable family of globally *C*² test functions). LS-31 §6.1 already uses that test for the *C*² regularised quotient *f*<sub>ρ</sub>, and its text states that "Sections 2–5 use only these bounds and the countability of the test family". C needs no higher-order descent. It never cites the Package B note. C8(c) is the only place where B enters, and there it is labelled as a hypothesis.

## C1 · Countable ground field and real closure

* **Proposition 1.1.** *F*₀ = ℚ(*S*₀) is the image of a countable index set, so any relation among the roster only identifies points of that set. Each nonzero polynomial over *F*₀ has finitely many real roots. Both steps are correct. They match the LS-30 §1 remark that "no independence of the benchmarks is assumed or needed". ℓ ∈ *S*₀ by hypothesis.
* **Theorem 1.2.** Parts (1)–(3) are the tower law and the intermediate value theorem. In part (4), algebraic closure of *L*(*i*) goes as follows. Take ζ = *u* + *iv* algebraic over *L*(*i*). Then ζ + ζ̄ and ζζ̄ are real and algebraic over *L*, so they lie in *L*. Hence *u* ∈ *L* and *v*² ∈ *L* with *v*² ≥ 0, and *v* = ±√(*v*²) ∈ *L* by part (2). The argument relies only on the algebraic closedness of ℂ. Correct.
* **Corollary 1.3 and `BC-01`.** Every real-closed *K* ⊆ ℝ contains ℝ<sub>alg</sub>, so √2 ∈ *F*. Theorem 4.1 claims normality only on *R*₁(ω) ∖ *F*. That is correct. The remark that √2 + *z* and √2·*z* are normal for *z* ∈ 𝒫<sub>ω</sub> is also correct, and it says nothing about √2 itself.

## C2 · Coordinate reduction and the separable primitive polynomial

* **Projection.** I rederived the identity at line 88 from *X* = ℓ*v*₀ + Σ(*v*<sub>*i*</sub> − *v*₀)*W*<sub>*i*</sub>. It needs Σ*W*<sub>*i*</sub> = ℓ, absolute convergence and ℓ ∈ *F*, and it matches LS-30 §5.1 exactly. Rank 0 gives *X* ∈ *F*<sup>*d*</sup>, so then α ∈ *F*. LS-30 Theorem 5.1(1) holds for patterns chosen after the outcome, on one event over *F*′ = *F*(ℓ) = *F*. The hypotheses (nondecreasing widths, *w*<sub>*r*</sub> → ∞, *w*<sub>*r*</sub>² = *o*(3<sup>*r*</sup>)) hold under (S), since there *w* = *O*(*r*).
* **Gauss and specialization.** Evaluation at *t* is an isomorphism *F*(*T*) ≅ *F*(*t*). So Φ = *c*<sub>*D*</sub>·(pulled-back minimal polynomial) is irreducible in *F*(*T*)[*Y*]. After clearing the content it is primitive, hence irreducible in *F*[*T*, *Y*]. Independence gives *c*<sub>*D*</sub>(*t*) ≠ 0. ∂<sub>*Y*</sub>Φ(*t*, ·) = *c*<sub>*D*</sub>(*t*)·*m*′ is nonzero of degree *D* − 1, so ∂<sub>*Y*</sub>Φ(*t*, α) ≠ 0. Correct.
* **Hostile multiple root (*Y*² − *T*₁)² = 0.** The construction never sees this polynomial, because it starts from the minimal polynomial *Y*² − *T*₁. Checker C.6–C.8 confirm that both resultants of the square vanish identically. Pass.
* **Hostile fold (*T*₁ − *T*₂)*Y*³ + *T*₁*Y* − 1.** It is irreducible over ℚ, and its *Y*-content is gcd(*T*₁ − *T*₂, *T*₁, −1) = 1. My resultants are:

  ```text
  Res_Y(Φ, ∂_Y Φ)  = (T1 - T2)^2 (4 T1^3 + 27 T1 - 27 T2)
  Res_Y(Φ, ∂_T1 Φ) = T2^2 + 1
  Res_Y(Φ, ∂_T2 Φ) = -1
  ```

  On Ω<sub>*A*</sub> the realized pair has *t*₁ ≠ *t*₂ and avoids the discriminant cubic, so *c*₃(*t*) = *t*₁ − *t*₂ ≠ 0 and ∂<sub>*Y*</sub>Φ(*t*, α) ≠ 0. Both tangent partials are nonzero at every real root (∂<sub>*T*₂</sub>Φ = −α³ ≠ 0 because Φ(*t*, 0) = −1). Prefix-path sums lie in [2/3, ℓ), and the set 𝒫<sub>ω</sub> is perfect, so realized pairs come arbitrarily close to the fold. Two branches behave differently there:

  * **Bounded branch** (*Y* ≈ 1/*T*₁). Admissible charts can *straddle* the fold. Take centre (69/100, 69/100), *r*<sub>in</sub> = 1/1000, *r*<sub>out</sub> = 2/1000 and [*q*₁, *q*₂] = [7/5, 3/2]. Exact interval arithmetic gives Φ(·, *q*₁) ∈ [−0.0547, −0.0133], Φ(·, *q*₂) ∈ [0.0102, 0.0598] and ∂<sub>*Y*</sub>Φ ∈ [0.646, 0.734] on *B*<sub>dom</sub>. *B*<sub>dom</sub> contains part of the line *T*₁ = *T*₂.
  * **Escaping branches** (|*Y*| ≈ (*T*₁/|*T*₁ − *T*₂|)<sup>1/2</sup> when *T*₂ > *T*₁). They admit only charts that stay off the fold. At such a root ∂<sub>*Y*</sub>Φ is about −2*t*₁ ≠ 0, so Lemma 2.3(4) still covers them. Their constants *G* and *T* blow up near the fold. LS-31 needs no uniformity in the chart, so this is harmless.

  In every chart, ψ is globally *C*² because the cutoff vanishes off *B*<sub>out</sub>. Pass.
* **Hostile slice trap.** Consider Ψ = (*Y* − *X*₁)² + (*X*₁ + *X*₂ − ℓ). It is irreducible over ℚ(ℓ)[*X*₁, *X*₂, *Y*]. On the exhaustive slice *X*₂ = ℓ − *X*₁ it becomes (*Y* − *X*₁)², which has a double root. A proof that checked separability of an *ambient* polynomial would fail here. C's Proposition 2.1 reduces first: *F*(*X*) = *F*(*X*₁), and then it takes the minimal polynomial of α over *F*(*t*). That polynomial is *Y* − *T*₁, which is separable. Pass. *Optional:* add this example to §2.1, next to the repeated-root test.

## C3 · Countable atlas and global *C*² localization

* **Countability before the draw.** 𝒞<sub>adm</sub> is a subset of a countable set. Each admissibility condition is a deterministic real inequality about (*k*, Φ, *a*, *r*<sub>in</sub>, *r*<sub>out</sub>, *q*₁, *q*₂) over the fixed field *F*. No branch parameter is chosen after the outcome. Pass.
* **Collar and cutoff.** *r*<sub>dom</sub> = 2*r*<sub>out</sub> − *r*<sub>in</sub> > *r*<sub>out</sub>, so *B*<sub>out</sub> ⊂ int *B*<sub>dom</sub>. For |*x*<sub>*j*</sub> − *a*<sub>*j*</sub>| ≤ *r*<sub>in</sub> both arguments of σ are ≤ 0, so χ<sub>*j*</sub> = 1. For |*x*<sub>*j*</sub> − *a*<sub>*j*</sub>| ≥ *r*<sub>out</sub> one argument is ≥ 1, so χ<sub>*j*</sub> = 0. The two definitions of ψ agree on the open overlap int *B*<sub>dom</sub> ∖ *B*<sub>out</sub>, where χ ≡ 0. Also σ‴(0⁺) = −60 ≠ 0, so ψ is exactly *C*², which is what LS-31 uses. Pass.
* **Off-domain completions.** Every partial sum, completion and joining segment lies in [−*H*ℓ, *H*ℓ]<sup>*k*</sup> (LS-31 §2). ψ is defined and *C*² on all of ℝ<sup>*k*</sup>, so the finite conditional average *A*<sub>*n*</sub> of LS-31 §4 is defined on every completion. This includes negative completions, where √*x* would not be real (checker F.4 checks one such point). The union bound of LS-31 §5 uses the actual *Z*<sub>*n*</sub> for every restriction and never conditions on *t* ∈ *B*<sub>in</sub> or on the gradient gate. Pass.
* **Coverage, Lemma 2.3(4).** I rechecked the constants. With *r*<sub>in</sub> = ε<sub>ℚ</sub> and *r*<sub>out</sub> = 3ε<sub>ℚ</sub>/2 we get *r*<sub>dom</sub> = 2ε<sub>ℚ</sub>. Then ‖*x* − *t*‖<sub>∞</sub> < 2ε′<sub>*x*</sub>/3 + ε′<sub>*x*</sub>/4 = 11ε′<sub>*x*</sub>/12 on *B*<sub>dom</sub>, and ‖*t* − *a*‖<sub>∞</sub> < *r*<sub>in</sub>. Correct.
* **Minor 1 (line 127).** "**Zero polynomial property was used in §2.**" reads as if the zero-polynomial property *was* used. The intended statement is "No polynomial property is used in §2", as in LS-31 §6.1. Reword.
* **Minor 2 (checker E).** Each E line prints `delta=` the minimum of ∂<sub>*Y*</sub>Φ over *B*<sub>out</sub> × [*q*₁, *q*₂] (`delta_out`, checker line 808). Definition 2.2 defines δ<sub>𝔠</sub> over *B*<sub>dom</sub>. For the quotient chart, the printed 67/100 is the minimum of *T*₂ on *B*<sub>out</sub>, while the minimum on *B*<sub>dom</sub> is 66/100. The admissibility test itself uses *B*<sub>dom</sub> (`dy_iv_dom`, lines 787 and 797), so the certificate is valid. Rename the printed field `delta_out` or describe it in §7.1. *Optional:* the global (*G*, *T*) bounds of ψ include derivatives of χ, which are of order 1/(*r*<sub>out</sub> − *r*<sub>in</sub>) and 1/(*r*<sub>out</sub> − *r*<sub>in</sub>)². LS-31 only needs them to be finite. The certified majorants of checker E are for *g* on *B*<sub>out</sub>, not for ψ. Say so in Lemma 2.3(3).

## C4 · First-order resultant elimination

I rebuilt each step and checked it.

1. **Active variable.** If Φ ∈ *F*[*Y*], then α ∈ *F*. So some *j* has *M* = deg<sub>*T*<sub>*j*</sub></sub>Φ ≥ 1, and in characteristic 0, *G* := ∂<sub>*T*<sub>*j*</sub></sub>Φ ≠ 0 with deg<sub>*T*<sub>*j*</sub></sub>*G* = *M* − 1.
2. **No divisibility in *A*[*Y*].** *A*[*Y*] = *F*[*T*, *Y*] is a domain and deg<sub>*T*<sub>*j*</sub></sub> is additive there. So *G* = Φ*Q* would force deg<sub>*T*<sub>*j*</sub></sub>*G* ≥ *M*, a contradiction. The *Y*-degree of *G* plays no role. It may equal *D* (as for *T*₂*Y* − *T*₁ with *G* = *Y*) or be smaller. Correct.
3. **No divisibility in *K*[*Y*].** Suppose *G* = Φ·(*a*/*b*)*Q*₀ with *Q*₀ primitive. Gauss gives *b*·cont(*G*) = *a*·cont(Φ*Q*₀) = *a*, so *b* is a unit. Correct.
4. **gcd 1.** Φ is irreducible in the principal ideal domain *K*[*Y*] and does not divide *G*, so gcd(Φ, *G*) = 1.
5. **Resultant nonzero.** The Sylvester resultant is formed with the actual degrees *D* = deg<sub>*Y*</sub>Φ and *E* = deg<sub>*Y*</sub>*G*, whose leading coefficients are nonzero in *K*. For such polynomials, Res ≠ 0 exactly when there is no common factor of positive degree. If *E* = 0, then Res = *b*₀<sup>*D*</sup> ≠ 0. So the concern about *G* having smaller *Y*-degree does not arise. The adjugate of the Sylvester matrix gives *U*, *V* ∈ *A*[*Y*] with *U*Φ + *VG* = *R*<sub>*j*</sub>(*T*) ∈ *A* ∖ {0}. This identity holds as polynomials. Evaluation at (*t*, α) needs no condition on the leading coefficient of *G* at *t*.
6. **Evaluation.** *V*(*t*, α)*G*(*t*, α) = *R*<sub>*j*</sub>(*t*) ≠ 0, by independence of *t* over *F*. Dividing by ∂<sub>*Y*</sub>Φ(*t*, α) ≠ 0 and using the chart of Lemma 2.3(4) for the same Φ gives ∂<sub>*j*</sub>*g*(*t*) ≠ 0. The differences ṽ<sub>*i*</sub> − ṽ₀ span ℝ<sup>*k*</sup>, so some actual label passes the LS-31 gate (1) with a rational threshold.

The step is correct. The same conclusion has a one-line equivalent proof. If *G*(*t*, α) = 0, then the minimal polynomial *c*<sub>*D*</sub>(*t*)<sup>−1</sup>Φ(*t*, ·) divides *G*(*t*, ·) in *F*(*t*)[*Y*]. Pulling back along the isomorphism *F*(*T*) ≅ *F*(*t*) gives Φ | *G* in *K*[*Y*], which is excluded. The checker's D.1–D.12 only test nonvanishing, and D.9 checks one Bézout identity exactly. I recomputed D.9 by hand: −(*T*₂*Y* − *T*₁) + *T*₂·*Y* = *T*₁.

## C5 · Main theorem, joint law and *R*<sub>alg</sub>

* **Theorem 4.1(1).** The transcendence degree is continuum. 𝒫<sub>ω</sub> has the cardinality of the continuum and is injective in the path (LS-30 Theorem 6.1(2)). Every finite subset of it is independent over *F*. Correct.
* **Theorem 4.1(2).** The chain Proposition 2.1 → Lemma 2.3(4) → Theorem 3.1(2) → Proposition 2.4 holds on Ω<sub>*C*</sub> = Ω<sub>*A*</sub> ∩ Ω<sub>𝒢alg</sub>. Both events are for the same LS-29 law and schedule (S), and both are complements of countable unions of null sets indexed by data fixed in advance. The intersection is taken before columns are chosen. Correct.
* **Theorem 4.1(3).** The multidimensional Weyl criterion reduces to the subgroup Λ<sub>α</sub> = {*h* : *h*·α ∈ *F*}. Λ<sub>α</sub> is closed under nonzero integer multiples, so "all characters in Λ<sub>α</sub> average to zero" is equivalent to "each *h*·α with *h* ∈ Λ<sub>α</sub> ∖ {0} is normal in base *b*". Correct. It agrees with LS-31 §6, item 4, for the pair (*z*, ℓ − *z*).
* **Corollary 4.2(1).** Take α ∈ *R*<sub>alg</sub>(ω) ∖ ℝ<sub>alg</sub>. Write Φ₀ = Σ*q*<sub>ν</sub>(*Y*)*T*<sup>ν</sup> over ℝ<sub>alg</sub>, with some *q*<sub>ν*</sub> ≠ 0 for ν* ≠ 0. Since α is transcendental over ℚ, *q*<sub>ν*</sub>(α) ≠ 0. So Φ₀(*T*, α) is a nonzero polynomial over ℝ<sub>alg</sub>(α) that vanishes at *t*. If α were in *F*<sub>ℓ</sub>, this would contradict independence over *F*<sub>ℓ</sub>. Hence *R*<sub>alg</sub>(ω) ∩ *F*<sub>ℓ</sub> = ℝ<sub>alg</sub>. ℓ is transcendental by Hermite–Lindemann, since e<sup>ℓ</sup> = 2, so ℓ, √ℓ ∉ *R*<sub>alg</sub>(ω). Correct.
* **Corollary 4.2(2) — earliest faulty step (line 181).** It states that within *R*<sub>alg</sub>(ω), "transcendence over ℚ, non-membership in ℝ<sub>alg</sub>, and absolute normality … are **equivalent**". Only one implication is proved: transcendental ⇒ *y* + α absolutely normal. The converse would mean no element of ℝ<sub>alg</sub> ⊆ *R*<sub>alg</sub>(ω) is absolutely normal, which in particular asserts that √2 is not absolutely normal. That is open (`BC-01`) and conjecturally false. The tuple clause, "jointly normal in any one base ⟺ in all bases ⟺ ℚ-linearly independent modulo ℝ<sub>alg</sub> (unless …)", has the same defect. Its forward implications depend on base-*b* normality of fixed algebraic irrationals, and the "unless" clause cancels the claimed equivalence. **Required replacement**, which follows from Theorem 4.1(2)–(3) and Corollary 4.2(1) with Λ<sub>α</sub> = {*h* ∈ ℤ<sup>*m*</sup> : *h*·α ∈ ℝ<sub>alg</sub>}:
  1. For α ∈ *R*<sub>alg</sub>(ω): α ∉ ℝ<sub>alg</sub> ⟺ α is transcendental. Either condition implies that *y* + α is absolutely normal for every *y* ∈ *C*₀. No converse is claimed.
  2. If Λ<sub>α</sub> = {0}, the tuple is jointly normal in every base.
  3. If some nonzero *h* has *h*·α ∈ ℚ, the tuple is jointly normal in no base.
  4. Otherwise, joint normality in base *b* is equivalent to base-*b* normality of every *h*·α with *h* ∈ Λ<sub>α</sub> ∖ {0}. These are algebraic irrationals, so this case is **Open**.
* **Remark at line 184, minor.** The claim that "ℝ<sub>comp</sub> is real-closed" is a standard fact (roots of polynomials with computable coefficients are computable). Label it as `External input`, or give the two-line argument. The conclusion holds only on the event built for *F* = ℝ<sub>comp</sub>. The text says this, and it is fine.

C5 as tabulated (line 20) is correct, including (iv). The REVISE concerns the body of Corollary 4.2(2) only, and it needs to be fixed before any citation of C5.

## C6 · Dimension zero versus topological closure

* **Labels below 3*N*.** For nondecreasing widths, every slot *m* < 3<sup>*r*+1</sup> carries a label < *w*<sub>*r*</sub> for every outcome (LS-30 §1). The truncated sum therefore takes at most (2*H* + 1)<sup>*w*<sub>*r*</sub></sup> values.
* **Tail bound.** Σ<sub>*m*≥3*N*, odd</sub>*a*<sub>*m*</sub> ≤ (9/8)*a*<sub>3*N*</sub> = 3/(4*N*·3<sup>3*N*</sup>), and ln(1/τ<sub>*r*−1</sub>) = 3<sup>*r*</sup>ln 3 + (*r* − 1)ln 3 − ln(3*H*/4). These are exact. The ratio tends to 0 when *w*<sub>*r*</sub> = *o*(3<sup>*r*</sup>), which holds under (S) and under (S′) (where *K* = *o*(*r*)).
* **Cover.** The cover in step 3 uses the minimal polynomial of α over the realized field *E*, made polynomial by clearing denominators. It needs no independence, so the dimension statement is deterministic. Box dimension 0 of each compact Lipschitz piece gives 𝓗<sup>*s*</sup> = 0. A countable cover by compact sets of upper box dimension 0 gives packing dimension 0 (modified box dimension).
* **Closure.** ℚ is dense and box dimension is invariant under closure. Correct.

## C7 · Worked examples and hostile controls

All membership, normality and joint-normality verdicts in the §4.3 table hold. I checked the following myself:

* **Galois group S₅.** The discriminant 3125*T*₁⁴ + 256 has four simple roots, and *T*₁ = ∞ is totally ramified. A transitive group generated by transpositions is S₅. The geometric group is normal in Gal<sub>*F*(*T*₁)</sub>.
* **Radical extensions.** *F*(𝒫<sub>ω</sub>) is purely transcendental over *F*(*z*), so it preserves the group, and α₅(*z*) lies in no radical extension.
* **Specializations at *T*₁ = 3 and *T*₁ = 1.** Mod 2 the polynomial factors as (*Y*² + *Y* + 1)(*Y*³ + *Y*² + 1). Mod 7 it is irreducible. The discriminant at 3 is 253381, which is prime to 2 and 7. At *T*₁ = 1 the polynomial *Y*⁵ + *Y* − 1 = (*Y*² − *Y* + 1)(*Y*³ + *Y*² − 1).
* **Joint controls.** The ranks in G.1–G.4 are correct.

**Minor (lines 214 and 217).** Under the Sylvester convention used elsewhere in the table (for example *R*<sub>*Y*</sub> = −4*T*₁ for *Y*² − *T*₁, which is the resultant and not the discriminant 4*T*₁), two entries are wrong. I recomputed them with an independent CAS:

```text
T2 Y - T1:   Res_Y(Φ, ∂_Y Φ) = T2   (table: 1)
Y^5 + Y - T1: Res_Y(Φ, ∂_T1 Φ) = (-1)^5 = -1   (table: 1)
```

The discriminant of *T*₂*Y* − *T*₁ is 1, so the table seems to mix the two conventions. Fix both entries and state the convention. No verdict depends on them, and the checker (D.1–D.6) tests only nonvanishing.

## C8 · The (exp, ln) stretch

* **(a) Unconditional.** For *F* of finite transcendence degree *m*, the numbers √*p*₁, …, √*p*<sub>*m*+1</sub> are ℚ-linearly independent algebraic numbers. Lindemann–Weierstrass then makes the values e<sup>√*p*<sub>*j*</sub></sup> algebraically independent, so some e<sup>*c*</sup> ∉ *F*. The roster field has *m* ≤ 51. *F*<sub>exp,log</sub> is a countable union of countable real-closed fields and is closed under exp and ln. Correct.

  **Minor.** The table (line 23) says "keeping *F* only real-closed fails". The body proves this only for finite transcendence degree; a real-closed *F* that is already exp-closed, such as *F*<sub>exp,log</sub>, does not fail. Narrow the table. At line 246, "no normality theorem … can hold without enlarging *F*" overstates the point. Such a theorem would decide the normality of a fixed constant e<sup>*c*</sup>, which is Open. So it cannot be *proved* by these methods without that input, but it is not shown to be false. Reword.

  The `BC-14` (e<sup>π</sup>) and `BC-15` (2<sup>√2</sup>) identifications at line 247 match the roster. They move those constants into the ground field and change no status.
* **(b) Unconditional.** 𝒜 is countable. Its implicit-root step is indexed by rational boxes and intervals. The dimension cover uses *C*¹ maps on compact rational boxes, which are Lipschitz, and it holds for every outcome. A function that is constant on the component *U*<sub>*t*</sub> takes its value at a rational point of *U*<sub>*t*</sub>, and real-closedness puts that value in *F*<sub>exp,log</sub>. Correct.

  **Minor.** The representation α = *f*(*t*) in Proposition 5.2(1) is sketched "by induction". It also needs (i) padding by dummy coordinates, to combine earlier representations with different arities, and (ii) for line 263, pulling back through the affine map *L*. Under that pullback a rational box in *X*-space becomes a polytope, so a fresh rational box around *t* must be chosen by the argument of Lemma 2.3(4). Both are routine and should be written out.
* **(c) Conditional.** Correctly labelled `Conditional`, and correctly located. A critical-point relation involving exp is not a polynomial over *F*<sub>exp,log</sub>, so the resultant step and LS-30 cannot remove it without a Schanuel-type input. **Required precision.** Line 265 should state the exact hypothesis it imports, for example as "(H<sub>B</sub>)": one probability-one event under (S), simultaneously for a countable list of real-analytic functions on open sets fixed before the draw, for every post-selected bounded integer pattern of full rank, and for every function that is nonconstant on the connected component of its domain containing the realized point, such that *y* + *f*(*t*) is absolutely normal uniformly in *y* ∈ *C*₀. It should then say whether 𝒜, closed under derivatives, falls inside the dictionary of Package B's statement. The B review's "Pinned scope for Package C" points to a candidate. I did not verify that match, as the assignment required. Until the editor pins it, (c) stays `Conditional`.
* **(d)** For *c* = ℓ/*z* or γ = ℓ/ln *z* chosen after the draw, e<sup>*cz*</sup> = *z*<sup>γ</sup> = 2. Correct; *z* ∈ [2/3, ℓ) ⊂ (0, 1), so ln *z* < 0 and γ ≠ 0.

## Hail replay receipt

21 December 2026. `git archive HEAD notes/phase83/RealClosure` was streamed into a private `mktemp -d /tmp/p83_C_rev.XXXXXX` on Hail (`ssh -o BatchMode=yes hail`), removed by `trap … EXIT`. Afterwards `ls -d /tmp/p83_C_rev.*` found nothing. WSL was not used, and `~/wave3b-timing` was not touched. Environment: `Linux 7.0.0-43-generic x86_64`, `Python 3.14.4`.

```text
python3 -I -B    checker.py > plain.txt 2> plain.err   # exit 0, stderr 0 bytes
python3 -I -B -O checker.py > opt.txt   2> opt.err     # exit 0, stderr 0 bytes
cmp plain.txt expected_output.txt                      # exit 0
cmp opt.txt   expected_output.txt                      # exit 0
grep -c $'\r' plain.txt expected_output.txt            # 0 and 0 (LF only)
checks: 52  failures: 0
```

| File | SHA-256 on Hail |
|---|---|
| `checker.py` | `895b4da125204fdeb55f044b9b6f6647cc374ec2324da189218b0097e4583002` |
| `inputs.json` | `9f94f490f93790bd55dd0e4bc6afe84fba15ad9d2454458ba6736ed5909df27f` |
| `expected_output.txt` = `plain.txt` = `opt.txt` | `0b23ab6ea0e7875af7463587836ae5b81e820fd06dd6f603e090e1e066d42cef` |
| `.gitattributes` | `8ba28667d6f0ed607bbd0f20cb28014b8b1bb3bfc28a2dde5b2d583c4d7545a8` |

All four hashes match README §7.1. The replay certifies only the 52 finite predicates the checker evaluates. Interval checks hold on the stated boxes only. E.1 uses a fixed deterministic labeling (widths 2, 3, 4 on shells 1–3) and is not a sample from the law.

**Reviewer cross-checks, outside the certificate.** These are the resultants, factorizations, the fold-chart interval certificate and the slice trap quoted in §§C2 and C7. They were computed on the Windows host with an independent CAS (SymPy 1.14) and exact rationals, because Hail has no SymPy. They are not committed and are not a `Finite certificate`.

## Required corrections for the editor

1. **C5, required.** Replace Corollary 4.2(2) (line 181) by items 1–4 of §C5 above. Remove the claimed equivalence with absolute normality and the claimed independence of joint normality from the base.
2. **C7, minor.** Correct *R*<sub>*Y*</sub>(*T*₂*Y* − *T*₁) = *T*₂ and *R*<sub>*T*₁</sub>(*Y*⁵ + *Y* − *T*₁) = −1 (lines 214, 217), and state the resultant convention.
3. **C3, minor.** At line 127 write "No polynomial property is used". Make the label `delta` in checker E agree with Definition 2.2, or document it. Note that the checker's majorants are for *g* on *B*<sub>out</sub>, not for ψ.
4. **C8, minor.** Narrow the table entry (a) to ground fields of finite transcendence degree. Reword line 246 to "cannot be proved without deciding normality of e<sup>*c*</sup>". Write out the padding and re-boxing in Proposition 5.2(1). State (H<sub>B</sub>) explicitly in §5.4 and keep (c) `Conditional`.
5. **Optional.** Add the slice-trap example of §C2 and the fold chart of §C2 to the package's controls. Label the ℝ<sub>comp</sub> real-closedness as `External input`.

**Strongest valid version.** On one probability-one event Ω<sub>*C*</sub> under (S), *R*(ω) ⊆ *R*₁(ω) are real-closed fields of transcendence degree continuum over *F*. Every element outside *F* is transcendental, and its translates by *C*₀ are absolutely normal. Joint normality is classified by the subgroup {*h* : *h*·α ∈ *F*}. *R*<sub>alg</sub>(ω) ∩ *F*<sub>ℓ</sub> = ℝ<sub>alg</sub>. For every outcome the Hausdorff and packing dimensions are 0 and the closure is ℝ. These are all a `Paper proof` from LS-30 and LS-31 with no dependence on Package B. The (exp, ln) normality statement is `Conditional` on (H<sub>B</sub>). Nothing is claimed for √2, ln 2 or any element of *F* or *F*<sub>exp,log</sub>. All 50 benchmark statuses are unchanged.

*Cross-model review is not independent human peer review.*
