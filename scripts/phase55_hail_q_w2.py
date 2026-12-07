"""Resume the Wave I angular partition and replay exact Wave II covers."""

import importlib.util
from fractions import Fraction
from functools import lru_cache
from pathlib import Path


def load_sibling(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


q = load_sibling("phase55_hail_q_worker")
common = q.common
DICTIONARY = "phase55-jensen-w2-v1"


class Search(q.Search):
    def basis(self, sector, prior):
        keys = set(super().basis(sector, prior))
        # Alternate lower rotations can help on the thin unresolved leaves.
        keys.update((f, 2, h) for f, kind, _, _ in prior if kind == 2 for h in range(-11, 12, 2))
        return tuple(sorted(keys))


def volume(row, depth):
    cells = 64 ** (depth - len(row[0]))
    for _, half in row[0]:
        cells *= 2 * half
    return cells


def optimize(math, rows, settings, scale):
    search = Search(math, Fraction(settings["d"]), settings, scale)
    depth = settings["max_depth"]

    def bound(row):
        return q.assess(math, row, search.d, search.replay_mesh, search.shells, scale)

    def repair(row, value):
        if value < 0 or search.solves >= search.lp_limit:
            return row, value
        candidate = search.solve(row)
        if candidate is None:
            return row, value
        upper = bound(candidate)
        if upper >= 0:
            search.rejected("rounded weights fail exact replay")
        return (candidate, upper) if upper < value else (row, value)

    def priority(children):
        failures = [(child, upper) for child, upper in children if upper >= 0]
        return (sum(volume(child, depth) for child, _ in failures),
                max((upper for _, upper in failures), default=0), len(children))

    values = [bound(row) for row in rows]
    starting = [entry for entry in q.rank(values) if Fraction(entry["upper"]) >= 0]
    changes = {}
    refinement = []
    for entry in starting:
        if search.solves >= search.lp_limit:
            break
        i = entry["row"]
        children = [repair(rows[i], values[i])]
        # Commit a partial refinement only when it certifies some angular cells
        # or lowers the worst exact bound. Retry its failing children next.
        for _ in range(12):
            failing = [(upper, j) for j, (_, upper) in enumerate(children) if upper >= 0]
            if not failing or search.solves >= search.lp_limit:
                break
            upper, j = max(failing)
            leaf = children[j][0]
            options = list(q.splits(leaf, depth))
            if len(leaf[0]) < depth:
                options.insert(0, options.pop())
            best = [(leaf, upper)]
            for option in options[:settings["split_options"]]:
                candidate = [repair(child, bound(child)) for child in option]
                if priority(candidate) < priority(best):
                    best = candidate
                if priority(best)[0] == 0 or search.solves >= search.lp_limit:
                    break
            if len(best) == 1:
                search.rejected("leaf remains unresolved")
                break
            children[j:j + 1] = best
        updated = [row for row, _ in children]
        if updated != [rows[i]]:
            changes[i] = updated
            refinement.append({"parent": i, "sector": rows[i][0], "before": entry,
                               "children": [row[0] for row in updated]})
    search.column.cache_clear()
    after = [child for i, row in enumerate(rows) for child in changes.get(i, [row])]
    # Recompute the complete partition as an exact check on every stage.
    result = q.evaluate_cover(math, after, search.d, search.replay_mesh, search.shells, scale)
    return {"kind": "search", "settings": settings, "scale": scale, "rows": after,
            "starting_failures": starting, "replacements": refinement, "lp_calls": search.solves,
            "reasons": search.reason, "exact": result}


def summarize(record):
    return {"d": record["settings"]["d"], "lp_calls": record["lp_calls"],
            "starting_failures": len(record["starting_failures"]),
            "failures": len(record["exact"]["failures"]), "replacements": len(record["replacements"]),
            "worst_micro": record["exact"]["worst"]["upper_micro"],
            "accepted": record["exact"]["accepted"], "reasons": record["reasons"]}


def main():
    args = common.commands(__doc__, "calibrate")
    cp = common.load(args.checkout, "arithmetic_engine/phase54_checkpoints.py")
    if args.command in ("status", "snapshot", "export"):
        print(cp.encode(common.checkpoint_command(cp, args)))
        return
    math = common.checker(args.checkout, q.CHECKER)
    math.calibrate()
    math.cosine = lru_cache(maxsize=100000)(math.cosine.__wrapped__)
    math.wave = lru_cache(maxsize=2048)(math.wave.__wrapped__)
    math.jensen = lru_cache(maxsize=256)(math.jensen.__wrapped__)
    spec = args.checkout / q.SOURCE
    math.check(cp.digest(spec) == math.SPEC_SHA, "pinned quadratic spec hash")
    source = Path(__file__).resolve().parents[1] / "notes/phase55/manifests/q-near-frontier.json"
    if not source.exists():
        source = Path(__file__).with_name("q-near-frontier.json")
    base = common.read_json(source)
    math.check(Fraction(base["settings"]["d"]) == Fraction(3413, 20000), "Wave I threshold")
    if args.command == "replay":
        packet = common.read_json(args.packet)
        math.check(packet.get("source_seed_sha256") == cp.digest(source), "input witness hash")
        math.check(packet.get("checker_sha256") == cp.digest(Path(math.__file__)), "checker hash")
        result = q.replay_record(math, base, packet)
        math.check(result["accepted"] and result["depth"] <= 8, "strict complete certificate")
        twice = 2 * (1 + Fraction(result["d"]))
        transfers = {"B": str(twice / 2), "digit_coefficient_squared": str(twice),
                     "basis2_ceiling": str(1 / twice)}
        math.check(packet["transfers"] == transfers, "exact transfers")
        print(cp.encode({**result, **transfers}))
        return
    if args.command == "calibrate":
        print(cp.encode(q.replay_record(math, base, base)))
        return
    info = common.metadata(cp, args, "P55-Q-Jensen-Shell-W2", source, math.__file__, __file__)
    info["wave1_worker_sha256"] = cp.digest(Path(q.__file__))
    plan = info["plan"]
    math.check(plan["dictionary"] == DICTIONARY, "Wave II dictionary")
    q.validate_plan({**plan, "dictionary": q.DICTIONARY})
    stages = plan["stages"]

    def evaluate(stage, db):
        results = cp.records(db)
        lower = [r for r in results if Fraction(r["settings"]["d"]) <= Fraction(stage["d"])]
        seed = lower[-1] if lower else (results[-1] if results else base)
        # Keep split repairs from the first attempt for the fallback threshold.
        return optimize(math, seed["rows"], stage, base["scale"])

    cp.run(args.job, info, stages, args.batches or len(stages), evaluate, summarize, 64)


if __name__ == "__main__":
    main()
