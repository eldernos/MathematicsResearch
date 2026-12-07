"""Exact Phase 55 Euler cylinder and Padé checks."""

import ast
from fractions import Fraction as Q
from itertools import product
from math import factorial, gcd, isqrt, lcm
from pathlib import Path


def require(condition, context):
    if not condition:
        raise RuntimeError(context)


def audit():
    tree = ast.parse(Path(__file__).read_bytes())
    banned = {"float", "complex", "eval", "exec", "compile"}
    for node in ast.walk(tree):
        require(not isinstance(node, (ast.Assert, ast.Div)), ("AST", type(node).__name__))
        if isinstance(node, ast.Constant):
            require(type(node.value).__name__ not in banned, ("literal", node.lineno))
        if isinstance(node, ast.Name):
            require(node.id not in banned, ("name", node.lineno))
        if isinstance(node, ast.Attribute):
            require(node.attr not in banned, ("attribute", node.lineno))


def base_digits(value, count, side=0):
    scaled = value * 3**count
    index = scaled.numerator // scaled.denominator
    if scaled.denominator == 1 and side < 0:
        index -= 1
    if not 0 <= index < 3**count:
        return None
    digits = []
    for _ in range(count):
        index, digit = divmod(index, 3)
        digits.append(str(digit))
    return "".join(reversed(digits))


def cantorian(value, alphabet):
    if value == 1:
        return 2 in alphabet
    seen = set()
    while value not in seen:
        seen.add(value)
        value *= 3
        digit, remainder = divmod(value.numerator, value.denominator)
        value = Q(remainder, value.denominator)
        if not value:
            return ((digit in alphabet and 0 in alphabet)
                    or (digit - 1 in alphabet and 2 in alphabet))
        if digit not in alphabet:
            return False
    return True


def signed_roster(symbol, deficit):
    scale = 3**deficit
    if symbol == 1:
        return [p for p in range(-4 * scale, 4 * scale) if p % 3 and p % 8 == 3
                and (p in {-29, 35, -37} or abs(p) > 37)]
    return [
        p for p in (range(1, 2 * scale) if symbol == 0 else range(-2 * scale, 0))
        if p % 3 and (p in {13, 16, 17, -19, -23} or (p % 4 == 1 and abs(p) > 25)
                      or (p % 8 == 0 and abs(p) > 16))]


def tail(symbol, deficit, p):
    scale = 3**deficit
    if symbol == 1:
        return Q(1, 2) + Q(p, 8 * scale)
    return (1 if symbol == 2 else 0) + Q(p, 2 * scale)


def possible_words(symbol, deficit, width, excluded=()):
    words = set()
    for p in signed_roster(symbol, deficit):
        if p in excluded:
            continue
        value = tail(symbol, deficit, p)
        for side in (-1, 1):
            word = base_digits(value, width, side)
            if word is not None and word[0] != str(symbol):
                words.add(word)
    return words


