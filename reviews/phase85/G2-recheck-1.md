# Phase 85 G2 · Publisher security recheck 1

**Verdict: REVISE, one narrow required fix.** The R1 repair is correct for verbatim keys. It detects every byte offset in both Base64 alphabets, padded or unpadded, for every supported length from 8 to 512 characters, and it raised no false positives on random data. A policy document, however, is JSON. Every JSON serializer escapes `"` and `\`, and common ones also escape `/` or `<`, `>` and `&`. A supported key that contains one of these characters therefore appears in an encoded policy in escaped form, and the check misses it. The builder's own test key `aa?bbb>>test-key`, Base64-encoded inside a policy produced by Go's default HTML-safe JSON encoder, reached the mocked transport. The other findings hold for the stated Linux scope. The fix is small, but it changes the release path, so G2 needs another recheck by a different provider. Keep live submission closed until then.

**Cross-model review is not independent human peer review.** This reviewer is Anthropic Claude Opus 5.5, the same provider as the [first G2 review](G2-review.md). The coordinator must confirm that the R1 repair was built by a different provider. No live HTTP, publication, credentials, private materials, external messages, uploads, child agents or pushes were involved.

## Scope and identity

| Item | Value |
| --- | --- |
| Reviewed commit | `4edcb951e699c310a27acc4da1396b155c33a4ce`, tree `17ee4f5713f8f7e87c212ab6cf8ae80d5b4f500c`, clean worktree at start |
| Publisher-scope change since the first review | Only this commit. `git diff --quiet 8d5b57da 4edcb951^` over the publisher, tests, `notes/phase85/ReleaseEng` and `.github` passed, and the workflow is unchanged in this commit. `git diff --check 4edcb951^ 4edcb951 -- scripts/ notes/phase85/ReleaseEng/` passed |
| Publisher blob, SHA-256 | `62e2f2885dd6970cceaf98097a2552f0d14defc2`, `0ede43af060ec0d8509e05039e71f41e3fba84ebbaa2494dfb6d45113660f472` |
| Tests blob, SHA-256 | `c5cb30e2e9707b7b618300a2220841278a18ba0e`, `502f5a86fb88da7025f7504337ea86dcbf5ce19f9cf888e27c6123f3e1a707cd` |
| Note and replay blobs | `82bf1991d6544c69540c16f87d00a5a06d9c439c`, `d54d5bb166755589932ffca1d27dbb899f4e5332` |
| Baselines | Dispatch `47e9e038…` (`dcde1c9b`), original `6a127e0e…` (`0038506b`), first-reviewed `def61f45…` (`8d5b57da`) |

The SHA-256 values match the [builder note](../../notes/phase85/ReleaseEng/README.md#revision-after-independent-review). Sources read: [G2](../../docs/phase85-release.md#g2--repair-and-challenge-the-publisher), the [first G2 review](G2-review.md), the Phase 84 [original review](../phase84/G4-eng-review.md) and [recheck](../phase84/G4-eng-recheck-1.md), the builder note and [replay driver](../../notes/phase85/ReleaseEng/replay.py), the full commit diff, the upload parser and [`upload`](../../scripts/alphaxiv_publish.py#L1622-L1700), the live entry points and the outcome path.

## Required fix

**R1a · Medium, narrow · Finding 3 · Base64 policies with a JSON-escaped key are not detected.** [`_contains_credential`](../../scripts/alphaxiv_publish.py#L135-L162) now builds Base64 needles from the raw key bytes only. A signed POST `policy` is Base64 of a JSON document, so whatever wrote that document has already JSON-escaped the key. The supported key alphabet `[!-~]` includes the characters that serializers rewrite. Probe Q7 on Hail placed the 8-character key `Ab3?xY9z`, with `?` running over all 94 visible ASCII characters, inside `{"conditions":[["eq","$key","…"]]}` at each of the three offsets. It then Base64-encoded the document in both alphabets. The table lists the characters for which some offset or alphabet was missed.

| Serializer behaviour | Characters missed |
| --- | --- |
| Minimal JSON escaping (Python `json.dumps`, any serializer) | `"` `\` |
| Escaped solidus (PHP default) | `"` `/` `\` |
| HTML-safe escaping (Go `encoding/json` default) | `"` `&` `<` `>` `\` |

