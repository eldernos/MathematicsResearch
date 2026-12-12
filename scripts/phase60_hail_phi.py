"""Exact paired ternary floors, omission automata and signed convergent probes."""

from bisect import bisect_left
from collections import Counter, deque
from fractions import Fraction as F
from math import isqrt


STAGES = ("cuts:0:127", "cuts:128:511", "cuts:512:1023",
          "cuts:1024:2048", "automaton", "convergents")
PARAMETERS = {"paired_cuts": [0, 2048], "convergents_per_family": 32,
              "convergent_offsets_beyond_square_horizon": 4}
BANDS = {"phi_A": (F(345, 1000), F(419, 1000)), "phi_B": (F(669, 1000), F(709, 1000)),
         "phi_C": (F(172, 1000), F(212, 1000)), "wide": (F(4, 81), F(1, 2)),
         "narrow": (F(0), F(1, 20000))}
UNIT = 1 << 144
RLO = F(isqrt(5 * UNIT * UNIT), UNIT)
RHI = RLO + F(1, UNIT)


def check(condition, message):
    if not condition:
        raise ValueError(message)


def floor(value):
    return value.numerator // value.denominator


def sgn(value):
    return (value > 0) - (value < 0)


def paired(d):
    radicand = 5 * d * d
    q = isqrt(radicand)
    p = (d + q) // 2
    c = d + q - 2 * p
    check(c in (0, 1) and (2 * p - d)**2 < radicand < (2 * p + 2 - d)**2,
          "paired floors and carry")
    return p, q, c


def in_band(rad, offset, scale, name):
    lower, upper = BANDS[name]
    a, b = offset + scale * lower, offset + scale * upper
    # Cut endpoints are rational, while the root is irrational.
    return a * a < rad < b * b


def flags(d, p, q):
    rad = 5 * d * d
    return [name for name in BANDS if (in_band(rad, 2 * p - d, 2, name)
            if name.startswith("phi_") else in_band(rad, q, 1, name))]


def cuts(first, last):
    d = 3**first
    rows = []
    transitions = Counter()
    hits = Counter()
    for n in range(first, last + 1):
        p, q, c = paired(d)
        pp, qq, cc = paired(3 * d)
        a, b = pp - 3 * p, qq - 3 * q
        check(0 <= a < 3 and 0 <= b < 3 and b == 2 * a + cc - 3 * c, "coupled transition")
        bands = flags(d, p, q)
        hits.update(bands)
        transitions[c, a, b, cc] += 1
        two_p, two_q, _ = paired(9 * d)
        rows.append([n, p, q, c, a, b, cc, bands, two_p - 9 * p, two_q - 9 * q])
        d *= 3
    return {"first": first, "last": last, "columns": ["n", "P", "Q_sqrt5", "carry", "next_phi",
            "next_sqrt5", "next_carry", "bands", "next_two_phi_as_base9", "next_two_sqrt5_as_base9"],
            "rows": rows, "band_counts": dict(hits), "transitions": [[*key, val] for key, val in sorted(transitions.items())]}


def map3(u):
    return 3 * u - floor(3 * u)


def cells():
    points = {F(k, 6) for k in range(7)}
    for name, (a, b) in BANDS.items():
        if name.startswith("phi_"):
            points.update((a, b))
        else:
            for c in (0, 1):
                points.update((F(a + c, 2), F(b + c, 2)))
    for u in sorted(points):
        while map3(u) not in points:
            u = map3(u)
            points.add(u)
    points = sorted(points)
    bounds, values, edges = list(zip(points, points[1:])), [], []
    for left, right in bounds:
        mid = F(left + right, 2)
        a, c = floor(3 * mid), floor(2 * mid)
        v = 2 * mid - c
        b = floor(3 * v)
        labels = [name for name, (lo, hi) in BANDS.items()
                  if lo < (mid if name.startswith("phi_") else v) < hi]
        values.append((a, b, c, labels))
        first, end = bisect_left(points, 3 * left - a), bisect_left(points, 3 * right - a)
        check(points[first] == 3 * left - a and points[end] == 3 * right - a, "forward closure")
        edges.append(tuple(range(first, end)))
    return bounds, values, edges


