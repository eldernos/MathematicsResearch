#!/usr/bin/env python3
"""Replay Phase 45 Tracks A and B. Every printed count is finite."""

import ast
from collections import Counter
from fractions import Fraction as F
from math import comb, gcd, lcm
from pathlib import Path


def floor(value):
    return value.numerator // value.denominator


def frac(value):
    return value - floor(value)


def power_index(n, p):
    exponent = 0
    while n % p == 0:
        n //= p
        exponent += 1
    return exponent


def ilog(n, p):
    exponent = 0
    while n >= p:
        n //= p
        exponent += 1
    return exponent


def unit_part(n, primes):
    for prime, _ in primes:
        n //= prime ** power_index(n, prime)
    return n


def residue(value, modulus):
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def prefix(base, numerator, denominator, digits):
    """Independent positive atanh enclosure for log(numerator/denominator)."""
    z = F(numerator - denominator, numerator + denominator)
    assert 0 < z < 1
    z_squared = z * z
    term = 2 * z
    total = F(0)
    scale = base ** digits
    for index in range(2 * digits + 8):
        total += term / (2 * index + 1)
        term *= z_squared
        error = term / ((2 * index + 3) * (1 - z_squared))
        if scale * error < 1 and floor(scale * total) == floor(scale * (total + error)):
            return floor(scale * total)
    raise AssertionError("reference prefix unresolved")


def scaled_reference(integer, base, digits, shift):
    scale = base ** (digits - shift)
    return F(integer, scale), F(integer + 1, scale)


def cell_range(lower, upper, scale):
    assert lower <= upper
    return floor(scale * lower), floor(scale * upper)


def arc_test(lower, upper, left, right):
    translate = floor(lower - left)
    return translate + left <= lower and upper < translate + right


def tail_bounds(n, sign):
    if sign == 0:
        return F(1, n + 2), F(1, n + 1)
    return F(1, (n + 2) * (n + 3)), F(1, (n + 1) * (n + 2))


def bit_at(word, digits, shift):
    return (word >> (digits - shift - 1)) & 1


def runs(values, first):
    """Half-open maximal constant intervals of a finite sequence."""
    left = first
    value = values[0]
    for right, next_value in enumerate(values, first):
        if next_value != value:
            yield left, right, value
            left, value = right, next_value
    yield left, first + len(values), value