def check_digits():
    expected_rosters = {
        (0, 2): [13, 16, 17], (1, 2): [-29, 35], (2, 2): [],
        (0, 3): [13, 16, 17, 29, 32, 37, 40, 41, 49, 53],
        (1, 3): [-101, -85, -77, -61, -53, -37, -29, 35, 43, 59, 67, 83, 91, 107],
        (2, 3): [-47, -43, -40, -35, -32, -31, -23, -19],
    }
    for (symbol, deficit), roster in expected_rosters.items():
        require(signed_roster(symbol, deficit) == roster, (symbol, deficit, "roster"))
    expected_three = {0: {"201", "212", "220", "221"}, 1: {"002", "222"}, 2: set()}
    for symbol, words in expected_three.items():
        require(possible_words(symbol, 2, 3) == words and all("2" in w for w in words), symbol)
    expected_two_digit = {
        (0, 2, 1): (), (0, 2, 2): (16,), (1, 2, 0): (), (1, 2, 2): (35,),
        (2, 2, 0): (), (2, 2, 1): (),
        (0, 3, 1): (), (0, 3, 2): (40,), (1, 3, 0): (), (1, 3, 2): (83, 107),
        (2, 3, 0): (-40,), (2, 3, 1): (-19,),
    }
    for (symbol, deficit, other), candidates in expected_two_digit.items():
        filtered = tuple(p for p in signed_roster(symbol, deficit)
                         if Q(other, 3) <= tail(symbol, deficit, p) <= Q(other + 1, 3)
                         and cantorian(tail(symbol, deficit, p), {symbol, other}))
        require(filtered == candidates, (symbol, deficit, other, filtered))
    expected_four = {
        0: "1121 1202 1210 2001 2012 2020 2021 2201 2221",
        1: "0002 0022 0102 0122 0202 0222 2002 2022 2102 2202 2222",
        2: "0101 0121 0202 0210 1001 1012 1020 1021 1201 1221",
    }
    for symbol, expected in expected_four.items():
        words = " ".join(sorted(possible_words(symbol, 3, 4, (83,) if symbol == 1 else ())))
        require(words == expected, (symbol, "four-digit cylinders", words))
        print(f"d=3 digit {symbol}: {words}")
    for p, symbol, deficit, side, word in (
            (16, 0, 2, 1, "2200"), (40, 0, 3, 1, "2020"), (-40, 2, 3, -1, "0202"),
            (35, 1, 2, 0, "2221"), (107, 1, 3, 0, "2222"), (-19, 2, 3, 0, "1221")):
        require(base_digits(tail(symbol, deficit, p), 4, side) == word, (p, word))
    for value, alphabet, excluded_side in ((Q(8, 9), {0, 2}, -1),
                                           (Q(20, 27), {0, 2}, -1),
                                           (Q(7, 27), {0, 2}, 1)):
        require(not set(map(int, base_digits(value, 4, excluded_side))) <= alphabet, value)
    require(not any(cantorian(Q(13, 18), set(a)) for a in ((0, 1), (0, 2), (1, 2))), 13)
    for n, h, hits in product(range(1, 20), range(40), range(20)):
        if hits > n:
            continue
        p, r = Q(hits, n), Q(h, n)
        lower = Q(2 * h, 3 * (2 * n + h))
        end = Q(hits + h, n + h)
        require(end == (p + r) * Q(n, n + h), (n, h, hits))
        excursion = max(abs(p - Q(1, 3)), abs(end - Q(1, 3)))
        require(excursion >= lower and ((excursion == lower) == (p == Q(1, 3) - lower)),
                (n, h, hits, "sharp bound"))
        if r > 2:
            require(excursion >= Q(h, n + h) - Q(1, 3), (n, h, hits, "r>2"))
    require(Q(2, 3 * (2 + 1)) == Q(2, 9), "limit")


def check_tail_arithmetic():
    for symbol, deficit, h, t, prefix in product(
            range(3), range(2, 8), range(1, 5), (Q(1, 7), Q(2, 5), Q(7, 8)), range(3)):
        n = h + deficit
        center = Q(symbol, 2)
        frac = center + (t - center) * Q(1, 3**h)
        q = (2 if symbol == 1 else 1) * 3**n
        p = (2 * prefix + 1 if symbol == 1 else prefix + (symbol == 2))
        x = (prefix + frac) * Q(1, 3**n)
        signed = (8 if symbol == 1 else 2) * 3**deficit * (t - center)
        require(2 * q * (q * x - p) == signed, (symbol, deficit, h, t, "signed tail"))
        if prefix != symbol:
            require(p % 3, (symbol, prefix, "actual start unit"))
        if symbol == 1:
            scaled_tail = 3**deficit * t
            integral = scaled_tail.numerator // scaled_tail.denominator
            require((signed - 8 * (scaled_tail - integral) + 4) % 8 == 0, "middle at 2n")
        for length, next_digit in product(range(1, deficit), range(3)):
            for j in (0, 3**length - 1):
                interrupted_center = Q(j * 2 + next_digit, 2 * 3**length)
                lattice_center = (8 if symbol == 1 else 2) * 3**deficit * (interrupted_center - center)
                require(lattice_center.denominator == 1 and lattice_center % 3 == 0,
                        "interrupted center multiple of 3")
    require(cantorian(Q(7, 8), {1, 2}) and not cantorian(Q(7, 8), {0, 1}), "middle residue")


def pade_pair(k, modulus=None):
    if k < 0:
        return -pade_pair(-k - 1, modulus)[0], -pade_pair(-k, modulus)[0]
    value, previous = 1, -1
    for i in range(k):
        next_value = (4 * i + 2) * value + previous
        value, previous = next_value if modulus is None else next_value % modulus, value
    return value, previous


