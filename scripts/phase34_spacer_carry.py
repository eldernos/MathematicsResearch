#!/usr/bin/env python3
"""Check finite alignment and carry identities used by the Phase 34 deductions."""

from collections import Counter
from fractions import Fraction


def occurrences(digits, word, start, end):
    return [
        p
        for p in range(start, end - len(word) + 1)
        if digits[p : p + len(word)] == word
    ]


def check_spacer_windows():
    checked = 0
    for base in range(2, 6):
        for stretch in range(1, 8):
            for length in range(1, 4):
                word = [(2 * i + length) % base for i in range(stretch * length)]
                spacer = (word + [0]) * (stretch - 1) + word
                for offset in range(stretch):
                    start = 3
                    copies = [0] * offset + spacer + [0] + spacer
                    width = (len(copies) + stretch - 1) // stretch
                    copies += [0] * (stretch * width - len(copies))
                    digits = [0] * (stretch * start) + copies
                    stop = start + width
                    marked = occurrences(digits, spacer, stretch * start, stretch * stop)
                    assert stretch * start + offset in marked
                    charges = Counter()
                    for position in marked:
                        step = (-position) % stretch
                        aligned = position + step * (stretch * length + 1)
                        assert aligned % stretch == 0
                        assert stretch * start <= aligned <= stretch * (stop - length)
                        assert digits[aligned : aligned + len(word)] == word
                        charges[aligned // stretch] += 1
                    target_count = sum(
                        digits[stretch * p : stretch * p + len(word)] == word
                        for p in range(start, stop - length + 1)
                    )
                    assert max(charges.values()) <= stretch
                    assert len(marked) <= stretch * target_count
                    checked += 1
    return checked


def check_digit_sum_layers():
    checked = 0
    for base in range(2, 9):
        for stretch in range(1, 5):
            digit_sums = [0] * (base**stretch)
            for index in range(1, len(digit_sums)):
                quotient, remainder = divmod(index, base)
                digit_sums[index] = digit_sums[quotient] + remainder
            components = 0
            for level in range(1, stretch * (base - 1) + 1):
                components += sum(
                    left < level <= right
                    for left, right in zip(digit_sums, digit_sums[1:])
                )
            assert components == (base - 1) * base ** (stretch - 1)
            assert 2 * sum(digit_sums) == len(digit_sums) * stretch * (base - 1)
            checked += 1
    return checked


def prime_counts(limit):
    counts = [0] * (limit + 1)
    for number in range(2, limit + 1):
        if counts[number] == 0:
            for multiple in range(number, limit + 1, number):
                counts[multiple] += 1
    return counts


def check_arrival_carries():
    # For n >= 4, q(n) >= ceil(n/2). Beyond n = 2M, at most two
    # terms per ceil(n/2) give the tail bound 2/((b-1)*b^M).
    prefix = 80
    tail_cutoff = prefix + 32
    limit = 2 * tail_cutoff
    counts = prime_counts(limit)
    checked = 0
    for base in range(2, 9):
        for stretch in range(1, 5):
            arrivals = Counter(stretch * n - counts[n] for n in range(1, limit + 1))
            assert min(arrivals) >= 1
            lower = sum(Fraction(count, base**j) for j, count in arrivals.items())
            upper = lower + Fraction(2, (base - 1) * base**tail_cutoff)
            previous_floor = None
            carries = []
            digits = []
            for j in range(prefix + 1):
                lower_scaled = lower * base**j
                upper_scaled = upper * base**j
                floor = lower_scaled.numerator // lower_scaled.denominator
                assert upper_scaled < floor + 1, (base, stretch, j)
                integer_arrivals = sum(
                    arrivals[t] * base ** (j - t) for t in range(1, j + 1)
                )
                carries.append(floor - integer_arrivals)
                if j:
                    digit = floor - base * previous_floor
                    assert 0 <= digit < base
                    assert arrivals[j] + carries[j] == digit + base * carries[j - 1]
                    assert carries[j - 1] >= arrivals[j] // base
                    digits.append(digit)
                previous_floor = floor
            raw = sum(arrivals[j] for j in range(1, prefix + 1))
            assert sum(digits) == raw - (base - 1) * sum(carries[:-1]) + carries[-1] - carries[0]
            checked += prefix
    return checked


if __name__ == "__main__":
    print(f"{check_spacer_windows()} complete spacer windows checked")
    print(f"{check_digit_sum_layers()} digit-sum layer counts checked")
    print(f"{check_arrival_carries()} exact certified carry recurrences checked")
