"""Exact finite checks for the logarithmic clock and radix window arguments."""

from fractions import Fraction as Q
from itertools import pairwise
from math import prod


def require(condition, label):
    if not condition:
        raise RuntimeError(label)


def greedy(hits, p, n, k):
    available = p
    selected = []
    for hit in hits:
        if available <= hit < n:
            selected.append(hit)
            available = hit + k
    return selected


def clock(hits, p, n, deleted, ratio):
    """Check the multiplicative version, with log(ratio) as allowance."""
    gaps = list(pairwise(hits))
    waits = []
    cursor = p
    for a, z in deleted:
        require(cursor <= a < z <= n, "ordered clipped deletions")
        if cursor < a:
            waits.append((cursor, a))
        cursor = z
    if cursor < n:
        waits.append((cursor, n))

    charged = []
    for a, z in waits:
        owners = [(u, v) for u, v in gaps if u <= a < z <= v]
        require(len(owners) == 1, "unique original gap")
        charged.extend(owners)
    require(len(charged) == len(set(charged)), "distinct charges")
    require(len(waits) <= len(deleted) + 1, "wait count")
    discards = prod(Q(z, a) for a, z in deleted)
    wait_product = prod(Q(z, a) for a, z in waits)
    excess = prod(max(Q(1), Q(v, u) / ratio) for u, v in gaps)
    require(discards * wait_product == Q(n, p), "exact clock partition")
    require(wait_product <= ratio ** (len(deleted) + 1) * excess, "wait budget")
    by_length = prod(1 + Q(z - a, p) for a, z in deleted)
    require(discards <= by_length, "discarded clock time")


def check_clocks():
    cases = 0
    for mask in range(1 << 6):
        hits = [1] + [i for i in range(2, 8) if mask & (1 << (i - 2))] + [9]
        for p in range(2, 8):
            for n in range(p + 1, 9):
                for k in range(1, 5):
                    selected = greedy(hits, p, n, k)
                    windows = [(h, min(h + k, n)) for h in selected]
                    cells = [(a, min(a + k, n)) for a in range(p, n, k)
                             if any(a <= h < min(a + k, n) for h in hits)]
                    for ratio in (Q(1), Q(4, 3), Q(2)):
                        clock(hits, p, n, windows, ratio)
                        clock(hits, p, n, cells, ratio)
                        cases += 2
    require(greedy([1, 3, 5, 9], 3, 6, 2) == [3, 5], "exact restart")
    require(greedy([1, 3, 9], 4, 8, 2) == [], "empty selection")
    require(Q(8, 4) > Q(4, 3), "omitting the cutoff-crossing excess fails")
    return cases


def norm(v):
    r = v % 1
    return min(r, 1 - r)


def orbit(b, x, n):
    values = []
    for _ in range(n):
        x %= 1
        values.append(x)
        x *= b
    return values


def hit_indices(b, values, threshold):
    return [i for i, v in enumerate(values) if norm((b - 1) * v) >= threshold]


def inside(values, a, width):
    return [(v - a) % 1 < width for v in values]


def interval_gap(values):
    """N times one minus discrepancy, via limits of the linear CDF."""
    n = len(values)
    cdf = [Q(0)]
    for a in set(values):
        cdf.extend([sum(v < a for v in values) - n * a,
                    sum(v <= a for v in values) - n * a])
    return n - max(cdf) + min(cdf)


def circular_gap(values):
    """Independently enumerate limiting arcs with both endpoints occupied."""
    n = len(values)
    support = set(values)
    return min(n - sum((v - a) % 1 <= (z - a) % 1 for v in values)
               + n * ((z - a) % 1) for a in support for z in support)


def critical_starts(values, width):
    points = sorted(set(values) | {(v - width) % 1 for v in values})
    return points + [((a + z) / 2) % 1 for a, z in pairwise(points + [points[0] + 1])]


def check_arcs():
    cases = 0
    for b in range(2, 6):
        for q in range(2, 16):
            for p in range(q):
                values = orbit(b, Q(p, q), 13)
                gap = interval_gap(values)
                require(gap == circular_gap(values), "linear and circular suprema")
                for c in ((Q(1, 3), Q(106, 257)) if b == 2 else (Q(1, b + 1),)):
                    hits = hit_indices(b, values, c)
                    forward = greedy(hits, 1, len(values) - 1, 2)
                    require(gap >= min(len(forward), len(values) * c / 2), "forward pairs")
                    for k in range(2, 6):
                        chosen = greedy(hits, k, len(values), k)
                        width = Q(1, 4 * b ** k) if c == Q(106, 257) else c / (2 * b ** k)
                        require(gap >= min(len(chosen) * (k // 2), len(values) * width),
                                "predecessor gap")
                        size = (k + 1) // 2
                        blocks = [(a, a + size) for a in range(size, len(values) - size + 1, size)
                                  if any(a <= h < a + size for h in hits)]
                        require(gap >= min(len(blocks) * (size // 2), len(values) * width),
                                "fixed grid gap")
                        for a in critical_starts(values, width):
                            flags = inside(values, a, width)
                            opposite = inside(values, (a + width) % 1, 1 - width)
                            require(all(f != g for f, g in zip(flags, opposite)), "complement")
                            for start, end in [(h - k, h) for h in chosen] + [
                                    (u - size, u) for u, _ in blocks]:
                                segment = flags[start:end]
                                require(not any(f and g for f, g in pairwise(segment)),
                                        "every adjacent pair excluded")
                                require(segment.count(False) >= len(segment) // 2, "parity")
                        cases += 1
    return cases


def check_controls():
    for j in range(3, 8):
        p, n, k = 2 ** (2 ** j), 2 ** (2 ** (j + 1)), 2 ** j
        hits = range(p, p + k * k)
        require(len(hits) == k * k and p * p == n, "cluster scale")
        require(len(greedy(hits, p, n, k)) == k, "cluster spacing loss")

    spike = orbit(2, Q(1, 2 ** 7), 14)
    require(hit_indices(2, spike, Q(106, 257)) == [6], "single spike")
    for k in (4, 5):
        flags = inside(spike, Q(0), Q(1, 4 * 2 ** k))
        require(flags[6 - k:6].count(False) == k, "spike predecessor block")
    require([i % 2 == 0 for i in range(5)].count(False) == 2, "odd parity sharp")
    require(inside(orbit(2, Q(31, 32), 6), Q(15, 16), Q(9, 16)) ==
            [True, True, False, False, False, True], "dyadic wrap endpoints")
    periodic = orbit(2, Q(1, 3), 12)
    require(sum(inside(periodic, Q(1, 3), Q(1, 64))) == 6, "wrong arc in base two")
    fixed = orbit(3, Q(1, 2), 12)
    require(all(inside(fixed, Q(1, 2), Q(1, 64))), "wrong arc at radix fixed point")

    for b in range(2, 12):
        threshold = Q(1, b + 1)
        values = orbit(b, threshold / (b - 1), 2)
        require(hit_indices(b, values, threshold) == [0, 1], "quiet equality is a hit")
        require((b ** 2 - 1) * values[0] == 1, "signed error integer defect")


def main():
    print(f"clock partitions (greedy and grid, exact ratios): {check_clocks()}")
    print(f"radix-window configurations (both signs, exact fractions): {check_arcs()}")
    check_controls()
    print("controls: cutoff crossing, clustered hits, single spike, parity, dyadic wrap, wrong arcs, quiet equality")
    print("PASS finite checks")


if __name__ == "__main__":
    main()
