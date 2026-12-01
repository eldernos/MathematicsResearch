#!/usr/bin/env python3
"""Exact certificates for the Phase 37 logarithm and classical paths."""

from fractions import Fraction as F
from itertools import accumulate
from math import comb, floor, isqrt, prod
from pathlib import Path
import tomllib

from phase28_classical_exploitation import ln_frac_encl
from phase30_classical_frontiers import atan_box, bellard_box
from phase30_log_two_innovations import limit_floor
from phase31_log_two_arithmetic import START, trajectory
from phase33_classical import in_ground
from phase33_factorial import stages
from phase34_classical import apery_prefixes, bbp_row, native_stage, primes_through, residue
from phase34_factorial_residues import euler_path


def signed_taylor(stop=4096):
    denominator, states, prefixes, forces, innovations, _ = trajectory(stop)
    bits = limit_floor(stop + 3)
    visits = word_01 = accepted_001 = lost_01 = 0
    for n in range(START, stop):
        phase_word = (bits >> (stop - n)) & 7
        carry = (bits >> (stop + 3 - n)) - prefixes[n]
        assert carry in (0, 1)
        visit = int(phase_word < 4 and not carry)
        next_carry = (bits >> (stop + 2 - n)) - prefixes[n + 1]
        assert 1 - innovations[n] == visit + next_carry - carry
        assert not visit or phase_word in (1, 2, 3)
        if phase_word in (2, 3):
            word_01 += 1
            lost_01 += not visit
            if not visit:
                block = 1 << (n.bit_length() - 1)
                assert n < block + n.bit_length() - 4
        accepted_001 += phase_word == 1 and visit
        visits += visit
    assert visits == word_01 + accepted_001 - lost_01
    assert denominator * sum(innovations) == (
        sum(states[:stop]) + sum(forces) + states[START] - states[stop]
    )
    lo = 10**6 * sum(states[:stop]) // (stop * denominator)
    print(f"ln 2 N={stop}: V={visits}, 01={word_01}, accepted 001={accepted_001}, "
          f"lost 01={lost_01}, mean in [{lo},{lo + 1}]/10^6")


def prefix_rows(terms):
    return list(accumulate(terms, initial=F(0)))


def stop_at(scale, bound):
    index = 0
    while scale * bound(index) > 1:
        index += 1
    return index


