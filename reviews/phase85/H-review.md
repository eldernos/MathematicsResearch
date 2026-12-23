# Phase 85 · Independent Package H baseline review

Reviewed `1f691a5bfe35611905c4470f69839023ba9e8081` (tree `cb0034128df1c507d33e7ab55a8b8dbb0ef1cfc1`). All six paths under [Integration](../../notes/phase85/Integration/README.md) have identical modes and blobs at source `0d2aca3c0f1458daf601b948c4d4e0bde1dff0e2`. This is the Wave 1 inventory review under the [dispatch](../../docs/phase85-dispatch.md) and [AGENTS.md](../../AGENTS.md). Cross-model review is not independent human peer review.

| Item | Verdict |
| --- | --- |
| Pinned inventory and ancestry | **Accept** as a finite certificate of repository metadata. |
| Exact checker replay | **Pass** in ordinary and optimized Python on Hail. |
| Benchmark date interpretation | **Revise.** The reported snapshot dates and content changes are correct. A suite-wide date of underlying evidence review is unestablished. |
| Running-review coverage | **Accept at the pinned base.** Update the ledger and the pending list for integration. |
| Proposed updates and reusable checker | **Revise before reuse.** Correct the checkout contract, fail on a nonpassing verdict, and reconcile the proposals against the live checkpoint. |

## Independent reconstruction

The audit compares `dcde1c9b03b48c7392775475128fd01a527c7ad1` (tree `81dae210ece594f944c87769b5c52e0122e94411`) with `7823139193cb44a1836ba78dd343b43c3e3334b5`. Both the local `origin/main` ref and a read-only remote head query resolved to the latter. The base is the ledger-only child of dispatch `3d467564`. The Phase 84 snapshot `e9b3fd23`, four-path proof-index lock `9465e689` and receipt-only `3bec1c92` are ancestors in that order. The base is 285 commits ahead and zero behind. On Hail, `git merge-tree --write-tree` returned the base tree. The reviewed checkout is 298 ahead and zero behind at the same main SHA, so the 285-commit result applies to the base.

| Inventory | Main | Base |
| --- | ---: | ---: |
| Registered results | 797 | 853 |
| Barriers | 309 | 336 |
| Lean modules | 379 | 398 |
| Committed manifest declarations | 5,336 | 5,685 |

The direct recount found unique result IDs, barrier IDs, module assignments and declaration names. The 56 added results split as CC +5, GF +28 and LS +23, and as 6, 6, 9, 8, 9, 11 and 7 over Phases 78–84. All 797 main result IDs are present. Phase membership and the generated results agree with the registry. The seven receipt links resolve and the Phase 46 principal-results snapshot is byte-identical to main. None of the inventory inputs changed between the base and the reviewed checkout. The declaration count comes from the committed manifest.

On Hail, `python3 -B scripts/portal.py check --strict` exited zero at `3bec1c92` and `dcde1c9b`, counting 594 and 598 Markdown files and emitting the same eight inherited GF warnings listed in the audit. The four new briefs under `docs/` account for the entire increase. In [`markdown_files()`](../../scripts/portal.py), `notes/` is globbed at the top level and recursively scanned only for Phases 18, 19 and 34. The new `notes/phase85/Results.md` and the Integration Markdown are outside that scan. Replace the README's unresolved count observation with this explanation and check Phase 85 note links separately.

## Benchmarks

I compared all record fields at each benchmark-file change along the linear history from main through the base. The rosters stayed at 50, 27, 15 and 28. No status or evidence field changed at any intervening edit. Net registry links grew by 56 classical and four on `EOP-01`, with no removals. Phase 81 commit `2fd07ee0` added `BA-322` to `EOP-01`. Phase 83 commit `ddc29ae6` added `BA-327` and `BA-331`, reworded the `BC-01` density claim and corrected the cited irrationality-exponent figure for `BC-08`. Phase 84 commit `1eb62084` advanced all four `status_as_of` fields from 17 December 2026 (Phase 77) to 21 December 2026 (Phase 84), alongside new registry links in the classical and open-problem files. The arithmetic-family and occurrence TOMLs had only the metadata-date edit.

