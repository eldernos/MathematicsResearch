"""Exact Phase 62 replay of native gates and disjoint unequal-lift pairs."""

import ast
from collections import Counter
from fractions import Fraction as F
from hashlib import shake_256
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import sys


RAYS = (1, 3, 5, 7)
PERIOD = 6
ORIGINS = ("ln2", "one-third", "fair-Cantor", "B2-coupled", "BA-268", "X_*", "freeze")
NATIVE = {81: (3, 24), 243: (6, 56), 729: (26, 192), 2187: (68, 558)}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def audit_source():
    source = Path(__file__).read_bytes()
    require(b"\r" not in source and source.endswith(b"\n"), "source is not LF")
    for node in ast.walk(ast.parse(source)):
        require(not isinstance(node, ast.Assert), "optimized checks must survive")
        if isinstance(node, ast.Constant):
            require(isinstance(node.value, (int, str, bytes, type(None))), "inexact literal")
        if isinstance(node, (ast.Name, ast.Attribute)):
            name = node.id if isinstance(node, ast.Name) else node.attr
            require(name not in {"float", "complex", "eval", "exec"}, "forbidden arithmetic")


def floor(value):
    return value.numerator // value.denominator


def scaled(box, factor):
    return (box[0] * factor, box[1] * factor)


def shifted(box, shift):
    return (box[0] + shift, box[1] + shift)


def subtract(left, right):
    return (left[0] - right[1], left[1] - right[0])


def cert_floor(box, factor=1, offset=0):
    lo, hi = shifted(scaled(box, factor), offset)
    lower = floor(lo)
    require(lo < hi and lower == -floor(-hi) - 1, "unresolved open floor")
    return lower


def dyadic_box(terms, scale):
    total = width = 0
    for term in terms:
        total += term
        width += 1
    return (F(total, scale), F(total + width, scale))


def term(i, m):
    return F(1 << max(0, i - m), m << max(0, m - i))


def core_prefix(limit):
    slots, head, m = set(), F(0), 3
    while m <= limit:
        slots.add(m)
        head += term(0, m)
        m *= 3
    return slots, (head, head + 2 * term(0, m))


