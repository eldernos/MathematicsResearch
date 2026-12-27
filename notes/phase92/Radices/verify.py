"""Exact radix cells, scalar branches and literal starts. No imported data."""
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json
import sys

HERE = Path(__file__).resolve().parent
DEPTH = {2: 9, 3: 6, 4: 5, 5: 4, 8: 3, 10: 3}


def check(ok, why):
    if not ok:
        raise ValueError(why)


def roots(b):
    """Read crossing digits. A repeated affine state closes a geometric sum."""
    def walk(m, r, p, d, seen):
        if (m, r) in seen:
            u, v = seen[m, r]
            x = Q(p-u, d-v)
            check(Q(p, d) < x < Q(p+1, d), "cycle")
            return [x]
        check(len(seen) < 256, "unresolved")
        path = seen | {(m, r): (p, d)}
        found = []
        for j in range(b):
            slope = m+1-b*(j == b-1)
            level = b*r+1-(m+1)*j
            crossing = min(0, slope) <= level < max(0, slope)
            island = 0 <= slope <= b-3 and level == slope
            if crossing or island:
                found.extend(walk(slope, level, b*p+j, b*d, path))
        return found

    if b == 2:
        return []
    xs = walk(1, 0, 0, 1, {})
    check(len(xs) == (3 if b == 8 else 1), "crossing count")
    check(xs == sorted(set(xs)) and xs[-1] <= Q(1, 3*b-3), "root order")
    return xs


def series(b, t, z, n=None):
    """Direct fractions, stopping at n terms or summing the eventual cycle."""
    s, u, total, weight = z % 1, t % 1, Q(0), Q(1)
    seen = {}
    while n is None or n > 0:
        if (s, u) in seen and n is None:
            old, w = seen[s, u]
            return old+(total-old)*w/(w-weight)
        if n is None:
            seen[s, u] = total, weight
        else:
            n -= 1
        v = max(0, b*s-1)
        total += weight*(Q(v, b-1)+min(t, v)-(1+t)*s+min(u, z)-u*z)
        s, u, weight = b*s % 1, b*u % 1, weight/b
    return total


def beta(b):
    return Q(b*(b-2), (b-1)**3)+Q(b, (b-1)**2*(b**b-1))


def controls():
    check(roots(3) == [Q(476, 3159)] and roots(4) == [Q(217951, 2228224)], "onsets")
    check(series(3, Q(1, 2), Q(1, 2)) == Q(3, 8), "positive")
    check(series(3, Q(1, 2), Q(1, 3)) == -Q(1, 4), "negative")
    check(series(3, Q(7, 8), Q(5, 8)) == Q(45, 128), "peak")
    check(beta(2) == Q(2, 3) and beta(3) == Q(21, 52), "completed")
    for b in range(2, 65):
        z = Q(sum(b**j for j in range(1, b)), b**b-1)
        check(-series(b, Q(0), z) == beta(b), "periodic block")
    for b in range(8, 102, 3):
        j = (b+1)//3
        cuts = (Q(b*j-1, b**3), Q(j, b**2), Q(j+1, b**2))
        signs = [series(b, t, Q(b-1, b)) for t in cuts]
        check(signs[0] > 0 > signs[1] and signs[2] > 0, "re-entry")
    print("controls 2 3 | blocks 2..64 | re-entry 8,11,...,101")


def literal(b, k, target):
    L = b**(k-1)
    A = int(target*L)
    M = L+A
    N = k*M-(b*L-1)//(b-1)
    digits = []
    for x in range(1, M+5):
        stack = []
        while x:
            x, digit = divmod(x, b)
            stack.append(digit)
        digits.extend(reversed(stack))
    D = b**3
    counts = [0]*D
    for i in range(N):
        counts[digits[i]*b*b+digits[i+1]*b+digits[i+2]] += 1
    residual = Q(0)
    for f in range(k):
        count = 0
        for j in range(D+1):
            z = Q(j, D)
            H = count-(N+f)*z
            residual = max(residual, abs(H-L*series(b, Q(A, L), z)))
            if j < D:
                count += counts[j]
        check(count == N+f and residual < k*k+3*k, "literal transfer")
        i = N+f
        counts[digits[i]*b*b+digits[i+1]*b+digits[i+2]] += 1
    print("literal b k M starts max_error", b, k, M, N, residual)


def decimal():
    """Quadratic majorants, exact on all pieces, including the switches."""
    peak = Q(7, 3)
    p = series(10, peak, Q(1, 3))
    w = Q(1001, 10000)
    q = -series(10, peak, w)
    check(p == Q(460, 243) and (p+q)*3/10 > Q(6457, 10000), "decimal witness")
    for j in range(9):
        def gap(t, star):
            y, v = 1+t, t-j
            z = y/10
            H = max(0, (t-Q(1, 9))*(1-z))
            P = 10*H/9 if H else Q(0)
            if j == 0:
                P += Q(5, 18)
            else:
                P += min(v, z)-v*z+(z*(1-z)/9 if j >= 2 else Q(1, 36))
            if star:
                return Q(46, 81)*y-P
            correction = min(v, Q(1, 10))-v/10 if j == 2 else 0
            return Q(6457, 10000)*y-P-y/9+correction

        knots = sorted({Q(j), Q(j+1), Q(10*j+1, 9), j+Q(1, 10)}
                       | ({Q(32, 15), Q(38, 15)} if j == 2 else set()))
        for left, right in zip(knots, knots[1:]):
            for star in (False, True):
                if not star and Q(32, 15) <= left < right <= Q(38, 15):
                    continue
                l, r = gap(left, star), gap(right, star)
                mid = gap((left+right)/2, star)
                A = 2*(l+r-2*mid)
                B = r-l-A
                for x in (left, right):
                    check(gap(x, star) > 0 or (star and x == peak and gap(x, star) == 0),
                          "decimal boundary")
                if A > 0 and -2*A < B < 0:
                    check(4*A*l > B*B, "quadratic minimum")
    print("decimal star", p*3/10, "extreme lower", (p+q)*3/10)


