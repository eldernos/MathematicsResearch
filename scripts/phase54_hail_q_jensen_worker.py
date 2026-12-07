#!/usr/bin/env python3
"""Optimize Phase 54 quadratic row covers, with independent exact replay."""

import argparse
import importlib.util
import json
import sqlite3
import sys
from fractions import Fraction
from math import gcd
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from arithmetic_engine import phase54_checkpoints as checkpoints

JOB = "P54-Q-Jensen-Opt"
CHECKER = "8426bb69a2fb483481a89ba6c534ce6fb09b73c01744a5a074265e279a274c9c"
WEIGHT_SCALE = 10**6


def checker(checkout, grid):
    path = checkout / "scripts/phase54_w1_q_sol.py"
    if checkpoints.digest(path) != CHECKER:
        raise ValueError(f"unexpected exact checker digest: {path}")
    spec = importlib.util.spec_from_file_location("phase54_w1_q", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.audit_source()
    if grid not in (1024, 1536, 3072):
        raise ValueError(f"unsupported exact grid {grid}")
    module.GRID = grid
    module.DEN = 32 * grid
    module.calibrate_trig()
    return module


def row_bound(math, row, d, shells):
    sector, terms, kind = row
    if kind == "legacy":
        if tuple(map(tuple, sector)) != math.legacy_sectors(terms[0]):
            raise ValueError("legacy row sector mismatch")
        return math.legacy_bound(terms, d)
    if kind != "jensen" or not terms or not any(term[1] == 2 for term in terms):
        raise ValueError("row requires a nonzero lower multiplier")
    if any(type(x) is not int for pair in sector for x in pair) or any(
        type(x) is not int for term in terms for x in term
    ):
        raise ValueError("row entries must be integers")
    return math.stronger_bound(tuple(map(tuple, sector)), terms, d, shells, WEIGHT_SCALE)


def statistics(math, rows, bounds):
    depth = math.sectors_cover([tuple(map(tuple, row[0])) for row in rows])
    worst, index = max((v, i) for i, v in enumerate(bounds))
    weights = []
    for _, terms, kind in rows:
        raw = [term[-1] for term in (terms if kind == "jensen" else terms[1] + terms[2])]
        common = gcd(*raw)
        weights.extend(w // common for w in raw)
    return {"rows": len(rows), "depth": depth, "worst_bound": str(worst),
            "upper_millionths": math.millionths(worst), "accepted": worst < 0,
            "worst_sector": rows[index][0], "terms": len(weights), "nonnegative": sum(v >= 0 for v in bounds),
            "max_weight_bits": max(weights).bit_length()}


def scaled_rows(rows, scale):
    return [(sector, [(*term[:3], term[3] * (WEIGHT_SCALE // scale)) for term in terms], "jensen")
            for sector, terms in rows]


def seeds(math, compact):
    if compact:
        return scaled_rows(math.COMPACT_ROWS, 1000)
    d = Fraction(163, 1000)
    retained = [(math.legacy_sectors(row[0]), row, "legacy") for row in math.phase52_rows()
                if math.legacy_bound(row, d) < Fraction(-1, 1000)]
    return retained + scaled_rows(math.STRONG_ROWS, 10000)


class Discovery:
    def __init__(self, math, d, shells, stage):
        import numpy as np
        from scipy.optimize import linprog

        self.np, self.linprog = np, linprog
        self.math, self.d, self.shells = math, float(d), shells
        self.limit, self.angle_step = stage["frequency"], stage["angle_step"]
        self.compact = stage["mode"] == "compact"
        self.quanta = stage.get("quanta", 1)
        self.grid = 12 * shells
        self.t = np.arange(2 * self.grid + 1) / self.grid
        self.columns = {}
        self.solves = self.accepted = 0

    def basis(self, sector, previous):
        columns = set(previous)
        for f in range(1, self.limit + 1):
            if f % 8:
                columns.add((f, 4 if self.compact else 6, 0))
                columns.update((f, 2, h) for h in range(-12, 13, self.angle_step))
            else:
                columns.add((f, 0, 0))
                if f // 8 <= len(sector):
                    c, half = sector[f // 8 - 1]
                    if half < 16:
                        columns.add((f, 1, c))
                    columns.update((f, 5, c + s * (16 - half)) for s in (-1, 1))
        return sorted(columns)

    def column(self, key):
        if key in self.columns:
            return self.columns[key]
        f, kind, h = key
        np = self.np
        ft = np.pi * f * self.t / 4
        angle = np.pi * h / 32
        cos = np.cos(ft)
        defect = cos[:self.grid + 1] * (1 if kind == 2 else -1)
        residual = np.zeros_like(cos)
        constant = 0
        if kind == 0:
            constant = self.d
        elif kind in (1, 5):
            # The secant factor is applied after looking up the sector width.
            residual = np.cos(ft - angle)
            if kind == 5:
                defect = np.zeros_like(defect)
        else:
            lo, hi, phase = self.math.sigma(f)
            s, theta = float((lo + hi) / 2), np.pi * phase / 32
            if kind == 2:
                constant, residual = -s * np.cos(angle), -np.cos(ft - theta + angle)
            elif kind == 4:
                constant, residual = s + self.d**2 / (2 * s), np.cos(ft - theta)
            else:
                constant = s
                residual = (np.abs(s + self.d * np.exp(1j * (ft - theta))) - s) / self.d
        self.columns[key] = defect, residual, constant
        return self.columns[key]

    def solve(self, sector, previous):
        self.solves += 1
        np, H = self.np, self.shells
        basis = self.basis(sector, previous)
        n = len(basis)
        defect, residual, constants = map(np.asarray, zip(*(self.column(key) for key in basis)))
        for j, (f, kind, _) in enumerate(basis):
            if kind == 1:
                residual[j] /= np.cos(np.pi * sector[f // 8 - 1][1] / 32)
        padding = 10 * np.array([f*f for f, _, _ in basis]) / (128 * self.math.GRID**2)
        objective = np.r_[constants + 2 * padding, np.repeat(1 / H, H), self.d]
        equality = np.array([key[1] == 2 for key in basis] + [False] * (H + 1), dtype=float)
        constraints = []
        segments = []
        for j in range(H):
            segments.append((defect[:, :12 * (j + 1) + 1], j, False))
        for j in range(2 * H):
            segments.append((residual[:, j*12:(j + 1)*12 + 1], min(j, 2*H - 1 - j), True))

        def cut(values, j, residual_cut):
            row = np.zeros(n + H + 1)
            row[:n] = values
            row[n + j] = 1 if residual_cut else -1
            row[-1] = -1 if residual_cut else 0
            return row

        used = set()
        for s, (values, j, res) in enumerate(segments):
            for i in (0, values.shape[1] - 1):
                used.add((s, i))
                constraints.append(cut(values[:, i], j, res))
        for _ in range(18):
            sol = self.linprog(objective, A_ub=np.array(constraints), b_ub=np.zeros(len(constraints)),
                               A_eq=[equality], b_eq=[1], method="highs",
                               bounds=[(0, 4)] * n + [(None, None)] * H + [(0, None)],
                               options={"time_limit": 2})
            if not sol.success:
                return None
            changed = False
            for s, (values, j, res) in enumerate(segments):
                scores = sol.x[:n] @ values
                i = int(np.argmax(scores))
                cap = sol.x[-1] - sol.x[n + j] if res else sol.x[n + j]
                if scores[i] > cap + 1e-8 and (s, i) not in used:
                    changed = True
                    used.add((s, i))
                    constraints.append(cut(values[:, i], j, res))
            if not changed:
                break
        if sol.fun > 0.025:
            return None
        terms = [(*key, w) for key, x in zip(basis, sol.x[:n])
                 if (w := round(x * WEIGHT_SCALE / self.quanta) * self.quanta) > 0]
        if not any(t[1] == 2 for t in terms):
            return None
        return sector, terms, "jensen"


def split_options(sector):
    for i, (c, h) in enumerate(sector):
        if h > 1:
            children = [sector[:i] + (((c + s*h//2) % 64, h//2),) + sector[i + 1:]
                        for s in (-1, 1)]
            yield children
    if len(sector) < 5:
        yield [sector + ((c, 4),) for c in range(0, 64, 8)]


def optimize(math, rows, bounds, d, shells, stage):
    optimizer = Discovery(math, d, shells, stage)
    result, scores = [], []
    limit = stage["split_rows"]
    for row, bound in sorted(zip(rows, bounds), key=lambda item: item[1], reverse=True):
        if optimizer.compact or bound >= 0:
            sector = tuple(map(tuple, row[0]))
            prior = {tuple(t[:3]) for t in row[1]} if row[2] == "jensen" else set()
            new = optimizer.solve(sector, prior)
            if new is not None:
                val = row_bound(math, new, d, shells)
                if (bound >= 0 and val < bound) or (val < 0 and len(new[1]) < len(row[1])):
                    row, bound = new, val
            if bound >= 0 and limit:
                limit -= 1
                best = None
                for group in list(split_options(sector))[-stage.get("split_options", 2):]:
                    children = [optimizer.solve(child, ()) for child in group]
                    if any(child is None for child in children):
                        continue
                    child_bounds = [row_bound(math, child, d, shells) for child in children]
                    if max(child_bounds) < bound:
                        best = (children, child_bounds)
                        bound = max(child_bounds)
                    if bound < 0:
                        break
                if best is not None:
                    result.extend(best[0])
                    scores.extend(best[1])
                    continue
        result.append(row)
        scores.append(bound)
    return result, scores, optimizer.solves


def evaluate(checkout, stage, db):
    d, shells, grid = Fraction(stage["d"]), stage["shells"], stage["grid"]
    math = checker(checkout, grid)
    compact = stage["mode"] == "compact"
    # Carry accepted covers forward. Preserve a partially optimized cover only
    # at the same target and only when the preceding trial had fewer failures.
    prior = checkpoints.records(db)
    candidates = [p for p in prior if (p["config"]["mode"] == "compact") == compact
                  and (p["verification"]["accepted"] or p["config"]["d"] == stage["d"])]
    if candidates:
        if compact:
            chosen = min(candidates, key=lambda p: (not p["verification"]["accepted"], p["verification"]["terms"]))
        else:
            available = [p for p in candidates if Fraction(p["config"]["d"]) <= d]
            chosen = max(available, default=None, key=lambda p: (Fraction(p["config"]["d"]),
                         p["verification"]["accepted"], -p["verification"]["nonnegative"],
                         -p["verification"]["upper_millionths"]))
        rows = chosen["rows"] if chosen else seeds(math, compact)
    else:
        rows = seeds(math, compact)
    bounds = [row_bound(math, row, d, shells) for row in rows]
    solves = 0
    if stage["mode"] != "baseline":
        rows, bounds, solves = optimize(math, rows, bounds, d, shells, stage)
    result = statistics(math, rows, bounds)
    if stage["mode"] == "baseline" and (result["rows"], result["upper_millionths"]) != (139, -151):
        raise ValueError(f"Wave I calibration drift: {result}")
    return {"config": stage, "rows": rows, "verification": result, "lp_solves": solves}


def replay(checkout, witness):
    stage = witness["config"]
    d, shells = Fraction(stage["d"]), stage["shells"]
    rows = witness["rows"]
    math = checker(checkout, stage["grid"])
    result = statistics(math, rows, [row_bound(math, row, d, shells) for row in rows])
    if not result["accepted"] or checkpoints.encode(result) != checkpoints.encode(witness["verification"]):
        raise ValueError("exact witness did not replay")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    start = commands.add_parser("run")
    start.add_argument("checkout", type=Path)
    start.add_argument("manifest", type=Path)
    start.add_argument("job_dir", type=Path)
    start.add_argument("--batches", type=int, required=True)
    for action in ("status", "export", "snapshot"):
        command = commands.add_parser(action)
        command.add_argument("job_dir", type=Path)
        if action == "export":
            command.add_argument("cursor", type=int)
        if action == "snapshot":
            command.add_argument("target", type=Path)
    check = commands.add_parser("replay")
    check.add_argument("checkout", type=Path)
    check.add_argument("witness", type=Path)
    args = parser.parse_args()
    try:
        return execute(args)
    except (ValueError, OSError, sqlite3.Error) as exc:
        parser.exit(2, f"{JOB}: {exc}\n")


def execute(args):
    if args.action == "run":
        spec = json.loads(args.manifest.read_bytes())
        if spec["job"] != JOB:
            raise ValueError("unexpected manifest job")
        metadata = {"job": JOB, "manifest_sha256": checkpoints.digest(args.manifest),
                    "checker_sha256": CHECKER, "worker_sha256": checkpoints.digest(Path(__file__)),
                    "checkpoints_sha256": checkpoints.digest(Path(checkpoints.__file__))}
        checkpoints.run(args.job_dir, metadata, spec["stages"], args.batches,
                        lambda s, db: evaluate(args.checkout, s, db),
                        lambda p: {"config": p["config"], **p["verification"], "lp_solves": p["lp_solves"]},
                        spec["sqlite_mib"])
        return
    if args.action == "status":
        result = checkpoints.read_status(args.job_dir, full=True)
    elif args.action == "snapshot":
        result = checkpoints.snapshot(args.job_dir, args.target)
    elif args.action == "export":
        exported = checkpoints.export(args.job_dir)
        if not 1 <= args.cursor <= len(exported["stages"]):
            raise ValueError("cursor is not committed")
        result = {"run": exported["run"], "cursor": args.cursor, **exported["stages"][args.cursor - 1]}
        if not result["verification"]["accepted"]:
            raise ValueError("stage has no accepted cover")
    else:
        result = replay(args.checkout, json.loads(args.witness.read_bytes()))
    print(checkpoints.encode(result))


if __name__ == "__main__":
    main()
