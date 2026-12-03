#!/usr/bin/env python3
"""Exact certificates for polynomial-phase digits, using integers and Fraction."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import ceil, comb, factorial, floor, gcd, lcm, prod


def evaluate(coefficients, x):
    value = Q(0)
    for coefficient in reversed(coefficients):
        value = value * x + coefficient
    return value


class Phase:
    """Irrational root given by its minimal polynomial and a rational isolator."""

    def __init__(self, minimal, lo=Q(0), hi=Q(1)):
        self.minimal = tuple(map(Q, minimal))
        self.lo, self.hi = Q(lo), Q(hi)
        self.left_value = evaluate(self.minimal, self.lo)
        assert len(minimal) >= 3 and self.minimal[-1] != 0
        assert self.left_value * evaluate(self.minimal, self.hi) < 0

    def bisect(self):
        mid = (self.lo + self.hi) / 2
        value = evaluate(self.minimal, mid)
        if self.left_value * value > 0:
            self.lo, self.left_value = mid, value
        else:
            self.hi = mid

    def above(self, rational):
        """Compare the root to a rational by isolating it on one side."""
        while self.lo < rational < self.hi:
            self.bisect()
        return self.lo >= rational

    def reduce(self, polynomial):
        """Canonical coefficients in the power basis of the ordered number field."""
        coefficients = list(map(Q, polynomial))
        degree = len(self.minimal) - 1
        while len(coefficients) > degree:
            scale = coefficients.pop() / self.minimal[-1]
            start = len(coefficients) - degree
            for i in range(degree):
                coefficients[start + i] -= scale * self.minimal[i]
        return tuple(coefficients + [Q(0)] * (degree - len(coefficients)))

    def sign(self, polynomial):
        coefficients = self.reduce(polynomial)
        if not any(coefficients):
            return 0
        while True:
            lower = upper = Q(0)
            for coefficient in reversed(coefficients):
                products = (lower * self.lo, lower * self.hi, upper * self.lo, upper * self.hi)
                lower = min(products) + coefficient
                upper = max(products) + coefficient
            if lower > 0:
                return 1
            if upper < 0:
                return -1
            self.bisect()


def rows(matrix):
    """Eliminate below pivots, returning the determinant and the echelon rows."""
    table = [list(map(Q, row)) for row in matrix]
    size = len(table)
    determinant = Q(1)
    for i in range(size):
        pivot = next((j for j in range(i, size) if table[j][i]), None)
        if pivot is None:
            return Q(0), table
        if pivot != i:
            table[i], table[pivot] = table[pivot], table[i]
            determinant = -determinant
        determinant *= table[i][i]
        for j in range(i + 1, size):
            scale = table[j][i] / table[i][i]
            if scale:
                table[j] = [a - scale * b for a, b in zip(table[j], table[i])]
    return determinant, table


def affine_vertex(equations, dimension):
    determinant, table = rows([(*normal, *rhs) for normal, rhs in equations])
    if determinant == 0:
        return None
    point = []
    for i in reversed(range(dimension)):
        values = tuple(
            (table[i][dimension + k] - sum(
                table[i][j] * vertex[k]
                for j, vertex in enumerate(reversed(point), i + 1)
            )) / table[i][i]
            for k in range(2)
        )
        point.append(values)
    return tuple(reversed(point))


def simplices(face, tight, dimension):
    """Cone the facets that omit the least vertex, deduplicating faces."""
    apex = min(face)
    if dimension == 0:
        yield (apex,)
        return
    proper = {face & boundary for boundary in tight if face & boundary != face}
    # For a full-dimensional polytope's face, the maximal proper nonempty
    # intersections with defining hyperplanes are exactly its facets.
    for facet in proper:
        if facet and apex not in facet and not any(facet < other for other in proper):
            for simplex in simplices(facet, tight, dimension - 1):
                yield (apex, *simplex)


def interpolate(xs, ys):
    """Recover ascending coefficients by Newton divided differences."""
    coefficients = [Q(0)] * len(xs)
    basis = [Q(1)]
    for x, y in zip(xs, ys):
        scale = (y - evaluate(coefficients, x)) / evaluate(basis, x)
        for i, coefficient in enumerate(basis):
            coefficients[i] += coefficient * scale
        basis = [a - x * b for a, b in zip([Q(0), *basis], [*basis, Q(0)])]
    return tuple(coefficients)


def volume_polynomial(inequalities, dimension, phase):
    """Volume on the chamber containing phase, for A x <= c + e phase."""
    vertices = {}
    for equations in combinations(inequalities, dimension):
        vertex = affine_vertex(equations, dimension)
        if vertex is None or vertex in vertices:
            continue
        active = set()
        for i, (normal, (constant, slope)) in enumerate(inequalities):
            slack = constant - sum(a * p for a, (p, _) in zip(normal, vertex))
            trend = slope - sum(a * q for a, (_, q) in zip(normal, vertex))
            if trend:
                if phase.above(-slack / trend) != (trend > 0):
                    break
            elif slack < 0:
                break
            elif slack == 0:
                active.add(i)
        else:
            vertices[vertex] = active

    zero = (Q(0),) * (dimension + 1)
    if not vertices or set.intersection(*vertices.values()):
        return zero
    points = tuple(vertices)
    indices = frozenset(range(len(points)))
    tight = {frozenset(j for j, vertex in enumerate(points) if i in vertices[vertex])
             for i in range(len(inequalities))}
    decomposition = tuple(simplices(indices, tight, dimension))
    xs = [phase.lo + (phase.hi - phase.lo) * Q(i, dimension + 2)
          for i in range(1, dimension + 2)]
    ys = []
    for x in xs:
        coordinates = [tuple(a + b * x for a, b in vertex) for vertex in points]
        total = Q(0)
        for apex, *base in decomposition:
            matrix = [tuple(a - b for a, b in zip(coordinates[j], coordinates[apex]))
                      for j in base]
            total += abs(rows(matrix)[0])
        ys.append(total / factorial(dimension))
    return interpolate(xs, ys)


def newton_row(degree, j):
    return tuple(sum((-1) ** (k - i) * comb(j, k) * comb(k, i)
                     for k in range(i, degree)) for i in range(degree))


def word_frequency(radix, degree, word, phase):
    """Return the frequency in the power basis of the input phase's field."""
    if len(word) <= degree:
        return phase.reduce((Q(1, radix ** len(word)),))
    initial = []
    for i, digit in enumerate(word[:degree]):
        row = newton_row(degree, i)
        initial.extend(((row, (Q(digit + 1, radix), 0)),
                        (tuple(-a for a in row), (Q(-digit, radix), 0))))
    lifts = []
    for j in range(degree, len(word)):
        row = newton_row(degree, j)
        slope = comb(j, degree)
        low = sum(a * Q(digit + (a < 0), radix) for a, digit in zip(row, word))
        high = sum(a * Q(digit + (a > 0), radix) for a, digit in zip(row, word))
        left = Q(word[j], radix)
        right = Q(word[j] + 1, radix)
        opposite = tuple(-a for a in row)
        strips = []
        for k in range(floor(low), ceil(slope + high)):
            if phase.above((k + left - high) / slope) and not phase.above((k + right - low) / slope):
                strips.append(((row, (k + right, -slope)), (opposite, (-k - left, slope))))
        lifts.append(strips)
    result = [Q(0)] * (degree + 1)
    for strips in product(*lifts):
        inequalities = initial + [bound for strip in strips for bound in strip]
        for i, coefficient in enumerate(volume_polynomial(inequalities, degree, phase)):
            result[i] += coefficient
    return phase.reduce(result)


