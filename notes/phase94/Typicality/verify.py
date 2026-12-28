"""Finite exact checks for Phase 94 B. Run with --check expected.txt or no arguments."""

import ast
import sys
from fractions import Fraction as F
from itertools import product
from math import ceil, comb, isqrt
from pathlib import Path


class Rejected(ValueError):
    """A certificate or an arithmetic check failed."""


def require(ok, reason):
    if not ok:
        raise Rejected(reason)


def rejects(check, *args):
    try:
        check(*args)
    except Rejected:
        return 1
    raise Rejected("accepted a corrupted input")


def audit(source):
    for node in ast.walk(ast.parse(source)):
        require(not isinstance(node, (ast.Assert, ast.Div)), "unsafe statement or division")
        if isinstance(node, ast.Constant):
            require(type(node.value) in (int, str, bool, type(None)), "inexact literal")
        if isinstance(node, ast.Name):
            require(node.id not in ("float", "complex", "eval", "exec"), "unsafe name")


# Polynomials in increasing degree order, without trailing zeros.
def trim(values):
    result = list(values)
    while result and result[-1] == 0:
        result.pop()
    return tuple(result)


def plus(*polys):
    return trim(sum(p[i] for p in polys if i < len(p)) for i in range(max(map(len, polys))))


def times(*polys):
    result = (1,)
    for p in polys:
        out = [0] * (len(result) + len(p))
        for i, u in enumerate(result):
            for j, v in enumerate(p):
                out[i + j] += u * v
        result = trim(out)
    return result


def derivative(p):
    return trim(i * p[i] for i in range(1, len(p)))


def power(m):
    return (0,) * max(0, m) + (1,), (0,) * max(0, -m) + (1,)


def dy(pair, fp):
    p, q = pair
    require(q and fp, "zero denominator")
    top = plus(times(derivative(p), q), times((-1,), p, derivative(q)))
    return top, times(q, q, fp)


def same(left, right):
    p, q = left
    u, v = right
    require(q and v and times(p, v) == times(u, q), "rational identity")


def algebra():
    count = 0
    zero = 0
    for b in (0, 1):
        # f=t^2-bt, f(X)=a+y. Differentiate twice via d/dy = (1/f')d/dt.
        f = (0, -b, 1)
        fp = derivative(f)
        cube = times(fp, fp, fp)

        def curvature(pair, target, exceptional):
            value = dy(dy(pair, fp), fp)
            same(value, target)
            require((not value[0]) == exceptional, "wrong exception space")

        for m in range(-5, 6):
            if m == 0:
                continue
            p, q = power(m - 2)
            linear = (-(m - 1) * b, 2 * (m - 2))
            reduced = times((m,), p, linear), times(q, cube)
            exceptional = b == 0 and m == 2
            curvature(power(m), reduced, exceptional)
            count += 1
            zero += int(exceptional)
        # Reciprocal of t-c, including a pole at the left endpoint for c=1.
        for c in (1, 3):
            den = (-c, 1)
            curvature(((1,), den), ((-2 * (b + c), 6), times(den, den, den, cube)), False)
        den = plus((1,), f)
        curvature(((1,), den), ((2,), times(den, den, den)), False)
        for d, c in ((0, 0), (5, 0), (0, 1), (7, -3)):
            curvature((plus((d,), times((c,), f)), (5,)), ((), (1,)), True)
            zero += 1
        # Two localized non-exceptions with curvature zero or a pole at y=1/3.
        den = plus((-3 * (1 - b) - 1,), times((3,), f))
        curvature((times(den, den, den), (27,)), (times((2,), den), (1,)), False)
        curvature(((3,), den), ((54,), times(den, den, den)), False)
    require((count, zero) == (20, 9), "control counts")
    return count, zero


def hull(word):
    num = 0
    for digit in word:
        require(digit in (0, 2), "non-Cantor digit")
        num = 3 * num + digit
    scale = 3 ** len(word)
    return F(num, scale), F(num + 1, scale)


def local(word, claimed):
    lo, hi = hull(word)
    gap = lo - F(1, 3)
    require(gap > 0, "pole or flat endpoint")
    # For (y-1/3)^3 the derivatives are 3(y-1/3)^2 and 6(y-1/3).
    # For 1/(y-1/3) the magnitudes are (y-1/3)^-2 and 2(y-1/3)^-3.
    far = hi - F(1, 3)
    require(min(3 * gap**2, far**-2) > 0, "first derivative")
    scale = (hi - lo) ** 2
    bounds = (6 * gap * scale, 6 * far * scale, 2 * far**-3 * scale, 2 * gap**-3 * scale)
    require(bounds == claimed, "rescaled curvature bounds")
    c, cap = bounds[:2]
    return 2 * (130 * (2 + ceil(c**-1)) * (2 + ceil(27 * cap)) + 108 * cap)


