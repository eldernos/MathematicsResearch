"""Finite checks of the power-tuple criterion. All matrix operations are integral."""

from itertools import combinations
from pathlib import Path
import sys


def check(condition, message):
    if not condition:
        raise ValueError(message)


def subsets(labels):
    for size in range(len(labels) + 1):
        for part in combinations(labels, size):
            yield frozenset(part)


def downward(family):
    return all(face - {k} in family for face in family for k in face)


def validate(labels, family):
    check(len(set(labels)) == len(labels), "duplicate exponent")
    check(0 not in labels, "zero exponent")
    check(all(face <= set(labels) for face in family), "unknown exponent")
    check(frozenset() in family, "missing empty set")
    check(all(frozenset([k]) in family for k in labels), "missing singleton")
    check(downward(family), "not downward closed")


def validate_map(support):
    check(any(k not in (0, 1) for k in support), "affine exclusion")


def integer_rank(rows):
    """Rank over Q by eliminating without division."""
    rank = 0
    for col in range(len(rows[0])):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        a = rows[rank][col]
        for i in range(rank + 1, len(rows)):
            b = rows[i][col]
            if b:
                rows[i] = [a * x - b * y for x, y in zip(rows[i], rows[rank])]
        rank += 1
    return rank


def dependent(face, support):
    # Columns are 1, f_T and the monomials of S, in Laurent coefficient coordinates.
    rows = [[int(k == 0), int(k in support), *(int(k == j) for j in sorted(face))]
            for k in sorted(face | support | {0})]
    return integer_rank(rows) < len(face) + 2


def audit(labels, family):
    validate(labels, family)
    universe = set(subsets(labels))
    excluded = universe - family
    minimal = {t for t in excluded if all(t - {k} in family for k in t)}
    check(minimal == {t for t in excluded if not any(u < t for u in excluded)},
          "incorrect minimal exclusions")
    check(not any(t < u for t in minimal for u in minimal), "not an antichain")
    check({s for s in universe if any(t <= s for t in minimal)} == excluded,
          "failed reconstruction")
    check(all(len(t) >= 2 for t in minimal), "small exclusion")
    maps = minimal or {frozenset([max((1, *labels)) + 1])}
    failed = set()
    for t in maps:
        validate_map(t)
        for s in universe:
            hit = dependent(s, t)
            check(hit == (t <= s), f"rank disagreement for S={s}, T={t}")
            if hit:
                failed.add(s)
    check(failed == excluded, "wrong union of failures")
    return minimal, len(maps) * len(universe)


def exhaustive(labels, expected):
    required = {s for s in subsets(labels) if len(s) <= 1}
    optional = [s for s in subsets(labels) if len(s) > 1]
    count = ranks = 0
    for extra in subsets(optional):
        family = required | extra
        if not downward(family):
            continue
        _, tests = audit(labels, family)
        ranks += tests
        count += 1
    check(count == expected, f"wrong family count at n={len(labels)}")
    return f"n={len(labels)} families={count} subsets={count * 2**len(labels)} ranks={ranks}"


def reject(reason, function, *args):
    try:
        function(*args)
    except ValueError as error:
        check(str(error) == reason, f"wrong rejection for {reason}")
        return f"rejected: {reason}"
    raise ValueError(f"accepted: {reason}")


def transcript():
    labels = (-2, 1, -1, 3)
    for n, expected in enumerate((1, 1, 2, 9, 114)):
        yield exhaustive(labels[:n], expected)

    triple = (1, 2, 3)
    full = set(subsets(triple))
    minimal, tests = audit(triple, full - {frozenset(triple)})
    check(minimal == {frozenset(triple)}, "wrong triple")
    yield f"triple: all pairs eligible, triple excluded, ranks={tests}"

    five = (-2, -1, 1, 2, 3)
    forbidden = {frozenset(t) for t in ((-2, 1), (-2, -1, 2), (-1, 1, 3))}
    family = {s for s in subsets(five) if not any(t <= s for t in forbidden)}
    minimal, tests = audit(five, family)
    check(minimal == forbidden, "lost overlapping exclusions")
    yield f"overlap: n=5 allowed={len(family)} excluded={32-len(family)} ranks={tests}"

    yield reject("missing singleton", validate, (1,), {frozenset()})
    # Bypass the singleton guard to exercise the map check independently.
    yield reject("affine exclusion", validate_map, frozenset([1]))
    yield reject("not downward closed", validate, triple, full - {frozenset([1, 2])})
    yield reject("duplicate exponent", validate, (1, 1, 2, 3), full)
    yield reject("zero exponent", validate, (0, *triple), full)
    yield reject("missing empty set", validate, triple, full - {frozenset()})


def main(args):
    if args and (len(args) != 2 or args[0] != "--check"):
        raise SystemExit("usage: verify.py [--check expected.txt]")
    data = ("\n".join(transcript()) + "\n").encode("ascii")
    if args and Path(args[1]).read_bytes() != data:
        raise SystemExit("transcript mismatch")
    sys.stdout.buffer.write(data)


if __name__ == "__main__":
    main(sys.argv[1:])
