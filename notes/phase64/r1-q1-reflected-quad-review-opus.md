# Phase 64 R1-Q1 · Referee report on reflected holes and post-gap demands

**Referee.** Independent cross-provider referee R1-Q1 (Claude Opus 5.5).
**Under review.** Team Q1 (Astra 6.3): [w1-q1-reflected-quad-astra.md](w1-q1-reflected-quad-astra.md) and [phase64_w1_q1_reflected_quad_astra.py](../../scripts/phase64_w1_q1_reflected_quad_astra.py). Both were cross-checked against `NormalityChecker/Phase63QuadraticOvershoot.lean`, lines 1300–1826.
**Worktree.** `research/phase-64-classical-digit-laws`, base `eb07a77d`. The audited files are untracked.

This is a cross-model review. It is not independent human peer review. It does not change any benchmark status.

## Verdict

**Accept with minor revisions.** I found no Critical or Major defect. I re-derived every paper-proof step listed below and found it correct. The headline status **Open** is accurate. Evidence labels are separated correctly: Kernel-verified input with a conditional application, Paper proof, External input (Ridout) and Finite certificate. The new disjoint post-gap demand theorem is correct, and its columns are not double counted. As the note itself says, the theorem has no leverage on its own: the bound it gives matches the baseline mass of two pairs per column, so it cannot drive the contradiction.

## 1. Reproduction of the finite certificate

From the worktree root, on Windows with Python 3.13:

| Run | Exit | stderr | stdout bytes | stdout SHA-256 |
|---|---:|---:|---:|---|
| `python -I -B` | 0 | 0 | 1016 | 0bae576e…1857a |
| `python -I -B -O` | 0 | 0 | 1016 | 0bae576e…1857a |

- The two stdout files are byte-identical (`cmp`).
- The script's SHA-256 is `c74cf945…3099f`. Both hashes match the note's table.
- The script uses no floats. It has no float literals and no true division (`/`); it uses only `//`, `isqrt`, `Fraction` and integer `**`.
- Checks go through a `check()` helper that raises `ArithmeticError`, not through `assert`. The `-O` run therefore performs the same checks.
- The reported numbers agree with my hand recomputation of the early carries:
  - For 2 − √2, the bits are 1, 4, 6, …, the only pass is (1, 4, 1, 2), and *U* = 16/4 = 4. The formula √8(1+*u*) + 2⁻⁴(1+*u*)² with *u* = {16*z*} ≈ 0.3726 also gives 4.000.
  - For 2 − φ, the bits are 2, 3, 8, …, the carries are *T*₅ = 0 and *T*₆ = −1, and the only pass is (3, 8, 5, 1).

## 2. Claim-by-claim audit

### 2.1 Setup and walls (§1) — correct

- Roots and data check out: *z* = 2 − √2 has *H* = 4, *C* = 2, Δ = 8, *e* = 1, and *z* = 2 − φ has *H* = 3, *C* = 1, Δ = 5, *e* = 2. In both cases *H* − 2*z* = √Δ.
- The fractional binary digits of √2 and φ are the complements of those of *z*, so zeros of √2 and of φ correspond to ones of *z*.
- **Strict upper wall *T*ᵢ < *S*(*i*).** I re-derived it from the script's identity *J*ᵢ − *D*ᵢ = 2ⁱ*T*ᵢ.
  - Here *J*ᵢ / 2ⁱ = Σ over occupied *i*′ ≤ *i* of Σ over occupied *j* ≤ *i* with *i*′ + *j* > *i* of 2^(*i*−*i*′−*j*).
  - Each inner sum is less than 1, so *J*ᵢ / 2ⁱ < *S*(*i*) when *S*(*i*) ≥ 1.
  - *D*ᵢ > 0 because *A*ᵢ/2ⁱ lies below the smaller root of *F*.
  - This proves the strict wall. The note's description of the proof (old tail at most 1 − 2⁻ⁱ, minus a positive prefix norm) matches this argument.
