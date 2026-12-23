# Phase 84 · Release Engineering (`G4-eng`)

Engineering note for the hardened successor-format upgrade and offline test suite of
[`scripts/alphaxiv_publish.py`](../../../scripts/alphaxiv_publish.py) and
[`scripts/test_alphaxiv_publish.py`](../../../scripts/test_alphaxiv_publish.py),
implementing `docs/phase84-release.md` §G4 and resolving every security finding and
test gap documented in [`reviews/phase84/G4-eng-review.md`](../../../reviews/phase84/G4-eng-review.md)
without modifying `papers/`, `.github/workflows/alphaxiv.yml`, `docs/`, or any manuscript files.

Cross-model review is not independent human peer review.

## 1. Scope and Compatibility

The publisher remains 100% backward compatible with all legacy numbered manuscript
directories (`papers/01-...` through `papers/10-...`), Roman numeral manuscript
identifiers (`I`–`X`), `manuscripts-vX.Y.Z` release tags, default repository root
(`ROOT`), default control ref (`refs/remotes/origin/main`), byte-identical legacy
dry-run stdout/stderr across all ten workflow papers in `.github/workflows/alphaxiv.yml`,
and all 24 pre-existing unit tests.

Key capabilities supporting the guarded local release snapshot flow for the Phase 84 sequel:

1. **Canonical ASCII identifiers, directory confinement, and link/file-type guards.**
   - `metadata.toml`, `papers/manifest.toml`, and `papers/alphaxiv-records.toml` enforce
     one canonical ASCII-only schema: permanent `id` matches `(?:[IVX]+|[a-z0-9]+(?:-[a-z0-9]+)*)`
     (`<= 120` chars, no padding whitespace), `version` matches
     `[0-9]+(?:\.[0-9]+){1,2}(?:-[a-z0-9]+(?:\.[a-z0-9]+)*)?` (`<= 64` chars), and
     release tags match `(?:manuscripts|preprint)-v[0-9]+\.[0-9]+\.[0-9]+` (ASCII digits only).
   - `canonical_root` resolves the selected root once. Every working-tree directory and file
     read (`papers/`, `papers/<dir>/`, `metadata.toml`, `submission/`, `submission/alphaxiv.toml`,
     `paper.pdf`, `papers/manifest.toml`, `papers/SHA256SUMS`, `papers/alphaxiv-records.toml`)
     walks component-by-component inside the canonical root, rejects POSIX/Windows symlinks,
     Windows junctions and reparse points (`FILE_ATTRIBUTE_REPARSE_POINT` / `is_junction`),
     rejects drive-relative, UNC, drive-less rooted, and NTFS alternate-data-stream paths,
     and checks `stat.S_ISREG` before opening (refusing FIFOs, devices, sockets, and directories)
     with `O_NOFOLLOW` and `fstat` inode/device verification.
2. **Verified Git identity, single-commit pinning, and TOCTOU-free PDF binding.**
   - Every Git subprocess runs with a sanitized environment: `ALPHAXIV_API_KEY` and all `GIT_*`
     override variables (`GIT_DIR`, `GIT_WORK_TREE`, `GIT_OBJECT_DIRECTORY`, `GIT_INDEX_FILE`,
     `GIT_CONFIG_*`, etc.) are stripped, with `GIT_NO_REPLACE_OBJECTS=1`,
     `GIT_TERMINAL_PROMPT=0`, and `GIT_DISCOVERY_ACROSS_FILESYSTEM=0`.
   - `verify_git_repo` verifies `<root>/.git` is not a link/reparse point, confirms
     `rev-parse --show-toplevel` equals the canonical root, checks `--is-inside-work-tree=true`
     and `--is-bare-repository=false`, rejects `core.worktree` overrides, and verifies
     bidirectional worktree `gitdir` backlinks for `.git` files (blocking forged `.git` pointers).
   - `--control-ref` is validated strictly as an explicit full ref under `refs/heads/`,
     `refs/remotes/`, or `refs/tags/` (rejecting option injection, short names, and revision
     syntax) before reaching Git.
   - For `--publish`, both `release_commit` (`refs/tags/<release>^{commit}`) and `control_commit`
     (`<control-ref>^{commit}`) are resolved and pinned **once**. `HEAD` must equal
     `release_commit`, the tracked tree must be clean, and `papers/` must have no untracked
     or ignored files (`--untracked-files=all --ignored=matching`).
   - All release inputs (`papers/manifest.toml`, `papers/<dir>/metadata.toml`,
     `papers/SHA256SUMS`, and `papers/<dir>/paper.pdf`) are read directly from regular Git blobs
     (`mode 100644`/`100755`, refusing `120000` git symlinks) at `release_commit` and verified
     byte-for-byte against the clean working tree. `papers/manifest.toml` must declare exactly
     one non-archived `[[paper]]` entry matching `(dir, id, version)`.
   - `verify_pdf_bytes` holds the exact verified immutable PDF bytes in memory and passes them
     directly to `upload(..., pdf_bytes=...)`, so `upload` never reopens `paper.pdf` from disk.
