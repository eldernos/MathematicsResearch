# Phase 86 · Verification on Hail

**Passed at C.** Full verification had 468 passes including 414 Lean replays and zero failures. The runner lists 501 skips, all in the optional `python:verifier:*` group gated by `--include-verifiers`. The prescribed full command does not request that group. The new Phase 86 finite checks ran separately in both modes as detailed below. The separate Python run passed 1,183 tests with zero skips. The checkouts were clean at entry and exit. This receipt is the only addition after C. It will be linked from the next chronology refresh, following the same convention as the [Phase 85 receipt](../phase85/Verification.md).

| Pin | Commit | Tree |
| --- | --- | --- |
| Dispatch | `17e083832c2c20e5dfa7fa2a28b810eeb9a65f41` | `d2fc5f89bde019bede0769082a802c6ec604016c` |
| S · reviewed sources | `e8ec808671ffd4fcbecf769590b7a64f05a0e89e` | `872bcbb6f4a0b9ec2de98f650dd4dba2d3083859` |
| C · source lock | `a415c2057a6e02647dadd51e2837a850562f4e96` | `b19615c2753e486de2bd93ffe9bfa82933d178a0` |

Full history, detached Linux checkout, 21 original tags, pinned Lake dependencies, Lean 4.36.0, Python 3.14.4, Node 24.22.1 and Git 2.53.0. The installed Node runtime was included on PATH for the JavaScript tests. The independent site, replay and standalone test jobs used separate detached copies of C. No hosted CI result is asserted.

## Reproduction and results

| Command | Observation |
| --- | --- |
| `python3 scripts/lean_units.py sync` and `check`, `lake build`, `lake env lean Audit.lean`, `NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean` | Replayed at `0d52a373` with 9,476 build jobs. No Lean change since. 413 modules in seven acyclic units, 5,867 indexed theorems and lemmas, 259 declarations in the ten new modules under the audit counting convention. The separate nine-module Bin replay also passed. |
| `python3 scripts/check_external_inputs.py --online` | Exit 0. 41 sources, 24 not yet published after refereeing. [Exact comparisons and access limits](ExternalInputs.md). Neither Krisman preprint is treated as refereed. No status changed. |
| `python3 scripts/portal.py build` and `check --strict --require-blurbs` | 876 records and 667 Markdown files. Clean regeneration. The inherited warnings concern missing inputs at GF-483, 529, 543, 549 and 557–559, and an audit locator for GF-526. |
| `python3 scripts/reader_digest.py check --strict --on-disk` and `python3 scripts/reader_schema.py fingerprint --check notes/phase86/Reader/Schema/baseline-17e08383.tsv` | 876 summaries on 68 pages, maximum 195,092 bytes, maximum 280 characters per summary. All 860 original non-summary fingerprints agree. [Review ledger](Reader/README.md) and [engineering recheck](G-recheck.md). |
| `python3 scripts/site.py build --strict --out site` and `python3 scripts/site_acceptance.py site` | 2,495 files. Reader, coverage, reach, constants, TeX, weight, sources and counts passed. The offline browser test also passed at 320 pixels with and without scripting during integration. |
| `python3 scripts/phase29_constraint_synthesis.py` and `python3 scripts/phase38_validate_inventory.py` | 20,444 exact assertions, zero floats or failures. 876 of 876 results, 764 nodes, 634 edges. Roster sizes 50, 27, 15, 28 and no change to benchmark status. |
| `python3 review/build.py --pdf` and `python3 review/build.py --check` | Current at S. Verified 76 pages, 876 unique search entries with the correct summaries and digest links. All eleven formerly local PDF targets are now pinned. |
| `python3 scripts/refresh_proof_sources.py apply . "$S" --write` then at C `python3 scripts/refresh_proof_sources.py check . --snapshot "$S" --only-lock-diff` | 17 sources and 1,450 notes. Only the proof README, rules, sources and engine pin changed. |
| `VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache` | Exit 0, 2236 seconds, 468 passes. The aggregate Python check took 1,120.071 seconds. |
| `python3 -B -m unittest discover -s scripts -p "test_*.py"` | Exit 0, 1,183 tests in 1,130.321 seconds, zero skips. Rejection messages including those from the glossary are expected negative tests. |

Full log SHA-256 `e1dadf28d51e463403e34ae7054ac06ca4bd681945eefd5942891f153c4f4445`. Standalone test log `2222af8d3d75c10e3c283744c58d3be118d1761efb5974dd6ba1ee90aa7fcfbe`. Site and replay log `5a356599c9e606fb856ffbcba919b9220abf6022e40ab096d5c61ce6bdeff4d9`.

