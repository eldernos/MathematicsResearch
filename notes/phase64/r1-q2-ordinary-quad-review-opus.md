# Phase 64 R1-Q2 · Referee report on the ordinary-quadratic note

**Referee:** R1-Q2 (Claude Opus 5.5), cross-provider referee of Team Q2 (Sol 6.2).
**Audited:** [w1-q2-ordinary-quad-sol.md](w1-q2-ordinary-quad-sol.md), [phase64_w1_q2_ordinary_quad_sol.py](../../scripts/phase64_w1_q2_ordinary_quad_sol.py), cross-checked against [Phase63QuadraticOvershoot.lean](../../NormalityChecker/Phase63QuadraticOvershoot.lean), [Phase57QuadraticFamily.lean](../../NormalityChecker/Phase57QuadraticFamily.lean) and [Paper P v1.0 source](../../papers/candidate-p-quadratic-binary-ones-short-v1/paper.tex).
**Worktree:** `research/phase-64-classical-digit-laws`, base `eb07a77d` (w1-q2 files are untracked).

Cross-model review is not independent human peer review. Nothing below upgrades an evidence label.

## Verdict

**Accept with minor revisions.** I found no mathematical error in the uniform *N*<sup>1/4</sup>/44 monic reduction, the bit indexing, the conjugate complement identity or the incidence-family algebra. The proposed Lean wrapper compiles verbatim. It depends only on `propext`, `Classical.choice` and `Quot.sound`, and has no `sorry` (details in §1.4). The script replays deterministically and matches both claimed hashes. Two scope items need rewording before the note is cited, and the "Appendix B" reference does not resolve.

| Severity | Count | Items |
|---|---:|---|
| Critical | 0 | none |
| Major | 2 | M1 nonexistent "Appendix B"; M2 the integer family's actual relation to the Phase 63 input |
| Minor | 5 | m1–m5 |
| Note | 5 | n1–n5 |

## 1. Uniform monic reduction, checked from scratch

### 1.1 Translation algebra (correct)

Let *x*′ < *x* be the roots of X² − *s*X + *p*, irreducible over ℚ, with Δ = *s*² − 4*p*, *a* = ⌊*x*⌋, *y* = *x* − *a*, *B* = 2*a* − *s* and *C* = *sa* − *a*² − *p*.

- **Δ ≥ 5.** Δ ≡ *s*² ≡ 0 or 1 (mod 4). Real irrational roots need Δ > 0 and nonsquare. The positive values below 5 in these classes are 1 and 4, both squares. ✔
- **Quadratic for y.** (*x* − *a*)² + (2*a* − *s*)(*x* − *a*) = *x*² − *sx* + *sa* − *a*² = *sa* − *a*² − *p*, using *x*² − *sx* = −*p*. ✔
- **B > 0.** Since *x* = (*s* + √Δ)/2, we get *B* = 2*x* − *s* − 2*y* = √Δ − 2*y* > √5 − 2 > 0, and *B* is an integer. ✔
- **1 ≤ C ≤ B.** *C* = *y*(*y* + *B*) ∈ (0, *B* + 1) is an integer. ✔
- **Δ = B² + 4C.** *B*² + 4*y*² + 4*By* = (*B* + 2*y*)² = Δ. Hence Δ = 5 forces *B* = *C* = 1, and *B* ≥ 2 forces Δ ≥ 8. ✔
- **Sign cases.** None of the steps uses a sign of *s*, *p* or *a*. For (*s*, *p*) = (−3, 1), *x* = (−3 + √5)/2 ≈ −0.382, so *a* = −1 and *B* = *C* = 1. ✔ *s* = 0 forces *p* < 0 with −*p* nonsquare, and *p* = 0 is reducible. ✔

