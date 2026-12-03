"""Read sealed engine snapshots and reconstruct handoff evidence locally."""

from collections import Counter
from contextlib import closing
import os
from pathlib import Path
import re
import sqlite3
import tempfile

import representation_synthesis as toolbox

from .math_adapters import Rejected, Unsupported
from .migration import SCHEMA_VERSION, schema_version
from .search import Domain
from .sqlite_access import checkpoint, connect, retry, snapshot as read_transaction
from .verifier import PHASE44_CHECKPOINT_CHECKER, SCHEMA, certify, certify_recorded, decode, digest, encode, source_record

BASELINE_CHECKER = "e102b9369c696d69904115fc5ee9c8c920a31a9964c9077bd291b85d3416f982"
BASELINE_ADAPTERS = {"rational-log", "gaussian-arctangent", "quadratic-l-value", "quadratic-digit-law"}


def readonly(path, *, sealed=False):
    path = Path(path).resolve(strict=True)
    if sealed:
        wal = Path(str(path) + "-wal")
        try:
            wal_size = wal.stat().st_size
        except FileNotFoundError:
            wal_size = 0
        if wal_size:
            raise ValueError("ingest requires a sealed snapshot without SQLite journal sidecars; use snapshot to capture the WAL")
        if any(Path(str(path) + suffix).exists() for suffix in ("-journal", "-shm")):
            raise ValueError("ingest requires a sealed snapshot without SQLite journal sidecars")
    return connect(path, mode="ro", immutable=sealed)


def export_snapshot(source, destination):
    """SQLite online backup with atomic, no-clobber publication of the output file."""
    destination = Path(destination)
    if destination.exists() or destination.is_symlink():
        raise FileExistsError(destination)
    with closing(readonly(source)) as db:
        wal = db.execute("PRAGMA journal_mode").fetchone()[0] == "wal"
        with tempfile.TemporaryDirectory(dir=destination.parent) as directory:
            path = Path(directory) / "snapshot"
            with closing(connect(path)) as snapshot:
                def backup_progress(status, remaining, total):
                    if status in (sqlite3.SQLITE_BUSY, sqlite3.SQLITE_LOCKED):
                        raise sqlite3.OperationalError("source snapshot backup is busy")

                retry(db.backup, snapshot, pages=-1, progress=backup_progress)
                snapshot.execute("PRAGMA journal_mode = DELETE")
            os.link(path, destination)
    if wal:
        try:
            with closing(connect(source, mode="rw")) as db:
                checkpoint(db)
        except (OSError, sqlite3.Error):
            # The published DELETE snapshot includes committed frames independently.
            pass


def validate_source(source):
    toolbox.fields(source, "revision dirty_scripts checker_sha256",
                   required="revision dirty_scripts checker_sha256")
    if (not re.fullmatch(r"[0-9a-f]{40,64}", source["revision"])
            or not re.fullmatch(r"[0-9a-f]{64}", source["checker_sha256"])
            or type(source["dirty_scripts"]) is not bool):
        raise ValueError("malformed source revision or checker fingerprint")


def reverify(original, key, adapter, job_source, source):
    toolbox.fields(original, "schema id adapter source_revision input reproduce result",
                   required="schema id adapter source_revision input reproduce result")
    previous = original["source_revision"]
    validate_source(previous)
    checker = previous["checker_sha256"]
    if checker != job_source["checker_sha256"]:
        raise ValueError("candidate and source job use different checker fingerprints")
    if (type(original["schema"]) is not int or original["schema"] != SCHEMA
            or adapter != original["adapter"] or key != original["id"]
            or key != digest([adapter, original["input"], checker])):
        raise ValueError("candidate ID, adapter or schema disagrees with the source row")
    legacy = checker == BASELINE_CHECKER and adapter in BASELINE_ADAPTERS
    if not legacy and checker not in {source["checker_sha256"], PHASE44_CHECKPOINT_CHECKER}:
        raise Unsupported("unrecognized source checker")
    if checker == PHASE44_CHECKPOINT_CHECKER:
        expected = certify_recorded(adapter, original["input"], previous)
    else:
        expected = certify(adapter, original["input"], previous)
    if not legacy and encode(expected) != encode(original):
        raise ValueError("certificate differs from exact replay")
    if expected["result"]["status"] == "mathematical_rejection":
        raise Rejected("exact replay rejected the identity or witness")
    # Reissue using current provenance. Old claims, including old objective scores,
    # never flow into the new result or frontier.
    if checker == PHASE44_CHECKPOINT_CHECKER:
        expected = certify(adapter, original["input"], source)
    else:
        expected["source_revision"] = source
        expected["id"] = digest([adapter, expected["input"], source["checker_sha256"]])
    return expected, legacy


