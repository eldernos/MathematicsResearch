#!/usr/bin/env python3
"""Exact replay for the Phase 49 Lambert rational carry construction."""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, isqrt
from pathlib import Path
import re
import sys


QUARTER = F(1, 4)
ODD_TOP = F(5, 16)
TOP = F(5, 8)
CUTS = (F(1, 6), F(59, 320), F(25, 128), F(1, 5), F(59, 256))
NEW = tuple(map(F, ("10999/18432", "22001/36864", "22003/36864", "17863/29568")))
WINDOWS = ((F(281, 480), F(47, 80)), (F(341, 576), F(19, 32)))
BUDGET_TWO_NEW = set(map(F, (
    "97445/165888", "66001/110592", "33001/55296", "132005/221184",
    "44003/73728", "88009/147456", "44005/73728", "18343/30720",
)))
BUDGET_THREE_NEW = set(map(F, (
    "389785/663552", "2338775/3981312", "129935/221184", "458905/774144",
    "2753495/4644864", "382873/645120", "2297303/3870720", "528025/884736",
    "3168215/5308416", "176015/294912", "58675/98304",
)))


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def v2(n):
    require(n > 0, "valuation of nonpositive integer")
    return (n & -n).bit_length() - 1


def strict_floor(x):
    return (x.numerator - 1) // x.denominator


