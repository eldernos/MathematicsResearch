# Phase 71 · Pell rows and ternary returns verification receipt

15 December 2026 (UTC). Hail Linux, Python 3.14.4 and Lean 4.36.0.

| Input | Pin |
|---|---|
| Phase 70 parent | `08e3993e78bb142a4778ea21fd77c720bedaba0f` |
| Verified content | `a5beaed7ffca9bef0c75d59275cfb8c2d4223983` |
| Git tree | `9bdd773acc8f884e10c6f2b6c74b50ee810853d7` |
| Project Mathlib | `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` |
| Uncached verification log SHA-256 | `289ce53666f7f80ace1419344e26cabd8f6c9a2eb0e2bf33eb86bd0e0e1f4f35` |

The content revision was checked in an isolated checkout with history and tags. It was seeded with the existing pinned dependencies and build products. The verification cache was disabled and the checkout stayed clean. This successor adds only the present receipt.

* `lake build` and `VERIFY_JOBS=4 bash scripts/verify.sh` returned zero. The full tier passed 398 checks including 346 library replays through LeanChecker, the axiom audit and the theorem index. The default full plan excludes 501 optional historical scripts.
* Separate runs passed constraint synthesis, inventory validation (755 results), ordinary and strict portal checks, the strict site build, site and catalogue tests, and manuscript history and pin checks. The inherited GF input warnings and the GF-526 pointer remain visible. The figure, declaration and portal generators ran before freeze. The updated directory contains 4,371 named theorems and lemmas.
* [Phase71Pell](../../NormalityChecker/Phase71Pell.lean) and [Phase71Blocks](../../NormalityChecker/Phase71Blocks.lean) also compiled as individual sources and passed standalone kernel replay. The independent declaration inventory covered all 76 and 50 theorem types respectively, including the two attributed zero-index lemmas omitted by the first text search. All axiom lists use subsets of the three standard axioms. One unused binder warning is inherited from Phase70Cosine.
* The [Pell](../../notes/phase71/Pell/check.py), [packing](../../notes/phase71/packing.py) and [Euler](../../notes/phase71/Euler/README.md) numerical checks passed under both `python3 -I -B` and `python3 -I -B -O` with matching output. The separation, limiting projection and joint Euler estimates are written deductions. The initialized trit identity is unconditional. Its recurrence corollaries require unbounded hits or signed drops. No named trit was selected.

No benchmark status changed. This receipt covers the local gate prior to push. Hosted checks have their own records. Internal AI review is not independent human peer review.
