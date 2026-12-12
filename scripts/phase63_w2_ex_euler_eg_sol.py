"""Exact finite checks for the Phase 63 Euler E × G exchange."""

import ast
from fractions import Fraction as F
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def audit(source):
    banned = {"float", "complex", "eval", "exec", "__import__", "__pow__", "__rpow__"}
    unbound = banned | {"pow"}
    tree = ast.parse(source)
    expected = ast.parse(
        'def power(base, exponent):\n'
        '    require(type(exponent) is int and exponent >= 0, "negative or noninteger exponent")\n'
        '    return pow(base, exponent)\n'
    ).body[0]
    helpers = [node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == "power"]
    require(not helpers or len(helpers) == 1 and ast.dump(helpers[0]) == ast.dump(expected),
            "changed exponent guard")
    trusted = helpers[0].body[-1].value.func if helpers else None
    for node in ast.walk(tree):
        require(not isinstance(node, (ast.Div, ast.Assert)), "division or assertion")
        if isinstance(node, ast.Constant):
            require(type(node.value).__name__ not in banned, "inexact literal")
        elif isinstance(node, ast.Name):
            require(node.id not in banned, "forbidden name")
            require(node.id != "pow" or node is trusted, "unchecked power call")
        elif isinstance(node, ast.Attribute):
            require(node.attr not in unbound, "forbidden attribute")
        elif isinstance(node, ast.alias):
            require(node.name not in unbound and node.asname not in unbound, "forbidden alias")
        if isinstance(node, (ast.BinOp, ast.AugAssign)) and isinstance(node.op, ast.Pow):
            # Dynamic exponents always pass through power() with an active guard.
            exponent = node.right if isinstance(node, ast.BinOp) else node.value
            require(isinstance(exponent, ast.Constant) and type(exponent.value) is int
                    and exponent.value >= 0, "unchecked exponent")


def power(base, exponent):
    require(type(exponent) is int and exponent >= 0, "negative or noninteger exponent")
    return pow(base, exponent)


def radix(base, exponent):
    if exponent < 0:
        return F(1, power(base, -exponent))
    return F(power(base, exponent))


def expect_failure(action, message):
    try:
        action()
    except ValueError:
        return
    raise ValueError(message)


def check_audit():
    source = Path(__file__).read_bytes()
    require(b"\r" not in source, "source contains CR")
    audit(source)
    negatives = (
        "x = 1.0", "x = 2j", "x = float(1)", "x = complex(1)", "x = 1/2", "x /= 2",
        "assert False", "eval('1')", "exec('x=1')", "pkg.__import__('x')",
        "from builtins import __import__ as load", "x = 2 ** -1", "x **= -1",
        "x = 2 ** (1-2)", "x = pow(2, -1)", "exponent = -1; x = pow(2, exponent)",
        "builtins.pow(2, -1)", "x.__pow__(-1)", "from x import y as float",
    )
    for fixture in negatives:
        expect_failure(lambda: audit(fixture), "accepted AST fixture: " + fixture)
    expect_failure(lambda: power(2, -1), "dynamic exponent failure inactive")
    expect_failure(lambda: require(False, "sentinel"), "require failure inactive")
    return len(negatives)


def floor(x):
    return x.numerator // x.denominator


def nearest(x):
    return floor(x + F(1, 2))


def fract(x):
    return x - floor(x)


def dist(x):
    return abs(x - nearest(x))


def points(b, x, m, n):
    y = fract(power(b, m) * x)
    orbit = []
    for _ in range(n):
        orbit.append(y)
        y = fract(b * y)
    return orbit


def linear_deficit(orbit):
    """Extreme interval discrepancy from the empirical jumps on the line."""
    n = len(orbit)
    lower = min(j - n * y for j, y in enumerate(sorted(orbit)))
    upper = max(j + 1 - n * y for j, y in enumerate(sorted(orbit)))
    return n - (upper - lower)


def minimizing_arcs(orbit):
    n = len(orbit)
    best = n
    witnesses = []
    for a in sorted(set(orbit)):
        lifts = [fract(y - a) for y in orbit]
        for length in sorted(set(lifts)):
            hits = [j for j, v in enumerate(lifts) if v <= length]
            cost = n - len(hits) + n * length
            if cost < best:
                best, witnesses = cost, []
            if cost == best:
                witnesses.append((length, hits))
    return best, witnesses


