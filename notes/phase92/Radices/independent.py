"""Separate interval proofs by endpoint-value subdivision and midpoint cones."""
from fractions import Fraction as R
import json
from pathlib import Path
import sys


def demand(ok):
    if not ok:
        raise ArithmeticError("interval certificate rejected")


def partition(b):
    # Values at both ends times (b-1)*denominator. The omitted tail in
    # these units lies between zero and b-1, at every depth.
    start = (-1, b-2)
    edges, todo = {}, [start]
    while todo:
        pair = todo.pop()
        if pair in edges:
            continue
        demand(len(edges) < 500)
        a, c = pair
        vertices = [(b-i)*a+i*c+(b-1)*i for i in range(b)]+[b*c]
        live = {}
        for j, child in enumerate(zip(vertices, vertices[1:])):
            if min(child) <= 0 <= max(child)+b-1:
                live[j] = child
                todo.append(child)
        edges[pair] = live
    # Discard states which cannot survive arbitrarily many subdivisions.
    keep = set(edges)
    while True:
        new = {v for v in keep if keep.intersection(edges[v].values())}
        if new == keep:
            break
        keep = new
    routes = {v: [(j, w) for j, w in edges[v].items() if w in keep] for v in keep}

    def follow(v, path, a, d):
        if v in path:
            i = path.index(v)
            demand(all(len(routes[w]) == 1 for w in path[i:]))
            block = b**(len(path)-i)
            return [R(a-a//block, d-d//block)]
        return [x for j, w in routes[v] for x in follow(w, path+[v], a*b+j, d*b)]

    roots = follow(start, [], 0, 1)
    demand(roots == sorted(set(roots)) and len(roots) % 2 == 1)
    # Check signs in every complementary interval directly at a terminating cut.
    bounds = [R(0)]+roots+[R(1)]
    for i, (l, r) in enumerate(zip(bounds, bounds[1:])):
        d = 1
        while (r-l)*d <= 2:
            d *= b
        j = int(l*d)+1
        value = j*(b-1)-d
        while d > 1:
            value += (b-1)*min(j % d, (b-1)*(d-j % d))
            d //= b
        demand(value*(-1)**i < 0)
    print("base states live crossings", b, len(edges), len(keep), len(roots))
    return [["0", str(roots[0])]]+[[str(x), str(y)] for x, y in zip(roots[1::2], roots[2::2])]+[[str(b-1)]*2]


def partial(b, t, z, n):
    # Horner accumulation with explicit three branches and tent slopes.
    a, d, x, e = t.numerator, t.denominator, z.numerator, z.denominator
    u, s, v = a % d, x % e, 0
    c = b-1
    for _ in range(n):
        if b*s <= e:
            h = -c*(d+a)*s
        elif b*s*d <= e*(d+a):
            h = (b*c*d+d-c*a)*s-b*d*e
        else:
            h = (c*a-d)*(e-s)
        tent = u*(e-x) if u*e <= d*x else x*(d-u)
        v = v*b+h+c*tent
        u, s = b*u % d, b*s % e
    return R(v*b, c*d*e*b**n)


def cones(b, t, n, bound, negative_only=False):
    # Prove strict upper limits for both signs, or just the negative one.
    stack, leaves = [(0, 1)], 0
    drift = n*(b+R(1, b-1))+R(b, b-1)
    tail = R(b, (b-1)*b**n)*max(1, R(b+1, 4))
    while stack:
        j, d = stack.pop()
        v = partial(b, t, R(2*j+1, 2*d), n)
        if (-v if negative_only else abs(v))+drift/(2*d)+tail < bound:
            leaves += 1
        else:
            demand(d < b**(n+2))
            stack.extend((b*j+i, b*d) for i in range(b))
    return leaves


def decimal():
    # Bernstein coefficients on short intervals, with all formula switches.
    count = 0
    for j in range(9):
        stops = {j+R(i, 90) for i in range(91)}
        points = sorted(stops)
        for l, r in zip(points, points[1:]):
            for star in (True, False):
                if not star and l >= R(32, 15) and r <= R(38, 15):
                    continue
                values = []
                for x in (l, (l+r)/2, r):
                    z = (x+1)/10
                    u = x-j
                    pos = max(R(0), (x-R(1, 9))*(9-x)/9)
                    pos += (R(5, 18) if j == 0 else
                            min(u*(1-z), z*(1-u))+(R(1, 36) if j == 1 else z*(1-z)/9))
                    neg = (1+x)/9
                    if j == 2:
                        neg -= min(9*u, 1-u)/10
                    gap = (R(460, 81)*z if star else R(6457, 1000)*z-neg)-pos
                    demand(gap > 0 or (gap == 0 and star and x == R(7, 3)))
                    values.append(gap)
                demand(4*values[1] > values[0]+values[2])
                count += 1
    t, z = R(7, 3), R(1, 3)
    p = partial(10, t, z, 1)*10/9
    demand(p == R(460, 243))
    f = partial(10, t, R(10010001001, 10**11), 14)
    demand((p-f-R(4, 10**14))*3/10 > R(645723467, 10**9))
    upper = R(645723468, 10**9)*10/3-p
    print("decimal pieces and negative cover", count, cones(10, t, 13, upper, True))


def literal(b):
    # Independent base conversion by incrementing a digit vector.
    word, stream, offsets = [1], [], [0]
    for _ in range(b**4+1):
        offsets.append(len(stream))
        stream.extend(word)
        k = len(word)-1
        while k >= 0 and word[k] == b-1:
            word[k] = 0
            k -= 1
        if k < 0:
            word.insert(0, 1)
        else:
            word[k] += 1
    L = b**3
    tests = 0
    for m in [L, L+1, L*(b+1)//2, b*L-1]:
        t = R(m-L, L)
        for f in range(4):
            N = offsets[m]+f
            demand(N == 4*m-(b**4-1)//(b-1)+f)
            windows = sorted(b*stream[i]+stream[i+1] for i in range(N))
            seen = 0
            for j in range(b*b+1):
                while seen < N and windows[seen] < j:
                    seen += 1
                z = R(j, b*b)
                demand(abs(seen-N*z-L*partial(b, t, z, 3)) < 28)
                tests += 1
    return tests


def audit(panel, eq):
    demand(panel["equality"] == eq)
    b, d = panel["base"], panel["denominator"]
    cells = panel["cells"]
    demand(len(cells) == (b-1)*d)
    for j, row in enumerate(cells):
        demand(row[0] == j and len(row) == 13)
        for i in range(4):
            demand(R(row[5+2*i]) <= R(row[1+i]) <= R(row[6+2*i]))
    # All z vertices on selected t slices, using the other evaluator.
    n = 1
    while b**n < d:
        n += 1
    demand(b**n == d)
    for j in (0, d//3, len(cells)//2, len(cells)-1, len(cells)):
        t = R(j, d)
        vals = [partial(b, t, R(i, d), n) for i in range(d+1)]
        p, q = max(vals), -min(vals)
        sample = panel["final"] if j == len(cells) else cells[j][1:5]
        demand(sample == list(map(str, (p, q, max(p, q)/(1+t), (p+q)/(1+t)))))


def main():
    sys.stdout.reconfigure(newline="\n")
    decimal()
    for b in range(4, 8):
        t = R(3, 5*b-5)
        floor = R(1, b)-(R(1, 3*b)+R(1, b*b))/(1+R(1, 3*b-3))
        print("star cover", b, cones(b, t, 7, floor*(1+t)))
    data = json.loads(Path(__file__).with_name("figure.json").read_bytes())
    demand([p["base"] for p in data["panels"]] == [2, 3, 4, 5, 8, 10])
    for panel in data["panels"]:
        b = panel["base"]
        eq = [["0", "1"]] if b == 2 else partition(b)
        audit(panel, eq)
        print("width four comparisons", b, literal(b))
    for field, bad in (("equality", []), ("cells", panel["cells"][1:])):
        try:
            audit(panel | {field: bad}, eq)
        except ArithmeticError:
            continue
        raise ArithmeticError("accepted bad panel")
    try:
        cones(4, R(0), 3, R(1, 10))
    except ArithmeticError:
        print("corruptions rejected 3")
    else:
        raise ArithmeticError("accepted false upper bound")


if __name__ == "__main__":
    main()
