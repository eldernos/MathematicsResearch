# Phase 91 · Hail Verification Receipt

Verified in a clean, detached, full-history checkout on the remote Linux build server **Hail** (never WSL), preserving all 21 original release tags and pinned Lean/Python/Node/TeX toolchains.

## 1. Revision Pins & Environment

| Item | Value |
| --- | --- |
| Branch | `research/phase-91-arithmetic-transformations` |
| Phase 91 dispatch | `fc901ae5f1647d6aa633f4f55260f3a5a332d71b` (`tree 16f9ffd045fb4cf3efe49bd1d91f6b00ae8a9f2c`) |
| Phase 90 receipt | `839efdb8fcbd9fd18d306e78540d074de41e467d` (`tree fcd34a35f6d1d5ac6c7d2bde9550558ef2936ea9`) |
| Phase 89 receipt | `d5dc80de1f326dd239d5dbde65f5d08aabc14926` (`tree 7d45e3a6a92632a87db9ce2301a812e088f6c42c`) |
| Remote `origin/main` | `c4cac31130434e490ffc1970884824e136cd8652` (`tree bd37fb7d28c51ec5245b4f74fad2ec22cd55d83b`) |
| Reviewed snapshot `S` | `ad1df0788a34f599b3233f510e81d35663770a30` |
| Verified lock commit `C` | `2def83f5bc5c8693f83c9ef1068432de4b6fbf8b` (`tree 8b7a6ebd6745570c9cf5b30b1bd8ea090a8e24a0`) |
| Public proof-index manifest | `416647702b92807bef8a8302aeeda01481cc8ea1dcc1782ea90c3f83fbee0c54` |
| Release tags in checkout | `21` original tags intact |
| `git status --short` (entry / exit) | `0` lines before / `0` lines after (clean) |
| Toolchain on Hail | Lean `4.36.0` (`611c117b`), Python `3.14.4`, Node `v24.22.1`, pdfTeX `3.141592653-2.6-1.40.29` (TeX Live 2026) |

## 2. Repository Inventory at `C`

- **Registered results:** `959` (+9 in Phase 91: `GF-650`–`GF-656`, `LS-84`, `CC-99`; 959/959 with blurbs, 0 pending)
- **Barriers:** `356` (+3 in Phase 91: `BA-354`–`BA-356`)
- **Lean modules:** `461` across `7` acyclic units (+5 in Phase 91: `Phase91CollatzCut`, `Phase91FieldBridge`, `Phase91FieldBudget`, `Phase91FieldSpec`, `Phase91FieldTheorem`; 112 integrated Phase 73–91 modules in `Audit.lean`, 8,261 audited public declarations)
- **Indexed public theorems & lemmas:** `6,544` (+188 in Phase 91; `docs/data/declarations.json`)
- **Figures:** `11` (`22` SVG variants + `11` vector PDFs + data files; +1: `ternary-champernowne-separation`)
- **Permanent benchmark rosters:** `BC` 50, `BF` 27, `EOP` 15, `OB` 28 — **zero status changes** (`BC-09` and `BF-23` link `CC-99` while remaining Open; `BC-48` unchanged)
- **Offline proof-source notes:** `1,550` notes across `17` sources

## 3. Prescribed Hail Gates at Lock `C`

