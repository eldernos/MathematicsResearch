"""Exact finite controls for the shared-label proof. Python 3, no dependencies."""

from fractions import Fraction as F
from itertools import permutations, product
from math import factorial


def require(condition, message):
    if not condition:
        raise ValueError(message)


def weight(q, m):
    if q == 5:
        return (-1) ** (m // 2) * (F(16, m * 5**m) - F(4, m * 239**m))
    return F(2, m * q**m)


def log_floor(q, x):
    h = 0
    while q ** (h + 1) <= x:
        h += 1
    return h


def cuts(q, n, N, L):
    s = log_floor(q, N)
    B = (log_floor(q, 2**n) - s) // 2 * 2
    require(q ** (B + s) <= 2**n < q ** (B + s + 2), "even center")
    return B - 2 * L, B, B + L


def clocks():
    # Actual C2 slot rule, deliberately large K for these small shells.
    N, K, w = 81, 6, 2
    E = 3 * N - 2 * (N % w)
    retained = 0
    for q in (2, 3, 5):
        for n in range(3 * N * q):
            if not q**N <= 2**n < q ** (3 * N):
                continue
            l, B, u = cuts(q, n, N, K)
            if l < N or u >= E:
                continue
            retained += 1
            blocks = [m for m in range(N, E, 2*w) if l < m and m+2*w-2 <= B]
            require(blocks and blocks[0] + 2*w-2 < E, "complete fresh block")
            for j in (3, 5):
                if j <= q:
                    continue
                T = F(16 if j == 5 else 2, j-1)
                bound = T * q**(2*K+2) * F(q, j)**l
                require(2**n * T / ((l+1) * j**l) <= bound, "faster tail")
    n = 160
    l, B, u = cuts(2, n, N, K)
    require((l, B, u) == (142, 154, 160), "leading window")
    require(cuts(3, n, N, K) == (84, 96, 102), "earlier window")
    require(cuts(5, n, 27, K) == (54, 66, 72), "paired window")
    require(141 <= l < 143 and 159 <= u < 161, "known straddler")
    # Both orientations of each fresh block, shared by the three sources.
    def owner(m, flips):
        if m == 1:
            return 0
        first = 3**log_floor(3, m)
        block, pos = divmod((m-first)//2, w)
        return pos ^ int(first + 2*w*block in flips)

    def head(q, end, flips):
        return sum(weight(q, m) for m in range(1, end+1, 2) if owner(m, flips) == 0)

    def mixed(end, flips):
        return head(2, end, flips) - head(3, end, flips) + head(5, end, flips)

    require(head(3, l, set()) != head(3, l, {89}), "earlier active head lost")
    require(weight(5, 1) > 0 > weight(5, 3), "Machin signs")
    require(weight(5, 3) + F(16, 3*125) == F(4, 3 * 239**3), "paired correction")
    for mask in range(16):
        flips = {145+4*i for i in range(4) if mask >> i & 1}
        exact = sum((weight(2, m) - weight(3, m) + weight(5, m))
                    for m in range(1, u+1, 2) if owner(m, flips) == 0)
        model = mixed(l, flips) + head(2, u, flips) - head(2, l, flips)
        require(exact == mixed(u, flips), "shared-owner sum consistency")
        independent = head(2, u, flips) - head(3, u, flips ^ {89}) + head(5, u, flips)
        require(exact != independent, "changing source 3 alone must break the identity")
        require(2**n * abs(exact-model) <= 2**(2*K+2) *
                (F(2, 3)**l + 4*F(2, 5)**l), "mixed truncation")
        # f=x^2+xy+z has Hessian norm <=4 and gradient norm <=10
        # for |x|<=2, |y|<=1, |z|<=4. T=7 for these unit columns.
        def point(cut):
            return tuple(head(q, cut, flips) for q in (2, 3, 5))

        def f(x, y, z):
            return x*x + x*y + z

        rx, ry, _ = point(N-1)
        lower, upper = point(l), point(u)
        slope = 2*rx + ry
        approx = f(*lower) + slope*(upper[0]-lower[0])
        hessian = F(4*7**2 * 2**(3+2*K), 2**N * N)
        faster = 10 * 2**(2*K+2) * (F(2, 3)**l + 4*F(2, 5)**l)
        require(2**n * abs(f(*upper)-approx) <= hessian+faster, "frozen slope")
        wrong = approx - lower[0]*lower[1]
        require(2**n * abs(f(*upper)-wrong) > hessian+faster, "missing old head")
    print(f"cuts: retained={retained}, clocks=2/3/5, linear and nonlinear completions=16")


def controls():
    c = (0, 1, 0)

    def leading(row, sources, columns):
        for q in sorted(set(sources)):
            values = {sum(h*v[i] for h, j, v in zip(row, sources, columns) if j == q)
                      for i in range(len(c))}
            if len(values) > 1:
                return q
        return None

    for row, q in (((1, -1, 1), 2), ((0, -1, 1), 3), ((0, 0, -1), 5)):
        require(leading(row, (2, 3, 5), (c, c, c)) == q, "wrong leading radix")
    require(leading((1, -1, 1), (2, 2, 3), (c, c, c)) == 3, "canceled clock")
    require(leading((1, -1), (2, 2), (c, c)) is None, "diagonal")
    other = tuple(1-x for x in c)
    require(leading((1, 1), (2, 2), (c, other)) is None, "exhaustive pair")
    require(tuple(x+y for x, y in zip(c, other)) == (1, 1, 1), "constant vs zero")
    # x^2+y depends on x even at zero first derivative.
    f = lambda x, y: x*x+y
    require(f(-1, 2) == f(1, 2) != f(0, 2), "zero centered derivative")
    require(5**100 * F(1, 100 * 2**100)**2 > 1, "quadratic on faster clock")
    # One exceptional label, one active residue. Quarter turns +1 and -1
    # there cancel. Inactive residue contributes 1 in each position.
    values = [(1, 1, -1, 1)[p.index(0)] for p in permutations(range(4))]
    factor = F(sum(values), factorial(4))
    require(factor == F(1, 2), "one block residue loss")
    require(F(sum(x*y*z for x, y, z in product(values, repeat=3)), 24**3)
            == factor**3, "three blocks")
    print("controls: cancellation, exhaustive pair, singular slope, periodic 1/2 -> 1/8")


def forecast(w):
    # Artificial four-block shell. Toy real +/-1 responses from exact mixed
    # nonlinear turns, not the precision rule or a normality experiment.
    blocks = 4
    perms = list(permutations(range(w)))
    paths = list(product(perms, repeat=blocks))
    start = 9
    starts = [start + 2*w*j for j in range(blocks)]
    end = starts[-1] + 2*(w-1)
    windows = [(start, starts[1]), (start, starts[2]+2), (starts[1]-1, starts[2]),
               (starts[1]+1, starts[1]+1), (starts[2], end)]
    count = lambda cut: sum(m <= cut for m in starts)
    obs = [(count(l), count(u), u) for l, u in windows]
    require(obs[0][:2] == (1, 2) and obs[3][0] == obs[3][1], "cuts")
    require(obs[0][2] < starts[1]+2, "partial upper block")

    def response(path, u):
        sums = []
        for q in (2, 3, 5):
            # Biased fixed past, plus the common labels through u.
            total = weight(q, 1) - 2*weight(q, 7)
            for m in range(start, u+1, 2):
                j, i = divmod((m-start)//2, w)
                total += (path[j][i]-1)*weight(q, m)
            sums.append(total)
        x, y, z = sums
        return 1 if (2**(u+7)*(x*x-y+z)) % 1 < F(1, 2) else -1

    tables = []
    for s, t, u in obs:
        vals = {p: response(p, u) for p in product(perms, repeat=t)}
        for j in range(t-1, s-1, -1):
            for p in product(perms, repeat=j):
                vals[p] = F(sum(vals[p+(a,)] for a in perms), len(perms))
        tables.append(vals)

    grid = [0, 2, 5]

    def local(pref):
        vals = []
        for (s, t, _), table in zip(obs, tables):
            vals.append(0 if len(pref) <= s else table[pref[:t]] - table[pref[:s]])
        return tuple(sum(vals[:k]) for k in grid)

    # Independent full completion averages grouped by lower prefix.
    responses = [[response(path, u) for _, _, u in obs] for path in paths]
    centered = []
    for idx, path in enumerate(paths):
        vals = []
        for j, (s, _, _) in enumerate(obs):
            group = [row[j] for p, row in zip(paths, responses) if p[:s] == path[:s]]
            vals.append(responses[idx][j] - F(sum(group), len(group)))
        centered.append(vals)
    require(any(any(v) for v in centered), "point mass would wrongly give all zero")
    full = {}
    for depth in range(blocks+1):
        for pref in product(perms, repeat=depth):
            rows = [row for path, row in zip(paths, centered) if path[:depth] == pref]
            full[pref] = tuple(F(sum(sum(row[:k]) for row in rows), len(rows)) for k in grid)
            require(local(pref) == full[pref], "local forecast")
    norm = lambda x: sum(v*v for v in x)
    pref = ()
    for _ in range(blocks):
        trials = [pref+(p,) for p in perms]
        before = full[pref]
        delta = [tuple(a-b for a, b in zip(full[t], before)) for t in trials]
        require(all(sum(col) == 0 for col in zip(*delta)), "tower")
        require(sum(norm(full[t]) for t in trials) ==
                len(perms)*norm(before) + sum(map(norm, delta)), "potential")
        pref = min(trials, key=lambda t: norm(local(t)))
        require(pref == min(trials, key=lambda t: norm(full[t])), "choice")
    row = centered[paths.index(pref)]
    require(max(abs(sum(row[:i])) for i in range(6)) <= max(map(abs, full[pref]))+4,
            "interpolation")
    print(f"toy width={w}, paths={len(paths)}, forecasts={len(full)}, "
          f"chosen={[perms.index(p) for p in pref]}, potential={norm(full[pref])}")


if __name__ == "__main__":
    clocks()
    controls()
    forecast(2)
    forecast(3)
