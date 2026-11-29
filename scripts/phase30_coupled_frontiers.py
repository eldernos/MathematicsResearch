#!/usr/bin/env python3
"""Exact certificates for notes/phase30/coupled-frontiers.md. Standard library only."""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import floor, isqrt, lcm

import phase28_classical_exploitation as kernels
import phase29_constraint_synthesis as constraints
import phase29_convergence_dynamics_probe as probe


checks = Counter()


def check(section, condition):
    if not condition:
        raise AssertionError(section)
    checks[section] += 1


def check_ladders():
    # Include atoms at every grid boundary, signed errors of several units,
    # reversed order, a negative integer prefix and repeated thresholds.
    for den in (4, 7, 10):
        thresholds = [F(j, den) for j in range(-2 * den, 2 * den + 1)]
        for j in range(den):
            phase = F(j, den)
            for a in thresholds:
                for b in thresholds:
                    count = sum(phase - a < k <= phase - b for k in range(-3, 4))
                    reverse = sum(phase - b < k <= phase - a for k in range(-3, 4))
                    diff = floor(-17 + phase - b) - floor(-17 + phase - a)
                    check("signed crossing", diff == count - reverse)
            ordered = [F(0), F(1, 4), F(1, 4), F(3, 4), F(1)]
            prefixes = [floor(-17 + phase - r) for r in ordered]
            cells = [u - v for u, v in zip(prefixes, prefixes[1:])]
            check("ladder", cells == [int(a <= phase < b)
                                      for a, b in zip(ordered, ordered[1:])])
    grid = (F(0), F(1, 4), F(1, 2), F(3, 4), F(1))
    mesh, eps = F(1, 4), F(1, 24)
    for seed in range(24):
        sample = [F((seed * pow(5, n, 24)) % 24, 24) for n in range(12)]
        estimated, actual = [], []
        for i, t in enumerate(grid):
            shifts = [t if i in (0, 4) else t + ((-1) ** n) * eps
                      for n in range(len(sample))]
            estimate = F(sum(u < s for u, s in zip(sample, shifts)), len(sample))
            cdf = F(sum(u < t for u in sample), len(sample))
            fringe = F(sum(t - eps <= u < t + eps for u in sample), len(sample))
            check("uncertainty", abs(estimate - cdf) <= fringe)
            estimated.append(estimate - t)
            actual.append(cdf - t)
        err_range = max(actual) - min(actual)
        disc = constraints.exact_orbit_discrepancy(sample)
        check("discrepancy", err_range <= disc <= err_range + 2 * mesh)
        # Monotone moving thresholds with deterministic error <= eps.
        noisy_range = max(estimated) - min(estimated)
        check("discrepancy", noisy_range - 2*eps <= disc <= noisy_range + 2*(mesh + eps))
        # With no anchors, the residual can be split arbitrarily between the
        # two exterior cells. Convexity puts the worst bound at an endpoint.
        residual = 1 - (estimated[-2] + grid[-2] - estimated[1] - grid[1])
        spans = []
        for first_cell in (0, residual):
            errors = [0, *(v + first_cell - estimated[1] - grid[1]
                           for v in estimated[1:-1]), 0]
            spans.append(max(errors) - min(errors))
        check("unanchored", disc <= max(spans) + 2*(mesh + eps))
    for n in range(12):
        scale = 3**n
        theta = (F(1, 2) * scale) % 1
        for sign in (-1, 1):
            threshold = F(1, 2) + F(sign, 4 << n)
            check("threshold atom", (theta < threshold) == (sign == 1))
    original = split_total = F(0)
    for m in range(1, 65):
        term = F(1, m << m)
        original += term
        split_total += term / 3
        split_total += 2 * term / 3
        check("gauge", original == split_total)


