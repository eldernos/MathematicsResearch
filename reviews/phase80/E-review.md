# Phase 80 · Wave 2 · Adversarial review of Package E (analytic representations for π/e)

**Reviewed SHA:** `5314d8ee477c2a9d58c334a67d64c1f09438e292` (verified with `git rev-parse HEAD` before any edit).
**Reviewer:** Anthropic Claude Opus 5.5, acting as the Wave 2 review sub-agent. The Package E builder was from a different provider family.
**Scope read:** `AGENTS.md`, `docs/phase80-dispatch.md` (§E and the Review section), `notes/phase80/Analytic/README.md`, `check.py`, `expected_output.txt`, `replay.json`, `docs/representation-geometry.md#analytic-representations`, and `notes/phase65/w1-add-schanuel-joint-opus.md` (§0–§1).
**Write path:** this file only. No child agents and no push.

> **Cross-model review is not independent human peer review.** This report is an internal adversarial check by one AI model of another model's work. It does not upgrade any evidence label. Every E claim stays **Paper proof**, **Finite certificate** or **External input** as labelled in the note. None is kernel-verified.

## 0. Verdict table

| Claim | Location in `notes/phase80/Analytic/README.md` | Verdict | Earliest gap |
| --- | --- | --- | --- |
| E1 · Wallis integral, *F*(1) = π/2, *R* = 2, Cauchy product at 1, factor 2, decomposition of *B*, recurrence for *h* | §E1 | **ACCEPT WITH MINOR REVISIONS** | The sentence on the scalar recurrence only argues existence. It needs "for *n* beyond the poles of the companion matrix" and gives no order. Wording only (R1). |
| E2 · *cₙ*/*aₙ* → *B*(2) under Σ\|*wₖ*\|(*k*+1)^{1/2} < ∞, and *B*ₜ(2) = *t* + (1−*t*)e^{−2} | §E2–E3, first two paragraphs | **ACCEPT** | None. |
| E3 · *n*(*cₙ*/*aₙ* − *B*(2)) → *B*′(2) under Σ\|*wₖ*\|(*k*+1)^{3/2} < ∞, and *B*′(2) = *t* + *s* − e^{−2} | §E2–E3, monomial paragraph | **ACCEPT** (the constant is *B*′(2), not 2*B*′(2) or *B*′(2)/2) | None in the proof. The headline wording "adds exactly 1 to the correction" holds only in the limit (R2). |
| Sharpness of the exponents 1/2 and 3/2 | "How sharp are the weights?" | **ACCEPT WITH MINOR REVISIONS** | The 1/2 paragraph never states its conclusion, liminf ≥ *B*(2) + 1 along the support (R3). |
| Non-necessity examples *p* = 3/2 and *p* = 5/2 | same section, second paragraph | **ACCEPT** | None. |
| Invariance and minimal-order discussion | "Which restrictions give invariance?" | **ACCEPT WITH MINOR REVISIONS** | The phrase "agree between representations exactly when" needs its scope: multipliers of the fixed *F* that satisfy the 3/2 hypothesis (R4). |
| E4 · upper bound den \| *d n*! *L*₂ₙ₊₁, tail bound *M*2^{−n}, error ratio → *B*(2), irrationality of e² | §E4, first part | **ACCEPT** | None. |
| E4 · reduced-denominator lower bound for both den(*cₙ*) and den(*Sₙ*), with boundedly many exceptions per dyadic interval | "A lower bound after reduction" | **ACCEPT** | None found. Every hostile construction in §4 below fails. One optional clarification on effectivity (R5). |
| Consequence: den(*Sₙ*)·\|error\| → ∞ off O(log *N*) indices | "Consequence and first gap" | **ACCEPT** | None. The open question is correctly labelled Open. |
| Arithmetic classes: *F* is G and not E, *B* is E, *BF* is neither | "Arithmetic classes and source audit" | **ACCEPT** | None. |
| External audit of Fischler–Rivoal 2016 (JEP 3, 31–65; arXiv:1406.5995v1) | source audit, bullets 1–2 | **ACCEPT WITH MINOR REVISIONS** | Theorem 1 is the authors' deduction from Beukers' refinement, and the note should say so. Optionally also record that FR's shifted-index variant of Definition 4 is excluded by the same argument (R6). |
| External audit of Fischler–Rivoal 2024 (JNT 261, 36–54; arXiv:2301.13518v1) | source audit, bullets 3–4 | **ACCEPT** | None. Conjecture 3 is kept Conditional. |
| Monodromy argument excluding *BF* and *BF*/(1−*z*) from Definition 4 | "Why the displayed pairs fail Definition 4" | **ACCEPT** | None. |
| Priority (Flajolet singularity analysis) | "Priority and scope" | **ACCEPT** | None. Coefficient constants checked independently (§3.4). |
| Finite certificate `check.py` and its 73/74 certified places | "Finite certificate and replay" | **ACCEPT WITH MINOR REVISIONS** | The checker covers only integer (*t*, *s*), so it never uses the denominator factor *d*. `replay.json` pins the pre-package base `63decaf1` with `dirty: true` (R7, R8). |

