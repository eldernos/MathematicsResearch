"""Exact valuation, truncation-band and denominator certificates for Phase 42."""

import ast
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
from sys import argv


def ipow(base, exponent):
    assert type(base) is int and type(exponent) is int and exponent >= 0
    return pow(base, exponent)


def power(value, exponent):
    return F(ipow(value.numerator, exponent), ipow(value.denominator, exponent))


@lru_cache(maxsize=None)
def factors(n):
    assert n > 0
    result = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            n //= p
            result[p] = result.get(p, 0) + 1
        p += 1
    if n > 1:
        result[n] = 1
    return result


def valuations(r):
    out = factors(r.numerator).copy()
    for p, exponent in factors(r.denominator).items():
        out[p] = out.get(p, 0) - exponent
    return out


def valuation_matrix(nodes, target):
    columns = [valuations(1 + x) for x in nodes]
    rhs = valuations(target)
    primes = sorted(set(rhs).union(*(set(col) for col in columns)))
    return [tuple(col.get(p, 0) for col in columns) + (rhs.get(p, 0),)
            for p in primes]


def affine_space(rows, width):
    """Gauss–Jordan over Q, returning a point, basis and free columns or None."""
    rows = [list(map(F, row)) for row in rows]
    pivots = []
    for col in range(width):
        rank = len(pivots)
        pivot = next((i for i in range(rank, len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        row = rows[rank]
        inverse = F(1, row[col])
        rows[rank] = row = [v * inverse for v in row]
        for i, other in enumerate(rows):
            if i != rank and other[col]:
                rows[i] = [v - other[col] * w for v, w in zip(other, row)]
        pivots.append(col)
    if any(row[-1] for row in rows[len(pivots):]):
        return None
    point = [F(0)] * width
    for row, col in zip(rows, pivots):
        point[col] = row[-1]
    free = tuple(i for i in range(width) if i not in pivots)
    basis = []
    for j in free:
        vector = [F(0)] * width
        vector[j] = F(1)
        for row, col in zip(rows, pivots):
            vector[col] = -row[j]
        basis.append(tuple(vector))
    return tuple(point), tuple(basis), free


def integer_points(space, height):
    """Intersect the rational affine space with the bounded integer lattice."""
    if space is None:
        return
    point, basis, _ = space
    for values in product(range(-height, height + 1), repeat=len(basis)):
        result = tuple(a + sum(c * vector[i] for c, vector in zip(values, basis))
                       for i, a in enumerate(point))
        if all(a.denominator == 1 and abs(a) <= height for a in result):
            yield tuple(a.numerator for a in result)


def canonical(rows):
    """Combine repeated (argument, cutoff) pairs in a rational prefix."""
    weights = {}
    for x, h, a in rows:
        assert 0 < abs(x) < 1 and h > 0
        weights[x, h] = weights.get((x, h), F(0)) + a
    return tuple((x, h, a) for (x, h), a in sorted(weights.items()) if a)


def ell(x, count):
    term, total = x, F(0)
    for j in range(1, count + 1):
        total += F(term, j)
        term *= -x
    return total


def tail(x, count):
    x = abs(x)
    return F(power(x, count + 1), (count + 1) * (1 - x))


def log_series(r, count):
    z = F(r - 1, r + 1)
    term = z
    lower = F(0)
    for j in range(count):
        lower += F(2 * term, 2 * j + 1)
        term *= z * z
    return lower, lower + F(2 * term, (2 * count + 1) * (1 - z * z))


def log_interval(r, count=32):
    """Enclose log(r), using binary range reduction before the atanh series."""
    assert r >= 1 and count > 0
    exponent = 0
    while r >= 2:
        r = F(r, 2)
        exponent += 1
    lo, hi = log_series(r, count)
    lo2, hi2 = log_series(2, count)
    return lo + exponent * lo2, hi + exponent * hi2


def floor(q):
    return q.numerator // q.denominator


def band_forms(nodes, schedule, epsilon):
    """Enumerate (left, right] and the exact linear form on each cell."""
    breaks = {epsilon}
    for h in schedule:
        breaks.update(F(h, j) for j in range(1, floor(F(h, epsilon)) + 1))
    edges = sorted(breaks)
    for left, right in zip(edges, edges[1:]):
        yield left, right, tuple(ell(x, floor(F(h, right))) for x, h in zip(nodes, schedule))


def dot(xs, ys):
    return sum(x * y for x, y in zip(xs, ys))


def dyadic(k, j):
    return F(j, 1 << k)


def dyadic_pool(top, bottom, depth, precision):
    """All reduced dyadic arguments admissible in either cutoff group."""
    result = []
    for h in (top, bottom):
        for k in range(1, depth // h + 1):
            denominator = 1 << k
            for j in range(1, denominator, 2):
                x = F(j, denominator)
                if power(x, h) * (1 << precision) > 1:
                    break
                result.extend(((-x, h), (x, h)))
    return result


def prune(pool):
    """A prime occurring in a single column forces its coefficient to zero."""
    while True:
        cols = [set(valuations(1 + x)) - {2} for x, _ in pool]
        counts = {}
        for col in cols:
            for p in col:
                counts[p] = counts.get(p, 0) + 1
        reduced = [row for row, col in zip(pool, cols) if all(counts[p] > 1 for p in col)]
        if reduced == pool:
            return pool
        pool = reduced


def cancelled_system(top, bottom, depth, precision):
    pool = prune(dyadic_pool(top, bottom, depth, precision))
    if not pool:
        return pool, None
    nodes, schedule = zip(*pool)
    rows = valuation_matrix(nodes, F(2))
    rows += [form + (F(0),) for _, _, form in band_forms(nodes, schedule, F(bottom))]
    return pool, affine_space(rows, len(pool))


def axis_points(space):
    point, basis, _ = space
    yield point
    for vector in basis:
        for parameter in sorted({-F(a, b) for a, b in zip(point, vector) if a and b}):
            yield tuple(a + parameter * b for a, b in zip(point, vector))


def coefficient_height(identity):
    return max(max(abs(a.numerator), a.denominator) for _, _, a in identity)


def discover():
    results = {}
    for top, bottom in ((2, 1), (3, 1), (23, 11), (24, 10), (24, 11)):
        precisions = range(10, 15) if top <= 3 else (120, 121, 124, 128, 132)
        for precision in precisions:
            cap = 8 * precision // 5
            budgets = sorted({h * k for h in (top, bottom) for k in range(1, cap // h + 1)
                              if 13 * precision <= 10 * h * k})
            for depth in budgets:
                pool, space = cancelled_system(top, bottom, depth, precision)
                if space is None:
                    continue
                for coefficients in axis_points(space):
                    identity = canonical((x, h, a) for (x, h), a in zip(pool, coefficients))
                    if len(identity) <= 24 and coefficient_height(identity) <= 100000:
                        results[identity] = max(precision, results.get(identity, 0))
    return results


def band_support(identity, target=F(2)):
    nodes, schedule, weights = zip(*identity)
    epsilon = F(min(schedule), 2)
    lower = log_interval(target)[0]
    while sum(abs(a) * tail(x, floor(F(h, epsilon))) for x, h, a in identity) >= lower:
        epsilon = F(epsilon, 2)
    surviving = [(F(0), epsilon)]
    for left, right, form in band_forms(nodes, schedule, epsilon):
        if dot(weights, form):
            if surviving[-1][1] == left:
                surviving[-1] = (surviving[-1][0], right)
            else:
                surviving.append((left, right))
    return tuple(surviving)


@lru_cache(maxsize=None)
def precision_node(x, h):
    if abs(x).numerator == 1 and (x.denominator & (x.denominator - 1)) == 0:
        return (F(h * (x.denominator.bit_length() - 1)),) * 2
    lo, hi = log_interval(F(1, abs(x)))
    lo2, hi2 = log_interval(2)
    return F(h * lo, hi2), F(h * hi, lo2)


def slopes(identity):
    """Prove the simultaneous reduced depth and the two parity tail rates."""
    slow = max(power(abs(x), h) for x, h, _ in identity)
    dominant = [(x, h, a) for x, h, a in identity if power(abs(x), h) == slow]
    if any(not sum(F(a * x, h * (1 + x)) * ipow(-1 if x > 0 else 1, parity * h)
                   for x, h, a in dominant) for parity in (0, 1)):
        return None
    depth = max(h * (x.denominator.bit_length() - 1) for x, h, _ in identity)
    if not sum(F(a, h) for x, h, a in identity if h * (x.denominator.bit_length() - 1) == depth):
        return None
    x, h, _ = dominant[0]
    kappa = precision_node(x, h)
    alpha = sum(right - left for left, right in band_support(identity))
    rho = F(alpha, kappa[1]), F(alpha, kappa[0])
    delta = tuple(max(F(0), F(depth, p) - 1) for p in reversed(kappa))
    lo2, hi2 = log_interval(2)
    combined = rho[0] + delta[0] * lo2, rho[1] + delta[1] * hi2
    return kappa, alpha, depth, rho, delta, combined


def two_group_lp(identity, chamber, scale=1024):
    """Optimize (short cutoff, clearing depth) in a closed breakpoint chamber."""
    schedule = max(h for _, h, _ in identity)
    longest = [(x, a) for x, h, a in identity if h == schedule]
    shorter = [x for x, h, _ in identity if h != schedule]
    assert len({h for _, h, _ in identity}) == 2 and shorter and chamber > 0
    if any(sum(a * power(x, j) for x, a in longest) for j in range(1, chamber + 1)):
        return None
    # With q_i <= log_2(1/|x_i|), lambda_i q_i >= 1 is a safe LP constraint.
    top = max(F(scale, floor(scale * precision_node(x, 1)[0])) for x, _ in longest)
    bottom = max(F(scale, floor(scale * precision_node(x, 1)[0])) for x in shorter)
    short = max(bottom, F(top, chamber + 1))
    long = max(top, chamber * short)
    assert chamber * short <= long <= (chamber + 1) * short
    depth = max((long if h == schedule else short) * (x.denominator.bit_length() - 1)
                for x, h, _ in identity)
    return short, long, depth


def exclusion():
    """A dual certificate on the full alphabet, including the peeled columns."""
    pool = dyadic_pool(24, 10, 191, 120)
    nodes, schedule = zip(*pool)
    last_cells = tuple(band_forms(nodes, schedule, F(10)))
    assert tuple((left, right) for left, right, _ in last_cells) == ((10, 12), (12, 24))
    rows = valuation_matrix(nodes, F(2)) + [form + (F(0),) for _, _, form in last_cells]
    dual_system = [col + (int(i == len(pool)),) for i, col in enumerate(zip(*rows))]
    dual, _, _ = affine_space(dual_system, len(rows))
    assert tuple(dot(dual, col) for col in zip(*rows)) == (0,) * len(pool) + (1,)
    # The zero weight on (10, 12] leaves a certificate for (12, 24] alone.
    assert dual[-2:] == (F(0), F(-640, 441))
    assert cancelled_system(24, 10, 191, 120)[1] is None
    assert cancelled_system(24, 10, 192, 120)[1] is not None
    print("Exclusion: full columns", len(pool), "nonzero dual entries", sum(map(bool, dual)),
          "single-cell exclusion on (12, 24], and sharp clearing threshold 192")


def check_relation(identity, target):
    nodes, _, weights = zip(*identity)
    return all(dot(row[:-1], weights) == row[-1] for row in valuation_matrix(nodes, target))


def bounded_relations(nodes, target, node_cap, height):
    """Exhaustive integral coefficients on each canonical support."""
    for size in range(1, node_cap + 1):
        for support in combinations(sorted(set(nodes)), size):
            for weights in integer_points(affine_space(valuation_matrix(support, target), size), height):
                if all(weights):
                    yield canonical((x, 1, a) for x, a in zip(support, weights))


def extensions():
    near_one = {F(sign, d) for sign in (-1, 1) for d in range(2, 17)}
    smooth = {F(u, v) - 1 for u in range(1, 17) for v in range(1, 17)
              if 0 < abs(F(u, v) - 1) <= F(1, 2) and set(factors(u * v)) <= {2, 3, 5}}
    seeds = (F(-1, 4), F(1, 8), F(1, 4), F(1, 6), F(1, 7), F(1, 2))
    additions = {(1 + x) * (1 + y) - 1 for x in seeds for y in seeds
                 if 0 < abs((1 + x) * (1 + y) - 1) <= F(1, 2)}
    alphabet = near_one | smooth | additions | set(seeds)
    mixed = canonical(((F(1, 6), 1, 1), (F(1, 7), 1, 1), (F(1, 2), 1, 1)))
    ternary = canonical(((F(-1, 4), 1, -3), (F(1, 8), 1, 2)))
    decimal = canonical(((F(-1, 4), 1, -6), (F(1, 8), 1, 3), (F(1, 4), 1, 1)))
    print("Near-one, smooth and addition-formula alphabet:", len(alphabet), "arguments")
    for target, witness in ((2, mixed), (3, ternary), (10, decimal)):
        identities = set(bounded_relations(alphabet, F(target), 3, 6))
        assert witness in identities and all(check_relation(rows, F(target)) for rows in identities)
        assert not check_relation(witness, F(target + 1))
        print("  log target", target, "bounded identities", len(identities),
              "witness", serial(witness))
    # Gaussian product with positive real and imaginary parts. See the branch argument in the note.
    x, y = F(1, 3), F(1, 7)
    real, imaginary = 1 - x * y, x + y
    assert real > 0 and imaginary > 0 and F(imaginary, real) == F(1, 2)
    assert check_relation(canonical(((F(1, 2), 1, 1), (F(1, 3), 1, 1))), F(2))


CC01 = ((2, -1, 3, -2), (3, 1, 2, 1))
PHASE41 = ((5, -1, 24, -183), (5, 1, 24, 18), (6, 1, 24, -180),
           (7, -3, 24, -172), (8, -3, 24, -18), (8, -1, 24, 174),
           (8, 5, 24, -360), (10, 1, 12, 174), (14, 15, 12, 9),
           (15, -9, 11, -174), (15, 31, 12, 180), (16, 29, 11, 174))


def from_dyadics(rows):
    return canonical((dyadic(k, j), h, F(a)) for k, j, h, a in rows)


def serial(identity):
    return tuple((str(x), h, str(a)) for x, h, a in identity)


def binary_order(q):
    assert q % 2
    order = q
    for p in factors(q):
        order = order // p * (p - 1)
    for p in factors(order):
        while order % p == 0 and pow(2, order // p, q) == 1:
            order //= p
    return order


def sqrt_ceiling(n):
    lo, hi = 0, n
    while hi - lo > 1:
        m = (lo + hi) // 2
        if m * m >= n:
            hi = m
        else:
            lo = m
    return hi


def floor_precision(error):
    assert 0 < error < 1
    bits = max(0, error.denominator.bit_length() - error.numerator.bit_length() - 1)
    while error * (1 << (bits + 1)) <= 1:
        bits += 1
    return bits


def finite_data(identity, precision, shift=120):
    """Use whole iterations to reach the nominal budget, then apply the exact shift."""
    step = (shift + precision - 1) // precision
    counts = [h * step for _, h, _ in identity]
    value = sum(a * ell(x, m) for (x, _, a), m in zip(identity, counts))
    remainder = sum(abs(a) * tail(x, m) for (x, _, a), m in zip(identity, counts))
    lo, hi = log_interval(2, 128)
    lo, hi = lo - value, hi - value
    lo, hi = (F(0) if lo <= 0 <= hi else min(abs(lo), abs(hi))), max(abs(lo), abs(hi))
    hi = min(hi, remainder)
    assert lo <= hi and hi < 1
    measured = (floor_precision(hi), floor_precision(lo) if lo else None)
    shifted = value * (1 << shift)
    denominator = shifted.denominator
    depth = (denominator & -denominator).bit_length() - 1
    odd = denominator >> depth
    period = binary_order(odd)
    protected = frozenset((p, e) for p, v in factors(odd).items() for e in range(1, v + 1))
    window = max(0, measured[0] - shift - 3)
    cleared = max(0, window - depth)
    cycles, residual = divmod(cleared, period)
    weyl = (F(min(window, window - cleared + cycles * min(period, sqrt_ceiling(odd)) +
                  residual + 7 * (1 << shift) * hi * ((1 << window) - 1)), window)
            if window else F(1))
    return measured, shifted.numerator.bit_length(), period, protected, window, weyl, remainder, odd, depth


def interval_value(value):
    return value, value


def metrics(identity, budget, rates, finite):
    kappa, _, _, rho, delta, combined = rates
    lo2, hi2 = log_interval(2)
    height = tuple(1 + d + F(r, ln) for d, r, ln in zip(delta, rho, (hi2, lo2)))
    templates = frozenset(("rational-prefix", "prime-band", "local-depth", "analytic-tail"))
    # Metric 1 is the actual slope per budget bit. Denominator rates use the actual slope.
    # The sample precision floor, binary depth and numerator bits are printed separately.
    return (tuple(-F(p, budget) for p in reversed(kappa)), interval_value(F(-1)), rho,
            delta, delta, combined, interval_value(coefficient_height(identity)), height,
            interval_value(len(identity)), interval_value(finite[2]), finite[3],
            interval_value(-finite[4]), interval_value(finite[5]), interval_value(finite[6]), templates)


def dominates(left, right):
    """Allow equal records and touching ordered endpoints. Require a strict gain."""
    strict = False
    for a, b in zip(left, right):
        if a == b:
            continue
        if isinstance(a, frozenset):
            if not a > b:
                return False
            strict = True
        else:
            if a[1] > b[0]:
                return False
            strict |= a[1] < b[0]
    return strict


def outward(interval, digits=6):
    unit = ipow(10, digits)
    lo, hi = interval
    return floor(unit * lo), -floor(-unit * hi)


def print_record(name, identity, data, budget, finite, vector):
    kappa, alpha, depth, rho, delta, combined = data
    print(name, "budget/actual*10^6", budget, outward(kappa), "band mass/depth", alpha, depth)
    print("  rho/clearing/reduced/combined/numerator rate*10^6",
          *(outward(bound) for bound in (rho, delta, delta, combined, vector[7])),
          "height/nodes", coefficient_height(identity), len(identity))
    measured, bits, period, protected, window, weyl, remainder, odd, shifted = finite
    print("  finite precision/numerator bits/order/odd/depth", measured, bits, period, odd, shifted)
    print("  protected powers", sorted(protected), "window", window, "Weyl mean*10^6",
          outward(interval_value(weyl)), "remainder guaranteed bits", floor_precision(remainder))
    print("  templates", sorted(vector[-1]))
    print("  (x,h,a)", serial(identity))


def audit(source):
    """Use a restricted arithmetic AST. Rational powers go through integer pairs."""
    tree = ast.parse(source)
    defs = {node.name: node for node in tree.body if isinstance(node, ast.FunctionDef)}
    exact_power = defs["ipow"].body[-1].value if "ipow" in defs else None
    calls = set(defs) | set(("F", "Path", "lru_cache", "combinations", "product", "abs", "all", "any",
                            "bool", "divmod", "enumerate", "frozenset", "int", "isinstance", "len",
                            "list", "map", "max", "min", "next", "print", "range", "reversed", "RuntimeError",
                            "set", "sorted", "str", "sum", "tuple", "type", "zip", "AssertionError"))
    methods = {"append", "bit_length", "copy", "extend", "get", "items", "parse", "read_text",
               "union", "update", "values", "walk"}
    imports = {"fractions": {("Fraction", "F")}, "functools": {("lru_cache", None)},
               "itertools": {("combinations", None), ("product", None)}, "pathlib": {("Path", None)},
               "sys": {("argv", None)}}
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant):
            assert type(n.value) in (int, bool, str) or n.value is None
        assert not isinstance(n, (ast.Div, ast.Pow))
        if isinstance(n, ast.Import):
            assert all(a.name == "ast" and a.asname is None for a in n.names)
        if isinstance(n, ast.ImportFrom):
            assert n.level == 0 and all((a.name, a.asname) in imports.get(n.module, ()) for a in n.names)
        if isinstance(n, ast.Call):
            f = n.func
            if isinstance(f, ast.Name) and f.id == "pow":
                assert not n.keywords and (n is exact_power or len(n.args) == 3 and
                       isinstance(n.args[2], ast.Name) and n.args[2].id == "q")
            else:
                assert (isinstance(f, ast.Name) and f.id in calls or
                        isinstance(f, ast.Attribute) and f.attr in methods), (n.lineno, f)


def negative_tests():
    for source in ("x = 1.25", "x = 1j", "x = 1 / 2", "x = F(2) ** (1 + 1)",
                   "x = 2 ** -1", "x = pow(2, -1)", "x = float(1)", "import math",
                   "from math import log", "x = __import__('math').log(2)"):
        try:
            audit(source)
        except AssertionError:
            continue
        raise AssertionError(source)
    assert affine_space([(0, 1)], 1) is None
    assert list(integer_points(affine_space([(2, 1)], 1), 4)) == []
    assert set(integer_points(affine_space([(1, 1, 1)], 2), 1)) == {(0, 1), (1, 0)}
    assert canonical(((F(1, 2), 1, 1), (F(1, 2), 1, -1))) == ()
    assert band_support(from_dyadics(CC01)) == ((F(0), F(3)),)
    assert binary_order(1) == 1 and binary_order(35) == 12


def residue_replay(identity):
    checks = 0
    for n in (7, 25, 64):
        prefix = sum(a * ell(x, h * n) for x, h, a in identity)
        limit = max(h for _, h, _ in identity) * n
        for p in range(3, limit + 1, 2):
            if p * p <= limit or factors(p) != {p: 1} or any(a.denominator % p == 0 for _, _, a in identity):
                continue
            band = sum(a * ell(x, h * n // p) for x, h, a in identity)
            difference = p * prefix - band
            assert difference.denominator % p and difference.numerator % p == 0
            assert (prefix.denominator % p == 0) == (band.numerator % p != 0)
            checks += 1
    return checks


def main():
    audit(Path(__file__).read_text(encoding="utf-8"))
    negative_tests()
    exclusion()
    extensions()
    results = discover()
    phase41 = from_dyadics(PHASE41)
    cc01 = from_dyadics(CC01)
    results.update({phase41: 120, cc01: 6})
    certified = {}
    for identity, budget in results.items():
        assert check_relation(identity, F(2))
        rates = slopes(identity)
        if rates is not None:
            finite = finite_data(identity, budget)
            certified[identity] = rates, budget, finite, metrics(identity, budget, rates, finite)
    vectors = [vector for _, _, _, vector in certified.values()]
    assert all(vector[1] == interval_value(F(-1)) and vector[3] == vector[4]
               and vector[12] == interval_value(F(1)) for vector in vectors)
    assert len({vector[14] for vector in vectors}) == 1
    odd_weight_count = sum(any(a.denominator & (a.denominator - 1) for _, _, a in identity)
                           for identity in certified)
    assert odd_weight_count == 82
    frontier = [rows for rows, (_, _, _, vector) in certified.items()
                if not any(dominates(other, vector) for other in vectors)]
    assert len(results) == len(certified) == 346 and len(frontier) == 139
    best = min(frontier, key=lambda r: (certified[r][0][-1][1], coefficient_height(r), len(r), r))
    compact = min((r for r in frontier if r != phase41 and r != cc01),
                  key=lambda r: (len(r), coefficient_height(r), r))
    low_height = min((r for r in frontier if r != phase41 and r != cc01),
                     key=lambda r: (coefficient_height(r), len(r), r))
    small_crossing = min((r for r in frontier if certified[r][0][-1][1] < F(1, 2)),
                         key=lambda r: (len(r), certified[r][0][-1][1], coefficient_height(r), r))
    short_orbit = min((r for r in frontier if r != cc01 and r != phase41),
                      key=lambda r: (certified[r][2][2], len(r), coefficient_height(r), r))
    assert certified[phase41][0][3:5] == ((F(1, 10),) * 2, (F(3, 5),) * 2)
    assert certified[cc01][0][-1] == (F(1, 2),) * 2
    assert certified[best][0][3:5] == ((F(1, 14),) * 2, (F(4, 7),) * 2)
    assert certified[best][0][-1][1] < F(468, 1000)
    assert sum(F(a, h) for x, h, a in best if h * (x.denominator.bit_length() - 1) == 22) == -6318
    assert len(compact) == 10 and coefficient_height(compact) < 360
    assert certified[small_crossing][0][3:5] == ((F(1, 12),) * 2, (F(3, 5),) * 2)
    assert {h for _, h, _ in small_crossing} == {10, 24}
    assert band_support(small_crossing) == ((F(0), F(10)),)
    assert certified[short_orbit][2][2] == 2
    assert band_support(best) == ((F(0), F(1)),)
    assert sum(abs(a) * tail(x, h) for x, h, a in best) < F(1, 2)
    changed = canonical((x, h, a + int(x == dyadic(7, 1))) for x, h, a in best)
    assert not check_relation(changed, F(2))
    assert sum(a * ell(x, h // 2) for x, h, a in changed) == F(1, 128)
    print("Prime residue replays", residue_replay(best), residue_replay(small_crossing))
    print("Search", len(results), "canonical candidates with controls,", len(certified),
          "certified slopes,", len(frontier), "15-metric interval-nondominated candidates")
    highlights = (("CC-01", cc01), ("Phase 41", phase41), ("Best combined", best),
                  ("Fewest nodes", compact), ("Lowest coefficient height", low_height),
                  ("Smallest crossing", small_crossing), ("Shortest sample orbit", short_orbit))
    for name, rows in highlights:
        rates, budget, finite, vector = certified[rows]
        print_record(name, rows, rates, budget, finite, vector)
    if argv[1:] == ["--frontier"]:
        for i, rows in enumerate(sorted(frontier), 1):
            print_record(i, rows, *certified[rows])
    lp = two_group_lp(best, 1)
    assert lp is not None and lp[0] == F(1, 14) and lp[2] == F(11, 7)
    assert two_group_lp(best, 2) is None
    print("Exact schedule LP optimum (short, long, unshifted depth)", lp)
    best_nodes = tuple(x for x, _, _ in best)
    rows = valuation_matrix(best_nodes, F(2))
    assert len(rows) == len(best_nodes) == 24
    _, basis, _ = affine_space(rows, len(best_nodes))
    null_vector, = basis
    assert all(null_vector)
    primes = sorted(set().union(*(set(valuations(1 + x)) for x in best_nodes)))
    print("Best combined identity support primes", primes, "valuation rank", len(best_nodes) - len(basis))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run the certificate without -O")
    main()
