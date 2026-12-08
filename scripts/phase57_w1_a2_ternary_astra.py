"""Exact replay for Phase 57, Wave I, ternary quadratic square columns."""

import ast
from fractions import Fraction as F
from itertools import product
from math import isqrt
from pathlib import Path
import sys


def require(condition, label):
    if not condition:
        raise ValueError(label)


def audit(source):
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Assert, ast.Div)):
            raise ValueError("forbidden syntax")
        if isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                raise ValueError("inexact literal")
        if isinstance(node, ast.Name) and node.id in ("float", "complex"):
            raise ValueError("inexact constructor")
        if isinstance(node, ast.Attribute) and node.attr in ("float", "complex"):
            raise ValueError("inexact attribute")


ROOTS = (
    # name, B, C, discriminant, zero-arc depth and margin, diagonal margins
    ("sqrt5", 0, -5, 20, 6, F(1, 20000), F(1, 18), F(1, 800)),
    ("phi", -1, -1, 5, 5, F(3, 1000), F(1, 3000), F(1, 25)),
    ("sqrt2", 0, -2, 8, 3, F(9, 1000), F(1, 160), F(1, 15)),
    ("sqrt8", 0, -8, 32, 3, F(19, 1000), F(1, 27), F(1, 2000)),
)


def outer_words(length):
    words = [0]
    for _ in range(length):
        words = [3 * w + a for w in words for a in (0, 2)]
    return words


def bracket(discriminant):
    scale = 10**8
    k = isqrt(discriminant * scale**2)
    require(k**2 < discriminant * scale**2 < (k + 1)**2, "root enclosure")
    return F(k, scale), F(k + 1, scale)


def norm_interval(w, q, lo, hi, sign):
    # Range for the unwrapped residue -sign*D*v + v*v/h, h >= 3**12.
    a, b = F(w, q), F(w + 1, q)
    if sign == 1:
        return -hi * b, -lo * a + a * a * F(1, 3**12)
    return lo * a, hi * b + b * b * F(1, 3**12)


