#!/usr/bin/env python3
"""Exact finite replay of Phase 44 Campaign II, Track B."""

import ast
from fractions import Fraction
from itertools import combinations, product
from math import factorial, gcd, lcm
from pathlib import Path


PACKET = (15, 20, 21, 28, 30, 35, 42)
SMALL_PACKET = (15, 24, 40)
CHECKS = 0


def check(condition, witness):
    global CHECKS
    if not condition:
        raise AssertionError(witness)
    CHECKS += 1


def strip_prime(n, p):
    depth = 0
    while n % p == 0:
        n //= p
        depth += 1
    return n, depth


def smooth(n, primes):
    for p in primes:
        n, _ = strip_prime(n, p)
    return n == 1


def shell(n):
    power = 1
    while 3 * power <= n:
        power *= 3
    return 20 * n < 21 * power


def template(exponents):
    return [strip_prime(e, 3) for e in exponents]


PACKET_SEEDS = frozenset(m for m, _ in template(PACKET))


def packet_owner(seed):
    scale = seed
    for p in (2, 5, 7):
        scale, _ = strip_prime(scale, p)
    return gcd(scale, 210) == 1 and shell(scale) and seed // scale in PACKET_SEEDS


def binary_owners(m):
    pure, depth = strip_prime(m, 2)
    predicates = (m == 1, depth == 3 and smooth(pure, (5,)), packet_owner(m))
    return (*predicates, not any(predicates))


def ternary_owners(m):
    is_smooth = m > 1 and smooth(m, (7, 11))
    return (m == 1, is_smooth,
            m > 1 and not is_smooth and m % 4 == 1,
            m > 1 and not is_smooth and m % 4 == 3)


def source_owners(m):
    is_smooth = m > 1 and smooth(m, (2, 5))
    return (m == 1, is_smooth,
            m > 1 and not is_smooth and m % 3 == 1,
            m > 1 and not is_smooth and m % 3 == 2)


def ray_indices(cutoff, p, domain):
    for m in range(1, cutoff + 1):
        if m % p == 0:
            continue
        n, depth = m, 0
        while n <= cutoff:
            if domain(n):
                yield m, depth, n
            n *= p
            depth += 1


def check_partition(cutoff, p, domain, weight, owners):
    native = {n for n in range(1, cutoff + 1) if domain(n)}
    atoms = list(ray_indices(cutoff, p, domain))
    check(len(atoms) == len(native) and {n for _, _, n in atoms} == native,
          ("ray coverage", cutoff, p))
    grouped = {}
    for m, j, n in atoms:
        families = owners(m)
        check(n == m * p**j and strip_prime(n, p) == (m, j) and sum(families) == 1,
              ("unique owner", p, m, j, n))
        owner = families.index(True)
        grouped[owner] = grouped.get(owner, Fraction()) + weight(n)
    check(sum(grouped.values()) == sum(map(weight, native)), ("exact sum", cutoff, p))
    return grouped


