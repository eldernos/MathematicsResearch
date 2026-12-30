# Phase 99 · Final-Lock Hail Verification Receipt

- **Date (UTC):** 2026-12-30
- **Branch:** `research/phase-99-trace-geometry`
- **Dispatch commit:** `ef980039ddc9ba6355cbdf17fb016039bec28827` (tree `bd793c60495c29743331d3bc0a0662c9e31049bd`; parent Phase 98 receipt `c6f2d20bc2556c0b878c7ab413f9f6dca94cfe67`, tree `f06bb08d0767d0e9b973001bf6006f860db1d8d3`)
- **Running-review snapshot `S`:** `ea1d19e4d43052d18dd805098c21141f8f3acc82` (tree `a1e79bae614daffafcc04c3b0c8eef8e213700d4`)
- **Verified proof-index lock `C`:** `09aa744a0222be9d4171aa56b0ba14e2a1174f65` (tree `2b02786d4d026beaea2f4f38e23e7a4a75b47805`)
- **Lock delta (`S..C`):** `4` permitted lock files (`docs/engine/proof/README.md`, `docs/engine/proof/rules.json`, `docs/engine/proof/sources.json`, `scripts/arithmetic_engine/proof_index.py`; `scripts/test_proof_index.py` already held the matching counts `1026 / 384 / 7586`)
- **Public proof-index manifest SHA-256:** `bb59e8a437e5863324c2a3184fa57b0c0f74798f608920951075b9d2eab0e849`
- **Execution environment (remote Linux build server `Hail`, clean full-history detached checkout at exact `C`):**
  - Kernel: `Linux 7.0.0-56-generic #56-Ubuntu SMP PREEMPT_DYNAMIC x86_64 GNU/Linux`
  - Lean / Mathlib: `leanprover/lean4:v4.36.0` (`Lean 4.36.0`, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, `Lake 5.0.0-src+611c117`, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`)
  - Python: `Python 3.14.4`
  - Node.js: `v24.22.1`
  - Chrome: `Google Chrome 159.0.8154.112`
  - Release tags present in full-history clone: `21` tags (`0` modified)
  - Working tree status before and after verification: `0` dirty files (`clean`)

*Standing disclaimers:* Finite computational checks certify only their stated finite inputs. Lean 4 kernel checking and cross-model automated review are not independent human peer review. AI Track screening is not peer review. Active publication remains deliberately deferred through the Phase 100 freeze decision.

---

## 1. Failure & Repair Recorded Before Final Lock `C`

During the first full-lock Hail run at an earlier candidate lock (`fed5525d`, against snapshot `18e50e96`), all Lean builds, `Audit.lean`, `leanchecker` replays, and paper verifiers passed, while two documentation/test gates failed:
1. `docs:tools-doc` and `test_site.py` (`test_tools_source_is_valid_and_markdown_is_current`) reported `docs/tools.md` stale after the registry updates.
2. `test_benchmarks.py` (5 legacy assertions on `BC-29`, `BC-34`, `BC-40`) and `test_classical_snapshot.py` (1 assertion in `phase38_classical_scan_sonnet.py`) still hardcoded pre-Phase-99 `evidence = "lean+paper"` for the six constants (`BC-27`, `BC-28`, `BC-29`, `BC-30`, `BC-34`, `BC-40`) whose entry-level `evidence` labels were aligned downward to `"paper"` (with zero mathematical status changes) following the two-reader Phase 99 `ChangeLedger.md` downgrades of `GF-02/03/04/12` and `CC-46`. In addition, `node` was not on the default non-interactive `PATH`, causing 5 JS tests to skip.

Following `docs/phase99-dispatch.md` § I (no substitute tree), `docs/tools.md` was regenerated via `python3 scripts/site.py tools-doc`, the six benchmark evidence-label test expectations were updated in `cf0c9f01` (preserving all schema validation rules and zero mathematical status changes), running review Snapshot `S` was rebuilt (`ea1d19e4`), Proof Lock `C` was refreshed (`09aa744a`), and the **entire** final-lock Hail gate below — including `scripts/owner_replay.sh` and `node v24.22.1` on `PATH` — was re-executed from scratch on the exact final Lock `C`.

---

## 2. Exact Final-Lock Verification Matrix (Detached at `C = 09aa744a0222be9d4171aa56b0ba14e2a1174f65`)

| Gate / Command | Exit | Duration / Scope | Key Result / SHA-256 Digest |
| --- | ---: | --- | --- |
| `python3 -B scripts/refresh_proof_sources.py check . --snapshot ea1d19e4... --only-lock-diff` | `0` | Instant | `state = "verified"`, `1,026` results, `384` barriers, `7,586` declarations, `1,670` notes, `50` BC / `27` BF / `15` EOP / `28` OB / `45` EA |
| `python3 -B scripts/lean_units.py check` | `0` | Instant | `486` modules in `7` acyclic units; `lakefile.toml`, entry modules, and unit audits current and divide `Audit.lean` (`Phases 73–99`, `137` integrated modules, `11,025` declarations) exactly |
| `VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache` | `0` | `3,476 s` wall | **`PASS = 541`, `FAIL = 0`, `SKIP = 0`** (`501` optional phase verifiers excluded by default without `--include-verifiers`; all Phase 99 verifiers replayed separately below). Log SHA-256: `5fc2443c5e2f84b52f6b881e2a3819b4702cab8bdc23e033cdd12c832f4d5268` |
| Strict `lake env lean -DwarningAsError=true` + individual `lake env leanchecker -v` on all 5 Phase 99 Lean modules (`Phase99StrictHalf`, `Phase99WeylSteering`, `Phase99MixedTraces`, `Phase99OppositeNorms`, `Phase99PrintClosure`) | `0` | All `5` modules | `0` warnings, `0` `sorry`/`admit`, standard axioms `[propext, Classical.choice, Quot.sound]` only across `258` indexed public / `1,108` total audited constants. Log SHA-256: `8b5c173fd3d196f8119c4ac383bde6a8e004c6d58ff5afdf7f15146c427b578b` |
| `bash scripts/owner_replay.sh --expected-rev 09aa744a0222be9d4171aa56b0ba14e2a1174f65 --run-negative-fixtures --out-dir /tmp/p99-owner-out` | `0` | `1,140.612 s` total (`665.053 s` build, `3.689 s` consumer, `435.181 s` kernel, `22.323 s` fixtures) | **`Selected formal claims only — PASS`**: `37/37` independent type comparisons PASS (definitional equality), `122/122` project modules individually replayed by `leanchecker -v`, `[propext, Classical.choice, Quot.sound]` only, `10/10` negative fixtures REJECTED (`exit 1`). `report.json` SHA-256: `2460e52684cbfd9e45e9af34df1423f1d0f6252263a7b63b98b6d7bffde67144`; `report.txt` SHA-256: `b57b27f4fbdb896e2f25b5fdc756a0a1e93d44618b78e20545d9492473811202` |
| `python3 -B -m unittest discover -s scripts -p "test_*.py" -v` | `0` | `798.479 s` (`800 s` wall) | **`Ran 1184 tests — OK` (`0` failures, `0` errors, `0` skipped tests)** with `node v24.22.1` on `PATH`. Log SHA-256: `ffe959acdab48f68bf6311ce23e6354b9146d7c2a9604ed47f13d7240c1917e6` |
| `python3 -B scripts/figures/build.py --check` | `0` | `34` figure variants | All `34` figure variants and data files current |
| `python3 -B scripts/portal.py check --strict --require-blurbs` | `0` | `1,026` results, `686` MD files | `0` errors; `8` inherited pre-Phase-98 warnings (`GF-483/529/543/549/557/558/559` `lean+paper` without `inputs`; `GF-526` `companion_floor_carry`) |
| `python3 -B scripts/reader_digest.py check --strict --on-disk` | `0` | `1,026` blurbs, `74` pages | `1,026` with blurb, `0` pending; largest `docs/digest/phases-2.md` (`194,502` B / `204,800` B budget); total `4,661,996` B |
| `python3 -B scripts/phase29_constraint_synthesis.py` | `0` | `651 ms` | `22,237` exact assertions (`0` floats, `0` failures); `384` barrier records across `5` categories (`139 / 152 / 38 / 46 / 9`) |
| `python3 -B scripts/phase38_validate_inventory.py` | `0` | `1,026 / 1,026` | Coverage `1,026/1,026`, graph `809` nodes, `634` edges, `384/384` barriers, `45/45` expansions |
| `python3 -B scripts/check_external_inputs.py --online` | `0` | Live arXiv API | `43` registered sources (`+0` new unrefereed inputs in Phase 99), `26` non-published (`kalisch-2026` v2 and `borwein-bradley-zeta21` retained pending direct comparison; see `reviews/phase99/ExternalInputs.md`) |
| `python3 -B scripts/site.py build --strict` + `scripts/site_acceptance.py` + Chrome `320px` & static no-JS checks | `0` | `3,028` files | `reader/coverage/reach/constants/tex/weight/sources/counts: ok`; Chrome `320px` DOM `20,249` B & PNG `71,476` B; static no-JS HTML verified (`index.html` `1,163` words < `1,400`, `gf-717`, `gf-722`) |
| Double-clean `python3 -B scripts/reader_bundle.py --out ...` | `0` | `2` fresh builds | Byte-for-byte identical across both Hail runs (`3,030` files; `open.html` SHA-256 `15e7fdc0c52dfb61d5afe82a2ed4936f7877b1705a3a56b387fe9811ab26e4fc`) |
| Detached worktree at `S = ea1d19e4...`: `python3 -B review/build.py --check` | `0` | `1,929` commits | `review is current` (`Review.html` `6,795,075` B, `Review.pdf` `3,866,313` B) |

---

## 3. Isolated Scratch Verifier & Comparison Replays (`-I -B` and `-I -B -O`)

Every Phase 99 verifier and integration comparison script was executed under both `python3 -I -B` and `python3 -I -B -O`, yielding exit `0`, empty `stderr`, and byte-identical `stdout`:

| Target | Mode & Input | Expected / Output SHA-256 |
| --- | --- | --- |
| `notes/phase99/OppositeNorms/verify.py` (`GF-720`) | Isolated (`-I -B` & `-I -B -O`) | `7f891881d48507dec2500dacbd631009b3359f35f345c3cddfcbbd57e4cd5291` (`2,532` B LF) |
| `notes/phase99/TraceClassification/verify.py` (`GF-721`) | Isolated (`-I -B` & `-I -B -O`) | `4c3167edab238f9852ea833674b1243cab9e4f5d5d6f6f6466f1fdb0cb84acf8` (`871` B LF) |
| `notes/phase99/Coverage/check_priority.py` (Track G) | Detached G1-Supp baseline `983d1896...` (identical to `C`, `-I -B` & `-I -B -O`) | `e961f39a4913a5b2775e980e82e7fb8982c74dc2b8afba53b230b576c4df0551` (`20,215` B LF); `--self-test` (`10/10` mutations) `46855b2a9f9f1f93c19d110b981766a89acd6575986be30812f4a19a05871489` |
| `notes/phase99/Integration/inventory.py --candidate 09aa744a...` | `-I -B` vs `-I -B -O` identical | `ecfb456c3e931e07db3006125755c169979acb00fdadcc49de797a5abaaa5723` |
| `notes/phase99/Integration/reviewer_map.py 09aa744a... --base c6f2d20b...` | `7` pages (`-I -B` vs `-I -B -O` identical) | `README.md`: `18d7529857e6470b9c393b1f4931d2d341fc0c679c2d9abb72c5a4abdc7eef84` |
| `notes/phase99/Integration/reviewer_map.py 09aa744a... --base c4cac311...` | `59` pages (`-I -B` vs `-I -B -O` identical) | `README.md`: `8838a26404ebab2db99bf332197b90e3667fab51482d21ff7739b1f3b04a834d` |

---

## 4. Independent Cross-Family Review Trail

- **Blind problem-only first passes (branched from detached Phase 98 receipt `c6f2d20b`):** `reviews/phase99/C0-blind.md`, `reviews/phase99/C1-blind.md`, `reviews/phase99/D0-blind.md`, plus private `E0-blind.md` outside Git.
- **Cross-family adversarial reviews, formal Hail Lean audits & fresh operator replay (all `0 Blocker / 0 Major`):**
  - Track A (`GF-717`): `reviews/phase99/A-review.md` — `ACCEPT WITH MINOR NOTES` (`0/0/2`)
  - Track B (`GF-718`): `reviews/phase99/B-review.md` — `ACCEPT WITH MINOR NOTES` (`0/0/4`)
  - Track C (`GF-719`, `GF-720`): `reviews/phase99/C-review.md` → repaired `fdf96b25` → `reviews/phase99/C-recheck.md` — `ACCEPT WITH MINOR NOTES` (`0/0/2`, all `8` original findings closed)
  - Track D (`GF-721`, `BA-383`): `reviews/phase99/D-review.md` — `ACCEPT WITH MINOR NOTES` (`0/0/3`)
  - Track E (`GF-722`): `reviews/phase99/E-review.md` → repaired `9167291c` → `reviews/phase99/E-recheck.md` — `ACCEPT` (`0/0/0`, all `5` original findings closed)
  - Track F (`scripts/owner_replay.sh`, `BA-384`): `reviews/phase99/F-review.md` — `ACCEPT` (`0/0/0`, fresh operator replay on Hail at `0a3a0bac`: `37/37` type matches, `122` kernel replays, `10/10` negative fixtures)
  - Track G (`ChangeLedger.md`): Two-reader concurrence (`G1` + `reviews/phase99/G-review.md` + `G1-Supp`) across all `128` priority rows (`104` downgraded to `paper` preserving every Lean link, `24` retained, `97` pre-Phase-93 rows explicitly `unassessed`, `0` posted PDF errors)
  - Track H (private rehearsals outside Git): independent private audit `ACCEPT WITH MINOR NOTES` (`0/0/5`, `0` Git edits)

---

## 5. Hygiene, Privacy, Cleanup & Remote Boundary

- **Benchmark preservation:** All four permanent rosters (`50` BC / `27` BF / `15` EOP / `28` OB) retained with **zero mathematical status changes** (`registry_ids` updated only on `BC-01`, `BC-02`, `BC-04`; `11` historical `evidence` labels on `BC-27/28/29/30/34/40`, `BF-02/11/12/16`, and `EOP-03` aligned downward from `lean+paper` to `paper` solely to match the two-reader `ChangeLedger.md` downgrades).
- **Privacy & line-ending hygiene:** Cumulative audit across all outgoing Phase 99 commits (`c6f2d20b..R`) confirmed `0` local/host paths, `0` private directory or draft excerpts, and pure LF across all committed Phase 99 text blobs.
- **Hail cleanup:** Removed all temporary Hail staging directories, logs, bundles, and `/tmp/p99-*` artifacts and verified `NO_P99_IN_TMP=OK` and `NO_P99_IN_HOME=OK`.
- **Remote & publication boundary:** Only `research/phase-99-trace-geometry` is pushed to `origin`; `main` (`c4cac31130434e490ffc1970884824e136cd8652`), all `21` release tags, GitHub PRs (`0` open), and GitHub Pages remain untouched. Zero external uploads, submissions, or account actions were performed.
