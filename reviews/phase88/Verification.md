# Phase 88 · Verification on Hail

**Full verification passed.** The clean uncached run took 2203 seconds. It passed 494 checks, including 440 Lean replays. The full tier excludes 501 optional historical verifiers by default. Independent discovery passed 1,184 tests with no skips. The receipt is the only file added after C. Its chronology link belongs to the next refresh.

| Pin | Commit | Tree |
| --- | --- | --- |
| Dispatch | `bfd69d2580c3eaf79b5a867c2144812a8d22ba29` | `dfe9dbaa7e64991723ad27b1bccd0e655e4424d2` |
| S · reviewed sources | `476f2277372e4eb50dafcade8591ffde87de01a3` | `0aa9fa9964550ab073f8fbd55fe2417e159cd873` |
| C · checked lock | `dee9ec83eaf8a94b8ee0ffadf6d4b7f05d3ee9cb` | `d4330168e86f31292b16d772b17b7511de81c1a0` |

The separate full-history Linux checkouts were detached at C with the original 21 tags and clean before and after verification. Lean 4.36.0 with the pinned dependencies, Python 3.14.4, Node 24.22.1 and Git 2.53.0 were used. No timeout, test or exclusion policy was relaxed.

## Reproduction

| Command | Observation |
| --- | --- |
| `python3 scripts/lean_units.py sync` and `check`, `lake build`, `lake env lean Audit.lean`, `NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean` | Integrated at 23cc252a. 9,542 build jobs. Seven acyclic units contain 439 modules. The index contains 6,075 public statements. The eleven new modules accounted for 240 audited declarations with generated names. Each passed `lake env lean -j2 -DwarningAsError=true` and `lake env leanchecker -v`. [Types and hypotheses](AE-types.md). |
| `python3 scripts/check_external_inputs.py --online` | Exit zero. 42 sources, 25 without verified refereed publication. [Review](ExternalInputs.md) records the earlier inventory. The updated register adds Darling for CC-93 only, corrects the GPY DOI and notes the GGPY corrigendum. The Borwein–Bradley alert still lacks a clause comparison. No status promotion. |
| `python3 scripts/figures/build.py`, `python3 scripts/portal.py build` and `python3 scripts/portal.py check --strict --require-blurbs` | Clean regeneration and 672 Markdown files checked. Seven inherited missing-input warnings at GF-483, 529, 543, 549, 557–559 and one audit locator at GF-526. |
| `python3 scripts/reader_digest.py check --strict --on-disk` and `python3 scripts/reader_schema.py fingerprint --check notes/phase88/Integration/baseline-blurbs.tsv --allow CC-79 CC-80` | 919 of 919 summaries, maximum 280 characters. 71 pages, largest 195,182 bytes. No unexplained change among 903 prior records. The two allowed edits add scope and prior-work links. |
| `python3 scripts/site.py build --strict --out site` and `python3 scripts/site_acceptance.py site` | 2,606 files, eight gates passed. Two fresh `python3 scripts/reader_bundle.py --out` exports matched at C. Verified 2,607 hashes. `node scripts/site_reader_browser.cjs` passed offline at 320 pixels with and without JavaScript. Additional navigation checks covered all 16 new results and both amended results. |
| `python3 scripts/phase29_constraint_synthesis.py` and `python3 scripts/phase38_validate_inventory.py` | 20,704 exact assertions with zero floats and failures. Coverage 919/919, 771 nodes and 634 edges. Roster counts remain 50, 27, 15, 28. |
| `python3 review/build.py --pdf` and `python3 review/build.py --check` | Fresh at S. Checked all 919 search summaries and digest routes. The 81-page PDF contains 1,082 links. No local home path found. |
| `python3 scripts/refresh_proof_sources.py apply . "$S" --write` followed at C by `python3 scripts/refresh_proof_sources.py check . --snapshot "$S" --only-lock-diff` | 17 sources and 1,495 notes. The only changes were the proof README, rules, sources and engine pin. |
| `VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache` | Exit zero with 494 passes and 501 optional exclusions. |
| `python3 -B -m unittest discover -s scripts -p "test_*.py"` | Exit zero in 957.758 seconds. Expected rejection diagnostics were retained. |

