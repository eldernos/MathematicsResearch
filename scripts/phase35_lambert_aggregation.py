#!/usr/bin/env python3
"""Exact finite checks for the Phase 35 Lambert aggregation proofs."""

from fractions import Fraction
from itertools import combinations_with_replacement, product


def check_discrepancy_constants():
    width = 24
    weights = [min(2 * i + 1, 2 * (width - i) - 1, 20) for i in range(width)]
    mass = sum(weights)
    diagonal = sum(weight**2 for weight in weights)
    assert (mass, diagonal) == (280, 4260)
    for shift in range(-width, width + 1):
        lost = sum(weight for i, weight in enumerate(weights) if not 0 <= i + shift < width)
        assert lost <= shift**2
    kept = 1 - Fraction(1, 1024) - Fraction(8, 2304) - Fraction(1, 10**6)
    coverage = (kept * mass - 8)**2 / (2 * diagonal + Fraction(216, 215) * mass**2)
    rate = Fraction(37, 5000)
    assert (coverage - Fraction(669558, 10**6)) / (width - 1) > rate
    distance = Fraction(127, 128)
    gap = min([(r + 1) * rate + distance / 2**(r + 2) for r in range(3, 7)] + [8 * rate])
    assert gap == 6 * rate + distance / 128
    assert gap < min(distance / 16, Fraction(1, 8))
    assert 1 - gap < Fraction(94785, 10**5) < Fraction(9724401, 10240000)
    assert Fraction(8, 3)**13 > 11 * (3 * 4096)
    assert 2 + Fraction(1001, 999) * 13 < 16
    assert 4096 // 2 > 3 * (2 * (4 * 3 * 16) + 1)
    print(f"weighted coverage {coverage}, transition floor {rate}, discrepancy cap {1 - gap}")


def outgoing_carries(raw, radix, incoming):
    carries = [0] * len(raw)
    digits = [0] * len(raw)
    for i in reversed(range(len(raw))):
        incoming, digits[i] = divmod(raw[i] + incoming, radix)
        carries[i] = incoming
    return carries, digits


def check_local_windows():
    width = 6
    half = width // 2
    cases = 0
    for radix in (2, 3, 5):
        for raw in product(range(4), repeat=width):
            for right_carry in range(4):
                carries, digits = outgoing_carries(raw, radix, right_carry)
                assert sum(raw) == sum(digits) + (radix - 1) * sum(carries) + carries[0] - right_carry
                if not any(digits):
                    assert not any(raw) or carries[0] > 0
                    if carries[half] == 0:
                        assert not any(raw[half:])
                    else:
                        assert min(carries[:half]) >= 1
                        assert sum(raw[:half]) >= (radix - 1) * half - carries[half]
                if all(digit == radix - 1 for digit in digits):
                    assert sum(raw) >= (radix - 1) * width - right_carry
                if radix == 2:
                    for start in range(width):
                        stop = start
                        while stop < width and raw[stop] % 2:
                            stop += 1
                        # An odd pile of size at least 3 can itself start propagation.
                        passes = any(raw[i] >= 2 for i in range(start + 1, min(stop + 1, width)))
                        assert carries[start] >= raw[start] // 2 + int(stop > start and passes)
                cases += 1
    return cases


def check_bundles():
    cases = 0
    for mark in range(1, 128, 2):
        bits = [(mark >> i) & 1 for i in reversed(range(mark.bit_length()))]
        for count in range(2, 13):
            raw = [0] * count.bit_length() + [count * bit for bit in bits]
            carries, _ = outgoing_carries(raw, 2, 0)
            assert sum(carries) == count * mark.bit_count() - (count * mark).bit_count()
            left, _ = outgoing_carries([0] * count.bit_length() + bits, 2, 0)
            right, _ = outgoing_carries([0] * count.bit_length() + [(count - 1) * bit for bit in bits], 2, 0)
            assert all(total >= first + second for total, first, second in zip(carries, left, right))
            cases += 1
    for radix in (2, 3, 5):
        for power in range(1, 10):
            carries, digits = outgoing_carries([0] * power + [radix**power], radix, 0)
            assert carries == [0] + [radix**i for i in range(power)]
            assert digits == [1] + [0] * power
            cases += 1
    return cases


