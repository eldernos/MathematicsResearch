#!/usr/bin/env python3
"""Exact finite certificates for Phase 38 Wave I, Track E Sol."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import isqrt


class Checks:
    def __init__(self):
        self.counts = Counter()

    def require(self, condition, label, *case):
        if not condition:
            raise AssertionError((label, *case))
        self.counts[label] += 1


def orbit(base, value, count):
    value %= 1
    points = []
    for _ in range(count):
        points.append(value)
        value = (base * value) % 1
    return points


def extreme_discrepancy(points):
    """Oscillation of the empirical CDF minus the identity, with one-sided limits."""
    points = sorted(points)
    count = len(points)
    upper = max(Q(i + 1, count) - point for i, point in enumerate(points))
    lower = min(Q(i, count) - point for i, point in enumerate(points))
    return max(0, upper) - min(0, lower)


def arc_cost(points):
    """Independent endpoint scan for shortest arc plus proportion of missed starts."""
    points = sorted(points)
    count = len(points)
    circular = points + [point + 1 for point in points]
    return min(
        circular[start + kept - 1] - circular[start] + Q(count - kept, count)
        for start in range(count)
        for kept in range(1, count + 1)
    )


@cache
def discrepancy(base, value, count):
    return extreme_discrepancy(orbit(base, value, count))


def deficit(base, value, count):
    return 1 - discrepancy(base, value % 1, count)


def floor(value):
    return value.numerator // value.denominator


def circle_distance(value):
    value %= 1
    return min(value, 1 - value)


def word(base, width, value):
    return floor(base**width * (value % 1))


def ceil_log(base, value):
    power, exponent = 1, 0
    while power < value:
        power *= base
        exponent += 1
    return exponent


def de_bruijn(base, width):
    """Euler tour of the radix word graph, written as a cyclic digit sequence."""
    vertices = base ** (width - 1)
    next_digit = [0] * vertices
    stack = [(0, None)]
    reversed_digits = []
    while stack:
        vertex, incoming = stack[-1]
        digit = next_digit[vertex]
        if digit < base:
            next_digit[vertex] += 1
            stack.append(((base * vertex + digit) % vertices, digit))
        else:
            stack.pop()
            if incoming is not None:
                reversed_digits.append(incoming)
    return list(reversed(reversed_digits))


def repeating_value(base, digits):
    numerator = 0
    for digit in digits:
        numerator = base * numerator + digit
    return Q(numerator, base ** len(digits) - 1)


def verify_translation(checks):
    for base in (2, 3, 5):
        values = sorted({Q(0), Q(1, base - 1), *(Q(i, 12) for i in range(12)),
                         Q(1, base**3), Q(-2, 7), Q(5, 19)})
        for count in (1, 2, 3, 5, 8, 13):
            for z in values:
                points = orbit(base, z, count)
                cost = deficit(base, z, count)
                checks.require(cost == arc_cost(points), "arc endpoint cost", base, z, count)
                checks.require(cost == abs(discrepancy(base, z, count) - 1),
                               "sharp equality at zero", base, z, count)
                checks.require(cost == deficit(base, -z, count),
                               "pseudometric symmetry", base, z, count)
                checks.require(discrepancy(base, Q(0), count) -
                               discrepancy(base, -z, count) == cost,
                               "sharp one-sided increase", base, z, count)
                if count >= 2:
                    fixed = ((base - 1) * z).denominator == 1
                    checks.require((cost == 0) == fixed, "finite kernel", base, z, count)
                for x in values:
                    a = discrepancy(base, x, count)
                    b = discrepancy(base, z, count)
                    c = discrepancy(base, (x + z) % 1, count)
                    checks.require(abs(c - a) <= cost, "SY-04 translation", base, x, z, count)
                    checks.require(max(0, a + b - 1) <= c <= 1 - abs(a - b),
                                   "addition polytope", base, x, z, count)
                    checks.require(1 - c <= deficit(base, x, count) + cost,
                                   "OP-05 triangle", base, x, z, count)

            remainder = Q(1, base + 1)
            terms = (Q(-5, 11), Q(1, base**3), Q(5, 11), Q(-2, base**5))
            y = Q(4, 9)
            head = sum(terms, Q(0))
            bound = sum(deficit(base, term, count) for term in terms)
            difference = abs(discrepancy(base, y + head + remainder, count) -
                             discrepancy(base, y, count))
            checks.require(difference <= deficit(base, head + remainder, count)
                           <= deficit(base, head, count) + deficit(base, remainder, count)
                           <= bound + deficit(base, remainder, count),
                           "finite grouped and termwise budget", base, count)

        separation = min(Q(2, base + 1), 1 - Q(2, base + 1))
        checks.require(deficit(base, Q(1, base + 1), 12) == min(Q(1, 2), separation),
                       "rational two-cycle separation", base)
        checks.require(deficit(base, Q(1, base - 1), 12) == 0,
                       "fixed rational separation", base)

    points = orbit(2, Q(1, 64), 6)
    gaps = [right - left for left, right in zip(points, points[1:] + [points[0] + 1])]
    full_cover = 1 - max(gaps)
    checks.require(full_cover == Q(31, 64) and arc_cost(points) <= Q(15, 64) + Q(1, 6)
                   < full_cover, "translation cost below full arc cover")


def verify_moving_cutoffs(checks):
    for base, orders in ((2, (4, 6, 8)), (3, (2, 3, 4)), (4, (2, 3))):
        for order in orders:
            digits = de_bruijn(base, order)
            period = len(digits)
            y = repeating_value(base, digits)
            count = 8 * period
            checks.require(set(word(base, order, point) for point in orbit(base, y, period))
                           == set(range(base**order)), "de Bruijn word grid", base, order)
            checks.require(discrepancy(base, y, count) <= Q(2, period),
                           "finite reference discrepancy", base, order)
            cutoffs = (isqrt(count), count // 4, count // 2, 3 * count // 4, count)
            for cutoff in cutoffs:
                radix_power = base**cutoff
                head = Q(floor(radix_power * y), radix_power)
                remainder = y - head
                translated_disc = discrepancy(base, remainder, count)
                cost = deficit(base, remainder, count)
                width = order
                head_disc = discrepancy(base, y, cutoff)
                error = (Q(width, count) + Q(2, base**width) +
                         discrepancy(base, y, count) + Q(cutoff, count) * head_disc)
                checks.require(0 < remainder < Q(1, radix_power),
                               "ordinary numerical tail", base, cutoff)
                checks.require(abs(translated_disc - Q(cutoff, count)) <= error,
                               "moving point-mass mixture", base, order, cutoff)
                checks.require(cost == abs(discrepancy(base, Q(0), count) - translated_disc),
                               "moving loss attains SY-04", base, cutoff)
                if cutoff < count:
                    checks.require(base**count * remainder > 1,
                                   "unwrapped amplification witness", base, order, cutoff)
                else:
                    checks.require(base**count * remainder < 1 and cost <= error,
                                   "full-prefix tail estimate", base, order, cutoff)

                for retained in (1, cutoff, count):
                    bound = Q(count - retained, count) + (base ** (retained - 1) - 1) * remainder
                    checks.require(cost <= min(1, bound),
                                   "first-m arc budget", base, order, cutoff, retained)


def verify_sparse_budget(checks):
    for base, count in product((2, 3, 5), (16, 47, 89, 128)):
        width = ceil_log(base, count**2)
        cutoff = count + width
        exponents = [2**j for j in range(1, ceil_log(2, cutoff) + 2)]
        terms = [(exponent, Q((-1)**j * (j % 3 + 1), base**exponent))
                 for j, exponent in enumerate(exponents)]
        head = [term for exponent, term in terms if exponent <= cutoff]
        remainder = sum(term for exponent, term in terms if exponent > cutoff)
        terms_budget = Q(width, count) + Q(6, base**width)
        for term in head:
            checks.require(deficit(base, term, count) <= terms_budget,
                           "monomial exceptional-start budget", base, count, term)
        tail_envelope = Q(3, (base - 1) * base**cutoff)
        checks.require(abs(remainder) <= tail_envelope,
                       "geometric absolute tail", base, count)
        tail_budget = base ** (count - 1) * tail_envelope
        checks.require(deficit(base, remainder, count) <= tail_budget,
                       "unprocessed tail cost", base, count)
        y = Q(8, 23)
        value = y + sum(head, Q(0)) + remainder
        checks.require(abs(discrepancy(base, value, count) - discrepancy(base, y, count))
                       <= len(head) * terms_budget + tail_budget,
                       "effective termwise arithmetic rate", base, count)

        sparse = sum((term for _, term in terms), Q(0))
        exceptional = {n for n in range(count)
                       if any(n < exponent <= n + width for exponent in exponents)}
        for n, phase in enumerate(orbit(base, sparse, count)):
            if n not in exceptional:
                checks.require(circle_distance(phase) <= Q(3, (base - 1) * base**width),
                               "sparse good-start displacement", base, count, n)
        checks.require(deficit(base, sparse, count)
                       <= Q(len(exceptional), count) + Q(6, (base - 1) * base**width),
                       "collective sparse-support budget", base, count)


def ceil_sqrt_probability(value):
    """Rational upper enclosure with denominator 2^20."""
    scale = 2**20
    numerator = value.numerator * scale**2
    root = isqrt(numerator // value.denominator)
    if root**2 * value.denominator < numerator:
        root += 1
    return Q(root, scale)


def verify_words_and_weighting(checks):
    for base, width in product((2, 3, 5), (1, 3, 5)):
        modulus = base**width
        for x, y in product((Q(-3, 7), Q(-1, 2), Q(0), Q(3, 5), Q(11, 13)), repeat=2):
            for n in range(12):
                u, v = base**n * x, base**n * y
                carry = floor((modulus * u) % 1 + (modulus * v) % 1)
                checks.require(carry in (0, 1) and word(base, width, u + v)
                               == (word(base, width, u) + word(base, width, v) + carry) % modulus,
                               "two-word carry congruence", base, width, x, y, n)
                for offset in (-Q(1, modulus), Q(1, 2 * modulus), Q(1, modulus)):
                    checks.require((word(base, width, u + offset) - word(base, width, u))
                                   % modulus in {0, 1, modulus - 1},
                                   "rational phase dictionary neighbors", base, width, x, n)

    for base, offset in product((2, 3, 5), (Q(1), Q(-1), Q(2))):
        count = 128 * base**2
        tolerance = Q(1, 2 * base**3)
        for digit in range(base - 1):
            value = Q(digit, base - 1) + offset * Q(1, base**12)
            points = orbit(base, value, count)
            changes = sum(a != b for a, b in
                          (divmod(word(base, 2, phase), base) for phase in points))
            checks.require(deficit(base, value, count) < tolerance
                           and Q(changes, count) <= tolerance,
                           "near-concentrated two-digit transition bound", base, offset, digit)

    for base, order in ((2, 7), (3, 4)):
        y = repeating_value(base, de_bruijn(base, order))
        count = base**order
        width, moves = 7, 4
        guard = width - moves
        for z in (Q(1, base + 1), Q(1, base**9) + Q(1, base**30), Q(2, 17)):
            reference = orbit(base, y, count + moves)
            translated = orbit(base, y + z, count + moves)
            remainders = orbit(base, z, count + moves)
            marks = [word(base, width, phase) for phase in remainders[:count]]
            frequencies = Counter(marks)
            dictionary = set(sorted(frequencies, key=frequencies.get, reverse=True)[:2])
            for n, mark in enumerate(marks):
                representative = Q(mark, base**width)
                for j, phase in enumerate(orbit(base, representative, moves)):
                    error = remainders[n + j] - phase
                    checks.require(0 <= error < Q(1, base**guard),
                                   "weighted word representative", base, z, n, j)
            for low, length in ((Q(0), Q(1, base)), (Q(3, 4), Q(1, 2)), (Q(1, 7), Q(4, 11))):
                for sign in (-1, 1):
                    radius = Q(1, base**guard)
                    start = low - sign * radius
                    span = min(Q(1), max(Q(0), length + sign * 2 * radius))
                    weighted_estimate = Q(0)
                    for mark in dictionary:
                        representative = Q(mark, base**width)
                        values = [
                            Q(sum((point - start) % 1 < span for point in
                                  orbit(base, ref + representative, moves)), moves) - span
                            for ref in reference[:count]
                        ]
                        probability = Q(frequencies[mark], count)
                        first_moment = sum((abs(values[n]) for n in range(count)
                                            if marks[n] == mark), Q(0)) / count
                        second_moment = sum(value**2 for value in values) / count
                        checks.require(first_moment**2 <= probability * second_moment,
                                       "occurrence-weighted Cauchy-Schwarz", base, z, mark)
                        weighted_estimate += ceil_sqrt_probability(probability * second_moment)
                    q = 1 - Q(sum(frequencies[mark] for mark in dictionary), count)
                    observed = Q(sum((point - low) % 1 < length
                                     for point in translated[:count]), count)
                    checks.require(sign * (observed - length)
                                   <= 2 * radius + Q(moves, count) + q + weighted_estimate,
                                   "weighted arc sandwich", base, z, low, length, sign)

            weight = sum(ceil_sqrt_probability(Q(frequencies[mark], count))
                         for mark in dictionary)
            second_moment_bound = (Q(1, 4) + Q(4, base - 1) +
                                   Q(4 * base**moves, base - 1) * discrepancy(base, y, count))
            estimate = (2 * Q(1, base**guard) + q + Q(moves, count) +
                        weight * ceil_sqrt_probability(second_moment_bound / moves))
            checks.require(discrepancy(base, y + z, count) <= estimate,
                           "GF-192 discrepancy budget", base, z)


def gauge_values(n):
    return 1, n + 1, Q(1, n)


def sparse_digit(n):
    return int(n >= 2 and (n & (n - 1)) == 0)


def verify_dense_gauges(checks):
    for base in (2, 3, 7):
        sums = [Q(0)] * 3
        sparse_prefix = Q(0)
        for n in range(1, 151):
            current = gauge_values(n)
            following = gauge_values(n + 1)
            digit = sparse_digit(n)
            sparse_prefix += Q(digit, base**n)
            for i, (g, next_g) in enumerate(zip(current, following)):
                coefficient = digit + base * g - next_g
                checks.require(coefficient > 0, "dense positive gauge support", base, n, i)
                sums[i] += Q(coefficient) / base**n
                checks.require(sums[i] == gauge_values(1)[i] + sparse_prefix - Q(next_g) / base**n,
                               "finite telescoping", base, n, i)
        for width in (1, 3, 6, 10):
            count = 128
            observed = Counter(word(base, width, phase)
                               for phase in orbit(base, sparse_prefix, count))
            support = sum(sparse_digit(n) for n in range(1, count + width + 1))
            checks.require(count - observed[0] <= width * support,
                           "zero-word dictionary count", base, width)


def prime_stripped(n, prime):
    while n % prime == 0:
        n //= prime
    return n


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def residue(value, modulus):
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def verify_cr07(checks):
    for cutoff, count in product((1, 2, 8, 17), (64, 128, 195, 300)):
        prefix = sum(Q(2 ** (count - n), n)
                     for n in range(1, count + 1) if prime_stripped(n, 3) > cutoff)
        for p in range(max(cutoff, 3, isqrt(count)) + 1, count + 1):
            if not is_prime(p):
                continue
            count_multiples = count // p
            right = sum(Q(1, s * 2**s) for s in range(1, count_multiples + 1))
            prediction = pow(2, count, p) * residue(right, p) % p
            checks.require(residue(p * prefix, p) == prediction,
                           "CR-07 prime-band residue", cutoff, count, p)
            checks.require((prefix.denominator % p == 0) == (prediction != 0)
                           and prefix.denominator % p**2 != 0,
                           "CR-07 reduced odd denominator", cutoff, count, p)
    for upper in range(1, 7):
        last = 2**upper
        for lower in range(upper):
            indices = [m for m in range(2**lower + 1, last + 1) if m % 3]
            for cell in range(last, 3 * last):
                coefficient = Q(0)
                for m in indices:
                    power = 1
                    while m * power * 3 <= cell:
                        power *= 3
                    coefficient += Q((-1)**m, m * power)
                checks.require(residue(last * coefficient, 2) == 1,
                               "nested CR-07 nonresonance", lower, upper, cell)


def verify_collective_cancellation(checks):
    for base, length, indices in product((2, 3, 5, 8), range(1, 6),
                                          ((1, 2), (1, 4, 8, 16))):
        q = Q(1, base)
        rays = [sum(q ** (m * 3**k) / (m * 3**k) for k in range(length))
                for m in indices]
        shifted = [sum(((q**3) ** (m * 3**k) / (m * 3**k)
                        for k in range(length - 1)), Q(0)) / 3
                   for m in indices]
        target = sum(q**m / m for m in indices)
        checks.require(sum(rays) - sum(shifted) == target,
                       "finite multi-component ray cancellation", base, length, indices)
        next_terms = sum(q ** (m * 3**length) / (m * 3**length) for m in indices)
        equal_length_shifted = sum(
            (q**3) ** (m * 3**k) / (3 * m * 3**k)
            for m in indices
            for k in range(length)
        )
        checks.require(sum(rays) - equal_length_shifted == target - next_terms,
                       "matched ray boundary term", base, length, indices)
        if base == 2:
            places = max(m + (m.bit_length() - 1) for m in indices)
            checks.require((2**places * target).denominator == 1 and
                           deficit(2, target, 64) <= Q(places, 64),
                           "dyadic collective target", length, indices)
            if indices == (1, 2):
                checks.require(target == Q(5, 8), "three-component binary target", length)

    for base, count in product((2, 3, 8), range(1, 25)):
        ordinary = sum(Q(1, base**n - 1) for n in range(1, count + 1))
        signed = sum(Q(1, base**n + 1) for n in range(1, count + 1))
        square = sum(Q(1, base ** (2 * n) - 1) for n in range(1, count + 1))
        double = sum(Q(1, base**n - 1) for n in range(1, 2 * count + 1))
        odd = sum(Q(1, base**n - 1) for n in range(1, 2 * count + 1, 2))
        signed_double = sum(Q(1, base**n + 1) for n in range(1, 2 * count + 1))
        square_double = sum(Q(1, base ** (2 * n) - 1) for n in range(1, 2 * count + 1))
        checks.require(ordinary - 2 * square == signed,
                       "Lambert E-plus identity", base, count)
        checks.require(odd == double - square and odd - signed_double == 2 * square_double - square,
                       "Lambert odd-index identity with cutoff", base, count)
        for power in (2, 3, 5):
            scaled = sum(Q(1, base ** (power * n) - 1) for n in range(1, count + 1))
            residual = sum(Q(sum(base ** (n * j) for j in range(power)) - power,
                             base ** (power * n) - 1) for n in range(1, count + 1))
            checks.require(ordinary - power * scaled == residual,
                           "Lambert diagonal generalization", base, count, power)

    max_degree = 540
    divisor_counts = [0] * (max_degree + 1)
    for d in range(1, max_degree + 1):
        for n in range(d, max_degree + 1, d):
            divisor_counts[n] += 1
    for p, degree in product((2, 3, 5, 7), range(1, max_degree + 1)):
        kept = divisor_counts[degree] if degree % p == 0 else 0
        doubled = 2 * divisor_counts[degree // p] if degree % p == 0 else 0
        subtracted = divisor_counts[degree // (p * p)] if degree % (p * p) == 0 else 0
        checks.require(kept == doubled - subtracted, "Lambert divisor-filter coefficients", p, degree)


def main():
    checks = Checks()
    for verify in (verify_translation, verify_moving_cutoffs, verify_sparse_budget,
                   verify_words_and_weighting, verify_dense_gauges, verify_cr07,
                   verify_collective_cancellation):
        before = checks.counts.total()
        verify(checks)
        print(f"{verify.__name__}: {checks.counts.total() - before:,} exact checks")
    print(f"PASS: {checks.counts.total():,} exact checks (integer and Fraction arithmetic)")


if __name__ == "__main__":
    main()