- **Lean inputs.**
  - `reflected_carry_bound` is quoted with its exact coefficients 2, 4, 98 and 84.
  - `leadingConstant` is √(8/π) (`Phase57QuadraticFamily.lean:25`).
  - `reflected_long_eventually` gives *G*_long(2*X*) > (2*X*)^(3/4)/27 eventually in *X*, for any fixed *K*, *D* ≥ 0. The note's translation of this theorem is faithful.

### 2.2 Clipped hole reduction (2) — correct

- **Grouping.** The initial group contributes nothing, since *T*ᵢ = −*C*·2ⁱ < 0 before the first bit.
- **Group structure.** For consecutive occupied *p* < *R*, deep cuts can only lie in [*p*, *R* − 3]. By `deep_iff_pass`, on a pass the deep set is exactly [*q*, *b*] with *q* = max({*p*} ∪ {*s* ≤ *b* : *r*ₛ > 0}).
  - The edge case *i* = *q* is included, because `deep_iff_pass` only requires zero columns in (*i*, *R* − 3].
  - The script verifies the exact deep set for every eligible gap up to 16,384.
- **Clipping at the horizon.** The note sets *k* = [min(*N*, *b*) − *q* + 1]₊ and uses the true successor *R* even when *R* > *N*. This agrees with `gapPart`, which filters the cut range to *i* ≤ *N* but evaluates `deep` on the full sequence.
- **Disjointness.** There is one deep interval per occupied predecessor *p* ≤ *N*, so the number of paid groups is at most *S*(*N*).
- ***B*_L ≤ *H*\*_N.** The first (*k* − *L*)₊ starts *t* in each clipped interval have *t* + *L* ≤ min(*N*, *b*). The columns in (*t*, *t* + *L*] ⊂ (*q*, *b*] vanish, the digits in (*t*, *t* + *L*] ⊂ (*p*, *R*) vanish, and *T*ₜ = 0. Together with *G* ≤ *B*_L + *L*·*S*(*N*), this gives (2).
- **Constants.**
  - π > 25/8 implies *c* < 8/5, so *L*·*S*(*N*) ≤ (*c*/512 + *o*(1))·*N*^(3/4) < (1/320 + *o*(1))·*N*^(3/4).
  - 1/32 + 1/320 = 11/320 < 1/27, since 297 < 320.
  - The contradiction with `reflected_long_eventually` therefore holds on unboundedly many even cuts.
- **Converse (3).** A bit in (*t*, *t* + *L* − *e*] would pair with *e* inside the hole.
  - Pure doubling over that range then gives *T* = 2^(*L*−*e*)·*T*ₜ.
  - *T*ₜ ≥ 1 would contradict the strict upper wall, because 2^(*L*−*e*) ≥ *S*(*N*) ≥ *S*(*t* + *L* − *e*).
  - *T*ₜ ≤ −1 would contradict the lower wall, because −2^(*L*−*e*) ≤ −4 ≤ −*H*.
  - The deep run *t*, …, *t* + *L* − *e* − 2 stays at or below *N* and inside a single group. This gives both bounds in (3) and the (*e* + 2)·*S*(*N*) slack.
  - With the logarithmic width, *H*_N = *G* + *O*(*S*(*N*) log *N*). Correct.

### 2.3 Fourth moment (§3, (4), (5)) — correct