3. **End-to-end credential confinement and sanitized private receipts.**
   - Upload targets are restricted to HTTPS default-port (443) URLs on `alphaxiv.org`
     (`*.alphaxiv.org`) or `storage.googleapis.com` (no IP literals, no non-443 ports, no
     userinfo, no IDN homoglyphs). Bearer credentials are added **only** to `alphaxiv.org` hosts.
   - `parse_upload_command` enforces `POST`, allows only narrow upload headers
     (`x-upload-*`, `x-goog-*`, `x-alphaxiv-*`; dropping `Authorization` and arbitrary headers)
     and standard multipart upload form fields, and rejects unknown curl flags.
   - Before any upload socket opens, `upload` inspects the outbound URL, headers, and form
     fields for reflected credentials (raw, URL-encoded, base64, urlsafe-base64, and hex) and
     refuses credential-bearing requests.
   - Redirects (`301`, `302`, `303`, `307`, `308`) are refused on both MCP and upload endpoints
     with origin-only sanitized URL logging. HTTP error bodies, JSON-RPC error payloads, raw
     upload replies, and raw `publish_paper` outputs are never echoed into exceptions, stdout,
     stderr, or `--result`.
   - `--result` and pending receipts are validated against symlinks/reparse points before any
     live call and opened privately (`0o600` on POSIX, `O_NOFOLLOW`, `fstat` regular-file check).
