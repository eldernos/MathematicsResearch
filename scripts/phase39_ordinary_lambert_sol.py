#!/usr/bin/env python3
"""Phase 39 ordinary Lambert certificates. All numerical tests are rational."""

import ast
from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import factorial
from pathlib import Path

import phase38_lambert_closure_sol as wave1
from phase38_lambert_exploitation_sol import polynomial_upper


analytic = wave1.phase36
geometry = wave1.ordinary37
down, up = wave1.DEC_DOWN, wave1.DEC_UP
GRID = 384
LAST = 24
SCALE = wave1.SCALE
MASS_SCALE = geometry.MASS_SCALE
EPS = F(1, 10**7)
CUTOFFS = (115, 120, 125, 135)
WIDTHS = range(5, 19)
MILESTONES = (F(85, 100), F(4, 5), F(4, 5))
PHASE38_CEILINGS = (878996330, 821966245, 805660805)
CEILINGS = (874018518, 815685117, 797686552)
STARTS = (
    (1, 3, 5, 7, 9, 12, 15), (1, 3, 5, 7, 9, 11, 13),
    (1, 3, 5, 7, 10, 13, 16), (1, 3, 5, 8, 11, 14, 17),
    (1, 3, 6, 9, 12, 15, 18), (1, 4, 7, 10, 13, 16, 19),
)


@cache
def omitted_cdf(u):
    """Integer grid enclosures for the one-source stick-breaking recurrence."""
    lower = [[0] for _ in range(LAST + 1)]
    upper = [[0] for _ in range(LAST + 1)]
    for n in range(u * GRID + 1):
        lo = hi = [SCALE] * (LAST + 1)
        if n > GRID:
            edge = n - GRID
            lo = [
                (s[n] - s[edge + 1] + (lower[r - 1][edge + 1] - SCALE if r else 0))
                // (n - 1)
                for r, s in enumerate(lower)
            ]
            hi = [
                wave1.CEIL(s[n] - s[edge] + (upper[r - 1][edge] if r else 0), n)
                for r, s in enumerate(upper)
            ]
        for r, (a, b) in enumerate(zip(lo, hi)):
            assert 0 <= a <= b <= SCALE
            lower[r].append(lower[r][-1] + a)
            upper[r].append(upper[r][-1] + b)
    return tuple(lo), tuple(hi)


@cache
def band_error(order, divisor, degree):
    return analytic.rat_band_bonferroni_upper(order, divisor, degree, EPS)


