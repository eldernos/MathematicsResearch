# Phase 40 Verification Receipt

**Branch:** `research/phase-40-joint-arithmetic-frontiers` (branched from Phase 39 final receipt `0ee96deb4ec0144598f97030cd741b937313a6bc`; `main` and all `manuscripts-v2.0.0` release archives untouched).
**Full-gate verified commit:** `886114e2a7e81e2aff5f2e42d4703f84b8abc307`
**Full-gate verified tree:** `edf170e7e0f47a659d32be40d806671625bb83fd`
**Build & verification host:** Remote Linux build server `Hail` (`ssh hail`, Lean `4.36.0`, Python `3.14.4`; WSL was never used).
**Full Hail gate log:** `~/phase40_gate_886114e.log` on `Hail` (`2026-12-02T19:26:44Z` – `2026-12-02T20:03:29Z`).

**Epistemic notice.** Evidence labels (`Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`) remain strictly separated. Finite computations establish finite cases only and never prove asymptotic normality or nonnormality. **Cross-provider AI review is not independent human peer review.** Zero benchmark status fields changed in the permanent 50-constant roster (`BC-01`–`BC-50`) or 27-family roster (`BF-01`–`BF-27`).

---

## 1. Full Unbroken Hail Gate (`886114e2a7e81e2aff5f2e42d4703f84b8abc307`)

Executed in a clean detached checkout (`git checkout --detach 886114e2a7e81e2aff5f2e42d4703f84b8abc307`, preserving `.lake` only) with `set -euo pipefail`, exiting **`0`** (`ALL_8_STAGES_PASSED=YES`):

| Stage | Command | Result |
|---|---|---|
| 1. Master repository gate | `bash scripts/verify.sh` | **PASS** — `Ran 347 tests in 17.297s OK`; `Build completed successfully (8866 jobs)`; `Audit.lean` (`Auditing 3418 public theorem declarations`, standard axioms `[propext, Classical.choice, Quot.sound]` only, zero `sorry`/`admit`); full-repository `leanchecker` replay; strict `readme_theorems.lean` (**2,779 named public theorems and lemmas**); `portal.py check --strict` (**424 registered results**, 300 Markdown files); strict site build (`35 files`). |
| 2. Strict idempotence | `NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean` + `figures/build.py --check` + `site.py tools-doc --check` + `portal.py build` + `portal.py check --strict` + `git diff --exit-code` | **PASS** — `IDEMPOTENCE: CLEAN (git diff --exit-code == 0)`. |
| 3. All Phase 40 Python verifiers | `for s in scripts/phase40_*.py; do python3 -B "$s"; done` | **PASS — 12/12 scripts exited `0`** (all exact integer/`Fraction` certificates, zero floats in proof paths; listed individually in §2 below). |
| 4. Barrier atlas & synthesis | `python3 -B scripts/phase29_constraint_synthesis.py` | **PASS** — **117/117 barrier records** (`BA-01`–`BA-117`), **10,767/10,767 `[exact]` assertions**, 0 floats, 0 failures (`414 ms`). |
| 5. Inventory & graph validator | `python3 -B scripts/phase38_validate_inventory.py` | **PASS** — `coverage 424/424`, `375 nodes, 486 edges`, `117/117 barriers`, `45/45 expansions`, identifier existence, composition, and negative-reachability checks all pass. |
| 6. Inherited regressions & unit tests | 5 inherited proof-dependent scripts + `python3 -B -m unittest discover -s scripts -p "test_*.py"` | **PASS** — all 5 inherited proof-dependent scripts exited `0`; **347/347 unit tests OK** (`15.463s`), including all **87 synthesis tests** in `scripts/test_representation_synthesis.py` (31 new Phase 40 tests + 56 inherited). |
| 7. Release & archive integrity | `python3 -B papers/check_release.py --require-all --verify-history --verify-pins` | **PASS** — `Verified source companions and SHA-256 for 15 manuscripts.` (`manuscripts-v2.0.0` untouched). |
| 8. Strict site build | `python3 -B scripts/site.py build --strict` | **PASS** — `Wrote 35 files to /home/eldernos/phase38-full-gate/site`. |

---

## 2. Exact List of Scripts Rerun vs Not Rerun

### 2.1 Phase 40 Exact Verifiers Rerun in Full Gate (12/12 PASS, exit `0`)

