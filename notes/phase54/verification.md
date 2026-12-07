# Phase 54 Verification Receipt

- **Branch:** `research/phase-54-arithmetic-certificate-search`
- **Verified mathematical commit:** `963f0f3592bd89d76ec3077549c71da071d96572`
- **Verified tree SHA:** `b88848bc56dd059f4a014a296d26f09ed021c05f`
- **Base receipt commit:** `7e0812e972c416fdc47b9e98d7b6292c8d66d113` (`origin/research/phase-53-classical-radix-synthesis`)
- **Base verified math commit:** `32ce9883496669e1594c01d1efb2aee69c071e50` (tree `c8e8e0c509e70a22217336390cee2017b5e040b7`)
- **Main branch (untouched):** `9a22456fdad3d39dd9ec19500dc11494a24fa9d7`
- **Verification host:** Hail Linux server (`Linux Hail 7.0.0-43-generic x86_64`, Python `3.14.4`, Lean `4.36.0`, checkout `~/phase38-full-gate`, not WSL), clean working tree (`PORCELAIN=0`, `FINAL_PORCELAIN=0`)
- **Gate window (UTC):** `2026-12-07T04:53:15Z` → `2026-12-07T05:28:38Z` (`35m 28s` total wall time)

## 1. Full Hail Release Gate Summary

| Check | Command | Outcome | Elapsed |
| --- | --- | --- | ---: |
| Full repository verification suite | `VERIFY_JOBS=6 bash scripts/verify.sh` | **PASS** (`360/360` checks PASS, `0` FAIL: `lean:build` 3.5s, `lean:audit` 7.4s, `lean:theorem-index` 6.6s against `3,468` named public theorems/lemmas, all `lean:replay:*` including `NormalityChecker.Phase54ArithmeticCertificates` 669.0s, `docs:portal` 14.8s, `docs:site` 2.7s, `docs:barriers` 0.9s, `docs:inventory` 0.4s, `python:unittest` 213.7s, `papers:release` 1.5s, all candidate checks including `candidate-p-quadratic-binary-digits-v2/independent_check.py` 6.4s) | 1,157 s |
| Standalone Lean kernel replay | `lake env leanchecker NormalityChecker.Phase54ArithmeticCertificates` | **PASS** (exit `0`; file SHA-256 `7707e99747292995e99de6cdcf639498b1ac55276f2d2dfe9e32061641fd369b`; all 15 public declarations — 13 theorems + 2 definitions — depend only on `propext`, `Classical.choice`, `Quot.sound`) | 595 s |
| Hail `Q` calibration replay (dual-mode) | `python3 -I -B` & `-I -B -O scripts/phase54_hail_q_diagnostics.py .` | **PASS** (exit `0`, empty stderr, byte-identical LF stdout SHA-256 `62deb1a9061b8450112e45fbf2ffbe5776c86cc23e3c7aca2d7499e586d5a1d9`) | 9 s |
| Hail `Q` Jensen `11631/10000` replay | `python3 -I -B scripts/phase54_hail_q_jensen_worker.py replay . notes/phase54/manifests/q-jensen-11631_10000.json` | **PASS** (exit `0`) | 6 s |
| Hail `Q` compact `283/2000` replay | `python3 -I -B scripts/phase54_hail_q_jensen_worker.py replay . notes/phase54/manifests/q-jensen-compact-283_2000.json` | **PASS** (exit `0`) | 1 s |
| Hail Euler 109-stage replay | `python3 -I -B scripts/phase54_hail_euler_worker.py replay . notes/phase54/manifests/euler-moving-mod-batch.json notes/phase54/manifests/euler-hail-wave2.json` | **PASS** (exit `0`, all 109 stages verified including `(31, −9)` closure) | 124 s |
| Engine `paired-log` CLI replay | `python3 -B scripts/arithmetic_research_engine.py paired-log replay notes/phase54/manifests/paired-log-wave2.json notes/phase54/manifests/paired-log-results.json` | **PASS** (exit `0`, 6/6 decisions verified) | 1 s |
| Phase 54 `paired-log` unit suite | `python3 -B -m unittest discover -s scripts -p test_phase54_engine_paired_log.py -v` | **PASS** (`6/6` tests OK in 1.944 s) | 2 s |
| Engine core regression suite | `python3 -B -m unittest discover -s scripts -p test_arithmetic_engine.py -v` | **PASS** (`18/18` tests OK in 3.664 s; full `python:unittest` 213.7 s inside `verify.sh`) | 4 s |
| Strict portal validation | `python3 scripts/portal.py check --strict` | **PASS** (`673` registered results, `425` Markdown files, links, anchors, identifiers, topics and figures) | 12 s |
| Occurrence benchmarks validation | `python3 scripts/occurrence_benchmarks.py check` | **PASS** (`28` rows verified; `status_as_of = "Phase 54"`) | 0 s |
| Barrier atlas & synthesis | `python3 scripts/phase29_constraint_synthesis.py` | **PASS** (`251` barriers across 5 categories, 16,486 exact assertions, 0 floats, 0 failures) | 1 s |
| Phase 38 inventory & graph | `python3 scripts/phase38_validate_inventory.py` | **PASS** (`673/673` coverage, `674` nodes, `632` edges, `251/251` barriers) | 0 s |
| Manuscript release integrity | `python3 papers/check_release.py` | **PASS** (`15` registered manuscripts verified; `v1` drafts, `papers/manifest.toml`, `papers/SHA256SUMS` untouched) | 1 s |

## 2. Hail Linux Dual-Mode Exact Replay Receipts (All 9 Phase 54 Math Scripts)

