# Verification receipt — Candidate A, version 2.0

Candidate: *Digit Asymmetry and Simple Nonnormality in Signed Lambert Series*, unreleased candidate v2.0, assembled 3 December 2026 (Phase 43, `W1-P2-PaperCD-Sonnet`). Research and Lean checkpoint `20df915da5b16ba7548c9eaa8d7c7234adaefd30`; the project-wide eight-stage Hail verification for that checkpoint and the GitHub Actions receipt are recorded in the Phase 42 W4 receipt commit `b25ee4f655c9362c70478028b3d3f03fd16108d6`. This version supersedes the unreleased [v1.0 receipt](../candidate-a-signed-lambert-v1/VERIFICATION.md), which is unchanged. [Claim ledger](LEDGER.md) · [Readiness](PRIORITY_AND_READINESS.md) · [Metadata](metadata.toml)

**Cross-provider AI review is not independent human peer review.** Nothing below is a referee report.

## Manuscript build (Hail)

| Item | Result |
|---|---|
| Host | `ssh hail` (Linux, TinyTeX); no WSL |
| Directory | clean `/tmp/phase43-p2-canda` (original build) and `/tmp/phase43-p2-repair-a` (rebuild after the Phase 43 R6 repairs, `Repair-P2-PaperCD-Sonnet`), and `/tmp/phase44-p1-repair-d` (rebuild after the Phase 44 re-review repairs, `W2-P1-Repair-ABCD-Sonnet`), each removed after copying the PDF |
| Sequence | `pdflatex`, `bibtex`, `pdflatex`, `pdflatex` (`SOURCE_DATE_EPOCH=1796169600`, `TZ=UTC`) |
| Pages | **23**, US letter |
| Undefined references / citations | 0 / 0 |
| BibTeX | 11 entries, all cited, 0 warnings |
| Overfull boxes | 0 |
| Underfull boxes | 1, cosmetic |
| `paper.pdf` SHA-256 | `fbe9fddb2958920f0e9d5fe2318b0156eb240ca575f3c408d5a286056041af33` (the Phase 43 hash `56a68c74...`, 19 pages, is superseded) |
| Size | 596,271 bytes (copied back as `gzip -c | base64 -w0` decoded in Python; SHA-256 identical on Hail and locally) |

The PDF was compiled on Hail from `paper.tex`, `byline.tex` and `references.bib` in this directory and copied back unchanged. If any of them changes, rebuild on Hail and replace the hash. The page images of selected pages were inspected after the original build, before the R6 repairs; no lost braces, literal commands, missing symbols or clipping were seen there. After the Phase 44 repair rebuild (Prop. `moments` for the Phase 36 factorial-moment interface; selector inequalities S1, S2 and the per-stage script table; the uniform `k ≥ 30` tail; cone normalization; the least-bit phase law derived from Granville–Soundararajan Cor. 1 with divergence of the Halász distance; `ḡ` per block versus `κ` per bit; the spectrum theorem relabelled as a cited Phase 37 result) the log was rechecked (0 undefined references or citations, 0 BibTeX warnings, 0 overfull boxes, 1 underfull box, 23 pages; `SOURCE_DATE_EPOCH=1796169600`) and `checks/replay_certificates.py` was re-run (all replay assertions passed); no page image was re-inspected.

## Statement-to-declaration map (pinned at `20df915`)

Kernel-verified declarations that the manuscript quotes. Line numbers are those of the pinned checkpoint. `NormalityChecker/` at `20df915` is identical to `b4c8865` except for the new file `NormalityChecker/ArithmeticOptimization.lean` (`git diff --stat b4c8865 20df915 -- NormalityChecker`: one file, 1,412 insertions), so the 23 declarations of v1.0 are unchanged; each was found by name in the pinned files in this task.