No claim receives **REVISE** or **REJECT**. All eight repair obligations (§6) are wording or bookkeeping items. None affects a stated conclusion.

## 1. E1 · Wallis integral and the exact recurrence

I reconstructed each step independently.

- **Wallis.** Integrating by parts, *Iₙ* = [*u*(1−*u*²)ⁿ]₀¹ + 2*n*∫*u*²(1−*u*²)ⁿ⁻¹ = 2*n*(*I*ₙ₋₁ − *Iₙ*). So *Iₙ*/*I*ₙ₋₁ = 2*n*/(2*n*+1) = 2·*aₙ*/*a*ₙ₋₁, and with *I*₀ = *a*₀ = 1 this gives *Iₙ* = 2ⁿ*aₙ*. Hence *F*(*z*) = ∫₀¹ 2 d*u*/(2 − *z* + *zu*²). The interchange is justified as stated: geometric domination on |*z*| ≤ *r* < 2, and Tonelli at *z* = 1. *F*(1) = 2 arctan 1 = π/2. ✔
- **Closed form.** With tan θ = √(*z*/(2−*z*)) one gets sin²θ = *z*/2, so arctan √(*z*/(2−*z*)) = arcsin √(*z*/2) on (0,2). ✔ The denominator 2 − *z*(1−*u*²) vanishes only for *z* = 2/(1−*u*²) ∈ [2,∞), so the integral is holomorphic off the slit. ✔
- **Radius.** *aₙ*/*a*ₙ₋₁ = *n*/(2*n*+1) → 1/2, so *R* = 2. ✔
- **Cauchy product at 1.** Both series converge absolutely (*aₙ* ≥ 0 with Σ*aₙ* = π/2, and *B* is entire), so diagonal regrouping is legitimate. *B*(1) = e^{−1}, because the *t*-term and the *s*-term both vanish at 1. Σ*cₙ* = π/(2e), and doubling gives π/e. ✔
- **Decomposition.** *B*ₜ = (1 − *t*(*z*−1))e^{−*z*} + *t*(*z*−1), and *P* = *t*(*z*−1) + *s*(*z*²−3*z*+2) has ascending coefficients (2*s*−*t*, *t*−3*s*, *s*). ✔ *bₖ* = (1+*t*)*uₖ* − *tu*ₖ₋₁ + *Pₖ*, and for *k* ≥ 3 this is (−1)ᵏ(1+*t*+*tk*)/*k*!. ✔
- **ODE and recurrence.** The coefficient of *zⁿ* in *z*(2−*z*)*F*′ + (1−*z*)*F* is (2*n*+1)*aₙ* − *na*ₙ₋₁, which is 0 for *n* ≥ 1 and 1 for *n* = 0. ✔ Substituting *F* = e^{*z*}*h* gives (2*z*−*z*²)*h*′ + (1+*z*−*z*²)*h* = e^{−*z*}. Its coefficient of *zⁿ* is (2*n*+1)*hₙ* − (*n*−2)*h*ₙ₋₁ − *h*ₙ₋₂ = *uₙ*. ✔ Initial values *h*₀ = 1, *h*₁ = −2/3, *h*₂ = 3/10 agree with the direct product. ✔
- **Minor point (R1).** The sentence "It also implies a scalar polynomial recurrence by linear dependence …" is a correct existence argument. The state (*hₙ*, *h*ₙ₋₁, *aₙ*, *uₙ*) evolves by a first-order system over ℚ(*n*), so five shifts of *cₙ* are ℚ(*n*)-dependent. The resulting recurrence holds only for *n* beyond the poles of the companion matrix, and no order or coefficients are given. This is acceptable as stated if the caveat is added.

## 2. E2 · Leading ratio and the exponent 1/2

- *Rₙₖ* = *a*ₙ₋ₖ/(2ᵏ*aₙ*) = ∏_{*m*=*n*−*k*+1}^{*n*} (1 + 1/(2*m*)), using *a*ₘ₋₁/*aₘ* = 2(1 + 1/(2*m*)). ✔ Shifting each decreasing factor left gives 1 ≤ *Rₙₖ* ≤ *Rₖₖ*. ✔ *Rₖₖ* = (2*k*+1)!!/(2*k*)!! = (2*k*+1)·binom(2*k*,*k*)/4ᵏ ∼ 2√(*k*/π). ✔
- **Upper bound.** log *Rₙₖ* ≤ ½Σ1/*m* ≤ ½(1 + log(*n*/(*n*−*k*+1))), which gives *Rₙₖ* ≤ √(e(*n*+1)/(*n*−*k*+1)). Since (*k*+1)(*n*−*k*+1) − (*n*+1) = *k*(*n*−*k*) ≥ 0, this is at most √(e(*k*+1)). ✔
- **Lower bound.** (1 + 1/(2*m*))² ≥ 1 + 1/*m* gives *Rₖₖ* ≥ √(*k*+1). ✔ All these inequalities hold with zero violations on a grid with *n* < 400 (§7, item 6).
- **Limit.** *cₙ*/*aₙ* = Σ_{*k*≤*n*} *wₖRₙₖ*, the terms are dominated by |*wₖ*|√(e(*k*+1)), and *Rₙₖ* → 1 for each fixed *k*. Dominated convergence gives Σ*wₖ* = *B*(2). ✔ For the family, *B*(2) = e^{−2} + *t*(1 − e^{−2}) = *t* + (1−*t*)e^{−2}. ✔ At *s* = 0, *B*ₜ(0) = 1 for every *t*, and *t* = 0, 1 give e^{−2} and 1. ✔ The shifted exponential is handled correctly: 2ᵏ*Rₙₖ* ≤ 3ᵏ, and |1+*t*+*tk*|3ᵏ/*k*! is summable against any polynomial weight.

## 3. E3 · The first correction and the exponent 3/2

### 3.1 The constant (independent computation)

From *a*ₙ₋ₖ/*aₙ* = ∏(2 + 1/*m*):

- *k* = 1: *n*(2 + 1/*n* − 2) = **1 exactly**, for every *n*.
- *k* = 2: *n*[(2 + 1/*n*)(2 + 1/(*n*−1)) − 4] = 2 + 2*n*/(*n*−1) + 1/(*n*−1) → **4**.
- *k* = 3: *n*[∏_{*j*=0}^{2} (2 + 1/(*n*−*j*)) − 8] → 4·3 = **12**.

