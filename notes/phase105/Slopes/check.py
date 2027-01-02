"""Exact certificates for the seven-position obstruction. Python standard library."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import gcd


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


# Signed Laurent exponents, coefficients in F_7.
def multiply(f, g):
    out = defaultdict(int)
    for i, a in f.items():
        for j, b in g.items():
            out[i+j] += a*b
    return {k: c % 7 for k, c in out.items() if c % 7}


def section(f):
    return {i//7: a for i, a in f.items() if i % 7 == 0}


def cartier(h):
    poly = {i: a for i, a in enumerate(h) if a}
    a = multiply(poly, {-i: c for i, c in poly.items()})
    powers = [{0: 1}, a]
    for n in range(1, 18, 2):
        f = powers[0]
        m = n
        while m:
            m, r = divmod(m, 7)
            while len(powers) <= r:
                powers.append(multiply(powers[-1], a))
            f = section(multiply(f, powers[r]))
        yield f.get(0, 0)
    # For a survivor the even span <1> and odd span 0 must be closed.
    require(a == {-4: 1, 4: 1}, "survivor lags")
    for r in range(7):
        require(section(powers[r]).keys() <= (set() if r % 2 else {0}),
                "Cartier closure")


def packed(h):
    # Shift A by six via reversal, then raise that ordinary polynomial to n.
    bits = 192
    require(37**34 < 1 << bits, "carry bound")
    left = sum(x << (bits*i) for i, x in enumerate(h))
    right = sum(x << (bits*(6-i)) for i, x in enumerate(h))
    base = left*right
    power = base
    for n in range(1, 18, 2):
        yield ((power >> (bits*6*n)) & ((1 << bits)-1)) % 7
        power *= base*base


def sieve():
    counts = [0]*9
    survivors = []
    total = 0
    for tail in product(range(7), repeat=6):
        h = (1,) + tail
        total += 1
        for i, (x, y) in enumerate(zip(cartier(h), packed(h), strict=True)):
            require(x == y, ("constant term", h, 2*i+1))
            if x:
                break
            counts[i] += 1
        else:
            survivors.append(h)
    require(total == 7**6 and survivors == [
        (1, 2, 2, 5, 1, 0, 0), (1, 3, 1, 4, 1, 0, 0),
        (1, 4, 1, 3, 1, 0, 0), (1, 5, 2, 2, 1, 0, 0)], "normalized vectors")
    require(counts == [16856, 2624, 308, 308, 108, 66, 28, 28, 4], "sieve counts")
    short = (1, 0, 0, 1, 5, 2, 2)
    v = list(packed(short))
    require(v == [0]*8 + [2], "order-15 cutoff control")
    print("normalized", total, "surviving orders 1..17", *counts)
    print("survivors", survivors)
    print("order-15 cutoff fails", short, "M17", v[8])


# Inertia (0 ... 5)(6 ... 11). Encode a graph by a frozen set of edges.
vertices = range(12)
pairs = list(combinations(vertices, 2))


def by_offsets():
    for flags in product((False, True), repeat=12):
        left, right, cross = flags[:3], flags[3:6], flags[6:]
        def degree(row):
            return 2*row[0] + 2*row[1] + row[2] + sum(cross)
        d = degree(left)
        if d != degree(right) or not 1 <= d <= 5:
            continue
        def edge(i, j):
            if i < 6 <= j:
                return cross[(j-i) % 6]
            return (left if i < 6 else right)[min(j-i, 6-j+i)-1]
        yield frozenset(p for p in pairs if edge(*p)), d


def by_orbits():
    rotate = (1, 2, 3, 4, 5, 0, 7, 8, 9, 10, 11, 6)
    unused = set(pairs)
    orbits = []
    while unused:
        p = min(unused)
        orbit = set()
        while p in unused:
            orbit.add(p)
            unused.remove(p)
            p = tuple(sorted(rotate[i] for i in p))
        orbits.append(orbit)
    require(len(orbits) == 12, "edge orbits")
    for mask in range(1 << len(orbits)):
        edges = frozenset().union(*(o for k, o in enumerate(orbits) if mask >> k & 1))
        degree = Counter(i for p in edges for i in p)
        if 1 <= degree[0] <= 5 and all(degree[i] == degree[0] for i in vertices):
            yield edges, degree[0]


def disconnected_colors(edges):
    neighbors = [{j for j in vertices if tuple(sorted((i, j))) in edges}
                 for i in vertices]
    colors = defaultdict(list)
    for i, j in pairs:
        colors[j in neighbors[i], len(neighbors[i] & neighbors[j])].append((i, j))
    for key, links in colors.items():
        seen = {0}
        while True:
            more = {x for p in links if seen.intersection(p) for x in p} - seen
            if not more:
                break
            seen.update(more)
        if len(seen) < 12:
            yield key


def components_by_matrix(edges):
    a = [[0]*12 for _ in vertices]
    for i, j in edges:
        a[i][j] = a[j][i] = 1
    components = defaultdict(lambda: list(vertices))
    for i, j in pairs:
        count = sum(a[i][k]*a[k][j] for k in vertices)
        labels = components[a[i][j], count]
        old, new = labels[i], labels[j]
        labels[:] = [new if x == old else x for x in labels]
    return {key for key, labels in components.items() if len(set(labels)) > 1}


def graphs():
    first, second = list(by_offsets()), list(by_orbits())
    require(len(first) == len(set(first)) == len(second) and set(first) == set(second),
            "inertia graphs")
    counts = Counter()
    plain_connected = 0
    for edges, d in first:
        counts[d] += 1
        failed = set(disconnected_colors(edges))
        require(failed and failed == components_by_matrix(edges), "color obstruction")
        # Connectedness of the original graph alone is too weak.
        seen = {0}
        for _ in range(11):
            seen.update(x for p in edges if seen.intersection(p) for x in p)
        plain_connected += len(seen) == 12
    require([counts[d] for d in range(1, 6)] == [7, 25, 63, 120, 168], "valencies")
    require(plain_connected == 332, "connected graph control")
    print("graphs by degree", *(counts[d] for d in range(1, 6)),
          "connected", plain_connected, "pass all colors", 0)


# Evaluate the tie at every element of F_7[i], i^2 = -1.
def field_value(x, coeffs):
    a, b = x
    u, v = 0, 0
    for c in reversed(coeffs):
        u, v = (u*a - v*b + c) % 7, (v*a + u*b) % 7
    return u, v


def tie_values(b, c):
    roots = [x for x in product(range(7), repeat=2)
             if field_value(x, (4, 5*b, 6*c)) == (0, 0)]
    require(len(roots) in (1, 2), "splitting field")
    if len(roots) == 1:
        require(field_value(roots[0], (5*b, 12*c)) == (0, 0), "double root")
        roots *= 2
    return sorted(field_value(x, (0, 0, 0, 0, 1, b, c)) for x in roots)


def ties():
    table = []
    for t in range(1, 7):
        # Independent power sums from the quadratic's coefficients.
        s, p = 5*pow(t, -1, 7) % 7, 3*pow(t, -1, 7) % 7
        powers = [2, s]
        for _ in range(5):
            powers.append((s*powers[-1] - p*powers[-2]) % 7)
        trace = (powers[4] + powers[5] + t*powers[6]) % 7
        norm = p**4*(1+s+p+t*powers[2]+t*p*s+t*t*p*p) % 7
        disc = (25-96*t) % 7
        table.append((disc, trace, norm))
        for b in range(1, 7):
            values = tie_values(b, t*b*b)
            require(values == tie_values(-b, t*b*b), "reciprocal tie")
            (a, u), (d, v) = values
            require(((a+d)*b**4 % 7, (u+v) % 7) == (trace, 0), "trace")
            require(((a*d-u*v)*b**8 % 7, (a*v+d*u) % 7) == (norm, 0), "norm")
            paired = all((-x % 7, -y % 7) in values for x, y in values)
            require(paired == (t == 6), "negation")
    require(table == [(6, 2, 5), (1, 4, 0), (3, 1, 6), (5, 6, 2),
                      (0, 1, 2), (2, 0, 6)], "quadratic table")
    require(tie_values(1, 2) == [(0, 0), (4, 0)] and
            tie_values(1, 5) == [(4, 0)]*2 and
            tie_values(1, 6) == [(1, 0), (6, 0)], "degenerate ties")
    print("ties (discriminant, sum, product)", table)


def exact_control():
    # Pair (a,b) denotes a + b sqrt(7).
    h = [(1, 0), (2, 2), (2, 2), (-2, 0), (1, 0), (0, 1), (-7, 0)]
    def mul(x, y):
        a, b = x
        c, d = y
        return a*c+7*b*d, a*d+b*c
    def add(terms):
        a = b = 0
        for c, d in terms:
            a, b = a+c, b+d
        return a, b
    lags = {k: add(mul(h[i+k], (a, -b)) for i, (a, b) in enumerate(h)
                   if 0 <= i+k < len(h)) for k in range(-6, 7)}
    require(lags[0] == (0, 0) and lags[4][0] % 7 == 1 and
            all(lags[k][0] % 7 == 0 for k in (1, 2, 3, 5, 6)), "reduction")
    require(lags[5] == (-14, 15) and lags[6] == (-7, 0), "tie coefficients")
    m3 = add(mul(mul(x, y), lags[-i-j]) for i, x in lags.items()
             for j, y in lags.items() if -i-j in lags)
    # Independent expansion of h^3 with a formal second variable, then norm sum.
    coeff = defaultdict(int)
    terms = [(i, j, v) for i, row in enumerate(h) for j, v in enumerate(row) if v]
    for (i, u, a), (j, v, b), (k, w, c) in product(terms, repeat=3):
        coeff[i+j+k, u+v+w] += a*b*c
    total = sum((coeff[i, 0]+7*coeff[i, 2])**2 -
                7*(coeff[i, 1]+7*coeff[i, 3])**2 for i in range(19))
    require(m3 == (total, 0) and total == 440874, "paired-residue counterexample")
    print("paired tie, exact M1 = 0, M3 =", total)


def edge_controls():
    # Width seven example, cleared denominator. Check M1 and the outer lags.
    t = 49
    den = 1+t*t
    h = [(1-t*t, 0), (2*den, 0), (2*den, 0), (-2*den, 0),
         (den, den), (0, den), (0, 0), (2*t, 0)]
    require(sum(a*a-7*b*b for a, b in h) == 0, "width-seven norm sum")

    def valuation(n):
        if not n:
            return None
        k = 0
        while n % 7 == 0:
            n //= 7
            k += 1
        return k

    orders = []
    for lag in range(4, 8):
        real = sum(a*c-7*b*d for (a, b), (c, d) in zip(h[lag:], h))
        imag = sum(b*c-a*d for (a, b), (c, d) in zip(h[lag:], h))
        orders.append(valuation(real*real-7*imag*imag))
    require(orders == [0, 1, 4, 4], "width-seven slopes")
    print("width seven M1 = 0, lag orders 4..7", *orders)
    for b, c, r, s in product(range(1, 7), range(1, 7), range(2), range(2)):
        def values(u, v):
            x = -4*pow(5*u, -1, 7) % 7
            y = -5*u*pow(6*v, -1, 7) % 7
            return x**4*(1+u*x) % 7, y**5*(u+v*y) % 7
        a, d = values(b, c)
        require(a*d and values((-1)**r*b, (-1)**s*c) == (a, (-1)**s*d % 7),
                "reciprocal two slopes")
    # Test the edge criterion in a cyclic group of order 2d.
    for i, d, r, s in product(range(4, 25), range(1, 25), range(2), range(2)):
        if i*d*(i+d) % 7 == 0:
            continue
        g = gcd(i, d)
        predicted = d//g % 2 == 0 or (i*s-(i+d)*r)//g % 2 == 1
        exponents = {i*k % (2*d) for k in range(0, 2*d, 2)}
        exponents.update((i*k+r*d) % (2*d) for k in range((s-r) % 2, 2*d, 2))
        require((d in exponents) == predicted, "edge signs")
    print("two slopes and reciprocal signs checked, edge i=4..24 d=1..24 (tame)")


def flips():
    # Kernel generators from either possible support size. One small sheet per pair.
    even = {m for m in range(64) if m.bit_count() % 2 == 0}
    for weight in (2, 4):
        group = {0}
        for m in even:
            if m.bit_count() == weight:
                group |= {n ^ m for n in group}
        require(group == even, "flip span")
    for i, j in combinations(range(6), 2):
        for twist in (0, 1):
            counts = Counter()
            for mask in even:
                small = {2*k+((mask >> k) & 1) for k in range(6)}
                pairs_swapped = [(2*i+k, 2*j+(k ^ twist)) for k in (0, 1)]
                counts[sum((x in small) != (y in small) for x, y in pairs_swapped)] += 1
            require(counts == {0: 16, 2: 16}, "orientation average")
    print("even flips", len(even), "swap counts 0/2 equally often, mean 1")


if __name__ == "__main__":
    sieve()
    graphs()
    ties()
    exact_control()
    edge_controls()
    flips()
