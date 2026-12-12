"""Private Phase 55 worker I/O. The arithmetic checkers live in the pinned checkout."""

import argparse
import ast
import importlib.util
import json
from contextlib import closing
from pathlib import Path


def load(checkout, relative):
    path = checkout / "scripts" / relative
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def read_json(path):
    def reject(token):
        raise ValueError(f"noninteger JSON number: {token}")

    return json.loads(path.read_bytes(), parse_float=reject, parse_constant=reject)


def checker(checkout, name):
    module = load(checkout, name)
    module.audit(ast.parse(Path(module.__file__).read_bytes()))
    return module


def commands(description, mode):
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--checkout", type=Path, default=Path(__file__).resolve().parents[1])
    sub = parser.add_subparsers(dest="command", required=True)
    run = sub.add_parser("run")
    run.add_argument("job", type=Path)
    run.add_argument("plan", type=Path)
    run.add_argument("--batches", type=int)
    status = sub.add_parser("status")
    status.add_argument("job", type=Path)
    snapshot = sub.add_parser("snapshot")
    snapshot.add_argument("job", type=Path)
    snapshot.add_argument("target", type=Path)
    export = sub.add_parser("export")
    export.add_argument("snapshot", type=Path)
    replay = sub.add_parser("replay")
    replay.add_argument("packet", type=Path)
    sub.add_parser(mode)
    return parser.parse_args()


def checkpoint_command(cp, args):
    if args.command == "status":
        return cp.read_status(args.job, full=True)
    if args.command == "snapshot":
        return cp.snapshot(args.job, args.target)
    if args.command == "export":
        with closing(cp.readonly(args.snapshot)) as db:
            db.execute("BEGIN")
            return {"run": cp.status(db, full=True), "stages": cp.records(db)}
    raise ValueError(f"unexpected command: {args.command}")


def metadata(cp, args, profile, source, checker_path, worker):
    return {
        "profile": profile,
        "plan": read_json(args.plan),
        "plan_sha256": cp.digest(args.plan),
        "spec_sha256": cp.digest(source),
        "checker_sha256": cp.digest(Path(checker_path)),
        "worker_sha256": cp.digest(Path(worker)),
        "common_sha256": cp.digest(Path(__file__)),
        "checkpoint_sha256": cp.digest(Path(cp.__file__)),
    }
