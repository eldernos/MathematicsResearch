"""Replay the finite checks for the two-gap prefix classification."""

import sys
from fractions import Fraction
from itertools import permutations
from math import isqrt


def require(condition, message):
    if not condition:
        raise ValueError(message)


def precision(n):
    return n * (n - 1) + 5


def padded(n, base):
    return format(base, f"0{n + 1}b")


def orbit(n, base, numerator, denominator):
    residue = numerator % denominator
    samples = []
    for _ in range(n):
        samples.append(residue)
        residue = (residue * base) % denominator
    return samples


def jumps(samples, denominator):
    n = len(samples)
    ordered = sorted(samples)
    rise = max(k * denominator - n * point for k, point in enumerate(ordered, 1))
    fall = max(n * point - k * denominator for k, point in enumerate(ordered))
    return rise, fall


def extreme(samples, denominator):
    return Fraction(sum(jumps(samples, denominator)), len(samples) * denominator)


def arc_extreme(samples, denominator):
    """Independent supremum via all tight arcs, with the end approached from above."""
    n = len(samples)
    best = 0
    for start in set(samples):
        distances = [(point - start) % denominator for point in samples]
        for end in set(distances):
            count = sum(distance <= end for distance in distances)
            best = max(best, count * denominator - n * end)
    return Fraction(best, n * denominator)


def accepts_base(n, base, approximation):
    if n < 1 or base < 2 or base > (1 << n):
        return False
    denominator = 1 << precision(n)
    samples = orbit(n, base, approximation, denominator)
    return 8 * sum(jumps(samples, denominator)) > 3 * n * denominator


def accepts_word(n, word, approximation):
    return (
        len(word) == n + 1
        and set(word) <= {"0", "1"}
        and accepts_base(n, int(word, 2), approximation)
    )


def rational_floor(numerator, denominator, p):
    return (numerator << p) // denominator


def phi_floor(p):
    scale = 1 << p
    return (scale + isqrt(5 * scale * scale)) // 2


def prefix_interval(n, prefix):
    if n < 1 or len(prefix) > n + 1 or set(prefix) - {"0", "1"}:
        raise ValueError("malformed prefix")
    free = n + 1 - len(prefix)
    value = int(prefix, 2) if prefix else 0
    return max(2, value << free), min(1 << n, ((value + 1) << free) - 1)


def enumerated_query(instance, name):
    unary, delimiter, prefix = instance.partition("0")
    if not delimiter or not unary or set(unary) != {"1"}:
        return False
    n = len(unary)
    if len(prefix) > n + 1 or set(prefix) - {"0", "1"}:
        return False
    lower, upper = prefix_interval(n, prefix)
    approximation = name(precision(n))
    return any(accepts_base(n, base, approximation) for base in range(lower, upper + 1))


def least_from_prefix(n, query):
    root = "1" * n + "0"
    if not query(root):
        return []
    prefix = ""
    for _ in range(n + 1):
        prefix += "0" if query(root + prefix + "0") else "1"
    return [int(prefix, 2)]


def total_relation(instance, word, cutoff, name):
    require(cutoff >= 1, "cutoff")
    n = len(instance)
    if n >= cutoff and instance == "1" * n:
        return accepts_word(n, word, name(precision(n)))
    return word == ""


def largest_lucas(upper):
    previous, current = 1, 3
    while current <= upper:
        previous, current = current, previous + current
    return previous if previous >= 3 else None


def restricted_phi_completion(n, prefix, name=phi_floor):
    lower, upper = prefix_interval(n, prefix)
    if upper < lower:
        return None
    if upper - lower + 1 <= n:
        approximation = name(precision(n))
        return next(
            (base for base in range(lower, upper + 1) if accepts_base(n, base, approximation)),
            None,
        )
    base = largest_lucas(upper)
    if base is not None and lower <= base:
        exponent = base.bit_length() - 1
        if 16 * (exponent - 8) > 15 * n:
            return base
    raise ValueError("prefix outside the restricted range")


def graph_word(order):
    width = len(order).bit_length()
    return "1" + "".join(format(vertex, f"0{width}b") for vertex in order)


