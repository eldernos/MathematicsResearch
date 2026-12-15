# Phase 69 · Lambert publication verification receipt

14 December 2026 · Hail Linux · review branch only

| Input | Frozen revision |
|---|---|
| Comparison base | `0d3d79ae960faf15d0d405b69c10f8a70c760d14` |
| Verified content | `7e48c3a041cd864dc9d70ff560c1620f23e6dfd0` |
| Git tree | `0f949acac6858daca8e033d098f63908f22c5b7f` |
| Project Mathlib | `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` |
| Full verification transcript SHA-256 | `7acf35c9dcec10e40314ef86cc60e1ed8e16d065b379989d8ecdcfed791dcf74` |

The content was checked in an isolated clean checkout with full history and tags. Project Lean 4.36.0, Python 3.14.4. Existing pinned dependencies and build artifacts seeded the build. The full verification cache was disabled. This successor adds only this receipt.

* `lake build`, `python3 scripts/portal.py check` and `python3 scripts/portal.py check --strict` returned zero. The portal found 721 results. The inherited warnings concerning earlier GF inputs and GF-526 remain visible in the checks.
* `bash scripts/verify.sh` with no arguments returned zero, full tier, 383 checks including 329 library replays, in 1562.874 seconds. This includes the axiom audit, theorem directory check, release checks and unit suite. No new module was added to the main import graph.
* Separate checks for external problems, occurrence records, site, catalogue, learn pages, reference material, bibliography, tools, glossary, citation, strict site build and both release history and pin validation returned zero. The generated site occupied 22,204 KiB. Existing archive checks cover released files only.
* [Bridge](lambert/README.md) at its own pinned Lean 4.34.1. Six local modules, positive control, five external import replays and deliberate failures checked. The ordinary and squarefree endpoints at parameter two use external theorems. Signed comparisons and the general estimates have separate paper arguments. The exact runs in ordinary and optimized modes agreed for all 95 comparisons and three discrepancy intervals. This is not a fresh replay of the entire upstream graph.
* [Prediction](entropy/README.md) has a separate compilation, axiom scan and kernel replay. The entropy and dimension argument is on paper. IX, the signed companion and the XIV subsequent-results note built reproducibly in pairs. No release, submission or deployment was made.

All cross-model checks are internal AI review. There has been no independent human peer review. This receipt records the local gate before the push and makes no claim about hosted CI.
