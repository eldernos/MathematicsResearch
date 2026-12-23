# Phase 85 · Results ledger

*Research checkpoint 22 December 2026 · Coordinator-owned record for `research/phase-85-efficient-partitions`.*
*Cross-model review is not independent human peer review. Finite computations establish only their stated finite facts. The seven registered results are LS-44 through LS-50. The synchronized controls give BA-337. No benchmark status changed.*

The digits of the original constants remain open. For a guide to the distinct conclusions, see the [deterministic partition](Efficient/README.md), [random law](Formal/README.md), [conditional transfer](Formal/Deterministic.md), [common labelling](Common/README.md), [mixed characters](Mixed/README.md), [field algorithm](Field/README.md) and [recombination limit](Recombination/README.md).

## 1. Dispatch identity

| Item | Value |
| --- | --- |
| Dispatch commit | `3d467564d4fb0f0c97474da0f6aac20b8861fbaa` (tree `9bc3fb37f42dc7d8dd09a9cdca339ccb58b43a5f`) |
| Phase 84 receipt (ancestor, verified) | `3bec1c922f526f21020ea46b145328014f00f31d` |
| Phase 84 snapshot S and lock C | `e9b3fd23`, `9465e689` |
| `origin/main` | `7823139193cb44a1836ba78dd343b43c3e3334b5` |
| Toolchain | Lean 4.36.0, 21 local tags |
| Ledger baseline | `dcde1c9b03b48c7392775475128fd01a527c7ad1` (tree `81dae210ece594f944c87769b5c52e0122e94411`) |
| First research checkout on Hail | `88ea2dba451de0e032d1fc8272bbb58ce3eeadde` (tree `078e0d385c1c2071e55e21058e6b465341afa6ed`), clean detached full history, 21 tags, matching main and unchanged Lake manifest |

## 2. Baseline and integrated inventory

The [baseline audit](Integration/README.md) reproduced the Phase 84 receipt counts from Git objects at `dcde1c9b`. All 797 result IDs on main remain present. The 56 additions comprise 5 CC, 28 GF and 23 LS results. All 120 benchmark entries retain the same evidence labels across the two snapshots. The Phase 84 metadata date alone does not establish when each entry last received an evidence review.

| Metric | `origin/main` | Phase 84 close | Phase 85 now |
| --- | ---: | ---: | ---: |
| Registered results | 797 | 853 | 860 |
| Barriers | 309 | 336 | 337 |
| Lean modules | 379 | 398 | 403 |
| Manifest theorems and lemmas | 5,336 | 5,685 | 5,792 |
| Benchmark status changes in the phase | — | 0 | 0 |

## 3. Package ledger

