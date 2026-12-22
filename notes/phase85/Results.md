# Phase 85 · Results ledger

*Baseline 22 December 2026 · Coordinator-owned record for `research/phase-85-efficient-partitions`.*
*Cross-model review is not independent human peer review. Finite computations establish only their stated finite facts. Every Phase 85 claim below is Open until its independent review is integrated.*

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

## 2. Baseline inventory

Figures are those of the Phase 84 receipt. Package H verifies them anew.

| Metric | `origin/main` | Phase 84 close | Phase 85 now |
| --- | ---: | ---: | ---: |
| Registered results | 797 | 853 | 853 |
| Barriers | 309 | 336 | 336 |
| Lean modules | 379 | 398 | 398 |
| Manifest theorems and lemmas | 5,336 | 5,685 | 5,685 |
| Benchmark status changes in the phase | — | 0 | 0 |

## 3. Package ledger

| Package | Target claim | Strongest prior result | Change so far | Evidence | Source SHA | Objection or review | Formal declaration | Next missing step |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A · Efficient/ | One computable partition with label cost polynomial in the numerical index | LS-39, exhaustive search at exp(Θ(m log log m)) | Block selection by conditional expectations, with a proposed all-prefix bound for post-selected bounded columns | Open for the theorem and cost, Finite certificate for examples | `88ea2dba` | Blind reconstruction, proof review and bit count pending | — | Check the forecast at straddling blocks and audit precision and earlier-shell costs |
| B · Formal/ | For almost every ω under the Phase 84 law, `NormalIn 3 (Ureal ω)` | LS-40, frequency −1 only | none | Open | — | — | — | Every nonzero integer frequency |
| C · Common/ | One labelling for ln 2, ln 3 and π, all proper unions | LS-42, one series at a time | none | Open | — | — | — | Common index shells and window |
| D · Mixed/ | Joint normality across the three sources | none across sources | none | Open | — | — | — | Latest-active-window estimate |
| E · Field/ | Decidable normality on a symbolic computable field | LS-33, LS-39 §6, BA-330 | none | Open | — | — | — | Presentation and decision procedure |
| F · Recombination/ | One new inequality for unchanged ln 2 | LS-41 and GF-322 | Proposed two-series obstruction at each sufficiently large selected scale, with rational targets 1 and 1/3 | Open pending review | `860efca4` → `37e8db6d` | Surrogates violate initialization. No original-digit bound | — | A positive proportion of starts away from the seam using the actual numerators |
| G · ReleaseEng/ | Publisher repair and controlled release of the corrected sequel | Phase 84 recheck: REVISE on four findings | Author decisions received privately, no upload | — | — | Engineering and artifact reviews pending | — | Verify repairs, final build and release gates |
| H · Integration/ | Verified inventory and merge readiness | Phase 84 MergeReadiness | none | — | — | — | — | Independent baseline |

## 4. Correction history

- **22 December 2026.** Baseline created from the dispatch commit. No claim promoted.
- **22 December 2026.** Recovered the A draft from its isolated worktree. The first independent attempt produced no report. A fresh reconstruction starts at the ledger baseline. In `notes/phase85/Efficient/`, both `python3 -I -B checker.py` and `python3 -I -B -O checker.py` on Hail matched `expected_output.txt` (SHA-256 `2adabc107887a94813c20623a19c0f18194f635233e6d65217c12783198e890f`). This checks a local phase at stage 216 and two artificial finite trees. It leaves asymptotic complexity open.
