"""Exact finite checks for the two-sided Phase 61 sparse-spike proof."""

import ast
import sys
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import gcd, isqrt
from pathlib import Path


def check(condition, message):
    if not condition:
        raise ValueError(message)


def audit(source):
    forbidden = {"float", "complex"}
    for node in ast.walk(ast.parse(source)):
        check(not isinstance(node, (ast.Div, ast.Assert)), "division or assertion")
        if isinstance(node, ast.Constant):
            check(type(node.value).__name__ not in forbidden, "inexact literal")
        if isinstance(node, (ast.Name, ast.Attribute, ast.alias)):
            for key in ("id", "attr", "name", "asname"):
                check(getattr(node, key, None) not in forbidden, "inexact name")


def check_audit():
    audit(Path(__file__).read_bytes())
    fixtures = ("1.5", "2j", "float(1)", "complex(1)", "a.real.float",
                "import math as complex", "from builtins import float",
                "a / b", "a /= b", "assert ok")
    for source in fixtures:
        try:
            audit(source)
        except ValueError:
            continue
        raise ValueError("audit accepted " + source)
    return len(fixtures)


def part(n, primes):
    check(n > 0, "smooth part outside domain")
    value = 1
    for prime in primes:
        while n % prime == 0:
            n //= prime
            value *= prime
    return value


def check_groups():
    """Retain raw presentations, including negative and repeated centers."""
    comparisons = duplicates = overlap_unreduced = large_r = 0
    for q0 in (1, 16):
        for p_set, d_set in (((), ()), ((), (2, 3)), ((2, 3), (3, 5)),
                             ((3,), (3,)), ((2, 5), (2, 5))):
            groups = defaultdict(list)
            for q in range(q0, 16 * q0):
                numerators = (range(-8 * q, 8 * q + 1) if q0 == 1 else
                              range(3 * q - 3, 3 * q + 4))
                for p in numerators:
                    if p:
                        groups[part(abs(p), p_set), part(q, d_set)].append(
                            (Fraction(p, q), p, q))
            for (a, d), group in groups.items():
                group.sort()
                r = Fraction(a * d, (16 * q0) ** 2)
                large_r += r > 1
                for (x, p, q), (xx, pp, qq) in zip(group, group[1:]):
                    det = pp * q - p * qq
                    check(det % (a * d) == 0, "prime parts in determinant")
                    if x == xx:
                        check(det == 0, "duplicate presentation")
                        duplicates += 1
                    else:
                        check(xx - x > r and det >= a * d, "center separation")
                        comparisons += 1
                        overlap_unreduced += (gcd(a, d) > 1 and
                                              gcd(abs(p), q) > 1 and gcd(abs(pp), qq) > 1)
    check(min(duplicates, overlap_unreduced, large_r) > 0, "missing grouped edge cases")
    return comparisons, duplicates, overlap_unreduced, large_r


def shell_count(j, schedule):
    # L is log2 of the delayed argument of G in Phase 60.
    level = j // 2
    if schedule == "fast":
        g = 2 ** (4 * level)
    elif schedule == "slow":
        g = 1 + level
    else:
        log_level = (1 + level).bit_length() - 1
        g = (1 + log_level).bit_length() ** 2
    return max(1, min(j, isqrt(g)))


def cells_in_shell(j, count):
    length = 1 << j
    for i in range(count):
        first = length + i * length // count
        last = length + (i + 1) * length // count - 1
        yield first, last


def middle(first, last):
    trim = (last - first + 1) // 4
    return range(first + trim, last - trim + 1)