| Gate / Command | Result | Details / SHA-256 |
| --- | --- | --- |
| `python3 scripts/refresh_proof_sources.py check . --snapshot ad1df0788a34f599b3233f510e81d35663770a30 --only-lock-diff` | **PASS** | `state: verified`; only the 5 permitted lock files changed between `S` and `C` |
| `VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache` | **PASS** | **516 / 516 PASS**, `0` failures, `462` Lean `leanchecker` replays, `501` optional phase verifiers excluded (`--include-verifiers` not passed); elapsed `1,965s`; log SHA-256 `2617b94feccf63328c8078df04c37fe2022ebe78aef28a218481070077452870` |
| `python3 -B -m unittest discover -s scripts -p "test_*.py"` | **PASS** | **1,184 / 1,184 tests OK** (`0` failures, `0` skips); elapsed `789.081s` (`790s` wall); log SHA-256 `0e8b50548f7a997ee9ace3752f81b2d0243e10c4c02089ce222c756806b876df` |
| `python3 scripts/lean_units.py check` | **PASS** | `461 modules in 7 acyclic units`; `lakefile.toml`, entry modules, and unit audits current |
| `python3 scripts/figures/build.py --check` | **PASS** | `22 figure variants and their data are current` (all 11 PDFs present) |
| `python3 scripts/portal.py check --strict --require-blurbs` | **PASS** | `959 registered results, 676 Markdown files`; **0 new warnings** (only the 8 inherited Phase 60 warnings `GF-483/526/529/543/549/557/558/559`) |
| `python3 scripts/reader_digest.py check --strict --on-disk` | **PASS** | `959 results, 959 with a blurb, 0 pending; 72 pages`, largest `docs/digest/phases-2.md` (`195,182` B ≤ `204,800` B budget) |
| `python3 scripts/reader_schema.py fingerprint --check notes/phase91/Integration/baseline-blurbs.tsv` | **PASS** | `fingerprint: 0 problems` (all 950 pre-Phase-91 blurbs unchanged) |
| `python3 scripts/site.py build --strict --out /tmp/p91-site` & `site_acceptance.py` | **PASS** | `2,735` files written; 8/8 checks `ok` (`reader`, `coverage`, `reach`, `constants`, `tex`, `weight`, `sources`, `counts`) |
| `python3 scripts/phase29_constraint_synthesis.py` | **PASS** | `21,093` exact assertions, `0` floats, `0` failures (`624 ms`); 356 barriers validated |
| `python3 scripts/phase38_validate_inventory.py` | **PASS** | `coverage 959/959`, graph `781 nodes, 634 edges`, `356/356` barriers, `45/45` expansions |
| `notes/phase91/Integration/inventory.py --candidate HEAD` (`-I -B` and `-I -B -O`) | **PASS** | Byte-identical across both modes; SHA-256 `e11e9937c8097c40b4612028a9fb93382051581a6abd330877c23eae66914c26` |
| `notes/phase91/Integration/reviewer_map.py` | **PASS** | `26` pages vs `origin/main` (`c4cac311`); `7` pages since Phase 90 (`839efdb8`) |
| Double clean `scripts/reader_bundle.py --out` export | **PASS** | `diff -rq` confirms **byte-identical** exports on Hail (`manifest.json` SHA-256 `cde399faa47d56b168287db452e03937d31dc96ce5c74bd9f1aba90b6ea31fd0`; local Windows export `8a957332d9819866be2b77c0157cf3980c194b74c5164808b97b0d6f9021e555`) |
| Offline 320px Chromium browser test (`scripts/site_reader_browser.cjs`) | **PASS** | `Passed offline at 320px, JavaScript enabled = true` and `JavaScript enabled = false` |
| `scripts/check_external_inputs.py` | **RECORDED** | Offline: `42` sources, `25` unrefereed, `0` new Phase 91 `input_sources`; `--online` hit arXiv API access limits (`read timed out` local / `HTTP 429` Hail), recorded in `reviews/phase91/ExternalInputs.md`; zero statuses promoted |

## 4. Isolated Phase 91 Python Checker Replays on Hail

All 8 Phase 91 Python verifiers were copied to isolated scratch (`/tmp/p91-checkers/`) and executed in BOTH `python3 -I -B` and `python3 -I -B -O` modes with empty stderr, exit code `0`, and byte-identical stdout matching the committed LF fixtures:

| Script | Fixture | Bytes | SHA-256 (`-I -B` = `-I -B -O` = fixture) |
| --- | --- | ---: | --- |
| `notes/phase91/Binary/verify.py` | `expected.txt` | 425 | `cba96fd8be5d6dcdfe44de542ed275a0c4600f2baecdf802047e6a401e7acf72` |
| `notes/phase91/Collatz/Core/check.py` | `expected.txt` | 804 | `2a6273dbcf55889d70f0e5631b756ef513c5297a0a1d6fbcb9b13bad24e106b5` |
| `notes/phase91/Collatz/Edits/verify.py` | `expected.txt` | 1,671 | `6266d7938b09c1abecbee2e706ebdb0d23d1d40128bb212b7af068859dcafb19` |
| `notes/phase91/Distance/verify.py` | `expected.txt` | 574 | `d191266e2a26e1ffcd0b29327f73a9a7eedf45009f15decb0bc97ee7673584ea` |
| `notes/phase91/Transducers/verify.py` | `expected.txt` | 1,029 | `5ae6d2a1eb43b7a6ae6f3ae9714f0cf896486941e671dfbbbce1771131b20678` |
| `notes/phase91/Ternary/verify.py` | `expected.txt` | 695 | `8984779f14c4fb92aa0ead1e48bb56cae9e844d93b34948f07a3fdf0c3817ab4` |
| `notes/phase91/Ternary/cones.py` | `cones_expected.txt` | 37 | `7b4f0d23ebc26ae7a1ce9bab3cbfc1fd5be3fa2d26bcf1f6789912ec3899f9da` |
| `notes/phase91/Logs/verify.py` | `expected.txt` | 534 | `8d78c4444013f7e7a876ed6eaf7dd518f3e68303461bbb10304dab5a6860794c` |

