# Phase 69 · Lambert publication verification receipt

14 December 2026 · Hail Linux · review branch only

| Input | Frozen revision |
|---|---|
| Comparison base | `0d3d79ae960faf15d0d405b69c10f8a70c760d14` |
| Verified content | `40491e853ab932344ea98d1f353cefe4593113aa` |
| Git tree | `674345d39b5ef5fe9436d1696c1a114788ffd4a1` |
| Project Mathlib | `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` |
| Full verification transcript SHA-256 | `010bd9c07ee76b7f94f3809975c0f07d30e6364591f99f8bd1afa0dba3acf764` |

The content was checked in an isolated clean checkout with full history and tags. Project Lean 4.36.0, Python 3.14.4. Existing pinned dependencies and build artifacts seeded the build. The full verification cache was disabled. This successor adds only this receipt. It supersedes the [prior publication check](Verification-update.md) for the expanded family notes and fourth-divisor result. The prior proof and entropy certificates retain their original scope. The released files, manuscript sources, Lean sources, numerical bridge, toolchains and workflows are unchanged from that run.

* `lake build`, `python3 scripts/portal.py check` and `python3 scripts/portal.py check --strict` returned zero. The portal found 723 results. The inherited warnings concerning earlier GF inputs and GF-526 remain visible in the checks.
* `bash scripts/verify.sh` with no arguments returned zero, full tier, 383 checks including 329 library replays, in 1213.772 seconds. This includes the axiom audit, theorem directory check, release checks and unit suite. No new module was added to the main import graph.
* Separate checks for external problems, occurrence records, site, catalogue, learn pages, reference material, bibliography, tools, glossary, citation, strict site build and both release history and pin validation returned zero. The generated site occupied 22,204 KiB. Existing archive checks cover released files only.
* [Bridge](lambert/README.md) at its own pinned Lean 4.34.1. Six local modules, positive control, five external import replays and deliberate failures checked. The ordinary and squarefree endpoints at parameter two use external theorems. Signed comparisons and the general estimates have separate paper arguments. The exact runs in ordinary and optimized modes agreed for all 95 comparisons and three discrepancy intervals. This is not a fresh replay of the entire upstream graph.
* [Prediction](entropy/README.md) has a separate compilation, axiom scan and kernel replay. The entropy and dimension argument is on paper. The [paired certificate](entropy/Separation.md) returned identical width-eleven output with and without Python optimization (SHA-256 `9046754dfaf853cd0757c500d52edfda506e9535559e9b34051514c4fc160c1a`). The five binary entropy intervals at parameter two are disjoint. The claim rests on the paper transfer and arithmetic certificate. IX, the signed companion and the XIV subsequent-results note built reproducibly in pairs. No release, submission or deployment was made.

* The [fourth-divisor certificate](Fourth.md) is a paper deduction with external input. Its integer run and optimized rerun both passed and produced the same [results](fourth.txt) with SHA-256 `876556ae3c8ca8ac6d56ab59eb9ed7f01d05c3279ba0b62f09049b971771f529`. The frozen input and output match the tested bytes. It does not use finite samples to infer the limiting sign.

All cross-model checks are internal AI review. There has been no independent human peer review. This receipt records the local gate before the push and makes no claim about hosted CI.