def comparison_factors(u, gamma):
    """Select a permitted log-band per odd order, retaining a common stream."""
    single = analytic.rat_chernoff_tail_upper(u * gamma, 1, F(33, 10))
    factors = []
    for order in range(1, 15):
        if order % 2 == 0:
            y = (1 - order * gamma) / 2 - F(1, 10000)
            assert 0 < y and order * gamma + 2 * y < 1
            tail = analytic.rat_chernoff_tail_upper(
                y * u, order, wave1.previous.UPPER_U[order // 2 - 1]
            )
            factor = (1 + EPS) / (1 - tail)
        else:
            errors = []
            for divisor in (F(2), F(5, 2), F(3), F(4), F(5), F(6)):
                ratio = 1 / divisor
                limit = ((1 - order * gamma) * u - 1 - 2 * ratio / (1 - ratio)**2) * (1 - ratio)
                degree = 2 * ((wave1.previous.ceil_div(limit.numerator, limit.denominator) - 1) // 2)
                if degree < 2:
                    continue
                try:
                    error, exponent = band_error(order, divisor, degree)
                except AssertionError:
                    # This band is too coarse for the bounded relative-error series.
                    continue
                assert order * gamma + (exponent + 1) / u < 1
                errors.append(error)
            if not errors:
                break
            factor = 1 - min(errors) - order * single - (order + 2) * EPS
        if not 0 < factor < 2:
            break
        factors.append(factor)
    return tuple(factors)


@cache
def void_grids(u):
    factors = comparison_factors(u, F(1, 20))
    grids = {
        wave1.void_coefficients(wave1.roots_from_pairs(starts)[:degree], factors, True)
        for degree in range(2, len(factors) + 1, 2)
        for starts in STARTS
    }
    return tuple(sorted(grids))


def footprint(residue, width):
    components = []
    for offset in range(residue.bit_length()):
        if (residue >> offset) & 1:
            start, end = offset + 1, offset + width
            if components and start <= components[-1][1] + 1:
                components[-1] = (components[-1][0], end)
            else:
                components.append((start, end))
    return tuple(components)


@cache
def profiles(modulus, width):
    masses = residue_masses(modulus)
    result = Counter()
    for residue, mass in masses.items():
        result[footprint(residue, width)] += mass
    return tuple(sorted(result.items()))


@cache
def residue_masses(modulus):
    return {residue: int(mass * MASS_SCALE)
            for residue, mass in geometry.residue_masses(modulus).items()}


def failure_ticks(columns, start, lo, hi):
    """Upper probability of missing every interval of the actual footprint."""
    success = 0
    for first, last in columns:
        left, right = start - last, start - first
        if right < 0 or left > LAST + 1:
            continue
        upper_left = 0 if left <= 0 else hi[left - 1]
        success += max(0, lo[min(right, LAST)] - upper_left)
    assert 0 <= success <= SCALE
    return SCALE - success


@cache
def windows(u, modulus, width):
    """For each band return an intensity interval and an escape charge per source."""
    lo, hi = omitted_cdf(u)
    shapes = profiles(modulus, width)
    missing = MASS_SCALE - sum(mass for _, mass in shapes)
    risks = {
        shape: [failure_ticks(shape, t, lo, hi) for t in range(shape[-1][1] + 15)]
        for shape, _ in shapes
    }
    for risk in risks.values():
        for n in range(1, len(risk)):
            risk[n] += risk[n - 1]
    bounds = []
    for left in range(0, 10):
        for right in range(left, 15):
            mass_total = loss_total = max_size = max_loss = 0
            for shape, mass in shapes:
                size = loss = 0
                for start, end in shape:
                    a, b = start + right, end + left
                    if a <= b:
                        size += b - a + 1
                        loss += risks[shape][b] - risks[shape][a - 1]
                mass_total += mass * size
                loss_total += mass * loss
                max_size = max(max_size, size)
                max_loss = max(max_loss, loss)
            if not mass_total:
                continue
            base = max(0, width + left - right)
            min_intensity = F(mass_total + missing * base, MASS_SCALE)
            max_intensity = F(mass_total + missing * max_size, MASS_SCALE)
            # Prime-square exception beyond the residue cutoff, charged separately.
            square = F(max_size, 2 * (geometry.PRIME_CUTOFF - 1))
            escape = F(loss_total + missing * max_loss, MASS_SCALE * SCALE)
            bounds.append((min_intensity, max_intensity, escape + square, left, right))
    return tuple(bounds)


@cache
def upper_void(u, a, b):
    return max(F(0), min(polynomial_upper(grid, a, b) for grid in void_grids(u)))


def occupancy(k, width, modulus, cutoff):
    return max(
        (1 - upper_void(cutoff, a / k, b / k) - loss / k, left, right)
        for a, b, loss, left, right in windows(cutoff, modulus, width)
    )


def discrepancy(k, profiles_by_width):
    raw = geometry.C_UPPER / k
    run_masses = {width: result[0] - raw
                  for width, result in profiles_by_width.items()}
    floors = {
        r: max(F(0), max(F(min(r, width - 1) + 1, width - 1) * mass
                         for width, mass in run_masses.items()))
        for r in range(1, 9)
    }
    transition, width = max((mass / (width - 1), width) for width, mass in run_masses.items())
    return 1 - geometry.phase_gap(floors), transition, width, run_masses


def needed_credit(run_masses, target):
    """Infimal uniform credit for the same finite family of arc tests."""
    tests = []
    for r in range(1, 9):
        for h in range(2, 65):
            length = F((1 << (h - 1)) - 1, 1 << (h + r))
            excluded = F(1, h)
            if r >= 2:
                excluded = max(excluded, min(F(1, 5), F(r - 1, h + r - 2)))
            tests.append((length, excluded, r))
    gap = 1 - target
    requirement = F(0)
    for edge in {F(0), *(length for length, _, _ in tests if length < gap)}:
        radii = {r for length, excluded, r in tests
                 if edge < length and edge + excluded >= gap}
        requirement = max(requirement, min(
            (gap - edge) * F(width - 1, min(r, width - 1) + 1) - mass
            for r in radii for width, mass in run_masses.items()
        ))
    return requirement


def periodic_discrepancy(period):
    denominator = (1 << period) - 1
    return max(F(a, period) - F((1 << (a - 1)) - 1, denominator)
               for a in range(1, period + 1))


def compare_periods(value):
    for period in range(2, 64):
        low, high = periodic_discrepancy(period), periodic_discrepancy(period + 1)
        if low <= value < high:
            assert low == geometry.periodic_discrepancy(period)
            assert high == geometry.periodic_discrepancy(period + 1)
            return f"T={period}: [{down(low, 9)}, {up(low, 9)}]; " \
                   f"T={period + 1}: [{down(high, 9)}, {up(high, 9)}]"
    raise AssertionError("period bracket not found")


def quadratic_counterexample():
    width, cap, residue, shift = 10, 12, 33, 4
    weights = [min(4 * i - 2, 4 * (width - i) + 2, cap) for i in range(1, width + 1)]
    offsets = [s for s in range(residue.bit_length()) if (residue >> s) & 1]

    def total(displacement):
        return sum(
            max((weights[j - s - 1] for s in offsets if 1 <= j - s <= width
                 and 1 <= j - s + displacement <= width), default=0)
            for j in range(1, width + offsets[-1] + 1)
        )

    assert total(0) - total(shift) == 36 > 2 * shift**2


def carry_packing():
    """Width-four, order-17 immediate-pair packing using the GF-136 bounds."""
    width, order = 4, 17
    u = 22 * order
    eta = F(1, 1000)
    gamma = (1 + eta) / (1 - eta)
    assert F(1, 10) + F(8 * order + 4, u) + F(1, 2) < 1
    assert F(1, 5) + F(16 * order + 4, u) < 1
    assert 1 - F(order, u) * 10 == F(6, 11)
    square_loss = F(1, 10**5)
    assert gamma * F(11, 6) * order / ((1 << 24) - 1) < square_loss
    omitted_mean = 1 + gamma * analytic.rat_log_upper(F(u, 2))
    success = 1 - (omitted_mean + F(width - 1, 2)) / F(order - 1, 2) - square_loss
    assert success > 0
    intensity = F(width, 2)
    first = (1 - eta) * F(6, 11) * success * (F(99, 100) * intensity)**order / factorial(order)
    second = (1 + eta) * sum(
        intensity**(order + t) / (factorial(order - t) * factorial(t)**2)
        for t in range(order + 1)
    )
    return first**2 / second / width


def finite_carry_measurement(n):
    """Certify a finite ordinary prefix, including its full terminal carry."""
    horizons = (1, 2, 4, 8, 16)
    right = n + max(horizons)
    last = right // 2 + right.bit_length() + 2
    assert 2 * (last + 1) - (last + 1).bit_length() > right
    tau, _ = wave1.ordinary_helpers.divisor_data(last)
    raw = [0] * (right + 1)
    for source in range(1, last + 1):
        bits = tau[source]
        while bits:
            low = bits & -bits
            column = 2 * source - (low.bit_length() - 1)
            assert column > 0
            if column <= right:
                raw[column] += 1
            bits -= low
    integer_part, digits = wave1.ordinary_helpers.exact_digits(tau, 2, right, last)
    carries = wave1.ordinary_helpers.carry_census(raw, digits, integer_part, right)
    count = sum(carries[:n])
    assert count + sum(digits[:n]) == sum(raw[1:n + 1]) + carries[n] - carries[0]
    windows = []
    for span in horizons:
        local = 0
        for j in range(n):
            value = wave1.window_value(raw[j + 1:j + span + 1])
            local += value >> span
            assert (value + carries[j + span]) >> span == carries[j]
        windows.append(local)
    assert windows == sorted(windows) and windows[-1] <= count
    odd_odd = sum(raw[j] & carries[j] & 1 for j in range(1, n + 1))
    higher = sum(carries[j] >> 1 for j in range(1, n + 1))
    assert windows[0] + odd_odd + higher == count
    print(f"[finite measurement] E(4), {n} cuts: multiplicities "
          f"{sorted(Counter(raw[1:n + 1]).items())}")
    print(f"  horizon sums {dict(zip(horizons, windows))}; full carry sum {count}; "
          f"odd/odd charge {odd_odd}; higher incoming layers {higher}")


def audit():
    modules = (wave1, wave1.previous, wave1.phase36, wave1.ordinary37,
               wave1.ordinary_discrepancy, wave1.ordinary_helpers)
    paths = (Path(__file__), Path(polynomial_upper.__code__.co_filename),
             *(Path(module.__file__) for module in modules))
    for path in paths:
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            assert not (isinstance(node, ast.Constant) and isinstance(node.value, (float, complex))), path
            if isinstance(node, ast.Call):
                assert getattr(node.func, "id", getattr(node.func, "attr", "")) not in {
                    "float", "complex", "from_float",
                }, path
    return len(set(paths))


def main():
    files = audit()
    quadratic_counterexample()
    upper = F(0)
    for k, target, old, ceiling in zip((2, 3, 4), MILESTONES, PHASE38_CEILINGS, CEILINGS):
        rows = {}
        for width in WIDTHS:
            rows[width] = max((*occupancy(k, width, 128, u), u) for u in CUTOFFS)
        bound, transition, width, run_masses = discrepancy(k, rows)
        result, left, right, u = rows[width]
        assert F(ceiling - 1, 10**9) < bound <= F(ceiling, 10**9) < F(old, 10**9)
        assert (bound < target) == (k == 4)
        print(f"[enclosure] E({2**k}) D+ <= {up(bound, 9)}; width {width}, band [{left},{right}], "
              f"u={u}, occupancy >= {down(result, 9)}, transitions >= {down(transition, 9)}", flush=True)
        for modulus in (32, 64, 128):
            a, b, loss, _, _ = next(
                row for row in windows(u, modulus, width) if row[-2:] == (left, right)
            )
            occ = 1 - upper_void(u, a / k, b / k) - loss / k
            print(f"  mod {modulus}: nominal width >= {down(a, 9)}, occupancy >= {down(occ, 9)}")
        print(f"  consecutive periods bracketing bound: {compare_periods(bound)}")
        print(f"  consecutive periods bracketing target: {compare_periods(target)}")
        if bound >= target:
            credit = needed_credit(run_masses, target)
            print(f"  uniform carry credit infimum for target: [{down(credit, 9)}, {up(credit, 9)}]")
        if k == 2:
            assert rows[5][0] <= F(9, 10)
            upper = geometry.C_UPPER / 2 - transition

    lower = carry_packing()
    assert F(645875129, 10**9) < upper <= F(645875130, 10**9)
    assert F(3245, 10**21) <= lower < F(3246, 10**21)
    low_target = geometry.C_LOWER / 2 - F(1, 2)
    high_target = geometry.C_UPPER / 2 - F(1, 2)
    print(f"[enclosure] E(4) carry mean: [{down(lower, 21)}, {up(upper, 9)}]")
    print(f"  deficits toward high/low separation: {up(high_target - lower, 21)}, "
          f"{up(upper - low_target, 9)}")
    horizon, cap = 16, 2047
    target = low_target - upper * (F(1, 1 << horizon) + F(1, cap + 1))
    print(f"  width-{horizon} upper carry plus residue-tail sufficient below {down(target, 9)}; "
          f"residue threshold {(1 << horizon) - cap}")
    finite_carry_measurement(1 << 16)
    print(f"PASS: {files} modules AST-audited for zero floats")


if __name__ == "__main__":
    main()
