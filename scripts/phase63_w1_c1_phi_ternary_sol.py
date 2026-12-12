#!/usr/bin/env python3
"""Exact finite checks for Phase 63 Wave I, ternary digit 1 in phi."""

import ast
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import isqrt, lcm
from pathlib import Path
import sys


FORBIDDEN = {"float", "complex", "eval", "exec"}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def audit(source):
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Assert, ast.Div)):
            raise ValueError(type(node).__name__)
        if isinstance(node, ast.Constant):
            if type(node.value) not in (int, bool, str, bytes, type(None)):
                raise ValueError("inexact literal")
        for attribute in ("id", "attr", "arg", "name", "asname"):
            identifier = getattr(node, attribute, None)
            if isinstance(identifier, str) and FORBIDDEN.intersection(identifier.split(".")):
                raise ValueError(identifier)


def audit_self():
    source = Path(__file__).read_bytes()
    check(b"\r" not in source and source.endswith(b"\n"), "checker must use LF")
    audit(source)
    fixtures = (
        "float(1)", "complex(1)", "1.0", "2j", "1 / 2", "assert False",
        "eval('1')", "exec('pass')", "builtins.float(1)", "from builtins import eval as e",
    )
    for fixture in fixtures:
        try:
            audit(fixture)
        except ValueError:
            continue
        raise ValueError(f"AST accepted fixture {fixture}")
    audit("q = Fraction(1, 2); n = 3**4 // 2")
    return len(fixtures)


def value(word):
    result = 0
    for digit in word:
        result = 3 * result + digit
    return result


