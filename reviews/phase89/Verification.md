# Phase 89 · Verification on Hail

**Full verification passed.** The clean uncached run took 5110 seconds. It passed 506 checks, including 452 Lean replays. The full tier excludes 501 optional historical verifiers by default. Independent discovery passed 1,184 tests with no skips. The receipt is the only file added after C. Its chronology link belongs to the next refresh.

| Pin | Commit | Tree |
| --- | --- | --- |
| Dispatch | `44e76ecf6e7057de095171fda54229e70e298da3` | `045d59237d26884a4271377d211244062034fa08` |
| S · reviewed sources | `e5b4224e62e86a4c3abb17c010f9202ba0d3a4d9` | `9aaee3cd5ed1348f72e6d64542e9084e0959497f` |
| C · checked lock | `8bf09a00dd26a7018ae08a1fce51a7c7c927e36e` | `361cb7af9ce828193ed290c4b612c462441de4b9` |

The separate full-history Linux checkouts were detached at C with the original 21 tags and clean before and after verification. Lean 4.36.0 with the pinned dependencies, Python 3.14.4, Node 24.22.1 and Git 2.53.0 were used. No timeout, test or exclusion policy was relaxed.

## Reproduction

| Command | Observation |
| --- | --- |
| `python3 scripts/lean_units.py sync` and `check`, `lake build`, `lake env lean Audit.lean`, `NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean` | Integrated at 93ec81ed. 9,566 build jobs. Seven acyclic units contain 451 modules. The index contains 6,194 public statements. The twelve new modules accounted for 428 audited declarations with generated names. Each passed `lake env lean -j2 -DwarningAsError=true` and `lake env leanchecker -v`. [Joint and persistence statements](GI3.md) and [sparse implications](AB-final.md). |
| `python3 scripts/check_external_inputs.py --online` | Exit zero. 42 sources, 25 without verified refereed publication. [Review](ExternalInputs.md) covers the unchanged register. The Borwein–Bradley alert still lacks a clause comparison. No status promotion. |
| `python3 scripts/figures/build.py`, `python3 scripts/portal.py build` and `python3 scripts/portal.py check --strict --require-blurbs` | Clean regeneration and 673 Markdown files checked. Seven inherited missing-input warnings at GF-483, 529, 543, 549, 557–559 and one audit locator at GF-526. |
| `python3 scripts/reader_digest.py check --strict --on-disk` and `python3 scripts/reader_schema.py fingerprint --check notes/phase89/Integration/baseline-blurbs.tsv` | 942 of 942 summaries, maximum 280 characters. 71 pages, largest 195,182 bytes. All 919 prior fingerprints survived without exceptions. |
| `python3 scripts/site.py build --strict --out site` and `python3 scripts/site_acceptance.py site` | 2,665 files, eight gates passed. Two fresh `python3 scripts/reader_bundle.py --out` exports matched at C. Verified 2,666 hashes. `node scripts/site_reader_browser.cjs` passed offline at 320 pixels with and without JavaScript. Additional navigation checks covered all 23 new results. |
| `python3 scripts/phase29_constraint_synthesis.py` and `python3 scripts/phase38_validate_inventory.py` | 20,856 exact assertions with zero floats and failures. Coverage 942/942, 775 nodes and 634 edges. Roster counts remain 50, 27, 15, 28. |
| `python3 review/build.py --pdf` and `python3 review/build.py --check` | Fresh at S. Checked all 942 search summaries and digest routes. The 82-page PDF contains 1,123 links. No local home path found. |
| `python3 scripts/refresh_proof_sources.py apply . "$S" --write` followed at C by `python3 scripts/refresh_proof_sources.py check . --snapshot "$S" --only-lock-diff` | 17 sources and 1,522 notes. The only changes were the proof README, rules, sources and engine pin. |
| `VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache` | Exit zero with 506 passes and 501 optional exclusions. |
| `python3 -B -m unittest discover -s scripts -p "test_*.py"` | Exit zero in 1871.949 seconds. Expected rejection diagnostics were retained. |

Log SHA-256 values

- Full `d4a30d278de38a1b6be696ad8ac7aa85612bada91f42cb56693a4b8a477673c1`
- Standalone `c8c9c4a55488ebca56d322c0207b61d7792787f0555f01e149dc210d59a2dd46`
- Site and replay `1d895a1451d6c7e5a259979f7b4bc028fccab9f2e52093b5a24273ee1061ccad`
- Offline reader manifest at C `fe7416ddf9df4510e98c232f12a1ce36956f35235643db29976b2a217ba7339f`

## Exact checks

