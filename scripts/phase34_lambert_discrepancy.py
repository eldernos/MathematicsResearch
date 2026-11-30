#!/usr/bin/env python3
"""Exact finite controls for the ordinary occupancy and signed marginal proofs."""

from fractions import Fraction as Q
from itertools import product
from collections import Counter


def ordinary_constants():
    width = 25
    weights = [min(2 * i + 1, 2 * (width - i) - 1, 20) for i in range(width)]
    mass = sum(weights)
    diagonal = sum(w * w for w in weights)
    assert (mass, diagonal) == (300, 4660)
    for shift in range(-2 * width, 2 * width + 1):
        lost = sum(w for i, w in enumerate(weights) if not 0 <= i + shift < width)
        assert lost <= shift * shift
    correlation = [sum(w * weights[i + h] for i, w in enumerate(weights)
                       if 0 <= i + h < width) for h in range(1 - width, width)]
    assert sum(correlation) == mass**2 and correlation[width - 1] == diagonal
    kept = 1 - Q(1, 1024) - Q(8, 2304) - Q(1, 10**6)
    assert Q(1, 2**24) + Q(1, 23 * 2**23) < Q(1, 10**6)
    # 7 < log(2304) < 8, using 8/3 < e < 3.
    assert 3**7 < 2304 < Q(8, 3)**8
    coverage = (kept * mass - 8)**2 / (2 * diagonal + Q(216, 215) * mass**2)
    raw = Q(669558, 10**6)
    rate = Q(71, 10000)
    assert (coverage - raw) / width > rate
    for length in range(1, 2 * width + 1):
        for r in range(1, width + 1):
            assert width * (min(length, r) + 1) >= (r + 1) * min(length, width)
    d = Q(127, 128)
    gaps = [(r + 1) * rate + d / 2**(r + 2) for r in range(3, 7)] + [8 * rate]
    gap = min(gaps)
    assert gap == 6 * rate + d / 128 and gap < d / 16 and gap < Q(1, 8)
    assert 1 - gap < Q(94965, 100000)
    inner = Q(9907, 10000)**2 / (Q(2, 18) + Q(216, 215))
    assert (inner - raw) / 44 > Q(477, 100000)
    return coverage, rate, 1 - gap


