"""Content-addressed verification receipts and full-gate baselines."""

from __future__ import annotations

from datetime import datetime, timezone
import hashlib
from importlib import metadata, util
import json
import os
from pathlib import Path
import platform
import re
import shutil
import stat
import subprocess
import sys
import tempfile

from . import SCHEMA_VERSION
from .graph import TOOLCHAIN_FILES


VERIFIER_FILES = ("Audit.lean", "scripts/readme_theorems.lean", "scripts/verify.sh", "scripts/verify_tiers.py")
_HEX = re.compile(r"[0-9a-f]{64}")
_GIT_OID = re.compile(r"[0-9a-f]{40}(?:[0-9a-f]{24})?")


def digest_json(value) -> str:
    data = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True, allow_nan=False)
    return hashlib.sha256(data.encode("ascii")).hexdigest()


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds")


def _valid_timestamp(value) -> bool:
    try:
        return isinstance(value, str) and datetime.fromisoformat(value).utcoffset() == timezone.utc.utcoffset(None)
    except ValueError:
        return False


def git(root: Path, *args: str, required: bool = True) -> str | None:
    result = subprocess.run(("git", "-C", str(root), *args), capture_output=True, encoding="utf-8",
                            errors="surrogateescape", env={**os.environ, "GIT_OPTIONAL_LOCKS": "0"})
    if result.returncode:
        if required:
            raise ValueError(f"git {' '.join(args)} failed: {result.stderr.strip()}")
        return None
    return result.stdout


def git_commit(root: Path, ref: str) -> str | None:
    value = git(root, "rev-parse", "--verify", "--end-of-options", f"{ref}^{{commit}}", required=False)
    return value.strip() if value else None


def lean_version(root: Path) -> str:
    try:
        result = subprocess.run(("lean", "--version"), cwd=root, capture_output=True,
                                encoding="utf-8", errors="replace", timeout=15)
    except FileNotFoundError:
        return "lean-unavailable"
    except subprocess.TimeoutExpired as error:
        raise ValueError("lean --version timed out") from error
    if result.returncode:
        return f"lean-version-error ({result.returncode})\n{result.stdout}{result.stderr}"
    return result.stdout + result.stderr


class Fingerprints:
    def __init__(self, root: Path, *, lean: str | None = None, python=None):
        self.root = root
        self.hashes: dict[str, str | None] = {}
        self.tools = {
            "configuration": self.files(TOOLCHAIN_FILES),
            "lean_version": lean if lean is not None else lean_version(root),
            "python_version": list(sys.version_info) if python is None else list(python),
            "python_implementation": sys.implementation.name,
            "os": platform.system(), "machine": platform.machine(), "os_release": platform.release(),
        }
        self.verifiers = self.files((*VERIFIER_FILES, *(path.relative_to(root).as_posix()
                                     for path in (root / "scripts/verification").glob("*.py"))))
        # These variables can change the resolved toolchain, imports, or checker behavior.
        self.environment = {key: value for key, value in os.environ.items() if
                            key in {"PATH", "LANG", "TZ"} or key.startswith(("LEAN", "LAKE", "ELAN",
                            "PYTHON", "NORMALITY_", "LC_", "GIT_"))}
        self.toolchain_fingerprint = digest_json(self.tools)
        self.verifier_fingerprint = digest_json(self.verifiers)
        self._history = None
        self._external_versions: dict[str, str | None] = {}

    def files(self, paths) -> list[list[str | None]]:
        paths = set(paths)
        for path in sorted(paths - self.hashes.keys()):
            try:
                with (self.root / path).open("rb") as stream:
                    self.hashes[path] = hashlib.file_digest(stream, "sha256").hexdigest()
            except FileNotFoundError:
                self.hashes[path] = None
        return [[path, self.hashes[path]] for path in sorted(paths)]

    def history(self) -> dict:
        if self._history is None:
            shallow_path = git(self.root, "rev-parse", "--git-path", "shallow", required=False)
            tags = git(self.root, "show-ref", "--tags", "--dereference", required=False)
            pdfinfo = shutil.which("pdfinfo")
            self._history = {"head": git_commit(self.root, "HEAD"), "tags": sorted((tags or "").splitlines()),
                             "shallow": (self.root / shallow_path.strip()).read_text(encoding="ascii")
                             if shallow_path and (self.root / shallow_path.strip()).is_file() else None,
                             "pdfinfo": self.files([str(Path(pdfinfo).resolve())]) if pdfinfo else None}
        return self._history

    def payload(self, check) -> dict:
        return {
            "schema_version": SCHEMA_VERSION,
            "check_id": check.id,
            "check_spec": {"kind": check.kind, "target": check.target, "command": list(check.command),
                           "environment": dict(check.env), "stdin": check.stdin,
                           "working_directory": check.cwd, "dependencies": list(check.requires),
                           "exclusive": check.exclusive, "timeout_seconds": check.timeout,
                           "external_versions": self.external_versions(check.external_requirements)},
            "direct_sources": self.files(check.sources),
            "transitive_dependencies": self.files(set(check.inputs) - set(check.sources)),
            "toolchain": self.tools,
            "verifiers": self.verifiers,
            "build_environment_sha256": digest_json(self.environment),
            "git_history": self.history() if check.git_sensitive else None,
        }

    def external_versions(self, packages) -> dict[str, str | None]:
        for package in packages:
            if package not in self._external_versions:
                try:
                    self._external_versions[package] = (
                        metadata.version(package) if util.find_spec(package) is not None else None)
                except metadata.PackageNotFoundError as error:
                    raise ValueError(f"cannot determine the installed version of {package}") from error
        return {package: self._external_versions[package] for package in packages}

    def unchanged(self) -> bool:
        """Check the inputs again before publishing successful receipts."""
        old_files = self.hashes.copy()
        self.hashes.clear()
        self.files(old_files)
        old_history, self._history = self._history, None
        old_external, self._external_versions = self._external_versions, {}
        return (self.hashes == old_files and (old_history is None or self.history() == old_history)
                and self.external_versions(old_external) == old_external)


