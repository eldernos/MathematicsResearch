# Phase 86 H · Independent publisher review

**Verdict: REVISE.** The interlock, request intents and privacy checks held under every fault injected here. One regression can discard a publication reply that has already arrived (R1). Two diagnostic defects also need repair (R2, R3). Keep the live path closed. Nothing here bears on what happened in the earlier unresolved submission.

This is a cross-model review by Claude Sonnet 5.6, not independent human peer review.

## Pins

| Item | Commit | Tree |
| --- | --- | --- |
| Dispatch baseline | `17e083832c2c20e5dfa7fa2a28b810eeb9a65f41` | `d2fc5f89bde019bede0769082a802c6ec604016c` |
| Publisher change as built | `eb82c32a098afca11af2f258f64cd35d1762332b` (parent: dispatch) | `eeac439c99c4f3f1b65c155fc864ff881f941414` |
| Integrated, reviewed | `bb2e15c87e42a8b4333e76c8505af31daf4e732f` (parent `639600a8`) | `a68483b84972a1704fc69a9e6454c03b2a8250b5` |

The two change commits have the same stable patch ID (`fa27cd77de0fe2b9cece7573135f41b9b1f16fb9`). The four changed files are blob-identical between them. The publisher and tests did not change between the dispatch and the integration parent.

| File at `bb2e15c8` | Git blob | SHA-256 |
| --- | --- | --- |
| [`scripts/alphaxiv_publish.py`](../../scripts/alphaxiv_publish.py) | `47c20d80` (dispatch `caf902e3`) | `a5ad1a384d3f6f3f16dcb498064e5930d262ac4afb24216f7c40e942fb82bfe4` |
| [`scripts/test_alphaxiv_publish.py`](../../scripts/test_alphaxiv_publish.py) | `386bf7c7` (dispatch `cf597045`) | `0faac4a58eeacf3721bf1e159200d398597be3400ba24e5f8334ad77891e27b5` |
| [`README.md`](../../notes/phase86/ReleaseEngineering/README.md) | `b57940d2` | `06d72a234d63ed13cbb63c2f03b0bf71a4f402710bce77321126107bdb771cc7` |
| [`offline.py`](../../notes/phase86/ReleaseEngineering/offline.py) | `40515cc5` | `c7492c25b0b1c9bcaa7c707f701f33cfaec803bebdb6c63d0dc641110b1f4447` |

## Method

All execution was on Hail (Linux 7.0.0-43, Python 3.14.4, Git 2.53.0), in a private temporary directory that was removed afterwards. A seccomp filter denied `socket`, `connect` and `io_uring_setup`. Transports were synthetic and the key, manuscript and receipts were fixtures. No live command, account, credential or real receipt was used.

- **Committed replay.** Reproduced as documented: 86/86 tests in normal and `-O` modes, and identical dry-run streams for the ten workflow choices. The stated source hashes match.
- **Independent probe.** A separate driver failed each `os.fsync` call of one successful attempt in turn (28 in the reviewed publisher, 8 at dispatch), once as a single disk-full error, once as a persistent one, once as `KeyboardInterrupt` and once as process exit. It also ran a transport and reply matrix on all three requests, real `/dev/full` and closed-pipe output, refusal messages, lock contention and a competing marker. It drove the real `upload` and `tool` decoders through a mocked `OPENER.open`. Normal and `-O` output was identical.
- **Not covered.** Separate injection of write, rename or link errors. Power loss. Separate clones. The real network handlers and the live protocol.

Probe SHA-256 `d1b0ee2d0141da5507dfdfa03fb760d85f9522b6fb621ff0b9aba81004662b07`, output `2c6fa379b4dc4c71becdd1d77b29282af543872db1b0fde9d32aed19270685e0`, dispatch-publisher output `ce96b91fa71a878c7b9f3d55570b96a1e9eb6ff4e672cbd9ce8de14b2350a732`. The probe itself was not committed, since this review is the only file in scope. The R1 test below is self-contained.

## What passed

| Area | Result |
| --- | --- |
| Instructions request | Exclusive marker on disk before the request. If that write fails, nothing is sent |
| PDF transfer and publication request | Each saw its own persisted operation at the moment of sending. A failed intent write sends nothing further |
| Boundary classification | Timeout, reset, truncated read, HTTP 401/500, redirect 302/307, oversized, non-UTF-8, empty, JSON-RPC error and tool error stopped at the expected stage. HTTP status is recorded where available |
| Platform statuses | `published` with a valid URL and `in_review` are accepted. Only literal `rejected` is rejected. Missing URL, foreign URL, unknown or missing status, prose and duplicate keys stay unresolved |
| Durable accepted result | Once the classified record was on disk, no later fault turned it into `unknown`. The dispatch publisher did that here, so this is a real improvement |
| Interlock | Every run that sent a request left a marker, and the next attempt sent nothing. No automatic retry. Lock contention and a competing marker sent nothing and overwrote nothing |
| Process exit | No torn record at any of the 28 points |
| Privacy | No key, sentinel, PDF identifier, upload URL, command or temporary path in marker, result, stdout, stderr or refusal message |
| Exceptions | No traceback or raw exception text escaped the live CLI. Interrupts and `SystemExit` leave the marker |
| Compatibility | A legacy marker blocks and stays byte-identical. Existing receipt fields remain and `diagnostic` is additive. Dry-run output is unchanged |

Intentional changes to note: unrecognized statuses such as `queued` now give `outcome = "ambiguous"` where the dispatch publisher gave `rejected`. Abbreviated options are refused. The `--result` copy holds an earlier diagnostic snapshot than the marker.

## Required repairs

