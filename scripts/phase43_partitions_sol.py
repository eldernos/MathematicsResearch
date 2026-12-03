"""Exact finite certificates for Phase 43 Track D."""

import ast
import operator
from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path


def audit():
    """All exponentiation goes through integral or modular pow."""
    approved = {"ast", "fractions", "itertools", "math", "operator", "pathlib"}
    blocked = {"complex", "eval", "exec", "float", "getattr", "__import__"}
    for node in ast.walk(ast.parse(Path(__file__).read_text(encoding="utf-8"))):
        if isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in {"float", "complex"}
        if isinstance(node, ast.Name):
            assert node.id not in blocked
        if isinstance(node, ast.BinOp):
            assert not isinstance(node.op, (ast.Div, ast.Pow))
        if isinstance(node, ast.AugAssign):
            assert not isinstance(node.op, (ast.Div, ast.Pow))
        if isinstance(node, ast.Import):
            assert all(name.name in approved for name in node.names)
        if isinstance(node, ast.ImportFrom):
            assert node.level == 0 and node.module in approved
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "pow":
                assert len(node.args) == 3 and not node.keywords


def ipow(base, exponent):
    assert type(base) is int and type(exponent) is int and exponent >= 0
    return operator.pow(base, exponent)


def valuation(n, p):
    assert n != 0
    if p == 2:
        return (n & -n).bit_length() - 1
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def primes(limit):
    found = []
    for n in range(2, limit + 1):
        if all(n % p for p in found if p * p <= n):
            found.append(n)
    return found


def residue(x, modulus):
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def localized(x, retained):
    d = x.denominator
    for p in retained:
        d //= ipow(p, valuation(d, p))
    return d == 1


def rotate(mask, offset, modulus):
    all_bits = (1 << modulus) - 1
    return ((mask << offset) | (mask >> (modulus - offset))) & all_bits