def read_json(path: Path) -> dict | None:
    try:
        with path.open(encoding="utf-8") as stream:
            value = json.load(stream)
        return value if isinstance(value, dict) else None
    except (OSError, ValueError, RecursionError):
        return None


def write_json(path: Path, value: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="\n",
                                         dir=path.parent, delete=False) as stream:
            temporary = Path(stream.name)
            json.dump(value, stream, sort_keys=True, ensure_ascii=True, allow_nan=False)
            stream.write("\n")
        temporary.replace(path)
    finally:
        if "temporary" in locals():
            temporary.unlink(missing_ok=True)


def checked_record(record: dict | None, digest_field: str) -> dict | None:
    if not record or type(record.get("schema_version")) is not int or record["schema_version"] != SCHEMA_VERSION:
        return None
    try:
        payload = {name: value for name, value in record.items() if name != digest_field}
        if record.get(digest_field) == digest_json(payload):
            return record
    except (TypeError, ValueError, RecursionError):
        pass
    return None


class ReceiptStore:
    def __init__(self, path: Path):
        self.path = path

    def receipt_path(self, check_id: str, key: str) -> Path:
        safe_id = re.sub(r"[^\w.-]", "_", check_id, flags=re.ASCII)[:100]
        return self.path / "receipts" / f"{safe_id}-{digest_json(check_id)[:12]}" / f"{key}.json"

    def get(self, check_id: str, key: str, payload: dict) -> dict | None:
        receipt = checked_record(read_json(self.receipt_path(check_id, key)), "receipt_sha256")
        if (receipt and receipt.get("status") == "pass" and receipt.get("check_id") == check_id
                and receipt.get("cache_key") == key and receipt.get("payload_sha256") == key
                and receipt.get("payload") == payload and digest_json(receipt["payload"]) == key
                and _valid_timestamp(receipt.get("timestamp_utc")) and "baseline" in receipt
                and (receipt["baseline"] is None or (isinstance(receipt["baseline"], str)
                                                      and _GIT_OID.fullmatch(receipt["baseline"])))):
            return receipt
        return None

    def put(self, check_id: str, key: str, payload: dict, baseline: str | None, timing: dict) -> None:
        record = {"schema_version": SCHEMA_VERSION, "status": "pass", "check_id": check_id,
                  "cache_key": key, "payload_sha256": digest_json(payload), "payload": payload,
                  "timestamp_utc": now(), "baseline": baseline, "timing": timing}
        write_json(self.receipt_path(check_id, key), {**record, "receipt_sha256": digest_json(record)})

    def baseline(self) -> dict | None:
        record = checked_record(read_json(self.path / "baselines/latest.json"), "baseline_sha256")
        if record and record.get("tier") == "full" and record.get("status") == "pass":
            checks = record.get("checks")
            if (isinstance(checks, dict) and checks and len(checks) == record.get("check_count")
                    and all(isinstance(key, str) and _HEX.fullmatch(key) for key in checks.values())
                    and all(isinstance(record.get(field), str) and _GIT_OID.fullmatch(record[field])
                            for field in ("commit_sha", "tree_sha"))
                    and all(isinstance(record.get(field), str) and _HEX.fullmatch(record[field])
                            for field in ("toolchain_fingerprint", "verifier_fingerprint"))
                    and _valid_timestamp(record.get("timestamp_utc"))):
                return record
        return None

    def put_baseline(self, commit: str, tree: str, fingerprints: Fingerprints, checks: dict) -> dict:
        record = {"schema_version": SCHEMA_VERSION, "tier": "full", "status": "pass",
                  "commit_sha": commit, "tree_sha": tree, "timestamp_utc": now(),
                  "toolchain_fingerprint": fingerprints.toolchain_fingerprint,
                  "verifier_fingerprint": fingerprints.verifier_fingerprint,
                  "check_count": len(checks), "checks": checks}
        record["baseline_sha256"] = digest_json(record)
        write_json(self.path / "baselines/latest.json", record)
        return record

    def clear(self) -> None:
        def is_link(path):
            info = path.lstat()
            return stat.S_ISLNK(info.st_mode) or bool(getattr(info, "st_file_attributes", 0)
                                                      & stat.FILE_ATTRIBUTE_REPARSE_POINT)

        roots = [self.path / name for name in ("receipts", "baselines")]
        for folder in roots:
            if not folder.exists() and not folder.is_symlink():
                continue
            if is_link(folder):
                raise ValueError(f"cache directory is a filesystem link: {folder}")
            if folder.is_dir() and any(is_link(child) for child in folder.rglob("*")):
                raise ValueError(f"cache directory contains a filesystem link: {folder}")
        for folder in roots:
            if folder.is_dir():
                shutil.rmtree(folder)
