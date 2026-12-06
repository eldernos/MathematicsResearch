# Phase 52 Hail Verification Receipt

- **Branch:** `research/phase-52-classical-digit-obstructions`
- **Verified Phase 52 mathematical commit:** `e885d655c45d31c4917d8de5321843e909064471`
- **Verified tree:** `9a851047242d9fda595c0e49647585cae2f12285`
- **Base Phase 51 receipt commit:** `8b257de4eaae2111205008410a41394956066071` (Phase 51 verified math commit `f58de53443d0ef125399d02144fa8a2083f5c776`)
- **Main branch (untouched):** `9a22456fdad3d39dd9ec19500dc11494a24fa9d7`
- **Verification host:** `Hail` (`~/phase38-full-gate`, Linux x86_64)
- **Date:** 2026-12-05 (UTC 2026-12-06T05:38Z)

> **Evidence & review note:** Cross-provider AI review (`R1-Q2-Opus`, `R1-Q1L1DE-Opus`, `R1-TL2W2-Astra`, `R1-W1-Sol`, `R2-Ex-Opus`, `R3-Lean-Opus`) is **not** independent human peer review. No permanent benchmark status in `BC-01`–`BC-50` or `BF-01`–`BF-27` was changed; `papers/manifest.toml`, `papers/SHA256SUMS`, and all archived papers remain untouched.

## 1. Full Release Gate (`VERIFY_JOBS=6 bash scripts/verify.sh`)

- **Command:** `VERIFY_JOBS=6 bash scripts/verify.sh` on clean checkout of `e885d655c45d31c4917d8de5321843e909064471`
- **Result:** **PASS (exit 0, total gate duration 14m16s)**
- **Covered checks (all PASS):**
  - `lean:build`, `lean:audit` (`Audit.lean` including all 33 public declarations of `NormalityChecker.ClassicalDigitObstructions`, standard axioms only: `propext`, `Classical.choice`, `Quot.sound`; zero axioms for `padeNumerator`)
  - `lean:theorem-index` (`3,431` named public theorems and lemmas)
  - `lean:replay:*` across all Lean library modules
  - Standalone `lake env leanchecker NormalityChecker.ClassicalDigitObstructions` (**PASS, exit 0**)
  - `python:unittest` (176.7s, **PASS**)
  - `docs:portal` / `python3 scripts/portal.py check --strict`: `Portal verified: 661 registered results, 416 Markdown files, links, anchors, identifiers, topics and figures.`
  - `python3 scripts/occurrence_benchmarks.py check`: `docs/benchmarks/occurrence-benchmarks.toml: 28 rows verified.`
  - `python3 scripts/phase29_constraint_synthesis.py`: `241` barrier records (`BA-01`–`BA-241`), `16,042` exact assertions, `0` floats, `0` failures.
  - `python3 scripts/phase38_validate_inventory.py`: `OK: coverage 661/661, graph schema (664 nodes, 632 edges), identifier existence and composition checks all pass` (`241/241` barriers).
  - `python3 papers/check_release.py`: `Verified source companions and SHA-256 for 15 manuscripts.`
  - Final clean working-tree check: `git status --porcelain` empty (**PASS**).

## 2. Dual-Mode Exact Python Replays on Hail (All 10 Phase 52 Scripts)

Every Phase 52 standalone verification script was replayed on Hail under both `python3 -I -B` and `python3 -I -B -O`. Every pair exited `0` with empty stderr and byte-identical LF stdout:

| Script | Script SHA-256 (Linux LF) | Stdout SHA-256 (LF, both modes) | Stdout Bytes | Result |
| --- | --- | --- | ---: | --- |
| `scripts/phase52_q1_quadratic_rigidity_sol.py` | `880279b32fbe51e694cf05ecf059407517f75c4c1381ce1259ab9c77b61f532f` | `42de57ed1e69322b7b9ef5a08be2bd3a087d463cefa4586e5aa3c90a4390024c` | 215 | PASS |
| `scripts/phase52_q2_extremal_bases_astra.py` | `7e1fac3ba21c8d58bb08f80c5a0650cb361dbe0d869368b45e473bda1835abef` | `a6e9103b96305a4f052bcb0b428f9f996c99ff2331ae13ed6c8fc1d2468af4f3` | 490 | PASS |
| `scripts/phase52_t_ternary_phi_opus.py` | `7e6a4631cd0b8a8fcf93a4fd5a449651936603176123021f1f595b3afa8e1a41` | `cc5b4dad85f10d791e9c573111fd9389d0f9ec5dac3bb44422c89af4627ee2a0` | 2,837 | PASS |
| `scripts/phase52_l1_log2_taylor_sol.py` | `9c81acf0a9ecefa5b7d469be9fb9f6a4b31164fb3afc8fc039a304573f6be88d` | `64854b067ed596a1991bc64e9030d63d94ab05ef53fd414a60bb99fe464494bb` | 516 | PASS |
| `scripts/phase52_l2_log2_carry2_opus.py` | `bb43f358bec549570fca8b0df3279170f6986df556f8619dde3609594eb36e6f` | `a781d470e591680728543fab53d6d4bf39ebc2bfb7120551d17c57fe1c65daae` | 7,719 | PASS |
| `scripts/phase52_de_e_pi_stoneham_astra.py` | `06df8bc0f2baea6a9774426e078ba1a112b0cb9b1119525e357d86a130102c20` | `0fd8b1b126a8c0984d144e79ac62d9d36acd733334fc359ec66b1c59cf0c1527` | 323 | PASS |
| `scripts/phase52_w1_wildcard_sonnet.py` | `dfa005a545404226a32102b6442e8b91596da8712b80d18cbe2781fa8f983ced` | `d933927b7edb1e73d548dda1d080b3ae490eb82f1e167d1a1b69f01f534380af` | 5,951 | PASS |
| `scripts/phase52_w2_wildcard_neon.py` | `b581dc3a13c31e72ada1b8c1b0528f2ae917da398e1037ea1b3c9b8f2e418838` | `b0c685491b35207f5c0e6efb7fbb3a311d2029eef22ac89c29fb901bda92bb42` | 2,880 | PASS |
| `scripts/phase52_w2_ex_q_sol.py` | `678a3909a421fbeaf5421481ff74744437e0e241d7cfff1dffa43eb74002a45b` | `33016eb070182b0f9134bb5bcfe851a75f81f16265c82e88f7e3604dde215308` | 3,536 | PASS |
| `scripts/phase52_w2_ex_log_astra.py` | `d381f61a489abc8cf1d598acba7f61e52c6e42174679914e92f0cb809f8c7c59` | `67e12d002badd52ab789a5b3eb96e9d2c79cf1984611f2a5e8259ea9ef6714f5` | 853 | PASS |

## 3. Registered Phase 52 Artifacts

- **Lean 4 module:** `NormalityChecker/ClassicalDigitObstructions.lean` (33 public declarations: 26 theorems, 7 definitions; all reviewed in `notes/phase52/r3-lean-review-opus.md`, vacuous M1 removed and replaced with sound public `atomic_approx_dominating_111`, `midpoint` renamed to `gridMidpoint`, audited in `Audit.lean` and replayed by `leanchecker`).
- **Registry IDs:** `GF-474` through `GF-481` (`docs/registry/GF.toml`, `docs/atlas/formalization-coverage.toml`, `notes/phase38/coverage-manifest.toml`).
- **Barrier IDs:** `BA-237` through `BA-241` (`docs/atlas/barriers.toml`, `docs/atlas/BARRIERS_SCHEMA.md`, `notes/phase38/representation-graph.json`).
- **Occurrence benchmarks updated:** `OB-01`, `OB-02`, `OB-08`, `OB-12`, `OB-15` (`docs/benchmarks/occurrence-benchmarks.toml`, `status_as_of = "Phase 52"`).
- **Cross-provider review notes:** `r1-q2-extremal-bases-review-opus.md`, `r1-q1l1de-review-opus.md`, `r1-tl2w2-review-astra.md`, `r1-w1-wildcard-review-sol.md`, `r2-ex-q-log-review-opus.md`, `r3-lean-review-opus.md`.