In general the limit is *k*2^{*k*−1} = (d/d*z*) *z*ᵏ at *z* = 2. Exact rational values at *n* = 10, 100, 1000 are [1, 4.333, 14.208], [1, 4.0303, 12.1834] and [1, 4.0030, 12.0180] (§7, item 1). So the correction detects **B′(2)** with factor exactly 1. Neither 2*B*′(2) nor *B*′(2)/2 appears. For the family, *B*′(*z*) = −e^{−*z*} + *t*(1 − e^{−*z*}) + *t*(*z*−1)e^{−*z*} + *s*(2*z*−3), so *B*′(2) = *t* + *s* − e^{−2}. ✔

### 3.2 Interchange

*n*(*cₙ*/*aₙ* − *B*(2)) = Σ_{*k*≤*n*} *wₖn*(*Rₙₖ* − 1) − *n*Σ_{*k*>*n*} *wₖ*. The note uses three dominating bounds, and each holds:

1. *k* ≤ *n*/2: log *Rₙₖ* ≤ *k*/(2(*n*−*k*+1)) < *k*/*n*, so *n*(*Rₙₖ* − 1) ≤ *n*(e^{*k*/*n*} − 1) ≤ e^{1/2}*k*. ✔
2. *n*/2 < *k* ≤ *n*: since *Rₙₖ* ≥ 1, *n*|*Rₙₖ* − 1| ≤ *nRₙₖ* ≤ 2*k*√(e(*k*+1)). ✔
3. *k* > *n*: the term has size *n*|*wₖ*| < *k*|*wₖ*|. ✔ This is the omitted tail, handled explicitly.

The dominating function is O(|*wₖ*|(*k*+1)^{3/2}), and the pointwise limit is *kwₖ*/2. Dominated convergence gives Σ*kwₖ*/2 = Σ*kbₖ*2^{*k*−1} = *B*′(2). ✔ The boundary-derivative convention (the uniformly convergent differentiated series on the closed disc) is sound.

### 3.3 Hostile numerical stress (non-certified, mpmath at 80 digits)

For non-integer (*t*, *s*), the quantity *n*(*corrₙ* − *B*′(2)) stabilizes. This shows an O(1/*n*) approach to *B*′(2) itself:

| (*t*, *s*) | *B*′(2) | *corrₙ* at *n* = 250 / 1000 / 4000 | *n*(*corrₙ* − *B*′(2)) |
| --- | --- | --- | --- |
| (−3/2, 7/3) | 0.6979980501 | 0.72571 / 0.70490 / 0.69972 | 6.929 / 6.906 / 6.900 |
| (1, −5/7) | 0.1503790025 | 0.14339 / 0.14864 / 0.14994 | −1.748 / −1.740 / −1.738 |
| (1/3, 0) | 0.1979980501 | 0.19908 / 0.19827 / 0.19807 | 0.2695 / 0.2704 / 0.2706 |
| (−1, 0) | −1.135335283 | −1.1353299 / −1.1353349 / −1.1353353 | 0.00135 / 0.00034 / 0.00008 |
| (2, 1/2) | 2.364664717 | 2.37311 / 2.36677 / 2.36519 | 2.111 / 2.109 / 2.109 |

### 3.4 Cross-check by singularity analysis

Put *x* = *z*/2 and *w* = 1 − *x*. Then *F*(2*x*) = (π/2)*w*^{−1/2}*x*^{−1/2} − arcsin(√*w*)/(√*w*·√*x*), and the second term is analytic at *w* = 0. Next, (*B*(2*x*) − *B*(2))*F*(2*x*) has singular part −π*B*′(2)*w*^{1/2} + O(*w*^{3/2}). With [*xⁿ*]*w*^{1/2} ∼ *n*^{−3/2}/Γ(−1/2) and 2ⁿ*aₙ* ∼ (√π/2)*n*^{−1/2}, the ratio error is *cₙ*/*aₙ* − *B*(2) ∼ *B*′(2)/*n*. This agrees with the README's "Priority and scope" paragraph and with §3.1.

### 3.5 The finite-*n* wording issue (R2)

The note says that changing *s* by 1 "preserves both evaluations and adds exactly 1 to the correction". The exact finite-*n* increment of *n*(*cₙ*/*aₙ* − *B*(2)) is

