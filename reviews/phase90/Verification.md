# Phase 90 · Verification on Hail

**Full verification passed.** The clean uncached run at lock commit `C` took 1,843 seconds. It passed all **511** executed checks, including **457** Lean kernel replays (`NormalityChecker` and all 456 submodules across 7 acyclic units). The full tier excludes 501 optional historical phase verifiers by default. Independent test discovery passed all **1,184** tests in 868.046 seconds with **zero skips**. This receipt is the only file committed after `C`; its chronology link belongs to the next refresh.

| Pin | Commit | Tree |
| --- | --- | --- |
| Dispatch | `ab432f5417bc4a3bdcd9e9bd69131ad7add4cfb5` | `d18cd57273e27dca62b833947f9021c218ab1d03` |
| S · reviewed sources | `63a3e78ee866cc1da6958757c68380dd5f502e9f` | `bd179fbc6c1ec4106d1278ed55c867995c69f70b` |
| C · checked lock | `496fd0284dd25aa0bc5b87e20f1be8374a809568` | `47988e722878f4bf516162614a88619264b6933b` |

The isolated full-history Linux checkout on Hail (`Linux 7.0.0-43-generic`) was detached at `C` with all 21 original release tags and confirmed clean (`git status --short` empty) both before and after verification. Tool versions: Lean 4.36.0 (`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`), Lake 5.0.0-src+611c117, Python 3.14.4, Node v24.22.1, pdfTeX 3.141592653-2.6-1.40.29 (TeX Live 2026), `pdfinfo` 26.01.0, and Git 2.53.0. No timeout, warning, test, or exclusion policy was relaxed.

## Reproduction

| Command | Observation |
| --- | --- |
| `python3 scripts/lean_units.py sync` and `check`, `lake build`, `lake env lean Audit.lean`, `NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean` | Integrated at `8c4c5fa7`. 9,576 build jobs. Seven acyclic units contain 456 modules (five added in Phase 90: `Phase90Profile`, `Phase90GuardBudget`, `Phase90GuardBridge`, `Phase90GuardSpec`, `Phase90GuardTheorem`). The declaration manifest contains 6,356 named public theorems and lemmas (+162). All 107 integrated Phase 73–90 modules pass `Audit.lean` with standard axioms (`propext`, `Classical.choice`, `Quot.sound`) only; `Phase90Profile.arithmetic` uses `[propext]` alone. Each new module passed `-DwarningAsError=true` and `leanchecker -v` ([A2 review](A2-review.md), [D audit](D-review.md)). |
| `python3 scripts/check_external_inputs.py --online` | Exit zero. 42 external inputs, 25 unrefereed, zero Phase 90 dependencies. [External inputs review](ExternalInputs.md) records no status promotions. |
| `python3 scripts/figures/build.py --check`, `python3 scripts/portal.py build`, `python3 scripts/portal.py check --strict --require-blurbs` | All 20 figure variants (including new Figure 10 `champernowne-minimax-profile-{light,dark}.svg`/`.pdf`/`.csv`) are current. Portal verified 950 registered results, 674 Markdown files, links, anchors, identifiers, topics, and figures, with only the 8 inherited Phase 60 warnings (`GF-483`, `GF-529`, `GF-543`, `GF-549`, `GF-557`–`GF-559` missing `inputs`; `GF-526` `companion_floor_carry` locator). |
| `python3 scripts/reader_digest.py check --strict --on-disk` and `python3 scripts/reader_schema.py fingerprint --check notes/phase90/Integration/baseline-blurbs.tsv` | 950 of 950 results have a blurb (0 pending, maximum 280 characters); 71 digest pages, largest `docs/digest/phases-2.md` at 195,182 bytes (budget 204,800). All 942 dispatch-baseline fingerprints matched with zero problems and zero exceptions. |
| `python3 scripts/reader_bundle.py --out` (two clean detached exports at `C`), `python3 scripts/site_acceptance.py`, and `CHROMIUM=/usr/bin/google-chrome node scripts/site_reader_browser.cjs` | Both clean detached exports wrote 2,696 site files (2,697 hashed entries in `manifest.json`) and matched byte-for-byte (`diff -rq` exit 0). All eight `site_acceptance.py` gates (`reader`, `coverage`, `reach`, `constants`, `tex`, `weight`, `sources`, `counts`) passed. Offline 320px browser smoke test passed with `javaScriptEnabled = true` and `javaScriptEnabled = false`. |
| `python3 scripts/phase29_constraint_synthesis.py` and `python3 scripts/phase38_validate_inventory.py` | 20,971 exact assertions with 0 floats and 0 failures. Coverage 950/950, 778 graph nodes and 634 edges. All four permanent rosters remain untouched (`BC` 50, `BF` 27, `EOP` 15, `OB` 28; zero benchmark status changes). |
| `python3 review/build.py --pdf` and `python3 review/build.py --check` | Fresh at `S` (`review is current`). Rebuilt `review/Review.html` (6,036,135 bytes) and 84-page `review/Review.pdf`, covering commits through ordinal 1613 (`review/commits.tsv`) and `review/phases/90.html`. |
| `python3 scripts/refresh_proof_sources.py apply . "$S" --write` followed at `C` by `python3 scripts/refresh_proof_sources.py check . --snapshot "$S" --only-lock-diff` | Exit zero (`state: verified`). 17 sources, 1,534 notes, 950 results, 353 barriers, 6,356 declarations. Lock-only delta limited to the four proof-index files (`docs/engine/proof/{README.md,rules.json,sources.json}`, `scripts/arithmetic_engine/proof_index.py`). |
| `VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache` | Exit zero (`Result: pass`) in 1,843 seconds: 511 executed checks (457 Lean replays, `lean:build`, `lean:audit`, `lean:localized-joint`, `lean:source-coverage`, all `docs:*` and `papers:*` checks, `python:unittest`), 470 eliminated duplicates, fallback `no`, 501 optional phase verifiers excluded. |
| `python3 -B -m unittest discover -s scripts -p "test_*.py"` | Exit zero (`OK`, 0 skips) across all 1,184 tests in 868.046 seconds. |

