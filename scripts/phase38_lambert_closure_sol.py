#!/usr/bin/env python3
"""Exact certificates and separately labelled finite measurements for Tracks G/H."""

import ast
from bisect import bisect_right
from collections import Counter
from functools import lru_cache
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path

import phase36_eplus_asymmetry as phase36
import phase36_lambert_ordinary_sol as ordinary_helpers
import phase36_w2_lambert_discrepancy as ordinary_discrepancy
import phase37_ordinary_squarefree_sol as ordinary37
import phase37_signed_descent_sol as previous


SCALE = 10**24
U = previous.INV_BETA
BAD = previous.BAD_SLACK
K_LIMIT = 30
DEC_DOWN = phase36.frac_to_dec_down
DEC_UP = phase36.frac_to_dec_up
CEIL = previous.ceil_div


def mark_bounds(grid, last):
    """Enclose CDF values by monotone left and right integral sums."""
    lower = [[0] for _ in range(last + 1)]
    upper = [[0] for _ in range(last + 1)]
    for n in range(U * grid + 1):
        lo = hi = [SCALE] * (last + 1)
        if n > grid:
            split = n - grid
            lo = [
                (s[n] - s[split + 1] + (lower[r - 1][split + 1] - SCALE if r else 0))
                // (n - 1)
                for r, s in enumerate(lower)
            ]
            hi = [
                CEIL(s[n] - s[split] + (upper[r - 1][split] if r else 0), n)
                for r, s in enumerate(upper)
            ]
        for r, (a, b) in enumerate(zip(lo, hi)):
            assert 0 <= a <= b <= SCALE
            lower[r].append(lower[r][-1] + a)
            upper[r].append(upper[r][-1] + b)
    return tuple(F(a, SCALE) for a in lo), tuple(F(b, SCALE) for b in hi)


