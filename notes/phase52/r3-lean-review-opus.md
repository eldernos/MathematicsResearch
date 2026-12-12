# Phase 52 — R3-Lean-Opus: adversarial Lean audit of `NormalityChecker/ClassicalDigitObstructions.lean`

- **Reviewer:** R3-Lean-Opus (Anthropic, Claude Opus 5.5). The builder, W3-Lean-Sol, is from the OpenAI family.
- **Target:** `NormalityChecker/ClassicalDigitObstructions.lean`, 3,146 lines, SHA-256 `df7ef9d24aabd44f76eb93d8040b6ab6c28c13bbb77e79bb2c2bd0d99a6d89a0`. The local copy and the Hail copy (`~/phase38-full-gate`) are byte-identical. On both, the file is untracked on top of `f58de53`.
- **Mode:** read-only. This note is the only file written. No Lean or tracked file was edited, and no git writes were made. The scratch files on Hail were `/tmp/opus_audit_p52*.lean` and `/tmp/opus_audit_p52*.log`. They lie outside the repository and were deleted afterwards.
- **Disclaimer:** this is a cross-provider AI review. It is **not** independent human peer review.

## Verdict: **Revise** (one Major finding; there are no Critical findings)

Every proof is kernel-checked and uses only the standard axioms. The Euler, base-4, word-partition, coboundary and finite-additive-basis statements are sound, are not vacuous, and match their source notes exactly. One public headline theorem, `atomic_convolution_dominating_111`, has an **unsatisfiable hypothesis**, so it is vacuously true. I checked this in the kernel; see M1. Nothing downstream depends on it. The fix is local: delete it or restate it. Once that fix is made, the file would merit **Accept with minor fixes**.

## Findings

### Critical
None.

### Major

**M1. `atomic_convolution_dominating_111` (line 2442) is vacuous.** Its hypothesis `hDom` requires

  ∫₀¹ *f* ≤ Σᵢ Σⱼ *wᵢ wⱼ f*(*xᵢ* + *xⱼ*)

for **every** continuous *f* that is nonnegative on [0, 2]. The right-hand side is a pairing with a measure that has finitely many atoms, and such a measure can never dominate Lebesgue measure on (0, 1). Here is a test function that breaks it. Let *T* be the finite set of atoms. Put *f*(*t*) = ∏_{*p*∈*T*} (*t* − *p*)². This *f* is continuous and nonnegative, and it vanishes at every atom, so the right-hand side is 0. It is positive at some *c* ∈ (0, 1) \ *T*, so ∫₀¹ *f* > 0. Hence `hDom` is false for every finite `s`, every `w` and every `x`, and the conclusion `111/100 < (Σ w)²` holds only vacuously.

*Kernel evidence (Hail, scratch file, since deleted):*

```lean
theorem opus_hDom_unsatisfiable {ι : Type*} (s : Finset ι) (w x : ι → ℝ) :
    ¬ (∀ f : ℝ → ℝ, Continuous f → (∀ t, 0 ≤ t → t ≤ 2 → 0 ≤ f t) →
      (∫ t in (0 : ℝ)..1, f t) ≤ atomicPairTest s w (fun i j => x i + x j) f)
-- compiled; 'opus_hDom_unsatisfiable' depends on axioms: [propext, Classical.choice, Quot.sound]
```

*Impact:* this is a statement-level problem only. No other declaration uses the theorem. The bit-count transfer `binaryOnes_eventually_strict_111_of_interval` goes through the private, non-vacuous `compact_atom_approx_strict`, whose tests are Lipschitz and bounded by 10⁹ and which allows an additive error of 10⁻⁶. The finite-basis bound goes through `atomic_midpoint_dominating_111`, which is non-vacuous; see the next section. However, the theorem's name and the CHECKPOINT row ("compact 7-row β₂ > 111/100") present it as the atomic convolution-domination result. It must not be registered or cited as evidence for β₂ > 111/100.

