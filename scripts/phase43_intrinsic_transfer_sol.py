"""Exact finite replay for Phase 43 Wave I, Tracks A and C. Run without -O."""

import ast
from fractions import Fraction as F
from functools import cache
from math import comb, factorial, gcd, lcm
from pathlib import Path


def audit(source):
    allowed = {
        "fractions": {"Fraction"},
        "functools": {"cache"},
        "math": {"comb", "factorial", "gcd", "lcm"},
        "pathlib": {"Path"},
    }
    for node in ast.walk(ast.parse(source)):
        match node:
            case ast.Constant(value=value) if type(value).__name__ in {"float", "complex"}:
                raise ValueError("inexact literal")
            case ast.Div() | ast.Pow():
                raise ValueError("operator outside exact arithmetic grammar")
            case ast.Name(id=name) if name in {"float", "complex", "eval", "exec", "__import__"}:
                raise ValueError("name outside exact arithmetic grammar")
            case ast.Import(names=names) if any(a.name != "ast" or a.asname for a in names):
                raise ValueError("module outside exact arithmetic grammar")
            case ast.ImportFrom(module=module, names=names, level=level):
                if level or any(a.name not in allowed.get(module, ()) for a in names):
                    raise ValueError("import outside exact arithmetic grammar")


def power(base, exponent):
    assert type(exponent) is int and exponent >= 0
    return pow(base, exponent)


def v2(value):
    assert value
    return (value & -value).bit_length() - 1


def floor(value):
    return value.numerator // value.denominator


def frac(value):
    return value - floor(value)


def depth(denominator, b):
    a = 0
    while (divisor := gcd(denominator, b)) > 1:
        denominator //= divisor
        a += 1
    return a, denominator


FOUR = ((11, -23, 15, -41), (12, 29, 14, 24), (14, -49, 12, -12), (15, 37, 10, 22))
SIX = ((6, -1, 25, 441), (6, 1, 25, 318), (7, -3, 25, -82), (9, -5, 18, -159),
       (10, 5, 16, -147), (15, 37, 13, -72))
TWELVE = ((5, -1, 24, -183), (5, 1, 24, 18), (6, 1, 24, -180), (7, -3, 24, -172),
          (8, -3, 24, -18), (8, -1, 24, 174), (8, 5, 24, -360), (10, 1, 12, 174),
          (14, 15, 12, 9), (15, -9, 11, -174), (15, 31, 12, 180), (16, 29, 11, 174))
THIRTEEN = ((8, -7, 24, -532), (7, -3, 24, -7), (6, -1, 24, F(22489, 16)),
            (8, -3, 24, 350), (12, -1, 10, F(-33945, 16)), (17, -29, 10, -4),
            (19, -95, 10, -358), (16, -3, 10, 179), (17, 3, 10, 358),
            (18, 53, 10, 532), (15, 7, 10, 8), (6, 1, 24, F(22569, 16)), (5, 1, 24, -342))
TWENTY_FOUR = ((11, -15, 2, -2798), (16, -3, 1, 1448), (10, -7, 2, -2927),
               (21, -59, 1, -683), (11, -11, 2, 765), (22, -37, 1, -1448),
               (8, -1, 2, 693), (19, -3, 1, -765), (11, -1, 2, -1335),
               (18, 1, 1, -1448), (10, 1, 2, -2100), (22, 21, 1, -1417),
               (9, 1, 2, 2798), (19, 11, 1, 1335), (11, 7, 2, -1335),
               (17, 3, 1, 3481), (11, 9, 2, 724), (17, 5, 1, 2100),
               (10, 5, 2, -2093), (20, 41, 1, 1448), (11, 11, 2, -2927),
               (21, 117, 1, 1448), (7, 1, 2, -1335), (14, 1, 1, 2927))
FAMILIES = ("Taylor", "CC-01", FOUR, SIX, TWELVE, THIRTEEN, TWENTY_FOUR)
SLOPES = (1, 1, 96, 120, 120, 120, 14)