Log SHA-256 digests on Hail at `C`:

- Full verification log (`verify.sh --tier full --no-cache`): `0c3ee19354db35cdbd09e3fdc0275720eb106c1df6cd1b6a9736030b2f0af84b`
- Standalone `unittest` log: `646ce3b521ae948f7092ab9fcefc08abb1ff144c4b8f8753d79d24bdb5e9226c`
- Site, reader-bundle, browser, inventory, and portal replay log: `38b7df7a4daf4174c226451fc4fa37a62ef10b8c2dc81087903e09b429f7b35e`
- Offline reader `manifest.json` at `C` (Hail Linux export): `874ce9faa032d717b659da8169d53cceb1679d7fb4afb0e1c7d81b3c8b29e1b6`

## Exact Phase 90 checks

Run `python3 -I -B` and `python3 -I -B -O` from an isolated scratch copy of `notes/phase90/`. All five checkers exited `0` with empty `stderr` and byte-identical LF `stdout` matching their frozen fixtures in both modes.

| Script (under `notes/phase90/`) | Fixture | Bytes (LF) | SHA-256 in both `-I -B` and `-I -B -O` |
| --- | --- | ---: | --- |
| `Profile/certify_minimax.py` | `certify_minimax_expected.txt` | 1,642 | `b6b7a7781839779fdf7a8d0c3df8877fabeda7b0eebd52988b95ce7446be5f5e` |
| `Extremizers/vertices.py` | `expected.txt` | 854 | `87f64d9e63a4b36889eb0af9b249f177dc8cda03c97d1e5eb4d5c8a5e64bfe97` |
| `Field/verify.py` | `expected.txt` | 512 | `f5e576d9d72b06d90dad014f4240a99e958bdfb3249b37e50cd71edfa01eef42` |
| `Logarithms/checker.py` | `expected.txt` | 599 | `b6f47bf08193963d0e885802ecd3906e4925ba329223c528720c818c132913cc` |
| `Natural/check.py` | `expected.txt` | 930 | `f1297eaa27731f091d3d61ac5f1ad33ad316312aded0614c7bd9e7e3d0782843` |

Corrupt-certificate and negative controls:

- `Profile/certify_minimax.py` runs 10 internal corrupt-certificate rejections and enforces zero `ast.Assert` and zero `ast.Div` via AST audit.
- `Extremizers/vertices.py` runs 5 internal corrupt-certificate rejections.
- `Logarithms/checker.py` ran all four external `--negative` flags (`incomplete-wait`, `shifted-center`, `sign-reset`, `sturmian-onset`) in both `-I -B` and `-I -B -O` modes (8 runs): every run exited `1` with 0-byte `stdout` and exact expected LF `stderr` diagnostic.
- `Integration/inventory.py --candidate HEAD` matched byte-for-byte between `-I -B` and `-I -B -O` (SHA-256 `ded5e59dc56ad3290610aeb499a05ed410de337b2b38bc6d875e3846a5777e58`). `Integration/reviewer_map.py` exported 20 cumulative pages against `origin/main` (`c4cac311`) and 7 Phase 90 pages against the Phase 89 receipt (`d5dc80de`).

