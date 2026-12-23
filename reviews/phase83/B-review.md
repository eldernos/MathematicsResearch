# Phase 83 · Adversarial review of Package B (analytic images)

**Overall verdict: ACCEPT WITH MINOR REVISIONS.** I found no faulty step in any proof in [the Package B note](../../notes/phase83/AnalyticImages/README.md). One illustrative sentence in §4 (lines 427–429) is false for its own example and should be rephrased or replaced by t₁t₂t₃. Every other claim is accepted as written, with optional clarifications below. All conclusions remain **Paper proof**. The finite checker reproduces byte for byte on Hail in plain and optimized modes.

Reviewed commit `d9a83be33412b710f4fdcb3e89d478a4610aea93`, tree `0d9b3c3f5c6cc19bebd150413ca7a929fba33b8b`, checked with `git rev-parse HEAD 'HEAD^{tree}'` before editing. This is an AI adversarial review of [dispatch B](../../docs/phase83-dispatch.md#b--analytic-normality) and [packet B](../../docs/phase83-fields.md#b--analytic-images-and-exceptional-derivatives). I read the builder's draft, so this review is **not blind**. I also read [LS-31](../../notes/phase82/Nonlinear/README.md) and the [Phase 82 B review](../phase82/B-review.md). I did not reopen the two external sources (Zhao, Theorem 9.2.8, and Kuipers–Niederreiter, Theorem 6.2); the Phase 82 B review verified both at the same locators. **Cross-model review is not independent human peer review.** No benchmark status changes.

| Claim (README locator) | Verdict | Decisive check |
| --- | --- | --- |
| One-coordinate headline (lines 3–20) | ACCEPT | Label 0 is the root prefix and contains slot 1, so every prefix-path sum *z* lies in [2/3, ℓ). Fixed thresholds work for exp, sin, log and √. |
| Experiment, schedule (S), shared event (lines 22–88) | ACCEPT | (S) exists, *w*² = *o*(*N*), blocks equal LS-30/31 blocks |
| Analytic theorem (lines 56–67) | ACCEPT | Follows from B1–B4 on a single countable intersection |
| Local branch listing and interface for C (lines 69–79) | ACCEPT | There are at most deg<sub>*t*</sub> *P* branches per box. *A* ∩ box is convex, hence connected. |
| B1 global *C*² regular test (§1) | ACCEPT | Every estimate uses only *G*, *T* on the convex box, and every completion lies in that box |
| B2 localization (§2) | ACCEPT | B1 is applied to the global function χ*f*. The box enters only through the identity χ*f* = *f* near the realized *X*. |
| B3 derivative dictionary (§3) | ACCEPT | All words in rational directions are listed before the draw. Integer bases chosen later are covered. |
| B4 critical-point descent (§4) | ACCEPT WITH MINOR REVISIONS | The argument is correct and noncircular. The t₁t₂ illustration is wrong. |
| B5 scope controls (§5) | ACCEPT | Each control violates exactly one hypothesis |
| B6 compositions, joint test, examples (§6) | ACCEPT | Domain bookkeeping, the character criterion and both tuples check out |
| B6 product nets, input and joint output shifts (§6) | ACCEPT | The log cost is (*j*+1)*H*<sub>*r*</sub>, and the parameter transfer is bounded on every completion |
| §7 identities and algebraic independence of *z*, *e*<sup>*z*</sup>, sin *z* | ACCEPT | An exponential polynomial with a nonzero coefficient cannot vanish on an interval |
| §8 evidence and finite certificate | ACCEPT | Hail replay identical. Finite scope stated. |

Earliest faulty step: **none in any proof**. The earliest inaccurate statement is the last sentence of §4.

## B1 · The global regular test

I rebuilt each step of LS-31 §§2–5 for a globally *C*² function *P* with gradient bound *G* and Hessian operator bound *T* on [−*H*ℓ, *H*ℓ]<sup>*d*</sup>. I asked at each step whether polynomial structure enters.

* **Box.** Since *a*<sub>*m*</sub> > 0 and the odd series sums to ℓ, every partial sum *X*<sub>*t*</sub> lies in the box for every labeling and bounded column sequence. So do *R*, *L*, *X*<sub>*u*<sub>*n*</sub></sub>, *X* and all joining segments, by convexity. This holds on every completion of every past, which is what the finite-average version of *A*<sub>*n*</sub> needs.
* **Taylor and frozen slope.** The gradient Lipschitz bound along *R* → *L* + *tD* gives |*E*<sub>*n*</sub>| ≤ *T*(‖*L*−*R*‖ + ‖*D*‖/2)‖*D*‖. Including even terms bounds the scalar tail after *t* by 3<sup>−*t*</sup>/(*t*+1); I verified this exactly for *t* < 40. The ranges (*N*−1, *l*<sub>*n*</sub>] and (*l*<sub>*n*</sub>, *u*<sub>*n*</sub>] are disjoint, so ‖*L*−*R*‖ + ‖*D*‖ ≤ 3*B*3<sup>−*N*</sup>/*N*. With 3<sup>*x*−*l*<sub>*n*</sub></sup> = *N*3<sup>θ</sup>9<sup>*K*</sup>, θ < 2 and *l*<sub>*n*</sub> ≥ *N*, this gives the three scaled bounds 9*B*9<sup>*K*</sup>, 27*TB*²3<sup>−*N*</sup>9<sup>*K*</sup>/*N* and 9*GB*3<sup>−*K*</sup>. The bound *K* ≤ *r*/4 gives 9<sup>*K*</sup> ≤ √*N*. The slope moves by at most 2*BT*‖*X*−*R*‖, so the frozen gap is at least η/2 from a shell *r*₀(*B*, *T*, η) on, uniformly in columns.
* **Cuts.** *B*<sub>*n*</sub> is even, so the slots *m* = *B*<sub>*n*</sub> − (2*i*+1) are odd. The *K* odd slots of (*l*<sub>*n*</sub>, *B*<sub>*n*</sub>] contain a full aligned block because 2*w* − 1 ≤ *K*. That block starts after *l*<sub>*n*</sub>, so it is fresh, and it ends by *B*<sub>*n*</sub> < *u*<sub>*n*</sub>. Also *Z*<sub>*n*</sub> is F<sub>*u*<sub>*n*</sub></sub>-measurable, since every slot ≤ *u*<sub>*n*</sub> lies in a block starting at or before *u*<sub>*n*</sub>. The removed starts cost *O*<sub>*b*</sub>(*r* + *K* + *w* + 1) in every prefix, since *s*₀ < *w*.
* **Real-frequency moving blocks.** I rederived the 1/*m* → 1/*x* error 108π|ξ|(*r*+2*K*+2)Σ9<sup>*i*</sup>/(*wN*). I also checked the dilation energy (9 + 2/δ)*K*. The Dirichlet step gives |*A*′|Δ = |*q*α − 2*a*| ≤ 2/*Q*, hence Δ(1+|*A*′|) ≤ (α+4)/√*N*, and *c* + *A*′*v*′ ≡ θ<sub>*n*</sub> modulo 2. The |*A*′| ≥ 2 case uses (log 3 − 1/2)|*A*′| ≥ 1. The stationary case uses *g*₀′ ≥ 1/9, giving the measure 18*K*<sup>−1/2</sup>. The sampling error is *O*(|ξ|*K*9<sup>*K*</sup>/√*N*), and the reset cost *K*²/√*N* is absorbed using |ξ| ≥ δ. Rounding the endpoints to a grid and Cauchy–Schwarz over at most (*J*+1)² intervals and 4*N*+1 starts give the displayed bound. Taking *J* = ⌈*K*<sup>1/8</sup>⌉ yields *NK*<sup>−1/8</sup>, and the first term is *O*(*r*/√*N*). **Compactness:** the supremum over δ ≤ |ξ| ≤ *D*<sub>*</sub> sits outside the sum. The frequency *h* *g*·(*v*<sub>*i*<sub>*</sub></sub> − *c*) is constant across the shell because *g* = ∇*P*(*R*) and the restriction are fixed there. Its range [|*h*|η/4, 2|*h*|*BG*] depends only on (*G*, *T*, *B*, η, *h*).
* **Exposure.** The multiplicity of the mode column is at least *w*/(2*H*+1)<sup>*d*</sup>. The exposed injections show that *S* is a uniform *s*-subset. I verified the second-moment identity
  E<sub>*S*</sub>|*s*<sup>−1</sup>Σ<sub>*S*</sub>*z*<sub>*m*</sub>|² = |μ|² + (*w*−*s*)(1−|μ|²)/(*s*(*w*−1))
  algebraically, and by exhaustive enumeration for 2 ≤ *w* ≤ 7 and all *s*. It needs *w* ≥ 2, which holds because *w* > max(*u*, *v*) with *u* ≠ *v*. The label *i*<sub>*</sub> differs from every copy of *c* because its projection is nonzero.
