"""Exact replay for the Phase 39 critical squarefree carry bounds."""

import ast
from fractions import Fraction as F
from math import comb, factorial
from pathlib import Path


def power(base, exponent):
    assert type(exponent) is int and exponent >= 0
    return base**exponent


def comparison(order, q, band_degree=0):
    """Relative falling-moment error and per-source omission budget."""
    beta = F(1, 1 << q)
    gamma = F(1, 8 * order)
    degree = max(band_degree, 64 * order + 128)
    assert degree % 2 == 0
    assert order * gamma + (2 * degree + 5) * beta < 1
    assert F(3 * order, degree) < F(1, 16)
    tail = F(1, 1 << (4 * degree - 2 * order - 2))
    trim = order * F(beta, gamma)
    return 2 * (trim + tail), 2 * F(beta, gamma)


def spill(q, padding):
    """Upper mean number of crossings beyond the padding."""
    return F(1, 1 << (padding + 1 - q))


def reference(poly, degree, intensity, relative):
    """Poisson mean and absolute error from a falling-factorial ledger."""
    differences = [poly(i) for i in range(degree + 1)]
    mean, error = differences[0], F(0)
    for j in range(1, degree + 1):
        differences = [b - a for a, b in zip(differences, differences[1:])]
        term = differences[0] * F(power(intensity, j), factorial(j))
        mean += term
        error += abs(term)
    return mean, relative * error


def upper_bin_error(width, q, padding, omission):
    return spill(q, padding) + (width + padding) * omission


def guard_bound(width, padding, q, degree):
    relative, _ = comparison(degree, q)
    intensity = width - padding
    assert intensity > 0 and degree % 2 == 0
    mean, error = reference(lambda n: power(n - intensity, degree), degree, intensity, relative)
    return F(mean + error, power(intensity, degree)) + spill(q, padding)


def carry_cap(cap, width, padding, q, degree):
    relative, omission = comparison(degree, q)
    intensity = width + padding
    threshold = 2 * cap + 2
    assert threshold >= degree and width >= 2
    factorial_tail = (1 + relative) * F(power(intensity, degree), factorial(degree) * comb(threshold, degree))
    if threshold > intensity:
        mean, error = reference(lambda n: power(n - intensity, degree), degree, intensity, relative)
        factorial_tail = min(factorial_tail, F(mean + error, power(threshold - intensity, degree)))
    return factorial_tail + upper_bin_error(width, q, padding, omission) + F(1, 1 << (width - 1))


def score_ledger(width, cap, q, padding, roots):
    """The polynomial is positive only when the proxy certifies a deficit."""
    intensity = width + padding
    degree = 1 + 2 * len(roots)
    relative, omission = comparison(2 * degree, q)

    def score(count):
        value = width - cap - count
        for root in roots:
            value *= (count - intensity - root)**2
        return value

    mean, mean_error = reference(score, degree, intensity, relative)
    second, second_error = reference(lambda n: score(n)**2, 2 * degree, intensity, relative)
    return mean, mean_error, second, second_error, upper_bin_error(width, q, padding, omission)


def mixed_certificate(width, cap, q, padding, roots, guard, overflow):
    mean, error, second, second_error, raw_error = score_ledger(width, cap, q, padding, roots)
    assert mean > error
    deficit = F((mean - error)**2, second + second_error) - raw_error
    return deficit, deficit - guard - overflow


def fourth_moment_bound(bins, intensity, q, score, exceptions):
    relative, _ = comparison(12, q)
    mean, _ = reference(score, 3, intensity, relative)
    assert mean > 0
    norms = [F(1)]
    centered = [F(1)]
    for j in range(1, 5):
        value, error = reference(lambda n: power(score(n) - mean, j), 3 * j, intensity, relative)
        centered.append(value)
        norms.append(abs(power(score(0) - mean, j)) + F(error, relative))
    assert centered[1] == 0
    independent = bins * centered[4] + 6 * comb(bins, 2) * centered[2]**2
    # Multiplicities of the five ways four bin labels can coincide.
    error = relative * (bins * norms[4] + 4 * bins * (bins - 1) * norms[3] * norms[1]
                        + 6 * comb(bins, 2) * norms[2]**2
                        + 36 * comb(bins, 3) * norms[2] * norms[1]**2
                        + 24 * comb(bins, 4) * norms[1]**4)
    return F(independent + error, (bins * mean)**4) + exceptions


