"""Bounded, restartable exact Phase 61 search runner for Linux."""

import argparse
import ast
import fcntl
import hashlib
import json
import os
import resource
import sqlite3
import sys
from pathlib import Path
from runpy import run_path
from time import monotonic_ns


JOBS = {
    "p61-ln2-cells": ("ln2", ("27", "81", "243", "729", "2187")),
    "p61-phi-exits": ("phi", ("orbit", "fibonacci", "pell")),
    "p61-pi-machin-bbp": ("pi", ("rows",)),
    "p61-quad-mod-charge": ("quad", ("sqrt2", "phi", "modular-control", "euler")),
}
CAPS = {"address_bytes": 1 << 30, "file_bytes": 128 << 20, "cpu_seconds": 145,
        "sqlite_pages": 16384, "sqlite_page_bytes": 4096}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def audit(source):
    forbidden = {"float", "complex"}
    for node in ast.walk(ast.parse(source)):
        require(not isinstance(node, (ast.Div, ast.Assert)), "forbidden operation")
        if isinstance(node, ast.Constant):
            require(type(node.value).__name__ not in forbidden, "inexact literal")
        if isinstance(node, (ast.Name, ast.Attribute, ast.alias)):
            require(all(getattr(node, key, None) not in forbidden
                        for key in ("id", "attr", "name", "asname")), "inexact name")


def audited(path):
    source = path.read_bytes()
    audit(source)
    for fixture in ("1.0", "1j", "float(1)", "complex(1)", "x.float",
                    "from x import complex", "from x import y as float",
                    "1/2", "x /= 2", "assert x"):
        try:
            audit(fixture)
        except ValueError:
            continue
        raise ValueError("audit accepted " + fixture)
    return digest(source)


def clamp():
    for limit, name in ((resource.RLIMIT_AS, "address_bytes"), (resource.RLIMIT_FSIZE, "file_bytes"),
                        (resource.RLIMIT_CPU, "cpu_seconds")):
        _, hard = resource.getrlimit(limit)
        cap = CAPS[name] if hard < 0 else min(hard, CAPS[name])
        resource.setrlimit(limit, (cap, cap))
    # Inputs are from fixed, bounded kernels. Decimals in exact evidence may exceed 4300 digits.
    sys.set_int_max_str_digits(0)


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n").encode()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def emit(value):
    sys.stdout.buffer.write(canonical(value))
    sys.stdout.buffer.flush()


def readonly(path):
    return sqlite3.connect(path.resolve().as_uri() + "?mode=ro&immutable=1", uri=True)


def open_writer(path, meta):
    db = sqlite3.connect(path)
    db.execute("PRAGMA page_size=4096")
    db.execute("PRAGMA max_page_count=16384")
    db.execute("PRAGMA journal_mode=DELETE")
    db.execute("PRAGMA synchronous=FULL")
    with db:
        db.execute("CREATE TABLE IF NOT EXISTS metadata (id INTEGER PRIMARY KEY CHECK(id=1), data BLOB NOT NULL)")
        db.execute("CREATE TABLE IF NOT EXISTS stage (idx INTEGER PRIMARY KEY, name TEXT UNIQUE NOT NULL, "
                   "sha256 TEXT NOT NULL, summary BLOB NOT NULL, detail BLOB NOT NULL, elapsed_ns INTEGER NOT NULL)")
        db.execute("INSERT OR IGNORE INTO metadata VALUES(1, ?)", (canonical(meta),))
    return db


def read_rows(db, meta):
    require(db.execute("SELECT data FROM metadata WHERE id=1").fetchone() == (canonical(meta),),
            "checkpoint metadata mismatch")
    rows = db.execute("SELECT idx,name,sha256,summary,detail,elapsed_ns FROM stage ORDER BY idx").fetchall()
    for expected, (index, stage, sha, summary, detail, _) in enumerate(rows):
        require(index == expected and stage == meta["stages"][index], "checkpoint order")
        require(digest(summary + detail) == sha, "checkpoint stage hash")
    return rows