def pade_form(a, b, k, modulus=None):
    d, previous = pade_pair(k, modulus)
    result = a * d + b * previous
    return result if modulus is None else result % modulus


def prime(p):
    require(p >= 2 and all(p % d for d in range(2, isqrt(p) + 1)), ("prime", p))


def unit_order(base, p):
    value, order = base % p, 1
    while value != 1:
        order += 1
        value = value * base % p
        require(order < p, ("order", base, p))
    return order


def local_column(a, b, parity, p, targets=None):
    prime(p)
    d, previous = 1, p - 1
    rows = {}
    for k in range(2 * p):
        if k % 2 == parity:
            value = (a * d + b * previous) % p
            if targets is None or value in targets:
                rows.setdefault(value, set()).add(k % p)
        d, previous = ((4 * k + 2) * d + previous) % p, d
    require((d, previous) == (1, p - 1), ("prime period", p))
    return rows


def exponent_filter(base, coefficient, a, b, parity, primes):
    columns = []
    for p in primes:
        column = local_column(a, b, parity, p)
        order = unit_order(base, p)
        columns.append((order, {n for n in range(order) if coefficient * pow(base, n, p) % p in column}))
    period = lcm(*(order for order, _ in columns))
    remaining = tuple(n for n in range(period) if all(n % order in allowed for order, allowed in columns))
    return period, remaining


def coefficient_rows(p, dyadic):
    for a in range(1, abs(p) + 1, 2):
        if p % a:
            continue
        for parity in (0, 1):
            b = (2 * parity - 1) * p // a
            if gcd(a, b) != 1:
                continue
            if dyadic and (b - a if parity == 0 else a + b) % (8 if parity == 0 else 64):
                continue
            yield a, b, parity


def dyadic_roots(a, b, parity):
    modulus = 65536
    period = 16384 if parity == 0 else 4096
    d, previous = 1, -1
    roots = []
    for k in range(period):
        if k % 2 == parity and (a * d + b * previous) % modulus == 0:
            roots.append(k)
        d, previous = ((4 * k + 2) * d + previous) % modulus, d
    return period, roots


def require_moving_exclusion(a, b, parity, residues, period, root, anchor, factorization):
    signed_anchor = (-1)**((parity - anchor) % 2) * pade_form(a, b, anchor)
    remaining = abs(signed_anchor)
    delta = (root - anchor) % period
    divisor = delta & -delta
    require(0 < 8 * divisor <= period, (a, b, root, anchor))
    w = delta // divisor % 8
    base_sign = -1 if signed_anchor < 0 and w % 4 == 3 else 1
    columns = []
    for p, exponent in factorization:
        prime(p)
        require(remaining % p**exponent == 0, "moving factorization")
        remaining //= p**exponent
        if p == 2:
            if exponent % 2 and w in (3, 5):
                base_sign *= -1
            continue
        order = unit_order(2, p)
        require(110880 % order == 0, "moving exponent precision")
        columns.append((p, exponent, local_column(a, b, parity, p)))
    require(remaining == 1, "complete moving factors")
    for n in residues:
        left = {base_sign}
        for p, exponent, column in columns:
            signs = set()
            for k in column.get(pow(2, n, p), set()):
                character = legendre((k - anchor) * pow(divisor, -1, p), p)
                if character:
                    reciprocity = -1 if p % 4 == 3 and w % 4 == 3 else 1
                    signs.add((character * reciprocity)**exponent)
            left = {previous * current for previous in left for current in signs}
        right = (-1 if w in (3, 5) else 1)**n
        require(right not in left, (a, b, root, anchor, n, left, right))


