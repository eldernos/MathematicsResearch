# Phase 85 Package H · Wave 1 independent inventory

*22 December 2026 · Base `dcde1c9b03b48c7392775475128fd01a527c7ad1` (tree `81dae210ece594f944c87769b5c52e0122e94411`) · Evidence label: Finite certificate (repository metadata only). Cross-model review is not independent human peer review.*

This package owns only `notes/phase85/Integration/`. It does not edit the coordinator-owned `notes/phase85/Results.md`, `reviews/phase85/MergeReadiness.md`, the registry, the benchmarks, the portal outputs or the running review. It proposes shared updates; it applies none.

## Files

| File | Role |
| --- | --- |
| `baseline_audit.py` | Standard-library checker. It reads Git objects at the base, so its output does not change when this package is committed. It recomputes every figure that `notes/phase85/Results.md` and the dispatch quote and compares the two. |
| `expected_output.txt` | Complete passing output (192 lines, LF only, 11,563 bytes). |
| `proposed_results_update.md` | Text the coordinator can paste into `Results.md`, with the checks to repeat at each wave. |
| `proposed_merge_readiness_skeleton.md` | Skeleton for `reviews/phase85/MergeReadiness.md` with the baseline filled in and every later gate pending. |
| `.gitattributes` | Forces LF for the package. |

## Replay

```sh
python -I -B notes/phase85/Integration/baseline_audit.py > actual.txt
python -I -B -O notes/phase85/Integration/baseline_audit.py > actual-optimized.txt
cmp actual.txt notes/phase85/Integration/expected_output.txt
cmp actual-optimized.txt notes/phase85/Integration/expected_output.txt
```

`--repo <path>` selects another checkout that holds the base and `origin/main`. The script ends with `status=PASS` only when `discrepancies=0`, the read-only merge result equals the base tree, and no ref moved. At later waves, change `BASE` and the expected counts deliberately; do not loosen the checks.

## Replay receipt

| Replay | Host and toolchain | Normal mode | Optimized mode | Comparison |
| --- | --- | --- | --- | --- |
| Local | Windows; Python 3.13.13 | exit 0 | exit 0 | both equal `expected_output.txt` |
| Hail, private Git-bundle clone | Linux 7.0.0-43-generic x86_64; Python 3.14.4; Git 2.53.0 | exit 0, 11,563 bytes | exit 0, 11,563 bytes | both equal `expected_output.txt`; clone clean before and after |

Output and script SHA-256 on Hail: `28e94a37e2201cae6bb14b9b34bfac7f458bfe3f47a2ced7450af393fab37ca0` (output, all three files identical) and `e855266e7a3007bf76ab7b52beb73fe3e2009f9e45640fa1951b6939d13cfd2e` (script, zero CR bytes). The bundle (`HEAD` and `origin/main`, SHA-256 `5ed1b3be09eab296d63198f5cab9836dbc84ec2d4722f082e5379c07dfebea11`) was cloned into a `mktemp -d /tmp/p85_H.XXXXXX` directory removed by an `EXIT` trap; `~/wave3b-timing` and `~/phase83-hail` were not touched. WSL was not used. A first Hail replay differed at one line, because `git log --format=%h` abbreviates to 7 characters on Hail and 8 locally; the script now prints full hashes, and the table above records the corrected replay.

An extra, read-only `python3 -B scripts/portal.py check --strict` in the same clean base checkout printed `Portal verified: 853 registered results, 598 Markdown files, links, anchors, identifiers, topics and figures.` with the eight legacy warnings listed in the Phase 84 receipt (`GF-483`, `GF-529`, `GF-543`, `GF-549`, `GF-557`, `GF-558`, `GF-559`, `GF-526`) and no others. The shell pipeline discarded the command's own exit status, so the printed verdict is the evidence, not an exit code. The checkout was still clean afterwards. The Phase 84 receipt reports 594 Markdown files; the base adds five (the four briefs and `notes/phase85/Results.md`), so the portal's count rose by four, not five. I did not find which file it excludes, and the difference does not affect the verdict.

## Comparisons actually made

Each line is a computed comparison in `expected_output.txt`, not a restatement of a quoted figure.