def scalar_complete(p, b, h, a, d):
    reached = 1
    for m in range(h, 2 * h):
        if m % d == a:
            term = pow(b, (m - a) // d, p) * pow(m, -1, p) % p
            reached |= rotate(reached, term, p)
    return reached.bit_count() == p


def least_scalar_width(p, d):
    classes = [a for a in range(d) if gcd(a, d) == 1]
    for h in range(1, p // 2 + 1):
        if all(scalar_complete(p, b, h, a, d) for a in classes for b in range(1, p)):
            return h
    return None


def vector_count(moduli, columns):
    # Packed mixed-radix bitset. At each axis a translation wraps within its blocks.
    size = 1
    axes = []
    for modulus in moduli:
        axes.append((size, modulus))
        size *= modulus
    full = (1 << size) - 1
    periods = [full // ((1 << (stride * modulus)) - 1) for stride, modulus in axes]
    reached = 1
    for column in columns:
        shifted = reached
        for x, (stride, modulus), repeats in zip(column, axes, periods, strict=True):
            period = stride * modulus
            offset = stride * (x % modulus)
            if offset:
                wrap = ((1 << offset) - 1) * repeats << (period - offset)
                shifted = ((shifted & (full ^ wrap)) << offset) | ((shifted & wrap) >> (period - offset))
        reached |= shifted
    return reached.bit_count()


def verify_banks():
    scalar = {p: tuple(least_scalar_width(p, d) for d in (1, 2, 3))
              for p in (17, 29, 53, 101, 127)}
    assert scalar == {
        17: (7, None, None), 29: (8, None, None), 53: (10, 19, None),
        101: (12, 21, 33), 127: (12, 21, 34),
    }
    print("least common scalar widths (d = 1, 2, 3)", scalar)

    mixed = []
    for p in (43, 47):
        moduli = (p, p * p)
        for h in range(1, p // 2 + 1):
            def columns(a, b):
                for m in range(h, 2 * h):
                    yield (pow(a, m, p) * pow(m, -1, p),
                           pow(b, m, p * p) * pow(m, -2, p * p))

            # Distinct pole orders with independently chosen geometric ratios.
            if all(vector_count(moduli, columns(a, b)) == p * p * p
                   for a, b in product((1, 2, 3), repeat=2)):
                mixed.append((p, h))
                break
    assert mixed == [(43, 21), (47, 21)]

    p, q, h = 29, 31, 14
    composite = [(pow(2, m, p) * pow(m, -1, p),
                  pow(3, m, q) * (1 + 2 * m) * pow(m, -1, q))
                 for m in range(h, 2 * h) if gcd(m, p * q) == 1]
    count = vector_count((p, q), composite)
    print("least mixed-width samples", mixed, "composite sample coverage", count, "of", p * q)
    assert count == p * q


def atom(n):
    return Fraction(1, n << n)


def depth(n):
    return n + valuation(n, 2)


def verify_depth():
    e = 699051
    helpers = (3, 5, 6, 7, 9, 18, 21, 22, 25, 31, 62, 86, 93, 124, 129, 172,
               186, 217, 287, 5419, 10838, 32514, 43352, 48771, 54190, 65028, 75866)
    tail = atom(e - 1) + atom(e)
    assert valuation(tail.denominator, 2) == e - 20
    assert not localized(tail, (2,))
    assert max(map(depth, helpers)) < e - 20
    packet = (*helpers, e - 1, e)
    assert len(set(packet)) == 29 and max(map(depth, packet)) == e
    total = sum(map(atom, packet), Fraction())
    assert total.denominator == 1 << 699031 and total.numerator % 2 == 1

    # Check the CRT modulus, exact top valuation and both primary-factor caps.
    for level in (8, 16, 32, 64, 128, 256, 512):
        fifth = seventh = 1
        cap_divisor = ipow(level, 4) * ipow((level - 1).bit_length(), 14)
        while fifth < cap_divisor:
            fifth *= 5
        while seventh < cap_divisor:
            seventh *= 7
        two = 1 << (level + 1)
        five_mod, seven_mod = 5 * fifth, 7 * seventh
        odd_mod = five_mod * seven_mod
        period = two * odd_mod
        initial = fifth + five_mod * pow(five_mod, -1, seven_mod) * (1 + seventh - fifth)
        binary = pow(3, -1, two) + (1 << level)
        x = (initial + odd_mod * pow(odd_mod, -1, two) * (binary - initial)) % period
        x += period
        assert period <= x < 2 * period
        assert x % five_mod == fifth and (x - 1) % seven_mod == seventh
        assert x % 4 == 3 and valuation(3 * x - 1, 2) == level
        assert max(fifth, seventh, x // fifth, (x - 1) // seventh) * cap_divisor <= x
    print("positive 29-atom witness", (e, 699031), "and 7 CRT seeds")


def pick(columns, target, moduli):
    reached = {(0,) * len(moduli): ()}
    for index, vector in columns:
        if target in reached:
            break
        new = {}
        for current, used in reached.items():
            nxt = tuple((a + b) % m for a, b, m in zip(current, vector, moduli, strict=True))
            if nxt not in reached:
                new[nxt] = (*used, index)
        reached.update(new)
    assert target in reached, (target, moduli)
    return reached[target]


def complete_scalar(total, clean, cap, lower, upper, retained):
    """Complete one finite seed from genuinely fresh whole helper rows."""
    used = []
    active = [p for p in primes(cap) if p not in retained]
    for p in reversed(active):
        top = 1
        while p * top <= cap:
            top *= p
        for q in descending_powers(top, p):
            scaled = q * total
            target = (-residue(scaled, p) % p,)
            if target == (0,):
                continue
            bank = []
            for n in range((lower // q + 1) * q, upper + 1, q):
                if n % (p * q) == 0 or not triangular(n // q, p, cap, retained):
                    continue
                bank.append((n, (residue(q * clean(n), p),)))
            selected = pick(bank, target, (p,))
            for n in selected:
                total += clean(n)
            assert valuation(total.denominator, p) < valuation(q, p)
            used.extend(selected)
    assert len(used) == len(set(used)) and localized(total, retained)
    return total, used


def descending_powers(top, p):
    while top > 1:
        yield top
        top //= p


def triangular(n, p, cap, retained):
    for r in retained:
        n //= ipow(r, valuation(n, r))
    for r in primes(p - 1):
        primary = ipow(r, valuation(n, r))
        if primary > cap:
            return False
        n //= primary
    return n == 1


def verify_packets():
    # Exact prefixes of the interval schedule, using finite search in each helper window.
    for cap, cutoffs, bounds in (
        (2, (2, 12, 17), (4, 127, 511)),
        (3, (2, 3, 5), (4, 15, 63)),
        (4, (2, 3, 4, 5), (8, 31, 63, 511)),
    ):
        used = set()
        packets = []
        previous_bound = 0
        for x, bound in zip(cutoffs, bounds, strict=True):
            group = set(range(1, x + 1)) - used
            cutoff = max(x, previous_bound)
            if not group:
                continue
            total, helpers = complete_scalar(sum(map(atom, group), Fraction()),
                                             atom, x, cutoff, bound, (2,))
            group.update(helpers)
            marker = 1 << max(max(group), bound).bit_length()
            group.add(marker)
            total += atom(marker)
            r = total.denominator.bit_length() - 1
            assert r == depth(marker) and not group & used
            used.update(group)
            alpha = r - total.numerator.bit_length() + 1
            packets.append((min(group), max(group), alpha, r, total.numerator))
            previous_bound = bound
        assert set(range(1, cutoffs[-1] + 1)) <= used
        end = max(row[3] for row in packets)
        open_max = max(sum(lo <= n < hi for lo, hi, _, _, _ in packets) for n in range(1, end + 1))
        overlap = max(sum(lo <= t <= hi for _, _, lo, hi, _ in packets) for t in range(1, end + 1))
        carry_max = max(sum((a << (end - r)) % (1 << (end - t))
                            for _, _, _, r, a in packets) >> (end - t)
                        for t in range(end + 1))
        assert open_max == cap and overlap == cap and carry_max == 1
        print("packet cap and finite maxima", (cap, open_max, overlap, carry_max),
              [row[:4] for row in packets])


def native_rows(n):
    # Harmonic, full BBP, BC-24 adjacent positive pair, BC-25, BC-26.
    k = n - 1
    harmonic = Fraction(1, (n * (n + 1)) << n)
    bbp = Fraction(1, ipow(16, k)) * (
        Fraction(4, 8 * k + 1) - Fraction(2, 8 * k + 4)
        - Fraction(1, 8 * k + 5) - Fraction(1, 8 * k + 6)
    )
    bc24 = Fraction(2, 3 * ipow(9, k)) * (Fraction(1, 4 * k + 1) - Fraction(1, 3 * (4 * k + 3)))
    bc25 = Fraction(1, (2 * n - 1) << n)
    bc26 = Fraction(2, (2 * n - 1) * ipow(3, n))
    return harmonic, bbp, bc24, bc25, bc26


def character_rows(n):
    t = 3 * (n - 1) + 1
    rows = [Fraction(1, t) - Fraction(1, t + 1)]
    for d, a, b in ((8, 2, 4), (12, 4, 6)):
        t = d * (n - 1) + 1
        rows.append(Fraction(1, t) - Fraction(1, t + a) - Fraction(1, t + b)
                    + Fraction(1, t + a + b))
        assert rows[-1] == Fraction(a * b * (2 * t + a + b), t * (t + a) * (t + b) * (t + a + b))
    return rows


def verify_series():
    for n in range(1, 65):
        for s, actual in enumerate(native_rows(n), 1):
            clean = Fraction(1, ipow(288, n) * ipow(n, s))
            residual = actual - clean
            assert clean > 0 and residual > 0 and clean + residual == actual
        for order, actual in enumerate(character_rows(n), 1):
            assert actual >= Fraction(1, ipow(12 * n, 4)) > Fraction(1, (1 << (20 * n)) * ipow(n, order))

    for coordinate, retained, base in ((0, (2,), 4), (1, (2,), 256), (2, (3,), 9), (3, (2,), 2)):
        def clean(n):
            divisor = 2 if coordinate == 3 else 1
            return Fraction(1, divisor * ipow(base, n) * n)

        cutoff = 6
        cleaned = sum((native_rows(n)[coordinate] for n in range(1, cutoff + 1)), Fraction())
        total, helpers = complete_scalar(cleaned, clean, 8 * cutoff, cutoff, 512, retained)
        assert total == cleaned + sum(map(clean, helpers), Fraction()) and localized(total, retained)
        print("dissected seed and helpers", coordinate, cutoff, len(helpers), max(helpers, default=cutoff))

    # Mixed series with whole BBP rows and an independent log-two stream.
    whole_seed = sum((native_rows(n)[1] + atom(n) for n in range(1, 7)), Fraction())
    total, helpers = complete_scalar(whole_seed, atom, 48, 6, 512, (2,))
    assert total == whole_seed + sum(map(atom, helpers), Fraction()) and localized(total, (2,))

    def character_clean(n):
        return Fraction(1, n << (20 * n))

    for coordinate in range(3):
        group = sum((character_rows(n)[coordinate] for n in range(1, 5)), Fraction())
        total, helpers = complete_scalar(group, character_clean, 48, 4, 1024, (2,))
        assert total == group + sum(map(character_clean, helpers), Fraction()) and localized(total, (2,))
        print("character-block dissection", coordinate + 24, len(helpers), max(helpers, default=4))

    # Two coordinates of the synchronized dissection at b=2, through row 1.
    # The entire initial pair of clean and residual vectors is the seed.
    def clean_vector(n):
        return tuple(Fraction(1, ipow(288, n) * ipow(n, j)) for j in (1, 2))

    seed = native_rows(1)[:2]
    moduli = (5, 25)
    target = tuple(-residue(m * x, m) % m for m, x in zip(moduli, seed, strict=True))
    helpers = pick(
        ((n, tuple(residue(m * x, m) for m, x in zip(moduli, clean_vector(n), strict=True)))
         for n in (5, 10, 15, 20, 30, 40, 45, 60, 80, 90, 120, 135, 160)),
        target, moduli,
    )
    for coordinate, value in enumerate(seed):
        assert localized(value + sum((clean_vector(n)[coordinate] for n in helpers), Fraction()), (2, 3))
    print("two synchronized coordinates, clean helpers", helpers)

    # An original BC-26 packet in radix three, and its radix-six companion.
    def bc26_atom(n):
        return Fraction(2, n * ipow(3, (n + 1) // 2))

    original_helpers = pick(((n, (residue(5 * bc26_atom(n), 5),)) for n in (15, 45, 135, 405)),
                            (-residue(5 * bc26_atom(5), 5) % 5,), (5,))
    original = (5, *original_helpers)
    for retained in ((3,), (2, 3)):
        assert localized(sum(map(bc26_atom, original), Fraction()), retained)
    print("native BC-26 group", original)

    # One common subset for higher polylogs, clearing unprotected prime 5.
    orders = (1, 2, 3)
    moduli = tuple(ipow(5, j) for j in orders)
    candidates = sorted({5 * (1 << a) * ipow(3, b) for a in range(9) for b in range(6)} - {5})
    def terms(n):
        return tuple(Fraction(1 << n, ipow(3, n) * ipow(n, j)) for j in orders)

    def scaled(n):
        return tuple(residue(ipow(5, j) * term, modulus)
                     for j, term, modulus in zip(orders, terms(n), moduli, strict=True))

    targets = tuple(-r % m for r, m in zip(scaled(5), moduli, strict=True))
    chosen = pick(((n, scaled(n)) for n in candidates), targets, moduli)
    for coordinate in zip(*(terms(n) for n in (5, *chosen)), strict=True):
        assert localized(sum(coordinate, Fraction()), (2, 3))
    # Li_5 uses the same positive native atom at each selected index.
    print("common Li_1..3 group", (5, *chosen))
    for order in (5, 6):
        def higher(n):
            return Fraction(1 << n, ipow(3, n) * ipow(n, order))

        modulus = ipow(5, order)
        target = (-residue(modulus * higher(5), modulus) % modulus,)
        columns = ((n, (residue(modulus * higher(n), modulus),)) for n in candidates)
        chosen_higher = pick(columns, target, (modulus,))
        assert localized(sum(map(higher, (5, *chosen_higher)), Fraction()), (2, 3))
        print(f"Li_{order} group", (5, *chosen_higher))


if __name__ == "__main__":
    audit()
    verify_banks()
    verify_depth()
    verify_packets()
    verify_series()
    print("Phase 43 Track D exact certificates passed")
