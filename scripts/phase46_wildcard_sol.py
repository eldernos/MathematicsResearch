#!/usr/bin/env python3
"""Replay finite concentration certificates with integer and rational arithmetic."""

from fractions import Fraction
from itertools import combinations
from math import gcd, lcm


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def word_index(point, size):
    return min(size - 1, point.numerator * size // point.denominator)


def grid_cycles(base, denominator, phase):
    require(gcd(base, denominator) == 1, "grid must be permuted")
    grid = [(phase + j) / denominator for j in range(denominator)]
    permutation = {point: (base * point) % 1 for point in grid}
    offset = (base - 1) * phase
    require(offset.denominator == 1, "phase must be fixed")
    for j, point in enumerate(grid):
        other = grid[(base * j + offset.numerator) % denominator]
        require(permutation[point] == other, "modular action differs from rational action")
    if phase == 0:
        permutation[Fraction(1)] = Fraction(1)
    require(set(permutation) == set(permutation.values()), "incomplete permutation")

    remaining = set(permutation)
    result = []
    while remaining:
        start = min(remaining)
        point = start
        orbit = []
        while point in remaining:
            remaining.remove(point)
            orbit.append(point)
            point = permutation[point]
        require(point == start, "orbit did not close")
        result.append(tuple(orbit))
    return result


def word_rows(cycles, size):
    columns = []
    for cycle in cycles:
        counts = [0] * size
        for point in cycle:
            counts[word_index(point, size)] += 1
        columns.append(counts)
    return tuple(zip(*columns))


def solve_square(equations):
    """Use exact Gauss-Jordan elimination, skipping singular active sets."""
    matrix = [[Fraction(value) for value in (*row, rhs)] for row, rhs in equations]
    width = len(matrix)
    for column in range(width):
        pivot = next((j for j in range(column, width) if matrix[j][column]), None)
        if pivot is None:
            return None
        matrix[column], matrix[pivot] = matrix[pivot], matrix[column]
        scale = matrix[column][column]
        matrix[column] = [entry / scale for entry in matrix[column]]
        for j, row in enumerate(matrix):
            if j != column and row[column]:
                scale = row[column]
                matrix[j] = [entry - scale * ref for entry, ref in zip(row, matrix[column])]
    return tuple(row[-1] for row in matrix)


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


def packing_optimum(cycles, rows):
    """Enumerate the vertices of the small instances used by this replay."""
    dimension = len(cycles)
    cap = Fraction(1, len(rows))
    constraints = [(row, cap) for row in sorted(set(rows)) if any(row)]
    for j in range(dimension):
        unit = tuple(int(i == j) for i in range(dimension))
        constraints.append((unit, Fraction(0)))

    best = Fraction(-1)
    maximizer = None
    lengths = tuple(map(len, cycles))
    for active in combinations(constraints, dimension):
        weights = solve_square(active)
        if weights is None or min(weights) < 0:
            continue
        if any(dot(row, weights) > cap for row in rows):
            continue
        objective = dot(lengths, weights)
        if objective > best:
            best = objective
            maximizer = weights
    require(maximizer is not None, "no feasible vertex found")
    require(0 <= best <= 1, "packing objective outside [0,1]")
    return best, maximizer


def verify_dual(rows, cycles, prices, target):
    """Certify the upper bound directly from cylinder prices."""
    require(len(prices) == len(rows) and min(prices) >= 0, "bad dual prices")
    for cycle, column in zip(cycles, zip(*rows)):
        require(dot(prices, column) >= len(cycle), "underpriced cycle")
    require(Fraction(sum(prices), len(rows)) == target, "wrong dual objective")


def complete_circulation(base, rows, cycles, weights):
    """Build digit periods and weights for a maximizer and its residual flow."""
    size = len(rows)
    vertices = size // base
    cap = Fraction(1, size)
    residual = [cap - dot(row, weights) for row in rows]
    require(min(residual) >= 0, "overfilled cylinder")
    for vertex in range(vertices):
        outgoing = sum(residual[vertex * base + d] for d in range(base))
        incoming = sum(residual[vertex + i * vertices] for i in range(base))
        require(outgoing == incoming, "residual circulation is unbalanced")

    periods = []
    for cycle, weight in zip(cycles, weights):
        digits = tuple(word_index(point, base) for point in cycle)
        if weight:
            periods.append((digits, weight))
    while any(residual):
        edge = next(i for i, value in enumerate(residual) if value)
        vertex = edge // base
        seen = {}
        walk = []
        while vertex not in seen:
            seen[vertex] = len(walk)
            choices = range(vertex * base, (vertex + 1) * base)
            edge = next((i for i in choices if residual[i] > 0), None)
            require(edge is not None, "positive path reached a sink")
            walk.append(edge)
            vertex = edge % vertices
        loop = walk[seen[vertex]:]
        weight = min(residual[i] for i in loop)
        for i in loop:
            residual[i] -= weight
        periods.append((tuple(i // vertices for i in loop), weight))
    return periods


def digits_value(digits, base):
    value = 0
    for digit in digits:
        value = value * base + digit
    return value


def verify_periods(periods, base, length):
    size = base**length
    frequencies = [Fraction(0)] * size
    for digits, weight in periods:
        for j in range(len(digits)):
            word = (digits[(j + h) % len(digits)] for h in range(length))
            frequencies[digits_value(word, base)] += weight
    require(frequencies == [Fraction(1, size)] * size, "wrong completed word frequencies")


def check_thin_grids():
    """Replay thin-grid certificates in radices 2 through 5."""
    instances = 0
    for base, length in [(2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (4, 2), (5, 2)]:
        size = base**length
        for denominator in range(1, size):
            if gcd(base, denominator) != 1:
                continue
            for k in range(base - 1):
                cycles = grid_cycles(base, denominator, Fraction(k, base - 1))
                rows = word_rows(cycles, size)
                weights = (Fraction(1, size),) * len(cycles)
                target = Fraction(denominator + int(k == 0), size)
                prices = [int(any(row)) for row in rows]
                verify_dual(rows, cycles, prices, target)
                periods = complete_circulation(base, rows, cycles, weights)
                verify_periods(periods, base, length)
                require(dot(tuple(map(len, cycles)), weights) == target, "wrong thin-grid mass")
                instances += 1
    return instances


def check_packet(base, length, multiplier, phase, grid_denominator, expected_limit):
    size = base**length
    smooth = multiplier // grid_denominator
    power = 1
    shift = 0
    while power % smooth:
        power *= base
        shift += 1
    lift = power // smooth
    grid_phase = (lift * phase) % 1
    cycles = grid_cycles(base, grid_denominator, grid_phase)
    rows = word_rows(cycles, size)
    cap, weights = packing_optimum(cycles, rows)
    require(cap == expected_limit, "wrong packet optimum")
    periods = complete_circulation(base, rows, cycles, weights)
    verify_periods(periods, base, length)

    horizon = lcm(*(len(cycle) for cycle in cycles))
    radius = Fraction(1, 4 * lift * size * (base - 1) * base**(horizon - 1))
    digits_needed = 0
    while radius * base**digits_needed < multiplier:
        digits_needed += 1
    packet_scale = lcm(*(weight.denominator for _, weight in periods)) * 100
    packet = tuple(
        digit
        for digits, weight in periods
        for _ in range(int(weight * packet_scale))
        for digit in digits
    )
    total = len(packet)
    require(total == packet_scale, "packet length differs from normalized mass")
    denominator = base**total - 1
    residue = digits_value(packet, base) % denominator
    counts = [0] * size
    hits = 0
    phase_den = phase.denominator
    circle_den = phase_den * denominator
    for _ in packet:
        counts[size * residue // denominator] += 1
        delta = (phase_den * multiplier * residue - phase.numerator * denominator) % circle_den
        if min(delta, circle_den - delta) * radius.denominator <= radius.numerator * circle_den:
            hits += 1
        residue = base * residue % denominator

    hit_rate = Fraction(hits, total)
    excess = Fraction(max(counts), total) - Fraction(1, size)
    finite_loss = Fraction(shift, total) + Fraction(horizon - 1, 2 * total)
    require(hit_rate <= cap * (1 + size * (excess + finite_loss)), "finite bound failed")
    require(hit_rate >= cap - Fraction(len(cycles) * digits_needed, total), "grid interiors lost")
    require(hit_rate > 0, "packet replay checked no grid hits")


def main():
    print(f"Thin-grid primal and dual certificates: {check_thin_grids()}")
    for denominator, expected in [(7, 1), (11, Fraction(3, 4)), (13, Fraction(7, 8)), (17, 1)]:
        cycles = grid_cycles(2, denominator, Fraction(0))
        rows = word_rows(cycles, 8)
        value, weights = packing_optimum(cycles, rows)
        require(value == expected, "wrong binary order-three cap")
        verify_periods(complete_circulation(2, rows, cycles, weights), 2, 3)
        print(f"Base 2, order 3, multiplier {denominator}: {value}")

    packets = [
        (2, 3, 7, Fraction(0), 7, Fraction(1)),
        (2, 3, 11, Fraction(0), 11, Fraction(3, 4)),
        (3, 2, 8, Fraction(1, 2), 8, Fraction(8, 9)),
        (6, 1, 10, Fraction(1, 5), 5, Fraction(5, 6)),
    ]
    for packet in packets:
        check_packet(*packet)
    print(f"Exact periodic packet and shifted-window certificates: {len(packets)}")


if __name__ == "__main__":
    main()
