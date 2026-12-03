"""Exact certificates for notes/phase43/w1-lambert-frontiers-sol.md."""

import ast
from bisect import bisect_right
from collections import Counter
from fractions import Fraction
from functools import cache
from math import factorial
from pathlib import Path


def audit():
    """Check this source for inexact arithmetic and dynamic escapes."""
    if not __debug__:
        raise RuntimeError("Run this verifier with assertions enabled.")
    allowed = {
        "ast": {"*"},
        "bisect": {"bisect_right"},
        "collections": {"Counter"},
        "fractions": {"Fraction"},
        "functools": {"cache"},
        "math": {"factorial"},
        "pathlib": {"Path"},
    }
    banned = {
        "float", "complex", "Decimal", "round", "eval", "exec", "compile",
        "getattr", "setattr", "delattr", "globals", "locals", "vars", "pow",
        "__builtins__", "__import__",
    }
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            assert all(allowed.get(alias.name) == {"*"} and not alias.asname
                       for alias in node.names)
        if isinstance(node, ast.ImportFrom):
            assert node.level == 0
            assert all(alias.name in allowed.get(node.module, set())
                       and not alias.asname for alias in node.names)
        if isinstance(node, ast.Constant):
            assert type(node.value) in (str, int, bytes, bool, type(None))
        if isinstance(node, ast.Name):
            assert node.id not in banned
        if isinstance(node, ast.Attribute):
            assert node.attr not in banned and not node.attr.startswith("__")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in banned
        if isinstance(node, (ast.BinOp, ast.AugAssign)):
            assert not isinstance(node.op, (ast.Div, ast.Pow))


def power(base, exponent):
    """Raise an exact quantity to a nonnegative integer power."""
    assert type(base) in (int, Fraction)
    assert type(exponent) is int and exponent >= 0
    result = 1
    while exponent:
        if exponent & 1:
            result *= base
        exponent >>= 1
        if exponent:
            base *= base
    return result


