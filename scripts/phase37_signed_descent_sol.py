#!/usr/bin/env python3
"""Exact zero-float enclosures for the Phase 37 signed Lambert threshold descent.

Builds on Sol's signed-floor carry conservation identity, stick-breaking
omitted-prime law, and continuous tie-priority integration, adding:
  - exact integer-column window accounting (offset = opponent * (a + buffer - b + 1)),
  - explicit (1 + EPS) finite-P slack on Selberg upper factors and (H + a + 1) bad window,
  - zero-independence deterministic W(m) >= 1 anchor floor (cost s * H * F_0(1/beta) / k),
  - adaptive per-horizon opponent buffer Delta_h preserving exact (m, h) -> j injectivity,
  - submultiplicative binary-popcount Euler product C_{s2,odd} for ordinary streams,
  - higher-order even Bonferroni occupancy inside companion_floor,
  - degree-13 adjusted nonpositivity polynomial on [0, 6] at 1/beta = 200.

Run with python3 -B. No orbit prefix measurements enter any certificate.
"""

import ast
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
from time import perf_counter_ns

import phase36_eplus_asymmetry as phase36
from phase36_eplus_asymmetry import (
    certify_euler_constants,
    frac_to_dec_down,
    frac_to_dec_up,
    odd_part,
    poly_from_roots_falling,
    rat_band_bonferroni_upper,
    rat_chernoff_tail_upper,
    rat_log_upper,
    sieve_primes,
)


INV_BETA = 200
GAMMA = F(1, 26)
SLOPE = F(3, 4)
EPS = F(1, 10**7)
BAD_SLACK = F(1, 10**10)
TAU_BAD = F(1, 64)
T_MAX = F(6)
SCALE = 10**18
GRID = 128
ROOTS = (2, 3, 5, 6, 8, 9, 11, 12, 14, 15, 17, 18)
UPPER_U = (F(3), F(5, 2), F(2), F(8, 5), F(7, 5), F(6, 5), F(11, 10))
BANDS = (
    (F(3), 20),
    (F(5, 2), 26),
    (F(23, 10), 30),
    (F(21, 10), 34),
    (F(2), 38),
    (F(19, 10), 44),
)


def audit_arithmetic(path):
    for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
        assert not (isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)))
        assert not (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id in {"float", "complex"}
        )
        if isinstance(node, ast.ImportFrom) and node.module == "math":
            assert {alias.name for alias in node.names} <= {"comb"}
        if isinstance(node, ast.Import):
            assert all(alias.name != "math" for alias in node.names)


def floor(value):
    return value.numerator // value.denominator