def anchors(q, e):
    full = lcm(*range(1, e + 1))
    t = max(4 * q + 4 * q.bit_length() + 96, e + full.bit_length() + 4)
    scale = 1 << (t + 64)
    slots, core = core_prefix(t)
    _, finite_core = core_prefix(q)
    count = (t + 3) // 3
    atanh = dyadic_box((2 * scale // (m * 3**m) for m in range(1, 2 * count, 2)), scale)
    u = F(1, (t + 1) << t)
    require(F(3, 4 * (2 * count + 1) * 9**count) < term(0, t + 1), "atanh tail sign")
    taylor = dyadic_box((scale // (m << m) for m in range(1, t + 1)), scale)
    error = subtract(atanh, taylor)
    require(0 < error[0] < error[1] < u, "finite signed anchor")
    require(error[1] * (full << e) < F(1, 16 * (t + 1)), "Taylor rounding width")
    log = (taylor[0], taylor[1] + u)
    tail = dyadic_box((scale // (m << m) for m in range(e + 1, t + 1)), scale)
    denominator = lcm(*(m for m in range(1, e + 1) if m not in slots))
    numerator = cert_floor(subtract(shifted(atanh, -finite_core[0]), tail),
                           denominator << e, F(1, 2))
    head = sum((denominator // m) << (e - m) for m in range(1, e + 1) if m not in slots)
    require(numerator == head, "absolute terminal numerator")
    return t, scale, slots, core, atanh, u, log, F(numerator, denominator)


def peeled_rows(s, e, t, scale, slots, atanh, u):
    common = lcm(*RAYS)
    lists = {d: [] for d in RAYS}
    activation = Counter()
    removed = []
    numerator = 0
    for m in range(1, t + 1):
        twopart = m & -m
        odd = m // twopart
        if m in slots or odd in RAYS:
            removed.append(scale // (m << m))
        if m in slots or odd not in RAYS:
            continue
        event = m + twopart.bit_length() - 1
        weight = common // odd
        if event <= s:
            numerator += weight << (s - event)
        else:
            activation[event] += weight
            lists[odd].append((m, event))
    removed = dyadic_box(removed, scale)
    complement = atanh[0] - removed[1] - u
    budget = 2 * u + removed[1] - removed[0] + atanh[1] - atanh[0]
    indexes = dict.fromkeys(RAYS, 0)
    segment = 0
    for i in range(s, e + 1, 2):
        if i > s:
            change = 2 * activation[i - 1] + activation[i]
            numerator = 4 * numerator + change
            segment += int(change > 0)
        prediction, second = F(numerator, common) + (1 << i) * complement, t + 1
        for odd, entries in lists.items():
            k = indexes[odd]
            while k < len(entries) and entries[k][1] <= i:
                k += 1
            indexes[odd] = k
            if k < len(entries):
                prediction += term(i, entries[k][0])
            if k + 1 < len(entries):
                require(entries[k + 1][0] >= 2 * entries[k][0], "odd-part doubling")
                second = min(second, entries[k + 1][0])
        require(second >= min(t + 1, 2 * (i - i.bit_length())), "second pending clearance")
        width = (1 << i) * budget + 2 * term(i, second)
        yield (prediction, prediction + width), numerator % common, segment


def controls(q, e, t, log, core):
    length = e // 2 + 48
    unit = 1 << (2 * length)
    fair_bits = int.from_bytes(shake_256(b"Phase 61 fair Cantor v1").digest((length + 7) // 8))
    fair_bits >>= (-length) % 8
    clock = cert_floor(core, 3 * unit)
    fair = coupled = example = 0
    run, side, remaining = 1, 0, 1
    for j in range(length - 1, -1, -1):
        fair = 4 * fair + 1 + ((fair_bits >> j) & 1)
        coupled = 4 * coupled + 1 + ((clock >> (2 * j + 1)) & 1)
        example = 4 * example + side
        remaining -= 1
        if not remaining:
            run += side
            side = 1 - side
            remaining = run
    four_core = scaled(core, 4)
    cantors = tuple((four_core[0] + F(3 * a + 1, 3 * unit),
                     four_core[1] + F(3 * a + 2, 3 * unit)) for a in (fair, coupled))
    s = q + 1
    grid = lcm(*(k for k in range(1, (s + 2) // 3 + 1) if gcd(k, 210) == 1))
    fresh = 9 * prod(p for p in range(s + 1, 3 * q)
                     if all(p % d for d in range(2, isqrt(p) + 1)))
    aim = cert_floor(log, grid << s, F(1, 2))
    aim += int(aim % grid == 0)
    z = fresh * (-aim * pow(fresh, -1, grid) % grid)
    require(z > 0 and (z + aim) % grid == 0, "nontrivial BA-268 lift")
    lift = F(z, grid << s)
    center = F(cert_floor(log, 1 << s, F(1, 2)), 1 << s)
    change = nearest_dyadic(center - log[0], t)
    frozen = shifted(log, change)
    radius = F(1, 18 * q << e)
    require(center - radius < frozen[0] < frozen[1] < center + radius, "freeze interval")
    return (log, shifted(four_core, F(1, 3)), *cantors, shifted(log, lift),
            (F(example, unit), F(example + 1, unit)), frozen), lift, change


def nearest_dyadic(value, bits):
    unit = 1 << bits
    return F(floor(value * unit + F(1, 2)), unit)


def masks(g, b, order):
    return tuple(j for j in range(9) if ((g + 4 * (order * j % 9)) // 3) % 4
                 == ((b - 4 * (order * j % 9)) // 9) % 4)


def native(g, v):
    sector, rank = divmod(v, 12)
    label, offset = divmod(g, 3)
    return sector == label % 3 and offset + 1 <= rank <= offset + 9


def geometry():
    common = lcm(*RAYS)
    require(pow(4, PERIOD, common) == 1 and
            all(pow(4, h, common) != 1 for h in range(1, PERIOD)), "exact odd-part period")
    for g in range(36):
        label, offset = divmod(g, 3)
        for b in range(36):
            v = (g + b + 1) % 36
            sector, rank = divmod(v, 12)
            for order in (1, 4, 7):
                columns = masks(g, b, order)
                expected = (3 * ((sector - label) % 3),) if offset + 1 <= rank <= offset + 9 else ()
                require(tuple(j for j in columns if j % 3 == 0) == expected, "class-zero column")
                require(native(g, v) == (0 in columns), "exact native gate")
                require(len(columns) == min(rank, 12 - rank, 3), "three-shift count")


def period_pairs(values, segments, residues):
    """Maximum matching on the admissible lag-six path edges."""
    used = set()
    pairs = []
    comparisons = 0
    for left in range(len(values) - PERIOD):
        right = left + PERIOD
        if segments[left] != segments[right]:
            continue
        require(residues[left] == residues[right], "odd-part return on the same pair")
        comparisons += 1
        if left not in used and values[left] != values[right]:
            used.update((left, right))
            pairs.append((left, right))
    require(len(used) == 2 * len(pairs), "period pair endpoints reused")
    return len(pairs), comparisons


def bundle_pairs(values, clocks, q):
    p = q // 9
    matched = seen = 0
    for k in range(3):
        for j in range(p):
            group = [j + (3 * k + r) * p for r in range(3)]
            if group[-1] >= len(values):
                continue
            gs = [clocks[x] for x in group]
            vs = [values[x] for x in group]
            require(gs[1] == (gs[0] + 24) % 36 and gs[2] == (gs[1] + 24) % 36,
                    "same-label clock lift cycle")
            eligible = sum(g % 3 + 1 <= v % 12 <= g % 3 + 9 for g, v in zip(gs, vs))
            hits = sum(native(g, v) for g, v in zip(gs, vs))
            pair = len(set(vs)) > 1
            require(eligible <= 3 * (hits + pair), "eligible bundle alternative")
            matched += pair
            seen += 1
    return matched, seen


def maximum_pairs(values):
    m = len(values)
    most = max(Counter(values).values())
    return min(m // 2, m - most)


def report(q, g, v, digits, residues, segments):
    n = len(g)
    print("q", q, "rows", n, "segments", 1 + segments[-1])
    for name, values, ordinary in zip(ORIGINS, v, digits):
        matched = [j for j, (clock, value) in enumerate(zip(g, values)) if native(clock, value)]
        histogram = [0] * 4
        relabeled = triple = 0
        for clock, value, digit in zip(g, values, ordinary):
            rank = value % 12
            triple += 3 <= rank <= 9
            relabeled += (clock % 3 + 1 <= rank <= clock % 3 + 9 and not native(clock, value))
            if native(clock, value):
                sector = value // 12
                require(digit in (sector, sector + 1), "ordinary digit implication")
                histogram[digit] += 1
        fixed, comparisons = period_pairs(values, segments, residues)
        bundle, count = bundle_pairs(values, g, q)
        maximum = maximum_pairs(values)
        require(0 <= fixed <= maximum and 0 <= bundle <= maximum, "pair upper bound")
        require(count == sum(max(0, min(q // 9, n - (3 * k + 2) * (q // 9)))
                             for k in range(3)), "incomplete bundle count")
        if n == q:
            require(triple <= 3 * (len(matched) + bundle), "full-packet triple alternative")
        if name == "ln2":
            require(len(matched) == NATIVE[q][int(n == q)], "Phase 61 native fixture")
        if name in ("one-third", "fair-Cantor", "B2-coupled", "freeze"):
            require(not matched, "native-avoiding control")
        if name == "freeze":
            require(set(values) == {0} and not triple and not maximum, "frozen packet control")
        print(f"  {name}: H={len(matched)} relabeled={relabeled} T={triple} "
              f"lag6={fixed}/{comparisons} bundles={bundle}/{count} max={maximum} digits={histogram}")
        if name == "ln2":
            j = matched[0]
            print(f"    first native n={(q + 1) // 2 + j} G={g[j]} V={values[j]} d={ordinary[j]}")


def packet(q):
    s, e = q + 1, 3 * q - 1
    t, scale, slots, core, atanh, u, log, head = anchors(q, e)
    totals, lift, change = controls(q, e, t, log, core)
    remainders = tuple(subtract(total, core) for total in totals)
    terminal = tuple(cert_floor(box, 36 << e) for box in remainders)
    total_digits = tuple(cert_floor(box, 4 << e) for box in totals)
    total_grid = tuple(cert_floor(box, 36 << e) for box in totals)
    terminal_clock = cert_floor(core, 36 << e)
    s_den = lcm(*(m for m in range(1, s + 1) if m not in slots))
    require((lift * (s_den << s)).denominator == 1, "BA-268 lies on the inherited lattice")
    require(change != 0, "freeze origin differs from ln2")
    for total in totals[1:]:
        lo, hi = scaled(subtract(total, log), s_den << s)
        require(hi < -F(3, 4) or lo > F(3, 4), "control passes literal anchor")
    clocks, residues, segments = [], [], []
    values = [[] for _ in ORIGINS]
    digits = [[] for _ in ORIGINS]
    previous_clock = None
    for j, (box, residue, segment) in enumerate(peeled_rows(s, e, t, scale, slots, atanh, u)):
        i = s + 2 * j
        power = e - i
        g = (terminal_clock >> power) % 36
        p = -pow(4, j, q) % q
        require(g == 36 * p // q, "finite clock agrees on the same starts")
        require(cert_floor(box, 36) == terminal[0] >> power, "absolute peeled floor")
        clocks.append(g)
        residues.append(residue)
        segments.append(segment)
        for k, unwrapped in enumerate(terminal):
            b = (unwrapped >> power) % 36
            v = (g + b + 1) % 36
            label = (g % 12) // 3
            require(native(g, v) == (label == b // 9), "physical column zero")
            d = (total_digits[k] >> power) % 4
            sector = ((total_grid[k] >> power) % 36) // 12
            if native(g, v):
                require(sector == v // 12, "ordinary phase lies in the native sector")
            if j:
                a = (g - 4 * previous_clock) % 36
                b_digit = (b - 4 * ((unwrapped >> (power + 2)) % 36)) % 36
                require(a < 4 and b_digit < 4 and
                        v == (4 * values[k][-1] + a + b_digit - 3) % 36, "lift dynamics")
            values[k].append(v)
            digits[k].append(d)
        previous_clock = g
    for i in range(e, s, -1):
        require(i not in slots, "packet Taylor recurrence retains every slot")
        head = (head - F(1, i)) / 2
    entry = sum((s_den // m) << (s - m) for m in range(1, s + 1) if m not in slots)
    require(head == F(entry, s_den), "backward absolute Taylor recovery")
    require(len(clocks) == q and clocks[:q // 3] * 3 == clocks, "three complete clock periods")
    early = 5 * q // 8 - s // 2 + 1
    require(0 < early < q // 3 and 2 * (early - 1) + s <= 2 * (5 * q // 8), "early window")
    for n in (early, q):
        report(q, clocks[:n], [word[:n] for word in values], [word[:n] for word in digits],
               residues[:n], segments[:n])


def main():
    sys.stdout.reconfigure(newline="\n")
    audit_source()
    geometry()
    print("Finite certificate: discovery 81 243; held-out 729 2187")
    for q in NATIVE:
        packet(q)
    print("PASS: exact floors, lifted gates, disjoint pairs, and frozen translated origins")


if __name__ == "__main__":
    main()
