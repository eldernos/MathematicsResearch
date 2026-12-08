"""Exact finite controls for the Phase 56 discrepancy packing argument."""

import ast
from fractions import Fraction as F
from math import gcd, isqrt
from pathlib import Path
import sys


def require(ok, message):
    if not ok:
        raise ValueError(message)


def audit(source):
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Assert, ast.Div)):
            raise ValueError("assertion or true division")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise ValueError("inexact literal")
        if isinstance(node, ast.Name) and node.id in ("float", "complex"):
            raise ValueError("inexact constructor")
        if isinstance(node, ast.Attribute) and node.attr in ("float", "complex"):
            raise ValueError("inexact constructor attribute")
        if isinstance(node, ast.Pow):
            raise ValueError("use checked nonnegative exponentiation")


def power(base, exponent):
    require(type(exponent) is int and exponent >= 0, "nonnegative integral exponent")
    return pow(base, exponent)


def nearest(x):
    return (2 * x.numerator + x.denominator) // (2 * x.denominator)


def norm(x):
    return abs(x - nearest(x))


def source_controls():
    audit(Path(__file__).read_bytes())
    cases = ("1.0", "1j", "float(1)", "complex(1)", "x.float(1)",
             "x.complex(1)", "a / b", "a /= b", "assert True", "2 ** -1")
    for source in cases:
        try:
            audit(source)
        except ValueError:
            continue
        raise ValueError("AST accepted " + source)
    return len(cases)


def log_small_bounds(value):
    # 2 atanh(y). On [1,2] the omitted positive terms are bounded geometrically.
    require(1 <= value <= 2, "log series range")
    y = F(value - 1, value + 1)
    total = F(0)
    term = y
    for j in range(18):
        total += F(2 * term, 2 * j + 1)
        term *= y * y
    return total, total + F(2 * term, 37 * (1 - y * y))


def log_bounds(value):
    exponent = 0
    while value > 2:
        value = F(value, 2)
        exponent += 1
    lo, hi = log_small_bounds(value)
    log2lo, log2hi = log_small_bounds(F(2))
    return lo + exponent * log2lo, hi + exponent * log2hi


def constant_controls():
    # Last-page digits in Zeilberger--Zudilin; enclose the printed prefix,
    # without identifying any finite truncation with the exact analytic input.
    pi_trunc = F("7.103205334137")
    pi_lo = F("7.10320533413700172750577342281")
    pi_hi = pi_lo + F(1, power(10, 29))
    log2_cap = F("3.57455391")
    ordered = (F(2), F(3), log2_cap, F(358, 100), pi_trunc,
               pi_lo, pi_hi, F("7.103205334138"), F(711, 100))
    require(all(a < b for a, b in zip(ordered, ordered[1:])), "exponent order")
    pairs = ((F(2), F(3)), (log2_cap, F(358, 100)),
             (F("7.103205334138"), F(711, 100)))
    count = 0
    for base in (2, 3, 6, 10, 16, 60):
        blo, bhi = log_bounds(F(base))
        for small, large in pairs:
            _, shi = log_bounds(small)
            llo, _ = log_bounds(large)
            require(F(1, bhi * shi) > F(1, blo * llo), "reciprocal log order")
            count += 1
    return count


def orbit(base, x, n):
    rows = []
    u = x % 1
    for _ in range(n):
        rows.append(u)
        u = (base * u) % 1
    return rows


def rational_runs():
    intervals = wrapped = reduced = changes = 0
    for base in (2, 3, 4, 6, 10):
        s = F(1, base + 1)
        # Both endpoints of the nonhit band are hits. Replacing < by <=
        # would make the locking argument false on this two-cycle.
        for sign in (-1, 1):
            v = sign * s
            require(norm(v) == norm(base * v) == s, "threshold two-cycle")
            require(nearest(base * v) != base * nearest(v), "threshold failure control")
        for den in range(2, 26):
            for num in range(-den, den + 1):
                if gcd(num, den) != 1:
                    continue
                x = F(num, den)
                z = (base - 1) * x
                rows = orbit(base, x, 14)
                scaled = [power(base, j) * z for j in range(13)]
                for j, v in enumerate(scaled):
                    require(norm(rows[j + 1] - rows[j]) == norm(v), "lag-one identity")
                    if int(base * rows[j]) != int(base * rows[j + 1]):
                        require(norm(v) >= F(1, base * base), "two-digit cylinder")
                        changes += 1
                for p, v in enumerate(scaled):
                    m = nearest(v)
                    rat = F(m, power(base, p))
                    for q in range(p, len(scaled)):
                        if norm(scaled[q]) >= s:
                            break
                        require(nearest(scaled[q]) == power(base, q - p) * m, "locking")
                        require(abs(z - rat) < F(s, power(base, q)), "nonhit approximation")
                        require(power(base, p) % rat.denominator == 0, "denominator support")
                        wrapped += scaled[q] < nearest(scaled[q])
                        reduced += rat.denominator < power(base, p)
                        intervals += 1
    require(min(wrapped, reduced, changes) > 0, "run coverage")
    return intervals, wrapped, reduced, changes


