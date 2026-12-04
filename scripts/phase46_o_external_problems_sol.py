"""Exact finite replays for notes/phase46/w1-o-external-problems-sol.md."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import factorial, gcd, isqrt, lcm


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ArithmeticError(message)


def factorial_sum(start: int, end: int) -> Fraction:
    return sum((Fraction(1, factorial(n) - 1) for n in range(start, end + 1)), Fraction())


def corridor(head: int, order: int) -> tuple[Fraction, Fraction, int]:
    end = (order + 1) * (head + 1)
    value = factorial_sum(2, head)
    for n in range(head + 1, end + 1):
        for j in range(1, order + 1):
            value += Fraction(1, factorial(n) ** j)
    radius = Fraction(3, factorial(head + 1) ** (order + 1))
    radius += Fraction(3, factorial(end + 1))
    return value, radius, end


def check_corridors() -> None:
    for n in (3, 5, 8, 12):
        scaled = factorial(n) * factorial_sum(2, n)
        successor = Fraction(scaled.numerator // scaled.denominator + 1, factorial(n))
        previous_radius = Fraction(1)
        for order in (1, 2, 3, 5):
            lower, radius, end = corridor(n, order)
            finite_sum = factorial_sum(2, end + 3)
            upper = finite_sum + Fraction(2, (end + 3) * factorial(end + 3))
            require(lower < finite_sum < upper < lower + radius, "literal tail enclosure")
            require(radius < previous_radius, "higher order must narrow the bound")
            require(not lower < successor < lower + radius, "sampled literal cut should fail")
            previous_radius = radius

    lower_order = corridor(6, 1)[1]
    higher_order = corridor(6, 4)[1]
    require(
        4 * factorial(15) * higher_order < 1 <= 4 * factorial(15) * lower_order,
        "higher order should allow a longer lattice gap without extending the shifted head",
    )

    # Use a common lattice for the exact CRT test at a failed literal cut.
    lower, radius, _ = corridor(3, 1)
    candidate = Fraction(3, 2)
    common = lcm(lower.denominator, candidate.denominator)
    scaled_gap = common * (candidate - lower)
    require(scaled_gap.denominator == 1, "corridor gap must be integral")
    step = 2 * 3 * 5 * 7
    residue = (scaled_gap.numerator - 1) % step + 1
    require(residue >= common * radius, "CRT residue must exclude this cut")


def valuation(number: int, prime: int) -> int:
    result = 0
    while number % prime == 0:
        number //= prime
        result += 1
    return result


def check_factorial_residues_and_decoder() -> None:
    for start, end, primes in ((9, 16, (11, 13)), (105, 113, (107, 109))):
        block = factorial_sum(start, end)
        common = lcm(*(factorial(n) - 1 for n in range(start, end + 1)))
        numerator = block * common
        require(numerator.denominator == 1, "block lcm must clear the sum")
        for prime in primes:
            require(prime > factorial(prime - 1 - start) + 1, "Wilson window")
            hits = [n for n in range(start, end + 1) if (factorial(n) - 1) % prime == 0]
            require(hits == [prime - 2], "protected term must be unique in the block")
            exponent = valuation(factorial(prime - 2) - 1, prime)
            require(valuation(block.denominator, prime) == exponent, "protected valuation")
            require(
                numerator.numerator % prime == (common // (factorial(prime - 2) - 1)) % prime,
                "residue from the Wilson term",
            )

    shifts = (-3, 1, -1, 2, 3, -2, 2, -3, 1)
    q = factorial(6)
    for leading_shift in shifts:
        trial_shifts = (leading_shift,) + shifts
        value = sum(
            (Fraction(1, factorial(n) + shift) for n, shift in enumerate(trial_shifts, 6)),
            Fraction(),
        )
        baseline = sum((Fraction(1, factorial(n)) for n in range(6, 6 + len(trial_shifts))), Fraction())
        decoded = -q**2 * (value - baseline)
        require(abs(decoded - leading_shift) < Fraction(1, 4), "signed decoding margin")
        require(round(decoded + Fraction(1, 9)) == leading_shift, "robust signed decoder")
        require(round(decoded - Fraction(1, 9)) == leading_shift, "robust signed decoder")

    for n in range(6, 15):
        for shift in (-3, -2, -1, 1, 2, 3):
            denominator = factorial(n) + shift
            require(factorial(n) % denominator != 0, "nonzero shift cannot absorb itself")
            require(abs(shift) % gcd(denominator, factorial(n)) == 0, "shared smooth part")


def lambert_sum(base: int, support: tuple[int, ...]) -> Fraction:
    return sum((Fraction(1, base**a - 1) for a in support), Fraction())


def period_points(base: int, value: Fraction) -> list[Fraction]:
    denominator = value.denominator
    start = value.numerator % denominator
    points = [Fraction(start, denominator)]
    residue = base * start % denominator
    while residue != start:
        points.append(Fraction(residue, denominator))
        residue = base * residue % denominator
    return points


def circle_distance(left: Fraction, right: Fraction) -> Fraction:
    delta = abs(left - right) % 1
    return min(delta, 1 - delta)


def check_lambert_law() -> None:
    base = 2
    head = (2, 3, 4)
    support = (*head, 47)
    prefix = lambert_sum(base, head)
    value = lambert_sum(base, support)
    common = lcm(*(base**a - 1 for a in head))
    columns = sum(
        (sum(j % a == 0 for a in head) * Fraction(1, base**j) for j in range(1, lcm(*head) + 1)),
        Fraction(),
    )
    require(prefix * (1 - Fraction(1, base ** lcm(*head))) == columns, "Lambert column identity")
    require(base ** support[-1] > common**3, "Roth gap example")
    require(gcd(value.denominator, base) == 1, "orbit denominator must be coprime to base")

    small_period = period_points(base, prefix)
    large_period = period_points(base, value)
    require(len(small_period) == 12 and len(large_period) == 564, "non-chain orbit periods")
    require(len(set(large_period)) == len(large_period), "period points must be distinct")
    width = common.bit_length()
    require(base ** (width - 1) < common <= base**width, "denominator scale")
    sigma = Fraction(1, support[-1])
    bound = Fraction(2, len(small_period)) + (width + 4) * sigma
    epsilon = Fraction(1, 4 * common)
    failures = sum(
        circle_distance(point, small_period[i % len(small_period)]) >= epsilon
        for i, point in enumerate(large_period)
    )
    require(Fraction(failures, len(large_period)) <= (width + 4) * sigma, "finite coupling bound")
    require(bound < Fraction(1, 2), "cylinder estimate must be nonvacuous")

    for length in (1, 2, 3, 4):
        scale = base**length
        old_counts = Counter(int(scale * point) for point in small_period)
        counts = Counter(int(scale * point) for point in large_period)
        for word in range(scale):
            independent_count = sum(
                (pow(base, n, value.denominator) * value.numerator % value.denominator)
                * scale // value.denominator == word
                for n in range(len(large_period))
            )
            require(counts[word] == independent_count, "periodic word count")
            frequency = Fraction(counts[word], len(large_period))
            old_frequency = Fraction(old_counts[word], len(small_period))
            require(abs(frequency - old_frequency) <= bound, "word-frequency comparison")
            improved_bound = (width + length + 1) * sigma
            require(abs(frequency - old_frequency) <= improved_bound, "cylinder-endpoint bound")

    biased_head = (2, 3)
    biased_period = period_points(base, lambert_sum(base, biased_head))
    digits = [int(base * point) for point in biased_period]
    require(digits == [0, 1, 1, 1, 1, 0], "biased non-chain head")
    first_later_exponent = 101
    biased_common = lcm(*(base**a - 1 for a in biased_head))
    error = (biased_common.bit_length() + 2) * Fraction(2, first_later_exponent)
    require(Fraction(sum(digits), len(digits)) - error > Fraction(1, 2), "strict ones bias")

    lag = lcm(*head)
    mean = sum(
        (circle_distance(point, large_period[(i + lag) % len(large_period)])
         for i, point in enumerate(large_period)),
        Fraction(),
    ) / len(large_period)
    require(0 < mean <= 2 * sigma < Fraction(1, 4), "finite-period rigidity")


def carry_graph(multiplier: int) -> set[tuple[int, int, int, int]]:
    states = [0]
    discovered = {0}
    edges = set()
    for incoming in states:
        for digit in (0, 1):
            outgoing, output = divmod(multiplier * digit + incoming, 3)
            if output in (0, 1):
                edges.add((incoming, digit, output, outgoing))
                if outgoing not in discovered:
                    discovered.add(outgoing)
                    states.append(outgoing)
    return edges


def allowed_ternary(integer: int) -> bool:
    while integer:
        integer, digit = divmod(integer, 3)
        if digit == 2:
            return False
    return True


def check_ternary_structure() -> None:
    require(carry_graph(4) == {(0, 0, 0, 0), (0, 1, 1, 1), (1, 0, 1, 0)}, "4 carry graph")
    require(
        carry_graph(16) == {
            (0, 0, 0, 0), (0, 1, 1, 5), (5, 1, 0, 7),
            (7, 0, 1, 2), (2, 1, 0, 6), (6, 0, 0, 2), (6, 1, 1, 7),
        },
        "16 carry graph",
    )
    for digits in product((0, 1), repeat=8):
        integer = sum(digit * 3**j for j, digit in enumerate(digits))
        adjacent = any(x == y == 1 for x, y in zip(digits, digits[1:]))
        require(allowed_ternary(4 * integer) == (not adjacent), "adjacency criterion")
        require(allowed_ternary(16 * integer) == (integer == 0), "integer termination")

    for k in range(1, 8):
        modulus = 3**k
        period = 2 * 3 ** (k - 1)
        residues = {pow(2, exponent, modulus) for exponent in range(period)}
        require(len(residues) == period and pow(2, period, modulus) == 1, "3-adic lift")
        require(sum(allowed_ternary(r) for r in residues) == 2 ** (k - 1), "suffix count")

    for r in range(3, 9):
        modulus = 2**r
        period = 2 ** (r - 2)
        index = {pow(3, j, modulus): j for j in range(period)}
        require(set(index) == {i for i in range(modulus) if i % 8 in (1, 3)}, "2-adic lift")
        for suffix in (0, 1, 1 + 3**2, 1 + 3):
            for target in range(modulus):
                units = (target - suffix - 1) % 8
                positions = [2 * period * (j + 2) for j in range(units)]
                positions.append(2 * period * (units + 2) + index[(target - suffix - units) % modulus])
                value = suffix + sum(3**position for position in positions)
                require(value % 3**3 == suffix and value % modulus == target, "joint residues")
                require(allowed_ternary(value) and len(positions) <= 8, "isolated extension")
                require(all(y - x > 1 for x, y in zip(positions, positions[1:])), "separated ones")


def check_affine_cantor_maps() -> None:
    for low, high in ((0, 1), (0, 2), (1, 2)):
        # Repeat a finite block indefinitely to get an exact rational control.
        block = (high, low, high, high, low)
        denominator = 3 ** len(block) - 1
        value = Fraction(sum(digit * 3**i for i, digit in enumerate(reversed(block))), denominator)
        transformed = (value - Fraction(low, 2)) * Fraction(2, high - low)
        expected = Fraction(
            sum(2 * (digit == high) * 3**i for i, digit in enumerate(reversed(block))),
            denominator,
        )
        require(transformed == expected and 0 < transformed < 1, "Cantor digit map")

    scale = 10**24
    root = isqrt(2 * scale**2)
    require(root**2 < 2 * scale**2 < (root + 1)**2, "finite sqrt(2) bracket")
    require(root == 1414213562373095048801688, "finite decimal prefix of sqrt(2)")


def main() -> None:
    check_corridors()
    check_factorial_residues_and_decoder()
    check_lambert_law()
    check_ternary_structure()
    check_affine_cantor_maps()
    print("Phase 46 external problems: exact finite checks passed.")


if __name__ == "__main__":
    main()
