"""Exact replay for Stern partial sums and their polynomial-gap digit laws."""

import ast
from collections import Counter, deque
from fractions import Fraction
from pathlib import Path


def audit():
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in {"float", "complex"}
        assert not isinstance(node, ast.Div)
        if isinstance(node, ast.Name):
            assert node.id not in {"float", "complex", "math", "cmath"}
        if isinstance(node, ast.Attribute):
            assert node.attr not in {"float", "complex", "truediv"}
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            modules = [n.name for n in node.names]
            if isinstance(node, ast.ImportFrom):
                modules.append(node.module)
            assert all(m.split(".")[0] not in {"math", "cmath"} for m in modules)


def children(state, modulus):
    a, b, h = state
    middle = (a + b) % modulus
    return ((a, middle, (3 * h + a) % modulus),
            (middle, b, (3 * h + 2 * a) % modulus))


def weight(d, r):
    result = Fraction(1, d)
    if d % 4 == 0:
        result *= (Fraction(4, 3) if r % 4 != 3 else 0)
    elif d % 2 == 0:
        result *= (Fraction(2, 3) if r % 2 else Fraction(4, 3))
    if d % 3 == 0:
        result *= (Fraction(9, 8) if r % 3 else Fraction(3, 4))
    return result


def push(counts, d):
    result = Counter()
    for state, count in counts.items():
        for child in children(state, d):
            result[child] += count
    return result


def check_graph(d):
    seed = (0, 1 % d, 0)
    seen = {seed}
    queue = deque([seed])
    while queue:
        for child in children(queue.popleft(), d):
            if child not in seen:
                queue.append(child)
                seen.add(child)

    # One representative per reversible state. Forget the 3-part of the
    # height and then rebuild it by following every suffix of the needed length.
    m, length = d, 0
    while m % 3 == 0:
        m //= 3
        length += 1
    projected = {(a, b, h % m) for a, b, h in seen}
    counts = Counter(projected)
    for _ in range(length):
        counts = push(counts, d)
    assert counts.keys() == seen
    doubled = push(counts, d)
    assert all(doubled[state] == 2 * count for state, count in counts.items())
    heights = Counter()
    for (_, _, h), count in counts.items():
        heights[h] += count
    total = sum(heights.values())
    assert all(Fraction(heights[r], total) == weight(d, r) for r in range(d))
    if d == 3:
        assert Counter(h for _, _, h in seen) == {0: 4, 1: 5, 2: 5}
    return len(seen)


def stern_values(limit):
    values = [0, 1]
    for n in range(2, limit + 1):
        j = n // 2
        values.append(values[j] + (values[j + 1] if n % 2 else 0))
    return values


def check_recurrence():
    values = stern_values(8193)
    sums = [0]
    for value in values:
        sums.append(sums[-1] + value)
    modulus = 2 ** 64
    for n in range(4096):
        state = (values[n], values[n + 1], sums[n])
        for i, child in enumerate(children(state, modulus)):
            j = 2 * n + i
            assert child == (values[j], values[j + 1], sums[j])


def binary_order(d):
    order, power = 1, 2 % d
    while power != 1:
        power = 2 * power % d
        order += 1
    return order


def check_binary(d):
    sites = [weight(d, r) for r in range(d)]
    zero = sum(sites[:(d + 1) // 2])
    discrepancy = max(sum(sites[(a + j) % d] for j in range(h))
                      - Fraction(h - 1, d)
                      for a in range(d) for h in range(1, d + 1))
    assert zero == Fraction(1, 2) + (Fraction(3, 8 * d) if d % 3 == 0
                                      else Fraction(1, 2 * d))
    assert discrepancy == (Fraction(5, 4 * d) if d % 3 == 0 else Fraction(1, d))

    # Recover all digits at once by integer long division of a common head.
    # The omitted positive tail is less than one numerator unit at this depth.
    order = binary_order(d)
    last, width = 15, 5
    values = stern_values(last)
    ends = [order * n ** 3 for n in range(last + 1)]
    numerator = sum(values[n] << (ends[-1] - ends[n]) for n in range(last + 1))
    digits = format(numerator // d, "b").zfill(ends[-1])
    assert len(digits) == ends[-1]
    height, checked = 0, 0
    for n in range(1, last):
        height += values[n]
        guard = (n + 3).bit_length() + width + 2
        for t in range(ends[n], ends[n + 1] - guard):
            site = pow(2, t, d) * height % d
            assert int(digits[t:t + width], 2) == (site << width) // d
            checked += 1
    print(f"binary cubic d={d}: zero={zero}, discrepancy={discrepancy}, "
          f"{checked} interior words checked")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    audit()
    check_recurrence()
    moduli = [*range(1, 33), 36, 45, 60, 72]
    states = sum(check_graph(d) for d in moduli)
    print(f"AST audit passed; 8192 children; {len(moduli)} graphs, {states} states")
    for denominator in (3, 5, 9, 15):
        check_binary(denominator)
