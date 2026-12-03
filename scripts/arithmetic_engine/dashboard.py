"""Serve a read-only, loopback view of the ln 2 binary Pareto frontier."""

import argparse
from contextlib import closing
from datetime import datetime, timezone
from fractions import Fraction
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os
from pathlib import Path
import re
import sqlite3
import sys
from tempfile import NamedTemporaryFile

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from arithmetic_engine.runtime import Registry, record_identity
from arithmetic_engine.sqlite_access import connect, snapshot
from arithmetic_engine.store import Store, job_record
from arithmetic_engine.verifier import encode

JOINT = "asymptotic/binary-joint/total=limsup enclosure/depth=limsup enclosure/odd=limit enclosure"
ASSETS = {"/": ("dashboard.html", "text/html"), "/dashboard.css": ("dashboard.css", "text/css"),
          "/dashboard.js": ("dashboard.js", "text/javascript")}
HERE = Path(__file__).resolve().parent
READ_BATCH = 256
RECEIPT_LIMIT = 32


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
    del work["config"], work["source"]
    work["unique"] = db.execute("SELECT count(*) FROM job_candidates WHERE job=?", (identity,)).fetchone()[0]
    details = work["incomplete_evaluations"]
    legacy = work.get("legacy_deferred_evaluations", [])
    work["incomplete_evaluations_truncated"] = len(details) + len(legacy) > RECEIPT_LIMIT
    del details[RECEIPT_LIMIT:]
    del legacy[RECEIPT_LIMIT - len(details):]
    for candidate in details:
        candidate["input_exact"] = encode(candidate["input_json"])
        candidate["required_resource_exact"] = encode(candidate["required_resource_json"])
    return work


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
        return {"mid": float((lo+hi)/2), "lo": float(lo), "hi": float(hi), "exact": [str(lo), str(hi)]}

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

    def connection(self):
        db = connect(self.database, mode="ro")
        db.row_factory = sqlite3.Row
        return db

    def snapshot(self):
        with closing(self.connection()) as db, snapshot(db):
            status = job_info(db, self.database, self.job)
            rows, reference_rows = read_rows(db, self.job, self.last_row, self.reference)
        # Parse the certificates and update the projection after releasing SQLite's read lock.
        by_coordinate = {(point["x"], point["y"]): point for point in self.search_points}
        for sequence, identity, data in rows:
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
                "segments": {"search": segments(self.search_points),
                             "combined": segments([p for p in visible.values() if p["id"] in projected])},
                "points": [point_json(p, projected, search_projection) for p in visible.values()]}

    def analysis(self):
        with Store(self.database, read_only=True) as store:
            return store.query(10)

    def publish(self, path):
        """Publish one atomic, self-contained view of a committed checkpoint."""
        snapshot = self.snapshot()
        certificates = {}
        with closing(self.connection()) as db:
            for point in snapshot["points"]:
                identity = point["id"]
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


def make_handler(dashboard):
    class Handler(BaseHTTPRequestHandler):
        def respond(self, status, content_type, data, download=None):
            self.send_response(status)
            self.send_header("Content-Type", f"{content_type}; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Content-Security-Policy", "default-src 'self'; frame-ancestors 'none'")
            if download:
                self.send_header("Content-Disposition", f'attachment; filename="{download}"')
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self):
            host = self.headers.get('Host', '').split(':', 1)[0]
            if host not in {'127.0.0.1', 'localhost'}:
                self.respond(HTTPStatus.BAD_REQUEST, 'text/plain', b'Use the loopback address')
                return
            try:
                if self.path in ASSETS:
                    name, content_type = ASSETS[self.path]
                    self.respond(HTTPStatus.OK, content_type, (HERE/name).read_bytes())
                    return
                if self.path == "/api/frontier":
                    self.respond(HTTPStatus.OK, "application/json",
                                 json.dumps(dashboard.snapshot(), allow_nan=False).encode("utf-8"))
                    return
                if self.path == "/api/analysis" and isinstance(dashboard, Dashboard):
                    self.respond(HTTPStatus.OK, "application/json", json.dumps(dashboard.analysis()).encode("utf-8"))
                    return
                match = re.fullmatch(r"/api/certificate/([0-9a-f]{64})", self.path)
                if match:
                    identity = match.group(1)
                    certificate = dashboard.certificate(identity)
                    if certificate is not None:
                        self.respond(HTTPStatus.OK, "application/json", certificate.encode("utf-8"),
                                     download=f"{identity[:12]}.json")
                        return
                self.respond(HTTPStatus.NOT_FOUND, "text/plain", b"Not found")
            except (sqlite3.Error, ValueError, FileNotFoundError):
                self.respond(HTTPStatus.SERVICE_UNAVAILABLE, "text/plain", b"Database snapshot temporarily unavailable")
            except (BrokenPipeError, ConnectionResetError):
                pass

        def log_message(self, *args):
            pass

    return Handler


def dashboard_options(parser):
    parser.add_argument("database", type=Path)
    parser.add_argument("job")
    parser.add_argument("--references")
    parser.add_argument("--run-state", type=Path)
    parser.add_argument("--published-snapshot", type=Path, help="serve the coordinator's snapshot file")
    parser.add_argument("--recover-journal", action="store_true",
                        help="permit SQLite to roll back an interrupted write while queries remain read-only")
    parser.add_argument("--port", type=int, default=8765)


def serve_dashboard(args, registry):
    if args.published_snapshot is not None:
        dashboard = PublishedDashboard(args.published_snapshot, args.job, args.run_state)
    else:
        if not args.database.is_file():
            raise ValueError("database does not exist")
        dashboard = Dashboard(args.database, args.job, args.references, args.run_state,
                              recover_journal=args.recover_journal)
    with HTTPServer(("127.0.0.1", args.port), make_handler(dashboard)) as server:
        record = record_identity("dashboard", args.database, args.job, bind_host="127.0.0.1",
                                 port=server.server_port, published_snapshot=str(args.published_snapshot or ""))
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