* **Concentration.** Since 8α > 4, we have *u*<sub>*n*</sub> ≤ *l*<sub>*n*+8*K*</sub>. Azuma with *c*<sub>*i*</sub> = 2 over at most *N*/*K* terms at level ε*N*/(8√2*K*) gives the exponent ε²*N*/(1024*K*). The union over 4*N*+1 endpoints, four components, e<sup>*H*<sub>*r*</sub></sup> net points and (2*H*+1)<sup>*dw*</sup> restrictions is affordable under (S) together with *Kw* = *O*(*r*²). The event mentions no gap, box or domain.

**No polynomial structure enters before descent.** The two polynomial-specific uses in LS-31 are the optional *G*, *T* formulas (LS-31 §2) and countability via *F* (LS-31 §5). Both are replaced here by the hypotheses (bounds on the box, and a prescribed countable list). **Quantifier order:** fix *P*, *d*, *H* and get (*G*, *T*). Then *b*, *h*, labels and η enter only the deterministic shell threshold. The random event is intersected over *P*, *d*, *H*, *b*, *h* and ε only. The Borel–Cantelli shell index is uniform in restrictions and net points, so uniformity in *y* ∈ *C*₀ and in columns on the stratum is genuine. The 3α*M*/2 interpolation and the *O*(1) initial segment complete B1.