The first failed inference is README gap 2's claim that unchanged labels prove the Phase 84 snapshot date differs from the last genuine review for **every** record. A genuine review can retain a label. The cited history dates specific record edits, and the [Phase 84 receipt](../phase84/Verification.md) documents a snapshot refresh and an online check of registered external inputs. Neither establishes a suite-wide record-by-record review date. Use this wording in the README and both proposals. “The Phase 84 metadata snapshot is dated 21 December 2026. Benchmark status and evidence fields retained their Phase 77 values throughout the checked history. The last review of underlying evidence is established only where a dated review record supports it.” At the next checkpoint, cite a dated scope and receipt for any genuine evidence review claimed. Attach the primary-source check for the `BC-08` citation if repeating the numeric bound.

## Review ledger and checkpoint repairs

The base ledger has 1,267 distinct rows, contiguous ordinals and final entry `866152bb`. All listed commits are reachable from the base. I compared the whole reachable set using first-parent changed paths, as [`review/build.py`](../../review/build.py) does. In `main..base`, nine missing commits only touch `review/` and are exempt. One additional exempt commit lies on main, so the full reachable set has ten exemptions. The four required omissions are `9465e689`, `3bec1c92`, `3d467564` and `dcde1c9b`. The exemption applies to `review/`. Commits under `reviews/`, including receipt and reviewer-report commits, need rows.

- Update both proposals against the actual checkpoint. The reviewed ledger already has the base SHA and tree in §1 and intermediate A, D, F and G activity in §3. README observations about starting rows apply to `dcde1c9b`. Append the four pending rows plus later nonexempt commits through the next reviewed snapshot, including the integrated H package and this report. List post-snapshot commits explicitly.
- Keep the G engineering allowance in the dispatch. The proposed blanket exclusion of `notes/phase85/ReleaseEng/` would flag `d2c6f6e2` for the assigned engineering note and offline replay. Check actual changes for private release material and record the disposition of reviewed engineering and sanitized status under the [release brief](../../docs/phase85-release.md). The final release-isolation review remains a separate gate.
- In the merge skeleton, attach 285, zero and the merge-tree result to the two explicit base SHAs. Recompute against the then-current main at close. Keep the source lock, Phase 85 review page, site and full verification gates pending. Register and link the real Phase 85 receipt when available. Preserve its receipt-only commit and record any later registration separately.

## Replay and checkout contract

I used a fresh temporary clone on Hail, fetched the exact reviewed SHA by read-only Git fetch and pinned its local `refs/remotes/origin/main` to the comparison SHA. Under Python 3.14.4 and Git 2.53.0, both `python3 -I -B notes/phase85/Integration/baseline_audit.py` and the same command with `-O` exited zero with empty stderr. Both matched the committed output byte for byte, with 192 LF lines, 11,563 bytes, `discrepancies=0`, `status=PASS` and SHA-256 `28e94a37e2201cae6bb14b9b34bfac7f458bfe3f47a2ced7450af393fab37ca0`. The checkout stayed clean and its refs and HEAD were unchanged. Moving the comparison ref in the disposable clone then produced the expected nonzero exit with `origin/main is not the comparison point`. The same two positive comparisons passed locally.

1. Correct README item 1. Git inputs come from the hard-coded baseline; `HEAD` only has to resolve and is sampled before and after the merge probe. A descendant checkout works. Replay requires the pinned commit graph (a full-history checkout suffices), Python 3.11 or later, Git with `merge-tree --write-tree`, and a local `origin/main` resolving to the exact comparison SHA. A bundle clone may need the remote-tracking ref set explicitly. Keep that pin in the isolated clone and fetch the live main separately when checking current merge readiness. Describe the ref check as covering `HEAD` and `origin/main`; `merge-tree --write-tree` can write Git objects.
2. Return nonzero whenever the final verdict is `REVIEW`. The final `return 0` currently also runs when accumulated discrepancies or a failed merge predicate produce `REVIEW`. Document stdout comparison and the process status. The next test should force a discrepancy, require a nonzero exit in both modes, and still require the pinned positive fixture to match byte for byte.
3. Keep this checker and output as the Wave 1 fixture. Changing just `BASE` and the expected counts breaks the requirement that the base be the dispatch's direct child, and the checker also assumes no Phase 85 registration. For later checkpoints, use a separate comparison or parameterize the checkpoint and its invariants. Compare the full reachable ledger with first-parent paths, validate exact benchmark roster lengths before building ID maps, and treat an independently approved label change as something to report with its evidence. Test an advanced checkpoint with registered results, a duplicate roster entry and a missing nonexempt commit.