def check_grouped_displacements():
    cases = 0
    for size in range(1, 5):
        for exponents in combinations_with_replacement(range(7), size):
            for anchor in (None, *range(size)):
                choices = [(0,) if i == anchor else (0, 1, 2) for i in range(size)]
                for shifts in product(*choices):
                    moved = [2**(exponent + shift) for exponent, shift in zip(exponents, shifts)]
                    total = sum(moved)
                    if total & (total >> 1) == 0:
                        break
                else:
                    raise AssertionError((exponents, anchor))
                # Split movable weighted units back into their paired sources.
                # Doubling the exponent scale allows each bundle to be split.
                scaled_total = total * 2
                paired_total = sum(value * 2 if i == anchor else value + value
                                   for i, value in enumerate(moved))
                assert scaled_total == paired_total
                assert paired_total & (paired_total >> 1) == 0
                cases += 1
    return cases


def check_word_extensions():
    width = 12
    cases = 0
    for digits in product("01", repeat=width):
        word = "".join(digits)
        for left, right in ((1, 0), (1, 1), (2, 1), (2, 2)):
            anchor = "0" * left + "1" + "0" * right
            for guard in (1, 2, 3):
                bad_left = []
                bad_right = []
                completed = set()
                good = 0
                right_guard = guard if right else 0
                for start in range(guard, width - len(anchor) - right_guard + 1):
                    if not word.startswith(anchor, start):
                        continue
                    middle = start + left
                    end = start + len(anchor)
                    previous = word.rfind("1", start - guard, start)
                    following = word.find("1", end, end + guard) if right else middle
                    if previous < 0:
                        bad_left.append(start)
                    if following < 0:
                        bad_right.append(start)
                    if previous >= 0 and following >= 0:
                        assert left <= middle - previous - 1 <= left + guard - 1
                        if right:
                            assert right <= following - middle - 1 <= right + guard - 1
                        completed.add((previous, following))
                        good += 1
                assert len(completed) == good
                for failures in (bad_left, bad_right):
                    assert all(later - earlier > guard for earlier, later in zip(failures, failures[1:]))
                cases += 1
    return cases


def source_data(limit):
    tau = [0] * (limit + 1)
    omega = [0] * (limit + 1)
    squarefree = [True] * (limit + 1)
    for divisor in range(1, limit + 1):
        if divisor > 1 and not omega[divisor]:
            for n in range(divisor, limit + 1, divisor):
                omega[n] += 1
            for n in range(divisor**2, limit + 1, divisor**2):
                squarefree[n] = False
        for n in range(divisor, limit + 1, divisor):
            tau[n] += 1
    return tau, omega, squarefree


