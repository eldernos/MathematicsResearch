"""Bounded checkpointed discovery with the pinned Phase 52 exact checker."""

import argparse
import fcntl
import json
import os
import signal
import sqlite3
import threading
import time
from datetime import datetime, timezone
from fractions import Fraction
from hashlib import sha256
from math import ceil, gcd
from pathlib import Path
from runpy import run_path
from uuid import uuid4

CHECKER_SHA = "678a3909a421fbeaf5421481ff74744437e0e241d7cfff1dffa43eb74002a45b"
JOB = "P54-Q-Sector-Opt"
LENGTH = 2
DEPTH_MAX = 5


def encode(value):
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


def utc():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def write_json(path, value):
    temp = path.with_suffix(".tmp")
    temp.write_text(encode(value) + "\n", encoding="utf-8")
    temp.replace(path)


class Checker:
    def __init__(self, checkout):
        source = checkout / "scripts" / "phase52_w2_ex_q_sol.py"
        if sha256(source.read_bytes()).hexdigest() != CHECKER_SHA:
            raise ValueError("Phase 52 checker hash mismatch")
        self.ns = run_path(str(source))
        self.ns["audit_source"]()
        self.ns["calibrate"]()
        self.row_bound = self.ns["row_bound"]
        self.weight_scale = self.ns["WEIGHT_SCALE"]

    def bound(self, row, sectors, d):
        return self.row_bound(row, sectors, Fraction(1), d, LENGTH)

    def evaluate(self, rows, sectors, d):
        if sectors not in (4, 8) or not 0 < d < 1:
            raise ValueError("invalid certificate parameters")
        for prefix, upper, lower in rows:
            if not lower or any(type(i) is not int or not 0 <= i < sectors for i in prefix):
                raise ValueError("invalid prefix or zero lower weights")
            if any(type(value) is not int for term in (*upper, *lower) for value in term):
                raise ValueError("certificate coefficients must be integers")
        depth = self.ns["sector_cover"](rows, sectors)
        bounds = [self.bound(row, sectors, d) for row in rows]
        worst = max(range(len(bounds)), key=bounds.__getitem__)
        bits = [term[-1].bit_length() for _, upper, lower in rows for term in (*upper, *lower)]
        return {
            "accepted": bounds[worst] < 0,
            "worst_index": worst,
            "worst_prefix": rows[worst][0],
            "worst_bound": str(bounds[worst]),
            "upper_millionths": ceil(bounds[worst] * 10**6),
            "rows": len(rows),
            "depth": depth,
            "max_weight_bits": max(bits),
            "total_weight_bits": sum(bits),
            "terms": len(bits),
            "upper_kinds": sorted({term[1] for _, upper, _ in rows for term in upper}),
        }

    def basis_column(self, prefix, upper, term, sectors, d):
        # Reuse the pinned formulas for a unit-weight term. Intercept the two
        # envelopes only during discovery. Every certificate is replayed above.
        data = []

        def capture(terms, length):
            data.append(terms)
            return Fraction(0)

        context = self.row_bound.__globals__
        envelope = context["upper_envelope"]
        unit = (*term, self.weight_scale)
        context["upper_envelope"] = capture
        try:
            constant = self.bound((prefix, [unit] if upper else [], [] if upper else [unit]),
                                  sectors, d)
        finally:
            context["upper_envelope"] = envelope
        return constant, data


