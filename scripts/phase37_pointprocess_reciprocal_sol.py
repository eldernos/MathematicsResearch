#!/usr/bin/env python3
"""Exact finite checks for the Phase 37 arrival and reciprocal arguments."""

import ast
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, gcd
from pathlib import Path


def floor(value):
    return value.numerator // value.denominator


def check_isolation():
    checks = 0
    for size in range(1, 8):
        for signs in product((-1, 1), repeat=size):
            for depth in range(size):
                estimate = sum(
                    sign * sum((-1) ** r * comb(i, r) for r in range(depth + 1))
                    for i, sign in enumerate(signs)
                )
                assert abs(estimate - signs[0]) <= comb(size, depth + 2)
                checks += 1
    return checks


def check_words_and_residues():
    checks = 0
    for base in range(2, 12):
        modulus = base - 1
        for length in range(1, 5):
            for head in range(modulus):
                for sign in (-1, 1):
                    tail = Fraction(sign, 2 * base**length)
                    number = (head + tail) / modulus
                    fraction = number - floor(number)
                    digit = head if head or sign == 1 else base - 1
                    word = digit * (base**length - 1) // modulus
                    assert floor(base**length * fraction) == word
                    checks += 1
        if modulus > 1:
            assert -(base - 2) % modulus == 1
    return checks


def check_bundle_words():
    checks = 0
    for base in range(2, 6):
        for size in range(2, 6):
            omitted = (base - 1,) * size
            for length in range(1, size + 1):
                for offset in range(size):
                    counts = Counter()
                    for bundle in product(range(base), repeat=size):
                        doubled = bundle + bundle
                        counts[doubled[offset:offset + length]] += 1
                    assert len(counts) == base**length
                    assert set(counts.values()) == {base ** (size - length)}
                    counts[omitted[:length]] -= 1
                    assert sum(counts.values()) == base**size - 1
                    for count in counts.values():
                        probability = Fraction(count, base**size - 1)
                        assert abs(probability - Fraction(1, base**length)) <= Fraction(1, base**size)
                    checks += 1
    return checks


def chi_pair(left, right):
    a, b = left
    c, d = right
    return a * c - b * d, a * d + b * c - b * d


def cubic_factor(phase, exponent):
    powers = ((1, 0), (0, 1), (-1, -1))
    terms = [powers[phase * i % 3] for i in range(exponent + 1)]
    return sum(a for a, _ in terms), sum(b for _, b in terms)


def check_cubic_parity():
    units = ((1, 0), (1, 1), (0, 1), (-1, 0), (-1, -1), (0, -1))
    checks = 0
    for phases in product((1, 2), repeat=3):
        for exponents in product(range(6), repeat=3):
            value = (1, 0)
            for phase, exponent in zip(phases, exponents):
                value = chi_pair(value, cubic_factor(phase, exponent))
            if 2 in (exponent % 3 for exponent in exponents):
                assert value == (0, 0)
            else:
                residue = sum(p * e for p, e in zip(phases, exponents)) % 3
                parity = (-1) ** sum(e % 3 == 1 for e in exponents)
                a, b = units[-2 * residue % 6]
                assert value == (parity * a, parity * b)
            checks += 1
    return checks


