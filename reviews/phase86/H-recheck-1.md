# Phase 86 H · Recheck 1 of the publisher repairs

**Verdict: REVISE, with one narrow blocker (B1).** The repairs for R1, R3 and R4 hold, and the two changes prescribed for R2 are in place. The R1 repair introduces a new mislabelling: after a failed journal write, an error reply from the platform is recorded as a storage failure. No fault injected here produced a request without a saved intent, a retry that sent anything, a downgraded accepted record or a leaked sentinel. Keep the live path closed. Nothing here bears on what happened in the earlier unresolved submission.

This is a fresh-session review by Claude Sonnet 5.6, the same model as the [first review](H-review.md). It is not independent human peer review.

## Pins

| Item | Commit | Parent | Tree |
| --- | --- | --- | --- |
| Repair as built | `d37c6e9b37695f31a11d4c1976fe48eb2b837232` | `fbac7eb5e9200de8c0bfbfeefba572d2e2358835` | `942623dbfd0a28e2446692b128e35f1a3bf68123` |
| Integrated | `94946ea9a72304fcf6ea73a136e3ee4d83fabdd5` | `1106bc02a2fe9dfcffe287d620fa07a939b3a128` | `9bd0fbc83ddf06aa1f863c3f058f4191d23f5c57` |

The two commits have the same stable patch ID (`08dae44f949109a320214723bef08aba0c0ccfaa`) and identical blobs for the four files below, so the execution results apply to both.

| File | Git blob | SHA-256 |
| --- | --- | --- |
| [`scripts/alphaxiv_publish.py`](../../scripts/alphaxiv_publish.py) | `ad793130` | `b4b9d3a400e6203bd8eb46d33b38a10aea2ba828cac62f38d98a21c2ec281f67` |
| [`scripts/test_alphaxiv_publish.py`](../../scripts/test_alphaxiv_publish.py) | `bbe3f2a2` | `1d1a6624d3b38d69bdbfee36e4c647d894eed7ad84c058487c7534f5a37e42b6` |
| [`README.md`](../../notes/phase86/ReleaseEngineering/README.md) | `cb784b42` | `3b94f2328bc99d6bad74143c3cc9065e3251a783800509b25d5d10c2941df8c6` |
| [`offline.py`](../../notes/phase86/ReleaseEngineering/offline.py) | `40515cc5` | `c7492c25b0b1c9bcaa7c707f701f33cfaec803bebdb6c63d0dc641110b1f4447` |

## Method

All execution was on Hail (Linux 7.0.0-43, Python 3.14.4, Git 2.53.0) in a private mode-700 directory, removed afterwards. Every run was inside `bwrap --unshare-net` with a cleared environment and with `/home`, `/root` and `/run` hidden. The repository, key, manuscript and transport were synthetic. No live command, account, credential or real receipt was used.

**Committed replay.** 89/89 tests in normal and `-O` modes, identical dry-run streams for the ten workflow choices, and the publisher and test hashes stated in the README. The README's baseline claim also reproduces: with the message-token assertion removed, the publisher at `fbac7eb5` loses the accepted outcome in all three cases of `test_broken_write_after_reply`, in both modes.

**Independent probes.** These use their own fixture and transport.

| Probe | Extent |
| --- | --- |
| Fault at each publisher filesystem call, including stream write and flush | 350 calls, each as one disk-full error, a persistent one, `KeyboardInterrupt` and process exit |
| `KeyboardInterrupt` at each traced line | 900 events with a `published` reply, 647 with a tool error |
| Reply type against one failed journal write | 9 reply types, no fault or a fault at `reply_parse`, `classification`, `receipt_build` |
| Real signals during the publication request | `SIGINT`, `SIGTERM`, `SIGKILL` |
| Lock contention | 40 rounds of 4 simultaneous processes. Exactly one sent the three requests each time |
| Kernel disk-full | 64 KiB tmpfs over the state directory, filled after each of the three requests, and once freed again before classification |
| Broken output | `/dev/full` and a closed pipe |
| Guard refusals | Key, release, checkout, dirty tree, recorded version, result destination, legacy, dangling and non-file markers |

The first six sections of the main probe gave byte-identical output in normal and `-O` modes (SHA-256 `489c83c0579ac656632aa250538515b2e8721611ed74104f0c5cc5699a3da4b0`). The probes are not committed, since this file is the only one in scope. Their SHA-256 values are `bf9beaaa…0d412228` (main), `15d03353…5775319f5` (ordering and disk-full) and `b4e73efe…2f7b9762` (regression and broken output). The test under B1 is self-contained.

## Status of the first review's repairs

| Item | Status | Evidence |
| --- | --- | --- |
| R1 · note failure discards an accepted reply | **Closed** | A single fault after the publication reply never lost the outcome. A fault at `reply_parse`, `classification` or `receipt_build` keeps outcome and URL in marker, copy and stdout, with a nonzero exit. Persistent disk faults still leave an earlier marker, as documented |
| R2 · interrupt reported as storage | **Closed at the checkpoints**, see N1 | No interrupt set `storage_failure` or `failure = "storage"` in any record |
| R3 · refusals and marker location undiagnosable | **Closed** | The listed guards give fixed reasons with no path, ref or key. The [owner README](../../notes/phase86/ReleaseEngineering/README.md) gives the marker location and how to read it. Attempt failures end with `operation` and `failure` |
| R4 · copy skipped after a failed announcement | **Closed** | `result_tried` is set immediately before the copy. A competing file is preserved |

## Blocker

### B1 · An error reply is recorded as a storage failure after a failed note (low to medium)

