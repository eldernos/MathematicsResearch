# Phase 84 · Release Engineering (`G4-eng`)

Engineering note for the successor-format upgrade and offline test suite of
[`scripts/alphaxiv_publish.py`](../../../scripts/alphaxiv_publish.py) and
[`scripts/test_alphaxiv_publish.py`](../../../scripts/test_alphaxiv_publish.py),
implementing `docs/phase84-release.md` §G4 without modifying `papers/`,
`.github/workflows/alphaxiv.yml`, `docs/`, or any manuscript files.

## 1. Scope and Compatibility

The upgraded publisher remains 100% backward compatible with all legacy numbered
manuscript directories (`papers/01-...` through `papers/10-...`), Roman numeral
manuscript identifiers (`I`–`X`), `manuscripts-vX.Y.Z` release tags, default
repository root (`ROOT`), default control ref (`refs/remotes/origin/main`), and
all 24 pre-existing unit tests.

Three capabilities are added to support the guarded local release snapshot flow
for the Phase 84 sequel:

1. **Successor permanent IDs and paper directories.**
   - `metadata.toml` `id` accepts either a Roman numeral (`[IVX]+`) or a
     validated lowercase hyphenated slug (`[a-z0-9]+(?:-[a-z0-9]+)*`, length
     `<= 120`), matching the permanent IDs already recorded in
     `papers/alphaxiv-records.toml` (for example `sequel-log2-rational-subsums`,
     `candidate-p-quadratic-binary-ones-short`, or `XI`). Non-string, empty,
     mixed-case, overlong, or path-like IDs are refused.
   - Manuscript directories must be direct, non-symlink children of
     `<root>/papers/` whose name matches `(?:\d\d-[a-z0-9.-]+|[a-z0-9][a-z0-9.-]*)`
     (length `<= 120`, no `..`, no trailing `.`). Any `.` or `..` path segment,
     symlink, nested path, or path outside `<root>/papers/` is refused.
2. **Isolated local release snapshot root (`--root`).**
   - Optional `--root <path>` selects a standalone repository or clean local
     release snapshot containing only the approved public subset
     (`papers/<dir>/metadata.toml`, `papers/<dir>/paper.pdf`,
     `papers/<dir>/submission/alphaxiv.toml`, `papers/manifest.toml`,
     `papers/SHA256SUMS`, `papers/alphaxiv-records.toml`), an approved release
     tag, and an explicit `--control-ref`.
   - When `--root` is given, any git invocation (`--publish` or `--control-ref`)
     verifies `<root>/.git` exists so git can never walk up into an enclosing
     repository.
   - `papers/manifest.toml` `release` and `--release` must match identically and
     satisfy `(?:manuscripts|preprint)-v\d+\.\d+\.\d+`.
3. **Unambiguous outcome handling and audit trail.**
   - `parse_outcome` only accepts top-level JSON objects (or a single fenced JSON
     object); non-dict JSON (such as lists or strings) and malformed text are
     wrapped as `{"raw": ...}`.
   - `build_result_record` writes an explicit boolean `published` field and only
     populates `url` with a verified `https://` `alphaxiv.org` URL carrying a
     non-root path.
   - `main` always writes `--result` (when requested) **before** running
     `validate_outcome`, so operators keep a complete audit trail even on
     refusal.
   - `validate_outcome` refuses missing/non-string `status`, unexpected
     statuses, or `status == "published"` without a verified `https://`
     `alphaxiv.org` URL. An `in_review` status is preserved with
     `published: false` and a clear stderr notice, never reported as published.

## 2. Security Invariants and Threat Model

