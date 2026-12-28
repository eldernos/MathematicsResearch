"""Exact finite controls for the Phase 95 C2 paper proof."""

from fractions import Fraction as F
from itertools import combinations, product
from math import prod
from pathlib import Path
import sys


def check(condition, message):
    if not condition:
        raise ValueError(message)


def subsets(values):
    for size in range(len(values) + 1):
        yield from map(frozenset, combinations(values, size))


def separation():
    for dimension in range(2, 6):
        width = F(1, 3 * dimension)
        low = [F(1, 3)] + [F(0)] * (dimension - 1)
        high = [x + width for x in low]
        check(sum(low) == F(1, 3) and sum(high) == F(2, 3), "sum arc")
        check(all(0 <= a < b <= 1 for a, b in zip(low, high)), "bad side")
        check(sum(1 for x in low if x) == 1, "two anchored terms needed")
        volume = prod(b - a for a, b in zip(low, high))
        inner = prod([low[0]] + high[1:])
        check(prod(high) - inner == volume, "anchored subtraction")
        floor = volume * F(1, 2)
        check(volume == F(1, (3 * dimension) ** dimension), "volume")
        check(2 * floor == volume and floor > 0, "star discrepancy")
        # On [0,1], f(0)=0, f(1)=dimension, f' and f'' have positive
        # constant terms and nonnegative coefficients.
        powers = range(1, dimension + 1)
        check(sum(1 ** j for j in powers) == dimension, "inverse image")
        check(all(j > 0 and j * (j - 1) >= 0 for j in powers), "derivatives")
        yield f"k={dimension - 1} width={width} volume={volume} star>={floor}"
    for d in range(1, 201):
        defect = F(max(0, d - 3), 9 * d) - F(1, 81)
        check((defect > F(1, 12)) == (d >= 22), "four zeros")
    for weight in range(1, 65):
        check(F(1, 12) - F(2 * weight, 48 * weight) == F(1, 24), "grid loss")
    yield f"zero-block d=22..200 triples star>{F(1, 24 * 288 ** 3)}"


