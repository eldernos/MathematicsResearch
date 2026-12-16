"""Independent finite replays for the Phase 45 audit. Standard library only."""

import ast
from collections import Counter
from fractions import Fraction as F
from itertools import product
import json
from math import comb, factorial, gcd, isqrt, lcm, prod
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def require(condition):
    """Evaluate every arithmetic premise even in optimized Python."""
    if not condition:
        raise AssertionError("finite audit condition failed")


def floor(x):
    return x.numerator // x.denominator


def frac(x):
    return x - floor(x)


def sign(n):
    return -1 if n % 2 else 1


def distance(x):
    return min(frac(x), frac(-x))


def digits(value, base, width):
    result = []
    for _ in range(width):
        value, digit = divmod(value, base)
        result.append(digit)
    require(value == 0)
    return tuple(reversed(result))


def counts(word, width):
    return Counter(zip(*(word[offset:] for offset in range(width))))


def cyclic(word, width):
    require(1 <= width <= len(word))
    return counts(word + word[:width - 1], width)


def strip(value, p):
    exponent = 0
    while value % p == 0:
        value //= p
        exponent += 1
    return value, exponent


def primes(stop):
    return [p for p in range(2, stop + 1) if all(p % j for j in range(2, isqrt(p) + 1))]


def residue(value, p):
    return value.numerator * pow(value.denominator, -1, p) % p


def taylor_heads(last):
    heads = [F(0)]
    for n in range(1, last + 1):
        heads.append(heads[-1] + F(1, n * 2**n))
    return heads


def log_box(heads):
    n = len(heads) - 1
    return heads[n], heads[n] + F(1, (n + 1) * 2**n)


def certified_floor(low, high, scale=1):
    answer = floor(low * scale)
    require(answer == floor(high * scale))
    return answer


