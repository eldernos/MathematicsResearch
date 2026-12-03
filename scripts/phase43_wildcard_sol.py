#!/usr/bin/env python3
"""Replay the finite certificates for the second-order lacunary gap law."""

import ast
from bisect import bisect_right
from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import comb, factorial
from pathlib import Path


def require(condition, context):
    if not condition:
        raise AssertionError(context)


def power(base, exponent):
    require(type(base) is int and type(exponent) is int and exponent >= 0,
            ("integer power", base, exponent))
    return pow(base, exponent)


def audit_exact_source(source):
    allowed_imports = {"ast", "bisect", "collections", "fractions",
                       "itertools", "math", "pathlib"}
    allowed_math = {"comb", "factorial"}
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Constant):
            require(type(node.value).__name__ not in {"float", "complex"}, "inexact literal")
        if isinstance(node, ast.Name):
            require(node.id not in {"float", "complex", "eval", "exec", "__import__"},
                    ("inexact or dynamic name", node.id))
        if isinstance(node, (ast.BinOp, ast.AugAssign)):
            require(not isinstance(node.op, (ast.Div, ast.Pow)),
                    "use Fraction or checked integer power")
        if isinstance(node, ast.Import):
            require(all(alias.name == "ast" for alias in node.names), "direct import")
        if isinstance(node, ast.ImportFrom):
            require(node.module in allowed_imports and node.level == 0, "import")
            if node.module == "math":
                require(all(alias.name in allowed_math for alias in node.names),
                        "inexact math import")


def recurrence(parameter, limit):
    terms = [0, 1]
    while terms[-1] <= limit:
        terms.append(parameter * terms[-1] + terms[-2])
    return terms


def coefficients(terms, degree, limit):
    counts = Counter({0: 1})
    for _ in range(degree):
        following = Counter()
        for old, count in counts.items():
            for term in terms:
                column = old + term
                if column > limit:
                    break
                following[column] += count
        counts = following
    return counts


def coefficient_bound(degree):
    largest_choices = 2 * (degree.bit_length() + 1)
    return factorial(degree) * power(largest_choices, degree)


def choose(n, k):
    return comb(n, k) if n >= k else 0


def coverage(support, prefix, window):
    """Count the clipped union of intervals from sorted coefficient positions."""
    count, covered_end = 0, 0
    for site in support:
        start, end = max(0, site - window), min(prefix, site)
        if start < end:
            count += max(0, end - max(covered_end, start))
            covered_end = end
    return count


def check_tubes():
    families = (("recurrence", 1), ("recurrence", 2), ("recurrence", 4),
                ("geometric", 2), ("geometric", 3))
    cases = 0
    for (family, parameter), degree, prefix in product(
        families, (1, 2, 3, 4), (37, 125, 513, 2049, 16385)
    ):
        limit = 2 * prefix
        if family == "recurrence":
            terms = recurrence(parameter, limit)[:-1]
        else:
            terms = [0, 0] + [power(parameter, j) for j in range(limit.bit_length())]
        raw = coefficients(terms[2:], degree, limit)
        require(max(raw.values()) <= coefficient_bound(degree),
                ("coefficient bound", parameter, degree, prefix))
        support = sorted(raw)
        for window in (1, 2, 5, 9, 16, prefix.bit_length(), 2 * prefix.bit_length()):
            if family == "recurrence":
                high = next(i + 1 for i, term in enumerate(terms) if i >= 1 and term >= window)
            else:
                high = next(i for i, term in enumerate(terms) if term >= window)
            require(terms[high - 1] <= (parameter + 1) * window,
                    ("first separating term", parameter, window))
            lower_indices = [i for i in range(high, len(terms)) if degree * terms[i] <= prefix]
            separated = sorted(
                sum(terms[i] for i in indices)
                for indices in combinations(lower_indices, degree)
                if all(right - left >= 2 for left, right in zip(indices, indices[1:]))
            )
            lower = choose(len(lower_indices) - degree + 1, degree)
            require(len(separated) == lower, ("nonadjacent count", parameter, degree, window))
            require(all(site in raw and window <= site <= prefix for site in separated),
                    ("lower coverage", parameter, degree, prefix, window))
            require(all(right - left >= window for left, right in zip(separated, separated[1:])),
                    ("separation", parameter, degree, prefix, window))
            upper_count = sum(term <= prefix + window for term in terms[high:])
            upper = window * choose(upper_count + degree - 1, degree)
            upper += (window + degree * terms[high - 1]) * sum(
                choose(upper_count + j - 1, j) if j else 1 for j in range(degree)
            )
            observed = coverage(support, prefix, window)
            require(window * lower <= observed <= upper,
                    ("tube bounds", parameter, degree, prefix, window))
            if prefix <= 125:
                brute = sum(any(shift < site <= shift + window for site in support)
                            for shift in range(prefix))
                require(brute == observed, ("interval union", parameter, degree, prefix, window))
            cases += 1
    return cases


