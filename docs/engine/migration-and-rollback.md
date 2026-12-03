# SQLite snapshot ingestion and schema migration

The database schema version is SQLite's `PRAGMA user_version`. The Python certificate format version is independent of the database schema version.

- **Version 1** stores the original jobs, candidates, job memberships and frontier profiles.
- **Version 2** adds `ingestion_sources` and `ingested_candidates`. It preserves original checkpoint rows, certificate JSON and frontier entries.
- **Version 3** adds `job_runtime` and `deferred_evaluations`. They store coordinator leases, exact sub-unit checkpoints and locations of unevaluated candidates. A new database initializes to version 3. Read-only commands derive current statuses when older snapshots lack runtime rows.

## Create and import a handoff

Use `snapshot` with an authorized local source or obtain a completed SQLite backup from the owner. The command opens the source read-only, uses `sqlite3.Connection.backup()`, converts the completed output to DELETE journal mode and publishes the backup atomically to a new path. A destination path must be on a filesystem that supports hard links. The reader can import a V1, V2 or V3 sealed snapshot with no journal sidecars. Supply a completed backup from a separate location. A manually copied database file from an active process may omit committed WAL transactions or include an incomplete rollback journal.

~~~sh
python scripts/arithmetic_research_engine.py snapshot research.sqlite checkpoint.sqlite
python scripts/arithmetic_research_engine.py ingest-snapshot checkpoint.sqlite handoff.sqlite
~~~

The import checks database integrity, source and configuration metadata, certificate IDs and current exact arithmetic. It does one write transaction in the destination. A damaged job record or database error aborts the import transaction. Invalid individual certificates are counted and surfaced in the handoff, with exit code 3. Valid rows in the same snapshot can still be imported. Repeated accepted rows deduplicate by current certificate ID and by source job and original certificate ID. If a previously accepted source row has changed, an import that otherwise re-verifies the same original identity aborts.

Same-checker imports compare every result, including objective bounds, theorem hypotheses and evidence labels, with exact replay. The explicitly recognized Phase 41 engine checker from `40df7d5` can be imported by recomputing one of its four adapter inputs under the current checker. Its prior results do not enter the new frontier. The importer keeps the source revision, config, input-bound ID and original certificate digest for attribution, and records the local checker that reissued the certificate. Other checker fingerprints require a trusted supported checker or a new run. Git metadata here records the reported provenance and does not authenticate who produced a snapshot. The command imports the snapshot's directly produced job results.

## Upgrade or roll back

1. Make a backup at a fresh path. Keep the original engine software if its job cursor must resume.
2. Run `python scripts/arithmetic_research_engine.py migrate-db checkpoint.sqlite` on the working copy. Ordinary store commands also upgrade an older schema after opening that copy.
3. Stop the coordinators and finish partial work units before downgrading. Schema 3 refuses downgrade while deferred receipts, active execution records, or partial ranks are present. Use `migrate-db checkpoint.sqlite --rollback --to 2` to keep ingestion provenance. Schema 2 retains whole-unit cursors and readable stop summaries.
4. Use `--rollback --to 1` (the default rollback target) if the provenance tables are empty. The downgrade runs in one transaction. Once imports have added provenance, restore a pre-migration backup at a separate path if schema 1 is required.

The Phase 43 scheduler fingerprint shipped with the Phase 44 baseline can resume under schema 3 when the exact checker fingerprint still matches. Its work-unit ordering is identical. Other execution or checker fingerprints require the recorded sources, or a new job submitted under the current checker. A worker interruption preserves the last committed cursor. An interrupted import rolls back the incoming transaction.
