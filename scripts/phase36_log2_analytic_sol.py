#!/usr/bin/env python3
"""Exact finite checks for notes/phase36/w1-log2-analytic-sol.md."""

from fractions import Fraction as F
from itertools import product
from math import comb, gcd, lcm

from phase28_classical_exploitation import decoupled_rh_encl, ln_frac_encl, outward_hi
from phase30_log_two_innovations import limit_floor, primes_to, stage
from phase31_log_two_arithmetic import START, trajectory
from phase34_log_two import lucas_mass


EXPONENT = F(2376664, 10**6)
DENOMINATOR_GROWTH = F(3365, 1000)


def log_two_interval(bits):
    lower = limit_floor(bits)
    return F(lower, 1 << bits), F(lower + 1, 1 << bits)


def verify_constants():
    ln2_lo, ln2_hi = ln_frac_encl(F(2))
    _, _, saddle_lo, _, _, coefficient_hi, *_ = decoupled_rh_encl(
        3, 3, 2, 4, F(1), m_cut=3
    )
    mass_lo, _ = lucas_mass(1500)
    alpha_lo = saddle_lo + mass_lo - 1 + ln2_lo / 4
    gamma_hi = 1 + coefficient_hi - mass_lo - ln2_lo / 4
    assert gamma_hi < EXPONENT * alpha_lo
    assert 4 * alpha_lo > (1 + DENOMINATOR_GROWTH) * ln2_hi
    assert 1 + EXPONENT * F(101, 100) < F(3400431, 10**6)
    assert 1 + EXPONENT * (1 + F(1, 10**8)) < F(3376665, 10**6)
    assert DENOMINATOR_GROWTH / ((1 + DENOMINATOR_GROWTH) * EXPONENT) > F(324, 1000)
    mean_deficit = 1 - ln2_hi / 4 - F(8265798, 10**7)
    assert mean_deficit > F(2, 15001)
    assert 3 * mean_deficit / (2 * (2 - mean_deficit)) > F(1, 10_000)
    print(f"Coefficient-to-decay ratio < {outward_hi(gamma_hi / alpha_lo)}")


