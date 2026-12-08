"""Checkpoint bounded Phase 57 searches and replay their portable packets."""

import argparse
import ast
from contextlib import closing
import hashlib
import json
import os
from pathlib import Path
import sqlite3
import sys
import zlib


BASE = "4b81542ecccd4a93427e3f1e45fbecca6b431c0b"
HERE = Path(__file__).resolve().parent
PROFILES = {
    "p57-ternary-conv": "phase57_hail_ternary",
    "p57-log2-dyadic": "phase57_hail_log",
}
TERMINAL_BYTES = 64 * 1024 * 1024


def check(condition, message):
    if not condition:
        raise ValueError(message)


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def reject_number(token):
    raise ValueError(f"noninteger JSON number: {token}")


def load_json(raw):
    return json.loads(raw, parse_float=reject_number, parse_constant=reject_number)


def audit_sources():
    hashes = {}
    for name in ("phase57_hail_worker", *PROFILES.values()):
        path = HERE.joinpath(name + ".py")
        raw = path.read_bytes()
        for node in ast.walk(ast.parse(raw, filename=path.name)):
            check(not isinstance(node, (ast.Assert, ast.Div)), f"{path.name}: forbidden operator")
            if isinstance(node, ast.Constant):
                check(type(node.value).__name__ not in {"float", "complex"}, path.name)
            if isinstance(node, ast.Name):
                check(node.id not in {"float", "complex"}, path.name)
        hashes[path.name] = sha(raw)
    return hashes


def readonly(path, immutable=False):
    flags = "?mode=ro&immutable=1" if immutable else "?mode=ro"
    return sqlite3.connect(path.resolve().as_uri() + flags, uri=True)


def config(job, profile, hashes):
    return {
        "schema": "phase57-hail-v1",
        "job": job,
        "base_receipt": BASE,
        "parameters": profile.PARAMETERS,
        "source_sha256": hashes,
        "stage_order": list(profile.STAGES),
    }


def materialize(profile, name):
    summary, rows = profile.compute(name)
    content = ("\n".join(map(canonical, rows)) + "\n").encode("ascii") if rows else b""
    return {
        "stage": name,
        "summary": summary,
        "row_count": len(rows),
        "row_sha256": sha(content),
    }, content


def read_checkpoint(db, expected, verify_rows=False):
    actual = load_json(db.execute("SELECT value FROM metadata").fetchone()[0])
    check(actual == expected, "checkpoint source or parameters changed")
    stages = []
    for sequence, raw, packed in db.execute(
        "SELECT sequence, summary, rows FROM stages ORDER BY sequence"
    ):
        stage = load_json(raw)
        check(sequence == len(stages), "noncontiguous checkpoint")
        check(stage["stage"] == expected["stage_order"][sequence], "wrong checkpoint stage")
        if verify_rows:
            rows = zlib.decompress(packed)
            check(sha(rows) == stage["row_sha256"], "checkpoint row payload hash mismatch")
            check(rows.count(b"\n") == stage["row_count"], "checkpoint row count mismatch")
        stages.append(stage)
    return {"config": actual, "stages": stages}


