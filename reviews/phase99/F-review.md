# Phase 99 Wave 3 Track F · Independent fresh operator replay and audit

**ACCEPT · 0 Blocker · 0 Major · 0 Minor**

Reviewed commit `0a3a0bac40b36b7612e0ee65061ee71ede9bb571`, tree `27fe0581b3aac7262f7adf80b268c3a361dee311`. This is an informed independent replay of Track F after reading `docs/phase99-dispatch.md` §F, `notes/phase99/OwnerReplay/README.md`, `scripts/owner_replay.sh`, `notes/phase99/OwnerReplay/manifest.json`, `notes/phase99/OwnerReplay/OwnerReplay.lean` and `notes/phase99/OwnerReplay/check_replay.py`. Automated replay and Lean kernel checking are not independent human peer review. Cross-model review is not independent human peer review. Finite arithmetic checks cover only the tested inputs.

The documented one-command replay passed on a fresh Hail checkout of the pinned commit. All 37 independent type translations elaborated by definitional equality, the LS-85 control and the three conditional or counterexample rows are labeled as such, the ten negative fixtures failed closed, and the human report separates a selected-claim pass from full-portfolio coverage.

| Component | Verdict | Decisive check |
|---|---|---|
| Preflight-and-CLI | ACCEPT | Root, 40-character revision, clean tree, toolchain `leanprover/lean4:v4.36.0` and Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` are required before compilation. `--receipt-mode` checks successful status, commit and tree. |
| TypeEquivalence-37 | ACCEPT | `OwnerReplay.lean` compares the inferred type of each entire theorem with a separately written proposition by `rfl`. All 37 rows reported `PASS (definitional equality)`. |
| Controls-LS85-and-Counterexamples | ACCEPT | C-01 is the complete `mvField_main_theorem`, including both effective onsets. X-01 remains an implication from `SchanuelStatement`. X-02 and X-03 are genuine negative controls. |
| NegativeFixtures-10 | ACCEPT | Inequality, hypothesis, clock, quantifiers, surrogate, axiom, promotion, omission, swap and stale pin each exited 1 with the intended diagnostic. |
| Report-and-UnverifiedScope | ACCEPT | `report.txt` opens with `Selected formal claims only — PASS`, then lists the 97 unassessed rows, paper and external dependencies, omitted claims and the three draft holds. |
| Fresh-Operator-Hail-Run | ACCEPT | Documented command exited 0 in 1034.869 s. `report.json` SHA-256 `4c664e1fa406fd90993f803244f1629fa427da0c1d816e80b91c23254f4f1cab`. Temporary Hail directories were removed. |

## Findings

No Blocker, Major or Minor finding was recorded against the owned replay package at this pin.

## 1. Preflight, CLI and receipt mode

`scripts/owner_replay.sh` is mode `100755` in the Git index and in the Hail checkout. It is a four-line LF wrapper that execs `python3 -I -B notes/phase99/OwnerReplay/check_replay.py`. The runner refuses a dirty tree, ignored inputs in the selected source directories, a revision other than the explicit `--expected-rev`, a wrong toolchain pin and a wrong Mathlib pin (`check_replay.py:43–58`). It never resets or builds in the caller's working copy. Compilation occurs in a temporary clone of the selected commit.

`--expected-rev` and `--receipt-mode` are mutually exclusive and one is required (`check_replay.py:240–242`). Receipt mode requires `overall_status == "PASS"`, takes `metadata.git_rev`, runs the same preflight, and then requires `metadata.git_tree` to equal the checkout tree (`check_replay.py:248–254`). The README states that this mode does not authenticate the receipt.

A full receipt-mode rebuild was not repeated. Three fail-closed negative receipt-mode invocations were run from the fresh checkout, each with a new `--out-dir` that was never created:

| Receipt mutation | Exit | Diagnostic |
|---|---:|---|
| `overall_status` = `FAIL` | 1 | `receipt was not successful` |
| successful receipt with commit `0` × 40 | 1 | `revision mismatch` |
| successful receipt with the pinned commit and tree `0` × 40 | 1 | `receipt tree mismatch` |

The public Git remote currently advertises `c4cac31130434e490ffc1970884824e136cd8652` as `HEAD`. This review therefore used a local bundle of `0a3a0bac40b36b7612e0ee65061ee71ede9bb571`. Anonymous public availability of the pin is a separate post-push question.

## 2. Independent comparison of all 37 type translations

The consumer does not use `#check` or `#print axioms` as the acceptance test. The `replay` macro requires