def check_rays():
    for cutoff in (1, 2, 5, 20, 42, 90, 240, 799):
        totals = check_partition(cutoff, 3, lambda n: True,
                                 lambda n: Fraction(1, n * 2**n), binary_owners)
        stoneham = sum(Fraction(1, 3**j * 2**(3**j))
                       for j in range(1, cutoff.bit_length() + 1) if 3**j <= cutoff)
        check(totals[0] == Fraction(1, 2) + stoneham, ("binary core", cutoff))
        smooth_direct = sum(Fraction(1, n * 2**n) for n in range(1, cutoff + 1)
                            if n % 8 == 0 and smooth(n // 8, (3, 5)))
        check(totals.get(1, 0) == smooth_direct, ("smooth core", cutoff))
        for p in (3, 5, 7, 11):
            owners = ternary_owners if p == 5 else lambda m: (m == 1, m > 1)
            totals = check_partition(cutoff, p, lambda n: n % 2 == 1,
                                     lambda n: Fraction(2, n * 3**n), owners)
            direct = sum(Fraction(2, p**j * 3**(p**j))
                         for j in range(1, cutoff.bit_length() + 1) if p**j <= cutoff)
            check(totals[0] == Fraction(2, 3) + direct, ("ternary core", cutoff, p))

    # The binary and ternary source intervals enclose a common real by proof.
    cutoff = 40
    lower2 = sum(Fraction(1, n * 2**n) for n in range(1, cutoff + 1))
    lower3 = sum(Fraction(2, n * 3**n) for n in range(1, cutoff + 1, 2))
    upper2 = lower2 + Fraction(1, (cutoff + 1) * 2**cutoff)
    upper3 = lower3 + Fraction(3, (cutoff + 1) * 3**(cutoff + 1))
    check(max(lower2, lower3) < min(upper2, upper3), "binary/ternary enclosures")


def frac(x):
    return x - x // 1


def phase(x, n):
    return frac(2**n * x)


def bit(x, n):
    return 2 * phase(x, n) - phase(x, n + 1)


def carry(u, remainders):
    z = sum(remainders)
    c = (u + z) // 1
    return z - c, c


def seam(t, delta):
    if t < delta:
        return -(delta - t) / (2 * delta)
    if t > 1 - delta:
        return (delta - (1 - t)) / (2 * delta)
    return Fraction()


def check_carries():
    grid = [Fraction(n, 16) for n in range(16)]
    for u, v, r in product(grid, repeat=3):
        e, c = carry(u, (v, r))
        w = frac(u + v + r)
        reflected, _ = carry(frac(-u), (frac(-v), frac(-r)))
        check(w == u + e and 0 <= c <= 2, ("floor", u, v, r))
        check(e + reflected == int(u == 0) - int(w == 0),
              ("reflected pair", u, v, r))
        reduced, _ = carry(u, (frac(v + r),))
        check(reduced == e, ("aggregate reduction", u, v, r))
    for t in (Fraction(), Fraction(1, 2**20), Fraction(1, 8), Fraction(1, 2),
              1 - Fraction(1, 8), 1 - Fraction(1, 2**20)):
        for delta in (Fraction(1, 8), Fraction(1, 4)):
            reflected = frac(-t)
            g = t - Fraction(1, 2) - seam(t, delta)
            g_reflected = reflected - Fraction(1, 2) - seam(reflected, delta)
            check(g == -g_reflected and abs(seam(t, delta)) <= Fraction(1, 2),
                  ("smoothed reflection", t, delta))
            check(seam(t, delta) + seam(reflected, delta) == -int(t == 0),
                  ("seam pair defect", t, delta))

    for first, second in ((Fraction(1, 7), Fraction(2, 7)),
                          (Fraction(1, 7), Fraction(1, 7))):
        exact_grid = [Fraction(i, 7) for i in range(7)]
        counts = [0, 0, 0]
        defects = []
        for n, u in product(range(3), exact_grid):
            e, c = carry(u, (phase(first, n), phase(second, n)))
            counts[c] += 1
            defects.append(e)
        check(sum(defects) == 0 and counts[1] + 2 * counts[2] == 14,
              ("uniform core carry", first, second))
        check(counts[2] == int(first == second), ("double carry count", counts))
        check(sum(bit(first, n) for n in range(3)) == 1
              and sum(bit(second, n) for n in range(3)) == 1, "period three biases")
        for t in exact_grid:
            check(sum(u >= 1 - t for u in exact_grid) == 7 * t,
                  ("threshold endpoints", t))

    core = sum(Fraction(1, 3**j * 2**(3**j)) for j in range(6))
    sparse = sum(Fraction(1, 2**(2**j)) for j in range(1, 9))
    for n in range(256):
        e, c = carry(phase(core, n), (phase(sparse, n), phase(1 - sparse, n)))
        check((e, c) == (0, 1), ("pointwise complement", n))
    masks = [sum(bit(core, n) / 2**(n + 1) for n in range(r, 243, 3))
             for r in range(3)]
    masked_core = sum(masks)
    remainders = (*(-m for m in masks), Fraction(1, 7), Fraction(4, 21))
    x = masked_core + sum(remainders)
    check(x == Fraction(1, 3), "strictly simply normal example")
    for n in range(242):
        for r, mask in enumerate(masks):
            check(bit(mask, n) == (bit(masked_core, n) if n % 3 == r else 0),
                  ("mask digit", n, r))
    check([bit(x, n) for n in range(6)] == [0, 1] * 3, "alternating output")
    check([bit(remainders[-1], n) for n in range(6)] == [0, 0, 1, 1, 0, 0],
          "period six bias")
    for a, components in ((core, (Fraction(1, 7), Fraction(2, 7))),
                          (core, (sparse, 1 - sparse)), (masked_core, remainders)):
        output = a + sum(components)
        deficits = [carry(phase(a, n), tuple(phase(v, n) for v in components))[0]
                    for n in range(81)]
        for end in (1, 2, 19, 50, 80):
            check(sum(bit(output, n) - bit(a, n) for n in range(end))
                  == sum(deficits[:end]) + deficits[0] - deficits[end],
                  ("finite telescope", end, len(components)))


def native_binary(n):
    return Fraction(1, n * 2**n)


def integral_at(x, p):
    return Fraction(x).denominator % p != 0


def residue(x, p):
    x = Fraction(x)
    return x.numerator * pow(x.denominator, -1, p) % p


def test_packet(exponents):
    normalized = template(exponents)
    check(len(set(m for m, _ in normalized)) == len(normalized), exponents)
    check(max(exponents) < 3 * min(exponents) and
          sum(Fraction((-1)**e, e) for e in exponents) == 0, exponents)
    for scale in (1, 11, 13, 19):
        for layer in range(4):
            terms = [native_binary(scale * e * 3**layer) for e in exponents]
            check(integral_at(sum(terms), 3), ("diagonal", scale, layer))
            last = scale * max(exponents) * 3**layer
            next_first = scale * min(exponents) * 3**(layer + 1)
            for n in (last, next_first - 1):
                prefix = sum(native_binary(scale * m * 3**j) for m, d in normalized
                             for j in range(layer + max(d, 1) + 3)
                             if scale * m * 3**j <= n)
                check(integral_at(prefix, 3), ("single packet prefix", n))


def check_packets():
    for exponents in (PACKET, SMALL_PACKET, (70, 85, 119, 170)):
        test_packet(exponents)
    for cutoff in (45, 135, 405, 1215, 3645, 10935, 32805, 98415):
        expected = [a * m for a in range(1, cutoff // 5 + 1)
                    if gcd(a, 210) == 1 and shell(a)
                    for m, _ in template(PACKET) if a * m <= cutoff]
        check(len(expected) == len(set(expected)), ("scaled packets disjoint", cutoff))
        reconstructed = {m for m in range(1, cutoff + 1)
                         if m % 3 and packet_owner(m)}
        check(set(expected) == reconstructed, ("packing owner", cutoff))
    # Compute completed prefixes after clearing the powers of two once.
    startup_and_first = sum(native_binary(e) for m, d in template(PACKET)
                            for e in (m * 3**j for j in range(d + 1)))
    for k in range(8):
        left = (441 * 3**k + 9) // 10
        right = 45 * 3**k - 1
        endpoints = sorted({left, right}) if left <= right else ()
        for n in endpoints:
            atoms = [i for i in range(1, n + 1)
                     if packet_owner(strip_prime(i, 3)[0])]
            # Clear the highest 3-power and reduce modulo that same power.
            j_max = max(strip_prime(i, 3)[1] for i in atoms)
            mod = 3**j_max
            numerator = sum(pow(2, -i, mod) * pow(strip_prime(i, 3)[0], -1, mod)
                            * 3**(j_max - strip_prime(i, 3)[1]) for i in atoms)
            check(numerator % mod == 0, ("shared 3-integral prefix", n))
            for q in range(max(11, 3**k), (21 * 3**k + 19) // 20):
                if any(q % t == 0 for t in range(2, q) if t * t <= q):
                    continue
                actual = sum(pow(2, -i, q) * pow(i // q, -1, q)
                             for i in atoms if i % q == 0)
                check(actual % q == residue(startup_and_first, q),
                      ("off-axis residue", n, q))

    for cutoff in (23, 121, 456):
        for n in range(1, cutoff + 1):
            m, _ = strip_prime(n, 3)
            odd, twos = strip_prime(m, 2)
            selected = odd > 1 and twos <= 1
            packet = (1 + twos) if selected else 0
            correction = -1 if selected and twos == 1 else 0
            positive_packet = Fraction(1 + twos, 2) if selected else 0
            positive_correction = Fraction(1, 2) if selected and twos == 0 else 0
            check(packet + correction + int(not selected) == 1, ("signed weight", n))
            check(positive_packet + positive_correction + int(not selected) == 1,
                  ("positive weight", n))
        for q in (5, 7, 11, 13, 17, 19, 109, 251):
            if q > cutoff:
                continue
            check(-Fraction(1, q) + Fraction(2, 2 * q) == 0, ("weighted reset", q))
            check(integral_at(native_binary(q) + 2 * native_binary(2 * q), 3),
                  ("weighted prefix", q))
    for k in range(2, 6):
        for n in ((21 * 3**k + 9) // 10, 3**(k + 1) - 1):
            prefix = Fraction()
            for i in range(1, n + 1):
                m, _ = strip_prime(i, 3)
                q, twos = strip_prime(m, 2)
                if q > 1 and shell(q) and twos <= 1:
                    prefix += (twos + 1) * native_binary(i)
            check(integral_at(prefix, 3), ("shared weighted prefix", n))
            check(integral_at(prefix / 2, 3), ("shared positive prefix", n))


def check_exclusions():
    for p, top, depth, order in ((3, 2, 0, 1), (3, 2, 1, 1), (3, 2, 2, 3),
                                  (3, 2, 2, 4), (5, 3, 1, 1)):
        pivot = p**depth
        bound = p**(depth + 1) - 1
        clearing = factorial(bound)**order
        lower = [a for a in range(1, bound + 1) if a % pivot][:11]
        for count in range(min(len(lower), 3) + 1):
            for sample in combinations(lower, count):
                for include in (False, True):
                    ks = (pivot, *sample, *((top * pivot,) if include else ()))
                    def negative(a):
                        return a % 2 == 1 if p == 3 else a % 4 == pivot % 4
                    h = sum(Fraction(-1 if negative(a) else 1, a**order) for a in ks)
                    integer = clearing * h
                    check(h != 0 and integer.denominator == 1
                          and abs(integer) <= bound * clearing, ("prime barrier", ks))
    for q in (5, 7, 11, 13, 263, 1009):
        check(residue(Fraction(-1), q) != 0 and residue(Fraction(-1, 2), q) != 0,
              ("zero-offset prime obstruction", q))
    for base in range(2, 18):
        for numerator, denominator in product(range(1, 5), repeat=2):
            for rate in (Fraction(3, 4), Fraction(3, 8)):
                check(rate**denominator != Fraction(1, base**numerator)
                      and strip_prime(rate.numerator, 3)[1] > 0
                      and rate.denominator % 3 != 0, ("radix exclusion", base, rate))


def check_other_sources():
    for p in (3, 5, 7):
        for modulus, lane, radix, weight in (
            (2, 1, Fraction(1, 4), 1),
            (2, 1, Fraction(-1, 3), Fraction(2, 3)),
            (2, 1, Fraction(1, 3), Fraction(2, 3)),
            (2, 1, Fraction(3, 4), Fraction(1, 2)),
            (8, 1, Fraction(1, 16), 4),
            (8, 4, Fraction(1, 16), -2),
            (8, 5, Fraction(1, 16), -1),
            (8, 6, Fraction(1, 16), -1),
        ):
            period = 1
            while pow(p, period, modulus) != 1:
                period += 1
            declared = [(n, weight * radix**((n - lane) // modulus) / n)
                        for n in range(lane, 401, modulus)]
            rebuilt = []
            for m, depth, n in ray_indices(400, p, lambda n: True):
                if n >= lane and m * pow(p, depth % period, modulus) % modulus == lane:
                    value = weight * radix**((n - lane) // modulus) / (m * p**depth)
                    if p == 3:
                        check(sum(source_owners(m)) == 1, ("lane sieve", lane, n))
                    rebuilt.append((n, value))
            check(sorted(rebuilt) == declared, ("tagged lane recovery", p, modulus, lane))
        for value in (Fraction(1, 2), Fraction(3, 8), Fraction(3, 4), Fraction(2, 7)):
            for order in (1, 2, 4):
                check_partition(86, p, lambda n: True,
                                lambda n: value**n / n**order,
                                source_owners if p == 3 else lambda m: (m == 1, m > 1))
    check(Fraction(10, 2**4) == 1 - Fraction(3, 8), "log ten contraction")
    for u, v, h, k in ((3, 1, 2, 1), (7, 5, 3, 3), (17, 29, 5, 5)):
        a, c = 1 - Fraction(u, 2**h), 1 - Fraction(v, 2**k)
        check(Fraction(2)**(h - k) * (1 - a) / (1 - c) == Fraction(u, v),
              ("rational log identity", u, v))
    for t in (Fraction(1, 2), Fraction(2, 3), Fraction(3, 5)):
        check((1 - t**4 - t**6 + t**10) / (1 - t**12)
              == (1 - t**2) / (1 - t**2 + t**4), ("character function", t))
    # Square the double-angle argument 2z/(1+z*z) at z=1/sqrt(3).
    check(4 * Fraction(1, 3) / (1 + Fraction(1, 3))**2 == Fraction(3, 4),
          "BC-26 change of source")
    for n in range(1, 101):
        for k in (0, 1, 3):
            pairs = [(d, n // d) for d in range(1, n + 1) if n % d == 0]
            packed = sum(d**k + e**k if d < e else d**k for d, e in pairs if d <= e)
            check(packed == sum(d**k for d, _ in pairs), ("Lambert divisors", n, k))
            for d, e in pairs:
                m, a = strip_prime(d, 3)
                m2, a2 = strip_prime(e, 3)
                check((m * m2) * 3**(a + a2) == n and
                      (m2 * 3**a2, m * 3**a) in pairs, ("pair source", n, d, e))


def main():
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    check(all(not isinstance(node.value, (float, complex))
              for node in ast.walk(tree) if isinstance(node, ast.Constant)),
          "inexact literal")
    check(all(not (isinstance(node.func, ast.Name) and node.func.id in ("float", "complex"))
              for node in ast.walk(tree) if isinstance(node, ast.Call)),
          "inexact constructor")
    for section in (check_rays, check_carries, check_packets,
                    check_exclusions, check_other_sources):
        before = CHECKS
        section()
        print(f"{section.__name__}: {CHECKS - before} exact checks")
    print(f"PASS: {CHECKS} checks using integers and rational arithmetic")


if __name__ == "__main__":
    main()
