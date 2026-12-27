"""Exact closed enclosures. Refine the source if a wrap or a test is unresolved."""
from fractions import Fraction as Q
from math import floor


class Refine(ValueError):
    pass


def validate(box, base, n):
    if type(base) is not int or base < 2 or type(n) is not int or n < 1:
        raise ValueError("invalid base or length")
    if (type(box) is not tuple or len(box) != 2 or
            any(type(t) is not Q for t in box) or box[0] > box[1]):
        raise ValueError("expected an ordered pair of fractions")


def orbit(box, base, n):
    validate(box, base, n)
    lo, hi = box
    points = []
    for _ in range(n):
        k = floor(lo)
        if floor(hi) != k:
            raise Refine("wrap")
        lo, hi = lo - k, hi - k
        points.append((lo, hi))
        lo, hi = base * lo, base * hi
    return points


def bounds(points):
    """Order statistics are monotone even with ties and overlapping boxes."""
    n = len(points)
    lo, hi = (sorted(column) for column in zip(*points))

    def errors(sample):
        return (max(Q(i, n) - t for i, t in enumerate(sample, 1)),
                max(t - Q(i, n) for i, t in enumerate(sample)))

    plus_hi, minus_lo = errors(lo)
    plus_lo, minus_hi = errors(hi)
    return ((plus_lo + minus_lo, min(Q(1), plus_hi + minus_hi)),
            (max(plus_lo, minus_lo), max(plus_hi, minus_hi)))


def failures(pair, eps):
    if type(eps) is not Q or not 0 < eps < 1:
        raise ValueError("invalid tolerance")
    if any(lo <= eps < hi for lo, hi in pair):
        raise Refine("threshold")
    return tuple(lo > eps for lo, hi in pair)


def ranges(box, eps, first, last, cap):
    """Per length, (extreme, star). None means range at least cap."""
    validate(box, cap, last)
    if type(first) is not int or not 1 <= first <= last:
        raise ValueError("invalid length window")
    rows = {n: [None, None] for n in range(first, last + 1)}
    for b in range(2, cap + 1):
        sample = orbit(box, b, last)
        for n, row in rows.items():
            for i, bad in enumerate(failures(bounds(sample[:n]), eps)):
                if bad and row[i] is None:
                    row[i] = b - 1
    return rows


def refine(enclosures, eps, first, last, cap):
    """Retry with nested certified boxes. Fail closed on an exhausted source."""
    previous = None
    for box in enclosures:
        validate(box, cap, last)
        if previous and not previous[0] <= box[0] <= box[1] <= previous[1]:
            raise ValueError("inconsistent refinement")
        try:
            return ranges(box, eps, first, last, cap)
        except Refine:
            previous = box
    raise Refine("insufficient source precision")


def horizon(rows):
    """Suffix minima with a common base cap. None means censored."""
    best = [None, None]
    result = {}
    for n in sorted(rows, reverse=True):
        for i, value in enumerate(rows[n]):
            if value is not None and (best[i] is None or value < best[i]):
                best[i] = value
        result[n] = best.copy()
    return result