~~~math
n\left(2-3\frac{a_{n-1}}{a_n}+\frac{a_{n-2}}{a_n}\right)=\frac{n+2}{n-1},
~~~

which tends to 1 but is never 1. The committed output confirms this. At *n* = 16 the *s* = 1 and *s* = 0 corrections differ by 1.2 = 18/15, at 64 by 66/63, and at 256 by 1.0117647 = 258/255. The note should say "adds exactly 1 to the limit of the correction".

### 3.6 Invariance and minimal order

- D³ annihilates *P*, and (D+1)² annihilates (α + β*z*)e^{−*z*}. So every multiplier in the family solves D³(D+1)²*y* = 0. ✔
- *Q* = 1 + *q*(*z*−1) gives *B*(2) = e^{−2}(1+*q*) and *B*′(2) = e^{−2}(*q* − 1 − *q*) = −e^{−2}. The ratio varies and the correction is fixed. ✔ *Q* = 1 + *q*(*z*−1)(*z*−2) gives *B*(2) = e^{−2} and *B*′(2) = e^{−2}(*q* − 1). Only the correction varies. ✔
- Minimal order two: an order-one operator would make *F*′/*F* rational and then *F* = 1/(*z*(2−*z*)*F*′/*F* + 1 − *z*) rational, which contradicts the square-root branch. Conjugation by e^{−*z*}*Q* preserves minimal order. ✔
- (R4) The claim "the two limits agree between representations exactly when the multiplier data at 2 agree" is proved only for representations *BF* with the fixed *F* and *B* satisfying the 3/2 hypothesis. The note should state that scope in the sentence itself.

## 4. Sharpness of 1/2 and 3/2

- **Exponent 1/2.** Take *wₖ* = *k*^{−1/2} for *k* = 2ʲ. Then Σ|*wₖ*|(*k*+1)^α < ∞ for every α < 1/2. At *n* = 2ʲ the diagonal term is *n*^{−1/2}*Rₙₙ* ≥ *n*^{−1/2}√(*n*+1) ≥ 1, and the earlier terms are at least Σ_{*k*<*n*} *wₖ*. The omitted tail is Σ_{*k*>*n*} *wₖ* ≈ 3.41/√*n* → 0. Hence liminf along the support of *cₙ*/*aₙ* is at least *B*(2) + 1. ✔ (R3: the note should state this conclusion.) Numerically, *cₙ*/*aₙ* − *B*(2) at *n* = 2⁴, …, 2¹² is 0.587, 0.763, 0.877, 0.954, 1.007, 1.043, 1.069, 1.086, 1.099, rising through 1 as the tail decays.
- **Exponent 3/2.** Take *wₖ* = *k*^{−3/2} on the same support. *B*′(2) = Σ*kwₖ*/2 converges. The scaled diagonal is at least *n*^{−1/2}(√(*n*+1) − 1) → 1, the scaled tail is O(*n*^{−1/2}), and the earlier terms are nonnegative with pointwise limits *kwₖ*/2. Fatou gives liminf ≥ *B*′(2) + 1. ✔ Numerically, *n*(*cₙ*/*aₙ* − *B*(2)) − *B*′(2) is 0.495, 0.704, 0.840, 0.931, 0.992, 1.033, 1.062, 1.082, 1.096 at the same *n*.
- **Non-necessity.** For *p* = 3/2 and 5/2 the middle range contributes O(*n*^{1−*p*}) before scaling. Concretely, *n*^{−*p*}·√*n*·O(√*n*) for the first and *n*^{−*p*}·*n* for the second. The tail is O(*n*^{1−*p*}). Both vanish after the required scaling. ✔

## 5. E4 · Denominators, error and the lower bound

### 5.1 Upper bound, tail and error ratio

- *aⱼ* = 2ʲ(*j*!)²/(2*j*+1)!. For *q* = *pⁱ* and *j* = *Aq* + *r*, ⌊(2*j*+1)/*q*⌋ − 2⌊*j*/*q*⌋ = ⌊(2*r*+1)/*q*⌋ ∈ {0, 1}, and it is 0 once *q* > 2*j*+1. So den(*aⱼ*) \| *L*₂ⱼ₊₁. ✔ *L*₂ₘ/*L*ₘ \| binom(2*m*,*m*) by the same floor count at prime powers in (*m*, 2*m*]. ✔
- den(*bₖ*) \| *d·k*!, so den(*cₙ*) and den(*Sₙ*) divide *d·n*!·*L*₂ₙ₊₁. ✔ I verified this exactly for *n* ≤ 384 at (−3/2, 7/3), (1, −5/7), (1/3, 0), (−1, 0), (1, 0) and (0, 0), using *d* = den(*t*)·den(*s*). These include the non-integer cases the checker omits.
- Σ3ᵏ|*bₖ*| ≤ (1+|*t*|)e³ + 3|*t*|e³ + Σ3ʲ|*Pⱼ*| ≤ *M*. ✔ |*cₙ*| ≤ *aₙ*Σ|*wₖ*|*Rₙₖ* ≤ *Ma*ₙ, using 2ᵏ*Rₙₖ* ≤ 3ᵏ. ✔ *aⱼ* = *Iⱼ*/2ʲ ≤ 2^{−ʲ} gives the tail bound *M*2^{−n}. ✔
- (π/(2e) − *Sₙ*)/*aₙ* = Σ_{*j*≥1} (*c*ₙ₊ⱼ/*a*ₙ₊ⱼ)(*a*ₙ₊ⱼ/*aₙ*). The terms are dominated by *M*2^{−ʲ} and tend to *B*(2)2^{−ʲ}. ✔ *B*(2) ≠ 0 for rational *t* because e² is irrational. The note proves this by the *xⁿ*(2−*x*)ⁿ/*n*! integral. The derivatives at 0 and 2 are integers (*k*!/*n*! times an integer coefficient for *k* ≥ *n*, and symmetry at 2), and 0 < ∫ ≤ 2e²/*n*!. ✔ No transcendence input is used.

### 5.2 The lower bound: reconstruction

I re-derived every step:

1. **Splitting.** *BF* = e^{−*z*}(1+*t*−*tz*)*F* + *PF*. Dividing by 1−*z* uses (1+*t*−*tz*)/(1−*z*) = 1/(1−*z*) + *t* and *P*/(1−*z*) = −*t* − *s*(*z*−2). This confirms both rows of the table. ✔
2. **Valuations of *dⱼ* and *uⱼ*.** They are ≥ −*v*(*d*) − ⌊logₚ(2*j*+1)⌋. For partial sums the minimum is over *i* ≤ *j*, and ⌊logₚ(2*i*+1)⌋ is monotone. ✔
3. ***gₙ* eventually nonzero.** In row 1, *gₙ*/*aₙ* → (1−*t*)e^{−2} for *t* ≠ 1. For *t* = 1 the multiplier is (2−*z*)e^{−*z*}, which vanishes at 2 with derivative −e^{−2}, so E3 gives *ngₙ*/*aₙ* → −e^{−2}. In row 2, *gₙ* = *Sₙ* − *uₙ* → π/(2e). ✔
4. **Falling-factorial identity.** At *x* = *m*, ∏_{*i*<*j*}(*n*−*i*) = *n*!/(*n*−*j*)! vanishes for *j* > *n*. So *H_J*(*m*) = *n*!Σ*dⱼ*(−1)ʲ/(*n*−*j*)! = (−1)ⁿ*n*!·*gₙ* for *J* ≥ *n*. ✔
5. **Coefficient valuations.** The factors *r* − *i* + *px* with *i* ≡ *r* (mod *p*) number at least ⌊*j*/*p*⌋, and each is *p* times an integral polynomial. ✔
6. **Persistence of *h* and *l*.** Adding summands whose coefficients all have valuation > *V* ≥ *h* cannot create or destroy a coefficient of valuation exactly *h*, nor move the largest such index. ✔ *h* ≤ *V* because *H*_{*J*₀}(*m*₀) is an integral combination of the coefficients. ✔
7. **Divided difference.** The divided difference kills *x*^{*e*} for *e* < *l*, maps *x*^{*l*} to 1 and *x*^{*e*} for *e* > *l* to the complete symmetric polynomial *h*_{*e*−*l*}(*m*₀, …, *m_l*) ∈ ℤ. So its valuation is exactly *h*. ✔ Each Lagrange denominator is a product of *l* nonzero integers of absolute value ≤ 2*X*, with valuation ≤ *l*·logₚ(2*X*). If *l*+1 distinct arguments all had *v*(*H_J*(*mᵢ*)) > *h* + *l*·logₚ(2*X*), every summand of the divided difference would have valuation > *h*, a contradiction. So at most *l* exceptions occur, including *l* = 0, where *v*(*H_J*(*m*)) = *h* identically. ✔
8. **Separation and conclusion.** With *J* ≥ max(*J*₀, 2*X*), the same polynomial serves every *n* ∈ [*X*, 2*X*]. Off the exceptions, *v*(*n*!*gₙ*) ≤ *h* + *l*·logₚ(2*X*), while *v*(*n*!*uₙ*) ≥ (*n* − *s_p*(*n*))/(*p*−1) − *v*(*d*) − ⌊logₚ(2*n*+1)⌋. For large *X* the minimum is attained uniquely, so *n*!*yₙ* ≠ 0 and *v_p*(den *yₙ*) ≥ *n*/(*p*−1) − O(log 2*X*). ✔ Finitely many primes with Σ log *p*/(*p*−1) > log *A* exist by the Euler-product argument as written. ✔ Exceptions over primes, residues and both rows add up to a bounded count, and small *X* is absorbed. ✔

### 5.3 Hostile attempts (all failed)

- **Cancellation between *gₙ* and *uₙ*.** This is impossible off the exceptions: the two valuations differ by ≥ *X*/(*p*−1) − O(log *X*).
- ***t* = 1, where the leading exponential part vanishes at 2.** Handled by the derivative limit −e^{−2}, so *gₙ* is still eventually nonzero.
- ***t* = −1, where (1+*t*−*tz*) = *z*.** Nothing degenerates. *gₙ*/*aₙ* → 2e^{−2}.
- ***p* \| den(*t*) or den(*s*).** This only shifts the bounds by the constant *v*(*d*).
- ***p* = 2.** The factor 2ʲ in *aⱼ* only helps.
- ***U* ≡ 0** (for example *t* = *s* = 0 in row 1). Then the statement is trivial.
- **Residues with sparse nonzero *gₙ*.** Eventual nonvanishing guarantees an *m*₀ in every residue class.
- **Exact data for *n* ≤ 384** at the six parameter pairs above (§7, item 3). min log(den)/*n* over each dyadic block grows steadily: for den(*Sₙ*) at (1/3, 0) it is 1.81, 2.96, 3.71, 4.27, 5.12, 5.86 for blocks 2³, …, 2⁸. The normalized *p*-deficiency (*n*/(*p*−1) − *v_p*(den))/log *n* stays in [0.3, 3.8] for *p* = 2, 3, 5 in every block. No exceptional index appears in the tested range. In fact log den grows like *n* log *n* there, far above the proved bound. These are finite measurements only.

