"""Exact prefix measurements and absolute Taylor-head checks for W1-LogB."""

import ast
import sys
from collections import Counter
from fractions import Fraction
from math import lcm
from pathlib import Path


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def audit():
    source = Path(__file__).read_bytes()
    forbidden = {"float", "complex", "eval", "exec", "__import__", "pow"}
    for node in ast.walk(ast.parse(source)):
        check(not isinstance(node, (ast.Assert, ast.Div, ast.Pow)), "inexact syntax")
        if isinstance(node, ast.Constant):
            check(type(node.value).__name__ not in forbidden, "inexact literal")
        if isinstance(node, (ast.Name, ast.Attribute)):
            name = node.id if isinstance(node, ast.Name) else node.attr
            check(name not in forbidden, "forbidden operation")


def powers(prime, cutoff):
    terms = set()
    power = prime
    while power <= cutoff:
        terms.add(power)
        power *= prime
    return terms


def add(left, right):
    return left[0] + right[0], left[1] + right[1]


def subtract(left, right):
    return left[0] - right[1], left[1] - right[0]


def scale(interval, multiplier):
    return interval[0] * multiplier, interval[1] * multiplier


def exact_rational(value, unit):
    numerator = value.numerator * unit
    return numerator // value.denominator, -((-numerator) // value.denominator)


def enclosures(bits, removed):
    unit = 1 << bits
    sums = Counter()
    counts = Counter()
    for k in range(1, bits + 1):
        term = (unit >> k) // k
        sums["Taylor"] += term
        for prime, indices in removed.items():
            if k in indices:
                sums[prime] += term
                counts[prime] += 1
        if k not in removed[3]:
            sums["peeled"] += term
            counts["peeled"] += 1
    counts["Taylor"] = bits
    bounds = {key: (value, value + counts[key] + 1) for key, value in sums.items()}
    # The first omitted odd power exceeds 2*unit. The geometric tail is <2 units.
    exponent, power, head, terms = 1, 3, 0, 0
    while power <= 2 * unit:
        head += (2 * unit) // (exponent * power)
        power *= 9
        exponent += 2
        terms += 1
    bounds["atanh"] = head, head + terms + 2
    lo = max(head, bounds["Taylor"][0])
    hi = min(bounds["atanh"][1], bounds["Taylor"][1])
    check(lo <= hi, "Taylor and atanh enclosures disjoint")
    bounds["x"] = lo, hi
    return bounds


def digit_stream(interval, bits, places):
    shift = bits - 2 * places
    lo, hi = (endpoint >> shift for endpoint in interval)
    check(lo == hi, "prefix meets an enclosure boundary")
    return tuple((lo >> (2 * j)) & 3 for j in reversed(range(places)))


def grid_discrepancy(digits, n):
    # All intervals on the 64-grid. n start positions need n+2 digits.
    counts = [0] * 64
    for a, b, c in zip(digits[:n], digits[1:], digits[2:]):
        counts[16 * a + 4 * b + c] += 1
    check(sum(counts) == n, "incomplete word coverage")
    excess, low, high = 0, 0, 0
    for count in counts:
        excess += 64 * count - n
        low = min(low, excess)
        high = max(high, excess)
    check(excess == 0, "unbalanced grid")
    return Fraction(high - low, 64 * n)