All 7 negative-control modes of `notes/phase91/Logs/verify.py --negative <mode>` exited `1` with their exact rejection diagnostics in BOTH `-I -B` and `-I -B -O`:
- `incomplete-wait` (`REJECT omitted incomplete wait`)
- `g1-collinear-rank` (`REJECT collinear degree collision has rank 2 not 3`)
- `g1-wrong-gnorm` (`REJECT old g^m normalization fails at m=10`)
- `g2-reversed-weight` (`REJECT reversed Bezout weight fails on j=1 anchor`)
- `g2-beta-no-loss` (`REJECT Beta slice loses more than 1/(10*sqrt(m))`)
- `g2-unbalanced-beta` (`REJECT unbalanced Beta(3,3) exceeds balanced bound`)
- `control-linear-onset` (`REJECT linear onset excludes 21-bit constant runs`)

## 5. Cross-Family Review Repairs Recorded Before Lock `C`

- **Package A (`A-review.md`, 0/0/2):** Polished Minor 1 ($4 \mid P/r$) at `389c8ce6`.
- **Package B1 (`B1-review.md` 0/5/6 → `d8c4969e` → `B1-recheck.md` 0/0/3):** Repaired multi-affine generation cost, reverse sliding-to-aligned entropy seam, continuing prime bit orientation, Plasma/rStation/Case–Lutz attributions, and source paths; all 26 `Phase91CollatzCut` Lean theorems and 9,216 B1↔B2 interface checks passed.
- **Package B2 (`B2-review.md`, 0/0/3):** Added `.gitattributes` LF rule at `389c8ce6`; all finite/asymptotic bounds accepted.
- **Package C (`C-review.md` 0/2/7 → `d76e1ff3` → `C-recheck.md` 0/0/0):** Repaired raw vs. canonical stream distance hypotheses in Prop. 6.2(2) and ordinary C2 block seam count; 256,938 independent exact checks passed.
- **Package D (`D-review.md`, 0/0/4):** Accepted with minor notes; 1,820 LTE valuation pairs independently verified.
- **Package E (`E-review.md`, 0/0/4):** Independently compiled (`-DwarningAsError=true`), kernel-replayed (`leanchecker -v`), and axiom-audited across all 673 declarations (standard axioms only).
- **Package F (`F-review.md`, 0/0/1):** Accepted with minor notes after third independent from-scratch rational verifier and full 4,374-cell `figure.json` audit.
- **Package G (`G-review.md` 2/4/2 → `f46818e3` → `G-recheck.md` 0/2/1 → `635c88fe`):** Repaired both original Blockers (mixed score normalization $z = g y_0$ and cost-free $m = \Omega(d^4)$ regression) plus all remaining Theorem 2.2 items; `BC-09` unchanged.
- **Integration (`d3d2289c`):** Adjusted Figure 11 vertical spacing so x-axis label and footer are visually separated; fixed strict blurb lints on `GF-650`, `GF-654`, `GF-655`, `GF-656`, `LS-84` and duplicate `depends_on` relations on `GF-650`, `GF-656`.

## 6. Privacy, Scope & Read-Only Merge Probes

- **Outgoing commit privacy audit (`c4cac311..2def83f5`, all 110 commits across Phases 89–91):** `0` machine-local paths, `0` private manuscript/reader directories, `0` `_pins`, `0` personal emails or credentials, and `0` unposted manuscript PDFs (only `assets/figures/pdf/champernowne-minimax-profile.pdf`, `assets/figures/pdf/ternary-champernowne-separation.pdf`, and `review/Review.pdf`).
- **Read-only merge probes (`git merge-tree --write-tree`):**
  - Against `origin/main` (`c4cac31130434e490ffc1970884824e136cd8652`): exit `0`, zero conflicts, tree `8b7a6ebd6745570c9cf5b30b1bd8ea090a8e24a0`.
  - Against Phase 90 receipt (`839efdb8fcbd9fd18d306e78540d074de41e467d`): exit `0`, zero conflicts, tree `8b7a6ebd6745570c9cf5b30b1bd8ea090a8e24a0`.
- **Remote & PR status at verification:** `origin/main` untouched at `c4cac311`, `origin/research/phase-90-exact-discrepancy` at `839efdb8`, zero open PRs (`#28` latest, merged).

Finite computations certify only their stated finite inputs and bounds. Cross-model review is not independent human peer review.