def nodes(family, n):
    if family == "Taylor":
        return ((1, -1, n, -1),)
    if family == "CC-01":
        return ((2, -1, n // 2, -2), (3, 1, n // 3, 1))
    return tuple((k, j, h * n, a) for k, j, h, a in family)


def factors(number):
    p = 2
    while p * p <= number:
        while number % p == 0:
            yield p
            number //= p
        p += 1
    if number > 1:
        yield number


def log_identities():
    for family in FAMILIES:
        valuations = {}
        for k, j, _, a in nodes(family, 1):
            valuations[2] = valuations.get(2, 0) - k * a
            for p in factors((1 << k) + j):
                valuations[p] = valuations.get(p, 0) + a
        assert {p: v for p, v in valuations.items() if v} == {2: 1}


ELL_PREFIXES = {}


def ell(x, cutoff):
    prefixes = ELL_PREFIXES.setdefault(x, [F(0)])
    if cutoff >= len(prefixes):
        term = x * power(-x, len(prefixes) - 1)
        for m in range(len(prefixes), cutoff + 1):
            prefixes.append(prefixes[-1] + F(term, m))
            term *= -x
    return prefixes[cutoff]


@cache
def log_sample(family, n):
    value = low = high = F(0)
    for k, j, cutoff, a in nodes(family, n):
        x = F(j, 1 << k)
        value += a * ell(x, cutoff)
        end = cutoff + 12
        head = a * ell(x, end)
        r = a * power(x, end + 1) * (-1 if end % 2 else 1)
        endpoints = (head + F(r, end + 1), head + F(r, (end + 1) * (1 + x)))
        low += min(endpoints)
        high += max(endpoints)
    return value, low, high


def raw_parts(family, n, previous=0):
    for (k, j, cutoff, weight), (_, _, last, _) in zip(nodes(family, n), nodes(family, previous)):
        weight = F(weight)
        for m in range(last + 1, cutoff + 1):
            d = m * weight.denominator
            shift = v2(d)
            c = weight.numerator * power(j, m) * (1 if m % 2 else -1)
            yield c, k * m + shift, d >> shift


def binary_parts(z, m, l):
    return z * pow(l, -1, 1 << m) % (1 << m), z * pow(1 << m, -1, l) % l


def replay_numerators():
    for family in FAMILIES:
        old_z, old_m, old_l = 0, 0, 1
        for n in range(1, 7):
            parts = tuple(raw_parts(family, n))
            m = max((e for _, e, _ in parts), default=0)
            l = lcm(*(d for _, _, d in parts))
            direct = sum(c * (l // d) << (m - e) for c, e, d in parts)
            z = (old_z * (l // old_l) << (m - old_m)) + sum(
                c * (l // d) << (m - e) for c, e, d in raw_parts(family, n, n - 1))
            value = log_sample(family, n)[0]
            assert z == direct and F(z, l << m) == value
            u, v = binary_parts(z, m, l)
            local = sum((c * pow(d, -1, 1 << m)) << (m - e) for c, e, d in parts)
            assert local % (1 << m) == u
            old_u, old_v = binary_parts(old_z, old_m, old_l)
            du = sum((c * pow(d, -1, 1 << m)) << (m - e) for c, e, d in raw_parts(family, n, n - 1))
            dv = sum(c * (l // d) * pow(1 << e, -1, l) for c, e, d in raw_parts(family, n, n - 1))
            assert u == ((old_u << (m - old_m)) + du) % (1 << m)
            assert v == ((l // old_l) * old_v + dv) % l
            for j in {0, m // 2, m}:
                modulus = l << (m - j + 5)
                assert (z % modulus) // (l << (m - j)) == floor((1 << j) * value) % 32
                assert frac(F(u, 1 << (m - j)) + F((1 << j) * v, l)) == frac((1 << j) * value)
            old_z, old_m, old_l = z, m, l
    print("A1: seven numerator recurrence, CRT, and real/reversed floor replays")


def even_layer(n, modulus):
    return sum((2 // h) * a * (-1 if h * n % 2 == 0 else 1) * pow(j, h * n, modulus)
               for k, j, h, a in TWENTY_FOUR if k * h == 22) % modulus


def replay_depths():
    odd_rows = [(j, a) for k, j, h, a in TWENTY_FOUR if (k, h) == (11, 2)]
    assert all(pow(j, 2, 16) in (1, 9) for j, _ in odd_rows)
    assert all(sum(a * pow(j, m, 16) for j, a in odd_rows) % 16 == 8 for m in (1, 3))
    assert even_layer(1, 32) == 16 and even_layer(3, 64) == 32
    assert all(even_layer(n, 8) == 4 for n in (2, 4, 6, 8))
    root = 1
    for s in range(1, 24):
        modulus = 1 << (s + 4)
        children = (root, root + (1 << s))
        assert (even_layer(children[1], modulus) - even_layer(root, modulus)) % modulus == modulus // 2
        root = next(t for t in children if even_layer(t, modulus) == 0)
        if s == 12:
            rare_class = next(t for t in children if t != root)
    assert rare_class == 3567 and v2(even_layer(rare_class, 1 << 16)) == 15
    assert v2(even_layer(1 + (1 << 20), 32)) == 4

    def odd_index_tie(n, modulus):
        h = sum(a * pow(j, 2 * n - 1, 8 * modulus) for j, a in odd_rows) % (8 * modulus)
        return ((even_layer(n, modulus << 15) >> 15) * pow(n, -1, modulus)
                + (h >> 3) * pow(2 * n - 1, -1, modulus)) % modulus

    def even_predecessor_tie(n, modulus):
        return ((even_layer(n, modulus << 4) >> 4) * pow(n, -1, modulus)
                + (even_layer(n - 1, modulus << 2) >> 2) * pow((n - 1) >> 20, -1, modulus)) % modulus

    tie_classes = []
    for seed, start, stop, normalized in ((rare_class, 13, 20, odd_index_tie),
                                           (1 + (1 << 20), 21, 31, even_predecessor_tie)):
        root = seed
        for s in range(start, stop):
            modulus = 1 << (s - start + 2)
            children = (root, root + (1 << s))
            assert (normalized(children[1], modulus) - normalized(root, modulus)) % modulus == modulus // 2
            root = next(t for t in children if normalized(t, modulus) == 0)
        tie_classes.append(root)
    tight = F(1, 1 << 20) + F(1, 1 << 31) + F(2, (1 << 45) - 2)
    assert tie_classes == [151023, 1053818881] and tight < F(1, 1000000)
    deepest_rows = [(j, a) for k, j, h, a in TWELVE if (k, h) == (8, 24)]

    def deepest_residue(m):
        return sum(a * pow(j, m, 8) for j, a in deepest_rows) % 8

    assert deepest_residue(1) in (0, 4) and deepest_residue(2) == 4
    for n in range(1, 65):
        value = log_sample(TWENTY_FOUR, n)[0]
        modulus = 1 << 40
        layers = [22 * t + 1 + v2(t) - v2(even_layer(t, modulus)) for t in range(1, n + 1)]
        layers.extend(22 * t - 14 for t in range(1, n + 1))
        assert max(layers) > 21 * n + (2 * n).bit_length() - 1 or n < 32
        if n >= 32 and layers.count(max(layers)) == 1:
            assert v2(value.denominator) == max(layers)
        assert v2(log_sample(TWELVE, n)[0].denominator) == 192 * n + v2(n) + 1
    for k in range(46, 81):
        n = (1 << k) + 2
        assert 22 * (n - 2) + k - 1 > 22 * n + v2(n) - 1
    print(f"A2: v2(E(n))=15 class {rare_class} mod 8192, refined classes {tie_classes}, 64 depths, 35 large-index comparisons")

    # Check the unique deepest layer using small residues and bounds on all other layers.
    n, remainder = divmod((1 << 65) + 1, 3)
    assert remainder == 0 and v2(n) == 0
    endpoint = 24 * n
    contender = endpoint - 8
    assert contender == 1 << 68
    assert (3 * n - 1) % (1 << 64) == 0 and (3 * n - 1) % (1 << 66) != 0
    assert deepest_residue(endpoint) == deepest_residue(contender) == 4
    endpoint_depth = 8 * endpoint + v2(endpoint) - v2(deepest_residue(endpoint))
    contender_depth = 8 * contender + v2(contender) - v2(deepest_residue(contender))
    assert endpoint_depth == 192 * n + 1 and contender_depth == 192 * n + 2

    earlier_max = contender - 1
    assert 8 * earlier_max + earlier_max.bit_length() - 1 - 2 < contender_depth
    assert all(8 * m + v2(m) - 2 < contender_depth for m in range(contender + 1, endpoint))
    assert all(k * h * n + (h * n).bit_length() - 1 < contender_depth
               for k, _, h, _ in TWELVE if (k, h) != (8, 24))
    print("A2: 12-node cutoff (2^65+1)/3 has unique deepest layer at 2^68 and depth 192*n+2")


def projections(rows):
    """Project signed error bounds and integer floors to possible target phases."""
    lower = max(f + floor(lo) for f, lo, _ in rows)
    upper = min(f + floor(1 + hi) for f, _, hi in rows)
    result = []
    for integer in range(lower, upper + 1):
        lo = max(F(0), *(f + a - integer for f, a, _ in rows))
        hi = min(F(1), *(1 + f + b - integer for f, _, b in rows))
        if lo <= hi:
            result.append((integer, lo, hi))
    return result


def replay_cross():
    _, reference_lo, reference_hi = log_sample("Taylor", 525)
    hits = [0] * 7
    straddles = all_active = strict_gain = 0
    for j in range(16, 361):
        scale = 1 << j
        rows = []
        for i, (family, slope) in enumerate(zip(FAMILIES, SLOPES)):
            anchor = j - (j.bit_length() - 1) if i < 2 else j // slope
            radius = 5 if i < 2 else 2
            for n in range(max(1, anchor - radius), anchor + radius + 1):
                value, lo, hi = log_sample(family, n)
                lo, hi = scale * (lo - value), scale * (hi - value)
                if F(1, 4) <= lo <= hi <= F(3, 4) or -F(3, 4) <= lo <= hi <= -F(1, 4):
                    rows.append((i, floor(scale * value), lo, hi))
        if not rows:
            continue
        constraints = [row[1:] for row in rows]
        all_active += len({row[0] for row in rows}) == 7
        feasible = projections(constraints)
        assert feasible
        for value in (reference_lo, reference_hi):
            scaled = scale * value
            assert any(integer == floor(scaled) and lo <= frac(scaled) <= hi
                       for integer, lo, hi in feasible)
        certificates = []
        for i in range(7):
            active = [row[1:] for row in rows if row[0] <= i]
            narrow = active and all(F(1, 4) <= lo and hi < F(3, 4)
                                    for _, lo, hi in projections(active))
            hits[i] += bool(narrow)
            certificates.append(bool(narrow))
        if certificates[-1]:
            straddles += min(row[2] for row in rows) < 0 < max(row[3] for row in rows)
            strict_gain += not any(all(F(1, 4) <= lo and hi < F(3, 4)
                                      for _, lo, hi in projections([x, y]))
                                   for p, x in enumerate(constraints) for y in constraints[p + 1:])
    records = [log_sample(f, 120 if i < 2 else (119 + s) // s)
               for i, (f, s) in enumerate(zip(FAMILIES, SLOPES))]
    baseline = (reference_lo + reference_hi) * F(1, 2)
    for value, lo, hi in records:
        assert lo < baseline < hi and floor((1 << 115) * value) == floor((1 << 115) * baseline)
        assert min(abs(value - lo), abs(value - hi)) * value.denominator > 1
    previous_floor = floor(baseline)
    for j in range(1, 116):
        scale = 1 << j
        next_floor = floor(scale * baseline)
        assert next_floor - 2 * previous_floor in (0, 1)
        assert floor(scale * reference_lo) == floor(scale * reference_hi) == next_floor
        assert all(floor(scale * value) == next_floor for value, _, _ in records)
        previous_floor = next_floor
    for t in range(16):
        translated = [x + F(t, 16) for x, _, _ in records]
        for (before, _, _), after in zip(records, translated):
            a, q = depth(before.denominator, 2)
            assert a > 4 and before.denominator == after.denominator
            assert binary_parts(before.numerator, a, q)[1] == binary_parts(after.numerator, a, q)[1]
            assert frac(16 * before) == frac(16 * after)
            assert floor(16 * after) % 16 == (floor(16 * before) + t) % 16
        assert all(y - translated[0] == x - records[0][0] for y, (x, _, _) in zip(translated, records))
    assert hits == [56, 94, 94, 94, 94, 94, 97] and (straddles, all_active, strict_gain) == (8, 0, 0)
    print(f"A3: menu transition counts {hits}, mixed-sign {straddles}, all active {all_active}, collective-only {strict_gain}")


def kernel_enclosure(c, multiplier, terms=240):
    x = F(1, c)
    partial = multiplier * sum((F(power(x, k + 1), 2 * k + 1) for k in range(terms)), F(0))
    next_term = multiplier * F(power(x, terms + 1), 2 * terms + 1)
    if c < 0:
        return min(partial, partial + next_term), max(partial, partial + next_term)
    return partial, partial + F(next_term, 1 - x)


def linear_legendre(u, w, n):
    v = w - u
    poly = [(-1 if (n - k) % 2 else 1) * comb(n, k) * comb(n + k, k) * power(v, n)
            for k in range(n + 1)]
    quotient_integral = F(0)
    for k in range(n, 0, -1):
        quotient_integral += F(poly[k], k)
        poly[k - 1] -= F(u * poly[k], v)
    a = poly[0]
    assert a == (-1 if n % 2 else 1) * sum(comb(n, k) * comb(n, k) * power(u, k) * power(w, n - k)
                                        for k in range(n + 1))
    assert (quotient_integral * lcm(*range(1, n + 1))).denominator == 1
    return F(-quotient_integral, a)


def quadratic_legendre(c, multiplier, n):
    poly = [(-1 if (n - k) % 2 else 1) * comb(2 * n, n - k) * comb(2 * n + 2 * k, 2 * n)
            for k in range(n + 1)]
    quotient_integral = F(0)
    for k in range(n, 0, -1):
        quotient_integral += F(poly[k], 2 * k - 1)
        poly[k - 1] += c * poly[k]
    a = poly[0]
    if c % 2 == 0:
        assert v2(a) == n.bit_count()
    assert (quotient_integral * lcm(*range(1, 2 * n, 2))).denominator == 1
    return F(multiplier * quotient_integral, a)


def bc24_form(n):
    m = 2 * n
    poly = [(-1 if k % 2 else 1) * comb(m, k) * comb(m + k, k) for k in range(m + 1)]
    integral = F(0)
    for k in range(m, 1, -1):
        coefficient = poly[k]
        integral += F(coefficient, k - 1)
        poly[k - 1] += coefficient
        poly[k - 2] -= coefficient
        assert coefficient % 2 == 0
    assert poly[1] == 0 and poly[0] % 2
    return poly[0], integral


def bc24(n):
    coefficient, integral = bc24_form(n)
    return F(-integral, 2 * coefficient)


def exponential(t, n):
    def polynomial(x):
        return sum(F(factorial(2 * n - k), factorial(n - k) * factorial(k)) * power(x, k)
                   for k in range(n + 1))

    return F(polynomial(t), polynomial(-t))


def apery(r, end):
    a0, a1 = F(1), F(3 if r == 2 else 5)
    b0, b1 = F(0), F(5 if r == 2 else 6)
    yield F(0)
    for n in range(1, end + 1):
        assert a1.denominator == 1 and (2 * b1 * power(lcm(*range(1, n + 1)), r)).denominator == 1
        determinant = b1 * a0 - b0 * a1
        assert determinant == F(5 * (-1 if n % 2 == 0 else 1) if r == 2 else 6, power(n, r))
        yield F(b1, a1)
        coefficient = 11 * n * n + 11 * n + 3 if r == 2 else 34 * n * n * n + 51 * n * n + 27 * n + 5
        last = power(n, r) * (1 if r == 2 else -1)
        denom = power(n + 1, r)
        a0, a1 = a1, F(coefficient * a1 + last * a0, denom)
        b0, b1 = b1, F(coefficient * b1 + last * b0, denom)


def cahen(end):
    result = []
    d, numerator = 1, 1
    for n in range(end + 1):
        result.append((d, F(numerator, d)))
        if n >= 2:
            back, previous = result[-3]
            assert gcd(numerator, d) == (back + 1) * (back // previous.denominator)
        numerator = numerator * (d + 1) + (-1 if n % 2 == 0 else 1)
        d *= d + 1
    return result


def fibonacci_approximants():
    fib = [0, 1]
    for _ in range(140):
        fib.append(fib[-1] + fib[-2])
    lo = sum((F(1, value) for value in fib[1:-1]), F(0))
    hi = lo + F(4, fib[-1])
    lucas_product = 1
    partial = F(0)
    values = []
    for n in range(9):
        lucas = 2 * fib[2 * n] + fib[2 * n + 1]
        assert lucas % 4 != 0 or lucas % 8 == 4
        lucas_product *= lucas
        sign = -1 if n * (n - 1) // 2 % 2 else 1
        partial += F(sign * (fib[4 * n + 3] + (-1 if n % 2 else 1) * fib[2 * n + 2]),
                     fib[2 * n + 1] * fib[2 * n + 2] * lucas_product)
        values.append(partial)
    return (lo, hi), values


def convergents(lo, hi, count):
    p, previous_p, q, previous_q = 1, 0, 0, 1
    for _ in range(count):
        digit = floor(lo)
        assert digit == floor(hi) and digit < lo
        p, previous_p = digit * p + previous_p, p
        q, previous_q = digit * q + previous_q, q
        yield F(p, q)
        lo, hi = F(1, hi - digit), F(1, lo - digit)


def sample_window(value, lo, hi, b):
    assert value < lo or value > hi
    error = max(abs(value - lo), abs(value - hi))
    n = 0
    while error * power(b, n + 1) <= 1:
        n += 1
    assert min(abs(value - lo), abs(value - hi)) * power(b, n + 1) > 1
    a, q = depth(value.denominator, b)
    return n, a, q, error


def collision_window(value, lo, hi, b):
    p, a, q, error = sample_window(value, lo, hi, b)
    assert q > 1
    k = 1
    while power(b, k) < 2 * q:
        k += 1
    shifts = []
    j = a
    while 4 * q * error * power(b, j) <= 1 and power(b, j - a) <= q:
        shifts.append(j)
        j += 1
    assert len(shifts) >= 2
    words = []
    for j in shifts:
        mod_lo = floor(power(b, j + k) * lo) % power(b, k)
        mod_hi = floor(power(b, j + k) * hi) % power(b, k)
        assert floor(power(b, j + k) * lo) == floor(power(b, j + k) * hi)
        assert mod_lo == mod_hi
        words.append(mod_lo)
    assert len(set(words)) == len(words)
    return p, a, q.bit_length(), k, len(shifts)


def replay_classical():
    lo = log_sample("Taylor", 525)[1:]
    ln3 = kernel_enclosure(4, 4)
    ln10 = tuple(3 * x + y for x, y in zip(lo, kernel_enclosure(81, 18)))
    atan2 = kernel_enclosure(-4, -2)
    atan3 = kernel_enclosure(-9, -3)
    pi = tuple(4 * (x + y) for x, y in zip(atan2, atan3))
    zeta2 = tuple(F(x * x, 6) for x in pi)
    zeta3_sum = sum((F(5 * (1 if k % 2 else -1), 2 * k * k * k * comb(2 * k, k))
                     for k in range(1, 101)), F(0))
    zeta3 = zeta3_sum, zeta3_sum + F(5, 2 * power(101, 3) * comb(202, 101))
    exp_bounds = {}
    for t in (1, -1, 2):
        partial = sum((F(power(t, k), factorial(k)) for k in range(101)), F(0))
        tail = F(2 * power(abs(t), 101), factorial(101))
        exp_bounds[t] = partial - tail, partial + tail
    assert exp_bounds[1][1] < F(68, 25) and F(7, 5) * F(7, 5) < 2
    assert power(F(29, 5), 73) > power(F(68, 25), 127)
    assert bc24_form(1)[0] == -5 and bc24_form(2)[0] == 51
    for p in (2, 3, 5, 7, 11):
        n = p * (2 if p == 5 else 1)
        assert bc24_form(n)[0] % p == bc24_form(n // p)[0] % p != 0
    a2, a3 = tuple(apery(2, 16)), tuple(apery(3, 16))
    cahen_values = cahen(10)
    cases = [
        ("ln2", lo, [linear_legendre(1, 2, n) for n in range(2, 19)]),
        ("ln3", ln3, [linear_legendre(1, 2, n) + linear_legendre(2, 3, n) for n in range(2, 19)]),
        ("ln10", ln10, [3 * linear_legendre(1, 2, n) + linear_legendre(4, 5, n) for n in range(2, 19)]),
        ("BC24", kernel_enclosure(-3, -2), [bc24(n) for n in range(2, 19)]),
        ("BC25", kernel_enclosure(2, 1), [quadratic_legendre(2, 1, n) for n in range(2, 19)]),
        ("BC26", kernel_enclosure(3, 2), [quadratic_legendre(3, 2, n) for n in range(2, 19)]),
        ("atan(1/2)", atan2, [quadratic_legendre(-4, -2, n) for n in range(2, 19)]),
        ("pi", pi, [4 * (quadratic_legendre(-4, -2, n) + quadratic_legendre(-9, -3, n))
                     for n in range(2, 19)]),
        ("pi^2", tuple(6 * x for x in zeta2), [6 * x for x in a2[1:]]),
        ("zeta(3)", zeta3, a3[1:]),
    ]
    for t in (1, -1, 2):
        cases.append((f"exp({t})", exp_bounds[t], [exponential(t, n) for n in range(2, 19)]))
    fib_bounds, fib_values = fibonacci_approximants()
    cases.append(("reciprocal Fibonacci", fib_bounds, fib_values))
    for value in convergents(*fib_bounds, 15):
        assert max(abs(value - x) for x in fib_bounds) * value.denominator * value.denominator < 1
    sqrt2_lower = F(1414213562373095048801688724209698, power(10, 33))
    sqrt2_upper = sqrt2_lower + F(1, power(10, 33))
    assert sqrt2_lower * sqrt2_lower < 2 < sqrt2_upper * sqrt2_upper
    for value in convergents(sqrt2_lower, sqrt2_upper, 17):
        assert max(abs(value - x) for x in (sqrt2_lower, sqrt2_upper)) * power(value.denominator, 2) < 1
    for n in range(1, 8):
        d, value = cahen_values[n]
        lo_c, hi_c = sorted((cahen_values[-2][1], cahen_values[-1][1]))
        p, a, q, error = sample_window(value, lo_c, hi_c, 2)
        assert p > a and a <= 1 and error * d * (d + 1) < 1
    for name, bounds, values in cases:
        windows = [sample_window(value, *bounds, 2) for value in values]
        p, a, q, error = windows[-1]
        assert p > a
        graded = error * values[-1].denominator < 1
        print(f"C: {name} final P_floor={p}, binary depth={a}, odd bit length={q.bit_length()}, certified Q*error<1={graded}")
    for b in (2, 3, 4, 5, 10):
        print(f"C: BC24 base {b} grid collision replay {collision_window(bc24(18), *kernel_enclosure(-3, -2), b)}")
    print(f"A4: ln2 binary grid collision replay {collision_window(linear_legendre(1, 2, 18), *lo, 2)}")


def main():
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    audit(Path(__file__).read_text(encoding="utf-8"))
    for source in ("x=1.0", "x=1j", "x=1/2", "x/=2", "x=2**-1", "float(2)",
                   "complex(2)", "from math import sqrt", "import cmath"):
        try:
            audit(source)
        except ValueError:
            continue
        raise AssertionError(source)
    log_identities()
    replay_numerators()
    replay_depths()
    replay_cross()
    replay_classical()
    print("Exact replay passed, including nine negative AST controls.")


if __name__ == "__main__":
    main()
