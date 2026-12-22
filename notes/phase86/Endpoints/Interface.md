# Phase 86 E · Endpoint interface (frozen before the long proofs)

Base `17e083832c2c20e5dfa7fa2a28b810eeb9a65f41` (dispatch §E). Packet law and
sums exactly as D1 and as pinned by D in `notes/phase86/Mixed/Interface.md`
at `93991bc1f8f3a5b1a1dee5ca1908abdb62748fa6` (branch
`t3/phase86-equal-rate-mixed`, **not** an ancestor of this base). Nothing D
has not yet proved is used except through the two named hypotheses below.
Full note: [README.md](README.md). Cross-model review is not independent
human peer review.

## Fixed objects

- λ is the LS-47 §1 cube-root label of each positive odd *m* (label 0 at
  *m* = 1, independent uniform block permutations of 0,…,*w*−1, tail slots in
  order). One label owns both terms *m*, *m*+1 at every order.
- For a set *S* of labels, *S*′ is the set of integers *n* ≥ 1 with
  *n* ∈ {*m*, *m*+1} for an odd *m* with λ(*m*) ∈ *S*, and
  *X*ₛ(*S*) = ∑ over *n* ∈ *S*′ of 2⁻ⁿ*n*⁻ˢ for *s* = 1, 2, 3. Write
  *L*(*S*), *D*(*S*), *T*(*S*) for these and *L*, *D*, *T* for the totals.
- γ = (ln 2, π², ζ(3)). Paper identities (§2): *L* = ln 2,
  π² = 12*D* + 6*L*², ζ(3) = (8/7)(*T* + *LD* + *L*³/3).
- Three constructions, each with value γ at *S* = all labels:
  - **(T) triangular polynomial**: *Y*ᵗ(*S*) = Φ(*L*(*S*), *D*(*S*), *T*(*S*)) with
    Φ(ℓ, *d*, *t*) = (ℓ, 12*d* + 6ℓ², (8/7)(*t* + ℓ*d* + ℓ³/3)). Not additive.
  - **(A) additive, real weights**: *Y*ᵃ(*S*) = (*L*(*S*), 12*D*(*S*) + 6*L*·*L*(*S*),
    (8/7)(*T*(*S*) + *L*·*D*(*S*) + (*L*²/3)·*L*(*S*))). Countably additive;
    term weights lie in ℚ(ln 2), not in ℚ.
  - **(R) additive, rational weights**: *Y*ʳ(*S*) = ∑ over *n* ∈ *S*′ of
    2⁻ⁿ(1/*n*, 12*H*ₙ/*n*, (8/7)*H*ₙ²/*n*), using the proved series
    π² = 12∑*H*ₙ/(*n*2ⁿ) and ζ(3) = (8/7)∑*H*ₙ²/(*n*2ⁿ). A genuine term
    selection from these two rational series, **not** from ∑1/*n*³.

## Named hypotheses (D's conclusions, not proved here)

- **D86-Int.** On one probability-one event Ω_D, for every finite family
  (*S*₁,…,*S*ₖ) of nonempty proper label sets, every integer base *b* ≥ 2 and
  every polynomial *f* over *F* = ℚ(*L*, *D*, *T*) in the 3*k* sums
  *X*ₛ(*S*ⱼ) that is nonconstant on the attainable space
  *A* = ∏ₛ (*X*ₛ*c*₀ + span{*c*ᵢ − *c*₀}), (1/*N*)∑_{n<N} e(*b*ⁿ*f*) → 0.
  Here *c*ᵢ ∈ {0,1}ᵏ is the membership column of label *i*. This is exactly
  the target of D's interface; part (1) is *k* = 1, where *A* = ℝ³.
- **D86-H.** The same statement for the sources 2⁻ⁿ*H*ₙᵏ/*n* (*k* = 0, 1, 2) on
  the same packets. **Outside** D's interface (logarithmic, not rational,
  weight factors). Used only for the normality half of the (R) theorem.

## Results and quantifiers (labels as in the README)

| Item | Statement (short) | Evidence |
| --- | --- | --- |
| E0 | The three endpoint identities and both rational series | Paper proof + certified enclosures |
| E1-T/A | Each *Y*(*S*), *S* nonempty proper, jointly absolutely normal | Conditional on D86-Int(1) |
| E1-R | Same for *Y*ʳ(*S*) | Conditional on D86-H |
| E2-A | Exceptional characters of any family: Σ_{j∋i} *h*ⱼ independent of *i*; value η·γ | Paper proof (linear algebra) |
| E2-T | Exceptional ⇔ three pattern conditions; value *c*₁ln 2 + *c*₂π² + *c*₃ζ(3); *c*_d ≠ 0 needs ≥ *d*+1 atoms | Paper proof (uses irrationality of ln 2) + finite search |
| E2-M | Limit orbit measures of a family = explicit pushforwards of those of γ | Conditional on D86-Int |
| B1 | Common prefix with γ, carries included: *J* − *z* − 1 ≤ cp ≤ *J*; cp ≥ *J*/(μ+ε) eventually | Paper proof; μ bounds External input |
| B3 | Head-oblivious onset bounds transfer only the trivial bound to γ | Paper proof |
| B4 | Cofinite limits *S*_I = ℕ∖{*I*}: uniform onset ⇒ an open Weyl bound for γ | Paper proof (implication) |

Original-digit progress: **zero**. Every exceptional row equals an integer
combination of γ identically. The first missing implication is a
head-dependent bound sup_{n≥n₀}|(1/*n*)∑_{k<n} e(*b*ᵏη·γ)| ≤ β < 1 for some
nonzero η ∈ ℤ³. No construction here supplies it.
