"""Exact finite checks for Phase 63 W1-C2. No asymptotic onset is inferred."""

import ast
import sys
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import product
from math import gcd, isqrt
from pathlib import Path


def check(ok, message):
    if not ok:
        raise ValueError(message)


def audit(source):
    banned = {"float", "complex", "eval", "exec", "compile", "__import__"}
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Assert, ast.Div)):
            raise ValueError("forbidden syntax")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in banned:
            raise ValueError("inexact literal")
        if isinstance(node, ast.Name) and node.id in banned:
            raise ValueError("forbidden name")
        if isinstance(node, ast.Attribute) and node.attr in banned:
            raise ValueError("forbidden attribute")
        if isinstance(node, ast.alias) and {node.name, node.asname} & banned:
            raise ValueError("forbidden import")
        if isinstance(node, ast.Pow):
            # Negative exponents on integers would silently change the domain.
            check(False, "use an explicitly checked integer power")


def integer_power(base, exponent):
    check(type(base) is type(exponent) is int and exponent >= 0, "power domain")
    return pow(base, exponent)


def self_test():
    source = Path(__file__).read_bytes()
    check(b"\r" not in source and source.endswith(b"\n"), "checker line endings")
    audit(source)
    fixtures = (
        "x=1.25", "x=2j", "x=float(3)", "x=complex(1,2)", "x=1/2",
        "x/=2", "assert False", "eval('1')", "exec('pass')", "x=obj.float",
        "from builtins import exec as run", "x=2**-1",
    )
    for code in fixtures:
        try:
            audit(code)
        except ValueError:
            continue
        raise ValueError("unsafe fixture accepted")
    for action in (lambda: check(False, "probe"), lambda: integer_power(3, -1)):
        try:
            action()
        except ValueError:
            continue
        raise ValueError("inactive failure path")
    audit("a=Fraction(1,3)\nb=2//3")
    return len(fixtures)


def value(word):
    p = 0
    for d in word:
        p = 3 * p + d
    return p


def floors(digits):
    p = [1]
    for digit in digits[1:]:
        p.append(3 * p[-1] + digit)
    return p


def square_gap(p, q):
    return 2 * q * q - p * p


def bracket(p, q):
    return 0 < square_gap(p, q) < 2 * p + 1


def above(a, b):
    """a sqrt(2) > b for integers a >= 0 and arbitrary b."""
    check(a >= 0, "sign of radical")
    return b < 0 or 2 * a * a > b * b


def near_integer(a, b, denom, radius):
    """Distance of a sqrt(2) + b from denom Z, strictly below radius."""
    k = (isqrt(2 * a * a) + b) // denom
    lo = k * denom + radius - b
    hi = (k + 1) * denom - radius - b
    return (lo > 0 and 2 * a * a < lo * lo) or above(a, hi)


def test_pair(p, m, n, q):
    a = q[2 * m - n]
    w = p[n] - q[n - m] * p[m]
    r = (p[m] * p[m]) % a
    sm = p[m + 4] - 81 * p[m]
    sn = p[n + 4] - 81 * p[n]
    return (2 * (81 * w + sn) * 81 * a, r * 81 * 81 - sm * sm, 81 * 81 * a)