@lru_cache(maxsize=None)
def factorizations(n):
    pairs = [(a, n // a) for a in range(2, isqrt(n) + 1) if n % a == 0]
    return tuple(pairs + [(b, a) for a, b in pairs if a != b])


def block(u, c, multipliers):
    b, a, d, j = multipliers
    return c - j * (1 - a * d * (b * u - 1))


def initial_value(f, multipliers):
    a, b, j = multipliers
    return 2 - j * (1 - 2 * a * b * (f - F(1, 2)))


def even_mesh(z):
    p = 2 * strict_floor(1 / (2 * z))
    h = 1 - p * z
    require(p >= 4 and 0 < h <= F(2, p + 2), "even mesh")
    return p, h


def canonical_initial(f):
    s = 2 * f - 1
    p, h = even_mesh(s)
    j = strict_floor(2 / h)
    multipliers = (2, p // 2, j)
    return multipliers, initial_value(f, multipliers)


def canonical_block(u, c):
    """Return the raw prescribed block, including an out-of-zone output."""
    if c <= 2:
        b = 4 if u > QUARTER else 1 // u + 1
        p, h = even_mesh(b * u - 1)
        multipliers = (b, 2, p // 2, strict_floor(c / h))
    elif u in CUTS:
        require(u == F(1, 5), "unhandled even-carry cut")
        multipliers = (6, 2, 2, 5 * c - 1)
    elif u < CUTS[1] or CUTS[3] < u < CUTS[4]:
        b = 1 // u + 1 if u < CUTS[0] else (6 if u < CUTS[1] else 5)
        p, h = even_mesh(b * u - 1)
        multipliers = (b, 2, p // 2, strict_floor(c / h))
    elif CUTS[1] < u < CUTS[2] or CUTS[4] < u:
        b = 5 if u < CUTS[2] else 4
        mesh = 4 * (1 - b * u)
        multipliers = (b, 2, strict_floor((c - 2) / mesh), 2)
    else:
        b = 6
        h = 1 - 4 * (b * u - 1)
        multipliers = (b, 2, 2, strict_floor(c / h))
    require(min(multipliers) >= 2, "canonical block has a multiplier below two")
    return multipliers, block(u, c, multipliers)


def unit_block(d, c):
    factor = next((p for p in (16, 9) if d % p == 0), None)
    if factor is None:
        factor = next(p for p in range(5, d + 1, 2) if d % p == 0 and factorizations(p - 1))
    p = (d // factor) * (factor - 1)
    a, b = factorizations(p)[0]
    return (d + 1, a, b, c * factor - 1), F(1, factor)


def carry(prefix, r):
    require(len(prefix) == 4 * r - 1, "carry has the wrong prefix length")
    precision = 4 * r + 4
    mask = (1 << precision) - 1
    w, period = 1, 2
    for m in prefix:
        g = sum(1 << (i * period) for i in range(min(m, (precision - 1) // period + 1)))
        w = (w * g + 1) & mask
        period = min(precision, period * m)
    c = v2((w + 4) & mask) - 1
    require(c == 1 if r % 2 else 2 <= c <= 4 * r + 2, "carry bounds")
    return c


def initial_children(f):
    s = 2 * f - 1
    for p in range(4, strict_floor(1 / s) + 1):
        h = 1 - p * s
        for a, b in factorizations(p):
            for j in range(max(2, (2 - TOP) // h + 1), strict_floor(2 / h) + 1):
                yield (a, b, j), 2 - j * h


def children(u, c, lower, strict_lower):
    """Enumerate one signed block at an exact lower bound; absorb units outside."""
    if u > 0:
        b_max = strict_floor(F(5, 4) / u)
    else:
        require(u < 0, "zero residual must be absorbed before enumeration")
        b_max = (c - lower) // (-8 * u)
    for b in range(2, b_max + 1):
        z = b * u - 1
        require(z != 0, "unit residual must be absorbed before enumeration")
        p_max = strict_floor(1 / z) if z > 0 else (F(c - lower, 2) - 1) // (-z)
        for p in range(4, p_max + 1):
            h = 1 - p * z
            pairs = factorizations(p)
            if not pairs:
                continue
            j_low = max(2, (c - TOP) // h + 1)
            j_high = strict_floor((c - lower) / h) if strict_lower else (c - lower) // h
            for j in range(j_low, j_high + 1):
                for a, d in pairs:
                    yield (b, a, d, j), c - j * h


def fixed(u):
    a, d = u.numerator, u.denominator
    if not 0 < u < TOP:
        return False
    for z in range(1, (d - 1) // 4 + 1):
        if (d - 1) % z == 0 and (d + z) % a == 0 and factorizations((d - 1) // z):
            return True
    return False


def positive_certificate(f, budget):
    """Return a complete failed tree or None if this budget cannot exclude f."""
    rows = []

    def visit(prefix, u, r):
        if 24 % u.denominator == 0:
            rows.append((r, prefix, u, "G"))
            return True
        if r > budget or fixed(u) or u.numerator == 1:
            return False
        c = carry(prefix, r)
        edges = list(children(u, c, F(0), True))
        rows.append((r, prefix, u, str(c) if edges else "range"))
        return all(visit(prefix + ms, v, r + 1) for ms, v in edges)

    if all(visit(ms, u, 1) for ms, u in initial_children(f)):
        return rows
    return None


def prime_factors(n):
    result = []
    for d in range(2, isqrt(n) + 1):
        if d * d > n:
            break
        e = 0
        while n % d == 0:
            n //= d
            e += 1
        if e:
            result.append((d, e))
    if n > 1:
        result.append((n, 1))
    return result


def prior_roster():
    root = Path(__file__).resolve().parents[1]
    note = (root / "notes/phase48/w2-b-lambert-deep-sonnet.md").read_text(encoding="utf-8")
    roster = note.split("### 6.4 ", 1)[1].split("Budget profile", 1)[0]
    expected = {F(int(a or short), int(d)): int(depth) if depth else 1
                for a, short, d, depth in re.findall(
                    r"\\tfrac(?:\{(\d+)\}|(\d))\{(\d+)\}(?:\((\d)\))?", roster)}
    require(len(expected) == 95 and not set(NEW) & expected.keys(), "roster data")
    expected.update(dict.fromkeys(NEW, 1))
    return expected


def roster_replay(show_trees):
    expected = prior_roster()
    profile = Counter()
    deep_leaves = Counter()
    primes = set()
    odds = set()
    for f, depth in sorted(expected.items()):
        q = f.denominator
        factors = prime_factors(q)
        primes.update(p for p, _ in factors)
        odds.add(q >> v2(q))
        require(positive_certificate(f, depth - 1) is None if depth else True, "budget is not minimal")
        rows = positive_certificate(f, depth)
        require(rows is not None, "root did not die: " + str(f))
        profile[depth] += 1
        if depth >= 2:
            deep_leaves.update(tag for _, _, _, tag in rows if tag in {"G", "range"})
        if f in NEW:
            require(not any(a <= f <= b for a, b in WINDOWS), "new exclusion lies in a forced window")
            print("new", f, "stems", ", ".join(f"{ms[-1]}:{u}:{tag}" for _, ms, u, tag in rows if len(ms) == 3))
        if show_trees:
            print("tree", f, "budget", depth, "factorization", factors)
            for r, ms, u, tag in rows:
                print(" ", r, ms, str(u), tag)
    require(profile == {0: 12, 1: 59, 2: 23, 3: 5}, "budget profile")
    require(primes == {2, 3, 5, 7, 11}, "prime supports")
    print("roster", len(expected), "budget profile", sorted(profile.items()), "prime support", sorted(primes))
    print("roster odd parts", sorted(odds), "v2 range", min(v2(f.denominator) for f in expected),
          max(v2(f.denominator) for f in expected), "deep leaves", sorted(deep_leaves.items()))


def initial_preimages(u):
    for p in range(4, 2 // u - 1, 2):
        for h in positive_inverse_meshes(u, 2, p):
            yield F(1, 2) + (1 - h) / (2 * p)


def odd_preimages(v):
    for p in range(4, 2 // v - 1, 2):
        for h in positive_inverse_meshes(v, 1, p):
            z = (1 - h) / p
            yield (1 + z) / 4
            for b in reciprocal_bases(z, QUARTER):
                yield (1 + z) / b


def positive_inverse_meshes(v, c, p):
    j_min = max(2, strict_floor((c - v) * (p + 2) / 2) + 1)
    for j in range(j_min, (c - v) // v + 1):
        yield (c - v) / j


def reciprocal_bases(z, upper):
    return range((1 + z) // upper + 1, 1 // z + 2)


def carry_three_preimages(v):
    candidates = set()
    for p in range(6, 2 // v - 1, 2):
        for h in positive_inverse_meshes(v, 3, p):
            z = (1 - h) / p
            candidates.update((1 + z) / b for b in reciprocal_bases(z, CUTS[0]))
            candidates.update(((1 + z) / 6, (1 + z) / 5))
    for j in range(2, (3 - v) // v + 1):
        candidates.add((1 + (1 - (3 - v) / j) / 4) / 6)
    for t in range(2, (1 - v) // v + 1):
        z = -(1 - v) / (4 * t)
        candidates.update(((1 + z) / 4, (1 + z) / 5))
    if v == F(1, 5):
        candidates.add(v)
    return {u for u in candidates if 0 < u < QUARTER and (u not in CUTS or u == F(1, 5))
            and canonical_block(u, 3)[1] == v}


def budget_classification(budget):
    grid = {F(a, 24) for a in range(1, 8)}

    def all_children_dead(u, c, dead):
        if 24 % u.denominator == 0:
            return True
        if u.numerator == 1:
            return False
        return all(dead(v) for _, v in children(u, c, F(0), True))

    def terminal_dead(u):
        return 24 % u.denominator == 0

    @lru_cache(maxsize=None)
    def third_dead(u):
        return all_children_dead(u, 1, terminal_dead) if budget == 3 else terminal_dead(u)

    @lru_cache(maxsize=None)
    def middle_dead(u):
        return all_children_dead(u, 3, third_dead)

    def early_dead(u):
        return all_children_dead(u, 1, middle_dead)

    third = grid.copy()
    if budget == 3:
        for v in {u for u in grid if u <= QUARTER} | {F(1, 3)}:
            third.update(odd_preimages(v))
        third = {u for u in third if third_dead(u)}
    middle = set(CUTS) - {F(1, 5)} | {v for v in grid if v < QUARTER}
    for v in third:
        middle.update(carry_three_preimages(v))
    middle = {u for u in middle if middle_dead(u)}
    early = grid.copy()
    for v in middle | {QUARTER, F(1, 3)}:
        early.update(odd_preimages(v))
    early = {u for u in early if early_dead(u)}
    candidates = {F(7, 12)}
    for u in early:
        candidates.update(initial_preimages(u))
    excluded = {f for f in candidates if positive_certificate(f, budget) is not None}
    prior = {f for f, depth in prior_roster().items() if depth <= budget}
    require(prior <= excluded, "bounded-budget roster omitted a prior exclusion")
    new = excluded - set(prior_roster())
    if budget == 2:
        require((len(third), len(middle), len(early), len(candidates), len(excluded)) ==
                (7, 10, 65, 927, 102), "exact budget-two counts")
        require(new == BUDGET_TWO_NEW, "new budget-two roster")
        require(sum(positive_certificate(f, 1) is not None for f in excluded) == 71, "budget-one cross-check")
    else:
        require((len(third), len(middle), len(early), len(candidates), len(excluded)) ==
                (41, 19, 77, 959, 118), "exact budget-three counts")
        require(new == BUDGET_TWO_NEW | BUDGET_THREE_NEW, "new budget-three roster")
        require(sum(positive_certificate(f, 2) is not None for f in excluded) == 102, "budget-two cross-check")
    print("budget", budget, "candidate counts", len(third), len(middle), len(early), len(candidates))
    print("exact budget", budget, len(excluded), "max denominator", max(f.denominator for f in excluded))
    print("new relative to 99 prior exclusions", len(new), ", ".join(map(str, sorted(new))))
    print("complete roster", ", ".join(map(str, sorted(excluded))))


def short_inclusion(f, budget):
    def visit(prefix, u, r):
        if 24 % u.denominator == 0:
            return None
        if fixed(u) or u.numerator == 1 or (u.denominator % 2 and r % 2 and 0 < u < ODD_TOP):
            return prefix, u
        if r > budget:
            return None
        for ms, v in children(u, carry(prefix, r), F(0), True):
            result = visit(prefix + ms, v, r + 1)
            if result is not None:
                return result
        return None

    for prefix, u in initial_children(f):
        result = visit(prefix, u, 1)
        if result is not None:
            return result
    return None


def small_valuation():
    seeds = {QUARTER, F(1, 6), F(7, 30), F(7, 36)}
    second_block_preimages = set(odd_preimages(F(1, 6)))
    candidates = {f for u in seeds | second_block_preimages for f in initial_preimages(u)
                  if v2(f.denominator) <= 4} | {F(7, 12)}
    excluded = set()
    for f in sorted(candidates):
        if positive_certificate(f, 2) is not None:
            excluded.add(f)
        else:
            require(short_inclusion(f, 2) is not None, "small-valuation candidate unresolved: " + str(f))
    print("v2<=4 classification", len(second_block_preimages), "odd preimages of 1/6,",
          len(candidates), "frequency candidates, exclusions", ", ".join(map(str, sorted(excluded))))
    for f in sorted(candidates):
        if f not in excluded and v2(f.denominator) <= 3:
            print("small-valuation inclusion", f, short_inclusion(f, 2))
    return candidates


def constructive_replay():
    odd_blocks = even_blocks = unit_blocks = 0
    for d in range(1, 141):
        if 24 % d:
            for c in (1, 2, 3, 4, 17, 426):
                ms, v = unit_block(d, c)
                require(min(ms) >= 2 and block(F(1, d), c, ms) == v and fixed(v), "unit absorber")
                unit_blocks += 1
        for a in range(1, (5 * d - 1) // 16 + 1):
            if gcd(a, d) != 1 or d % 2 == 0:
                continue
            u = F(a, d)
            ms, v = canonical_block(u, 1)
            require(0 < v < QUARTER and d % v.denominator == 0 and ms[1] == 2, "odd step")
            odd_blocks += 1
            if u < QUARTER:
                for c in (2, 3, 4, 7, 12, 17, 426):
                    ms, v = canonical_block(u, c)
                    require(0 < v < ODD_TOP and v != QUARTER and d % v.denominator == 0,
                            f"even step {u}, {c}, {ms}, {v}")
                    even_blocks += 1
    bad = small_valuation()
    starts = 0
    for q in range(1, 501):
        if v2(q) > 3:
            continue
        for a in range(q // 2 + 1, (5 * q - 1) // 8 + 1):
            if gcd(a, q) != 1 or F(a, q) in bad:
                continue
            f = F(a, q)
            prefix, u = canonical_initial(f)
            require(0 < u < ODD_TOP and u != QUARTER and v2(u.denominator) <= 1, "initial transition")
            for r in range(1, 9):
                ms, v = canonical_block(u, carry(prefix, r))
                require(0 < v < (QUARTER if r % 2 else ODD_TOP) and v != QUARTER, "causal run")
                require(v.denominator % 2 and u.denominator % v.denominator == 0, "denominator descent")
                prefix += ms
                u = v
            starts += 1
    print("constructive replay", odd_blocks, "odd blocks", even_blocks, "even blocks", unit_blocks,
          "unit blocks", starts, "causal frequency prefixes")


def signed_control():
    prefix = (5,) + (2,) * 1706
    u = F(1, 5)
    first_signed = None
    for r in range(426, 0, -1):
        c = carry(prefix[:4 * r - 1], r)
        v = (5 * 2 - c + u) / 16
        require(block(v, c, (2, 2, 2, 2)) == u, "signed backward identity")
        if r == 426:
            require(c == 12 and v == F(-9, 80), "signed residual at 426")
            first_signed = v
        else:
            require(0 < v < TOP, "unexpected earlier signed residual")
        if r == 425:
            require(v == F(711, 1280), "preceding residual")
            require(((2, 2, 2, 2), first_signed) in children(v, c, F(-1), False), "signed edge missing")
            require(all(w != first_signed for _, w in children(v, c, F(0), True)), "positive edge leaked")
        u = v
    f = F(1, 2) + F(1, 20) - (2 - u) / 40
    require(initial_value(f, prefix[:3]) == u and f.denominator == 25 * 2**1707, "signed initial stem")
    print("signed control", F(711, 1280), "to", first_signed, "to", F(1, 5), "denominator 25*2^1707")


if __name__ == "__main__":
    require(sys.argv[1:] in ([], ["--trees"], ["--budget-two"], ["--budget-three"]),
            "usage: phase49_c_lambert_global_sol.py [--trees | --budget-two | --budget-three]")
    if sys.argv[1:] in (["--budget-two"], ["--budget-three"]):
        budget_classification(2 if sys.argv[1] == "--budget-two" else 3)
    else:
        constructive_replay()
        roster_replay(bool(sys.argv[1:]))
        signed_control()
