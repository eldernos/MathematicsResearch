# Phase 86 · Consolidated review decision

**Recommend one draft pull request after verification, push and explicit approval.** Head `research/phase-86-effective-normality`, base `main`. The public site lacks results needed to check the new proofs. A pull request by itself will not deploy a site. Neither a merge nor a deployment is authorized here.

## Scope at the integration sample

The remote main sampled on 22 December was `7823139193cb44a1836ba78dd343b43c3e3334b5`. At `5c457a8c4ce5cf0a6eba89371c647d64ba8dc24d` the read-only merge tree was the candidate tree `3d9a02ad7748094ab15b066872f84d6076429829`. The base is an ancestor. A changed base requires a new probe and, for a different tree, separate verification. This sample precedes the running review, proof lock and receipt. The receipt records final measurements.

| Compared with | Commits ahead | Changed files | Insertions / deletions | Results | Barriers | Modules | Named theorems and lemmas |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Main | 444 | 779 | 164,191 / 661 | +79 | +30 | +34 | +531 |
| Phase 85 receipt `5dc8861f` | 84 | 248 | 55,007 / 147 | +16 | +2 | +10 | +75 |
| Integrated totals | | | | 876 | 339 | 413 | 5,867 |

The [comparison and reviewer map scripts](../../notes/phase86/Integration/README.md) read complete trees. The [earlier assessment](../phase85/MergeReadiness.md) covers the inherited changes in more detail. No baseline summary migration changed a statement or evidence level. No benchmark status moved. The four rosters retain 50, 27, 15 and 28 entries. The Phase 85 receipt is linked from the chronology. The Phase 86 receipt follows C, to be linked by the next source refresh.

## Public evidence check

Unauthenticated GETs on 22 December returned 200 with the correct titles for the [home page](https://eldernos.github.io/MathematicsResearch/), [results](https://eldernos.github.io/MathematicsResearch/results/), [catalogue](https://eldernos.github.io/MathematicsResearch/catalogue/), [LS-15](https://eldernos.github.io/MathematicsResearch/results/ls-15/) and [GF-505](https://eldernos.github.io/MathematicsResearch/results/gf-505/). The catalogue lacked LS-45, LS-47, CC-76 and LS-64. Every directory URL from `results/ls-39/` through `results/ls-64/`, both `results/cc-76/` and `results/cc-77/`, and `reader/` and `digest/` returned HTTP 404. The browser reader is built at `reader/`. The [Markdown digest](../../docs/digest/README.md) lives in Git. There is no expectation that Pages serves it at `digest/`. Prefer pinned blobs until each live link is tested.

## Public draft title

Review Phases 78–86 together — arithmetic digit laws, effective normal partitions and a searchable proof catalogue

## Public draft body

This brings nine phases of research onto the same review base. The [chronology](../../docs/chronology.md), [digest](../../docs/digest/README.md) and [latest ledger](../../notes/phase86/Results.md) link the claims to their scope, human proofs and exact Lean declarations.

1. Review the [earlier evidence](../phase85/MergeReadiness.md). Phases 78–79 study multipliers, prime placement, selection cost and counterexamples. Phases 80–81 obtain uniform sparse partitions. Phases 82–83 separate affine dependencies, partition fields and the original constants. Phases 84–85 add computable labels, polynomial costs, a formal random theorem and a joint mixed-series construction.
2. Check the [literal ln 2 estimates](../../notes/phase86/Logarithm/Literal.md) and the [common onset](../../notes/phase86/Logarithm/Moving.md). The fixed logarithmic count is unconditional. The proportional-window improvement uses an unrefereed theorem. There is no positive-density conclusion. Test the [replacement counterexample](../../notes/phase86/Logarithm/README.md) separately.
3. Compare [Bin](../../notes/phase86/Deterministic/README.md), [Wide](../../notes/phase86/Selection/Wide/README.md) and [the field bound](../../notes/phase86/Separation/README.md). Only Bin has the complete deterministic linear Lean theorem here. For [equal rates](../../notes/phase86/Mixed/README.md) and [seven coordinates](../../notes/phase86/Endpoints/Harmonic.md), check the clock and the label history before transferring statements. Choosing all labels removes the guarantee.
4. Audit the [summary migration](Reader/README.md), proof-source pins, evidence labels, regression tests and [synthetic publisher recovery](../../notes/phase86/ReleaseEngineering/README.md). No changes under `.github/` or `papers/` at the sample. The existing workflow still imports changed publisher code, so its behavior merits review. No live publisher test is needed or authorized.
5. Reproduce the [full gates](../../docs/phase86-dispatch.md#j1--evidence-and-verification-sequence) and read the final verification receipt at the branch tip. Pre-lock checks include the Lean build, root audit, declaration refresh, all nine finite transcripts in two modes, strict portal, eight site checks and offline navigation at 320 pixels. Finite checks establish only finite facts. Cross-model review is not independent human peer review.

The large generated diff, limitations of paper proofs, provisional inputs and publisher changes deserve separate review. The 32 inherited whitespace reports are Markdown line breaks in older reviews and receipts. The Phase 86 diff itself passes whitespace checks. For rollback preserve the research refs, tags and existing release records. Revert the consolidated integration as a unit on a separate branch and regenerate and test the indices and deployment before any corrective merge. Do not revert the summary schema alone under generated pages that require it.

### After a separately authorized merge

Check the [Pages workflow](../../.github/workflows/pages.yml) against the actual main commit. Confirm the deployed title and catalogue counts, the Git digest at that revision, the reader with and without scripting, a narrow screen, π and exact-ID search, LS-15, LS-45, LS-47, CC-76 and LS-51 through LS-64. Follow a proof and a Lean line link to the intended revision. Recheck all relevant external links before citing Pages. Record failed routes separately from inaccessible services.