def passes(triple):
    a, b, denom = triple
    return near_integer(a, b, denom, denom // 27)


def energy(items, multiply=False):
    counts = Counter((a * b if multiply else a + b) for a in items for b in items)
    return sum(v * v for v in counts.values())


def minimal(items, multiply=False):
    s = len(items)
    check(energy(items, multiply) == 2 * s * s - s, "excess ordered energy")


def bin_sample(p, d, q, ell, formal=False):
    cuts = range(ell, 4 * ell + 1)
    z, primitive, stripped, words = [], [], [], []
    for i in cuts:
        f = square_gap(p[i], q[i])
        if formal:
            f %= 8 * q[i]
        t = 2 if p[i] % 2 == 0 else 1
        z.append(f // q[i - ell])
        words.append(p[i + ell] - q[ell] * p[i])
        if d[i] == 2:
            primitive.append(z[-1])
            stripped.append(f // (q[i - ell] * t))
    minimal(z)
    minimal(words)
    minimal(primitive, True)
    minimal(stripped)
    minimal(stripped, True)
    return len(primitive)


def genuine(q):
    limit = 384
    p = [isqrt(2 * t * t) for t in q[:481]]
    d = [0] + [v - 3 * u for u, v in zip(p, p[1:])]
    f = [square_gap(v, t) for v, t in zip(p, q)]
    check(floors(d) == p and d[1:9] == [1, 0, 2, 0, 1, 1, 2, 2], "prefix")
    carry = f[0]
    anchors = switches = middle = 0
    for i in range(limit + 1):
        check(bracket(p[i], q[i]), "floor bracket")
        if i:
            carry = 3 * carry - 2 * d[i] - sum(d[j] * d[i - j] for j in range(1, i))
        old = sum(d[j] * q[i - j] * (p[i] % q[j]) for j in range(1, i + 1))
        check(q[i] * carry - old == f[i], "old square")
        for m in range(i + 1):
            h = q[i - m]
            v = p[i] - h * p[m]
            check(h * h * f[m] - 2 * h * p[m] * v - v * v == f[i], "shift")
            check(2 * h * p[m] + 2 * v == 2 * p[i], "shifted linear coefficient")
            if i > m and d[i] == 2:
                check(v % 3 == p[i] % 3 == 2, "primitive offset")
            anchors += 1
        one = 6 * p[i] + 1 < 9 * f[i] < 12 * p[i] + 4
        check(one == (d[i + 1] == 1), "one-step square exit")
        middle += int(one)
        if i and d[i] == 2:
            check(f[i] % 3 == 2 and f[i] % 5 != 0, "primitive exclusions")
            check(gcd(f[i], 24) == (2 if p[i] % 2 == 0 else 1), "stripped norm")
        pp = isqrt(8 * q[i] * q[i])
        pn = isqrt(8 * q[i + 1] * q[i + 1])
        c = pp - 2 * p[i]
        check(c in (0, 1), "companion carry")
        check(square_gap(pp, 2 * q[i]) == 4 * f[i] - 4 * p[i] * c - c * c,
              "companion branch")
        if d[i + 1] != 1 and d[i + 2] != 1:
            change = d[i + 1] != d[i + 2]
            check((pn - 3 * pp == 1) == change, "switch")
            switches += int(change)
    check(anchors == (limit + 1) * (limit + 2) // 2, "anchor coverage")
    check(energy([1, 2, 3]) > 15 and energy([1, 2, 4], True) > 15, "diagonal")
    for i in (7, 10):
        check(d[i:i + 2] == [2, 2] and p[i + 1] == 3 * p[i] + 2, "multiplicity")
    samples = [bin_sample(p, d, q, ell) for ell in (32, 64, 96)]
    return p, d, f, (anchors, middle, switches, samples)


def near_doubling(p, d, f, q):
    tested = paired = 0
    largest = (0, 0, 0)
    handoff = (0, 0)
    for m in range(1, 193):
        for n in range(m + 1, 2 * m + 1):
            a, b = q[2 * m - n], q[n - m]
            w = p[n] - b * p[m]
            check((4 * a * q[n] - 2 * q[m] * q[m] - p[m] * p[m],
                   2 * p[m] * q[m] - 2 * a * p[n]) == (f[m], -2 * a * w),
                  "two radical coefficients")
            check((f[m] + p[m] * p[m]) % a == 0 and passes(test_pair(p, m, n, q)),
                  "rounded checkpoint")
            tested += 1
            if d[m + 1] == 2:
                check(passes(test_pair(p, m + 1, n, q)), "second checkpoint")
                paired += 1
                if m >= 5 and n >= 2 * m - 3:
                    g = 1
                    for j in (m, m + 1):
                        v = p[n] - q[n - j] * p[j]
                        z = gcd(f[j], v * (2 * p[n] - v))
                        check(z == gcd(f[j], f[n]), "overlap transport")
                        g *= z
                    largest = max(largest, (g, m, n))
                    if n == 2 * m:
                        handoff = max(handoff, (g, m))
    check(tested == 192 * 193 // 2, "pair count")
    eligible = [i for i in range(96, 385) if d[i] == 2]
    pairs = [(gcd(f[i], f[j]), i, j) for i in eligible for j in eligible if i < j]
    check(2 * len(pairs) == len(eligible) * (len(eligible) - 1), "gcd coverage")
    for g, i, j in pairs:
        b = q[j - i]
        w = p[j] - b * p[i]
        reduced = g // gcd(g, w)
        check(w > 0 and gcd(3, g) == 1, "gcd domain")
        check((2 * b * p[i] + w) % reduced == 0, "linear elimination")
        check((8 * q[j] * q[j] - w * w) % reduced == 0, "quadratic elimination")
    return tested, paired, largest, handoff, len(pairs), max(pairs)


def cover():
    choices = []
    for digit, *word in product((0, 2), repeat=5):
        t = Fraction(value(word), 81)
        a = Fraction(value([2] + word[:3]), 81)
        r = (3 * digit + 2) % 9
        c = a * a + Fraction(r * r % 9, 9) - t * t * Fraction(1, 9)
        choices.append((c, [digit, 2] + word))
    good = {}
    for i in range(81):
        for c, word in choices:
            delta = (Fraction(2 * i + 1, 162) - c + Fraction(1, 2)) % 1 - Fraction(1, 2)
            if abs(delta) + Fraction(1, 162) <= Fraction(3641, 59049):
                good[i] = word
                break
    bad = set(range(81)) - set(good)
    counts = [len(bad)]
    for _ in range(4):
        bad = {i for i in bad if any((3 * i + digit) % 81 in bad for digit in range(3))}
        counts.append(len(bad))
    check(counts == [18, 4, 2, 1, 0], "uncovered walks")
    scale = 1000000000000
    root = isqrt(8 * scale * scale)
    ends = list(product((0, 2), repeat=10))
    residues = sorted(root * value(w) % scale for w in ends)
    gap = max(b - a for a, b in zip(residues, residues[1:] + [residues[0] + scale]))
    check((gap + 2 * integer_power(3, 10)) * 59049 < 733 * scale, "mesh margin")
    return good, ends, counts, gap


def trials(p, q, good, ends):
    # One fixed fake path. All indices are absolute, including the anchor.
    d = [0] + [int(c) for c in "10201122"] + [0] * 8
    for i in range(17, 551):
        bit = sha256(str(i).encode("ascii")).digest()[0] & 1
        d.append(2 * (i % 25 if i % 25 < 2 else bit))
    check(floors(d)[8] == p[8] and floors(d)[16] < p[16], "trial anchor")
    checkpoints = []
    for k in range(6, 11):
        for m in range(25 * k + 6, 25 * k + 11):
            cell = isqrt(32 * q[m - 1] * q[m - 1] * 81 * 81) % 81
            if cell in good:
                break
        else:
            raise ValueError("no covered checkpoint")
        d[m:m + 6] = good[cell]
        checkpoints.append(m)
    for m in checkpoints:
        n = 2 * m
        d[n + 1:n + 5] = [0] * 4
        for word in ends:
            d[n - 9:n + 1] = word
            trial = floors(d[:n + 5])
            if all(passes(test_pair(trial, j, n, q)) for j in (m, m + 1)):
                break
        else:
            raise ValueError("no simultaneous pass")
    for word in product((0, 2), repeat=8):
        d.extend([2] + list(word) + [0] * 14 + [2, 0])
    check(all(d[i] == 2 * (i % 25) for i in range(17, len(d)) if i % 25 < 2),
          "forced sites")
    check(set(d[9:]) == {0, 2}, "outer graft")
    factors = {tuple(d[j:j + 8]) for j in range(552, len(d) - 7, 25)}
    check(factors == set(product((0, 2), repeat=8)), "factor enumeration")
    trial = floors(d[:551])
    for m in checkpoints:
        check(d[m + 1] == 2 and all(passes(test_pair(trial, j, 2 * m, q))
                                    for j in (m, m + 1)), "persistent passes")
        check(all(not bracket(trial[j], q[j]) for j in (m, m + 1, 2 * m)),
              "false positive on initialized bracket")
    bins = bin_sample(trial, d, q, 64, True)
    return checkpoints, len(factors), bins


def main():
    rejected = self_test()
    q = [integer_power(3, i) for i in range(551)]
    p, d, f, first = genuine(q)
    second = near_doubling(p, d, f, q)
    good, ends, counts, gap = cover()
    fake = trials(p, q, good, ends)
    lines = [
        f"AST negatives={rejected} active failures=2",
        f"anchors, ones, outer switches, post-2 counts={first}",
        f"pairs, paired, max overlap, exact doubling, gcd pairs, max gcd={second}",
        f"uncovered={counts} mesh gap numerator={gap}",
        f"trial checkpoints, length-8 factors, post-2 count={fake}",
        "Finite certificate only",
    ]
    sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
