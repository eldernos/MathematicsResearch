#!/usr/bin/env python3
"""Finite certificates for the character, algebra and measure calculations."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb


KINDS = ("product", "sum", "quotient")
TARGETS = ("rational", "sqrt2", "indeterminate")
ROWS = tuple(product(range(-2, 3), repeat=2))


def require(condition, context):
    if not condition:
        raise ValueError(str(context))


def specialize(power, target):
    """Represent a**power in the basis 1, in 1 and sqrt(2), or formally."""
    if target == "rational":
        return 0, Fraction(3, 2) ** power
    if target == "sqrt2":
        return power % 2, Fraction(2 ** (power // 2))
    return power, Fraction(1)


def substituted(kind, polynomial, target):
    """Substitute X=z and the indicated Y into a polynomial in X,Y,a."""
    result = Counter()
    for (i, j, t), coefficient in polynomial.items():
        if kind == "product":
            terms = [(i - j, t + j, 1)]
        elif kind == "sum":
            terms = [(i + l, t + j - l, comb(j, l) * (-1) ** l)
                     for l in range(j + 1)]
        else:
            terms = [(i + j, t + j, 1)]
        for z_power, a_power, factor in terms:
            basis_power, scale = specialize(a_power, target)
            result[z_power, basis_power] += coefficient * factor * scale
    return {monomial: value for monomial, value in result.items() if value}


def check_characters():
    for target, (h, k) in product(TARGETS, ROWS):
        exponent, scale = specialize(1, target)
        cases = (
            ("product", h, k, Counter({(1, 0): h, (-1, exponent): k * scale})),
            ("sum", h, k, Counter({(1, 0): h - k, (0, exponent): k * scale})),
        )
        quotient = Counter({(1, 0): k})
        quotient[1, exponent] += h * scale
        for kind, x_coeff, y_coeff, expected in (*cases, ("quotient", k, h, quotient)):
            actual = substituted(kind, {(1, 0, 0): x_coeff, (0, 1, 0): y_coeff}, target)
            expected = {monomial: value for monomial, value in expected.items() if value}
            require(actual == expected, (kind, target, h, k))
            nonconstant = any(z_power for z_power, _ in actual)
            if kind == "product" or (kind == "quotient" and target != "rational"):
                require(nonconstant == ((h, k) != (0, 0)), (kind, target, h, k))
            if kind == "sum":
                require(nonconstant == (h != k), (kind, target, h, k))
    for a in (Fraction(-7, 5), Fraction(-2), Fraction(1, 3), Fraction(3, 2), Fraction(0)):
        h, k = a.denominator, -a.numerator
        require((h, k) != (0, 0) and h * a + k == 0, ("rational quotient", a))
        for b, n, z in product((2, 3, 10), range(8), (Fraction(2, 7), Fraction(5, 9))):
            require((b ** n * (h * (a * z) + k * z)) % 1 == 0, (a, b, n, z))
    print("PASS character matrices and rational proportionality")


def rank(columns):
    pivots = {}
    for column in columns:
        while column:
            pivot = min(column)
            factor = column[pivot]
            if pivot not in pivots:
                pivots[pivot] = {term: value / factor for term, value in column.items()}
                break
            for term, value in pivots[pivot].items():
                remainder = column.get(term, 0) - factor * value
                if remainder:
                    column[term] = remainder
                else:
                    column.pop(term, None)
    return len(pivots)


def check_algebra():
    over_field = {
        "product": {(1, 1, 0): 1, (0, 0, 1): -1},
        "sum": {(1, 0, 0): 1, (0, 1, 0): 1, (0, 0, 1): -1},
        "quotient": {(0, 1, 0): 1, (1, 0, 1): -1},
    }
    over_q = {
        "rational": {
            "product": {(1, 1, 0): 2, (0, 0, 0): -3},
            "sum": {(1, 0, 0): 2, (0, 1, 0): 2, (0, 0, 0): -3},
            "quotient": {(0, 1, 0): 2, (1, 0, 0): -3},
        },
        "sqrt2": {
            "product": {(2, 2, 0): 1, (0, 0, 0): -2},
            "sum": {(2, 0, 0): 1, (1, 1, 0): 2, (0, 2, 0): 1, (0, 0, 0): -2},
            "quotient": {(0, 2, 0): 1, (2, 0, 0): -2},
        },
        "indeterminate": {},
    }
    for kind, target in product(KINDS, TARGETS):
        require(not substituted(kind, over_field[kind], target), (kind, target, "over F"))
        generator = over_q[target].get(kind, {})
        require(not substituted(kind, generator, target), (kind, target, "over Q"))
        degree = max((i + j for i, j, _ in generator), default=6)
        for bound in range(6):
            monomials = [(i, j, 0) for i in range(bound + 1) for j in range(bound - i + 1)]
            image_rank = rank(substituted(kind, {term: 1}, target) for term in monomials)
            nullity = len(monomials) - image_rank
            expected = comb(bound - degree + 2, 2) if bound >= degree else 0
            require(nullity == expected, (kind, target, bound, nullity, expected))
    print("PASS relation generators and rational-field ranks through degree 5")


def check_cofactors():
    # Represent a rational linear combination of 1 and sqrt(2) in that basis.
    targets = ((1, 0), (0, 1), (1, 1))
    for row in product(range(-2, 3), repeat=3):
        numerator = tuple(sum(k * value for k, value in zip(row, basis))
                          for basis in zip(*targets))
        vanishes = numerator == (0, 0)
        require(vanishes == (row[0] == row[1] == -row[2]), row)
        if row.count(0) >= 1 and any(row):
            require(not vanishes, ("cofactor sublist", row))
    require(tuple(sum(k * v for k, v in zip((1, 1, -1), basis))
                  for basis in zip(*targets)) == (0, 0), "cofactor triple")
    print("PASS dependent cofactor triple with independent pairs")


def orbit(base, value, length):
    value %= 1
    for _ in range(length):
        yield value
        value = (base * value) % 1


def disc_measure(points):
    counts = Counter(points)
    size = counts.total()
    return {point: Fraction(count, size) for point, count in counts.items()}


def verify_measures(base, a, n):
    z = Fraction(2, 7)
    target = list(orbit(base, a, n))
    pairs = list(zip(orbit(base, z, n), orbit(base, a - z, n)))
    # These are the actual paired orbit samples. Only the recovery and
    # phase identities are exact here. Product mixing is a limit statement.
    require(disc_measure((x + y) % 1 for x, y in pairs) == disc_measure(target),
            ("finite orbit recovery", base, n))
    for h, k in ROWS:
        lhs = Counter((h * x + k * y) % 1 for x, y in pairs)
        rhs = Counter(orbit(base, (h - k) * z + k * a, n))
        require(lhs == rhs, ("finite orbit character", base, n, h, k))

    # On the product grid each phase r represents the exact root exp(2*pi*i*r).
    # A nontrivial rotation preserving the phase histogram forces its sum to zero.
    modulus = 7
    grid_pairs = [(u, (v - u) % 1)
                  for u in (Fraction(i, modulus) for i in range(modulus)) for v in target]
    require(disc_measure((x + y) % 1 for x, y in grid_pairs) == disc_measure(target),
            ("product pushforward recovery", base, n))
    for h, k in ROWS:
        phases = disc_measure((h * x + k * y) % 1 for x, y in grid_pairs)
        if h == k:
            require(phases == disc_measure((k * v) % 1 for v in target),
                    ("product diagonal", base, n, h, k))
        else:
            rotation = Fraction(h - k, modulus) % 1
            require(rotation and {(p + rotation) % 1: w for p, w in phases.items()} == phases,
                    ("product off-diagonal cancellation", base, n, h, k))
    return target


def check_controls():
    rational = verify_measures(2, Fraction(1, 3), 12)
    require(disc_measure(rational) == {Fraction(1, 3): Fraction(1, 2),
                                       Fraction(2, 3): Fraction(1, 2)}, "rational orbit")
    require(set(3 * v % 1 for v in rational) == {0}, "rational (3,3) diagonal")
    print("PASS rational two-cycle, exact recovery and Fourier identity")

    # Cyclic binary de Bruijn word of order 4.
    digits = "0000100110101111"
    normal_control = verify_measures(2, Fraction(int(digits, 2), 2 ** len(digits) - 1), 16)
    require(sorted(16 * v // 1 for v in normal_control) == list(range(16)),
            "one point per dyadic cell")
    print("PASS finite uniform control on all 16 dyadic cells and Fourier identity")

    digits = ""
    endpoints = []
    for block in range(1, 4):
        length = 2 ** block * (1 + len(digits))
        digits += str((block - 1) % 2) * length
        endpoints.append((len(digits), length))
    truncation = Fraction(int(digits, 3), 3 ** len(digits))
    for (n, length), center in zip(endpoints[1:], (Fraction(1, 2), Fraction(0))):
        target = verify_measures(3, truncation, n)
        near = sum(abs(v - center) <= Fraction(1, 27) for v in target)
        require(near >= length - 2 and 2 * near > n, (n, length, center, near))
    print("PASS alternating-block controls near 1/2 and 0, exact recovery and Fourier identity")


if __name__ == "__main__":
    check_characters()
    check_algebra()
    check_cofactors()
    check_controls()
