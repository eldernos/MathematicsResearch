# Phase 28 Verification Record

This file records the reproducible Lean 4 (executed on remote Linux build host `hail`, never WSL), exact-arithmetic Python, Expansion Atlas, documentation-portal, benchmark, citation, site, and archived release-integrity checks executed on branch `research/phase-28-structural-exploitation`. **Cross-model review is not independent human peer review; finite digit statistics are finite measurements only; conditional results and unrefereed preprints never change a benchmark status.**

## 1. Lean 4 kernel verification (`v4.36.0` on remote Linux server `hail`)

Three new flagship Lean 4 modules (+`5,176` lines, +`106` named public theorems/lemmas in `README.md`, +`126` audited public declarations) were added, wired into [`NormalityChecker.lean`](../../NormalityChecker.lean), [`Audit.lean`](../../Audit.lean), and [`docs/data/topics.toml`](../../docs/data/topics.toml), and verified on `hail` (`~/math-research-build`):

- [`NormalityChecker/Base256Lambert.lean`](../../NormalityChecker/Base256Lambert.lean) — **564 lines, 7 flagship public theorems** (`GF-66`: `normalIn_of_normalIn_pow`, `erdosBorweinPlusPow_not_normalIn_two_pow`, `erdosBorweinPlusPow_disjunctive_nonnormal`, `erdosBorweinPlusPow_not_simplyNormal_base4`, `_base8`, `_base256`, `erdosBorweinPlus_eight_not_simplyNormal_base256`).
- [`NormalityChecker/ReciprocalPeriodicity.lean`](../../NormalityChecker/ReciprocalPeriodicity.lean) — **2,796 lines, 46 public theorems** (`GF-67`: `finiteA_root_exists_unique`, `finiteA_eq_linear_mul_factorB`, `factorB_mul_invC`, `invC_natDegree_eq`, `recipCoeff_tail_formula`, `recipCoeff_onset_sharp`, `orderOf_root_eq_localPeriod`, `recipCoeff_minimalPeriod_primePow`, `recipCoeff_minimalOnset_primePow`, `recipCoeff_oddPrime_minimalPeriod`, `recipCoeff_two_minimalPeriod`, `recipCoeff_composite_minimalPeriod_and_onset`, `lambertCoeffInt_modEq_neg_recipCoeff`, `lambertCoeffInt_two_minimalPeriod_and_onset`, `lambertCoeffInt_composite_minimalPeriod_and_onset`).
- [`NormalityChecker/PellOstrowskiOrbit.lean`](../../NormalityChecker/PellOstrowskiOrbit.lean) — **1,816 lines, 53 public theorems** (`GF-68`: `pellRep_exists`, `pellRep_unique`, `pell_ostrowski_bounds`, `pell_floor_formula`, `pell_binary_digit_parity`, `pell_bit_readout`, `pell_same_shift_transition_cutoff`, `pell_one_step_to_k_one`, `sqrtTwo_discrepancy_iff_k_one`, `sqrtTwo_discrepancy_iff_ground_density`, `sqrtTwo_discrepancy_iff_k_le_two`, `pell_doubling_descent_ge_three`, `pell_doubling_descent_eq_two`, `pell_doubling_max_dwell_three`, `pell_doubling_unbounded_jump_from_one`, `pell_orbit_jump_sixty_four`).

Commands verified on `hail` (all exit `0`, `0` errors, `0` warnings, `0` `sorry`s):

- `lake build` — **8,814** jobs succeeded cleanly.
- `lake env lean Audit.lean` — audited **2,834** public theorem declarations (+126 over Phase 27); every declaration uses only `[propext, Classical.choice, Quot.sound]`.
- `lake env lean scripts/test_localized_joint.lean` — passed.
- `lake env leanchecker NormalityChecker.Base256Lambert` — independent kernel replay exited `0`.
- `lake env leanchecker NormalityChecker.ReciprocalPeriodicity` — independent kernel replay exited `0`.
- `lake env leanchecker NormalityChecker.PellOstrowskiOrbit` — independent kernel replay exited `0`.
- `import LeanChecker; #eval replayFromImports \`NormalityChecker` — root kernel replay exited `0`.
- `NORMALITY_UPDATE_THEOREM_INDEX=1` and `=0 lake env lean scripts/readme_theorems.lean` — updated and verified `README.md` and `docs/data/declarations.json` against **2,320** named public theorems and lemmas (+106 over Phase 27).