def graph_verifier(n, edges, word):
    if n < 1 or any(not (0 <= start < n and 0 <= end < n) for start, end in edges):
        return word == "0"
    width = n.bit_length()
    if len(word) != 1 + n * width or set(word) - {"0", "1"}:
        return False
    if word[0] == "0":
        return word == "0" * len(word)
    vertices = tuple(int(word[i : i + width], 2) for i in range(1, len(word), width))
    return set(vertices) == set(range(n)) and all(
        (vertices[i - 1], vertices[i]) in edges for i in range(n)
    )


def check_two_thresholds():
    tested = 0
    for n in range(1, 7):
        p = precision(n)
        scale = 1 << p
        for base in range(2, (1 << n) + 1):
            word = padded(n, base)
            for numerator, denominator in ((0, 1), (1, 7), (21, 64), (-5, 13), (3, 8)):
                true_samples = orbit(n, base, numerator, denominator)
                exact = arc_extreme(true_samples, denominator)
                require(exact == extreme(true_samples, denominator), "true score formula")
                floor = rational_floor(numerator, denominator, p)
                offsets = (-1, 0, 1) if (numerator * scale) % denominator == 0 else (0, 1)
                for offset in offsets:
                    approx = floor + offset
                    require(abs(approx * denominator - numerator * scale) <= denominator, "name")
                    computed_samples = orbit(n, base, approx, scale)
                    for left, right in zip(true_samples, computed_samples):
                        common = scale * denominator
                        delta = abs(left * scale - right * denominator)
                        require(32 * min(delta, common - delta) <= common, "sample movement")
                    score = arc_extreme(computed_samples, scale)
                    accepted = accepts_word(n, word, approx)
                    require(score == extreme(computed_samples, scale), "surrogate formula")
                    require(accepted == (score > Fraction(3, 8)), "integer predicate")
                    require(abs(exact - score) <= Fraction(1, 16), "extreme difference")
                    if exact > Fraction(1, 2):
                        require(score > Fraction(7, 16) and accepted, "completeness")
                    if accepted:
                        require(exact > Fraction(5, 16) > Fraction(1, 4), "soundness")
                    tested += 1

    for invalid in ("000", "001", "101", "111", "10", "0010", "x10"):
        require(not accepts_word(2, invalid, 0), "range and width rejection")
    require(accepts_word(2, "100", 0), "inclusive upper base")

    scale = 1 << precision(3)
    floor = rational_floor(21, 64, precision(3))
    require(extreme(orbit(3, 8, floor, scale), scale) == Fraction(3, 8), "exact threshold tie")
    require(not accepts_base(3, 8, floor), "strict tie rejection")
    require(not accepts_base(3, 8, floor - 1), "lower rounding rejection")
    require(accepts_base(3, 8, floor + 1), "upper rounding acceptance")

    before, after = (64, 64, 189), (64, 64, 3)
    require(Fraction(min(189 - 3, 192 - (189 - 3)), 192) == Fraction(1, 32), "wrap distance")
    require(abs(extreme(before, 192) - extreme(after, 192)) == Fraction(1, 64), "extreme wrap")
    require(Fraction(max(jumps(before, 192)), 3 * 192) == Fraction(1, 3), "star before wrap")
    require(Fraction(max(jumps(after, 192)), 3 * 192) == Fraction(2, 3), "star after wrap")
    return f"two-gap arithmetic: {tested} exact comparisons, strict tie and wrap verified"


def check_prefix_queries():
    for n in range(1, 9):
        log = []

        def query(instance):
            log.append(instance)
            return enumerated_query(instance, phi_floor)

        result = least_from_prefix(n, query)
        scale = 1 << precision(n)
        approximation = phi_floor(precision(n))
        winners = [
            base
            for base in range(2, (1 << n) + 1)
            if arc_extreme(orbit(n, base, approximation, scale), scale) > Fraction(3, 8)
        ]
        require(result == winners[:1], "least numeric witness")
        require(len(log) == (n + 2 if winners else 1), "hit or no-hit query count")
        require(log[0] == "1" * n + "0", "empty prefix first")
        require(all(len(instance) <= 2 * n + 2 for instance in log), "query length")

    log = []

    def empty_relation(instance):
        log.append(instance)
        return False

    require(least_from_prefix(8, empty_relation) == [], "empty relation yields no list entry")
    require(log == ["111111110"], "one query on no-hit")
    for invalid in ("", "111", "011", "1101111", "110x"):
        require(not enumerated_query(invalid, phi_floor), "malformed query rejection")
    return "prefix search: 8 arithmetic horizons, least witness and one-query no-hit verified"


