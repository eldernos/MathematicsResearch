"""Checkpointed discovery and exact replay of quadratic Jensen-shell covers."""

import importlib.util
import sys
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
from pathlib import Path


SPEC = importlib.util.spec_from_file_location(
    "phase55_hail_common", Path(__file__).with_name("phase55_hail_common.py"))
common = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(common)

SOURCE = "notes/phase54/manifests/q-jensen-shell-hail-spec.json"
CHECKER = "phase54_w2_ex_q_astra.py"
DICTIONARY = "phase55-jensen-v1"
TRIALS = ("17/100", "1701/10000", "213/1250", "341/2000", "171/1000", "7/40", "9/50")


def assess(math, row, d, mesh, shells, scale):
    return math.row_bound(row, d, mesh, shells, scale, 2, Fraction(1))


def rank(values):
    ranked = sorted(enumerate(values), key=lambda item: (-item[1], item[0]))
    return [{"row": i, "upper": str(value), "upper_micro": -((-10**6 * value) // 1)}
            for i, value in ranked]


def evaluate_cover(math, rows, d, mesh, shells, scale):
    depth, cells = math.cover(rows)
    values = [assess(math, row, d, mesh, shells, scale) for row in rows]
    ranked = rank(values)
    return {
        "depth": depth, "cells": cells, "rows": len(rows), "worst": ranked[0],
        "failures": [row for row in ranked if Fraction(row["upper"]) >= 0],
        "accepted": max(values) < 0,
    }


def diagnostic(math, base):
    results = {}
    for d in TRIALS:
        results[d] = evaluate_cover(math, base["rows"], Fraction(d), base["mesh"],
                                    base["shells"], base["scale"])
    expected = {"17/100": (-631, []), "213/1250": (-47, []),
                "341/2000": (99, [(341, 99), (333, 71), (103, 44)])}
    for d, (ceiling, failures) in expected.items():
        result = results[d]
        math.check(result["worst"]["upper_micro"] == ceiling and
                   [(x["row"], x["upper_micro"]) for x in result["failures"]] == failures,
                   ("diagnostic mismatch", d))
    return {"kind": "diagnostic", "results": results}


class Search:
    def __init__(self, math, d, settings, scale):
        import numpy as np
        from scipy.optimize import linprog

        self.np, self.linprog = np, linprog
        self.d, self.scale, self.math = d, scale, math
        self.mesh = settings["discovery_mesh"]
        self.replay_mesh = settings["replay_mesh"]
        self.shells = settings["shells"]
        self.limit = settings["frequency_limit"]
        self.lp_limit = settings["lp_limit"]
        self.solves = 0
        self.reason = {}
        self.t = np.arange(2 * self.mesh + 1) / self.mesh

    def basis(self, sector, prior):
        keys = {tuple(term[:3]) for term in prior}
        for f in range(1, self.limit + 1):
            if f % 8:
                keys.add((f, 6, 0))
                keys.update((f, 2, h) for h in range(-12, 13, 2))
                continue
            keys.add((f, 0, 0))
            keys.update((f, 8, h) for h in range(0, 64, 4))
            if f // 8 <= len(sector):
                c, half = sector[f // 8 - 1]
                if half < 16:
                    keys.add((f, 1, c))
                keys.update((f, 5, c + sign * (16 - half)) for sign in (-1, 1))
        return tuple(sorted(keys))

    @lru_cache(maxsize=4096)
    def column(self, key):
        np = self.np
        f, kind, h = key
        argument = f * np.pi * self.t / 4
        angle = h * np.pi / 32
        d = float(self.d)
        defect = np.cos(argument[:self.mesh + 1])
        residual = np.zeros_like(argument)
        constant = 0
        if kind not in (2, 8):
            defect = -defect
        if kind == 0:
            constant = d
        elif kind in (1, 5, 8):
            residual = np.cos(argument - angle)
            if kind == 5:
                defect = np.zeros_like(defect)
            if kind == 8:
                residual = -residual
        else:
            lo, hi, phase = self.math.sigma(f)
            modulus = float((lo + hi) / 2)
            phase = phase * np.pi / 32
            if kind == 2:
                constant = -modulus * np.cos(angle)
                residual = -np.cos(argument - phase + angle)
            else:
                constant = modulus
                residual = (np.abs(modulus + d * np.exp(1j * (argument - phase))) - modulus) / d
        return defect, residual, constant

    def rejected(self, reason):
        self.reason[reason] = self.reason.get(reason, 0) + 1

    def solve(self, row):
        np, shells = self.np, self.shells
        sector, prior = row
        basis = self.basis(sector, prior)
        defect, residual, constants = map(np.asarray, zip(*(self.column(key) for key in basis)))
        count = len(basis)
        for j, (f, kind, _) in enumerate(basis):
            if kind == 1:
                residual[j] /= np.cos(np.pi * sector[f // 8 - 1][1] / 32)
        d = float(self.d)
        padding = np.array([10 * f * f for f, _, _ in basis]) / (128 * self.replay_mesh**2)
        objective = np.r_[constants + (1 + d) * padding, np.repeat(1 / shells, shells), d]
        normalization = np.array([kind in (2, 8) for _, kind, _ in basis] +
                                 [False] * (shells + 1), dtype=float)
        step = self.mesh // shells
        segments = [(defect[:, :(i + 1) * step + 1], i, False) for i in range(shells)]
        segments += [(residual[:, i * step:(i + 1) * step + 1],
                      min(i, 2 * shells - 1 - i), True) for i in range(2 * shells)]
        cuts = []
        visited = [set() for _ in segments]

        def add(segment, index):
            values, shell, is_residual = segments[segment]
            cut = np.zeros(count + shells + 1)
            cut[:count] = values[:, index]
            cut[count + shell] = 1 if is_residual else -1
            cut[-1] = -1 if is_residual else 0
            visited[segment].add(index)
            cuts.append(cut)

        for j, (values, _, _) in enumerate(segments):
            for i in (0, values.shape[1] // 2, values.shape[1] - 1):
                add(j, i)
        for _ in range(18):
            if self.solves >= self.lp_limit:
                self.rejected("LP budget")
                return None
            self.solves += 1
            result = self.linprog(
                objective, A_ub=np.asarray(cuts), b_ub=np.zeros(len(cuts)),
                A_eq=[normalization], b_eq=[6], method="highs",
                bounds=[(0, 1)] * count + [(None, None)] * shells + [(0, None)],
                options={"time_limit": 3})
            if not result.success:
                self.rejected(f"HiGHS status {result.status}")
                return None
            if result.fun > 0:
                self.rejected("nonnegative sampled objective")
                return None
            old_count = len(cuts)
            for j, (values, shell, is_residual) in enumerate(segments):
                scores = result.x[:count] @ values
                cap = result.x[-1] - result.x[count + shell] if is_residual else result.x[count + shell]
                for i in np.argsort(scores)[-2:]:
                    if scores[i] > cap + 1e-8 and i not in visited[j]:
                        add(j, i)
            if len(cuts) == old_count:
                break
        terms = [[*key, raw] for key, value in zip(basis, result.x[:count])
                 if (raw := round(value * self.scale)) > 0]
        if not terms:
            self.rejected("empty rounded weights")
            return None
        return [sector, terms]


def splits(row, max_depth):
    sector, terms = row
    # Try localized refinements first. Each option preserves the parent's angular cells.
    for i, (c, half) in sorted(enumerate(sector), key=lambda item: (-item[1][1], item[0])):
        if half > 1:
            children = []
            for sign in (-1, 1):
                center = (c + sign * (half // 2)) % 64
                child_sector = sector[:i] + [[center, half // 2]] + sector[i + 1:]
                child_terms = [term for term in terms if term[0] != 8 * (i + 1) or term[1] not in (1, 5)]
                children.append([child_sector, child_terms])
            yield children
    if len(sector) < max_depth:
        yield [[sector + [[c, 8]], terms] for c in range(0, 64, 16)]


def optimize(math, rows, settings, scale):
    d = Fraction(settings["d"])
    mesh, shells = settings["replay_mesh"], settings["shells"]
    search = Search(math, d, settings, scale)

    def bound(row):
        return assess(math, row, d, mesh, shells, scale)

    def repair(row, original):
        new = search.solve(row)
        if new is None:
            return row, original
        value = bound(new)
        if value >= 0:
            search.rejected("rounded weights fail exact replay")
        return (new, value) if value < original else (row, original)

    values = [bound(row) for row in rows]
    failing = [entry for entry in rank(values) if Fraction(entry["upper"]) >= 0]
    replacements = {}
    changes = []
    for entry in failing:
        if search.solves >= search.lp_limit:
            break
        i = entry["row"]
        row, value = repair(rows[i], values[i])
        children = [row]
        if value >= 0:
            for option in list(splits(row, settings["max_depth"]))[:settings["split_options"]]:
                repaired = [repair(child, bound(child)) for child in option]
                if all(x < 0 for _, x in repaired):
                    children = [child for child, _ in repaired]
                    break
                if search.solves >= search.lp_limit:
                    break
        if children != [rows[i]]:
            replacements[i] = children
            changes.append({"parent": i, "before": entry, "sector": rows[i][0],
                            "children": [child[0] for child in children]})
        if len(children) == 1 and value >= 0:
            search.rejected("leaf remains unresolved")
    search.column.cache_clear()
    after = [child for i, row in enumerate(rows) for child in replacements.get(i, [row])]
    result = evaluate_cover(math, after, d, mesh, shells, scale)
    return {"kind": "search", "settings": settings, "scale": scale, "rows": after,
            "starting_failures": failing, "replacements": changes, "lp_calls": search.solves,
            "reasons": search.reason, "exact": result}


def validate_plan(plan):
    if plan["dictionary"] != DICTIONARY or not plan["stages"]:
        raise ValueError("invalid quadratic plan")
    for stage in plan["stages"]:
        if not (Fraction(stage["d"]) >= Fraction(341, 2000)
                and stage["shells"] in (16, 24, 32)
                and stage["discovery_mesh"] in (192, 384)
                and stage["replay_mesh"] in (1024, 1536, 3072)
                and stage["discovery_mesh"] % stage["shells"] == 0
                and stage["replay_mesh"] % stage["shells"] == 0
                and stage["frequency_limit"] in (80, 96)
                and 1 <= stage["lp_limit"] <= 20000 and 0 <= stage["split_options"] <= 9
                and 1 <= stage["max_depth"] <= 8):
            raise ValueError(f"invalid quadratic stage: {stage}")


def replay_record(math, base, record):
    if record["kind"] == "diagnostic":
        replayed = diagnostic(math, base)
        math.check(record == replayed, "diagnostic differs")
        return replayed
    stage = record["settings"]
    validate_plan({"dictionary": DICTIONARY, "stages": [stage]})
    math.check(record["scale"] == base["scale"], "witness scale")
    result = evaluate_cover(math, record["rows"], Fraction(stage["d"]),
                            stage["replay_mesh"], stage["shells"], record["scale"])
    math.check(record["exact"] == result, "quadratic replay differs")
    return {"kind": "search", "d": stage["d"], "mesh": stage["replay_mesh"],
            "shells": stage["shells"], **result}


def main():
    args = common.commands(__doc__, "diagnostic")
    cp = common.load(args.checkout, "arithmetic_engine/phase54_checkpoints.py")
    if args.command in ("status", "snapshot", "export"):
        print(cp.encode(common.checkpoint_command(cp, args)))
        return
    math = common.checker(args.checkout, CHECKER)
    math.calibrate()
    # Keep the exact functions and limit retained intermediate samples.
    math.cosine = lru_cache(maxsize=100000)(math.cosine.__wrapped__)
    math.wave = lru_cache(maxsize=2048)(math.wave.__wrapped__)
    math.jensen = lru_cache(maxsize=256)(math.jensen.__wrapped__)
    source = args.checkout / SOURCE
    math.check(sha256(source.read_bytes().replace(b"\r\n", b"\n")).hexdigest() == math.SPEC_SHA,
               "pinned quadratic spec hash")
    base = common.read_json(source)["quadratic"]
    if args.command == "diagnostic":
        print(cp.encode(diagnostic(math, base)))
    elif args.command == "replay":
        packet = common.read_json(args.packet)
        records = packet["stages"] if "stages" in packet else [packet]
        math.check(bool(records), "empty quadratic packet")
        for record in records:
            print(cp.encode(replay_record(math, base, record)))
    else:
        info = common.metadata(cp, args, "P55-Q-Jensen-Shell", source, math.__file__, __file__)
        validate_plan(info["plan"])
        stages = [None, *info["plan"]["stages"]]

        def evaluate(stage, db):
            if stage is None:
                return diagnostic(math, base)
            prior = cp.records(db)
            results = [r for r in prior if r["kind"] == "search"]
            rows = results[-1]["rows"] if results else base["rows"]
            return optimize(math, rows, stage, base["scale"])

        def summarize(record):
            if record["kind"] == "diagnostic":
                return {d: [r["worst"]["upper_micro"], len(r["failures"])]
                        for d, r in record["results"].items()}
            result = record["exact"]
            return {"d": record["settings"]["d"], "lp_calls": record["lp_calls"],
                    "starting_failures": len(record["starting_failures"]),
                    "failures": len(result["failures"]), "worst_micro": result["worst"]["upper_micro"],
                    "rows": result["rows"], "accepted": result["accepted"], "reasons": record["reasons"]}

        batches = len(stages) if args.batches is None else args.batches
        cp.run(args.job, info, stages, batches, evaluate, summarize, 64)


if __name__ == "__main__":
    main()
