"""Exact certificates for the Pell denominators and ternary forcing intervals."""

import ast
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt
from pathlib import Path
import sys


def require(condition, context):
    if not condition:
        raise ValueError(context)


def audit_source():
    tree = ast.parse(Path(__file__).read_bytes())
    banned = {"float", "complex", "assert"}
    for node in ast.walk(tree):
        require(not isinstance(node, (ast.Div, ast.Assert)), type(node).__name__)
        require(getattr(node, "id", "") not in banned, "forbidden name")
        require(getattr(node, "attr", "") not in banned, "forbidden attribute")
        if isinstance(node, ast.Constant):
            require(type(node.value).__name__ not in banned, "inexact literal")


# y = (a sqrt(d) + b)/c. The last entry is the squared polynomial derivative.
ROOTS = {
    "sqrt5": (5, 1, 0, 1, 20),
    "phi": (5, 1, 1, 2, 5),
    "sqrt2": (2, 1, 0, 1, 8),
    "sqrt8": (2, 2, 0, 1, 32),
}
# Root, residue endpoints, word length, sharp uniform threshold on irrational
# tails, and an outer word and wrap index witnessing failure one cut earlier.
RULES = (
    ("sqrt5", F(4, 81), F(1, 2), 2, 4, (8, 4)),
    ("sqrt5", F(0), F(1, 20000), 6, 4, (656, 4)),
    ("phi", F(0), F(3, 1000), 5, 5, (218, 2)),
    ("sqrt2", F(0), F(9, 1000), 3, 2, (20, 2)),
    ("sqrt8", F(0), F(19, 1000), 3, 4, (24, 5)),
)


def pell(d, n):
    """Binary powering of floor(sqrt(d)) + sqrt(d) in Z[sqrt(d)]."""
    a, b = isqrt(d), 1
    p, q = 1, 0
    while n:
        if n % 2:
            p, q = p * a + d * q * b, p * b + q * a
        a, b = a * a + d * b * b, 2 * a * b
        n //= 2
    return p, q


def valuation(n, prime):
    require(n > 0, "valuation of zero")
    v = 0
    while n % prime == 0:
        v += 1
        n //= prime
    return v


def check_pell():
    for d in (5, 2):
        a = isqrt(d)
        old, current = (1, 0), (a, 1)
        for n in range(1, 257):
            p, q = current
            require(current == pell(d, n), ("CF recurrence", d, n))
            require(p * p - d * q * q == (-1)**n and gcd(p, q) == 1, "norm")
            v = valuation(q, 3)
            expected = (valuation(n, 3) + (2 if d == 5 else 1)) if n % 4 == 0 else 0
            require(v == expected, ("valuation", d, n))
            for m in (0, 1, max(0, v - 1), v, v + 1, n):
                g = min(v, m)
                qred = q // 3**g
                numerator = p * pow(3, m - g, qred) % qred
                require(gcd(numerator, qred) == 1, "numerator")
                require(numerator * 3**g == p * pow(3, m, q) % q, "phase")
            # The ideal inclusion underlying the external gcd theorem.
            P, Q = pell(d, 4 * n)
            require((P - 1) % q == 0 and Q % q == 0, "unit congruence")
            P, Q = pell(d, 2 * n)
            sign = (-1)**n
            require(Q == 2*p*q and (P + sign) % (2*p) == 0
                    and (P - sign) % (2*q) == 0, "actual doubled seed")
            old, current = current, (2 * a * p + old[0], 2 * a * q + old[1])


