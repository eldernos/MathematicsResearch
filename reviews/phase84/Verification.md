# Phase 84 Verification Receipt

**Verification date:** 2026-12-22 UTC (`06:44:34Z`–`07:33:03Z`)  
**Remote build & test host:** `Hail` (`ssh -o BatchMode=yes hail`; WSL not used; `~/wave3b-timing` untouched)  
**Toolchain:** `Lean 4.36.0` (`commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`), `Lake 5.0.0-src+611c117`, `Python 3.14.4`  
**Research branch:** `research/phase-84-computable-partitions`

**Scope & disclaimers.** This receipt records mechanical build, kernel-replay, test, registry/portal/site, lock, and exact-checker verification on a clean full-history detached checkout of Proof-Index Lock `C` on `Hail`. **Cross-model review is not independent human peer review.** Finite Python checkers certify finite instances or repository metadata snapshots only and do not establish asymptotic limits. Zero benchmark statuses in `BC-01`–`BC-50`, `BF-01`–`BF-27`, `EOP-01`–`EOP-15`, or `OB-01`–`OB-28` changed. **Preprint release status is strictly separate from this research receipt:** local-only preprint `v0.6.1` (`local/phase-84-manuscript` at `2b737f3a`, exported outside the repository) is strictly excluded from the remote research branch, and live alphaXiv API publication remains **CLOSED/NOT EXECUTED** pending the author’s 14-item decision card, `ALPHAXIV_API_KEY`, and four residual `G4-eng` hardenings recorded in [`reviews/phase84/Publication.md`](Publication.md).

---

## 1. Pinned Commits, Tree IDs, and Merge Readiness vs. `origin/main`

| Role | Commit SHA | Tree SHA |
| --- | --- | --- |
| `origin/main` baseline (`research-phase77` tip) | `7823139193cb44a1836ba78dd343b43c3e3334b5` | — |
| Phase 83 verification receipt ancestor | `6d1d85f02e88f32e8e1422d5f54800f5b393bc3b` | — |
| Phase 84 dispatch base | `0038506b2c787044850f7ccb90923564ae89d94f` | `f7b291441b341fbaf90616f9e069ced1497ca727` |
| Phase 84 registration commit (portal/registry/docs) | `1eb620847bf3128a503eeb48af6ef1c54f9dce34` | — |
| Phase 84 runner axiom-sweep update (Phases 73–84, 49 modules) | `866152bb7f762c479454774d08da65a05226ebda` | — |
| Phase 84 Running-Review Snapshot `S` | `e9b3fd23fda810330dd07282118c4b751794adde` | `bc1cb29a3d436648b550a44b38c9f212d5658805` |
| **Verified Proof-Index Lock `C` (`HEAD` during Hail verification)** | `9465e689ce3ba629991562862eeb2da7a86baa45` | `f19dcd1de77b16194c4389de39151d6e829eb281` |

- **Proof-index public manifest hash at Lock `C`:** `abc3455c3d20731e64452dc1cddb686e41816a2e24678b321039d35c01b22072`
- **Read-only merge-readiness vs. `origin/main` at Lock `C`:** `git merge-tree --write-tree origin/main 9465e689ce3ba629991562862eeb2da7a86baa45` exited `0` with clean tree `f19dcd1de77b16194c4389de39151d6e829eb281` (`0` conflicts; `282` commits ahead of `origin/main` at Lock `C`, `283` including this receipt commit).
- **Verified repository inventory at Lock `C` (delta vs. `origin/main` / vs. Phase 83):**
  - **853** registered results (+56 vs. `origin/main`, +7 in Phase 84: `LS-39`–`LS-43`, `GF-614`, `GF-615`)
  - **336** barriers (+27 vs. `origin/main`, +3 in Phase 84: `BA-334`–`BA-336`; `BA-325` updated)
  - **398** Lean 4 modules in 7 acyclic build units (+19 vs. `origin/main`, +1 in Phase 84: `NormalityChecker/Phase84ConcreteMean.lean` in `NormalityLogSeries`)
  - **5,685** named public theorems and lemmas in `docs/data/declarations.json` (+349 vs. `origin/main`, +78 in Phase 84; `123` source declarations / `207` audited constants in `Phase84ConcreteMean.lean`)
  - **50** classical constants (`BC-01`–`BC-50`), **27** arithmetic families (`BF-01`–`BF-27`), **15** open problems (`EOP-01`–`EOP-15`), **28** occurrence benchmarks (`OB-01`–`OB-28`) — **zero status changes** across Phases 78–84 (`registry_ids` updated on `BC-08`, `BC-09`, `BC-10`, `BC-16`, `BC-49`, `EOP-01`; metadata dates refreshed to `21 December 2026 (Phase 84)`)
  - **45** expansions, **1,408** notes, **17** proof-index sources.