## B2 · Localization and completions outside the box

The construction of χ is correct. It equals 1 on the product of the intervals [*b*, *c*], which contains the closed inner box in its interior. It vanishes outside the product of the intervals (*a*, *d*), whose closure is compact in the outer box. The denominator ρ(*t*) + ρ(1−*t*) never vanishes. Both derivative bounds hold with ‖χ‖<sub>∞</sub> ≤ 1. Suprema over the closed outer box are finite because its closure lies in *U*.

**Other completions.** B1 is proved for the global function *P* = χ*f*, which is defined on all of ℝ<sup>*d*</sup>. Its conditional means average *e*(*hb*<sup>*n*</sup>(*y*′ + *P*(*X*′<sub>*u*<sub>*n*</sub></sub>))) over completions using the same *P* and the same global *G*, *T*. A completion where χ ≠ 1 or *X*′ ∉ *U* raises no issue, because no estimate asks for χ = 1 there. The realized *X* enters only at the end, through *P*(*X*) = *f*(*X*) and ∇*P*(*X*) = ∇*f*(*X*). These identities hold because χ ≡ 1 near the closed inner box and *X* lies in the open inner box.

For completeness, I checked the quantitative question in the brief. Any completion agreeing with *X* through F<sub>*l*<sub>*n*</sub></sub> differs from *X* in norm by at most 2*B*·3<sup>−*l*<sub>*n*</sub></sup>/(*l*<sub>*n*</sub>+1) ≤ 2*B*3<sup>−*N*</sup>/*N*. So once 2*B*3<sup>−*N*</sup>/*N* < dist(*X*, ∂*B*<sub>in</sub>), all such completions and *R* do lie in *B*<sub>in</sub>. This threshold depends on the outcome, and it is not uniform as *X* approaches the boundary. Using it would amount to conditioning, and **the proof never uses it**. The event is unconditioned: it is intersected over all rational box pairs and all derivative entries before any box is chosen. Rational inner boxes cover *U*, so a box around any *X* ∈ *U* is always available.

*Optional clarification (README lines 367–368).* State that no estimate requires completions to stay in *B*<sub>in</sub>, *U* or *A*, only in the coefficient box. A *C*² cutoff such as the checker's quintic would also suffice throughout, since every localized derivative is tested in B1 separately.

## B3 · Charts and the derivative dictionary

All iterated directional derivatives along words in ℚ<sup>*d*</sup> form a countable set, closed under further words. Bases *d*<sub>*j*</sub> = *v*<sub>*i*<sub>*j*</sub></sub> − *v*₀ chosen after the draw are integer vectors, so every derivative they require is already listed. No basis is chosen before the draw. The chain rule with constant directions gives ∂<sup>β</sup>(*f*∘φ) = (*D*<sub>*d*₁</sub><sup>β₁</sup>⋯*D*<sub>*d*<sub>*s*</sub></sub><sup>β<sub>*s*</sub></sup>*f*)∘φ, mixed partials included. The order of the words does not matter for smooth *f*. Charts are given by finite integer data with *p* = ℓ*v*₀, and a nonsingular minor gives the rational left inverse. The three examples on {*x*₁ = *x*₂} are correct.

## B4 · Descent

* **Germ step.** The set where the full jet of *q* − *q*(*t*<sub>*</sub>) vanishes is closed by continuity. It is open because of the convergent power series. It is relatively open and closed in the component of φ<sup>−1</sup>(*U*) through *t*<sub>*</sub>, which φ maps homeomorphically onto the component of *A* ∩ *U* through *X*. So nonconstancy on that component gives a least order *k* ≥ 1.
* **Noncircularity.** Suppose *k* > 1, and pick γ = β − *e*<sub>*j*</sub> with |γ| = *k* − 1 ≥ 1. Then *P*<sub>*</sub> = *D*<sup>γ</sup>*f* is a listed word, with *P*<sub>*</sub>(*X*) = 0 by minimality and *D*<sub>*d*<sub>*j*</sub></sub>*P*<sub>*</sub>(*X*) = ∂<sup>β</sup>*q*(*t*<sub>*</sub>) ≠ 0. Localize *P*<sub>*</sub> on a listed box around *X*. B1 then applies with witnesses *u* = *i*<sub>*j*</sub>, *v* = 0, a rational η below the modulus, and *y* = 0 ∈ *C*₀, *b* = 2, *h* = 1. It forces Weyl means tending to 0, while every term equals *e*(0) = 1. B1's event was fixed before *k*, β, *j* or the basis were known. Only the regular theorem is used, and no analytic conclusion feeds back.
* **Edge cases.** For disconnected *A* ∩ *U*, only the component through *X* is tested. Constant components are excluded by hypothesis (B5). The boundary of *U* is never reached since *X* ∈ *U* is open. A zero of infinite order forces the function to be constant on exactly that component. *s* = 0 gives a point and no claim. With *k* = 1, the regular test on χ*f* gives every *b*, *h* and *y* ∈ *C*₀ uniformly.

**Required correction (README lines 427–429).** The sentence says that for *t*₁*t*₂ at the origin, checking pure powers of individual basis directions alone "would miss a predecessor". For *t*₁*t*₂ the predecessor ∂₁*q* = *t*₂ **is** a pure power. It vanishes at 0 and has derivative 1 along *d*₂, so descent succeeds with pure powers. What *t*₁*t*₂ shows is that every pure power ∂<sub>*j*</sub><sup>*m*</sup>*q*(0) vanishes, so a pure-power-only search cannot locate *k* or β. Replace the sentence, for example: "For *t*₁*t*₂ every pure power of a basis direction vanishes at the origin, so the least order is visible only through a mixed partial. For *t*₁*t*₂*t*₃ every regular predecessor is mixed: each pure power ∂<sub>*j*</sub>*q* has zero gradient there and ∂<sub>*j*</sub><sup>*m*</sup>*q* ≡ 0 for *m* ≥ 2." The checker label "pure directions must miss mixed term" matches the corrected reading. Its fixture 12*s*²*t* also has the pure regular predecessor ∂<sub>*s*</sub>².

## B5 · Controls

* ρ(*t*−1) is zero with all derivatives at every path sum, since *z* < 1.
* The flat-on-*K* construction is correct. The set of all subsums is covered by 2<sup>*n*</sup> intervals of length at most 3<sup>−2*n*</sup>/(2*n*+1), so it is null and has empty interior. Each bump vanishes near *K* because its closed support lies in the open complement. The scaling 2<sup>−*j*</sup>/(1 + max<sub>*i*≤*j*</sub>‖*D*<sup>*i*</sup>bump<sub>*j*</sub>‖) gives *C*<sup>*i*</sup> convergence for every *i*. The sum is flat on *K* and positive off *K*. Every point of *K* is a limit of points off *K*, so each germ is nonconstant.
* The disconnected domain, the line *x*₁ + *x*₂ = ℓ, the adaptive test *t* − *z*, the adaptive translation −*z*, poles, √ at zero and the late singleton label are each correctly excluded by an explicit hypothesis.

## B6 · Compositions, joint tests and translations

* **Domain bookkeeping.** The domain is open by continuity. Analyticity follows from substituting power series. Finite trees over a countable alphabet are countable and are listed before §3. log(exp *z*) = *z* passes, while exp(log *z*) − *z* vanishes identically. Correct.
* **Joint test.** Each Σ*a*<sub>*j*</sub>*f*<sub>*j*</sub> is a listed expression on the common domain. B4 at *y* = 0, *h* = 1 together with the multidimensional Weyl criterion gives the claim. The constant-row remark is exact: the constant rows form a subgroup, and joint uniformity in base *b* holds if and only if each constant value is normal in base *b*.
* **Examples.** For (*z*, *e*<sup>*z*</sup>, sin *z*), a constant *at* + *be*<sup>*t*</sup> + *c* sin *t* has second derivative *be*<sup>*t*</sup> − *c* sin *t* ≡ 0, which gives *b* = 0 at 0, then *c* = 0, then *a* = 0. (sin²*z*, cos²*z*) fails at the character (1, 1). (*z*, *z*²) is jointly uniform although algebraically dependent. All correct.
* **Product nets.** I rechecked the following. Spatial derivative words; localization in the product space; *G*, *T* spatial and *G*<sub>*t*</sub> on the spatial box × [−*M*<sub>*C*</sub>, *M*<sub>*C*</sub>]<sup>*j*</sup>; the net of size e<sup>(*j*+1)*H*<sub>*r*</sub></sup>; and the transfer cost 2π|*h*|(1 + √*j* *G*<sub>*t*</sub>)3<sup>−*N*</sup> on every completion, hence also for conditional means. The moving-block bound is uniform over [δ, *D*<sub>*</sub>], so the frequency ∇<sub>*x*</sub>*P*(*R*, *t*)·*a* at the actual parameter is covered. Descent at fixed *t* uses the listed spatial words. *g*(*x* + *t*) gives input shifts. The templates Σ*a*<sub>*j*</sub>(*f*<sub>*j*</sub>(*x*) + *t*<sub>*j*</sub>) give joint output shifts without requiring Σ*a*<sub>*j*</sub>*y*<sub>*j*</sub> ∈ *C*₀. No unrestricted real parameter enters.

## §7 · Identities

The equivalence "*G*(*X*) = 0 if and only if *G* ≡ 0 on the component" follows from B4, since 0 is not normal. For distinct prefix paths there is a level with distinct prefixes and a spare string, which gives *A* = ℝ<sup>*d*</sup>.

I checked the independence proof for *z*, *e*<sup>*z*</sup>, sin *z*. At exponent *j* + i*k*<sub>max</sub>, only *k* = *k*<sub>max</sub> contributes, because the imaginary exponents from *Z*<sup>*k*</sup> satisfy |*m*| ≤ *k*. The annihilator ∏(*d*/*dt* − μ)<sup>1+deg *q*<sub>μ</sub></sup> preserves the degree of *q*<sub>λ</sub> and keeps it nonzero, since λ ≠ μ. So Π(*t*, *e*<sup>*t*</sup>, sin *t*) is not identically zero, and §7 gives Π(*z*, *e*<sup>*z*</sup>, sin *z*) ≠ 0 for every nonzero Π over *F*. The identity sin² + cos² − 1 correctly survives as a true identity. The disclaimer about classical constants is appropriate.

