"""Offline arithmetic representation and digit-law search."""

import argparse
from contextlib import closing
import json
from pathlib import Path
import sqlite3
import sys
from time import monotonic

import representation_synthesis as toolbox

from .ingest import export_snapshot, ingest_snapshot
from .math_adapters import CAPABILITIES
from .migration import rollback, schema_version
from .resources import memory_limit
from .search import Domain
from .store import Store
from .verifier import digest, fingerprint, read, replay, source_record

from .workers import WorkerLost, Workers


def execution_hash():
    return digest([Path(__file__).with_name(file).read_text(encoding="utf-8") for file in
                   ("search.py", "store.py", "schema.sql", "migration.py", "workers.py")])


def dashboard_publisher(args, identity):
    from .dashboard import Dashboard

    dashboard = Dashboard(args.db, identity, args.dashboard_references)
    next_update = 0

    def publish(force=False):
        nonlocal next_update
        if not force and monotonic() < next_update:
            return
        try:
            catching_up = dashboard.publish(args.publish_dashboard)
        except (sqlite3.Error, OSError, MemoryError) as error:
            print(f"{identity[:12]} dashboard snapshot deferred: {error}", file=sys.stderr, flush=True)
            catching_up = False
        next_update = monotonic() + (1 if catching_up else 5)

    return publish


def run_job(store, identity, args):
    job = store.job(identity)
    domain = Domain(job["config"])
    if job["source"]["checker_sha256"] != fingerprint() or store.job_id(
            domain, job["source"], execution_hash()) != identity:
        raise ValueError("resume requires the registered search and checker source")
    publish = dashboard_publisher(args, identity) if args.publish_dashboard is not None else None
    remaining = domain.count - job["cursor"]
    if not remaining:
        if publish is not None:
            publish(force=True)
        return
    cap = min(remaining, args.max_tasks) if args.max_tasks is not None else remaining
    end = job["cursor"] + cap
    # Leave room for the parent, pickled batches, and Python's exact integers.
    max_bytes = (args.memory_mib << 20) // ((args.workers + 1) * 8 * args.batch)
    init = (domain, job["source"], args.visit_limit, max_bytes)
    pool = None
    try:
        if publish is not None:
            publish(force=True)
        start = job["cursor"]
        while start < end:
            stop = min(start + args.batch, end)
            for attempt in range(2):
                try:
                    if pool is None:
                        pool = Workers(args.workers, *init)
                    batches = pool.batch(start, stop, args.seconds_per_batch)
                    break
                except WorkerLost as error:
                    pool.close()
                    pool = None
                    if attempt:
                        raise toolbox.SearchLimit(f"{error} after one retry") from None
                    if not args.quiet:
                        print(f"{identity[:12]} retrying uncommitted batch after {error}", file=sys.stderr, flush=True)
            if store.publish(identity, start, batches):
                start = stop
            else:
                start = store.job(identity)["cursor"]
            if publish is not None:
                publish()
            if not args.quiet:
                print(f"{identity[:12]} {start}/{domain.count} work units committed", file=sys.stderr, flush=True)
        if end < domain.count:
            store.set_incomplete(identity, "invocation work-unit limit reached")
    except KeyboardInterrupt:
        store.set_incomplete(identity, "interrupted, committed work preserved")
        raise
    except (toolbox.SearchLimit, MemoryError, sqlite3.OperationalError) as error:
        if isinstance(error, sqlite3.OperationalError) and getattr(error, "sqlite_errorcode", None) != sqlite3.SQLITE_FULL:
            raise
        reason = str(error) or type(error).__name__
        store.set_incomplete(identity, reason)
    finally:
        if pool is not None:
            pool.close()
        if publish is not None:
            publish(force=True)


def output(value, path=None):
    data = json.dumps(value, indent=2, sort_keys=True, default=str) + "\n"
    if path is None:
        print(data, end="")
    else:
        with open(path, "x", encoding="utf-8") as file:
            file.write(data)