Log SHA-256 values

- Full `89796f85fa5dbfbea0851979bdf4cc969603d66ee3728309c306ce275900e413`
- Standalone `0c9f89abd844f298391b072ae82836b2cabec96bf7b60efbbd736a1e24d2d036`
- Site and replay `3e2042df391aa6ba9d99f809f3d21c7633a12926850170c93510ce0095b06017`
- Offline reader manifest at C `a3b5788488b3de79e464f55ea5ddd43fddf8e631cdf5d8a4036aade9c438af6a`

## Exact checks

Run `python3 -I -B` with each absolute script path from a clean temporary directory, then add `-O` and repeat. Paths below are relative to `notes/phase88`. Both modes returned zero with empty stderr and matched the LF fixtures. The separate `Measures/checker.py --reject-greedy` negative control returned one in both modes as intended. The [inventory and map](../../notes/phase88/Integration/README.md) also matched across modes.

| Script | Fixture | SHA-256 in both modes |
| --- | --- | --- |
| `Discrepancy/checker.py` | `expected.txt` | `f8e1fc11d83d4932f3a2a05adcdf42812279ba75d9e6054bdb11857fbb442d2a` |
| `Interpolation/dimension.py` | `dimension_expected.txt` | `aa2185aa5650bfe47e13facce46826129e9318bee3eb4ff3eba53371e8c9ce72` |
| `Interpolation/packing.py` | `packing_expected.txt` | `bdc60a7be7a343939f8e361223502639edd84048f2c4f7e0773f048a65b08061` |
| `Interpolation/spacing.py` | `spacing_expected.txt` | `5ff1c66a3da750d22606231071bbf7e210a8b562aa51ea2b446195fa16b305ad` |
| `Interpolation/spread_check.py` | `spread_expected.txt` | `08a3ebce2d812c8c7c8b90e3c4e0de95043b23ba16535af36aa53f1610b86ed6` |
| `Joint/checker.py` | `expected_output.txt` | `a374d500fa0fb31823eb33c29d459bb398ecadec28353ea528ced77bcdbfcb83` |
| `Measures/checker.py` | `expected.txt` | `3209a73dcda229ee94a3a287afc0feb87c72a2aca905c3e552f735e6e1c4520f` |
| `Natural/avoidance.py` | `avoidance_expected.txt` | `57ec4c30b3b37089ddf36067d02b749d784d03cdbe279472d71fc088f3dceb9d` |
| `Natural/checker.py` | `expected.txt` | `72fa41fa3d69fe6a27c20adc68359a85638f27a712cbbb98f043ecdeec33dc92` |
| `Radices/angles.py` | `angles_expected.txt` | `95e7f6d927d4a521df63465641c0b279d493bd36582bc21842c6bdbe69d88f60` |
| `Radices/checker.py` | `expected.txt` | `e70af18292b798aa09941bce01f6f0cd1f9c2c7274636060f8234732f5d2a6b6` |

## Repairs and limits

The geometric review asked for a proof on the whole repeated fibre. The [reconstruction](ABD-resolution.md) checks the auxiliary polynomial, the jet ideal and the affine cutoff separately. The stronger denominator claim concerns the new selector only. The [27 pairs](C-review.md) remain finite evidence. Cross-model review is not independent human peer review.

A test using π as a literature-only example failed after the stronger paper count. The negative test now uses e and checks both new binary count rows separately. The integrated review also corrected the denominator formula, packing hypothesis, benchmark membership and dates. Two provisional checks were stopped after those source changes. Only the final pins above are certified.

At C, main 3e93272f and the common ancestor 3224ea6d have equal trees and the same outgoing commit set. The merge-tree probes against main and 2edc117d return the exact tree of C. The combined scan covered 108 commits and 436 blob versions. No blocking findings or shared objects with 80 private-only commits across 52 refs. Manual review identified commit metadata, deliberately invalid path samples in the occurrence tests, the running review PDF, historical lineage text and generated figure data covered by the existing workflow. A separate historical byte comparison found only two already public Phase 87 finite-check files. No changes to manuscripts in the repository, workflows or tags. See [scope and merge order](MergeReadiness.md) and [publication evidence](Publication.md).
