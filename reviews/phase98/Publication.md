# Phase 98 · Public editions, publication deferral, and evidence audit

**Publication deferral through Phase 100.** Per owner direction (`docs/phase98-dispatch.md` § I1), active public posting remains paused through Phase 100 so that Phase 99 can join remaining theorem chains into exact printed statements and Phase 100 can freeze final sources and owner-readable replay packets before any separately dispatched, per-edition publication session. **No upload, submission, revision post, release tag, pull-request operation, merge, GitHub Pages deploy, email, social post, or authenticated publisher account action was performed during Phase 98.**

## Live public alphaXiv reconciliation (29 December 2026)

Anonymous read-only HTTP reconciliation during Phase 98 Package F confirmed all **20 distinct public preprints** on alphaXiv (`9` in the [tagged release ledger](../../papers/alphaxiv-records.toml) plus `11` in the [additional public index](../../docs/data/public-preprints.toml)), plus the live `v1` PDFs of the two `v2` records (`2611.polynomial-images-of-stoneham-numbers` and `2612.signed-discrepancy-binary-champernowne`).

- **PDF byte and SHA-256 integrity:** All `20/20` live current PDFs and both `v1` PDFs returned HTTP `200` and matched the baseline PDF digests byte for byte. **Zero confirmed mathematical errors were identified in any posted public PDF during Phase 98.**
- **Recorded page-1 vs. platform metadata observations (for owner verification before any post-100 release action; no legal inference made):**
  - `2611.synthetic-arithmetic-expansions-prescribed-discrepancy` (`P03`), `2612.quadratic-binary-ones` (`P05`), `2612.binary-champernowne-discrepancy` (`P14`), and `2612.sparse-prime-permutations` (`P18`): page 1 of the live PDF prints `CC BY 4.0` while the anonymous alphaXiv platform metadata panel displays a non-exclusive license label.
  - `2611.polynomial-images-of-stoneham-numbers` (`P02`, `v2`): page 1 of the live PDF prints a license-pending notice while the platform panel displays `CC BY`.
  - `2612.radix-discrepancy-gap` (`P06`): page 1 of the live PDF prints an unreleased-candidate notice despite live posting.
- **Private submission queue:** Remains **unknown** unless directly confirmed by the owner.

## Public evidence-integrity reconciliation (`1,015` → `1,020` statements)

Phase 98 Package F ([notes/phase98/Coverage/README.md](../../notes/phase98/Coverage/README.md)) and its independent cross-family second reader ([reviews/phase98/F-review.md](F-review.md)) audited all `1,015` pre-Phase-98 registered statements (`2,531/2,531` Lean references resolving cleanly) and performed full statement-level comparisons across all `13` Phase 93–97 `lean+paper` records (`223` pre-Phase-93 `lean+paper` records remain explicitly in the structural-only review queue). Together with Phase 98's Lean closures (`GF-712`, `GF-713`), the resulting two-reader-verified adjustments are documented in [notes/phase98/Coverage/ChangeLedger.md](../../notes/phase98/Coverage/ChangeLedger.md):

- **11** Phase 93–97 `lean+paper` records moved to `paper` while preserving every existing `lean = [...]` reference (`GF-666`, `GF-680`, `GF-685`, `GF-687`, `GF-694`, `GF-695`, `GF-697`, `GF-703`, `GF-704`, `GF-705`, `GF-706`).
- **2** Phase 93–97 `lean+paper` records (`GF-674`, `GF-684`) retained as `lean+paper` after Phase 98 Tracks A+B unconditionally closed `UpperTaperTestHypothesis` in Lean 4, with the new `Phase98HeadlineClosures` links added.
- **7** registry wording bugs (`GF-684(3)`, `GF-685(2)`, `GF-687(1)`, `GF-695(2)`, `GF-697(1)`, `GF-704`, `GF-706(1)`) repaired in `docs/registry/GF.toml`; all were registry/summary wording issues rather than errors in posted public PDFs.

## Private manuscript audit summary (strictly outside Git)

In accordance with `docs/phase98-dispatch.md` § I1, fresh independent reconstructions, assumption ledgers, working-copy diffs, prior-art/permissions audits, teach-back sheets, and Phase 99–100 closure plans for all active private manuscript candidates (*OrderCost*, *Fluctuations*, *Typicality*, *BaseRange*, and *Coupled*) were prepared strictly outside Git. Zero private drafts, working-copy excerpts, or local paths are included in Git history, and prior Phase 91–97 private folders remain completely untouched.

*Evidence disclaimer: Finite checks certify only their stated finite inputs. Cross-model automated review and Lean 4 kernel checking are not independent human peer review. AI Track screening is not peer review. Private review files are never marked ready for upload.*