def cutoff(radix, degree):
    length = 1
    while True:
        hyperplanes = length + radix * (2 ** degree - 1) * length ** degree
        bound = sum(comb(hyperplanes, k) for k in range(degree + 1)) + degree * length
        if radix ** length > bound:
            return length
        length *= 2


def normality_order(radix, degree, phase):
    for length in range(degree + 1, cutoff(radix, degree) + 1):
        target = phase.reduce((Q(1, radix ** length),))
        for word in product(range(radix), repeat=length):
            frequency = word_frequency(radix, degree, word, phase)
            if frequency != target:
                return length - 1, word, frequency
    raise ArithmeticError("word count cutoff contradicted")


def grid_discrepancy(radix, degree, length, phase):
    """Maximal limiting discrepancy among intervals on a single digit grid."""
    cumulative = minimum = maximum = phase.reduce((0,))
    expected = Q(1, radix ** length)
    for word in product(range(radix), repeat=length):
        frequency = word_frequency(radix, degree, word, phase)
        difference = (frequency[0] - expected, *frequency[1:])
        cumulative = tuple(a + b for a, b in zip(cumulative, difference))
        if phase.sign(tuple(a - b for a, b in zip(cumulative, minimum))) < 0:
            minimum = cumulative
        if phase.sign(tuple(a - b for a, b in zip(cumulative, maximum))) > 0:
            maximum = cumulative
    assert not any(cumulative)
    return tuple(a - b for a, b in zip(maximum, minimum))


