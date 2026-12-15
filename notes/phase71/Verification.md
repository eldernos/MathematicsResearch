# Phase 71 · Quantitative Lambert shifts verification receipt

15 December 2026 (UTC). Hail Linux, Python 3.14.4 and Lean 4.36.0.

| Input | Pin |
|---|---|
| Phase 70 parent | `ae978e4b27d84ba2144db9ec2996e62442f44ed5` |
| Verified content | `2c0dd10b68bf435ba3400345857f1695ecbb073b` |
| Git tree | `052ca399ffc3e722caf5ac6cdf94c71d4268774a` |
| Project Mathlib | `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` |
| Uncached verification log SHA-256 | `7ec7ea523f46d625aa08c3378fe5e7c6304913a1171be12f4195129038409143` |

The content revision was checked in an isolated checkout with history and tags. It was seeded with the existing pinned dependencies and build products. The verification cache was disabled and the checkout stayed clean. This successor adds only the present receipt.

* `lake build` and `VERIFY_JOBS=4 bash scripts/verify.sh` returned zero. The full tier passed 384 checks including 330 library replays through LeanChecker, the axiom audit and the theorem index. The default full plan excludes 440 optional historical scripts.
* Separate runs passed constraint synthesis, inventory validation (731 results), ordinary and strict portal checks, the strict site build, site and catalogue tests, and manuscript history and pin checks. The inherited GF input warnings and the GF-526 pointer remain visible. The figure, declaration and portal generators ran before freeze. The updated directory contains 3,806 named theorems and lemmas.
* [Phase71Averages](../../NormalityChecker/Phase71Averages.lean) passed a separate compile and standalone kernel replay. All 27 theorem types were audited with only standard axioms. The period average and paired lifts are formal. The [multilevel estimate](Rates.md), [word profiles](Words.md), smoothing and effective estimates use written proofs and the stated external inputs.
* The [block certificate](blocks.py) passed normal and optimized isolated Python. Independent rational arithmetic confirmed the two 64-level lower exponents and all 396 finite residue controls. These rates concern limiting laws as translation exponents vary. They do not give a finite digit onset.

No benchmark status changed. This receipt covers the local gate prior to push. Hosted checks have their own records. Internal AI review is not independent human peer review.
