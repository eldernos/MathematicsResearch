#!/usr/bin/env python3
"""Exact matrix and finite radix-window checks for the Phase 41 cap-two audit."""

import ast
from fractions import Fraction
from pathlib import Path


def audit_zero_float(path):
    """Check one source file for forbidden literals, operators, and references."""
    if not __debug__:
        raise RuntimeError("Run the exact checks with Python assertions enabled")
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    forbidden = {"float", "complex", "eval", "exec", "compile", "getattr", "__import__"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in {"float", "complex"}, node.lineno
        assert not isinstance(node, ast.Div), path
        if isinstance(node, ast.Name):
            assert node.id not in forbidden, node.lineno
        if isinstance(node, ast.Attribute):
            assert node.attr not in forbidden, node.lineno
        if isinstance(node, ast.alias):
            assert node.name not in forbidden and node.asname not in forbidden, node.lineno
    return tree


def audit_source():
    tree = audit_zero_float(Path(__file__))
    allowed_imports = {"ast", "fractions", "pathlib"}
    nodes = list(ast.walk(tree))
    for node in nodes:
        if isinstance(node, (ast.BinOp, ast.AugAssign)):
            if isinstance(node.op, ast.Pow):
                exponent = node.right if isinstance(node, ast.BinOp) else node.value
                assert isinstance(exponent, ast.Constant)
                assert type(exponent.value) is int and exponent.value >= 0
        if isinstance(node, ast.Import):
            assert all(alias.name in allowed_imports for alias in node.names)
        if isinstance(node, ast.ImportFrom):
            assert node.level == 0 and node.module in allowed_imports
    return len(nodes)


def integer_power(base, exponent):
    assert type(base) is int and type(exponent) is int and exponent >= 0
    return pow(base, exponent)


def multiply(left, right):
    a, b, c, d = left
    e, f, g, h = right
    return (a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h)


def determinant(matrix):
    a, b, c, d = matrix
    return a * d - b * c


def inverse(matrix):
    a, b, c, d = matrix
    sign = determinant(matrix)
    assert abs(sign) == 1
    return (sign * d, -sign * b, -sign * c, sign * a)


def action(matrix, x):
    a, b, c, d = matrix
    assert c * x + d > 0
    return Fraction(a * x + b, c * x + d)


def fixed_polynomial(matrix, x):
    a, b, c, d = matrix
    return c * x * x + (d - a) * x - b


DIGIT = {1: (0, 1, 1, 1), 2: (0, 1, 1, 2)}
INTERVAL = (Fraction(1, 3), Fraction(3, 4))


def even_generators():
    return {
        (i, j): multiply(DIGIT[i], DIGIT[j])
        for i in DIGIT
        for j in DIGIT
    }


def check_matrices():
    products = even_generators()
    a, c, d, b = (products[word] for word in ((1, 1), (1, 2), (2, 1), (2, 2)))
    assert products == {
        (1, 1): (1, 1, 1, 2),
        (1, 2): (1, 2, 1, 3),
        (2, 1): (1, 1, 2, 3),
        (2, 2): (1, 2, 2, 5),
    }
    assert [determinant(matrix) for matrix in DIGIT.values()] == [-1, -1]
    assert all(determinant(matrix) == 1 for matrix in products.values())
    assert tuple(matrix[0] + matrix[3] for matrix in (a, b, c, d)) == (3, 6, 4, 4)
    assert multiply(inverse(a), c) == (1, 1, 0, 1)
    assert multiply(d, inverse(a)) == (1, 0, 1, 1)
    group_commutator = multiply(multiply(multiply(a, b), inverse(a)), inverse(b))
    assert group_commutator == (-13, 6, -24, 11)
    assert determinant(group_commutator) == 1 and sum(group_commutator[::3]) == -2

    # Trace-free torus tangents, scaled to integers.
    tangents = []
    for matrix in (a, b):
        p, q, r, s = matrix
        tangents.append((p - s, 2 * q, 2 * r, s - p))
    x, y = tangents
    assert x[0] * y[1] - y[0] * x[1] == 4
    bracket = tuple(u - v for u, v in zip(multiply(x, y), multiply(y, x)))
    assert bracket == (0, 8, -8, 0)

    # Two disjoint sign brackets isolate both fixed points of each positive word.
    lo, hi = INTERVAL
    for matrix in (*DIGIT.values(), *products.values()):
        diagonal, off_diagonal, slope, _ = matrix
        assert diagonal >= 0 and off_diagonal > 0 and slope > 0
        assert fixed_polynomial(matrix, -4) > 0 > fixed_polynomial(matrix, -1)
        assert fixed_polynomial(matrix, lo) < 0 < fixed_polynomial(matrix, hi)
        assert matrix[2] * lo + matrix[3] > 1
    for word, matrix in products.items():
        assert action(matrix, lo) > lo and action(matrix, hi) < hi
        for point in INTERVAL:
            assert action(matrix, point) == action(DIGIT[word[0]], action(DIGIT[word[1]], point))
            denominator = matrix[2] * point + matrix[3]
            assert Fraction(4, 169) <= Fraction(1, denominator * denominator) <= Fraction(1, 4)
    images = sorted((action(matrix, lo), action(matrix, hi)) for matrix in products.values())
    assert all(right < next_left for (_, right), (next_left, _) in zip(images, images[1:]))
    mean_bound = sum(action(matrix, hi) for matrix in products.values()) * Fraction(1, 4)
    assert mean_bound == Fraction(14039, 25740)
    assert (1 + mean_bound) * (2 + mean_bound) < 4


def packed_starts(slack, length, offset):
    occupied = set()
    starts = []
    for start in range(slack // 4, slack // 2):
        digits = set(range(start, start + length))
        digits.update(range(start + offset, start + offset + length))
        if occupied.isdisjoint(digits):
            occupied.update(digits)
            starts.append(start)
    return starts


def check_packing():
    cases = 0
    for slack in range(20, 85):
        candidates = slack // 2 - slack // 4
        for length in range(1, slack.bit_length() + 1):
            for offset in range(length, slack + 13):
                starts = packed_starts(slack, length, offset)
                assert len(starts) * 8 * length >= candidates
                assert len(starts) * 40 * length >= slack
                digits = []
                for start in starts:
                    assert start >= slack // 5 and start + length <= slack
                    for cut in (start, start + offset):
                        digits.extend(range(cut, cut + length))
                assert len(digits) == len(set(digits))
                assert max(digits) < slack + offset
                cases += 1
    return cases


CYLINDERS = (
    (2, 64, 2, 53, "111211222221221111211221112221121222112222111121121122221211222121112112111222"),
    (3, 50, 1, 40, "122211212221111111111121212111121211122112222212221221222212111211111221122211"),
    (5, 42, 1, 34, "212112121211211122122122222112112111112121221122111112112112122112222211221211"),
)


def check_windows():
    products = even_generators()
    windows = 0
    for base, horizon, length, limit, word in CYLINDERS:
        matrix = (1, 0, 0, 1)
        for token in word:
            pair = int(token)
            matrix = multiply(matrix, products[pair, pair])
        radix_denominator = integer_power(base, horizon)
        scaled = [radix_denominator * action(matrix, point) for point in INTERVAL]
        head = scaled[0].numerator // scaled[0].denominator
        assert head < scaled[0] <= scaled[1] < head + 1
        digits = []
        for _ in range(horizon):
            head, digit = divmod(head, base)
            digits.append(digit)
        digits.reverse()
        assert head == 0
        zero = [0] * length
        one = [1] * length
        for size in range(1, limit + 1):
            if size <= length:
                zero_start = next(i for i in range(horizon - length + 1) if digits[i : i + length] == zero)
                count = digits[zero_start : zero_start + size].count(0)
                assert base * count - size == (base - 1) * size
            if size >= length:
                for start in range(horizon - size - length + 1):
                    if (digits[start : start + length] == zero
                            and digits[start + size : start + size + length] == one):
                        break
                else:
                    raise AssertionError((base, horizon, size))
                first = digits[start : start + size].count(0)
                second = digits[start + length : start + length + size].count(0)
                assert first - second == length
                first_error, second_error = abs(base * first - size), abs(base * second - size)
                assert 2 * max(first_error, second_error) >= base * length
            windows += 1
        print(f"Base {base}: all {limit} lengths through horizon {horizon} certified")
    return windows


if __name__ == "__main__":
    print(f"Source AST audit passed on {audit_source()} nodes: "
          "0 float/complex literals, true divisions, or forbidden references")
    check_matrices()
    print("Matrix stationarity generators, fixed points and Zariski-density witnesses verified")
    print(f"Verified {check_packing()} exact packing cases")
    print(f"Verified {check_windows()} finite cap-two window lengths")
