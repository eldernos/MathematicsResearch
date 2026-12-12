"""Exact replay for the Phase 60 ternary floors exchange."""

import ast
from bisect import bisect_left
from collections import Counter, deque
from fractions import Fraction as R
from math import comb, gcd, isqrt
from pathlib import Path
import sys


PHI = tuple((R(a, 1000), R(b, 1000)) for a, b in ((345, 419), (669, 709), (172, 212)))
WIDE = (R(4, 81), R(1, 2))
NARROW = (R(0), R(1, 20000))
SCALE = 10**12
ROOT = isqrt(5 * SCALE**2)
SQRT5 = (R(ROOT, SCALE), R(ROOT + 1, SCALE))


def check(ok, label):
    if not ok:
        raise ValueError(label)


def audit(source):
    for node in ast.walk(ast.parse(source)):
        check(not isinstance(node, (ast.Div, ast.Assert)), type(node).__name__)
        if isinstance(node, ast.Constant):
            check(type(node.value).__name__ not in ("float", "complex"), "inexact literal")
        for attr in ("id", "attr", "arg", "name", "asname"):
            check(getattr(node, attr, None) not in ("float", "complex"), "inexact name")


def audit_self():
    audit(Path(__file__).read_bytes())
    samples = ("0.0", "1j", "1 / 2", "x /= 2", "assert x", "float(1)",
               "complex(1)", "builtins.float(1)", "from builtins import complex as z")
    for sample in samples:
        try:
            audit(sample)
        except ValueError:
            continue
        raise ValueError(("AST audit accepted", sample))
    print("AST audit", len(samples), "negative fixtures")


def paired(q):
    radicand = 5 * q * q
    s = isqrt(radicand)
    p = (q + s) // 2
    c = s + q - 2 * p
    check(s * s < radicand < (s + 1)**2, "companion bracket")
    check((2 * p - q)**2 < radicand < (2 * p - q + 2)**2, "phi bracket")
    check(c in (0, 1), "carry")
    return p, s, c