def digit(value):
    return (4 * value.numerator // value.denominator) % 4


def permutation_check():
    # Between consecutive multiples of 1/12 all four predictions are constant.
    for i in range(24):
        s = Fraction(i, 24)
        anchors = {digit(Fraction(j, 3) - s) for j in range(3)}
        mirror = digit(3 * s)
        missing = (mirror - 1) % 4 if i % 2 == 0 else mirror
        check(anchors | {missing} == set(range(4)), "four-digit partition")


def match_table(digits, predictors, clock, n):
    table = [[0] * 4 for _ in range(4)]
    for i in range(n):
        labels = [word[i] for word in predictors]
        check(len(set(labels)) == 4, "clock did not partition four digits")
        table[clock[i]][labels.index(digits[i])] += 1
    return table


def taylor_rows(n, digits, anchors, mirror):
    # Keep both shifted heads modulo four in the common denominator.
    limit = 2 * n
    denominator = 1
    for k in range(2, limit + 1):
        denominator = lcm(denominator, k)
    modulus = 4 * denominator
    core_indices = powers(3, limit)
    full, core = 0, 0
    certified, possible, actual = 0, 0, 0
    raw_counts = [0] * 4
    prior_residue = 0
    previous_counts = [0] * 4
    for k in range(1, limit + 1):
        atom = denominator // k
        full = (2 * full + atom) % modulus
        core = (2 * core + (atom if k in core_indices else 0)) % modulus
        if k % 2:
            continue
        index = k // 2 - 1
        a = (full - core) % modulus
        u = (3 * core % modulus) // denominator
        check(u == mirror[index], "Stoneham head digit changed")
        # 2^k = 4^(index+1) = 4 modulo 12 at even k >= 2.
        anchor_digits = [((4 * j * (denominator // 3) - core - 1) // denominator) % 4
                         for j in range(3)]
        check(anchor_digits == [word[index] for word in anchors], "anchor carry")
        raw, residue = divmod(a, denominator)
        labels = anchor_digits + [u]
        raw_counts[labels.index(raw)] += 1
        previous_counts[labels.index(4 * prior_residue // denominator)] += 1
        correction = atom
        if k - 1 not in core_indices:
            correction += 2 * (denominator // (k - 1))
        check((4 * prior_residue + correction) % modulus == a, "two-step Taylor identity")
        prior_residue = residue
        stable = (k + 1) * (denominator - residue) >= denominator
        options = {raw} if stable else {raw, (raw + 1) % 4}
        check(digits[index] in options, "Taylor carry enclosure failed")
        certified += stable and raw == u
        possible += u in options
        actual += digits[index] == u
    check(certified <= actual <= possible, "count enclosure failed")
    return (certified, actual, possible), raw_counts, previous_counts


def main():
    sys.stdout.reconfigure(newline="\n")
    audit()
    permutation_check()
    cutoffs = (256, 1024, 4096)
    places = max(cutoffs) + 2
    bits = 2 * places + 96
    unit = 1 << bits
    removed = {p: powers(p, bits) for p in (3, 5, 7)}
    bounds = enclosures(bits, removed)
    core = bounds[3]

    def stream(interval):
        return digit_stream(interval, bits, places)

    remainder = subtract(bounds["x"], core)
    words = {"R3": stream(remainder),
             "R35": stream(subtract(remainder, bounds[5])),
             "R357": stream(subtract(remainder, add(bounds[5], bounds[7])))}
    check(words["R3"] == stream(bounds["peeled"]), "whole-remainder disagreement")
    check(stream(bounds["x"]) == stream(bounds["Taylor"]), "Taylor prefix disagreement")
    check(stream(bounds["x"]) == stream(bounds["atanh"]), "atanh prefix disagreement")
    anchors = [stream(subtract(exact_rational(Fraction(j, 3), unit), core))
               for j in range(3)]
    mirror = stream(scale(core, 3))
    clock = stream(bounds[5])
    print("Finite certificate | base=4 shifts=0..N-1 grid=64")
    for n in cutoffs:
        for key, digits in words.items():
            histogram = [digits[:n].count(i) for i in range(4)]
            print(key, n, "digits", *histogram, "grid", grid_discrepancy(digits, n))
        table = match_table(words["R3"], anchors + [mirror], clock, n)
        columns = [sum(row[j] for row in table) for j in range(4)]
        print("anchor-0/1/2/mirror", n, *columns)
        if n == max(cutoffs):
            for j, row in enumerate(table):
                print("A5-digit", j, *row)
            totals, raw_counts, previous_counts = taylor_rows(n, words["R3"], anchors, mirror)
            print("Taylor guaranteed/actual/possible", n, *totals)
            print("Taylor raw anchor-0/1/2/mirror", n, *raw_counts)
            print("Taylor at 2n anchor-0/1/2/mirror", n, *previous_counts)

    control = stream(subtract(exact_rational(Fraction(2, 5), unit), core))
    for q, start, stop in ((9, 6, 11), (27, 15, 29), (81, 42, 83), (243, 126, 251)):
        hits = sum(words["R3"][i] == mirror[i] for i in range(start, stop))
        print("Phase54-window q/start/stop/hits", q, start, stop, hits)
    for j, predicted in enumerate(anchors):
        table = match_table(predicted, anchors + [mirror], clock, max(cutoffs))
        check(sum(row[j] for row in table) == max(cutoffs), "fixed origin control")
    table = match_table(control, anchors + [mirror], clock, max(cutoffs))
    print("2/5 anchor-0/1/2/mirror", *[sum(row[j] for row in table) for j in range(4)])
    print("PASS | 12 open cells and 12 endpoints; 3 fixed-origin controls")


if __name__ == "__main__":
    main()
