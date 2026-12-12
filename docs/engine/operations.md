# Arithmetic engine operations

Run commands from the repository root. Use the exact job ID printed by `submit` or `ops start`. Paths below may be absolute and may contain spaces.

## Start, inspect, stop, and resume

~~~sh
python3 scripts/arithmetic_research_engine.py ops start research.sqlite docs/engine/examples/ln2-grind.json \
  --workers 2 --memory-mib 512 --disk-mib 128 --batch 16 --log ln2.log
python3 scripts/arithmetic_research_engine.py ops ps
python3 scripts/arithmetic_research_engine.py status research.sqlite JOB_ID
python3 scripts/arithmetic_research_engine.py resources research.sqlite JOB_ID
python3 scripts/arithmetic_research_engine.py ops stop --job JOB_ID
python3 scripts/arithmetic_research_engine.py ops resume research.sqlite --job JOB_ID
~~~

`ops start` accepts a specification file or an existing job ID and starts a detached coordinator. It prints the PID, job ID, log path and monitoring command after the coordinator registers its claim. Log paths must be new files. If omitted, the log goes in the runtime registry's `logs/` directory. Use `ops resume research.sqlite --all-incomplete` to process eligible jobs in queue order. With multiple eligible jobs, select a job or use `--all-incomplete`. Resume runs in the foreground and reuses recorded budgets unless you override them. An invocation's `--max-tasks` is one-time. Use `ops start` with the job ID to continue in the background.

The usual Linux registry location is `~/.local/state/arithmetic-research-engine/`, with `$XDG_STATE_HOME` honored. Override it with `--state-dir PATH` or `ARITHMETIC_ENGINE_STATE_DIR`. Use the same registry for starts, listings and stops. `ops ps --clean` removes entries for dead or mismatched local processes and records their stale state when the database is available. A heartbeat older than 30 seconds is stale. A coordinator with verified local identity still owns its lease until it exits. This makes it possible to stop a live coordinator whose current heartbeat is stale.

`ops stop` accepts `--job ID`, `--pid PID` or `--all`. On Ubuntu it opens a Linux process descriptor, matches the host, boot and process start token, engine command line, database, job and recorded run ID, then sends SIGTERM through that descriptor. It waits for the coordinator to exit after recording the checkpoint. The Windows fallback checks the native creation time and process command line and uses a token-bound stop request. A disappearing or unverified process is reported without signaling another process. `--wait` selects the graceful wait in seconds.

## States and coverage

- `queued` means no coordinator has started work.
- `running` means the coordinator owns the execution record and its heartbeat is current.
- `paused` means an invocation stopped at a checkpoint, for example at `--max-tasks` or after exhausting SQLite lock retries.
- `interrupted` means the run stopped at or fell back to the last committed checkpoint.
- `resource_limited` means a certificate, visit limit, worker failure, timeout, memory limit or SQLite allocation stopped the run.
- `completed` means the whole specified domain was enumerated and the checker finished evaluating its candidates.
- `domain_enumerated_unevaluated` means enumeration reached the end and some candidate evaluations hit a checker limit. `retry-incomplete` replays saved candidate inputs. Legacy snapshots retain their aggregate counts and, in schema 3, the saved candidate positions. `ops resume --retry-unevaluated` also handles those positions when using compatible checker sources.
- `stale` means the coordinator identity could not be verified or its heartbeat expired. Resume atomically replaces an abandoned lease and fences the previous coordinator out of subsequent commits.

If the cursor reached the end with no partial rank, `run` and `ops resume` reconcile an abandoned status from the committed counts and unresolved receipts. Use `--retry-unevaluated` to request re-evaluation.

A schema 1, 2, or 3 snapshot can be read with `report`, `status`, `resources`, `query`, or a dashboard. Legacy incomplete rows map to `interrupted` with the original reason if available. Legacy complete rows are classified using their committed coverage and remaining evaluations. `ops resume` opens the database for writing so SQLite can recover an abandoned rollback journal. It upgrades older schemas and logs the change to stderr. `ops ps --clean` does the same when reconciliation requires a writable open. Use [migration and rollback](migration-and-rollback.md) for writable copies.

## Budgets and automatic recovery