The kernel already proves the same conclusions without discriminants: `root_translate_positive` ([Phase57QuadraticFamily.lean:70](../../NormalityChecker/Phase57QuadraticFamily.lean#L70)) gives 0 < fract *x* < 1, 0 < *B*, 0 < *C* ≤ *B* and the translated equation, for any irrational *x* satisfying Vieta. The discriminant audit is therefore an independent paper cross-check, as the note says.

### 1.2 Independence of 1/44 from (s, p) (confirmed)

In `monic_unbounded` ([Phase63QuadraticOvershoot.lean:1154](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L1154)) the literal `/44` is fixed. *B* and *K* enter only through the scale *m* > max(10¹⁶, 10⁶*B*, 10⁶*K*). They are used in `no_flat_profile` for the carry allowance (8 + 2*B*)·3*q*² + 2*B* + 5 ≤ *q*³/1000 and in the cutoff bound *K* ≤ *q*/10⁶. Arithmetic checked by hand:

- 2<sup>1/4</sup> ≈ 1.1892 < 119/100.
- 119/4400 + 10⁻⁶ ≈ 0.0270464 < 17/625 = 0.0272.
- (8 + 2*B*)·3*q*² ≤ 24*q*³/10¹⁶ + 6*q*³/10⁶ ≪ *q*³/1000.

The constant is uniform over the whole family. The threshold, and hence the witness cuts, depend on the polynomial. The note states both correctly. The leading term `sqrt (8*n/π)` appears literally in `shifted_monic`, so no conversion through `leadingConstant` is needed at the wrapper level.

### 1.3 Bit indexing (exact)

`wordCount 2 1 z 1 N` counts *n* ∈ `range N` with ⌊2·`shift 2 z n`⌋₊ = 1, where `shift 2 z n` = `Int.fract (2^n * z)` = 2<sup>*n*</sup>*z* − *F*<sub>*n*</sub>. The argument 2<sup>*n*+1</sup>*z* − 2*F*<sub>*n*</sub> lies in [0, 2). Its natural floor is *F*<sub>*n*+1</sub> − 2*F*<sub>*n*</sub> = *a*<sub>*n*+1</sub>(*z*), exactly Paper P's *a*<sub>*j*</sub> at *j* = *n* + 1. Starts 0, …, *N* − 1 are therefore positions 1, …, *N*, so `wordCount 2 1 x 1 N` = *C*<sub>1</sub>(*N*; *x*). The Lean identity `binaryOnes_eq_one_count` and `binaryCoefficient` (index 0 ↦ 0, *n* + 1 ↦ `wordAt 2 1 y n`) agree with this.

Integer translation cancels (`shift_fract_phase`). In `shifted_monic`, *n* ≥ *N* and `wordCount` > *N* ≥ 0 force *n* ≥ 1, which matches Paper P's positive cuts.

Conjugate: ⌊2<sup>*n*</sup>*x*′⌋ = 2<sup>*n*</sup>*s* − ⌊2<sup>*n*</sup>*x*⌋ − 1 by irrationality, for every *n* ≥ 0. Differencing gives *a*<sub>*j*</sub>(*x*′) = 1 − *a*<sub>*j*</sub>(*x*), so *C*<sub>0</sub>(*N*; *x*′) = *C*<sub>1</sub>(*N*; *x*). ✔ This matches Paper P §3, which already notes this and says the reflected orientation (linear coefficient −(*B* + 2)) is not covered.

### 1.4 Lean wrapper: compiled by the referee

`shifted_monic` is `private` at line 1198 of a `module` file. A wrapper therefore has to live in the same file, as the note proposes. The types match: with `(r := 0)` each hypothesis has the form `(2:ℝ)^0 * x …`, and `simpa only [pow_zero, one_mul]` closes it from `hx`, `hlt`, `hs` and `hp`. The conclusion is syntactically identical to the wrapper's goal.

**Referee check (Finite certificate of compilation, not an in-tree build).** I made a scratch copy of the Phase 63 file. On LF normalization it is byte-identical to Hail's built `3ef63df1` copy, SHA-256 `708ac9a4…5b00`. I inserted the wrapper verbatim immediately before the docstring of `dyadic_binaryOnes_overshoot_quarter` and appended `#print axioms`. I compiled it with `lake env lean` (Lean v4.36.0) on Hail against the `3ef63df1` build tree `~/phase38-full-gate`.

- Exit 0, no errors or warnings, no `sorry`.
- Axioms: `[propext, Classical.choice, Quot.sound]`.
- The scratch file was then removed from Hail.

This does not replace `lake build`, `Audit.lean` or `leanchecker` on the committed tree. Until those run, "Lean-supported paper proof" remains the correct label for the family statement.

## 2. Paper P v1.0 against prospective v2.0

I checked the table against `paper.tex`, `metadata.toml` (version 1.0, published 2026-12-12, `lean_commit 3a5340bc`) and the Phase 63 Lean.

- v1.0 Theorem B is √(8*N*/π) + *N*<sup>1/10</sup>/480, with the quantifier "every *M* ≥ 1, some *N* ≥ *M*". ✔
- The v1.0 carry lemma is *L*<sub>*I*</sub> ≤ 3(*V*<sub>*I*</sub> − 2|*I*|) + 2*A*. ✔
- The O(*N*<sup>3/5</sup>) defect, saturation and *η* = (40√3)<sup>−4/5</sup> > 1/30 match `\S{sec:excess}`. ✔
- The v2 identity 2·`columnExcess` = `intervalDefect` + `binaryPairs` − 2*n* is the `he` step of `column_balance`. ✔
- `row_one_excess` gives *q*³/4 < `columnExcess a (2X)` with *X* = *q*⁴, which is *A*(2*X*) > *X*<sup>3/4</sup>/4. ✔
- Implication of old B by new B: (*N*<sup>1/4</sup>/44)/(*N*<sup>1/10</sup>/480) = (480/44)*N*<sup>3/20</sup> > 1 for *N* ≥ 1. ✔
- The scope boundaries are honest. The note does not claim positive lower density, a density, a larger limsup coefficient or the reflected zero count, and it keeps Theorem A and its certificate.

## 3. Incidence family (§§3–4)

### 3.1 Algebra checked

- **Cubic moment.** *t*³ = *Tt*² − *Pt* = *T*²*t* − *TP* − *Pt* gives *m*<sub>3</sub> = *T*²*m*<sub>1</sub> − *P*(*m*<sub>1</sub> + *Tm*<sub>0</sub>). ✔
- **Exceptional pairs.** *m*<sub>1</sub> + *Tm*<sub>0</sub> = (2*t* + *t*′)*v* + (*t* + 2*t*′)*v*′. Both coefficients vanish only if *t* = *t*′ = 0, using *q* > 3. ✔
- **Same-label exclusion.** A same-label pair with the same sum would give *P* = *t*², which contradicts the recovered unordered labels. ✔
- **Bad-degree bound.** At most *q* − 1 same-label partners plus at most one exceptional partner per other label, so ≤ 2*q*. ✔
- **Differences.** *v* = (*m*<sub>1</sub> − *t*′*m*<sub>0</sub>)/*d* and *v*′ = (*m*<sub>1</sub> − *tm*<sub>0</sub>)/*d*. I recomputed *m*<sub>3</sub>/*m*<sub>0</sub> after *u* = *z* + *w*/2 and got −2(*z*³ − *βz*) + const with *β* = (3*w*² + *d*²)/4. ✔ Equal values with *e*<sub>1</sub> = 0 force *e*<sub>2</sub> = −*β*, which is the conic *z*<sub>1</sub>² + *z*<sub>1</sub>*z*<sub>2</sub> + *z*<sub>2</sub>² = *β* with *q* ± 1 points. ✔ A cubic has at most 3 roots, so there are at most 3 starts, and distinct unordered triples give distinct *e*<sub>3</sub>. ✔
- **Integer embedding.** Coordinate digit sums lie in [0, 2*q* − 2] and digit differences in [−(*q* − 1), *q* − 1], so integer fibers and difference classes inject into modular ones. The probability bound is sound for *q* ≥ 7. The X/8 bound holds because (*q*/6)·Σ(2*q*)<sup>*j*</sup> ≤ (2*q*)⁴/12 · 2*q*/(2*q* − 1) < *X*/8. ✔
- **Incidence total.** "Incidence total ≤ 2*A*<sub>*V*</sub> + |*V*|" is the kernel-verified private `degree_sum`. ✔
- **Chain.** The chain 3*Q* ≤ … ≤ Σ*D*<sub>*j*</sub>·C(*j*, 2) is the public `reciprocal_transposition`. The intermediates *R* and *H* come from the paper argument in the Phase 63 exchange note, and the script checks them on the samples.

### 3.2 Is the unrestricted / profile-conditioned distinction exact?

Partly. The distinction is a real gap, but the note's two tiers leave out the middle tier that matters most for the method (see M2).

## 4. Script replay (independent)

Script SHA-256 is `28e42b2d…b888` (identical after CR stripping) and matches the note.

| Run | Exit | stderr | stdout bytes | stdout SHA-256 |
|---|---:|---:|---:|---|
| Windows CPython 3.13.13, `-I -B` | 0 | 0 | 959 | `256569f7…aad0` |
| Windows CPython 3.13.13, `-I -B -O` | 0 | 0 | 959 | `256569f7…aad0` (byte-identical) |
| Hail CPython 3.14.4, `-I -B -` (stdin) | 0 | 0 | 948 | `3c6cfdd1…bd27` |
| Hail CPython 3.14.4, `-I -B -O -` (stdin) | 0 | 0 | 948 | `3c6cfdd1…bd27` |

The 11-byte difference is the CRLF ending on the 11 output lines. Windows stdout with CR stripped hashes to the Hail value. No float literals, `float()` calls or true division appear. Arithmetic uses `int`, `Fraction` and integer `//`, and `Random(64)` uses only `randrange`. The reported counts check out: 3,433 pairs, 12 Δ = 5 cases (odd |*s*| ≤ 11), 5 sign classes, and 48 × 3,433 = 164,784 starts. The close excesses 4, 82, 197, 653 and 944 match the note. The carry-budget block samples only *b* ∈ {1, 2, 10²⁰}, which is illustrative; the kernel proves the general case.

## Findings

### Major

**M1. "Appendix B" does not exist.** The note's opening ("Appendix B gives the posted Paper P family…") and §1 ("the reduction as printed in Appendix B") cite an Appendix B. Paper P v1.0 has only Appendix A (the Fourier test), and no "Appendix B" containing this reduction exists in `papers/`, `notes/phase63` or `docs/`. Since the evidence label rests on this citation, the reader cannot locate the claimed proof. *Fix:* cite the note's own §1 together with the Lean lines, or name the prospective v2 appendix explicitly as not yet written.

**M2. The integer family does not realize the bottleneck of the Phase 63 input.** Phase 63's `excess_count` takes the close-pair surplus *C*<sub>*l*</sub> − 2*l* as input, not *Q*<sub>*l*</sub>, and *C*<sub>*l*</sub> − 2*l* ≤ *Q*<sub>*l*</sub>. In the §4 family, |*V*| = *q*(*q* − 1), so *C*<sub>*l*</sub> ≤ C(|*V*|, 2) < *q*⁴/2 = *X*/32 < 2*l* at *l* = ⌊*X*/8⌋. The surplus is therefore strictly negative, not merely "need not be positive" as §4 puts it. The family shows that the *Q*-to-*A* chain (3*Q* ≤ 2*R* ≤ 2*H* ≤ Σ*D*<sub>*j*</sub>·C(*j*, 2) ≤ max-degree·(2*A* + |*V*|)/2) is tight up to constants at degree *X*<sup>1/4</sup>. It says nothing about the intermediate class with a linear surplus *C*<sub>*l*</sub> − 2*l* ≫ *X* and |*V*| ≍ √*X* but no full Abel profile. *Fix:*
- Replace "need not force positive *C*<sub>*l*</sub> − 2*l*" with the exact statement *C*<sub>*l*</sub> − 2*l* < 0.
- Qualify "realizes the fourth-root bottleneck in the unrestricted … inequalities" to "in the *Q*-input rectangle/incidence chain".
- List the surplus-conditioned tier as a separate open question.

Wording only; no claimed theorem changes.

### Minor

- **m1. Where the wrapper must go.** It can only be added to the receipted Phase 63 file because `shifted_monic` is private. That changes the Phase 63 module hash and its downstream oleans. The alternative is a new Phase 64 file built on the public `dyadic_binaryOnes_overshoot_quarter` and `root_translate_positive`. That route needs `shift_fract_phase` / `coefficients_fract` re-proved (≈ 10 lines), because they are private in both Phase 57 and Phase 63. The note mentions the alternative but not the privacy of `shift_fract_phase`.
- **m2. Notation clash.** In §2, *A* denotes cumulative column excess, while Paper P uses *A* for the carry allowance (8 + 2*B*)*S* + 2*B* + 5 and *V* for pair mass. Rename to avoid confusion in a v2 draft.
- **m3. Wording.** "The only square residues of *s* modulo 4" should read "squares modulo 4 are 0 and 1, so Δ ≡ *s*² ≡ 0 or 1".
- **m4. External source.** The Davis "quasi-Sidon" reference is a web page, not a refereed source, and the referee did not check it. Label it as such, or drop it if it plays no evidentiary role.
- **m5. Novelty of the family theorem.** The family theorem is essentially already in kernel-verified Phase 63: `shifted_monic` proves it for every monic irrational and is private only by packaging. The note should say the Phase 64 contribution is the public statement and the paper-level comparison, not a new proof.

### Note

- **n1.** The wrapper compiled under the referee's scratch check (§1.4). After an in-tree `lake build`, `Audit.lean` and `leanchecker` on Hail, the family statement could be relabelled Kernel-verified.
- **n2.** "Lean-supported paper proof", "Paper proof", "Finite certificate" and "Open" are used correctly. Finite tables are described as finite measurements.
- **n3.** The irreducible-polynomial corollary route (`quadratic_vieta (A := 1)` and `irrational_of_irreducible_monic_quadratic`, both public in Phase 57) exists as described at Phase58SaturationEndpoint ≈ L1801–1808.
- **n4.** All linked line anchors resolve: Phase63 L1230 is the dyadic theorem, Phase57 L70 is `root_translate_positive`, and Phase58 L1801 sits in the irreducible wrapper's docstring region.
- **n5.** No benchmark-status change follows from this note, and none is claimed.

## Summary

The uniform 1/44 monic reduction, the bit indexing and the v1/v2 comparison are correct and honestly scoped. The wrapper compiles cleanly with standard axioms in a scratch build. The script is deterministic and matches both hashes with no floats. Before the note is cited, fix M1 (the dangling Appendix B) and M2 (state that *C*<sub>*l*</sub> − 2*l* < 0 for the family and add the missing surplus-conditioned tier). This referee report is a cross-model review, not independent human peer review.