def record(index, name, summary, detail, elapsed_ns):
    summary, detail = canonical(summary), canonical(detail)
    return index, name, digest(summary + detail), summary, detail, elapsed_ns


def packet(meta, rows, summarize):
    require(len(rows) == len(meta["stages"]), "incomplete packet")
    summaries = [json.loads(row[3]) for row in rows]
    result = {"metadata": meta, "stages": [
        {"name": row[1], "sha256": row[2], "summary": summary}
        for row, summary in zip(rows, summaries)]}
    if summarize is not None:
        result["comparison"] = summarize(summaries)
    return result


def write_stages(db, meta, compute, count):
    completed = len(read_rows(db, meta))
    for index, name in enumerate(meta["stages"][completed:completed+count], completed):
        print(f"start {name}", file=sys.stderr, flush=True)
        start = monotonic_ns()
        summary, detail = compute(name)
        row = record(index, name, summary, detail, monotonic_ns() - start)
        with db:
            db.execute("INSERT INTO stage VALUES(?,?,?,?,?,?)", row)
        emit({"stage": name, "sha256": row[2], "elapsed_ns": row[5]})


def seal(db, path):
    require(not path.exists(), "snapshot already exists")
    require(db.execute("pragma integrity_check").fetchone() == ("ok",), "checkpoint integrity")
    # Publish a verified read-only inode in one step, with exclusive destination creation.
    tmp = path.with_name(path.name + f".{os.getpid()}.tmp")
    try:
        db.backup(sqlite3.connect(tmp))
        with readonly(tmp) as copy:
            require(copy.execute("pragma integrity_check").fetchone() == ("ok",), "snapshot integrity")
        os.chmod(tmp, 0o444)
        os.link(tmp, path)
    finally:
        tmp.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("job", choices=JOBS)
    parser.add_argument("action", choices=("run", "seal", "export", "replay", "detail"))
    parser.add_argument("path", type=Path)
    parser.add_argument("--snapshot", type=Path)
    parser.add_argument("--stages", type=int)
    parser.add_argument("--name")
    args = parser.parse_args()
    clamp()
    suffix, stages = JOBS[args.job]
    this = Path(__file__)
    kernel = this.with_name(f"phase61_hail_{suffix}.py")
    sources = {path.name: audited(path) for path in (this, kernel)}
    module = run_path(str(kernel))
    compute, summarize = module["compute"], module.get("summarize")
    meta = {"job": args.job, "stages": stages, "assertion_tested": module["CONTRACT"],
            "source_sha256": sources, "caps": CAPS, "evidence": "Finite certificate"}
    if args.action == "replay":
        rows = [record(index, name, *compute(name), 0) for index, name in enumerate(stages)]
        result = canonical(packet(meta, rows, summarize))
        require(result == args.path.read_bytes(), "replayed packet differs")
        emit({"job": args.job, "verified": True, "stages": len(rows), "packet_sha256": digest(result)})
        return
    if args.action in ("export", "detail"):
        with readonly(args.path) as db:
            require(args.path.stat().st_mode & 0o777 == 0o444, "snapshot permissions")
            rows = read_rows(db, meta)
            if args.action == "export":
                emit(packet(meta, rows, summarize))
            else:
                sys.stdout.buffer.write(next(row[4] for row in rows if row[1] == args.name))
        return
    count = len(stages) if args.stages is None else args.stages
    require(1 <= count <= len(stages), "invalid stage bound")
    args.path.mkdir(parents=True, exist_ok=True)
    with args.path.joinpath("writer.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        with open_writer(args.path.joinpath("checkpoint.sqlite"), meta) as db:
            if args.action == "run":
                write_stages(db, meta, compute, count)
                return
            require(args.snapshot is not None, "provide a snapshot destination")
            rows = read_rows(db, meta)
            require(len(rows) == len(stages), "cannot seal an incomplete run")
            seal(db, args.snapshot)
            emit({"snapshot": args.snapshot.name, "mode": "0444",
                  "sha256": digest(args.snapshot.read_bytes()), "size": args.snapshot.stat().st_size,
                  "stages": [[row[1], row[2], row[5]] for row in rows]})


if __name__ == "__main__":
    main()