**Optional clarification (R5).** The exception bound "depending only on *t*, *s*, *A*" is not explicit as written. *m*₀, *J*₀, *h*, *l* and the threshold *X*₀ are all computable in principle, but none is computed. The note should say "non-explicit" or "effectively computable but not computed", so that nobody reads it as an explicit count.

## 6. Literature audit (sources fetched 2026-12-20)

I downloaded the JEP PDF (doi 10.5802/jep.28), arXiv:1406.5995v1, arXiv:2301.13518v1, the author manuscript `ssmixte.pdf` dated 9 April 2024, and arXiv:math/0304465v1. I checked Crossref metadata for 10.1016/j.jnt.2024.02.016: *Journal of Number Theory* 261, pp. 36–54, August 2024, Fischler and Rivoal. ✔

**Fischler–Rivoal 2016**

- Definition 1, p. 32, uses *C*^{*n*+1} bounds on house and denominators plus holonomy, which are the strict Shidlovskii conventions. ✔
- Theorem 1, p. 32: "An E-function with coefficients in a number field K takes at an algebraic point α either a transcendental value or a value in K(α)." ✔ FR present it as deduced from Beukers' refinement of Siegel–Shidlovskii (§3.1). The note should credit that (R6).
- Proposition 1, p. 33: connection constants lie in **E**[log α], and in **E** itself when *F* is an E-function. ✔ (In the preprint this is Theorem 2.)
- Theorem 2(i)–(ii), pp. 34–35: Stokes constants and the coefficients *c* in (1.3) lie in **S**. ✔ (Preprint Theorem 3.)
- Definition 3: **S** is the **G**-module generated by the values of Gamma derivatives at rational points. ✔
- Page 33 states that E-operators have only 0 and ∞ as possible singularities. ✔ So the finite branch point at 2 does exclude the setting.
- Definition 4, p. 36: Σ*Pₙzⁿ* = *A*(*z*)·*E*(*B*(*z*)) and Σ*Qₙzⁿ* = *C*(*z*)·*F*(*D*(*z*)), with *E*, *F* E-functions and *A*, *B*, *C*, *D* algebraic with *B*(0) = *D*(0) = 0. ✔ (Preprint Definition 4.)
- Theorem 3, p. 37, with (1.6) and (1.7). ✔ (Preprint Theorem 4.) The note's paraphrase is accurate, and it correctly treats membership in (1.7) as insufficient for existence.
- **Hostile check.** FR remark on p. 36 that a more flexible definition allows the shifted sequences (*P*ₙ₊ₖ) and (*Q*ₙ₊ₖ). Shifting changes the generating series by a polynomial and a power of *z*, so the infinite-monodromy argument excludes that variant too. Recording this would strengthen the note (R6, optional).