def square_support(limit, spread=False):
    counts = Counter()
    for shell in range(1, limit.bit_length()):
        start = power(2, shell)
        counts[start] = 1
        for index in range(shell):
            offset = power(2, index)
            if spread and shell >= 8:
                offset = (index + 1) * power(2, shell // 2)
            site = start + offset
            require(site < 2 * start and site not in counts, ("dyadic shell", shell, site))
            if site <= limit:
                counts[site] = 2
    return counts


def check_negative_controls():
    for limit in (3, 17, 257, 4096, 8193):
        terms = [power(2, j) for j in range(limit.bit_length())]
        require(coefficients(terms, 2, limit) == square_support(limit),
                ("dyadic square identity", limit))
    for shell in range(1, 17):
        end = power(2, shell + 1) - 1
        moment = lambda raw: Counter(v for s, v in raw.items() if 2 * s > end)
        require(moment(square_support(end)) == moment(square_support(end, spread=True))
                == Counter({1: 1, 2: shell}), ("identical shell counts", shell))
    prefix, window = 16384, 16
    tube_counts = []
    for spread in (False, True):
        support = sorted(square_support(prefix + window, spread=spread))
        observed = coverage(support, prefix, window)
        brute = sum(bisect_right(support, shift) < bisect_right(support, shift + window)
                    for shift in range(prefix))
        require(observed == brute, ("independent witness count", spread))
        tube_counts.append(observed)
    require(tube_counts == [896, 1280], ("same counts, different tubes", tube_counts))
    cancellation = Fraction(2, power(2, 11)) - Fraction(1, power(2, 10))
    require(cancellation == 0 and coverage([10, 11], 16, 3) == 4,
            "bounded signed coefficients can cancel")
    require(Fraction(2, 2) % 1 == 0, "a nearby raw mark can wrap to zero")
    return tube_counts


def ceil_log(base, target):
    exponent, value = 0, 1
    while value < target:
        exponent += 1
        value *= base
    return exponent


def discrepancy_gap(raw, base, cutoff, prefix):
    """Use the left and right empirical CDF at each sorted orbit point."""
    denominator = power(base, cutoff)
    numerator = sum(value * power(base, cutoff - site) for site, value in raw.items())
    orbit = []
    for _ in range(prefix):
        numerator %= denominator
        orbit.append(numerator)
        numerator *= base
    scaled = [prefix * position - i * denominator for i, position in enumerate(sorted(orbit))]
    discrepancy = Fraction(denominator + max(scaled) - min(scaled), prefix * denominator)
    return 1 - discrepancy, orbit, denominator


def check_orbit_transfer():
    cases = 0
    for base, prefix, kind in product((2, 3, 10), (256, 769, 1537), ("fib", "pell", "dyadic", "spread")):
        degree = 1 if kind == "fib" and prefix == 256 else 2
        bound = coefficient_bound(degree) if kind in {"fib", "pell"} else 2
        guard = 1 + ceil_log(base, 2 * bound)
        depth = 2 * ceil_log(base, prefix)
        cutoff = prefix + depth + guard + 12
        if kind in {"fib", "pell"}:
            terms = recurrence(1 if kind == "fib" else 2, cutoff)
            raw = coefficients(terms[2:-1], degree, cutoff)
        else:
            raw = square_support(cutoff, spread=kind == "spread")
        support = sorted(raw)
        penalty = 1 + Fraction(bound, base - 1)
        covered = [Fraction(coverage(support, prefix, length), prefix)
                   for length in range(depth + guard + 1)]
        upper = min(Fraction(penalty, power(base, length)) + covered[length]
                    for length in range(depth + 1))
        if upper < min(Fraction(1, 2), 1 - covered[depth + guard]):
            lower = min(Fraction(1, power(base, length + 1)) + covered[length]
                        for length in range(depth + 1))
            lower -= covered[guard] + Fraction(1, power(base, depth))
        else:
            lower = Fraction(0)
        gap, orbit, denominator = discrepancy_gap(raw, base, cutoff, prefix)
        error = Fraction(2 * bound, (base - 1) * power(base, cutoff - prefix + 1))
        require(gap + error < upper, ("certified upper gap", base, prefix, kind))
        if lower > 0:
            require(lower < gap - error, ("certified lower gap", base, prefix, kind))
            cases += 1
        for shift, position in enumerate(orbit):
            index = bisect_right(support, shift)
            if index == len(support):
                continue
            distance = support[index] - shift
            if distance > guard:
                require(Fraction(1, power(base, distance)) <= Fraction(position, denominator)
                        <= Fraction(bound, (base - 1) * power(base, distance - 1)),
                        ("positive unwrapped tail", base, prefix, kind, shift))
    require(cases > 0, "nonvacuous lower gap checks")
    return cases


def main():
    audit_exact_source(Path(__file__).read_text(encoding="utf-8"))
    for rejected in ("x = 0.5", "x = 1j", "x = 1 / 2", "x = 2 ** -1", "from math import log"):
        try:
            audit_exact_source(rejected)
        except AssertionError:
            continue
        raise AssertionError(("AST audit missed", rejected))
    cases = check_tubes()
    dyadic, spread = check_negative_controls()
    orbit_cases = check_orbit_transfer()
    print(f"PASS AST exactness and 5 rejection controls")
    print(f"PASS {cases} recurrence and geometric coverage cases")
    print(f"PASS shell-preserving control: U_16384(16) = {dyadic} vs {spread}")
    print(f"PASS 36 certified upper gap bounds and {orbit_cases} positive lower gap bounds")


if __name__ == "__main__":
    main()
