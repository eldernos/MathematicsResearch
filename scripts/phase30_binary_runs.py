"""Exact checks for binary low innovations and the paired-summand family."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import isqrt


def floor(value):
    return value.numerator // value.denominator


def edge(digit, carry, next_carry):
    raw = digit + 2 * carry - next_carry
    if carry * digit or raw < 0:
        return None
    return raw


def verify_paths(length):
    count = 0

    def extend(digit, carry, initial_carry, initial_phi, steps, low, zeros,
               transitions, double_carries):
        nonlocal count
        if steps == length:
            phi = 2 - digit - 2 * carry
            assert low == zeros - double_carries + carry - initial_carry
            assert transitions <= 2 * low + phi - initial_phi
            count += 1
            return
        for next_carry, next_digit in product(range(2), repeat=2):
            raw = edge(digit, carry, next_carry)
            if raw is None or next_digit * next_carry:
                continue
            extend(next_digit, next_carry, initial_carry, initial_phi, steps + 1,
                   low + (raw == 0), zeros + (digit == 0),
                   transitions + (digit != next_digit),
                   double_carries + carry * next_carry)

    for digit, carry in ((0, 0), (0, 1), (1, 0)):
        extend(digit, carry, carry, 2 - digit - 2 * carry, 0, 0, 0, 0, 0)
    return count


def threshold_checks():
    count = 0
    for t_num, r_num, s_num in product(range(32), range(17), range(17)):
        t, r, s = (Fraction(k, 32) for k in (t_num, r_num, s_num))
        if s > 2 * r:
            continue
        raw = floor(2 * t - s) - 2 * floor(t - r)
        assert (raw == 0) == (r <= t < (1 + s) / 2)
        assert (raw == 2) == (s / 2 <= t < r)
        count += 1
    # Sharp additive endpoint term, with the same residual at all three stages.
    x, r = Fraction(1) + Fraction(23, 64), Fraction(3, 8)
    prefixes = [floor(2**n * x - r) for n in range(3)]
    raw = [b - 2 * a for a, b in zip(prefixes, prefixes[1:])]
    bits = [floor(2**n * x) % 2 for n in (1, 2, 3)]
    assert raw == [2, 1] and bits == [0, 1, 0]
    return count


def mechanical_bit(j):
    """Slope sqrt(2)-1, evaluated in integers."""
    return isqrt(2 * (j + 1)**2) - isqrt(2 * j**2) - 1


def paired_measurement(source, size):
    bits = [source(j) for j in range(size + 2)]
    # Prefix numerator over 4**m, from original positive summands 3 or 6.
    num = [0]
    for bit in bits:
        num.append(4 * num[-1] + 3 * (1 + bit))
    prefixes = []
    for n in range(2 * size + 1):
        m = (n + 3) // 2
        prefixes.append(num[m] >> (2 * m - n))
    raw = [b - 2 * a for a, b in zip(prefixes, prefixes[1:])]
    pairs = list(zip(bits[:size], bits[1:size + 1]))
    codes = {(0, 0): (1, 1), (0, 1): (2, 0),
             (1, 0): (1, 0), (1, 1): (1, 1)}
    assert list(zip(raw[::2], raw[1::2])) == [codes[p] for p in pairs]
    hist = Counter(raw)
    assert hist[0] == sum(a != b for a, b in pairs)
    assert hist[2] == pairs.count((0, 1))
    return tuple(hist[a] for a in range(3))


if __name__ == "__main__":
    print("admissible length-10 paths:", verify_paths(10))
    print("rational endpoint triples:", threshold_checks())
    print("paired Thue-Morse raw 0/1/2, 8192 shifts:",
          paired_measurement(lambda j: j.bit_count() % 2, 4096))
    print("paired mechanical raw 0/1/2, 8192 shifts:",
          paired_measurement(mechanical_bit, 4096))