```
example : statementOf (@target) = (claim : Prop) := rfl
```

(`OwnerReplay.lean:36–38`). `statementOf` returns the proposition of the entire theorem (`OwnerReplay.lean:19`). The subsequent `audit` command requires a theorem, collects axioms, and rejects any axiom outside `propext`, `Classical.choice` and `Quot.sound` (`OwnerReplay.lean:22–34`). The consumer contains no `sorry`, `admit` or `#check`. Manifest SHA-256 `abb828be0b9a4bf32a5efe244764e7cec3f56c1b158c8d30e600f93071862061` and consumer SHA-256 `acdf404cca54f04f9f4c297ebfd9faab11782b296ca47a5a0f2fd7cbe527e111` match the locks in `check_replay.py:23–24`. The 37 `(id, declaration)` pairs in the manifest equal the 37 `replay` lines.

Each headline below was compared with the Lean declaration, the independently written consumer formula, the manifest title and assumptions, and the corresponding `report.txt` row. Source lines are the declaration lines reported by Lean.

| ID | Declaration | Source | Independent reading |
|---|---|---|---|
| H-01 | `Phase98Upper.upperTaperTestHypothesis_of_lt` | `Phase98UpperTest.lean:42` | `0 < ε < 1` and `I(ε) < r₂ < r₁` imply the upper-test structure. Matches. |
| H-02 | `Phase98Headlines.ae_subexponential_naturalOrder_fourRanges_twoSided_law_uncond` | `Phase98HeadlineClosures.lean:160` | Probability measure, pointwise Fourier decay for every `A > 0`, one full-measure set, absolute normality, four range rates for every `ε ∈ (0,1)`. Matches. |
| H-03 | `Phase98Headlines.ae_lebesgue_naturalOrder_twoSided_law` | `Phase98HeadlineClosures.lean:334` | Lebesgue measure on `[0,1)`, no extra decay hypothesis. Matches. |
| H-04 | `Phase98Headlines.ae_subexponential_orderFree_twoSided_trialIndex_law_uncond` | `Phase98HeadlineClosures.lean:41` | The list is chosen before the full-measure set. Matches. |
| H-05 | `Phase98Headlines.ae_subexponential_plain_and_timed_descCost_twoSided_law_uncond` | `Phase98HeadlineClosures.lean:68` | Literal branch; timed rates require the clock to pay the first star-failure copy. Matches. |
| H-06 | `Phase99PrintClosure.baseRange_printed_consecutive_bases_law` | `Phase99PrintClosure.lean:765` | Printed integer-tail decay, four printed ranges, eventual finiteness, real log limits, first-failure rates and bit-length rates. Matches. |
| H-07 | `Phase99PrintClosure.baseRange_printed_lebesgue_consecutive_bases_law` | `Phase99PrintClosure.lean:809` | Lebesgue corollary of H-06. Matches. |
| H-08 | `Phase99PrintClosure.ae_subexponential_countable_admissible_lists_twoSided_law` | `Phase99PrintClosure.lean:1033` | Countable family precedes the set; every list, tolerance and scan. Matches. |
| H-09 | `Phase99PrintClosure.ae_subexponential_concreteLiteralMachine_twoSided_law` | `Phase99PrintClosure.lean:1541` | Concrete literal machine; linear clocks above and below `a(ε)`; no equality case. Matches. |
| H-10 | `Phase99PrintClosure.ae_subexponential_bitCapped_descCost_dichotomy` | `Phase99PrintClosure.lean:1728` | Bit-cap dichotomy; timed success still requires the copy clock. Matches. |
| H-11 | `Phase99PrintClosure.repeatedTrial_asymptotic_rate_conversion` | `Phase99PrintClosure.lean:2302` | Conversion from the deduplicated rate, with liminf, limsup, infinite-rate and exact-`θ` clauses. Matches. |
| H-12 | `Phase98Quadratic.quadratic_irrational_discrepancy` | `Phase98QuadraticTrace.lean:659` | One trace index, then every `ε ∈ (0,1/2)` for large `N`. Matches. |
| H-13 | `Phase98Quadratic.sqrt_two_capped` | `Phase98QuadraticTrace.lean:993` | `N ≥ 145`, capped base `≤ 2^N`, both discrepancies `> 7/16`, surrogate acceptance. Matches. The boundary correctly denies strict half. |
| H-14 | `Phase98Quadratic.phi_capped` | `Phase98QuadraticTrace.lean:1012` | Same form at `N ≥ 113`. Matches. |
| H-15 | `Phase99StrictHalf.quadratic_irrational_strict_half` | `Phase99StrictHalf.lean:627` | `N ≥ 3`, star and extreme `> 1/2`, star margin `(⌊N/2⌋+1)/N − 1/(4N)`. Matches. |
| H-16 | `Phase99StrictHalf.sqrt_two_strict_half` | `Phase99StrictHalf.lean:640` | Zero extra arithmetic hypothesis. Matches. |
| H-17 | `Phase99StrictHalf.phi_strict_half` | `Phase99StrictHalf.lean:647` | Zero extra arithmetic hypothesis. Matches. |
| H-18 | `Phase99Weyl.exists_small_fract_pow` | `Phase99WeylSteering.lean:118` | Irrational `α`, `d ≥ 1`, `w > 0`, some `q ≥ 1` with `0 < {α q^d} < w`. Matches. |
| H-19 | `Phase99Weyl.exists_gf715` | `Phase99WeylSteering.lean:185` | Qualitative witness for `0 < {−12 A⁴ x q⁴} < 1/(32N)`. Matches. |
| H-20 | `Phase99Mixed.NormNegOneUnitData.strict_three_quarters` | `Phase99MixedTraces.lean:729` | Unit data, irrationality, `N ≥ 5`, extreme discrepancy `> 3/4 + 1/(8N)`, no steering premise. Matches. |
| H-21 | `Phase99Mixed.sqrt_two_strict_three_quarters` | `Phase99MixedTraces.lean:758` | Horizon only. Matches. |
| H-22 | `Phase99Mixed.phi_strict_three_quarters` | `Phase99MixedTraces.lean:762` | Horizon only. Matches. |
| H-23 | `Phase99OppositeNorms.sqrt34_unsteered_discrepancy` | `Phase99OppositeNorms.lean:2105` | `N ≥ 2`, extreme discrepancy `> 3/4 − 13/(16N)`. Matches. |
| H-24 | `Phase99OppositeNorms.sqrt34_conditional_steered_five` | `Phase99OppositeNorms.lean:2110` | Conditional on `q ≥ 1` and `0 < {−7500 √34 q⁴} < 1/(32N)`. Label `Conditional`. Matches. |
| H-25 | `Phase99OppositeNorms.sqrt34_conditional_steered_three` | `Phase99OppositeNorms.lean:2122` | Same form with coefficient `−972`. Label `Conditional`. Matches. |
| H-26 | `Phase99OppositeNorms.searchFree_quartic_central_zero` | `Phase99OppositeNorms.lean:1267` | Conjugate products `−v` and `v` force vanishing constant coefficient. Matches. |
| H-27 | `Phase99OppositeNorms.c1G_autocorrelation_of_div` | `Phase99OppositeNorms.lean:1571` | `t.1 * t.2 = −2` and `h = (−t.1/t.2, −t.2/t.1)` give the two-term autocorrelation. Matches. |
| H-28 | `Phase99OppositeNorms.sqrt3_unsteered_discrepancy` | `Phase99OppositeNorms.lean:2176` | Unsteered `√3` margin below three quarters. Matches. |
| H-29 | `Phase99OppositeNorms.sqrt3_conditional_steered` | `Phase99OppositeNorms.lean:2181` | Conditional on `0 < {12 √3 q⁴} < 1/(32N)`. Label `Conditional`. Matches. |
| H-30 | `Phase99OppositeNorms.sqrt3_no_rational_norm_neg_one` | `Phase99OppositeNorms.lean:2205` | `r ≠ 0` and `p² − 3q² ≠ −r²`. Matches. |
| H-31 | `Phase99OppositeNorms.sqrt34_no_norm_neg_one_unit` | `Phase99OppositeNorms.lean:2243` | `a² − 34 b² ≠ −1`. Matches. |
| H-32 | `Phase99Mixed.NormNegOneUnitData.unsteered` | `Phase99MixedTraces.lean:660` | Unit data and `N ≥ 2`; irrationality is not a premise of this declaration. Matches. |
| H-33 | `Phase99PrintClosure.baseRange_printed_fixed_const_positive_lower_rate` | `Phase99PrintClosure.lean:833` | One-constant printed decay yields `0 < liminf`, not rate equality. Matches. |
| C-01 | `Phase92Field.mvField_main_theorem` | `Phase92FieldTheorem.lean:819` | Infinite classes, positive sums, algebraic independence over `ℚ`, normality and exponent two of nonconstant rational images, joint uniformity criterion, two effective onsets. Matches. |
| X-01 | `Phase65JointDigits.e_pi_log2_algebraicIndependent` | `Phase65JointDigits.lean:1515` | `SchanuelStatement → AlgebraicIndependent ℚ ![e, π, log 2]`. Label `Conditional`. Matches. |
| X-02 | `Phase98Quadratic.surrogate_accepts_below_half` | `Phase98QuadraticTrace.lean:893` | `AcceptsTwoGap 4 2 (1/5)` and extreme discrepancy `< 1/2`. Matches. |
| X-03 | `Phase98Upper.not_upperTaperTestHypothesis_of_one_le` | `Phase98UpperTest.lean:109` | `ε ≥ 1` and `s < 2r` refute the upper-test structure. Matches. |

