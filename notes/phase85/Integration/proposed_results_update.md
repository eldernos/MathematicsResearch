# Proposed update to `notes/phase85/Results.md` · Wave 1

*Prepared 22 December 2026 against `dcde1c9b`. Proposal only; the coordinator owns the live ledger. Every Phase 85 claim stays Open until its independent review is integrated.*

## 1. Verification of the baseline

`notes/phase85/Results.md` §2 states its figures as those of the Phase 84 receipt and asks H to verify them anew. The independent recount agrees on every row.

| Metric | Quoted `origin/main` | Recounted | Quoted Phase 84 close | Recounted at `dcde1c9b` |
| --- | ---: | ---: | ---: | ---: |
| Registered results | 797 | 797 | 853 | 853 |
| Barriers | 309 | 309 | 336 | 336 |
| Lean modules | 379 | 379 | 398 | 398 |
| Manifest theorems and lemmas | 5,336 | 5,336 | 5,685 | 5,685 |
| Benchmark evidence-label changes since `origin/main` | — | — | 0 | 0 across 120 records |

Proposed replacement for the lead sentence of §2: "*Figures are those of the Phase 84 receipt and were recomputed from the repository at `dcde1c9b` by Package H (`notes/phase85/Integration/baseline_audit.py`); the recount agrees. The manifest count comes from the committed `declarations.json`, not from a rebuild.*"

Additional facts the ledger can use:

- 285 commits lie in `origin/main..dcde1c9b`, and none in the reverse range. `git merge-tree --write-tree` returns the base tree.
- The 56 new IDs split as Phase 78: 6, 79: 6, 80: 9, 81: 8, 82: 9, 83: 11, 84: 7; by family CC +5, GF +28, LS +23.
- Phase 84's receipt is now registered in `phases.toml` and linked in the chronology (added by `3d467564`).
- `origin` carries the 21 release and checkpoint tags, equal to the local tags; it has no Phase 85 branch.

## 2. Corrections and cautions for the ledger

1. §1 gives the tree of the dispatch commit. Add the base commit `dcde1c9b` and its tree `81dae210ece594f944c87769b5c52e0122e94411` so a later reader can tell the results-ledger commit from the dispatch commit.
2. Benchmark metadata dates and genuine evidence reviews differ. Use: "*All four benchmark files carry `status_as_of` 21 December 2026 (Phase 84). No evidence label has changed since 17 December 2026 (Phase 77). Phase 85 changes none unless a registered result or named published theorem establishes it.*" Do not describe the Phase 84 date as the date of an evidence review.
3. Non-label benchmark edits since `origin/main` (`BC-01` and `BC-08` prose, the `BC-08` irrationality-exponent figure, `EOP-01` barrier IDs) are real changes. When the phase refreshes dates, report these separately from new links and from label changes, as the dispatch requires. Check the `BC-08` figure against the primary source before the phase repeats it.
4. The count of "Benchmark status changes in the phase" for Phase 85 is 0 now; keep a separate column or note for registry links added, which was +60 across Phases 78–84.

## 3. Proposed package rows

The existing rows are accurate at baseline. At the first checkpoint H proposes one row per package in this form, copying only what the package's own committed `README.md` states.

| Column | Rule |
| --- | --- |
| Target claim | The exact statement and quantifier order from the package README, not the dispatch paraphrase. |
| Strongest prior result | A registry ID or named published theorem, with the exact locator. |
| Change so far | One of: none; narrower valid result; full target; obstruction. State which. |
| Evidence | One label from `Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`. A finite experiment is a `Finite certificate` for its instance only. |
| Source SHA | The package's returned head SHA, and its base SHA. |
| Objection or review | The reviewer's report path, reviewed SHA, review SHA and verdict; "none yet" if absent. |
| Formal declaration | The Lean declaration and module, compiled status and axioms, or "—". |
| Next missing step | The first unmet hypothesis, named in the package's own words. |

Row-specific cautions drawn from the dispatch, to check against each return:

- **A.** The claim is a bit-cost bound for every prefix, including adaptive late patterns. An order-of-growth estimate of the search does not supply an effective onset. Hold the bit-complexity statement until a fresh reviewer has counted conditional completions, numerical sizes and previous-stage costs. A quasipolynomial construction or a proved barrier to the greedy law is a separate result.
- **B.** "Almost every ω" under the Phase 84 law is a statement about the product law. It does not apply to A's deterministic output. Record which frequencies and which bases the theorem covers: frequency −1 was LS-40; a frequency coprime to 3 other than ±1 and a multiple of 3 are separate tests.
- **C and D.** One law, one permutation, one index schedule. D's verdict is conditional on C's pinned theorem. Record the verdict for each fixed-label triple, each shared proper union and each nonconstant pattern separately. Marginal normality does not give joint normality.
- **E.** State the input model of any decision claim: a countable effectively presented field, a computable partition producing uncountably many noncomputable unions, and a decision procedure on arbitrary computable reals are different statements.
- **F.** An equivalence with the missing Fourier coefficient or an already registered criterion is not a frequency bound. Original ln 2 stays unchanged unless a numerical inequality on its digits is stated and proved.
- **G.** Report separately from research. The research ledger needs only the branch-level fact that release material is excluded from the research range.

## 4. Checks H will repeat at each checkpoint

1. Run `baseline_audit.py` with `BASE` moved to the checkpoint and the expected counts changed deliberately. Any discrepancy line must be explained in the ledger, not suppressed.
2. Compare each package row with the package's committed README at the stated head SHA: claim text, quantifiers, label, objection.
3. Confirm each accepted result has a registry record, phase membership, a summary row in `docs/results.md` (generated), a benchmark link if it names a benchmark, and a proof link that resolves.
4. Compare the four benchmark rosters and every evidence label with `origin/main` and with the previous checkpoint; list label changes apart from link additions and prose edits.
5. Check the running-review ledger against `origin/main..HEAD`; list pending post-snapshot commits and do not link a receipt that does not exist.
6. Check that no file under `notes/phase85/ReleaseEng/`, manuscript sources, credentials or recipient data appears in the research range.
7. Preserve correction history. Move an obsolete proposal out of the headline summary but keep it in §4 with its date.

## 5. Hand-written records that a registered Phase 85 result will make stale

`README.md` (status line, front-page survey), `docs/research-directions.md`, and the running-review sources `review/sections/10-front.html`, `60-roadmap.html` and `90-scope.html`. Generated records (`docs/results.md`, `docs/state.md`, `docs/theorems.md`, `docs/theorems-by-module.md`, `docs/chronology.md`) are rebuilt by `portal.py build` and must not be edited by hand. Preserve `docs/principal-results.md` (Phase 46 snapshot) and the earlier review snapshots; label an earlier-phase count by its phase.
