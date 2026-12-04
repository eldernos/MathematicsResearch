"""Serve the loopback Arithmetic Research Explorer and legacy JSON views."""

import argparse
from contextlib import closing
from collections import OrderedDict
from datetime import datetime, timezone
from fractions import Fraction
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from ipaddress import IPv4Address
import json
import os
from pathlib import Path
import re
import sqlite3
import sys
from tempfile import NamedTemporaryFile
from threading import Lock
from urllib.parse import urlsplit

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from arithmetic_engine.runtime import Registry, record_identity
from arithmetic_engine.api import APIError, ResearchAPI, check_host, handle_http
from arithmetic_engine.config import Config
from arithmetic_engine.explorer.projection import ExplorerData, handle_get
from arithmetic_engine.migration import schema_version
from arithmetic_engine.proof_accessibility import ProofFrontier, profiles
from arithmetic_engine.sqlite_access import connect, snapshot
from arithmetic_engine.store import Store, job_record
from arithmetic_engine.verifier import digest, encode

JOINT = "asymptotic/binary-joint/total=limsup enclosure/depth=limsup enclosure/odd=limit enclosure"
ASSETS = (
    ("/", "dashboard.html", "text/html"),
    ("/dashboard.css", "dashboard.css", "text/css"),
    ("/dashboard.js", "dashboard.js", "text/javascript"),
    ("/explorer/api.js", "explorer/api.js", "text/javascript"),
    ("/explorer/router.js", "explorer/router.js", "text/javascript"),
    ("/explorer/exact.js", "explorer/exact.js", "text/javascript"),
    ("/explorer/format.js", "explorer/format.js", "text/javascript"),
    ("/explorer/svg.js", "explorer/svg.js", "text/javascript"),
    ("/explorer/charts.js", "explorer/charts.js", "text/javascript"),
    ("/explorer/views.js", "explorer/views.js", "text/javascript"),
    ("/explorer/theme-init.js", "explorer/theme-init.js", "text/javascript"),
)
CSP = ("default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self'; connect-src 'self'; "
       "object-src 'none'; base-uri 'none'; form-action 'self'; frame-ancestors 'none'")
LOOPBACK = IPv4Address("127.0.0.1")
HERE = Path(__file__).resolve().parent
READ_BATCH = 256
RECEIPT_LIMIT = 32
PROOF_LIMIT = 10


def intervals(profile):
    objectives = profile["objectives"]
    x, y = (tuple(map(Fraction, objectives[name]["bounds"])) for name in ("off_radix_rate", "radix_depth_rate"))
    return x, y


def project(points):
    """Keep points unless a two-coordinate dominance test is rigorous."""
    ordered = sorted(points, key=lambda point: point["x"][1])
    i, best = 0, None
    projected = set()
    for point in sorted(points, key=lambda point: point["x"][0]):
        x, y = point["x"][0], point["y"][0]
        while i < len(ordered) and ordered[i]["x"][1] <= x:
            other = ordered[i]
            upper = other["y"][1], other["x"][1]
            best = upper if best is None else min(best, upper)
            i += 1
        if best is None or best >= (y, x):
            projected.add(point["id"])
    return projected


def segments(points):
    ordered = sorted(points, key=lambda p: (sum(p["x"]), -sum(p["y"])))
    return [[a["id"], b["id"]] for a, b in zip(ordered, ordered[1:])
            if a["x"][1] <= b["x"][0] and a["y"][0] >= b["y"][1]]


def job_info(db, path, identity):
    work = job_record(db, path, identity, incomplete_limit=RECEIPT_LIMIT + 1)
    work["search_mode"] = work["config"].get("mode")
    del work["config"], work["source"]
    work["unique"] = db.execute("SELECT count(*) FROM job_candidates WHERE job=?", (identity,)).fetchone()[0]
    work["incomplete_count"] = incomplete_count(db, identity)
    details = work["incomplete_evaluations"]
    legacy = work.get("legacy_deferred_evaluations", [])
    work["incomplete_evaluations_truncated"] = len(details) + len(legacy) > RECEIPT_LIMIT
    del details[RECEIPT_LIMIT:]
    del legacy[RECEIPT_LIMIT - len(details):]
    for candidate in details:
        candidate["input_exact"] = encode(candidate["input_json"])
        candidate["required_resource_exact"] = encode(candidate["required_resource_json"])
    return work


