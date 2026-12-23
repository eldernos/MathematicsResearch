#!/usr/bin/env python3
"""Prepare, and on explicit request publish, one manuscript on alphaXiv's AI Track.

    python3 -B scripts/alphaxiv_publish.py papers/06-multiplicative-lambert                 # dry run
    python3 -B scripts/alphaxiv_publish.py --root /path/to/snapshot \\
        papers/sequel-log2-rational-subsums                                                # snapshot dry run
    python3 -B scripts/alphaxiv_publish.py --root /path/to/snapshot \\
        papers/sequel-log2-rational-subsums --publish --release preprint-v1.0.0 \\
        --control-ref refs/heads/control --result /path/to/result.json                     # needs ALPHAXIV_API_KEY

Two kinds of input are kept apart:

* **Release content** (the PDF, its checksum, the release manifest, and the manuscript metadata: title,
  abstract, authors) comes from the checked-out tree for dry runs, and strictly from the pinned approved
  release commit blobs (verified byte-for-byte against the clean working tree) for publication. The release
  tag must match `manuscripts-vX.Y.Z` or `preprint-vX.Y.Z` (ASCII digits), match `papers/manifest.toml`,
  and declare the selected `(dir, id, version)` artifact in `[[paper]]`.
* **Submission state** (the owner's confirmation and AI disclosure in submission/alphaxiv.toml, and the alphaXiv
  records in papers/alphaxiv-records.toml) is mutable after a release. For publication it is read from a single
  pinned commit resolved once from the validated control ref (default `refs/remotes/origin/main`). Missing or
  malformed ledger files fail closed.

Dry run (the default) never contacts alphaXiv. It prints the exact `publish_paper` arguments, including disclosure
metadata that is not yet confirmed (with a warning). It works on any branch or clean local snapshot, and no tag
is needed.

Publishing is refused unless:
- the live host is Linux with descriptor-relative, no-follow file operations;
- the repository root is verified as a real Git worktree with sanitized Git subprocess environments;
- the owner has confirmed the disclosure (literal boolean `true` on the pinned control commit);
- `--release` names the approved release in pinned `papers/manifest.toml` and matches its `[[paper]]` entry;
- HEAD is exactly the commit tagged by `--release`, the tracked tree is clean, and `papers/` has no untracked
  or ignored files;
- the pinned PDF blob and working-tree PDF match `papers/SHA256SUMS` at the pinned release commit, and those
  exact verified in-memory bytes are uploaded without reopening disk;
- that canonical `(id, version)` is not already recorded in pinned `papers/alphaxiv-records.toml`; and
- no concurrent publish lock or unreconciled pending receipt exists for that `(id, version)`.

alphaXiv documents an MCP server at https://api.alphaxiv.org/mcp/v1 (Streamable HTTP, JSON-RPC, stateless). It
accepts a personal API key as a Bearer token. `get_upload_instructions` returns an upload command answering with
a `pdfId`; `publish_paper` then submits. Credentials are sent only to https hosts under alphaxiv.org on port 443,
stripped from all child environments, blocked from reflected outbound upload fields, and excluded from all
diagnostics, stdout, and `--result` receipts (which are opened privately without following links). Redirects are
refused on both MCP and upload requests, upload hosts/headers/form fields are narrowly allowlisted, server-supplied
commands are parsed and never executed, and requests carry an explicit User-Agent. Ambiguous, malformed, duplicate-
key, or transport-failed publication outcomes still write a sanitized receipt (retaining pending state for operator
reconciliation) and exit via `Refusal`; an `in_review` response is preserved as `published: false`. A URL shape
check verifies domain and normalized non-root path syntax only and does not prove live public availability.
"""
from __future__ import annotations

import argparse
import base64
import contextlib
import hashlib
import json
import os
import posixpath
import re
import shlex
import stat
import subprocess
import sys
import tomllib
import urllib.error
import urllib.parse
import urllib.request
import uuid
from contextvars import ContextVar
from dataclasses import dataclass
from pathlib import Path
from typing import Iterator

if sys.platform == "linux":
    import fcntl

ROOT = Path(__file__).resolve().parents[1]
ENDPOINT = "https://api.alphaxiv.org/mcp/v1"
TRUSTED_SUFFIX = "alphaxiv.org"
ALLOWED_UPLOAD_EXTERNAL_HOSTS = frozenset({"storage.googleapis.com"})
USER_AGENT = "MathematicsResearch-alphaxiv-publish/1.4 (+https://github.com/eldernos/MathematicsResearch)"
PROTOCOL = "2025-06-18"
STAGES = ("idea", "literature", "experiments", "analysis", "writing")
RATINGS = frozenset({"ai", "mixed", "human"})
RECORDS_PATH = "papers/alphaxiv-records.toml"
DEFAULT_CONTROL_REF = "refs/remotes/origin/main"
MAX_TEXT_BYTES = 2 * 1024 * 1024
MAX_PDF_BYTES = 50 * 1024 * 1024
MAX_RESPONSE_BYTES = 4 * 1024 * 1024
UNKNOWN_MESSAGE = "unknown platform outcome, do not retry until the account and pending receipt are reconciled"

# Narrow allowlists for upload instructions. Authorization is never taken from server instructions.
FORWARDED_HEADER = re.compile(r"(?:x-upload-[a-z0-9-]+|x-goog-[a-z0-9-]+|x-alphaxiv-[a-z0-9-]+)", re.I | re.ASCII)
ALLOWED_FORM_FIELD = re.compile(
    r"(?:key|policy|signature|acl|content-type|cache-control|content-disposition|"
    r"success_action_status|googleaccessid|x-goog-[a-z0-9_-]+|x-amz-[a-z0-9_-]+|bucket|upload_id)",
    re.I | re.ASCII,
)
ALLOWED_FILE_FIELD = re.compile(r"(?:file|pdf)", re.ASCII)
BENIGN_CURL_FLAGS = frozenset({"-s", "--silent", "-S", "--show-error", "-f", "--fail"})

# Canonical ASCII-only identifiers and refs.
LABEL = re.compile(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", re.ASCII)
MANUSCRIPT_ID = re.compile(r"(?:[IVX]+|[a-z0-9]+(?:-[a-z0-9]+)*)", re.ASCII)
PAPER_DIR_NAME = re.compile(r"(?:[0-9]{2}-[a-z0-9.-]+|[a-z0-9][a-z0-9.-]*)", re.ASCII)
RELEASE_TAG = re.compile(r"(?:manuscripts|preprint)-v[0-9]+\.[0-9]+\.[0-9]+", re.ASCII)
VERSION_RE = re.compile(r"[0-9]+(?:\.[0-9]+){1,2}(?:-[a-z0-9]+(?:\.[a-z0-9]+)*)?", re.ASCII)
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*", re.ASCII)
COMMIT_OID = re.compile(r"(?:[0-9a-f]{40}|[0-9a-f]{64})", re.ASCII)
REF_COMPONENT = re.compile(r"[A-Za-z0-9._-]+", re.ASCII)
SAFE_SUBMISSION_ID = re.compile(r"[A-Za-z0-9._-]{1,64}", re.ASCII)
SAFE_FILENAME = re.compile(r"[A-Za-z0-9._-]{1,120}", re.ASCII)
IPV4_RE = re.compile(r"[0-9]+(?:\.[0-9]+){3}", re.ASCII)

FILE_ATTRIBUTE_REPARSE_POINT = getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x0400)


class Refusal(SystemExit):
    pass


class _StorageRefusal(Refusal):
    """A mandatory receipt operation failed, independently of any earlier fault."""


class _PublicRefusal(Refusal):
    """Fixed owner-facing message, safe to emit from the CLI."""


@dataclass(frozen=True)
class OutcomeClassification:
    kind: str  # "published" | "in_review" | "rejected" | "ambiguous" | "unknown"
    status: str | None  # "published" | "in_review" | None (allowlisted only)
    published: bool
    url: str | None
    accepted: bool
    valid_json_object: bool
    submission_id: str | None
    response_sha256: str | None
    error_code: str | None
    refusal_message: str | None


def _credential_spellings(key: str) -> set[str]:
    """Include JSON policy writers with optional solidus and HTML escaping."""
    quoted = json.dumps(key, ensure_ascii=False)[1:-1]
    forms = {key, quoted}
    for fmt in ("04x", "04X"):
        escapes = {ord(c): "\\u" + format(ord(c), fmt) for c in "<>&"}
        forms.add(quoted.translate(escapes))
        forms.add(quoted.translate({**escapes, ord("'"): r"\u0027"}))
    return forms | {value.replace("/", r"\/") for value in forms}


def _base64_fragments(raw: bytes) -> set[str]:
    # Each Base64 character consumes six bits. Match only characters wholly
    # inside the key, since both neighbouring bytes may belong to a wrapper.
    fragments = set()
    for offset in range(3):
        padded = bytes(offset) + raw
        start = (8 * offset + 5) // 6
        stop = 8 * len(padded) // 6
        for encode in (base64.b64encode, base64.urlsafe_b64encode):
            fragment = encode(padded)[start:stop]
            if fragment:
                fragments.add(fragment.decode("ascii").lower())
    return fragments


def _json_string_view(value: str) -> str:
    """Decode JSON escapes within a field, including fragments of a document."""
    return re.sub(r'\\(u[0-9a-fA-F]{4}|["\\/])',
                  lambda m: chr(int(m[1][1:], 16)) if m[1].startswith("u") else m[1], value)


def _policy_contains_key(text: str, folded_key: str) -> bool:
    # A field name or URL prefix can adjoin the encoded document. Try each
    # quartet alignment. Ignore a lone final sextet with no complete byte.
    for match in re.finditer(r"[a-zA-Z0-9+/_-]{11,}", text):
        run = match[0]
        for shift in range(4):
            encoded = run[shift:]
            if len(encoded) % 4 == 1:
                encoded = encoded[:-1]
            view = base64.b64decode(encoded + "=" * (-len(encoded) % 4),
                                    altchars=b"-_", validate=True).decode("latin1")
            if folded_key in view.lower() or folded_key in _json_string_view(view).lower():
                return True
    return False


def _contains_credential(text: str, key: str) -> bool:
    """Check whole-key reflections, including mixed-case and layered percent escapes."""
    if not key or not text:
        return False
    needles = set()
    for value in _credential_spellings(key):
        raw = value.encode("utf-8")
        needles.update((value.lower(), raw.hex()))
        needles.update(_base64_fragments(raw))
    # JSON and shell quoting have already been decoded at their respective boundaries.
    # Check before each pass too, as the key itself may contain literal escapes.
    for _ in range(5):
        folded = text.lower()
        if any(needle in folded for needle in needles):
            return True
        if key.lower() in _json_string_view(text).lower() or _policy_contains_key(text, key.lower()):
            return True
        decoded = urllib.parse.unquote(text)
        decoded = re.sub(r"\\(?:x|u00)([0-9a-fA-F]{2})", lambda m: chr(int(m[1], 16)), decoded)
        if decoded == text:
            return False
        text = decoded
    return True  # refuse excessive encoding depth


def _require_live_platform() -> None:
    if sys.platform != "linux" or not hasattr(os, "O_NOFOLLOW") or not hasattr(os, "O_DIRECTORY"):
        raise Refusal("publication requires Linux with no-follow directory handles")


def _validate_api_key(key: str) -> str:
    _require_live_platform()
    if not isinstance(key, str) or not key:
        raise _PublicRefusal("ALPHAXIV_API_KEY is not set")
    if not re.fullmatch(r"[!-~]{8,512}", key):
        raise _PublicRefusal("unsupported ALPHAXIV_API_KEY format")
    return key


def _no_duplicate_keys(pairs: list[tuple[str, object]]) -> dict[str, object]:
    obj: dict[str, object] = {}
    for k, v in pairs:
        if k in obj:
            raise ValueError("duplicate JSON key")
        obj[k] = v
    return obj


def _bounded_utf8(text: str) -> bytes:
    if not isinstance(text, str) or len(text) > MAX_RESPONSE_BYTES:
        raise ValueError("invalid response text")
    data = text.encode("utf-8")
    if len(data) > MAX_RESPONSE_BYTES:
        raise ValueError("oversized response")
    return data