def ingest_snapshot(snapshot_path, destination, *, job_id=None, limit=10):
    if Path(snapshot_path).samefile(destination.path):
        raise ValueError("snapshot and destination database must be separate files")
    source = source_record()
    with closing(readonly(snapshot_path, sealed=True)) as snapshot, read_transaction(snapshot):
        version = schema_version(snapshot)
        if not 1 <= version <= SCHEMA_VERSION:
            raise ValueError("unsupported snapshot schema")
        if snapshot.execute("PRAGMA quick_check").fetchall() != [("ok",)]:
            raise ValueError("snapshot failed SQLite integrity checks")
        if snapshot.execute("PRAGMA foreign_key_check").fetchone() is not None:
            raise ValueError("snapshot foreign keys are inconsistent")
        jobs = snapshot.execute("""
            SELECT id, config, source, total, cursor FROM jobs
            WHERE (? IS NULL OR id = ?) ORDER BY id
            """, (job_id, job_id)).fetchall()
        if job_id is not None and not jobs:
            raise ValueError("unknown snapshot job")
        report = dict(snapshot_schema=version, checker=source, jobs=[], highlights=[])
        counts = Counter()
        for key, config_text, source_text, total, cursor in jobs:
            config, job_source = decode(config_text), decode(source_text)
            toolbox.validate_exact_input(config)
            validate_source(job_source)
            if Domain(config).count != total:
                raise ValueError("snapshot job total differs from its recorded configuration")
            report["jobs"].append(dict(job=key, config_sha256=digest(config), source=job_source,
                                       completed_work_units=cursor, total=total))
        for (key, config_text, source_text, _, _), job in zip(jobs, report["jobs"]):
            job_source = job["source"]
            origin = digest([key, job["config_sha256"], job_source])
            rows = snapshot.execute("""
                SELECT c.id, c.adapter, c.certificate FROM job_candidates j
                JOIN candidates c ON c.id=j.candidate WHERE j.job=? ORDER BY c.id
                """, (key,))
            for old_id, adapter, certificate_text in rows:
                try:
                    original = decode(certificate_text)
                    renewed, legacy = reverify(original, old_id, adapter, job_source, source)
                except (ValueError, TypeError, KeyError, ZeroDivisionError) as error:
                    counts["rejected"] += 1
                    if len(report["highlights"]) < limit:
                        report["highlights"].append(dict(original_id=old_id, status="rejected", reason=str(error)))
                    continue
                original_digest = digest(original)
                destination.begin_publish()
                with destination.db:
                    receipt = destination.db.execute("""
                        SELECT original_digest FROM ingested_candidates WHERE source=? AND original_id=?
                        """, (origin, old_id)).fetchone()
                    if receipt is not None and receipt[0] != original_digest:
                        raise ValueError("source certificate changed since its first import")
                    destination.db.execute("INSERT OR IGNORE INTO ingestion_sources VALUES(?,?,?,?,?)",
                                           (origin, key, encode(config), encode(job_source), version))
                    fresh, entered, evicted = destination.add_candidate(renewed)
                    counts["records_replayed"] += 1
                    category = "rebuilt_from_baseline" if legacy else (
                        "compatible_checker_replays" if job_source["checker_sha256"] == PHASE44_CHECKPOINT_CHECKER
                        else "same_checker_replays")
                    counts[category] += 1
                    counts["new_candidates" if fresh else "duplicate_candidates"] += 1
                    counts["frontier_memberships_added"] += entered
                    counts["frontier_memberships_displaced"] += evicted
                    destination.db.execute("INSERT OR IGNORE INTO ingested_candidates VALUES(?,?,?,?,?)",
                                           (origin, old_id, original_digest, encode(original["source_revision"]),
                                            renewed["id"]))
                    result = renewed["result"]
                    if len(report["highlights"]) < limit and (fresh or receipt is None):
                        report["highlights"].append(dict(
                            original_id=old_id, candidate=renewed["id"], adapter=adapter,
                            status=result["status"], evidence=result["mathematical_evidence"],
                            theorem_ids=result["theorem_ids"], missing_hypotheses=result["missing_hypotheses"],
                        ))
        report["counts"] = dict(counts)
        return report