def incomplete_count(db, identity):
    version = schema_version(db)
    if version < 3:
        return 0
    if version == 3:
        return db.execute("SELECT COUNT(*) FROM deferred_evaluations WHERE job=?", (identity,)).fetchone()[0]
    exact = db.execute("SELECT COUNT(*) FROM incomplete_evaluations WHERE job_id=? AND retry_status <> 'resolved'",
                       (identity,)).fetchone()[0]
    legacy = db.execute("""SELECT COUNT(*) FROM deferred_evaluations d WHERE d.job=? AND NOT EXISTS (
        SELECT 1 FROM incomplete_evaluations i WHERE i.job_id=d.job AND i.work_unit_index=d.work_unit
        AND COALESCE(i.sub_rank,'')=d.rank)""", (identity,)).fetchone()[0]
    return exact + legacy


def candidate(identity, specification, profile, label=None):
    if specification["target"] != {"2": "1"} or specification["b"] != 2:
        return None
    x, y = intervals(profile)
    return {"id": identity, "x": x, "y": y, "reference": label, "nodes": specification["nodes"],
            "coefficients": specification["coefficients"], "slopes": specification["slopes"]}


def read_rows(db, job, after, reference):
    rows = db.execute("""
        SELECT j.rowid AS sequence, j.candidate, c.certificate
        FROM job_candidates j JOIN candidates c ON c.id=j.candidate
        WHERE j.job=? AND j.rowid>? ORDER BY j.rowid LIMIT ?
        """, (job, after, READ_BATCH)).fetchall()
    references = []
    if reference is not None:
        references = db.execute("""
            SELECT c.id,j.label,c.certificate FROM job_candidates j
            JOIN candidates c ON c.id=j.candidate WHERE j.job=? ORDER BY j.rowid LIMIT 32
            """, (reference,)).fetchall()
    return rows, references


def decode_point(identity, data, label=None):
    certificate = json.loads(data)
    profile = next((p for p in certificate["result"].get("profiles", []) if p["profile"] == JOINT), None)
    return candidate(identity, certificate["input"], profile, label) if profile is not None else None


def point_json(point, projected, search_projection):
    def display(bounds):
        lo, hi = bounds
        return {"mid": str((lo+hi)/2), "lo": str(lo), "hi": str(hi), "exact": [str(lo), str(hi)]}

    return dict(point, x=display(point["x"]), y=display(point["y"]),
                projected=point["id"] in projected, search=point["id"] in search_projection)


def worker_status(path, job):
    if job["status"] not in {"incomplete_search", "complete"} and (path is None or job.get("coordinator_run_id")):
        return {"state": job["status"], "label": job["status"].replace("_", " ").capitalize()}
    if path is None:
        return {"state": "checkpoint", "label": "Database checkpoint"}
    started = path / "started.utc"
    exit_file = path / "run.exit"
    state = {"started": started.read_text(encoding="ascii").strip() if started.is_file() else None}
    if exit_file.is_file():
        code = exit_file.read_text(encoding="ascii").strip()
        return dict(state, state="stopped", label="Search finished" if job["status"] in {"complete", "completed"} else "Worker stopped",
                    exit_code=code)
    return dict(state, state="unverified", label="Legacy execution identity unavailable")


