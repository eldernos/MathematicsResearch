# Phase 93 · Hail Verification Receipt

Verified cleanly on the remote Linux build and test server **Hail** (`Lean 4.36.0`, `Python 3.14.4`, `Google Chrome 158.0.8127.36`, full-history detached checkout) on **27 December 2026**.

## 1. Exact Revision Pins

| Pin | Commit SHA | Tree SHA |
| --- | --- | --- |
| Phase 93 dispatch | `3072f0828fbd036f84fd2870eabb5c00796429d4` | `aa5affd9f872648cc97c8c90efaabb6e2b0352eb` |
| Phase 92 receipt (comparison base) | `f7d960d003a24743be47155681524e452f19a5de` | `416d85229f93a4e6674b0d6f3433d4e4035e7d7b` |
| Remote `origin/main` (untouched) | `c4cac31130434e490ffc1970884824e136cd8652` | `bd37fb7d28c51ec5245b4f74fad2ec22cd55d83b` |
| Cumulative merge base with `origin/main` | `75c0243a559623b3b23e68ced9c41fbc029798be` | `bd37fb7d28c51ec5245b4f74fad2ec22cd55d83b` |
| Phase 93 reviewed snapshot `S2` | `867d93c5d29a471241bf542504cc93790d61662d` | `b4074097a7cc06c23b67ac4a683342c139e8962e` |
| Phase 93 proof-source lock `C2` (verified) | `360a13dd82591dd12fe044047d0e976d227b9636` | `c62194e739a3f7e9fde4140032f479f9eb708d60` |

- **Detached working tree status:** `git status --short` was empty both **before** and **after** the entire Hail verification suite.
- **Read-only merge-tree probes:** `git merge-tree --write-tree` from both `origin/main` (`c4cac311`) and the Phase 92 receipt (`f7d960d0`) against `C2` (`360a13dd`) exited `0` with zero conflicts, producing tree `c62194e739a3f7e9fde4140032f479f9eb708d60`.

## 2. Primary Verification Commands & Results (at Lock `C2`)

| Command | Result | Timing | Log / Output SHA-256 |
| --- | --- | ---: | --- |
| `python3 scripts/refresh_proof_sources.py check . --snapshot 867d93c5d29a471241bf542504cc93790d61662d --only-lock-diff` | **VERIFIED** (exact 4 permitted lock files: `docs/engine/proof/README.md`, `docs/engine/proof/rules.json`, `docs/engine/proof/sources.json`, `scripts/arithmetic_engine/proof_index.py`; `notes=1590`, `sources=17`, `result=977`, `barrier=363`, `constant=50`, `family=27`, `problem=15`, `occurrence=28`, `expansion=45`, `declaration=6799`, `public_manifest=803f9d776c010a86dadb827a90f0f0276e120bf8efbc6828d3bd366ae70d4eac`) | < 1s | — |
| `VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache` | **523 / 523 PASS** (**469** Lean kernel replays, `lean:audit` 8.082s, `papers:release` 1.733s, `python:unittest` 833.250s, **0 FAIL**) | 2,032s wall | `a4b9ce55e1345739706181b76168ab3736910c9e259c59bdf4cf92ad764bea88` |
| `python3 -B -m unittest discover -s scripts -p "test_*.py"` | **Ran 1,184 tests — OK (0 failures, 0 errors, skipped=5)** | 890.054s | `c86376cabde428e2d946bd475828fbfe34e2666c830fedec90a9d355e50a50f1` |
| `lake build` + `lake env lean Audit.lean` + `readme_theorems.lean` (Hail integrated tree) | **468** modules in `7` acyclic units, **0** new warnings; **7,872** Phase 73–93 decls (incl. generated names), **6,799** indexed public theorems & lemmas (`+101` named public declarations from `Phase93RangeCore` & `Phase93RangeTransfer`) | — | — |

- **Note on the 5 `unittest` skips:** On Hail's non-interactive SSH `PATH`, `node` is installed in a non-default directory, so the 5 `shutil.which("node")`-guarded tests (`test_catalogue.py:157`, `test_explorer_ui.py:520`, `test_explorer_ui.py:729`, `test_reference.py:75`, `test_site.py:1044`) skipped cleanly. Browser rendering of the offline reader at 320px (`js=true` and `js=false`) was verified explicitly with Playwright Chromium using the host `node` binary (Section 4).

## 3. Isolated Phase 93 Python Verifiers (Hail, `-I -B` and `-I -B -O`)

All twelve Phase 93 scripts ran on Hail in clean temporary directories with zero stderr and byte-identical output across `python3 -I -B`, `python3 -I -B -O`, and their committed LF fixtures:

