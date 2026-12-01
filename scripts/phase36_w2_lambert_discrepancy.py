#!/usr/bin/env python3
"""Exact certificates for the ordinary Lambert occupancy and arc estimates."""

from fractions import Fraction
from math import factorial, isqrt

from phase36_lambert_ordinary_sol import exp_upper, log_interval


PRIME_CUTOFF = 1 << 16
EXPONENT_CAP = 24
RESIDUE_MODULUS = 32
MASS_SCALE = 1 << 56
C_UPPER = Fraction(1_339_116, 1_000_000)


def capped_residue_masses():
    """Round the capped CRT distribution of the odd part modulo 32 down."""
    residues = range(1, RESIDUE_MODULUS, 2)
    odd_parts = [m // (m & -m) for m in range(1, EXPONENT_CAP + 1)]
    sieve = bytearray(b"\1") * (PRIME_CUTOFF + 1)
    sieve[:2] = b"\0\0"
    for prime in range(2, isqrt(PRIME_CUTOFF) + 1):
        if sieve[prime]:
            for composite in range(prime * prime, PRIME_CUTOFF + 1, prime):
                sieve[composite] = 0

    distribution = [0] * RESIDUE_MODULUS
    distribution[1] = MASS_SCALE
    for prime in range(2, PRIME_CUTOFF + 1):
        if not sieve[prime]:
            continue
        denominator = prime**EXPONENT_CAP
        local = [0] * RESIDUE_MODULUS
        for exponent, odd_part in enumerate(odd_parts):
            local[odd_part % RESIDUE_MODULUS] += (prime - 1) * prime**(EXPONENT_CAP - 1 - exponent)
        updated = [0] * RESIDUE_MODULUS
        for a in residues:
            for b in residues:
                updated[(a * b) % RESIDUE_MODULUS] += distribution[a] * local[b]
        distribution = [numerator // denominator for numerator in updated]

    masses = [Fraction(0)] * 5
    for residue in residues:
        masses[residue.bit_length() - 1] += Fraction(distribution[residue], MASS_SCALE)
    assert 1 - Fraction(1, 10**6) < sum(masses) <= 1
    return masses


def exponential_loss(divisor, tilt, intensity, threshold, loss):
    """Certify exp(intensity B(tilt) - threshold tilt) < loss."""
    partial_exp = sum(tilt**i / factorial(i) for i in range(41))
    moment = sum(tilt**i / (i * factorial(i)) for i in range(1, 41))
    moment += (exp_upper(tilt) - partial_exp) / 41
    decay = threshold * divisor * tilt - intensity * moment
    assert decay > 0
    assert loss * sum(decay**i / factorial(i) for i in range(41)) > 1


def check_displacement(divisor, cost):
    """Subtract prime pairs that cannot both divide an integer up to M."""
    resolution = 1024
    scale = 1 << 32
    first = (resolution + divisor - 1) // divisor
    cells = [2 * scale // (2 * i + 1) for i in range(resolution)]
    suffix = [0] * (resolution + 1)
    for i in range(resolution - 1, first - 1, -1):
        suffix[i] = suffix[i + 1] + cells[i]
    missing = Fraction(sum(cells[i] * suffix[max(first, resolution - i)]
                           for i in range(first, resolution)), scale**2)
    mu_lower, mu_upper = log_interval(divisor)
    assert Fraction(7, 2) < mu_lower <= mu_upper < 4
    assert mu_upper + (4 - mu_upper)**2 - missing < cost


def kernel_moments(width, cap):
    """Check the one- and two-bit windows, including all edge displacements."""
    def weight(i):
        return max(0, min(2 * i - 1, 2 * (width - i) + 1, cap))

    def retained(i, shift):
        return weight(i) if 1 <= i + shift <= width else 0

    moments = []
    for offset in range(5):
        positions = range(1, width + offset + 1)
        score = [max(weight(i), weight(i - offset)) for i in positions]
        mass = sum(score)
        # At larger displacements, the total score itself is less than shift**2.
        assert mass <= (width + offset + 1)**2
        for shift in range(-width - offset, width + offset + 1):
            lost = mass - sum(max(retained(i, shift), retained(i - offset, shift))
                              for i in positions)
            assert 0 <= lost <= shift**2
        moments.append((mass, sum(w**2 for w in score)))
    return moments


def coverage_lower(stretch, width, cap, divisor, product_loss, sieve_loss, cost, masses):
    exponential_loss(divisor, Fraction(11, 4), 1, Fraction(1, 8), product_loss)
    exponential_loss(divisor, Fraction(19, 8), 2, Fraction(3, 16), sieve_loss)
    check_displacement(divisor, cost)
    moments = kernel_moments(width, cap)
    max_mass = max(mass for mass, _ in moments)
    max_energy = max(energy for _, energy in moments)
    missing = 1 - sum(masses)
    mass_lower = sum(p * mass for p, (mass, _) in zip(masses, moments))
    mass_upper = mass_lower + missing * max_mass
    energy_upper = sum(p * energy for p, (_, energy) in zip(masses, moments)) + missing * max_energy
    first = mass_lower - (product_loss + Fraction(1, PRIME_CUTOFF)) * max_mass - cost
    assert first > 0
    return first**2 / (stretch * energy_upper + mass_upper**2 / (1 - sieve_loss))


def arc_gap(transition):
    """Check every breakpoint of the short-arc exclusion bound."""
    rules = [(Fraction((1 << (chain - 1)) - 1, 1 << (chain + radius)),
              min(Fraction(1, chain), (radius + 1) * transition))
             for chain in range(2, 33) for radius in range(1, 7)]
    edges = sorted({Fraction(0), Fraction(1, 4)} | {length for length, _ in rules})
    return min(edge + max((gap for length, gap in rules if edge < length), default=0)
               for edge in edges)


def main():
    masses = capped_residue_masses()
    # Stretch, width, weight cap, J, product and sieve losses in millionths,
    # displacement cost in ten-thousandths, transition floor in millionths.
    cases = ((2, 16, Fraction(19, 2), 44, 243, 75, 22367, 11102),
             (3, 11, 7, 43, 343, 117, 22241, 25078),
             (4, 10, 6, 42, 483, 182, 22143, 31343))
    expected = (Fraction(24_349_641_781, 26_214_400_000), Fraction(111_175_689, 128_000_000),
                Fraction(27_003_721, 32_000_000))
    milestones = (Fraction(929, 1000), Fraction(869, 1000), Fraction(844, 1000))
    for case, exact_bound, milestone in zip(cases, expected, milestones):
        stretch, width, cap, divisor, product, sieve, cost, floor = case
        coverage = coverage_lower(stretch, width, cap, divisor, Fraction(product, 10**6),
                                  Fraction(sieve, 10**6), Fraction(cost, 10**4), masses)
        transition = Fraction(floor, 10**6)
        assert coverage > C_UPPER / stretch + (width - 1) * transition
        discrepancy = 1 - arc_gap(transition)
        assert discrepancy == exact_bound < milestone, discrepancy
        print(f"E({1 << stretch}): both transition liminfs >= {transition}, D+ <= {discrepancy}")


if __name__ == "__main__":
    main()
