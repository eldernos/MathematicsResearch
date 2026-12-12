"""Emit the Phase 45 manifest or run it against a dedicated scratch database."""

import argparse
from contextlib import closing
from fractions import Fraction as F
from hashlib import sha256
import json
import os
from pathlib import Path
import sqlite3
import stat
from tempfile import gettempdir

from .search import UNEVALUATED, CertificateLimit, Domain
from .store import Store
from .verifier import decode, digest, encode, source_record


BUDGET = dict(memory_mib=512, disk_mib=64, cpu_seconds=200, wall_seconds=300,
              tasks_per_invocation=128, certificate_bytes=2**20, workers=1)
DATABASE = "phase45.sqlite"


def preset(adapter, **spec):
    return dict(adapter=f"phase45-{adapter}", input=spec)


def seeds():
    rows = [preset("polynomial-order", base=b, coefficients=coeffs, irrational=root, max_order=4)
            for b in (2, 3) for coeffs, root in (
                ([0, "1/4"], None), ([0, 0, 0], [2, 2, 4]), ([0, 0, 0], [2, 3, 24]),
                ([0, 0, "1/4"], [1, 2, 4]), ([0, 0, 0, 0], [3, 2, 4]))]
    rows += [preset("lambert-chain", base=b, chain=chain, width=4, tail_multiplier=tail)
             for b in (2, 3) for chain, tail in (([2, 4, 8, 16, 32], 2), ([3, 9, 18, 54], 3))]
    rows += [preset("arithmetic-balance", length=n, moment=m, width=3, lookahead=8)
             for n in (32, 96) for m in (1, 3)]
    rows.append(preset("arithmetic-balance", kind="collective", base=3, core="1/7",
                       components=["2/5", "-2/5", "3/11"], length=48, width=3))
    rows += [preset("stoneham", b=b, c=c, B=radix, level=level, width=width)
             for b, c, radix in ((2, 3, 3), (2, 3, 6), (3, 5, 6))
             for level, width in ((1, 2), (2, 3))]
    rows += [preset("factorial", start=2, terms=terms, count=8)
             for terms in ([[1, -1]], [[1, 1], [1, -1]], [[2, 0], [1, 1]])]
    rows.append(preset("factorial", start=2, terms=[[1, -1]], count=3, schedule="squared"))
    bank = [F(sign, d) for d in (2, 3, 4, 5, 6, 8) for sign in (-1, 1)]
    for size in range(9, 13):
        nodes = bank[:size]
        target = [[str(1 + x), "1/2"] for x in nodes]
        rows.append(preset("log-nullspace", nodes=list(map(str, nodes)), target=target,
                           moment=1 if size % 2 == 0 else 0, free_values=["1/2", 1], visits=8))
    return rows


def refine(certificate):
    """Choose one bounded follow-up from a completed seed's exact witness."""
    adapter, spec, witness = certificate["adapter"], certificate["input"], certificate["result"]["witness"]
    if adapter == "phase45-polynomial-order" and witness["contrast"] is None:
        return dict(adapter=adapter, input=dict(spec, max_order=5))
    if adapter == "phase45-lambert-chain" and witness["extreme_discrepancy"]["common_limit"]:
        lower, upper = map(F, witness["extreme_discrepancy"]["limsup"])
        if upper - lower > F(1, 16):
            chain = spec["chain"]
            tail = spec["tail_multiplier"]
            return dict(adapter=adapter, input=dict(spec, chain=[*chain, chain[-1]*tail], width=spec["width"] + 1))
    if adapter == "phase45-arithmetic-balance" and spec["kind"] == "ln2":
        lo, hi = witness["transition_count_bounds"]
        if lo != hi or any(row["exit_carry"] is None for row in witness["episodes"]):
            return dict(adapter=adapter, input=dict(spec, moment=spec["moment"] + 2, lookahead=16))
    if adapter == "phase45-stoneham" and (witness["unresolved_starts"] or spec["B"] == 3):
        updated = {k: v for k, v in spec.items() if k not in {"start", "starts"}}
        return dict(adapter=adapter, input=dict(updated, level=spec["level"] + 1))
    if adapter == "phase45-factorial" and spec["schedule"] == "dense" and witness["excluded_denominators_through"]:
        return dict(adapter=adapter, input=dict(spec, count=12))
    if adapter == "phase45-log-nullspace" and not witness["exhaustive"]:
        return dict(adapter=adapter, input=dict(spec, visits=4096))
    return None


def manifest():
    return dict(version=1, database=DATABASE, budget=BUDGET.copy(),
                baseline=dict(mode="verify", priority=20, bounds=seeds()),
                adaptation=dict(priority=10, passes=1, max_followups_per_seed=1,
                                signals=["missing contrast", "wide discrepancy interval", "ambiguous guard or wrap exit",
                                         "ternary block or unresolved words", "finite denominator exclusion", "unvisited assignments"]))