def trits(value, count):
    return tuple(value // 3**i % 3 for i in reversed(range(count)))


def check_floors():
    prefixes = [paired(3**n) for n in range(2051)]
    trit_pairs = [(pp - 3*p, ss - 3*s) for (p, s, _), (pp, ss, _) in zip(prefixes, prefixes[1:])]
    counts = Counter()
    norms = []
    wide_successor = {1: 3, 3: 4, 4: 2, 2: 1}
    previous_odd = None
    run = longest = 0
    for n, (p, s, c) in enumerate(prefixes[:2049]):
        q = 3**n
        f, d, m = q*q + p*q - p*p, 5*q*q - s*s, 4*p - 2*q + 1
        g = gcd(f, m)
        check(0 < f < 2*p - q + 1 and 0 < d < 2*s + 1 and m > 0, ("norms", n))
        check(16*f + (m - 1)**2 == 20*q*q, ("norm elimination", n))
        check(m % 2 == 1 and g == gcd(m, 20*q*q - 1) and gcd(g, 30) == 1, ("g", n))
        check(d == 4*f - c*m and gcd(f, d) == (g if c else f), ("branch gcd", n))
        if n:
            check((g % 11 == 0) == (n % 5 == 4 and p % 11 == 10), ("11 mark", n))
        a, b = trit_pairs[n]
        check(0 <= a < 3 and 0 <= b < 3 and b == 2*a + prefixes[n+1][2] - 3*c,
              ("digit transport", n))
        r, t = R(p*p % q, q), R(s*s % q, q)
        is_wide = WIDE[0] <= t <= WIDE[1] and n >= 4
        j = (d + s*s % q) // q
        counts["carry", c] += 1
        counts["nonunit", c] += g > 1
        counts["A"] += any(l < r < h for l, h in PHI) and n >= 10
        counts["N"] += NARROW[0] <= t <= NARROW[1] and n >= 12
        odd = False
        if is_wide:
            even = (s*s % q) % 2 == 0
            two_p, two_s, _ = prefixes[n+2]
            check(1 in trits(two_s - 9*s, 2), ("wide companion", n))
            check(even == (c % 2 == j % 2) == (1 in trits(two_p - 9*p, 2)), ("wide parity", n))
            counts["wide", even] += 1
            odd = not even
            if odd:
                check(j in wide_successor, ("odd wide branch", n))
                if previous_odd is not None:
                    check(j == wide_successor[previous_odd], ("odd wide transition", n))
        previous_odd = j if odd else None
        run = run + 1 if odd else 0
        longest = max(longest, run)
        norms.append((f, d, g))

    last_two = None
    for n, (a, _) in enumerate(trit_pairs[:2049]):
        if a == 1:
            last_two = None
        if a == 2:
            if last_two is not None:
                check(gcd(norms[last_two][2], norms[n][2]) == 1, ("adjacent return", last_two, n))
                counts["adjacent"] += 1
            last_two = n

    for n in range(2, 257):
        q = 3**n
        p, s, c = prefixes[n]
        f, d, _ = norms[n]
        for m in range(1, n):
            a = 3**(n-m)
            pp, ss, _ = prefixes[m]
            ff, dd, _ = norms[m]
            w_p, w_s = p - a*pp, s - a*ss
            check(0 <= w_p < a and 0 <= w_s < a and q % a == 0, ("lift bounds", m, n))
            g_p, g_s = w_p*(2*p - q - w_p), w_s*(2*s - w_s)
            check(f + g_p == a*a*ff and d + g_s == a*a*dd, ("return norm", m, n))
            check(5*q*q - (s-c)**2 == 4*f, ("cross norm", n))
            for old, new, j, k in ((ff, f, f, g_p), (dd, d, d, g_s),
                                   (ff, d, d, 4*(f+g_p)-d), (dd, f, 4*f, d+g_s-4*f)):
                g = gcd(old, new)
                check(j % g == k % g == 0, ("two-cut divisibility", m, n))
            counts["two-cut"] += 1
            if 4*(n-m) >= n and 4*(n-m) <= 3*n:
                counts["proportional"] += 1
                counts["zero blocks", "phi"] += w_p == 0
                counts["zero blocks", "sqrt5"] += w_s == 0

    print("cuts 0..2048 carry 0,1", counts["carry", 0], counts["carry", 1],
          "nonunit fixed gcd", counts["nonunit", 0], counts["nonunit", 1])
    print("A, N, even wide, odd wide, longest odd run, adjacent links",
          counts["A"], counts["N"], counts["wide", True], counts["wide", False], longest, counts["adjacent"])
    print("two-cut pairs 1<=m<n<=256, proportional subset, zero blocks in subset",
          counts["two-cut"], counts["proportional"], counts["zero blocks", "phi"], counts["zero blocks", "sqrt5"])


def digits_at(u):
    c = int(2*u)
    return int(3*u), int(3*(2*u-c)), c


def map3(u):
    return 3*u % 1


def partition():
    endpoints = {R(k, 6) for k in range(7)}
    endpoints.update(x for band in PHI for x in band)
    endpoints.update(R(c+x, 2) for c in (0, 1) for band in (WIDE, NARROW) for x in band)
    for x in sorted(endpoints):
        while map3(x) not in endpoints:
            x = map3(x)
            endpoints.add(x)
    points = sorted(endpoints)
    rows = []
    for lo, hi in zip(points, points[1:]):
        a, b, c = digits_at(R(lo + hi, 2))
        left, right = 3*lo-a, 3*hi-a
        i, j = bisect_left(points, left), bisect_left(points, right)
        check(points[i] == left and points[j] == right, "partition closure")
        rows.append((a, b, c, range(i, j)))
    return points, rows


def sink_prune(graph):
    """Retain precisely the vertices admitting an infinite directed path."""
    reverse = {v: [] for v in graph}
    remaining = {v: len(nxt) for v, nxt in graph.items()}
    for v, nxt in graph.items():
        for u in nxt:
            reverse[u].append(v)
    queue = deque(v for v in graph if remaining[v] == 0)
    while queue:
        for pred in reverse[queue.popleft()]:
            remaining[pred] -= 1
            if remaining[pred] == 0:
                queue.append(pred)
    return {v for v in graph if remaining[v]}


def check_omission_graph():
    points, rows = partition()
    check(len(rows) == 2334, "partition census")
    edges = {(c, cc, a, 2*a+cc-3*c) for c in (0, 1) for cc in (0, 1) for a in range(3)
             if 0 <= 2*a+cc-3*c <= 2}
    check(edges == {(0, 0, 0, 0), (0, 0, 1, 2), (0, 1, 0, 1),
                    (1, 0, 2, 1), (1, 1, 1, 0), (1, 1, 2, 2)}, "carry graph")
    counts = []
    for omitted, expected, fixed in ((1, 2, {R(0), R(1)}), (0, 7, {R(1, 2), R(1)}),
                                     (2, 11, {R(0), R(1, 2)})):
        allowed = {i for i, (a, b, _, _) in enumerate(rows) if omitted not in (a, b)}
        graph = {i: [j for j in rows[i][3] if j in allowed] for i in allowed}
        live = sink_prune(graph)
        check(len(live) == expected, ("joint omission reachability", omitted))
        loops = [i for i in live if i in graph[i]]
        check(len(loops) == 2 and {R(rows[i][0], 2) for i in loops} == fixed, "boundary fixed points")
        for i in loops:
            check(R(rows[i][0], 2) in (points[i], points[i+1]), ("excluded endpoint", i))
        check(not sink_prune({i: [j for j in graph[i] if j != i] for i in graph}), "only loops")
        counts.append(len(live))

    seed = R(22144, 88573)
    u = seed
    orbit, phi, companion = set(), [], []
    for _ in range(11):
        i = bisect_left(points, u)
        a, b, c = digits_at(u)
        v = 2*u-c
        check(points[i-1] < u < points[i], "interior witness")
        check(a != 1 and all(not lo < u < hi for lo, hi in PHI)
              and not WIDE[0] <= v <= WIDE[1], "Hail phase bands")
        orbit.add(u)
        phi.append(a)
        companion.append(b)
        u = map3(u)
    check(u == seed and len(orbit) == 11 and 1 in companion, "period 11")
    print("Hail phase cells, joint live counts (1,0,2)", len(rows), *counts)
    print("interior period", seed, "phi", "".join(map(str, phi)), "sqrt5", "".join(map(str, companion)))


def residues(lo, hi, slope, minimum_q):
    """Enclose the raw square phase on a single branch."""
    x, y = slope[0]*lo - R(1, minimum_q), slope[1]*hi
    j = int(x) + 1
    check(j-1 < x <= y < j, "no wrap inside interval")
    return j, j-y, j-x


def disjoint(lo, hi, band):
    return hi < band[0] or band[1] < lo


def check_band_control():
    start, end = R(9, 13), R(3, 4)
    domain = ((R(start, 3), R(end, 3), False), (R(start, 9), R(end, 9), True),
              (R(2 + R(start, 3), 3), R(2 + R(end, 3), 3), False),
              (R(2 + R(start, 9), 3), R(2 + R(end, 9), 3), True))
    for lo, hi, odd in domain:
        c = int(2*lo)
        check(c == int(2*hi), "control carry")
        _, a, b = residues(lo, hi, SQRT5, 3**12)
        check(all(disjoint(a, b, band) for band in PHI), "control phi bands")
        j, a, b = residues(2*lo-c, 2*hi-c, tuple(2*x for x in SQRT5), 3**12)
        check(disjoint(a, b, NARROW), "control narrow band")
        check((WIDE[0] < a < b < WIDE[1] and (j-c) % 2 == 1) if odd else disjoint(a, b, WIDE),
              "control wide bands")

    def inner(bands, slope):
        return [(max(R(0), R(j-hi+R(1, 3**12), slope[0])), min(R(1), R(j-lo, slope[1])), j)
                for lo, hi in bands for j in range(1, int(slope[1])+2)]

    intervals = [(a, b) for a, b, _ in inner(PHI, SQRT5)]
    slope = tuple(2*x for x in SQRT5)
    for band in (WIDE, NARROW):
        for a, b, j in inner((band,), slope):
            intervals.extend((R(c+a, 2), R(c+b, 2)) for c in (0, 1) if band == NARROW or (c-j) % 2 == 0)
    right = R(0)
    length = R(0)
    for a, b in sorted((a, b) for a, b in intervals if a < b):
        length += max(R(0), b-max(a, right))
        right = max(right, b)
    check(length > R(303520, 10**6), "phase length lower bound")
    print("raw symbolic control cylinders", len(domain), "strict phase lower bound 303520/1000000")


def monomials(k):
    return [(a, b, c) for a in range(k+1) for b in range(k-a+1) for c in range(k-a-b+1)]


def rank(polynomials):
    pivots = {}
    for polynomial in polynomials:
        row = {power: R(value) for power, value in polynomial.items() if value}
        while row:
            pivot = max(row)
            if pivot not in pivots:
                pivots[pivot] = {power: R(value, row[pivot]) for power, value in row.items()}
                break
            factor = row[pivot]
            for power, value in pivots[pivot].items():
                entry = row.get(power, 0) - factor*value
                if entry:
                    row[power] = entry
                else:
                    row.pop(power, None)
    return len(pivots)


def multiply(left, right):
    result = Counter()
    for a, x in left.items():
        for b, y in right.items():
            result[tuple(i+j for i, j in zip(a, b))] += x*y
    return {power: value for power, value in result.items() if value}


def substitute(power, variables):
    result = {(0,)*len(next(iter(variables[0]))): 1}
    for exponent, polynomial in zip(power, variables):
        for _ in range(exponent):
            result = multiply(result, polynomial)
    return result


def check_lift_algebra():
    # Coordinates X,Y,W. These are the top forms for same and cross norms.
    norm_s = {(0, 2, 0): 5, (2, 0, 0): -1}
    norm_p = {(0, 2, 0): 1, (1, 1, 0): 1, (2, 0, 0): -1}
    shift_s = {(1, 0, 1): 2, (0, 0, 2): -1}
    shift_p = {**shift_s, (0, 1, 1): -1}
    for k in range(2, 9):
        for norm, shift in ((norm_s, shift_s), (norm_p, shift_p)):
            rows = (multiply({power: 1}, poly) for power in monomials(k-2) for poly in (norm, shift))
            check(len(monomials(k)) - rank(rows) == 4*k, ("ideal codimension", k))

    # Trailing coordinate T is a formal coefficient, standing for alpha or its conjugate difference.
    x, y, z = {(1, 0, 0, 0): 1}, {(0, 1, 0, 0): 1}, {(0, 0, 1, 0): 1}
    ty = (0, 1, 0, 1)
    minus_z = {(0, 0, 1, 0): -1}
    arch = (x, y, {**x, **minus_z})
    padic = ({**x, **z, ty: -1}, y, {**x, ty: -1})
    translate = ({**x, ty: 1}, y, {**z, ty: 1})
    examined = 0
    for k in range(1, 7):
        basis = monomials(k)
        for theta in (R(1, 7), R(1, 3), R(1, 2), R(2, 3), R(6, 7)):
            arch_sum = sum(b+theta*c for a, b, c in basis)
            padic_sum = sum(theta*a+b for a, b, c in basis)
            check(arch_sum == padic_sum == (1+theta)*comb(k+3, 4), "full weight cancellation")
            for a, b, c in basis:
                weight = b + theta*c
                top = {(i,j,l,t): value for (i,j,l,t), value in substitute((a,b,c), arch).items() if j+theta*l >= weight}
                low = {(i,j,l,t): value for (i,j,l,t), value in substitute((a,b,c), padic).items() if theta*i+j <= weight}
                first = {(i,j,l,t): value for (i,j,l,t), value in substitute((a,b,c), translate).items() if j+theta*l <= weight}
                check(top == {(a,b,c,0): (-1)**c} and low == {(c,b,a,0): 1}, "two triangular filtrations")
                check(first == {(a,b,c,0): 1}, "conjugation translation raises weight")
                examined += 1

    # A phase-only control does lie on an explicit proportional-gap surface.
    # The rational root 14/13 with n=6r, m=3r has 13w+1=3^(n-m).
    for r in range(1, 21):
        a = 3**(3*r)
        q = a*a
        p = 14*q // 13
        w = p - a*(14*a // 13)
        check((13*w+1)**2 == q, "rational resonant surface")
    for n in range(61):
        q = 3**n
        p, r = divmod(14*q, 13)
        g = gcd(q*q+p*q-p*p, 4*p-2*q+1)
        check(0 < abs(20*(4*r-13)**2-900) and (20*(4*r-13)**2-900) % g == 0, "rational control gcd")
    print("ideal codimension 4k for both norms k=2..8, weighted monomial checks", examined)
    print("rational resonant surface cases 20; bounded fixed-gcd control cuts 0..60")


if __name__ == "__main__":
    sys.stdout.reconfigure(newline="\n")
    audit_self()
    check_floors()
    check_omission_graph()
    check_band_control()
    check_lift_algebra()
