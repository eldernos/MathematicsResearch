"""Phase 65 W2 W/LP exchange. Standalone finite checks, with exact LF output."""
import ast
import sys
from collections import Counter
from fractions import Fraction as Q
from math import isqrt


def require(ok, problem):
    if not ok:
        raise ValueError(problem)


def reject(function, *args):
    try:
        function(*args)
    except ValueError:
        return
    raise RuntimeError("bad fixture accepted: " + repr(args))


def audit(raw):
    require(b"\r" not in raw and not raw.startswith(b"\xef\xbb\xbf"), "source bytes")
    allowed = {"collections": {"Counter"}, "fractions": {"Fraction"}, "math": {"isqrt"}}
    forbidden = {"float", "complex", "round", "pow", "eval", "exec", "__import__",
                 "compile", "getattr", "truediv", "from_float", "decimal"}
    for node in ast.walk(ast.parse(raw)):
        require(not isinstance(node, (ast.Div, ast.Assert)), "division or assert")
        if isinstance(node, ast.Constant):
            require(type(node.value) in (int, bool, str, bytes, type(None)), "literal")
        if isinstance(node, ast.Import):
            require(all(x.name in ("ast", "sys") for x in node.names), "import")
        if isinstance(node, ast.ImportFrom):
            require(not node.level and node.module in allowed and
                    all(x.name in allowed[node.module] for x in node.names), "from import")
        if isinstance(node, (ast.Name, ast.Attribute)):
            name = node.id if isinstance(node, ast.Name) else node.attr
            require(name not in forbidden, "constructor")
        if isinstance(node, (ast.BinOp, ast.AugAssign)) and isinstance(node.op, ast.Pow):
            require(not isinstance(node.right if isinstance(node, ast.BinOp)
                                   else node.value, ast.UnaryOp), "signed exponent")


def guard():
    with open(__file__, "rb") as source:
        audit(source.read())
    bad = (b"1.1", b"2j", b"float(1)", b"complex(1)", b"x.float(1)", b"1/2",
           b"x /= 3", b"assert 0", b"2**-1", b"from math import exp", b"import cmath",
           b"0\r\n", b"\xef\xbb\xbf0\n")
    for sample in bad:
        reject(audit, sample)
    reject(require, False, "optimized-mode sentinel")
    return len(bad)


