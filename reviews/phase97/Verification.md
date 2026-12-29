# Phase 97 · Verification Receipt

- **Date:** 29 December 2026
- **Branch:** `research/phase-97-computational-depth`
- **Parent Phase 96 receipt:** `3b7889feed0bd25e56f1c399d6e5b43615994bb8` (tree `d701986825bae36718280d773840ee2630360a02`)
- **Dispatch base:** `ab7ea7a007bdc2f157a0f92597a3821cef00c7a8` (tree `01beae02b8b9fcd1573edeaaa5ea45fc5e7d5686`)
- **Integration commit:** `e68047a12d54f43a0ee9bd573f32bf580894912f` (tree `48ae5a1f48a8f8edc62e00494128d8dfb730def8`)
- **Headline alignment fix (`DeployTests`):** `b7abfe522f36de7d3fbc8c4ae29ed8ac5ee9f652` (tree `3e05633afb909edd93b5772fa6bb84c8028b6746`)
- **Running review snapshot `S`:** `3db6c4ce6cd0c908e758ceaee3885f66dc71b84a` (tree `49c80d64ffc603ab3f94823a0e517064aba90bbe`, `1,867` commits in `review/commits.tsv`)
- **Verified proof-index lock `C`:** `d8565dd4548cf274bdf4c66d1da45c4a33cafdb8` (tree `3f87f578fb15a7227a34127fc88b8434da6ebf7e`, `public_manifest 8d3462fddeb04518728d7ec406a82dc05c1fc48e6136f734fc948638cdd9f80d`)
- **Build & test host:** Remote Linux build server `Hail` (clean full-history detached checkouts, `git status --porcelain` empty before and after; temporary staging directories removed and verified absent after completion)
- **Toolchain on Hail:** `Linux Hail 7.0.0-56-generic #56-Ubuntu SMP PREEMPT_DYNAMIC x86_64`, `leanprover/lean4:v4.36.0`, `Python 3.14.4`, `Node.js v24.22.1`, `Google Chrome 159.0.8154.112`
- **Combined Hail verification log digests (SHA-256):**
  - Final Lock `C` (`d8565dd4`) affected-gate + full `1,184`-test `unittest` replay: `38574ad2ae7ce7adac5e9de369a4f9a7bcb254d5441817dcfbf66ed2b2b6b75d`
  - Pre-scrub bit-identical Lean/code/registry/figure tree (`15750d10`, identical outside `review/*` and the 5 proof-lock files): full `verify.sh --tier full --no-cache` (`531/531`) + `unittest` (`1,184/1,184`) Part 1 `5a84ce707637ca504b5293fc9e00aa2f3bcc9a18307c4440c2ab9586bcb11075`, Part 2 `a385658ded926e2a812a67cb3d2d9ddeea7f1e8ce9016c0e22ede3124dc4ab9d`

*Standing disclaimers:* Finite computational checks certify only their stated finite inputs. Cross-model automated review and Lean kernel checking are not independent human peer review. AI Track screening is not peer review. Publication remains deliberately paused through Phase 100.

## 1. Summary of Verified Counts at Lock `C`

- **Registered statements:** `1,015` (`+9`: `GF-703`–`GF-711`; `0` pending blurbs; `0` baseline blurb regressions across all `1,006` pre-Phase-97 entries)
- **Barriers:** `380` (`+5`: `BA-376`–`BA-380`)
- **Lean 4 library:** `476` modules in `7` acyclic units (`+2`: `NormalityChecker.Phase97Complexity` and `NormalityChecker.Phase97DepthBounds` in `NormalityLogSeries`; `127` modules in `Audit.lean` `Phases 73–97`), `7,176` named public declarations in manifest (`+46`; `76` source-public / `103` user-visible / `184` total audited declarations across the two new modules), standard axioms only (`propext`, `Classical.choice`, `Quot.sound`), `0` compiler warnings
- **Benchmarks:** `50` BC / `27` BF / `15` EOP / `28` OB (**zero benchmark status changes**; `GF-708` linked into `registry_ids` of `BC-01`, `BC-04`, `BC-08`, `BC-09`, `BC-16` with all status and evidence fields untouched)
- **Figures:** `17` figures (`34` light/dark SVG variants + PDFs + data files; Figure 17 `computational-depth-tradeoff` added and visually verified in light/dark SVG and Chrome PDF)
- **Public alphaXiv records:** `20` distinct public records (`9` tagged + `11` in `docs/data/public-preprints.toml`), all live-verified HTTP 200 on 29 December 2026 (`20/20` PDF SHA-256 matches; one HTML license-label discrepancy noted in `reviews/phase97/Publication.md`)
- **External inputs:** `43` registered external sources (`26` unrefereed, `+0` new external inputs in Phase 97), live-checked via `scripts/check_external_inputs.py --online` (exit `0`), plus live Berkeley Inner Model Theory PDF audit confirming zero direct dependencies

