"""Ubuntu coordinator, dashboard, and consolidated reporting commands."""

import json
import os
from pathlib import Path
import select
import shlex
import signal
import sqlite3
import subprocess
import sys
from time import monotonic, sleep
from types import SimpleNamespace
from uuid import uuid4

from .resources import ENGINE, LIMIT_FLAGS, RUN_DEFAULTS
from .runtime import Registry, assess
from .sqlite_access import snapshot
from .store import RESUMABLE, Store


def add_commands(actions, state_option, run_options):
    ops = actions.add_parser("ops", help="operate search coordinators and dashboards")
    state_option(ops)
    commands = ops.add_subparsers(dest="operation", required=True)
    for name, help_text in (("ps", "list search coordinators"), ("dashboards", "list dashboard listeners")):
        sub = commands.add_parser(name, help=help_text)
        state_option(sub)
        sub.add_argument("--clean", action="store_true", help="remove stale local registry entries")
    stop = commands.add_parser("stop", help="request a graceful stop and wait for the coordinator")
    state_option(stop)
    selection = stop.add_mutually_exclusive_group(required=True)
    selection.add_argument("--job")
    selection.add_argument("--pid", type=int)
    selection.add_argument("--all", action="store_true")
    stop.add_argument("--wait", type=int, default=30, metavar="SECONDS")

    start = commands.add_parser("start", help="start a specification or an existing job in the background")
    start.add_argument("db", type=Path)
    start.add_argument("spec_or_job")
    start.add_argument("--log", type=Path)
    state_option(start)
    run_options(start, overrides=True)

    resume = commands.add_parser("resume", help="resume selected work from its committed checkpoint")
    resume.add_argument("db", type=Path)
    selection = resume.add_mutually_exclusive_group()
    selection.add_argument("--job")
    selection.add_argument("--all-incomplete", action="store_true")
    state_option(resume)
    run_options(resume, overrides=True)

    export = commands.add_parser("export-report", help="write JSON and Markdown reports for one or more databases")
    export.add_argument("databases", nargs="+", type=Path)
    export.add_argument("--out", required=True, type=Path, help="output basename or a .json/.md path")
    from .dashboard import dashboard_options

    dashboard = actions.add_parser("dashboard", help="serve a read-only loopback dashboard")
    dashboard_options(dashboard)
    state_option(dashboard)


def public_record(record):
    return {key: value for key, value in record.items() if key not in {"command", "cwd"}}


def search_record(record, *, inspect=True):
    with Store(record["db"], read_only=True) as store, snapshot(store.db):
        identity = store.coordinator(record["job"])
        if not identity or any(identity[key] != record.get(key) for key in identity):
            raise ValueError("registry entry does not match the job's coordinator")
        job = store.job(record["job"], inspect=inspect)
    return job


def list_processes(registry, kind, clean):
    rows = []
    for record in registry.records(kind):
        identity = assess(record)
        row = dict(public_record(record), identity=identity)
        if kind == "search":
            try:
                job = search_record(record)
                row.update({key: job[key] for key in (
                    "status", "heartbeat_age_seconds", "processing_rate", "cursor", "total",
                    "stop_reason", "detail", "suggested_resume_command")})
            except (OSError, ValueError, sqlite3.Error) as error:
                row.update(status="stale", stop_reason="unmatched_registry", detail={"message": str(error)})
                if getattr(error, "sqlite_errorcode", None) == sqlite3.SQLITE_READONLY_ROLLBACK:
                    row["stop_reason"] = "journal_recovery_required"
            if clean and identity in {"gone", "mismatch"}:
                try:
                    if row["stop_reason"] in {"stale_execution", "journal_recovery_required"}:
                        with Store(record["db"], announce_upgrade=True) as store:
                            if store.coordinator(record["job"]) == {
                                    key: record.get(key) for key in
                                    ("kind", "db", "job", "pid", "host", "run_id", "start", "command", "cwd", "managed")}:
                                store.reconcile(record["job"], record["run_id"])
                except (OSError, ValueError, sqlite3.Error) as error:
                    row["cleanup_error"] = str(error)
                    rows.append(row)
                    continue
                registry.remove(record["run_id"])
        else:
            row["status"] = {"verified": "running", "unavailable": "unverified"}.get(identity, "stale")
            if clean and identity in {"gone", "mismatch"}:
                registry.remove(record["run_id"])
        rows.append(row)
    return rows