def run(path, profile, expected, limit):
    import fcntl

    path.mkdir(parents=True, exist_ok=True)
    with path.joinpath("writer.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        with sqlite3.connect(path.joinpath("checkpoint.sqlite")) as db:
            db.execute("PRAGMA page_size=4096")
            max_pages = TERMINAL_BYTES // 4096
            cap = db.execute(f"PRAGMA max_page_count={max_pages}").fetchone()[0]
            check(cap == max_pages, "SQLite cap unavailable")
            db.execute("PRAGMA journal_mode=DELETE")
            db.execute("PRAGMA synchronous=FULL")
            db.execute("PRAGMA temp_store=MEMORY")
            with db:
                db.execute("CREATE TABLE IF NOT EXISTS metadata(value TEXT NOT NULL)")
                db.execute(
                    "CREATE TABLE IF NOT EXISTS stages("
                    "sequence INTEGER PRIMARY KEY, summary TEXT NOT NULL, rows BLOB NOT NULL)"
                )
                if db.execute("SELECT COUNT(*) FROM metadata").fetchone()[0] == 0:
                    db.execute("INSERT INTO metadata VALUES (?)", (canonical(expected),))
            packet = read_checkpoint(db, expected)
            cursor = len(packet["stages"])
            stages = expected["stage_order"]
            for name in stages[cursor:cursor + limit]:
                stage, data = materialize(profile, name)
                with db:
                    db.execute(
                        "INSERT INTO stages VALUES (?, ?, ?)",
                        (cursor, canonical(stage), zlib.compress(data, level=6)),
                    )
                cursor += 1
                print(canonical({"stage": name, "cursor": cursor, "total": len(stages)}), flush=True)
            print(canonical({"cursor": cursor, "complete": cursor == len(stages)}), flush=True)


def seal(path, destination, expected):
    import fcntl

    check(not destination.exists(), "snapshot destination already exists")
    temporary = destination.with_suffix(".sqlite.partial")
    with temporary.open("xb"):
        pass
    try:
        with path.joinpath("writer.lock").open("r") as lock:
            fcntl.flock(lock, fcntl.LOCK_SH | fcntl.LOCK_NB)
            with closing(readonly(path.joinpath("checkpoint.sqlite"))) as source:
                packet = read_checkpoint(source, expected, verify_rows=True)
                check(len(packet["stages"]) == len(expected["stage_order"]), "incomplete checkpoint")
                with closing(sqlite3.connect(temporary)) as target:
                    source.backup(target)
        with closing(readonly(temporary, immutable=True)) as db:
            check(db.execute("PRAGMA integrity_check").fetchall() == [("ok",)], "SQLite integrity failed")
            check(read_checkpoint(db, expected, verify_rows=True) == packet, "snapshot content changed")
        temporary.chmod(0o444)
        os.link(temporary, destination)
    finally:
        temporary.unlink()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("job", choices=PROFILES)
    commands = parser.add_subparsers(dest="command", required=True)
    runner = commands.add_parser("run")
    runner.add_argument("path", type=Path)
    runner.add_argument("--stages", type=int, default=100)
    for command in ("status", "export", "replay", "rows"):
        commands.add_parser(command).add_argument("path", type=Path)
    commands.choices["rows"].add_argument("stage")
    commands.add_parser("compute-rows").add_argument("stage")
    commands.choices["export"].add_argument("--pretty", action="store_true")
    sealer = commands.add_parser("seal")
    sealer.add_argument("path", type=Path)
    sealer.add_argument("destination", type=Path)
    args = parser.parse_args()
    hashes = audit_sources()
    sys.path.insert(0, str(HERE))
    profile = __import__(PROFILES[args.job])
    expected = config(args.job, profile, hashes)
    if args.command == "run":
        check(args.stages > 0, "stage budget must be positive")
        run(args.path, profile, expected, args.stages)
    elif args.command == "seal":
        seal(args.path, args.destination, expected)
    elif args.command == "replay":
        packet = load_json(args.path.read_bytes())
        check(packet["config"] == expected, "replay config or source mismatch")
        check(len(packet["stages"]) == len(profile.STAGES), "replay requires a sealed packet")
        for name, recorded in zip(profile.STAGES, packet["stages"]):
            stage, _ = materialize(profile, name)
            check(canonical(stage) == canonical(recorded), f"replay mismatch in {name}")
        print(canonical({
            "job": args.job,
            "stages_verified": len(profile.STAGES),
            "packet_sha256": sha(args.path.read_bytes()),
            "checker_sha256": hashes[Path(__file__).name],
        }))
    elif args.command == "compute-rows":
        check(args.stage in profile.STAGES, "unknown stage")
        _, data = materialize(profile, args.stage)
        sys.stdout.buffer.write(data)
    elif args.command == "rows":
        with closing(readonly(args.path, immutable=True)) as db:
            packet = read_checkpoint(db, expected, verify_rows=True)
            index = expected["stage_order"].index(args.stage)
            check(index < len(packet["stages"]), "stage not yet committed")
            packed = db.execute("SELECT rows FROM stages WHERE sequence=?", (index,)).fetchone()[0]
            sys.stdout.buffer.write(zlib.decompress(packed))
    else:
        with closing(readonly(args.path, immutable=args.command == "export")) as db:
            packet = read_checkpoint(db, expected, verify_rows=args.command == "export")
        if args.command == "status":
            print(canonical({"cursor": len(packet["stages"]), "total": len(profile.STAGES)}))
        else:
            check(len(packet["stages"]) == len(profile.STAGES), "export requires a complete run")
            print(json.dumps(packet, sort_keys=True, indent=2) if args.pretty else canonical(packet))


if __name__ == "__main__":
    main()