## 2. Clean Detached Hail Verification Commands & Results

### 2a. Final Proof Lock `C` (`d8565dd4`, post-scrub) & Snapshot `S` (`3db6c4ce`)

| Gate | Command | Result & Timing | Warnings / Exclusions / Skips |
| --- | --- | --- | --- |
| Proof-index lock check | `python3 -B scripts/refresh_proof_sources.py check . --snapshot 3db6c4ce6cd0c908e758ceaee3885f66dc71b84a --only-lock-diff` | **PASS** (`state: verified`, 5 lock files only, `17` sources, `1,649` notes, `1,015` results, `380` barriers, `7,176` declarations, `public_manifest 8d3462fd...`) | `0` warnings |
| Running review check (at `S`) | `python3 -B review/build.py --check` in detached worktree at `3db6c4ce6cd0c908e758ceaee3885f66dc71b84a` | **PASS** (`review is current`, `1,867` commits, `Review.html` `6,563,674` B, `Review.pdf` `3,419,622` B) | `0` warnings |
| Lean build units check | `python3 -B scripts/lean_units.py check` | **PASS** (`476` modules in `7` acyclic units; exact `Audit.lean` partition) | `0` warnings |
| Figures check | `python3 -B scripts/figures/build.py --check` | **PASS** (`34` figure variants and data current) | `0` warnings |
| Portal strict check | `python3 -B scripts/portal.py check --strict --require-blurbs` | **PASS** (`1,015` results, `684` Markdown files, links, anchors, identifiers, topics, figures) | `8` inherited pre-Phase-97 warnings (`GF-483/529/543/549/557/558/559` `lean+paper` without `inputs`; `GF-526` `companion_floor_carry`); **`0` new warnings** |
| Digest strict check | `python3 -B scripts/reader_digest.py check --strict --on-disk` | **PASS** (`1,015/1,015` blurbs, `0` pending, `74` pages, largest `195,182` B < `204,800` B, total `4,595,051` B) | `0` warnings |
| Blurb fingerprint check | `python3 -B scripts/reader_schema.py fingerprint --check notes/phase97/Integration/baseline-blurbs.tsv` | **PASS** (`fingerprint: 0 problems` across all `1,006` frozen pre-Phase-97 blurbs) | `0` regressions |
| Phase 29 synthesis | `python3 -B scripts/phase29_constraint_synthesis.py` | **PASS** (`22,058` exact assertions, `0` floats, `0` failures, `652 ms`; `380` barriers) | `0` warnings |
| Phase 38 inventory | `python3 -B scripts/phase38_validate_inventory.py` | **PASS** (`1,015/1,015` coverage, `805` nodes, `634` edges) | `0` warnings |
| Strict site & acceptance | `python3 -B scripts/site.py build --strict --out /tmp/p97-c2-site && python3 -B scripts/site_acceptance.py /tmp/p97-c2-site` | **PASS** (`2,975` files; all 8 checks `ok`: `reader`, `coverage`, `reach`, `constants`, `tex`, `weight`, `sources`, `counts`) | `0` warnings; `catalogue/index.html` `179,311` B (< 512 KiB) |
| Double-clean offline reader | Two clean runs of `python3 -B scripts/reader_bundle.py --out ...` + `diff -rq` | **PASS** (`2,977` files, `diff -rq` empty, byte-identical; all 8 site acceptance checks `ok`) | `0` differences |
| Inventory & reviewer maps | `python3 -I -B` and `python3 -I -B -O` on `inventory.py` and `reviewer_map.py` (`3b7889fe..C` & `c4cac311..C`) | **PASS** (`cmp` & `diff -rq` byte-identical; incremental `4` pages, cumulative `47` pages; inventory SHA-256 `68765f637f89a84416056706825bfed15f236f18af81bd5c1a069798e2cbc43d`) | `0` differences |
| Standalone Python unit tests | `python3 -B -m unittest discover -s scripts -p "test_*.py"` | **PASS** (`Ran 1184 tests in 838.998 s — OK`) | `0` failures, `0` errors, **`0` skips** |

