# SQLite snapshot ingestion and schema migration

The database schema version is SQLite's `PRAGMA user_version`. The Python certificate format version is independent of the database schema version.

- **Version 1** stores the original jobs, candidates, job memberships and frontier profiles.
- **Version 2** adds `ingestion_sources` and `ingested_candidates`. It preserves original checkpoint rows, certificate JSON and frontier entries.
- **Version 3** adds `job_runtime` and `deferred_evaluations`. They store coordinator leases, exact sub-unit checkpoints and locations of unevaluated candidates. Read-only commands derive current statuses when older snapshots lack runtime rows.
- **Version 4** adds `incomplete_evaluations`. It records the exact inputs and resource needs of checker-limited candidates, including indivisible certificates at a stopped cursor. New databases initialize to version 4. Existing v3 deferred positions are retained during migration.

## Create and import a handoff

Use `snapshot` with an authorized local source or obtain a completed SQLite backup from the owner. The command copies the source through read-only SQLite online backup, converts the completed output to DELETE journal mode and publishes it atomically to a new path. After publication it attempts to truncate the source WAL if writable. A destination path must be on a filesystem that supports hard links. The reader accepts a sealed v1 through v4 backup and rejects a nonempty `-wal` or any `-shm` or `-journal` sidecar. A zero-byte WAL is accepted when it is the only sidecar. Copying only the main file from an active database can omit committed WAL frames.

~~~sh
python scripts/arithmetic_research_engine.py snapshot research.sqlite checkpoint.sqlite
python scripts/arithmetic_research_engine.py ingest-snapshot checkpoint.sqlite handoff.sqlite
~~~

The import checks database integrity and every job's metadata before publishing results. It replays each certificate outside the destination write transaction, then commits its candidate, frontier and provenance together. An interruption preserves the last committed import. Invalid individual certificates are counted and surfaced in the handoff, with exit code 3. Repeated imports deduplicate by current certificate ID and by source job and original certificate ID. A changed digest for an already accepted source identity stops its import.

Same-checker imports compare every result field against exact replay. The engine also recognizes the Phase 44 checkpoint checker from `b01ea99` and compares its exact historical certificate fields before reissuing results with updated theorem metadata. The Phase 41 engine from `40df7d5` can be imported by recomputing one of its four supported adapter inputs. The importer keeps the source revision, config, input-bound ID and original certificate digest for attribution, and records the local checker that reissued the result. Other checker fingerprints require their recorded sources. Git metadata records the reported provenance.

## Upgrade or roll back

1. Make a backup at a fresh path. Keep the original engine software if its job cursor must resume.
2. Run `python scripts/arithmetic_research_engine.py migrate-db checkpoint.sqlite` on the working copy. Commands that open a writable store, including `ops resume` and the reconciliation path in `ops ps --clean`, also upgrade older schemas and print the old and new versions to stderr. Read-only inspection supports schemas 1 through 4.
3. Stop the coordinators before downgrading. Use `migrate-db checkpoint.sqlite --rollback --to 3` after resolving any schema 4 receipts. Keep a v4 backup if resolved receipt history is needed. Downgrading further requires whole-unit checkpoints and empty legacy deferred receipts. Use `--rollback --to 2` to keep ingestion provenance.
4. Use `--rollback --to 1` (the default rollback target) if the provenance tables are empty. The downgrade runs in one transaction. Once imports have added provenance, restore a pre-migration backup at a separate path if schema 1 is required.

Search resume requires the recorded checker fingerprint and a compatible execution fingerprint. Keep the recorded code alongside archival copies of the source checkpoint. Resume old jobs with their original checker on a compatible copy. To evaluate with a different checker, import verified candidates from the sealed snapshot and submit new work under the current fingerprint. A worker interruption preserves the last committed cursor.
