#!/usr/bin/env python3
"""Replay the exact arithmetic controls for Phase 34 Track F."""

from collections import Counter
from fractions import Fraction
from math import comb, factorial, isqrt, prod

from phase33_classical import in_ground, scaled_atan


def bbp_row(index):
    return Fraction(120 * index**2 + 151 * index + 47,
                    (8 * index + 1) * (2 * index + 1) * (8 * index + 5) * (4 * index + 3))


def native_stage(shift, stage):
    while 16**(shift + 2 - stage) > (8 * stage + 1)**2:
        stage += 1
    assert stage <= shift
    return stage


def pi_native(cutoff):
    scale = 16**(cutoff + 12)
    a, b = scaled_atan(5, scale)
    c, d = scaled_atan(239, scale)
    low, high = 16 * a - 4 * d, 16 * b - 4 * c
    stage = 1
    scaled_prefix = 16**2 * bbp_row(0)
    trace = []
    expected_holds = []
    for shift in range(2, cutoff + 1):
        next_stage = native_stage(shift, stage)
        if next_stage > stage:
            assert next_stage == stage + 1
            scaled_prefix += 16**(shift - stage) * bbp_row(stage)
            stage = next_stage
        step = 16**(shift - stage) * bbp_row(stage)
        place = 16**(cutoff + 12 - shift)
        prefix = low // place
        assert prefix == high // place and low % place > 0
        lower_tail = Fraction(low, place) - scaled_prefix
        upper_tail = Fraction(high, place) - scaled_prefix
        assert Fraction(1, 4096) < lower_tail <= upper_tail < Fraction(1, 16)
        u = shift + 3 - stage
        hold = shift == (1 << (2 * u - 3)) + u - 3
        assert hold == (native_stage(shift + 1, stage) == stage)
        if hold:
            assert upper_tail < Fraction(1, 256)
            if shift < cutoff:
                expected_holds.append(shift)
        else:
            assert lower_tail > Fraction(1, 256)
        rational_floor = scaled_prefix // 1
        corrected = prefix - rational_floor
        crossing = (scaled_prefix + step) // 1 - rational_floor
        assert corrected in (0, 1) and 0 <= crossing <= corrected
        trace.append((stage, prefix, rational_floor, corrected, crossing))
        scaled_prefix *= 16

    holds = []
    hits = [shift for shift, row in enumerate(trace, 2) if row[-1]]
    for shift, (row, following) in enumerate(zip(trace, trace[1:]), 2):
        stage, prefix, rational_floor, correction, crossing = row
        next_stage, next_prefix, next_floor, next_correction, next_crossing = following
        digit = next_prefix - 16 * prefix
        innovation = next_floor - 16 * rational_floor
        assert digit == innovation + next_correction - 16 * correction
        assert (correction == 0 or digit == 0) and (not crossing or digit == 0)
        if next_stage == stage:
            holds.append(shift)
            assert correction <= next_correction
            assert crossing <= next_crossing
        else:
            assert crossing == (innovation == 16) == (correction > next_correction)
        if digit == 0:
            assert next_correction <= correction
    assert holds == expected_holds

    print('BBP shifts', (2, cutoff), 'crossings', len(hits), 'first', hits[:8],
          'holds', holds, 'crossings on holds', sorted(set(hits) & set(holds)))


def primes_through(limit):
    primes = []
    for candidate in range(2, limit + 1):
        if all(candidate % prime for prime in primes if prime * prime <= candidate):
            primes.append(candidate)
    return primes


def prime_power_part(denominator, prime):
    power = 1
    while denominator % prime == 0:
        denominator //= prime
        power *= prime
    return power


