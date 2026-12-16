"""Offline arithmetic representation and digit-law search."""

import argparse
from contextlib import closing
import json
from pathlib import Path
import sqlite3
import sys
from time import monotonic

import representation_synthesis as toolbox

from .discovery import MAX_THETA_HALF_PERIOD
from .ingest import export_snapshot, ingest_snapshot
from .math_adapters import CAPABILITIES
from .migration import rollback, schema_version
from .resources import RUN_DEFAULTS, memory_limit, resource_settings
from .runtime import HEARTBEAT_SECONDS, Registry, StopControl, StopRequested, record_identity
from .search import CertificateLimit, DeferredLimit, Domain, VisitLimit
from .sqlite_access import connect, is_busy, retry
from .store import DiskBudget, Store, pending_receipts
from .verifier import COMPATIBLE_CHECKERS, PHASE44_BASE_CHECKER, digest, fingerprint, read, replay, source_record

from .workers import WorkerLost, Workers, WorkerTimeout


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


LEGACY_EXECUTION_HASHES = (
    "435148473745618d2607f4eddb62f7e4ec1edcce095b25b577bccae9e93893dc",
    "d6e89a51b3bc1ad91d81185d7da157027429f0224e9024f44ab8c0619e5a52f7",
    "de9ddf53762b68fdea0eceb167f64cf6cb4595ca694ae1a9fcdac5fd03dcd7b4",
)


def stopped_for(error, settings):
    detail = {"message": str(error) or type(error).__name__}
    if isinstance(error, CertificateLimit):
        _, size, budget = error.args
        # One eighth of the process budget is available to serialized output.
        memory = ((8 * (size + 1) + (1 << 20) - 1) >> 20) * (settings["workers"] + 1)
        detail.update(message=f"One indivisible certificate requires {size} bytes, with an exclusive budget of {budget}.",
                      certificate_bytes=size, byte_budget=budget,
                      resume_overrides=dict(certificate_bytes=size + 1, batch=1,
                                            memory_mib=max(settings["memory_mib"], memory)))
        return "certificate_output_budget", detail
    if isinstance(error, MemoryError):
        detail["resume_overrides"] = {"memory_mib": min(1_000_000, settings["memory_mib"] * 2)}
        return "memory_budget", detail
    if isinstance(error, (DiskBudget, sqlite3.OperationalError)):
        minimum = error.args[1] if isinstance(error, DiskBudget) else 0
        detail.update(message=str(error.args[0]), minimum_disk_mib=minimum,
                      resume_overrides={"disk_mib": min(1_000_000, max(minimum, settings["disk_mib"] * 2))})
        return "disk_budget", detail
    if isinstance(error, VisitLimit):
        detail["resume_overrides"] = {"visit_limit": min(100_000_000, settings["visit_limit"] * 2)}
        return "coefficient_visit_budget", detail
    if isinstance(error, WorkerTimeout):
        detail["resume_overrides"] = {"seconds_per_batch": min(86400, settings["seconds_per_batch"] * 2)}
        return "batch_timeout", detail
    detail["resume_overrides"] = {"batch": 1, "memory_mib": min(1_000_000, settings["memory_mib"] * 2)}
    return "worker_failure", detail


def run_job(store, identity, args, *, targeted=False):
    job = store.job(identity, inspect=False)
    domain = Domain(job["config"])
    if job["source"]["checker_sha256"] not in {fingerprint(), PHASE44_BASE_CHECKER} or not any(
            store.job_id(domain, job["source"], revision) == identity
            for revision in (execution_hash(), *LEGACY_EXECUTION_HASHES)):
        raise ValueError("resume requires the registered search and checker source")
    publish = dashboard_publisher(args, identity) if args.publish_dashboard is not None else None
    healing = job["domain_enumerated"] and job["status"] not in {"completed", "domain_enumerated_unevaluated"}
    retry_pending = args.retry_unevaluated and job["domain_enumerated"] and not job["evaluation_completed"]
    if not targeted and job["cursor"] == domain.count and not (healing or retry_pending):
        if publish is not None:
            publish(force=True)
        return

    registry = Registry(args.state_dir)
    record = record_identity("search", store.path, identity, args.run_id, log=args.log_path)
    run_id = record["run_id"]
    control = StopControl(registry, run_id)
    with control.handlers():
        run_claimed_job(store, identity, args, domain, job, record, registry, control, publish,
                        targeted=targeted or retry_pending)


