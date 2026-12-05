"""Replay Lane B finite certificates with integers and exact fractions."""

from fractions import Fraction as Q
from math import comb, lcm


GAPS = ((Q(0), Q(1, 3)), (Q(1, 2), Q(7, 12)), (Q(3, 4), Q(5, 6)))
ZERO = ((Q(0), Q(1, 4)),)
STARTS = 256


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def floor(x):
    return x.numerator // x.denominator


def scale(box, factor):
    return tuple(factor * endpoint for endpoint in box)


def intersection(*boxes):
    low = max(box[0] for box in boxes)
    high = min(box[1] for box in boxes)
    require(low < high, "empty intersection of open enclosures")
    return low, high


def tail(k):
    return Q(1, k + 2), Q(1, k + 1)


def complement_tail(k):
    return Q(1, (k + 2) * (k + 3)), Q(1, (k + 1) * (k + 2))


def taylor_boxes(terms):
    head = sum(Q(1, j * 2**j) for j in range(1, terms + 1))
    companion = sum(Q(1, j * (j + 1) * 2**j) for j in range(1, terms + 1))
    binary = tuple(head + error / 2**terms for error in tail(terms))
    reflected = tuple(1 - companion - error / 2**terms for error in reversed(complement_tail(terms)))
    return binary, reflected


def twice_atanh(inverse, terms):
    head = sum(Q(2, j * inverse**j) for j in range(1, 2 * terms, 2))
    first = Q(2, (2 * terms + 1) * inverse**(2 * terms + 1))
    return head + first, head + first / (1 - Q(1, inverse**2))


def legendre_columns(limit):
    u = [1, 3]
    v = [Q(0), Q(2)]
    for m in range(1, limit):
        numerator = 3 * (2 * m + 1) * u[m] - m * u[m - 1]
        next_u, remainder = divmod(numerator, m + 1)
        require(remainder == 0, f"Legendre integrality at {m + 1}")
        u.append(next_u)
        v.append((3 * (2 * m + 1) * v[m] - m * v[m - 1]) / (m + 1))
    return u, v


def legendre_box(u, v, m):
    center = v[m] / u[m]
    return center, center + Q(1, 5**m * u[m])


def open_floor_range(box):
    low, high = box
    return floor(low), (high.numerator - 1) // high.denominator


def gap_guard(box, gaps):
    low, high = box
    lift = floor(low)
    for index, (a, b) in enumerate(gaps):
        if a + lift <= low and high <= b + lift:
            return index
    return None


def gap_of_point(point, gaps):
    phase = point % 1
    for index, (low, high) in enumerate(gaps):
        if low <= phase < high:
            return index
    return None


def check_cantor_gaps():
    hulls = [(Q(1, 3), Q(1))]
    for _ in range(2):
        hulls = [((d + low) / 4, (d + high) / 4) for d in (1, 2, 3) for low, high in hulls]
    gaps = [(Q(0), hulls[0][0])]
    gaps.extend((left[1], right[0]) for left, right in zip(hulls, hulls[1:]))
    expected = [GAPS[0], (Q(3, 8), Q(19, 48)), (Q(7, 16), Q(11, 24)), GAPS[1],
                (Q(5, 8), Q(31, 48)), (Q(11, 16), Q(17, 24)), GAPS[2],
                (Q(7, 8), Q(43, 48)), (Q(15, 16), Q(23, 24))]
    require(gaps == expected, "level-two Cantor gaps")
    require(gap_of_point(Q(1, 2), GAPS) == 1, "greedy left endpoint")
    require(gap_of_point(Q(7, 12), GAPS) is None, "periodic right endpoint")