def reachable(graph, first):
    seen, queue = {first}, deque([first])
    while queue:
        for dest in graph[queue.popleft()]:
            if dest not in seen:
                seen.add(dest)
                queue.append(dest)
    return seen


def components(graph):
    reverse = {u: [] for u in graph}
    for u, nxt in graph.items():
        for v in nxt:
            reverse[v].append(u)
    remaining, cyclic = set(graph), []
    while remaining:
        u = min(remaining)
        scc = reachable(graph, u) & reachable(reverse, u)
        remaining.difference_update(scc)
        if len(scc) > 1 or u in graph[u]:
            group = sorted(scc)
            cyclic.append(group)
            for v in group:
                check(set(group) <= reachable(graph, v), "component connectivity")
    return cyclic


def cycle_value(walk, values, bounds):
    word = [values[u][0] for u in walk]
    num, den = 0, 1
    for a in word:
        num, den = 3 * num + a, 3 * den
    x = F(num, den - 1)
    state = x
    endpoints = []
    for u in walk:
        left, right = bounds[u]
        if not left <= state <= right:
            return None
        if state in (left, right):
            endpoints.append(u)
        else:
            check(floor(3 * state) == values[u][0] and
                  floor(3 * (2 * state - floor(2 * state))) == values[u][1], "periodic coupled trits")
        # The affine branch extends to both endpoints, including the left limit at 1.
        state = 3 * state - values[u][0]
    check(state == x, "periodic return")
    return {"u": str(x), "phi_word": word, "sqrt5_word": [values[u][1] for u in walk],
            "cells": walk, "endpoint_cells": endpoints}


def witness(component, graph, values, bounds):
    start = component[0]
    group = set(component)
    cycles = []
    for dest in graph[start]:
        if dest not in group:
            continue
        queue, visited = deque([[dest]]), {dest}
        while queue:
            path = queue.popleft()
            if path[-1] == start:
                cycles.append([start, *path[:-1]])
                break
            for u in graph[path[-1]]:
                if u in group and u not in visited:
                    visited.add(u)
                    queue.append(path + [u])
    for walk in cycles + [a + b for a in cycles for b in cycles if a != b]:
        test = cycle_value(walk, values, bounds)
        if test is not None and not test["endpoint_cells"]:
            return {"interior_cycle": test, "boundary_only_cycle": None}
    check(len(cycles) == 1 and set(cycles[0]) == group and
          all(sum(v in group for v in graph[u]) == 1 for u in group), "unclassified cyclic component")
    test = cycle_value(cycles[0], values, bounds)
    check(test is not None and test["endpoint_cells"], "missing rational boundary witness")
    return {"interior_cycle": None, "boundary_only_cycle": test}


def automaton():
    bounds, values, edges = cells()
    cases = {}
    for scope in ("phi", "sqrt5", "both"):
        for omitted in (1, 0, 2):
            for mask in ("none", "phi", "wide", "narrow", "phi+wide", "phi+narrow"):
                forbidden = set()
                if "phi" in mask:
                    forbidden.update(("phi_A", "phi_B", "phi_C"))
                forbidden.update(set(mask.split("+")) & {"wide", "narrow"})
                allowed = {i for i, (a, b, _, labels) in enumerate(values)
                           if (scope == "sqrt5" or a != omitted) and (scope == "phi" or b != omitted)
                           and not forbidden.intersection(labels)}
                graph = {i: [j for j in edges[i] if j in allowed] for i in sorted(allowed)}
                cyc = components(graph)
                live = set().union(*(set(group) for group in cyc))
                paths = dict.fromkeys(graph, 1)
                horizon = {}
                for k in range(1, 33):
                    if k in (1, 2, 4, 8, 16, 32):
                        horizon[str(k)] = [sum(count > 0 for count in paths.values()), sum(paths.values())]
                    paths = {u: sum(paths[v] for v in nxt) for u, nxt in graph.items()}
                classified = [{"cells": group, **witness(group, graph, values, bounds)} for group in cyc]
                interior = {u for group in classified if group["interior_cycle"] for u in group["cells"]}
                cases[f"{scope}:{omitted}:{mask}"] = {
                    "admissible_initial_cells": len(graph), "path_census": horizon,
                    "cycle_reachable": sum(bool(reachable(graph, u) & live) for u in graph),
                    "interior_cycle_reachable": sum(bool(reachable(graph, u) & interior) for u in graph),
                    "cyclic_components": classified,
                }
    return {"partition_cells": [[str(a), str(b), *v, list(e)] for (a, b), v, e in zip(bounds, values, edges)],
            "cell_columns": ["left_open", "right_open", "phi_trit", "sqrt5_trit", "carry", "bands", "successors"],
            "path_census_columns": ["starting_cells", "cell_itineraries"], "cases": cases,
            "boundary_policy": "rational endpoints excluded for actual irrational cuts; symbolic boundary cycles can survive"}


