# Phase 31 verification and review

## Revisions and scope

Phase 31 starts at `539f8242fe85725422b69633c07059d954cd72e9`. The Phase 30 hosted Lean run passed on this head. The Phase 31 integrated research, including the sieve-constant correction and the expanded registry, is at [840cc7d](https://github.com/eldernos/MathematicsResearch/commit/840cc7df7c3d9e7fd5b5783a1d6ccd1da65c21f1). The project branch is `research/phase-31-arithmetic-innovation-laws`. All mathematical review assignments used Codex. Cross-model review is not independent human peer review. [Baseline verification](https://github.com/eldernos/MathematicsResearch/actions/runs/46300464543) · [Independent Phase 30 scope check](reviews/phase30-baseline.md)

## Kernel and registry

The five new Lean modules supply 77 indexed public theorems and lemmas. The additions are 27 in [InnovationInformation](../../NormalityChecker/InnovationInformation.lean), 12 in [TaylorInnovationTails](../../NormalityChecker/TaylorInnovationTails.lean), 13 in [CapTwoJointWeyl](../../NormalityChecker/CapTwoJointWeyl.lean), nine in [GuardedTranslations](../../NormalityChecker/GuardedTranslations.lean) and 16 in [LambertTransitionWindows](../../NormalityChecker/LambertTransitionWindows.lean).

The root build and global axiom audit include all five modules. The finite signed-residue law, terminal cylinder mass, empirical information bounds, higher Taylor moments, actual logarithm neutral-block identity, joint-Weyl transfer, finite fair-capital lemmas, guarded counts and the Lambert carry-to-transition implication have kernel proofs. The analytic tower construction, the countable limiting arguments and the sieve estimates are paper proofs. The permitted axioms in the formal results are `propext`, `Classical.choice` and `Quot.sound`.

The new records run from GF-95 to GF-109. The portal recognizes identifiers of more than two digits and orders each family numerically. Regression coverage includes the transition from GF-99 to GF-100. The convergence atlas records 22 clocks and eight separately identified observables. The observables link their calibration, count, application, counterexamples and limitations to existing representations and to the 57-record barrier atlas. [Atlas definitions](../../docs/atlas/CONVERGENCE_SCHEMA.md) · [Result registry](../../docs/registry/GF.toml)

## Integrated Hail checks

A clean checkout of the research commit passed 229/229 unit tests, the 8,844-job Lean build, the 3,213-declaration axiom audit and the 2,614-entry index check. All 288 source modules passed independent kernel replay, followed by the separate root replay at the exact research SHA. The strict portal verified 289 registered results and 270 portal Markdown files. The 26-file strict site build, citation and bibliography checks, 18 figure variants, and source, SHA-256 and history checks for all 15 archived manuscripts passed. The 50-entry classical roster and its underlying benchmark file are identical to the Phase 30 baseline. BF-18 and BF-26 update the ordinary Lambert results, and BF-20 records the cap-two tower. Their roster identifiers and categorical status fields are preserved.

All seven new research programs passed on native Windows and Hail. Their full default transcripts matched after normalizing line endings. The archived baseline syntheses, updated 57-record barrier validator and 45-record expansion validator passed. [Hosted manuscript check](https://github.com/eldernos/MathematicsResearch/actions/runs/46319726856) · [Hosted Lean job](https://github.com/eldernos/MathematicsResearch/actions/runs/46319726880)

## Mathematical reviews

- **Entropy, signed fibres and collision estimates.** Independent reviews checked the half-open permutation, exceptional list costs, overlapping starts, all-radix transfer in the observed radix, the Walsh normalization and Stoneham controls. Repairs distinguish proximity from equality at atoms, cap the short-record endpoint count, allow the witnessing cylinder to vary by prefix, and count the sole Walsh coordinate once at length one. [Entropy review](reviews/entropy-transfer.md) · [Collision review](reviews/collision-energy.md)
- **Taylor states and marked measures.** The fixed-radius argument supplies atomlessness. The theorem-eligible lag-31 near-coincidence count excludes the start at 93 and is ten. The paired-denominator test retains its wider lag domain. The marked 010 certificate and its separate countermodels passed. The joining inequality for normal translates is credited to the earlier entropy argument of Bergelson and Downarowicz. The new finite guard inequalities and their numerical consequences are stated separately. [Taylor review](reviews/taylor-arithmetic.md) · [Marked and guarded review](reviews/marked-translations.md)
- **Relative cap two and iteration.** The two reviewers separately reconstructed the relative selection, quantitative tests, effective real closure, uniform field inclusions, least-stage procedure, joint-Weyl condition and sharp continued-fraction constants. The revised text specifies effective complete child lists and the scope outside an arbitrary starting field. Exact tests compare both endpoints of the exceptional q=2 witness. [Selection review](reviews/relative-selection.md) · [Field tower review](reviews/field-tower.md)
- **Classical applications.** The proofs keep the natural decimal π band separate from actual disagreements. Reviews checked mixed-word counts for factorial carries, fixed and variable Pell starts, the finite-observable reduction for the marked Lambert criterion, reciprocal Taylor denominators and the modular depth result. The Pell challenge now uses uniform tail quantifiers. [Classical audit](reviews/classical-refinements.md)
- **Ordinary E(4).** One referee independently reconstructed the full infinite-carry and upper-sieve proof. The first attempt at a separate explicit-constant audit stopped with an HTTP 400 provider error. The restarted Codex assignment completed that audit, checking the coprimality condition in the Selberg weights, the limiting factor 48/47, the CRT remainder, coverage at least 174887/235247 and both disjoint transition orientations. Its bound is *D*⁺ ≤ 1−2⁻¹⁶. Only the actual-series transfer from the arithmetic hypotheses is claimed as kernel-verified. [Ordinary Lambert proof review](reviews/ordinary-e4.md) · [Restarted independent constants review](reviews/ordinary-e4-constants.md)

The integrated post-repair reviewer accepted the mathematical claims and benchmark scopes at the verified research commit. Its two remaining wording corrections are now in the primary notes: the atomlessness proof uses a fixed-radius estimate before shrinking the radius, and the missing-7 countermodel translates the even Machin partial sum itself. The phase used 22 Codex child assignment attempts: ten delivered research or formalization, eleven delivered independent reviews or rechecks, and one constants-review attempt failed before its successful restart. The coordinator separately supplied the guarded-translation module and its arithmetic applications. [Final independent disposition](reviews/final-disposition.md)

## Reproduction

Run the following from the project root with the pinned toolchain on Hail. The main verification script builds, audits axioms, checks localized results, validates companion manuscripts and generated files, and replays the modules and the root. Independent per-module replays may be run in parallel.

```sh
bash scripts/verify.sh
python3 -B scripts/phase31_entropy_transfer.py
python3 -B scripts/phase31_log_two_arithmetic.py
python3 -B scripts/phase31_marked_coupling.py
python3 -B scripts/phase31_cap_two_fields.py
python3 -B scripts/phase31_classical_frontiers.py
python3 -B scripts/phase31_lambert_reciprocal.py
python3 -B scripts/phase31_guarded_translations.py
python3 -B scripts/phase27_expansion_atlas.py
python3 -B scripts/phase29_constraint_synthesis.py
python3 -B scripts/figures/build.py --check
python3 -B papers/check_release.py --require-all --verify-history
```
