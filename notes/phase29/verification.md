# Phase 29 verification

The research checkpoint is commit [80e547a](https://github.com/eldernos/MathematicsResearch/commit/80e547a019c3c69053479de7a61c5a765ab49b57), directly following Phase 28 at `7b08a1f`. The research diff covers 41 files. Named public theorems and lemmas increased from 2,320 to 2,470, audited declarations from 2,834 to 3,015, registered results from 255 to 263, and regression tests from 216 to 221. Of the 150 additions to the named index, 65 belong to [ConstraintSynthesis.lean](../../NormalityChecker/ConstraintSynthesis.lean) and 85 to [ModularHyperbolaBijection.lean](../../NormalityChecker/ModularHyperbolaBijection.lean).

## Delegated work and review verdicts

The original Phase 29 run launched 13 child assignments. Eleven returned their assigned deliverables. Two further attempts contributed to the history of the second Lean module. The Gemini author hit quota after writing the draft, and the first repair was interrupted. Codex completed the repair. The counts below include both attempts.

**Six Gemini 4 Neon assignments on Antigravity**

1. Track A developed the common space of stationary word distributions, the three joint bounds and the 49-entry barrier atlas. [Proof and worked controls](distributional-constraint-synthesis.md)
2. Track B developed the missing-digit countermodels for π, the multiscale test for ln 2, and the Pell excursion criteria for √2. [Classical frontiers](classical-targeted-frontiers.md)
3. Tracks C1, C3 and C5 shared one assignment. It audited Papers XIV and XV and wrote five specialist challenge packets. The Paper XV audit found a missing growth hypothesis at the endpoint α = 1 and an initial-index error. [Paper XIV audit](paper14-synthesis-audit.md) · [Paper XV audit](paper15-audit.md) · [Challenge packets](challenge-packets/)
4. Track D1 formalized the modular-hyperbola strip count, the continued-fraction transfer operator and its grid certificates. [Lean source](../../NormalityChecker/ModularHyperbolaBijection.lean)
5. Track D2 produced the initial 3,147-line constraint-synthesis draft. Its first compiler pass exposed proof errors, and the agent reached its quota before completing the module. The final 3,284-line source includes the subsequent repairs. [Lean source](../../NormalityChecker/ConstraintSynthesis.lean)
6. Track E3 proved the finite-distribution identities on paper and supplied exact enumerations of the toy examples. [Finite-distribution note](cryptographic-distinguisher-scope.md)

**Six Grok 4.7 assignments on Cursor**

1. The Stage 0.2 reviewer reconstructed the E*(4) argument from the stated external theorem to the carry deficit. Its verdict was **survives**, with zero critical, major or minor findings. The analytic input retains its unrefereed-preprint label. [Audit](reviews/audit-e-star-4.md)
2. The Track A reviewer requested revisions with **two major and five minor findings**. The major findings concerned the infeasible equality witness for A5.3 and the attribution of two external Lean hypotheses in barrier BA-48. [Draft review](reviews/track-a-review.md)
3. The Track B reviewer requested revisions with **two major and seven minor findings**. The note described the wrong primes and ranks for the Hankel checks and gave the wrong accounts of Stephan’s two proofs. [Draft review](reviews/track-b-review.md)
4. The Track C2 reviewer reconstructed the Paper XVI argument and recorded **one major and four minor findings**. The major finding concerned the manuscript version. The stronger theorem is developed in the research notes, while the candidate manuscript still presents v1.0. [Paper XVI audit](paper16-end-to-end-audit.md)
5. The Track E3 reviewer accepted the finite identities with **zero major and four minor findings**, including a complexity bound for a membership test and the scope of a citation. [Draft review](reviews/track-e3-review.md)
6. The first Track D2 repair began diagnosing the compiler failures. The owner requested a switch to Codex, and this assignment was interrupted before verification.

**One GPT-6.2 Sol assignment on Codex.** The replacement Track D2 agent repaired the Lean draft and built it on Hail with zero errors, warnings or proof placeholders. Its result reached the original parent after that parent had exhausted its Gemini quota.

**Coordinator closeout.** The Codex takeover incorporated the Track A and B corrections, imported both Lean modules into the root, registered GF-76 through GF-83, regenerated the indexes and reran the full verification. The A and B verdicts above record the independent reviews of the drafts. For the repaired versions the evidence is the revised arguments, exact certificates and kernel checks described below. No additional independent agent issued a post-repair verdict. [Repair details](#disposition-of-the-mathematical-reviews)

## Lean and kernel replay

Hail used the repository’s pinned Lean toolchain in an isolated source directory. Both new modules are public imports of `NormalityChecker`. The root build completed 8,824 jobs. The audit examined 3,015 public theorem declarations, including imported theorems beyond the 2,470 named declarations in the README index. Its permitted axioms are `propext`, `Classical.choice` and `Quot.sound`. The audit rejects a declaration that depends on another axiom. [Audit code](../../Audit.lean) · [Declaration index](../../docs/theorems.md)

The localized joint-normality test, all 280 source-module replays, the separate root replay, all eight manuscript companion check directories, and all three examples in the library guide passed. The index was regenerated after the build and checked again after the portal generated the README. The Linux verification entry point is [scripts/verify.sh](../../scripts/verify.sh).

```sh
lake build
lake env lean Audit.lean
lake env lean scripts/test_localized_joint.lean
lake env leanchecker NormalityChecker.ConstraintSynthesis
lake env leanchecker NormalityChecker.ModularHyperbolaBijection
NORMALITY_UPDATE_THEOREM_INDEX=0 lake env lean scripts/readme_theorems.lean
```

## Exact computations and publication checks

- The constraint script passed 7,992 integer or rational assertions, including 49 barrier records, three combined theorems, sharpness witnesses and a redundant-constraint control. The classical frontiers script passed 5,632 exact checks, 493 enclosure checks and one consistency check. The finite distribution script matched all 14 recorded output lines and 3,565 exact checks. [Constraint synthesis](../../scripts/phase29_constraint_synthesis.py) · [Classical frontiers](../../scripts/phase29_classical_frontiers.py) · [Finite distributions](../../scripts/phase29_toy_crypto_distinguishers.py)
- All seven Phase 28 research scripts also passed on the checkpoint worktree, including the finite applications script with `--check-note`. The expansion atlas validates 45 entries. The classical and family benchmark rosters are the same files as at the Phase 28 baseline. [Expansion validator](../../scripts/phase27_expansion_atlas.py) · [Benchmark definitions](../../docs/benchmarks/SCHEMA.md)
- All 221 regression tests passed. The portal verified 263 registered results. The bibliography and citation checks, strict site build and all 18 figure variants passed. Release verification checked source companions and SHA-256 hashes for all 15 archived manuscripts with history verification enabled. [Repository checks](../../scripts/verify.sh) · [Release verifier](../../papers/check_release.py)

```sh
python3 -B scripts/phase29_constraint_synthesis.py
python3 -B scripts/phase29_classical_frontiers.py
python3 -B scripts/phase29_toy_crypto_distinguishers.py --check-note
python3 -B scripts/phase27_expansion_atlas.py
python3 -B -m unittest discover -s scripts -p 'test_*.py'
python3 -B scripts/figures/build.py --check
python3 -B scripts/portal.py check --strict
python3 -B scripts/check_citation.py
python3 -B scripts/site.py bib --check
python3 -B scripts/site.py build --strict --out "$(mktemp -d)"
python3 -B papers/check_release.py --require-all --verify-history
```

## Disposition of the mathematical reviews

The reports retain the findings against the drafts they reviewed. In Track A, the A5.3 equality distribution now has three components. The certificate evaluates each required marginal of the explicit witness. It also constructs the square-insertion prefixes on their stated half-open index range. The note distinguishes the convenient rational floor and upper bounds from the sharper input constants. [Original Track A review](reviews/track-a-review.md) · [Revised proof](distributional-constraint-synthesis.md)

Track B now gives the six primes and 23 prime/rank windows behind the 69 Hankel tests, the two correct CC-08 residue classes, and the tested range for the quiet-band congruences. The finite two-block example is distinguished from the infinite reset theorem. The Pell check uses the theorem’s value 7 for the maximum return-gap bound at height 5. The folding proof gives the rational-approximation constants for both affine images. Section 4.4 was checked against §§3–4 and Appendix A of Stephan’s preprint, including the dyadic shift, the smooth map and the two external Lean hypotheses. [Original Track B review](reviews/track-b-review.md) · [Revised proof](classical-targeted-frontiers.md) · [Stephan’s primary text](https://arxiv.org/html/2610.21899v1)

The E*(4) paper audit depends on an unrefereed external input. Only the carry implication with its explicit hypotheses is kernel-verified. The finite distribution identities have a separate formal proof. Cross-model review is not independent human peer review. [E*(4) reconstruction](reviews/audit-e-star-4.md) · [Finite distribution review](reviews/track-e3-review.md) · [Formal statements](../../NormalityChecker/ConstraintSynthesis.lean)

## Reproducible candidate manuscript builds

Hail built the seven existing candidates twice from an isolated copy of commit `80e547a`. Both passes used the repository’s `papers/build.sh` with explicit candidate directory names, fresh TeX output directories and `SOURCE_DATE_EPOCH=1795547923`. Each build resolved its citations and cross-references. All seven pairs had identical SHA-256 hashes. These builds cover the existing texts. The proposed XIV and XVI v2.0 revisions belong to Phase 30.

```text
af463261427fc89e8bff72cf6c35d88baa01423d9a72a87cb054cef814b7a4c6  papers/07-synthetic-expansions-v2/paper.pdf
5cbc3437b5829484ca7397eae371770fd960d82468497c0243376c66cd73a74e  papers/11-generating-functions-digits/paper.pdf
9f7dfe6a0efadcc8579506b793ca177e1861003ddc1de13d106a7e01f22ffaea  papers/12-all-prime-normality-exponents/paper.pdf
778e4108bd2bd34be0e0cdfa06ed4939d27be0f0b8479e80f87c6edec553c793  papers/13-reciprocals-and-kernel-tower/paper.pdf
819fedf564cbed01ef4b29effdef6f79bed7eefbe6ce43305c4df9a5edf1d5f2  papers/14-dense-digit-mass-lambert/paper.pdf
4b4cfeeed99f47464d4de934376878e1460d972663f2b4aabcf0d63a9e5c9c16  papers/15-reciprocal-discrepancy-spectra/paper.pdf
f04e16a82f0e14f09922350623ee058cfb7e80a6170a007be6f7a7099c51ae81  papers/16-computable-badly-approx-normality/paper.pdf
```

The closing comparison with the primary notes also corrected the Track B tables. They now identify the signed coefficients of E₊(8), the distinct marked-collision questions for E(4) and E(2), Euler’s product in the Euler-square theorem, and the reciprocal Lambert value C₃,₂. The reciprocal Stoneham row identifies the odd truncation numerator as the denominator after inversion. [Corrected frontiers](classical-targeted-frontiers.md) · [Marked pair laws](../phase28/lambert-intrinsic-classifications.md) · [Euler-square theorem](../phase28/modular-reciprocal-boundaries.md) · [Reciprocal definitions](challenge-packets/04-reciprocal-stoneham.md)