**Fischler–Rivoal 2024**

- Theorem 1 (arXiv p. 2 and the author manuscript): **G** ⊂ ℚ̄[**E**, **D**], and **G** equals the set of finite directional limits at ∞ of E-functions. ✔
- §2 Definition 1, the mixed function *F*(*z*) + *f*(1/*z*). ✔
- Conjecture 3: θ ∈ (−π/2, π/2) and a zero at 1 imply that the function divided by *z*−1 is mixed. ✔
- Theorem 4, conditional on Conjecture 3: *Y*′ = *AY* with *A* ∈ Mₙ(ℚ̄(*z*)), ξ not a pole, θ ∈ (arg ξ − π/2, arg ξ + π/2) and not anti-Stokes, and relations lift to *L_i* ∈ ℚ̄[*z*] with *L_i*(ξ) = λ_i. ✔ The arXiv v1 wording and the author manuscript agree.
- The note keeps Theorem 4 **Conditional**, makes no claim about the status of the conjecture, and says that the journal §2 wording beyond the preview is unverified. ✔ "The nonnegative part of *BF* already fails the definition" is correct, because *BF* has radius 2 and so is not an E-function.

**Monodromy argument.** *F* − π*H* is analytic at 2 by arcsin *x* + arcsin √(1−*x*²) = π/2, and arcsin(√(*w*/2))/√*w* is analytic in *w*. ✔ A loop at 2 sends (*F*, *H*) to (*F* − 2π*H*, −*H*), and a loop at 0 sends it to (*F*, −*H*). The composite is (*F* + 2π*H*, *H*), with the sign depending on order, and it has infinite order. ✔ On the other side, *A*·*E*(*B*) has at most as many branches as the algebraic data. Detours around their singular set do not affect *F*, whose branches are analytic off {0, 2}. ✔

