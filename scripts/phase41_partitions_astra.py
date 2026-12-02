"""Exact finite replay of the universal-bank construction for the log-two series."""

import ast
from fractions import Fraction
from functools import cache
from math import isqrt, lcm
from pathlib import Path

from phase41_captwo_audit_sol import audit_zero_float


def audit():
    tree = audit_zero_float(Path(__file__))
    imports = {"ast", "fractions", "functools", "math", "pathlib"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            assert all(alias.name in imports for alias in node.names)
        if isinstance(node, ast.ImportFrom):
            assert node.level == 0
            if node.module == "phase41_captwo_audit_sol":
                assert [(alias.name, alias.asname) for alias in node.names] == [
                    ("audit_zero_float", None)
                ]
                continue
            assert node.module in imports
            if node.module == "math":
                assert {alias.name for alias in node.names} <= {"isqrt", "lcm"}
        assert not isinstance(node, ast.Pow)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "pow":
            assert len(node.args) == 3
    print("Source AST audit passed: 0 float/complex literals, true divisions, or forbidden references")


def primes(limit):
    return [p for p in range(3, limit + 1, 2)
            if all(p % t for t in range(3, isqrt(p) + 1, 2))]


def covers(p, base, h):
    mask = (1 << p) - 1
    reached = 1
    for k in range(h, 2 * h):
        r = pow(base, k, p) * pow(k, -1, p) % p
        reached |= ((reached << r) & mask) | (reached >> (p - r))
    return reached == mask


@cache
def width(p):
    for h in range(1, (p - 1) // 2 + 1):
        if all(covers(p, base, h) for base in range(1, p)):
            return h
    return p


def above(n, threshold):
    while n <= threshold:
        n *= 2
    return n


def bank(p, q, threshold):
    h = width(p)
    if h == p:
        out = []
        for k in range(1, p, 2):
            m = above(q * k, threshold)
            out.extend((m, 2 * m))
        return out
    scale = above(q * h, threshold) // h
    return [scale * k for k in range(h, 2 * h)]


def witness(residues, modulus, target):
    parent = {0: None}
    for i, r in enumerate(residues):
        for prev in list(parent):
            parent.setdefault((prev + r) % modulus, (prev, i))
    assert len(parent) == modulus
    chosen = []
    while target:
        target, i = parent[target]
        chosen.append(i)
    assert len(set(chosen)) == len(chosen)
    return chosen


def odd(n):
    return n // (n & -n)


def exact_sum(indices):
    if not indices:
        return Fraction(0)
    common = lcm(*(odd(n) for n in indices))
    offsets = [n + (n & -n).bit_length() - 1 for n in indices]
    exponent = max(offsets)
    numerator = sum((common // odd(n)) << (exponent - e)
                    for n, e in zip(indices, offsets))
    return Fraction(numerator, common << exponent)


def projection(indices, p, q, highest):
    # highest * S mod highest. Divide off highest/q only after summation.
    acc = 0
    for n in indices:
        unit = n
        depth = 1
        while unit % p == 0:
            unit //= p
            depth *= p
        assert highest % depth == 0
        if depth > 1:
            acc += (highest // depth) * pow(unit * pow(2, n, highest), -1, highest)
    acc %= highest
    assert acc % (highest // q) == 0
    return (acc // (highest // q)) % p


def carry_replay(groups, cutoff):
    total = sum((mass for _, mass in groups), Fraction(0))
    # All later groups consist solely of terms with original index > cutoff.
    error = Fraction(1, (cutoff + 1) << cutoff)
    carries = []
    previous_integer = 0
    previous_carry = 0
    for t in range(1, cutoff + 1):
        lower = total * (1 << t)
        upper = (total + error) * (1 << t)
        integer = lower.numerator // lower.denominator
        # The true mass is strictly below the upper endpoint.
        assert (upper.numerator - 1) // upper.denominator == integer
        parts = [mass * (1 << t) for _, mass in groups]
        whole = [part.numerator // part.denominator for part in parts]
        carry = integer - sum(whole)
        digit = integer - 2 * previous_integer
        assert digit in (0, 1)
        assert digit == sum(n % 2 for n in whole) + carry - 2 * previous_carry
        carries.append(carry)
        previous_integer, previous_carry = integer, carry
    print(f"True prefix carries through column {cutoff}: max={max(carries)}, "
          f"nonzero={sum(c > 0 for c in carries)}")


def polylog_replay():
    # Li_2(1/3) has an off-radix prime 2. Each step clears two digits.
    @cache
    def row(n):
        denominator = n * n
        for _ in range(n):
            denominator *= 3
        return Fraction(1, denominator)

    def mod_four(value):
        assert value.denominator % 2
        return value.numerator * pow(value.denominator, -1, 4) % 4

    group = [1, 2, 3, 4]
    mass = sum(map(row, group), Fraction(0))
    offered = set()
    for q in (4, 2):
        m = q
        while m <= 256:
            m *= 3
        candidates = [m, 3 * m, 9 * m]
        assert offered.isdisjoint(candidates)
        assert all(256 < n <= 27 * 256 and n % (2 * q) == q for n in candidates)
        offered.update(candidates)
        weights = [mod_four(q * q * row(n)) for n in candidates]
        chosen = witness(weights, 4, -mod_four(q * q * mass) % 4)
        group.extend(candidates[i] for i in chosen)
        mass = sum(map(row, group), Fraction(0))
        assert mod_four(q * q * mass) == 0
    denominator = mass.denominator
    while denominator % 3 == 0:
        denominator //= 3
    assert len(group) == len(set(group)) and denominator == 1
    print(f"Li_2(1/3) prefix 4: two mod-4 descent steps, max index {max(group)}")


def main():
    audit()
    groups = []
    used = set()
    previous_end = 0
    for x in (1, 8, 64, 512):
        ps = primes(x)
        h = max((width(p) for p in ps), default=1)
        threshold = x * h
        assert previous_end <= threshold
        prefix = sorted(set(range(1, x + 1)) - used)
        assert prefix
        indices = prefix.copy()
        offered = set()
        banks = 0
        for p in reversed(ps):
            highest = p
            while highest * p <= x:
                highest *= p
            q = highest
            while q > 1:
                candidates = bank(p, q, threshold)
                assert len(set(candidates)) == len(candidates)
                assert offered.isdisjoint(candidates) and used.isdisjoint(candidates)
                offered.update(candidates)
                for m in candidates:
                    assert threshold < m <= 4 * threshold and m % q == 0
                    cofactor = m // q
                    assert cofactor % p and odd(cofactor) < p
                weights = [pow((m // q) * pow(2, m, p), -1, p) for m in candidates]
                target = -projection(indices, p, q, highest) % p
                selected = witness(weights, p, target)
                indices.extend(candidates[i] for i in selected)
                assert projection(indices, p, q, highest) == 0
                q //= p
                banks += 1
        marker = 1 << (4 * threshold).bit_length()
        assert marker not in offered | used and 4 * threshold < marker <= 8 * threshold
        indices.append(marker)
        assert len(indices) == len(set(indices)) and used.isdisjoint(indices)
        used.update(indices)
        assert all(n in used for n in range(1, x + 1))
        mass = exact_sum(indices)
        e = marker + marker.bit_length() - 1
        assert mass > 0 and mass.denominator == 1 << e
        first = e - mass.numerator.bit_length() + 1
        u = min(indices)
        upper = u + (u - 1).bit_length()
        assert first in {upper - 1, upper}
        groups.append((indices, mass))
        previous_end = marker
        print(f"X={x} H={h} banks={banks} offered={len(offered)} "
              f"selected={len(indices)-len(prefix)-1} M={marker} "
              f"E={e} first={first} width={mass.numerator.bit_length()}")
        for n in range(1 if x == 1 else x // 8 + 1, x + 1):
            deadline = max(max(g) for g, _ in groups if min(g) <= n)
            assert deadline <= 8 * x * h and deadline <= 64 * n * h
    for cut in (8, 64, 512):
        partial = exact_sum(list(range(1, cut + 1)))
        closed = sum((mass for g, mass in groups if max(g) <= cut), Fraction(0))
        unfinished = exact_sum([n for g, _ in groups if max(g) > cut for n in g if n <= cut])
        assert partial == closed + unfinished
        assert odd(partial.denominator) == odd(unfinished.denominator)
    carry_replay(groups, 512)
    polylog_replay()
    print("Exact dyadic sums and every prefix deadline through N=512 passed.")


if __name__ == "__main__":
    main()
