"""Exact finite checks for Phase 53 W1-Q. Run with -I -B and -I -B -O."""

import ast
from fractions import Fraction
from math import isqrt
import sys


def require(condition, context):
    if not condition:
        raise RuntimeError(context)


def audit_source():
    with open(__file__, encoding="utf-8") as source:
        tree = ast.parse(source.read(), filename=__file__)
    allowed_modules = {"ast", "fractions", "math", "sys"}
    forbidden_names = {"float", "complex", "eval", "exec", "__import__"}
    for node in ast.walk(tree):
        require(not isinstance(node, (ast.Assert, ast.Div)), "assert or true division")
        if isinstance(node, ast.Constant):
            require(type(node.value).__name__ not in {"float", "complex"}, "inexact literal")
        if isinstance(node, ast.Name):
            require(node.id not in forbidden_names, "forbidden constructor or evaluator")
        if isinstance(node, ast.Import):
            require(all(alias.name in allowed_modules for alias in node.names), "import")
        if isinstance(node, ast.ImportFrom):
            require(node.level == 0 and node.module in allowed_modules, "from import")


def norm(a, q, linear, constant):
    return a * a + linear * a * q + constant * q * q


def radix_value(digits, radix):
    result = 0
    for digit in digits:
        result = radix * result + digit
    return result


def morse(length):
    return [2 * (index.bit_count() % 2) for index in range(length)]