**Independence from π, e transcendence.** No step of E1–E4 uses algebraic independence of π and e, Schanuel, or the Phase 65 external inputs S and C. The note links the Phase 65 evidence boundary only as a scope fence. ✔ It also makes no benchmark, normality or digit-law claim. ✔

**Flajolet.** arXiv:math/0304465v1, Theorem 1 (coefficients of the basic scale) and Theorem 2 (O-transfer) on p. 3, as cited. ✔

## 7. Finite certificate audit and Hail replay

### 7.1 Code audit of `check.py` (sha256 `9d0dd538…6776`)

- **No `assert`.** Every check goes through `need()`, which raises `ArithmeticError`, so `-O` cannot disable a check. ✔
- **Exact arithmetic throughout.** `Fraction` and `int` everywhere: *t*, *s* and *M* are integers, and `at()` returns `Q(0)`. No `float` appears anywhere. ✔
- **Decimal printing.** `Decimal(int)` construction is exact, and the single division rounds once with ROUND_FLOOR or ROUND_CEILING at 10 digits. The printed intervals are therefore outward. ✔
- **Reference enclosure.** The alternating sums of e^{−1} through *k* = 120 (above) and 121 (below) bracket e^{−1}, and squaring brackets e^{−2}. The Wallis tail is [0, 2^{−512}] because *aⱼ* ≤ 2^{−ʲ}. That inequality is the Wallis identity itself, which `replay.json` lists as a residual risk. ✔
- **Digit certification.** `prefix(lo, hi)` counts *d* while ⌊10^{*d*}lo⌋ = ⌊10^{*d*}hi⌋. By monotonicity every point of [lo, hi] shares those digits. ✔ The two boundary controls behave correctly. I checked independently with mpmath: π/e = 1.15572734979092171791009318331269629912085102316441582049970653532728863184|092…. The 74-place head for *t* = 0 (*M* = 27, 47) and the 73-place head for *t* = 1 (*M* = 139, 151, 159) match. ✔
- **Trend checks.** The current maximal possible deviation is compared with the previous minimal possible deviation, which is a rigorous decrease. ✔
- **Factor control.** `wrong derivative factor` excludes 2*B*′(2) only. *B*′(2)/2 is excluded implicitly: in all six cases |*B*′(2)|/2 ≥ e^{−2}/2 ≈ 0.0677 > 1/20, and the deviation at *n* = 256 is below 1/20. The note could say this.
- **(R7) Parameter coverage.** All six cases have integer (*t*, *s*), so *d* = 1 and the denominator factor *d* is never exercised. My exact run with non-integer pairs (§5.1) fills the gap informally. Adding one pair such as (1/3, −5/7) to the checker would make it part of the certificate.
- **(R8) Replay pin.** `replay.json` records `"commit": "63decaf1…", "dirty": true`, the pre-package base, rather than the package commit `5314d8ee`. The input and output hashes match the committed files, so the run is pinned by content. The coordinator should note or refresh the pin at integration.

### 7.2 Hail replay receipt (this review)

The two inputs were streamed from the reviewed tree (`notes/phase80/Analytic/`) over `ssh -o BatchMode=yes hail` into a private `mktemp -d /tmp/phase80-E-review.XXXXXXXX` directory, with an `EXIT` trap that removes the files and the directory. Nothing used WSL. `~/wave3b-timing` and `~/phase79-hail` were not touched.

~~~sh
tar -cf - check.py expected_output.txt | ssh -o BatchMode=yes hail '
set -eu
work=$(mktemp -d /tmp/phase80-E-review.XXXXXXXX)
trap "rm -f -- \"$work/check.py\" \"$work/expected_output.txt\" \"$work/plain\" \"$work/opt\" \"$work/err1\" \"$work/err2\"; rmdir \"$work\"" EXIT
cd "$work"; tar -xf - check.py expected_output.txt
hostname; python3 --version; uname -sm; sha256sum check.py expected_output.txt
python3 -I -B check.py > plain 2> err1
python3 -I -B -O check.py > opt 2> err2
cmp expected_output.txt plain; cmp expected_output.txt opt; cmp plain opt
wc -c err1 err2; sha256sum check.py expected_output.txt plain opt; tail -1 plain'
~~~

