# Phase 95 · Verification Receipt

- **Date:** 28 December 2026
- **Branch:** `research/phase-95-representation-order`
- **Parent Phase 94 receipt:** `d0402daebb20ddb8d9c2e33dbdec30315055187f` (tree `05cad4c440883247fd2d629b692f41ab2f495d0a`)
- **Dispatch base:** `a8d0fbcaef1298664b1b450fdec321ce885a53d5` (tree `f1d25620dd69f3dcc9b91d70a66bd8e7c4154b01`)
- **Integration commit:** `58165a6fd1a4ff8cafad185da981f3b5de26f337`
- **Running review snapshot `S`:** `6778c57b03b0bfe8b1ca5f35de31b0a6278be28e` (tree `ce9b8a403a43babacb0b92336a9f86036d5ccf77`)
- **Verified proof-index lock `C`:** `935260a174b7fea5488c3b09f8e253cdaaa763ac` (tree `1e78bc38bfcb2b1b0c2c56ff29fe61605fe83b4d`)
- **Build & test host:** Remote Linux build server `Hail` (clean detached checkout at `C`, `git status --short` = `0` before and after; temporary staging directories removed and verified absent after completion)
- **Toolchain on Hail:** `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`, `Python 3.14.4`, `Node.js v24.22.1`

*Standing disclaimers:* Finite computational checks certify only their stated finite inputs. Cross-model automated review and Lean kernel checking are not independent human peer review. AI Track screening is not peer review.

## 1. Summary of Verified Counts at Lock `C`

- **Registered results:** `997` (`+10`: `GF-684`–`GF-693`; `0` pending blurbs; `0` baseline blurb regressions across `987` pre-Phase-95 entries)
- **Barriers:** `371` (`+4`: `BA-368`–`BA-371`)
- **Lean 4 library:** `472` modules in `7` acyclic units (`+2`: `NormalityChecker.Phase95OrderIndex` and `NormalityChecker.Phase95Scheduler` in `NormalityLogSeries`), `7,010` indexed public theorems and lemmas (`+104` in manifest; `156` user-visible public / `500` total audited declarations across the two new modules), standard axioms only (`propext`, `Classical.choice`, `Quot.sound`)
- **Benchmarks:** `50` BC / `27` BF / `15` EOP / `28` OB (**zero benchmark status changes**)
- **Figures:** `15` figures (`30` light/dark SVG variants + PDFs + data files; Figure 14 alt text repaired; Figure 15 `representation-order-cost` added and visually verified)
- **Public alphaXiv records:** `20` distinct public records (`9` tagged + `11` in `docs/data/public-preprints.toml`), all live-verified HTTP 200 on 28 December 2026
- **External inputs:** `43` registered external sources (`26` unrefereed, `+0` new unrefereed external inputs in Phase 95), live-checked via `scripts/check_external_inputs.py --online` (exit `0`)

## 2. Clean Detached Hail Verification Commands & Results (at Lock `C`)

| Gate | Command | Result | Log / Artifact SHA-256 |
| --- | --- | --- | --- |
| Proof-index lock check | `python3 -B scripts/refresh_proof_sources.py check . --snapshot 6778c57b03b0bfe8b1ca5f35de31b0a6278be28e --only-lock-diff` | **PASS** (`state: verified`, 5 lock files only, 17 sources, 1,621 notes) | — |
| Kernel replay (`Phase95OrderIndex`) | `lake env leanchecker -v NormalityChecker.Phase95OrderIndex` | **PASS** (individual invocation, 0 errors) | `4348a371dcc61aa367d1bee1cbfbe0ae312047ca72fb612158c515d5416b66b9` |
| Kernel replay (`Phase95Scheduler`) | `lake env leanchecker -v NormalityChecker.Phase95Scheduler` | **PASS** (individual invocation, 0 errors) | `ba3ef1806c80616ed3ac5a718ee27643ed09c10a6e31cdb215c4bf3bdb90e490` |
| Axiom audit (`Audit.lean`) | `lake env lean Audit.lean` | **PASS** (`14,117` output lines, standard axioms only) | `680f8e53d214b9f74545b113f91b0b72ee92643a98289f4ed85634a59b874d18` |
| Full verification suite | `VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache` | **PASS** (`527/527` tasks PASS, `0` FAIL, `1,794 s`) | `ff0288eb148166a6b2d500f540301a328d97411b12944e26affe634019cce1ca` |
| Full Python unit tests | `python3 -B -m unittest discover -s scripts -p "test_*.py"` | **PASS** (`1,184/1,184 OK`, `0` failures, `0` errors, `0` skips, `775.743 s`) | `f814f80ef25d0e94f95a623e121f8ee08d76035befef4aba95ede1a4e58e7d49` |
| Figures check | `python3 -B scripts/figures/build.py --check` | **PASS** (`30` figure variants and data current) | — |
| Portal strict check | `python3 -B scripts/portal.py check --strict --require-blurbs` | **PASS** (`997` results, `681` Markdown files, `8` inherited pre-Phase-95 warnings, `0` new warnings) | `e0571011c488fbe5d270aad34b7f3df09ba6fb9c090e53ffb5a09f8adb574f59` |
| Digest strict check | `python3 -B scripts/reader_digest.py check --strict --on-disk` | **PASS** (`997/997` blurbs, `0` pending, `73` pages, largest `195,182` B < `204,800` B) | — |
| Blurb fingerprint check | `python3 -B scripts/reader_schema.py fingerprint --check notes/phase95/Integration/baseline-blurbs.tsv` | **PASS** (`0` problems across `987` frozen blurbs) | — |
| Lean build units check | `python3 -B scripts/lean_units.py check` | **PASS** (`472` modules in `7` acyclic units, `Audit.lean` exact partition) | — |
| Phase 29 synthesis | `python3 -B scripts/phase29_constraint_synthesis.py` | **PASS** (`21,702` exact assertions, `0` floats, `0` failures, `566 ms`) | — |
| Phase 38 inventory | `python3 -B scripts/phase38_validate_inventory.py` | **PASS** (`997/997` coverage, `796` nodes, `634` edges, `371/371` barriers) | — |
| Running review check (at `S`) | `python3 -B review/build.py --check` (detached worktree at `S`) | **PASS** (`review is current`, `1,796` commits) | — |
| Strict site & acceptance | `python3 -B scripts/site.py build --strict --out /tmp/p95-site && python3 -B scripts/site_acceptance.py /tmp/p95-site` | **PASS** (`2,904` files, all 8 checks `ok`: `reader`, `coverage`, `reach`, `constants`, `tex`, `weight`, `sources`, `counts`) | `0496947c7f1bb080b8f493a5f45873070a64c5c4ea256f0ce26823087dca11de` |
| Double-clean offline reader | Two clean runs of `python3 -B scripts/reader_bundle.py` | **PASS** (`2,906` files, byte-identical directory hash `ebdaf3acb6f2aaa7d646df03bf68d9eb32149e6f656a2dea8e7ad219d7cbe772`) | — |
| 320px viewport audit | Playwright Chromium (`320x700`, `js=true` & `js=false`, 8 key pages) | **PASS** (`16/16` checks, `0 px` horizontal overflow, `0` page errors) | `1d4c1775251c0f3cca552782ca2bf1ec29bd8834ccda07e019f9d0282aca76ca` |
| Incremental reviewer map | `python3 -I -B` & `-I -B -O` `reviewer_map.py --base d0402dae 935260a1` | **PASS** (`4` pages, byte-identical `63f1f256a7148a6c6873f9b7cdffe9c75c1722a19d3381dffa29be5289810b36`) | — |
| Cumulative reviewer map | `python3 -I -B` & `-I -B -O` `reviewer_map.py --base c4cac311 935260a1` | **PASS** (`41` pages, byte-identical `ab3c3ec284ff27ed7de9cb373b0f7ed7775435a7968e278319840e3924389314`) | — |

