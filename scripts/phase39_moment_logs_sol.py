"""Exact inverse search and frontier certificates for common-cutoff log sums."""

import ast
from fractions import Fraction as Q
from itertools import combinations, product
from math import factorial, isqrt, lcm
from pathlib import Path


def audit():
    """Allow the only true division through a Fraction constructor."""
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    parents = {child: node for node in ast.walk(tree) for child in ast.iter_child_nodes(node)}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex))
        if isinstance(node, ast.Name) and node.id in {"float", "complex", "round"}:
            parent = parents[node]
            assert isinstance(parent, ast.Tuple) and isinstance(parents[parent], ast.Call)
            assert parents[parent].func.id == "isinstance"
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            assert isinstance(node.left, ast.Call) and node.left.func.id == "Q"
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                assert isinstance(node.left, ast.Call) and node.left.func.id == "Q"
        if isinstance(node, ast.ImportFrom) and node.module == "math":
            assert {alias.name for alias in node.names} <= {"factorial", "isqrt", "lcm"}


def divide(a, b):
    return Q(a) / b


def factors(n):
    assert n > 0
    result = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            result[p] = result.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        result[n] = 1
    return result


def valuation(n, p):
    assert n
    value = 0
    while n % p == 0:
        n //= p
        value += 1
    return value


def system(xs, order):
    signatures = [(factors((1 + x).numerator), factors((1 + x).denominator)) for x in xs]
    primes = sorted({2} | {p for pair in signatures for side in pair for p in side})
    rows = [[top.get(p, 0) - bottom.get(p, 0) for top, bottom in signatures] for p in primes]
    rows.extend([x**j for x in xs] for j in range(1, order + 1))
    rhs = [int(p == 2) for p in primes] + [0] * order
    return rows, rhs


def reduce_system(rows, rhs, columns, *, track=False):
    """Return reduced augmented rows, pivots, and a dual inconsistency witness."""
    count = len(rows)
    augmented = [list(map(Q, row)) + [Q(value)] for row, value in zip(rows, rhs)]
    if track:
        for i, row in enumerate(augmented):
            row.extend(Q(i == j) for j in range(count))
    pivots = []
    for column in range(columns):
        target = len(pivots)
        pivot = next((i for i in range(target, count) if augmented[i][column]), None)
        if pivot is None:
            continue
        augmented[target], augmented[pivot] = augmented[pivot], augmented[target]
        base = augmented[target]
        base = [divide(value, base[column]) for value in base]
        augmented[target] = base
        for i, row in enumerate(augmented):
            if i != target and row[column]:
                augmented[i] = [value - row[column] * entry for value, entry in zip(row, base)]
        pivots.append(column)
    for row in augmented[len(pivots):]:
        if row[columns]:
            return None, pivots, row[columns + 1:] if track else None
    return augmented[:len(pivots)], pivots, None


def complete(reduced, pivots, values):
    answer = list(values)
    for row, pivot in zip(reduced, pivots):
        answer[pivot] = row[len(values)] - sum(a * b for a, b in zip(row, values))
    return tuple(answer)


def height(weights):
    return max((max(abs(a.numerator), a.denominator) for a in weights), default=1)


def bounded_solutions(xs, order, cap, support, radius):
    """Enumerate all vectors in the indicated box, including free coordinates."""
    assert len(xs) == len(set(xs)) and all(0 < abs(x) <= radius < 1 for x in xs)
    rows, rhs = system(xs, order)
    reduced, pivots, _ = reduce_system(rows, rhs, len(xs))
    if reduced is None:
        return
    free = [i for i in range(len(xs)) if i not in pivots]
    alphabet = sorted({Q(a, b) for a in range(-cap, cap + 1) if a for b in range(1, cap + 1)})
    for size in range(min(support, len(free)) + 1):
        for indices in combinations(free, size):
            for entries in product(alphabet, repeat=size):
                vector = [Q(0)] * len(xs)
                for index, entry in zip(indices, entries):
                    vector[index] = entry
                weights = complete(reduced, pivots, vector)
                if sum(bool(a) for a in weights) <= support and height(weights) <= cap:
                    yield weights


def moment(xs, weights, j):
    return sum((a * x**j for x, a in zip(xs, weights)), Q(0))


def prefixes(xs, weights, cutoff):
    result = [Q(0)]
    for n in range(1, cutoff + 1):
        result.append(result[-1] + Q((-1)**(n - 1), n) * moment(xs, weights, n))
    return result


def tail_bound(xs, weights, cutoff):
    radius = max(map(abs, xs))
    return divide(sum(map(abs, weights)) * radius**(cutoff + 1), (cutoff + 1) * (1 - radius))


