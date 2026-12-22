# Phase 85 G2 · Publisher security recheck 2

**Verdict: REVISE, one narrow required fix.** R1a as specified is closed. Base64 policies written with minimal JSON escaping, an escaped solidus, or Go-style HTML-safe escaping in either hex case are refused before transport at every offset and in both alphabets. The previous findings remain closed for the stated Linux scope, and the replay and the ten legacy dry runs are clean. The enumerated spellings, however, still miss the default output of two widely used JSON serializers. Gson 2.10.1 escapes `=` as `\u003d`. .NET 10 `System.Text.Json` escapes `"`, `+` and `` ` `` as `\u0022`, `\u002B` and `\u0060`. A Base64 `policy` that these serializers write for a supported key containing one of those characters reached the mocked transport with the escaped key in the outbound body. The defect is of the same kind as R1a, and `+` and `=` are common in real tokens. The fix is small, but it changes the release path, so G2 needs another recheck by a different provider. Keep live submission closed until then.

**Cross-model review is not independent human peer review.** This reviewer is Anthropic Claude Opus 5.5. The coordinator states that OpenAI Codex built the repair under review, so the providers differ. No live HTTP, publication, credentials, private materials, external messages, uploads, child agents or pushes were involved. Every key in this review is synthetic.

## Scope and identity

| Item | Value |
| --- | --- |
| Verified head | `8c66536464cfb7b4c80ce9a2a10183d36e83cb7f`, tree `7e9e204bb0c7ee72480bbd956fefefb8403b98c9`, parent `c7ad92ba`, clean worktree at start. It adds only `reviews/phase85/C-complexity.md`. `git diff --quiet c7ad92ba 8c665364` over `scripts`, `notes/phase85/ReleaseEng`, `.github` and `papers` passed |
| Reviewed publisher commit | `c7ad92ba86ac6cb090520f4a977dfac6c45470e3`, tree `827d37def3e3083b320d38c22f5acd2bbb31895a`, parent `b3d56ad3`. Since [recheck 1](G2-recheck-1.md) at `4edcb951`, this is the only commit that changes the publisher scope. The publisher diff touches only lines 135–170 (`_credential_spellings`, `_base64_fragments`, `_contains_credential`). `.github` and `papers` are unchanged. `git diff --check 4edcb951 c7ad92ba -- scripts notes/phase85/ReleaseEng` passed |
| Publisher blob, SHA-256 | `ee4fa4b5f0d70018ed0c3791f2fe0ac93f0b868d`, `b521c71ecddc975f1237db756ee1d0b074662303bd0fb14f160f1be38ebc29f1` |
| Tests blob, SHA-256 | `51c85feb8bcda7d0466a870b713a97f28f9174ba`, `57a6bb071e5a999e66ade906e792902134ed7fae59668b65746ee9d7d6434992` |
| Note, replay driver, workflow blobs | `7d381086e9f47ed57cbb1f18ac419dcb4436fccb`, `d54d5bb166755589932ffca1d27dbb899f4e5332`, `c5b90346eef529a54b2832cd6a5481b9cbde6000` |
| Baselines | Dispatch `47e9e038…` (`dcde1c9b`), original `6a127e0e…` (`0038506b`), first-reviewed `def61f45…` (`8d5b57da`), recheck-1 `62e2f288…` (`4edcb951`) |

The SHA-256 values match the [builder note](../../notes/phase85/ReleaseEng/README.md#json-policy-recheck), and the suite has 79 tests as it states. Sources read: [AGENTS.md](../../AGENTS.md), [G2](../../docs/phase85-release.md#g2--repair-and-challenge-the-publisher), the [first G2 review](G2-review.md), [recheck 1](G2-recheck-1.md), the Phase 84 [original review](../phase84/G4-eng-review.md) and [recheck](../phase84/G4-eng-recheck-1.md), the builder note and [replay driver](../../notes/phase85/ReleaseEng/replay.py), the full commit diff, [`upload`](../../scripts/alphaxiv_publish.py#L1641-L1716) and the outcome path.

## Required fix

**R1b · Medium, narrow · Finding 3 · Default HTML-safe escaping in Gson and .NET is not covered.** [`_credential_spellings`](../../scripts/alphaxiv_publish.py#L135-L143) builds a fixed set of spellings: the raw key; minimal JSON quoting (`\"`, `\\`); that quoting with `<`, `>`, `&` and optionally `'` as `\u00XX` in either hex case; and each of these with `/` as `\/`. Base64 and hex needles are derived from each spelling. Some mainstream serializers escape characters outside this set by default. Synthetic policies were generated with the real libraries, offline, from 214 synthetic keys. The keys were `Ab3` + *c* + `xY9z` and a 32-character key containing *c* twice, for each of the 94 visible ASCII characters *c*, plus 26 further keys. Each key was placed behind 0, 1 or 2 filler characters in an object-shaped and an array-shaped GCS policy. Each document was Base64-encoded in both alphabets, padded and unpadded, and sent as `-F "policy=…"` through the real `upload` with `tool` mocked and `_read_reply` replaced by a recorder.

