"""Bounded search for the ternary two-frequency inequality (Phase 73, §3).

For every ordinary ternary block of length N, seek Phi_N + 225 C_1 >=
7 D_N - 175. Phi uses (128, -52, -45) on the same cuts, and D counts
non-good triples wholly in the block. Only original, unrefined tenths
potentials are exported. Independent replay belongs to a separate module.
"""

from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import comb, factorial


VERSION = "proof_graph/1"
SOURCE = "work/scripts/arithmetic_engine/proof_graph.py"
MAX_TASKS = 64
QUANTIFIERS = ("Every real x and every N >= 1, on any block of N ordinary fractional "
               "ternary digits, with both Fourier terms on the same cuts.")
_GOOD = frozenset(("002", "022", "220", "200", "111"))
_H = (0, 36, 11, 2, 5, 4, 2)
_SCALE = 10**6
_DEN = 10**10
_GOAL = 70
_MAX_RANGE = 190
_ROUNDS = 3
_SPLITS = 8


def _add(p, q, weight=1):
    result = list(p) + [0] * max(0, len(q) - len(p))
    for i, coefficient in enumerate(q):
        result[i] += weight * coefficient
    return tuple(result)


def _multiply(p, q):
    result = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            result[i + j] += x * y
    return tuple(result)


def _polynomials():
    cheb = [(1,), (0, 1)]
    for _ in range(2, 19):
        cheb.append(_add(_multiply((0, 2), cheb[-1]), cheb[-2], -1))
    p = _add(_add((-45,), cheb[1], 128), cheb[2], -52)
    for i, weight in enumerate(_H):
        p = _add(p, _add(cheb[3 * i], cheb[i], -1), weight)
    return p, cheb[1], cheb[3]


_P, _T1, _T3 = _polynomials()


def _alternating(word, prefix):
    return word[:prefix] in (("02" * prefix)[:prefix], ("20" * prefix)[:prefix])


