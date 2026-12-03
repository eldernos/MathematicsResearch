"""Exact finite checks for the Phase 43 bank, quadratic, CM and Lambert audit."""

import ast
from bisect import bisect_right
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import factorial, gcd, isqrt, lcm
from pathlib import Path


def audit_source():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    allowed = {
        "ast": set(), "bisect": {"bisect_right"}, "collections": {"Counter"},
        "fractions": {"Fraction"}, "itertools": {"product"},
        "math": {"factorial", "gcd", "isqrt", "lcm"}, "pathlib": {"Path"},
    }
    banned = {"float", "complex", "Decimal", "round", "eval", "exec", "compile",
              "getattr", "setattr", "__import__", "__builtins__", "globals", "locals"}
    for node in ast.walk(ast.parse(Path(__file__).read_text(encoding="utf-8"))):
        if isinstance(node, ast.Import):
            assert all(a.name == "ast" and a.asname is None for a in node.names)
        if isinstance(node, ast.ImportFrom):
            assert node.level == 0 and node.module in allowed
            assert all(a.name in allowed[node.module] for a in node.names)
        if isinstance(node, ast.Constant):
            assert type(node.value) in (int, bool, str, bytes, type(None))
        if isinstance(node, ast.Name):
            assert node.id not in banned
        if isinstance(node, ast.Attribute):
            assert node.attr not in banned and not node.attr.startswith("__")
        if isinstance(node, (ast.BinOp, ast.AugAssign)):
            assert not isinstance(node.op, (ast.Div, ast.Pow))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "pow":
            assert len(node.args) == 3 and not node.keywords