- ***M* ≥ 16*L*⁴*H*_N.** This is immediate. The liminf constant (1/27 − 1/320)/32 follows from 16·*L*·*H*/*N* with *L* ≈ *N*^(1/4)/512.
- **Potential inequality (4).** I re-proved it case by case.
  - Case *T*ᵢ₋₁ < 2: here *f*(*T*ᵢ₋₁) = 0.
  - Case *r*ᵢ = 0: the carry at least doubles, so *f* rises by at least 2.
  - Case *r*ᵢ = 1: the column is odd, and *T*ᵢ ≥ 2*v* − 1 ≥ *v*, so *f* does not drop.
  - Case *r*ᵢ ≥ 2 with a drop: *r*ᵢ − 2 ≥ 2*v* − *w* − 2 ≥ 2(*v* − *w*) ≥ *f*(*v*) − *f*(*w*). The middle step uses *w* ≥ 2. The last step holds because the floor of log₂ grows by at most 1 per unit step.
  - The script checks (4) at every cut up to 16,512.
- **Exceptional low carries.** The count agrees with Lean's `regular` and `trouble_sum` (at most 4*S* + 3).
- **(5).** It follows from Minkowski's inequality with Σ*D*ₜ⁴ ≤ *L*³ΣDₜ ≤ *L*⁴*G* and Σ*E*ₜ⁴ ≤ (max *E*)³ΣEₜ. Both error terms are *o*((*NL*³)^(1/4)) at the proposed width.
- The note correctly says that (5) recycles the unknown weight *G*.

### 2.4 Clustered countermodel — correct as stated; see m3 for the scope of the wall claim

- **Count.** *S*(*n*) ≤ *c*√*n* holds for every *n*, which is stronger than (1). The reason: before cluster *j* the count is *m*ⱼ₋₁ ≤ *c*(*j* − 1)², and inside the cluster *S*(*n*) − *c*√*n* increases up to *n* = *j*⁴.
- **Lower bound.** *S*(*n*) ≥ *c*√*n* − *O*(*n*^(1/4)).
- **Fit.** The clusters fit (the script checks this for *j* ≤ 32).
- **Holes.** There are *O*(*N*^(1/2)) cluster pairs, each of width *O*(*N*^(1/4)) + *L*. Hence *H*_N = *N* − *O*(*N*^(3/4)).
- **Gaps and pair mass.** Gaps are about 4*p*^(3/4), which is *o*(*p*). The Abel pair mass is 2 per column, because *c*² = 8/π. Every late gap is followed by a unit gap.
- **Walls.** I recomputed the wall exits independently up to 20⁴. The script's first exits agree with my recomputation:
  - For *H* = 4, the lower wall fails at cut 4 (*T*₄ = −4). The upper wall never fails in this range.
  - For *H* = 3, the strict upper wall fails at cut 1 (*T*₁ = 1 = *S*(1)), and Lean's weaker wall *T* ≤ *S* + 2 fails at cut 4. The lower wall never fails in this range.
- So each root's initialized wall system is violated, as the note claims. Neither model violates both the lower and the upper wall.

### 2.5 New disjoint post-gap demand (§4) — correct, with no double counting

- **Identity (6).** This is exact. With *x* = *A*ₚ/2ᵖ = *z* − δ and δ = 2⁻ᴿ(1 + *u*), we get *F*(*x*) = δ(√Δ + δ). Then 2^(*R*−2*p*)·*D*ₚ = √Δ(1 + *u*) + 2⁻ᴿ(1 + *u*)², and the script checks the integer form *U* = 8*T*_b + 2^(*R*−2*p*)·*D*ₚ.
  - For *d*′, *R* ≥ 6, the bound 2 < *U* < 3 holds because √8 < 17/6 and *u* < 1/32.
  - The formal limiting pattern *r*_R = *H* − 2, *r*^(p)_(R+j) = 2 − 2*a*ⱼ has sum *H* − 2*z* = √Δ.
- **Positivity *T*_(R+j) > 0 for *j* < *h*₀.**
  - Only *r*ₛ ≥ 0 and the single ordered pair (*R*, *m*) are used, with 2⁻ᵐ ≥ 2^(4−*d*′) > *H*·*u*.
  - The bound *B* ≤ 2*R* + 2 follows from *D*_R ≥ 1 and √Δ + δ < *H*.
  - Hence *Q*(*v*) ≥ (*v* − 1)/2 (including the case before *e*) and *h*₀ ≥ (*d*′ − 7)/2.
- **(7).** The identity *r*_(R+j) = *r*^(p)_(R+j) + 2*a*ⱼ requires 2*R* > *R* + *h*, which holds since *h*₀ < *R*.
  - A low carry equal to 1 forces an occupied diagonal, by parity (`regular`), with one exception at *R*.
  - Odd columns are diagonals.
- **Union packing.** I checked the following.
  - *W*/2 ≤ *V*: the backward intervals (*R* − *k*, *R*] ⊂ (*p*, *R*] are disjoint and lie in (*a* − (*b* − *a*), *b*]. Here *k* ≤ *R* − *p* − 2.
  - Sharper 2*W*/3 bound for passes: *k* ≤ *d* − 2 − *Q*(*d* − 3) ≤ *d*/2, because the column *p* + *Q*(*d* − 3) ≤ *b* is represented, and every non-first predecessor *p*ᵢ is at least *a* = *R*₁. The dyadic family shows the constant is sharp for the length constraints alone, and its total weight is 3·2^(*m*−1) − 1.
  - Horizon: *R* + *k* ≤ 2*N* + 2 + *N* = *M*₀ − 1.
