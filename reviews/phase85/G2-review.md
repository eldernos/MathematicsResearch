# Phase 85 G2 · Independent publisher security review

**Verdict: REVISE, one required fix.** Base64 reflection detection checks only the aligned encoding of the key. A key embedded in a longer Base64 value, such as an upload `policy` document, passes the check and reaches the mocked transport. Containment, identity binding, fixed diagnostics, the outcome protocol and retry blocking hold for the stated Linux scope. The fix is material, so G2 needs another recheck by a reviewer from a different provider. Keep live submission closed until then.

**Cross-model review is not independent human peer review.** This reviewer is Anthropic Claude Opus 5.5. The commits do not show which provider built the repair, so the coordinator must confirm that the providers differ. No live HTTP, publication, credentials, private materials, external messages, uploads, child agents or pushes were involved.

## Scope and identity

| Item | Value |
| --- | --- |
| Reviewed commit | `8d5b57da3aa7974f25e251d97ed7a20e8e8a466d`, tree `f55062f988c22678e4d2ceecd6c847948efdf13f`, clean worktree at start |
| Prepared commit | `2f1bc09e34ed0b5c9299f067c29578bbb6e75a95`, parent dispatch `dcde1c9b`, tree `df1f95c7` |
| Identity check | `git diff --quiet 2f1bc09e 8d5b57da -- scripts/alphaxiv_publish.py scripts/test_alphaxiv_publish.py notes/phase85/ReleaseEng` passed. `2f1bc09e` is not an ancestor of the reviewed commit. The reviewed branch carries the same change as `d2c6f6e2`, with identical blobs |
| Publisher blob, SHA-256 | `def61f457f7c6aea0b7e4c58178faa33356b0b3c`, `410bc98653a902fb938afb05565bfefb28539f7a98812c12a08f5cce61a701e4` |
| Tests blob, SHA-256 | `3f990424cac42ba7e1a87524c26e3a93be30e93b`, `1f738080eed724b09c17b364fddcb27abe974ee8ac417236ae47f3bdd4c6a4d3` |
| Note and replay blobs | `cb816d69734f50840086508359c8fb8c63c4531b`, `d54d5bb166755589932ffca1d27dbb899f4e5332` |
| Baselines | Dispatch publisher `47e9e038…` (equal to the Phase 84 recheck commit `368be02b`) and original publisher `6a127e0e…` from `0038506b` |