def _strict_json_loads(text: str) -> object:
    _bounded_utf8(text)
    # Bound nesting before calling the recursive decoder, ignoring brackets in strings.
    depth = 0
    quoted = escaped = False
    for ch in text:
        if escaped:
            escaped = False
        elif quoted and ch == "\\":
            escaped = True
        elif ch == '"':
            quoted = not quoted
        elif not quoted:
            if ch in "[{":
                depth += 1
                if depth > 64:
                    raise ValueError("excessive JSON depth")
            elif ch in "]}":
                depth -= 1
    try:
        value = json.loads(text, object_pairs_hook=_no_duplicate_keys)
        # Reject escaped unpaired surrogates (including in keys) and non-finite numbers.
        json.dumps(value, ensure_ascii=False, allow_nan=False).encode("utf-8")
    except (ValueError, RecursionError):
        raise ValueError("invalid JSON response") from None
    return value


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    """Refuse every redirect, so credentials or payloads can never be forwarded across hosts."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if fp is not None:
            fp.close()
        if (attempt := _active.get()) is not None:
            attempt.http(code)
            attempt.failure = "redirect"
        if type(code) is int and code in (301, 302, 303, 307, 308):
            raise Refusal(f"refusing redirect {code}")
        raise Refusal("refusing redirect")

    http_error_308 = urllib.request.HTTPRedirectHandler.http_error_302


OPENER = urllib.request.build_opener(_NoRedirect)


# ---- Path confinement, link/junction guards, and safe file I/O -------------------------


def _is_link_or_reparse(path: Path) -> bool:
    """Return True if path is a POSIX symlink, Windows symlink, Windows junction, or any reparse point."""
    try:
        if path.is_symlink():
            return True
    except OSError:
        return True
    is_junction = getattr(path, "is_junction", None)
    if callable(is_junction):
        try:
            if is_junction():
                return True
        except OSError:
            return True
    try:
        lst = os.lstat(path)
    except (FileNotFoundError, NotADirectoryError):
        return False
    except OSError:
        return True
    if stat.S_ISLNK(lst.st_mode):
        return True
    if getattr(lst, "st_file_attributes", 0) & FILE_ATTRIBUTE_REPARSE_POINT:
        return True
    if getattr(lst, "st_reparse_tag", 0) != 0:
        return True
    return False


def canonical_root(root: Path | None) -> Path:
    """Resolve and validate the canonical repository or snapshot root once."""
    target = ROOT if root is None else root
    raw = os.fspath(target)
    if not raw or "\x00" in raw:
        raise Refusal(f"--root {target} is not a valid directory")
    try:
        base = Path(raw).resolve(strict=True)
    except (OSError, ValueError):
        raise Refusal(f"--root {target} is not a directory") from None
    if not base.is_dir():
        raise Refusal(f"--root {target} is not a directory")
    return base


def _safe_relative_posix(path: Path, base: Path) -> str:
    try:
        return path.relative_to(base).as_posix()
    except ValueError:
        raise Refusal(f"{path} is outside root {base}") from None


def _validate_rel_posix_parts(rel_path: str) -> tuple[str, ...]:
    if (
        not isinstance(rel_path, str)
        or not rel_path
        or "\x00" in rel_path
        or "\\" in rel_path
        or ":" in rel_path
        or rel_path.startswith("/")
        or rel_path.endswith("/")
    ):
        raise Refusal(f"invalid relative path {rel_path!r}")
    parts = tuple(rel_path.split("/"))
    if any(not p or p in (".", "..") for p in parts):
        raise Refusal(f"invalid relative path {rel_path!r}")
    return parts


def _paths_match_inside_base(resolved: Path, base: Path, expected_parts: tuple[str, ...]) -> bool:
    try:
        rel_parts = resolved.relative_to(base).parts
    except ValueError:
        return False
    if len(rel_parts) != len(expected_parts):
        return False
    if os.name == "nt":
        return all(a.lower() == b.lower() for a, b in zip(rel_parts, expected_parts))
    return rel_parts == expected_parts


def _walk_contained(
    base: Path,
    parts: tuple[str, ...],
    *,
    expect_dir: bool,
    allow_missing: bool = False,
) -> Path | None:
    """Walk base/parts component-by-component, enforcing containment, no links/junctions, and safe file types."""
    cur = base
    for idx, part in enumerate(parts):
        cur = cur / part
        is_last = idx == len(parts) - 1
        rel_so_far = "/".join(parts[: idx + 1])
        if _is_link_or_reparse(cur):
            raise Refusal(f"refusing symlink or reparse point at {rel_so_far}")
        try:
            lst = os.lstat(cur)
        except FileNotFoundError:
            if allow_missing:
                return None
            raise Refusal(f"{rel_so_far} is missing") from None
        except NotADirectoryError:
            raise Refusal(f"{rel_so_far} has a non-directory parent component") from None
        except OSError as err:
            raise Refusal(f"cannot inspect {rel_so_far}: {err.strerror or type(err).__name__}") from None
        if stat.S_ISLNK(lst.st_mode) or (getattr(lst, "st_file_attributes", 0) & FILE_ATTRIBUTE_REPARSE_POINT):
            raise Refusal(f"refusing symlink or reparse point at {rel_so_far}")
        if not is_last or expect_dir:
            if not stat.S_ISDIR(lst.st_mode):
                raise Refusal(f"{rel_so_far} is not a regular directory")
        else:
            if not stat.S_ISREG(lst.st_mode):
                raise Refusal(f"{rel_so_far} is not a regular file")
        try:
            resolved = cur.resolve(strict=True)
        except (OSError, ValueError):
            raise Refusal(f"cannot resolve {rel_so_far} inside root") from None
        if not _paths_match_inside_base(resolved, base, parts[: idx + 1]):
            raise Refusal(f"{rel_so_far} escapes canonical root")
    return cur


@contextlib.contextmanager
def _directory_fd(directory: Path) -> Iterator[int]:
    """Open each component from the preceding handle, never by re-resolving its name."""
    directory = directory.absolute()
    if directory.anchor != "/" or ".." in directory.parts:
        raise Refusal("invalid directory path")
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    with contextlib.ExitStack() as stack:
        fd = os.open("/", flags)
        stack.callback(os.close, fd)
        for part in directory.parts[1:]:
            fd = os.open(part, flags, dir_fd=fd)
            stack.callback(os.close, fd)
        yield fd


def _read_safe_file_bytes(
    base: Path,
    rel_path: str,
    *,
    max_bytes: int,
    allow_missing: bool = False,
) -> bytes | None:
    """Safely read a regular file strictly inside base without following any link, junction, or special file."""
    parts = _validate_rel_posix_parts(rel_path)
    target = base.joinpath(*parts)
    try:
        with contextlib.ExitStack() as stack:
            if sys.platform == "linux":
                parent = stack.enter_context(_directory_fd(target.parent))
                name = target.name
                flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK | os.O_NOCTTY
            else:
                # Dry runs only on other platforms, under a stable trusted namespace.
                if _walk_contained(base, parts, expect_dir=False, allow_missing=allow_missing) is None:
                    return None
                parent = None
                name = os.fspath(target)
                flags = os.O_RDONLY | getattr(os, "O_BINARY", 0)
            before = os.lstat(name, dir_fd=parent)
            if not stat.S_ISREG(before.st_mode) or getattr(before, "st_file_attributes", 0) & FILE_ATTRIBUTE_REPARSE_POINT:
                raise Refusal(f"{rel_path} is not a regular file")
            if before.st_size > max_bytes:
                raise Refusal(f"{rel_path} exceeds the {max_bytes}-byte limit")
            with os.fdopen(os.open(name, flags, dir_fd=parent), "rb") as fh:
                after = os.fstat(fh.fileno())
                if not stat.S_ISREG(after.st_mode) or not os.path.samestat(before, after):
                    raise Refusal(f"{rel_path} changed during open")
                data = fh.read(max_bytes + 1)
    except FileNotFoundError:
        if allow_missing:
            return None
        raise Refusal(f"{rel_path} is missing") from None
    except OSError:
        raise Refusal(f"cannot safely open or read {rel_path}") from None
    if len(data) > max_bytes:
        raise Refusal(f"{rel_path} exceeds the {max_bytes}-byte limit")
    return data


def _read_safe_direct_pdf(pdf: Path) -> bytes:
    data = _read_safe_file_bytes(pdf.absolute().parent, pdf.name, max_bytes=MAX_PDF_BYTES)
    if not data or not data.startswith(b"%PDF-"):
        raise Refusal("invalid PDF")
    return data


def _check_output_leaf(parent: int, path: Path, *, must_be_new: bool = False) -> None:
    if not path.name or path.name == ".." or path.is_symlink():
        raise Refusal("unsafe receipt path")
    try:
        old = os.lstat(path.name, dir_fd=parent)
    except FileNotFoundError:
        return
    if must_be_new or not stat.S_ISREG(old.st_mode) or old.st_nlink != 1:
        raise Refusal("receipt destination exists or is unsafe")


def _validate_private_output_path(path: Path) -> None:
    """Require a fresh result destination so an old receipt cannot masquerade as this attempt."""
    try:
        with _directory_fd(path.parent) as parent:
            _check_output_leaf(parent, path, must_be_new=True)
    except (OSError, ValueError):
        raise Refusal("cannot validate result destination") from None


def write_private_text(path: Path, text: str, *, create_only: bool = False) -> None:
    """Atomic replace within one checked directory. Never truncate an existing receipt."""
    _require_live_platform()
    try:
        with _directory_fd(path.parent) as parent:
            _check_output_leaf(parent, path, must_be_new=create_only)
            temp = f".receipt-{uuid.uuid4().hex}"
            fd = os.open(temp, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600, dir_fd=parent)
            try:
                with os.fdopen(fd, "wb") as fh:
                    os.fchmod(fh.fileno(), 0o600)
                    fh.write(text.encode("utf-8"))
                    fh.flush()
                    os.fsync(fh.fileno())
                if create_only:
                    # A competing creator after preflight must never be overwritten.
                    os.link(temp, path.name, src_dir_fd=parent, dst_dir_fd=parent, follow_symlinks=False)
                    os.unlink(temp, dir_fd=parent)
                else:
                    os.replace(temp, path.name, src_dir_fd=parent, dst_dir_fd=parent)
                os.fsync(parent)
            finally:
                with contextlib.suppress(FileNotFoundError):
                    os.unlink(temp, dir_fd=parent)
    except (OSError, ValueError):
        raise Refusal("cannot persist private receipt") from None


# ---- Git environment sanitization, identity verification, and pinned blob reads --------


def _sanitized_git_env() -> dict[str, str]:
    """Build a child environment for git without ALPHAXIV_API_KEY or GIT_* repository overrides."""
    env: dict[str, str] = {}
    for k, v in os.environ.items():
        upper = k.upper()
        if upper == "ALPHAXIV_API_KEY" or upper.startswith("GIT_"):
            continue
        env[k] = v
    env["GIT_TERMINAL_PROMPT"] = "0"
    env["GIT_NO_REPLACE_OBJECTS"] = "1"
    env["GIT_DISCOVERY_ACROSS_FILESYSTEM"] = "0"
    return env


def _raw_git(cwd: Path, *args: str, check: bool = True, binary: bool = False) -> str | bytes:
    result = subprocess.run(
        ["git", *args],
        cwd=cwd,
        env=_sanitized_git_env(),
        capture_output=True,
        text=not binary,
    )
    if result.returncode and check:
        stderr = result.stderr.decode("utf-8", errors="replace") if binary else result.stderr
        cmd = args[0] if args else "git"
        raise Refusal(f"git {cmd} failed: {stderr.strip()}")
    if result.returncode:
        return b"" if binary else ""
    return result.stdout


def verify_git_repo(root: Path | None = None) -> tuple[Path, Path, Path]:
    """Verify that root is a genuine Git worktree root with permitted metadata and no worktree hijack."""
    base = canonical_root(root)
    dot_git = base / ".git"
    if _is_link_or_reparse(dot_git):
        raise Refusal(f"{base} has a symlinked or reparse-point .git entry")
    try:
        lst = os.lstat(dot_git)
    except FileNotFoundError:
        raise Refusal(f"{base} is not a git repository root") from None
    except OSError as err:
        raise Refusal(f"cannot inspect {dot_git}: {err.strerror or type(err).__name__}") from None
    is_git_dir = stat.S_ISDIR(lst.st_mode)
    is_git_file = stat.S_ISREG(lst.st_mode)
    if not (is_git_dir or is_git_file):
        raise Refusal(f"{base} is not a git repository root")

    out = str(
        _raw_git(
            base,
            "rev-parse",
            "--show-toplevel",
            "--is-inside-work-tree",
            "--is-bare-repository",
            "--absolute-git-dir",
            "--git-common-dir",
            check=False,
            binary=False,
        )
    )
    lines = [line.strip() for line in out.splitlines() if line.strip()]
    if len(lines) != 5:
        raise Refusal(f"{base} is not a valid git worktree root")
    toplevel_s, inside, bare, abs_git_dir_s, common_dir_s = lines
    if inside != "true" or bare != "false":
        raise Refusal(f"{base} is not a non-bare git worktree root")
    try:
        toplevel = Path(toplevel_s).resolve(strict=True)
        abs_raw = Path(abs_git_dir_s)
        if not abs_raw.is_absolute():
            abs_raw = base / abs_raw
        abs_git_dir = abs_raw.resolve(strict=True)
        common_raw = Path(common_dir_s)
        if not common_raw.is_absolute():
            common_raw = base / common_raw
        common_dir = common_raw.resolve(strict=True)
    except (OSError, ValueError):
        raise Refusal(f"{base} git metadata paths could not be resolved") from None
    if toplevel != base:
        raise Refusal(f"{base} is not the effective git worktree top level ({toplevel})")

    worktree_cfg = str(_raw_git(base, "config", "--get", "core.worktree", check=False, binary=False)).strip()
    if worktree_cfg:
        raise Refusal(f"refusing repository with core.worktree override at {base}")

    if is_git_dir:
        expected_git = (base / ".git").resolve(strict=True)
        if abs_git_dir != expected_git or common_dir != expected_git:
            raise Refusal(f"{base} git-dir metadata does not match {expected_git}")
    else:
        # Regular .git file (worktree): verify genuine bidirectional gitdir backlink.
        dot_git_bytes = _read_safe_file_bytes(base, ".git", max_bytes=4096)
        if dot_git_bytes is None:
            raise Refusal(f"{base} is not a git repository root")
        try:
            dot_git_text = dot_git_bytes.decode("utf-8").strip()
        except UnicodeDecodeError:
            raise Refusal(f"{base}/.git is not valid UTF-8") from None
        if not dot_git_text.startswith("gitdir:"):
            raise Refusal(f"{base}/.git is not a valid gitdir pointer")
        backlink = abs_git_dir / "gitdir"
        if _is_link_or_reparse(backlink) or not backlink.is_file():
            raise Refusal(f"{base}/.git points to a gitdir without a valid worktree backlink")
        try:
            pointer = _read_safe_file_bytes(abs_git_dir, "gitdir", max_bytes=4096)
            raw_backlink = Path((pointer or b"").decode("utf-8").strip())
            if not raw_backlink.is_absolute():
                raw_backlink = abs_git_dir / raw_backlink
            backlink_target = raw_backlink.resolve(strict=True)
        except (OSError, ValueError, UnicodeDecodeError):
            raise Refusal(f"{base}/.git worktree backlink is unreadable") from None
        if backlink_target != dot_git.resolve(strict=True):
            raise Refusal(f"{base}/.git worktree backlink does not point back to {base}")

    return base, abs_git_dir, common_dir


def _git(root: Path | None, *args: str, check: bool = True) -> str:
    if root is None:
        return git(*args, check=check)
    return git(*args, check=check, root=root)


def git(*args: str, check: bool = True, root: Path | None = None) -> str:
    base, _, _ = verify_git_repo(root)
    return str(_raw_git(base, *args, check=check, binary=False))


_REAL_GIT = git


def valid_control_ref(ref: object) -> bool:
    """Validate an explicit full Git ref under refs/heads/, refs/remotes/, or refs/tags/."""
    if not isinstance(ref, str) or not ref or len(ref) > 256:
        return False
    if any(ch.isspace() or ord(ch) < 32 or ord(ch) == 127 for ch in ref):
        return False
    if ref.startswith("-") or not ref.startswith(("refs/heads/", "refs/remotes/", "refs/tags/")):
        return False
    if any(bad in ref for bad in ("..", "@{", "//", "\\", ":", "^", "~", "?", "*", "[")):
        return False
    if ref.endswith(("/", ".", ".lock")):
        return False
    parts = ref.split("/")
    if len(parts) < 3:
        return False
    for part in parts[2:]:
        if (
            not part
            or part.startswith((".", "-"))
            or part.endswith((".", ".lock"))
            or not REF_COMPONENT.fullmatch(part)
        ):
            return False
    return True


def valid_release_tag(release: object) -> bool:
    return (
        isinstance(release, str)
        and bool(release)
        and len(release) <= 128
        and release == release.strip()
        and bool(RELEASE_TAG.fullmatch(release))
    )


def valid_manuscript_id(manuscript_id: object) -> bool:
    return (
        isinstance(manuscript_id, str)
        and bool(manuscript_id)
        and len(manuscript_id) <= 120
        and manuscript_id == manuscript_id.strip()
        and bool(MANUSCRIPT_ID.fullmatch(manuscript_id))
    )


def valid_version(version: object) -> bool:
    return (
        isinstance(version, str)
        and bool(version)
        and len(version) <= 64
        and version == version.strip()
        and bool(VERSION_RE.fullmatch(version))
    )


def resolve_commit_ref(ref: str, *, root: Path | None = None, allow_oid: bool = False) -> str:
    """Validate and resolve a Git ref once to its pinned commit OID."""
    if allow_oid and isinstance(ref, str) and COMMIT_OID.fullmatch(ref):
        spec = f"{ref}^{{commit}}"
    else:
        if not valid_control_ref(ref):
            raise Refusal(
                f"invalid git ref {ref!r} (expected full ref under refs/heads/, refs/remotes/, or refs/tags/)"
            )
        spec = f"{ref}^{{commit}}"
    oid = _git(root, "rev-parse", "--verify", "--quiet", spec, check=False).strip()
    if not COMMIT_OID.fullmatch(oid):
        return ""
    return oid


def read_pinned_blob(
    commit_oid: str,
    rel_path: str,
    *,
    root: Path | None = None,
    max_bytes: int = MAX_TEXT_BYTES,
    allow_missing: bool = False,
) -> bytes | None:
    """Read a regular file blob (mode 100644 or 100755) strictly from a pinned commit OID."""
    if not COMMIT_OID.fullmatch(commit_oid):
        raise Refusal(f"refusing unpinned git revision {commit_oid!r}")
    _validate_rel_posix_parts(rel_path)
    base, _, _ = verify_git_repo(root)
    ls_out = str(_raw_git(base, "ls-tree", "--full-tree", "-z", commit_oid, "--", rel_path, check=True, binary=False))
    entries = [e for e in ls_out.split("\x00") if e]
    if not entries:
        if allow_missing:
            return None
        raise Refusal(f"{rel_path} is missing at commit {commit_oid[:12]}")
    if len(entries) != 1:
        raise Refusal(f"ambiguous tree entry for {rel_path} at commit {commit_oid[:12]}")
    meta_part, sep, entry_path = entries[0].partition("\t")
    if sep != "\t" or entry_path != rel_path:
        raise Refusal(f"unexpected tree path {entry_path!r} for {rel_path} at commit {commit_oid[:12]}")
    fields = meta_part.split(" ")
    if len(fields) != 3:
        raise Refusal(f"malformed ls-tree metadata for {rel_path} at commit {commit_oid[:12]}")
    mode, obj_type, obj_oid = fields
    if obj_type != "blob" or mode not in ("100644", "100755") or not COMMIT_OID.fullmatch(obj_oid):
        raise Refusal(
            f"refusing non-regular git object for {rel_path} at commit {commit_oid[:12]} (mode={mode}, type={obj_type})"
        )
    size_str = str(_raw_git(base, "cat-file", "-s", obj_oid, check=True, binary=False)).strip()
    try:
        blob_size = int(size_str)
    except ValueError:
        raise Refusal(f"cannot determine blob size for {rel_path} at commit {commit_oid[:12]}") from None
    if blob_size < 0 or blob_size > max_bytes:
        raise Refusal(f"{rel_path} at commit {commit_oid[:12]} exceeds the {max_bytes}-byte limit")
    data = bytes(_raw_git(base, "cat-file", "blob", obj_oid, check=True, binary=True))
    if len(data) != blob_size:
        raise Refusal(f"truncated blob read for {rel_path} at commit {commit_oid[:12]}")
    return data


def _read_text_optional(
    path: str,
    ref: str | None,
    *,
    root: Path | None = None,
    allow_missing: bool = True,
) -> str | None:
    """Read UTF-8 text from the safe working tree or from a validated Git ref/commit.

    Returns None only when the file is genuinely absent and allow_missing is True.
    Present-but-empty files return "". Unreadable, linked, non-regular, or corrupt files raise Refusal.
    """
    _validate_rel_posix_parts(path)
    if ref is not None:
        if git is not _REAL_GIT:
            # Support legacy unit tests that monkeypatch ap.git directly.
            if not (COMMIT_OID.fullmatch(ref) or valid_control_ref(ref)):
                raise Refusal(f"invalid git ref {ref!r}")
            text = _git(root, "show", f"{ref}:{path}", check=False)
            return text
        commit_oid = ref if COMMIT_OID.fullmatch(ref) else resolve_commit_ref(ref, root=root)
        if not commit_oid:
            raise Refusal(f"the git ref {ref} is not available")
        raw = read_pinned_blob(commit_oid, path, root=root, max_bytes=MAX_TEXT_BYTES, allow_missing=allow_missing)
        if raw is None:
            return None
        try:
            return raw.decode("utf-8")
        except UnicodeDecodeError as err:
            raise Refusal(f"non-UTF-8 text in {path} at {commit_oid[:12]}: {err}") from None
    base = canonical_root(root)
    raw = _read_safe_file_bytes(base, path, max_bytes=MAX_TEXT_BYTES, allow_missing=allow_missing)
    if raw is None:
        return None
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError as err:
        raise Refusal(f"non-UTF-8 text in {path}: {err}") from None


def read_text(path: str, ref: str | None, *, root: Path | None = None) -> str:
    """File text from the working tree, or from `ref` when given ('' if absent)."""
    text = _read_text_optional(path, ref, root=root, allow_missing=True)
    return "" if text is None else text


def _parse_toml_bytes(data: bytes, location: str) -> dict:
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as err:
        raise Refusal(f"non-UTF-8 TOML in {location}: {err}") from None
    if not text:
        return {}
    try:
        parsed = tomllib.loads(text)
    except tomllib.TOMLDecodeError as err:
        raise Refusal(f"invalid TOML in {location}: {err}") from None
    if not isinstance(parsed, dict):
        raise Refusal(f"invalid TOML root in {location}")
    return parsed


def read_toml(
    path: str,
    ref: str | None = None,
    *,
    root: Path | None = None,
    allow_missing: bool = True,
) -> dict:
    text = _read_text_optional(path, ref, root=root, allow_missing=allow_missing)
    if text is None:
        return {}
    if not text:
        return {}
    try:
        return tomllib.loads(text)
    except tomllib.TOMLDecodeError as err:
        location = f"{path} at {ref}" if ref else path
        raise Refusal(f"invalid TOML in {location}: {err}") from None


# ---- URL validation --------------------------------------------------------------------


def _valid_ascii_hostname(host: str) -> bool:
    if not host or len(host) > 253 or host.startswith(".") or ".." in host:
        return False
    trimmed = host[:-1] if host.endswith(".") else host
    if not trimmed or IPV4_RE.fullmatch(trimmed):
        return False
    labels = trimmed.split(".")
    return all(LABEL.fullmatch(label) for label in labels)


def trusted_host(url: str) -> bool:
    if not isinstance(url, str) or not url or len(url) > 4096:
        return False
    if any(ch.isspace() or ord(ch) < 32 or ord(ch) == 127 for ch in url):
        return False
    try:
        parts = urllib.parse.urlsplit(url)
    except ValueError:
        return False
    if parts.scheme != "https" or parts.username is not None or parts.password is not None:
        return False
    try:
        if parts.port not in (None, 443):
            return False
    except ValueError:
        return False
    host = (parts.hostname or "").lower()
    if not _valid_ascii_hostname(host):
        return False
    host = host[:-1] if host.endswith(".") else host
    return host == TRUSTED_SUFFIX or host.endswith("." + TRUSTED_SUFFIX)


def allowed_upload_url(url: str) -> bool:
    """Allow only HTTPS default-port URLs on alphaxiv.org or approved GCS upload host."""
    if not isinstance(url, str) or not url or len(url) > 4096:
        return False
    if any(ch.isspace() or ord(ch) < 32 or ord(ch) == 127 for ch in url):
        return False
    try:
        parts = urllib.parse.urlsplit(url)
    except ValueError:
        return False
    if parts.scheme != "https" or parts.username is not None or parts.password is not None:
        return False
    try:
        if parts.port not in (None, 443):
            return False
    except ValueError:
        return False
    host = (parts.hostname or "").lower()
    if not _valid_ascii_hostname(host):
        return False
    host = host[:-1] if host.endswith(".") else host
    if not parts.path or parts.path == "/":
        return False
    if "\\" in parts.path or parts.fragment:
        return False
    return (
        host == TRUSTED_SUFFIX
        or host.endswith("." + TRUSTED_SUFFIX)
        or host in ALLOWED_UPLOAD_EXTERNAL_HOSTS
    )


def valid_public_url(url: object) -> bool:
    """Verify https alphaxiv.org URL syntax with a meaningful normalized non-root path.

    Note: URL shape validation checks host, scheme, and normalized path syntax only;
    it does not establish live public availability on alphaXiv.
    """
    if not isinstance(url, str) or not url or len(url) > 2048:
        return False
    if any(ch.isspace() or ord(ch) < 32 or ord(ch) == 127 for ch in url):
        return False
    if not trusted_host(url):
        return False
    try:
        parts = urllib.parse.urlsplit(url)
    except ValueError:
        return False
    if parts.query or parts.fragment:
        return False
    raw_path = parts.path
    if not raw_path.startswith("/") or "\\" in raw_path:
        return False
    lower_path = raw_path.lower()
    if any(enc in lower_path for enc in ("%00", "%0a", "%0d", "%2e", "%2f", "%5c")):
        return False
    raw_segments = raw_path.split("/")[1:]
    if not raw_segments or any(seg in ("", ".", "..") for seg in raw_segments):
        return False
    unquoted = urllib.parse.unquote(raw_path)
    if any(ord(ch) < 32 or ord(ch) == 127 or ch == "\\" for ch in unquoted):
        return False
    unquoted_segments = unquoted.split("/")[1:]
    if not unquoted_segments or any(seg in ("", ".", "..") for seg in unquoted_segments):
        return False
    norm_path = posixpath.normpath(unquoted)
    if norm_path in ("", "/", ".") or not norm_path.startswith("/"):
        return False
    norm_segments = [s for s in norm_path.split("/") if s]
    if not norm_segments:
        return False
    return all(any(ch.isalnum() for ch in seg) for seg in norm_segments)


# ---- Manuscript directory, records, and manifest validation ----------------------------


def resolve_paper_dir(paper: Path | str, *, root: Path | None = None) -> Path:
    """Resolve and validate a direct, non-linked manuscript directory under `<root>/papers/`."""
    base = canonical_root(root)
    raw_str = os.fspath(paper)
    if not raw_str or any(ord(ch) < 32 or ord(ch) == 127 for ch in raw_str):
        raise Refusal(f"{paper} is not a manuscript directory under papers/")
    if raw_str.startswith(("\\\\", "//")):
        raise Refusal(f"{paper} must not be a UNC or device path")
    if re.match(r"^[A-Za-z]:(?![\\/])", raw_str):
        raise Refusal(f"{paper} must not be a drive-relative path")
    if os.name == "nt" and raw_str.startswith(("\\", "/")):
        raise Refusal(f"{paper} must not be a drive-less rooted path")
    # Reject ':' anywhere except Windows drive letter prefix (blocks NTFS ADS and bogus drive specs on POSIX).
    colon_check = raw_str[2:] if (os.name == "nt" and re.match(r"^[A-Za-z]:[\\/]", raw_str)) else raw_str
    if ":" in colon_check:
        raise Refusal(f"{paper} is not a manuscript directory under papers/")

    raw_parts = re.split(r"[\\/]", raw_str)
    if any(part in (".", "..") for part in raw_parts if part):
        raise Refusal(f"{paper} is not a manuscript directory under papers/")

    paper_path = Path(raw_str)
    if paper_path.is_absolute():
        if len(paper_path.parts) < 3 or paper_path.parent.name != "papers":
            raise Refusal(f"{paper} is not a manuscript directory under papers/")
        if _is_link_or_reparse(paper_path) or _is_link_or_reparse(paper_path.parent):
            raise Refusal(f"{paper} must not be a symlink")
        try:
            parent_root = paper_path.parent.parent.resolve(strict=True)
        except (OSError, ValueError):
            raise Refusal(f"{paper} is not a manuscript directory under papers/") from None
        if parent_root != base:
            raise Refusal(f"{paper} is not a manuscript directory under papers/")
        dir_name = paper_path.name
    else:
        rel_parts = [p for p in raw_parts if p]
        if len(rel_parts) != 2 or rel_parts[0] != "papers":
            raise Refusal(f"{paper} is not a manuscript directory under papers/")
        dir_name = rel_parts[1]
        if (base / "papers" / dir_name).is_symlink():
            raise Refusal(f"{paper} must not be a symlink")

    if (
        len(dir_name) > 120
        or ".." in dir_name
        or dir_name.endswith(".")
        or not PAPER_DIR_NAME.fullmatch(dir_name)
    ):
        raise Refusal(f"{paper} is not a manuscript directory under papers/")

    paper_dir = _walk_contained(base, ("papers", dir_name), expect_dir=True, allow_missing=False)
    if paper_dir is None:
        raise Refusal(f"{paper} is not a manuscript directory under papers/")
    return paper_dir


def parse_and_validate_records_ledger(data: dict, *, location: str = RECORDS_PATH) -> list[dict]:
    """Validate the canonical schema of papers/alphaxiv-records.toml (fail closed on malformed entries)."""
    if not isinstance(data, dict):
        raise Refusal(f"{location} must be a TOML document")
    if "record" not in data:
        if data:
            raise Refusal(f"{location} contains unexpected top-level keys without [[record]]")
        return []
    records = data["record"]
    if not isinstance(records, list):
        raise Refusal(f"{location} must define [[record]] tables")
    seen_ids: set[str] = set()
    validated: list[dict] = []
    for idx, record in enumerate(records):
        if not isinstance(record, dict):
            raise Refusal(f"{location}: record[{idx}] must be a TOML table")
        rec_id = record.get("id")
        if not valid_manuscript_id(rec_id):
            raise Refusal(f"{location}: record[{idx}] has invalid canonical manuscript id {rec_id!r}")
        if rec_id in seen_ids:
            raise Refusal(f"duplicate records for {rec_id!r} in {RECORDS_PATH}")
        seen_ids.add(rec_id)
        alphaxiv_url = record.get("alphaxiv")
        if not valid_public_url(alphaxiv_url):
            raise Refusal(f"{location}: record for {rec_id!r} has invalid alphaxiv URL")
        versions = record.get("versions")
        if not isinstance(versions, list):
            raise Refusal(f"{location}: record for {rec_id!r} must define a versions list")
        for v_idx, v_entry in enumerate(versions):
            if not isinstance(v_entry, dict):
                raise Refusal(f"{location}: record for {rec_id!r} versions[{v_idx}] must be a table")
            ver = v_entry.get("version")
            if not valid_version(ver):
                raise Refusal(
                    f"{location}: record for {rec_id!r} versions[{v_idx}] has invalid canonical version {ver!r}"
                )
            if "release" in v_entry and not valid_release_tag(v_entry["release"]):
                raise Refusal(
                    f"{location}: record for {rec_id!r} versions[{v_idx}] has invalid release tag"
                )
        validated.append(record)
    return validated


def load_records_ledger(
    control_ref: str | None,
    *,
    root: Path | None = None,
    require_present: bool = False,
) -> list[dict]:
    """Read and validate papers/alphaxiv-records.toml; distinguishes explicit empty file from absent file."""
    location = f"{RECORDS_PATH} at {control_ref}" if control_ref else RECORDS_PATH
    text = _read_text_optional(RECORDS_PATH, control_ref, root=root, allow_missing=not require_present)
    if text is None:
        if require_present:
            raise Refusal(f"{location} is missing (cannot verify duplicate submissions)")
        return []
    if not text.strip():
        return []
    try:
        data = tomllib.loads(text)
    except tomllib.TOMLDecodeError as err:
        raise Refusal(f"invalid TOML in {location}: {err}") from None
    return parse_and_validate_records_ledger(data, location=location)


def find_record(
    manuscript_id: str,
    control_ref: str | None,
    *,
    root: Path | None = None,
    require_present: bool = False,
) -> dict | None:
    if not valid_manuscript_id(manuscript_id):
        raise Refusal(f"invalid canonical manuscript id {manuscript_id!r}")
    records = load_records_ledger(control_ref, root=root, require_present=require_present)
    matches = [record for record in records if record.get("id") == manuscript_id]
    if len(matches) > 1:
        raise Refusal(f"duplicate records for {manuscript_id!r} in {RECORDS_PATH}")
    return matches[0] if matches else None


def validate_manifest_entry(manifest: dict, release: str, paper_dir_name: str, meta: dict) -> None:
    """Verify manifest release and exact canonical (dir, id, version) entry in [[paper]]."""
    approved = manifest.get("release")
    if not valid_release_tag(release) or not valid_release_tag(approved) or release != approved:
        raise Refusal(f"{release!r} is not the approved release ({approved!r})")
    papers = manifest.get("paper")
    if not isinstance(papers, list) or not papers:
        raise Refusal("papers/manifest.toml must declare [[paper]] entries")
    matches = [entry for entry in papers if isinstance(entry, dict) and entry.get("dir") == paper_dir_name]
    if len(matches) != 1:
        raise Refusal(
            f"papers/manifest.toml must declare exactly one [[paper]] entry for dir {paper_dir_name!r} "
            f"(found {len(matches)})"
        )
    entry = matches[0]
    if not isinstance(entry.get("archived", False), bool):
        raise Refusal("papers/manifest.toml archived must be a Boolean")
    if entry.get("archived", False):
        raise Refusal(f"papers/manifest.toml marks {paper_dir_name!r} as archived and not publishable")
    m_id = entry.get("id")
    m_ver = entry.get("version")
    if not valid_manuscript_id(m_id) or m_id != meta["id"]:
        raise Refusal(
            f"papers/manifest.toml id {m_id!r} for {paper_dir_name!r} does not match metadata id {meta['id']!r}"
        )
    if not valid_version(m_ver) or m_ver != meta["version"]:
        raise Refusal(
            f"papers/manifest.toml version {m_ver!r} for {paper_dir_name!r} "
            f"does not match metadata version {meta['version']!r}"
        )


def _validate_metadata(meta: dict, rel: str) -> dict:
    if not meta:
        raise Refusal(f"{rel}/metadata.toml is missing")
    raw_id = meta.get("id")
    if not valid_manuscript_id(raw_id):
        raise Refusal(f"{rel}/metadata.toml: id {raw_id!r} is not a permanent manuscript identifier")
    raw_version = meta.get("version")
    if not valid_version(raw_version):
        raise Refusal(f"{rel}/metadata.toml: version {raw_version!r} must be a canonical version string")
    validated = dict(meta)
    validated["id"] = raw_id
    validated["version"] = raw_version
    return validated


def load_inputs(
    paper_dir: Path,
    control_ref: str | None,
    *,
    root: Path | None = None,
    release_ref: str | None = None,
) -> tuple[dict, dict]:
    base = canonical_root(root)
    checked_dir = resolve_paper_dir(paper_dir, root=root)
    rel = _safe_relative_posix(checked_dir, base)
    meta = read_toml(f"{rel}/metadata.toml", release_ref, root=root, allow_missing=False)
    meta = _validate_metadata(meta, rel)
    sub_text = _read_text_optional(f"{rel}/submission/alphaxiv.toml", control_ref, root=root, allow_missing=True)
    if not sub_text:
        raise Refusal(f"{rel}/submission/alphaxiv.toml is missing{' at ' + control_ref if control_ref else ''}")
    try:
        sub = tomllib.loads(sub_text)
    except tomllib.TOMLDecodeError as err:
        location = f"{rel}/submission/alphaxiv.toml at {control_ref}" if control_ref else f"{rel}/submission/alphaxiv.toml"
        raise Refusal(f"invalid TOML in {location}: {err}") from None
    return meta, sub


def build_request(
    meta: dict,
    sub: dict,
    control_ref: str | None,
    *,
    root: Path | None = None,
    record: dict | None = None,
    record_loaded: bool = False,
) -> tuple[dict, bool]:
    """Return the validated publish arguments (without pdf_id) and whether the owner has confirmed them."""
    disclosure = sub.get("ai_disclosure", {})
    if not isinstance(disclosure, dict):
        raise Refusal("ai_disclosure must be a TOML table")
    stages = disclosure.get("stages", {})
    if (
        not isinstance(stages, dict)
        or set(stages) != set(STAGES)
        or not all(isinstance(v, str) and v in RATINGS for v in stages.values())
    ):
        raise Refusal(f"ai_disclosure.stages must rate exactly {STAGES} as ai, mixed or human")
    tools = disclosure.get("tools", [])
    if not isinstance(tools, list) or len(tools) > 10 or (not tools and not all(stages[s] == "human" for s in STAGES)):
        raise Refusal("ai_disclosure.tools must list 1-10 tools unless every stage is human")
    for tool_item in tools:
        if (
            not isinstance(tool_item, dict)
            or set(tool_item) - {"model", "harness", "contribution"}
            or not isinstance(tool_item.get("model"), str)
            or not tool_item["model"].strip()
            or not isinstance(tool_item.get("contribution"), str)
            or not tool_item["contribution"].strip()
            or (tool_item.get("harness") is not None and not isinstance(tool_item.get("harness"), str))
        ):
            raise Refusal(f"invalid tool record: {tool_item}")
    title = meta.get("title")
    abstract = meta.get("abstract")
    authors = meta.get("authors", [])
    if not isinstance(title, str) or not title.strip():
        raise Refusal("metadata.toml: title must be a non-empty string")
    if not isinstance(abstract, str) or not abstract.strip():
        raise Refusal("metadata.toml: abstract must be a non-empty string")
    if not isinstance(authors, list) or not authors or not all(isinstance(a, str) and a.strip() for a in authors):
        raise Refusal("metadata.toml: authors must be a non-empty list of strings")
    args = {
        "title": title,
        "abstract": " ".join(abstract.split()),
        "authors": list(authors),
        "ai_disclosure": {
            "stages": dict(stages),
            "tools": [
                {"model": t["model"], "harness": t.get("harness"), "contribution": t["contribution"]}
                for t in tools
            ],
        },
    }
    if not record_loaded:
        record = find_record(meta["id"], control_ref) if root is None else find_record(meta["id"], control_ref, root=root)
    if record:
        target = record.get("alphaxiv")
        if not valid_public_url(target):
            raise Refusal(f"record for {meta['id']} has no valid https alphaxiv.org URL: {target!r}")
        args["new_version_of"] = target
    elif sub.get("url_slug"):
        slug = sub["url_slug"]
        if not isinstance(slug, str) or len(slug) > 120 or not SLUG.fullmatch(slug):
            raise Refusal(f"invalid url_slug {slug!r} (lowercase words joined by hyphens, at most 120 characters)")
        args["url_slug"] = slug
    if len(args["title"]) > 500 or len(args["abstract"]) > 10000 or len(args["authors"]) > 100:
        raise Refusal("title, abstract or author list exceeds alphaXiv's documented limits")
    return args, sub.get("owner_confirmed") is True


def verify_pdf_bytes(
    paper_dir: Path,
    revision: str | None,
    *,
    root: Path | None = None,
) -> tuple[Path, bytes, str]:
    """Verify paper.pdf against papers/SHA256SUMS and return (path, immutable_bytes, sha256_hex).

    When revision is given (and git is real), reads SHA256SUMS and paper.pdf from the pinned commit blob
    and confirms byte-for-byte identity with the safe working-tree PDF.
    """
    base = canonical_root(root)
    checked_dir = resolve_paper_dir(paper_dir, root=root)
    rel_dir = _safe_relative_posix(checked_dir, base)
    rel_pdf = f"{rel_dir}/paper.pdf"
    pdf = checked_dir / "paper.pdf"

    wt_bytes = _read_safe_file_bytes(base, rel_pdf, max_bytes=MAX_PDF_BYTES, allow_missing=True)
    if wt_bytes is None:
        raise Refusal(f"{pdf} is missing or not a regular file")
    if not wt_bytes.startswith(b"%PDF-") or len(wt_bytes) > MAX_PDF_BYTES:
        raise Refusal(f"{pdf} is not a PDF under 50 MB")

    if revision is not None and git is _REAL_GIT:
        commit_oid = revision if COMMIT_OID.fullmatch(revision) else resolve_commit_ref(revision, root=root)
        if not commit_oid:
            raise Refusal(f"release revision {revision!r} does not exist")
        sums_bytes = read_pinned_blob(commit_oid, "papers/SHA256SUMS", root=root, max_bytes=MAX_TEXT_BYTES)
        if sums_bytes is None:
            raise Refusal(f"papers/SHA256SUMS is missing at {revision}")
        try:
            sums_text = sums_bytes.decode("utf-8")
        except UnicodeDecodeError as err:
            raise Refusal(f"non-UTF-8 papers/SHA256SUMS at {revision}: {err}") from None
        pinned_pdf_bytes = read_pinned_blob(commit_oid, rel_pdf, root=root, max_bytes=MAX_PDF_BYTES)
        if pinned_pdf_bytes is None:
            raise Refusal(f"{rel_pdf} is missing at {revision}")
        wt_digest = hashlib.sha256(wt_bytes).hexdigest()
        pinned_digest = hashlib.sha256(pinned_pdf_bytes).hexdigest()
        if wt_bytes != pinned_pdf_bytes:
            raise Refusal(f"{pdf} does not match papers/SHA256SUMS at {revision} (working tree differs from pinned blob)")
        if not pinned_pdf_bytes.startswith(b"%PDF-") or len(pinned_pdf_bytes) > MAX_PDF_BYTES:
            raise Refusal(f"{pdf} is not a PDF under 50 MB")
        line = f"{pinned_digest}  {rel_pdf}"
        if line not in sums_text.splitlines():
            raise Refusal(f"{pdf} does not match papers/SHA256SUMS at {revision}")
        return pdf, pinned_pdf_bytes, pinned_digest

    digest = hashlib.sha256(wt_bytes).hexdigest()
    line = f"{digest}  {rel_pdf}"
    sums_text = read_text("papers/SHA256SUMS", revision, root=root)
    if line not in sums_text.splitlines():
        raise Refusal(f"{pdf} does not match papers/SHA256SUMS{' at ' + revision if revision else ''}")
    return pdf, wt_bytes, digest


def check_pdf(paper_dir: Path, revision: str | None, *, root: Path | None = None) -> Path:
    """The PDF must match papers/SHA256SUMS in the working tree, or at `revision` when given."""
    pdf, _, _ = verify_pdf_bytes(paper_dir, revision, root=root)
    return pdf


def _text_bytes_match(working_tree_bytes: bytes | None, pinned_bytes: bytes | None) -> bool:
    """Compare UTF-8 text blobs allowing only Git core.autocrlf CRLF/LF checkout translation."""
    if working_tree_bytes is None or pinned_bytes is None:
        return False
    if working_tree_bytes == pinned_bytes:
        return True
    try:
        wt_text = working_tree_bytes.decode("utf-8").replace("\r\n", "\n")
        pin_text = pinned_bytes.decode("utf-8").replace("\r\n", "\n")
    except UnicodeDecodeError:
        return False
    return wt_text == pin_text


def check_release(
    meta: dict,
    release: str,
    control_ref: str,
    *,
    root: Path | None = None,
    paper_dir: Path | None = None,
) -> tuple[str, str]:
    """Verify release tag, clean tree, manifest identity, control ref, and non-duplicate version."""
    approved = read_toml("papers/manifest.toml", root=root).get("release")
    if not valid_release_tag(release) or release != approved:
        raise Refusal(f"{release!r} is not the approved release ({approved!r})")
    if not valid_control_ref(control_ref):
        raise Refusal(
            f"invalid control ref {control_ref!r} (expected full ref under refs/heads/, refs/remotes/, or refs/tags/)"
        )

    tagged = _git(root, "rev-parse", "--verify", "--quiet", f"refs/tags/{release}^{{commit}}", check=False).strip()
    if not COMMIT_OID.fullmatch(tagged):
        raise Refusal(f"the release tag {release} does not exist in this clone")
    head = _git(root, "rev-parse", "HEAD").strip()
    if tagged != head:
        raise Refusal(f"the checkout ({head[:12]}) is not the commit tagged {release} ({tagged[:12]})")
    if _git(root, "status", "--porcelain", "--untracked-files=no").strip():
        raise Refusal("the working tree has uncommitted changes")
    if _git(root, "status", "--porcelain", "--untracked-files=all", "--ignored=matching", "--", "papers").strip():
        raise Refusal("papers/ has untracked or uncommitted files (including ignored files)")
    control_oid = _git(root, "rev-parse", "--verify", "--quiet", f"{control_ref}^{{commit}}", check=False).strip()
    if not COMMIT_OID.fullmatch(control_oid):
        # Fallback for legacy unit test mocks that inspect arg[3] == control_ref directly.
        if git is not _REAL_GIT:
            control_oid = _git(root, "rev-parse", "--verify", "--quiet", control_ref, check=False).strip()
        if not control_oid:
            raise Refusal(f"the control ref {control_ref} is not available; fetch the default branch first")

    if git is _REAL_GIT:
        base = canonical_root(root)
        pinned_manifest_bytes = read_pinned_blob(tagged, "papers/manifest.toml", root=root, max_bytes=MAX_TEXT_BYTES)
        wt_manifest_bytes = _read_safe_file_bytes(base, "papers/manifest.toml", max_bytes=MAX_TEXT_BYTES)
        if not _text_bytes_match(wt_manifest_bytes, pinned_manifest_bytes):
            raise Refusal("papers/manifest.toml does not match the pinned release commit")
        pinned_manifest = _parse_toml_bytes(pinned_manifest_bytes, f"papers/manifest.toml at {tagged[:12]}")
        if paper_dir is not None:
            checked_dir = resolve_paper_dir(paper_dir, root=root)
            validate_manifest_entry(pinned_manifest, release, checked_dir.name, meta)
        else:
            papers = pinned_manifest.get("paper")
            if not isinstance(papers, list) or not any(
                isinstance(e, dict)
                and e.get("id") == meta.get("id")
                and e.get("version") == meta.get("version")
                and e.get("archived", False) is False
                for e in papers
            ):
                raise Refusal(
                    f"papers/manifest.toml at {release} does not declare manuscript "
                    f"{meta.get('id')!r} version {meta.get('version')!r}"
                )
        record = find_record(meta["id"], control_oid, root=root, require_present=True)
    else:
        record = find_record(meta["id"], control_ref) if root is None else find_record(meta["id"], control_ref, root=root)

    if record is not None:
        versions = record.get("versions")
        if not isinstance(versions, list):
            raise Refusal(f"malformed versions list for {meta['id']!r} in {RECORDS_PATH}")
        for entry in versions:
            if not isinstance(entry, dict) or not valid_version(entry.get("version")):
                raise Refusal(f"malformed version entry for {meta['id']!r} in {RECORDS_PATH}")
            if entry["version"] == meta["version"]:
                raise Refusal(f"manuscript {meta['id']} version {meta['version']} is already recorded on alphaXiv")

    return tagged, control_oid


# ---- Serialization lock and pending-submission receipt guard ---------------------------


def _state_dir_for_repo(common_git_dir: Path) -> Path:
    state_dir = common_git_dir / "alphaxiv-publish"
    _require_live_platform()
    try:
        with _directory_fd(common_git_dir) as parent:
            with contextlib.suppress(FileExistsError):
                os.mkdir(state_dir.name, mode=0o700, dir_fd=parent)
            with _directory_fd(state_dir) as fd:
                os.fchmod(fd, 0o700)
            os.fsync(parent)
    except OSError:
        raise Refusal("cannot secure publish state directory") from None
    return state_dir


def pending_receipt_path(common_git_dir: Path, manuscript_id: str, version: str) -> Path:
    state_dir = _state_dir_for_repo(common_git_dir)
    key_hash = hashlib.sha256(f"{manuscript_id}\x00{version}".encode("utf-8")).hexdigest()[:32]
    return state_dir / f"pending-{key_hash}.json"


@contextlib.contextmanager
def publish_lock(common_git_dir: Path) -> Iterator[Path]:
    """Serialize live publish attempts across processes with an exclusive non-blocking lock."""
    state_dir = _state_dir_for_repo(common_git_dir)
    lock_path = state_dir / "publish.lock"
    try:
        with _directory_fd(state_dir) as parent:
            _check_output_leaf(parent, lock_path)
            fd = os.open(lock_path.name, os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW | os.O_NONBLOCK,
                         0o600, dir_fd=parent)
    except OSError:
        raise Refusal("cannot open publish lock") from None
    try:
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            raise Refusal("publish lock path is not a regular file")
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise _PublicRefusal("another alphaXiv publish attempt is already in progress") from None
        yield state_dir
    finally:
        os.close(fd)


# ---- HTTP / JSON-RPC / upload transport ------------------------------------------------


def _validate_jsonrpc_reply(parsed: object, expected_id: object) -> dict:
    if not isinstance(parsed, dict):
        raise Refusal("unexpected non-object JSON-RPC response")
    if parsed.get("jsonrpc") != "2.0":
        raise Refusal("unexpected JSON-RPC protocol version in reply")
    if expected_id is None or type(parsed.get("id")) is not type(expected_id) or parsed["id"] != expected_id:
        raise Refusal("JSON-RPC response id does not match request id")
    has_result = "result" in parsed
    has_error = "error" in parsed
    if has_result == has_error or "method" in parsed:
        raise Refusal("ambiguous JSON-RPC response (must contain exactly one of result or error)")
    return parsed


def _read_reply(request: urllib.request.Request) -> bytes:
    """Bound every read. Do not propagate transport exceptions or server-controlled details."""
    attempt = _active.get()
    try:
        with OPENER.open(request, timeout=300) as response:
            if attempt:
                attempt.http(getattr(response, "status", None))
            data = response.read(MAX_RESPONSE_BYTES + 1)
    except Refusal as err:
        if str(err) in {f"refusing redirect {code}" for code in (301, 302, 303, 307, 308)}:
            raise
        raise Refusal("request refused") from None
    except urllib.error.HTTPError as err:
        if attempt:
            attempt.http(err.code)
            attempt.failure = "http"
        # HTTPError owns a response stream. Its finalizer can otherwise warn with
        # the server's reason phrase even though the diagnostic below is fixed.
        with contextlib.suppress(Exception):
            err.close()
        raise Refusal("HTTP request failed") from None
    except Exception as err:
        if attempt:
            wrapped = isinstance(err, urllib.error.URLError) and isinstance(err.reason, TimeoutError)
            attempt.failure = "timeout" if wrapped or isinstance(err, TimeoutError) else "transport"
        raise Refusal("request transport failed") from None
    if not isinstance(data, bytes) or len(data) > MAX_RESPONSE_BYTES:
        raise Refusal("invalid or oversized response")
    if attempt:
        attempt.received()
    return data


def post_json(url: str, payload: dict, key: str) -> dict:
    _validate_api_key(key)
    if not trusted_host(url):
        raise Refusal("untrusted API destination")
    expected_id = payload.get("id")
    request = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        method="POST",
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
            "User-Agent": USER_AGENT,
            "Accept": "application/json, text/event-stream",
            "MCP-Protocol-Version": PROTOCOL,
        },
    )
    try:
        text = _read_reply(request).decode("utf-8")
    except UnicodeDecodeError:
        raise Refusal("non-UTF-8 JSON-RPC response") from None

    stripped = text.lstrip()
    if stripped.startswith("{"):
        try:
            parsed = _strict_json_loads(stripped)
        except ValueError:
            raise Refusal("malformed JSON-RPC response") from None
        return _validate_jsonrpc_reply(parsed, expected_id)

    matches: list[dict] = []
    for block in re.split(r"\r?\n\r?\n", text):
        data_lines = [line[5:].lstrip() for line in block.splitlines() if line.startswith("data:")]
        if not data_lines:
            continue
        data = "\n".join(data_lines)
        try:
            parsed = _strict_json_loads(data)
        except ValueError:
            raise Refusal("malformed JSON-RPC SSE event") from None
        if not isinstance(parsed, dict):
            raise Refusal("invalid JSON-RPC SSE event")
        if parsed.get("id") == expected_id:
            matches.append(_validate_jsonrpc_reply(parsed, expected_id))
    if len(matches) == 1:
        return matches[0]
    if len(matches) > 1:
        raise Refusal("ambiguous multiple JSON-RPC responses")
    raise Refusal("no matching JSON-RPC response")


def tool(name: str, arguments: dict, key: str) -> str:
    request_id = str(uuid.uuid4())
    message = post_json(
        ENDPOINT,
        {
            "jsonrpc": "2.0",
            "id": request_id,
            "method": "tools/call",
            "params": {"name": name, "arguments": arguments},
        },
        key,
    )
    if not isinstance(message, dict) or "error" in message:
        raise Refusal("alphaXiv JSON-RPC error")
    result = message.get("result")
    if not isinstance(result, dict) or result.get("isError", False) is not False:
        raise Refusal("alphaXiv tool failed")
    content = result.get("content")
    if ("structuredContent" in result or not isinstance(content, list)
            or len(content) != 1 or not isinstance(content[0], dict)):
        raise Refusal("ambiguous alphaXiv tool content")
    part = content[0]
    if part.get("type", "text") != "text" or not isinstance(part.get("text"), str):
        raise Refusal("malformed alphaXiv tool content")
    return part["text"]


def parse_upload_command(instructions: str) -> tuple[str, dict[str, str], dict[str, str], str]:
    """From the server's text, return (url, headers, plain form fields, file field). Nothing is executed."""
    if not isinstance(instructions, str) or len(instructions) > 65536:
        raise Refusal("invalid upload instructions payload")
    text = re.sub(r"```[a-zA-Z]*", "\n", instructions)
    lines = text.splitlines()
    start = next((i for i, line in enumerate(lines) if re.match(r"\s*curl\s", line)), None)
    if start is None:
        raise Refusal("no upload command in server upload instructions")
    command = []
    for line in lines[start:]:
        command.append(line.rstrip().removesuffix("\\"))
        if not line.rstrip().endswith("\\"):
            break
    try:
        argv = shlex.split(" ".join(command))
    except ValueError:
        raise Refusal("cannot parse upload command") from None
    if not argv or argv[0] != "curl":
        raise Refusal("upload command must start with curl")

    urls: list[str] = []
    headers: dict[str, str] = {}
    fields: dict[str, str] = {}
    file_field = ""

    i = 1
    while i < len(argv):
        arg = argv[i]
        if arg in ("-X", "--request"):
            if i + 1 >= len(argv):
                raise Refusal("incomplete -X/--request option in upload command")
            method = argv[i + 1].upper()
            if method != "POST":
                raise Refusal("refusing unsupported upload HTTP method")
            i += 2
        elif arg in ("-H", "--header"):
            if i + 1 >= len(argv):
                raise Refusal("incomplete -H/--header option in upload command")
            value = argv[i + 1]
            name, sep, header_value = value.partition(":")
            if sep != ":":
                raise Refusal("malformed header in upload command")
            name = name.strip()
            header_value = header_value.strip()
            if any(ch in header_value for ch in ("\r", "\n", "\x00")) or len(header_value) > 2048:
                raise Refusal("refusing unsafe header value in upload command")
            lower_name = name.lower()
            if lower_name in ("authorization", "content-type"):
                pass  # never taken from server instructions
            elif FORWARDED_HEADER.fullmatch(name):
                headers[lower_name] = header_value
            # Any other non-allowlisted header is ignored and never forwarded.
            i += 2
        elif arg in ("-F", "--form"):
            if i + 1 >= len(argv):
                raise Refusal("incomplete -F/--form option in upload command")
            value = argv[i + 1]
            name, sep, field_value = value.partition("=")
            if sep != "=" or not re.fullmatch(r"[A-Za-z0-9_.\-\[\]]+", name):
                raise Refusal("unsafe form field name in upload command")
            if any(ch in field_value for ch in ("\r", "\n", "\x00")) or len(field_value) > 8192:
                raise Refusal("unsafe form field value in upload command")
            if field_value.startswith("@"):
                if not ALLOWED_FILE_FIELD.fullmatch(name):
                    raise Refusal("refusing unapproved upload file field")
                if file_field and file_field != name:
                    raise Refusal("ambiguous multiple file fields in upload command")
                file_field = name
            else:
                if not ALLOWED_FORM_FIELD.fullmatch(name):
                    raise Refusal("refusing unapproved upload form field")
                if len(fields) >= 32:
                    raise Refusal("too many form fields in upload command")
                fields[name] = field_value
            i += 2
        elif arg in BENIGN_CURL_FLAGS:
            i += 1
        elif arg.startswith("-"):
            raise Refusal("refusing unsupported curl option in upload command")
        elif re.match(r"https?://", arg, re.I):
            urls.append(arg)
            i += 1
        else:
            raise Refusal("unexpected argument in upload command")

    if len(urls) != 1:
        raise Refusal("expected one upload URL")
    url = urls[0]
    try:
        parts = urllib.parse.urlsplit(url)
        _ = parts.port
    except ValueError:
        raise Refusal("refusing upload URL with invalid port or syntax") from None
    if not allowed_upload_url(url):
        raise Refusal("refusing unapproved upload URL")
    return url, headers, fields, file_field or "file"


