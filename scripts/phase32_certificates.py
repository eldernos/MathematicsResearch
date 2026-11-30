#!/usr/bin/env python3
"""Exact certificates for Phase 32 and finite probes of the two classical paths."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import factorial, isqrt, prod

from phase31_classical_frontiers import e_prefix
from phase31_log_two_arithmetic import START, trajectory


def prime_list(bound):
    return [p for p in range(2, bound + 1)
            if all(p % d for d in range(2, isqrt(p) + 1))]


def lambert_constants():
    cap = 1024
    denominator = 2304
    displacement = 26
    euler_product = prod(Fraction(2*p - 2, 2*p - 3) for p in prime_list(cap))
    assert euler_product < Fraction(567, 100)
    retained = Fraction(9907, 10000)
    assert 1 - Fraction(1, cap) - Fraction(8, denominator) - (
        Fraction(567, 100) * isqrt(denominator) * Fraction(2, 3)**(displacement + 1)
    ) > retained
    sieve_factor = 1 / (1 - Fraction(32, 3*denominator))
    assert sieve_factor == Fraction(216, 215)

    def coverage(k, width):
        return retained**2 / (
            Fraction(k, width) + sieve_factor * (1 + Fraction(displacement, width))**2
        )

    popcount_bound = Fraction(1339116, 1000000)
    odd_span_bound = Fraction(436088, 1000000)
    four_coverage = Fraction(8227, 10000)
    eight_coverage = Fraction(9132, 10000)
    assert coverage(2, 300) > four_coverage
    assert (four_coverage - popcount_bound / 2) / 300 > Fraction(1, 2000)
    assert coverage(3, 800) > eight_coverage
    assert (eight_coverage - (popcount_bound + (2 + odd_span_bound)/2)/3) / 800 > (
        Fraction(3, 40000)
    )
    assert Fraction(2, 5) - (1 - retained) > Fraction(39, 100)
    for slope in (48, 192):
        assert Fraction(39, 100)**2 / (slope + sieve_factor * 27**2) > Fraction(1, 7000)
    # H_2(t) <= t*(1+log(1/t)), and exp(8)>2000 by positive terms.
    assert sum(Fraction(8**j, factorial(j)) for j in range(10)) > 2000
    assert Fraction(9, 2000) < Fraction(5763, 1000000)
    return four_coverage, eight_coverage


def collision_count(words):
    return sum(count**2 for count in Counter(words).values())


def stationary_pair_bound(p):
    p = min(p, 1 - p)
    if p <= Fraction(1, 4):
        return 1 - 4*p + 6*p*p
    return Fraction(1, 4) + 2*(p - Fraction(1, 2))**2


def pair_summary(labels):
    pair_counts = Counter(zip(labels, labels[1:]))
    n = len(labels) - 1
    assert pair_counts[0, 1] - pair_counts[1, 0] == labels[-1] - labels[0]
    p = Fraction(2*pair_counts[1, 1] + pair_counts[1, 0] + pair_counts[0, 1], 2*n)
    collision = sum(count**2 for count in pair_counts.values())
    assert Fraction(collision, n*n) >= stationary_pair_bound(p)
    return tuple(pair_counts[pair] for pair in product((0, 1), repeat=2)), collision


def sharp_pair_controls():
    for length in range(2, 10):
        for labels in product((0, 1), repeat=length):
            pair_summary(labels)
    for i in range(101):
        p = Fraction(i, 200)
        u = max(0, p - Fraction(1, 4))
        probabilities = (1 - 2*p + u, p-u, p-u, u)
        assert min(probabilities) >= 0 and sum(probabilities) == 1
        assert sum(value**2 for value in probabilities) == stationary_pair_bound(p)


def power_radix_controls():
    checked = 0
    for radix in (2, 3, 4, 8, 9, 16):
        for den in (radix**2, radix**2 + 1, 7*radix**2 - 1):
            for numerator in range(den):
                phases = [Fraction(numerator * radix**i % den, den) for i in range(3)]
                # The shortest containing arc ends immediately before the largest gap.
                for arity, threshold in ((2, Fraction(1, radix**2)),
                                         (3, Fraction(1, radix + 1))):
                    pts = sorted(phases[:arity])
                    gaps = [b - a for a, b in zip(pts, pts[1:])]
                    gaps.append(1 + pts[0] - pts[-1])
                    if 1 - max(gaps) < threshold:
                        pair = (phases[0] * radix**2) // 1
                        assert pair // radix == pair % radix
                        checked += 1
    return checked


def factorial_source(base, count):
    """Return rational digits, true digits, stage labels and first corrections."""
    true_prefix = e_prefix(base, count)
    stage = 0
    denominator = numerator = 1
    scale = base
    rational_digits = []
    true_digits = []
    stages = []
    first_corrections = set()
    was_corrected = False
    for n in range(1, count + 1):
        previous_stage = stage
        while scale * base * (stage + 2) > (stage + 1)**2 * denominator:
            stage += 1
            denominator *= stage
            numerator = stage*numerator + 1
        prefix = scale*numerator // denominator
        true = true_prefix // (base**(count - n))
        correction = true - prefix
        assert correction in (0, 1)
        if correction and (not was_corrected or stage != previous_stage):
            first_corrections.add(n - 1)
        rational_digits.append(prefix % base)
        true_digits.append(true % base)
        stages.append(stage)
        was_corrected = bool(correction)
        scale *= base
    return rational_digits, true_digits, stages, first_corrections


def factorial_summary(base, count):
    rational, true, stages, corrections = factorial_source(base, count)
    blocks = 1 + sum(a != b for a, b in zip(stages, stages[1:]))
    for length in range(1, 9):
        starts = range(count - length + 1)
        extreme = (0,) * length, (base-1,) * length
        rational_words = [tuple(rational[i:i+length]) for i in starts]
        true_words = [tuple(true[i:i+length]) for i in starts]
        good = 0
        for i in starts:
            if stages[i] != stages[i+length-1] or any(
                    j in corrections for j in range(i, i + length)):
                continue
            pair = rational_words[i], true_words[i]
            assert pair[0] == pair[1] or pair == extreme[::-1]
            good += 1
        exception_pairs = len(starts)**2 - good**2
        assert len(starts) - good <= 2*length*blocks
        q, r = collision_count(rational_words), collision_count(true_words)
        assert q <= 2*r + exception_pairs and r <= 2*q + exception_pairs
    mixed_pairs = sum(a != b for a, b in zip(rational, rational[1:]))
    internal_mixed = sum(a != b and m == n for a, b, m, n in zip(
        rational, rational[1:], stages, stages[1:]
    ))
    return blocks, len(corrections), mixed_pairs, internal_mixed


def taylor_summary(cutoffs):
    _, _, _, _, symbols, _ = trajectory(max(cutoffs))
    return [(cut, pair_summary([int(a != 1) for a in symbols[START:cut]]))
            for cut in cutoffs]


def signed_midpoint_summary(digits):
    """Compare exact single-term sites with a separately certified true prefix."""
    precision = digits + 32
    cutoff = (precision + 2)//3
    lower = sum((1 << precision) // ((1 << (3*j)) + 1)
                for j in range(1, cutoff + 1))
    prefix = lower >> 32
    # Allow one unit per truncation and one for the entire omitted positive tail.
    assert prefix == (lower + cutoff + 1) >> 32
    primes = prime_list(isqrt(digits))
    results = []
    for valuation, target_word in ((4, 2), (6, 1)):
        slope = 3 << valuation
        eligible = set()
        for m in range(1, digits // slope + 1, 2):
            if any(m % (p*p) == 0 for p in primes):
                continue
            remainder = m
            omega = 0
            for p in primes:
                if remainder % p == 0:
                    omega += 1
                    remainder //= p
            omega += remainder > 1
            shift = slope*m - omega - 3
            if shift + 2 > digits:
                continue
            coefficient = (1 - valuation) * (1 << omega)
            residue = Fraction(coefficient, 1 << (slope*m - shift)) % 1
            assert residue == Fraction(2*target_word + 1, 8)
            eligible.add(shift)
        actual = sum((prefix >> (digits - shift - 2)) % 4 == target_word
                     for shift in eligible)
        results.append((valuation, len(eligible), actual))
    return results


def main():
    print("Certified Lambert coverage lower bounds:", *lambert_constants())
    sharp_pair_controls()
    print("Exact short-arc controls:", power_radix_controls())
    for base in (2, 6, 10):
        for count in (512, 2048):
            print("Finite factorial", base, count, factorial_summary(base, count))
    for cut, (pairs, collision) in taylor_summary((1024, 4096, 16384)):
        print("Finite Taylor", cut, "pair counts", pairs, "collisions", collision)
    print("Finite signed midpoint sites", signed_midpoint_summary(8192))


if __name__ == "__main__":
    main()
