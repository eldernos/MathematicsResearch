"""Replay the finite checks in the Phase 51 C1 logarithm note."""

from fractions import Fraction
from math import comb, factorial, isqrt, lcm


def check(condition, location):
    if not condition:
        raise ArithmeticError(location)


def primes_through(limit):
    return [
        candidate
        for candidate in range(2, limit + 1)
        if all(candidate % divisor for divisor in range(2, isqrt(candidate) + 1))
    ]


def tables(base, last, coefficient):
    heads = [Fraction(0)]
    grids = [1]
    for k in range(1, last + 1):
        heads.append(base * heads[-1] + Fraction(coefficient(k), k))
        grids.append(lcm(grids[-1], k))
    return heads, grids


def residue(value, modulus):
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def frac(value):
    return value % 1


def in_target(value):
    return Fraction(1, 32) <= frac(value) < Fraction(1, 4)


def finite_log(argument, prime):
    return residue((1 - argument**prime - (1 - argument)**prime) / prime, prime)


def verify_prime_digits(primes, heads, grids):
    binary = 0
    ternary = 0
    shifts = (Fraction(1, 8), Fraction(1, 12), Fraction(-5, 21), Fraction(7, 11))
    ternary_heads, _ = tables(3, 2 * primes[-1], lambda j: 2 * (j % 2))
    for prime in primes:
        if prime == 2:
            continue
        half_log = finite_log(Fraction(1, 2), prime)
        fermat = (2 ** (prime - 1) - 1) // prime
        check(half_log == fermat % prime, ("Fermat quotient", prime))
        for k in range(prime, 2 * prime):
            pole = 2 ** (k - prime)
            predicted = 2**k * half_log + 2 ** (k - 1) * heads[k - prime] / 2 ** (k - prime)
            digit = residue(predicted, prime)
            check(residue(heads[k] - Fraction(pole, prime), prime) == digit, (k, prime))
            numerator = heads[k] * grids[k]
            check(numerator.denominator == 1, ("integer numerator", k))
            lift = (grids[k] // prime) * pole + grids[k] * digit
            check(numerator.numerator % prime**2 == lift % prime**2, ("lift", k, prime))
            for shift in shifts:
                if shift.numerator % prime and shift.denominator % prime:
                    defect = 2**k * shift
                    check(residue(prime * defect, prime) == 0, ("retained pole", k, prime))
                    check(residue(defect, prime) != 0, ("detected shift", k, prime))
            binary += 1
        if prime > 3:
            complete = finite_log(Fraction(1, 3), prime) - finite_log(Fraction(-1, 3), prime)
            for k in range(prime, 2 * prime):
                pole = 2 * 3 ** (k - prime)
                trailing = sum(
                    (Fraction(1, j * 3**j) for j in range(2, k - prime + 1, 2)),
                    Fraction(0),
                )
                digit = residue(3**k * complete + 2 * 3 ** (k - 1) * trailing, prime)
                check(
                    residue(ternary_heads[k] - Fraction(pole, prime), prime) == digit,
                    ("ternary digit", k, prime),
                )
                ternary += 1
    print(f"Fresh-prime lift checks: binary={binary}, ternary={ternary}")


def verify_real_and_local_models(primes, heads, grids):
    matched = 0
    grids_tested = 0
    for prime in primes:
        if prime < 17:
            continue
        k = prime + 1
        grid = grids[k]
        current = int(heads[k] * grid)
        step = prime**2
        lower = Fraction(1, k + 2)
        upper = Fraction(1, k + 1) - Fraction(1, (k + 2) * (k + 3))
        for y in (Fraction(1, 3), Fraction(2, 3), Fraction(2, 5)):
            left = (2**k * y - upper) * grid
            numerator = current + step * ((left - current) // step + 1)
            proxy = Fraction(numerator, grid)
            check(lower < 2**k * y - proxy < upper, ("tail proxy", k, y))
            check((numerator - current) % prime**2 == 0, ("local proxy", k))
            check(frac(proxy) > Fraction(1, 4), ("avoiding proxy", k, y))
            matched += 1
    for k in range(20, 2 * primes[-1], 2):
        fresh = 1
        for prime in primes:
            if k < 2 * prime <= 2 * k:
                fresh *= prime
        if fresh == 1:
            continue
        grid = grids[k]
        cofactor = grid // fresh
        current = int(heads[k] * grid)
        for location in (Fraction(1, 8), Fraction(1, 2)):
            phase_tick = (location * cofactor).__ceil__()
            multiplier = (phase_tick - current // fresh) * pow(fresh, -1, cofactor)
            numerator = current + fresh**2 * (multiplier % cofactor)
            phase = frac(Fraction(numerator, grid))
            offset = Fraction(current % fresh, grid)
            check(phase == frac(offset + Fraction(phase_tick, cofactor)), ("CRT phase", k))
            check(in_target(phase) == (location == Fraction(1, 8)), ("CRT location", k, location))
            check((numerator - current) % fresh**2 == 0, ("CRT modulus", k))
        grids_tested += 1
    print(f"Prime-matched avoiding proxies: {matched}; both locations on tested fresh-prime grids: {grids_tested}")


def verify_cyclotomic_moments(primes, heads, grids):
    blocks = 0
    correlations = 0
    for prime in primes:
        if prime < 5:
            continue
        start = (prime + 1) // 2
        indices = range(start, prime)
        order = next(d for d in range(1, prime) if pow(4, d, prime) == 1)
        modulus = grids[2 * prime - 2]
        cofactor = modulus // prime
        tags = [pow(2, 2 * n - prime, prime) for n in indices]
        for n, tag in zip(indices, tags):
            remainder = heads[2 * n] - Fraction(tag, prime)
            check(cofactor % remainder.denominator == 0, ("pole removed", n, prime))
            for twist in (0, 1, 2, prime - 1):
                translated = heads[2 * n] + Fraction((twist - 1) * 2 ** (2 * n - prime), prime)
                check(frac(translated) == frac(remainder + Fraction(twist * tag, prime)), (n, twist))
            automorphism = 1 + cofactor * pow(cofactor, -1, prime)
            check(
                frac(automorphism * heads[2 * n]) == frac(remainder + Fraction(2 * tag, prime)),
                ("CRT automorphism", n, prime),
            )
        for h in (1, 2, 3):
            for left, tag in enumerate(tags):
                counts = [
                    sum((twist * h * (tag - other)) % prime == 0 for twist in range(prime))
                    for other in set(tags)
                ]
                check(sum(counts) == prime + len(counts) - 1, (prime, left, h))
                check(
                    tags.count(tag) == sum((left - i) % order == 0 for i in range(len(tags))),
                    ("tag collisions", prime, left),
                )
                correlations += len(counts)
        blocks += 1
    print(f"Prime-block CRT and twist orthogonality: {blocks} blocks, {correlations} class pairs")


def atan_sum(inverse, terms):
    return sum(
        (Fraction((-1) ** j, (2 * j + 1) * inverse ** (2 * j + 1)) for j in range(terms)),
        Fraction(0),
    )


def cos_center(phase, pi_center):
    scale = 2**24
    centered = frac(phase + Fraction(1, 2)) - Fraction(1, 2)
    rounded = Fraction(centered * scale // 1, scale)
    argument = 2 * pi_center * rounded
    term = Fraction(1)
    result = term
    for j in range(1, 11):
        term *= -(argument**2) / (2 * j * (2 * j - 1))
        result += term
    return result


def verify_actual_signed_blocks(primes, heads):
    # Machin's identity and the alternating arctangent bounds enclose pi.
    denominator = 10**9
    pi_center = Fraction(3141592653, denominator)
    pi_lower = 16 * atan_sum(5, 10) - 4 * atan_sum(239, 11)
    pi_upper = 16 * atan_sum(5, 11) - 4 * atan_sum(239, 10)
    check(pi_center < pi_lower < pi_upper < pi_center + Fraction(1, denominator), "pi bounds")
    cosine_error = Fraction(1, 10**6)
    check(
        Fraction(8, 2**24) + Fraction(1, denominator) + Fraction(4**22, factorial(22))
        < cosine_error,
        "cosine error",
    )
    root_lower = Fraction(2236067977, denominator)
    root_upper = root_lower + Fraction(1, denominator)
    check(root_lower**2 < 5 < root_upper**2, "sqrt(5) bounds")
    v = (root_lower - 1) / 4
    g0 = Fraction(1, 8) + v / 2
    coefficients = (Fraction(1, 4) + v / 2 + v**2 / 2, Fraction(1, 4) + (v**2 + v) / 2, g0)
    # The sum of coefficient derivatives, including g0, is below 3 for 0 < v < 1/2.
    error = 3 * cosine_error + Fraction(3, 4 * denominator)
    check(sum(coefficients) < 3 and (root_upper - 1) / 4 < Fraction(1, 2), "signed margin error")
    positive = []
    negative = []
    inconclusive = []
    for prime in primes:
        if prime < 5:
            continue
        block = range((prime + 1) // 2, prime)
        centers = [heads[2 * n] - Fraction(1, 6) for n in block]
        total = g0
        for h, coefficient in enumerate(coefficients, 1):
            moment = sum((cos_center(h * center, pi_center) for center in centers), Fraction(0))
            total += coefficient * moment / len(block)
        if total > error:
            positive.append(prime)
        elif total < -error:
            negative.append(prime)
        else:
            inconclusive.append(prime)
    check(len(positive) + len(negative) + len(inconclusive) == len(primes) - 2, "signed coverage")
    check(len(positive) == 27 and negative == [13, 17] and not inconclusive, "signed block certificate")
    print(f"Anchored-head signed blocks (R_{{2n}}): positive={len(positive)}, negative={negative}, inconclusive={inconclusive}")


def verify_logarithm_routes(heads, grids):
    product = (1 - Fraction(1, 4)) ** -2 * (1 + Fraction(1, 8))
    check(product == 2, "binary Machin identity")
    for k in range(1, 25):
        center = heads[k] / 2**k
        degree = k + 4
        poly = Fraction(1)
        term = Fraction(1)
        for j in range(1, degree + 1):
            term *= center / j
            poly += term
        residual = 2 ** (k - 1) * (2 - poly)
        t_lower = Fraction(1, k + 2)
        t_upper = Fraction(1, k + 1)
        check(
            t_lower - t_upper**2 / 2 ** (k + 1)
            < residual
            < t_upper + Fraction(3 * 2 ** (k - 1), factorial(degree + 1)),
            ("exponential residual", k),
        )
        if k & (k - 1) == 0:
            exponent = degree * (k + k.bit_length() - 1)
            factorial_top = factorial(degree)
            exponent += (factorial_top & -factorial_top).bit_length() - 1
            check((2 - poly).denominator % 2**exponent == 0, ("exponential denominator", k))
            check((2 - poly).denominator % 2 ** (exponent + 1) != 0, ("exact exponent", k))
    current = Fraction(0)
    for depth in range(1, 41):
        current += Fraction(3**depth, 2 * 4**depth * depth)
        limit = depth + 1
        exponent = depth + 1
        while limit >= 3:
            limit //= 3
            exponent -= 1
        modulus = 3**exponent
        further = current + sum(
            (Fraction(3**j, 2 * 4**j * j) for j in range(depth + 1, 2 * depth + 1)),
            Fraction(0),
        )
        check(residue(further - current, modulus) == 0, ("3-adic tail", depth))
        grid = 2 * 4**depth * grids[depth]
        while grid % 3 == 0:
            grid //= 3
        check(grid % current.denominator == 0, ("3-free denominator", depth))
    legendre = [sum(comb(m, j) ** 2 * 2**j for j in range(m + 1)) for m in range(33)]
    for m in range(1, len(legendre)):
        v = sum((Fraction(2 * legendre[j - 1] * legendre[m - j], j) for j in range(1, m + 1)), Fraction(0))
        normalized = Fraction(2 ** (m.bit_length() - 1), 2) * v / legendre[m]
        check(residue(normalized, 2) == 1, ("Legendre valuation", m))
    check((1 + Fraction(1, 3)) / (1 - Fraction(1, 3)) == 2, "ternary ln 2")
    check((1 + Fraction(1, 3)) / (1 - Fraction(1, 3)) ** 2 == 3, "ternary ln 3")
    check((1 + Fraction(1, 2)) / (1 - Fraction(1, 2)) == 3, "binary ln 3")
    print("Nonlinear and local checks: 24 exponential residuals, 40 dual-completion heads, 32 Legendre valuations")


def verify_decimal_log(primes):
    argument = Fraction(9, 10)
    depth_factor = 22
    check(10 * argument**depth_factor < 1, "decimal oversampling rate")
    series = [Fraction(0)]
    for j in range(1, 2 * primes[-1]):
        series.append(series[-1] + argument**j / j)
    checks = 0
    for prime in primes:
        if prime < 7:
            continue
        complete = finite_log(argument, prime)
        previous_tag = None
        for n in range((prime + depth_factor - 1) // depth_factor, (2 * prime - 1) // depth_factor + 1):
            depth = depth_factor * n
            head = 10**n * series[depth]
            pole_numerator = 10**n * argument**prime
            tag = residue(pole_numerator, prime)
            regular = 10**n * (complete + argument * series[depth - prime])
            check(
                residue(head - pole_numerator / prime, prime) == residue(regular, prime),
                ("decimal regular digit", prime, n),
            )
            if previous_tag is not None:
                check(tag == 10 * previous_tag % prime, ("decimal tag step", prime, n))
            previous_tag = tag
            checks += 1
    print(f"Oversampled decimal ln(10): {checks} fresh-prime phase checks")


def verify_differences(heads):
    patterns = ((0, 1), (0, 2), (1, 3, 4), (2, 4, 7, 9))
    checks = 0
    for n in range(1, 41):
        for lags in patterns:
            signed = {0: 1}
            for lag in lags:
                shifted = {}
                for j, weight in signed.items():
                    shifted[j + lag] = shifted.get(j + lag, 0) + weight
                    shifted[j] = shifted.get(j, 0) - weight
                signed = shifted
            combined = sum(weight * 4**j for j, weight in signed.items())
            lhs = sum(weight * heads[2 * (n + j)] for j, weight in signed.items())
            correction = sum(
                weight * sum((Fraction(2 ** (2 * j - i), 2 * n + i) for i in range(1, 2 * j + 1)), Fraction(0))
                for j, weight in signed.items()
            )
            check(lhs == combined * heads[2 * n] + correction, ("differencing", n, lags))
            checks += 1
    print(f"Finite-shift phase identities: {checks}")


def main():
    primes = primes_through(127)
    heads, grids = tables(2, 2 * primes[-1], lambda j: 1)
    for k in range(len(heads)):
        explicit = sum((Fraction(2 ** (k - j), j) for j in range(1, k + 1)), Fraction(0))
        check(heads[k] == explicit, ("anchored recurrence", k))
        check(grids[k] % heads[k].denominator == 0, ("anchored lattice", k))
    verify_prime_digits(primes, heads, grids)
    verify_real_and_local_models(primes, heads, grids)
    verify_cyclotomic_moments(primes, heads, grids)
    verify_actual_signed_blocks(primes, heads)
    verify_logarithm_routes(heads, grids)
    verify_decimal_log(primes)
    verify_differences(heads)
    print("PASS (finite identities and countermodel checks)")


if __name__ == "__main__":
    main()
