#!/usr/bin/env python3
"""Replay the finite arithmetic in the Phase 45 O4–O11 report."""

from fractions import Fraction
from itertools import accumulate
from math import factorial, gcd, lcm, prod


def require(condition, message="Exact replay check failed."):
    if not condition:
        raise AssertionError(message)


def floor(value):
    return value.numerator // value.denominator


def ceil(value):
    return -floor(-value)


def fract(value):
    return value - floor(value)


def circle_distance(left, right):
    difference = fract(left - right)
    return min(difference, 1 - difference)


def valuation(value, prime):
    require(value > 0)
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def prime_support(value):
    primes = []
    candidate = 2
    while candidate * candidate <= value:
        if value % candidate == 0:
            primes.append(candidate)
            while value % candidate == 0:
                value //= candidate
        candidate += 1
    if value > 1:
        primes.append(value)
    return primes


def floor_log(base, value):
    exponent = 0
    while value >= base:
        value //= base
        exponent += 1
    return exponent


def ceil_log(base, value):
    return floor_log(base, value - 1) + 1 if value > 1 else 0


def tail_upper(next_denominator, following_denominator):
    return Fraction(following_denominator,
                    next_denominator * (following_denominator - next_denominator))


def check_ternary_stoneham():
    denominators = [1] + [3**k * 2**(3**k) for k in range(1, 10)]
    prefixes = [Fraction(0)] + list(accumulate(Fraction(1, d) for d in denominators[1:]))
    numerator = 1
    carry_cases = set()
    for k in range(1, 6):
        m = 3**k
        q = 2**m
        require(numerator % 8 == numerator % 3 == 1)
        require(Fraction(numerator, denominators[k]) == prefixes[k])
        next_numerator = 1 + 3 * 2**(2 * m) * numerator
        require(Fraction(next_numerator, denominators[k + 1]) == prefixes[k + 1])
        upper = tail_upper(denominators[k + 1], denominators[k + 2])
        following_upper = tail_upper(denominators[k + 2], denominators[k + 3])
        enclosure_hi = prefixes[k + 2] + tail_upper(denominators[k + 3], denominators[k + 4])
        enclosure_lo = prefixes[k + 2]
        require(Fraction(1, denominators[k + 1]) < enclosure_lo - prefixes[k] < upper)

        start = ceil_log(3, denominators[k])
        stop = ceil_log(3, denominators[k + 1])
        summed_scale = (3**stop - 3**start) // 2
        require(summed_scale == sum(3**n for n in range(start, stop)))
        require(summed_scale * upper < 2)
        for n in range(start, stop):
            exact_prefix = fract(3**n * prefixes[k])
            finite_orbit = fract(3**n * enclosure_lo)
            error = 3**n * upper
            for center in (Fraction(0), Fraction(1, 2)):
                require(abs(circle_distance(exact_prefix, center)
                           - circle_distance(finite_orbit, center)) <= error)

        for n in range(m, 3 * m):
            prefix_residue = pow(3, n - k, q) * numerator % q
            scaled_prefix = 3**n * prefixes[k]
            require(fract(scaled_prefix) == Fraction(prefix_residue, q))
            for width in (1, 2, 5):
                word_scale = 3**(n + width)
                modulus = 3**width
                integral, residue = divmod(3**(n + width - k) * numerator, q)
                delta = Fraction(word_scale, denominators[k + 1])
                carry = floor(Fraction(residue, q) + delta)
                require(floor(word_scale * prefixes[k + 1]) == integral + carry)
                require((carry != 0) == (Fraction(residue, q) + delta >= 1))
                require(((integral + carry) % modulus != integral % modulus) == (carry % modulus != 0))
                residue_class = residue % 8
                require(residue_class in (1, 3))
                worst_residue = q - 8 + residue_class
                require((Fraction(worst_residue, q) + delta < 1) == (q * delta < 8 - residue_class))
                if word_scale * following_upper < Fraction(1, 2**(3 * m)):
                    require(floor(word_scale * enclosure_lo) == integral + carry)
                    require(floor(word_scale * enclosure_hi) == integral + carry)
                    carry_cases.add((carry > 0, carry >= modulus))
        numerator = next_numerator
    require(carry_cases == {(False, False), (True, False), (True, True)})

    for h in range(1, 181):
        require(valuation(3**h - 1, 2) == (1 if h % 2 else 2 + valuation(h, 2)))
    for m in range(3, 13):
        q = 2**m
        period = q // 4
        orbit = [pow(3, h, q) for h in range(period)]
        require(len(set(orbit)) == period and pow(3, period, q) == 1)
        require(set(orbit) == set(range(1, q, 8)) | set(range(3, q, 8)))
        for length in (1, 2, 3):
            scale = 3**length
            for word in range(scale):
                lo, hi = Fraction(word, scale), Fraction(word + 1, scale)
                count = sum(word <= scale * residue // q < word + 1 for residue in orbit)
                grid_count = sum(ceil((q * hi - r) * Fraction(1, 8))
                                 - ceil((q * lo - r) * Fraction(1, 8)) for r in (1, 3))
                require(count == grid_count)
                require(abs(count - period * (hi - lo)) <= 2)
    print("O4: ternary numerator, tail, carry and dyadic cycle identities")


def check_radix_windows():
    examples = [
        (2, 3, 1, 3, 6), (12, 5, 1, 5, 30), (2, 3, 1, 9, 30),
        (6, 2, 1, 2, 6), (3, 5, 1, 5, 6), (2, 3, 1, 3, 3),
        (2, 3, 2, 3, 10), (4, 6, 2, 6, 12),
    ]
    for b, c, s, g, base in examples:
        base_primes = prime_support(base)
        source_primes = prime_support(b * c)
        cofactor = prod(p**valuation(c, p) for p in source_primes if p not in base_primes)
        last_prefix = Fraction(0)
        last_denominator = 1
        last_numerator = 0
        for k in range(1, 4):
            denominator = c**k * b**(s * g**k)
            following = c**(k + 1) * b**(s * g**(k + 1))
            third = c**(k + 2) * b**(s * g**(k + 2))
            numerator = 1 + (denominator // last_denominator) * last_numerator
            prefix = last_prefix + Fraction(1, denominator)
            require(prefix == Fraction(numerator, denominator))
            require(prefix.denominator == denominator)
            require(gcd(numerator, b * c) == 1)
            start = max(ceil(Fraction(s * g**k * valuation(b, p) + k * valuation(c, p),
                                      valuation(base, p))) for p in base_primes)
            support_part = prod(p**valuation(denominator, p) for p in base_primes)
            residual = denominator // support_part
            require(base**start % support_part == 0)
            if start:
                require(base**(start - 1) % support_part != 0)
            stop = floor_log(base, following) - k
            for n in {0, max(0, start - 1), start, start + 1, max(0, stop - 1)}:
                scaled = fract(base**n * prefix)
                require(scaled.denominator == denominator // gcd(denominator, base**n))
                if n >= start:
                    require(scaled.denominator == residual)
            if set(prime_support(b)) <= set(base_primes):
                require(residual == cofactor**k)
            if start < stop:
                upper = tail_upper(following, third)
                partial_tail = Fraction(1, following) + Fraction(1, third)
                require(Fraction(1, following) < partial_tail < upper)
                require(base**(stop - 1) * upper < Fraction(1, base**k))
                if residual == 1:
                    require(fract(base**(stop - 1) * (prefix + partial_tail)) < Fraction(1, base**k))
            last_prefix, last_denominator, last_numerator = prefix, denominator, numerator

    for b, c, base in ((2, 3, 6), (12, 5, 30), (2, 3, 30), (18, 5, 30)):
        b_ratios = [Fraction(valuation(base, p), valuation(b, p)) for p in prime_support(b)]
        c_ratios = [Fraction(valuation(base, p), valuation(c, p)) for p in prime_support(c)]
        t = lcm(*(ratio.denominator for ratio in b_ratios + c_ratios))
        p, q = floor(t * min(b_ratios)), floor(t * min(c_ratios))
        remainder = base**t // (b**p * c**q)
        require(base**t == b**p * c**q * remainder)
        require(remainder % b and remainder % c)
        require((base**t < b**(c * p)) == (c**q * remainder < b**((c - 1) * p)))
    require(2**8 > 6**3 and 6 < 3**5 and 30 < 2**9)
    for base, u, t, max_k in ((6, 5, 1, 5), (10, 21, 6, 3), (3, 2, 2, 10)):
        valuations = {p: valuation(base**t - 1, p) for p in prime_support(u)}
        d = prod(p**v for p, v in valuations.items())
        for k in range(1, max_k + 1):
            modulus = u**k
            if modulus % d:
                continue
            kernel = {pow(base**t, j, modulus) for j in range(modulus // d)}
            require(kernel == set(range(1, modulus, d)))
            require(pow(base**t, modulus // d, modulus) == 1)
            for p, v in valuations.items():
                require(valuation(base**(t * p) - 1, p) == v + 1)

    # Exact geometric window proportions in a model with integer endpoints.
    g, start_coefficient, tail_coefficient = 5, 7, 3
    gap = g * tail_coefficient - start_coefficient
    for k in range(1, 9):
        total = sum(gap * g**j for j in range(1, k + 1))
        require(total * (g - 1) == gap * (g**(k + 1) - g))
        require(Fraction(total, start_coefficient * g**(k + 1)) == Fraction(gap, (g - 1) * start_coefficient) * (1 - Fraction(1, g**k)))
        require(Fraction(total, tail_coefficient * g**(k + 1)) == Fraction(gap, (g - 1) * tail_coefficient) * (1 - Fraction(1, g**k)))
    print("O5: cross-radix clearance, tail windows, radix powers and residual kernels")


def check_factorial_carries():
    limit = 64
    corridor_limit = 128
    factors = [factorial(n) for n in range(corridor_limit + 2)]
    ordinary = [Fraction(0), Fraction(0)]
    ordinary += list(accumulate(Fraction(1, q) for q in factors[2:limit + 1]))
    shifted = [Fraction(0), Fraction(0)]
    shifted += list(accumulate(Fraction(1, q - 1) for q in factors[2:limit + 1]))
    require(shifted[5] == Fraction(17132, 13685))
    # Evaluate the admissible #264 shifts directly, including the n=1 term.
    signed_prefix = Fraction(0)
    for n in range(1, limit + 1):
        shift = 1 if n == 1 else -1
        signed_prefix += Fraction(1, factors[n] + shift)
        require(signed_prefix - Fraction(1, 2) == shifted[n])

    # Enclose the infinite ordinary and shifted tails after the final row.
    end_error = Fraction(limit + 2, (limit + 1) * factors[limit + 1])
    carries = set()
    for n in range(2, 36):
        q = factors[n]
        d = q - 1
        for j in range(1, 9):
            require(Fraction(1, d) == sum(Fraction(1, q**i) for i in range(1, j + 1)) + Fraction(1, q**j * d))
            require(factorial(j * n) % q**j == 0)
        for m in range(n + 1, n + 10):
            require(gcd(d, factors[m] - 1) == gcd(d, factors[m] // q - 1))
        require(gcd(d, factors[n + 1] - 1) == 1)
        lcm_denominator = lcm(*(factors[i] - 1 for i in range(2, n + 1)))
        require((lcm_denominator * shifted[n]).denominator == 1)

        a = fract(q * shifted[n])
        a_next = fract(factors[n + 1] * shifted[n + 1])
        require(a_next == fract((n + 1) * a + Fraction(1, factors[n + 1] - 1)))
        ordinary_lo = q * (ordinary[limit] - ordinary[n])
        ordinary_hi = ordinary_lo + q * end_error
        shifted_lo = q * (shifted[limit] - shifted[n])
        shifted_hi = shifted_lo + 2 * q * end_error
        width = Fraction(2, q * ((n + 1)**2 - 1))
        require(0 < ordinary_lo < ordinary_hi < shifted_lo < shifted_hi < 1)
        require(shifted_hi - ordinary_lo < width)
        carry = floor(a + shifted_lo)
        require(carry == floor(a + shifted_hi))
        if a + ordinary_lo >= 1:
            require(carry == 1)
        if a + ordinary_hi + width < 1:
            require(carry == 0)
        carries.add(carry)
        next_tail = factors[n + 1] * (shifted[limit] - shifted[n + 1])
        require(floor(a_next + next_tail) == floor(a_next + next_tail + 2 * factors[n + 1] * end_error))
        carry_next = floor(a_next + next_tail)
        digit = 1 + floor((n + 1) * a + Fraction(1, factors[n + 1] - 1)) + carry_next - (n + 1) * carry
        require(digit == floor(factors[n + 1] * shifted[limit]) - (n + 1) * floor(q * shifted[limit]))
        require(0 <= digit <= n)
        require(valuation(q, 2) <= n)

    # The narrow corridors at the later cuts need a longer ordinary-tail enclosure.
    ordinary_total = ordinary[limit] + sum(Fraction(1, q) for q in factors[limit + 1:corridor_limit + 1])
    ordinary_tails = [ordinary_total - prefix for prefix in ordinary]
    corridor_error = Fraction(corridor_limit + 2, (corridor_limit + 1) * factors[corridor_limit + 1])

    def corridor_row(index, prefix):
        q = factors[index]
        successor = floor(q * prefix) + 1
        width = Fraction(2, q * ((index + 1)**2 - 1))
        gap_hi = successor - q * (prefix + ordinary_tails[index])
        gap_lo = gap_hi - q * corridor_error
        hit = 0 < gap_lo and gap_hi <= width
        require(hit or gap_hi <= 0 or gap_lo > width)
        return hit, Fraction(successor, q), width

    hits = 0
    for n in range(4, 36):
        m = 3 * n // 2
        early = corridor_row(n, shifted[n])
        late = corridor_row(m, shifted[m])
        require((factors[m] // factors[n]) * early[2] + late[2] < 1)
        if early[0] and late[0]:
            hits += 1
            require(early[1] == late[1])

        # Positive controls with a common total and a small positive tail correction.
        # Then move the later gap across the lower corridor boundary.
        target = Fraction(7, 12)
        correction = late[2] * Fraction(1, 2 * factors[m])
        early_prefix = target - ordinary_tails[n] - correction
        late_prefix = target - ordinary_tails[m] - correction
        early = corridor_row(n, early_prefix)
        late = corridor_row(m, late_prefix)
        require(early[0] and late[0] and early[1] == late[1] == target)
        outside = corridor_row(m, late_prefix + correction + corridor_error)
        require(not outside[0] and outside[1] == target)
    require(hits == 0)

    # Unique maximal prime powers in representative prefixes, using explicit witnesses.
    for prime, n in ((5, 4), (23, 5), (17, 5), (719, 6), (7, 7)):
        valuations = [valuation(factors[i] - 1, prime) for i in range(2, n + 1)]
        require(max(valuations) > 0 and valuations.count(max(valuations)) == 1)
        require(valuation(shifted[n].denominator, prime) == max(valuations))
    for n in range(10, 36):
        require(factors[n] > 2**(valuation(factors[n], 2) + 1))
    print(f"O6: factorial rows, tails, digits and corridor controls (carries {sorted(carries)})")


def check_factorial_perturbations():
    for c in (1, 2, 4):
        shifts = (tuple(range(-c, c + 1)) * 16)[:65]
        for n in range(5, 24):
            q = factorial(n)
            residual = Fraction(0)
            for j in range(n, n + 15):
                p = factorial(j)
                b = shifts[j]
                correction = Fraction(1, p + b) - Fraction(1, p)
                require(correction == Fraction(-b, p**2) + Fraction(b*b, p*p*(p + b)))
                residual += correction
            radius = Fraction(2*c*c, q) + Fraction(2*c, (n + 1)**2 - 1)
            tail_start = factorial(n + 15)
            missing = Fraction(4*c, tail_start**2)
            require(abs(q*q*residual + shifts[n]) + q*q*missing < radius)
            require(radius < Fraction(1, 2))
            require(floor(-q*q*residual + Fraction(1, 2)) == shifts[n])
            for b in range(-c, c):
                current_difference = Fraction(1, q + b) - Fraction(1, q + b + 1)
                require(current_difference == Fraction(1, (q + b) * (q + b + 1)))
                require(current_difference - Fraction(4*c, q*q*((n + 1)**2 - 1)) >= Fraction(2, 9*q*q))
        require(Fraction(1, 3) == sum(Fraction(1, 4**j) for j in range(1, 12)) + Fraction(1, 3 * 4**11))
        q = factorial(8)
        ratio_sum = sum(Fraction(q*q, factorial(j)**2) for j in range(9, 41))
        require(0 < ratio_sum < Fraction(1, 9**2 - 1))

    # The first two cuts of the sparse-support approximation, with both shifts nonzero.
    indices = (4, 16, 256)
    differences = [Fraction(1, factorial(n) - 1) - Fraction(1, factorial(n) + 1) for n in indices]
    for cut in range(1, len(indices)):
        prefix_denominator = prod(factorial(n)**2 - 1 for n in indices[:cut])
        prefix = sum(differences[:cut])
        tail = sum(differences[cut:])
        next_factorial = factorial(indices[cut])
        require(prefix_denominator % prefix.denominator == 0)
        require(0 < tail < Fraction(4, next_factorial**2) < Fraction(1, prefix_denominator**2))
        require(0 < sum(Fraction(1, factorial(n) - 1) for n in indices[cut:]) < Fraction(2, next_factorial))
    print("O7: signed perturbation decoding, separation and sparse approximations")


def ternary_01(value):
    while value:
        value, digit = divmod(value, 3)
        if digit == 2:
            return False
    return True


def count_ones(value):
    count = 0
    while value:
        value, digit = divmod(value, 3)
        count += digit == 1
    return count


def no_adjacent_ones(value):
    previous = 0
    while value:
        value, digit = divmod(value, 3)
        if digit == previous == 1:
            return False
        previous = digit
    return True


def check_ternary_powers():
    depth, modulus, period = 1, 3, 2
    survivors = [0]
    while depth < 11:
        new_modulus = modulus * 3
        require(pow(2, period, new_modulus) == 1 + modulus)
        require(pow(2, period, modulus) == 1 and pow(2, period // 2, modulus) != 1)
        new_survivors = []
        for r in survivors:
            lifts = (r, r + period, r + 2*period)
            residues = [pow(2, n, new_modulus) for n in lifts]
            require(len({value % modulus for value in residues}) == 1)
            require({value // modulus for value in residues} == {0, 1, 2})
            good = [n for n, value in zip(lifts, residues) if ternary_01(value)]
            require(len(good) == 2)
            new_survivors.extend(good)
        survivors = new_survivors
        depth += 1
        modulus, period = new_modulus, period * 3
        require(len(set(survivors)) == 2**(depth - 1))
    require(len(survivors) == 1024 and period == 118098)
    require(pow(2, period, modulus) == 1 and pow(2, period // 3, modulus) != 1)
    require(set(survivors) == {n for n in range(period) if ternary_01(pow(2, n, modulus))})

    for value in range(1, 3**9):
        if ternary_01(value):
            require(ternary_01(4 * value) == no_adjacent_ones(value))
            if ternary_01(4 * value):
                require(count_ones(4 * value) == 2 * count_ones(value))
                require(not no_adjacent_ones(4 * value))

    maximum = 100_000
    hits = sorted(n for r in survivors for n in range(r, maximum + 1, period)
                  if ternary_01(1 << n))
    unsieved = [n for n in range(4097) if ternary_01(1 << n)]
    require(hits == unsieved == [0, 2, 8])
    print(f"O8: ternary lift and full digit test on 0..{maximum}: {hits}")


def check_divisibility_chains():
    for base, chain in ((2, (2, 4, 8, 16, 32, 64)), (3, (2, 6, 24, 48, 96)),
                        (2, (2, 6, 24, 120, 720))):
        denominators = [base**exponent - 1 for exponent in chain]
        prefixes = list(accumulate(Fraction(1, d) for d in denominators))
        for k, d in enumerate(denominators[:-1]):
            require((d * prefixes[k]).denominator == 1)
            partial_tail = d * (prefixes[-1] - prefixes[k])
            require(0 < partial_tail < Fraction(2, d + 2))
    print("O9: divisibility-chain clearing and positive tail identities")


def main():
    check_ternary_stoneham()
    check_radix_windows()
    check_factorial_carries()
    check_factorial_perturbations()
    check_ternary_powers()
    check_divisibility_chains()
    print("Phase 45 exact finite verification passed.")


if __name__ == "__main__":
    main()