---

## 2. Clean-Checkout Verification Suite on Hail (Lock `C` = `9465e689`)

All remote commands ran in a clean full-history detached checkout `~/phase84-verify` at `9465e689ce3ba629991562862eeb2da7a86baa45` (`HEAD^{tree}` = `f19dcd1de77b16194c4389de39151d6e829eb281`, `0` dirty files, `21` tags including `manuscripts-v2.1.0`, `research-phase33`, and `research-phase77`, `refs/remotes/origin/main` = `7823139193cb44a1836ba78dd343b43c3e3334b5`), with temporary site/worktree directories and `~/phase84-verify` cleaned up on exit (`~/wave3b-timing` untouched).

| # | Command | Exit | Outcome & Key Metrics |
| ---: | --- | ---: | --- |
| 1 | `VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache` | 0 | **PASS** (`1,867s`) — **453** executed checks, **412** eliminated duplicates, fallback **no** (501 optional phase verifiers excluded by default): **399** `lean:replay` checks (including `NormalityChecker.Phase84ConcreteMean` `5.960s`), `lean:build` (`5.945s`), `lean:audit` (`7.500s`, all 49 Phases 73–84 modules swept, standard axioms `[propext, Classical.choice, Quot.sound]` only), `lean:theorem-index` (`6.406s`), `lean:source-coverage` (`0.000s`), `docs:portal` (`26.429s`), `docs:site` (`26.677s`), `docs:barriers`, `docs:inventory`, `docs:bib`, `docs:citation`, `docs:glossary-doc`, `docs:tools-doc`, `papers:release`, 9 `papers:lean`, 39 `papers:python`, and `python:unittest` (`756.126s`). |
| 2 | `python3 -B -m unittest discover -s scripts -p "test_*.py"` | 0 | **OK** (`755s`) — `Ran 1045 tests in 752.889s`, `OK (skipped=5)` (5 platform-conditional skips on Linux). |
| 3 | `python3 -B scripts/portal.py check --strict` | 0 | **PASS** (`20s`) — `Portal verified: 853 registered results, 594 Markdown files, links, anchors, identifiers, topics and figures.` (8 pre-existing legacy warnings on `GF-483`..`GF-559` / `GF-526`; 0 Phase 84 errors or warnings). |
| 4 | `python3 -B scripts/site.py build --strict --out "$SITE_TMP"` & `python3 -B scripts/site_acceptance.py "$SITE_TMP"` | 0 | **PASS** (`32s`) — `Wrote 2429 files`; `coverage: ok`, `reach: ok`, `constants: ok`, `tex: ok`, `weight: ok`, `sources: ok`, `counts: ok`. |
| 5 | `python3 -B scripts/refresh_proof_sources.py check . --snapshot e9b3fd23fda810330dd07282118c4b751794adde --only-lock-diff` | 0 | **PASS** — `"state": "verified"`, 4 changed lock files only (`docs/engine/proof/{README.md,rules.json,sources.json}`, `scripts/arithmetic_engine/proof_index.py`), 17 sources, 1,408 notes. |
| 6 | `python3 -B review/build.py --check` (detached worktree at Snapshot `S` = `e9b3fd23`) | 0 | **PASS** — `review is current` (`review/Review.html` 5,216,010 bytes; `review/Review.pdf` built; 1,267 commits indexed through `866152bb`). |
| 7 | `python -B scripts/phase29_constraint_synthesis.py` & `python -B scripts/phase38_validate_inventory.py` (at Lock `C`) | 0 | **PASS** — **20,325** exact assertions (`336/336` barriers, 0 floats, 0 failures, `888 ms`); `OK: coverage 853/853, graph schema (761 nodes, 634 edges), identifier existence and composition checks all pass`. |

