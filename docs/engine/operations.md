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
- `paused` means an invocation reached `--max-tasks` and left a checkpoint.
- `interrupted` means the run stopped at or fell back to the last committed checkpoint.
- `resource_limited` means a certificate, visit limit, worker failure, timeout, memory limit or SQLite allocation stopped the run.
- `completed` means the whole specified domain was enumerated and the checker finished evaluating its candidates.
- `domain_enumerated_unevaluated` means enumeration reached the end and some candidate evaluations hit a checker limit. `retry-incomplete` replays saved candidate inputs. Legacy snapshots retain their aggregate counts and, in schema 3, the saved candidate positions. `ops resume --retry-unevaluated` also handles those positions when using compatible checker sources.
- `stale` means the coordinator identity could not be verified or its heartbeat expired. Resume atomically replaces an abandoned lease and fences the previous coordinator out of subsequent commits.

A schema 1, 2, or 3 snapshot can be read with `report`, `status`, `resources`, `query`, or a dashboard. Legacy incomplete rows map to `interrupted` with the original reason if available. Legacy complete rows are classified using their recorded coverage and evaluation counts. Use [migration and rollback](migration-and-rollback.md) for writable copies.

## Budgets and automatic recovery

Reports show total memory, effective per-process memory, worker count, configured and effective batch sizes, adaptive reductions and subdivision commits. They include the file sizes for SQLite's main database, WAL, SHM and rollback journal, plus the disk budget and remaining headroom. The candidate limits include the coefficient visit allowance, certificate bytes, invocation work units, and applicable domain and evaluation bounds. Work units can contain many candidates. There is no separate candidate-count or certificate-count ceiling.

The coordinator and worker processes share the requested memory evenly after rounding down to whole MiB. One eighth of a process's allocation is reserved for serialized certificate output across an in-flight batch. An optional `--certificate-bytes` applies a lower exclusive ceiling. Each work unit receives an equal share of that batch allowance. A certificate overflow discards the uncommitted batch and retries its starting cursor with a smaller batch. At one unit, the coordinator commits a certificate chunk and its exact coefficient-tree rank together. On restart, the worker jumps past the committed prefix using integer subtree ranks. All committed chunks have the same mathematical witnesses, candidate IDs and frontier updates as the unconstrained search.

An indivisible certificate stop records its exact input and exclusive byte requirement at the uncommitted rank. Use the generated `suggested_resume_command` to continue from the checkpoint. A timeout or lost worker during enumeration gets one fresh-pool retry. Visit, worker and SQLite limits that interrupt a whole unit leave its previous cursor intact.

~~~sh
python3 scripts/arithmetic_research_engine.py retry-incomplete research.sqlite --job JOB_ID \
  --max-half-period 250000 --memory-mb 512 --certificate-budget-bytes 16777216
~~~

Theta evaluates up to 200,000 half-period rows by default. An exact input or an invocation can raise the cap as high as 1,000,000. The receipt records the needed and configured values. Retry updates the job's certificates, Pareto memberships and unresolved status as each receipt commits. If enumeration stopped on an indivisible certificate, a successful targeted retry makes the certificate available while the work-unit cursor stays at its prior checkpoint. Continue enumeration with `run` or `ops resume` and a sufficient budget. Use `--memory-mib` or `--memory-mb` for the total process budget in MiB. Use `--certificate-bytes` or `--certificate-budget-bytes` for the exclusive serialized output ceiling.

## SQLite readers and journal modes

`DELETE` is the default for a new database. A writable invocation preserves an existing journal mode unless it receives `--journal-mode delete` or `--journal-mode wal`. Prefer `DELETE` when the database is handed off as a single SQLite file after shutdown. A rollback journal is transient and a reader can briefly delay a writer's commit. `status`, `report`, `query`, the dashboard, `ops ps` and `ops export-report` use read-only connections. Reports use a read transaction so coverage and candidates come from the same committed state. Use `ARITHMETIC_SQLITE_BUSY_TIMEOUT_MS` to override the default 15,000 ms wait per lock attempt. Lock or busy errors receive up to three additional attempts with delays of 25, 50 and 100 ms. `ops ps --clean` and dashboard `--recover-journal` opt into recovery separately.

WAL can let long-running read transactions coexist with commits on local storage. Choose it explicitly when querying busy jobs, and allow disk headroom for `-wal` and `-shm`. Long readers pin committed WAL frames and can make the coordinator stop at its last checkpoint when the allowance cannot fit another batch. Graceful shutdown and `snapshot` attempt a truncate checkpoint. A pinned reader can defer truncation. The `snapshot` command still produces a transaction-consistent, sealed DELETE-mode copy from committed pages, including the committed WAL frames. An immutable import refuses journal sidecars. `ops export-report` keeps the source read-only and exports logical data over a single read snapshot per input database.

## Dashboards and consolidated reports

~~~sh
python3 scripts/arithmetic_research_engine.py dashboard research.sqlite JOB_ID --port 8765
python3 scripts/arithmetic_research_engine.py query research.sqlite --job JOB_ID
python3 scripts/arithmetic_research_engine.py ops dashboards
python3 scripts/arithmetic_research_engine.py ops export-report research.sqlite others.sqlite --out handoff
~~~

Dashboards listen on `127.0.0.1`. Expand **Search resources and resume command** to inspect the checkpoint or **Unresolved candidate evaluations** to read exact inputs and resource receipts. The live dashboard links to full objective rankings on demand. The export writes `handoff.json` and `handoff.md` at new paths with coverage, resource use, unresolved candidate identities, Pareto memberships and exact objective rankings. Automated consumers can use `query` to produce the same analysis for one job or the entire database.
