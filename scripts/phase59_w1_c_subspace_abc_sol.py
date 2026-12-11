"""Exact finite checks for the Phase 59 C0, C1 and C2 paper deductions."""

import ast
from fractions import Fraction
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path


def check(condition, context):
    if not condition:
        raise RuntimeError(context)


def audit_source():
    forbidden_names = {"float", "complex"}
    for node in ast.walk(ast.parse(Path(__file__).read_bytes())):
        check(not isinstance(node, (ast.Assert, ast.Div)), type(node).__name__)
        if isinstance(node, ast.Constant):
            check(type(node.value).__name__ not in forbidden_names, node.lineno)
        if isinstance(node, ast.Name):
            check(node.id not in forbidden_names, node.lineno)
        if isinstance(node, ast.Attribute):
            check(node.attr not in forbidden_names, node.lineno)
        if isinstance(node, ast.alias):
            check(node.name not in forbidden_names, node.name)
            check(node.asname not in forbidden_names, node.asname)
    print("AST audit passed")


def factorization(n):
    check(n > 0, ("factorization domain", n))
    factors = {}
    prime = 2
    while prime * prime <= n:
        while n % prime == 0:
            factors[prime] = factors.get(prime, 0) + 1
            n //= prime
        prime = 3 if prime == 2 else prime + 2
    if n > 1:
        factors[n] = 1
    return factors


def valuation(n, prime):
    check(n != 0, ("valuation domain", n, prime))
    exponent = 0
    while n % prime == 0:
        n //= prime
        exponent += 1
    return exponent


def supported_part(n, primes):
    return prod(prime ** valuation(n, prime) for prime in primes)


def radical(n):
    return prod(factorization(n))


