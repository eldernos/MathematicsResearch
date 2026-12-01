#!/usr/bin/env python3
"""Exact finite checks for the squarefree and signed Lambert arguments."""

from fractions import Fraction as Q
from itertools import combinations, product

from phase35_lambert_aggregation import source_data


def check_diagonal_and_transverse_tests():
    checked = 0
    for entries in product((Q(0), Q(1, 4), Q(1, 2), Q(1)), repeat=3):
        total = sum(entries)
        if total <= 1:
            reference = (entries[0] + 1 - total, *entries[1:])
        else:
            reference = tuple(value / total for value in entries)
        assert sum(reference) == 1 and min(reference) >= 0
        assert sum(abs(a - b) for a, b in zip(entries, reference)) == abs(1 - total)
        checked += 1

    for order in range(1, 5):
        groups = order + 1
        labels = tuple(product(range(groups), (1, 2)))
        outcomes = []
        for state in product(range(3), repeat=groups):
            hits = {(group, value) for group, value in enumerate(state) if value}
            mass = Q(2 ** state.count(0), 4**groups)
            outcomes.append((hits, mass))
        for parity in (0, 1):
            assert sum(mass for hits, mass in outcomes if len(hits) % 2 == parity) == Q(1, 2)
        for size in range(order + 1):
            for test in combinations(labels, size):
                test = set(test)
                # All Boolean patterns follow from the probabilities of simultaneous hits.
                parity_mass = [Q(0), Q(0)]
                for hits, mass in outcomes:
                    if test <= hits:
                        parity_mass[len(hits) % 2] += mass
                assert parity_mass[0] == parity_mass[1]
                if size == 1:
                    assert 2 * parity_mass[0] == Q(1, 4)
                checked += 1
        for alias in range(groups + 1):
            opposite = [hits for hits, _ in outcomes if len(hits) % 2 != alias % 2]
            assert opposite and all(len(hits) != alias for hits in opposite)
            checked += 1
    return checked