## Finite checks

Run the following under `notes/phase86/` from clean temporary directories with `python3 -I -B`, then `python3 -I -B -O`. Each exited 0 and matched its committed fixture byte for byte in both modes. The Early script is `replay.py`. Elsewhere use the named script with `.py`. Finite checks establish only the stated finite facts.

| Directory, program and option | SHA-256 in each mode |
| --- | --- |
| `Selection/Early replay expected` | `75acb4a8ab07950f70f123e3f31e2f6031f6befdfc1968bbcb4380b02e64c109` |
| `Selection/Wide checker expected_output` | `d2847d3d0d28c2eb5bc210e3d204bfb6d8af71e5ca174a0e368656189bdb8053` |
| `Separation checker expected_output` | `d21c0a85c5cb8e875ab52b4d7fdc754e77d5c0c747c5888c45ecfb56a4fc2615` |
| `Separation transfers transfers_expected` | `965e53ee44d62b703f19ba6917614cd1b60a791d4525cce95cbacfd023c43e49` |
| `Logarithm checker expected_output` | `959d1adc7a099b401e835aacc474704b26eaedb496f2c71656435a6a84e30c37` |
| `Logarithm check_moving expected_moving` | `39443c1c8fd16e151654eb05b3402d702109898b80099f56c1b74bfc64caa3e1` |
| `Mixed checker expected_output` | `5d2693aed9253174d665a36b91a761c06a7d079db7f56d8a2d329dccde6ffd5f` |
| `Endpoints checker expected_output_quick --quick` | `f5a32179d404b008ae9baebb2378bdef29aef12b064fb5fd6d817802c0560650` |
| `Endpoints checker expected_output` | `7b8d0ed86126cc319ca72e513870cb1937cc52aaeca94cf300f46b50917faff1` |

The [baseline and reviewer map](../../notes/phase86/Integration/README.md) matched across modes. The map covered 44 pages. The [synthetic replay](../../notes/phase86/ReleaseEngineering/README.md) passed 90 tests and all ten workflow comparisons per mode. The [second recheck](H-recheck-2.md) confirms the compound storage and response fault repair. No live request, account or pending marker was used. See [public status](Publication.md).

## Earlier attempts and corrections

- The strict site build caught private host names in GF-344 and GF-346, including a recurrence in an editorial patch. The revised summaries and validator passed. A preliminary digest test caught concurrent regeneration of watched files. Its rerun on stable inputs passed, as did 107 final reader tests and 27 verification-runner tests. Early reviews before the lock refresh saw two expected stale proof pins.
- The first snapshot `71713da8` and lock `b4c1c6d3` were superseded for PDF portability. Their eleven local PDF destinations were already present on the public Phase 85 branch. The next snapshot `3e205b15` and lock `79f576e3` fixed them. The aggregate unit check exceeded 900 seconds at both old locks. Both standalone runs passed. The second obsolete driver was stopped after timeout. Updating a shared scratch wrapper also interrupted the old summary output. Neither old wrapper is used as passing evidence.
- Commit `8eaf21c9` gives combined discovery 1,800 seconds while preserving the 900-second timeout for each individual Python check and the one-hour Lean timeout. It also preserves backups after a second interrupt, tests rejected previews and links both generated indexes to the digest. The final snapshot and lock above supersede the earlier attempts. No gate was removed.

## Outgoing evidence

Main `7823139193cb44a1836ba78dd343b43c3e3334b5` was an ancestor of C. Its read-only merge probe returned C's exact tree. The diff at C contained 455 commits, 789 paths, 164,934 insertions and 676 deletions. Versus the Phase 85 tip the diff was 273 paths, 55,854 insertions and 266 deletions. The receipt adds one commit and one path. No tag, workflow, release archive or earlier research branch was changed. Whitespace checks are clean from dispatch. The 32 inherited reports against main are in prior phases' Markdown reviews and receipts.

The [outgoing audit](Outgoing.md) and [merge assessment](MergeReadiness.md) describe restrictions, publication boundaries and review order. At C the outgoing checker covered all 455 commit messages and 1,783 blob versions including superseded objects. There were zero blocking matches and 78 reviewed matches. Both modes produced SHA-256 `2cb0402ed4adcb94254815853da0d4699b18fd5dbd711ad13e14299cde9e4e57` in the detached clone without private refs. Local comparison against private-only object IDs and receipt-only diff verification are repeated before pushing. Only the research branch is eligible. A draft PR or the branch push alone does not refresh Pages.

Cross-model review is not independent human peer review.
