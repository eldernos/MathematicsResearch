# Phase 64 Verification Receipt

**Branch:** `research/phase-64-classical-digit-laws`  
**Frozen math commit (`MATH_SHA`):** `536d78a340e1d1c0bc39c71290380c5bee10eb23`  
**Frozen tree (`MATH_TREE`):** `0eecb228c659c5222670748966d5d405569a0214`  
**Base commit (Phase 62–63 + `origin/main` merge):** `eb07a77d9d351fa429bb405b2683a735d290884e`  
**Build and verification host:** Remote Linux server `Hail` (Lean `v4.36.0`, Python `3.14.4`)  
**Benchmark status diff (`git diff eb07a77d -- docs/benchmarks/`):** empty (zero permanent benchmark status changes in `BC-01`–`BC-50`, `BF-01`–`BF-27`, or `OB-*`).

> **Scope and review caveat.** Cross-model AI review is not independent human peer review. OpenAI's 12 December 2026 Lean release (`openai/math` commit `0a7d702ba75db81ba09de7600adeefcd637588c1`) is an unrefereed `External input` (`review.status: unchecked`); Andrew Sutherland's independent checks cover the *abc* challenges (`ClassicalABC`, `EffectiveABC`, `SharpHigherABC` pass; `MinimalFourTermException` fails Comparator) and do **not** cover `CurvePeriods`, `MixedTate`, `Vojta`, or `GRH/ERH`.

---

## 1. Hail Release Gate Summary (`MATH_SHA = 536d78a340e1d1c0bc39c71290380c5bee10eb23`)

All checks ran in a clean detached checkout of `536d78a340e1d1c0bc39c71290380c5bee10eb23` on Hail (exit code `0`, `FINAL_GATE_100_PERCENT_GREEN`):

| Check | Result | Notes |
|---|---|---|
| `lake build` | **PASS** | `9,230` jobs, 0 errors, 0 warnings on all three new Phase 64 modules |
| `lake env lean Audit.lean` | **PASS** | `1,066` audited declarations, `0` non-standard axioms (all within `[propext, Classical.choice, Quot.sound]`), `0` `sorry` |
| `lake env leanchecker NormalityChecker.Phase64DecimalEuler` | **PASS** | Standalone kernel replay (`44.918s` in `verify.sh`) |
| `lake env leanchecker NormalityChecker.Phase64MonicQuadraticAndWindows` | **PASS** | Standalone kernel replay (`5.380s` in `verify.sh`) |
| `lake env leanchecker NormalityChecker.Phase64ParityThreshold` | **PASS** | Standalone kernel replay (`5.293s` in `verify.sh`) |
| `lake env lean scripts/readme_theorems.lean` | **PASS** | `3,964` named public theorems and lemmas verified against `README.md` and `docs/data/declarations.json` |
| `python3 scripts/portal.py check` | **PASS** | `735` registered results (`GF-547`–`GF-555` added), `485` Markdown files, links, anchors, identifiers, topics, and figures |
| `python3 scripts/phase29_constraint_synthesis.py` (`docs:barriers`) | **PASS** | `301` barriers (`BA-296`–`BA-301` added; `BA-293` erratum fixed), `18,853` exact assertions, 0 floats |
| `python3 scripts/phase38_validate_inventory.py` (`docs:inventory`) | **PASS** | `735/735` registry coverage, `724` nodes, `632` edges |
| `VERIFY_JOBS=8 nice -n 12 bash scripts/verify.sh` | **PASS** | Full repository gate including all 220+ `lean:replay` modules, `python:unittest`, all paper Lean/Python checks |
| Site tests & strict build (`test_reference`, `test_catalogue`, `test_site_learn`, `test_site`, `site.py build --strict`) | **PASS** | `4/4`, `7/7`, `3/3`, `79/79` tests green; `790` site files built with `--strict` |
| `papers/check_release.py --require-all --require-reviews --verify-pins --verify-history` | **PASS** | Verified source companions and SHA-256 for `15` manuscripts |
| `~/phase38-full-gate` cleanliness | **PASS** | `0` dirty files |
| `LIVE_SEARCH_WORKERS` | **PASS** | `0` |

---

## 2. Kernel-Verified Phase 64 Lean Modules (Lean `v4.36.0`)

