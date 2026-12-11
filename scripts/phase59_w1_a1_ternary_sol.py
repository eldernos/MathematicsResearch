"""Replay exact ternary return identities, descent bounds, and adverse controls."""

import ast
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path


def check(condition, label):
    if not condition:
        raise ValueError(label)


def audit(source):
    forbidden = {"float", "complex"}
    for node in ast.walk(ast.parse(source)):
        identifiers = (
            getattr(node, "id", None), getattr(node, "attr", None),
            getattr(node, "arg", None), getattr(node, "name", None),
            getattr(node, "asname", None),
        )
        if (isinstance(node, (ast.Div, ast.Assert))
                or type(getattr(node, "value", None)).__name__ in forbidden
                or any(isinstance(name, str) and forbidden.intersection(name.split("."))
                       for name in identifiers)):
            raise ValueError("inexact or optimization-sensitive syntax")


def check_audit():
    audit(Path(__file__).read_bytes())
    specimens = ("1.0", "1j", "float(1)", "complex(1)", "value.float()",
                 "1 / 2", "assert True", "import math as float", "def f(complex): pass")
    for source in specimens:
        try:
            audit(source)
        except ValueError:
            continue
        raise ValueError(f"AST audit accepted {source}")
    return len(specimens)


def odd_part(value):
    return value // (value & -value)


def square_prefixes(d, limit):
    powers = [3**cut for cut in range(limit + 1)]
    prefixes = [isqrt(d * q * q) for q in powers]
    norms = [d * q * q - p * p for q, p in zip(powers, prefixes)]
    digits = [0] + [p - 3 * old for old, p in zip(prefixes, prefixes[1:])]
    last = 0
    for cut, (p, norm, digit) in enumerate(zip(prefixes, norms, digits)):
        check(0 < norm < 2 * p + 1 and 0 <= digit <= 2, "integer floor bracket")
        if digit:
            last = cut
            check(norm % 3 == 2, "primitive norm at a nonzero trit")
        factor = powers[cut - last]
        check(p == factor * prefixes[last] and norm == factor**2 * norms[last],
              "zero-run norm transport")
        check(norms[last] % 3 != 0, "exact three-adic order")
    return powers, prefixes, norms, digits


def check_arbitrary_words(powers, prefixes, norms, digits):
    triples = 0
    for cut in range(129):
        for j in range(1, 9):
            m = cut + j
            a = powers[j]
            w = 0
            for digit in digits[cut + 1:m + 1]:
                w = 3 * w + digit
            check(prefixes[m] == a * prefixes[cut] + w, "block prefix")
            check(norms[m] == a * a * norms[cut] - 2 * a * w * prefixes[cut] - w * w,
                  "block norm")
            for k in range(1, 9):
                n = m + k
                b = powers[k]
                v = prefixes[n] % b
                delta = norms[m] - a * a * norms[cut]
                epsilon = norms[n] - b * b * norms[m]
                check(w * epsilon - b * v * delta == -w * v * (b * w + v),
                      "general three-cut elimination")
                triples += 1
    return triples