def check_controls():
    cycle = {(0, 1), (1, 2), (2, 0)}
    path = cycle - {(2, 0)}
    for edges, possible in ((cycle, True), (path, False)):
        require(graph_verifier(3, edges, "0000000"), "unconditional graph witness")
        completion = any(graph_verifier(3, edges, graph_word(order)) for order in permutations(range(3)))
        require(completion == possible, "tag-one graph completion")

    two_cycle = {(0, 1), (1, 0)}
    require(not graph_verifier(4, two_cycle, graph_word((0, 1, 0, 1))), "repeated graph vertex")

    malformed_edges = cycle | {(2, 3)}
    require(graph_verifier(3, malformed_edges, "0"), "malformed graph fallback")
    for invalid in ("", "1", "0000000", graph_word((0, 1, 2))):
        require(not graph_verifier(3, malformed_edges, invalid), "malformed graph requires one-bit zero")

    def seventh_floor(p):
        return rational_floor(1, 7, p)

    for n in range(1, 25):
        require(extreme(orbit(n, 2, 1, 7), 7) >= Fraction(4, 7), "easy arithmetic witness")
        require(accepts_base(n, 2, seventh_floor(precision(n))), "arithmetic witness acceptance")
        if n % 6 == 0:
            require(extreme(orbit(n, 3, 1, 7), 7) == Fraction(2, 7), "balanced orbit of 3")
            require(not enumerated_query("1" * n + "0" + padded(n, 3), seventh_floor), "no completion")

    for off_domain in ("", "1", "0", "101"):
        require(total_relation(off_domain, "", 2, seventh_floor), "valid total fallback")
        require(not total_relation(off_domain, "00", 2, seventh_floor), "fallback must be empty")
    require(total_relation("111111", padded(6, 2), 2, seventh_floor), "active total witness")
    require(not total_relation("111111", "", 2, seventh_floor), "no dummy on active branch")
    return "controls: easy witness, constrained completion, arithmetic and malformed graph fallbacks verified"


def check_restricted_solver():
    def no_digit_queries(_):
        raise ValueError("wide branch requested digits")

    shells = 0
    for n in (145, 160, 176, 193, 224):
        p = precision(n)
        floor = phi_floor(p)
        least_m = (15 * n) // 16 + 9
        for m in range(least_m, n):
            prefix = "0" * (n - m) + "1"
            lower, upper = prefix_interval(n, prefix)
            require((lower, upper) == (1 << m, (1 << (m + 1)) - 1), "shell codec")
            base = restricted_phi_completion(n, prefix, no_digit_queries)
            require(lower <= base <= upper and padded(n, base).startswith(prefix), "wide completion")
            require(16 * (m - 8) > 15 * n, "wide guard")
            for approximation in (floor, floor + 1):
                require(accepts_base(n, base, approximation), "wide surrogate under either rounding")
            shells += 1

    broad = restricted_phi_completion(160, "0", no_digit_queries)
    require(
        padded(160, broad).startswith("0") and accepts_base(160, broad, phi_floor(precision(160))),
        "prefix containing a shell",
    )
    require(restricted_phi_completion(8, padded(8, 6)) == 6, "accepted non-Lucas singleton")
    require(largest_lucas(6) < 6, "non-Lucas singleton control")
    require(restricted_phi_completion(8, padded(8, 2)) is None, "valid rejecting singleton")
    require(restricted_phi_completion(8, padded(8, 4)[:-2]) == 4, "narrow multiple-choice prefix")
    require(restricted_phi_completion(8, "11", no_digit_queries) is None, "no base inside cap")

    for n, prefix in ((144, "01"), (160, "0" * 81), (160, "0101")):
        try:
            restricted_phi_completion(n, prefix, no_digit_queries)
        except ValueError as error:
            require(str(error) == "prefix outside the restricted range", "incorrect stop reason")
        else:
            raise ValueError("failed to stop outside the proved range")

    return f"restricted phi solver: {shells} wide shells, narrow outcomes and scope stops verified"


def main():
    for check in (check_two_thresholds, check_prefix_queries, check_controls, check_restricted_solver):
        line = check()
        sys.stdout.buffer.write((line + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