def audit_balance():
    # Radix telescoping and complements on genuine floor orbits, including negative inputs.
    for b, x, a, length in product(range(2, 6), (F(-4, 7), F(1, 3), F(1, 4)), range(3), range(6)):
        states = [frac(b**n * x) for n in range(a, a + length + 1)]
        require(sum(floor(b * u) for u in states[:-1]) == (b - 1) * sum(states[:-1]) + states[0] - states[-1])
    heads = taylor_heads(640)
    lower, upper = log_box(heads)
    actual = [certified_floor(lower, upper, 2**n) for n in range(515)]
    bits = [v - 2 * u for u, v in zip(actual, actual[1:])]
    plus, minus, rational_tests, carries = [], [], [], []
    corrected = F(0)
    for n, a in enumerate(actual):
        R = 2**n * heads[n]
        delta = F(1, n + 1)
        S = 2**n - R - delta
        if n <= 25:
            require(S == sum(F(2**(n - j), j * (j + 1)) for j in range(1, n + 1)))
        r = frac(R)
        tlo, thi = 2**n * lower - R, 2**n * upper - R
        require(F(1, n + 2) < tlo <= thi < delta)
        p = a - floor(R)
        m = 2**n - 1 - a - floor(S)
        z = int(r > 1 - delta)
        require(p in (0, 1) and m in (0, 1) and p + m == z)
        require(p == int(tlo + r >= 1) and (p or thi + r < 1))
        plus.append(p)
        minus.append(m)
        rational_tests.append(z)
        if 1 <= n <= 512:
            corrected += r - p
        if n < len(bits):
            carries.append(floor(2 * r + delta))
    require(sum(bits[:512]) == 262)
    require([n for n in range(1, 513) if plus[n]] == [4, 15, 93, 94, 95])
    require(not any(minus[1:513]))
    require(abs(sum(bits[:512]) - corrected) < 2 + sum(F(1, n + 1) for n in range(1, 513)))
    starts = [[i for i in range(1, 513) if flags[i] and (i == 1 or not flags[i - 1])]
              for flags in (plus, minus)]
    require(starts == [[4, 15, 93], []])
    for M in range(1, 513):
        H = (M + 1).bit_length() - 1
        late = [i for i in starts[0] if i >= M]
        require(all(j > i + H for i, j in zip(late, late[1:])))
        require(H * len(late) <= 512 + H)
        require(sum(w for w, entries in enumerate(starts, 1) for i in entries if i < M) <= 2 * (M - 1))
        require(H * sum(w for w, entries in enumerate(starts, 1) for i in entries if i >= M) <= 512 + 2 * H)
        H_total = (M + 2).bit_length() - 1
        require(H_total * len(starts[0]) <= H_total * M + 512 + H_total)
    for n, q in enumerate(carries[1:], 1):
        require(q == bits[n] + 2 * plus[n] - plus[n + 1])
        require(q in (0, 1, 2))
        if plus[n]:
            require(bits[n] == 0)
        if q == 1:
            end = next((i for i in range(n + 1, len(carries)) if carries[i] != 1), None)
            if end is not None:
                require(plus[n] == carries[end] // 2 and bits[n] == 1 - plus[n])
        else:
            require(plus[n] == q // 2)
            require(bits[n] == (plus[n + 1] if q == 0 else 0))
    # Strict equality at the joint threshold and a negative-only synthetic wrap.
    for r, t, delta, expected in [(F(3, 4), F(1, 5), F(1, 4), (0, 0)),
                                   (F(4, 5), F(19, 100), F(1, 4), (0, 1))]:
        require((floor(r + t), floor(frac(-r - delta) + delta - t)) == expected)
    for p in (17, 19, 37, 71):
        for h in (1, 2, 3):
            if p <= 4 + 5 * 2**h:
                continue
            for n in (p, 2 * p - 1):
                pole = p * (2**n * heads[n] + 2**(n + h) * heads[n + h])
                indicator = int(2 * p <= n + h)
                require(residue(4 * pole, p) == 2**(n - p) * (4 + (4 + indicator) * 2**h) % p != 0)
    require(pow(2, 4, 17) == 16)  # The protected Taylor pole does not require odd order.
    for n in (1, 17, 512):
        X = actual[n]
        Y = certified_floor(1 - upper, 1 - lower, 2**n)
        require(X + Y == 2**n - 1)
        for total in (X, Y):
            packets = [total // 3, total // 2, total - total // 2 - total // 3]
            columns = Counter(i for value in packets for i in range(n) if value >> i & 1)
            merges = 0
            for i in range(n):
                pairs, columns[i] = divmod(columns[i], 2)
                columns[i + 1] += pairs
                merges += pairs
            require(sum(p.bit_count() for p in packets) - merges == total.bit_count())
    factorials = {factorial(i) for i in range(1, 7)}
    word = tuple(bit for i in range(1, 257) for bit in digits(1 + int(i in factorials), 2, 2))
    require(sum(word) == 256 and not counts(word, 3)[(1, 1, 1)])
    word = tuple(bit for i in range(1, 257) for bit in digits(2 if isqrt(i)**2 == i else 1, 2, 3))
    require(sum(word) == 256)
    for base, C, mismatch in product(range(2, 6), range(9), range(9)):
        N = 8
        model = C // base
        for observed in range(C + 1):
            if abs(observed - model) <= mismatch:
                center = F(C, base)
                budget = abs(model - center) + mismatch
                require(center - budget <= observed <= observed + N - C <= center + budget + N - C)
    # SB-04 with kappa=1/3, including dyadic seams of the denominator rule.
    block = lambda k: (1, 0, 0, 0) * k + (0,) * (2 * k)
    word = tuple(bit for k in range(1, 52) for bit in block(k))
    N = 3 * 50 * 51
    flags = []
    for n in range(N):
        width = n.bit_length() + 1
        denominator = 2**width
        require(2 * (n + 1) <= denominator <= 4 * (n + 1))
        window = word[n:n + width]
        flags.append(not any(window))
        require(len(window) == width)
    require(sum(word[:N]) == N // 6)
    require(abs(sum(flags) - N // 3) <= 50 * N.bit_length())
    require(sum(flags) > 25 * sum(a and not b for a, b in zip(flags[1:], flags)))


def audit_families():
    seeds = (5, 20, 7, 28, 10, 35, 14)
    diagonal = (15, 20, 21, 28, 30, 35, 42)
    require(sum(F(sign(e), e) for e in diagonal) == 0)
    for k in range(5):
        require(sum(F(1, e * 3**k * 2**(e * 3**k)) for e in diagonal).denominator % 3)
    lo, hi = log_box(taylor_heads(850))
    for base, p in ((2, 3), (3, 5)):
        terms = [F(0)] * 4
        native = F(0)
        for n in range(1, 501, base - 1):
            m, j = strip(n, p)
            require(m * p**j == n and m % p)
            if base == 2:
                smooth = m % 8 == 0 and strip(m // 8, 5)[0] == 1
                packet = False
                for seed in seeds:
                    if m % seed == 0:
                        scale = m // seed
                        r = 1
                        while 3 * r <= scale:
                            r *= 3
                        packet |= gcd(scale, 210) == 1 and 20 * scale < 21 * r
                require(int(m == 1) + int(smooth) + int(packet) <= 1)
                index = 0 if m == 1 else 1 if smooth else 2 if packet else 3
            else:
                smooth = strip(strip(m, 7)[0], 11)[0] == 1
                index = 0 if m == 1 else 1 if smooth else 2 if m % 4 == 1 else 3
            atom = F(base - 1, n * base**n)
            native += atom
            terms[index] += atom
        # The finite sum has an independent two-sided tail enclosure.
        cutoff = n
        require(native == sum(terms) and all(terms))
        require(native < lo < hi < native + F(base - 1, (cutoff + 1) * base**cutoff))
    for d in range(5):
        k = 3**(d + 1) - 1
        scale = lcm(*range(1, k + 1))
        peak = max(sum(scale // j for j in range(first, k + 1, 2)) for first in (1, 2))
        require(peak <= k * factorial(k))
        for top in ((3**d,), (3**d, 2 * 3**d)):
            require(residue(sum(F(3**d * sign(j), j) for j in top), 3))
    for q in (5, 7, 19, 347):
        for j in range(3):
            n = q * 3**j
            require((F(1, n * 2**n) + F(2, 2 * n * 2**(2 * n))).denominator % 3)
            n = q * 5**j
            require((F(2, n * 3**n) + F(6, 3 * n * 3**(3 * n))).denominator % 5)
    for u, v, w in product((F(0), F(1, 7), F(6, 7)), repeat=3):
        state = frac(u + v + w)
        carry = floor(u + v + w)
        require(state - u == v + w - carry)
        require(state - u + frac(-state) - frac(-u) == int(u == 0) - int(state == 0))
    for types in product(range(2), repeat=6):
        word = tuple(bit for i in types for bit in (i, 1 - i))
        table = counts(word, 2)
        repeats = sum(i == j for i, j in zip(types, types[1:]))
        require(table[(0, 1)] + table[(1, 0)] == 6 + repeats)
        require(table[(0, 0)] + table[(1, 1)] == 5 - repeats)


def audit_order():
    for b in range(2, 6):
        indices = range(b)
        table = [[F((i + 3 * j + i * j) % 13, 11) for j in indices] for i in indices]
        rows = list(map(sum, table))
        cols = [sum(row[j] for row in table) for j in indices]
        mass = sum(rows)
        centered = [[table[i][j] - F(rows[i] + cols[j], b) + F(mass, b*b)
                     for j in indices] for i in indices]
        for i, j in product(indices, repeat=2):
            recovered = sum(centered[a][c] * (int(i == a) - int(i == b - 1))
                            * (int(j == c) - int(j == b - 1))
                            for a, c in product(range(b - 1), repeat=2))
            contrast = sum(table[a][c] * (int(a == i) - F(1, b)) * (int(c == j) - F(1, b))
                           for a, c in product(indices, repeat=2))
            require(recovered == contrast == centered[i][j])
    for width in range(2, 7):
        words = tuple(product(range(2), repeat=width))
        mass = {w: F((n**2 + n + 3) % 17, 19) for n, w in enumerate(words)}
        masks = range(1 << width)
        def character(mask, word):
            return sign(sum(d for j, d in enumerate(word) if mask >> j & 1))
        transform = [sum(mass[w] * character(mask, w) for w in words) for mask in masks]
        for w in words:
            left, right = mass[(0,) + w[1:]] + mass[(1,) + w[1:]], mass[w[:-1] + (0,)] + mass[w[:-1] + (1,)]
            middle = sum(mass[(i,) + w[1:-1] + (j,)] for i, j in product(range(2), repeat=2))
            anchored = sum(transform[mask] * character(mask, w) for mask in masks if mask & 1 and mask >> (width - 1))
            require(mass[w] == F(left + right, 2) - F(middle, 4) + F(anchored, 2**width))
    for multiplier, expected in ((1, [5, 1, 1, 5]), (13, [3, 3, 3, 3])):
        blocks = [digits(multiplier * i, 2, 12) for i in (63, 126)]
        for left, right in product(blocks, repeat=2):
            table = counts(left + right[:1], 2)
            require([table[p] for p in product(range(2), repeat=2)] == expected)
            require(sum(left) == 6)
            if multiplier == 13:
                require(not counts(left + right[:2], 3)[(1, 1, 1)])
    # Exact order-two de Bruijn seams and a finite-order power-radix counterexample.
    blocks = ((1, 1, 0, 0), (1, 0, 0, 1))
    for a, b in product(blocks, repeat=2):
        require(len(counts(a + b[:1], 2)) == 4)
        require(not counts(a + b[:2], 3)[(0, 0, 0)])
    require(set(cyclic((0, 0, 1, 1), 2).values()) == {1})
    require(set((0, 3)) != set(range(4)))  # Aligned base-four digits of repeating 0011.
    for n, width in product(range(7), range(1, 5)):
        x, p, r, q = F(-7, 19), -13, 3, 5
        z = (p * x + r) * F(1, q)
        A = floor(2**n * x)
        carry = (p * A + 2**n * r) % q
        B = 2**width
        W = floor(B * frac(2**n * x))
        nxt = (B * carry + p * W) % q
        eta = floor(F(carry + p * frac(2**n * x), q))
        eta_next = floor(F(nxt + p * frac(B * 2**n * x), q))
        require(floor(B * frac(2**n * z)) == (B * carry + p * W) // q + eta_next - B * eta)


def slice_density(widths, x):
    degree = len(widths) - 1
    return F(sum(sign(sum(mask)) * max(0, x - sum(a for a, on in zip(widths, mask) if on))**degree
                 for mask in product(range(2), repeat=len(widths))), factorial(degree) * prod(widths))


def slice_samples(base, widths, u):
    return [sum(slice_density(widths, r + u + base * lift)
                for lift in range(-1, 1 + sum(widths) // base)) for r in range(base)]


def audit_polynomials():
    for offsets in ((0, 1), (0, 2, 5), (1, 4, 6, 11), (0, 1, 2, 3)):
        d = len(offsets) - 1
        raw = [F(1, prod(t - s for s in offsets if s != t)) for t in offsets]
        common = lcm(*(x.denominator for x in raw))
        coefficients = [floor(x * common) for x in raw]
        require(gcd(*coefficients) == 1)
        require(all(sum(c * t**k for c, t in zip(coefficients, offsets)) == 0 for k in range(d)))
        require(sum(c * t**d for c, t in zip(coefficients, offsets)) == common)
    for b, widths in ((2, (1, 1)), (2, (3, 5, 2)), (3, (1, 3, 3, 1)), (3, (1, 2, 2, 1)),
                      (4, (1, 4, 5)), (4, (1, 2, 3))):
        for u in (F(1, 7), F(3, 11), F(7, 8)):
            values = slice_samples(b, widths, u)
            require(sum(values) == 1)
            require((len(set(values)) == 1) == any(a % b == 0 for a in widths))
    require(slice_samples(2, (1, 1), F(1, 2)) == [F(1, 2)] * 2)
    for prime, degree in ((2, 2), (2, 4), (3, 3), (3, 9), (5, 5)):
        require(all(comb(degree, k) % prime == 0 for k in range(1, degree)))
        require(2 * (degree // 2) <= degree)
    for a, b in product(range(-5, 6), repeat=2):
        h = (-a, 3 * a - b, 3 * (b - a), a - 3 * b, b)
        require(all(sum(c * i**k for i, c in enumerate(h)) == 0 for k in range(3)))
        if a == b:
            require(h == tuple(a * i for i in (-1, 2, 0, -2, 1)))
        else:
            require(h[2] and h[2] % 3 == 0)
    require(2 * 113**2 < 162**2)  # Exact strict sign of the cubic witness at delta=1/sqrt(2).
    for v in (F(8, 7), F(3, 2), F(13, 7)):
        mass = F(slice_density((1, 2, 2, 1), v) + slice_density((1, 2, 2, 1), v + 3), 81)
        require(mass == F(13 - 9*v + 3*v*v, 1944))


def lambert_prefix(base, exponents):
    modulus = base**exponents[-1]
    return 1 + sum((modulus - 1) // (base**a - 1) for a in exponents[:-1])


def reflected_tail(base, exponents, level, width):
    modulus = base**width
    # Sum the nonconstant terms of each reflected geometric row.
    return (level + sum(base**i for a in exponents if a < width for i in range(a, width, a))) % modulus


def saved_lambert_table(base, ratio, width, depth):
    lengths = [ratio**k for k in range(1, depth + 1)]
    seed = next(k for k, a in enumerate(lengths, 1) if a >= width + k + 1)
    prefix = digits(lambert_prefix(base, lengths[:seed]), base, lengths[seed - 1])
    head = prefix[:width - 1]
    table = Counter({word: count * (lengths[-1] // lengths[seed - 1])
                     for word, count in cyclic(prefix, width).items()})
    for level in range(seed, depth):
        tail = reflected_tail(base, lengths, level, level + width)
        trailing = strip(tail + 1, base)[1]
        require(trailing <= level)
        changed = trailing + width
        before = tail % base**changed
        old = counts(digits(before, base, changed) + head, width)
        new = counts(digits(before + 1, base, changed) + head, width)
        weight = lengths[-1] // lengths[level]
        table.subtract({w: n * weight for w, n in old.items()})
        table.update({w: n * weight for w, n in new.items()})
    require(all(value >= 0 for value in table.values()) and sum(table.values()) == lengths[-1])
    return +table, lengths[-1]


def audit_lambert():
    for base, chain in product((2, 3, 10), ((2, 4, 8, 16, 32), (3, 9, 36, 72, 144), (2, 100, 200, 400))):
        for k, a in enumerate(chain, 1):
            w = lambert_prefix(base, chain[:k])
            B = base**a
            require(w == k + sum(base**i for height in chain[:k] for i in range(height, a, height)))
            lo = sum(F(1, base**j - 1) for j in chain[:k])
            hi = lo + F(2, base**(2*a) - 1)
            require(certified_floor(lo, hi, B) == w)
            if k < len(chain):
                next_word = lambert_prefix(base, chain[:k + 1])
                ratio = chain[k] // a
                require(next_word == sum(w * B**i for i in range(ratio)) + 1)
                require(next_word % B == w + 1 < B)
                old = digits(w, base, a)
                actual = digits(next_word, base, chain[k])
                trailing = strip(w + 1, base)[1]
                require(trailing <= k)
                for width in range(1, min(5, a - trailing + 1)):
                    changed = trailing + width
                    before = old[-changed:]
                    after = digits(w + 1, base, a)[-changed:]
                    correction = counts(after + old[:width - 1], width)
                    correction.subtract(counts(before + old[:width - 1], width))
                    expected = Counter({word: count * ratio for word, count in cyclic(old, width).items()})
                    expected.update(correction)
                    require(+expected == cyclic(actual, width))
    require(floor(2 * sum(F(1, 2**a - 1) for a in (1, 2, 4))) == 2)
    fermat = sum(F(1, 2**(2**k) + 1) for k in range(7))
    reciprocal = sum(F(1, 2**(2**k) - 1) for k in range(1, 7))
    require(fermat + reciprocal == 1 - F(2, 2**128 - 1))
    table, length = saved_lambert_table(2, 2, 1, 80)
    ones = F(table[(1,)], length)
    error = F(2 * 82, 2**80)
    require(F(53701074643456627, 10**17) < ones - error < ones + error < F(53701074643456628, 10**17))
    # Sparse grid discrepancy, evaluated by the two edges of each support cylinder.
    expected = (
        (2, 2, 11518, 211806683357029269532497753, 211806683357029269532497755),
        (3, 2, 11662, 374715324615749501953192917, 374715324615749501953192918),
        (2, 3, 11815, 363157361649048093979959275, 363157361649048093979959276),
        (4, 2, 11707, 476795557946443100172423594, 476795557946443100172423595),
        (10, 2, 11810, 684401761380444689521298087, 684401761380444689521298088),
    )
    for base, ratio, support, low, high in expected:
        width, depth = 120, 105
        table, length = saved_lambert_table(base, ratio, width, depth)
        require(len(table) == support)
        grid = base**width
        lower = upper = running = 0
        for word, count in sorted(table.items()):
            node = sum(digit * base**(width - 1 - i) for i, digit in enumerate(word))
            lower = min(lower, running * grid - node * length)
            running += count
            upper = max(upper, running * grid - (node + 1) * length)
        span = F(upper - lower, length * grid)
        error = F(4 * (depth + width + 1), 2**depth)
        require(F(low, 10**27) <= span - error <= span + error + F(2, grid) <= F(high, 10**27))


def audit_taylor_transition():
    heads = taylor_heads(2150)
    lo, hi = log_box(heads)
    c, denominator, last = 0, 1, 1
    reference = passed = 0
    for j in range(2, 2050):
        k = j.bit_length() - 1
        m = j - k
        if j > 2:
            c *= 2
            if m != last:
                require(m == last + 1)
                odd, v = strip(m, 2)
                updated = lcm(denominator, odd)
                c = c * (updated // denominator) + 2**(j - m - v) * (updated // odd)
                denominator = updated
            c %= denominator
        require(frac(heads[m] * 2**j) == F(c, denominator))
        last = m
        low_tail = F(2**k, m + 1) - F(2**k, (m + 1)**2)
        high_tail = F(2**k, m + 1)
        require(low_tail <= (lo - heads[m]) * 2**j < (hi - heads[m]) * 2**j <= high_tail)
        low, high = F(c, denominator) + low_tail, F(c, denominator) + high_tail
        guard = floor(low) == floor(high) and F(1, 4) <= frac(low) <= frac(high) < F(3, 4)
        true = certified_floor(lo, hi, 2**(j + 2)) % 4 in (1, 2)
        require(not guard or true)
        reference += true
        passed += guard
    require((passed, reference) == (1044, 1049))


def quotient_by_monic(poly, divisor):
    degree = len(divisor) - 1
    require(divisor[-1] == 1)
    remainder = list(poly)
    quotient = [0] * (len(poly) - degree)
    for i in range(len(quotient) - 1, -1, -1):
        quotient[i] = remainder[i + degree]
        for j, coefficient in enumerate(divisor):
            remainder[i + j] -= quotient[i] * coefficient
    return quotient, remainder[:degree]


def shifted_legendre(n):
    # Differentiate the expansion of (s^2-s)^n exactly n times and divide by n!.
    return [sign(n - j) * comb(n, j) * comb(n + j, n) for j in range(n + 1)]


def legendre_log(n, u, w):
    d = w - u
    row, remainder = quotient_by_monic([d**n * c for c in shifted_legendre(n)], [F(u, d), 1])
    return -sum(F(c, i + 1) for i, c in enumerate(row)) * F(1, remainder[0])


def integral_box(ratio, factor, terms=240):
    """Enclose the integral of factor/(1-ratio*t*t) on [0,1]."""
    total = sum(F(factor * ratio**i, 2*i + 1) for i in range(terms))
    tail = F(factor * ratio**terms, 2*terms + 1)
    if ratio < 0:
        return min(total, total + tail), max(total, total + tail)
    return total, total + F(tail, 1 - ratio)


def guarded_words(section, box):
    q, clearing = strip(section.denominator, 2)
    width = (2*q - 1).bit_length()
    epsilon = max(abs(endpoint - section) for endpoint in box)
    words = set()
    for n in range(clearing, clearing + q.bit_length()):
        if 4*q*epsilon*2**n > 1:
            break
        w = certified_floor(*box, 2**(n + width)) % 2**width
        require(w not in words and (2**width - 1 - w) not in words)
        words.add(w)
    return len(words)


def audit_classical():
    audit_taylor_transition()
    ln_lo, ln_hi = log_box(taylor_heads(520))
    approximation = F(9, 13)
    require(certified_floor(ln_lo, ln_hi, 512) == floor(512 * approximation))
    require(certified_floor(ln_lo, ln_hi, 1024) != floor(1024 * approximation))
    require(isqrt(2 * 16**2) - 16 == floor(F(32, 5)))
    require(isqrt(2 * 32**2) - 32 != floor(F(64, 5)))
    bc24_box = integral_box(F(-1, 3), F(2, 3))
    atan_boxes = [integral_box(F(-1, c*c), F(1, c)) for c in (2, 3)]
    pi_box = tuple(4 * sum(endpoints) for endpoints in zip(*atan_boxes))
    guarded = Counter()
    for p in primes(47)[2:]:
        for u, w in ((1, 2), (2, 3), (4, 5)):
            if (u + w) % p == 0:
                continue
            S = legendre_log(p, u, w)
            require(strip(S.denominator, p)[1] == 1)
            require(residue(p * S, p) == residue(F(2 * (w - u), u + w), p))
        row, (A, B) = quotient_by_monic(shifted_legendre(p + 1), [1, -1, 1])
        require(B == 0)
        bc24_section = -sum(F(c, i + 1) for i, c in enumerate(row)) * F(1, 2 * A)
        require(strip(bc24_section.denominator, p)[1] == 1)
        require(residue(p * bc24_section, p) == residue(F(2 if p % 6 == 1 else -2, 3), p))
        n = (p + 1) // 2
        # Rodrigues' coefficient of t**(2j), scaled by 4**n.
        poly = [sign(n - j) * comb(2*n, n - j) * comb(2*n + 2*j, 2*n) for j in range(n + 1)]
        values = []
        for c, m in ((2, 1), (3, 2), (-4, -2), (-9, -3)):
            row, (A,) = quotient_by_monic(poly, [-c, 1])
            S = F(m, A) * sum(F(coeff, 2*j + 1) for j, coeff in enumerate(row))
            require(strip(S.denominator, p)[1] == 1)
            require(residue(p * S, p) == m * pow(c, -n, p) % p)
            values.append(S)
        if p % 8 == 7:
            require(residue(4 * p * sum(values[-2:]), p) == residue(F(-10, 3), p))
            require(residue(p * (legendre_log(p, 1, 2) + legendre_log(p, 2, 3)), p) == residue(F(16, 15), p))
            require(residue(p * (3 * legendre_log(p, 1, 2) + legendre_log(p, 4, 5)), p) == residue(F(20, 9), p))
            require(pow(2, (p - 1) // 2, p) == 1)
            guarded['ln2'] += guarded_words(legendre_log(p, 1, 2), (ln_lo, ln_hi))
            guarded['BC24'] += guarded_words(bc24_section, bc24_box)
            guarded['atan(1/3)'] += guarded_words(values[-1], atan_boxes[-1])
            pi_section = 4 * sum(values[-2:])
            # Check target agreement only where the denominator/precision meet the guard.
            guarded['pi'] += guarded_words(pi_section, pi_box)
    require(all(guarded[name] > 0 for name in ('ln2', 'BC24', 'atan(1/3)')))
    old_d = old_e = 1
    for n in range(1, 33):
        coefs = [factorial(2*n - k) // (factorial(n - k) * factorial(k)) for k in range(n + 1)]
        d, e = sum(sign(k)*v for k, v in enumerate(coefs)), sum(coefs)
        require(d % 2 == e % 2 == gcd(d, e) == 1)
        require(e * old_d - d * old_e == 2 * sign(n - 1))
        old_d, old_e = d, e
        if n == 2:
            require(d == 7)
    require(e % 71 == 0)
    for r, c, sigma in ((2, 5, -1), (3, 6, 1)):
        a, b = [1, 3 if r == 2 else 5], [F(0), F(c)]
        for n in range(1, 24):
            t = 11*n*n + 11*n + 3 if r == 2 else (2*n + 1) * (17*n*n + 17*n + 5)
            a.append(F(t*a[-1] - sigma*n**r*a[-2], (n + 1)**r))
            b.append(F(t*b[-1] - sigma*n**r*b[-2], (n + 1)**r))
            require(a[-1].denominator == 1)
            require(b[-1]*a[-2] - a[-1]*b[-2] == F(c*sigma**n, (n + 1)**r))
        for p in (7, 23):
            require(strip(F(b[p], a[p]).denominator, p)[1] >= r)
    f = []
    d, partial = 1, F(1)
    for n in range(1, 8):
        f.append(d + 1)
        d *= f[-1]
        partial += F(sign(n), d)
        require(partial.denominator == prod(f[-1::-2]))
    for D, t in ((2, 1), (5, 2)):
        a, b = 1, 0
        for n in range(1, 40):
            a, b = t*a + D*b, a + t*b
            require(a*a - D*b*b == sign(n) and gcd(a, b) == 1)
            if n % 2:
                require(b % 2)
            if D == 2:
                require(strip(b, 2)[1] == strip(n, 2)[1])
                require(n % 6 != 0 or b % 7 == 0)
    # A local smooth-head budget and the two discontinuity orbits in D2.
    for p, b in ((3, 2), (5, 3)):
        smooth_modulus = lcm(*(m for m in range(1, 120) if gcd(m, b*p) == 1 and strip(strip(m, 7)[0], 11)[0] == 1))
        for m in (1, 7, 11, 49, 77):
            require(smooth_modulus % m == 0)
        require(all(gcd(strip(m, p)[0], p) == 1 for m in range(1, 120)))
    for seam in (F(1, 4), F(3, 4)):
        require(frac(2*seam) == F(1, 2) and frac(4*seam) == 0)
    for r in range(1, 100):
        x = F(r, 100)
        if F(1, 4) <= x < F(3, 4):
            require(distance(x - frac(2*x)) >= F(1, 4))


def multiplicative_order(d):
    require(gcd(2, d) == 1)
    residue, order = 2 % d, 1
    while residue != 1:
        residue = 2 * residue % d
        order += 1
    return order


def theta_table(d, factor):
    require(d == 5 * factor)
    require(all(factor % p for p in range(2, isqrt(factor) + 1)))
    order = multiplicative_order(d)
    local = multiplicative_order(factor)
    require(order == lcm(4, local) and local % 2 and local % 5 == 0)
    half = order // 2
    require(200_000 < half <= 250_000)
    # Stream the forcing as successive multiplicative ratios rather than storing powers.
    occurrences, zeros = Counter(), [0, 0]
    head, forcing = d - 1, 2
    ratio = -pow(2, -1, d) % d
    inverse_four = pow(4, -1, d)
    for n in range(half):
        head = (head + forcing) % d
        forcing = forcing * ratio % d
        ratio = ratio * inverse_four % d
        if head:
            occurrences[head] += 1
        else:
            zeros[1 - n % 2] += 1
    require(head == d - 1)
    unvisited = bytearray(b'\x01') * d
    bins = [zeros[0] * order, 0, 0, 0, 0, 0, 0, zeros[1] * order]
    for first in range(1, d):
        if not unvisited[first]:
            continue
        r, mass, histogram = first, 0, [0] * 8
        while unvisited[r]:
            unvisited[r] = 0
            mass += occurrences[r]
            histogram[8*r // d] += 1
            r = 2*r % d
        length = sum(histogram)
        require(r == first and order % length == 0)
        for i, n in enumerate(histogram):
            bins[i] += n * mass * (order // length)
    sites = order * half
    words = {str(k): [sum(bins[i:i + (8 >> k)]) for i in range(0, 8, 8 >> k)] for k in (1, 2, 3)}
    require(sum(bins) == sites and bins == bins[::-1])
    require(words['1'] == [sites // 2] * 2 and len(set(words['2'])) != 1)
    return dict(d=d, factorization=[5, factor], local_orders=[4, local], radix_order=order,
                half_period=half, half_period_drift=0, order_ceiling=3, exact_normality_order=1,
                oriented_sites=sites, oriented_zero_rows=zeros, word_counts=words)


def read(path):
    return ROOT.joinpath(path).read_text(encoding='utf-8')


def assigned_values(path):
    return {node.targets[0].id: node.value for node in ast.parse(read(path)).body
            if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name)}


def audit_engine():
    discovery = assigned_values('scripts/arithmetic_engine/discovery.py')
    adapters = assigned_values('scripts/arithmetic_engine/math_adapters.py')
    phase45 = assigned_values('scripts/arithmetic_engine/phase45_adapters.py')
    phase46 = assigned_values('scripts/arithmetic_engine/phase46_occurrence.py')
    scopes = {name: {ast.literal_eval(key) for key in values.keys} for name, values in (
        ('PHASE42_SCOPE', discovery['PHASE42_SCOPE']), ('PHASE43_ADAPTERS', adapters['PHASE43_ADAPTERS']),
        ('PHASE44_ADAPTERS', discovery['PHASE44_ADAPTERS']),
        ('PHASE45_ADAPTERS', phase45['PHASE45_ADAPTERS']),
        ('PHASE46_ADAPTERS', phase46['PHASE46_ADAPTERS']))}
    names = set()
    for key, value in zip(adapters['CHECKERS'].keys, adapters['CHECKERS'].values):
        if key is None:
            names.update(scopes[value.generators[0].iter.id if isinstance(value.generators[0].iter, ast.Name)
                                else value.generators[0].iter.func.value.id])
        else:
            names.add(ast.literal_eval(adapters[key.id] if isinstance(key, ast.Name) else key))
    capability_keys = {ast.literal_eval(adapters[key.id] if isinstance(key, ast.Name) else key)
                       for key in adapters['CAPABILITIES'].keys} | set.union(*scopes.values())
    # Project the current registry back to the Phase 44 and Phase 45 scopes that this audit was written for.
    phase45_names = names - scopes['PHASE46_ADAPTERS']
    phase45_caps = capability_keys - scopes['PHASE46_ADAPTERS']
    phase44_names = phase45_names - scopes['PHASE45_ADAPTERS']
    phase44_caps = phase45_caps - scopes['PHASE45_ADAPTERS']
    require(len(phase44_names) == 34 and phase44_caps - phase44_names == {'approximation-family'})
    require(len(phase44_caps) == 35 and phase44_names <= phase44_caps)
    require(len(scopes['PHASE45_ADAPTERS']) == 6 and len(phase45_names) == 40 and len(phase45_caps) == 41)
    require(phase45_caps - phase45_names == {'approximation-family'} and phase45_names <= phase45_caps)
    # Current registry: the five Phase 46 occurrence adapters extend the Phase 45 scope.
    require(len(scopes['PHASE46_ADAPTERS']) == 5 and scopes['PHASE46_ADAPTERS'].isdisjoint(phase45_caps))
    require(len(names) == 45 and len(capability_keys) == 46)
    require(capability_keys - names == {'approximation-family'} and names <= capability_keys)
    def reject_inexact(token):
        raise ValueError(f'inexact scalar in receipt: {token}')
    receipt = json.loads(read('notes/phase44/theta-extension-receipt.json'),
                         parse_float=reject_inexact, parse_constant=reject_inexact)
    require(receipt == dict(theorem_ids=['GF-290'], table_evidence='Finite certificate', order_evidence='Paper proof',
                           cases=[theta_table(1_001_155, 200_231), theta_table(1_001_755, 200_351)]))
    handoff = read('notes/phase44/computational-research-handoff.md')
    require('2,048 of 2,048' in handoff and '2,046' in handoff)
    require('domain_enumerated_unevaluated' in handoff and 'targeted retry at 250,000' in handoff)
    verification = read('notes/phase44/verification.md')
    require('340/340 fresh checks PASS' in verification and '558/558 tests OK' in verification)
    earlier = read('notes/phase44/dependency-aware-verification.md')
    require(earlier.count('| 338 | 0 |') == 2)


def main():
    for section, audit in enumerate((audit_balance, audit_families, audit_order, audit_polynomials,
                                     audit_lambert, audit_classical, audit_engine), 1):
        audit()
        print(f'PASS section 3.{section} {audit.__name__.removeprefix("audit_")}')
    print('All seven finite audit replays passed.')


if __name__ == '__main__':
    main()
