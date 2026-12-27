"""Exact finite checks for Phase 93 Images. Coefficients are low degree first."""

import itertools
import json
import sys
from fractions import Fraction


def require(condition, message):
    if not condition:
        raise ValueError(message)


def trim(p):
    p = list(p)
    while len(p) > 1 and not p[-1]:
        p.pop()
    return tuple(p)


def poly(p):
    require(type(p) in (list, tuple) and p and all(type(c) is int for c in p),
            "expected nonempty integer coefficient vector")
    require(trim(p) == tuple(p), "trailing zero coefficient")
    return tuple(p)


ZERO, ONE, T = (0,), (1,), (0, 1)


def rat(pair):
    require(type(pair) in (tuple, list) and len(pair) == 2, "bad fraction")
    p, q = map(poly, pair)
    require(q != ZERO, "zero denominator")
    return p, q


def add(p, q, scale=1):
    return trim(a + scale*b for a, b in itertools.zip_longest(p, q, fillvalue=0))


def mul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i+j] += a*b
    return trim(out)


def deriv(p):
    return trim(i*p[i] for i in range(1, len(p))) if len(p) > 1 else ZERO


def derivatives(r):
    """R' = a/q^2 and R'' = b/q^3, even before cancellation."""
    p, q = rat(r)
    a = add(mul(deriv(p), q), mul(p, deriv(q)), -1)
    b = add(mul(deriv(a), q), mul(a, deriv(q)), -2)
    return a, b, q


def curvature(f, r):
    """Numerator after multiplying (R'' f' - R' f'') by q_R^3 q_f^3."""
    a, b, q = derivatives(r)
    u, v, d = derivatives(f)
    return add(mul(mul(b, u), d), mul(mul(a, v), q), -1)


def rank(columns):
    """Exact row elimination on the transposed coefficient matrix."""
    basis = {}
    for column in columns:
        row = [Fraction(x) for x in column]
        while any(row):
            i = next(j for j, entry in enumerate(row) if entry)
            value = row[i]
            if i not in basis:
                basis[i] = [x / value for x in row]
                break
            row = [x - value*y for x, y in
                   itertools.zip_longest(row, basis[i], fillvalue=Fraction(0))]
    return len(basis)


def cleared(functions):
    pairs = [rat(r) for r in functions]
    columns = []
    for i, (p, _) in enumerate(pairs):
        for j, (_, q) in enumerate(pairs):
            if i != j:
                p = mul(p, q)
        columns.append(p)
    return columns


def bad_rank(f, images):
    require(images, "empty tuple")
    require(rank(cleared([(ONE, ONE), (T, ONE), f])) == 3, "affine target")
    cols = cleared([(ONE, ONE), f, *images])
    return len(cols) - rank(cols)


def exceptional(f, r):
    result = curvature(f, r) == ZERO
    require(result == (bad_rank(f, [r]) == 1), "identity/rank disagreement")
    return result


def power(k):
    return (0,)*k + ONE, ONE


SQ, REC = power(2), (ONE, T)
SHIFT, CUBIC = ((0, 1, 1), ONE), ((0, -3, 0, 1), ONE)
TARGETS = (SQ, REC, SHIFT, CUBIC, power(3), power(7), ((1, 1), (2, -1)))


def algebra():
    # All p of degree <= 3 and q of degree <= 2 over {-1,0,1}, q nonzero.
    ps = sorted({trim(v) for v in itertools.product((-1, 0, 1), repeat=4)})
    qs = sorted({trim(v) for v in itertools.product((-1, 0, 1), repeat=3)} - {ZERO})
    require((len(ps), len(qs)) == (81, 26), "grid size")
    counts = []
    for f in TARGETS:
        hits = 0
        for r in itertools.product(ps, qs):
            verdict = exceptional(f, r)
            hits += verdict
            if f in (SQ, REC):
                # t R'' - R' for roots, t R'' + 2 R' for reciprocals.
                a, b, q = derivatives(r)
                special = add(mul(T, b), mul(a, q), -1 if f == SQ else 2)
                require(verdict == (special == ZERO), "special curvature mismatch")
        p, q = f
        require(exceptional(f, (add(mul((3,), q), p, -2), mul((5,), q))),
                "rational affine transform")
        require(not exceptional(f, (mul(p, p), mul(q, q))), "square of target")
        counts.append(hits)
    return counts


