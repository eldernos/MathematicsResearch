"""Exact finite checks for Phase 88 D1 and D4."""

from fractions import Fraction as F
from itertools import permutations, product
from math import comb, floor, gcd, lcm, prod


def require(condition, label):
    if not condition:
        raise SystemExit(f"FAIL: {label}")


def coefficient(first, second, degree):
    return sum(
        a * b
        for i, a in enumerate(first)
        for j, b in enumerate(second)
        if i + j == degree
    )


def multiply(first, second):
    return [
        coefficient(first, second, degree)
        for degree in range(len(first) + len(second) - 1)
    ]


def power(polynomial, exponent):
    value = [1]
    for _ in range(exponent):
        value = multiply(value, polynomial)
    return value


def determinant(matrix):
    size = len(matrix)
    return sum(
        (-1) ** sum(perm[i] > perm[j] for i in range(size) for j in range(i + 1, size))
        * prod(matrix[i][perm[i]] for i in range(size))
        for perm in permutations(range(size))
    )


def determinant_cases():
    numerator, denominator = 3, 2
    shifts = (2, 3)
    numerators = (-7, 11)
    truncation = [0, 1, F(-1, 2)]
    columns = ((0, (0, 0)), (1, (0, 0)), (0, (1, 0)), (0, (0, 1)))
    rows = ((0, 0, (0, 0)), (1, 0, (0, 0)), (1, 2, (0, 0)), (1, 0, (1, 0)))
    cases = (2, 3, 6, 8, 10)
    for base in cases:
        denominators = tuple(5 * base**v for v in shifts)
        direct = []
        cleared = []
        for center, degree, beta in rows:
            direct_row = []
            cleared_row = []
            for height, alpha in columns:
                scale = F(4 * denominator**center) * prod(
                    F(q) ** (a - b) for q, a, b in zip(denominators, alpha, beta)
                )
                if any(b > a for a, b in zip(alpha, beta)):
                    direct_row.append(0)
                    cleared_row.append(0)
                    continue
                polynomial = power([1, 1], height)
                for a, b, p, q in zip(alpha, beta, numerators, denominators):
                    polynomial = multiply(
                        polynomial, power([F(center * p, q), 1, F(-1, 2)], a - b)
                    )
                entry = (
                    F(numerator, denominator) ** (center * height)
                    * prod(comb(a, b) for a, b in zip(alpha, beta))
                    * (polynomial[degree] if degree < len(polynomial) else 0)
                )
                direct_row.append(entry * scale)
                reconstructed = 0
                for gamma in product(*(range(b, a + 1) for a, b in zip(alpha, beta))):
                    terms = [1]
                    for count, b in zip(gamma, beta):
                        terms = multiply(terms, power(truncation, count - b))
                    exponent = sum(v * (g - b) for v, g, b in zip(shifts, gamma, beta))
                    for index in range(height + 1):
                        vector = numerator ** (center * height) * denominator ** (
                            center * (1 - height)
                        ) * comb(height, index) * prod(
                            comb(a, g) * (center * p) ** (a - g)
                            for a, g, p in zip(alpha, gamma, numerators)
                        )
                        if not 0 <= degree - index < len(terms):
                            continue
                        scalar = 4 * terms[degree - index] * prod(
                            q ** (g - b) * comb(g, b)
                            for q, g, b in zip(denominators, gamma, beta)
                        )
                        require(
                            isinstance(vector, int)
                            and F(scalar).denominator == 1
                            and scalar % base**exponent == 0,
                            "integer vector and common whole-base power",
                        )
                        reconstructed += vector * scalar
                cleared_row.append(reconstructed)
            direct.append(direct_row)
            cleared.append(cleared_row)
        require(direct == cleared and determinant(cleared) != 0, "nonzero minor identity")

        # At a single centre, take the constant and X_2 columns at orders 0 and 2.
        # Scaling by one factor of 2 per row gives the independent determinant -2q_2.
        q = denominators[1]
        small_minor = [[2, 2 * numerators[1]], [0, 2 * q * truncation[2]]]
        value = determinant(small_minor)
        require(value == -2 * q and value % base**3 == 0, "positive common exponent")
        require(value % base**5 != 0, "false larger exponent")

    require(F(3, 2) * 5 * 6**2 % 1 == 0, "base factor can mask centre loss")
    require(F(3, 2) % 1 != 0, "centre row scaling cannot be dropped")
    require(F(-5 * 3**3, 2).denominator == 2, "missing jet denominator")
    print("integer minors: bases 2 3 6 8 10; composite power and clearing controls")


