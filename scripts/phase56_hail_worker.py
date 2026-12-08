"""Run, seal, and replay the two bounded Phase 56 Wave I jobs."""

import argparse
import ast
import importlib.util
import json
from contextlib import closing
from pathlib import Path


REVISION = "12f22054afed354b832fb07b5944111a8ea523c9"
SQLITE_MIB = 32


def require(condition, context):
    if not condition:
        raise ValueError(context)


def load(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def audit(path):
    forbidden = {"float", "complex", "eval", "exec"}
    for node in ast.walk(ast.parse(path.read_bytes())):
        require(not isinstance(node, (ast.Assert, ast.Div)), (path.name, type(node).__name__))
        if isinstance(node, ast.Constant):
            require(type(node.value).__name__ not in forbidden, (path.name, "inexact literal"))
        if isinstance(node, (ast.Name, ast.Attribute)):
            require((node.id if isinstance(node, ast.Name) else node.attr) not in forbidden,
                    (path.name, "inexact operation"))


def read_json(data):
    def reject(token):
        raise ValueError(f"noninteger JSON number: {token}")

    return json.loads(data, parse_float=reject, parse_constant=reject)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checkout", required=True, type=Path)
    parser.add_argument("profile", choices=("euler", "log"))
    commands = parser.add_subparsers(dest="command", required=True)
    run = commands.add_parser("run")
    run.add_argument("job", type=Path)
    run.add_argument("plan", type=Path)
    run.add_argument("--batches", type=int)
    commands.add_parser("status").add_argument("job", type=Path)
    snapshot = commands.add_parser("snapshot")
    snapshot.add_argument("job", type=Path)
    snapshot.add_argument("target", type=Path)
    commands.add_parser("export").add_argument("snapshot", type=Path)
    replay = commands.add_parser("replay")
    replay.add_argument("plan", type=Path)
    replay.add_argument("packet", type=Path)
    args = parser.parse_args()

    this = Path(__file__).resolve()
    profile_path = this.with_name(f"phase56_hail_{args.profile}.py")
    for path in (this, profile_path):
        audit(path)
    profile = load(profile_path)
    checkout = args.checkout.resolve()
    cp_path = checkout.joinpath("scripts/arithmetic_engine/phase54_checkpoints.py")
    cp = load(cp_path)

    def emit(record):
        encoded = cp.encode(record)
        read_json(encoded)
        print(encoded, flush=True)

    if args.command == "status":
        emit(cp.read_status(args.job, full=True))
        return
    if args.command == "snapshot":
        emit(cp.snapshot(args.job, args.target))
        return
    if args.command == "export":
        with closing(cp.readonly(args.snapshot)) as db:
            db.execute("BEGIN")
            emit({"run": cp.status(db, full=True), "stages": cp.records(db)})
        return

    plan = read_json(args.plan.read_bytes())
    stages = profile.stages(require, plan)
    pins = {str(path): cp.digest(checkout.joinpath(path)) for path in profile.INPUTS}
    metadata = {"profile": args.profile, "revision": REVISION, "plan": plan,
                "plan_sha256": cp.digest(args.plan), "driver_sha256": cp.digest(this),
                "profile_sha256": cp.digest(profile_path), "checkpoint_sha256": cp.digest(cp_path),
                "pinned_input_sha256": pins}

    def evaluate(stage):
        result = {"stage": stage, "result": profile.evaluate(require, load, checkout, stage)}
        read_json(cp.encode(result))
        return result

    if args.command == "run":
        batches = len(stages) if args.batches is None else args.batches
        cp.run(args.job, metadata, stages, batches, lambda stage, db: evaluate(stage),
               profile.summarize, SQLITE_MIB)
        return

    packet = read_json(args.packet.read_bytes())
    run = packet["run"]
    require(all(run.get(key) == value for key, value in metadata.items()), "replay source or plan hash")
    require(run["total"] == run["cursor"] == len(stages) == len(packet["stages"]) == len(run["stages"])
            and run["latest_failure"] is None and run["sqlite_mib"] == SQLITE_MIB,
            "complete clean checkpoint")
    for cursor, (stage, expected, receipt) in enumerate(zip(stages, packet["stages"], run["stages"]), 1):
        record = evaluate(stage)
        summary = profile.summarize(record)
        require(cp.encode(record) == cp.encode(expected) and receipt["cursor"] == cursor
                and cp.encode(receipt["summary"]) == cp.encode(summary), ("replay mismatch", stage))
        emit(summary)


if __name__ == "__main__":
    main()