| Package | Target claim | Strongest prior result | Change so far | Evidence | Source SHA | Objection or review | Formal declaration | Next missing step |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A · Efficient/ | One computable partition with label cost polynomial in the numerical index | LS-39, exhaustive search at exp(Θ(m log log m)) | Block selection by conditional expectations for zero background and every bounded post-selected integer pattern | Paper proof, Finite certificate for examples | `88ea2dba` | [Cost accepted](../../reviews/phase85/A-complexity.md) at `1054a5c8`, [method accepted with minor revisions](../../reviews/phase85/A-review.md) at `fa6270e5` | — | Blind reconstruction passed. Compare with C and E |
| B · Formal/ | Absolute normality under the Phase 84 law | LS-40, frequency −1 only | One event for all integer bases ≥ 2 and all bounded nonconstant integer patterns | Kernel-verified | `62ae1118` → `49900a7d` | [Scope reviewed](../../reviews/phase85/B-review.md) by Opus 5.5 independently of the Astra builder | [Phase85Patterns.ae_patterns](../../NormalityChecker/Phase85Patterns.lean) | A uses different widths. Its forecasts still require a separate proof |
| C · Common/ | One labelling for ln 2, ln 3 and π, all proper unions | LS-42, one series at a time | Common marginals, countable schedules and a polynomial-time selector | Paper proof and Finite certificate | `b83961d9` | [Analytic recheck](../../reviews/phase85/C-recheck-1.md) and [cost recheck](../../reviews/phase85/C-complexity-recheck.md). The stage-216 counterexample supersedes the latter report's stagewise comparison | — | Equality of selector outputs remains open |
| D · Mixed/ | Joint absolute normality for every triple of bounded nonconstant integer patterns after one labelling | LS-42 treats separate sources | Mixed estimate on common shells and separate deterministic selector | Paper proof for both constructions, Finite certificate for controls | `dd80b387` → `d3ed4abe` | [Proof review](../../reviews/phase85/D-review.md) accepted with minor revisions. [Cost recheck](../../reviews/phase85/D-complexity-recheck.md) passed | — | Common law confirmed. No identification of selector outputs |
| E · Field/ | Decidable normality on a symbolic computable field | LS-33, LS-39 §6, BA-330 | Exact decisions on rational expressions in finitely many class sums | Paper proof for algorithm and cost | `d7259473` | [A/E recheck](../../reviews/phase85/E-recheck-1.md) accepted with minor revisions | Phase83FieldReduction for algebra | Nonrational elements of ℚ(ln 2) remain unclassified |
| F · Recombination/ | One new inequality for unchanged ln 2 | LS-41, GF-322, GF-545 and BA-334 | Coprime substitutes on both sides at each sufficiently large selected scale separately | Paper proof and Finite certificate | `37e8db6d` → `3ff3a7f2` | [Review](../../reviews/phase85/F-review.md) R1–R5 addressed. No original-digit bound | — | Paused. A quantitative count from initialized updates remains open |
| G · ReleaseEng/ | Publisher repair and controlled release of the corrected sequel | Phase 84 recheck: REVISE on four findings | Linux-only live path, 80 offline tests and ten synthetic dry runs in both modes | Finite certificate | `8e74d7a2` | [Independent review passed](../../reviews/phase85/G2-recheck-3.md) | — | Private preview and unconfirmed refusal verified. Final artifact and submission gates remain separate |
| H · Integration/ | Verified inventory and merge readiness | Phase 84 MergeReadiness | Baseline audit reports zero discrepancies | Finite certificate | `0d2aca3c` → `1f691a5b` | [Baseline accepted](../../reviews/phase85/H-review.md) at `5e9d892c`. Forced discrepancy now exits 1 in both modes | — | Compare the final verification commit separately |

## 4. Correction history

- **22 December 2026.** The [merge audit](../../reviews/phase85/MergeReadiness.md) checked the integrated sources at `ece79b11`. The proof map was regenerated at `7ab8b58f`. Both B builders used OpenAI Astra 6.3 and the two reviewers used Anthropic Opus 5.5, as recorded in the coordinator’s task assignments. The [source review](../../reviews/phase85/ExternalInputs.md) led to corrected locators at `24c1b0d7`, without changing publication status. The running review covers nonexempt commits through its source snapshot. The subsequent proof lock and verification receipt belong to the next ledger update.

- **22 December 2026.** An empty residue class in Common §3(d) costs at most twice the square of the window parameter, within the stated bound. At stage 216, Mixed admits only codes of length at most seven, while even a relaxed parser for two nonempty polynomials needs ten bits. Hail confirmed the large-base empty-grid example, the stride comparisons and the minimum length over all 2,047 binary strings through length ten. Only eventual coverage of each fixed marginal test is used.

- **22 December 2026.** C now uses the common schedule from D and restricts restoration to patterns with a witnessed disagreement. The old diagonal schedule could decrease from stage 63 to 64. The repaired checker covers that transition, the radix-16 count, and the failure of zero-pattern restoration. The committed files at `b83961d9` passed 698,862 checks in each Hail mode, matching SHA-256 `c5ee98c6164cca66a8dafcc081404d940d51d6d6a8f8ed6b6dbe0e8581f454ca`. The miniature reports three floating-point tolerance ties.

- **22 December 2026.** LS-47 uses the [mixed proof](../../reviews/phase85/D-review.md) and its separately reviewed algorithm. LS-48 records the [kernel-verified implication](../../reviews/phase85/B-recheck-1.md) for A’s exact schedule. LS-49 records decisions on the symbolic field. E now rejects noncanonical label indices and checks periodic aliases and primitive rows. The revised checker passed 171 checks on Hail in both modes.