class Discovery:
    def __init__(self, checker, stage):
        import numpy as np
        from scipy.optimize import linprog

        self.np = np
        self.linprog = linprog
        self.checker = checker
        self.stage = stage
        self.d = Fraction(stage["d"])
        self.grid = stage["grid"]
        self.samples = {length: np.linspace(0, length, self.grid * length + 1)
                        for length in (1, LENGTH)}
        self.attempts = []

    def support(self, row, sectors):
        prefix, upper, lower = row
        old_up = {
            (f, 1 if kind in (2, 3) else kind, h)
            for f, kind, h, _ in upper
            if kind in (0, 4) or f // 8 <= len(prefix)
        }
        old_lo = {(f, h) for f, h, _ in lower}
        if self.stage["basis"] == "seed" and old_lo:
            return sorted(old_up), sorted(old_lo)
        cap = self.stage["frequency"]
        for f in range(8, cap+1, 8):
            old_up.add((f, 0, 0))
        half = 8 // sectors
        for mode, sector in enumerate(prefix, 1):
            f, h = 8 * mode, 2 * half * sector
            old_up.add((f, 1, h))
            if self.stage["basis"] == "rich":
                old_up.update((f, 5, h+sign*(4-half)) for sign in (-1, 1))
        angles = (-2, -1, 0, 1, 2)
        for f in range(1, cap+1):
            if f % 8:
                old_lo.update((f, h) for h in angles)
                if self.stage["basis"] == "rich":
                    old_up.add((f, 4, 0))
        if self.stage.get("lean_only"):
            old_up = {term for term in old_up if term[1] in (0, 1)}
        return sorted(old_up), sorted(old_lo)

    def sample_column(self, prefix, side, term, sectors):
        np = self.np
        checker = self.checker
        constant, envelopes = checker.basis_column(prefix, side, term, sectors, self.d)
        columns = []
        for length, terms in zip((1, LENGTH), envelopes):
            values = np.zeros(len(self.samples[length]))
            error = Fraction(0)
            for f, h, lo, hi in terms:
                mid = (hi + lo) / 2
                angle = (f * self.samples[length] / 4 - h / 8) * np.pi
                values += float(mid) * np.cos(angle)
                # A triangle bound on the pinned interpolation allowance. It
                # guides the LP and may overestimate cancellation across terms.
                error += (hi-lo) / 2 + abs(mid) * (
                    4*checker.ns["TRIG_ERROR"] + Fraction(20*f*f, 128*checker.ns["GRID"]**2)
                )
            columns.append(values + float(error))
        return float(constant), columns

    def weights(self, row, sectors):
        np = self.np
        prefix = row[0]
        upper, lower = self.support(row, sectors)
        data = [self.sample_column(prefix, side, term, sectors)
                for side, terms in ((True, upper), (False, lower)) for term in terms]
        size = len(data)
        objective = [item[0] for item in data] + [1 + float(self.d), float(self.d)]
        matrices = []
        for j in range(2):
            matrix = np.array([item[1][j] for item in data]).T
            slack = np.zeros((len(matrix), 2))
            slack[:, j] = -1
            matrices.append(np.hstack((matrix, slack)))
        indices = [set(range(0, len(matrix), max(1, (len(matrix)-1)//24)))
                   for matrix in matrices]
        equality = [[0]*len(upper) + [1]*len(lower) + [0, 0]]
        output = None
        solution = None
        for _ in range(24):
            active = np.vstack([m[sorted(i)] for m, i in zip(matrices, indices)])
            output = self.linprog(objective, A_ub=active, b_ub=np.zeros(len(active)),
                                  A_eq=equality, b_eq=[1],
                                  bounds=[(0, 8)]*size+[(0, None)]*2, method="highs",
                                  options={"time_limit": 2})
            if not output.success:
                break
            solution = output.x[:size]
            additions = [
                [int(k) for k in np.argsort(-(matrix @ output.x))[:6]
                 if matrix[k] @ output.x > 1e-8 and k not in present]
                for matrix, present in zip(matrices, indices)
            ]
            if not any(additions):
                break
            for present, add in zip(indices, additions):
                present.update(add)
        if solution is None:
            self.attempts.append({"prefix": prefix, "lp_status": output.message})
            return
        scale = self.checker.weight_scale
        for step in self.stage["quanta"]:
            raw = [int(round(weight * scale / step))*step for weight in solution]
            if not any(raw[len(upper):]):
                continue
            yield (prefix, [(*term, w) for term, w in zip(upper, raw) if w > 0],
                   [(*term, w) for term, w in zip(lower, raw[len(upper):]) if w > 0])

    def optimize(self, seed, sectors, prefer_compact=False):
        existing = seed if seed[2] else None
        old_bound = self.checker.bound(existing, sectors, self.d) if existing else None
        preferred = existing
        best_bound = old_bound
        for row in self.weights(seed, sectors):
            bound = self.checker.bound(row, sectors, self.d)
            self.attempts.append({"row": row, "bound": str(bound), "accepted": bound < 0})
            if preferred is None or improved(row, bound, preferred, best_bound, prefer_compact):
                preferred, best_bound = row, bound
        return preferred, best_bound


def row_cost(row):
    raw = [term[-1] for term in (*row[1], *row[2])]
    return max(raw).bit_length(), sum(w.bit_length() for w in raw), len(raw)


def improved(row, bound, previous, old_bound, compact):
    if compact and bound < 0 and old_bound < 0:
        return row_cost(row) < row_cost(previous)
    return bound < old_bound


def split(optimizer, row, sectors):
    prefix = row[0]
    if len(prefix) >= DEPTH_MAX or optimizer.stage["basis"] == "seed":
        return None
    children = []
    for sector in range(sectors):
        child = ([*prefix, sector], *row[1:])
        # The inherited terms remain valid on all children. Keep any exact
        # improvements even when some children still fail.
        result, _ = optimizer.optimize(child, sectors)
        children.append(result)
    return children


def maximize(optimizer, rows, sectors):
    entries = []
    for row in rows:
        bound = optimizer.checker.bound(row, sectors, optimizer.d)
        if bound < 0:
            entries.append(row)
            continue
        candidate, bound = optimizer.optimize(row, sectors)
        children = split(optimizer, candidate, sectors) if bound >= 0 else None
        entries.extend(children if children else [candidate])
    return entries


def lower_weights(row, factor):
    prefix, upper, lower = row
    return (prefix, [(*term[:-1], term[-1]//factor) for term in upper],
            [(*term[:-1], term[-1]//factor) for term in lower])


def compact(optimizer, rows, sectors):
    # Try ancestors from the root downward. A successful exact row replaces
    # the entire subtree. The exhaustive verifier checks the resulting cover.
    parents = sorted({tuple(row[0][:i]) for row in rows for i in range(len(row[0]))},
                     key=lambda p: (len(p), p))
    for prefix in parents:
        group = [row for row in rows if tuple(row[0][:len(prefix)]) == prefix]
        if len(group) < 2:
            continue
        candidate, bound = optimizer.optimize((list(prefix), [], []), sectors, True)
        if candidate and bound < 0:
            rows = [r for r in rows if r not in group] + [candidate]
    result = []
    for row in rows:
        candidate, bound = optimizer.optimize(row, sectors, True)
        factor = gcd(*(term[-1] for term in (*candidate[1], *candidate[2])))
        if factor > 1:
            reduced = lower_weights(candidate, factor)
            reduced_bound = optimizer.checker.bound(reduced, sectors, optimizer.d)
            optimizer.attempts.append({"row": reduced, "bound": str(reduced_bound),
                                       "accepted": reduced_bound < 0})
            if improved(reduced, reduced_bound, candidate, bound, True):
                candidate = reduced
        result.append(candidate)
    return result


def score(verification):
    return tuple(verification[key] for key in
                 ("rows", "depth", "max_weight_bits", "total_weight_bits", "terms"))


def snapshot_state(db):
    meta = json.loads(db.execute("SELECT value FROM metadata").fetchone()[0])
    last = db.execute("SELECT cursor, stage, verification, committed FROM trials ORDER BY cursor DESC LIMIT 1").fetchone()
    best = {row[0]: json.loads(row[1]) for row in db.execute("SELECT target, summary FROM best ORDER BY target")}
    state = {**meta, "cursor": last[0] if last else 0, "best": best}
    if last:
        state["last"] = {"stage": json.loads(last[1]), "verification": json.loads(last[2]),
                         "committed_at": last[3]}
    return state


def choose_seed(db, checker, stage):
    if stage["mode"] == "baseline":
        return checker.ns["QUADRATIC"]
    sectors = stage["sectors"]
    target = Fraction(stage["d"])
    saved = [json.loads(record[0]) for record in db.execute("SELECT witness FROM best")]
    matching = [w for w in saved if w["sectors"] == sectors and
                (not stage.get("lean_only") or set(w["verification"]["upper_kinds"]) <= {0, 1})]
    if stage["mode"] == "maximal" and matching:
        return max(matching, key=lambda w: Fraction(w["d"]))["rows"]
    suitable = [w for w in matching if Fraction(w["d"]) >= target]
    if suitable:
        return min(suitable, key=lambda w: score(w["verification"]))["rows"]
    return checker.ns["COMPACT" if sectors == 4 else "QUADRATIC"]


def commit(db, checker, cursor, stage):
    d, sectors = Fraction(stage["d"]), stage["sectors"]
    seed = choose_seed(db, checker, stage)
    rows, attempts = seed, []
    if stage["mode"] != "baseline":
        optimizer = Discovery(checker, stage)
        rows = (maximize(optimizer, seed, sectors) if stage["mode"] == "maximal"
                else compact(optimizer, seed, sectors))
        attempts = optimizer.attempts
    verification = checker.evaluate(rows, sectors, d)
    if stage.get("lean_only") and not set(verification["upper_kinds"]) <= {0, 1}:
        raise ValueError("Lean-restricted candidate escaped the upper term whitelist")
    witness = {"job": JOB, "cursor": cursor, "checker_sha256": CHECKER_SHA, "d": str(d),
               "sectors": sectors, "rows": rows, "verification": verification}
    key = f"{d}@{sectors}" + (":lean-kinds" if stage.get("lean_only") else "")
    existing = db.execute("SELECT summary FROM best WHERE target=?", (key,)).fetchone()
    summary = {"d": str(d), "sectors": sectors, "cursor": cursor, **verification}
    with db:
        db.execute("INSERT INTO trials VALUES (?, ?, ?, ?, ?, ?)",
                   (cursor, encode(stage), encode(verification), encode(witness), encode(attempts), utc()))
        if verification["accepted"] and (not existing or score(summary) < score(json.loads(existing[0]))):
            db.execute("INSERT OR REPLACE INTO best VALUES (?, ?, ?)", (key, encode(summary), encode(witness)))
    return summary


def heartbeat(path, stop, host_state):
    while not stop.is_set():
        write_json(path, {**host_state, "utc": utc()})
        stop.wait(5)


def run(args):
    checker = Checker(args.checkout)
    manifest = args.manifest.read_bytes()
    spec = json.loads(manifest)
    stages = spec["stages"]
    args.job_dir.mkdir(parents=True, exist_ok=True)
    lock_file = args.job_dir / "writer.lock"
    with lock_file.open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        with sqlite3.connect(args.job_dir / "search.sqlite", timeout=10) as db:
            db.execute("PRAGMA synchronous=FULL")
            page_size = db.execute("PRAGMA page_size").fetchone()[0]
            db.execute(f"PRAGMA max_page_count={spec['sqlite_mib'] * 1024**2 // page_size}")
            db.executescript("""
                CREATE TABLE IF NOT EXISTS metadata (value TEXT NOT NULL);
                CREATE TABLE IF NOT EXISTS trials (
                    cursor INTEGER PRIMARY KEY, stage TEXT NOT NULL, verification TEXT NOT NULL,
                    witness TEXT NOT NULL, attempts TEXT NOT NULL, committed TEXT NOT NULL);
                CREATE TABLE IF NOT EXISTS best (
                    target TEXT PRIMARY KEY, summary TEXT NOT NULL, witness TEXT NOT NULL);
            """)
            metadata = {"job": JOB, "manifest_sha256": sha256(manifest).hexdigest(),
                        "worker_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
                        "checker_sha256": CHECKER_SHA, "total": len(stages)}
            old = db.execute("SELECT value FROM metadata").fetchone()
            if old and json.loads(old[0]) != metadata:
                raise ValueError("resume requires the same manifest and source")
            if old is None:
                with db:
                    db.execute("INSERT INTO metadata VALUES (?)", (encode(metadata),))
            start = snapshot_state(db)["cursor"]
            stop_at = min(len(stages), start + args.batches)
            stopped = threading.Event()
            host_state = {"pid": os.getpid(), "run_id": uuid4().hex, "status": "running", "cursor": start}
            pulse = threading.Thread(target=heartbeat,
                                     args=(args.job_dir / "heartbeat.json", stopped, host_state))
            signal.signal(signal.SIGTERM, lambda *_: stopped.set())
            print(encode({**metadata, **host_state, "stop_at": stop_at, "utc": utc()}), flush=True)
            pulse.start()
            status = "interrupted"
            try:
                for cursor in range(start, stop_at):
                    if stopped.is_set():
                        break
                    verification = commit(db, checker, cursor+1, stages[cursor])
                    host_state["cursor"] = cursor+1
                    write_json(args.job_dir / "checkpoint.json", {**snapshot_state(db), **host_state})
                    print(encode({"cursor": cursor+1, "verification": verification, "utc": utc()}),
                          flush=True)
                if host_state["cursor"] == len(stages):
                    status = "completed"
                elif host_state["cursor"] == stop_at:
                    status = "paused"
            finally:
                stopped.set()
                pulse.join()
                host_state["status"] = status
                state = {**snapshot_state(db), **host_state}
                write_json(args.job_dir / "checkpoint.json", state)
                write_json(args.job_dir / "heartbeat.json", {**host_state, "utc": utc()})
                print(encode({**host_state, "utc": utc()}), flush=True)


def read_job(args):
    path = (args.job_dir / "search.sqlite").resolve()
    with sqlite3.connect(path.as_uri() + "?mode=ro", uri=True) as db:
        if args.action == "status":
            db.execute("BEGIN")
            print(json.dumps(snapshot_state(db), indent=2))
        else:
            record = db.execute("SELECT witness FROM best WHERE target=?", (args.target,)).fetchone()
            if not record:
                raise ValueError(f"no accepted witness for {args.target}")
            print(record[0])


def replay(args):
    witness = json.loads(args.witness.read_bytes())
    if witness["checker_sha256"] != CHECKER_SHA:
        raise ValueError("unexpected witness checker hash")
    result = Checker(args.checkout).evaluate(witness["rows"], witness["sectors"], Fraction(witness["d"]))
    if not result["accepted"] or encode(result) != encode(witness["verification"]):
        raise ArithmeticError("witness did not replay")
    print(json.dumps(result, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    run_command = commands.add_parser("run")
    run_command.add_argument("checkout", type=Path)
    run_command.add_argument("manifest", type=Path)
    run_command.add_argument("job_dir", type=Path)
    run_command.add_argument("--batches", type=int, required=True)
    for action in ("status", "export"):
        command = commands.add_parser(action)
        command.add_argument("job_dir", type=Path)
        if action == "export":
            command.add_argument("target")
    replay_command = commands.add_parser("replay")
    replay_command.add_argument("checkout", type=Path)
    replay_command.add_argument("witness", type=Path)
    args = parser.parse_args()
    if args.action == "run":
        if args.batches < 1:
            parser.error("--batches must be positive")
        run(args)
    elif args.action == "replay":
        replay(args)
    else:
        read_job(args)


if __name__ == "__main__":
    main()