def check_cell_counts(h, eps, schedule, brute):
    """Sweep the exact closed integer m-ranges of eligibility of every cell."""
    m_max = 2 * h + 4
    left = (eps * h) // 4
    right = (eps * h) // 2
    first_shell = max(4, (left + 1).bit_length() - 1)
    last_shell = (m_max + right).bit_length() - 1
    all_cells = []
    events = defaultdict(int)
    events[0] = events[m_max + 1] = 0
    for j in range(first_shell, last_shell + 1):
        for first, last in cells_in_shell(j, shell_count(j, schedule)):
            lo = max(0, last - right)
            hi = min(m_max, first - left - 1)
            if lo <= hi:
                all_cells.append((first, last))
                events[lo] += 1
                events[hi + 1] -= 1
                choices = middle(first, last)
                # range can hold arbitrarily large endpoints, len(range) cannot.
                width = choices.stop - choices.start
                if h >= 2 ** 24:
                    check(width ** 2 >= h, "middle choices below sqrt(h)")

    def direct(m):
        return sum(m + left < first and last <= m + right for first, last in all_cells)

    total = 0
    minimum = len(all_cells)
    witness = 0
    for m in sorted(events):
        total += events[m]
        if m <= m_max and total < minimum:
            minimum, witness = total, m
    check(total == 0 and direct(witness) == minimum, "eligibility sweep")
    if brute:
        # Independent inclusion test on the entire partition, even discarded cells.
        partition = [cell for j in range(4, last_shell + 1)
                     for cell in cells_in_shell(j, shell_count(j, schedule))]
        counts = [sum(m + left < a and b <= m + right for a, b in partition)
                  for m in range(m_max + 1)]
        count = 0
        for m, expected in enumerate(counts):
            count += events.get(m, 0)
            check(count == expected, "direct complete-cell count")
        check(min(counts) == minimum, "direct uniform minimum")
    return minimum


def check_scales():
    """Normalize r = c*16**(-u), 1 <= c < 16, including adjacent coarse levels."""
    ratios = 0
    for h in (128, 257, 1024):
        for den in (2, 3, 7):
            for u in (0, 1, h, 2 * h + 1, 2 * h + 2):
                for c in (Fraction(1), Fraction(3, 2), Fraction(15, 2), Fraction(15)):
                    r = Fraction(c, 16 ** u)
                    if r >= 8:
                        continue
                    m = u + 2
                    end = m + h // (2 * den)
                    mesh = Fraction(1, 16 ** end)
                    check(r < Fraction(16 ** 3, 16 ** m)
                          and Fraction(16 ** 2, 16 ** m) <= r, "coarse scale")
                    # Raise to den to compare with Q**(-1/den) using integers.
                    q0 = 16 ** h
                    check((512 * r) ** den < mesh ** den * q0, "grid vs diameter")
                    for amp in (1, 8):
                        width = Fraction(amp, 15 * 16 ** m)
                        check((512 * r) ** den < (r - width) ** den * q0,
                              "expanded conditional range vs spacing")
                        ratios += 1
    options = [middle(16, 31), middle(32, 63)]
    for amp in (1, 8):
        words = [amp * (16 ** (63 - u) + 16 ** (63 - v)) for u, v in product(*options)]
        check(len(words) == len(set(words)) == 128, "finite word injection")
        check(max(words) - min(words) <= Fraction(amp * 16 ** (63 - 15), 15), "word range")
    return ratios, len(words)


def log_interval(x, terms=16):
    """Enclose ln(x) for 1 <= x <= 2 by the atanh series and a geometric tail."""
    check(1 <= x <= 2, "log range")
    z = Fraction(x - 1, x + 1)
    low = sum(Fraction(2 * z ** (2 * j + 1), 2 * j + 1) for j in range(terms))
    tail = Fraction(2 * z ** (2 * terms + 1), (2 * terms + 1) * (1 - z * z))
    return low, low + tail


def discrepancy(points, unit):
    """D = 1/N + range(i/N - x_i) for sorted phases x_i, i starting at zero."""
    n = len(points)
    order = sorted(range(n), key=points.__getitem__)
    scores = [i * unit - n * points[index] for i, index in enumerate(order)]
    largest = max(range(n), key=scores.__getitem__)
    smallest = min(range(n), key=scores.__getitem__)
    value = Fraction(unit + scores[largest] - scores[smallest], n * unit)
    return value, (order, largest, smallest)