def logarithm_paths():
    s = 1090
    width = s // 32
    last = s + width + 2
    primes = [p for p in primes_through(5 * s // 8) if 9 * s < 16 * p < 10 * s]
    modulus = prod(primes)
    taylor = prefix_rows(F(1, j * 2**j) for j in range(1, last))
    atanh = prefix_rows(F(2, j * 3**j) for j in range(1, last, 2))
    mercator = {
        a: prefix_rows(F(1, j * a**j) for j in range(1, last))
        for a in (3, 4, 8)
    }
    paired = prefix_rows(
        F(1, (2*j - 1) * 6**(2*j - 1)) - F(1, 2*j * 36**j)
        for j in range(1, last // 4)
    )
    precision = last + 64
    lower = F(limit_floor(precision), 2**precision)
    upper = lower + F(1, 2**precision)
    signature = (F(1, 2), F(2, 3), F(1, 3), F(1, 2), F(1, 3))
    forbidden = {
        p: {-residue(r * (modulus // p), p) % p for r in signature}
        for p in primes
    }
    translations = []
    for slot, word in enumerate((0, int(("0011" * (width // 4 + 1))[:width], 2))):
        target = F(1, 2**(width + 8)) if slot == 0 else F(4*word + 1, 2**(width + 2))
        start_phase = lower * 2**s % 1
        first_grid = floor((target - start_phase) * modulus) + 1
        inverse_scale = pow(2**s, -1, modulus)
        for grid in range(first_grid, first_grid + 4096):
            index = (grid * inverse_scale) % modulus
            if all(index % p not in forbidden[p] for p in primes):
                translation = F(index, modulus)
                break
        else:
            raise AssertionError("No nearby denominator-preserving translation")
        shifted_lower = 2**s * (lower + translation)
        shifted_upper = 2**s * (upper + translation)
        assert floor(shifted_lower) == floor(shifted_upper)
        assert floor(2**width * (shifted_lower % 1)) == word
        assert floor(2**width * (shifted_upper % 1)) == word
        if slot == 0:
            assert shifted_upper % 1 < F(1, 2**(width + 6))
        translations.append(translation)

    visits = [0, 0]
    disagreements = [0, 0]
    fourth_pair_disagreements = 0
    for n in range(s, s + width + 1):
        scale = 2**n
        m = stop_at(scale, lambda j: F(1, (j + 1) * 2**j))
        h = stop_at(scale, lambda j: F(9, 4 * (2*j + 1) * 3**(2*j + 1)))
        k3 = stop_at(scale, lambda j: F(1, (j + 1) * 3**j))
        k4 = stop_at(scale, lambda j: F(2, 3 * (j + 1) * 4**j))
        m2 = n - (n.bit_length() - 1) + 2
        tighter = stop_at(scale, lambda j: F(3, 2 * (j + 1) * 3**j))
        k36 = stop_at(scale, lambda j: F(3, 6 * (2*j + 1) * 36**j))
        k8 = stop_at(scale, lambda j: F(3, 7 * (j + 1) * 8**j))
        fourth = mercator[3][tighter] + paired[k36] + mercator[8][k8]
        actual = (taylor[m], atanh[h], mercator[3][k3] + mercator[4][k4], taylor[m2], fourth)
        for p in primes:
            assert [residue(p * value, p) for value in actual] == [
                residue(value, p) for value in signature
            ]
            for i, a in enumerate(actual[:3]):
                for b in actual[:i]:
                    assert (a - b).denominator % p == 0
        assert 0 < scale * (lower - fourth) < scale * (upper - fourth) < 1
        fourth_pair_disagreements += floor(scale * fourth) != floor(scale * actual[0])
        for slot, translation in enumerate(translations):
            moved = tuple(value + translation for value in actual)
            assert [x.denominator for x in moved] == [x.denominator for x in actual]
            assert tuple(x - moved[0] for x in moved) == tuple(x - actual[0] for x in actual)
            rational_floors = [floor(scale * value) for value in moved]
            disagreements[slot] += len(set(rational_floors[:3] + rational_floors[4:])) > 1
            x_low, x_high = scale * (lower + translation), scale * (upper + translation)
            assert floor(2*x_low) == floor(2*x_high)
            visits[slot] += floor(x_low) == rational_floors[3] and floor(2*x_low) % 2 == 0
    assert visits[0] == disagreements[0] == 0
    assert visits[1] >= width // 4
    assert F(2, 9) + F(3, 14) + F(1, 21) == F(61, 126) < F(1, 2)
    assert F(4, 27) + F(3, 16) + F(3, 14) > F(1, 2)
    log_mass_upper = F(0)
    u = F(101, 100)
    for q in (0, 1):
        for m, left, right in ((1, F(1, 2), F(3, 4)), (2, F(3, 4), F(1))):
            start = max(left, F(3**m, 2) * (F(1, 2) - 2**q / (6*u)))
            if start < right:
                log_mass_upper += ln_frac_encl(right / start)[1]
    entropy_upper = log_mass_upper * ln_frac_encl(F(2))[1] / (4 * ln_frac_encl(F(9))[0])
    assert entropy_upper < F(847075, 10**7)
    print(f"ln 2 packet: {len(primes)} primes, {width + 1} shifts, translated visits "
          f"{visits}, original Taylor/fourth-path disagreements {fourth_pair_disagreements}")


def euler_zero_classes(modulus, reciprocal=False):
    previous, current = 1, 3 if reciprocal else 1
    zeros = []
    for k in range(1, modulus + 1):
        if current % modulus == 0:
            zeros.append(k)
        previous, current = current, ((4*k + 2) * current + previous) % modulus
    assert (previous, current) == ((1, 3 % modulus) if reciprocal else
                                  (modulus - 1, modulus - 1))
    return zeros


def factorial_schedules():
    killed = [
        p for p in primes_through(97) if p > 2
        and euler_zero_classes(p) and not euler_zero_classes(p**2)
    ]
    assert killed == [79] and euler_zero_classes(79) == [39]
    assert not euler_zero_classes(79**2)
    for reciprocal, primes in ((False, (17, 19, 23, 29, 37)),
                               (True, (17, 23, 29, 31, 37))):
        assert all(not euler_zero_classes(p, reciprocal) for p in primes)

    checks = 0
    path = euler_path(17)
    (p0, q0), (p1, q1) = path[10:12]
    determinant = p0*q1 - p1*q0
    assert abs(determinant) == 1
    for base in (2, 10, 79):
        clocks = {r: stages(base**r, 96) for r in (1, 2, 3, 5)}
        for i in range(48, 97):
            num, den, fine = clocks[1][i]
            anchor = num * base**fine // den
            f0, f1 = den*p0 - num*q0, den*p1 - num*q1
            for r, rows in clocks.items():
                coarse = r * rows[i][2]
                shift = fine - coarse
                assert shift == (fine + 1) % r + r - 1
                coarse_anchor = num * base**coarse // den
                quotient, suffix = divmod(anchor, base**shift)
                assert quotient == coarse_anchor
                for p, q in path:
                    d = base**fine*p - q*anchor
                    assert base**shift * (base**coarse*p - q*coarse_anchor) == d + q*suffix
                    a = (p*q1 - p1*q) // determinant
                    b = (p0*q - p*q0) // determinant
                    assert den*p - num*q == a*f0 + b*f1
                    checks += 1
    print(f"Euler: 79 is the nonlifting prime through 97, {checks} signed schedule checks")


def pi_prime_projection():
    prefix = prefix_rows(bbp_row(i) / 16**i for i in range(192))
    checks = 0
    for n in (32, 64, 96, 128, 192):
        m = native_stage(n, 1)
        rows = (4*n + 9) // 10 + 1
        bellard = sum(bellard_box(rows), F(0)) / 2
        terms = 2 * ((4*n + 7) // 8)
        machin = 16 * atan_box(5, terms)[0] - 4 * atan_box(239, terms)[0]
        primes = [p for p in primes_through(7*m) if 6*m < p < 7*m and p % 4 == 1]
        harmonic = sum((F(4, p) for p in primes), F(0))
        for p in primes:
            assert residue(p * prefix[m], p) == 4
            for other in (machin, bellard):
                assert other.denominator % p != 0
                assert (prefix[m] - other - harmonic).denominator % p != 0
                checks += 1
    assert checks > 0
    print(f"pi: {checks} transverse BBP/Machin and BBP/Bellard prime checks")


def apery_shell(k, precision):
    modulus = 2**precision
    normalized = 0
    values = []
    for n in range(1, 2**(k + 1)):
        valuation = (n & -n).bit_length() - 1
        binomial_depth = n.bit_count()
        exponent = 3*k + 1 - 3*valuation - binomial_depth
        assert exponent >= 0
        if exponent < precision:
            odd = (n >> valuation)**3 * (comb(2*n, n) >> binomial_depth)
            normalized += (5 if n % 2 else -5) * 2**exponent * pow(odd, -1, modulus)
            normalized %= modulus
        if n >= 2**k:
            values.append(normalized)
    return values


def apery_dynamics():
    k = 7
    values = apery_shell(k, 3*k + 3)
    deeper = apery_shell(k + 1, 3*k + 3)
    checks = 0
    for u, value in enumerate(values):
        for v in range(u + 1, len(values)):
            depth = k - (u ^ v).bit_length() + 1
            common_ones = (u >> (k - depth + 1)).bit_count()
            power = 2**(3*depth - 1 - common_ones)
            assert (values[v] - value) % (2*power) == power
            checks += 1
    jumps = [0, 0, 1]
    for h in range(3, 13):
        jumps.append(jumps[h - 2] + jumps[h - 3])
    for t in range(1, 13):
        shallow = [value % 2**t for value in values]
        assert len(set(shallow)) == 1 + sum(jumps[:t])
        assert shallow == [deeper[2*i] % 2**t for i in range(len(values))]
    prefixes = apery_prefixes(224)
    odd_checks = 0
    for p in primes_through(113):
        if p > 5:
            for m in range(p, min(2*p, 225)):
                assert residue(p**3 * prefixes[m], p**2) == residue(F(5, 4), p**2)
                odd_checks += 1
    print(f"Apéry: {checks} shell-cell differences, {odd_checks} odd second-layer checks, "
          f"{1 + sum(jumps[:12])} cells modulo 2^12")


def quadratic_returns():
    cutoff = 2048
    actual = []
    for c, cap in ((8, 2), (12, 2), (5, 4)):
        root = isqrt(c << (2*cutoff))
        returns = [(n, (root >> (cutoff - n)) % 2) for n in range(1, cutoff + 1)
                   if in_ground(c, n, root >> (cutoff - n))]
        for ((start, sign), (middle, _), (end, _)) in zip(
            returns, returns[1:], returns[2:]
        ):
            if (c == 8 and sign) or (c != 8 and not sign and middle - start >= 2):
                assert end - middle <= cap
        actual.append(len(returns))

    markers = list(accumulate((10 + (j + 1).bit_length() - 1 for j in range(1, 40)),
                              initial=16))
    bits = sum(2**(markers[-1] - position) for position in markers)
    synthetic = []
    for inner, outer, offsets in (
        ((F(1, 5), F(11, 20)), (F(1, 6), F(3, 5)), (1, 2)),
        ((F(1, 3), F(3, 4)), (F(4, 15), F(5, 6)), (1,)),
        ((F(2, 5), F(3, 4)), (F(3, 8), F(4, 5)), (1,)),
    ):
        expected = {position - step for position in markers for step in offsets}
        for n in range(markers[0] - 3, markers[-1]):
            y = F(bits, 2**(markers[-1] - n)) % 1
            if n in expected:
                assert inner[0] < y < inner[1]
            else:
                assert not outer[0] < y < outer[1]
        synthetic.append(len(expected))
    print(f"Quadratic ground visits through {cutoff}: {actual}; synthetic visits: {synthetic}")


def check_roster():
    root = Path(__file__).resolve().parent.parent
    roster = tomllib.loads((root / "docs/benchmarks/classical-constants.toml").read_text(
        encoding="utf-8"))["constant"]
    assert [row["id"] for row in roster] == [f"BC-{i:02}" for i in range(1, 51)]
    registry = tomllib.loads((root / "docs/registry/GF.toml").read_text(encoding="utf-8"))
    relevant = {f"GF-{i}" for i in range(176, 188)}
    assert relevant <= {row["id"] for row in registry["result"]}
    print("Roster: 50 fixed entries, GF-176 through GF-187 present")


if __name__ == "__main__":
    signed_taylor()
    logarithm_paths()
    factorial_schedules()
    pi_prime_projection()
    apery_dynamics()
    quadratic_returns()
    check_roster()