def check_legendre(u, v, reference):
    lcm_to_m = 1
    counts = [0, 0, 0]
    witnesses = [None, None, None]
    deepest = 0
    for m in range(1, 65):
        lcm_to_m = lcm(lcm_to_m, m)
        require(u[m] == sum(comb(m, j)**2 * 2**j for j in range(m + 1)), f"Legendre U_{m}")
        require(u[m] % 2 == 1, f"odd Legendre U_{m}")
        require(v[m] == 2 * sum(Q(u[j - 1] * u[m - j], j) for j in range(1, m + 1)),
                f"Legendre convolution at {m}")
        require(v[m] * u[m - 1] - v[m - 1] * u[m] == Q(2, m), f"Legendre determinant at {m}")
        require(lcm_to_m % v[m].denominator == 0, f"Legendre V_{m} denominator")
        box = legendre_box(u, v, m)
        denominator = box[0].denominator
        valuation = (denominator & -denominator).bit_length() - 1
        require(valuation == max(0, m.bit_length() - 2), f"reduced denominator valuation at {m}")
        odd_part = denominator >> valuation
        first = (valuation + 1) // 2
        n = first
        while 12 * odd_part * 4**n < 5**m * u[m]:
            scaled_box = scale(box, 4**n)
            center_gap = gap_of_point(scaled_box[0], GAPS)
            guarded_gap = gap_guard(scaled_box, GAPS)
            require(center_gap == guarded_gap, f"Legendre grid transfer at {m},{n}")
            require(gap_of_point(scale(reference, 4**n)[0], GAPS) == center_gap,
                    f"Legendre and reference phase at {m},{n}")
            if guarded_gap is not None:
                counts[guarded_gap] += 1
                witnesses[guarded_gap] = (m, n)
            deepest = max(deepest, n)
            n += 1
    return counts, witnesses, deepest