- **22 December 2026.** At `91de66b9`, the Hail unit checks, 9,456-job build, axiom audit, theorem index and 27 verification-tier tests passed. [The deterministic transfer](Formal/Deterministic.md) adds 45 audited declarations and 15 named theorems and lemmas. It uses A's actual cube-root schedule without sampling an outcome of B's law. Its retained-prefix cancellation premise remains a paper argument for A. The subsequent scope review accepted the transfer.

- **22 December 2026.** The first registration checkpoint adds LS-44 (A), LS-45 (B), LS-46 (F) and BA-337. The strict portal check passed at 856 results. The [B review](../../reviews/phase85/B-review.md) confirmed the exact theorem and identified a schedule mismatch with A at shell 216, corrected in the formal note. The abstract potential bound does not verify the selector.

- **22 December 2026.** D now explicitly requires sublinear window growth for a single event across all finite radix lists. The finite checker changes one source's owner independently and verifies that the shared sum identity fails. Both Hail modes retained the original output. The cost proof uses a wider periodic window. Different scores alone do not settle equality of A and D outputs.

- **22 December 2026.** The [blind A reconstruction](../../reviews/phase85/A-independent.md) supports the potential and asymptotic bit count. The old stage-32 onset does not transfer. A derives a new bound. On Hail at `6c6be766`, unit sync and check, the 9,452-job build, the axiom audit (255 declarations in the four new modules), index refresh and 27 verification-tier tests passed. The index update at `c91a9ebd` adds 92 public theorems and lemmas. Final verification is pending.
- **22 December 2026.** F now attributes the literal synchronized pair and translation to earlier work and separates the two feasibility problems. Exact initial denominator valuations were added to the checker. Both Hail modes matched SHA-256 `16ea762d45e1df0caad80be41327f03a3627525671fbe6660f5a163479eec9cc`.

- **22 December 2026.** At `1f691a5b`, the branch was 298 commits ahead of main and zero behind. The read-only merge returned the same tree as the branch. The portal count rose from 594 to 598 because [markdown_files](../../scripts/portal.py) includes all four dispatch briefs under docs but omits nested Phase 85 notes. The inherited BC-08 strict upper bound follows from [Zeilberger and Zudilin's stated bound](https://arxiv.org/abs/1912.06345). No benchmark label changed.

- **22 December 2026.** The printed stage-216 example swaps the four fresh blocks. The corrected checker verifies both endpoint permutations and the true norm bound for all 16 completions, independently computes disclosure counts from slots and checks the greedy choice against point-mass tie-breaking. Both Hail modes again matched the original 685 bytes. The method review found no gap in the all-prefix argument or descent.

- **22 December 2026.** The A cost review accepts cold time $m^{7+o(1)}$ and space $m^{2+o(1)}$ in the numerical index. The updated proof shows explicitly where schoolbook arithmetic squares the polynomial factor. The [blind D reconstruction](../../reviews/phase85/D-independent.md) at `8d5b57da` supports the linear and nonlinear reductions conditional on the common moving mesh for real frequencies. It does not review the deterministic cost or establish agreement with C.

- **22 December 2026.** D supplies its own moving mesh argument. An agreement of laws would allow a common probability-one event, but does not identify the outputs of two deterministic algorithms. The two isolated Hail runs of `Mixed/checker.py` with `-I -B` and `-I -B -O` matched the expected output (SHA-256 `6afd43ce6ca15cc1e12b2567f74d749bc43028f4e78b2dcb3cbe586648724260`). The 697 retained starts and the two artificial trees give no conclusion for unchanged endpoints.

- **22 December 2026.** Baseline created from the dispatch commit. No claim promoted.
- **22 December 2026.** Recovered the A draft from its isolated worktree. The first independent attempt produced no report. A fresh reconstruction starts at the ledger baseline. In `notes/phase85/Efficient/`, both `python3 -I -B checker.py` and `python3 -I -B -O checker.py` on Hail matched `expected_output.txt` (SHA-256 `2adabc107887a94813c20623a19c0f18194f635233e6d65217c12783198e890f`). This checks a local phase at stage 216 and two artificial finite trees. It leaves asymptotic complexity open.
