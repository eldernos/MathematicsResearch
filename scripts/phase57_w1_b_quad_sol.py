#!/usr/bin/env python3
"""Replay finite checks for Phase 57 Track B with integer and rational arithmetic."""

import ast
import sys
from fractions import Fraction
from math import isqrt
from pathlib import Path


CUT = 128
TAIL = 24
RADIX_WIDTHS = (2, 3, 4, 5, 7)


def check(condition, label, *context):
    if not condition:
        raise SystemExit(f"failed: {label} {context}")


def check_source():
    forbidden_names = {"float", "complex"}
    tree = ast.parse(Path(__file__).read_bytes())
    for node in ast.walk(tree):
        check(not isinstance(node, (ast.Assert, ast.Div)), "forbidden syntax", node)
        if isinstance(node, ast.Constant):
            check(type(node.value).__name__ not in forbidden_names, "inexact literal")
        if isinstance(node, ast.Name):
            check(node.id not in forbidden_names, "inexact name", node.id)
        if isinstance(node, ast.Attribute):
            check(node.attr not in forbidden_names, "inexact attribute", node.attr)


def constants():
    x, w = Fraction(1, 5), Fraction(1, 239)
    pi_lower = 16 * (x - x**3 * Fraction(1, 3)) - 4 * w
    pi_upper = 16 * (x - x**3 * Fraction(1, 3) + x**5 * Fraction(1, 5))
    pi_upper -= 4 * (w - w**3 * Fraction(1, 3))
    check(Fraction(157, 50) < pi_lower < pi_upper < Fraction(22, 7), "pi enclosure")
    c_lower, c_upper = Fraction(159, 100), Fraction(8, 5)
    check(Fraction(72, 25) < Fraction(25, 8) < pi_lower, "lower pi comparisons")
    check(1 < c_lower and c_lower**2 * pi_upper < 8, "lower Abel coefficient")
    check(c_upper**2 * pi_lower > 8 and c_upper < Fraction(5, 3), "upper Abel coefficient")
    check(40**2 * 3 < 70**2 and 70**4 < 30**5, "endpoint coefficient enclosure")
    check(2**3 < Fraction(8, 5)**5, "doubling coefficient enclosure")
    check(30 * 6 * Fraction(5, 3) * Fraction(8, 5) == 480, "K0 rational bound")
    check(4 * 16**2 > 9 * c_upper, "fiber threshold")
    check(c_upper + Fraction(9, 512) * c_upper**2 < Fraction(17, 10), "high mass reserve")
    check(Fraction(7, 5)**2 < 2 and Fraction(3, 5) * Fraction(5, 3) == 1,
          "maximum multiplicity reserve")
    check(1 + Fraction(7, 10)**2 < Fraction(3, 2), "high energy reserve")
    check(Fraction(19, 10) - Fraction(3, 2) == Fraction(2, 5), "intermediate energy")
    check(Fraction(2, 5) * Fraction(1, 16) == Fraction(1, 40), "endpoint factor")
    for width in RADIX_WIDTHS:
        check(width * Fraction(1, width)**10 == Fraction(1, width**9), "radix scaling", width)
    d = Fraction(1, 12)
    check(0 < d < c_lower and 7 * c_upper * d + 3 * d**2 < 1, "base-four reserve")
    return c_lower, c_upper


def floor_root(leading, trace, constant, scale, larger):
    """Floor of scale times the chosen root of A X^2 - s X + p."""
    discriminant = trace**2 - 4 * leading * constant
    check(discriminant > 0 and isqrt(discriminant)**2 != discriminant,
          "positive nonsquare discriminant", leading, trace, constant)
    scaled_disc = discriminant * scale**2
    radical = isqrt(scaled_disc)
    numerator = trace * scale + radical if larger else trace * scale - radical - 1
    result = numerator // (2 * leading)
    low = 2 * leading * result - trace * scale
    high = low + 2 * leading
    if larger:
        check((low < 0 or low**2 < scaled_disc) and high > 0 and high**2 > scaled_disc,
              "larger-root floor enclosure", leading, trace, constant, scale)
    else:
        check(low < 0 and low**2 > scaled_disc and (high >= 0 or high**2 < scaled_disc),
              "smaller-root floor enclosure", leading, trace, constant, scale)
    return result