- **Double counting — explicitly checked.**
  - Splitting the union of overlapping intervals at occupied columns gives pieces (*x*, *x* + *h*ₓ] that are pairwise disjoint.
  - Each ordered pair lies in exactly one column, so 𝒜 ≤ Σ over the union of *r*ₛ, and no pair is charged twice across consecutive passing gaps.
  - The diagonal intervals (*x*, *x* + *h*ₓ] and [*x*, *x* + *h*ₓ) are each disjoint, so each diagonal costs at most 3 in total.
  - The note's instruction to merge the long and short classes **before** splitting is exactly what keeps the accounting disjoint.
- **Short followers and the advancing prefix.**
  - A piece after an interior occupied *x* uses *r*^(x−1). This is legitimate, because (7) holds for every occupied *x*.
  - Short gaps lose at most 6 each, and occupied columns lose 1 each, so 2*J* ≥ *V* − 7*s*. This is stronger than the stated *V* − 9*s*. The script's stress union, which uses every gap's full preceding length, confirms 2·paid ≥ length − 9·|*E*|.
- **Error terms.**
  - #pieces ≤ *s*, and Cauchy–Schwarz gives Σ*S*(*h*ₓ) ≤ *C*₁√(*sJ*).
  - Under (1), *s* = *S*(3*N* + 3) = *O*(√*N*), and *W* = *G*_long > *N*^(3/4)/27.
  - Therefore √(*sW*) and *s* log *M*₀ are both *o*(*W*).
  - The result 𝒜 ≥ (2/3 − *o*(1))·*G*_long uses no external input beyond the Lean theorem and the contrary hypothesis (1).
- **Ridout variant (External input).**
  - At occupied *p* the numerator *A*ₚ is odd and |*z* − *A*ₚ/2ᵖ| ≥ 2⁻ᴿ, so Ridout gives *R* − *p* = *o*(*p*) and therefore *Q*(*v*) = *v* − *o*(*v*).
  - Then *h*ₓ ≥ *l*ₓ − *o*(*l*ₓ) for large gaps, and *k* = *o*(*d*).
  - This yields *V* = *W* − *o*(*W*) and 𝒜 ≥ (2 − *o*(1))*W*. The reasoning is correct and the input is labelled.
- **2 − √2 versus 2 − φ.** I found no hidden circularity. Every inequality used (*H* ≤ 4, √Δ + δ < *H*, *U* < 3, *B* ≤ 2*R* + 2) holds for each root on its own. Ridout and (1) are applied separately per root, and no simultaneous subsequence is used.
- **Sufficient estimate.** The proposed estimate 𝒜 ≤ *N*^(3/4)/41 would suffice, because 1/41 < 2/81 (81 < 82).

### 2.6 Section 5 limitations — consistent

- The determinant 2ᵖ*A*_R − 2ᴿ*A*ₚ = 2ᵖ is correct.
- The note correctly observes that a uniform gap bound *O*(*p*^(1/2−η)) would already contradict (1) by counting gaps.
- The Subspace-Theorem gcd statement is inherited from the Phase 63 exchange §6. I did not re-audit it here.

## 3. Findings

**Critical.** None.

**Major.** None.

**Minor.**

