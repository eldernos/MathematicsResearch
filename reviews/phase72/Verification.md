# Phase 72 · Unified verification receipt

15 December 2026 UTC. Hail Linux, Python 3.14.4, Lean 4.36.0, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.

| Revision | Git commit | Git tree |
|---|---|---|
| Combined baseline | `1bf5debc7417d8323710da5af34eaaf41d1be9e5` | `57fb88d19e1bbc55577af62a6cc7f740db810d6f` |
| Verified content | `b072de354261fbf8cd958f2e6ce14680bd5ebaa3` | `76d8b7c401b5a8968331581ae1455360a3b8c5cf` |

The baseline joins Pell receipt `e2cea97b0dcf2905ea591ab782d56be5fbbdbdab` and Lambert receipt `016bb4332cf3ab9c1659e6d2b0322f9df54374a1`. Both gates ran in isolated checkouts with history and tags, sharing the pinned packages and reusing compiled dependency products. The verifier ran uncached. The checkout stayed clean after regeneration. The present commit adds only this receipt.

* On the baseline, `VERIFY_JOBS=4 bash scripts/verify.sh` passed 401 checks, including 347 Lean import replays. SHA-256 of the verification log is `5be2a82fc1efc79b50b62dab3bff68cc6ea850f60665f7a10a5f951596b2fcf1`.
* On the final content, `VERIFY_JOBS=6 bash scripts/verify.sh` passed 404 checks, including 350 Lean import replays. SHA-256 of the verification log is `c238e231bad6c2cc16ae9494e5485e8f020e63fe59d460ec7fc2561f90d4b6eb`. Both plans omit 501 optional historical scripts. The Python discovery check runs exclusively at the same 900-second limit. All 762 test IDs were preserved. Five tests needing Node skipped under the default PATH and passed on both revisions in separate runs with Node.
* The library build, axiom audit, regenerated index, constraint synthesis, figure generation, portal build, strict portal and site checks, occurrence checks, Phase 38 inventory, and manuscript release, history and pin checks passed. The inherited Phase70Cosine unused variable, GF metadata and GF-526 audit-pointer warnings remain. The registry has 777 results and the index has 4,529 named theorems and lemmas. Six benchmark reference or explanation fields changed from the combined baseline. No status changed.
* [Parity](../../NormalityChecker/Phase72Parity.lean), [Sine](../../NormalityChecker/Phase72Sine.lean) and [Mixture](../../NormalityChecker/Phase72Mixture.lean) passed separate `lake env leanchecker` runs. All 131 new named theorems and lemmas use at most `propext`, `Classical.choice` and `Quot.sound`.
* The [word comparison](../../notes/phase72/crossing.py) passed separately under `python3 -I -B` and `python3 -I -B -O` with identical output, SHA-256 `b8f5a9a2f5810aa873c6c877017bbf7592f76df195323aa1d14ce1ca5dc70273`. This finite calculation and the written proofs do not verify Stefan Ringer's external arithmetic preprint. The named ternary recurrence estimates remain open. Cross-model review is not independent human peer review.

The earlier [Pell workflow](https://github.com/eldernos/MathematicsResearch/actions/runs/49445556630) remains a historical Python timeout. These results apply to the specified revisions on Hail. Hosted workflows triggered by the receipt are subsequent evidence.