The shared consumer predicates `decay`, `full`, `rate`, `cost`, `pays`, `fourRanges`, `consecutive`, `half`, `capped`, `strict`, `near` and `steer` unfold to the corresponding theorem formulas. The Hail consumer accepted every equality, so those unfoldings are definitional at this pin. Every reported source line contains the short declaration name. Every selected theorem used exactly `{propext, Classical.choice, Quot.sound}`.

The helper predicates live on the consumer side. A reader still has to compare those predicates, and the underlying definitions of star discrepancy, extreme discrepancy, range and cost, with the printed claims. The type comparison checks that the named theorem has the written Lean type.

## 3. LS-85 control and conditional counterexamples

C-01 restates the six conjuncts of `mvField_main_theorem` (`Phase92FieldTheorem.lean:819–854`), including the product onset `mvEffectiveOnset 3 3 1728 mvProd3_c0 mvProd3_C0` and the quotient onset `mvEffectiveOnset 4 3 1728 mvQuot3_c0 mvQuot3_C0`. The report labels the row Kernel-verified and limits the claim to the constructed selector over `ℚ`.

X-01 is the GF-560 implication from `SchanuelStatement` (`Phase65JointDigits.lean:1432–1435`, `:1515–1516`). The report labels it Conditional and states that only the implication is verified.