def samples(b, n, j):
    """Two full-series extrema on the finite grid, in (b-1)D^2 units."""
    D = b**n
    c = b-1
    orbit = [(r, j*r % D) for r in (b**i for i in range(n))]
    p = q = 0
    def visit(x):
        nonlocal p, q
        value = 0
        for r, u in orbit:
            s = x*r % D
            a = max(0, b*s-D)
            h = D*(a+c*min(j, a))-c*(D+j)*s
            value += (h+c*(D*min(u, x)-u*x))//r
        p = max(p, value)
        q = max(q, -value)
        return value

    def split(x, width, level, left, right):
        if width == 1:
            return
        # At a coarser vertex only tents follow the first level terms.
        # Scale the two chord bounds by 4*(b-1)*D^2.
        up = (b*level*c + b + b*(b+1))*width*D
        down = 5*b*width*D
        if 4*(p-max(left, right)) >= up and 4*(q+min(left, right)) >= down:
            return
        step = width//b
        vals = [left]+[visit(x+i*step) for i in range(1, b)]+[right]
        for i in range(b):
            split(x+i*step, step, level+1, vals[i], vals[i+1])

    split(0, D, 0, 0, 0)
    return Q(p, c*D*D), Q(q, c*D*D)


def small_minima():
    for b in range(4, 8):
        t, n = Q(3, 5*(b-1)), 5
        D, c = b**n, Q(b, b-1)
        vals = [series(b, t, Q(x, D), n) for x in range(D+1)]
        hi = max(max(vals)+((b*n+c)/4+c/4)/D, -min(vals)+c/D)/(1+t)
        lo = Q(1, b)-(Q(1, 3*b)+Q(1, b*b))/(1+Q(1, 3*b-3))
        check(hi < lo, "minimum separation")
        print("star upper < equality floor", b, hi, lo)


def panel(b, n):
    D, c = b**n, Q(b, b-1)
    xs = roots(b)
    for x in xs:
        check(series(b, x, Q(b-1, b)) == 0, "scalar zero")
    eq = [(Q(0), Q(1))] if b == 2 else list(zip([Q(0)]+xs[1::2], xs[::2]))+[(Q(b-1), Q(b-1))]
    print("b", b, "beta", beta(b), "crossings", *xs)
    cells = []
    def row(j):
        p, q = samples(b, n, j)
        y = 1+Q(j, D)
        return [p, q, max(p, q)/y, (p+q)/y]

    left = row(0)
    drift, chord = (n+c)/2, (n*b+c)/4
    for j in range((b-1)*D):
        right = row(j+1)
        y, Y = 1+Q(j, D), 1+Q(j+1, D)
        pl = max(0, min(left[0], right[0])-(drift+c)/D)
        ph = max(left[0], right[0])+(drift+chord+c*(b+1)/4)/D
        ql = max(0, min(left[1], right[1])-(drift+c*(b+1)/4)/D)
        qh = max(left[1], right[1])+(drift+c)/D
        if any(a <= y-1 and Y-1 <= e for a, e in eq):
            ph = 0
        bounds = [pl, ph, ql, qh, max(pl, ql)/Y, max(ph, qh)/y, (pl+ql)/Y, (ph+qh)/y]
        for i in range(4):
            check(bounds[2*i] <= min(left[i], right[i]) <= max(left[i], right[i])
                  <= bounds[2*i+1], "sample outside band")
        cells.append([j, *map(str, left+bounds)])
        left = right
    extrema = {}
    for name, col in (("star", 9), ("extreme", 11)):
        for op in (min, max):
            extrema[name+"_"+op.__name__] = [str(op(Q(row[i]) for row in cells))
                                              for i in (col, col+1)]
    return dict(base=b, denominator=D, equality=[[str(l), str(h)] for l, h in eq],
                beta=str(beta(b)), cells=cells, final=list(map(str, left)), extrema=extrema)


def validate(data, wanted):
    check(data == wanted, "figure mismatch")


def main():
    sys.stdout.reconfigure(newline="\n")
    check(sys.argv[1:] in ([], ["--write"]), "arguments")
    controls()
    for b, k, target in [(2, 9, Q(1, 3)), (3, 7, Q(7, 8)), (4, 6, roots(4)[0]),
                         (5, 5, roots(5)[0]), (8, 4, Q(3, 64)), (10, 5, Q(7, 3))]:
        literal(b, k, target)
    decimal()
    small_minima()
    data = dict(columns="j p q star extreme p_lo p_hi q_lo q_hi star_lo star_hi extreme_lo extreme_hi".split(),
                panels=[panel(b, n) for b, n in DEPTH.items()])
    wanted = (json.dumps(data, separators=(",", ":"))+"\n").encode("ascii")
    path = HERE/"figure.json"
    if sys.argv[1:]:
        path.write_bytes(wanted)
    validate(path.read_bytes(), wanted)
    cells = data["panels"][-1]["cells"]
    for change in ("delete", "swap", "bound"):
        if change == "delete":
            cells.pop()
        elif change == "swap":
            cells.reverse()
        else:
            cells[1][6] = "-1"
        try:
            validate((json.dumps(data, separators=(",", ":"))+"\n").encode("ascii"), wanted)
        except ValueError:
            pass
        else:
            raise ValueError("accepted corruption")
        cells[:] = json.loads(wanted)["panels"][-1]["cells"]
    print("figure sha256", hashlib.sha256(wanted).hexdigest(), "corruptions rejected 3")


if __name__ == "__main__":
    main()