def primitive_form(center, change):
    b = 3 * center // 4
    offset = center - b
    c = center // 2 + change
    a = offset + c
    coefficients = [(-1)**j * comb(b, j) * comb(a + j, c) for j in range(b + 1)]
    content = gcd(*coefficients)
    coefficients = [value // content for value in coefficients]
    scaled_sums = [F(0)]
    for j in range(1, center + 1):
        scaled_sums.append(2 * scaled_sums[-1] + F(1, j))
    coefficient = sum(value << j for j, value in enumerate(coefficients))
    constant = sum(value * scaled_sums[offset + j] for j, value in enumerate(coefficients))
    assert (-1)**b * coefficient > 0
    return offset, coefficient, constant, 1 - 2 * ((c - b) % 2)


def verify_opposite_forms():
    for center in (101, 149, 251, 324):
        shift = 3 * center // 4
        clearing = lcm(*range(1, center + 1))
        ln2_lo, ln2_hi = log_two_interval(4 * center)
        scaled_lo, scaled_hi = ln2_lo * (1 << shift), ln2_hi * (1 << shift)
        approximants = []
        for change in (0, 1):
            offset, coefficient, constant, sign = primitive_form(center, change)
            assert (clearing * constant).denominator == 1
            approximation = constant * (1 << (shift - offset)) / coefficient
            if sign > 0:
                assert approximation < scaled_lo
            else:
                assert approximation > scaled_hi
            approximants.append(approximation)
            remainder = abs(coefficient) * max(
                abs(scaled_lo - approximation), abs(scaled_hi - approximation)
            )
            # Both remainders clear even when the denominator contains the center.
            assert clearing * center**2 * remainder < F(1, 2)
        assert approximants[0] != approximants[1]
        # Force the first cleared form to vanish exactly and check the other.
        comparison = approximants[0]
        offset, coefficient, constant, _ = primitive_form(center, 1)
        witness = clearing * (
            coefficient * comparison.numerator
            - comparison.denominator * (1 << (shift - offset)) * constant
        )
        assert witness.denominator == 1 and witness != 0
    print("Opposite-form signs, clearing, and nonvanishing checked at four centers")


def verify_packets():
    assert 17 * 8 < 16 * 9
    assert 9**2 < 2**7
    assert 17 * 9**2 < 16 * 2**7
    assert F(129, 128) < F(17, 16)
    assert F(1, 2) + F(1, 2**8) == F(129, 256)
    assert F(17, 16)**32 < 9
    assert 9**5 < 2**16
    assert F(1, 2**7) < F(1, 9) - F(1, 16)
    assert F(9, 128) > F(2, 32)

    # Pair at position 0 and triple at position 2, with one free packet.
    labels = ("00", "01", "11")
    binary_count = total = 0
    for word in product(labels, repeat=6):
        if any(left == "11" and right != "11" for left, right in zip(word, word[1:])):
            continue
        if word[:2] == ("01", "01") or word[2:4] == ("01", "01"):
            continue
        if word[2:5] == ("01", "00", "01"):
            continue
        total += 1
        binary_count += "11" not in word
    assert binary_count == 3 * 5 * 2
    assert total <= 5 * binary_count
    assert 5 * F(8, 5) * 2**3 == 2**6
    print(f"Packet count: {binary_count} without a final 11 run, {total} total")


def verify_actual_visits(end=4096):
    denominator, states, prefixes, forces, symbols, _ = trajectory(end)
    true_prefix = limit_floor(end)
    visits = set()
    for n in range(START, end):
        current, following = (true_prefix >> (end - n), true_prefix >> (end - n - 1))
        carry, following_carry = current - prefixes[n], following - prefixes[n + 1]
        digit = following & 1
        assert carry in (0, 1) and following_carry in (0, 1)
        visit = digit == 0 and carry == 0
        if visit:
            visits.add(n)
        assert 1 - symbols[n] == visit + following_carry - carry
    assert denominator * sum(symbols[START:end]) == (
        sum(states[START:end]) + sum(forces[START:end]) + states[START] - states[end]
    )
    starts = {n for n in visits if n - 1 not in visits}
    assert not any(n + 1 in visits and n + 2 in visits for n in visits)
    assert len(starts) * 2 >= len(visits)
    assert all((true_prefix >> (end - n - 3)) & 15 not in (0, 15)
               for n in starts if n + 3 <= end)
    assert len(visits) == 1357
    print(f"Actual Taylor prefix N={end}: {len(visits)} visits, {len(starts)} runs")


def atanh_residual_lower(shift, prefix, ln2_lo):
    scale = 1 << shift
    stage_index = 0
    power = 3
    while F(9 * scale, 4 * (2 * stage_index + 1) * power) > 1:
        stage_index += 1
        power *= 9
    return scale * (ln2_lo - prefix[stage_index])


def verify_sparse_control():
    assert limit_floor(11) & 7 == 0b011
    last_shift = 1036
    ln2_lo, _ = log_two_interval(last_shift + 64)
    prefix = [F(0)]
    for j in range(last_shift):
        prefix.append(prefix[-1] + F(2, (2 * j + 1) * 3**(2 * j + 1)))

    positions = []
    for k in range(8, 11):
        block = 1 << k
        for position in range(block + 3, block + min(k - 2, 9)):
            if all(atanh_residual_lower(position - j - 1, prefix, ln2_lo)
                   > F(1, 1 << (j + 1)) + F(1, 4096) for j in range(3)):
                positions.append(position)
                break
        else:
            raise AssertionError(f"no control position found in block {block}")

    next_block = 1 << positions[-1].bit_length()
    for n in range(positions[0] - 3, positions[-1]):
        k = n.bit_length() - 1
        block = 1 << k
        phase = sum(F(1, 1 << (position - n)) for position in positions if position > n)
        # Allow a future support point near the next dyadic block.
        phase_upper = phase + F(1, 1 << (next_block - n + 2))
        natural_stage = stage(n, int(n - k + 1 < block))
        natural_lower = F(1 << (n - natural_stage), natural_stage + 2)
        atanh_lower = atanh_residual_lower(n, prefix, ln2_lo)
        assert phase_upper < min(natural_lower, atanh_lower)
        if phase < F(1, 2):
            assert phase_upper < F(block, 4 * (stage(n, 2) + 2))
    print(f"Finite sparse clock control with selected positions {positions}")


def core_three(value):
    while value % 3 == 0:
        value //= 3
    return value


def verify_fixed_tails(n=504):
    full_prefix = sum(F(1 << (n - j), j) for j in range(1, n + 1))
    small_sums = [sum(F(1, s << s) for s in range(1, end + 1)) for end in range(7)]
    for cutoff in (1, 5, 12, 25):
        removed = [j for j in range(1, n + 1) if core_three(j) <= cutoff]
        deleted = sum(F(1 << (n - j), j) for j in removed)
        tail_prefix = sum(F(1 << (n - j), j) for j in range(1, n + 1) if j not in removed)
        assert tail_prefix == full_prefix - deleted
        largest_power_of_three = 1
        while largest_power_of_three * 3 <= n:
            largest_power_of_three *= 3
        assert lcm(*range(1, cutoff + 1)) * largest_power_of_three % deleted.denominator == 0
        for prime in primes_to(n):
            if prime <= n // 6:
                continue
            residue = prime * tail_prefix - pow(2, n, prime) * small_sums[n // prime]
            assert residue.denominator % prime != 0 and residue.numerator % prime == 0
            assert tail_prefix.denominator % prime == 0
            assert tail_prefix.denominator % prime**2 != 0
    print(f"Fixed tail residue and exact pole checks through n={n}")


if __name__ == "__main__":
    verify_constants()
    verify_opposite_forms()
    verify_packets()
    verify_actual_visits()
    verify_sparse_control()
    verify_fixed_tails()