Reports show total memory, effective per-process memory, worker count, configured and effective batch sizes, adaptive reductions and subdivision commits. They include the file sizes for SQLite's main database, WAL, SHM and rollback journal, plus the disk budget and remaining headroom. The candidate limits include the coefficient visit allowance, certificate bytes, invocation work units, and applicable domain and evaluation bounds. Work units can contain many candidates. There is no separate candidate-count or certificate-count ceiling.

The coordinator and worker processes share the requested memory evenly after rounding down to whole MiB. One eighth of a process's allocation is reserved for serialized certificate output across an in-flight batch. An optional `--certificate-bytes` applies a lower exclusive ceiling. Each work unit receives an equal share of that batch allowance. A certificate overflow discards the uncommitted batch and retries its starting cursor with a smaller batch. At one unit, the coordinator commits a certificate chunk and its exact coefficient-tree rank together. On restart, the worker jumps past the committed prefix using integer subtree ranks. After eight consecutive whole-batch commits without subdivision or a worker retry, the effective batch size doubles up to the configured maximum. This recovery also applies after resume with the same budgets. All committed chunks have the same mathematical witnesses, candidate IDs and frontier updates as the unconstrained search.

An indivisible certificate stop records its exact input and exclusive byte requirement at the uncommitted rank. Use the generated `suggested_resume_command` to continue from the checkpoint. A timeout or lost worker during enumeration gets one fresh-pool retry. Visit, worker and SQLite limits that interrupt a whole unit leave its previous cursor intact.

~~~sh
python3 scripts/arithmetic_research_engine.py retry-incomplete research.sqlite --job JOB_ID \
  --max-half-period 250000 --memory-mb 512 --certificate-budget-bytes 16777216
~~~

Theta evaluates up to 200,000 half-period rows by default. An exact input or an invocation can raise the cap as high as 1,000,000. The receipt records the needed and configured values. Retry updates the job's certificates, Pareto memberships and unresolved status as each receipt commits. If enumeration stopped on an indivisible certificate, a successful targeted retry makes the certificate available while the work-unit cursor stays at its prior checkpoint. Continue enumeration with `run` or `ops resume` and a sufficient budget. Use `--memory-mib` or `--memory-mb` for the total process budget in MiB. Use `--certificate-bytes` or `--certificate-budget-bytes` for the exclusive serialized output ceiling.

## SQLite readers and journal modes

`DELETE` is the default for a new database and gives a single-file handoff after clean shutdown. A writable invocation preserves the journal mode unless it receives `--journal-mode delete` or `--journal-mode wal`. `status`, `report`, `query`, the dashboard, `ops ps` and `ops export-report` normally use read-only connections. In DELETE mode, each objective scan records its coverage and candidate row bound in a short read transaction, then fetches up to 512 rows at a time and releases SQLite's read lock before ranking them. Each page can delay a commit while SQLite fetches it. Report metadata, per-job scans and the database-wide scan can reflect different committed checkpoints. For a consistent exhaustive live report, run it against a `snapshot` copy or switch the database explicitly to WAL.

A read-only WAL connection can create SQLite's `-wal` and `-shm` sidecars even when the previous writer closed cleanly. Its transaction can also pin WAL frames during a checkpoint. Live monitors keep ordinary SQLite locking because a writer can reopen the file at any time. Use a sealed DELETE-mode snapshot for sidecar-free file inspection, or use the coordinator's published dashboard snapshot to avoid opening SQLite from the monitor.

Use `ARITHMETIC_SQLITE_BUSY_TIMEOUT_MS` to override the default 15,000 ms lock wait per attempt. A lock or busy error gets up to three additional attempts with delays of 25, 50 and 100 ms. The coordinator can then replay a rolled-back publication or other fenced write up to twice more, with 25 and 50 ms delays, using the same in-memory batch. If the lock outlasts those attempts, the last committed checkpoint is still resumable.

WAL allows a report or export to keep one consistent read snapshot per database while the writer commits on local storage. Long readers pin committed WAL frames and can make the coordinator stop at its last checkpoint when the disk allowance cannot fit another batch. Allow headroom for `-wal` and `-shm`. Graceful shutdown and `snapshot` attempt a truncate checkpoint. The `snapshot` command produces a transaction-consistent, sealed DELETE-mode copy from committed pages, including committed frames while truncation is deferred. Immutable import rejects a nonempty WAL and any SHM or rollback-journal sidecar. A zero-byte WAL is accepted when it is the only sidecar.