All three modules contain zero `sorry`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern`, `partial`, `admit`, or `set_option` tokens, depend only on `[propext, Classical.choice, Quot.sound]`, and passed cross-provider Lean referee audits:

| Module | Public theorems | Author | Cross-provider Lean referee | Verdict |
|---|---:|---|---|---|
| `NormalityChecker/Phase64DecimalEuler.lean` | 13 (+1 def) | Astra 6.3 | Opus 5.5 ([`r3-lean-decimal-euler-review-opus.md`](r3-lean-decimal-euler-review-opus.md)) | **PASS** (0C/0M/0 math m) |
| `NormalityChecker/Phase64MonicQuadraticAndWindows.lean` | 22 (+4 defs) | Opus 5.5 | Astra 6.3 ([`r3-lean-monic-windows-review-astra.md`](r3-lean-monic-windows-review-astra.md)) | **Proved as written** (0C/0M/1 docstring m repaired) |
| `NormalityChecker/Phase64ParityThreshold.lean` | 70 (+28 defs) | Opus 5.5 | Astra 6.3 ([`r3-lean-parity-review-astra.md`](r3-lean-parity-review-astra.md)) | **Proved as written** (0C/0M/0m) |

---

## 3. Dual-Mode Exact Replays on Hail (`python3 -I -B` and `python3 -I -B -O`)

Every Phase 64 Python verifier exited `0` with `0` bytes on stderr and byte-identical stdout across `-I -B` and `-I -B -O` on Hail (LF line endings):

| Script | Source SHA-256 (LF) | Stdout SHA-256 (LF) | Bytes |
|---|---|---|---:|
| `scripts/phase64_add2_curve_periods_astra.py` | `053067707f4c4251f91a0fc9cfe52a9f3db84b8c7a27f7f9851ad04b43d6ddee` | `39b11ae99bf0fe1ef6de6746e6d4d4a7fd73c0a18c22909d7848cc4e9e61afee` | 613 |
| `scripts/phase64_add3_vojta_shifted_norm_opus.py` | `3274ea5ffb5b0d4afd14137c4a0a28edcd653c5281243ed03aa563f14c812642` | `556a379efdf079a37255b9122e61bf228abbfc7906ada4ab9f86b8994e5098bc` | 22508 |
| `scripts/phase64_w1_e1_decimal_e_opus.py` | `09f7cde4460dccd9fc2af062e0682d7dba22742cfdc1318c6efd01efa6f72906` | `52bc12353ea13e707bf13121fe402389801e3d9f73bb7ab9d29b4c2771f725cc` | 3357 |
| `scripts/phase64_w1_e2_euler_allbases_astra.py` | `fc4c52f02a9dba0a0124a9a9363a7d9a318c8820378931c14665c1c9ca0e6204` | `a509bc61cccae554654f179c0c614eea0aa5b3366583c9db0236b3a5e5cc2579` | 1013 |
| `scripts/phase64_w1_lp_ln2_pi_opus.py` | `9b200ad3ffbfca4b8922f0db72fdcf1fab3fa5dcfe398fae5c11bd2e7d973fbe` | `a928d433e220a86aacb10fdab0ebcd6c87f47fd38ff69e90b2350c48e8b81c28` | 4283 |
| `scripts/phase64_w1_m_multibase_neon.py` | `4dca7ff85bd120f61b27a28218c4b9a56c39cf1d7a23f1fb08e7803c6e52ec6a` | `bc340bd0e693e843756673bcfb26fe88c4f5ad17f00461a7d506e8dd30e1ea6d` | 381 |
| `scripts/phase64_w1_q1_reflected_quad_astra.py` | `c74cf9455d74816491153a59e3bf83dd1ec363b66ea159faaaeb0d0915c3099f` | `0bae576e3e2fa8e7affa8c2c05c6c77e5018d01cb797bc4ec1b8c1696d81857a` | 1016 |
| `scripts/phase64_w1_q2_ordinary_quad_sol.py` | `28e42b2dbdf8318a5b33cb6936076b2acd3d0f997921ea804a8bcdd0f408b888` | `3c6cfdd10ddc1eba7e585ad9b88e1146bb5adb8d0b31aad2339afc221a92bd27` | 948 |
| `scripts/phase64_w1_t_ternary_quad_astra.py` | `d590eeda3af90e6d8efcf994b99e56401c9903088e1ff9f34295ddeb528f314a` | `15c63e3b1108cb27cb17482a06caef1582e53b0a0694ceb08c8d32f6622f6861` | 325 |
| `scripts/phase64_w1_w_parity_opus.py` | `f392085e29515bbae5c0d0cccfb8a606bb09dafc24fb3d750673b9a85a3bd23a` | `1c33b5bbd7745892d3e0ea0c06e51cb838ef61bb3e42c0e9254e3e4541b2f00b` | 7461 |
| `scripts/phase64_w1_wc_wildcard_neon.py` | `cda5613e7c9c41a8e130f7a976e61e506754aad6a78bfc85f7eb9cfda2b352fa` | `c41239279e58ea4462f90549dbd8c333af1d3a4ba6312fd27f20bf4dc8d441ba` | 790 |

---

## 4. Separate Lean 4.34.1 External-Input Composition (`scripts/phase64_lean_compositions/abc_composition/`)

- Compiled all `507` repository modules in the import closure of `OAI.NumberTheory.ABC.Main` (`openai/math` commit `0a7d702ba75db81ba09de7600adeefcd637588c1`) from source on Hail against Mathlib `d13f23b7` (`leanprover/lean4:v4.34.1`).
- Compiled `NormalityChecker/Phase59AbcRadicals.lean` with **zero port diff** (`e76b5a15cb99c23406294c72ceaaba02e4e8ae421cb53523bafd2b9d916053ce`) and discharged all `13` conditional Phase 59 theorems; all `28` audited declarations depend only on `[propext, Classical.choice, Quot.sound]`.
- Standalone `leanchecker` passed on the three top-level modules (`OAI.NumberTheory.ABC.Main`, `NormalityChecker.Phase59AbcRadicals`, `Phase64AbcComposition`) and on `506/507` closure modules; `OAI.NumberTheory.ABC.Polar` was killed by Linux OOM (`SIGKILL` at ~31.8 GB RSS) on shared Hail and remains to be replayed under `leanchecker` on a higher-memory host.
- Cross-provider audited in [`r1-add1-abc-review-sol.md`](r1-add1-abc-review-sol.md); `check_axioms.py` tightened to enforce all `28` exact expected declarations, and `closure_makefile.py` hardened against whitespace/Make-special characters.