def request_stop(registry, record, seconds):
    """Use a Linux pidfd for race-free signaling. Windows uses an owned stop file."""
    def verify():
        if assess(record) != "verified" or search_record(record, inspect=False)["status"] != "running":
            raise ValueError("refused to signal a process without a matching running coordinator identity")

    if sys.platform.startswith("linux") and hasattr(os, "pidfd_open") and hasattr(signal, "pidfd_send_signal"):
        try:
            descriptor = os.pidfd_open(record["pid"])
        except (OSError, OverflowError, TypeError, ValueError) as error:
            raise ValueError("refused to signal a process without a usable process handle") from error
        try:
            verify()
            signal.pidfd_send_signal(descriptor, signal.SIGTERM)
            if not select.select([descriptor], [], [], seconds)[0]:
                raise ValueError("coordinator has not exited; its graceful stop is still pending")
        finally:
            os.close(descriptor)
    else:
        verify()
        request = registry.path(record["run_id"], ".stop")
        try:
            request.touch(exist_ok=False)
        except FileExistsError:
            pass
        until = monotonic() + seconds
        while registry.path(record["run_id"], ".json").exists() and monotonic() < until:
            sleep(1)
        if registry.path(record["run_id"], ".json").exists():
            raise ValueError("coordinator has not exited; its graceful stop is still pending")
    with Store(record["db"], read_only=True) as store:
        return store.report(record["job"], 0)


def stop_jobs(args, registry, output):
    if not 1 <= args.wait <= 600:
        raise ValueError("--wait must be between 1 and 600 seconds")
    selected = [record for record in registry.records("search")
                if args.all or args.pid == record["pid"] or args.job == record["job"]]
    if not selected:
        raise ValueError("refused to signal: no matching registered coordinator")
    reports = []
    failed = False
    for record in selected:
        try:
            reports.append(request_stop(registry, record, args.wait))
        except (ValueError, OSError, OverflowError, sqlite3.Error) as error:
            failed = True
            reports.append(dict(public_record(record), error=str(error)))
    output({"jobs": reports})
    return 3 if failed else 0


def run_command(args, registry, path, job, validate_run):
    previous = job["resources"]
    settings = {key: (getattr(args, key) if getattr(args, key) is not None else
                      previous.get(key, default) if key != "max_tasks" else default)
                for key, default in RUN_DEFAULTS.items()}
    validate_run(SimpleNamespace(**settings))
    command = [sys.executable, "-B", str(ENGINE), "run", str(path), "--job", job["id"],
               "--state-dir", str(registry.directory)]
    for key, value in settings.items():
        if value is not None:
            command.extend((LIMIT_FLAGS[key], str(value)))
    if args.retry_unevaluated:
        command.append("--retry-unevaluated")
    if args.journal_mode:
        command.extend(("--journal-mode", args.journal_mode))
    if args.quiet:
        command.append("--quiet")
    return command


def launch(args, registry, output, validate_run):
    from .cli import execution_hash
    from .search import Domain
    from .verifier import read, source_record

    validate_run(SimpleNamespace(**{key: getattr(args, key) if getattr(args, key) is not None else default
                                    for key, default in RUN_DEFAULTS.items()}))
    path = args.db.resolve()
    spec = Path(args.spec_or_job)
    if spec.is_file():
        domain = Domain(read(spec))
        with Store(path, args.disk_mib or RUN_DEFAULTS["disk_mib"], journal_mode=args.journal_mode,
                   announce_upgrade=True) as store:
            identity = store.add_job(domain, source_record(), execution_hash())
            job = store.job(identity)
    else:
        with Store(path, read_only=True) as store:
            job = store.job(args.spec_or_job)
    if job["status"] not in RESUMABLE or job["status"] == "domain_enumerated_unevaluated" and not args.retry_unevaluated:
        raise ValueError(f"job cannot be started in state {job['status']}")
    run_id = uuid4().hex
    log = args.log or registry.directory / "logs" / (run_id + ".log")
    log = log.resolve()
    if args.log is None:
        log.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    cmd = run_command(args, registry, path, job, validate_run)
    cmd.extend(("--run-id", run_id, "--log-path", str(log)))
    flags = subprocess.CREATE_NEW_PROCESS_GROUP | subprocess.DETACHED_PROCESS if os.name == "nt" else 0
    with log.open("xb") as stream:
        process = subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=stream, stderr=subprocess.STDOUT,
                                   start_new_session=True, creationflags=flags)
    # Registration is written by the owner after SQLite accepts its claim. A short
    # run may already have exited, so consult the persisted run ID in that case.
    until = monotonic() + 15
    while process.poll() is None and not registry.path(run_id, ".json").exists() and monotonic() < until:
        sleep(1)
    if not registry.path(run_id, ".json").exists():
        with Store(path, read_only=True) as store:
            registered = store.job(job["id"], inspect=False)["coordinator_run_id"] == run_id
        if not registered:
            raise ValueError(f"coordinator did not register (PID {process.pid}); inspect {log}")
    output(dict(pid=process.pid, job=job["id"], run_id=run_id, database=str(path), log=str(log),
                monitor=shlex.join(["python3", str(ENGINE), "ops", "ps", "--state-dir", str(registry.directory)])))
    return 0