def coefficient(b, m, n, h, misses):
    return F(n * (power(b, n - 1 - misses) - 1), (b - 1) * power(b, m + h))


def guard(b, n, k):
    return k >= 1 and 2 * k < n - 1 and (power(b, k + 1) - 1) * k < (b - 1) * n


def profile(b, m, n, k, floors):
    require(guard(b, n, k) and len(floors) == k and min(floors) >= 0, "profile domain")
    return min(k, *(j + floors[h] * coefficient(b, m, n, h, j)
                    for j in range(k) for h in range(j + 1)))


def check_window(b, x, m, n, k, floors):
    orbit = points(b, x, m, n)
    w, witnesses = minimizing_arcs(orbit)
    require(w == linear_deficit(orbit), "arc and interval disagreement")
    actual = [power(b, m + h) * dist((b - 1) * x * power(b, m + h)) for h in range(n)]
    require(all(floors[h] <= actual[h] for h in range(k)), "unsupported point floor")
    for h in range(n):
        require(w <= h + actual[h] * coefficient(b, m, n, h, h), "tail-span bound")
    for length, hits in witnesses:
        h, r = hits[0], n - 1 - hits[-1]
        misses = n - len(hits)
        if w < k:
            g = max(t - s for s, t in zip(hits, hits[1:]))
            require(h + r <= misses < k and 2 * misses < n - 1, "first/last offsets")
            require((power(b, g + 1) - 1) * length < b - 1, "span guard")
            span = power(b, hits[-1] - h) - 1
            require(actual[h] * span <= power(b, m + h) * (b - 1) * length, "coupled span")
            require(misses + floors[h] * coefficient(b, m, n, h, misses) <= w,
                    "integer miss lower bound")
    uniform = min(k, *(j + min(floors) * coefficient(b, m, n, j, j) for j in range(k)))
    require(w >= profile(b, m, n, k, floors) >= uniform, "profile domination")
    return w < k


def check_geometry():
    windows = rigid = 0
    for b in (2, 3, 4, 6):
        for m, n in ((32, 32), (23, 35), (34, 26)):
            k = max(j for j in range(1, n) if guard(b, n, j))
            for h0 in (0, 1, 2, 3):
                for sign in (-1, 1):
                    x = F(1, b - 1) + F(sign, 8 * (b - 1) * power(b, m + n - h0))
                    floors = [power(b, m + h) * dist((b - 1) * x * power(b, m + h))
                              for h in range(k)]
                    windows += 1
                    rigid += check_window(b, x, m, n, k, floors)
    require(0 < rigid < windows, "rigid and capped branches both required")
    return windows, rigid


def check_grid_and_prefix():
    grids = prefixes = improvements = 0
    for b in (2, 3, 6):
        for n in (16, 32, 64, 128, 256):
            k = max(j for j in range(1, n) if guard(b, n, j))
            for lam in (F(1, 3), F(5, 2), F(7, 3)):
                c = lam * F(n, b * (b - 1))
                f = lambda j: j + c * radix(b, -2 * j)
                jump = c * (1 - radix(b, -2))
                j = 0
                while jump * radix(b, -2 * j) > 1:
                    j += 1
                require(f(j) == min(f(i) for i in range(n)), "lattice optimizer")
                for i in range(k):
                    exact = i + lam * coefficient(b, n, n, i, i)
                    require(0 <= f(i) - exact <= c * radix(b, 1 - n), "finite span correction")
                improvements += j > 0 and f(j) < f(j - 1) and f(j) < f(j + 1)
                grids += 1
        for x in (F(1, 7), F(-3, 19), F(53, 179), F(7, 8)):
            for k in range(1, 9):
                if k < 7:
                    origin = points(b, x, 0, power(2, k))
                    total = sum(linear_deficit(origin[power(2, j):power(2, j + 1)])
                                for j in range(k))
                    require(linear_deficit(origin) >= total, "partition lower bound")
                    prefixes += 1
                # Exponent-scale identity for summing the centers of disjoint windows.
                require(sum(F(j, 2) for j in range(k)) == F(k * (k - 1), 4),
                        "triangular center normalization")
    require(improvements > 0, "strict grid tests required")
    return grids, prefixes, improvements


def e_bracket(target):
    j, den, num = 1, 1, 2
    while j * den <= target:
        j += 1
        den *= j
        num = j * num + 1
    return F(num, den), F(j * num + 1, j * den)


