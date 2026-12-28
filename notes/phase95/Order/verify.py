"""Finite checks of the order constructions. Only standard-library integers."""

from itertools import product
from math import isqrt
from pathlib import Path
import sys


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def reject(reason, action):
    try:
        action()
    except ValueError as exc:
        if str(exc) == reason:
            return
        raise
    raise RuntimeError("accepted mutation: " + reason)


def root(t, d):
    lo, hi = 0, t
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**d >= t:
            hi = mid
        else:
            lo = mid
    require(lo**d < t <= hi**d, "integer root")
    return hi


def deadlines(targets, d, k=0):
    """Stream zero uses all even slots. Positive streams use exact valuation k."""
    last = 0
    for t in targets:
        threshold = 2 * root(t, d)
        if k:
            start = 1 << k
            gap = 2 * start
            wait = max(last + 1, threshold) - start
            last = start + gap * ((wait + gap - 1) // gap)
        else:
            last = max(last + 2, threshold)
        yield last


def plan(streams, d):
    jobs = {}
    for k, targets in streams.items():
        gap = 2 << k
        last = peak = 0
        for n, (t, m) in enumerate(zip(targets, deadlines(targets, d, k)), 1):
            require(m > last and m % 2 == 0, "deadline order")
            if k:
                require(m & -m == 1 << k, "wrong stream")
            require((m // 2)**d >= t, "early deadline")
            require(m - gap <= last or ((m - gap) // 2)**d < t,
                    "unnecessary delay")
            peak = max(peak, root(t, d))
            require(m <= gap * n + 2 * peak, "running maximum")
            if not k:
                direct = max(2 * (root(s, d) + n - i)
                             for i, s in enumerate(targets[:n], 1))
                require(m == direct, "unrolled recurrence")
            require(m not in jobs, "slot collision")
            jobs[m] = t
            last = m
    require(len(jobs) == sum(map(len, streams.values())), "missing job")
    return jobs


def emit(jobs):
    used = set()
    least = 2
    for j in range(1, max(jobs) + 1):
        t = jobs.get(j)
        if t is None or t in used:
            while least in used:
                least += 1
            t = least
        used.add(t)
        yield t


def audit(jobs, out, d):
    """Independent prefix and inverse checks using positions, with no lookahead."""
    require(len(out) == max(jobs), "missing slot")
    positions = {}
    fresh = reused = fillers = 0
    next_missing = 2
    for j, b in enumerate(out, 1):
        require(b >= 2 and b not in positions, "duplicate output")
        require(b <= 2 * j**d, "polynomial cap")
        t = jobs.get(j)
        if t is not None and t not in positions:
            require(b == t, "missed request")
            fresh += 1
        else:
            reused += int(t is not None)
            fillers += 1
            require(b == next_missing and b <= j + 1, "missing filler")
        positions[b] = j
        while next_missing in positions:
            next_missing += 1
        require(next_missing >= fillers + 2, "filler coverage")
        require(fillers >= (j + 1) // 2, "filler density")
    for b in range(2, fillers + 2):
        require(positions[b] <= 2 * (b - 1),
                "inverse bound")
    for m, t in jobs.items():
        require(t in positions and positions[t] <= m, "late target")
    return fresh, reused, fillers


def single():
    cases = fresh = reused = fillers = 0
    for d in range(1, 5):
        for row in product((2, 3, 7, 10, 17), repeat=4):
            jobs = plan({0: row}, d)
            a, b, c = audit(jobs, list(emit(jobs)), d)
            fresh += a
            reused += b
            fillers += c
            cases += 1
    require(fresh > 0 and reused > 0, "unexercised branch")
    return f"single cases={cases} fresh={fresh} reused={reused} fillers={fillers}"


def sqrt2_star(b, n, a, c):
    """Strict test at sqrt(2) on enclosing endpoints, scaled by 2^128."""
    scale = 1 << 128
    points = sorted(isqrt(2 * (scale * b**i)**2) % scale for i in range(n))
    require(all(x + 1 < y for x, y in zip(points, points[1:])), "rank tie")
    margins = [c * max((i + 1) * scale - n * z, n * z - i * scale)
               - a * n * scale for i, z in enumerate(points)]
    # Moving any sample up by one grid unit changes the maximum by at most cn.
    margin = max(margins)
    require(abs(margin) > c * n, "unresolved comparison")
    return margin > 0


def first(n, a, c):
    # z = sqrt(2)-1. Compare z and 1-z to a/c by squaring positive sides.
    if (c * (n - 1) <= n * a and 2 * c**2 <= (a + c)**2
            and (2 * c - a)**2 <= 2 * c**2):
        return None
    for b in range(2, 5001):
        if sqrt2_star(b, n, a, c):
            return b
    raise RuntimeError("finite base budget exhausted")


def multi():
    tolerances = [(1, 2), (1, 3), (2, 3), (1, 4)]
    rows = [[first(n, a, c) for n in range(1, 9)] for a, c in tolerances]
    require(rows[0] == [2, 3, 5, 10, 10, 10, 217, 27], "first star")
    require(rows[2] == [None, None, None, 4517, 449, 2098, 2098, 2979],
            "short lengths or strict threshold")
    streams = {k: [t if t is not None else 2 for t in row]
               for k, row in enumerate(rows, 1)}
    lines = ["sqrt2 1/2=" + ",".join(map(str, rows[0])),
             "sqrt2 2/3=" + ",".join("-" if t is None else str(t) for t in rows[2])]
    for d in (1, 2, 3):
        jobs = plan(streams, d)
        out = list(emit(jobs))
        fresh, reused, fillers = audit(jobs, out, d)
        for k, (a, c) in enumerate(tolerances, 1):
            for n, m in enumerate(deadlines(streams[k], d, k), 1):
                t = rows[k - 1][n - 1]
                if t is not None:
                    pos = out.index(t) + 1
                    require(pos <= m and sqrt2_star(out[pos - 1], n, a, c),
                            "missing failure by deadline")
        lines.append(f"multi d={d} jobs={len(jobs)} last={len(out)} "
                     f"fresh={fresh} reused={reused} fillers={fillers}")
    return lines


def star(points, scale):
    """Numerator of star discrepancy with denominator len(points) * scale."""
    n = len(points)
    sorted_value = max(max((i + 1) * scale - n * z, n * z - i * scale)
                       for i, z in enumerate(sorted(points)))
    # Count both at and immediately to the right of each sample, including ties.
    direct = max(abs(scale * hits - n * z) for z in set(points)
                 for hits in (sum(y < z for y in points), sum(y <= z for y in points)))
    require(sorted_value == direct, "star formula")
    return direct


def concentration():
    cases = 0
    for j in range(2, 9):
        scale = 4 * j
        for n in range(1, 6):
            for tail in product(range(1, 4), repeat=n - 1):
                for z in range(scale):
                    points = (z,) + tail
                    hits = sum(j * y < scale for y in points)
                    lower = (n - 1) * scale - n * 4
                    excess = hits * scale - n * 4
                    require(star(points, scale) >= excess >= lower, "zeroth charge")
                    require((3 * (j * (n - 1) - n) > n * j)
                            == (3 * lower > n * scale), "strict transfer")
                    cases += 1
    return f"concentration cases={cases} grid=4j stages=2..8 lengths=1..5"


def controls():
    jobs = plan({0: [17, 17]}, 2)
    out = list(emit(jobs))
    require(out[-3] == 17 and out[-1] != 17, "reuse fixture")
    reject("duplicate output", lambda: audit(jobs, out[:-1] + [17], 2))
    reject("missing filler", lambda: audit(jobs, [2, 4, 3] + out[3:], 2))
    reject("missing slot", lambda: audit(jobs, out[1:], 2))
    reject("polynomial cap", lambda: audit(jobs, [3] + out[1:], 2))
    reject("missed request", lambda: audit(jobs, out[:-3] + [11] + out[-2:], 2))
    # Requesting the same base twice is legal. Scheduling two jobs at one slot is not.
    reject("slot collision", lambda: plan({0: [5], 1: [5]}, 2))
    points = tuple((19 * 9**i) % 24 for i in range(4))
    actual = star(points, 24)
    require(points == (19, 3, 3, 3) and actual == 60, "zeroth fixture")
    reject("omitted zero", lambda: require(actual >= 4 * (24 - 6), "omitted zero"))
    require(star((6, 18), 24) == 12, "equality fixture")
    reject("weak failure", lambda: require(star((6, 18), 24) > 12, "weak failure"))
    return ("rejected duplicate-output missing-filler missing-slot cap missed-request "
            "slot-collision omitted-zero weak-failure")


def main():
    lines = [single(), *multi(), concentration(), controls()]
    data = ("\n".join(lines) + "\n").encode("ascii")
    if sys.argv[1:]:
        if len(sys.argv) not in (2, 3) or sys.argv[1] != "--check":
            raise SystemExit("usage: verify.py [--check [TRANSCRIPT]]")
        path = Path(sys.argv[2]) if len(sys.argv) == 3 else Path(__file__).with_name("expected.txt")
        if path.read_bytes() != data:
            raise SystemExit("transcript mismatch")
    sys.stdout.buffer.write(data)


if __name__ == "__main__":
    main()
