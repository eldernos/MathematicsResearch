"""Direct modular powers and brute force arcs. No sorted sample or CDF extrema."""
from fractions import Fraction as Q
from math import lcm


def orbit(box, b, n):
    if (type(b) is not int or b < 2 or type(n) is not int or n <= 0 or
            type(box) is not tuple or len(box) != 2 or
            any(type(x) is not Q for x in box) or box[1] < box[0]):
        raise ValueError("bad input")
    d = lcm(*(x.denominator for x in box))
    left, right = (int(x * d) for x in box)
    points = []
    for j in range(n):
        k, u = divmod(left * b**j, d)
        h, v = divmod(right * b**j, d)
        if k != h:
            raise ValueError("refine at integer")
        if any(not (v < p or q < u or p == q == u == v) for p, q in points):
            raise ValueError("refine at collision")
        points.append((u, v))
    return points, d


def bounds(points, d):
    # Every pair defines a directed closed arc. Its half-open excess
    # approaches the same value as the right end moves outwards.
    n = len(points)
    low = high = star_low = star_high = 0
    for a, A in points:
        before = sum(t < a for t, _ in points)
        through = sum(t <= a for t, _ in points)
        star_low = max(star_low, through*d - n*A, n*a - before*d)
        star_high = max(star_high, through*d - n*a, n*A - before*d)
        distances = [(t - a) % d for t, _ in points]
        for b, B in points:
            offset = d if b < a else 0
            count = sum(t <= b - a + offset for t in distances)
            shortest = longest = 0
            if b != a:
                shortest, longest = b - A + offset, B - a + offset
            low = max(low, count*d - n*longest)
            high = max(high, count*d - n*shortest)
    return ((Q(low, n*d), Q(high, n*d)),
            (Q(star_low, n*d), Q(star_high, n*d)))


def ranges(box, eps, first, last, cap):
    if (type(eps) is not Q or not 0 < eps < 1 or type(first) is not int or
            type(last) is not int or not 0 < first <= last or
            type(cap) is not int or cap < 2):
        raise ValueError("bad parameters")
    bad = {(n, j): [] for n in range(first, last + 1) for j in (0, 1)}
    for b in range(2, cap + 1):
        sample, d = orbit(box, b, last)
        for n in range(first, last + 1):
            for j, (lo, hi) in enumerate(bounds(sample[:n], d)):
                if lo > eps:
                    bad[n, j].append(b)
                elif hi > eps:
                    raise ValueError("refine at threshold")
    return {n: [min(bad[n, j]) - 1 if bad[n, j] else None for j in (0, 1)]
            for n in range(first, last + 1)}