---

## 3. Complete Hail Replay of All 7 Phase 84 Exact Python Checkers

All 7 Phase 84 Python checkers were executed on `Hail` at Lock `C` (`9465e689`) under both `python3 -I -B` and `python3 -I -B -O`. Every checker exited `0` in both modes and matched its committed LF `expected_output.txt` byte for byte (`ALL_7_CHECKERS_OK=True`).

| Package | Checker | Bytes | SHA-256 (`-I -B` == `-I -B -O` == `expected_output.txt`) |
| --- | --- | ---: | --- |
| `A · Computable` | `notes/phase84/Computable/checker.py` | 454 | `e25ebf2a38fad08ccfafd960fac6ada1130e73065e09832425b92915cfae0b6e` |
| `C1 · Logarithm` | `notes/phase84/Logarithm/checker.py` | 670 | `be0165e1323842d1fc922ec3f2bfb61312395ca42d280a6e07f3b88b2485e52c` |
| `C2 · Transfer` | `notes/phase84/Transfer/checker.py` | 359 | `a422e7672a05492e8567ee645729e599456a40f4062b9c65dec6ea741796ed4d` |
| `D · Stoneham` | `notes/phase84/Stoneham/check.py` | 2,782 | `1c4a55437fce0092bb0f9974c179edec7881fbb1846f2823e99305ae8cff17f6` |
| `E · Thin` | `notes/phase84/Thin/checker.py` | 840 | `1f253185a39a4a9c037badf4b6dfb23a930b76e4b8e3c3ed481dad62a0ba29ae` |
| `F · Primes` | `notes/phase84/Primes/check_revisits.py` | 1,068 | `0a54f8ffa1dd9cc8c9727a2dc231e3346abd6e8d5c29850da7636d8b8f6a2c59` |
| `H · Integration` | `notes/phase84/Integration/baseline_audit.py` | 6,434 | `de1ef69c49f99047862a6b78f0f1b6bd61be7456f52cc9d2dda9fa61fe6a0dc2` |

---

## 4. Warnings, External Inputs, and Separate Preprint Release Disposition

- **Warnings & skips:** `portal.py check --strict` emitted the 8 pre-existing legacy warnings (`GF-483`, `GF-529`, `GF-543`, `GF-549`, `GF-557`, `GF-558`, `GF-559` `lean+paper without inputs`; `GF-526` main declaration note) and 0 Phase 84 warnings. `unittest` reported 5 platform-conditional skips on Linux and 0 failures/errors across 1,045 tests. Two Wave 4 closeout fixes were caught and resolved before this clean green run: replacing the raw TeX subscript `(H_{k,r})` with `H(k, r)` in `LS-43`'s title (`bee01e57`) and updating `scripts/verification/runner.py` / `scripts/test_verification_tiers.py` from 48 modules (`Phases 73–83`) to 49 modules (`Phases 73–84`, `866152bb`).
- **External inputs (`scripts/check_external_inputs.py --online`):** 41 registered external sources checked; 24 remain unpublished after refereeing; zero newly published arXiv sources since Phase 83; three benchmark rows resting on `ringer-2026` remain provisional.
- **Receipt commit diff boundary:** The commit adding this file modifies **only** `reviews/phase84/Verification.md` on top of Proof-Index Lock `C` (`9465e689ce3ba629991562862eeb2da7a86baa45`).
- **Separate preprint release disposition (NOT part of the research branch):** Local-only corrected preprint `v0.6.1` (`local/phase-84-manuscript` at `2b737f3a`, 57-page `paper.pdf` SHA-256 `6a3447e189fee63b03cc91b4d51412e9ddd5c29e912010322abecbf245aae66b`, 2-page `guide.pdf` SHA-256 `d2adc73b83df6f415486b125d1eb7ca6c2daee2c8a11e0a9da34605609821fa9`) cleared local review (`ACCEPT` as an unrefereed AI-Track preprint), while live alphaXiv API release stays **CLOSED/HELD** pending the 14 author decisions, `ALPHAXIV_API_KEY`, and 4 residual `G4-eng` hardenings (`reviews/phase84/G4-eng-recheck-1.md`, `reviews/phase84/Publication.md`).
