#!/usr/bin/env python3
"""Exact certificates for calibrated convergence frontiers. Run with Python >= 3.11."""
from fractions import Fraction as Q
from itertools import product
from math import ceil, floor
from typing import NamedTuple

from phase29_constraint_synthesis import simplex_min, verify_lp_optimal


class Edge(NamedTuple):
    start: tuple
    raw: tuple
    end: tuple
    digit: int


class Optimum(NamedTuple):
    value: Q
    flow: list
    equality_multipliers: list
    inequality_multipliers: list


def frontier_graph(base, signed=False):
    """Moving lower monotone frontiers, or unrestricted symmetric 1/base errors."""
    if base < 2:
        raise ValueError("base must be at least 2")
    states = (-1, 0, 1) if signed else (0, 1)
    edges = []
    for c, nxt, digit in product(states, states, range(base)):
        if (c == 1 and digit != 0) or (c == -1 and digit != base - 1):
            continue
        raw = digit + base * c - nxt
        if signed or raw >= 0:
            edges.append(Edge((c,), (raw,), (nxt,), digit))
    return edges


def couple(left, right):
    """Match an output digit; signed finite paths also need compatible terminal states."""
    return [Edge(a.start + b.start, a.raw + b.raw, a.end + b.end, a.digit)
            for a in left for b in right if a.digit == b.digit]


def output_words(edges, symbols, length, gaps=None):
    """Exact graph image of a finite raw window, optionally with observed P^A-P^B."""
    if not 1 <= length <= len(symbols):
        raise ValueError("word length must fit the window")
    if gaps is not None and len(gaps) != len(symbols) + 1:
        raise ValueError("one relative prefix is required at each vertex")
    if gaps is not None and any(len(e.start) != 2 for e in edges):
        raise ValueError("relative prefixes require two coupled frontiers")

    def allowed(state, index):
        return gaps is None or state[1] - state[0] == gaps[index]

    paths = {(e.start, ()) for e in edges if allowed(e.start, 0)}
    for i, obs in enumerate(symbols):
        paths = {(e.end, word + (e.digit,) if i < length else word)
                 for state, word in paths for e in edges
                 if e.start == state and e.raw == obs and allowed(e.end, i + 1)}
    return {word for _, word in paths}


def word_counts(edges, symbols, word, lookahead, starts):
    """Count inspected windows; this does not test global consistency of the full trace."""
    if not word or starts < 0 or lookahead < 0:
        raise ValueError("invalid word, number of starts or lookahead")
    word = tuple(word)
    width = len(word) + lookahead
    covered = min(starts, max(0, len(symbols) - width + 1))
    certified = possible = unresolved = 0
    for n in range(covered):
        image = output_words(edges, symbols[n:n+width], len(word))
        if not image:
            raise ValueError(f"inconsistent window at {n}")
        certified += image == {word}
        possible += word in image
        unresolved += len(image) > 1
    return certified, possible, unresolved, starts - covered


def enclosed_word_values(base, start, length, lower, upper):
    """All base-b word integers for a limit anywhere in the closed rational interval."""
    if lower > upper or start < 0 or length < 1 or base < 2:
        raise ValueError("invalid enclosure, position, word length or base")
    scale = base ** (start + length)
    modulus = base ** length
    first, last = floor(scale * lower), floor(scale * upper)
    return {(first + j) % modulus for j in range(min(last - first + 1, modulus))}


def graph_paths(edges, length):
    if length < 1:
        raise ValueError("path length must be positive")
    paths = [(e,) for e in edges]
    for _ in range(length - 1):
        paths = [p + (e,) for p in paths for e in edges if p[-1].end == e.start]
    return paths


def flow_system(paths):
    """Columns are legal k-edge paths. Vertices are (k-1)-paths, or states for k=1."""
    if len(paths[0]) == 1:
        starts, ends = [p[0].start for p in paths], [p[0].end for p in paths]
    else:
        starts, ends = [p[:-1] for p in paths], [p[1:] for p in paths]
    vertices = sorted(set(starts) | set(ends))
    rows = [[1] * len(paths)]
    # The sum of all incidence rows vanishes.
    for vertex in vertices[:-1]:
        rows.append([int(t == vertex) - int(s == vertex) for s, t in zip(starts, ends)])
    return rows, [1] + [0] * (len(rows) - 1)


def optimum(system, constraints, objective):
    """Minimum with exact GF-76 primal/dual verification. Negate objective for maximum."""
    eqs, b_eq = system
    rows = [row for row, _ in constraints]
    rhs = [bound for _, bound in constraints]
    status, value, primal, potentials, multipliers = simplex_min(eqs, b_eq, rows, rhs, objective)
    if status != "optimal":
        raise ValueError(status)
    verify_lp_optimal(eqs, b_eq, rows, rhs, objective, value, primal, potentials,
                      multipliers, "convergence graph")
    return Optimum(value, primal, potentials, multipliers)