def upload(
    pdf: Path | bytes,
    key: str,
    *,
    pdf_bytes: bytes | None = None,
    filename: str | None = None,
) -> str:
    """Upload the verified PDF bytes using server instructions without leaking credentials."""
    _validate_api_key(key)
    if pdf_bytes is not None:
        data = bytes(pdf_bytes)
        upload_name = filename or (pdf.name if isinstance(pdf, Path) else "paper.pdf")
    elif isinstance(pdf, (bytes, bytearray)):
        data = bytes(pdf)
        upload_name = filename or "paper.pdf"
    else:
        data = _read_safe_direct_pdf(pdf)
        upload_name = filename or pdf.name
    if not data.startswith(b"%PDF-") or len(data) > MAX_PDF_BYTES:
        raise Refusal("upload payload is not a valid PDF under 50 MB")
    if not SAFE_FILENAME.fullmatch(upload_name):
        upload_name = "paper.pdf"

    instructions = tool("get_upload_instructions", {}, key)
    attempt = _active.get()
    if attempt and attempt.operation == "instructions_request":
        attempt.received()
    # Check both representations. Shell tokenization can remove backslashes or
    # concatenate separately quoted fragments of the same credential.
    if not isinstance(instructions, str) or len(instructions) > 65536:
        raise Refusal("invalid upload instructions payload")
    if _contains_credential(instructions, key):
        raise Refusal("refusing upload instructions containing credential material")
    url, extra, fields, file_field = parse_upload_command(instructions)

    # Refuse reflected credentials in ANY outbound upload URL, header, or form field before opening the socket.
    if _contains_credential(url, key):
        raise Refusal("refusing upload request: outbound URL contains credential material")
    for k, v in extra.items():
        if _contains_credential(k, key) or _contains_credential(v, key):
            raise Refusal("refusing upload request: outbound header contains credential material")
    for k, v in fields.items():
        if _contains_credential(k, key) or _contains_credential(v, key):
            raise Refusal("refusing upload request: outbound form field contains credential material")
    if _contains_credential(file_field, key):
        raise Refusal("refusing upload request: outbound file field contains credential material")

    headers = {
        "user-agent": USER_AGENT,
        **{k: v for k, v in extra.items() if k not in ("content-type", "authorization")},
    }
    if trusted_host(url):
        headers["authorization"] = f"Bearer {key}"  # the key goes only to alphaxiv.org hosts

    boundary = uuid.uuid4().hex
    body = b"".join(
        f"--{boundary}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}\r\n".encode("utf-8")
        for k, v in fields.items()
    )
    body += (
        f"--{boundary}\r\nContent-Disposition: form-data; name=\"{file_field}\"; filename=\"{upload_name}\"\r\n"
        "Content-Type: application/pdf\r\n\r\n"
    ).encode("utf-8") + data + f"\r\n--{boundary}--\r\n".encode("utf-8")
    headers["content-type"] = f"multipart/form-data; boundary={boundary}"

    try:
        request = urllib.request.Request(url, data=body, method="POST", headers=headers)
        if attempt:
            attempt.advance("instructions_decoded", "pdf_transfer")
        reply = _strict_json_loads(_read_reply(request).decode("utf-8"))
    except (ValueError, TypeError):
        raise Refusal("upload returned malformed reply") from None

    pdf_id = reply.get("pdfId") if isinstance(reply, dict) else None
    if (
        not isinstance(pdf_id, str)
        or not re.fullmatch(r"[0-9a-fA-F-]{8,64}", pdf_id)
        or _contains_credential(pdf_id, key)
    ):
        raise Refusal("unexpected upload reply (missing or invalid pdfId)")
    return pdf_id