## Pinned scope for Package C

The interface is clean and acyclic.

1. The list depends only on *F*, which is fixed before the draw: polynomials over *F* in (*x*, *t*), rational boxes and their branches.
2. On a box with centre *x*<sub>c</sub>, every listed branch takes a simple root of *P*(*x*<sub>c</sub>, ·) at the centre. If *P*(*x*<sub>c</sub>, ·) ≡ 0, there is no simple root and no branch. Two branches through one simple root agree near *x*<sub>c</sub> by strict monotonicity, and on the whole convex box by the identity theorem. So each box carries at most deg<sub>*t*</sub> *P* branches.
3. *A* ∩ box is convex, so the component in the theorem is the whole slice. Nonconstancy on a larger connected domain implies nonconstancy on the box.
4. The real-analytic implicit function theorem is needed only to *produce* a branch from a simple root. That is C's obligation, together with simplicity, specialization of the leading coefficient, and nonconstancy. The interface correctly assumes these facts and does not prove them.
5. C may use §7 to rule out a constant branch, since §7 depends only on B1–B4. B uses nothing from C.

*Optional:* add the remark that *P*(*x*<sub>c</sub>, ·) ≡ 0 yields no branch, and cite a standard text for the real-analytic implicit function theorem where C invokes it.

## Simplest examples reconstructed