def bbp_lifts(stage):
    shift = stage
    while native_stage(shift, stage - 1) < stage:
        shift += 1
    assert native_stage(shift, stage - 1) == stage
    final_stage = stage + stage // 16 + 1
    prefixes = [Fraction(0)]
    for index in range(final_stage):
        prefixes.append(prefixes[-1] + bbp_row(index) / 16**index)
    window = prefixes[stage:]
    bank = [p for p in primes_through(7 * stage) if 6 * stage < p and p % 4 == 1]
    modulus = prod(bank)
    scaled = [16**shift * prefix for prefix in window]
    for prefix in window:
        assert all(prime_power_part(prefix.denominator, p) == p for p in bank)
    start = scaled[0]
    phase = start % 1
    # Translate by i/modulus. At this shift, 16**shift*i runs through every residue modulo modulus.
    inverse_scale = pow(16, -shift, modulus)
    for target in range(len(window)):
        if target < len(window) - 1:
            low = 1 - (scaled[target + 1] - start)
            high = 1 - (scaled[target] - start)
        else:
            low, high = Fraction(0), Fraction(1, 2)
        first = -((phase - low) * modulus // 1)
        stop = -((phase - high) * modulus // 1)
        for step in range(first, stop):
            lift = Fraction((step * inverse_scale) % modulus, modulus)
            if (window[0] + lift).denominator == window[0].denominator:
                break
        else:
            raise AssertionError((stage, target))
        floors = []
        for prefix in window:
            assert (prefix + lift).denominator == prefix.denominator
            floors.append((16**shift * (prefix + lift)) // 1)
        hits = [j for j, (left, right) in enumerate(zip(floors, floors[1:])) if left < right]
        assert hits == ([target] if target < len(window) - 1 else [])
    print('BBP lift at shift', shift, 'stages', (stage, final_stage),
          'erased primes', len(bank), 'crossing or no-crossing patterns', len(window))


def quadratic(c, cutoff):
    final_root = isqrt(c << (2 * cutoff))
    visits = []
    squares = []
    for shift in range(1, cutoff + 1):
        root = final_root >> (cutoff - shift)
        odd = (root // 2) * 2 + 1
        defect = odd**2 - (c << (2 * shift))
        if isqrt(abs(defect))**2 == abs(defect):
            squares.append((shift, defect))
        if in_ground(c, shift, root):
            visits.append((shift, odd, defect))
    assert squares == {8: [], 12: [(1, 1)], 5: [(2, 1)]}[c]

    gaps = [right[0] - left[0] for left, right in zip(visits, visits[1:])]
    corrections = [right[1] - (left[1] << gap)
                   for left, right, gap in zip(visits, visits[1:], gaps)]
    assert all(abs(correction) == 1 for correction in corrections)
    constraints = Counter()
    for end, (shift, odd, defect) in enumerate(visits[:-1]):
        threshold = {8: 1, 12: 2, 5: 3}[c]
        if shift < threshold:
            continue
        suffix = 0
        for start in range(end - 1, max(-1, end - 16), -1):
            earlier_shift, earlier_odd, _ = visits[start]
            span = shift - earlier_shift
            suffix += corrections[start] << (shift - visits[start + 1][0])
            assert suffix == odd - (earlier_odd << span)
            assert (defect - suffix**2) % (1 << (span + 1)) == 0
            assert abs(defect - suffix**2) >= 1 << (span + 1)
            if start + 1 == end or span <= 2 * gaps[start] - 2:
                assert suffix**2 <= 1 << span
                assert abs(defect) >= 1 << span
                assert gaps[end] <= earlier_shift + 6
                constraints[end - start] += 1
    print('quadratic c', c, 'through shift', cutoff, 'ground visits', len(visits),
          'early squares', squares, 'certified gap bounds', sorted(constraints.items()))


def apery_prefixes(limit):
    values = [Fraction(0)]
    for n in range(1, limit + 1):
        sign = 1 if n % 2 else -1
        values.append(values[-1] + Fraction(5 * sign, 2 * n**3 * comb(2 * n, n)))
    return values


def residue(value, modulus):
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def apery_modular(values, primes):
    checks = 0
    for prime in primes:
        if not 7 <= prime <= 47:
            continue
        correction = 0
        limit = min(len(values) - 1, (prime**2 - 1) // 2)
        for index in range(1, limit + 1):
            a, r = divmod(index, prime)
            if 2 * r > prime:
                sign = -1 if (a + r) % 2 else 1
                weight = Fraction(5 * sign * factorial(a)**2 * factorial(r)**2,
                                  2 * r**3 * factorial(2 * a + 1) * factorial(2 * r - prime))
                correction = (correction + residue(weight, prime)) % prime
            expected = residue(values[a], prime**3) + prime**2 * correction
            assert (residue(prime**3 * values[index], prime**3) - expected) % prime**3 == 0
            checks += 1
    return checks


def apery_controls(cutoff):
    values = apery_prefixes(cutoff)
    primes = [prime for prime in primes_through(cutoff) if prime >= 7]
    checks = apery_modular(values, primes)
    gaps = Counter()
    most_missing = (0, 0)
    for prime in primes:
        zeros = [index for index in range((prime + 1) // 2, prime)
                 if values[index].denominator % prime]
        most_missing = max(most_missing, (len(zeros), prime))
        gap_counts = Counter(right - left for left, right in zip(zeros, zeros[1:]))
        for gap, count in gap_counts.items():
            if 2 * gap < prime:
                assert count <= 3 * (gap - 1)
        gaps.update(gap_counts)
    print('Apery through', cutoff, 'cubic congruences', checks, 'zero pairs by first gaps',
          sorted(gaps.items())[:6], 'most missing (count, prime)', most_missing)


if __name__ == '__main__':
    pi_native(2048)
    bbp_lifts(256)
    for c in (8, 12, 5):
        quadratic(c, 8192)
    apery_controls(1024)
