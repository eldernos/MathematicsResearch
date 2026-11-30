#!/usr/bin/env python3
"""Exact controls for the Phase 33 ordinary Lambert deductions."""

from fractions import Fraction
from itertools import product


def discrepancy_constants():
    rate = Fraction(51, 100000)
    charged = Fraction(8227, 10000) - Fraction(669558, 1000000)
    gap = Fraction(11, 2000)
    assert charged / 300 > rate
    d = Fraction(127, 128)
    assert d / 2**7 > gap
    bounds = [(r + 1) * rate + d / 2**(r + 2) for r in range(6, 10)]
    bounds.append(11 * rate)
    assert min(bounds) > gap
    for m in range(1, 601):
        for r in range(1, 301):
            assert 300 * (min(m, r) + 1) >= (r + 1) * min(m, 300)
    return min(bounds)


def short_arc_controls():
    accepted = 0
    for den in (127, 251, 509, 1021):
        for num in range(den):
            order = [Fraction(num * 2**i % den, den) for i in range(8)]
            phases = sorted(set(order))
            gaps = [right - left for left, right in zip(phases, phases[1:])]
            gaps.append(1 + phases[0] - phases[-1])
            width = 1 - max(gaps)
            if width < Fraction(1, 3):
                assert max(min(x, 1-x) for x in phases) <= Fraction(128, 127)*width
                accepted += 1
    return accepted


def incompatible_cycles():
    checked = 0
    for length in range(4, 11):
        words = ((0,)*(length-1) + (1,), (0, 1, 1, 0))
        for period in product((0, 1), repeat=length):
            double = period * 2
            assert not all(any(double[i:i+len(word)] == word for i in range(length))
                           for word in words)
            checked += 1
    return checked


if __name__ == "__main__":
    print("Minimum certified gap among the five short-arc cases", discrepancy_constants())
    print("Short eight-point arcs checked", short_arc_controls())
    print("Periodic controls checked", incompatible_cycles())
