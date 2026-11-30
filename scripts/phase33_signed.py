#!/usr/bin/env python3
"""Exact finite checks for the signed midpoint and sixteen-column truncation."""

from collections import Counter
from fractions import Fraction
from math import isqrt

from phase25_naf_transfer import naf_digits


def divisor_data(limit):
    tau = [0] * (limit + 1)
    for divisor in range(1, limit + 1):
        for multiple in range(divisor, limit + 1, divisor):
            tau[multiple] += 1
    return tau


def odd_squarefree_omega(m):
    if m % 2 == 0:
        return None
    omega = 0
    for p in range(3, isqrt(m) + 1, 2):
        if m % p == 0:
            m //= p
            if m % p == 0:
                return None
            omega += 1
    return omega + (m > 1)


def raw_columns(limit):
    # |c(r)| <= r and the top NAF bit is at most floor(log2(2r)).
    # In particular a coefficient with r>limit cannot touch these columns.
    tau = divisor_data(limit)
    raw = [0] * (limit + 1)
    for r in range(1, limit + 1):
        two_order = (r & -r).bit_length() - 1
        coefficient = (1 - two_order) * tau[r >> two_order]
        for bit, sign in enumerate(naf_digits(coefficient)):
            column = 3*r - bit
            if column <= limit:
                raw[column] += sign
    return raw


def true_prefix(digits):
    precision = digits + 32
    cutoff = (precision + 2) // 3
    lower = sum((1 << precision) // ((1 << (3*j)) + 1)
                for j in range(1, cutoff + 1))
    # Every term loses less than one unit. The whole omitted tail loses <1 unit.
    result = lower >> 32
    assert result == (lower + cutoff + 1) >> 32
    return result


def samples(digits, width=16):
    raw = raw_columns(digits + width)
    prefix = true_prefix(digits)
    for a in (4, 6):
        midpoint = Fraction(1-a, 8) % 1
        slope = 3 << a
        shifts = set()
        for m in range(1, digits // slope + 2, 2):
            omega = odd_squarefree_omega(m)
            if omega is not None and slope*m - omega - 1 <= digits:
                shifts.add(slope*m - omega - 3)
        summary = Counter()
        for t in shifts:
            local = sum(raw[t+i] << (width-i) for i in range(1, width+1))
            local = Fraction(local, 1 << width) % 1
            word = (prefix >> (digits - t - 2)) % 4
            summary["mixed"] += word in (1, 2)
            summary["target"] += word == int(4*midpoint)
            summary["local_mixed_margin"] += Fraction(5, 16) <= local < Fraction(11, 16)
            displacement = (local - midpoint) % 1
            signed_residual = displacement - (displacement >= Fraction(1, 2))
            assert (Fraction(1, 4) <= local < Fraction(3, 4)) == (
                Fraction(1, 4) - midpoint <= signed_residual < Fraction(3, 4) - midpoint)
        print(f"{digits} digits, a={a}, {len(shifts)} distinct candidates, "
              f"{summary['mixed']} completed mixed, {summary['target']} prescribed word, "
              f"{summary['local_mixed_margin']} inside trimmed local cell")


def main():
    tail_loss = Fraction(16*908184, 3*10**6*2**16)
    assert Fraction(1, 7000) - tail_loss > Fraction(1, 15000)
    print("Sixteen-column exceptional upper density", tail_loss)
    for length in range(1, 9):
        for value in range(1 << length):
            den = 1 << (length + 1)
            a = (-2*value) % den
            assert (1 - a) % den == 2*value + 1
    print("510 exact midpoint identities for word lengths 1 through 8")
    for digits in (8192, 16384):
        samples(digits)


if __name__ == "__main__":
    main()
