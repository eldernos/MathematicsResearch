"""Finite certificate only. Vectors are Gaussian integers in stated grid units."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
import json
from math import factorial
from pathlib import Path


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


zero = (0, 0)


def sub(z, y):
    return z[0] - y[0], z[1] - y[1]


def scale(c, z):
    return c*z[0], c*z[1]


def total(values):
    a = b = 0
    for x, y in values:
        a += x
        b += y
    return a, b


def square(z):
    return z[0]**2 + z[1]**2


def potential(vector):
    return sum(map(square, vector))


def dyadic(r):
    D = 1 << (4096*r - 1).bit_length()
    k = 1
    while sum(F(c, (2*k+1)*q**(2*k+1)) for c, q in ((16, 5), (4, 239))) > F(1, 2*D):
        k += 1

    def atan(q):
        return sum(F((-1)**i, (2*i+1)*q**(2*i+1)) for i in range(k))

    pi = 16*atan(5) - 4*atan(239)
    check(3 < pi < F(7, 2), "angle bound")
    degree = 7
    while 7**(degree+1)*D > factorial(degree+1):
        degree += 1
    den = factorial(degree)*D**degree
    coef = [(-1)**(j//2)*(den//(factorial(j)*D**j)) for j in range(degree+1)]

    def phase(turn):
        x = (2*pi*(turn % 1)*D).__floor__()
        v = [0, 0]
        for j, c in enumerate(coef):
            v[j % 2] += c*x**j
        z = tuple(y*D//den for y in v)
        check((D-5)**2 <= square(z) <= (D+5)**2, "rational turn norm")
        return z

    check(phase(F(-1)) == (D, 0), "negative integer turn")
    return D, phase


def actual(r):
    # At the first width-two shell no earlier slot has label 1.
    check(r == 6**3, "first nontrivial width")
    N = 3**r
    tests = 2*r*r*(r-1)*(r+1)*sum(13**(2*d) for d in range(1, 7))
    check(5120*(32*r+1)*tests*6*r*r < N, "first grid budget")
    n = N+r+13
    B = (n-r)//2*2
    lo, hi = B-12, B+6
    starts = list(range(N, hi+1, 4))
    check((lo, hi, starts[-1]) == (N+1, N+19, N+16), "actual cuts")
    check(starts[0] <= lo < starts[1] and starts[1]+2 <= hi and
          len(starts[1:]) == 4, "actual fresh block and disclosure")
    D, phase = dyadic(r)
    phases = []
    for tail in product((0, 1), repeat=4):
        # First block identity. Offset to label 1 within each block is 0 or 2.
        slots = [m+offset*2 for m, offset in zip(starts, (1, *tail))]
        turn = sum(F(2*3**(n-m), m) for m in slots if m <= hi)
        phases.append(phase(turn))
    sums = total(phases)
    squares = [square(sub(scale(16, z), sums)) for z in phases]
    check(100*min(squares) > (16*(D+100))**2, "true centered norm > 1/10")
    # product starts with four zero offsets (swaps) and ends with four ones.
    swapped, identity = (F(squares[i], (16*D)**2) for i in (0, -1))
    check(swapped == F(8220992501565, 8796093022208) and
          identity == F(8220994596845, 8796093022208), "actual endpoint completions")
    print("actual r", r, "singleton 1, b=3 h=1, local phases", len(phases),
          "centered square", swapped, "true norm > 1/10")


def inverse(t):
    return 1/t if abs(t) >= 1 else 3*t-3*t**3+t**5


def toy(N, r, K, w, past, pieces):
    D, phase = dyadic(r)
    q, rem = divmod(N, w)
    E = 3*N-2*rem
    blocks = tuple(range(N, E, 2*w))
    perms = tuple(permutations(range(w)))
    leaves = list(product(perms, repeat=q))
    C = len(leaves)
    unit = D*C
    check(rem and len(past) == N//2 and past.count(0) > past.count(1), "biased fixture")
    cuts = []
    for n in range(N, 3*N):
        B = (n-r)//2*2
        lo, hi = B-2*K, B+K
        if N <= lo and hi < E:
            cuts.append((n, lo, hi))
    check(cuts[0][1] < N+2*w-2 and any(blocks[-1] <= hi < E-2 for _, _, hi in cuts),
          "first and last straddlers")
    # Extra synthetic observations test empty lower field and equal disclosure counts.
    extra = [(N, N-1, N), (N+1, N, N), (N+2, N, N+1)]
    tests = [(h, kind, n, lo, hi) for h, kind in ((1, "linear"), (-1, "square"),
                                                   (1, "constant"))
             for n, lo, hi in cuts] + [(1, "linear", *row) for row in extra]
    fields = [(sum(m <= lo for m in blocks), sum(m <= hi for m in blocks))
              for _, _, _, lo, hi in tests]
    length = len(cuts)
    grid = sorted({k*length//pieces for k in range(pieces+1)})
    ranges = [range(a, a+t) for a in range(0, 3*length, length) for t in grid]
    ranges.append(range(3*length, len(tests)))

    def observe(i, path):
        h, kind, n, _, hi = tests[i]
        labels = past + [v for p in path for v in p]
        if len(path) == q:
            labels += list(range(rem))
        check(len(labels) >= (hi+1)//2, "hidden read")
        x = sum(F(2*(1 if kind == "constant" else labels[m//2]), m*3**m)
                for m in range(1, hi+1, 2))
        if kind == "square":
            x = x**2*inverse(2*x-1)
        return phase(h*3**n*x)

    # Independent exhaustive law, grouping leaves by all disclosed permutations.
    raw = [[observe(i, a) for a in leaves] for i in range(len(tests))]
    centered = []
    def disclosed(cut):
        return len({slot//w for slot in range(q*w) if N+2*slot <= cut})

    for i, (_, _, _, lo, hi) in enumerate(tests):
        s, t = disclosed(lo), disclosed(hi)
        check(fields[i] == (s, t), "slot disclosure")
        check(0 <= t-s <= (3*K+2*w-1)//(2*w), "fresh block count")
        if hi-lo == 3*K and hi-lo >= 4*w-2:
            check(s < t and lo < blocks[s] and blocks[s]+2*(w-1) <= hi,
                  "first fresh block fits")
        row = []
        for a, z in zip(leaves, raw[i]):
            group = [y for c, y in zip(leaves, raw[i]) if c[:s] == a[:s]]
            y = sub(scale(C, z), scale(C//len(group), total(group)))
            if s == t or tests[i][1] == "constant":
                check(y == zero, "coincidence or constant")
            row.append(y)
        centered.append(row)

    counts = Counter()

    def local(i, node, t):
        counts["averages"] += 1
        count = len(perms)**(t-len(node))
        counts["phases"] += count
        return scale(C//count, total(observe(i, node+c)
                                     for c in product(perms, repeat=t-len(node))))

    def forecast(i, node):
        s, t = fields[i]
        j = len(node)
        if j <= s:
            return zero
        low = local(i, node[:s], t)
        if j < t:
            counts["middle"] += 1
            current = local(i, node, t)
        else:
            counts["direct"] += 1
            current = scale(C, observe(i, node[:t]))
        return sub(current, low)

    vectors = {}
    exhaustive = {}
    for j in range(q+1):
        for node in product(perms, repeat=j):
            ids = [k for k, a in enumerate(leaves) if a[:j] == node]
            f = [forecast(i, node) for i in range(len(tests))]
            sums = [total(row[k] for k in ids) for row in centered]
            check([scale(len(ids), z) for z in f] == sums, "local versus global")
            vectors[node] = [total(f[i] for i in span) for span in ranges]
            exhaustive[node] = F(potential([total(sums[i] for i in span)
                                             for span in ranges]), len(ids)**2)
            check(potential(vectors[node]) == exhaustive[node], "prefix forecasts")
    check(counts["middle"] and potential(vectors[()]) == 0, "tower at root")
    check(any(exhaustive[a] > 0 for a in leaves), "point mass negative control")
    for node, parent in vectors.items():
        if len(node) == q:
            continue
        children = [vectors[node+(p,)] for p in perms]
        for k, value in enumerate(parent):
            check(total(c[k] for c in children) == scale(len(perms), value), "tower")
        variance = sum(square(sub(x, y)) for c in children for x, y in zip(c, parent))
        check(sum(map(potential, children)) == len(perms)*potential(parent)+variance,
              "quadratic identity")
        check(variance <= len(perms)*len(ranges)*(32*K*unit)**2, "step bound")
        counts["nodes"] += 1
    chosen = ()
    strict = 0
    for j in range(q):
        children = [chosen+(p,) for p in perms]
        winner = min(children, key=lambda a: (potential(vectors[a]), a))
        check(winner == min(children, key=lambda a: (exhaustive[a], a)), "greedy")
        check(len(perms)*exhaustive[winner] <= sum(exhaustive[a] for a in children),
              "greedy average")
        strict += exhaustive[winner] < max(exhaustive[a] for a in children)
        chosen = winner
    check(strict and exhaustive[chosen] <= q*len(ranges)*(32*K*unit)**2, "final")
    if w == 3:
        check(chosen != leaves[0], "point mass tie-breaking would select first leaf")
    loss = 0
    pos = leaves.index(chosen)
    for a in range(0, 3*length, length):
        for t in range(length+1):
            prior = max(k for k in grid if k <= t)
            gap = square(total(centered[a+i][pos] for i in range(prior, t)))
            check(gap <= (4*(t-prior)*unit)**2, "grid interpolation")
            check(t-prior <= (length+pieces-1)//pieces, "grid spacing")
            loss = max(loss, gap)
    check(loss > 0, "untested prefix")
    print("artificial w", w, "leaves", C, "remainder", rem, "grid", grid,
          "nodes", counts["nodes"], "averages", counts["averages"],
          "local observations", counts["phases"]+counts["direct"])
    print("greedy indices", [perms.index(p) for p in chosen], "strict steps", strict,
          "potential", F(exhaustive[chosen], unit**2), "max gap squared", F(loss, unit**2))
    print("point-mass potential 0 vs maximum", F(max(exhaustive.values()), unit**2))


for sign in (F(-1), F(1)):
    check(inverse(sign) == 3*sign-3*sign**3+sign**5, "Hermite seam")
check(inverse(F(0)) == 0 and inverse(F(-1, 2)) == F(-37, 32), "Hermite interior")
data = json.loads(Path(__file__).with_name("inputs.json").read_text(encoding="ascii"))
actual(data["actual_stage"])
for fixture in data["artificial_shells"]:
    toy(**fixture)
print("finite controls passed")
