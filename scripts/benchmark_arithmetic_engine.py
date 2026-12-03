#!/usr/bin/env python3
"""Time shipped searches in fresh databases and check worker-count reproducibility."""

import argparse
import cProfile
import json
from pathlib import Path
import platform
import pstats
import subprocess
import sys
import tempfile
from time import perf_counter_ns

from arithmetic_engine.search import Domain
from arithmetic_engine.store import Store
from arithmetic_engine.verifier import read, source_record

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "scripts/arithmetic_research_engine.py"
CASES = ("regressions", "logarithms", "digit-discovery", "joint-discovery", "machin",
         "phase42-frontier", "stern-discovery")


def run_cli(*args):
    result = subprocess.run([sys.executable, "-B", str(CLI), *map(str, args)], capture_output=True, text=True, check=False)
    if result.returncode:
        raise RuntimeError(result.stderr or result.stdout)
    return json.loads(result.stdout)


def benchmark_case(case, config, workers):
    expected = None
    rows = []
    with tempfile.TemporaryDirectory() as root:
        for count in workers:
            db = Path(root) / f"{count}.sqlite"
            job = run_cli("submit", db, config)["job"]
            start = perf_counter_ns()
            report = run_cli("run", db, "--job", job, "--workers", count, "--quiet",
                             "--memory-mib", max(512, 128 * (count + 1)))
            elapsed = perf_counter_ns() - start
            with Store(db) as store:
                candidate_ids = [r[0] for r in store.db.execute("SELECT id FROM candidates ORDER BY id")]
                frontier = list(map(tuple, store.db.execute(
                    "SELECT scope,candidate,profile FROM frontier ORDER BY scope,candidate")))
            result = (candidate_ids, frontier, report["stats"])
            if expected is not None and result != expected:
                raise AssertionError("candidate IDs, frontier or counters differ by worker count")
            expected = result
            rows.append(dict(case=case, workers=count, elapsed_ms=elapsed // 1_000_000, total=report["total"],
                             unique_results=report["unique_results"], database_bytes=db.stat().st_size,
                             stats=report["stats"]))
    return rows


def main():
    sys.set_int_max_str_digits(0)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=CASES, nargs="+", default=list(CASES))
    parser.add_argument("--workers", type=int, nargs="+", default=[1, 2])
    parser.add_argument("--profile", choices=CASES, help="profile a single local mathematical kernel run")
    args = parser.parse_args()
    if len(set(args.workers)) != len(args.workers) or not all(1 <= w <= 8 for w in args.workers):
        parser.error("supply distinct worker counts from 1 through 8")
    configs = ROOT / "docs/engine/examples"
    if args.profile:
        domain = Domain(read(configs / (args.profile + ".json")))
        source = source_record()
        with cProfile.Profile() as profile:
            for index in range(domain.count):
                domain.evaluate(index, source, 200_000, 4 << 20)
        pstats.Stats(profile).strip_dirs().sort_stats("cumulative").print_stats(18)
        return
    results = []
    for case in args.case:
        results.extend(benchmark_case(case, configs / (case + ".json"), args.workers))
    print(json.dumps({"system": platform.platform(), "python": platform.python_version(), "measurements": results}, indent=2))


if __name__ == "__main__":
    main()
