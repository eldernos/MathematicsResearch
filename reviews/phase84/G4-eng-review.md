# Phase 84 Wave 2 · G4-eng security and correctness review

**Verdict: REVISE.** G4 should remain closed to live submission until the
snapshot, credential and outcome controls below are corrected and replayed.

**Cross-model review is not independent human peer review.**

Reviewed commit: `13f299f1c130b7f6fe34581fdc7c6b3696c76ccb`.
Reviewed tree: `a3dde845a66f7aa6c224757d60237b427c074927`.
The worktree was clean before the review. I read every hunk in the publisher
and its tests in `0038506b..a319f331`. Both files are identical at the package
tip `a319f33169ffbebc41770925b546b50be87d7aaf` and the reviewed commit.
I checked their inputs against the [engineering note](../../notes/phase84/ReleaseEng/README.md),
[G4 release instructions](../../docs/phase84-release.md#g4--use-the-existing-api-controls),
[manifest](../../papers/manifest.toml), [checksums](../../papers/SHA256SUMS),
[records](../../papers/alphaxiv-records.toml) and [manual workflow](../../.github/workflows/alphaxiv.yml).

## Findings and required fixes

1. **High · Snapshot reads can leave the selected root.**
   The directory guard compares against the resolved target of `root/papers`.
   It only checks the last manuscript directory entry for a symlink. The
   working-tree reader follows links on individual inputs and their parents.
   Consequently a linked `papers/` tree or outside-target links in
   `metadata.toml`, `submission/`, the manifest, the checksums or the records
   are outside the demonstrated boundary. A relative-path calculation can
   also raise an uncaught exception. The raw paper argument rejects dot
   segments in both separator styles and a normal absolute path on another
   drive fails the resolved-parent check. Drive-relative paths, UNC paths and
   Windows junctions have no native test coverage. Define the canonical root
   once, enforce containment and the link policy on every component of every
   input path, and refuse unsafe file types before reading. Exercise that
   policy on POSIX and native Windows. [Publisher](../../scripts/alphaxiv_publish.py#L100-L115)
   · [Directory and input handling](../../scripts/alphaxiv_publish.py#L160-L206)

2. **High · Git identity and release bytes are insufficiently bound.**
   A marker at `root/.git` does not prove the effective Git worktree or
   repository location. Git inherits repository overrides, and the user
   control-ref argument reaches Git before explicit ref validation. The
   program resolves or reads that ref several times, so disclosure and records
   can come from different commits. The working-tree manifest contributes
   only its release string. The publisher does not check a manifest
   `(dir, id, version)` entry, and worktree status does not prove that every
   consumed path is a tracked regular blob with the approved bytes. In
   particular it omits ignored files and the upload reopens the PDF after
   hashing it. The literal-boolean confirmation and exact checksum-line
   comparison are sound on their intended inputs. Verify the Git top level
   and permitted repository metadata, sanitize the Git environment, validate
   the control ref as a ref, and pin the release and control commits once.
   Validate the selected artifact identity against the approved manifest,
   read release and control inputs from their pinned blobs, and upload the
   very bytes that passed the checksum and size checks.
   [Git and file reads](../../scripts/alphaxiv_publish.py#L94-L115)
   · [Release and PDF checks](../../scripts/alphaxiv_publish.py#L280-L314)
   · [Upload](../../scripts/alphaxiv_publish.py#L421-L434)

3. **High · Credential safety applies to direct header construction only.**
   Both HTTP paths use the shared redirect-refusing opener. The client does
   not add its bearer header to a third-party upload, and the server's
   `Authorization` instruction is discarded. The upload command goes through
   `shlex.split` and Python request construction, with no shell or curl
   invocation. However, the authenticated server's upload instructions can
   carry arbitrary text in the outbound URL, allowed headers and form fields,
   and the client forwards those values to any accepted third-party HTTPS
   origin. A reflected credential can therefore leave in those fields without
   appearing in an authorization header. The client also emits server-supplied
   URLs, redirect locations, HTTP bodies, tool errors and the raw outcome in
   stdout, diagnostics and `--result`. The unchanged workflow would copy a
   successful result into its step summary if it ran this publisher. Git
   subprocesses inherit the key even though the Python environment lookup comes
   later. Restrict upload targets and forwarded fields to the approved
   protocol, refuse credential-bearing outbound data, remove the key from
   child environments, and emit only sanitized diagnostics and result fields.
   Open result receipts privately and guard against following an existing
   link. Test with a dummy value and intercepted requests and outputs.
   [Git subprocess](../../scripts/alphaxiv_publish.py#L100-L107)
   · [Redirect handler](../../scripts/alphaxiv_publish.py#L80-L91)
   · [Transport and upload](../../scripts/alphaxiv_publish.py#L317-L442)
   · [Result handling](../../scripts/alphaxiv_publish.py#L564-L577)
   · [Workflow summary](../../.github/workflows/alphaxiv.yml#L85-L88)

4. **High · Ambiguous or malformed replies can defeat the outcome receipt.**
   Ordinary missing, non-string and unexpected statuses are refused after
   saving a receipt, and exact `in_review` produces `published: false`.
   Duplicate JSON members are silently collapsed by the decoder before
   validation. The fenced parser discards malformed or non-object competing
   blocks, and the free-text parser can accept an object embedded in an
   otherwise malformed response. Direct JSON-RPC replies do not check the
   request ID, and the SSE path chooses the last matching terminal response.
   Some URL syntax errors raise during `urlsplit` before receipt construction,
   and the path predicate only checks a literal slash and empty path. Tool or
   transport errors after the submission call starts can also exit before any
   receipt is saved. Require one well-formed, correlated terminal reply, reject
   duplicate keys and ambiguous wrappers, and handle URL parse errors as
   invalid URLs. Require a meaningful non-root path after URL normalization.
   Use one validated classification to populate the receipt and determine
   the exit status. Record a sanitized unknown outcome when the call may
   have reached the platform but no valid response is available. A URL shape
   check alone does not establish public availability.
   [URL validation](../../scripts/alphaxiv_publish.py#L129-L157)
   · [JSON-RPC handling](../../scripts/alphaxiv_publish.py#L317-L370)
   · [Outcome handling](../../scripts/alphaxiv_publish.py#L445-L515)
   · [Receipt ordering](../../scripts/alphaxiv_publish.py#L564-L577)

5. **Medium · Identity and duplicate checks depend on canonical, current
   records.** The full-match ID alternatives enforce the stated shapes after
   trimming metadata, and the two release families are full-matched and
   compared literally to the manifest. The tag regex uses Unicode decimal
   digits, while the workflow uses ASCII digits. Record lookup does not
   enforce the same canonical rules as metadata. Missing or failed record
   reads become an empty ledger, and malformed `versions` entries may cause
   an exception or an incomplete duplicate check. With a current,
   well-formed ledger, an exact matching pair is refused, duplicate record
   tables for the requested ID are refused, and a prior edition selects
   `new_version_of`. Pending, ambiguous or concurrent attempts are not
   covered by the Git ledger until they have been reconciled. Enforce one
   canonical schema for approved release tags, IDs and versions across all
   inputs. Fail closed on unreadable or malformed submission state and
   distinguish an explicit empty ledger from absent data. Serialize authorized
   live attempts and retain a pending receipt until the operator reconciles it
   with the account. Validate disclosure stage values before set conversion
   so malformed TOML yields a refusal instead of a type error.
   [Patterns and metadata](../../scripts/alphaxiv_publish.py#L69-L73)
   · [Record lookup and stage validation](../../scripts/alphaxiv_publish.py#L188-L231)
   · [Duplicate guard](../../scripts/alphaxiv_publish.py#L296-L314)

## Compatibility and required offline coverage

All 24 original test methods and assertions were preserved. On the reviewed
paper fixtures, all ten workflow choices produced byte-identical legacy
dry-run stdout and stderr against the original publisher. The workflow's
numbered arguments, tag pattern and default control ref still fit the
interface. Its checkout selects the publisher from the dispatched release
tag, so the existing `manuscripts-v2.0.0` and `manuscripts-v2.1.0` tags still
carry the original publisher. If a future legacy tag carries this change,
publish behavior differs intentionally. A published response requires a
valid URL, the result includes `published`, and unexpected outcomes fail the
job before the workflow writes its summary. The legacy workflow does not
select the preprint path. This review did not run GitHub Actions or exercise
the live API. [Manual workflow](../../.github/workflows/alphaxiv.yml)

| G4 category | What the tests establish |
| --- | --- |
| Successor format | Both ID forms and both tag families run against temporary Git snapshots. The CLI dry run guards against opening the network, and the guarded publish case checks the submitted argument shape and receipt with the network functions replaced. A real final-directory symlink is tried when supported. Input-file links, Git identity, Windows path forms and junctions are gaps. |
| Stale hashes | Changed PDF bytes fail against the real tag and the working-tree checksum. Missing and non-PDF files are refused. The tests do not bind uploaded bytes to the successful check. |
| Unconfirmed disclosure | Real control commits cover false, string, integer and missing confirmation. The positive successor case confirms that control state overrides the tag's unconfirmed state. |
| Wrong release | Real refs and status cover missing, malformed and wrong release names, missing tag, moved HEAD, tracked and untracked dirt, and an absent control ref. Git environment overrides, ignored inputs and manifest identity are gaps. |
| Duplicate version | Real control-ref records exercise refusal, selection of `new_version_of` and multiple matching records. Malformed or unavailable ledgers and pending submissions are gaps. |
| Redirect rejection | A fake HTTPS handler supplies responses to the real opener and redirect handler. MCP covers 301, 302, 303, 307 and 308. The upload matrix covers trusted and third-party hosts for 301, 302, 307 and 308. Add 303 directly to the upload matrix and verify credential redaction independently of redirect refusal. |
| Ambiguous response | The actual CLI parses supplied tool replies, persists refusal receipts and preserves `in_review`. The tests cover common bad statuses and URLs. They do not cover duplicate JSON members, parser exceptions, competing replies or receipt handling when the publish call fails. |

The seven categories exercise production guards. The network doubles provide
inputs or capture calls, while the Git fixtures exercise actual commits and
tags. The results establish the tested branches and leave the gaps above open.
[Offline tests](../../scripts/test_alphaxiv_publish.py#L400-L863)

## Independent Hail receipt

Connected with `ssh -o BatchMode=yes hail`. The reviewed publisher, tests and
paper fixtures came from a Git archive of the reviewed commit. The two
original scripts came from `0038506b` and were replayed with the same paper
fixtures. Hail used Python 3.14.4 and Git 2.53.0 in a clean environment with
isolated test temporary paths. The private
`mktemp -d /tmp/p84_G4rev.XXXXXX` directory was
`/tmp/p84_G4rev.uu93ep`. The exit trap removed it and verified its absence.
The SSH command exited 0.

| Command | Result |
| --- | --- |
| `python3 -I -B scripts/test_alphaxiv_publish.py` | 39 passed in 1.616 s |
| `python3 -I -B -O scripts/test_alphaxiv_publish.py` | 39 passed in 1.607 s |
| `python3 -I -B baseline/scripts/test_alphaxiv_publish.py` | 24 passed in 0.031 s |
| `python3 -I -B -O baseline/scripts/test_alphaxiv_publish.py` | 24 passed in 0.032 s |
| Original and reviewed CLI, ten workflow choices, `cmp` of both output streams | 10 matched |

Hail SHA-256 for `scripts/alphaxiv_publish.py`
`700e2ff3bbcdf43cb6f7d843a1c39772815934a0115e7d067bb9022691f6ec26`.

Hail SHA-256 for `scripts/test_alphaxiv_publish.py`
`5bbc17c028439074f6066a89a696566df65b83495378f134ec67b764169fdbce`.

No live HTTP, publication, credentials, or external messages were involved.