def in_root_band(square, m, radius):
    # Strictly between the two rational endpoints, including signed lower end.
    lo, hi = m - radius, m + radius
    return (lo < 0 or lo * lo < square) and hi > 0 and square < hi * hi


def quadratic_waits():
    starts = nontrivial = distinct = 0
    for base in (2, 3, 6, 10, 16):
        s = F(1, base + 1)
        squares, nearest_ints, hits = [], [], []
        for j in range(250):
            scale = (base - 1) * power(base, j)
            square = 2 * scale * scale
            floor = isqrt(square)
            m = floor + (4 * square > (2 * floor + 1) * (2 * floor + 1))
            squares.append(square)
            nearest_ints.append(m)
            hits.append(not in_root_band(square, m, s))
        for divisor in (2, 4, 8):
            for p in range(160):
                # Finite stronger bound ||b^p z|| >= b^(-6-floor(p/divisor)).
                radius = F(1, power(base, 6 + p // divisor))
                require(not in_root_band(squares[p], nearest_ints[p], radius),
                        "sample restricted lower bound")
                t = next(j for j in range(p, len(hits)) if hits[j])
                require(t <= (1 + F(1, divisor)) * p + 7, "quadratic waiting")
                nontrivial += t > p
                starts += 1
        for k in (1, 3, 8):
            seen = set()
            p = k
            while p < 160:
                t = next(j for j in range(p, len(hits)) if hits[j])
                if t > p:
                    rat = F(nearest_ints[p], power(base, p))
                    require(rat not in seen, "distinct slopes across unlocked runs")
                    seen.add(rat)
                    # At the hit, the previous approximant has escaped its band.
                    m = nearest_ints[p] * power(base, t - p)
                    require(not in_root_band(squares[t], m, s), "slope escape")
                p = t + k
            distinct += len(seen)
    require(nontrivial > 0 and distinct > 0, "quadratic coverage")
    return starts, nontrivial, distinct


def exact_gap_mass(rows):
    # Test every consecutive cyclic sublist. Its shortest covering arc has
    # length arbitrarily close to its span, with repeated points allowed.
    n = len(rows)
    circle = sorted(rows)
    circle += [r + 1 for r in circle]
    return min(n - count + n * (circle[i + count - 1] - circle[i])
               for i in range(n) for count in range(1, n + 1))


def arc_and_transfer():
    anchored_blocks = wrapping_blocks = no_pair = transfers = 0
    for base in (2, 3, 6, 10):
        s = F(1, base + 1)
        for x in (F(1, power(base, 19) - 1), F(-1, power(base, 19) - 1),
                  F(5, 37), F(1, 4), F(0)):
            n = 41
            rows = orbit(base, x, n)
            ds = [norm(v - u) for u, v in zip(rows, rows[1:])]
            gap_mass = exact_gap_mass(rows)
            require(sum(ds) <= gap_mass, "displacement bound on exact discrepancy")
            for c in (1, base - 1, base + 1):
                mul = orbit(base, c * x, n)
                for h in (1, 3):
                    total = sum(norm(v - u) for u, v in zip(mul, mul[h:]))
                    require(total <= c * gap_mass, "integer multiplier transfer")
                    transfers += 1
            for k in range(1, 6):
                length = F(s, power(base, k + 1))
                for origin in (F(0), (-F(length, 2)) % 1, 1 - length, F(1, 2), rows[4]):
                    inside = [(u - origin) % 1 < length for u in rows]
                    misses = n - sum(inside)
                    require(gap_mass <= n * length + misses, "arc cost")
                    if not any(u and v for u, v in zip(inside, inside[1:])):
                        require(2 * misses >= n - 1, "no anchor")
                        no_pair += 1
                        continue
                    hits = [j for j in range(k, n - 1) if ds[j] >= s]
                    end = -1
                    blocks = 0
                    for j in hits:
                        if j - k + 1 <= end:
                            continue
                        require(not any(inside[j - k + 1:j + 1]), "anchored exclusion")
                        end = j
                        blocks += 1
                    require(blocks * k <= misses, "disjoint blocks")
                    if k >= 3:
                        anchored_blocks += blocks
                        wrapping_blocks += blocks * (origin + length > 1)
    require(min(anchored_blocks, wrapping_blocks, no_pair) > 0, "arc case coverage")
    return anchored_blocks, wrapping_blocks, no_pair, transfers


def packing_controls():
    checks = 0
    for eta in (F(9, 8), F(3, 2), F(2), F(711, 100)):
        for c in (F(0), F(7, 2)):
            for k in (1, 2, 11):
                end = 0
                additive = eta * k + c
                for j in range(1, 24):
                    p = end + k
                    bound = eta * p + c
                    end = bound.numerator // bound.denominator
                    require(end >= p, "greedy separation")
                    envelope = F(additive * (power(eta, j) - 1), eta - 1)
                    require(end <= envelope, "geometric envelope")
                    checks += 1
    for k in (2, 8, 17):
        for count in (2, 9, 31):
            for stride, size in ((1, k + count - 1), (k, k * count)):
                hits = [k + i * stride for i in range(count)]
                covered = {j for t in hits for j in range(t - k + 1, t + 1)}
                require(len(covered) == size, "cluster versus spacing")
                checks += 1
    return checks


def physical_clusters_and_jump_tails():
    examples = tails = qualifying = 0
    for k in (3, 8, 17):
        start = 2 * k
        n = 12 * k
        for x, stride, residue in ((F(1, 5), 2, 1),
                                   (F(1, power(2, k) - 1), k, k - 1)):
            ds = [norm(u) for u in orbit(2, x, n)]
            hits = [j for j in range(start, n) if ds[j] >= F(1, 3)]
            require(hits == list(range(start + residue, n, stride)), "actual orbit hit list")
            covered = {j for t in hits for j in range(t - k + 1, t + 1)}
            require(len(covered) == k + stride * (len(hits) - 1), "actual block union")
            examples += 1
    for base in (2, 3, 6):
        z = F(1, power(base, 31) - 1)
        ds = [norm(v) for v in orbit(base, z, 180)]
        for k in (1, 3, 9):
            p = 4 * k
            jumps = []
            slopes = set()
            while p < 130:
                t = next(j for j in range(p, len(ds)) if ds[j] >= F(1, base + 1))
                ratio = F(t - p, p)
                jumps.append(ratio)
                if t > p:
                    y = power(base, p)
                    slope = F(nearest(y * z), y)
                    require(slope not in slopes, "quantitative line collision")
                    slopes.add(slope)
                    error = abs(z - slope)
                    require(error * power(base, t) < 1, "large-jump approximation")
                    for u in (F(1, 8), F(1, 2), F(1)):
                        if ratio >= u:
                            require(power(error, u.denominator) *
                                    power(y, u.numerator + u.denominator) < 1,
                                    "line satisfies the archimedean inequality")
                            qualifying += 1
                p = t + k
            cuts = sorted(set([F(0)] + jumps))
            area = sum((v - w) * sum(r >= v for r in jumps) for w, v in zip(cuts, cuts[1:]))
            require(area == sum(jumps), "tail integral")
            tails += 1
    require(qualifying > 0, "large-jump coverage")
    return examples, tails, qualifying


def main():
    results = (
        ("AST negative controls", source_controls()),
        ("log coefficient comparisons", constant_controls()),
        ("nonhit intervals, negative errors, reduced denominators, digit changes", rational_runs()),
        ("quadratic waits, positive waits, distinct greedy slopes", quadratic_waits()),
        ("anchored blocks of length >=3, wrapping, no-pair arcs, transfers", arc_and_transfer()),
        ("waiting recurrences and cluster controls", packing_controls()),
        ("orbit cluster controls, jump tails, qualifying inequalities", physical_clusters_and_jump_tails()),
    )
    data = "".join(f"{label}: {value}\n" for label, value in results)
    sys.stdout.buffer.write(data.encode("ascii"))


if __name__ == "__main__":
    main()
