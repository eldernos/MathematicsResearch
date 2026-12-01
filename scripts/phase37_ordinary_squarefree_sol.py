#!/usr/bin/env python3
"""Exact finite certificates for Phase 37's ordinary and squarefree Lambert note."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, isqrt

from phase36_w2_lambert_discrepancy import check_displacement, exponential_loss


C_LOWER = Fraction(1_339_103, 10**6)
C_UPPER = Fraction(1_339_116, 10**6)
PRIME_CUTOFF = 1 << 16
EXPONENT_CAP = 24
MASS_SCALE = 1 << 56


def residue_masses(modulus):
    """Round down each capped CRT mass on the same fixed grid."""
    sieve = bytearray(b"\1") * (PRIME_CUTOFF + 1)
    sieve[:2] = b"\0\0"
    for prime in range(2, isqrt(PRIME_CUTOFF) + 1):
        if sieve[prime]:
            for multiple in range(prime * prime, PRIME_CUTOFF + 1, prime):
                sieve[multiple] = 0

    residues = range(1, modulus, 2)
    distribution = [0] * modulus
    distribution[1] = MASS_SCALE
    for prime in range(2, PRIME_CUTOFF + 1):
        if not sieve[prime]:
            continue
        denominator = prime**EXPONENT_CAP
        local = [0] * modulus
        for factor in range(1, EXPONENT_CAP + 1):
            odd_part = factor // (factor & -factor)
            local[odd_part % modulus] += (prime - 1) * prime**(EXPONENT_CAP - factor)
        terms = [(residue, local[residue]) for residue in residues if local[residue]]
        updated = [0] * modulus
        for residue in residues:
            for factor, weight in terms:
                updated[residue * factor % modulus] += distribution[residue] * weight
        distribution = [value // denominator for value in updated]

    masses = {residue: Fraction(distribution[residue], MASS_SCALE) for residue in residues}
    assert 1 - Fraction(1, 10**6) < sum(masses.values()) <= 1
    return masses


def all_bit_moments(width, twice_cap, residue):
    """Return the first two moments of the kernel, scaled by two and four."""
    offsets = [i for i in range(residue.bit_length()) if (residue >> i) & 1]
    span = width + offsets[-1]
    weights = [min(4 * i - 2, 4 * (width - i) + 2, twice_cap) for i in range(1, width + 1)]

    def score(position, shift):
        return max((weights[position - offset - 1] for offset in offsets
                    if 1 <= position - offset <= width
                    and 1 <= position - offset + shift <= width), default=0)

    scores = [score(i, 0) for i in range(1, span + 1)]
    mass = sum(scores)
    assert mass <= 2 * (span + 1)**2
    for shift in range(-span, span + 1):
        retained = sum(score(i, shift) for i in range(1, span + 1))
        assert 0 <= mass - retained <= 2 * shift**2
    return mass, sum(weight**2 for weight in scores)


def coverage(stretch, width, twice_cap, masses, product_loss, sieve_loss, shift_cost):
    moments = {residue: all_bit_moments(width, twice_cap, residue) for residue in masses}
    max_mass = max(mass for mass, _ in moments.values())
    max_energy = max(energy for _, energy in moments.values())
    missing = 1 - sum(masses.values())
    mass = sum(masses[r] * moments[r][0] for r in masses)
    energy = sum(masses[r] * moments[r][1] for r in masses) + missing * max_energy
    first = mass - (product_loss + Fraction(1, PRIME_CUTOFF)) * max_mass - 2 * shift_cost
    assert first > 0
    return first**2 / (stretch * energy + (mass + missing * max_mass)**2 / (1 - sieve_loss))


def phase_gap(radial_floors):
    """Check the length thresholds of the short-arc tests."""
    tests = []
    for radius, floor in radial_floors.items():
        for chain in range(2, 65):
            length = Fraction((1 << (chain - 1)) - 1, 1 << (chain + radius))
            exclusion = Fraction(1, chain)
            if radius >= 2:
                separated = min(Fraction(1, 5), Fraction(radius - 1, chain + radius - 2))
                exclusion = max(exclusion, separated)
            tests.append((length, min(exclusion, floor)))
    edges = {Fraction(), Fraction(1, 4)} | {length for length, _ in tests}
    return min(edge + max((gap for length, gap in tests if edge < length), default=0)
               for edge in edges)


def periodic_discrepancy(period):
    denominator = (1 << period) - 1
    best = Fraction()
    for start in range(period):
        for count in range(1, period + 1):
            end = (start + count - 1) % period
            length = ((1 << end) - (1 << start)) % denominator
            best = max(best, Fraction(count, period) - Fraction(length, denominator))
    return best


def check_transition_barrier():
    """Check BA-70 and its persistence under small full-support perturbations."""
    period = 59
    discrepancy = periodic_discrepancy(period)
    assert discrepancy == Fraction(55, 59) - Fraction((1 << 54) - 1, (1 << 59) - 1)
    assert discrepancy > Fraction(9, 10) >= periodic_discrepancy(58)
    cycle = '0' * (period - 1) + '1'
    frequencies = Counter((cycle + cycle[:2])[i:i + 3] for i in range(period))
    assert frequencies == Counter({'000': 56, '001': 1, '010': 1, '100': 1})
    mixture = Fraction(1, 2048)
    assert (1 - mixture) * discrepancy > Fraction(9, 10)
    assert (1 - mixture) / period + mixture / 4 > Fraction(1, period)
    print(f"BA-70: D_59 = {discrepancy}, and the full-support mixture still exceeds 9/10")


def radial_floors(transition, width, short_zero=0, long_one=0):
    """Use the capped zero-run count and optional higher-word floors."""
    return {r: (r + 1) * transition + (2 - Fraction(r + 1, width - 1)) * short_zero
               + (long_one if r >= 2 else 0) for r in range(1, min(width, 9))}


def check_ordinary_discrepancy():
    # Stretch, width, doubled cap, J, losses in millionths, shift cost in ten-thousandths,
    # and the certified transition floor in ten-millionths.
    cases = ((2, 16, 19, 44, 243, 75, 22367, 111029, 928861),
             (3, 11, 14, 43, 343, 117, 22241, 250786, 868436),
             (4, 10, 12, 42, 483, 182, 22143, 313435, 843470))
    masses = residue_masses(32)
    for k, width, cap, divisor, product, sieve, shift, transition, ceiling in cases:
        product_loss, sieve_loss, cost = Fraction(product, 10**6), Fraction(sieve, 10**6), Fraction(shift, 10**4)
        exponential_loss(divisor, Fraction(11, 4), 1, Fraction(1, 8), product_loss)
        exponential_loss(divisor, Fraction(19, 8), 2, Fraction(3, 16), sieve_loss)
        check_displacement(divisor, cost)
        occupancy = coverage(k, width, cap, masses, product_loss, sieve_loss, cost)
        floor = Fraction(transition, 10**7)
        assert occupancy > C_UPPER / k + (width - 1) * floor
        discrepancy = 1 - phase_gap(radial_floors(floor, width))
        assert discrepancy < Fraction(ceiling, 10**6)
        print(f"E({1 << k}): O_{width} >= {(10**7 * occupancy) // 1}/10^7; D+ <= {discrepancy}")

    for floor, short_zero, long_one in ((Fraction(1719, 100000), 0, 0),
                                        (Fraction(111029, 10**7), 0, Fraction(3, 100)),
                                        (Fraction(111029, 10**7), Fraction(1, 100), Fraction(14, 1000))):
        gap = phase_gap(radial_floors(floor, 16, short_zero, long_one))
        assert gap > Fraction(1, 10)
        print(f"Conditional discrepancy gap: {gap} > 1/10")


def carries(raw, terminal):
    """Carries at cuts and the completed bits, in physical column order."""
    cuts = [terminal]
    digits = []
    for value in reversed(raw):
        carry, digit = divmod(value + cuts[-1], 2)
        cuts.append(carry)
        digits.append(digit)
    return cuts[::-1], digits[::-1]


def check_carry_tests():
    threshold = C_UPPER / 2 - Fraction(1, 2)
    assert threshold == Fraction(84_779, 500_000)
    assert C_LOWER / 2 - Fraction(1, 2) == Fraction(339_103, 2 * 10**6)
    assert Fraction(17, 100) > threshold
    assert Fraction(11, 100) + Fraction(6, 100) > threshold
    for raw in product(range(5), repeat=4):
        cut, digits = carries(raw, 0)
        for start in range(4):
            value = 0
            for end in range(start, 4):
                value = 2 * value + raw[end]
                width = end - start + 1
                finite_carry = value >> width
                assert 0 <= cut[start] - finite_carry <= (cut[end + 1] + 2**width - 1) >> width
                if finite_carry < cut[start]:
                    residue = value % 2**width
                    assert residue + cut[end + 1] >= 2**width
            arrival, incoming = raw[start], cut[start + 1]
            parity = (arrival & 1) * (incoming & 1)
            assert cut[start] == arrival // 2 + incoming // 2 + parity
            assert cut[start] >= arrival // 2 + ((arrival & 1) and incoming >= 1)
            assert digits[start] == (arrival + incoming) % 2
    # Clipping at an even cap can erase the true odd bit; clipping at an odd cap can invent one.
    assert (5 & 1) != (min(5, 4) & 1)
    assert (4 & 1) != (min(4, 3) & 1)
    for gap in range(13):
        size = (1 << (gap + 1)) + 1
        raw = [0] * (gap + 1) + [size]
        assert carries(raw, 0) == ([size >> i for i in range(gap + 2, 0, -1)] + [0],
                                    [1] + [0] * gap + [1])
        assert carries(raw, 1)[1] != [1] + [0] * gap + [1]
    print("Exact carry identity, disjoint tests, parity controls, and isolated pile residues passed")


def check_transport_and_poisson_moments():
    for width in range(1, 13):
        for column, displacement in product(range(-12, 13), range(13)):
            before = set(range(column - width, column))
            after = set(range(column - displacement - width, column - displacement))
            assert len(before ^ after) == 2 * min(width, displacement)

    # A Poisson centered moment of order s is the sum over set partitions
    # without singleton blocks, with one factor of lambda per block.
    central = [Counter({0: 1}), Counter()]
    for order in range(2, 17):
        moment = Counter()
        for size in range(2, order + 1):
            for degree, coefficient in central[order - size].items():
                moment[degree + 1] += comb(order - 1, size - 1) * coefficient
        assert max(moment) == order // 2
        if order % 2 == 0:
            gaussian = 1
            for odd in range(1, order, 2):
                gaussian *= odd
            assert moment[order // 2] == gaussian
        central.append(moment)
    print("Exact transport counts and leading Poisson centered-moment coefficients passed")


if __name__ == '__main__':
    check_transition_barrier()
    check_ordinary_discrepancy()
    check_carry_tests()
    check_transport_and_poisson_moments()