- **m1 — Lean anchors are off.** The links `#L1774`, `#L1580` and `#L1390` point near but not at their declarations. `reflected_long_eventually` is at line 1773. `deep_iff_pass` is at line 1584; line 1580 is the end of `gap_short`. Line 1390 is inside `carry_walls_unique`, while `carry_walls_root` is at 1347 and `reflected_carry_bound` at 1530. Fix the anchors to the theorem lines.
- **m2 — The proposed test is never restated.** The constant 1/32 in "1/32 + 1/320 < 1/27" refers to the brief's proposed bound (*H*_N or *H*\*_N ≤ *N*^(3/4)/32 at width ⌊*N*^(1/4)/512⌋), but the note never states that bound. State it once in §2 so the note stands alone.
- **m3 — State which wall each countermodel violates.** The clustered model violates only the lower wall for 2 − √2 (at cut 4). For 2 − φ it violates only the upper wall: the strict wall at cut 1, and Lean's weak wall *T* ≤ *S* + 2 at cut 4. Both exits are immediate. State this explicitly, so that no reader takes "violates the initialized walls" to mean a wall-consistent profile model, or a violation of both walls.
- **m4 — The certificate does not exercise (8) or the 2/3 packing.**
  - Each root has one pass, of weight 1, so the pass union is trivial.
  - The 2/3 packing check is skipped on the stress family, whose rows have *k* = *R* − *p*.
  - The "post rows" check tests (7) for *h* = *h*₀ only.
  - I recomputed (8) on the stress union to 4,096. The right side is negative there (2*J* = 72 or 144, while *s*(5 + 2 log₂ *M*₀) is about 6·10⁴), so (8) holds vacuously.
  - The note's wording ("finite measurements only") is accurate. It should say plainly that the certificate gives no nontrivial evidence for (8) or for the 2/3 constant, which rest on the paper proofs alone.

**Notes.**

- **n1.** 2*J* ≥ *V* − 7*s* holds, which is sharper than *V* − 9*s*. The difference is harmless.
- **n2.** The bound *E*ₜ ≤ 3*L* needs roughly *L* ≥ 2 to absorb the "+1" diagonal and cut-zero terms. It is only used asymptotically.
- **n3.** "*W* ≫ *N*^(3/4)" is Vinogradov notation (*W* ≥ const·*N*^(3/4)). It does not mean *W*/*N*^(3/4) → ∞, and the proof only needs the Vinogradov reading. Say so, or write "*W* ≥ *N*^(3/4)/27".
- **n4.** The bounds 𝒜 ≥ (2/3 − *o*(1))*G*_long and, with Ridout, ≥ (2 − *o*(1))*G*_long can be met at the baseline rate of two ordered pairs per column. The sufficient estimate 𝒜 ≤ *N*^(3/4)/41 is, up to constants, a bound on the union length *V* ≥ 2*W*/3, and therefore on *G*_long itself. The note acknowledges this ("Counting columns by *V* alone simply reintroduces the target weight"). I agree: the theorem is a correct disjoint demand, but it does not move toward closing the reduction.
- **n5.** The Ridout citation points to a survey PDF (numdam, acirm.10). Cite Ridout (1957, *Mathematika* 4) directly as the primary source.

## 4. Summary verdict

The note gets every claim right and labels its evidence correctly. In particular, I verified:

- the clipped hole reduction (2) and its converse (3), with exact constants, including the horizon clipping and the true successor beyond *N*;
- the fourth-moment sufficiency;
- the potential inequality (4);
- the countermodel, which matches the profile and violates each root's wall system;
- the new disjoint post-gap demand 𝒜 ≥ (2/3 − *o*(1))·*G*_long, with no external input and no double counting across overlapping post-gap columns, plus its Ridout upgrade to (2 − *o*(1)).

Both reflected zero-count targets remain **Open**. The certificate reproduces exactly in both modes: exit 0, empty stderr, identical 1016-byte stdout with the stated hash, and no floats.

The revisions are cosmetic: fix the anchors, restate the proposed test, state which wall each countermodel violates, and state the certificate's scope for (8).

*Cross-model review by another AI model is not independent human peer review.*