def audit_dictionaries():
    rows = []
    for name, _, _, d, length, delta, forward, reflected in ROOTS:
        lo, hi = bracket(d)
        near = F(1)
        q = 3**length
        for w in outer_words(length):
            left, right = norm_interval(w, q, lo, hi, 1)
            # Actual unwrapped value is negative, including in word zero.
            for lift in range(1, 7):
                if right + lift >= 0:
                    near = min(near, max(0, left + lift))
        require(near > delta, name + " zero arc")
        for sign, margin in ((1, forward), (-1, reflected)):
            for w in outer_words(8):
                left, right = norm_interval(w, 3**8, lo, hi, sign)
                for lift in range(-7, 8):
                    require(right + lift < F(4, 9) or left + lift > F(4, 9) + margin,
                            name + " diagonal arc")
        rows.append(str(near * 10**6 // 1))
    lo, hi = bracket(20)
    require(hi < F(9, 2) and lo > F(447, 100), "two-trit bounds")
    require(4 - 8 * lo * F(1, 9) + F(64, 81**2) < F(4, 81), "lower gap endpoint")
    require(1 - hi * F(1, 9) > F(1, 2), "upper gap endpoint")
    require(hi * F(1, 9) < F(11, 20) and F(19, 20) < 2 * lo * F(1, 9) - F(1, 729)
            and hi * F(1, 3) < 1 + F(11, 20), "coordinator norm branches")
    require(F(9, 20) - F(4, 9) == F(1, 180), "coordinator margin")
    for j in range(1, 5):
        k = 163 * j
        require(20 * k**2 < (729 * (j - F(1, 20000)))**2
                and (729 * (j + F(1, 20000)))**2 < 20 * (k + 1)**2,
                "six-trit cylinder on both sides")
    return ",".join(rows)


def prefix(b, d, h):
    return (isqrt(d * h * h) - b * h) // 2


def column_value(columns, m):
    scaled = 0
    for k in range(m + 1, 2 * m + 1):
        scaled = 3 * scaled + columns[k]
    return scaled


def extend(columns, digits, a):
    m = len(digits) + 1
    columns[2 * m] += a * a
    for j, old in enumerate(digits, 1):
        columns[m + j] += 2 * a * old
    digits.append(a)


def audit_words():
    checked = 0
    for m in range(1, 7):
        h = 3**m
        for digits in product(range(3), repeat=m):
            a0 = checked % 5
            p = a0
            columns = [0] * (2 * m + 1)
            for i, a in enumerate(digits, 1):
                p = 3 * p + a
                for j, b in enumerate(digits, 1):
                    columns[i + j] += a * b
            scaled = column_value(columns, m)
            require(scaled % h == p**2 % h, "ordered convolution")
            checked += 1
    # Removing the early one at position 2 loses both mixed terms in column 7.
    digits = []
    columns = [0] * 11
    for a in (0, 1, 0, 0, 2):
        extend(columns, digits, a)
    require(columns[7] == 4 and columns[10] == 4, "early-one fixture")
    return checked


def audit_roots(limit):
    counts = []
    for name, b, c, d, length, delta, forward, reflected in ROOTS:
        h = 3**(limit + 8)
        last = prefix(b, d, h)
        whole = prefix(b, d, 1)
        ceiling = whole + 1
        for sign, diag in ((1, forward), (-1, reflected)):
            if sign == 1:
                poly_b, poly_c, a0, p_last = b, c, whole, last
            else:
                poly_b, poly_c, a0 = -2 * ceiling - b, ceiling**2 + b * ceiling + c, 0
                p_last = ceiling * h - last - 1
            digits = []
            columns = [0] * (2 * limit + 1)
            trits = [p_last // 3**(limit + 8 - j) % 3 for j in range(1, limit + 9)]
            p = a0
            tail = -(a0 * a0 + poly_b * a0 + poly_c)
            near_zero = 0
            for m, a in enumerate(trits[:limit], 1):
                extend(columns, digits, a)
                p = 3 * p + a
                q = 3**m
                p_actual = prefix(b, d, q)
                if sign == -1:
                    p_actual = ceiling * q - p_actual - 1
                require(p == p_actual, "prefix floor")
                scaled = column_value(columns, m)
                norm = p * p + poly_b * q * p + poly_c * q * q
                tail = 3 * tail - (2 * a0 + poly_b) * a - columns[m]
                require(scaled - norm == q * tail, "integer carry and unreduced square")
                residue = F(p * p % q, q)
                require(scaled % q == residue * q, "root residue")
                if m >= 12 and 1 not in trits[m:m + length] and sign == 1:
                    require(residue > delta, "zero arc at genuine cut")
                    near_zero += 1
                if m >= 12 and 1 not in trits[m:m + 8]:
                    require(not F(4, 9) <= residue <= F(4, 9) + diag,
                            "diagonal arc at genuine cut")
                if name == "sqrt5" and sign == 1 and m >= 4:
                    if trits[m] == 0 and F(1, 20) <= residue <= F(9, 20):
                        require(trits[m + 1] == 1, "coordinator implication")
                    if 1 not in trits[m:m + 2]:
                        require(not F(4, 81) <= residue <= F(1, 2), "two-trit arc")
            if sign == 1:
                counts.append(near_zero)
    return counts


def audit_interval_budget():
    # Independent ordered-pair enumeration for each terminal prefix.
    limit = 64
    digits = [prefix(0, 20, 3**j) % 3 for j in range(1, limit + 1)]
    a_sum = 0
    checks = 0
    for v, a in enumerate(digits, 1):
        a_sum += a
        support = [i for i in range(1, v + 1) if digits[i - 1]]
        sums = {i + j for i in support for j in support}
        for u in range(v):
            # v_v - v_u < 1 and D < 9/2.
            linear = F(9, 4) * (sum(digits[u:v]) + 1)
            for width in (1, 2, 4, 8):
                distinct = sum(u < k <= v - 1 + width for k in sums)
                far = F(a_sum * a_sum, 2 * 3**width)
                require(v - u <= width * distinct + far + linear, "interval budget")
                checks += 1
    return checks


def audit_prefix_carries():
    checked = 0
    anchor = 3
    q = 3**anchor
    for early in product(range(3), repeat=anchor):
        for late in product((0, 2), repeat=6):
            for radicand in (2, 5, 8):
                whole = isqrt(radicand)
                for sign in (1, -1):
                    if sign == 1:
                        digits = [whole, *early, *late]
                        b, c = 0, -radicand
                    else:
                        ceiling = whole + 1
                        digits = [0, *(2 - a for a in early + late)]
                        b, c = -2 * ceiling, ceiling * ceiling - radicand
                    p = 0
                    for a in digits[:anchor + 1]:
                        p = 3 * p + a
                    norm = p * p + b * q * p + c * q * q
                    carry = -(digits[0]**2 + b * digits[0] + c)
                    counts = [0]
                    for m in range(1, len(digits)):
                        counts.append(counts[-1] + int(m > anchor and digits[m] == 2))
                        col = sum(digits[i] * digits[m - i] for i in range(m + 1))
                        carry = 3 * carry - b * digits[m] - col
                        if m >= 2 * anchor:
                            parity = counts[m // 2] + (b // 2) * counts[m]
                            parity += sum(digits[j] * counts[m - j] for j in range(anchor + 1))
                            require((carry + 3**(m - 2 * anchor) * norm + 4 * parity) % 8 == 0,
                                    "full-prefix carry modulo eight")
                            checked += 1
    for period in range(1, 9):
        for k in range(1, 65):
            for r in range(period):
                dist = (k - r - 1) % period + 1
                total = sum(F(1, 3**(k - m)) for m in range(r, k, period))
                cap = F(3**(period - dist), 3**period - 1)
                require(total == cap * (1 - F(1, 3**(period * len(range(r, k, period))))),
                        "residue-class geometric multiplicity")
    return checked


def audit_small_residues():
    p, h, deficit = 2, 1, 1
    hits = []
    two_trit_hits = [0, 0, 0]
    for m in range(32769):
        scaled = 9 * deficit
        a = 2 if 12 * p + 4 <= scaled else int(6 * p + 1 <= scaled)
        residue_num = (-deficit) % h
        if 4 <= m <= 384 and 4 * h <= 81 * residue_num and 2 * residue_num <= h:
            two_trit_hits[a] += 1
        if m >= 12 and 20000 * residue_num <= h:
            direct = isqrt(5 * h * h)
            require(direct == p and direct * direct % h == residue_num,
                    "deep cut independent square")
            lift = (deficit + h - 1) // h
            suffix = isqrt(5 * (729 * h)**2) - 729 * p
            require(1 <= lift <= 4 and suffix == 163 * lift, "deep six-trit witness")
            hits.append((m, suffix))
        deficit = scaled - (6 * a * p + a * a)
        p, h = 3 * p + a, 3 * h
        require(0 < deficit < 2 * p + 1, "integer square-root remainder")
    return hits, two_trit_hits


def audit_controls():
    support = [28 * 2**j for j in range(9)]
    for i in support:
        for shift in (2, 4):
            m = 2 * i - shift
            pairs = [(p, q) for p in support for q in support
                     if max(p, q) <= m < p + q]
            require(pairs == [(i, i)], "dyadic diagonal")
    cap = 65536
    support = set()
    k = 1
    while k * k <= 4 * cap:
        q = 2**(1 + (k.bit_length() - 1) // 2)
        n = q * ((k * k + 4 * q - 1) // (4 * q))
        if n <= cap:
            support.add(n)
        k += 1
    sums = {i + j for i in support for j in support if i + j <= cap}
    return len(support), len(sums)


def main():
    audit(Path(__file__).read_bytes())
    mutations = ("x = float(1)", "x = complex(1)", "x = 1.0", "x = 1j",
                 "x = 1 / 2", "x /= 2", "assert True", "x = builtins.float(1)")
    for source in mutations:
        try:
            audit(source)
        except ValueError:
            continue
        raise ValueError("AST mutation survived")
    margins = audit_dictionaries()
    words = audit_words()
    counts = audit_roots(384)
    budgets = audit_interval_budget()
    carries = audit_prefix_carries()
    small, by_trit = audit_small_residues()
    size, sums = audit_controls()
    lines = [
        "Phase 57 A2 | exact ternary square | sqrt5,phi,sqrt2,sqrt8",
        f"zero-arc lower margins, floored millionths: {margins}",
        f"eight-trit diagonal cylinders: {8 * 256}; AST mutations: {len(mutations)}",
        f"all ternary words at lengths 1..6: {words}; arbitrary integer parts tested",
        f"actual cuts: 384 per root and orientation; forward outer-window counts: {counts}",
        f"sqrt5 interval budgets through 64: {budgets}; isolated dyadic cuts: 18",
        f"raw prefix carry congruences modulo eight: {carries}; periods 1..8",
        f"sqrt5 small residues m=12..32768 (cut,suffix value): {small}",
        f"sqrt5 two-trit arc m=4..384 by next digit 0,1,2: {by_trit}",
        f"rounded support through 65536: {size}; distinct pair sums: {sums}",
    ]
    sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
