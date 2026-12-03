"""Exact finite replay for the Phase 44 positive partition and Lambert note."""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
from math import prod

from phase44_classical_intrinsic_sol import check_arithmetic_source, power as exact_power


def primes_through(limit):
    live = bytearray(b"\x01") * (limit + 1)
    live[:2] = b"\x00\x00"
    for prime in range(2, limit + 1):
        if prime * prime > limit:
            break
        if live[prime]:
            start = prime * prime
            live[start::prime] = bytes(1 + (limit - start) // prime)
    return [prime for prime in range(2, limit + 1) if live[prime]]


def valuation(value, prime):
    assert value > 0
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def width_condition(bits, colors, bound):
    radius = bits
    window_bits = (8 * (radius + 1)).bit_length()
    return (
        max(exact_power(2, 20), 32 * radius + 1, 512 * bits * colors) <= bound
        and radius * bound < exact_power(2, bits - 1)
        and bound >= 128 * exact_power(1024, 2) * exact_power(bits, 3) * exact_power(colors, 3) * exact_power(radius, 2)
        * window_bits * bound.bit_length()
    )


def check_banks():
    sample = exact_power(2, 20)
    pool = [prime for prime in primes_through(sample) if prime > sample // 32]
    # log(sample) > bit_length(sample) / 2.
    assert 4 * sample.bit_length() * len(pool) >= sample
    for bits in (256, 1024, 4096):
        colors = 2 + bits.bit_length()
        bound = exact_power(2, 20)
        while not width_condition(bits, colors, bound):
            bound *= 2
            assert bits * bound < exact_power(2, bits - 1)
        window_bits = (8 * (bits + 1)).bit_length()
        assert Fraction(2 * (bits + 1), exact_power(2, 4 * window_bits)) < Fraction(1, 2)
        assert Fraction(8, 1024) + Fraction(4, 512) < Fraction(1, 32)

    prime = 101
    for size in (1, 2):
        for color in range(size):
            prime_pool = [5, 7, 11, 13, 17, 19, 23][color::size]
            cofactors = [k * j for k in prime_pool for j in range(1, 5)]
            assert len(cofactors) == len(set(cofactors))
            for base in range(1, prime):
                reached = {0}
                for cofactor in cofactors:
                    residue = exact_power(base, cofactor, prime) * exact_power(cofactor, -1, prime)
                    reached |= {(value + residue) % prime for value in reached}
                assert len(reached) == prime

    for prime, k in ((17, 3), (31, 5), (43, 7)):
        radius = prime.bit_length()
        for base in range(1, prime):
            ratio = exact_power(base, k, prime)
            powers = [exact_power(ratio, i, prime) for i in range(radius + 1)]
            residues = {}
            for signs in product((-1, 1), repeat=radius + 1):
                residue = sum(s * power for s, power in zip(signs, powers)) % prime
                if residue in residues:
                    previous = residues[residue]
                    break
                residues[residue] = signs
            coefficients = [(s - t) // 2 for s, t in zip(signs, previous)]
            start = next(i for i, coefficient in enumerate(coefficients) if coefficient)
            leading = coefficients[start]
            assert abs(leading) == 1
            for character in (1, prime // 2, prime - 1):
                scaled = [0]
                for j in range(1, len(coefficients) - start):
                    residue = character * powers[j] * exact_power(k * j, -1, prime) % prime
                    centered = (residue + prime // 2) % prime - prime // 2
                    scaled.append(j * centered)
                padded = sum(c * value for c, value in zip(coefficients[start:], scaled))
                extrapolate = -leading * padded
                assert (k * extrapolate - character) % prime == 0
                assert abs(extrapolate) == abs(padded)

    # Same p-primary depth, different stage. A repeated k must have the same color.
    used = set()
    cutoff = 512
    q = 101
    radius = 23
    colors = 2 + radius.bit_length()
    for stage in range(3 * colors):
        lift = q
        while lift <= cutoff:
            lift *= 2
        for k in [29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73][stage % colors::colors]:
            for j in range(1, radius + 1):
                index = lift * k * j
                assert index not in used
                used.add(index)
        cutoff *= 2

    print("E1–E2: width inequalities, trimmed extrapolates, colored banks and lifts")


def check_record_overlap():
    # A dyadic-spaced record model attaining logarithmic order of overlap.
    minima = [exact_power(2, i) for i in range(1, 250)]
    maxima = [(2 * i + 2) * exact_power(2, i) for i in range(1, 250)]
    for power in range(20, 220):
        cutoff = exact_power(2, power)
        log_span = power.bit_length() - 1
        eligible = [(u, v) for u, v in zip(minima, maxima)
                    if cutoff >> log_span <= u <= cutoff]
        assert len(eligible) == log_span + 1
        assert all(v > cutoff for _, v in eligible)
    print("E3: logarithmic record-spacing and open-record count model")


def depth_offsets(count):
    offsets = [0]
    for _ in range(count - 1):
        offsets.append(offsets[-1] + exact_power(2, offsets[-1]))
    return offsets


def depth_residue(offsets, x, modulus):
    largest = offsets[-1]
    end = largest + exact_power(2, largest) * x
    return sum(exact_power((end - offset) // exact_power(2, offset), -1, modulus) for offset in offsets) % modulus


def exact_odd_lift(offsets, depth):
    x = 1
    for level in range(1, depth + 1):
        modulus = exact_power(2, level + 1)
        left = depth_residue(offsets, x, modulus)
        right = depth_residue(offsets, x + exact_power(2, level), modulus)
        assert {left, right} == {0, exact_power(2, level)}
        if (left == 0) == (level == depth):
            x += exact_power(2, level)
    assert depth_residue(offsets, x, exact_power(2, depth + 1)) == exact_power(2, depth)
    return x


def crt(congruences):
    residue, modulus = 0, 1
    for target, factor in congruences:
        residue += modulus * ((target - residue) * exact_power(modulus, -1, factor) % factor)
        modulus *= factor
    return residue, modulus


def check_depth_packets():
    completed = (5, 7, 14, 71, 87, 98, 142, 147, 174, 284, 355, 514, 686,
                 2048, 2056, 2058, 2059)
    depths = [index + valuation(index, 2) for index in completed]
    assert max(depths) == 2059 and depths.count(2059) == 4
    seed = sum(Fraction(exact_power(2, 2059 - index), index) for index in completed[-4:])
    whole = sum(Fraction(exact_power(2, 2059 - index), index) for index in completed)
    assert seed.denominator > 1 and seed.denominator % 2 == 1
    assert whole.denominator == 1 and valuation(whole.numerator, 2) == 1
    for size in (2, 4):
        offsets = depth_offsets(size)
        largest = offsets[-1]
        assert offsets == [0, 1, 3, 11][:size]
        for depth in (1, 2, 7, 20, 64):
            x = exact_odd_lift(offsets, depth)
            dyadic_modulus = exact_power(2, largest + depth + 1)
            conditions = [(largest + exact_power(2, largest) * x, dyadic_modulus)]
            powers = []
            for offset, prime in zip(offsets, (3, 5, 7, 11)):
                power = prime
                while power < exact_power(depth, 8):
                    power *= prime
                powers.append((prime, power))
                conditions.append((offset + power, prime * power))
            residue, modulus = crt(conditions)
            reserved = set()
            for group in range(1, 4):
                end = residue + group * modulus
                scaled_sum = Fraction(0)
                for offset, (prime, power) in zip(offsets, powers):
                    atom = end - offset
                    assert atom not in reserved
                    reserved.add(atom)
                    assert valuation(atom, 2) == offset
                    assert atom % (power * prime) == power
                    assert atom // power <= end // exact_power(depth, 8)
                    scaled_sum += Fraction(exact_power(2, offset), atom)
                assert scaled_sum.denominator % 2 == 1
                assert valuation(scaled_sum.numerator, 2) == depth
                assert end.bit_length() <= largest + depth + 2 + sum(
                    (prime * power).bit_length() for prime, power in powers
                )
    print("E4: completed four-atom depth tie, Hensel lifts and disjoint CRT seeds")


def pack(row):
    value = 0
    for entry in row:
        value = 2 * value + entry
    return value


def floor(value):
    return value.numerator // value.denominator


def periodic_tails(row):
    modulus = exact_power(2, len(row)) - 1
    return [Fraction(pack(row[j:] + row[:j]), modulus) for j in range(len(row))]


def check_carry():
    for a, b in product(range(1, 12), repeat=2):
        row = [2] + [1] * a + [0] + [1] * b
        tails = periodic_tails(row)
        carries = [floor(tail) for tail in tails]
        digits = [raw + carries[(j + 1) % len(row)] - 2 * carries[j]
                  for j, raw in enumerate(row)]
        assert set(digits) <= {0, 1}
        assert sum(carries) == b + 1
        assert sum(digits) == a + 1
        assert sum(raw > 0 for raw in row) == len(row) - 1
        for stop in range(1, len(row) + 1):
            assert sum(digits[:stop]) == (
                sum(row[:stop]) - sum(carries[:stop])
                + carries[stop % len(row)] - carries[0]
            )
    for length in range(1, 10):
        for tail in (Fraction(0), Fraction(63, 64), Fraction(1), Fraction(65, 64)):
            value = Fraction(exact_power(2, length) - 1, exact_power(2, length)) + tail * Fraction(1, exact_power(2, length))
            assert (floor(value) >= 1) == (tail >= 1)
    print("E5: canonical countable-period carry telescope and complementary boundary")


def check_selective_rows():
    original_row = Fraction(1, 3 * exact_power(2, 9))
    clean_original_row = Fraction(1, 12 * exact_power(2, 12))
    assert original_row + clean_original_row == Fraction(11, exact_power(2, 14))
    for prime in (3, 5, 7, 11, 13):
        reached = {0}
        for lift in range(prime - 1):
            residue = exact_power(2, -(prime * exact_power(2, lift) + lift), prime)
            new = reached | {(value + residue) % prime for value in reached}
            assert len(new) > len(reached) or len(reached) == prime
            reached = new
        assert len(reached) == prime
    print("E6: whole-row clean reserve and exact exceptional-prime lifts")


def boundary_flux(nominal_to_physical, last):
    nominal = Counter()
    actual = Counter()
    flux = [0] * (last + 2)
    for position, units in nominal_to_physical.items():
        nominal[position] = len(units)
        for landing in units:
            actual[landing] += 1
            for cut in range(landing, position):
                flux[cut] += 1
    return nominal, actual, flux


def sieve_sources(limit):
    omega = [0] * (limit + 1)
    divisors = [0] * (limit + 1)
    signed = [0] * (limit + 1)
    signed_squarefree = [0] * (limit + 1)
    for prime in primes_through(limit):
        for multiple in range(prime, limit + 1, prime):
            omega[multiple] += 1
    squarefree = [True] * (limit + 1)
    for prime in primes_through(limit):
        for multiple in range(prime * prime, limit + 1, prime * prime):
            squarefree[multiple] = False
    for source in range(1, limit + 1):
        for quotient, multiple in enumerate(range(source, limit + 1, source), 1):
            divisors[multiple] += 1
            contribution = 1 if quotient % 2 else -1
            signed[multiple] += contribution
            if squarefree[source]:
                signed_squarefree[multiple] += contribution
    return omega, divisors, signed, signed_squarefree


def check_flux():
    last_source = 700
    omega, divisors, signed, signed_squarefree = sieve_sources(last_source)
    critical = {m: [m - omega[m]] for m in range(1, last_source + 1)}
    ordinary = {
        2 * m: [2 * m - bit for bit in range(divisors[m].bit_length()) if divisors[m] >> bit & 1]
        for m in range(1, last_source + 1)
    }
    for mode, units, last in ((1, critical, last_source), (2, ordinary, 2 * last_source)):
        nominal, actual, flux = boundary_flux(units, last)
        for cut in range(100):
            width = 18
            if cut:
                assert actual[cut] == nominal[cut] + flux[cut] - flux[cut - 1]
            geometric = Fraction(
                pack([2 * nominal[j] + flux[j] for j in range(cut + 1, last + 1)]),
                exact_power(2, last - cut + 1),
            ) - Fraction(flux[cut], 2)
            exact = Fraction(
                pack([actual[j] for j in range(cut + 1, last + 1)]),
                exact_power(2, last - cut),
            )
            assert exact == geometric
            truncated = Fraction(pack(flux[cut + 1:cut + width + 1]), exact_power(2, width))
            if mode == 1:
                tail_bound = Fraction((2 * (cut + width) + 2).bit_length() + 2, exact_power(2, width))
                assert truncated <= Fraction(pack(flux[cut + 1:last + 1]), exact_power(2, last - cut))
                assert Fraction(pack(flux[cut + 1:last + 1]), exact_power(2, last - cut)) <= (
                    truncated + tail_bound
                )
            else:
                parity_tail = Fraction(1 if cut % 2 == 0 else 2, 3)
                nominal_base = [int(j % 2 == 0) for j in range(cut + 1, last + 1)]
                scale = exact_power(2, last - cut)
                assert Fraction(pack(nominal_base), scale) + Fraction(1, 3 * scale) == parity_tail
            differences = [flux[j] - flux[j - 1] for j in range(cut + 1, cut + width + 1)]
            assert 2 * pack(differences) == (
                pack(flux[cut + 1:cut + width + 1]) - (flux[cut] << width)
                + flux[cut + width]
            )
    for m in range(1, last_source + 1):
        exponent = valuation(m, 2)
        odd = m >> exponent
        assert signed[m] == (1 - exponent) * divisors[odd]
        sign = 1 if exponent == 0 else 0 if exponent == 1 else -2
        assert signed_squarefree[m] == sign * exact_power(2, omega[odd])
    print("F1–F2: actual divisor transport, weighted flux and terminal boundary identities")


OCTAL_NEGATIVE_PRICES = (0, 6, 5, 4, 3, 9, 8, 14)


@cache
def octal_negative_cost(value):
    if value <= 1:
        return 6 * value
    quotient, remainder = divmod(value, 8)
    if remainder == 0:
        return octal_negative_cost(quotient)
    return min(
        OCTAL_NEGATIVE_PRICES[remainder] + octal_negative_cost(quotient),
        8 - remainder + octal_negative_cost(quotient + 1),
    )


def check_recoding():
    local_costs = {}
    for units in product((-1, 0, 1), repeat=3):
        value = sum(unit << i for i, unit in enumerate(units))
        price = sum((1 << i) if unit == 1 else 7 - (1 << i) if unit == -1 else 0
                    for i, unit in enumerate(units))
        local_costs[value] = min(price, local_costs.get(value, price))
        assert (price - value) % 7 == 0
    assert tuple(local_costs[-v] for v in range(8)) == OCTAL_NEGATIVE_PRICES
    for length in range(8):
        positions = [0] + [3 * i + 2 for i in range(length)] + [3 * length + 2] * 3
        units = [exact_power(2, bit) for bit in positions]
        for subset in product((0, 1), repeat=len(units)):
            price = 6 * subset[0] + 3 * sum(subset[1:])
            magnitude = sum(unit * chosen for unit, chosen in zip(units, subset))
            assert price - octal_negative_cost(magnitude) == 7 * all(subset)
        physical = sorted(-bit for bit in positions)
        for stretch in (1, 3, 14, 15):
            distances = [4 * stretch * i - bit for i, bit in enumerate(physical)]
            assert max(distances) - min(distances) == 4 * stretch * (length + 3) - (3 * length + 2)
            assert distances[2] - distances[0] == 8 * stretch
    assert Fraction(7, 60) < Fraction(118194622, exact_power(10, 9))
    assert Fraction(502541799, exact_power(10, 9)) - Fraction(1, 2) == Fraction(2541799, exact_power(10, 9))
    assert Fraction(506904887, exact_power(10, 9)) - Fraction(1, 2) == Fraction(6904887, exact_power(10, 9))

    displacement = 24
    odd_primes = primes_through(100)[1:]
    squarefree_minimum = 4 * prod(odd_primes[:displacement])
    assert squarefree_minimum == 4611135927891036849506204294663512140
    upper_bits = squarefree_minimum.bit_length()

    @cache
    def least_odd_index(remaining, prime_index, max_part):
        if not remaining:
            return 1
        return min(
            exact_power(odd_primes[prime_index], exact_power(2, part) - 1)
            * least_odd_index(remaining - part, prime_index + 1, part)
            for part in range(1, min(remaining, max_part) + 1)
        )

    # The squarefree index is also an ordinary candidate at displacement 24.
    # A single exponent exceeding its bit length makes a trial index too large.
    cap = upper_bits.bit_length()
    ordinary_minimum = min(
        exact_power(2, 1 + exact_power(2, u)) * least_odd_index(displacement - u, 0, cap)
        for u in range(cap + 1)
    )
    assert ordinary_minimum == 22179326745768945738513143616000
    print("F3–F4: exact octal costs, source-grid spread and threshold margins")


def check_fourier_and_collision():
    # Discrete square-wave numerator in Z[z]/(z**(M/2)+1) for odd primitive modes.
    for width in range(2, 8):
        modulus = exact_power(2, width)
        for mode in range(1, modulus):
            histogram = [0] * modulus
            for j in range(modulus // 2, modulus):
                histogram[mode * j % modulus] += 1
            order = modulus // (mode & -mode)
            stride = modulus // order
            half_turn = [histogram[stride * a] - histogram[stride * (a + order // 2)]
                         for a in range(order // 2)]
            if mode % 2 == 0:
                assert not any(half_turn)
            else:
                assert any(half_turn)
                # Multiply the one-digit Fourier numerator by (1-z**mode).
                difference = [histogram[j] - histogram[(j - mode) % modulus]
                              for j in range(modulus)]
                assert difference[0] - difference[modulus // 2] == -2
                assert all(difference[j] == difference[j + modulus // 2]
                           for j in range(1, modulus // 2))
    for width in range(1, 6):
        modulus = exact_power(2, width)
        for cap in (1, 2, 3, 5):
            raw, digits, slices = Counter(), Counter(), {}
            for r, carry in product(range(modulus), range(2 * cap)):
                weight = 1 + (r * carry + r + carry) % 11
                raw[r] += weight
                digits[(r + carry) % modulus] += weight
                slices.setdefault(carry, Counter())[r] += weight
            total = sum(raw.values())
            tail = sum(sum(row.values()) for carry, row in slices.items() if carry >= cap)
            raw_collision = sum(exact_power(weight, 2) for weight in raw.values())
            digit_collision = sum(exact_power(weight, 2) for weight in digits.values())
            for marginal in (raw_collision, digit_collision):
                assert modulus * marginal >= exact_power(total, 2)
            for initial, completed in ((raw_collision, digit_collision), (digit_collision, raw_collision)):
                excess = completed - cap * initial - exact_power(tail, 2)
                if excess > 0:
                    assert exact_power(excess, 2) <= 4 * cap * initial * exact_power(tail, 2)
                if 2 * tail <= total and exact_power(tail, 2) <= initial:
                    assert completed <= 4 * cap * initial
    for width in (1, 16, 128, 2046, 2047, 3000, exact_power(10, 6)):
        minimum = max(exact_power(2, 16), 32 * (width + 2))
        cutoff = 1 << (minimum - 1).bit_length()
        assert cutoff // 32 >= width + 2
        assert minimum <= cutoff < 2 * minimum
        assert 4 * (2 * cutoff) <= 16 * minimum
    # The factor H in the squared slice inequality is attained with no tail.
    for width in range(1, 10):
        size = exact_power(2, width)
        raw = Counter(range(size))
        digits = Counter((r + (-r % size)) % size for r in raw)
        assert sum(exact_power(count, 2) for count in digits.values()) == (
            size * sum(exact_power(count, 2) for count in raw.values())
        )
    print("F5–F6: odd Fourier projection, two-sided collision slices and cutoff constants")


def main():
    check_arithmetic_source(__file__, {
        "collections": {"Counter"},
        "functools": {"cache"},
        "itertools": {"product"},
        "math": {"prod"},
        "phase44_classical_intrinsic_sol": {"check_arithmetic_source", "power"},
    })
    check_banks()
    check_record_overlap()
    check_depth_packets()
    check_carry()
    check_selective_rows()
    check_flux()
    check_recoding()
    check_fourier_and_collision()
    print("Phase 44 partitions and Lambert finite certificates passed")


if __name__ == "__main__":
    main()
