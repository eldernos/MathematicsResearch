"""Exact replay for the Phase 55 Euler exchange. Only integer/rational arithmetic."""

import ast
from fractions import Fraction
from functools import cache
from itertools import product
from math import factorial, gcd, isqrt
from pathlib import Path
import sys


def check(condition, context):
    if not condition:
        raise ArithmeticError(context)


def audit():
    banned = {"float", "complex", "eval", "exec", "compile", "__import__"}
    tree = ast.parse(Path(__file__).read_bytes())
    for node in ast.walk(tree):
        check(not isinstance(node, (ast.Assert, ast.Div, ast.Pow)), type(node).__name__)
        if isinstance(node, ast.Constant):
            check(type(node.value).__name__ not in banned, "inexact constant")
        if isinstance(node, ast.Name):
            check(node.id not in banned, "inexact name")
        if isinstance(node, ast.Attribute):
            check(node.attr not in banned, "inexact attribute")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "pow":
            check(len(node.args) == 3, "use modular pow only")


def power(base, exponent):
    check(type(exponent) is int and exponent >= 0, "natural power")
    result = 1
    for _ in range(exponent):
        result *= base
    return result


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


@cache
def states(modulus, length):
    d, prev = 1, -1
    entries = []
    for k in range(length):
        entries.append((d % modulus, prev % modulus))
        d, prev = ((4 * k + 2) * d + prev) % modulus, d
    return tuple(entries), (d % modulus, prev % modulus)


@cache
def cycle(base, modulus):
    values = [1]
    value = base % modulus
    while value != 1:
        check(len(values) < modulus, "multiplicative period")
        values.append(value)
        value = value * base % modulus
    return tuple(values)


