# Phase 33 verification receipt

Branch `research/phase-33-arithmetic-proof-exploitation` starts at the exact Phase 32 final head `5ce554ab166535037ce9f6cfd50a2fd69d18381b`, including the fully verified Phase 32 research commit `983f46749319b50368b61ae839340ba88fc73759`. GitHub Actions reported success on the Phase 32 final head. The Phase 33 mathematical checkpoint is `fdc74bc09b888c9bb439b042e570c5d60657c5a9`. The corrected research SHA is `957edbd1fd8cb18bb109d5aefebc4241c108f63a`. [Phase 32 hosted baseline](https://github.com/eldernos/MathematicsResearch/actions/runs/46365987265)

The three new finite Lean statements concern short-arc confinement, carry cost of groups of radix-many arrivals and the collision norm of exceptional mass. The index was regenerated after a Hail build to 2,624 named declarations. The initial isolated verification worktree did not pass the clean-worktree gate because the cache root was represented by a symlink. The subsequent run uses a normal ignored cache directory. The first full regression run found a historical assertion that BC-37 still had open discrepancy and frequency statuses. The correction retains its two checks of the historical residual claims and requires the new statuses to cite GF-127 as a written proof.

The new declarations are `NormalityChecker.radix_short_arc_lift_bound`, `NormalityChecker.LambertTransitionWindows.grouped_arrivals_add_digits_le_raw_add_carry`, and `NormalityChecker.InnovationInformation.collision_sqrt_add_exception`. [Short-arc Lean file](../../NormalityChecker/BinaryDiscrepancy.lean) · [Carry Lean file](../../NormalityChecker/LambertTransitionWindows.lean) · [Information Lean file](../../NormalityChecker/InnovationInformation.lean)

The strict portal covers 310 registered results, including GF-116–130. The 50 classical IDs, names and formulas and the 27 family IDs and names match the Phase 32 rosters. BC-37 now records strict discrepancy and positive lower digit frequencies for ordinary E(2) from GF-127. BF-18 and BF-26 record the fixed deficits and the new ordinary and signed discrepancy bounds. The atlases contain 45 expansions, 61 barriers, 25 frontiers and 13 observables. The research diff adds BA-59–61, CV-25, and CO-12–13, and updates CO-11. The diff preserves publication files, registry paper records and figure assets.

The reviewers reproduced the many-source sieve and carry passage, the marked external-input reconstruction, and the cap-two growing-cutoff and selection arguments. Material clarifications include the factorial lift grid condition, the first-bank exterior error budget, the product over exterior coordinates, and the sharp discrepancy citation for the Taylor lag bits. The post-repair dispositions record the resulting scope. Independent AI proof review does not constitute human peer review. [Many-source review](reviews/e-star.md) · [Marked proof review](reviews/mira-signed.md) · [Cap-two and factorial review](reviews/classical-and-cap-two.md) · [Further classical review](reviews/reciprocal-and-classical.md)

## Hail results

The clean corrected research checkout at `957edbd1fd8cb18bb109d5aefebc4241c108f63a` ran on Linux x86-64, Python 3.14.4, and the pinned Lean 4.36.0 release. All 238 regression tests passed. The 8,844-job build, localized joint checks, manuscript companions and audit of 3,223 public theorem declarations passed. The audit accepts `propext`, `Classical.choice` and `Quot.sound`. The declaration index matches 2,624 named theorems and lemmas. The strict portal, citation metadata, bibliography and strict site build passed.

The 288 per-source-module `leanchecker` replays and the separate root `replayFromImports` check passed. The complete Hail command exited successfully and verified that the worktree remained clean.

The ordinary Lambert and reciprocal certificate transcripts agree exactly between Windows and Hail after normalizing line endings. The independent classical review reproduces the π band count, the three crossing positions and the minimum-denominator conclusion without relying on the production phase-prefix arithmetic alone.

The eight Phase 33 arithmetic certificate programs, the Phase 32 certificate, the seven Phase 31 certificates and both atlas validation programs passed. The figure check confirmed 18 variants. The release check verified source companions and archived SHA-256 hashes for 15 manuscripts. [Hosted checks for the Phase 33 branch](https://github.com/eldernos/MathematicsResearch/actions/workflows/lean.yml?query=branch%3Aresearch%2Fphase-33-arithmetic-proof-exploitation)

## Reproduction

Run these commands from the project root on Hail.

```sh
bash scripts/verify.sh
for proof in scripts/phase33_*.py; do python3 -B "$proof"; done
python3 -B scripts/phase32_certificates.py
python3 -B scripts/phase27_expansion_atlas.py
python3 -B scripts/phase29_constraint_synthesis.py
python3 -B scripts/figures/build.py --check
python3 -B papers/check_release.py --require-all --verify-history
```

The standard script runs the Python regression suite, Lean build, axiom audit, localized joint and manuscript companion checks, declaration index, strict portal, site and citation checks, per-module replays and the independent root replay. Per-module replays may run in parallel after the build. The earlier Phase 31 arithmetic scripts are also compatible with the Phase 33 tree.