def check_stoneham_lifts():
    checks = 0
    collisions = 0
    numerator, t = 1, 3
    for _ in range(4):
        v = 3 * 2 ** (2 * t) * numerator
        q = v + 1
        if t >= 9:
            modulus = numerator**3
            start = (t // 9) * (v * v - v + 1)
            step = numerator**2
            assert Fraction(start, modulus) - Fraction(3 * t * 2 ** (6 * t), q) == (
                Fraction(t // 9, q * modulus)
            )
            a = Fraction(numerator, t * 2**t)
            eps = Fraction(1, 3 * t * 2 ** (3 * t))
            shadow = Fraction(start, modulus * 2 ** (3 * t))
            assert (a + eps) * shadow - 1 == (eps / a) ** 3
            for prefix in (t, 3 * t, 6 * t):
                residues = [(3 * t * 2 ** (6 * t + j)) % q for j in range(prefix)]
                for depth in (1, 2, 4):
                    width = 2**depth
                    labels = [r * width // q for r in residues]
                    counts = Counter(labels)
                    mean = Fraction(prefix, width)
                    excess = sum((counts[label] - mean) ** 2 for label in range(width))
                    equal_pairs = sum(left == right for left, right in product(labels, repeat=2))
                    assert equal_pairs == Fraction(prefix**2, width) + excess
                    collisions += 1
            for width_depth in (1, t // 2, t - 2):
                width = Fraction(1, 2**width_depth)
                depth = width_depth + 2
                for left in (Fraction(1, 13), Fraction(2, 9), Fraction(1, 3)):
                    dyadic_left = Fraction(floor(left * 2**depth) + 1, 2**depth)
                    target_bits = (numerator.bit_length() - 1) - depth
                    if target_bits < 1:
                        continue
                    end = dyadic_left + Fraction(1, 2 ** (depth + target_bits))
                    assert left < dyadic_left < end < left + width
                    a0 = start % step
                    lift = a0 + step * (floor((dyadic_left * modulus - a0) / step) + 1)
                    y = Fraction(lift, modulus)
                    assert dyadic_left < y < end
                    assert gcd(lift, modulus) == 1
                    for j in range(target_bits):
                        phase = 2 ** (depth + j) * y
                        assert phase - floor(phase) < Fraction(1, 2 ** (target_bits - j))
                    checks += 1
        numerator, t = q, 3 * t
    return checks, collisions


def cube_table(limit):
    cubes = [0]
    valuations = [0]
    while len(cubes) ** 3 < limit:
        n = len(cubes)
        cubes.append(n**3)
        valuations.append(0 if n % 3 else 1 + valuations[n // 3])
    scale = 3 ** (3 * max(valuations))
    values = [0] * (limit + 1)
    for x in range(1, len(cubes)):
        if 3 * cubes[x] > limit:
            break
        for y in range(x, len(cubes)):
            head = cubes[x] + cubes[y]
            if head + cubes[y] > limit:
                break
            weight = scale // 3 ** (valuations[x] + valuations[y])
            for z in range(y, len(cubes)):
                degree = head + cubes[z]
                if degree > limit:
                    break
                multiplicity = 1 if x == z else 3 if x == y or y == z else 6
                values[degree] += multiplicity * (weight // 3**valuations[z])
    return cubes, valuations, scale, values


def check_cube_gap():
    limit = 1_000_000
    cubes, valuations, scale, values = cube_table(limit)
    end = 0
    residue = 0
    best = Fraction(0)
    for degree, value in enumerate(values):
        if value == 0:
            continue
        gap = degree - end
        if end > 0 and gap >= 10:
            reduced = scale // gcd(scale, residue)
            reciprocal_bound = Fraction(9 * 4**gap, reduced * (12 * degree + 4))
            if reciprocal_bound > best:
                best = reciprocal_bound
                start, next_degree, depth_den = end, degree, reduced
                saved_residue = residue
        residue = (pow(4, gap, scale) * residue + value) % scale
        end = degree
    assert best > 10**24
    through = next_degree + 64
    assert through <= limit
    denominator = scale * 4 ** (through - start)
    scaled_tail = sum(
        values[n] * 4 ** (through - n) for n in range(start + 1, through + 1)
    )
    bound = Fraction(scaled_tail, denominator) + Fraction(
        12 * (through + 1) + 4, 9 * 4 ** (through + 1 - start)
    )
    assert 0 < Fraction(scaled_tail, denominator) < bound
    assert (start, next_degree) == (max(i for i in range(next_degree) if values[i]), next_degree)
    cube_indices = {value: i for i, value in enumerate(cubes) if i}
    for degree in range(start - 1, next_degree + 2):
        independently_scaled = 0
        for x, y in product(range(1, len(cubes)), repeat=2):
            z = cube_indices.get(degree - cubes[x] - cubes[y])
            if z:
                independently_scaled += scale // 3 ** (valuations[x] + valuations[y] + valuations[z])
        assert independently_scaled == values[degree]
    assert saved_residue == sum(
        value * pow(4, start - i, scale) for i, value in enumerate(values[:start + 1]) if value
    ) % scale
    cutoff = floor(1 / (depth_den * bound))
    assert (start, next_degree, depth_den) == (752805, 752905, 19683)
    assert cutoff == 13600586798161131821594042829095259751157187732967879822
    return start, next_degree, depth_den, cutoff


def main():
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    assert all(
        not isinstance(node, ast.Constant) or not isinstance(node.value, (float, complex))
        for node in ast.walk(tree)
    )
    print("Signed isolation identities:", check_isolation())
    print("Canonical words and packet residues:", check_words_and_residues())
    print("Cyclic bundle word distributions:", check_bundle_words())
    print("Cubic phase parity profiles:", check_cubic_parity())
    lifts, collisions = check_stoneham_lifts()
    print("Localized Stoneham lifts:", lifts)
    print("Stoneham word collision identities:", collisions)
    print("Cubic gap start, next support, depth denominator, excluded denominator cutoff:")
    print(*check_cube_gap())


if __name__ == "__main__":
    main()