def cyclic_frequency(period, word):
    repeated = period * (1 + (len(word) + len(period) - 1) // len(period))
    return Q(sum(repeated.startswith(word, i) for i in range(len(period))), len(period))


def check_transport():
    """Match witnesses by starts and by sources on a small actual divisor stream."""
    weights = [min(2 * i + 1, 49 - 2 * i, 20) for i in range(25)]
    sources = []
    # Fixed toy prime band (3,11] makes all three displacement pieces visible.
    for n in range(8, 801):
        rest = n
        factors = {}
        for p in range(2, n + 1):
            if rest == 1:
                break
            while rest % p == 0:
                factors[p] = factors.get(p, 0) + 1
                rest //= p
        if any(e > 1 for p, e in factors.items() if p > 3):
            continue
        small = sum(((e + 1) & -(e + 1)).bit_length() - 1
                    for p, e in factors.items() if p <= 3)
        middle = sum(3 < p <= 11 for p in factors)
        omitted = sum(p > 11 for p in factors)
        proxy = 2 * n - small - middle - 1
        divisor_count = sum(n % d == 0 for d in range(1, n + 1))
        true = 2 * n - ((divisor_count & -divisor_count).bit_length() - 1)
        assert true - proxy == 1 - omitted
        sources.append((proxy, true))
    lower = sum(sum(weights) - (true - proxy)**2 for proxy, true in sources)
    first = second = occupied = 0
    for j in range(min(q for q, _ in sources) - 25, max(q for q, _ in sources)):
        hits = [(weights[q - j - 1], true) for q, true in sources if 1 <= q - j <= 25]
        matched = sum(w for w, true in hits if 1 <= true - j <= 25)
        first += matched
        second += sum(w for w, _ in hits)**2
        occupied += bool(matched)
    assert lower <= first and first**2 <= occupied * second
    return len(sources)


def signed_constraints():
    periods = ("0001", "1110")
    theta = Q(63, 100)
    for bits in product("01", repeat=3):
        word = "".join(bits)
        assert sum(cyclic_frequency(p, word) for p in periods) / 2 == Q(1, 8)
    for length in (4, 8):
        assert all(cyclic_frequency(p, "0" * length) == 0 for p in periods)
    orbit = [Q(int(p[i:] + p[:i], 2), 15) for p in periods for i in range(4)]
    assert sum(Q(1, 6) <= u < Q(5, 6) for u in orbit) == 4
    weight = theta / 3 + (1 - theta) / 4
    assert weight == Q(121, 400) < Q(908174, 3 * 10**6)
    assert (1 - theta) / 6 > Q(11477, 187500)
    assert Q(3, 4) * Q(2, 9) == Q(1, 6)
    assert Q(3, 4) * Q(1, 9) == Q(1, 12)
    return weight


def sign_counts(bits=15):
    # Independent integer table of (minimum weight, fewest minuses at that weight).
    values = [(0, 0), (1, 0)]
    for n in range(2, 2**bits + 1):
        half = n // 2
        total, negative = values[half]
        if n % 2:
            up_total, up_negative = values[half + 1]
            values.append(min((total + 1, negative), (up_total + 1, up_negative + 1)))
        else:
            values.append((total, negative))
    states = Counter({(1, 0): 1})
    totals = negatives = 0
    for length in range(1, bits + 1):
        dest = Counter()
        totals *= 2
        negatives *= 2
        for (family, height), count in states.items():
            if family == 1:
                on_zero, on_one = (1, 0), (0, 0)
            elif family == 0:
                on_zero, on_one = (1, 0), (-1, height)
            else:
                on_zero, on_one = (0, height + 1), (-1, -1)
            dest[on_zero] += count
            dest[on_one] += count
            totals += count * (family >= 0)
            negatives += count * (height + 1) * (family == -1)
        states = dest
        assert sum(t for t, _ in values[:2**length]) == totals
        assert sum(b for _, b in values[:2**length]) == negatives
    # Geometric stationary tail on nonnegative C heights.
    assert Q(1, 8) / (1 - Q(1, 4)) + Q(1, 6) == Q(1, 3)
    assert Q(1, 16) / (1 - Q(1, 4))**2 == Q(1, 9)
    return 2**bits


def signed_octits(count=240):
    # Independent floor enclosure at fixed output precision.
    # Rounding down each term costs < 1 unit at the working precision.
    scale = 8**(count + 32)
    lo = sum(scale // (8**j + 1) for j in range(1, count + 33))
    hi = lo + count + 33  # last tail < one working unit
    assert lo // 8**32 == (hi - 1) // 8**32
    prefix = lo // 8**32
    partial = Q(0)
    resolved = 0
    for m in range(count):
        z = 8**(m + 1) * partial + Q(8, 7)
        lower = z - Q(8, 63 * 8**m)
        reduced = sum(((-1)**(m // j) * Q(8**(m % j), 8**j + 1)
                       for j in range(1, m + 1)), Q(1, 7))
        guess = int((reduced % 1) * 8)
        assert z.denominator % 7 == 0 and guess == (z // 1) % 8
        if lower // 1 == z // 1:
            resolved += 1
            assert guess == (prefix >> (3 * (count - 1 - m))) % 8
        partial += Q(1, 8**(m + 1) + 1)
    return resolved, count


if __name__ == "__main__":
    occupied, transition, discrepancy = ordinary_constants()
    print("Width-25 occupancy lower bound", occupied)
    print("Lower frequency of each binary transition", transition)
    print("Binary upper discrepancy bound", discrepancy)
    print("Sources in finite window-transport control", check_transport())
    print("Three-normal model signed weight", signed_constraints())
    print("Largest uniform block list checked for sign counts", sign_counts())
    print("Resolved signed octits and attempted octits", *signed_octits())
