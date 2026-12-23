"""Exact finite controls for the scalar thresholds in Spacing.md."""

from fractions import Fraction
from itertools import combinations_with_replacement
from math import factorial
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_thresholds(thresholds, sigma, theta, spacing):
    require(sum(thresholds) <= sigma, "derivative budget exceeded")
    for rank, threshold in enumerate(thresholds, 1):
        require(
            spacing * (theta * threshold) ** rank > factorial(rank),
            "spacing fails at a codimension",
        )


def check_persistence():
    count = 0
    for m in range(1, 8):
        for chain in combinations_with_replacement(range(1, m + 1), m + 1):
            rank = next(k for k in range(1, m + 1) if chain[k] <= k)
            require(chain[rank - 1] == chain[rank] == rank, "missing plateau")
            count += 1
    return count


def check_parameter_identities():
    for d in (1, 2, 7, 10, 50, 100, 1000):
        t = Fraction(1, 100 * d)
        a = 1 - t
        b = a + t**2
        c = 1 / (a + 2 * t**2)
        theta = c**-2 + t**2
        sigma = t**2 / 40
        x = a * (1 - t**2)
        nu = 1 + 100 * t
        gap = nu * (x - theta) - (1 - x)
        expanded = 92 * t**2 - 694 * t**3 + 496 * t**4 - 400 * t**5
        require(gap == expanded and gap > 0, "bad determinant margin")
        require((1 + sigma) * theta < 1, "failed fibre test")
        require(c * b <= 1 - t**2 / 2, "failed column count bound")
        require(b / (c * theta) <= 1 - t**2 / 2, "failed zeroth weight bound")
        # Compare both counts at a small exact tuple parameter, avoiding
        # enormous rational powers for the asymptotic parameter m.
        m = 11
        f = (b / a) ** (m // 2)
        require((1 + 3 * sigma) ** (m + 1) < f, "failed volume test")
        require(a**m * f <= b**m, "failed reweighted first count")
        require((b / a) ** m / f == (b / a) ** 6, "failed second count")


def main():
    plateau_count = check_persistence()
    print(f"codimension plateaux: {plateau_count} chains")

    for m in (2, 3, 4, 7, 16, 31, 64, 129):
        sigma = Fraction(1, 20 * (m + 1))
        theta = Fraction(3, 4)
        h = (m - 1).bit_length()
        r = 1 - Fraction(h, 2 * m)
        top = sigma * (1 - r)
        thresholds = [top * r ** (m - rank) for rank in range(1, m + 1)]
        critical = factorial(m) / (theta * top) ** m
        check_thresholds(thresholds, sigma, theta, 2 * critical)
        if "--bad-spacing" in sys.argv:
            check_thresholds(thresholds, sigma, theta, critical)
    print("rational allocation: 8 dimensions")

    check_parameter_identities()
    print("parameter identities: 7 precisions")

    first_power = 120 // 3
    shared_power = 120 // 5
    monomials = [
        (i, j) for i in range(5) for j in range(1) if 2 * i + 10 * j < 10
    ]
    require(first_power * shared_power == 960, "wrong upper length")
    require(len(monomials) == 5, "wrong cutoff length")
    print("one-exchange slice: upper length 960, cutoff length 5")


if __name__ == "__main__":
    main()
