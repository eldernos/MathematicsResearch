"""Exact finite checks for Phase 62's multibase adversarial exchange."""

import ast
from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path
import sys


checks = 0


def require(condition, label):
    global checks
    if not condition:
        raise RuntimeError(label)
    checks += 1


def audit_source():
    source = Path(__file__).read_bytes()
    require(b"\r" not in source and source.endswith(b"\n"), "source uses pure LF")
    require(not source.startswith(b"\xef\xbb\xbf"), "source has no BOM")
    forbidden_names = {
        "compile", "eval", "exec", "float", "complex", "getattr",
        "setattr", "__import__", "__builtins__",
    }
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Constant):
            require(type(node.value).__name__ not in {"float", "complex"}, "exact literals")
        if isinstance(node, (ast.Name, ast.Attribute)):
            name = node.id if isinstance(node, ast.Name) else node.attr
            require(name not in forbidden_names, "no indirect or inexact arithmetic")
        require(not isinstance(node, (ast.Assert, ast.Div)), "checks survive optimization")


def floor(value):
    return value.numerator // value.denominator


def fract(value):
    return value - floor(value)


def digits(value, base, length):
    remainder = value.numerator % value.denominator
    result = []
    for _ in range(length):
        digit, remainder = divmod(base * remainder, value.denominator)
        result.append(digit)
    return result


def changes(word):
    return [k for k, (a, b) in enumerate(zip(word, word[1:]), start=1) if a != b]


def true_approx(word, base):
    marks = changes(word)
    n = marks[-1] if marks else 0
    prefix = 0
    for digit in word[:n]:
        prefix = base * prefix + digit
    return n, prefix, (base - 1) * prefix + word[n]


def valuation(value, prime):
    require(value != 0, "valuation requires nonzero input")
    count = 0
    while value % prime == 0:
        value //= prime
        count += 1
    return count


def log_floor_power(base, target):
    lower, upper = 0, target.bit_length()
    while upper - lower > 1:
        middle = (lower + upper) // 2
        if base ** middle <= target:
            lower = middle
        else:
            upper = middle
    return lower