def check_arithmetic():
    # Independently compute quantities from rational floors at exact boundaries.
    for b in (2, 3, 5):
        graph = set(frontier_graph(b))
        signed = set(frontier_graph(b, signed=True))
        assert {e.raw[0] for e in signed} == set(range(-2, b + 2))
        for numerator in range(-2 * b * b, 2 * b * b + 1):
            x = Q(numerator, b * b)
            t = x % 1
            digit = floor(b * x) - b * floor(x)
            for r, s in product((Q(-1, b), 0, Q(1, 2 * b), Q(1, b)), repeat=2):
                a, z = x - r, x - Q(s, b)
                p, q = floor(a), floor(b * z)
                c, nxt = floor(x) - p, floor(b * x) - q
                edge = Edge((c,), (q - b * p,), (nxt,), digit)
                assert c == ceil(r - t) and edge in signed
                if 0 <= r and 0 <= s and a <= z:
                    assert edge in graph and c == int(t < r)
            for earlier, later in product((Q(-3, 2), 0, t, Q(1, b), 1, 2 + t), repeat=2):
                u, v = x - earlier, x - later
                jump = floor(v) - floor(u)
                first, last = floor(b * u), floor(b * v)
                assert last % b - first % b == last - first - b * jump
                assert (floor(v) % b != floor(u) % b) == (jump % b != 0)
                if earlier >= later:
                    assert jump == sum(later <= t + j < earlier for j in range(-3, 4))
                    if 0 <= later <= earlier <= 1:
                        assert jump == int(later <= t < earlier)
    assert enclosed_word_values(2, 0, 2, Q(-1, 4), Q(1, 4)) == {3, 0, 1}
    assert enclosed_word_values(2, 3, 2, Q(1, 2), Q(1, 2)) == {0}
    assert floor(2 * Q(3, 2)) - 2 * floor(Q(3, 4)) == 3
    assert floor(2 * Q(3, 4)) - 2 * floor(1) == -1
    for b in (2, 4):
        for u, v in product((Q(-9, 8), Q(0), Q(1, 3), Q(13, 4)), repeat=2):
            jumps = [floor(b**i * v) - floor(b**i * u) for i in range(6)]
            changes = [floor(b**i * v) % b - floor(b**i * u) % b for i in range(1, 6)]
            assert value_of(changes, b) == jumps[-1] - b**5 * jumps[0]


def value_of(word, base):
    value = 0
    for digit in word:
        value = base * value + digit
    return value


def check_decoding():
    total = 0
    for b in (2, 3, 4):
        graph = frontier_graph(b)
        images = {}
        for path in graph_paths(graph, 4):
            raw = tuple(e.raw for e in path)
            word = tuple(e.digit for e in path)
            # Construct a rational lower monotone realization of every legal path.
            x = Q(value_of(word, b), b**4)
            states = [e.start[0] for e in path] + [path[-1].end[0]]
            previous = None
            for i, c in enumerate(states):
                scale = b**i
                p = floor(scale * x) - c
                approx = max(x - Q(1, b * scale), Q(p, scale))
                assert floor(scale * approx) == p and 0 <= scale * (x - approx) <= Q(1, b)
                assert previous is None or previous <= approx
                previous = approx
            for length in range(1, 5):
                images.setdefault((raw, length), set()).add(word[:length])
            total += 1
        # Includes raw windows with no feasible completion.
        for raw in product(((a,) for a in range(b + 1)), repeat=4):
            for length in range(1, 5):
                words = output_words(graph, raw, length)
                assert words == images.get((raw, length), set()) and len(words) <= 2
                if words and any(a != (b - 1,) for a in raw[length:]):
                    assert len(words) == 1
        neutral = ((b - 1,),) * 9
        assert output_words(graph, neutral, 3) == {(0,) * 3, (b - 1,) * 3}
        assert word_counts(graph, neutral, (0,) * 3, 2, 7) == (0, 5, 5, 2)
        signed = frontier_graph(b, signed=True)
        for path in graph_paths(signed, 3):
            word = tuple(e.digit for e in path)
            end = path[-1].end[0]
            tail = Q(b - 1, b) if end == -1 else 0
            x = (value_of(word, b) + Q(tail)) / b**3
            for i, c in enumerate([e.start[0] for e in path] + [end]):
                scaled = b**i * x
                assert floor(scaled) - floor(scaled - Q(c, b)) == c
    return total


def raw_prefixes(base, initial, increments, size):
    """Only the rational first value and rational increments enter the observation."""
    a = initial
    prefixes = [floor(a)]
    for n in range(size):
        a += increments(n)
        prefixes.append(floor(base**(n + 1) * a))
    return prefixes, [v - base * u for u, v in zip(prefixes, prefixes[1:])]


def witness_frontier(x, schedule, size):
    # A0 and the term formula define this geometric series. The known closed sum x
    # is used to specify A0 for controls, never to decode a raw input.
    period = len(schedule)

    def increment(n):
        return Q(2 * schedule[n % period] - schedule[(n + 1) % period], 2**(n + 1))

    return raw_prefixes(2, x - schedule[0], increment, size)