class Dashboard:
    def __init__(self, database, job, reference=None, run_state=None, *, recover_journal=False):
        self.database = database.resolve()
        if recover_journal:
            with closing(connect(self.database, mode="rw")) as recover:
                recover.execute("SELECT name FROM sqlite_schema LIMIT 1").fetchone()
        self.job = job
        self.reference = reference
        self.run_state = run_state
        self.search_points = []
        self.last_row = 0
        self.proof = ProofFrontier()
        self.projection_lock = Lock()

    def connection(self):
        db = connect(self.database, mode="ro")
        db.row_factory = sqlite3.Row
        return db

    def snapshot(self):
        with self.projection_lock:
            return self.update_projection()

    def update_projection(self):
        with closing(self.connection()) as db, snapshot(db):
            status = job_info(db, self.database, self.job)
            rows, reference_rows = read_rows(db, self.job, self.last_row, self.reference)
        # Parse the certificates and update the projection after releasing SQLite's read lock.
        by_coordinate = {(point["x"], point["y"]): point for point in self.search_points}
        for sequence, identity, data in rows:
            cert = json.loads(data)
            adapter = cert["adapter"]
            for profile in profiles(adapter, cert["input"], cert["result"]):
                self.proof.add(identity, adapter, profile, encode(profile["scope"]))
            point = decode_point(identity, data)
            if point is None:
                continue
            key = point["x"], point["y"]
            prev = by_coordinate.get(key)
            if prev is None or (len(point["nodes"]), identity) < (len(prev["nodes"]), prev["id"]):
                by_coordinate[key] = point
        search = by_coordinate.values()
        search_projection = project(search)
        self.search_points = sorted((p for p in search if p["id"] in search_projection),
                                    key=lambda p: (p["x"], p["y"], p["id"]))
        if rows:
            self.last_row = rows[-1]["sequence"]
        references = [point for identity, label, data in reference_rows
                      if (point := decode_point(identity, data, label or identity[:8])) is not None]
        projected = project(self.search_points + references)
        visible = {p["id"]: p for p in self.search_points + references}
        return {"job": self.job, "progress": status, "worker": worker_status(self.run_state, status),
                "has_live_analysis": True,
                "captured_at": datetime.now(timezone.utc).isoformat(),
                "search_frontier": len(self.search_points), "projection_catching_up": len(rows) == READ_BATCH,
                **self.proof.report(PROOF_LIMIT),
                "segments": {"search": segments(self.search_points),
                             "combined": segments([p for p in visible.values() if p["id"] in projected])},
                "points": [point_json(p, projected, search_projection) for p in visible.values()]}

    def analysis(self, *, scoped=False):
        with Store(self.database, read_only=True) as store:
            if not scoped:
                return store.query(10)
            report = store.report(self.job, 10, include_frontier=True)
            return dict(report["analysis"], pareto_frontier=report["pareto_frontier"])

    def publish(self, path):
        """Publish one atomic, self-contained view of a committed checkpoint."""
        snapshot = self.snapshot()
        certificates = {}
        with closing(self.connection()) as db:
            identities = {row["id"] for row in snapshot["points"]}
            identities.update(row["candidate"] for row in snapshot["proof_accessibility_frontier"])
            for identity in sorted(identities):
                row = db.execute("SELECT certificate FROM candidates WHERE id=?", (identity,)).fetchone()
                certificates[identity] = row[0]
        temporary = NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent,
                                       prefix=f".{path.name}-", delete=False)
        pending = Path(temporary.name)
        try:
            with temporary:
                json.dump({"frontier": snapshot, "certificates": certificates}, temporary, allow_nan=False)
            os.replace(pending, path)
        finally:
            pending.unlink(missing_ok=True)
        return snapshot["projection_catching_up"]

    def certificate(self, identity):
        with closing(self.connection()) as db:
            row = db.execute("""
                SELECT c.certificate FROM candidates c JOIN job_candidates j ON j.candidate=c.id
                WHERE c.id=? AND j.job IN (?,?) LIMIT 1
                """, (identity, self.job, self.reference)).fetchone()
        return row[0] if row else None


class PublishedDashboard:
    """Serve the coordinator's last complete snapshot without opening SQLite."""

    def __init__(self, path, job, run_state=None):
        self.path = path
        self.job = job
        self.run_state = run_state

    def read(self):
        payload = json.loads(self.path.read_text(encoding="utf-8"))
        if payload["frontier"]["job"] != self.job:
            raise ValueError("snapshot belongs to a different job")
        return payload

    def snapshot(self):
        result = self.read()["frontier"]
        return dict(result, has_live_analysis=False, worker=worker_status(self.run_state, result["progress"]))

    def certificate(self, identity):
        return self.read()["certificates"].get(identity)


