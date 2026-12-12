"""Finite checks for the radix discrepancy manuscript using exact arithmetic."""

import ast
import sys
from bisect import bisect_right
from collections import defaultdict
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path


def require(condition, context):
    if not condition:
        raise ValueError(context)


def audit_source():
    source = Path(__file__).read_text(encoding="utf-8")
    expected_imports = {"ast", "bisect", "collections", "fractions", "math", "pathlib", "sys"}
    forbidden = {"float", "complex", "Decimal", "eval", "exec", "compile", "__import__"}
    seen_imports = set()
    for node in ast.walk(ast.parse(source)):
        require(not isinstance(node, (ast.Assert, ast.Div)), "assert or true division")
        if isinstance(node, ast.Constant):
            require(type(node.value).__name__ not in {"float", "complex"}, "inexact literal")
        if isinstance(node, ast.Name):
            require(node.id not in forbidden, "dynamic evaluation or inexact conversion")
        if isinstance(node, ast.Attribute):
            require(node.attr not in forbidden, "dynamic evaluation or inexact conversion")
        if isinstance(node, ast.alias):
            require(node.name not in forbidden, "dynamic evaluation or inexact conversion")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            exponent = node.right
            require(
                not (isinstance(exponent, ast.UnaryOp) and isinstance(exponent.op, ast.USub)),
                "negative power",
            )
        if isinstance(node, ast.Import):
            seen_imports.update(alias.name for alias in node.names)
        if isinstance(node, ast.ImportFrom):
            require(node.level == 0, "relative import")
            seen_imports.add(node.module)
    require(seen_imports == expected_imports, "stdlib import set")


def nearest(value):
    return (value + Fraction(1, 2)) // 1


def dist(value):
    return abs(value - nearest(value))


def check_quiet_intervals():
    count = 0
    for base in (2, 3, 4, 10, 16):
        threshold = Fraction(1, base + 1)
        require(threshold <= Fraction(1, 3), ("threshold", base))
        require((base + 1) * threshold == 1, ("defect bound", base))
        for sign in (-1, 1):
            edge = sign * threshold
            require(dist(edge) == dist(base * edge) == threshold, ("equality", base))
            require(nearest(base * edge) - base * nearest(edge) == sign, "equality defect")
        values = [Fraction(a, q) for q in range(1, 30) for a in range(-q, q + 1)]
        for start in range(4):
            end = start + 2
            values.append(Fraction(base, base**start) - threshold * Fraction(1, 2 * base**end))
        for value in values:
            for start in range(4):
                scaled_start = base**start * value
                numerator = nearest(scaled_start)
                for end in range(start, start + 5):
                    scaled_end = base**end * value
                    if dist(scaled_end) >= threshold:
                        break
                    terminal = nearest(scaled_end)
                    require(terminal == base ** (end - start) * numerator, "nonhit recurrence")
                    error = abs(value - Fraction(numerator, base**start))
                    require(error * base**end == dist(scaled_end) < threshold, "nonhit error")
                    count += 1
    return count


