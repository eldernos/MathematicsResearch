"""Atomic, source-bound checkpoints and offline replay for Phase 59."""

import argparse
import ast
from contextlib import closing, contextmanager
import fcntl
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import sqlite3
import sys
from time import monotonic_ns


ROOT = Path(__file__).resolve().parent
BASE = "530d2a864db055eeb0e6638b9ebf73c4c45c5ab2"
JOBS = {
    "p59-ternary-multicut-div": "phase59_hail_ternary.py",
    "p59-log-same-origin": "phase59_hail_log.py",
    "p59-quad-nonmonic-audit": "phase59_hail_radix.py",
}
CONTROLS = {
    "phase58_w1_a1_ternary_sol.py": "0090403680ed618c6155faac285fa8d0f6b3405ecf9269c225d05e08c7a2dd6f",
    "phase58_w2_ex_ternary_ac_sol.py": "7c3abc66f29ee5a63fa5ceadac88edddf449e898304410acc0a6cfa0cc506b59",
}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def guard(source):
    check(b"\r" not in source if isinstance(source, bytes) else "\r" not in source,
          "source must use LF")
    forbidden = {"float", "complex", "eval", "exec"}
    for node in ast.walk(ast.parse(source)):
        check(not isinstance(node, (ast.Div, ast.Assert)), "forbidden AST operator")
        if isinstance(node, ast.Constant):
            check(type(node.value) in (str, bytes, int, bool, type(None)), "inexact literal")
        name = node.id if isinstance(node, ast.Name) else (
            node.attr if isinstance(node, ast.Attribute) else None)
        check(name not in forbidden, "forbidden constructor")
        if isinstance(node, ast.alias):
            check(node.name not in forbidden and node.asname not in forbidden, "forbidden import")
        if isinstance(node, ast.arg):
            check(node.arg not in forbidden, "forbidden parameter")


def digest(data):
    return sha256(data).hexdigest()


def canon(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)


def validate(value):
    if isinstance(value, dict):
        for key, child in value.items():
            check(type(key) is str, "non-string object key")
            validate(child)
    elif isinstance(value, (tuple, list)):
        for child in value:
            validate(child)
    else:
        check(type(value) in (int, str, bool, type(None)), "non-exact JSON leaf")


def load(name):
    path = ROOT.joinpath(name)
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@contextmanager
def locked(directory):
    directory.mkdir(parents=True, exist_ok=True)
    with directory.joinpath("writer.lock").open("a+b") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield


def connect_read(path, immutable=False):
    return sqlite3.connect(path.resolve().as_uri() + "?mode=ro"
                           + ("&immutable=1" if immutable else ""), uri=True)


def open_writer(path, meta):
    db = sqlite3.connect(path)
    try:
        db.execute("PRAGMA journal_mode=DELETE")
        db.execute("PRAGMA synchronous=FULL")
        db.execute("PRAGMA max_page_count=16384")
        with db:
            db.execute("BEGIN IMMEDIATE")
            db.execute("CREATE TABLE IF NOT EXISTS meta (body TEXT NOT NULL)")
            db.execute("CREATE TABLE IF NOT EXISTS stages (idx INTEGER PRIMARY KEY, "
                       "name TEXT NOT NULL UNIQUE, body TEXT NOT NULL, sha TEXT NOT NULL, "
                       "elapsed_ns INTEGER NOT NULL)")
            if not db.execute("SELECT COUNT(*) FROM meta").fetchone()[0]:
                db.execute("INSERT INTO meta VALUES (?)", (canon(meta),))
        return db
    except BaseException:
        db.close()
        raise


def completed(db, meta):
    check(db.execute("SELECT body FROM meta").fetchall() == [(canon(meta),)],
          "checkpoint sources, parameters or job changed")
    rows = db.execute("SELECT idx,name,body,sha,elapsed_ns FROM stages ORDER BY idx").fetchall()
    check(len(rows) <= len(meta["stages"]), "stage count overflow")
    for index, (idx, name, body, sha, elapsed) in enumerate(rows):
        check((idx, name) == (index, meta["stages"][index]), "nonconsecutive checkpoint")
        check(elapsed >= 0 and digest(body.encode()) == sha, "invalid row seal")
    return rows


def packet(meta, rows):
    check(len(rows) == len(meta["stages"]), "incomplete checkpoint")
    return {"meta": meta, "stages": [{"stage": name, "sha256": sha, "result": json.loads(body)}
                                     for _, name, body, sha, _ in rows]}


def calculate(kernel, name):
    result = kernel.compute(name)
    validate(result)
    body = canon(result)
    return body, digest(body.encode())


