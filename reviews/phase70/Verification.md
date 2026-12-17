# Phase 70 · Ternary recurrence verification receipt

14 December 2026. Hail Linux, Python 3.14.4 and Lean 4.36.0.

| Input | Pin |
|---|---|
| Parent | `365b2b1e8ffdd32764ac791fe266223f0fe015bb` |
| Verified content | `66980310579a786deb195dc14b3346bfa084edac` |
| Git tree | `748b66ef6987444d8a8ffca1b02513bced60c954` |
| Mathlib | `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` |
| Full transcript SHA-256 | `7ce2d22790d921b12067550effe3dce5afe0603a602db2fa5a5195d412ac6fb8` |

The full checkout included history and tags. Pinned dependencies and a copy of existing build products seeded the build. The verification cache was disabled. Both the built tree and the final content commit had the indicated tree hash. The worktree stayed clean.

* `lake build` and `VERIFY_JOBS=5 bash scripts/verify.sh` returned zero. The full tier reported 396 passing checks, including 344 library kernel replays, the axiom audit, theorem directory check, Python tests and release checks.
* The figure and portal generators ran before freeze. Both ordinary and strict portal checks, inventory validation (750 results), the strict site build, site tests and release history and pin checks returned zero. The pre-existing GF input warnings and GF-526 audit pointer remain visible.
* The library and Audit.lean include Phase70Pairs, Phase70Odd and Phase70Cosine. After building, `NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean` refreshed the directory to 4,245 public theorems and lemmas. The new declarations use only standard axioms. The unused binder warning in the cosine module is harmless.
* The [arithmetic checker](../../notes/phase70/check.py) matched the stored output byte for byte under `python3 -I -B` and `python3 -I -B -O` (SHA-256 `2940f82482cd8ebd0241642ba6db15704427e0e2deae55ed8a6e8499c68b8b9d`). The earlier 435-leaf cover also replayed in both modes via `scripts/phase55_hail_q_w2.py replay notes/phase55/manifests/w2-q-best.json`. The signed asymptotic argument and its use of the cover are paper deductions. No named digit recurrence is concluded.

This successor adds only this receipt. It records local verification before push. Hosted CI is separate. Internal AI review is distinct from independent human peer review.