def check_wait_and_clearing():
    count = 0
    for base in (2, 3, 4, 10, 16):
        threshold = Fraction(1, base + 1)
        for a, shift, denom in ((-9, 4, 7), (15, -6, 11), (-1, 0, 1)):
            for start in range(6):
                for numerator in (-2 * base, -1, 0, 1, 3 * base):
                    q = abs(a) * base**start
                    sign = 1 if a > 0 else -1
                    p = sign * (denom * numerator - shift * base**start)
                    xi = Fraction(-19, 11)
                    z = (a * xi + shift) * Fraction(1, denom)
                    error = abs(z - Fraction(numerator, base**start))
                    require(error == Fraction(abs(a), denom) * abs(xi - Fraction(p, q)), "clearing")
                    require(
                        Fraction(abs(a), denom * q**2)
                        == Fraction(1, denom * abs(a) * base ** (2 * start)),
                        "cofactor constant at epsilon=1",
                    )
                    count += 1
        # A trajectory with a quiet initial run and a hit at p0.
        p0 = 3
        z = Fraction(1, base**p0 * (base + 1))
        slope = Fraction(3, 2)
        c0 = Fraction(1, (base + 1) * base**2)
        h = 2
        constant = -(-slope * p0 // 1) + h + 1
        require(threshold * Fraction(1, base**h) == c0, "waiting cutoff")
        for start in range(32):
            endpoint = -(-slope * max(start, p0) // 1) + h
            hit = max(start, p0)
            require(start <= hit <= endpoint <= slope * start + constant, "every-start fit")
            require(dist(base**hit * z) == threshold, "first usable hit")
            if start >= p0:
                # Square to check the fractional exponent on both sides.
                require(
                    Fraction(threshold**2, base ** (2 * endpoint))
                    <= Fraction(c0**2, base ** (3 * start)),
                    "quiet/wait cutoff comparison",
                )
    return count


def exact_gap_mass(samples, denominator):
    """Infimum arc cost over shortest spans of circular consecutive points."""
    points = sorted(samples)
    n = len(points)
    circle = points + [value + denominator for value in points]
    scaled_cost = min(
        n * (circle[start + length - 1] - circle[start]) + (n - length) * denominator
        for start in range(n)
        for length in range(1, n + 1)
    )
    return Fraction(scaled_cost, denominator)


def check_packing():
    count = 0
    for base in (2, 3, 4, 10, 16):
        # Phases alternate between 1/(b+1) and b/(b+1).
        x = Fraction(1, base + 1)
        threshold = x
        slope = Fraction(3, 2)
        for width in range(1, 5):
            arc_limit = threshold * Fraction(1, base ** (width + 1))
            require(base * arc_limit < threshold * Fraction(1, base ** (width - 1)), "arc limit")
            b_k = slope * width * Fraction(2)
            for blocks in range(1, 4):
                span = b_k * slope**blocks
                n = span // 1 + 2
                require(span < n - 1, "strict block fit")
                # Select the latest allowable index at every restart.
                hits = [0]
                used = set()
                for i in range(1, blocks + 1):
                    hit = slope * (hits[-1] + width) // 1
                    require(hit <= b_k * (slope**i - 1), "geometric hit envelope")
                    require(dist(base**hit * (base - 1) * x) >= threshold, "hit threshold")
                    block = set(range(hit - width + 1, hit + 1))
                    require(not (block & used) and min(block) >= 0 and max(block) < n, "block fit")
                    for index in block:
                        require(
                            dist(base**index * (base - 1) * x)
                            >= threshold * Fraction(1, base ** (hit - index)),
                            "propagated separation",
                        )
                    used.update(block)
                    hits.append(hit)
                require(len(used) == width * blocks, "block count")
                samples = [base**index % (base + 1) for index in range(n)]
                require(
                    exact_gap_mass(samples, base + 1)
                    >= min(n * arc_limit, Fraction(n - 1, 2), width * blocks),
                    "three-way packing bound",
                )
                count += 1
        # A second orbit has a short arc containing adjacent sample points.
        n = base + 7
        x = Fraction(1, base**8 + 1)
        left = Fraction(0)
        length = Fraction(1, base**4)
        samples = [(base**index * x) % 1 for index in range(n)]
        inside = [value for value in samples if (value - left) % 1 < length]
        require(samples[0] in inside and samples[1] in inside, "adjacent short arc")
        for value in inside:
            require(dist((base - 1) * value) < base * length, "short-arc displacement")
    require(exact_gap_mass([0, 0], 1) == 0, "repeated point")
    require(exact_gap_mass([1, 15], 16) == Fraction(1, 4), "wrapping arc")
    return count


def check_spacing():
    count = 0
    for n in range(8, 65, 4):
        # epsilon=1/2 gives integral power exponents at these horizons.
        for a, m, radius_exponent in (
            (n, 5 * n // 4, 3 * n // 2),
            (2 * n + 2, 9 * n // 4, 5 * n // 2),
        ):
            delta = Fraction(1, 16**radius_exponent)
            scale = 16**m
            require(2 * delta < Fraction(1, scale), "terminal grid")
            finite_tail = sum(Fraction(1, 16**i) for i in range(a + 1, m + 1))
            require(finite_tail + Fraction(1, 15 * scale) == Fraction(1, 15 * 16**a), "tail width")
            # Moving one digit among each pair of adjacent positions in two cells.
            if m - a >= 4:
                words = sorted(16 ** (m - i) + 16 ** (m - j) for
                               i in (a + 1, a + 2) for j in (m - 1, m))
                require(all(v - u >= 1 for u, v in zip(words, words[1:])), "distinct cell words")
            if a == n:
                q = 16 ** (n + 1) - 1
                require(
                    (Fraction(1, 15 * 16**a) + 2 * delta) * q
                    <= Fraction(16, 15) + Fraction(32, 16 ** (n // 2)),
                    "smooth numerator grid",
                )
                require(2 ** (4 * (n + 1)) == 16 ** (n + 1), "prime exponent bound")
            else:
                require(
                    Fraction(1, 15 * 16**a) + 2 * delta < Fraction(1, 16**a),
                    "unrestricted numerator spacing",
                )
            count += 1
    for q in range(1, 25):
        for r in range(1, 25):
            for p in (-3, 0, 5):
                left, right = Fraction(p, q), Fraction(1, r)
                if left != right:
                    require(abs(left - right) >= Fraction(1, q * r), "cross-product spacing")
    require(Fraction("7.103205334138") < Fraction(711, 100), "historical pi coefficient")
    require(Fraction("3.57455391") < 4, "historical log coefficient")
    return count


def make_spikes(growth, choose_right):
    positions = []
    for shell in range(4, 14):
        start = 2**shell
        cells = max(1, min(shell, isqrt(growth(2 ** (shell // 2)))))
        length, long_cells = divmod(start, cells)
        end = start
        for cell in range(cells):
            cell_length = length + int(cell < long_cells)
            trim = cell_length // 4
            left = end + trim
            right = end + cell_length - trim - 1
            require(right - left + 1 >= Fraction(cell_length, 2), "middle positions")
            positions.append(right if choose_right else left)
            end += cell_length
        require(end == 2 * start, "cell partition")
    return positions


def prime_part(value, primes):
    part = 1
    for prime in primes:
        while value % prime == 0:
            value //= prime
            part *= prime
    return part


def check_grouping():
    """Check spacing between adjacent centers while retaining presentations."""
    separated = repeated = shared_unreduced = large_scale = 0
    supports = (((), ()), ((), (2, 3)), ((2, 3), (3, 5)), ((3,), (3,)), ((2, 5), (2, 5)))
    for height in (1, 16):
        for numerator_primes, denominator_primes in supports:
            groups = defaultdict(list)
            for q in range(height, 16 * height):
                if height == 1:
                    numerators = range(1 - 8 * q, 8 * q)
                else:
                    numerators = range(3 * q - 3, 3 * q + 4)
                for p in numerators:
                    if p:
                        a = prime_part(abs(p), numerator_primes)
                        d = prime_part(q, denominator_primes)
                        groups[a, d].append((Fraction(p, q), p, q))
            h = (height.bit_length() - 1) // 4
            require(len(groups) <= (4 * h + 8) ** (len(numerator_primes) + len(denominator_primes)),
                    "group count")
            for (a, d), group in groups.items():
                scale = Fraction(a * d, (16 * height) ** 2)
                require(Fraction(1, (16 * height) ** 2) <= scale < 8, "group scale range")
                large_scale += scale > 1
                group.sort()
                for (left, p, q), (right, pp, qq) in zip(group, group[1:]):
                    determinant = pp * q - p * qq
                    require(determinant % (a * d) == 0, "grouped determinant")
                    if left == right:
                        require(determinant == 0, "duplicate center")
                        repeated += 1
                        continue
                    require(right - left == Fraction(determinant, q * qq) > scale,
                            "strict group separation")
                    separated += 1
                    shared_unreduced += gcd(a, d) > 1 and gcd(abs(p), q) > 1 and gcd(abs(pp), qq) > 1
    require(min(separated, repeated, shared_unreduced, large_scale) > 0, "group coverage")
    return separated, repeated, shared_unreduced, large_scale


def check_group_scales():
    count = 0
    for h in (64, 128, 256):
        height = 16**h
        for scale in (Fraction(1, (16 * height) ** 2), Fraction(1, height),
                      Fraction(15, 16), Fraction(1), Fraction(15, 2)):
            m, mesh = 2, Fraction(1, 16**2)
            while mesh * 16**2 > scale:
                m += 1
                mesh *= Fraction(1, 16)
            require(2 <= m <= 2 * h + 4, "coarse digit depth")
            require(scale * Fraction(1, 16**3) < mesh <= scale * Fraction(1, 16**2),
                    "coarse scale")
            for exponent_denominator in (2, 5):
                terminal_mesh = mesh * Fraction(1, 16 ** (h // (2 * exponent_denominator)))
                width = mesh * Fraction(1, 15)
                # Raise each comparison to the power d to clear Q^(-1/d).
                bad_diameter_power = (512 * scale) ** exponent_denominator
                require(bad_diameter_power < terminal_mesh**exponent_denominator * height,
                        "fine grid against bad interval")
                require(bad_diameter_power < (scale - width) ** exponent_denominator * height,
                        "unique center in enlarged range")
                count += 1
    return count


def check_prefixes():
    count = 0
    for growth in (lambda n: n.bit_length(), lambda n: n**2):
        for choose_right in (False, True):
            spikes = make_spikes(growth, choose_right)
            denominator = 16**spikes[-1]
            numerator = sum(16 ** (spikes[-1] - position) for position in spikes)
            require(gcd(denominator, numerator) == 1, "terminal spike digit")
            for bits_per_digit in (1, 3, 4, 5):
                base = 2**bits_per_digit
                rows = [numerator]
                for _ in range(1023):
                    rows.append((base * rows[-1]) % denominator)
                radix_spikes = sorted({(4 * position + bits_per_digit - 1) // bits_per_digit
                                       for position in spikes})
                for n in range(2, len(rows) + 1):
                    width, scale = 0, 1
                    while scale < n:
                        width += 1
                        scale *= base
                    require(n <= scale < base * n and n + width <= 2 * n, "window length")
                    # Positions of exact fractional tails outside [0, b^-K).
                    cutoff, remainder = divmod(denominator, scale)
                    require(remainder == 0, "exact tail cutoff")
                    outside = sum(residue >= cutoff for residue in rows[:n])
                    expected = sum(
                        bisect_right(radix_spikes, start + width) > bisect_right(radix_spikes, start)
                        for start in range(n)
                    )
                    require(outside == expected, "tail vs next-K digits")
                    hex_limit = bits_per_digit * (n + width) // 4
                    k_count = bisect_right(spikes, hex_limit)
                    require(bisect_right(radix_spikes, n + width) <= k_count, "grouped digits")
                    require(outside <= width * k_count, "at most K starts per spike")
                    limit = max(0, hex_limit.bit_length() - 1)
                    require(2 ** (limit // 2) <= n, "delayed growth bound")
                    require(k_count <= sum(range(4, limit + 1)), "universal shell cap")
                    require(k_count <= limit * (1 + isqrt(growth(n))), "growth shell cap")
                    cost = Fraction(n, scale) + outside
                    require(cost <= 1 + width * k_count, "all-prefix upper estimate")
                    if n in (17, 32, 64):
                        gap = exact_gap_mass(rows[:n], denominator)
                        require(gap <= cost, "exact discrepancy below interval cost")
                    count += 1
    return count


def main():
    audit_source()
    separated, repeated, shared_unreduced, large_scale = check_grouping()
    lines = [
        "AST audit: stdlib, exact arithmetic, optimization-safe checks",
        f"Nonhit intervals: {check_quiet_intervals()}",
        f"Signed affine cases: {check_wait_and_clearing()}",
        f"Packing cases: {check_packing()}",
        f"Conditional spacing cases: {check_spacing()}",
        f"Grouped adjacent centers: {separated} separate, {repeated} repeated",
        f"Shared-prime unreduced pairs: {shared_unreduced}; groups with r > 1: {large_scale}",
        f"Two-scale comparisons: {check_group_scales()}",
        f"Sparse prefixes (bases 2, 8, 16, 32): {check_prefixes()}",
    ]
    sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