def run_claimed_job(store, identity, args, domain, job, record, registry, control, publish, *, targeted=False):
    run_id = record["run_id"]
    prior = job["resources"]
    effective = 1 if job["sub_offset"] else args.batch
    recoveries = prior.get("adaptive_recovery_count", 0)
    subdivisions = prior.get("subdivision_count", 0)
    settings = resource_settings(args, effective, recoveries, subdivisions)
    if all(prior.get(key) == settings[key] for key in
           ("configured_batch_size", "certificate_output_batch_bytes", "max_half_period")):
        effective = min(effective, prior["effective_batch_size"])
        settings = resource_settings(args, effective, recoveries, subdivisions)

    def write(operation, *values, **options):
        # Connection-level retries keep a busy COMMIT in its transaction. If
        # those expire, the store rolls back and this replays the fenced write.
        return retry(operation, *values, attempts=3, on_busy=control.check, **options)

    job = write(store.claim, identity, record, settings)
    start = job["cursor"]
    cap = min(domain.count - start, args.max_tasks) if args.max_tasks is not None else domain.count - start
    end = start + cap
    checkpoint = job["sub_offset"], job["sub_visits"]
    if checkpoint[0] and effective != 1:
        effective = 1
        settings = resource_settings(args, effective, recoveries, subdivisions)
    next_heartbeat = 0
    pool = None

    def pulse(force=False):
        nonlocal next_heartbeat
        control.check()
        if force or monotonic() >= next_heartbeat:
            write(store.heartbeat, identity, run_id, settings)
            next_heartbeat = monotonic() + HEARTBEAT_SECONDS

    try:
        registry.save(record)
        store.configure_disk(args.disk_mib, reserve=4)
        if publish is not None:
            publish(force=True)
        if targeted or job["domain_enumerated"]:
            tried = 0
            if targeted:
                byte_limit = settings["certificate_output_batch_bytes"]
                for receipt in pending_receipts(store.db, identity):
                    if pool is None:
                        pool = Workers(1, domain, job["source"], args.visit_limit)
                    outcome, results, failure = pool.retry(receipt, args.seconds_per_batch, byte_limit,
                                                           args.max_half_period, pulse)
                    counts = {outcome or failure["stats_key"]: 1} if receipt["stats_key"] else {}
                    write(store.publish_retry, identity, run_id, receipt["work_unit_index"], receipt["sub_rank"],
                          receipt["stats_key"], counts, results, [failure] if failure else [])
                    tried += 1
                for unit, rank, outcome in store.deferred(identity, legacy_only=True):
                    if pool is None:
                        pool = Workers(1, domain, job["source"], args.visit_limit)
                    counts, results, _, _, deferred = pool.batch(
                        unit, unit + 1, args.seconds_per_batch, byte_limit,
                        (rank - 1, 0), False, pulse, only_rank=rank, max_half_period=args.max_half_period)[0]
                    pulse()
                    write(store.publish_retry, identity, run_id, unit, rank, outcome, counts, results, deferred)
                    tried += 1
            current = store.job(identity, inspect=False)
            status = "paused"
            if current["domain_enumerated"]:
                status = "completed" if current["evaluation_completed"] else "domain_enumerated_unevaluated"
            detail = {"message": ("Targeted retry finished at the existing enumeration checkpoint." if targeted
                                  else "Reconciled the status of the committed enumeration checkpoint."),
                      "evaluations_retried": tried}
            reason = "targeted_retry" if status == "paused" else None
            if status == "domain_enumerated_unevaluated":
                message = "Domain enumeration finished with unevaluated candidates."
                detail = {"message": message, "evaluations_retried": tried}
                reason = "candidate_evaluation_limit"
            write(store.stop, identity, run_id, status, reason, detail)
            return
        for_failure_retry = False
        clean_commits = 0
        while start < end:
            pulse()
            stop = min(start + effective, end)
            allowance = settings["certificate_output_batch_bytes"] // (stop - start)
            try:
                if pool is None:
                    pool = Workers(args.workers, domain, job["source"], args.visit_limit)
                chunks = pool.batch(start, stop, args.seconds_per_batch, allowance, checkpoint,
                                    stop - start == 1, pulse, max_half_period=args.max_half_period)
            except (CertificateLimit, DeferredLimit, WorkerLost) as error:
                clean_commits = 0
                if pool is not None:
                    pool.close()
                    pool = None
                if isinstance(error, (CertificateLimit, DeferredLimit)):
                    if stop - start == 1:
                        raise
                    effective = max(1, (stop - start) // 2)
                    recoveries += 1
                    settings = resource_settings(args, effective, recoveries, subdivisions)
                    pulse(force=True)
                elif for_failure_retry:
                    raise type(error)(f"{error} after one retry") from None
                else:
                    for_failure_retry = True
                    if not args.quiet:
                        print(f"{identity[:12]} retrying uncommitted batch after {error}",
                              file=sys.stderr, flush=True)
                continue
            for_failure_retry = False
            _, _, offset, visits, _ = chunks[-1]
            pulse()
            if offset:
                effective = 1
                subdivisions += 1
                clean_commits = 0
                settings = resource_settings(args, effective, recoveries, subdivisions)
            elif not checkpoint[0] and effective < args.batch:
                clean_commits += 1
                if clean_commits == 8:
                    effective = min(args.batch, effective * 2)
                    clean_commits = 0
                    settings = resource_settings(args, effective, recoveries, subdivisions)
            deferred = [(unit, failure) for unit, chunk in enumerate(chunks, start) for failure in chunk[4]]
            if not write(store.publish, identity, start, [(counts, results) for counts, results, _, _, _ in chunks],
                         run_id=run_id, previous_offset=checkpoint[0], next_offset=offset,
                         next_visits=visits, settings=settings, deferred=deferred):
                raise ValueError("coordinator lost ownership of its committed checkpoint")
            checkpoint = offset, visits
            if not offset:
                start = stop
            if publish is not None:
                publish()
            if not args.quiet:
                progress = f"{start}/{domain.count} work units committed"
                if offset:
                    progress += f", rank {offset} in the next unit"
                print(f"{identity[:12]} {progress}", file=sys.stderr, flush=True)
        if end < domain.count:
            write(store.stop, identity, run_id, "paused", "invocation_work_unit_limit",
                  {"message": "Invocation work-unit limit reached.", "max_tasks": args.max_tasks})
    except KeyboardInterrupt as error:
        reason = str(error) if isinstance(error, StopRequested) else "sigint"
        retry(store.stop, identity, run_id, "interrupted", reason,
              {"message": "Interrupted at a committed checkpoint."}, attempts=3)
        raise
    except (toolbox.SearchLimit, WorkerLost, MemoryError, DiskBudget, sqlite3.OperationalError) as error:
        if isinstance(error, sqlite3.OperationalError) and getattr(error, "sqlite_errorcode", None) != sqlite3.SQLITE_FULL:
            if is_busy(error):
                write(store.stop, identity, run_id, "paused", "sqlite_busy", {"message": str(error)})
                return
            write(store.stop, identity, run_id, "interrupted", "sqlite_error", {"message": str(error)})
            raise
        reason, detail = stopped_for(error, settings)
        if isinstance(error, sqlite3.OperationalError):
            store.configure_disk(args.disk_mib)
        failure = (error.unit, error.candidate) if isinstance(error, CertificateLimit) else None
        write(store.stop, identity, run_id, "resource_limited", reason, detail, failure=failure)
    except Exception as error:
        write(store.stop, identity, run_id, "interrupted", "coordinator_error",
              {"message": str(error) or type(error).__name__})
        raise
    finally:
        if pool is not None:
            pool.close()
        registry.remove(run_id)
        store.checkpoint()
        if publish is not None:
            publish(force=True)


def output(value, path=None):
    data = json.dumps(value, indent=2, sort_keys=True, default=str) + "\n"
    if path is None:
        print(data, end="")
    else:
        with open(path, "x", encoding="utf-8") as file:
            file.write(data)


def state_option(parser):
    parser.add_argument("--state-dir", type=Path, default=argparse.SUPPRESS,
                        help="per-user coordinator and dashboard registry")


def run_options(parser, *, overrides=False):
    descriptions = {
        "memory_mib": "total coordinator and worker budget in MiB",
        "disk_mib": "SQLite database and journal budget in MiB",
        "batch": "maximum work units per batch",
        "certificate_bytes": "exclusive serialized certificate-byte ceiling per batch",
        "max_tasks": "pause after committing this many work units",
        "visit_limit": "coefficient tree visits per work unit",
        "seconds_per_batch": "deadline for one batch",
        "max_half_period": "override the theta checker half-period evaluation limit",
    }
    for key, default in RUN_DEFAULTS.items():
        aliases = {"memory_mib": ["--memory-mb"], "certificate_bytes": ["--certificate-budget-bytes"]}
        parser.add_argument("--" + key.replace("_", "-"), *aliases.get(key, []), type=int, default=None if overrides else default,
                            help=descriptions.get(key))
    journal_option(parser)
    parser.add_argument("--quiet", action="store_true")
    parser.add_argument("--retry-unevaluated", action="store_true",
                        help="retry recorded unevaluated candidates after successful domain enumeration")


def validate_run(args):
    workers = toolbox.integer(args.workers, "workers", 1, 64)
    toolbox.integer(args.memory_mib, "memory MiB", 64 * (workers + 1), 1_000_000)
    toolbox.integer(args.disk_mib, "disk MiB", 1, 1_000_000)
    toolbox.integer(args.batch, "batch size", 1, 256)
    toolbox.integer(args.seconds_per_batch, "batch timeout in seconds", 1, 86400)
    toolbox.integer(args.visit_limit, "coefficient tree visit limit", 1, 100_000_000)
    for key in ("max_tasks", "certificate_bytes", "max_half_period"):
        value = getattr(args, key)
        if value is not None:
            toolbox.integer(value, key.replace("_", " "), 1,
                            MAX_THETA_HALF_PERIOD if key == "max_half_period" else 2**63 - 1)


def journal_option(parser):
    parser.add_argument("--journal-mode", choices=("delete", "wal"), help="explicitly switch SQLite journaling mode")


def main(argv=None):
    sys.set_int_max_str_digits(0)
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    from . import proof_cli
    proof_cli.options(actions.add_parser("proof", help="offline proof and obligation index"))
    actions.add_parser("adapters")
    queue = actions.add_parser("submit")
    queue.add_argument("db", type=Path)
    queue.add_argument("config", type=Path)
    queue.add_argument("--disk-mib", type=int, default=256)
    journal_option(queue)
    run = actions.add_parser("run")
    run.add_argument("db", type=Path)
    run.add_argument("--job")
    run_options(run)
    state_option(run)
    run.add_argument("--run-id", help=argparse.SUPPRESS)
    run.add_argument("--log-path", help=argparse.SUPPRESS)
    run.add_argument("--publish-dashboard", type=Path, help="atomically update a dashboard snapshot file")
    run.add_argument("--dashboard-references", help="reference job for the dashboard snapshot")
    targeted = actions.add_parser("retry-incomplete", help="retry only recorded incomplete evaluations")
    targeted.add_argument("db", type=Path)
    targeted.add_argument("--job", required=True)
    targeted.set_defaults(**dict(RUN_DEFAULTS, batch=1, quiet=True, retry_unevaluated=True))
    targeted.add_argument("--max-half-period", type=int)
    targeted.add_argument("--memory-mib", "--memory-mb", type=int)
    targeted.add_argument("--certificate-bytes", "--certificate-budget-bytes", type=int)
    targeted.add_argument("--disk-mib", type=int)
    targeted.add_argument("--seconds-per-batch", type=int)
    journal_option(targeted)
    state_option(targeted)
    status = actions.add_parser("report", aliases=["status", "resources"])
    status.add_argument("db", type=Path)
    status.add_argument("job", nargs="?")
    status.add_argument("--limit", type=int, default=10)
    status.add_argument("--config", action="store_true", help="include the exact original domain")
    query = actions.add_parser("query", aliases=["analyze"], help="rank every stored candidate by objective")
    query.add_argument("db", type=Path, nargs="?")
    query.add_argument("--job")
    query.add_argument("--limit", type=int)
    jobs = actions.add_parser("jobs")
    jobs.add_argument("db", type=Path, nargs="?")
    export = actions.add_parser("export")
    export.add_argument("db", type=Path, nargs="?")
    export.add_argument("candidate", nargs="?")
    export.add_argument("output", type=Path, nargs="?")
    verify = actions.add_parser("verify")
    verify.add_argument("certificate", type=Path)
    scratch = actions.add_parser("scratch-run", help="evaluate a bounded occurrence manifest in a fresh scratch database")
    scratch.add_argument("manifest", type=Path)
    scratch.add_argument("--scratch-dir", type=Path)
    claims = actions.add_parser("scratch-claims", help="list or remove claims from the local scratch registry")
    claims.add_argument("maintenance", choices=("list", "prune-failed", "clear-scratch-claims"))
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
    migration.add_argument("--to", type=int, choices=(1, 2, 3), default=1, help="rollback target schema")
    journal_option(migration)
    from .ops import add_commands, dispatch
    from .api import add_shared_options, run_shared, shared_command
    from .catalogue import RESEARCH_FILTERS

    add_commands(actions, state_option, run_options)
    add_shared_options(actions, query, export, jobs)
    from . import paired_log
    paired_log.add_cli(actions.add_parser("paired-log", help="test finite common-translation countermodels"))
    args = parser.parse_args(argv)
    args.state_dir = getattr(args, "state_dir", None)
    try:
        if args.action == "proof":
            return proof_cli.dispatch(args, output)
        if args.action == "paired-log":
            return paired_log.dispatch(args, output)
        if shared_command(args):
            return run_shared(args, output)
        if args.action in {"query", "analyze"} and any(getattr(args, key) is not None for key in RESEARCH_FILTERS):
            raise ValueError("research-objective filters require the catalogue query without a legacy database argument")
        if args.action == "analyze" and args.db is None:
            raise ValueError("analyze requires a database")
        if args.action in {"ops", "dashboard"}:
            return dispatch(args, output, validate_run)
        if args.action == "adapters":
            output(CAPABILITIES)
            return 0
        if args.action == "scratch-run":
            from .scratch import manifest_body, scratch_run

            receipt = scratch_run(manifest_body(args.manifest), args.scratch_dir)
            output(receipt)
            return 0 if receipt["status"] == "completed" else 3
        if args.action == "scratch-claims":
            from .scratch import scratch_claims

            output(scratch_claims(args.maintenance))
            return 0
        if args.action == "verify":
            certificate = read(args.certificate)
            result = replay(certificate)
            source = certificate["source_revision"]
            recorded = source["checker_sha256"]
            compatible = recorded in COMPATIBLE_CHECKERS
            current = fingerprint() if compatible else recorded
            output(dict(result, checker_sha256=current, recorded_checker_sha256=recorded,
                        source_revision=source, compatible=compatible))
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
        if args.action in {"report", "status", "resources", "export", "run", "jobs", "migrate-db", "query", "analyze",
                           "retry-incomplete"} and not args.db.is_file():
            raise ValueError("database does not exist")
        disk = getattr(args, "disk_mib", None)
        if disk is not None:
            toolbox.integer(disk, "disk MiB", 1, 1_000_000)
        if args.action == "retry-incomplete":
            args.publish_dashboard = args.run_id = args.log_path = None
        if args.action in {"run", "retry-incomplete"}:
            if args.publish_dashboard is not None:
                if args.job is None:
                    raise ValueError("--publish-dashboard requires --job")
                sidecars = {Path(str(args.db.resolve()) + suffix) for suffix in ("", "-journal", "-wal", "-shm")}
                if (args.publish_dashboard.resolve() in sidecars or
                        args.publish_dashboard.exists() and args.publish_dashboard.samefile(args.db)):
                    raise ValueError("publish the dashboard to a separate file from the database")
            validate_run(args)
            if args.run_id and not args.job:
                raise ValueError("a registered run ID requires a job ID")
            memory_limit(args.memory_mib // (args.workers + 1))
        if args.action == "migrate-db" and args.rollback:
            with closing(connect(args.db, mode="rw")) as db:
                rollback(db, args.to)
                output({"schema_version": schema_version(db)})
            return 0
        read_only = args.action in {"report", "status", "resources", "jobs", "export", "query", "analyze"}
        with Store(args.db, disk if args.action not in {"run", "retry-incomplete"} else None, read_only=read_only,
                   journal_mode=getattr(args, "journal_mode", None), announce_upgrade=True) as store:
            if args.action == "ingest-snapshot":
                limit = toolbox.integer(args.limit, "handoff highlight limit", 0, 100)
                report = ingest_snapshot(args.snapshot, store, job_id=args.job, limit=limit)
                output(report)
                return 3 if report["counts"].get("rejected") else 0
            if args.action == "migrate-db":
                output({"schema_version": schema_version(store.db)})
            elif args.action == "submit":
                config = read(args.config)
                suite = isinstance(config, dict) and config.get("mode") == "suite"
                if suite:
                    toolbox.fields(config, "mode jobs", required="mode jobs")
                    domains = [Domain(entry) for entry in toolbox.array(config["jobs"], "suite jobs", 1, 64)]
                else:
                    domains = [Domain(config)]
                source, revision = source_record(), execution_hash()
                submissions = [dict(job=store.add_job(domain, source, revision), work_units=domain.count,
                                    priority=domain.priority) for domain in domains]
                output({"jobs": submissions} if suite else submissions[0])
            elif args.action == "retry-incomplete":
                run_job(store, args.job, args, targeted=True)
                result = store.report(args.job, 5)
                output(result)
                return 3 if result["incomplete_evaluations"] or result["legacy_deferred_evaluations"] or (
                    result["domain_enumerated"] and not result["evaluation_completed"]) else 0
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
                    reports.append(store.report(identity, 5, include_analysis=False))
                output(reports[0] if len(reports) == 1 else {"jobs": reports})
                return 0 if all(r["status"] == "completed" for r in reports) else 3
            elif args.action in {"report", "status", "resources"}:
                limit = toolbox.integer(args.limit, "report limit", 0, 10000)
                with store.scan_snapshot():
                    identities = [args.job] if args.job else [job["id"] for job in store.jobs()]
                    reports = [store.report(identity, limit, include_config=args.config, include_frontier=args.action == "report",
                                            include_analysis=args.action == "report")
                               for identity in identities]
                    result = reports[0] if args.job else {"database": str(args.db.resolve()), "jobs": reports}
                    if args.action == "report":
                        result["database_analysis" if args.job else "analysis"] = store.query(limit)
                output(result)
            elif args.action in {"query", "analyze"}:
                limit = toolbox.integer(10 if args.limit is None else args.limit, "query limit", 0, 10000)
                output(store.query(limit, identity=args.job))
            elif args.action == "jobs":
                output(store.jobs())
            else:
                output(store.export(args.candidate), args.output)
        return 0
    except (ValueError, TypeError, KeyError, OSError, sqlite3.Error) as error:
        parser.exit(2, f"{args.action}: {error}\n")
    except KeyboardInterrupt:
        return 130
