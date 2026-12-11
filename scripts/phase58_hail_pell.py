"""Exact convergent windows and synchronized ternary prefix/norm transitions."""

from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
import json
from math import gcd, isqrt


ROOTS = {"sqrt5": (0, -5, (5, 45)), "phi": (-1, -1, (52, 73)),
         "sqrt2": (0, -2, (39, 67)), "sqrt8": (0, -8, (1, 11))}
CF_COUNT = 96
DEPTH = 2048
GRID = 1 << 28
STAGES = ("cf5", "cf2", *ROOTS, "BA-258", "BA-262", "lifted-mass")
PARAMETERS = {"convergents_per_root": CF_COUNT, "epsilon": [1, 10],
              "cut_depth": DEPTH, "BA262_anchors": [20, 56, 128], "BA262_rounds": 32,
              "preimage_grid": GRID, "dense": "both outer digits occur in the next 8 trits",
              "lifted_graph": {"anchor": 20, "circumference": 8, "cells_per_unit": 1000},
              "mass_control_depth": 512}
ARCS = {"wide": (F(4, 81), F(1, 2)), "small": (F(0), F(1, 20000))}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def pair(x):
    return [x.numerator, x.denominator]


def v3(n):
    out = 0
    while n % 3 == 0:
        n //= 3
        out += 1
    return out


def prefix(name, m):
    b, c, _ = ROOTS[name]
    h = 3**m
    return (isqrt((b * b - 4 * c) * h * h) - b * h) // 2


def partitions(p, depth):
    digits = [0] * depth
    for j in range(depth - 1, -1, -1):
        p, digits[j] = divmod(p, 3)
    return p, digits


