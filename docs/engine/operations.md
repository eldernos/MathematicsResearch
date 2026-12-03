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
- `domain_enumerated_unevaluated` means enumeration reached the end and some candidate evaluations hit a checker limit. `ops resume --retry-unevaluated` retries saved candidate positions. An intrinsic checker limit may still require narrower exact inputs or a revised checker. Legacy snapshots retain their old aggregate counts.
- `stale` means the coordinator identity could not be verified or its heartbeat expired. Resume atomically replaces an abandoned lease and fences the previous coordinator out of subsequent commits.

A schema 1 or 2 snapshot can be read with `report`, `status`, `resources`, or a dashboard. Legacy incomplete rows map to `interrupted` with the original reason if available. Legacy complete rows are classified using their recorded coverage and evaluation counts. Use [migration and rollback](migration-and-rollback.md) for writable copies.

## Budgets and automatic recovery

Reports show total memory, effective per-process memory, worker count, configured and effective batch sizes, adaptive reductions and subdivision commits. They include the file sizes for SQLite's main database, WAL, SHM and rollback journal, plus the disk budget and remaining headroom. The candidate limits include the coefficient visit allowance, certificate bytes, invocation work units, and applicable domain and evaluation bounds. Work units can contain many candidates. There is no separate candidate-count or certificate-count ceiling.

The coordinator and worker processes share the requested memory evenly after rounding down to whole MiB. One eighth of a process's allocation is reserved for serialized certificate output across an in-flight batch. An optional `--certificate-bytes` applies a lower exclusive ceiling. Each work unit receives an equal share of that batch allowance. A certificate overflow discards the uncommitted batch and retries its starting cursor with a smaller batch. At one unit, the coordinator commits a certificate chunk and its exact coefficient-tree rank together. On restart, the worker jumps past the committed prefix using integer subtree ranks. All committed chunks have the same mathematical witnesses, candidate IDs and frontier updates as the unconstrained search.

An irreducible certificate stop reports the byte size and an increased `--certificate-bytes` value. A visit limit, timeout or SQLite allocation stop includes the relevant parameter. Use the generated `suggested_resume_command` from the report to continue from the last checkpoint. A timeout or lost worker during enumeration gets one fresh-pool retry. SQLite uses rollback journaling and reserves space for a journal and the stop receipt. OS traffic, report exports and detached logs use separate resources.

## Dashboards and consolidated reports

~~~sh
python3 scripts/arithmetic_research_engine.py dashboard research.sqlite JOB_ID --port 8765
python3 scripts/arithmetic_research_engine.py ops dashboards
python3 scripts/arithmetic_research_engine.py ops export-report research.sqlite others.sqlite --out handoff
~~~

Dashboards listen on `127.0.0.1`. The listing includes each listener's PID, verified identity, port, database and job. Use `ops dashboards --clean` to drop stale local registrations. Expand **Search resources and resume command** to inspect the coordinator and its checkpoint. The export writes `handoff.json` and `handoff.md` at new paths. It includes statuses, enumeration and evaluation coverage, resources, Pareto frontier memberships and resume commands for each input database.
