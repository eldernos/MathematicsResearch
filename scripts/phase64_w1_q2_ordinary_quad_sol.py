"""Exact replay for the Phase 64 ordinary quadratic audit."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import isqrt
from random import Random


def require(condition, context):
    if not condition:
        raise ArithmeticError(context)


def scaled_floor(s, delta, scale):
    return (scale * s + isqrt(scale * scale * delta)) // 2


def audit_quadratics():
    cases = boundaries = starts = 0
    signs = set()
    for s, p in product(range(-32, 33), repeat=2):
        delta = s * s - 4 * p
        if delta <= 0 or isqrt(delta) ** 2 == delta:
            continue
        a = scaled_floor(s, delta, 1)
        b, c = 2 * a - s, s * a - a * a - p
        require(delta >= 5 and delta % 4 in (0, 1), (s, p, delta))
        require(0 < c <= b and b * b + 4 * c == delta, (s, p, b, c))
        require(a == (s + isqrt(delta)) // 2, (s, p, a))
        cases += 1
        signs.add(((s > 0) - (s < 0), (p > 0) - (p < 0)))
        if delta == 5:
            require((b, c) == (1, 1), (s, p))
            boundaries += 1

        old_x, old_y, old_conjugate = a, 0, s - a - 1
        for j in range(1, 49):
            scale = 1 << j
            floor_x = scaled_floor(s, delta, scale)
            floor_y = scaled_floor(-b, delta, scale)
            floor_conjugate = scale * s - floor_x - 1
            require(floor_y == floor_x - scale * a, (s, p, j))
            require(
                floor_y * floor_y + b * scale * floor_y < c * scale * scale
                < (floor_y + 1) ** 2 + b * scale * (floor_y + 1),
                (s, p, j, "bracket"),
            )
            bit = floor_x - 2 * old_x
            midpoint = 2 * old_y + 1
            word = int(midpoint**2 + b * scale * midpoint < c * scale * scale)
            require(bit == word == floor_y - 2 * old_y in (0, 1), (s, p, j))
            require(floor_conjugate - 2 * old_conjugate == 1 - bit, (s, p, j))
            old_x, old_y, old_conjugate = floor_x, floor_y, floor_conjugate
            starts += 1
    require(boundaries > 0 and len(signs) == 5, signs)

    # q dominates the polynomial-dependent carry and arbitrary cutoff terms.
    for b, offset in product((1, 2, 10**20), (0, 100, 10**21)):
        q = max(10**16, 10**6 * b, 10**6 * offset) + 1
        require((8 + 2 * b) * 3 * q * q + 2 * b + 5 < Fraction(q**3, 1000), b)
        require(Fraction(119, 100) ** 4 > 2, "quarter-power scale")
        require(Fraction(119, 4400) * q + offset < Fraction(17, 625) * q, offset)
    print(f"quadratics={cases} delta5={boundaries} bit_starts={starts} uniform=1/44")


def modular_points(q):
    return [(v, (t * v) % q, t, (t**3 * v) % q)
            for t in range(q) for v in range(1, q)]


def audit_modular(q, points):
    sums = Counter()
    differences = Counter()
    for x, y in product(points, repeat=2):
        sums[tuple((a + b) % q for a, b in zip(x, y))] += 1
        differences[tuple((a - b) % q for a, b in zip(x, y))] += 1
    excessive = sum(max(count - 2, 0) for count in sums.values())
    require(excessive <= 2 * q**3, (q, excessive))
    split = sum(k == 3 for (m0, _, d, _), k in differences.items() if m0 and d)
    require(split > 0, q)
    require(all(k <= 3 for (m0, _, d, _), k in differences.items() if m0 and d), q)
    return split


def integer_points(q, points, rng):
    base = 2 * q
    units = [rng.randrange(1, q) for _ in range(4)]
    offsets = [rng.randrange(q) for _ in range(4)]
    return sorted(
        1 + sum(((a * u + r) % q) * base**j
                for j, (a, u, r) in enumerate(zip(point, units, offsets)))
        for point in points
    )


def audit_integer(q, vertices):
    starts = defaultdict(list)
    fibers = defaultdict(set)
    for x in vertices:
        fibers[2 * x].add(x)
    for x, y in combinations(vertices, 2):
        starts[y - x].append(x)
        fibers[x + y].update((x, y))

    bad = {s: f for s, f in fibers.items() if len(f) > 2}
    excess = sum(len(f) - 2 for f in bad.values())
    degrees = Counter(x for fiber in bad.values() for x in fiber)
    require(0 < excess <= 2 * q**3, (q, excess))
    require(max(degrees.values()) <= 2 * q, (q, degrees))
    weighted = Fraction()
    rectangle = Fraction()
    for s in bad:
        for t in bad:
            if s >= t:
                continue
            c = len(bad[s] & bad[t])
            k = len(starts.get(t - s, ()))
            require(c <= k, (q, s, t, c, k))
            if c >= 2:
                weighted += Fraction(c * (c - 1), 2 * (k - 1))
    for row in starts.values():
        a = len(row)
        if a > 2:
            for u, v in combinations(row, 2):
                b = len(starts[v - u])
                require(b >= 2, (q, u, v))
                rectangle += Fraction(a - 2, b - 1)

    triple = sum(max(len(row) - 2, 0) for row in starts.values())
    close_limit = (2 * q) ** 4 // 8
    close_excess = sum(max(len(row) - 2, 0)
                       for h, row in starts.items() if h <= close_limit)
    require(0 < close_excess <= triple, (q, close_excess))
    degree_pairs = sum(d * (d - 1) // 2 for d in degrees.values())
    require(0 < 3 * triple <= 2 * rectangle <= 2 * weighted <= degree_pairs,
            (q, triple, rectangle, weighted, degree_pairs))
    print(f"q={q} integer_excess={excess} repeated_difference_excess={triple}"
          f" close_excess={close_excess} max_degree={max(degrees.values())} degree_pairs={degree_pairs}"
          f" rectangle={rectangle} weighted={weighted}")


def main():
    audit_quadratics()
    rng = Random(64)
    for q in (7, 11, 13, 17, 19):
        points = modular_points(q)
        print(f"q={q} modular_generic_triples={audit_modular(q, points)}")
        audit_integer(q, integer_points(q, points, rng))


if __name__ == "__main__":
    main()