# ---- Outcome parsing, single classification, and sanitized receipt construction --------


def parse_outcome(response: str) -> dict:
    """Strictly parse a top-level JSON object or a single unambiguous ```json fenced object."""
    try:
        _bounded_utf8(response)
    except ValueError:
        return {"raw": None}
    stripped = response.strip()
    if not stripped:
        return {"raw": response}
    if stripped.startswith("{") or stripped.startswith("[") or stripped.startswith('"'):
        try:
            value = _strict_json_loads(stripped)
            return value if isinstance(value, dict) else {"raw": response}
        except (json.JSONDecodeError, ValueError):
            return {"raw": response}

    if "```" in response:
        if response.count("```") != 2:
            return {"raw": response}
        before, block, after = response.split("```")
        lang, _, body = block.partition("\n")
        if lang.strip().lower() not in ("", "json") or any(ch in before + after for ch in "{}[]"):
            return {"raw": response}
        try:
            value = _strict_json_loads(body.strip())
            return value if isinstance(value, dict) else {"raw": response}
        except (json.JSONDecodeError, ValueError):
            return {"raw": response}

    # Do not extract embedded JSON objects out of arbitrary free-form or malformed text.
    return {"raw": response}


def classify_outcome(
    outcome: object,
    *,
    raw_text: str | None = None,
    call_error: BaseException | None = None,
    key: str = "",
) -> OutcomeClassification:
    """Classify the submission outcome once; drives both the sanitized receipt and exit status."""
    resp_hash = None
    if raw_text is not None:
        try:
            resp_hash = hashlib.sha256(_bounded_utf8(raw_text)).hexdigest()
        except ValueError as err:
            call_error = err
    if call_error is not None:
        return OutcomeClassification(
            kind="unknown",
            status=None,
            published=False,
            url=None,
            accepted=False,
            valid_json_object=False,
            submission_id=None,
            response_sha256=resp_hash,
            error_code="unclassified_response",
            refusal_message=UNKNOWN_MESSAGE,
        )

    if not isinstance(outcome, dict) or (set(outcome) == {"raw"} and "status" not in outcome):
        return OutcomeClassification(
            kind="ambiguous",
            status=None,
            published=False,
            url=None,
            accepted=False,
            valid_json_object=False,
            submission_id=None,
            response_sha256=resp_hash,
            error_code="non_object_or_unparseable",
            refusal_message=(
                "ambiguous alphaXiv response (expected unambiguous JSON object; "
                "do not resubmit blindly; check the account)"
            ),
        )

    raw_sub_id = outcome.get("submission_id")
    safe_sub_id = (
        raw_sub_id
        if (
            isinstance(raw_sub_id, str)
            and SAFE_SUBMISSION_ID.fullmatch(raw_sub_id)
            and not _contains_credential(raw_sub_id, key)
        )
        else None
    )

    raw_url = outcome.get("url")
    verified_url = (
        raw_url
        if (valid_public_url(raw_url) and re.fullmatch(r"https://[A-Za-z0-9.:/_~-]+", raw_url)
            and not _contains_credential(raw_url, key))
        else None
    )

    status = outcome.get("status")
    if not isinstance(status, str) or not status:
        return OutcomeClassification(
            kind="ambiguous",
            status=None,
            published=False,
            url=None,
            accepted=False,
            valid_json_object=True,
            submission_id=safe_sub_id,
            response_sha256=resp_hash,
            error_code="missing_or_invalid_status",
            refusal_message=(
                "ambiguous alphaXiv response (missing or non-string status; "
                "do not resubmit blindly; check the account)"
            ),
        )

    if status == "published":
        if verified_url is None:
            return OutcomeClassification(
                kind="ambiguous",
                status=None,
                published=False,
                url=None,
                accepted=False,
                valid_json_object=True,
                submission_id=safe_sub_id,
                response_sha256=resp_hash,
                error_code="published_without_verified_url",
                refusal_message=(
                    "ambiguous alphaXiv response (status='published' without a valid https alphaxiv.org URL; "
                    "do not treat as published; check the account)"
                ),
            )
        return OutcomeClassification(
            kind="published",
            status="published",
            published=True,
            url=verified_url,
            accepted=True,
            valid_json_object=True,
            submission_id=safe_sub_id,
            response_sha256=resp_hash,
            error_code=None,
            refusal_message=None,
        )

    if status == "in_review":
        return OutcomeClassification(
            kind="in_review",
            status="in_review",
            published=False,
            url=verified_url,
            accepted=True,
            valid_json_object=True,
            submission_id=safe_sub_id,
            response_sha256=resp_hash,
            error_code=None,
            refusal_message=None,
        )

    rejected = status == "rejected"
    return OutcomeClassification(
        kind="rejected" if rejected else "ambiguous",
        status=None,
        published=False,
        url=None,
        accepted=False,
        valid_json_object=True,
        submission_id=safe_sub_id,
        response_sha256=resp_hash,
        error_code="unexpected_status",
        refusal_message=(
            "alphaXiv reported rejection, reconcile before retrying" if rejected else
            "unresolved alphaXiv submission (unexpected status; "
            "do not resubmit blindly; check the account)"
        ),
    )