def triples(n):
    if n <= 0:
        return ()
    start = 3 * ((n - 1) // 3) + 1
    return (frozenset(range(start, start + 3)),)


def triple_member(s):
    return (len(s) == 3 and min(s) > 0 and min(s) % 3 == 1
            and max(s) == min(s) + 2)


def overlaps(n):
    # T_i = {-i, i, i+1}, i >= 1.
    return tuple(frozenset((-i, i, i + 1))
                 for i in (-n, n, n - 1) if i >= 1)


def overlap_member(s):
    if len(s) != 3:
        return False
    a, b, c = sorted(s)
    return a == -b and b >= 1 and c == b + 1


def eligible(s, incidence):
    return not any(t <= s for n in s for t in incidence(n))


def families():
    for name, labels, incidence, member, expected in (
        ("triples", list(range(1, 13)), triples, triple_member, 7 ** 4),
        ("overlap", [*range(-5, 0), *range(1, 7)], overlaps, overlap_member, None),
    ):
        allowed = 0
        for s in subsets(labels):
            result = eligible(s, incidence)
            direct = not any(member(t) for t in subsets(sorted(s)))
            check(result == direct, "membership versus incidence")
            allowed += result
        if expected is not None:
            check(allowed == expected, "independent triple count")
        check(0 < allowed < 2 ** len(labels), "missing classification")
        yield f"{name} tested={2 ** len(labels)} eligible={allowed}"
    for i in (1, 5, 10 ** 6, 10 ** 80):
        for incidence, support in (
            (triples, frozenset((3 * i - 2, 3 * i - 1, 3 * i))),
            (overlaps, frozenset((-i, i, i + 1))),
        ):
            check(not eligible(support, incidence), "escaped support")
            check(all(eligible(support - {n}, incidence) for n in support), "minimality")
    # A common finite prefix cannot certify that a fresh pair never appears.
    for length in (1, 8, 64, 512):
        prefix = [frozenset((1, 2 * e + 2)) for e in range(length)]
        target = frozenset((1, 2 * length + 2))
        check(all(1 in t and t != target for t in prefix), "hub")
        check(not any(t <= target for t in prefix), "premature rejection")
        check(any(t <= target for t in prefix + [target]), "late exclusion")
    yield "late-support ambiguity checked at 4 finite horizons"


def derivative_controls():
    for n in range(32, 513):
        # Triple P=1+t+t^2 with both normalized derivatives <=3 on [1,2].
        check(4 * (n * (n - 1) - 6 * n - 3) >= n * (n + 3), "triple gap")
    for t in (F(-2), F(-1, 2), F(1, 3), F(3, 2)):
        for support in ([-7, -3, 4], [-5, -4], [3, 4, 5], [-8, 7, 8]):
            u = abs(t)
            first = sum(n * u ** n for n in support)
            second = sum(n * (n - 1) * u ** n for n in support)
            check(second >= (min(map(abs, support)) - 1) * abs(first), "ratio gap")
    old_scale = 1
    previous_cost = 1
    for j in range(1, 9):
        cost = previous_cost * (j + 1) ** (3 * j)
        scale = 3 * old_scale
        while scale < 2 ** (j + 2) * cost:
            scale *= 3
        check(cost * 2 ** (j + 2) <= scale, "low frequency budget")
        check(cost * 2 ** (j + 2) <= scale ** 5, "high frequency budget")
        old_scale = scale
        previous_cost = scale ** 2
    yield "derivative controls=481+16 synthetic stages=8"


def frequency(row, base, s, k):
    dim = len(row[0])
    top = max(i for i, h in enumerate(row, s) if any(h))
    head = row[top - s]
    direct = tuple(sum(h[d] * base ** i for i, h in enumerate(row, s))
                   for d in range(dim))
    for d in range(dim):
        horner = 0
        for h in reversed(row):
            horner = base * horner + h[d]
        check(horner * base ** s == direct[d], "Horner")
        tail = abs(direct[d] - head[d] * base ** top)
        check(tail * (base - 1) <= k * (base ** top - base ** s), "vector top")
    check(max(map(abs, direct)) >= base ** s, "zero vector")
    return direct


def oriented(b, c, x, y, fx, fy, s, k, h, groups):
    check(b >= c >= h >= 4 * k + 2, "orientation")
    residual = tuple(a + d for a, d in zip(fx, fy))
    norm = max(map(abs, residual))
    if norm >= h ** (s - 1):
        return False
    for coord in range(len(fx)):
        if fx[coord] == fy[coord] == 0:
            continue
        check(fx[coord] and fy[coord], "one-sided coordinate")
        i, p = max((i, v[coord]) for i, v in enumerate(x, s) if v[coord])
        j, q = max((j, v[coord]) for j, v in enumerate(y, s) if v[coord])
        check(p * q < 0, "same signs")
        u, v = abs(p), abs(q)
        a, d = u * b ** i, v * c ** j
        check(abs(a - d) * (c - 1) <= 2 * k * (a + d), "top error")
        check(abs(a - d) * (c - 1) <= 8 * k * min(a, d), "ratio bound")
        # Eliminate the j-th root in j |(a/v)^(1/j) - c| <= 16 k.
        check(v * max(0, j * c - 16 * k) ** j <= a * j ** j
              <= v * (j * c + 16 * k) ** j, "width")
        groups.setdefault((b, i, j, u, v), set()).add(c)
    return True


def vectors():
    bases = [10 ** 12, 6, 16, 10 ** 9, 11, 8, 7, 9]
    h, k, s, n = min(bases), 1, 3, 5
    digits = list(product(range(-k, k + 1), repeat=2))
    rows = [r for r in product(digits, repeat=n - s) if any(map(any, r))]
    table = {b: [(r, frequency(r, b, s, k)) for r in rows] for b in bases}
    groups, pairs = {}, set()
    exact = interior = mixed = scans = 0
    for b, c in product(bases, repeat=2):
        if b < c:
            continue
        for (x, fx), (y, fy) in product(table[b], table[c]):
            scans += 1
            if oriented(b, c, x, y, fx, fy, s, k, h, groups):
                pairs.add((b, c))
                zero = all(a + d == 0 for a, d in zip(fx, fy))
                exact += zero
                interior += not zero
                mixed += all(fx)
    for (_, _, j, _, _), partners in groups.items():
        check(j * (max(partners) - min(partners)) <= 32 * k, "diameter")
        check(len(partners) <= 1 + 32 * k, "cardinality")
    check(all((b, b) in pairs for b in bases), "diagonal")
    check({(16, 8), (11, 6), (10 ** 12, 10 ** 9)} <= pairs, "different scales")
    check(11 ** 3 - 6 ** 4 == h ** (s - 1) - 1, "near miss")
    total = 2 * len(pairs) - len(bases)
    check(total <= 2 * (1 + 32 * k) * k ** 2 * len(bases) * n ** 2, "ordered")
    check(mixed > 0 and interior > 0 and exact > 0, "missing witness type")
    yield f"vectors scans={scans} exact={exact} interior={interior} mixed={mixed}"
    yield f"ordered near pairs={total} center groups={len(groups)}"
    for b, c, x, y, expected in (
        (11, 10, ((-1, 1), (1, -1)), ((-2, 2), (-1, 1)), 10),
        (17, 12, ((1, -1),), ((-2, 2),), 1),
    ):
        fx, fy = frequency(x, b, 2, 2), frequency(y, c, 2, 2)
        check(max(abs(a + d) for a, d in zip(fx, fy)) == expected, "control")
        check(oriented(b, c, x, y, fx, fy, 2, 2, 10, {}) == (expected < 10), "tie")
    # Correct orientation has a bounded smaller-partner set. Reverse it.
    larger = {10 ** 10 + sum(d * 10 ** i for i, d in enumerate(row, 1))
              for row in product((-1, 0, 1), repeat=9)}
    check(len(larger) == 3 ** 9 > 33 * 11 ** 2, "reverse degree trap")
    yield f"strict boundary=10 interior=1 reverse partners={len(larger)}"


def negative_controls():
    for n in range(2, 65):
        # Last coordinate of (x,...,x^(2N)), x <= 1/4, at all binary times.
        check(2 ** (n - 1) * 2 ** n < 4 ** (2 * n), "dimension trap")
        check(1 - F(1, 2 ** n) > F(1, 2), "star excess")
    # Distribution uniform on [0,1/2)^2. Each nonzero projection has a
    # nonzero coordinate whose dilation has density bounded as below.
    for weight in range(1, 129):
        check(F(2 * ((weight + 1) // 2), weight) <= 2, "projection density")
    for p in (F(i, 128) for i in range(129)):
        check(min(p, 1 - p) <= F(1, 2), "scalar tolerance")
    check(1 - F(1, 2) ** 2 == F(3, 4) > F(1, 2), "box tolerance")
    yield "negative controls: growing dimension; scalar 1/2 versus box 3/4"


def main():
    lines = [line for suite in (separation, families, derivative_controls,
                                vectors, negative_controls) for line in suite()]
    data = ("\n".join(lines) + "\n").encode("ascii")
    if len(sys.argv) == 3 and sys.argv[1] == "--check":
        if Path(sys.argv[2]).read_bytes() != data:
            raise SystemExit("transcript mismatch")
    elif len(sys.argv) != 1:
        raise SystemExit("usage: verify.py [--check expected.txt]")
    sys.stdout.buffer.write(data)


if __name__ == "__main__":
    main()
