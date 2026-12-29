# Phase 96 · Verification Receipt

- **Date:** 29 December 2026
- **Branch:** `research/phase-96-information-cost`
- **Parent Phase 95 receipt:** `05d256be909cf3089cf84c827a5b905072cbd24a` (tree `7937bb2901cafdbe7c6d98580527c28abd4f08a2`)
- **Dispatch base:** `9c7a976738d475a56345b849159cd21bb94def30` (tree `8e5a41070df0a89c952f0c567d6b5e264dcce4af`)
- **Integration commit:** `23f364770188a576f5768dba861172a97b32909d`
- **Running review snapshot `S`:** `c681e839902d44853bd92333f0a1073558bf3c98` (tree `e2d008b8ecc608260030d31087d607132c9cf7f0`)
- **Verified proof-index lock `C`:** `894e622223cdb7ce8f986496668fb766c347a54d` (tree `a64f6305cb88d2db48e85f2bf849277e1312aabf`)
- **Build & test host:** Remote Linux build server `Hail` (clean detached checkout at `C`, `git status --short` = `0` before and after; temporary staging directories removed and verified absent after completion)
- **Toolchain on Hail:** `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`, `Python 3.14.4`, `Node.js v24.22.1`

*Standing disclaimers:* Finite computational checks certify only their stated finite inputs. Cross-model automated review and Lean kernel checking are not independent human peer review. AI Track screening is not peer review. Private review PDFs are never marked ready for upload.

## 1. Summary of Verified Counts at Lock `C`

- **Registered statements:** `1,006` (`+9`: `GF-694`–`GF-702`; explicitly distinct from 1,000 independent discoveries; `0` pending blurbs; `0` baseline blurb regressions across `997` pre-Phase-96 entries)
- **Barriers:** `375` (`+4`: `BA-372`–`BA-375`)
- **Lean 4 library:** `474` modules in `7` acyclic units (`+2`: `NormalityChecker.Phase96SlotScheduler` and `NormalityChecker.Phase96DescriptionCost` in `NormalityLogSeries`), `7,130` indexed public theorems and lemmas (`+120` in manifest; `198` source-public / `287` user-visible / `630` total audited declarations across the two new modules), standard axioms only (`propext`, `Classical.choice`, `Quot.sound`)
- **Benchmarks:** `50` BC / `27` BF / `15` EOP / `28` OB (**zero benchmark status changes**)
- **Figures:** `16` figures (`32` light/dark SVG variants + PDFs + data files; Figure 16 `information-cost-tradeoff` added and visually verified)
- **Public alphaXiv records:** `20` distinct public records (`9` tagged + `11` in `docs/data/public-preprints.toml`), all live-verified HTTP 200 on 28 December 2026
- **External inputs:** `43` registered external sources (`26` unrefereed, `+0` new unrefereed external inputs in Phase 96), live-checked via `scripts/check_external_inputs.py --online` (exit `0`)

## 2. Clean Detached Hail Verification Commands & Results (at Lock `C`)