def ceil_ratio(numerator, denominator):
    return -(-numerator // denominator)


def exponential_sum(x, degree):
    return sum(Fraction(power(x, i), factorial(i)) for i in range(degree + 1))


def motion_bounds(q, left, stop):
    """Upper CDFs and stop losses from the directed rectangle recurrence."""
    unit = 128
    grid = 1 << 72
    target = unit << q
    positions = [0]
    cdf = [[grid] * left]
    stops = [[0] * (stop + 1)]
    cdf_area = [[0] * left]
    stop_area = [[0] * (stop + 1)]
    while positions[-1] < target:
        previous = positions[-1]
        x = min(target, previous + max(1, previous // 768))
        width = x - previous
        upper_cdf = cdf[-1]
        upper_stop = stops[-1]
        if x > unit:
            y = x - unit
            cell = bisect_right(positions, y) - 1
            partial = y - positions[cell]
            cdf_at_y = [a + partial * f for a, f in zip(cdf_area[cell], cdf[cell])]
            cdf_to_x = [a + width * f for a, f in zip(cdf_area[-1], cdf[-1])]
            upper_cdf = [
                min(cdf[-1][i], ceil_ratio(
                    cdf_to_x[i] - cdf_at_y[i] + (cdf_at_y[i - 1] if i else 0), x
                ))
                for i in range(left)
            ]
            upper_stop = [stops[-1][0] + ceil_ratio(width * grid, previous)]
            for i in range(1, stop + 1):
                if y >= previous:
                    preceding = stop_area[-1][i - 1] + (y - previous) * upper_stop[i - 1]
                    history = 0
                else:
                    preceding = stop_area[cell][i - 1] + partial * stops[cell + 1][i - 1]
                    history = (stop_area[-1][i] - stop_area[cell][i]
                               - partial * stops[cell + 1][i])
                    assert history >= 0
                upper_stop.append(ceil_ratio(history + preceding, x - min(unit, width)))
        positions.append(x)
        cdf_area.append([a + width * f for a, f in zip(cdf_area[-1], cdf[-1])])
        stop_area.append([a + width * f for a, f in zip(stop_area[-1], upper_stop)])
        cdf.append(upper_cdf)
        stops.append(upper_stop)
    return [Fraction(f, grid) for f in cdf[-1]], [Fraction(m, grid) for m in stops[-1]]


def comparison_parameters(order, q):
    degree = 64 * order + 128
    inverse_cutoff = 1 << q
    moment = inverse_cutoff // (8 * order)
    assert moment >= 1
    assert Fraction(1, 8) + Fraction(2 * degree + 5, inverse_cutoff) < 1
    return degree, inverse_cutoff, moment


def path_error(length, q):
    order = 6 * length + 1
    degree, inverse_cutoff, moment = comparison_parameters(order, q)
    trim = 8 * factorial(moment) * power(Fraction(8 * order, inverse_cutoff), moment)
    relative = 2 * (order * trim + Fraction(1, 1 << (4 * degree - 2 * order - 2)))
    e_upper = Fraction(11, 4)
    assert exponential_sum(1, 10) + Fraction(12, 11 * factorial(11)) < e_upper
    total = (power(e_upper * Fraction(1, 4), length)
             + power(e_upper, length) * Fraction(power(length, 4 * length + 1),
                                                  factorial(4 * length + 1))
             + relative * power(e_upper, 2 * length))
    assert total < Fraction(1, 1 << 30)
    assert 2 * trim < Fraction(1, 1 << 60)
    return Fraction(1, 1 << 30)


def reflected_probability(length, stride, checkpoints, threshold):
    grid = 1 << 72
    lower_poisson = exponential_sum(-1, 25)
    weights = [lower_poisson * grid // factorial(z) for z in range(16)]
    cap = threshold + 24
    distribution = [0] * (2 * cap + 1)
    distribution[cap] = grid
    won = 0
    for position in range(1, length + 1):
        if (position - 1) % stride == 0:
            distribution[cap] += sum(distribution[:cap])
            distribution[:cap] = [0] * cap
        following = [0] * len(distribution)
        for i, mass in enumerate(distribution):
            if mass:
                for z, weight in enumerate(weights):
                    j = min(i + 1 - z, 2 * cap)
                    if j >= 0:
                        following[j] += mass * weight // grid
        if position in checkpoints:
            won += sum(following[cap + threshold:])
            following[cap + threshold:] = [0] * (cap - threshold + 1)
        distribution = following
    return Fraction(won, grid)


def discrepancy():
    length, q, left, right, stride = 576, 25, 6, 32, 8
    checkpoints = set(range(216, length + 1, 36))
    guard, inner, guard_q = 38, 10, 16
    cdf, stops = motion_bounds(q, left, right)
    leakage = (Fraction(1, 1 << right) * (1 + stops[0])
               + stops[right] * Fraction(1, 2)
               + sum(stops[i] * Fraction(1, 1 << (right - i + 1))
                     for i in range(1, right)))
    guard_order = 48
    degree, _, moment = comparison_parameters(guard_order, guard_q)
    guard_error = (Fraction(16 * guard_order, 1 << (moment // 2))
                   + Fraction(2, 1 << (4 * degree - 2 * guard_order - 2)))
    _, guard_stops = motion_bounds(guard_q, 0, guard - inner)
    void = (exponential_sum(-inner, guard_order)
            + guard_error * exponential_sum(inner, guard_order) + guard_stops[-1])
    reference = reflected_probability(length, stride, checkpoints, right - left + 1)
    directed = (reference - path_error(length, q) - Fraction(length, 1 << 60)
                - ceil_ratio(length, stride) * sum(cdf) - len(checkpoints) * leakage - void)
    width = length + left - right + guard
    eta = 1 - Fraction(1, 1 << 31)
    gap = min(Fraction(1, 32), directed, eta * Fraction(1, 4), *(
        s * directed * Fraction(1, width - 1) + eta * Fraction(1, 1 << (s + 1))
        for s in range(2, width)
    ))
    scale = 1_000_000_000
    ceiling = 1 - gap
    assert width == 588
    assert reference * scale // 1 == 375_200_923
    assert directed * scale // 1 == 318_680_305
    assert ceil_ratio(ceiling.numerator * scale, ceiling.denominator) == 994_137_369
    assert ceiling < Fraction(994_440_814, scale) < Fraction(994_447_110, scale)
    print("G1–G2 reference, directed floor and discrepancy ceiling in billionths:",
          reference * scale // 1, directed * scale // 1,
          ceil_ratio(ceiling.numerator * scale, ceiling.denominator))


def periodic_controls():
    def period_statistics(a, b):
        row = (2,) + (1,) * a + (0,) + (1,) * b
        n = len(row)
        masses = []
        for i in range(n):
            packed = 0
            for entry in row[i:] + row[:i]:
                packed = 2 * packed + entry
            masses.append(packed)
        denominator = (1 << n) - 1
        assert all(mass % denominator for mass in masses)
        return row, Fraction(sum(mass // denominator for mass in masses), n)

    for width in range(1, 13):
        a, b = width, 7 * width + 6
        row, high = period_statistics(a, b)
        reverse, low = period_statistics(b, a)
        assert (low, high) == (Fraction(1, 8), Fraction(7, 8))
        for length in range(1, width + 1):
            frequencies = [
                Counter((word + word)[i:i + length] for i in range(len(word)))
                for word in (row, reverse)
            ]
            assert frequencies[0] == frequencies[1]
        for length in range(1, len(row) + 1):
            sums = [
                Counter(sum((word + word)[i:i + length]) for i in range(len(word)))
                for word in (row, reverse)
            ]
            assert sums[0] == sums[1] and all(abs(s - length) <= 1 for s in sums[0])
    assert Fraction(2, 3) * Fraction(15, 16) * Fraction(7, 8) > Fraction(1, 2)
    assert Fraction(2, 3) * (Fraction(15, 16) * Fraction(1, 8) + Fraction(1, 16)) < Fraction(1, 2)
    print("G3/H1 periodic reflection controls and matched short-window laws")


def tail_certificate():
    # The all-n inequalities follow by doubling K; the initial case is checked here.
    n = 16
    k = 1 << n
    order = k // 4
    cutoff = 4 * n
    pad = k // 8
    degree, _, moment = comparison_parameters(order, cutoff)
    assert moment == 1 << (3 * n - 1)
    assert cutoff <= k // 16 and n + 4 <= k // 64
    assert Fraction(pad + 1, k - order + 1) <= Fraction(1, 4)
    assert moment // 2 >= 2 * n + 6 + k // 16
    assert 4 * degree - 2 * order - 2 >= k
    assert k // 32 >= 2
    assert (16 * order).bit_length() <= moment // 2 - 1
    # One additional term for each of the three losses in the occupancy bound.
    assert 2 * Fraction(1, 1 << (2 * order)) + 2 * Fraction(1, 1 << (k // 16)) < Fraction(1, 1 << (k // 32))
    for width in (1, 1024, 8192, 22000, 36000):
        lower = max(1 << 16, 32 * (width + 2))
        dyadic = 1 << ((lower - 1).bit_length())
        assert dyadic >= lower and dyadic < 2 * lower
        assert dyadic // 32 - 1 >= width + 1
    print("G4 occupancy tail and finite-width collision comparison constants")


def short_gap_tests():
    width = 6
    for max_gap, threshold in ((2, Fraction(3, 5)), (3, Fraction(11, 20))):
        for packed in range(1 << width):
            ones = [i for i in range(width) if packed & (1 << (width - i - 1))]
            gaps = [j - i for i, j in zip(ones, ones[1:])]
            if not any(gap <= max_gap for gap in gaps):
                assert Fraction(packed + 1, 1 << width) < threshold
            if ones and ones[0] == 0 and gaps and gaps[0] <= max_gap:
                assert Fraction(packed, 1 << width) > threshold
        for gap in range(1, max_gap + 1):
            assert Fraction(1, 2) + Fraction(1, 1 << (gap + 1)) > threshold
    print("G5 two exact six-bit tests for families of two and three short gaps")


def signed_coupling():
    ordinary = Fraction(502_541_799, 1_000_000_000)
    squarefree = Fraction(506_904_887, 1_000_000_000)
    half = Fraction(1, 2)
    assert ordinary - half == Fraction(2_541_799, 1_000_000_000)
    assert squarefree - half == Fraction(6_904_887, 1_000_000_000)
    restored = Fraction(508_445_581_794, 1_000_000_000_000) + Fraction(13_630_954, 1_000_000_000)
    assert restored - Fraction(1, 56) - half == Fraction(14_767_875_279, 3_500_000_000_000)
    for modulus in range(3, 65):
        up = sum(i < (i + 1) % modulus for i in range(modulus))
        down = sum(i < (i - 1) % modulus for i in range(modulus))
        assert (up, down) == (modulus - 1, 1)
    print("H2 inherited margins and sharp two-marginal comparison witnesses")


def octal_packets():
    signs = (-1, 0, 1)
    price = {}
    for a in signs:
        for b in signs:
            for c in signs:
                coefficients = (a, b, c)
                value = sum(coefficient * (1 << i) for i, coefficient in enumerate(coefficients))
                charge = sum((1 << i) if coefficient > 0 else 7 - (1 << i)
                             for i, coefficient in enumerate(coefficients) if coefficient)
                price[value] = min(charge, price.get(value, charge))
    assert [price[-j] for j in range(8)] == [0, 6, 5, 4, 3, 9, 8, 14]
    assert [price[j] for j in range(8)] == list(range(8))
    assert Fraction(118_194_622, 1_000_000_000) == 7 * Fraction(16_884_946, 1_000_000_000)

    @cache
    def cost(n):
        if n <= 1:
            return 6 * n
        m, a = divmod(n, 8)
        if not a:
            return cost(m)
        return min(price[-a] + cost(m), price[8 - a] + cost(m + 1))

    assert [(cost(4 * c), cost(4 * c + 1) - cost(4 * c)) for c in range(4)] == [
        (0, 6), (3, 6), (6, 6), (9, -1)
    ]
    for delta in (-1, 6):
        assert min(6, 7 + delta) == 6
        assert min(3, 4 + delta) == 3
        assert min(9, 3 + delta) - 3 == delta
    for length in range(9):
        for subset in range(1 << length):
            selected = [i for i in range(length) if subset & (1 << i)]
            for top in range(4):
                n = 4 * (top * power(8, length) + sum(power(8, i) for i in selected))
                charge = 3 * (top + len(selected))
                assert cost(n) == charge
                gain = 7 if top == 3 and len(selected) == length else 0
                assert cost(n + 1) == charge + 6 - gain
    print("H3 arbitrary-length packet induction and exhaustive small subset checks")


def cap_m_witness():
    nodes = (Fraction(1, 4), Fraction(3, 8), Fraction(1, 2))
    # Recover the three derivative coefficients by Lagrange interpolation.
    coefficient_bounds = [Fraction(0)] * 3
    for i, node in enumerate(nodes):
        a, b = [other for j, other in enumerate(nodes) if i != j]
        difference = (node - a) * (node - b)
        numerator = (a * b, -a - b, 1)
        for j, coefficient in enumerate(numerator):
            reciprocal = Fraction(difference.denominator,
                                  (j + 1) * difference.numerator)
            coefficient_bounds[j] += abs(coefficient * reciprocal)
    assert max(coefficient_bounds) <= 128
    print("J cap-M polynomial derivative witness with exact interpolation")


def main():
    audit()
    discrepancy()
    periodic_controls()
    tail_certificate()
    short_gap_tests()
    signed_coupling()
    octal_packets()
    cap_m_witness()


if __name__ == "__main__":
    main()