X-02 is the finite surrogate control at `x = 1/5`, base 2, `N = 4` (`Phase98QuadraticTrace.lean:893–894`). Acceptance of the two-gap test coexists with extreme discrepancy below one half.

X-03 records that the upper-test structure fails for `ε ≥ 1` whenever `s < 2r` (`Phase98UpperTest.lean:109–110`). That is the advertised counterexample to dropping the tolerance restriction.

H-24, H-25 and H-29 keep their steering windows as explicit hypotheses and are labeled Conditional. H-20, H-21 and H-22 remain Kernel-verified because `exists_gf715` discharges the multiplier inside the mixed-trace development.

## 4. Ten negative fixtures

The documented command included `--run-negative-fixtures`. Each fixture exited 1:

| Fixture | Exit | Diagnostic |
|---|---:|---|
| inequality | 1 | Type mismatch |
| hypothesis | 1 | Type mismatch |
| clock | 1 | Type mismatch |
| quantifiers | 1 | Type mismatch |
| surrogate | 1 | Type mismatch |
| axiom | 1 | Unauthorized axiom fake_ax |
| promotion | 1 | manifest integrity mismatch |
| omission | 1 | manifest integrity mismatch |
| swap | 1 | manifest integrity mismatch |
| stale-pin | 1 | revision mismatch |

