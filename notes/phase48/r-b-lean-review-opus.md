# R-B-Lean: adversarial review of `NormalityChecker/LambertDivisibilitySpectrum.lean`

Reviewer: Claude Opus 5.5 (cross-provider red team of Sol's W2-B-Lean module). Date: 2026-12-04.

> This is a cross-model AI review. It is **not** independent human peer review.

**File:** `NormalityChecker/LambertDivisibilitySpectrum.lean`. It has 1732 lines, 50 public theorems and 14 public definitions. SHA-256 is `981427a85ab8c8804a5950cd9809c2713cbec30fb950b421ac9dea588269d646`.

## Verdict: **Accept with minor fixes**

- **Critical:** 0. **Major:** 0. **Minor:** 7, none affecting soundness.
- The definitions match GF-432 Theorem 9 and GF-449 with no index shift. The `k = 0` term, the `tsum` offset, the `∀ k, 2 ≤ m k` guard and the valuation are all correct.
- No headline statement is vacuous. The kernel replay is clean.
- The required repairs concern docstrings, root-module integration and the registry wording. None requires changing a proof.

---

## 1. Kernel replay and hygiene (Hail, read-only)

I ran no `lake build` and no `git` commands.

| Check | Result |
|---|---|
| Local SHA-256 (Windows worktree) | `981427a8…d646` ✔ |
| Hail SHA-256 (`~/phase38-full-gate/NormalityChecker/LambertDivisibilitySpectrum.lean`) | `981427a8…d646` ✔ (identical). Note that the module is **not** in `~/math-research-build`. |
| Grep for `sorry admit axiom native_decide unsafe implemented_by extern opaque` (whole words), local and Hail | no matches (exit 1 on both) ✔ |
| Olean freshness | Source mtime 23:05:29. The `.olean` and `.trace` mtimes are 23:05:38. The trace log holds only the compiler invocation, so the build emitted no warnings. ✔ |
| `lake env lean NormalityChecker/LambertDivisibilitySpectrum.lean`, run with `nice` on the exact SHA-matched source; it writes no outputs | exit 0, **no messages** (no warnings, no errors) ✔ |
| `lake env leanchecker NormalityChecker.LambertDivisibilitySpectrum` | exit 0, 17.5 s ✔ |
| `#print axioms` on **all 50** public theorems, from a temporary `/tmp` file that was deleted afterwards along with its output | 49 theorems depend on a subset of `[propext, Classical.choice, Quot.sound]`. `chainDenom_one` depends on no axioms. **No `sorryAx`** and no project axioms. ✔ |

`universal_fixed_iff` depends on Mathlib's Dirichlet theorem `Nat.forall_exists_prime_gt_and_modEq`, imported through `Mathlib.NumberTheory.LSeries.PrimesInAP`. That theorem is kernel-checked Mathlib, so it is not an external input, and its axiom footprint is standard.

## 2. Definitions: indexing audit

The paper conventions are as follows. GF-432 Theorem 9 is in `notes/phase46/w1-fg-partitions-lambert-general-sol.md`, lines 125–153, and GF-449 is in `docs/registry/GF.toml`. The chain satisfies *a*₁ = 2 and *a*<sub>*k*+1</sub> = *m*<sub>*k*</sub>*a*<sub>*k*</sub> with *m*<sub>*k*</sub> ≥ 2. The words satisfy *w*₁ = 1 and *w*<sub>*k*+1</sub> = *w*<sub>*k*</sub> ∑<sub>*i*<*m*<sub>*k*</sub></sub> 2<sup>*i a*<sub>*k*</sub></sup> + 1. The valuation is *t*<sub>*k*</sub> = ν₂(*w*<sub>*k*</sub> + 1), and the frequency is *f* = 1/2 + ∑<sub>*k*≥1</sub> (1 − *t*<sub>*k*</sub>)/*a*<sub>*k*+1</sub>. GF-449 defines Ω = ∑<sub>*j*≥1</sub> *w*<sub>*j*</sub> ∑<sub>*i*=1</sub><sup>*m*<sub>*j*</sub>−1</sup> 2<sup>*i a*<sub>*j*</sub></sup>.

| Lean (line) | Value | Paper | Status |
|---|---|---|---|
| `multiplier` (L31) | 2 at 0, else `m k` | auxiliary *m*₀ = 2 | ✔ `m 0` is never read |
| `chainDenom` (L40) | 1 at 0; `multiplier m k * chainDenom m k` | *a*₀ = 1, *a*₁ = 2 | ✔ `chainDenom_one` (L45) is `rfl`. `chainDenom_step` (L48) is the recursion for 0 < *k*. |
| `prefixWord` (L115) | 0 at 0; `w_k * ∑_{i<mult k} 2^{i·a_k} + 1` | *w*₁ = 1, recursion | ✔ `prefixWord_one` (L120) and `prefixWord_step` (L123) |
| `omegaPrefix` (L161) | ∑<sub>*j*<*N*</sub> *w*<sub>*j*</sub>(geom − 1) | Ω truncated | ✔ The *j* = 0 term vanishes because *w*₀ = 0, so the sum starts at *j* = 1 as in GF-449. |
| `trailingOnes` (L211) | `multiplicity 2 (w_k + 1)` | ν₂(*w*<sub>*k*</sub>+1) | ✔ The argument is ≥ 1, so `multiplicity` equals `padicValNat 2` and has no junk value. |
| `blockCarry` (L474) | `t_{4r+3} - 1` (ℕ) | *c*<sub>*r*</sub> | ✔ Truncated subtraction never fires, because *t*<sub>4*r*+3</sub> ≥ 2 (`blockCarry_pos`, L498). |
| `freqTerm` (L551) | (1 − *t*<sub>*k*</sub>)/*a*<sub>*k*+1</sub> | summand *k* | ✔ |
| `lambertFreq` (L555) | 1/2 + ∑' *k*, `freqTerm m (k+1)` | sum from *k* = 1 | ✔ No missing or extra term. `freqTerm_summable` (L605) proves absolute summability, so the `tsum` never takes the junk value 0. |
| `LambertSpectrum` (L559) | {*y* \| ∃ *m*, (∀ *k*, 2 ≤ *m k*) ∧ `lambertFreq m` = *y*} | *S* | ✔ The guard is present. The extra condition `m 0 ≥ 2` is harmless because `lambertFreq` never reads `m 0` (see Minor m2). |
| `blockTail` (L616) | *a*<sub>4*r*</sub> ∑<sub>*j*</sub> `freqTerm`(4*r*+*j*) | *U*<sub>4*r*</sub> | ✔ Summable by `tail_summable` (L599). |
| `blockMap` (L676) | 1/*b* + (1/(*bpq*))(1 − (*c* − *u*)/*j*) | four-step block map | ✔ I re-derived it from *U*<sub>*k*</sub> = (1 − *t*<sub>*k*</sub> + *U*<sub>*k*+1</sub>)/*m*<sub>*k*</sub> with *t* = 0, 1, 0, *c*+1. |

**Independent numerical cross-check.** This is a finite measurement only. I wrote a separate exact-rational Python script outside the repo, run with `python -I` from the scratchpad. It re-implements the Lean definitions literally and tests 40 random chains with *m*<sub>*k*</sub> ∈ {2, 3, 4} and *K* = 7, 8, using a random `m 0` to confirm that `m 0` is ignored. It checks the following:

1. `prefixWord m k` equals ⌊2<sup>*a*<sub>*k*</sub></sup> *x*(**m**)⌋, computed directly from *x* = ∑ (2<sup>*a*<sub>*k*</sub></sup> − 1)<sup>−1</sup> with a rigorous tail bound. This is independent of the paper's floor argument.
2. popcount(*D*<sub>*K*</sub>)/*a*<sub>*K*</sub> equals 1/2 + ∑<sub>*k*=1</sub><sup>*K*−1</sup> `freqTerm m k` **exactly**. The aligned-prefix frequency of the actual digits therefore coincides with the partial sums of `lambertFreq`. This pins the `k+1` offset in `lambertFreq` and the `a_{k+1}` denominator in `freqTerm`.
3. *t*<sub>*k*</sub> = ν₂(*k* + 1 + Ω<sub>*N*</sub>) and Ω<sub>*N*</sub> ≡ 4 (mod 16).
4. The residue laws for *t*<sub>*k*</sub> hold, and *t*<sub>11</sub> = 4 if *m*₁ = 2 and 5 otherwise.

All checks passed. Item 2 is the strongest finite evidence that the series definition matches the binary digits. The only remaining paper step is the passage from aligned prefixes *N* = *a*<sub>*K*</sub> to arbitrary *N*.

## 3. Headline statements: vacuity and semantics audit

- **`prefixWord_ruler` (L205), `trailingOnes_ruler` (L457), `omegaPrefix_mod16` (L466).** These are the finite-truncation form of the GF-449 2-adic ruler law: *t*<sub>*k*</sub> = ν₂(*k*+1+Ω<sub>*N*</sub>) for every *N* ≥ *k*. This is equivalent to the 2-adic statement. The hypothesis is only `k ≤ N`, which is satisfiable. ✔
- **`blockCarry_causal` (L535).** For *r* ≥ 1, *c*<sub>*r*</sub> = *t*<sub>4*r*+3</sub> − 1 depends only on `m i` for *i* < 4*r*, that is, on *a*₁,…,*a*<sub>4*r*</sub>. Block *r* consumes `m (4r) … m (4r+3)`, so the carry is fixed before the block's first multiplier, which is genuine lookahead causality. The proof goes through `trailing_causal` (L515): agreeing prefixes, the congruence modulo 2<sup>*a*<sub>4*r*</sub></sup>, and the precision 4*r*+3 < 4*r*+8 ≤ 2<sup>4*r*</sup> ≤ *a*<sub>4*r*</sub>. **Non-vacuity:** `trailingOnes_eleven` (L424) shows that *c*₂ ∈ {3, 4} depends on *m*₁. Carries are therefore not constant, and causality has content. ✔
- **`blockCarry_pair_causal` (L543).** *c*<sub>2*s*+2</sub> depends only on `m i` for *i* < 8*s* + 4, which are the multipliers before block 2*s*+1 starts. With *s* ↦ *s* − 1 this is the requested "*c*<sub>2*s*</sub> is fixed before block 2*s* − 1" for *s* ≥ 1. The precision is 8*s*+11 < 2<sup>8*s*+4</sup>. ✔ This is exactly what `realize_pair_step` (L1184) needs: the even carry is read before the odd block is chosen.
- **`irrational_two_block_cover` (L1134).** For every *c* ≥ 2, `irrationalBlockInterval ⊆ blockImages 1 (blockImages c irrationalBlockInterval)`. Both levels use the same set {0 < *x* < 5/16, `Irrational x`}. Every witness carries a genuine `Irrational` proof obtained through `floor_residual`, `irr_one_sub` and `natCast_mul`. All multipliers are ≥ 2. ✔
- **`irrational_mem_lambertSpectrum` (L1326).** `∀ y, 1/2 < y → y < 5/8 → Irrational y → y ∈ LambertSpectrum`. It uses Mathlib's `Irrational`, and `LambertSpectrum` is a genuine existential over valid chains with a summable series. The hypotheses are satisfiable, for example by 1/2 + √2/20. The conclusion is not trivial, because `lambertFreq_mem_Ioo` (L891) together with the five exclusions shows that `LambertSpectrum` is a proper subset of (1/2, 5/8). The construction is a limit: `realize_pairs` (L1266) builds a `Classical.choose` path and `pair_error_zero` (L1215) proves convergence of a contraction. Its soundness is kernel-checked. ✔
- **`universal_fixed_iff` (L1643) and `universal_fixed_divisibility_iff` (L1699).** For reduced *A*/*B* with *A* + 2 ≤ *B*, the following are equivalent: (∀ *c* ≥ 1, *A*/*B* is fixed by some block of carry *c*) ⇔ ∃ *b*, *p*, *q* ≥ 2 with *pqbA* + 1 = (*pq*+1)*B* ⇔ ∃ *p*, *q* ≥ 2 with *pq* ∣ *B* − 1 and *A* ∣ *B* + (*B*−1)/(*pq*). The forward direction picks a Dirichlet prime *P* ≡ *B* − *A* (mod *B*), with carry *c* = (*P* + *A*)/*B*, and uses primality to force *H* = 1. I checked the algebra by hand, including *b* ≥ 2 in the reverse direction. ✔
- **`adaptive_fixed_mem` (L1387), `d23_family_mem` (L1405), `three_fifths_mem` (L1415), `ten_seventeenths_mem` (L1421), `odd_denominator_family_mem` (L1428), `even_denominator_family_mem` (L1440).** I recomputed each value by hand:
  - 3/5: 1/2 + 1/8 − (9/5)/72.
  - 10/17: 5/8 − (25/17)/40 = 80/136.
  - Odd family: 5/8 − (3*n*+1)/(40(2*n*+1)) = 47/80 + 1/(80(2*n*+1)).
  - Even family: 3*A* = 7*p*² + 8, so *p*²(7*p*²+8) + 1 = (*p*²+1)(7*p*²+1).
  
  `d23_family_mem` equals the GF-449 family 1/2 + 1/(2*p*₀) − (2*P*+1)/(2*p*₀*m*₃(*P*+1)) with *p*₀ = *ab* and *P* = *pq*. ✔
- **`blockTail_four_bounds` (L865), `blockTail_eight_lower` (L841), `blockTail_twelve_lower` (L824), `blockTail_twelve_bounds` (L831), `blockTail_upper` (L738), `blockTail_recursion` (L680), `lambertFreq_prefix` (L701).** The names use the paper's *U*-index, and the arguments are *r* = 1, 2, 3. The bounds are 1/*m*₄ < *U*₄ < 5/(4*m*₄), 3/(4*m*₈) < *U*₈, 1/*m*₁₂ < *U*₁₂ and 0 < *U*₁₂ < 5/8. The lower bounds are anchored at *U*₂₄ through the crude bound |*U*<sub>*k*</sub>| ≤ *k* + 2 (L622) and propagated downward through *U*₂₀ ≥ −2 and *U*₁₆ > 0. This is consistent with the GF-449 caveat that *U*<sub>4*r*</sub> > 0 is not uniform in *r*, since the Lean file claims positivity only for *r* ≤ 4. ✔ `lambertFreq_prefix` agrees with the hand computation 0/*a*₂ + 1/*a*₃ − 2/*a*₄ + *U*₄/*a*₄. ✔
- **`blockTail_denominator_descent` (L1616).** A rational *U*<sub>4*r*</sub> = *x* gives a rational *U*<sub>4*r*+4</sub> = *y* with `y.den ∣ x.den`, for *r* ≥ 1. This is a genuine consequence of the inverse recursion `blockTail_inverse` (L1457). ✔
- **The five rational exclusions (L1591–1613).** Each is the instance 1/2 + *G*/96 of `short_stem_exclusion`:
  - *G* = 6 gives 9/16.
  - *G* = 8 gives 7/12.
  - *G* = 9 gives 19/32.
  - *G* = 4 gives 13/24.
  - *G* = 10 gives 29/48.
  
  I checked the conversions. `stem_certificate` (L1465) forces *U*₄ = *X*/96 with 0 < *X* < 60 and 96 < *m*₄*X* < 120. `short_stem_table` (L1496) enumerates the finitely many (*a*, *b*) values by `interval_cases` and leaves *X* ∈ {16, 24, 32, 48}. The cases 24, 32 and 48 have no integer *m*₄; for example, *X* = 48 would need 2 < *m*₄ < 2.5. The case *X* = 16, where *U*₄ = 1/6, is killed by `no_first_sixth` (L1516) through the descent *m*₄ = 7, *m*₅ = *m*₆ = *m*₇ = 2, *U*₈ = 1/3, *m*₈ = 3, *U*₁₂ ∈ ℤ ∩ (0, 5/8). I re-did the *G* = 6 branch by hand. ✔ These statements quantify over all valid chains through `LambertSpectrum`, so they are genuine exclusions for the series.

## 4. Epistemic boundary

The module docstring (L9–21) states that the theorems are kernel-verified **for the series** `lambertFreq`. It also states that identifying the series with the binary 1-frequency of *x*(**m**) uses GF-432 Theorem 9, which is a Paper proof. ✔ This boundary is correct and sufficient at module level. Some per-declaration docstrings blur it (Minor m1).

## 5. Findings

### Critical
None.

### Major
None.

### Minor

**m1. Some docstrings say "frequency" where the theorem is about the series** (L1590, 1595, 1600, 1605, 1610, 1414, 1420; L890 is fine).
- *Repair:* Rephrase, for example as "Nine sixteenths is not a value of `lambertFreq` on any valid chain (series statement; the binary-frequency reading uses GF-432 Thm 9, Paper proof)." Alternatively, add one sentence after L17 saying that "frequency" in later docstrings means the value of `lambertFreq`.

**m2. The hypothesis `hm : ∀ k, 2 ≤ m k` also constrains the unused `m 0`** (L34 and every theorem).
- This is sound. The set `LambertSpectrum` is unaffected, because `multiplier` replaces index 0 by 2, so `chainDenom`, `prefixWord`, `trailingOnes` and `lambertFreq` never read `m 0`. My numerical check confirmed this. No lemma states the independence, however, and the docstring (L19–20) does not say that `m 0` is ignored.
- *Repair (docstring-only acceptable):* append "The input value `m 0` is ignored; the hypothesis `∀ k, 2 ≤ m k` therefore costs no generality." *Optional:* add a lemma `lambertFreq_congr (h : ∀ k, 1 ≤ k → m k = m' k) : lambertFreq m = lambertFreq m'`.

**m3. The module is not imported by the root `NormalityChecker.lean`, locally or on Hail, and is not covered by `Audit.lean` or the README theorem index.**
- As a result, `lake build NormalityChecker`, `scripts/verify.sh` and `readme_theorems.lean` currently skip it. CHECKPOINT step 3 already queues this.
- *Repair (blocking for release, not for acceptance):* Add `public import NormalityChecker.LambertDivisibilitySpectrum` to `NormalityChecker.lean`. Add the headline theorems to `Audit.lean`. Then run the full Hail gate and refresh the theorem index according to AGENTS.md.

**m4. The registry entry GF-449 must be updated to match exactly what is kernel-verified.**
- GF-449 is currently `status = "paper"`, lists only 9/16, 7/12 and 19/32, and has no `lean` field.
- *Repair:*
  - Cite the Lean declarations: `irrational_mem_lambertSpectrum`, `lambertFreq_mem_Ioo`, the five `*_not_mem`, `trailingOnes_ruler`, `omegaPrefix_mod16`, `blockCarry_causal`, `universal_fixed_iff`, `universal_fixed_divisibility_iff` and the family `*_mem` theorems.
  - Add 13/24 and 29/48.
  - Use the label *Lean-supported paper proof*. State in the scope that the series statements are kernel-verified and that the series-to-binary-frequency identification (GF-432 Thm 9) remains a Paper proof.
  - Do **not** claim kernel verification of these GF-449 phrases: "constructively for computable irrationals", "full Lebesgue measure 1/8" and "density". The Lean witness uses `Classical.choose` (L1278) and carries no computability content. The measure and density statements are not formalized, although they are immediate paper corollaries.

**m5. `odd_denominator_family_mem` (L1428) assumes `3 ≤ n`, but `2 ≤ n` suffices.**
- For *n* = 2, *A*/*B* = 3/5 with *b* = *p* = *q* = 2 satisfies *pqbA* + 1 = 25 = (*pq*+1)*B* and *A* + 2 ≤ *B*. This gives 59/100 ∈ `LambertSpectrum`.
- The hypothesis matches the paper's "odd *B* ≥ 7" (W1-B2 line 49), so this is not an error, only a non-sharp statement.
- *Repair (optional):* weaken to `2 ≤ n`. The existing proof should go through with `omega` unchanged. Otherwise record 59/100 separately.

**m6. Style.**
- `short_stem_table` has the unused binder `_hj` (L1496).
- `set_option maxHeartbeats 800000` appears on `cover_carry_one` (L1010).
- `geom` (L82) and `omegaPrefix` (L161) are exported under generic names inside the namespace.
- *Repair (optional):* drop `_hj`. Keep the heartbeat option but leave a comment explaining it.

**m7. The names `blockTail_four/eight/twelve_*` use the paper's *U*-index (4*r*), while the Lean argument is *r*.**
- *Repair (optional):* add "(`blockTail m r` is the paper's *U*<sub>4*r*</sub>)" to the `blockTail` docstring at L615.

## 6. Suggested follow-up (not required)

- The aligned-prefix identity popcount(*D*<sub>*K*</sub>)/*a*<sub>*K*</sub> = 1/2 + ∑<sub>*k*<*K*</sub> `freqTerm m k` is purely combinatorial: *D*<sub>*k*+1</sub> = *D*<sub>*k*</sub><sup>*m*<sub>*k*</sub>−1</sup>(*D*<sub>*k*</sub>+1), and popcount changes by 1 − *t*<sub>*k*</sub>. Proving it in Lean would shrink the paper-only part of the bridge to the passage from aligned to arbitrary *N*.

## 7. Reproduction notes

- I ran no `git` commands and no `lake build`. I wrote only this file in the repository.
- Temporary files on Hail (`/tmp/lds_axioms_opus_review.lean` and `.out`) were deleted. The Python cross-check script lives in the session temp directory outside the repo and is a finite measurement only.