def lower_bound(predicate):
    lo, hi = 0, GRID + 1
    while lo < hi:
        mid = (lo + hi) // 2
        if predicate(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


def inner_windows(d, m, arc):
    """Closed unreduced preimages with outward derivative error bounded by one grid unit."""
    h = 3**m
    dl = isqrt(4 * d * GRID * GRID)
    left, right = arc
    for j in range(1, 2 * isqrt(d) + 3):
        lo = lower_bound(lambda x: F(dl * x * h - x * x, GRID * GRID * h) >= j - right)
        hi = lower_bound(lambda x: F((dl + 1) * x * h - x * x, GRID * GRID * h) > j - left) - 1
        if 0 <= lo < hi <= GRID:
            yield j, F(lo, GRID), F(hi, GRID)


def cf_search(d):
    r = isqrt(d)
    x, y, a = 0, 1, r
    pp, p, qq, q = 0, 1, 1, 0
    name = "sqrt" + str(d)
    stats = {kind: Counter() for kind in ARCS}
    first = {kind: {} for kind in ARCS}
    pref = {}
    windows = {}
    stream = sha256()
    valuations = Counter()
    candidates = []
    for s in range(CF_COUNT):
        pp, p, qq, q = p, a * p + pp, q, a * q + qq
        norm = p * p - d * q * q
        check(gcd(p, q) == 1 and abs(p * qq - pp * q) == 1 and
              0 < abs(norm) * q < p + r * q, "convergent and strict accuracy")
        val = v3(q)
        valuations[str(val)] += 1
        horizon, h = 0, 1
        while (3 * h)**10 <= q**19:
            h *= 3
            horizon += 1
        candidates.append([s, p, q, val, norm, horizon])
        h = 1
        rem = p % q
        for m in range(1, horizon + 1):
            h *= 3
            rem = 3 * rem % q
            check(rem == h * p % q and gcd(rem, q) == 3**min(m, val), "3-adic orbit")
            phase = F(rem, q)
            # One-sided bound via the difference of the two squares.
            error = F(h * abs(norm), q * (p + r * q))
            lo, hi = (phase - error, phase) if norm > 0 else (phase, phase + error)
            in_example = F(1, 8) <= phase <= F(1, 6)
            br_example = F(1, 8) <= lo and hi <= F(1, 6)
            if m not in pref:
                P = prefix(name, m)
                P6 = prefix(name, m + 6)
                _, ds = partitions(P6 - P * 729, 6)
                pref[m] = P * P % h, ds
                windows[m] = {kind: list(inner_windows(d, m, arc)) for kind, arc in ARCS.items()}
            residue, digits = pref[m]
            true_r = F(residue, h)
            if d == 5 and m >= 4 and br_example:
                check(ARCS["wide"][0] <= true_r <= ARCS["wide"][1] and 1 in digits[:2],
                      "uniform example [1/8,1/6]")
            flags = {}
            for kind, (left, right) in ARCS.items():
                if m < (4 if kind == "wide" else 12):
                    continue
                w = windows[m][kind]
                raw = [j for j, a0, a1 in w if a0 <= phase <= a1]
                stable = [j for j, a0, a1 in w if a0 <= lo and hi <= a1]
                genuine = left <= true_r <= right
                stats[kind]["pairs"] += 1
                stats[kind]["approximate_preimage_hits"] += bool(raw)
                stats[kind]["certified_hits"] += bool(stable)
                stats[kind]["certified_with_middle_digit"] += bool(stable) and 1 in digits[:(2 if kind == "wide" else 6)]
                stats[kind]["true_residue_hits"] += genuine
                stats[kind]["raw_but_not_certified"] += bool(raw and not stable)
                if kind == "wide":
                    stats[kind]["example_approximate"] += in_example
                    stats[kind]["example_certified"] += br_example
                if stable:
                    check(genuine, "independent exact genuine residue")
                    if d == 5:
                        check(1 in digits[:(2 if kind == "wide" else 6)], "sqrt5 escape consequence")
                    first[kind].setdefault("certified", [s, m, pair(phase), pair(lo), pair(hi),
                                                         pair(true_r), digits, stable])
                    if 1 not in digits[:(2 if kind == "wide" else 6)]:
                        first[kind].setdefault("no_middle_digit", [s, m, pair(phase), pair(true_r), digits])
                elif raw or genuine:
                    first[kind].setdefault("not_certified", [s, m, pair(phase), pair(lo), pair(hi),
                                                             pair(true_r), digits, raw])
                flags[kind] = [raw, stable, genuine]
            stream.update((json.dumps([s, m, rem, flags], sort_keys=True) + "\n").encode())
        x = y * a - x
        check((d - x * x) % y == 0, "complete quotient identity")
        y = (d - x * x) // y
        a = (r + x) // y
    return {"convergents": candidates, "valuations": dict(valuations),
            "counts": {kind: dict(c) for kind, c in stats.items()}, "examples": first,
            "row_stream_sha256": stream.hexdigest()}


def interval_cell_intersects(lo, hi, cell, grid=1000):
    # A closed enclosure can intersect this half-open cell at its left endpoint.
    bottom = (lo.numerator * grid) // lo.denominator
    top = (hi.numerator * grid) // hi.denominator
    return (cell - bottom) % (8 * grid) <= top - bottom


def graph_edge(name, source, target, a, filter_forcing=False):
    if filter_forcing:
        for cell in (source, target):
            low, high = F(cell % 1000, 1000), F(cell % 1000 + 1, 1000)
            if any(lo <= low and high <= hi for lo, hi in ARCS.values()):
                return False
    b, c, _ = ROOTS[name]
    scale = 10**12
    d0 = isqrt((b * b - 4 * c) * scale * scale)
    eps = F(2, 3**20)
    lo = F(3 * source, 1000) + a * (F(d0, scale) - eps)
    hi = F(3 * (source + 1), 1000) + a * (F(d0 + 1, scale) + eps)
    return interval_cell_intersects(lo, hi, target)


def convolution(digits, m, k):
    return sum(digits[i - 1] * digits[k - i - 1]
               for i in range(max(1, k - m), min(m, k - 1) + 1))


def retained_pair_tests(name, integer, digits, start, stream):
    b, c, _ = ROOTS[name]
    b0, c0 = 2 * integer + b, integer * integer + b * integer + c
    h, p, T = 1, integer, -c0
    info = Counter()
    for m, a in enumerate(digits, 1):
        h, p = 3 * h, 3 * p + a
        T = 3 * T - b0 * a - convolution(digits, m, m)
        norm = p * p + b * h * p + c * h * h
        S = F(T * h + norm, h)
        check(S >= 0 and S % 1 == F(p * p % h, h), "unreduced prefix mass and carry")
        # A distinct or diagonal pair of 2s contributes at column m+4.
        if m < max(4, start) or not any(
                digits[i - 1] == digits[m + 3 - i] == 2 for i in range(4, m + 1)):
            continue
        w4 = convolution(digits, m, m + 4)
        check(w4 >= 4 and S >= F(w4, 81), "unreduced fourth column mass")
        info["distinct_cuts_with_fourth_column_pair"] += 1
        if m + 2 <= len(digits) and 1 not in digits[m:m + 2]:
            info["eligible_outer2_mass_cuts"] += 1
            info["outer2_mass_above_half"] += S > F(1, 2)
        stream.update((json.dumps([name, m, w4, pair(S)]) + "\n").encode())
    return dict(info)


def lifted_mass_controls(stream):
    # Exact limiting digit/carry cycle in the relaxed eight-period graph.
    cell_cycle = []
    for u, digit, expected in ((F(1, 4), 0, 6881), (F(3, 4), 2, 4645)):
        dr = F(isqrt(20 * 10**24), 10**12)
        phase = (8 - u * (dr + F(1, 10**12)), 8 - u * dr)
        cells = [x.numerator * 1000 // x.denominator for x in phase]
        check(cells == [expected, expected], "cycle phase enclosure")
        check(all(not (a <= x % 1 <= b) for x in phase for a, b in ARCS.values()),
              "cycle remains outside both forcing bands")
        check((3 * u).numerator // (3 * u).denominator == digit, "cycle trit")
        companion = F(1 + u, 2)
        cell_cycle.append([expected, digit, pair(u), pair(companion)])
    check(graph_edge("sqrt5", 6881, 4645, 0, filter_forcing=True)
          and graph_edge("sqrt5", 4645, 6881, 2, filter_forcing=True),
          "lifted limiting 02 cycle edges")
    alternating = [2 * (m % 2) for m in range(512)]
    thin = []
    t = 20
    even_bits = sum(1 << k for k in range(0, 10, 2))
    odd_bits = sum(1 << k for k in range(1, 10, 2))
    for m in range(1, 513):
        n = m - t
        thin.append(2 if n >= 0 and (n & even_bits == 0 or n & odd_bits == 0) else 0)
    for m in range(2 * t - 1, 513):
        n = m + 1 - 2 * t
        i, j = t + (n & even_bits), t + (n & odd_bits)
        check(i + j == m + 1 and max(i, j) <= m and thin[i - 1] == thin[j - 1] == 2,
              "thin basis gives an actual pair at m+1")
        for side in (0, 2):
            ds = [abs(side - a) for a in alternating]
            check(max(convolution(ds, m, m + j) for j in (1, 2)) >= 2 * (m - 2),
                  "dense alternating products in both orientations")
    result = {}
    for label, ds in (("alternating", alternating), ("thin_basis", thin)):
        result[label] = {"nonzero_count": ds.count(2),
                         "mass": retained_pair_tests("sqrt5", 2, ds, 2 * t - 1, stream)}
    return {"limit_cycle": cell_cycle, "controls": result, "cuts": [2 * t - 1, 512]}


def synchronized(label, name, integer, digits, start, stream):
    b, c, arc = ROOTS[name]
    p, h = integer, 1
    norm = p * p + b * p + c
    counts = Counter()
    first = {}
    transitions = Counter()
    previous_state = None
    incoming = None
    for m, a in enumerate(digits):
        if m > start and m + 8 <= len(digits):
            next8 = digits[m:m + 8]
            outer = all(x != 1 for x in next8)
            density = ("dense" if 0 in next8 and 2 in next8 else "sparse") if outer else "middle"
            residue = norm % h
            lifted = norm % (2 * h)
            check(residue == p * p % h, "same-cut projection")
            own = arc[0] * h <= 100 * residue <= arc[1] * h
            wide = m >= 4 and 4 * h <= 81 * residue and 2 * residue <= h
            small = m >= 12 and 20000 * residue <= h
            outer2 = 1 not in next8[:2]
            outer6 = 1 not in next8[:6]
            check(lifted % h == residue and lifted % 2 == (p * p + b * p * h + c * h * h) % 2,
                  "lift representative")
            state = (density, int(own), int(wide), int(small), int(p % 2))
            if previous_state is not None:
                transitions[":".join(map(str, (*previous_state, digits[m - 1], *state)))] += 1
            previous_state = state
            lifted_cell = (norm % (8 * h)) * 1000 // h
            if incoming is not None and m >= 21 and digits[m - 1] != 1:
                edge = graph_edge(name, incoming, lifted_cell, digits[m - 1])
                counts["lifted_outer_edges"] += 1
                counts["lifted_outer_edges_outside"] += not edge
                if label != "BA-258":
                    check(edge, "true lifted edge within derivative enclosure")
            incoming = lifted_cell
            counts[density] += 1
            counts["cuts"] += 1
            counts["wide_outer2"] += wide and outer2
            counts["small_outer6"] += small and outer6
            counts["own_0_start"] += own and next8[0] == 0
            genuine_floor = norm < 0 and norm + (2 * p + b * h) + 1 > 0
            counts["genuine_floor"] += genuine_floor
            if label == "genuine":
                check(genuine_floor, "genuine normalized norm bracket")
                if name == "sqrt5":
                    check(not (wide and outer2 or small and outer6), f"uniform escape at cut {m}")
                    if m in (4, 8, 12):
                        check(p == prefix(name, m), f"independent known prefix at cut {m}")
            for key, match in (("norm_leaves_genuine", not genuine_floor), ("dense", density == "dense"),
                               ("sparse", density == "sparse"), ("wide_outer2", wide and outer2),
                               ("small_outer6", small and outer6), ("own_0_start", own and next8[0] == 0)):
                if match:
                    first.setdefault(key, [m, p, norm, pair(F(residue, h)), next8])
            stream.update((json.dumps([label, name, m, p, norm, state, lifted_cell]) + "\n").encode())
        p, h, next_norm = 3 * p + a, 3 * h, 9 * norm + 3 * a * (2 * p + b * h) + a * a
        check(next_norm == p * p + b * p * h + c * h * h, "synchronized norm transition")
        norm = next_norm
    mass = retained_pair_tests(name, integer, digits, start + 1, stream)
    if label == "genuine" and name == "sqrt5":
        check(mass["eligible_outer2_mass_cuts"] == mass["outer2_mass_above_half"],
              "mass constraint on distinct genuine pair cuts")
    return {"counts": dict(counts), "transitions": dict(transitions), "first": first, "mass": mass}


def compute(stage, dependency):
    if stage.startswith("cf"):
        return cf_search(int(stage[2:]))
    stream = sha256()
    if stage in ROOTS:
        integer, digits = partitions(prefix(stage, DEPTH + 8), DEPTH + 8)
        result = synchronized("genuine", stage, integer, digits, 3, stream)
        if stage == "sqrt5":
            # Late small-residue positive fixture independent of the scanned window.
            m = 32415
            h, p = 3**m, prefix(stage, m)
            residual = p * p % h
            _, ds = partitions(prefix(stage, m + 6) - p * 729, 6)
            check(20000 * residual <= h and 1 in ds, "known small-band positive fixture")
            result["late_small_fixture"] = [m, (residual * 10**12) // h, 10**12, ds,
                                            sha256(str(residual).encode()).hexdigest()]
    elif stage == "lifted-mass":
        result = lifted_mass_controls(stream)
    elif stage == "BA-258":
        digits = [0] * (DEPTH + 8)
        i = 28
        while i <= len(digits):
            digits[i - 1] = 2
            i *= 2
        result = {name: synchronized(stage, name, prefix(name, 0), digits, 3, stream)
                  for name in ROOTS}
    else:
        result = {}
        for row in dependency.ROWS:
            name = "phi" if row[0] == "phi-1" else row[0]
            edges = dependency.graph(row)
            target, tables, ranks = dependency.invariant(edges)
            for depth in PARAMETERS["BA262_anchors"]:
                z, control = dependency.control(row, target, tables, ranks, edges, depth,
                                                PARAMETERS["BA262_rounds"])
                integer, ds = partitions(prefix(name, depth) * 81 + z, depth + 4)
                stats = synchronized(stage, name, integer, ds + control, depth + 3, stream)
                check(stats["counts"].get("middle", 0) == 0
                      and stats["counts"]["genuine_floor"] < stats["counts"]["cuts"], "grafted avoider")
                counts = [control.count(d) for d in (0, 2)]
                gaps = [max(j - i for i, j in zip(pos, pos[1:]))
                        for d in (0, 2) for pos in [[i for i, a in enumerate(control) if a == d]]]
                check(max(gaps) <= 82 and min(counts) >= PARAMETERS["BA262_rounds"], "bounded gaps")
                result[name + "-" + str(depth)] = {"graft": z, "counts_0_2": counts,
                                                    "max_gaps_0_2": gaps, "graph": stats}
    result["row_stream_sha256"] = stream.hexdigest()
    return result