The prefix path contains the empty string, which is label 0, and λ(1) = 0. So *z* ≥ *W*₀ ≥ *a*₁ = 2/3, and *z* < ℓ ≈ 0.6931 because some label is not a prefix.

* **exp.** exp is globally smooth with *G* = *T* = e<sup>ℓ</sup> = 2 on [−ℓ, ℓ] for *H* = 1. The witness is a prefix label against a non-prefix label, with gap e<sup>*z*</sup> > 1, so the fixed threshold η = 1/2 works for every outcome.
* **log.** The rational boxes (1/2, 1) ⋐ (1/4, 2) contain every path sum. The gap 1/*z* exceeds 1.44.

Both choices are deterministic and match lines 8–11. *Optional:* the headline could record *z* ∈ [2/3, ℓ). Lines 4–6 could also state that *f* and its interval are fixed before sampling.

## Nits

* Line 56 labels the analytic theorem "B2–B4". It also depends on B1.
* Standard facts are used without citation: composition of real-analytic maps, the identity theorem, and the real-analytic implicit function theorem (for C). Labeling them as standard background would match the external-input discipline.

## Hail replay receipt

I streamed `git show HEAD:` of both files into a private `mktemp -d /tmp/p83_B_rev.XXXXXX` on Hail. The connection used `ssh -o BatchMode=yes hail`, not WSL, and `~/wave3b-timing` was not touched. An `EXIT` trap removed the directory, and a follow-up `ls -d /tmp/p83_B_rev.*` found none.

| Item | Result |
| --- | --- |
| Host, interpreter | `Hail`, Linux 7.0.0-43-generic x86_64, Python 3.14.4 |
| `checker.py` SHA-256 | `bd88a46fca25b25b1c100fedaf1788aaf9a0a72820bf09e080682d288b99a911` |
| `expected_output.txt` SHA-256 | `561f94927671fb71456d9ea5e5d1dd9a562437beaf56600ae021cc718ca8830c` |
| `python3 -I -B checker.py` | exit 0, stderr 0 bytes, `cmp` identical |
| `python3 -I -B -O checker.py` | exit 0, stderr 0 bytes, `cmp` identical |
| Output SHA-256, both modes | `561f94927671fb71456d9ea5e5d1dd9a562437beaf56600ae021cc718ca8830c`, LF only |
| SSH exit | 0 |

The checker raises `ValueError` rather than using `assert`, so `-O` removes no checks. The README's recorded hash matches. I also recomputed the bounds *G* = 8 and *T* = 61 for the localized reciprocal analytically, from |*s*′| ≤ 15/8, |*s*″| ≤ 15 and the reciprocal jets on [1/2, 7/2]. They hold on the whole line, not only on the checker's grid. A separate local spot check confirmed the exposure identity, the tail bound and the *t*₁*t*₂ versus *t*₁*t*₂*t*₃ distinction. These finite checks establish no limiting digit law.

## Required corrections

1. **§4, lines 427–429 (required).** Replace the *t*₁*t*₂ "would miss a predecessor" sentence as described under B4.
2. *Optional.* Add the completion clarification in §2. Add *z* ∈ [2/3, ℓ) and "fixed before sampling" to the headline. Relabel the theorem "B1–B4". Add the empty-branch remark and the standard-background citations.

Cross-model review is not independent human peer review.
