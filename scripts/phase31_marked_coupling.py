#!/usr/bin/env python3
"""Exact checks for notes/phase31/marked-coupling.md (standard library only)."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import floor, gcd

from phase29_constraint_synthesis import shift_polytope, simplex_min, verify_lp_optimal
from phase29_convergence_dynamics_probe import terms
from phase30_coupled_frontiers import fixed_paths, shifted_lower, two_stride


def check(condition, *context):
    if not condition:
        raise AssertionError(context)


def periodic_words(pattern, length):
    return [tuple(int(pattern[(i + j) % len(pattern)]) for j in range(length))
            for i in range(len(pattern))]


def periodic_mass(pattern, words):
    counts = Counter(periodic_words(pattern, len(words[0])))
    return [F(counts[w], len(pattern)) for w in words]


def marked_dual():
    words, _, equalities, rhs = shift_polytope(2, 3)
    a = [int(w[:2] == (0, 1)) for w in words]
    b = [-int(w[:2] == (1, 1)) for w in words]
    target = [int(w == (0, 1, 0)) for w in words]
    rows, bounds = [a, b], [F(1, 3), -F(1, 6)]
    # GF-76's omitted 11 balance is minus the sum of the other three.
    verify_lp_optimal(equalities, rhs, rows, bounds, target, F(1, 6),
                      periodic_mass("001011", words), [0, 1, 1, 1], [1, 1],
                      "explicit early-bin dual and primal")
    for pattern, row, bound in [("011", a, bounds[0]), ("000011", b, bounds[1])]:
        verify_lp_optimal(equalities, rhs, [row], [bound], target, 0,
                          periodic_mass(pattern, words), [0] * 4, [0], pattern)

    data = [(F(3, 4), "011"), (F(1, 6), "0111"), (F(1, 12), "0")]
    unmarked = [sum(weight * mass for (weight, _), mass in zip(data, values))
                for values in zip(*(periodic_mass(pattern, words) for _, pattern in data))]
    erased_bounds = [F(7, 24), -F(1, 3)]
    check([sum(c * p for c, p in zip(row, unmarked)) for row in rows] == erased_bounds)
    verify_lp_optimal(equalities, rhs, rows, erased_bounds, target, 0,
                      unmarked, [0] * 4, [0, 0], "erased marks")

    # A single disjoint-bin LP with masses normalized by the full block.
    size = len(words)
    eqs = [row + [0] * size for row in equalities]
    eqs += [[0] * size + row for row in equalities]
    b_eq = [F(1, 2), 0, 0, 0] * 2
    ge = [row + [0] * size for row in rows]
    b_ge = [x / 2 for x in bounds]
    objective = target * 2
    answer = simplex_min(eqs, b_eq, ge, b_ge, objective)
    status, value, primal, u, y = answer
    check(status == "optimal" and value == F(1, 12), "marked objective", answer)
    verify_lp_optimal(eqs, b_eq, ge, b_ge, objective, value, primal, u, y, "two bins")

    # The aligned finite-word identity includes the entering and leaving 11s.
    for stream in product((0, 1), repeat=9):
        for lo, hi in ((0, 7), (1, 4), (4, 7), (3, 3)):
            triples = Counter(stream[n:n+3] for n in range(lo, hi))
            potential = int(stream[lo:lo+2] == (1, 1)) - int(stream[hi:hi+2] == (1, 1))
            check(sum(value * triples[w] for value, w in zip(target, words)) ==
                  sum((left + right) * triples[w] for left, right, w in zip(a, b, words))
                  + triples[(1, 1, 1)] + potential, "endpoint telescoping")
    print("GF-76 minima: early joint 1/6, separate 0/0, erased 0, two bins 1/12")


def repeated_bits(pattern, length):
    width = len(pattern)
    copies, tail = divmod(length, width)
    word = int(pattern, 2)
    repeated = word * ((1 << (width * copies)) - 1) // ((1 << width) - 1)
    return (repeated << tail) + (word >> (width - tail))


def arithmetic_controls():
    for block in (64, 128, 256, 512):
        for first in ("001011", "011", "000011"):
            parts = [(first, block // 2), ("0111", block // 2)]
            integer = 0
            for pattern, length in parts:
                integer = (integer << length) + repeated_bits(pattern, length)
            start = 0
            for pattern, length in parts:
                counts = Counter()
                denominator = (1 << len(pattern)) - 1
                residue = int(pattern, 2)
                for i in range(length - 12):
                    phase = F(residue, denominator)
                    scaled = F(integer, 1 << (block - start - i))
                    check(abs(scaled % 1 - phase) < F(1, 1 << 12), "geometric prefix")
                    # Translated rational prefix comparisons, disjoint coarse bands.
                    ca = floor(scaled - F(1, 4)) - floor(scaled - F(1, 2))
                    cb = floor(scaled - F(3, 4)) - floor(scaled - F(4095, 4096))
                    check(ca == int(F(1, 4) <= phase < F(1, 2)), "band 01")
                    check(cb == int(F(3, 4) <= phase < 1), "band 11")
                    counts[ca, cb] += 1
                    residue = 2 * residue % denominator
                for j, word in enumerate(((0, 1), (1, 1))):
                    total = sum(k[j] * count for k, count in counts.items())
                    expected = F(periodic_words(pattern, 2).count(word), len(pattern))
                    check(abs(total - (length - 12) * expected) < len(pattern), "band rate")
                start += length
    print("geometric realizations: exact coarse bands on four cutoffs, for all three controls")


def sharp_prefix_and_staggered_probes():
    for block in (64, 128, 256, 512):
        first_cut = block // 4
        second_cut = block // 3
        early_end = block // 2
        first = "011" * block
        last = "01" * block
        early = first[:first_cut] + "0" * (second_cut - first_cut)
        early += last[:early_end - second_cut]
        digits = early + "0111" * block
        target = [int(digits[i:i+3] == "010") for i in range(early_end)]
        coarse_a = sum(digits[i:i+2] == "01" for i in range(early_end))
        coarse_b = sum(digits[i:i+2] == "11" for i in range(early_end))
        check(abs(coarse_a - F(block, 6)) <= 3 and abs(coarse_b - F(block, 12)) <= 3,
              "sharp all-prefix hypotheses")
        check(sum(target[:second_cut]) <= 2 and abs(sum(target) - F(block, 12)) <= 3,
              "sharp all-prefix count")
    for pattern, expected in (("001", (1, 0)), ("011", (0, 1))):
        residue = int(pattern, 2)
        phases = [F(residue * 2**i % 7, 7) for i in range(3)]
        hits = tuple(sum(a <= p < b for p in phases)
                     for a, b in ((F(1, 4), F(3, 8)), (F(5, 8), F(3, 4))))
        check(hits == expected, "staggered arithmetic probes")
    print("sharp clipped-prefix and staggered-probe controls verified")


def overlap_and_atoms():
    for block in range(2, 34):
        for lo in range(7, 14):
            a = F(lo, 7)
            b = min(F(2), a + F(5, 11))
            sites = [n for n in range(block, 2 * block) if a <= F(n, block) < b]
            check(abs(len(sites) - block * (b - a)) < 1, "clock bin rounding")
    for numerator in range(64):
        phase = F(numerator, 64)
        frontiers = [F(i, 16) for i in (0, 4, 6, 8, 12, 16)]
        cells = [floor(phase - a) - floor(phase - b)
                 for a, b in zip(frontiers, frontiers[1:])]
        check(sum(cells) == 1, "anchor telescopes")
        sets = [(0, 2, 3), (1, 2), (2, 4)]
        hits = [sum(cells[j] for j in s) for s in sets]
        union = sum(cells[j] for j in set().union(*sets))
        pair = sum(x*y for x, y in combinations(hits, 2))
        check(sum(hits) - pair <= union <= sum(hits), "overlap")
        check(union == sum(hits) - pair + hits[0]*hits[1]*hits[2], "inclusion-exclusion")
        # Uniform closed enclosures allow a fringe at either endpoint.
        eps = F(1, 64)
        a, b = F(1, 4), F(1, 2)
        for da, db in product((-eps, 0, eps), repeat=2):
            moving = a + da <= phase < b + db
            fixed = a <= phase < b
            fringes = (a - eps <= phase < a + eps, b - eps <= phase < b + eps)
            check(fixed == moving or any(fringes), "half-open fringe")
    for n in range(64):
        phase = F(pow(2, n, 3), 3)
        e = F(1, 1 << (n + 3))
        check(int(phase < F(1, 3) + e) - int(phase < F(1, 3) - e) == int(n % 2 == 0),
              "atom changes the one-sided comparison")
    print("clock rounding, half-open endpoints, threshold atoms and overlap verified")


def unrefined(name, stop):
    source = terms("ln2 " + name)
    term, upper = next(source)
    stage, prefix = 0, F(0)
    for n in range(stop):
        scale = 1 << n
        while upper * scale > 1:
            prefix += term
            stage += 1
            term, upper = next(source)
        if name == "Taylor":
            lower = F(1, (stage + 2) << stage)
            if n >= 16:
                block = 1 << (n.bit_length() - 1)
                k = n.bit_length() - 1
                check(stage == n - k + int(n - block < k - 1), "Taylor stage", n)
                if n - block >= k - 1:
                    check(F(block, n + 2) <= scale * lower <= scale * upper
                          <= F(block, n - k + 1), "Taylor clock band", n)
        else:
            # Geometric weighted mean of j equals 1/8.
            lower = upper * (1 - F(1, 4 * (2 * stage + 1)))
            if stage:
                prior = F(3, 4 * (2 * stage - 1) * 9 ** (stage - 1))
                check(scale * prior > 1 and F(1, 9) * F(2 * stage - 1, 2 * stage + 1)
                      < scale * upper <= 1, "atanh natural first passage", n)
        yield scale * prefix, scale * lower, scale * upper


def signed_crossing(y, z):
    left, right = sorted((y, z))
    p, q = left.as_integer_ratio()
    s, t = right.as_integer_ratio()
    determinant = s*q - p*t
    check(0 <= determinant <= q*t, "unit real separation")
    crossing = int(t * (p % q) + determinant >= q*t)
    check(crossing == floor(right) - floor(left), "ordered cross-denominator test")
    return crossing if y <= z else -crossing


def logarithm_counts():
    stop = 2048
    taylor, atanh = (list(unrefined(name, stop)) for name in ("Taylor", "atanh"))
    # Independently enclose the common real using the positive Taylor series.
    reference = taylor[-1]
    for block in (128, 256, 512, 1024):
        counts = [Counter(), Counter()]
        for n in range(block, 2 * block):
            t, h = taylor[n], atanh[n]
            scale = 1 << (stop - 1 - n)
            lo, hi = [(reference[0] + tail) / scale for tail in reference[1:]]
            for y, low, high in (t, h):
                check(y + low <= hi and lo <= y + high, "enclosures intersect", n)
            direction = signed_crossing(t[0], h[0])
            orientation = (h[0] > t[0]) - (h[0] < t[0])
            check(direction in (0, orientation), "floor direction", n)
            counts[int(2*n >= 3*block)][orientation, direction] += 1
        summary = []
        for half in counts:
            ahead = sum(v for (orientation, _), v in half.items() if orientation == 1)
            directions = tuple(sum(v for (_, direction), v in half.items() if direction == sign)
                               for sign in (-1, 0, 1))
            summary.append((ahead, *directions))
        expected = {
            128: [(58, 1, 27, 36), (48, 1, 49, 14)],
            256: [(115, 2, 61, 65), (98, 10, 81, 37)],
            512: [(230, 2, 144, 110), (192, 19, 181, 56)],
            1024: [(461, 4, 299, 209), (384, 25, 363, 124)],
        }
        assert summary == expected[block]
        print(f"Taylor/atanh B={block}: (H>T, -1, 0, +1) by half", summary)

    # Run all fifteen pair tests on a common marked window.
    names = ("T", "H", "S", "P", "M", "G")
    pairs = list(combinations(range(len(names)), 2))
    counts = [Counter(), Counter()]
    for n in range(64, 128):
        frontiers = [taylor[n], atanh[n]]
        for f in (two_stride(n), *fixed_paths(n), shifted_lower(n)):
            frontiers.append((f.y, f.lo, f.hi))
        lower = max(y + low for y, low, _ in frontiers)
        upper = min(y + high for y, _, high in frontiers)
        common_lower = max(lower, (reference[0] + reference[1]) / (1 << (stop - 1 - n)))
        common_upper = min(upper, (reference[0] + reference[2]) / (1 << (stop - 1 - n)))
        check(common_lower <= common_upper, "shared window")
        for i, j in pairs:
            left, right = frontiers[i][0], frontiers[j][0]
            crossing = signed_crossing(left, right)
            for endpoint in (common_lower, common_upper):
                low, high = sorted((endpoint - left, endpoint - right))
                check(bool(crossing) == (low <= endpoint % 1 < high), "crossing cylinder", n, i, j)
            counts[int(n >= 96)][i, j] += abs(crossing)
    histogram = [(names[i] + names[j], counts[0][i, j], counts[1][i, j]) for i, j in pairs]
    assert histogram == [
        ("TH", 15, 7), ("TS", 22, 12), ("TP", 22, 13), ("TM", 25, 14), ("TG", 22, 14),
        ("HS", 7, 7), ("HP", 7, 8), ("HM", 10, 9), ("HG", 7, 9), ("SP", 0, 1),
        ("SM", 3, 2), ("SG", 0, 2), ("PM", 3, 1), ("PG", 0, 1), ("MG", 3, 0),
    ]
    print("all pairs [64,96),[96,128):", histogram)


def incomplete_orbit_data():
    for k in range(1, 9):
        q = 3 ** k
        order = 2 * q // 3
        check(pow(2, order, q) == 1 and pow(2, order // 2, q) != 1
              and (k == 1 or pow(2, order // 3, q) != 1), "exact order", q)
        h = 1
        while (h + 1) ** 3 <= q*q:
            h += 1
        check(1 <= h <= order and (h + 1)**3 > q*q, "shift budget")
        for length in (1, order // 2, order):
            residues = {pow(2, j, q) for j in range(length)}
            check(len(residues) == length, "orthogonality hypotheses")
    for keep in ((1, 2, 3, 4), (1, 4, 7), (2, 5, 6)):
        prefix = F(0)
        for j in keep:
            q = 3 ** j
            prefix += F(1, q << q)
            check(((1 << q) * prefix).denominator == q, "protected last pole", keep)
            for shift in (0, 1, 17):
                check(gcd(pow(2, shift, q), q) == 1, "admissible starting residue")
    print("incomplete-orbit hypotheses checked on prime powers and omitted-level prefixes")


if __name__ == "__main__":
    marked_dual()
    arithmetic_controls()
    sharp_prefix_and_staggered_probes()
    overlap_and_atoms()
    logarithm_counts()
    incomplete_orbit_data()
