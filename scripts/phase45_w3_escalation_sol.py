#!/usr/bin/env python3
"""Replay finite arithmetic in the Phase 45 Wave III proof note."""

from fractions import Fraction
from math import ceil, comb, factorial, floor, gcd, isqrt, lcm, prod


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def valuation(value, prime):
    require(value != 0, "valuation needs a nonzero integer")
    result = 0
    while value % prime == 0:
        value //= prime
        result += 1
    return result


def prime_factors(value):
    factors = []
    for prime in range(2, isqrt(value) + 1):
        if value % prime == 0:
            factors.append(prime)
            while value % prime == 0:
                value //= prime
        if value == 1:
            break
    if value > 1:
        factors.append(value)
    return factors


def floor_log(value, base):
    require(value >= 1 and base >= 2, "invalid integer logarithm")
    exponent = 0
    while value >= base:
        value //= base
        exponent += 1
    return exponent


def ceil_div(numerator, denominator):
    return -(-numerator // denominator)


def interval_error(points, modulus, left, right):
    count = sum(left * modulus <= point < right * modulus for point in points)
    return abs(count - len(points) * (right - left))


def check_cycles():
    intervals = [
        (Fraction(0), Fraction(1, 3)),
        (Fraction(2, 7), Fraction(8, 11)),
        (Fraction(4, 5), Fraction(1)),
        (Fraction(1, 9), Fraction(1, 9)),
    ]
    for base, missing, level, lift in ((6, 5, 5, 4), (5, 12, 3, 2), (2, 15, 3, 4)):
        modulus = missing**level
        primes = prime_factors(missing)
        step = prod(p**valuation(base**lift - 1, p) for p in primes)
        require(modulus % step == 0, "kernel depth exceeds modulus")
        group = [1]
        value = base % modulus
        while value != 1:
            group.append(value)
            value = value * base % modulus
        period = len(group)
        group_set = set(group)
        lifted = {pow(base, lift * shift, modulus) for shift in range(modulus // step)}
        require(lifted == set(range(1, modulus, step)), "wrong CRT kernel generator")
        require(lifted <= group_set, "kernel missing from orbit")

        unit_count = sum(gcd(value, modulus) == 1 for value in range(modulus))
        for frequency in (1, missing, missing**2, modulus // primes[0]):
            divisor = gcd(frequency, modulus)
            reduced = modulus // divisor
            reduced_count = sum(gcd(value, reduced) == 1 for value in range(reduced))
            orbit_size = len({frequency * value % modulus for value in group})
            require(orbit_size * unit_count >= reduced_count * period,
                    "frequency orbit index bound failed")
            require(unit_count <= divisor * reduced_count, "totient ratio bound failed")

        for unit in (1, modulus - 1):
            points = [unit * value % modulus for value in group]
            cosets = len({point % step for point in points})
            require(len(points) == cosets * (modulus // step), "incomplete coset grid")
            for left, right in intervals:
                require(interval_error(points, modulus, left, right) <= cosets,
                        "full-cycle error exceeds grid count")

    # For B = 1 + d modulo d², the orbits of ±1 traverse a single grid in order.
    for step in (5, 12):
        base, modulus, period = 1 + step, step**2, step
        for unit in (1, modulus - 1):
            points = [unit * pow(base, i, modulus) % modulus for i in range(period)]
            for left, right in intervals:
                offset = unit % step
                hits = ceil(right * step - Fraction(offset, step))
                hits -= ceil(left * step - Fraction(offset, step))
                # The hits form one cyclic run. A remainder can first use all the
                # misses for the minimum, or all the hits for the maximum.
                for length in (1, 3, period - 1, period + 3):
                    cycles, remainder = divmod(length, period)
                    minimum = cycles * hits + max(0, remainder + hits - period)
                    maximum = cycles * hits + min(remainder, hits)
                    counts = [sum(left * modulus <= points[(start + i) % period]
                                  < right * modulus for i in range(length))
                              for start in range(period)]
                    require((min(counts), max(counts)) == (minimum, maximum),
                            "incomplete-cycle extrema differ from tight grid bounds")


def check_stoneham_windows():
    require(2**5 < 6**2 and 2 < 3**2, "base-six constants failed")
    for exponent in range(2, 12):
        base = 5 * 2**exponent
        require(5 < 2**(2 * exponent) and gcd(base, 3) == 1,
                "classical infinite-family conditions failed")
    for b, c, g, base in ((3, 5, 5, 6), (2, 3, 3, 20), (3, 5, 3, 6), (3, 10, 4, 6)):
        native_primes = prime_factors(b)
        require(gcd(b, c) == 1 and all(base % p == 0 for p in native_primes),
                "construction prime support failed")
        clearance_rate = max(Fraction(valuation(b, p), valuation(base, p))
                             for p in native_primes)
        require(base**clearance_rate.numerator < b**(g * clearance_rate.denominator),
                "clearance rate leaves no positive-length window")
        missing = prod(p**valuation(c, p) for p in prime_factors(c) if base % p)
        require(1 < missing < g**2, "residual modulus range failed")
        prefix = Fraction(0)
        previous_stop = 0
        supported = prime_factors(base)
        for k in range(1, 6):
            denominator = c**k * b**(g**k)
            next_denominator = c**(k + 1) * b**(g**(k + 1))
            prefix += Fraction(1, denominator)
            require(prefix.denominator == denominator, "Stoneham prefix is not reduced")
            start = max(ceil_div(valuation(denominator, p), valuation(base, p))
                        for p in supported)
            next_start = max(ceil_div(valuation(next_denominator, p), valuation(base, p))
                             for p in supported)
            modulus = missing**k
            stop = min(next_start, floor_log(next_denominator // modulus, base))
            shifted = prefix * base**start
            require(shifted.denominator == modulus, "clearance gave wrong modulus")
            if start:
                require((prefix * base**(start - 1)).denominator != modulus,
                        "clearance was not minimal")
            require(previous_stop <= start, "windows overlap")
            previous_stop = stop
            if stop > start:
                require(2 * modulus * base**(stop - 1) <= next_denominator,
                        "window tail exceeds one residual grid step")
                for offset in (0, min(stop - start - 1, 7), stop - start - 1):
                    rational = shifted * base**offset
                    residue = (shifted.numerator * pow(base, offset, modulus)) % modulus
                    require(rational % 1 == Fraction(residue, modulus),
                            "modular orbit differs from the scaled rational prefix")


def low_digits(value, base, length):
    digits = []
    for _ in range(length):
        value, digit = divmod(value, base)
        digits.append(digit)
    return digits


def check_ternary_stitch():
    prefix = Fraction(0)
    # Exact block counts independently replayed in R8.
    for k, expected_changes in enumerate((0, 0, 1, 2, 0, 0, 0), start=1):
        denominator = 3**k * 2**(3**k)
        next_denominator = 3**(k + 1) * 2**(3**(k + 1))
        third_denominator = 3**(k + 2) * 2**(3**(k + 2))
        prefix += Fraction(1, denominator)
        require(prefix.numerator % 8 == 1, "wrong dyadic numerator class")
        start = floor_log(denominator, 3)
        end = floor_log(next_denominator, 3)
        scale = 3**end
        head = scale * prefix
        updated = head + Fraction(scale, next_denominator)
        lower = floor(updated)
        tail_bound = Fraction(2 * scale, third_denominator)
        replayed_tail = sum(Fraction(scale, 3**j * 2**(3**j)) for j in (k + 2, k + 3))
        require(replayed_tail < tail_bound <= 2 * replayed_tail,
                "ternary floor bound must cover the replayed tail within a factor of two")
        upper = floor(updated + tail_bound)
        require(lower == upper, "next Stoneham prefix did not certify the floor")
        old_digits = low_digits(floor(head), 3, end - start)
        new_digits = low_digits(lower, 3, end - start)
        require(sum(old != new for old, new in zip(old_digits, new_digits)) == expected_changes,
                "ternary block differs from the replayed Hamming count")

        modulus = 2**(3**k)
        period = modulus // 4
        require(pow(3, period, modulus) == 1 and pow(3, period // 2, modulus) != 1,
                "incorrect dyadic period")

    count = 192
    tolerance = Fraction(1, 30)
    offset = Fraction(1, 3**(count - 1))
    for start, near_fixed_point in ((offset, 0), (Fraction(1, 2) + offset, 1),
                                    (1 - offset, 0), (Fraction(1, 7), None)):
        orbit = [(start * 3**n) % 1 for n in range(count)]
        pairs = [floor(9 * point) for point in orbit]
        errors = [Fraction(sum(pair not in (0, 8) for pair in pairs), count),
                  Fraction(sum(pair != 4 for pair in pairs), count)]
        points = sorted(orbit)
        maximum = max(Fraction(i + 1, count) - point for i, point in enumerate(points))
        minimum = min(Fraction(i, count) - point for i, point in enumerate(points))
        clustered = maximum - minimum > 1 - tolerance
        require(clustered == (near_fixed_point is not None),
                "unexpected discrepancy in ternary pair test")
        if near_fixed_point is not None:
            require(0 < errors[near_fixed_point] < tolerance,
                    "clustered ternary orbit must have a small, positive pair defect")


def factorial_sum(last, shift):
    return sum((Fraction(1, factorial(n) + shift(n)) for n in range(2, last + 1)),
               Fraction(0))


def corridor_radius(horizon, cap):
    return Fraction(2 * cap + 1, factorial(horizon)**2 * (horizon * (horizon + 2)))


def check_factorial_corridor():
    for cap in (1, 3):
        shifts = [lambda n: -1, lambda n: 1, lambda n: (n % 2) * 2 - 1]
        if cap == 3:
            shifts.append(lambda n: (n % 7) - 3)
        for shift in shifts:
            for n in range(4, 11):
                for horizon in (n, n + 3, 2 * n):
                    center = factorial_sum(horizon, shift)
                    center += sum(Fraction(1, factorial(j))
                                  for j in range(horizon + 1, 3 * horizon + 1))
                    last = 3 * horizon + 12
                    lower = factorial_sum(last, shift)
                    upper = lower + Fraction(2, last * factorial(last))
                    radius = corridor_radius(horizon, cap)
                    require(center - radius <= lower <= upper <= center + radius,
                            "extended factorial enclosure failed")
                    prefix = factorial_sum(n, shift)
                    require(0 < factorial(n) * (lower - prefix), "tail must be positive")
                    require(factorial(n) * (upper - prefix) < 1, "scaled tail is not subunit")

    n, m, lookahead = 20, 44, 30
    later_radius = corridor_radius(m, 1)
    require(2 * factorial(m) * (corridor_radius(n, 1) + later_radius) >= 1,
            "example has no need for a longer horizon")
    require(2 * factorial(m) * (corridor_radius(lookahead, 1) + later_radius) < 1,
            "longer horizon did not establish the integer propagation test")
    # A single shifted denominator 3!-1 divides N! from N=5 onwards.
    def isolated_shift(index):
        return -int(index == 3)

    for n in range(5, 16):
        scaled = factorial(n) * factorial_sum(n, isolated_shift)
        require(scaled.denominator == 1, "absorbing factorial cut failed")


def check_avoidance():
    for n in range(2, 15):
        q, next_q = factorial(n), factorial(n + 1)
        for delta, next_delta in ((Fraction(2, q*q - 1), Fraction(2, next_q*next_q - 1)),
                                  (Fraction(1, q*(q - 1)),
                                   Fraction(1, next_q*(next_q - 1)))):
            require(next_delta * (n + 1)**2 <= delta, "separation ratio failed")

    cutoff = 12
    centers = [factorial_sum(cutoff, lambda n: -1),
               factorial_sum(cutoff, lambda n: 1 if n == 2 else -1)]
    radius = Fraction(2, cutoff * factorial(cutoff))
    polynomials = [
        {(1, 0): 1, (0, 1): -1},
        {(2, 0): 1, (0, 2): 1, (0, 0): -1},
        {(1, 1): 2, (0, 1): -1, (0, 0): 1},
    ]
    for polynomial in polynomials:
        value = sum(coeff * prod(x**power for x, power in zip(centers, powers))
                    for powers, coeff in polynomial.items())
        slope = sum(abs(coeff) * sum(powers) * 2**(sum(powers) - 1)
                    for powers, coeff in polynomial.items() if sum(powers))
        require(abs(value) > slope * radius, "polynomial avoidance box failed")


def euler_samples(degree, phase):
    coefficients = [Fraction(1)]
    for j in range(degree):
        next_coefficients = [Fraction(0)] * (len(coefficients) + 1)
        for power, coeff in enumerate(coefficients):
            next_coefficients[power] += (phase + power) * coeff
            next_coefficients[power + 1] += (j + 1 - phase - power) * coeff
        coefficients = next_coefficients
    return coefficients


def euler_series_coefficients(degree, phase):
    # Coefficients of (1 - z)^(degree + 1) times the defining power series.
    weights = [(-1)**k * comb(degree + 1, k) for k in range(degree + 1)]
    powers = [(k * phase.denominator + phase.numerator)**degree for k in range(degree + 1)]
    scale = phase.denominator**degree
    return [Fraction(sum(weights[k] * powers[power - k] for k in range(power + 1)), scale)
            for power in range(degree + 1)]


def check_prime_phase():
    families = 0
    for prime in (3, 5, 7, 11, 13):
        for s in range(1, prime - 1):
            if (prime - 1) % (s + 1):
                continue
            families += 1
            degree = prime * s
            width = (degree + 1) // (s + 1)
            require(width * (s + 1) == degree + 1, "incorrect marginal width")

            coefficients = [(-1)**(degree - j) * comb(degree, j) % prime
                            for j in range(degree + 1)]
            support = [j for j, coeff in enumerate(coefficients) if coeff]
            require(support == list(range(0, degree + 1, prime)),
                    "wrong support after polynomial reduction")
            offsets = [i * prime + j for i in range(s + 1) for j in range(width)]
            require(len(offsets) == degree + 1 and offsets[-1] == degree + width - 1,
                    "wrong offset set at the failing length")
            denominators = [prod(t - other for other in offsets if t != other)
                            for t in offsets]
            require(all(valuation(abs(value), prime) == s for value in denominators),
                    "Vandermonde products have different local valuations")
            # Use a nonminimal clearing multiple to exercise primitive normalization.
            common = 2 * lcm(*denominators)
            relation = [common // value for value in denominators]
            divisor = gcd(*relation)
            relation = [value // divisor for value in relation]
            require(gcd(*relation) == 1, "interpolation relation is not primitive")
            require(all(gcd(value, prime) == 1 for value in relation),
                    "primitive relation has an invisible coordinate")

            terms = relation
            for _ in range(degree):
                require(sum(terms) == 0, "moment cancellation failed")
                terms = [term * offset for term, offset in zip(terms, offsets)]
            require(sum(terms) == common // divisor, "top interpolation moment failed")

            for phase in (Fraction(1, 2), Fraction(2, 7)):
                coefficients = euler_samples(degree, phase)
                require(coefficients == euler_series_coefficients(degree, phase),
                        "Euler–Frobenius recursion differs from the defining series")
                folded = [Fraction(0)] * prime
                for j, coefficient in enumerate(coefficients):
                    folded[j % prime] += coefficient
                require(len(set(folded)) > 1, "sample vanished at a primitive pth root")
    require(families == 14, "prime phase family coverage changed")


def main():
    check_cycles()
    check_stoneham_windows()
    check_ternary_stitch()
    check_factorial_corridor()
    check_avoidance()
    check_prime_phase()
    print("Phase 45 Wave III finite certificates passed.")


if __name__ == "__main__":
    main()
