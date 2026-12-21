# Phase 83 Verification Receipt

**Verification date:** 2026-12-21 UTC (`20:34:46Z`–`21:17:17Z`)  
**Remote build & test host:** `Hail` (`Linux Hail 7.0.0-43-generic #43-Ubuntu SMP PREEMPT_DYNAMIC x86_64 GNU/Linux`; WSL not used; `~/wave3b-timing` untouched)  
**Toolchain:** `Lean 4.36.0` (`commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`), `Lake 5.0.0-src+611c117`, `Python 3.14.4`, `Node v24.22.1`  
**Research branch:** `research/phase-83-normal-fields`

**Scope & disclaimers.** This receipt records mechanical build, kernel-replay, test, registry/portal/site, lock, and exact-checker verification on a clean detached checkout of Lock `C` on `Hail`. **Cross-model review is not independent human peer review.** Finite Python checkers certify finite instances or repository metadata snapshots only and do not establish asymptotic limits. Zero benchmark statuses in `BC-01`–`BC-50` or `BF-01`–`BF-27` changed. Local-only preprint files (`local/phase-83-manuscript` at `79b531c6`, exported to `C:\Users\chaos\phase83-manuscript-delivery\`) are strictly excluded from the remote research branch.

---

## 1. Pinned Commits and Tree IDs

| Role | Commit SHA | Tree SHA |
| --- | --- | --- |
| Phase 82 receipt ancestor | `0d54e90e2cc88a4c14e52d896344d6d2037c31c9` | — |
| Phase 83 dispatch base (`research/phase-83-dispatch`) | `eca1a074bcfb61366b5fab529272bad5f64ad726` | `074404c384b5f84be40290abbc08c6943f22f9a9` |
| Phase 83 integration commit (`P83-int`, pinned in `review/commits.tsv` row 1231) | `ddc29ae624b8822d91122ef79ae422a12b4165ea` | — |
| Phase 83 Second Programme Review Snapshot `S` | `d96ba2f39aa8354d05529cef57077e4227454fd9` | `5437b3f934d71bec9c1bb7c6dbcf798ee407ea82` |
| **Verified Proof-Index Lock `C` (`HEAD` during Hail verification)** | `c9804fad001386beb1bd73b16a42b1e9e1fe95ab` | `5d8b01b3ad167c8a9a866f855e3cc18d35b48b85` |

- Proof-index public manifest hash at Lock `C`: `dc05bcdcf7930174a7d4b5538894034b160971f25d0aacb7878fe8802676e093`
- Verified counts at Lock `C`: **846** registered results, **333** barriers, **50** constants, **27** families, **15** open problems, **28** occurrence benchmarks, **45** expansions, **397** Lean modules (**5,607** named public theorems and lemmas; **59** new Phase 83 public declarations / **49** manifest theorems and lemmas across `Phase83ShellAssembly`, `Phase83FieldReduction`, and `Phase83AnalyticAlgebraic`), **1,396** notes, **17** proof-index sources.

---

## 2. Clean-Checkout Verification Suite on Hail (Lock `C` = `c9804fad`)

All commands ran in `~/phase83-hail` checked out cleanly at detached `c9804fad001386beb1bd73b16a42b1e9e1fe95ab` (`git status --short` empty before and after), with temporary site/worktree/checker directories under `mktemp -d /tmp/p83_final_ver.XXXXXX` removed automatically on `EXIT`.

| # | Command | Exit | Outcome & Key Metrics |
| ---: | --- | ---: | --- |
| 1 | `VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache` | 0 | **PASS** — **452** executed checks (`1724.173s`, 0 failures, 411 eliminated duplicates, fallback `no`; 501 optional phase verifiers excluded by default): **398** `lean:replay` checks (`Phase83AnalyticAlgebraic` `3.996s`, `Phase83FieldReduction` `4.408s`, `Phase83ShellAssembly` `5.230s`), `lean:build` (`3.887s`), `lean:audit` (`6.924s`, standard axioms `[propext, Classical.choice, Quot.sound]` only), `lean:theorem-index` (`6.834s`), `lean:source-coverage`, `docs:portal`, `docs:site`, `docs:barriers`, `docs:inventory`, `docs:bib`, `docs:citation`, `docs:glossary-doc`, `docs:tools-doc`, `papers:release`, 9 `papers:lean`, 39 `papers:python`, and `python:unittest`. |
| 2 | `python3 -B -m unittest discover -s scripts -p "test_*.py"` | 0 | **OK** — `Ran 1005 tests in 693.307s`. |
| 3 | `python3 scripts/portal.py check --strict` | 0 | `Portal verified: 846 registered results, 590 Markdown files, links, anchors, identifiers, topics and figures.` (8 pre-existing legacy warnings on `GF-483`..`GF-559` / `GF-526`; 0 Phase 83 errors or warnings). |
| 4 | `python3 scripts/site.py build --strict --out "$tmp/site"` & `python3 scripts/site_acceptance.py "$tmp/site"` | 0 | `Wrote 2413 files`; `coverage: ok`, `reach: ok`, `constants: ok`, `tex: ok`, `weight: ok`, `sources: ok`, `counts: ok`. |
| 5 | `python3 scripts/refresh_proof_sources.py check . --snapshot d96ba2f39aa8354d05529cef57077e4227454fd9 --only-lock-diff` | 0 | `"state": "verified"`; changed since snapshot = 5 lock files only (`docs/engine/proof/{README.md,rules.json,sources.json}`, `scripts/arithmetic_engine/proof_index.py`, `scripts/test_proof_index.py`). |
| 6 | `python3 scripts/phase29_constraint_synthesis.py` | 0 | **20,203** exact assertions (`333/333` barriers validated across 5 categories; 0 floats, 0 failures, `671 ms`). |
| 7 | `python3 scripts/phase38_validate_inventory.py` | 0 | `OK: coverage 846/846, graph schema (758 nodes, 634 edges), identifier existence and composition checks all pass`. |
| 8 | `python3 review/build.py --check` (on detached worktree at Snapshot `S` = `d96ba2f3`) | 0 | `review is current` (`review/Review.html` 5,141,809 bytes; `review/Review.pdf` built; pre-consolidation Phase 82 snapshot frozen in `review/snapshots/phase-82/`). |

---

## 3. Complete Hail Replay of All 11 Phase 83 Exact Python Checkers

Each checker was copied into an isolated directory inside `/tmp/p83_final_ver.XXXXXX` and executed under both `python3 -I -B` and `python3 -I -B -O`. For every checker below: exit code was `0` in both modes, `stderr` was empty (`0` bytes) in both modes, and `cmp` confirmed byte-identical equality across plain output, `-O` output, and the committed LF `expected_output.txt`. (`F4_Sources` and `H_Consolidation` were replayed with `--repo` pointing at a read-only detached worktree of the pinned dispatch base `eca1a074`.)

| Package | Checker | Bytes | SHA-256 (plain == `-O` == `expected_output.txt`) |
| --- | --- | ---: | --- |
| `A · Fields` | `notes/phase83/Fields/checker.py` | 6,881 | `782bce2f715ad23c4b900b102f6d8bdef41ae265f38f34b7bc7f2a725622326a` |
| `B · AnalyticImages` | `notes/phase83/AnalyticImages/checker.py` | 459 | `561f94927671fb71456d9ea5e5d1dd9a562437beaf56600ae021cc718ca8830c` |
| `C · RealClosure` | `notes/phase83/RealClosure/checker.py` | 6,103 | `0b23ab6ea0e7875af7463587836ae5b81e820fd06dd6f603e090e1e066d42cef` |
| `D1 · Parameters` | `notes/phase83/Parameters/checker.py` | 1,706 | `f55567dc1f242ceae25707ffa00ef6a4f6aade3b5fc6b390f9fdfe3cad550514` |
| `D2 · SlowWidths` | `notes/phase83/SlowWidths/checker.py` | 349 | `7f5c869d0398823cc32ddd1ce0aaf5a73257464c3b97a5f26e7125188f47a122` |
| `E · Factors` | `notes/phase83/Factors/checker.py` | 391 | `265420dd446835228818ed738b00ea4c6663e97c50c077afb3e40b6c20ccb752` |
| `F1 · Joint` | `notes/phase83/Joint/check.py` | 1,124 | `a6188ffbe1b69a11fc422fcbdefd26bcd4c6b728d1dd3668bc3e2e0331b0013e` |
| `F2 · Primes` | `notes/phase83/Primes/check_prime_crt_dyadic_progression.py` | 1,770 | `fdd39944ee92982a3c4ecebad9caeaaf930645269aa2adfaccd17a9f76944dfd` |
| `F3 · Arithmetic` | `notes/phase83/Arithmetic/check_f3.py` | 34,550 | `f7342f17c97e8637efb06b722bc9d8d55d4e0fdd759b70a9064034ed5be11284` |
| `F4 · Sources` | `notes/phase83/Sources/check_sources.py --repo <eca1a074>` | 958 | `b4ab97883a53090da4f043595d86f684ccbf8d969f752fb562900a36a18d1e8d` |
| `H · Consolidation` | `notes/phase83/Consolidation/check_inventory_baseline.py --repo <eca1a074>` | 13,813 | `44ae8542f376d8bf7c59ad2475a3f20dfb03101089273666913c3979adafaa3a` |

---

## 4. Warnings, Scope Boundaries, and Unresolved Items

- **Pre-existing legacy warnings:** `portal.py check --strict` reported 8 pre-existing legacy warnings on earlier results (`GF-483`, `GF-529`, `GF-543`, `GF-549`, `GF-557`, `GF-558`, `GF-559` `lean+paper without inputs`; `GF-526` main declaration note) and 0 warnings on Phase 83 additions. `git diff --check eca1a074..c9804fad` flagged 3 intentional Markdown hard-break trailing spaces inside historical Wave 2/4 review reports (`reviews/phase83/A-review.md:5`, `reviews/phase83/H-review.md:128–129`) and 0 whitespace issues in code, TOML, or notes.
- **Unrefereed external inputs:** `scripts/check_external_inputs.py --online` confirmed 39 pre-Phase-83 sources (now 41 with `openai-prime-gaps-2026` and `openai-euler-pi-2026`); `ringer-2026`, `ding-li-zhang-2026`, `openai-prime-gaps-2026`, and `openai-euler-pi-2026` remain unrefereed (`preprint` / `unrefereed-claim`). `bugeaud-2022` (Publ. Math. Debrecen 2023) and `borwein-bradley-zeta21` (Int. J. Number Theory 2006) remain `preprint` pending direct published-clause comparison.
- **Remaining formal and mathematical open items:** `Phase83ShellAssembly.ae_tendsto_prefix_avg_of_azuma` remains conditional on `hmean` in Lean; independent human peer review and human MathSciNet/zbMATH searches remain required before any journal submission; zero classical benchmark statuses in `BC-01`–`BC-50` changed.