def rows(signed, coefficient, base):
    scale = 4 if coefficient == 1 and base == 3 else 1
    if signed % scale:
        return
    magnitude = abs(signed) // scale
    divisors = set()
    for factor in range(1, isqrt(magnitude) + 1):
        if magnitude % factor == 0:
            divisors.update((factor, magnitude // factor))
    for a in sorted(divisors):
        for parity in (0, 1):
            b = (2 * parity - 1) * signed // (scale * a)
            if gcd(a, b) != 1:
                continue
            if scale == 4:
                if (a + b) % 2 != 1:
                    continue
            elif a * b % 2 != 1:
                continue
            if base == 2 and (b - a if parity == 0 else b + a) % (8 if parity == 0 else 64):
                continue
            yield a, b, parity


def fixed_cover(base, coefficient, row, period, primes):
    a, b, parity = row
    live = range(period)
    used = []
    for p in primes:
        powers = cycle(base, p)
        if period % len(powers):
            continue
        entries, finish = states(p, 2 * p)
        check(finish == entries[0], ("prime cycle", p))
        image = {(a * d + b * prev) % p for d, prev in entries[parity::2]}
        allowed = {i for i, x in enumerate(powers) if coefficient * x % p in image}
        if len(allowed) == len(powers):
            continue
        live_next = [n for n in live if n % len(powers) in allowed]
        if len(live_next) < len(live):
            used.append(p)
        live = live_next
        if not live:
            break
    return live, used


@cache
def column_length(modulus):
    length = 1
    while factorial(length) % modulus:
        length += 1
    return length


@cache
def denominator(k, modulus):
    if k < 0:
        return -denominator(-k - 1, modulus) % modulus
    term = total = 1
    for j in range(1, min(k + 1, column_length(modulus))):
        term = term * (k - j + 1) * (k + j) // j
        total += (-term if j % 2 else term)
    return (-total if k % 2 else total) % modulus


def left_roots(coefficient, row, digit, other, depth):
    a, b, parity = row
    sigma = 2 * parity - 1
    roots = [parity]
    modulus = 1
    for _ in range(depth):
        old = modulus
        modulus *= 3
        new = []
        for root, lift in product(roots, range(3)):
            k = root + 2 * old * lift
            d = denominator(k, modulus)
            if (a * d + b * denominator(k - 1, modulus)) % modulus:
                continue
            # b in the determinant identity is the original, unnormalised coordinate.
            inverse = pow(d, 2 * old - 1, modulus)
            p = -sigma * b * (2 if coefficient == 1 else 1) * inverse
            if digit == 1:
                prefix = (p - 1) * ((modulus + 1) // 2) % modulus
            else:
                prefix = (p - (digit == 2)) % modulus
            new_digit = prefix // old
            if new_digit in (digit, other) and (old != 1 or new_digit == other):
                new.append(k)
        roots = new
        if not roots:
            break
    return roots


def cut_rows(digit, other, deficit):
    """Cut after n-deficit digits, allowing the homogeneous run to continue."""
    scale = 8 if digit == 1 else 2
    tails = []
    for j in range(scale + 1):
        value = Fraction(j, scale)
        if value in (0, 1):
            if 2 * value in (digit, other):
                tails.append(j)
            continue
        seen = set()
        while value not in seen:
            seen.add(value)
            lead, rem = divmod(3 * value.numerator, value.denominator)
            if lead not in (digit, other):
                break
            value = Fraction(rem, value.denominator)
        else:
            tails.append(j)
    two_digit_words = [3 * x + y for x, y in product((digit, other), repeat=2)]
    grid = [j for j in range(scale + 1)
            if any(scale * w <= 9 * j <= scale * (w + 1) for w in two_digit_words)]
    check(grid == tails, ("two successor digits suffice", scale, digit, other))
    words = [0]
    for _ in range(deficit):
        words = [3 * w + symbol for w in words for symbol in (digit, other)]
    signed_products = {scale * w + j - scale * digit * power(3, deficit) // 2
                       for w in words for j in tails}
    for signed in sorted(signed_products):
        if signed % 3 == 0:
            continue
        if digit == 1 and signed % 8 == 3:
            coefficient = 4
        elif digit != 1 and signed % 8 == 0:
            coefficient = 1
        elif digit != 1 and signed % 4 == 1:
            coefficient = 2
        else:
            continue
        for row in rows(signed, coefficient, 3):
            yield signed, coefficient, row


def direct_prefix_roots(coefficient, row, digit, other, depth):
    """Independent scan of both Padé columns; no root lifting or reversed sum."""
    m = power(3, depth)
    ds, finish = states(m, 2 * m)
    check(finish == ds[0], "denominator period")
    a, b, parity = row
    e = prev_e = 1
    roots = []
    for k, (d, prev) in enumerate(ds):
        if k % 2 == parity and (a * d + b * prev) % m == 0:
            p = a * e + b * prev_e
            if coefficient != 1:
                p *= (m + 1) // 2
            prefix = ((p - 1) * ((m + 1) // 2) if digit == 1 else p - (digit == 2)) % m
            if prefix % 3 == other:
                for _ in range(depth):
                    prefix, last = divmod(prefix, 3)
                    if last not in (digit, other):
                        break
                else:
                    roots.append(k)
        e, prev_e = ((4 * k + 2) * e + prev_e) % m, e
    check((e, prev_e) == (1, 1), "numerator period")
    return roots


def check_two_sided():
    expected = {2: (6, 4, 0, 12, 4, 8), 12: (19350, 18312, 0, 21512, 18312, 19052)}
    exceptional = {(0, 1, 1, 2, (1, -1, 0)): 1, (0, 1, 1, 2, (1, 1, 1)): 0,
                   (2, 1, -7, 2, (1, -7, 1)): 2}
    report = []
    for deficit, depth in ((2, 9), (12, 36)):
        counts = []
        survivors = {}
        modulus = power(3, depth)
        for digit, other in product(range(3), repeat=2):
            if digit == other:
                continue
            roster = list(cut_rows(digit, other, deficit))
            counts.append(len(roster))
            for signed, coefficient, row in roster:
                roots = left_roots(coefficient, row, digit, other, depth)
                if deficit == 2:
                    direct = direct_prefix_roots(coefficient, row, digit, other, depth)
                    check(sorted(roots) == direct, ("independent prefix", row, digit, other))
                if roots:
                    check(len(roots) == 1, "unique remaining initial class")
                    survivors[digit, other, signed, coefficient, row] = roots[0] % modulus
        check(tuple(counts) == expected[deficit] and survivors == exceptional, (deficit, survivors))
        report.append(f"cut {deficit}, depth {depth}: {sum(counts)} rows; 3 integral-root leaves")
    for key, r in exceptional.items():
        a, b, _ = key[-1]
        ds = (1, 1, 7)
        check(a * ds[r] + b * ((-1,) + ds)[r] == 0, "exact integral root")
    return report


def check_signed_floors():
    odd_primes = [p for p in range(3, 1200) if prime(p)]
    dyadic_counts = []
    for signed in (-305, 311, -313, 319, -321, 327, 335, 343):
        remaining = {}
        roster = list(rows(signed, 1, 2))
        dyadic_counts.append(len(roster))
        for row in roster:
            alive, _ = fixed_cover(2, 1, row, 110880, odd_primes)
            if alive:
                remaining[row] = tuple(alive)
        wanted = {(3, 107, 0): (7,)} if signed == -321 else {}
        check(remaining == wanted, (signed, remaining))
    check(dyadic_counts == [4, 2, 2, 6, 6, 4, 4, 2], "dyadic signed coverage")
    ternary_primes = [p for p in range(5, 2000) if prime(p)]
    for signed, c in ((29, 2), (37, 2), (61, 2), (73, 2), (83, 4), (-29, 4)):
        roster = list(rows(signed, c, 3))
        check(len(roster) == 4, "four signed prime-product rows")
        for row in roster:
            live, _ = fixed_cover(3, c, row, 24480, ternary_primes)
            wanted = [2, 12242] if signed == -29 and row == (1, 29, 0) else []
            check(list(live) == wanted, (signed, row, live))
    for m in (3, 32, 137):
        entries, end = states(m, 2 * m)
        check(end == entries[0], ("complete moving projection", m))
        target = 0 if m == 3 else 36
        roots = {k for k in range(0, 2 * m, 2) if (entries[k][0] + 29 * entries[k][1] - target) % m == 0}
        if m == 3:
            check({k % 3 for k in roots} == {1, 2}, "anchor denominator prime to 3")
        elif m == 32:
            check({k % 8 for k in roots} == {0, 2}, "negative supplementary character")
        else:
            check({k % 137 for k in roots} == {2} and pow(136, 68, 137) == 1, "anchor 3 square")
    for n in (2, 12242, 24482):
        check(all(4 * pow(3, n, m) % m == 36 % m for m in (32, 137)), "ternary branch target")
    check(all(pow(3, 24480, m) == 1 for m in (32, 137)), "exponent periodicity")
    check(7 + 29 == 36 and 71 + 29 * 7 == 274 and 3 * 7 + 107 == 128, "small seeds")
    check(71 + 13 * 7 == 162 and 7 * 1001 - 41 * 71 == 4096, "Wave I seeds")
    return ["ternary endpoints +29,+37,+61,+73 and middle +83,-29 excluded; middle floor 35/2",
            "dyadic -305,+311,-313,+319,+327,+335,+343 excluded; -321 retains (3,107), N=7 mod 110880"]


def dist_int(x):
    return min(x % 1, (-x) % 1)


def check_geometry():
    for digit, other in product(range(3), repeat=2):
        if digit == other:
            continue
        lo = Fraction(2 * (3 * digit + other), 9)
        hi = lo + Fraction(2, 9)
        check(lo // 1 == hi // 1, "no integer in doubled transition cylinder")
        minimum = min(dist_int(lo), dist_int(hi))
        check(minimum >= Fraction(1 if digit == 1 else 2, 9), "lag-one transition")
    for length in range(1, 9):
        for sign in (-1, 1):
            x = Fraction(7, 8) + Fraction(sign, 16 * power(3, length))
            for j in range(length):
                check((3 * x) // 1 == (2 if j % 2 == 0 else 1), "alternating shadow")
                check(dist_int(2 * x) >= Fraction(1, 8), "shadow displacement")
                x = (3 * x) % 1
    for digit, s in product(range(3), (1, 2, 4, 5, 7, 8)):
        q0 = 2 if digit == 1 else 1
        if s % q0:
            check(dist_int(Fraction(s * digit, 2)) == Fraction(1, 2), "odd middle cofactor")
            continue
        for n in range(3, 7):
            q = q0 * power(3, n)
            p = 5 * q0 + (0, 1, 1)[digit]
            x = Fraction(p, q) + Fraction(1, 11 * q * q)
            t = s // q0
            check(t*q * (t*q*x - t*p) == t*t * q*(q*x - p), "cofactor scaling")
    for base, den, shifts in ((3, 5, (0, 1, 2)), (4, 9, (0, 1))):
        for n, j in product(range(7), shifts):
            q = den * power(base, n)
            x = Fraction(17, 29)
            check(q * (x + Fraction(j, den)) - j * power(base, n) == q * x, "translated numerator")
    return "lag-one cylinders, alternating shadows, six cofactors and both translate identities checked"


def runs(word):
    start = 0
    for end in range(1, len(word) + 1):
        if end == len(word) or word[end] != word[start]:
            yield start, end - start
            start = end


def check_controls():
    for u, v in product(range(3), repeat=2):
        if u == v:
            continue
        short = []
        for i in range(1, 513):
            short.extend((v, u) if i & (i - 1) == 0 else (u, v))
        check(max(h for _, h in runs(short)) <= 2, "short aperiodic control")
        sparse = []
        long_runs = []
        for j in range(5, 10):
            n = power(3, j)
            gap = n - len(sparse)
            check(gap > 0 and gap % 2, "alternating gap endpoints")
            sparse.extend(v if i % 2 == 0 else u for i in range(gap))
            h = n - 2 * j
            sparse.extend([u] * h)
            long_runs.append((n, h))
            check(power(3, n - h) == n * n and (j < 7 or h < n - 12), "growing sparse deficit")
        sparse.append(v)
        check([(n, h) for n, h in runs(sparse) if h > 1] == long_runs, "exact sparse starts")
    return "both aperiodic controls checked in all six symbol orders"


def main():
    audit()
    lines = check_two_sided() + check_signed_floors() + [check_geometry(), check_controls()]
    sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
