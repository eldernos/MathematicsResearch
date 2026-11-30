#!/usr/bin/env python3
"""Positive-term fixed-point enclosure for the normalized reciprocal Lambert value."""

from fractions import Fraction

from phase28_reciprocal_stoneham import interval_rational


def enclose_value(outer_cutoff):
    """Use the rational bounds on 1-1/A(4^-m), with no coefficient recurrence."""
    precision = 2*outer_cutoff + 32
    unit = 1 << precision
    lower = upper = 0
    for m in range(1, outer_cutoff + 1):
        if m % 3 == 0:
            continue
        power = 3
        inner_lower = terms = 0
        while m*(power - 1) <= precision:
            exponent = precision - m*(power - 1)
            inner_lower += (1 << exponent) // power
            terms += 1
            power *= 3
        # Past the first omitted power the whole inner tail is below one unit.
        inner_upper = inner_lower + terms + 1
        lower += unit * inner_lower // (unit + inner_lower)
        upper += -(-unit * inner_upper // (unit + inner_upper))
    upper += -(-(1 << 32) // 6)
    return Fraction(lower, unit), Fraction(upper, unit)


def denominator_certificate():
    small = enclose_value(512)
    fine = enclose_value(8192)
    assert small[0] < fine[0] <= fine[1] < small[1]
    simplest, _ = interval_rational(*fine)
    assert fine[0] <= simplest <= fine[1]
    assert simplest.denominator > 10**2400
    return len(str(simplest.denominator))


if __name__ == "__main__":
    print("Decimal length of the exact minimum denominator", denominator_certificate())