| Serializer (real library) | Base64 cases | Reached transport | Characters missed for the 8-character keys |
| --- | --- | --- | --- |
| Node v24.5.0 `JSON.stringify` | 5,136 | 0 | none |
| Gson 2.10.1 `disableHtmlEscaping()` | 5,136 | 0 | none |
| .NET 10.0.16 `System.Text.Json`, `UnsafeRelaxedJsonEscaping` | 5,136 | 0 | none |
| **Gson 2.10.1 default** (`new Gson()`) | 5,136 | **240** | `=` |
| **.NET 10.0.16 `System.Text.Json` default** | 5,136 | **496** | `"` `+` `` ` `` |

The recorder captured these outbound `policy` values. Each decodes as shown:

```text
Gson default,  key tok=abc+def/ghi  ->  {"conditions":[["eq","$key","tok\u003dabc+def/ghi"]]}
.NET default,  key tok=abc+def/ghi  ->  {"conditions":[["eq","$key","tok=abc\u002Bdef/ghi"]]}
.NET default,  key sk+Ab9/xQ7=      ->  {"conditions":[["eq","$key","sk\u002BAb9/xQ7="]]}
```

For a uniformly random supported key, the probability of containing at least one of `"`, `+`, `` ` `` or `=` is 0.29 at 8 characters, 0.50 at 16 and 0.75 at 32. Tokens drawn from a Base64 alphabet commonly contain `+` and `=`. The real alphaXiv key alphabet is still undocumented in the repository. The builder note accurately describes what the implementation covers ("angle brackets, ampersands and apostrophes"), but the default HTML-safe modes of these two libraries escape more. Recheck 1 treated escaping by the policy writer as within G2.3, unlike arbitrary transformations, so the same reasoning applies here.

A related gap without Base64 also exists. An unencoded .NET-style document for a key containing both `"` and `\` (`ab\u0022cd\\ef`) is not detected, because the escape loop turns `\u0022` into `"` but leaves `\\`. This affected 18 of the 1,284 plain .NET documents, all from the 3 keys containing both characters.

Either fix closes R1b:

- **Preferred: normalize rather than enumerate.** In each pass of the existing bounded loop in [`_contains_credential`](../../scripts/alphaxiv_publish.py#L161-L181), add two views. First, a JSON-unescaped view that decodes every `\uXXXX` in either case and `\"`, `\\` and `\/`. Second, for each maximal Base64-alphabet run of at least 11 characters, a decoded view in each alphabet at character shifts 0–3, with the padding repaired and the result decoded as Latin-1. Rescan the decoded view, including its JSON-unescaped form, within the same depth bound. Keep the existing views, because a key can contain literal backslashes. This covers any subset of standard JSON escapes, including the observations below, and ends the cycle of adding one serializer per round. A whole-field Base64 policy decodes at shift 0. The existing offset fragments still cover keys embedded inside other Base64 runs.
- **Minimal alternative.** Add the Gson default spelling (`<`, `>`, `&`, `=`, `'` as lowercase `\u00XX`) and the .NET default spelling (`"`, `&`, `'`, `+`, `<`, `>` and `` ` `` as uppercase `\u00XX`, `\` as `\\`), each with and without `\/`. As plain needles, these spellings also close the unencoded .NET case above.
- **Or restrict the key format.** Restrict [`_validate_api_key`](../../scripts/alphaxiv_publish.py#L189-L195) to `[A-Za-z0-9._~-]`, which none of the five serializers above escapes. Document the restriction in the note. This is valid only if real keys are known to fit.

For the regression, commit literal Gson-default and .NET-default policy documents, generated offline, for keys containing `=`, `+`, `"` and `` ` ``, at 0, 1 and 2 filler characters, in both alphabets, padded and unpadded. Each must be refused before transport. Also add the unencoded .NET document for a key containing `"` and `\`. Keep the 79 existing tests.

## R1a as specified · verified

| Requirement | Evidence |
| --- | --- |
| Minimal, escaped-solidus and HTML-safe policies | Probe S1: 30,816 upload cases with no misses. The cases cover all 214 keys, filler of 0–2 characters, object and array shapes, six Python-written styles (default, compact, `\/`, lowercase HTML, uppercase HTML, lowercase HTML with `\/`), both alphabets, padded and unpadded. Every case was refused with a fixed message containing no key, and the recorder stayed empty. Every unencoded document was also detected directly. Each document was checked to round-trip through `json.loads` |
| Real minimal and relaxed serializers | S2: Node, Gson with HTML escaping disabled and .NET relaxed, 15,408 Base64 cases, none sent, and every unencoded document was detected |
| Builder regression | `test_serialized_policy_credentials_refused_before_transport` covers `a"b\c/de`, `a<&>"/\b` and the test key, with filler of 0–2 characters, lowercase and uppercase HTML, with and without `\/`, in both alphabets. It passes in both modes. The documents are produced by Python string replacement, so they cannot reveal R1b |
| Arithmetic of the derived needles | Unchanged from recheck 1. Each spelling goes through the same three-offset fragment construction, so R1 holds per spelling. S4: 2,176 direct cases were all detected. The keys had lengths 8–20, 31–33, 64, 100, 255, 511 and 512, plus the edge keys `a?>?a?>?`, `????????`, `>>>>>>>>`, `~`×512 and the test key. Random prefixes were 0–6 bytes and suffixes 0–3 bytes. Encodings were both alphabets, padded, unpadded, upper-cased and lower-cased |
| Positions and wrappers | S5: 1,512 upload cases, all refused before transport. The wrappers were GCS `eq` and `starts-with` policies, `user:` and `Bearer `, behind 0–2 filler bytes, in both alphabets, raw, percent-encoded or double-percent-encoded. The positions were `policy`, `signature`, `x-goog-meta-*`, `X-Upload-Token`, the URL query, and values split by shell quotes or a backslash |
| No usability regression | S6: 0 of 20,000 random 400-character Base64 strings matched one of four keys, including two with many special characters. Legitimate Base64 GCS policies with signature, metadata header and file field were sent normally for the test key and the 8-character key. A 512-character key containing every symbol cost 2.1 ms per call on a 64 KiB value. The ten legacy dry runs are unchanged (below) |

## Observations, not blocking

The preferred R1b fix would close all of these. Each is emulated from documented behaviour, and the probe records each as an observation rather than an assertion:

- The `org.json` library escapes `/` only after `<`. The document for `ab</cd/ef`, `…"ab<\/cd/ef"…`, is not detected in Base64.
- PHP's non-default `JSON_HEX_TAG|JSON_HEX_AMP|JSON_HEX_APOS|JSON_HEX_QUOT` flags write uppercase `\u0022`. A Base64 document for `k<"&'z12` is not detected.
- N2 is unchanged: HTML numeric entities and `\u{…}` escapes are not decoded.

## Prior findings and limitations

| Item | Status at `c7ad92ba` |
| --- | --- |
| 1 · Root containment | **Closed for Linux live scope.** The code is unchanged since the first review, whose probes stand. The retained descriptor-walk, parent-swap and reparse tests pass in both modes |
| 2 · Git identity and verified bytes | **Closed.** Unchanged code. Strict archive-flag, linked-worktree, moving-tag and changed-disk tests pass. N3 stays closed ([L1353](../../scripts/alphaxiv_publish.py#L1353) requires `e.get("archived", False) is False`) |
| 3 · Credential confinement | **Partial, R1b open.** R1 and R1a as specified are closed. Fixed diagnostics, short-key refusal and the other encodings are unchanged, and their tests pass |
| 4 · Ambiguous outcomes | **Closed for outcome safety.** Unchanged code |
| 5 · Ledger and lock | **Remains closed for local scope** |
| N1 · Classified result lost after storage failure | **Unchanged, still recommended.** The success writes and `print(serialized)` at [L2158–L2160](../../scripts/alphaxiv_publish.py#L2158-L2160) remain inside the `try`. The fallback at [L2161–L2171](../../scripts/alphaxiv_publish.py#L2161-L2171) can replace a classified pending record with `unknown`. Retry stays blocked |
| N2 · Entities and `\u{…}` | **Unchanged, optional** |
| N4 · Workflow receipts are not durable | **Unchanged, scope.** The workflow is untouched. G4 should use the reviewed local Linux CLI with a persistent private `--result` outside Git state |

**Linux-only scope is enforced.** Probe S7 patched `sys.platform` to `win32`, `darwin`, `freebsd14` and `cygwin`. Each platform refused with the Linux message at six entry points, `main --publish`, `upload`, `_validate_api_key`, `post_json`, `write_private_text` and `_state_dir_for_repo`: 24 of 24 refusals, with `tool` never called and no file written. On Hail, `_require_live_platform` passes. Natively on this Windows 11 host (Python 3.13.13), `--publish` for `06-multiplicative-lambert` refused with `publication requires Linux with no-follow directory handles` (exit 1). A dry run printed `Dry run: nothing was sent to alphaXiv.` with exit 0.

## Independent Hail replay

The reviewed commit was archived with `git -c core.autocrlf=false archive`. The archive held the publisher, tests, ReleaseEng note and driver, workflow and `papers/`, with the four baseline publishers, the scratch probe script and the synthetic serializer outputs. It was streamed over `ssh -o BatchMode=yes hail` into the private directory `/tmp/p85_G2rechk2.qSwcl2` (created with `mktemp -d`, mode 0700, under `umask 077`). Every command ran under `env -i PATH=/usr/bin:/bin HOME=$d/home TMPDIR=$d/tmp LC_ALL=C.UTF-8` with `python3 -I -B`. The exit trap removed the directory and confirmed its absence, and SSH exited 0. Hail: Linux 7.0.0-43-generic x86_64, Python 3.14.4, Git 2.53.0. `git hash-object` and `sha256sum` on Hail reproduced every blob ID and digest above.

| Command | Result |
| --- | --- |
| `replay.py` against each of the dispatch, original, first-reviewed and recheck-1 publishers, ordinary and `-O` | 79 passed in each of the 8 runs. Both streams matched for all ten synthetic workflow choices in every run |
| `scripts/test_alphaxiv_publish.py -v` and `-O -v` in the archived tree | 79 ok each, no warnings |
| Legacy dry runs of the ten workflow papers on the archived real `papers/`, comparing stdout, stderr and exit code against all four baselines | 10/10 identical in each mode, every run exit 0 with `nothing was sent` |
| Probes S1–S8, ordinary and `-O` | 38 tests ok in each mode: 8 probes plus the 30 inherited `Phase85PublisherTests`. Results are identical in both modes. The probes subclass `Phase85PublisherTests`, so `OPENER.open` fails if called and is asserted unused. S2 asserts that the minimal and relaxed serializers are detected. It records the Gson and .NET defaults as R1b measurements. S8 records observations |

The serializer outputs were synthetic documents produced from synthetic keys, with no network access. Node and Gson ran on this Windows host. The Gson 2.10.1 jar came from the local Gradle cache, SHA-256 `4241c14a7727c34feea6507ec801318a3d4a90f070e4525681079fb94ee4c593`, and ran on OpenJDK 11.0.16.1. For .NET, a separate private `/tmp/p85_G2r2gen.fYNOkJ` on Hail compiled the generator directly with the SDK 10.0.116 Roslyn `csc.dll` against the installed reference assemblies. There was no project, restore or package source, and `DOTNET_CLI_TELEMETRY_OPTOUT=1` was set. The generator ran on runtime 10.0.16, and the directory was removed and its absence confirmed. The probe script and generators are scratch files and are not committed.

## Required before live submission

1. Fix R1b, preferably by normalization, and add the literal Gson-default and .NET-default regression. Keep the 79 tests, then replay ordinary and `-O` on Hail with the ten legacy dry runs.
2. Obtain a fresh recheck of the exact new SHA by a different provider than the builder. N1 and N2 remain optional and cheap.
3. G1, G3 and G4 are unchanged by this review.