## 3. Isolated Phase 95 Python Verifiers (Fresh Scratch Dirs, `-I -B` & `-I -B -O`)

All 11 verifiers ran on Hail in isolated temporary directories under both `python3 -I -B` and `python3 -I -B -O`, producing empty `stderr` and byte-for-byte identical output matching each committed `expected.txt`:

| Verifier | Bytes | Exact Output SHA-256 |
| --- | ---: | --- |
| `notes/phase95/Index/verify.py` | 810 | `064a72135f8a20b0a5f67620ff0fb56800cd80c86f41923bc5a77c1165b826c9` |
| `notes/phase95/Order/verify.py` | 473 | `94a861a004b4bae7438758301748cce670f234e6d30125d102edef2af42eba81` |
| `notes/phase95/Order/Effective/verify.py` | 502 | `f280f65fbc13efc6fd9d7cc3af7003024caddb608320a0776c9c259cf05d2a5a` |
| `notes/phase95/Hidden/verify.py` | 440 | `53b7aec8f7bc1f8be89e408923bfbc2f4bd15053e8b7d62187f034a4ae3f4eb2` |
| `notes/phase95/Hidden/Extensions/verify.py` | 588 | `8239700d625afddf9720d5a612910bee22d633d60aec42c233706aa0a3aa5a83` |
| `notes/phase95/Critical/verify.py` | 689 | `bf30fb17ac20371b2f771f5d6b374e20981825c578fa657e931d96791a8df6f1` |
| `notes/phase95/Fluctuations/verify.py` | 37,173 | `9443a5b59c49d6318e6fa138319a33afc442641a354b0c6f01566f52dd6c3980` |
| `notes/phase95/Coupled/verify.py` | 5,029 | `80f9e1d006a887655b5fb17c08789adc36de356600a85a69bce8f66dde5debd6` |
| `notes/phase95/Binary/verify.py` | 1,441 | `c67a5ade0ecd861ddddf67083ebf411d02ca9cc3fefe71ea156bdf6506f17db0` |
| `notes/phase95/Periods/verify.py` | 579 | `c31f144f0aa19d4c5916220d7d8573a1a11110916a7bf7281e25c70f5eb4966f` |
| `notes/phase95/Integration/inventory.py` | 11,143 | `9e9d28549ce8f9e8319141bedfbf92adf01f948e105b30ebdfda3ffcd9593fac` |

## 4. Merge-Tree, Remote, Privacy & Hygiene Checks

- **Read-only merge-tree (`origin/main..C`):** clean merge tree `1e78bc38bfcb2b1b0c2c56ff29fe61605fe83b4d` (exit `0`, `2` commits unique to `main`, `263` unique to Phase 95; `670` files changed).
- **Read-only merge-tree (`d0402dae..C`):** clean fast-forward merge tree `1e78bc38bfcb2b1b0c2c56ff29fe61605fe83b4d` (exit `0`, `0` behind / `36` commits ahead; `131` files changed).
- **Remote & PR state prior to push:** `origin/main` unchanged at `c4cac31130434e490ffc1970884824e136cd8652`, `40` remote tag refs (`21` tag names), `0` open PRs, GitHub Pages serving `main` untouched.
- **Full history privacy audit (`d0402dae..C`):** `0` hits for private notes, local home directories, or external delivery paths.
- **Receipt commit scope:** adds only `reviews/phase95/Verification.md` (pure LF, `0` CR bytes) on top of Lock `C`.
