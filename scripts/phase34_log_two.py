#!/usr/bin/env python3
"""Exact certificates for the Phase 34 Taylor mean, approximation and reset bounds."""

from fractions import Fraction as F
from math import lcm

from phase28_classical_exploitation import (
    decoupled_rh_encl,
    ln_frac_encl,
    outward_hi,
    outward_lo,
)
from phase30_log_two_innovations import limit_floor, stage
from phase31_log_two_arithmetic import START, trajectory


K = F(3376665, 10**6)
LAMBDA = F(916371, 10**6)


def lucas_mass(cutoff=500):
    """Enclose the period-four integral using monotone tails."""
    lower = upper = F(0)
    for left, right in ((F(4, 3), F(2)), (F(8, 3), F(3))):
        partial = sum(1 / (4 * j + left) - 1 / (4 * j + right) for j in range(cutoff))
        a = 4 * cutoff + left
        b = 4 * cutoff + right
        lower += partial + (right - left) / (4 * b)
        upper += partial + (right - left) / (4 * a) + 1 / a - 1 / b
    return outward_lo(lower), outward_hi(upper)


def verify_constants():
    ln2_lo, ln2_hi = ln_frac_encl(F(2))
    half_deficit = F(347, 4000) - ln2_hi / 8
    assert half_deficit > F(1, 10_000)
    assert F(24, 25)**8 > 2 * F(7, 8)**8
    print(f"Half the dyadic deficit > {outward_lo(half_deficit)}")

    # Only the saddle enclosures are used from the Phase 28 routine.
    _, _, gi_lo, _, _, ga_hi, *_ = decoupled_rh_encl(3, 3, 2, 4, F(1), m_cut=3)
    mass_lo, mass_hi = lucas_mass()
    margin = LAMBDA * (gi_lo + mass_lo - 1 + ln2_lo / 4) - ln2_hi
    exponent = 1 + LAMBDA * ((1 + ga_hi - mass_lo) / ln2_lo - F(1, 4))
    assert margin > F(2, 10**7)
    assert exponent < K
    collision_coeff = 2 * ln2_lo / ln_frac_encl(K)[1]
    assert collision_coeff > F(113921, 10**5)
    assert 1 / (K - 1) > F(420757, 10**6)
    print(f"Lucas mass in [{mass_lo}, {mass_hi}], margin > {outward_lo(margin)}")
    print(f"Dyadic exponent < {outward_hi(exponent)}, certified K = {K}")
    print(f"Window lower density >= {1 / (K - 1)}")
    print(f"Collision log coefficient > {outward_lo(collision_coeff)}")


def ceil(value):
    return -((-value.numerator) // value.denominator)


def verify_grid(s, width, den, states, forces):
    common = lcm(*range(1, stage(s, 2) // 2 + 1))
    modulus = common // (common & -common)
    assert den % modulus == 0
    force = 0
    for term in forces[s:s + width]:
        force = 2 * force + term
    scale = 1 << width
    lo = F((scale - 1) * den - force, scale * den)
    hi = lo + F(1, scale)
    assert 0 <= lo < hi <= 1
    seed = F(states[s], den)
    neutral = ceil(modulus * (hi - seed)) - ceil(modulus * (lo - seed))
    assert abs(neutral - F(modulus, scale)) < 1
    if s == 20:
        direct_count = 0
        for j in range(modulus):
            state = (states[s] + j * (den // modulus)) % den
            all_neutral = True
            for term in forces[s:s + width]:
                symbol, state = divmod(2 * state + term, den)
                all_neutral &= symbol == 1
            direct_count += all_neutral
        assert direct_count == neutral
    return modulus, neutral


def verify_actual(end=8192):
    den, states, prefixes, forces, symbols, _ = trajectory(end)
    true_prefix = limit_floor(end)
    visits = [0] * START
    for n in range(START, end):
        carry = (true_prefix >> (end - n)) - prefixes[n]
        next_carry = (true_prefix >> (end - n - 1)) - prefixes[n + 1]
        digit = (true_prefix >> (end - n - 1)) & 1
        assert carry in (0, 1) and next_carry in (0, 1)
        assert carry == 0 or digit == 0
        visit = int(digit == 0 and carry == 0)
        assert 1 - symbols[n] == visit + next_carry - carry
        visits.append(visit)
    for stop in (64, 256, 1024, 4096, end):
        phase_sum = sum(states[START:stop])
        force_sum = sum(forces[START:stop])
        assert den * sum(symbols[START:stop]) == (
            phase_sum + force_sum + states[START] - states[stop]
        )
        mean = F(phase_sum, den * stop)
        print(f"N={stop}: V={sum(visits[:stop])}, phase mean in "
              f"[{outward_lo(mean, 10**6)}, {outward_hi(mean, 10**6)}]")
    for block in (16, 64, 256, 1024, 4096):
        s = block + block.bit_length() - 1
        width = block // 2
        modulus, neutral = verify_grid(s, width, den, states, forces)
        samples = range(s, s + width, 2)
        disjoint_01 = sum(((true_prefix >> (end - n - 2)) & 3) == 1 for n in samples)
        local_visits = sum(visits[s:s + width])
        assert local_visits >= disjoint_01
        print(f"s={s}, W={width}: actual V={local_visits}, disjoint 01={disjoint_01}; "
              f"grid Q bits={modulus.bit_length()}, neutral seeds={neutral}")


if __name__ == "__main__":
    verify_constants()
    verify_actual()
