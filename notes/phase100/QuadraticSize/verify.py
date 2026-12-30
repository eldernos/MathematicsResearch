"""Finite, independent orbit checks. All interval endpoints are rational."""

import ast
import sys
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
from typing import NamedTuple


class Invalid(Exception):
    pass


def require(test, reason):
    if not test:
        raise Invalid(reason)


def audit(source):
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Constant):
            require(type(node.value) in (int, str, bool, type(None)), "literal")
        if isinstance(node, ast.Name):
            require(node.id not in {"float", "complex", "eval", "exec"}, "conversion")
        if isinstance(node, ast.Attribute):
            require(node.attr not in {"float", "complex", "from_float"}, "conversion")
        require(not isinstance(node, (ast.Div, ast.Assert)), "division or assert")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            require(not isinstance(node.right, ast.UnaryOp), "negative exponent")


class Root(NamedTuple):
    d: int
    a: int = 0
    c: int = 1
    e: int = 1

    def floor(self, multiplier):
        """Floor of multiplier * (a+c sqrt(d))/e, including the negative root."""
        h = multiplier * self.c
        square = h * h * self.d
        j = isqrt(square)
        require(j * j < square < (j + 1) ** 2, "non-integral radical")
        return (multiplier * self.a + (j if h > 0 else -j - 1)) // self.e


TWO = Root(2)
PHI = Root(5, 1, 1, 2)
SCALE = 10 ** 12
P = F(3, 4)


def cell(x, multiplier, scale):
    # Recompute each scaled floor independently, then reduce modulo the grid.
    return x.floor(multiplier * scale) % scale


def orbit(x, b, n):
    require(b >= 2 and n >= 2, "orbit parameters")
    return [cell(x, b ** i, SCALE) for i in range(n)]


def bounds(rows):
    # Sorting preserves componentwise lower and upper bounds, even with ties.
    n = len(rows)
    order = sorted(rows)
    require(0 <= order[0] <= order[-1] < SCALE, "grid")
    plus = max((i + 1) * SCALE - n * y for i, y in enumerate(order))
    minus = max(n * y - i * SCALE for i, y in enumerate(order))
    den = n * SCALE
    extreme = F(plus + minus - n, den), F(plus + minus + n, den)
    star = F(max(plus - n, minus), den), F(max(plus, minus + n), den)
    return extreme, star


def ppm(interval):
    lo, hi = interval
    return f"{lo * 1000000 // 1}..{-(-hi * 1000000 // 1)}"


def report(label, x, n, b, params, worked=False):
    rows = orbit(x, b, n)
    extreme, star = bounds(rows)
    print(f"{label} N={n} {params} bits={b.bit_length()} E={ppm(extreme)} S={ppm(star)}")
    if worked:
        print(f"  b={b} cells=" + ",".join(map(str, rows)))
    return rows, extreme, star


def near(y, den, side=0):
    return ((side >= 0 and (y + 1) * den <= SCALE) or
            (side <= 0 and (SCALE - y) * den <= SCALE))


def check_hits(rows, extra=False, side=0):
    n = len(rows)
    for i in range(n):
        if i % 4:
            require(near(rows[i], 32 * n, side), f"ordinary hit {i}")
    if extra:
        require(near(rows[4], 16 * n, side), "time four")


def multiply(d, left, right):
    a, c = left
    b, f = right
    return a * b + d * c * f, a * f + b * c


def power(d, z, n):
    result = (1, 0)
    while n:
        if n % 2:
            result = multiply(d, result, z)
        z = multiply(d, z, z)
        n //= 2
    return result


def trace(d, u, k, weight=(1, 0)):
    return 2 * multiply(d, weight, power(d, u, k))[0]


def first(test):
    # Stop with an error if a monotone predicate misses the finite index cap.
    lo, hi = 0, 1
    while not test(hi):
        lo, hi = hi, 2 * hi
        require(hi <= 65536, "index cap")
    while hi - lo > 1:
        mid = (hi + lo) // 2
        if test(mid):
            hi = mid
        else:
            lo = mid
    require(test(hi) and (hi == 1 or not test(hi - 1)), "index minimality")
    return hi


