# Phase 56 Verification Receipt

- **Phase branch:** `research/phase-56-classical-digit-recurrence`
- **Verified research commit SHA:** `b7123b76723c036204ee905e2da5aa63d40df88f`
- **Verified research tree SHA:** `420eba6ba0a61375e334984eca0d5aa0a34910d7`
- **Phase 55 base receipt commit:** `12f22054afed354b832fb07b5944111a8ea523c9` (`origin/research/phase-55-classical-recurrence-and-discrepancy`)
- **Phase 55 base math commit:** `6feb54b15bc84bd15a0b4faca36d0ae255abe6eb` (tree `55f533c64cd5e9c3b0dc9d0a72fb25b12782eb3f`)
- **`main` branch (untouched):** `9a22456fdad3d39dd9ec19500dc11494a24fa9d7`
- **Verification host:** Hail (`~/phase38-full-gate`, Linux x86-64, branch `phase56-final`, clean checkout `FINAL_PORCELAIN=0`)
- **Verification date (UTC):** `2026-12-08`

---

## 1. Full Repository Gate (`scripts/verify.sh`)

- Command: `VERIFY_JOBS=6 bash scripts/verify.sh`
- Result: **PASS (`365/365` executed checks, `0` failures, `Fallback: no`)**
- Wall time: `1,053 s`
- Key Phase 56 checks inside `verify.sh`:
  - `lean:build`: PASS (`3.215 s`, zero warnings)
  - `lean:audit`: PASS (`6.189 s`, standard axioms `propext`, `Classical.choice`, `Quot.sound` only; zero `sorryAx`, zero `ofReduceBool`)
  - `lean:theorem-index`: PASS (`5.886 s`, `3,526` named public theorems and lemmas, `+36` from Phase 55)
  - `lean:replay:NormalityChecker.Phase56Quadratic2320`: PASS (`210.860 s`)
  - `lean:replay:NormalityChecker.Phase56ClassicalRecurrence`: PASS
  - `docs:barriers`: PASS (`0.894 s`, `261` barrier records)
  - `docs:inventory`: PASS (`0.364 s`, `685/685` coverage)
  - `docs:portal`: PASS (`14.566 s`, `685` registered results, `435` Markdown files)
  - `docs:site`: PASS (`2.619 s`, zero private path/host leaks)
  - `papers:release`: PASS (`1.358 s`, `15` manuscripts verified)
  - `papers:python:papers/candidate-p-quadratic-binary-digits-v4/independent_check.py`: PASS (`0.167 s`)
  - `python:unittest`: PASS (`188.838 s`)

## 2. Standalone Lean 4 Kernel Verification (Both Phase 56 Modules)

- **Module 1:** [`NormalityChecker/Phase56Quadratic2320.lean`](../../NormalityChecker/Phase56Quadratic2320.lean) (`19` public theorems, SHA-256 `d30eb628d39b0c167b31728ce33dca26f1ebf4fa6845ee1222dbfd8da55c9f1f`)
  - `lake env leanchecker NormalityChecker.Phase56Quadratic2320`: **PASS** (exit `0`, wall time `143 s`)
  - Cross-provider Hail audit: [`notes/phase56/r2-lean-2320-review-grok.md`](r2-lean-2320-review-grok.md) (`Accept`, 0 Critical/Major/Minor)
- **Module 2:** [`NormalityChecker/Phase56ClassicalRecurrence.lean`](../../NormalityChecker/Phase56ClassicalRecurrence.lean) (`17` public theorems, SHA-256 `b85906ae18a7af4fb465cf2746015203b7257c4e1b31fbf8694ed6ed07ecada5`)
  - `lake env leanchecker NormalityChecker.Phase56ClassicalRecurrence`: **PASS** (exit `0`, wall time `6 s`)
  - Cross-provider Hail audit: [`notes/phase56/r3-lean-recurrence-review-grok.md`](r3-lean-recurrence-review-grok.md) (`Accept`, 0 findings)
- *(Cross-provider AI review is an internal error-catching discipline and is not independent human peer review.)*

## 3. Dual-Mode Zero-Float Python Replays (`python3 -I -B` vs `python3 -I -B -O`)

Every verifier exited `0` with empty `stderr` and byte-identical Linux LF `stdout` across both isolated modes on Hail:

| Verifier Script / Replay Target | Script / Packet SHA-256 | Linux LF `stdout` SHA-256 | Bytes | Wall (2 modes) |
| --- | --- | --- | ---: | ---: |
| `scripts/phase56_w1_ternary_q_astra.py` | `2404d03f5732086ce2c3accb065bf0d40273b86a0c8aec16fa901ceedbfbfbb9` | `82313967f1f10ed83eccf385418e8e631b7cb716365610d6bd98a02dd1a94da4` | 1,062 | 3.74 s |
| `scripts/phase56_w1_disc_astra.py` | `eb788bda7ce787493a3570a242b57f6916a11854860057337dff01fe331322e2` | `4642a3f67a48199e91d84e46858f83013b8519ff0de6ef7e80313422f618536b` | 436 | 1.72 s |
| `scripts/phase56_w1_log_pi_sol.py` | `2ac4f92e03439162f9515cd7e7dd65a617380a6327aaa258bdae46cfabc73e75` | `0536b78b01c9eddf5c20a3640500c40ff899c468c65ef9ccb8b7a7e86efde4ca` | 4,084 | 105.98 s |
| `scripts/phase56_w1_euler_astra.py` | `31897416554f1d1e1d42cd077f95eb46e003d2b437bec63cba35d85e5287ef0d` | `ffb50f0bf4dfed7e6b73a0b7e78ab12f17580edaf00194af2766c62aaf15d5b1` | 1,091 | 4.74 s |
| `scripts/phase56_w1_quad_sol.py` *(Windows CRLF 1,402 B: `b57c7f18...`)* | `215d2b0eb4343c48e71808849e305f4852f2880a08b03678c83197a086f8221e` | `423c3f3d60ffaa4c8acf2b0aaada1f26268becdc4145de80a08bb7d5a3e17525` | 1,384 | 4.69 s |
| `scripts/phase56_w1_w_neon.py` | `7c1553589a8489585d6d31c8c7ea52de5fbf822d523e59b528d3c94915b7947d` | `3a97343a7a8a3519cd505676394ffecc9140c0b8c081dd2420a5b2aed0bb8b2f` | 598 | 16.26 s |
| `scripts/phase56_w2_ex_disc_euler_sol.py` | `ce65ee9de61114f124d8293d4961e9e012e29f96f9bce3709b1f8085dccc64c6` | `e4bb02b40cdf204db64d60d41d8c6f3eb7e1b36c019de8e1e68e79826c5070bd` | 927 | 4.97 s |
| `scripts/phase56_w2_ex_log_pi_astra.py` | `28e5a2171113e293590e152308109399575fffcb38749044d95faa02801ae028` | `90f8d4df9f6f7f004b925d7fe816bd27d98a08faac011e5ca94274633e68d597` | 899 | 0.58 s |
| `scripts/phase56_w2_ex_ternary_q_sol.py` | `91ccd04ce9199180624ade2f40205c97b025d2c9c8d86eee6269a487a5d81893` | `b36a4762fb0c8a44ce91d2edd4c5d1e9e5edd955f76b41140a642ff725e59634` | 1,060 | 23.16 s |
| `scripts/phase56_w2_ex_quad_astra.py` | `7925814e72d982e1aa99bc1423abff807218e75828abfde889d5d6fde1af4599` | `7eca0b4a51441b6b1cb4cb84a4abfdaa6fac78e549573afd82d8e53a9d81946e` | 666 | 0.37 s |
| `papers/candidate-p-quadratic-binary-digits-v4/independent_check.py` | `2ecfb995aea3ea16d5d97610f4135f633403316f50c7e25c47fc1cb96856985a` | `0c29aebc0185253755d1afaf5bbd49eba993ab68d0e1f17abeb0057f3da4254c` | 541 | 0.27 s |
| `scripts/phase56_hail_worker.py euler replay` (`w1-hail-euler-results.json`) | `10f8b7297da0a078134c929d0d736966dc60cb7526c7ccea1fbbb6d7c97fefd1` | `49b47a98c1f55825eddfba282b2f4e0e77f946383e435d3088efc7244362eece` | 1,160 | 253.92 s |
| `scripts/phase56_hail_worker.py log replay` (`w1-hail-log-results.json`) | `d3c69d7840996ef4ba10dd1482fdca602a8de2848617a5d7b9bcc7cf7fc07bf4` | `40ea755ad95ab5fdc26704eaa436e43c6487fe006ceee4f362a0c805d0662ca0` | 470 | 18.17 s |

- `paired-log` replay control (`scripts/arithmetic_research_engine.py paired-log replay`): SHA-256 `9caa676b8d72eef7dbcae3a2ff6a4e8edaa7873216cfa03d51d30b2fbb42de01` (exact Phase 54/55 match).

## 4. Explicit Strict Validators & Sealed Hail Snapshots

- `python3 -B scripts/portal.py check --strict`: PASS (`685` registered results, `435` Markdown files)
- `python3 -B scripts/occurrence_benchmarks.py check`: PASS (`28` rows verified)
- `python3 -B scripts/phase29_constraint_synthesis.py`: PASS (`16,941` exact assertions, `261` barrier records, `0` floats, `491 ms`)
- `python3 -B scripts/phase38_validate_inventory.py`: PASS (`685/685` coverage, `684` nodes, `632` edges)
- `python3 -B papers/check_release.py`: PASS (`15` manuscripts verified)
- `python3 -B -m unittest discover -s scripts -p test_site.py -v`: PASS (`78/78` tests, zero private path/host leaks)
- Sealed Hail snapshots:
  - `/home/eldernos/NormalityRuns/phase56/snapshots/w1-hail-euler.sqlite`: `6c1172b4be15eba4ef4938011f024bae010c7625bdde3b5b7db06c2ec3c68430`
  - `/home/eldernos/NormalityRuns/phase56/snapshots/w1-hail-log.sqlite`: `0e6b5b7e62e128c96bb9390ed5e1478abd47710b7da5431bfe50c1d960343f16`
- Active Phase 56 Hail search jobs at delivery: **`0`**
- Final Hail checkout status: **`FINAL_PORCELAIN=0`**
