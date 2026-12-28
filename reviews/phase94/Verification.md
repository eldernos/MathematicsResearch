# Phase 94 · Hail Verification Receipt

Verified cleanly on the remote Linux build and test server **Hail** (`Lean 4.36.0`, `Python 3.14.4`, `Node v24.22.1`, full-history detached checkout) on **28 December 2026**.

## 1. Exact Revision Pins

| Pin | Commit SHA | Tree SHA |
| --- | --- | --- |
| Phase 94 dispatch (`research/phase-94-dispatch`) | `42d477798221d332b017fc03dbfe5cdf68801013` | `0a9c6e50cb0bfd82e3e624951fe264815c49b884` |
| Phase 93 receipt (comparison base) | `a871c08d0b1db12933536debbfd81c385c69e1a4` | `da5e9ab461600eeab2aaa8bd0902a7cad58dde99` |
| Remote `origin/main` (untouched) | `c4cac31130434e490ffc1970884824e136cd8652` | `bd37fb7d28c51ec5245b4f74fad2ec22cd55d83b` |
| Cumulative merge base with `origin/main` | `75c0243a559623b3b23e68ced9c41fbc029798be` | `bd37fb7d28c51ec5245b4f74fad2ec22cd55d83b` |
| Phase 94 integration commit | `867cbd21cab2a9481b703715c48b2aac147b3d63` | — |
| Phase 94 reviewed snapshot `S` | `707ff03ee4dee4bb0d885b6ad7a155c7d22bc992` | `589dfb479acc9d9850e8ab976d1ab2be5e785637` |
| Phase 94 proof-source lock `C` (verified) | `52369fd811755207488d4846228cd7d1b7175031` | `912e98177cfa996e9be2553ac801f93419a9375a` |

- **Detached working tree status:** `git status --short` was empty (`0` paths) both **before** and **after** the entire Hail verification suite.
- **Read-only merge-tree probes:** `git merge-tree --write-tree` from both `origin/main` (`c4cac311`) and the Phase 93 receipt (`a871c08d`) against lock `C` (`52369fd8`) exited `0` with zero conflicts, producing tree `912e98177cfa996e9be2553ac801f93419a9375a` (pure fast-forward).

## 2. Primary Verification Commands & Results (at Lock `C`)

| Command | Result | Timing | Log SHA-256 |
| --- | --- | ---: | --- |
| `python3 scripts/refresh_proof_sources.py check . --snapshot 707ff03ee4dee4bb0d885b6ad7a155c7d22bc992 --only-lock-diff` | **VERIFIED** (exact 5 permitted lock files: `docs/engine/proof/README.md`, `docs/engine/proof/rules.json`, `docs/engine/proof/sources.json`, `scripts/arithmetic_engine/proof_index.py`, `scripts/test_proof_index.py`; `notes=1607`, `sources=17`, `result=987`, `barrier=367`, `constant=50`, `family=27`, `problem=15`, `occurrence=28`, `expansion=45`, `declaration=6906`, `public_manifest=8b28fe0099293f76ccd1e7dac202fc0e841159f7b8e11b0dc3bbf0f9cf1823c7`) | < 1s | `98b908ee00850a0f4f64e83a8c057e76465a100afb4de629dd7878eb9706ee78` |
| `lake env leanchecker -v NormalityChecker.Phase94FourierLower NormalityChecker.Phase94FourierRange` | **PASS** (both new Phase 94 modules replayed independently; `0` errors) | < 5s | `5028c036411cfaab439e77cf329d418fb3a5205e9d513f77ed020a5e831f208f` |
| `lake env lean Audit.lean` | **PASS** (all 121 Phase 73–94 modules audited; standard axioms `propext`, `Classical.choice`, `Quot.sound` only; `0` `sorry`, `0` `native_decide`) | < 15s | `2e8979a34f2c64607fd8c24152b73d9f242797023083b92a877f7e4c32e7c643` |
| `VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache` | **525 / 525 PASS, 0 FAIL, 0 SKIP** (`lean: 476` incl. **471** individual Lean kernel replays, `papers: 40` incl. 30 paper Python checks & `papers:release` 1.812s, `docs: 8`, `python:unittest` 914.075s; optional historical jobs: none skipped) | 2,266s wall | `a8250d816cdf6d19209cd35fc490c5e167f829698298b6879ce563dd66b3ca39` |
| `python3 -B -m unittest discover -s scripts -p "test_*.py"` (with `Node v24.22.1` on `PATH`) | **Ran 1,184 tests — OK (0 failures, 0 errors, 0 skips)** | 903.312s | `a03a0dd21ae93bbd54e75de40f48a4ce9346912232db020384e47bd3e2bb96da` |
| `lake build` + `NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean` | **9,604** jobs built cleanly; **470** modules in `7` acyclic units; **6,906** indexed public theorems & lemmas (`+107` indexed public theorems/lemmas; `131` public / `334` total declarations audited across `Phase94FourierLower` & `Phase94FourierRange`) | — | — |

