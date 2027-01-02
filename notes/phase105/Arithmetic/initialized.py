"""Replay the specified initialized windows with exact rational arithmetic."""

from fractions import Fraction
from math import lcm


J = (Fraction(1, 32), Fraction(7, 32))
REFLECTED = (1 - J[1], 1 - J[0])
SLOTS = ((1, 4), (4, -2), (5, -1), (6, -1))


def require(condition, label):
    if not condition:
        raise ValueError(label)


def power2(exponent):
    if exponent >= 0:
        return Fraction(1 << exponent)
    return Fraction(1, 1 << -exponent)


def floor(value):
    return value.numerator // value.denominator


def nearest(value):
    return floor(value + Fraction(1, 2))


def distance(value):
    return abs(value - nearest(value))


def add(first, second):
    return first[0] + second[0], first[1] + second[1]


def subtract(first, second):
    return first[0] - second[1], first[1] - second[0]


def scale(interval, factor):
    endpoints = (factor * interval[0], factor * interval[1])
    return min(endpoints), max(endpoints)


def intersect(first, second):
    overlap = max(first[0], second[0]), min(first[1], second[1])
    require(overlap[0] <= overlap[1], "independent enclosures disagree")
    return overlap


def contains(interval, cell):
    whole = floor(interval[0])
    return whole + cell[0] <= interval[0] <= interval[1] <= whole + cell[1]


def disjoint(interval, cell):
    first = floor(interval[0])
    last = floor(interval[1])
    return all(
        interval[1] < whole + cell[0] or interval[0] > whole + cell[1]
        for whole in range(first, last + 1)
    )


def classified(triple):
    for label, cell in (("+", J), ("-", REFLECTED)):
        if all(contains(interval, cell) for interval in triple):
            return label
    require(
        all(any(disjoint(interval, cell) for interval in triple)
            for cell in (J, REFLECTED)),
        "uncertain joint cell",
    )
    return "."


def log_terms(cutoff):
    return [(m, m, 1) for m in range(1, cutoff + 1)]


def bbp_terms(last_row):
    return [
        (4 * row, 8 * row + slot, coefficient)
        for row in range(last_row + 1)
        for slot, coefficient in SLOTS
    ]


