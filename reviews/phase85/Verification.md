# Phase 85 verification receipt

Hail completed verification on 22 December 2026 UTC. The clean, detached checkout had full history, all 21 tags, the pinned Lake manifest and Lean 4.36.0. It was clean again after testing. Cross-model review is not independent human peer review. Finite computations establish only the stated finite checks.

## Revisions

| Revision | Commit | Tree |
| --- | --- | --- |
| Dispatch | `3d467564d4fb0f0c97474da0f6aac20b8861fbaa` | `9bc3fb37f42dc7d8dd09a9cdca339ccb58b43a5f` |
| Snapshot S | `22bfd4761c3aa7fc4e5a53034490cc15c431cec7` | `d78ada9508c0611f45a1ecaf6698272c1a73873c` |
| Verified lock C | `b31fefe010ab5ae6dcbc1cef7b39563f664639c3` | `c616b4a57c943fd3f7ca3fd753148be24925e25e` |

The Phase 84 receipt `3bec1c92` precedes dispatch. At C the range from `origin/main` (`7823139193cb44a1836ba78dd343b43c3e3334b5`) contains 359 commits, zero behind. The read-only merge probe returned C's tree. The receipt commit adds only `reviews/phase85/Verification.md`, bringing the outgoing range to 360 commits and the dispatch-to-tip range to 76. No merge or hosted CI result is asserted.

## Verification on Hail

| Command | Observed result |
| --- | --- |
| `python3 scripts/lean_units.py sync` and `check`, `lake build`, `lake env lean Audit.lean`, `NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean` | Integrated at `91de66b9`. 403 modules in seven units, 9,456 build jobs, 300 audited declarations in the five new modules, 5,792 named theorems and lemmas. No later Lean changes. |
| `python3 -B scripts/refresh_proof_sources.py check . --snapshot 22bfd4761c3aa7fc4e5a53034490cc15c431cec7 --only-lock-diff` | Verified 17 sources. Only the proof README, rules, sources and Python pin changed since S. |
| `VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache` | Exit 0 at C, 1,914 seconds, 458 passes. Includes 404 Lean replays, build, audit, theorem index, documentation, papers and Python tests. |
| `python3 -B -m unittest discover -s scripts -p 'test_*.py'` | Exit 0 at C, 1,061 tests in 684.371 seconds, five skipped, no failures or errors. |
| `python3 -B scripts/site.py build --strict --out site` and `python3 -B scripts/site_acceptance.py site` | Separate clean checkout of C. 2,448 files. Coverage, reach, constants, TeX, weight, sources and counts all passed. |

Full-run log SHA-256 `a3e30479a1252abc7be39fcbcf7df9aea14e8bd89c7301713eb3bdfacf45b5ec`. Standalone test log SHA-256 `995026629b50270328f44a0a402c9a838aebf7c435f0a16e758475b7af76589b`.

The superseded lock `4df935ea` failed the inventory and barrier checks. Commit `ef44d73e` added all seven missing classifications, updated the atlas metadata and added BA-337 to the graph. Direct runs of `scripts/phase38_validate_inventory.py` and `scripts/phase29_constraint_synthesis.py` passed with 860/860 results, 762 nodes, 634 edges and 20,364 exact assertions. The strict portal check passed with 598 Markdown files and the eight inherited GF warnings listed in [MergeReadiness](MergeReadiness.md). The proof map was regenerated at `7ab8b58f`. The running review PDF was rebuilt and `python -B review/build.py --check` passed at S with 1,341 ledger entries through the inventory correction. C and this receipt are the two subsequent nonexempt commits for the next ledger update. The phase card's receipt list was empty at S. Register this real receipt in the next chronology update before merge, preserving the receipt-only tip.

## Exact replay at C

In each directory under `notes/phase85/`, run `python3 -I -B checker.py` and `python3 -I -B -O checker.py`, using `baseline_audit.py` for Integration. Both outputs matched the committed `expected_output.txt` byte for byte. Integration checks the pinned baseline. The Common miniature includes floating-point tolerance tests.

| Folder | SHA-256 of each output |
| --- | --- |
| Common | `c5ee98c6164cca66a8dafcc081404d940d51d6d6a8f8ed6b6dbe0e8581f454ca` |
| Efficient | `2adabc107887a94813c20623a19c0f18194f635233e6d65217c12783198e890f` |
| Field | `4d5eafebe50e73f4ba7392e5246e26af7c14af42471f878ae611bb51903e5a65` |
| Integration | `28e94a37e2201cae6bb14b9b34bfac7f458bfe3f47a2ced7450af393fab37ca0` |
| Mixed | `6afd43ce6ca15cc1e12b2567f74d749bc43028f4e78b2dcb3cbe586648724260` |
| Recombination | `16ea762d45e1df0caad80be41327f03a3627525671fbe6660f5a163479eec9cc` |

The [offline release replay](../../notes/phase85/ReleaseEng/README.md) against the dispatch publisher passed 80 tests per mode and matched both streams on ten synthetic choices. Live submission is separate from research verification. No manuscript or private control record belongs to this branch.

## Evidence and limitations

All 797 results on main remain present. Phase 85 adds LS-44 through LS-50 and BA-337, for 860 results and 337 barriers. The four rosters retain all 120 records, with ten added registry links and no status changes. The [external-input audit](ExternalInputs.md) and the rerun of `python3 scripts/check_external_inputs.py --online` covered 41 sources. The register retains 24 provisional entries, including the published Borwein–Bradley work whose journal equation could not be inspected. No inference on original digit frequencies follows from the subsum results. See [Results](../../notes/phase85/Results.md) for the separate proof scopes.

The [independent outgoing audit](MergeReadiness.md) covers the first 348 commits. The final comparison extends it through the regenerated figures, updated source audit, running review, inventory corrections and proof locks. Review-only changes, synthetic strings and public path references are distinguished from private release material. No technical merge conflict was found. Publication, further research and a merge remain separate actions.