def build_result_record(
    meta: dict,
    paper_dir: Path,
    release: str,
    outcome: dict | None,
    *,
    classification: OutcomeClassification | None = None,
    release_commit: str | None = None,
    control_ref: str | None = None,
    control_commit: str | None = None,
    pdf_sha256: str | None = None,
    key: str = "",
) -> dict:
    """Construct a sanitized, deterministic audit receipt from one validated classification."""
    cls = classification if classification is not None else classify_outcome(outcome, key=key)
    record: dict[str, object] = {
        "id": meta["id"],
        "dir": paper_dir.name,
        "version": meta["version"],
        "release": release,
        "outcome": cls.kind,
        "status": cls.status,
        "published": cls.published,
        "url": cls.url,
        "response": {
            "valid_json_object": cls.valid_json_object,
            "status": cls.status,
            "has_verified_url": cls.url is not None,
            "submission_id": cls.submission_id,
            "sha256": cls.response_sha256,
            "error": cls.error_code,
        },
    }
    if release_commit is not None:
        record["release_commit"] = release_commit
    if control_ref is not None:
        record["control_ref"] = control_ref
    if control_commit is not None:
        record["control_commit"] = control_commit
    if pdf_sha256 is not None:
        record["pdf_sha256"] = pdf_sha256
    return record