def odd_band_mass(xs, weights):
    """Compute the exact mass outside the finitely many zero prefixes."""
    cutoff = 1
    while tail_bound(xs, weights, cutoff) >= Q(1, 2):
        cutoff *= 2
    return 1 - sum(Q(1, h * (h + 1)) for h, partial in
                   enumerate(prefixes(xs, weights, cutoff)[1:], 1) if partial == 0)


def check_identity(xs, weights, order, *, direct=False):
    rows, rhs = system(xs, order)
    assert all(sum(a * b for a, b in zip(row, weights)) == value for row, value in zip(rows, rhs))
    if direct:
        scale = lcm(*(a.denominator for a in weights))
        value = Q(1)
        for x, a in zip(xs, weights):
            value *= (1 + x)**(a.numerator * (scale // a.denominator))
        assert value == 2**scale


def mod_q(value, p):
    assert value.denominator % p
    return value.numerator * pow(value.denominator, -1, p) % p


def check_bands(xs, weights, order, cutoff):
    partial = prefixes(xs, weights, cutoff)
    bad = lcm(*(x.denominator for x in xs), *(a.denominator for a in weights))
    retained = 0
    for p in range(max(3, isqrt(cutoff) + 1), cutoff + 1):
        if p % 2 == 0 or bad % p == 0 or factors(p) != {p: 1}:
            continue
        h = cutoff // p
        for j in range(1, h + 1):
            assert mod_q(moment(xs, weights, j * p), p) == mod_q(moment(xs, weights, j), p)
        residue = mod_q(partial[h], p)
        assert mod_q(p * partial[-1], p) == residue
        assert valuation(partial[-1].denominator, p) == bool(residue)
        if h <= order:
            assert residue == 0
        retained += bool(residue)
    return retained


def moment_family(order):
    """Add multiplicative zero relations to -log(1 - 1/2)."""
    nodes = tuple(Q(1, 2**(i + 2)) for i in range(1, order + 1))
    c = Q(-1, 4)
    partners = tuple(c + (1 + c) * t for t in nodes)
    rows = [[t**j + c**j - z**j for t, z in zip(nodes, partners)] for j in range(1, order + 1)]
    rhs = [Q(-1, 2)**j for j in range(1, order + 1)]
    reduced, pivots, _ = reduce_system(rows, rhs, order)
    assert reduced is not None and len(pivots) == order
    amounts = complete(reduced, pivots, [Q(0)] * order)
    atoms = [(Q(-1, 2), Q(-1)), (c, sum(amounts))]
    for t, z, amount in zip(nodes, partners, amounts):
        atoms.extend(((t, amount), (z, -amount)))
    active = [(x, a) for x, a in atoms if a]
    return tuple(x for x, _ in active), tuple(a for _, a in active)


def minimal_support_family(order):
    xs = tuple(Q(1, 2**i) - 1 for i in range(1, order + 2))
    rows, rhs = system(xs, order)
    reduced, pivots, _ = reduce_system(rows, rhs, len(xs))
    assert reduced is not None and len(pivots) == len(xs)
    weights = complete(reduced, pivots, [Q(0)] * len(xs))
    assert all(weights)
    return xs, weights


def profile(xs, order):
    rows, rhs = system(xs, order)
    reduced, pivots, _ = reduce_system(rows, rhs, len(xs))
    assert reduced is not None and len(pivots) == len(xs)
    weights = complete(reduced, pivots, [Q(0)] * len(xs))
    rows, rhs = system(xs, order + 1)
    impossible, next_pivots, dual = reduce_system(rows, rhs, len(xs), track=True)
    assert impossible is None and len(next_pivots) == len(xs)
    assert all(sum(a * b for a, b in zip(column, dual)) == 0 for column in zip(*rows))
    assert sum(a * b for a, b in zip(rhs, dual)) != 0
    check_identity(xs, weights, order)
    data = (order, sum(bool(a) for a in weights), height(weights))
    print("maximal order, support and height:", data)
    return weights, data


def log_two_bounds(cutoff):
    xs, weights = (Q(-1, 2),), (Q(-1),)
    lower = prefixes(xs, weights, cutoff)[-1]
    return lower, lower + tail_bound(xs, weights, cutoff)


def order_two(q, possible_primes):
    """Compute the exact order by local order reduction and CRT."""
    assert q % 2
    period = 1
    for p in sorted(possible_primes - {2}):
        if q % p:
            continue
        power = valuation(q, p)
        q //= p**power
        local = (p - 1) * p**(power - 1)
        for prime in factors(local):
            while local % prime == 0 and pow(2, local // prime, p**power) == 1:
                local //= prime
        period = lcm(period, local)
    assert q == 1
    return period


def print_frontier(name, xs, weights, cutoff, shift):
    value = prefixes(xs, weights, cutoff)[-1]
    scaled = 2**shift * value
    log_low, log_high = log_two_bounds(8 * cutoff)
    error = max(abs(log_low - value), abs(log_high - value))
    bits = error.denominator.bit_length() - error.numerator.bit_length()
    if error > Q(2)**(-bits):
        bits -= 1
    bound = tail_bound(xs, weights, cutoff)
    assert log_low <= value + bound and value - bound <= log_high
    depth = valuation(scaled.denominator, 2)
    odd = scaled.denominator >> depth
    primes = set(factors(lcm(*range(1, cutoff + 1))))
    for component in (*xs, *weights):
        primes.update(factors(component.denominator))
    period = order_two(odd, primes)
    assert pow(2, period, odd) == 1 % odd
    assert all(pow(2, period // p, odd) != 1 % odd for p in factors(period))
    print(name, "M/N:", cutoff, shift, "absolute bits:", bits,
          "odd bits:", odd.bit_length(), "depth:", depth,
          "numerator bits:", abs(scaled.numerator).bit_length(),
          "height:", height(weights), "period:", period)


def main():
    audit()
    unsigned = tuple(Q(-1, 2**k) for k in range(1, 7))
    signed = tuple(Q(s, 2**k) for k in range(1, 7) for s in (-1, 1))
    grid = tuple(sorted((Q(i, 64) for i in range(-8, 9) if i), key=lambda x: (abs(x), x)))
    _, data = profile(unsigned, 1)
    assert data == (1, 4, 64)
    _, data = profile(signed, 4)
    assert data == (4, 8, 304374808)
    vector, data = profile(grid, 1)
    assert data == (1, 5, 46)
    assert list(bounded_solutions(grid, 1, 45, 16, Q(1, 8))) == []
    assert list(bounded_solutions(grid, 1, 46, 5, Q(1, 8))) == [vector]
    atoms = [(x, a) for x, a in zip(grid, vector) if a]
    xs, weights = tuple(x for x, _ in atoms), tuple(a for _, a in atoms)
    assert weights == (44, -2, 2, -46, -43)
    check_identity(xs, weights, 1, direct=True)
    assert all(prefix > 0 for prefix in prefixes(xs, weights, 30)[2:])
    i3 = (Q(-3, 128), Q(-11, 256), Q(383, 8192)), (-1, -9, 6)
    i5 = (Q(-3, 128), Q(-23, 2048), Q(491, 16384)), (-10, -9, 12)
    for other_xs, other_weights in (i3, i5):
        check_identity(other_xs, other_weights, 0, direct=True)
        radius = max(map(abs, other_xs))
        depth = max(valuation(x.denominator, 2) for x in other_xs)
        assert radius > Q(1, 64) and radius**2 > Q(1, 2**depth)

    rational = (Q(1, 7), Q(-1, 7), Q(5, 7), Q(-5, 7)), (1, 1, -1, -1)
    check_identity(*rational, 1, direct=True)
    cases = ((xs, weights, 1), (*rational, 1), (*i3, 0), (*i5, 0))
    for name, args, cutoff in zip(("grid", "odd-base", "I3", "I5"), cases, (32, 200, 22, 20)):
        assert odd_band_mass(*args[:2]) == (Q(1, 2) if args[2] else 1)
        assert check_bands(*args, cutoff) > 0
        print_frontier(name, *args[:2], cutoff, 96)

    for r in range(1, 9):
        minimal_xs, minimal_a = minimal_support_family(r)
        check_identity(minimal_xs, minimal_a, r)
        assert moment(minimal_xs, minimal_a, r + 1)
        family_xs, family_a = moment_family(r)
        check_identity(family_xs, family_a, r)
        bound = factorial(r) * 3**r * 2**((r + 4) * r * (r + 1) // 2)
        assert lcm(*(a.denominator for a in family_a)) <= bound
        assert sum(map(abs, family_a)) <= 1 + 3 * r * bound
        assert 0 < odd_band_mass(family_xs, family_a) <= Q(1, r + 1)
        depths = [valuation(x.denominator, 2) for x in family_xs]
        k = max(depths)
        assert depths.count(k) == 1 and k >= 4 + r // 2
        n = 120
        weight_sum = sum(map(abs, family_a))
        base = n + weight_sum.numerator.bit_length()
        block = 2**((2 * base.bit_length()).bit_length())
        m = ((base + block - 1) // block) * block
        leading = family_a[depths.index(k)]
        expected = k * m + valuation(m, 2) - valuation(leading.numerator, 2)
        expected += valuation(leading.denominator, 2) - n
        partial = prefixes(family_xs, family_a, m)[-1]
        assert valuation((2**n * partial).denominator, 2) == expected
        assert tail_bound(family_xs, family_a, m) <= Q(1, 2**n * (m + 1))
        check_bands(family_xs, family_a, r, 57)
    print("all exact checks passed")


if __name__ == "__main__":
    main()