class MultiDashboard:
    """Serve only explicitly configured databases or files in a single directory."""

    def __init__(self, directory=None, databases=()):
        self.directory = directory.resolve(strict=True) if directory else None
        if self.directory is not None and not self.directory.is_dir():
            raise ValueError("--dir must name a directory")
        self.databases = tuple(path.resolve(strict=True) for path in databases)
        if any(not path.is_file() for path in self.databases):
            raise ValueError("--dbs requires database files")
        self.details = OrderedDict()
        self.details_lock = Lock()
        self.directory_lock = Lock()
        self.directory_mtime = None
        self.path_index = {digest(str(path)): path for path in sorted(set(self.databases))}

    def paths(self):
        if self.directory is not None:
            with self.directory_lock:
                mtime = self.directory.stat().st_mtime_ns
                if mtime != self.directory_mtime:
                    paths = [path for path in self.directory.iterdir() if not path.is_symlink() and
                             path.suffix.lower() in {".sqlite", ".sqlite3", ".db"} and path.is_file()]
                    self.path_index = {digest(str(path)): path for path in sorted(paths)}
                    self.directory_mtime = mtime
        return self.path_index

    def listing(self):
        databases = []
        for key, path in self.paths().items():
            row = dict(id=key, name=path.name, path=str(path), jobs=[])
            try:
                with Store(path, read_only=True) as store, snapshot(store.db):
                    for job in store.jobs():
                        row["jobs"].append(dict(job, incomplete_count=incomplete_count(store.db, job["id"])))
            except (OSError, ValueError, sqlite3.Error) as error:
                row["error"] = str(error)
            databases.append(row)
        return {"databases": databases}

    def select(self, key, job):
        path = self.path_index.get(key) or self.paths().get(key)
        if path is None or path.is_symlink() or not path.is_file():
            return None
        info = path.stat()
        identity = (key, job, info.st_dev, info.st_ino)
        with self.details_lock:
            selected = self.details.get(identity)
            if selected is not None:
                self.details.move_to_end(identity)
                return selected
        with closing(connect(path, mode="ro")) as db:
            if db.execute("SELECT 1 FROM jobs WHERE id=?", (job,)).fetchone() is None:
                return None
        with self.details_lock:
            selected = self.details.setdefault(identity, Dashboard(path, job))
            self.details.move_to_end(identity)
            if len(self.details) > 16:
                self.details.popitem(last=False)
            return selected


def make_handler(dashboard, research_api=None):
    explorer = ExplorerData(research_api.catalogue) if research_api is not None else None
    assets = {route: (name, content_type) for route, name, content_type in ASSETS}

    class Handler(BaseHTTPRequestHandler):
        def end_headers(self):
            self.send_header("Referrer-Policy", "no-referrer")
            self.send_header("Cross-Origin-Resource-Policy", "same-origin")
            super().end_headers()

        def respond(self, status, content_type, data, download=None, retry_after=None):
            self.send_response(status)
            self.send_header("Content-Type", f"{content_type}; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Content-Security-Policy", CSP)
            if retry_after is not None:
                self.send_header("Retry-After", str(retry_after))
            if download:
                self.send_header("Content-Disposition", f'attachment; filename="{download}"')
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self):
            try:
                check_host(self, LOOPBACK)
                path = urlsplit(self.path).path
                if (path.startswith("/api/v1/explorer/") or
                        self.headers.get("Accept") == "application/octet-stream" and
                        re.fullmatch(r"/api/v1/certificates/[0-9a-f]{64}/export", path)):
                    handle_get(self, explorer, LOOPBACK)
                    return
                if research_api is not None and path.startswith("/api/v1/"):
                    handle_http(self, research_api, LOOPBACK)
                    return
                if path in assets:
                    name, content_type = assets[path]
                    self.respond(HTTPStatus.OK, content_type, (HERE/name).read_bytes())
                    return
                selected = dashboard
                scoped = isinstance(dashboard, MultiDashboard)
                if path == "/api/explorer-mode":
                    self.json_response({"mode": "multi" if scoped else "single-job",
                                        "published": isinstance(dashboard, PublishedDashboard)})
                    return
                if scoped:
                    if path == "/api/databases":
                        self.json_response(dashboard.listing())
                        return
                    route = re.fullmatch(r"/api/db/([0-9a-f]{64})/jobs/([0-9a-f]{64})(/.*)", path)
                    selected = dashboard.select(*route.group(1, 2)) if route else None
                    path = "/api" + route[3] if route else ""
                if selected is not None and path == "/api/frontier":
                    self.json_response(selected.snapshot())
                    return
                if path == "/api/analysis" and isinstance(selected, Dashboard):
                    self.json_response(selected.analysis(scoped=scoped))
                    return
                match = re.fullmatch(r"/api/certificate/([0-9a-f]{64})", path)
                if match and selected is not None:
                    identity = match.group(1)
                    certificate = selected.certificate(identity)
                    if certificate is not None:
                        self.respond(HTTPStatus.OK, "application/json", certificate.encode("utf-8"),
                                     download=f"{identity[:12]}.json")
                        return
                self.respond(HTTPStatus.NOT_FOUND, "text/plain", b"Not found")
            except APIError as error:
                self.json_response({"error": str(error)}, status=error.status)
            except (sqlite3.Error, ValueError, FileNotFoundError):
                self.respond(HTTPStatus.SERVICE_UNAVAILABLE, "text/plain", b"Database snapshot temporarily unavailable")
            except (BrokenPipeError, ConnectionResetError):
                pass

        def json_response(self, payload, status=HTTPStatus.OK, retry_after=None):
            self.respond(status, "application/json", json.dumps(payload, allow_nan=False).encode("utf-8"),
                         retry_after=retry_after)

        def do_POST(self):
            if research_api is not None and self.path.startswith("/api/v1/"):
                handle_http(self, research_api, LOOPBACK)
            else:
                self.send_error(HTTPStatus.NOT_IMPLEMENTED, "Unsupported method ('POST')")

        def log_message(self, *args):
            pass

    return Handler


