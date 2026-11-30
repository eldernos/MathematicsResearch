#!/usr/bin/env python3
"""Exact checks of the stretched coefficient comparisons and marked columns."""

from fractions import Fraction
from math import gcd, isqrt, prod


STRETCHES = (1, 2, 3, 4, 6, 9, 12, 18, 36, 72, 108)
FAMILIES = ("ordinary", "signed", "odd", "squarefree")


def orders(value):
    result = {}
    divisor = 2
    while divisor * divisor <= value:
        while value % divisor == 0:
            result[divisor] = result.get(divisor, 0) + 1
            value //= divisor
        divisor += 1
    if value > 1:
        result[value] = 1
    return result


def coefficients(factors):
    odd_count = prod(e + 1 for q, e in factors.items() if q != 2)
    two_order = factors.get(2, 0)
    return {
        "ordinary": (1 + two_order) * odd_count,
        "signed": (1 - two_order) * odd_count,
        "odd": odd_count,
        "squarefree": 1 << len(factors),
    }


def valuation(value):
    magnitude = abs(value)
    assert magnitude > 0
    return (magnitude & -magnitude).bit_length() - 1


def check_coefficients():
    comparisons = 0
    for r in range(1, 1025):
        factors = orders(r)
        actual = coefficients(factors)
        divisors = [d for d in range(1, r + 1) if r % d == 0]
        assert actual["ordinary"] == len(divisors)
        assert actual["signed"] == sum(1 if d % 2 else -1 for d in divisors)
        assert actual["odd"] == sum(d % 2 for d in divisors)
        assert actual["squarefree"] == sum(
            all(d % (q * q) for q in factors) for d in divisors
        )
        for k in STRETCHES:
            physical_factors = orders(k * r)
            tau = coefficients(physical_factors)["ordinary"]
            repeats = sum(e - 1 for e in physical_factors.values())
            reference = valuation(tau)
            for family in FAMILIES:
                value = actual[family]
                if value:
                    extra = len(orders(k if family == "squarefree" else 2 * k))
                    assert abs(value) <= tau
                    assert abs(valuation(value) - reference) <= repeats + extra
                    assert abs(value) <= 1 << (reference + 2 * repeats)
                comparisons += 1
    return comparisons


def check_marked_columns():
    m, p = 5 * 7, 101
    assert not any(p % d == 0 for d in range(2, isqrt(p) + 1))
    midpoints = 0
    endpoints = 0
    for k in STRETCHES:
        for length in range(1, 9):
            denominator = 1 << (length + 1)
            for u in range(1 << length):
                for family in ("ordinary", "signed", "odd"):
                    q = 3 if family == "odd" else 2
                    exponent = (-2 * u) % denominator if family == "signed" else 2 * u
                    anchor = k * q**exponent
                    assert gcd(m, 2 * k * q) == gcd(p, anchor * m) == 1
                    r = q**exponent * m * p
                    j = len(orders(m)) + length + 1
                    n = anchor * m * p - j
                    assert k * r - (n - 1) == j + 1
                    value = coefficients(orders(r))[family]
                    phase = Fraction(value, 1 << (j + 1)) % 1
                    assert phase == Fraction(2 * u + 1, denominator)
                    assert phase * (1 << length) // 1 == u
                    midpoints += 1
            for d in range(1, length + 2):
                r = m * p
                j = len(orders(m)) + d
                n = k * m * p - j
                assert k * r - (n - 1) == j + 1
                phase = Fraction(coefficients(orders(r))["squarefree"], 1 << (j + 1))
                assert phase == Fraction(1, 1 << d)
                word = (1 << (length - d)) if d <= length else 0
                lower = Fraction(word, 1 << length)
                upper = Fraction(word + 1, 1 << length)
                assert lower <= phase < upper <= 1
                assert upper - phase == Fraction(1, 1 << (length if d <= length else d))
                assert (phase + (upper - phase) / 2) * (1 << length) // 1 == word
                endpoints += 1
    return midpoints, endpoints


if __name__ == "__main__":
    comparisons = check_coefficients()
    midpoints, endpoints = check_marked_columns()
    print(f"{comparisons} coefficient comparisons, {midpoints} midpoints, "
          f"{endpoints} squarefree endpoints")