## Dashboards and consolidated reports

~~~sh
python3 scripts/arithmetic_research_engine.py dashboard research.sqlite JOB_ID --port 8765
python3 scripts/arithmetic_research_engine.py query research.sqlite --job JOB_ID
python3 scripts/arithmetic_research_engine.py ops dashboards
python3 scripts/arithmetic_research_engine.py ops export-report research.sqlite others.sqlite --out handoff
~~~

Dashboards listen on `127.0.0.1`. Expand **Search resources and resume command** to inspect the checkpoint or **Unresolved candidate evaluations** to read up to 32 exact-input or legacy receipts. Use `report` or `ops export-report` for all unresolved receipts. The live dashboard links to full objective rankings on demand. The export writes `handoff.json` and `handoff.md` at new paths with coverage, resource use, unresolved candidate identities, Pareto memberships and exact objective rankings. Automated consumers can use `query` to produce the same analysis for one job or the entire database.

The positive-window headline and leaders use the finite `usable_post_clearing_window` metric. Legendre `post_clearing_window_floor_lower` bounds have their own objective table.

### Monitor several databases

Use either a directory or an explicit list. Directory mode discovers `.sqlite`, `.sqlite3` and `.db` files directly under the directory on each refresh. An error opening one database appears alongside the others.

~~~sh
python3 scripts/arithmetic_research_engine.py dashboard --dir "$HOME/.local/share/arithmetic-engine" --port 8765
python3 scripts/arithmetic_research_engine.py dashboard --dbs research.sqlite others.sqlite --port 8765
~~~

The monitor shows all jobs with committed progress, rolling rate, memory and disk budgets and exact unresolved-evaluation counts. Open a job to inspect resources, the arithmetic projection when available, and the proof-accessibility frontier with downloadable certificates. JSON clients can start at `/api/databases` and read `/api/db/DB_ID/jobs/JOB_ID/frontier` or `/analysis` under the same job path. The dashboard serves requests concurrently and reuses the directory index for known database links. Multi-database reads use SQLite read-only mode. Projection coordinates in fresh dashboard JSON are exact rational strings. The browser converts them to drawing coordinates. For a remote Ubuntu host, forward `127.0.0.1:8765` over SSH and open the forwarded loopback address locally.

### Launch a suite on Ubuntu

The launch helper submits the overnight suite and runs the exact IDs returned by that submission in priority order. A suite is a JSON object with `"mode": "suite"` and a `jobs` array of ordinary job specifications. Submission returns each job ID and its work-unit total. After a checker update the helper starts the newly registered jobs. To resume an older job, use its recorded checker source and exact job ID. The helper and runner need Python 3.11 or later, Git and a local database path. [Launch helper](examples/phase44-launch.sh) · [Overnight suite](examples/phase44-overnight-suite.json)

~~~sh
mkdir -p "$HOME/.local/share/arithmetic-engine"
db="$HOME/.local/share/arithmetic-engine/overnight.sqlite"
sh docs/engine/examples/phase44-launch.sh "$db" docs/engine/examples/phase44-overnight-suite.json \
  --workers 2 --memory-mib 1024 --disk-mib 512 --seconds-per-batch 120
~~~

For a background coordinator managed by `ops`, first `submit` the suite and then call `ops start "$db" JOB_ID` with the selected ID and the desired resource options. `ops ps`, `ops stop --job JOB_ID` and `ops resume "$db" --job JOB_ID` operate on the resulting checkpoints. To pilot a large job, use `run "$db" --job JOB_ID --max-tasks 8` and inspect `report` before launching the remaining work.

For a supervised foreground queue, install the optional [systemd user-service template](examples/arithmetic-engine@.service) in `~/.config/systemd/user/`. It uses a dedicated repository clone at `~/.local/share/arithmetic-engine/source` and reads `<instance>.json` under `~/.config/arithmetic-engine/`. Copy the suite there as `overnight.json`, then use `systemctl --user daemon-reload` and `systemctl --user start arithmetic-engine@overnight`. Read the coordinator log with `journalctl --user -u arithmetic-engine@overnight`. The service sends a graceful stop to the coordinator on `systemctl --user stop` and allows up to 90 seconds for shutdown. Run the loopback monitor separately.