| Item | Result |
| --- | --- |
| Host / interpreter | `Hail`, Python 3.14.4, Linux x86_64 |
| `check.py` sha256 (local and remote) | `9d0dd5389f43c3f9148e3beb21014d724185bac8a7f7b2ab61539cc7dbab6776` |
| `expected_output.txt` sha256 | `b6ca8bb6a89732398b61f9087529989de1e191cebb9632b0a8aa42ee33883102` |
| `python3 -I -B` | exit 0, 1.48 s, output sha256 `b6ca8bb6…3102` |
| `python3 -I -B -O` | exit 0, 1.54 s, output sha256 `b6ca8bb6…3102` |
| `cmp` expected/plain, expected/opt, plain/opt | all identical (byte-for-byte) |
| stderr | 0 bytes in both modes |
| CR bytes in output | 0 (LF only) |
| Final line | `PASS 6 cases, n=0..256, samples=(16, 64, 256)` |
| Cleanup | a follow-up `ls -d /tmp/phase80-E-review.*` found 0 leftover directories |

### 7.3 Reviewer's independent numerics

Item numbers below match the sections of the reviewer script. The script is local, uncommitted and not a certificate. Items 2 and 5 use mpmath floating point at 80 digits. Items 1, 3 and 6 are exact or exhaustive on their ranges.

1. Exact *n*(*a*ₙ₋ₖ/*aₙ* − 2ᵏ) for *k* = 1, 2, 3 (§3.1).
2. The correction constant at five hostile rational pairs up to *n* = 4000 (§3.3).
3. Exact reduced denominators and *p*-adic deficiencies for *n* ≤ 384 at six pairs, with the divisibility check including *d* (§5.1, §5.3).
4. 78 digits of π/e (§7.1).
5. The sharpness examples up to *n* = 2¹² (§4).
6. The *Rₙₖ* bounds on a grid with *n* < 400: zero violations (§2).

The run took 45 s on the Windows host. Only Hail runs count toward the certificate.

## 8. Repair obligations

All are minor. None changes a stated theorem.

| # | Location | Obligation |
| --- | --- | --- |
| R1 | §E1, last sentence | Add "valid for *n* beyond the poles of the ℚ(*n*) companion matrix" to the scalar-recurrence remark, or give the recurrence explicitly. |
| R2 | Opening summary, "adds exactly 1 to the correction" | Replace with "adds exactly 1 to the limit of the correction". The finite-*n* increment is (*n*+2)/(*n*−1), for example 258/255 at *n* = 256 in the committed output. |
| R3 | "How sharp are the weights?", first paragraph | State the conclusion explicitly: liminf of *cₙ*/*aₙ* along the support is at least *B*(2) + 1, so the leading limit fails. |
| R4 | "Which restrictions give invariance?", first sentence | Scope "between representations" to *BF* with fixed *F* and multipliers satisfying Σ\|*wₖ*\|(*k*+1)^{3/2} < ∞. |
| R5 | "A lower bound after reduction", statement | Say the exception count is non-explicit (computable in principle, not computed). |
| R6 | Source audit, FR 2016 bullet | Credit Theorem 1 as FR's deduction from Beukers' refinement (FR p. 32, §3.1). Optionally note that FR's shifted-index variant of Definition 4 (p. 36) is excluded by the same monodromy argument. |
| R7 | `check.py` | Optionally add one non-integer pair, for example (1/3, −5/7), so that the factor *d* in den \| *d n*! *L*₂ₙ₊₁ is exercised by the certificate. Regenerate the expected output and replay on Hail. |
| R8 | `replay.json` | At integration, record the package commit `5314d8ee…` (or the integration commit) with a clean tree in place of `63decaf1…`/`dirty: true`, or note why the content hashes suffice. |

## 9. Surviving claims and next test

**Surviving claims, unchanged in substance:**

- E1 holds.
- E2 holds under the 1/2 hypothesis, and E3 holds with constant exactly *B*′(2) = *t* + *s* − e^{−2} under the 3/2 hypothesis.
- Both exponents are optimal within the power-weight family.
- The two limits are representation-dependent while the endpoint stays fixed, even within the E-class and at fixed minimal order.
- Both reduced denominators exceed every fixed exponential with boundedly many exceptions per dyadic interval, and den(*Sₙ*)·error → ∞ off O(log *N*) indices.
- *BF* is neither E nor G, and the displayed pairs are not Fischler–Rivoal E-approximations.
- The finite certificate replays byte-for-byte.

All of these remain **Paper proof**, **Finite certificate** or **External input** (scope only) as labelled in the note. There is **no benchmark change**.

**Next test.**

1. Make the per-dyadic exception count explicit for *p* = 2, 3 by computing *m*₀, *J*₀, *h*, *l* for each residue in both rows.
2. Test whether the observed growth log den(*Sₙ*) ≍ *n* log *n* can be proved, which would remove the exceptional set entirely.
3. For Wave 3 Lean work, the separable lemmas the note names are good candidates: the falling ratio product, the fixed-shift first correction *k*2^{*k*−1}, the summable domination with an explicit omitted tail, and the divided-difference valuation lemma.

*Cross-model review is not independent human peer review.*
