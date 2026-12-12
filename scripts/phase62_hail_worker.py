"""Run and replay bounded, restartable Phase 62 finite certificates on Linux."""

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
from contextlib import closing


JOBS = {
    "p62-ternary-shallow": ("ternary", ("genuine", "controls", "norms")),
    "p62-ln2-pairs": ("ln2", ("81", "243", "729", "2187", "6561")),
    "p62-quad-gate": ("quad", ("sqrt2", "phi", "ba285")),
    "p62-multibase": ("multibase", ("extremal", "sparse", "ostrowski", "sturmian")),
}
CAPS = {"address_bytes": 1 << 30, "file_bytes": 128 << 20, "cpu_seconds": 145,
        "sqlite_pages": 16384, "sqlite_page_bytes": 4096, "affinity_cpus": 1,
        "nice": 10, "wall_seconds": 150, "kill_grace_seconds": 5}
LABEL = "Finite certificate"
FORBIDDEN = {"float", "complex", "eval", "exec", "compile", "pickle", "marshal",
             "subprocess", "__import__", "getattr", "setattr", "delattr"}
NEGATIVES = (
    "1.0", "1j", "float(1)", "complex(1)", "x.float", "from x import complex",
    "from x import y as float", "1/2", "x /= 2", "assert x", "eval('0')",
    "exec('x=0')", "import pickle as decoder", "import marshal", "import subprocess",
    "from subprocess import run", "import other.marshal", "x['eval']", "getattr(x, 'f')",
    "__import__('os')", "compile('1', '<test>', 'eval')",
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def audit(source):
    for node in ast.walk(ast.parse(source)):
        require(not isinstance(node, (ast.Div, ast.Assert)), "forbidden operation")
        if isinstance(node, ast.Constant):
            require(type(node.value).__name__ not in FORBIDDEN, "inexact literal")
        if isinstance(node, (ast.Name, ast.Attribute, ast.alias, ast.ImportFrom)):
            fields = vars(node)
            require(not any(part in FORBIDDEN
                            for key in ("id", "attr", "name", "asname", "module")
                            for part in (fields.get(key) or "").split(".")), "forbidden name")
        if isinstance(node, ast.Subscript) and isinstance(node.slice, ast.Constant):
            key = node.slice.value
            require(not isinstance(key, str) or key not in FORBIDDEN, "forbidden lookup")


def audited(path):
    source = path.read_bytes()
    audit(source)
    for fixture in NEGATIVES:
        try:
            audit(fixture)
        except ValueError:
            continue
        raise ValueError("audit accepted " + fixture)
    return digest(source)


def clamp():
    require(len(os.sched_getaffinity(0)) == CAPS["affinity_cpus"], "expected one logical CPU")
    require(os.getpriority(os.PRIO_PROCESS, 0) >= CAPS["nice"], "expected niceness at least 10")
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
    require(db.execute("PRAGMA max_page_count=16384").fetchone() == (16384,), "SQLite page cap")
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
        start = monotonic_ns()
        summary, detail = compute(name)
        row = record(index, name, summary, detail, monotonic_ns() - start)
        with db:
            db.execute("INSERT INTO stage VALUES(?,?,?,?,?,?)", row)
        emit({"evidence": LABEL, "stage": name, "sha256": row[2], "elapsed_ns": row[5]})


def seal(db, path):
    require(not path.exists(), "snapshot already exists")
    require(db.execute("pragma integrity_check").fetchone() == ("ok",), "checkpoint integrity")
    # Publish a verified read-only inode in one step, with exclusive destination creation.
    tmp = path.with_name(path.name + f".{os.getpid()}.tmp")
    try:
        with closing(sqlite3.connect(tmp)) as target:
            db.backup(target)
        with closing(readonly(tmp)) as copy:
            require(copy.execute("PRAGMA integrity_check").fetchall() == [("ok",)], "snapshot integrity")
            require(copy.execute("PRAGMA page_count").fetchone()[0] <= CAPS["sqlite_pages"], "snapshot pages")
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
    kernel = this.with_name(f"phase62_hail_{suffix}.py")
    sources = {path.name: audited(path) for path in (this, kernel)}
    module = run_path(str(kernel))
    compute, summarize = module["compute"], module.get("summarize")
    meta = {"job": args.job, "stages": stages, "assertion_tested": module["CONTRACT"],
            "source_sha256": sources, "caps": CAPS, "evidence": LABEL,
            "audit_rejected_per_source": len(NEGATIVES)}
    if args.action == "replay":
        rows = [record(index, name, *compute(name), 0) for index, name in enumerate(stages)]
        result = canonical(packet(meta, rows, summarize))
        require(result == args.path.read_bytes(), "replayed packet differs")
        emit({"job": args.job, "evidence": LABEL, "verified": True, "stages": len(rows),
              "audit_rejected_per_source": len(NEGATIVES), "packet_sha256": digest(result)})
        return
    if args.action in ("export", "detail"):
        with closing(readonly(args.path)) as db:
            require(args.path.stat().st_mode & 0o777 == 0o444, "snapshot permissions")
            rows = read_rows(db, meta)
            if args.action == "export":
                emit(packet(meta, rows, summarize))
            else:
                sys.stdout.buffer.write(next(row[4] for row in rows if row[1] == args.name))
        return
    count = len(stages) if args.stages is None else args.stages
    require(1 <= count <= len(stages), "invalid stage bound")
    phase = Path.home().joinpath("NormalityRuns", "phase62").resolve()
    require(args.path.resolve().is_relative_to(phase.joinpath("jobs")), "checkpoint must be under phase62/jobs")
    if args.action == "seal":
        require(args.snapshot is not None and args.snapshot.resolve().parent == phase.joinpath("snapshots"),
                "snapshot must be under phase62/snapshots")
        require(args.path.joinpath("checkpoint.sqlite").is_file(), "missing checkpoint to seal")
    args.path.mkdir(parents=True, exist_ok=True)
    lock_path = args.path.joinpath("writer.lock")
    with os.fdopen(os.open(lock_path, os.O_WRONLY | os.O_CREAT | os.O_NOFOLLOW, 0o600), "a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        checkpoint = args.path.joinpath("checkpoint.sqlite")
        require(not checkpoint.is_symlink(), "invalid checkpoint")
        with closing(open_writer(checkpoint, meta)) as db:
            if args.action == "run":
                write_stages(db, meta, compute, count)
                return
            require(args.snapshot is not None, "provide a snapshot destination")
            rows = read_rows(db, meta)
            require(len(rows) == len(stages), "cannot seal an incomplete run")
            seal(db, args.snapshot)
            emit({"evidence": LABEL, "snapshot": args.snapshot.name, "mode": "0444",
                  "sha256": digest(args.snapshot.read_bytes()), "size": args.snapshot.stat().st_size,
                  "stages": [[row[1], row[2], row[5]] for row in rows]})


if __name__ == "__main__":
    main()