Run `python3 -I -B` with each absolute script path from a clean temporary directory, then add `-O` and repeat. Paths below are relative to `notes/phase89`. Both modes returned zero with empty stderr and matched the LF fixtures. Use `--check` for Guarded. The twelve separate negative invocations in each mode returned one without tracebacks. They cover the analytic seam, carry, precision, norm, cross-base endpoints, threshold and fixture, guard override, three history controls and removal of the parity defect. The [inventory and map](../../notes/phase89/Integration/README.md) also matched across modes.

| Script | Fixture | SHA-256 in both modes |
| --- | --- | --- |
| `Analytic/checker.py` | `expected_output.txt` | `9967313d16eed787ddc9e135296311adfdb7ac0f7726bae87c6d7255d333b9fe` |
| `Applications/checker.py` | `expected.txt` | `d877aea9ef12b78808c044b69b3344a0098debc3c97edc831166e3fffe8cfde3` |
| `Applications/deadlines.py` | `deadlines_expected.txt` | `4763aa72d432c07c66ed5343aac705049b1aa54d94d2155d5d90faf8cbf24e6b` |
| `Certificates/checker.py` | `expected.txt` | `9b1bbfec053cc0775801c90ac7e4bc0386b52fbe96e3cb1d49480eb68044eefb` |
| `CrossBase/check.py` | `expected.txt` | `d9750bfd871e88f56f12d848f13ff2a01a27203f6f517a5ed199f340e0bb9300` |
| `Guarded/guarded.py` | `expected.txt` | `3c77c2da0b0d157e19e39cd270bcc9f7448eb56a43874d02d5ca6ead41cb6ec3` |
| `History/check.py` | `expected.txt` | `038691053116052a4196bef8e14c4c4d81fec3287026f6ffa4b22a535773cbb9` |
| `Natural/check.py` | `expected.txt` | `be6ee5c7973cf6f5c4aa43037d484b07833401810932658d50b71e31620e0834` |
| `Persistence/check.py` | `expected.txt` | `b68d00a53a71943cdf874a9f1fcc5df53088c84ef7ebc71773bd425613599dd4` |
| `Persistence/independent.py` | `independent_expected.txt` | `bdccf13908dd71e0a0ec3367bc58f05e50e3c019ea26ed8893a650851a803b10` |
| `Persistence/profile.py` | `profile_expected.txt` | `e9daf77f3d749f42fbaaa5ba6ce270e7446bb6622ba413e677622c15ba93c1ff` |
| `Sparse/background.py` | `background_expected.txt` | `08f584d28cce5b30b7640310f6c71a2415283350128a4dcc5c416428d3474829` |
| `Sparse/checker.py` | `expected.txt` | `8f79ff1861a3216989b13e5718fe375ef34bb6cef6f2ac56059a7f3ab2fb3bb0` |
| `Transitions/check.py` | `output.txt` | `7e3d7b1320c121e3c6381dc6c9f686f4654d55c1fdb94d93b15f58672dc771de` |

These certificates establish finite facts only. The checker for each of the seven constants certifies a finite word or orbit sample, and the integral and recurrence proofs are separate arithmetic evidence. Cross-model review is not independent human peer review.

## Corrections and limits

A single term in the binary profile can be positive. Two independent challenges found the same counterexample. The [replacement proof](../../notes/phase89/Persistence/Profile.md) telescopes the combined cost. The [recheck](CH-final.md) confirms both signed discrepancies, the input class and all seven deadline constants. The original all-prefix cap of 1/9 did not require the initial histogram on the fully specified number. The arbitrary-past result states where it matters. The sparse comparison required a logarithm conversion and a finite-lookahead argument. The first spacing of two in the exponential insertion rule occurs one step earlier when M is at least two. See [the boundary review](AB-final.md).

Two original finite checks lacked an accessible source mount. Clean repository replays on Hail now include those files. The first portal generation flagged quantifier ordering. It was corrected without changing the schema. A provisional full run on 6fc3550a was stopped after review identified ambiguous summaries, including the difference of the two shifted products. The source was revised, the review regenerated and the proof lock refreshed before the complete rerun reported here.

The main tip c4cac311 has the same tree as the Phase 88 receipt 75c0243a and includes it by ancestry. Both merge probes at C return its exact tree. The same 45 outgoing commits cover 213 paths and 256 blob versions against either base. Neither the blocking scan nor the comparison with 80 private-only commits across 52 refs found a private object. The three manual checks concerned the running review PDF, a historical public lineage label in the HTML and the generated dependency map covered by the existing CI workflow. No manuscript or CI source changes were introduced. See [the reading order](MergeReadiness.md) and [public versions](Publication.md).