def validate_outcome(outcome: dict, *, key: str = "") -> str:
    """Return 'published' or 'in_review', or raise Refusal on unresolved outcomes."""
    cls = classify_outcome(outcome, key=key)
    if not cls.accepted or cls.status not in ("published", "in_review"):
        raise Refusal(cls.refusal_message or "alphaXiv submission outcome refused")
    return cls.status


def _serialize_sanitized_json(record: dict, key: str) -> str:
    serialized = json.dumps(record, indent=2, ensure_ascii=False)
    if _contains_credential(serialized, key):
        raise Refusal("refusing to emit receipt containing credential material")
    return serialized


@dataclass
class _Attempt:
    path: Path
    key: str
    record: dict
    confirmed: str = "validation"
    operation: str = "instructions_request"
    status: int | None = None
    pdf_valid: bool = False
    publish_possible: bool = False
    failure: str | None = None
    storage_failure: bool = False
    result_tried: bool = False
    storage_operation: str | None = None

    def http(self, code: object) -> None:
        self.status = code if type(code) is int and 100 <= code <= 599 else None

    def text(self) -> str:
        diagnostic = {
            "confirmed": self.confirmed, "operation": self.operation,
            "failure": self.failure, "http_status": self.status,
            "pdf_id_valid": self.pdf_valid, "remote_action_possible": True,
            "publication_possible": self.publish_possible,
            "storage_failure": self.storage_failure,
        }
        return _serialize_sanitized_json(dict(self.record, diagnostic=diagnostic), self.key)

    def advance(self, confirmed: str, operation: str) -> None:
        self.confirmed, self.operation = confirmed, operation
        if operation in ("pdf_transfer", "publication_request"):
            self.status = None
        try:
            write_private_text(self.path, self.text() + "\n")
        except Refusal:
            self.storage_failure = True
            self.storage_operation = self.storage_operation or operation
            # Preserve the reply already in hand. All request intents and
            # the classified write remain mandatory.
            if operation not in ("reply_parse", "classification", "receipt_build"):
                raise _StorageRefusal("cannot persist private receipt") from None

    def received(self) -> None:
        confirmed, operation = {
            "instructions_request": ("instructions_reply", "instructions_decode"),
            "pdf_transfer": ("pdf_reply", "pdf_id_decode"),
            "publication_request": ("publication_reply", "reply_parse"),
        }[self.operation]
        self.advance(confirmed, operation)

    def failed(self, err: BaseException, result: Path | None) -> str:
        # Never revert a classified record, even if rename succeeded but sync failed.
        if isinstance(err, (KeyboardInterrupt, SystemExit)) and not isinstance(err, Refusal):
            self.failure = "interrupted"
        elif isinstance(err, _StorageRefusal) or (isinstance(err, Refusal) and self.operation == "result_write"):
            self.storage_failure = True
            self.failure = "storage"
        elif self.operation == "display":
            self.failure = "display"
        elif isinstance(err, TimeoutError):
            self.failure = "timeout"
        elif not self.failure:
            self.failure = "invalid_response" if isinstance(err, Refusal) else "internal"

        unknown = self.record["outcome"] == "pending"
        if unknown:
            self.record["outcome"] = "unknown"
            self.record["response"]["error"] = "unclassified_response"
        # A secondary copy is attempted at most once. Keep the interlock even
        # when the filesystem cannot accept another diagnostic.
        for path in (self.path, result):
            if path is None or (path == result and self.result_tried):
                continue
            try:
                write_private_text(path, self.text() + "\n", create_only=path != self.path)
            except Refusal:
                self.storage_failure = True
            except (KeyboardInterrupt, SystemExit):
                self.failure = "interrupted"
                break
            except Exception:
                self.failure = "internal"
                break
        message = UNKNOWN_MESSAGE if unknown else "reconcile before retrying"
        if self.storage_failure:
            message += " (receipt storage failure)"
            if self.storage_operation:
                message += f" (storage_operation={self.storage_operation})"
        if self.failure == "display":
            message += " (display failure)"
        if not unknown:
            message += f" (platform outcome: {self.record['outcome']})"
            if self.storage_failure:
                message += " (classification may not have been saved)"
        return f"{message} (operation={self.operation}, failure={self.failure})"


