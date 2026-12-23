# Phase 87 · Merge readiness

**Recommend a draft PR for Phase 87.** The owner authorized the draft after the research push. Only the branch `research/phase-87-arithmetic-rigidity` is eligible. No merge or manual deployment is requested.

## Base and merge test

[PR #26](https://github.com/eldernos/MathematicsResearch/pull/26) merged the earlier work into main at `3e93272f23a0cbbb05ea41b0cbbae4b2e45eadba`. The merge base is the Phase 86 receipt `3224ea6d25436cbdf68397de40024426ac1456fa`. Both have the same tree, `fc6d1eb75f5497293e4655fcbed126f41ecf7fcb`. The branch still has the dispatch as an ancestor. At source sample `b8df4faf64dc34978f8b65360626ad652ff551d2` the history was one commit behind main and 56 ahead. There were 156 changed files, 20,417 insertions and 135 deletions. The read-only merge probe gave the exact candidate tree `52fd4775642becd39a4606649759e69a89134704`.

The sample precedes the review refresh, lock and receipt. Check both refs again before any merge. An equal merge tree at C permits the tests on C to cover the content of the proposed integration. The receipt changes only the evidence file. If the base changes, compare the new tree before relying on these tests.

## Public access

Public HTTP checks on 23 December UTC returned 200 with matching titles for the site home, reader, results, catalogue, papers, LS-15, GF-505, LS-45, LS-47, LS-51, LS-64, CC-76 and CC-77. The [catalogue](https://eldernos.github.io/MathematicsResearch/catalogue/) contained the Phase 86 entries. The directory URLs for CC-78, CC-79, GF-616, LS-65 and LS-66 returned 404. The [digest](../../docs/digest/README.md) is a Git document, not a deployed directory. The separate Pages path `digest/` returned 404. The [deployment workflow](../../.github/workflows/pages.yml) requires main or an explicit dispatch. A draft PR alone cannot publish the site.

## Draft title

Review Phase 87 — binary returns of logarithms, reciprocal-prime orders and a verified normal square

## Draft body

This phase adds 27 research records, four barriers, 15 Lean modules and 124 indexed theorems and lemmas. The new totals are 903 results, 343 barriers, 428 modules and 5,991 indexed statements. All earlier record fingerprints and the four benchmark rosters are retained. See the [assessment](../../notes/phase87/Results.md), [digest](../../docs/digest/phases-3.md#phase-87) and [independent checks](Reader-check.md).

1. Start with the [one-run estimate](../../notes/phase87/Visits/README.md) and [separate count](../../notes/phase87/Visits/Frequency.md). Check the single exchange in interpolation, integer divisibility, signed error estimate, and common exceptional cover. The [rational extension](../../notes/phase87/Visits/RationalLogs.md) uses rational multiplicative centres. Neither result gives normality. The [source table](../../notes/phase87/Transfer/Sources.md) distinguishes the published inputs from the conditional linear tolerance.
2. Compare the [natural sum](../../notes/phase87/Natural/README.md), the [random law](../../notes/phase87/Reciprocal/Lean.md) and the [perfect family](../../notes/phase87/Reciprocal/Perfect.md). Only finite period and preperiod pairs are excluded for the original decimal number. The formal six-digit implication takes a prime-triple hypothesis.
3. Inspect [SquareBin](../../NormalityChecker/Phase87SquareNormal.lean), the [separate approximation argument](../../notes/phase87/Nonlinear/Arithmetic.md), [harmonic histories](../../notes/phase87/Nonlinear/Harmonic.md), [linear precision](../../notes/phase87/Separation/README.md) and [recovery models](../../notes/phase87/Reconstruction/README.md). Formal Boolean recovery is distinct from its polynomial applications. The new square selector has no proved practical runtime.
4. Reproduce the [verification procedure](../../docs/phase87-dispatch.md#h4--hail-closeout-and-research-push) and compare the receipt on the branch. The aggregate declaration checker now requires 79 modules from Phases 73–87. The site includes five [confirmed public records](Publication.md) separately from its tagged archive. No release archive or workflow is changed. Finite tests establish finite facts only. Cross-model review is not independent human peer review.

The highest review risks are the interpolation proof, extrapolation from finite evidence and accidental identification of different deterministic streams. The generated catalogue is large. Keep the schema, proof lock, index and their sources together. For a rollback, revert the integration as a unit on a separate branch and rerun generation, site acceptance, build and audits. Preserve the prior tags and all research branches.

### Post-merge checklist

Check the actual Pages build against the merged revision. Open the digest in Git, the live reader, CC-76, LS-51, CC-79, CC-80, GF-618, GF-624, LS-71 and the additional public records. Verify counts, the pinned reviewer map, a Lean line, a paper argument, π and ID searches, 320-pixel layout, keyboard navigation, no-script fallback and all five hosted PDFs. Record inaccessible links separately from confirmed missing pages.