| Manuscript statement | Lean declaration | Line |
|---|---|---|
| Prop. 2.1 coefficient valuation and decomposition | `SignedLambertAsymmetry.coefficient_valuation`, `coefficient_decomposition` | 44, 52 |
| Cubic minorant and integral (`k ≥ 78`) | `SignedLambertAsymmetry.p3_minorant`, `Q3_integral` | 102, 117 |
| Prop. 3.1 signed-floor conservation | `SignedBorrowClosure.floor_sub_bounds`, `signed_digit_succ`, `signed_prefix_conservation` | 25, 91, 122 |
| NAF block floors `1/4, 1/4, 9/32` | `SignedBorrowClosure.naf_block_floors` | 343 |
| Asymmetric normalization (finite multisets) | `JointArithmeticFrontiers.asymmetric_signed_normalization` | 41 |
| Periodic asymmetric normalization | `JointArithmeticFrontiers.periodic_asymmetric_signed_normalization` | 87 |
| Signed suffix borrow | `JointArithmeticFrontiers.signed_suffix_borrow` | 102 |
| Base-16 block costs and uniform floor | `JointArithmeticFrontiers.hexadecimal_block_costs`, `hexadecimal_uniform_block_floor` | 214, 221 |
| Weighted block floors | `FrontierEscape.weighted_block_floors`, `weighted_block_floor_base32_opt` | 1410, 1422 |
| Theorem C(d) | `Base256Lambert.normalIn_of_normalIn_pow`, `erdosBorweinPlusPow_not_normalIn_two_pow`, `erdosBorweinPlusPow_disjunctive_nonnormal`, `erdosBorweinPlus_eight_not_simplyNormal_base256` | 17, 36, 41, 559 |
| Theorem D(d): source-displacement boundary flux and matching credit | `ArithmeticSynthesis.discrete_boundary_flux`, `source_boundary_flux`, `source_disjoint_matching_bound` | 1196, 1214, 1249 |
| Companion `200/(411k)` inequality | `ArithmeticSynthesis.divisor_difference_binary_bound` | 1308 |
| **New:** clamping lemma (Thm B(c)) | `ArithmeticOptimization.mark_one_clamp_exact`, `mark_one_clamp_dyadic` | 1302, 1322 |
| **New:** cyclic carry inequalities (Thm D(d),(e)) | `ArithmeticOptimization.octal_cyclic_carry`, `quaternary_cyclic_carry` | 1344, 1349 |
| **New:** saving at least the modulus (Thm D(e)) | `ArithmeticOptimization.carry_saving_ge_modulus` | 1356 |

**Kernel-verified.** The Phase 42 receipt (`b25ee4f`) reports `Audit.lean` standard axioms only (`propext`, `Classical.choice`, `Quot.sound`), zero `sorry`/`admit`, and `leanchecker` success, and the Lean theorem index lists 2,907 public theorems. The `ArithmeticOptimization` declarations were reviewed in R8 ([`r8-review-lean-sonnet.md`](../../notes/phase42/r8-review-lean-sonnet.md)). **This task did not rebuild Lean.** The line numbers of the five new declarations were read from `NormalityChecker/ArithmeticOptimization.lean` in this worktree (1302, 1322, 1344, 1349, 1356). If a fresh check is wanted, on Hail from a built project root:

```sh
lake build NormalityChecker.ArithmeticOptimization
lake env leanchecker NormalityChecker.ArithmeticOptimization
lake env lean --run Audit.lean      # axiom audit as in docs/verification.md
```

**What Lean does not check here.** The kernel does not verify the passage from finite carry identities to the infinite series: the arrival-set densities, the Bonferroni and local-Gaussian moment bounds, the Poisson–Dirichlet limit, the Halász-type phase equidistribution, the Euler-product transfer, the sieve and capacity arguments behind the coupled saving, or the bounded Fourier criterion. These are written proofs, labelled *Lean-supported paper proof* or *Paper proof*. The Euler tour behind the all-period octal obstruction has no Lean formalization.

## Exact certificates

`checks/replay_certificates.py` reproduces, in exact integer and `Fraction` arithmetic with no floating point, the finite identities quoted in the paper: the coefficient table, the cubic integral `3526006879/6936000000 > 1/2`, the two-state block-floor tables, the base-16 mean `33/16` (recomputed from scratch) and the total-variation inequality checked against the quoted `GF-231` certified arithmetic-cost bound `2.026393745` (a quoted input), the total-variation constant `> 0.009026563`, the companion inequality `200/(411k) < 1/2` for `k = 1, …, 399`, and, **in the new section 7**: (a) `mark_one_clamp_exact` and `mark_one_clamp_dyadic` replayed on a `20 × 20 × 24` box of integers; (b) the octal `(1,2,4)`/`(6,5,3)` and quaternary `(1,2)`/`(2,1)` price vectors, the cyclic carry inequality and congruence with the signed bit value modulo `B − 1`; (c) `carry_saving_ge_modulus`; (d) the congruence argument of `BA-132` replayed exhaustively for `ℓ = 2, 3, 4` and up to three replacement units; (e) exact rational comparisons of the quoted Phase 42 constants (ceilings `0.502541799` and `0.506904887`, the 450-fold ratio of the collective saving to `2.01×10⁻²⁸`, `0.164 < d_0 < 0.1641`, `2.6069 < C_0 < 2.607`).