# Bind the nested HTTP decoder to this attempt only. Standalone helper calls
# have no journal and retain their original signatures.
_active: ContextVar[_Attempt | None] = ContextVar("attempt", default=None)


class _Parser(argparse.ArgumentParser):
    def error(self, message):
        raise Refusal("invalid publisher arguments") from None


def main(argv: list[str] | None = None) -> None:
    parser = _Parser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter,
                     allow_abbrev=False)
    parser.add_argument("paper", help="manuscript directory, for example papers/06-multiplicative-lambert")
    parser.add_argument(
        "--root",
        type=Path,
        help="repository or clean local release snapshot root (default: repository root)",
    )
    parser.add_argument("--publish", action="store_true", help="upload and submit (default: dry run)")
    parser.add_argument("--release", help="approved release tag; required with --publish")
    parser.add_argument(
        "--control-ref",
        help=f"ref holding the submission state (publish default {DEFAULT_CONTROL_REF})",
    )
    parser.add_argument("--result", type=Path, help="create a new private JSON receipt")
    args = parser.parse_args(argv)
    if args.publish:
        _require_live_platform()

    root: Path | None = None
    if args.root is not None:
        root = canonical_root(args.root)
    base = root if root is not None else canonical_root(None)
    paper_dir = resolve_paper_dir(args.paper, root=root)
    control_ref = args.control_ref or (DEFAULT_CONTROL_REF if args.publish else None)

    if not args.publish:
        pinned_control: str | None = None
        if control_ref is not None:
            verify_git_repo(root)
            if not valid_control_ref(control_ref):
                raise Refusal(
                    f"invalid control ref {control_ref!r} "
                    "(expected full ref under refs/heads/, refs/remotes/, or refs/tags/)"
                )
            pinned_control = resolve_commit_ref(control_ref, root=root)
            if not pinned_control:
                raise Refusal(f"the control ref {control_ref} is not available; fetch the default branch first")
        meta, sub = load_inputs(paper_dir, pinned_control, root=root)
        record_entry = find_record(meta["id"], pinned_control, root=root, require_present=pinned_control is not None)
        request, confirmed = build_request(
            meta, sub, pinned_control, root=root, record=record_entry, record_loaded=True
        )
        pdf, _, _ = verify_pdf_bytes(paper_dir, None, root=root)
        summary = {
            "manuscript": meta["id"],
            "version": meta["version"],
            "pdf": _safe_relative_posix(pdf, base),
            "submission_state": control_ref or "working tree",
            "owner_confirmed": confirmed,
            "publish_paper": request,
        }
        if root is not None:
            summary["root"] = str(base)
        print(json.dumps(summary, indent=2, ensure_ascii=False))
        if not confirmed:
            print("Warning: the owner has not confirmed this disclosure; publishing would be refused.", file=sys.stderr)
        print("Dry run: nothing was sent to alphaXiv.", file=sys.stderr)
        return

    # ---- Guarded --publish flow --------------------------------------------------------
    _, _, common_git_dir = verify_git_repo(root)
    if not args.release:
        raise _PublicRefusal("--publish requires --release <approved tag>")
    if control_ref is None or not valid_control_ref(control_ref):
        raise Refusal(
            f"invalid control ref {control_ref!r} "
            "(expected full ref under refs/heads/, refs/remotes/, or refs/tags/)"
        )

    # Validate manifest release name early so wrong/malformed --release produces an immediate clear refusal.
    wt_manifest = read_toml("papers/manifest.toml", root=root, allow_missing=False)
    wt_approved = wt_manifest.get("release")
    if not valid_release_tag(args.release) or args.release != wt_approved:
        raise _PublicRefusal("requested tag is not the approved release")

    # Pin both release commit and control commit ONCE.
    release_commit = resolve_commit_ref(f"refs/tags/{args.release}", root=root)
    if not release_commit:
        raise _PublicRefusal("the release tag does not exist in this clone")
    control_commit = resolve_commit_ref(control_ref, root=root)
    if not control_commit:
        raise Refusal(f"the control ref {control_ref} is not available; fetch the default branch first")

    # Verify HEAD and clean working tree (including ignored files under papers/).
    head = _git(root, "rev-parse", "HEAD").strip()
    if head != release_commit:
        raise _PublicRefusal("the checkout is not the commit tagged for release")
    if _git(root, "status", "--porcelain", "--untracked-files=no").strip():
        raise _PublicRefusal("the working tree has uncommitted changes")
    if _git(root, "status", "--porcelain", "--untracked-files=all", "--ignored=matching", "--", "papers").strip():
        raise _PublicRefusal("papers/ has untracked or uncommitted files (including ignored files)")

    # Bind ALL release inputs strictly to the single pinned release commit (and verify working-tree consistency).
    rel_dir = _safe_relative_posix(paper_dir, base)
    pinned_manifest_bytes = read_pinned_blob(release_commit, "papers/manifest.toml", root=root, max_bytes=MAX_TEXT_BYTES)
    wt_manifest_bytes = _read_safe_file_bytes(base, "papers/manifest.toml", max_bytes=MAX_TEXT_BYTES)
    if not _text_bytes_match(wt_manifest_bytes, pinned_manifest_bytes):
        raise Refusal("papers/manifest.toml does not match the pinned release commit")
    pinned_manifest = _parse_toml_bytes(pinned_manifest_bytes, f"papers/manifest.toml at {release_commit[:12]}")

    pinned_meta_bytes = read_pinned_blob(
        release_commit, f"{rel_dir}/metadata.toml", root=root, max_bytes=MAX_TEXT_BYTES
    )
    wt_meta_bytes = _read_safe_file_bytes(base, f"{rel_dir}/metadata.toml", max_bytes=MAX_TEXT_BYTES)
    if not _text_bytes_match(wt_meta_bytes, pinned_meta_bytes):
        raise Refusal(f"{rel_dir}/metadata.toml does not match the pinned release commit")
    meta = _validate_metadata(
        _parse_toml_bytes(pinned_meta_bytes, f"{rel_dir}/metadata.toml at {release_commit[:12]}"),
        rel_dir,
    )
    validate_manifest_entry(pinned_manifest, args.release, paper_dir.name, meta)

    # Bind ALL control inputs strictly to the single pinned control commit.
    pinned_sub_bytes = read_pinned_blob(
        control_commit,
        f"{rel_dir}/submission/alphaxiv.toml",
        root=root,
        max_bytes=MAX_TEXT_BYTES,
        allow_missing=True,
    )
    if not pinned_sub_bytes:
        raise Refusal(f"{rel_dir}/submission/alphaxiv.toml is missing at {control_ref}")
    sub = _parse_toml_bytes(pinned_sub_bytes, f"{rel_dir}/submission/alphaxiv.toml at {control_commit[:12]}")
    record_entry = find_record(meta["id"], control_commit, root=root, require_present=True)
    request, confirmed = build_request(
        meta, sub, control_commit, root=root, record=record_entry, record_loaded=True
    )
    if not confirmed:
        raise _PublicRefusal("the owner has not confirmed this disclosure")
    if record_entry is not None:
        if any(entry["version"] == meta["version"] for entry in record_entry["versions"]):
            raise _PublicRefusal("this version is already recorded on alphaXiv")

    # Verify PDF bytes strictly against pinned release commit blob + SHA256SUMS; hold exact bytes in memory.
    pdf, verified_pdf_bytes, pdf_sha256 = verify_pdf_bytes(paper_dir, release_commit, root=root)

    key = _validate_api_key(os.environ.get("ALPHAXIV_API_KEY", ""))
    if args.result is not None:
        try:
            _validate_private_output_path(args.result)
        except (Refusal, OSError, ValueError):
            raise _PublicRefusal("result destination is unavailable or unsafe") from None
        if args.result.absolute().is_relative_to(common_git_dir):
            raise _PublicRefusal("result destination must be outside Git state")

    with publish_lock(common_git_dir):
        pending_file = pending_receipt_path(common_git_dir, meta["id"], meta["version"])
        if pending_file.exists() or _is_link_or_reparse(pending_file):
            raise _PublicRefusal(
                "an unreconciled pending submission receipt exists, reconcile before retrying"
            )

        # This first record doubles as the durable intent for requesting instructions.
        pending_record = {
            "id": meta["id"],
            "dir": paper_dir.name,
            "version": meta["version"],
            "release": args.release,
            "release_commit": release_commit,
            "control_ref": control_ref,
            "control_commit": control_commit,
            "pdf_sha256": pdf_sha256,
            "outcome": "pending",
            "status": None,
            "published": False,
            "url": None,
            "response": {
                "valid_json_object": False,
                "status": None,
                "has_verified_url": False,
                "submission_id": None,
                "sha256": None,
                "error": "submission_in_progress",
            },
        }
        attempt = _Attempt(pending_file, key, pending_record)
        try:
            write_private_text(pending_file, attempt.text() + "\n", create_only=True)
        except BaseException:
            raise _PublicRefusal("cannot persist pending receipt, no request sent by this invocation") from None

        token = _active.set(attempt)
        try:
            request["pdf_id"] = upload(pdf, key, pdf_bytes=verified_pdf_bytes, filename=pdf.name)
            attempt.pdf_valid = True
            attempt.publish_possible = True
            attempt.advance("pdf_id_valid", "publication_request")
            raw_reply = tool("publish_paper", request, key)
            if attempt.operation == "publication_request":
                attempt.received()
            parsed = parse_outcome(raw_reply)
            attempt.advance("reply_parsed", "classification")
            classification = classify_outcome(parsed, raw_text=raw_reply, key=key)
            attempt.advance("classified", "receipt_build")
            record = build_result_record(
                meta, paper_dir, args.release, parsed, classification=classification,
                release_commit=release_commit, control_ref=control_ref, control_commit=control_commit,
                pdf_sha256=pdf_sha256, key=key,
            )
            attempt.record = record
            attempt.advance("classified", "durable_write")
            if args.result is not None:
                attempt.advance("durable_write", "result_write")
                copy_text = attempt.text() + "\n"
                attempt.result_tried = True
                write_private_text(args.result, copy_text, create_only=True)
            attempt.advance("result_write" if args.result else "durable_write", "display")
            print(attempt.text(), flush=True)
            if classification.kind == "in_review":
                print(
                    "Note: alphaXiv placed the submission in_review (not published), "
                    "check the account before taking further action.",
                    file=sys.stderr, flush=True,
                )
            attempt.advance("display", "complete")
            if attempt.storage_failure:
                raise _StorageRefusal("cannot persist private receipt")
        except BaseException as err:
            message = attempt.failed(err, args.result)
        else:
            message = None
        finally:
            _active.reset(token)
        if message:
            raise _PublicRefusal(message)
        if not classification.accepted:
            raise _PublicRefusal(classification.refusal_message or "alphaXiv submission outcome refused")


def _cli(argv: list[str]) -> None:
    if "--publish" not in argv:
        return main(argv)
    # Library validation errors may contain caller-supplied paths and refs.
    # Only fixed attempt diagnostics cross the live command-line boundary.
    try:
        main(argv)
    except _PublicRefusal:
        raise
    except Refusal:
        message = "publisher validation or local guard failed, check pending state before retrying"
    except (Exception, KeyboardInterrupt):
        message = "local publisher failure, reconcile any pending attempt before retrying"
    else:
        return
    raise Refusal(message)


if __name__ == "__main__":
    _cli(sys.argv[1:])