def pade(last):
    columns = [(1, 1), (3, 1)]
    for j in range(1, last):
        e0, d0 = columns[j - 1]
        e1, d1 = columns[j]
        scale = 4 * j + 2
        columns.append((scale * e1 + e0, scale * d1 + d0))
    return columns


def bounds_at(q, a, c, d, b, p, bracket):
    v = (b - 1) * power(b, p)
    s = abs(a) * (b - 1)
    left, right = bracket
    sign = 1 if a > 0 else -1
    k = nearest(v * (a * left + c) * F(1, d))
    require(k == nearest(v * (a * right + c) * F(1, d)), "affine nearest cell")
    pa = sign * (d * k - c * v)
    require(q == abs(a) * v and (pa + sign * c * v) % d == 0, "same denominator and residue")
    e_k = nearest(q * left)
    require(e_k == nearest(q * right), "Euler nearest cell")
    require((q * left - e_k) * (q * right - e_k) > 0, "Euler error sign")
    for z in (left, right, F(e_k, q), F(pa, q)):
        if left <= z <= right:
            require(q * abs(q * z - pa) >= q * dist(q * z), "affine floor transfer")
            require(d * (v * (a * z + c) * F(1, d) - k) == sign * (q * z - pa),
                    "signed affine coupling")
    errors = (q * left - pa, q * right - pa)
    require(errors[0] * errors[1] > 0, "affine error sign")
    return q * min(map(abs, errors)) * F(1, d * s), pa


def check_euler():
    checked = coupled = 0
    bases = ((1, 0), (0, 1), (2, 0), (1, 1), (0, 2), (2, 1), (2, 2))
    affines = ((1, 0, 1), (2, -3, 5), (-5, 7, 3), (7, 3, 2))
    for i, j in bases:
        b = power(2, i) * power(3, j)
        require(2 <= b and b != 10, "smooth radix exclusion")
        for a, c, d in affines:
            s = abs(a) * (b - 1)
            for eps in (F(1), F(2)):
                g = 5
                while 64 * s * power(g + 1, 4) >= power(2, g + 1):
                    g += 1
                cutoff = max(s + 1, floor(576 * F(eps.denominator, eps.numerator)) + 1, g)
                columns = pade(cutoff + 2)
                q0 = max(7, columns[cutoff + 1][1])
                p, q = 0, s
                while q < q0:
                    p += 1
                    q *= b
                require(p > 0 and s * power(b, p - 1) < q0 <= q, "least exponent at cutoff")
                bracket = e_bracket(32 * power(q * power(b, 3), 2) * d)
                for offset in (0, 1, 3):
                    n = p + offset
                    actual_q = s * power(b, n)
                    require(actual_q == s * power(2, i * n) * power(3, j * n), "smooth identity")
                    require(actual_q * min(dist(actual_q * z) for z in bracket) > F(5, 2) - eps,
                            "smooth cutoff arithmetic floor")
                    lam, _ = bounds_at(actual_q, a, c, d, b, n, bracket)
                    require(lam > (F(5, 2) - eps) * F(1, d * s), "same-cutoff affine floor")
                    checked += 1
            # Exact signed Padé enclosure, fed directly to the pointwise span profile.
            columns = pade(39)
            bracket = tuple(sorted(F(num, den) for num, den in columns[37:39]))
            series = e_bracket(32 * power(columns[39][1], 2))
            require(bracket[0] <= series[0] <= series[1] <= bracket[1], "Padé/series consistency")
            for m, n in ((40, 40), (27, 42)):
                k = max(h for h in range(1, n) if guard(b, n, h))
                floors = []
                for p in range(m, m + k):
                    q = s * power(b, p)
                    lam, pa = bounds_at(q, a, c, d, b, p, bracket)
                    verify_signed_identity(columns, 35, q, pa, bracket)
                    floors.append(lam)
                left, right = sorted((a * z + c) * F(1, d) for z in series)
                check_window(b, (left + right) * F(1, 2), m, n, k, floors)
                scales = [power(b, p) for p in range(m, m + n)]
                require(all(floor(left * v) == floor(right * v) for v in scales), "orbit cell")
                ends = [points(b, x, m, n) for x in (left, right)]
                orders = [sorted(range(n), key=ys.__getitem__) for ys in ends]
                require(orders[0] == orders[1] and all(len(set(ys)) == n for ys in ends), "orbit order")
                require(min(map(linear_deficit, ends)) >= profile(b, m, n, k, floors), "Euler window bracket")
                coupled += 1
    return checked, coupled