def norm_checks(q, p, norm, support, base, tag):
    g = gcd(p, q)
    check(supported_part(g, base) == g and gcd(p // g, q // g) == 1, tag)
    check(norm % (g * g) == 0, tag)
    for primes, n in product((base, support - base, support | base, set()), (p, norm)):
        part = supported_part(n, primes)
        check(n % part == 0 and gcd(n // part, prod(primes)) == 1, (tag, n, primes))

    # Rational factors of the local products. The same archimedean
    # multiplier occurs on both sides, with a denominator g squared.
    for use_norm_forms in (False, True):
        first = p // g
        second = q // g
        reduced_norm = norm // (g * g)
        extra = support - base
        original_extra_part = supported_part(norm if use_norm_forms else p, extra)
        reduced_extra_part = supported_part(reduced_norm if use_norm_forms else first, extra)
        original = Fraction(q, supported_part(p, base) * q * original_extra_part)
        reduced = Fraction(second, g * supported_part(first, base) * second * reduced_extra_part)
        check(original == reduced and original_extra_part == reduced_extra_part, (tag, use_norm_forms))
        for prime in base:
            original_local = Fraction(1, prime ** valuation(p * q, prime))
            reduced_local = Fraction(1, prime ** valuation(first * second, prime))
            check(original_local == Fraction(reduced_local, prime ** (2 * valuation(g, prime))), tag)

    eligible = 0
    for prime in base:
        p_order = valuation(p, prime)
        q_order = valuation(q, prime)
        if p_order < q_order:
            check(valuation(norm, prime) == 2 * p_order, (tag, prime))
            eligible += 1
    return eligible


def conditional_checks(b, d, q, p, norm):
    g = gcd(p, q)
    a, v = p // g, q // g
    term_x, term_y, term_e = a * a, d * v * v, abs(norm) // (g * g)
    h = gcd(term_x, term_y, term_e)
    check(h == gcd(a * a, d) and d % h == 0, (b, d, q, p, h))
    if norm > 0:
        A, B, C = term_x // h, term_e // h, term_y // h
    else:
        A, B, C = term_y // h, term_e // h, term_x // h
    check(0 < A and 0 < B and A + B == C, (A, B, C))
    check(gcd(A, B) == gcd(A, C) == gcd(B, C) == 1, (A, B, C))
    check(v * v <= C, (v, C))

    R = radical(A) * radical(B) * radical(C)
    rad_p, rad_norm = radical(p), radical(abs(norm))
    rad_db = radical(d * b)
    check(R <= rad_db * a * term_e, (R, rad_db, a, term_e))
    check(R <= rad_db * rad_p * rad_norm, (R, rad_db, rad_p, rad_norm))
    size_constant = Fraction(p * abs(norm), q * q)
    for r, s in ((1, 4), (1, 2), (1, 1)):
        abc_exponent = s + r
        gcd_exponent = s + 3 * r
        # This is the exact K**s for the single triple's abc inequality.
        abc_constant = Fraction(C ** s, R ** abc_exponent)
        local_constant = abc_constant * rad_db ** abc_exponent
        gcd_constant = local_constant * size_constant ** abc_exponent
        check(g ** gcd_exponent <= gcd_constant * q ** (2 * r), (b, d, q, p, r, s))
        radical_product = rad_p * rad_norm
        check(q ** (2 * s) <= local_constant * g ** (2 * s) * radical_product ** abc_exponent,
              (b, d, q, p, r, s))
        check(q ** (2 * s * abc_exponent) <= local_constant ** gcd_exponent
              * gcd_constant ** (2 * s) * radical_product ** (abc_exponent * gcd_exponent),
              (b, d, q, p, r, s))
    return h, rad_p, rad_norm


def eighths(n, q):
    return max(k for k in range(9) if q ** k <= n ** 8)


def quadratic_checks():
    cases = shifted = phi_cases = small_numerators = valuation_checks = 0
    seen_h = set()
    min_p_eighths = min_norm_eighths = min_z_eighths = min_phi_norm_eighths = 8
    support = {2, 3, 5, 7, 11, 13}
    for b in (2, 3, 5, 6, 10, 12):
        base = set(factorization(b))
        for m in range(7):
            q = b ** m
            p = (isqrt(5 * q * q) + q) // 2
            z = 2 * p - q
            phi_norm = q * q + p * q - p * p
            delta = 5 * q * q - z * z
            check(0 < z and z * z < 5 * q * q < (z + 2) ** 2, ("phi bracket", b, m))
            check(0 < phi_norm < q + 2 * p + 1 and delta == 4 * phi_norm, ("phi norm", b, m))
            valuation_checks += norm_checks(q, p, phi_norm, support, base, (b, m, "phi"))
            valuation_checks += norm_checks(q, z, delta, support, base, (b, m, "twice phi minus 1"))
            h, rz, rdelta = conditional_checks(b, 5, q, z, delta)
            seen_h.add(h)
            rphi_norm = radical(phi_norm)
            check(rdelta in (rphi_norm, 2 * rphi_norm), (b, m, rdelta, rphi_norm))
            if m:
                min_z_eighths = min(min_z_eighths, eighths(rz, q))
                min_phi_norm_eighths = min(min_phi_norm_eighths, eighths(rphi_norm, q))
            phi_cases += 1

            for d in (2, 3, 5, 8, 12, 18, 27):
                floor = isqrt(d * q * q)
                check(floor * floor < d * q * q < (floor + 1) ** 2, (b, m, d))
                for j in (-2, -1, 0, 1, 2):
                    n = floor + j
                    if n <= 0:
                        small_numerators += 1
                        continue
                    norm = d * q * q - n * n
                    tag = (b, m, d, j)
                    check((norm > 0 if j <= 0 else norm < 0), tag)
                    check(abs(norm) <= (abs(j) + 1) * (2 * (isqrt(d) + 1) + abs(j)) * q, tag)
                    valuation_checks += norm_checks(q, n, norm, support, base, tag)
                    h, rn, rd = conditional_checks(b, d, q, n, norm)
                    seen_h.add(h)
                    if j == 0:
                        cases += 1
                        if m:
                            min_p_eighths = min(min_p_eighths, eighths(rn, q))
                            min_norm_eighths = min(min_norm_eighths, eighths(rd, q))
                    else:
                        shifted += 1
    check({1, 2, 3, 4, 5, 8, 9} <= seen_h, seen_h)
    print(f"C0/C1 cases: sqrt={cases} shifted={shifted} phi={phi_cases} skipped_nonpositive={small_numerators}")
    print(f"C0 strict-order valuation checks: {valuation_checks}")
    print(f"C1 observed normalization factors: {','.join(map(str, sorted(seen_h)))}")
    print("C1 finite lower grid (eighths, capped at 8) for P,D,Z,F: "
          f"{min_p_eighths},{min_norm_eighths},{min_z_eighths},{min_phi_norm_eighths}")


def linked_checks():
    parity_checks = square_divisor_checks = zero_words = two_words = 0
    for d in (2, 5, 8):
        for m in range(17):
            q = 3 ** m
            p = isqrt(d * q * q)
            norm = d * q * q - p * p
            two_order = {2: (1 if p % 2 == 0 else 0), 5: (0 if p % 2 == 0 else 2),
                         8: (0 if p % 2 else 2 if p % 4 else 3)}[d]
            check(valuation(norm, 2) == two_order, (d, m, "parity"))
            parity_checks += 1
            factors = factorization(norm)
            largest_square_root = prod(prime ** (exponent // 2) for prime, exponent in factors.items())
            rad = prod(factors)
            check(norm % largest_square_root ** 2 == 0, (d, m, "square root"))
            check(largest_square_root * rad <= norm <= largest_square_root ** 2 * rad, (d, m, "radical loss"))
            for k in (1, 2, 4):
                B = 3 ** k
                later_p = isqrt(d * (B * q) ** 2)
                later_norm = d * (B * q) ** 2 - later_p * later_p
                word = later_p - B * p
                check(0 <= word < B and B * B * norm - later_norm == word * (2 * B * p + word), (d, m, k))
                if word == 0:
                    check(valuation(later_p, 3) == k + valuation(p, 3), (d, m, k))
                    check(valuation(later_norm, 3) == 2 * k + valuation(norm, 3), (d, m, k))
                    zero_words += 1
                if word == B - 1:
                    check(valuation(later_p + 1, 3) == k + valuation(p + 1, 3), (d, m, k))
                    check(valuation(later_p, 3) == valuation(later_norm, 3) == 0, (d, m, k))
                    two_words += 1
                common = gcd(norm, later_norm)
                common_square_root = prod(prime ** (e // 2) for prime, e in factorization(common).items())
                check(word * (2 * B * p + word) % common_square_root ** 2 == 0, (d, m, k))
                square_divisor_checks += 1
    check(zero_words > 0 and two_words > 0, (zero_words, two_words))
    print(f"C2 exact parity checks: {parity_checks}; linked square-divisor checks: {square_divisor_checks}")
    print(f"C2 linked constant-word cases: zero={zero_words}, two={two_words}")


def squarefree_flags(limit):
    flags = bytearray(b"\x01") * limit
    flags[0] = 0
    for k in range(2, isqrt(limit - 1) + 1):
        square = k * k
        for n in range(square, limit, square):
            flags[n] = 0
    return flags


def congruence_checks():
    small_band = Fraction(1, 20000)
    large_band_start = Fraction(4, 81)
    low = Fraction(1, 1000)
    half = Fraction(1, 2)
    length = half - low + large_band_start - small_band
    prime_square_bound = sum(Fraction(1, p * p) for p in (2, 5, 7, 11, 13, 17, 19, 23)) + Fraction(1, 48)
    check(length > (1 + length) * prime_square_bound, "positive squarefree counting margin")
    tested_words = total_survivors = 0
    minimum = example = None
    for m in range(6, 11):
        q = 3 ** m
        squarefree = squarefree_flags(3 * q)
        for horizon in range(1, m // 2 + 1):
            modulus = 3 ** horizon
            for prefix in product((0, 2), repeat=horizon - 1):
                word = sum(digit * 3 ** (horizon - 1 - i) for i, digit in enumerate((*prefix, 2)))
                images = set()
                survivors = 0
                control = None
                for p in range(2 * q + word, 3 * q, modulus):
                    norm = (-p * p) % q
                    check(norm % modulus == (-word * word) % modulus, (m, horizon, word, p))
                    images.add(norm)
                    value = Fraction(norm, q)
                    if not (low < value < half or 1 - large_band_start < value < 1 - small_band):
                        continue
                    if not (squarefree[p] and squarefree[norm]):
                        continue
                    check((5 * q * q - p * p - norm) % q == 0 and 0 < norm < 2 * p + 1, (p, norm))
                    residue = Fraction((p * p) % q, q)
                    check(residue == 1 - value and (small_band < residue < large_band_start or half < residue < 1),
                          (p, norm))
                    if not survivors:
                        check(radical(p) == p and radical(norm) == norm, (p, norm))
                    if control is None and norm != 5 * q * q - p * p:
                        control = p, norm
                    survivors += 1
                check(len(images) == q // modulus, (m, horizon, word, "bijection"))
                check(control is not None, (m, horizon, word, "non-genuine survivor"))
                if example is None:
                    example = q, horizon, word, *control
                tested_words += 1
                total_survivors += survivors
                minimum = survivors if minimum is None else min(minimum, survivors)
    print(f"C2 congruence certificate: {tested_words} suffix cases; {total_survivors} survivors; minimum {minimum}")
    print(f"C2 first control (q,H,w,P,N): {example}")


if __name__ == "__main__":
    audit_source()
    quadratic_checks()
    linked_checks()
    congruence_checks()