def affine_and_margin():
    base, shift, cofactor = 6, 2, 5
    scale, translation, denominator = -3, 7, 11
    written_denominator = cofactor * base**shift
    numerator = 95
    test_log_value = F(7, 19)
    x = (scale * test_log_value + translation) / denominator
    written_p = -(denominator * numerator - translation * written_denominator)
    written_q = abs(scale) * written_denominator
    expected_error = F(denominator, scale) * (F(numerator, written_denominator) - x)
    require(F(written_p, written_q) - test_log_value == expected_error, "affine error sign")
    require(F(-written_p, written_q) - test_log_value != expected_error, "wrong sign")
    require(F(written_p, written_denominator) - test_log_value != expected_error, "wrong scale")
    for d in (2, 10, 100):
        t = F(1, 100 * d)
        a = 1 - t
        eta = t**2
        theta = (a + 2 * t**2) ** 2 + t**2
        gain = a * (1 - eta) - theta
        loss = 1 - a * (1 - eta)
        require((1 + F(1, d)) * gain > loss, "Phase 87 positive margin")
        require((1 + t) * gain < loss, "weaker exponent with unchanged parameters")
    print("affine transformation: negative scale and translation; parameter margin signs")


def frac(value):
    return value - floor(value)


def signed_distance(value):
    return value - floor(value + F(1, 2))


def hit(base, cofactor, point):
    return abs(signed_distance(cofactor * point)) >= F(1, base + 1)


def quiet_and_digits():
    for base in (2, 3, 6, 8, 10):
        threshold = F(1, base + 1)
        cofactor = base - 1
        last = 9
        point = F(2, 3 * (base + 1) * base**last)
        errors = [signed_distance(base**v * point) for v in range(last + 1)]
        require(all(abs(u) < threshold for u in errors), "strictly quiet")
        require(
            all(base * u == next_u for u, next_u in zip(errors, errors[1:])),
            "signed recurrence across quiet run",
        )
        require(
            all(abs(u) < F(1, base ** (last + 1 - v)) for v, u in enumerate(errors)),
            "bound at every shift",
        )
        require(
            signed_distance(base * threshold) == -threshold
            and base * threshold != -threshold,
            "recurrence fails at equality",
        )
        grid = {F(i, 4 * base**2) for i in range(4 * base**2)}
        grid.add(F(1, (base + 1) * cofactor))
        changes_at_equality = 0
        for z in grid:
            first = floor(base * z)
            second = floor(base**2 * z) % base
            if hit(base, cofactor, z):
                require(first != second, "hit gives exact adjacent change")
                changes_at_equality += abs(signed_distance(cofactor * z)) == threshold
        require(changes_at_equality > 0, "equality tested")

    z = F(7, 16)
    require((floor(3 * z), floor(9 * z) % 3) == (1, 0), "ternary change")
    require(not hit(3, 2, z), "a change need not hit")
    for z, alphabet in ((F(1, 4), {0, 2}), (F(1, 8), {0, 1}), (F(5, 8), {1, 2})):
        orbit = {z, frac(3 * z)}
        require(frac(9 * z) == z, "ternary period")
        require({floor(3 * value) for value in orbit} == alphabet, "omitted trit")
        require(all(hit(3, 2, value) for value in orbit), "omitted trit despite hits")
    print("quiet runs and digits: exact boundary; converse and prescribed-trit controls")