def verify_signed_identity(columns, j, q, p, bracket):
    prev_e, prev_d = columns[j - 1]
    e, d = columns[j]
    next_e, next_d = columns[j + 1]
    sig = power(-1, j - 1)
    u, v = sig * (prev_d * p - prev_e * q), sig * (e * q - d * p)
    require(2 * q == u * d + v * prev_d and 2 * p == u * e + v * prev_e, "Padé coordinates")
    x, z = F(prev_d, d), F(columns[j - 2][1], prev_d)
    for euler in bracket:
        numerator = next_e - next_d * euler
        denominator = d * euler - e
        y = numerator * F(denominator.denominator, denominator.numerator)
        correction = (4 * j + 2 + y) * v * v - (4 * j - 2 + z) * u * u - 2 * u * v
        direct = sig * (2 * q * (q * euler - p) - sig * u * v)
        require(direct * (4 * j - 2 + z) * (4 * j + 2 + x + y) == correction,
                "signed Padé correction")


def check_sparse():
    ratio, level, count = F(33, 32), F(1), 0
    previous = None
    early = []
    doubles = resets = 0
    for j in range(1, 2441):
        while level * ratio <= j:
            level *= ratio
            count += 1
        if j < 170:
            continue
        m = j - count
        raw = floor(F(6, 5) * level * power(2, m))
        spike = raw + m // 2
        if j <= 178:
            early.append(spike)
        if previous is not None:
            old_m, old_raw, old = previous
            deficit = 2 * old - spike + 1
            require(spike - old >= 3, "isolated spikes")
            require(deficit >= old_m // 2 - 1, "scaled-distance block lower exponent")
            if m == old_m + 1:
                e0 = raw - 2 * old_raw
                require(e0 in (0, 1), "doubling floor carry")
                require(deficit == 2 * (old_m // 2) - m // 2 + 1 - e0, "shifted deficit")
                if j >= 1024:
                    unit = power(2, old_m)
                    require((old_m + 3) * unit < old < old_m * (2 * unit - 1), "Padé index bracket")
                    require(512 * power(2, 2 * deficit) > 2 * unit, "shifted cutoff escapes")
                    require(512 * power(2, 2 * (1 - e0)) < unit, "original cutoff passes")
                    # Taking K=12 makes the candidate 2^(K-1); r(c)=0 for d>=0.
                    require((12 - 1) - 11 - deficit <= 0, "carry-grid denominator")
                    doubles += 1
            else:
                require(m == old_m, "reset type")
                resets += 1
        previous = m, raw, spike
    probes = 0
    for index, (start, stop) in enumerate(zip(early, early[1:])):
        if index + 2 == len(early):
            break
        for p in (start, start + 1, stop - 2, stop - 1):
            y = sum(F(1, power(2, t - p)) for t in early[index + 1:])
            # Subsequent omitted digits are at distance at least three after the last stored spike.
            tail = F(1, 4 * power(2, early[-1] - p))
            if p < stop - 1:
                require(F(1, power(2, stop - p)) <= y <= y + tail < F(1, 2), "sparse block cell")
                require(power(2, p) * y >= radix(2, 2 * start - stop), "sparse scaled floor")
            else:
                require(F(1, 2) < y <= y + tail < F(2, 3), "pre-spike nearest-integer switch")
                require(power(2, p) * (1 - y - tail) >= F(power(2, p), 3), "pre-spike floor")
            probes += 1
    require(doubles > 0 and resets > 0, "sparse coverage")
    return doubles, resets, probes


def main():
    print(f"AST negatives {check_audit()}; active exponent and check failures")
    windows, rigid = check_geometry()
    print(f"Exact windows {windows}; guarded inverse arcs exercised in {rigid} windows")
    grids, prefixes, strict = check_grid_and_prefix()
    print(f"Integer profiles {grids}; strict grid minimizers {strict}; prefix partitions {prefixes}")
    euler, coupled = check_euler()
    print(f"Smooth Euler denominators at or above shared cutoff {euler}; signed Padé windows {coupled}")
    doubles, resets, probes = check_sparse()
    print(f"Shifted power-carry escapes {doubles}; sparse resets {resets}; tail probes {probes}")


if __name__ == "__main__":
    main()