def directions(kappa):
    # t=(1+sqrt(1+4y))/2. For S=h*t+k*t^3, S'=h+3kt^2,
    # S''f'-S'f''=-2h+6ky. All four interval endpoints below are rational.
    lo, hi = hull((2, 2))
    left, right = F(3, 2), F(5, 3)
    require(left**2 - left < lo < hi < right**2 - right, "inverse enclosure")
    count = 0
    for h, k in product(range(-2, 3), repeat=2):
        if (h, k) == (0, 0):
            continue
        slopes = [h + 3 * k * t**2 for t in (left, right)]
        curves = [-2 * h + 6 * k * y for y in (lo, hi)]
        for vals, cost in ((slopes, 1 + 3 * right**2), (curves, 2 + 6 * hi)):
            require(vals[0] * vals[1] > 0, "uncertified sign")
            require(2 * kappa * cost < min(map(abs, vals)), "direction margin")
        count += 1
    return count


def omitted(value, n):
    for _ in range(n):
        value = 3 * (value % 1)
        require(value // 1 != 1, "middle digit")


def joint(n):
    # Y=1/4=.020202... . For the second inverse, X=(1+sqrt(2))/2.
    # Compare {3^i X} and {3^i (X+Y)} using the same radical.
    y = F(1, 4)
    for integer in (0, 1):
        omitted(integer + y, n)
    for word in product((0, 2), repeat=7):
        lo, hi = hull(word)
        omitted(lo + (hi - lo) * y, 14)
    for i in range(n):
        b = 3**i
        # Floor of (a + sqrt(r))/4 is (a + isqrt(r)) // 4.
        root = isqrt(8 * b * b)
        first = (2 * b + root) // 4
        second = (3 * b + root) // 4
        delta = b * y + first - second
        require(-1 < delta < 1 and delta % 1 == (b * y) % 1, "joint difference")
        require(delta % 1 in (F(1, 4), F(3, 4)), "missing middle third")
        # Decide the two box inequalities by squaring with an explicit sign check.
        def below(offset, endpoint):
            threshold = 4 * endpoint - offset
            return threshold > 0 and 8 * b * b < threshold**2

        u, v = 2 * b - 4 * first, 3 * b - 4 * second
        require(not below(u, 0) and below(u, 1), "first floor")
        require(not below(v, 0) and below(v, 1), "second floor")
        hit = below(u, F(1, 6)) and not below(v, F(1, 2)) and below(v, F(2, 3))
        require(not hit, "forbidden joint box")
    # Half-open box implies difference strictly between 1/3 and 2/3.
    require(F(1, 2) - F(1, 6) == F(1, 3) and F(1, 6) ** 2 == F(1, 36), "box")
    require((3 * y * F(1, 2)) // 1 == 0 and (9 * y * F(1, 2)) // 1 == 1,
            "affine image can have digit 1")

def near_count(limit):
    # Exact signed rows on positions 2..5 at K_+=1, H=8.
    bases = range(8, 16)
    rows = [row for row in product((-1, 0, 1), repeat=4) if any(row)]
    freqs = {}
    for b in bases:
        freqs[b] = []
        for row in rows:
            freq = sum(d * b**i for i, d in enumerate(row, 2))
            j = max(i for i, d in enumerate(row, 2) if d)
            require(freq != 0 and freq % (b**2) == 0, "row divisibility")
            freqs[b].append((freq, row[j - 2] * b**j))
    near = set()
    off_diagonal = set()
    cases = 0
    for b, c in product(bases, repeat=2):
        for (l, p), (r, q) in product(freqs[b], freqs[c]):
            if abs(l + r) < 8:
                near.add((b, c))
                if b < c:
                    off_diagonal.add((b, c, l + r))
                cases += 1
                require(p * q < 0, "equal leading signs")
                require(8 * abs(p + q) <= 3 * (abs(p) + abs(q)), "log window input")
    require(all((b, b) in near for b in bases), "diagonal")
    require(off_diagonal == {(8, 13, -6), (8, 13, 6)}, "near cancellation")
    require(len(near) == limit, "near-pair count")
    return len(near), cases


def shell_and_tail(start, alpha):
    # Synthetic (4) and (5) with J=C_0=1, K_+=1, A=3, a=2, R=4.
    require(start >= 2 and 0 < alpha < 1, "non-geometric tail")
    A, Q = 3, 1 + 16 * 3
    t, beta = F(2, 4), F(1, 8)
    growth = (1 + F(1, start)) ** 2
    require(growth * t < 1 and growth * beta < 1, "tail ratio")
    near = 8 * Q * start**2 * t**start
    remainder = 4 * A * Q * start**2 * beta**start
    far = 4 * A * F(1, 2**start)
    tail = ((1 + A) * alpha**start * (1 - alpha)**-1
            + near * (1 - growth * t)**-1
            + remainder * (1 - growth * beta)**-1
            + 2 * far + F(1, start - 1))
    return near + remainder + far, tail


def check_budget(shell, tail):
    # Reconstruct the charges before simplifying (4), at N=L=3, alpha=1/2.
    # Here Q*N^2 > H. These are arithmetic inputs only, not an onset.
    H, mu, error = 4**3, F(1, 2**3), F(3, 8**3)
    scale = F(4, H**2) * mu**-2
    pairs = H * 49 * 3**2
    require(shell == scale * (pairs * (2 * mu + error) + H**2 * error),
            "ordered-pair budget")
    # Successive ratios at 3 are 8/9 and 2/9. The other tails are 1, 3, 1/2.
    require(tail == 1 + scale * pairs * (2 * mu * 9 + error * F(9, 7)) + 3 + F(1, 2),
            "five-term tail")


def budgets(alpha):
    # One Bernoulli tilt and a rational upper shell example, separate finite controls.
    p, d, gamma = F(1, 2), F(1, 4), F(1, 64)
    require((1 + 2 * (p + gamma)) ** 4 < 3**3 * F(9, 10) ** 4, "tilt mean")
    require((F(33, 32) ** 8) * F(9, 10) ** 7 < 1, "prefix loss")
    require(d + F(1, 8) + F(2, 32) < F(1, 2), "grid loss")
    theta = F(1, 128)
    require(2 * F(2 * 512 + 1, 512**2) > theta, "interpolation control")
    require(2 * F(2 * 513 + 1, 513**2) < theta, "interpolation threshold")
    m = 64
    mass = F(sum(comb(m, j) * 3 ** (m - j) for j in range(48, m + 1)), 4**m)
    require(mass >= F(1, 2**m), "binomial mass")
    require(F(5, 8) * F(16, 15) < F(3, 4) - F(1, 16), "passage margin")
    require(2**m * F(1, 2**64) ** 4 < F(1, 4**m) <= mass * F(1, 2), "leakage")

    groups = 0
    for i in range(1, 5):
        last = 0
        for j in range(1, 5):
            start = 2 ** (i + 7) * j**2
            _, tail = shell_and_tail(start, alpha)
            require(last < start and tail * 2 ** (i + 5) <= F(1, j**2), "column")
            require(F(1, 2 ** (i + 2)) * 2 ** (i + 5) * F(1, 2) > 2, "cutoff")
            last = start
            groups += 1
    require(F(1, 4) + 2 * F(1, 4) < 1, "total budget")
    # One strict child comparison, with an outward error on each integral.
    masses = (F(1, 2), F(1, 2))
    costs = (F(3, 4), F(0))
    require(sum(costs) < 1 and
            [u + F(1, 16) < F(3, 2) * w for u, w in zip(costs, masses)] == [False, True],
            "selection inequality")
    return groups


def transcript():
    audit(Path(__file__).read_text(encoding="utf-8"))
    powers, zeros = algebra()
    bounds = (F(2, 9), F(4, 9), F(3, 4), F(6))
    prefactor = local((2,), bounds)
    require(prefactor == 25576, "decay prefactor")
    dirs = directions(F(1, 32))
    require(dirs == 24, "directions")
    joint(96)
    pairs, cases = near_count(10)
    shell, tail = shell_and_tail(3, F(1, 2))
    check_budget(shell, tail)
    omitted_charge = F(4 * 3 * 49 * 3**2, 8**3)
    groups = budgets(F(1, 2))
    bad = sum((
        rejects(audit, "assert False"),
        rejects(audit, "x = 1.5"),
        rejects(audit, "x = 1 / 2"),
        rejects(same, ((1,), (1,)), ((2,), (1,))),
        rejects(dy, ((1,), ()), (1,)),
        rejects(local, (0,), bounds),
        rejects(local, (2,), (F(2),) + bounds[1:]),
        rejects(hull, (2, 1)),
        rejects(directions, F(1, 2)),
        rejects(omitted, F(1, 3), 1),
        rejects(near_count, 0),
        rejects(check_budget, shell - omitted_charge, tail),
        rejects(check_budget, shell, tail - omitted_charge * F(9, 7)),
        rejects(shell_and_tail, 2, F(1, 2)),
        rejects(budgets, F(1)),
    ))
    return (
        "Phase 94 B | exact finite controls\n"
        f"curvature: {powers} powers, 10 rational images, 8 affine controls, {zeros} zero\n"
        f"localization: word 2, c=2/9, upper=4/9, A={prefactor}; word 22, {dirs} directions\n"
        "ternary: 128 prefixes, 96 radical pairs, missed box area 1/36\n"
        f"shell: {pairs}/64 near base pairs, {cases} ordered near rows, three charges\n"
        f"selection: tilt, square interpolation, binomial tail, five-term tail, {groups} column budgets\n"
        f"corruption: {bad} rejected\n"
    ).encode("ascii")


def main(args):
    if args and (len(args) != 2 or args[0] != "--check"):
        raise SystemExit("usage: verify.py [--check EXPECTED]")
    data = transcript()
    if args and Path(args[1]).read_bytes() != data:
        raise Rejected("expected transcript mismatch")
    sys.stdout.buffer.write(data)


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except Rejected as exc:
        print("rejected:", exc, file=sys.stderr)
        sys.exit(1)