def dashboard_options(parser):
    parser.add_argument("database", type=Path, nargs="?")
    parser.add_argument("job", nargs="?")
    monitor = parser.add_mutually_exclusive_group()
    monitor.add_argument("--dir", type=Path, help="monitor all engine databases in this directory")
    monitor.add_argument("--dbs", type=Path, nargs="+", help="monitor these engine databases")
    parser.add_argument("--references")
    parser.add_argument("--run-state", type=Path)
    parser.add_argument("--published-snapshot", type=Path, help="serve the coordinator's snapshot file")
    parser.add_argument("--recover-journal", action="store_true",
                        help="permit SQLite to roll back an interrupted write while queries remain read-only")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--data-dir", type=Path, help="permanent data directory for /api/v1")
    parser.add_argument("--config-file", type=Path, help="configuration for /api/v1")
    parser.add_argument("--allow-requests", action=argparse.BooleanOptionalAction, default=None,
                        help="enable the bounded /api/v1 request queue")


def serve_dashboard(args, registry):
    multi = args.dir is not None or args.dbs is not None
    monitor = {}
    if multi:
        if any((args.database, args.job, args.published_snapshot, args.references, args.run_state, args.recover_journal)):
            raise ValueError("multi-database monitoring cannot be combined with single-job options")
        dashboard = MultiDashboard(args.dir, args.dbs or ())
        monitor = {"monitor_directory": str(dashboard.directory) if dashboard.directory else None,
                   "monitor_databases": [str(path) for path in dashboard.databases]}
        anchor = dashboard.directory or dashboard.databases[0]
    elif args.database is None or args.job is None:
        raise ValueError("supply a database and job, --dir, or --dbs")
    elif args.published_snapshot is not None:
        dashboard = PublishedDashboard(args.published_snapshot, args.job, args.run_state)
    else:
        if not args.database.is_file():
            raise ValueError("database does not exist")
        dashboard = Dashboard(args.database, args.job, args.references, args.run_state,
                              recover_journal=args.recover_journal)
    data_dir = getattr(args, "data_dir", None) or args.dir
    research = ResearchAPI(Config.load(data_dir=data_dir,
                                       state_dir=getattr(args, "state_dir", None),
                                       config_file=getattr(args, "config_file", None),
                                       allow_requests=getattr(args, "allow_requests", None)))
    with ThreadingHTTPServer(("127.0.0.1", args.port), make_handler(dashboard, research)) as server:
        record = record_identity("dashboard", anchor if multi else args.database, args.job, bind_host="127.0.0.1",
                                 port=server.server_port, published_snapshot=str(args.published_snapshot or ""), **monitor)
        with registry.registered(record):
            print(f"Dashboard listening on http://127.0.0.1:{server.server_port}", flush=True)
            try:
                server.serve_forever()
            except KeyboardInterrupt:
                pass
    return 0


def main():
    sys.set_int_max_str_digits(0)
    parser = argparse.ArgumentParser(description=__doc__)
    dashboard_options(parser)
    parser.add_argument("--state-dir", type=Path)
    args = parser.parse_args()
    try:
        return serve_dashboard(args, Registry(args.state_dir))
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