def native_profile(word, precision, limit, horizons):
    head, other = F(0), F(0)
    phases = []
    opposite = []
    wraps = []
    bases = []
    heads = []
    bits = [bit_at(word, precision, n) for n in range(1, limit + 2)]
    for n, digit in enumerate(bits, 1):
        head = 2 * head + F(1, n)
        other = 2 * other + F(1, n * (n + 1))
        heads.append(head)
        delta = F(1, n + 1)
        assert head + other == (1 << n) - delta
        r, s = frac(head), frac(other)
        lo, hi = scaled_reference(word, 2, precision, n)
        assert floor(lo) == -floor(-hi) - 1
        plus = floor(lo) - floor(head)
        minus = -floor(lo) - 1 + (1 << n) - floor(other)
        tlo, thi = tail_bounds(n, 0)
        vlo, vhi = tail_bounds(n, 1)
        assert tlo < hi - head and lo - head < thi
        assert vlo < (1 << n) - lo - other and (1 << n) - hi - other < vhi
        assert plus in (0, 1) and minus in (0, 1)
        assert plus + minus == int(r > 1 - delta)
        assert not plus or digit == 0
        assert not minus or digit == 1
        phases.append(r)
        opposite.append(s)
        wraps.append(plus + 2 * minus)
        bases.append(floor(2 * r + delta))
    for i in range(limit):
        c, next_c = wraps[i], wraps[i + 1]
        assert c == next_c or not (c and next_c)
        assert bases[i] == bits[i] + 2 * (c == 1) - (next_c == 1)
        opposite_carry = floor(2 * opposite[i] + F(1, (i + 2) * (i + 3)))
        assert opposite_carry == 1 - bits[i] + 2 * (c == 2) - (next_c == 2)
        assert bases[i] + opposite_carry == 1 + 2 * bool(c) - bool(next_c)
        assert phases[i + 1] == 2 * phases[i] + F(1, i + 2) - bases[i]
        phase_lo = frac(scaled_reference(word, 2, precision, i + 1)[0])
        dt = min(phase_lo, 1 - phase_lo)
        dr = min(phases[i], 1 - phases[i])
        assert abs(dt - dr) <= F(1, i + 2) + F(1, 1 << (precision - i - 1))

    episodes = []
    for left, right, occupied in runs([bool(c) for c in wraps], 1):
        if occupied:
            assert right - 1 < len(wraps), "need rational seam exit lookahead"
            sign = 1 if bases[right - 2] == 2 else 2
            assert bases[right - 2] in (1, 2)
            assert all(c == sign for c in wraps[left - 1:right - 1])
            episodes.append((left, right, sign))

    harmonic = F(0)
    for n, head in enumerate(heads[:limit], 1):
        harmonic += F(1, n)
        if n in (16, 32, *horizons):
            assert sum(heads[:n], F(0)) == 2 * head - harmonic
            assert frac(sum(phases[:n], F(0))) == frac(2 * head - harmonic)

    all_bits = [bit_at(word, precision, n) for n in range(1, precision)]
    for start, end, sign in runs(all_bits, 1):
        if start > limit:
            break
        assert end <= len(all_bits), "need actual run exit lookahead"
        count = min(end, limit + 1) - start
        flags = [wraps[n - 1] for n in range(start, start + count)]
        wrapped = flags.count(sign + 1)
        assert flags == [sign + 1] * wrapped + [0] * (count - wrapped)
        product = end + 2 if sign == 0 else (end + 2) * (end + 3)
        tax = ilog(product, 2)
        if end >= 64:
            assert min(count, max(0, end - start - tax)) <= wrapped
            assert wrapped <= min(count, max(0, end - start - tax + sign + 2))

    for n in horizons:
        r_sum = sum(phases[:n], F(0))
        c_plus = wraps[:n].count(1)
        c_minus = wraps[:n].count(2)
        entries = sum(wraps[i] != 1 and wraps[i + 1] == 1 for i in range(n))
        off_ones = sum(c == 0 and q == 1 for c, q in zip(wraps[:n], bases[:n]))
        assert sum(bits[:n]) == off_ones + c_minus + entries
        assert r_sum - c_plus == sum(bases[:n]) - sum((F(1, i + 1) for i in range(1, n + 1)), F(0)) - c_plus + phases[n] - phases[0]
        weights = [i % 7 - 3 for i in range(1, n + 1)]
        potential = weights[-1] * phases[n] - weights[0] * phases[0]
        potential += sum((weights[i - 1] - weights[i]) * phases[i] for i in range(1, n))
        lhs = sum(w * (r - (c == 1) - F(1, 2)) for w, r, c in zip(weights, phases, wraps))
        rhs = sum(w * (q - (c == 1) - F(1, i + 2) - F(1, 2)) for i, (w, q, c) in enumerate(zip(weights, bases, wraps)))
        assert lhs == potential + rhs
        lengths = [[min(end, n + 1) - start for start, end, kind in episodes if kind == sign and start <= n] for sign in (1, 2)]
        assert [sum(group) for group in lengths] == [c_plus, c_minus]
        histogram = [sorted(Counter(group).items()) for group in lengths]
        transitions = [bits[i] != bits[i + 1] for i in range(n)]
        mean_ticks = floor(F(10**6, n) * r_sum)
        corrected_ticks = floor(F(10**6, n) * (r_sum - c_plus))
        if n == 8192:
            assert (sum(bits[:n]), sum(transitions), mean_ticks, corrected_ticks) == (4033, 4207, 492309, 491333)
            assert histogram == [[(1, 3), (2, 1), (3, 1)], []]
        print(f"Finite native N={n}: ones={sum(bits[:n])}, transitions={sum(transitions)}, "
              f"wrap histograms +,-={histogram}, mean ticks raw/corrected={mean_ticks}/{corrected_ticks}, "
              f"transitions at odd/even shifts={sum(transitions[::2])}/{sum(transitions[1::2])}")

    # Real phases stay in their reference order, since the enclosures are disjoint.
    n = 256
    endpoints = sorted((frac(scaled_reference(word, 2, precision, j)[0]), j) for j in range(1, n + 1))
    upper = [value + F(1, 1 << (precision - j)) for value, j in endpoints]
    assert all(hi < following[0] for hi, following in zip(upper, endpoints[1:]))
    discrepancy_upper = max(F(i + 1, n) - value for i, (value, _) in enumerate(endpoints))
    discrepancy_upper -= min(F(i, n) - hi for i, hi in enumerate(upper))
    transitions = sum(bits[i] != bits[i + 1] for i in range(n))
    assert discrepancy_upper <= 1 - min(F(1, 4), F(max(0, transitions - 1), 2 * n))
    return heads, wraps


