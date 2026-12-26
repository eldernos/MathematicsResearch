"""Exact local rule for the Phase 90 field. Polynomials map sorted label tuples to integers."""
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from math import ceil, floor, isqrt, prod


def weight(m):
    return F(2, m * 3**m)


def tail(m):
    return F(9, 8) * weight(m)


ONE = {(): 1}
SPECIAL = (
    ({(0,): 1, (1,): 1}, ONE),
    ({(0, 1): 1}, ONE),
    ({(0,): 1}, {(1,): 1}),
    ({(0, 0): 1, (0, 1): -2, (1, 1): 1}, ONE),
    ({(0,): 1}, {(1,): 15309, (): -2}),
    ({(0,): 162, (0, 1): 162, (): -31}, {(): 162}),
)


def decode(i):
    if type(i) is not int or i < 0:
        return None
    if i < len(SPECIAL):
        return SPECIAL[i]
    bits = iter(bin(i - 5)[3:])

    def natural():
        n = 0
        while next(bits) == '1':
            n += 1
        return n

    def polynomial():
        terms = defaultdict(int)
        for _ in range(natural()):
            k = natural()
            c = -(k // 2) - 1 if k % 2 else k // 2
            labels = [natural() for _ in range(natural())]
            terms[tuple(sorted(labels))] += c
        return {t: c for t, c in terms.items() if c}

    try:
        pair = polynomial(), polynomial()
    except StopIteration:
        return None
    return pair if next(bits, None) is None else None


def offer(r, w, j):
    """Width supplied by the shell, zero-based mesh j, r >= 216."""
    n = 3**r
    rank = j * (n // w) // r
    return n + 2*w*rank, ((j+1) & -(j+1)).bit_length() - 1


def variables(pair):
    return sorted({i for p in pair for t in p for i in t})


def numerator(pair, i):
    result = defaultdict(int)
    p, q = pair
    for a, u in p.items():
        for b, v in q.items():
            factor = a.count(i) - b.count(i)
            if factor:
                t = sorted(a+b)
                t.remove(i)
                result[tuple(t)] += u*v*factor
    return {t: c for t, c in result.items() if c}


def interval(p, s, radius):
    """Exact interval sum of monomials on nonnegative [s_i, s_i + radius]."""
    lo = hi = F(0)
    for t, c in p.items():
        a = c * prod((s.get(i, F(0)) for i in t), start=F(1))
        b = c * prod((s.get(i, F(0)) + radius for i in t), start=F(1))
        lo += min(a, b)
        hi += max(a, b)
    return lo, hi


def value(pair, s):
    p, q = pair
    return interval(p, s, 0)[0] / interval(q, s, 0)[0]


@dataclass(frozen=True)
class Certificate:
    axis: int
    sign: int
    c: F
    C: F
    parent: tuple
    radius: F


def certify(pair, s, m):
    if not pair or not pair[1]:
        return None
    u = tail(m)
    lo, hi = interval(pair[1], s, u)
    if lo <= 0 <= hi:
        return None
    d, D = sorted((abs(lo), abs(hi)))
    c = C = F(0)
    parent = []
    for i in variables(pair):
        parent.append((i, s.get(i, F(0))))
        lo, hi = interval(numerator(pair, i), s, u)
        C = max(C, abs(lo)/d**2, abs(hi)/d**2)
        lower = max(lo, -hi, F(0))/D**2
        if lower > c:
            c, axis, sign = lower, i, 1 if lo > 0 else -1
    if c == 0 or 2*c < C:
        return None
    return Certificate(axis, sign, c, C, tuple(parent), u)


def simplest(lo, hi):
    """One reduced fraction of smallest denominator in the closed rational interval."""
    if lo > hi:
        raise ValueError("reversed interval")
    stack = []
    while ceil(lo) > hi:
        k = floor(lo)
        stack.append(k)
        lo, hi = F(1)/(hi-k), F(1)/(lo-k)
    z = F(ceil(lo))
    while stack:
        z = stack.pop() + 1/z
    return z


def distance(x, box):
    return max(box[0] - x, x - box[1], F(0))


def extend(s, m, perm):
    result = s.copy()
    for k, i in enumerate(perm):
        result[i] = result.get(i, F(0)) + weight(m+2*k)
    return result


@dataclass(frozen=True)
class Decision:
    certificate: Certificate
    cap: int
    margin: F
    enlarged: tuple
    threat: F | None
    candidates: tuple
    images: tuple
    choice: int


def guard(pair, s, m, w, saved=None):
    """None means ordinary score. Reuse a certificate only for the same index."""
    if not pair or not pair[1]:
        return None
    labels = variables(pair)
    if not labels or labels[-1] >= w or len(labels) >= w:
        return None
    cert = saved or certify(pair, s, m)
    if not cert:
        return None
    for i, x in cert.parent:
        if not x <= s.get(i, F(0)) <= x + cert.radius - tail(m):
            raise ValueError("outside certified box")
    a = weight(m)
    g = cert.c*a/4
    A = max(F(1), 4*cert.C)
    cap = isqrt(floor(1/(A*a)))
    center = value(pair, s)
    radius = cert.C*tail(m) + g
    enlarged = center - radius, center + radius
    z = simplest(*enlarged)
    threat = z if z.denominator <= cap else None

    i = cert.axis
    j = next(k for k in range(w) if k not in labels)
    rest = tuple(k for k in range(w) if k not in (i, j))
    candidates = (i, j) + rest, (j, i) + rest
    radius = cert.C * tail(m+2*w)
    images = []
    for perm in candidates:
        y = value(pair, extend(s, m, perm))
        images.append((y-radius, y+radius))
    if max(images[0][0]-images[1][1], images[1][0]-images[0][1]) <= 2*g:
        return None
    choice = 0 if threat is None else max(range(2), key=lambda k: distance(threat, images[k]))
    return Decision(cert, cap, g, enlarged, threat, candidates, tuple(images), choice)
