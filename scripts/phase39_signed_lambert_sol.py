#!/usr/bin/env python3
"""Exact arithmetic for the Phase 39 weighted radix and signed-window bounds."""

import ast
from bisect import bisect_right
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import factorial, lcm
from pathlib import Path

import phase38_lambert_exploitation_sol as wave3


wave1 = wave3.wave1
SCALE = wave1.SCALE
down, up = wave3.down, wave3.up


def dyadic(exponent):
    if exponent < 0:
        return F(1, 1 << -exponent)
    return F(1 << exponent)


def upper_ticks(value):
    scaled = value * SCALE
    return -(-scaled.numerator // scaled.denominator)


def rounded_up(value):
    return F(upper_ticks(value), SCALE)


def block_floor(weights):
    """Cost divided by the sum of the position weights in a block."""
    total = maximum = 0
    for word in product((0, 1), repeat=len(weights)):
        zero = one = 0
        for bit, weight in zip(word, weights):
            if bit:
                zero, one = zero + weight, min(one, zero + weight)
            else:
                zero, one = min(zero, one + weight), one + weight
        cost = min(zero, one)
        total += cost
        maximum = max(maximum, cost)
    assert all(weights[(i + 1) % len(weights)] <= 2 * w for i, w in enumerate(weights))
    return F(total, (1 << len(weights)) * sum(weights)), F(maximum, sum(weights))


def check_radices():
    raw = F(sum(wave1.local_popcounts(wave1.naf_weight)), 3)
    mark_three = sum(wave3.small_mark_masses(negative)[1][0] for negative in (False, True))
    assert raw <= F(303977546, 10**9)
    assert mark_three > F(125655188, 10**9)
    for length, expected, cap in ((5, F(19, 64), F(298741913, 10**9)),
                                  (6, F(49, 160), F(299789039, 10**9)),
                                  (7, F(119, 384), F(300487124, 10**9))):
        weights = (1, 1) + (2,) * (length - 2)
        floor, maximum = block_floor(weights)
        assert floor == expected
        # For mark 3, choose between 1+2 and -1+4, and reverse for negative sources.
        saving = F(mark_three * sum(max(0, weights[(i + 1) % length] - weights[(i + 2) % length])
                                    for i in range(length)), 3 * sum(weights))
        budget = raw - saving
        assert budget <= cap
        if length >= 6:
            assert maximum == F(1, 2) and budget < floor
        distance = max(F(0), F(floor - budget, maximum))
        print(f"[encl] radix {1 << length}: floor {floor}, cost <= {up(budget, 9)}, "
              f"TV from uniform >= {down(distance, 9)}", flush=True)


def odd_mark_moments():
    """Upper unnormalized source moments of orders 1, 2, and 3."""
    primes = wave3.analytic.sieve_primes(10_000)
    results = []
    for order in (1, 2, 3):
        odd = F(1)
        for p in primes:
            cap = 40 if p <= 7 else 12
            factor = sum(F((p - 1) * wave3.analytic.odd_part(e + 1)**order, p**(e + 1))
                         for e in range(cap))
            ratio = F((cap + 2)**order, p * (cap + 1)**order)
            assert 0 < ratio < 1
            factor += F(F((cap + 1)**order, p**cap), 1 - ratio)
            if p == 2:
                two = factor
            else:
                odd = rounded_up(odd * factor)
        # At p>10^4, sum the e >= 2 terms by a geometric series with ratio < 1/2.
        assert F(4**order, (10_000 + 1) * 3**order) < F(1, 2)
        tail = F(2 * 3**order, 2 * (10_000 - 1))
        odd = rounded_up(F(odd, 1 - tail))
        results.append(rounded_up(odd * (F(1, 2) + F(two, 4))))
    assert results[0] < F(1222, 1000)
    return results


def model_overflow(moments, k, cap):
    """Third moment of compound-Poisson total load, then Jensen for the tail."""
    a, b, c = (F(x, k) for x in moments)
    return F(c + 3 * a * b + a**3, cap**3)


def squarefree_model(k, width, cap):
    """Outward bound on the model bit from one finite, rounded-down kernel."""
    plus, minus = F(1, 2 * k), F(1, 4 * k)
    intensity = plus + minus
    # An odd Taylor partial sum at the origin minorizes exp(-intensity).
    exp_lower = sum(F((-intensity)**j, factorial(j)) for j in range(26))
    assert 0 < exp_lower < 1
    loads = Counter()
    for a in range(13):
        for b in range(13 - a):
            loads[a - b] += exp_lower * F(plus**a * minus**b, factorial(a) * factorial(b))
    kernel = {x: int(probability * SCALE) for x, probability in loads.items()}
    assert sum(kernel.values()) <= SCALE
    states = {(-cap, cap): SCALE}
    for _ in range(width):
        nxt = Counter()
        for (low, high), probability in states.items():
            for load, weight in kernel.items():
                nxt[(low + load) // 2, (high + load) // 2] += probability * weight
        states = {carry: mass // SCALE for carry, mass in nxt.items()}
    classified = [0, 0]
    for (low, high), probability in states.items():
        if low == high:
            for load, weight in kernel.items():
                classified[(low + load) % 2] += probability * weight
    error = model_overflow((F(3, 4),) * 3, k, cap)
    return F(classified[1], SCALE**2) - error, 1 - F(classified[0], SCALE**2) + error


def check_windows():
    ordinary_moments = odd_mark_moments()
    tolerances = {("ordinary", 1): 9154495, ("ordinary", 2): 56758946,
                  ("squarefree", 1): 26423320, ("squarefree", 2): 76125399}
    for name, moments, bounds in (
        ("ordinary", ordinary_moments, ((F(474502, 10**6), F(481163, 10**6)),
                                        (F(430348, 10**6), F(438406, 10**6)))),
        ("squarefree", (F(3, 4),) * 3, tuple(squarefree_model(k, 96, 127) for k in (1, 2))),
    ):
        for k, width, (left, right) in zip((1, 2), (32, 64), bounds):
            cap = 127
            transient = (2 * cap - 1).bit_length()
            # An even Taylor partial sum majorizes the parity exponential.
            exp_upper = sum(F(F(-3, 2 * k)**j, factorial(j)) for j in range(21))
            persistence = F(1, 2) * (1 + exp_upper)
            uncertainty = persistence**(width - transient)
            actual = F(moments[0], k * cap)
            model = model_overflow(moments, k, cap)
            radius = actual + model + uncertainty
            tolerance = max(F(1, 2) - right, left - F(1, 2)) - radius
            assert left < right < F(1, 2)
            assert tolerance > F(tolerances[name, k], 10**9)
            print(f"[encl] {name} k={k}: model [{down(left, 9)}, {up(right, 9)}], "
                  f"window error at most TV + {up(radius, 9)}, "
                  f"TV tolerance {down(tolerance, 9)}", flush=True)


@lru_cache(maxsize=None)
def exact_pair_profiles(mark, first, low, small, penalty, cap):
    step = 0
    while mark * dyadic(step) > small:
        step -= 1
    assert mark * dyadic(step) <= small < mark * dyadic(step + 1)
    fixed_units = max(0, cap - first - step)
    costs = [F(max(0, w - first - step)) if w <= cap
             else fixed_units + wave1.far_kernel(penalty * mark, first + fixed_units - w)
             for w in (*range(len(low)), wave3.SIGNED_CUTOFF)]
    envelope = mark * dyadic(step) * wave1.far_kernel(F(1), first - cap + step)
    return wave3.layer_profile(costs, low), envelope


@lru_cache(maxsize=None)
def mixed_profiles(groups, low, firsts):
    options = []
    for small in (F(1, 8), F(1, 4), F(1, 2), F(5, 8), F(3, 4)):
        if small <= F(1, 2):
            penalty, pair_weight = 2, F(1, 1 - small)
        else:
            penalty = F(1, 1 - small)
            pair_weight = F(penalty, 2 * small)
        residual = tuple((p, wave1.far_profile(p, p * mark * penalty, low, first - 2, 0)[1:])
                         for (p, mark, exact), first in zip(groups, firsts) if not exact)
        for cap in range(6, 16):
            layers = list(residual)
            envelope = F(0)
            for (p, mark, exact), first in zip(groups, firsts):
                if exact:
                    profile, bound = exact_pair_profiles(mark, first, low, small, penalty, cap)
                    layers.append((p, profile))
                    envelope += p * bound
            fixed_layers = tuple((tuple(int(x * SCALE) for x in survival),
                                  tuple(upper_ticks(p * x) for x in prefix),
                                  tuple(upper_ticks(p * x) for x in suffix))
                                 for p, (survival, prefix, suffix) in layers)
            options.append((fixed_layers, upper_ticks(pair_weight * envelope**2), penalty))
    return options


def mixed_loss(options, pair, triple, k, far_bad):
    pair_ticks, triple_ticks = upper_ticks(pair), upper_ticks(triple)
    penalties = {penalty: upper_ticks(penalty * far_bad) for penalty in {opt[2] for opt in options}}
    best = None
    for layers, weight, penalty in options:
        numerator = weight * triple_ticks
        for survival, prefix, suffix in layers:
            i = bisect_right(survival, -pair_ticks)
            numerator += k * (prefix[i] * pair_ticks + suffix[i] * SCALE)
        cost = wave3.arithmetic.ceil_div(numerator, k * SCALE) + penalties[penalty]
        best = cost if best is None else min(best, cost)
    return F(best, SCALE)


def scaled_grids(grids, upper):
    return tuple(tuple(upper_ticks(c) if upper else -upper_ticks(-c) for c in grid) for grid in grids)


def integral_ticks(grids, left, right, upper):
    denominator = lcm(left.denominator, right.denominator)
    a = left.numerator * (denominator // left.denominator)
    b = right.numerator * (denominator // right.denominator)
    result = []
    for grid in grids:
        lo = hi = grid[-1]
        power = 1
        for c in reversed(grid[:-1]):
            power *= denominator
            lo = lo * a + c * power
            hi = hi * b + c * power
        result.append(wave3.arithmetic.ceil_div(hi - lo, power) if upper else (hi - lo) // power)
    return min(result) if upper else max(result)


@lru_cache(maxsize=None)
def anchor_mark_masses():
    targets = tuple(range(1, 32, 2))
    masses = {1: F(1)}
    for p in wave3.analytic.sieve_primes(193):
        if p == 2:
            continue
        local = Counter()
        for e in range(18):
            local[wave3.analytic.odd_part(e + 1)] += F(p - 1, p**(e + 1))
        masses = {m: sum(prob * local[m // n] for n, prob in masses.items() if m % n == 0)
                  for m in targets}
    # Conditional omission of all larger prime squares, followed by thinning.
    return tuple((mark.bit_length() - 1, F(-upper_ticks(-prob * F(383, 768)), SCALE))
                 for mark, prob in masses.items() if mark > 1)


@lru_cache(maxsize=None)
def marked_companion(k, opponent, raw, cdf, factors, log):
    best = wave3.companion(k, opponent, raw, cdf, factors, log)
    three, five = wave3.small_mark_masses(True)[1:]
    extra = three[0] + 2 * five[0]
    grids = [wave1.void_coefficients(wave1.roots_from_pairs(starts)[:degree], factors, True)
             for starts in ((1, 3, 5, 7, 9, 12, 15), (1, 3, 5, 8, 11, 14, 17))
             for degree in (4, len(factors))]
    for core in range(1, 5 * k + 1):
        x = F(core * opponent + extra, k)
        void = max(F(0), min(wave3.arithmetic.polynomial(grid, x) for grid in grids))
        for gap, (loss, _) in enumerate(wave3.band_losses(cdf, log)):
            width = core + gap
            if width >= 2:
                occupancy = 1 - void - F(loss * opponent + raw, k)
                best = max(best, F(occupancy, width - 1))
    return best


def check_signed_selector():
    u = wave3.SIGNED_CUTOFF
    gamma = F(1, 24)
    single, factors = wave3.cutoff_factors(u, gamma)
    low, high = wave3.signed_cdfs()
    log = wave3.analytic.rat_log_upper(F(u))
    lower, upper = wave3.signed_grids(factors)
    lower = scaled_grids(lower, False)
    upper = scaled_grids(upper, True)
    triples = scaled_grids(wave3.triple_grids(u, gamma, single), True)
    raw = wave1.local_popcounts(int.bit_count)
    bad = single + wave1.BAD
    for ordinary, k, certified in ((True, 16, F(500169014, 10**9)), (False, 14, F(491506362, 10**9))):
        case = wave3.arithmetic.packet_case(ordinary, True, 5, 4, *raw)
        groups = wave3.opponent_groups(case)
        s, o = case.density, case.opponent
        a, b = case.anchor_shift, case.opponent_shift
        shifts = ((0, 0, 0, 0), (0, 1, 2, 3), (0, 2, 3, 4), (0, 2, 3, 5)) if ordinary else ((0,),)
        net = F(0)
        companion = marked_companion if ordinary else wave3.companion
        credit = companion(k, o, case.raw_opponent, high, factors, log)
        for h in range(1, 11 * k + 1):
            best = F(0)
            for offset in shifts:
                extra = sum(group[0] * shift for group, shift in zip(groups, offset))
                for buffer in range(17):
                    excess = a + buffer - b + 1 + F(extra, o)
                    right = F((s + o) * h + o * excess, k)
                    left = right - F(s, k)
                    win = F(integral_ticks(lower, left, right, False), SCALE)
                    if win <= best:
                        continue
                    pair = min(F(s * factors[1], k), F(integral_ticks(upper, left, right, True), SCALE))
                    triple = F(integral_ticks(triples, left, right, True), SCALE)
                    assert 0 <= pair and 0 <= triple
                    for floor in (1, 2, 3):
                        bad_spacing = F(1 << (h - 1), (1 << h) - 1)
                        far_bad = dyadic(-floor) * bad_spacing * (case.majorant * single + wave1.BAD)
                        firsts = tuple(buffer + 2 + floor + shift for shift in offset)
                        loss = mixed_loss(mixed_profiles(groups, low, firsts), pair, triple, k, far_bad)
                        if not any(offset):
                            loss = min(loss, wave3.group_loss(groups, low, buffer, floor, h, pair) + far_bad)
                            if not ordinary:
                                loss = min(loss, wave3.squarefree_pair_loss(low, buffer, floor, pair,
                                                                           triple, o, k) + 3 * far_bad)
                        best = max(best, win - F(loss + bad + s * high[floor - 1], k))
            if best <= 0:
                break
            net -= rounded_up(-best)
        late = s * (log - a - 1 + sum(high[:a + 1]))
        if ordinary:
            # Counting the later surviving bit delays the first possible overshoot.
            for shift, mass in anchor_mark_masses():
                assert 0 < shift <= a - 1
                late -= mass * (shift - sum(high[a + 1:a + 1 + shift]))
        fixed = F(late + o * sum(high[:b + 1]) + case.raw_anchor + (a + 1) * bad, k)
        bound = net - fixed + credit
        assert bound >= certified
        print(f"[encl] {'ordinary' if ordinary else 'squarefree'} k={k}: "
              f"f0 >= {down(bound, 9)}, gap <= {up(max(F(0), F(1, 2) - bound), 9)}", flush=True)


def audit_zero_float():
    forbidden = {"float", "complex", "eval", "exec", "pow"}
    for node in ast.walk(ast.parse(Path(__file__).read_text(encoding="utf-8"))):
        assert not (isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)))
        if isinstance(node, ast.BinOp):
            assert not isinstance(node.op, ast.Div)
            if isinstance(node.op, ast.Pow):
                assert not (isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub))
        if isinstance(node, ast.Call):
            assert getattr(node.func, "id", getattr(node.func, "attr", "")) not in forbidden
    return 1 + wave3.audit_zero_float()


def main():
    files = audit_zero_float()
    check_radices()
    check_windows()
    check_signed_selector()
    print(f"PASS: {files} sources audited for zero floats, all exact comparisons passed")


if __name__ == "__main__":
    main()