| Gate | Command | Result | Log / Artifact SHA-256 |
| --- | --- | --- | --- |
| Proof-index lock check | `python3 -B scripts/refresh_proof_sources.py check . --snapshot c681e839902d44853bd92333f0a1073558bf3c98 --only-lock-diff` | **PASS** (`state: verified`, 5 lock files only, 17 sources, 1,634 notes, public manifest `4ef15d3c95991494deb7c926853c14e24ad2b5d408f4a2d3c678b4e4b049c719`) | `08e4a5e2998016a6e56185fb76ebb6c6d8161f9ac85c4da31dc54eedc4facdec` |
| Kernel replay (`Phase96SlotScheduler`) | `lake env leanchecker -v NormalityChecker.Phase96SlotScheduler` | **PASS** (individual invocation, 0 errors) | `7c661893b6b1c98bc2ab7b112222ff9b6da0a9418a63e0f2e5d703bd2881e4fd` |
| Kernel replay (`Phase96DescriptionCost`) | `lake env leanchecker -v NormalityChecker.Phase96DescriptionCost` | **PASS** (individual invocation, 0 errors) | `23c287c951369c666f11bebdd2db68c3d2a483864480580d31e312941ee1422f` |
| Axiom audit (`Audit.lean`) | `lake env lean Audit.lean` | **PASS** (`Phases 73–96: 9336 declarations`, `9004` public, `191` private ArithmeticOptimization, standard axioms only) | `748627214a38189e8f57dc5085004e350c0caf106b80c6eea101595d37224bbc` |
| Full verification suite | `VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache` | **PASS** (`529/529` tasks PASS, `0` FAIL) | `514147180f40c644564b46c139099db3e528391a9bbdf29b75f3dc78331e9872` |
| Full Python unit tests | `python3 -B -m unittest discover -s scripts -p "test_*.py"` | **PASS** (`1,184/1,184 OK`, `0` failures, `0` errors, `0` skips, `832.787 s`) | `33724f464a336df48a1ebe1745d199438f4c35ab5e4524c2d10fb9bdb50c815d` |
| Figures check | `python3 -B scripts/figures/build.py --check` | **PASS** (`32` figure variants and data current) | `235a7ec0d3309e8e936b1332cd4c4fde71dc2e6fdffe610e8d8590daeb48ad46` |
| Portal strict check | `python3 -B scripts/portal.py check --strict --require-blurbs` | **PASS** (`1,006` results, `683` Markdown files, `8` inherited pre-Phase-96 warnings, `0` new warnings) | `3cb27ef42159925bebd6dae1e9a9a986a6896a150cd7d0b037509c8dec446f2b` |
| Digest strict check | `python3 -B scripts/reader_digest.py check --strict --on-disk` | **PASS** (`1,006/1,006` blurbs, `0` pending, `74` pages, largest `195,182` B < `204,800` B) | `78cd3489ce97c7ce3d86e8d78fa82149486a4b16169660de32e27bbc895aed54` |
| Blurb fingerprint check | `python3 -B scripts/reader_schema.py fingerprint --check notes/phase96/Integration/baseline-blurbs.tsv` | **PASS** (`0` problems across `997` frozen blurbs) | `7e5d1ab72db01551b19600cbe12d11b066477a32564d82572551c5d14c182d5f` |
| Lean build units check | `python3 -B scripts/lean_units.py check` | **PASS** (`474` modules in `7` acyclic units, `Audit.lean` exact partition) | `a1282189b167a1979275eaf707742e6d5777e8f1bf879055d59391698da02446` |
| Phase 29 synthesis | `python3 -B scripts/phase29_constraint_synthesis.py` | **PASS** (`21,862` exact assertions, `0` floats, `0` failures) | `2d3cfd4baf8d014765d00b99e9271acc3db7ccc961c6a02f1aa495beae892b28` |
| Phase 38 inventory | `python3 -B scripts/phase38_validate_inventory.py` | **PASS** (`1,006/1,006` coverage, `800` nodes, `634` edges, `375/375` barriers) | `80d3c21e6317f12da21dae75023a76c633e333df6d62599a31885832cfe42fae` |
| Running review check (at `S`) | `python3 -B review/build.py --check` (detached worktree at `S`) | **PASS** (`review is current`, `1,831` commits) | `3d72efbc42c2ccf257f554f8ddf5682fcbbf8e7a45359afcb74bf14701db690f` |
| Strict site & acceptance | `python3 -B scripts/site.py build --strict --out /tmp/p96-site-C && python3 -B scripts/site_acceptance.py /tmp/p96-site-C` | **PASS** (`2,935` files, all 8 checks `ok`: `reader`, `coverage`, `reach`, `constants`, `tex`, `weight`, `sources`, `counts`) | `0496947c7f1bb080b8f493a5f45873070a64c5c4ea256f0ce26823087dca11de` |
| Double-clean offline reader | Two clean runs of `python3 -B scripts/reader_bundle.py --out ...` | **PASS** (`diff -rq` empty, byte-identical output) | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| 320px viewport smoke check | Headless Chrome (`320x800`) on served `/tmp/p96-site-C` (`/`, `/results/gf-694/`) | **PASS** (`200 OK`, full DOM rendered on `/` `21,227` B and `/results/gf-694/` `12,926` B) | — |
| Incremental reviewer map | `python3 -I -B` `reviewer_map.py --base 05d256be 894e6222` | **PASS** (`4` pages) | — |
| Cumulative reviewer map | `python3 -I -B -O` `reviewer_map.py --base c4cac311 894e6222` | **PASS** (`44` pages) | — |

