# Phase 86 H · Diagnosing an interrupted publication

**Owner decision tree.** Keep private records outside version control. The previous incident remains unresolved. Do not retry, remove a marker, send anything to support or infer rejection from silence. Only the owner can reconcile the exact manuscript, version, PDF and account manually.

1. **Visible matching publication** — verify the public version and reconcile the ledger. Do not duplicate it.
2. **Matching submission in review** — wait for its disposition. Do not mark it published or submit again.
3. **Confirmed orphaned PDF** — retain private evidence of the upload. Have the owner resolve that upload manually before considering a submission. A valid PDF identifier alone does not establish an orphan.
4. **Independently confirmed absence** — reconcile the evidence with the private marker and ledger. Only the owner can decide whether a fresh manual submission is appropriate. For an explicit rejection, review the disposition first.
5. **Anything else** — keep the attempt blocked. An empty list, timeout, missing receipt, broken display or contradictory evidence cannot establish absence.

## Reading the private marker

On the original machine, look under `<git-common-dir>/alphaxiv-publish/pending-*.json`. Linked worktrees share this directory. Separate clones do not. A disposable runner may already have lost its files. Match the private record to the manuscript and version before interpreting it. Leave the marker in place.

Read `diagnostic.confirmed` and `diagnostic.operation` together using the table below. Check `failure` and `storage_failure` before interpreting the booleans. With no storage failure, `publication_possible: false` means this attempt never invoked `publish_paper`. Instructions or a PDF transfer may still have occurred. The marker still blocks until the owner reconciles it. A missing diagnostic on a legacy marker gives no stage information.

## Contract