### 2b. Full Lean, Kernel-Replay, External-Input & Chrome Gates (Bit-Identical Lean/Code/Registry/Figure Tree)

Every Lean module, `Audit.lean`, `lakefile.toml`, figure, registry file, and Python verification script at `C` (`d8565dd4`) is bit-for-bit identical to the tree verified by the full `verify.sh --tier full --no-cache` run (`15750d10`):

| Gate | Command | Result & Timing | Warnings / Exclusions / Skips |
| --- | --- | --- | --- |
| Full verification suite | `VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache` | **PASS** (`531/531` required checks PASS, `0` FAIL; `1,762.587 s` total: `lean:build` `121.315 s`, `lean:audit` `6.937 s`, `lean:theorem-index` `5.899 s`, `lean:localized-joint` `4.575 s`, `lean:replay` `477/477` `822.759 s` incl. `Phase97Complexity` `3.996 s` & `Phase97DepthBounds` `3.814 s`, `lean-paper` `9/9` `9.237 s`, `python` `39/39` `151.089 s` incl. `docs:portal` `44.692 s`, `docs:site` `37.046 s`, `papers:release` `1.679 s`, `python:unittest` `766.536 s`) | `501` optional `python:verifier:*` excluded by default `--tier full` (all 8 Phase 97 verifiers run individually in §3); `490` duplicates eliminated; fallback `no` |
| Individual kernel replay (`Phase97Complexity`) | `lake env leanchecker -v NormalityChecker.Phase97Complexity` | **PASS** (individual invocation, exit `0`) | `0` warnings |
| Individual kernel replay (`Phase97DepthBounds`) | `lake env leanchecker -v NormalityChecker.Phase97DepthBounds` | **PASS** (individual invocation, exit `0`) | `0` warnings |
| External inputs online | `python3 -B scripts/check_external_inputs.py --online` | **PASS** (`43` registered sources, `26` unrefereed, `+0` new) | Exit `0` |
| 320px Chrome & static no-JS check | Headless Chrome `320x800` DOM (`179,126` B) & screenshot (`69,368` B) on `catalogue/index.html` + static no-JS HTML check on `catalogue/`, `catalogue/topics/` (`179,284` B), `catalogue/titles/` (`179,591` B), and `search/` (`12,075` B, `<noscript>` fallback) | **PASS** (all pages < 512 KiB, full static content & links without JS) | Chrome 159 headless `--blink-settings=scriptEnabled=false` returns empty output, so static HTML / `<noscript>` content was verified directly |

## 3. Isolated Phase 97 Python Verifiers (Fresh Scratch Dirs, `-I -B` & `-I -B -O`)

All 8 Phase 97 package verifiers ran on Hail in isolated temporary directories under both `python3 -I -B` and `python3 -I -B -O`, producing empty `stderr` and byte-for-byte identical output matching each committed `expected.txt`:

