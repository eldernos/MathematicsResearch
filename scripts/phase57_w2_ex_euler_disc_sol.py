"""Exact replay of the Phase 57 Wave II Euler exchange."""

import ast
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path
import sys


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def audit_source():
    banned = {"float", "complex"}
    for node in ast.walk(ast.parse(Path(__file__).read_bytes())):
        require(not isinstance(node, (ast.Div, ast.Assert)), "forbidden syntax")
        if isinstance(node, ast.Constant):
            require(type(node.value).__name__ not in banned, "inexact literal")
        if isinstance(node, (ast.Name, ast.Attribute, ast.alias)):
            for field in ("id", "attr", "name", "asname"):
                require(getattr(node, field, None) not in banned, "inexact type")


def valuation(number, prime):
    require(number != 0, "zero valuation")
    exponent = 0
    while number % prime == 0:
        exponent += 1
        number //= prime
    return exponent


def coefficients(r, s):
    # Pair types k = 1, 2, 0 modulo 3, in that order.
    return (r, -r - 2 * s), (r - s, r + s), (2 * r - s, -s)


def pade_denominators(last):
    values = [1, 1]
    for i in range(1, last):
        values.append((4 * i + 2) * values[-1] + values[-2])
    return values


def e_columns(last):
    before, current = (1, 0), (2, 1)
    columns = [current]
    for i in range(1, last + 1):
        digit = 2 * ((i + 1) // 3) if i % 3 == 2 else 1
        before, current = current, tuple(digit * a + b for a, b in zip(current, before))
        columns.append(current)
    return columns


def test_rows():
    ternary_counts = []
    for r, s in ((1, 0), (0, 1), (1, 1), (1, -1)):
        ternary_counts.append(sum((a * ratio + b) % 3 == 0
                                  for a, b in coefficients(r, s)
                                  for ratio in (-1, 1, 1)))
    require(ternary_counts == [3, 3, 2, 1], "ternary compatibility")

    dyadic_counts = [0, 0, 0, 0]
    for r in range(128):
        for s in range(128):
            if (r | s) % 2 == 0:
                continue
            count = 0
            for a, b in coefficients(r, s):
                if (a | b) % 2 == 0:
                    a, b = a // 2, b // 2
                count += int((b - a) % 8 == 0) + 2 * int((a + b) % 64 == 0)
            require(count <= 3, "dyadic compatibility")
            dyadic_counts[count] += 1
    require(dyadic_counts == [5888, 5632, 256, 512], "dyadic roster")

    columns = e_columns(184)
    pade = pade_denominators(64)
    for k in range(1, 184):
        l = (k + 5) // 3
        for r, s in ((1, 0), (0, 1), (-3, 7)):
            a, b = coefficients(r, s)[(k - 1) % 3]
            require(a * pade[l] + b * pade[l - 1] ==
                    2 * (r * columns[k + 1][1] - s * columns[k][1]), "basis map")

    comparisons = 0
    for i in range(1, 65):
        for j in range(1, i):
            det = pade[i] * pade[j - 1] - pade[j] * pade[i - 1]
            if i % 3 == j % 3:
                require(valuation(det, 3) == valuation(i - j, 3), "ternary isometry")
                comparisons += 1
            if i % 2 == j % 2 == 0:
                require(valuation(det, 2) == 2 + valuation(i - j, 2), "even isometry")
                comparisons += 1
            if i % 4 == j % 4 and i % 2:
                require(valuation(det, 2) == 4 + valuation(i - j, 2), "odd isometry")
                comparisons += 1
    print("ternary compatibility", *ternary_counts)
    print("dyadic compatibility histogram", *dyadic_counts)
    print("ordinary column checks", 183 * 3, "isometry checks", comparisons)


def phase_parameters(power):
    # ln(3) = 2 sum (1/2)^(2j+1)/(2j+1).
    terms = 48
    lower = 2 * power * sum(Fraction(1, (2 * j + 1) * 2**(2 * j + 1))
                            for j in range(terms))
    upper = lower + Fraction(8 * power, 3 * (2 * terms + 1) * 2**(2 * terms + 1))

    def parameters(x):
        k = 0
        while 4 * 3**(k + 1) * x**3 <= 3**power:
            k += 1
        return -((-x * x) // 1), k - 1

    require(parameters(lower) == parameters(upper), "logarithmic floors")
    return parameters(lower)


def floor_and_errors(interval, scale):
    lo, hi, denominator = interval
    m = (2 * scale * lo + denominator) // (2 * denominator)
    require(m == (2 * scale * hi + denominator) // (2 * denominator), "nearest integer")
    return m, scale * lo - m * denominator, scale * hi - m * denominator


def exceptional(interval, p):
    _, lo, hi = floor_and_errors(interval, 2 * 3**p)
    return 16 * 3**p * max(abs(lo), abs(hi))**2 < 9 * interval[2]**2


def fixed_trits(number, width):
    word = bytearray(width)
    for i in range(width - 1, -1, -1):
        number, word[i] = divmod(number, 3)
    require(number == 0, "trit width")
    return word


def start_hit(digits, p):
    # Refine the cylinder until the lag-one comparison is strict throughout it.
    lo, denominator = 0, 1
    for j in range(p, len(digits)):
        lo, denominator = 3 * lo + digits[j], 3 * denominator
        left, right = (4 * lo + denominator) // (2 * denominator), (
            4 * (lo + 1) + denominator) // (2 * denominator)
        if left != right:
            continue
        low, high = 2 * lo - left * denominator, 2 * (lo + 1) - left * denominator
        if 4 * max(abs(low), abs(high)) < denominator:
            return False
        if low * high > 0 and 4 * min(abs(low), abs(high)) >= denominator:
            return True
    raise ValueError("undecided hit")


def centered(value, modulus):
    return (value + modulus // 2) % modulus - modulus // 2


def column_pair(interval, target):
    low, high, denominator = interval
    before, current = (0, 1), (1, 0)
    low_den = high_den = denominator
    while current[1] <= target:
        left, low_remainder = divmod(low, low_den)
        right, high_remainder = divmod(high, high_den)
        require(left == right and low_remainder and high_remainder, "CF interval")
        low, low_den = low_den, low_remainder
        high, high_den = high_den, high_remainder
        before, current = current, tuple(left * a + b for a, b in zip(current, before))
    return before, current


def check_pair(interval, p, u):
    Q = 2 * 3**u
    m, _, _ = floor_and_errors(interval, Q)
    earlier_m, _, _ = floor_and_errors(interval, 2 * 3**p)
    B = 3**(u - p)
    carry = m - B * earlier_m
    (h, q), (j, v) = column_pair(interval, isqrt(isqrt(3**(3 * u))))
    z, w = centered(-carry * q, B), centered(-carry * v, B)
    require((z, w) == (Q * h - m * q, Q * j - m * v), "centered residuals")
    sign = h * v - j * q
    require(abs(sign) == 1, "adjacent determinant")
    require(sign * (v * z - q * w) == Q, "denominator reconstruction")
    require(sign * (j * z - h * w) == m, "numerator reconstruction")
    require(gcd(z, w) == gcd(Q, m), "primitive row gcd")
    for residual, numerator, denominator in ((z, h, q), (w, j, v)):
        g = gcd(Q, denominator)
        require(g == gcd(residual, denominator), "column gcd")
        cofactor = denominator // g
        require((residual // g - Q // g * numerator) % cofactor == 0, "column unit")
    return carry, q.bit_length(), v.bit_length()


def e_projected_match(p, u, carry):
    target = isqrt(isqrt(3**(3 * u)))
    before, current = (1, 0), (2, 1)
    i = 0
    while current[1] <= target:
        i += 1
        digit = 2 * ((i + 1) // 3) if i % 3 == 2 else 1
        before, current = current, tuple(digit * a + b for a, b in zip(current, before))
    (h, q), (j, v) = before, current
    B = 3**(u - p)
    z, w = centered(-carry * q, B), centered(-carry * v, B)
    return (h * v - j * q) * (v * z - q * w) == 2 * 3**u


def hensel_square(unit, n):
    value, modulus = 1, 3
    require(unit % 3 == 1, "square seed")
    for _ in range(1, n):
        error, remainder = divmod(unit - value * value, modulus)
        require(remainder == 0, "Hensel lift")
        value += (error * 2) % 3 * modulus
        modulus *= 3
    return value if value % 2 else value + modulus


def test_control(n, d, length, k, pade, spike_digit, start, K):
    predicts_hit = k % 6 in (2, 3, 4)
    suffix = 0 if predicts_hit else 2
    span = 3**n
    sign = 1 if k % 2 else -1
    product = -4 * 3**d + 8 * suffix + 7
    factor = -sign * pade[k - 1] * pade[k]
    m = hensel_square(product * pow(factor, -1, span) % span, n)
    A = (m - 1) // 2
    A2 = A * span + (span - 3**d) // 2 + suffix
    require(A % 3 != 1 and A2 % 3 == suffix, "maximal middle and pivot digit")
    require(8 * A2 == 4 * m * span + product - 7, "doubled prefix equality")
    require((8 * A2 + 7 - factor * m * m) % span == 0, "full suffix congruence")

    word = fixed_trits(A2, 2 * n)
    word.extend(2 if j % 2 == 0 else 1 for j in range(length))
    first_spike = len(word) + 1
    word.append(spike_digit)
    guard = 80
    second_spike = 2 * first_spike - guard
    third_spike = 2 * second_spike - guard - 8
    word.extend(bytes(second_spike - first_spike - 1))
    word.append(1)
    word.extend(bytes(third_spike - second_spike - 1))
    word.append(1)
    word.extend(bytes(8))

    # The exact infinite word is in this cylinder. Use a sparse integer assembly
    # for its endpoints, independently of the digit-by-digit hit tests.
    alternating = 0
    for digit in word[2 * n:2 * n + length]:
        alternating = 3 * alternating + digit
    first_prefix = (A2 * 3**length + alternating) * 3 + spike_digit
    lower = ((first_prefix * 3**(second_spike - first_spike) + 1)
             * 3**(third_spike - second_spike) + 1) * 3**8
    denominator = 3**len(word)
    interval = (lower, lower + 1, denominator)
    errors = tuple(8 * 3**(2 * n) * end - (4 * m * span + product) * denominator
                   for end in interval[:2])
    require(errors[0] * errors[1] > 0, "signed Padé-cell error")
    max_error = max(abs(error) for error in errors)
    require(max_error < denominator, "subunit cell error")
    require(k * max_error < 2048 * 3**(2 * d) * denominator, "precision bound")
    require(start_hit(word, 2 * n - 1) == predicts_hit, "pivot hit")
    shadow_hit = None
    for j in range(length - 3):
        hit = start_hit(word, 2 * n + j)
        require(hit == (j % 2 == int(errors[0] > 0)), "alternating shadow hits")
        if hit:
            shadow_hit = 2 * n + j

    p = start
    while p < n:
        hit = p
        while not start_hit(word, hit):
            hit += 1
        p = hit + K
    require(n <= p < n + K, "entry through the actual greedy chain")
    first_hit = p
    while not start_hit(word, first_hit):
        first_hit += 1
    wait_offset = 0 if d == 2 and suffix == 2 else 1
    require(first_hit == 2 * n - d - wait_offset, "first middle-run hit")
    u = first_hit + K
    require(first_spike <= u < second_spike - 1, "restart beyond the shadow")
    require(exceptional(interval, p) and exceptional(interval, u), "two exceptions")
    require(all(not start_hit(word, j) for j in range(u, second_spike - 1)), "next wait")
    require(start_hit(word, second_spike - 1), "next hit at the spike")
    require(first_hit < shadow_hit < u, "additional hit inside restart")
    first_block = set(range(first_hit - K + 1, first_hit + 1))
    shadow_block = set(range(shadow_hit - K + 1, shadow_hit + 1))
    next_block = set(range(second_spike - K, second_spike))
    require(len(shadow_block - first_block) == shadow_hit - first_hit and
            not (shadow_block | first_block) & next_block, "packing union")
    carry, q_bits, v_bits = check_pair(interval, p, u)
    projected = e_projected_match(p, u, carry)
    require(not projected, "unexpected match on literal Euler denominators")
    print("control", n, d, k % 6, "sign", 1 if errors[0] > 0 else -1,
          "start-hit-restart", p, first_hit, u,
          "extra rows", shadow_hit - first_hit,
          "carry/column bits", carry.bit_length(), q_bits, v_bits,
          "Euler projection", int(projected))


def test_controls():
    power = 8
    n0 = 3**power
    d = power // 4
    length = power - 2 * d + 5
    start, K = phase_parameters(5 * power)
    require(length % 2 and K > d + length + 2, "width for the control")
    pade = pade_denominators(n0)
    j = 1
    seen = set()
    for n in range(n0, n0 + 120):
        Q = 2 * 3**n
        while pade[j + 1] <= Q:
            j += 1
        k = j if Q <= 16 * 3**d * pade[j] else j + 1
        if k % 6 not in seen:
            test_control(n, d, length, k, pade, 1 + k % 2, start, K)
            seen.add(k % 6)
        if len(seen) == 6:
            break
    require(len(seen) == 6, "full mod-six control roster")
    print("control chain parameters", 5 * power, start, K)


def main():
    audit_source()
    test_rows()
    test_controls()


if __name__ == "__main__":
    sys.stdout.reconfigure(newline="\n")
    main()
