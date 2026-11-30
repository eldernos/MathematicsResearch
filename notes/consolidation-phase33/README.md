# Phase 33 research consolidation

The integration includes Phase 33 and its earlier research ancestry. The [Phase 33 checkpoint](../phase33/README.md) describes the results at their original scope. The public [README](../../README.md) and [research site](https://eldernos.github.io/MathematicsResearch/) are starting points for the integrated research.

## Git baseline

- Previous `main`: `062e66cfa698de194f8276a67e43133c560ced4f`.
- Phase 33 corrected research verification: `957edbd1fd8cb18bb109d5aefebc4241c108f63a`.
- Phase 33 final research head: `40fb4ef4b3e54a494bfcc5f9132d4896b45ee1c5`. The final changes are limited to the checkpoint notes, assignment ledger and verification receipt. [Hosted verification](https://github.com/eldernos/MathematicsResearch/actions/runs/46461813289)
- Merge base: `22e40fe007561436c7d68cfcf52fd6854c768b25`. The research branch was 69 commits ahead and one behind. The main-only commit is the publication-history merge from [PR #3](https://github.com/eldernos/MathematicsResearch/pull/3).
- Integration branch: `release/phase33-consolidation`. Its initial ancestry merge `aff2b535d7d122d1c813bff94d0929f539bded94` has the same tree as the Phase 33 final research head, `1b05488e5ba210da301e175a6d848cd047210d56`. Both parents are retained.

The [GitHub research release](https://github.com/eldernos/MathematicsResearch/releases/tag/research-phase33) and its [Phase 34 baseline packet](https://github.com/eldernos/MathematicsResearch/releases/download/research-phase33/PHASE34_BASELINE.md) record the integration PR, exact main and merge SHA, hosted runs and deployment receipt. That receipt can name the SHA without changing the tree it identifies.

## Result and benchmark evidence

The permanent rosters retain all 50 classical constants and 27 arithmetic families, including their identifiers, names and formulas or definitions. Regenerating the classical report gives overlapping counts of 5 for normality or simple normality, 10 for nonnormality, 15 for quantified discrepancy, 15 for digit-frequency laws or bounds and 21 for rigorous limitations. The BC-37 advancement is the Phase 33 written reconstruction of the ordinary *E*(2) result. The exceptional-set and countermodel evidence remains distinct from benchmark progress. [Generated progress report](../../docs/benchmarks/progress.md) · [BC-37 proof](../phase33/mira-audit.md)

The registry has 310 results through GF-130 and the Lean declaration directory lists 2,624 public theorems and lemmas. The previous `main` contained 180 registry entries and 1,332 declarations. The atlases have 45 expansions, 61 barriers, 25 convergence frontiers and 13 observables, counted from the source records. The Hail and hosted checks, including the audit and replay totals for the integrated commit, are recorded in the final receipt. [Registry](../../docs/results.md) · [Declarations](../../docs/theorems.md) · [Atlas sources](../../docs/atlas)

## Work and review ledger

- **Integration and archive.** Coordinator checked exact ancestry, the merge tree, fixed benchmark membership and the published PDFs, checksums and alphaXiv records. See the historical [release index](../../papers/RELEASES.md).
- **Public mathematics.** The README and Pages describe the principal results, evidence and open boundaries. The [framework](../../docs/framework.md), [survey](../../docs/survey.md) and [open problems](../../docs/open-problems.md) give the current scopes.
- **Manuscripts.** The [candidate index](../../papers/CANDIDATES.md) records the new sources, the older-paper scope corrections, readiness and the convergence manuscript outline. Earlier candidates and archived manuscripts are preserved.
- **Candidate source provenance.** The many-source manuscript began at `2695ca4bab162d8e31f5e4f1c65dbc6c4a978b15`, Paper XIV v2 at `1277a3d3e16a593ef7c3a9196bbc3bb933ac423a`, and Paper XVI v2 at `069276617619be5fcd2be0431f6d42542c80e877`. Their integrated histories preserve the patches and the subsequent evidence and citation refinements. [Review findings and dispositions](reviews.md)
- **Independent review.** Phase 33 reviews are recorded at the original checkpoint, together with post-repair findings. Consolidation reviews of the public claims and manuscript drafts are linked in the candidate index and final release receipt. Independent AI review is not human peer review. [Phase 33 reviews](../phase33/reviews)
- **Rendered output.** GitHub rendered all seven new README formulas as mathematical fractions, exponents or radicals, with no rendering errors or clipping at 360 pixels. The local Pages build was checked at 320 and 768 pixels, including displayed equations, result navigation and an archived PDF download. After deployment, the live workflow checks the exact commit and all current PDF digests. [Pages verification design](../../docs/site.md)
- **External inputs.** The [exponent-two status audit](external-inputs.md) records which statements are public preprints, what their reported Lean evidence covers and which dependencies need a later audit.

## Reproduce the integration gates

Use the pinned toolchain and the Hail environment described in [verification](../../docs/verification.md). With Mathlib dependencies prepared, run from a clean checkout of the commit named in the final release receipt.

```sh
bash scripts/verify.sh
NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean
git diff --exit-code
python3 -B scripts/portal.py build
python3 -B scripts/portal.py check --strict
for proof in scripts/phase33_*.py scripts/phase32_certificates.py scripts/phase31_*.py; do
  python3 -B "$proof"
done
python3 -B scripts/phase27_expansion_atlas.py
python3 -B scripts/phase29_constraint_synthesis.py
python3 -B scripts/figures/build.py --check
python3 -B papers/check_release.py --require-all --verify-history
```

The standard script covers the Lean build, axiom audit, localized joint tests, per-module and separate root kernel replay, declaration check, Python regressions and strict site checks. Candidate build commands and PDF review receipts are in their source directories. The deployed site records its build commit and checks it against the workflow's exact head.

## Phase 34 starting point

Use the immutable commit in the [baseline packet](https://github.com/eldernos/MathematicsResearch/releases/download/research-phase33/PHASE34_BASELINE.md). The authoritative mathematical statements are the registry scopes, their proof notes, and the Lean declarations where applicable. Use the fixed benchmark rosters and generated progress report for the status of individual constants. Use the convergence and barrier atlases for the hypotheses that remain open.