| # | Script | Wall time (Hail) | Role |
|---|---|---:|---|
| 1 | `scripts/phase40_critical_squarefree_astra.py` | 2s | `W1-A-Astra` (`D⁺ ≤ 0.998693979`, `W = 746,060`, `1 0^g 1` `g < 20,000`) |
| 2 | `scripts/phase40_critical_squarefree_sonnet.py` | 28s | `W1-A-Sonnet` (carry-dual LP, Dither Barrier, recovery sandwich, concavity ceiling) |
| 3 | `scripts/phase40_cross_track_exploitation_astra.py` | 5s | `W3-Exploitation-Astra` (`M_N ≤ 384 N^(3/2)`, `D⁺ ≤ 0.998422979`, `W = 297,500`, base-8 barrier, `7^a`/`5^a` Euler derivatives) |
| 4 | `scripts/phase40_cyclotomic_classical_sol.py` | 198s | `W1-KLM-Sol` (arbitrary finite-prime cyclotomic laws, Stoneham deg 129, `4/11 + 285/10^32`, cap-two `T/4`, repaired Adegoke `π²` `< 2^{-60}`) |
| 5 | `scripts/phase40_euler_modular_astra.py` | 1s | `W1-J-Astra` (`D(E³)(1/2)/d`, `θ₃(1/b)²/8`, all-radix `E_b²`, `Δ` barrier) |
| 6 | `scripts/phase40_euler_modular_sonnet.py` | 2s | `W1-J-Sonnet` (`E_2²` barrier anatomy, Serre-list `r ∈ {2,4,6,8,10,14,26}`, CM thresholds, `η(12τ)²`) |
| 7 | `scripts/phase40_joint_log_rays_astra.py` | 1s | `W1-EF-Astra` (4-node `< 5/32` & `< 3/4`, weighted ray pole test & `b=16, u=p=3`, complete consecutive `CR-07` & native ternary blocks) |
| 8 | `scripts/phase40_joint_log_rays_sonnet.py` | 47s | `W1-EF-Sonnet` (multicutoff Pareto, zero-depth `1/2` barrier, Zsigmondy radix-2/3, 2-adic window theorem, `CC-01` `K ≥ 58`) |
| 9 | `scripts/phase40_ordinary_lambert_sol.py` | 2s | `W1-B-Sol` (`E(4)/E(8)/E(16)` ceilings, `E(4)` carry floor, packed-residue entropy, stationary witnesses) |
| 10 | `scripts/phase40_packets_information_sonnet.py` | 8s | `W1-GH-Sonnet` (defect calculus, cyclotomic Teichmüller resets, `(T_1, T_2)`, Hall direction obstruction, classical-tail barriers) |
| 11 | `scripts/phase40_packets_partitions_astra.py` | 14s | `W1-GI-Astra` (`M_N ≤ 16 N²` positive dyadic partitions, binomial `√2` resets, square-index Lambert `Dim_FS = 0`, CRT height 13) |
| 12 | `scripts/phase40_signed_lambert_astra.py` | 1s | `W1-C-Astra` (base-16 `E₊(8)` asymmetric `33/16` vs `2.026393745`, TV ≥ `0.009026563`, symmetric-cone impossibility, binary ceilings) |

### 2.2 Inherited Proof-Dependent Scripts & Validators Rerun in Full Gate (all PASS, exit `0`)

- `scripts/phase29_constraint_synthesis.py` (`0.414s`, 117/117 barriers, 10,767 exact assertions)
- `scripts/phase38_validate_inventory.py` (424/424 registry coverage, 375 graph nodes, 486 edges, 117/117 barriers, 45/45 expansions)
- `scripts/phase38_classical_scan_sonnet.py` (`2s`, 183/183 checks, 50/50 benchmark roster integrity)
- `scripts/phase39_lambert_exploitation_sol.py` (`52s`, exact base-32 / discrepancy / binary regression)
- `scripts/phase39_signed_lambert_sol.py` (`14s`, exact `k = 16` signed descent regression)
- `scripts/phase39_moment_logs_sol.py` (`1s`, exact 5-term `1/6` comparator regression)
- `scripts/phase39_partitions_states_sol.py` (`1s`, exact `GF-221` / `GF-220` regression)
- All `scripts/test_*.py` unit test suites (`347/347 OK`, `15.463s`, including `scripts/test_representation_synthesis.py` with 87 synthesis tests)
- Additionally, during Phase 40 Stage 0 audits (`S0-Audit-Sol` and `S0-Audit-Sonnet`), all remaining Phase 39 scripts (`phase39_entropy_rank_sonnet.py`, `phase39_frontier_escape_sonnet.py`, `phase39_critical_squarefree_sol.py`, `phase39_squarefree_closure_sonnet.py`, `phase39_ordinary_lambert_sol.py`, `phase39_ordinary_stationary_sonnet.py`, `phase39_classical_general_sol.py`, `phase39_s0_audit_sol.py`) were replayed under `python -B` with zero failures.

### 2.3 Inherited Scripts Not Rerun in the Phase 40 Full Gate

- Earlier standalone Phase 15–37 and remaining Phase 38/39 scripts not listed in §2.2 were not rerun in the Phase 40 full gate (their outputs remain pinned by their respective phase verification receipts and unchanged source blobs).

---

## 3. GitHub Actions CI Correspondence

| Commit SHA | Workflow | Run ID | Outcome & Scope |
|---|---|---|---|
| `886114e2a7e81e2aff5f2e42d4703f84b8abc307` | `Lean verification` | `46951829918` | **`success`** (ran directly on the full-gate verified commit `886114e2a7e81e2aff5f2e42d4703f84b8abc307`; URL: `https://github.com/eldernos/MathematicsResearch/actions/runs/46951829918`) |
| `267240b4f4b03a43a593d721ac57bc272ed073cb` | `Manuscript verification` | `46951015722` | **`success`** (ran on the latest commit touching `papers/CANDIDATES.md`; diff `267240b..886114e` touches zero files under `papers/`, so GitHub path filters did not re-trigger `Manuscript verification` on `886114e`; URL: `https://github.com/eldernos/MathematicsResearch/actions/runs/46951015722`) |

*(For completeness: intermediate commits `267240b` and `9921a41` preceded the Hail Lean theorem-index refresh commit `886114e`, so their superseded `Lean verification` runs `46951015767` and `46951750055` failed solely on the pre-refresh index/portal state resolved in `886114e`.)*

This receipt commit adds ONLY `notes/phase40/verification.md` atop the verified commit `886114e2a7e81e2aff5f2e42d4703f84b8abc307`.
