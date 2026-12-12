"""Single-writer checkpoints for the opt-in Phase 54 searches."""

import json
import os
import signal
import sqlite3
import threading
from contextlib import closing, contextmanager
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
from uuid import uuid4


def encode(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def utc():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def write_json(path, value):
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_bytes((encode(value) + "\n").encode("utf-8"))
    temporary.replace(path)


@contextmanager
def writer(path):
    with path.open("a+b") as handle:
        if os.name == "nt":
            import msvcrt

            handle.seek(0)
            try:
                msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
            except OSError as exc:
                raise ValueError(f"writer already holds {path}") from exc
        else:
            import fcntl

            try:
                fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError as exc:
                raise ValueError(f"writer already holds {path}") from exc
        yield


def readonly(path):
    return sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)


def cursor(db):
    return db.execute("SELECT coalesce(max(cursor),0) FROM stages").fetchone()[0]


def status(db, full=False):
    metadata = json.loads(db.execute("SELECT value FROM metadata").fetchone()[0])
    rows = db.execute("SELECT cursor,summary,committed FROM stages ORDER BY cursor" +
                      ("" if full else " DESC LIMIT 1"))
    stages = [{"cursor": i, "summary": json.loads(s), "committed": t} for i, s, t in rows]
    failure = db.execute("SELECT cursor,error,utc FROM failures ORDER BY rowid DESC LIMIT 1").fetchone()
    return {**metadata, "cursor": cursor(db), "stages": stages, "latest_failure": failure}


def read_status(job, full=False):
    with closing(readonly(job / "search.sqlite")) as db:
        db.execute("BEGIN")
        return status(db, full)


def records(db):
    return [json.loads(row[0]) for row in db.execute("SELECT result FROM stages ORDER BY cursor")]


def export(job):
    with closing(readonly(job / "search.sqlite")) as db:
        db.execute("BEGIN")
        return {"run": status(db), "stages": records(db)}


def snapshot(job, target):
    with target.open("xb"):
        pass
    try:
        with closing(readonly(job / "search.sqlite")) as source, closing(sqlite3.connect(target)) as copy:
            source.backup(copy, pages=128)
            integrity = copy.execute("PRAGMA integrity_check").fetchall()
            if integrity != [("ok",)]:
                raise ValueError(f"snapshot integrity: {integrity}")
            committed = cursor(copy)
        return {"cursor": committed, "integrity": "ok", "sha256": digest(target), "bytes": target.stat().st_size}
    except BaseException:
        target.unlink()
        raise


def run(job, metadata, stages, batches, evaluate, summarize, sqlite_mib):
    if batches < 1:
        raise ValueError("--batches must be positive")
    job.mkdir(parents=True, exist_ok=True)
    metadata = {**metadata, "total": len(stages), "sqlite_mib": sqlite_mib}
    with writer(job / "writer.lock"), closing(sqlite3.connect(job / "search.sqlite", timeout=10)) as db:
        db.execute("PRAGMA synchronous=FULL")
        page_size = db.execute("PRAGMA page_size").fetchone()[0]
        db.execute(f"PRAGMA max_page_count={sqlite_mib * 1024**2 // page_size}")
        db.executescript("""
            CREATE TABLE IF NOT EXISTS metadata (value TEXT NOT NULL);
            CREATE TABLE IF NOT EXISTS stages (
                cursor INTEGER PRIMARY KEY, result TEXT NOT NULL, summary TEXT NOT NULL, committed TEXT NOT NULL);
            CREATE TABLE IF NOT EXISTS failures (cursor INTEGER NOT NULL, error TEXT NOT NULL, utc TEXT NOT NULL);
        """)
        old = db.execute("SELECT value FROM metadata").fetchone()
        if old is not None and old[0] != encode(metadata):
            raise ValueError("resume requires identical manifest and code")
        if old is None:
            with db:
                db.execute("INSERT INTO metadata VALUES (?)", (encode(metadata),))
        start = cursor(db)
        stop_at = min(start + batches, len(stages))
        state = {"pid": os.getpid(), "run_id": uuid4().hex, "status": "running", "cursor": start}
        stop = threading.Event()
        done = threading.Event()

        def heartbeat():
            while not done.is_set():
                write_json(job / "heartbeat.json", {**state, "stop_requested": stop.is_set(), "utc": utc()})
                done.wait(5)

        def request_stop(*_):
            stop.set()

        handlers = {sig: signal.signal(sig, request_stop) for sig in (signal.SIGINT, signal.SIGTERM)}
        pulse = threading.Thread(target=heartbeat)
        pulse.start()
        print(encode({**metadata, **state, "stop_at": stop_at, "utc": utc()}), flush=True)
        outcome = "interrupted"
        try:
            for i in range(start, stop_at):
                if stop.is_set():
                    break
                result = evaluate(stages[i], db)
                now = utc()
                summary = summarize(result)
                with db:
                    db.execute("INSERT INTO stages VALUES (?, ?, ?, ?)",
                               (i + 1, encode(result), encode(summary), now))
                state["cursor"] = i + 1
                write_json(job / "checkpoint.json", {**status(db), **state})
                print(encode({"cursor": i + 1, "summary": summary, "committed": now}), flush=True)
            if state["cursor"] == len(stages):
                outcome = "completed"
            elif state["cursor"] == stop_at:
                outcome = "paused"
        except Exception as exc:
            outcome = "failed"
            state["error"] = f"{type(exc).__name__}: {exc}"
            with db:
                db.execute("INSERT INTO failures VALUES (?, ?, ?)", (cursor(db) + 1, state["error"], utc()))
            raise
        finally:
            done.set()
            pulse.join()
            for sig, handler in handlers.items():
                signal.signal(sig, handler)
            state["status"] = outcome
            state["utc"] = utc()
            write_json(job / "checkpoint.json", {**status(db), **state})
            write_json(job / "heartbeat.json", state)
            print(encode(state), flush=True)
