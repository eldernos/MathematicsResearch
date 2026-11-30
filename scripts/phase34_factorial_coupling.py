#!/usr/bin/env python3
"""Exact checks for the Phase 34 factorial clocks and Euler brackets."""

from fractions import Fraction

from phase31_classical_frontiers import e_prefix
from phase33_factorial import digits, mixed, stages


def convergents():
    """Yield Euler's convergents, starting at 2/1."""
    p_older, p_old = 0, 1
    q_older, q_old = 1, 0
    index = 0
    while True:
        if index == 0:
            coefficient = 2
        elif index % 3 == 2:
            coefficient = 2 * ((index + 1) // 3)
        else:
            coefficient = 1
        p_older, p_old = p_old, coefficient * p_old + p_older
        q_older, q_old = q_old, coefficient * q_old + q_older
        yield p_old, q_old
        index += 1


def block(base, rows, stage, shift=Fraction()):
    numerator, denominator, endpoint = rows[stage]
    width = endpoint - rows[stage - 1][2]
    shifted_numerator = numerator * shift.denominator + denominator * shift.numerator
    prefix = base**endpoint * shifted_numerator // (denominator * shift.denominator)
    return digits(prefix, base, width)


def check_clocks(base, exponent, start, stop):
    coarse_base = base**exponent
    fine_rows = stages(base, stop)
    coarse_rows = stages(coarse_base, stop)
    previous_quiet = []
    covered = fine_count = coarse_count = marks = quiet_edges = 0
    for m in range(start, stop + 1):
        _, _, left = fine_rows[m - 1]
        numerator, denominator, right = fine_rows[m]
        coarse_left = exponent * coarse_rows[m - 1][2]
        coarse_right = exponent * coarse_rows[m][2]
        assert right - coarse_right == exponent - 1 + (right + 1) % exponent
        assert coarse_left < left
        if coarse_right - left < exponent:
            previous_quiet.clear()
            continue
        covered += 1

        fine = block(base, fine_rows, m)
        coarse = block(coarse_base, coarse_rows, m)
        expanded = [
            digit for group in coarse for digit in digits(group, base, exponent)
        ]
        assert expanded[left - coarse_left :] == fine[: coarse_right - left]

        fine_mixed = mixed(fine)
        coarse_mixed = mixed(coarse)
        fine_count += fine_mixed
        coarse_count += coarse_mixed
        if fine_mixed or coarse_mixed:
            marks += 1
            previous_quiet.clear()
            continue

        if previous_quiet:
            old_numerator, old_denominator, _ = fine_rows[m - 1]
            current_prefix = base**left * numerator // denominator
            old_prefix = base**left * old_numerator // old_denominator
            inserted = current_prefix - old_prefix
            assert inserted in (0, 1)
            assert expanded[left - coarse_left - 1] == fine[0]
            allowed = (base - 1, 0) if inserted else (fine[0], fine[0])
            assert (previous_quiet[-1], fine[0]) == allowed
            quiet_edges += 1
        previous_quiet = (previous_quiet + [fine[0]])[-3:]
        assert previous_quiet != [0, 0, 0]

    assert covered
    print("clocks", base, coarse_base, start, stop,
          covered, fine_count, coarse_count, marks, quiet_edges)


def check_brackets(base, start, stop):
    rows = stages(base, stop + 2)
    precision = rows[-1][2]
    truth = e_prefix(base, precision)
    path = convergents()
    first, second = next(path), next(path)
    index = excluded = zero_pairs = 0
    for m in range(start, stop + 1):
        numerator, denominator, endpoint = rows[m]
        next_endpoint = rows[m + 1][2]
        scale = base**endpoint
        next_scale = base**next_endpoint
        step = Fraction(scale, next_scale)
        while first[1] * second[1] < 4 * next_scale:
            first, second = second, next(path)
            index += 1
        p, q = first
        p_next, q_next = second
        sign = (-1)**(index + 1)
        assert p * q_next - p_next * q == sign
        first_det = denominator * p - numerator * q
        second_det = denominator * p_next - numerator * q_next
        assert q_next * first_det - q * second_det == sign * denominator
        assert first_det % denominator == (-numerator * q) % denominator

        lo, hi = sorted((Fraction(scale * p, q), Fraction(scale * p_next, q_next)))
        assert hi - lo <= step / 4
        unit = base**(precision - endpoint)
        assert lo < Fraction(truth + 1, unit)
        assert hi > Fraction(truth, unit)
        assert lo.numerator // lo.denominator <= truth // unit <= hi.numerator // hi.denominator

        floors = {lo.numerator // lo.denominator, hi.numerator // hi.denominator}
        hits_band = any(lo < integer + 2 * step and hi >= integer + step
                        for integer in floors)
        excluded += not hits_band
        following_width = rows[m + 2][2] - next_endpoint
        if (following_width >= 4 and not any(block(base, rows, m + 1))
                and not any(block(base, rows, m + 2))):
            zero_pairs += 1
            next_width = next_endpoint - endpoint
            true_block = truth // base**(precision - next_endpoint) % base**next_width
            assert true_block == 1
            assert hits_band
            for cf_num, cf_den in (first, second):
                phase = Fraction((scale * cf_num) % cf_den, cf_den)
                assert 3 * step / 4 <= phase < 9 * step / 4

    print("brackets", base, start, stop, excluded, zero_pairs)


def check_zero_pattern(exponent, start, stop):
    """Use a translated factorial path with a prescribed finite zero packet."""
    fine = stages(2, stop + 4)
    coarse = stages(2**exponent, stop + 4)
    anchor_num, anchor_den, _ = fine[-1]
    prefix = sum(Fraction(1, 2**fine[m][2]) for m in range(start - 1, stop + 3))
    shift = prefix - Fraction(anchor_num, anchor_den)
    positions = set()
    for m in range(start, stop + 1):
        left = fine[m - 1][2]
        assert not any(block(2, fine, m, shift))

        coarse_block = block(2**exponent, coarse, m, shift)
        start_offset = left - exponent * coarse[m - 1][2]
        index, place = divmod(start_offset - 1, exponent)
        expected = [0] * len(coarse_block)
        expected[index] = 2**(exponent - 1 - place)
        assert coarse_block == expected
        assert mixed(coarse_block)
        positions.add(index + 1)
    assert positions == ({1} if exponent == 2 else {1, 2})
    print("zero pattern", exponent, start, stop, *sorted(positions))


def check_quiet_wrap(stage):
    """Exercise the permitted maximal-to-zero transition in a translated path."""
    fine, coarse = stages(2, stage), stages(4, stage)
    numerator, denominator, endpoint = fine[stage]
    shift = 2 + Fraction(1, 2**(endpoint + 1)) - Fraction(numerator, denominator)
    for base, rows in ((2, fine), (4, coarse)):
        assert set(block(base, rows, stage - 1, shift)) == {base - 1}
        assert set(block(base, rows, stage, shift)) == {0}
    print("quiet wrap", stage)


def main():
    for base, exponent in ((2, 2), (2, 3), (3, 2), (6, 2), (10, 2)):
        check_clocks(base, exponent, 64, 511)
    for base in (2, 3, 6, 10):
        check_brackets(base, 64, 511)
    for exponent in (2, 3):
        check_zero_pattern(exponent, 128, 159)
    check_quiet_wrap(128)


if __name__ == "__main__":
    main()