def _match(depth, prefix):
    """Minimize the true price on graph walks of period dividing two.

    A repeated pair uv has phase (3u+v)/8. At odd eighths the first
    cosines cancel and the second vanish. At even eighths both cuts
    have the same cosine. The coboundaries telescope on the walk.
    """
    candidates = []
    for u, v in product(range(3), repeat=2):
        pair = str(u) + str(v)
        rotations = (pair * depth, pair[::-1] * depth)
        bad = sum(word[:3] not in _GOOD for word in rotations)
        if not bad:
            continue
        j = 3 * u + v
        first = (2, 0, -2, 0, 2)[j // 2] if j % 2 == 0 else 0
        second = (2, 0, -2, 0)[j % 4]
        total = 128 * first - 52 * second - 90 + 225 * pair.count("1")
        candidates.append((Fraction(total, bad), pair, rotations))
    price, period, words = min(candidates)
    # Both phases must have c = 0, so local matching uses constant
    # and linear coefficients at zero, with the same two active shifts.
    if (any(int(word[:2], 3) % 4 != 2 or not _alternating(word, prefix)
            for word in words) or price != _P[0] or 10 * price != _GOAL):
        raise ArithmeticError("unsupported extremal orbit")
    response = _T1[1] - _T3[1]
    slope, remainder = divmod(-_P[1], response)
    if remainder or not 0 <= slope <= 24:
        raise ArithmeticError("no admissible integral slope")
    return dict(period=period, edges=[int(word[:depth], 3) for word in words],
                price_tenths=10 * _P[0], derivative=_P[1],
                derivative_per_slope=response, matched_slope=slope)


def _zero_orbit(depth, prefix, slope):
    """Check the zero-cost walk from Phase 72 and suggest a prefix.

    At .00220022... = 1/10, r = cos(pi/5) satisfies 4r²-2r-1 = 0.
    T3(r) = 1/2-r and T3'(r) = 6r. Both P and P' vanish by the square
    factor. Report the remaining terms as coefficients in (1, r).
    """
    period = "0022"
    words = [(period * 3)[i:i + depth] for i in range(4)]
    if any(w[:3] not in _GOOD for w in words):
        raise ArithmeticError("expected a zero-price good orbit")
    left = slope * _alternating(words[0], prefix)
    right = slope * _alternating(words[1], prefix)
    inactive = next(k for k in range(1, 4) if not any(_alternating(w, k) for w in words))
    return dict(period=period, edges=[int(w, 3) for w in words],
                twice_value=[-right, 2 * (left + right)], derivative=[left, -6 * right],
                first_inactive_prefix=inactive)


def _parameters(depth, prefix, slope, *, allow_auto=False):
    if type(depth) is not int or not 3 <= depth <= 6:
        raise ValueError("depth must be an integer from 3 through 6")
    if type(prefix) is not int or not 1 <= prefix < depth:
        raise ValueError("prefix must be an integer from 1 through depth-1")
    if allow_auto and type(slope) is str and slope == "auto":
        slope = _match(depth, prefix)["matched_slope"]
    if type(slope) is not int or not 0 <= slope <= 24:
        raise ValueError("slope must be an integer from 0 through 24")
    return depth, prefix, slope


def domain(spec: dict) -> list[dict]:
    """Resolve 'auto' and deduplicate by the resulting numeric profile."""
    if type(spec) is not dict or spec.keys() != {"profiles"}:
        raise ValueError("expected exactly the profiles field")
    profiles = spec["profiles"]
    if type(profiles) is not list or not 1 <= len(profiles) <= MAX_TASKS:
        raise ValueError("expected a list of 1 through 64 profiles")
    tasks = set()
    for row in profiles:
        if type(row) is not list or len(row) != 3:
            raise ValueError("each profile must be [depth, prefix, slope]")
        tasks.add(_parameters(*row, allow_auto=True))
    return [dict(depth=d, prefix=k, slope=s) for d, k, s in sorted(tasks)]


def _floor(p, a, b, denominator):
    """Lower bound in millionths on [a/d, b/d] by Bernstein coefficients."""
    n = len(p) - 1
    coefficients = [p[n]]
    power = 1
    # Homogenize Horner's rule with (a+bw) and d(1+w).
    for j in range(1, n + 1):
        power *= denominator
        old = coefficients
        constant = power * p[n - j]
        coefficients = [comb(j, i) * constant for i in range(j + 1)]
        for i, value in enumerate(old):
            coefficients[i] += a * value
            coefficients[i + 1] += b * value
    return min(_SCALE * x // (power * comb(n, i)) for i, x in enumerate(coefficients))


_PI_LO = Fraction(314159265358979, 10**14)


@lru_cache(maxsize=1)
def _check_bounds():
    """Reconstruct the Phase 72 square factor and both global signs."""
    factor = (-1, -2, 4)
    q = (7, -100, 468, 56, -4976, 5824, 21280, -28288, -50560,
         55296, 70656, -49152, -53248, 16384, 16384)
    if (_multiply(_multiply(factor, factor), q) != _P
            or any(_floor(q, j, j + 1, 32) <= 0 for j in range(-16, 32))
            or _floor(_add(_P, (225,)), -2, -1, 2) < 0):
        raise ArithmeticError("invalid global sign certificate")

    def atan(q, count):
        return sum(Fraction((-1)**i, (2 * i + 1) * q**(2 * i + 1)) for i in range(count))

    # Machin's identity, alternating series and a degree-25 Taylor bound.
    lo = 16 * atan(5, 14) - 4 * atan(239, 15)
    hi = 16 * atan(5, 15) - 4 * atan(239, 14)
    error = Fraction(1, 10**14)
    if not _PI_LO < lo < hi < _PI_LO + error < Fraction(22, 7):
        raise ArithmeticError("invalid pi enclosure")
    if error + Fraction(22, 7)**26 * Fraction(1, factorial(26)) >= Fraction(1, _DEN):
        raise ArithmeticError("cosine error budget exceeded")


@lru_cache(maxsize=2048)
def _endpoint(j, size):
    """Enclose cos(2 pi j/size) for a folded endpoint in [0, 1/2]."""
    z = _PI_LO * Fraction(2 * j, size)
    value = sum((-1)**i * z**(2 * i) * Fraction(1, factorial(2 * i)) for i in range(13))
    lower = (value * _DEN) // 1
    return max(-_DEN, lower - 1), min(_DEN, lower + 2)


def _cell(j, size):
    lo, hi = _endpoint(min(j, size - j), size)
    lo2, hi2 = _endpoint(min(j + 1, size - j - 1), size)
    a = -_DEN if 2 * j <= size <= 2 * (j + 1) else min(lo, lo2)
    b = max(hi, hi2)
    # Both closed thirds include the common boundary with cosine -1/2.
    if size <= 3 * j < 2 * size:
        return a, min(b, -(_DEN // 2))
    return max(a, -(_DEN // 2)), b


@lru_cache(maxsize=8192)
def _cost(a, b, middle, left, right):
    p = _add(_add(_add(_P, (225 * middle,)), _T1, left), _T3, -right)
    if a < 0 < b:
        bound = min(_floor(p, a, 0, _DEN), _floor(p, 0, b, _DEN))
    else:
        bound = _floor(p, a, b, _DEN)
    # This improvement is justified only for the uncorrected polynomial.
    return bound if left or right else max(0, bound)


def _graph(depth, prefix, slope, split=()):
    """Split a vertex v into v0, v1 and v2 only when requested.

    Keep the old index for v0. Give v1 and v2 fresh indices in sorted
    vertex order. An incoming edge to v then reads one more trit.
    """
    size = 3**depth
    count = size // 3
    extra = {v: count + 2 * i for i, v in enumerate(sorted(split))}
    edges = []
    for j, digits in enumerate(product("012", repeat=depth)):
        word = "".join(digits)
        params = (int(word[0] == "1"), slope * _alternating(word, prefix),
                  slope * _alternating(word[1:], prefix))
        bad = int(word[:3] not in _GOOD)
        cost = _cost(*_cell(j, size), *params)
        source, target = j // 3, j % count
        if source in extra and j % 3:
            source = extra[source] + j % 3 - 1
        if target in extra:
            for t in range(3):
                sub = _cost(*_cell(3 * j + t, 3 * size), *params)
                dest = target if not t else extra[target] + t - 1
                edges.append((source, dest, max(cost, sub), bad))
        else:
            edges.append((source, target, cost, bad))
    return count + 2 * len(extra), edges


def _solve(vertices, edges, price):
    """Bellman-Ford from an implicit zero source, or a negative cycle."""
    h = [0] * vertices
    incoming = [None] * vertices
    weights = [(u, v, cost - price * bad) for u, v, cost, bad in edges]
    for _ in range(vertices):
        changed = None
        for index, (u, v, weight) in enumerate(weights):
            value = h[u] + weight
            if value < h[v]:
                h[v] = value
                incoming[v] = index
                changed = v
        if changed is None:
            return h, None

    # After V passes the last relaxation has a cycle in its ancestry.
    v = changed
    for _ in range(vertices):
        v = weights[incoming[v]][0]
    start = v
    cycle = []
    for _ in range(vertices):
        index = incoming[v]
        cycle.append(index)
        v = weights[index][0]
        if v == start:
            break
    weight = sum(weights[i][2] for i in cycle)
    if v != start or weight >= 0:
        raise ArithmeticError("invalid predecessor cycle")
    cycle.reverse()
    first = cycle.index(min(cycle))
    return None, dict(edges=cycle[first:] + cycle[:first], weight=weight,
                      bad=sum(edges[i][3] for i in cycle))


def _frontier(vertices, edges):
    """Greatest feasible millionth price, ignoring endpoint range."""
    lo, hi = 0, _GOAL * (_SCALE // 10)
    if _solve(vertices, edges, lo)[0] is None:
        return None
    if _solve(vertices, edges, hi)[0] is not None:
        return hi
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if _solve(vertices, edges, mid)[0] is None:
            hi = mid
        else:
            lo = mid
    return lo


def _tenths(vertices, edges):
    rounded = [(u, v, cost // (_SCALE // 10), bad) for u, v, cost, bad in edges]
    h, cycle = _solve(vertices, rounded, _GOAL)
    if cycle is not None:
        cycle["weight_tenths"] = cycle.pop("weight")
    return h, cycle


def _refine(depth, prefix, slope, edges, cycle):
    """Try longer memory at ambiguous vertices, never export it as a witness."""
    base = 3**(depth - 1)
    split = set()
    history = []
    for _ in range(_ROUNDS):
        candidates = {edges[i][1] for i in cycle["edges"] if edges[i][1] < base} - split
        if not candidates:
            break
        chosen = sorted(candidates)[:_SPLITS]
        history.append(chosen)
        split.update(chosen)
        vertices, edges = _graph(depth, prefix, slope, split)
        h, cycle = _tenths(vertices, edges)
        if h is not None:
            return dict(splits=history, vertices=vertices, edges=len(edges),
                        outcome="feasible", range_tenths=max(h) - min(h))
    return dict(splits=history, vertices=base + 2 * len(split), edges=len(edges),
                outcome="negative_cycle", negative_cycle=cycle)


def evaluate(task: dict) -> dict:
    """Search one fixed profile. Invalid tasks fail before cell enumeration."""
    try:
        if type(task) is not dict or task.keys() != {"depth", "prefix", "slope"}:
            raise ValueError("expected exactly depth, prefix and slope")
        depth, prefix, slope = _parameters(**task)
    except ValueError as exc:
        return dict(status="rejected", reason=str(exc), witness=None, metrics={}, missing=[])
    _check_bounds()
    orbit = _match(depth, prefix)
    zero = _zero_orbit(depth, prefix, slope)
    residual = orbit["derivative"] + slope * orbit["derivative_per_slope"]
    orbit["residual_derivative"] = residual
    vertices, edges = _graph(depth, prefix, slope)
    metrics = dict(version=VERSION, source=SOURCE, scope=QUANTIFIERS,
                   vertices=vertices, edges=len(edges), extremizer=orbit, zero_orbit=zero,
                   certified_millionths=_frontier(vertices, edges))
    missing = ["An upper estimate on the initialized orbit is still required for recurrence."]
    h, cycle = _tenths(vertices, edges)
    witness = None
    if cycle is not None:
        metrics["negative_cycle"] = cycle
        metrics["refinement"] = _refine(depth, prefix, slope, edges, cycle)
        if residual:
            # Both exact orbit edges are tight. Each contains a two-sided
            # neighborhood of c=0 on which its graph difference is fixed.
            status = "rejected"
            reason = ("Nonzero derivative at the tight 02 orbit excludes this slope "
                      "for a finite word potential at price 7.")
        elif zero["twice_value"][1]:
            # P vanishes on every edge of 0022, so summing forces equality
            # throughout. The first difference would have to be irrational.
            status = "rejected"
            reason = ("The tight 0022 orbit forces an irrational difference between "
                      "integer potential entries. Use a longer alternating prefix.")
        elif metrics["refinement"]["outcome"] == "feasible":
            status = "inconclusive"
            reason = ("Longer memory clears the negative cycle, but the original rounded "
                      "bounds do not yield an exportable potential.")
        else:
            status = "inconclusive"
            reason = ("Negative cycle in rounded lower bounds persists after local refinement. "
                      "It need not be a counterexample on the real orbit.")
        missing.append("A feasible unrefined potential at price 7 within the endpoint budget.")
    else:
        span = max(h) - min(h)
        metrics["range_tenths"] = span
        if span > _MAX_RANGE:
            status = "rejected"
            reason = "The minimum potential range for the original rounded graph exceeds 190 tenths."
            missing.append("A tighter enclosure or a different profile within the endpoint budget.")
        else:
            status = "certified"
            reason = "The original graph admits a price-7 potential within the endpoint budget."
            witness = dict(price_tenths=_GOAL, potential_tenths=h,
                           edges=len(edges), range_tenths=span)
    return dict(status=status, reason=reason, witness=witness, metrics=metrics, missing=missing)