def prefixes(leading, trace, constant, larger, length, base=2):
    return [floor_root(leading, trace, constant, base**n, larger) for n in range(length + 1)]


def digits(floors, base):
    result = [0] + [current - base * previous for previous, current in zip(floors, floors[1:])]
    check(all(0 <= value < base for value in result), "greedy digit range", base)
    return result


def cumulative(values):
    result = [0]
    for value in values[1:]:
        result.append(result[-1] + value)
    return result


def columns(bits):
    return [sum(bits[i] * bits[n - i] for i in range(1, n)) for n in range(len(bits))]


def carries(bits, pairs, leading, linear, rhs):
    result = [rhs]
    for bit, pair in zip(bits[1:], pairs[1:]):
        result.append(2 * result[-1] - leading * pair - linear * bit)
    return result


def root_data(case, larger, length):
    leading, trace, constant = case
    floors = prefixes(*case, larger, length)
    integer_part = floors[0]
    linear = 2 * leading * integer_part - trace
    rhs = -(leading * integer_part**2 - trace * integer_part + constant)
    bits = digits(floors, 2)
    pairs = columns(bits)
    tail = carries(bits, pairs, leading, linear, rhs)
    return floors, linear, rhs, bits, pairs, tail


def check_tail(bits, pairs, tail, linear, leading):
    count = cumulative(bits)
    for n in range(CUT + 1):
        weighted = sum(Fraction(leading * pairs[n + h] + linear * bits[n + h], 2**h)
                       for h in range(1, TAIL + 1))
        error = Fraction(leading * (count[n] + TAIL + 2) + abs(linear), 2**TAIL)
        check(abs(Fraction(tail[n]) - weighted) <= error, "weighted tail enclosure", n)
        check(tail[n] <= leading * (count[n] + 2) + max(linear, 0), "tail upper bound", n)
        check(tail[n] >= min(linear, 0), "tail lower bound", n)
        if n:
            diagonal = bits[n // 2] if n % 2 == 0 else 0
            check(pairs[n] % 2 == diagonal, "ordered-pair parity", n)
            check(tail[n] % 2 == (leading * pairs[n] + linear * bits[n]) % 2,
                  "carry parity", n)
            if tail[n] % 2:
                check(bits[n] or diagonal, "carry parity exception", n)


def sqrt_bounds(n):
    scale = 2**24
    floor_scaled = isqrt(n * scale**2)
    return Fraction(floor_scaled, scale), Fraction(floor_scaled + 1, scale)


def check_intervals(bits, pairs, tail, linear, c_lower, c_upper):
    count = cumulative(bits)
    mass = cumulative(pairs)
    holes = cumulative([max(2 - pair, 0) for pair in pairs])
    defect = cumulative([abs(pair - 2) for pair in pairs])
    zeros = cumulative([int(value == 0) for value in tail])
    carry_excess = cumulative([value - 2 for value in tail])
    d_upper = Fraction(0)
    negative_count = 0
    odd_one_count = int(tail[0] == 1)
    length = abs(linear)
    h = max(1, (length - 1).bit_length())
    interval_checks = 0
    for u in range(CUT + 1):
        s = count[u]
        odd_one_count += int(u > 0 and tail[u] == 1)
        negative_count += int(tail[u] < 0)
        check(odd_one_count <= 1 + 2 * s, "carry-one exception count", u)
        if linear > 0:
            check(1 <= tail[u], "positive carry", u)
            error = (8 + 2 * linear) * s + 2 * linear + 5
            zero_factor = 0
        else:
            if tail[u] < 0:
                check(any(bits[u + 1:u + h + 1]), "negative carry has near next bit", u, h)
            check(negative_count <= h * (s + 1), "negative carry charge", u, h)
            error = (length + 4) * (5 * s + 2 + 2 * h * (s + 1))
            error += 2 * (length + s + 2)
            zero_factor = 4
        for l in range(u + 1):
            excess = mass[u] - mass[l] - 2 * (u - l)
            carry_sum = carry_excess[u] - carry_excess[l]
            check(excess == carry_sum + 2 * (tail[l] - tail[u]) - linear * (s - count[l]),
                  "exact carry endpoints", l, u)
            local_loss = error + zero_factor * (zeros[u] - zeros[l])
            check(excess >= holes[u] - holes[l] - local_loss, "interval deficit charge", l, u)
            check(defect[u] - defect[l] <= 3 * excess + 2 * local_loss,
                  "interval absolute defect", l, u)
            interval_checks += 1
        sqrt_lower, sqrt_upper = sqrt_bounds(u)
        d_upper = max(d_upper, s - c_lower * sqrt_lower)
        overlap = 2 * c_upper * sqrt_upper * d_upper + d_upper**2
        check(mass[u] <= 2 * u + overlap, "Abel pair volume", u)
        check(defect[u] <= 3 * overlap + 2 * (error + zero_factor * zeros[u]),
              "Abel absolute defect", u)
    return interval_checks


def mixed_fibers(bits, m):
    return [sum(bits[i] * bits[2 * m + h - i] for i in range(h, m + 1))
            for h in range(1, m + 1)]


def check_cuts(floors, linear, rhs, bits, pairs, tail):
    cut_checks = 0
    for m in range(1, CUT // 2 + 1):
        p = floors[m] - 2**m * floors[0]
        two_m_prefix = floors[2 * m] - 2**(2 * m) * floors[0]
        norm = p**2 + linear * 2**m * p - rhs * 2**(2 * m)
        old_columns = [sum(bits[i] * bits[j - i] for i in range(max(1, j - m), min(m, j - 1) + 1))
                       for j in range(2 * m + 1)]
        for n in range(m + 1, 2 * m + 1):
            q = floors[n] - 2**(n - m) * floors[m]
            low = sum(2**(2 * m - j) * old_columns[j] for j in range(n + 1, 2 * m + 1))
            increase = sum(2**(n - j) * sum(bits[i] * bits[j - i] for i in range(1, j - m))
                           for j in range(m + 1, n + 1))
            check(2**(2 * m - n) * (tail[n] + linear * q + 2 * increase) == -norm + low,
                  "two-cut norm", m, n)
            cut_checks += 1
        fibers = mixed_fibers(bits, m)
        weight = sum(Fraction(value, 2**h) for h, value in enumerate(fibers, 1))
        # Reduce (2^m*y-p)^2 + (B+2*p/2^m)*(2^(2*m)*y-q) by y^2=C-B*y.
        q = two_m_prefix
        multiplier = linear + Fraction(2 * p, 2**m)
        coefficient = -linear * 2**(2 * m) - 2 * p * 2**m + multiplier * 2**(2 * m)
        constant = rhs * 2**(2 * m) + p**2 - multiplier * q
        check(coefficient == 0 and tail[2 * m] == 2 * weight + constant, "mixed-tail norm", m)
        if m < CUT // 2 and bits[m + 1] == bits[2 * m + 1] == bits[2 * m + 2] == 0:
            if pairs[2 * m + 1] == pairs[2 * m + 2] == 2:
                next_fibers = mixed_fibers(bits, m + 1)
                check(fibers[:2] == [1, 1], "leading mixed columns", m)
                check(next_fibers == fibers[2:] + [0, 0, 0], "mixed fiber transport", m)
                check(tail[2 * m + 2] == 4 * tail[2 * m] - 6, "carry transport", m)
    return cut_checks


def check_base_four(bits, pairs, quartets):
    complete, odd, even = [], [], []
    count = cumulative(bits)
    defect = cumulative([abs(pair - 2) for pair in pairs])
    for n, digit in enumerate(quartets[1:], 1):
        if digit == 3:
            complete.append(n)
        elif digit == 2:
            odd.append(2 * n - 1)
        elif digit == 1:
            even.append(2 * n)
        p, u = len(complete), len(odd) + len(even)
        check(count[2 * n] == u + 2 * p, "base-four popcount", n)
        complete_odd = [2 * j - 1 for j in complete]
        complete_even = [2 * j for j in complete]
        diagonal = {4 * j - 1 for j in complete}
        touched = {a + b for a in odd for b in complete_even + even}
        touched.update(a + b for a in even for b in complete_odd)
        check(len(touched) <= u * p + len(odd) * len(even), "singleton sum-column budget", n)
        for j in range(1, 2 * n, 2):
            full = 2 * sum(j - a in complete_even for a in complete_odd)
            if j not in diagonal:
                check(full % 4 == 0, "complete-block parity", n, j)
            if j not in touched:
                check(pairs[j] == full, "singleton-free odd column", n, j)
        check(defect[2 * n] >= 2 * (n - p - u * p - len(odd) * len(even)),
              "base-four integral alignment bound", n)
        check(2 * defect[2 * n] >= 2 * (2 * n - 2 * p - u * count[2 * n]) + u**2,
              "base-four relaxed alignment bound", n)


def check_radices(case, complement_case, large_bits, small_bits, pairs):
    check(all(a + b == 1 for a, b in zip(large_bits[1:], small_bits[1:])), "binary complement")
    ones = cumulative(large_bits)
    for width in RADIX_WIDTHS:
        radix = 2**width
        blocks = CUT // width
        larger = digits(prefixes(*case, True, blocks, radix), radix)
        smaller = digits(prefixes(*complement_case, False, blocks, radix), radix)
        active = 0
        for idx in range(1, blocks + 1):
            start, end = (idx - 1) * width, width * idx
            word = sum(large_bits[start + j] * 2**(width - j) for j in range(1, width + 1))
            check(word == larger[idx] and word + smaller[idx] == radix - 1, "block complement", width, idx)
            active += int(word != 0)
            for bit_cut in range(start + 1, end + 1):
                check(0 <= end - bit_cut < width and ones[bit_cut] <= ones[end] <= width * active,
                      "aligned padding", width, bit_cut)
                check((end + bit_cut)**2 >= 4 * end * bit_cut,
                      "square-root padding rationalization", width, bit_cut)
        if width == 2:
            check_base_four(large_bits, pairs, larger)


def check_packing(bits, pairs):
    checks = 0
    defect = cumulative([abs(value - 2) for value in pairs])
    count = cumulative(bits)
    for n in (16, 32, 64, CUT):
        occupied = {i for i in range(1, n + 1) if bits[i]}
        overlap = max(sum(i + h in occupied for i in occupied) for h in range(1, n))
        check(overlap * (overlap - 1) <= 3 * defect[2 * n], "fixed-shift collision bound", n)
        check(overlap**2 <= 9 * defect[2 * n], "square-root collision bound", n)
        fibers = [{i for i in occupied if j - i in occupied} for j in range(1, n + 1)]
        for j, fiber in enumerate(fibers, 1):
            check(len(fiber) == pairs[j], "reflection fiber size", n, j)
            check(len(fiber) <= 1 + 2 * (count[j - 1] - count[j // 2]), "fiber maximum", n, j)
            for previous in fibers[:j - 1]:
                check(len(fiber & previous) <= overlap, "fiber intersection bound", n, j)
        for threshold in range(1, max(len(fiber) for fiber in fibers) + 2):
            high = [fiber for fiber in fibers if len(fiber) >= threshold]
            size = len(high)
            check(sum(map(len, high)) <= len(occupied) + size * (size - 1) * overlap // 2,
                  "Bonferroni mass bound", n, threshold)
            if occupied and 4 * threshold**2 > 9 * len(occupied) * overlap:
                check(size * threshold < 3 * len(occupied), "packing center bound", n, threshold)
        checks += 1
    return checks


def monic_cases():
    radicals = [(1, 0, -m) for m in (2, 3, 5, 8, 12, 18, 32, 99, 101)]
    shifted = [(1, 2 * a - b, a**2 - b * a - c)
               for a, b, c in ((-1234567, 99991, 45678), (8, 97, 41), (0, 10**18, 5 * 10**17))]
    return radicals + [(1, 1, -1), (1, -11, 29), (1, -17, -71)] + shifted


def check_monic(c_lower, c_upper):
    intervals = cut_pairs = packings = 0
    cases = monic_cases()
    for case in cases:
        large = root_data(case, True, 2 * CUT)
        small = root_data(case, False, 2 * CUT)
        floors, linear, rhs, bits, pairs, _ = large
        small_floors, small_linear, small_rhs, small_bits, _, _ = small
        check(0 < linear and 0 < rhs < linear + 1 and small_linear == -linear - 2,
              "normalized coefficients", case)
        check(small_rhs == rhs - linear - 1, "signed constant", case)
        for n, (a, b) in enumerate(zip(floors, small_floors)):
            check(a + b == 2**n * case[1] - 1, "trace floor identity", case, n)
        check_radices(case, case, bits, small_bits, pairs)
        for floors, linear, rhs, bits, pairs, tail in (large, small):
            check_tail(bits, pairs, tail, linear, 1)
            intervals += check_intervals(bits, pairs, tail, linear, c_lower, c_upper)
            cut_pairs += check_cuts(floors, linear, rhs, bits, pairs, tail)
            packings += check_packing(bits, pairs)
    return len(cases), intervals, cut_pairs, packings


def check_leading_coefficients(c_lower, c_upper):
    cases = ((2, 1, -2), (4, -5, -1), (8, 9, -1), (32, -1, -3))
    for case in cases:
        leading, trace, constant = case
        r = leading.bit_length() - 1
        reflected = (leading, -trace, constant)
        for original, complement in ((case, reflected), (reflected, case)):
            _, _, _, larger_bits, larger_pairs, _ = root_data(original, True, CUT)
            _, _, _, smaller_bits, _, _ = root_data(complement, False, CUT)
            check_radices(original, complement, larger_bits, smaller_bits, larger_pairs)
        for larger in (False, True):
            _, _, _, bits, pairs, _ = root_data(case, larger, CUT)
            _, linear, rhs, shifted, shifted_pairs, shifted_tail = root_data(
                (1, trace, leading * constant), larger, CUT)
            check(bits[r + 1:] == shifted[1:CUT - r + 1], "dyadic leading coefficient shift", case)
            count = cumulative(bits)
            shifted_count = cumulative(shifted)
            defect = cumulative([abs(value - 2) for value in pairs])
            shifted_defect = cumulative([abs(value - 2) for value in shifted_pairs])
            for m in range(2 * r, CUT + 1):
                check(count[m] == count[r] + shifted_count[m - r], "dyadic count shift", case, m)
                check(defect[m] <= 4 * r + 2 * r * count[m] + shifted_defect[m - 2 * r],
                      "dyadic defect shift", case, m)
                lo, hi = sqrt_bounds(m)
                shifted_lo, _ = sqrt_bounds(m - r)
                _, r_hi = sqrt_bounds(r)
                check(lo**2 <= m <= hi**2 and hi - shifted_lo <= r_hi + Fraction(2, 2**24),
                      "dyadic square root shift", case, m)
            if larger:
                check(linear > 0 and rhs > 0 and all(value > 0 for value in shifted_tail),
                      "dyadic monic tail", case)
                check_intervals(shifted, shifted_pairs, shifted_tail, linear, c_lower, c_upper)
    _, linear, _, bits, pairs, tail = root_data((3, 0, -1), True, 3)
    check(linear == 0 and bits[1:] == [1, 0, 0] and tail == [1, 2, 1, 2], "odd leading control")
    check(bits[3] == pairs[3] == 0 and tail[3] < 2 * 3, "odd leading ordinary carry")
    return len(cases)


def check_signed_controls(c_lower):
    exponents = (2, 3, 4, 8, 16, 32, 63)
    for m in exponents:
        linear = 2**m
        case = (1, linear, 1)
        _, translated, rhs, bits, pairs, tail = root_data(case, False, 2 * m - 1)
        check((linear - 1)**2 < linear**2 - 4 < linear**2, "signed control discriminant", m)
        check(Fraction(4, linear**3) <= Fraction(1, linear**2), "signed control gap", m)
        check(translated == -linear and rhs == -1 and sum(bits) == bits[m] == 1,
              "signed control sparse prefix", m)
        check(all(s <= c_lower * sqrt_bounds(n)[0] for n, s in enumerate(cumulative(bits))),
              "signed control envelope", m)
        check(tail[m:] == [0] * m and not any(pairs[m + 1:]), "signed zero-run control", m)
        length = m - 1
        mass = sum(pairs[m + 1:])
        defect = sum(abs(pair - 2) for pair in pairs[m + 1:])
        check(defect - 3 * (mass - 2 * length) == 8 * length, "sharp signed charge", m)
        _, complement_linear, complement_rhs, big_bits, _, _ = root_data(case, True, 2 * m - 1)
        check(complement_linear == complement_rhs == linear - 2, "signed control complement", m)
        check(all(a + b == 1 for a, b in zip(bits[1:], big_bits[1:])), "signed control trace", m)
    return len(exponents)


def check_shared_holes():
    run_counts = []
    for t in (8, 16, 32, 64):
        a, b, v, hole = 8 * t, 8 * t + t // 4, t // 2, 20 * t + 1
        extra = {2 * m + 1 - v for m in range(a + 1, b, 2)}
        support = {v, 5 * t, hole + 1} | set(range(11 * t + 1, 15 * t + 1)) | extra
        bits = [int(i in support) for i in range(3 * b + 1)]
        pairs = columns(bits)
        runs = 0
        for m in range(a, b + 1):
            fibers = mixed_fibers(bits, m)
            g_m = min(i - m for i in support if i > m)
            g_2m = min(i - 2 * m for i in support if i > 2 * m)
            first = next(h for h, value in enumerate(fibers, 1) if value == 0)
            check(2 * m + first == hole and pairs[hole] == 0, "shared full hole", t, m)
            check(first == g_2m - 1 <= 2 * g_m, "shared hole in tightened window", t, m)
            check(all(2 * fibers[n - 2 * m - 1] == pairs[n] for n in range(2 * m + 1, hole)),
                  "mixed columns before shared hole", t, m)
            if m < b:
                check(bits[m + 1] == bits[2 * m + 1] == bits[2 * m + 2] == 0,
                      "control bit conditions", t, m)
                expected = 4 if (m - a) % 2 else 2
                check((pairs[2 * m + 1], pairs[2 * m + 2]) == (expected, 2),
                      "control leading pair columns", t, m)
                if expected == 2:
                    runs += 1
        check(runs == t // 8, "shared-hole run count", t)
        run_counts.append(runs)
    return run_counts


def main():
    check_source()
    sys.stdout.reconfigure(newline="\n")
    c_lower, c_upper = constants()
    monic, intervals, cut_pairs, packings = check_monic(c_lower, c_upper)
    dyadic = check_leading_coefficients(c_lower, c_upper)
    signed = check_signed_controls(c_lower)
    runs = check_shared_holes()
    print("exact AST and rational coefficient checks passed")
    print(f"monic quadratics: {monic}; oriented interval checks: {intervals}; two-cut norms: {cut_pairs}")
    print(f"finite packing cuts: {packings}")
    print(f"dyadic leading controls: {dyadic}; odd leading controls: 1; signed zero-run controls: {signed}")
    print("grouping widths:", *RADIX_WIDTHS)
    print("regular runs with one shared hole:", *runs)


if __name__ == "__main__":
    main()