```sh
python3 -I -B papers/candidate-a-signed-lambert-v2/checks/replay_certificates.py
```

Result: `all replay assertions passed`, exit status 0, **on the Windows host and on Hail** (Python 3.14.4 on Hail; run from a temporary copy in `/tmp/phase43-p2-canda-chk`, deleted afterwards; re-run after the R6 repair from `/tmp/phase43-p2-repair-chk`, deleted afterwards). **Finite certificate.** The script is a reproducibility aid; it is not a substitute for the kernel check and verifies no asymptotic claim. Part (e) compares *quoted* constants; it does not recompute the Stage 6 ceilings or the coupled saving from the underlying sieve.

The larger certificates (octal circulation with 38 states and 77 edges at 2,000,000 digits, the period-3 margin `[−0.008442473, −0.008349579]`, the enclosures at `k = 16` and `k = 15`, the Stage 6 ceilings, the coupled-recoding sieve certificates) are produced by project scripts named in the ledger and recorded in the Phase 41 and Phase 42 Hail gates (see [`notes/phase42/verification.md`](../../notes/phase42/verification.md)). **They were not re-run in this task.**

## Granville–Soundararajan provenance check (Phase 43)

| Item | Result |
|---|---|
| Preprint | arXiv math/9911246, single version, 12 November 1999 |
| Journal record | Canad. J. Math. 55 (2003), no. 6, 1191–1230, doi 10.4153/CJM-2003-047-0; the publication record was confirmed on 3 December 2026 |
| Statement of Corollary 1 | arXiv text, and the journal version (printed p. 1193) read by the Phase 44 cross-provider AI review; the manuscript (§11) derives the least-bit phase law from it |
| Where it is used | the quantitative least-bit phase law only (see the ledger's provenance table, and §11 of the manuscript) |
| Gate | **Open.** The dependence remains conditional on a human check of the journal text (AI review is not human peer review); the bibliographic entry was updated and no label in the paper was strengthened |

## Review summary

* **Method.** Version 2.0 updates the v1.0 manuscript with the Phase 42 results `GF-274` and `BA-132`, the Stage 6 ceilings, the clamping lemma and the Granville–Soundararajan provenance section. The Phase 42 sources ([`w1-lambert-astra.md`](../../notes/phase42/w1-lambert-astra.md), [`w3-cross-track-exploitation-astra.md`](../../notes/phase42/w3-cross-track-exploitation-astra.md)) were reviewed by [R5](../../notes/phase42/r5-review-lambert-gemini.md) and [R7](../../notes/phase42/r7-review-w3-util-gemini.md), and the Lean file by [R8](../../notes/phase42/r8-review-lean-sonnet.md); the repairs they requested (dyadic-coin hypothesis for the clamped squarefree penalty; multi-block minimality; the Lean file) are incorporated or recorded in the ledger.
* **Not done.** No independent AI reviewer of the v2.0 manuscript text; no human reading; no re-run of the large project certificates; no Lean rebuild; no journal-text check of the Granville–Soundararajan statement. **Cross-provider AI review is not independent human peer review.**

## Repository gates run for this commit

Run on the Windows host in this worktree, at the final commit. Only the two directories `papers/candidate-j-automatic-discrepancies-v1/` and `papers/candidate-a-signed-lambert-v2/` are added.

```sh
python -B scripts/portal.py check               # Portal verified ... (exit 0)
python -B papers/check_release.py --require-all # Verified source companions and SHA-256 for 15 manuscripts (exit 0)
git diff --check                                # clean
```

The 15 released manuscripts are unaffected. `papers/candidate-a-signed-lambert-v1/` is unchanged; no file in `papers/manifest.toml`, `papers/alphaxiv-records.toml`, `papers/RELEASES.md` or `papers/CANDIDATES.md`, no archived directory, no release tag and no `main` ref was touched. Nothing was submitted, uploaded to alphaXiv, posted or emailed.
