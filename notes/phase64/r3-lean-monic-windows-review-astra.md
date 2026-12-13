# R3 Lean referee report · Monic quadratics and moving windows

**Verdict — proved as written.** The larger root has the strict fourth-root overshoot at arbitrarily large cuts, and the smaller root has the same zero count at those cuts. For every real point in each integer base at least two, the exponent-one condition is equivalent to superlogarithmic deficit on every fixed proportional window. The quantitative theorem gives the stated ceiling coefficient for Euler’s number in every such base, including ten.

| Severity | Finding |
| --- | --- |
| Critical | None. |
| Major | None. |
| Minor | The helper comment at [lines 263–265](../../NormalityChecker/Phase64MonicQuadraticAndWindows.lean#L263) says “above” and omits the size guard. The theorem proves *W* ≥ *L* under the additional condition 2*L* + 1 < *N*. Equality is possible even with all guards, for example *b* = 2, *x* = *m* = *γ* = *L* = 0 and *N* = 2. Say “at least” and include the size guard. No proof depends on stronger wording. |
| Note | The real-valued `muStar` uses 0 for an empty admissible set. Equality to 1 is safe. Use `MuStarLE` for upper bounds, since a bare comparison with the sentinel can be misleading. |

## Part A · All five obligations passed

I compared [the module, lines 45–162](../../NormalityChecker/Phase64MonicQuadraticAndWindows.lean#L45) with [Q2 §1](w1-q2-ordinary-quad-sol.md#1-monic-reduction-and-the-digit-index) and [Paper P, lines 25–47](../../papers/candidate-p-quadratic-binary-ones-short-v1/paper.tex#L25). Write *H*(*N*) = √(8*N*/π) + *N*^(1/4)/44. Each overshoot means **for every natural cutoff M there exists N ≥ M with count strictly greater than H(N)**. The exponent is real. A zero cut cannot witness the strict inequality. Paper P v1 has the same indexing and a weaker excess term.

| Declaration | Hypotheses and conclusion checked |
| --- | --- |
| `monic_quadratic_binaryOnes_overshoot_quarter` (63) | Real *x′* < *x*, irrational *x*, integer *s,p*, *x* + *x′* = *s*, *xx′* = *p*. Overshoot for `wordCount 2 1 x 1 N`. |
| `monic_quadratic_binaryOnes_overshoot_quarter_of_root` (82) | Irrational real *x*, integer *s,p*, *x*² − *sx* + *p* = 0 and *s*/2 < *x*. Taking *x′* = *s* − *x* gives precisely the preceding conditions and conclusion. |
| `irreducible_monic_quadratic_binaryOnes_overshoot_quarter` (91) | Same real equation, integer coefficients and larger-root test. Irreducibility of the same polynomial over ℚ supplies irrationality by [Phase 57](../../NormalityChecker/Phase57QuadraticFamily.lean#L1942). Same ones bound. |
| `conjugate_wordCount_zero_eq` (145) | Every irrational real *x*, every integer *s*, every natural *N*, including 0. Zeros of *s* − *x* equal ones of *x* exactly. No quadratic assumption. |
| `monic_quadratic_conjugate_binaryZeros_overshoot_quarter` (155) | Same hypotheses as line 63. The proof reuses its witness for `wordCount 2 1 x' 0 N` with the identical strict bound. |

**Index and reduction.** [Shift](../../NormalityChecker/Basic.lean#L15) and [wordCount](../../NormalityChecker/SimpleNormalityKernel.lean#L69) give digit ⌊2{2ⁿ*x*}⌋ = ⌊2ⁿ⁺¹*x*⌋ − 2⌊2ⁿ*x*⌋ at starts 0 ≤ *n* < *N*. The natural floor is exact on [0,2). These are positions 1 through *N*, invariant under integer shifts even for negative *x*. Irrationality excludes fractional parts 0 and 1/2 at every start, so replacing the fraction by its complement exchanges the bits.

[Phase 57](../../NormalityChecker/Phase57QuadraticFamily.lean#L70) gives *a* = ⌊*x*⌋, *y* = *x* − *a* in (0,1), *B* = 2*a* − *s*, *C* = *sa* − *a*² − *p*, 0 < *C* ≤ *B* and *y*² + *By* = *C*. The natural casts lose nothing. [Phase 63](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L1230) applies with *r* = 0, followed by `wordCount_fract`. The [leading constant](../../NormalityChecker/Phase57QuadraticFamily.lean#L25) is √(8/π). For Δ = 5 both (*s,p*) = (1,−1) and (−3,1) have *B* = *C* = 1. Their larger roots are φ and φ − 2 respectively, the latter with both roots negative and *a* = −1. Trace zero also works with (0,−2). There is no sign restriction on the original data.

## Part B · Definitions and both equivalences passed

[Lines 167–203](../../NormalityChecker/Phase64MonicQuadraticAndWindows.lean#L167) implement [Appendix C2](w1-lp-ln2-pi-opus.md#2-appendix-c2-audit-and-quantitative-form). For natural *b* ≥ 2 and real *x*, `radixDist` is δₚ = ‖(*b* − 1)*b*ᵖ*x*‖ by [distInt](../../NormalityChecker/SimpleNormalityKernel.lean#L90). `MuStarLE b x μ` requires, for every real ε > 0, eventually in natural *p*, δₚ ≥ *b*^(−(*μ* − 1 + ε)*p*). For positive distances this is precisely the eventual upper-bound formulation of the logarithmic limsup. A zero persists forever and rules out every finite bound.

The infimum set is bounded below by 1 even if unbounded above. When empty it gives 0 by `Real.sInf_empty`. If its infimum is 1, for each ε > 0 choose an admissible *μ* < 1 + ε and use its bound with slack 1 + ε − *μ*. Conversely admissibility at 1 attains the lower bound. Thus `muStar_eq_one_iff` is exact. For *x* = 0, `muStar b x ≤ 2` holds while `MuStarLE b x 2` fails. The quantitative theorem uses the latter predicate.

For fixed reals 0 < α < β, `movingDeficit` takes *m* = ⌈α*T*⌉ and *N* = ⌈β*T*⌉ − *m*. [Phase 63](../../NormalityChecker/Phase63DoublingWindowDiscrepancy.lean#L20) gives *W* = *N*(1 − *D*) for extreme interval discrepancy on precisely the integer starts in [α*T*, β*T*). The ceilings are ordered. *T* tends to infinity through naturals, so zero logarithms at 0 and 1 have no effect.

- **Forward (215–543).** Phase 63’s [minimizing arc](../../NormalityChecker/Phase63DoublingWindowDiscrepancy.lean#L131) and [span](../../NormalityChecker/Phase63DoublingWindowDiscrepancy.lean#L414) imply that *W* < *L* forces misses *M* < *L*, first hit *s* ≤ *M* and span *q* ≥ *N* − 1 − *M*. The guard gives *b*^*q* δₘ₊ₛ < *b*, contradicting the distance floor when *N* ≥ 2 + γ*m* + (1 + γ)*L*. For *L* = θ logᵦ *T*, 0 < θ < 1, the guards hold eventually if β > α(1 + γ), since *T*^θ log *T* = o(*T*). [Disjoint superadditivity](../../NormalityChecker/Phase63DoublingWindowDiscrepancy.lean#L751) sums the rounded geometric pieces. For any target *K*, fix *J* > max(2*K*,0) first, then take θ = 1/2 and γ = ((*β*/*α*)^(1/*J*) − 1)/2.
- **Converse (553–647).** Failure at some ε > 0 gives arbitrarily large *p* with δₚ < *b*^(−ε*p*). At *T* = *p*, α = 1, β = 1 + ε/2, [tail span](../../NormalityChecker/Phase63DoublingWindowDiscrepancy.lean#L239) gives *W* ≤ (1 + ε*p*/2)*b*^(−ε*p*/2) ≤ 1 eventually on these cuts. This contradicts divergence for that pair. Both `moving_window_div_log_tendsto_atTop_iff` and `muStar_eq_one_iff_moving_window` quantify over **every** fixed pair. Neither assumes irrationality.

### Independent rational check · Paper proof

Write *x* = *a*/*d* in lowest terms with *d* > 0. Strip from *d* all prime factors dividing *b*, leaving *u*. Then δₚ = 0 eventually iff *u* divides *b* − 1, by testing *d* ∣ (*b* − 1)*b*ᵖ. This includes zero, terminating rationals and nonzero fixed points such as 1/9 in base ten. Both exponent-one tests fail and [Phase 63, line 1544](../../NormalityChecker/Phase63DoublingWindowDiscrepancy.lean#L1544) gives *W* = 0 eventually for every pair.

Otherwise every δₚ ≥ 1/*d*, so both exponent-one tests hold. Consecutive orbit points have circular separation δₚ. A minimizing closed arc of length at least 1/*d* costs at least *N*/*d*. A shorter one misses at least one point per disjoint consecutive pair. Hence *W* ≥ min(*N*/*d*, ⌊*N*/2⌋), which grows linearly. For *b* = 2, *x* = 1/3 the two alternating points fit in an arc of length 1/3, giving exactly *W* = *N*/3 for *N* ≥ 2.

## Quantitative and Euler obligations passed

- [`moving_window_quantitative_liminf`](../../NormalityChecker/Phase64MonicQuadraticAndWindows.lean#L653) assumes *b* ≥ 2, *μ* > 1, `MuStarLE b x μ`, 0 < α < β and η > 0. It proves eventually *W* ≥ (*J* − η) logᵦ *T* for *J* = ⌈log(β/α)/log *μ*⌉ − 1. This is the liminf lower bound in eventual form. *J* is the largest integer strictly below the positive quotient, including at integer ties. Zero uses nonnegativity. For positive *J* the step ratio exceeds *μ* and θ = *J*/(*J* + η) gives *J*θ ≥ *J* − η.
- [`euler_distInt_lower`](../../NormalityChecker/Phase64MonicQuadraticAndWindows.lean#L810) gives ‖*qe*‖ ≥ 1/(8(4*K* + 7)*q*) for natural *q* > 0 and natural *K* with 4*q* < 2^*K*. The [denominator recurrence](../../NormalityChecker/GlobalArithmeticBounds.lean#L971), [adjacent determinant](../../NormalityChecker/ClassicalDigitObstructions.lean#L36) and [strict Padé error](../../NormalityChecker/ClassicalDigitObstructions.lean#L193) suffice. At the first denominator ≥ 4*q*, one of two consecutive integer residues is nonzero since the determinant is ±2. The error contributes less than 1/2, and the crossing denominator is at most (4*K* + 7)4*q*.
- `euler_muStarLE_two` (848) takes *q* = (*b* − 1)*b*ᵖ, *K* = *b*(*p* + 1) + 2. Then 4*q* < 2^*K* and the linear factor is eventually absorbed by *b*^(ε*p*). This proves the bound at 2 with **zero external arithmetic inputs**. The point is exactly `Real.exp 1`.
- `euler_moving_window_all_bases` (918) specializes to *J* = ⌈log₂(β/α)⌉ − 1 for every *b* ≥ 2, 0 < α < β and η > 0. `euler_moving_window_decimal` (948) substitutes 10 in both *W* and log₁₀ *T*, retaining log₂ in *J*. `euler_moving_window_of_double` (930) requires **β > 2α** for coefficient 1 − η. Ratios 2 and 4 give *J* = 0 and 1 respectively. No exponent-one conclusion for *e* follows.

## Verification and provenance

**Kernel-verified declarations.** I audited the working copy on `research/phase-64-classical-digit-laws`, base `eb07a77d9d351fa429bb405b2683a735d290884e`. The untracked module’s SHA-256 was `2c1eb0ba94f4831592025764ab836bfb50f4a8a31b4664d3331007aedd1402ed` locally and on Hail. Both Phase 63 source hashes matched Hail after LF normalization.

- The whole-file scan found no occurrences of `sorry`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern`, `partial`, `admit` or `set_option`.
- On Hail, Lean 4.36.0 compiled the exact module via `lean -o NormalityChecker/Phase64MonicQuadraticAndWindows.olean NormalityChecker/Phase64MonicQuadraticAndWindows.lean` in fresh `/tmp/r3-monic-audit`. Imports used the existing project and package libraries under `~/phase38-full-gate` read-only. A separate `lean Check.lean` imported the fresh module and ran `#print axioms` on all 22 public theorems and four definitions. Each returned exactly `propext`, `Classical.choice`, `Quot.sound`. Cleanup of the temporary directory was verified.
- No mathematical gap remains in the requested statements. The stronger good-cut decay assertion in the C2 note and its external π and log applications are outside this verdict. The only suggested follow-up is the helper comment above.

R3-MonicWindows · Astra 6.3 · independent cross-provider Lean audit of the Opus 5.5 implementation. Cross-model review is not independent human peer review.
