# Phase 48 · Wave 1 · Lane B1: exclusions from the GF-432 Lambert frequency spectrum

Branch `research/phase-48-euler-lambert-spectra`. Author: Claude Opus 5.5 (Lane W1-B1, exclusion arm). Cross-model review is not independent human peer review. Evidence labels follow `AGENTS.md`. No registry, benchmark or README files were edited and no git commands were run. Exact verifier (no floats, no `assert`; identical stdout under `python` and `python -O`): [phase48_b1_lambert_exclusions_opus.py](../../scripts/phase48_b1_lambert_exclusions_opus.py), sections V1–V7.

## Summary

| # | Result | Label | Verifier |
| --- | --- | --- | --- |
| 1 | **13/24 ∉ S confirmed.** I checked each step of the lead, enumerating all composite *p*₀ and all multipliers. The one step it lacked, *U*₁₂ > 0, follows from Theorem B1.2. | Paper proof + Finite certificate | V2, V3 |
| 2 | **Closed-form ruler law** Ω(**m**) = ∑<sub>*n*≥1</sub> 2<sup>*a*<sub>*n*</sub></sup>/(1 − 2<sup>*a*<sub>*n*</sub></sup>), so *t*<sub>*k*</sub> = *v*₂(3*k* − 1 + 3*Y*) with *Y* = ∑<sub>*n*≥2</sub> 2<sup>*a*<sub>*n*</sub></sup>/(1 − 2<sup>*a*<sub>*n*</sub></sup>) | Paper proof | V1 |
| 3 | **Exact positivity depth.** *U*<sub>4*r*</sub> > 0 for every chain and every 1 ≤ *r* ≤ 425. Some chain has *U*₁₇₀₄ < 0, so *r* = 426 is the first depth where positivity fails. | Paper proof + Finite certificate | V3 |
| 4 | **Barrier for depth-1 methods.** The *U*₄ enclosure of D2.4 excludes exactly the three rationals 9/16, 7/12 and 19/32, and no others. | Paper proof (brute-force check to denominator 400) | V4 |
| 5 | **10/17 ∈ S**, by an explicit chain with exact telescoping | Paper proof + Finite certificate | V6 |
| 6 | **34 new certified exclusions.** This includes the complete Included/Excluded partition of all rationals in (1/2, 5/8) with denominator ≤ 200: 18 excluded, none undecided. | Finite certificate (each certificate uses Theorem B1.2) | V5 |
| 7 | Denominators never increase along a chain; the signed divisor-enumeration search tree is finitely branching at all depths, so every excluded rational has a finite-depth certificate | Paper proof | — |
| 8 | Universal fixed points *j*/*s* (extend D2.3) and a two-option window reduction | Paper proof + Finite certificate | V7 |
| 9 | **An infinite excluded subfamily is NOT proved.** The obstruction and the evidence are in §7. | Open | V5 data |

Notation follows [GF-449 / Phase 47 D2](../phase47/w1-d-transfer-wildcard-neon.md):

- *a*₁ = 2 and *a*<sub>*k*+1</sub> = *m*<sub>*k*</sub>*a*<sub>*k*</sub>, with every *m*<sub>*k*</sub> ≥ 2.
- *g* = *f* − 1/2 = 1/*a*₃ − (2 − *U*₄)/*a*₄, with *a*₃ = 2*p*₀ and *p*₀ = *m*₁*m*₂.
- The block map is *U*<sub>4*r*</sub> = *F*(*U*<sub>4*r*+4</sub>) = 1/*m*₀ + (1 − (*c*<sub>*r*</sub> − *U*<sub>4*r*+4</sub>)/*m*₃)/(*m*₀*p*), with *p* = *m*₁*m*₂ composite and (*m*₀, *m*₁, *m*₂, *m*₃) = (*m*<sub>4*r*</sub>, …, *m*<sub>4*r*+3</sub>).

I re-derived the block identity from the definition of *U*<sub>4*r*</sub> and the sign pattern *t*<sub>4*r*</sub> = 0, *t*<sub>4*r*+1</sub> = 1, *t*<sub>4*r*+2</sub> = 0, *t*<sub>4*r*+3</sub> = *c*<sub>*r*</sub> + 1.

---

## 1. Closed-form ruler law (Theorem B1.1)

**Theorem B1.1 (Paper proof; V1).** For every chain, Ω(**m**) = ∑<sub>*n*≥1</sub> 2<sup>*a*<sub>*n*</sub></sup>/(1 − 2<sup>*a*<sub>*n*</sub></sup>) in ℤ₂. Equivalently,

```math
t_k = v_2\bigl(3k - 1 + 3Y\bigr), \qquad Y = \sum_{n \ge 2} \frac{2^{a_n}}{1 - 2^{a_n}} = \sum_{n\ge 2}\sum_{i \ge 1} 2^{i a_n}.
```

*Proof.* From GF-432, *w*<sub>*k*</sub> = 1 + (*B*<sub>*k*</sub> − 1)*P*<sub>*k*</sub>, where *B*<sub>*n*</sub> = 2<sup>*a*<sub>*n*</sub></sup> and *P*<sub>*k*</sub> = ∑<sub>*n*<*k*</sub> 1/(*B*<sub>*n*</sub> − 1). Hence

```math
w_k + 1 = k + 1 + \sum_{n<k} \frac{B_k - B_n}{B_n - 1}.
```

Here *B*<sub>*k*</sub>/(*B*<sub>*n*</sub> − 1) ≡ 0 modulo 2<sup>*a*<sub>*k*</sub></sup>, and every term with *n* ≥ *k* is also ≡ 0 modulo 2<sup>*a*<sub>*k*</sub></sup>. So *w*<sub>*k*</sub> + 1 ≡ *k* + 1 + Ω′ (mod 2<sup>*a*<sub>*k*</sub></sup>) with Ω′ = ∑<sub>*n*≥1</sub> 2<sup>*a*<sub>*n*</sub></sup>/(1 − 2<sup>*a*<sub>*n*</sub></sup>). Since 0 < *w*<sub>*k*</sub> + 1 < 2<sup>*a*<sub>*k*</sub></sup>, we get *t*<sub>*k*</sub> = *v*₂(*k* + 1 + Ω′) for all *k*. The same congruences hold for Ω, so Ω = Ω′. The *n* = 1 term is 4/(1 − 4) = −4/3; multiplying by 3 gives the display. ∎

Consequences, all checked in V1 against the *w*<sub>*k*</sub> recursion modulo 2¹⁶⁰ across 27 test runs up to *k* = 48:

- Ω ≡ 4 (mod 16), and *t*<sub>*k*</sub> follows the residue pattern of D2.1.
- Since *v*₂(*Y*) = *a*₂ = 2*m*₁, we have *t*<sub>*k*</sub> = *v*₂(3*k* − 1) whenever *v*₂(3*k* − 1) < 2*m*₁.
- The truncated valuation min(*t*<sub>*k*</sub>, *N*) depends only on the finite divisor chain {*a*<sub>*n*</sub> < *N*}. There are exactly 6 such classes modulo 2¹² and 120 modulo 2⁶⁴.

The bound *t*<sub>*k*</sub> ≤ *k* is GF-432 Theorem 9. I audited its run-length proof: *D*<sub>*k*+1</sub> = *D*<sub>*k*</sub><sup>*m*−1</sup>(*D*<sub>*k*</sub> + 1), every block starts with 0, and adding 1 lengthens at most one run by 1. It is sound, and V1 and V3 confirm it on every class.

---

## 2. Task B1: line-by-line audit of 13/24 ∉ S

Write *g* = 1/24. Then *U*₄ = 2 − *m*₃(1 − *p*₀/12), and *U*₄ < 5/8 < 2 forces *p*₀ < 12. At *p*₀ = 12 we get 2*p*₀*g* = 1 and *U*₄ = 2; larger *p*₀ gives *U*₄ > 2. So the admissible composites are *p*₀ ∈ {4, 6, 8, 9, 10}.

| *p*₀ | 1 − 2*p*₀*g* | values of *U*₄ in (0, 5/8) | in the D2.4 enclosure? |
| --- | --- | --- | --- |
| 4 | 2/3 | none (*m*₃ = 2 gives 2/3; *m*₃ = 3 gives 0) | — |
| 6 | 1/2 | 1/2 (*m*₃ = 3) | no (endpoint) |
| 8 | 1/3 | 1/3 (*m*₃ = 5) | no (in [5/16, 1/3]) |
| 9 | 1/4 | 1/2 (*m*₃ = 6), 1/4 (*m*₃ = 7) | no |
| 10 | 1/6 | 1/2 (*m*₃ = 9), 1/3 (*m*₃ = 10), **1/6 (*m*₃ = 11)** | only 1/6 |

So (*p*₀, *m*₃, *U*₄) = (10, 11, 1/6) is the **unique survivor** (V2). Strict endpoints matter here: the enclosure intervals (1/*m*, 5/(4*m*)) are open, so 1/2 and 1/4 are excluded.

1. **The value of *m*₄ is forced.** We need 1/*m*₄ < 1/6 < 5/(4*m*₄), so 6 < *m*₄ < 7.5, giving *m*₄ = 7. In block 1 (*c*₁ = 1), 7(*U*₄ − 1/7) = 7 · 1/42 = 1/6, so (1 − (1 − *U*₈)/*m*₇)/(*m*₅*m*₆) = 1/6. **The lead's algebra is correct:** *m*₅*m*₆/6 = 1 − (1 − *U*₈)/*m*₇.
2. **Block 1 is forced.** With 0 < *U*₈ < 5/8, the right side lies in (1 − 1/*m*₇, 1 − 3/(8*m*₇)) ⊂ (1/2, 1). So the composite *p* = *m*₅*m*₆ lies in (3, 6), giving *p* = 4. Then (1 − *U*₈)/*m*₇ = 1/3, so *U*₈ = 1 − *m*₇/3, which forces *m*₇ = 2 and *U*₈ = 1/3. Every *m*₇ ≥ 3 gives *U*₈ ≤ 0. The case *p* = 6 is impossible, since it would need the right side to equal 1. The solution is unique (V2).
3. **The value of *m*₈ is forced.** We need 10663/(14400*m*₈) < 1/3 < 5/(4*m*₈), so 2.22 < *m*₈ < 3.75 and *m*₈ = 3. The neighbours fail: *m*₈ = 2 needs 10663/28800 < 1/3, which is false; *m*₈ = 4 needs 5/16 > 1/3, also false. In block 2, *U*₈ − 1/3 = 0 forces 1 − (*c*₂ − *U*₁₂)/*m*₁₁ = 0, so *U*₁₂ = *c*₂ − *m*₁₁ ∈ ℤ. Here *c*₂ = *t*₁₁ − 1 is 3 when *m*₁ = 2 and 4 when *m*₁ = 5.
4. **The critical step.** We need *U*₁₂ ∈ (0, 5/8). The upper bound *U*<sub>4*r*</sub> < 5/(4*m*<sub>4*r*</sub>) ≤ 5/8 holds for every *r* (D2.4(1)). For the lower bound:
   - The lead's per-term accounting is exactly right. For *m*₁₂*U*₁₂ = *a*₁₃∑<sub>*k*≥12</sub>(1 − *t*<sub>*k*</sub>)/*a*<sub>*k*+1</sub>, the term at *k* = 12 is +1, at *k* = 13 it is 0, and at *k* = 14 it is positive. The worst costs are 1/8 at *k* = 15 and 2/128 at *k* = 19. For *k* = 23 + 4*j*, the cost is at most (22 + 4*j*)/2<sup>11+4*j*</sup>, using *t*<sub>*k*</sub> ≤ *k*.
   - Both rational identities hold exactly (V2): ∑<sub>*j*≥0</sub>(22 + 4*j*)2<sup>−(11+4*j*)</sup> = 2<sup>−11</sup>(22 · 16/15 + 4 · 16/225) = 5344/(225 · 2048) = **167/14400**, and 1 − 1/8 − 2/128 − 167/14400 = **763/900** > 0.
   - So *m*₁₂*U*₁₂ > 763/900 for **every** chain, which contradicts *U*₁₂ ∈ ℤ. A sharper bound also holds: *c*₃ = 1, *c*₄ = 2, *c*₅ = 1 give *X*₃ < 2 in Lemma B1.2a, hence *m*₁₂*U*₁₂ ≥ 1.

**Verdict: 13/24 ∉ S is correct (Paper proof + Finite certificate).** The D2.4 constant 10663/14400 is also re-verified exactly. Its proof uses *c*₂ ≤ 4, together with *a*₁₂ ≥ 2*a*₁₁ and *a*₁₁ ≥ 4*a*₉, which is sound.

**Why the all-2 chain fails only at U₂₂₀₀.** Section 3 explains this. Whenever *U*<sub>4*r*+4</sub> > 0 (which holds for all *r* ≤ 425, and for the all-2 chain through *r* = 550), a negative *U*<sub>4*r*</sub> needs *c*<sub>*r*</sub> ≥ 11, that is 2¹² | 3*k* − 1 + 3*Y* with *k* = 4*r* + 3 (beyond the positivity horizon, a deeply negative successor *U*<sub>4*s*</sub> can also force *U*<sub>4(*s*−1)</sub> < 0 even when *c*<sub>*s*−1</sub> = 1). For *m* ≡ 2 we have *Y* ≡ 528 (mod 4096), and the first such *k* is 2203, giving *r* = 550 (V3; exact backward propagation from *r* = 600 confirms *U*<sub>4*r*</sub> > 0 for all 1 ≤ *r* < 550).

---

## 3. Exact positivity depth (Theorem B1.2)

**Lemma B1.2a (Paper proof).** For any chain and any *r* ≥ 1, set *X*<sub>*r*</sub> = ∑<sub>*j*≥0</sub> *c*<sub>*r*+*j*</sub>16<sup>−*j*</sup>. Then

```math
m_{4r}\,U_{4r} \;\ge\; \min\Bigl(1,\; \frac{10 - X_r}{8}\Bigr), \qquad m_{4r}\,U_{4r} \;\ge\; \min\Bigl(1,\; \frac{10 - c_r + U_{4r+4}}{8}\Bigr).
```

*Proof.* Drop every positive term after *k* = 4*r* + 2 and use *a*<sub>4*r*′+4</sub> ≥ 16<sup>*r*′−*r*</sup>*a*<sub>4*r*+4</sub>. This gives *m*<sub>4*r*</sub>*U*<sub>4*r*</sub> ≥ 1 + (1/(*AB*))(1 − *X*<sub>*r*</sub>/*C*) with *A*, *B*, *C* ≥ 2.

- If 1 − *X*<sub>*r*</sub>/*C* ≥ 0, the bound is at least 1.
- Otherwise *X*<sub>*r*</sub> > *C* ≥ 2, so (1/(*AB*))(1 − *X*<sub>*r*</sub>/*C*) ≥ (1/4)(1 − *X*<sub>*r*</sub>/2), which gives (10 − *X*<sub>*r*</sub>)/8.

The second inequality comes from the same estimate applied to the exact block identity. ∎

**Theorem B1.2 (Paper proof + Finite certificate; V3).**
1. For **every** chain **m** and **every** 1 ≤ *r* ≤ 425, 0 < *U*<sub>4*r*</sub>(**m**) < 5/8.
2. The chain **m** = (5, 2, 2, 2, …) has *c*₄₂₆ = *t*₁₇₀₇ − 1 = 12, so *m*₁₇₀₄*U*₁₇₀₄ < 1 + (1/4)(1 − (12 − 5/8)/2) = −11/64 < 0. So *r* = 426 is the least depth at which a blanket positivity claim fails.

*Proof.* By Theorem B1.1, *c*<sub>*r*</sub> = *t*<sub>4*r*+3</sub> − 1 depends only on the class of *Y* modulo 2⁶⁴ when *t* < 64. V3 enumerates all 120 classes and computes *T*\*(*k*) = max over chains of *t*<sub>*k*</sub> exactly for *k* ≤ 1800, confirming *T*\*(*k*) ≤ *k*.

- *t*<sub>*k*</sub> ≥ 12 means 4096 | 3*k* − 1 + 3*Y*. The six classes of *Y* modulo 2¹² are *Y* ∈ {0, 64, 256, 272, 528, 1024}. Their first hits are *k* = 2731, 2667, 2475, 2459, 2203 and **1707** respectively, the last from *a*₂ = 10, i.e. *m*₁ = 5.
- Hence for *r* ≤ 425 every chain has *c*<sub>*r*</sub> ≤ 10. The bound is sharp: *c*<sub>*r*</sub> = 10 occurs at *r* = 38, 102, 106, 154, 170.
- For *r* ≢ 2 (mod 4) we have *c*<sub>*r*</sub> ∈ {1, 2}. Bounding *X*<sub>*r*</sub> by *T*\* inside the range and by *t*<sub>*k*</sub> ≤ *k* beyond it, with a closed-form geometric tail, V3 certifies *X*<sub>*r*</sub> < 4 for all *r* ≤ 426. So the first inequality of Lemma B1.2a gives *U*<sub>4*r*</sub> > 0.
- For *r* ≡ 2 (mod 4) and *r* ≤ 425, we have *c*<sub>*r*</sub> ≤ 10 and *U*<sub>4*r*+4</sub> > 0 (since *r* + 1 is odd). The second inequality then gives *U*<sub>4*r*</sub> > 0.
- For part 2, by lookahead causality *c*<sub>426</sub> is already determined at the start of block 426 by *m*₁, …, *m*<sub>1703</sub>, so setting *m*₁₇₀₄ = … = *m*₁₇₀₇ = 2 is allowed. ∎

**Consequence.** Every enclosure used by the branch-and-bound in §5 (depth ≤ 7) is valid for every chain. The exact set of depths *r* ≡ 2 (mod 4) at which some chain can have *c*<sub>*r*</sub> ≥ 11 is the union of six residue classes of *r* modulo 1024. Their first members are 426, 550, 614, 618, 666 and 682.

---

## 4. Barrier theorem for depth-1 methods (Theorem B1.3)

**Theorem B1.3 (Paper proof; brute-force confirmation to denominator 400 in V4).** Consider the rationals *f* ∈ (1/2, 5/8) for which every admissible pair (*p*₀, *m*₃) puts *U*₄ = 2 − *m*₃(1 − 2*p*₀*g*) outside the D2.4 enclosure. These are exactly **9/16, 7/12 and 19/32**.

*Proof.* Let *X* = 1/(2*g*), let *p*₀ be the largest composite below *X*, and write *d* = 1 − *p*₀/*X*.

- **The grid hits (0, 1/4) when *d* < 1/4.** The values 2 − *m*₃*d* step down by *d*. The least positive value *x* satisfies *x* ≤ *d* < 1/4, so *x* lies in the enclosure, and *m*₃ ≥ 8 there.
- **Case *X* > 8.** Composite gaps are at most 2 for *p*₀ ≥ 6, so *d* ≤ 2/*X* < 1/4.
- **Case *X* ∈ (6, 8).** Here *p*₀ = 6 and *d* = 1 − 6/*X* < 1/4.
- **Case *X* = 8 (*g* = 1/16).** Both *p*₀ = 4 (*d* = 1/2) and *p*₀ = 6 (*d* = 1/4) give only values in {1/2, 1/4, 0}, so 9/16 is excluded.
- **Case *X* ∈ (4, 6].** Only *p*₀ = 4 is admissible, with *d* = 1 − 8*g* ∈ (0, 1/3].
  - If *d* < 1/4, the grid hits.
  - If *d* ∈ (1/4, 1/3) and the grid misses the enclosure, the least positive value *x* ≤ *d* must lie in {1/4} ∪ [5/16, 1/3).
    - If *x* = 1/4, then *x* + *d* ∈ (1/2, 7/12) lies in the enclosure.
    - If *x* ∈ [5/16, 1/3), then 2 − *m*₃*d* ∈ [5/16, 1/3] with *d* ∈ (1/4, 1/3) forces *m*₃ = 6 and *d* ≤ 9/32, while *x* ≤ *d* forces *d* ≥ 2/7 > 9/32.
  - Hence only *d* ∈ {1/4, 1/3} survive. These give *g* ∈ {3/32, 1/12}, i.e. *f* ∈ {19/32, 7/12}. ∎

So the depth-1 enclosure, the only mechanism behind GF-449's exclusions, produces **exactly three** exclusions. Any infinite excluded family needs certificates that go deeper than the first block.

---

## 5. Exact branch-and-bound and new exclusions (Theorem B1.5)

**Lemma B1.4 (Paper proof; global signed finite branching repaired via R-B).**
- (a) **Denominators never increase.** Inverting a block gives *U*′ = *M**U* − *K* with *M* = *m*₀*p**m*₃ and *K* ∈ ℤ, so den(*U*′) divides den(*U*)/gcd(den(*U*), *M*). If *f* = *n*/*q*, every *U*<sub>4*r*</sub> has denominator dividing *q*.
- (b) **Finite branching (certified positive horizon vs global signed tree).**
  - *Within the certified positive horizon (r ≤ 424, where U<sub>4r</sub>, U<sub>4r+4</sub> ∈ (0, 5/8) by Theorem B1.2):* Given *U* > 0 and exact *c*<sub>*r*</sub>, *m*₀*U* − 1 = *y* < 1/4 bounds *m*₀; if *y* > 0 then *p* < 1/*y*, if *y* < 0 then *p* < (*c*/2 − 1)/|*y*|, if *y* = 0 then *U*′ = *c* − *m*₃ ∈ ℤ collapses; and *U*′ ∈ (0, 5/8) bounds *m*₃. This is the exact branching used by the V5 verifier at depth ≤ 6.
  - *Globally at arbitrary depth r ≥ 1 (allowing negative U<sub>4r</sub>, per W1-B2 / R-B):* For reduced *U* = *A*/*B* (with *B* ≥ 2; integer states *B* = 1 are excluded globally because arbitrarily late positive residuals lie in (0, 5/8)) and known causal *c* = *c*<sub>*r*</sub>, every valid successor *U*′ = *C*/*B* satisfies |*C*/*B*| ≤ 4(*r* + 1) + 1 and *C*/*B* < 5/8, leaving finitely many integers *C* (discarding *B* | *C*). Writing *H* = *B* − *p*(*m*₀*A* − *B*), the block identity gives *m*₃*H* = *Bc* − *C* > 0 with *H* ≠ *B*, so *H* ranges over positive divisors of *Bc* − *C*, *m*₃ = (*Bc* − *C*)/*H* ≥ 2, composite *p* divides |*B* − *H*|, and *m*₀ = (*B* + (*B* − *H*)/*p*)/*A* must be an integer ≥ 2 (keeping all ordered factorizations of *p* and the prefix for causal valuations). Hence every level is finite and effective even for negative residuals.
- (c) **Every exclusion has a finite certificate.** Along any infinite branch of the global signed tree, |*U*<sub>4*R*+4</sub>|/*a*<sub>4*R*+4</sub> ≤ (4*R* + 5)/2<sup>4*R*+4</sup> → 0, so the telescoping series converges to *f*. By König's lemma applied to the global signed tree, *f* ∉ S if and only if all branches terminate at some finite depth. Thus the excluded set is computably enumerable and every excluded rational has a finite certificate depth.

**The engine (V5).** It is a depth-first search over (*U*, *r*, *Y* mod 2⁶⁴, *a* capped at 64).

- It computes *c*<sub>*r*</sub> exactly from the prefix with Theorem B1.1, and it enumerates the ordered factorizations of *p* while they still affect *Y*.
- **Included** means a branch reaches a D2.3 fixed point 1/(*p* + 1) with *p* composite. That branch then continues with (*p* + 2, *d*₁, *d*₂, (*p* + 1)*c*<sub>*r*</sub> − 1), which works for every *c*<sub>*r*</sub>.
- **Excluded** means every branch dies by depth 6. Theorem B1.2 makes this sound.
- **Undecided** means neither happened. Both verdicts are reported separately.

**Theorem B1.5 (Finite certificate).**
1. **Complete partition for denominator ≤ 200.** Of the reduced fractions in (1/2, 5/8), exactly 18 are Excluded and none are Undecided. The 18 are:

   7/12, 9/16, 13/24, 19/32, **25/48, 29/48, 39/64, 55/96, 59/96, 73/128, 75/128, 77/128, 103/192, 107/192, 109/192, 113/192, 115/192, 119/192**.

   The bold 14 are new. Every other fraction in that range is **Included**, with an explicit chain.
2. **Certified larger exclusions (20):** 155/256, 169/288, 199/336, 227/384, 229/384, 233/384, 303/512, 337/576, 451/768, 457/768, 531/896, 917/1536, 1349/2304, 1375/2304, 1385/2304, 1801/3072, 2701/4608, 2707/4608, 3667/6144, 7285/12288.
3. **Control.** Every reduced fraction in (1/2, 5/8) with denominator 1024 or 2048 is Included.

Certificate depths: 9/16, 7/12 and 19/32 have depth 1, 13/24 has depth 2, and every listed exclusion has depth at most 4. An example of a depth-3 tree is 25/48: after initial branches that already die at *U*₄, the nonempty *U*₈ frontier is {1/6, 1/4, 1/3, 1/2} (with *c*₂ ∈ {3, 4}), and the sole surviving *U*₁₂ frontier value is 1/3, which dies immediately. Two dead values recur, and both follow from Lemma B1.4(b):

- *U* = 1/2 at any depth ≤ 424 forces *m*₀ = 2, so *y* = 0 and the branch collapses.
- *U* = 1/3 at a depth with *c* ≤ 4 forces either *m*₀ = 3, which collapses, or *m*₀ = 2. With *m*₀ = 2 we get *y* = −1/3, and *m*₃(1 + *p*/3) ≥ 14/3 > *c*.

