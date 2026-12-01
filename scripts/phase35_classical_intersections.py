#!/usr/bin/env python3
"""Exact finite replays for the Phase 35 classical intersections."""

from fractions import Fraction
from itertools import islice, product
from math import gcd, isqrt

from phase28_classical_exploitation import decoupled_rh_encl, ln_frac_encl, outward_hi
from phase30_log_two_innovations import limit_floor, v2
from phase33_classical import in_ground
from phase33_factorial import stages
from phase34_classical import apery_prefixes, bbp_row, native_stage, residue
from phase34_factorial_coupling import block, convergents
from phase34_log_two import lucas_mass


def valuation_at_two(value):
    assert value
    return v2(value.numerator) - v2(value.denominator)


def log_two_bounds():
    ln2_lower, ln2_upper = ln_frac_encl(Fraction(2))
    _, _, gi_lower, _, _, ga_upper, *_ = decoupled_rh_encl(3, 3, 2, 4, Fraction(1), m_cut=3)
    delta_lower, _ = lucas_mass()
    decay_lower = gi_lower + delta_lower - 1 + ln2_lower / 4
    coefficient_upper = (1 + ga_upper - delta_lower) / ln2_lower - Fraction(1, 4)
    windows = (
        (Fraction(1, 10**8), Fraction(916371, 10**6), Fraction(91637101, 10**8),
         Fraction(3376665, 10**6)),
        (Fraction(1, 100), Fraction(926, 1000), Fraction(934, 1000), Fraction(3423, 1000)),
    )
    for sigma, left, right, exponent in windows:
        assert right - left > sigma * ln2_upper
        assert left * decay_lower > (1 + sigma) * ln2_upper
        bound = 1 + right * coefficient_upper
        assert bound < exponent
        print("ln 2 multiplier exponent", sigma, "certified K below", outward_hi(bound))
    assert ln2_lower / (2 * ln_frac_encl(windows[0][3])[1]) > Fraction(28480, 10**5)

    # A separate finite check using the completed value from an outward enclosure.
    precision = 4096
    prefix = limit_floor(precision)
    checks = 0
    for shift in range(100, 2049):
        unit = 1 << (precision - shift)
        threshold = 1 << max(0, precision - (3423 * shift) // 1000)
        for period in range(1, shift // 100 + 1):
            multiplier = (1 << period) - 1
            left = multiplier * prefix % unit
            right = left + multiplier
            assert threshold < left < right < unit - threshold
            checks += 1
    print("ln 2 periodic multipliers independently enclosed", checks)


def marked_packets():
    # H(z) doubles before a wrap and becomes 2H(z)/9 after one.
    for value in (Fraction(1, 8), Fraction(7, 19), Fraction(22, 23)):
        edges = []
        for index in range(2048):
            if value >= Fraction(1, 2):
                edges.append((index, value < Fraction(17, 32)))
                value *= Fraction(2, 9)
            else:
                value *= 2
        for (left, marked), (right, following) in zip(edges, edges[1:]):
            assert right - left in (3, 4)
            assert not (marked and following)

    checks = 0
    for length in range(1, 8):
        increasing = [word for word in product(range(3), repeat=length)
                      if all(left != 2 or right == 2 for left, right in zip(word, word[1:]))]
        for flags in product((0, 1), repeat=length - 1):
            if any(left and right for left, right in zip(flags, flags[1:])):
                continue
            edges = [index for index, flag in enumerate(flags) if flag]
            count = sum(all(word[index:index + 2] != (1, 1) for index in edges)
                        for word in increasing)
            assert count <= 3 * 2**length * Fraction(3, 4)**len(edges)
            checks += 1
    print("Taylor–atanh disjoint-edge word counts", checks)


def euler_and_factorials():
    path = list(islice(convergents(), 768))
    critical = [1] + [denominator for _, denominator in path[1::3]]
    for k in range(1, len(critical) - 1):
        assert critical[k + 1] == (4 * k + 2) * critical[k] + critical[k - 1]
        assert gcd(critical[k], 30) == 1
    assert gcd(critical[-1], 30) == 1
    for modulus in (3, 5):
        assert [value % modulus for value in critical[:2]] == [
            value % modulus for value in critical[2 * modulus:2 * modulus + 2]
        ]

    numerator = denominator = 1
    terminal = 256
    mixed_unit_checks = 0
    for index in range(1, terminal + 1):
        numerator = index * numerator + 1
        denominator *= index
        p, q = path[3 * index - 2]
        mixed = denominator * p - numerator * q
        for prime in (2, 3, 5):
            if index % prime == 0:
                assert mixed % prime == -q % prime != 0
                mixed_unit_checks += 1

    e_lower = Fraction(numerator, denominator)
    e_upper = e_lower + Fraction(terminal + 2, (terminal + 1)**2 * denominator)
    approx_checks = 0
    for radix in (2, 3, 5, 6, 10, 12, 30, 60):
        for places in range(16, 65, 8):
            power = radix**places
            for multiplier in {1, radix - 1, power - 1, power}:
                scale = multiplier * power
                lower, upper = e_lower * scale, e_upper * scale
                floor = lower // 1
                compare = Fraction(1, 3 * scale)
                assert floor + compare < lower < upper < floor + 1 - compare
                approx_checks += 1
    print("Euler critical denominators", len(critical) - 1, "mixed units", mixed_unit_checks,
          "restricted-denominator enclosures", approx_checks)

    fine = stages(2, 580)
    prefix = sum(Fraction(1, 2**fine[index][2]) for index in range(511, 579))
    anchor, factorial, _ = fine[-1]
    translation = prefix - Fraction(anchor, factorial)
    for exponent in (2, 3):
        coarse = stages(2**exponent, 576)
        shapes = set()
        for index in range(512, 577):
            assert not any(block(2, fine, index, translation))
            digits = block(2**exponent, coarse, index, translation)
            endpoint = fine[index - 1][2]
            phase = (endpoint + 1) % exponent
            first = 0 if phase <= 1 else 1
            height = 1 - phase if first == 0 else exponent + 1 - phase
            assert digits[first:first + 2] == [2**height, 0]
            assert sum(digits) == 2**height
            if first == 1:
                assert digits[0] == 0
            shapes.add((first + 1, height))
        assert len(shapes) == exponent
        print("Translated factorial alignment", exponent, sorted(shapes))


def bbp_valuations():
    # F(0) checked independently at finite 2-adic precisions.
    for bits in range(4, 257, 4):
        modulus = 1 << bits
        backward_sum = sum(16**j * residue(bbp_row(-1 - j), modulus)
                           for j in range(bits // 4))
        assert backward_sum % modulus == 0

    normalized = Fraction(0)
    for stage in range(1, 1025):
        normalized = 16 * normalized + bbp_row(stage - 1)
        assert valuation_at_two(normalized) == v2(stage)
        value = normalized / 16**(stage - 1)
        assert v2(value.denominator) == 4 * (stage - 1) - v2(stage)
        if stage >= 8 and stage.bit_count() == 1 and v2(stage) % 2 == 1:
            u = (v2(stage) + 3) // 2
            shift = stage + u - 3
            assert native_stage(shift, 1) == native_stage(shift + 1, 1) == stage
            assert valuation_at_two(16**shift * value) == 6 * u - 11
    print("BBP reverse cancellation through 256 bits and 1024 prefix valuations")


def quadratic_valuations():
    checks = 0
    for c in (8, 12, 5):
        visits = []
        for shift in range(1, 513):
            root = isqrt(c << (2 * shift))
            if in_ground(c, shift, root):
                odd = (root // 2) * 2 + 1
                visits.append((shift, odd, odd**2 - (c << (2 * shift))))
        for end, (shift, odd, defect) in enumerate(visits):
            for previous, previous_odd, _ in visits[max(0, end - 15):end]:
                span = shift - previous
                if span >= 2:
                    signed_block = odd - (previous_odd << span)
                    assert valuation_at_two(defect - signed_block**2) == span + 1
                    checks += 1
    print("Quadratic full-block valuations", checks)


def apery_valuations():
    values = apery_prefixes(1024)
    for stage, value in enumerate(values[1:], 1):
        height = stage.bit_length() - 1
        assert valuation_at_two(value) == -(3 * height + 2)
        if height >= 2:
            expected = 1 if stage < 3 * 2**(height - 1) else 13
            assert residue(2**(3 * height + 2) * value, 16) == expected

    checks = 0
    for lo in range(128):
        center = lo + 1
        for hi in range(lo + 1, 129):
            if v2(hi) > v2(center):
                center = hi
            depth = 1 + 3 * v2(center) + center.bit_count()
            delta = values[hi] - values[lo]
            dominant = values[center] - values[center - 1]
            assert valuation_at_two(delta) == -depth
            assert residue(delta * 2**depth, 4) == residue(dominant * 2**depth, 4)
            checks += 1
    print("Markov–Apéry 1024 normalized numerators and", checks, "paired residues")


def main():
    log_two_bounds()
    marked_packets()
    euler_and_factorials()
    bbp_valuations()
    quadratic_valuations()
    apery_valuations()
    print("All Phase 35 classical intersection checks passed")


if __name__ == "__main__":
    main()
