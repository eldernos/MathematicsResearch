#!/usr/bin/env python3
"""Exact controls for the Phase 34 many-source proof."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import comb, factorial, isqrt, lcm, prod


def exp_lower(argument):
    return sum(argument**order / factorial(order) for order in range(31))


def numerical_budgets():
    gamma = Fraction(1001, 999)
    assert Fraction(1, 5) + Fraction(16 * 13 + 4, 22 * 13) < 1
    assert Fraction(1, 10) + Fraction(8 * 13 + 4, 22 * 13) + Fraction(1, 2) < 1
    assert 1 - Fraction(10, 22) == Fraction(6, 11)

    ratio = Fraction(9, 16)
    gap = (3 * ratio**4)**13 / (1 - ratio**2)
    assert gap < Fraction(1, 2000)
    assert gap / (1 - gap) < Fraction(1, 1000)

    assert exp_lower(Fraction(497, 100)) > 143
    pair_mean = 1 + gamma * Fraction(497, 100)
    assert pair_mean < Fraction(598, 100) < 6
    assert Fraction(999, 1000) * Fraction(6, 11) * (1 - pair_mean / 6) > Fraction(1, 800)

    assert exp_lower(Fraction(29, 5)) > 330
    assert 1 + gamma * Fraction(29, 5) < Fraction(682, 100) < 7
    assert sum(index // 2 for index in range(30)) == 30 * 7

    assert exp_lower(Fraction(6)) > 396
    assert 1 + gamma * (6 + Fraction(11, 6)) < Fraction(885, 100) < 9
    assert sum((index + 1) // 2 for index in range(36)) == 36 * 9

    assert exp_lower(Fraction(1339, 1000)) > Fraction(100, 27)
    assert (Fraction(339116, 10**6) + Fraction(27, 100)) / 2 < Fraction(305, 1000)


def overlap_controls():
    checks = 0
    for size in range(1, 8):
        for order in range(1, size + 1):
            tuples = [set(items) for items in combinations(range(size), order)]
            histogram = Counter(len(left | right) for left, right in product(tuples, repeat=2))
            for extra in range(order + 1):
                union = order + extra
                if union <= size:
                    expected = comb(size, union) * comb(union, order - extra) * comb(2 * extra, extra)
                    assert histogram[union] == expected
                    assert Fraction(expected, factorial(size) // factorial(size - union)) == Fraction(
                        1, factorial(order - extra) * factorial(extra)**2
                    )
                    checks += 1
    return checks


def packing_controls():
    checks = 0
    for size in range(9):
        for residuals in combinations_with_replacement(range(-3, 4), size):
            histogram = Counter(residuals)
            for order in range(2, 5):
                groups = sum(amount // order for amount in histogram.values())
                for radius in range(1, 5):
                    triangular_mass = sum(
                        max(0, radius - abs(value)) for value in range(-radius, radius + 1)
                    )
                    assert order * groups * radius >= (
                        size * radius - sum(map(abs, residuals)) - (order - 1) * triangular_mass
                    )
                    checks += 1
    return checks


def hit_pattern(primes, weights, offsets, residues):
    hit_product = 1
    counts = [0] * len(offsets)
    for prime, weight, residue in zip(primes, weights, residues):
        hits = [index for index, offset in enumerate(offsets) if (residue + offset) % prime == 0]
        if hits:
            hit_product *= prime
            for index in hits:
                counts[index] += weight
    return hit_product, tuple(counts)


def crt_controls():
    primes = (2, 3, 5, 7, 11)
    weights = (0, 3, 2, 3, 3)
    offsets = (0, 3, 5)
    modulus = prod(primes)
    residues = list(product(*(range(prime) for prime in primes)))

    def arithmetic_patterns(step, offset):
        period = lcm(modulus, step)
        return Counter(
            hit_pattern(primes, weights, offsets, (number % prime for prime in primes))
            for number in range((-offset) % step, period, step)
        )

    def model_patterns(patterns):
        return Counter(hit_pattern(primes, weights, offsets, pattern) for pattern in patterns)

    model = model_patterns(residues)
    assert model == arithmetic_patterns(1, 0)
    assert model == arithmetic_patterns(13**2, 3)
    for offset in offsets:
        # Every compatible residue mod 3 has one lift mod 9 satisfying the test.
        compatible = [pattern for pattern in residues if (pattern[1] + offset) % 3 == 0]
        assert model_patterns(compatible) == arithmetic_patterns(3**2, offset)
    assert sum(model.values()) == modulus
    assert sum(amount for (hit_product, _), amount in model.items() if hit_product <= 35) == 1176
    return len(model)


def source_data(limit, cutoff):
    truncated = [0] * (limit + 1)
    divisor_count = [1] * (limit + 1)
    for prime in range(2, limit + 1):
        if divisor_count[prime] != 1:
            continue
        if prime <= cutoff:
            for source in range(prime, limit + 1, prime):
                truncated[source] += 1
        power = prime
        exponent = 1
        while power <= limit:
            for source in range(power, limit + 1, power):
                divisor_count[source] = (divisor_count[source] // exponent) * (exponent + 1)
            power *= prime
            exponent += 1
    return truncated, divisor_count


def bit_columns(source, coefficient, stretch):
    return tuple(
        stretch * source - index
        for index in range(coefficient.bit_length())
        if coefficient >> index & 1
    )


def finite_groups(data, stretch, width, target):
    truncated, divisor_count = data
    limit = len(truncated) - 1
    buckets = defaultdict(list)
    for source in range(limit // 2 + 1, limit + 1):
        offset, residue = divmod(truncated[source] - target, stretch)
        base = source - offset
        if residue != 0 or not 0 <= offset < width or not limit // 2 < base <= limit - width + 1:
            continue
        coefficient = divisor_count[source]
        columns = bit_columns(source, coefficient, stretch)
        valuation = (coefficient & -coefficient).bit_length() - 1
        arrival = stretch * source - valuation
        assert arrival == columns[0]
        assert arrival == stretch * base - target - (valuation - truncated[source])
        buckets[base, arrival].append((source, columns))

    chosen = set()
    matched_pairs = 0
    bit_pairs = 0
    for bucket in buckets.values():
        for (left, left_columns), (right, right_columns) in zip(bucket[::2], bucket[1::2]):
            assert left not in chosen and right not in chosen
            assert left_columns[0] == right_columns[0]
            chosen.update((left, right))
            matched_pairs += 1
            bit_pairs += len(set(left_columns) & set(right_columns))
    assert len(chosen) == 2 * matched_pairs
    assert matched_pairs > 0
    return matched_pairs, bit_pairs


def marked_pair():
    prime_factors = ((115896745963,), (3, 5, 7, 11, 13, 17, 19, 23, 1039))
    cutoff = 997
    mark = 4
    sources = []
    bases = []
    columns = []
    for factors in prime_factors:
        assert len(set(factors)) == len(factors)
        for prime in factors:
            assert prime > 2 and prime % 2
            assert all(prime % trial for trial in range(3, isqrt(prime) + 1, 2))
        source = mark * prod(factors)
        coefficient = 3 * 2**len(factors)
        truncated = 1 + sum(prime <= cutoff for prime in factors)
        sources.append(source)
        bases.append(source - (truncated - 1))
        columns.append(bit_columns(source, coefficient, 1))

    assert sources[1] - sources[0] == 8
    assert bases[0] == bases[1] == sources[0]
    assert columns[0] == columns[1] == (sources[0] - 1, sources[0] - 2)
    return tuple(sources), columns[0]


def main():
    numerical_budgets()
    print(f"Cutoff budgets passed, overlap checks={overlap_controls()}, packing checks={packing_controls()}")
    print(f"CRT histogram cells={crt_controls()} with prime-square refinements")
    limit, cutoff = 2**19, 997
    data = source_data(limit, cutoff)
    print(f"x={limit}, z={cutoff}, k=2: {finite_groups(data, 2, 8, 1)} (source pairs, raw-bit pairs)")
    sources, columns = marked_pair()
    print(f"k=1, squarefull part 4, sources={sources}, paired columns={columns}")


if __name__ == "__main__":
    main()