def audit_only(path):
    raw = path.read_bytes()
    guard(raw)
    for bad in ("x = 0.1", "x = 1j", "x = 2/3", "assert True", "float(0)", "complex(1)",
                "import math as float", "def f(complex): pass"):
        try:
            guard(bad)
        except ValueError:
            continue
        raise ValueError("AST mutation survived")
    return {"evidence": "Finite certificate", "filename": path.name,
            "source_sha256": digest(raw), "ast": "pass", "rejected_mutations": 8}


def main():
    if len(sys.argv) == 1:
        print(canon(audit_only(Path(__file__))))
        return
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("job", choices=JOBS)
    parser.add_argument("action", choices=("run", "status", "seal", "export", "replay"))
    parser.add_argument("path", type=Path)
    parser.add_argument("destination", type=Path, nargs="?")
    parser.add_argument("--stages", type=int)
    args = parser.parse_args()
    files = ("phase59_hail_worker.py", JOBS[args.job])
    if args.job == "p59-ternary-multicut-div":
        files += tuple(CONTROLS)
    sources = {}
    for name in files:
        raw = ROOT.joinpath(name).read_bytes()
        try:
            audit_only(ROOT.joinpath(name))
        except ValueError as error:
            raise ValueError(f"{name}: {error}") from error
        sources[name] = digest(raw)
        if name in CONTROLS:
            check(sources[name] == CONTROLS[name], "Phase 58 control differs from the baseline")
    sys.set_int_max_str_digits(0)
    kernel = load(files[1])

    meta = {"format": 1, "evidence": "Finite certificate", "base": BASE, "job": args.job, "sources": sources,
            "parameters": kernel.PARAMETERS, "stages": list(kernel.STAGES)}
    action, path = args.action, args.path
    if action == "run":
        check(args.stages is None or args.stages > 0, "stage limit must be positive")
        with locked(path), closing(open_writer(path.joinpath("checkpoint.sqlite"), meta)) as db:
            start = len(completed(db, meta))
            stop = len(kernel.STAGES) if args.stages is None else start + args.stages
            for idx, stage in enumerate(kernel.STAGES[start:stop], start):
                print(canon({"heartbeat": "start", "stage": stage, "completed": idx}), flush=True)
                begin = monotonic_ns()
                body, sha = calculate(kernel, stage)
                with db:
                    db.execute("INSERT INTO stages VALUES (?,?,?,?,?)",
                               (idx, stage, body, sha, monotonic_ns() - begin))
                print(canon({"heartbeat": "committed", "stage": stage,
                             "completed": idx + 1}), flush=True)
            print(canon({"completed": len(completed(db, meta)), "total": len(kernel.STAGES)}))
    elif action == "seal":
        dest = args.destination
        check(dest is not None and not dest.exists(), "seal requires a new destination")
        temporary = dest.with_suffix(".pending")
        with locked(path), closing(connect_read(path.joinpath("checkpoint.sqlite"))) as db:
            packet(meta, completed(db, meta))
            dest.parent.mkdir(parents=True, exist_ok=True)
            temporary.touch(exist_ok=False)
            try:
                with closing(sqlite3.connect(temporary)) as target:
                    db.backup(target)
                temporary.chmod(0o444)
                with closing(connect_read(temporary, immutable=True)) as target:
                    check(target.execute("PRAGMA integrity_check").fetchall() == [("ok",)],
                          "sealed integrity check")
                    packet(meta, completed(target, meta))
                dest.hardlink_to(temporary)
            finally:
                temporary.unlink()
        print(canon({"snapshot_sha256": digest(dest.read_bytes()), "bytes": dest.stat().st_size,
                     "integrity": "ok", "mode": oct(dest.stat().st_mode & 0o777)}))
    elif action in ("status", "export"):
        with closing(connect_read(path, immutable=action == "export")) as db:
            rows = completed(db, meta)
        if action == "export":
            print(json.dumps(packet(meta, rows), sort_keys=True, indent=2))
        else:
            print(canon({"completed": len(rows), "total": len(kernel.STAGES),
                         "stage_ns": {name: ns for _, name, _, _, ns in rows}}))
    else:
        supplied = json.loads(path.read_bytes())
        check(supplied.get("meta") == meta, "packet sources or parameters differ")
        rows = []
        for idx, stage in enumerate(kernel.STAGES):
            body, sha = calculate(kernel, stage)
            rows.append((idx, stage, body, sha, 0))
        expected = packet(meta, rows)
        check(canon(supplied) == canon(expected), "recomputed stage mismatch")
        print(canon({"job": args.job, "stages": len(rows), "status": "verified",
                     "canonical_packet_sha256": digest(canon(expected).encode())}))


if __name__ == "__main__":
    main()
