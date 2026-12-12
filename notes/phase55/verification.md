# Phase 55 Verification Receipt

- **Phase branch:** `research/phase-55-classical-recurrence-and-discrepancy`
- **Verified research commit SHA:** `6feb54b15bc84bd15a0b4faca36d0ae255abe6eb`
- **Verified research tree SHA:** `55f533c64cd5e9c3b0dc9d0a72fb25b12782eb3f`
- **Phase 54 base receipt commit:** `9407400e45ae9e3b33778b608d69cd4a0f5775ef` (`origin/research/phase-54-arithmetic-certificate-search`)
- **Phase 54 base math commit:** `963f0f3592bd89d76ec3077549c71da071d96572` (tree `b88848bc56dd059f4a014a296d26f09ed021c05f`)
- **`main` branch (untouched):** `9a22456fdad3d39dd9ec19500dc11494a24fa9d7`
- **Verification host:** Hail (`~/phase38-full-gate`, Linux x86-64, branch `phase55-final`, clean checkout `FINAL_PORCELAIN=0`)
- **Verification date (UTC):** `2026-12-07`

---

## 1. Full Repository Gate (`scripts/verify.sh`)

- Command: `VERIFY_JOBS=6 bash scripts/verify.sh`
- Result: **PASS (`362/362` executed checks, `0` failures, `Fallback: no`)**
- Wall time: `1,043 s`
- Key Phase 55 checks inside `verify.sh`:
  - `lean:build`: PASS (`3.204 s`, zero warnings)
  - `lean:audit`: PASS (`6.137 s`, standard axioms `propext`, `Classical.choice`, `Quot.sound` only; zero `sorryAx`, zero `ofReduceBool`)
  - `lean:theorem-index`: PASS (`6.028 s`, `3,490` named public theorems and lemmas)
  - `lean:replay:NormalityChecker.Phase55ClassicalRecurrence`: PASS (`207.770 s`)
  - `docs:barriers`: PASS (`0.876 s`, `256` barrier records)
  - `docs:inventory`: PASS (`0.356 s`, `679/679` coverage)
  - `docs:portal`: PASS (`14.145 s`, `679` registered results, `430` Markdown files)
  - `docs:site`: PASS (`2.601 s`, zero private path/host leaks)
  - `papers:release`: PASS (`1.379 s`, `15` manuscripts verified)
  - `papers:python:papers/candidate-p-quadratic-binary-digits-v3/independent_check.py`: PASS (`0.129 s`)
  - `python:unittest`: PASS (`202.274 s`)

## 2. Standalone Lean 4 Kernel Verification

- Module: [`NormalityChecker/Phase55ClassicalRecurrence.lean`](../../NormalityChecker/Phase55ClassicalRecurrence.lean) (`22` public theorems, `11` public defs/structs, SHA-256 `c00b12cccb4699d5e794bd2ca383acc86d367eb7d0a69201c6fa5900c3dc4259`)
- Command: `lake env leanchecker NormalityChecker.Phase55ClassicalRecurrence`
- Result: **PASS** (exit `0`, wall time `143 s`)
- Cross-provider read-only Hail audit: [`notes/phase55/r3-lean-review-grok.md`](r3-lean-review-grok.md) (`Accept`, 0 findings; cross-provider AI review is not independent human peer review)

## 3. Dual-Mode Zero-Float Python Replays (`python3 -I -B` vs `python3 -I -B -O`)

Every verifier exited `0` with empty `stderr` and byte-identical LF `stdout` across both isolated modes on Hail:

| Verifier Script / Replay Target | Script / Worker SHA-256 | Manifest SHA-256 | Linux LF `stdout` SHA-256 | Bytes | Wall (2 modes) |
| --- | --- | --- | --- | ---: | ---: |
| `scripts/phase55_w1_e_sol.py` | `e562dfa2c2476dde6c81ec1f8a5df4c9cd5543a021f6a2cfd20cebef108ca99c` | — | `4eb8b2d9f8061f459894dd86b3b5856e2e059b3944f485d4099f0351397fb2e5` | 470 | 34.11 s |
| `scripts/phase55_w1_pi_astra.py` | `2269b5e381d8e1c24b690594f12e26fd5bef042f3ff1a51ffe2254ce0cda6771` | — | `cba60b97458b0fe8695b1e78d57b68ab63297bea1cad030effe28be339fc4147` | 460 | 15.99 s |
| `scripts/phase55_w1_log_num_sol.py` | `d5649fb027f131c8bab78189bd74f44084bccdcf2338743f697656fb1305841e` | — | `9903ffa83a2757a2c7800690e1fae5540341f536ef6a6b461b1b8b99f7cad501` | 808 | 21.23 s |
| `scripts/phase55_w1_log_rem_astra.py` | `351448fd80259e211736d5358ffe01a929e23221010231d59207c72221ac74fa` | — | `69868c09e7f7c14eaaca0b079a84a5b2737290759fee211b0d447359abeed910` | 1,120 | 0.54 s |
| `scripts/phase55_w1_q_allbase_astra.py` | `40503566c60fb7ed72d804a597d4b88f0f6e58f2c256fd520d3e988217234fb2` | — | `ad0493575fa3331ed11c5b1fde935895a927f31f0e4ba673f6c15b72ae7572af` | 927 | 6.62 s |
| `scripts/phase55_w1_w_neon.py` | `6aee3ab9c532feb4fa72c38a756a1fa21e261987c0b5b3abbac03fb10112de69` | — | `cba3993453c038cd4a9c5573b196987e328173853514098af8e7f251f8912a84` | 1,310 | 1.91 s |
| `scripts/phase55_w2_ex_log_sol.py` | `59085d5de7244baf566badbc0a4b475ddaa1eb2a7dd04adcc012a1f175198ed6` | — | `1676f8e3f74b6189678b831579285db3540f8480e8b9bcaeb38b7481b4dec46e` | 1,179 | 5.17 s |
| `scripts/phase55_w2_ex_pi_astra.py` | `4172a8c9d44dabfca2c7e7ef9bbd32fcab56e61275c5caf9538b70ae7aacbd59` | — | `4f0922fc77b63a6b06387358fe8b0b5cbe4afa25e6fa11272ceb5b0e798ab94a` | 546 | 1.03 s |
| `scripts/phase55_w2_ex_e_astra.py` | `9c8df05e6dda9f162509fb02844c9c8b3eee5c7260a2e549b2a45c2b23df2339` | — | `e56d5a772e1bb29d64bcc3561478b32ecf843bce0c33380ec5d3aed0c1199ce4` | 420 | 3.74 s |
| `scripts/phase55_w2_ex_q_astra.py` | `004c624b85cd8cdcea3537c02fd8a24bca6a987a93ae1c1af7b9c828589ecb7f` | — | `c0d188166f3670778ab7404874fe8a0999c292b01d8024853bb359c6c3740fe4` | 1,386 | 65.80 s |
| `papers/candidate-p-quadratic-binary-digits-v3/independent_check.py` | `ec88b8356d3b4737cf4201cabec45815b433cbded493b5330f486d49c9a83b67` | — | `f2dcf49a60dde4638fc7eff660eb06db9d6e663828d476a272589ea925a691f2` | 248 | 0.22 s |
| `scripts/phase55_hail_q_worker.py` (`q-near-frontier.json`) | `caada8fa855e8fa74ffd3e5a9684386cf8d00c3a5d975762ddd2c066e9dfce13` | `b83cd70c212664535bb344e522081ae73705523d7a7fbcf6f299f144bf2682db` | `965f8d2ac705716a135b88a5129f382dba71075be47658a88e147a38f67c2879` | 370 | 51.14 s |
| `scripts/phase55_hail_e_worker.py` (`euler-open-branches-final.json`) | `de2201e9c230c75ffddcb1818ce219bea9cec9ce0dc9ead7d1b04453d4c436b0` | `fb450d01ad6c1c0f3bbd4d0e45c3e764f5ca23954e789bba2fa586dd3d0e5ba9` | `d1145a1b3dadb49485d2171670b5a6696f80b51ad291dd64f31fead768f4c0cf` | 2,873 | 66.08 s |
| `scripts/phase55_hail_q_w2.py` (`w2-q-best.json`) | `7ab3e14987d235b5abea6c4ad05abd5056291fdd81a56b63527395c8748f8c80` | `993430be3a374541ee26db740d4f3c7465ea4dba8a34f8cf1c82c3c78523b577` | `b9f5f67b45ccd90b4e2b30f79bc749b4d9d8f78e92ed38b4aacd7730580c0ae4` | 498 | 60.51 s |
| `scripts/phase55_hail_e_w2.py` (`w2-euler-results.json`) | `d8d23d01d560dfcb6481f10ee56f813625e5da74d281fbb5c1030ae27a9d6cf6` | `8a60bbf973c48276c8f3c70b48e5358acb663e3c3a48bc7c5667e2a1455c9a38` | `76a5c1cc396f597509f104f830e0c2b718f9b2389c27ca76945eb783966a9612` | 5,608 | 302.34 s |

- `paired-log` replay control (`scripts/arithmetic_research_engine.py paired-log replay`): SHA-256 `9caa676b8d72eef7dbcae3a2ff6a4e8edaa7873216cfa03d51d30b2fbb42de01` (exact Phase 54 match).

## 4. Explicit Strict Validators & Sealed Hail Snapshots

- `python3 -B scripts/portal.py check --strict`: PASS (`679` registered results, `430` Markdown files)
- `python3 -B scripts/occurrence_benchmarks.py check`: PASS (`28` rows verified)
- `python3 -B scripts/phase29_constraint_synthesis.py`: PASS (`16,714` exact assertions, `256` barrier records, `0` floats, `479 ms`)
- `python3 -B scripts/phase38_validate_inventory.py`: PASS (`679/679` coverage, `679` nodes, `632` edges)
- `python3 -B papers/check_release.py`: PASS (`15` manuscripts verified)
- `python3 -B -m unittest discover -s scripts -p test_site.py -v`: PASS (`78/78` tests, zero private path/host leaks)
- Sealed Hail final `w2-q` snapshot: `/home/eldernos/NormalityRuns/phase55/snapshots/w2-q-final-7of7.sqlite` (`1,585,152` bytes, `integrity_check: ok`, SHA-256 `c52fe5d36a4900ecbc194e2b19b53c4f58e64ec3a125323605adbe27a8d908e5`)
- Active Phase 55 Hail search jobs at delivery: **`0`**
- Final Hail checkout status: **`FINAL_PORCELAIN=0`**
