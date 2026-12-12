"""Exact replay of the two-prime overlap and recurrence countermodels."""

import ast
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import sys


PRIME_LIMIT = 257


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def audit_source():
    tree = ast.parse(Path(__file__).read_bytes())
    forbidden = {"float", "complex", "__debug__"}
    for node in ast.walk(tree):
        require(not isinstance(node, (ast.Assert, ast.Div)), "inexact or removable AST node")
        if isinstance(node, ast.Constant):
            require(type(node.value).__name__ not in forbidden, "inexact literal")
        if isinstance(node, ast.Name):
            require(node.id not in forbidden, "inexact or optimization-dependent name")
        if isinstance(node, ast.Attribute):
            require(node.attr not in forbidden, "inexact attribute")


def prime_numbers(limit):
    return [n for n in range(2, limit + 1) if all(n % d for d in range(2, isqrt(n) + 1))]


def fractional(value):
    return value % 1


def residue(value, prime):
    return value.numerator * pow(value.denominator, -1, prime) % prime


def tail_window(k):
    lower = Fraction(1, k + 2)
    upper = Fraction(1, k + 1) - Fraction(1, (k + 2) * (k + 3))
    return lower, upper


def build_heads(last_order):
    depth = 3 * PRIME_LIMIT + 64
    heads = [Fraction(0)]
    denoms = [1]
    for k in range(1, depth + 1):
        heads.append(2 * heads[-1] + Fraction(1, k))
        denoms.append(lcm(denoms[-1], k))

    tails = []
    for k in range(last_order + 1):
        direct = sum(Fraction(1 << (k - j), j) for j in range(1, k + 1))
        require(direct == heads[k], ("Taylor recurrence", k))
        scale = 1 << (depth - k)
        lo = heads[depth] * Fraction(1, scale) - heads[k]
        hi = lo + Fraction(1, scale * (depth + 1))
        win_lo, win_hi = tail_window(k)
        margin = Fraction(3, 2 * (k + 3) ** 4)
        require(win_lo < lo < hi < win_hi - margin, ("true Taylor tail", k))
        tails.append((lo, hi))
    return heads, denoms, tails


def order_of_four(prime):
    return next(d for d in range(1, prime) if pow(4, d, prime) == 1)


