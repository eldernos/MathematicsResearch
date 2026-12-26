"""Exact vertex certificate. Run with --write to regenerate the two JSON files."""
import copy
from fractions import Fraction as Q
import json
from pathlib import Path
import sys

sys.stdout.reconfigure(newline="\n")
ROOT = Path(__file__).resolve().parent
T = Q(167809, 520192)
Z = Q(1019, 1792)
W = (Z, Q(123, 224), Q(4, 7), Q(2, 7), Q(1, 3), Q(2, 3), Q(3, 7), Q(11, 28))
L = Q("0.3314557452181704")
U = Q("0.33145574521817042")


def require(test, reason):
    if not test:
        raise ValueError(reason)


def vertex(p, q, a, b, n):
    """Return 2^n q b A_n(p/q,a/b), Horner order."""
    s = 0
    y, u = a % b, p % q
    for _ in range(n):
        s = 2 * (s + q*min(y, b-y) - min(p*b, q*max(2*y-b, 0))
                 + p*y - min(u*b, q*a) + u*a)
        y, u = 2*y % b, 2*u % q
    return s


def breaks(j, k, w):
    """All breakpoints of the convex t piece, denominator 2^k b."""
    a, b = w.as_integer_ratio()
    d = 1 << k
    q = d*b
    x = j*b
    points = {x, x+b}
    for i in range(k):
        r = 1 << i
        v = (2*(r*a % b)-b)*d
        u = (j*r//d*b+a)*(d//r)
        if x < v < x+b:
            points.add(v)
        if x < u < x+b:
            points.add(u)
    return [(p, q) for p in sorted(points)]


def lower(j, k, w, goal):
    a, b = w.as_integer_ratio()
    d = 1 << k
    return all((2*vertex(p, q, a, b, k)-q*b)*goal.denominator >
               2*goal.numerator*(q+p)*b*d for p, q in breaks(j, k, w))


def upper(j, k, t, goal):
    p, q = t.as_integer_ratio()
    d = 1 << k
    return all((vertex(p, q, a, d, k)+2*q*d)*goal.denominator <
               goal.numerator*(q+p)*d*d for a in (j, j+1))


def grow(t_axis, j=0, k=0):
    if t_axis:
        for i, w in enumerate(W):
            if lower(j, k, w, L):
                return [[j, j+1, k, i]]
    elif upper(j, k, T, U):
        return [[j, j+1, k, -1]]
    require(k < 90, "depth")
    return grow(t_axis, 2*j, k+1) + grow(t_axis, 2*j+1, k+1)


def header():
    return dict(lower=str(L), upper=str(U), order="min_t max_z",
                fixed_t=str(T), witnesses=list(map(str, W)),
                tails=["-1/2", "2"], domain=[0, 1])


def replay(data):
    require(data.keys() == {"header", "t", "z"} and data["header"] == header(), "metadata")
    for axis in ("t", "z"):
        end = Q(0)
        for j, right, k, i in data[axis]:
            require(all(type(v) is int for v in (j, right, k, i)) and
                    0 <= k <= 90 and right == j+1 and end*(1 << k) == j, "coverage")
            end = Q(right, 1 << k)
            require(end <= 1, "domain")
            if axis == "t":
                require(0 <= i < len(W) and lower(j, k, W[i], L), "lower")
            else:
                require(i == -1 and upper(j, k, T, U), "upper")
        require(end == 1, "endpoint")


def controls(data):
    for kind in ("endpoint", "drop", "order", "tail", "witness"):
        bad = copy.deepcopy(data)
        if kind == "endpoint":
            bad["t"][0][1] += 1
        elif kind == "drop":
            del bad["z"][1]
        elif kind == "order":
            bad["header"]["order"] = "max_z min_t"
        elif kind == "tail":
            bad["header"]["tails"][1] = "1"
        else:
            bad["t"][0] = [0, 1, 0, 0]
        try:
            replay(bad)
        except ValueError:
            continue
        raise RuntimeError(kind)
    print("rejected: endpoint, dropped leaf, reversed order, truncated tail, false bound")


def dump(name, data):
    (ROOT / name).write_text(json.dumps(data, separators=(",", ":"))+"\n",
                             encoding="ascii", newline="\n")


def localize(depth):
    def survivors(reject):
        cells = [0]
        for k in range(1, depth+1):
            cells = [j for i in cells for j in (2*i, 2*i+1) if not reject(j, k)]
        require(cells, "empty localization")
        print(len(cells), "cells in", min(cells), max(cells)+1, "over", 1 << depth)
        return cells
    ts = survivors(lambda j, k: any(lower(j, k, w, U) for w in W))
    times = {Q(a, 1 << depth) for j in ts for a in (j, j+1)}
    zs = survivors(lambda j, k: all(upper(j, k, t, L) for t in times))
    d = 1 << depth
    require(any(j <= T*d <= j+1 for j in ts), "fixed cut")
    require(min(zs) <= Z*d <= max(zs)+1, "candidate endpoint")
    require((max(ts)+1-min(ts))*T.denominator*10**8 < d, "cut spacing")
    require((max(zs)+1-min(zs))*Z.denominator*10**10 < d, "endpoint spacing")
    require(Q(9, 16)*d < min(zs) and max(zs)+1 < Q(57, 100)*d, "orbit gap")
    cycle = [T*2**i % 1 for i in range(12, 19)]
    require(T*2**19 % 1 == cycle[0] and sum(u < Q(9, 16) for u in cycle) == 4
            and sum(u > Q(57, 100) for u in cycle) == 3, "sweep cycle")
    require([Z*2**i % 1 for i in range(8, 12)] == [Q(j, 7) for j in (4, 1, 2, 4)]
            and Q(1, 7) < min(ts)/Q(d) and max(ts)+1 < Q(d, 3), "cost cycle")
    print("sweep and cost periods 7 and 3; denominator cutoffs 10^8 and 10^10")


def prefix(t, z, n):
    p, q = t.as_integer_ratio()
    a, b = z.as_integer_ratio()
    return Q(vertex(p, q, a, b, n), (1 << n)*q*b)


def orbit(t, z, base):
    seen = {}
    total, weight = Q(0), Q(1)
    y, u = z % 1, t % 1
    while (y, u) not in seen:
        seen[y, u] = total, weight
        g = max(Q(0), base*y-1)/(base-1) - y
        lead = min(t, max(0, base*y-1)) - t*y
        total += weight*(g + lead + min(u, z) - u*z)
        weight /= base
        y, u = base*y % 1, base*u % 1
    pre, start = seen[y, u]
    return pre + (total-pre)/(1-weight/start)


def tests():
    half = Q(1, 2)
    require(min(half, 2*Q(3, 4)-1)-half*Q(3, 4) == Q(1, 8), "old sign")
    for t in (Q(0), half, T, Q(1)):
        for z in (Q(0), half, Q(3, 4), Q(1)):
            exact = -orbit(t, z, 2)
            require(-half <= (exact-prefix(t, z, 12))*4096 <= 2, "wrap")
            if z in (0, 1):
                require(exact == 0, "endpoint")
    a1_lo = Q(218690017774546328641196581967999048619271325156667,
              659786475055970105160224199809619973047623874510848)
    a1_hi = Q(11271197691640026056858642171909171658477884743957685618780843,
              34005135992502139309097510750440808641707290797385074652217344)
    require(Q("0.331455745218170") < a1_lo < L < U < a1_hi < Q("0.331455745218171"),
            "A1 comparison")
    print("strictly inside A1")
    baseline = -orbit(T, Z, 2)
    print("periodic H", baseline/(1+T))
    for m in (80, 160, 320):
        z = Z-Q(1, 1 << m)
        n = m+48
        delta = prefix(T, z, n)-prefix(T, Z, n)
        error = Q(5, 2 << n)
        exact = -orbit(T, z, 2)-baseline
        require(0 < delta-error <= exact <= delta+error, "perturbation")
        print("step -2^-", m, "terms", n, "scaled gain x1000 floor", (delta-error)*(1 << m)*1000//1)
        if m == 80:
            print("delta A_n", delta, "plus/minus", error)
    for z, answer in ((half, Q(3, 8)), (Q(1, 3), -Q(1, 4))):
        require(orbit(half, z, 3) == answer, "ternary sign")
        # For the first three terms, g in [-1/3,0], |G| <= 1/2 and K <= 1/4.
        y, subtotal = z, Q(0)
        for i in range(3):
            g = max(Q(0), 3*y-1)/2-y
            subtotal += (g+min(half, max(0, 3*y-1))-half*y
                         + min(half, z)-half*z)/3**i
            y = 3*y % 1
        require(abs(answer-subtotal) <= Q(13, 216) < abs(subtotal), "ternary tail")
        print("ternary", z, answer)


def sample(j, depth):
    """At dyadic t, maximize over the dyadic z grid by convex pruning."""
    d = 1 << depth
    best, arg = max((vertex(j, d, a, d, depth), Q(a, d))
                    for a in (round(w*d) for w in W))
    todo = [(0, 0)]
    while todo:
        i, k = todo.pop()
        r = 1 << k
        peak = max(vertex(j, d, a, r, k) for a in (i, i+1))
        if k == depth:
            for a in (i, i+1):
                value = vertex(j, d, a, d, depth)
                if value > best:
                    best, arg = value, Q(a, d)
        elif (peak+2*d*r)*d*d > best*r*r:
            todo.extend([(2*i, k+1), (2*i+1, k+1)])
    # A_depth is convex on each z cell, and both orbits end at grid vertices.
    return Q(best, d*d*(d+j)), arg


def panel(start, stop, depth):
    d = 1 << depth
    samples = [sample(j, depth) for j in range(start, stop+1)]
    rows = []
    for j, ((a, u), (b, v)) in enumerate(zip(samples, samples[1:]), start):
        def floor(w):
            x, y = w.as_integer_ratio()
            return min(Q(2*vertex(p, q, x, y, depth)-q*y, 2*d*y*(p+q))
                       for p, q in breaks(j, depth, w))
        low = max(floor(w) for w in (u, v, Z))
        high = max(a, b)+Q(2, d)
        require(low <= min(a, b) and high >= max(a, b), "figure")
        rows.append([j, str(a), str(low), str(high)])
    return dict(denominator=d, cells=rows, last_sample=str(samples[-1][0]))


def figure():
    center = int(T*(1 << 18))
    dump("figure.json", dict(columns=["j", "sample_at_left", "cell_lower", "cell_upper"],
                             minimax=[str(L), str(U)], full=panel(0, 512, 9),
                             inset=panel(center-100, center+100, 18)))


def main():
    if "--write" in sys.argv:
        figure()
        dump("tree.json", dict(header=header(), t=grow(True), z=grow(False)))
    data = json.loads((ROOT / "tree.json").read_text(encoding="ascii"))
    replay(data)
    for axis in ("t", "z"):
        rows = data[axis]
        print(axis, "leaves", len(rows), "max depth", max(row[2] for row in rows),
              "indices", sorted(set(row[3] for row in rows)))
    print(L, "< M <", U)
    controls(data)
    localize(50)
    tests()


if __name__ == "__main__":
    main()