*Fix, either one:*
1. Make `compact_atom_approx_strict` public, perhaps renamed `atomic_convolution_dominating_111`, and delete the vacuous version. Its hypothesis, domination up to an additive 10⁻⁶ on Lipschitz-bounded continuous tests, is what an atomic approximation of a measure can actually satisfy.
2. Restate the theorem over a finite measure, or over the dominating measure from Phase 51, in place of finite atoms.

### Minor

- **m1. A docstring overclaims at line 836.** `base4_protected_shift_forces_zero` says "The two-digit protected residues are exactly the four residues below four". The theorem proves only one direction: a residue below 4 forces a zero. Exactness follows only together with `base4DecrementAugmented_card_two`, which gives 12 of the 16 codes. Suggested wording: "A two-digit residue below four forces a zero digit in the sum."
- **m2. Root-namespace clash at line 2765.** The public `def midpoint` is `NormalityChecker.ClassicalDigitObstructions.midpoint`. Any downstream file that runs `open NormalityChecker.ClassicalDigitObstructions` will find it ambiguous with Mathlib's root `midpoint`. Rename it, for example to `gridMidpoint`.
- **m3. Not yet wired in.** `NormalityChecker.lean` and `Audit.lean` do not import or audit the new module. Integrate it, and run `leanchecker` through the standard `Audit.lean` path, before the phase verification receipt.
- **m4. `set_option maxHeartbeats 0` appears three times** (lines 1870–1892, on the `decide +kernel` mesh checks). It does not weaken soundness and the repository has precedent for it (`ProductThreeFive*`). A finite budget would still make performance regressions fail loudly.
- **m5. Scope of the comparison with Yu.** `finite_additive_two_basis_coefficient_lt` only compares 50/111 < 0.4585. It says nothing about the lower-order terms or the literature. Any prose claim of "beating Yu 2015" should say that it compares leading coefficients asymptotically. That prose claim falls outside this Lean audit, and the claim that 0.4585 is the best published constant needs its own check.

### Nits

- **n1.** The fresh compile and the replayed build log both report three `info: Try this: ring_nf` messages, at lines 1947, 1954 and 2136. Each comes from a `ring` that does not close its goal and falls back to `ring_nf`. Replace each with `ring_nf`, or drop it where it is redundant.
- **n2.** In `binary_transition_conservation` the first conjunct, `m % 4 = 1 ∨ m % 4 = 3`, is a trivial consequence of `Odd m`. It is harmless, but it carries no information.

## Declaration-by-declaration audit (all 33 public declarations)

### Section 2: Euler's number *e* (Padé)