def raw_excess(cap, q, padding, degree):
    relative, omission = comparison(degree, q)
    assert cap >= degree - 1
    intensity = 1 + padding
    poisson = F(power(intensity, degree), factorial(degree) * comb(cap, degree - 1))
    tail = (1 + relative) * poisson
    if degree % 2 == 0 and cap > intensity:
        mean, error = reference(lambda n: power(n - intensity, degree), degree, intensity, relative)
        tail = min(tail, F(mean + error, power(cap - intensity, degree - 1)))
    return tail + upper_bin_error(1, q, padding, omission)


def pile_parameters(size, bins):
    """Keep huge pile certificates as powers given by their exponents."""
    log_overlap = (2 * size).bit_length()
    exponent = 2 * size * bins * log_overlap
    b = exponent + 5
    while True:
        width = 1 << b
        tags = 4 * size * bins * width
        q = 2 * tags.bit_length() + 10
        if width + 1 >= 3 * q << (exponent + 5):
            break
        b += 1
    degree = 64 * tags + 128
    assert 8 * tags**2 * 128 < 1 << q
    assert 4 * degree - 2 * tags - 2 >= 7
    assert 8 * (2 * degree + 5) < 7 << q
    assert (exponent + 5) * (width + 1) - (bins - 1).bit_length() >= exponent * width + 4
    return width, exponent * width + 4


def weighted_raw(raw):
    value = 0
    for count in raw:
        value = 2 * value + count
    return value


def check_residues():
    for raw, terminal, word in (((0, 3), 0, 3), ((1, 1), 0, 3), ((0, 2), 1, 3),
                                ((0, 0, 5), 0, 5), ((0, 2, 1), 0, 5), ((0, 2, 0), 1, 5)):
        assert (weighted_raw(raw) + terminal) % (1 << len(raw)) == word
    for width in range(1, 8):
        modulus = 1 << width
        for residue in range(modulus):
            for cap in (1, 2, 5, 9):
                outcomes = {(residue + c) // modulus for c in range(cap + 1)}
                end = (residue + cap) // modulus
                assert outcomes == set(range(end + 1))
                if cap < modulus:
                    assert bool(end) == (residue >= modulus - cap)


def finite_prefix(length):
    """Certify a finite prefix by agreeing lower and upper terminal floors."""
    source_limit = length + 64
    omega = bytearray(source_limit + 1)
    for p in range(2, source_limit + 1):
        if omega[p] == 0:
            for n in range(p, source_limit + 1, p):
                omega[n] += 1
    raw = [0] * (source_limit + 1)
    for n in range(1, source_limit + 1):
        raw[n - omega[n]] += 1
    # Every source beyond the cutoff arrives after `length`.
    assert source_limit + 1 - source_limit.bit_length() > length
    tail = weighted_raw(raw[length + 1:])
    denominator = 1 << (source_limit - length)
    upper = tail + source_limit + 2
    assert tail // denominator == upper // denominator
    carry = tail // denominator
    carries = carry
    ones = 0
    words = {3: 0, 5: 0}
    ahead = 0
    for j in range(length, 0, -1):
        bit = (raw[j] + carry) % 2
        ones += bit
        if j < length and (2 * bit + (ahead >> 1)) == 3:
            words[3] += 1
        if j + 1 < length and (4 * bit + ahead) == 5:
            words[5] += 1
        ahead = (2 * bit + (ahead >> 1)) % 4
        carry = (raw[j] + carry) // 2
        carries += carry
    assert ones + carries - 2 * (tail // denominator) + carry == sum(raw[1:length + 1])
    print(f"Finite measurement at N={length}: mean carry={F(carries - carry, length)}, "
          f"11={words[3]}, 101={words[5]}")


def check_models():
    for word, law in (((0, 0, 0, 1), (F(4, 9), F(4, 9), F(1, 9))),
                      ((0, 0, 0, 1, 1, 1), (F(3, 5), F(2, 5), F(0))),
                      ((0, 0, 1, 1, 1, 1), (F(21, 25), F(3, 25), F(1, 25)))):
        length = len(word)
        assert sum(law) == 1
        for z in range(3):
            carries = (1,) + (z,) * (length - 1) + (1,)
            raw = [bit + 2 * left - right for bit, left, right in zip(word, carries, carries[1:])]
            assert all(entry >= 0 for entry in raw)
            assert sum(raw) == sum(word) + 1 + (length - 1) * z
        masses = [sum(word) + 1 + (length - 1) * z for z in range(3)]
        assert sum(p * mass for p, mass in zip(law, masses)) == length
        assert sum(p * (mass - length)**2 for p, mass in zip(law, masses)) == length


def audit_zero_float():
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    checked_power = next(node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == "power")
    dynamic = checked_power.body[1].value
    assert ast.unparse(checked_power.body[0]) == "assert type(exponent) is int and exponent >= 0"
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex))
        elif isinstance(node, ast.Call):
            name = getattr(node.func, "id", getattr(node.func, "attr", ""))
            assert name not in {"float", "round", "complex", "pow"}
        elif isinstance(node, ast.BinOp):
            assert not isinstance(node.op, ast.Div)
            if isinstance(node.op, ast.Pow):
                if node is not dynamic:
                    assert isinstance(node.right, ast.Constant)
                    assert type(node.right.value) is int and node.right.value >= 0