The first five mutate the consumer claim: a non-strict half inequality, deletion of `N ≥ 3`, reversal of the clock threshold, interchange of list and set quantifiers, and replacement of a discrepancy bound by surrogate acceptance. The axiom fixture adds `fake_ax`. Promotion, omission and swap mutate a disposable manifest copy and fail the SHA-256 lock before any compilation. The stale-pin fixture invokes the public command with revision `0` × 40.

## 5. Report content and unverified scope

The successful `report.txt` begins:

```
Selected formal claims only — PASS
Commit 0a3a0bac40b36b7612e0ee65061ee71ede9bb571  tree 27fe0581b3aac7262f7adf80b268c3a361dee311
```

The next block is **Unverified scope and holds**. It states that only the listed formal propositions were tested, that the 97 unassessed pre-93 rows remain unassessed, that a theorem domain restriction is distinct from an outstanding proof obligation, and that paper arguments, external inputs, omitted claims and the three paper-heavy draft holds remain. It ends that neither kernel checking nor cross-model review is independent human peer review. The report contains 37 `PASS` rows and 10 `Rejected` lines. It contains no release-clearance badge.

Each row prints the identifier, epistemic label, plain-language title, qualified declaration, source line, assumptions, proof boundary, type-comparison status, axiom list and consumer command. Those titles and assumptions match `manifest.json`. Conditional rows H-24, H-25, H-29 and X-01 are visibly labeled Conditional.

`report.json` is 42,837 bytes, SHA-256 `4c664e1fa406fd90993f803244f1629fa427da0c1d816e80b91c23254f4f1cab`, with 0 CR bytes. `report.txt` is 23,881 bytes, SHA-256 `5d0e691e6d083727319797a7cab0d092d116abda3e6ce4a493a3402f5fffff67`, with 0 CR bytes. Neither report contains a host path.

## 6. Fresh Hail operator run

A fresh detached checkout of `0a3a0bac40b36b7612e0ee65061ee71ede9bb571` was created on Hail. Cached packages were copied into that checkout's `.lake/packages`. The package-cache source tree was left untouched. The documented command was then run from the checkout root:

```bash
export PATH="$HOME/.elan/bin:$PATH"
bash scripts/owner_replay.sh --expected-rev 0a3a0bac40b36b7612e0ee65061ee71ede9bb571 --run-negative-fixtures --out-dir "$OUT"
```

The command used a private copy of the cached packages, rebuilt the ten consumer imports with `lake build --wfail`, elaborated `OwnerReplay.lean` with `-DwarningAsError=true`, and replayed 122 project modules individually with `leanchecker`. Build and consumer logs contain 0 `error:` lines and 0 `warning:` lines. Lean reported version 4.36.0. The scratch clone was removed on completion. The operator checkout remained at the pinned commit with a clean `git status`.

| Stage | Seconds |
|---|---:|
| checkout | 0.967 |
| dependencies | 7.138 |
| project_build | 607.028 |
| consumer | 3.385 |
| kernel wall | 391.335 |
| fixtures | 20.504 |
| total | 1034.869 |

The kernel wall time is shorter than the sum of the 122 individual checker times because four checker processes overlap. The public command always rebuilds the project modules.

Working-copy and Git-blob hygiene on the reviewed pin: `scripts/owner_replay.sh` and the five `notes/phase99/OwnerReplay/` files contain 0 CR bytes. The OwnerReplay sources contain no private host path and no local filesystem URI.

All temporary Hail directories and files matching the operator-replay prefix were deleted after the hashes were recorded. A subsequent listing found none remaining.

## Scope of this verdict

This ACCEPT covers the documented owner-replay procedure, the 37 selected type translations, the LS-85 control, the three extra control rows, the ten negative fixtures, receipt-mode fail-closed checks of status, commit and tree, and one fresh Hail run at `0a3a0bac40b36b7612e0ee65061ee71ede9bb571`. It does not certify paper proofs, external inputs, the 97 unassessed historical rows, manuscript holds, bit complexity, the GF-697 compiler, or fixed-base normality of the named quadratic examples. Automated replay and Lean checking are not independent human peer review.