- **Elimination of Phase 93's 5 `unittest` skips:** Adding Hail's `Node v24.22.1` binary directory to `PATH` enabled all five `node`-guarded browser/JS tests (`test_catalogue.py`, `test_explorer_ui.py` × 2, `test_reference.py`, `test_site.py`), executing all **1,184 / 1,184** tests with **`0` skips**.

## 3. Isolated Phase 94 Python Verifiers (Hail, `-I -B` and `-I -B -O`)

All ten Phase 94 research verifiers plus `notes/phase94/Integration/inventory.py` ran on Hail in isolated temporary directories with empty stderr, exit status `0`, and byte-identical output across `python3 -I -B`, `python3 -I -B -O`, and their committed LF fixtures (with deliberate corruption rejections verified in each package's independent cross-family review):

| Package | Script | Bytes | Stdout SHA-256 | Fixture |
| --- | --- | ---: | --- | --- |
| A1 (`Fourier/Lower`) | `notes/phase94/Fourier/Lower/verify.py` | 356 | `1335ff20d9d8cd7d67fda68c4669c8615455a041c1e4075467fe250fe50532fe` | `expected.txt` (exact) |
| A2 (`Fourier/Upper`) | `notes/phase94/Fourier/Upper/verify.py` | 813 | `7cb00dd63f0f3df471e7be8d7fa0699e709d3b43994590c84588ba14f3fc5c69` | `expected.txt` (exact) |
| A3 (`Fourier/Boundary`) | `notes/phase94/Fourier/Boundary/verify.py` | 1,044 | `e9edf2371a86cc97de0efaed4d77967322e1a302e732c4536801b810bd5685e5` | `expected.txt` (exact) |
| B (`Typicality`) | `notes/phase94/Typicality/verify.py` | 416 | `02578e4c2ff62a1284b6d7c005ee653c465b342b3e15591a1d1d9f42aee71c65` | `expected.txt` (exact) |
| C (`Structure`) | `notes/phase94/Structure/verify.py` | 1,754 | `77b967c7a737fe1dcfc0fcd198934e6e03967c063789f0922f238e651a6af1bb` | `expected.txt` (exact) |
| D (`FirstFailure`) | `notes/phase94/FirstFailure/verify.py` | 9,184 | `337d9cc887b03f7da57f8f531fdaf3c374a529a1d7cd71d2fc1c887830de90df` | `expected.txt` (exact) |
| E (`Periods`) | `notes/phase94/Periods/verify.py` | 389 | `818d17d08d8f29cf5f106cb99a145724f4113879de330db2e5396623242dafde` | `expected.txt` (exact) |
| F (`Coupled`) | `notes/phase94/Coupled/verify.py` | 1,863 | `d1f728ca0ea26d41ab67654bf80a61027776b765ca32fc1fbcedee30c8558d55` | `expected.txt` (exact) |
| G1 (`Binary`) | `notes/phase94/Binary/verify.py` | 1,079 | `5a288abbb3ee19767ed2f6dd89fb9a929e3ef458f56deeb3113120e978a570fb` | `expected.txt` (exact) |
| G2 (`Primes`) | `notes/phase94/Primes/verify.py` | 3,561 | `08c5b63cdb69842aefbd63425cb94173a871ed220e4fadf804118b2505b367cc` | `expected.txt` (exact) |
| Integration (`inventory.py`) | `notes/phase94/Integration/inventory.py` | 9,897 | `43a52bf1a350689d...` (`-I -B` = `-I -B -O` byte-identical on Hail) | exact |

## 4. Portal, Site, Figures, Reader Harness, Atlas & Inventory Gates

- **`scripts/lean_units.py check`:** `470` modules in `7` acyclic units (`Phase94FourierLower` and `Phase94FourierRange` in `NormalityLogSeries`); `lakefile.toml`, entry modules, and unit audits current and divide `Audit.lean` exactly.
- **`scripts/figures/build.py --check`:** `28` figure variants and their data are current (including Figure 14 `fourier-decay-phase-diagram`, light/dark SVGs, CSV, and Hail Chrome PDF visually inspected at 150 DPI with zero overlap or clipping).
- **`scripts/portal.py check --strict --require-blurbs`:** `987` registered results (`+10`: `GF-674`–`GF-683`), `680` Markdown files, links, anchors, identifiers, topics, and figures verified; **exact 8 inherited registry warnings** (`GF-483`, `GF-529`, `GF-543`, `GF-549`, `GF-557`, `GF-558`, `GF-559` `lean+paper without inputs`; `GF-526` `companion_floor_carry`), **`0` new warnings**.
- **`scripts/reader_digest.py check --strict --on-disk`:** `987` results, `987` with a blurb, `0` pending; `73` pages, largest `docs/digest/phases-2.md` (`195,182` bytes <= `204,800` budget; total `4,463,493` bytes).
- **`scripts/reader_schema.py fingerprint --check notes/phase94/Integration/baseline-blurbs.tsv`:** `0` problems (all `977` pre-Phase-94 blurbs unchanged).
- **`scripts/phase29_constraint_synthesis.py`:** `21,537` `[exact]` assertions, `367` barriers across 5 categories (`+4`: `BA-364`–`BA-367`), `0` floats, `0` failures (`718 ms`, log SHA-256 `46598c58d2f923372d67abec0b7e6853abe31e9f8bead728da6e5fe730bfa2d4`).
- **`scripts/phase38_validate_inventory.py`:** `OK: coverage 987/987`, graph schema (`792` nodes, `634` edges, `367/367` barriers, `45/45` expansions; log SHA-256 `8fbcf9b2eb01db40963bc1f2530bb57f1c08d5ea11f42e6b5ba5f02a14c53318`).
- **`README.md` byte budget:** `62,145` bytes (`< 64,000` byte contract).
- **`review/build.py --check`:** Passed `review is current` at reviewed snapshot `S = 707ff03ee4dee4bb0d885b6ad7a155c7d22bc992` (`1,759` commits in `review/commits.tsv`, `Review.html` `6,321,948` bytes + `Review.pdf` rebuilt cleanly).
- **`scripts/site.py build --strict` + `scripts/site_acceptance.py`:** `Wrote 2,865 files`; **8/8 OK** (`reader`, `coverage`, `reach`, `constants`, `tex`, `weight`, `sources`, `counts`).
- **Double-clean `scripts/reader_bundle.py` & 320px Chromium harness:** `diff -rq` byte-identical across two clean builds on Hail (`2,867` files); Playwright Chromium offline at `320×640` viewport passed with `overflow=false` and `pageerrors=0` for both `javaScriptEnabled=true` and `javaScriptEnabled=false` across home, search, and detail routes (and all five `node`-based search/navigation unit tests passed in `unittest`).
- **`notes/phase94/Integration/reviewer_map.py` (`-I -B` and `-I -B -O` byte-identical on Hail and locally):** Exported `38` reviewer pages vs `origin/main` (`c4cac311`) and `4` reviewer pages since Phase 93 receipt (`a871c08d`); confirmed **zero** benchmark status changes across all four permanent rosters (`BC` 50, `BF` 27, `EOP` 15, `OB` 28).
- **External-input check (`scripts/check_external_inputs.py --online`):** Executed live on 28 December 2026 (exit 0; 43 registered sources including new `openai-strong-bsd-2026` marked `unrefereed-claim` at commit `0364b3e0`, 26 unrefereed preprints/claims; recorded in `reviews/phase94/ExternalInputs.md`).

## 5. Review Repairs, Operational Notes & Disclaimers

- **Review repairs closed before snapshot `S` (all 11 packages independently accepted with `0 Blocker / 0 Major`):**
  - Package A3 (`Fourier/Boundary`): `A3-review.md` caught 1 Blocker + 2 Majors (Theorem 3.3(2) spectral overlap, gap/tail window); repaired and accepted in `A3-recheck.md` (`0/0/7`).
  - Package B (`Typicality`): `B-review.md` caught 1 Major (dropped near-pair term `4QN^2E/(H mu^2)` in `Selection.md`); repaired with regression checks and accepted in `B-recheck.md` (`ACCEPT`, `0/0/0`).
  - Package C (`Structure`): `C-review.md` caught 2 Blockers + 6 Majors; repaired, rechecked (`C-recheck.md`: `0/4/6`), repaired in Pass 2, and signed off in `C-signoff.md` (`0/0/1`).
  - Packages A1/A2 (`A1A2-review.md`: `0/0/2`), D (`D-review.md`: `ACCEPT 0/0/0`), E (`E-review.md`: `0/0/4`), F (`F-review.md`: `0/0/4`), G1 (`G1-review.md`: `0/0/2`), G2 (`G2-review.md`: `0/0/1`), and H (`H-review.md`: `0/0/7`, independent Hail build + `leanchecker -v` + 334-decl axiom audit) all passed on first review without blocking defects.
  - Blind problem-only derivations `A0-lower-blind.md` and `A0-boundary-blind.md` ran from detached Phase 93 receipt `a871c08d` prior to Phase 94 dispatch disclosure and independently converged on the `exp(-A sqrt(log H))` threshold.
- **Hail wrapper notes:** One initial SSH wrapper tripped on PowerShell quote stripping right after `verify.sh --tier full --no-cache` exited `0` (`2,266s`), so Steps 4–7 were completed cleanly on the exact same untouched detached `C` checkout via stdin (`bash -s`); all temporary Hail staging directories and bundles were removed afterward.
- **Privacy & outgoing-range audit:** Full commit-history scan over `a871c08d..C` (`38` commits) found zero local host paths, private manuscript/reader/working-proof references, or credentials; `origin/main` (`c4cac311`), all `21` unique release/research tags (`40` remote tag refs), and live GitHub Pages remain untouched.
- **Standing disclaimers:** Finite computational checks certify only their stated finite inputs. Cross-model automated review and kernel checking are not independent human peer review. AI Track screening is not peer review.
