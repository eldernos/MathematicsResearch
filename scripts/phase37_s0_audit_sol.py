#!/usr/bin/env python3
"""Independent exact finite checks for the Phase 37 Stage 0 audit.

The asymptotic Fourier, entropy and sparse-support arguments are in the audit
report. This script uses integer arithmetic and Fraction throughout and does
not import the Phase 36 replay.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm


def order(base, modulus):
    assert gcd(base, modulus) == 1
    power = base % modulus
    length = 1
    while power != 1:
        power = power * base % modulus
        length += 1
    return length


def odds(x):
    return x / (1 - x)


def cutoff_extrema(p, start, resonant):
    mass = F(len(resonant), p - 1)
    dimensions = []
    for cell in range(start, p * start + 1):
        dimensions.append(1 - mass / cell)
        mass += cell in resonant
    return min(dimensions), max(dimensions)


def check_cyclic_patterns():
    patterns = equalities = 0
    for p, start in ((3, 2), (3, 3), (3, 4), (5, 2), (5, 3), (7, 2)):
        cells = range(start, p * start)
        for flags in product((False, True), repeat=len(cells)):
            if not any(flags) or all(flags):
                continue
            resonant = {cell for cell, flag in zip(cells, flags) if flag}
            runs = sum(flag and not flags[j - 1] for j, flag in enumerate(flags))
            alpha, beta = cutoff_extrema(p, start, resonant)
            assert 0 < alpha < beta < 1
            ratio = odds(beta) / odds(alpha)
            assert ratio <= p and (ratio == p) == (runs == 1)
            patterns += 1
            equalities += ratio == p
    assert (patterns, equalities) == (8772, 418)
    print(f"Cyclic equality biconditional: {patterns} patterns, {equalities} equalities")


def depth(p, exponent, cell):
    j = 0
    while exponent * p ** (j + 1) <= cell:
        j += 1
    return j


def realize_and_check(p, b, alpha, beta, last_sign):
    low, high = 1 - beta, 1 - alpha
    ratio = odds(beta) / odds(alpha)
    assert 1 < ratio <= p
    runs = []
    mass = F(1)
    while mass < p:
        new_mass = min(mass * ratio, p)
        left = mass / low
        runs.append((left, left + new_mass - mass))
        mass = new_mass

    radix_order = order(b, p)
    endpoints = [endpoint for run in runs for endpoint in run]
    scale = p * radix_order * lcm(*(endpoint.denominator for endpoint in endpoints))
    exponents = [int(endpoint * scale / p) for endpoint in endpoints]
    start = exponents[-1]
    assert start < p * exponents[0] and all(m % radix_order == 0 for m in exponents)
    switches = [start, *(p * m for m in exponents)]
    assert all(left < right for left, right in zip(switches, switches[1:]))

    sign_parameter = -last_sign
    partial = [0]
    tail_signs = [(-1) ** i for i in range(len(runs) - 1)] + [last_sign]
    for tail_sign in tail_signs:
        partial.append(p * sign_parameter)
        partial.append(p * sign_parameter + tail_sign)
    assert partial[-1] == (p - 1) * sign_parameter
    weights = [right - left for left, right in zip(partial, partial[1:])]
    assert all(weights)

    resonant_length = sum(switches[j + 1] - switches[j] for j in range(1, len(weights), 2))
    assert resonant_length == (p - 1) * scale
    count = F(resonant_length, p - 1)
    dimensions = [1 - count / start]
    for j, (left, right) in enumerate(zip(switches, switches[1:])):
        depths = [depth(p, m, left) for m in exponents]
        assert depths == [depth(p, m, right - 1) for m in exponents]
        value = sum(F(weight, p**d) for weight, d in zip(weights, depths))
        assert (value == 0) == (j % 2 == 1)
        if value == 0:
            next_exponent, next_weight = min(
                (m * p ** (d + 1), weight)
                for m, d, weight in zip(exponents, depths, weights)
            )
            assert next_exponent == right and next_weight * tail_signs[j // 2] > 0
            count += right - left
        dimensions.append(1 - count / right)
    assert (min(dimensions), max(dimensions)) == (alpha, beta)
    assert (len(runs) == 1) == (ratio == p)
    return len(runs)


def check_realizations():
    cases = 0
    for p, b in ((3, 2), (3, 4), (5, 2), (5, 6), (7, 3), (11, 2)):
        for alpha in (F(1, 4), F(2, 5), F(1, 2), F(5, 7), F(8, 9)):
            for ratio in (F(p), F(p + 1, 2), F(7, 6)):
                beta_odds = ratio * odds(alpha)
                beta = beta_odds / (1 + beta_odds)
                for sign in (-1, 1):
                    realize_and_check(p, b, alpha, beta, sign)
                    cases += 1
    assert realize_and_check(3, 2, F(1, 100), F(1, 99), 1) > 50
    print(f"Rational realization: {cases} signed cases and one case with over 50 runs")


def completed(p, b, weights, cell, scale):
    n = cell * p**scale
    terms = [F((p - 1) * c * b ** (n - m * p**j), p**j)
             for m, c in weights.items() for j in range(scale + depth(p, m, cell) + 1)]
    return sum(terms, F(0))


def tail_enclosure(p, b, weights, n, scale, cell):
    """Keep two terms per exponent and bound the remainder geometrically."""
    visible = F(0)
    radius = F(0)
    for m, c in weights.items():
        j = scale + depth(p, m, cell) + 1
        for index in (j, j + 1):
            visible += F((p - 1) * c, p**index * b ** (m * p**index - n))
        radius += F(abs(c) * p, p ** (j + 2) * b ** (m * p ** (j + 2) - n))
    return visible - radius, visible + radius


def check_signed_cells_and_crt():
    for scale in (2, 3):
        for sign, cell in product((-1, 1), range(3, 6)):
            weights = {1: 3 * sign, 2: sign}
            prefix = completed(3, 2, weights, cell, scale)
            assert prefix.denominator == 1 and prefix.numerator % 2 == 0
            for i in range(3**scale):
                lo, hi = tail_enclosure(3, 2, weights, cell * 3**scale + i, scale, cell)
                if sign > 0:
                    assert 0 < lo <= hi < F(1, 8)
                else:
                    assert -F(1, 8) < lo <= hi < 0

    # Modulo 4 the boundary term survives, but its seed 1/2 is preperiodic.
    for k in (2, 3, 4):
        assert [completed(3, 2, {1: 3, 2: 1}, u, k) % 4 for u in range(3, 6)] == [2, 0, 0]

    prefix = completed(3, 2, {1: 3, 2: 1}, 2, 1)
    assert prefix == F(722, 3)
    assert (prefix - prefix % 1) / 13 == F(240, 13)
    cases = 0
    for scale, a in product(range(3, 6), (0, 1, 2)):
        p, b, u, valuation, h, d0, shift = 3, 2, 2, 2, -3, 20, F(7, 72)
        prefix = completed(p, b, {1: -27, 2: -9}, u, scale)
        full = prefix * p**scale
        assert full.denominator == 1 and full.numerator < 0
        modulus = p**scale
        lift = pow(b, -modulus, modulus)
        cell_value = -27 * lift - 9 * lift**2
        assert (full.numerator + pow(b, u * modulus, modulus) * cell_value) % modulus == 0
        numerator, remainder = divmod(full.numerator, p**valuation)
        assert remainder == 0 and gcd(numerator, p) == 1
        q = p ** (scale + a - valuation)
        A = pow(d0, -1, q)
        D = (1 - d0 * A) // q
        assert d0 * A + q * D == 1 and gcd(A * numerator, p) == 1

        period = lcm(order(b, 5), order(b, 9))
        for i in range(p**scale):
            start = u * p**scale
            phase = F(h * D * numerator * b**i, d0) + shift * b ** (start + i)
            expected = h * prefix * b**i / (d0 * p**a) + shift * b ** (start + i)
            assert expected == F(h * A * numerator * b**i, q) + phase
            if i >= 2:
                later = F(h * D * numerator * b ** (i + period), d0) + shift * b ** (start + i + period)
                assert (later - phase).denominator == 1
            cases += 1
    print(f"Signed tails, prefix integrality and full-numerator CRT: {cases} affine phases")


def padic_resonant_residue(p, b, weights, cell, k, a):
    depths = {m: depth(p, m, cell) for m in weights}
    precision = k + max(depths.values()) + a
    modulus = p**precision
    lift = pow(b, -modulus, modulus)
    residue = 0
    for m, c in weights.items():
        root_power = pow(lift, m, modulus)
        term = p * root_power
        for j in range(k + depths[m] + 1):
            power = pow(b, -m * p**j, modulus)
            quotient, remainder = divmod(power - root_power, p**j)
            assert remainder == 0
            term += (p - 1) * quotient
        residue += c * term
    return residue * pow(b, cell * p**k, p**a) % p**a


def check_resonant_prime_power_divisors():
    for weights, cell, a in product(({1: 3, 2: 1}, {1: -3, 2: -1}), range(3, 6), (1, 2, 3)):
        for k in range(4):
            expected = completed(3, 2, weights, cell, k) % 3**a
            assert padic_resonant_residue(3, 2, weights, cell, k, a) == expected
        for k in (a, a + 1, a + 5):
            assert padic_resonant_residue(3, 2, weights, cell, k, a) == padic_resonant_residue(
                3, 2, weights, cell, k + 3**a, a
            )
    print("Resonant p-power divisor: exact low-scale residues and eventual period instances")


def check_witness():
    states = []
    left = right = 0
    a = e = 1
    for _ in range(8):
        left = (left + a * pow(2, -e, 13)) % 13
        right = (right + a * pow(2, -2 * e, 13)) % 13
        states.append((left, right, a, e))
        a, e = (9 * a) % 13, (3 * e) % 12
    assert states[1] == states[7] and len(set(states[1:7])) == 6
    indices = {pow(2, j, 13): j for j in range(order(2, 13))}
    rows = []
    for k in range(1, 7):
        exponent_mod_12 = states[k][3]
        residue = (3 * states[k + 1][0] + states[k][1]) % 13
        row = tuple((2 * pow(2, u * exponent_mod_12, 13) * residue) % 13 for u in range(3, 6))
        assert all(row)
        if k <= 3:
            assert row == tuple(completed(3, 2, {1: 3, 2: 1}, u, k) % 13 for u in range(3, 6))
        assert {(indices[r] + u) % 2 for u, r in zip(range(3, 6), row)} == {int(k % 3 == 0)}
        rows.append(row)

    cycle = format((2**12 - 1) // 13, "012b")
    assert cycle == "000100111011" and len(indices) == 12
    doubled = cycle * 2
    for width in (1, 2):
        assert set(Counter(doubled[j:j + width] for j in range(12)).values()) == {12 // 2**width}
    triples = Counter(doubled[j:j + 3] for j in range(12))
    assert len(triples) == 8
    assert {word for word, count in triples.items() if count == 1} == {"000", "010", "101", "111"}
    assert [sum(doubled[j:j + 2] == "00" for j in range(parity, 12, 2)) for parity in (0, 1)] == [2, 1]
    assert cutoff_extrema(3, 2, {3, 4, 5}) == (F(1, 4), F(1, 2))
    assert F(1, 8) - F(3, 4) / 24 == F(3, 32)
    assert F(1, 8) - F(1, 2) / 24 == F(5, 48)

    aligned = []
    for phase in (0, 1, 2):
        odd_mass = F(1, 2 * 3**phase) / (1 - F(1, 27))
        aligned.append(F(1, 4) + (F(3, 4) - 2 * odd_mass) / 12)
    assert aligned == [F(47, 208), F(59, 208), F(63, 208)]
    print(f"U/13: six residue rows {rows}; aligned base-4 zero frequencies {aligned}")


def check_multi_atom_cutoffs():
    rows = []
    running = 0
    for k in range(8):
        phase = pow(7, k, 4)
        running += pow(7, -k, 5) * sum(pow(2, -m * phase, 5) for m in range(1, 4))
        running %= 5
        rows.append(tuple((running * pow(2, u * phase, 5)) % 5 for u in range(3, 7)))
    assert rows[:4] == rows[4:] == [(2, 4, 3, 1), (2, 1, 3, 4), (1, 2, 4, 3), (0, 0, 0, 0)]
    masses = [F(4, 7 ** (phase + 1)) / (1 - F(1, 7**4)) for phase in range(4)]
    assert len(set(masses)) == 4 and all(0 < mass < F(2, 3) for mass in masses)
    for k in range(4, 12):
        count = sum(4 * 7**j for j in range(k + 1) if j % 4 == 3)
        phase = (k - 3) % 4
        assert masses[phase] - F(count, 7 ** (k + 1)) == masses[phase] * F(1, 7 ** (k + 1 - phase))
    print("Multi-atom cutoff: four distinct exact limiting weights and preperiodic seed checked")


def block_values(b, m, g, start, length):
    cuts = {F(0), F(1)}
    for j in range(m):
        dilation = b**j
        for i in range(dilation):
            cuts.update(((i + end) / dilation - g) % 1 for end in (start, start + length))
    endpoints = sorted(cuts)
    widths, values = [], []
    for lo, hi in zip(endpoints, endpoints[1:]):
        u = (lo + hi) / 2
        visits = sum(((b**j * (u + g) - start) % 1) < length for j in range(m))
        widths.append(hi - lo)
        values.append(F(visits, m) - length)
    return widths, values


def circle_distance(x, y):
    return min((x - y) % 1, (y - x) % 1)


def check_grid_bound():
    cases = 0
    for b, m, g, start in product((2, 3, 4), range(1, 6), (F(0), F(2, 7)), (F(1, 11), F(5, 6))):
        widths, values = block_values(b, m, g, start, F(5, 9))
        assert sum(w * v for w, v in zip(widths, values)) == 0
        assert sum(w * v**2 for w, v in zip(widths, values)) <= (F(1, 4) + F(4, b - 1)) / m
        assert sum(abs(v - values[j - 1]) for j, v in enumerate(values)) <= F(2 * (b**m - 1), (b - 1) * m)
        cases += 1
    for m in range(1, 9):
        widths, values = block_values(2, m, F(0), F(0), F(1, 2))
        assert sum(w * v**2 for w, v in zip(widths, values)) == F(1, 4 * m)

    grid = {F(j, 7) for j in (1, 2, 4)}
    gap = min(circle_distance(g, h) for g in grid for h in grid if g != h)
    assert gap == F(1, 7)
    epsilon = gap / 4
    for j in range(1001):
        points = [F(j * 2**k, 1001) % 1 for k in range(5)]
        matched = [min(grid, key=lambda g: circle_distance(point, g)) for point in points]
        if all(circle_distance(point, g) <= epsilon for point, g in zip(points, matched)):
            assert matched == [matched[0] * 2**k % 1 for k in range(5)]
    print(f"Grid bound: {cases} exact block integrals and a non-grid invariant orbit")


def check_sparse_and_floor():
    # Inclusion of a term at the far endpoint does not invalidate the tail bound.
    exponent, n, r = 91, 77, 14
    assert exponent == n + r and F(27, 2**r) < F(1, 500)
    for k in range(1, 7):
        for word in range(2**k):
            a = 2 ** (k + 2) + 4 * word + 1
            i = (a - 1) // 2
            assert i % 2 == 0 and i > k + 2
            assert 2 * (2 * i + 3) < 2 ** (i + 1)
            assert F(a, 2 ** (k + 2)) % 1 == F(4 * word + 1, 2 ** (k + 2))

    # The old orbit-cardinality bound would give 26 points in this example.
    d_gamma, q = 8191, 13
    residue = F(1, q) + F(1, d_gamma)
    support_size = order(2, residue.denominator)
    assert support_size == 156 and residue.denominator == lcm(q, d_gamma)
    assert 2 * lcm(q, order(2, d_gamma)) == 26 < support_size
    scale = 1
    while 2**scale <= 2 * lcm(q, d_gamma):
        scale += 1
    support = [residue * 2**j % 1 for j in range(support_size)]
    weight = F(2, 5)
    floors = []
    for length in range(1, scale + 1):
        bins = Counter(int(point * 2**length) for point in support)
        count = min(bins.values()) if len(bins) == 2**length else 0
        floors.append(weight + F((1 - weight) * count * 2**length, support_size))
    assert floors[-1] == weight and all(a >= b for a, b in zip(floors, floors[1:]))

    slopes = F(1, 3) * F(1, 3)
    assert slopes.denominator == 9 > lcm(3, 3)
    for j, (delay, turn) in enumerate(((2, 0), (6, 24), (10, 728))):
        for source in (F(1092, 8192), F(1093, 8192)):
            image = 2**delay * (source + j) / 3 - turn
            assert F(1, 8) < F(17, 128) <= image <= F(31, 128) < F(1, 4)
        assert delay + 3 <= 13
    print("Sparse-tail margins, corrected floor denominator, and length-13 affine endpoints verified")


if __name__ == "__main__":
    check_cyclic_patterns()
    check_realizations()
    check_signed_cells_and_crt()
    check_resonant_prime_power_divisors()
    check_witness()
    check_multi_atom_cutoffs()
    check_grid_bound()
    check_sparse_and_floor()
