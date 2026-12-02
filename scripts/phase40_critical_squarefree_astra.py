"""Replay the Phase 40 critical squarefree certificates using exact arithmetic."""

import ast
from fractions import Fraction as F
from math import factorial
from pathlib import Path


def audit():
    source = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(source)
    functions = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}
    allowed = functions | {
        "F", "Path", "abs", "all", "enumerate", "factorial", "isinstance",
        "int", "len", "max", "min", "print", "range", "sum", "target", "tuple", "zip",
    }
    methods = {"ast.parse", "ast.walk", "read_text", "append", "split"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            assert tuple(alias.name for alias in node.names) == ("ast",)
        if isinstance(node, ast.ImportFrom):
            assert (node.module, tuple(alias.name for alias in node.names)) in {
                ("fractions", ("Fraction",)), ("math", ("factorial",)), ("pathlib", ("Path",)),
            }
        if isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex))
        assert not isinstance(node, (ast.Div, ast.Pow))
        if isinstance(node, ast.Call):
            fn = node.func
            if isinstance(fn, ast.Name):
                assert fn.id in allowed, fn.id
            else:
                assert isinstance(fn, ast.Attribute)
                if isinstance(fn.value, ast.Name) and fn.value.id == "ast":
                    assert "ast." + fn.attr in methods
                else:
                    assert fn.attr in {"read_text", "append", "split"}


def power(base, exponent):
    assert isinstance(exponent, int) and exponent >= 0
    value = 1
    while exponent:
        if exponent & 1:
            value *= base
        base *= base
        exponent //= 2
    return value


def interpolate(nodes, values):
    """Ordinary coefficients of the interpolant, in ascending order."""
    result = [F(0)] * len(nodes)
    for index, (node, value) in enumerate(zip(nodes, values)):
        basis = [F(value)]
        for j, other in enumerate(nodes):
            if j != index:
                basis = [F(left - other * right, node - other)
                         for left, right in zip([0] + basis, basis + [0])]
        result = [a + b for a, b in zip(result, basis)]
    return result


def evaluate(coefficients, n):
    value = 0
    for coefficient in coefficients[::-1]:
        value = n * value + coefficient
    return value


def differences(values):
    first = []
    while values:
        first.append(values[0])
        values = [b - a for a, b in zip(values, values[1:])]
    return first


def ledger(coefficients, lam):
    degree = len(coefficients) - 1
    samples = [evaluate(coefficients, n - lam) for n in range(degree + 1)]
    terms = [F(a * power(lam, i), factorial(i)) for i, a in enumerate(differences(samples))]
    return sum(terms), sum(abs(a) for a in terms)


def trim(order, q):
    a = 64 * order + 128
    assert F(1, 8) + F(2 * a + 5, 1 << q) < 1
    cutoff = F(1 << q, 8 * order)
    degree = cutoff.numerator // cutoff.denominator
    single = F(8 * factorial(degree), power(cutoff, degree))
    band = F(1, 1 << (4 * a - 2 * order - 2))
    return 2 * (order * single + band), 2 * single


def check_envelope(coefficients, lam, target, direction):
    # All forward differences have the required sign beyond the last check.
    assert target in (ramp, counts_as_busy)
    stop = 8 * lam
    for z in range(-lam, stop):
        assert direction * (evaluate(coefficients, z) - target(z)) >= 0
    tail = [direction * (evaluate(coefficients, stop + i) - target(stop + i))
            for i in range(len(coefficients))]
    assert all(a >= 0 for a in differences(tail))


def ramp(z):
    return min(1, max(0, F(-z, 38)))


def counts_as_busy(z):
    return int(z >= -57)


def lower_decimal(value, places=9):
    scale = power(10, places)
    ticks = value * scale // 1
    return f"{ticks // scale}.{ticks % scale:0{places}d}"