| Declaration | Result |
|---|---|
| `padeNumerator` | Gives 1, 3, 19, …, with the same recurrence as Phase 51's `padeDenominator` (1, 1, 7, …). Spot checks: 19/7 ≈ 2.714 and 3/1 approximate *e*. |
| `pade_determinant` | At *k* = 0: 3·1 − 1·1 = 2. The sign (−1)^*k* is correct. Sound. |
| `pade_error_lt` | \|*Dₖ e* − *Nₖ*\| < 2/*D*_{*k*+1}, using the real `Real.exp 1`. It is derived from the integral representation (private `pade_error_formula`) plus the determinant. At *k* = 0: *e* − 1 < 2. Sound. |
| `pade_odd_half_integer` | Hypotheses: *U* ≥ 1, *q* even with *q* ≥ 7, *p* odd, and *q*·\|*qe* − *p*\| ≤ *U*. These are satisfiable for large *U*, so not vacuous. Conclusion: *k* ≥ 1, odd *a* and *b*, 2*q* = *a D*_{*k*+1} + *b Dₖ*, and an error below 64*U*²/(*k*+1). Matches its docstring. |
| `euler_dyadic_liminf_ge_three_halves` | **Verified.** For every ε > 0, eventually in *n* and **for all `p : ℤ`**, 3/2 − ε < 2ⁿ·\|2ⁿ·`Real.exp 1` − *p*\|. There are no extra hypotheses. Even *p* reduce to odd *p* through `eulerDyadicError_reduce`, which brings a factor 4ᵛ. The finitely many small *n* are handled by a positive floor that comes from the irrationality of 2ⁿ*e*. |
| `euler_binary_run_eventually_lt_index` | **Verified indexing.** `wordAt 2 1 x n` = ⌊2·{2ⁿx}⌋ is binary digit *n*+1, counting positions after the point from 1. The statement says that eventually in *n* there is some *j* < *n* with digit *n*+1+*j* ≠ digit *n*+1. In other words, bits *n*+1, …, 2*n* are not all equal: no constant run of length ≥ *n* starts at bit *n*+1. There is no off-by-one. The proof uses ε = 1/4. If all *n* bits are 0, then 2ⁿ·{2ⁿe} < 1 < 5/4. If all *n* bits are 1, then 2ⁿ(⌈2ⁿe⌉ − 2ⁿe) ≤ 1 < 5/4. |

### Section 3: base-4 carry overlap

| Declaration | Result |
|---|---|
| `base4ZeroFree` | Zero-free length-*L* codes, built recursively as 4*p* + *d* with *d* ∈ {1, 2, 3}. Its cardinality is 3^*L* (private lemma). |
| `base4DecrementAugmented` | The *w* < 4^*L* with *w* zero-free or (*w* + 1) mod 4^*L* zero-free. Matches its docstring. |
| `base4DecrementAugmented_card` | 4·3^{*L*−1} under `1 ≤ L`. The hypothesis is necessary, because *L* = 0 gives cardinality 1 ≠ 4. |
| `base4DecrementAugmented_card_two` | 12. The complement is exactly {0, 1, 2, 3}: leading digit 0, or *w* + 1 = 4 = "10". |
| `base4_carry_overlap` | Sound for both carries *c* ∈ {0, 1} (`wordAt_add_carry`). At *L* = 0 the hypothesis is false, which is harmless. |
| `base4_protected_shift_forces_zero` | Sound; see m1 about the docstring. |
| `base4_zero_run_end_is_protected` | A zero digit followed by a nonzero digit forces a two-digit residue below 4. Sound. |
| `base4_frequently_protected_iff_zero` | **Verified.** It uses `Irrational (S + R)` for real: the reverse direction needs `base4_not_eventually_zero` to find the end of a zero run. Both sides use `wordAt 4 2` for summand residues mod 16 and `wordAt 4 1` for digits of the sum. "Frequently" is written as `∀ K, ∃ k ≥ K`. |

### Section 4: coprime word partitions and the 24-state coboundary

| Declaration | Result |
|---|---|
| `coprime_overlapping_word_partition` | Σ_{*k*<*m*} *C_W*(*x* + *k*/*m*) = ⌊*m*/*b^L*⌋·*N* + Σ_{*j* < *m* mod *b^L*} *C*_{(*mW*+*j*) mod *b^L*}(*mx*). Sanity checks: *m* = 1 gives *C_W*(*x*), and *L* = 0 gives *mN* on both sides. The hypotheses (*b* ≥ 2, *m* > 0, gcd(*m*, *b*) = 1, *W* < *b^L*) are all used. |
| `overlapping_word_partition_plus_one` | *m* = *q b^L* + 1 gives *qN* + *C_W*(*mx*). Matches W1-W2 Theorem 1. |
| `overlapping_word_partition_minus_one` | *m* = *q b^L* − 1 with *q* > 0 gives the complementary word *b^L* − 1 − *W*. Matches. |
| `overlapping_word_partition_translate_lower` | The case *q* = 1, giving the lower bound *N*. |
| `binaryTransition`, `binaryTransitions` | **Verified *N*-indexing.** `binaryTransitions x N` = Σ_{*n*<*N*} [*d*_{*n*+1} ≠ *d*_{*n*+2}], which is the paper's *T*₂(*N*+1; *x*) = #{1 ≤ *n* ≤ *N* : *dₙ* ≠ *d*_{*n*+1}}. |
| `binary_transition_conservation` | With *T*₂(*N*+1) ↔ `binaryTransitions N`, it is exactly W1-W2 Theorem 1(3): the sum plus *T*(*mx*) equals (*m*+1)/2·*N* when *m* ≡ 3 (mod 4), and the sum minus *T*(*mx*) equals (*m*−1)/2·*N* when *m* ≡ 1 (mod 4). The *m* ≡ 1 case is stated additively in ℕ. |
| `binary_pair_transition_coboundary` | **All three inequalities match W1-W2 Theorem 2(1)** for every *N*, including *N* = 0. *N* ≤ 2*T* + *T*′ + 1 is 2*T*₂ + *T*₂′ ≥ *N* − 1. *N* ≤ *T* + 2*T*′ + 1 is *T*₂ + 2*T*₂′ ≥ *N* − 1. 2*N* ≤ 3(*T* + *T*′) + 2 is *T*₂ + *T*₂′ ≥ (2*N* − 2)/3. The potential matches the note: φ(*j*, 0) = 1 on {0, 1, 8, …, 11} and φ(*j*, 1) = 1 on {0, …, 3, 10, 11}. The weights match the note: 3 ≤ *j* < 9, and for the translate, (*j* + 4(*p* + 1)) mod 12, because 2ⁿ/3 mod 1 is 4/12 or 8/12. All 48 edges in both orientations are kernel-checked by `decide` (`pairEdge`). The endpoint loss is bounded by φ ≤ 1. |

### Section 1: quadratic 111/100 and finite additive 2-bases

| Declaration | Result |
|---|---|
| `atomic_convolution_dominating_111` | **Vacuous: see M1.** |
| `atomic_midpoint_dominating_111` | **Not vacuous.** The test class is every *f* ≥ 0 on [0, 2], with no continuity requirement. The left side is a finite midpoint average at points (*j* + ½)/*N* ∈ (0, 1). The right side allows an extra positive error measure with atoms *yᵢ* ∈ [0, 2], and the conclusion pays 4·Σ*v* for it. The hypothesis can be satisfied: `finite_additive_two_basis_111` instantiates it for every additive basis, for example *A* = {0, …, *n*}. The hypothesis *N* ≥ 7 is needed for the midpoint cosine comparisons. |
| `binaryOnes_eventually_strict_111_of_interval` | Satisfiable (it is discharged from `RidoutDyadic` below). The *D*·`binaryOnes` slack cannot make the 1.11 trivial, because the κ(*v* − *u*) mass must come from the pair counts when ones are sparse. The proof goes through the non-vacuous private `compact_atom_approx_strict`. |
| `quadratic_binary_digits_strict_111_of_dyadic` | Covers both digits *e* ∈ {0, 1}, with leading coefficient 2^*r q* and *q* > 0. Note that it is **conditional on `RidoutDyadic x`**, which is an external input (Ridout's theorem is not in Mathlib). Evidence labels must say "Lean-supported, conditional on external Ridout input". |
| `sqrt_two_…`, `golden_ratio_binary_digits_strict_111_of_dyadic` | `doublingKappa 1 = 2`, so √(1.11·2) = √2.22. Correct instantiations (*x*² − 2 and *x*² − *x* − 1). Both are conditional on Ridout. |
| `quadratic_binary_threshold_comparison` | √2.1798 < √2.20738 < √2.22. A purely numeric fact; the labels Phase 51 / Candidate P / Phase 52 appear only in the docstring. |
| `midpoint`, `midpointTest` | Definitions only; see m2. |
| `finite_additive_two_basis_111` | **Verified for every finite `A : Finset ℕ` and every `n : ℕ`, with only the covering hypothesis.** *A* is unrestricted: it is filtered to *S* = *A* ∩ [0, *n*], and \|*S*\| ≤ \|*A*\| finishes the proof. For *N* = *n* + 1 ≥ 7 the bound comes from `atomic_midpoint_dominating_111`: 1.11 < (*s*² + 4*s*)/(2*N*), so *N* < (50/111)(*s*² + 4*s*). For *N* ≤ 6 there is an exhaustive split on \|*S*\|, using the counting bound *N* ≤ (*s*² + *s*)/2. Small cases checked: at *n* = 0, 0 ∈ *A* is forced and 1 < 250/111. At *n* = 1, *k* ≥ 2 and 2 < 600/111. At *n* = 2, 3 < 600/111. For *s* ≥ 3 and *N* ≤ 6, the bound is at least 1050/111 ≈ 9.46. *s* = 0 contradicts *N* ≥ 1. |
| `finite_additive_two_basis_coefficient_lt` | 50/111 ≈ 0.45045 < 0.4585, by `norm_num`. See m5. |

**7-row certificate and mesh:** I inspected these for trust gaps. There are none. Every numeric claim is discharged in the kernel:
- `decide +kernel` handles the mesh samples at step 1/256 on [0, *L*] with *L* + 2 endpoints. The error budget per wave term has two parts. The sample error is \|*a*\|·66·10⁻⁶. That figure comes from 8 certified cosine doublings, each multiplying the error by 4: 4⁸·(10⁻⁹ + 10⁻¹²) ≈ 6.56·10⁻⁵. The interpolation error is \|*a*\|·10*f*²/(128·256²), from the convexity of the wave plus *K t*²/2 with π² ≤ 10.
- The quadrant split satisfies ‖*z*‖ ≤ 1.415·(the maximal axis projection), and 1.415² = 2.002 ≥ 2. The residual weight 1415 = 1000·1.415 is consistent with this.
- `compact_slack` closes the seven rows by `decide`.
- π is enclosed using Mathlib's `pi_gt_d20` and `pi_lt_d20`.

## Hygiene scan

- `module` header and `@[expose] public section`: present.
- Searched for `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern`, and `set_option … false`: **zero hits**.
- `decide +kernel` (7 sites) is checked in the kernel and adds no axioms.
- `set_option maxRecDepth 4096` and `maxHeartbeats 0` appear 3 times each; see m4.

## Hail verification (read-only)

Run in `~/phase38-full-gate` on top of `f58de53`, with the target file byte-identical to the local copy.

- **Build freshness:** `lake build --no-build NormalityChecker.ClassicalDigitObstructions` reports "All targets up-to-date (7627 jobs)". The replayed log contains no `warning:` lines, only the three `info: Try this: ring_nf` messages (n1).
- **Fresh elaboration:** `lake env lean NormalityChecker/ClassicalDigitObstructions.lean` exits 0 in 4 min 10 s wall time. Its output is the same three `Try this` infos, with **zero warnings and zero errors**.
- **`#print axioms` for all 33 public declarations:** `padeNumerator` uses no axioms. Every other declaration uses exactly `[propext, Classical.choice, Quot.sound]`. There is no `sorryAx`, no `Lean.ofReduceBool` and no custom axiom.
  - Side observation: with the namespace open, `#print axioms midpoint` printed **both** `NormalityChecker.ClassicalDigitObstructions.midpoint` and Mathlib's root `midpoint`. This shows the ambiguity in m2 concretely.
- **`lake env leanchecker NormalityChecker.ClassicalDigitObstructions`:** exits 0 with no output, in 3 min 54 s wall time. The kernel replay passed.
- **Vacuity witness for M1:** `opus_hDom_unsatisfiable` compiles and uses only `[propext, Classical.choice, Quot.sound]`.
- **Cleanup:** every `/tmp/opus_audit_p52*` file was removed. `git status` on Hail still shows only the pre-existing untracked target, and HEAD is still `f58de53`. No tracked file was touched, either on Hail or locally.

## Summary for the orchestrator

- 33/33 public declarations audited. 32 are sound and non-vacuous. **1 is vacuous** (`atomic_convolution_dominating_111`, M1, with a kernel-checked witness).
- The Euler indexing, the base-4 irrationality use and `wordAt` widths, the `binaryTransitions` *N*-indexing against W1-W2 Theorems 1(3) and 2(1), and the full-range cover of `finite_additive_two_basis_111`, including *n* < 7, are all verified.
- Hygiene is clean. The Hail compile, axioms and `leanchecker` checks are all green.
- **Verdict: Revise.** The fix is to delete or restate M1, ideally by making the non-vacuous `compact_atom_approx_strict` public, and to clear m1–m3. After that the expected verdict is Accept with minor fixes.
- This is a cross-provider AI review, not independent human peer review.
