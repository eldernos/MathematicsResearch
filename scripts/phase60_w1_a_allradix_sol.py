"""Exact finite checks for the Phase 60 Track A arithmetic."""

import ast
import sys
from fractions import Fraction
from pathlib import Path


def audit(source):
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Assert, ast.Div)):
            raise ValueError(type(node).__name__)
        if isinstance(node, ast.Constant) and type(node.value) not in (
            int, str, bytes, bool, type(None),
        ):
            raise ValueError("unsupported literal")
        if isinstance(node, ast.Name) and node.id in {"float", "complex"}:
            raise ValueError(node.id)
        if isinstance(node, ast.Attribute) and node.attr in {"float", "complex"}:
            raise ValueError(node.attr)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if not isinstance(node.right, ast.Constant) or node.right.value not in (2, 3):
                raise ValueError("use power for variable exponents")


def require(condition, evidence):
    if not condition:
        raise RuntimeError(repr(evidence))


def power(base, exponent):
    require(type(exponent) is int and exponent >= 0, ("natural exponent", exponent))
    result = 1
    factor = base
    while exponent:
        if exponent % 2:
            result *= factor
        exponent //= 2
        factor *= factor
    return result


def nearest(value):
    centered = value + Fraction(1, 2)
    return centered.numerator // centered.denominator


def check_radix_runs():
    runs = 0
    for base in (2, 3, 4, 6, 10, 16):
        threshold = Fraction(1, base + 1)
        for denominator in range(1, 25):
            for numerator in range(-denominator, denominator + 1):
                z = Fraction(numerator, denominator)
                values = [power(base, j) * z for j in range(11)]
                integers = [nearest(value) for value in values]
                errors = [value - integer for value, integer in zip(values, integers)]
                for p in range(len(values)):
                    for t in range(p, len(values)):
                        if abs(errors[t]) >= threshold:
                            break
                        v = integers[p]
                        scale = power(base, t - p)
                        context = (base, z, p, t)
                        require(integers[t] == scale * v, ("integer recurrence", context))
                        require(errors[t] == scale * errors[p], ("signed error", context))
                        approx = Fraction(v, power(base, p))
                        require(z - approx == errors[t] * Fraction(1, power(base, t)),
                                ("rational identity", context))
                        require(abs(z - approx) < threshold * Fraction(1, power(base, t)),
                                ("rational bound", context))
                        runs += 1
        # At equality the consecutive integers differ by one from radix recurrence.
        require(threshold - nearest(threshold) == threshold, ("first endpoint", base))
        next_value = base * threshold
        require(next_value - nearest(next_value) == -threshold, ("second endpoint", base))
        require(nearest(next_value) - base * nearest(threshold) == 1, ("strictness", base))
    # A genuinely nonzero error with an unreduced witness 2/4 in base two.
    z = Fraction(129, 256)
    require(nearest(4 * z) == 2 and nearest(32 * z) == 16, "unreduced witness")
    require(abs(z - Fraction(2, 4)) < Fraction(1, 3 * 32), "unreduced error")
    require(nearest(-z) == -1 and abs(-z + 1) < Fraction(1, 2), "negative lift")
    return runs


def arc_cost(points):
    """Infimum of N times arc length plus the outside count."""
    count = len(points)
    circle = sorted(points)
    lifted = circle + [point + 1 for point in circle]
    return min(
        count * (lifted[start + size - 1] - lifted[start]) + count - size
        for start in range(count)
        for size in range(1, count + 1)
    )


def check_packing():
    schedules = 0
    for eta in (Fraction(9, 8), Fraction(5, 4), Fraction(3, 2), Fraction(2)):
        gap = eta - 1
        inverse_gap = Fraction(gap.denominator, gap.numerator)
        for constant in (0, 1, 4):
            for size in range(1, 8):
                step = eta * size + constant
                previous = 0
                used = set()
                induction_bound = 0
                for j in range(1, 12):
                    bound = eta * (previous + size) + constant
                    hit = bound.numerator // bound.denominator
                    induction_bound = eta * induction_bound + step
                    ceiling = step * (power(eta, j) - 1) * inverse_gap
                    limit = ceiling + step * inverse_gap
                    count = limit.numerator // limit.denominator + 2
                    block = set(range(hit - size + 1, hit + 1))
                    require(previous + size <= hit <= induction_bound == ceiling < limit,
                            ("restart/induction", eta, constant, size, j))
                    require(limit < count - 1 and max(block) < count - 1, ("fit", limit))
                    require(min(block) >= 0 and not used.intersection(block), ("block", hit))
                    used.update(block)
                    require(len(used) == size * j, ("count", size, j))
                    previous = hit
                    schedules += 1
    orbits = 0
    for base in (2, 3, 4):
        for period in (3, 4, 5):
            count = 50
            x = Fraction(1, power(base, period) - 1)
            points = [power(base, n) * x % 1 for n in range(count)]
            hits = [
                n for n, point in enumerate(points[:-1])
                if abs((base - 1) * point - nearest((base - 1) * point))
                >= Fraction(1, base + 1)
            ]
            cost = arc_cost(points)
            for size in (1, 2, 3):
                end = 0
                blocks = 0
                for hit in hits:
                    if end + size <= hit:
                        end = hit
                        blocks += 1
                length = Fraction(1, (base + 1) * power(base, size + 1))
                require(blocks > 0, ("nonempty packed orbit", base, period))
                require(cost >= min(count * length, Fraction(count - 1, 2), size * blocks),
                        ("arc packing", base, period, size, cost))
                orbits += 1
    return schedules, orbits