Sources read: [G2](../../docs/phase85-release.md#g2--repair-and-challenge-the-publisher), [original review](../phase84/G4-eng-review.md), [recheck](../phase84/G4-eng-recheck-1.md), the whole [publisher](../../scripts/alphaxiv_publish.py), the diff of the [tests](../../scripts/test_alphaxiv_publish.py) against dispatch, the [builder note](../../notes/phase85/ReleaseEng/README.md), [replay driver](../../notes/phase85/ReleaseEng/replay.py) and [workflow](../../.github/workflows/alphaxiv.yml). `git diff --check dcde1c9b 2f1bc09e -- scripts/ notes/phase85/ReleaseEng/` passed. Of the 64 retained regressions, none were removed. Six received minimal adaptations: a valid-length key, the bounded `read(limit)` signature, a `dir_fd` keyword with simulated `win32` for the reparse mock, and a reason phrase carrying the key, which is a stronger check. There are 13 new tests.

## Required fix

**R1 · Medium · Finding 3 · Misaligned Base64 reflections are not detected.** [`_contains_credential`](../../scripts/alphaxiv_publish.py#L135-L156) searches for `b64encode(key)` and `urlsafe_b64encode(key)` as substrings. These match only when the key begins on a 3-byte boundary of the encoded value. On Hail, with the real `upload` and a mocked `tool` and `_read_reply`, an instruction `curl https://storage.googleapis.com/slot -F policy=<value>` produced these results:

| `<value>` | Detected | Mocked transport |
| --- | --- | --- |
| standard or URL-safe Base64 of the key | yes | refused before transport |
| standard or URL-safe Base64 of `x` + key, or `xy` + key | no | request built and sent |
| Base64 of `{"conditions": [["eq", "$key", KEY]]}` (GCS policy shape) | no | request built and sent |
| Base64 of `user:` + key | no | request built and sent |

`policy` is an allowlisted form field, and in a signed POST upload its value is a Base64 JSON document. Finding 3 and G2.3 cover reflected credentials in exactly such fields. The builder note says that the policy cannot detect arbitrary transformations, but standard Base64 of a value that contains the key is the encoded form G2.3 names. The fix has two parts:

- Generate needles for all three byte offsets in both alphabets. For offsets 1 and 2, encode the key behind 1 or 2 filler bytes. Drop the leading characters that mix filler and key bits (2 for offset 1, 3 for offset 2) and the trailing characters that depend on the following bytes. Compare case-folded, as now.
- As an alternative or in addition, decode Base64-shaped tokens of outbound field and header values within the existing depth bound and rescan them.

Add tests at offsets 0, 1 and 2 in both alphabets, a Base64 JSON `policy` embedding the key, and the shortest supported (8-character) key.

## Recommendations, not blocking

- **N1 · Low · Finding 4 · A classified result can be lost after a storage failure.** Hail probe P4 returned `published` with a valid URL and failed only the `--result` hard link. The except path then [overwrote the already-installed classified pending record with `unknown`](../../scripts/alphaxiv_publish.py#L2133-L2146), and [stdout was printed only after both writes](../../scripts/alphaxiv_publish.py#L2135). The operator saw `unknown … (receipt storage failure)`, and no local copy of the URL remained. Retry stayed blocked, so this is safe, but it adds work to reconciliation. Keep a classified pending record that was written successfully, and fall back per destination. Also consider stating the sanitized outcome kind in the storage-failure diagnostic.
- **N2 · Nit · Finding 3.** HTML numeric entities (`&#x74;`, `&#116;`) and `\u{74}` escapes of the key are not decoded. They fall within the stated finite policy, and decoding them is cheap.
- **N3 · Nit · Finding 2.** The live path uses the strict [`validate_manifest_entry`](../../scripts/alphaxiv_publish.py#L1074-L1077). The `paper_dir=None` branch of the legacy helper [`check_release`](../../scripts/alphaxiv_publish.py#L1323-L1329) still treats any `archived` value other than `true` as active. Only tests call it. Align it or remove it, so that a future caller cannot bring the loose check back.
- **N4 · Scope · G4 path.** The GitHub workflow publish job checks out the publisher from the release tag. Its `.git` interlock and `$RUNNER_TEMP` receipt disappear with the runner, so a pending or unknown outcome there leaves no durable record. G4 should use the reviewed local Linux CLI with a persistent private `--result` path outside Git state, as the builder note implies.

## Finding-by-finding disposition

| Finding | Disposition | Evidence |
| --- | --- | --- |
| 1 · High · Root containment | **Closed for Linux live scope** | Every Linux read [opens each directory from the preceding descriptor](../../scripts/alphaxiv_publish.py#L360-L373) with `O_DIRECTORY|O_NOFOLLOW`. It then does a leaf `lstat`, a no-follow nonblocking open on the same parent descriptor, a `samestat` and a regular-type check. Builder parent swap passed. Independent probe P1 swapped the grandparent for an outside symlink after its descriptor was held, both before the leaf open and before the walk's next directory open. Both returned the original bytes, and a fresh read refused. Live entry points require Linux in code ([`_require_live_platform`](../../scripts/alphaxiv_publish.py#L159-L161) at `main`, key validation, transport, receipt writes and state directory). Natively on Windows 11 (Python 3.13.13), `--publish` refused with `publication requires Linux with no-follow directory handles`. Dry runs refused real NTFS junctions at `papers`, at the paper directory and at `submission/`, each naming the component. A junction-free control printed `Dry run: nothing was sent`. The Windows dry run remains pathname-based under the documented stable-namespace assumption. It is not a supported live platform |
| 2 · High · Git identity and verified bytes | **Closed** | `archived` must be a strict Boolean, and absent means active. The builder test covers `""`, `"false"`, 0, 1, `[]`, `{}`, true and false in tagged commits. A genuine linked worktree with the default root and default control ref succeeds. Its receipt binds the original release commit after the tag moves mid-run, the control commit, and the digest of the bytes handed to `upload`. Retry is then blocked. Earlier moving-control and changed-disk tests are retained. Live inputs come from pinned regular blobs, are compared with the working tree, and `papers/` must have no untracked or ignored files |
| 3 · High · Credential confinement | **Partial, R1 open** | Parser, transport, JSON-RPC and tool diagnostics are fixed strings. Probe P7 injected a marker into the method, host, option, field name, header value, JSON-RPC error code and message, and `isError` text, and the marker never reached a `Refusal`. HTTP errors are closed. Keys must be 8–512 visible ASCII characters before any transport. Builder tests cover raw, hex, aligned standard and URL-safe Base64, mixed and layered percent escapes, `\x`/`\u00` escapes, shell-split fragments and excess depth. Result ancestors are constrained by the descriptor walk (symlink ancestors refused) and receipts have mode 0600 (P5). R1 remains |
| 4 · High · Ambiguous outcomes | **Closed for outcome safety, N1 recommended** | A synced private pending record precedes `get_upload_instructions`. Decoding, the 4 MiB bound, depth ≤ 64, duplicate keys, nonfinite values, invalid scalars, competing replies, classification, hashing and writing all run inside the `BaseException` boundary. Probe P5: a classified success left the marker `published`, and retry was refused as `unreconciled`. P6: a transport `OSError` followed by `KeyboardInterrupt` during the fallback write left the `pending` marker, gave a fixed message without the key, and blocked retry. P4 is in N1 |
| 5 · Medium · Ledger and lock | **Remains closed for local scope** | Builder retry and contention tests are retained and passed. The lock and marker cover worktrees that share one common Git directory. N4 covers the workflow |

## Independent Hail replay

Archived the reviewed commit with `git -c core.autocrlf=false archive`, because a plain archive on this Windows host applied CRLF conversion and changed the blob IDs. It held the publisher, tests, ReleaseEng note and driver, workflow and `papers/`, plus the two baseline publishers and the probe script. The archive was streamed over `ssh -o BatchMode=yes hail` into a private `mktemp -d /tmp/p85_G2rev.XXXXXX` directory, `/tmp/p85_G2rev.VM0tay` (mode 0700). Every command ran under `env -i PATH=/usr/bin:/bin HOME=$d/home TMPDIR=$d/tmp LC_ALL=C.UTF-8` with `python3 -I -B`. The exit trap removed the directory and verified its absence. A second probe-only run used `/tmp/p85_G2probe.GDiT6q` and was removed the same way. SSH exited 0. Hail: Linux 7.0.0-43-generic x86_64, Python 3.14.4, Git 2.53.0. `git hash-object` on Hail reproduced all four blob IDs above, and the SHA-256 values match the builder note.

| Command | Result |
| --- | --- |
| `replay.py base_dispatch.py` (synthetic fixtures, ordinary and `-O`) | 77 passed in each mode; both streams matched for all ten workflow choices in each mode |
| `replay.py base_original.py` (Phase 84 original publisher as baseline) | 77 passed in each mode; both streams matched for all ten choices in each mode |
| `scripts/test_alphaxiv_publish.py -v` and `-O -v` in the archived tree | 77 ok each, no warnings |
| Legacy dry run of the ten workflow papers on the archived real `papers/` tree, original, dispatch and reviewed publishers, `cmp` of stdout, stderr and exit code, ordinary and `-O` | 20/20 identical, every run exit 0 with `Dry run: nothing was sent to alphaXiv.` |
| Independent probes P1–P7, ordinary and `-O` | 20 tests ok in each mode (7 probes plus the 13 inherited Phase 85 tests). Observations as reported above. P2 shows R1 |

The probes subclass the builder's `Phase85PublisherTests`, so `OPENER.open` is patched to fail and asserted unused. P2 replaces `_read_reply` with a recorder, and nothing was sent. The probe script was a scratch file and is not committed. The P2 case reduces to:

```python
ap._contains_credential(base64.b64encode(b"x" + key.encode()).decode(), key)  # False
```

Windows evidence used an isolated scratch fixture outside the repository. Each junction was confirmed to have the `ReparsePoint` attribute and removed link-only with `cmd /c rmdir` (no recursion). The 12 target files were counted before and after removal, and no reparse points remained.

## Required before live submission

1. Fix R1 with the tests above, keeping the other 77 tests, then replay ordinary and `-O` on Hail with the ten legacy dry runs.
2. Obtain a fresh recheck by a different provider of the exact new SHA against R1 and this table. N1–N3 are optional but cheap to fold in.
3. The other G1, G3 and G4 gates are unchanged by this review.
