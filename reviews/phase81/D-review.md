# Phase 81 · Adversarial review of Package D (joint tails and a ternary Stoneham test)

**Reviewed revision.** Commit `63f7735d415ad11b7cfbb520e0a79da42f849962`, tree `91b4349de3fa58a1121b9f548b19863f33479988`, folder `notes/phase81/Joint` at tree `19a19ee7b86bc4312caf334d874b5a62d286501c`. `git rev-parse HEAD` matched the assigned base before any edit.

**Method.** I rebuilt D1 and D2 from the primary statements: [dispatch D](../../docs/phase81-dispatch.md#d--joint-digit-tails-and-the-ternary-stoneham-problem), [Joint tails](../../docs/representation-geometry.md#joint-tails), [GF-560](../../docs/results.md#gf-560), [GF-416](../../docs/results.md#gf-416), [GF-417](../../docs/results.md#gf-417), [ST-10](../../docs/results.md#st-10), EOP-01 in `docs/benchmarks/open-problems.toml` and `NormalityChecker/Phase65JointDigits.lean`. I then checked every step of [the package README](../../notes/phase81/Joint/README.md) against that reconstruction. I read Kelly–Lê arXiv:1210.2083v1 and Alon–Peres (GAFA 2, 1992) from the linked PDFs. I replayed `check.py` on Hail and wrote a separate exact-integer recomputation of the Stoneham counts. It shares no code with `check.py`.

This is an AI review by a different model from the builder's. **Cross-model review is not independent human peer review.** Nothing here changes a benchmark status or the status of EOP-01.

## Verdicts

| Claim | Verdict | Locator | Earliest failure | Strongest surviving conclusion |
|---|---|---|---|---|
| **D1** equivalence (1)⇔(2)⇔(3) | ACCEPT | README §D1, *Theorem*; *Two coordinates*; *Thinning, Fourier means and the mesh* | None found | Paper proof. For every ε > 0 the set of failing multipliers has upper Banach density zero. |
| **D1** uniform rate O((log *M*)<sup>−1/d</sup>) | ACCEPT | README §D1, *Uniform finite bound for tail limit sets* | None found | Paper proof. For *M* ≥ *M*₀(*b*,*d*,ε), the failures in any *M* consecutive integers number at most (\|*F*\|/τ²)(1/*n* + 1/(2√*M*))·*M*, where *n* ≍ *k*<sup>1/d</sup> and *k* = ⌊log<sub>*b*</sub>*M*/3⌋. Every constant depends only on (*b*, *d*, ε). |
| **D1** sharpness of *d* summands, monomials, scope | ACCEPT | README §D1, *Sharpness and scope*; `Phase65JointDigits.lean#L1708`, `sparse_sharp` L1755 | None found | Paper proof that *K* = {0} ∪ {*b*<sup>−l</sup>*e*<sub>*j*</sub>} for the `sparse_sharp` tuple. *S*<sub>*r*</sub> with *r* < *d* misses the all-halves point by 1/2 for every *m*. |
| **D1** comparison with Kelly–Lê and Alon–Peres | ACCEPT | README §D1, *Comparison with primary statements* | None found | The descriptions match the cited statements (see §1.5). They are external input for comparison only and the proofs do not depend on them. |
| **D2** mode-1 finite inequality, section transfer, signed-suffix bookkeeping | ACCEPT | README §D2, *A finite conversion…*; *Exact starts, cuts and transfer* | None found | Paper proof of the two-sided finite comparison for each pair family separately, with an O(log *N*) cut cost. |
| **D2** bounded-gap section criterion | ACCEPT | README §D2, *A weaker target…* | None found | Paper proof. For each sign separately, positive lower defect density holds if and only if there are *H* and η with this property: every late run of *H* levels contains one section of model loss at least η*L*<sub>*k*</sub>. |
| **D2** shifted-start negative control | ACCEPT | README §D2, *Shifted-start negative control* | None found | Paper proof plus a finite check for *k* = 3…8. Cycle membership and the residue class mod 8 cannot force any saving on a prefix of proportion → 1/2. The complete-section estimate for the actual starts remains **Open**. |
| **Checker** `check.py` / `inputs.json` / `expected_output.txt` | ACCEPT WITH MINOR REVISIONS | README *Finite certificate and replay* | No mathematical failure. The replay fails byte-for-byte from a CRLF checkout, at byte 66. | Finite certificate. Byte-identical on Hail under `-I -B` and `-I -B -O`. The published counts are reproduced independently. |
| **Lean** three candidate signatures | ACCEPT WITH MINOR REVISIONS | README *Wave 3 interfaces* | None. All three statements are true as typed. | Open formalization targets, uncompiled. Each statement is true and its proof route is clear. |

No claim is REVISE or REJECT.

## 1. D1 · Joint tails

### 1.1 (3) ⇒ (1): the common obstruction

Suppose *r*₀ + Σ *r*<sub>*i*</sub>*X*<sub>*i*</sub> = 0 with rational coefficients not all zero. Some *r*<sub>*i*</sub> with *i* ≥ 1 is nonzero, since otherwise *r*₀ = 0 as well. Clearing denominators gives a nonzero integer row *h* with *h*·*X* ∈ ℤ, so *h*·(*b*ⁿ*X*) ∈ ℤ for every *n*. Then *K*, *S*<sub>*d*</sub> and every *mS*<sub>*d*</sub> lie in ker(*h*). The map *h* : Tᵈ → T is surjective, so some point *w* has *h*·*w* = 1/2. For *z* in the kernel, the triangle inequality gives 1/2 ≤ ‖*h*‖₁·‖*w* − *z*‖<sub>∞</sub>. With the strict definition of ε-dense, ε = 1/(2‖*h*‖₁) therefore fails for **every** *m*. The example (*x*, *x* + 1/3) is correct. The row (−3, 3) gives the integer 1, while the primitive row (−1, 1) gives 1/3, whose kernel is not forward-invariant. So the README is right that the denominator has to be kept.

### 1.2 (1) ⇒ (2)

Projection commutes with the limit set by compactness. Let *P* be a finite limit set of a scalar orbit. Successors give *bP* ⊆ *P*. Convergent subsequences of predecessors give *P* ⊆ *bP*. So ×*b* permutes *P*, every point of *P* is periodic and hence rational. Write *e*<sub>*n*</sub> for the signed error to the nearest point of *P*. Once |*be*<sub>*n*</sub>| is below half the minimal spacing and below 1/2, we get *e*<sub>*n*+1</sub> = *be*<sub>*n*</sub>, and *e*<sub>*n*</sub> → 0 then forces *e* = 0 from that time on. So *h*·*X* is rational, which contradicts (1). The convention of spacing 1 for a singleton is the right one. The aside "*K* is finite exactly for rational *X*" also holds, using the coordinate projections.

### 1.3 (2) ⇒ (3): thinning, rank loss, shared multiplier, mesh

- **Mesh.** Take an ε/3-net and tents of integral *I*<sub>*c*</sub>, each approximated by a trigonometric polynomial *P*<sub>*c*</sub> within *I*<sub>*c*</sub>/4 (product Fejér kernels, so the integral is 1). Suppose |μ̂(*h*)| ≤ τ on *F*, with τ·Σ\|coefficients\| < *I*<sub>*c*</sub>/4. Then ∫tent dμ ≥ (*I* − *I*/4) − *I*/4 − *I*/4 > 0. The support meets every closed ε/3-ball around a center, so every point is within 2ε/3 < ε. Using |μ̂(−*h*)| = |μ̂(*h*)| for real measures, the argument is correct.
- **Rank loss.** Any sequence on T has a constant or an injective subsequence. If *qh* = Σ *a*<sub>*g*</sub>*g* with every *g* constant, then *q*(*h*·*x*) is constant, so *h*·*x* takes at most *q* values. That contradicts injectivity. So *h* lies outside span<sub>ℚ</sub>(constant rows), and the rank drops strictly at each stage. At most rank(*F*) ≤ *d* sequences are needed, and padding with point masses from *K* does no harm.
- **Shared multiplier.** μ̂<sub>*m*</sub>(*h*) is a product of averages of modulus ≤ 1. The bound uses **one** factor, and nowhere averages a product as if the factors were independent. The diagonal contributes 1/*n*. The off-diagonal terms satisfy |Σ<sub>*m*∈*I*</sub> e(*mθ*)| ≤ 1/(2‖θ‖) uniformly in the start of *I*. Chebyshev's inequality and a union bound give limsup ≤ \|*F*\|/(*nτ*²) for upper Banach density, and letting *n* → ∞ proves (3). The mesh is fixed first, then *M* → ∞, then *n* → ∞. This is the order the dispatch requires.
- **Two coordinates and torsion.** Two independent constant rows confine the sequence to a fiber of size |det|, which is impossible. The proportional and torsion cases are therefore covered by at most two samples. The `torsion` rows of the checker are a correct finite illustration. With a full period, the mean square equals the collision count divided by *n*². The product sample is never worse than either factor.

### 1.4 The uniform rate

I reconstructed each ingredient and found no gap.

- **Packing.** Let *P* = *h*·*K* be infinite with *bP* ⊆ *P*. Suppose the number of base-*b* cells *P* meets at length *k* + 1 equals the number at length *k*. Then each realized *k*-prefix has a unique next digit. Applying the shift (×*b*, which keeps us in *P*) shows that the first *k* digits determine the whole greedy expansion, so |*P*| ≤ *b*<sup>*k*</sup>. Hence *P* meets at least *k* + 1 cells, and the cyclic non-neighbor greedy step gives ⌈(*k*+1)/3⌉ points that are *b*<sup>−*k*</sup>-separated.
- **Pool.** Suppose a maximal greedy selection has fewer than *n* points. Then fewer than \|*F*\|*n* open slabs {‖*g*·*x* − *g*·*y*‖ < δ} cover the pool, so the largest slab keeps at least a 1/(\|*F*\|*n*) share of it. Its row lies outside span(*G*), so adjoining it raises the rank of *G* by one. If *h* becomes spanned by *G* through the fixed relation *qh* = Σ *a*<sub>*g*</sub>*g*, then *q*(*h*·*x*) lies within *Bδ* of a fixed point. So *h*·*x* lies in *q* arcs of length 2*Bδ*/*q* < *b*<sup>−*k*</sup>, each containing at most one separated point, and the pool has at most *B* points. Since *G* ⊆ *H* has rank at most *s*, there are at most *s* ≤ *d* selections. The *s*-th is the one the contradiction excludes, so the condition (*k*+1)/3 > *B*(\|*F*\|*n*)<sup>*d*</sup> is exactly what the argument needs.
- **Rate.** With δ = *M*<sup>−1/2</sup> and *k* = ⌊log<sub>*b*</sub>*M*/3⌋, the condition 2*Bδ* < *b*<sup>−*k*</sup> holds for large *M*. Since Δ ≥ δ, the exceptional fraction is at most (\|*F*\|/τ²)(1/*n* + 1/(2√*M*)) with *n* ≍ *k*<sup>1/d</sup>. *F*, τ and *B* depend only on (*d*, ε), and *M*₀ only on (*b*, *d*, ε). The tuple enters only through the fact that its projections are infinite. So the claimed uniformity over independent tuples holds, and so does uniformity over the start of the interval.
- The finite-horizon inequality *m d b*<sup>*T*</sup>‖*h*·*X*‖ + ε‖*h*‖₁ ≥ 1/2 is correct, since ‖*b*<sup>*t*</sup>*z*‖ ≤ *b*<sup>*t*</sup>‖*z*‖. So is the remark that rational rescaling by *b*<sup>−*R*</sup> delays any finite horizon.

*Optional clarifications, not required:* state *M*₀(*b*, *d*, ε) explicitly, and say that at most *s* slab selections happen per stage, the last of which is the excluded one. The proof already contains both points implicitly.

### 1.5 Sharpness, monomials and sources

- **Axis control.** `sparsePlace j k = 2^(d·k + j + 1)` (L1708) puts ones only at these positions. Each *X*<sub>*j*</sub> is transcendental, so each *T*<sub>*j*</sub> is infinite. Consecutive occupied positions in the union have gaps of at least 2<sup>*e*</sup> → ∞. The case split on the distance to the next occupied digit gives exactly *K* = {0} ∪ {*b*<sup>−*l*</sup>*e*<sub>*j*</sub> : *l* ≥ 1}. A sum of *r* < *d* axis points has some coordinate zero for every *m*, so the all-halves point is at distance 1/2. The README is right to label this description a Paper proof and not part of the Kernel-verified GF-560, which concerns recurrent columns.
- **Monomials.** 1, *x*, …, *x*<sup>*d*</sup> are ℚ-independent if and only if no nonzero rational polynomial of degree ≤ *d* vanishes at *x*. For finite monomial lists, algebraic independence is equivalent to all such lists being independent. No independence of a named constant is asserted.
- **Kelly–Lê v1.**
  - Theorem 1 uses a general homomorphism Tᴺ → Tᴸ.
  - Theorem 2, condition (2a), asks for ℚ-independent columns of the nonconstant part, and (2b) is a compatibility condition on *A*₀. For *A*(*x*) = *xI*<sub>*d*</sub> both hold, (2b) trivially because *A*₀ = 0. The conclusion is ε-density in a translate of a subtorus *T*(*X*, *A*), which is nontrivial, closed and connected by their definition.
  - Theorem 3 bounds the cardinality threshold *k*(ε; *L*, *N*, *A*).
  - For *d* > 1 the product matrix *x*[*I*<sub>*d*</sub> ⋯ *I*<sub>*d*</sub>] has repeated columns and fails (2a).
  - Proposition 3 (statement p. 8, proof p. 9) yields infinitely many points of *X* on one affine integer hyperplane. The overbar is lost in the PDF text layer, so I took "full rank of the nonconstant part" from the proof, which uses ℚ-independence of the columns of the transposed nonconstant part to get *d̃* > 0. The README's paraphrase agrees with that use.

  All the README's descriptions are accurate.
- **Alon–Peres.**
  - Corollary 4.2 (printed p. 14) assumes γ > δ > 0, sufficiently large *k* and *k* distinct points, and bounds the upper Banach density of {*n* : disc(*nX*) > *k*<sup>γ−1/2</sup>} by *k*<sup>−δ</sup>. Choosing γ < 1/2 is admissible.
  - Their ε-density is defined by intervals of length ε, so "their ε measures interval length" is correct.
  - Corollary 7.2 (p. 26) is Mahler's theorem for an irrational scalar and integer base *b* > 1. The remark on p. 27 gives density one for the multipliers under which every digit recurs.

  The README's descriptions are accurate, and its warning that separate marginal density does not give joint coverage is apt.

## 2. D2 · Mode 1 on the ternary Stoneham orbit

### 2.1 Finite conversion

Let *V* = 1 − σcos(2π*x*), so *V* = 1 − cos(2π·dist(*x*, *a*)) with *a* = 0 or 1/2. Tripling fixes both centers mod 1, which gives *V*<sub>*n*+1</sub> = *V*<sub>*n*</sub>(1 + 2*c*<sub>*n*</sub>)² by expanding *T*₃. On allowed pairs the distance is ≤ 1/9 or ≤ 1/18, so *c* ≥ cos(2π/9) > 3/4 and *V*<sub>*n*+1</sub> ≥ 6.25 *V*<sub>*n*</sub>. I checked the two numeric facts directly: *T*₃(3/4) = −9/16 < −1/2 and *T*₃(19/20) = 0.5795 > 1/2.

The cubic 5 − 9*c* + 4*c*³ has maximum 5 + 3√3 at *c* = −√3/2 (*f*(−1) = 10 < 10.196). Telescoping gives 5*W* ≤ (5 + 3√3)*D* + *V*<sub>*v*</sub> − *V*<sub>*u*</sub>. On defects *V* > 1 − cos(π/9) > 1/20, which gives *D* ≤ 20*W*. The weak inequalities cover both endpoints of each half-open cylinder. The pair convention, start *n* reading positions *n* + 1 and *n* + 2, agrees with `wordCount`/`otherWordCount` in `SimpleNormalityKernel.lean` (⌊9·{3ⁿ*x*}⌋). It also agrees with `ternaryOuterPairRate`/`ternaryMiddlePairRate` in `DigitRecurrenceConsolidation.lean`.

### 2.2 Starts, cuts, carries and words

- *A*<sub>*k*+1</sub> = 1 + 3*Q*<sub>*k*</sub>²*A*<sub>*k*</sub> follows from *d*<sub>*k*+1</sub>/*d*<sub>*k*</sub> = 3*Q*<sub>*k*</sub>². Since *r*<sub>*k*</sub> = *k* + ⌊log₃*Q*<sub>*k*</sub>⌋ ≥ *k*, the residue *R*<sub>*k*</sub> is well defined and 3ⁿ*P*<sub>*k*</sub> ≡ 3<sup>*n*−*r*<sub>*k*</sub></sup>*R*<sub>*k*</sub>/*Q*<sub>*k*</sub> on section *k*.
- The tail satisfies α − *P*<sub>*k*</sub> < 2/*d*<sub>*k*+1</sub>. The scaled tail summed over a full section is < 3<sup>*r*<sub>*k*+1</sub></sup>/*d*<sub>*k*+1</sub> ≤ 1, so cosine Lipschitz continuity gives a cost ≤ 2π per section, clipped or not. Both displayed bounds on *D*<sub>σ</sub>(*N*) follow, and J = O(1 + log *N*). The asymptotic conditions limsup *C*/*N* < 1 for the outer family and liminf *C*/*N* > −1 for the middle family are exactly what is needed, and a gap η gives lower density ≥ 5η/(5 + 3√3).
- **Carry.** 3ˢ*P*<sub>*k*+1</sub> lies on the grid of step 1/*Q*<sub>*k*+1</sub> because *s* ≥ *k* + 1. Its omitted tail is < 2*d*<sub>*k*+1</sub>/*d*<sub>*k*+2</sub> = 2/(3*Q*<sub>*k*+1</sub>²) < 1/*Q*<sub>*k*+1</sub>, so the floor equals *U* + 1{{3ˢ*P*<sub>*k*</sub>} + 3ˢ/*d*<sub>*k*+1</sub> ≥ 1}.
- **Word bookkeeping.** Pairs that lie entirely inside the switched suffix are replaced exactly (22 → 00). The only non-exact pairs per section are the pivot's two neighbors, the pair that enters the switched suffix and the seam pair, so ≤ 4 per section suffices. This is consistent with GF-417.

### 2.3 Bounded-gap section criterion

Section losses are nonnegative and ≤ 2*L*<sub>*k*</sub>, *r*<sub>*k*+1</sub>/*r*<sub>*k*</sub> → 3 and *L*<sub>*k*</sub>/*r*<sub>*k*</sub> → 2.

- **Sufficiency.** One of the *H* preceding complete sections has length ≥ *c*<sub>*H*</sub>*N*, and an unfinished section adds nonnegative loss.
- **Necessity.** Negating with η = 1/*H* gives late runs whose loss is ≤ *N*/*H*. The earlier prefix costs ≤ 2·2<sup>−*H*</sup>*N* once the endpoint ratios exceed 2, and the true and model sums differ by only 2π*J* = o(*N*). With *D* ≤ 20*W*, lower density zero follows.

The quantifiers (∃*H*, η, ∀ late runs, ∃*k*) are stated correctly, and the two signs may use different witnesses. The bounds 8*z*² ≤ 1 − cos(2π*z*) ≤ 2π²*z*² (Jordan's inequality and sin *t* ≤ *t*) make the integer reformulation valid. Upper discrepancy below one, via `ternary_discrepancy_le_pair_rates` (L840), is correctly labelled **Conditional** for α.

### 2.4 Shifted-start control

*A*<sub>*k*</sub> ≡ 1 mod 8, and by lifting the exponent *v*₂(3ˡ − 1) = 2 + *v*₂(*l*) for even *l*. So ⟨3⟩ mod 2<sup>*e*</sup> (*e* = 3<sup>*k*</sup> ≥ 3) is exactly the classes 1 and 3 mod 8, and it has order *Q*/4. Hence *u* = *R*<sub>*k*</sub> mod 8 and *Q*/2 + *u* lie in the cycle of *R*<sub>*k*</sub>, since 8 divides *Q*/2. For *i* < *j* = ⌊log₃*Q*⌋ − 3, the distance satisfies 3ⁱ*u*/*Q* ≤ 3<sup>*j*</sup>/*Q* < 1/27, so every pair is 00, or 11 for the middle start. The loss is ≤ 2π²·(1/27)²·9/8 ≈ 0.030 < 1, the true perturbation is ≤ 2·3<sup>*j*−*L*<sub>*k*</sub></sup>, and *j*/*L*<sub>*k*</sub> → 1/2.

The two-digit-buffer remark also reproduces: at level 3 (*u* = 3), 2²⁶ + 3¹⁵ = 81,457,771 over 2²⁷ gives ⌊9*y*/*Q*⌋ = 5. The control rules out only arguments that use cycle membership and the residue class mod 8. The README says this correctly and leaves the actual-start estimate **Open**.

## 3. Checker

**Soundness of `check.py`.**

- The Machin partial sums have the correct parity: an even number of terms gives a lower bound and an odd number an upper bound.
- `cos_bounds` reduces to θ ∈ [0, π], encloses each Taylor term with outward floors and ceilings, and adds ±1 for the remainder θ³²/32! < 4³¹/31! < 1/*S*, which the `require` guards.
- The true digits come from *P*<sub>9</sub> and *P*<sub>9</sub> + 2/*d*<sub>10</sub>, which sandwich α, and `head` is equal at both ends.
- The true phases are truncated at 40 ternary digits, with error 2π/3⁴⁰ < 1/*S*, guarded by `2*PH < den`.
- The carry formula is compared with `head` itself, and the stitched digits with the digits of *U*.
- Every check is a `require` that raises `ValueError`, so `-O` cannot disable any of them.

**Independent recomputation.** This was a separate script using exact integers with a 60-digit guard and *P*<sub>10</sub> as the lower end. For *N* = 12,427 it gave outer 9,712, middle 11,051 and a float cosine sum of −44.3805861, inside the published enclosure [−44.380586259, −44.380585942]. True and stitched digits differ exactly at positions 55 (a pivot, carry with empty suffix), 157–158 and 12,426–12,427, which agrees with the section rows. With the README's *J* = #{*k* : *r*<sub>*k*</sub> < *N*}, the worst signed word error over all prefixes is 4, a fraction 0.15 of 4(*J* + 1). The worst |*C*<sub>true</sub> − *C*<sub>model</sub>| is 0.205·2π*J*, and the model-form two-sided inequality of §2.2 has no violation at any prefix.

**Minor revisions.**

1. *Tolerance documentation.* The checker tests a weaker tolerance than the README's paper bounds. It uses `4*(joins+1)`, where `joins` = #{*k* ≤ 9 : *r*<sub>*k*</sub> ≤ *N*}, which is ≥ *J*. For the transfer it uses 7(joins + 1) in place of 2π*J*. Both are conservative and the sharp forms hold, as above, but the certificate text should name the tolerances actually checked, or the checker should tighten them.
2. *Replay hygiene.* On a Windows checkout with `core.autocrlf=true`, `git archive` and the working tree both produce CRLF copies. `cmp plain expected_output.txt` then fails at byte 66 although the content is identical. The README's "LF reference" anticipates this. A `.gitattributes` rule `notes/phase81/Joint/expected_output.txt text eol=lf`, or replay instructions using `git -c core.autocrlf=false archive`, would prevent false mismatches. I did not edit either file, since this review is limited to `reviews/phase81/D-review.md`.

## 4. Lean signatures (Open, uncompiled)

- `finite_projection_of_scaled_constant` is true. {*y* ∈ AddCircle 1 : *q*•*y* = *c*} has exactly *q* elements, and `q • p x` with *q* : ℕ is well typed. This is the right finite-torsion lemma for the rank-loss step.
- `ternary_loss_telescope` is true as stated. The telescope is 5Σ*V* + *V*₀ − *V*<sub>*N*</sub> = Σ(6*V*<sub>*i*</sub> − *V*<sub>*i*+1</sub>), and no sign hypothesis on *V* is needed.
- `ternary_outer_mode_one` is true. `shift 3 x i = Int.fract (3^i * x)` and cos has period 1 in the phase. *N*·`otherWordFreq` = `otherWordCount` for *N* > 0, and *V*<sub>*N*</sub> − *V*₀ ≤ 2. The middle variant with "+" and `ternaryMiddlePairRate` is also true. Both rates are exposed definitions in `NormalityChecker.DigitRecurrenceConsolidation`, which uses `@[expose] public section`.
- *Minor.* `hN : 0 < N` is redundant, since both sides are fine at *N* = 0 because Lean defines *x*/0 = 0. It is harmless and may be kept for readability. The binder name `α : Type*` in the first signature clashes visually with the Stoneham α. Consider renaming it `ι`.

## 5. Hail replay receipt

The committed LF blobs were sent with `git -c core.autocrlf=false archive 63f7735d… notes/phase81/Joint | ssh -o BatchMode=yes hail …`. The remote side ran in `mktemp -d /tmp/p81drev.XXXXXX` with `trap 'rm -rf "$D"' EXIT`. `~/wave3b-timing` was not touched and WSL was not used. Python 3.14.4, Linux 7.0.0-43-generic x86_64, finished 2026-12-21 03:44 UTC.

| Item | Result |
|---|---|
| `check.py` SHA-256 (blob) | `254db6005999930f6fff14227bff62027b5a720b98230248f552b8ed1cb48ddc` |
| `inputs.json` SHA-256 | `059304418e8b5ddd2c57dd9d92aae7d6049538209a9363369812f40a7b08cd55` |
| `expected_output.txt` SHA-256 | `da707f2fe2abffe88bc9b27db7096d0ad525b1d20de1d5d0b6cd7c4e6a5972e5` |
| `python3 -I -B check.py >plain` | exit 0 |
| `python3 -I -B -O check.py >optimized` | exit 0 |
| `cmp plain optimized` | identical |
| `cmp plain expected_output.txt` | identical (1,091 bytes) |
| `cmp optimized expected_output.txt` | identical |
| SHA-256 of `plain` and `optimized` | `da707f2fe2abffe88bc9b27db7096d0ad525b1d20de1d5d0b6cd7c4e6a5972e5`, equal to the README's value |
| Temporary directory after exit | removed, with no `/tmp/p81drev.*` left |

An earlier attempt, which shipped the CRLF working-tree copies, gave the same output hash but `cmp` failed at byte 66 against the CRLF `expected_output.txt`. That failure is the hygiene issue in §3. It is not a change in output.

## 6. Summary for the coordinator

D1 holds as a Paper proof, and so do its uniform rate, the shared-multiplier Fourier step, the rank-loss thinning, the torsion and dependent-frequency handling, and the sharpness of *d* summands on the axis control. D2 holds as a Paper proof of a reduction: two separate one-sided mode-1 inequalities, an O(log *N*) charge for overlapping and incomplete sections, and a bounded-gap criterion that is necessary and sufficient. The shifted-start control is correct. The required complete-section saving for the actual starts of α<sub>2,3</sub> remains **Open**. Ternary simple normality, strict upper discrepancy (Conditional even given both tests) and EOP-01 are unchanged. The finite certificate replays byte-identically. Only documentation-level revisions are requested.

Cross-model review is not independent human peer review.
