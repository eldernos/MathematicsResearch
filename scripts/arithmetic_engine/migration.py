"""Versioned and reversible changes to the offline engine's SQLite store."""

from pathlib import Path

SCHEMA_VERSION = 2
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
        if version == 0:
            if db.execute("SELECT 1 FROM sqlite_schema WHERE type='table'").fetchone():
                raise ValueError("refusing to initialize a populated unversioned database")
            sql = Path(__file__).with_name("schema.sql").read_text(encoding="utf-8")
            for statement in sql.split(";"):
                if statement.strip():
                    db.execute(statement)
            version = 1
        if version == 1:
            for table in TABLES:
                db.execute(f"SELECT * FROM {table} LIMIT 0")
            for statement in PROVENANCE:
                db.execute(statement)
            db.execute(f"PRAGMA user_version = {SCHEMA_VERSION}")
        elif version != SCHEMA_VERSION:
            raise ValueError("unsupported database schema")


def rollback(db):
    """Remove the v2 additions only if doing so preserves all provenance."""
    db.execute("BEGIN IMMEDIATE")
    with db:
        if schema_version(db) != SCHEMA_VERSION:
            raise ValueError("rollback requires a schema 2 database")
        if (db.execute("SELECT 1 FROM ingestion_sources LIMIT 1").fetchone()
                or db.execute("SELECT 1 FROM ingested_candidates LIMIT 1").fetchone()):
            raise ValueError("rollback would discard provenance; restore the pre-migration backup instead")
        db.execute("DROP TABLE ingested_candidates")
        db.execute("DROP TABLE ingestion_sources")
        db.execute("PRAGMA user_version = 1")