1. **Identity.** `HEAD` equals the stated base; its parent is the dispatch commit `3d467564` (tree `9bc3fb37`, as `Results.md` states); the Phase 84 receipt `3bec1c92`, lock `C = 9465e689` and snapshot `S = e9b3fd23` are ancestors; the receipt commit changes only `reviews/phase84/Verification.md`; the lock commit changes only the four proof-index files; the base commit changes only `notes/phase85/Results.md`.
2. **Registry against `origin/main` (`78231391`).** 797 to 853, with 56 new IDs, no ID missing or duplicated. Family deltas: CC +5, GF +28, LS +23, the other seven families 0. Phase membership lists 853 unique IDs, equal to the registry; 797 belong to phases before 78 and 56 to Phases 78–84 (6, 6, 9, 8, 9, 11, 7). `docs/results.md` carries 853 summary rows equal to the registry. Phase 85 is not yet in `phases.toml`.
3. **Inventories.** Barriers 309 to 336 (metadata `record_count` 336, `status_as_of` Phase 84); Lean modules 379 to 398 in 7 units, none duplicated, `Phase84ConcreteMean` in `NormalityLogSeries`; manifest declarations 5,336 to 5,685, names unique. Lean toolchain file reads `v4.36.0`.
4. **`Results.md` against live.** The four inventory rows, the three cited SHAs, the dispatch tree and the toolchain agree with the repository. The dispatch narrative (853 IDs, 797 on main, 56 new, seven phase receipts in the chronology) is also correct. Section 3 of `Results.md` is a baseline table with every package row in its starting state, so no later comparison is possible yet.
5. **Chronology.** Phases 78–84 each have a receipt that exists, is listed in `phases.toml` and is linked in `docs/chronology.md`. Dispatch commit `3d467564` added the Phase 84 receipt registration that the Phase 84 merge-readiness note deferred. `docs/principal-results.md` carries the Phase 46 marker and is byte-identical to `origin/main`.
6. **Benchmarks.** The four rosters are intact (50, 27, 15 and 28 records; IDs unchanged). Across all 120 records no evidence label or status field changed since `origin/main`. Registry links grew by 60 (56 in `classical-constants.toml`, 4 on `EOP-01`); none were removed and none dangle. All four `status_as_of` dates moved from 17 December 2026 (Phase 77) to 21 December 2026 (Phase 84).
7. **Phase 84 receipt pins.** The trees of `S` and `C` recorded in the receipt equal the actual trees (`bc1cb29a`, `f19dcd1d`).
8. **Running review.** The ledger has 1,267 contiguous rows, ends at `866152bb`, and names no unknown commit. Of the 285 commits in `origin/main..base`, 13 are absent from it: 9 are review-only commits (exempt by the Phase 84 convention) and 4 are the post-snapshot commits `9465e689`, `3bec1c92`, `3d467564` and `dcde1c9b`. `review/phases/85.html` does not exist.
9. **Brief links.** 59 relative links across the four briefs and `Results.md` resolve; 16 Markdown anchors and 4 source-line anchors land where claimed. The three Lean anchors in the dispatch (`Phase84ConcreteMean.lean#L1167`, `Phase83ShellAssembly.lean#L743`, `Correlations.lean#L113`) point at `concrete_real_prefix_average`, `ae_tendsto_prefix_avg_of_azuma` and `normal_of_fourier`. The cited IDs `LS-39`–`LS-43`, `GF-592`, `GF-614`, `GF-615`, `BA-330` and `BA-335` exist.
10. **Merge.** `git merge-tree --write-tree origin/main base` exits 0 and returns the base tree; the merge base is `origin/main`; the range is 285 commits ahead and 0 behind; no ref changed. This agrees with the Phase 84 receipt (282 commits at `C`, plus the receipt, dispatch and results commits).
11. **Origin (dated observation, not in the script because `origin` moves).** At 22 December 2026 the 21 tags on `origin` equal the 21 local tags object for object. `origin` holds 92 heads, including `research/phase-83-normal-fields`, `research/phase-84-computable-partitions` and `release/manuscripts-v2.1.0`, and no Phase 85 branch.

## Gaps and open observations

1. **Not run here.** `lake build`, `Audit.lean`, the theorem-index regeneration, `scripts/verify.sh`, the full `unittest` discovery, the site build and acceptance, `review/build.py --check` and `check_external_inputs.py --online`. The declaration count comes from the committed `declarations.json`, not from a rebuild, so the manifest comparison establishes consistency of committed data only.
2. **Benchmark dates do not date an evidence review.** The dates advanced to Phase 84 while no label changed against Phase 77, so the date and the last genuine evidence review differ for every record. The dispatch asks H to compare the two. Proposed wording: "metadata refreshed at Phase 84; evidence labels unchanged since Phase 77".
3. **Non-label benchmark edits since `origin/main`.** `BC-01` `discrepancy_summary` was reworded (the lower bound "gives no positive density"). `BC-08` `external_sources` and `discrepancy_summary` changed from μ(π) ≤ 7.1032 to μ(π) < 7.103205334138 (Zeilberger–Zudilin 2020). `EOP-01` `barrier_ids` gained `BA-322`, `BA-327` and `BA-331`. No label moved. I did not check the `BC-08` figure against the primary source; `check_external_inputs.py --online` and the coordinator's primary-source check should.
4. **Running review is behind by design.** Four post-snapshot commits need ledger rows, and the base adds a fifth (this package's commit) and later ones. Record them as pending; a receipt that does not yet exist cannot be linked as passed.
5. **Hand-written counts that a registered Phase 85 result will stale.** `README.md` line 22 (status line), `docs/research-directions.md`, `review/sections/10-front.html`, `60-roadmap.html` and `90-scope.html`. `docs/results.md`, `docs/theorems.md`, `docs/theorems-by-module.md` and `docs/state.md` are generated. `review/phases/84.html` and the preserved snapshots are earlier-phase records and keep their counts, labelled by phase.
6. **Wave 1 produced no research result.** Every package row is Open. This package therefore verifies the baseline only; it does not test any A–G claim.
7. **Provenance.** The structure of `baseline_audit.py` follows `notes/phase84/Integration/baseline_audit.py`, which I read before writing; every check was rewritten for Phase 85 figures and compares against `origin/main` and against the quoted `Results.md` rows rather than against constants copied from the Phase 84 receipt. Reviewer assignment (a different provider from this Sonnet-family builder) is the coordinator's.