def local_popcounts(metric, split=6, exponent_cap=18, mark_cap=675):
    """Small-prime grouping with a weighted bound for the omitted states."""
    primes = [p for p in phase36.sieve_primes(10_000) if p > 2]
    distribution = {1: SCALE}
    right_product = F(1)
    grouped_product = F(1)
    for index, p in enumerate(primes):
        cap = exponent_cap if p < 30 else (8 if p <= 200 else 5)
        denominator = p**cap
        local = Counter()
        for e in range(cap):
            local[phase36.odd_part(e + 1)] += (p - 1) * p**(cap - e - 1)
        # (1-1/p) sum_{e >= cap} (e+1)/p^e.
        tail = F((cap + 1) * (p - 1) + 1, denominator * (p - 1))
        factor = sum(F(metric(m) * amount, denominator) for m, amount in local.items()) + tail
        if index < split:
            updated = Counter()
            for mark, mass in distribution.items():
                for m, amount in local.items():
                    if mark * m <= mark_cap:
                        updated[mark * m] += mass * amount
            distribution = {m: mass // denominator for m, mass in updated.items()}
            value = grouped_product * factor * SCALE
            grouped_product = F(CEIL(value.numerator, value.denominator), SCALE)
        else:
            value = right_product * factor * SCALE
            right_product = F(CEIL(value.numerator, value.denominator), SCALE)
    right_product /= 1 - F(1, 2 * (10_000 - 1))

    # Count the exact savings of surviving paths against their multiplicative
    # majorant. A second convolution tracks the metric-weighted path masses.
    weighted = {1: SCALE}
    for p in primes[:split]:
        denominator = p**exponent_cap
        local = Counter()
        for e in range(exponent_cap):
            m = phase36.odd_part(e + 1)
            local[m] += metric(m) * (p - 1) * p**(exponent_cap - e - 1)
        updated = Counter()
        for mark, mass in weighted.items():
            for m, amount in local.items():
                if mark * m <= mark_cap:
                    updated[mark * m] += mass * amount
        weighted = {m: mass // denominator for m, mass in updated.items()}

    # Lower weighted masses minus a certified upper bound on the exact mass
    # of the same retained paths. Each rounded multiplication loses < 1 tick
    # per state and contraction in l1 bounds the propagated losses.
    mass_loss = split * mark_cap

    def mean(multiplier):
        naive = metric(multiplier) * grouped_product
        savings = sum(weighted[m] * metric(multiplier) - mass * metric(m * multiplier)
                      for m, mass in distribution.items())
        savings -= mass_loss * (mark_cap * multiplier).bit_length()
        return (naive - max(F(0), F(savings, SCALE))) * right_product

    positive = mean(1) / 2
    negative = sum(mean(phase36.odd_part(a - 1)) / 2**(a + 1) for a in range(2, 41))
    negative += right_product * grouped_product * F(42, 2**41)
    return positive, negative


def naf_weight(value):
    weight = 0
    while value:
        if value & 1:
            value -= 2 - value % 4
            weight += 1
        value //= 2
    return weight


@lru_cache(maxsize=None)
def far_kernel(mark, shift):
    """Sum capped charges for a right half-line of nominal distances."""
    if shift >= 0:
        value = mark / 2**shift
    else:
        value = mark * 2**(-shift)
    full = 0
    while value >= 1:
        full += 1
        value /= 2
    return full + 2 * value


@lru_cache(maxsize=None)
def far_profile(o, magnitude, lower, buffer, anchor_floor):
    mean_mark = magnitude / o
    first = buffer + 2 + anchor_floor
    costs = [far_kernel(mean_mark, first - w) for w in range(U + 1)]
    # Summation by parts uses only lower CDF bounds for this increasing cost.
    survival = [1 - lower[min(w, len(lower) - 1)] for w in range(U)]
    good = costs[0] + sum((b - a) * tail for a, b, tail in zip(costs, costs[1:], survival))
    if mean_mark == 1:
        increments = [b - a for a, b in zip(costs, costs[1:])]
    else:
        # The increment of min(1,x) when x doubles is at most min(1/2,x).
        increments = [cost / 2 for cost in costs[1:]]
    prefix = [costs[0]]
    suffix = [F(0)] * (U + 1)
    for delta in increments:
        prefix.append(prefix[-1] + delta)
    for i in reversed(range(U)):
        suffix[i] = suffix[i + 1] + increments[i] * survival[i]
    assert survival == sorted(survival, reverse=True)
    return good, tuple(-tail for tail in survival), prefix, suffix


@lru_cache(maxsize=None)
def companion(k, opponent, raw, cdf, factors, log_upper):
    displacement = min(log_upper - b - 1 + 2 * sum(cdf[:b + 1]) for b in range(2, 10))
    best = F(0)
    for width in range(2, 6 * k + 1):
        x = opponent * width / k
        term, occupancy = F(1), F(0)
        for j, factor in enumerate(factors, 1):
            term *= x / j
            occupancy += (-1)**(j - 1) * term * factor
            if j % 2 == 0:
                best = max(best, (occupancy - (opponent * displacement + raw) / k) / (width - 1))
    return best


def packet_bound(k, case, integral, cdfs, single, factors, log_upper, guarded):
    a, b = case.anchor_shift, case.opponent_shift
    s, o = case.density, case.opponent
    upper = cdfs[1]
    bad = single + BAD
    late = s * (log_upper - a - 1 + sum(upper[:a + 1]))
    early = o * sum(upper[:b + 1])
    profiles = {buffer: tuple(far_profile(o, case.opponent_magnitude, cdfs[0], buffer, floor)
                              for floor in (1, 2))
                for buffer in range(max(0, b - a - 1), 21)}
    base_pair = s * factors[1] / k
    fixed_per_h = tuple(bad + (case.majorant * single + BAD) / 2**floor + s * upper[floor - 1]
                        for floor in (1, 2))
    wins, tails, last_h = F(0), F(0), 0
    for h in range(1, 8 * k + 1):
        options = []
        for buffer, choices in profiles.items():
            t = (previous.SLOPE * h + o * (a + buffer - b + 1)) / k
            if t <= previous.T_MAX:
                left = t - s / k
                capped = previous.polynomial(guarded, t) - previous.polynomial(guarded, left)
                assert capped >= 0
                pair = min(base_pair, capped)
                costs = []
                for fixed, (single_good, survival, prefix, suffix) in zip(fixed_per_h, choices):
                    index = bisect_right(survival, -pair)
                    costs.append(fixed + o * min(single_good, pair * prefix[index] + suffix[index]))
                cost = min(costs)
                win = previous.polynomial(integral, t) - previous.polynomial(integral, left)
                options.append((win - cost / k, win, cost / k))
        gain, win, tail = max(options, default=(F(0), F(0), F(0)))
        if gain <= 0:
            break
        wins += win
        tails += tail
        last_h = h
    fixed = (late + early + case.raw_anchor + (a + 1) * bad) / k
    credit = companion(k, o, case.raw_opponent, upper, factors, log_upper)
    return wins - tails - fixed + credit, (wins, tails, late / k, early / k, credit, last_h)


def void_coefficients(roots, factors, upper, tags=0):
    """Nonnegative-at-integers majorant for void, or the Phase 37 minorant."""
    assert roots == tuple(sorted(set(roots)))
    pairs = roots if upper else roots[1:]
    assert roots[0] > 0 and len(pairs) % 2 == 0
    assert all(b == a + 1 for a, b in zip(pairs[::2], pairs[1::2]))
    if not upper:
        assert roots[0] == 1
    values = [F(1)] * (len(roots) + 1)
    for n in range(1, len(values)):
        for root in roots:
            values[n] *= 1 - F(n, root)
    coeffs, factorial = [], 1
    for j in range(len(values)):
        if j:
            factorial *= j
        coefficient = sum((-1)**(j - i) * comb(j, i) * values[i] for i in range(j + 1)) / factorial
        assert coefficient * (-1)**j >= 0
        order = j + tags
        value = coefficient * factors[order - 1] if order else coefficient
        rounded = value * SCALE
        ticks = CEIL(rounded.numerator, rounded.denominator) if upper else previous.floor(rounded)
        coeffs.append(F(ticks, SCALE))
    return tuple(coeffs)


def occupancy_bound(k, width, left, right, upper, log_upper, void):
    core = width - (right - left)
    assert 0 <= left <= right < len(upper) and core >= 1
    loss = (sum(upper[:left]) + log_upper - right + sum(upper[:right])) / k
    return 1 - previous.polynomial(void, F(core, k)) - loss


def roots_from_pairs(starts):
    return tuple(root for start in starts for root in (start, start + 1))


def check_radices():
    raw_pos, raw_neg = local_popcounts(naf_weight)
    budget = (raw_pos + raw_neg) / 3
    lengths = range(8, 16)
    assert all(previous.naf_floor_dp(length) > budget for length in lengths)
    assert previous.naf_floor_dp(7) < budget
    assert (raw_pos + raw_neg) / 2 > F(1, 3) and F(3, 8) > F(1, 3)
    print(f"[encl] E_+(8): NAF density <= {DEC_UP(budget, 9)}; nonnormal in every base 2^l, l>=8")
    print("[exact] block floors for l=7..15:", ", ".join(str(previous.naf_floor_dp(l)) for l in range(7, 16)))
    assert previous.naf_floor_dp(2) == F(1, 4) and previous.naf_floor_dp(3) == F(1, 4)
    print("[exact] E_+*(8): density 1/4 equals the block floors for l=2 and l=3")


def check_ordinary_occupancy(cdf, log_upper, factors):
    width, left, right = 13, 2, 9
    roots = roots_from_pairs((1, 3, 5, 7, 9, 12, 15))
    void = void_coefficients(roots, factors, True)
    occupancy = occupancy_bound(2, width, left, right, cdf, log_upper, void)
    capped_runs = (occupancy - ordinary37.C_UPPER / 2) / (width - 1)
    discrepancy = 1 - ordinary37.phase_gap(ordinary37.radial_floors(capped_runs, width))
    assert occupancy > F(929, 1000) and discrepancy < F(9, 10)
    print(f"[encl] E(4): O_{width} >= {DEC_DOWN(occupancy, 9)}, normalized capped-run mass >= "
          f"{DEC_DOWN(capped_runs, 9)}, D+ <= {DEC_UP(discrepancy, 9)}")


def window_value(raw):
    value = 0
    for load in raw:
        value = (value << 1) + load
    return value


def window_digits(raw, terminal):
    return (window_value(raw) + terminal) % 2**len(raw)


def possible_bit(raw, following, terminal_cap):
    """Exact min/max of the output bit over bounded signed terminal carries."""
    value = window_value(following)
    low, high = ((value + t) // 2**len(following) for t in (-terminal_cap, terminal_cap))
    if low == high:
        bit = (raw + low) % 2
        return bit, bit
    return 0, 1


def check_local_windows():
    checks = 0
    for width in range(1, 5):
        for raw in product(range(-2, 3), repeat=width):
            value = window_value(raw)
            for cap in range(4):
                outcomes = set()
                for terminal in range(-cap, cap + 1):
                    carry, digits = terminal, 0
                    for index, load in enumerate(reversed(raw)):
                        carry, digit = divmod(carry + load, 2)
                        digits += digit << index
                    assert (carry, digits) == divmod(value + terminal, 2**width)
                    outcomes.add((raw[0] + carry) % 2)
                    checks += 1
                assert possible_bit(raw[0], raw, cap) == (min(outcomes), max(outcomes))
    assert window_digits((1, 1), 0) == window_digits((0, 2), 1) == 3
    assert window_digits((0, 2, 1), 0) == window_digits((0, 2, 0), 1) == 5
    print(f"[exact] {checks} signed window, output range and non-pile word checks")


def critical_prefix(n):
    width, right = 64, n + 64
    last_source = right + right.bit_length() + 2
    assert last_source + 1 - (last_source + 1).bit_length() > right
    omega = [0] * (last_source + 1)
    for p in phase36.sieve_primes(last_source):
        for m in range(p, last_source + 1, p):
            omega[m] += 1
    raw = [0] * (right + 1)
    for m in range(1, last_source + 1):
        q = m - omega[m]
        if q <= right:
            raw[q] += 1
    finite = window_value(raw[n + 1:])
    c_n = finite >> width
    assert (finite + right + 2) >> width == c_n
    carry = [0] * n + [c_n]
    digits = [0] * n
    for j in range(n, 0, -1):
        carry[j - 1], digits[j - 1] = divmod(raw[j] + carry[j], 2)
    print(f"[finite] E*(2), N={n}: raw column histogram {sorted(Counter(raw[1:n+1]).items())}")
    pairs = Counter((min(a, 2), min(b, 2)) for a, b in zip(raw[1:n + 1], raw[2:n + 2]))
    print(f"[finite] E*(2), N={n}: two raw loads clipped at 2, {sorted(pairs.items())}")
    for horizon in (1, 2, 4, 8, 16):
        counts = Counter(window_value(raw[j + 1:j + horizon + 1]) >> horizon for j in range(n))
        mean = F(sum(c * count for c, count in counts.items()), n)
        print(f"[finite] horizon={horizon}: mean carry={mean}, histogram={sorted(counts.items())}")
    word_counts = Counter(zip(digits, digits[1:], digits[2:]))
    print(f"[finite] mean full carry={F(sum(carry[:n]), n)}, ones={F(sum(digits), n)}, "
          f"11={sum(a == b == 1 for a, b in zip(digits, digits[1:]))}, 101={word_counts[1, 0, 1]}")


def check_gauge():
    checks = 0
    for denominator in range(2, 12):
        for p, m, common in product(range(denominator), repeat=3):
            a, b = p + common, m + common
            j_p, j_m = a // denominator, b // denominator
            assert int(a % denominator < b % denominator) == int(p < m) + j_p - j_m
            checks += 1
    for n in range(1, 401):
        for squarefree in (False, True):
            def coefficient(m):
                if squarefree:
                    return 2**phase36.omega(m)
                return len(phase36.divisors(m))

            value = coefficient(n)
            opposite = 2 * coefficient(n // 2) if n % 2 == 0 else 0
            common = min(value, opposite)
            assert common == (value if n % 2 == 0 else 0)
            if squarefree:
                assert opposite - common == (coefficient(n // 2) if n % 4 == 0 else 0)
            else:
                assert opposite - common == (coefficient(n // 4) if n % 4 == 0 else 0)
            checks += 1
    print(f"[exact] {checks} common-gauge, coefficient and comparison-borrow checks")


def audit_zero_float():
    paths = (Path(__file__), *(Path(module.__file__) for module in
             (previous, phase36, ordinary37, ordinary_discrepancy, ordinary_helpers)))
    for path in paths:
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            assert not (isinstance(node, ast.Constant) and isinstance(node.value, (float, complex))), path
            assert not (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                        and node.func.id in {"float", "complex"}), path
    return len(paths)


def check_signed(cdfs, log_upper, coefficients, single, factors):
    integral = previous.primitive(coefficients)
    previous.prove_monotone(coefficients)
    guarded_roots = roots_from_pairs((1, 4, 7, 10, 13, 16))
    guarded = previous.primitive(void_coefficients(guarded_roots, factors, True, tags=2))
    old_marks = previous.mark_enclosures(U, previous.GRID, 7)
    _, old_pos, old_neg = previous.certify_s2_constants()
    odd_mean, _, _, majorant = phase36.certify_euler_constants()
    negative_factor = sum(F(phase36.odd_part(a - 1), 2**(a + 1)) for a in range(2, 41))
    assert odd_mean / 2 < F(702, 1000) and majorant < F(7, 2)
    assert odd_mean * (negative_factor + F(42, 2**41)) < F(52, 100)
    raw_pos, raw_neg = local_popcounts(int.bit_count)
    assert raw_pos < old_pos and raw_neg < old_neg
    print(f"[encl] inherited E[2**W] <= {DEC_UP(old_marks[1])}; product trim <= {DEC_UP(single, 10)}")
    print(f"[encl] ordinary signed raw budgets: + <= {DEC_UP(raw_pos, 9)}, - <= {DEC_UP(raw_neg, 9)}")

    for family, ordinary, start, uniform_buffer in (("E_+", True, 18, 14), ("E_+*", False, 16, 13)):
        positive = previous.packet_case(ordinary, True, 5, 4, raw_pos, raw_neg)
        negative = previous.packet_case(ordinary, False, 4, 3, raw_pos, raw_neg)
        old_case = previous.packet_case(ordinary, True, 5, 4, old_pos, old_neg)
        computed = {}
        for k in range(13, K_LIMIT):
            bound, detail = packet_bound(k, positive, integral, cdfs, single, factors, log_upper, guarded)
            computed[k] = bound
            if k <= 20:
                old = previous.adaptive_cut_bound(k, old_case, integral, old_marks, single, factors, log_upper)
                old_short, old_bad, _ = previous.fixed_budgets(old_case, old_marks, single, log_upper, 14)
                old_credit = previous.companion_floor(k, old_case, old_marks[0], factors, log_upper)
                old_deduction = (old_short + (old_case.anchor_shift + 1) * old_bad) / k
                old_selection = old + old_deduction - old_credit
                wins, tails, late, early, credit, horizon = detail
                print(f"[encl] {family}, k={k}: old f0 >= {DEC_DOWN(old)}, new >= {DEC_DOWN(bound)}; "
                      f"hits >= {DEC_DOWN(wins)}, per-step losses <= {DEC_UP(tails)}, "
                      f"overshoot <= {DEC_UP(late)}, left spill <= {DEC_UP(early)}, "
                      f"companion >= {DEC_DOWN(credit)}, H={horizon}")
                print(f"[encl]   old net selection >= {DEC_DOWN(old_selection)}, "
                      f"old fixed deductions <= {DEC_UP(old_deduction)}, old companion >= {DEC_DOWN(old_credit)}")

        band = min(computed[k] for k in range(start, K_LIMIT))
        uniform = previous.all_larger_bound(K_LIMIT, old_case, integral, old_marks, single, log_upper, uniform_buffer)
        assert band > F(1, 2) and uniform > F(1, 2)
        print(f"[encl] {family}: binary simple nonnormality for every k >= {start}; "
              f"f0 >= {DEC_DOWN(band)} for k={start}..{K_LIMIT-1}, >= {DEC_DOWN(uniform)} for k >= {K_LIMIT}")

        for k in (1, 2, 3, start, 20, 30, 50, 78, 100, 200, 500):
            lower, _ = packet_bound(k, negative, integral, cdfs, single, factors, log_upper, guarded)
            if k in computed:
                upper = 1 - computed[k]
            else:
                positive_bound, _ = packet_bound(k, positive, integral, cdfs, single, factors, log_upper, guarded)
                upper = 1 - positive_bound
            lower, upper = max(F(0), lower), min(F(1), upper)
            assert lower <= upper
            print(f"[encl] {family}, k={k}: f1 cluster envelope [{DEC_DOWN(lower)}, {DEC_UP(upper)}]")


def main():
    files = audit_zero_float()
    check_local_windows()
    check_gauge()
    check_radices()
    cdfs = mark_bounds(384, 24)
    log_upper = phase36.rat_log_upper(F(U))
    coefficients, single, factors = previous.adjusted_polynomial()
    assert cdfs[0] == tuple(sorted(cdfs[0])) and cdfs[1] == tuple(sorted(cdfs[1]))
    print("[encl] two-sided omitted-prime CDF bands for r=0..9:",
          ", ".join(f"[{DEC_DOWN(l, 9)}, {DEC_UP(h, 9)}]" for l, h in zip(cdfs[0][:10], cdfs[1][:10])))
    check_ordinary_occupancy(cdfs[1], log_upper, factors)
    critical_prefix(32_768)
    check_signed(cdfs, log_upper, coefficients, single, factors)
    print(f"PASS: {files} source files AST-audited for zero float literals or constructors; all exact checks passed")


if __name__ == "__main__":
    main()
