#!/usr/bin/env python3
"""Integer certificates for the fixed factorial orbit and common lifts in Phase 33."""

from fractions import Fraction
from math import gcd

from phase31_classical_frontiers import e_prefix


def stages(base, last):
    """Generate (U_m, m!, K_m) using the defining frontier inequality."""
    num = den = 1
    endpoint = -1
    power = 1
    rows = []
    for m in range(last + 1):
        if m:
            num, den = m * num + 1, m * den
        while power * base * (m + 2) <= (m + 1)**2 * den:
            power *= base
            endpoint += 1
        rows.append((num, den, endpoint))
    return rows


def digits(value, base, length):
    out = [0] * length
    for i in reversed(range(length)):
        value, out[i] = divmod(value, base)
    return out


def pairs(word):
    return list(zip(word, word[1:]))


def mixed(word):
    return sum(x != y for x, y in pairs(word))


def fixed_blocks(base, rows, start, stop, true, precision):
    internal = overlap = protected = zero_one = 0
    for m in range(start, stop + 1):
        num, den, end = rows[m]
        left = rows[m-1][2]
        length = end - left
        scale = base**length
        radix_part, quotient = 1, den
        while (common := gcd(quotient, base)) > 1:
            radix_part *= common
            quotient //= common
        assert base**left % radix_part == 0
        cancellation = gcd(num, quotient)
        q = quotient // cancellation
        r = (base**left // radix_part) * (num // cancellation) % q
        word = []
        for _ in range(length):
            digit, r = divmod(base * r, q)
            word.append(digit)

        prefix = base**end * num // den
        assert word == digits(prefix, base, length)
        truth = true // base**(precision - end)
        assert truth - prefix in (0, 1)
        actual = digits(truth, base, length)
        safe = min(mixed(word), mixed(digits(prefix + 1, base, length)))
        assert safe <= mixed(actual)
        internal += mixed(word)
        protected += safe
        zero_one += pairs(word).count((0, 1))

        rational1 = digits(prefix, base, length + 1)
        rational2 = digits(prefix, base, length + 2)
        truth1 = digits(truth, base, length + 1)
        truth2 = digits(truth, base, length + 2)
        overlap += mixed(rational1)
        for (x, y), (v, w) in zip(pairs(truth1), pairs(rational1)):
            assert x <= y or v != w
        for j in range(length):
            if truth2[j] < truth2[j+1]:
                x, y, z = rational2[j:j+3]
                assert x < y or y < z
    return internal, overlap, protected, zero_one


def prime_depth(den, prime):
    depth = 0
    while den % prime == 0:
        den //= prime
        depth += 1
    return depth


def lifted_packets(base, p, rows, start):
    """Check the two extremal words with one common offset through the packet."""
    begin = rows[start-1][2]
    modulus = p**(prime_depth(rows[start][1], p) - 1)
    stop = start - 1
    while 8 * base**(rows[stop+1][2] - begin + 1) <= modulus:
        stop += 1
    assert stop >= start
    end = rows[stop][2]
    length = end - begin
    anchor_num, anchor_den, _ = rows[stop+4]
    anchor = Fraction(base**begin * anchor_num, anchor_den) % 1
    offsets = []
    for alternating in (False, True):
        blocks = []
        code = 0
        for m in range(start, stop + 1):
            size = rows[m][2] - rows[m-1][2]
            block = [1 - (j % 2) if alternating else 1 for j in range(size)]
            blocks.append(block)
            for digit in block:
                code = base * code + digit
        target = Fraction(2*(base*code + 1) + 1, 2*base**(length+1))
        shift = round(modulus * (target - anchor)) % modulus
        offset = shift * pow(base**begin, -1, modulus) % modulus
        offsets.append(offset)
        for m, expected in zip(range(start, stop + 1), blocks):
            num, den, k = rows[m]
            shifted = num + offset * (den // modulus)
            assert gcd(num, den) == gcd(shifted, den)
            assert (shifted - num) % p == 0
            if m > start:
                prev_num, prev_den, _ = rows[m-1]
                assert shifted == m*(prev_num + offset*(prev_den // modulus)) + 1
            lifted_prefix = base**k * shifted // den
            assert digits(lifted_prefix, base, len(expected)) == expected
            # Certify that the guard enforces zero endpoint correction.
            low = Fraction(anchor_num, anchor_den) + Fraction(offset, modulus)
            h = stop + 4
            high = low + Fraction(h + 2, (h + 1)**2 * anchor_den)
            assert int(base**k * low) == int(base**k * high) == lifted_prefix
    assert len(set(offsets)) == 2
    return stop, length, offsets


def main():
    for base, p in ((2, 3), (6, 7), (10, 3)):
        rows = stages(base, 320)
        precision = rows[255][2]
        truth = e_prefix(base, precision)
        for start, stop in ((32, 63), (64, 127), (128, 255)):
            counts = fixed_blocks(base, rows, start, stop, truth, precision)
            print('fixed', base, start, stop, *counts)
        print('lifts', base, p, 210, *lifted_packets(base, p, rows, 210))


if __name__ == '__main__':
    main()