def ledger(terms, start):
    active = [(k, d, c) for k, d, c in terms if k <= start]
    denominator = lcm(*(d for _, d, _ in active))
    numerator = sum(c * (denominator // d) * (1 << (start - k))
                    for k, d, c in active)
    return Fraction(numerator, denominator)


def direct(terms, start):
    return sum((c * power2(start - k) / d for k, d, c in terms), Fraction())


def replay_head(terms, start):
    state = Fraction()
    for k in range(start + 1):
        state = 2 * state + sum((Fraction(c, d) for t, d, c in terms if t == k),
                                Fraction())
    return state


def split(terms, first, second):
    return (
        [term for term in terms if term[1] in first],
        [term for term in terms if term[1] in second],
        [term for term in terms if term[1] not in first | second],
    )


def common_replay(parts, start, errors, absolute_total):
    series_boxes = []
    for part in parts:
        head = ledger(part, start)
        require(head == replay_head(part, start), "incoming numerator")
        inserted_tail = direct([term for term in part if term[0] > start], start)
        partial = direct(part, start)
        require(head + inserted_tail == partial, "head and tail partition")
        series_boxes.append(add((partial, partial), errors))
    whole_box = add(add(series_boxes[0], series_boxes[1]), series_boxes[2])
    intersect(whole_box, absolute_total)
    remainder = subtract(subtract(absolute_total, series_boxes[0]), series_boxes[1])
    intersect(remainder, series_boxes[2])
    separate_boxes = [series_boxes[0], series_boxes[1], remainder]
    label = classified(series_boxes)
    require(label == classified(separate_boxes), "independent cell verdict")
    return label, series_boxes


def log_bounds(cutoff):
    partial = direct(log_terms(cutoff), 0)
    return partial, partial + power2(-cutoff) / (cutoff + 1)


def atanh_bounds(terms):
    partial = sum(Fraction(2, j * 3**j) for j in range(1, 2 * terms, 2))
    first = 2 * terms + 1
    return partial, partial + Fraction(9, 4 * first * 3**first)


def arctan_bounds(inv, terms):
    partial = sum(Fraction((-1)**j, (2 * j + 1) * inv**(2 * j + 1))
                  for j in range(terms))
    following = partial + Fraction((-1)**terms, (2 * terms + 1) * inv**(2 * terms + 1))
    return min(partial, following), max(partial, following)


def machin_bounds():
    return subtract(scale(arctan_bounds(5, 16), 16),
                    scale(arctan_bounds(239, 6), 4))


def log_cell():
    # The third disjoint pair starts at 6 and 7, with ray primes 13 and 17.
    start, cutoff = 5, 32
    parts = split(log_terms(cutoff), {6}, {7})
    require(6 * 13 > cutoff and 7 * 17 > cutoff, "log ray membership")
    error = power2(start - cutoff) / (cutoff + 1)
    total = scale(atanh_bounds(24), power2(start))
    label, boxes = common_replay(parts, start, (0, error), total)
    require(label == "+", "literal log cell")
    require(direct(parts[0], start) == Fraction(1, 12), "log first ray")
    require(direct(parts[1], start) == Fraction(1, 28), "log second ray")
    frozen = Fraction(11, 16)
    require(floor(total[0] / 2) == floor(total[1] / 2) == 11, "frozen prefix")
    frozen_shift = (frozen * power2(start),) * 2
    first_two = add(boxes[0], boxes[1])
    require(classified([boxes[0], boxes[1], subtract(frozen_shift, first_two)]) == ".",
            "frozen total must lose the hit")
    print("ln 2, pair 3, n=5: positive cell by Taylor and atanh; 4-bit dyadic control misses")


def signed_bbp():
    # Pair 4 starts at 13 and 14, with ray primes 137 and 193.
    cutoff = 8
    require(13 * 137 > 8 * cutoff + 6 and 14 * 193 > 8 * cutoff + 6,
            "BBP ray membership")
    parts = split(bbp_terms(cutoff), {13}, {14})
    reference = machin_bounds()
    labels = []
    for s in (0, 1, 2, 3):
        start = 4 + s
        error = 4 * power2(start - 4 * cutoff) / (15 * (8 * (cutoff + 1) + 1))
        total = scale(reference, power2(start))
        label, boxes = common_replay(parts, start, (-error, error), total)
        labels.append(label)
        if s == 1:
            require(ledger(parts[0], start) == -Fraction(2, 13), "BBP slot 5")
            require(ledger(parts[1], start) == -Fraction(1, 7), "BBP slot 6")
            unsigned = scale(boxes[0], -1), scale(boxes[1], -1)
            wrong = subtract(subtract(total, unsigned[0]), unsigned[1])
            require(classified([*unsigned, wrong]) == ".", "unsigned BBP falsely hits")
    require(labels == [".", "-", ".", "."], "BBP sign or offset fixture")
    print("pi, pair 4, n=4..7: .-.. by signed BBP and Machin; unsigned and offset 0 miss")


def round_interval(interval):
    lower, upper = map(nearest, interval)
    require(lower == upper, "indeterminate rounded integer")
    return lower


def prime_grid():
    terms = log_terms(31)
    taylor, atanh = log_bounds(80), atanh_bounds(40)
    actual = intersect(taylor, atanh)
    cuts = ((10, 5, 2), (14, 7, 2), (15, 5, 3), (21, 7, 3))
    shifts = {}
    for start, denominator in ((8, 24), (16, 20592)):
        permitted = lcm(*range(1, start + 1))
        require(permitted == denominator * 5 * 7, "reset lattice")
        scale_q = denominator * power2(start)
        rounded = round_interval(scale(taylor, scale_q))
        require(rounded == round_interval(scale(atanh, scale_q)), "reset seed")
        shifts[start] = Fraction(-rounded % denominator, denominator)
    require(distance(2**8 * shifts[8] - shifts[16]) > 0, "independent reset seam")

    for n, prime, j in cuts:
        head = ledger(terms, n)
        require(head == replay_head(terms, n), "true prime-grid head")
        early = ledger(terms, j)
        start = 8 if n < 16 else 16
        shifted = head + power2(n - start) * shifts[start]
        residues = [(value.numerator * pow(value.denominator, -1, prime)) % prime
                    for value in (prime * head, prime * shifted, early)]
        require(residues[0] == residues[1] == residues[2], "prime-grid residue")

    delta, q = J[0] * 3, 24
    target = scale(actual, q * power2(8))
    # Here the nearest integer is strictly above both endpoints.
    k = round_interval(target)
    lo, hi = k - target[1], k - target[0]
    require(delta * q / 8 < lo <= hi < delta * q / 4, "one-start threshold")
    for offset in (0, 1, 2, 3):
        lifted = add(scale(actual, power2(8 + offset)),
                     (shifts[8] * power2(offset),) * 2)
        if offset < 3:
            require(all(distance(endpoint) < delta for endpoint in lifted)
                    and round_interval(lifted) == nearest(lifted[0]),
                    "three-cut relaxed orbit")
        else:
            require(round_interval(lifted) == nearest(lifted[0])
                    and (lifted[1] < nearest(lifted[0]) - delta
                         or lifted[0] > nearest(lifted[0]) + delta),
                    "fourth-cut relaxed orbit")
    print("ln 2, M=4: 4 initialized cuts, 2 reset grids preserve residues; join fails")
    print("ln 2, Q=24: one rational start can stay within 3/32 for 3 consecutive cuts, never 4")


if __name__ == "__main__":
    log_cell()
    signed_bbp()
    prime_grid()