def sign_bracket(seed, root):
    if root == "phi":
        norm = seed * seed - seed - 1
        low, high = seed + F(RLO - 1, 2), seed + F(RHI - 1, 2)
    else:
        norm = seed * seed - 5
        low, high = seed + RLO, seed + RHI
    a, b = sorted((F(norm, low), F(norm, high)))
    check(sgn(a) == sgn(b) == sgn(norm), "signed convergent error")
    return norm, a, b


def compare_convergent(k, src, seed):
    d0 = seed.denominator
    horizon, power = 0, 1
    while 3 * power <= d0 * d0:
        horizon, power = horizon + 1, 3 * power
    ph = seed if src == "phi" else F(1 + seed, 2)
    sq = seed if src == "sqrt5" else 2 * seed - 1
    errors = {}
    for root, candidate in (("phi", ph), ("sqrt5", sq)):
        norm, lo, hi = sign_bracket(candidate, root)
        errors[root] = {"norm": str(norm), "seed_minus_root": [str(lo), str(hi)]}
    d, entries = 1, []
    for n in range(horizon + 5):
        p, q, c = paired(d)
        p0, q0 = floor(d * ph), floor(d * sq)
        u0, v0 = d * ph - p0, d * sq - q0
        bands = flags(d, p, q)
        candidate_bands = [name for name, (a, b) in BANDS.items()
                           if (a < u0 < b if name.startswith("phi_") else a <= v0 <= b)]
        # Seed margins are signed distance from each lower and upper endpoint.
        margins = {name: [str((u0 if name.startswith("phi_") else v0) - a),
                          str(b - (u0 if name.startswith("phi_") else v0))]
                   for name, (a, b) in BANDS.items()}
        entries.append([n, p0 - p, q0 - q, q0 + d - 2 * p0 - c, bands, candidate_bands, margins])
        d *= 3
    return {"k": k, "seed": str(seed), "horizon": horizon, "errors": errors, "rows": entries}


def convergents():
    fib, pell = [], []
    a, b = 1, 1
    pprev, p, qprev, q = 1, 2, 0, 1
    for k in range(1, PARAMETERS["convergents_per_family"] + 1):
        fib.append(compare_convergent(k, "phi", F(b, a)))
        pell.append(compare_convergent(k, "sqrt5", F(p, q)))
        a, b = b, a + b
        pprev, p, qprev, q = p, 4 * p + pprev, q, 4 * q + qprev
    adverse = next(row for row in pell if row["seed"] == "2889/1292")
    q, u, period, hits = 1292, 2889 % 1292, 0, []
    start = u
    while True:
        if F(1, 8) <= F(u, q) <= F(1, 6):
            hits.append(period)
        period += 1
        u = 3 * u % q
        if u == start:
            break
        check(period <= q, "Pell orbit bound")
    check(adverse["horizon"] == 13 and period == 144 and hits == [16, 113, 115, 122],
          "adverse Pell orbit")
    return {"Fibonacci": fib, "Pell": pell, "adverse_seed": {"seed": "2889/1292", "period": period,
            "J5_hits": hits, "horizon": adverse["horizon"]},
            "columns": ["n", "P_seed_minus_P", "Q_seed_minus_Q", "carry_delta",
                        "actual_bands", "seed_bands", "seed_margins_from_lower_and_upper"]}


def compute(stage):
    if stage.startswith("cuts:"):
        _, a, b = stage.split(":")
        return cuts(int(a), int(b))
    return automaton() if stage == "automaton" else convergents()
