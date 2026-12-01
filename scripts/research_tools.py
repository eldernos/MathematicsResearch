#!/usr/bin/env python3
"""Finite digit, stationary law, frontier, and carry tools (Python 3.11+)."""

import argparse
from collections import Counter, defaultdict
from fractions import Fraction
import json
from math import isqrt, log2
from pathlib import Path
import re

from phase29_constraint_synthesis import shift_polytope, verify_lp_infeasible, verify_lp_optimal


DIGITS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def integer(value, low, high, label):
    if type(value) is not int or not low <= value <= high:
        raise ValueError(f"{label} must be an integer in [{low}, {high}]")
    return value


def rational(value):
    if type(value) is int and abs(value) < 10**128:
        return Fraction(value)
    if isinstance(value, str) and len(value) <= 128 and re.fullmatch(r"[+-]?[0-9]+(?:/[0-9]+)?", value):
        return Fraction(value)
    raise ValueError("use an integer or a rational string such as '2/3'")


def load_json(path):
    with Path(path).open("rb") as file:
        data = file.read(2_000_001)
    if len(data) > 2_000_000:
        raise ValueError("the input file exceeds 2 MB")
    return json.loads(data)


def word_text(word):
    return "".join(DIGITS[digit] for digit in word)


def extreme_discrepancy(points):
    """Range of the empirical CDF minus the identity, including jump limits."""
    low = high = Fraction(0)
    for index, point in enumerate(sorted(points)):
        low = min(low, Fraction(index, len(points)) - point)
        high = max(high, Fraction(index + 1, len(points)) - point)
    return high - low


def analyze_digits(sequence, radix, width, orbit_precision):
    integer(radix, 2, len(DIGITS), "radix")
    if not sequence or len(sequence) > 100_000 or set(sequence) - set(DIGITS[:radix]):
        raise ValueError("give 1–100,000 uppercase radix digits with no separators")
    width = min(2, len(sequence)) if width is None else integer(width, 1, min(32, len(sequence)), "word width")
    result = {"scope": "Finite sample", "radix": radix, "digits": len(sequence), "words": {}}
    for length in sorted({1, min(2, len(sequence)), width}):
        starts = len(sequence) - length + 1
        counts = Counter(sequence[index:index + length] for index in range(starts))
        result["words"][length] = {
            "starts": starts,
            "counts": dict(sorted(counts.items())),
            "frequencies": {word: Fraction(counts[word], starts) for word in sorted(counts)},
            "collision_probability": Fraction(sum(count**2 for count in counts.values()), starts**2),
            "shannon_entropy_bits_approx": -sum(
                count / starts * log2(count / starts) for count in counts.values()
            ),
        }
    if orbit_precision is not None:
        precision = integer(orbit_precision, 1, min(256, len(sequence)), "orbit precision")
        denominator = radix**precision
        count = len(sequence) - precision + 1
        suffix = int(sequence[:precision], radix)
        points = [Fraction(suffix, denominator)]
        for digit in sequence[precision:]:
            suffix = (radix * suffix + DIGITS.index(digit)) % denominator
            points.append(Fraction(suffix, denominator))
        discrepancy = extreme_discrepancy(points)
        error = Fraction(2, denominator)
        result["orbit"] = {
            "points": count,
            "digits_per_point": precision,
            "truncated_extreme_discrepancy": discrepancy,
            "true_extreme_discrepancy_bounds": [max(0, discrepancy - error), min(1, discrepancy + error)],
        }
    return result