def down(value, scale=10**9):
    units = value * scale
    return F(units.numerator // units.denominator, scale)


def up(value, scale=10**9):
    return -down(-value, scale)


def main():
    audit_zero_float()
    guard = guard_bound(80, 46, 32, 8)
    assert guard < F(170, 10**6)
    overflow_44 = carry_cap(44, 14, 42, 30, 6)
    overflow_48 = carry_cap(48, 14, 42, 30, 6)
    overflow_80 = carry_cap(80, 22, 62, 42, 10)
    overflow_127 = carry_cap(127, 26, 76, 46, 10)
    assert overflow_44 < F(2636, 10**6)
    assert overflow_48 < F(921, 10**6)
    assert overflow_80 < F(217, 10**8)
    assert overflow_127 < F(33, 10**9)
    _, short = mixed_certificate(8000, 48, 78, 88, (19, 175), guard, overflow_48)
    deficit, mixed = mixed_certificate(44000, 44, 62, 72, (277,), guard, overflow_44)
    assert short > F(36, 10**5)
    delta = F(427, 10**4)
    assert mixed > delta
    gap = F(968, 10**9)
    transitions = F(484, 10**9)
    assert F(delta, 44080) > gap and F(delta, 2 * 44079) > transitions
    print(f"Mixed-word floors at 8080 and 44080: {down(short)}, {down(mixed)}")
    print(f"Discrepancy gap >= {gap}; each transition frequency >= {transitions}")

    holes = 45 * F(deficit, 44000)
    excess = raw_excess(128, 44, 60, 12)
    assert holes > F(465, 10**7) and excess < F(223, 10**7)
    assert F(holes - excess, 127) > F(19, 10**8)
    print(f"Raw holes >= {down(holes)}; raw piles >= {down(F(holes - excess, 127))}; "
          f"raw excess above 128 <= {up(excess)}")

    trial_width, q, padding, root = 196608, 136, 161, 664
    upper = trial_width + padding
    lower = trial_width - padding
    _, omission = comparison(12, q)
    raw_error = upper_bin_error(trial_width, q, padding, omission)
    for bins, target in ((384, F(13, 1000)), (512, F(9, 1000))):
        bound = fourth_moment_bound(
            bins, upper, q, lambda n: (trial_width - 80 - n) * (n - upper - root)**2,
            bins * (raw_error + overflow_80) + guard,
        )
        width = bins * upper + 80
        assert bound + F(3, 1 << 33) < target
        print(f"Constant-word mass at width {width} <= {up(bound)}; "
              f"carry error at {width + 32} < {target}")

    bins = 512
    no_hole = fourth_moment_bound(
        bins, upper, q, lambda n: (trial_width - n) * (n - upper - root)**2, bins * raw_error,
    )
    no_pile = fourth_moment_bound(
        bins, lower, q, lambda n: (n - trial_width) * (n - lower + root)**2, bins * spill(q, padding),
    )
    assert no_hole < F(208, 10**5) and no_pile < F(206, 10**5)
    print(f"At width {bins * upper}, no-hole mass <= {up(no_hole)}, no-pile mass <= {up(no_pile)}")

    max_gap = 1 << 22
    family_floor = transitions - F(1 - delta, max_gap - 44080 + 1)
    assert family_floor > F(253, 10**9)
    for size, bins in ((3, 1), (5, 1), (5, 2)):
        width, exponent = pile_parameters(size, bins)
        print(f"{bins} distinct blocks of width {2 * width}: a raw pile >= {size} in each "
              f"has lower frequency >= 2^-{exponent}")
    check_residues()
    check_models()
    finite_prefix(65536)
    print("PASS: exact rational checks and AST zero-float audit")


if __name__ == "__main__":
    main()