| Package | Script | Bytes | Stdout SHA-256 | Fixture |
| --- | --- | ---: | --- | --- |
| A1 (`Frontier`) | `notes/phase93/Frontier/verify.py` | 647 | `e479760ef1237990fd0c7564ed5958019e1b69c0ca4781fe78c91b73db08d2ea` | `expected.txt` (exact) |
| A2/A3 (`Resonance`) | `notes/phase93/Resonance/verify.py` | 805 | `40f332ae96d22e823bd39de4c1f40cccd392bdd4e036d8ba01211f109451edc7` | `expected.txt` (exact) |
| B (`Effective`) | `notes/phase93/Effective/verify.py` | 2,097 | `aabc9f2f380c4071bac4e2696a976fe1b797dbcde74d8a9cdfa7adbf252c483f` | `expected.txt` (exact) |
| C (`Images`) | `notes/phase93/Images/verify.py` | 244 | `e9f86b0e775d3f6876cac919ab0b8abef339be20b22da27ce9365cc2d7cf95f1` | `expected.txt` (exact) |
| D (`Geometry`) | `notes/phase93/Geometry/verify.py --check expected.txt` | 630 | `90c13e1f7641b10b5b339ea106e11af2062412ca1a5270809b5ce51278ff2981` | `expected.txt` (exact) |
| E (`Applications`) | `notes/phase93/Applications/verify.py` | 1,131 | `6098ae67b0e0224e9aa7f54941603c658e21e3907d6bf4c94c31a5732a51d6c2` | `expected.txt` (exact) |
| F (`Coupled`) | `notes/phase93/Coupled/verify.py` | 1,682 | `76913fc238ba4342619fe302e16d9d515437e6e7d88dd9e24012427f744ccd5b` | `expected.txt` (exact) |
| G1 (`Encoding/AllBase`) | `notes/phase93/Encoding/AllBase/verify.py` | 206 | `844386a24cc2b595ee7ebffdd0539085ae1247a933a38319e3f49e7152d17faa` | `expected.txt` (exact) |
| G2 (`Encoding/Individual`) | `notes/phase93/Encoding/Individual/verify.py` | 551 | `1b9ff342ae19f2de403c78fd022b9dfa1e125d3da7d819ec0f24ba85c370f51b` | `expected.txt` (exact) |
| G3 (`Encoding/Sparse`) | `notes/phase93/Encoding/Sparse/verify.py` | 170 | `f88cdcea030ce80dbf35162cd38ea32a90a89ba138f3b16630068f8b9d2b9ed1` | `expected.txt` (exact) |
| H1 (`Primes`) | `notes/phase93/Primes/verify.py` | 913 | `117e53a26d9eb161566b0576dd00f351bf68493e7d09cefbe778188773f64bd4` | `expected.txt` (exact) |
| H2 (`Binary`) | `notes/phase93/Binary/verify.py` | 385 | `33b54f8a50df35f2a7d86700c80dce51788ea9c6f01f5f277ff2651bf771cbfb` | `expected.txt` (exact) |

## 4. Portal, Site, Figures, Reader Harness, Atlas & Inventory Gates

