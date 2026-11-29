#!/usr/bin/env python3
"""Exact Phase 31 Taylor experiments. Each cutoff uses starts 8 <= n < N.

Windows use lookahead beyond N. Events, words, pairs and Walsh coefficients
are calculated from rational Taylor sums. An independent atanh enclosure
checks intrinsic quantities and the carry convention. No third-party packages.
"""

import argparse
from collections import Counter
from fractions import Fraction as F
from math import comb, gcd, lcm

from phase30_log_two_innovations import limit_floor, primes_to, stage


START = 8
WIDTHS = (4, 8, 12)
LAGS = (1, 7, 31)


def moments(order):
    values = []
    for i in range(order + 1):
        values.append(1 + sum(comb(i, j) * value for j, value in enumerate(values)))
    return values


def tail(n, order, values):
    """Return rational truncation and an absolute error bound."""
    m = stage(n, 2)
    multiplier = 1 << (n - m)
    poly = 0
    for i in range(order):
        poly = m * poly + (-1)**i * values[i]
    return F(multiplier * poly, m**order), F(multiplier * values[order], m**(order + 1))


def direct_scaled(n, m):
    return sum(F(1 << n, j << j) for j in range(1, m + 1))


def trajectory(end):
    den = 1
    for j in range(1, stage(end, 2) + 2):
        den = lcm(den, j)
    initial = direct_scaled(START, stage(START, 2))
    assert initial == F(18608, 105)
    integer = initial // 1
    state = (initial.numerator * (den // initial.denominator)) % den
    # Lists are indexed by the mathematical shift.
    states, prefixes, incoming, symbols, crossings = ([0] * START for _ in range(5))
    for n in range(START, end):
        m = stage(n, 2)
        term = (den // (m + 1)) << (n - m)
        held = stage(n + 1, 2) == m
        force = 0 if held else term
        states.append(state)
        prefixes.append(integer)
        incoming.append(force)
        crossings.append(int(2 * state + term >= 2 * den))
        a, state = divmod(2 * state + force, den)
        symbols.append(a)
        integer = 2 * integer + a
        assert 0 <= a <= 2 and (a == 2) == (crossings[n] and not held)
        assert a % 2 == integer % 2
        # Direct Horner evaluation uses the new stage, including its held steps.
        if n + 1 >= 16 and (n + 1) & n == 0:
            direct = 0
            for j in range(1, stage(n + 1, 2) + 1):
                direct = 2 * direct + den // j
            assert direct << (n + 1 - stage(n + 1, 2)) == integer * den + state
    prefixes.append(integer)
    states.append(state)
    return den, states, prefixes, incoming, symbols, crossings


def outward(num, den, scale=1000000):
    return f"[{num * scale // den},{-(-num * scale // den)}]/{scale}"


def verify_states(end, data, values):
    den, states, prefixes, forces, symbols, _ = data
    guard = 70
    unit = 1 << guard
    true = limit_floor(end + guard)
    # 0 <= y_n - ylo[n]/unit < 1/unit with a common certified real.
    ylo = [0] * START
    uncorrected = [0] * START
    for n in range(START, end):
        scaled = true >> (end - n)
        integer, y = divmod(scaled, unit)
        ylo.append(y)
        carry = integer - prefixes[n]
        digit = 2 * y // unit
        carry_next = (true >> (end + guard - n - 1)) - prefixes[n + 1]
        assert carry in (0, 1) and carry_next in (0, 1)
        assert not (carry and digit)
        uncorrected.append(int(not digit and not carry))
        assert 1 - symbols[n] == uncorrected[n] + carry_next - carry
        assert (symbols[n] == 2) == (carry == 1 and carry_next == 0)
        assert carry_next - carry == int(digit == 1 and carry_next == 1) - int(symbols[n] == 2)
        word3 = 8 * y // unit
        if uncorrected[n]:
            assert word3 in (1, 2, 3)
        if word3 in (2, 3) and not uncorrected[n]:
            k = n.bit_length() - 1
            assert n < (1 << k) + k - 3
        if n <= 32 or n & (n - 1) == 0 or n & (n + 1) == 0:
            low = F(carry) + F(y, unit) - F(states[n], den)
            m = stage(n, 2)
            jmax = max(200, 10 * n.bit_length() + 32)
            finite = sum(F(1, (m + j) << j) for j in range(1, jmax + 1))
            low2 = finite * (1 << (n - m))
            high2 = low2 + F(1 << (n - m), (m + jmax + 1) << jmax)
            for order in range(1, 9):
                approx, error = tail(n, order, values)
                left, right = sorted((approx, approx + (-1)**order * error))
                # At very high n, the analytic enclosure may be tighter than
                # the independent atanh guard. Check intersection in both cases.
                assert low < right and left < low + F(1, unit)
                assert left < low2 < high2 < right
    assert sum(symbols[START:end]) * den == (
        sum(states[START:end]) + sum(forces[START:end]) + states[START] - states[end])
    return ylo, unit, uncorrected


def window_checks(stop, data, values):
    den, states, prefixes, _, symbols, _ = data
    width = (stop - 1).bit_length()
    approximations = [None] * START + [tail(n, 4, values) for n in range(START, stop + width + 1)]
    bad = ambiguous = neutral = 0
    for n in range(START, stop):
        length = n.bit_length() - 1
        scale = 1 << length
        end = n + length
        exact = prefixes[end] - scale * prefixes[n] == scale - 1
        assert exact == all(a == 1 for a in symbols[n:end])
        neutral += exact
        head, head_error = approximations[n]
        last, last_error = approximations[end]
        force_approx = scale * head - last
        q = force_approx.denominator
        test = scale * states[n] * q + force_approx.numerator * den
        predicted = (scale - 1) * den * q <= test < scale * den * q
        error = scale * head_error + last_error
        fringe = min(states[end], den - states[end]) * error.denominator <= den * error.numerator
        ambiguous += fringe
        bad += predicted != exact
        assert predicted == exact or fringe
    return neutral, ambiguous, bad


def cross_lags(stop, data, primes):
    den, states, _, forces, _, _ = data
    results = []
    for lag in LAGS:
        rare = checks = 0
        previous = -stop
        for n in range(START, stop):
            block = 1 << (n.bit_length() - 1)
            other = n + lag
            if other >= 2 * block:
                continue
            diff = (states[other] - states[n]) % den
            if 4 * lag <= block and 64 * block * min(diff, den - diff) <= lag * den:
                if previous >= block:
                    assert (1 << (n - previous)) * 4 * lag > block
                previous = n
                rare += 1
            if other + 1 < 2 * block:
                delta = forces[other] - forces[n]
                m = stage(n, 2)
                assert delta * (m + 1) * (m + lag + 1) == -(block // 4) * lag * den
                assert (2 * diff + delta - states[other + 1] + states[n + 1]) % den == 0
            if n != block:
                continue
            checks += verify_paired_poles(n, other, diff, den, primes)
        results.append((lag, rare, checks))
    return results


def verify_paired_poles(n, other, diff, den, primes):
    common = gcd(diff, den)
    reduced = den // common
    numerator = diff // common
    m, m2 = stage(n, 2), stage(other, 2)
    checks = 0
    for p in primes:
        if p > m2:
            break
        if 2 * p <= m2:
            continue
        residue = 0
        if reduced % p == 0:
            residue = numerator * pow(reduced // p, -1, p) % p
        expected = pow(2, other - p, p)
        if p <= m:
            expected -= pow(2, n - p, p)
        assert residue == expected % p
        checks += 1
    return checks


def word_report(start, stop, length, symbols):
    size = 1 << length
    counts = [0] * size
    words = []
    word = 0
    for a in symbols[start:start + length - 1]:
        word = 2 * word + (a & 1)
    for n in range(start, stop):
        word = (2 * word + (symbols[n + length - 1] & 1)) % size
        counts[word] += 1
        words.append(word)
    pairs = sum(c * c for c in counts)
    spectrum = counts[:]
    step = 1
    while step < size:
        for i in range(0, size, 2 * step):
            for j in range(i, i + step):
                x, y = spectrum[j], spectrum[j + step]
                spectrum[j], spectrum[j + step] = x + y, x - y
        step *= 2
    total = stop - start
    walsh = sum(x * x for x in spectrum[1:])
    assert spectrum[0] == total and walsh + total**2 == size * pairs
    # Independent check of the coefficient with largest nontrivial magnitude.
    mask = max(range(1, size), key=lambda s: abs(spectrum[s]))
    assert spectrum[mask] == sum(1 - 2 * (bin(w & mask).count("1") % 2) for w in words)
    lag_counts = [sum(x == y for x, y in zip(words, words[d:])) for d in LAGS]
    # Floors of 1024 log2(k) from integer powers, in units of 1/1024 bit.
    def log_floor(k):
        return (k**1024).bit_length() - 1
    logs = {k: log_floor(k) for k in set(counts) if k}
    count_log = sum(k * logs[k] for k in counts if k)
    shannon = log_floor(total) * total - count_log
    collision = 2 * log_floor(total) - log_floor(pairs)
    print(f"  L={length} Q={pairs}/{total**2} neutral={counts[-1]}"
          f" Walsh^2(excl.0)={walsh}/{total**2} max=({mask},{spectrum[mask]})/{total}"
          f" lag matches={lag_counts} H(bits)=[{shannon // total - 1},{-(-shannon // total) + 1}]/1024"
          f" H2(bits)=[{collision - 1},{collision + 2}]/1024")


def log_interval(value, terms=24):
    z = (value - 1) / (value + 1)
    assert 0 <= z < 1
    low = 2 * sum(z**(2 * i + 1) / (2 * i + 1) for i in range(terms))
    return low, low + 2 * z**(2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))


def reset_certificate():
    starts = (256, 384, 576)
    den, states, _, forces, _, _ = trajectory(starts[-1])
    primes = primes_to(starts[-1])
    perturbed = states[:]
    running_den = 1
    jumps = checks = 0
    for start, stop in zip(starts, starts[1:]):
        modulus = lcm(*range(1, stage(start, 2) // 2 + 1))
        modulus //= modulus & -modulus
        guard = modulus.bit_length() + 40
        unit = 1 << guard
        y = limit_floor(start + guard) % unit
        shift = modulus * y // unit
        assert modulus * (y + 1) // unit == shift
        theta = (states[start] - shift * (den // modulus)) % den
        if start != starts[0]:
            jumps += theta != (2 * perturbed[start - 1] + forces[start - 1]) % den
        for n in range(start, stop):
            perturbed[n] = theta
            a, theta = divmod(2 * theta + forces[n], den)
            assert a == 1
            discrepancy_den = den // gcd(perturbed[n] - states[n], den)
            running_den = lcm(running_den, discrepancy_den)
            m = stage(n, 2)
            # This checks preservation simultaneously against every earlier
            # state: each translation through n is integral at these primes.
            for p in primes:
                if p > m:
                    break
                if 2 * p > m:
                    assert running_den % p
                    checks += 1
    assert jumps == 1
    for n, other in ((256, 384), (383, 384), (256, 575), (381, 571)):
        diff = (perturbed[other] - perturbed[n]) % den
        verify_paired_poles(n, other, diff, den, primes)
    print(f"two local reset blocks [256,384),[384,576): {jumps} jump, "
          f"320 neutral local steps, {checks} top-prime coprimality checks")


def report(stop, data, verification, values, primes):
    den, states, _, _, symbols, crossings = data
    ylo, unit, clear = verification
    length = stop - START
    counts = Counter(symbols[START:stop])
    near_phase = near_true = 0
    changed_crossings = 0
    held_crossings = []
    for n in range(START, stop):
        block = 1 << (n.bit_length() - 1)
        near_phase += block * min(states[n], den - states[n]) <= den
        # Both endpoints of the exact enclosure give the same closed test.
        y = ylo[n]
        near = block * min(y, unit - y) <= unit
        assert near == (block * min(y + 1, unit - y - 1) <= unit)
        near_true += near
        frozen = block * unit <= 8 * n * y < 2 * block * unit
        assert frozen == (block * unit <= 8 * n * (y + 1) < 2 * block * unit)
        changed_crossings += frozen != crossings[n]
        if n == 2 * block - 1 and crossings[n]:
            held_crossings.append(n)
    print(f"N={stop} starts={length} counts={[counts[i] for i in range(3)]}"
          f" crossings={sum(crossings[START:stop])} clear zeros={sum(clear[START:stop])}"
          f" phase<=1/2={sum(2 * s <= den for s in states[START:stop])}"
          f" mean phase={outward(sum(states[START:stop]), den * length)}"
          f" near integer(phase,orbit)={near_phase},{near_true}")
    print(f"  crossing clock replacements changed={changed_crossings} held crossings={held_crossings}")
    phase_counts = Counter(states[START:stop])
    phase_pairs = sum(count * count for count in phase_counts.values())
    wide_checks = 0
    for other in sorted({stop - 1, 1 << ((stop - 1).bit_length() - 1)}):
        for n in sorted({START, other // 2, 2 * other // 3, 3 * other // 4, other - 1}):
            diff = (states[other] - states[n]) % den
            wide_checks += verify_paired_poles(n, other, diff, den, primes)
    print(f"  exact phase pairs={phase_pairs}/{length**2} wide-lag prime tests={wide_checks}")
    print("  log-window (neutral,within error,disagree)", window_checks(stop, data, values))
    print("  lag (d,near coincidence,prime tests)", cross_lags(stop, data, primes))
    for width in WIDTHS:
        word_report(START, stop, width, symbols)
    block = 1 << ((stop // 2).bit_length() - 1)
    for quarter in range(4, 9):
        n = block * quarter // 4
        v = F(n, block)
        low, high = log_interval(2 * v)
        low, high = low / (8 * v), high / (8 * v)
        print(f"  clock B={block} v={v} C={sum(crossings[START:n])}/{n - START}"
              f" normal profile=[{low * 10**6 // 1},{-(-high * 10**6 // 1)}]/1000000")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cutoffs", type=int, nargs="+", default=[1024, 4096, 16384])
    args = parser.parse_args()
    if min(args.cutoffs) < 64:
        parser.error("cutoffs must be at least 64")
    stop = max(args.cutoffs)
    end = stop + max(stop.bit_length(), max(WIDTHS), max(LAGS)) + 2
    values = moments(8)
    assert values[:7] == [1, 2, 6, 26, 150, 1082, 9366]
    # An actual held advance can differ from adding a term at fixed position.
    m = stage(15, 3)
    assert stage(16, 3) == m and direct_scaled(15, m + 1) // 1 == direct_scaled(15, m) // 1 + 1
    assert direct_scaled(16, m) // 1 - 2 * (direct_scaled(15, m) // 1) == 1
    reset_certificate()
    data = trajectory(end)
    verification = verify_states(end, data, values)
    primes = primes_to(end)
    for cutoff in sorted(set(args.cutoffs)):
        report(cutoff, data, verification, values, primes)
    print("All exact arithmetic checks passed.")


if __name__ == "__main__":
    main()