def upper_decimal(value, places=9):
    scale = power(10, places)
    return lower_decimal(F(-(-value * scale // 1), scale), places)


def mixed_and_gaps():
    v, guard, lipschitz_den = 441, 80, 38
    nodes = [-43, -31, 0, 36, 37]
    polynomial = interpolate(nodes, [ramp(x) for x in nodes])
    check_envelope(polynomial, v, ramp, -1)
    expected, norm = ledger(polynomial, v)
    relative, omitted = trim(4, 11)
    # 2 atanh(1/3) bounds log(2) on [0.69, 0.70].
    partial = 2 * (F(1, 3) + F(1, 81))
    assert F(69, 100) < partial < partial + F(2, 5 * 243) * F(9, 8) < F(7, 10)
    motion = F(281, 100)
    assert motion * motion > 11 * F(7, 10) + power(8 - 11 * F(69, 100), 2)
    # The old guard is independently replayed with the stronger trim estimate.
    lam = guard - 26
    guard_mean, guard_norm = ledger([0] * 6 + [F(1, power(lam, 6))], lam)
    guard_error, _ = trim(6, 12)
    guard_void = guard_mean + guard_norm * guard_error + F(1, 1 << (26 + 1 - 12))
    credit = lipschitz_den * (expected - relative * norm) - motion - v * omitted
    mixed = F(credit - 1, lipschitz_den) - guard_void
    h = v + guard
    slope = F(mixed, h - 1)
    transition = F(slope, 2)
    eta = 1 - F(1, 1 << 31)
    bands = [min(F(1, 32), min(s - 1, h - 1) * slope + F(eta, 1 << (s + 1)))
             for s in range(2, h)]
    gap = min(F(eta, 4), mixed, min(bands))
    family = transition - F(1, 20001)
    assert lower_decimal(mixed) == "0.055968580" and lower_decimal(gap) == "0.001306021"
    assert lower_decimal(family) == "0.000003818" and lower_decimal(transition) == "0.000053815"
    assert upper_decimal(guard_void) == "0.000128720"
    # The digit-zero bound retains the entire clipped deficit in the telescope.
    carry_floor = F(credit, v + 1)
    assert lower_decimal(carry_floor) == "0.007085288"
    print("mixed521 >=", lower_decimal(mixed), "arc gap >=", lower_decimal(gap))
    print("each transition >=", lower_decimal(transition), "gap family >=", lower_decimal(family))
    print("carry mean >=", lower_decimal(carry_floor), "guard void <=", upper_decimal(guard_void))


def recovery():
    lam, m, q, b, look = 5329, 140, 25, 40, 17
    nodes = [-173, -172, -57, 51, 52, 168, 169]
    polynomial = interpolate(nodes, [counts_as_busy(x) for x in nodes])
    check_envelope(polynomial, lam, counts_as_busy, 1)
    expected, norm = ledger(polynomial, lam)
    relative, omitted = trim(6 * m, q)
    product_error = relative * power(norm, m)
    assert 0 < expected < 1 and product_error < F(1, 1 << 30)
    width = m * lam
    busy = (power(expected, m) + product_error
            + m * (lam * omitted + F(1, 1 << (b + 1 - q)) + F(1, 1 << look)))
    error = busy + F(1, 1 << width)
    assert width == 746060 and upper_decimal(error) == "0.005738176"
    print("W", width, "recovery error <=", upper_decimal(error))


def residue_reference():
    width = 8
    modulus = 1 << width
    # Nonnegative lower masses for the exact Poisson(1) reference.
    exponential = sum(F((-1 if k % 2 else 1), factorial(k)) for k in range(16))
    masses = [F(exponential, factorial(a)) for a in range(15)]
    law = [F(0)] * modulus
    law[0] = F(1)
    for _ in range(width):
        updated = [F(0)] * modulus
        for r, mass in enumerate(law):
            for a, probability in enumerate(masses):
                updated[(2 * r + a) % modulus] += mass * probability
        law = updated
    absolute = F(modulus - 1, modulus)
    upper = sum(F(r, modulus) * p for r, p in enumerate(law)) + absolute * (1 - sum(law))
    tolerance = F(F(1, 2) - F(1, modulus) - upper, absolute)
    assert tolerance > F(13082383, 1000000000) and lower_decimal(tolerance) == "0.013082383"
    print("width-8 residue TV tolerance (strict) >=", lower_decimal(tolerance))


def discrete_checks():
    for width in range(1, 8):
        modulus = 1 << width
        for residue in range(modulus):
            for terminal in range(2 * modulus + 2):
                correction = (residue + terminal) // modulus
                word = (residue + terminal) % modulus
                assert correction == (max(0, terminal - word) + modulus - 1) // modulus
                for denominator in (1, 2, min(16, modulus), modulus):
                    cost = F(terminal, denominator) + max(0, 1 - F(modulus - residue, denominator))
                    assert correction <= cost
    for h in range(3, 20):
        size = 6 * h
        digits = [int(i in (h, 3 * h)) for i in range(1, size + 1)]
        carries = [0] * size
        carries[3 * h - 1] = carries[-2] = 1
        for i in range(3 * h + 1, size - 1):
            carries[i - 1] = 2
        raw = [bit + 2 * carries[i - 1] - carries[i] for i, bit in enumerate(digits)]
        assert min(raw) >= 0 and sum(raw) == size
        assert raw[:3 * h - 1] == digits[:3 * h - 1]
        assert sum(carries[:3 * h - 1]) == 0


def main():
    audit()
    discrete_checks()
    mixed_and_gaps()
    recovery()
    residue_reference()
    print("PASS")


if __name__ == "__main__":
    main()