def audit_repair():
    repaired_lengths = []
    for power in (32, 320):
        lower = sum((Fraction(1, 6 ** n) for n in (32, 320) if n <= power), Fraction(0))
        upper = lower + Fraction(2, 6 ** (10 * power))
        pad = log_floor_power(12, 6 ** (3 * power + 4)) - 1
        require(pad >= power, "Bugeaud padded length")
        for base, length in ((6, 2 * power + 1), (12, pad + 1)):
            require(digits(lower, base, length) == digits(upper, base, length),
                    "prefix stable on certified residual interval")
        p6 = lower * 6 ** power
        require(p6.denominator == 1 and p6.numerator % 6 == 1, "true 6-prefix")
        r6 = 5 * p6.numerator
        padded12 = lower * 11 * 12 ** pad
        require(padded12.denominator == 1, "second padded numerator is integral")
        require(r6 * 11 * 12 ** pad == padded12 * 5 * 6 ** power, "equation (5.3)")
        require(valuation(r6, 2) == valuation(r6, 3) == 0, "printed orientation fails")
        n, prefix, r = true_approx(digits(lower, 12, pad + 1), 12)
        require(n == power and r == 11 * 2 ** power * p6, "correct true prefix")
        require(r % 12 != 0 and valuation(r, 2) == power, "repair with prime 2")
        repaired_lengths.append((12, 2, n, prefix, r))

    for power in (16, 48, 100):
        value = Fraction(1, 12 ** power)
        n, prefix, r = true_approx(digits(value, 6, 2 * power + 2), 6)
        require(n == 2 * power and 6 ** n > 12 ** power, "reverse true-scale orientation")
        require(r % 6 != 0 and valuation(r, 3) == power, "repair with prime 3")
        repaired_lengths.append((6, 3, n, prefix, r))

    total_windows = 0
    for base, prime, length, prefix, numerator in repaired_lengths:
        reverse = [(prefix // base ** j) % base for j in range(length)]
        repeated = numerator - (base - 1) * prefix
        exponent = valuation(base, prime)
        v = valuation(numerator, prime)
        require(repeated + (base - 1) * sum(a * base ** j for j, a in enumerate(reverse))
                == numerator, "reversed prefix identity")
        for start in range(1, length):
            end = 2 * (start + 2)
            if end >= length or prime ** min(v, exponent * (end + 1)) <= base ** (start + 2):
                break
            shifted = [length - j - 1 for j in range(start, end) if reverse[j] != reverse[j + 1]]
            require(bool(shifted), "valuation forces a reflected change")
            require(min(shifted) >= length - end and max(shifted) <= length - start - 1,
                    "reflected indexing")
            total_windows += 1
    require(12 > 6 and 6 ** 2 > 12, "advantaged primes 3 and 2")
    require(3 ** 2 > 6 and 4 ** 2 > 12, "both rho bounds for (6, 12)")
    return len(repaired_lengths), total_windows


def cdf_gap(points):
    ordered = sorted(points)
    size = len(points)
    high = max(Fraction(i, size) - point for i, point in enumerate(ordered, start=1))
    low = min(Fraction(i, size) - point for i, point in enumerate(ordered))
    return size * (1 - high + low)


def circular_gap(points):
    ordered = sorted(points)
    size = len(points)
    cyclic = ordered + [point + 1 for point in ordered]
    return min(
        size - count + size * (cyclic[start + count - 1] - cyclic[start])
        for start in range(size)
        for count in range(1, size + 1)
    )


def audit_packing():
    arc_samples = 0
    for sample in product(range(5), repeat=4):
        points = [Fraction(a, 5) for a in sample]
        require(cdf_gap(points) == circular_gap(points), "independent circular arc gap")
        arc_samples += 1

    clearance = 0
    for base in range(2, 17):
        for a, b in product(range(base), repeat=2):
            if a == b:
                continue
            left = Fraction((base - 1) * (a * base + b), base ** 2)
            right = left + Fraction(base - 1, base ** 2)
            require(floor(left) == floor(right), "no integer crosses changed-digit cylinder")
            require(min(fract(left), 1 - fract(right)) >= Fraction(1, base ** 2),
                    "weak displacement threshold")
            clearance += 1

    orbits = 0
    for base in (2, 3, 6, 10, 12, 15):
        for value in (Fraction(0), Fraction(1, base + 1), Fraction(81, 173)):
            mass = cdf_gap([fract(value * base ** i) for i in range(64)])
            for width in (1, 2, 4, 8):
                selected = []
                for k in changes(digits(value, base, 65)):
                    if k >= width and (not selected or k - selected[-1] >= width):
                        selected.append(k)
                require(mass >= min(Fraction(64, base ** (width + 2)), 32, width * len(selected)),
                        "packed predecessors including the last possible change")
                orbits += 1
    return arc_samples, clearance, orbits


def audit_bursts():
    cases = 0
    for prime, bases, grid_exponent, probes in (
        (2, (6, 12), 64, (83, 104, 151)),
        (3, (6, 15), 48, (91, 118, 169)),
        (5, (10, 15), 48, (77, 107, 139)),
    ):
        denominator = prime ** grid_exponent
        for probe in probes:
            lower = Fraction(denominator * probe // 1009, denominator)
            horizon = 256
            margin = Fraction(1, 2 * max(bases) ** (horizon + grid_exponent))
            for base in bases:
                width = 1 + log_floor_power(base, horizon)
                require(base ** width >= horizon, "zero window length")
                require((lower * base ** grid_exponent).denominator == 1, "terminating prefix")
                lo = digits(lower, base, horizon + width)
                hi = digits(lower + margin, base, horizon + width)
                require(lo == hi, "right-neighborhood preserves all checked digits")
                hits = changes(lo[:horizon + 1])
                require(len(hits) >= 3 and max(hits) <= grid_exponent, "simultaneous burst")
                points = [fract(lower * base ** i) for i in range(horizon)]
                require(cdf_gap(points) <= grid_exponent + 1, "mass bound on truncation")
                require(sum(any(lo[i:i + width]) for i in range(horizon)) <= grid_exponent,
                        "mass bound witness throughout fractional interval")
                cases += 1

            for base in bases:
                length = 9
                cutoff = (length - 1) // 4
                bad = base * sum(comb(length - 1, j) * (base - 1) ** j
                                 for j in range(cutoff + 1))
                weighted = Fraction(base * (base + 1) ** (length - 1) * 2 ** cutoff,
                                    2 ** (length - 1))
                require(bad <= weighted < base ** length, "exponentially rare low-change words")
    require(2 * 3 ** 4 < 4 ** 4, "common exponential factor is less than one")
    return cases


def audit_dependent():
    cases = 0
    for root, power, horizon in product((2, 3, 6), (1, 2, 5, 17), (16, 64, 137)):
        base = root ** power
        width = 1 + log_floor_power(base, horizon)
        truncation = Fraction(1, root ** 4) + Fraction(1, root ** 16) + Fraction(1, root ** 256)
        # The next support is 65536, so this simpler tail bound is sufficient.
        margin = Fraction(2, root ** (power * (horizon + width) + 4))
        require(power * (horizon + width) + 4 <= 65536, "omitted support beyond checked digits")
        word = digits(truncation, base, horizon + width)
        require(word == digits(truncation + margin, base, horizon + width), "stable grouping")
        groups = {(mark + power - 1) // power for mark in (4, 16, 256)}
        require({i for i, digit in enumerate(word, start=1) if digit} ==
                {i for i in groups if i <= len(word)}, "exact grouped support")
        outside = sum(any(word[i:i + width]) for i in range(horizon))
        require(outside <= len(groups) * width, "each support kills at most width starts")
        cases += 1
    return cases


def main():
    audit_source()
    orientations, windows = audit_repair()
    arcs, clearance, packs = audit_packing()
    bursts = audit_bursts()
    grouping = audit_dependent()
    receipt = (
        f"reverse: {orientations} fixtures, {windows} reflected windows\n"
        f"packing: {arcs} arc samples, {clearance} cylinders, {packs} orbit-width checks\n"
        f"common-prime: {bursts} base/interval burst fixtures\n"
        f"dependent: {grouping} grouping fixtures\n"
        f"PASS {checks} checks\n"
    )
    sys.stdout.buffer.write(receipt.encode("ascii"))


if __name__ == "__main__":
    main()