With the builder's test key `aa?bbb>>test-key`, a Go-style policy `…"aa?bbb\u003e\u003etest-key"…`, Base64-encoded and sent as `-F policy=…`, went through `upload` and was **sent** to the mocked `_read_reply`. The same text sent unencoded is refused, because the escape loop already decodes `\u00XX`. Even with minimal escaping alone, a random supported key contains `"` or `\` with probability 0.16 at 8 characters, 0.50 at 32 and 0.76 at 64. The real alphaXiv key alphabet is not documented in the repository, so the exposure cannot be ruled out. As a related, already-present gap, an unencoded JSON field containing a key with `"` (`\"`) is also not detected.

Either fix closes this:

- **Preferred.** Generate needles from each JSON-escaped spelling of the key as well as from the raw key: minimal (`\"`, `\\`), additionally `\/`, and additionally `\u003c`, `\u003e`, `\u0026` in both hex cases. Apply the same three-offset Base64 construction to each spelling, and add each spelling as a plain needle. Serializers apply their escaping consistently, so a handful of spellings suffices.
- **Alternative.** Restrict the supported key format in [`_validate_api_key`](../../scripts/alphaxiv_publish.py#L170-L176) to characters that no common serializer escapes, for example `[A-Za-z0-9._~+=-]`. Enforce the restriction in code and document it in the note. This requires confidence that real keys fit.

Add a regression that serializes a Base64 policy with minimal, escaped-solidus and HTML-safe escaping for keys containing `"`, `\`, `/`, `<`, `>` and `&`, at all three offsets in both alphabets. Each case must be refused before transport.

## R1 as specified · verified

| Requirement | Evidence |
| --- | --- |
| Arithmetic | For offset *o*, the fragment keeps Base64 characters *i* with 6*i* ≥ 8*o* and 6*i* + 6 ≤ 8(*o* + *n*), exactly the characters whose six bits lie inside the key. Their values depend only on key bits, so they occur in any encoding where the key starts at a byte position ≡ *o* (mod 3). Padding and boundary characters are excluded. Case folding on both sides can only add matches |
| All offsets, both alphabets, all lengths | Probe Q1: 15,232 direct cases. The keys were of lengths 8–20, 31–33, 64, 100, 255, 511 and 512, three random keys at each length, plus `a?>?a?>?`, `????????`, `>>>>>>>>`, the test key and `~`×512. Random prefixes were 0–6 bytes, including non-ASCII, and random suffixes 0–3 bytes, under both alphabets. Each value was checked padded, stripped of padding, fully upper-cased and fully lower-cased. All were detected. An 8-character key yields 10-character fragments at every offset |
| Through `upload` | Probe Q2: 648 cases, all refused with a fixed message containing no key, and the mocked transport was never called. The keys were the 8-character minimum, the test key and a random 40-character key. Each sat behind 0, 1 or 2 filler bytes inside a GCS policy, an S3-style `starts-with` policy, `user:` and `Bearer ` wrappers. Encodings were both alphabets and percent-encoded Base64 (`%2B`, `%2F`, `%3D`, also double-encoded). Positions were `policy`, `signature`, `x-goog-meta-*`, `X-Upload-Token`, the URL query, and values split by shell quotes or backslashes |
| No usability regression | Probe Q3: 0 of 20,000 random 400-character Base64 strings matched a random 8-character key. A legitimate Base64 GCS policy with signature, metadata header and file field was sent normally for both the test key and the 8-character key. The ten legacy dry runs are unchanged (below) |
| Builder regression | `test_wrapped_credentials_blocked_before_upload` covers both alphabets, the prefixes `""`, `x`, `xy`, `user:` and a JSON prefix, the 8-character minimum, field and header positions, and a negative control. It passes in both modes. The value is inserted verbatim, not serialized, which is why it misses R1a |

## Prior limitations N1–N4

| Item | Status at `4edcb951` |
| --- | --- |
| N1 · Classified result lost after storage failure | **Unchanged, still recommended.** The success writes and `print(serialized)` at [L2139–L2141](../../scripts/alphaxiv_publish.py#L2139-L2141) still run inside the `try`. A `--result` failure after the pending record was replaced by the classified record sends control to the fallback at [L2142–L2152](../../scripts/alphaxiv_publish.py#L2142-L2152), which overwrites it with `unknown`. Retry stays blocked, so outcome safety holds |
| N2 · HTML numeric entities, `\u{…}` escapes | **Unchanged, optional.** Probe Q4 confirms they are not decoded. Double Base64, Base32, Base85, UTF-16 Base64 and space-separated Base64 are also undetected. All of these fall within the documented finite policy, unlike R1a, where the policy wrapper's own serialization is the encoding |
| N3 · Legacy `check_release` archive check | **Closed.** [L1334](../../scripts/alphaxiv_publish.py#L1334) now requires `e.get("archived", False) is False`. Probe Q5 ran the `paper_dir=None` path on real tagged Git fixtures. Absent and `false` were active. `""`, `"false"`, `0`, `1`, `[]`, `{}` and `true` were each refused with the manifest diagnostic |
| N4 · Workflow receipts are not durable | **Unchanged, scope.** The workflow is untouched. G4 should still use the reviewed local Linux CLI with a persistent private `--result` outside Git state |

## Original findings and Linux scope

| Finding | Disposition |
| --- | --- |
| 1 · Root containment | **Closed for Linux live scope.** Unchanged since the first review, whose probes stand. Retained tests pass in both modes |
| 2 · Git identity and verified bytes | **Closed.** Strict pinned archive flag test passes. N3 now aligns the legacy helper |
| 3 · Credential confinement | **Partial, R1a open.** R1 as specified is closed. Fixed diagnostics, short-key refusal and other encodings are unchanged and their tests pass |
| 4 · Ambiguous outcomes | **Closed for outcome safety.** N1 is still recommended |
| 5 · Ledger and lock | **Remains closed for local scope.** N4 covers the workflow |

**Linux-only scope is enforced and usable.** Probe Q6 patched `sys.platform` to `win32`, `darwin`, `freebsd14` and `cygwin`. Each refused with the Linux message at six entry points: `main --publish`, `upload`, `_validate_api_key`, `post_json`, `write_private_text` and `_state_dir_for_repo`. On Hail, `_require_live_platform` passes, and the retained end-to-end test `test_real_default_control_and_mocked_http` runs the default control ref through mocked HTTP. It writes the private result without the key or the upload command. Natively on this Windows 11 host (Python 3.13.13), `--publish` refused with `publication requires Linux with no-follow directory handles`, and a dry run of `06-multiplicative-lambert` printed `Dry run: nothing was sent to alphaXiv.` with exit 0.

## Independent Hail replay

The reviewed commit was archived with `git -c core.autocrlf=false archive`. The archive held the publisher, tests, ReleaseEng note and driver, the workflow, `papers/`, the three baseline publishers and a scratch probe script, which is not committed. It was streamed over `ssh -o BatchMode=yes hail` into private `mktemp -d` directories, mode 0700. The main run used `/tmp/p85_G2rechk.IdD4kl` and the probe rerun `/tmp/p85_G2rechk.IfOYUT`. Every command ran under `env -i PATH=/usr/bin:/bin HOME=$d/home TMPDIR=$d/tmp LC_ALL=C.UTF-8` with `python3 -I -B`. Each exit trap removed its directory and confirmed its absence. Hail: Linux 7.0.0-43-generic x86_64, Python 3.14.4, Git 2.53.0. `git hash-object` on Hail reproduced all seven blob IDs above.

| Command | Result |
| --- | --- |
| `replay.py dispatch.py`, ordinary and `-O` | 78 passed in each mode, both streams matched for all ten workflow choices |
| `replay.py original.py`, ordinary and `-O` | 78 passed in each mode, both streams matched for all ten |
| `replay.py prior.py` (`8d5b57da` publisher), ordinary and `-O` | 78 passed in each mode, both streams matched for all ten |
| `scripts/test_alphaxiv_publish.py -v` and `-O -v` | 78 ok each, no warnings |
| Legacy dry runs of the ten workflow papers on the archived real `papers/`, comparing original, dispatch, first-reviewed and reviewed publishers by stdout, stderr and exit code | 20/20 identical for the reviewed publisher, ordinary and `-O`, each with exit 0 and `nothing was sent`. The three baselines also agreed with one another |
| Probes Q1–Q7, ordinary and `-O` | 7 tests ok in each mode. The probes subclass `Phase85PublisherTests`, so `OPENER.open` fails if called and is asserted unused. Q7 records R1a as an observation, not an assertion |

The first probe run had two failures from probe construction, not from the publisher. Q3 used a combined `-sSf` flag, which the parser correctly rejects. Q2 JSON-escaped a random key containing `\`, which led to the R1a measurement. The rerun separated verbatim insertion (Q2) from serialization (Q7).

## Required before live submission

1. Fix R1a, preferably with JSON-escaped spellings as needles, and add the serialized-policy regression. Keep the 78 tests, then replay ordinary and `-O` on Hail with the ten legacy dry runs.
2. Obtain a fresh recheck of the exact new SHA by a different provider. N1 and N2 remain optional and cheap.
3. G1, G3 and G4 are unchanged by this review.
