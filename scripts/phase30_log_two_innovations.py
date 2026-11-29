#!/usr/bin/env python3
"""Exact Taylor frontier counts, with independent atanh enclosures for the checks.

Python 3.9+, standard library. Positions are half-open. No final digits enter
the rational-state recurrence or either event counter.
"""

import argparse
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt, lcm


def stage(n, offset):
    return n - (n.bit_length() - 1) + offset


def v2(value):
    return (value & -value).bit_length() - 1


def limit_floor(bits):
    """Certify floor(2**bits log(2)) using 2 atanh(1/3)."""
    precision = bits + 64
    scale = 1 << precision
    power = 3
    odd = 1
    lower = 0
    while power <= 2 * scale:
        lower += (2 * scale) // (odd * power)
        odd += 2
        power *= 9
    terms = (odd - 1) // 2
    # The remaining geometric majorant is < 9/8 scaled units.
    upper = lower + terms + 2
    a, b = lower >> 64, upper >> 64
    if a != b:
        raise ArithmeticError("atanh enclosure straddles a binary boundary")
    return a


def primes_to(limit):
    sieve = bytearray([1]) * (limit + 1)
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p * p::p] = bytes((limit - p * p) // p + 1)
    return [p for p in range(3, limit + 1, 2) if sieve[p]]


def check_odd_primes(n, m, numerator, denominator, primes):
    """Check the top p-adic digit of the actual reduced fractional state."""
    checks = 0
    for p in primes:
        if p > m:
            break
        power = p
        while power <= m // p:
            power *= p
        remaining = denominator
        pole = 1
        while remaining % p == 0:
            remaining //= p
            pole *= p
        assert pole <= power
        observed = numerator * (power // pole) * pow(remaining, -1, p) % p
        short_sum = sum(pow(t * pow(2, t, p), -1, p)
                        for t in range(1, m // power + 1))
        assert observed == pow(2, n, p) * short_sum % p
        checks += 1
    return checks


def longest_neutral(symbols):
    current = longest = 0
    for symbol in symbols:
        current = current + 1 if symbol == 1 else 0
        longest = max(longest, current)
    return longest


def print_row(lo, hi, symbols, crossings):
    counts = Counter(symbols)
    print(f"  [{lo},{hi}) a=0,1,2 {counts[0]},{counts[1]},{counts[2]}"
          f"  C {sum(crossings)}  max neutral {longest_neutral(symbols)}")


def experiment(offset, stop, limit, bits, primes):
    start = 16
    lookup_end = stop + 16
    last_m = stage(lookup_end, offset) + 1
    denominator = 1
    for j in range(2, last_m + 1):
        denominator = lcm(denominator, j)
    first_m = stage(start, offset)
    prefix = sum((denominator // j) << (start - j) for j in range(1, first_m + 1))
    integral, state = divmod(prefix, denominator)
    symbols = []
    crossings = []
    prime_checks = 0
    for n in range(start, lookup_end):
        k = n.bit_length() - 1
        m = stage(n, offset)
        incoming = (denominator // (m + 1)) << (k - offset)
        crossing = int(2 * state + incoming >= 2 * denominator)
        held = stage(n + 1, offset) == m
        force = 0 if held else incoming
        symbol, following = divmod(2 * state + force, denominator)
        symbols.append(symbol)
        crossings.append(crossing)
        # An independent Taylor polynomial evaluation at dyadic boundaries.
        if n == 1 << k:
            direct = 0
            for j in range(1, m + 1):
                direct = 2 * direct + denominator // j
            assert (direct << (n - m)) == integral * denominator + state
            common = gcd(state, denominator)
            prime_checks += check_odd_primes(n, m, state // common,
                                             denominator // common, primes)
        true_prefix = limit >> (bits - n)
        next_prefix = limit >> (bits - n - 1)
        carry = true_prefix - integral
        next_integral = 2 * integral + symbol
        next_carry = next_prefix - next_integral
        digit = next_prefix % 2
        assert carry in (0, 1) and next_carry in (0, 1)
        assert symbol == 2 * carry + digit - next_carry
        assert symbol in (0, 1, 2)
        assert (symbol == 2) == (crossing == 1 and not held)
        if offset == 2:
            # Unique negative dyadic valuations on three sites per full block.
            head = 1 << k
            expected = {head + k - 2: 2, head + k - 1: 1,
                        3 * (head // 2) + k - 2: 1}.get(n, 0)
            actual = 0 if state == 0 else max(0, v2(denominator) - v2(state))
            assert expected == actual
            assert (symbol == 2) == (carry == 1 and next_carry == 0)
        integral, state = next_integral, following

    length = stop - start
    for n in range(start, stop):
        i = n - start
        word = (limit >> (bits - n - 4)) % 16
        if offset == 2 and word >> 2 == 1:  # leading 01
            assert 0 in symbols[i:i + 2]
        if offset == 2 and symbols[i] != 1:
            assert word not in (0, 15)
        if crossings[i] and n >= (1 << (n.bit_length() - 1)) + n.bit_length():
            assert (1 <= word < 4) if offset == 2 else (2 <= word < 8)
        # An all-neutral window forces the corresponding true word to be constant.
        for span in (1, 4, 12):
            if symbols[i:i + span] == [1] * span:
                front = (limit >> (bits - n - span)) % (1 << span)
                assert front in (0, (1 << span) - 1)

    print(f"offset {offset}, {prime_checks} odd-prime checks at block starts")
    print_row(start, stop, symbols[:length], crossings[:length])
    for k in range(11, (stop - 1).bit_length()):
        lo, hi = 1 << k, min(2 << k, stop)
        print_row(lo, hi, symbols[lo - start:hi - start], crossings[lo - start:hi - start])
    print("  [2048,4096) in phase quarters" if stop >= 4096 else "  available phase quarters")
    for lo in range(2048, min(stop, 4096), 512):
        hi = min(stop, lo + 512)
        print_row(lo, hi, symbols[lo - start:hi - start], crossings[lo - start:hi - start])
    mask = [int(a != 1) for a in symbols[:length]]
    pairs = {lag: sum(x * y for x, y in zip(mask, mask[lag:]))
             for lag in (1, 8, 64, 256) if lag < length}
    print("  nonneutral pairs at lags", pairs)
    print("  all-neutral windows of lengths 1,4,8,12",
          [sum(not any(mask[i:i + width]) for i in range(length - width + 1))
           for width in (1, 4, 8, 12)])


def check_neutral_cylinders():
    """Exact nonconstant rational forcing, including cut endpoints."""
    forces = [Fraction(0), Fraction(1, 4), Fraction(1), Fraction(1, 5)]
    for length in range(1, len(forces) + 1):
        weighted = sum((1 << (length - j - 1)) * b for j, b in enumerate(forces[:length]))
        lo = ((1 << length) - 1 - weighted) / (1 << length)
        hi = lo + Fraction(1, 1 << length)
        for point in [lo, hi, (lo + hi) / 2, Fraction(0), Fraction(63, 64)]:
            if not 0 <= point < 1:
                continue
            theta = point
            neutral = True
            for b in forces[:length]:
                z = 2 * theta + b
                digit = z.numerator // z.denominator
                theta = z - digit
                neutral &= digit == 1
            assert neutral == (lo <= point < hi)


def check_tail_bounds():
    """Enclose positive geometric tails at both ends of several dyadic blocks."""
    for offset in range(-4, 7):
        amplitude = Fraction(1, 2) ** offset
        for k in range(3, 9):
            block = 1 << k
            for n in (block, block + 1, 2 * block - 1):
                m = stage(n, offset)
                if m < 0:
                    continue
                weight = block * amplitude
                low = weight * sum(Fraction(1, (m + j) << j) for j in range(1, 49))
                high = low + weight / ((m + 49) << 48)
                center = weight / (m + 2)
                assert center < low <= high < weight / (m + 1)
                assert high <= center + 2 * weight / ((m + 2)**2 * (m + 1))
                estimate = weight / n
                error = estimate * max(abs(k - offset - 2), abs(k - offset - 1)) / (m + 1)
                assert estimate - error <= low <= high <= estimate + error
    # At a held step a genuine fixed-position crossing is possible.
    n, offset = 15, 3
    m = stage(n, offset)
    partial = sum(Fraction(1, j << j) for j in range(1, m + 1))
    before = (1 << n) * partial
    after = before + Fraction(1 << n, (m + 1) << (m + 1))
    assert stage(n + 1, offset) == m and after // 1 == before // 1 + 1


def check_masks():
    """Every binary itinerary occurs once among the lifts of each terminal phase."""
    marks = [Fraction(1, 8), Fraction(2, 7), Fraction(1, 11), Fraction(3, 10)]
    size = 1 << len(marks)
    for terminal in (Fraction(0), Fraction(1, 4), Fraction(3, 5), Fraction(8, 9)):
        masks = set()
        for lift in range(size):
            phase = (terminal + lift) / size
            mask = 0
            for start in marks:
                mask = 2 * mask + int(start <= phase < start + Fraction(1, 2))
                phase = (2 * phase) % 1
            assert phase == terminal
            masks.add(mask)
        assert len(masks) == size


def check_reset():
    """Exact rational sample spanning a held step, with the true Taylor forcing."""
    start, stop, offset = 192, 300, 2
    m = stage(start, offset)
    denominator = lcm(*range(1, m + 1))
    odd = denominator >> v2(denominator)
    # The independent limit enclosure fixes floor(odd * y_start).
    guard = odd.bit_length() + 32
    phase_lo = limit_floor(start + guard) % (1 << guard)
    shift = (odd * phase_lo) >> guard
    assert (odd * (phase_lo + 1)) >> guard == shift
    true_state = sum(Fraction(1 << (start - j), j) for j in range(1, m + 1)) % 1
    theta = (true_state - Fraction(shift, odd)) % 1
    for n in range(start, stop):
        m = stage(n, offset)
        increment = Fraction(1 << (n - m), m + 1) if stage(n + 1, offset) > m else 0
        raw = 2 * theta + increment
        assert 1 <= raw < 2
        theta = raw - 1
    print(f"rational reset [{start},{stop}): {stop - start} neutral steps across 256")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stop", type=int, default=12288, help="exclusive end, at least 17")
    args = parser.parse_args()
    if args.stop < 17:
        parser.error("--stop must be at least 17")
    bits = args.stop + 32
    limit = limit_floor(bits)
    primes = primes_to(bits)
    check_tail_bounds()
    check_neutral_cylinders()
    check_masks()
    check_reset()
    for offset in (1, 2):
        experiment(offset, args.stop, limit, bits, primes)
    print("All exact checks passed.")


if __name__ == "__main__":
    main()