def check_word_residues_and_seam():
    checked = 0
    for length in range(1, 6):
        radix = 1 << length
        for counts in product(range(4), repeat=length):
            head = sum(count << (length - i - 1) for i, count in enumerate(counts))
            for carry in range(9):
                for remainder in (Q(0), Q(1, 8), Q(7, 8)):
                    value = (head + carry + remainder) / radix
                    phase = value % 1
                    assert (radix * phase).__floor__() == (head + carry) % radix
                    checked += 1
    for gap in range(9):
        length = gap + 2
        modulus = 1 << length
        count = (1 << (gap + 1)) + 1
        target = Q(count, modulus)
        assert f"{count:0{length}b}" == "1" + "0" * gap + "1"
        for residual in (Q(0), Q(1, 2), Q(63, 64)):
            assert ((count + residual) / modulus) % 1 >= target
            assert ((count + residual) / modulus) % 1 < target + Q(1, modulus)
            assert ((count + 1) % modulus) != count
            checked += 1
    for length in range(1, 50):
        # These two finite streams have the same long raw interior and different completions.
        for final in (0, 2):
            raw = [1] * length + [final]
            value = sum(Q(entry, 1 << (i + 1)) for i, entry in enumerate(raw))
            for j in range(length):
                true_tail = sum(Q(entry, 1 << (i + 1)) for i, entry in enumerate(raw[j:]))
                phase = (value * (1 << j)) % 1
                assert true_tail.__floor__() == int(final == 2)
                assert (phase >= Q(1, 2)) == (final == 0)
                for width in (1, (length - j + 1) // 2, length - j):
                    partial = sum(Q(entry, 1 << (i + 1)) for i, entry in enumerate(raw[j:j + width]))
                    assert partial < 1
                    checked += 1
    for digits in product((0, 1), repeat=10):
        difference = sum((a == b == 1) - (a == b == 0) for a, b in zip(digits, digits[1:]))
        assert difference == 2 * sum(digits) - len(digits) + 1 - digits[0] - digits[-1]
        checked += 1
    return checked


def check_finite_point_and_sign_bounds():
    checked = 0
    for raw in product(range(3), repeat=7):
        positions = [i for i, count in enumerate(raw) for _ in range(count)]
        for width in range(2, 8):
            crowded = sum(
                any(i != j and 2 * abs(left - right) <= width for j, right in enumerate(positions))
                for i, left in enumerate(positions)
            )
            excess = sum(
                max(0, sum(start < position <= start + width for position in positions) - 1)
                for start in range(-width, len(raw))
            )
            assert crowded * (width // 2) <= 2 * excess
            checked += 1

    for denominator in range(4, 21):
        positive, negative = Q(2, denominator), Q(1, denominator)
        empty = 1 - positive - negative
        for bins in range(1, 21):
            first_negative = sum(empty**j * negative for j in range(bins))
            assert first_negative == (1 - empty**bins) / 3
            checked += 1
    for lead in range(4, 11):
        for magnitude in (Q(1), Q(3, 2), Q(15, 8)):
            for sign in (-1, 1):
                for noise in (Q(-7, 16), Q(0), Q(7, 16)):
                    tail = (sign * magnitude + noise) / 2**lead
                    assert 0 < abs(tail) < Q(1, 2)
                    assert (tail % 1 >= Q(1, 2)) == (sign < 0)
                    checked += 1

    for radix in (2, 3, 5):
        for span in range(1, 9):
            gap = Q(1, radix ** (span + 1))
            for kept in (Q(0), Q(1, 2), 1 - gap):
                for removed in (Q(0), gap / 2, gap, gap * 2, Q(5, 3), Q(4)):
                    carry = (kept + removed).__floor__()
                    assert carry <= removed + int(removed >= gap) <= (1 + 1 / gap) * removed
                    checked += 1
    for stretch in range(8, 41):
        period = 4 * stretch
        positive = (1 << (3 * stretch)) + (1 << (2 * stretch - 1))
        shared = 1 << (period - 3 * stretch // 2)
        x = positive + shared + 3
        y = shared + 4
        signed = x - y
        assert x.bit_count() == 5 and y.bit_count() == 2
        assert signed.bit_count() * 2 == period
        assert 0 < signed < (1 << period) - 1
        checked += 1
    return checked


def reciprocal_bounds(stretch, precision, sign, keep=None):
    """Bound the reciprocal series in integer units of 2**(-precision)."""
    scale = 1 << precision
    terms = precision // stretch + 2
    lower = sum(
        scale // ((1 << (stretch * n)) + sign)
        for n in range(1, terms + 1)
        if keep is None or keep[n]
    )
    # Each term loses less than one unit and the omitted geometric tail is less than one unit.
    return lower, lower + terms + 1


def certified_floor(bounds, guard):
    lower, upper = bounds
    assert lower >> guard == (upper - 1) >> guard
    return lower >> guard


def add_bounds(left, right):
    return left[0] + right[0], left[1] + right[1]


def subtract_bounds(left, right):
    return left[0] - right[1], left[1] - right[0]


def aligned_coefficients(tau, n):
    e = (n & -n).bit_length() - 1
    odd_weight = tau[n >> e]
    x = tau[n]
    y = 2 * e * odd_weight
    p = x if e == 0 else 0
    m = tau[n // 4] if e >= 2 else 0
    b = x - p
    assert x == (e + 1) * odd_weight
    assert y == m + b and x - y == p - m == (1 - e) * odd_weight
    return x, y, p, m, b


def put_bits(raw, coefficient, source_column):
    for bit in range(coefficient.bit_length()):
        column = source_column - bit
        assert column >= 1
        if column < len(raw):
            raw[column] += (coefficient >> bit) & 1


def prefix_floors(scaled_floor, width):
    return [scaled_floor >> (width - j) for j in range(width + 1)]


def prefix_carries(raw, floors):
    head = 0
    carries = [floors[0]]
    for j in range(1, len(raw)):
        head = 2 * head + raw[j]
        carries.append(floors[j] - head)
        assert carries[j] >= 0
        assert raw[j] + carries[j] == (floors[j] & 1) + 2 * carries[j - 1]
    return carries


def check_actual_streams(stretch, width, tau, omega, squarefree):
    guard = 4 * stretch + 64
    precision = width + guard
    x = reciprocal_bounds(stretch, precision, -1)
    y = reciprocal_bounds(2 * stretch, precision + 1, -1)
    z = reciprocal_bounds(stretch, precision, 1)
    m = reciprocal_bounds(4 * stretch, precision, -1)
    p, b = add_bounds(z, m), subtract_bounds(y, m)
    f = reciprocal_bounds(stretch, precision, -1, squarefree)
    xh, yh, zh, ph, mh, bh, fh = [
        prefix_floors(certified_floor(bounds, guard), width) for bounds in (x, y, z, p, m, b, f)
    ]

    raw_streams = [[0] * (width + 1) for _ in range(6)]
    internal = [0] * (width + 1)
    limit = len(tau) - 1
    assert stretch * (limit + 1) - (2 * (limit + 1)).bit_length() > width
    for n in range(1, limit + 1):
        coefficients = aligned_coefficients(tau, n)
        for raw, coefficient in zip(raw_streams, (*coefficients, 1 << omega[n])):
            put_bits(raw, coefficient, stretch * n)
        _, y_coefficient, _, m_coefficient, b_coefficient = coefficients
        sum_internal = 0
        for scale_bits in range(1, y_coefficient.bit_length() + 1):
            denominator = 1 << scale_bits
            carry = ((m_coefficient % denominator) + (b_coefficient % denominator)) // denominator
            j = stretch * n - scale_bits
            assert j >= 0
            if j <= width:
                internal[j] += carry
            sum_internal += carry
        assert sum_internal == m_coefficient.bit_count() + b_coefficient.bit_count() - y_coefficient.bit_count()

    xc, yc, pc, mc, bc, fc = [
        prefix_carries(raw, floors) for raw, floors in zip(raw_streams, (xh, yh, ph, mh, bh, fh))
    ]
    borrows = []
    narrower = []
    for j in range(width + 1):
        rollover_p = xh[j] - ph[j] - bh[j]
        rollover_m = yh[j] - mh[j] - bh[j]
        borrow = xh[j] - yh[j] - zh[j]
        borrow_narrow = ph[j] - mh[j] - zh[j]
        assert all(value in (0, 1) for value in (rollover_p, rollover_m, borrow, borrow_narrow))
        assert borrow == borrow_narrow + rollover_p - rollover_m
        assert xc[j] == pc[j] + bc[j] + rollover_p
        assert yc[j] == mc[j] + bc[j] + rollover_m - internal[j]
        assert yc[j] - xc[j] + borrow == mc[j] - pc[j] + borrow_narrow - internal[j]
        if j:
            assert (zh[j] & 1) == (xh[j] & 1) - (yh[j] & 1) + 2 * borrows[j - 1] - borrow
        borrows.append(borrow)
        narrower.append(borrow_narrow)

    signed_ones = sum(digit & 1 for digit in zh[1:])
    squarefree_ones = sum(digit & 1 for digit in fh[1:])
    assert signed_ones == sum(raw_streams[0]) - sum(raw_streams[1]) + sum(
        y_c - x_c + borrow for x_c, y_c, borrow in zip(xc[:-1], yc[:-1], borrows[:-1])
    ) + xc[-1] - yc[-1] - xc[0] + yc[0] + borrows[0] - borrows[-1]
    print(
        f"finite k={stretch}, N={width}: signed ones {signed_ones}, "
        f"squarefree ones {squarefree_ones}, original/narrow borrows "
        f"{sum(borrows[:-1])}/{sum(narrower[:-1])}, squarefree carries {sum(fc[:-1])}"
    )
    return width + 1


def main():
    alias_checks = check_diagonal_and_transverse_tests()
    word_checks = check_word_residues_and_seam()
    point_checks = check_finite_point_and_sign_bounds()
    a_upper = Q(1, 2) + Q(1, 4) + Q(1, 16) + Q(1, 256) + Q(1, 32768)
    assert 2 - (2 - Q(1339116, 10**6)) / a_upper < Q(6, 5)
    assert Q(1, 2) - Q(1339116, 6 * 10**6) == Q(276814, 10**6)
    assert Q(1, 2) - Q(1339103, 6 * 10**6) < Q(27681617, 10**8)
    width = 4096
    tau, omega, squarefree = source_data(width + 4 * 64 + 70)
    clock_checks = sum(
        check_actual_streams(k, width, tau, omega, squarefree) for k in (1, 2, 3, 4, 16, 32, 64)
    )
    print(f"exact checks: {alias_checks} alias, {word_checks} word/seam, {point_checks} point/sign, {clock_checks} clock")


if __name__ == "__main__":
    main()
