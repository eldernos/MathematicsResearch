"""Exact finite checks for the Phase 65 Q/H exchange."""

import ast
from fractions import Fraction
from pathlib import Path
import sys


ROOTS = (
    ("sqrt2", (-2, 0, 1), 1, (2, -4, 1)),
    ("phi", (-1, -1, 1), 1, (1, -3, 1)),
    ("cuberoot2", (-2, 0, 0, 1), 1, (-6, 12, -6, 1)),
    ("rho", (-1, -1, 0, 1), 1, (-5, 11, -6, 1)),
    ("sqrt2+sqrt3", (1, 0, -10, 0, 1), 3, (97, -176, 86, -16, 1)),
)
AUDITED_IMPORTS = {"ast", "fractions", "pathlib", "sys"}
CHECKS = {}


def require(condition, name):
    if not condition:
        raise ArithmeticError(name)
    CHECKS[name] = CHECKS.get(name, 0) + 1


def audit_ast(source):
    banned_names = {"float", "complex", "math", "operator", "truediv", "eval", "exec", "__import__"}
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Assert, ast.Div)):
            raise ValueError(type(node).__name__)
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            raise ValueError("inexact literal")
        if isinstance(node, ast.Name) and node.id in banned_names:
            raise ValueError(node.id)
        if isinstance(node, ast.Attribute) and node.attr in banned_names:
            raise ValueError(node.attr)
        if isinstance(node, ast.Import):
            if any(alias.name not in AUDITED_IMPORTS for alias in node.names):
                raise ValueError("import")
        if isinstance(node, ast.ImportFrom) and (node.level or node.module not in AUDITED_IMPORTS):
            raise ValueError("import from")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            exponent = node.right
            if not isinstance(exponent, ast.Constant) or type(exponent.value) is not int or exponent.value < 0:
                raise ValueError("nonliteral power")


def verify_guard():
    raw = Path(__file__).read_bytes()
    require(b"\r" not in raw and not raw.startswith(b"\xef\xbb\xbf"), "source bytes")
    audit_ast(raw.decode("utf-8"))
    fixtures = (
        "2.0", "1j", "float(3)", "complex(3)", "x / y", "assert x",
        "2 ** -1", "2 ** k", "math.sqrt(2)", "operator.truediv(1, 2)",
        "obj.float(3)", "from math import sqrt", "eval('3')",
    )
    for source in fixtures:
        try:
            audit_ast(source)
        except ValueError:
            continue
        raise ArithmeticError("accepted negative fixture " + source)
    audit_ast("from fractions import Fraction\nx = 3 ** 2 + 4 // 2")
    try:
        require(False, "optimization fixture")
    except ArithmeticError:
        return len(fixtures)
    raise ArithmeticError("explicit failure was removed")


def power(base, exponent):
    require(type(base) is int and type(exponent) is int and exponent >= 0, "integer power")
    return pow(base, exponent)


def poly_at(coefficients, numerator, denominator):
    value = 0
    scale = 1
    for coefficient in reversed(coefficients):
        value = numerator * value + scale * coefficient
        scale *= denominator
    return value


def root_floor(coefficients, denominator, integer_part):
    lo, hi = integer_part * denominator, (integer_part + 1) * denominator
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if poly_at(coefficients, mid, denominator) < 0:
            lo = mid
        else:
            hi = mid
    require(poly_at(coefficients, lo, denominator) < 0 < poly_at(coefficients, lo + 1, denominator),
            "literal root bracket")
    return lo


def multiply(left, right, last):
    result = [0] * (last + 1)
    for i, x in enumerate(left):
        if x:
            for j, y in enumerate(right[:last - i + 1]):
                result[i + j] += x * y
    return result


def polynomial_rows(digits, degree):
    rows = [[1] + [0] * (len(digits) - 1), digits]
    for _ in range(2, degree + 1):
        rows.append(multiply(rows[-1], digits, len(digits) - 1))
    return rows


def initialized_carry(rows, coefficients, base):
    previous = 0
    carries = []
    for k in range(len(rows[0])):
        column = sum(coefficient * row[k] for coefficient, row in zip(coefficients, rows))
        previous = base * previous - column
        carries.append(previous)
    return carries


def prefix(values):
    sums = [0]
    for value in values:
        sums.append(sums[-1] + value)
    return sums


