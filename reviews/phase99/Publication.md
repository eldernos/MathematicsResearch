# Phase 99 · Public editions, publication deferral, and evidence audit

**Publication deferral through Phase 100.** Per owner direction (`docs/phase99-dispatch.md`), active public posting remains paused through the Phase 100 freeze decision. **No upload, submission, revision post, release tag, pull-request operation, merge, GitHub Pages deploy, email, social post, or authenticated publisher account action was performed during Phase 99.**

## Live public alphaXiv reconciliation (30 December 2026)

Read-only verification during Phase 99 Tracks G and H reconfirmed all **20 distinct public preprints** on alphaXiv (`9` in the [tagged release ledger](../../papers/alphaxiv-records.toml) plus `11` in the [additional public index](../../docs/data/public-preprints.toml)), plus the `v1` PDFs of the two `v2` records (`2611.polynomial-images-of-stoneham-numbers` and `2612.signed-discrepancy-binary-champernowne`).

- **PDF byte and SHA-256 integrity:** All `20/20` current public PDFs matched their recorded baseline SHA-256 digests byte for byte. **Zero confirmed mathematical errors were identified in any posted public PDF during Phase 99.** (In particular, `CC-48`'s omitted `H4` and reciprocal-sum `O(1)` clauses in `docs/registry/CC.toml` were registry summary omissions; posted `P01` already states H1–H4 intact.)
- **Recorded page-1 vs. platform metadata observations (preserved for owner verification before any post-100 release action; no legal inference made and no account touched):**
  - `2611.synthetic-arithmetic-expansions-prescribed-discrepancy` (`P03`), `2612.radix-discrepancy-gap` / `2612.quadratic-binary-ones` (`P05` maximal-discrepancy-gap vs. `P06` quadratic-ones verified against exact titles and identifiers), `2612.binary-champernowne-discrepancy` (`P14`), and `2612.sparse-prime-permutations` (`P18`, full registered identifier verified): page 1 vs. anonymous platform license/notice observations remain logged for owner review.
  - `2611.polynomial-images-of-stoneham-numbers` (`P02`, `v2`): page 1 prints a license-pending notice while the platform displays `CC BY`.
  - `2612.radix-discrepancy-gap` (`P06` in baseline shorthand / exact verified record in private ledger): page 1 prints an unreleased-candidate notice despite live posting.
- **Private submission queue:** Remains **unknown** unless directly confirmed by the owner.

## Public two-reader evidence-integrity reconciliation (`1,020` → `1,026` statements)

Phase 99 Track G ([notes/phase99/Coverage/README.md](../../notes/phase99/Coverage/README.md), [reviews/phase99/G-review.md](G-review.md), and [notes/phase99/Coverage/ChangeLedger.md](../../notes/phase99/Coverage/ChangeLedger.md)) recomputed the `1,020`-record baseline and intersected all `223` pre-Phase-93 `lean+paper` records against `docs/principal-results.md`, active draft dependencies, and all `20` posted editions (including indirect notation, title, and survey-chain citations), yielding an enlarged **`128`-row Priority Set** (`126` pre-Phase-93 + `GF-674`, `GF-684`; **`97`** pre-Phase-93 remainder rows left explicitly **`unassessed`** and unmodified). Every one of the `128` priority rows received **two separately authored statement-level readings**:

- **`104`** bundled pre-Phase-93 `lean+paper` records downgraded to `status = "paper"` while preserving **100% of every existing `lean = [...]` and `proof = [...]` link verbatim** (`100` `DOWNGRADE` + `4` bundled `AC-11`, `GF-26`, `GF-304`, `GF-506` conservatively downgraded preserving original scope and all Lean links).
- **`24`** priority `lean+paper` records retained (`22` pre-Phase-93 + `GF-674`, `GF-684`, with stale `inputs` strings on `GF-674` and `GF-684` synced to Phase 98 `GF-712` and Phase 99 `GF-722`).
- **`CC-48`** mandatory P01 H1–H4 statement repair applied in `docs/registry/CC.toml`, plus mandatory `GF-116` blurb repair and `5` editorial blurb softenings (`GF-102`, `GF-118`, `GF-232`, `GF-530`, `GF-651`).
- **`+6`** new Phase 99 registered statements (`GF-717`, `GF-718`, `GF-719`, `GF-722` `lean`; `GF-720`, `GF-721` `paper`), bringing the repository to **`1,026`** registered statements (`183` `lean`, `121` `lean+paper`, `699` `paper`, `23` `computation`).

## Private manuscript rehearsal summary (strictly outside Git)

All five active private manuscript rehearsals (*Coupled-Sequel*, *Typicality*, *Fluctuations*, *BaseRange*, *OrderCost-v2*), their deterministic double-clean Hail TeX/PDF builds (`10` PDFs total, zero warnings/errors/box diagnostics), `E0` statement-first review, `E3` architecture comparison, private `G2` literature/specialist-questions notes, independent private rehearsal audit, and Phase 100 freeze checklists were produced strictly outside Git. Paper-proof holds remain explicitly in force; clean builds do not override paper-proof holds. Zero private drafts, local paths, or working-copy excerpts enter Git history, and prior Phase 91–98 private folders remain completely untouched.

*Evidence disclaimer: Finite checks certify only their stated finite inputs. Cross-model automated review and Lean 4 kernel checking are not independent human peer review. AI Track screening is not peer review. Private review files are never marked ready for upload.*