In [`failed`](../../scripts/alphaxiv_publish.py#L2061), any `Refusal` is labelled `storage` once `storage_failure` is set. That flag is sticky, and since the R1 repair the attempt continues past a failed `reply_parse` note. A later JSON-RPC error, tool error, non-UTF-8 reply or malformed envelope then records `failure = "storage"`. The same four replies without the disk fault record `invalid_response`.

The README defines `failure` as the class of the terminal exception, and dispatch item H1 asks for local diagnostic failure to be distinguished. Here the marker and message point at the disk although the reply itself was unusable. An owner reading them could believe that an accepted reply was lost to storage. The outcome stays `unknown` and retry stays blocked, so there is no duplicate risk.

**Repair.**

```diff
+class _StorageRefusal(Refusal):
+    """A private receipt could not be persisted."""

 # _Attempt.advance
             if operation not in ("reply_parse", "classification", "receipt_build"):
-                raise
+                raise _StorageRefusal("cannot persist private receipt") from None

 # _Attempt.failed
-        elif isinstance(err, Refusal) and (self.storage_failure or self.operation == "result_write"):
+        elif isinstance(err, _StorageRefusal) or (isinstance(err, Refusal) and self.operation == "result_write"):

 # main, after the last checkpoint
             if attempt.storage_failure:
-                raise Refusal("cannot persist private receipt")
+                raise _StorageRefusal("cannot persist private receipt")
```

Converting in `advance`, not in `write_private_text`, keeps `failure = "storage"` when a checkpoint finds an unsafe marker.

Add to `Phase85PublisherTests`:

```python
def test_platform_error_after_broken_note_is_not_storage(self):
    self.snapshot()
    fdopen, fired, calls = os.fdopen, [], []

    def open_file(fd, mode, *args, **kwargs):
        stream = fdopen(fd, mode, *args, **kwargs)
        attempt = ap._active.get()
        if mode == "wb" and attempt and attempt.operation == "reply_parse" and not fired:
            fired.append(1)
            stream.write = mock.Mock(side_effect=OSError(28, self.key))
        return stream

    def transport(request, timeout):
        calls.append(request)
        if len(calls) == 2:
            return io.BytesIO(b'{"pdfId":"abcd1234abcd1234"}')
        command = "curl https://storage.googleapis.com/slot -F file=@paper.pdf"
        body = ({"result": {"content": [{"text": command}]}} if len(calls) == 1
                else {"error": {"code": -1, "message": self.key}})
        body.update(jsonrpc="2.0", id=json.loads(request.data)["id"])
        return io.BytesIO(json.dumps(body).encode())

    with mock.patch.object(os, "fdopen", open_file), mock.patch.object(ap.OPENER, "open", side_effect=transport):
        with self.assertRaisesRegex(ap.Refusal, "failure=invalid_response"):
            self.attempt()
    diagnostic = json.loads(self.pending.read_text())["diagnostic"]
    self.assertEqual(diagnostic["failure"], "invalid_response")
    self.assertTrue(diagnostic["storage_failure"])
    self.retry_blocked()
```

It fails at the pin and passes with the repair, in both modes. On a throwaway copy with the repair (publisher SHA-256 `bcf4119d72abde8e7313e275ac99906d6d15b04b83f079bedba934260693965a`), the committed replay passed 89/89 in both modes, and the reply matrix and filesystem-fault probes passed. This is not a recheck of a builder's final pin. The README's test count and hashes need updating with the repair.

## Recommended, not blocking

**N1 · First marker write.** The [initial write](../../scripts/alphaxiv_publish.py#L2292-L2295) catches `BaseException`. Ctrl-C there prints "cannot persist pending receipt". When the fault or interrupt follows installation, the marker is on disk and blocks the next attempt, which the message does not say. "No request sent" was correct in every run, and the marker carries no false storage flag. Suggest "pending receipt may exist; no request sent by this invocation", with a separate wording for interrupts.

**N2 · URL missing from output.** One transient fault at the `durable_write`, `result_write` or `display` note leaves the classification and URL in the marker and copy, but never prints the record. The message carries the outcome only. On the GitHub runner both files vanish and the summary step is skipped, so the URL is lost there. These three writes were already strict at the first review's pin. Printing the sanitized record from the recovery path, once classified, would close it.

**N3 · Interrupt in the CLI wrapper.** A `KeyboardInterrupt` in [`_cli`'s own lines](../../scripts/alphaxiv_publish.py#L2345-L2360), outside its handlers, escapes as an ordinary Python traceback. That traceback can show local script paths. No sentinel appeared in any captured output. No change is needed.

## Full H scope

| Requirement | Finding |
| --- | --- |
| Intent before each network side effect | Holds. Before every send: file sync, atomic install, directory sync, with the matching operation on disk |
| Sanitized stages, safe status, possible remote action | Holds except B1 |
| Pending protection, exclusive creation, no retry | Holds under every injection and under contention |
| Accepted result never downgraded | Holds |
| Privacy | No key, sentinel, PDF identifier, upload slot, command or temporary path in marker, copy, state directory, captured output or message |
| Synthetic fault coverage and replays | Holds. B1 is a gap in the committed tests |
| Recovery decision tree | The five cases are distinct, and an empty list cannot clear an attempt |

## Residual limits

- The real `urllib` handlers and live protocol were not exercised. The transport was replaced at `OPENER.open`.
- Sync ordering was checked. Power loss was not simulated.
- The interlock covers one Git common directory. Separate clones and disposable runners are outside it.
- Only the publisher suite and replay were run, not the repository-wide tests.
- Broken stdout exits 120 and keeps the classification.