### R1 · A progress note can discard an accepted reply (medium)

After `publish_paper` returns, [`advance`](../../scripts/alphaxiv_publish.py#L2033-L2041) must succeed at `reply_parse`, `classification` and `receipt_build` before the classified record is written. Any failure stops the attempt. At `reply_parse` the reply is dropped before it is even parsed.

A single transient fsync error at k = 13–18, with a synthetic `published` reply, left `unknown`, no URL and an unclassified message. The later diagnostic writes succeeded, so the disk was usable. At dispatch no write sat between receiving the reply and recording the classification. Retry stays blocked, so there is no duplicate risk. The owner loses the outcome and URL and must reconcile without them.

**Repair.** While publication is possible and the record is still `pending`, treat a failed progress note as advisory. Keep the pre-send intents and the classified write strict. Exit non-zero at the end.

```diff
         try:
             write_private_text(self.path, self.text() + "\n")
-        except BaseException:
+        except Refusal:
             self.storage_failure = True
-            raise
+            if not (self.publish_possible and self.record["outcome"] == "pending"
+                    and operation != "publication_request"):
+                raise
@@ main, after the last checkpoint
             attempt.advance("display", "complete")
+            if attempt.storage_failure:
+                raise Refusal("cannot persist private receipt")
@@ failed
         if self.storage_failure:
             message += " (receipt storage failure)"
+            if not unknown:
+                message += f" (platform outcome: {self.record['outcome']})"
```

Under a persistent disk failure no record can be saved, and the outcome token in the message is then the only trace. The current wording "check classified receipt" is wrong there, because at k = 19 persistent the marker is still `pending`. Say that the classification may not have been written.

`test_full_disk_at_each_checkpoint` uses persistent failures and did not expose this. Add:

```python
def test_transient_note_failure_after_reply(self):
    for operation in ("reply_parse", "classification", "receipt_build"):
        with self.subTest(operation=operation):
            self.snapshot(operation)
            serialize, fired = ap._Attempt.text, []

            def text(attempt):
                if attempt.operation == operation and not fired:
                    fired.append(1)
                    raise ap.Refusal("cannot persist private receipt")
                return serialize(attempt)

            with mock.patch.object(ap._Attempt, "text", text), \
                    mock.patch.object(ap, "upload", return_value="12345678"), \
                    mock.patch.object(ap, "tool", return_value=self.success):
                with self.assertRaisesRegex(ap.Refusal, "storage failure"):
                    self.attempt()
            self.assertTrue(json.loads(self.pending.read_text())["published"])
            self.retry_blocked()
            self.result.unlink(missing_ok=True)
```

It fails in all three subtests at the pin and passes with the repair, in both modes.

### R2 · An interrupt is reported as a storage failure (low to medium)

`advance` sets `storage_failure` for any `BaseException`, and [`failed`](../../scripts/alphaxiv_publish.py#L2051-L2057) calls every exception at `durable_write` or `result_write` storage. An injected `KeyboardInterrupt` at k = 5–28 produced `failure = "storage"` and `storage_failure = true`. The diagnostic asserts a disk fault that did not occur.

**Repair.** Use `except Refusal` in `advance`, as in R1, and change the first branch of `failed` to:

```python
if self.storage_failure or (self.operation == "result_write" and isinstance(err, Refusal)):
```

### R3 · Refusals and the marker location are now undiagnosable (low to medium)

The [CLI wrapper](../../scripts/alphaxiv_publish.py#L2323-L2339) maps a missing key, a wrong release, a dirty tree, lock contention and an existing result file to one sentence. The dispatch publisher named each. The blocked-retry message no longer gives the marker path, and neither the owner README nor the [pipeline page](../../docs/publishing-pipeline.md) says where it is.

**Repair.**

1. Raise `_PublicRefusal` with fixed text, containing no path, ref or server value, for at least: missing or unsupported key, release not approved or not checked out, dirty tree, disclosure not confirmed, version already recorded, unusable result destination and lock contention.
2. In the [owner README](../../notes/phase86/ReleaseEngineering/README.md), give the location `<git-common-dir>/alphaxiv-publish/pending-*.json` and say how to read `diagnostic`. State that `publication_possible: false` with no storage failure means this attempt never invoked `publish_paper`, and that the marker still blocks until the owner reconciles it.
3. Preferably append the fixed `operation` and `failure` tokens to the attempt's failure message.

## Recommended, not blocking

**R4.** If the marker write that announces `result_write` fails once (k = 21–23), [`failed`](../../scripts/alphaxiv_publish.py#L2070-L2077) skips the `--result` path although it was never attempted. The marker keeps the classification. Set a `result_tried` flag immediately before the copy and skip on that flag.

## Candidate repair check

R1, R2 and R4 were applied to a throwaway Hail copy (publisher SHA-256 `88c288dbc25680eeb40888a9f44dc077f653931ceaecd01d7c0e460ebb604c5d`). The committed replay passed 86/86 in both modes. The probe's interlock, intent, privacy and process-exit checks passed, and no single transient disk error lost the accepted reply. Persistent disk failure and an interrupt before the classified write still lose it, as expected. R3 was not implemented. This is not a recheck of a builder's final pin, which remains outstanding.

## Residual limits

- The GitHub workflow runs on an ephemeral runner, so its marker, result and diagnostic disappear with the job. A failed run prints no stage. This predates the change ([Phase 85 N4](../phase85/G2-review.md)). Item 3 of R3 would leave a trace in the log.
- The interlock covers one Git common directory only.
- Broken stdout exits 120 and Python adds its own "Exception ignored" line. The classification is preserved and nothing leaks.
