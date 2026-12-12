# Phase 58 Hail Verification Receipt

- **Branch:** `research/phase-58-classical-digit-distribution`
- **Verified mathematical research commit (`MATH_SHA`):** `530d2a864db055eeb0e6638b9ebf73c4c45c5ab2`
- **Verified mathematical tree (`MATH_TREE`):** `9f6c7cc3a015ee9cd571e592b2c09e2068d4b8cb`
- **Base Phase 57 receipt SHA:** `cfe6a7ed4c0e967e710e0cd3be28db5c11006695`
- **Base Phase 57 verified math SHA:** `bc6fae863988909e7295fdf04cbf49833ffeab71` (tree `db169fc652bccbe96d647547dd18d175631e9c6e`)
- **Main branch (untouched):** `9a22456fdad3d39dd9ec19500dc11494a24fa9d7`
- **Verification host:** Remote Linux build/test server `hail` (`~/phase38-full-gate`, Lean 4.36.0, never WSL)
- **Date (UTC):** `2026-12-11`
- **Review caveat:** Cross-provider AI review is an internal error-catching discipline and is **not** independent human peer review.

---

## 1. Full Repository Release Gate (`scripts/verify.sh`)

- Command: `VERIFY_JOBS=6 bash scripts/verify.sh` on clean checkout of `530d2a864db055eeb0e6638b9ebf73c4c45c5ab2` (`FINAL_PORCELAIN=0`)
- **Effective tier:** `full`
- **Baseline:** `530d2a864db055eeb0e6638b9ebf73c4c45c5ab2` (HEAD)
- **Executed:** `371/371` checks **PASS**
- **Eliminated duplicates:** `336`
- **Fallback:** `no`
- **Result:** **`pass`**
- Key timings:
  - `lean:build`: `pass (3.189s)` (8,956 jobs, 0 warnings/errors on both Phase 58 modules)
  - `lean:audit`: `pass (6.797s)` (standard axioms `[propext, Classical.choice, Quot.sound]` only)
  - `lean:theorem-index`: `pass (6.143s)` — **`3,659` named public theorems and lemmas** (`3,589 + 70` new zero-external-input Phase 58 theorems)
  - `lean:replay:NormalityChecker.Phase58AllRadixQuadratic`: `pass (5.993s)` (41 public theorems)
  - `lean:replay:NormalityChecker.Phase58SaturationEndpoint`: `pass (5.698s)` (29 public theorems)
  - `papers:python:papers/candidate-p-quadratic-binary-digits-v6/independent_check.py`: `pass (0.769s)`
  - `papers:release`: `pass (1.370s)` (15 released manuscripts verified untouched)
  - `docs:portal`: `pass (14.670s)`
  - `python:unittest`: `pass (205.517s)`

## 2. Standalone Lean 4 Kernel Replays on Hail

| Module | Public Theorems | SHA-256 | Axioms | External Inputs | Standalone `leanchecker` |
| --- | ---: | --- | --- | --- | --- |
| `NormalityChecker/Phase58AllRadixQuadratic.lean` | `41` | `92a80f01a79b9ce91882fe4c2a63b69976e2d2508b4131efc71aafd7ff4f85aa` | `[propext, Classical.choice, Quot.sound]` | `0` (no `RidoutDyadic`) | `PASS` (exit 0) |
| `NormalityChecker/Phase58SaturationEndpoint.lean` | `29` | `e1bcfc18f89885b8106b4488f9479fc541165294e89f464032137f5c0628137d` | `[propext, Classical.choice, Quot.sound]` | `0` (no `SaturationEndpoint` hyp) | `PASS` (exit 0) |

## 3. Dual-Mode Exact Verifier Replays on Hail (`python3 -I -B` vs `python3 -I -B -O`)

All 11 Phase 58 verifier scripts exited `0` in both modes with empty stderr (`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`) and byte-identical LF stdout:

| Script | Hail Script SHA-256 (LF) | Hail Stdout SHA-256 (LF) | Stdout Bytes | Result |
| --- | --- | --- | ---: | --- |
| `scripts/phase58_w1_a1_ternary_sol.py` | `0090403680ed618c6155faac285fa8d0f6b3405ecf9269c225d05e08c7a2dd6f` | `460c7d05db4aa31a6c392bb420487b79ac9fadf51283e958b097760b7e12d86d` | 733 | `REPLAY_OK` |
| `scripts/phase58_w1_a2_pell_astra.py` | `d36572f997e06454b3ca5443e31c5880554ade56be4334652c88c3d7cb9f8508` | `1d2d2ba1e4e7883337e726efa45d2746e69eb3dc24ffc9000ee2ae671a636eda` | 1683 | `REPLAY_OK` |
| `scripts/phase58_w1_b1_log_sol.py` | `3286b7fe5043bb1b70aa9a174d9c7780a62896479102996335f21573f07b83d9` | `a7e87440429623a49a6daa57d76469aa8312409bb6bf9bee45172b983c752c41` | 676 | `REPLAY_OK` |
| `scripts/phase58_w1_b2_log_astra.py` | `5118eb16b5c3871a0c2c22ad754907ce160e219260366367e9c2e991637f6227` | `5d04afdb0fb34f50508b2cb555feb739636503059e09922085f70ca71eb5e57b` | 529 | `REPLAY_OK` |
| `scripts/phase58_w1_c_allradix_sol.py` | `2cfee7ae1904fe077c34343dc852fd08781c1daab0e2623117d03b96b4076c34` | `5059f1e8f1dd830b6ed263cf50d01d2c2d33e3d9408b12ebd94e7139d825bba7` | 407 | `REPLAY_OK` |
| `scripts/phase58_w1_d_euler_pi_astra.py` | `732049a4ecc64f7fac0bc651198efdd54f61b81810e7960f37b19c7caaddf9b8` | `af8a294d96658f4d82aa0bb6e57839438a069ef417f58c414e3e7df72a2148b0` | 1564 | `REPLAY_OK` |
| `scripts/phase58_w1_w_neon.py` | `3aa2f71b29805f9f6bc19a7face6dcedb4e375febf5f1d7112560ef747f712f0` | `a76d07d608e2a91e7da48f7c54bbbeecf9d204f076948ce107b59584d1472380` | 504 | `REPLAY_OK` |
| `scripts/phase58_w2_ex_log_b1b2_astra.py` | `7e499176374fd0fa4f74305cba24311ae070c04f6128f2e586652264ceada6e3` | `d4cdeff6c69c6cf581a5c32e2c9b439d5650d6eda0c52f22460b2fce6cbe6f31` | 822 | `REPLAY_OK` |
| `scripts/phase58_w2_ex_ternary_ac_sol.py` | `7c3abc66f29ee5a63fa5ceadac88edddf449e898304410acc0a6cfa0cc506b59` | `519b9cfaadf856f7ef59f855d7b54590aff11a695c1afad53265ca6e7750e784` | 696 | `REPLAY_OK` |
| `scripts/phase58_w2_ex_logpi_sameorigin_astra.py` | `698725563fff02849abec5afeda74ac35789185dccd4673bf65e8eb4b9c4338b` | `cfd4a6e618f06c824b05d773e50b1b1d3da54f732f9e403c25660a0146be8064` | 706 | `REPLAY_OK` |
| `papers/candidate-p-quadratic-binary-digits-v6/independent_check.py` | `55a0b6d4ebdf054ac3b43942ee7093ce2096e5b7cc0c3d8d0aed64429b3e840d` | `8fd15ce1b921e466ee09f33265fc15a1b81063b5225eb13f9f6db28672afa208` | 1134 | `REPLAY_OK` |

*(Note: Scripts whose local Windows notes recorded CRLF-normalized digests differ only in CRLF vs. LF line endings; the Hail Linux LF digests above are the canonical git blob digests on `530d2a864db055eeb0e6638b9ebf73c4c45c5ab2`.)*

## 4. Sealed Hail Search Jobs & Production Catalogue Replay

- **Active Phase 58 Hail workers:** **`0`** (`ACTIVE_P58_HAIL_JOBS=0`)
- **Immutable `0444` snapshots in `~/NormalityRuns/phase58/snapshots/`:**
  - `p58-log-family-cancel.sqlite` (90,112 bytes, dual-mode replay stdout SHA `1c30c7318e5c353a6338aa20239bfc391189344a11177ffd2af1234847ff255e`, 156 bytes — `HAIL_JOB_REPLAY_OK`)
  - `p58-ternary-pell.sqlite` (77,824 bytes, dual-mode replay stdout SHA `7c55576607b06d60ecec189276ad7a4645481ed56246976e129b13ca26eeb4b9`, 151 bytes — `HAIL_JOB_REPLAY_OK`)
  - `p58-allradix-audit.sqlite` (507,904 bytes, dual-mode replay stdout SHA `21fd20017350e40a8f485405417730049f09172ba0d7b10fa3a24e80783da389`, 154 bytes — `HAIL_JOB_REPLAY_OK`)
- **Production catalogue (`$HOME/NormalitySearch`):** untouched; `BC-09` card `0006725d52cd363921ae9b1493bab0995ec11c1a07750cd7f20d356b64c41537` independently replayed (`verified` / `exact_identity_verified`, compatibility mode).
- **Phase 57 snapshots:** untouched (`0444`).

## 5. Strict Repository Validators on Hail

- `python3 -B scripts/portal.py check --strict`: **`Portal verified: 697 registered results, 441 Markdown files, links, anchors, identifiers, topics and figures.`** (0 errors, 0 Phase 58 warnings)
- `python3 -B scripts/occurrence_benchmarks.py check`: **`28 rows verified`** (permanent statuses in `BC-01`–`BC-50` and `BF-01`–`BF-27` untouched)
- `python3 -B scripts/phase29_constraint_synthesis.py`: **`TOTAL [exact] assertions: 17423 (0 floats, 0 failures, elapsed 565 ms)`** (`271/271` barriers)
- `python3 -B scripts/phase38_validate_inventory.py`: **`OK: coverage 697/697, graph schema (694 nodes, 632 edges)`**
- `python3 -B papers/check_release.py`: **`Verified source companions and SHA-256 for 15 manuscripts.`** (`manifest.toml`, `SHA256SUMS`, `v1`–`v5`, and `candidate-r-farey-multipliers-v1` untouched)
- `python3 -B -m unittest discover -s scripts -p test_site.py -v`: **`Ran 78 tests in 39.084s — OK (skipped=1)`** (0 private host/path/DB leaks)
- `FINAL_PORCELAIN=0`