def translated(coefficients, offset, slope):
    result = [coefficients[-1]]
    for coefficient in reversed(coefficients[:-1]):
        new = [offset * value for value in result] + [0]
        for j, value in enumerate(result):
            new[j + 1] += slope * value
        new[0] += coefficient
        result = new
    return result


def balanced_data(polynomial, integer_part, last, fractional):
    ordinary, nearest = [], []
    scale = 1
    for _ in range(last + 1):
        floor = root_floor(polynomial, scale, integer_part)
        twice_floor = root_floor(polynomial, 2 * scale, integer_part)
        require(twice_floor // 2 == floor, "nearest midpoint")
        ordinary.append(floor)
        nearest.append((twice_floor + 1) // 2 - fractional * integer_part * scale)
        scale *= 3
    digits = [nearest[0]] + [right - 3 * left for left, right in zip(nearest, nearest[1:])]
    require(all(abs(digit) <= 1 for digit in digits[1:]), "balanced alphabet")
    trits = [right - 3 * left for left, right in zip(ordinary, ordinary[1:])]
    return nearest, digits, trits


def verify_ternary_quadratic(polynomial, integer_part, last, sqrt):
    nearest, digits, trits = balanced_data(polynomial, integer_part, last + 1, 0)
    weights = list(map(abs, digits))
    w = prefix(weights)
    parity = [value % 2 for value in nearest]
    carries = initialized_carry(polynomial_rows(digits, 2), polynomial, 3)
    h = prefix(map(abs, carries))
    pairs = multiply(weights, weights, last + 1)
    pair_mass = prefix(pairs)
    delta = [parity[0]] + [right - left for left, right in zip(parity, parity[1:])]
    absolute_linear = abs(polynomial[1])
    for k in range(last + 1):
        require(abs(carries[k]) <= w[k + 1] + 2, "Q2 true carry cap")
        require((carries[k] + polynomial[0] + polynomial[1] * parity[k] + parity[k // 2]) % 2 == 0,
                "Q2 quadratic parity")
        if sqrt:
            witness = sum(delta[i] * parity[k - i] for i in range(k // 2 + 1, k + 1))
            sign = 1 - 2 * (k % 2)
            require((carries[k] - 2 + 2 * witness + sign * parity[k // 2]) % 4 == 0,
                    "Q2 square mod four")
            if carries[k] == 0:
                require(parity[k // 2] == 0 and witness % 2 == 1, "Q2 zero witness")
        if 1 <= k < last and trits[k - 1] in (0, 2) and trits[k] in (0, 2):
            require(2 * digits[k] == trits[k] - trits[k - 1], "Q2 outer switch")
    shells = [0] * last
    if sqrt:
        for i in range(last + 1):
            for j in range(last + 1):
                for v in range(min(last, 2 * i - j) + 1):
                    if j + v >= 1:
                        k = i + (j + v - 1) // 2
                        if k < last:
                            require(i > k // 2 and max(i, j, v) <= k + 1, "kernel indexing")
                            shells[k] += weights[i] * weights[j] * weights[v]
        for k in range(last):
            direct = sum(weights[i] * (pairs[2 * (k - i) + 1] + pairs[2 * (k - i) + 2])
                         for i in range(k // 2 + 1, k + 1))
            require(shells[k] == direct, "kernel and Q2 column identity")
        lost = sum(weights[i] * w[(i + 1) // 2] ** 2 for i in range(last + 1))
        require(3 * sum(shells) <= 2 * w[last + 1] ** 3 + w[last + 1] - 3 * lost,
                "cyclic mass with lost rotations")
    triple_mass = prefix(shells)
    for a in range(last):
        for b in range(a + 1, last + 1):
            r = pair_mass[b + 1] - pair_mass[a + 1]
            require(2 * (h[b] - h[a]) <= r + absolute_linear * (w[b + 1] - w[a + 1])
                    + abs(carries[b]) - abs(carries[a]), "Q2 absolute interval")
            if sqrt:
                require(4 * (b - a) <= triple_mass[b] - triple_mass[a] + 2 * r + (w[b + 1] + 2) ** 2,
                        "Q2 triple interval")
    return w[last + 1] - weights[0], sum(shells)


def verify_ternary_cubic(polynomial, integer_part, last, linear, zero_cut):
    translated_poly = translated(polynomial, integer_part, 1)
    require(translated_poly == [-1, linear, 3, 1], "translated cubic")
    nearest, digits, _ = balanced_data(polynomial, integer_part, last, 1)
    rows = polynomial_rows(digits, 3)
    carries = initialized_carry(rows, translated_poly, 3)
    parity = [n % 2 for n in nearest]
    half = [(n - t) // 2 for n, t in zip(nearest, parity)]
    parity_rows = polynomial_rows(parity, 3)
    cross = multiply(parity_rows[2], half, last)
    for k in range(last + 1):
        t = lambda data, i: data[i] if i >= 0 else 0
        lifted = (power(3, k) - t(parity_rows[3], k) + 6 * t(parity_rows[3], k - 1)
                  - 9 * t(parity_rows[3], k - 2) - 3 * t(parity_rows[2], k)
                  + 9 * t(parity_rows[2], k - 1) - linear * parity[k]
                  - 2 * (t(cross, k) - 6 * t(cross, k - 1) + 9 * t(cross, k - 2) + linear * half[k]))
        require((carries[k] - lifted) % 4 == 0, "cubic mod-four identity")
        cube_parity = sum(digits[i] * parity[k - 2 * i] for i in range(k // 2 + 1))
        require((carries[k] - 1 + parity[k // 2] + linear * parity[k] + cube_parity) % 2 == 0,
                "cubic mixed parity")
    k = zero_cut
    witnesses = [i for i in range(k // 2 + 1, k + 1) if digits[i] and parity[k - i]]
    require(carries[k] == 0 and parity[k // 2] == 3 - linear and not witnesses,
            "literal cubic zero has no Q2 witness")
    if linear == 2:
        k = 8
        witnesses = [i for i in range(k // 2 + 1, k + 1) if digits[i] and parity[k - i]]
        require(carries[k] == 0 and parity[k // 2] == 0 and witnesses == [5, 7]
                and all(carries[2 * (k - i)] == 0 for i in witnesses), "rho odd-pair charging fails")
    plus, minus = ([0, sign, 0, 0] for sign in (1, -1))
    up = initialized_carry(polynomial_rows(plus, 3), translated_poly, 3)
    down = initialized_carry(polynomial_rows(minus, 3), translated_poly, 3)
    require((up[1] - down[1]) % 4 == 2 * (linear % 2)
            and (up[3] - down[3]) % 4 == 2 * ((linear + 1) % 2),
            "cubic parity alone insufficient")
    return sum(map(abs, digits)), [i for i, value in enumerate(carries) if value == 0]


def bad_columns(bits, rows, coefficients, last):
    degree = len(coefficients) - 1
    doubled = [bits[j // 2] if j % 2 == 0 else 0 for j in range(last + 1)]
    repeated = multiply(doubled, rows[degree - 2], last)
    return [repeated[j] > 0 or any(coefficients[h] and rows[h][j] for h in range(1, degree))
            for j in range(last + 1)]


def reflected_data(polynomial, integer_part, coefficients, last):
    degree = len(polynomial) - 1
    sign = 1 - 2 * (degree % 2)
    require([sign * v for v in translated(polynomial, integer_part + 1, -1)] == list(coefficients),
            "reflected polynomial")
    scale, previous = 1, 0
    bits = [0]
    for _ in range(last):
        scale *= 2
        unreflected = root_floor(polynomial, scale, integer_part)
        reflected = (integer_part + 1) * scale - unreflected - 1
        bit = reflected - 2 * previous
        require(bit in (0, 1), "literal reflected bit")
        require(bit + (unreflected % 2) == 1, "literal complemented bit")
        bits.append(bit)
        previous = reflected
    rows = polynomial_rows(bits, degree)
    return bits, rows, initialized_carry(rows, coefficients, 2)


def verify_q1(bits, pairs, carry, h, last):
    ones = prefix(bits)
    trouble = [bits[i] or bits[i + 1] or bits[i + 2] or (i % 2 == 0 and bits[i // 2])
               for i in range(last + 1)]
    deep = [carry[i] == 0 and not bits[i + 1] and not bits[i + 2] for i in range(last + 1)]
    for i in range(last + 1):
        require(-h < carry[i] < ones[i + 1], "Q1 strict walls")
        require(trouble[i] or deep[i] or carry[i] >= 2, "Q1 regular state")
    for u in range(last):
        bad = runs = good = z = r = excess = 0
        for v in range(u + 1, last + 1):
            is_bad = bool(trouble[v - 1] or trouble[v])
            bad += is_bad
            runs += not is_bad and not good
            good = not is_bad
            z += deep[v - 1]
            r += pairs[v]
            excess += max(pairs[v] - 2, 0)
            require(2 * r >= 4 * (v - u - z) + excess + 2 * (carry[u] - carry[v])
                    - 2 * ((h + 1) * bad + runs), "Q1 deep-loss retention interval")
    return sum(deep)


def twice_signed_run_bound(remaining, runs, e, k, negative):
    return 2 * k * (remaining - (e + 1) * runs) - 5 * negative


def verify_reflected_higher(bits, rows, carry, coefficients, last):
    degree = len(coefficients) - 1
    g, e, moment = (2, 1, 11) if degree == 3 else (8, 3, 51)
    k = 3 * g // 2
    a_lower = sum(map(abs, coefficients[1:-1]))
    a = a_lower + 1
    run_error = k * ((e + 2) * degree + e + 1)
    endpoint_error = (a + a_lower) * moment
    negative_factor, remainder = divmod(5 * (moment + 1), 2)
    require(remainder == 0, "reflected negative-tail factor is integral")
    error = run_error + endpoint_error + a_lower * (negative_factor + 1)
    bad = bad_columns(bits, rows, coefficients, last)
    top = rows[-1]
    lower = [sum(coefficients[h] * rows[h][j] for h in range(1, degree)) for j in range(last + 1)]
    ones = prefix(bits)
    carry_sum = prefix(carry)
    for j in range(1, last + 1):
        if not bad[j]:
            require(lower[j] == 0 and top[j] % (3 * g) == 0, "reflected clean divisibility")
    for u in range(last):
        deleted = runs = zeros = negative = mass = lower_mass = 0
        for v in range(u + 1, last + 1):
            deleted += bad[v]
            runs += not bad[v] and (v == u + 1 or bad[v - 1])
            zeros += carry[v - 1] == 0
            negative += max(-carry[v - 1], 0)
            mass += top[v]
            lower_mass += lower[v]
            carry_total = carry_sum[v] - carry_sum[u]
            require(mass == carry_total + carry[u] - carry[v] - lower_mass,
                    "reflected telescoping")
            bound = twice_signed_run_bound(v - u - zeros - deleted, runs, e, k, negative)
            require(2 * carry_total >= bound, "reflected local zero loss")
            require(mass >= k * (v - u - zeros) - error * (1 + power(ones[v + 1], degree - 1)),
                    "reflected explicit interval")
    return error, sum(not entry for entry in bad[1:])


def cube_floor(n):
    lo, hi = 0, 1 << ((n.bit_length() + 2) // 3)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid ** 3 <= n:
            lo = mid
        else:
            hi = mid
    return lo


def verify_kernel_constants():
    scale = 10 ** 12
    lo = cube_floor((2 * scale ** 3) // 3)
    hi = cube_floor(scale ** 3 // 6)
    require(3 * lo ** 3 < 2 * scale ** 3 < 3 * (lo + 1) ** 3, "root of two thirds")
    require(6 * hi ** 3 < scale ** 3 < 6 * (hi + 1) ** 3, "root of one sixth")
    lower = 6 + Fraction(6 * (lo + hi), 5 * scale)
    upper = lower + Fraction(12, 5 * scale)
    require(Fraction(1975422, 10 ** 6) ** 3 < lower < upper < Fraction(1975423, 10 ** 6) ** 3,
            "new strict six-place floor")
    require((2 * Fraction(987711, 10 ** 6)) ** 3 < lower, "switch strict six-place floor")
    require(Fraction(1817120, 10 ** 6) ** 3 < 6 < Fraction(1817121, 10 ** 6) ** 3, "old cube root bracket")
    p = [cube_floor(i ** 2 * scale ** 3) for i in range(4 * 48 + 1)]
    weight_factor = Fraction(133, 100)
    two_root = p[2]
    require(81 * scale ** 3 < 2 * (weight_factor * (scale + two_root)) ** 3, "moment factor enclosure")
    count = 0
    for x in range(1, 49):
        for y in range(x + 1):
            for z in range(y + 1):
                if x == z:
                    continue
                total = x + y + z
                accepted = [total + u for u in (x, y, z) if 3 * u >= total]
                require(len(accepted) in (1, 2), "cyclic eligibility")
                if x > 2 * y:
                    require(len(accepted) == 1, "one-high rotation defect")
                require(sum(p[v] + 1 for v in accepted) <= weight_factor * two_root * (p[x] + p[y] + p[z]) * Fraction(1, scale),
                        "weighted cyclic bound")
                count += 1
    return count


def verify_spikes():
    edge_count = 0
    for x in range(2, 193):
        for y in range(2, 2 * x + 1):
            r = 2 * x - y
            require(2 * r >= 4 + max(r - 2, 0) + 2 * (x - y), "Q1 positive-edge retention")
            edge_count += 1
    require(sum((0, 6)) == 2 * 2 + Fraction(1, 2) * sum((0, 4)), "Q1 sharp two-cycle")

    def potential(value):
        return {1: 4, 4: -2}.get(value, 0)

    for x in range(1, 193):
        for w in range((2 * x - 1) // 3 + 1):
            y = 2 * x - 3 * w
            q = 6 * x - 2 * y + potential(x) - potential(y)
            require(q >= 6 + 9 * max(w - 1, 0), "H positive-edge retention")
            edge_count += 1
    require(15 == 4 * Fraction(3, 2) + Fraction(3, 4) * 12, "H sharp four-cycle")
    require(Fraction(87, 50) < Fraction(7, 4) and Fraction(87, 50) * Fraction(1, 10)
            == Fraction(87, 500), "GF-539 carry energy constant")
    require(Fraction(87, 500) * Fraction(1, 4) == Fraction(87, 2000), "Q1 capped spike constant")
    models = 0
    for h in (3, 5, 7, 9, 11):
        height = 1 << h
        for copies in (1, height ** 2):
            horizon = 16 * copies * height ** 2
            offsets = [1 << j for j in range(h + 1)] + [1]
            quadratic = [2 * value for value in offsets]
            require(2 * (h + 1) * copies < horizon, "spikes fit in final half")
            require(3 * height ** 2 < horizon and (3 * height) ** 2 < horizon, "spike wall cap scale")
            for a, b in zip(quadratic, quadratic[1:]):
                r = 2 * a - b
                require(0 <= r and r % 2 == 0 and 2 <= b < 3 * height, "Q1 wall spike edges")
            l1 = copies * sum(value - 2 for value in quadratic[1:])
            l2 = copies * sum((value - 2) ** 2 for value in quadratic[1:])
            require(l1 < 4 * copies * height and 500 * l2 >= 87 * horizon, "Q1 wall spike norms")
            for g in (2, 8):
                charges = [2 * a - b for a, b in zip(offsets, offsets[1:])]
                require(all(r >= 0 and r % 3 == 0 for r in charges), "H spike residues")
                differences = [value - (1 + i % 2) for i, value in enumerate(offsets)]
                energy = copies * g ** 2 * sum(delta ** 2 for delta in differences)
                excess = copies * g * sum(max(r - 3, 0) for r in charges)
                require(8 * energy >= horizon and excess < 2 * g * copies * height, "H spike norms")
                models += 1
            models += 1
    for degree in (3, 4):
        require(degree ** 2 < (degree - 1) * (2 * degree - 1), "H block exponent")
        for m in (8, 16, 32):
            block = [0] + [1] * m + [0] * ((degree - 1) * m)
            row = polynomial_rows(block, degree)[-1]
            energy = sum(value ** 2 for value in row)
            mass = power(m, degree)
            n = power(m, 2 * degree - 1)
            require(sum(row) == mass and n <= degree * energy <= degree * n, "H block energy")
    return edge_count, models


def verify_signed_sample(carry, g, e, deleted_steps=()):
    k = 3 * g // 2
    clean_steps = 0
    for j in range(1, len(carry)):
        r = 2 * carry[j - 1] - carry[j]
        if j in deleted_steps:
            require(r < 0, "signed sample deleted edge")
            clean_steps = 0
        else:
            require(r >= 0 and r % (3 * g) == 0, "signed sample clean edge")
            clean_steps += 1
            if clean_steps >= e:
                require(carry[j] % g == 0, "signed sample settled residue")
    for u in range(len(carry) - 1):
        bad = runs = zeros = negative = 0
        for v in range(u + 1, len(carry)):
            bad += v in deleted_steps
            runs += v not in deleted_steps and (v == u + 1 or v - 1 in deleted_steps)
            zeros += carry[v - 1] == 0
            negative += max(-carry[v - 1], 0)
            bound = twice_signed_run_bound(v - u - zeros - bad, runs, e, k, negative)
            require(2 * sum(carry[u:v]) >= bound, "signed sample interval")


def verify_signed_runs():
    moments = [1]
    for row in ((1,), (1, 2), (1, 3, 3)):
        moments.append(1 + sum(c * m for c, m in zip(row, moments)))
    require(moments == [1, 2, 6, 26] and sum(m * c for m, c in zip(moments, (1, 2, 1))) == 11
            and sum(m * c for m, c in zip(moments, (1, 3, 3, 1))) == 51, "geometric moments")
    # This path includes positive runs, a zero loop, and a deleted edge.
    states = (3, 6, 12, 3, 0, 0, -3, -6, 1, 2, 1, 2, 4, 8, 1)
    for g, e in ((2, 1), (8, 3)):
        verify_signed_sample(tuple(g * v for v in states), g, e, (8,))
        for sign in (-1, 1):
            carry = tuple(sign << j for j in range(e + 3))
            require(all(value % g != 0 for value in carry[:e]) and carry[e] % g == 0,
                    "signed sample first settles at step e")
            verify_signed_sample(carry, g, e)

    # Each triple is the carry sum, the old bound, and twice the repaired bound.
    regressions = (
        (2, 1, (-2, -4, -8, -16), (-14, -11, -64)),
        (2, 1, (1, 2, -2, -4, -8), (-3, 0, -18)),
        (8, 3, tuple(-8 * (1 << j) for j in range(6)), (-248, -236, -1216)),
    )
    for g, e, carry, expected in regressions:
        verify_signed_sample(carry, g, e)
        preceding = carry[:-1]
        remaining = len(preceding) - preceding.count(0)
        k = 3 * g // 2
        negative = sum(max(-value, 0) for value in preceding)
        total = sum(preceding)
        old_bound = k * (remaining - (e + 1)) - negative
        repaired_twice = twice_signed_run_bound(remaining, 1, e, k, negative)
        require((total, old_bound, repaired_twice) == expected, "signed regression exact bounds")
        require(total < old_bound, "signed regression rejects old bound")
        require(2 * total >= repaired_twice, "signed regression accepts repaired bound")


def main():
    fixtures = verify_guard()
    kernels = verify_kernel_constants()
    edges, models = verify_spikes()
    verify_signed_runs()
    last = 96
    lines = [f"AST guard: {fixtures} rejection fixtures",
             f"kernel: {kernels} sorted triples; liminf radical in (1.975422, 1.975423)",
             f"retention: {edges} edges; {models} spike profiles",
             f"signed runs: {CHECKS['signed sample first settles at step e']} warm-up starts; "
             f"{CHECKS['signed regression accepts repaired bound']} old-bound counterexamples repaired"]
    for name, polynomial, integer_part, coefficients in ROOTS:
        bits, rows, carry = reflected_data(polynomial, integer_part, coefficients, last + 2)
        zeros = [i for i in range(last + 1) if carry[i] == 0]
        negatives = sum(carry[i] < 0 for i in range(last + 1))
        if len(coefficients) == 3:
            deep = verify_q1(bits, rows[2], carry, -coefficients[1], last)
            w, mass = verify_ternary_quadratic(polynomial, integer_part, last, name == "sqrt2")
            lines.append(f"{name}: reflected zero cuts {zeros}, deep {deep}; ternary W* {w}, kernels {mass}")
        else:
            error, clean = verify_reflected_higher(bits, rows, carry, coefficients, last)
            require(error == {"cuberoot2": 998, "rho": 945, "sqrt2+sqrt3": 65_113}[name],
                    "reflected error constant")
            lines.append(f"{name}: reflected zero cuts {zeros}, negative {negatives}, clean {clean}, error {error}")
            if name != "sqrt2+sqrt3":
                linear, cut = (3, 1) if name == "cuberoot2" else (2, 2)
                w, cubic_zeros = verify_ternary_cubic(polynomial, integer_part, last, linear, cut)
                lines.append(f"{name}: ternary W* {w}, zero cuts {cubic_zeros}; Q2 witness fails at {cut}")
    require(CHECKS.get("Q2 triple interval") == last * (last + 1) // 2, "triple interval coverage")
    require(CHECKS.get("reflected local zero loss") == 3 * last * (last + 1) // 2, "reflection interval coverage")
    lines.append(f"checks passed: {sum(CHECKS.values())}")
    sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
