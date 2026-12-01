#!/usr/bin/env python3
"""Exact finite checks for the Phase 36 reciprocal and cap-two note."""

from fractions import Fraction
from itertools import combinations_with_replacement

from phase34_reciprocal_modular import recip_coeff


def stoneham_checks():
    numerator = 1
    t = 3
    packets = 0
    for k in range(1, 8):
        power = 1 << (2 * t)
        v = 3 * power * numerator
        q = v + 1
        for h in (1, 2, 3, 7, 31):
            start = (h * 3 * t << (6 * t)) % q
            residues = set()
            for _ in range(6 * t):
                assert start not in residues
                residues.add(start)
                start = 2 * start % q
            for exponent in (1, 2, 3):
                modulus = q**exponent
                assert (modulus * (h * (exponent * v - 1)) + h) % power**2 == 0
            packets += 1
        if k >= 2:
            a = (t // 9) * (v * v - v + 1)
            cubic_modulus = numerator**3
            prefix_start = Fraction(3 * t << (6 * t), q)
            assert Fraction(a, cubic_modulus) - prefix_start == Fraction(
                t // 9, q * cubic_modulus
            )
            assert (q * a - t // 9) % cubic_modulus == 0
            d = numerator**2
            coherent_start = a % d
            assert 0 < coherent_start < d
            assert coherent_start % numerator == a % numerator != 0
            coherent_length = max(0, numerator.bit_length() - t.bit_length() - 2)
            if coherent_length:
                assert ((1 << coherent_length) * coherent_start * t) < cubic_modulus
        numerator, t = q, 3 * t
    return packets


def pentagonal_square(limit):
    terms = [(0, 1)]
    i = 1
    while i * (3 * i - 1) // 2 <= limit:
        sign = (-1) ** (i % 2)
        terms.extend((i * (3 * i + side) // 2, sign) for side in (-1, 1))
        i += 1
    coefficients = [0] * (limit + 1)
    for (a, left), (b, right) in combinations_with_replacement(terms, 2):
        if a + b <= limit:
            coefficients[a + b] += (1 if a == b else 2) * left * right
    return coefficients


def euler_checks():
    limits = (20_000, 100_000, 1_000_000)
    coefficients = pentagonal_square(limits[-1])
    direct = [1] + [0] * 256
    for j in range(1, 257):
        for _ in range(2):
            for n in range(256, j - 1, -1):
                direct[n] -= direct[n - j]
    assert coefficients[:257] == direct
    rows = []
    for limit in limits:
        endpoints = [m for m in range(1, limit + 1) if coefficients[m]]
        size = len(endpoints)
        h = limit * 10**11 // (size * 217_722_061_865)
        assert h == limit * 10**11 // (size * 217_722_061_862)
        gaps = {1: [], -1: []}
        previous = 0
        for m in endpoints:
            sign = 1 if coefficients[m] > 0 else -1
            gaps[sign].append(m - previous)
            previous = m
        masses = [sum(gaps[s]) for s in (1, -1)]
        assert sum(masses) == endpoints[-1]
        excesses = [sum(max(0, g - h) for g in gaps[s]) for s in (1, -1)]
        for sign, excess in zip((1, -1), excesses):
            histogram = [0] * (max(gaps[sign]) + 1)
            for g in gaps[sign]:
                histogram[g] += 1
            tail_count = 0
            layer_sum = 0
            for g in range(len(histogram) - 1, h, -1):
                tail_count += histogram[g]
                layer_sum += tail_count
            assert excess == layer_sum
        long_counts = [sum(g * size > limit for g in gaps[s]) for s in (1, -1)]
        rows.append((limit, size, h, *masses, *excesses, *long_counts))
    return rows


def valuation_three(n):
    valuation = 0
    while n % 3 == 0:
        n //= 3
        valuation += 1
    return valuation


def cubic_events(scale, precision):
    limit = 36 * 27**scale
    values = []
    x = 1
    while x**3 + 2 <= limit:
        values.append((x**3, valuation_three(x)))
        x += 1
    events = {}
    modulus = 3**precision
    for i, (x3, vx) in enumerate(values):
        if 3 * x3 > limit:
            break
        for j in range(i, len(values)):
            y3, vy = values[j]
            if x3 + 2 * y3 > limit:
                break
            for k in range(j, len(values)):
                z3, vz = values[k]
                degree = x3 + y3 + z3
                if degree > limit:
                    break
                multiplicity = 1 if i == k else 3 if i == j or j == k else 6
                exponent = 3 * scale - vx - vy - vz
                if exponent < 0:
                    assert exponent == -1 and multiplicity % 3 == 0
                    multiplicity //= 3
                    exponent = 0
                if exponent < precision:
                    events[degree] = (events.get(degree, 0) + multiplicity * 3**exponent) % modulus
    return {degree: residue for degree, residue in events.items() if residue}


def cubic_checks():
    exact = {}
    for x in range(1, 10):
        for y in range(1, 10):
            for z in range(1, 10):
                degree = x**3 + y**3 + z**3
                if degree <= 972:
                    value = Fraction(27, 3 ** valuation_three(x * y * z))
                    exact[degree] = exact.get(degree, 0) + value
    assert all(value.denominator == 1 for value in exact.values())
    assert cubic_events(1, 3) == {
        degree: int(value) % 27 for degree, value in exact.items() if int(value) % 27
    }
    events = cubic_events(4, 3)
    assert len(events) == 57
    assert all(m % 27**3 == 0 for m, r in events.items() if r % 9)
    assert {m // 27**3: r % 9 for m, r in events.items() if r % 9} == {
        81: 1, 270: 3, 459: 3, 648: 1, 757: 6, 764: 6,
        783: 1, 820: 6, 881: 6, 946: 6, 953: 6, 972: 2,
    }
    running = 0
    capped_profile = []
    current = 3
    for m, value in sorted(events.items()):
        running = (running + value) % 27
        depth_drop = valuation_three(running) if running else 3
        if depth_drop != current:
            capped_profile.append((Fraction(m, 27**3), depth_drop))
            current = depth_drop
    assert capped_profile == [
        (55, 2), (81, 0), (783, 1), (820, 2), (855, 3), (857, 2),
        (Fraction(23156, 27), 3), (862, 2), (881, 1), (953, 2),
        (Fraction(25858, 27), 3), (Fraction(26027, 27), 2), (972, 0),
    ]
    return len(events), capped_profile


def nearest_representative(target, residue, modulus):
    quotient = (target - residue) / modulus
    return residue + modulus * ((quotient + Fraction(1, 2)) // 1)


def lambert_model_checks():
    start = 24
    reciprocal = recip_coeff(80)
    coefficients = [0] + [
        -sum(3 ** (r - d) * reciprocal[d] for d in range(1, r + 1)
             if r % d == 0 and (r // d) % 3 != 0)
        for r in range(1, 81)
    ]
    for target in (Fraction(1, 7 * 4**start), Fraction(-1, 9 * 4**start)):
        residual = target
        for r in range(start + 1, 81, 2):
            first_modulus = 5 * 3 ** (2 * r // 3 + 4)
            second_modulus = 5 * 3 ** (2 * (r + 1) // 3 + 4)
            first_residue = coefficients[r] % first_modulus
            second_residue = coefficients[r + 1] % second_modulus
            forced = 3 ** (r + 1) - (3 ** (r + 1) - second_residue) % second_modulus
            assert 2 * forced >= 3 ** (r + 1)
            needed = (residual - Fraction(forced, 12 ** (r + 1))) * 12**r
            first = nearest_representative(needed, first_residue, first_modulus)
            assert abs(first) <= 3**r
            assert first % first_modulus == first_residue
            assert forced % second_modulus == second_residue
            residual -= Fraction(first, 12**r) + Fraction(forced, 12 ** (r + 1))
            assert abs(residual) <= Fraction(1, 6 * 4 ** (r + 1))


def window_checks():
    # Check that shell blocks and the root blocks cover every aligned block.
    coverage_checks = 0
    for j in range(1, 11):
        horizon = 1 << j
        for k in range(j + 1):
            length = 1 << k
            for start in range(0, horizon, length):
                if start:
                    shell = start.bit_length()
                    assert (1 << (shell - 1)) <= start < start + length <= (1 << shell)
                    assert k < shell <= j
                coverage_checks += 1

    # For an interval on the circle, compare the shifted radix grid average
    # with its Haar mean, including a nonprimitive projection row.
    grid_checks = 0
    for b in (2, 3, 5):
        for depth in range(1, 5):
            radix = b**depth
            for row in (-6, -1, 2, 5):
                for shift in (Fraction(0), Fraction(5, 11), Fraction(2, 3)):
                    for lower, width in ((Fraction(5, 7), Fraction(2, 5)),
                                         (Fraction(1, 9), Fraction(1, 3))):
                        count = sum(
                            (row * Fraction(i, radix) + shift - lower) % 1 < width
                            for i in range(radix)
                        )
                        assert abs(Fraction(count, radix) - width) <= Fraction(abs(row), radix)
                        grid_checks += 1
    return coverage_checks, grid_checks


def reverse_martingale_checks():
    checks = 0
    for b in (2, 3, 5):
        depth = 5
        states = b**depth
        window = (0, 2, 3)
        counts = [
            sum((b**n * Fraction(a, states) + Fraction(n, b**(depth - n))) % 1
                < Fraction(1, b) for n in window)
            for a in range(states)
        ]
        mean = Fraction(sum(counts), states)
        previous = [Fraction(value) - mean for value in counts]
        for i in range(1, depth + 1):
            period = b ** (depth - i)
            current = []
            for suffix in range(period):
                group = previous[suffix::period]
                conditional = sum(group) / len(group)
                assert sum(value - conditional for value in group) == 0
                index = i - 1
                bound = Fraction(3) if index <= max(window) else Fraction(
                    3, b ** (index - max(window))
                )
                assert all(abs(value - conditional) <= bound for value in group)
                current.append(conditional)
                checks += 1
            previous = current * (states // period)
        assert all(value == 0 for value in previous)
    return checks


def main():
    print("Stoneham distinct-residue packets:", stoneham_checks())
    for row in euler_checks():
        print("Euler (N, S, H, W+, W-, excess+, excess-, long+, long-):", *row)
    count, profile = cubic_checks()
    print("Cubic mod-27 event count:", count)
    print("Cubic capped drop profile:", ", ".join(f"{m}:{d}" for m, d in profile))
    lambert_model_checks()
    coverage, grids = window_checks()
    print("Lambert residue models: 56 exact two-coefficient steps")
    print("Cap-two shell and digit-grid checks:", coverage, grids)
    print("Cap-two reverse conditional-mean checks:", reverse_martingale_checks())


if __name__ == "__main__":
    main()