def resume(args, registry, output, validate_run):
    path = args.db.resolve(strict=True)
    # Opening the writable database lets SQLite finish rollback of a dead writer.
    # Its job lease is still checked atomically by the newly launched coordinator.
    with Store(path, announce_upgrade=True) as store:
        jobs = ([store.job(args.job)] if args.job else
                [job for job in store.jobs(pending=True)
                 if args.retry_unevaluated or job["status"] != "domain_enumerated_unevaluated"])
    if not args.job and not args.all_incomplete and len(jobs) > 1:
        raise ValueError("select --job or --all-incomplete when multiple jobs are pending")
    reports = []
    for job in jobs:
        if job["status"] not in RESUMABLE:
            raise ValueError(f"job cannot be resumed in state {job['status']}")
        if job["status"] == "domain_enumerated_unevaluated" and not args.retry_unevaluated:
            raise ValueError("use --retry-unevaluated to recheck the recorded evaluation failures")
        result = subprocess.run(run_command(args, registry, path, job, validate_run), stdout=subprocess.PIPE,
                                text=True, encoding="utf-8", env=dict(os.environ, PYTHONIOENCODING="utf-8"))
        if result.returncode not in (0, 3):
            if reports:
                output({"jobs": reports, "failed_job": job["id"], "returncode": result.returncode})
            return result.returncode
        reports.append(json.loads(result.stdout))
    output(reports[0] if len(reports) == 1 else {"jobs": reports})
    return 3 if any(job["status"] != "completed" for job in reports) else 0


def export_report(databases, out, output):
    reports = []
    for path in databases:
        with Store(path, read_only=True) as store, store.scan_snapshot():
            reports.append(dict(database=str(path.resolve()), analysis=store.query(5), jobs=[
                store.report(job["id"], 5, include_frontier=True) for job in store.jobs()]))
    base = out.with_suffix("") if out.suffix in {".json", ".md"} else out
    json_path, markdown_path = (Path(str(base) + suffix) for suffix in (".json", ".md"))
    if json_path.exists() or markdown_path.exists():
        raise FileExistsError("report destination already exists")
    lines = ["# Arithmetic engine report"]
    for report in reports:
        lines.extend(("", f"## `{report['database']}`"))
        for job in report["jobs"]:
            lines.extend(("", f"### `{job['id']}`", "",
                          f"- Status: {job['status']}",
                          f"- Work units: {job['cursor']} / {job['total']}",
                          f"- Evaluation: {job['evaluation_coverage']}",
                          f"- Unique certificates: {job['unique_results']}",
                          f"- Pareto memberships: {len(job['pareto_frontier'])}",
                          "- Proof-accessibility frontier entries by objective"))
            for objective, counts in job["proof_accessibility_frontier_counts"].items():
                lines.append(f"  - {objective.replace('_', ' ')} · {counts['shown']} shown, {counts['omitted']} omitted")
            if job["detail"]:
                lines.append(f"- Detail: {job['detail']['message']}")
            analysis = job["analysis"]
            lines.extend((f"- Candidates with a positive finite usable post-clearing window: "
                          f"{analysis['positive_usable_post_clearing_window_count']}",
                          "", "#### Objective rankings and benchmark comparisons", "", "```json",
                          json.dumps(analysis, indent=2, sort_keys=True), "```"))
            if job["incomplete_evaluations"] or job["legacy_deferred_evaluations"]:
                lines.extend(("", "#### Unresolved evaluations", "", "```json", json.dumps({
                    "candidates": job["incomplete_evaluations"], "legacy_positions": job["legacy_deferred_evaluations"]},
                    indent=2, sort_keys=True), "```"))
            lines.extend(("", "#### Resources", "", "```json",
                          json.dumps(job["resources"], indent=2, sort_keys=True), "```"))
            if job["pareto_frontier"]:
                lines.extend(("", "#### Pareto frontier", ""))
                lines.extend(f"- `{row['candidate']}` — {row['profile']['profile']}"
                             for row in job["pareto_frontier"])
            if job["suggested_resume_command"]:
                lines.extend(("", "#### Resume", "", "```sh", job["suggested_resume_command"], "```"))
    output({"databases": reports}, json_path)
    try:
        with markdown_path.open("x", encoding="utf-8") as stream:
            stream.write("\n".join(lines) + "\n")
    except OSError:
        json_path.unlink()
        raise
    output(dict(json=str(json_path), markdown=str(markdown_path)))
    return 0


def dispatch(args, output, validate_run):
    registry = Registry(args.state_dir)
    if args.action == "dashboard":
        from .dashboard import serve_dashboard

        return serve_dashboard(args, registry)
    if args.operation in {"ps", "dashboards"}:
        kind = "search" if args.operation == "ps" else "dashboard"
        output(list_processes(registry, kind, args.clean))
        return 0
    if args.operation == "stop":
        return stop_jobs(args, registry, output)
    if args.operation == "start":
        return launch(args, registry, output, validate_run)
    if args.operation == "resume":
        return resume(args, registry, output, validate_run)
    return export_report(args.databases, args.out, output)