def trits(p, width):
    return tuple(p // 3**j % 3 for j in range(width - 1, -1, -1))


def phi_floor(q):
    return (q + isqrt(5 * q * q)) // 2


def norm(q, p):
    return q * q + p * q - p * p


def floors(digits):
    prefixes = [digits[0]]
    for d in digits[1:]:
        prefixes.append(3 * prefixes[-1] + d)
    return prefixes


def sign(a, b):
    """Sign of a + b sqrt(5), for rational a and b."""
    if b < 0:
        return -sign(-a, -b)
    if a >= 0:
        return int(a > 0 or b > 0)
    comparison = 5 * b * b - a * a
    return int(comparison > 0) - int(comparison < 0)


def radical_floor(a, b):
    check(b >= 0, "radical floor requires nonnegative radical coefficient")
    denominator = lcm(a.denominator, b.denominator)
    ra = a.numerator * (denominator // a.denominator)
    rb = b.numerator * (denominator // b.denominator)
    return (ra + isqrt(5 * rb * rb)) // denominator


def rounded_pass(digits, p, m, i):
    n = 2 * m
    a = 3**(2 * i - n)
    w = p[n] - 3**(n - i) * p[i]
    early = Fraction(value(digits[i + 1:i + 5]), 81)
    late = Fraction(value(digits[n + 1:n + 5]), 81)
    rational = Fraction(p[i]**2 % a - early**2, a)
    radical = w + late
    floor = radical_floor(rational, radical)
    epsilon = Fraction(1, 36)
    return (
        sign(rational - floor - epsilon, radical) < 0
        or sign(rational - floor - 1 + epsilon, radical) > 0
    )


def column(digits, i):
    return sum(digits[j] * digits[i - j] for j in range(1, i))


def old_square(digits, i):
    return sum(
        Fraction(digits[j] * digits[k], 3**(j + k - i))
        for j in range(1, i + 1)
        for k in range(i + 1 - j, i + 1)
    )


def shifted_squares(digits, p, anchor, end, precision):
    q0 = 3**anchor
    p0 = p[anchor]
    b0 = 2 * p0 - q0
    shifted = (0,) + digits[anchor + 1:end + 1]
    carry = norm(q0, p0)
    scale = 3**precision
    for k in range(end - anchor + 1):
        if k:
            carry = 3 * carry - b0 * shifted[k] - column(shifted, k)
        q = 3**(anchor + k)
        h = 3**k
        square = old_square(shifted, k)
        f = norm(q, p[anchor + k])
        check(h * (carry - square) == f, f"initialized square {anchor}, {k}")
        ceiling = -(-scale * square // 1)
        cut_bin = (scale * f) // q
        check(
            cut_bin == (scale * carry - ceiling) // q0,
            f"shifted bin {anchor}, {k}",
        )
        if anchor == 0:
            yield k, carry, square, cut_bin


def pair_counts(indices, bins, multiply=False):
    keys = set()
    for i, j in combinations_with_replacement(indices, 2):
        key = bins[i] * bins[j] if multiply else bins[i] + bins[j]
        check(key not in keys, f"nonpermutation collision at {i}, {j}")
        keys.add(key)
    return len(keys)


def genuine_checks():
    limit = 160
    precision = 40
    digits = trits(phi_floor(3**limit), limit + 1)
    p = floors(digits)
    q = [3**i for i in range(limit + 1)]
    f = [norm(qi, pi) for qi, pi in zip(q, p)]
    b = [2 * pi - qi for qi, pi in zip(q, p)]
    anchor_pairs = 0
    near_pairs = 0
    switches = 0
    double_passes = 0
    stripped = {}
    for i in range(limit + 1):
        check(p[i] == phi_floor(q[i]), f"independent floor at {i}")
        check(0 < f[i] < b[i] + 1, f"floor bracket at {i}")
        check(b[i]**2 + 4 * f[i] == 5 * q[i]**2, f"discriminant at {i}")
        p_comp = isqrt(5 * q[i]**2)
        carry = p_comp + q[i] - 2 * p[i]
        check(carry in (0, 1), f"companion carry at {i}")
        f_comp = 5 * q[i]**2 - p_comp**2
        check(f_comp == 4 * f[i] + 2 * carry * q[i] - 4 * carry * p[i] - carry**2,
              f"companion norm at {i}")
        if i < limit:
            middle = 3 * b[i] + 1 < 9 * f[i] < 6 * b[i] + 4
            check(middle == (digits[i + 1] == 1), f"exact middle inequality at {i}")
        if 0 < i < limit and digits[i] != 1 and digits[i + 1] != 1:
            actual = p_comp - 3 * isqrt(5 * q[i - 1]**2)
            check(actual == (digits[i] + digits[i + 1]) // 2, f"partner switch at {i}")
            switches += 1
        if i and digits[i] == 2:
            check(p[i] % 3 == 2 and f[i] % 6 == 5, f"primitive label at {i}")
            divisor = 5 if b[i] % 5 == 0 else 1
            check(f[i] % divisor == 0 and f[i] % 25 != 0, f"five-adic norm at {i}")
            stripped[i] = (3**precision * f[i]) // (divisor * q[i])
        for anchor in range(i + 1):
            h = q[i] // q[anchor]
            v = p[i] - h * p[anchor]
            check(0 <= v < h and b[i] == h * b[anchor] + 2 * v,
                  f"affine coefficient at {anchor}, {i}")
            check(f[i] == h * h * f[anchor] - h * b[anchor] * v - v * v,
                  f"affine norm at {anchor}, {i}")
            anchor_pairs += 1
        for n in range(i + 1, min(2 * i, limit) + 1):
            a = 3**(2 * i - n)
            h = q[n] // q[i]
            w = p[n] - h * p[i]
            # u_i = (-b_i + q_i sqrt(5))/2. Compare both coefficients.
            constant = Fraction(5 * q[n], 2) - Fraction(b[i]**2 + 5 * q[i]**2, 4 * a)
            radical = Fraction(b[i] * q[i], 2 * a) - Fraction(b[n], 2)
            check(constant == Fraction(f[i], a) and radical == -w,
                  f"exact two-cut identity at {i}, {n}")
            check((f[i] + p[i]**2) % a == 0, f"old residue at {i}, {n}")
            d = digits[i + 1]
            next_word = p[n] - (h // 3) * p[i + 1]
            check(
                Fraction(f[i + 1], 9 * a) - Fraction(f[i], a)
                == Fraction(-3 * b[i] * d - d*d, 9 * a)
                and w - next_word == Fraction(d * q[i], 3 * a),
                f"shared-endpoint cancellation at {i}, {n}",
            )
            near_pairs += 1
        if i and 2 * i + 4 <= limit and digits[i + 1] == 2:
            check(all(rounded_pass(digits, p, i, j) for j in (i, i + 1)),
                  f"genuine double test at {i}")
            double_passes += 1

    absolute_bins = {}
    for i, carry, square, cut_bin in shifted_squares(digits, p, 0, limit, precision):
        scale = 3**precision
        residue = (scale * (carry % 8) + (-scale * square // 1)) % (8 * scale)
        check(residue == cut_bin, f"old-square remainder at {i}")
        absolute_bins[i] = cut_bin
    for anchor in (1, 8, 53, 100):
        list(shifted_squares(digits, p, anchor, limit, precision))
    indices = list(range(precision, limit + 1))
    eligible = [i for i in indices if digits[i] == 2]
    sums = pair_counts(indices, absolute_bins)
    products = pair_counts(eligible, absolute_bins, multiply=True)
    check(pair_counts(eligible, stripped, multiply=True) == products, "stripped products")
    check(pair_counts(eligible, stripped) == products, "stripped sums")
    edges = [i for i in indices[:-1] if digits[i + 1] == 0]
    defects = {i: absolute_bins[i + 1] - 3 * absolute_bins[i] for i in edges}
    check(set(defects.values()) <= {0, 1, 2}, "zero-edge defects")
    witness = next(
        (i, j) for i, j in combinations(edges, 2) if j > i + 1 and defects[i] == defects[j]
    )
    i, j = witness
    check(absolute_bins[i + 1] + 3 * absolute_bins[j]
          == 3 * absolute_bins[i] + absolute_bins[j + 1], "four-term collision")
    return anchor_pairs, near_pairs, switches, double_passes, sums, products, witness


BLOCKS = ((0, 2, 0, 2, 2), (0, 2, 2, 2, 2))


def padding(length):
    return (BLOCKS[0] * ((length + 4) // 5))[:length]


def sparse_checks():
    anchor = 8
    labels = ((42, (0, 2, 2, 0, 2), 103), (148, (0, 2, 2, 2, 0), 54),
              (360, (0, 2, 0, 0, 0), 13))
    digits = trits(phi_floor(3**anchor), anchor + 1) + (0,) * 6 + (2, 2)
    for m, local, mask in labels:
        digits += padding(m - len(digits)) + local
        digits += padding(max(0, 2 * m - 40 - (len(digits) - 1)))
        for bit in range(7, -1, -1):
            digits += BLOCKS[(mask >> bit) & 1]
        digits += BLOCKS[0][:4] + (2, 2)
    p = floors(digits)
    check(set(digits[anchor + 1:]) == {0, 2}, "outer graft")
    check(phi_floor(3**14) >= p[14] + 1, "whole graft cylinder below phi")
    for m, _, _ in labels:
        check(digits[m + 1] == 2, f"sparse trit at {m}")
        check(all(rounded_pass(digits, p, m, i) for i in (m, m + 1)), f"sparse pass {m}")
        for i in (m, m + 1, 2 * m):
            qi = 3**i
            check(norm(qi, p[i]) >= 2 * p[i] - qi + 1, f"wrong floor bracket at {i}")
            h = 3**(i - anchor)
            v = p[i] - h * p[anchor]
            b0 = 2 * p[anchor] - 3**anchor
            check(norm(qi, p[i]) == h * h * norm(3**anchor, p[anchor]) - h * b0 * v - v*v,
                  f"sparse initialized transport at {i}")
    for m in (39, 43, 145, 149, 356, 358):
        check(digits[m + 1] == 2, f"omitted checkpoint is eligible at {m}")
        check(not all(rounded_pass(digits, p, m, i) for i in (m, m + 1)),
              f"omitted checkpoint fails at {m}")

    checksum = 0
    t = 1
    for i in range(1, len(digits)):
        actual = column(digits, i)
        if i > 2 * anchor:
            mixed = sum(digits[j] * (digits[i - j] // 2) for j in range(1, anchor + 1))
            middle = digits[i // 2] // 2 if i % 2 == 0 else 0
            check(actual % 8 == 4 * ((mixed + middle) % 2), f"late column modulo 8 at {i}")
            checksum += 1
        t = (3 * t - digits[i] - actual) % 8
        if i in (42, 148, 360, 720):
            f = norm(3**i, p[i])
            square = old_square(digits, i)
            check((Fraction(f, 3**i) + square) % 8 == t, f"old square of graft at {i}")
    return len(digits) - 1, checksum


def formal_bins():
    anchor = 8
    end = 160
    precision = 40
    digits = trits(phi_floor(3**anchor), anchor + 1) + (0,) * 6 + (0, 2) * 73
    p = floors(digits)
    y = Fraction(p[14], 3**14) + Fraction(1, 4 * 3**14)
    check(1 < y and phi_floor(3**14) >= p[14] + 1, "periodic graft below phi")
    bins = {}
    for i in range(precision, end + 1):
        qi = 3**i
        check(p[i] == y * qi // 1, f"periodic floor {i}")
        f = norm(qi, p[i])
        check(f >= 2 * p[i] - qi + 1, f"formal bracket failure {i}")
        bins[i] = (3**precision * f) // qi
        if digits[i] == 2:
            check(y * qi - p[i] == Fraction(1, 4), f"periodic post-2 phase at {i}")
    candidates = list(range(precision, end + 1))
    eligible = [i for i in candidates if digits[i] == 2]
    groups = {}
    for a, d in combinations_with_replacement(eligible, 2):
        groups.setdefault(a + d, []).append((a, d))
    equal_scales = 0
    for pairs in groups.values():
        for (a, d), (b, c) in combinations(pairs, 2):
            h = b - a
            check(h == d - c and 0 < h and b <= c, f"equal exponent sums at {a}, {b}")
            w1 = p[b] - 3**h * p[a]
            w2 = p[d] - 3**h * p[c]
            difference = 3**c * w1 - 3**a * w2
            phases = Fraction(3**d + 3**a - 3**c - 3**b, 4)
            check(difference == phases and 2 * difference >= 3**c * w1,
                  f"formal product cross term at {a}, {b}, {c}, {d}")
            equal_scales += 1
    check(digits[41:81] == digits[43:83] == digits[45:85] == digits[47:87],
          "aligned periodic word collision")
    return pair_counts(candidates, bins), pair_counts(eligible, bins, multiply=True), equal_scales


MARKERS = ("00202", "002002", "0020002")
STATES = ("", "0", "00", "002", "0020", "00200", "002000")


def safe(word):
    return all(marker not in word for marker in MARKERS)


def graph_checks():
    transitions = {
        state: [
            max((suffix for suffix in STATES if (state + digit).endswith(suffix)), key=len)
            for digit in "02" if safe(state + digit)
        ]
        for state in STATES
    }
    counts = dict.fromkeys(STATES, 1)
    samples = {}
    for length in range(1, 31):
        counts = {state: sum(counts[target] for target in transitions[state]) for state in STATES}
        if length <= 13:
            check(counts[""] == sum(safe("".join(word)) for word in product("02", repeat=length)),
                  f"safe-word graph at {length}")
        if length in (5, 10, 20, 30):
            samples[length] = counts[""]
    for numerator, denominator, expected in ((15, 8, -1), (19, 10, 1)):
        r = Fraction(numerator, denominator)
        poly = (r**4 * (r - 1) - 1) * (r**2 - r - 1) - r**3
        check(poly * expected > 0, "spectral root bracket")
    return tuple(samples.values())


def main():
    fixtures = audit_self()
    anchors, near, switches, passes, sums, products, witness = genuine_checks()
    graft_depth, late_columns = sparse_checks()
    formal_sums, formal_products, equal_scales = formal_bins()
    safe_counts = graph_checks()
    lines = (
        "FINITE CERTIFICATE: phi, ternary digit 1",
        f"AST negative fixtures: {fixtures}",
        f"Genuine cuts 0..160: {anchors} affine pairs, {near} near-doubling pairs",
        f"Companion outer pairs: {switches}; genuine double passes: {passes}",
        f"Precision 40: {sums} genuine pair sums, {products} genuine post-2 products",
        f"Genuine four-term zero-edge collision: cuts {witness[0]}, {witness[1]}",
        f"Sparse graft through {graft_depth}: passes at 42,148,360; 6 omitted failures",
        f"Sparse graft: {late_columns} late columns modulo 8",
        f"Periodic initialized graft: {formal_sums} formal sums, {formal_products} formal products",
        f"Periodic graft equal-exponent product comparisons: {equal_scales}",
        f"Safe-word counts at 5,10,20,30: {','.join(map(str, safe_counts))}",
    )
    sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()