| Invariant | Enforcement point | Failure mode prevented |
| --- | --- | --- |
| Release/state separation | `load_inputs`, `check_release` | Reading unreviewed local `owner_confirmed = true` instead of committed control-ref state |
| Strict boolean confirmation | `build_request` (`sub.get("owner_confirmed") is True`) | Truthy string `"true"` or integer `1` bypassing explicit owner confirmation |
| Release tag & clean tree binding | `check_release` (`manifest.toml`, `refs/tags/<release>^{commit} == HEAD`, clean tracked tree + no untracked files under `papers/`) | Publishing untagged drafts, wrong releases, modified files, or stray untracked files under `papers/` |
| Snapshot git boundary | `git(..., root=root)` checks `(root / ".git").exists()` | Accidental parent-repository git traversal when `--root` is not a git repo |
| Immutable PDF digest check | `check_pdf` against `papers/SHA256SUMS` at `refs/tags/<release>` (plus `%PDF-` magic, `<= 50 MB`, non-symlink) | Stale, swapped, truncated, or unapproved PDF upload |
| Path confinement | `resolve_paper_dir` | `..`/`.` traversal, symlinks, nested paths, or files outside `<root>/papers/` |
| Duplicate version prevention | `find_record`, `check_release` | Re-submitting an already recorded `(id, version)` or shadowing records via duplicate `[[record]]` blocks |
| Credential confinement | `trusted_host`, `post_json`, `upload` | Sending `ALPHAXIV_API_KEY` to non-HTTPS, non-443, userinfo, IDN-homoglyph, or third-party upload hosts |
| Redirect refusal | `OPENER` with `_NoRedirect` on both MCP and upload requests | `urllib` default redirect handler forwarding `Authorization` or payloads across hosts (301/302/303/307/308) |
| No shell execution | `parse_upload_command` (`shlex.split`, HTTPS-only, no userinfo, header/form allowlists) | Command injection or header smuggling from server-supplied `curl` text |
| Unambiguous status reporting | `parse_outcome`, `build_result_record`, `validate_outcome` | Treating timeouts, malformed text, untrusted URLs, or `in_review` responses as `published` |

## 3. CLI Interface and Examples

### Offline dry-run on the main repository (legacy layout)

```sh
python3 -B scripts/alphaxiv_publish.py papers/06-multiplicative-lambert
```

### Offline dry-run on a clean local release snapshot (successor layout)

```sh
python3 -B scripts/alphaxiv_publish.py \
    --root /path/to/local-release-snapshot \
    papers/sequel-log2-rational-subsums
```

### Guarded submission on an approved local release snapshot

Run only after all G1–G3 review, metadata, and rights checks pass, with
`HEAD` detached at `refs/tags/preprint-v1.0.0`, a clean working tree,
`owner_confirmed = true` committed on the explicit `--control-ref`, and
`ALPHAXIV_API_KEY` scoped solely to the publishing process:

```sh
python3 -B scripts/alphaxiv_publish.py \
    --root /path/to/local-release-snapshot \
    papers/sequel-log2-rational-subsums \
    --publish \
    --release preprint-v1.0.0 \
    --control-ref refs/heads/control \
    --result /path/to/private/alphaxiv-result.json
```

## 4. Offline Verification Suite

`scripts/test_alphaxiv_publish.py` executes completely offline (temporary git
repositories and mocked HTTPS openers, zero live HTTP requests) and covers all
24 legacy tests plus all 7 Phase 84 §G4 categories:

1. Successor format (`[IVX]+` and slug IDs, directory validation, `--root` dry-run and mocked publish, non-git root refusal).
2. Stale / mismatched PDF hashes, non-PDF magic bytes, and missing PDFs.
3. Unconfirmed disclosure (`false`, `"true"`, `1`, omitted).
4. Wrong/missing/malformed `--release`, missing tag, moved `HEAD`, dirty tracked tree, untracked file under `papers/`, missing control ref.
5. Duplicate version refusal, revision upgrade to `new_version_of`, and duplicate `[[record]]` rejection.
6. Full `OpenerDirector` + `_NoRedirect` redirect rejection (301/302/303/307/308) on both MCP and upload endpoints, plus upload URL userinfo/port/malformed-reply guards.
7. Ambiguous response handling (missing status, non-dict JSON, malformed text, unexpected status, `published` with missing/HTTP/root/untrusted URL) with `--result` audit writing and refusal, plus accurate `in_review` preservation with `published: false`.