def geometric_control():
    states = list(product((0, 1, 2), (0, 1, 2, 4)))
    successor = {(a, b): (2 * a % 3, 2 * b % 7) for a, b in states}
    word = []
    for a, b in states:
        phase = (F(a, 3) + F(b, 7)) % 1
        word.append(int(floor(32 * phase) == 15))
        path = (a, b)
        out = 0
        for _ in range(5):
            s, t = path
            out = 2 * out + floor(2 * ((F(s, 3) + F(t, 7)) % 1))
            path = successor[path]
        check("CRT states", out == floor(32 * phase))
    check("CRT states", [s for s, hit in zip(states, word) if hit] == [(1, 1)])
    eqs = [[1] * len(states)]
    rhs = [1]
    for s in states:
        eqs.append([int(t == s) - int(successor[t] == s) for t in states])
        rhs.append(0)
    rows = [[int(a != 0) for a, b in states], [int(b != 0) for a, b in states]]
    for mask, (low, high) in enumerate([(0, F(1, 6))] * 3 + [(F(1, 6), F(1, 6))]):
        active = [row for i, row in enumerate(rows) if mask & (1 << i)]
        for sign, bound in ((1, low), (-1, -high)):
            objective = [sign * v for v in word]
            args = (eqs + active, rhs + [1] * len(active), [], [], objective)
            status, value, primal, u, y = constraints.simplex_min(*args)
            check("GF-76 optima", status == "optimal" and value == bound)
            constraints.verify_lp_optimal(*args, value, primal, u, y, "CRT")
    # Both countermodels here have nonzero periodic components in BOTH paths.
    for c, d in product((1, 3), repeat=2):
        states15 = [(c * pow(2, n, 7) % 7, d * pow(2, n, 31) % 31)
                    for n in range(15)]
        check("nonzero CRT", len(set(states15)) == 15)
        for a, b in states15:
            phase = (F(a, 7) + F(b, 31)) % 1
            check("nonzero CRT", (floor(256 * phase) == 44) == (a == 1 and b == 1))
        check("nonzero CRT", states15.count((1, 1)) == int(c == d == 1))
    powers = [1 << j for j in range(8)]
    sparse = sum((F(1, 1 << k) for k in powers), F(0))
    for c, d in product((0, 1), repeat=2):
        x = F(c, 3) + F(d, 7)
        for n in range(96):
            u, v = c * 2 ** (n % 2), d * 2 ** (n % 3)
            a = x - F(u, 3 << n)
            b = x - F(v, 7 << n)
            check("geometric paths", (a * (1 << n)) % 1 == F(v, 7))
            check("geometric paths", (b * (1 << n)) % 1 == F(u, 3))
            hit = (floor((1 << (n + 5)) * x) % 32 == 15)
            check("geometric paths", hit == bool(c and d and n % 6 == 0))
            if all(not n < k <= n + 10 for k in powers):
                # The omitted infinite tail is < 2^-255 before scaling.
                lo = floor((1 << (n + 5)) * (x + sparse)) % 32
                hi = floor((1 << (n + 5)) * (x + sparse + F(1, 1 << 255))) % 32
                check("sparse extension", (lo == 15) == hit and lo == hi)


@dataclass(frozen=True)
class Frontier:
    # y is the *scaled* rational approximation. lo, hi enclose scaled error.
    y: F
    lo: F
    hi: F

    @property
    def interval(self):
        return self.y + self.lo, self.y + self.hi