4. **Correlated JSON-RPC, strict outcome classification, serialization, and pending receipts.**
   - JSON decoding (`post_json`, `upload`, `parse_outcome`) rejects duplicate JSON keys via
     `object_pairs_hook`. Direct JSON-RPC replies must match the request `id` and contain
     exactly one of `result` or `error`; SSE streams must contain valid JSON events and
     **exactly one** matching terminal response.
   - `parse_outcome` accepts only a top-level JSON object or one unambiguous ```` ```json ````
     fenced object with no competing fences or outside braces/brackets (rejecting embedded
     free-text JSON and duplicate keys).
   - `valid_public_url` handles URL syntax errors without raising, rejects query/fragment,
     backslashes, and percent-encoded traversal, and requires a meaningful non-root path after
     POSIX normalization. URL shape validation checks syntax and host confinement only and does
     not establish live public availability on alphaXiv.
   - A single `classify_outcome` decision populates both the sanitized audit receipt and the
     process exit status. Transport or tool errors after `publish_paper` starts persist a
     sanitized `outcome: "unknown"` receipt before raising `Refusal`.
   - `find_record` / `load_records_ledger` fail closed on missing or malformed
     `papers/alphaxiv-records.toml` (distinguishing an explicit empty file from absent data)
     and validate disclosure stage values before set operations so unhashable TOML yields
     `Refusal` rather than `TypeError`.
   - Live `--publish` attempts acquire an exclusive non-blocking lock
     (`<git_common_dir>/alphaxiv-publish/publish.lock`) and write/retain a sanitized pending
     receipt (`pending-<hash>.json`) before calling `publish_paper`, blocking concurrent or
     blind duplicate retries until the operator reconciles the submission with the account.

## 2. Hardened Security Invariants and Threat Model

| Invariant | Enforcement point | Failure mode prevented |
| --- | --- | --- |
| Canonical root & link confinement | `canonical_root`, `resolve_paper_dir`, `_walk_contained`, `_read_safe_file_bytes` | Linked `papers/` or input files, Windows junctions/reparse points, drive-relative/UNC/ADS paths, FIFOs/special files |
| Sanitized Git identity | `_sanitized_git_env`, `verify_git_repo` | `GIT_DIR`/`GIT_WORK_TREE`/`core.worktree` hijacks, forged `.git` pointers, `ALPHAXIV_API_KEY` leakage into child processes |
| Validated control ref & single pinning | `valid_control_ref`, `resolve_commit_ref`, `read_pinned_blob` | Git option/revspec injection, split-commit reads between disclosure and records, `120000` git symlink blobs |
| Release, manifest & clean-tree binding | `main`, `check_release`, `validate_manifest_entry` | Wrong/Unicode-digit tags, missing/mismatched/archived manifest `(dir, id, version)`, ignored or untracked files under `papers/` |
| TOCTOU-free PDF upload | `verify_pdf_bytes` -> `upload(..., pdf_bytes=...)` | Swapping `paper.pdf` on disk between SHA-256 verification and multipart upload |
| Credential confinement & redaction | `trusted_host`, `allowed_upload_url`, `_contains_credential`, `_sanitize_url_for_log`, `_serialize_sanitized_json`, `write_private_text` | Third-party upload exfiltration, reflected credentials in URLs/headers/fields, secret leakage in diagnostics/stdout/`--result`, symlink overwrite of `--result` |
| Redirect refusal | `OPENER` with `_NoRedirect` (301/302/303/307/308) | Cross-host forwarding of Bearer credentials or PDF payloads on MCP or upload endpoints |
| Strict JSON-RPC & outcome classification | `_strict_json_loads`, `post_json`, `parse_outcome`, `classify_outcome` | Duplicate JSON keys, mismatched request IDs, competing SSE/fenced replies, embedded free-text JSON, normalized root URLs, unrecorded transport failures |
| Fail-closed canonical ledger & serialization | `parse_and_validate_records_ledger`, `build_request`, `publish_lock`, `pending_receipt_path` | Absent/corrupt ledger treated as empty, unhashable TOML `TypeError`, concurrent live attempts, blind retry after `in_review`/ambiguous/unknown outcomes |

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
`HEAD` detached at `refs/tags/preprint-v1.0.0`, a clean working tree (no untracked
or ignored files under `papers/`), `[[paper]]` declared in `papers/manifest.toml`,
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

`scripts/test_alphaxiv_publish.py` executes completely offline (isolated temporary Git
repositories and mocked HTTPS openers, zero live HTTP requests, zero real credentials)
under both `python3 -I -B` and `python3 -I -B -O`. It preserves all 24 original tests
and exercises all 7 Phase 84 §G4 categories plus every Wave 2 review finding:

1. **Finding 1 (Path & file-type containment)**: drive-relative, UNC, drive-less rooted, other-drive, and ADS paths; linked `papers/` and every individual input file; native Windows junctions and reparse-point attributes; non-regular files (directories and POSIX FIFOs) refused prior to open.
2. **Finding 2 (Git identity & byte binding)**: `GIT_*` environment override neutralization; forged `.git` file and `core.worktree` refusal; invalid `--control-ref` refusal before Git; ignored files under `papers/`; manifest `(dir, id, version)` and `archived` checks; `120000` git symlink blob refusal; single-pin control commit race test; TOCTOU disk tamper test verifying exact verified PDF bytes are uploaded.
3. **Finding 3 (Credential safety & private receipts)**: `ALPHAXIV_API_KEY` stripped from Git subprocesses; upload host/method/flag/header/form allowlists; reflected credential detection (raw, URL-encoded, base64, hex) across upload URLs/headers/fields; full `301/302/303/307/308` redirect refusal on MCP and upload hosts; zero credential leakage in redirect errors, HTTP error bodies, JSON-RPC errors, stdout, stderr, and `--result`; `0o600` private permissions and symlink refusal on `--result`.
4. **Finding 4 (JSON-RPC & outcome hardening)**: duplicate JSON key rejection in `post_json`, `upload`, and `parse_outcome`; direct JSON-RPC request ID and result/error exclusivity checks; competing SSE reply and malformed SSE event refusal; competing fences and embedded free-text JSON refusal; URL `urlsplit` error handling and normalized root-path rejection; sanitized `outcome: "unknown"` receipt persistence on `publish_paper` transport/tool failure.
5. **Finding 5 (Canonical records, stage types & concurrency)**: ASCII-only release tags/versions/IDs (rejecting Unicode digits and padded whitespace); fail-closed missing or malformed `papers/alphaxiv-records.toml`; unhashable TOML stage values yielding `Refusal`; exclusive `publish_lock` concurrency rejection; retained pending receipt blocking blind resubmission until operator reconciliation.
