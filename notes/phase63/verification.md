# Phase 63 Verification Receipt

**Branch:** `research/phase-63-classical-digit-distribution`  
**Base commit (Phase 62 receipt):** `03e83e6d96c58511c3ecadd76b2fac546b3adad3` (tree `5a22d834924d00ba999897e4fe36b18c072043f6`, ancestry of Phase 62 math commit `063adf6c1a58aeb3a56ecfaf7587659876b9ebe2` verified)  
**Immutable Phase 63 math commit (`MATH_SHA`):** `3ef63df1c2e714008f691ea68b018ff0b98fb826`  
**Immutable Phase 63 math tree (`MATH_TREE`):** `9b56253563227ea99873ab6725146b548e915a42`  
**Main branch (untouched):** local `9a22456fdad3d39dd9ec19500dc11494a24fa9d7` / `origin/main` `3a5340bcc04018353848c9b7a4bef005eb28b91f`  
**Lean toolchain on Hail:** `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`  
**Disclosure:** Cross-provider AI review is an internal verification discipline and is **not** independent human peer review.

---

## 1. Full Hail Release Gate (`3ef63df1c2e714008f691ea68b018ff0b98fb826`)

- **Command:** `VERIFY_JOBS=6 bash scripts/verify.sh` on Hail (`~/phase38-full-gate`, clean checkout of `3ef63df1c2e714008f691ea68b018ff0b98fb826`, `INITIAL_PORCELAIN=0`, `FINAL_PORCELAIN=0`)
- **Result:** **`382 / 382 PASS`** (`0` failures; `+2` over Phase 62's `380 / 380 PASS` from the two new Phase 63 Lean 4 modules)
  - `lean:build`: PASS (`2.958s`; `lake build` completed all `9,224` Lake jobs with zero errors and zero warnings on the Phase 63 modules)
  - `lean:audit`: PASS (`6.172s`; standalone `lake env lean Audit.lean` exited `0`, `0` stderr bytes, `8,997` stdout lines, `PHASE63_BAD_AXIOMS=0` across all `81` new Phase 63 public source declarations)
  - `lean:theorem-index`: PASS (`6.019s`; `readme_theorems.lean` verified **`3,859`** named public theorems and lemmas, `+55` over Phase 62's `3,804`)
  - `lean:replay:NormalityChecker.Phase63DoublingWindowDiscrepancy`: PASS (`5.993s`)
  - `lean:replay:NormalityChecker.Phase63QuadraticOvershoot`: PASS (`7.587s`)
  - `docs:portal`: PASS (`13.883s`; standalone `portal.py check --strict` verified **`726`** registered results, **`448`** Markdown files, links, anchors, identifiers, topics, and figures)
  - `docs:barriers`: PASS (`0.850s`; standalone `phase29_constraint_synthesis.py` verified **`295`** barriers across `5` categories and `18,604` exact assertions, `0` floats, `0` failures)
  - `docs:inventory`: PASS (`0.389s`; standalone `phase38_validate_inventory.py` verified **`726/726`** manifest coverage, `718` graph nodes, `632` edges)
  - `occurrence_benchmarks.py check`: PASS (`28` rows verified, zero status mutations in `BC-01`–`BC-50`, `BF-01`–`BF-27`, or `OB-*`)
  - `papers:release`: PASS (`1.182s`; standalone `papers/check_release.py` verified source companions and SHA-256 for all `15` manuscripts untouched)
  - `python:unittest`: PASS (`183.953s`; standalone `PYTHONPATH=scripts python3 -m unittest scripts/test_site.py` ran `78` tests OK, `1` skipped)

---

## 2. Standalone Lean 4 Kernel Checks & Cross-Provider Audits

| Module | Public Source Decls (Theorems) | Standalone `leanchecker` | Axioms | Cross-Provider Read-Only Hail Audit |
|---|---:|---|---|---|
| `NormalityChecker/Phase63QuadraticOvershoot.lean` | `27` (`14`) | exit `0` (`7.587s` in `verify.sh`) | `[propext, Classical.choice, Quot.sound]` (`deep`: none) | `R3-Lean-QuadraticOvershoot-Neon` — **Accept** (`0C/0M/0` blocking) |
| `NormalityChecker/Phase63DoublingWindowDiscrepancy.lean` | `54` (`41`; `66` total constants) | exit `0` (`5.993s` in `verify.sh`) | `[propext, Classical.choice, Quot.sound]` | `R3-Lean-DoublingWindow-Neon` — **Accept** (`0C/0M/0` blocking) |

- Zero forbidden tokens (`sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern`, `partial`) across both modules; zero external inputs.
- Source SHA-256 parity verified:
  - `NormalityChecker/Phase63QuadraticOvershoot.lean`: `708ac9a49277478c34a623a11ee5e935a24e6e47a17576f0f29cb2e52d605b00` (`87,787` B, `1,826` LF, `0` CR)
  - `NormalityChecker/Phase63DoublingWindowDiscrepancy.lean`: `4e4e0200f9293450ff88abfa7fa6b812a2169531bf3b76fa2e3ce2058a3bbae3` (`75,890` B, `1,560` LF, `0` CR)

---

## 3. Dual-Mode Exact Python Verifier Replays on Hail (`-I -B` vs. `-I -B -O`)

All **15 / 15** standalone Phase 63 Python verification scripts exited `0`, emitted empty stderr (`0` bytes), and produced byte-identical stdout across `python3 -I -B` and `python3 -I -B -O`:

| Script | Stdout Bytes | Stdout SHA-256 (Linux LF) | Cross-Provider Audit Verdict |
|---|---:|---|---|
| `scripts/phase63_w1_a1_quad_transport_sol.py` | 550 | `33e8933edfb4f8832987f5bc9be546ce78635d071cf446abd0527e30b6249285` | `R1-A1` Grok: **Accept** (`0C/0M/0m`) |
| `scripts/phase63_w1_a2_quad_dyadic_astra.py` | 711 | `8c2cc70c08f738695a9536525563e9ef15d35de7f3e8c894afcf4fd90445631d` | `R1-A2` Grok: **Accept w/ minor fixes** (closed) |
| `scripts/phase63_w1_b1_ln2_heads_sol.py` | 2,771 | `2cb102a8868412c3fb842d70e5e02a311072d0940b9f4aaa1d358b3b0791a2bb` | `R1-B1` Grok: **Accept** (`0C/0M/0m`) |
| `scripts/phase63_w1_b2_ln2_countermodels_astra.py` | 892 | `999f52a19a80b05f566c41091d2c11ded8f3471f17b4760382f153d8a4582d24` | `R1-B2` Grok: **Accept** (`0C/0M/0m`) |
| `scripts/phase63_w1_c1_phi_ternary_sol.py` | 590 | `6bb419c4e795af4f07525b889918f7d150ff07c56df9cd381460955ebc94ce31` | `R1-C1` Grok: **Accept w/ minor fixes** (closed) |
| `scripts/phase63_w1_c2_sqrt2_ternary_astra.py` | 407 | `076a16fa8a681c1f99fab06f164274b2f46a0a66d8b428dd9d97e6f5b5fcb60a` | `R1-C2` Neon: **Accept** (`0C/0M/1m`, closed) |
| `scripts/phase63_w1_d_pi_residue_sol.py` | 678 | `b74e35220023a1ab6578af627b4f8f17c7f5aa21087358537868963cc0b3a9bf` | `R1-D` Grok: **Accept w/ minor fixes** (closed) |
| `scripts/phase63_w1_e_euler_carry_astra.py` | 999 | `fff3373158dbae54fb6b20034a63d6e7dbf013b2d72f4504ab740cd6a68b22e4` | `R1-E` Neon: **Accept w/ minor fixes** (closed) |
| `scripts/phase63_w1_f_multibase_rate_astra.py` | 250 | `70b1d8dec62d68ed66e4a4688d81c4e98ed7d620356af9fc3ed478644ad74f0e` | `R1-F` Neon: **Accept w/ minor fixes** (closed) |
| `scripts/phase63_w1_g_doubling_window_sol.py` | 329 | `cd5e45bdebe9342ad8a21f74b86b859d178ad4aebd1eac2aecdf4aa0c1e0f4b2` | `R1-G` Grok: **Accept** (`0C/0M/0m/0N`) |
| `scripts/phase63_w1_w_wildcard_neon.py` | 469 | `da62c58a7e020fe7903261f6f0a94e3f70d4ea9a48c21193400ee202d31825a4` | `R1-W-Recheck` Astra: **Accept w/ minor fixes** (closed) |
| `scripts/phase63_w2_ex_euler_eg_sol.py` | 333 | `bc0a3dc64ccbaa03570a25240d5d743d58b47e38926c378cd69b9eb405d1cad0` | `R2-Ex-EulerEG` Neon: **Accept w/ minor fixes** (closed) |
| `scripts/phase63_w2_ex_ln2_pi_bd_sol.py` | 886 | `33b9fd77fdc4df8421f8e94643e00e1bc28c56bd4882d331583bb791025d895e` | `R2-Ex-Ln2Pi-BD` Grok: **Accept** (`0C/0M/0m`) |
| `scripts/phase63_w2_ex_multibase_fw_neon.py` | 435 | `6161706a2f6ec97ad9b14aae2ffb66229396ee48d373b97e925f8f60f9d38432` | `R2-Ex-FW-Recheck` Astra: **Accept w/ minor fixes** (closed) |
| `scripts/phase63_w2_ex_quad_ternary_ac_astra.py` | 640 | `5348712a71347b2417066db1196dc740e2f7846ff10bd6e9d158eead603a464c` | `R2-Ex-QuadTernary-AC` Neon: **Accept w/ minor fixes** (closed) |

---

## 4. Sealed Phase 63 Hail Search Packets, Seals & Liveness

- **Audit:** `R1-H-HailEngine-Neon` — **Accept with minor fixes** (`0C/0M/2m/4N`; prose clarifications applied to `notes/phase63/search-runs.md`, sealed snapshots and `scripts/phase63_hail_worker.py` untouched).
- **Phase 63 snapshots sealed read-only (`0444`):** `P63_SNAPSHOT_FILES=9/9` under `$HOME/NormalityRuns/phase63/snapshots/` (covering `p63-quad-dyadic`, `p63-ln2-moments`, `p63-pi-minorant`, `p63-euler-k5` plus manifest/receipts; `63/63` SHA-256 digests matched, `22/22` negative fixtures rejected, catalogue cards `BC-08`/`BC-09` replayed with `compatible=true`).
- **Prior seals intact (`0444`):** `P62_SEALS=9`, `P61_SEALS=4` (`13/13` untouched).
- **Live Hail search workers at close:** **`LIVE_SEARCH_WORKERS=0`**.
- **Hail working tree:** `HEAD_SHA=3ef63df1c2e714008f691ea68b018ff0b98fb826`, `HEAD_TREE=9b56253563227ea99873ab6725146b548e915a42`, `FINAL_PORCELAIN=0`; all temporary bundles, tarballs, and logs removed from `/tmp`.