def odd_schedule(base, factors, coefficient, limit):
    m, denominator, numerator = 0, 1, 0
    head = F(0)
    for j in range(limit + 1):
        lag = max((ilog(max(1, j), p) + exponent - 1) // exponent for p, exponent in factors)
        target = max(0, j - lag)
        numerator *= base
        assert target - m in (0, 1)
        if target > m:
            m = target
            part = unit_part(m, factors)
            expanded = lcm(denominator, part)
            numerator *= expanded // denominator
            power = base ** (j - m)
            assert power % (m // part) == 0
            numerator += coefficient(m) * (power // (m // part)) * (expanded // part)
            denominator = expanded
            head += F(coefficient(m), m * base ** m)
        numerator %= denominator
        assert gcd(denominator, base) == 1
        assert F(numerator, denominator) == frac(base ** j * head)
        yield j, m, numerator, denominator, head


def binary_moment_bounds(j, m, order):
    moments = [1]
    for s in range(1, order + 1):
        moments.append(sum(comb(s, i) * moments[i] for i in range(s)))
    scale = 1 << (j - m)
    center = scale * sum((F((-1 if s % 2 else 1) * moments[s], (m + 1) ** (s + 1))
                          for s in range(order)), F(0))
    error = F(scale * moments[order], (m + 1) ** (order + 1))
    other = center - error if order % 2 else center + error
    return min(center, other), max(center, other)


def geometric_moments(ratio, order):
    moments = [F(1, 1 - ratio)]
    for i in range(1, order + 1):
        factor = F(ratio, 1 - ratio)
        moments.append(factor * sum(comb(i, h) * moments[h] for h in range(i)))
    return moments


def signed_moment_bounds(base, j, m, top, bottom, order):
    scale = F(base) ** (j - m - 1)
    center, radius = F(0), F(0)
    for sigma, sign in ((base - bottom, 1), (base - top, -1)):
        assert abs(sigma) == 1
        moments = geometric_moments(F(sigma, base), order)
        center += sign * scale * sigma ** (m + 1) * sum(
            (F((-1 if h % 2 else 1) * moments[h], (m + 1) ** (h + 1)) for h in range(order)), F(0)
        )
        radius += F(scale * geometric_moments(F(1, base), order)[-1], (m + 1) ** (order + 1))
    return center - radius, center + radius


def binary_odd_profile(word, precision, limit, horizons, native_heads):
    outcomes = Counter()
    for j, m, c, modulus, head in odd_schedule(2, ((2, 1),), lambda _: 1, limit):
        if j < 2:
            continue
        assert m == j - ilog(j, 2)
        phase = F(c, modulus)
        actual_lo, actual_hi = scaled_reference(word, 2, precision, j)
        assert frac(phase + native_heads[j - 1] - (1 << j) * head) == frac(native_heads[j - 1])
        digit = bit_at(word, precision, j)
        transition = digit != bit_at(word, precision, j + 1)
        for order in (1, 2, 3):
            lo, hi = binary_moment_bounds(j, m, order)
            assert lo + (1 << j) * head < actual_hi
            assert actual_lo < hi + (1 << j) * head
            assert hi - lo == F((1 << (j - m)) * (1, 3, 13)[order - 1], (m + 1) ** (order + 1))
            safe = arc_test(phase + lo, phase + hi, F(1, 4), F(3, 4))
            assert not safe or transition
            low_cell, high_cell = cell_range(phase + lo, phase + hi, 2)
            assert any(k % 2 == digit for k in range(low_cell, high_cell + 1))
            if transition and not safe:
                quarter = cell_range(phase + lo, phase + hi, 4)
                assert any(k % 4 in (1, 3) for k in range(quarter[0] + 1, quarter[1] + 1))
            if low_cell == high_cell:
                outcomes[order, "zero" if digit == 0 else "one"] += 1
            outcomes[order, "transition"] += safe
            if order == 1:
                width = hi - lo
                translated = floor(phase + hi - F(1, 4) - width)
                assert safe == (translated + F(1, 4) + width <= phase + hi < translated + F(3, 4))
        outcomes["actual"] += transition
        if j in horizons:
            profile = [tuple(outcomes[order, key] for key in ("zero", "one", "transition")) for order in (1, 2, 3)]
            assert outcomes["actual"] >= max(row[2] for row in profile)
            if j == 8192:
                assert outcomes["actual"] == 4206
                assert [row[2] for row in profile] == [4199, 4204, 4205]
                assert profile[-1][:2] == (4157, 4031)
            print(f"Finite odd shifts 2..{j}: actual transitions={outcomes['actual']}, "
                  f"certified (zero, one, transition) by orders 1,2,3={profile}")


def coefficients(base, top, bottom):
    return lambda r: (base - bottom) ** r - (base - top) ** r


def mixed_tail(base, top, bottom, m):
    """Unsigned radius around the m-term difference of logarithm series."""
    a, c = abs(base - bottom), abs(base - top)
    return F(a ** (m + 1), (m + 1) * base ** m * (base - a)) + F(c ** (m + 1), (m + 1) * base ** m * (base - c))


def alternative_profiles(limit=96):
    factors_by_base = {3: ((3, 1),), 5: ((5, 1),), 6: ((2, 1), (3, 1)), 10: ((2, 1), (5, 1))}
    ratios = {3: ((4, 2), (3, 1), (3, 2)), 5: ((6, 3), (6, 2), (6, 4)),
              6: ((6, 3), (6, 2), (6, 4)), 10: ((10, 5), (12, 4), (12, 8))}
    precision = limit + 24
    for base, factors in factors_by_base.items():
        for top, bottom in ratios[base]:
            reference = prefix(base, top, bottom, precision)
            coefficient = coefficients(base, top, bottom)
            extended = [F(0)]
            digits = [0] * base
            transitions = 0
            depth = 0
            for j, m, c, modulus, head in odd_schedule(base, factors, coefficient, limit):
                if j < 2:
                    continue
                if base == 3 and (top, bottom) == (4, 2):
                    assert coefficient(m) == (2 if m % 2 else 0)
                    tail_lo, tail_hi = signed_moment_bounds(base, j, m, top, bottom, 3)
                    ref_lo, ref_hi = scaled_reference(reference, base, precision, j)
                    assert base ** j * head + tail_lo <= ref_hi
                    assert ref_lo <= base ** j * head + tail_hi
                depth = max(m, depth)
                while True:
                    while len(extended) <= depth:
                        r = len(extended)
                        extended.append(extended[-1] + F(coefficient(r), r * base ** r))
                    error = base ** j * mixed_tail(base, top, bottom, depth)
                    center = F(c, modulus) + base ** j * (extended[depth] - head)
                    low_cell, high_cell = cell_range(center - error, center + error, base ** 2)
                    if low_cell == high_cell:
                        break
                    depth += 1
                    assert depth <= 8 * precision
                actual_word = reference // base ** (precision - j - 2) % base ** 2
                assert low_cell % base ** 2 == actual_word
                first, second = divmod(actual_word, base)
                digits[first] += 1
                transitions += first != second
            print(f"Finite radix {base}, log({F(top, bottom)}), shifts 2..{limit}: "
                  f"digits={digits}, transitions={transitions}, last correction depth={depth}")


def primes_through(end):
    primes = []
    for n in range(2, end + 1):
        if all(n % p for p in primes if p * p <= n):
            primes.append(n)
    return primes


def check_pole_formula():
    for base, factors, coefficient in (
        (2, ((2, 1),), lambda _: 1),
        (3, ((3, 1),), coefficients(3, 4, 2)),
        (6, ((2, 1), (3, 1)), coefficients(6, 6, 2)),
    ):
        primes = [p for p in primes_through(97) if base % p]
        for j, m, c, denominator, _ in odd_schedule(base, factors, coefficient, 192):
            phase = F(c, denominator)
            for p in primes:
                if p > m:
                    break
                exponent = ilog(m, p)
                power = p ** exponent
                output = sum(F(coefficient(k * power), k * base ** (k - 1)) for k in range(1, m // power + 1))
                reduced = residue(output, p)
                assert residue(power * phase, p) == pow(base, j - power, p) * reduced % p
                assert (power_index(phase.denominator, p) == exponent) == bool(reduced)
                if base == 2 and p == 5 and m in (5, 10, 15):
                    assert bool(reduced) == (m != 10)


def check_protected_primes(native_heads):
    primes = primes_through(256)
    for p in primes[1:]:
        for n in range(p, min(2 * p, 256)):
            direct = sum((frac(native_heads[i - 1]) for i in range(p, n + 1)), F(0))
            assert residue(p * direct, p) == (2 ** (n - p + 1) - 1) % p
        assert residue(p * frac(native_heads[p - 1]), p) == 1
        weighted = sum((i * frac(native_heads[i - 1]) for i in range(p - 2, p + 1)), F(0))
        assert residue(p * weighted, p) == 0
        assert residue(p * (weighted + frac(native_heads[p - 1])), p) == 1

    start, length = 128, 32
    states = list(odd_schedule(2, ((2, 1),), lambda _: 1, start + length))[start:]
    _, m, c, modulus, _ = states[0]
    s = m // 2
    q = lcm(*(unit_part(i, ((2, 1),)) for i in range(1, s + 1)))
    assert modulus % q == 0 and q >= F(1 << s, s * (s + 1))
    protected = [p for p in primes if 2 * p > states[-1][1] and p <= m]
    assert len(protected) == 9 and q > 1 << (length + 1)
    precision = start + length + 32
    reference = prefix(2, 2, 1, precision)
    lo, hi = scaled_reference(reference, 2, precision, start)
    for word in (0, 1, 1 << (length - 1), (1 << length) - 1, ((1 << length) - 1) // 3):
        midpoint = F(2 * word + 1, 1 << (length + 1))
        adjustment = F(floor(q * (midpoint - lo) + F(1, 2)), q)
        assert cell_range(lo + adjustment, hi + adjustment, 1 << length)[0] % (1 << length) == word
        assert cell_range(lo + adjustment, hi + adjustment, 1 << length)[0] == floor((hi + adjustment) * (1 << length))
        model = frac(F(c, modulus) + adjustment)
        for offset, (j, _, value, denominator, _) in enumerate(states):
            lifted = frac(F(value, denominator) + (1 << offset) * adjustment)
            assert lifted == model
            for p in protected:
                assert residue(p * lifted, p) == residue(p * F(value, denominator), p) != 0
                assert residue(p * lifted, p) == (2 ** (j - p)) % p
            if offset + 1 < len(states):
                _, new_m, _, _, _ = states[offset + 1]
                term = F(1 << (j + 1 - new_m), new_m) if new_m > states[offset][1] else F(0)
                model = frac(2 * model + term)
    print(f"Finite protected-prime barrier: {len(protected)} primes preserved for five {length}-bit words")


def translated_wraps(reference, precision, target, length):
    # The head shifts are opposite, so both forcing terms remain identical.
    shift = F(target - (reference >> (precision - length)), 1 << length)
    word = reference + floor(shift * (1 << precision))
    head, opposite = shift, -shift
    flags = [0]
    for n in range(1, length):
        head = 2 * head + F(1, n)
        opposite = 2 * opposite + F(1, n * (n + 1))
        lo, hi = scaled_reference(word, 2, precision, n)
        assert floor(lo) == floor(hi)
        plus = floor(lo) - floor(head)
        minus = (1 << n) - floor(lo) - 1 - floor(opposite)
        assert plus in (0, 1) and minus in (0, 1)
        assert plus + minus == (frac(head) > 1 - F(1, n + 1))
        flags.append(plus + 2 * minus)
    return flags


def check_synthetic_wraps(reference, precision, actual):
    for digit in (0, 1):
        target = (1 << 96) - 1 if digit == 0 else ((1 << 96) - 1) << 32
        flags = translated_wraps(reference, precision, target, 128)
        assert flags[1:17] == [digit + 1] * 16

    target, start = (1 << 16) - 1, 16
    long_runs = []
    while start < 1024:
        end = 2 * start
        long_runs.append((start, end))
        target = (target << (end - start + 1)) + 1
        start = end + 1
    target = (target << 16) + 255
    flags = translated_wraps(reference, precision, target, start + 16)
    for start, end in long_runs:
        if end >= 64:
            tax = ilog(end + 2, 2)
            assert tax - 2 <= flags[start:end].count(0) <= tax

    # Disjoint slabs with C=4 realize the charge on both words.
    for orbit in (flags, [0, *actual]):
        for m in (16, 64, 256):
            h = ilog(m + 1, 2) - 1
            assert orbit[m:4 * m].count(0) >= h

    assert arc_test(F(1, 4), F(1, 4), F(1, 4), F(3, 4))
    assert not arc_test(F(3, 4), F(3, 4), F(1, 4), F(3, 4))
    assert cell_range(F(31, 32), F(33, 32), 4) == (3, 4)


def audit_source():
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            assert type(node.value) in (int, bool, str, type(None))
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            assert not (isinstance(node.left, ast.UnaryOp) and isinstance(node.left.op, ast.USub))
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            assert isinstance(node.left, ast.Name) and node.left.id == "term"


def main():
    audit_source()
    horizons = (1024, 4096, 8192)
    limit = horizons[-1]
    precision = limit + 64
    word = prefix(2, 2, 1, precision)
    heads, flags = native_profile(word, precision, limit, horizons)
    binary_odd_profile(word, precision, limit, horizons, heads)
    alternative_profiles()
    check_pole_formula()
    check_protected_primes(heads)
    check_synthetic_wraps(word, precision, flags)
    print("Exact finite replay passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run the verifier with assertions enabled")
    main()