| Verifier | Bytes | Exact Output SHA-256 |
| --- | ---: | --- |
| `notes/phase97/ThreeRates/verify.py` | 627 | `bda728ab44ac8c1d7fc4321ba70cbeb5310a365d2148577f8745ebc48a5d2bfc` |
| `notes/phase97/Depth/verify.py` | 331 | `e360a47605732afd84ea8a10f9c8818eaf1051581ebe9d702642d2847b5ae8b1` |
| `notes/phase97/Complexity/verify.py` (`--check`) | 557 | `71c6c77cfefcf508b1e0f05a46b65d9da8a933af858d6d4920eb587eea014e6b` |
| `notes/phase97/PrefixGame/verify.py` | 313 | `a05de6edcaf38b8d2592907ebffa0b453a654ee4b49241ecd1613a632dacf07e` |
| `notes/phase97/Fluctuations/verify.py` | 404 | `35c9b675992a4b8ab9d4850652ece6f18597caedafcc3719f66338464a4f16ca` |
| `notes/phase97/NativeSearch/verify.py` (`--check expected.txt`) | 4,211 | `0361bcb5fba3c168566af3c827ae32508f568634f3382f94332507ebcdb0ce8b` |
| `notes/phase97/Coupled/verify.py` | 2,453 | `9123473bf07a722d52a4ffdbf7d0957ec1ba18cb2e23cd22487dd24d348f8813` |
| `notes/phase97/Structural/verify.py` (`--check expected.txt`) | 1,141 | `c84965c7a1523ee5abcd40958f41d359e50d5827ec38d0172d5a6a6e5091985e` |

## 4. Repairs Performed During Phase 97 Integration & Closeout

- **Cross-family review repairs prior to integration (all independently rechecked to `0 Blocker / 0 Major`):** Package `C` (`0/6/6` → `C-recheck.md` `0/0/3`), Package `F` (`0/6/6` → `F-recheck.md` `0/0/5`), and Package `H` (`0/3/6` → `H-recheck.md` `0/0/1`).
- **Catalogue weight budget (`scripts/site_catalogue.py`):** At `1,015` results, the combined `catalogue/index.html` reached `516 KiB` (> 512 KiB strict site budget). Without relaxing any budget, Topics (`catalogue/topics/index.html`) and A–Z Titles (`catalogue/titles/index.html`) were split into dedicated subpages linked from the catalogue header, reducing `catalogue/index.html` to `179,311` B while keeping `test_catalogue.py` (`8/8`) and `site_acceptance.py` (`weight: ok`) green.
- **Site `DeployTests` headline wording (`b7abfe52`):** Removed the word `indexed` from `phase-97`'s headline in `docs/data/phases.toml` (matching `phase-96`), regenerating portal, digest, running review, and proof lock cleanly.
- **Pre-push cumulative history privacy scrub:** The cumulative `git log -p 3b7889fe..HEAD` audit caught one local private path in the unpushed Wave 0 opening ledger commit (`notes/phase97/Results.md`, already removed by integration). Before pushing, that single line was scrubbed via `git commit-tree` preserving the exact verified integration tree (`48ae5a1f...`), `S` (`3db6c4ce`) and `C` (`d8565dd4`) were refreshed cleanly, and all affected Hail gates plus the full `1,184`-test `unittest` suite (`0` skips) were re-run to green.

## 5. Merge-Tree, Remote, Privacy, LF Hygiene & Cleanup Checks

- **Read-only merge-tree (`origin/main..C`):** clean merge tree `3f87f578fb15a7227a34127fc88b8434da6ebf7e` (exit `0`, zero conflicts; `origin/main = c4cac31130434e490ffc1970884824e136cd8652`, merge base `75c0243a559623b3b23e68ced9c41fbc029798be`).
- **Read-only merge-tree (`3b7889fe..C`):** clean fast-forward merge tree `3f87f578fb15a7227a34127fc88b8434da6ebf7e` (exit `0`, zero conflicts).
- **Remote & PR state prior to push:** `origin/main` unchanged at `c4cac31130434e490ffc1970884824e136cd8652`, `0` open PRs (last merged PR `#28`), live GitHub Pages serving `main` (`HTTP 200 OK`) untouched.
- **Cumulative outgoing history privacy & LF audit (`3b7889fe..C`, every intermediate commit and blob):** `0` hits for private drafts, local home directories, host paths, credentials, or external delivery folders; `0` CR bytes across all added/modified Phase 97 Git blobs.
- **Hail cleanup:** Removed all temporary staging directories, bundles, and `/tmp/p97-*` artifacts after closeout and verified absence (`NO_P97_DIRS_IN_HOME=OK`).
- **Receipt commit scope:** adds only `reviews/phase97/Verification.md` (pure LF, `0` CR bytes) on top of Lock `C`.