def primitive_relation(offsets):
    denominators = [prod(t - s for s in offsets if s != t) for t in offsets]
    common = lcm(*denominators)
    weights = [common // denominator for denominator in denominators]
    divisor = gcd(*weights)
    return tuple(weight // divisor for weight in weights)


def slice_frequency(radix, relation, word, multiplier, phase):
    """Weighted-uniform convolution, independent of the polytope algorithm."""
    widths = [abs(c) for c in relation if c]
    exponent = len(widths) - 1
    shift = sum(c * w for c, w in zip(relation, word)) + sum(min(0, c) for c in relation)
    slope = radix * multiplier
    result = [Q(0)] * (exponent + 1)
    # Include every lift that can hit [0, sum(widths)] for 0 < phase < 1.
    for k in range((shift - slope) // radix, (shift + sum(widths)) // radix + 1):
        for count in range(len(widths) + 1):
            for subset in combinations(widths, count):
                intercept = radix * k - shift - sum(subset)
                if phase.above(Q(-intercept, slope)):
                    for i in range(exponent + 1):
                        result[i] += ((-1) ** count * comb(exponent, i)
                                      * slope ** i * intercept ** (exponent - i))
    scale = Q(radix, radix ** len(word) * factorial(exponent) * prod(widths))
    return phase.reduce(tuple(scale * coefficient for coefficient in result))


def verify():
    phase = Phase((-1, 0, 2))  # delta = 1 / sqrt(2)
    examples = (
        (2, 1, 1, Q(-1, 2), Q(1), 8),
        (3, 2, 2, Q(-23, 72), Q(1, 2), 16),
        (2, 2, 3, Q(13, 6), Q(-3), 32),
        (3, 3, 4, Q(121, 1944), Q(-1, 12), 64),
    )
    for radix, degree, order, a, b, limit in examples:
        assert cutoff(radix, degree) == limit
        assert normality_order(radix, degree, phase) == (order, (0,) * (order + 1), (a, b))
        print(f"base {radix}, degree {degree}: exact order {order}; zero-word law {a} + ({b}) delta")

    for radix, degree in ((2, 1), (2, 2), (3, 2), (3, 3)):
        length = degree + 1
        relation = primitive_relation(tuple(range(length)))
        assert relation == tuple((-1) ** (degree - j) * comb(degree, j) for j in range(length))
        uniform = (Q(1, radix ** length), Q(0))
        laws = [slice_frequency(radix, relation, word, 1, phase)
                for word in product(range(radix), repeat=length)]
        assert tuple(map(sum, zip(*laws))) == (Q(1), Q(0))
        assert all(law == uniform for law in laws) == any(c % radix == 0 for c in relation)
        assert laws[0] == word_frequency(radix, degree, (0,) * length, phase)

    quartic_word = (0,) * 5
    quartic_frequency = slice_frequency(2, (1, -4, 6, -4, 1), quartic_word, 1, phase)
    assert quartic_frequency == word_frequency(2, 4, quartic_word, phase) == (Q(1, 32), Q(0))
    print(f"base 2, degree 4: four-dimensional polytope and slice agree at 00000 ({quartic_frequency[0]})")

    offsets = (0, 2, 5)
    relation = primitive_relation(offsets)
    assert relation == (3, -5, 2)
    multiplier = sum(c * comb(t, 2) for c, t in zip(relation, offsets))
    assert multiplier == 15
    for word in product(range(2), repeat=3):
        assert slice_frequency(2, relation, word, multiplier, phase) == (Q(1, 8), Q(0))

    for prime, degree, lower, limit in ((2, 4, 6, 128), (3, 9, 13, 512)):
        assert all(comb(degree, j) % prime == 0 for j in range(1, degree))
        assert lower == degree + degree // 2 and 2 * (lower - degree) <= degree
        assert cutoff(prime, degree) == limit

    assert primitive_relation((0, 1, 3, 4)) == (-1, 2, -2, 1)
    assert slice_frequency(3, (-1, 2, 0, -2, 1), (0,) * 5, 2, phase) == (Q(121, 1944), Q(-1, 12))
    assert phase.above(Q(113, 162)) and not phase.above(Q(5, 6))
    assert grid_discrepancy(2, 1, 2, phase) == (Q(3, 2), Q(-2))
    assert grid_discrepancy(2, 2, 3, phase) == (Q(0), Q(0))
    assert Q(2, 3 ** 4) == Q(2, 81) < 1
    print("Exact divisibility, polytope, convolution, cutoff and discrepancy checks passed.")


if __name__ == "__main__":
    verify()