Finite computations establish finite facts only. Cross-model review is not independent human peer review.

## Corrections, provisional failure, and merge readiness

**Review corrections incorporated before `S`:**

- **Package A1 (`GF-645`, `BA-353`):** Independent review ([A1-review.md](A1-review.md)) refuted local maximality of $z^{(4)}$ at $t^{(4)}$ via $D_{27909} > 0$, corrected the reversed-quantifier witness to $575780/2^{20}$, tightened the two threshold conditions in Lemma 5.1, added an exact zero-tolerance 15-line doubling proof for $\Psi(1/3)=1/3$, and recheck ([A1-recheck.md](A1-recheck.md)) fixed a set-membership slip in §3.3.
- **Package A2 (`GF-645`–`GF-647`):** Independent review ([A2-review.md](A2-review.md)) caught an arithmetic slip in the diagonal-doubling refutation ($A(0,1/2)/2 = 1/4$, not $0$; still $\ne 3/8$), fixed in `443bbc6d`.
- **Package C (`CC-98`, `GF-648`, `BA-351`):** Independent review ([C-review.md](C-review.md)) rejected claims closing Phase 89 `History` §D2 and `CrossBase` §F3; all five rejected claims were withdrawn cleanly, `BC-05` was corrected to `BC-09` ($\ln 2$, Open), Theorem 4.1's floor-rounding and complementary-word proof was repaired, and recheck ([C-recheck.md](C-recheck.md)) closed the final Taylor numerator and zero-carry threshold wording slips.
- **Package E (`GF-649`, `BA-352`):** Independent review ([E-review.md](E-review.md)) found counterexamples to Theorem A's unanchored initial cut and Theorem C(6)'s naive upper-complement failing lift; repairs added exact anchor hypotheses, no-wraparound failing lifts in $(L_i, 2L_i)$, and full executed coverage, and recheck ([E-recheck.md](E-recheck.md)) closed the hatted deletion threshold, 45-$d$ sweep, and admissible anchor sharpness controls.
- **Packages B (`LS-82`) and D (`LS-83`):** Passed independent cross-family review ([B-review.md](B-review.md), [D-review.md](D-review.md)) with zero Blockers and zero Major findings.

**Provisional full-run failure and repair:**

- A provisional Hail full run on `3bda5ebade3ce1283fc9b953d079a4003961c25b` passed 510/511 checks and failed solely on `lean:audit` because `scripts/verification/runner.py` still expected the Phase 89 count of 102 modules (`Phases 73–89`) instead of the 107 integrated Phase 73–90 modules. Commit `e7128da9` updated `scripts/verification/runner.py` and `scripts/test_verification_tiers.py`; `review/Review.html` and `review/Review.pdf` were rebuilt at `S = 63a3e78e`, the proof lock was refreshed at `C = 496fd028`, and the complete Hail rerun reported above passed 511/511 checks and 1,184/1,184 unittests with zero skips.

**Privacy and merge probes at `C`:**

- Scanning all outgoing commits from dispatch `ab432f54` through `C` (`32` commits, `165` paths) found zero private manuscripts, zero credentials or personal addresses, zero Windows local paths, and zero private delivery references. The only newly added PDF is the public figure `assets/figures/pdf/champernowne-minimax-profile.pdf` alongside the rebuilt `review/Review.pdf`.
- `origin/main` remains at `c4cac31130434e490ffc1970884824e136cd8652` (Phase 88 merge commit, tree `bd37fb7d28c51ec5245b4f74fad2ec22cd55d83b` equal to merge-base `75c0243a`). Phase 89 (`research/phase-89-digit-persistence`, `d5dc80de1f326dd239d5dbde65f5d08aabc14926`) remains unmerged with no open PR. Read-only `git merge-tree --write-tree` probes at `C` against both `origin/main` (79 commits ahead, 274 changed paths) and `origin/research/phase-89-digit-persistence` (33 commits ahead, 166 changed paths) exit `0` with exact tree equality `47988e722878f4bf516162614a88619264b6933b`. See [Publication.md](Publication.md) for the public preprint record.
