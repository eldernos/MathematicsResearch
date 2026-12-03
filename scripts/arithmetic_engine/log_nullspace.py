"""Exact finite schedule cells and linear exclusions for log search."""

from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import prod

import representation_synthesis as exact

from .phase44 import receipt_rational


def chamber_schedules(rows, size, clock, bands, cap):
    """One rational left endpoint for every joint floor cell in the given box."""
    scales = [F(clock), *(1 / point for point in bands)]
    counts, choices = [], []
    for group in exact.array(rows, "cutoff groups", 1, size):
        count, lo, hi = exact.array(group, "group size and closed slope interval", 3, 3)
        count = exact.integer(count, "group size", 1, size)
        lo, hi = exact.rational(lo), exact.rational(hi)
        if not 0 < lo <= hi or any(hi*s//1 > cap for s in scales):
            raise ValueError("group slopes must be positive and keep all cutoffs within max_cutoff")
        points = {lo}
        for scale in scales:
            points.update(i/scale for i in range(lo*scale//1 + 1, hi*scale//1 + 1))
        counts.append(count)
        choices.append(sorted(points))
    if sum(counts) != size:
        raise ValueError("cutoff group sizes must sum to support size")
    if prod(map(len, choices)) > 4096:
        raise ValueError("schedule chamber box exceeds 4096 cells")
    return {tuple(s for count, s in zip(counts, slopes) for _ in range(count)) for slopes in product(*choices)}


@lru_cache(maxsize=128)
def target_enclosure(items, terms):
    return exact.target_enclosure(dict(items), terms)


def named_system(spec):
    target = exact.exponent_vector(spec["target"])
    nodes = exact.node_vector(spec["nodes"], 64)
    slopes = exact.rational_vector(spec["slopes"])
    bands = exact.rational_vector(spec["zero_bands"])
    if len(nodes) != len(slopes) or any(s <= 0 for s in slopes) or any(t <= 0 for t in bands):
        raise ValueError("invalid log exclusion schedule")
    if any(s//t > exact.LOG_IDENTITY_LIMIT for s in slopes for t in bands):
        raise ValueError("log exclusion cutoff exceeds exact limit")
    primes, valuations = exact.log_system(nodes, set(target))
    order = exact.integer(spec["moment"], "moment", 0, 16)
    rows = [list(row) + [target.get(p, 0)] for p, row in zip(primes, valuations)]
    names = [f"valuation {p}" for p in primes]
    for j in range(1, order+1):
        rows.append([x**j for x in nodes] + [0])
        names.append(f"moment {j}")
    for t in bands:
        rows.append([exact.logarithm_prefix(x, s//t) for x, s in zip(nodes, slopes)] + [0])
        names.append(f"zero-band {t}")
    return names, rows


def exclusion_witness(spec):
    names, rows = named_system(spec)
    width = len(spec["nodes"])
    for i, row in enumerate(rows):
        if row[-1] and not any(row[:-1]):
            return {str(i): F(1, row[-1])}
    augmented = [row + [int(i == j) for j in range(len(rows))] for i, row in enumerate(rows)]
    reduced, pivots = exact.reduced_rows(augmented, width)
    for row in reduced[len(pivots):]:
        if row[width]:
            return {str(i): a/row[width] for i, a in enumerate(row[width+1:]) if a}
    raise ArithmeticError("requested exact exclusion has a consistent system")


def linear_exclusion(spec):
    exact.fields(spec, "target nodes slopes moment zero_bands dual", required="target nodes slopes moment zero_bands dual")
    names, rows = named_system(spec)
    dual = spec["dual"]
    if not isinstance(dual, dict) or not dual or dual.keys() - {str(i) for i in range(len(rows))}:
        raise ValueError("invalid linear exclusion row indices")
    values = (dual.get(str(i), 0) for i in range(len(rows)))
    weights = [receipt_rational(value) if isinstance(value, str) else exact.rational(value) for value in values]
    combined = [sum(a*v for a, v in zip(weights, col)) for col in zip(*rows)]
    if combined != [0]*len(spec["nodes"]) + [1]:
        raise ValueError("linear exclusion must yield 0 = 1 exactly")
    return dict(status="exact_identity_verified", parameters=spec, mathematical_evidence="Finite certificate",
                theorem_ids=[], verified_hypotheses=["exact rational combination of support constraints"],
                supported_conclusions=["no weights on this support satisfy the target, moments and schedule constraints"],
                missing_hypotheses=[], witness=dict(rows=names, normalized_contradiction=combined))
