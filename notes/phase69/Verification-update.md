# Phase 69 · Lambert publication verification receipt

14 December 2026 · Hail Linux · review branch only

| Input | Frozen revision |
|---|---|
| Comparison base | `0d3d79ae960faf15d0d405b69c10f8a70c760d14` |
| Verified content | `cea65adf631b3b9cc77e6bf21ee22a49236b4dac` |
| Git tree | `9a449998e7cfccbdfa3e99926474de2cec0a153c` |
| Project Mathlib | `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` |
| Full verification transcript SHA-256 | `19ea516cb6398f7428d7bc7bfe5f13bc0d0ced5e439fdf8d171fd938d611c4f7` |

The content was checked in an isolated clean checkout with full history and tags. Project Lean 4.36.0, Python 3.14.4. Existing pinned dependencies and build artifacts seeded the build. The full verification cache was disabled. This successor adds only this receipt. It supersedes the [initial publication run](Verification.md) for the revised site, evidence attribution and paired entropy certificate. The released files, manuscript sources, Lean sources, numerical bridge, toolchains and workflows are unchanged from that run.

* `lake build`, `python3 scripts/portal.py check` and `python3 scripts/portal.py check --strict` returned zero. The portal found 721 results. The inherited warnings concerning earlier GF inputs and GF-526 remain visible in the checks.
* `bash scripts/verify.sh` with no arguments returned zero, full tier, 383 checks including 329 library replays, in 1247.467 seconds. This includes the axiom audit, theorem directory check, release checks and unit suite. No new module was added to the main import graph.
* Separate checks for external problems, occurrence records, site, catalogue, learn pages, reference material, bibliography, tools, glossary, citation, strict site build and both release history and pin validation returned zero. The generated site occupied 22,204 KiB. Existing archive checks cover released files only.
* [Bridge](lambert/README.md) at its own pinned Lean 4.34.1. Six local modules, positive control, five external import replays and deliberate failures checked. The ordinary and squarefree endpoints at parameter two use external theorems. Signed comparisons and the general estimates have separate paper arguments. The exact runs in ordinary and optimized modes agreed for all 95 comparisons and three discrepancy intervals. This is not a fresh replay of the entire upstream graph.
* [Prediction](entropy/README.md) has a separate compilation, axiom scan and kernel replay. The entropy and dimension argument is on paper. The [paired certificate](entropy/Separation.md) returned identical width-eleven output with and without Python optimization (SHA-256 `9046754dfaf853cd0757c500d52edfda506e9535559e9b34051514c4fc160c1a`). The five binary entropy intervals at parameter two are disjoint. The claim rests on the paper transfer and arithmetic certificate. IX, the signed companion and the XIV subsequent-results note built reproducibly in pairs. No release, submission or deployment was made.

All cross-model checks are internal AI review. There has been no independent human peer review. This receipt records the local gate before the push and makes no claim about hosted CI.
