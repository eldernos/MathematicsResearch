"""Exact certificates for Phase 44, Tracks G, H and J."""

from argparse import ArgumentParser, BooleanOptionalAction
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from math import comb, gcd, isqrt, lcm

from phase44_classical_intrinsic_sol import check_arithmetic_source, power as exact_power


def order(b, d):
    if d == 1:
        return 1
    assert gcd(b, d) == 1
    residue, length = b % d, 1
    while residue != 1:
        residue, length = b * residue % d, length + 1
    return length


def valuation(n, p):
    assert n > 0
    exponent = 0
    while n % p == 0:
        n //= p
        exponent += 1
    return exponent


def is_prime(p):
    return p >= 2 and all(p % k for k in range(2, isqrt(p) + 1))


def cyclic_words(digits, b, width):
    extension = (digits * (1 + (width - 1) // len(digits)))[:width - 1]
    return windows(digits + extension, b, width)


def windows(digits, b, width):
    words = Counter()
    value = 0
    for digit in digits[:width - 1]:
        value = b * value + digit
    modulus = exact_power(b, width)
    for digit in digits[width - 1:]:
        value = (b * value + digit) % modulus
        words[value] += 1
    return words


def verify_clocks():
    # In Q[x]/(2*x^3-1), the slow race wins with probability x/2.
    half = Q(1, 2)
    positive = (Q(1, 3), (1 - Q(1, 3)) * half, Q(0))
    f0 = ((1 + positive[0]) * Q(1, 3), positive[1] * Q(1, 3), Q(0))
    assert f0 == (Q(4, 9), Q(1, 9), Q(0))
    # The affine map and its inverse carry the basis 1, x, x^2 onto
    # the span of 1, f0, f0^2. Reduce the primitive polynomial explicitly.
    inverse = (9 * f0[0] - 4, 9 * f0[1], 9 * f0[2])
    assert inverse == (0, 1, 0)
    polynomial = [Q(0)] * 4
    for exponent, coefficient in enumerate((-43, 288, -648, 486)):
        for i in range(exponent + 1):
            polynomial[i] += coefficient * comb(exponent, i) * exact_power(f0[0], exponent - i) * exact_power(f0[1], i)
    assert polynomial[:3] == [-polynomial[3] * half, 0, 0]
    assert 2 * half == 1 and gcd(43, 288, 648, 486) == 1
    for width in range(1, 10):
        B = exact_power(2, width)
        bins = Counter((B * v) // 3 for v in (1, 2))
        assert bins[0] == (width == 1) and bins[B - 1] == (width == 1)
        assert sum(bins.values()) == 2
        # Uniform higher head increment for both phases of n^4 mod ord_3(2).
        assert all(exact_power(2, exact_power(n, 4), 3) * exact_power(2, -exact_power(n, 4), 3) % 3 == 1
                   for n in range(6))
    for a in range(2, 8):
        for u in range(1, a):
            plus = [3 * exact_power(a*n, 2) + 2 * a*n for n in range(21)]
            minus = [3 * exact_power(a*n+u, 2) + 2 * (a*n+u) for n in range(20)]
            assert all(x < y < z for x, y, z in zip(plus, minus, plus[1:]))
            # Leading n coefficient in each gap gives its contribution
            # after division by the common quadratic prefix scale.
            assert (minus[1]-plus[1]) - (minus[0]-plus[0]) == 6*a*u
            assert (plus[2]-plus[1]) - (plus[1]-plus[0]) == 6*a*a
    print("G1/G5 mixed cubic frequency and signed gap identities")


def theta_period(d):
    o = order(2, d)
    if o % 2:
        return 2 * o
    half = o // 2
    return half if exact_power(-1, half) * exact_power(2, -half*half, d) % d == 1 else o


def theta_drift(d, period):
    return sum(2 * exact_power(-1, n) * exact_power(2, -n * n, d) for n in range(period)) % d


def theta_core(factors):
    retained = []
    for p, a in sorted(factors, reverse=True):
        other = max((valuation(order(2, q), p) for q, _ in retained), default=0)
        exponent = a if order(2, p) % 2 or (p == 3 and a >= 2) else min(a, other)
        if exponent:
            retained.append((p, exponent))
    return sorted(retained)


def theta_counts(d, o, width):
    period = o // 2
    assert theta_drift(d, period) == 0
    counts = [0] * (exact_power(2, width))
    h = -1
    for n in range(period):
        h = (h + 2 * exact_power(-1, n) * exact_power(2, -n * n, d)) % d
        if not h:
            counts[-1 if n % 2 == 0 else 0] += o
            continue
        v = h
        for _ in range(o):
            counts[(exact_power(2, width) * v) // d] += 1
            v = 2 * v % d
        assert v == h
    return counts


def verify_theta():
    for p, cap in ((3, 7), (5, 4), (7, 3), (13, 3), (17, 3), (31, 2)):
        for a in range(1, cap + 1):
            d = exact_power(p, a)
            period = theta_period(d)
            for copies in (1, 2, p):
                length = copies * period
                capped = a if order(2, p) % 2 or (p == 3 and a >= 2) else min(a, valuation(length, p))
                assert gcd(d, theta_drift(d, length)) == exact_power(p, capped)
    assert theta_core([(5, 8), (71, 1), (463, 1), (13, 3), (17, 4)]) == [
        (5, 1), (71, 1), (463, 1)]
    assert theta_core([(3, 4), (5, 7), (13, 2), (17, 1)]) == [(3, 4)]
    assert theta_core([(3, 1), (11, 4), (463, 1)]) == [(3, 1), (11, 1), (463, 1)]
    for factors in (((3, 1), (5, 2), (71, 1)), ((5, 2), (7, 1), (13, 1)),
                    ((3, 3), (5, 2), (17, 1)), ((5, 1), (7, 1), (31, 1)),
                    ((3, 1), (7, 1))):
        d = 1
        expected = 1
        for p, a in factors:
            d *= exact_power(p, a)
        for p, a in theta_core(factors):
            expected *= exact_power(p, a)
        while d > 1:
            reduced = gcd(d, theta_drift(d, theta_period(d)))
            if reduced == d:
                break
            d = reduced
        assert d == expected
    assert theta_counts(164365, 4620, 3) == [
        1334385, 1333665, 1334385, 1333665, 1333665, 1334385, 1333665, 1334385]
    print("G2 exact local drift and order-two core replay")


def unit_histogram(b, p, a, width, stride=1, residue=0):
    d = stride * exact_power(p, a)
    return Counter((exact_power(b, width) * v) // d
                   for v in range(residue, d, stride) if v % p)


def verify_euler():
    for b, p, a, width in ((2, 5, 3, 2), (2, 13, 2, 2), (3, 7, 2, 1), (3, 163, 1, 4)):
        d = exact_power(p, a)
        phi = d - d // p
        assert order(b, d) == phi
        assert unit_histogram(b, p, a, width) == dict.fromkeys(range(exact_power(b, width)), phi // exact_power(b, width))
    for b, d in ((2, 13), (2, 125), (3, 7), (3, 14)):
        L = 2 * lcm(d, order(b, d))
        for degree in (0, 1, 2, 5, 11):
            def term(e):
                return exact_power(e, degree, d) * exact_power(b, -e, d)

            triangular = sum((1 if n % 2 == 0 else -1) * (2*n + 1) * term(n*(n + 1)//2)
                             for n in range(L))
            pentagonal = sum((1 if n % 2 == 0 else -1) * term(n*(3*n - 1)//2)
                             for n in range(1 - L, L + 1))
            assert triangular % d == pentagonal % d == 0
    print("G3–G5 Euler residue laws and zero-row replays")


def prefix(b, c, level, modulus=None):
    value = 1
    for j in range(1, level):
        if modulus is None:
            base = exact_power(b, exact_power(c, j))
            value = 1 + value * sum(exact_power(base, i) for i in range(c))
        else:
            base = exact_power(b, exact_power(c, j), modulus)
            value = (1 + value * sum(exact_power(base, i, modulus) for i in range(c))) % modulus
    return value


def digits(n, b, width):
    result = []
    for _ in range(width):
        n, digit = divmod(n, b)
        result.append(digit)
    assert n == 0
    return result[::-1]


def increment_histogram(b, c, start, stop, width):
    length = exact_power(c, start)
    word = digits(prefix(b, c, start), b, length)
    counts = cyclic_words(word, b, width)
    beginning = word[:width - 1]
    for j in range(start, stop):
        v = prefix(b, c, j, exact_power(b, j + 1))
        t = valuation(v + 1, b)
        span = t + width
        assert span <= exact_power(c, j) and t <= j and width <= length
        suffix = prefix(b, c, j, exact_power(b, span))
        removed = windows(digits(suffix, b, span) + beginning, b, width)
        added = windows(digits(suffix + 1, b, span) + beginning, b, width)
        counts = Counter({key: c * value for key, value in counts.items()})
        counts.update(added)
        counts.subtract(removed)
        assert all(n >= 0 for n in counts.values())
        counts = +counts
    assert sum(counts.values()) == exact_power(c, stop)
    return counts


def grid_discrepancy(counts, size, B):
    cumulative = low = high = 0
    for w, count in sorted(counts.items()):
        low = min(low, B * cumulative - size * w)
        cumulative += count
        high = max(high, B * cumulative - size * (w + 1))
    assert cumulative == size
    return Q(high - low, B * size)


def verify_increment():
    for b, c in ((2, 2), (2, 3), (3, 2), (5, 3)):
        for width in (1, 3, 5, 7):
            counts = increment_histogram(b, c, 4, 7, width)
            assert counts == cyclic_words(digits(prefix(b, c, 7), b, exact_power(c, 7)), b, width)
        for U in (b, b*b, exact_power(b, c)):
            ratio = sum((c - 1 - i) * exact_power(U, i) for i in range(c - 1))
            ratio = Q(ratio, sum(exact_power(U, i) for i in range(c)))
            assert ratio == Q(1, U - 1) - Q(c, exact_power(U, c) - 1)
    # Each numerator affine map sends the d lifts to g copies of d/g lifts,
    # including when the translation has nonzero phase modulo g.
    for d, a, offset in ((15, 6, 2), (9, -3, 1), (21, 10, 3), (5, 15, 1)):
        g = gcd(a, d)
        x = Q(7, 19)
        for n in range(6):
            actual = Counter((Q(a, d) * (j + x) + Q(offset * exact_power(2, n), d)) % 1 for j in range(d))
            phase = (Q(a, g) * x + Q(offset * exact_power(2, n), g)) % 1
            expected = Counter({Q(g, d) * (k + phase): g for k in range(d // g)})
            assert actual == expected
    # Two different radices and coprime levels give product cyclic counts.
    first = digits(prefix(2, 2, 3), 2, 8)
    second = digits(prefix(5, 3, 2), 5, 9)
    f = Counter(first)
    s = Counter(second)
    assert Counter((first[n % 8], second[(n+1) % 9]) for n in range(72)) == {
        (a, b): x*y for a, x in f.items() for b, y in s.items()
    }
    width = stop = 100
    counts = increment_histogram(2, 2, 7, stop, width)
    grid = grid_discrepancy(counts, exact_power(2, stop), exact_power(2, width))
    radius = Q(width + stop + 1, exact_power(2, stop))
    lo, hi = grid - radius, grid + radius + Q(2, exact_power(2, width))
    scale = exact_power(10, 24)
    outward = lo * scale // 1, -((-hi * scale) // 1)
    assert outward == (211806683357029269532497, 211806683357029269532498)
    print("H1 discrepancy in units of 10^-24:", *outward)


def verify_substitution():
    subst = {0: [0, 0, 1, 1], 1: [0, 1, 0, 1]}
    word = [0]
    for _ in range(6):
        word = [digit for letter in word for digit in subst[letter]]
    assert cyclic_words(word, 2, 2) == {k: len(word) * weight // 8
                                        for k, weight in enumerate((1, 3, 3, 1))}
    m, M = [0], [1]
    for _ in range(5):
        m = [digit for letter in m for digit in subst[letter]]
        M = [1, 1] + [digit for letter in M for digit in subst[letter]]
    assert m[:32] == list(min(tuple(word[n:n + 32]) for n in range(len(word) - 31)))
    assert M[:32] == list(max(tuple(word[n:n + 32]) for n in range(len(word) - 31)))
    for j in range(3, 20):
        level = 0
        while exact_power(4, level) < j:
            level += 1
        assert 3 * exact_power(4, j - 1) >= 8 * exact_power(4, level)
    print("H2 substitution frequencies and extremal prefixes")


def verify_kempner():
    b = 3
    for p, c, width, lift in ((163, 2, 4, 10596), (487, 8, 5, 86687)):
        assert is_prime(p) and order(b, p) == p - 1 and exact_power(b, p - 1, p*p) == lift
        n, h = 1, 0
        seen = set()
        while (n, h) not in seen:
            seen.add((n, h))
            h = (h + exact_power(b, -n, p)) % p
            assert h != 0
            n = c * n % (p - 1)
        assert len(seen) == 55
        for a in (1, 2):
            for parity in (0, 1):
                counts = unit_histogram(b, p, a, width, stride=2, residue=parity)
                assert counts == dict.fromkeys(range(exact_power(b, width)), 2 * exact_power(p, a - 1))
                counts = unit_histogram(b, p, a, width + 1, stride=2, residue=parity)
                assert len(set(counts.get(i, 0) for i in range(exact_power(b, width + 1)))) > 1
    assert gcd(5, 486) == 1
    assert unit_histogram(243, 487, 1, 1, 2, 1) == dict.fromkeys(range(243), 2)
    print("H3 composite single-clock unit fibers in radices 3 and 243")


def partial_sums(values):
    sums = [0]
    for value in values:
        sums.append(sums[-1] + value)
    return sums


def stern(n):
    s = [0, 1]
    for j in range(2, n):
        s.append(s[j//2] + (s[j//2 + 1] if j % 2 else 0))
    return s


def verify_recurrences():
    s = stern(1026)
    g = [exact_power(2, n.bit_count()) for n in range(1026)]
    S, G = partial_sums(s), partial_sums(g)
    for depth in range(1, 5):
        L = exact_power(2, depth)
        weights = [exact_power(-1, j) * (j + 1) for j in range(L)]
        a = partial_sums([w * s[L + j] - w * s[j] for j, w in enumerate(weights)])
        b = partial_sums([w * s[j] for j, w in enumerate(weights)])
        c = partial_sums([w * g[j] for j, w in enumerate(weights)])
        weighted_s = partial_sums([weights[j % L] * x for j, x in enumerate(s)])
        weighted_g = partial_sums([weights[j % L] * x for j, x in enumerate(g)])
        for n in range(1024):
            m, r = divmod(n, L)
            assert weighted_s[n] == ((a[-1] + b[-1]) * S[m] + (b[-1] + a[r]) * s[m] +
                                     b[r] * s[m + 1])
            assert weighted_g[n] == c[-1] * G[m] + c[r] * g[m]
    for e in range(6):
        for m in (1, 5, 7):
            d = m * exact_power(3, e)
            masses = []
            for r in range(d):
                t = valuation(gcd(r, exact_power(3, e)), 3)
                masses.append(Q(1, m * exact_power(2, e)) if t == e else
                              Q(1, m * exact_power(2, t + 2) * exact_power(3, e - 1 - t)))
            F = Q(0)
            low = high = Q(0)
            for r, mass in enumerate(masses):
                low = min(low, F - Q(r, d))
                F += mass
                high = max(high, F - Q(r, d))
            assert F == 1 and high - low == Q(1, m * exact_power(2, e))
            assert sum(masses[:(d + 1)//2]) == (1 + masses[0]) * Q(1, 2)
    assert order(2, 17) == 8 and gcd(1 + 2 * exact_power(2, -1, 17), 17) == 1
    for n in range(8):
        assert exact_power(n, 4, 8) == n % 2
    print("H4 weighted Stern/Gould and Gould discrepancy at all odd powers in the replay")


@cache
def mass(d, n):
    if n >= d:
        return exact_power(-1, d)
    if n == 0:
        return 0
    return sum(comb(d, j) * exact_power(2, d-j) * mass(d-j, 2*(n-j)) for j in range(n+1))


@cache
def mass_step(d, n, bit):
    return tuple((d-j, 2*(n-j)+bit, comb(d, j)*exact_power(2, d-j)) for j in range(n+1))


def advance(row, constant, bit, modulus):
    result = {}
    for (d, n), coefficient in row.items():
        for e, m, weight in mass_step(d, n, bit):
            if m >= e:
                constant += coefficient * weight * exact_power(-1, e)
            else:
                key = e, m
                result[key] = (result.get(key, 0) + coefficient * weight) % modulus
    return {key: value for key, value in result.items() if value}, constant % modulus


def descent_orbit(degree, p):
    first = (((degree, 1), 1),), 0
    seen = {first}
    pending = [first]
    while pending:
        row, constant = pending.pop()
        assert (constant + sum(coefficient * mass(d, n) for (d, n), coefficient in row)) % p
        for bit in (0, 1):
            next_row, next_constant = advance(dict(row), constant, bit, p)
            state = tuple(sorted(next_row.items())), next_constant
            if state not in seen:
                seen.add(state)
                pending.append(state)
    return len(seen)


def dyadic_partition(degree, precision):
    mask = (1 << precision) - 1
    weights = [tuple(comb(d, j) << (d-j) for j in range(d+1)) for d in range(degree+1)]

    @cache
    def endpoint(d, n):
        if n >= d:
            return exact_power(-1, d)
        if n == 0:
            return 0
        return sum(weights[d][j] * endpoint(d-j, 2*(n-j)) for j in range(n+1)) & mask

    @cache
    def kraft_bound(d, n):
        s = (d // (n+1)).bit_length() - 1
        return max(d-n, (s+2)*d - ((n+1) << (s+1)))

    def order_two(value):
        return (value & -value).bit_length() - 1 if value else precision

    pending = [({(degree, 1): 1}, 0, 0, 0)]
    leaves = []
    while pending:
        row, constant, offset, depth = pending.pop()
        value = (constant + sum(c * endpoint(d, n) for (d, n), c in row.items())) & mask
        loss = order_two(value)
        variation = min((order_two(c) + kraft_bound(d, n) for (d, n), c in row.items()),
                        default=precision)
        if loss < min(variation, precision):
            leaves.append((1 + Q(offset, exact_power(2, depth)), Q(1, exact_power(2, depth)), loss))
            continue
        assert variation < precision, (degree, offset, depth, loss)
        for bit in (0, 1):
            next_row = {}
            next_constant = constant
            for (d, n), coefficient in row.items():
                for j, weight in enumerate(weights[d][:n+1]):
                    e, m = d-j, 2*(n-j)+bit
                    term = coefficient * weight & mask
                    if not term:
                        continue
                    if m >= e:
                        next_constant += term if e % 2 == 0 else -term
                    else:
                        key = e, m
                        next_row[key] = (next_row.get(key, 0) + term) & mask
            next_row = {key: c for key, c in next_row.items()
                        if order_two(c) + kraft_bound(*key) < precision}
            pending.append((next_row, next_constant & mask, 2*offset + bit, depth + 1))
    cut = Q(1)
    for left, length, _ in sorted(leaves):
        assert cut == left
        cut += length
    assert cut == 2
    minimum = min(loss for _, _, loss in leaves)
    maximum = max(loss for _, _, loss in leaves)
    maximizers = [left for left, _, loss in leaves if loss == maximum]
    return len(leaves), minimum, maximum, maximizers


def verify_stoneham():
    for p, expected in ((616318177, 109562), (164511353, 147977)):
        assert is_prime(p) and descent_orbit(4, p) == expected
    for t in range(1, 22):
        U = exact_power(2, 3*t)
        d = U + 1
        residues = [exact_power(2, j, d) for j in range(6*t)]
        assert len(set(residues)) == 6*t and exact_power(2, 6*t, d) == 1
        assert sum(min(r, d-r) for r in residues) == 2 * (U - 1)
    print("J two closed degree-four descent orbits and reciprocal comparison barrier")


def verify_degree_256():
    assert dyadic_partition(256, 2050) == (582, 1801, 2049, [Q(2129, 2048)])
    print("J degree 256: 582 dyadic cells, loss 1801..2049, maximum at 2129/2048")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--degree-256", action=BooleanOptionalAction, default=True,
                        help="verify the degree-256 partition (enabled by default)")
    args = parser.parse_args()
    check_arithmetic_source(__file__, {
        "argparse": {"ArgumentParser", "BooleanOptionalAction"},
        "collections": {"Counter"},
        "functools": {"cache"},
        "phase44_classical_intrinsic_sol": {"check_arithmetic_source", "power"},
    })
    verify_clocks()
    verify_theta()
    verify_euler()
    verify_increment()
    verify_substitution()
    verify_kempner()
    verify_recurrences()
    verify_stoneham()
    if args.degree_256:
        verify_degree_256()
    else:
        print("J degree-256 partition skipped (--no-degree-256)")


if __name__ == "__main__":
    main()