def clipped_cover():
    base, d, start, stop = 6, 2, 12, 24
    x = F(1, 2 * base**stop)
    h = floor(stop / (1 + F(1, d)))
    exceptional = {
        n
        for n in range(start, stop)
        if abs(signed_distance(base**n * x)) ** d <= F(1, base**n)
    }
    require(exceptional == set(range(start, h + 1)), "all shifts in exceptional prefix")
    require(h + 1 not in exceptional, "exceptional prefix can stop before quiet run")
    ratio = F(4, 3)
    intervals = [(start, ratio * start), (h, ratio * h)]
    require(intervals[0][1] == h, "last exception on first cover interval boundary")
    require(
        not any(left <= stop - 1 < right for left, right in intervals),
        "undilated cover misses quiet tail",
    )
    require(
        all(any(left <= n and n + 1 <= 4 * right for left, right in intervals)
            for n in range(start, stop)),
        "enlarged cover contains clipped quiet interval",
    )
    print("clipped packing: all exceptional shifts, right boundary and quiet overhang")


def population(points, left, right):
    return sum(left <= value < right for value in points)


def discrepancy_cases():
    base, x, length, width = 3, F(1, 4), 12, 3
    points = [frac(base**v * x) for v in range(length)]
    centers = (2, 6, 10)
    delta = F(1, 2 * (base + 1) * base ** (width - 1))
    blocks = [set(range(n - width + 1, n + 2)) for n in centers]
    require(len(set.union(*blocks)) == len(centers) * (width + 1), "separated blocks")
    for n in centers:
        require(hit(base, base - 1, points[n]), "selected hit")
        for j in range(width):
            require(
                abs(signed_distance(points[n - j + 1] - points[n - j])) > delta,
                "backward pair separation",
            )
    gap = min(length * delta, F(width * len(centers), 2))
    grid = [F(i, 144) for i in range(145)]
    for i, left in enumerate(grid):
        for right in grid[i:]:
            difference = population(points, left, right) - length * (right - left)
            require(difference <= length - gap, "positive discrepancy sign")
            require(-difference <= length - gap, "negative discrepancy sign")
    require(
        population(points, F(1, 144), F(143, 144)) == length,
        "long interval across two complement pieces",
    )
    clustered = tuple(range(20, 40))
    require(len(clustered[::8]) == 3, "cluster count versus spacing")
    require(
        set(range(2, 6)) & set(range(5, 9)) == {5}, "spacing one shorter overlaps"
    )
    constant = [F(1, 4)] * length
    require(
        population(constant, F(1, 4), F(1, 4) + delta / 2) == length,
        "short arc packs all constant-orbit points",
    )
    cut_cluster = [delta / 8, 1 - delta / 8] * (length // 2)
    left, right = delta / 4, 1 - delta / 4
    require(
        right - left > 1 - delta and population(cut_cluster, left, right) == 0,
        "two endpoint clusters can defeat the negative sign without spacing",
    )
    print("discrepancy: both interval signs; clusters, overlap and constant-orbit controls")


def common_cofactor():
    base, chars = 2, (1, 3, 5)
    common = lcm(*chars)
    old = lcm(*chars[:-1])
    require(common // old == chars[-1] // gcd(old, chars[-1]), "cost of extra character")
    require(all(common % k == 0 for k in chars) and 6 % chars[-1] != 0, "common factor")
    for k in chars:
        point = F(1, k * base**12)
        padding = 4
        require(base**padding >= common // k, "ceil padding bound")
        for v in range(8):
            require(
                abs(signed_distance(common * base**v * point))
                <= F(1, base ** (12 - v - padding)),
                "shared exceptional bound",
            )
    require(
        abs(signed_distance(F(common, base**12))) > F(1, base**10),
        "cofactor can invalidate an unpadded bound for a quiet interval",
    )
    two_starts = (F(1, 6), F(1, 3))
    pattern = [[hit(base, k, z) for k in (1, 3)] for z in two_starts]
    require(pattern == [[False, True], [True, False]], "same cell, different hits")
    print("common cofactor: exact lcm cost, shared padding and distinct starts")


def main():
    determinant_cases()
    affine_and_margin()
    quiet_and_digits()
    clipped_cover()
    discrepancy_cases()
    common_cofactor()


if __name__ == "__main__":
    main()