def check_overlap(p, q, indices, orders, heads, denoms, tails):
    common_tags = Counter()
    residue_classes = {}
    joint_order = lcm(orders[p], orders[q])
    for n in indices:
        k = 2 * n
        a = Fraction(pow(2, k - p, p), p)
        b = Fraction(pow(2, k - q, q), q)
        head = heads[k]
        double = head - a - b
        require((double * (denoms[k] // (p * q))).denominator == 1, ("double cofactor", p, q, n))
        require(head - a == double + b and head - b == double + a, ("cofactor identity", p, q, n))
        for tag, prime in ((a, p), (b, q)):
            require(residue(prime * head, prime) == residue(prime * tag, prime), ("pole", prime, n))
        lo, hi = tails[k]
        require(0 < lo < hi < Fraction(1, q + 2), ("common tail transfer", p, q, n))
        tags = (a, b)
        common_tags[tags] += 1
        require(residue_classes.setdefault(tags, n % joint_order) == n % joint_order,
                ("tag collision", p, q, n))

    length = len(indices)
    require(len(set(residue_classes.values())) == min(length, joint_order) == len(common_tags),
            ("tag classes", p, q))
    quotient, remainder = divmod(length, joint_order)
    collisions = sum(count * count for count in common_tags.values())
    expected = remainder * (quotient + 1) ** 2 + (joint_order - remainder) * quotient ** 2
    require(collisions == expected, ("ordered collisions", p, q))
    return quotient == 0 or (quotient == 1 and remainder == 0)


def check_proxy(y, s, end, band, spacing, heads, denoms, tails):
    lo, hi = tails[s]
    center = (1 << s) * y - heads[s]
    inverse_spacing = Fraction(spacing.denominator, spacing.numerator)
    index = (inverse_spacing * (center - hi)) // 1
    require(index == (inverse_spacing * (center - lo)) // 1, ("initial lattice floor", y, s, end))
    offset = index * spacing
    proxy = heads[s] + offset
    lift_checks = 0
    for k in range(s, end + 1):
        require(proxy - heads[k] == (1 << (k - s)) * offset, ("offset recurrence", y, k))
        numerator = proxy * denoms[k]
        require(numerator.denominator == 1, ("numerator lattice", y, k))
        error = (1 << k) * y - proxy
        win_lo, win_hi = tail_window(k)
        require(win_lo < error < win_hi, ("proxy tail windows", y, k))

        if k % 2 == 0:
            phase = fractional((1 << k) * y)
            require(phase in (Fraction(2, 5), Fraction(3, 5), Fraction(2, 3)), ("proxy orbit", y, k))
            require(Fraction(1, 4) < fractional(proxy) == phase - error < Fraction(2, 3),
                    ("avoiding head", y, k))

        for r in band:
            if r <= k < 2 * r:
                full_pole = Fraction(1 << (k - r), r)
                regular = (1 << k) * (((1 << (r - 1)) - 1) // r) + (1 << (r - 1)) * heads[k - r]
                require(residue(proxy - full_pole, r) == residue(regular, r), ("regular digit", y, k, r))
                require((numerator - denoms[k] * heads[k]) % (r * r) == 0, ("lifted numerator", y, k, r))
                lift_checks += 1
        proxy = 2 * proxy + Fraction(1, k + 1)
    return lift_checks


def check_all_fresh(s, end, primes, heads, denoms):
    multiplier = 1
    fresh_union = set()
    for k in range(s, end + 1, 2):
        factor = (1 << (k - s)) * (denoms[k] // denoms[s])
        for prime in primes:
            if k < 2 * prime <= 2 * k:
                square = prime * prime
                multiplier = lcm(multiplier, square // gcd(square, factor))
                fresh_union.add(prime)
    expected = [r for r in primes if s < 2 * r and r <= end]
    require(fresh_union == set(expected), ("all-fresh union", s, end))
    require(multiplier == prod(r * r if r <= s else r for r in expected), ("all-fresh lattice", s, end))
    rigid = multiplier > denoms[s] * ((1 << s) + 1)
    if rigid:
        require(heads[s] > Fraction(2, 3) * (1 << s), ("all-fresh avoiding heads excluded", s, end))
    return rigid


def main():
    audit_source()
    all_primes = prime_numbers(2 * PRIME_LIMIT - 2)
    primes = [p for p in all_primes if 5 <= p <= PRIME_LIMIT]
    heads, denoms, tails = build_heads(2 * PRIME_LIMIT - 2)
    orders = {p: order_of_four(p) for p in primes}
    nonempty = singleton_classes = points = 0
    nearby = fitted = proxy_orders = lifts = rigid = 0
    for i, p in enumerate(primes):
        for q in primes[i + 1:]:
            p_block = range((p + 1) // 2, p)
            q_block = range((q + 1) // 2, q)
            indices = range((q + 1) // 2, p)
            require(list(indices) == sorted(set(p_block) & set(q_block)), ("overlap indices", p, q))
            require(len(indices) == max(0, (2 * p - q - 1) // 2), ("overlap length", p, q))
            if indices:
                nonempty += 1
                points += len(indices)
                singleton_classes += check_overlap(p, q, indices, orders, heads, denoms, tails)
            if 10 * q > 11 * p:
                continue
            nearby += 1
            require(20 * len(indices) >= 9 * p - 10, ("linear overlap length", p, q))
            rigid += check_all_fresh(q + 1, 2 * p - 2, all_primes, heads, denoms)

            s, end = p - 1, 2 * q - 2
            band = [r for r in primes if p <= r <= q]
            multiplier = prod(band)
            if 2 * (1 << (end - s)) * multiplier * (end + 3) ** 4 > 3 * denoms[s]:
                continue
            fitted += 1
            for y in (Fraction(2, 3), Fraction(2, 5)):
                lifts += check_proxy(y, s, end, band, Fraction(multiplier, denoms[s]), heads, denoms, tails)
                proxy_orders += end - s + 1

    require(nonempty and singleton_classes and nonempty > singleton_classes, "joint collision branches")
    require(fitted and lifts and rigid and nearby > fitted, "window coverage branches")
    lines = [
        "AST audit passed: exact arithmetic, no true division or optimization-dependent checks",
        f"Taylor heads and strict tail enclosures: {len(tails)} orders (0 through {len(tails) - 1})",
        f"All prime pairs 5 <= p < q <= {PRIME_LIMIT}: {len(primes) * (len(primes) - 1) // 2}",
        f"Nonempty overlaps: {nonempty}; common indices counted per pair: {points}",
        f"Overlaps with singleton joint tag classes: {singleton_classes}",
        f"Pairs with 10*q <= 11*p: {nearby}; full-band sufficient window bound: {fitted}",
        f"Two avoiding proxies: {proxy_orders} head orders; {lifts} lifted numerator checks",
        f"All-fresh overlap lattices checked: {nearby}; spacing greater than 2**s + 1: {rigid}",
    ]
    sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