Every Phase 54 computational verifier (plus Candidate P v2's `independent_check.py`) ran on Hail under both `python3 -I -B` and `python3 -I -B -O` on commit `963f0f3592bd89d76ec3077549c71da071d96572` with exit code `0`, empty stderr, and byte-identical LF stdout:

| Script | Script SHA-256 (Hail LF) | Stdout SHA-256 (Hail LF) | Elapsed (both modes) |
| --- | --- | --- | ---: |
| `scripts/phase54_w1_q_sol.py` | `8426bb69a2fb483481a89ba6c534ce6fb09b73c01744a5a074265e279a274c9c` | `d5ffa695da884127c3e970ef35c24ffa91d488bcd7b89a5a65498c36ddb1de65` | 17 s |
| `scripts/phase54_w1_e_astra.py` | `4b562bde7a5e6fccd4526834d9ff96b962aac95c5dcd397e9f46eb709887f8ee` | `785fcc1f91821042915d923a1363a23ded5b93003c69ac8766f611ce695f8131` | 21 s |
| `scripts/phase54_w1_pi_astra.py` | `cacc511178e5cc6f1f463ec6b112b93e132203e7deca872f33834ba90887751f` | `3dc82237a83743d45b478cf758c3d48195dc6446dba6b4bc3b923ff1bbd6179b` | 2 s |
| `scripts/phase54_w1_log_opus.py` | `69dd8c38238b664f7c9a135bd8af024af6c424900c11ae503ff5b5579ab45507` | `40024806b7c5f39e90125c623f77b555d034cccfdf8e639f6a872c47ee8c8c3f` | 3 s |
| `scripts/phase54_w1_w_neon.py` | `50c1ff784c233feea2a06c7fb3688d07e64aa2713b5ee5e439296839f766759c` | `e2dc7b6b01b95ed2143c12335ec3b902ec751b52c3942c3bd11481012fe68306` | 2 s |
| `scripts/phase54_w2_ex_q_astra.py` | `d7648ac5598dfaef82cb72d28167a75b45aceb244c049b8e47f236560751ed35` | `a90243cc119769752fe704a0f29427fa2e333307bdc45e1a57b39b010660a3ea` | 41 s |
| `scripts/phase54_w2_ex_e_sol.py` | `c2e58fb83424f97bb212a37d26d97c03a3b701b8c680de534ddf91822130be6f` | `eac65e3ec2bce4cba901e96b514e666ef964a3d73159ab0aee03538784940919` | 90 s |
| `scripts/phase54_w2_ex_log_opus.py` | `ad0faf7227bf35251286850f574659c4b91ea4725281ea9ef69ce60a35412ace` | `6a0d467484464a35bc73f69a7e8a1d28c8d9366fb17c3d05eddd15bd637f726a` | 25 s |
| `papers/candidate-p-quadratic-binary-digits-v2/independent_check.py` | `fabf0cc5d8f5a76fca6a8894ee2b80cc68e7b7dc805b98fc174fc7536fb10931` | `a89956e901eef8e95a45ed4b9d894bd741c726c5a635a46538acd73107ea01dc` | 8 s |

## 3. Durable Hail Search Runs & Versioned Internal Drafts

- **All 8 Hail search batches completed & sealed (`notes/phase54/search-runs.md`):** `P54-Q-Calib`, `P54-Log-Legendre-Pilot` (8/8), `P54-Q-Sector-Opt` (68/68), `P54-Q-Jensen-Opt` (11/11, final sealed snapshot `/home/eldernos/NormalityRuns/phase54/snapshots/q-jensen-opt-final-11of11.sqlite` verified intact at gate close with SHA-256 `366ee45aee4a3f6c3d3dc693bee34989c125fd512e965362b9174a18af57d3d8`), `P54-Q-Jensen-Refine` (5/5 certifying $\beta_2 > 11631/10000$), `P54-Q-Jensen-Compact` (3/3), `P54-E-MovingMod` (109/109 independently closing `(31, −9)`), and `P54-Paired-Log` (6/6 via `paired-log` CLI). Active background Hail search processes at gate close: `0`.
- **Versioned standalone internal drafts (compiled on Hail with zero LaTeX errors, undefined references, or overfull boxes):** `papers/candidate-q-additive-bases-v2/paper.pdf` (6 pp.) and `papers/candidate-p-quadratic-binary-digits-v2/paper.pdf` (22 pp.), leaving `v1` drafts, `papers/manifest.toml`, and `papers/SHA256SUMS` untouched.

## 4. Cross-Provider Review & Benchmark Hygiene Summary

- Every Wave I lane (`W1-Q`, `W1-E`, `W1-Pi`, `W1-Log`, `W1-W`, `W1-Hail`), every Wave II exchange and Hail run (`W2-Ex-Q-Conv`, `W2-Ex-E-Recip`, `W2-Ex-Log`, `W2-Hail-Sol`), and the Wave III Lean 4 module (`NormalityChecker/Phase54ArithmeticCertificates.lean`) passed independent cross-provider adversarial audit (`r1-q-review-opus.md`, `r1-e-review-opus.md`, `r1-pi-review-opus.md`, `r1-log-review-astra.md`, `r1-w-review-sol.md`, `r1-hail-review-sonnet.md`, `r2-ex-q-review-neon.md`, `r2-ex-e-review-neon.md`, `r2-ex-log-review-astra.md`, `r2-hail-review-neon.md`, `r3-lean-review-neon.md`), with all Critical, Major, and Minor findings repaired prior to commit `963f0f3592bd89d76ec3077549c71da071d96572`.
- **Cross-provider AI review is not independent human peer review.**
- Zero permanent benchmark statuses in `docs/benchmarks/classical-constants.toml` (`BC-01`–`BC-50`) or `docs/benchmarks/arithmetic-families.toml` (`BF-01`–`BF-27`) were altered.