- **`scripts/lean_units.py check`:** `468` modules in `7` acyclic units (`Phase93RangeCore` and `Phase93RangeTransfer` placed in `NormalityLogSeries`); `lakefile.toml`, entry modules, and unit audits current and divide `Audit.lean` exactly.
- **`scripts/figures/build.py --check`:** `26` figure variants and their data are current (including Figure 13 `base-range-growth`, light/dark SVGs, CSV, and Hail Chrome PDF visually inspected).
- **`scripts/portal.py check --strict --require-blurbs`:** `977` registered results (`+11`: `GF-663`–`GF-673`), `678` Markdown files, links, anchors, identifiers, topics and figures verified; **exact 8 inherited registry warnings** (`GF-483`, `GF-529`, `GF-543`, `GF-549`, `GF-557`, `GF-558`, `GF-559` `lean+paper without inputs`; `GF-526` `companion_floor_carry`), **0 new warnings**.
- **`scripts/reader_digest.py check --strict --on-disk`:** `977` results, `977` with a blurb, `0` pending; `72` pages, largest `docs/digest/phases-2.md` (`195,182` bytes <= `204,800` budget; total `4,418,159` bytes).
- **`scripts/reader_schema.py fingerprint --check notes/phase93/Integration/baseline-blurbs.tsv`:** `0` problems (all `966` pre-Phase-93 blurbs unchanged).
- **`scripts/phase29_constraint_synthesis.py`:** `21,376` `[exact]` assertions, `363` barriers across 5 categories (`+4`: `BA-360`–`BA-363`), `0` floats, `0` failures (`725 ms`).
- **`scripts/phase38_validate_inventory.py`:** `OK: coverage 977/977`, graph schema (`788` nodes, `634` edges, `363/363` barriers, `45/45` expansions).
- **`review/build.py --check`:** Passed `review is current` at reviewed snapshot `S2 = 867d93c5d29a471241bf542504cc93790d61662d` (`1,721` commits in `review/commits.tsv`, `Review.html` + `Review.pdf` built cleanly); at lock `C2`, reports only the single expected lock commit `360a13dd82591dd12fe044047d0e976d227b9636`.
- **`scripts/site.py build --strict` + `scripts/site_acceptance.py`:** `Wrote 2,822 files`; **8/8 OK** (`reader`, `coverage`, `reach`, `constants`, `tex`, `weight`, `sources`, `counts`).
- **Double-clean `scripts/reader_bundle.py` & 320px Chromium harness:** `diff -rq` byte-identical across two clean builds on Hail; Playwright Chromium offline at `320×640` viewport passed with `overflow=false` and `pageerrors=0` for both `javaScriptEnabled=true` and `javaScriptEnabled=false` (`title="Offline result reader"`).
- **`notes/phase93/Integration/inventory.py --candidate HEAD`:** `-I -B` and `-I -B -O` byte-identical (`SHA-256 1f19475782ec058833a97e246768266da98e3b5eaa9767b647492fefde3bd404`); confirmed **zero** benchmark status changes across all 4 permanent rosters (`BC` 50, `BF` 27, `EOP` 15, `OB` 28).
- **`notes/phase93/Integration/reviewer_map.py`:** Exported `35` reviewer pages vs `origin/main` (`c4cac311`) and `4` reviewer pages since Phase 92 receipt (`f7d960d0`).
- **External-input check (`scripts/check_external_inputs.py --online`):** Executed live on 27 December 2026 (exit 0; 42 registered sources, 25 unrefereed preprints; zero new Phase 93 `input_sources`; recorded in `reviews/phase93/ExternalInputs.md`).

## 5. Failed Attempts, Repairs & Disclaimers

- **Review repairs landed before snapshot `S2`:**
  - Package A2/A3 (`Resonance`): `A-review.md` caught 1 Blocker + 5 Majors; repaired, rechecked (`A-recheck.md`, `A-recheck-2.md`), repaired again, and signed off in `A-signoff.md` (`ACCEPT`, `0/0/0`).
  - Package D (`Geometry`): both Lean 4 modules passed Hail audit on first review (`D-review.md`, 241 audited declarations, 0 warnings); 6 prose Majors were repaired and rechecked (`D-recheck.md`) and signed off in `D-signoff.md` (`ACCEPT`, `0/0/0`).
  - Package F (`Coupled`): `F-review.md` caught 2 Majors in auxiliary obstruction examples (fair-input Theorem 3.4 & Corollary 3.5 passed untouched); repaired and accepted in `F-recheck.md` (`ACCEPT WITH MINOR NOTES`, `0/0/2`).
  - Lean unit assignment: `Phase93RangeTransfer.lean` imports `Phase88Boxes` (in `NormalityLogSeries`), so both `Phase93RangeCore` and `Phase93RangeTransfer` were moved from `NormalityGeneral` to `NormalityLogSeries` to satisfy `lean_units.py check`.
- **Superseded candidate lock `C1` (`a9ee636e`):** The first full Hail `verify.sh --tier full --no-cache` run on `C1` passed `522 / 523` checks (all 469 Lean replays + `Audit.lean` + portal + site + papers) and failed only `test_reference.py:test_readme_contract` because `README.md` measured `66,536` bytes (`>= 64,000` byte contract). `README.md` was tightened to `61,525` bytes (`eacd97a0`), the running review was rebuilt as `S2 = 867d93c5`, the proof-source lock was re-applied as `C2 = 360a13dd`, and the full detached Hail verification re-ran cleanly (`523 / 523 PASS`).
- **Wrapper script restarts on Hail:** The initial detached wrapper for `C2` exited after `verify.sh` passed (`523/523`) because `set -e` tripped on `grep -c "^FAIL "` returning status 1 for zero matches; a server restart also detached the SSH pipe during standalone `unittest`, which finished cleanly (`1,184 tests OK`), followed by the remaining checks and temp-directory cleanup on the same untouched `C2` checkout.
- **Standing disclaimers:** Finite computational checks certify only their stated finite inputs. Cross-model automated review and kernel checking are not independent human peer review. AI Track screening is not peer review.