def height(b, exponent):
    require(2 <= b <= 1 << exponent, "height")


def strict(x, A, n, worked=False):
    d = x.d
    u, K = {2: ((3, 2), 24), 5: ((9, 4), 60)}[d]
    gap = Root(d, 0, 2 * abs(x.c), x.e)
    require((2 * A * x.a) % x.e == (2 * d * A * x.c) % x.e == 0, "trace data")

    def index(w):
        limit = gap.floor(8 * n * w) + 2
        return first(lambda j: trace(d, u, j) >= limit)

    m = (index(A * A) + 1) // 2
    a, c = power(d, u, m)
    H = 2 * A * (a + d * c)
    k = index(H ** (n - 1))
    b = A * (a * trace(d, u, k) +
             c * sum(trace(d, u, k * j) for j in range(3, 2 * d + 2, 2)))
    if x in (TWO, PHI):
        height(b, K * n * (n.bit_length() + 1))
    rows, _, star = report(f"D0 d={d} sign={x.c} A={A}", x, n, b, f"m={m} k={k}", worked)
    for i in {2, *range(1, n, 2)}:
        require(near(rows[i], 4 * n, x.c), "D0 side")
    require(star[0] > F(4 * (n // 2 + 1) - 1, 4 * n) > F(1, 2), "D0 margin")
    return b.bit_length()


def odd_index(x, n, q):
    # Compare u^k with 32 N |x-x'| (4q)^N by a signed quadratic floor.
    def passes(j):
        k = 2 * j - 1
        a, c = power(x.d, (1, 1), k)
        e = x.e ** k
        t = 64 * n * (4 * q) ** n * (e // x.e)
        return a + (Root(x.d).floor(c - t) if c != t else 0) >= 0

    return 2 * first(passes) - 1


def mixed_base(x, q, k, m):
    def unit_trace(i):
        top = trace(x.d, (1, 1), i)
        den = x.e ** i
        require(top % den == 0, "unit integrality")
        return top // den

    return q * (unit_trace(k) + unit_trace(k * m))


def direct(x, n, worked=False):
    k = odd_index(x, n, 1)
    b = mixed_base(x, 1, k, n + n % 2)
    height(b, (13 if x == TWO else 12) * n * n)
    rows, extreme, _ = report(f"mixed d={x.d}", x, n, b, f"k={k}", worked)
    check_hits(rows)
    require(extreme[0] > P - F(13, 16 * n), "mixed margin")
    return b.bit_length()


def steer(x, coeff, n, circular=False, degree=4):
    width = (32 if degree == 4 else 16) * n
    for q in range(1, 200001):
        pos = cell(x, coeff * q ** degree, width)
        if pos == 0 or (circular and pos == width - 1):
            return q
    raise Invalid("finite steering cap")


def square_steered(x, A, n):
    u = (3, 2) if x.d == 2 else (2, 1)
    q = steer(x, 2 * x.c * A * A, n, degree=2)
    bound = 1 + 128 * n * x.d * (2 * A * q) ** n
    k = first(lambda j: trace(x.d, u, j) > bound)
    b = A * q * trace(x.d, u, k)
    rows, _, star = report(f"D2 d={x.d} sign={x.c} A={A}", x, n, b, f"q={q} k={k}")
    for i in {2, *range(1, n, 2)}:
        require(near(rows[i], 8 * n, x.c), "D2 side")
    require(star[0] > F(8 * (n // 2 + 1) - 1, 8 * n), "D2 margin")


def steered(x, n):
    q = steer(x, -12, n, True)
    k = 5 + 2 * ((1024 * n).bit_length() + n * (2 + q.bit_length()))
    b = mixed_base(x, q, k, n + n % 2)
    rows, extreme, star = report(f"quartic d={x.d}", x, n, b, f"q={q} k={k}")
    check_hits(rows, True)
    require(extreme[0] > P + F(1, 8 * n), "quartic margin")
    if n == 8:
        require(star[1] < F(1, 2), "star separation")
    if n in (5, 9):
        count = sum(1 for i in range(n) if i % 4)
        require(count == 3 * n // 4 and 4 * count <= 3 * n, "hit count")
        # A counterfactual point cloud keeps every other observation fixed.
        changed = rows.copy()
        changed[4] = SCALE // 2
        upper = bounds(changed)[0][1]
        require(upper < P, "time-four counterfactual")
        print(f"  ordinary={count}/{n} time4={rows[4]} moved-to-half E={ppm(bounds(changed)[0])}")
    return b.bit_length()


def opposite(n, den):
    x, u = Root(34), (35, 6)
    a = 3 if den == 5 else 5
    require(a * a - 34 == -den * den, "opposite norms")
    q = steer(x, -12 * den ** 4, n)
    require(q == (68 if den == 5 else 91), "denominator steering")
    if den == 5:
        k = first(lambda j: trace(34, u, j) > 64 * n * 12 * (22 * q) ** n)
        m = n
    else:
        k = (32 * n * 12 * (18 * q) ** n).bit_length()
        m = n + n % 2
    b = q * (trace(34, u, k, (a, 1)) + den * trace(34, u, k * m))
    rows, extreme, star = report(f"sqrt34 denominator={den}", x, n, b, f"q={q} k={k}")
    check_hits(rows, True)
    require(extreme[0] > P + F(1, 8 * n), "opposite margin")
    if n == 8:
        require(star[1] < F(1, 2), "opposite split")


def search_free():
    n, u, a = 5, (35, 6), (5, 1)
    r = (32 * n * 12 * 81 * 12 * 20 ** 4).bit_length()
    # Evaluate 3(1 + Y - Y²) + (5 + sqrt(34))Y⁵ by Horner's rule.
    y = power(34, u, r)
    p = a
    for constant in (0, 0, -3, 3, 3):
        l, h = multiply(34, p, y)
        p = l + constant, h
    norm = p[0] ** 2 - 34 * p[1] ** 2
    require(norm > 0 and cell(Root(34), -972 * norm ** 2, 32 * n)
            in (0, 32 * n - 1), "inner norm steering")
    k = 5 * r * n + (32 * n * 12 * (18 * 20) ** n).bit_length()
    b = trace(34, u, k, multiply(34, a, p)) + trace(34, u, k * n, multiply(34, (3, 0), p))
    rows, extreme, _ = report("sqrt34 inner", Root(34), n, b, f"r={r} k={k}")
    check_hits(rows, True)
    require(b.bit_length() == 32734 and extreme[0] > P + F(1, 8 * n), "inner margin")


def three(q, k):
    n, u = 5, (2, 1)
    b = q * (trace(3, u, k) + trace(3, u, k * (n + 1), (1, 1)) +
             trace(3, u, k * (2 * n + 1), u))
    return report("sqrt3", Root(3), n, b, f"q={q} k={k}")


def expect(reason, test):
    try:
        test()
    except Invalid as exc:
        require(str(exc) == reason, f"wrong rejection: {exc}")
        return
    raise Invalid(f"accepted corruption: {reason}")


def controls():
    # Reverse the steering sign and recompute the first admissible q.
    q = steer(Root(3), 12, 5)
    wrong = steer(Root(3), -12, 5)
    require((q, wrong) == (47, 75), "sign fixtures")
    good, _, star = three(q, 33)
    check_hits(good, True, 1)
    require(star[0] > P + F(3, 80), "one-sided margin")
    bad, _, _ = three(wrong, 33)
    check_hits(bad, True)
    require(near(bad[4], 80, -1), "wrong terminal side")
    expect("time four", lambda: check_hits(bad, True, 1))
    _, _, small = three(q, 10)
    require(small[1] < P, "post-q size guard")

    # Freeze the index for q=1 before steering. The new multiplier spoils time 3.
    q = steer(TWO, -12, 5, True)
    early, final = odd_index(TWO, 5, 1), odd_index(TWO, 5, q)
    require(early < final, "order of choice")
    bad, extreme, _ = report("pre-q index", TWO, 5, mixed_base(TWO, q, early, 6),
                             f"q={q} k={early}")
    expect("ordinary hit 3", lambda: check_hits(bad, True))
    require(extreme[1] < P, "premature k")
    good, extreme, _ = report("post-q index", TWO, 5, mixed_base(TWO, q, final, 6),
                              f"q={q} k={final}")
    check_hits(good, True)
    require(extreme[0] > P + F(1, 40), "reselected k")

    # Walk the signed frequencies without the separate-balance assumption.
    counts = {0: 1}
    for _ in range(7):
        result = {}
        for i, count in counts.items():
            for j in (1, -1, 6, -6):
                result[i + j] = result.get(i + j, 0) + (-count if j == -1 else count)
        counts = result
    require(counts[0] == 14, "alias coefficient")
    check_hits(orbit(TWO, mixed_base(TWO, 1, 23, 8), 8))
    bad = orbit(TWO, mixed_base(TWO, 1, 23, 6), 8)
    expect("ordinary hit 7", lambda: check_hits(bad))
    print(f"alias m=6 N=8 k=23 central7={counts[0]} time7={bad[7]} rejected")


def capped(x):
    n = 100
    def unit(j):
        if x == TWO:
            return trace(2, (3, 2), j)
        return trace(5, (1, 1), 2 * j) // (1 << (2 * j))

    k = first(lambda j: unit(j) > 1 << n) - 1
    b = unit(k)
    height(b, n)
    _, extreme, star = report(f"capped d={x.d}", x, n, b, f"k={k}")
    require(star[0] > F(7, 16) and extreme[1] < F(1, 2), "capped margins")
    # Direct evaluation at the 9905-bit floor approximation, modulo its denominator.
    den = 1 << 9905
    approx = x.floor(den)
    cloud = [((pow(b, i, den) * approx) % den) * SCALE // den for i in range(n)]
    surrogate = bounds(cloud)[0]
    require(surrogate[0] > F(3, 8), "surrogate threshold")
    print(f"  b={b} surrogate E={ppm(surrogate)}")


def self_test():
    expect("literal", lambda: audit("x = 0.5"))
    expect("conversion", lambda: audit("float(1)"))
    expect("division or assert", lambda: audit("x = 1 / 2"))
    expect("division or assert", lambda: audit("assert False"))
    expect("height", lambda: height(257, 8))
    expect("non-integral radical", lambda: Root(4).floor(1))
    expect("grid", lambda: bounds([0, SCALE]))
    rows = orbit(TWO, mixed_base(TWO, 46, 111, 6), 5)
    check_hits(rows, True)
    rows[4] = SCALE // 2
    expect("time four", lambda: check_hits(rows, True))
    print("self-test: 8 corruptions rejected for the specified reasons")


def main():
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    require(sys.argv[1:] in ([], ["--self-test"]), "arguments")
    audit(Path(__file__).read_text(encoding="utf-8"))
    if sys.argv[1:]:
        self_test()
        return
    print("Exact orbit cells (j/10^12,(j+1)/10^12), E=extreme S=star in ppm")
    for x in (TWO, PHI):
        strict(x, 1, 3)
        direct(x, 2)
        for n in (5, 8, 9, 16, 24):
            a = strict(x, 1, n, n == 5)
            b = direct(x, n, n == 5)
            c = steered(x, n)
            print(f"  lengths D0/direct/steered={a}/{b}/{c}")
        capped(x)
    for x, A in ((Root(2, 0, -1), 1), (Root(2, 0, 1, 2), 2), (Root(5, 1, 1, 4), 2)):
        strict(x, A, 7)
    square_steered(TWO, 1, 5)
    square_steered(Root(3, 0, -1, 2), 2, 9)
    for den in (5, 3):
        for n in (5, 8, 9):
            opposite(n, den)
    search_free()
    controls()


if __name__ == "__main__":
    main()
