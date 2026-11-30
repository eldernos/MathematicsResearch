#!/usr/bin/env python3
"""Exact finite checks of the cap-two matrix, chart, and cutoff calculations."""

from fractions import Fraction as F
from itertools import product
from math import prod


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)]
            for i in range(2)]


def matrix_and_cylinders():
    x = [[F(-1, 2), 1], [1, F(1, 2)]]
    y = [[-2, 2], [2, 2]]
    xy, yx = matmul(x, y), matmul(y, x)
    assert [[xy[i][j] - yx[i][j] for j in range(2)] for i in range(2)] == [[0, 2], [-2, 0]]
    assert x[0][0] * y[0][1] - x[0][1] * y[0][0] != 0

    def step(a, t):
        return (a + t) / (1 + a * (a + t))

    low, high = F(1, 3), F(3, 4)
    gap = step(1, low) - step(2, high)
    assert gap == F(4, 7) - F(11, 26) > 0
    intervals = [(low, high)]
    for depth in range(1, 9):
        intervals = sorted((step(a, left), step(a, right))
                           for left, right in intervals for a in (1, 2))
        bound = gap * F(4, 169) ** (depth - 1)
        assert all(right + bound <= next_left
                   for (_, right), (next_left, _) in zip(intervals, intervals[1:]))
    return len(intervals)


def determinant(rows):
    entries = [row.copy() for row in rows]
    value = F(1)
    for col in range(len(entries)):
        pivot = entries[col][col]
        assert pivot
        value *= pivot
        for row in entries[col + 1:]:
            factor = row[col] / pivot
            for j in range(col, len(row)):
                row[j] -= factor * entries[col][j]
    return value


def moment_curve():
    for d in range(1, 9):
        nodes = [F(1, 3) + F(j + 1, 3 * (d + 1)) for j in range(d)]
        rows = [[k * t ** (k - 1) for k in range(1, d + 1)] for t in nodes]
        expected = prod(range(1, d + 1)) * prod(v - u for j, v in enumerate(nodes)
                                                 for u in nodes[:j])
        assert determinant(rows) == expected > 0


def cutoff_and_inheritance():
    cutoffs = 0
    for guess in range(1, 5):
        for j in range(1, 9):
            hmax = 2 ** j
            for v in range(4 * guess ** 2 * (j + 1) + 2, 4 * guess ** 2 * (j + 1) + 10):
                assert guess ** (2 * guess) * hmax ** (2 * guess ** 2) <= 2 ** (v - 1)
                cutoffs += 1
    # In a chart (t,t+c) with c transcendental from a previous stage,
    # constant directions give h_2*c, also at t=1. Keep both input indices.
    inherited = 0
    for hmax in (2, 4, 8, 16):
        def weight(a):
            return F(1, max(1, abs(a)))

        subtotal = F(0)
        for h1, h2 in product(range(-hmax, hmax + 1), repeat=2):
            if h1 + h2 == 0 and h2 != 0:
                assert (0, h2) == (h1 + h2, h2)
                subtotal += weight(h1) * weight(h2)
                inherited += 1
        assert subtotal == 2 * sum(F(1, u * u) for u in range(1, hmax + 1))
    return cutoffs, inherited


if __name__ == "__main__":
    cylinders = matrix_and_cylinders()
    moment_curve()
    cutoffs, inherited = cutoff_and_inheritance()
    print(f"{cylinders} depth-eight cylinders, 8 moment-curve determinants, "
          f"{cutoffs} cutoff bounds, {inherited} inherited directions")
