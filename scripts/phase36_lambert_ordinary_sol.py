#!/usr/bin/env python3
"""Exact finite diagnostics and rational checks for Phase 36 Wave I, Track B."""

import argparse
from collections import Counter
from fractions import Fraction
from itertools import product
from math import factorial


PROFILES = (1, 4, 8, 9, 16, 25, 27, 36, 64, 72)
HORIZONS = (1, 2, 3, 4, 6, 8, 12, 16)
GUARD = 80


def exp_upper(exponent, terms=40):
    total = sum(Fraction(exponent**i, factorial(i)) for i in range(terms + 1))
    next_term = Fraction(exponent**(terms + 1), factorial(terms + 1))
    return total + next_term / (1 - Fraction(exponent, terms + 2))


def log_interval(value):
    power = value.bit_length() - 1
    lower = Fraction()
    upper = Fraction()
    for ratio, count in ((Fraction(2), power), (Fraction(value, 1 << power), 1)):
        argument = (ratio - 1) / (ratio + 1)
        partial = 2 * sum(argument**i / i for i in range(1, 32, 2))
        lower += count * partial
        upper += count * (partial + 2 * argument**33 / (33 * (1 - argument**2)))
    return lower, upper


def check_discrepancy():
    divisor = 44
    product_loss = Fraction(264, 1_000_000)
    sieve_loss = Fraction(109, 1_000_000)
    for exponent, moment_cap, threshold, intensity, loss in (
        (3, Fraction(825801, 100_000), Fraction(divisor, 8), 1, product_loss),
        (2, Fraction(3684, 1000), Fraction(3 * divisor, 16), 2, sieve_loss),
    ):
        analytic_moment = sum(Fraction(exponent**i, i * factorial(i)) for i in range(1, 41))
        exp_partial = sum(Fraction(exponent**i, factorial(i)) for i in range(41))
        analytic_moment += (exp_upper(exponent) - exp_partial) / 41
        assert analytic_moment < moment_cap
        decay = exponent * threshold - intensity * moment_cap
        assert sum(decay**i / factorial(i) for i in range(41)) * loss > 1
    resolution = 512
    scale = 1 << 24
    first = (resolution + divisor - 1) // divisor
    reciprocal = [scale // (i + 1) for i in range(resolution)]
    removed = Fraction(sum(reciprocal[i] * reciprocal[j]
                           for i in range(first, resolution)
                           for j in range(max(first, resolution - i), resolution)), scale**2)
    mu_low, mu_high = log_interval(divisor)
    assert mu_low > Fraction(7, 2) and mu_high < 4
    displacement_cost = Fraction(22494, 10_000)
    assert mu_high + (4 - mu_high)**2 - removed < displacement_cost
    kept = 1 - product_loss - Fraction(1, 65536) - Fraction(1, 10**6)
    sieve = 1 / (1 - sieve_loss)
    weights = [min(2 * i - 1, 2 * (17 - i) - 1, Fraction(19, 2)) for i in range(1, 17)]
    mass = sum(weights)
    energy = sum(weight**2 for weight in weights)
    assert (mass, energy) == (107, Fraction(1743, 2))
    for shift in range(-16, 17):
        lost = sum(weight for i, weight in enumerate(weights) if not 0 <= i + shift < 16)
        assert lost <= shift**2
    coverage = (kept * mass - displacement_cost)**2 / (2 * energy + sieve * mass**2)
    transition = Fraction(10776, 1_000_000)
    assert (coverage - Fraction(669558, 10**6)) / 15 > transition
    distance = Fraction(8191, 8192)
    gap = min([(r + 1) * transition + distance / 2**(r + 2) for r in range(2, 7)]
              + [8 * transition])
    assert gap == 5 * transition + distance / 64
    assert gap > distance / 16
    assert gap < min(distance / 8, Fraction(1, 14))
    assert 1 - gap < Fraction(9305, 10000)
    print(f"coverage > {Fraction(8311, 10000)}, transition >= {transition}, D+ <= {1 - gap}")
    assert coverage > Fraction(8311, 10000)


def check_bundle_floor():
    group_size = 36
    k = 2
    _, log_high = log_interval(396)
    ratio = Fraction(1001, 999)
    assert 1 + ratio * (log_high + Fraction(11, 6)) < Fraction(885, 100)
    success = (1 - Fraction(1, 1000)) * Fraction(6, 11) / 60
    atom_floor = Fraction(99, 100 * k)
    first_moment = Fraction(1, 120) * atom_floor**group_size / factorial(group_size)
    assert success > Fraction(1, 120)
    second_moment = Fraction(1001, 1000) * sum(
        Fraction(1, k**(group_size + t) * factorial(group_size - t) * factorial(t)**2)
        for t in range(group_size + 1))
    carry_floor = first_moment**2 / (2 * k * second_moment)
    assert carry_floor > Fraction(1, 10**61)
    print("explicit ordinary E(4) carry floor > 10^-61")


def check_local_inequalities():
    count = 0
    for raw in product(range(4), repeat=5):
        for boundary in range(4):
            incoming = boundary
            outgoing = []
            digits = []
            for arrival in reversed(raw):
                carry, digit = divmod(arrival + incoming, 2)
                assert carry == arrival // 2 + incoming // 2 + (arrival % 2) * (incoming % 2)
                outgoing.append(carry)
                digits.append(digit)
                incoming = carry
            if not any(digits) and any(raw):
                assert outgoing[-1] > 0
            count += 1
    for span in range(1, 9):
        for sources in product(range(1 << span), repeat=2):
            total = sum(sources)
            carry_mass = sum(s.bit_count() for s in sources) - total.bit_count()
            assert carry_mass >= 0
            if sources[0] & sources[1] == 0:
                assert carry_mass == 0
    print(f"local carry recurrence checks: {count}")


def check_balanced_control():
    origins = 5
    tested = 0
    for packets in product(product(range(2), range(3)), repeat=origins):
        raw = [0] * (origins + 2)
        for j, (digit, length) in enumerate(packets):
            raw[j + length] += digit << length
        incoming = 0
        for j in reversed(range(len(raw))):
            digit, length = packets[j] if j < origins else (0, 0)
            assert raw[j] % 2 == digit * (length == 0)
            assert incoming % 2 == digit * (length > 0)
            incoming, output = divmod(raw[j] + incoming, 2)
            assert output == digit
        assert incoming == 0
        tested += 1
    print(f"balanced packet parity checks: {tested}")


def divisor_data(limit):
    smallest = list(range(limit + 1))
    for prime in range(2, limit + 1):
        if smallest[prime] == prime:
            for n in range(prime * prime, limit + 1, prime):
                if smallest[n] == n:
                    smallest[n] = prime
    tau = [1] * (limit + 1)
    part = [1] * (limit + 1)
    for n in range(2, limit + 1):
        prime = smallest[n]
        unit = n // prime
        exponent = 1
        while unit % prime == 0:
            unit //= prime
            exponent += 1
        tau[n] = (exponent + 1) * tau[unit]
        part[n] = (n // unit if exponent > 1 else 1) * part[unit]
    return tau, part


def exact_digits(tau, stretch, width, last_source):
    """Enclose the coefficient-series tail in radix 2**stretch."""
    radix = 1 << stretch
    # sum_{i>=1}(last_source+i)/radix**i <= last_source+2.
    lower, upper = 0, last_source + 2
    digits = bytearray(stretch * last_source)
    for n in range(last_source, 0, -1):
        lower, low_digit = divmod(tau[n] + lower, radix)
        upper, high_digit = divmod(tau[n] + upper, radix)
        if stretch * n <= width:
            assert low_digit == high_digit and lower == upper
        for bit in range(stretch):
            digits[stretch * n - bit - 1] = (low_digit >> bit) & 1
    assert lower == upper
    return lower, digits


def raw_columns(tau, part, stretch, width, guard):
    profile_streams = {u: bytearray(width + guard + 1) for u in (*PROFILES, 0)}
    raw = bytearray(width + guard + 1)
    previous = [0] * (width + 1)
    near = Counter()
    for n, coefficient in enumerate(tau[1:], 1):
        profile = part[n] if part[n] in profile_streams else 0
        while coefficient:
            low_bit = coefficient & -coefficient
            column = stretch * n - (low_bit.bit_length() - 1)
            if 0 < column <= width + guard:
                raw[column] += 1
                profile_streams[profile][column] += 1
                if column <= width:
                    if previous[column]:
                        gap = n - previous[column]
                        near[min(gap, 9)] += 1
                    previous[column] = n
            coefficient -= low_bit
    return raw, profile_streams, near


def carry_census(raw, digits, integer_part, width):
    carries = [integer_part]
    for column in range(1, width + 1):
        carries.append(2 * carries[-1] + digits[column - 1] - raw[column])
        assert carries[-1] >= 0
    return carries


def finite_diagnostics(tau, part, stretch, sources):
    width = stretch * sources
    horizon = GUARD
    last = sources + 2 * (width + 1).bit_length() + horizon
    assert stretch * (last + 1) - (last + 1).bit_length() + 1 > width + horizon
    raw, profiles, near = raw_columns(tau[:last + 1], part, stretch, width, horizon)
    integer_part, digits = exact_digits(tau, stretch, width + horizon, last)
    carries = carry_census(raw, digits, integer_part, width + horizon)
    raw_count = sum(raw[1:width + 1])
    carry_count = sum(carries[:width])
    ones = sum(digits[:width])
    assert ones == raw_count - carry_count + carries[width] - carries[0]
    occupancy = Counter(raw[1:width + 1])
    assert sum(near.values()) == raw_count - (width - occupancy[0])
    incoming = Counter((raw[j] % 2, min(2, carries[j])) for j in range(1, width + 1))
    parity_propagation = sum((raw[j] & carries[j]) & 1 for j in range(1, width + 1))
    upper_layers = sum(carries[j] >> 1 for j in range(1, width + 1))
    windows = [0] * len(HORIZONS)
    odd_runs = 0
    active = False
    by_multiplicity = Counter()
    for j in range(width + horizon, 0, -1):
        count = raw[j]
        passed = bool(count % 2 and active)
        if j <= width:
            odd_runs += passed
            by_multiplicity[count] += carries[j - 1]
        active = passed or count >= 2
    local = [0] * len(HORIZONS)
    width_four_layers = Counter()
    for j in range(width + horizon, 0, -1):
        for i, span in enumerate(HORIZONS):
            removed = raw[j + span] if j + span <= width + horizon else 0
            local[i] = ((local[i] - removed) >> 1) + (raw[j] << (span - 1))
            if j + span <= width + horizon + 1 and j <= width:
                carry = local[i] >> span
                assert carry <= carries[j - 1]
                assert (local[i] + carries[j + span - 1]) >> span == carries[j - 1]
                windows[i] += carry
                if span == 4:
                    width_four_layers[carry] += 1
    assert windows == sorted(windows)
    profile_carries = {}
    for u, stream in profiles.items():
        low, high = 0, carries[width + horizon]
        count = 0
        for j in range(width + horizon, 0, -1):
            low = (stream[j] + low) >> 1
            high = (stream[j] + high) >> 1
            if j <= width:
                assert low == high
                count += low
        profile_carries[u] = count
    assert sum(profile_carries.values()) <= carry_count
    profile_sources = Counter(part[1:sources + 1])
    four_with_three = sum(part[n] == 4 for n in range(3, sources + 1, 3))
    involved_arrivals = {u: sum(stream[j] for j in range(1, width + 1) if raw[j] >= 2)
                         for u, stream in profiles.items()}
    immediate = windows[0]
    assert immediate + parity_propagation + upper_layers == carry_count
    assert immediate + odd_runs <= carry_count
    print(f"finite k={stretch}, N={width}, raw={raw_count}, carries={carry_count}, ones={ones}")
    print(f"  occupancy {sorted(occupancy.items())}")
    print(f"  outgoing carries by occupancy {sorted(by_multiplicity.items())}")
    print(f"  (raw parity, incoming 0/1/2+) {sorted(incoming.items())}")
    print(f"  carries at widths {HORIZONS}: {windows}; odd-run addition {odd_runs}")
    print(f"  W=4 carry histogram {sorted(width_four_layers.items())}")
    print(f"  exact propagation: {parity_propagation} odd/odd, {upper_layers} higher-layer")
    print(f"  isolated profile carries {profile_carries}; other = profile 0")
    print(f"  collision participants by profile {involved_arrivals}")
    print(f"  source profile counts {[(u, profile_sources[u]) for u in PROFILES]},"
          f" of profile 4 with v_3(n)=1: {four_with_three}")
    print(f"  successive same-column source gaps (9 = 9+) {sorted(near.items())}")
    return ones, carry_count, tuple(windows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sources", nargs="+", type=int, default=(10_000, 100_000, 500_000))
    args = parser.parse_args()
    assert min(args.sources) >= 100
    check_discrepancy()
    check_bundle_floor()
    check_local_inequalities()
    check_balanced_control()
    maximum = max(args.sources)
    tau, part = divisor_data(maximum + 2 * (4 * maximum + 1).bit_length() + GUARD)
    for sources in args.sources:
        for stretch in (1, 2, 3, 4):
            finite_diagnostics(tau, part, stretch, sources)


if __name__ == "__main__":
    main()
