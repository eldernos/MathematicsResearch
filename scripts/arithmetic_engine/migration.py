"""Versioned and reversible changes to the offline engine's SQLite store."""

from pathlib import Path
import json

SCHEMA_VERSION = 4
TABLES = ("jobs", "candidates", "job_candidates", "frontier")
PROVENANCE = (
    """CREATE TABLE ingestion_sources (
        id TEXT PRIMARY KEY,
        job_id TEXT NOT NULL,
        config TEXT NOT NULL,
        source TEXT NOT NULL,
        snapshot_schema INTEGER NOT NULL
    )""",
    """CREATE TABLE ingested_candidates (
        source TEXT NOT NULL REFERENCES ingestion_sources(id),
        original_id TEXT NOT NULL,
        original_digest TEXT NOT NULL,
        original_source TEXT NOT NULL,
        candidate TEXT NOT NULL REFERENCES candidates(id),
        PRIMARY KEY (source, original_id)
    )""",
)


def schema_version(db):
    return db.execute("PRAGMA user_version").fetchone()[0]


def migrate(db):
    """Initialize or upgrade with schema changes and version in the same transaction."""
    version = schema_version(db)
    if version == SCHEMA_VERSION:
        return
    db.execute("BEGIN IMMEDIATE")
    with db:
        version = schema_version(db)
        original = version
        if version == SCHEMA_VERSION:
            return None
        sql = Path(__file__).with_name("schema.sql").read_text(encoding="utf-8")
        sql, receipts = sql.split("-- Candidate receipts (schema 4).", 1)
        base, operational = sql.split("-- Operational state (schema 3). Original checkpoint rows retain their legacy shape.", 1)
        if version == 0:
            if db.execute("SELECT 1 FROM sqlite_schema WHERE type='table'").fetchone():
                raise ValueError("refusing to initialize a populated unversioned database")
            for statement in base.split(";"):
                if statement.strip():
                    db.execute(statement)
            version = 1
        if version == 1:
            for table in TABLES:
                db.execute(f"SELECT * FROM {table} LIMIT 0")
            for statement in PROVENANCE:
                db.execute(statement)
            version = 2
        if version == 2:
            for statement in operational.split(";"):
                if statement.strip():
                    db.execute(statement)
            version = 3
        if version == 3:
            for statement in receipts.split(";"):
                if statement.strip():
                    db.execute(statement)
            db.execute(f"PRAGMA user_version = {SCHEMA_VERSION}")
        elif version != SCHEMA_VERSION:
            raise ValueError("unsupported database schema")
    return original


def rollback(db, target=1):
    """Downgrade atomically when the target can represent the committed checkpoint."""
    db.execute("BEGIN IMMEDIATE")
    with db:
        version = schema_version(db)
        if target not in (1, 2, 3) or not target < version <= SCHEMA_VERSION:
            raise ValueError("rollback requires a newer supported database schema")
        if version == 4:
            if (db.execute("SELECT 1 FROM job_runtime WHERE status='running'").fetchone()
                    or db.execute("SELECT 1 FROM incomplete_evaluations WHERE retry_status <> 'resolved'").fetchone()):
                raise ValueError("rollback requires stopped coordinators and resolved candidate receipts")
            db.execute("DROP TABLE incomplete_evaluations")
        if version >= 3 and target < 3:
            if (db.execute("SELECT 1 FROM job_runtime WHERE sub_offset <> '0' OR status='running'").fetchone()
                    or db.execute("SELECT 1 FROM deferred_evaluations LIMIT 1").fetchone()):
                raise ValueError("rollback requires stopped coordinators, whole work-unit checkpoints, and no deferred receipts")
            for job, detail in db.execute("SELECT job,detail FROM job_runtime WHERE detail IS NOT NULL"):
                db.execute("UPDATE jobs SET detail=? WHERE id=?", (json.loads(detail)["message"], job))
            db.execute("DROP TABLE job_runtime")
            db.execute("DROP TABLE deferred_evaluations")
        if target == 1:
            if (db.execute("SELECT 1 FROM ingestion_sources LIMIT 1").fetchone()
                    or db.execute("SELECT 1 FROM ingested_candidates LIMIT 1").fetchone()):
                raise ValueError("rollback would discard provenance; restore the pre-migration backup instead")
            db.execute("DROP TABLE ingested_candidates")
            db.execute("DROP TABLE ingestion_sources")
        db.execute(f"PRAGMA user_version = {target}")