def verify_stationary(record):
    if not isinstance(record, dict):
        raise ValueError("a stationary certificate is a JSON object")
    radix = integer(record["radix"], 2, 16, "radix")
    width = integer(record["width"], 1, 8, "word width")
    if radix**width > 256:
        raise ValueError("the stationary law may have at most 256 word variables")
    words, _, eq_rows, eq_rhs = shift_polytope(radix, width)
    labels = [word_text(word) for word in words]
    positions = {word: index for index, word in enumerate(labels)}
    bounds = record.get("bounds", [])
    if not isinstance(bounds, list) or len(bounds) > 128:
        raise ValueError("supply at most 128 cylinder bounds")
    ge_rows, ge_rhs = [], []
    for bound in bounds:
        if not isinstance(bound, dict):
            raise ValueError("each cylinder bound is a JSON object")
        pattern = bound["word"]
        if not 1 <= len(pattern) <= width or set(pattern) - set(DIGITS[:radix]):
            raise ValueError(f"invalid cylinder {pattern!r}")
        fields = {"lower", "upper"}.intersection(bound)
        if len(fields) != 1:
            raise ValueError("each bound requires exactly one of lower or upper")
        field = fields.pop()
        value = rational(bound[field])
        if not 0 <= value <= 1:
            raise ValueError("a frequency bound must be in [0, 1]")
        sign = 1 if field == "lower" else -1
        ge_rows.append([sign * word.startswith(pattern) for word in labels])
        ge_rhs.append(sign * value)

    claim = record.get("claim", {"type": "feasible"})
    if not isinstance(claim, dict):
        raise ValueError("the claim is a JSON object")
    kind = claim["type"]
    if kind not in {"feasible", "minimum", "infeasible"}:
        raise ValueError("claim type must be feasible, minimum, or infeasible")
    if kind == "feasible":
        eq_multipliers = [0] * len(eq_rows)
        ge_multipliers = [0] * len(ge_rows)
    else:
        eq_multipliers = [rational(value) for value in claim["equalities"]]
        ge_multipliers = [rational(value) for value in claim["inequalities"]]
        if len(eq_multipliers) != len(eq_rows) or len(ge_multipliers) != len(ge_rows):
            raise ValueError(f"expected {len(eq_rows)} equality and {len(ge_rows)} inequality multipliers")

    result = {"scope": "Exact stationary finite-law certificate", "claim": kind, "variables": len(words)}
    if kind == "infeasible":
        result["contradiction"] = verify_lp_infeasible(
            eq_rows, eq_rhs, ge_rows, ge_rhs, eq_multipliers, ge_multipliers, "stationary input"
        )
        return result

    law = record["law"]
    if not isinstance(law, dict):
        raise ValueError("the law maps words to masses in a JSON object")
    if set(law) - positions.keys():
        raise ValueError("law contains a word outside the chosen radix and width")
    mass = [rational(law.get(word, 0)) for word in labels]
    objective = [0] * len(words)
    value = Fraction(0)
    if kind == "minimum":
        pattern = claim["word"]
        if not 1 <= len(pattern) <= width or set(pattern) - set(DIGITS[:radix]):
            raise ValueError(f"invalid objective cylinder {pattern!r}")
        objective = [int(word.startswith(pattern)) for word in labels]
        value = rational(claim["value"])
        result.update(word=pattern, minimum=value)
    verify_lp_optimal(
        eq_rows, eq_rhs, ge_rows, ge_rhs, objective, value, mass, eq_multipliers, ge_multipliers,
        "stationary input",
    )
    return result


def frontier_example(name, levels):
    if name == "ln2":
        partial = Fraction(1, 2)
        approximants = []
        for level in range(levels):
            term = level + 2
            partial += Fraction(1, term * 2**term)
            approximants.append(partial)
        return approximants
    if name == "cycle":
        return [Fraction(1, 3)] * levels
    prefix = "".join(format(number, "b") for number in range(1, levels + 2))
    return [Fraction(int(prefix[:level + 1], 2), 2**(level + 1)) for level in range(levels)]


def analyze_frontier(approximants, radix, word_width):
    integer(radix, 2, len(DIGITS), "radix")
    integer(len(approximants), 2, 256, "number of approximations")
    integer(word_width, 1, min(32, len(approximants) - 1), "word width")
    if any(left > right for left, right in zip(approximants, approximants[1:])):
        raise ValueError("the lower approximations must be nondecreasing")
    lower = max(approximants)
    upper = min(value + Fraction(1, radix**(level + 1)) for level, value in enumerate(approximants))
    if upper < lower:
        raise ValueError("the closed enclosures have empty intersection")

    rows = []
    previous_raw = None
    for level, value in enumerate(approximants):
        scale = radix**level
        raw = (scale * value).__floor__()
        first, last = (scale * lower).__floor__(), (scale * upper).__floor__()
        row = {"level": level, "scaled_residual_bounds": [scale * (lower - value), scale * (upper - value)],
               "prefix_corrections": list(range(first - raw, last - raw + 1))}
        if previous_raw is not None:
            row["innovation"] = raw - radix * previous_raw
        if level >= word_width:
            modulus = radix**word_width
            words = [radix_word(prefix % modulus, radix, word_width) for prefix in range(first, last + 1)]
            row["allowed_words"] = words
            row["forced_word"] = words[0] if len(words) == 1 else None
        rows.append(row)
        previous_raw = raw
    return {"scope": "Closed finite enclosures under the supplied lower-error hypothesis",
            "radix": radix, "interval": [lower, upper], "levels": rows}


def radix_word(value, radix, width):
    digits = []
    for _ in range(width):
        value, digit = divmod(value, radix)
        digits.append(DIGITS[digit])
    return "".join(reversed(digits))


def arrival_example(kind, length):
    coefficients = [0] * length
    for divisor in range(1, length + 1):
        if kind == "squarefree" and any(divisor % (factor * factor) == 0
                                        for factor in range(2, isqrt(divisor) + 1)):
            continue
        for index in range(divisor - 1, length, divisor):
            coefficients[index] += 1
    return coefficients