def check_lower_prefix(d, s, upper, prefix, digits):
    check(prefix == (upper - 1) // 4, "lower-scale prefix decoding")
    if s >= 1 and (upper % 4 == 1 or (d == 5 and upper % 4 == 0)):
        check(digits[s] == 1, "lower-scale middle trit")
        return True
    if d == 2 and upper % 4 == 2:
        check(prefix % 2 == (upper % 8 == 6), "lower-scale parity test")
        if s >= 2 and upper % 9 == 5:
            check(digits[s - 1:s + 1] == [1, 0], "lower-scale 10 trigger")
            return True
    return False


def check_returns(d, powers, prefixes, norms, digits):
    ends = [i for i, digit in enumerate(digits) if digit]
    ceiling_locks = descents = returns = triples = triples_with_odd_gcd = 0
    for s, m, n, z in zip(ends, ends[1:], ends[2:], ends[3:]):
        if digits[n] != 2:
            continue
        h, j, ell = m - s, n - m, z - n
        a = powers[j]
        p = prefixes[m]
        old_norm, new_norm = norms[m], norms[n]
        kappa, rem = divmod(new_norm + 4, a)
        check(rem == 0 and kappa == a * old_norm - 4 * p and kappa > 0,
              "positive integral return quotient")
        check(kappa % 3 != 0 and old_norm % 3 == 2, "exact linked three-adic orders")
        # The least positive candidate comes from both moduli and the sign.
        residue_a = (-4 * p) % a
        kappa_mod_8 = (d - (a * p + 2)**2 + 4) * pow(a, -1, 8) % 8
        lift = (kappa_mod_8 - residue_a) * pow(a, -1, 8) % 8
        candidate = residue_a + a * lift
        if a * candidate <= 4:
            candidate += 8 * a
        check(kappa >= candidate and (kappa - candidate) % (8 * a) == 0,
              "dyadic and ternary sieve")
        check((new_norm * powers[ell])**2 < 36 * d * powers[n]**2,
              "strict next-gap floor budget")
        if digits[m] == 2:
            t = min(h, j)
            check((kappa + 8) % powers[t] == 0, "previous return tightens quotient")
            if t >= 3:
                check(ell <= m - t + 2, "three-gap bound")
        if j >= 3:
            large = powers[max(m - j, 0)]
            scale = powers[max(j - m, 0)]
            numerator = scale * old_norm
            denominator = 4 * large
            common = gcd(numerator, denominator)
            check(common == gcd(old_norm, 4), "reduced descent denominator")
            u, v = numerator // common, denominator // common
            norm = u * u - d * v * v
            check(norm > 0 and (2 * u)**2 < 9 * d * v * v,
                  "upper descent location")
            check(norm * common**2 * (a - 4) * powers[ell] < 60 * d * a * large**2,
                  "integer upper norm budget")
            additive = {5: {1: 5, 4: 2}, 2: {1: 4, 2: 3}}[d][common]
            check(ell <= 2 * max(m - j, 0) + additive, "two-gap descent bound")
            if j <= m and ell >= m - j + {5: 3, 2: 2}[d]:
                check(kappa < a and old_norm == isqrt(16 * d * large**2) + 1,
                      "upper floor lock")
                check_lower_prefix(d, m - j, old_norm, prefixes[m - j], digits)
                ceiling_locks += 1
            descents += 1
        if digits[z] == 2:
            b = powers[ell]
            common = odd_part(gcd(gcd(old_norm, new_norm), norms[z]))
            sharp = odd_part(gcd(gcd(a * p + 1, b + 1), d * powers[n]**2 - 1))
            check(common == sharp and gcd(gcd(b + 1, d**ell - 1), common) == common,
                  "exact odd three-norm gcd and fixed-field cap")
            triples += 1
            triples_with_odd_gcd += common > 1
        returns += 1
    return returns, descents, ceiling_locks, triples, triples_with_odd_gcd


def check_constant_bounds():
    for d, g, c in ((5, 1, 5), (5, 4, 2), (2, 1, 4), (2, 2, 3)):
        check(60 * d * 27 < 23 * g * g * 3**(c + 1), "uniform descent constant")
        lock_margin = {5: 3, 2: 2}[d]
        check(Fraction(36 * d, 3**(2 * lock_margin)) < (1 - Fraction(4, 27**2))**2,
              "upper floor lock constant")
    for t in range(6, 25):
        m, j, ell = 4 * t, 3 * t, 3 * t
        check(j < m and ell < m + j and ell <= m,
              "separate gap size bounds leave this regime")
        check(ell > 2 * (m - j) + 5, "upper norm gap bound excludes this regime")


def check_lock_decoding(d, powers, prefixes, digits):
    tested = triggered = 0
    allowed_mod_4 = {5: {0, 1}, 2: {1, 2}}[d]
    for s in range(1, 129):
        upper = isqrt(16 * d * powers[s]**2) + 1
        if upper % 3 == 2 and upper % 4 in allowed_mod_4:
            triggered += check_lower_prefix(d, s, upper, prefixes[s], digits)
            tested += 1
    check(0 < triggered <= tested, "nonempty upper-floor decoding control")
    return tested, triggered


def check_fixed_controls(states):
    cases = (
        (5, 297, "0220002202000", 0), (5, 328, "22222022222002", 1),
        (2, 669, "20022220200202220", 1),
    )
    for d, cut, word, parity in cases:
        _, prefixes, _, digits = states[d]
        check("".join(map(str, digits[cut + 1:cut + 1 + len(word)])) == word,
              "genuine dense control")
        check(all(p % 2 == parity for p in prefixes[cut:cut + len(word) + 1]),
              "control stays in one prefix parity")
    _, _, norms, digits = states[2]
    check(digits[90:96] == [2, 0, 2, 0, 0, 2]
          and odd_part(gcd(gcd(norms[90], norms[92]), norms[95])) == 7,
          "genuine odd common divisor")
    powers, prefixes, norms, digits = states[5]
    carries = []
    for cut in (1, 2, 3):
        q, p = powers[cut], prefixes[cut]
        tail = sum(digits[i] * digits[j] * powers[2 * cut - i - j]
                   for i in range(1, cut + 1) for j in range(1, cut + 1) if i + j > cut)
        carry, remainder = divmod(tail + norms[cut], q)
        check(remainder == 0 and p % 2 == 0, "exact original-cut odd carry")
        carries.append(carry)
    check(carries == [3, 1, 3] and digits[2:4] == [2, 0], "genuine short low cycle")
    for value, following, pairs in ((1, 3, 0), (3, 1, 2)):
        check(following == 3 * value - 4 * pairs, "abstract low cycle")
    return len(cases)


def check_varying_quadratics():
    sizes = (2, 4, 12, 32)
    for size in sizes:
        anchor, stop = 6 * size, 8 * size
        support = (*range(2, 2 * size + 1, 2), anchor)
        q = 3**anchor
        p = sum(2 * 3**(anchor - i) for i in support)
        head = sum(4 * 3**(anchor - i - j) for i in support for j in support if i + j <= anchor)
        tail = Fraction(p * p - q * head, q)
        check(tail == 1 - Fraction(1, 3**(2 * size)) + Fraction(4, q), "BA-267 square tail")
        linear = ((-1 - head) * pow(p, -1, q)) % q or q
        constant, rem = divmod(1 + linear * p + head, q)
        check(rem == 0 and linear > 0 and constant > 0, "BA-267 integral quadratic")
        carry = 1
        for cut in range(anchor, stop + 1):
            h = 3**cut
            prefix = p * 3**(cut - anchor)
            exact = (isqrt((linear * linear + 4 * constant) * h * h) - linear * h) // 2
            norm = constant * h * h - linear * prefix * h - prefix**2
            check(exact == prefix and 0 < norm < linear * h + 2 * prefix + 1,
                  "BA-267 true varying-polynomial floors")
            check(carry == (1 if (cut - anchor) % 2 == 0 else 3), "BA-267 low run")
            column = sum(4 for i in support for j in support if i + j == cut + 1)
            carry = 3 * carry - column
        for d in (5, 2):
            check(36 * d < 3**(4 * size), "fixed-square norm already too small at the earlier cut")
    return sizes


def main():
    print(f"AST rejection fixtures: {check_audit()}")
    check_constant_bounds()
    print("Constant checks and 19 excluded long-gap parameter triples: pass")
    states = {d: square_prefixes(d, 1024) for d in (5, 2)}
    for d, state in states.items():
        count = check_arbitrary_words(*state)
        returns, descents, locks, triples, odd = check_returns(d, *state)
        print(f"sqrt({d}), cuts 0..1024: {count} arbitrary block pairs; "
              f"{returns} returns; {descents} descents; {locks} upper floor locks; "
              f"{triples} three-norm gcds ({odd} with nontrivial odd part)")
        powers, prefixes, _, digits = state
        decodes, triggers = check_lock_decoding(d, powers, prefixes, digits)
        print(f"sqrt({d}), lower-scale cuts 1..128: {decodes} ceiling classes, {triggers} digit triggers")
    print(f"Genuine dense windows: {check_fixed_controls(states)}; genuine short low cycle: pass")
    print(f"BA-267 varying-polynomial parameter sizes: {check_varying_quadratics()}")
    print("All exact checks passed")


if __name__ == "__main__":
    main()
