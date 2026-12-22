# Phase 85 G2 · Publisher security recheck 3

**Verdict: PASS for the stated Linux scope. No required fixes.** R1b is closed. The Base64 `policy` documents that real Gson 2.10.1 and .NET 10 `System.Text.Json` write by default are now refused before transport. This holds at every filler offset, in both alphabets, padded and unpadded. The unencoded .NET document for a key containing both `"` and `\` is detected. The new normalization only adds checks, and every earlier check is kept. A random mix of standard JSON escapes is detected in plain, Base64 and percent-encoded form, glued to any Base64-alphabet prefix. No legitimate policy was refused, no input raised an exception, and the cost stays in milliseconds. Every earlier finding stays closed or keeps its recorded status. The replay against all five baselines and the ten legacy dry runs are clean in both modes. G2 is met. Live submission still depends on G1, G3 and G4, which this review does not change. The items in *Optional changes* are not blockers.

**Cross-model review is not independent human peer review.** This reviewer is Anthropic Claude Opus 5.5. The coordinator states that OpenAI Codex built the repair, so the providers differ. No live HTTP, publication, credentials, private materials, external messages, uploads, child agents or pushes were involved. Every key and policy in this review is synthetic.

## Scope and identity

| Item | Value |
| --- | --- |
| Reviewed commit | `8e74d7a23d82bc637a4060191a0e72aba90ebbc3`, tree `9d5c1116a040576e857d279bf28fecb3318b9ad2`, parent `405cf296`, clean worktree at start |
| Publisher scope since [recheck 2](G2-recheck-2.md) at `c7ad92ba` | Only this commit changes the publisher, tests or ReleaseEng note. The publisher diff adds `_json_string_view` and `_policy_contains_key` (lines 161–181) and one line in `_contains_credential` (198–199). It removes nothing. The test diff adds only `test_serializer_specific_policy_escapes`. `.github` and `papers` are unchanged. `git diff --check 405cf296 8e74d7a2` passed. The other commits since `c7ad92ba` touch only mathematics notes, the Lean audit entry points and `scripts/verification` |
| Publisher blob, SHA-256 | `caf902e3bd70afc6831723db4d9b218305044423`, `5293a83b21ee2483abf3ec670894fdc63bc9d8473d16c5d29a26f4713c72b052` |
| Tests blob, SHA-256 | `cf597045eba636a4e0ca88cdb81a4e13b9a6a087`, `039c6d266773b12817dbe8a2a71ffcb7f606f0112db0963602263ff456aad19e` |
| Note, replay driver, workflow blobs | `cdaec3af6dae89b37f5edeb5d1cb7d8eb65ba0cc`, `d54d5bb166755589932ffca1d27dbb899f4e5332`, `c5b90346eef529a54b2832cd6a5481b9cbde6000` |
| Baselines | Dispatch `6c8389ae…` (`dcde1c9b`), original `5ecb4e26…` (`0038506b`), first-reviewed `410bc986…` (`8d5b57da`), recheck-1 `0ede43af…` (`4edcb951`), recheck-2 `b521c71e…` (`c7ad92ba`) |

The SHA-256 values match the [builder note](../../notes/phase85/ReleaseEng/README.md#policy-normalization), and the suite has 80 tests as it states. Sources read: [AGENTS.md](../../AGENTS.md), [G2](../../docs/phase85-release.md#g2--repair-and-challenge-the-publisher), the [first G2 review](G2-review.md), [recheck 1](G2-recheck-1.md), [recheck 2](G2-recheck-2.md), the Phase 84 [original review](../phase84/G4-eng-review.md) and [recheck](../phase84/G4-eng-recheck-1.md), the builder note, the [replay driver](../../notes/phase85/ReleaseEng/replay.py), the full commit diff, [`upload`](../../scripts/alphaxiv_publish.py#L1665-L1740) and the outcome and receipt paths that call `_contains_credential`.

## The repair

In every pass of the bounded percent-decoding loop, [`_contains_credential`](../../scripts/alphaxiv_publish.py#L183-L205) now also checks two views:

1. **A JSON-unescaped view of the value.** [`_json_string_view`](../../scripts/alphaxiv_publish.py#L161-L164) decodes `\uXXXX` in either case and `\"`, `\\` and `\/` in a single left-to-right pass. So `\\u0022` correctly becomes a backslash followed by the text `u0022`.
2. **A decoded view of each Base64 run.** [`_policy_contains_key`](../../scripts/alphaxiv_publish.py#L167-L180) takes each maximal run of at least 11 characters from `[A-Za-z0-9+/_-]`. At character shifts 0–3 it drops a lone final sextet, repairs the padding and decodes the run with both alphabets mapped together. It decodes as Latin-1 and then checks the result and its JSON-unescaped view.

Both views are compared case-insensitively with the key. The enumerated spellings, the hex and Base64 fragment needles and the `\x`/`\u00` loop are unchanged. A key that contains literal backslashes is therefore still matched raw.

The design is sound on four counts:

- **Detection only grows.** The new tests are combined with the old ones by OR, so nothing detected at `c7ad92ba` can be missed now.
- **Alignment is complete.** A Base64-alphabet prefix of any length *p* glued to the token is handled at shift *p* mod 4. An 8-byte key encodes to at least 11 characters, so the length threshold never hides a supported key.
- **Decoding cannot raise.** Every run lies inside the alphabet, and its length is reduced to 0, 2 or 3 mod 4 before padding. So `b64decode(..., validate=True)` cannot fail. This matters because `_contains_credential` also runs on the post-transport path, in `classify_outcome` and [`_serialize_sanitized_json`](../../scripts/alphaxiv_publish.py#L1974-L1978). An exception there would turn a classified outcome into `unknown`. Probe P4 confirms it on Hail with Python 3.14.4.
- **No new output.** The function returns only a Boolean. No decoded view reaches a diagnostic, trace or receipt.

## R1b · closed

The serializer outputs were regenerated independently with the real libraries, offline. The keys were 217 synthetic keys:

- for each of the 94 visible ASCII characters *c*, the key `Ab3` + *c* + `xY9z` and a 32-character key containing *c* twice;
- the R1b keys `tok=abc+def/ghi`, `sk+Ab9/xQ7=`, `a+b=c` + backtick + `de` and `ab"cd\ef`;
- a key of all 94 symbols, keys of 512 characters, keys made mostly of quotes and backslashes, a key containing a literal `\u0041`, and 14 random keys of lengths 8–511.

Each key sat behind 0, 1 or 2 filler characters in an object-shaped GCS policy (`expiration`, `conditions` with `eq` and a bucket object) and in an array-shaped one (`starts-with`). Every document was checked to round-trip through `json.loads` to the filler plus the key. Each was tested directly and as `-F "policy=…"` through the real `upload`, in both Base64 alphabets, padded and unpadded. `tool` was mocked, and `_read_reply` was replaced by a recorder.

| Serializer (real library) | Plain documents (missed) | Base64 uploads | Reached transport at `c7ad92ba` | Reached transport at `8e74d7a2` |
| --- | --- | --- | --- | --- |
| Node v24.5.0 `JSON.stringify` | 1,302 (0) | 5,208 | 0 | 0 |
| Gson 2.10.1 `disableHtmlEscaping()` | 1,302 (0) | 5,208 | 0 | 0 |
| .NET 10.0.16 `UnsafeRelaxedJsonEscaping` | 1,302 (0) | 5,208 | 0 | 0 |
| **Gson 2.10.1 default** | 1,302 (0; 6 at `c7ad92ba`) | 5,208 | **312**, 13 keys | **0** |
| **.NET 10.0.16 default** | 1,302 (0; 48 at `c7ad92ba`) | 5,208 | **576**, 24 keys | **0** |

The `c7ad92ba` column comes from the same probe run against the recheck-2 publisher. It reproduces R1b, and the last column shows that the repair closes it. At `8e74d7a2`, every case was refused with a fixed message that does not contain the key, and the recorder stayed empty. For example, Gson writes `sk+Ab9/xQ7\u003d` and .NET writes `ab\u0022cd\\ef` in the key field. Both are now refused before transport.

**Builder regression.** `test_serializer_specific_policy_escapes` writes these library spellings by hand: Gson's lowercase `\u003d`, .NET's uppercase `\u002B`, `\u0022` and `\u0060` with `\\`, and a mixed escaping of letters. Each is tested at filler 0–2 characters, plain, and in both alphabets padded and unpadded. Each must be refused before transport. The test fails against the `c7ad92ba` publisher (80 run, 1 failure, that test) and passes at `8e74d7a2`. It is therefore a real guard. The strings were not produced by the libraries, but they equal the libraries' output, as the P1 regeneration confirms.

## Regression safety and the note's claims

| Check | Evidence |
| --- | --- |
| Arbitrary mixed standard escapes (the note's claim) | P2: 1,500 random keys of lengths 8–64. Each key character was written independently as raw (where JSON permits), `\u` lowercase, `\u` uppercase, or `\"`, `\\`, `\/` where they apply. There was random filler of 0–7 characters. Every document round-trips through `json.loads`. Each was tested plain, and in Base64 in both alphabets, padded and unpadded. The Base64 forms were tested behind a random 0–7-character Base64-alphabet prefix, percent-encoded and double percent-encoded. There were 1,800 further upload cases through `policy`, an `X-Goog-Policy` header and a percent-encoded URL query. Misses 0, errors 0. Against `c7ad92ba`: 18,846 misses. The claim *arbitrary choices of standard printable ASCII JSON escapes in a single policy document* holds for plain, Base64 and percent-encoded carriers within the depth bound |
| No false positives | P3: 20,000 random 400-character Base64 strings against four keys, including one with all 94 symbols, gave 0 matches. Legitimate signed-POST policies sent normally: 96 of 96 uploads, 24 documents. The policies held `starts-with`, `content-length-range`, a metadata value containing `<&'+=` + backtick + `"\/`, escaped solidus and `\u003d`/`\u002B` escapes of non-key text, with signature, algorithm, header and file fields. A realistic receipt passed `_serialize_sanitized_json`, and an allowlisted reply was accepted, for all four keys |
| No exceptions | P4: 26,552 calls on random text built from the Base64 alphabets, `%`, `\`, `u`, `=`, quotes, a lone surrogate, `İ` and the Kelvin sign. The lengths were 0–199, 1,000 and 4,096, and every run length from 11 to 299 was tried behind 0–7 prefix bytes. Every call returned a Boolean |
| Cost | P5 on Hail, 512-character key: 3.0–3.3 ms on a 64 KiB Base64 run, 23.5–25.7 ms on a 64 KiB value percent-encoded four times, 1.8–1.9 ms on plain text. Upload instructions are capped at 64 KiB |
| `-O` | The new code has no `assert`. Results are identical in both modes |

## Prior findings and limitations

| Item | Status at `8e74d7a2` |
| --- | --- |
| 1 · Root containment | **Closed for Linux live scope.** The code is unchanged since the first review, whose probes stand. The descriptor-walk, parent-swap and reparse tests pass in both modes |
| 2 · Git identity and verified bytes | **Closed.** Unchanged code. The strict archive-flag, linked-worktree, moving-tag and changed-disk tests pass. N3 stays closed ([L1377](../../scripts/alphaxiv_publish.py#L1377) requires `e.get("archived", False) is False`) |
| 3 · Credential confinement | **Closed for the stated finite policy.** R1, R1a and R1b are closed. Fixed diagnostics, short-key refusal and the other encodings are unchanged, and their tests pass |
| 4 · Ambiguous outcomes | **Closed for outcome safety.** Unchanged code. The new checks cannot raise on the post-transport path (P4) |
| 5 · Ledger and lock | **Remains closed for local scope** |
| N1 · Classified result lost after storage failure | **Unchanged, still recommended.** The success writes and `print(serialized)` at [L2181–L2184](../../scripts/alphaxiv_publish.py#L2181-L2184) remain inside the `try`. The fallback at [L2185–L2195](../../scripts/alphaxiv_publish.py#L2185-L2195) can replace a classified pending record with `unknown`. Retry stays blocked, so this is safe |
| N2 · Entities and `\u{…}` | **Unchanged, optional.** P7 confirms that both are still undetected |
| N4 · Workflow receipts are not durable | **Unchanged, scope.** The workflow is untouched. G4 should use the reviewed local Linux CLI with a persistent private `--result` outside Git state |
| Recheck-2 observations | **Closed.** The `org.json` spelling `ab<\/cd/ef` and the PHP hex-flag spelling `\u003C\u0022\u0026\u0027` are detected in Base64. Both were missed at `c7ad92ba` |

**Linux-only scope is enforced.** Probe P6 patched `sys.platform` to `win32`, `darwin`, `freebsd14` and `cygwin`. Each refused with the Linux message at six entry points: `main --publish`, `upload`, `_validate_api_key`, `post_json`, `write_private_text` and `_state_dir_for_repo`. That gave 24 of 24 refusals, with `tool` never called and no file written. On Hail, `_require_live_platform` passes. The supported key format is still `[!-~]{8,512}` ([`_validate_api_key`](../../scripts/alphaxiv_publish.py#L213-L219)). That is why the four short escapes and `\u` cover every JSON escape of a supported key.

## Optional changes, not blocking

None of these is a regression. Each lies outside the finite policy that the note documents, which "does not promise detection of arbitrary nested transformations".

- **O1 · Line-wrapped Base64.** A policy wrapped at 76 columns, as written by `base64.encodebytes`, coreutils `base64` or Java's MIME encoder, is detected only when the key does not straddle a line break. That was 54 of 80 prefix lengths for a Gson-escaped 16-character key. This was the same at `c7ad92ba` for the raw spelling. Signed-POST policies are normally unwrapped. Allowing `\r` and `\n` inside a run, and deleting them before decoding, would close this cheaply.
- **O2 · Hex of an escaped document.** Hex needles still come only from the enumerated spellings. So the hex of a Gson-default document is not detected. Hex is not a policy encoding.
- **O3 · Nested forms.** Base64 inside JSON inside Base64, and doubly JSON-escaped documents, are not detected. Plain and percent-encoded doubly escaped text is not detected either. The note excludes these explicitly.
- **O4 · Fixtures.** A few documents produced by the real libraries could be committed as literal fixtures, as recheck 2 suggested. The hand-written spellings are equivalent.
- **O5 · Note formatting.** The heading `## Policy normalization` follows the previous paragraph with no blank line. CommonMark still renders it as a heading.

## Independent Hail replay

The reviewed commit was archived with `git -c core.autocrlf=false archive`. The archive held the publisher, tests, ReleaseEng note and driver, workflow and `papers/`. The five baseline publishers and the recheck-2 tests were added with `git show`, together with the scratch probe and the synthetic serializer outputs. The archive was streamed over `ssh -o BatchMode=yes hail` into the private directory `/tmp/p85_G2rechk3.MXzXvA`, created with `mktemp -d` under `umask 077` (mode 0700). Every command ran under `env -i PATH=/usr/bin:/bin HOME=$d/home TMPDIR=$d/tmp LC_ALL=C.UTF-8` with `python3 -I -B`. The exit trap removed the directory and confirmed its absence. Two smaller runs measured the probes and the new test against the recheck-2 publisher. They used `/tmp/p85_G2rechk3b.ojzUsc` and `/tmp/p85_G2rechk3c.gj1TMi`, which were removed in the same way. The first stopped at import because it had no `papers/`. SSH exited 0 for the final runs. Hail: Linux 7.0.0-43-generic x86_64, Python 3.14.4, Git 2.53.0. `git hash-object` and `sha256sum` on Hail reproduced every blob ID and digest above.

| Command | Result |
| --- | --- |
| `scripts/test_alphaxiv_publish.py -v` and `-O -v` in the archived tree | 80 ok each, no warnings |
| `replay.py` against each of the dispatch, original, first-reviewed, recheck-1 and recheck-2 publishers | 80 passed in every run, ordinary and `-O` (10 runs). Both streams matched for all ten synthetic workflow choices in every run |
| Legacy dry runs of the ten workflow papers on the archived real `papers/`, comparing stdout, stderr and exit code with all five baselines | 10 of 10 exit 0 with `nothing was sent`, and 50 of 50 baseline comparisons identical, in each mode |
| Probes P1–P7, ordinary and `-O` | 23 tests ok in each mode: 7 probes plus the 16 inherited `Phase85PublisherTests` tests. The results are identical in both modes. The probes subclass `Phase85PublisherTests`, so `OPENER.open` fails if called and is asserted unused. P1–P4 and P6 assert. P5 and P7 record measurements |
| P1, P2 and P7 against the recheck-2 publisher (measurement only) | The R1b counts in the table above and the 18,846 misses in P2. The recheck-2 observations are missed |
| The 80 tests of this commit against the recheck-2 publisher | 79 pass, and `test_serializer_specific_policy_escapes` fails |

The serializer outputs are synthetic documents produced from synthetic keys, with no network access. Node and Gson ran on this Windows host. The Gson 2.10.1 jar came from the local Gradle cache, SHA-256 `4241c14a7727c34feea6507ec801318a3d4a90f070e4525681079fb94ee4c593`, and ran on OpenJDK 11.0.16.1. For .NET, a separate private directory on Hail, `/tmp/p85_G2r3gen.7q3UJo`, compiled the generator with the SDK 10.0.116 Roslyn `csc.dll` against the installed reference assemblies. No project, restore or package source was used, and `DOTNET_CLI_TELEMETRY_OPTOUT=1` was set. The generator ran on runtime 10.0.16, and the directory was removed and its absence confirmed. On this Windows 11 host (Python 3.13.13), a separate fuzz of the decode call raised no exception. The probe script and generators are scratch files and are not committed.

## Before live submission

1. G2 is satisfied at `8e74d7a23d82bc637a4060191a0e72aba90ebbc3`. Any later change to the publisher or its tests needs a fresh recheck by a different provider from the builder.
2. N1, N2 and O1 are cheap and optional.
3. G1, G3 and G4 are unchanged by this review. G4 should use the local Linux CLI with a persistent private `--result` (N4).