def analyze_arrivals(coefficients, radix, stretch):
    integer(radix, 2, len(DIGITS), "radix")
    integer(stretch, 1, 32, "stretch")
    length = integer(len(coefficients), 1, 512, "number of coefficients")
    rightmost = length * stretch
    if rightmost > 2048:
        raise ValueError("the coefficient count times stretch may not exceed 2048")
    arrivals = defaultdict(list)
    direct = 0
    for source, coefficient in enumerate(coefficients, 1):
        integer(coefficient, 0, 10**32 - 1, "coefficient")
        direct += coefficient * radix**(rightmost - source * stretch)
        column = source * stretch
        while coefficient:
            coefficient, digit = divmod(coefficient, radix)
            if digit:
                arrivals[column].append([source, digit])
            column -= 1

    leftmost = min(1, min(arrivals, default=1))
    carry = 0
    rows = []
    reconstructed = 0
    for column in range(rightmost, leftmost - 1, -1):
        sources = arrivals.get(column, [])
        raw = sum(digit for _, digit in sources)
        outgoing, digit = divmod(raw + carry, radix)
        if raw or carry:
            rows.append({"column": column, "arrivals": sources, "raw_mass": raw,
                         "carry_in": carry, "digit": digit, "carry_out": outgoing})
        reconstructed += digit * radix**(rightmost - column)
        carry = outgoing
    reconstructed += carry * radix**(rightmost - leftmost + 1)
    if reconstructed != direct:
        raise ArithmeticError("carry conservation failed")
    integer_part, fraction_digits = divmod(reconstructed, radix**rightmost)
    return {"scope": "Finite nonnegative coefficient array", "radix": radix, "stretch": stretch,
            "columns": rows, "coincident_columns": sorted(i for i, sources in arrivals.items() if len(sources) > 1),
            "integer_part_decimal": str(integer_part), "fraction_digits": radix_word(fraction_digits, radix, rightmost),
            "exact_sum": Fraction(reconstructed, radix**rightmost), "mass_conserved": True}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    digits = commands.add_parser("digits", help="measure a finite digit string")
    digits.add_argument("sequence")
    digits.add_argument("--radix", type=int, default=2)
    digits.add_argument("--width", type=int)
    digits.add_argument("--orbit-precision", type=int)
    stationary = commands.add_parser("stationary", help="verify a rational finite-law certificate")
    stationary.add_argument("input", type=Path)
    frontier = commands.add_parser("frontier", help="analyze monotone rational enclosures")
    inputs = frontier.add_mutually_exclusive_group(required=True)
    inputs.add_argument("--input", type=Path)
    inputs.add_argument("--example", choices=["ln2", "cycle", "champernowne"])
    frontier.add_argument("--levels", type=int, default=8)
    frontier.add_argument("--radix", type=int, default=2)
    frontier.add_argument("--width", type=int, default=2)
    arrivals = commands.add_parser("arrivals", help="complete finite coefficients by column carries")
    inputs = arrivals.add_mutually_exclusive_group(required=True)
    inputs.add_argument("--input", type=Path)
    inputs.add_argument("--example", choices=["ordinary", "squarefree"])
    arrivals.add_argument("--length", type=int, default=12)
    arrivals.add_argument("--radix", type=int, default=2)
    arrivals.add_argument("--stretch", type=int, default=1)
    args = parser.parse_args(argv)

    try:
        if args.command == "digits":
            result = analyze_digits(args.sequence, args.radix, args.width, args.orbit_precision)
        elif args.command == "stationary":
            result = verify_stationary(load_json(args.input))
        elif args.command == "frontier":
            if args.example and args.radix != 2:
                raise ValueError("built-in frontiers use binary")
            if args.input:
                values = load_json(args.input)
                if not isinstance(values, list):
                    raise ValueError("frontier input is a JSON array of rational numbers")
                integer(len(values), 2, 256, "number of approximations")
                approximants = [rational(value) for value in values]
            else:
                approximants = frontier_example(args.example, integer(args.levels, 2, 256, "levels"))
            result = analyze_frontier(approximants, args.radix, args.width)
        else:
            coefficients = (load_json(args.input) if args.input else
                            arrival_example(args.example, integer(args.length, 1, 512, "length")))
            if not isinstance(coefficients, list):
                raise ValueError("arrivals input is a JSON array of nonnegative integers")
            result = analyze_arrivals(coefficients, args.radix, args.stretch)
        print(json.dumps(result, default=str, indent=2))
    except (AssertionError, OSError, TypeError, ValueError, KeyError, ZeroDivisionError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
