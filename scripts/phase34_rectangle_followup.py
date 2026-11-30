"""Exact finite controls for the cap-two rectangle moment argument."""

from bisect import bisect_left
from fractions import Fraction
from random import Random


def derivative(terms, base):
    """Coefficients of 1 and sqrt(2) for the chart (t, sqrt(2)*t, t+c)."""
    return (
        sum(base**n * (h[0] + h[2]) for n, h in terms),
        sum(base**n * h[1] for n, h in terms),
    )


def nonnegative(x, y):
    """Test x + y*sqrt(2) >= 0 with integer arithmetic."""
    if x >= 0:
        return y >= 0 or x * x >= 2 * y * y
    return y > 0 and x * x <= 2 * y * y


def grouping_control(terms, base, height):
    guess, count = 4, len(terms)
    bound = (2 * count * height) ** guess
    target = 2 * guess**2 * count * height * bound
    gap_budget = 1
    while base**gap_budget < target:
        gap_budget += 1

    remaining = sorted(terms, reverse=True)
    x, y = derivative(terms, base)
    dropped = 0
    while remaining:
        end = 1
        high = low = remaining[0][0]
        while end < len(remaining):
            next_index = remaining[end][0]
            if low - next_index > guess * (high - low) + gap_budget:
                break
            low = next_index
            end += 1

        width = high - low
        assert width <= gap_budget * (guess + 2) ** count
        if derivative(remaining[:end], base) == (0, 0):
            dropped += 1
            remaining = remaining[end:]
            continue

        exponent = low - guess * width
        numerator = base ** max(exponent, 0)
        denominator = 2 * guess * bound * base ** max(-exponent, 0)
        if not nonnegative(x, y):
            x, y = -x, -y
        assert nonnegative(denominator * x - numerator, denominator * y)
        return dropped

    assert (x, y) == (0, 0)
    return dropped


def mixed_frequencies():
    random = Random(34)
    cases = 0
    for base in (2, 3, 10):
        assert grouping_control([(400, (1, 0, -1)), (7, (0, 1, 0))], base, 1) == 1
        assert grouping_control([(401, (1, 0, 0)), (400, (-base, 0, 0))], base, base) == 1
        assert grouping_control([(20, (1, 0, 0)), (20, (-1, 0, 0))], base, 1) == 1
        near_constant = [(360, (1, 0, 0)), (359, (-base, 0, 0)), (7, (-577, 408, 0))]
        assert grouping_control(near_constant, base, 577) == 1
        cases += 4
        for count in range(1, 9):
            for _ in range(64):
                terms = [
                    (random.randrange(10, 400), tuple(random.randrange(-5, 6) for _ in range(3)))
                    for _ in range(count)
                ]
                grouping_control(terms, base, 5)
                cases += 1
    print(f"mixed frequencies: {cases} exact bounds with repeated indices, carries and constant groups")


def mean_brackets():
    # A deterministic coset coordinate, a uniform coordinate, and time counts.
    sites = sorted(map(Fraction, ("0", "0", "1/8", "1/4", "1/4", "1/2", "1/2", "7/8")))
    grid = [Fraction(k, 64) for k in range(65)]
    cumulative = [grid, [Fraction(bisect_left(sites, point), len(sites)) for point in grid]]
    cumulative.append([Fraction(max(0, k - 3), 16) for k in range(17)])
    cases = 0
    for means in cumulative:
        previous = [(0, len(means) - 1)] * len(means)
        for level in range(8):
            bins = {}
            for index, mass in enumerate(means):
                bins.setdefault(int(2**level * mass), []).append(index)
            current = [None] * len(means)
            for indices in bins.values():
                lower, upper = indices[0], indices[-1]
                assert means[upper] - means[lower] <= Fraction(1, 2**level)
                for index in indices:
                    old_lower, old_upper = previous[index]
                    assert old_lower <= lower <= index <= upper <= old_upper
                    current[index] = (lower, upper)
                    cases += 1
            previous = current
    print(f"mean brackets: {cases} exact nested brackets with atoms, plateaus and a terminal bin")


if __name__ == "__main__":
    mixed_frequencies()
    mean_brackets()