def tuples():
    cases = [
        (SQ, [power(1), *(power(k) for k in range(3, 13))], 0),
        (SQ, [power(1), SHIFT], 1),
        (SHIFT, [power(1), SQ], 1),
        (REC, [power(1), SQ, (ONE, (1, 1))], 0),
        (REC, [power(1), power(1), REC, (ONE, ONE)], 3),
        (CUBIC, [power(1), power(3)], 1),
        (SQ, [(ONE, (1, 1)), ((1, 1, 1, 1), (1, 1))], 1),
        (SQ, [(ONE, (1, 1)), ((1, 0, 1, 1), (1, 1))], 1),
    ]
    for f, images, expected in cases:
        require(bad_rank(f, images) == expected, "wrong character rank")
    both = ((0, 0, 1, 1), ONE)
    for f in (SQ, power(3)):
        require(not exceptional(f, both), "union confused with span")
    return [row[2] for row in cases]


def digits(x, n):
    x %= 1
    result = []
    for _ in range(n):
        digit, x = divmod(3*x, 1)
        result.append(digit)
    return tuple(result)


def ternary():
    n = 10
    total = 0
    for bits in itertools.product((0, 1), repeat=n):
        # Append an infinite 02 tail of value 1/4 to avoid all ternary endpoints.
        code = sum(2*d*3**(n-i-1) for i, d in enumerate(bits))
        y = (code + Fraction(1, 4)) / 3**n
        require(digits(1+y, n) == tuple(2*d for d in bits), "Cantor digits")
        half = digits(y/2, n)
        require(half == bits and 2 not in half, "halved digits")
        total += half.count(1)
        for c, a in [(Fraction(-5, 7), Fraction(2, 3)), (Fraction(1, 2), 0)]:
            z = a + c*y
            require((z-a)/c == y, "affine inverse")
    require(total == n*2**(n-1), "ones count")
    require(digits(Fraction(2, 3), 4) == (2, 0, 0, 0), "endpoint convention")
    require(digits(Fraction(-1, 2), 4) == (1, 1, 1, 1), "negative convention")
    return total


def reject_number(_):
    raise ValueError("noninteger number")


def check_claim(data):
    # A JSON array [f, R, expected_exceptional], each function [p, q].
    case = json.loads(data, parse_float=reject_number, parse_constant=reject_number)
    require(type(case) is list and len(case) == 3 and type(case[2]) is bool,
            "bad claim")
    f, r, expected = case
    require(exceptional(f, r) == expected, "false claim")


def corruptions():
    check_claim(json.dumps([SQ, SQ, True]))
    check_claim(json.dumps([REC, SQ, False]))
    invalid = [json.dumps(case) for case in [
        [SQ, SQ, False], [REC, SQ, True], [SQ, (ONE, ZERO), False],
        [power(1), SQ, False], [SQ, ((), ONE), True], [SQ, ((True,), ONE), True],
        [SQ, ((1, 0), ONE), True], [SQ, SQ, 1], [SQ, SQ, True, None],
    ]] + ["[", "[1.2]", "[NaN]"]
    for data in invalid:
        try:
            check_claim(data)
        except ValueError:
            continue
        raise ValueError("accepted corruption")
    return len(invalid)


def main():
    if sys.argv[1:] == ["--check"]:
        check_claim(sys.stdin.buffer.read())
        return ["claim accepted"]
    require(len(sys.argv) == 1, "usage: verify.py [--check]")
    counts = algebra()
    return [
        "Images | exact finite controls",
        f"7 targets x 81 numerators x 26 denominators | exceptional {counts}",
        f"bad character ranks {tuples()}",
        f"1024 prefixes x 10 | ones after halving {ternary()} | twos 0",
        f"corruptions rejected {corruptions()}",
    ]


if __name__ == "__main__":
    try:
        lines = main()
    except ValueError as error:
        sys.stderr.buffer.write(("rejected: " + str(error) + "\n").encode("utf-8"))
        sys.exit(1)
    sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("ascii"))
