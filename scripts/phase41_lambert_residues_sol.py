"""Replay the Phase 41 D–F Lambert certificates with integer and rational arithmetic."""

import ast
from fractions import Fraction as F
from itertools import product
from math import comb, factorial
from pathlib import Path

from phase41_captwo_audit_sol import audit_zero_float


def audit():
    tree = audit_zero_float(Path(__file__))
    functions = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}
    names = functions | {
        "F", "Path", "SystemExit", "abs", "all", "any", "comb", "enumerate", "factorial", "int",
        "audit_zero_float", "isinstance", "len", "max", "min", "print", "product", "range", "sum",
        "tuple", "zip",
    }
    imports = {
        "fractions": (("Fraction", "F"),), "itertools": (("product", None),),
        "math": (("comb", None), ("factorial", None)), "pathlib": (("Path", None),),
        "phase41_captwo_audit_sol": (("audit_zero_float", None),),
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            assert tuple((a.name, a.asname) for a in node.names) == (("ast", None),)
        if isinstance(node, ast.ImportFrom):
            assert node.level == 0
            assert tuple((a.name, a.asname) for a in node.names) == imports[node.module]
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            assert isinstance(node.left, ast.Constant) and isinstance(node.left.value, int)
            assert isinstance(node.right, ast.Constant) and isinstance(node.right.value, int)
            assert node.right.value >= 0
        if isinstance(node, ast.Call):
            fn = node.func
            if isinstance(fn, ast.Name):
                assert fn.id in names, fn.id
            elif isinstance(fn, ast.Attribute) and isinstance(fn.value, ast.Name) and fn.value.id == "ast":
                assert fn.attr in {"parse", "walk"}
            else:
                assert isinstance(fn, ast.Attribute) and fn.attr in {"append", "bit_count", "bit_length", "read_text"}
    print("Source AST audit passed: 0 float/complex literals, true divisions, or forbidden references")


def power(base, exponent):
    assert isinstance(exponent, int) and exponent >= 0
    out = 1
    while exponent:
        if exponent & 1:
            out *= base
        exponent >>= 1
        if exponent:
            base *= base
    return out


def decimal(value, places, upward=False):
    scale = power(10, places)
    scaled = value * scale
    ticks = -(-scaled // 1) if upward else scaled // 1
    sign = "-" if ticks < 0 else ""
    ticks = abs(ticks)
    return f"{sign}{ticks // scale}.{ticks % scale:0{places}d}"


def enclose(value, places):
    scale = power(10, places)
    return F(value * scale // 1, scale), F(-(-value * scale // 1), scale)


def trim(order, q):
    degree = 64 * order + 128
    assert F(1, 8) + F(2 * degree + 5, 1 << q) < 1
    cutoff = F(1 << q, 8 * order)
    k = cutoff // 1
    single = F(8 * factorial(k), power(cutoff, k))
    band = F(1, 1 << (4 * degree - 2 * order - 2))
    return 2 * (order * single + band), 2 * single


def spill(q, buffer, tilt):
    base = 1 + F(tilt, q)
    assert base >= 2 and buffer >= 0
    return F(1 << tilt, power(base, buffer + 1))


def rectangle_error(width, bins, q, bits):
    """Joint nominal rectangles on up to bins bins, with total prescribed count <= A."""
    a = width * bins
    degree = (4 if a >= 2 * bits + 6 else 8) * a
    order = a + degree + 1
    band_order = 64 * order + 128
    k = (1 << q) // (8 * order)
    assert F(1, 8) + F(2 * band_order + 5, 1 << q) < 1 and k >= 1
    assert power(F(3, 8), 5) < F(1, 1 << 7)
    assert power(F(11, 4), 2) < 8 and power(F(11, 16), 4) < F(1, 4)
    assert F(11, 32) < F(1, 2)
    truncation_bits = a // 2 if degree == 4 * a else (13 * a) // 2
    assert truncation_bits >= bits + 3
    assert (7 * k) // 5 - (48 * order * k).bit_length() >= 3 * a + bits + 3
    assert 4 * band_order - 2 * order - 3 >= 3 * a + bits + 3
    return F(1, 1 << bits)


def poisson(width, stop):
    """Outward endpoints for P(Poisson(width) <= stop)."""
    assert 0 <= stop <= width
    # Even and odd alternating partial sums for exp(-1).
    low = sum(F((-1 if i & 1 else 1), factorial(i)) for i in range(64))
    high = low + F(1, factorial(64))
    grid = 1 << 144
    low = F(low * grid // 1, grid)
    high = F(-(-high * grid // 1), grid)
    assert F(8, 3) < F(1, high) < F(1, low) < F(11, 4)
    term = total = 1
    for i in range(1, stop + 1):
        term = F(term * width, i)
        total += term
    return enclose(power(low, width) * total, 22)[0], enclose(power(high, width) * total, 22)[1]


def guard_void(width, inner, q, tilt):
    error = rectangle_error(inner, 1, q, 60)
    return poisson(inner, 0)[1] + error + spill(q, width - inner, tilt)


def terminal(J, threshold, order, q, pad, tilt):
    assert order - 1 <= threshold < (1 << J)
    nominal = pad + 1
    relative, discard = trim(order, q)
    credit = F((1 + relative) * power(nominal, order), factorial(order) * comb(threshold, order - 1))
    return F(credit + nominal * discard + spill(q, pad, tilt), (1 << J) - threshold)


def differences(values):
    result = []
    while values:
        result.append(values[0])
        values = [b - a for a, b in zip(values, values[1:])]
    return result


def interpolant(nodes, values):
    coefficients = [F(0)] * len(nodes)
    for i, node in enumerate(nodes):
        basis = [values[i]]
        denominator = 1
        for j, other in enumerate(nodes):
            if i != j:
                basis = [a - other * b for a, b in zip([0] + basis, basis + [0])]
                denominator *= node - other
        coefficients = [a + F(b, denominator) for a, b in zip(coefficients, basis)]
    return coefficients


def evaluate(coefficients, x):
    value = 0
    for a in coefficients[::-1]:
        value = x * value + a
    return value


def ramp(x, cap):
    return min(1, max(0, F(-x, cap)))


def discrepancy():
    width, guard, cap, q, center = 390, 52, 28, 12, 8
    nodes = (-61, -60, -35, -21, 0, 26, 27, 56, 57)
    polynomial = interpolant(nodes, [ramp(x, cap) for x in nodes])
    assert all(evaluate(polynomial, x) <= ramp(x, cap) for x in range(-width, 200))
    assert all(d >= 0 for d in differences([-evaluate(polynomial, 200 + i) for i in range(len(nodes))]))
    nominal = differences([evaluate(polynomial, i - width) for i in range(len(nodes))])
    terms = [F(a * power(width, i), factorial(i)) for i, a in enumerate(nominal)]
    delta, discard = trim(len(nodes) - 1, q)
    log_low = sum(F(2, (2 * i + 1) * power(3, 2 * i + 1)) for i in range(8))
    log_high = log_low + F(9, 68 * power(3, 17))
    variance = q * log_high - log_low * log_low
    variance += max(power(q * log_low - center, 2), power(q * log_high - center, 2))
    motion = F(2818, 1000)
    assert motion * motion > variance
    credit = sum(terms) - delta * sum(abs(term) for term in terms)
    void = guard_void(guard, 16, 17, 36)
    directed = credit - F(1 + motion + width * discard, cap) - void
    H = width + guard
    slope = F(directed, H - 1)
    eta = 1 - F(1, 1 << 31)
    gap = min([F(1, 32), directed, F(eta, 4)] +
              [s * slope + F(eta, 1 << (s + 1)) for s in range(2, H)])
    assert 1 - gap < F(998, 1000)
    print("directed", H, ">=", decimal(directed, 12), "D+ <=", decimal(1 - gap, 12, True))
    carry_floor = F(cap * credit - motion - width * discard, width + 1)
    print("carry interval [", decimal(carry_floor, 12), ",", decimal(1 - slope, 12, True), "]")


def recovery(width, bins, degree, q, pad, tilt, J, tail):
    error = rectangle_error(width, 2 * degree, q, 110)
    low, high = poisson(width, width - pad - J - 1)
    assert 0 < low <= high < F(1, 2)
    denominator = sum(comb(bins, i) * power(F(low, 1 - low), i) for i in range(degree + 1))
    norm = sum(comb(bins, i) * power(F(1 + high, 1 - high), i) for i in range(degree + 1))
    W = width * bins
    bound = F(1, denominator) + error * norm * norm
    bound += bins * (width * error + spill(q, pad, tilt) + tail) + F(1, 1 << W)
    assert W < 297500 and bound < F(1970270, 10**9)
    print("recovery", W, "error <=", decimal(bound, 12, True))


def gaps(width, q, pad, tilt, J, tail, inner, guard_q, guard_tilt):
    error = rectangle_error(width, 2, q, 60)
    low = poisson(width, width - pad - J - 1)[0]
    void = guard_void(pad + J, inner, guard_q, guard_tilt)
    both = low * low - error - 2 * (width * error + spill(q, pad, tilt) + tail + void)
    assert 2 * width < 1400 and both > 0
    print("gaps 1 <= g <", 2 * width, "combined >=", decimal(F(both, 2 * width), 15))


def pack(row):
    result = 0
    for a in row:
        result = 2 * result + a
    return result


def residue_counts(raw, count, width):
    M = 1 << width
    frequencies = [0] * M
    residue = pack(raw[1:width + 1]) % M
    for j in range(count):
        frequencies[residue] += 1
        residue = (2 * residue + raw[j + width + 1]) % M
    assert sum(frequencies) == count
    return frequencies


def nonzero_characters(frequencies):
    """Use X^(d/2)+1 for a character of exact order d, avoiding trigonometry."""
    M = len(frequencies)
    d = 2
    nonzero = 0
    while d <= M:
        half = d // 2
        folded = [0] * half
        for i, mass in enumerate(frequencies):
            folded[i % half] += -mass if i & half else mass
        if any(folded):
            nonzero += half
        d *= 2
    return nonzero


def residue_prefix():
    count, width = 1 << 18, 12
    source_end = 2 * (count + width)
    omega = [0] * (source_end + 1)
    for p in range(2, source_end + 1):
        if omega[p] == 0:
            for multiple in range(p, source_end + 1, p):
                omega[multiple] += 1
    assert source_end + 2 - (source_end + 1).bit_length() > count + width
    raw = [0] * (count + width + 1)
    for m in range(1, source_end + 1):
        j = m - omega[m]
        if j < len(raw):
            raw[j] += 1
    assert raw[1] >= 1

    M = 256
    frequencies = residue_counts(raw, count, 8)
    assert F(1, 2) - F(1, M) == F(127, 256)
    assert F(17, 32) - F(1, M) == F(135, 256)
    lower_price = F(sum(r * n for r, n in enumerate(frequencies)), count * M)
    upper_price = F(sum((r - 16 * max(0, r - 240)) * n for r, n in enumerate(frequencies)), count * M)
    # Finite carry correction from the actual weighted raw mean, with no stationarity substitution.
    raw_sum = sum(raw[1:count + 1])
    weighted = sum((sum(raw[1 + i:count + 1 + i]) << (7 - i)) for i in range(8))
    floor_mean = F(weighted, count * M) - lower_price
    parity_bias = F(sum(frequencies[::2]) - sum(frequencies[1::2]), count)
    assert lower_price > F(127, 256) and upper_price < F(135, 256)
    assert parity_bias > 0 and nonzero_characters(frequencies) == 255
    print("finite R8: N", count, "raw mean", F(raw_sum, count), "nonzero characters",
          nonzero_characters(frequencies), "parity bias", parity_bias)
    print("finite R8: mean >=", decimal(lower_price, 12), "floor >=", decimal(floor_mean, 12),
          "upper-carry price <=", decimal(upper_price, 12, True))

    # The last exact integer carry is enclosed by summing the geometric tail bound.
    ending = len(raw) - 1
    low, high = 0, (2 * ending).bit_length() + 2
    digits = [0] * len(raw)
    carry_sum = 0
    for j in range(ending, 0, -1):
        if j <= count + 3:
            assert low == high
            digits[j] = (raw[j] + low) % 2
        low = (raw[j] + low) // 2
        high = (raw[j] + high) // 2
        if j <= count:
            carry_sum += low
    print("finite mean carry", F(carry_sum, count))

    occupancy = [0] * (max(raw) + 2)
    for a in raw[8:count + 8]:
        occupancy[a] += 1
    inverse = 0
    for a, frequency in enumerate(occupancy):
        inverse = 2 * frequency - inverse
        if inverse < 0:
            print("finite dither inverse", a, F(inverse, count))
            break
    assert inverse < 0

    K = 64
    frequencies = residue_counts(raw, count, width)
    source_end = count + width + 100
    assert source_end + 2 < 1 << 100
    budget = F(source_end + 1, count * (K + 1))
    for length, word in ((2, 3), (3, 5), (4, 9)):
        B = 1 << (width - length)
        core = sum(frequencies[word * B:(word + 1) * B - K])
        lower = F(core, count) - budget
        seen = sum(pack(digits[j + 1:j + 1 + length]) == word for j in range(count))
        assert 0 < lower <= F(seen, count)
        print("finite core", f"{word:b}", core, "completed frequency >=", decimal(lower, 12))


def local_checks():
    M = 256
    checked = 0
    for r in range(M):
        for x in range(3 * M + 1):
            assert (r + x) // M <= F(x + max(0, r - 240), 16)
            checked += 1
    # Binary addition from right to left agrees with modular packing, including block carries.
    for row in product(range(4), repeat=5):
        split = pack(row[:2]) + (pack(row[2:]) >> 3)
        assert (pack(row) >> 3) % 4 == split % 4
    for n in range(256):
        assert (2 * n + 1) * (2 * n + 1) * (n + 2) <= 4 * power(n + 1, 3)
    # Nonlinear vector test with signed bits crossing in either direction.
    weights = ((0, 0), (1, 2), (2, 1), (1, 1), (0, 1), (0, 0))
    for u, v, signed in product(product(range(6), repeat=2), product(range(6), repeat=2),
                                product((-1, 1), repeat=2)):
        nominal = [sum(s * weights[i][k] for s, i in zip(signed, u)) for k in range(2)]
        physical = [sum(s * weights[i][k] for s, i in zip(signed, v)) for k in range(2)]
        flux = [sum(s * ((b <= x) - (a <= x)) for s, a, b in zip(signed, u, v))
                for x in range(5)]
        jumps = [(a - c, b - d) for (a, b), (c, d) in zip(weights, weights[1:])]
        assert [b - a for a, b in zip(nominal, physical)] == [
            sum(f * jump[k] for f, jump in zip(flux, jumps)) for k in range(2)
        ]
        gain = max(0, physical[0]) + max(0, -physical[1]) - max(0, nominal[0]) - max(0, -nominal[1])
        budget = sum(max(0, f * a) + max(0, -f * b) for f, (a, b) in zip(flux, jumps))
        assert gain <= budget
    # Main BA-107 tile: all variants end empty and no internal adjacent doubles.
    for k, periods in ((2, (38, 39)), (3, (21, 22)), (4, (18, 19))):
        rho = F(1339103, 10**6 * k)
        for period in periods:
            a = (rho * period - 1) // 1
            assert 1 <= a < a + 1 < period - 1
            for active in (a, a + 1):
                row = (0,) + (1,) * (active - 1) + (2,) + (0,) * (period - active - 1)
                assert max(row) == 2 and row[-1] == 0 and active < 27
    # Odd squarefree residual density >= 5/18 and the long mark is exact.
    assert F(1, 2) - F(1, 2) * (F(1, 9) + F(1, 3)) == F(5, 18)
    mark = (1 << 27) - 1
    assert mark.bit_count() == 27
    assert all((a + b)[i:i + 2] != (2, 2) for a, b in product(((1, 0, 0), (0, 1, 2)), repeat=2)
               for i in range(5))
    print("local checks:", checked, "upper carry cases, 1024 packed blocks, 5184 signed transports, BA-107 tiles")


def main():
    if not __debug__:
        raise SystemExit("Run the verifier with assertions enabled")
    audit()
    local_checks()
    residue_prefix()
    discrepancy()
    tail6 = terminal(6, 61, 34, 13, 28, 29)
    tail7 = terminal(7, 124, 44, 14, 45, 52)
    assert tail6 < F(615, 10**9) and tail7 < F(46, 10**17)
    print("terminal tail upper bounds", decimal(tail6, 15, True), decimal(tail7, 18, True))
    recovery(2800, 48, 10, 38, 54, 41, 6, tail6)
    gaps(275, 25, 48, 46, 7, tail7, 18, 17, 38)
    gaps(325, 26, 45, 40, 7, tail7, 16, 17, 36)


if __name__ == "__main__":
    main()
