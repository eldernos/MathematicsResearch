"""Replay the pinned quadratic calibration and report exact controlling rows."""

import argparse
import json
from fractions import Fraction
from hashlib import sha256
from math import ceil
from pathlib import Path
from runpy import run_path

CHECKER_HASH = "678a3909a421fbeaf5421481ff74744437e0e241d7cfff1dffa43eb74002a45b"
EXPECTED = {"297/2000": -1302, "743/5000": -880, "149/1000": 808, "3/20": 5027}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path)
    args = parser.parse_args()
    checker = args.checkout / "scripts" / "phase52_w2_ex_q_sol.py"
    if sha256(checker.read_bytes()).hexdigest() != CHECKER_HASH:
        raise ValueError("unexpected checker SHA-256")
    exact = run_path(str(checker))
    exact["audit_source"]()
    exact["calibrate"]()
    rows = exact["QUADRATIC"]
    depth = exact["sector_cover"](rows, 8)
    report = {"checker_sha256": CHECKER_HASH, "rows": len(rows), "depth": depth, "thresholds": {}}
    for d, expected in EXPECTED.items():
        bounds = [
            exact["row_bound"](row, 8, Fraction(1), Fraction(d), 2) for row in rows
        ]
        order = sorted(range(len(rows)), key=lambda index: (-bounds[index], index))
        worst = bounds[order[0]]
        upper = ceil(worst * 10**6)
        if upper != expected:
            raise ValueError(f"{d}: expected {expected}, got {upper}")
        entries = [
            {
                "index": i,
                "prefix": rows[i][0],
                "upper": rows[i][1],
                "lower": rows[i][2],
                "bound": str(bounds[i]),
                "upper_millionths": ceil(bounds[i] * 10**6),
            }
            for i in order
        ]
        report["thresholds"][d] = {
            "upper_millionths": upper,
            "accepted": worst < 0,
            "all_rows_ranked": entries,
        }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
