"""Exact edge checks for the Phase 38 audit of GF-190 and GF-192."""

from collections import Counter
from fractions import Fraction
from itertools import product

from phase37_cyclotomic_transfer_sonnet import Family, atom_closed_form


def cyclic_counts(cycle, width, step=1):
    return Counter(
        tuple(cycle[(i + j) % len(cycle)] for j in range(width))
        for i in range(0, len(cycle), step)
    )


def check_alignment():
    cycle = tuple(map(int, "00100011010110010100111110111000"))
    assert cyclic_counts(cycle, 5) == dict.fromkeys(product(range(2), repeat=5), 1)
    assert cyclic_counts(cycle, 2, 2) == dict.fromkeys(product(range(2), repeat=2), 4)
    print("Alignment: binary order-5 de Bruijn cycle is uniform at even two-digit starts.")


def check_residues():
    count = 0
    for p, b, weights in ((3, 2, {1: 3, 2: 1}), (3, 8, {2: -3, 3: -1}), (5, 4, {2: 5, 3: 1})):
        family = Family(p, b, weights)
        assert family.R
        for u in sorted(family.R):
            for k in range(7):
                n = u * p ** k
                prefix = Fraction(0)
                for m, weight in weights.items():
                    scale = 1
                    while m * scale <= n:
                        prefix += Fraction((p - 1) * weight * b ** (n - m * scale), scale)
                        scale *= p
                assert prefix.denominator == 1 and prefix.numerator % p == 0
                for a in range(1, k + 3):
                    constant, slope = atom_closed_form(family, u, a)
                    assert slope % p == 0
                    assert (prefix.numerator - constant - k * slope) % p ** a == 0
                    count += 1
    family = Family(3, 2, {1: 3, 2: 1})
    assert [atom_closed_form(family, u, 2)[1] for u in sorted(family.R)] == [6, 3, 6]
    print(f"Residues: {count} exact congruences including k=a and k=max(0,a-2).")


def check_truncation():
    # The first omitted exponent of each summand is strictly greater than cutoff.
    cutoff = 1532
    partial = Fraction(0)
    for m, weight in ((1, 3), (2, 1)):
        scale = 1
        while m * scale <= cutoff:
            partial += Fraction(2 * weight, scale * 2 ** (m * scale))
            scale *= 3
    remainder_bound = Fraction(12, 2 ** (cutoff + 1))
    for n in range(3 * 3 ** 5, 6 * 3 ** 5):
        low = (partial + Fraction(1, 5)) * 2 ** (n + 8)
        high = low + remainder_bound * 2 ** (n + 8)
        assert low // 1 == high // 1
        assert (low // 1) % 256 == ((2 ** (n + 8)) // 5) % 256
    print("Truncation: all 729 eight-digit comparisons have a rational tail enclosure.")


def indicator(x, start, length):
    return (x - start) % 1 < length


def check_block_moments():
    count = 0
    for b, m in product((2, 3, 5), (1, 2, 4)):
        for start, length in (
            (Fraction(0), Fraction(1, 2)),
            (Fraction(6, 7), Fraction(3, 7)),
            (Fraction(1, 11), Fraction(1, 11)),
            (Fraction(3, 10), Fraction(0)),
            (Fraction(3, 10), Fraction(1)),
        ):
            shift = Fraction(2, 13)
            breaks = {Fraction(0), Fraction(1)}
            for j in range(m):
                radix = b ** j
                for k, end in product(range(radix), (start, (start + length) % 1)):
                    breaks.add(((end + k) / radix - shift) % 1)
            grid = sorted(breaks)
            squared = [
                (Fraction(sum(indicator((b ** j * (x + shift)) % 1, start, length) for j in range(m)), m)
                 - length) ** 2
                for x in grid[:-1]
            ]
            integral = sum((hi - lo) * value for lo, hi, value in zip(grid, grid[1:], squared))
            variation = sum(abs(squared[i] - squared[i - 1]) for i in range(len(squared)))
            assert integral <= (Fraction(1, 4) + Fraction(4, b - 1)) / m
            assert variation <= Fraction(4 * (b ** m - 1), (b - 1) * m)
            if b == 2 and length == Fraction(1, 2):
                assert integral == Fraction(1, 4 * m)
            count += 1
    print(f"Weighted bound: {count} exact Haar second moments and circular variations.")


def check_carry_seam():
    for b in (2, 3, 5):
        # The formulas hold at every index in the same infinite stream.
        raw, carry, true_digit = b - 1, 1, 0
        assert raw + carry == true_digit + b * carry
        for w in (1, 2, 19, 20, 64):
            window = sum(Fraction(raw, b ** i) for i in range(1, w + 1))
            assert window == 1 - Fraction(1, b ** w)
            assert (raw + window // 1) % b == b - 1 != true_digit

        # A finite carry-creating column enforces the exact inclusive endpoint.
        length, w = 200, 20
        raw_stream = [b - 1] * length + [b]
        mismatch = 0
        for j in range(1, length + 1):
            window = sum(Fraction(value, b ** i) for i, value in enumerate(raw_stream[j:j + w], 1))
            mismatch += (raw_stream[j - 1] + window // 1) % b != 0
        assert mismatch == length - w
    print("Carry seam: density one on the constant infinite stream, 180/200 finite digit mismatches.")


def check_width_one():
    b, raw, carry, digit = 4, 10, 3, 1
    assert raw + carry == digit + b * carry
    window_carries = [0]
    for _ in range(4):
        window_carries.append((raw + window_carries[-1]) // b)
    assert window_carries == [0, 2, 3, 3, 3]
    assert all((raw + c) % b != b - 1 for c in window_carries)
    assert (raw + window_carries[1]) % b != digit
    bound = Fraction(1, 2 ** 10) + Fraction(1, 3 * 2 ** 20) + Fraction(5, 6) + Fraction(1, 16)
    assert bound < 1
    print("Width one: mismatch density one despite positive-length seam frequencies of zero.")


if __name__ == "__main__":
    check_alignment()
    check_residues()
    check_truncation()
    check_block_moments()
    check_carry_seam()
    check_width_one()