def ceil_div(numerator, denominator):
    assert denominator > 0
    return -(-numerator // denominator)


def power(base, exponent):
    assert type(exponent) is int and exponent >= 0
    result = 1
    while exponent:
        if exponent & 1:
            result *= base
        base *= base
        exponent >>= 1
    return result


def primes_through(limit):
    primes = []
    for n in range(2, limit + 1):
        if all(n % p for p in primes if p <= isqrt(n)):
            primes.append(n)
    return primes


def small_relation(values, modulus, ratio, degree, step, moments):
    """Find a moment collision among signs with every window sum centered."""
    seen = {}
    offsets = [i * step for i in range(degree + 1)]
    for signs in product((-1, 1), repeat=degree + 1):
        if any(2 * abs(sum(sign * values[j + offset] for sign, offset in zip(signs, offsets)))
               >= modulus for j in range(len(values) - offsets[-1])):
            continue
        image = tuple(sum(sign * pow(ratio, offset, modulus) * power(i, h)
                          for i, (sign, offset) in enumerate(zip(signs, offsets))) % modulus
                      for h in range(moments))
        if image in seen:
            relation = [(a - b) // 2 for a, b in zip(signs, seen[image])]
            first = next(i for i, c in enumerate(relation) if c)
            last = max(i for i, c in enumerate(relation) if c)
            return relation[first:last + 1]
        seen[image] = signs
    raise AssertionError("No good sign collision")


def check_banks():
    samples = 0
    for prime in primes_through(257):
        if prime < 17:
            continue
        # Exhaust all bases and every smaller width until the first universal width.
        for width in range((prime - 1).bit_length(), (prime + 1) // 2):
            mask = (1 << prime) - 1
            for base in range(1, prime):
                reached = 1
                for m in range(width, 2 * width):
                    z = pow(base, m, prime) * pow(m, -1, prime) % prime
                    reached |= ((reached << z) | (reached >> (prime - z))) & mask
                if reached != mask:
                    break
            else:
                break
        else:
            raise AssertionError(f"No finite witness at {prime}")
        assert width <= 2 * prime.bit_length()
        samples += 1
    assert samples == 49

    # Explicit sufficient inequalities at a bit length, once p>2H.
    bits = 1024
    r = 2 * bits + 2
    j = (1 << 20) * r * r
    count = j // 2 + 1
    width = 1 << 180
    assert 2 * width < 1 << (bits - 1)
    assert width > 32 * (34 * j) * j and width // j >= 1 << 20
    energy = F(4 * bits * power(34 * j, 2) * j * width.bit_length(), width)
    assert energy <= F(1, 8 * (8 * count).bit_length())
    u = j // (8 * r)
    assert ceil_div(32 * j + 1, u) <= 300 * r
    assert j // (4 * r) >= 1 << 20
    assert j // (16 * r) > 300 * r + r.bit_length() + bits

    # Nonunit leading coefficient of the modular polynomial at modulus 9.
    # The signed integral sequence already obeys a determinant-one recurrence.
    modulus, ratio, degree = 9, 8, 7
    seq = lambda j: (j + 3) * (-1 if j % 2 else 1)
    values = [seq(j) for j in range(24)]
    for step in (1, 2):
        relation = small_relation(values, modulus, ratio, degree, step, moments=2)
        assert len(relation) >= 2 and abs(relation[0]) == abs(relation[-1]) == 1
        for start in range(-25, 26):
            assert sum(c * seq(start + i * step) for i, c in enumerate(relation)) == 0
    assert seq(0) % modulus == 3
    # The polynomial of the step-lambda companion is (T-(-1)^lambda)^2.
    for prime in (2, 3, 5, 7):
        root = -1 if prime % 2 else 1
        for index in range(-5, 6):
            assert seq(prime * (index + 2)) - 2 * root * seq(prime * (index + 1)) + seq(prime * index) == 0
        assert all(seq(prime * i) % prime == 0 for i in (5, 6)) == (seq(0) % prime == 0)
    print(f"Bank checks passed for {samples} primes and the sufficient width inequalities")


def merge_rows(radix, rows):
    """Combine integral (exponent, coefficient) pairs at the last exponent."""
    exponent = max(e for e, _ in rows)
    return exponent, sum(c * power(radix, exponent - e) for e, c in rows)


def word_at(site, radix, length):
    bins = power(radix, length)
    scaled = site * bins
    return min(bins - 1, scaled.numerator // scaled.denominator)


def radical_product(left, right):
    result = Counter()
    for a, x in left.items():
        for b, y in right.items():
            common = gcd(a, b)
            result[(a // common) * (b // common)] += common * x * y
    return {d: c for d, c in result.items() if c}


def check_quadratic_transfer():
    for m in range(1, 35):
        exponent = m * m
        assert merge_rows(2, [(exponent, 1), (exponent + 1, -2)]) == (exponent + 1, 0)
        e, c = merge_rows(3, [(exponent, -1), (exponent, 4), (exponent + 2, -5)])
        assert F(c, power(3, e)) == F(3, power(3, exponent)) - F(5, power(3, exponent + 2))
    # Odd triangular exponents agree exactly with the hexagonal clock.
    for n in range(1, 30):
        odd = 2 * n - 1
        assert (odd * (odd + 1)) // 2 == n * (2 * n - 1)
    # The completed-square phase coordinates of n^2 and 4n^2 are x and x/2.
    # A single circle of length 6 implements periods 3 and 3 in the two coordinates.
    for tick in range(144):
        x = F(tick, 12)
        assert x % 3 == (2 * (F(x, 2) % 3)) % 3
    # Clear 12 in base 2 with a shift that is a multiple of stride 3.
    y = F(-5, 12) + F(1, 12 * (1 << 17))
    assert 8 * y == F(-10, 3) + F(1, 3 * (1 << 16))
    # For c(n)=(n^2+n)/2, e(n)=n^2, use a forcing period including parity,
    # c modulo d, and e modulo the order of 2 modulo d.
    d, order = 15, 4
    period = lcm(2 * d, order)
    increment = lambda n: ((n * (n + 1) // 2) * pow(2, -n * n, d)) % d
    drift = sum(increment(n) for n in range(period)) % d
    blocks = d // gcd(d, drift)
    for n in range(2 * period):
        assert increment(n + period) == increment(n)
    assert sum(increment(n) for n in range(period * blocks)) % d == 0
    assert all((drift * k) % d for k in range(1, blocks))
    for length in range(1, 10):
        gap = F(1, 15 * (1 << length))
        for v in range(1, 15):
            site = F(v, 15)
            assert word_at(site - F(gap, 2), 2, length) == word_at(site + F(gap, 2), 2, length)
        assert word_at(F(0), 2, length) == word_at(F(gap, 2), 2, length) == 0
        assert word_at(F(1), 2, length) == word_at(1 - F(gap, 2), 2, length) == (1 << length) - 1
    # Integrate (1-z/sqrt(2))(1-z/sqrt(3)) exactly.
    quadratic = radical_product({1: F(1), 2: F(-1, 2)}, {1: F(1), 3: F(-1, 3)})
    volume = {1: quadratic[1], 2: F(quadratic[2], 2),
              3: F(quadratic[3], 2), 6: F(quadratic[6], 3)}
    assert volume == {1: F(1), 2: F(-1, 4), 3: F(-1, 6), 6: F(1, 18)}
    # On three independent unit intervals, each remaining distance wins with mass 1/3.
    equal_width_volume = sum(F(coefficient, j + 1)
                             for j, coefficient in enumerate((1, -2, 1)))
    assert equal_width_volume == F(1, 3) and 3 * equal_width_volume == 1
    print("Quadratic merge, exact periods, phase relations and oriented volumes passed")


def valuation_two(value):
    assert value != 0
    return (abs(value) & -abs(value)).bit_length() - 1


def euler_power(degree, exponent):
    """Coefficient recurrence from the logarithmic derivative of the Euler product."""
    divisor_sum = [0] * (degree + 1)
    for divisor in range(1, degree + 1):
        for multiple in range(divisor, degree + 1, divisor):
            divisor_sum[multiple] += divisor
    coefficients = [1]
    for n in range(1, degree + 1):
        numerator = -exponent * sum(divisor_sum[j] * coefficients[n - j] for j in range(1, n + 1))
        quotient, remainder = divmod(numerator, n)
        assert remainder == 0
        coefficients.append(quotient)
    return coefficients


def cm_trace(prime, exponent):
    if exponent == 2:
        if prime % 12 != 1:
            return 0
        for y in range(0, isqrt(prime) + 1, 2):
            x = isqrt(prime - y * y)
            if x % 2 and x * x + y * y == prime:
                return 2 if y % 3 == 0 else -2
    else:
        if prime % 3 != 1:
            return 0
        for y in range(1, isqrt(prime // 3) + 1):
            x = isqrt(prime - 3 * y * y)
            if x * x + 3 * y * y == prime and (x + y) % 2:
                return 2 * (x if x % 3 == 1 else -x)
    raise AssertionError(f"No CM generator for {prime}")


def check_cm():
    degree = 1024
    euler = euler_power(degree, 1)
    square = euler_power(degree, 2)
    fourth = euler_power(degree, 4)
    for n in range(degree + 1):
        assert (square[n] - (euler[n // 2] if n % 2 == 0 else 0)) % 2 == 0
        assert (fourth[n] - (square[n // 2] if n % 2 == 0 else 0)) % 4 == 0
        m = 6 * n + 1
        assert bool(fourth[n] % 2) == (isqrt(m) * isqrt(m) == m)
    for exponent, slope, coefficients, counts in ((2, 12, square, (494, 431)),
                                                   (4, 6, fourth, (673, 528))):
        limit = slope * degree + 1
        primes = primes_through(limit)
        multiplicative = [1] * (limit + 1)
        for prime in primes:
            trace = cm_trace(prime, exponent) if prime > 3 else 0
            determinant = (1 if prime % 4 == 1 else -1) if exponent == 2 else prime
            power_of_prime, previous, current, e = prime, 1, trace, 1
            while power_of_prime <= limit:
                local = current if prime > 3 else 0
                if exponent == 4 and prime > 3:
                    assert bool(local) == (bool(trace) or e % 2 == 0)
                    if trace:
                        expected = valuation_two(trace) + valuation_two((e + 1) // 2) if e % 2 else 0
                        assert valuation_two(local) == expected
                for m in range(power_of_prime, limit + 1, power_of_prime):
                    if (m // power_of_prime) % prime:
                        multiplicative[m] *= local
                power_of_prime *= prime
                previous, current = current, trace * current - determinant * previous
                e += 1
        for m in range(1, limit + 1):
            assert multiplicative[m] == (coefficients[(m - 1) // slope] if m % slope == 1 else 0)
        transported = Counter()
        for n, coefficient in enumerate(coefficients):
            if coefficient:
                shift = valuation_two(coefficient)
                transported[n - shift] += coefficient // (1 << shift)
        assert (sum(c != 0 for c in coefficients), sum(c != 0 for c in transported.values())) == counts
        assert sum(c << (degree - j) for j, c in transported.items()) == sum(
            c << (degree - j) for j, c in enumerate(coefficients))
    print("Euler square and fourth-power CM factors and transport passed through coefficient 1024")


def taylor(value, degree):
    term = total = F(1)
    for j in range(1, degree + 1):
        term *= F(value, j)
        total += term
    return total


def path_error(length, cutoff):
    order = 6 * length + 1
    trim = 64 * order + 128
    k = cutoff // (8 * order)
    assert k >= 1 and F(1, 8) + F(2 * trim + 5, cutoff) < 1
    assert power(F(3, 4), length) < F(1, 1 << 60)
    e_upper = F(11, 4)
    assert taylor(1, 5) + F(7, 6 * factorial(6)) < e_upper
    assert power(e_upper, 10) < F(power(256, 2), 2)
    assert F(e_upper, 1 << (length // 2)) < F(1, 1 << 63)
    assert power(F(3, 8), 5) < F(1, 1 << 7) and e_upper * e_upper < 8
    assert (7 * k) // 5 - (48 * order * k).bit_length() >= 3 * length + 63
    assert 4 * trim - 2 * order - 3 >= 3 * length + 63
    return F(1, 1 << 59)


def motion_upper(q, last_cdf, last_stop):
    unit, scale = 128, 1 << 72
    target = unit << q
    nodes = [0]
    ordinates = [[scale] * last_cdf + [0] * (last_stop + 1)]
    areas = [[0] * len(ordinates[0])]
    while nodes[-1] < target:
        previous = nodes[-1]
        x = min(target, previous + max(1, previous // 768))
        dx, y = x - previous, x - unit
        old, area = ordinates[-1], areas[-1]
        if y <= 0:
            row = old
        else:
            cell = bisect_right(nodes, y) - 1
            cell_width = y - nodes[cell]
            at_cut = [a + cell_width * f for a, f in zip(areas[cell], ordinates[cell])]
            row = []
            for j in range(last_cdf):
                earlier = at_cut[j - 1] if j else 0
                row.append(min(old[j], ceil_div(area[j] + dx * old[j] - at_cut[j] + earlier, x)))
            row.append(old[last_cdf] + ceil_div(dx * scale, previous))
            for j in range(last_cdf + 1, len(old)):
                if y >= previous:
                    earlier = area[j - 1] + cell_width * row[j - 1]
                    history = 0
                else:
                    right = ordinates[cell + 1]
                    earlier = areas[cell][j - 1] + cell_width * right[j - 1]
                    history = area[j] - areas[cell][j] - cell_width * right[j]
                assert history >= 0
                row.append(ceil_div(earlier + history, x - min(dx, unit)))
        nodes.append(x)
        ordinates.append(row)
        joins = old[:last_cdf] + row[last_cdf:]
        areas.append([a + dx * f for a, f in zip(area, joins)])
    result = [F(f, scale) for f in ordinates[-1]]
    return result[:last_cdf], result[last_cdf:]


def poisson_success(width, left_stride, right_stride, need, margin=20):
    scale = 1 << 64
    cap = need + margin
    poisson_floor = taylor(-1, 25) * scale
    weight = [poisson_floor // factorial(z) for z in range(16)]
    masses = Counter({0: scale})
    success = 0
    for cut in range(width):
        updated = Counter()
        for state, mass in masses.items():
            start = max(0, state) if cut % left_stride == 0 else state
            for count, rate in enumerate(weight):
                end = min(cap, start + 1 - count)
                if end >= -cap:
                    updated[end] += mass * rate
        masses = Counter()
        for end, mass in updated.items():
            ticks = mass // scale
            if end >= need and ((cut + 1) % right_stride == 0 or cut + 1 == width):
                success += ticks
            elif ticks:
                masses[end] = ticks
        assert success + sum(masses.values()) <= scale
    return F(success, scale)


def taper(stops, padding):
    return (F(1 + stops[0], 1 << padding) + F(stops[padding], 2)
            + sum(F(stops[i], 1 << (padding - i + 1)) for i in range(1, padding)))


def check_lambert():
    for padding in range(1, 16):
        for displacement in range(35):
            stops = [max(0, displacement - j) for j in range(padding + 1)]
            assert taper(stops, padding) == stops[-1] + F(1, 1 << max(0, padding - displacement))

    # Compare forward propagation against exact truncated paths, including restarts.
    scale = 1 << 64
    poisson_floor = taylor(-1, 25) * scale
    weights = [poisson_floor // factorial(z) for z in range(16)]
    weights.append(scale - sum(weights))  # 16 denotes all deleted transition mass.
    for left_stride in (1, 2):
        mass = 0
        for path in product(range(17), repeat=3):
            for right in (2, 3):
                if 16 in path[:right]:
                    break
                if any(right - left - sum(path[left:right]) >= 2 for left in range(0, right, left_stride)):
                    mass += weights[path[0]] * weights[path[1]] * weights[path[2]]
                    break
        assert 0 <= F(mass, power(scale, 3)) - poisson_success(3, left_stride, 2, 2) <= F(100, scale)
    # With cap 2, (4,0,0,0) dies at the first step and cannot restart at cut 2.
    assert poisson_success(4, 2, 4, 2, margin=0) < poisson_success(4, 2, 4, 2)

    width, padding, left_shift, left_stride, right_stride = 750, 34, 6, 12, 25
    path_charge = path_error(width, 1 << 26)
    cdf, stops = motion_upper(26, left_shift, padding)
    _, guard_stops = motion_upper(16, 0, 30)
    hit = poisson_success(width, left_stride, right_stride, padding - left_shift + 1)
    guard_order = 48
    guard_trim = 64 * guard_order + 128
    assert F(1, 8) + F(2 * guard_trim + 5, 1 << 16) < 1
    k = (1 << 16) // (8 * guard_order)
    delta = F(16 * guard_order, 1 << (k // 2)) + F(2, 1 << (4 * guard_trim - 2 * guard_order - 2))
    guard = taylor(-10, guard_order) + delta * taylor(10, guard_order) + guard_stops[30]
    left_cuts = len(range(0, width, left_stride))
    right_cuts = len(range(right_stride, width + 1, right_stride))
    assert (left_cuts, right_cuts) == (63, 30)
    directed = hit - path_charge - F(width, 1 << 60) - left_cuts * sum(cdf)
    directed -= right_cuts * taper(stops, padding) + guard
    horizon = width + left_shift + 6
    tick_scale = power(10, 9)
    assert horizon == 762 and directed >= F(387486349, tick_scale)
    eta = 1 - F(1, 1 << 31)
    gaps = [F(1, 32), directed, F(eta, 4)]
    gaps.extend(F(s * directed, horizon - 1) + F(eta, 1 << (s + 1))
                for s in range(2, horizon))
    upper = (1 - min(gaps)) * tick_scale
    ceiling = ceil_div(upper.numerator, upper.denominator)
    assert gaps.index(min(gaps)) == 10  # s = 9
    assert ceiling == 994440814
    floor = directed * tick_scale // 1
    print(f"Lambert directed floor {floor}e-9, discrepancy ceiling {ceiling}e-9")


def main():
    audit_source()
    print("Exact-arithmetic AST audit passed")
    check_banks()
    check_quadratic_transfer()
    check_cm()
    check_lambert()


if __name__ == "__main__":
    main()