## 3. Isolated Phase 96 Python Verifiers (Fresh Scratch Dirs, `-I -B` & `-I -B -O`)

All 8 Phase 96 package verifiers plus `Integration/inventory.py` ran on Hail in isolated temporary directories under both `python3 -I -B` and `python3 -I -B -O`, producing empty `stderr` and byte-for-byte identical output matching each committed `expected.txt`:

| Verifier | Bytes | Exact Output SHA-256 |
| --- | ---: | --- |
| `notes/phase96/Description/verify.py` | 230 | `32800753c27269cd5f2de5ce19a3d02dfbac12574dd6cfba4bc94beb9bac123e` |
| `notes/phase96/Resources/verify.py` | 362 | `33d1c3d6404e91b4a6364efd9e2a7866bf4f4bd98db31c87935c54487f7a928d` |
| `notes/phase96/BinarySearch/verify.py` | 371 | `dc89c696394a09924fdf25a25ecf06ca03b3dab1dcb38e9b52eae264fe1173ba` |
| `notes/phase96/NativeSources/verify.py` | 1,344 | `249d943f6ebcc843dc392c6cfbdc92df73d540e7e32aa2609862f24c940b72cc` |
| `notes/phase96/Saturation/verify.py` | 815 | `8ffa47631f7c36f90fe3d3d077d33a171bbaa5842b058b1daec88618c3205f80` |
| `notes/phase96/Fluctuations/verify.py` | 3,952 | `1aa4daba107b2dabc2d6b1ae261a013366c94b06a479b8f43141b055bcd3e4a5` |
| `notes/phase96/Coupled/verify.py` | 4,271 | `2e4daeb8b8c7b04a8ba435ec329135c632cbbf6b4192ce2b0b6a452db6551b30` |
| `notes/phase96/BinaryProfile/verify.py` | 426 | `26d20b8aa104b6ba3c89860788edefe5316c352b5972861f8192238d76bc9a31` |
| `notes/phase96/Integration/inventory.py` | — | `5cd477aece91dccd01fdb15649ea60ba39f571202d0324ed831f85d5d8355bdf` |

## 4. Merge-Tree, Remote, Privacy & Hygiene Checks

- **Read-only merge-tree (`origin/main..C`):** clean merge tree `a64f6305cb88d2db48e85f2bf849277e1312aabf` (exit `0`, `2` commits unique to `main`, `299` unique to Phase 96; `740` files changed).
- **Read-only merge-tree (`05d256be..C`):** clean fast-forward merge tree `a64f6305cb88d2db48e85f2bf849277e1312aabf` (exit `0`, `0` behind / `35` commits ahead; `117` files changed).
- **Remote & PR state prior to push:** `origin/main` unchanged at `c4cac31130434e490ffc1970884824e136cd8652`, `40` remote tag refs (`21` tag names), `0` open PRs, GitHub Pages serving `main` untouched.
- **Full history privacy audit (`05d256be..C`):** `0` hits for private notes, local home directories, or external delivery paths.
- **Receipt commit scope:** adds only `reviews/phase96/Verification.md` (pure LF, `0` CR bytes) on top of Lock `C`.
