# Phase 46 Verification Receipt

This document records the final Hail Linux release-gate execution and GitHub Actions CI receipts for **Phase 46 — Digit Recurrence, Partial Distribution and Formal Consolidation** on branch `research/phase-46-digit-recurrence`.

> **Epistemic scope.** Machine-checked Lean 4 proofs establish kernel-verified theorems up to the standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`). Exact integer/rational Python scripts establish finite certificates only. **Cross-provider AI review (`R1`–`R8`) is not independent human peer review** and does not upgrade any evidence label, benchmark status, or external-priority claim.

## 1. Audited Commit & Branch State

| Field | Value |
| --- | --- |
| Branch | `research/phase-46-digit-recurrence` (not merged into `main`) |
| Full-gate verified commit | `375876f9d8ed1896489c7ac5085f5898d0f9bbff` |
| Full-gate tree SHA | `1bb88553a46a07be3f6aca0d6a5376c4bbea7752` |
| Phase 45 baseline receipt commit | `ea21382f7f3ed61f2ece213874ba5a7ee8687b8d` |
| Unchanged `main` / `origin/main` | `9a22456fdad3d39dd9ec19500dc11494a24fa9d7` |
| Hail build environment | Linux (`~/phase38-full-gate`), Lean `4.36.0`, Python `3.14.4`, Node `v24.22.1` |

### Frozen Roster & Archive Invariance

Verified via `git diff --stat ea21382f7f3ed61f2ece213874ba5a7ee8687b8d..375876f9d8ed1896489c7ac5085f5898d0f9bbff` (empty diff):

- `docs/benchmarks/classical-constants.toml` (`BC-01`–`BC-50`): byte-identical, zero status changes.
- `docs/benchmarks/arithmetic-families.toml` (`BF-01`–`BF-27`): byte-identical, zero status changes.
- `papers/manifest.toml`, `papers/alphaxiv-records.toml`, `papers/SHA256SUMS`: byte-identical; `papers/check_release.py` verified all 15 archived manuscripts untouched.

## 2. Hail Full Verification Gate (`375876f9d8ed1896489c7ac5085f5898d0f9bbff`)

| Check | Command | Result |
| --- | --- | --- |
| Full repository gate | `VERIFY_JOBS=6 bash scripts/verify.sh` | **PASS** — `347` executed, `0` failed, `266` skipped (historical phase scripts omitted by default), total wall `462.865s` |
| Lean full build | `lake build` (inside gate + pre-refresh) | **PASS** — `8,880` jobs, zero warnings |
| Lean axiom audit | `lean:audit` (`Audit.lean`) | **PASS** (`5.877s`) — standard axioms only (`propext`, `Classical.choice`, `Quot.sound`), zero `sorry`/`admit` |
| Lean theorem index | `lean:theorem-index` (`scripts/readme_theorems.lean`) | **PASS** (`6.653s`) — `3,147` named public theorems and lemmas (`+16` in `CrossRadixStoneham`, `+19` in `DigitRecurrenceConsolidation`) |
| Independent kernel replay (`L1`) | `lake env leanchecker NormalityChecker.CrossRadixStoneham` | **PASS** (exit `0`; `5.528s` in `verify.sh`) |
| Independent kernel replay (`L2`) | `lake env leanchecker NormalityChecker.DigitRecurrenceConsolidation` | **PASS** (exit `0`; `5.263s` in `verify.sh`) |
| Full Python test suite | `PYTHONUTF8=1 python3 -B -m unittest discover -s scripts -p "test_*.py"` | **PASS** — **`737` tests run, `0` failures, `0` skipped** (`187.531s`; `170.674s` inside `verify.sh`; Node `v24.22.1` on `PATH` resolved all 3 Phase 45 `shutil.which("node")` skips) |
| Phase 38 inventory & graph | `PYTHONUTF8=1 python3 -B scripts/phase38_validate_inventory.py` | **PASS** — `621/621` coverage, `638` graph nodes, `632` edges, `7` compositions |
| Phase 29 synthesis & barrier atlas | `PYTHONUTF8=1 python3 -B scripts/phase29_constraint_synthesis.py` | **PASS** — `14,855` exact assertions (`0` floats, `0` failures), `215` barrier records (`BA-01`–`BA-215`) |
| Portal strict check | `PYTHONUTF8=1 python3 -B scripts/portal.py check --strict` | **PASS** — `621` registered results (`GF-402`–`GF-441` added), `410` Markdown files, links, anchors, identifiers, topics, and figures |
| Public site strict build | `PYTHONUTF8=1 python3 -B scripts/site.py build --strict --out /tmp/p46-site-check` | **PASS** — `39` files written, zero private-path/host/port leaks (temp dir deleted) |
| Archived manuscript release check | `PYTHONUTF8=1 python3 -B papers/check_release.py` | **PASS** — verified source companions and SHA-256 for `15` archived manuscripts |

## 3. Phase 46 Exact Python Verifiers (`python3` and `python3 -O`)

All 11 Phase 46 scripts and both candidate manuscript checkers ran on Hail under BOTH `PYTHONUTF8=1 python3 -B` and `PYTHONUTF8=1 python3 -B -O`. Every script exited `0` in both modes, uses zero runtime floats and zero `assert` statements, and produced byte-identical stdout across modes (with the single documented exception of the interpreter-mode banner line in `phase46_a_alternative_sonnet.py`):

| Script | Modes | Result |
| --- | --- | --- |
| `scripts/phase46_s0_audit_sol.py` | `python3` & `python3 -O` | **PASS**, byte-identical — all 9 Phase 45 families pass bounded exact replay |
| `scripts/phase46_s0_hexagon_audit_sol.py` | `python3` & `python3 -O` | **PASS**, byte-identical — 32 finite slabs, shifts through 383 (5 wrapped, 378 unwrapped) |
| `scripts/phase46_a_digit_recurrence_sol.py` | `python3` & `python3 -O` | **PASS**, byte-identical — `BC-30`, `BC-28` (incl. 800-digit `E_3` check), LP duals & return predicates |
| `scripts/phase46_a_alternative_sonnet.py` | `python3` & `python3 -O` | **PASS** (`4,662,959` exact checks, identical except printed interpreter-mode line) |
| `scripts/phase46_bc_stoneham_transfer_sol.py` | `python3` & `python3 -O` | **PASS**, byte-identical — transfer inequalities, literal gap intervals, level-8 joint histogram & carry replay |
| `scripts/phase46_de_log_order_sol.py` | `python3` & `python3 -O` | **PASS**, byte-identical — resets, `×53`/`×89` lifts, 7-conclusion catalog & representation windows |
| `scripts/phase46_fg_partitions_lambert_general_sol.py` | `python3` & `python3 -O` | **PASS**, byte-identical — partition bounds, binary period-2 depth-7 replay, theta core `90,040,545`, Markov discrepancy `23/56` |
| `scripts/phase46_o_external_problems_sol.py` | `python3` & `python3 -O` | **PASS**, byte-identical — `#68`/`#264`, `#257`, `#406` automaton, Mahler equivalence |
| `scripts/phase46_wildcard_sol.py` | `python3` & `python3 -O` | **PASS**, byte-identical — `127` thin-grid primal/dual certificates, `4` exact periodic packet certificates |
| `scripts/phase46_wildcard_sonnet.py` | `python3` & `python3 -O` | **PASS**, byte-identical — `4,197` finite checks on Borel discrepancy atlas & real-line image |
| `scripts/phase46_w3_escalation_sol.py` | `python3` & `python3 -O` | **PASS**, byte-identical — multi-radix Stoneham, 512 ternary pair languages, 56 Cantor cells, `×7` & `1 -> K` lifts, `E_3`/`E_b^3` power radices |
| `papers/candidate-n-cross-radix-stoneham-v1/independent_check.py` | `python3` & `python3 -O` | **PASS**, byte-identical — `314,643` assertions |
| `papers/candidate-m-polynomial-phase-v2/independent_check.py` | `python3` & `python3 -O` | **PASS**, byte-identical — `83,886` assertions |