def modes(b):
    return range(1 - b // 2, b // 2)


def discrepancy(points):
    """Oscillation at both sides of every jump of the half-open prefix function."""
    n = len(points)
    lo = hi = seen = 0
    for x, count in sorted(Counter(points).items()):
        require(0 <= x < 1, "circle representatives")
        lo = min(lo, Q(seen, n) - x)
        seen += count
        hi = max(hi, Q(seen, n) - x)
    require(n > 0, "empty sample")
    return hi - lo


def arc_discrepancy(points):
    # An optimal closed arc starts and ends at sample points, possibly the same.
    return max(Q(sum((x - a) % 1 <= (c - a) % 1 for x in points), len(points))
               - (c - a) % 1 for a in points for c in points)


def increment(x, b):
    return (b * x + Q(1, 2)) // 1 - b * ((x + Q(1, 2)) // 1)


def mode_gap(points, b):
    counts = Counter(increment(x, b) for x in points)
    return 1 - Q(max(counts[h] for h in modes(b)), len(points))


def lag_test(word):
    n = len(word)
    totals = [sum(i != j for i, j in zip(word, word[r:])) for r in range(1, n)]
    require(2 * sum(totals) == n * n - sum(v * v for v in Counter(word).values()),
            "lag sum")
    return totals


def periodic(b, depth):
    total = fixed = 0
    roots = {Q(h, b - 1) % 1: h for h in modes(b)}
    require(len(roots) == b - 1, "signed residues")
    for k in range(1, depth + 1):
        den = b**k - 1
        for j in range(den):
            x = Q(j, den)
            pts = [b**i * x % 1 for i in range(k)]
            require(b * pts[-1] % 1 == x, "period")
            d = discrepancy(pts)
            require(d == arc_discrepancy(pts), "closed versus half-open")
            require((d == 1) == (x in roots) == (mode_gap(pts, b) == 0), "Dirac")
            if x in roots:
                require(increment(x, b) == roots[x], "fixed label")
                fixed += 1
            for y in pts:
                for h in modes(b):
                    require((increment(y, b) == h) ==
                            ((b * y - h + Q(1, 2)) % b < 1), "mode arc")
            if d < 1:
                require(1 - d >= min(Q(1, 2*b*b), mode_gap(pts, b)), "LP periodic")
            lag_test([increment(y, b) for y in pts])
            total += 1
    require(fixed == (b - 1) * depth, "complete fixed classification")
    return total, fixed


def parity(y, b):
    return (-1)**((b * y) // 1)


def boundary(b):
    probes = 0
    for j in range(b):
        x = Q(j, b)
        require(b * x % 1 == 0 and parity(x, b) == (-1)**j, "terminating digit")
        pts = [x] + [Q(0)] * 7
        require(sum(parity(y, b) for y in pts) == 7 + (-1)**j, "terminating orbit")
        for k in range(2, 10):
            eps = Q(1, b**k)
            u, v = (x - eps) % 1, (x + eps) % 1
            require(parity(u, b) == -parity(x, b) == -parity(v, b), "sides")
            require(b * u % 1 == 1 - b * eps and b * v % 1 == b * eps, "image")
            if j == 0:
                require(discrepancy([u, v]) == 1 - 2 * eps, "wrapped short arc")
                require(increment(u, b) == increment(v, b) == 0, "seam mode")
            probes += 1
    # One periodic block of zeros then tops. Exact points, including the two seams.
    for k in (2, 4, 8, 16, 32):
        x = Q(1, b**k + 1)
        pts = [b**i * x % 1 for i in range(2*k)]
        require(sum(pts) == k and sum(parity(y, b) for y in pts) == 0, "split")
        require(mode_gap(pts, b) == Q(1, k), "two run boundaries")
        length = isqrt(k)
        require(1 - discrepancy(pts) <= Q(length - 1, k) + Q(2, b**length),
                "wrapped concentration")
        # Seven times as many zeros as tops gives an above-threshold split.
        y = Q(b**k - 1, b**(8*k) - 1)
        split = [b**i * y % 1 for i in range(8*k)]
        require(sum(parity(z, b) for z in split) == 6*k and
                mode_gap(split, b) == Q(1, 4*k), "positive seam split")
        require(discrepancy(split) >= 1-Q(length-1, 4*k)-Q(2, b**length),
                "positive seam concentration")
    reject(require, parity(Q(0), b) == parity(1 - Q(1, b*b), b), "wrong parity")
    return probes


def series(b, t):
    require(t > 0, "series parameter")
    s, r = 0, Q(1, b*b)
    while r > t:
        s += t
        r *= Q(1, b)
    return s + r * Q(b, b-1)


def phi_tilde(b, e):
    m = b // 2
    scale = b + m - 1
    return b*(m-1)*e + scale*series(b, Q(b*m, scale)*e)


def inverse_lower(b, delta):
    m = b // 2
    scale = b + m - 1
    for k in range(64):
        tail = Q(scale, (b-1)*b**(k+1))
        e = (delta - tail)*Q(1, b*(m-1) + b*m*k)
        w = Q(b*m, scale)*e
        if w >= Q(1, b**(k+2)) and (k == 0 or w <= Q(1, b**(k+1))):
            require(phi_tilde(b, e) == delta, "inverse")
            return e
    raise ValueError("outside finite inverse search")


def sharp(b, power):
    """Only the two parameter knots where A vanishes up to z0."""
    require(power in (2, 3), "unsupported knot")
    m, r, t = b // 2, Q(1, b), Q(1, b**power)
    delta = b*m*series(b, t) - b*t
    p = Q(m-1, b-1) + delta
    d = p*r + t
    z0, ell = r-d, p-d
    floor = p*r + inverse_lower(b, delta)
    require(0 <= z0 < ell and floor < d <= r, "parameters")

    def branch(j, z):
        a = min(1-p, max(0, z-z0))
        o = min(1-p, max(0, z-ell))
        e = (b*z - a - (m-1)*o)*Q(1, m)
        s = e if j % 2 else o if j else a
        return (j - p*(j % 2) + s)*r

    for j in range(b-1):
        require(branch(j, 1) == branch(j+1, 0), "gluing")
    grid = [Q(0), Q(1)]
    for depth in (1, 2):
        grid = [branch(j, z) for j in range(b) for z in grid[:-1]] + [Q(1)]
        require(grid[0] == 0 and all(l <= u for l, u in zip(grid, grid[1:])),
                "reverse distribution")
    size = b*b
    cdf = [1-z for z in reversed(grid)]
    cells = [cdf[i+b] - cdf[i] for i in range(0, size, b)]
    require(cells == [(1+(-1)**j*p)*r for j in range(b)], "parity cells")
    for j in range(b):
        require(sum(cdf[i+j+1]-cdf[i+j] for i in range(0, size, b)) == cells[j],
                "stationary marginal")
    arcs = {h: sum(cdf[i+1] - cdf[i] for i in
                   ((b*h+j) % size for j in range(-m, m))) for h in modes(b)}
    gap = 1 - max(arcs.values())
    require(1-r-d < gap <= 1 and gap > Q(1, 2*size), "LP cap")
    # M(z) is evaluated by composing the branches for the base-b address.
    def at(num, den):
        if num == den:
            return Q(1)
        z = Q(0)
        while den > 1:
            num, j = divmod(num, b)
            z = branch(j, z)
            den //= b
        return z

    require(all(at(i, size) == z for i, z in enumerate(grid)), "address recursion")
    # Cover the whole interval. On [l,u], v-M(v) <= u-M(l).
    stack = [(i, size, z) for i, z in enumerate(grid[:-1])]
    low = high = leaves = 0
    covered = Q(0)
    while stack:
        i, den, left = stack.pop()
        observed = Q(i, den) - left
        require(0 <= observed < d, "pointwise cone")
        low = max(low, observed)
        bound = observed + Q(1, den)
        if bound < d:
            high = max(high, bound)
            covered += Q(1, den)
            leaves += 1
        else:
            require(den < b**11, "strict enclosure unresolved")
            stack.extend((i*b+j, den*b, at(i*b+j, den*b)) for j in range(b))
    require(covered == 1 and max(low, floor) <= high < d, "strict cover")
    require(1-high > 1-r > min(gap, Q(1, 2*size)), "W vs LP")
    return (f"b={b} t={t} p={p} Wfloor={floor} grid=[{low},{high}] d={d} "
            f"m={gap} LP={Q(1, 2*size)} leaves={leaves}")


def markov_and_lags():
    # Two chains with identical signed shares on {0,1} and different D.
    require(discrepancy([Q(0), Q(1, 3)]) == Q(2, 3), "stationary mixture")
    require(discrepancy([Q(1, 15), Q(4, 15)]) == Q(4, 5), "alternating")
    a, c = lag_test([0, 0, 1, 1]), lag_test([0, 1, 0, 1])
    require(a != c and sum(a) == sum(c), "lag order loss")
    for n in range(334):
        p = Q(n, 999)
        a, c = 1+p, 1-p
        lower = (2-p)*Q(1, 4)
        mid = 3*c*Q(1, 8)

        def cost(z):
            return lower*(1 - (2*mid-z)*Q(1, a)) + Q(13*c, 64*z) - c - Q(3, 16)

        require(96*a*cost(mid) == 63*p*p+85*p-32, "elimination polynomial")
        for k in range(1, 25):
            z = mid*Q(k, 25)
            require(cost(z) > cost(mid), "balancing")
    for n in (306, 307):
        p = Q(n, 1000)
        require((63*p*p+85*p-32 > 0) == (n == 307), "root bracket")


def odd(b):
    # Probe the two invariant cones at rational states including their edges.
    count = 0
    for n in range(25):
        t = Q(n, 24)
        for sign in (1, -1):
            alpha = Q(2, 3) if sign == 1 else Q(1, 2)
            lo, hi = alpha*t, 1-alpha*(1-t)
            for z in (lo, hi, t, max(lo, min(hi, Q(1, 2)))):
                if sign == 1:
                    weights = [0 if j % 2 else Q(3, 2) if j in (0, b-1)
                               else 2 for j in range(b)]
                    parts = [w*z for w in weights]
                else:
                    weights = [2 if j % 2 else Q(1, 2) if j in (0, b-1)
                               else 0 for j in range(b)]
                    parts = [min(z, Q(1, 2))] + [w*z for w in weights[1:-1]]
                    parts.append(max(0, z-Q(1, 2)))
                require(sum(weights) == b and sum(parts) == b*z, "odd balance")
                require(sum((-1)**j*w for j, w in enumerate(weights)) ==
                        (b if sign == 1 else 2-b), "odd parity")
                for j in range(b):
                    v = (t+j)*Q(1, b)
                    y = (sum(weights[:j])+parts[j])*Q(1, b)
                    require(abs(y-v) <= Q(1, 2*b) and alpha*v <= y <= 1-alpha*(1-v),
                            "odd cone")
                    count += 1
    return count


def projections(b, scale):
    # Exact first terms of (b-1)*b^n*(a*x+c*y), then a two-sided tail bound.
    tests = 0
    for n in range(64, 257):
        k = isqrt(n // scale)
        for a in range(-3, 4):
            for c in range(-3, 4):
                if a == c == 0:
                    continue
                active = [(scale*i*i-n, a if i % 2 else c)
                          for i in range(k+1, k+7) if (a if i % 2 else c)]
                g = active[int(active[0][0] < 4)][0]
                require(g >= 4, "short second gap")
                # Include all terms up to offset g. Later gaps exceed 4.
                num = (b-1)*sum(z*b**(g-r) for r, z in active if r <= g)
                den = b**g
                residue = num % den
                require(active[-1][0] > g and min(r for r, _ in active if r > g) > g+4,
                        "tail clearance")
                require(min(residue, den-residue)-Q(3, b**4) >= Q(b-1, 2),
                        "projection lower bound")
                tests += 1
    return tests


def dense_columns(b, scale):
    # Three columns in cyclic runs of lengths scale*j. A signed zero fails
    # precisely where a coordinate switches between the two extreme digits.
    limit = 16384
    labels = []
    j = 0
    while len(labels) <= limit+2:
        j += 1
        for label in (0, 1, 2):
            labels.extend([label]*(scale*j))
    counts = [(0, 0, 0)]
    for label in labels[:limit]:
        counts.append(tuple(v + int(i == label) for i, v in enumerate(counts[-1])))
    tests = 0
    for n in range(4096, 8193):
        for den in (4, 2, 1):
            length = n // den
            totals = [v-u for u, v in zip(counts[n], counts[n+length])]
            require(4*min(totals) >= length, "positive column fractions")
            tests += 1
    for coord in (1, 2):
        bits = [int(z == coord) for z in labels]
        mismatches = 0
        for i in range(limit):
            y = Q((b-1)*(b*bits[i]+bits[i+1]), b*b)
            change = bits[i+1]-bits[i]
            require(increment(y, b) == increment(y + Q(1, b*b), b) == change,
                    "extreme digit switch")
            mismatches += abs(change)
        require(mismatches <= 2*j and 64*mismatches < limit, "sparse switches")
    return tests


def sparse(b, scale):
    # At position scale*k*k put e1 for odd k and e2 for even k.
    def counts(n):
        k = isqrt(n // scale)
        return (n-k, (k+1)//2, k//2)

    def column(n):
        k = isqrt(n // scale)
        return 2 - k % 2 if scale*k*k == n else 0

    def window(n, length):
        return tuple(v-u for u, v in zip(counts(n), counts(n+length)))

    def span(w):
        require(min(w) >= 2, "missing repeated affine basis")
        u, v, w = ((0, 0), (1, 0), (0, 1))
        require((v[0]-u[0])*(w[1]-u[1]) != (v[1]-u[1])*(w[0]-u[0]), "rank")

    reject(span, window(scale, 1))
    limit = 16384
    running = [0, 0, 0]
    for i in range(1, limit+1):
        running[column(i)] += 1
        require(tuple(running) == counts(i), "column count")
    windows = 0
    for n in range(4096, 8193):
        for den in (4, 2, 1):
            for length in sorted({n // den, (n+den-1)//den}):
                span(window(n, length))
                windows += 1
    width = 16
    unit = b**width
    out = []
    for coord in (1, 2):
        # Lower truncations of the actual phases. Every error lies in [0,1/unit).
        digits = [int(column(i) == coord) for i in range(1, limit+width+1)]
        num = 0
        for digit in digits[:width]:
            num = b*num + digit
        points = []
        for i in range(limit):
            y = Q(num, unit)
            require(y + Q(1, unit) < Q(1, 2) and increment(y, b) == digits[i]
                    and increment(y + Q(1, unit), b) == digits[i], "signed digit")
            points.append(y)
            num = b*num % unit + digits[i+width]
            n = i+1
            if n in (64, 256, 1024, 4096, limit):
                gap = mode_gap(points, b)
                require(gap == Q(counts(n)[coord], n), "sparse a0")
                d = discrepancy(points)
                radius = Q(2, unit)
                k = 1
                while b**k < n:
                    k += 1
                require(1-d+radius <= k*gap + Q(k-1, n) + Q(2, b**k),
                        "sparse discrepancy")
                require(1-d-radius >= min(Q(1, 2*b*b), gap), "LP sparse")
                out.append(f"{coord}@{n}:a0={gap},Dtr={d}")
    return windows, out


def main():
    lines = [f"guard rejected={guard()} plus optimized-mode sentinel"]
    reject(discrepancy, [Q(1)])
    reject(sharp, 4, 4)
    markov_and_lags()
    lines.append("lag order witness and Markov elimination passed (334 x 24)")
    require(2*28*201**2*3**200 < 4**200 and 2*1024*64**3 < 16**17,
            "two BA-294 radii")
    for b in (3, 5, 7, 9):
        lines.append(f"odd b={b} branch probes={odd(b)}")
    for b, depth, scale in ((4, 4, 2), (6, 3, 1), (16, 3, 1)):
        total, fixed = periodic(b, depth)
        lines.append(f"b={b} periodic={total} fixed={fixed} side pairs={boundary(b)}")
        for power in (2, 3):
            lines.append(sharp(b, power))
        windows, rows = sparse(b, scale)
        lines.append(f"b={b} scale={scale} repeated-span windows={windows} "
                     f"projections={projections(b, scale)} dense={dense_columns(b, scale)}")
        lines.extend(rows)
    lines.append("PASS finite checks only")
    sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