def check_starts(reference, ternary, u, v):
    genuine = [0, 0]
    raw = [0, 0]
    false_hits = [[], []]
    missed = [[], []]
    parity_changes = 0
    even_zero = False
    gap_counts = [0, 0, 0]
    gap_guards = [0, 0, 0]
    recoveries = [[], []]
    carry_witnesses = []
    late_residue_hits = []
    slope_grid_agreement = 0
    head = Q(0)
    companion = Q(0)
    for k in range(2 * STARTS):
        n, parity = divmod(k, 2)
        phase = scale(reference, 2**k)
        floor_min, floor_max = open_floor_range(scale(phase, 4))
        require(floor_min == floor_max, f"unresolved reference word at binary shift {k}")
        is_zero = floor_min % 4 == 0
        gap_min, gap_max = open_floor_range(scale(phase, 12))
        require(gap_min == gap_max, f"unresolved reference grid at {k}")
        phase_gap = gap_guard(phase, GAPS)
        require(phase_gap == gap_of_point(phase[0], GAPS), f"unresolved reference gap at {k}")
        raw_zero = floor(4 * head) % 4 == 0
        genuine[parity] += is_zero
        raw[parity] += raw_zero
        if raw_zero and not is_zero:
            false_hits[parity].append(n)
        if is_zero and not raw_zero:
            missed[parity].append(n)
        delta = Q(1, k + 1)
        require(head + companion == 2**k - delta, f"Taylor sum of heads at {k}")
        next_head = 2 * head + delta
        carry = floor(phase[0]) - floor(head)
        next_carry = floor(2 * phase[0]) - floor(next_head)
        binary_innovation = floor(next_head) - 2 * floor(head)
        require(binary_innovation == floor(2 * phase[0]) % 2 + 2 * carry - next_carry,
                f"binary carry identity at {k}")
        tlo, thi = tail(k)
        vlo, vhi = complement_tail(k)
        taylor = head + tlo, head + thi
        reflected = head + delta - vhi, head + delta - vlo
        require(taylor[0] == reflected[0] < reflected[1] < taylor[1], f"complement tightening at {k}")
        for box in (taylor, reflected):
            require(box[0] < phase[0] < phase[1] < box[1], f"tail enclosure at {k}")
        if parity == 0:
            next_even_head = 2 * next_head + Q(1, k + 2)
            next_even_carry = floor_min - floor(next_even_head)
            require(floor(next_even_head) - 4 * floor(head) == floor_min % 4 + 4 * carry - next_even_carry,
                    f"base-4 carry identity at {n}")
            if phase_gap is not None:
                gap_counts[phase_gap] += 1
            guard = gap_guard(taylor, GAPS)
            if guard is not None:
                require(guard == phase_gap, f"Taylor gap guard at {n}")
                gap_guards[guard] += 1
            if is_zero and gap_guard(taylor, ZERO) is None:
                require(gap_guard(intersection(taylor, scale(ternary, 4**n)), ZERO) == 0,
                        f"ternary recovery at {n}")
                recoveries[0].append(n)
            coarse_lo, coarse_hi = open_floor_range(scale(taylor, 4**3))
            if coarse_lo != coarse_hi:
                combined = intersection(taylor, scale(ternary, 4**n))
                known_lo, known_hi = open_floor_range(scale(combined, 4**3))
                direct_lo, direct_hi = open_floor_range(scale(phase, 4**3))
                require(known_lo == known_hi == direct_lo == direct_hi,
                        f"three-digit ternary recovery at {n}")
                recoveries[1].append(n)
            if n >= 2:
                pade = scale(legendre_box(u, v, n), 4**n)
                require(pade[1] - pade[0] < tlo, f"Legendre–Taylor error ordering at {n}")
                if floor(head) != floor(pade[0]):
                    require(floor(pade[0]) == floor(head) + 1 and is_zero, f"calibrated floor split at {n}")
                    carry_witnesses.append(n)
                if n >= 6 and Q(1, 32) <= head % 1 < Q(1, 4):
                    require(phase_gap == 0, f"wide residual target at {n}")
                    late_residue_hits.append(n)
                if n >= 6 and Q(1, 32) <= pade[0] % 1 < Q(1, 4):
                    require(gap_guard(pade, GAPS) == 0, f"diagonal Legendre fixed target at {n}")
                scaled_legendre = scale(legendre_box(u, v, (3 * n + 1) // 2), 12 * 4**n)
                slope_floor = open_floor_range(scaled_legendre)
                require(slope_floor[0] == slope_floor[1] == gap_min,
                        f"order-ceiling Legendre grid at {n}")
                slope_grid_agreement += 1
            even_zero = is_zero
        else:
            parity_changes += even_zero != is_zero
        head = next_head
        companion = 2 * companion + Q(1, (k + 1) * (k + 2))
    require(all(false_hits) and all(missed), "tail-blind negative controls need errors of both signs")
    require(parity_changes > 0, "parity negative control needs different words")
    return (genuine, raw, [len(items) for items in false_hits], [len(items) for items in missed],
            [items[0] for items in false_hits], [items[0] for items in missed], parity_changes,
            gap_counts, gap_guards, recoveries, carry_witnesses, len(late_residue_hits), slope_grid_agreement)


def main():
    check_cantor_gaps()
    binary, complement = taylor_boxes(544)
    ternary = twice_atanh(3, 176)
    machin = tuple(a + b for a, b in zip(twice_atanh(5, 128), twice_atanh(7, 128)))
    other_machin = tuple(2 * a + b for a, b in zip(twice_atanh(7, 128), twice_atanh(17, 128)))
    require((Q(1, 5) + Q(1, 7)) / (1 + Q(1, 35)) == Q(1, 3), "first atanh addition")
    require((Q(1, 7) + Q(1, 17)) / (1 + Q(1, 119)) == Q(1, 5), "second atanh addition")
    require(29**15 > 4**36, "published-exponent guard comparison")
    u, v = legendre_columns((3 * (STARTS - 1) + 1) // 2)
    boxes = (binary, complement, ternary, machin, other_machin, legendre_box(u, v, 144))
    reference = intersection(*boxes)
    for box in boxes:
        lo, hi = open_floor_range(scale(box, 2**(2 * STARTS + 1)))
        require(lo == hi == floor(2**(2 * STARTS + 1) * reference[0]), "independent 513-bit prefixes")
    counts = check_starts(reference, ternary, u, v)
    grid = check_legendre(u, v, reference)
    print("even/odd counts; raw counts; false hits; missed hits; first false and missed; parity changes")
    print(counts[:7])
    print("true gap returns; Taylor guarded; one- and three-digit ternary recoveries; floor splits")
    print("wide residue hits; order-ceiling grid agreements")
    print(counts[7:])
    print("Legendre guarded gap counts; last (section, shift) examples; deepest grid shift")
    print(grid)


if __name__ == "__main__":
    main()
