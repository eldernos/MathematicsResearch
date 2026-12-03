# SQLite snapshot ingestion and schema migration

The database schema version is SQLite's `PRAGMA user_version`. The Python certificate format version is independent of the database schema version.

- **Version 1** stores the original jobs, candidates, job memberships and frontier profiles.
- **Version 2** adds `ingestion_sources` and `ingested_candidates`. It preserves original checkpoint rows, certificate JSON and frontier entries. A new database initializes directly to version 2.

## Create and import a handoff

Use `snapshot` with an authorized local source or obtain a completed SQLite backup from the owner. The command opens the source read-only, uses `sqlite3.Connection.backup()`, converts the completed output to DELETE journal mode and publishes the backup atomically to a new path. A destination path must be on a filesystem that supports hard links. The reader can import a V1 or V2 sealed snapshot with no journal sidecars. Supply a completed backup from a separate location. A manually copied database file from an active process may omit committed WAL transactions or include an incomplete rollback journal.

~~~sh
python scripts/arithmetic_research_engine.py snapshot research.sqlite checkpoint.sqlite
python scripts/arithmetic_research_engine.py ingest-snapshot checkpoint.sqlite handoff.sqlite
~~~

The import checks database integrity, source and configuration metadata, certificate IDs and current exact arithmetic. It does one write transaction in the destination. A damaged job record or database error aborts the import transaction. Invalid individual certificates are counted and surfaced in the handoff, with exit code 3. Valid rows in the same snapshot can still be imported. Repeated accepted rows deduplicate by current certificate ID and by source job and original certificate ID. If a previously accepted source row has changed, an import that otherwise re-verifies the same original identity aborts.

Same-checker imports compare every result, including objective bounds, theorem hypotheses and evidence labels, with exact replay. The explicitly recognized Phase 41 engine checker from `40df7d5` can be imported by recomputing one of its four adapter inputs under the current checker. Its prior results do not enter the new frontier. The importer keeps the source revision, config, input-bound ID and original certificate digest for attribution, and records the local checker that reissued the certificate. Other checker fingerprints require a trusted supported checker or a new run. Git metadata here records the reported provenance and does not authenticate who produced a snapshot. The command imports the snapshot's directly produced job results.

## Upgrade or roll back

1. Make a backup at a fresh path. Keep the original engine software if its job cursor must resume.
2. Run `python scripts/arithmetic_research_engine.py migrate-db checkpoint.sqlite` on the working copy. Ordinary store commands also upgrade an older schema after opening that copy.
3. Run `python scripts/arithmetic_research_engine.py migrate-db checkpoint.sqlite --rollback` if the added provenance tables are empty. SQLite drops those tables and resets the version in one transaction. Results and search tables remain available.
4. Once imports have added provenance, keep that database and restore the pre-migration backup at a separate path if schema 1 is required.

A schema migration alone does not translate old execution fingerprints or certify old arithmetic. Run pending work with its recorded checker and scheduler, or submit its bounds to the new checker as a new job. A worker interruption preserves the last committed cursor. An interrupted import rolls back the incoming transaction.