## 2. Exact-arithmetic Python verification scripts

All seven Phase 28 research scripts (totalling **235,004+** zero-float exact/enclosure assertions plus Track B's 37-line exact transfer/branch certificates and Track G's 38 exact helpers & 15 constant solvers), the expanded 45-entry Expansion Atlas validator, the Stage 0.1 regression suite, and all repository unit tests ran cleanly on Windows (never WSL) with `exit 0`:

| Script | Checks / Scope | Cross-Provider Review Status |
| --- | --- | --- |
| [`scripts/test_phase28_corrections.py`](../../scripts/test_phase28_corrections.py) | `8/8` regression tests locking Stage 0.1 corrections | Passes in full `unittest discover` suite |
| [`scripts/phase27_expansion_atlas.py`](../../scripts/phase27_expansion_atlas.py) | Validates **45 records (`EA-01`–`EA-45`)** against `docs/atlas/SCHEMA.md` + 45 zero-float record certificates + Phase 27 checks (AST-audited zero floats) | Exit `0` after `EA-41`–`EA-45` & `EA-07` addition |
| [`scripts/phase28_lambert_intrinsic.py`](../../scripts/phase28_lambert_intrinsic.py) | **`21,433`** zero-float checks (`21,329 [exact] + 104 [encl]`, AST & tokenizer audited) | Track A (`GF-69`), post-repair **ACCEPT** (`0/0/0`) |
| [`scripts/phase28_algebraic_normality.py`](../../scripts/phase28_algebraic_normality.py) | **`37/37`** deterministic lines, exact integer/rational transfer, branch, & subshift certs (AST zero-float) | Track B (`GF-70`), post-repair **ACCEPT** (`0/0/0`) |
| [`scripts/phase28_reciprocal_stoneham.py`](../../scripts/phase28_reciprocal_stoneham.py) | **`24,266`** zero-float exact checks (AST & tokenizer audited) | Track C (`GF-71`), **ACCEPT** (`0` Crit, `0` Maj, `5` Min) |
| [`scripts/phase28_classical_exploitation.py`](../../scripts/phase28_classical_exploitation.py) | **`9,532`** zero-float assertions (`8,410 [exact] + 1,121 [encl] + 1 [consistency]`, AST & runtime audited) | Track D (`GF-72`), post-repair **ACCEPT** (`0/0/0`) |
| [`scripts/phase28_algebraic_pell.py`](../../scripts/phase28_algebraic_pell.py) | **`82,667`** zero-float exact checks (`40` AST-audited functions) | Track E (`GF-73`), post-repair **ACCEPT** (`0/0/0`) |
| [`scripts/phase28_modular_reciprocal.py`](../../scripts/phase28_modular_reciprocal.py) | **`97,106`** zero-float assertions (`27,966 [exact] + 69,140 [encl]`, `51` functions / `139` sites AST-audited) | Track F (`GF-74`), post-repair **ACCEPT** (`0/0/0`) |
| [`scripts/phase28_applications_demo.py`](../../scripts/phase28_applications_demo.py) | `--check-note` exact match, AST zero-float across `38` exact helpers & `15` constant solvers | Track G (`GF-75`), **ACCEPT** (`0` Crit, `0` Maj, `6` Min) |

## 3. Portal, benchmark, figure, citation, site & release-integrity verification

All repository-wide mechanical validators passed with exit code `0`:

- `python -B scripts/figures/build.py` and `python -B scripts/figures/build.py --check`
- `python -B scripts/portal.py build` and `python -B scripts/portal.py check --strict`
- `python -B scripts/check_citation.py`
- `python -B scripts/site.py bib --check` and `python -B scripts/site.py build --strict`
- `python -B papers/check_release.py --require-all --verify-history`
- `python -B -m unittest discover -s scripts -p "test_*.py"`
- `NORMALITY_UPDATE_THEOREM_INDEX=0 lake env lean scripts/readme_theorems.lean` on `hail` (confirmed **2,320** named public theorems after `portal.py build` and LF normalization of `README.md`).
- Archived releases (`papers/01`–`papers/10`, `papers/manifest.toml`, `papers/SHA256SUMS`, `papers/alphaxiv-records.toml`, `docs/registry/papers.toml`) and compiled candidate manuscripts (`papers/11`–`papers/16`) remain completely untouched; zero `.pdf` files and zero `.serena/` files committed.