**Exploratory scan (not in the verifier).** A depth-8 scan of every denominator from 201 to 700 left nothing undecided. It found exactly 8 exclusions: 155/256, 169/288, 199/336, 227/384, 229/384, 233/384, 303/512 and 337/576. Together with the list above, every exclusion with denominator ≤ 700 has denominator 2<sup>*a*</sup>3<sup>*b*</sup>, except 336 = 2⁴·3·7. Restricting to the families 2ⁿ and 3·2ⁿ:

- Denominator 2ⁿ: exclusions appear for 4 ≤ *n* ≤ 9 and none for 10 ≤ *n* ≤ 13.
- Denominator 3·2ⁿ: exactly one exclusion at each of 1536, 3072, 6144 and 12288, and none at 24576.

---

## 6. Task B2 targets: 10/17, 3/5 and the controls

**Theorem B1.6 (10/17 ∈ S; Paper proof + Finite certificate, V6).** The chain is

**m** = (2, 2, 5, 2, 3, 3, 2, [18, 4, 4, 17*c*<sub>*r*</sub> − 1]<sub>*r*≥2</sub>).

It gives *g* = 1/8 − (2 − 9/17)/40 = 3/34, *U*₄ = *F*<sub>2,3,3,2;1</sub>(1/17) = 9/17, and *U*<sub>4*r*</sub> = 1/17 for every *r* ≥ 2 by the D2.3 fixed point with *p* = 16. The values *c*₂ through *c*₈ are computed exactly from the chain, starting with *c*₂ = 3. The exact identity *f* = 1/2 + ∑<sub>*k*≤4*N*+3</sub>(1 − *t*<sub>*k*</sub>)/*a*<sub>*k*+1</sub> + (1/17)/*a*<sub>4*N*+4</sub> = 10/17 holds for *N* = 2, …, 8, with *t*<sub>1</sub>, …, *t*<sub>12</sub> cross-checked against the direct recursion. **10/17 is Included, not excluded.**

**Controls.**
- **Positive.** 3/5 ∈ S, by D2.3 with *p*₀ = 4, *m*₃ = 9 and *p* = 4, with exact telescoping. The branch-and-bound also finds 3/5 as a *universal fixed point* (Lemma B1.7).
- **Negative.** 9/16, 7/12 and 19/32 are re-verified as Excluded, by Theorem B1.3 and again by the engine.

**Lemma B1.7 (universal fixed points; Paper proof, 3792 exact instances in V7).** Let *p* ≥ 4 be composite and *e* ≥ 1. Put *s* = *pe* + 1, and suppose *j* divides *e*(*p* + 1) + 1 with *m*₀ = (*e*(*p* + 1) + 1)/*j* ≥ 2. Then *F*<sub>*m*₀,*d*₁,*d*₂,*sc*−*j*;*c*</sub>(*j*/*s*) = *j*/*s* for every *c* with *sc* − *j* ≥ 2. Indeed *m*₀*j*/*s* − 1 = *e*/*s* and 1 − *p**e*/*s* = 1/*s*. The case *j* = *e* = 1 is D2.3. Another example is 3/5, with *p* = 4, *m*₀ = 2 and *m*₃ = 5*c* − 3.

**Lemma B1.8 (two-option window; Paper proof, checked on all rationals with denominator < 140 in the window, V7).** For every *v* ∈ [4/21, 2/9], the frequency *f*(*v*) = 1/2 + (6 + *v*)/64 has exactly two admissible first steps:

- (*p*₀, *m*₃, *U*₄) = (4, 8, *v*), and
- (4, 7, (2 + 7*v*)/8), whose *U*₄ lies in the closed gap [5/12, 1/2] and so dies.

*Proof.* Since *d* = (2 − *v*)/8 < 1/3, only *p*₀ = 4 is admissible. Also *v* − *d* ≤ 0 for *v* ≤ 2/9, and *v* + 2*d* ≥ 5/8. ∎

Therefore, for *v* in this window, *f*(*v*) ∈ S **if and only if** *v* is attainable as *U*₄ after the prefix (2, 2, 8). For example, 917/1536, 3667/6144 and 1375/2304 are *f*(5/24), *f*(19/96) and *f*(7/36).

---

## 7. Infinite excluded family: not proved

**Status: Open.** I did not prove that ((1/2, 5/8) ∩ ℚ) \ S is infinite. I also did not prove it finite. What is proved:

1. **Depth-1 methods are exhausted.** By Theorem B1.3 they give exactly three exclusions.
2. **An exact reduction.** By Lemma B1.8, the window *f*([4/21, 2/9]) contains infinitely many excluded rationals if and only if infinitely many rationals in [4/21, 2/9] are dead as *U*₄ after the prefix (2, 2, 8). Other values of *m*₃ give analogous windows. So an infinite family is equivalent to an infinite set of dead values one block deeper. Pushing the reduction down the tree is a regress that has to end in either infinitely many seeds at bounded depth or certificates of unbounded depth (Lemma B1.4(c)).
3. **The obstruction to an inductive family.** The natural construction pulls a dead seed *w*₀ back along a forced, expanding branch Ψ with fixed (*m*₀, *p*) and step size δ = 1 − *p*(*m*₀*u* − 1) > 0, taking *v*<sub>*n*</sub> = Ψ<sup>−*n*</sup>(*w*₀). This needs every sibling multiplier *m*₃ ≥ 2 to fall robustly into an enclosure gap at every block. Two things block it under those fixed-(*m*₀, *p*) assumptions:
   - At depths *r* ≡ 2 (mod 4), *c*<sub>*r*</sub> = *t*<sub>4*r*+3</sub> − 1 follows a shifted ruler sequence (Theorem B1.1) and is unbounded along every chain. The sibling grid {*c* − *m*δ} moves with *c* unless 1/δ ∈ ℤ.
   - If 1/δ = *s* ∈ ℤ (with *cs* − 1 ≥ 2 so the sibling multiplier is admissible), then 1/*s* is always a sibling (and lies in (0, 1/4) whenever *s* > 4, where no robust enclosure gap exists; note that surviving one enclosure does not by itself establish extendibility, while for *s* − 1 composite it is itself an Included fixed point).

   So robust-gap loops with fixed (*m*₀, *p*) cannot keep going. This is shown only for that class of constructions and is not a general impossibility theorem. Loops can still be followed exactly up to depth 425 (Theorem B1.2), which yields long but finite chains of exclusions.
4. **Evidence (finite measurements only, not proof).** Certificate depths stay at most 4 for every exclusion found. Depth-2 exclusions still occur at denominator 6144 (3667/6144). For denominators 3·2ⁿ there is exactly one exclusion at each of *n* = 9, 10, 11 and 12, and none at *n* = 13.

**Sharp open question.** Is the set of rationals *v* ∈ [4/21, 2/9] that are dead as *U*₄ after the prefix (2, 2, 8) infinite? Equivalently, for rationals *f*(*v*) in the window *f*([4/21, 2/9]) after prefix (2, 2, 8), are there exclusion certificates with unbounded depth, or infinitely many certificates of bounded depth? A yes answer gives an infinite excluded family at once through Lemma B1.8.

---

## Checkpoint card

| Field | Value |
| --- | --- |
| Files | [this note](w1-b1-lambert-exclusions-opus.md), [scripts/phase48_b1_lambert_exclusions_opus.py](../../scripts/phase48_b1_lambert_exclusions_opus.py) |
| Proved | 13/24 ∉ S (audit complete); Theorem B1.1 (closed-form Ω); Theorem B1.2 (longest initial positivity interval 1 ≤ *r* ≤ 425; first failure at *r* = 426); Theorem B1.3 (depth-1 barrier: exactly 3 exclusions); 10/17 ∈ S; 34 new certified exclusions, including the complete partition for denominator ≤ 200 |
| Not proved | Infinite excluded subfamily (open; reduction in Lemma B1.8, obstruction in §7) |
| Verification | `python scripts/phase48_b1_lambert_exclusions_opus.py` and `python -O …` give byte-identical stdout ending `ALL CHECKS PASSED` (about 15 s each on Windows, Python 3.13.13). The AST audit found no `assert` statements and no float constants or calls. Denominators ≤ 200: Included 1512, Excluded 18, Undecided 0 |
| Lean targets | Theorem B1.1 (closed form of *w*<sub>*k*</sub> + 1); Lemma B1.2a; the finite *T*\* table modulo 2¹²; the 10/17 telescoping identity |