def log_terms(family, shift, cap=F(1), split=1):
    total, scale = F(0), 1 << shift
    for m, (term, upper) in enumerate(probe.terms(family)):
        pieces = m + 1 if split is None else split
        # First j with scale * (upper - j*term/pieces) <= cap.
        gap = (upper - cap / scale) * pieces / term
        j = max(0, -(-gap.numerator // gap.denominator))
        if j < pieces:
            sent = F(j, pieces) * term
            lower = F(1, (m + 2) << m) if family == "ln2 Taylor" else term
            return Frontier(scale * (total + sent), scale * (lower - sent),
                            scale * (upper - sent))
        total += term


def two_stride(n):
    y = sum((F(2 << (n - 2*j), j) for j in range(1, n // 2 + 1)), F(0))
    y -= sum((F((-1)**j * (1 << (n - 3*j)), j) for j in range(1, n // 3 + 1)), F(0))
    check("CC-01 clearing", kernels.lcm_upto(n // 2) % y.denominator == 0)
    return Frontier(y, F(0), F(4, n + 1))


@lru_cache(maxsize=None)
def fixed_kernel(a, k, polynomial, ratio, n):
    m = 0
    while (1 << n) * ratio ** m > 1:
        m += 2  # an even power makes each integral remainder nonnegative
    _, _, partials = kernels.build_kernel_series(list(polynomial), a, 1 << k, m)
    y = (1 << n) * partials[-1]
    clearing = (1 << max(0, k*m - n)) * kernels.lcm_upto((len(polynomial) - 1) * m)
    check("kernel clearing", clearing % y.denominator == 0)
    return y, ratio ** m


@lru_cache(maxsize=None)
def cheb_coefficients(coeffs):
    basis = kernels.cheb_C_polys(len(coeffs) - 1)
    return tuple(sum(c * row[j] for c, row in zip(coeffs, basis) if j < len(row))
                 for j in range(len(coeffs)))


def fixed_paths(n):
    y, tail = fixed_kernel(2, 1, (0, -1, 1), F(1, 8), n)
    single = Frontier(y, F(0), (1 << n) * tail)
    terms = []
    for a in (3, 4):
        k, coeffs, norm = kernels.signed_greedy_cheb(2*a - 1, 2)
        terms.append(fixed_kernel(a, k, cheb_coefficients(tuple(coeffs)), F(norm, 1 << k), n))
    # Sum of pole integrals = ln 2 < 1.
    multiple = Frontier(sum(y for y, _ in terms), F(0), (1 << n) * max(r for _, r in terms))
    return single, multiple


def shifted_lower(n):
    poles = max(2, isqrt(n))
    J = 1
    while True:
        k = n + (4 * poles * (J + 1) * (n + 1) - 1).bit_length()
        if (4 * poles) ** (J + 1) >= 1 << (k + 2):
            break
        J += 1
    integral = F(0)
    for a in range(poles + 1, 2*poles + 1):
        degree, coeffs, norm = kernels.signed_greedy_target(2*a - 1, k)
        check("GF-72 parameters", degree <= J and norm * (n + 1) <= (1 << (k - n)))
        p = list(cheb_coefficients(tuple(coeffs)))
        numer = [-v for v in p]
        numer[0] += (1 << k)
        q = kernels.p_div_a_minus_t(numer, a)
        integral += sum((F(v, j + 1) for j, v in enumerate(q)), F(0))
    y = integral / (1 << (k - n))
    check("GF-72 clearing", ((1 << (k - n)) * kernels.lcm_upto(J)) % y.denominator == 0)
    eps = F(1, n + 1)
    return Frontier(y - eps, F(0), 2*eps)


def histories(rows, first, last, names):
    # All possible overlapping two-bit histogram vectors and digit paths for
    # a single common real obeying the supplied closed enclosures at every row.
    intervals = [(lo / (1 << n), hi / (1 << n)) for n in range(first, last + 1)
                 for name in names for lo, hi in [rows[n][name].interval]]
    lo, hi = max(a for a, b in intervals), min(b for a, b in intervals)
    check("path feasibility", lo <= hi)
    scale = 1 << (last + 2)
    paths = {}
    for k in range(floor(lo * scale), floor(hi * scale) + 1):
        digits = tuple((k >> j) & 1 for j in range(last + 1 - first, -1, -1))
        hist = tuple(sum(2*a + b == w for a, b in zip(digits, digits[1:])) for w in range(4))
        for n in range(first, last):
            prefix = k >> (last + 2 - n)
            for name in names:
                p, p_next = (floor(rows[i][name].y) for i in (n, n + 1))
                c = prefix - p
                c_next = (k >> (last + 1 - n)) - p_next
                check("joint innovations", c in (0, 1) and c_next in (0, 1)
                      and p_next - 2*p == digits[n-first] + 2*c - c_next)
        paths[k] = hist
    return paths


def compare_log():
    names = ("Taylor", "atanh", "CC-01", "P2", "multi", "GF-72")
    rows = {}
    reference = log_terms("ln2 atanh", 128, F(1, 1 << 64))
    lo, hi = (v / (1 << 128) for v in reference.interval)
    refined_crossings = growing_crossings = transitions = 0
    for n in range(32, 96):
        vals = [log_terms("ln2 Taylor", n), log_terms("ln2 atanh", n), two_stride(n),
                *fixed_paths(n), shifted_lower(n)]
        rows[n] = dict(zip(names, vals))
        scale = 1 << n
        tl, th = lo*scale, hi*scale
        for value in vals:
            a, b = value.interval
            check("log enclosures", a <= tl <= th <= b and 0 <= value.lo <= value.hi <= 1)
        for a, b in combinations(vals, 2):
            lower, upper = sorted((a.y, b.y))
            diff = floor(upper) - floor(lower)
            check("log crossings", diff == int((lower % 1) + upper - lower >= 1))
            for target in (tl, th):
                check("log crossings", diff == int(target-upper <= target%1 < target-lower))
        refined = log_terms("ln2 Taylor", n, split=4)
        a, b = refined.interval
        check("refinement", a <= tl <= th <= b)
        if n >= 40:
            check("refinement", F(3, 4) < refined.lo <= refined.hi <= 1)
            transition = floor(4*tl) % 4 in (1, 2)
            check("refinement", floor(4*tl) == floor(4*th))
            crossing = floor(vals[2].y) - floor(refined.y)
            check("refinement", int(transition) <= crossing <= 1)
            transitions += transition
            refined_crossings += crossing
            growing = log_terms("ln2 Taylor", n, split=None)
            check("growing refinement", 1 - F(6, n) < growing.lo <= growing.hi <= 1)
            check("growing refinement", growing.interval[0] <= tl <= th <= growing.interval[1])
            crossing = floor(vals[2].y) - floor(growing.y)
            interior = F(6, n) <= tl % 1 and th % 1 < 1 - F(6, n)
            check("growing refinement", int(interior) <= crossing <= 1)
            growing_crossings += crossing
    print("split Taylor / CC-01 [40,96):", refined_crossings, "crossings;", transitions, "transitions")
    print("growing split Taylor / CC-01 [40,96):", growing_crossings, "crossings")
    for ids in [*( (i,) for i in range(6)), *combinations(range(6), 2)]:
        chosen = [names[i] for i in ids]
        crossings = (sum(floor(row[chosen[0]].y) != floor(row[chosen[-1]].y)
                         for row in rows.values()) if len(ids) == 2 else "-")
        hit_low = hit_high = path_count = 0
        for start in range(32, 96, 4):
            paths = histories(rows, start, start + 3, chosen)
            path_count += len(paths)
            hit_low += min(h[1] for h in paths.values())
            hit_high += max(h[1] for h in paths.values())
            for name in chosen:
                check("path projection", paths.items() <= histories(rows, start, start + 3, [name]).items())
        global_paths = histories(rows, 32, 95, chosen)
        print(" / ".join(chosen), "crossings", crossings, "4-start paths", path_count,
              "01 range", (hit_low, hit_high), "global histograms", sorted(set(global_paths.values())))


def probe_pair():
    data = [probe.build(name) for name in ("ln2 Taylor", "ln2 atanh")]
    counts, directions = [], []
    for bits in (0, 1):
        prefixes = []
        for lower, upper, arrivals, tails in data:
            m = 0
            floors = []
            for n in range(probe.LO, probe.HI):
                m = probe.stage(tails, m, n, bits)
                k = probe.floor_cert(lower, upper, m, n)
                floors.append(k)
            prefixes.append(floors)
        count = Counter()
        for a, b in zip(*prefixes):
            check("probe crossings", abs(a-b) <= 1)
            count[b-a] += 1
        counts.append(count[1] + count[-1])
        directions.append((count[-1], count[0], count[1]))
    quarter_counts = Counter()
    quadrants = []
    stages = [0, 0]
    for n in range(probe.LO, probe.HI):
        labels = []
        for i, (lower, upper, arrivals, tails) in enumerate(data):
            p = probe.stage(tails, stages[i], n, 20)
            stages[i] = p
            q0 = lower[p] >> (probe.BITS - n - 2)
            q1 = (upper[p] + probe.ceil_scaled(tails[p])) >> (probe.BITS - n - 2)
            check("probe quartiles", q0 == q1)
            labels.append(q0)
        check("probe quartiles", labels[0] == labels[1])
        quarter_counts[labels[0] % 4] += 1
        quadrants.append(labels[0] % 4)
    check("probe totals", counts == [742, 386])
    print("probe [2048,4096), B-A = (-1,0,1):", directions, "quartiles", sorted(quarter_counts.items()))
    # Independent exact rational implementation of the growing subdivisions
    # on the original window. Accumulate completed Taylor terms just once.
    _, _, arrivals, tails = data[0]
    m, total, stride, hits = 0, F(0), F(0), 0
    weights = (1, 0, 4, 3, 4, 0)
    for n in range(1, probe.HI):
        stride = 2*stride + F(weights[n % 6], n)
        if n < probe.LO:
            continue
        cap = F(1, 1 << n)
        while True:
            pieces = m + 1
            gap = (tails[m] - cap) * pieces / arrivals[m]
            j = max(0, -(-gap.numerator // gap.denominator))
            if j < pieces:
                break
            total += arrivals[m]
            m += 1
        sent = F(j, pieces) * arrivals[m]
        check("large refinement", 1-F(6,n) < (1 << n)*(F(1, (m+2) << m)-sent)
              <= (1 << n)*(tails[m]-sent) <= 1)
        crossing = floor(stride) - floor((total + sent) * (1 << n))
        check("large refinement", int(quadrants[n-probe.LO] in (1, 2)) <= crossing <= 1)
        hits += crossing
    print("growing split Taylor / CC-01 [2048,4096):", hits, "crossings;",
          quarter_counts[1] + quarter_counts[2], "transitions")


def decimal_pi():
    # Compare BBP and Machin 16 atan(1/5) - 4 atan(1/239) in DECIMAL units.
    # Bounds are independently obtained by their own series.
    events = []
    for n in range(40):
        scale = 10**n
        eps = F(1, 100)
        bbp = F(0)
        for term, upper in probe.terms("pi BBP"):
            if scale * upper <= eps:
                break
            bbp += term
        parts = []
        for a, weight in ((5, 16), (239, -4)):
            acc, j = F(0), 0
            while True:
                term = F(weight * (-1)**j, (2*j+1)*a**(2*j+1))
                if 2 * scale * abs(term) <= eps:
                    parts.append((min(acc, acc + term), max(acc, acc + term)))
                    break
                acc += term
                j += 1
        mach_lo, mach_hi = (sum(p[i] for p in parts) for i in (0, 1))
        left, right = scale * bbp - F(78, 100), scale * mach_lo - F(71, 100)
        lo, hi = scale * max(bbp, mach_lo), scale * min(bbp + upper, mach_hi)
        check("decimal enclosures", lo <= hi)
        check("decimal calibration", F(78, 100) <= lo-left <= hi-left <= F(79, 100))
        check("decimal calibration", F(71, 100) <= lo-right <= hi-right <= F(72, 100))
        diff = floor(right) - floor(left)
        check("decimal crossing", diff in (0, 1))
        if diff:
            check("decimal digit", floor(10 * lo) == floor(10 * hi) and floor(10*lo) % 10 == 7)
            events.append(n)
    print("pi base 10, [0,40), certified 7 at digit positions", [n+1 for n in events])


def square_log_control():
    exponents = [1 << j for j in range(12)]
    total = F(0)
    pos = 0
    count = 0
    for n in range(128, 1024):
        while pos < len(exponents) and exponents[pos] <= 2*n:
            total += F(1, 1 << exponents[pos])
            pos += 1
        scaled = (1 << n) * total
        diff = floor(scaled - F(2, n)) - floor(scaled - 1 + F(2, n))
        next_exponent = 1 << n.bit_length()
        check("square-log countermodel", diff in (0, 1) and (not diff or (1 << (next_exponent-n)) < n))
        count += diff
    print("sparse square-log control [128,1024):", count, "crossings")


if __name__ == "__main__":
    check_ladders()
    geometric_control()
    compare_log()
    decimal_pi()
    probe_pair()
    square_log_control()
    print("track C exact checks", sum(checks.values()), dict(sorted(checks.items())))
