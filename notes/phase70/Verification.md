# Phase 70 · Lambert laws verification receipt

14 December 2026. Hail Linux, Python 3.14.4 and Lean 4.36.0.

| Input | Pin |
|---|---|
| Parent | `0c6abee83870e658fc60c7cef21d32784f375471` |
| Verified content | `856dbb8cb57516d6ccce416c68ed951c0503d417` |
| Git tree | `cb9109fcdbc5a39ca10217e0caff67c8e6fcfdb7` |
| Mathlib | `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` |
| Full transcript SHA-256 | `ac8a55030da8dc87c1d67486ba25e8721b1e28a08d473d22cfb165fabbe12e30` |

The full checkout included history and tags. Pinned dependencies and a copy of existing build products seeded the build. The verification cache was disabled. Both the built tree and the final content commit had the indicated tree hash. The worktree stayed clean.

* `lake build` and `VERIFY_JOBS=5 bash scripts/verify.sh` returned zero. The full tier reported 383 passing checks, including 329 library kernel replays, the axiom audit, theorem directory check, Python tests and release checks.
* The figure and portal generators ran before freeze. Both ordinary and strict portal checks, inventory validation (727 results), the strict site build, site tests and release history and pin checks returned zero. The pre-existing GF input warnings and GF-526 audit pointer remain visible.
* [CC-59 and CC-60](Laws.md), [CC-61](Shifts.md) and [CC-62](Parity.md) are written deductions from the external arithmetic law. The integer checks in those notes passed with normal and optimized isolated Python, gmpy2 2.3.2. Standard output SHA-256 for the width-20 discrepancy table was `e5f5369e6304b4202c444a6166f0c81e098394b4a89efbe462f2f359b0e45818`, stretches 4–255 `a8dd7bb93f4187469d8ea80f27f53af5fa02e9f41e1f23258507b3cd95a7749c`, and tail `421c1b048f67738c0ed5af186fc449168c116a26a559d9e8219c9ed2e98fd446`. The reversed and missing-phase controls were rejected.
* The earlier separate Lean 4.34.1 bridge was replayed against Ringer’s pinned release with existing dependencies. The six local modules, five selected release modules, positive control and all four deliberate failures behaved as expected. This does not formalize the new claims or constitute a fresh replay of the complete upstream library.

This successor adds only this receipt. It records local verification before push. Hosted CI is separate. Internal AI review is distinct from independent human peer review.