def main(argv=None):
    sys.set_int_max_str_digits(0)
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    actions.add_parser("adapters")
    queue = actions.add_parser("submit")
    queue.add_argument("db", type=Path)
    queue.add_argument("config", type=Path)
    queue.add_argument("--disk-mib", type=int, default=256)
    run = actions.add_parser("run")
    run.add_argument("db", type=Path)
    run.add_argument("--job")
    run.add_argument("--workers", type=int, default=1)
    run.add_argument("--memory-mib", type=int, default=512, help="total parent and worker budget")
    run.add_argument("--disk-mib", type=int, default=256, help="SQLite DB and journal budget")
    run.add_argument("--batch", type=int, default=16)
    run.add_argument("--max-tasks", type=int, help="stop after this many work units in the selected job")
    run.add_argument("--visit-limit", type=int, default=200_000)
    run.add_argument("--seconds-per-batch", type=int, default=300)
    run.add_argument("--quiet", action="store_true")
    run.add_argument("--publish-dashboard", type=Path, help="atomically update a dashboard snapshot file")
    run.add_argument("--dashboard-references", help="reference job for the dashboard snapshot")
    status = actions.add_parser("report")
    status.add_argument("db", type=Path)
    status.add_argument("job")
    status.add_argument("--limit", type=int, default=10)
    status.add_argument("--config", action="store_true", help="include the exact original domain")
    jobs = actions.add_parser("jobs")
    jobs.add_argument("db", type=Path)
    export = actions.add_parser("export")
    export.add_argument("db", type=Path)
    export.add_argument("candidate")
    export.add_argument("output", type=Path)
    verify = actions.add_parser("verify")
    verify.add_argument("certificate", type=Path)
    snapshot = actions.add_parser("snapshot")
    snapshot.add_argument("source", type=Path)
    snapshot.add_argument("output", type=Path)
    ingest = actions.add_parser("ingest-snapshot")
    ingest.add_argument("snapshot", type=Path)
    ingest.add_argument("db", type=Path)
    ingest.add_argument("--job")
    ingest.add_argument("--limit", type=int, default=10)
    ingest.add_argument("--disk-mib", type=int, default=256)
    migration = actions.add_parser("migrate-db")
    migration.add_argument("db", type=Path)
    migration.add_argument("--rollback", action="store_true")
    args = parser.parse_args(argv)
    try:
        if args.action == "adapters":
            output(CAPABILITIES)
            return 0
        if args.action == "verify":
            output(replay(read(args.certificate)))
            return 0
        if args.action == "snapshot":
            export_snapshot(args.source, args.output)
            output({"snapshot": str(args.output)})
            return 0
        if args.action == "ingest-snapshot":
            if (args.db.resolve() == args.snapshot.resolve() or
                    args.db.exists() and args.snapshot.exists() and args.db.samefile(args.snapshot)):
                raise ValueError("snapshot and destination database must be separate files")
            if not args.snapshot.is_file():
                raise ValueError("snapshot file does not exist")
        if args.action in {"report", "export", "run", "jobs", "migrate-db"} and not args.db.is_file():
            raise ValueError("database does not exist")
        disk = getattr(args, "disk_mib", None)
        if disk is not None:
            toolbox.integer(disk, "disk MiB", 1, 1_000_000)
        if args.action == "run":
            if args.publish_dashboard is not None:
                if args.job is None:
                    raise ValueError("--publish-dashboard requires --job")
                if args.publish_dashboard.resolve() in {
                    args.db.resolve(), Path(str(args.db.resolve()) + "-journal")
                } or (args.publish_dashboard.exists() and args.publish_dashboard.samefile(args.db)):
                    raise ValueError("publish the dashboard to a separate file from the database")
            workers = toolbox.integer(args.workers, "workers", 1, 64)
            toolbox.integer(args.memory_mib, "memory MiB", 64 * (workers + 1), 1_000_000)
            toolbox.integer(args.batch, "batch size", 1, 256)
            toolbox.integer(args.seconds_per_batch, "batch timeout in seconds", 1, 86400)
            toolbox.integer(args.visit_limit, "coefficient tree visit limit", 1, 100_000_000)
            if args.max_tasks is not None:
                toolbox.integer(args.max_tasks, "invocation work-unit limit", 1, 2**63 - 1)
            memory_limit(args.memory_mib // (workers + 1))
        if args.action == "migrate-db" and args.rollback:
            with closing(sqlite3.connect(args.db)) as db:
                rollback(db)
                output({"schema_version": schema_version(db)})
            return 0
        with Store(args.db, disk) as store:
            if args.action == "ingest-snapshot":
                limit = toolbox.integer(args.limit, "handoff highlight limit", 0, 100)
                report = ingest_snapshot(args.snapshot, store, job_id=args.job, limit=limit)
                output(report)
                return 3 if report["counts"].get("rejected") else 0
            if args.action == "migrate-db":
                output({"schema_version": schema_version(store.db)})
            elif args.action == "submit":
                domain = Domain(read(args.config))
                identity = store.add_job(domain, source_record(), execution_hash())
                output({"job": identity, "work_units": domain.count, "priority": domain.priority})
            elif args.action == "run":
                identities = [args.job] if args.job else [job["id"] for job in store.jobs(pending=True)]
                if not identities:
                    output({"status": "queue_empty"})
                    return 0
                if args.max_tasks is not None:
                    identities = identities[:1]
                reports = []
                for identity in identities:
                    run_job(store, identity, args)
                    reports.append(store.report(identity, 5))
                output(reports[0] if len(reports) == 1 else {"jobs": reports})
                return 0 if all(r["evaluation_coverage"] == "domain covered" for r in reports) else 3
            elif args.action == "report":
                limit = toolbox.integer(args.limit, "report limit", 0, 10000)
                output(store.report(args.job, limit, include_config=args.config))
            elif args.action == "jobs":
                output(store.jobs())
            else:
                output(store.export(args.candidate), args.output)
        return 0
    except (ValueError, TypeError, KeyError, OSError, sqlite3.Error) as error:
        parser.exit(2, f"{args.action}: {error}\n")
    except KeyboardInterrupt:
        return 130