## 4. Candidate Manuscript PDF Digests

| Package | Pages | Bytes | SHA-256 |
| --- | ---: | ---: | --- |
| `papers/candidate-n-cross-radix-stoneham-v1/paper.pdf` | 13 | 484,716 | `f08dba572e750ecce496af0a025756c2b15c70e7ab4e05563ffd59c43c007999` |
| `papers/candidate-m-polynomial-phase-v2/paper.pdf` | 17 | 558,425 | `458e248470c1cd31ab08724b00174a3d334d60acdfcdcfd8c1a3773dbf1930b5` |

## 5. GitHub Actions CI Receipts (`375876f9d8ed1896489c7ac5085f5898d0f9bbff`)

| Workflow | Run ID | Status | Conclusion | Duration (UTC) |
| --- | --- | --- | --- | --- |
| `Lean verification` | `47415061203` | `completed` | **`success`** | `2026-12-04T20:05:51Z` → `2026-12-04T20:28:37Z` (`22m 46s`) |
| `Manuscript verification` | `47415061323` | `completed` | **`success`** | `2026-12-04T20:05:51Z` → `2026-12-04T20:07:59Z` (`2m 08s`) |

## 6. Live Hail Arithmetic Research Explorer Health & Non-Interference

Verified after the full gate completed:

- `systemctl --user is-active arithmetic-research-explorer.service` → `active`
- `GET /api/v1/health` → `{"status": "ok", "api_version": 1, "source_read_only": true, "requests_enabled": false}`
- `GET /api/v1/certificates?limit=1` → `total: 61065`, `data_root_status: "available"`, `unavailable_databases: []`
- `/home/eldernos/NormalitySearch/` file timestamps unchanged (`Dec 3 13:18`–`15:57`), zero SQLite WAL/SHM/journal sidecars created.
- `~/phase38-full-gate` working tree clean (`git status --short` empty).

## 7. Cross-Provider Adversarial Review Summary (`R1`–`R8`)

All eight cross-provider reviews (`R1`–`R8`) completed with every Critical and Moderate finding (and all actionable Minor findings) repaired and re-verified prior to commit `375876f9d8ed1896489c7ac5085f5898d0f9bbff`:

- `R1` ([r1-review-abcdew1-sonnet.md](r1-review-abcdew1-sonnet.md)): `W1-A`, `W1-BC`, `W1-DE`, `W1-W1` — Accept (0 Critical, 0 Moderate; Minor items closed in `e3f0cd6`).
- `R2` ([r2-review-p2-w2-sol.md](r2-review-p2-w2-sol.md)): `W1-P2`, `W1-W2` — Revisions completed in `74ee4a5`.
- `R3` ([r3-review-fgos0-sonnet.md](r3-review-fgos0-sonnet.md)): `W1-FG`, `W1-O`, `S0-Audit`, `S0-Hexagon` — Pass (0 Critical, 3 Moderate; `M-2`/`M-3`/Minor closed in `e3f0cd6`; `M-1` `GF-385` wording closed across registry and surveys in `a9df02e` & `8df4250`).
- `R4` ([r4-review-aalt-sol.md](r4-review-aalt-sol.md)): `W1-A-Alternative` — All 3 Critical and all Moderate/Minor findings closed in `3a94830`.
- `R5` ([r5-review-lean-sonnet.md](r5-review-lean-sonnet.md)): `CrossRadixStoneham.lean` & `DigitRecurrenceConsolidation.lean` — Accept as kernel-verified at stated scopes (`M1` coverage-map update closed in `a9df02e`).
- `R6` ([r6-review-t234-sonnet.md](r6-review-t234-sonnet.md)): `W2-T234` occurrence engine & scratch workflow — Accept with 3 Moderate follow-ups (all closed in `6bfa398`).
- `R7` ([r7-review-p1-manuscripts-sol.md](r7-review-p1-manuscripts-sol.md)): Candidate N, Candidate M v2, `CANDIDATES.md`, P1 notes — All 8 Moderate and all Minor findings closed and both PDFs rebuilt on Hail in `e9bb4bd`.
- `R8` ([r8-review-w3-sonnet.md](r8-review-w3-sonnet.md)): Wave III escalation — Accept (0 Critical, 0 Moderate; all 6 Minor items closed in `43f6584`).

*Cross-provider AI review is not independent human peer review.*