def check_modular_rows():
    check_83 = {
        (1, -83, 0): (7, 13), (83, -1, 0): (7, 13),
        (1, 83, 1): (7, 41, 73), (83, 1, 1): (7, 11, 61, 73),
    }
    require(set(coefficient_rows(83, False)) == check_83.keys(), "83 coverage")
    for (a, b, parity), primes in check_83.items():
        require(not exponent_filter(3, 4, a, b, parity, primes)[1], (a, b, parity, "+83"))
    even_295 = (3, 11, 13, 17, 19, 23, 29, 31, 41, 67, 71, 73, 113, 127, 181, 199,
                337, 353, 449, 577, 631)
    odd_295_first = (5, 7, 11, 13, 17, 19, 23, 29, 37, 41, 43, 61, 67, 71, 73, 97, 113,
                     193, 199, 211, 257, 281, 353, 397, 449, 463, 577, 661)
    odd_295_second = (5, 7, 11, 13, 17, 19, 23, 29, 37, 41, 43, 67, 71, 89, 97, 109, 127,
                      193, 353, 577)
    seed_297 = (5, 11, 13, 17, 19, 23, 29, 37, 41, 43, 61, 67, 71, 89, 97, 127, 151, 193,
                199, 211, 353, 421, 449)
    rows = {
        295: {(1, -295, 0): ((3, 5, 7, 13), ()), (295, -1, 0): ((3, 5, 7, 13), ()),
              (5, -59, 0): (even_295, (6,)), (59, -5, 0): (even_295, (6,)),
              (5, 59, 1): (odd_295_first, (6, 27726, 55446, 83166)),
              (59, 5, 1): (odd_295_second, (6, 27726, 55446, 83166))},
        -297: {(1, 297, 0): ((7, 13, 19, 37, 73), ()), (11, 27, 0): ((7, 13, 37), ()),
               (27, 11, 0): (seed_297, (4,)), (297, 1, 0): ((11, 19, 31, 37, 41, 109), ())},
        303: {(1, -303, 0): ((5, 7, 13, 19, 37), ()), (303, -1, 0): ((5, 7, 13, 19, 37), ()),
              (3, -101, 0): ((31,), ()), (101, -3, 0): ((31,), ())},
    }
    for signed_product, cases in rows.items():
        require(set(coefficient_rows(signed_product, True)) == cases.keys(), signed_product)
        for (a, b, parity), (primes, residues) in cases.items():
            period, remaining = exponent_filter(2, 1, a, b, parity, primes)
            require(remaining == residues and (not residues or period == 110880),
                    (signed_product, a, b, period, remaining))
    moving = {
        (5, -59, 0): ((9744, 2, ((2, 3), (3, 1))),),
        (59, -5, 0): ((6640, 1, ((2, 1), (3, 3))),),
        (5, 59, 1): ((389, -1, ((2, 6),)), (1267, 3, ((2, 8), (3, 1)))),
        (59, 5, 1): ((2829, -1, ((2, 6),)), (3707, -1, ((2, 6),))),
        (27, 11, 0): ((4508, -2, ((2, 3), (13, 1))),),
    }
    require(moving.keys() == {row for cases in rows.values() for row, (_, r) in cases.items() if r},
            "moving cover completeness")
    for (a, b, parity), witnesses in moving.items():
        period, roots = dyadic_roots(a, b, parity)
        require(roots == [root for root, _, _ in witnesses], (a, b, roots))
        p = (2 * parity - 1) * a * b
        for root, anchor, factors in witnesses:
            require_moving_exclusion(a, b, parity, rows[p][(a, b, parity)][1], period,
                                     root, anchor, factors)
    require(pade_form(5, -59, 2) == -24 and pade_form(59, -5, 2) == 408
            and pade_form(5, 59, 1) == pade_form(59, 5, 1) == 64
            and pade_form(27, 11, 0) == 16, "dyadic controls")
    require(4 * Q(287, 2) == 574, "cancelled dyadic floor")
    print("modular covers: +83 (ternary), +295, -297 and +303 (dyadic) closed")