def check_folded_runs():
    threshold = Fraction(4, 17)
    fixed = Fraction(1, 5)
    runs = 0
    episodes = [0, 0, 0]
    for denominator in range(1, 93):
        for numerator in range(denominator):
            z = Fraction(numerator, denominator)
            values = [power(4, j) * z for j in range(10)]
            distances = [abs(value - nearest(value)) for value in values]
            for p in range(len(values)):
                if distances[p] >= threshold:
                    continue
                switch = p
                for t in range(p + 1, len(values)):
                    a, next_a = distances[t - 1:t + 1]
                    if next_a >= threshold:
                        break
                    if next_a == 4 * a:
                        require(switch == t - 1, ("forbidden fold followed by multiplication", z, p, t))
                        switch = t
                    else:
                        require(next_a == 1 - 4 * a, ("fold", z, p, t))
                    first = power(4, switch - p) * distances[p]
                    final = power(-4, t - switch) * (distances[switch] - fixed)
                    require(distances[switch] == first, ("first run identity", z, p, t))
                    require(distances[t] - fixed == final, ("second run identity", z, p, t))
                    rounded = nearest(values[switch])
                    direction = 1 if values[switch] >= rounded else -1
                    approx = Fraction(5 * rounded + direction, 15 * power(4, switch))
                    error = abs(z * Fraction(1, 3) - approx)
                    require(3 * power(4, t) * error == abs(distances[t] - fixed),
                            ("denominator 15", z, p, t))
                    episodes[0 if switch == t else 1 if switch == p else 2] += 1
                    runs += 1
    require(all(episodes), ("both edge types and mixed runs", episodes))
    for start, expected in (
        (Fraction(4, 17), (Fraction(4, 17), Fraction(1, 17), Fraction(4, 17))),
        (Fraction(31, 128), (Fraction(31, 128), Fraction(1, 32), Fraction(1, 8))),
    ):
        values = [power(4, j) * start for j in range(3)]
        measured = tuple(abs(value - nearest(value)) for value in values)
        require(measured == expected, ("boundary/quarter counterexample", measured))
        require(measured[1] == 1 - 4 * measured[0] and measured[2] == 4 * measured[1],
                ("fold then multiplication", measured))
    return runs


def check_smooth_enclosure():
    for q in range(4, 301):
        require(q ** 2 <= power(2, q), ("bound on q", q))
        require((q + 1) ** 2 < 2 * q ** 2, ("inductive step", q))
    packets = 0
    for exponent in range(2, 9):
        q = power(3, exponent)
        w = 2 * (5 * q // 8)
        require(q <= w + 2 and 4 * w <= 5 * q < 4 * w + 8, ("grid exponent", q, w))
        denominator = q * power(2, w + 2)
        for j in range(1, exponent + 1):
            k = power(3, j)
            require(denominator % (k * power(2, k)) == 0, ("original core", q, k))
        dyadic = power(2, 3 * q)
        width = Fraction(2, 3 * q * dyadic) + Fraction(1, 16 * dyadic)
        require(width < Fraction(1, dyadic), ("width", q))
        require(denominator ** 3 < dyadic ** 2, ("exponent margin", q))
        require(denominator ** 3 * width ** 2 < 1, ("width below Q^(-3/2)", q))
        packets += 1
    return packets


def main():
    audit(Path(__file__).read_text(encoding="utf-8"))
    rejected = 0
    for sample in (
        "v = 1.25", "v = 1j", "v = float(1)", "v = complex(1)",
        "v = builtins.float(1)", "v = builtins.complex(1)", "v = 1 / 2",
        "v /= 2", "assert True", "v = 2 ** -1",
    ):
        try:
            audit(sample)
        except ValueError:
            rejected += 1
        else:
            raise RuntimeError(("accepted forbidden AST", sample))
    print_values = [
        f"AST rejection controls: {rejected}",
        f"Nonhit intervals: {check_radix_runs()}",
    ]
    schedules, orbits = check_packing()
    print_values.extend((
        f"Packing restarts: {schedules}; rational orbit comparisons: {orbits}",
        f"Strict folded intervals with an edge: {check_folded_runs()}",
        f"Smooth enclosure packets: {check_smooth_enclosure()}",
    ))
    sys.stdout.buffer.write(("\n".join(print_values) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