def ceil_div(numerator, denominator):
    return -(-numerator // denominator)


def popcount(n):
    assert n >= 0
    return bin(n).count("1")


def certify_s2_constants():
    """Certified rational upper bounds on the multiplicative popcount majorant.

    Because binary popcount satisfies s_2(a * b) <= s_2(a) * s_2(b), for odd r,
    s_2(odd(tau(r))) <= prod_{p^e || r} s_2(odd(e + 1)) =: g(r).
    At p > 10000: g(1) = 1, g(p) = 1, g(p^2) = 2, g(p^3) = 1, g(p^e) <= e + 1,
    so the Euler factor is (1 - 1/p) * (1 + 1/p + 2/p^2 + 1/p^3 + ...)
    = 1 + 1/p^2 - 1/p^3 + (1 - 1/p) * sum_{e >= 4} (g(p^e) - 1)/p^e < 1 + 1/p^2.
    """
    p_cut = 10000
    primes = sieve_primes(p_cut)
    tail_p2 = F(1, 2 * (p_cut - 1))
    prod_s2 = F(1)
    for p in primes:
        if p == 2:
            continue
        e_max = 20 if p <= 29 else (8 if p <= 200 else 5)
        acc = F(0)
        pe = 1
        for e in range(e_max + 1):
            acc += F(popcount(odd_part(e + 1)), pe)
            pe *= p
        tail_e = F((e_max + 2) * p - (e_max + 1), (p**e_max) * ((p - 1) ** 2))
        lp_ub = F(p - 1, p) * (acc + tail_e)
        num_up = ceil_div(lp_ub.numerator * 10**12, lp_ub.denominator)
        prod_s2 *= F(num_up, 10**12)
        pnum = ceil_div(prod_s2.numerator * 10**10, prod_s2.denominator)
        prod_s2 = F(pnum, 10**10)
    c_s2_odd_ub = prod_s2 / (1 - tail_p2)
    neg_s2_factor = sum(F(popcount(odd_part(a - 1)), 2 ** (a + 1)) for a in range(2, 41))
    # Tail for a >= 41: s_2(odd(a-1)) <= a-1 < a, sum_{a>=41} a / 2^{a+1} = 42 / 2^{41}
    neg_s2_ub = c_s2_odd_ub * (neg_s2_factor + F(42, 2**41))
    pos_s2_ub = c_s2_odd_ub / 2
    assert c_s2_odd_ub < F(1178, 1000)
    assert pos_s2_ub < F(589, 1000)
    assert neg_s2_ub < F(351, 1000)
    return c_s2_odd_ub, pos_s2_ub, neg_s2_ub


def mark_enclosures(inv_beta, grid, last_cdf):
    """Outward-rounded upper Riemann recurrences for the stick-breaking law."""
    cdf_sums = [[0] for _ in range(last_cdf + 1)]
    exp_sums = [0]
    for n in range(inv_beta * grid + 1):
        if n <= grid:
            cdf = [SCALE] * (last_cdf + 1)
            exp_moment = SCALE
        else:
            split = n - grid
            previous = [0] + [sums[split] for sums in cdf_sums[:-1]]
            cdf = [
                ceil_div(sums[n] - sums[split] + smaller, n)
                for sums, smaller in zip(cdf_sums, previous)
            ]
            # E(u) is increasing; right-endpoint Riemann moves E(t_n) to the LHS.
            exp_moment = ceil_div(exp_sums[n] + exp_sums[split + 1] - 2 * SCALE, n - 1)
        assert cdf == sorted(cdf) and 0 <= cdf[0] <= cdf[-1] <= SCALE
        assert SCALE <= exp_moment <= inv_beta * SCALE
        for sums, value in zip(cdf_sums, cdf):
            sums.append(sums[-1] + value)
        exp_sums.append(exp_sums[-1] + exp_moment)
    return tuple(F(value, SCALE) for value in cdf), F(exp_moment, SCALE)


def adjusted_polynomial():
    roots = poly_from_roots_falling(ROOTS)
    assert all(b == a + 1 for a, b in zip(ROOTS[::2], ROOTS[1::2]))
    single = rat_chernoff_tail_upper(GAMMA * INV_BETA, 1, F(33, 10))
    factors = [1 - 4 * single - 2 * EPS]
    for order in range(2, len(roots) + 1):
        if order % 2 == 0:
            y = (1 - order * GAMMA) / 2 - F(1, 10000)
            assert y > 0 and order * GAMMA + 2 * y < 1
            tail = rat_chernoff_tail_upper(y * INV_BETA, order, UPPER_U[order // 2 - 1])
            assert tail < F(1, 2)
            factors.append((1 + EPS) / (1 - tail))
        else:
            band_error, exponent = rat_band_bonferroni_upper(order, *BANDS[order // 2 - 1], EPS)
            assert order * GAMMA + (exponent + 1) / INV_BETA < 1
            factors.append(1 - band_error - order * single - (order + 2) * EPS)
    coefficient_scale = 10**18
    coefficients = tuple(
        F(floor(coefficient_scale * a * b), coefficient_scale)
        for a, b in zip(roots, factors)
    )
    assert all(0 < multiplier < 2 for multiplier in factors)
    assert all(c <= a * b for c, a, b in zip(coefficients, roots, factors))
    return coefficients, single, tuple(factors)


def polynomial(coefficients, x):
    value = F(0)
    for coefficient in reversed(coefficients):
        value = value * x + coefficient
    return value


def primitive(coefficients):
    return (F(0),) + tuple(c / j for j, c in enumerate(coefficients, start=1))


def prove_monotone(coefficients, segments=48):
    derivative = tuple(-j * c for j, c in enumerate(coefficients) if j)
    degree = len(derivative) - 1
    width = T_MAX / segments
    for segment in range(segments):
        left = segment * width
        powers = [
            width**j
            * sum(c * comb(i, j) * left ** (i - j) for i, c in enumerate(derivative) if i >= j)
            for j in range(degree + 1)
        ]
        for i in range(degree + 1):
            bernstein = sum(powers[j] * F(comb(i, j), comb(degree, j)) for j in range(i + 1))
            assert bernstein >= 0
    assert polynomial(coefficients, T_MAX) > 0
    return segments * (degree + 1) + 1


@dataclass(frozen=True)
class PacketCase:
    density: F
    opponent: F
    raw_anchor: F
    raw_opponent: F
    opponent_magnitude: F
    majorant: F
    anchor_shift: int
    opponent_shift: int


def packet_case(ordinary, positive, anchor_shift, opponent_shift, pos_s2_ub, neg_s2_ub):
    densities = (F(1, 2), F(1, 4))
    magnitudes = (F(702, 1000), F(52, 100)) if ordinary else densities
    raws = (pos_s2_ub, neg_s2_ub) if ordinary else densities
    sign = int(not positive)
    return PacketCase(
        density=densities[sign],
        opponent=densities[1 - sign],
        raw_anchor=raws[sign],
        raw_opponent=raws[1 - sign],
        opponent_magnitude=magnitudes[1 - sign],
        majorant=F(7, 2) if ordinary else F(1),
        anchor_shift=anchor_shift,
        opponent_shift=opponent_shift,
    )


def far_cost(case, exp_moment, single, buffer):
    """Markov far-tail failure cost per horizon step under the W(m) >= 1 anchor floor."""
    return (
        case.opponent_magnitude * exp_moment / (2 ** (buffer + 2) * (1 - TAU_BAD))
        + (case.majorant * single + BAD_SLACK) / (2 * TAU_BAD)
    )


def fixed_budgets(case, marks, single, log_ub, buffer):
    cdf, exp_moment = marks
    a = case.anchor_shift
    b = case.opponent_shift
    assert a >= 0 and b >= 0 and a + buffer + 1 >= b
    late = log_ub - a - 1 + sum(cdf[: a + 1])
    early = sum(cdf[: b + 1])
    short = case.density * late + case.opponent * early
    bad = single + BAD_SLACK
    w0_drop = case.density * cdf[0]
    far = far_cost(case, exp_moment, single, buffer)
    return short + case.raw_anchor, bad, far + w0_drop


def companion_floor(k, case, cdf, factors, log_ub):
    """Lower digit-one density of the nonnegative opponent stream via even Bonferroni."""
    o = case.opponent
    displacement = min(log_ub - (b + 1) + 2 * sum(cdf[: b + 1]) for b in range(2, len(cdf)))
    best = F(0)
    step = max(1, k // 4)
    for width in range(max(2, k // 2), 6 * k + 1, step):
        x = F(width, k) * o
        for r in (1, 2, 3, 4):
            occ = F(0)
            fact = 1
            xpow = F(1)
            for j in range(1, 2 * r + 1):
                fact *= j
                xpow *= x
                term = xpow / fact * factors[j - 1]
                occ += term if j % 2 == 1 else -term
            val = (occ - (o * displacement + case.raw_opponent) / k) / (width - 1)
            if val > best:
                best = val
    return best


def adaptive_cut_bound(k, case, integral, marks, single, factors, log_ub, buf_range=range(6, 22)):
    """Exact adaptive-buffer lower bound for f_0 (positive) or f_1 (negative)."""
    cdf, exp_moment = marks
    s = case.density
    o = case.opponent
    a = case.anchor_shift
    b = case.opponent_shift
    late = log_ub - a - 1 + sum(cdf[: a + 1])
    early = sum(cdf[: b + 1])
    short_raw = s * late + o * early + case.raw_anchor
    bad = single + BAD_SLACK
    w0_drop = s * cdf[0]
    per_step = {buf: far_cost(case, exp_moment, single, buf) + bad + w0_drop for buf in buf_range}
    total_net = F(0)
    h = 1
    while True:
        best_h = F(0)
        any_valid = False
        for buf in buf_range:
            if a + buf + 1 < b:
                continue
            offset = o * (a + buf - b + 1)
            t = (SLOPE * h + offset) / k
            if t > T_MAX:
                continue
            any_valid = True
            gain = (polynomial(integral, t) - polynomial(integral, t - s / k)) - per_step[buf] / k
            if gain > best_h:
                best_h = gain
        if not any_valid or best_h == 0:
            break
        total_net += best_h
        h += 1
    cf = companion_floor(k, case, cdf, factors, log_ub)
    return total_net - (short_raw + (a + 1) * bad) / k + cf


def all_larger_bound(k, case, integral, marks, single, log_ub, buffer):
    """Uniform closed-form lower bound for every integer stretch >= k."""
    a = case.anchor_shift
    b = case.opponent_shift
    offset = case.opponent * (a + buffer - b + 1)
    first = (SLOPE + offset) / k
    assert first < T_MAX
    short_raw, bad, far_plus_w0 = fixed_budgets(case, marks, single, log_ub, buffer)
    wins = case.density / SLOPE * (polynomial(integral, T_MAX) - polynomial(integral, first))
    return wins - (short_raw + (a + 1) * bad) / k - T_MAX / SLOPE * (far_plus_w0 + bad)


def check_signed_floor_carries():
    checks = 0
    for raw in product(range(3), repeat=8):
        pos, neg = raw[:4], raw[4:]
        p = m = F(0)
        for plus, minus in reversed(tuple(zip(pos, neg))):
            carry = floor(p - m)
            left = (p - m + plus - minus) / 2
            digit = plus - minus + carry - 2 * floor(left)
            assert digit == floor(2 * (left - floor(left))) and digit in (0, 1)
            assert -floor(m) - int(p < m) <= carry <= floor(p) - int(p < m)
            p, m = (p + plus) / 2, (m + minus) / 2
            checks += 1
    return checks


def naf_floor_dp(length):
    """Exact canonical-NAF block floor kappa(length) via carry-difference DP."""
    state = {0: (1, 0)}
    for _ in range(length):
        next_state = {}
        for diff, (count, sum_w0) in state.items():
            for bit in (0, 1):
                w = (0, diff)
                nw = [
                    min(w[left] + abs(bit + right - 2 * left) for left in (0, 1) if abs(bit + right - 2 * left) <= 1)
                    for right in (0, 1)
                ]
                add0, ndiff = nw[0], nw[1] - nw[0]
                oc, os = next_state.get(ndiff, (0, 0))
                next_state[ndiff] = (oc + count, os + sum_w0 + count * add0)
        state = next_state
    total = sum(sum_w0 + count * min(0, diff) for diff, (count, sum_w0) in state.items())
    return F(total, length * (1 << length))


def check_radix_floors():
    checks = 0
    for length, expected in (
        (2, F(1, 4)),
        (3, F(1, 4)),
        (4, F(9, 32)),
        (5, F(23, 80)),
        (12, F(2579, 8192)),
    ):
        costs = []
        for block in product(range(2), repeat=length):
            weight = (0, 0)
            for bit in block:
                weight = tuple(
                    min(
                        weight[left] + abs(bit + right - 2 * left)
                        for left in (0, 1)
                        if abs(bit + right - 2 * left) <= 1
                    )
                    for right in (0, 1)
                )
            costs.append(min(weight))
        avg = F(sum(costs), length * 2**length)
        assert avg == expected and naf_floor_dp(length) == expected
        checks += len(costs) + 1
    return checks


def main():
    started = perf_counter_ns()
    for path in (Path(__file__), Path(phase36.__file__)):
        audit_arithmetic(path)
    exact = check_signed_floor_carries() + check_radix_floors()

    odd_mean, _, _, majorant = certify_euler_constants()
    assert odd_mean / 2 < F(702, 1000) and majorant < F(7, 2)
    negative_factor = sum(F(odd_part(a - 1), 2 ** (a + 1)) for a in range(2, 41))
    assert odd_mean * (negative_factor + F(42, 2**41)) < F(52, 100)
    c_s2_odd_ub, pos_s2_ub, neg_s2_ub = certify_s2_constants()
    # Canonical-NAF radix-2^l simple nonnormality comparisons (zero sieve + superadditivity):
    #   E_+(2^k) and E_+^*(2^k) for k >= 4: raw signed density < 1/4 <= kappa(l) for all l >= 2
    #   E_+^*(8) (k = 3): raw signed density = 1/4 < kappa(l) for all l >= 4 (via l = 4, 5, 6, 7)
    #   E_+(8)   (k = 3): raw signed density <= (pos_s2_ub + neg_s2_ub)/3 < kappa(l) for all l >= 12 (via l = 12..23)
    ord_signed_budget = pos_s2_ub + neg_s2_ub
    assert ord_signed_budget / 4 < F(1, 4)
    assert F(3, 16) < F(1, 4)
    assert all(F(1, 4) < naf_floor_dp(length) for length in range(4, 8))
    assert all(ord_signed_budget / 3 < naf_floor_dp(length) for length in range(12, 24))

    coefficients, single, factors = adjusted_polynomial()
    integral = primitive(coefficients)
    checks = prove_monotone(coefficients)
    marks = mark_enclosures(INV_BETA, GRID, 7)
    cdf, exp_moment = marks
    log_ub = rat_log_upper(F(INV_BETA))

    print(f"[encl] C_{{s2,odd}} <= {frac_to_dec_up(c_s2_odd_ub)}, "
          f"raw_+ <= {frac_to_dec_up(pos_s2_ub)}, raw_- <= {frac_to_dec_up(neg_s2_ub)}")
    print(f"[encl] omitted-prime CDF bounds (u={INV_BETA}): "
          f"{', '.join(frac_to_dec_up(v, 6) for v in cdf[:7])}")
    print(f"[encl] F_0({INV_BETA}) <= {frac_to_dec_up(cdf[0], 18)}, "
          f"E[2**W] <= {frac_to_dec_up(exp_moment)}, trim <= {frac_to_dec_up(single, 10)}")

    # Unconditional threshold descent: E_+(2^k) for k >= 20, E_+^*(2^k) for k >= 19
    for ordinary, start, uniform_buf in ((True, 20, 14), (False, 19, 13)):
        case = packet_case(ordinary, True, 5, 4, pos_s2_ub, neg_s2_ub)
        crossover = 30
        vals = [
            (adaptive_cut_bound(k, case, integral, marks, single, factors, log_ub), k)
            for k in range(start, crossover)
        ]
        min_val, min_k = min(vals)
        uniform = all_larger_bound(crossover, case, integral, marks, single, log_ub, uniform_buf)
        assert min(min_val, uniform) > F(1, 2), (
            ordinary, start, min_k, frac_to_dec_down(min_val), frac_to_dec_down(uniform)
        )
        checks += crossover - start + 1
        print(
            f"[encl] ordinary={ordinary}, every k >= {start}: f0 >= "
            f"{frac_to_dec_down(min_val)} on [{start}, {crossover - 1}] (min at k={min_k}), "
            f">= {frac_to_dec_down(uniform)} on k >= {crossover}"
        )

    # Fixed-k two-sided brackets for f_1
    for ordinary, k, pos_ab, neg_ab in (
        (True, 20, (5, 4), (4, 3)),
        (True, 30, (5, 4), (4, 3)),
        (True, 50, (5, 4), (4, 3)),
        (True, 78, (5, 4), (4, 3)),
        (True, 100, (5, 4), (4, 3)),
        (True, 200, (5, 4), (4, 3)),
        (True, 500, (5, 4), (4, 3)),
        (False, 19, (5, 4), (4, 3)),
        (False, 78, (5, 4), (4, 3)),
        (False, 100, (5, 4), (4, 3)),
    ):
        neg_case = packet_case(ordinary, False, *neg_ab, pos_s2_ub, neg_s2_ub)
        pos_case = packet_case(ordinary, True, *pos_ab, pos_s2_ub, neg_s2_ub)
        lower = adaptive_cut_bound(k, neg_case, integral, marks, single, factors, log_ub)
        upper = 1 - adaptive_cut_bound(k, pos_case, integral, marks, single, factors, log_ub)
        assert 0 < lower < upper < F(1, 2), (
            ordinary, k, frac_to_dec_down(lower), frac_to_dec_up(upper)
        )
        checks += 1
        print(
            f"[encl] ordinary={ordinary}, k={k}: f1 in "
            f"[{frac_to_dec_down(lower)}, {frac_to_dec_up(upper)}], "
            f"width <= {frac_to_dec_up(upper - lower)}"
        )

    elapsed_ms = ceil_div(perf_counter_ns() - started, 10**6)
    mark_entries = (INV_BETA * GRID + 1) * (len(cdf) + 1)
    print(
        f"PASS: {exact} exact carry/radix cases, {checks} Bernstein/threshold/bracket checks, "
        f"{mark_entries} outward-rounded grid entries, <= {elapsed_ms} ms"
    )


if __name__ == "__main__":
    main()