def arc_oracle(points, unit):
    """Enumerate every circular consecutive block and take its count minus span."""
    n = len(points)
    ordered = sorted(points)
    circle = ordered + [p + unit for p in ordered]
    best = max((j - i + 1) * unit - n * (circle[j] - circle[i])
               for i in range(n) for j in range(i, i + n))
    return Fraction(best, n * unit)


def check_prefixes():
    # G=1 up to 2**4 suffices to give one cell in every fixed shell j=4,...,9.
    horizon = 1023
    spikes = tuple(3 * (1 << (j - 1)) for j in range(4, 10))
    for j, t in zip(range(4, 10), spikes):
        check(t in middle(*next(cells_in_shell(j, 1))), "cylinder membership")
    unit = 15 * 16 ** horizon
    low = 15 * sum(16 ** (horizon - t) for t in spikes)
    # Every continuation has fractional part (low + theta)/unit with 0 <= theta <= 1.
    limit = 192
    ln2_lo, ln2_hi = log_interval(2)
    readings = []
    for bits in (1, 3, 4, 5):
        base = 1 << bits
        digits = {(4 * t + bits - 1) // bits for t in spikes}
        lower = []
        upper = []
        multiplier = 1
        for _ in range(limit):
            residue = low * multiplier % unit
            check(residue + multiplier < unit, "phase crosses endpoint")
            lower.append(residue)
            upper.append(residue + multiplier)
            multiplier *= base
        for n in range(2, limit + 1):
            d0, extrema = discrepancy(lower[:n], unit)
            d1, other = discrepancy(upper[:n], unit)
            check(extrema == other, "phase order or extremizing ranks change")
            if n <= 16 or n in (64, 128, limit):
                check(arc_oracle(lower[:n], unit) == d0 and
                      arc_oracle(upper[:n], unit) == d1, "circular arc discrepancy")
            mass_lo = n * (1 - max(d0, d1))
            mass_hi = n * (1 - min(d0, d1))
            k, power = 0, 1
            while power < n:
                k += 1
                power *= base
            hits = sum(position <= n + k for position in digits)
            check(0 <= mass_lo <= mass_hi <= Fraction(n, power) + k * hits,
                  "all-prefix spike bound")
            exponent = n.bit_length() - 1
            lo, hi = log_interval(Fraction(n, 1 << exponent))
            r_lo = Fraction(mass_lo, (exponent * ln2_hi + hi) ** 2)
            r_hi = Fraction(mass_hi, (exponent * ln2_lo + lo) ** 2)
            bin_lo = (10 ** 6 * r_lo) // 1
            check(bin_lo == (10 ** 6 * r_hi) // 1, "ambiguous normalized-gain bin")
            if n == limit:
                order, largest, smallest = extrema
                # D = c/N + x_i - x_j throughout the entire cylinder.
                readings.append((base, 1 + largest - smallest, order[smallest],
                                 order[largest], bin_lo))
    return 4 * (limit - 1), readings


def main():
    sys.stdout.reconfigure(newline="\n")
    print("AST rejection fixtures", check_audit())
    print("separated neighbors, duplicates, shared-factor neighbors, groups r>1",
          *check_groups())
    print("grid ratios and distinct translated words", *check_scales())
    for schedule in ("fast", "slow", "plateau"):
        minima = []
        heights = (256, 1025, 2 ** 24, 2 ** 64, 2 ** 256, 2 ** 1024)
        if schedule == "slow":
            heights += (2 ** 16384,)
        for h in heights:
            for den in (2, 5):
                minima.append(check_cell_counts(h, Fraction(1, den), schedule, h <= 1025))
        expected_last = {"fast": [63, 24], "slow": [4, 1], "plateau": [0, 0]}
        check(minima[-2:] == expected_last[schedule], "last uniform cell minima")
        print("uniform cell minima", schedule, *minima)
    checked, readings = check_prefixes()
    print("all-prefix checks", checked)
    print("N=192: (b,c,i,j,floor(10^6 R)) for D=c/N+x_i-x_j", readings)


if __name__ == "__main__":
    main()