def legendre(value, p):
    residue = pow(value % p, (p - 1) // 2, p)
    return -1 if residue == p - 1 else residue


def check_open_branches():
    require(pade_form(1, 13, 3) == 162 and pade_form(1, 13, 4) == 4 * 13 * 37
            and pade_form(1, 13, -9) == -6 * 13 * 17 * 409 * 255209, "ternary anchors")
    require([k for k in range(0, 243, 3) if not pade_form(1, 13, k, 243)] == [165],
            "lift mod 243")
    require([k for k in range(165, 729, 243) if not pade_form(1, 13, k, 729)] == [651],
            "lift mod 729")
    anchor_primes = (13, 37, 17, 409, 255209)
    orders = tuple(unit_order(3, p) for p in anchor_primes)
    require(orders == (3, 18, 16, 204, 255208) and lcm(*orders) == 78093648, "ternary join period")
    projections = {}
    for p in anchor_primes:
        target = 162 % p
        projections[p] = local_column(1, 13, 1, p, {target})[target]
    require(projections == {13: {2, 3, 5, 7, 9, 10}, 37: {1, 3}, 17: {3, 5},
                            409: {3}, 255209: {3, 114089}}, "ternary prime projections")
    for eta, expected in ((1, set()), (-1, {2, 9, 10})):
        valid = set()
        for x, y, z, t, u in product(*(projections[p] for p in anchor_primes)):
            first = legendre(x - 4, 13) * legendre(y - 4, 37)
            second = legendre(x + 9, 13) * legendre(z + 9, 17) * legendre(t + 9, 409) * legendre(u + 9, 255209)
            if first == -1 and second == eta:
                valid.add(x)
        require(valid == expected, ("two-anchor ternary join", eta, valid))
    require(pade_form(7, -41, 2) == 8 and pade_form(7, -41, 4) == 4096, "dyadic seeds")
    p = 59308553
    prime(p)
    require(pade_form(7, -41, 9) == 2 * 3 * 173 * p, "anchor 9")
    require(local_column(7, -41, 0, 3)[1] == {1}, "anchor 9 mod 3")
    projection = local_column(7, -41, 0, 173)
    require(projection[pow(2, 12, 173)] == {4} and legendre(4 - 9, 173) == -1,
            "anchor 9 seed projection at 173")
    no_match = tuple(j for j in range(43) if pow(2, 12 + 591988320 * j, 173) not in projection)
    require(no_match == (1, 2, 5, 7, 11, 17, 20, 21, 25, 26, 28, 29, 30, 33, 34, 35, 36, 42),
            "r=9: empty projected classes")
    print("open branches: ternary root mod 729; dyadic r=9 signed join")


def check_square_lift():
    p = 28189921
    prime(p)
    require(pade_form(7, -41, 7) == 2 * p and dyadic_roots(7, -41, 0) == (16384, [11268]),
            "r=7 signed anchor and index precision")
    require((3076 - 7) % 8 == 5 and p % 4 == 1, "r=7 reciprocity sign")
    modulus = p * p
    index = 76822
    stride = 2 * p
    previous, d = -1, 1
    roots = set()
    samples = []
    for k in range(0, stride, 2):
        value = 7 * d - 41 * previous
        if value % p == 4096:
            roots.add(k % p)
        if k == index:
            samples.append(value % modulus)
        next_d = (4 * k + 2) * d + previous
        d, previous = ((4 * k + 6) * next_d + d) % modulus, next_d % modulus
    require((d % p, previous % p) == (1, p - 1), "r=7 prime period")
    for target in (index + stride, index + 2 * stride):
        for k in range(stride if len(samples) == 1 else index + stride, target, 2):
            next_d = (4 * k + 2) * d + previous
            d, previous = ((4 * k + 6) * next_d + d) % modulus, next_d % modulus
        samples.append((7 * d - 41 * previous) % modulus)
    require(roots == {4, index} and [legendre(k - 7, p) for k in (4, index)] == [1, -1],
            "r=7 prime projection")
    require(samples == [530305636584944, 243811384892181, 752912506516987]
            and all(v % p == 4096 for v in samples), "r=7 square samples")
    first, second, third = [(v - 4096) // p for v in samples]
    a = (third - 2 * second + first) * pow(2, -1, p) % p
    b = (second - first - a) % p
    multiplier = pow(2, 591988320, modulus)
    require(multiplier % p == 1, "r=7 target precision")
    slope = (multiplier - 1) * 4096 // p % p
    require((a, b, first, slope) == (16384, 18010534, 18811888, 10050265), "square polynomial")
    constant, coefficient = (b * b - 4 * a * first) % p, 4 * a * slope % p
    require((constant, coefficient) == (2185356, 24852796), "square discriminant")
    require(legendre(constant, p) == legendre(constant + coefficient, p) == -1
            and legendre(constant + 2 * coefficient, p) == 1, "square lift controls")
    require((p - 1) // 2 == 14094960, "square lift affine count")
    print("r=7 square discriminant: 2185356 + 24852796*i; 14094960 lifts excluded")


def check_pade_and_joins():
    cutoff = 90
    partial = sum((Q(1, factorial(i)) for i in range(cutoff + 1)), Q(0))
    epsilon = Q(1, cutoff * factorial(cutoff))
    e_test = partial + epsilon * Q(1, 2)
    ede = [1, 3]
    for k in range(1, 14):
        ede.append((4 * k + 2) * ede[-1] + ede[-2])
    for k, a, b in product(range(2, 14), (1, 4, 7), (-41, -4, -1, 13)):
        d, previous = pade_pair(k)
        e_top, e_prev = ede[k], ede[k - 1]
        sign = (-1)**(k - 1)
        require(e_top * previous - d * e_prev == 2 * sign, "Padé determinant")
        denom, num = Q(a * d + b * previous, 2), Q(a * e_top + b * e_prev, 2)
        r = denom * Q(1, d)
        err = d * e_test - e_top
        require((d * partial - e_top) * (-1)**k > 0 and err * (-1)**k > 0,
                "Padé sign")
        y = denom * (denom * e_test - num)
        require(y == sign * b * r + r * r * d * err, "exact signed identity")
        require(2 * y - sign * a * b == sign * b * b * Q(previous, d) + 2 * r * r * d * err,
                "first order sign identity")
        for c, h in ((2, -3), (1, 7)):
            u = (4 * k + 2) * c + h
            require(c * pade_form(a, b, k) - b * pade_form(c, h, k + 1) == (a * c - b * u) * d,
                    "adjacent-index determinant")
    require(Q(512, 4608) == Q(1, 9), "growing error threshold")
    require(max(Q(2, 3), Q(8, 9)) + Q(1, 9) == 1, "interrupted-run gap")
    require(Q(7, 8) - Q(1, 2) == Q(3, 8) and Q(1, 2) - Q(1, 3) == Q(1, 6),
            "missing alphabet gaps")
    require((1 * 13, 13 * 13 - 1) == (13, 168) and (7 * 41, -(41 * 41 - 7 * 7)) == (287, -1632),
            "asymptotic sign inputs")
    require(f"{287 - 1:09b}" == "100011110", "dyadic successor")


def run_lengths(word):
    result = [0] * len(word)
    for j in range(len(word) - 1, -1, -1):
        result[j] = 1
        if j + 1 < len(word) and word[j] == word[j + 1]:
            result[j] += result[j + 1]
    return result


def check_survivors():
    for u, v in (("0", "1"), ("1", "2"), ("0", "2")):
        vertices = {a + b for a, b in product((u, v), repeat=2)}
        graph = {w: {w[1] + a for a in (u, v) if w + a != a * 3} for w in vertices}
        for start in vertices:
            reachable = {start}
            for _ in vertices:
                reachable |= set().union(*(graph[w] for w in reachable))
            require(reachable == vertices, (u, v, start, "unique recurrent component"))
        bounded = "".join(v + u if j & (j - 1) == 0 else u + v for j in range(1, 1001))
        require(max(run_lengths(bounded)) == 2 and "".join(sorted(set(bounded))) == u + v,
                "power-of-two control")
        sparse = ""
        starts = {}
        for j in range(5, 10):
            n = 3**j
            target = n - 2 * j
            gap = n - len(sparse)
            require(gap > 0 and gap % 2 == 1, "sparse filler parity")
            sparse += (v + u) * (gap // 2) + v + u * target
            starts[n] = (target, j)
        sparse += v
        lengths = run_lengths(sparse)
        require(all(lengths[n] == target for n, (target, _) in starts.items()), "sparse construction")
        anchor = defect = 0
        for n, h in enumerate(lengths):
            if n in starts:
                anchor, defect = n, 2 * starts[n][1]
            if h > 1:
                require(anchor <= n <= 2 * anchor and n - h >= defect,
                        "sparse scaled-error bound")
        for n in range(4, 100):
            require(4 * 3**(n - 1) >= n * n and 3 * n * n >= (n + 1) * (n + 1),
                    "alternating scaled-error bound")
    print("survivors: each short-run graph has one recurrent component; three sparse controls")


def main():
    audit()
    check_digits()
    check_tail_arithmetic()
    check_pade_and_joins()
    check_modular_rows()
    check_open_branches()
    check_survivors()
    check_square_lift()


if __name__ == "__main__":
    main()