def ternary_model():
    digits = []
    cuts = []
    for order in range(1, 4):
        start = 4 ** (order + 2) + 4 * len(digits)
        digits.extend(morse(start - len(digits) - order * (1 << order)))
        payload_start = len(digits)
        for word in range(1 << order):
            digits.extend(2 * ((word >> shift) & 1) for shift in reversed(range(order)))
        words = {tuple(digits[i:i + order]) for i in range(payload_start, start, order)}
        require(len(words) == 1 << order and len(digits) == start, "model payload")
        block = morse(start)
        digits.extend(block)
        digits.extend(2 - digit for digit in block)
        digits.extend(block)
        cuts.append(start)
    nonzero = [(right - left) // 2 for left, right in zip(digits, digits[1:]) if left != right]
    require(all(left == -right for left, right in zip(nonzero, nonzero[1:])), "model sign")
    for n in cuts:
        require(all(a + b == 2 for a, b in zip(digits[n:3 * n], digits[2 * n:4 * n])),
                "model complementary copy")
        a = radix_value(digits[:n], 3) + radix_value(digits[:2 * n], 3) + 1
        q = 3 ** n * (3 ** n + 1)
        require(n >= 3 and 2 * n + 2 <= 3 ** (n - 1), "model theorem range")
        for linear, constant in ((0, -2), (-1, -1)):
            require(abs(norm(a, q, linear, constant)) >= 3, "model fails quadratic norm test")
    print("Ternary alternating model: complementary-copy cuts", *cuts)


def unit_coefficient_checks():
    for linear, constant, u, v in ((0, -2, 3, 2), (-1, -1, 1, 1)):
        a, q = 1, 0
        for exponent in range(1, 361):
            a, q = a * u - constant * q * v, a * v + q * u - linear * q * v
            power = exponent
            expected = 0
            if exponent % 2 == 0:
                expected = 1
                while power % 3 == 0:
                    expected += 1
                    power //= 3
            require(q % 3 ** expected == 0 and q % 3 ** (expected + 1) != 0,
                    "unit coefficient valuation")
            require(a * a - linear * a * q + constant * q * q == 1, "unit norm")
    admissible = 0
    for linear, constant in ((0, -2), (-1, -1)):
        for a in range(12):
            for q in (0, 6):
                for value in (-2, -1, 1, 2):
                    if (norm(a, q, linear, constant) - value) % 12 == 0:
                        require(value == 1, "only unit norm survives modulo 12")
                        admissible += 1
    require(admissible > 0, "unit norm residues are nonempty")
    for a in range(16):
        for q in (2, 4, 6, 10, 12, 14):
            require(norm(a, q, -1, -1) % 8 != 1, "golden complementary denominator")
        for q in (4, 12):
            for value in (-5, -2, 1, 4):
                require((norm(a, q, -1, -1) - value) % 16 != 0, "golden odd-shift residues")


def ternary_quadratic_checks():
    limit = 384
    max_period = 36
    for linear, constant, discriminant in ((0, -2, 8), (-1, -1, 5)):
        scale = 3 ** limit
        scaled_prefix = (-linear * scale + isqrt(discriminant * scale * scale)) // 2
        digits = [0] * limit
        value = scaled_prefix
        for index in reversed(range(limit)):
            value, digits[index] = divmod(value, 3)
        prefixes = [value]
        for digit in digits:
            prefixes.append(3 * prefixes[-1] + digit)
        scale = 1
        for a in prefixes:
            require(norm(a, scale, linear, constant) < 0 < norm(a + 1, scale, linear, constant),
                    "ternary polynomial bracket")
            scale *= 3
        checked = 0
        sharper = 0
        for period in range(1, max_period + 1):
            matches = [0] * (limit - period + 1)
            for n in reversed(range(limit - period)):
                if digits[n] + digits[n + period] == 2:
                    matches[n] = 1 + matches[n + 1]
            for n in range(1, (limit - 2 * period) // 2 + 1):
                if linear == -1 or n + period + 2 <= 3 ** (n - 1):
                    require(matches[n] < n + period, "quadratic copy ceiling")
                    checked += 1
                if linear == -1 and period >= 3 and period % 2:
                    require(matches[n] < n + period - 1, "golden odd-shift ceiling")
                    sharper += 1
        print("Ternary quadratic norm: discriminant", discriminant, "cut pairs", checked,
              "odd-shift sharpenings", sharper)
    print("Norm-one unit coefficients: two systems, exponents 1 through 360")


def columns(support, limit):
    result = [0] * (limit + 1)
    for i in support:
        for j in support:
            if i + j > limit:
                break
            result[i + j] += 1
    return result


def difference_counts(support):
    result = {}
    for index, i in enumerate(support):
        for j in support[index + 1:]:
            difference = j - i
            result[difference] = result.get(difference, 0) + 1
    return result


def reflected(support, center):
    return {i for i in support if center - i in support}


def check_linked(support, cut, linear, constant):
    first = radix_value((int(i in support) for i in range(1, cut + 1)), 2)
    second = radix_value((int(i in support) for i in range(cut + 1, 2 * cut + 1)), 2)
    base = 1 << cut
    prefix_norm = norm(first, base, linear, constant)
    cross = sum(second >> i for i in support if i <= cut)
    actual_columns = columns(sorted(i for i in support if i <= 2 * cut), 2 * cut)
    carry = -constant
    for i in range(1, 2 * cut + 1):
        carry = 2 * carry - actual_columns[i] - linear * int(i in support)
        if i == cut:
            low = sum(1 << (2 * cut - left - right)
                      for left in support if left <= cut
                      for right in support if right <= cut and left + right > cut)
            require(low == prefix_norm + base * carry, "norm and low product")
    require(carry == -prefix_norm - linear * second - 2 * cross, "linked cross-product")
    return carry


def test_small_convolutions():
    size = 9
    intersections = 0
    for mask in range(1 << size):
        support = [i for i in range(1, size + 1) if mask & (1 << (i - 1))]
        c = columns(support, 2 * size)
        differences = difference_counts(support)
        high = sum(value for value in c if value > 2)
        maximum = max(differences.values(), default=0)
        require(maximum * (maximum - 1) <= high, "difference injection")
        support_set = set(support)
        fibers = [reflected(support_set, s) for s in range(2 * size + 1)]
        require([len(fiber) for fiber in fibers] == c, "ordered reflection fiber")
        for t in range(1, 2 * size + 1):
            for s in range(t):
                require(len(fibers[s] & fibers[t]) <= differences.get(t - s, 0),
                        "intersection bound")
                intersections += 1
        for s in range(1, size + 1):
            require(c[s] <= 1 + 2 * sum(s // 2 < i < s for i in support), "reflection cap")
    print("True convolution: 512 subsets and", intersections, "reflection intersections")


def test_split_bits():
    for depth in range(2, 8):
        even_places = [0]
        for place in range(depth):
            even_places += [value + 4 ** place for value in even_places]
        support = sorted((set(even_places) | {2 * value for value in even_places}) - {0})
        if depth == 7:
            split = set(support)
            for linear, constant in ((2, -1), (1, -1), (-4, 2), (-3, 1)):
                require(abs(check_linked(split, 32, linear, constant)) > 2, "split-bit norm")
        limit = 4 ** depth - 1
        c = columns(support, 2 * limit)
        d = difference_counts(support)
        require(sum(i + 1 in support for i in even_places if i > 0 and i % 4 == 0)
                == (1 << (depth - 1)) - 1, "split-bit repeated shift")
        require(d[1] >= (1 << (depth - 1)) - 1, "split-bit difference")
        require(sum(c[:limit + 1]) >= 3 * ((1 << depth) - 1) ** 2, "split-bit mass")
        require(c[limit // 3] >= (1 << depth) - 2, "split-bit high column")
    print("Split bits: depths 2 through 7, positive mass surplus and repeated shift")


def arctangent_bounds(base):
    partial = sum(Fraction((-1) ** j, (2 * j + 1) * base ** (2 * j + 1)) for j in range(20))
    return partial, partial + Fraction(1, 41 * base ** 41)


def pulse_schedule(limit):
    five_low, five_high = arctangent_bounds(5)
    other_low, other_high = arctangent_bounds(239)
    low = 2 * five_low - other_high * Fraction(1, 2)
    high = 2 * five_high - other_low * Fraction(1, 2)
    positions = []
    modulus, next_factor, rank = 1, 2, 64
    while True:
        while (modulus * next_factor) ** 2 <= rank:
            modulus *= next_factor
            next_factor += 1
        lower, upper = (low * rank ** 2).__floor__(), (high * rank ** 2).__floor__()
        require(lower == upper, "certified pulse schedule floor")
        position = lower + (rank - lower) % modulus
        if position > limit:
            return positions
        require(not positions or positions[-1] + 1 < position, "pulse schedule gaps")
        positions.append(position)
        rank += 1


def binary_prefix(linear, constant, cut):
    base = 1 << cut
    discriminant = linear * linear - 4 * constant
    root_floor = isqrt(discriminant * base * base)
    if linear < 0:
        prefix = (-linear * base - root_floor - 1) // 2
    else:
        prefix = (-linear * base + root_floor) // 2
    left = norm(prefix, base, linear, constant)
    right = norm(prefix + 1, base, linear, constant)
    require(left * right < 0, "binary polynomial bracket")
    return {i for i in range(1, cut + 1) if prefix & (1 << (cut - i))}


def test_pulses():
    exponent = 8
    start = 4 ** exponent
    limit = 2 * start
    schedule = pulse_schedule(limit)
    for linear, constant, cut in ((2, -1, 13), (-4, 2, 36), (1, -1, 12), (-3, 1, 26)):
        original = binary_prefix(linear, constant, 512)
        for linked_cut in (16, 64, 128):
            linked_carry = check_linked(original, linked_cut, linear, constant)
            require(min(0, linear) <= linked_carry <= 2 * linked_cut + 2 + abs(linear),
                    "true root carry tail bound")
        support = {i for i in original if i <= cut} | set(schedule)
        require(any(i not in support for i in original), "pulse word differs from root")
        initial_columns = columns(sorted(i for i in support if i <= cut), cut)
        states = [-constant]
        for i in range(1, cut + 1):
            states.append(2 * states[-1] - initial_columns[i] - linear * int(i in support))
        for i in range(cut + 1, limit + 1):
            parity = (int(i % 2 == 0 and i // 2 in support) + linear * int(i in support)) % 2
            drop = i == cut + 1 or (linear == 2 and i in support)
            states.append(2 - parity if drop else 2 + parity)
        peak = (1 << (exponent - 1)) - 2
        width = exponent - 2
        peaks = []
        i = start
        while len(peaks) < 1024 and i + width <= limit:
            ordinary = all(states[k] == 2 and k not in support
                           and (k % 2 or k // 2 not in support)
                           for k in range(i - 1, i + width + 1))
            if ordinary:
                for step in range(width - 1):
                    states[i + step] = 1 << (step + 2)
                peaks.append(i + width - 1)
                i += width + 1
            else:
                i += 1
        require(len(peaks) == 1024, "full pulse annulus")
        peak_set = set(peaks)
        count = 0
        for i in range(1, limit + 1):
            column = 2 * states[i - 1] - states[i] - linear * int(i in support)
            parity = int(i % 2 == 0 and i // 2 in support)
            reflected_column = i - 1 - 2 * count + column
            require(0 <= column <= count and column % 2 == parity, "pulse caps and parity")
            require(0 <= reflected_column <= i - 1 - count, "reflected pulse cap")
            if i in peak_set:
                require(column == peak, "pulse height")
            count += int(i in support)
        actual = columns(sorted(support), limit)
        require(sum(actual[i] for i in peaks) < len(peaks) * peak, "pulse load test")
        require(max(actual[i] for i in peaks) < peak, "every artificial peak differs")
        require(check_linked(support, 64, linear, constant) != states[128], "true linked failure")
        require(states[128] == 2, "ordinary synthetic state at linked cut")
        print("BA-237: B", linear, "peaks", len(peaks), "height", peak,
              "max true at pulse cuts", max(actual[i] for i in peaks))


def main():
    audit_source()
    ternary_model()
    unit_coefficient_checks()
    ternary_quadratic_checks()
    test_small_convolutions()
    test_split_bits()
    test_pulses()
    print("Phase 53 W1-Q exact checks passed")


if __name__ == "__main__":
    sys.exit(main())
