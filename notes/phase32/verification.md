# Phase 32 verification

The research branch is `research/phase-32-arithmetic-information`. Its baseline is the final Phase 31 commit `c913f8ee01e257fe90d4eb6a5f845759cfc1dcc1`. The Phase 31 research commit `840cc7df7c3d9e7fd5b5783a1d6ccd1da65c21f1` is an ancestor. The phase uses the existing Windows worktree on a separate branch and an isolated Linux checkout on Hail. [Phase 31 hosted baseline](https://github.com/eldernos/MathematicsResearch/actions/runs/46320556240)

The mathematical checkpoint is `61db8310ce4c47f839d0add006f1b6c9ca4296a3`. The initial full regression run found a duplicate TOML evidence field associated with a moved atlas record. Inspecting the affected tests also identified an empty required barrier reference. Commit `983f46749319b50368b61ae839340ba88fc73759` restores the evidence field to CV-18 and links CO-11 to the applicable signed-transfer barrier. The targeted tests and the complete regression suite passed at the corrected research SHA.

## Hail results

The checkout ran on Linux x86-64 with Python 3.14.4 and the pinned Lean 4.36.0 release. At `983f46749319b50368b61ae839340ba88fc73759`, Hail passed 235 regression tests, the 8,844-job build, the audit of 3,220 public declarations against `propext`, `Classical.choice`, and `Quot.sound`, and the localized joint and manuscript companion checks. The regenerated declaration index matches 2,621 named public theorems and lemmas.

All 288 individual source modules passed `leanchecker`, followed by the separate root `replayFromImports` check. Citation and bibliography validation and the strict site build passed. The current Phase 32 script, seven Phase 31 certificates, and the two atlas validators exited successfully. The figure check confirmed 18 variants, and the history and SHA-256 check passed for all 15 archived manuscripts. Hail's checkout was clean before and after the suite.

The strict portal verified 295 registered results, including GF-110–115. The atlases contain 45 expansions, 58 barriers, 24 convergence frontiers, and 11 observables. Phase 32 adds BA-58, CV-23–24, and CO-09–11. The benchmark rosters contain 50 classical constants and 27 arithmetic families. The changes to BF-18 and BF-26 record mathematical bounds from GF-113–114. The fixed classical roster and publication files match their values at the baseline commit.

The Windows and Hail Phase 32 exact certificate transcripts match after line-ending normalization. The signed and factorial samples and the Taylor pair counts are finite measurements, and the worked coverage bounds use exact rational arithmetic.

An independent AI reviewer reconstructed the main mathematical arguments and the signed site estimate. Its integrated review prompted the three-point arc estimate and the more precise attribution of the finite-state entropy characterization. Independent human peer review remains outstanding. [Mathematical review](reviews/independent.md)

GitHub Actions reports hosted verification separately from this Hail receipt. [Phase 32 hosted runs](https://github.com/eldernos/MathematicsResearch/actions/workflows/lean.yml?query=branch%3Aresearch%2Fphase-32-arithmetic-information)

## Reproduction

Run these commands from the repository root on Hail.

```sh
bash scripts/verify.sh
python3 -B scripts/phase32_certificates.py
python3 -B scripts/phase27_expansion_atlas.py
python3 -B scripts/phase29_constraint_synthesis.py
python3 -B scripts/figures/build.py --check
python3 -B papers/check_release.py --require-all --verify-history
```

`scripts/verify.sh` covers Linux regression tests, the Lean build and axiom audit, the localized and companion checks, the declaration index, the strict portal, the website, citation and bibliography checks, all source-module replays, and the separate root replay. The per-source-module replays may run in parallel after the build.