def digits(z, length):
    return tuple(z // 3**k % 3 for k in reversed(range(length)))


def prefix(name, m):
    d, a, b, c, _ = ROOTS[name]
    h = 3**m
    return (isqrt(d * (a * h)**2) + b * h) // c


def actual_cut(name, m, length):
    h = 3**m
    p = prefix(name, m)
    return F(p * p % h, h), digits(prefix(name, m + length), length)


def compare_derivative(square, u, rhs):
    """Sign of sqrt(square)*u - rhs for nonnegative u and rhs."""
    require(min(u, rhs) >= 0, "squaring sign")
    difference = square * u**2 - rhs**2
    return (difference > 0) - (difference < 0)


def outer_failures(square, lower, upper, length, left_inverse, right_inverse):
    # Endpoints of outer cylinders are rational and cannot be actual tails.
    for word in product((0, 2), repeat=length):
        z = sum(t * 3**i for i, t in enumerate(reversed(word)))
        lo, hi = F(z, 3**length), F(z + 1, 3**length)
        for j in range(1, isqrt(square) + 2):
            left = compare_derivative(square, lo, j - lower + lo**2 * left_inverse)
            right = compare_derivative(square, hi, j - upper + hi**2 * right_inverse)
            if left < 0 and right > 0:
                yield z, j


def check_rules(lines):
    for name, lower, upper, length, start, witness in RULES:
        square = ROOTS[name][-1]
        inv = F(1, 3**(start - 1))
        require(witness in set(outer_failures(square, lower, upper, length, inv, inv)),
                ("sharp tail threshold", name))
        for m in range(start, 12):
            inv = F(1, 3**m)
            require(not list(outer_failures(square, lower, upper, length, inv, inv)),
                    ("finite outer cut", name, m))
        require(not list(outer_failures(square, lower, upper, length, F(1, 3**12), F(0))),
                ("uniform outer tail", name))
        small_hits = []
        for m in range(start):
            r, word = actual_cut(name, m, length)
            if lower <= r <= upper:
                require(1 in word, ("actual exceptional cut", name, m))
                small_hits.append(m)
        g = F(upper - lower, 4)
        cutoffs = []
        for j in range(1, isqrt(square) + 1):
            bound = F(2 * (j - upper + F(g, 2))**2, square * g)
            m = 0
            while 3**m <= bound:
                m += 1
            cutoffs.append(m)
        lines.append(f"{name} r=[{lower},{upper}] uniform={start} "
                     f"last_failure={witness} early_actual_hits={small_hits} cores={cutoffs}")
    left, right = F(1, 8) - F(1, 128), F(1, 6) + F(1, 128)
    require(compare_derivative(20, left, F(1, 2) + left**2) > 0
            and compare_derivative(20, right, 1 - F(4, 81)) < 0
            and F(1, 9) < left < right < F(2, 9), "broad rational core")


def rational_cut(name, n, m):
    d, a, b, c, _ = ROOTS[name]
    p, q = pell(d, n)
    h = 3**m
    require(h * h <= q**3, ("epsilon=1/2 window", n, m))
    denom = c * q
    y = F(((a * p + b * q) * pow(3, m, denom)) % denom, denom)
    error = F(a * h, c * q * (p + isqrt(d) * q))
    return y, error


def check_inner_hits(lines):
    # Each tuple gives a branch j, a genuine Pell index, and a ternary cut.
    hits = {
        "sqrt5": [(2, 16500, 32415), (3, 34000, 66087), (4, 27000, 52432)],
        "phi": [(1, 2719, 2719), (2, 979, 979)],
        "sqrt2": [(1, 426, 426), (2, 1676, 1676)],
        "sqrt8": [(1, 3850, 3850), (2, 394, 394), (3, 118, 118),
                  (4, 392, 392), (5, 205, 205)],
    }
    for name, lower, upper, length, _, _ in RULES:
        if lower:
            continue
        square = ROOTS[name][-1]
        g = F(upper, 4)
        for j, n, m in hits[name]:
            y, error = rational_cut(name, n, m)
            require(compare_derivative(square, y, j - upper + g) >= 0
                    and compare_derivative(square, y, j - g) <= 0,
                    ("compact core", name, n, m))
            require(4 * square * error**2 < g**2 and 3**m * square * g >
                    2 * (j - upper + F(g, 2))**2, "transfer margin")
            r, word = actual_cut(name, m, length)
            require(lower <= r <= upper and 1 in word, "independent radical check")
            lines.append(f"{name} j={j} n={n} m={m} word={''.join(map(str, word))}")


def check_companions(lines):
    for c, w, length in ((2, 11, 3), (2, 15, 3), (8, 13, 5)):
        branches = [(F(27 * j + w, 27 * c), F(27 * j + w + 1, 27 * c))
                    for j in range(c)]
        for lo, hi in branches:
            for z in range(3**length):
                if F(z, 3**length) < hi and F(z + 1, 3**length) > lo:
                    require(set(digits(z, length)) == {0, 1, 2}, "companion preimage")
        for name in ROOTS:
            # 3^m <= Q_128^(3/2) holds through m=120 in both fields.
            for m in range(20, 121):
                y, error = rational_cut(name, 128, m)
                slack = F(1, 108 * c)
                if any(lo + slack <= y <= hi - slack for lo, hi in branches):
                    require(error < F(slack, 2), "companion margin")
                    d, a, b, divisor, _ = ROOTS[name]
                    h = 3**(m + 3)
                    p = (isqrt(d * (c * a * h)**2) + c * b * h) // divisor
                    require(p % 27 == w, "actual companion")
                    require(set(digits(prefix(name, m + length), length)) == {0, 1, 2},
                            "actual aligned digits")
                    lines.append(f"{name} companion={c} word={w} n=128 m={m}")
                    break
            else:
                raise ValueError(("no companion witness in tested block", name, w))


def check_joint_residues(lines):
    # For delta = 1 - sqrt(square)*edge the lower tail limit on branch j
    # simplifies to edge + (j-1)/sqrt(square), exactly edge when j=1.
    rules = (
        (20, F(2 * 178241, 3**13), F(1, 20000),
         ((1, 0, 1, 6), (1, 0, 2, 13), (1, 1, 2, 13))),
        (8, F(257, 729), F(1, 350), ((1, 0, 1, 6), (2, 0, 1, 3))),
    )
    for square, edge, rational_radius, maps in rules:
        scale = 10**15
        d_lo = F(isqrt(square * scale**2), scale)
        d_hi = d_lo + F(1, scale)
        require(d_lo**2 < square < d_hi**2, "derivative enclosure")
        require(compare_derivative(square, edge, 1 - rational_radius) < 0, "inner radius")
        for j in range(1, isqrt(square) + 1):
            lo = edge + F(j - 1, d_hi)
            hi = F(j + F(1, 3**12), d_lo)
            for a, b, c, length in maps:
                first = (3**length * (a * lo + b)) // c
                last = (3**length * (a * hi + b)) // c
                require(0 <= first <= last, "joint cells")
                for z in range(first, last + 1):
                    require(set(digits(z, length)) == {0, 1, 2},
                            ("joint threshold", square, j, a, b, c, length, z))
    require(F(3**13 * rules[0][1], 2) == 178241
            and set(digits(178240, 13)) == {0, 1}, "sharp half-lift obstruction")
    require(3**6 * rules[1][1] == 257
            and set(digits(256, 6)) == {0, 1}, "sharp radical obstruction")
    for j, m in ((1, 128), (2, 1286)):
        v, error = rational_cut("sqrt2", m, m)
        radius = F(1, 350)
        g = F(radius, 4)
        require(compare_derivative(8, v, j - radius + g) >= 0
                and compare_derivative(8, v, j - g) <= 0
                and 32 * error**2 < g**2 and 3**m * 8 * g > 2*(j-radius+F(g, 2))**2,
                "joint compact sqrt2 hit")
        r, w = actual_cut("sqrt2", m, 6)
        require(r <= radius and set(w) == set(digits(prefix("sqrt8", m + 3), 3))
                == {0, 1, 2}, "joint actual radical words")
        lines.append(f"sqrt2/sqrt8 j={j} n=m={m} joint radius=1/350")
    for m in (32415, 66087, 52432):
        require(set(digits(prefix("phi", m + 13), 13)) == {0, 1, 2},
                ("actual half-lift", m))
    lines.append("sharp joint radii: 1-sqrt(20)*356482/1594323; 1-sqrt(8)*257/729")


def check_broad_and_control(lines):
    for m in range(20, 121):
        v, error = rational_cut("sqrt5", 128, m)
        if F(1, 8) <= v <= F(1, 6):
            r, word = actual_cut("sqrt5", m, 2)
            require(error < F(1, 128) and F(4, 81) <= r <= F(1, 2)
                    and word == (0, 1), "broad hit")
            lines.append(f"sqrt5 broad n=128 m={m} word=01")
            break
    else:
        raise ValueError("no broad witness")
    p, q = pell(5, 6)
    t, z = 1, 3 % q
    while z != 1:
        t, z = t + 1, 3 * z % q
    visits = [m for m in range(t) if F(1, 8) <= F(p * pow(3, m, q) % q, q) <= F(1, 6)]
    require((p, q, t) == (2889, 1292, 144) and visits[0] == 16
            and 3**13 <= q*q < 3**14, "late full-period control")
    lines.append(f"sqrt5 control n=6 cycle={t} window_at_epsilon_zero=13 hits={visits}")
    units = [a for a in range(1, q) if gcd(a, q) == 1]
    hits = sum(any(6 * z <= q <= 8 * z for z in
                   (a * 3**m % q for m in range(14))) for a in units)
    require((hits, len(units)) == (248, 576), "unit-seed control")
    require(F(1, 8) < F(11, 81) < F(13, 81) < F(1, 6), "two inner cylinders")
    lines.append(f"same modulus, m=0..13: {hits}/{len(units)} unit seeds enter the broad core")


def main():
    audit_source()
    check_pell()
    lines = ["Pell norm, valuation, unit congruence and phases: d=5,2; n=1..256"]
    check_rules(lines)
    check_inner_hits(lines)
    check_companions(lines)
    check_joint_residues(lines)
    check_broad_and_control(lines)
    sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