def reciprocal_prefix(stretch, width, sign, squarefree_only=False):
    """Independent prefix from fixed-point bounds on the original reciprocals."""
    guard = 64
    precision = width + guard
    terms = precision // stretch + 2
    scale = 1 << precision
    keep = source_data(terms)[2] if squarefree_only else [True] * (terms + 1)
    lower = sum(scale // ((1 << (stretch * n)) + sign) for n in range(1, terms + 1) if keep[n])
    # Each floor loses less than one unit. The later reciprocals total less than one unit.
    upper = lower + terms + 1
    assert lower >> guard == (upper - 1) >> guard
    return lower >> guard


def check_actual_stream(stretch, width, squarefree_only=False):
    integer_prefix = reciprocal_prefix(stretch, width, -1, squarefree_only)
    terms = (width + 64) // stretch + 2
    tau, omega, _ = source_data(terms)
    assert stretch * (terms + 1) - (terms + 1).bit_length() + 1 > width
    raw = [0] * (width + 1)
    for n in range(1, terms + 1):
        coefficient = (1 << omega[n]) if squarefree_only else tau[n]
        for bit in range(coefficient.bit_length()):
            column = stretch * n - bit
            if coefficient >> bit & 1 and column <= width:
                assert column > 0
                raw[column] += 1
    head = 0
    carries = [integer_prefix >> width]
    for j in range(1, width + 1):
        head = 2 * head + raw[j]
        carried_prefix = integer_prefix >> (width - j)
        carries.append(carried_prefix - head)
        assert carries[j] >= 0
        assert raw[j] + carries[j] == (carried_prefix & 1) + 2 * carries[j - 1]
    lower_window_totals = []
    for horizon in (1, 2, 4, 8, 16):
        lower_total = 0
        for j in range(width - 16 + 1):
            local = 0
            for unit_count in raw[j + 1:j + horizon + 1]:
                local = 2 * local + unit_count
            local_carry = local >> horizon
            assert local_carry <= carries[j]
            assert (local + carries[j + horizon]) >> horizon == carries[j]
            lower_total += local_carry
        lower_window_totals.append(lower_total)
    assert lower_window_totals == sorted(lower_window_totals)
    one_count = (integer_prefix % (1 << width)).bit_count()
    assert one_count == sum(raw) - sum(carries[:-1]) + carries[-1] - carries[0]
    label = "F(2,k)" if squarefree_only else "ordinary E(2^k)"
    print(f"finite {label}, k={stretch}: {one_count}/{width} ones, {sum(carries[:-1])} carries")
    return width + len(lower_window_totals) * (width - 16 + 1)


def check_reciprocal_tests(stretch, stages=80):
    radix = 1 << stretch
    width = stretch * (stages + 1)
    checks = 0
    for sign in (-1, 1):
        oracle = reciprocal_prefix(stretch, width, sign)
        head = Fraction()
        for m in range(1, stages + 1):
            head += Fraction(1, radix**m + sign)
            endpoint = head + Fraction(1, radix**m * (radix - 1))
            correction = Fraction(1 if sign == 1 else 2, radix**(2 * m) * (radix**2 - 1))
            lower, upper = (endpoint - correction, endpoint) if sign == 1 else (endpoint, endpoint + correction)
            scale = radix**(m + 1)
            first = lower * scale // 1
            last = -((-upper * scale) // 1) - 1
            expected = oracle >> (width - stretch * (m + 1))
            assert first <= expected <= last
            residue = Fraction(1, radix - 1) + sum(
                Fraction((-sign)**(m // j) * radix**(m % j), radix**j + sign)
                for j in range(1, m + 1)
            )
            digit = (-((-residue * radix) // 1) - 1 if sign == 1 else residue * radix // 1) % radix
            assert digit == (last if sign == 1 else first) % radix
            if first == last:
                assert first == expected
                assert digit == expected % radix
                checks += 1
    assert checks >= 2 * (stages - 3)
    return checks


def check_borrow(stretch, width=200):
    buffer = 64
    precision = width + buffer
    ordinary = reciprocal_prefix(stretch, precision, -1)
    other = reciprocal_prefix(2 * stretch, precision + 1, -1)
    signed = reciprocal_prefix(stretch, precision, 1)
    previous_borrow = 0
    for j in range(width + 1):
        leading, trailing = divmod(ordinary, 1 << (precision - j))
        other_leading, other_trailing = divmod(other, 1 << (precision - j))
        assert trailing != other_trailing
        borrow = int(trailing < other_trailing)
        signed_leading = signed >> (precision - j)
        assert leading - other_leading - signed_leading == borrow
        if j:
            assert (signed_leading & 1) == (leading & 1) - (other_leading & 1) + 2 * previous_borrow - borrow
        previous_borrow = borrow
    return width + 1


def main():
    check_discrepancy_constants()
    print(f"local carry windows: {check_local_windows()}")
    print(f"bundle carry and superadditivity cases: {check_bundles()}")
    print(f"grouped displacement cases: {check_grouped_displacements()}")
    print(f"multiple-one word extension cases: {check_word_extensions()}")
    stream_checks = sum(check_actual_stream(stretch, 8192, squarefree)
                        for stretch, squarefree in product((1, 2), (False, True)))
    print(f"actual-stream column and finite-window carry checks: {stream_checks}")
    print(f"resolved rational digit checks: {sum(check_reciprocal_tests(k) for k in (1, 2, 3))}")
    print(f"signed borrow comparisons: {sum(check_borrow(k) for k in (1, 2, 3))}")


if __name__ == "__main__":
    main()
