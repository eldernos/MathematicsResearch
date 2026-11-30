# Phase 27 Verification Record

This file records the reproducible Lean 4 (executed on remote Linux build host `hail`, never WSL), exact-arithmetic Python, LaTeX (`~/.TinyTeX` on `hail`), documentation-portal, benchmark, and release-integrity checks executed on branch `research/phase-27-expansion-architecture`. **Cross-model review is not independent human peer review; finite digit statistics are finite measurements only; conditional results (including external Dirichlet GRH comparisons and `BC-29` $\beta$-sieve refinements) never change a benchmark status.**

## 1. Lean 4 kernel verification (`v4.36.0` on remote Linux server `hail`)

Two new Lean 4 modules (+`3,947` lines, +`220` theorems, +`206` named public theorems/lemmas in `README.md`, +`238` audited public declarations) were added, wired into [`NormalityChecker.lean`](../../NormalityChecker.lean), [`Audit.lean`](../../Audit.lean), and [`docs/data/topics.toml`](../../docs/data/topics.toml), and verified on `hail` (`~/math-research-build`):

- [`NormalityChecker/LambertDisjunctivity.lean`](../../NormalityChecker/LambertDisjunctivity.lean) — **2,780 lines, 126 theorems** (`NormalityChecker.LambertDisjunctivity`, `GF-57`: `erdosBorweinPow_disjunctive_base2`, `erdosBorweinOddPow_disjunctive_base2`, `erdosBorweinPlusPow_disjunctive_base2`, `bc37_erdosBorwein_disjunctive`, `bc38_erdosBorweinOdd_disjunctive`, `bc39_erdosBorweinPlus_disjunctive`, `disjunctive_two_pow_iff`, `wordCount_spacer_le`, `erdosBorwein*_disjunctive_two_pow`, `erdosBorwein*_wordCount_ge_exp`, `erdosBorweinPow_disjunctive_nonnormal`, `erdosBorweinPlusPow_disjunctive_nonnormal_two`, `_four`).
- [`NormalityChecker/ExpansionArchitecture.lean`](../../NormalityChecker/ExpansionArchitecture.lean) — **1,167 lines, 94 theorems** (`83` public, `11` private; `NormalityChecker.ExpansionArchitecture`, `GF-58`: `nine_mul_blockWeightSum`, `blockWeight_average`, `not_orderNormal_of_light`, `stonehamA_mul_G`, `recipCoeff_modEq`, `padicValRat_recipG`, `sum_abs_recipG_le`, `lambertCoeffInt_modEq`, `padicValRat_lambertCoeff`, `carry_gauge_iff`, `gauge_unique`, `subproduct_expand`, `tendsto_op12_product`, `normal_affine_rat_iff`, `quadratic_field_all_irrationals_equiv`, `pell_unit_normal_iff`, `pell_zpow_normal_iff`).

Commands verified on `hail` (all exit `0`, 0 errors, 0 warnings, 0 `sorry`s):

- `lake build` — **8,806** jobs succeeded cleanly.
- `lake env lean Audit.lean` — audited **2,708** public theorem declarations (+238 over Phase 26); every declaration uses only `[propext, Classical.choice, Quot.sound]`.
- `lake env lean scripts/test_localized_joint.lean` — passed.
- `lake env leanchecker NormalityChecker.LambertDisjunctivity` — independent kernel replay exited `0`.
- `lake env leanchecker NormalityChecker.ExpansionArchitecture` — independent kernel replay exited `0`.
- `import LeanChecker; #eval replayFromImports \`NormalityChecker` — root kernel replay exited `0`.
- `NORMALITY_UPDATE_THEOREM_INDEX=1` and `=0 lake env lean scripts/readme_theorems.lean` — updated and verified `README.md` and `docs/data/declarations.json` against **2,214** named public theorems and lemmas (+206 over Phase 26).

## 2. Exact-arithmetic Python verification scripts

All seven Phase 27 research scripts (totalling **966,157** zero-float exact/enclosure assertions across Tracks A–G), the Stage 0.1 regression suite, and all repository unit tests ran cleanly on Windows (never WSL) with `exit 0` and zero floats in exact assertions:

| Script | Checks / Scope | Cross-Provider Review Status |
| --- | --- | --- |
| [`scripts/test_phase27_corrections.py`](../../scripts/test_phase27_corrections.py) | 4/4 regression tests locking Stage 0.1 corrections | Passes in full `unittest discover` suite |
| [`scripts/phase26_classical_nonlinear.py`](../../scripts/phase26_classical_nonlinear.py) | `180,934` exact assertions (post-Audit 4 `m5` outward-rounding guards) | Re-verified exit `0` after Stage 0.2 Audit 4 repair |
| [`scripts/phase27_expansion_atlas.py`](../../scripts/phase27_expansion_atlas.py) | **`779,783`** zero-float checks (`713,722 [exact]` + `66,061 [encl]`, validates `EA-01`–`EA-40` vs `SCHEMA.md`) | Track A (`GF-59`), AST zero-float verified, post-repair **ACCEPT** (`0/0/0`) |
| [`scripts/phase27_classical_discovery.py`](../../scripts/phase27_classical_discovery.py) | **`4,608`** zero-float checks (`4,520 [exact]` + `88 [encl]`, `43` AST & runtime audited functions) | Track B (`GF-60`), `float_leaks=0`, post-repair **ACCEPT** (`0` Crit, `0` Maj) |
| [`scripts/phase27_reciprocal_stoneham.py`](../../scripts/phase27_reciprocal_stoneham.py) | **`40,247`** zero-float checks (`890 [encl]`, AST + tokenizer verified) | Track C (`GF-61`), post-repair **ACCEPT** (`0/0/0`) |
| [`scripts/phase27_algebraic_quadratic.py`](../../scripts/phase27_algebraic_quadratic.py) | **`57,202`** zero-float checks (`57,132 [exact]` + `70 [encl]`, `36` AST & runtime audited functions) | Track D (`GF-62`), post-repair **ACCEPT** (`0` Crit, `0` Maj) |
| [`scripts/phase27_lambert_frontier.py`](../../scripts/phase27_lambert_frontier.py) | **`24,265`** zero-float checks (`15,326 [exact]` + `8,939 [encl]`, +`3 [finite]`, AST & arithmetic-instrumented) | Track E (`GF-65`), post-repair **ACCEPT** (`0` Crit, `0` Maj) |
| [`scripts/phase27_constructive_modular.py`](../../scripts/phase27_constructive_modular.py) | **`54,966`** zero-float checks (`52,379 [exact]` + `2,587 [encl]`, `70` AST-audited exact-zone functions) | Track F (`GF-63`), 60-digit Decimal re-certified, post-repair **ACCEPT** (`0/0/0`) |
| [`scripts/phase27_determinants_analytic.py`](../../scripts/phase27_determinants_analytic.py) | **`5,086`** zero-float checks (`5,035 [exact]` + `47 [encl]` + `4 [consistency]`, AST & runtime-traced) | Track G (`GF-64`), post-repair **ACCEPT** (`0` Crit, `0` Maj) |

## 3. Reproducible LaTeX manuscript verification (`~/.TinyTeX` on `hail`)

- **Proposed Paper XVI v1.0 (post-Audit 3 `M1`, `M2`, `m1`–`m6` errata)** ([`papers/16-computable-badly-approx-normality/`](../../papers/16-computable-badly-approx-normality/)): compiled cleanly in two independent builds in `/tmp/paper16-build` on `hail` (`SOURCE_DATE_EPOCH=1795547923`, `latexmk -pdf`), 25 pp., `696,584` bytes, `0` LaTeX/BibTeX warnings, `0` overfull/underfull hboxes, `0` `??`, byte-identical PDF SHA-256 `f04e16a82f0e14f09922350623ee058cfb7e80a6170a007be6f7a7099c51ae81`, `paper.tex` SHA-256 `c5c3cc13aa7ac5fac5b1fae9ddf29da7becf5699e682586b155796ff3cc22876`; `/tmp/paper16-build` removed and zero `paper.pdf` committed.
- **Candidate Paper XIV v1.1** preserved untouched; Phase 27 upgrades separated cleanly in [`papers/14-dense-digit-mass-lambert/EXTENSION-GF52.md`](../../papers/14-dense-digit-mass-lambert/EXTENSION-GF52.md).
- **Archived releases (`papers/01`–`papers/10`, `papers/manifest.toml`, `papers/SHA256SUMS`, `papers/alphaxiv-records.toml`, `docs/registry/papers.toml`):** completely untouched and verified by `papers/check_release.py --require-all --verify-history`.

## 4. Portal, benchmark, site, citation & release-integrity verification

All repository-wide mechanical validators passed with exit code `0`:
- `python -B scripts/figures/build.py` and `python -B scripts/figures/build.py --check`
- `python -B scripts/portal.py build` and `python -B scripts/portal.py check --strict`
- `python -B scripts/check_citation.py`
- `python -B scripts/site.py bib --check` and `python -B scripts/site.py build --strict`
- `python -B papers/check_release.py --require-all --verify-history`
- `python -B -m unittest discover -s scripts -p "test_*.py"`
- `NORMALITY_UPDATE_THEOREM_INDEX=0 lake env lean scripts/readme_theorems.lean` on `hail` (confirmed `2,214` named public theorems after `portal.py build` and LF normalization of `README.md`).