Base `17e083832c2c20e5dfa7fa2a28b810eeb9a65f41`, tree `d2fc5f89bde019bede0769082a802c6ec604016c`. The [prior replay](../../phase85/ReleaseEng/README.md) covered exclusive installation and an unknown fallback. Previously, a competing result file could turn a saved publication into an unknown outcome. The [publisher](../../../scripts/alphaxiv_publish.py) now keeps the classified primary record across secondary and display failures. It uses the [local protocol description](../../../docs/publishing-pipeline.md) of the [platform reference](https://www.alphaxiv.org/docs/mcp). No live reference or account was queried.

For every validated attempt in one trusted Linux common Git directory, the lock serializes access and any existing marker for the canonical manuscript and version blocks submission, including legacy or unreadable contents. No migration or automatic retry occurs. Validation failures precede intent and create no new receipt. The live CLI suppresses caller paths and refs in validation errors and requires full option names. Common guard failures give fixed reasons, including key format, release, checkout, disclosure, duplicate version, output destination and lock contention. The private primary marker is installed exclusively before requesting instructions. Updates use the existing synced temporary file, atomic rename and directory sync. Each network operation requires its own successful intent write.

The additive `diagnostic` object contains only fixed stage names, failure category, an exact integer HTTP status from 100 through 599 when available, and booleans. Status resets at each new network intent. No raw PDF identifier is stored. Existing receipt fields retain their validation, including constrained submission identifiers and URLs. A syntactically valid URL cannot prove public visibility.

| Last confirmed | Next or interrupted operation | What is known |
| --- | --- | --- |
| validation | instructions_request | Instructions may have been requested |
| instructions_reply | instructions_decode | Bounded bytes arrived, possibly malformed |
| instructions_decoded | pdf_transfer | PDF transmission is possible |
| pdf_reply | pdf_id_decode | A transfer reply arrived |
| pdf_id_valid | publication_request | A valid identifier was obtained and publication is possible |
| publication_reply | reply_parse | Reply bytes arrived, possibly malformed |
| reply_parsed | classification | Parser returned, possibly with its ambiguity sentinel |
| classified | receipt_build or durable_write | Classification finished. Use only a recorded outcome |
| durable_write | result_write or display | Primary sync returned |
| result_write | display | Optional exclusive copy succeeded |
| display | complete | Display and flush returned |

`remote_action_possible` is conservatively true from first intent. `publication_possible` becomes true before invoking publication and never clears. Both flags concern this attempt only. An interruption can leave the preceding checkpoint. Neither intent nor HTTP success proves delivery or acceptance. A failed request intent stops the attempt before sending. After the publication reply arrives, a failure to save `reply_parse`, `classification` or `receipt_build` allows local classification to continue. The classified write remains mandatory. Any storage failure causes a nonzero exit. A best-effort diagnostic may conservatively name the operation whose intent failed. A persistent disk failure can leave only the earlier marker. A rename followed by failed directory sync leaves crash durability uncertain.

A null failure means no terminal exception at that snapshot. An earlier failed progress write can still set `storage_failure`. The failure message names the operation and failure class. When a primary checkpoint fails, `storage_operation` names the first failed checkpoint, even if local processing reached `complete`. A reported platform outcome can come from memory alone. A failed result announcement permits one exclusive copy during recovery. An attempted copy is never repeated.

Failure categories are `timeout`, `transport`, `http`, `redirect`, `invalid_response`, `interrupted`, `internal`, `storage` and `display`. The separate `storage_failure` flag reports known local persistence trouble when writable. Read the primary for the latest local progress. The optional copy and stdout are earlier snapshots. Accepted outcomes remain `published` with a validated URL or `in_review` with published false. Only literal `rejected` yields a rejected outcome. Unrecognized statuses are ambiguous. The legacy status field stays null for both. Missing classification remains unresolved.

## Isolated replay on Hail

From the reviewed checkout with history, use only the two scripts, the two replay drivers, the ten workflow choice lines and the historical publisher blob. The [wrapper](offline.py) requires Linux libseccomp and denies socket creation, connect and io_uring setup in the process and its children. It checks denial before the [earlier driver](../../phase85/ReleaseEng/replay.py) constructs temporary synthetic fixtures. No real manuscript, credential, pending state or service is needed.

```sh
set -eu
work=$(mktemp -d)
mkdir -p "$work/home" "$work/tmp" "$work/.github/workflows"
git archive HEAD scripts/alphaxiv_publish.py scripts/test_alphaxiv_publish.py \
  notes/phase85/ReleaseEng/replay.py notes/phase86/ReleaseEngineering/offline.py | tar -x -C "$work"
git show HEAD:.github/workflows/alphaxiv.yml | grep -E '^          - [0-9]{2}-' > "$work/.github/workflows/alphaxiv.yml"
git show dcde1c9b03b48c7392775475128fd01a527c7ad1:scripts/alphaxiv_publish.py > "$work/base.py"
cd "$work"
sha256sum scripts/*.py
env -i PATH=/usr/bin:/bin HOME="$work/home" TMPDIR="$work/tmp" LC_ALL=C.UTF-8 \
  python3 -I -B notes/phase86/ReleaseEngineering/offline.py "$work/base.py"
```

Hail Linux, Python 3.14.4 and Git 2.53.0. The staged Git blobs were transferred privately with the synthetic replay inputs. Both ordinary and optimized runs passed 90 tests each. Both streams matched byte for byte on all ten historical workflow choices in each mode.

| Source | SHA-256 |
| --- | --- |
| Publisher | `76462a7c9bdaaee5600b8d2ac22494fde83ac1fab3b5698d9affc47e24f03b83` |
| Tests | `15bb42af93046f81233d4d0f195d8879ab86f3bec7be705d4a3b3a9bfd6bf23b` |

The [tests](../../../scripts/test_alphaxiv_publish.py) inspect intent at each mocked transport, inject malformed replies, interruption, timeout, invalid status types, failing sync and broken flush, and check sentinel exclusion. A child exits inside the publication mock without unwinding. A subsequent attempt remains blocked. A competing result survives unchanged while the primary retains publication. The [review](../../../reviews/phase86/H-review.md) repairs start at `fbac7eb5e9200de8c0bfbfeefba572d2e2358835`. In both modes the old publisher lost the accepted outcome on each of three injected stream write failures after reply arrival (baseline comparison omitted the new message-token assertion). The repaired publisher retains the outcome and URL in both receipts. A separate test injects one disk error and one interrupt in separate runs at each of 28 sync points, including the six syncs between publication reply and classified write. It checks request order, the retry block wherever a marker exists, classification and secondary copy behavior. Persistent disk faults can still leave an earlier marker. An interrupt before classification can still leave the outcome unknown. The tests do not simulate power loss or coordinate separate clones. They establish no live compatibility, actual incident outcome or authorization to publish. Fresh independent review of the repair remains outstanding. Keep the live path closed. Cross-model review is not independent human peer review.


The [first recheck](../../../reviews/phase86/H-recheck-1.md) found that a transient failure to write a progress note could mask a subsequent invalid response. Mandatory receipt failures now have their own exception type. The two failures are recorded separately. The new regression reproduces the combined fault. All 90 synthetic tests passed in both Hail modes, and both output streams matched across all ten synthetic dry runs in each mode.