def check_coupling():
    graph = frontier_graph(2)
    joint = couple(graph, graph)
    paths = graph_paths(joint, 3)
    system = flow_system(paths)
    target = (1, 0, 0)
    possible = {raw for raw in product(range(3), repeat=3)
                if (1, 0, 1) in output_words(graph, [(a,) for a in raw], 3)}
    assert possible == {(0, 2, 0), (0, 2, 1), (1, 0, 0), (1, 0, 1)}
    assert output_words(graph, [(0,), (0,)], 2) == {(0, 0), (0, 1)}
    assert output_words(graph, [(0,), (1,)], 2) == {(0, 1), (1, 0)}
    assert output_words(joint, [(0, 0), (0, 1)], 2) == {(0, 1)}

    def phi(edge_pair):
        e, f = edge_pair
        return int((e.digit, f.digit) == (0, 0)) - e.digit - 2 * e.start[0]

    high, minus_possible, objective = [], [], []
    for p in paths:
        h = int(p[0].raw[0] == 2)
        u = int(tuple(e.raw[1] for e in p) in possible)
        w = int(tuple(e.digit for e in p) == target)
        dc = p[0].end[0] - p[0].start[0]
        dphi = phi(p[1:]) - phi(p[:-1])
        assert h - u + dc <= w <= 1 - 2 * h + dphi
        assert -2 <= phi(p[:-1]) <= 1
        y, z, t = (e.digit for e in p)
        ten = int((y, z) == (1, 0))
        psi0 = int((y, z) == (0, 0)) - y
        psi1 = int((z, t) == (0, 0)) - z
        assert w + 2 * ten + int(y == z == 1) + int(y == z == t == 0) == 1 + psi1 - psi0
        assert h + dc <= y <= 1 - 2 * h + u + dphi
        high.append(h)
        minus_possible.append(-u)
        objective.append(w)
    rows = [(high, Q(2, 5)), (minus_possible, Q(-1, 5))]
    for row in rows:
        assert optimum(system, [row], objective).value == 0
    lo = optimum(system, rows, objective).value
    hi = -optimum(system, rows, [-v for v in objective]).value
    assert lo == hi == Q(1, 5)

    # Sharpness on actual rational series with different observed prefixes.
    half = Q(1, 2)
    x = Q(20, 31)
    pa, a = witness_frontier(x, (half, half, half, half, Q(1, 4)), 32)
    pb, b = witness_frontier(x, (half, Q(1, 4), half, half, half), 32)
    assert a == ([0, 2, 0, 2, 0] * 7)[:32] and b == ([1, 0, 0, 1, 2] * 7)[:32]
    assert sum(tuple(a[i:i+3]) in possible for i in range(5)) == 2
    assert b[:5].count(2) == 1
    y = [floor(2**(i + 1) * x) % 2 for i in range(32)]  # independent validation only
    for n in range(30):
        gaps = [pa[i] - pb[i] for i in range(n, n+4)]
        obs = list(zip(a[n:n+3], b[n:n+3]))
        assert tuple(y[n:n+3]) in output_words(joint, obs, 3, gaps)
        assert a[n] - b[n] == gaps[1] - 2 * gaps[0]
    h_count = u_count = w_count = 0
    for n in range(30):
        h_count += a[n] == 2
        u_count += tuple(b[n:n+3]) in possible
        w_count += tuple(y[n:n+3]) == target
        assert h_count - u_count - 1 <= w_count <= n + 1 - 2 * h_count + 3
    assert (h_count, u_count, w_count) == (12, 6, 6)
    assert sum(y[:30]) == 12
    for r in (0, 1, 4):
        counts = word_counts(joint, list(zip(a, b)), target, r, 30)
        cert, poss, unresolved, unread = counts
        assert cert <= w_count <= poss + unread <= cert + unresolved + unread
    _, alternating = witness_frontier(Q(2, 3), (half,), 12)
    _, neutral = witness_frontier(Q(1), (half,), 12)
    assert alternating == [0, 2] * 6 and neutral == [1] * 12 and (1, 1, 1) not in possible
    _, balanced = witness_frontier(Q(1, 9), (Q(1, 18),), 12)
    assert balanced == [0, 0, 0, 1, 1, 1] * 2
    assert sum(tuple(balanced[i:i+3]) in possible for i in range(6)) == 1
    return len(paths), possible, lo, hi


def main():
    if not __debug__:
        raise SystemExit("Run without -O to check the certificates.")
    check_arithmetic()
    print("Floor, calibration, endpoint and signed-jump checks passed.")
    path_count = check_decoding()
    print(f"Realized {path_count} four-edge paths over bases 2, 3 and 4; decoder images agree.")
    count, possible, lo, hi = check_coupling()
    print("Binary raw triples admitting output 101:", " ".join("".join(map(str, p)) for p in sorted(possible)))
    print(f"{count} coupled three-edge paths; separate minima 0, 0; joint min {lo}, max {hi}.")
    print("Period-five rational equality and both separate countermodels checked.")


if __name__ == "__main__":
    main()
