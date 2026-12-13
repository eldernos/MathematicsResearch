"""Exact finite checks for the Phase 65 higher-degree carry audit."""

import ast
import sys
from fractions import Fraction
from itertools import product
from math import factorial
from pathlib import Path


PREFIX = 384
LOOKAHEAD = 32
DIRECT_TUPLES = 32
CASES = (
    ("BC-05", 1, (-2, 0, 0, 1), (3, 3, 1), 1),
    ("BC-06", 1, (-1, -1, 0, 1), (2, 3, 1), 1),
    ("BC-07", 3, (1, 0, -10, 0, 1), (48, 44, 12, 1), 8),
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_ast(source):
    for node in ast.walk(ast.parse(source)):
        require(not isinstance(node, (ast.Div, ast.Assert)), "AST division or assert")
        if isinstance(node, ast.Constant):
            require(type(node.value).__name__ not in {"float", "complex"}, "AST literal")
        if isinstance(node, ast.Name):
            require(node.id not in {"float", "complex"}, "AST constructor name")
        if isinstance(node, ast.Attribute):
            require(node.attr not in {"float", "complex"}, "AST constructor attribute")


def check_source():
    source = Path(__file__).read_bytes()
    require(b"\r" not in source, "source must use LF")
    check_ast(source)
    forbidden = ("0.5", "2j", "float(1)", "complex(1)", "builtins.float(1)",
                 "1 / 2", "assert True")
    for expression in forbidden:
        try:
            check_ast(expression)
        except ValueError:
            continue
        raise ValueError("AST accepted " + expression)


def poly(coefficients, x):
    value = 0
    for coefficient in reversed(coefficients):
        value = value * x + coefficient
    return value


def binary_prefix(shift, original, weights, constant, horizon):
    # The original polynomial brackets the named root on [shift, shift + 1].
    below, above = Fraction(0), Fraction(1)
    bits = [0]
    for j in range(horizon + 1):
        require(poly(original, shift + below) < 0 < poly(original, shift + above),
                "strict named-root bracket")
        require(above - below == Fraction(1, 1 << j), "dyadic cell width")
        if j == horizon:
            break
        midpoint = (below + above) * Fraction(1, 2)
        sign = poly((0,) + weights, midpoint) - constant
        require(sign == poly(original, shift + midpoint) and sign != 0,
                "translated polynomial and strict midpoint sign")
        bits.append(int(sign < 0))
        if sign < 0:
            below = midpoint
        else:
            above = midpoint
    require(sum((Fraction(bit, 1 << j) for j, bit in enumerate(bits)), Fraction(0))
            == below, "one-based prefix")
    return bits, below, above


def convolution_columns(positions, degree, bound):
    columns = [[1] + [0] * bound]
    for _ in range(degree):
        previous = columns[-1]
        current = [0] * (bound + 1)
        for i in positions:
            for j in range(i, bound + 1):
                current[j] += previous[j - i]
        columns.append(current)
    return columns


def bad_columns(positions, columns, degree, bound):
    repeated = [False] * (bound + 1)
    for i in positions:
        for j in range(2 * i, bound + 1):
            repeated[j] |= columns[degree - 2][j - 2 * i] > 0
    bad = [repeated[j] or any(row[j] > 0 for row in columns[1:degree])
           for j in range(bound + 1)]
    direct_positions = [i for i in positions if i <= DIRECT_TUPLES]
    for order in range(1, degree + 1):
        direct = [0] * (DIRECT_TUPLES + 1)
        direct_repeated = [False] * (DIRECT_TUPLES + 1)
        for indices in product(direct_positions, repeat=order):
            j = sum(indices)
            if j <= DIRECT_TUPLES:
                direct[j] += 1
                direct_repeated[j] |= len(set(indices)) < order
        require(direct == columns[order][:DIRECT_TUPLES + 1], "ordered tuple count")
        if order == degree:
            require(direct_repeated == repeated[:DIRECT_TUPLES + 1], "diagonal columns")
    return bad


def potential(carry, g):
    if carry == g:
        return 4 * g
    if carry == 4 * g:
        return -2 * g
    return 0


def charge(previous, current, g):
    return 6 * previous - 2 * current + potential(previous, g) - potential(current, g)


def check_edges():
    edge_count = 0
    for g in (2, 8):
        delay = g.bit_length() - 1
        clean_run = [1 << t for t in range(delay + 2)]
        require(clean_run[delay] % g == clean_run[delay + 1] % g == 0,
                "warm-up makes both endpoints integral")
        require(clean_run[delay - 1] % g != 0, "one fewer step fails at the left end")
        for previous in range(1, 129):
            for w in range((2 * previous - 1) // 3 + 1):
                current = 2 * previous - 3 * w
                require(current > 0 and previous + current >= 3, "positive clean edge")
                require(charge(g * previous, g * current, g) >= 6 * g + 9 * g * max(w - 1, 0),
                        "three-quarter edge charge")
                edge_count += 1
        short_cycle, long_cycle = (1, 2, 1), (1, 2, 4, 8, 1)
        for cycle in (short_cycle, long_cycle):
            weights = [divmod(2 * x - y, 3) for x, y in zip(cycle, cycle[1:])]
            require(all(w >= 0 and remainder == 0 for w, remainder in weights), "cycle edges")
            mass = sum(3 * g * w for w, _ in weights)
            excess = sum(3 * g * max(w - 1, 0) for w, _ in weights)
            require(4 * mass == 6 * g * (len(cycle) - 1) + 3 * excess, "sharp cycle")
    return edge_count


def check_intervals(bits, r, bad, total, carries, weights, g):
    bound = len(carries) - 1
    degree = len(weights)
    delay = g.bit_length() - 1
    threshold = 3 * g
    floor = threshold // 2
    tail_bound = sum(weights) * {3: 11, 4: 51}[degree]
    global_error = (floor * ((delay + 2) * degree + delay + 1)
                    + tail_bound + sum(weights[:-1]))
    support = [0]
    for bit in bits[1:bound + 1]:
        support.append(support[-1] + bit)
    for j, carry in enumerate(carries):
        require(0 < carry <= tail_bound * (1 + support[j] ** (degree - 1)), "carry cap")

    interval_count = 0
    odd_tails = 0
    for left in range(bound):
        bad_count = runs = age = unsettled = 0
        retained = odd = before_pair = retained_sum = 0
        all_before = column_sum = lower_sum = excess_sum = charge_sum = 0
        for right in range(left + 1, bound + 1):
            previous, current = carries[right - 1:right + 1]
            if bad[right]:
                bad_count += 1
                age = 0
            else:
                runs += int(age == 0)
                age += 1
                require(total[right] == r[right] and r[right] % threshold == 0,
                        "good column permutation factor")
                require(current % g == (2 * previous) % g, "carry congruence on good column")
                if age >= delay:
                    require(current % g == 0, "warm-up endpoint divisible")
                if age > delay:
                    require(previous % g == current % g == 0, "settled endpoints")
                    require(previous + current >= 3 * g, "settled edge floor")
                    retained += 1
                    retained_sum += previous
                    if age > delay + 1:
                        require(before_pair + previous >= 3 * g, "paired preceding carries")
                    before_pair = previous
                    odd += 1 if (age - delay) % 2 else -1
            settled = not bad[right] and age > delay
            unsettled += int(not settled)
            if odd:
                odd_tails += 1
            all_before += previous
            column_sum += r[right]
            lower_sum += total[right] - r[right]
            excess = max(r[right] - threshold, 0)
            excess_sum += excess
            edge_charge = charge(previous, current, g)
            charge_sum += edge_charge
            require(edge_charge >= 6 * g + 3 * excess - 12 * g * int(not settled),
                    "charge including unsettled columns")

            size = right - left
            power = support[right] ** (degree - 1)
            require(bad_count <= degree * power and runs <= bad_count + 1, "run count")
            require(unsettled == size - retained and unsettled <= bad_count + delay * runs,
                    "run warm-up count")
            require(odd <= runs and retained_sum >= floor * (retained - odd), "odd-run loss")
            require(all_before >= retained_sum and 0 <= lower_sum <= sum(weights[:-1]) * power,
                    "discarded carries and lower mass")
            boundary = carries[left] - current
            require(column_sum + lower_sum == all_before + boundary, "carry telescoping")
            require(column_sum >= floor * size - global_error * (1 + power), "interval floor")
            require(4 * (column_sum + lower_sum) == charge_sum + 2 * boundary
                    - potential(carries[left], g) + potential(current, g), "charge telescoping")
            require(4 * column_sum >= 6 * g * size + 3 * excess_sum - 12 * g * unsettled
                    + 2 * boundary - potential(carries[left], g) + potential(current, g)
                    - 4 * lower_sum, "interval excess")
            interval_count += 1
    require(interval_count == bound * (bound + 1) // 2, "interval coverage")
    return interval_count, sum(bad), carries[-1], odd_tails


def check_synthetic_runs():
    # Synthetic carry data, with support sizes used only for the finite error envelope.
    result = []
    for _, _, _, weights, _ in (CASES[0], CASES[2]):
        g = factorial(len(weights)) // 3
        delay = g.bit_length() - 1
        r, total, carries, bad = [0], [0], [1], [False]
        for length in (3, 4, 1):
            reset = 2 * carries[-1] - 1
            r.append(reset)
            total.append(reset)
            carries.append(1)
            bad.append(True)
            for column in [0] * delay + [3 * g * (i % 2) for i in range(length)]:
                r.append(column)
                total.append(column)
                carries.append(2 * carries[-1] - column)
                bad.append(False)
        bits = [0] + [1] * (len(r) - 1)
        intervals, excluded, _, odd = check_intervals(bits, r, bad, total, carries, weights, g)
        require(excluded == 3 and odd > 0, "synthetic odd-run coverage")
        result.append(f"g={g} intervals={intervals} odd_tail_intervals={odd}")
    return result


def audit_case(case):
    name, shift, original, weights, constant = case
    bits, below, above = binary_prefix(shift, original, weights, constant, PREFIX + LOOKAHEAD)
    positions = [j for j in range(1, PREFIX + 1) if bits[j]]
    degree = len(weights)
    columns = convolution_columns(positions, degree, PREFIX)
    bad = bad_columns(positions, columns, degree, PREFIX)
    total = [sum(weight * columns[order][j] for order, weight in enumerate(weights, 1))
             for j in range(PREFIX + 1)]
    carries = [constant]
    scaled_prefix = 0
    lower, upper = poly((0,) + weights, below), poly((0,) + weights, above)
    for j in range(1, PREFIX + 1):
        carries.append(2 * carries[-1] - total[j])
        scaled_prefix += Fraction(total[j], 1 << j)
        require(0 < (lower - scaled_prefix) * (1 << j) < carries[-1]
                < (upper - scaled_prefix) * (1 << j), "positive tail bracket")
    g = factorial(degree) // 3
    intervals, excluded, last, odd = check_intervals(bits, columns[-1], bad, total, carries, weights, g)
    return (f"{name} d={degree} bits={PREFIX} ones={len(positions)} bad={excluded} "
            f"T_last={last} intervals={intervals} odd_tail_intervals={odd}")


def atomic_convolution(left, right):
    result = {}
    for x, a in left.items():
        for y, b in right.items():
            result[x + y] = result.get(x + y, 0) + a * b
    return result


def check_normalization():
    # The atom at zero tests the closed/open distinction unavailable in raw digits.
    grid = 12
    counts = {0: 2, 2: 1, 3: 1, 8: 1, 12: 1}
    mass = sum(counts.values())
    m = Fraction(7, 5)
    probability = {Fraction(j, grid): Fraction(a, mass) for j, a in counts.items()}
    measure = {x: m * a for x, a in probability.items()}
    endpoints = tuple(sorted({Fraction(j, 2 * grid) for j in range(2 * grid + 1)}
                             | {Fraction(1, 7), Fraction(4, 7)}))
    interval_count = 0
    for degree in (3, 4):
        raw, unit, scaled = {0: 1}, {0: 1}, {0: 1}
        for _ in range(degree):
            raw = atomic_convolution(raw, counts)
            unit = atomic_convolution(unit, probability)
            scaled = atomic_convolution(scaled, measure)
        require(sum(unit.values()) == 1 and sum(scaled.values()) == m ** degree, "mass powers")
        reciprocal = Fraction(5, 7) ** degree
        require(reciprocal * m ** degree == 1, "reciprocal domination scaling")
        for j, coefficient in raw.items():
            x = Fraction(j, grid)
            require(unit[x] == Fraction(coefficient, mass ** degree)
                    and reciprocal * scaled[x] == unit[x], "both atomic rescalings")
        for u in endpoints:
            for v in endpoints:
                if u >= v:
                    continue
                lattice_mass = sum(a for j, a in raw.items() if u * grid < j <= v * grid)
                scaled_mass = sum(a for x, a in scaled.items() if u < x <= v)
                unit_mass = sum(a for x, a in unit.items() if u < x <= v)
                require(unit_mass == Fraction(lattice_mass, mass ** degree)
                        and reciprocal * scaled_mass == unit_mass, "half-open endpoint transfer")
                if u == 0:
                    require(sum(a for x, a in unit.items() if 0 <= x <= v)
                            == unit_mass + probability[0] ** degree, "closed left endpoint atom")
                interval_count += 1
    squared = atomic_convolution(measure, measure)
    restricted = {x: a for x, a in squared.items() if x <= 1}
    require(sum(restricted.values()) < m ** 2, "restriction loses exterior mass")
    restored = atomic_convolution(restricted, restricted)
    require({x: a for x, a in restored.items() if x <= 1}
            == {x: a for x, a in scaled.items() if x <= 1},
            "divisor restriction at both endpoints")
    return interval_count


def check_radicals():
    phase_52 = (Fraction(57, 50), Fraction(229, 200))
    phase_54 = (Fraction(231, 200), Fraction(117, 100))
    phase_55 = (Fraction(289, 250), Fraction(117107, 100000))
    strongest = (phase_55[0], Fraction(585561, 500000))
    phase_64 = (Fraction(51, 50), Fraction(33, 32))
    for old, first, second, third in zip(phase_64, phase_52, phase_54, phase_55):
        require(old < first < second < third, "history in one normalization")
    require(strongest[1] - phase_55[1] == Fraction(13, 250000), "quartic certificate upgrade")
    targets = ((3, 3 * phase_55[0], Fraction(867, 250), 1513653),
               (4, 12 * phase_55[1], Fraction(351321, 25000), 1936159),
               (4, 12 * strongest[1], Fraction(1756683, 125000), 1936180))
    output = []
    scale = 10 ** 6
    for degree, mass, expected, decimal in targets:
        require(mass == expected, "radicand normalization")
        gap = mass.numerator * scale ** degree - mass.denominator * decimal ** degree
        require(gap > 0, "strict radical floor")
        require(mass.numerator * scale ** degree < mass.denominator * (decimal + 1) ** degree,
                "six-decimal floor is maximal")
        output.append(f"d={degree} radicand={mass} > ({decimal}/{scale})^{degree} gap={gap}")
    return output


def main():
    check_source()
    rows = ["Phase 65 H exact finite checks", f"AST OK; synthetic clean edges={check_edges()}"]
    rows.extend("synthetic " + result for result in check_synthetic_runs())
    rows.extend(audit_case(case) for case in CASES)
    rows.append(f"normalization half-open atomic intervals={check_normalization()}")
    rows.extend(check_radicals())
    sys.stdout.buffer.write(("\n".join(rows) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