def scratch_database(directory):
    """Use a direct, user-owned temporary subdirectory and the fixed suite filename."""
    directory = Path(directory).absolute()
    temp = Path("/tmp" if os.name == "posix" else gettempdir()).resolve()
    resolved = directory.resolve(strict=True)
    if resolved != directory or resolved.parent != temp or not resolved.is_dir():
        raise ValueError(f"use a dedicated directory created directly under {temp}")
    if os.name == "posix" and (resolved.stat().st_uid != os.getuid() or resolved.stat().st_mode & 0o077):
        raise ValueError("suite directory must be private and owned by the current user")
    allowed = {DATABASE, *(DATABASE + suffix for suffix in ("-wal", "-shm", "-journal"))}
    for entry in resolved.iterdir():
        info = entry.lstat()
        if entry.name not in allowed or not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
            raise ValueError("suite directory contains a foreign or linked file")
    path = resolved / DATABASE
    if not path.exists() and list(resolved.iterdir()):
        raise ValueError("suite database is missing and SQLite sidecars remain")
    return path


def current_execution(config):
    directory = Path(__file__).resolve().parent
    files = ("phase45_suites.py", "search.py", "store.py", "schema.sql", "migration.py", "proof_accessibility.py")
    hashes = [sha256((directory / name).read_text(encoding="utf-8").encode()).hexdigest() for name in files]
    return digest([config, hashes])


def check_checkpoint(path, checkpoint):
    if not path.exists():
        return
    # Inspect the identity of an existing database before Store can open it for writes.
    try:
        with closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)) as reader:
            row = reader.execute("SELECT provenance FROM phase45_suite WHERE singleton = 1").fetchone()
    except sqlite3.Error as error:
        raise ValueError("directory does not contain a Phase 45 suite checkpoint") from error
    if row != (checkpoint,):
        raise ValueError("resume requires the original committed source and suite manifest")


def advance(store, spec, source, revision, remaining):
    domain = Domain(spec)
    identity = store.add_job(domain, source, revision)
    job = store.job(identity, inspect=False)
    if job["source"] != source:
        raise ValueError("job source differs from the suite checkpoint")
    start = job["cursor"]
    for i in range(start, min(start + remaining, domain.count)):
        try:
            stats, results, _, _, failures = domain.evaluate_chunk(
                i, source, 16384, BUDGET["certificate_bytes"], record_deferred=True)
        except CertificateLimit as error:
            failure = error.candidate
            failure["stats_key"] = f"{UNEVALUATED} certificate byte limit"
            stats, results, failures = {"generated": 1, failure["stats_key"]: 1}, [], [failure]
        if not store.publish(identity, i, [(stats, results)], deferred=[(i, row) for row in failures]):
            raise ValueError("suite checkpoint moved during evaluation")
    return store.job(identity, inspect=False), min(remaining, domain.count - start)


def run_suite(directory, max_tasks=None):
    limit = BUDGET["tasks_per_invocation"] if max_tasks is None else max_tasks
    if type(limit) is not int or not 1 <= limit <= BUDGET["tasks_per_invocation"]:
        raise ValueError("task limit exceeds the suite invocation budget")
    source = source_record()
    if source["dirty_scripts"]:
        raise ValueError("the suite requires committed checker and search source")
    config = manifest()
    revision = current_execution(config)
    checkpoint = encode(dict(source=source, execution=revision))
    path = scratch_database(directory)
    check_checkpoint(path, checkpoint)
    with Store(path, disk_mib=BUDGET["disk_mib"], journal_mode="delete") as store:
        with store.db:
            store.db.execute("""CREATE TABLE IF NOT EXISTS phase45_suite (
                singleton INTEGER PRIMARY KEY CHECK (singleton = 1), provenance TEXT NOT NULL)""")
            store.db.execute("INSERT OR IGNORE INTO phase45_suite VALUES (1, ?)", (checkpoint,))
        baseline, used = advance(store, config["baseline"], source, revision, limit)
        jobs = [baseline]
        limit -= used
        if baseline["cursor"] == baseline["total"]:
            followups = {}
            for (payload,) in store.db.execute("""SELECT c.certificate FROM job_candidates j
                    JOIN candidates c ON c.id = j.candidate WHERE j.job = ? ORDER BY c.id""", (baseline["id"],)):
                if row := refine(decode(payload)):
                    followups[digest(row)] = row
            if followups:
                job, _ = advance(store, dict(mode="verify", priority=10, bounds=list(followups.values())),
                                 source, revision, limit)
                jobs.append(job)
    return dict(database=str(path), source=source, complete=all(job["cursor"] == job["total"] for job in jobs),
                jobs=[{k: job[k] for k in ("id", "cursor", "total", "status", "stats")} for job in jobs])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scratch", type=Path, help="private directory created with mktemp -d under /tmp")
    parser.add_argument("--max-tasks", type=int, help="lower the per-invocation checkpoint budget")
    args = parser.parse_args()
    if args.scratch is None:
        if args.max_tasks is not None:
            parser.error("--max-tasks requires --scratch")
        print(json.dumps(manifest(), indent=2))
        return
    import fcntl
    import resource
    import signal

    for name, limit in ((resource.RLIMIT_AS, BUDGET["memory_mib"] * 2**20),
                        (resource.RLIMIT_CPU, BUDGET["cpu_seconds"])):
        soft, hard = resource.getrlimit(name)
        resource.setrlimit(name, (limit if soft == resource.RLIM_INFINITY else min(soft, limit), hard))
    signal.alarm(BUDGET["wall_seconds"])
    fd = os.open(args.scratch, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        print(json.dumps(run_suite(args.scratch, args.max_tasks), indent=2))
    finally:
        os.close(fd)


if __name__ == "__main__":
    main()
